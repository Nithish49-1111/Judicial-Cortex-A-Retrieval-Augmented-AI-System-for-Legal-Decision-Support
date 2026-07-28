import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# ── Paths ────────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DOCUMENTS_DIR = DATA_DIR / "documents"
CHROMA_DIR = BASE_DIR / "chroma_db"

# Create dirs if missing
DOCUMENTS_DIR.mkdir(parents=True, exist_ok=True)
CHROMA_DIR.mkdir(parents=True, exist_ok=True)

# ── API Keys ─────────────────────────────────────────────
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_BASE_URL = "https://api.groq.com/openai/v1"

# External search API keys (all optional — graceful degradation)
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY", "")
INDIAN_KANOON_TOKEN = os.getenv("INDIAN_KANOON_TOKEN", "")
BRAVE_SEARCH_API_KEY = os.getenv("BRAVE_SEARCH_API_KEY", "")

# ── Model Settings ───────────────────────────────────────
EMBEDDING_MODEL = "all-MiniLM-L6-v2"          # sentence-transformers (free, local)
LLM_MODEL = "llama-3.3-70b-versatile"         # Groq model (free tier, fast)

# ── Chunking Settings ────────────────────────────────────
CHUNK_SIZE = 500          # characters per chunk
CHUNK_OVERLAP = 100       # overlap between chunks

# ── Retrieval Settings ───────────────────────────────────
TOP_K = 5                 # number of results to retrieve
COLLECTION_NAME = "lawyr_legal_docs"

# ── External Search Settings ─────────────────────────────
WEB_SEARCH_MAX_RESULTS = 5       # max results per web search source
INDIAN_KANOON_MAX_RESULTS = 3    # case law results from Indian Kanoon
WIKIPEDIA_MAX_RESULTS = 2        # concept articles from Wikipedia
