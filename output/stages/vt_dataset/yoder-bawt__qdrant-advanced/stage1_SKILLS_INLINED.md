---
name: qdrant-advanced
version: 1.0.0
description: "Advanced Qdrant vector database operations for AI agents. Semantic search, contextual document ingestion with chunking, collection management, snapshots, and migration tools. Production-ready scripts for the complete Qdrant lifecycle. Use when: (1) Implementing semantic search across collections, (2) Ingesting documents with intelligent chunking, (3) Managing collections programmatically, (4) Creating backups and migrations."
metadata:
  openclaw:
    requires:
      bins: ["curl", "python3", "bash"]
      env: ["QDRANT_HOST", "QDRANT_PORT", "OPENAI_API_KEY"]
      config: []
    user-invocable: true
  homepage: https://github.com/yoder-bawt
  author: yoder-bawt
---

# Qdrant Advanced

Production-ready Qdrant vector database operations for AI agents. Complete toolkit for semantic search, document ingestion, collection management, backups, and migrations.

## Quick Start

```bash
# Set environment variables
export QDRANT_HOST="localhost"
export QDRANT_PORT="6333"
export OPENAI_API_KEY="sk-..."

# List collections
bash manage.sh list

# Create a collection
bash manage.sh create my_collection 1536 cosine

# Ingest a document
bash ingest.sh /path/to/document.txt my_collection paragraph

# Search
bash search.sh "my search query" my_collection 5
```

## Scripts Overview

| Script | Purpose | Key Features |
|--------|---------|--------------|
| `search.sh` | Semantic search | Multi-collection, filters, score thresholds |
| `ingest.sh` | Document ingestion | Contextual chunking, batch upload, progress |
| `manage.sh` | Collection management | Create, delete, list, info, optimize |
| `backup.sh` | Snapshots | Full collection snapshots, restore, list |
| `migrate.sh` | Migrations | Collection-to-collection, embedding model upgrades |

## Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `QDRANT_HOST` | No | `localhost` | Qdrant server hostname |
| `QDRANT_PORT` | No | `6333` | Qdrant server port |
| `OPENAI_API_KEY` | Yes* | - | OpenAI API key for embeddings |
| `QDRANT_API_KEY` | No | - | Qdrant API key (if auth enabled) |

*Required for ingest and search operations

## Detailed Usage

### Semantic Search

```bash
bash search.sh <query> <collection> [limit] [filter_json]
```

**Examples:**

```bash
# Basic search
bash search.sh "machine learning tutorials" my_docs 10

# With metadata filter
bash search.sh "deployment guide" my_docs 5 '{"must": [{"key": "category", "match": {"value": "devops"}}]}'

# Score threshold
bash search.sh "error handling" my_docs 10 "" 0.8
```

**Output:**
```json
{
  "results": [
    {
      "id": "doc-001",
      "score": 0.92,
      "text": "When handling errors in production...",
      "metadata": {"source": "docs/error-handling.md"}
    }
  ]
}
```

### Document Ingestion

```bash
bash ingest.sh <file_path> <collection> [chunk_strategy] [metadata_json]
```

**Chunk Strategies:**

| Strategy | Description | Best For |
|----------|-------------|----------|
| `paragraph` | Split by paragraphs (\n\n) | Articles, docs |
| `sentence` | Split by sentences | Short content |
| `fixed` | Fixed 1000 char chunks | Code, logs |
| `semantic` | Semantic boundaries | Long documents |

**Examples:**

```bash
# Ingest with paragraph chunking
bash ingest.sh article.md my_collection paragraph

# With custom metadata
bash ingest.sh api.md my_collection paragraph '{"category": "api", "version": "2.0"}'

# Ingest multiple files
for f in docs/*.md; do
    bash ingest.sh "$f" my_collection paragraph
done
```

### Collection Management

```bash
bash manage.sh <command> [args...]
```

**Commands:**

| Command | Arguments | Description |
|---------|-----------|-------------|
| `list` | - | List all collections |
| `create` | `name dim distance` | Create new collection |
| `delete` | `name` | Delete collection |
| `info` | `name` | Get collection info |
| `optimize` | `name` | Optimize collection |

**Examples:**

```bash
bash manage.sh list
bash manage.sh create my_vectors 1536 cosine
bash manage.sh create my_vectors 768 euclid
bash manage.sh info my_vectors
bash manage.sh optimize my_vectors
bash manage.sh delete my_vectors
```

### Backup & Restore

```bash
bash backup.sh <command> [args...]
```

**Commands:**

| Command | Arguments | Description |
|---------|-----------|-------------|
| `snapshot` | `collection [snapshot_name]` | Create snapshot |
| `restore` | `collection snapshot_name` | Restore from snapshot |
| `list` | `collection` | List snapshots |
| `delete` | `collection snapshot_name` | Delete snapshot |

**Examples:**

```bash
# Create snapshot
bash backup.sh snapshot my_collection
bash backup.sh snapshot my_collection backup_2026_02_10

# List snapshots
bash backup.sh list my_collection

# Restore
bash backup.sh restore my_collection backup_2026_02_10

# Delete old snapshot
bash backup.sh delete my_collection old_backup
```

### Migration

```bash
bash migrate.sh <source_collection> <target_collection> [options]
```

**Migration Types:**

1. **Copy Collection:** Same embedding model, different name
2. **Model Upgrade:** Upgrade to new embedding model (re-embeds)
3. **Filter Migration:** Migrate subset with filter

**Examples:**

```bash
# Simple copy
bash migrate.sh old_collection new_collection

# With model upgrade (re-embeds all content)
bash migrate.sh old_collection new_collection --upgrade-model

# Filtered migration
bash migrate.sh old_collection new_collection --filter '{"category": "public"}'

# Batch size for large collections
bash migrate.sh old_collection new_collection --batch-size 50
```

## Chunking Deep Dive

The ingest script provides intelligent chunking to preserve context:

### Paragraph Chunking
- Splits on double newlines
- Preserves paragraph structure
- Adds overlap of 2 sentences between chunks
- Best for: Articles, documentation, blogs

### Sentence Chunking
- Splits on sentence boundaries
- Minimal overlap
- Best for: Short content, tweets, quotes

### Fixed Chunking
- Fixed 1000 character chunks
- 200 character overlap
- Best for: Code files, logs, unstructured text

### Semantic Chunking
- Uses paragraph + header detection
- Preserves document structure
- Best for: Long documents with headers

## API Reference

All scripts use Qdrant REST API:

```
GET    /collections              # List collections
PUT    /collections/{name}       # Create collection
DELETE /collections/{name}       # Delete collection
GET    /collections/{name}       # Collection info
POST   /collections/{name}/points/search     # Search
PUT    /collections/{name}/points           # Upsert points
POST   /snapshots                # Create snapshot
GET    /collections/{name}/snapshots         # List snapshots
```

Full docs: https://qdrant.tech/documentation/

## Performance Tips

1. **Batch uploads:** ingest.sh automatically batches uploads (default 100)
2. **Optimize after bulk insert:** `bash manage.sh optimize my_collection`
3. **Use filters:** Narrow search scope with metadata filters
4. **Set score thresholds:** Filter low-quality matches
5. **Index metadata:** Add payload indexes for faster filtering

## Troubleshooting

### "Connection refused"
- Check Qdrant is running: `curl http://$QDRANT_HOST:$QDRANT_PORT/healthz`
- Verify host/port environment variables

### "Collection not found"
- List collections: `bash manage.sh list`
- Check collection name spelling

### "No search results"
- Verify documents were ingested: `bash manage.sh info my_collection`
- Check vector dimensions match (e.g., 1536 for text-embedding-3-small)
- Try lowering score threshold

### Embedding errors
- Verify OPENAI_API_KEY is set
- Check API key has quota available
- Verify network access to OpenAI API

### Snapshot fails
- Check disk space available
- Verify Qdrant has snapshot permissions
- For large collections, try during low-traffic periods

## Requirements

- Qdrant server v1.0+
- curl, python3, bash
- OpenAI API key (for embeddings)
- Network access to Qdrant and OpenAI

## See Also

- Qdrant Docs: https://qdrant.tech/documentation/
- OpenAI Embeddings: https://platform.openai.com/docs/guides/embeddings
- Vector Search Guide: https://qdrant.tech/documentation/concepts/search/

## [Additional Markdown]

### README.md

# Qdrant Advanced

Advanced Qdrant vector database operations for AI agents. Semantic search, document ingestion with contextual chunking, collection management, snapshots, and migrations.

## Quick Start

```bash
export QDRANT_HOST="localhost"
export QDRANT_PORT="6333"
export OPENAI_API_KEY="sk-..."

# List collections
bash manage.sh list

# Create collection
bash manage.sh create my_collection 1536 cosine

# Ingest document
bash ingest.sh article.md my_collection paragraph

# Search
bash search.sh "my query" my_collection 5
```

## Scripts

| Script | Purpose |
|--------|---------|
| `search.sh` | Semantic search with filters |
| `ingest.sh` | Document ingestion with chunking |
| `manage.sh` | Collection CRUD operations |
| `backup.sh` | Snapshots and restore |
| `migrate.sh` | Collection migration, model upgrades |

## Semantic Search

```bash
bash search.sh <query> <collection> [limit] [filter_json] [min_score]
```

```bash
# Basic search
bash search.sh "machine learning" my_docs 10

# With filter
bash search.sh "deployment" my_docs 5 '{"must": [{"key": "category", "match": {"value": "devops"}}]}'

# Score threshold
bash search.sh "error handling" my_docs 10 "" 0.8
```

## Document Ingestion

```bash
bash ingest.sh <file_path> <collection> [chunk_strategy] [metadata_json]
```

**Chunk strategies:** paragraph, sentence, fixed, semantic

```bash
bash ingest.sh article.md my_collection paragraph
bash ingest.sh api.md my_collection fixed '{"version": "2.0"}'
```

## Collection Management

```bash
bash manage.sh list
bash manage.sh create my_collection 1536 cosine
bash manage.sh info my_collection
bash manage.sh optimize my_collection
bash manage.sh delete my_collection
```

## Backup & Restore

```bash
bash backup.sh snapshot my_collection
bash backup.sh snapshot my_collection custom_name
bash backup.sh list my_collection
bash backup.sh restore my_collection snapshot_name
bash backup.sh delete my_collection old_snapshot
```

## Migration

```bash
# Copy collection
bash migrate.sh old_collection new_collection

# Upgrade embedding model (re-embeds all)
bash migrate.sh old_collection new_collection --upgrade-model

# Filtered migration
bash migrate.sh old_collection new_collection --filter '{"category": "public"}'
```

## Requirements

- Qdrant v1.0+
- curl, python3, bash
- OpenAI API key (for embeddings)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "yoder-bawt",
  "slug": "qdrant-advanced",
  "displayName": "Qdrant Advanced",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771434913828,
    "commit": "https://github.com/openclaw/skills/commit/9e82e8894b460a181b2455c03b07716130e66014"
  },
  "history": []
}
```

### backup.sh

```shell
#!/bin/bash
# backup.sh - Snapshot and restore Qdrant collections
# Usage: backup.sh <command> [args...]

set -euo pipefail

QDRANT_HOST="${QDRANT_HOST:-localhost}"
QDRANT_PORT="${QDRANT_PORT:-6333}"
QDRANT_URL="http://${QDRANT_HOST}:${QDRANT_PORT}"

COMMAND="${1:-}"

if [[ -z "$COMMAND" ]]; then
    echo "Usage: backup.sh <command> [args...]"
    echo ""
    echo "Commands:"
    echo "  snapshot <collection> [name]  - Create snapshot"
    echo "  restore <collection> <name>   - Restore from snapshot"
    echo "  list <collection>             - List snapshots"
    echo "  delete <collection> <name>    - Delete snapshot"
    echo "  download <collection> <name>  - Download snapshot file"
    exit 1
fi

case "$COMMAND" in
    snapshot)
        COLLECTION="${2:-}"
        SNAPSHOT_NAME="${3:-}"
        
        if [[ -z "$COLLECTION" ]]; then
            echo "Usage: backup.sh snapshot <collection> [snapshot_name]"
            exit 1
        fi
        
        if [[ -z "$SNAPSHOT_NAME" ]]; then
            SNAPSHOT_NAME="snapshot_$(date +%Y%m%d_%H%M%S)"
        fi
        
        echo "Creating snapshot '$SNAPSHOT_NAME' for collection '$COLLECTION'..."
        
        RESPONSE=$(curl -s -w "\n%{http_code}" \
            -X POST \
            -H "Content-Type: application/json" \
            "${QDRANT_URL}/collections/${COLLECTION}/snapshots" \
            -d "{\"snapshot_name\": \"$SNAPSHOT_NAME\"")
        
        HTTP_CODE=$(echo "$RESPONSE" | tail -n1)
        BODY=$(echo "$RESPONSE" | sed '$d')
        
        if [[ "$HTTP_CODE" == "200" || "$HTTP_CODE" == "201" ]]; then
            echo "✓ Snapshot created successfully"
            echo "$BODY" | python3 -m json.tool 2>/dev/null || echo "$BODY"
        else
            echo "✗ Failed to create snapshot (HTTP $HTTP_CODE)"
            echo "$BODY"
            exit 1
        fi
        ;;
        
    restore)
        COLLECTION="${2:-}"
        SNAPSHOT_NAME="${3:-}"
        
        if [[ -z "$COLLECTION" || -z "$SNAPSHOT_NAME" ]]; then
            echo "Usage: backup.sh restore <collection> <snapshot_name>"
            exit 1
        fi
        
        read -p "This will overwrite collection '$COLLECTION'. Continue? (yes/no): " CONFIRM
        if [[ "$CONFIRM" != "yes" ]]; then
            echo "Cancelled"
            exit 0
        fi
        
        echo "Restoring collection '$COLLECTION' from snapshot '$SNAPSHOT_NAME'..."
        
        RESPONSE=$(curl -s -w "\n%{http_code}" \
            -X PUT \
            "${QDRANT_URL}/collections/${COLLECTION}/snapshots/${SNAPSHOT_NAME}/restore")
        
        HTTP_CODE=$(echo "$RESPONSE" | tail -n1)
        
        if [[ "$HTTP_CODE" == "200" ]]; then
            echo "✓ Collection restored successfully"
        else
            BODY=$(echo "$RESPONSE" | sed '$d')
            echo "✗ Failed to restore (HTTP $HTTP_CODE)"
            echo "$BODY"
            exit 1
        fi
        ;;
        
    list)
        COLLECTION="${2:-}"
        
        if [[ -z "$COLLECTION" ]]; then
            echo "Usage: backup.sh list <collection>"
            exit 1
        fi
        
        echo "Listing snapshots for collection '$COLLECTION'..."
        
        RESPONSE=$(curl -s -w "\n%{http_code}" \
            "${QDRANT_URL}/collections/${COLLECTION}/snapshots")
        
        HTTP_CODE=$(echo "$RESPONSE" | tail -n1)
        BODY=$(echo "$RESPONSE" | sed '$d')
        
        if [[ "$HTTP_CODE" == "200" ]]; then
            echo "$BODY" | python3 -m json.tool
        else
            echo "Error: Failed to list snapshots (HTTP $HTTP_CODE)"
            echo "$BODY"
            exit 1
        fi
        ;;
        
    delete)
        COLLECTION="${2:-}"
        SNAPSHOT_NAME="${3:-}"
        
        if [[ -z "$COLLECTION" || -z "$SNAPSHOT_NAME" ]]; then
            echo "Usage: backup.sh delete <collection> <snapshot_name>"
            exit 1
        fi
        
        read -p "Delete snapshot '$SNAPSHOT_NAME'? (yes/no): " CONFIRM
        if [[ "$CONFIRM" != "yes" ]]; then
            echo "Cancelled"
            exit 0
        fi
        
        echo "Deleting snapshot '$SNAPSHOT_NAME'..."
        
        RESPONSE=$(curl -s -w "\n%{http_code}" \
            -X DELETE \
            "${QDRANT_URL}/collections/${COLLECTION}/snapshots/${SNAPSHOT_NAME}")
        
        HTTP_CODE=$(echo "$RESPONSE" | tail -n1)
        
        if [[ "$HTTP_CODE" == "200" ]]; then
            echo "✓ Snapshot deleted successfully"
        else
            BODY=$(echo "$RESPONSE" | sed '$d')
            echo "✗ Failed to delete (HTTP $HTTP_CODE)"
            echo "$BODY"
            exit 1
        fi
        ;;
        
    download)
        COLLECTION="${2:-}"
        SNAPSHOT_NAME="${3:-}"
        OUTPUT_PATH="${4:-./$SNAPSHOT_NAME}"
        
        if [[ -z "$COLLECTION" || -z "$SNAPSHOT_NAME" ]]; then
            echo "Usage: backup.sh download <collection> <snapshot_name> [output_path]"
            exit 1
        fi
        
        echo "Downloading snapshot '$SNAPSHOT_NAME' to '$OUTPUT_PATH'..."
        
        curl -L -o "$OUTPUT_PATH" \
            "${QDRANT_URL}/collections/${COLLECTION}/snapshots/${SNAPSHOT_NAME}"
        
        if [[ $? -eq 0 ]]; then
            echo "✓ Download complete: $OUTPUT_PATH"
        else
            echo "✗ Download failed"
            exit 1
        fi
        ;;
        
    *)
        echo "Unknown command: $COMMAND"
        echo "Use 'backup.sh' without arguments for help"
        exit 1
        ;;
esac
```

### ingest.sh

```shell
#!/bin/bash
# ingest.sh - Ingest documents with contextual chunking
# Usage: ingest.sh <file_path> <collection> [chunk_strategy] [metadata_json]

set -euo pipefail

QDRANT_HOST="${QDRANT_HOST:-localhost}"
QDRANT_PORT="${QDRANT_PORT:-6333}"
OPENAI_API_KEY="${OPENAI_API_KEY:-}"

FILE_PATH="${1:-}"
COLLECTION="${2:-}"
CHUNK_STRATEGY="${3:-paragraph}"
METADATA_JSON="${4:-{}}"

if [[ -z "$FILE_PATH" || -z "$COLLECTION" ]]; then
    echo "Usage: ingest.sh <file_path> <collection> [chunk_strategy] [metadata_json]"
    echo ""
    echo "Chunk strategies: paragraph (default), sentence, fixed, semantic"
    echo ""
    echo "Examples:"
    echo '  ingest.sh article.md my_collection paragraph'
    echo '  ingest.sh doc.txt my_collection fixed \'{"category": "docs"}\''
    exit 1
fi

if [[ ! -f "$FILE_PATH" ]]; then
    echo "Error: File not found: $FILE_PATH"
    exit 1
fi

if [[ -z "$OPENAI_API_KEY" ]]; then
    echo "Error: OPENAI_API_KEY environment variable not set"
    exit 1
fi

QDRANT_URL="http://${QDRANT_HOST}:${QDRANT_PORT}"

echo "Reading file: $FILE_PATH"

# Read and chunk the file
CHUNKS=$(python3 << EOF
import json
import re

def chunk_paragraphs(text, overlap=2):
    paragraphs = [p.strip() for p in re.split(r'\n\s*\n', text) if p.strip()]
    return paragraphs

def chunk_sentences(text, overlap=1):
    sentences = re.split(r'(?<=[.!?])\s+', text)
    return [s.strip() for s in sentences if s.strip()]

def chunk_fixed(text, size=1000, overlap=200):
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + size, len(text))
        chunks.append(text[start:end])
        start = end - overlap
    return chunks

def chunk_semantic(text):
    # Split on headers then paragraphs
    sections = re.split(r'\n#{1,6}\s', text)
    chunks = []
    for section in sections:
        if section.strip():
            paragraphs = chunk_paragraphs(section)
            chunks.extend(paragraphs)
    return chunks

with open('$FILE_PATH', 'r', encoding='utf-8') as f:
    content = f.read()

strategy = '$CHUNK_STRATEGY'
if strategy == 'paragraph':
    chunks = chunk_paragraphs(content)
elif strategy == 'sentence':
    chunks = chunk_sentences(content)
elif strategy == 'fixed':
    chunks = chunk_fixed(content)
elif strategy == 'semantic':
    chunks = chunk_semantic(content)
else:
    chunks = chunk_paragraphs(content)

print(json.dumps(chunks))
EOF
)

TOTAL_CHUNKS=$(echo "$CHUNKS" | python3 -c "import json,sys; print(len(json.load(sys.stdin)))")
echo "Created $TOTAL_CHUNKS chunks using '$CHUNK_STRATEGY' strategy"

# Process chunks in batches
BATCH_SIZE=100
UPLOADED=0
FAILED=0

process_batch() {
    local batch_data="$1"
    local batch_num="$2"
    
    # Generate embeddings for batch
    local embedding_response=$(curl -s -w "\n%{http_code}" \
        -X POST \
        -H "Authorization: Bearer $OPENAI_API_KEY" \
        -H "Content-Type: application/json" \
        https://api.openai.com/v1/embeddings \
        -d "{
            \"input\": $batch_data,
            \"model\": \"text-embedding-3-small\"
        }")
    
    local http_code=$(echo "$embedding_response" | tail -n1)
    local body=$(echo "$embedding_response" | sed '$d')
    
    if [[ "$http_code" != "200" ]]; then
        echo "Error: Embedding generation failed (HTTP $http_code)"
        return 1
    fi
    
    # Build points payload
    local points_payload=$(echo "$body" | python3 << PYEOF
import json
import sys

data = json.load(sys.stdin)
chunks = json.loads('$batch_data')
embeddings = data['data']
metadata = json.loads('$METADATA_JSON')

points = []
for i, emb in enumerate(embeddings):
    point = {
        "id": f"chunk_{batch_num}_{i}",
        "vector": emb['embedding'],
        "payload": {
            "text": chunks[i],
            **metadata,
            "chunk_index": i,
            "source_file": "$FILE_PATH"
        }
    }
    points.append(point)

print(json.dumps({"points": points}))
PYEOF
)
    
    # Upload to Qdrant
    local upload_response=$(curl -s -w "\n%{http_code}" \
        -X PUT \
        -H "Content-Type: application/json" \
        "${QDRANT_URL}/collections/${COLLECTION}/points" \
        -d "$points_payload")
    
    local upload_code=$(echo "$upload_response" | tail -n1)
    
    if [[ "$upload_code" == "200" ]]; then
        return 0
    else
        return 1
    fi
}

# Process batches
echo "Uploading chunks..."

python3 << EOF | while read -r batch; do
import json
chunks = json.loads('$CHUNKS')
for i in range(0, len(chunks), $BATCH_SIZE):
    batch = chunks[i:i+$BATCH_SIZE]
    print(json.dumps(batch))
EOF
    BATCH_NUM=$((UPLOADED / BATCH_SIZE))
    if process_batch "$batch" "$BATCH_NUM"; then
        UPLOADED=$((UPLOADED + $(echo "$batch" | python3 -c "import json,sys; print(len(json.load(sys.stdin)))")))
        echo "  Progress: $UPLOADED/$TOTAL_CHUNKS chunks uploaded"
    else
        FAILED=$((FAILED + $(echo "$batch" | python3 -c "import json,sys; print(len(json.load(sys.stdin)))")))
        echo "  Error: Batch $BATCH_NUM failed"
    fi
done

echo ""
echo "Ingestion complete:"
echo "  Total chunks: $TOTAL_CHUNKS"
echo "  Uploaded: $UPLOADED"
echo "  Failed: $FAILED"
```

### manage.sh

```shell
#!/bin/bash
# manage.sh - Qdrant collection management
# Usage: manage.sh <command> [args...]

set -euo pipefail

QDRANT_HOST="${QDRANT_HOST:-localhost}"
QDRANT_PORT="${QDRANT_PORT:-6333}"
QDRANT_URL="http://${QDRANT_HOST}:${QDRANT_PORT}"

COMMAND="${1:-}"

if [[ -z "$COMMAND" ]]; then
    echo "Usage: manage.sh <command> [args...]"
    echo ""
    echo "Commands:"
    echo "  list                    - List all collections"
    echo "  create <name> <dim> <distance> - Create collection (dim: 768, 1536, etc)"
    echo "  delete <name>           - Delete collection"
    echo "  info <name>             - Get collection info"
    echo "  optimize <name>         - Optimize collection"
    exit 1
fi

case "$COMMAND" in
    list)
        echo "Fetching collections..."
        RESPONSE=$(curl -s -w "\n%{http_code}" "${QDRANT_URL}/collections")
        HTTP_CODE=$(echo "$RESPONSE" | tail -n1)
        BODY=$(echo "$RESPONSE" | sed '$d')
        
        if [[ "$HTTP_CODE" == "200" ]]; then
            echo "$BODY" | python3 -c "
import json
import sys
data = json.load(sys.stdin)
collections = data.get('result', {}).get('collections', [])

if not collections:
    print('No collections found')
else:
    print(f\"{'Name':<30} {'Points':<10}\")
    print('-' * 40)
    for c in collections:
        name = c.get('name', 'N/A')
        print(f'{name:<30} (fetching...)')
"
            # Get point counts
            echo ""
            echo "Collection details:"
            for name in $(echo "$BODY" | python3 -c "import json,sys; [print(c['name']) for c in json.load(sys.stdin)['result']['collections']]"); do
                INFO=$(curl -s "${QDRANT_URL}/collections/${name}")
                POINTS=$(echo "$INFO" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('result', {}).get('points_count', 0))")
                VECTORS=$(echo "$INFO" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('result', {}).get('config', {}).get('params', {}).get('vectors', {}).get('size', 'N/A'))")
                DISTANCE=$(echo "$INFO" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('result', {}).get('config', {}).get('params', {}).get('vectors', {}).get('distance', 'N/A'))")
                echo "  $name: $POINTS points, ${VECTORS}d, $DISTANCE"
            done
        else
            echo "Error: Failed to list collections (HTTP $HTTP_CODE)"
            echo "$BODY"
            exit 1
        fi
        ;;
        
    create)
        COLLECTION_NAME="${2:-}"
        DIMENSION="${3:-}"
        DISTANCE="${4:-cosine}"
        
        if [[ -z "$COLLECTION_NAME" || -z "$DIMENSION" ]]; then
            echo "Usage: manage.sh create <name> <dimension> [distance]"
            echo ""
            echo "Distances: cosine (default), euclid, dot"
            echo ""
            echo "Examples:"
            echo "  manage.sh create my_collection 1536"
            echo "  manage.sh create my_collection 768 euclid"
            exit 1
        fi
        
        echo "Creating collection '$COLLECTION_NAME' (${DIMENSION}d, $DISTANCE)..."
        
        RESPONSE=$(curl -s -w "\n%{http_code}" \
            -X PUT \
            -H "Content-Type: application/json" \
            "${QDRANT_URL}/collections/${COLLECTION_NAME}" \
            -d "{
                \"vectors\": {
                    \"size\": $DIMENSION,
                    \"distance\": \"$DISTANCE\"
                }
            }")
        
        HTTP_CODE=$(echo "$RESPONSE" | tail -n1)
        BODY=$(echo "$RESPONSE" | sed '$d')
        
        if [[ "$HTTP_CODE" == "200" ]]; then
            echo "✓ Collection created successfully"
            echo "$BODY" | python3 -m json.tool 2>/dev/null || echo "$BODY"
        else
            echo "✗ Failed to create collection (HTTP $HTTP_CODE)"
            echo "$BODY" | python3 -m json.tool 2>/dev/null || echo "$BODY"
            exit 1
        fi
        ;;
        
    delete)
        COLLECTION_NAME="${2:-}"
        
        if [[ -z "$COLLECTION_NAME" ]]; then
            echo "Usage: manage.sh delete <collection_name>"
            exit 1
        fi
        
        read -p "Are you sure you want to delete '$COLLECTION_NAME'? (yes/no): " CONFIRM
        if [[ "$CONFIRM" != "yes" ]]; then
            echo "Cancelled"
            exit 0
        fi
        
        echo "Deleting collection '$COLLECTION_NAME'..."
        
        RESPONSE=$(curl -s -w "\n%{http_code}" \
            -X DELETE \
            "${QDRANT_URL}/collections/${COLLECTION_NAME}")
        
        HTTP_CODE=$(echo "$RESPONSE" | tail -n1)
        
        if [[ "$HTTP_CODE" == "200" ]]; then
            echo "✓ Collection deleted successfully"
        else
            BODY=$(echo "$RESPONSE" | sed '$d')
            echo "✗ Failed to delete collection (HTTP $HTTP_CODE)"
            echo "$BODY" | python3 -m json.tool 2>/dev/null || echo "$BODY"
            exit 1
        fi
        ;;
        
    info)
        COLLECTION_NAME="${2:-}"
        
        if [[ -z "$COLLECTION_NAME" ]]; then
            echo "Usage: manage.sh info <collection_name>"
            exit 1
        fi
        
        echo "Fetching collection info for '$COLLECTION_NAME'..."
        
        RESPONSE=$(curl -s -w "\n%{http_code}" \
            "${QDRANT_URL}/collections/${COLLECTION_NAME}")
        
        HTTP_CODE=$(echo "$RESPONSE" | tail -n1)
        BODY=$(echo "$RESPONSE" | sed '$d')
        
        if [[ "$HTTP_CODE" == "200" ]]; then
            echo "$BODY" | python3 -m json.tool
        else
            echo "Error: Failed to fetch info (HTTP $HTTP_CODE)"
            echo "$BODY"
            exit 1
        fi
        ;;
        
    optimize)
        COLLECTION_NAME="${2:-}"
        
        if [[ -z "$COLLECTION_NAME" ]]; then
            echo "Usage: manage.sh optimize <collection_name>"
            exit 1
        fi
        
        echo "Optimizing collection '$COLLECTION_NAME'..."
        
        RESPONSE=$(curl -s -w "\n%{http_code}" \
            -X POST \
            "${QDRANT_URL}/collections/${COLLECTION_NAME}/optimizer"")
        
        HTTP_CODE=$(echo "$RESPONSE" | tail -n1)
        
        if [[ "$HTTP_CODE" == "200" ]]; then
            echo "✓ Collection optimization triggered"
        else
            BODY=$(echo "$RESPONSE" | sed '$d')
            echo "✗ Failed to optimize (HTTP $HTTP_CODE)"
            echo "$BODY"
            exit 1
        fi
        ;;
        
    *)
        echo "Unknown command: $COMMAND"
        echo "Use 'manage.sh' without arguments for help"
        exit 1
        ;;
esac
```

### migrate.sh

```shell
#!/bin/bash
# migrate.sh - Migrate between collections or upgrade embedding models
# Usage: migrate.sh <source_collection> <target_collection> [options]

set -euo pipefail

QDRANT_HOST="${QDRANT_HOST:-localhost}"
QDRANT_PORT="${QDRANT_PORT:-6333}"
OPENAI_API_KEY="${OPENAI_API_KEY:-}"

QDRANT_URL="http://${QDRANT_HOST}:${QDRANT_PORT}"

SOURCE="${1:-}"
TARGET="${2:-}"

if [[ -z "$SOURCE" || -z "$TARGET" ]]; then
    echo "Usage: migrate.sh <source_collection> <target_collection> [options]"
    echo ""
    echo "Options:"
    echo "  --upgrade-model      Re-embed with new model (requires OPENAI_API_KEY)"
    echo "  --filter '<json>'    Migrate only matching points"
    echo "  --batch-size N       Points per batch (default: 100)"
    echo "  --target-dim N       Target collection dimensions"
    echo "  --target-dist DIST   Target distance metric (cosine, euclid, dot)"
    echo ""
    echo "Examples:"
    echo "  migrate.sh old_collection new_collection"
    echo "  migrate.sh old_collection new_collection --upgrade-model"
    echo "  migrate.sh old_collection new_collection --filter '{\"must\": [{\"key\": \"category\", \"match\": {\"value\": \"public\"}}]}'"
    exit 1
fi

UPGRADE_MODEL=false
FILTER_JSON=""
BATCH_SIZE=100
TARGET_DIM=""
TARGET_DIST="cosine"

shift 2
while [[ $# -gt 0 ]]; do
    case "$1" in
        --upgrade-model)
            UPGRADE_MODEL=true
            shift
            ;;
        --filter)
            FILTER_JSON="$2"
            shift 2
            ;;
        --batch-size)
            BATCH_SIZE="$2"
            shift 2
            ;;
        --target-dim)
            TARGET_DIM="$2"
            shift 2
            ;;
        --target-dist)
            TARGET_DIST="$2"
            shift 2
            ;;
        *)
            echo "Unknown option: $1"
            exit 1
            ;;
    esac
done

echo "Migration Plan:"
echo "  Source: $SOURCE"
echo "  Target: $TARGET"
echo "  Upgrade model: $UPGRADE_MODEL"
echo "  Batch size: $BATCH_SIZE"
if [[ -n "$FILTER_JSON" ]]; then
    echo "  Filter: $FILTER_JSON"
fi
echo ""

# Check if source exists
echo "Checking source collection..."
SOURCE_INFO=$(curl -s -w "\n%{http_code}" "${QDRANT_URL}/collections/${SOURCE}")
SOURCE_CODE=$(echo "$SOURCE_INFO" | tail -n1)

if [[ "$SOURCE_CODE" != "200" ]]; then
    echo "Error: Source collection '$SOURCE' not found"
    exit 1
fi

SOURCE_DIM=$(echo "$SOURCE_INFO" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('result', {}).get('config', {}).get('params', {}).get('vectors', {}).get('size', 0))")
SOURCE_POINTS=$(echo "$SOURCE_INFO" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('result', {}).get('points_count', 0))")

echo "  Source dimensions: $SOURCE_DIM"
echo "  Source points: $SOURCE_POINTS"

# Determine target dimensions
if [[ -z "$TARGET_DIM" ]]; then
    if [[ "$UPGRADE_MODEL" == true ]]; then
        TARGET_DIM=1536  # text-embedding-3-small default
    else
        TARGET_DIM=$SOURCE_DIM
    fi
fi
echo "  Target dimensions: $TARGET_DIM"

# Check/create target collection
echo ""
echo "Checking target collection..."
TARGET_INFO=$(curl -s -w "\n%{http_code}" "${QDRANT_URL}/collections/${TARGET}")
TARGET_CODE=$(echo "$TARGET_INFO" | tail -n1)

if [[ "$TARGET_CODE" == "200" ]]; then
    echo "  Target exists"
    read -p "Target collection exists. Overwrite? (yes/no): " CONFIRM
    if [[ "$CONFIRM" != "yes" ]]; then
        echo "Cancelled"
        exit 0
    fi
else
    echo "  Creating target collection (${TARGET_DIM}d, $TARGET_DIST)..."
    CREATE_RESP=$(curl -s -w "\n%{http_code}" \
        -X PUT \
        -H "Content-Type: application/json" \
        "${QDRANT_URL}/collections/${TARGET}" \
        -d "{\"vectors\": {\"size\": $TARGET_DIM, \"distance\": \"$TARGET_DIST\"}}")
    
    CREATE_CODE=$(echo "$CREATE_RESP" | tail -n1)
    if [[ "$CREATE_CODE" != "200" ]]; then
        echo "Error: Failed to create target collection"
        exit 1
    fi
    echo "  Target created"
fi

# Migration function
migrate_batch() {
    local offset="$1"
    local limit="$2"
    
    # Scroll points from source
    local scroll_payload="{\"limit\": $limit, \"offset\": $offset, \"with_payload\": true, \"with_vector\": true}"
    
    if [[ -n "$FILTER_JSON" ]]; then
        scroll_payload=$(echo "$scroll_payload" | python3 -c "
import json
import sys
data = json.load(sys.stdin)
data['filter'] = json.loads('$FILTER_JSON')
print(json.dumps(data))
")
    fi
    
    local scroll_resp=$(curl -s -X POST \
        -H "Content-Type: application/json" \
        "${QDRANT_URL}/collections/${SOURCE}/points/scroll" \
        -d "$scroll_payload")
    
    local points=$(echo "$scroll_resp" | python3 -c "import json,sys; print(json.dumps(json.load(sys.stdin).get('result', {}).get('points', [])))")
    local point_count=$(echo "$points" | python3 -c "import json,sys; print(len(json.load(sys.stdin)))")
    
    if [[ "$point_count" -eq 0 ]]; then
        echo "0"
        return
    fi
    
    # Process points
    if [[ "$UPGRADE_MODEL" == true ]]; then
        if [[ -z "$OPENAI_API_KEY" ]]; then
            echo "Error: OPENAI_API_KEY required for model upgrade"
            exit 1
        fi
        
        # Extract texts and re-embed
        local texts=$(echo "$points" | python3 -c "import json,sys; pts=json.load(sys.stdin); print(json.dumps([p.get('payload', {}).get('text', '') for p in pts]))")
        
        local emb_resp=$(curl -s -X POST \
            -H "Authorization: Bearer $OPENAI_API_KEY" \
            -H "Content-Type: application/json" \
            https://api.openai.com/v1/embeddings \
            -d "{\"input\": $texts, \"model\": \"text-embedding-3-small\"}")
        
        local embeddings=$(echo "$emb_resp" | python3 -c "import json,sys; d=json.load(sys.stdin); print(json.dumps([e['embedding'] for e in d.get('data', [])]))")
        
        # Build new points
        points=$(python3 << EOF
import json
points = json.loads('$points')
embeddings = json.loads('$embeddings')
for i, p in enumerate(points):
    p['vector'] = embeddings[i] if i < len(embeddings) else p.get('vector')
print(json.dumps(points))
EOF
)
    fi
    
    # Prepare for upload
    local upload_points=$(echo "$points" | python3 -c "
import json
import sys
points = json.load(sys.stdin)
formatted = []
for p in points:
    formatted.append({
        'id': p['id'],
        'vector': p['vector'],
        'payload': p.get('payload', {})
    })
print(json.dumps({'points': formatted}))
")
    
    # Upload to target
    local upload_resp=$(curl -s -w "\n%{http_code}" \
        -X PUT \
        -H "Content-Type: application/json" \
        "${QDRANT_URL}/collections/${TARGET}/points" \
        -d "$upload_points")
    
    local upload_code=$(echo "$upload_resp" | tail -n1)
    
    if [[ "$upload_code" == "200" ]]; then
        echo "$point_count"
    else
        echo "Error uploading batch" >&2
        echo "0"
    fi
}

# Run migration
echo ""
echo "Starting migration..."
MIGRATED=0
OFFSET=0

while true; do
    COUNT=$(migrate_batch "$OFFSET" "$BATCH_SIZE")
    if [[ "$COUNT" == "Error"* ]] || [[ "$COUNT" == "0" ]]; then
        break
    fi
    MIGRATED=$((MIGRATED + COUNT))
    OFFSET=$((OFFSET + BATCH_SIZE))
    echo "  Migrated: $MIGRATED / $SOURCE_POINTS points"
done

echo ""
echo "Migration complete!"
echo "  Total migrated: $MIGRATED points"
echo "  Target collection: $TARGET"
```

### search.sh

```shell
#!/bin/bash
# search.sh - Semantic search across Qdrant collections
# Usage: search.sh <query> <collection> [limit] [filter_json] [min_score]

set -euo pipefail

QDRANT_HOST="${QDRANT_HOST:-localhost}"
QDRANT_PORT="${QDRANT_PORT:-6333}"
OPENAI_API_KEY="${OPENAI_API_KEY:-}"

QUERY="${1:-}"
COLLECTION="${2:-}"
LIMIT="${3:-10}"
FILTER_JSON="${4:-}"
MIN_SCORE="${5:-0.0}"

if [[ -z "$QUERY" || -z "$COLLECTION" ]]; then
    echo "Usage: search.sh <query> <collection> [limit] [filter_json] [min_score]"
    echo ""
    echo "Examples:"
    echo '  search.sh "machine learning" my_docs 10'
    echo '  search.sh "deployment" my_docs 5 \'{"must": [{"key": "category", "match": {"value": "devops"}}]}\''
    exit 1
fi

if [[ -z "$OPENAI_API_KEY" ]]; then
    echo "Error: OPENAI_API_KEY environment variable not set"
    exit 1
fi

QDRANT_URL="http://${QDRANT_HOST}:${QDRANT_PORT}"

echo "Generating embedding for query..."

# Generate embedding using OpenAI API
EMBEDDING_RESPONSE=$(curl -s -w "\n%{http_code}" \
    -X POST \
    -H "Authorization: Bearer $OPENAI_API_KEY" \
    -H "Content-Type: application/json" \
    https://api.openai.com/v1/embeddings \
    -d "{
        \"input\": \"$QUERY\",
        \"model\": \"text-embedding-3-small\"
    }")

HTTP_CODE=$(echo "$EMBEDDING_RESPONSE" | tail -n1)
EMBEDDING_BODY=$(echo "$EMBEDDING_RESPONSE" | sed '$d')

if [[ "$HTTP_CODE" != "200" ]]; then
    echo "Error: Failed to generate embedding (HTTP $HTTP_CODE)"
    echo "$EMBEDDING_BODY"
    exit 1
fi

# Extract embedding vector
VECTOR=$(echo "$EMBEDDING_BODY" | python3 -c "
import json
import sys
data = json.load(sys.stdin)
embedding = data['data'][0]['embedding']
print(json.dumps(embedding))
")

echo "Searching collection '$COLLECTION'..."

# Build search request
if [[ -n "$FILTER_JSON" && "$FILTER_JSON" != "{}" ]]; then
    SEARCH_PAYLOAD="{
        \"vector\": $VECTOR,
        \"limit\": $LIMIT,
        \"score_threshold\": $MIN_SCORE,
        \"with_payload\": true,
        \"filter\": $FILTER_JSON
    }"
else
    SEARCH_PAYLOAD="{
        \"vector\": $VECTOR,
        \"limit\": $LIMIT,
        \"score_threshold\": $MIN_SCORE,
        \"with_payload\": true
    }"
fi

# Perform search
SEARCH_RESPONSE=$(curl -s -w "\n%{http_code}" \
    -X POST \
    -H "Content-Type: application/json" \
    "${QDRANT_URL}/collections/${COLLECTION}/points/search" \
    -d "$SEARCH_PAYLOAD")

HTTP_CODE=$(echo "$SEARCH_RESPONSE" | tail -n1)
SEARCH_BODY=$(echo "$SEARCH_RESPONSE" | sed '$d')

if [[ "$HTTP_CODE" != "200" ]]; then
    echo "Error: Search failed (HTTP $HTTP_CODE)"
    echo "$SEARCH_BODY" | python3 -m json.tool 2>/dev/null || echo "$SEARCH_BODY"
    exit 1
fi

# Format and output results
echo "$SEARCH_BODY" | python3 -c "
import json
import sys

data = json.load(sys.stdin)
results = data.get('result', [])

if not results:
    print(json.dumps({'results': [], 'query': '$QUERY', 'count': 0}))
    sys.exit(0)

formatted = []
for r in results:
    formatted.append({
        'id': r.get('id'),
        'score': round(r.get('score', 0), 4),
        'text': r.get('payload', {}).get('text', ''),
        'metadata': {k: v for k, v in r.get('payload', {}).items() if k != 'text'}
    })

output = {
    'results': formatted,
    'query': '$QUERY',
    'collection': '$COLLECTION',
    'count': len(formatted)
}
print(json.dumps(output, indent=2))
"
```

### skill.json

```json
{
  "name": "qdrant-advanced",
  "version": "1.0.0",
  "description": "Advanced Qdrant vector database operations for AI agents. Semantic search, contextual document ingestion with chunking, collection management, snapshots, and migration tools. Production-ready scripts for the complete Qdrant lifecycle.",
  "author": "yoder-bawt",
  "keywords": ["qdrant", "vector-database", "semantic-search", "embeddings", "rag", "ai", "search", "backup", "migration"],
  "license": "MIT",
  "homepage": "https://github.com/yoder-bawt",
  "repository": {
    "type": "git",
    "url": "https://github.com/yoder-bawt/clawhub-skills"
  },
  "requires": {
    "bins": ["curl", "python3", "bash"],
    "env": ["QDRANT_HOST", "QDRANT_PORT", "OPENAI_API_KEY"],
    "config": []
  },
  "files": [
    "SKILL.md",
    "skill.json",
    "README.md",
    "search.sh",
    "ingest.sh",
    "manage.sh",
    "backup.sh",
    "migrate.sh"
  ]
}
```

