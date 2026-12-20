"""Run trusted CRADLE editor scripts, one per Slate post-tick at most."""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
import stat
import sys
import time
import traceback
from uuid import uuid4

import unreal


PROJECT = Path(__file__).resolve().parents[2]
QUEUE = PROJECT / "Saved" / "AIQueue"
PENDING = QUEUE / "pending"
RESULTS = QUEUE / "results"
DONE = QUEUE / "done"
POLL_SECONDS = 0.5


def _check_directories():
    # Check each component before descending, including after editor startup.
    for directory in (PROJECT / "Saved", QUEUE, PENDING, RESULTS, DONE):
        if directory.is_symlink():
            raise OSError(f"Queue directory cannot be a symlink: {directory}")
        if not directory.is_dir():
            directory.mkdir(exist_ok=True)


def _archive(path, revision):
    if path.is_symlink() or path.is_dir():
        raise OSError(f"Unsafe queue destination: {path}")
    if path.exists():
        path.rename(path.with_name(f"{path.stem}.{revision}{path.suffix}"))


def _run(script):
    result = RESULTS / script.with_suffix(".log").name
    done = DONE / script.name
    revision = uuid4().hex
    _archive(result, revision)
    _archive(done, revision)

    # Claim before exec. An interrupted job must never replay on editor restart.
    running = script.with_name(f"{script.name}.{revision}.running")
    script.rename(running)
    status = "OK"
    output = StringIO()
    with redirect_stdout(output), redirect_stderr(output):
        try:
            namespace = {"__name__": "__main__", "__file__": str(running)}
            code = compile(running.read_bytes(), str(running), "exec", dont_inherit=True)
            exec(code, namespace)
        except BaseException:
            # Include syntax errors and SystemExit without stopping the editor.
            status = "ERROR"
            traceback.print_exc(file=output)

    running.rename(done)
    temporary = RESULTS / f".{revision}.tmp"
    with temporary.open("x", encoding="utf-8", errors="backslashreplace") as stream:
        stream.write(f"STATUS: {status}\n")
        stream.write(output.getvalue())
    temporary.replace(result)


def _poll():
    _check_directories()
    for script in sorted(PENDING.glob("*.py")):
        info = script.lstat()
        if stat.S_ISREG(info.st_mode) and info.st_nlink == 1:
            _run(script)
            break


class _Watcher:
    def __init__(self):
        self.busy = False
        self.next_poll = time.monotonic() + POLL_SECONDS

    def tick(self, delta_seconds):
        # Only Slate calls this method. Nested Slate ticks must not re-enter exec.
        if self.busy or time.monotonic() < self.next_poll:
            return
        self.busy = True
        try:
            _poll()
        except Exception:
            # Infrastructure errors go to the editor. Avoid retrying every frame.
            traceback.print_exc()
        finally:
            self.next_poll = time.monotonic() + POLL_SECONDS
            self.busy = False


def start():
    """Register once per editor Python session, even after module reload."""
    if hasattr(sys, "_cradle_queue_watcher"):
        return
    if not (PROJECT / "CRADLE.uproject").is_file():
        raise RuntimeError(f"CRADLE project not found: {PROJECT}")
    _check_directories()
    watcher = _Watcher()
    watcher.handle = unreal.register_slate_post_tick_callback(watcher.tick)
    sys._cradle_queue_watcher = watcher
    print(f"[CRADLE] Queue watcher ready: {PENDING}")
