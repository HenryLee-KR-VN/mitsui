# PC 설치 인수인계

이 문서는 사용자 PC에서 실행되는 Claude 세션이 읽고 그대로 수행하기 위한 작업 지시다. 클라우드 세션에서는 PC에 접근할 수 없어 여기까지의 결정만 정리해 넘긴다.

## 배경

- 사용자는 크레딧 과금 서비스 없이 이 PC에서 시네마틱 광고를 만들려 한다. 구성 전체는 [stack.md](stack.md)에 있다.
- PC: RTX 5080 (VRAM 16GB), Ryzen 7 7800X3D, RAM 32GB, Windows. 여유 공간 C: 약 1TB, F: 약 1.1TB. **D:는 9GB뿐이니 아무것도 두지 않는다.**
- 사용자는 개발자가 아니다. 명령은 직접 실행하고, 사용자가 해야 하는 일(설치 창 클릭 등)은 한 번에 하나씩 짧게 안내한다. 답변은 한국어로 한다.
- `stack.md`의 VRAM·라이선스 수치는 웹 검색 요약이라 틀릴 수 있다. 받기 전에 모델 카드를 직접 열어 확인한다.

> **2026-12-02 진행 결과** — 1~7단계를 마쳤다. 실측값과 막힌 지점은 [stack.md](stack.md)의 "이 PC에서 측정한 값" 절에 있다. 4·6단계의 F: 지정은 철회했다. F:가 USB 외장 HDD로 확인돼, ComfyUI와 Ollama 모델 모두 C:(내장 NVMe) 기본 위치에 둔다. 남은 일은 영상(Wan 2.2)이다.

## 오늘의 범위

설치부터 첫 이미지 한 장, 그리고 로컬 LLM 한 번 대화까지. 영상(Wan 2.2)은 이 범위가 끝난 뒤 사용자에게 물어보고 진행한다.

## 단계

1. **현재 상태 확인.** `nvidia-smi`로 드라이버 버전과 VRAM을 확인한다. ComfyUI, Ollama, Python, Git이 이미 설치돼 있는지 본다. 이미 있는 것은 다시 설치하지 않는다.
2. **드라이버.** 드라이버가 오래됐으면 사용자에게 NVIDIA 앱에서 업데이트하고 재시작하도록 안내한다.
3. **ComfyUI Desktop.** 공식 설치 문서(https://docs.comfy.org/installation/desktop/windows)를 먼저 읽고 현재 절차를 따른다. 설치 파일은 https://www.comfy.org/download 에서 받는다. 설치 창의 약관 동의와 Install 클릭은 사용자가 한다.
4. **모델 폴더.** `F:\ComfyUI-models`를 만들고, 앱의 Storage 설정에서 모델 디렉터리로 추가하도록 안내한다.
5. **첫 이미지.** 템플릿에서 Z-Image-Turbo 텍스트→이미지 워크플로를 열어 모델을 받고 한 장 생성한다. 템플릿이 없으면 현재 목록에서 Apache 2.0 라이선스의 이미지 모델을 골라 대신 쓴다. 예시 프롬프트: `cinematic product shot of a glass perfume bottle on wet black stone, soft rim light, shallow depth of field, 35mm film look`
6. **로컬 LLM.** Ollama를 설치하고(`winget install Ollama.Ollama` 또는 https://ollama.com), 모델 저장 위치를 F:로 옮긴다(환경 변수 `OLLAMA_MODELS=F:\ollama-models`). 16GB에 맞는 모델을 받아 한 번 대화해 본다. 후보는 `stack.md`의 "자체 LLM" 절에 있다. 받기 전에 Ollama 라이브러리에서 모델 크기가 16GB 안에 들어가는지 확인한다.
7. **동시 사용 금지 확인.** ComfyUI에서 생성하는 동안에는 Ollama 모델을 내려 둔다(`ollama stop <모델>`). 16GB로는 둘을 함께 올릴 수 없다.

## 하지 말 것

- 사용자에게 묻지 않고 기존 프로그램을 지우거나 덮어쓰지 않는다.
- 한국을 사용 제외 지역으로 두는 라이선스의 모델(MiniMax H3 계열 등)은 받지 않는다.
- 출처가 불분명한 "Windows Portable" 류 저장소의 실행 파일을 받지 않는다. 공식 배포처만 쓴다.

## 끝나면 기록할 것

실제로 측정한 값을 `stack.md`의 해당 항목 "이 PC에서" 줄에 반영한다. 검색 요약보다 이 값이 우선한다.

- 드라이버 버전, `nvidia-smi`가 보고한 VRAM
- 이미지 한 장 생성 시간과 최대 VRAM 사용량
- LLM 모델 이름, 파일 크기, 초당 토큰 수
- 막힌 지점과 해결 방법

푸시 권한이 있으면 브랜치에 커밋하고 PR을 만든다. 없으면 바뀐 내용을 사용자에게 보여 주고, 사용자가 클라우드 세션에 붙여 넣게 한다.
