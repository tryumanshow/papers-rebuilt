# papers-rebuilt

English | [Korean](README.ko.md)

![Papers Rebuilt: AI papers in code, by tryumanshow](assets/card.png)

Unofficial implementations of AI papers by [tryumanshow](https://github.com/tryumanshow). Each paper has its own repository with tests, a demo that runs without an API key, and a benchmark against the authors' code. This page lists the papers by topic and says what matched the paper and what did not.

## Why this exists

When I read a paper, I often want to check it in code. But some papers come without code. Others come with code that mixes in many features the paper does not mention, so it can be hard to tell which part is the paper's method.

Of course, the main text of a paper is often limited to about 8 pages, which leaves little room for every detail. So I follow the method as written as closely as I can, and fill in what the paper leaves out with my own reading. Each repository's README says what I decided and why, and comments mark it in the code. The goal is code that is easy to read and good enough for a real service.

I started this for my own study, but I hope it also helps others who read the same papers.

<!-- papers -->

## How the benchmarks work

- The questions, the model and the rule for interpreting the result are fixed before the first call.
- The authors' code runs on the same questions with the same model.
- A difference is reported with its 95% interval. If the interval includes zero, the text says that the answer is not known.
- Numbers that miss the paper stay in the repository's README.
