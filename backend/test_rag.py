"""
Test script for RAG system
Run after ingestion to verify everything works
"""
from dotenv import load_dotenv
from rag_engine import RAGEngine

load_dotenv()

def test_rag():
    print("=== Testing RAG System ===\n")
    
    engine = RAGEngine()
    
    test_questions = [
        "How many days of annual leave do employees get?",
        "What is the remote work policy?",
        "What should I do if I suspect a security incident?"
    ]
    
    for question in test_questions:
        print(f"Q: {question}")
        result = engine.ask(question, use_rag=True)
        print(f"A: {result['answer']}")
        print(f"Sources: {len(result['sources'])} documents")
        print("-" * 80)
        print()

if __name__ == "__main__":
    test_rag()
