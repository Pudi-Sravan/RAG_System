from app.ingestion.loader import load_pdf
from app.ingestion.chunker import chunk_text
from app.embeddings.embedder import Embedder
from app.vectorstore.store import VectorStore
from app.retrieval.retriever import Retriever
from app.llm.generator import LLM
from app.config import OPENAI_API_KEY, EMBED_MODEL

def build_rag(pdf_path):
    # INGESTION
    text = load_pdf(pdf_path)
    chunks = chunk_text(text)

    # EMBEDDINGS
    embedder = Embedder(EMBED_MODEL)
    emb = embedder.embed(chunks)

    # VECTORSTORE
    vs = VectorStore(dim=emb.shape[1])
    vs.add(emb, chunks)
    vs.save()

    print("RAG DB built successfully!")

def query_rag(question):
    embedder = Embedder(EMBED_MODEL)
    vs = VectorStore(dim=384)
    vs.load()

    retriever = Retriever(vs, embedder)
    context = retriever.search(question)

    llm = LLM()
    answer = llm.answer(question, "\n".join(context))
    return answer

if __name__ == "__main__":
    # Step 1: Build database
    build_rag("data/raw/resume.pdf")

    # Step 2: Query system
    print(query_rag("What is this PDF about?"))
