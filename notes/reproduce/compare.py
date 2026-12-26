"""Compare both batch-hard losses with exhaustive five-example label partitions on CPU."""

from __future__ import annotations

from itertools import product

import torch
from sentence_transformers.sentence_transformer.losses import BatchHardSoftMarginTripletLoss, BatchHardTripletLoss
from sentence_transformers.sentence_transformer.losses.batch_hard_triplet import BatchHardTripletLossDistanceFunction
from torch import Tensor, nn


def reference_loss(points: Tensor, labels: tuple[int, ...], cosine: bool, soft: bool) -> Tensor:
    terms = []
    for i, point in enumerate(points):
        positives, negatives = [], []
        for j, other in enumerate(points):
            if i == j:
                continue
            if cosine:
                distance = 1 - torch.nn.functional.cosine_similarity(point, other, dim=0)
            else:
                distance = torch.linalg.vector_norm(point - other)
            (positives if labels[i] == labels[j] else negatives).append(distance)
        if positives and negatives:
            gap = max(positives) - min(negatives)
            terms.append(torch.logaddexp(torch.zeros_like(gap), gap) if soft else (gap + 5).relu())
    return torch.stack(terms).mean() if terms else points.sum() * 0


def main() -> None:
    torch.set_num_threads(1)
    points = 4 * torch.randn(5, 6, dtype=torch.float64, generator=torch.Generator().manual_seed(7))
    count = 0
    for labels in product(range(5), repeat=5):
        if tuple(dict.fromkeys(labels)) != tuple(range(len(set(labels)))):
            continue
        for cosine, soft in product((False, True), repeat=2):
            metrics = BatchHardTripletLossDistanceFunction
            metric = metrics.cosine_distance if cosine else metrics.euclidean_distance
            cls = BatchHardSoftMarginTripletLoss if soft else BatchHardTripletLoss
            actual = points.clone().requires_grad_()
            expected = points.clone().requires_grad_()
            result = cls(nn.Identity(), distance_metric=metric).compute_loss_from_embeddings(
                [actual], torch.tensor(labels)
            )
            reference = reference_loss(expected, labels, cosine, soft)
            result.backward()
            reference.backward()
            torch.testing.assert_close(result, reference, rtol=1e-8, atol=1e-10)
            torch.testing.assert_close(actual.grad, expected.grad, rtol=1e-8, atol=1e-10)
            count += 1
    assert count == 208
    print(f"{count} loss and full gradient comparisons passed")


if __name__ == "__main__":
    main()
