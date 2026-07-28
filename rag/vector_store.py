import chromadb
from rag.config import CHROMA_DIR, COLLECTION_NAME


def _get_client():
    """Get persistent ChromaDB client."""
    return chromadb.PersistentClient(path=str(CHROMA_DIR))


def get_collection():
    """Get or create the legal docs collection."""
    client = _get_client()
    return client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
    )


def add_documents(chunks: list[dict], embeddings: list[list[float]]):
    """
    Store document chunks with their embeddings in ChromaDB.
    chunks: list of { text, metadata }
    embeddings: corresponding embedding vectors
    """
    collection = get_collection()

    ids = []
    documents = []
    metadatas = []

    for i, chunk in enumerate(chunks):
        doc_id = f"{chunk['metadata']['source']}_p{chunk['metadata']['page']}_c{chunk['metadata']['chunk_index']}"
        ids.append(doc_id)
        documents.append(chunk["text"])
        metadatas.append(chunk["metadata"])

    # ChromaDB handles batching internally
    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas,
    )

    print(f"[vector_store] Added {len(ids)} chunks to collection '{COLLECTION_NAME}'")
    return len(ids)


def query(query_embedding: list[float], top_k: int = 5) -> dict:
    """
    Search for similar documents using a query embedding.
    Returns ChromaDB query result dict with documents, metadatas, distances.
    """
    collection = get_collection()
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
        include=["documents", "metadatas", "distances"],
    )
    return results


def get_collection_count() -> int:
    """Return total number of chunks stored."""
    collection = get_collection()
    return collection.count()
