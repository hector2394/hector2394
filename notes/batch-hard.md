# Why did a batch with no valid triplets produce gradients?

I gave a sentence embedding trainer four examples with labels `[3, 6, 9, 12]`. Every label occurred twice in the dataset, but the shuffle put each example’s partner in a different batch.

Neither batch-hard loss could form a single valid triplet. Both produced gradients.

I found this while reading the mining code in Sentence Transformers. Here’s the [reproduction and proposed fix](https://github.com/huggingface/sentence-transformers/pull/4744).

## The smallest example

A triplet needs an anchor, a different example with the same label (the positive) and an example with a different label (the negative). Batch-hard mining picks the farthest positive and nearest negative for each anchor.

Take just two points at 0 and 1, each with a different label. The [original code](https://github.com/huggingface/sentence-transformers/blob/127d1dea0ffe09097fcb08c57f71541c637e4e76/sentence_transformers/sentence_transformer/losses/batch_hard_triplet.py#L184-L201) multiplies the distances by a mask before taking the maximum. With no valid positive, the entire row becomes zero.

That zero gets used as a real positive distance. For a margin of 5, each anchor contributes:

```text
max(0, positive distance − negative distance + margin)
max(0,                 0 −                 1 +      5) = 4
```

The loss still depends on the distance to the negative. A gradient step can push the points apart even though the batch never provided a positive pair.

## Why dropping the singleton would be wrong

Now take three points on a line.

| Point | Position | Label | Positive | Nearest negative | Loss with margin 5 |
|---|---:|---|---|---|---:|
| A | 0 | Cat | B | C | 4 |
| B | 2 | Cat | A | C | 6 |
| C | 3 | Dog | None | B | No valid triplet |

C is the only dog. It cannot anchor a triplet, yet it is the only negative available to A and B. Dropping C before mining would destroy both valid comparisons.

The correct mean over valid anchors is **(4 + 6) / 2 = 5**. Setting C’s loss to zero and dividing by three would still change the gradient scale.

My patch keeps C in the distance matrix. It uses label masks to decide which anchors count in the final average. A positive at distance zero is still valid when two different examples have identical embeddings. If no anchor qualifies, the loss stays connected to the computation graph and backpropagates zero gradients.

## How I checked it

I ran a one-batch CPU check through `SentenceTransformerTrainer` with a randomly initialized one-layer BERT. I kept the model and inputs fixed and changed how the labels were grouped. These are L2 norms of model gradients after backward, before an optimizer step.

| Labels | Hard margin, original | Hard margin, patched | Soft margin, original | Soft margin, patched |
|---|---:|---:|---:|---:|
| 3, 6, 9, 12 | 11.8168 | 0 | 3.3598 | 0 |
| 0, 1, 1, 2 | 9.7666 | 12.8349 | 4.1734 | 6.9043 |
| 0, 0, 1, 1 | 8.5910 | 8.5910 | 4.7266 | 4.7266 |

For a separate check, I took five fixed vectors and enumerated all 52 ways to partition them into label groups. For each grouping I compared the loss and every embedding gradient against a direct calculation. Both margin variants agreed with the reference for Euclidean and cosine distance.

**[Run the CPU checks](./reproduce/README.md)** · [Read the regression tests](https://github.com/hector2394/sentence-transformers/blob/aeb37489861ac89f99b01f9c882cf9b64e158854/tests/sentence_transformer/losses/test_triplet.py#L146-L177)

These checks establish what happens in the tested batches. They don’t tell us whether a trained model will retrieve better results. Even a zero loss gradient can leave an optimizer free to move weights through momentum or weight decay.

## What I’d log in a training run

I’d log the fraction of anchors that have both a positive and a negative, plus the number of batches with no valid anchors. A falling loss is hard to interpret if the number of usable comparisons is falling too.

The original [batch-hard paper](https://arxiv.org/abs/1703.07737) samples multiple examples per identity. Sentence Transformers [recommends grouping examples by label](https://github.com/huggingface/sentence-transformers/blob/127d1dea0ffe09097fcb08c57f71541c637e4e76/sentence_transformers/sentence_transformer/losses/batch_hard_triplet.py#L113-L116). A [2020 PyTorch Metric Learning discussion](https://github.com/KevinMusgrave/pytorch-metric-learning/issues/20#issuecomment-601659155) describes a similar bug and explains why grouped sampling can hide it.

[Back to my profile](../README.md)
