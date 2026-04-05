from pathlib import Path

# Models
OPENAI_MODEL = "gpt-3.5-turbo"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Paths
BASE_DIR = Path(__file__).resolve().parents[1]

DATA_DIR = BASE_DIR / "data"
PUBLIC_DATA_DIR = DATA_DIR / "public"
PRIVATE_DATA_DIR = DATA_DIR / "private"

CHROMA_PERSIST_DIR = BASE_DIR / "chroma_db"

# Chunking
SEC_CHUNK_SIZE = 1000
SEC_CHUNK_OVERLAP = 150

TRANSCRIPT_CHUNK_SIZE = 700
TRANSCRIPT_CHUNK_OVERLAP = 100
