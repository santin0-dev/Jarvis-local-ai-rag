from app.indexing.document_store import get_connection

def create_keyword_index() -> None:
  with get_connection() as connection:
    connection.execute(
      """
      CREATE VIRTUAL TABLE IF NOT EXISTS chunks_fts
      USING fts5(
      text,
      file_path,
      file_name,
      content='chunks',
      content_rowid='id'
      )
      """
    )

def drop_keyword_index() -> None:
  with get_connection() as connection:
    connection.execute("DROP TABLE IF EXISTS chunks_fts")

def rebuild_keyword_index() -> None:
  drop_keyword_index()
  create_keyword_index()

  with get_connection() as connection:
    connection.execute("INSERT INTO chunks_fts(chunks_fts) VALUES ('rebuild')")

def count_keyword_rows() -> int:
  create_keyword_index()

  with get_connection() as connection:
    result = connection.execute("SELECT COUNT(*) FROM chunks_fts").fetchone()
    return result[0]

if __name__ == "__main__":
  rebuild_keyword_index()
  print(f"Keyword index rows: {count_keyword_rows()}")
