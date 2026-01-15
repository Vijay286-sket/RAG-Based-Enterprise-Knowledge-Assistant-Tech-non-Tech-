from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from rag_engine import RAGEngine
import uvicorn

load_dotenv()

app = FastAPI(title="Enterprise Knowledge Assistant")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

rag_engine = RAGEngine()

class QuestionRequest(BaseModel):
    question: str
    use_rag: bool = True

class AnswerResponse(BaseModel):
    answer: str
    sources: list
    mode: str

@app.get("/")
def root():
    return {"message": "Enterprise Knowledge Assistant API"}

@app.post("/ask", response_model=AnswerResponse)
def ask_question(request: QuestionRequest):
    """
    Ask a question and get a grounded answer with sources
    """
    try:
        result = rag_engine.ask(
            question=request.question,
            use_rag=request.use_rag
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
