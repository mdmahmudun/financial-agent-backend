from typing import List
from config.settings import (
    SEC_CHUNK_SIZE,
    SEC_CHUNK_OVERLAP,
    TRANSCRIPT_CHUNK_SIZE,
    TRANSCRIPT_CHUNK_OVERLAP,
)

def chunk_text(text: str, chunk_size: int, overlap: int) -> List[str]:
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - overlap
    return chunks

def chunk_document(text: str, doc_type: str) -> List[str]:
    if doc_type in ["10K", "10Q", "8K"]:
        return chunk_text(text, SEC_CHUNK_SIZE, SEC_CHUNK_OVERLAP)
    elif doc_type == "transcript":
        return chunk_text(text, TRANSCRIPT_CHUNK_SIZE, TRANSCRIPT_CHUNK_OVERLAP)
    else:
        return chunk_text(text, 800, 100)
