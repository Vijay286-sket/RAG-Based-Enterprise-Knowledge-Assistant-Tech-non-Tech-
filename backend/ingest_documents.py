import os
from pathlib import Path
from typing import List, Dict
from sentence_transformers import SentenceTransformer
from pinecone import Pinecone, ServerlessSpec
from dotenv import load_dotenv

load_dotenv()

class DocumentIngester:
    def __init__(self):
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        self.pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
        self.index_name = os.getenv("PINECONE_INDEX_NAME")
        self.chunk_size = 1000
        self.chunk_overlap = 200
        
    def chunk_text(self, text: str, filename: str) -> List[Dict]:
        """Split text into overlapping chunks"""
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + self.chunk_size
            chunk_text = text[start:end]
            
            chunks.append({
                "text": chunk_text,
                "filename": filename,
                "start": start
            })
            
            start += (self.chunk_size - self.chunk_overlap)
        
        return chunks
    
    def load_documents(self, docs_path: str = "../enterprise_docs") -> List[Dict]:
        """Load all text files from directory"""
        docs_dir = Path(docs_path)
        all_chunks = []
        
        if not docs_dir.exists():
            print(f"Creating {docs_path} directory...")
            docs_dir.mkdir(parents=True, exist_ok=True)
            print(f"Please add your company documents to {docs_path}/")
            return []
        
        for file_path in docs_dir.glob("*.txt"):
            print(f"Processing: {file_path.name}")
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            chunks = self.chunk_text(content, file_path.name)
            all_chunks.extend(chunks)
        
        print(f"Total chunks created: {len(all_chunks)}")
        return all_chunks
    
    def create_embeddings(self, chunks: List[Dict]) -> List[Dict]:
        """Generate embeddings for chunks using sentence-transformers"""
        print("Generating embeddings...")
        
        texts = [chunk["text"] for chunk in chunks]
        embeddings = self.embedding_model.encode(texts, show_progress_bar=True, convert_to_tensor=False)
        
        for i, chunk in enumerate(chunks):
            chunk["embedding"] = embeddings[i].tolist()
        
        print(f"Processed {len(chunks)} chunks")
        return chunks
    
    def initialize_pinecone(self):
        """Create Pinecone index if it doesn't exist"""
        existing_indexes = [index.name for index in self.pc.list_indexes()]
        
        if self.index_name not in existing_indexes:
            print(f"Creating Pinecone index: {self.index_name}")
            self.pc.create_index(
                name=self.index_name,
                dimension=384,  # all-MiniLM-L6-v2 produces 384-dimensional embeddings
                metric="cosine",
                spec=ServerlessSpec(
                    cloud="aws",
                    region=os.getenv("PINECONE_ENVIRONMENT", "us-east-1")
                )
            )
        else:
            print(f"Index {self.index_name} already exists")
    
    def upload_to_pinecone(self, chunks: List[Dict]):
        """Upload embeddings to Pinecone"""
        index = self.pc.Index(self.index_name)
        
        vectors = []
        for i, chunk in enumerate(chunks):
            vectors.append({
                "id": f"chunk_{i}",
                "values": chunk["embedding"],
                "metadata": {
                    "filename": chunk["filename"],
                    "text": chunk["text"]
                }
            })
        
        print(f"Uploading {len(vectors)} vectors to Pinecone...")
        batch_size = 100
        for i in range(0, len(vectors), batch_size):
            batch = vectors[i:i + batch_size]
            index.upsert(vectors=batch)
            print(f"Uploaded batch {i//batch_size + 1}")
        
        print("Upload complete!")
    
    def ingest(self):
        """Main ingestion pipeline"""
        print("=== Document Ingestion Pipeline ===")
        
        chunks = self.load_documents()
        if not chunks:
            return
        
        chunks = self.create_embeddings(chunks)
        self.initialize_pinecone()
        self.upload_to_pinecone(chunks)
        
        print("\n✓ Ingestion complete!")

if __name__ == "__main__":
    ingester = DocumentIngester()
    ingester.ingest()
