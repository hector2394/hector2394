# Reproduce the batch-hard gradient check

Run these commands from this folder in a fresh Python environment with Git installed. The installation needs network access. The scripts use CPU and create the model and inputs locally. No dataset, model key or pretrained checkpoint is required.

## Original behavior

Install the upstream revision used in [PR #4744](https://github.com/huggingface/sentence-transformers/pull/4744). The version pins below are the main packages used for the reported Windows run with CPython 3.14.2. They are not a full lockfile.

```sh
python -m pip install "torch==2.15.0" "transformers==5.22.2" "datasets==5.2.0" "accelerate==1.15.0" "numpy==2.5.4" "sentence-transformers[train] @ git+https://github.com/huggingface/sentence-transformers.git@127d1dea0ffe09097fcb08c57f71541c637e4e76"
python reproduce.py
```

Look at the labels printed before each loss. For the all-distinct batch, both batch-hard losses gave a nonzero gradient. BatchAll gave zero. For mixed and fully paired inputs the objectives need not agree.

## Patched behavior

Use the same environment. Both source revisions report the same package version, so explicitly reinstall only Sentence Transformers.

```sh
python -m pip install --no-deps --force-reinstall "sentence-transformers @ git+https://github.com/hector2394/sentence-transformers.git@aeb37489861ac89f99b01f9c882cf9b64e158854"
python reproduce.py
python compare.py
```

- [reproduce.py](reproduce.py) prints labels, valid anchor count, loss type, loss and gradient norm. Check that the all-distinct case now gives zero for both batch-hard losses. The fully paired case should agree with the original run up to numerical precision. This is a measurement script and does not assert the printed numbers.
- [compare.py](compare.py) checks the patched losses against direct enumeration on five fixed random vectors. It checks all 52 label partitions for both distances and both loss variants. Expect `208 loss and full gradient comparisons passed`. These comparisons use float64. They do not measure downstream model quality.

If your first shuffled batch differs, record your package versions and the labels you observed before comparing numbers. The [regression tests](https://github.com/hector2394/sentence-transformers/blob/aeb37489861ac89f99b01f9c882cf9b64e158854/tests/sentence_transformer/losses/test_triplet.py#L146-L177) use fixed labels.

[Read the explanation](../batch-hard.md)
