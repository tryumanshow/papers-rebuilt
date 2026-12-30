# papers-rebuilt

[English](README.md) | 한국어

![tryumanshow의 AI 논문 재구현 모음](assets/card.png)

AI 논문을 재구현한 레포 모음입니다. 모두 [tryumanshow](https://github.com/tryumanshow)가 만든 비공식 재구현이고 레포는 논문마다 따로 있습니다. 각 레포에는 테스트, API 키 없이 실행되는 데모, 저자 코드와 나란히 측정한 결과가 있습니다. 이 페이지에는 논문과 일치한 결과와 일치하지 않은 결과를 분야별로 함께 정리합니다.

## 만든 이유

논문을 읽다 보면 코드로 확인하고 싶을 때가 많습니다. 그런데 코드가 공개되지 않은 논문도 있고, 공개된 코드에 논문에 없는 기능이 많이 섞여 있어서 어느 부분이 논문의 방법인지 찾기 어려울 때도 있습니다.

물론 논문은 본문이 8쪽 남짓으로 제한되는 경우가 많아서 모든 세부 사항을 담기 어렵습니다. 그래서 논문에 적힌 방법을 최대한 그대로 따르고, 나오지 않는 부분은 직접 해석해서 채웠습니다. 무엇을 왜 그렇게 정했는지는 각 레포의 README에 적고, 코드에도 주석으로 표시했습니다. 읽기 쉽고 실제 서비스에서도 쓸 수 있는 수준의 코드를 목표로 합니다.

제 공부를 위해 시작했지만, 같은 논문을 읽는 분들에게도 도움이 되면 좋겠습니다.

## Retrieval for language models

| 코드 | 논문 | 비교 대상 → 이 코드 | 저자 코드 점수 | 측정에 쓴 모델 | 논문과 다른 점 |
|---|---|---|---|---|---|
| **[grounded-bridge-rebuilt](https://github.com/tryumanshow/grounded-bridge-rebuilt)** | [Reranking Misses the Bridge](https://arxiv.org/abs/2612.06892) | recall@5<br>0.709&nbsp;→&nbsp;**0.821** | 0.823 | Claude Haiku 5.5 | 데이터셋 3개 중 1개에서 다른 재정렬 방법 2개보다 낮음 |

<details>
<summary>grounded-bridge-rebuilt 자세히 보기</summary>

> - **논문:** Reranking Misses the Bridge: Diagnosing Multi-Hop RAG Failures with Grounded-Bridge Reranking ([arXiv 2612.06892](https://arxiv.org/abs/2612.06892)).
> - **하는 일:** 여러 단계를 거쳐야 답할 수 있는 질문에 필요한 문단을 고릅니다. 질문에 이름이 나오지 않는 문단도 찾아냅니다.
> - **결과:** Claude Haiku 5.5로 측정했을 때 검색기만 쓴 것보다 +0.112 높습니다. 질문 897개로 측정했고, 95% 구간은 +0.098 ~ +0.126입니다.
> - **모델:** Claude Haiku 5.5로 측정했습니다. 논문에서 사용한 모델은 Qwen2.5-14B-Instruct-AWQ이고, 이 모델로는 실행하지 않았습니다. 모델의 능력에 따라 점수가 달라질 수 있습니다.
> - **논문과 다른 점:** 논문에서는 multi-hop 데이터셋 모두에서 recall@5가 다른 재정렬 방법보다 높았지만, 여기서는 2WikiMultiHopQA에서 졌습니다. 점수가 다른 재정렬 방법인 RankGPT보다 0.8점, SetR보다 0.6점 낮습니다. 측정한 논문의 수치 12개 가운데 허용 오차(2.5점 또는 3.5점) 안에 든 것은 5개입니다. 이 방법의 둘째 단계인 이름 찾기의 효과는 뚜렷하지 않습니다.

</details>

## Memory for language model agents

| 코드 | 논문 | 비교 대상 → 이 코드 | 저자 코드 점수 | 측정에 쓴 모델 | 논문과 다른 점 |
|---|---|---|---|---|---|
| **[hindsight-rebuilt](https://github.com/tryumanshow/hindsight-rebuilt)** | [Hindsight is 20/20](https://arxiv.org/abs/2512.12818) | accuracy (%)<br>93.8&nbsp;→&nbsp;**88.9** | 87.7 | Claude Haiku 5.5 | 논문의 조건은 실행하지 못함. 대화 전체를 넣었을 때보다 낮음 |
| **[amem-rebuilt](https://github.com/tryumanshow/amem-rebuilt)** | [A-MEM](https://arxiv.org/abs/2502.12110) | F1<br>32.9&nbsp;→&nbsp;**40.3** | 35.5 | gpt-4o-mini | 주된 주장이 나오지 않음. 논문보다 토큰을 11배 읽음 |

<details>
<summary>hindsight-rebuilt 자세히 보기</summary>

> - **논문:** Hindsight is 20/20: Building Agent Memory that Retains, Recalls, and Reflects ([arXiv 2512.12818](https://arxiv.org/abs/2512.12818)).
> - **하는 일:** 에이전트가 들은 내용과 스스로 믿는 내용을 따로 저장하고 답변할 때는 둘을 함께 사용합니다.
> - **결과:** 논문의 조건(LongMemEval, GPT-OSS)으로는 실행하지 못했습니다. 대신 짧은 LoCoMo 대화 하나를 Claude Haiku 5.5로 측정했습니다. 점수는 메모리를 썼을 때 88.9, 대화 전체를 프롬프트에 넣었을 때 93.8입니다. 차이는 -4.9이고 95% 구간은 -11.9 ~ +2.0입니다. 질문은 81개입니다.
> - **모델:** 측정과 채점에 모두 Claude Haiku 5.5를 썼습니다. 논문에서 사용한 모델은 GPT-OSS-20B, GPT-OSS-120B, Gemini-3 Pro이고, 채점은 GPT-OSS-120B가 했습니다. 논문의 모델로는 실행하지 않았습니다. GPT-OSS는 OpenAI API 형식을 쓰는 서버에 연결해서 쓸 수 있지만, 모델을 흉내 낸 서버로만 확인했습니다. Gemini는 지원하지 않습니다. 모델의 능력과 채점하는 모델에 따라 점수가 달라질 수 있습니다.
> - **논문과 다른 점:** 논문은 LongMemEval에서 메모리 점수가 대화 전체를 프롬프트에 넣었을 때보다 44.6점 높다고 보고합니다. 이 레포에는 그 벤치마크로 측정한 메모리 점수가 없습니다. 더 짧은 대화에서는 메모리로 얻는 이득이 보이지 않았습니다. 같은 질문에서 저자 코드의 점수는 87.7입니다.

</details>

<details>
<summary>amem-rebuilt 자세히 보기</summary>

> - **논문:** A-MEM: Agentic Memory for LLM Agents ([arXiv 2502.12110](https://arxiv.org/abs/2502.12110)).
> - **하는 일:** 대화가 들어올 때마다 노트를 만들어 관련 있는 노트와 연결합니다. 새 노트 때문에 기존 노트의 의미가 달라지면 기존 노트도 수정합니다.
> - **결과:** LoCoMo 389문항을 gpt-4o-mini로 측정했습니다. F1은 이 메모리를 썼을 때 40.3, 대화 전체를 프롬프트에 넣었을 때 32.9입니다. 차이는 +7.3이고 95% 구간은 +4.6 ~ +10.0입니다. 읽은 토큰은 대화 전체의 1.7배입니다.
> - **모델:** gpt-4o-mini로 측정했습니다. 논문도 쓴 모델이지만, 논문은 세부 버전을 밝히지 않습니다. GPT-4o, Qwen2.5, Llama 3.2 같은 논문의 다른 모델로는 실행하지 않았습니다. 모델의 능력에 따라 점수가 달라질 수 있습니다.
> - **논문과 다른 점:** 논문의 주된 주장은 적게 읽고도 정확하게 답한다는 것입니다. 여기서는 문항당 28,181토큰을 읽었고, 논문은 2,520토큰입니다. 3,476토큰으로 줄이면 31.0점으로 논문의 39.1점에 못 미칩니다. 저자 코드도 검색하는 노트를 똑같이 10개로 하면 30.6점입니다. 원인은 모릅니다. 답이 없는 문항은 논문과 채점 기준이 반대라 점수를 비교할 수 없습니다.

</details>

## 측정 방법

- 질문, 모델, 결과 해석 규칙은 모델을 처음 호출하기 전에 정합니다.
- 저자 코드도 같은 질문과 같은 모델로 실행합니다.
- 차이를 적을 때는 95% 구간도 함께 적습니다. 구간에 0이 들어 있으면 알 수 없다고 적습니다.
- 논문과 일치하지 않은 수치도 각 레포의 README에 남깁니다.
