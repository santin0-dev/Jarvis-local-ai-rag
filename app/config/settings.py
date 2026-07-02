from pathlib import Path
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
  project_root: Path = Path(__file__).resolve().parents[2]

  data_dir: Path = project_root / "data"
  index_dir: Path = project_root / "indexes"
  sqlite_db_path: Path = data_dir / "jarvis.db"
  chroma_db_dir: Path = index_dir / "chroma"

  folders_to_index: list[Path] = [
    Path.home() / "Desktop" / "Jarvis_Knowledge"
  ]

  ignored_folders: set[str] = {
    ".git",
    ".venv",
    "__pycache__",
    "node_modules",
    "AppData",
    "Downloads",
  }

  allowed_file_extensions: set[str] = {
    ".txt",
    ".md",
    ".pdf",
    ".html",
    ".csv",
    ".json",
    ".docx"
  }

  chunk_size: int = 800
  chunk_overlap: int = 120

  embedding_model_name: str = "sentence-transformers/all-MiniLM-L6-v2"
  collection_name: str = "jarvis_documents"

  default_top_k: int = 5
  candidate_k: int = 30

  ollama_base_url: str = "http://localhost:11434"
  generation_model: str = "qwen2.5:1.5b"


settings = Settings()