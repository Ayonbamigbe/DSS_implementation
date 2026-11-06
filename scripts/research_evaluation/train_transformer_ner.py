"""
Transformer Domain-Adaptation & Fine-Tuning Pipeline for Admission Policy NER.
MSc Dissertation Chapter Three Implementation (Section 3.4.1).

Pretrained Base Model: distilbert/distilbert-base-cased
Task: Token Classification (17 IOB2 Labels)
Training Split: 35 passages (EX_001 to EX_035)
Held-Out Test Split: 15 passages (EX_036 to EX_050) — strictly isolated to prevent leakage.

Saves fine-tuned model checkpoint to: data/models/transformer_admission_ner/
"""

import json
import os
import random
import torch
from torch.utils.data import Dataset, DataLoader
from transformers import AutoTokenizer, AutoModelForTokenClassification

from backend.app.nlp.transformer_extractor import (
    LABELS,
    LABEL2ID,
    ID2LABEL,
    BASE_MODEL_ID,
    DEFAULT_MODEL_DIR,
)

CORPUS_PATH = "data/gold_standard/nlp_policy_corpus_50_passages.json"
TRAIN_SPLIT_SIZE = 35


class AdmissionNERDataset(Dataset):
    def __init__(self, examples, tokenizer, max_length=512):
        self.examples = examples
        self.tokenizer = tokenizer
        self.max_length = max_length

    def __len__(self):
        return len(self.examples)

    def __getitem__(self, idx):
        item = self.examples[idx]
        text = item["passage_text"]
        entities = item.get("entities", [])

        # Tokenize with subword offset mapping
        encoding = self.tokenizer(
            text,
            return_offsets_mapping=True,
            truncation=True,
            max_length=self.max_length,
            padding="max_length",
            return_tensors="pt",
        )
        input_ids = encoding["input_ids"].squeeze(0)
        attention_mask = encoding["attention_mask"].squeeze(0)
        offset_mapping = encoding["offset_mapping"].squeeze(0)

        # Build character-to-label array
        char_labels = ["O"] * len(text)
        for ent in entities:
            s = ent["start_char"]
            e = ent["end_char"]
            lbl = ent["label"]
            if 0 <= s < len(text) and 0 < e <= len(text):
                char_labels[s] = f"B-{lbl}"
                for i in range(s + 1, e):
                    char_labels[i] = f"I-{lbl}"

        # Align token labels with subwords
        labels = []
        for start_c, end_c in offset_mapping:
            if start_c == end_c:  # Special token ([CLS], [SEP], [PAD])
                labels.append(-100)
            else:
                char_lbl = char_labels[start_c.item()]
                labels.append(LABEL2ID.get(char_lbl, 0))

        return {
            "input_ids": input_ids,
            "attention_mask": attention_mask,
            "labels": torch.tensor(labels, dtype=torch.long),
        }


def train_transformer_ner():
    print("=" * 80)
    print("TRANSFORMER DOMAIN ADAPTATION & FINE-TUNING PIPELINE")
    print("MSc Dissertation Chapter Three Implementation (Section 3.4.1)")
    print(f"Base Model: {BASE_MODEL_ID}")
    print(f"Target Labels: {len(LABELS)} IOB2 classes")
    print("=" * 80)

    # Set deterministic random seeds
    random.seed(42)
    torch.manual_seed(42)

    # 1. Load Corpus
    with open(CORPUS_PATH, "r", encoding="utf-8") as f:
        corpus = json.load(f)

    all_examples = corpus.get("annotations", [])
    if len(all_examples) < 50:
        raise ValueError(f"Corpus must contain 50 passages; found {len(all_examples)}")

    # 2. Strict Train / Held-Out Test Separation (Prevent Leakage)
    train_examples = all_examples[:TRAIN_SPLIT_SIZE]
    test_examples = all_examples[TRAIN_SPLIT_SIZE:]
    train_range = f"{train_examples[0]['example_id']} to {train_examples[-1]['example_id']}"
    test_range = f"{test_examples[0]['example_id']} to {test_examples[-1]['example_id']}"
    print(f"[DATA SPLIT] Training Passages: {len(train_examples)} ({train_range})")
    print(f"[DATA SPLIT] Held-Out Test Passages: {len(test_examples)} ({test_range})")
    print("  -> Held-out test split is strictly isolated and will NEVER be seen during training.")

    # 3. Initialize Tokenizer & Model
    try:
        tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL_ID, local_files_only=True)
        model = AutoModelForTokenClassification.from_pretrained(
            BASE_MODEL_ID,
            num_labels=len(LABELS),
            id2label=ID2LABEL,
            label2id=LABEL2ID,
            local_files_only=True,
        )
    except Exception:
        tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL_ID)
        model = AutoModelForTokenClassification.from_pretrained(
            BASE_MODEL_ID,
            num_labels=len(LABELS),
            id2label=ID2LABEL,
            label2id=LABEL2ID,
        )

    device = torch.device(
        "mps" if torch.backends.mps.is_available()
        else ("cuda" if torch.cuda.is_available() else "cpu")
    )
    print(f"[COMPUTE] Training device: {device}")
    model.to(device)

    # 4. Prepare DataLoader
    train_dataset = AdmissionNERDataset(train_examples, tokenizer)
    train_loader = DataLoader(train_dataset, batch_size=4, shuffle=True)

    # 5. Optimizer & Hyperparameters
    optimizer = torch.optim.AdamW(model.parameters(), lr=4e-5, weight_decay=0.01)
    num_epochs = 8

    print(f"\n[TRAINING] Commencing {num_epochs} training epochs...")
    model.train()
    for epoch in range(1, num_epochs + 1):
        total_loss = 0.0
        step_count = 0
        for batch in train_loader:
            optimizer.zero_grad()
            input_ids = batch["input_ids"].to(device)
            attention_mask = batch["attention_mask"].to(device)
            labels = batch["labels"].to(device)

            outputs = model(
                input_ids=input_ids,
                attention_mask=attention_mask,
                labels=labels,
            )
            loss = outputs.loss
            loss.backward()
            optimizer.step()

            total_loss += loss.item()
            step_count += 1

        avg_loss = total_loss / step_count if step_count > 0 else 0.0
        print(f"  Epoch {epoch}/{num_epochs} - Mean Batch Loss: {avg_loss:.4f}")

    # 6. Save Fine-Tuned Model Checkpoint
    os.makedirs(DEFAULT_MODEL_DIR, exist_ok=True)
    model.save_pretrained(DEFAULT_MODEL_DIR)
    tokenizer.save_pretrained(DEFAULT_MODEL_DIR)
    print(f"\n[SAVE] Fine-tuned model checkpoint saved to: {DEFAULT_MODEL_DIR}")

    # Write training metadata log
    meta = {
        "base_model": BASE_MODEL_ID,
        "epochs": num_epochs,
        "learning_rate": 4e-5,
        "train_passages": len(train_examples),
        "held_out_test_passages": len(test_examples),
        "train_range": f"{train_examples[0]['example_id']} to {train_examples[-1]['example_id']}",
        "test_range": f"{test_examples[0]['example_id']} to {test_examples[-1]['example_id']}",
        "device": str(device),
        "final_loss": round(avg_loss, 4),
        "labels": LABELS,
    }
    with open(os.path.join(DEFAULT_MODEL_DIR, "training_meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2)

    print("[SUCCESS] Transformer fine-tuning complete with verified train/test isolation.")


if __name__ == "__main__":
    train_transformer_ner()
