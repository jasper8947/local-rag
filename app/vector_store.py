import faiss
import numpy as np

class VectorStore:
    def __init__(self, dim):
        self.index = faiss.IndexFlatL2(dim)
        self.texts = []
        self.sources = []

    def add(self, embeddings, texts, sources):
        self.index.add(np.array(embeddings).astype("float32"))
        self.texts.extend(texts)
        self.sources.extend(sources)

    def search(self, query_embedding, k=3):
        D, I = self.index.search(
            np.array([query_embedding]).astype("float32"), k
        )

        results = []
        for idx in I[0]:
            results.append({
                "text": self.texts[idx],
                "source": self.sources[idx]
            })
        return results