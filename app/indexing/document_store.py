import sqlite3

from app.config.settings import settings

EXPECTED_CHUNK_COLUMNS = {
  "id",
  "text",
  "file_path",
  "file_name",
  "file_extension",
  "parent_folder",
  "file_size_bytes",
  "modified_time",
  "content_hash",
  "chunk_index",
}

def get_connection() -> sqlite3.Connection:
  settings.data_dir.mkdir(parents=True, exist_ok=True)
  return sqlite3.connect(settings.sqlite_db_path)

def create_tables() -> None:
  with get_connection() as connection:
    connection.execute(
      """
      CREATE TABLE IF NOT EXISTS chunks (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          text TEXT NOT NULL,
          file_path TEXT NOT NULL,
          file_name TEXT NOT NULL,
          file_extension TEXT NOT NULL,
          parent_folder TEXT NOT NULL,
          file_size_bytes INTEGER NOT NULL,
          modified_time REAL NOT NULL,
          content_hash TEXT NOT NULL,
          chunk_index INTEGER NOT NULL
        )
      
      """
    )
    existing_columns = {
      row[1]
      for row in connection.execute("PRAGMA table_info(chunks)").fetchall()
    }

    if not EXPECTED_CHUNK_COLUMNS.issubset(existing_columns):
      connection.execute("DROP TABLE IF EXISTS chunks")
      connection.execute(
        """
        CREATE TABLE chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            file_path TEXT NOT NULL,
            file_name TEXT NOT NULL,
            file_extension TEXT NOT NULL,
            parent_folder TEXT NOT NULL,
            file_size_bytes INTEGER NOT NULL,
            modified_time REAL NOT NULL,
            content_hash TEXT NOT NULL,
            chunk_index INTEGER NOT NULL
          )
        """
      )

def save_chunk_records(records: list[dict]) -> None:
  create_tables()

  file_paths = list({
    record["metadata"]["file_path"]
    for record in records
  })

  delete_chunks_for_files(file_paths)

  with get_connection() as connection:
    connection.executemany(
      """
      INSERT INTO chunks (
      text,
      file_path,
      file_name,
      file_extension,
      parent_folder,
      file_size_bytes,
      modified_time,
      content_hash,
      chunk_index
      )
      VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
      """,
      [
        (
          record["text"],
          record["metadata"]["file_path"],
          record["metadata"]["file_name"],
          record["metadata"]["file_extension"],
          record["metadata"]["parent_folder"],
          record["metadata"]["file_size_bytes"],
          record["metadata"]["modified_time"],
          record["metadata"]["content_hash"],
          record["metadata"]["chunk_index"]
        )
        for record in records
      ],
    )

def count_chunks() -> int:
  create_tables()

  with get_connection() as connection:
    result = connection.execute("SELECT COUNT(*) FROM chunks").fetchone()
    return result[0]

def clear_chunks() -> None:
  create_tables()

  with get_connection() as connection:
    connection.execute("DELETE FROM chunks")


def delete_chunks_for_files(file_paths: list[str]) -> None:
  if not file_paths:
    return

  create_tables()

  placeholders = ", ".join("?" for _ in file_paths)

  with get_connection() as connection:
    connection.execute(
      f"DELETE FROM chunks WHERE file_path IN ({placeholders})",
      file_paths
    )

def drop_chunks_table() -> None:
    with get_connection() as connection:
        connection.execute("DROP TABLE IF EXISTS chunks")

if __name__ == "__main__":
    from app.ingestion.ingestion_pipeline import build_chunk_records

    records = build_chunk_records()
    save_chunk_records(records)

    print(f"Saved {len(records)} chunk records")
    print(f"Total chunks in database: {count_chunks()}")
