# CRADLE

**보리보리쌀 · A03 · 1인칭 심리 스릴러**

2071년, 사형수 491-528은 치료를 기다리는 환자들을 위해 만든 가상 주택을 검수한다. 같은 오후에 되풀이해 눈을 뜨면서, 눈앞의 세계가 현실이라고 믿을 수 있는지 판단한다. 현실이라고 믿으면 현관으로 나가고, 가상이라고 믿으면 포드에서 죽어 로그아웃한다. 다섯 번 연속 맞히면 의료실로 이송된다.

## 제출물

| 자료 | 파일 |
| --- | --- |
| 데모 영상 | [MP4](CRADLE_Demo.mp4) (한국어 자막 포함) · [자막 원고](CRADLE_ko.srt) · [썸네일](CRADLE_Thumbnail.jpg) · [YouTube 업로드 문안](YouTube.txt) |
| 공포 예고편 | [NIGHT CUT](CRADLE_Night.mp4) · [업로드 문안](YouTube_Night.txt) |
| 1차 심사 | [5쪽 PDF](CRADLE_Preliminary.pdf) |
| 결선 발표 | [10쪽 PDF](CRADLE_Final.pdf) · [발표 원고](Presenter_Notes.md) |
| Unreal 프로젝트 | [CRADLE.uproject](../CRADLE.uproject) |

## 플레이

Unreal Engine 5.9에서 프로젝트를 열고 에디터의 Play를 누른다. **WASD**로 이동하고 마우스로 시점을 바꾼다. 화면에 표시되는 안내에 따라 **E**로 문, 포드, 물건에 상호작용한다. 든 컵은 **마우스 오른쪽 버튼**을 눌러 기울인다. **Esc**로 일시 정지한다.

## 제작

Codex로 Unreal Editor Python 스크립트를 작성해 블루프린트를 편집하고, 에디터 플레이에서 입력과 상태 변화를 검증했다. 안내 시스템 NANNY의 영어 음성은 OpenAI의 Marin AI 음성으로 제작했고 한국어 자막을 제공한다. 데모는 여러 회차의 실제 플레이와 게임 내 카메라 촬영을 편집한 영상이다.
