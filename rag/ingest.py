"""
Ingestion pipeline: PDF / JSON → text extraction → chunking → embedding → ChromaDB
"""
import json
import fitz  # PyMuPDF
from pathlib import Path

from rag.config import DOCUMENTS_DIR, DATA_DIR
from rag.chunker import chunk_pages
from rag.embeddings import embed_texts
from rag.vector_store import add_documents, get_collection_count


def extract_pdf(pdf_path: Path) -> list[dict]:
    """Extract text from each page of a PDF."""
    doc = fitz.open(str(pdf_path))
    pages = []
    for page_num in range(len(doc)):
        page = doc[page_num]
        text = page.get_text()
        if text.strip():
            pages.append({
                "text": text,
                "source": pdf_path.name,
                "page_num": page_num + 1,
            })
    doc.close()
    print(f"[ingest] Extracted {len(pages)} pages from {pdf_path.name}")
    return pages


def extract_json(json_path: Path) -> list[dict]:
    """
    Extract text from a JSON file.
    Expected format: list of { "title": "...", "content": "..." }
    or { "articles": [ { "article": "...", "text": "..." } ] }
    """
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    pages = []

    # Handle list of articles/sections
    if isinstance(data, list):
        for i, item in enumerate(data):
            text = ""
            if "title" in item:
                text += item["title"] + "\n\n"
            if "content" in item:
                text += item["content"]
            elif "text" in item:
                text += item["text"]
            if text.strip():
                pages.append({
                    "text": text.strip(),
                    "source": json_path.name,
                    "page_num": i + 1,
                })
    # Handle dict with "articles" key
    elif isinstance(data, dict) and "articles" in data:
        for i, article in enumerate(data["articles"]):
            text = ""
            if "article" in article:
                text += f"Article {article['article']}\n\n"
            if "title" in article:
                text += article["title"] + "\n\n"
            if "text" in article:
                text += article["text"]
            if text.strip():
                pages.append({
                    "text": text.strip(),
                    "source": json_path.name,
                    "page_num": i + 1,
                })

    print(f"[ingest] Extracted {len(pages)} entries from {json_path.name}")
    return pages


def ingest_file(file_path: Path) -> int:
    """Ingest a single file (PDF or JSON) into the vector store."""
    suffix = file_path.suffix.lower()

    if suffix == ".pdf":
        pages = extract_pdf(file_path)
    elif suffix == ".json":
        pages = extract_json(file_path)
    elif suffix == ".txt":
        text = file_path.read_text(encoding="utf-8")
        pages = [{"text": text, "source": file_path.name, "page_num": 1}]
    else:
        print(f"[ingest] Skipping unsupported file: {file_path.name}")
        return 0

    if not pages:
        print(f"[ingest] No text extracted from {file_path.name}")
        return 0

    # Chunk
    chunks = chunk_pages(pages)
    print(f"[ingest] Created {len(chunks)} chunks from {file_path.name}")

    # Embed
    texts = [c["text"] for c in chunks]
    embeddings = embed_texts(texts)

    # Store
    count = add_documents(chunks, embeddings)
    return count


def ingest_all():
    """Ingest all supported files from documents/ and data/ directories."""
    total = 0

    # Ingest PDFs from documents/
    if DOCUMENTS_DIR.exists():
        for file_path in sorted(DOCUMENTS_DIR.iterdir()):
            if file_path.suffix.lower() in (".pdf", ".txt"):
                total += ingest_file(file_path)

    # Ingest JSON reference data from data/
    if DATA_DIR.exists():
        for file_path in sorted(DATA_DIR.iterdir()):
            if file_path.suffix.lower() == ".json":
                total += ingest_file(file_path)

    print(f"\n[ingest] ✅ Done! Total chunks ingested: {total}")
    print(f"[ingest] Collection now has {get_collection_count()} documents")
    return total


if __name__ == "__main__":
    ingest_all()
