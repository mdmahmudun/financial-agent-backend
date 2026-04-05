from sentence_transformers import SentenceTransformer
from config.settings import EMBEDDING_MODEL

class EmbeddingModel:
    def __init__(self):
        self.model = SentenceTransformer(EMBEDDING_MODEL)

    def embed(self, texts):
        return self.model.encode(texts, show_progress_bar=True)
