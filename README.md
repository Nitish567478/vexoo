# Vexoo Assignment

## Setup
pip install transformers datasets peft

## Run Ingestion
from ingestion.pipeline import build_pipeline
from ingestion.pyramid import KnowledgeChunk
from ingestion.retrieval import retrieve

text = open("sample.txt").read()
pipeline = build_pipeline(text, KnowledgeChunk)

result = retrieve("your query", pipeline)
print(result.summary)

## Run Training
python training/train.py

## Notes
- Uses sliding window ingestion
- Knowledge pyramid for structured representation
- LoRA for efficient fine-tuning
"""


# =========================
# report (copy into PDF)
# =========================

"""
Vexoo Assignment Summary

Ingestion:
Implemented a sliding window strategy with overlap to preserve context. Built a Knowledge Pyramid with raw text, summaries, categories, and keywords. Retrieval uses multi-level similarity scoring.

Training:
Fine-tuned LLaMA 3.2 1B using GSM8K dataset (3000 train, 1000 test). Applied LoRA for parameter-efficient training. Used Hugging Face Trainer for training loop.

Design Decisions:
Focused on modular architecture for scalability. Used simple summarization and keyword extraction to emphasize system design. Chose LoRA to reduce compute requirements.

