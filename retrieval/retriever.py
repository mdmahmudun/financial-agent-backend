from vectorstore.chroma_client import get_chroma_client
from vectorstore.embedding import EmbeddingModel

class Retriever:
    def __init__(self, collection_name: str):
        self.client = get_chroma_client()
        self.collection = self.client.get_collection(collection_name)
        self.embedder = EmbeddingModel()

    def retrieve(
        self,
        query: str,
        company: str,
        document_types: list,
        top_k: int = 5,
    ):
        query_embedding = self.embedder.embed([query])[0]

        results = self.collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=top_k,
            where={
                "$and": [
                    {"company": company},
                    {"document_type": {"$in": document_types}},
                    {"visibility": "public"},
                ]
            },
        )

        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]

        retrieved = []
        for doc, meta in zip(documents, metadatas):
            retrieved.append(
                {
                    "text": doc,
                    "metadata": meta,
                }
            )

        return retrieved
