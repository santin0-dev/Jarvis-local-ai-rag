from pathlib import Path
from docx import Document

def parse_docx_file(path: Path) -> str:
  document = Document(str(path))

  paragraphs = [
    paragraph.text
    for paragraph in document.paragraphs
    if paragraph.text.strip()
  ]

  return "\n\n".join(paragraphs)