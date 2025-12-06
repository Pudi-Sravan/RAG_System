from fastapi import FastAPI
from pydantic import BaseModel

from app.retrieval.retriever import Retriever
from app.embeddings.embedder import Embedder
from app.vectorstore.store import VectorStore
from app.llm.generator import LLM
from app.config import OPENAI_API_KEY, EMBED_MODEL

app = FastAPI(title="RAG Chatbot API")

# Load components once
embedder = Embedder(EMBED_MODEL)

vs = VectorStore(dim=384)
vs.load()

retriever = Retriever(vs, embedder)
llm = LLM(OPENAI_API_KEY)


# Request model
class Query(BaseModel):
    question: str


@app.post("/ask")
def ask_question(payload: Query):
    question = payload.question
    context = retriever.search(question)
    answer = llm.answer(question, "\n".join(context))
    return {
        "question": question,
        "answer": answer,
        "context_chunks": context     # useful for debugging
    }
