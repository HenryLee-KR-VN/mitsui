# 내 PC 구성

갱신: 2026-12-29
사양: RTX 5080 16GB · Ryzen 7 7800X3D · RAM 32GB · Windows
헤드라인: 5080 한 대로 꾸리는 로컬 광고 스튜디오
요약: 이미지, 영상, 음성, 음악, 업스케일, LLM까지 크레딧 없이 이 PC에서 돌리는 현재 권장 구성이다. 매주 리포트에서 더 나은 선택지가 확인되면 이 문서를 고친다.

> **확인 수준 표기** — 이 구성은 2026-12-01 웹 검색으로 잡은 초안이고, 2026-12-07과 12-29에 라이선스와 요구 사양 일부를 공식 저장소에서 다시 확인했다. "실측"은 2026-12-02에 이 PC에서 잰 값이다. 리서치 환경에서 모델 카드 원문을 열 수 없어 대부분 검색 결과 요약에 기댔다. VRAM 수치와 라이선스는 내려받기 전에 모델 카드에서 다시 확인해야 한다.
> - **[원문]** 공식 저장소·문서를 직접 확인한 내용.
> - **[스니펫]** 검색 결과 요약으로만 확인한 내용.

## 구성 한눈에

- **모든 것은 ComfyUI 하나에서 돈다.** 이미지, 영상, 립싱크, 업스케일, 음악까지 같은 프로그램의 워크플로로 처리한다. 따로 설치하는 것은 LLM(Ollama)과 편집(DaVinci Resolve)뿐이다.
- **16GB의 규칙은 "한 번에 하나".** 영상 모델과 LLM을 동시에 올릴 수 없다. LLM으로 대본과 프롬프트를 먼저 뽑고, 내린 뒤 ComfyUI를 돌린다.
- **영상은 Wan 2.2가 기본, LTX는 초안용.** Wan은 느리지만 움직임과 카메라 지시를 잘 따르고 Apache 2.0이다. LTX-2.5는 훨씬 빠르고 소리까지 만들지만, 이 PC에서는 RAM 32GB가 관문이다.
- **라이선스를 먼저 본다.** MiniMax H3는 이미지·영상 모델과 모든 파생물이, Tencent Hunyuan3D 2.1과 Vidu S3도 한국을 사용 제외 지역으로 둔다(라이선스 원문 확인). 인기 순위 상위라도 받지 않는다. 광고에 쓸 것은 Apache 2.0·MIT 모델로 고른다.
- **RAM 32GB가 병목이다.** 큰 모델을 GPU와 RAM에 나눠 싣는 방식은 64GB를 전제로 한 경우가 많다. 64GB 증설이 가장 값싼 업그레이드다.

## 설치 순서

| 단계 | 준비물 | 소요 | 링크 |
|---|---|---|---|
| **ComfyUI Desktop 설치.** 모델은 기본 위치인 C:(내장 SSD)에 둔다. F:는 USB 외장 HDD라 불러오기가 느려 보관용으로만 쓴다. D:는 9GB뿐이라 쓰지 않는다. | NVIDIA 최신 드라이버 | 30분 | [ComfyUI 다운로드](https://www.comfy.org/download) · [공식 문서](https://docs.comfy.org/) |
| **키비주얼 한 장 만들기.** 템플릿에서 Z-Image-Turbo 워크플로를 열어 광고 제품 컷을 뽑는다. 여기서 구도와 조명을 정해야 영상이 따라온다. | 모델 약 10~20GB(미확인) | 1시간 | [Z-Image-Turbo](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo) |
| **그 이미지를 5초 영상으로.** Wan 2.2 I2V 템플릿에 키비주얼을 넣고 카메라 움직임을 글로 지시한다. 처음에는 480~720p로 시험한다. | 모델 약 30GB(FP8 두 개, 미확인) | 2~3시간 (다운로드 포함) | [Wan 2.2 ComfyUI 가이드](https://docs.comfy.org/tutorials/video/wan/wan2_2) |
| **목소리와 음악 붙이기.** Qwen3-TTS로 내레이션을, ACE-Step 1.5로 배경음악을 만든다. | 모델 각 수 GB(미확인) | 2시간 | [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) · [ACE-Step ComfyUI 문서](https://docs.comfy.org/tutorials/audio/ace-step/ace-step-v1-5) |
| **편집과 색보정.** 컷을 DaVinci Resolve 무료판에서 잇고 색을 맞춘다. 시네마틱한 인상의 절반은 여기서 나온다. | 없음 | 2시간 | [DaVinci Resolve](https://www.blackmagicdesign.com/products/davinciresolve) |
| **로컬 LLM 올리기.** Ollama로 모델을 받고 Open WebUI로 대화창을 붙인다. 광고 대본, 숏리스트, 영상 프롬프트를 여기서 쓴다. | 모델 약 13~16GB | 1시간 | [Ollama](https://ollama.com/) · [Open WebUI](https://github.com/open-webui/open-webui) |

## 이미지 (키비주얼)

### Z-Image-Turbo
- 역할: 광고의 첫 프레임이 될 제품·인물 컷 생성. 영상 품질은 이 한 장의 품질을 넘지 못한다.
- 추천 이유: 6B 모델이고 공식 저장소가 "16GB VRAM 소비자 기기에 여유 있게 들어간다"고 적었다. 저장소는 Apache 2.0. [원문] 가중치 라이선스는 따로 표기돼 있지 않다.
- 보기: [데모 Space](https://huggingface.co/spaces/Tongyi-MAI/Z-Image-Turbo)
- 이 PC에서: 그대로 가능. 실측: 1024×1024, 8스텝 한 장에 10.5초(첫 장은 16.8초), ComfyUI가 쓴 VRAM 약 13.2GB.
- 링크: [모델 카드](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo)

### FLUX.2 [klein] 4B
- 역할: Z-Image와 번갈아 쓰는 두 번째 이미지 모델. 이미지 편집(제품 교체, 배경 변경)에 쓴다.
- 추천 이유: 4B 변형은 Apache 2.0이고 9B 변형은 비상업 라이선스다. 받을 때 구분할 것. [원문]
- 이 PC에서: 그대로 가능 (공식 저장소 기준 약 8GB).
- 링크: [모델 카드](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)

### Qwen-Image (원본 20B)
- 역할: 이미지 안에 글자(카피, 로고 문구)를 넣어야 할 때.
- 추천 이유: 글자 표현이 강하고 Apache 2.0. 다만 후속 2.1 버전은 비상업 라이선스로 보도됐으니 원본을 쓴다. [스니펫]
- 이 PC에서: 양자화하면 가능 (GGUF Q4 약 12~13GB로 보도).
- 링크: [모델 카드](https://huggingface.co/Qwen/Qwen-Image)

## 영상

### Wan 2.2 14B (I2V)
- 역할: 본편 컷 생성. 키비주얼 이미지를 넣어 5초 안팎의 움직임을 만든다.
- 추천 이유: 2026년 11월 기준 로컬 추천 1순위로 꼽힌다. 카메라 지시를 정확히 따르고 Apache 2.0이라 광고에 쓰기 안전하다. Wan 2.5 이후 버전은 가중치가 공개되지 않았다. [스니펫]
- 이 PC에서: 미확인, 직접 돌려 봐야 한다. Apache 2.0은 공식 저장소에서 확인했다. [원문] 다만 공식 스크립트는 I2V 14B에 VRAM 80GB, 5B 모델에 24GB를 요구한다. [원문] 16GB에서 도는 것은 ComfyUI의 FP8·GGUF 양자화와 오프로드 덕이고, 커뮤니티 평가는 "16GB는 빠듯, 부족하면 GGUF Q4~Q6"이다. [스니펫] 안 되면 5B 모델(Wan2.2-TI2V-5B)부터 시작한다.
- 링크: [ComfyUI 가이드](https://docs.comfy.org/tutorials/video/wan/wan2_2) · [모델 카드](https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B)

### LTX-2.5 (시험 후보)
- 역할: 빠른 초안과, 소리가 같이 필요한 컷. 영상과 맞는 오디오를 한 번에 만들고 여러 컷을 이어서 뽑는다.
- 추천 이유: ComfyUI 기본 템플릿이 INT8 압축 파일을 쓴다. 연매출 1,000만 달러 미만이면 무료로 상업 이용할 수 있고, AI 생성 표시 의무는 사용자 책임이다. [원문]
- 이 PC에서: 양자화·오프로드하면 가능할 수 있으나 미확인. 같은 RTX 5080 16GB에서 5초 컷(1344×768)을 29.2초에 뽑은 보고가 있지만 시스템 RAM을 37.2GiB 썼다. [스니펫] 32GB로는 넘칠 수 있으니 짧고 작은 컷부터 시험한다. 메모리가 부족하면 VAE를 `ltx-2.5-video-vae-conv-bf16`으로 바꾼다. [원문] 전작 LTX-2.3은 이 모델이 안 될 때의 대안이다.
- 보기: [공식 템플릿 결과 영상](https://raw.githubusercontent.com/Comfy-Org/workflow_templates/main/output/video_ltx2_5_t2v.mp4)
- 링크: [ComfyUI 문서](https://docs.comfy.org/tutorials/video/ltx/ltx-2-5) · [약관 동의 페이지](https://huggingface.co/Lightricks/LTX-2.5) · [LTX-2.3 저장소](https://github.com/Lightricks/LTX-2)

### MoBack-Turbo (배경 교체, 시험 후보)
- 역할: 직접 찍은 제품·인물 영상의 배경을 바꾸고 조명을 맞춘다.
- 추천 이유: 마스크 작업이 필요 없고 4단계 만에 끝난다. Apache 2.0. [원문]
- 이 PC에서: 양자화·오프로드하면 가능할 것으로 보이나 미확인. 12~23GB용 `ultra_low_vram` 설정이 있지만 파일이 약 52GB이고 RAM 요구량이 적혀 있지 않다. [원문]
- 보기: [전후 비교 데모](https://orange-3dv-team.github.io/MoBack/)
- 링크: [ComfyUI 노드](https://github.com/ShaoDingBao/ComfyUI-MoBack)

### ComfyUI-Steppe (업스케일, 먼저 시험할 것)
- 역할: 생성 결과를 그림으로 풀기 전 단계에서 해상도와 프레임 수를 2배로 올린다.
- 추천 이유: 필요 VRAM이 문서에 적혀 있고(4096px 출력에 약 1.2GB) Wan 2.2 14B, Qwen-Image, FLUX.2 klein을 지원해 이 구성과 바로 맞는다. 코드는 MIT. 업스케일러 가중치의 라이선스는 미확인이라 납품 전에 모델 카드를 확인한다. Wan 2.2 5B 모델은 지원하지 않는다. [원문]
- 이 PC에서: 그대로 가능. VAE 디코드가 병목이라 `VAE Decode (Tiled)`를 쓴다.
- 보기: [README의 비교 영상](https://github.com/tensorforger/ComfyUI-Steppe) · [데모 Space](https://huggingface.co/spaces/TensorForger/Steppe)
- 링크: [저장소](https://github.com/tensorforger/ComfyUI-Steppe)

### SeedVR2 (업스케일)
- 역할: 720p로 뽑은 컷을 납품 해상도로 올리는 마무리 단계.
- 추천 이유: 커뮤니티 워크플로 묶음에서 2배 디테일 업스케일의 표준으로 쓰인다. [스니펫] W49 리포트의 Kandinsky Video SR 2.0(MIT)이 대안이다.
- 이 PC에서: 미확인. 7B 모델이라 타일 분할이나 양자화가 필요할 수 있다.
- 링크: [저장소](https://github.com/ByteDance-Seed/SeedVR) · [검증된 워크플로 묶음](https://github.com/pjazdzyk/sns-comfy-ui-workflows)

### InfiniteTalk (립싱크)
- 역할: 인물이 말하는 컷. 음성 파일에 맞춰 입 모양을 만든다.
- 추천 이유: ComfyUI 공식 허브에 오디오 기반 립싱크 워크플로가 올라와 있다. LTX-2.3의 이미지+음성 워크플로가 대안이다. [스니펫] 화제가 된 Vidu S3는 한국이 사용 제외 지역이라 쓰지 않는다. [원문]
- 이 PC에서: 미확인. Wan 2.1 기반이라 양자화 버전을 찾아야 할 가능성이 크다.
- 링크: [저장소](https://github.com/MeiGen-AI/InfiniteTalk) · [Comfy 워크플로](https://comfy.org/hub/workflows/audio-driven-character-lip-sync-video-1eab7aa23f6a/)

## 음성·음악

### Qwen3-TTS (내레이션)
- 역할: 광고 내레이션과 대사. 짧은 참조 음성으로 목소리를 복제한다.
- 추천 이유: 지원 언어 10개에 한국어가 명시돼 있고, 3초 분량의 참조 음성으로 목소리를 복제한다. Apache 2.0. [원문] 한국어 품질을 직접 비교한 자료는 찾지 못했다. 본인이나 동의받은 사람의 목소리만 복제할 것.
- 보기: [데모 Space](https://huggingface.co/spaces/Qwen/Qwen3-TTS)
- 이 PC에서: 그대로 가능. 영상 모델에 비해 훨씬 가볍다.
- 링크: [저장소](https://github.com/QwenLM/Qwen3-TTS)

### VoxCPM2 (한국어 비교 후보)
- 역할: Qwen3-TTS와 같은 대본을 읽혀 비교할 두 번째 내레이션 모델.
- 추천 이유: 30개 언어에 한국어가 들어 있고 Apache 2.0이다. 제작사 시험표에서 한국어 목소리 유사도는 83.3으로 Qwen3-TTS(79.9)보다 높고, 받아쓰기 오류율은 1.96%로 Qwen3-TTS(1.76%)보다 조금 나쁘다. [원문]
- 이 PC에서: 그대로 가능. 약 8GB VRAM. [원문]
- 보기: [음성 샘플 페이지](https://openbmb.github.io/voxcpm2-demopage/)
- 링크: [저장소](https://github.com/OpenBMB/VoxCPM)

### IndexTTS-2 (비교 대상)
- 역할: 영어·일본어 내레이션의 비교 대상. 한국어용으로는 권하지 않는다.
- 추천 이유: 공식 README의 지원 언어에 한국어가 없다(중국어, 영어, 일본어, 스페인어, 아랍어). 라이선스는 Apache가 아니라 bilibili Model Use License이고, 상업 이용 시 연락하라고 안내한다. [원문] 지난주의 "한국어에 권한다"는 블로그 요약은 원문과 맞지 않았다.
- 이 PC에서: 그대로 가능할 것으로 보이나 미확인.
- 보기: [샘플 페이지](https://index-tts.github.io/index-tts2.github.io/)
- 링크: [저장소](https://github.com/index-tts/index-tts)

### faster-whisper + 한국어 turbo (STT)
- 역할: 촬영본·참고 영상 받아쓰기와 자막 생성.
- 추천 이유: NVIDIA GPU에서는 faster-whisper가 가장 빠른 실행기로 꼽힌다. 한국어로 파인튜닝한 large-v3-turbo가 원본보다 오류가 적다고 제작자가 보고했다. 독립된 한국어 비교는 없다. [스니펫]
- 이 PC에서: 그대로 가능.
- 링크: [faster-whisper](https://github.com/SYSTRAN/faster-whisper) · [한국어 turbo 모델](https://huggingface.co/ghost613/faster-whisper-large-v3-turbo-korean)

### ACE-Step 1.5 (음악)
- 역할: 광고 배경음악과 징글.
- 추천 이유: 라이선스는 MIT라 상업 이용이 가능하다. [원문] 지난주에 Apache 2.0이라고 적은 것은 틀렸다. ComfyUI가 기본 지원한다. [스니펫] 한국어 가사 지원은 명시돼 있지 않다. 효과음(폴리) 전용 오픈 모델은 확인하지 못했다.
- 이 PC에서: 그대로 가능. 기본 모델은 VRAM 4GB 미만부터 돌고, XL은 오프로드하면 12GB다. [원문]
- 보기: [데모 Space](https://huggingface.co/spaces/ACE-Step/Ace-Step-v1.5) · [샘플 페이지](https://ace-step.github.io/ace-step-v1.5.github.io/)
- 링크: [저장소](https://github.com/ACE-Step/ACE-Step-1.5) · [ComfyUI 문서](https://docs.comfy.org/tutorials/audio/ace-step/ace-step-v1-5)

### ACE Music V1 Flash (노래가 있는 음악, 시험 후보)
- 역할: 가사가 있는 징글과 노래. 배경음악만 필요하면 라이선스가 단순한 ACE-Step 1.5를 쓴다.
- 추천 이유: 30개 언어로 최대 10분을 노래하고 ComfyUI 0.49.0부터 기본 지원한다. [원문] 상업 이용은 가능하지만 출처 표기가 필요하다고 한다. [스니펫] 한국어 발음은 미확인이다.
- 이 PC에서: 그대로 가능. 전용 앱 기준 VRAM 8GB부터, ComfyUI용 파일은 6.92GB. [원문]
- 보기: [샘플 페이지](https://acemusic.ai/acemusic-v1-flash/)
- 링크: [저장소](https://github.com/ACE-Music/ACE-Music-V1-Flash) · [ComfyUI 문서](https://docs.comfy.org/tutorials/audio/ace-music/ace-music-v1-flash)

## 자체 LLM

### 1단계 — 로컬에서 돌리기 (Ollama + Open WebUI)
- 역할: 광고 컨셉, 대본, 숏리스트, 영상 프롬프트 작성. 인터넷과 과금 없이 쓴다.
- 추천 이유: 16GB에서 가장 많이 권하는 기본값은 gpt-oss:20b다(Ollama 기본 파일 14GB). Gemma 4 26B-A4B(QAT, 약 15GB)가 두 번째 선택지다. [스니펫] 비교 후보는 둘이다. Qwen4-35B-A3B는 RTX 5080 16GB에서 압축판으로 초당 약 120토큰이라는 보고가 있고, Muse Glimmer 1.5 30B는 약 12.4GB짜리 3비트 판이 16GB 카드용으로 권장된다. [스니펫] 둘 다 한국어 평가를 찾지 못해, 직접 비교하기 전까지 기본값은 바꾸지 않는다.
- 이 PC에서: 그대로 가능. 실측: gpt-oss:20b가 초당 약 178토큰. ComfyUI와 동시에는 못 쓰니, 이미지를 만들기 전에 `ollama stop gpt-oss:20b`로 내린다.
- 링크: [gpt-oss](https://ollama.com/library/gpt-oss) · [Ollama](https://ollama.com/) · [Open WebUI](https://github.com/open-webui/open-webui)

### 2단계 — 내 자료를 읽게 하기 (RAG)
- 역할: 브랜드 가이드, 지난 대본, 이 저장소의 주간 리포트를 넣어 두고 그 내용을 근거로 답하게 한다.
- 추천 이유: 모델을 다시 학습시키지 않아도 "내 것을 아는 LLM"이 된다. 자료가 바뀌는 일에는 파인튜닝보다 RAG를 먼저 쓰라는 것이 공통된 조언이다. Open WebUI에 문서 업로드 기능이 들어 있다. [스니펫]
- 이 PC에서: 그대로 가능.
- 링크: [Open WebUI](https://github.com/open-webui/open-webui)

### 3단계 — 내 말투로 길들이기 (QLoRA 파인튜닝)
- 역할: 내 광고 카피 스타일이나 프롬프트 작성법을 모델에 학습시킨다.
- 추천 이유: Unsloth Studio가 코드 없이 학습하고 GGUF로 내보내는 화면을 제공한다. 내보낸 모델은 Ollama에서 바로 쓴다. [스니펫]
- 이 PC에서: 7~8B 모델은 가능(학습에 8~10GB). 13~14B는 빠듯하고, 27B 이상은 불가. 학습 예시가 최소 수백 개는 있어야 의미가 있다.
- 링크: [Unsloth 가이드](https://unsloth.ai/docs/get-started/fine-tuning-llms-guide)

### 하지 않는 것 — 처음부터 만들기
- 역할: 모델을 백지에서 학습시키는 것.
- 추천 이유: 쓸 만한 LLM의 사전 학습은 GPU 수백~수천 대 규모의 일이다. 개인 PC에서의 "자체 LLM"은 공개 모델을 받아 위 세 단계로 내 것으로 만드는 것을 뜻한다.
- 이 PC에서: 불가.

## 한계와 다음 업그레이드

- **유료 서비스가 아직 앞서는 곳**: 긴 컷, 복잡한 인물 연기, 한 번에 나오는 1080p 이상 화질. 로컬과 최상위 유료 모델을 직접 비교한 자료는 찾지 못했다. 로컬을 기본으로 하고 안 나오는 핵심 컷에만 크레딧을 쓰는 것이 현실적이다.
- **RAM 64GB 증설**: 큰 모델의 오프로드가 가능해지고 ComfyUI의 모델 교체가 빨라진다. 가장 먼저 할 업그레이드다.
- **VRAM 24GB 이상**: Wan 14B 무양자화, 27B급 LLM 파인튜닝은 GPU를 바꾸기 전에는 불가.
- **확인이 필요한 것**: LTX-2.5와 MoBack이 RAM 32GB에서 버티는지, SeedVR2·InfiniteTalk의 실제 VRAM, 한국어 TTS와 노래의 발음 품질. 모두 직접 돌려 봐야 결론이 난다.
