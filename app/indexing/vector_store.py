import chromadb

from app.config.settings import settings
from app.indexing.embedder import embed_texts

def get_chroma_client():
  settings.chroma_db_dir.mkdir(parents=True, exist_ok=True)

  return chromadb.PersistentClient(
    path=str(settings.chroma_db_dir)
  )

def get_collection():
  client = get_chroma_client()

  return client.get_or_create_collection(
    name = settings.collection_name
  )

def add_chunk_records(records: list[dict]) -> None:
  if not records:
    return
  
  collection = get_collection()

  texts = [record["text"] for record in records]
  embeddings = embed_texts(texts)
  ids = [
    f'{record["metadata"]["file_path"]}:{record["metadata"]["chunk_index"]}'
    for record in records
  ]
  metadatas = [record["metadata"] for record in records]

  collection.upsert(
    ids = ids,
    documents = texts,
    embeddings = embeddings,
    metadatas = metadatas
  )

def count_vectors() -> int:
  collection = get_collection()
  return collection.count()

def clear_vectors() -> None:
  client = get_chroma_client()

  try:
    client.delete_collection(name=settings.collection_name)
  except Exception:
    pass

  client.get_or_create_collection(name=settings.collection_name)

#For testing purposes
if __name__ == "__main__":
    from app.ingestion.ingestion_pipeline import build_chunk_records

    records = build_chunk_records()
    add_chunk_records(records)

    print(f"Added {len(records)} records to Chroma")
    print(f"Total vectors in Chroma: {count_vectors()}")  