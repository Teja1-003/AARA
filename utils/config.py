"""
Central configuration for AARA.
Secrets come from .env; everything else has safe defaults
that can be overridden by environment variables.
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# ---------- Paths ----------
BASE_DIR = Path(__file__).resolve().parent.parent   # project root (AARA/)
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

load_dotenv(BASE_DIR / ".env")


def _get_int(name: str, default: int) -> int:
    try:
        return int(os.getenv(name, default))
    except ValueError:
        return default


def _get_bool(name: str, default: bool) -> bool:
    return os.getenv(name, str(default)).lower() in ("1", "true", "yes")


# ---------- App / UI ----------
APP_NAME = "AARA"
APP_TITLE = "AARA – Agentic AI Research Assistant"
PAGE_LAYOUT = "centered"
DEBUG = _get_bool("AARA_DEBUG", False)
LOG_LEVEL = os.getenv("AARA_LOG_LEVEL", "DEBUG" if DEBUG else "INFO")

# ---------- Safety / agent limits ----------
MAX_ITERATIONS = _get_int("AARA_MAX_ITERATIONS", 1)   # hard stop on research loops
MIN_TOPIC_LENGTH = 3
MAX_TOPIC_LENGTH = 200

# ---------- Web search ----------
SEARCH_URL = "https://api.duckduckgo.com/"
SEARCH_MAX_RESULTS = _get_int("AARA_SEARCH_MAX_RESULTS", 3)
SEARCH_TIMEOUT = _get_int("AARA_SEARCH_TIMEOUT", 10)  # seconds
USER_AGENT = "AARA-Research-Assistant/0.1"

# ---------- LLM ----------
LLM_PROVIDER = os.getenv("AARA_LLM_PROVIDER", "")     # e.g. "anthropic", "openai"
LLM_MODEL = os.getenv("AARA_LLM_MODEL", "")
LLM_API_KEY = os.getenv("AARA_LLM_API_KEY", "")       # never hard-code this
LLM_TEMPERATURE = float(os.getenv("AARA_LLM_TEMPERATURE", "0.3"))
LLM_MAX_TOKENS = _get_int("AARA_LLM_MAX_TOKENS", 1024)

# ---------- CrewAI ----------
CREW_VERBOSE = _get_bool("AARA_CREW_VERBOSE", DEBUG)
AGENT_MAX_ITER = _get_int("AARA_AGENT_MAX_ITER", 3)

# ---------- Vector store (FAISS) ----------
VECTOR_INDEX_PATH = DATA_DIR / "faiss.index"
EMBEDDING_MODEL = os.getenv("AARA_EMBEDDING_MODEL", "")
RETRIEVAL_TOP_K = _get_int("AARA_RETRIEVAL_TOP_K", 4)


def validate() -> list[str]:
    """Return a list of config problems (empty list = OK)."""
    problems = []
    if MAX_ITERATIONS < 1:
        problems.append("AARA_MAX_ITERATIONS must be >= 1")
    if LLM_PROVIDER and not LLM_API_KEY:
        problems.append("AARA_LLM_API_KEY is missing from .env")
    return problems