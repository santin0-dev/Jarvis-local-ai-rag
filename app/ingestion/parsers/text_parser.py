from pathlib import Path

def parse_text_file(path: Path) -> str:
  return path.read_text(encoding="utf-8", errors="ignore")

'''
Give me a .txt/.md/.csv/.json file.
I open it.
I return the text inside.
'''