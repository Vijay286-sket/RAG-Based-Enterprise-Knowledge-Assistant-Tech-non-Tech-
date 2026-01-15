# Interview Guide - RAG System Discussion Points

## Technical Deep Dive Questions You Should Be Ready For

### RAG Architecture

**Q: Explain how your RAG system works end-to-end**

A: The system follows this flow:
1. Documents are chunked with 200-char overlap to preserve context
2. Each chunk is embedded using sentence-transformers (all-MiniLM-L6-v2, 384 dimensions)
3. Embeddings stored in Pinecone with metadata (filename, text)
4. User query is embedded using the same local model
5. Cosine similarity search retrieves top-3 most relevant chunks
6. Retrieved context is passed to Groq's Llama 3.1 70B with strict prompt
7. LLM generates answer using only provided context
8. Sources are returned with the answer for verification

**Q: Why did you choose Pinecone over other vector databases?**

A: Pinecone offers:
- Managed service (no infrastructure overhead)
- Fast similarity search with HNSW algorithm
- Built-in metadata filtering
- Easy scaling
- Good free tier for prototyping

Alternatives considered: Weaviate, Qdrant, ChromaDB

**Q: How do you prevent hallucinations?**

A: Multiple strategies:
1. Strict system prompt: "Only use provided context"
2. Explicit instruction to say "I don't know" when uncertain
3. Temperature set to 0 for deterministic outputs
4. Source attribution forces grounding in documents
5. Evaluation mode lets users compare RAG vs LLM-only

### Chunking Strategy

**Q: Why use overlapping chunks?**

A: Overlap prevents information loss at chunk boundaries. Example:
- Without overlap: "...remote work policy. Employees must..." could be split
- With overlap: Both chunks contain complete context about remote work

**Q: How did you choose chunk size of 1000 characters?**

A: Balanced trade-off:
- Too small: Loses context, more chunks to search
- Too large: Less precise retrieval, dilutes relevance
- 1000 chars ≈ 250 tokens, fits well in context window
- Overlap of 200 chars preserves boundary context
- Works well with sentence-transformers' 512 token limit

### Embedding and Retrieval

**Q: Why sentence-transformers instead of OpenAI embeddings?**

A: Cost and performance benefits:
- all-MiniLM-L6-v2: 384 dimensions, runs locally, $0 cost
- Fast inference (~50ms per query)
- No API rate limits or costs
- Good quality for semantic search
- Can upgrade to larger models if needed (e.g., all-mpnet-base-v2)

**Q: How do you handle semantic search quality?**

A: 
- Use cosine similarity for semantic matching
- Return top-k=3 chunks for context diversity
- Include relevance scores in response
- Monitor and tune k based on answer quality

### Production Considerations

**Q: How would you scale this system?**

A:
1. Caching: Redis for common queries
2. Async processing: Queue for batch queries
3. Load balancing: Multiple FastAPI instances
4. CDN: Cache frontend assets
5. Pinecone: Upgrade to pods for higher throughput
6. Monitoring: Track latency, error rates, costs

**Q: What about cost optimization?**

A:
- Use local embeddings (sentence-transformers) - $0 cost
- Groq provides free tier with fast inference
- Cache embeddings (compute once, store in Pinecone)
- Implement query deduplication
- Set rate limits per user
- Monitor Groq rate limits (30 req/min on free tier)
- Can upgrade to paid Groq tier for higher throughput

**Q: How do you handle document updates?**

A:
1. Incremental updates: Only re-embed changed documents
2. Versioning: Track document versions in metadata
3. Soft deletes: Mark old chunks as inactive
4. Batch processing: Update during off-peak hours
5. Validation: Test retrieval quality after updates

### Error Handling

**Q: What happens if Pinecone is down?**

A:
- Implement circuit breaker pattern
- Fallback to cached responses for common queries
- Return graceful error message to user
- Alert on-call engineer
- Log all failures for analysis

**Q: How do you handle malformed queries?**

A:
- Input validation and sanitization
- Length limits on queries
- Rate limiting per user/IP
- Timeout on long-running queries
- Clear error messages to users

### Evaluation

**Q: How do you measure RAG system quality?**

A: Multiple metrics:
1. Retrieval metrics:
   - Precision@k: Relevant docs in top-k
   - Recall@k: Coverage of relevant docs
   - MRR: Mean reciprocal rank

2. Generation metrics:
   - Answer relevance (human eval)
   - Faithfulness to sources
   - Completeness of answer

3. System metrics:
   - Latency (p50, p95, p99)
   - Error rate
   - User satisfaction scores

**Q: How would you A/B test improvements?**

A:
- Split traffic between versions
- Track metrics per version
- Statistical significance testing
- Monitor for regressions
- Gradual rollout of winner

## Behavioral Questions

**Q: What was the most challenging part of this project?**

A: Balancing retrieval precision with context coverage. Initially used k=5 chunks, but answers became unfocused. Reduced to k=3 and added overlap, which improved answer quality while reducing token costs.

**Q: How would you improve this system?**

A:
1. Add conversation history for multi-turn dialogue
2. Implement hybrid search (semantic + keyword)
3. Add document upload UI for non-technical users
4. Fine-tune embedding model on company documents
5. Add query expansion for better retrieval
6. Implement user feedback loop for continuous improvement

**Q: How does this demonstrate production-ready code?**

A:
- Modular architecture (separate ingestion, retrieval, generation)
- Environment variable management
- Error handling and logging
- CORS and security considerations
- Documentation and setup guides
- Testing capabilities
- Deployment checklist

## Demo Script

1. Show toggle between RAG and LLM-only modes
2. Ask question about company policy
3. Show RAG returns grounded answer with sources
4. Show LLM-only may hallucinate
5. Demonstrate source attribution
6. Show relevance scores
7. Ask question not in documents
8. Show "I don't know" response

## Key Talking Points

- **Hallucination prevention** is the core value proposition
- **Source attribution** builds trust with users
- **Evaluation mode** demonstrates the problem RAG solves
- **Production-ready** architecture with proper separation of concerns
- **Scalable** design with clear upgrade paths
- **Cost-conscious** implementation with monitoring
