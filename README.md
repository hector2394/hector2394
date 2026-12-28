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

- [Start the evaluation and MCP commands on Node 20](https://github.com/hector2394/StudyAgent/pull/91) in hector2394/StudyAgent
- [Verify local MCP searches and document POSIX client setup](https://github.com/hector2394/StudyAgent/pull/90) in hector2394/StudyAgent
- [Check whether answers follow changes to the selected PDF](https://github.com/hector2394/StudyAgent/pull/89) in hector2394/StudyAgent
- [Verify private PDF retrieval against a disposable Supabase stack](https://github.com/hector2394/StudyAgent/pull/88) in hector2394/StudyAgent

### Merged pull requests

- [Pin the updated checkout, Node, uv and artifact actions](https://github.com/hector2394/StudyAgent/pull/86) in hector2394/StudyAgent
- [Update the evaluation dependencies and preserve Ragas judge sampling](https://github.com/hector2394/StudyAgent/pull/84) in hector2394/StudyAgent
- [Update the application and test dependencies for Node 20 and 22](https://github.com/hector2394/StudyAgent/pull/83) in hector2394/StudyAgent
- [\[BugFix\] Pass the MATH reference as gold to math-verify](https://github.com/pytorch/rl/pull/4991) in pytorch/rl

### Own projects

- Updated [hector2394/StudyAgent](https://github.com/hector2394/StudyAgent)
- Updated [hector2394/faultbook](https://github.com/hector2394/faultbook)
- Updated [hector2394/hotpotqa-negative-sampling](https://github.com/hector2394/hotpotqa-negative-sampling)
- Created [hector2394/hotpotqa-negative-sampling](https://github.com/hector2394/hotpotqa-negative-sampling)

<!-- activity:end -->

</details>
