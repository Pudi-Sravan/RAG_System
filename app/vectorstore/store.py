import faiss
import numpy as np
import pickle

class VectorStore:
    def __init__(self, dim):
        print(f"\n[VECTORSTORE] Creating FAISS index with dimension {dim}")
        self.index = faiss.IndexFlatL2(dim)
        self.texts = []

    def add(self, embeddings, chunks):
        print(f"[VECTORSTORE] Adding {len(chunks)} vectors to FAISS index")
        self.index.add(embeddings)
        self.texts.extend(chunks)
        print("[VECTORSTORE] Done")

    def save(self, path="models/faiss_index.bin"):
        print(f"[VECTORSTORE] Saving FAISS index → {path}")
        faiss.write_index(self.index, path)
        pickle.dump(self.texts, open("models/chunks.pkl", "wb"))
        print("[VECTORSTORE] Saved successfully")

    def load(self, path="models/faiss_index.bin"):
        print(f"[VECTORSTORE] Loading FAISS index from {path}")
        self.index = faiss.read_index(path)
        self.texts = pickle.load(open("models/chunks.pkl", "rb"))
        print(f"[VECTORSTORE] Loaded {len(self.texts)} text chunks")
