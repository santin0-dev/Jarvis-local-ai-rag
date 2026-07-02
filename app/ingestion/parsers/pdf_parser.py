from pathlib import Path
from pypdf import PdfReader

def parse_pdf_file(path: Path) -> str:
  reader = PdfReader(str(path))

  pages_text: list[str] = []

  for page in reader.pages:
    text = page.extract_text() or ""
    pages_text.append(text)

  return "\n\n".join(pages_text)