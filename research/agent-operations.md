# 논문 장부: 여러 AI 에이전트 운영

갱신: 2027-01-01

여러 에이전트로 일을 나누고, 보고받고, 비용을 관리하는 방법에 관한 논문과 공식 기술 글을 쌓는 곳이다.

- 새 항목은 표 맨 위에 더한다. 기존 항목은 지우지 않고, 뒤집힌 결론은 "지금 결론"에서 고친다.
- 확인: **원문** = 원문을 읽음 / **요약** = 검색 요약으로만 확인. 요약 항목의 수치는 인용하기 전에 원문을 확인한다.

## 지금 결론

1. **비용을 똑같이 맞추면 여러 명이 꼭 낫지는 않다.** 2026년 논문 둘(2609.04217, 2611.17610)이 같은 쪽을 가리킨다. 2512.08296의 "+80.9%"는 나눌 수 있는 일에서 나온 수치라 모든 일에 쓰면 안 된다.
2. **나눌 수 있는 조사는 여럿, 순서가 있는 일은 하나.** (2512.08296, Anthropic 2025-06)
3. **파일을 고치는 손은 하나.** 조사와 검수만 여럿이 돕는다. (Cognition 2026-04)
4. **승인 창을 늘리는 것은 안전장치가 되지 못한다.** 사람은 승인 요청을 거의 모두 통과시킨다. 묻는 횟수를 줄이고 중요한 것만 올린다. (2612.36092, 2606.08919)
5. **토큰은 일손 수와 대화 길이 양쪽에서 샌다.** (Anthropic 2025-06, Claude Code 비용 문서)

## 논문

| 날짜 | 논문 | 무엇을 밝혔나 | 운영에 쓰면 | 확인 |
|---|---|---|---|---|
| 2026-12-25 | [Solo or Spawn](https://arxiv.org/abs/2612.41716) | 코딩 시스템 8종에 수리 과제 15개. 5종은 스스로 방식을 골라 모두 고쳤지만, 5종 각각에 다른 방식이면 시간이나 비용이 절반 이하인 과제가 있었음 | 나눌지 말지를 에이전트 판단에만 맡기지 않는다 | 요약 |
| 2026-12 | [Who Is Watching Now, LLM or Human?](https://arxiv.org/abs/2612.36092) | 코딩 에이전트의 승인 요청을 개발자들이 거의 모두 허용. 저자들은 업체 집계 93~97%와 맞는다고 봄 | 결재는 돈·공개·삭제처럼 중요한 것만 | 요약 |
| 2026-11 | [More Agents, More Samples, or More Thinking?](https://arxiv.org/abs/2611.17610) | 연구 9건, 구성 516가지. 혼자 일하는 쪽에도 같은 계산량을 주면 여러 에이전트의 일관된 우위가 없음 | 인원을 늘리기 전에 한 명에게 시간을 더 줘 본다 | 요약 |
| 2026-10 | [The Coordination Tax and the Heterogeneity Dividend](https://arxiv.org/abs/2610.37700) | 한 과제 묶음에서 정답률은 같고 비용은 한 번 호출 약 $0.006, 여러 단계 약 $0.028. 모델을 섞으면 약 $0.007. 어려운 과제에서는 섞기가 정확도를 낮춤 | 쉬운 일에만 싼 모델을 섞는다 | 요약 |
| 2026-09 | [At Equal Inference Cost, Multi-Agent Structure Does Not Beat a Single Frozen Agent](https://arxiv.org/abs/2609.04217) | 계획·실행·비평 팀 0.769, 혼자 0.754. 차이는 통계적으로 뚜렷하지 않고 호출은 1.8배 | 역할 이름만 나누는 것으로는 좋아지지 않는다 | 요약 |
| 2026-08 | [AI Agents Push Humans Out of the Loop](https://arxiv.org/abs/2608.23642) | 입장 논문. 사람이 계속 승인하는 방식이 감독에 필요한 주의력과 실력을 떨어뜨린다고 주장 | 검수는 그 일을 아는 쪽에 맡긴다 | 요약 |
| 2026-06 | [Oversight Has a Capacity](https://arxiv.org/abs/2606.08919) | 한 사람이 많은 에이전트의 검수자가 될 수 없고, 수가 늘수록 피로가 쌓임 | 하루 결재 수에 상한을 둔다 | 요약 |
| 2026-05 | [CODS 2025 AssetOpsBench 회고](https://arxiv.org/abs/2605.08518) | **반대 사례.** 혼자 한 실행이 토큰을 약 2배 씀. 저자들은 구조가 아니라 과제 구성 탓으로 봄 | 토큰 수만으로 구조를 비교하지 않는다 | 요약 |
| 2025-12 | [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296) | 180가지 구성. 나눌 수 있는 금융 과제 +80.9%, 순서가 있는 과제 −39~70%. 오류 증폭 17.2배(각자) 대 4.4배(총괄 있음) | 일의 성격을 먼저 보고 인원을 정한다 | 요약 |
| 2025-03 | [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) | 실패 유형 14가지: 지시·설계, 서로 어긋남, 검수 부실 | 지시서와 검수 단계를 먼저 고친다 | 요약 |
| 2024-12 | [TheAgentCompany](https://arxiv.org/abs/2412.14161) | 가상 회사 업무를 혼자 끝낸 비율, 개정판 최고 30.3% | 끝났다는 말 대신 증거를 받는다 | 요약 |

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
