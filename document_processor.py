import fitz

def extract_text(file_bytes: bytes, filename: str) -> str:
    """Extract text from a PDF or TXT file."""
    if filename.lower().endswith(".pdf"):
        pages = []
        with fitz.open(stream=file_bytes, filetype="pdf") as pdf:
            for page in pdf:
                pages.append(page.get_text())
        text = "\n".join(pages)
    elif filename.lower().endswith(".txt"):
        text = file_bytes.decode("utf-8", errors="replace")
    else:
        raise ValueError("Only PDF and TXT files are supported.")

    if not text.strip():
        raise ValueError("No selectable text was found. Scanned PDFs need OCR.")
    return text

def split_into_chunks(text: str, source: str, chunk_size: int = 900, overlap: int = 150):
    """Split text into overlapping chunks while preserving source filename."""
    cleaned = " ".join(text.split())
    chunks = []
    start = 0
    while start < len(cleaned):
        end = min(start + chunk_size, len(cleaned))
        chunk = cleaned[start:end].strip()
        if chunk:
            chunks.append({"text": chunk, "source": source})
        if end == len(cleaned):
            break
        start = max(end - overlap, start + 1)
    return chunks
