from app.ingestion.ingestion_pipeline import build_chunk_records
from app.indexing.document_store import drop_chunks_table, count_chunks, clear_chunks,save_chunk_records
from app.indexing.keyword_index import drop_keyword_index, rebuild_keyword_index
from app.indexing.vector_store import add_chunk_records, clear_vectors, count_vectors

def run_indexing() -> None:
  records = build_chunk_records()

  print(f"Built {len(records)} chunk records")

  save_chunk_records(records)
  print(f"SQLite total chunks: {count_chunks()}")

  rebuild_keyword_index()
  print("Keyword index rebuilt")

  add_chunk_records(records)
  print(f"Chroma total vectors: {count_vectors()}")

def reset_index() -> None:
  drop_keyword_index()
  drop_chunks_table()
  clear_chunks()
  print("Cleared SQLite chunks")
  clear_vectors()
  print("Cleared Chroma vectors")

def rebuild_index() -> None:
  reset_index()
  run_indexing()

#For testing purposes
if __name__ == "__main__":
    run_indexing()
