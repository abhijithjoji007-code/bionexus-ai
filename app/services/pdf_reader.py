from io import BytesIO
from pypdf import PdfReader
from app.config import MAX_PDF_PAGES

def extract_pdf_text(data: bytes) -> str:
    reader = PdfReader(BytesIO(data))
    chunks = []
    for page in reader.pages[:MAX_PDF_PAGES]:
        text = page.extract_text() or ""
        if text.strip():
            chunks.append(text)
    return "\n\n".join(chunks)[:30000]
