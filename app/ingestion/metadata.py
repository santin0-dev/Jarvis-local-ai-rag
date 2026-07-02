import hashlib
from pathlib import Path

def build_file_hash(path: Path) -> str:
  hasher = hashlib.sha256()

  with path.open("rb") as file:
    for chunk in iter(lambda: file.read(1024 * 1024), b""):
      hasher.update(chunk)

  return hasher.hexdigest()  

def build_file_metadata(path: Path) -> dict:
  start = path.stat()

  return {
    "file_path": str(path),
    "file_name": path.name,
    "file_extension": path.suffix.lower(),
    "parent_folder": str(path.parent),
    "file_size_bytes": start.st_size,
    "modified_time": start.st_mtime,
    "content_hash": build_file_hash(path)
  }

#For testing purposes
if __name__ == "__main__":
    test_path = Path("C:/Users/User/Desktop/Jarvis_Knowledge/notes/test_note.txt")
    print(build_file_metadata(test_path))