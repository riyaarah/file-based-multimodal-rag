# ingestion/indexer.py
import os
import pickle
from sentence_transformers import SentenceTransformer
from config import EMBEDDING_MODEL

class VectorStore:
    def __init__(self):
        self.texts = []
        self.sources = []
        self.embeddings = []
        self.model = SentenceTransformer(EMBEDDING_MODEL)

    def build(self, chunks):
        for c in chunks:
            self.texts.append(c["text"])
            self.sources.append(c["source"])
            self.embeddings.append(self.model.encode(c["text"]).tolist())

    def save(self, path="index.pkl"):
        with open(path, "wb") as f:
            pickle.dump({
                "texts": self.texts,
                "sources": self.sources,
                "embeddings": self.embeddings
            }, f)

    def load(self, path="index.pkl"):
        if not os.path.exists(path):
            raise FileNotFoundError("Index or store file not found.")
        with open(path, "rb") as f:
            data = pickle.load(f)
            self.texts = data["texts"]
            self.sources = data["sources"]
            self.embeddings = data["embeddings"]

    def embed_text(self, text):
        return self.model.encode(text).tolist()
