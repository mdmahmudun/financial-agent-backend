from retrieval.retriever import Retriever

def run_retrieval_test():
    retriever = Retriever(collection_name="public_knowledge")

    query = "What are the main risks mentioned by the company?"
    company = "AAPL"
    document_types = ["10K", "10Q", "8K"]

    results = retriever.retrieve(
        query=query,
        company=company,
        document_types=document_types,
        top_k=5,
    )

    print("\n=== RETRIEVAL RESULTS ===\n")

    for i, res in enumerate(results, start=1):
        print(f"\n--- Result {i} ---")
        print(f"Company: {res['metadata']['company']}")
        print(f"Document Type: {res['metadata']['document_type']}")
        print(f"Source File: {res['metadata']['file_path']}")
        print("\nText Snippet:\n")
        print(res["text"][:800])  # print first 800 chars only

if __name__ == "__main__":
    run_retrieval_test()
