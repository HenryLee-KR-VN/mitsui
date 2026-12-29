# 주간 AI·3D·디지털 트윈 트렌드 리서처

AI 시네마/광고/애니메이션, 3D, 디지털 트윈, 로컬 AI 모델의 새 소식을 매주 조사해 한국어 리포트로 남깁니다.

## 리포트

<!-- 최신 리포트가 위로 오게 추가 -->
- [2026-W53](reports/2026-W53.md) — 3주 합본. 영상 배경 교체 MoBack-Turbo, LTX-2.5 재평가, 노래하는 ACE Music V1 Flash, 메시 텍스처 GameAsset-Tex-4B, Vidu S3 한국 제외 확인
- [2026-W50](reports/2026-W50.md) — Qwen4-35B-A3B 공개, 잠재공간 업스케일러 Steppe, Direct3D-V3로 이미지→디테일 메시, MiniMax H3 계열 전체 한국 제외 확인
- [2026-W49](reports/2026-W49.md) — 3D 스플랫 도구 3종(PERF-GS, Splat Repair, LichtFeld for Blender), MiniMax H3 라이선스의 한국 제외, Cosmos 3 Nano 12GB 구동, Inkling 2 Mini

## 내 PC 구성

[stack.md](stack.md) — RTX 5080 16GB 기준으로 이미지, 영상, 음성, LLM을 로컬에서 돌리는 현재 권장 구성. 매주 리포트와 함께 갱신됩니다.

## 가이드

- [ComfyUI 사용법](guides/comfyui.md) — 워크플로 읽는 법, 처음 30분, 자주 만지는 값, 막혔을 때
- [딱이 1화 제작 노트](guides/ttagi-ep1.md) — 영상 대본과 로컬 영상 모델 테스트 순서표
- [허깅페이스 사용법](guides/huggingface.md) — 트렌드 확인 순서, 모델 페이지 읽는 법, 받기 전에 확인할 것

## 허깅페이스 트렌드 대시보드

https://claude.ai/artifact/NDtyxDr5RUB8ptRMh3s1Ks (소유자만 열람) — 분야별 Trending 순위와 신규 모델 비중. 데이터는 `scripts/hf_dashboard_data.py`가 주간 수집분에서 만들고, 페이지 원본 사본은 `dashboard/index.html`에 있습니다.

## 동작 방식

1. **수집** — GitHub Actions `weekly-collect`가 매주 월요일 05:17(KST)에 `scripts/collect.py`를 실행해 1차 소스를 `data/YYYY-Www.md`(읽기용)와 `.json`으로 커밋합니다.
2. **리서치** — Claude 예약 작업이 원자료를 읽고 웹 검색으로 보강해 `reports/YYYY-Www.md`를 씁니다. 지침은 [CLAUDE.md](CLAUDE.md), 형식은 [reports/TEMPLATE.md](reports/TEMPLATE.md).

## 수집 소스 (`sources.json`)

| 분야 | 소스 |
|---|---|
| 로컬 AI 모델 | Hugging Face Trending(전체·태스크별·Spaces), r/LocalLLaMA |
| AI 영상·이미지 | r/comfyui, r/StableDiffusion, r/aivideo, Civitai 주간 상위, ComfyUI Blog |
| 3D | r/GaussianSplatting, r/blender, r/unrealengine, Blender Developers Blog |
| 디지털 트윈·피지컬 AI | NVIDIA Developer Blog, NVIDIA Blog, r/robotics |
| 큐레이션 | GeekNews, TLDR AI, Hacker News |
| 논문·코드 | arXiv 키워드 검색, GitHub 신규 인기 저장소 |

소스를 추가·삭제하려면 `sources.json`만 고치면 됩니다. 수동 실행은 Actions 탭에서 `weekly-collect` → Run workflow, 또는 로컬에서 `python scripts/collect.py`.

## 알려진 한계

- Reddit은 GitHub Actions IP를 차단(HTTP 429)해 자동 수집이 되지 않습니다. 원자료의 `수집 실패` 항목으로 남고, 리서치 단계에서 웹 검색으로 대체 조사합니다.
- X(트위터)는 수집 대상이 아니며 리서치 단계에서 검색으로 다룹니다.
