# papers-rebuilt

English | [Korean](README.ko.md)

![Papers Rebuilt: AI papers in code, by tryumanshow](assets/card.png)

Unofficial implementations of AI papers by [tryumanshow](https://github.com/tryumanshow). Each paper has its own repository with tests, a demo that runs without an API key, and a benchmark against the authors' code. This page lists the papers by topic and says what matched the paper and what did not.

## Why this exists

When I read a paper, I often want to check it in code. But some papers come without code. Others come with code that mixes in many features the paper does not mention, so it can be hard to tell which part is the paper's method.

Of course, the main text of a paper is often limited to about 8 pages, which leaves little room for every detail. So I follow the method as written as closely as I can, and fill in what the paper leaves out with my own reading. Each repository's README says what I decided and why, and comments mark it in the code. The goal is code that is easy to read and good enough for a real service.

I started this for my own study, but I hope it also helps others who read the same papers.

## Retrieval for language models

| Code | Paper | Baseline → this code | Authors' score | Our model | What did not match |
|---|---|---|---|---|---|
| **[grounded-bridge-rebuilt](https://github.com/tryumanshow/grounded-bridge-rebuilt)** | [Reranking Misses the Bridge](https://arxiv.org/abs/2612.06892) | recall@5<br>0.709&nbsp;→&nbsp;**0.821** | 0.823 | Claude Haiku 5.5 | Below two other rerankers on 1 of 3 datasets |

<details>
<summary>More about grounded-bridge-rebuilt</summary>

> - **Paper:** Reranking Misses the Bridge: Diagnosing Multi-Hop RAG Failures with Grounded-Bridge Reranking ([arXiv 2612.06892](https://arxiv.org/abs/2612.06892)).
> - **What it does:** picks the passages needed to answer a multi-hop question, including those the question never names.
> - **Result:** +0.112 over the retriever alone with Claude Haiku 5.5 (95% interval +0.098 to +0.126, 897 questions).
> - **Model:** measured with Claude Haiku 5.5. The paper uses Qwen2.5-14B-Instruct-AWQ, which was not run here. How capable the model is can affect the scores.
> - **What did not match:** in recall@5, the paper's method beats every other reranker on all of its multi-hop datasets. This implementation scores lower than two other rerankers, RankGPT (-0.8 points) and SetR (-0.6), on 2WikiMultiHopQA. Of the 12 numbers of the paper that were measured, 5 came out within the tolerance of 2.5 or 3.5 points. It is not clear whether the entity lookup, the second stage of the method, brings a gain.

</details>

## Memory for language model agents

| Code | Paper | Baseline → this code | Authors' score | Our model | What did not match |
|---|---|---|---|---|---|
| **[hindsight-rebuilt](https://github.com/tryumanshow/hindsight-rebuilt)** | [Hindsight is 20/20](https://arxiv.org/abs/2512.12818) | accuracy (%)<br>93.8&nbsp;→&nbsp;**88.9** | 87.7 | Claude Haiku 5.5 | Paper's setting not run; scores below full conversation |
| **[amem-rebuilt](https://github.com/tryumanshow/amem-rebuilt)** | [A-MEM](https://arxiv.org/abs/2502.12110) | F1<br>32.9&nbsp;→&nbsp;**40.3** | 35.5 | gpt-4o-mini | Main claim did not show: reads 11 times the paper's tokens |

<details>
<summary>More about hindsight-rebuilt</summary>

> - **Paper:** Hindsight is 20/20: Building Agent Memory that Retains, Recalls, and Reflects ([arXiv 2512.12818](https://arxiv.org/abs/2512.12818)).
> - **What it does:** stores what an agent was told separately from what it believes, and uses both to answer.
> - **Result:** the paper's own setting (LongMemEval, GPT-OSS) was not run. On one short LoCoMo conversation with Claude Haiku 5.5, memory scores 88.9 and the whole conversation scores 93.8. The difference is -4.9, with a 95% interval from -11.9 to +2.0 on 81 questions.
> - **Model:** measured and graded with Claude Haiku 5.5. The paper uses GPT-OSS-20B, GPT-OSS-120B and Gemini-3 Pro, with GPT-OSS-120B as the judge. None of these was run here. GPT-OSS can be used through a server that speaks the OpenAI API, but this was tested only against a stand-in server. Gemini is not supported. How capable the model is, and which model grades, can affect the scores.
> - **What did not match:** the paper reports a gain of 44.6 points over the whole conversation on LongMemEval. This repository has no LongMemEval score for the memory. On the shorter conversation, the memory shows no gain. The authors' code scores 87.7 on the same questions.

</details>

<details>
<summary>More about amem-rebuilt</summary>

> - **Paper:** A-MEM: Agentic Memory for LLM Agents ([arXiv 2502.12110](https://arxiv.org/abs/2502.12110)).
> - **What it does:** writes a note for every interaction, links it to related notes, and rewrites older notes when newer ones change their meaning.
> - **Result:** with gpt-4o-mini on 389 LoCoMo questions, F1 is 40.3 with this memory and 32.9 with the whole conversation in the prompt. The difference is +7.3, with a 95% interval from +4.6 to +10.0. The memory read 1.7 times as many tokens as the whole conversation.
> - **Model:** measured with gpt-4o-mini, a model that the paper uses too. The paper does not give its version. Its other models, such as GPT-4o, Qwen2.5 and Llama 3.2, were not run here. How capable the model is can affect the scores.
> - **What did not match:** the paper's main claim is that the memory answers accurately while reading little. Here it reads 28,181 tokens per question, against 2,520 in the paper. Cut down to 3,476 tokens, it scores 31.0 against the paper's 39.1. With the same number of retrieved notes, 10, the authors' code scores 30.6. The cause is not known. Its scores on questions without an answer cannot be compared with the paper's, which were scored the opposite way.

</details>

## How the benchmarks work

- The questions, the model and the rule for interpreting the result are fixed before the first call.
- The authors' code runs on the same questions with the same model.
- A difference is reported with its 95% interval. If the interval includes zero, the text says that the answer is not known.
- Numbers that miss the paper stay in the repository's README.
