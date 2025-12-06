from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_text(text: str, chunk_size=700, chunk_overlap=100):
    print(f"\n[CHUNKING] Splitting text...")
    print(f"[CHUNKING] Input text length: {len(text)} chars")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    chunks = splitter.split_text(text)

    print(f"[CHUNKING] Created {len(chunks)} chunks")
    for i, chunk in enumerate(chunks[:3]):
        print(f"  - Chunk {i+1} preview: {chunk[:80]}...")

    return chunks
