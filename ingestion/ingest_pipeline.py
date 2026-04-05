from ingestion.document_loader import discover_documents
from ingestion.pdf_parser import parse_pdf
from ingestion.csv_parser import parse_csv
from ingestion.text_cleaner import clean_text
from ingestion.chunking import chunk_document
from ingestion.metadata import build_metadata


def infer_company(file_path):
    parts = list(file_path.parts)

    if "sec_filings" in parts:
        idx = parts.index("sec_filings")
        return parts[idx + 1]

    if "earnings_calls" in parts:
        idx = parts.index("earnings_calls")
        return parts[idx + 1]

    if "financial_statements" in parts:
        idx = parts.index("financial_statements")
        return parts[idx + 1]

    return "UNKNOWN"


def infer_doc_type(file_path):
    parts = [p.lower() for p in file_path.parts]
    filename = file_path.name.lower()

    if "10k" in parts:
        return "10K"
    if "10q" in parts:
        return "10Q"
    if "8k" in parts:
        return "8K"

    if "earnings_calls" in parts:
        if "transcript" in filename:
            return "transcript"
        if "press" in filename or "release" in filename:
            return "earnings_press_release"
        return "transcript"

    if file_path.suffix == ".csv":
        return "financial_statement"

    return "unknown"


def ingest_documents(base_path, visibility):
    knowledge_units = []

    files = discover_documents(base_path)
    for file_path in files:
        company = infer_company(file_path)
        doc_type = infer_doc_type(file_path)
        print(company, doc_type)

        if file_path.suffix == ".pdf":
            print(file_path)
            raw_text = parse_pdf(file_path)
            raw_text = clean_text(raw_text)
            chunks = chunk_document(raw_text, doc_type)

        elif file_path.suffix == ".csv":
            rows = parse_csv(file_path)
            print(file_path)
            chunks = rows

        else:
            continue

        for chunk in chunks:
            metadata = build_metadata(
                company=company,
                document_type=doc_type,
                source="public" if visibility == "public" else "user_upload",
                visibility=visibility,
                file_path=str(file_path),
            )
            knowledge_units.append(
                {
                    "text": chunk,
                    "metadata": metadata,
                }
            )

    return knowledge_units
