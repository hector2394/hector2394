![Héctor Jiménez Palomo · AI Engineer](./assets/horizon.svg)

I build AI agents at Astrafy in Madrid. I work on retrieval and evaluation, and I contribute fixes to the Python libraries I use.

[LinkedIn](https://www.linkedin.com/in/hectorjimenezpalomo/) · [Selected contributions](#selected-contributions)

## Engineering notes

**[Why did a batch with no valid triplets produce gradients?](./notes/batch-hard.md)**

Four examples, four different labels. Neither batch-hard loss had a valid comparison to make, yet both produced gradients. I traced the problem to the positive mask in Sentence Transformers and [proposed a fix](https://github.com/huggingface/sentence-transformers/pull/4744). The note walks through the smallest failing case and the gradient check.

## Projects

### [StudyAgent](https://github.com/hector2394/StudyAgent)

A self-hosted assistant for private PDFs. Answers include the document and page so readers can check the source. I built Python and TypeScript tools to measure which passages the retriever finds, where they rank and how long retrieval takes.

[Architecture](https://github.com/hector2394/StudyAgent/blob/main/ARCHITECTURE.md) · [Evaluation guide (Spanish)](https://github.com/hector2394/StudyAgent/blob/main/evals/README.md) · [Run locally](https://github.com/hector2394/StudyAgent/blob/main/docs/setup.md)

### [faultbook](https://github.com/hector2394/faultbook)

Two agents answer **42 MWh** after a failed lookup. One retries and finds a reading. The other retries and gets no rows. I built faultbook to inspect the traces and compare automated judgments with blind human reviews.

[Try the two traces](https://github.com/hector2394/faultbook#run-locally) · [How blind tests work](https://github.com/hector2394/faultbook/blob/main/docs/blind-tests.md)

## Selected contributions

- [SciPy · weighted quantiles](https://github.com/scipy/scipy/pull/26847) — Fixed tie handling so integer weights give the same answer as repeating the observations.
- [Boost.Math · Fisher F quantiles](https://github.com/boostorg/math/pull/1667) — Helped preserve very small inverse-beta roots that could otherwise round to zero.
- [Ruff · parser diagnostics](https://github.com/astral-sh/ruff/pull/31636) — Sorted parser errors before merging them with lexer errors so diagnostics appear in source order.

[All merged contributions to external projects](https://github.com/search?q=is%3Apr+is%3Amerged+author%3Ahector2394+-user%3Ahector2394+is%3Apublic&type=pullrequests)

<details>
<summary>Recent pull requests and project updates</summary>

<!-- activity:start -->

### Opened pull requests

- [fix\(import\): keep reserved questions hidden in partial handoff exports](https://github.com/hector2394/faultbook/pull/36) in hector2394/faultbook
- [fix\(judges\): read ADK handoffs and tool calls without an ID](https://github.com/hector2394/faultbook/pull/35) in hector2394/faultbook
- [feat\(judges\): catch unsupported numbers and runs without a reply](https://github.com/hector2394/faultbook/pull/34) in hector2394/faultbook
- [fix\(eval\): count Unicode words in response match scores](https://github.com/google/adk-js/pull/1767) in google/adk-js

### Merged pull requests

- [fix: report missing submodel queries before hybrid fusion](https://github.com/embeddings-benchmark/mteb/pull/6644) in embeddings-benchmark/mteb
- [fix\(import\): keep reserved questions hidden in partial handoff exports](https://github.com/hector2394/faultbook/pull/36) in hector2394/faultbook
- [fix\(judges\): read ADK handoffs and tool calls without an ID](https://github.com/hector2394/faultbook/pull/35) in hector2394/faultbook
- [feat\(judges\): catch unsupported numbers and runs without a reply](https://github.com/hector2394/faultbook/pull/34) in hector2394/faultbook

### Own projects

- Updated [hector2394/faultbook](https://github.com/hector2394/faultbook)
- Updated [hector2394/StudyAgent](https://github.com/hector2394/StudyAgent)
- Updated [hector2394/hotpotqa-negative-sampling](https://github.com/hector2394/hotpotqa-negative-sampling)
- Created [hector2394/hotpotqa-negative-sampling](https://github.com/hector2394/hotpotqa-negative-sampling)

<!-- activity:end -->

</details>
