# 허깅페이스 사용법

이름: 허깅페이스 사용법
기호: HF
갱신: 2026-12-01
헤드라인: 허깅페이스에서 쓸 모델을 고르는 법
요약: 새 오픈 모델은 거의 전부 허깅페이스에 먼저 올라온다. 무엇이 뜨는지 보고, 내 PC에서 돌아가는지 판단하고, 안전하게 받는 데 필요한 것만 추렸다.

> 화면 구성과 버튼 이름은 사이트 개편으로 바뀔 수 있다. 여기 적은 것은 2026년 중반까지의 화면 기준이고, 리서치 환경에서 사이트를 직접 열어 확인하지는 못했다.

## 한눈에

- **허깅페이스는 모델의 앱스토어다.** 연구소와 회사가 모델 파일(가중치)을 올리고, 누구나 받아 간다. 계정 없이도 대부분 받을 수 있다.
- **볼 것은 세 가지뿐이다.** 라이선스(광고에 써도 되나), 파일 크기(16GB에 들어가나), 받는 방법(ComfyUI가 지원하나).
- **받기 전에 Space로 먼저 써 본다.** 인기 모델은 브라우저에서 바로 돌려 볼 수 있는 데모가 붙어 있다. 30GB를 받기 전에 결과물부터 확인한다.
- **직접 받을 일은 많지 않다.** ComfyUI 템플릿이 필요한 파일을 알맞은 폴더에 받아 준다. 허깅페이스는 주로 고르고 확인하는 곳이다.

## 트렌드를 확인하는 순서

트렌드는 한 곳에서 보지 않는다. 같은 모델을 네 곳에서 차례로 확인하면 "나왔다"와 "쓸 만하다"가 구분된다.

- **1. 허깅페이스 — 무엇이 나왔나.** Trending 순위에 오르면 실제로 받아 쓸 수 있는 파일이 있다는 뜻이다. 발표만 있고 파일이 없는 모델은 여기에 없다.
- **2. GitHub — 어떻게 쓰나.** 모델 카드의 저장소 링크를 따라가 README의 요구 사양, 설치법, 라이선스 원문을 본다.
- **3. Reddit·X — 실제로 어떤가.** r/LocalLLaMA, r/comfyui, r/StableDiffusion에서 모델 이름을 검색한다. "16GB에서 몇 분 걸렸다" 같은 후기는 여기에만 있다.
- **4. Civitai·ComfyUI 템플릿 — 바로 쓸 워크플로가 있나.** 템플릿이나 공유 워크플로가 있으면 주말 안에 써 볼 수 있다. 없으면 한두 주 기다리는 편이 낫다.
- **주간 리포트가 하는 일**이 이 순서다. 1번과 2번은 매주 자동 수집하고, 3번과 4번은 검색으로 보강한다. 직접 볼 때는 아래 10분 루틴이면 충분하다.

## 10분 루틴

| 단계 | 준비물 | 소요 | 링크 |
|---|---|---|---|
| **전체 Trending 훑기.** 상위 20개에서 낯선 이름만 본다. 이름 옆의 작업 종류(Text-to-Video 등)와 하트 수를 같이 본다. 올라온 지 며칠 안 됐는데 하트가 많으면 주목할 모델이다. | 없음 | 3분 | [Trending 모델](https://huggingface.co/models?sort=trending) |
| **내 분야만 걸러 보기.** 왼쪽 Tasks에서 작업 종류를 고르면 그 분야 순위만 나온다. 아래 링크는 이미 걸러 둔 주소다. | 없음 | 4분 | [이미지→영상](https://huggingface.co/models?pipeline_tag=image-to-video&sort=trending) · [텍스트→영상](https://huggingface.co/models?pipeline_tag=text-to-video&sort=trending) · [텍스트→이미지](https://huggingface.co/models?pipeline_tag=text-to-image&sort=trending) · [음성 합성](https://huggingface.co/models?pipeline_tag=text-to-speech&sort=trending) · [이미지→3D](https://huggingface.co/models?pipeline_tag=image-to-3d&sort=trending) |
| **Spaces에서 써 보기.** 뜨는 데모를 브라우저에서 바로 돌려 본다. 대기열이 길면 인기가 있다는 뜻이다. | 무료 계정 (일부 데모) | 3분 | [Trending Spaces](https://huggingface.co/spaces?sort=trending) |

## 모델 페이지 읽는 법

모델 이름을 누르면 나오는 페이지다. 번호 순서대로 보면 1분 안에 받을지 말지 정할 수 있다.

<!--html
<div class="anat" role="img" aria-label="모델 페이지 구조도">
<div class="an-head"><span class="an-n">1</span><b>Wan-AI</b> / <b>Wan2.2-I2V-A14B</b><i>♥ 좋아요 수</i></div>
<div class="an-tags"><span class="an-n">2</span><em>Image-to-Video</em><em>Diffusers</em><em>Safetensors</em><em class="hot">License: apache-2.0</em></div>
<div class="an-tabs"><span class="on">Model card</span><span><span class="an-n">4</span>Files and versions</span><span><span class="an-n">6</span>Community</span></div>
<div class="an-body">
<div class="an-card"><span class="an-n">3</span><u></u><u></u><u class="s"></u><u></u><u class="s"></u><small>모델 카드 본문: 요구 사양, 사용법, 예시</small></div>
<div class="an-side"><div><small>Downloads last month</small><b>지난달 다운로드 수</b></div><div class="btn">Use this model</div><div><span class="an-n">5</span><small>Spaces using this model</small><b>써 볼 수 있는 데모</b></div></div>
</div>
</div>
html-->

- **1. 올린 곳 / 모델 이름.** 앞부분이 올린 조직이다. 원 제작사(Wan-AI, black-forest-labs, Qwen 등)인지, 다른 사람이 다시 올린 것인지 구분한다. 같은 이름의 재업로드가 많다.
- **2. 태그.** 작업 종류와 **License**를 본다. apache-2.0과 mit는 광고에 써도 된다. `other`나 회사 이름이 붙은 라이선스는 본문을 읽어야 하고, `cc-by-nc`처럼 nc가 붙으면 상업 이용 불가다.
- **3. 모델 카드.** 제작자가 쓴 설명서다. "VRAM", "GPU", "Requirements"를 찾아 요구 사양을 본다. 수치가 없으면 4번의 파일 크기로 짐작한다.
- **4. Files and versions.** 실제 파일 목록과 크기다. 여기서 받을 파일을 고른다. 아래 "받기 전에 확인할 것"의 대부분을 이 탭에서 본다.
- **5. Spaces.** 이 모델을 쓰는 데모 목록이다. 받기 전에 여기서 결과물을 먼저 본다.
- **6. Community.** 사용자 질문과 오류 제보가 모인다. "16GB", "OOM"(메모리 부족)으로 검색하면 내 사양에서 되는지 답이 있는 경우가 많다.

## 받기 전에 확인할 것

### 라이선스
- 보는 곳: 태그의 License, 그리고 파일 목록의 LICENSE 파일.
- 판단: apache-2.0, mit는 상업 이용 가능. 그 밖에는 본문을 읽는다. 특히 "Territory", "Excluded" 항목에 대한민국이 들어 있는지 확인한다. MiniMax H3 Image가 그런 사례였다.
- 이 PC에서: 해당 없음. 다만 광고에 쓸 모델이라면 이 확인이 가장 먼저다.

### 파일 크기와 VRAM
- 보는 곳: Files and versions 탭의 파일 크기.
- 판단: 모델 본체 파일이 VRAM보다 작아야 한다. 텍스트 인코더와 작업 공간이 따로 필요하므로 여유를 둔다.
- 이 PC에서: 경험칙으로 본체 파일이 12~13GB 이하면 무난하고, 14~16GB면 빠듯하며, 그 이상이면 아래의 양자화 버전을 찾는다.

### 양자화 버전
- 보는 곳: 파일 이름의 `fp8`, `Q4_K_M`, `GGUF`, `nvfp4` 같은 꼬리표. 원본 저장소에 없으면 모델 이름 뒤에 GGUF나 fp8을 붙여 검색한다.
- 판단: 양자화는 숫자의 정밀도를 낮춰 파일을 줄인 것이다. 품질이 조금 내려가는 대신 작은 VRAM에 들어간다. 영상·이미지 모델은 fp8, LLM은 GGUF의 Q4~Q5가 흔한 타협점이다.
- 이 PC에서: 14B급 영상 모델과 20B 이상 LLM은 양자화 버전이 사실상 필수다. nvfp4는 RTX 50 시리즈 전용이라 5080에서 쓸 수 있다.

### 파일 형식
- 보는 곳: 파일 확장자.
- 판단: `.safetensors`와 `.gguf`는 안전한 형식이다. `.ckpt`, `.pt`, `.bin`, `.pkl`은 열 때 코드가 실행될 수 있으니 원 제작사 것이 아니면 받지 않는다.
- 이 PC에서: safetensors나 GGUF가 있으면 그것만 받는다.

### 접근 제한 (Gated)
- 보는 곳: 페이지 위쪽의 "You need to agree to share your contact information" 같은 안내.
- 판단: 계정으로 로그인해 약관에 동의해야 받을 수 있는 모델이다. 대부분 바로 승인되지만 수동 승인인 경우도 있다.
- 이 PC에서: 무료 계정을 만들어 두면 된다. ComfyUI에서 받을 때 토큰을 요구하면 계정 설정의 Access Tokens에서 읽기 전용 토큰을 만든다.

### ComfyUI 지원
- 보는 곳: `Comfy-Org` 조직이 올린 같은 이름의 저장소, 그리고 ComfyUI 템플릿 목록.
- 판단: Comfy-Org가 다시 묶어 올린 파일(Repackaged)이 있으면 ComfyUI가 정식 지원한다는 뜻이고, 그 파일을 받는 것이 가장 쉽다.
- 이 PC에서: 템플릿이 있는 모델부터 쓴다. 커스텀 노드를 따로 깔아야 하는 모델은 나중으로 미룬다.

## 내려받는 방법

### ComfyUI 템플릿으로 받기 (권장)
- 방법: ComfyUI에서 템플릿을 열면 빠진 모델을 알려 주고 Download 버튼을 보여 준다.
- 장점: 어떤 파일을 어느 폴더에 둘지 고민할 필요가 없다. 처음에는 이 방법만 쓴다.
- 이 PC에서: 모델 폴더를 F: 드라이브로 지정해 둔 뒤 사용한다.

### 브라우저에서 파일 받기
- 방법: Files and versions 탭에서 파일 이름 옆의 내려받기 아이콘을 누른다. 받은 파일을 ComfyUI 모델 폴더의 알맞은 하위 폴더에 옮긴다.
- 폴더: 영상·이미지 본체는 `diffusion_models`, 텍스트 인코더는 `text_encoders`, VAE는 `vae`, LoRA는 `loras`, 한 파일로 묶인 구형 모델은 `checkpoints`.
- 이 PC에서: 템플릿이 없는 모델이나 양자화 버전을 골라 받을 때 쓴다. 어느 폴더인지는 모델 카드나 워크플로 설명에 적혀 있다.

### 명령줄로 받기
- 방법: `pip install -U huggingface_hub` 후 `hf download 조직/모델이름 파일이름 --local-dir F:\ComfyUI-models\diffusion_models`
- 장점: 큰 파일을 받다가 끊겨도 이어받는다. 여러 파일을 한 번에 받을 수 있다.
- 이 PC에서: 30GB 이상을 받을 때 유용하다. PC의 Claude에게 시키면 된다.

## 용어

- **파라미터 (5B, 14B)**: 모델의 크기. B는 10억이다. 클수록 대체로 품질이 좋고 VRAM을 많이 쓴다.
- **가중치 (weights)**: 모델 파일 그 자체. "오픈 웨이트"는 이 파일을 받을 수 있다는 뜻이다.
- **safetensors / GGUF**: 안전한 모델 파일 형식. 이미지·영상 모델은 주로 safetensors, LLM은 GGUF를 쓴다.
- **양자화 (fp8, Q4, nvfp4)**: 정밀도를 낮춰 파일을 줄인 버전.
- **LoRA**: 본체 모델에 덧붙이는 작은 추가 파일. 특정 화풍, 인물, 제품을 학습시킬 때 쓴다.
- **Space**: 브라우저에서 모델을 돌려 보는 데모 페이지.
- **Gated**: 로그인과 약관 동의가 필요한 모델.
- **I2V / T2V / TTS / ASR**: 이미지→영상, 텍스트→영상, 음성 합성, 음성 인식.
