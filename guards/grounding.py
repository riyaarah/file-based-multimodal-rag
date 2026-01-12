# guards/grounding.py
from config import MIN_CHUNKS, MIN_SCORE

def check_grounding(chunks):
    if len(chunks) < MIN_CHUNKS:
        return False, "Not enough chunks retrieved."
    if all(c["score"] < MIN_SCORE for c in chunks):
        return False, "Chunks below minimum score."
    return True, ""
