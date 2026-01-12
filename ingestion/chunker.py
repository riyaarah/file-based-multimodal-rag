# ingestion/chunker.py
from config import CHUNK_SIZE, CHUNK_OVERLAP

def chunk_text(doc):
    text = doc["text"]
    source = doc["source"]
    chunks = []

    start = 0
    while start < len(text):
        end = min(start + CHUNK_SIZE, len(text))
        chunk_text = text[start:end]
        chunks.append({"source": source, "text": chunk_text})
        start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks
