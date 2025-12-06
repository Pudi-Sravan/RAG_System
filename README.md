# RAG System

A Retrieval-Augmented Generation (RAG) system that processes documents and answers questions about their content using local LLM (Llama 3) and vector embeddings.

## What This Project Does

This RAG system performs the following operations:

1. **Document Ingestion**: Loads and extracts text from various document formats (PDF, TXT, etc.)
2. **Text Chunking**: Splits the extracted text into manageable chunks
3. **Embedding Generation**: Converts text chunks into numerical vectors using `sentence-transformers/all-MiniLM-L6-v2`
4. **Vector Storage**: Creates a FAISS index for efficient similarity search
5. **Query Processing**: Takes user questions and retrieves relevant context
6. **Answer Generation**: Uses Ollama's Llama 3 model to generate contextual answers

## System Architecture

```
Document → Text Extraction → Chunking → Embeddings → FAISS Index
                                                          ↓
User Query → Embedding → Similarity Search → Context Retrieval → LLM (Llama 3) → Answer
```

## Prerequisites

- Python 3.8 or higher
- Ollama installed with Llama 3 model
- 2GB+ RAM for embeddings

## Installation Steps

### 1. Create Virtual Environment

```bash
python3 -m venv venv
```

### 2. Activate Virtual Environment

**On Linux/Mac:**
```bash
source venv/bin/activate
```

**On Windows:**
```bash
venv\Scripts\activate
```

### 3. Install Required Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and Setup Ollama

**Install Ollama:**
```bash
# Linux
curl -fsSL https://ollama.com/install.sh | sh

# Mac
brew install ollama

# Windows - Download from https://ollama.com/download
```

**Pull Llama 3 model:**
```bash
ollama pull llama3
```

**Start Ollama service (if not auto-started):**
```bash
ollama serve
```

### 5. Project Structure

```
rag-bot/
│
├── app/
│   ├── ingestion/
│   │   ├── loader.py          # Document loading logic
│   │   ├── chunker.py         # Text chunking implementation
│   │   └── __init__.py
│   │
│   ├── embeddings/
│   │   ├── embedder.py        # Embedding generation
│   │   └── __init__.py
│   │
│   ├── vectorstore/
│   │   ├── store.py           # FAISS index management
│   │   └── __init__.py
│   │
│   ├── retrieval/
│   │   ├── retriever.py       # Document retrieval logic
│   │   └── __init__.py
│   │
│   ├── llm/
│   │   ├── generator.py       # LLM integration
│   │   └── __init__.py
│   │
│   ├── api/
│   │   ├── server.py          # API endpoints (optional)
│   │   └── __init__.py
│   │
│   └── config.py              # Configuration settings
│
├── data/
│   ├── raw/                   # Place your documents here
│   └── chunks/                # Processed chunks (optional)
│
├── models/
│   └── faiss_index.bin        # Generated FAISS index (auto-created)
│
├── .env                        # Environment variables
├── requirements.txt            # Python dependencies
├── main.py                     # Main execution script
└── README.md
```

## Configuration

### Supported Document Types

This system can process various document formats:
- **PDF** files (`.pdf`)
- **Text** files (`.txt`)
- **Markdown** files (`.md`)
- Other text-based formats (modify `app/ingestion/loader.py` as needed)

### Changing Document Path

Edit the document path in `app/config.py` or `main.py`:

```python
# Default path
DOCUMENT_PATH = "data/raw/resume.pdf"

# Change to your document
DOCUMENT_PATH = "data/raw/your_document.pdf"
# or
DOCUMENT_PATH = "data/raw/textbook.txt"
# or
DOCUMENT_PATH = "/absolute/path/to/your/file.pdf"
```

### Environment Variables

Create a `.env` file in the project root:

```env
OLLAMA_MODEL=llama3
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
FAISS_INDEX_PATH=models/faiss_index.bin
CHUNK_SIZE=500
CHUNK_OVERLAP=50
TOP_K_RESULTS=5
```

## How to Run

### Step 1: Place Your Document

Put your document in the `data/raw/` directory:
```bash
mkdir -p data/raw
cp your_document.pdf data/raw/
```

### Step 2: Run the Script

```bash
python3 main.py
```

## What Happens When You Run

### Phase 1: RAG Database Building

1. **[INGESTION]** - Loads document and extracts text from each page
2. **[CHUNKING]** - Splits text into semantic chunks
3. **[EMBEDDINGS]** - Generates 384-dimensional vectors for each chunk
4. **[VECTORSTORE]** - Creates FAISS index and saves to `models/faiss_index.bin`

### Phase 2: Query Processing

1. **[RETRIEVAL]** - Converts query to embedding and searches FAISS index
2. **[LLM]** - Sends top relevant chunks to Llama 3 for answer generation
3. **[OUTPUT]** - Displays the generated answer

## Example Output

```
[INGESTION] Loading PDF from: data/raw/technical_report.pdf
[INGESTION] Extracting text from page 1/15
[INGESTION] Total extracted characters: 45,892
[CHUNKING] Splitting text...
[CHUNKING] Input text length: 45,880 chars
[CHUNKING] Created 92 chunks
  - Chunk 1 preview: Executive Summary: This report analyzes the impact of machine learning...
  - Chunk 2 preview: Introduction: Over the past decade, artificial intelligence has transf...
  - Chunk 3 preview: Methodology: We employed a mixed-methods approach combining quantitati...
[EMBEDDINGS] Loading embedder: sentence-transformers/all-MiniLM-L6-v2
[EMBEDDINGS] Encoding 92 chunks...
[EMBEDDINGS] Embedding shape: (92, 384)
[EMBEDDINGS] Time taken: 1.24s
[VECTORSTORE] Creating FAISS index with dimension 384
[VECTORSTORE] Adding 92 vectors to FAISS index
[VECTORSTORE] Done
[VECTORSTORE] Saving FAISS index → models/faiss_index.bin
[VECTORSTORE] Saved successfully
RAG DB built successfully!

[EMBEDDINGS] Loading embedder: sentence-transformers/all-MiniLM-L6-v2
[VECTORSTORE] Creating FAISS index with dimension 384
[VECTORSTORE] Loading FAISS index from models/faiss_index.bin
[VECTORSTORE] Loaded 92 text chunks
[RETRIEVAL] Query: What are the key findings of this research?
[EMBEDDINGS] Encoding 1 chunks...
[EMBEDDINGS] Embedding shape: (1, 384)
[EMBEDDINGS] Time taken: 0.08s
[RETRIEVAL] Running FAISS search for top 5 matches...
  - Rank 1: index 12, score 1.542341232299805
  - Rank 2: index 45, score 1.658923149108887
  - Rank 3: index 78, score 1.723456621170044
  - Rank 4: index 23, score 1.801234531402588
  - Rank 5: index 56, score 1.889765453338623
[LLM] Using Ollama model: llama3
[LLM] Generating answer with Llama 3...
[LLM] Query: What are the key findings of this research?
[LLM] Context length: 2,456 characters
[LLM] Response received
[LLM] Answer preview: The research identified three primary findings: First, the implementation of automated systems increased efficiency...

The research identified three primary findings: First, the implementation of 
automated systems increased efficiency by 40% across all tested scenarios. 
Second, user satisfaction scores improved significantly when interfaces were 
designed with accessibility in mind. Third, the cost-benefit analysis showed 
a positive ROI within 18 months of deployment.
```

## Customization

### Change the Query

Edit the query in `main.py`:
```python
query = "What are the main conclusions?"
query = "Summarize the methodology section"
query = "What recommendations are provided?"
```

### Adjust Number of Retrieved Chunks

Modify the `k` parameter in `main.py` or `app/config.py`:
```python
results = retriever.retrieve(query, k=5)  # Change 5 to desired number
```

### Use Different LLM Model

Change the Ollama model in `app/config.py`:
```python
OLLAMA_MODEL = "mistral"     # or "codellama", "phi", "neural-chat", etc.
```

## Future Improvements

### 1. Web User Interface
- Build a frontend using **React** or **Streamlit**
- Real-time query input and response display
- Document upload functionality
- Chat history visualization
- Multi-document management

### 2. API Endpoints
- Create RESTful API using **FastAPI** or **Flask**
- Implement the following endpoints:
  - `POST /api/upload` - Upload documents
  - `POST /api/query` - Submit questions
  - `GET /api/documents` - List all indexed documents
  - `DELETE /api/documents/{id}` - Remove document from index
  - `GET /api/health` - System health check

**Example API Implementation:**
```python
# app/api/server.py
from fastapi import FastAPI, UploadFile

app = FastAPI()

@app.post("/api/query")
async def query_document(question: str):
    """Process user question and return answer"""
    # Your RAG logic here
    return {"answer": answer, "sources": sources}

@app.post("/api/upload")
async def upload_document(file: UploadFile):
    """Upload and index new document"""
    # Save and process document
    return {"status": "success", "doc_id": doc_id}
```

## Performance

- **Embedding Time**: ~0.3s per 10 chunks
- **Query Time**: ~0.08s per query
- **Index Size**: Scales with document size (KB-MB range)
- **Memory**: ~1-2GB during operation

## Deactivating Virtual Environment

When finished, deactivate the virtual environment:
```bash
deactivate
```

---

**Note:** This system runs entirely locally and does not send data to external servers. All processing happens on your machine.