from datetime import datetime

def build_metadata(
    company: str,
    document_type: str,
    source: str,
    visibility: str,
    file_path: str,
):
    return {
        "company": company,
        "document_type": document_type,
        "source": source,
        "visibility": visibility,
        "file_path": file_path,
        "ingested_at": datetime.utcnow().isoformat(),
    }
