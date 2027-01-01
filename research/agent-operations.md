# 논문 장부: 여러 AI 에이전트 운영

갱신: 2027-01-01

여러 에이전트로 일을 나누고, 보고받고, 비용을 관리하는 방법에 관한 논문과 공식 기술 글을 쌓는 곳이다.

- 새 항목은 표 맨 위에 더한다. 기존 항목은 지우지 않고, 뒤집힌 결론은 "지금 결론"에서 고친다.
- 확인: **원문** = 원문을 읽음 / **초록** = arXiv 초록과 대조함, 본문은 읽지 않음 / **요약** = 검색 요약으로만 확인. 초록·요약 항목의 수치는 인용하기 전에 본문을 확인한다.

## 지금 결론

1. **비용을 똑같이 맞추면 여러 명이 꼭 낫지는 않다.** 2026년 논문 둘(2609.04217, 2611.17610)이 같은 쪽을 가리킨다. 2512.08296의 "+80.8%"는 나눌 수 있는 일에서 나온 수치라 모든 일에 쓰면 안 된다.
2. **나눌 수 있는 조사는 여럿, 순서가 있는 일은 하나.** (2512.08296, Anthropic 2025-06)
3. **파일을 고치는 손은 하나.** 조사와 검수만 여럿이 돕는다. (Cognition 2026-04)
4. **승인 창을 늘리는 것은 안전장치가 되지 못한다.** 사람은 승인 요청을 거의 모두 통과시킨다. 묻는 횟수를 줄이고 중요한 것만 올린다. 다만 승인 창은 새 요구를 말하는 자리이기도 하므로, 방향을 바꿀 기회는 남긴다. (2612.36092, 2606.08919)
5. **토큰은 일손 수와 대화 길이 양쪽에서 샌다.** (Anthropic 2025-06, Claude Code 비용 문서)

## 논문

| 날짜 | 논문 | 무엇을 밝혔나 | 운영에 쓰면 | 확인 |
|---|---|---|---|---|
| 2026-12-25 | [Solo or Spawn](https://arxiv.org/abs/2612.41716) | 코딩 시스템 8종에 수리 과제 15개. 5종은 스스로 방식을 골라 모두 고쳤지만, 5종 각각에 다른 방식이면 시간이나 비용이 절반 이하인 과제가 있었음 | 나눌지 말지를 에이전트 판단에만 맡기지 않는다 | 초록 |
| 2026-12 | [Who Is Watching Now, LLM or Human?](https://arxiv.org/abs/2612.36092) | 실제 작업 88,787건 분석. 거의 모두 허용하고 파일 수정 거절은 약 3.5%. 거절하며 방향을 바꾼 글의 88%는 처음 말하는 요구 사항이었음 | 결재는 돈·공개·삭제처럼 중요한 것만. 중간에 방향을 바꿀 기회는 남긴다 | 초록 |
| 2026-11 | [More Agents, More Samples, or More Thinking?](https://arxiv.org/abs/2611.17610) | 발표된 연구 9건을 다시 따짐. 계산량을 맞추거나 여러 번 시도하게 한 쪽과 비교하면 여러 에이전트가 평균 0.042 낮음 | 인원을 늘리기 전에 한 명에게 시간을 더 줘 본다 | 초록 |
| 2026-10 | [The Coordination Tax and the Heterogeneity Dividend](https://arxiv.org/abs/2610.37700) | 코딩 과제 135개. 계획·작성·검토 팀은 한 번 호출보다 3.22배 비싸고 3.24배 느리며 더 풀지 못함. 싼 모델을 섞으면 팀 비용은 0.39배가 되지만 정답률이 6.7점 떨어져 여전히 한 번 호출보다 못함 | 한 팀 안에서 섞지 말고, 과제마다 알맞은 모델 하나를 고른다 | 초록 |
| 2026-09 | [At Equal Inference Cost, Multi-Agent Structure Does Not Beat a Single Frozen Agent](https://arxiv.org/abs/2609.04217) | 계획·실행·비평 팀 0.769, 혼자 0.754(p = 0.80). 호출은 1.8배. 작은 모델(7B)로 한 시험 | 역할 이름만 나누는 것으로는 좋아지지 않는다 | 초록 |
| 2026-08 | [AI Agents Push Humans Out of the Loop](https://arxiv.org/abs/2608.23642) | 입장 논문. 사람이 계속 승인하는 방식이 감독에 필요한 주의력과 실력을 떨어뜨린다고 주장 | 검수는 그 일을 아는 쪽에 맡긴다 | 초록 |
| 2026-06 | [Oversight Has a Capacity](https://arxiv.org/abs/2606.08919) | 사람이 지치는 것을 넣은 모형 계산에서, 묻는 횟수가 어느 선을 넘으면 오히려 덜 안전해짐 | 묻는 횟수를 가장 안전한 선에 맞춘다 | 초록 |
| 2026-05 | [CODS 2025 AssetOpsBench 회고](https://arxiv.org/abs/2605.08518) | 산업용 에이전트 대회 회고. 잘한 팀은 새 구조보다 안전장치(답 고르기, 오염 정리, 대체 경로, 맥락 관리)를 고침. "혼자 한 실행이 토큰을 약 2배 썼다"는 검색 요약은 초록에서 찾지 못해 뺌 | 구조보다 안전장치를 먼저 고친다 | 초록 |
| 2025-12 | [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296) | 260가지 구성(3판). 나눌 수 있는 금융 과제 +80.8%, 순서가 있는 계획 과제 −70.0%. 중앙에서 검수하지 않으면 오류가 더 퍼짐 | 일의 성격을 먼저 보고 인원을 정한다 | 초록 |
| 2025-03 | [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) | 실패 유형 14가지: 지시·설계, 서로 어긋남, 검수 부실 | 지시서와 검수 단계를 먼저 고친다 | 초록 |
| 2024-12 | [TheAgentCompany](https://arxiv.org/abs/2412.14161) | 가상 회사 업무를 혼자 끝낸 비율, 최고 약 30% | 끝났다는 말 대신 증거를 받는다 | 초록 |

## 기술 글

| 날짜 | 글 | 무엇을 밝혔나 | 확인 |
|---|---|---|---|
| 2026-04-22 | [Cognition: Multi-Agents: What's Actually Working](https://cognition.ai/blog/multi-agents-working) | 여러 에이전트가 생각을 보태도 쓰기는 하나일 때 작동 | 요약 |
| 2026-01-23 | [Anthropic: Multi-agent systems: when to use them](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them) | 같은 일에 토큰 3~10배. 직함이 아니라 필요한 맥락으로 나누기 | 원문 |
| 2025-12-18 | [Anthropic: Project Vend 2](https://www.anthropic.com/research/project-vend-2) | AI 사장보다 절차를 지키게 한 것이 효과가 컸음 | 원문 |
| 2025-11-26 | [Anthropic: Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) | 진행 기록 파일과 한 번에 한 가지로 세션을 이어 감 | 원문 |
| 2025-09-29 | [Anthropic: Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | 대화가 길수록 기억이 흐려짐. 일손은 1,000~2,000토큰 요약만 돌려줌 | 원문 |
| 2025-06 | [Anthropic: Multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) | 조사에서 90.2% 향상, 토큰은 채팅의 약 15배 | 원문 |
| 상시 | [Claude Code 비용 문서](https://code.claude.com/docs/en/costs) | 긴 대화, 모델 선택, 에이전트 팀의 비용 | 원문 |

## 다음에 읽을 것

- [ParallelPilot](https://arxiv.org/abs/2609.33113): 나란히 도는 코딩 에이전트의 조율과 감시 화면. 제목만 확인
- [Structure-Guided Orchestration](https://arxiv.org/abs/2605.25746): 토큰을 약 43% 줄였다는 저자 주장
- [Do AI Agent Teams Earn Their Keep?](https://arxiv.org/abs/2612.09314): 에이전트 팀이 사람의 감독을 얼마나 대신할 수 있는가. 제목만 확인
- [Software Delegation Contracts](https://arxiv.org/abs/2606.17099): 맡긴 일을 검수하기 쉽게 만드는 계약. 제목만 확인
- [Cost or Coverage](https://arxiv.org/abs/2612.43082): 접근 권한과 비용이 다른 에이전트의 배치. 초록 일부만 확인
