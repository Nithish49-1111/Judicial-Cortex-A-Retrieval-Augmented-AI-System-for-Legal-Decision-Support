from sentence_transformers import SentenceTransformer
from rag.config import EMBEDDING_MODEL

# ── Singleton model instance ─────────────────────────────
_model = None


def _get_model():
    """Lazy-load the embedding model."""
    global _model
    if _model is None:
        print(f"[embeddings] Loading model: {EMBEDDING_MODEL}")
        _model = SentenceTransformer(EMBEDDING_MODEL)
    return _model


def embed_texts(texts: list[str]) -> list[list[float]]:
    """Embed a list of text strings into vectors."""
    model = _get_model()
    embeddings = model.encode(texts, show_progress_bar=True)
    return embeddings.tolist()


def embed_query(query: str) -> list[float]:
    """Embed a single query string."""
    model = _get_model()
    return model.encode(query).tolist()
