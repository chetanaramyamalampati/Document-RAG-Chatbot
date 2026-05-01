from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class SimpleMemoryStore:
    def __init__(self):
        self.documents = []
        self.vectorizer = TfidfVectorizer()
        self.matrix = None

    def add_documents(self, docs: list[str]):
        self.documents.extend(docs)
        self.matrix = self.vectorizer.fit_transform(self.documents)

    def search(self, query: str, top_k: int = 3) -> list[str]:
        if not self.documents or self.matrix is None:
            return []
        query_vec = self.vectorizer.transform([query])
        scores = cosine_similarity(query_vec, self.matrix)[0]
        ranked = scores.argsort()[::-1][:top_k]
        return [self.documents[i] for i in ranked]
