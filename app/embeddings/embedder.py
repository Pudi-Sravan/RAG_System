from sentence_transformers import SentenceTransformer
import time

class Embedder:
    def __init__(self, model_name):
        print(f"\n[EMBEDDINGS] Loading embedder: {model_name}")
        self.model = SentenceTransformer(model_name)

    def embed(self, texts):
        print(f"[EMBEDDINGS] Encoding {len(texts)} chunks...")
        start = time.time()
        embeddings = self.model.encode(texts, convert_to_numpy=True)
        end = time.time()
        print(f"[EMBEDDINGS] Embedding shape: {embeddings.shape}")
        print(f"[EMBEDDINGS] Time taken: {end - start:.2f}s")
        return embeddings
