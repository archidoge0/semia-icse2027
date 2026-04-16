---
name: tos-vectors
description: Manage vector storage and similarity search using TOS Vectors service. Use when working with embeddings, semantic search, RAG systems, recommendation engines, or when the user mentions vector databases, similarity search, or TOS Vectors operations.
---

# TOS Vectors Skill

Comprehensive skill for managing vector storage, indexing, and similarity search using the TOS Vectors service - a cloud-based vector database optimized for AI applications.

## Quick Start

### Initialize Client

```python
import os
import tos

# Get credentials from environment
ak = os.getenv('TOS_ACCESS_KEY')
sk = os.getenv('TOS_SECRET_KEY')
account_id = os.getenv('TOS_ACCOUNT_ID')

# Configure endpoint and region
endpoint = 'https://tosvectors-cn-beijing.volces.com'
region = 'cn-beijing'

# Create client
client = tos.VectorClient(ak, sk, endpoint, region)
```

### Basic Workflow

```python
# 1. Create vector bucket (like a database)
client.create_vector_bucket('my-vectors')

# 2. Create vector index (like a table)
client.create_index(
    account_id=account_id,
    vector_bucket_name='my-vectors',
    index_name='embeddings-768d',
    data_type=tos.DataType.DataTypeFloat32,
    dimension=768,
    distance_metric=tos.DistanceMetricType.DistanceMetricCosine
)

# 3. Insert vectors
vectors = [
    tos.models2.Vector(
        key='doc-1',
        data=tos.models2.VectorData(float32=[0.1] * 768),
        metadata={'title': 'Document 1', 'category': 'tech'}
    )
]
client.put_vectors(
    vector_bucket_name='my-vectors',
    account_id=account_id,
    index_name='embeddings-768d',
    vectors=vectors
)

# 4. Search similar vectors
query_vector = tos.models2.VectorData(float32=[0.1] * 768)
results = client.query_vectors(
    vector_bucket_name='my-vectors',
    account_id=account_id,
    index_name='embeddings-768d',
    query_vector=query_vector,
    top_k=5,
    return_distance=True,
    return_metadata=True
)
```

## Core Operations

### Vector Bucket Management

**Create Bucket**
```python
client.create_vector_bucket(bucket_name)
```

**List Buckets**
```python
result = client.list_vector_buckets(max_results=100)
for bucket in result.vector_buckets:
    print(bucket.vector_bucket_name)
```

**Delete Bucket** (must be empty)
```python
client.delete_vector_bucket(bucket_name, account_id)
```

### Vector Index Management

**Create Index**
```python
client.create_index(
    account_id=account_id,
    vector_bucket_name=bucket_name,
    index_name='my-index',
    data_type=tos.DataType.DataTypeFloat32,
    dimension=128,
    distance_metric=tos.DistanceMetricType.DistanceMetricCosine
)
```

**List Indexes**
```python
result = client.list_indexes(bucket_name, account_id)
for index in result.indexes:
    print(f"{index.index_name}: {index.dimension}d")
```

### Vector Data Operations

**Insert Vectors** (batch up to 500)
```python
vectors = []
for i in range(100):
    vector = tos.models2.Vector(
        key=f'vec-{i}',
        data=tos.models2.VectorData(float32=[...]),
        metadata={'category': 'example'}
    )
    vectors.append(vector)

client.put_vectors(
    vector_bucket_name=bucket_name,
    account_id=account_id,
    index_name=index_name,
    vectors=vectors
)
```

**Query Similar Vectors** (KNN search)
```python
results = client.query_vectors(
    vector_bucket_name=bucket_name,
    account_id=account_id,
    index_name=index_name,
    query_vector=query_vector,
    top_k=10,
    filter={"$and": [{"category": "tech"}]},  # Optional metadata filter
    return_distance=True,
    return_metadata=True
)

for vec in results.vectors:
    print(f"Key: {vec.key}, Distance: {vec.distance}")
```

**Get Vectors by Keys**
```python
result = client.get_vectors(
    vector_bucket_name=bucket_name,
    account_id=account_id,
    index_name=index_name,
    keys=['vec-1', 'vec-2'],
    return_data=True,
    return_metadata=True
)
```

**Delete Vectors**
```python
client.delete_vectors(
    vector_bucket_name=bucket_name,
    account_id=account_id,
    index_name=index_name,
    keys=['vec-1', 'vec-2']
)
```

## Common Use Cases

### 1. Semantic Search
Build a semantic search system for documents:

```python
# Index documents
for doc in documents:
    embedding = get_embedding(doc.text)  # Your embedding model
    vector = tos.models2.Vector(
        key=doc.id,
        data=tos.models2.VectorData(float32=embedding),
        metadata={'title': doc.title, 'content': doc.text[:500]}
    )
    vectors.append(vector)

client.put_vectors(
    vector_bucket_name=bucket_name,
    account_id=account_id,
    index_name=index_name,
    vectors=vectors
)

# Search
query_embedding = get_embedding(user_query)
results = client.query_vectors(
    vector_bucket_name=bucket_name,
    account_id=account_id,
    index_name=index_name,
    query_vector=tos.models2.VectorData(float32=query_embedding),
    top_k=5,
    return_metadata=True
)
```

### 2. RAG (Retrieval Augmented Generation)
Retrieve relevant context for LLM prompts:

```python
# Retrieve relevant documents
question_embedding = get_embedding(user_question)
search_results = client.query_vectors(
    vector_bucket_name=bucket_name,
    account_id=account_id,
    index_name='knowledge-base',
    query_vector=tos.models2.VectorData(float32=question_embedding),
    top_k=3,
    return_metadata=True
)

# Build context
context = "\n\n".join([
    v.metadata.get('content', '') for v in search_results.vectors
])

# Generate answer with LLM
prompt = f"Context:\n{context}\n\nQuestion: {user_question}"
```

### 3. Recommendation System
Find similar items based on user preferences:

```python
# Query with metadata filtering
results = client.query_vectors(
    vector_bucket_name=bucket_name,
    account_id=account_id,
    index_name='products',
    query_vector=user_preference_vector,
    top_k=10,
    filter={"$and": [{"category": "electronics"}, {"price_range": "mid"}]},
    return_metadata=True
)
```

## Best Practices

### Naming Conventions
- **Bucket names**: 3-32 chars, lowercase letters, numbers, hyphens only
- **Index names**: 3-63 chars
- **Vector keys**: 1-1024 chars, use meaningful identifiers

### Batch Operations
- Insert up to 500 vectors per call
- Delete up to 100 vectors per call
- Use pagination for listing operations

### Error Handling
```python
try:
    result = client.create_vector_bucket(bucket_name)
except tos.exceptions.TosClientError as e:
    print(f'Client error: {e.message}')
except tos.exceptions.TosServerError as e:
    print(f'Server error: {e.code}, Request ID: {e.request_id}')
```

### Performance Tips
- Choose appropriate vector dimensions (balance accuracy vs performance)
- Use metadata filtering to reduce search space
- Use cosine similarity for normalized vectors
- Use Euclidean distance for absolute distances

## Important Limits

- **Vector buckets**: Max 100 per account
- **Vector dimensions**: 1-4096
- **Batch insert**: 1-500 vectors per call
- **Batch get/delete**: 1-100 vectors per call
- **Query TopK**: 1-30 results

## Additional Resources

For detailed API reference, see [REFERENCE.md](REFERENCE.md)
For complete workflows, see [WORKFLOWS.md](WORKFLOWS.md)
For example scripts, see the `scripts/` directory

## [Additional Markdown]

### README.md

# TOS Vectors Agent Skill

A comprehensive Claude Agent Skill for managing vector storage and similarity search using TOS Vectors service.

## Overview

This skill enables Claude to work with TOS Vectors - a cloud-based vector database optimized for AI applications including semantic search, RAG systems, and recommendation engines.

## Skill Structure

```
tos-vectors-skill/
├── SKILL.md              # Main skill file with quick start and core operations
├── REFERENCE.md          # Complete API reference
├── WORKFLOWS.md          # Common workflow patterns
├── scripts/              # Utility scripts
│   ├── init_vectors.py   # Initialize bucket and index
│   ├── insert_vectors.py # Insert sample vectors
│   └── search_vectors.py # Search vectors
└── examples/             # Additional examples
```

## Quick Start

### 1. Set Environment Variables

```bash
export TOS_ACCESS_KEY="your-access-key"
export TOS_SECRET_KEY="your-secret-key"
export TOS_ACCOUNT_ID="your-account-id"
```

### 2. Initialize Environment

```bash
python scripts/init_vectors.py
```

### 3. Insert Sample Data

```bash
python scripts/insert_vectors.py
```

### 4. Search Vectors

```bash
python scripts/search_vectors.py "machine learning"
```

## Core Capabilities

- **Vector Bucket Management**: Create, list, delete vector buckets
- **Vector Index Management**: Create indexes with custom dimensions and metrics
- **Vector Operations**: Insert, query, get, delete, and list vectors
- **Similarity Search**: KNN search with metadata filtering
- **Batch Operations**: Efficient batch insert/delete (up to 500/100 vectors)
- **Policy Management**: IAM policy configuration

## Common Use Cases

1. **Semantic Search**: Build document search systems
2. **RAG Systems**: Retrieval augmented generation for LLMs
3. **Recommendations**: Product/content recommendation engines
4. **Image Search**: Visual similarity search

## Documentation

- **SKILL.md**: Quick reference and common operations
- **REFERENCE.md**: Complete API documentation
- **WORKFLOWS.md**: Step-by-step workflow examples

## Requirements

- Python 3.7+
- `tos` Python SDK
- TOS Vectors account credentials

## Installation

```bash
pip install tos
```

* important: TOS vectors in Beta, please install tos=2.8.8b1

## Configuration

### Endpoints

- **Internal**: `https://tosvectors-cn-beijing.ivolces.com`
- **External**: `https://tosvectors-cn-beijing.volces.com`

### Regions

- `cn-beijing` (Beijing)
- `cn-shanghai` (Shanghai)
- `cn-guangzhou` (Guangzhou)

## Limits

- Max vector buckets: 100 per account
- Vector dimensions: 1-4096
- Batch insert: 1-500 vectors
- Batch get/delete: 1-100 vectors
- Query TopK: 1-30 results

## Support

For issues or questions, refer to the TOS Vectors documentation or contact support.

### REFERENCE.md

# TOS Vectors API Reference

Complete API reference for TOS Vectors Python SDK operations.

## Table of Contents

- [Client Initialization](#client-initialization)
- [Vector Bucket Operations](#vector-bucket-operations)
- [Vector Index Operations](#vector-index-operations)
- [Vector Data Operations](#vector-data-operations)
- [Policy Management](#policy-management)
- [Error Handling](#error-handling)

---

## Client Initialization

### VectorClient

```python
tos.VectorClient(ak, sk, endpoint, region)
```

**Parameters:**
- `ak` (str): Access Key ID
- `sk` (str): Secret Access Key
- `endpoint` (str): Service endpoint URL
- `region` (str): Region identifier (e.g., 'cn-beijing')

**Example:**
```python
import tos
client = tos.VectorClient(
    ak='your-access-key',
    sk='your-secret-key',
    endpoint='https://tosvectors-cn-beijing.volces.com',
    region='cn-beijing'
)
```

---

## Vector Bucket Operations

### create_vector_bucket

Create a new vector bucket.

```python
client.create_vector_bucket(vector_bucket_name)
```

**Parameters:**
- `vector_bucket_name` (str): Bucket name (3-32 chars, lowercase, numbers, hyphens)

**Returns:**
- `request_id` (str): Request identifier
- `status_code` (int): HTTP status code

**Constraints:**
- Max 100 buckets per account
- Name must be unique within region and account
- Cannot start or end with hyphen

**Example:**
```python
result = client.create_vector_bucket('my-vector-bucket')
print(f"Created bucket, Request ID: {result.request_id}")
```

---

### delete_vector_bucket

Delete an empty vector bucket.

```python
client.delete_vector_bucket(vector_bucket_name, account_id)
```

**Parameters:**
- `vector_bucket_name` (str): Bucket name to delete
- `account_id` (str): Account ID for authorization

**Returns:**
- `request_id` (str): Request identifier
- `status_code` (int): HTTP status code

**Prerequisites:**
- Bucket must be empty (all indexes deleted)

**Example:**
```python
result = client.delete_vector_bucket('my-vector-bucket', account_id)
```

---

### get_vector_bucket

Get detailed information about a vector bucket.

```python
client.get_vector_bucket(vector_bucket_name, account_id)
```

**Parameters:**
- `vector_bucket_name` (str): Bucket name
- `account_id` (str): Account ID

**Returns:**
- `vector_bucket` (object):
  - `vector_bucket_name` (str): Bucket name
  - `vector_bucket_trn` (str): TRN identifier
  - `creation_time` (int): Unix timestamp
  - `project_name` (str): Project name
- `request_id` (str): Request identifier
- `status_code` (int): HTTP status code

**Example:**
```python
result = client.get_vector_bucket('my-vector-bucket', account_id)
print(f"Bucket: {result.vector_bucket.vector_bucket_name}")
print(f"Created: {result.vector_bucket.creation_time}")
```

---

### list_vector_buckets

List vector buckets with pagination.

```python
client.list_vector_buckets(max_results=100, next_token=None, prefix=None)
```

**Parameters:**
- `max_results` (int, optional): Max items per page (1-500, default: 100)
- `next_token` (str, optional): Pagination token
- `prefix` (str, optional): Filter by name prefix (1-63 chars)

**Returns:**
- `vector_buckets` (list): List of bucket summaries
- `next_token` (str): Token for next page (if more results exist)
- `request_id` (str): Request identifier
- `status_code` (int): HTTP status code

**Example:**
```python
# First page
page1 = client.list_vector_buckets(max_results=10)
for bucket in page1.vector_buckets:
    print(bucket.vector_bucket_name)

# Next page
if page1.next_token:
    page2 = client.list_vector_buckets(
        max_results=10,
        next_token=page1.next_token
    )
```

---

## Vector Index Operations

### create_index

Create a vector index within a bucket.

```python
client.create_index(
    account_id,
    vector_bucket_name,
    index_name,
    data_type,
    dimension,
    distance_metric,
    metadata_configuration=None
)
```

**Parameters:**
- `account_id` (str): Account ID
- `vector_bucket_name` (str): Bucket name
- `index_name` (str): Index name (3-63 chars)
- `data_type` (DataType): `tos.DataType.DataTypeFloat32`
- `dimension` (int): Vector dimension (1-4096)
- `distance_metric` (DistanceMetricType):
  - `tos.DistanceMetricType.DistanceMetricEuclidean`
  - `tos.DistanceMetricType.DistanceMetricCosine`
- `metadata_configuration` (dict, optional): Metadata config

**Returns:**
- `request_id` (str): Request identifier
- `status_code` (int): HTTP status code

**Example:**
```python
result = client.create_index(
    account_id=account_id,
    vector_bucket_name='my-bucket',
    index_name='embeddings-768d',
    data_type=tos.DataType.DataTypeFloat32,
    dimension=768,
    distance_metric=tos.DistanceMetricType.DistanceMetricCosine
)
```

---

### delete_index

Delete a vector index.

```python
client.delete_index(vector_bucket_name, account_id, index_name)
```

**Parameters:**
- `vector_bucket_name` (str): Bucket name
- `account_id` (str): Account ID
- `index_name` (str): Index name to delete

**Returns:**
- `request_id` (str): Request identifier
- `status_code` (int): HTTP status code

---

### get_index

Get detailed information about a vector index.

```python
client.get_index(vector_bucket_name, account_id, index_name)
```

**Parameters:**
- `vector_bucket_name` (str): Bucket name
- `account_id` (str): Account ID
- `index_name` (str): Index name

**Returns:**
- `index` (object): Index details with dimension, metric, etc.
- `request_id` (str): Request identifier
- `status_code` (int): HTTP status code

---

### list_indexes

List indexes in a bucket with pagination.

```python
client.list_indexes(
    vector_bucket_name,
    account_id,
    max_results=100,
    next_token=None,
    prefix=None
)
```

**Parameters:**
- `vector_bucket_name` (str): Bucket name
- `account_id` (str): Account ID
- `max_results` (int, optional): Max items per page (1-500, default: 100)
- `next_token` (str, optional): Pagination token
- `prefix` (str, optional): Filter by name prefix

**Returns:**
- `indexes` (list): List of index summaries
- `next_token` (str): Token for next page

---

## Vector Data Operations

### put_vectors

Batch insert vectors into an index.

```python
client.put_vectors(
    vector_bucket_name=vector_bucket_name,
    account_id=account_id,
    index_name=index_name,
    vectors=vectors
)
```

**Parameters:**
- `vector_bucket_name` (str): Bucket name
- `account_id` (str): Account ID
- `index_name` (str): Index name
- `vectors` (list): List of Vector objects (1-500 items)

**Vector Object:**
```python
tos.models2.Vector(
    key='unique-id',
    data=tos.models2.VectorData(float32=[...]),
    metadata={'key': 'value'}  # Optional
)
```

**Returns:**
- `request_id` (str): Request identifier
- `status_code` (int): HTTP status code

**Example:**
```python
vectors = [
    tos.models2.Vector(
        key='doc-1',
        data=tos.models2.VectorData(float32=[0.1] * 768),
        metadata={'title': 'Document 1'}
    )
]
result = client.put_vectors(
    vector_bucket_name='my-bucket',
    account_id=account_id,
    index_name='my-index',
    vectors=vectors
)
```

---

### query_vectors

Search for similar vectors using KNN.

```python
client.query_vectors(
    vector_bucket_name,
    account_id,
    index_name,
    query_vector,
    top_k,
    return_distance=False,
    return_metadata=False,
    filter=None
)
```

**Parameters:**
- `vector_bucket_name` (str): Bucket name
- `account_id` (str): Account ID
- `index_name` (str): Index name
- `query_vector` (VectorData): Query vector
- `top_k` (int): Number of results (1-30)
- `return_distance` (bool): Include distance scores
- `return_metadata` (bool): Include metadata
- `filter` (dict): Metadata filter (e.g., `{"$and": [{"category": "tech"}]}`)

**Returns:**
- `vectors` (list): List of matching vectors with key, distance, metadata
- `request_id` (str): Request identifier

**Example:**
```python
query_vector = tos.models2.VectorData(float32=[0.1] * 768)
results = client.query_vectors(
    vector_bucket_name='my-bucket',
    account_id=account_id,
    index_name='my-index',
    query_vector=query_vector,
    top_k=5,
    return_distance=True,
    return_metadata=True
)

for vec in results.vectors:
    print(f"Key: {vec.key}, Distance: {vec.distance}")
```

---

### get_vectors

Retrieve vectors by their keys.

```python
client.get_vectors(
    vector_bucket_name,
    account_id,
    index_name,
    keys,
    return_data=False,
    return_metadata=False
)
```

**Parameters:**
- `vector_bucket_name` (str): Bucket name
- `account_id` (str): Account ID
- `index_name` (str): Index name
- `keys` (list): List of vector keys (1-100 items)
- `return_data` (bool): Include vector data
- `return_metadata` (bool): Include metadata

**Returns:**
- `vectors` (list): List of vectors
- `request_id` (str): Request identifier

**Example:**
```python
result = client.get_vectors(
    vector_bucket_name='my-bucket',
    account_id=account_id,
    index_name='my-index',
    keys=['doc-1', 'doc-2'],
    return_data=True,
    return_metadata=True
)
```

---

### delete_vectors

Delete vectors by their keys.

```python
client.delete_vectors(vector_bucket_name, account_id, index_name, keys)
```

**Parameters:**
- `vector_bucket_name` (str): Bucket name
- `account_id` (str): Account ID
- `index_name` (str): Index name
- `keys` (list): List of vector keys to delete (1-100 items)

**Returns:**
- `request_id` (str): Request identifier
- `status_code` (int): HTTP status code

**Example:**
```python
result = client.delete_vectors(
    vector_bucket_name='my-bucket',
    account_id=account_id,
    index_name='my-index',
    keys=['doc-1', 'doc-2']
)
```

---

### list_vectors

List vectors in an index with pagination.

```python
client.list_vectors(
    vector_bucket_name,
    index_name,
    account_id,
    max_results=500,
    next_token=None,
    return_data=False,
    return_metadata=False
)
```

**Parameters:**
- `vector_bucket_name` (str): Bucket name
- `index_name` (str): Index name
- `account_id` (str): Account ID
- `max_results` (int): Max items (1-1000, default: 500)
- `next_token` (str): Pagination token
- `return_data` (bool): Include vector data
- `return_metadata` (bool): Include metadata

**Returns:**
- `vectors` (list): List of vectors
- `next_token` (str): Token for next page

**Example:**
```python
result = client.list_vectors(
    vector_bucket_name='my-bucket',
    index_name='my-index',
    account_id=account_id,
    max_results=100,
    return_metadata=True
)
```

---


## Policy Management

### put_vector_bucket_policy

Set IAM policy for a vector bucket.

```python
client.put_vector_bucket_policy(vector_bucket_name, account_id, policy)
```

### get_vector_bucket_policy

Get IAM policy for a vector bucket.

```python
client.get_vector_bucket_policy(vector_bucket_name, account_id)
```

### delete_vector_bucket_policy

Delete IAM policy for a vector bucket.

```python
client.delete_vector_bucket_policy(vector_bucket_name, account_id)
```

---

## Error Handling

### Exception Types

**TosClientError**: Client-side errors
```python
except tos.exceptions.TosClientError as e:
    print(f'Client error: {e.message}, Cause: {e.cause}')
```

**TosServerError**: Server-side errors
```python
except tos.exceptions.TosServerError as e:
    print(f'Error code: {e.code}')
    print(f'Request ID: {e.request_id}')
```

### Common Error Codes

| Error Code | HTTP Status | Description |
|------------|-------------|-------------|
| AccessDeniedException | 403 | Access denied |
| ConflictException | 409 | Resource already exists |
| InternalServerException | 500 | Internal server error |
| ServiceQuotaExceededException | 402 | Quota exceeded |
| ServiceUnavailableException | 503 | Service unavailable |
| TooManyRequestsException | 429 | Rate limited |
| ValidationException | 400 | Invalid parameters |

### WORKFLOWS.md

# TOS Vectors Workflows

Complete workflows for common TOS Vectors use cases.

## Table of Contents

- [Setup and Initialization](#setup-and-initialization)
- [Semantic Search System](#semantic-search-system)
- [RAG (Retrieval Augmented Generation)](#rag-retrieval-augmented-generation)
- [Recommendation System](#recommendation-system)
- [Vector Data Maintenance](#vector-data-maintenance)

---

## Setup and Initialization

### Complete Setup Workflow

```python
import os
import tos

# 1. Initialize client
ak = os.getenv('TOS_ACCESS_KEY')
sk = os.getenv('TOS_SECRET_KEY')
account_id = os.getenv('TOS_ACCOUNT_ID')
endpoint = 'https://tosvectors-cn-beijing.volces.com'
region = 'cn-beijing'

client = tos.VectorClient(ak, sk, endpoint, region)

# 2. Create vector bucket
bucket_name = 'my-ai-vectors'
try:
    client.create_vector_bucket(bucket_name)
    print(f"Created bucket: {bucket_name}")
except tos.exceptions.TosServerError as e:
    if e.code == 'ConflictException':
        print(f"Bucket {bucket_name} already exists")
    else:
        raise

# 3. Create vector index
index_name = 'embeddings-768d'
try:
    client.create_index(
        account_id=account_id,
        vector_bucket_name=bucket_name,
        index_name=index_name,
        data_type=tos.DataType.DataTypeFloat32,
        dimension=768,
        distance_metric=tos.DistanceMetricType.DistanceMetricCosine
    )
    print(f"Created index: {index_name}")
except tos.exceptions.TosServerError as e:
    if e.code == 'ConflictException':
        print(f"Index {index_name} already exists")
    else:
        raise

print("Setup complete!")
```

---

## Semantic Search System

### Build a Document Search System

```python
# Step 1: Prepare and index documents
def index_documents(client, bucket_name, account_id, index_name, documents):
    """
    Index a collection of documents for semantic search.

    Args:
        documents: List of dicts with 'id', 'title', 'content' keys
    """
    vectors = []

    for doc in documents:
        # Generate embedding (use your embedding model)
        embedding = generate_embedding(doc['content'])

        # Create vector with metadata
        vector = tos.models2.Vector(
            key=doc['id'],
            data=tos.models2.VectorData(float32=embedding),
            metadata={
                'title': doc['title'],
                'content_preview': doc['content'][:500],
                'category': doc.get('category', 'general')
            }
        )
        vectors.append(vector)

        # Batch insert every 500 vectors
        if len(vectors) >= 500:
            client.put_vectors(
                vector_bucket_name=bucket_name,
                account_id=account_id,
                index_name=index_name,
                vectors=vectors
            )
            print(f"Indexed {len(vectors)} documents")
            vectors = []

    # Insert remaining vectors
    if vectors:
        client.put_vectors(
            vector_bucket_name=bucket_name,
            account_id=account_id,
            index_name=index_name,
            vectors=vectors
        )
        print(f"Indexed {len(vectors)} documents")

# Step 2: Search documents
def search_documents(client, bucket_name, account_id, index_name, query, top_k=5):
    """
    Search for documents similar to the query.
    """
    # Generate query embedding
    query_embedding = generate_embedding(query)
    query_vector = tos.models2.VectorData(float32=query_embedding)

    # Search
    results = client.query_vectors(
        vector_bucket_name=bucket_name,
        account_id=account_id,
        index_name=index_name,
        query_vector=query_vector,
        top_k=top_k,
        return_distance=True,
        return_metadata=True
    )

    # Format results
    search_results = []
    for vec in results.vectors:
        search_results.append({
            'id': vec.key,
            'title': vec.metadata.get('title'),
            'preview': vec.metadata.get('content_preview'),
            'similarity_score': 1 - vec.distance,  # Convert distance to similarity
            'category': vec.metadata.get('category')
        })

    return search_results

# Usage example
documents = [
    {'id': 'doc-1', 'title': 'AI Introduction', 'content': '...', 'category': 'tech'},
    {'id': 'doc-2', 'title': 'ML Basics', 'content': '...', 'category': 'tech'},
]

index_documents(client, bucket_name, account_id, index_name, documents)
results = search_documents(client, bucket_name, account_id, index_name, "machine learning")

for result in results:
    print(f"{result['title']}: {result['similarity_score']:.3f}")
```

---


## RAG (Retrieval Augmented Generation)

### Build a RAG System

```python
def rag_query(client, bucket_name, account_id, index_name, question, llm_client):
    """
    Answer questions using RAG pattern.
    
    Args:
        question: User's question
        llm_client: Your LLM client (e.g., OpenAI, Claude)
    """
    # Step 1: Convert question to embedding
    question_embedding = generate_embedding(question)
    query_vector = tos.models2.VectorData(float32=question_embedding)
    
    # Step 2: Retrieve relevant documents
    search_results = client.query_vectors(
        vector_bucket_name=bucket_name,
        account_id=account_id,
        index_name=index_name,
        query_vector=query_vector,
        top_k=3,
        return_metadata=True
    )
    
    # Step 3: Build context from retrieved documents
    context_parts = []
    for i, vec in enumerate(search_results.vectors):
        context_parts.append(
            f"Document {i+1}:\n{vec.metadata.get('content', '')}"
        )
    context = "\n\n".join(context_parts)
    
    # Step 4: Generate answer with LLM
    prompt = f"""Based on the following context, answer the question.

Context:
{context}

Question: {question}

Answer:"""
    
    answer = llm_client.generate(prompt)
    
    return {
        'answer': answer,
        'sources': [vec.key for vec in search_results.vectors],
        'context': context
    }

# Usage
result = rag_query(
    client, bucket_name, account_id, index_name,
    "What is vector database?",
    llm_client
)
print(f"Answer: {result['answer']}")
print(f"Sources: {result['sources']}")
```

---


## Recommendation System

### Build a Product Recommendation System

```python
def recommend_products(client, bucket_name, account_id, index_name, 
                      user_preference_vector, filters=None, top_k=10):
    """
    Recommend products based on user preferences.
    
    Args:
        user_preference_vector: User's preference embedding
        filters: Optional metadata filters (e.g., category, price range)
        top_k: Number of recommendations
    """
    # Build filter if provided
    filter_query = None
    if filters:
        filter_query = {"$and": [filters]} if isinstance(filters, dict) else filters
    
    # Query similar products
    results = client.query_vectors(
        vector_bucket_name=bucket_name,
        account_id=account_id,
        index_name=index_name,
        query_vector=tos.models2.VectorData(float32=user_preference_vector),
        top_k=top_k,
        filter=filter_query,
        return_distance=True,
        return_metadata=True
    )
    
    # Format recommendations
    recommendations = []
    for vec in results.vectors:
        recommendations.append({
            'product_id': vec.key,
            'name': vec.metadata.get('name'),
            'category': vec.metadata.get('category'),
            'price': vec.metadata.get('price'),
            'relevance_score': 1 - vec.distance
        })
    
    return recommendations

# Usage with filters
recommendations = recommend_products(
    client, bucket_name, account_id, 'products-index',
    user_preference_vector,
    filters={"category": "electronics", "price_range": "mid"},
    top_k=10
)
```

---


## Vector Data Maintenance

### Update Vectors Workflow

```python
def update_vectors(client, bucket_name, account_id, index_name, updates):
    """
    Update existing vectors with new embeddings.
    
    Args:
        updates: List of dicts with 'key', 'embedding', 'metadata'
    """
    # Step 1: Delete old vectors
    keys_to_delete = [update['key'] for update in updates]
    client.delete_vectors(
        vector_bucket_name=bucket_name,
        account_id=account_id,
        index_name=index_name,
        keys=keys_to_delete
    )
    print(f"Deleted {len(keys_to_delete)} vectors")

    # Step 2: Insert new vectors
    new_vectors = []
    for update in updates:
        vector = tos.models2.Vector(
            key=update['key'],
            data=tos.models2.VectorData(float32=update['embedding']),
            metadata=update.get('metadata', {})
        )
        new_vectors.append(vector)

    client.put_vectors(
        vector_bucket_name=bucket_name,
        account_id=account_id,
        index_name=index_name,
        vectors=new_vectors
    )
    print(f"Updated {len(new_vectors)} vectors")

# Usage
updates = [
    {
        'key': 'doc-1',
        'embedding': new_embedding_1,
        'metadata': {'version': 'v2', 'updated_at': '2026-01-29'}
    }
]
update_vectors(client, bucket_name, account_id, index_name, updates)
```

### Batch Processing with Pagination

```python
def process_all_vectors(client, bucket_name, account_id, index_name, 
                       process_fn, batch_size=100):
    """
    Process all vectors in an index with pagination.
    
    Args:
        process_fn: Function to process each batch of vectors
    """
    next_token = None
    total_processed = 0
    
    while True:
        # List vectors
        result = client.list_vectors(
            vector_bucket_name=bucket_name,
            index_name=index_name,
            account_id=account_id,
            max_results=batch_size,
            next_token=next_token,
            return_metadata=True
        )
        
        # Process batch
        process_fn(result.vectors)
        total_processed += len(result.vectors)
        print(f"Processed {total_processed} vectors")
        
        # Check if more pages exist
        if not result.next_token:
            break
        next_token = result.next_token
    
    return total_processed

# Usage
def analyze_batch(vectors):
    for vec in vectors:
        print(f"Vector {vec.key}: {vec.metadata}")

total = process_all_vectors(
    client, bucket_name, account_id, index_name,
    analyze_batch
)
print(f"Total vectors processed: {total}")
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jneless",
  "slug": "volcengine-tos-vectors-skills",
  "displayName": "volcengine-tos-vectors-skills",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770191737720,
    "commit": "https://github.com/clawdbot/skills/commit/a49fa74d3065d4e59a8fcdf05de319ee462311c9"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1769695113268,
      "commit": "https://github.com/clawdbot/skills/commit/e3c98254e141428de64b998371355191a8dd7940"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769680712735,
      "commit": "https://github.com/clawdbot/skills/commit/9928ac0dfe0a602c99e3beec81887197b8ee2c4a"
    }
  ]
}
```

### scripts/init_vectors.py

```python
#!/usr/bin/env python3
"""
Initialize TOS Vectors environment.

This script creates a vector bucket and index for getting started.
"""

import os
import sys
import tos


def main():
    # Get credentials from environment
    ak = os.getenv('TOS_ACCESS_KEY')
    sk = os.getenv('TOS_SECRET_KEY')
    account_id = os.getenv('TOS_ACCOUNT_ID')

    if not all([ak, sk, account_id]):
        print("Error: Missing required environment variables:")
        print("  TOS_ACCESS_KEY, TOS_SECRET_KEY, TOS_ACCOUNT_ID")
        sys.exit(1)

    # Configuration
    endpoint = 'https://tosvectors-cn-beijing.volces.com'
    region = 'cn-beijing'
    bucket_name = 'my-vectors'
    index_name = 'embeddings-768d'

    # Initialize client
    print("Initializing TOS Vectors client...")
    client = tos.VectorClient(ak, sk, endpoint, region)

    # Create bucket
    print(f"Creating vector bucket: {bucket_name}")
    try:
        client.create_vector_bucket(bucket_name)
        print(f"✓ Created bucket: {bucket_name}")
    except tos.exceptions.TosServerError as e:
        if e.code == 'ConflictException':
            print(f"✓ Bucket already exists: {bucket_name}")
        else:
            print(f"✗ Error creating bucket: {e.message}")
            sys.exit(1)

    # Create index
    print(f"Creating vector index: {index_name}")
    try:
        client.create_index(
            account_id=account_id,
            vector_bucket_name=bucket_name,
            index_name=index_name,
            data_type=tos.DataType.DataTypeFloat32,
            dimension=768,
            distance_metric=tos.DistanceMetricType.DistanceMetricCosine
        )
        print(f"✓ Created index: {index_name}")
    except tos.exceptions.TosServerError as e:
        if e.code == 'ConflictException':
            print(f"✓ Index already exists: {index_name}")
        else:
            print(f"✗ Error creating index: {e.message}")
            sys.exit(1)

    print("\n✓ Setup complete!")
    print(f"  Bucket: {bucket_name}")
    print(f"  Index: {index_name}")
    print(f"  Dimension: 768")
    print(f"  Metric: cosine")


if __name__ == '__main__':
    main()
```

### scripts/insert_vectors.py

```python
#!/usr/bin/env python3
"""
Insert sample vectors into TOS Vectors index.

Example usage:
    python insert_vectors.py
"""

import os
import sys
import tos


def generate_dummy_embedding(text, dimension=768):
    """Generate a dummy embedding for demonstration."""
    import hashlib
    hash_val = int(hashlib.md5(text.encode()).hexdigest(), 16)
    return [(hash_val % 1000) / 1000.0] * dimension


def main():
    # Get credentials
    ak = os.getenv('TOS_ACCESS_KEY')
    sk = os.getenv('TOS_SECRET_KEY')
    account_id = os.getenv('TOS_ACCOUNT_ID')

    if not all([ak, sk, account_id]):
        print("Error: Missing environment variables")
        sys.exit(1)

    # Configuration
    endpoint = 'https://tosvectors-cn-beijing.volces.com'
    region = 'cn-beijing'
    bucket_name = 'my-vectors'
    index_name = 'embeddings-768d'

    # Initialize client
    client = tos.VectorClient(ak, sk, endpoint, region)

    # Sample documents
    documents = [
        {'id': 'doc-1', 'title': 'Introduction to AI', 'content': 'Artificial intelligence basics'},
        {'id': 'doc-2', 'title': 'Machine Learning Guide', 'content': 'ML algorithms and techniques'},
        {'id': 'doc-3', 'title': 'Deep Learning', 'content': 'Neural networks and deep learning'},
    ]

    # Create vectors
    vectors = []
    for doc in documents:
        embedding = generate_dummy_embedding(doc['content'])
        vector = tos.models2.Vector(
            key=doc['id'],
            data=tos.models2.VectorData(float32=embedding),
            metadata={'title': doc['title'], 'content': doc['content']}
        )
        vectors.append(vector)

    # Insert vectors
    print(f"Inserting {len(vectors)} vectors...")
    try:
        client.put_vectors(
            vector_bucket_name=bucket_name,
            account_id=account_id,
            index_name=index_name,
            vectors=vectors
        )
        print(f"✓ Successfully inserted {len(vectors)} vectors")
        for doc in documents:
            print(f"  - {doc['id']}: {doc['title']}")
    except tos.exceptions.TosServerError as e:
        print(f"✗ Error: {e.message}")
        sys.exit(1)


if __name__ == '__main__':
    main()
```

### scripts/search_vectors.py

```python
#!/usr/bin/env python3
"""
Search vectors using TOS Vectors.

Example usage:
    python search_vectors.py "machine learning"
"""

import os
import sys
import tos


def generate_dummy_embedding(text, dimension=768):
    """Generate a dummy embedding for demonstration."""
    import hashlib
    hash_val = int(hashlib.md5(text.encode()).hexdigest(), 16)
    return [(hash_val % 1000) / 1000.0] * dimension


def main():
    if len(sys.argv) < 2:
        print("Usage: python search_vectors.py <query>")
        sys.exit(1)

    query = sys.argv[1]

    # Get credentials
    ak = os.getenv('TOS_ACCESS_KEY')
    sk = os.getenv('TOS_SECRET_KEY')
    account_id = os.getenv('TOS_ACCOUNT_ID')

    if not all([ak, sk, account_id]):
        print("Error: Missing environment variables")
        sys.exit(1)

    # Configuration
    endpoint = 'https://tosvectors-cn-beijing.volces.com'
    region = 'cn-beijing'
    bucket_name = 'my-vectors'
    index_name = 'embeddings-768d'

    # Initialize client
    client = tos.VectorClient(ak, sk, endpoint, region)

    # Generate query embedding
    print(f"Searching for: {query}")
    query_embedding = generate_dummy_embedding(query)
    query_vector = tos.models2.VectorData(float32=query_embedding)

    # Search
    try:
        results = client.query_vectors(
            vector_bucket_name=bucket_name,
            account_id=account_id,
            index_name=index_name,
            query_vector=query_vector,
            top_k=5,
            return_distance=True,
            return_metadata=True
        )

        print(f"\nFound {len(results.vectors)} results:\n")
        for i, vec in enumerate(results.vectors):
            print(f"{i+1}. Key: {vec.key}")
            print(f"   Distance: {vec.distance:.4f}")
            print(f"   Similarity: {1 - vec.distance:.4f}")
            if vec.metadata:
                print(f"   Metadata: {vec.metadata}")
            print()

    except tos.exceptions.TosServerError as e:
        print(f"Error: {e.message}")
        sys.exit(1)


if __name__ == '__main__':
    main()
```

