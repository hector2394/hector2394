"""Offline trainer reproduction. Run with the upstream checkout on PYTHONPATH."""

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory

import torch
from datasets import Dataset
from sentence_transformers import (
    SentenceTransformer,
    SentenceTransformerTrainer,
    SentenceTransformerTrainingArguments,
)
from sentence_transformers.sentence_transformer.losses import (
    BatchAllTripletLoss,
    BatchHardSoftMarginTripletLoss,
    BatchHardTripletLoss,
)
from transformers import BertConfig, BertModel, BertTokenizer


def main() -> None:
    torch.set_num_threads(1)
    torch.manual_seed(42)
    terms = [f"topic{i}" for i in range(32)]
    with TemporaryDirectory(dir=Path(__file__).parent) as tmp:
        folder = Path(tmp)
        vocab = ["[PAD]", "[UNK]", "[CLS]", "[SEP]", "[MASK]", *terms]
        BertTokenizer(vocab={token: idx for idx, token in enumerate(vocab)}).save_pretrained(folder)
        config = BertConfig(
            vocab_size=len(vocab),
            hidden_size=16,
            num_hidden_layers=1,
            num_attention_heads=2,
            intermediate_size=32,
            hidden_dropout_prob=0.0,
            attention_probs_dropout_prob=0.0,
        )
        BertModel(config).save_pretrained(folder)
        model = SentenceTransformer(str(folder), device="cpu")
        assert torch.unique(model.encode(terms, convert_to_tensor=True), dim=0).size(0) == len(terms)
        for group_size in (2, 10, 16):
            data = Dataset.from_dict({"sentence": terms, "label": [i // group_size for i in range(len(terms))]})
            for loss_type in (BatchHardTripletLoss, BatchHardSoftMarginTripletLoss, BatchAllTripletLoss):
                model.zero_grad(set_to_none=True)
                args = SentenceTransformerTrainingArguments(
                    output_dir=str(folder / "output"),
                    use_cpu=True,
                    report_to="none",
                    per_device_train_batch_size=4,
                    max_steps=1,
                    save_strategy="no",
                    disable_tqdm=True,
                    dataloader_pin_memory=False,
                    seed=42,
                )
                trainer = SentenceTransformerTrainer(model=model, args=args, train_dataset=data, loss=loss_type(model))
                batch = next(iter(trainer.get_train_dataloader()))
                labels = batch["label"].tolist()
                valid = sum(1 < labels.count(label) < len(labels) for label in labels)
                value = trainer.compute_loss(model, batch)
                value.backward()
                grads = [p.grad.norm() for p in model.parameters() if p.grad is not None]
                norm = torch.stack(grads).norm().item()
                print(labels, valid, loss_type.__name__, f"loss={value.item():.7f} grad={norm:.7f}")


if __name__ == "__main__":
    main()
