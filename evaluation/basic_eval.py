
import numpy as np

def evaluate_retrieval(retrieved):
    if not retrieved:
        return {"num_chunks": 0, "avg_score": 0.0}

    scores = [c["score"] for c in retrieved]
    return {
        "num_chunks": len(scores),
        "avg_score": float(np.mean(scores))
    }
