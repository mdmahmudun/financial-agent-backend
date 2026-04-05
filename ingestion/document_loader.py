from pathlib import Path



SUPPORTED_EXTENSIONS = [".pdf", ".csv"]

def discover_documents(base_path: Path):
    documents = []
    for path in base_path.rglob("*"):
        if path.suffix.lower() in SUPPORTED_EXTENSIONS:
            documents.append(path)
    return documents

