# 내 PC 구성

갱신: 2026-12-01
사양: RTX 5080 16GB · Ryzen 7 7800X3D · RAM 32GB · Windows
헤드라인: 5080 한 대로 꾸리는 로컬 광고 스튜디오
요약: 이미지, 영상, 음성, 음악, 업스케일, LLM까지 크레딧 없이 이 PC에서 돌리는 현재 권장 구성이다. 매주 리포트에서 더 나은 선택지가 확인되면 이 문서를 고친다.

> **확인 수준 표기** — 이 구성은 2026-12-01 웹 검색으로 잡은 초안이다. 리서치 환경에서 모델 카드 원문을 열 수 없어 대부분 검색 결과 요약에 기댔다. VRAM 수치와 라이선스는 내려받기 전에 모델 카드에서 다시 확인해야 한다.
> - **[원문]** 공식 저장소·문서를 직접 확인한 내용.
> - **[스니펫]** 검색 결과 요약으로만 확인한 내용.

## 구성 한눈에

- **모든 것은 ComfyUI 하나에서 돈다.** 이미지, 영상, 립싱크, 업스케일, 음악까지 같은 프로그램의 워크플로로 처리한다. 따로 설치하는 것은 LLM(Ollama)과 편집(DaVinci Resolve)뿐이다.
- **16GB의 규칙은 "한 번에 하나".** 영상 모델과 LLM을 동시에 올릴 수 없다. LLM으로 대본과 프롬프트를 먼저 뽑고, 내린 뒤 ComfyUI를 돌린다.
- **영상은 Wan 2.2가 기본, LTX는 초안용.** Wan은 느리지만 움직임과 카메라 지시를 잘 따르고 Apache 2.0이다. LTX는 훨씬 빠르고 소리까지 만들지만 16GB에서의 구동 조건은 출처가 엇갈린다.
- **라이선스를 먼저 본다.** MiniMax H3 계열과 일부 Tencent 모델은 한국을 사용 제외 지역으로 둔다. 광고에 쓸 것은 Apache 2.0·MIT 모델로 고른다.
- **RAM 32GB가 병목이다.** 큰 모델을 GPU와 RAM에 나눠 싣는 방식은 64GB를 전제로 한 경우가 많다. 64GB 증설이 가장 값싼 업그레이드다.

## 설치 순서

| 단계 | 준비물 | 소요 | 링크 |
|---|---|---|---|
| **ComfyUI Desktop 설치.** 모델 폴더를 여유 공간이 큰 F: 드라이브로 지정한다. D:는 9GB뿐이라 쓰지 않는다. | NVIDIA 최신 드라이버 | 30분 | [ComfyUI 다운로드](https://www.comfy.org/download) · [공식 문서](https://docs.comfy.org/) |
| **키비주얼 한 장 만들기.** 템플릿에서 Z-Image-Turbo 워크플로를 열어 광고 제품 컷을 뽑는다. 여기서 구도와 조명을 정해야 영상이 따라온다. | 모델 약 10~20GB(미확인) | 1시간 | [Z-Image-Turbo](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo) |
| **그 이미지를 5초 영상으로.** Wan 2.2 I2V 템플릿에 키비주얼을 넣고 카메라 움직임을 글로 지시한다. 처음에는 480~720p로 시험한다. | 모델 약 30GB(FP8 두 개, 미확인) | 2~3시간 (다운로드 포함) | [Wan 2.2 ComfyUI 가이드](https://docs.comfy.org/tutorials/video/wan/wan2_2) |
| **목소리와 음악 붙이기.** Qwen3-TTS로 내레이션을, ACE-Step 1.5로 배경음악을 만든다. | 모델 각 수 GB(미확인) | 2시간 | [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) · [ACE-Step ComfyUI 문서](https://docs.comfy.org/tutorials/audio/ace-step/ace-step-v1-5) |
| **편집과 색보정.** 컷을 DaVinci Resolve 무료판에서 잇고 색을 맞춘다. 시네마틱한 인상의 절반은 여기서 나온다. | 없음 | 2시간 | [DaVinci Resolve](https://www.blackmagicdesign.com/products/davinciresolve) |
| **로컬 LLM 올리기.** Ollama로 모델을 받고 Open WebUI로 대화창을 붙인다. 광고 대본, 숏리스트, 영상 프롬프트를 여기서 쓴다. | 모델 약 13~16GB | 1시간 | [Ollama](https://ollama.com/) · [Open WebUI](https://github.com/open-webui/open-webui) |

## 이미지 (키비주얼)

### Z-Image-Turbo
- 역할: 광고의 첫 프레임이 될 제품·인물 컷 생성. 영상 품질은 이 한 장의 품질을 넘지 못한다.
- 추천 이유: 6B 모델이라 16GB에 여유 있게 들어가고 몇 스텝 만에 나온다. Apache 2.0. [스니펫]
- 이 PC에서: 그대로 가능.
- 링크: [모델 카드](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo)

### FLUX.2 [klein] 4B
- 역할: Z-Image와 번갈아 쓰는 두 번째 이미지 모델. 이미지 편집(제품 교체, 배경 변경)에 쓴다.
- 추천 이유: Black Forest Labs 모델 중 Apache 2.0인 것은 4B 변형뿐이라고 한다. 9B 변형은 비상업 라이선스이니 받을 때 구분할 것. [스니펫]
- 이 PC에서: 그대로 가능 (약 13GB로 보도).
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
- 이 PC에서: 양자화하면 가능. FP8 전문가 모델이 각 14.29GB라 16GB에 빠듯하게 들어간다. 한 컷에 12~18분이 걸린다는 시험 결과가 있으니 느린 것을 전제로 한다. [스니펫]
- 링크: [ComfyUI 가이드](https://docs.comfy.org/tutorials/video/wan/wan2_2) · [모델 카드](https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B)

### LTX-2.3
- 역할: 빠른 초안과, 소리가 같이 필요한 컷. 영상과 맞는 오디오를 한 번에 만드는 오픈 모델이다.
- 추천 이유: Wan보다 10배 이상 빠르다는 시험이 있어 구도와 타이밍을 잡는 데 좋다. 움직임이 많으면 질감이 뭉개진다는 평가가 있다. 커뮤니티 라이선스라 상업 조건을 확인해야 한다. [스니펫]
- 이 PC에서: 조건부. 5080(Blackwell) 전용 NVFP4 양자화로 16GB에서 돈다는 출처와 24~32GB가 필요하다는 출처가 엇갈린다. 직접 돌려 보고 판단할 것. 후속 LTX-2.5는 32GB 요구로 보도돼 불가.
- 링크: [저장소](https://github.com/Lightricks/LTX-2) · [이미지+음성→영상 워크플로](https://comfy.org/workflows/video_ltx2_3_ia2v-adca306765ce/)

### SeedVR2 (업스케일)
- 역할: 720p로 뽑은 컷을 납품 해상도로 올리는 마무리 단계.
- 추천 이유: 커뮤니티 워크플로 묶음에서 2배 디테일 업스케일의 표준으로 쓰인다. [스니펫] W49 리포트의 Kandinsky Video SR 2.0(MIT)이 대안이다.
- 이 PC에서: 미확인. 7B 모델이라 타일 분할이나 양자화가 필요할 수 있다.
- 링크: [저장소](https://github.com/ByteDance-Seed/SeedVR) · [검증된 워크플로 묶음](https://github.com/pjazdzyk/sns-comfy-ui-workflows)

### InfiniteTalk (립싱크)
- 역할: 인물이 말하는 컷. 음성 파일에 맞춰 입 모양을 만든다.
- 추천 이유: ComfyUI 공식 허브에 오디오 기반 립싱크 워크플로가 올라와 있다. LTX-2.3의 이미지+음성 워크플로가 대안이다. [스니펫]
- 이 PC에서: 미확인. Wan 2.1 기반이라 양자화 버전을 찾아야 할 가능성이 크다.
- 링크: [저장소](https://github.com/MeiGen-AI/InfiniteTalk) · [Comfy 워크플로](https://comfy.org/hub/workflows/audio-driven-character-lip-sync-video-1eab7aa23f6a/)

## 음성·음악

### Qwen3-TTS (내레이션)
- 역할: 광고 내레이션과 대사. 짧은 참조 음성으로 목소리를 복제한다.
- 추천 이유: 한국어를 포함한 10개 언어를 지원하고 Apache 2.0. 한국어 품질을 직접 비교한 자료는 찾지 못했다. 본인이나 동의받은 사람의 목소리만 복제할 것. [스니펫]
- 이 PC에서: 그대로 가능. 영상 모델에 비해 훨씬 가볍다.
- 링크: [저장소](https://github.com/QwenLM/Qwen3-TTS)

### IndexTTS-2 (비교 대상)
- 역할: Qwen3-TTS와 같은 문장으로 비교해 더 자연스러운 쪽을 고른다.
- 추천 이유: 한국어·일본어·중국어에 권하는 글이 있으나 한국어 시험 결과는 제시되지 않았다. 라이선스 미확인. [스니펫]
- 이 PC에서: 그대로 가능할 것으로 보이나 미확인.
- 링크: [저장소](https://github.com/index-tts/index-tts)

### faster-whisper + 한국어 turbo (STT)
- 역할: 촬영본·참고 영상 받아쓰기와 자막 생성.
- 추천 이유: NVIDIA GPU에서는 faster-whisper가 가장 빠른 실행기로 꼽힌다. 한국어로 파인튜닝한 large-v3-turbo가 원본보다 오류가 적다고 제작자가 보고했다. 독립된 한국어 비교는 없다. [스니펫]
- 이 PC에서: 그대로 가능.
- 링크: [faster-whisper](https://github.com/SYSTRAN/faster-whisper) · [한국어 turbo 모델](https://huggingface.co/ghost613/faster-whisper-large-v3-turbo-korean)

### ACE-Step 1.5 (음악)
- 역할: 광고 배경음악과 징글.
- 추천 이유: ComfyUI가 기본 지원하고 Apache 2.0이라 상업 이용이 가능하다. [스니펫] 효과음(폴리) 전용 오픈 모델은 이번 조사에서 확인하지 못했다.
- 이 PC에서: 그대로 가능할 것으로 보이나 4B XL 변형의 요구 사양은 미확인.
- 링크: [저장소](https://github.com/ACE-Step/ACE-Step-1.5) · [ComfyUI 문서](https://docs.comfy.org/tutorials/audio/ace-step/ace-step-v1-5)

## 자체 LLM

### 1단계 — 로컬에서 돌리기 (Ollama + Open WebUI)
- 역할: 광고 컨셉, 대본, 숏리스트, 영상 프롬프트 작성. 인터넷과 과금 없이 쓴다.
- 추천 이유: 16GB에서 가장 많이 권하는 기본값은 gpt-oss:20b다. Gemma 4 26B-A4B(QAT, 약 15GB)가 두 번째 선택지다. W49 리포트의 Inkling 2 Mini는 런타임 지원이 정리되면 비교한다. 4비트로 양자화한 더 큰 밀집 모델은 17GB를 넘어 들어가지 않는다. [스니펫]
- 이 PC에서: 그대로 가능. 단, ComfyUI와 동시에는 못 쓴다.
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
- **VRAM 24GB 이상**: LTX-2.5, Wan 14B 무양자화, 27B급 LLM 파인튜닝은 GPU를 바꾸기 전에는 불가.
- **확인이 필요한 것**: LTX-2.3의 16GB 구동 여부, SeedVR2·InfiniteTalk의 실제 VRAM, 한국어 TTS 품질. 모두 직접 돌려 봐야 결론이 난다.
