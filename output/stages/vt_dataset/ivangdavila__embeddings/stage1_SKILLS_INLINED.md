---
name: Embeddings
slug: embeddings
description: Generate, store, and search vector embeddings with provider selection, chunking strategies, and similarity search optimization.
---

## When to Use

User wants to convert text/images to vectors, build semantic search, or integrate embeddings into applications.

## Quick Reference

| Topic | File |
|-------|------|
| Provider comparison & selection | `providers.md` |
| Chunking strategies & code | `chunking.md` |
| Vector database patterns | `storage.md` |
| Search & retrieval tuning | `search.md` |

## Core Capabilities

1. **Generate embeddings** — Call provider APIs (OpenAI, Cohere, Voyage, local models)
2. **Chunk content** — Split documents with overlap, semantic boundaries, token limits
3. **Store vectors** — Insert into Pinecone, Weaviate, Qdrant, pgvector, Chroma
4. **Similarity search** — Query with top-k, filters, hybrid search
5. **Batch processing** — Handle large datasets with rate limiting and retries
6. **Model comparison** — Evaluate embedding quality for specific use cases

## Decision Checklist

Before recommending approach, ask:
- [ ] What content type? (text, code, images, multimodal)
- [ ] Volume and update frequency?
- [ ] Latency requirements? (real-time vs batch)
- [ ] Budget constraints? (API costs vs self-hosted)
- [ ] Existing infrastructure? (cloud provider, database)

## Critical Rules

- **Same model everywhere** — Query embeddings MUST use identical model as document embeddings
- **Normalize before storage** — Most similarity metrics assume unit vectors
- **Chunk with overlap** — 10-20% overlap prevents context loss at boundaries
- **Batch API calls** — Never embed one item at a time in production
- **Cache embeddings** — Regenerating is expensive; store with source hash
- **Monitor dimensions** — Higher isn't always better; 768-1536 is usually optimal

## Provider Quick Selection

| Need | Provider | Why |
|------|----------|-----|
| Best quality, any cost | OpenAI `text-embedding-3-large` | Top benchmarks |
| Cost-sensitive | OpenAI `text-embedding-3-small` | 5x cheaper, 80% quality |
| Multilingual | Cohere `embed-multilingual-v3` | 100+ languages |
| Code/technical | Voyage `voyage-code-2` | Optimized for code |
| Privacy/offline | Local (e5, bge, nomic) | No data leaves machine |
| Images | OpenAI CLIP, Cohere multimodal | Cross-modal search |

## Common Patterns

```python
# Batch embedding with retry
def embed_batch(texts, model="text-embedding-3-small"):
    results = []
    for chunk in batched(texts, 100):  # API limit
        response = client.embeddings.create(input=chunk, model=model)
        results.extend([e.embedding for e in response.data])
    return results

# Similarity search with filter
results = index.query(
    vector=query_embedding,
    top_k=10,
    filter={"category": "technical"},
    include_metadata=True
)
```

## [Additional Markdown]

### chunking.md

# Chunking Strategies

## Why Chunking Matters

Embedding models have token limits (512-8192). Long documents must be split. Poor chunking = poor retrieval.

## Strategy Selection

| Content Type | Strategy | Chunk Size | Overlap |
|--------------|----------|------------|---------|
| Documentation | Semantic sections | 500-1000 | 10% |
| Code | Function/class boundaries | 200-500 | 0% |
| Chat/logs | Turn boundaries | 100-300 | 0% |
| Legal/contracts | Paragraph | 300-600 | 15% |
| Books/articles | Recursive character | 800-1200 | 20% |

## Fixed-Size Chunking

Simple but often breaks mid-sentence:

```python
def chunk_fixed(text, chunk_size=500, overlap=50):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - overlap
    return chunks
```

## Recursive Character Splitting (Recommended)

Respects document structure:

```python
from langchain.text_splitter import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    separators=["\n\n", "\n", ". ", " ", ""]
)
chunks = splitter.split_text(document)
```

## Semantic Chunking

Groups by meaning, not character count:

```python
from langchain_experimental.text_splitter import SemanticChunker
from langchain_openai import OpenAIEmbeddings

splitter = SemanticChunker(
    OpenAIEmbeddings(),
    breakpoint_threshold_type="percentile",
    breakpoint_threshold_amount=95
)
chunks = splitter.split_text(document)
```

## Code-Aware Chunking

Respects code boundaries:

```python
from langchain.text_splitter import Language, RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=500,
    chunk_overlap=0  # functions are self-contained
)
chunks = splitter.split_text(code)
```

## Chunk Metadata

Always store context:

```python
def create_chunks_with_metadata(text, source, chunk_size=1000):
    chunks = split_text(text, chunk_size)
    return [
        {
            "content": chunk,
            "source": source,
            "chunk_index": i,
            "total_chunks": len(chunks),
            "char_start": sum(len(c) for c in chunks[:i]),
            "hash": hashlib.md5(chunk.encode()).hexdigest()[:8]
        }
        for i, chunk in enumerate(chunks)
    ]
```

## Token Counting

Don't guess—count:

```python
import tiktoken

def count_tokens(text, model="text-embedding-3-small"):
    encoding = tiktoken.encoding_for_model(model)
    return len(encoding.encode(text))

def chunk_by_tokens(text, max_tokens=500, overlap_tokens=50):
    encoding = tiktoken.encoding_for_model("text-embedding-3-small")
    tokens = encoding.encode(text)
    chunks = []
    start = 0
    while start < len(tokens):
        end = min(start + max_tokens, len(tokens))
        chunk_tokens = tokens[start:end]
        chunks.append(encoding.decode(chunk_tokens))
        start = end - overlap_tokens
    return chunks
```

## Anti-Patterns

❌ **Fixed 1000 chars with no overlap** — Breaks context at boundaries
❌ **Chunking by sentence only** — Single sentences lack context
❌ **No metadata** — Can't reconstruct original or cite source
❌ **Embedding whole documents** — Dilutes signal with irrelevant content
❌ **Different chunk sizes for index vs query** — Creates retrieval mismatch

## Optimal Chunk Sizes by Use Case

| Use Case | Chunk Size | Why |
|----------|------------|-----|
| Q&A retrieval | 200-500 tokens | Specific answers |
| Document summarization | 1000-2000 tokens | Broader context |
| Code search | 100-300 tokens | Function granularity |
| Chat history | 50-150 tokens | Turn granularity |

### providers.md

# Embedding Providers

## OpenAI

| Model | Dimensions | Cost/1M tokens | Best for |
|-------|------------|----------------|----------|
| text-embedding-3-large | 3072 (or 256-3072) | $0.13 | Maximum quality |
| text-embedding-3-small | 1536 (or 256-1536) | $0.02 | Cost-effective |
| text-embedding-ada-002 | 1536 | $0.10 | Legacy, avoid |

**Features:**
- Dimension reduction via `dimensions` parameter
- 8191 token input limit
- Batch up to 2048 inputs

```python
from openai import OpenAI
client = OpenAI()

response = client.embeddings.create(
    input=["text to embed"],
    model="text-embedding-3-small",
    dimensions=512  # optional reduction
)
embedding = response.data[0].embedding
```

## Cohere

| Model | Dimensions | Cost/1M tokens | Best for |
|-------|------------|----------------|----------|
| embed-english-v3.0 | 1024 | $0.10 | English text |
| embed-multilingual-v3.0 | 1024 | $0.10 | 100+ languages |
| embed-english-light-v3.0 | 384 | $0.10 | Faster, smaller |

**Features:**
- `input_type` parameter: `search_document`, `search_query`, `classification`, `clustering`
- 512 token limit per input
- Batch up to 96 inputs

```python
import cohere
co = cohere.Client()

response = co.embed(
    texts=["text to embed"],
    model="embed-english-v3.0",
    input_type="search_document"
)
embedding = response.embeddings[0]
```

## Voyage AI

| Model | Dimensions | Cost/1M tokens | Best for |
|-------|------------|----------------|----------|
| voyage-large-2 | 1536 | $0.12 | General purpose |
| voyage-code-2 | 1536 | $0.12 | Code & technical |
| voyage-lite-02-instruct | 1024 | $0.02 | Cost-effective |

**Features:**
- Optimized for retrieval
- 16K token context for voyage-large-2
- Excellent for code search

```python
import voyageai
vo = voyageai.Client()

result = vo.embed(["text to embed"], model="voyage-large-2")
embedding = result.embeddings[0]
```

## Local Models (HuggingFace)

| Model | Dimensions | Memory | Best for |
|-------|------------|--------|----------|
| BAAI/bge-large-en-v1.5 | 1024 | ~1.3GB | Quality + speed |
| BAAI/bge-small-en-v1.5 | 384 | ~130MB | Resource-constrained |
| intfloat/e5-large-v2 | 1024 | ~1.3GB | Multilingual |
| nomic-ai/nomic-embed-text-v1.5 | 768 | ~550MB | Long context (8K) |

**Features:**
- No API costs
- Data stays local
- Requires GPU for speed

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("BAAI/bge-large-en-v1.5")
embeddings = model.encode(["text to embed"], normalize_embeddings=True)
```

## Selection Decision Tree

1. **Need best quality, cost not an issue?** → OpenAI text-embedding-3-large
2. **Need multilingual?** → Cohere embed-multilingual-v3.0
3. **Embedding code/technical docs?** → Voyage voyage-code-2
4. **Need to keep data local?** → BGE or E5 models
5. **Cost-sensitive with good quality?** → OpenAI text-embedding-3-small
6. **Need image embeddings?** → OpenAI CLIP or Cohere multimodal

## Benchmarks (MTEB)

| Model | Average Score | Retrieval | Clustering |
|-------|---------------|-----------|------------|
| text-embedding-3-large | 64.6 | 59.2 | 49.0 |
| voyage-large-2 | 63.9 | 58.4 | 48.1 |
| embed-english-v3.0 | 64.5 | 58.0 | 49.2 |
| bge-large-en-v1.5 | 63.6 | 54.3 | 46.1 |

### search.md

# Search & Retrieval

## Similarity Metrics

| Metric | Formula | When to Use |
|--------|---------|-------------|
| Cosine | 1 - cos(θ) | Normalized vectors, most common |
| Dot Product | a · b | Unnormalized, magnitude matters |
| Euclidean (L2) | \|\|a - b\|\| | Dense clusters, outlier-sensitive |

**Rule:** If vectors are normalized, cosine = dot product. Most providers normalize.

## Query Optimization

### Pre-filter vs Post-filter

```python
# PRE-FILTER (faster): Filter metadata before vector search
results = index.query(
    vector=query_embedding,
    top_k=10,
    filter={"category": "technical"}  # Applied BEFORE similarity
)

# POST-FILTER (slower): Filter after retrieving more
results = index.query(
    vector=query_embedding,
    top_k=100  # Get more to ensure enough after filter
)
results = [r for r in results if r.metadata["category"] == "technical"][:10]
```

### Hybrid Search

Combine vector similarity with keyword matching:

```python
# Weaviate hybrid search
results = client.query.get(
    "Document",
    ["content"]
).with_hybrid(
    query="machine learning",
    alpha=0.5  # 0=keyword, 1=vector
).with_limit(10).do()

# Manual hybrid (any DB)
def hybrid_search(query, top_k=10, alpha=0.5):
    vector_results = vector_search(query, top_k * 2)
    keyword_results = keyword_search(query, top_k * 2)
    
    combined = {}
    for i, r in enumerate(vector_results):
        combined[r.id] = combined.get(r.id, 0) + alpha * (1 / (i + 1))
    for i, r in enumerate(keyword_results):
        combined[r.id] = combined.get(r.id, 0) + (1 - alpha) * (1 / (i + 1))
    
    return sorted(combined.items(), key=lambda x: -x[1])[:top_k]
```

### Reranking

Two-stage: fast retrieval then precise reranking:

```python
import cohere

co = cohere.Client()

# Stage 1: Fast vector search
candidates = index.query(vector=query_embedding, top_k=100)

# Stage 2: Rerank with cross-encoder
reranked = co.rerank(
    query="user question",
    documents=[c.content for c in candidates],
    model="rerank-english-v3.0",
    top_n=10
)
```

## Query Expansion

Improve recall by expanding the query:

```python
def expand_query(query):
    # Generate variations
    prompt = f"Generate 3 alternative phrasings of: {query}"
    variations = llm.generate(prompt)
    
    # Embed all variations
    all_queries = [query] + variations
    embeddings = embed_batch(all_queries)
    
    # Average or search with all
    avg_embedding = np.mean(embeddings, axis=0)
    return avg_embedding

# Or: Multi-query retrieval
def multi_query_search(query, top_k=10):
    variations = generate_variations(query)
    all_results = []
    for q in [query] + variations:
        results = index.query(embed(q), top_k=top_k)
        all_results.extend(results)
    return deduplicate_and_rank(all_results)[:top_k]
```

## Threshold Tuning

Don't return everything—filter by similarity:

```python
SIMILARITY_THRESHOLD = 0.75

def search_with_threshold(query, top_k=10):
    results = index.query(embed(query), top_k=top_k)
    return [r for r in results if r.score >= SIMILARITY_THRESHOLD]
```

**Calibration:**
1. Run queries with known good matches
2. Record similarity scores
3. Set threshold at 90th percentile of good matches

## MMR (Maximal Marginal Relevance)

Avoid redundant results:

```python
def mmr_search(query_embedding, top_k=10, lambda_param=0.5):
    candidates = index.query(query_embedding, top_k=top_k * 3)
    selected = []
    
    while len(selected) < top_k and candidates:
        # Score: relevance - redundancy
        scores = []
        for c in candidates:
            relevance = cosine_similarity(query_embedding, c.embedding)
            redundancy = max(
                cosine_similarity(c.embedding, s.embedding) 
                for s in selected
            ) if selected else 0
            score = lambda_param * relevance - (1 - lambda_param) * redundancy
            scores.append((c, score))
        
        best = max(scores, key=lambda x: x[1])[0]
        selected.append(best)
        candidates.remove(best)
    
    return selected
```

## Debugging Poor Results

| Symptom | Likely Cause | Fix |
|---------|--------------|-----|
| Wrong documents | Query too vague | Query expansion, be specific |
| Misses relevant docs | Chunk too large | Smaller chunks, more overlap |
| Same doc repeatedly | No diversity | MMR, dedupe by source |
| Low scores everywhere | Model mismatch | Same model for query/docs |
| Slow queries | No index | Add HNSW/IVF index |

### storage.md

# Vector Storage

## Database Selection

| Database | Type | Best For | Limits |
|----------|------|----------|--------|
| Pinecone | Managed SaaS | Production, zero ops | Vendor lock-in |
| Weaviate | Self-hosted/Cloud | Hybrid search, GraphQL | More complex |
| Qdrant | Self-hosted/Cloud | Performance, Rust | Newer ecosystem |
| pgvector | PostgreSQL extension | Existing Postgres users | Scale limits |
| Chroma | Embedded | Prototyping, local dev | Not for production |
| Milvus | Self-hosted | Massive scale | Heavy infra |

## Pinecone

```python
from pinecone import Pinecone, ServerlessSpec

pc = Pinecone(api_key="...")
index = pc.Index("my-index")

# Upsert
index.upsert(vectors=[
    {"id": "doc1", "values": embedding, "metadata": {"source": "file.pdf"}}
])

# Query
results = index.query(
    vector=query_embedding,
    top_k=5,
    include_metadata=True,
    filter={"source": {"$eq": "file.pdf"}}
)
```

## pgvector (PostgreSQL)

```sql
-- Enable extension
CREATE EXTENSION vector;

-- Create table
CREATE TABLE documents (
    id SERIAL PRIMARY KEY,
    content TEXT,
    embedding vector(1536),
    metadata JSONB
);

-- Create index (HNSW recommended)
CREATE INDEX ON documents 
USING hnsw (embedding vector_cosine_ops)
WITH (m = 16, ef_construction = 64);

-- Query
SELECT id, content, 1 - (embedding <=> $1) AS similarity
FROM documents
ORDER BY embedding <=> $1
LIMIT 5;
```

```python
import psycopg2
from pgvector.psycopg2 import register_vector

conn = psycopg2.connect(...)
register_vector(conn)

cur = conn.cursor()
cur.execute("""
    SELECT content, 1 - (embedding <=> %s) as similarity
    FROM documents
    ORDER BY embedding <=> %s
    LIMIT 5
""", (embedding, embedding))
```

## Qdrant

```python
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

client = QdrantClient("localhost", port=6333)

# Create collection
client.create_collection(
    collection_name="documents",
    vectors_config=VectorParams(size=1536, distance=Distance.COSINE)
)

# Upsert
client.upsert(
    collection_name="documents",
    points=[
        PointStruct(id=1, vector=embedding, payload={"source": "doc.pdf"})
    ]
)

# Query with filter
results = client.search(
    collection_name="documents",
    query_vector=query_embedding,
    limit=5,
    query_filter={"must": [{"key": "source", "match": {"value": "doc.pdf"}}]}
)
```

## Chroma (Local/Prototyping)

```python
import chromadb

client = chromadb.Client()  # In-memory
# Or: chromadb.PersistentClient(path="./chroma_db")

collection = client.create_collection("documents")

# Add documents (auto-embeds with default model)
collection.add(
    documents=["text1", "text2"],
    metadatas=[{"source": "a"}, {"source": "b"}],
    ids=["id1", "id2"]
)

# Query
results = collection.query(
    query_texts=["search query"],
    n_results=5,
    where={"source": "a"}
)
```

## Index Types

| Type | Build Time | Query Time | Memory | When to Use |
|------|------------|------------|--------|-------------|
| Flat | O(1) | O(n) | Low | <10K vectors |
| IVF | O(n) | O(√n) | Medium | 10K-1M vectors |
| HNSW | O(n log n) | O(log n) | High | >100K, need speed |
| PQ | O(n) | O(n/k) | Very low | Memory-constrained |

## Schema Design Tips

1. **Store source hash** — Detect when re-embedding needed
2. **Include chunk position** — Reconstruct document order
3. **Namespace by tenant** — Multi-tenant isolation
4. **Timestamp everything** — Enable incremental updates
5. **Separate metadata** — Filter before vector search when possible

```python
document_schema = {
    "id": "uuid",
    "embedding": "vector(1536)",
    "content": "text",
    "content_hash": "md5",
    "source_file": "string",
    "chunk_index": "int",
    "total_chunks": "int",
    "created_at": "timestamp",
    "tenant_id": "string"
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "embeddings",
  "displayName": "Embeddings",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770989202432,
    "commit": "https://github.com/openclaw/skills/commit/e72c4fdb14fffd232e6ddb247e9fbd710c101a1b"
  },
  "history": []
}
```

