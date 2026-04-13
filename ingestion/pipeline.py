def sliding_window(text, window_size=2500, overlap=500):
    chunks = []
    start = 0

    while start < len(text):
        end = start + window_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += (window_size - overlap)

    return chunks


def build_pipeline(document, KnowledgeChunk):
    chunks = sliding_window(document)
    pyramid = [KnowledgeChunk(chunk) for chunk in chunks]
    return pyramid