from vectorstore.embedding import EmbeddingModel
from vectorstore.chroma_client import get_chroma_client
from tqdm import tqdm

class ChromaIndexer:
    def __init__(self, collection_name):
        self.client = get_chroma_client()
        self.collection = self.client.get_or_create_collection(collection_name)
        self.embedder = EmbeddingModel()

    def index(self, knowledge_units):
        texts = [ku["text"] for ku in knowledge_units]
        metadatas = [ku["metadata"] for ku in knowledge_units]

        embeddings = self.embedder.embed(texts)

        ids = [f"doc_{i}" for i in range(len(texts))]

        self.collection.add(
            documents=texts,
            embeddings=embeddings.tolist(),
            metadatas=metadatas,
            ids=ids,
        )

