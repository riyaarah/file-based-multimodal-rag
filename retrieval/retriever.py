# retrieval/retriever.py
from config import MIN_SCORE
import numpy as np

def cosine_similarity(vec1, vec2):
    vec1 = np.array(vec1)
    vec2 = np.array(vec2)
    return np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2) + 1e-8)

def retrieve(query, store, top_k=5):
    query_emb = store.embed_text(query)
    results = []

    for i, emb in enumerate(store.embeddings):
        score = cosine_similarity(query_emb, emb)
        if score >= MIN_SCORE:
            results.append({
                "source": store.sources[i],
                "text": store.texts[i],
                "score": score
            })

    results = sorted(results, key=lambda x: x["score"], reverse=True)
    return results[:top_k]
