from app.config.settings import settings

def chunk_text(text: str) -> list[str]:
  chunks: list[str] = []

  start = 0
  text_length = len(text)

  while start < text_length:
    end = start + settings.chunk_size
    chunk = text[start:end].strip()

    if chunk:
      chunks.append(chunk)

    start = end - settings.chunk_overlap

  return chunks
  

#For testing purposes
if __name__ == "__main__":
    sample_text = "abcdefghijklmnopqrstuvwxyz " * 100
    chunks = chunk_text(sample_text)

    print(f"Created {len(chunks)} chunks")
    print("First chunk:")
    print(chunks[0])