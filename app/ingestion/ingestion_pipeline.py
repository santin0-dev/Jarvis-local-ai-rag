from app.ingestion.chunker import chunk_text
from app.ingestion.file_walker import walk_files
from app.ingestion.metadata import build_file_metadata
from app.ingestion.parsers.text_parser import parse_text_file

TEXT_EXTENSIONS = {".txt", ".md", ".csv", ".json", ".html"}

def parse_file(path):
  if path.suffix.lower() in TEXT_EXTENSIONS:
    return parse_text_file(path)

  raise ValueError(f"Unsupported file type: {path.suffix}")

def build_chunk_records() -> list[dict]:
  records: list[dict] = []

  for path in walk_files():
    text = parse_file(path)
    chunks = chunk_text(text)
    file_metadata = build_file_metadata(path)

    for chunk_index, chunk in enumerate(chunks):
      records.append(
        {
          "text": chunk,
          "metadata": {
            **file_metadata,
            "chunk_index": chunk_index,
          },
        }
      )
  return records


if __name__ == "__main__":
    chunk_records = build_chunk_records()

    print(f"Built {len(chunk_records)} chunk records")

    if chunk_records:
        print(chunk_records[0])