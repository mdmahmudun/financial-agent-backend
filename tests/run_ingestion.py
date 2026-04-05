from ingestion.ingest_pipeline import ingest_documents
from vectorstore.indexer import ChromaIndexer
from config.settings import PUBLIC_DATA_DIR, PRIVATE_DATA_DIR

def run_ingestion():
    print("Ingesting public data...")
    public_units = ingest_documents(PUBLIC_DATA_DIR, visibility="public")
    public_indexer = ChromaIndexer("public_knowledge")
    public_indexer.index(public_units)

    # print("Ingesting private data...")
    # private_units = ingest_documents(PRIVATE_DATA_DIR, visibility="private")
    # private_indexer = ChromaIndexer("private_knowledge")
    # private_indexer.index(private_units)

    print("Ingestion complete.")

if __name__ == "__main__":
    run_ingestion() 
