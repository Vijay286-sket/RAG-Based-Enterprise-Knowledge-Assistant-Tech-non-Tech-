# Setup Guide - Enterprise Knowledge Assistant

## Quick Start

### 1. Prerequisites Installation

**Python 3.9+**
```bash
python --version
```

**Node.js 16+**
```bash
node --version
npm --version
```

### 2. Get API Keys

**Groq API Key**
1. Go to https://console.groq.com/keys
2. Sign up for free account (no credit card required)
3. Create a new API key
4. Copy the key (starts with `gsk_`)

**Pinecone API Key**
1. Go to https://app.pinecone.io/
2. Sign up for free account
3. Create a new project
4. Copy API key from dashboard
5. Note your environment (e.g., `us-east-1-aws`)

### 3. Backend Setup

```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Create .env file
copy .env.example .env  # Windows
# OR
cp .env.example .env    # Mac/Linux
```

**Edit backend/.env** with your keys:
```
GROQ_API_KEY=gsk-your-actual-key-here
PINECONE_API_KEY=your-pinecone-key-here
PINECONE_ENVIRONMENT=us-east-1-aws
PINECONE_INDEX_NAME=enterprise-knowledge
```

### 4. Ingest Documents

```bash
cd backend
python ingest_documents.py
```

Expected output:
```
Processing: hr_leave_policy.txt
Processing: code_of_conduct.txt
...
Total chunks created: 45
Generating embeddings...
Creating Pinecone index: enterprise-knowledge
Uploading 45 vectors to Pinecone...
✓ Ingestion complete!
```

### 5. Start Backend Server

```bash
cd backend
python main.py
```

Server runs at: http://localhost:8000

Test it:
```bash
curl http://localhost:8000/health
```

### 6. Start Frontend

Open a new terminal:

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

Frontend opens at: http://localhost:3000

## Testing the System

### Test RAG Mode (Grounded Answers)

1. Toggle ON "RAG Enabled"
2. Ask: "What is the remote work policy?"
3. Expected: Answer with sources from hr_leave_policy.txt

### Test LLM-Only Mode (Potential Hallucination)

1. Toggle OFF "RAG Enabled"
2. Ask: "What is the remote work policy?"
3. Expected: Answer without sources (may be inaccurate)

### Sample Questions

- "How many days of annual leave do employees get?"
- "What is the password policy?"
- "How do I deploy a machine learning model?"
- "What is the process for canary deployment?"
- "What should I do if I suspect a security incident?"

## Troubleshooting

### Backend won't start
- Check .env file has correct API keys
- Verify Python dependencies installed: `pip list`
- Check port 8000 is not in use
- Ensure sentence-transformers model downloaded (happens automatically on first run)

### Frontend won't connect
- Verify backend is running at http://localhost:8000
- Check browser console for CORS errors
- Ensure axios is installed: `npm list axios`

### No results from queries
- Verify documents were ingested: Check Pinecone dashboard
- Check Groq API key is valid (free tier has rate limits)
- Review backend logs for errors

### Pinecone errors
- Verify API key is correct
- Check environment name matches your Pinecone region
- Ensure index was created successfully

## Adding New Documents

1. Add .txt files to `enterprise_docs/` folder
2. Run ingestion again:
```bash
cd backend
python ingest_documents.py
```

## Production Deployment

### Backend (FastAPI)
- Use gunicorn or uvicorn with multiple workers
- Set up proper logging
- Use environment-specific .env files
- Deploy to AWS/GCP/Azure with proper security groups

### Frontend (React)
```bash
cd frontend
npm run build
```
- Serve build folder with nginx or CDN
- Update API endpoint in production build

### Security Checklist
- [ ] Never commit .env files
- [ ] Use secrets management (AWS Secrets Manager, etc.)
- [ ] Enable HTTPS
- [ ] Implement rate limiting
- [ ] Add authentication/authorization
- [ ] Monitor API usage and costs

## Architecture Diagram

```
┌─────────────┐
│   User UI   │
│  (React)    │
└──────┬──────┘
       │
       │ HTTP POST /ask
       ▼
┌─────────────────┐
│  FastAPI Server │
│   (Backend)     │
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
    ▼         ▼
┌────────┐ ┌──────────┐
│ OpenAI │ │ Pinecone │
│  API   │ │  Vector  │
│        │ │   DB     │
└────────┘ └──────────┘
```

## Cost Estimation

**Groq Costs (per 1000 queries)**
- LLM inference: FREE (generous free tier)
- Rate limit: 30 requests/minute on free tier
- Total: $0 for development/testing

**Embeddings**
- sentence-transformers: FREE (runs locally)
- No API costs

**Pinecone Costs**
- Free tier: 1 index, 100K vectors
- Paid: $70/month for 1M vectors

**Total Cost: ~$0 for free tier usage!**

## Next Steps

- Add user authentication
- Implement conversation history
- Add document upload UI
- Create admin dashboard
- Add analytics and usage tracking
- Implement caching for common queries
- Add support for PDF, DOCX files
- Create API documentation with Swagger
