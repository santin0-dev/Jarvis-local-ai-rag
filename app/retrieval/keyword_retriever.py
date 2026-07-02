from app.config.settings import settings
from app.indexing.document_store import get_connection
from app.indexing.keyword_index import create_keyword_index

def retrieve_keyword_chunks(query: str, top_k: int | None = None) -> list[dict]:
  create_keyword_index()

  number_of_results = top_k or settings.default_top_k

  with get_connection() as connection:
    rows = connection.execute(
      """
      SELECT
        chunks.text,
        chunks.file_path,
        chunks.file_name,
        chunks.file_extension,
        chunks.parent_folder,
        chunks.file_size_bytes,
        chunks.modified_time,
        chunks.content_hash,
        chunks.chunk_index,
        bm25(chunks_fts) AS score
      FROM chunks_fts
      JOIN chunks ON chunks_fts.rowid = chunks.id
      WHERE chunks_fts MATCH ?
      ORDER BY score
      LIMIT ?
      """,
      (query, number_of_results),
    ).fetchall()
  
  results: list[dict] = []

  for row in rows:
    results.append(
      {
        "text": row[0],
        "metadata":{
          "file_path": row[1],
          "file_name": row[2],
          "file_extension": row[3],
          "parent_folder": row[4],
          "file_size_bytes": row[5],
          "modified_time": row[6],
          "content_hash": row[7],
          "chunk_index": row[8],
        },
        "score": row[9],
      }
    )
  return results

if __name__ == "__main__":
    query = "test"
    chunks = retrieve_keyword_chunks(query, top_k=5)

    print(f"Retrieved {len(chunks)} keyword chunks")

    for chunk in chunks:
        print("---")
        print(f"Score: {chunk['score']}")
        print(f"Source: {chunk['metadata']['file_path']}")
        print(chunk["text"])