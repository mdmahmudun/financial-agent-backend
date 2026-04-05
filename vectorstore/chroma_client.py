import chromadb
from config.settings import CHROMA_PERSIST_DIR

def get_chroma_client():
    return chromadb.PersistentClient(
        path=str(CHROMA_PERSIST_DIR)
    )
