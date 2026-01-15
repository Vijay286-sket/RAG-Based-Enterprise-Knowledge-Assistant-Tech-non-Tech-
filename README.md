# Enterprise Knowledge Assistant using RAG

A production-ready Retrieval-Augmented Generation (RAG) system that provides grounded answers from internal company documents with source attribution and hallucination prevention.

## Architecture

```
User Query → Embedding → Pinecone Search → Context Retrieval → LLM → Grounded Answer + Sources
```

### How RAG Works

1. **Document Ingestion**: Text files are chunked with overlap (200 chars) for context preservation
2. **Embedding**: Each chunk is converted to vectors using sentence-transformers (all-MiniLM-L6-v2)
3. **Storage**: Vectors stored in Pinecone with metadata (filename, text)
4. **Query Processing**: User questions are embedded and matched against stored vectors
5. **Context Retrieval**: Top-k most relevant chunks are retrieved
6. **Answer Generation**: Groq's Llama 3.1 70B generates answers using only retrieved context
7. **Source Attribution**: Every answer includes source files and relevant chunks

### Hallucination Prevention

- **Strict Prompting**: LLM instructed to only use provided context
- **Explicit Constraints**: Must respond "I don't know based on company documents" when information is missing
- **Evaluation Mode**: Toggle between "LLM Only" and "RAG Enabled" to demonstrate hallucination vs grounded answers
- **Source Verification**: All answers include exact source chunks for verification

## Setup

### Prerequisites

- Python 3.9+
- Node.js 16+ (for React frontend)
- Pinecone account
- Groq API key (free tier available)

### Installation

1. **Backend Setup**:
```bash
cd backend
pip install -r requirements.txt
```

2. **Environment Variables**:
Create `backend/.env`:
```
GROQ_API_KEY=your_groq_key
PINECONE_API_KEY=your_pinecone_key
PINECONE_ENVIRONMENT=your_environment
PINECONE_INDEX_NAME=enterprise-knowledge
```

3. **Initialize Vector Database**:
```bash
cd backend
python ingest_documents.py
```

4. **Start Backend**:
```bash
cd backend
python main.py
```

5. **Frontend Setup**:
```bash
cd frontend
npm install
npm start
```

## Usage

1. Place company documents in `enterprise_docs/` folder
2. Run document ingestion to populate Pinecone
3. Access UI at `http://localhost:3000`
4. Toggle between "LLM Only" and "RAG Enabled" modes
5. Ask questions and receive grounded answers with sources

## API Endpoint

**POST** `/ask`

Request:
```json
{
  "question": "What is the remote work policy?",
  "use_rag": true
}
```

Response:
```json
{
  "answer": "According to company policy, employees can work remotely up to 3 days per week...",
  "sources": [
    {
      "filename": "hr_remote_work_policy.txt",
      "text": "Remote work is permitted for up to 3 days per week..."
    }
  ],
  "mode": "rag"
}
```

## Project Structure

```
├── backend/
│   ├── main.py              # FastAPI server
│   ├── rag_engine.py        # RAG logic
│   ├── ingest_documents.py  # Document processing
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── App.js          # Main React component
│   │   └── index.js
│   └── package.json
├── enterprise_docs/         # Company documents
└── README.md
```

## Engineering Highlights

- **Chunking Strategy**: Overlapping chunks preserve context across boundaries
- **Caching**: Embeddings computed once and stored in Pinecone
- **Modular Design**: Separate concerns (ingestion, retrieval, generation)
- **Error Handling**: Graceful fallbacks and clear error messages
- **Production-Ready**: Environment variables, logging, CORS handling
