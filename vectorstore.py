import numpy as np
from embeddings import LocalHashEmbeddings


class SimpleVectorStore:
    def __init__(self):
        self.embedder = LocalHashEmbeddings()
        self.items = []
        self.matrix = np.empty((0, self.embedder.dimensions), dtype=np.float32)

    def add(self, chunks):
        if not chunks:
            return
        self.items.extend(chunks)
        self.matrix = self.embedder.embed_documents(
            [item["text"] for item in self.items]
        )

    def search(self, query, k=4):
        if not self.items:
            return []
        q_vec = self.embedder.embed_query(query)
        scores = self.matrix @ q_vec
        top_k = np.argsort(scores)[::-1][:k]
        return [self.items[i] for i in top_k]
