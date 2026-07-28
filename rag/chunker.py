from langchain_text_splitters import RecursiveCharacterTextSplitter
from rag.config import CHUNK_SIZE, CHUNK_OVERLAP


def chunk_text(text: str, source: str = "", page: int = 0) -> list[dict]:
    """
    Split text into overlapping chunks with metadata.
    Returns list of dicts: { text, metadata: { source, page, chunk_index } }
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        length_function=len,
        separators=["\n\n", "\n", ". ", " ", ""],
    )

    chunks = splitter.split_text(text)

    return [
        {
            "text": chunk,
            "metadata": {
                "source": source,
                "page": page,
                "chunk_index": i,
            },
        }
        for i, chunk in enumerate(chunks)
    ]


def chunk_pages(pages: list[dict]) -> list[dict]:
    """
    Chunk multiple pages. Each page is { text, source, page_num }.
    Returns flat list of chunk dicts.
    """
    all_chunks = []
    for page in pages:
        page_chunks = chunk_text(
            text=page["text"],
            source=page.get("source", "unknown"),
            page=page.get("page_num", 0),
        )
        all_chunks.extend(page_chunks)
    return all_chunks
