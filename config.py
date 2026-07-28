from pathlib import Path

# ==========================================
# Project Paths
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parent

DATA_DIR = PROJECT_DIR / "data"

NOTEBOOK_DIR = PROJECT_DIR / "notebooks"

ASSET_DIR = PROJECT_DIR / "assets"

# ==========================================
# Files
# ==========================================

KNOWLEDGE_BASE = DATA_DIR / "02 - knowledge_base.json"

VECTOR_INDEX = DATA_DIR / "04 - drug_vector_index.faiss"

EMBEDDINGS = DATA_DIR / "03 - embeddings.npy"

CONFIG = DATA_DIR / "04 - vector_index_config.json"

# ==========================================
# Models
# ==========================================

EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"

LLM_MODEL = "phi3:mini"

TOP_K = 3