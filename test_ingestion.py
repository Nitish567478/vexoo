from ingestion.pipeline import build_pipeline
from ingestion.pyramid import KnowledgeChunk
from ingestion.retrieval import retrieve

# Load document
with open("sample.txt", "r") as f:
    text = f.read()

# Build pipeline
pyramid = build_pipeline(text, KnowledgeChunk)

# Query
query = "solve math equation"

result = retrieve(query, pyramid)

print("Category:", result.category)
print("Summary:", result.summary)
print("Keywords:", result.keywords)