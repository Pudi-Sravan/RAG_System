class Retriever:
    def __init__(self, vectorstore, embedder):
        self.db = vectorstore
        self.embedder = embedder

    def search(self, query, k=5):
        print(f"\n[RETRIEVAL] Query: {query}")
        q_emb = self.embedder.embed([query])

        print(f"[RETRIEVAL] Running FAISS search for top {k} matches...")
        distances, indices = self.db.index.search(q_emb, k)

        results = [self.db.texts[i] for i in indices[0]]

        for rank, (idx, dist) in enumerate(zip(indices[0], distances[0])):
            print(f"  - Rank {rank+1}: index {idx}, score {dist}")

        return results
