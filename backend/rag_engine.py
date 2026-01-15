import os
from typing import List, Dict
from groq import Groq
from sentence_transformers import SentenceTransformer
from pinecone import Pinecone

class RAGEngine:
    def __init__(self):
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
        self.index = pc.Index(os.getenv("PINECONE_INDEX_NAME"))
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        self.llm_model = "llama-3.3-70b-versatile"
    
    def embed_text(self, text: str) -> List[float]:
        """Generate embedding for text using sentence-transformers"""
        embedding = self.embedding_model.encode(text, convert_to_tensor=False)
        return embedding.tolist()
    
    def retrieve_context(self, query: str, top_k: int = 3) -> List[Dict]:
        """Retrieve relevant chunks from Pinecone"""
        query_embedding = self.embed_text(query)
        
        results = self.index.query(
            vector=query_embedding,
            top_k=top_k,
            include_metadata=True
        )
        
        sources = []
        for match in results.matches:
            sources.append({
                "filename": match.metadata.get("filename", "unknown"),
                "text": match.metadata.get("text", ""),
                "score": match.score
            })
        
        return sources
    
    def generate_answer_rag(self, question: str, sources: List[Dict]) -> str:
        """Generate answer using RAG with strict hallucination control"""
        if not sources:
            return "I don't know based on company documents."
        
        context = "\n\n".join([
            f"[Source: {s['filename']}]\n{s['text']}" 
            for s in sources
        ])
        
        prompt = f"""You are an enterprise knowledge assistant. Answer the question using ONLY the provided context from company documents.

STRICT RULES:
- Only use information explicitly stated in the context below
- If the answer is not in the context, respond: "I don't know based on company documents."
- Never make assumptions or use external knowledge
- Be concise and accurate

Context:
{context}

Question: {question}

Answer:"""
        
        response = self.client.chat.completions.create(
            model=self.llm_model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
            max_tokens=500
        )
        
        return response.choices[0].message.content
    
    def generate_answer_llm_only(self, question: str) -> str:
        """Generate answer using LLM only (for comparison)"""
        prompt = f"""Answer the following question about company policies:

Question: {question}

Answer:"""
        
        response = self.client.chat.completions.create(
            model=self.llm_model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=500
        )
        
        return response.choices[0].message.content
    
    def ask(self, question: str, use_rag: bool = True) -> Dict:
        """Main query interface"""
        if use_rag:
            sources = self.retrieve_context(question)
            answer = self.generate_answer_rag(question, sources)
            return {
                "answer": answer,
                "sources": sources,
                "mode": "rag"
            }
        else:
            answer = self.generate_answer_llm_only(question)
            return {
                "answer": answer,
                "sources": [],
                "mode": "llm_only"
            }
