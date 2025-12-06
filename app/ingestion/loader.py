import pypdf

def load_pdf(path: str) -> str:
    print(f"\n[INGESTION] Loading PDF from: {path}")
    reader = pypdf.PdfReader(path)
    text = ""

    for i, page in enumerate(reader.pages):
        print(f"[INGESTION] Extracting text from page {i+1}/{len(reader.pages)}")
        text += page.extract_text() + "\n"

    print(f"[INGESTION] Total extracted characters: {len(text)}")
    return text.strip()
