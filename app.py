# app.py
import os
from ingestion.loader import load_file
from ingestion.chunker import chunk_text
from ingestion.indexer import VectorStore
from retrieval.retriever import retrieve
from guards.grounding import check_grounding
from observability.logger import log
from generation.generator import generate
from evaluation.basic_eval import evaluate_retrieval

# -------------------- TESSERACT CONFIG (Windows) --------------------
import pytesseract

# Update this path if your Tesseract is installed elsewhere
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# --------------------------------------------------------------------

def ingest_folder(folder):
    docs = []
    for f in os.listdir(folder):
        file_path = os.path.join(folder, f)
        if os.path.isfile(file_path):
            docs.extend(load_file(file_path))

    chunks = []
    for d in docs:
        chunks.extend(chunk_text(d))

    store = VectorStore()
    store.build(chunks)
    store.save()
    return store


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python app.py <query> [--debug]")
        exit()

    query = sys.argv[1]
    debug = "--debug" in sys.argv

    store = VectorStore()
    if not os.path.exists("index.pkl"):
        log("Index not found. Ingesting data...")
        store = ingest_folder("sample_data")
    else:
        store.load()
        if debug:
            log("Index loaded successfully.")

    # ============================ RETRIEVAL ============================
    retrieved = retrieve(query, store)
    eval_stats = evaluate_retrieval(retrieved)
    if debug:
        log(f"Eval Stats: {eval_stats}")

    retrieved = sorted(retrieved, key=lambda x: x["score"], reverse=True)[:3]

    # ============================ GROUNDING ============================
    ok, reason = check_grounding(retrieved)
    if not ok:
        print({"error": "Insufficient context", "reason": reason})
        exit()

    if debug:
        log("Retrieved Chunks (filtered):")
        for c in retrieved:
            log(f"{c['source']} | score={c['score']:.2f}")

    # ============================ GENERATION ============================
    result = generate(query, retrieved)
    print(result)
