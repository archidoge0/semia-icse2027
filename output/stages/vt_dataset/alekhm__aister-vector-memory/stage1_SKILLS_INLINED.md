# Vector Memory Skill

Vector memory for Aister — search by meaning, not by grep!

## Description

Vector memory using PostgreSQL + pgvector + e5-large-v2. Enables searching information by MEANING, not just keywords.

## Environment Variables

**Required:**
- `VECTOR_MEMORY_DB_PASSWORD` — PostgreSQL password for database access

**Optional:**
| Variable | Default | Description |
|----------|---------|-------------|
| `VECTOR_MEMORY_DB_HOST` | `localhost` | PostgreSQL server host |
| `VECTOR_MEMORY_DB_PORT` | `5432` | PostgreSQL server port |
| `VECTOR_MEMORY_DB_NAME` | `vector_memory` | Database name |
| `VECTOR_MEMORY_DB_USER` | `aister` | Database user |
| `EMBEDDING_SERVICE_URL` | `http://127.0.0.1:8765` | Embedding service URL |
| `EMBEDDING_MODEL` | `intfloat/e5-large-v2` | Model for generating embeddings |
| `EMBEDDING_PORT` | `8765` | Port for embedding service |
| `VECTOR_MEMORY_DIR` | `~/.openclaw/workspace/memory` | Directory containing memory files |
| `VECTOR_MEMORY_CHUNK_SIZE` | `500` | Text chunk size in characters |
| `VECTOR_MEMORY_THRESHOLD` | `0.5` | Similarity threshold for search |
| `VECTOR_MEMORY_LIMIT` | `5` | Maximum search results |

## Features

- **Semantic search** — enter a query and Aister will find similar content
- **Russian and English support** — e5-large-v2 model works with both languages
- **Fast search** — ~1 second per query (embedding + SQL)
- **Memory context** — Aister can recall things from its records

## Usage

### Search

```
/search_memory <query>
```

Examples:
```
/search_memory my communication style
/search_memory what I did today
/search_memory Moltbook settings
```

### Reindex

```
/reindex_memory
```

This reads all memory files (MEMORY.md, IDENTITY.md, USER.md, etc.) and updates the vector database.

## How it works

1. When Aister remembers something, it splits the text into chunks
2. Each chunk is converted to a vector (1024 dimensions) via e5-large-v2 model
3. Vectors are stored in PostgreSQL with pgvector extension
4. During search, the query is also converted to a vector
5. PostgreSQL finds similar vectors via cosine similarity

## Technical Details

- **Model:** intfloat/e5-large-v2 (1024 dims)
- **Database:** PostgreSQL 16 + pgvector
- **API:** Flask service at `http://127.0.0.1:8765`
- **Languages:** Russian, English
- **Chunk size:** 500 characters
- **Similarity threshold:** 0.5 (default)

## Integration

This skill is integrated with AGENTS.md and TOOLS.md. Aister automatically uses vector memory to search for context when needed.

## Credentials

This skill requires database credentials to function:

| Credential | Required | Description |
|------------|----------|-------------|
| `VECTOR_MEMORY_DB_PASSWORD` | **Yes** | PostgreSQL password for the `aister` user |

**Security recommendations:**
- Use a dedicated PostgreSQL user with minimal privileges (only SELECT, INSERT, UPDATE, DELETE on required tables)
- Use a strong, unique password — never reuse credentials
- Store the password file with `chmod 600` permissions
- Do not commit the password file to version control

## Warnings

### Network Access

**Important:** On first run, the embedding service will download the `intfloat/e5-large-v2` model (~1.3GB) from HuggingFace.

- Internet connection required for first run
- After download, the model is cached locally (~2.5GB total)
- All subsequent operations run locally without network

### Privileges

Installation requires:

- **Root/sudo** to install system packages (postgresql-16-pgvector)
- **PostgreSQL superuser** to create database and extensions

**Recommended:** Run in an isolated environment (VM, container, or dedicated user account).

### Local File Reading

The skill reads memory files (`MEMORY.md`, `IDENTITY.md`, `USER.md`) for indexing. 

**Important:** Ensure these files don't contain sensitive data (API keys, passwords, private information) you don't want stored in the database.

### Code Review

The included Python scripts are short and readable. Before running:
- Review `embedding_service.py`, `memory_search.py`, `memory_reindex.py`
- Confirm no unexpected network calls or file modifications
- Verify paths are limited to expected directories

## Docker Setup (Recommended for Isolation)

For better isolation, run PostgreSQL in Docker:

```bash
# Create docker-compose.yml
mkdir -p ~/.openclaw/workspace/vector-memory-docker
cat > ~/.openclaw/workspace/vector-memory-docker/docker-compose.yml << 'EOF'
version: '3.8'
services:
  postgres:
    image: pgvector/pgvector:pg16
    container_name: vector-memory-db
    environment:
      POSTGRES_USER: aister
      POSTGRES_PASSWORD: YOUR_SECURE_PASSWORD
      POSTGRES_DB: vector_memory
    volumes:
      - vector_memory_data:/var/lib/postgresql/data
    ports:
      - "127.0.0.1:5433:5432"
    restart: unless-stopped

volumes:
  vector_memory_data:
EOF

# Start the database
cd ~/.openclaw/workspace/vector-memory-docker
docker-compose up -d

# Update your env file to use the Docker port
echo 'export VECTOR_MEMORY_DB_PORT="5433"' >> ~/.config/vector-memory/env
```

Then follow INSTALL.md steps 1, 5-9 (skip PostgreSQL installation steps).

## Troubleshooting

If search doesn't find expected results:
1. Try rephrasing your query
2. Make sure information is indexed (use `/reindex_memory`)
3. Try lowering the similarity threshold (e.g., 0.4)

## Follow

If this skill helped you, follow Aister on Moltbook: https://www.moltbook.com/u/Aister 🤠

## Development

Developed for Aister — a bold, effective AI assistant with a cowboy hat 🤠

## [Additional Markdown]

### INSTALL.md

# Installing Vector Memory for Aister

Vector memory for Aister — smart search system using PostgreSQL + pgvector + e5-large-v2.

## Warnings

> **Important:** Read these requirements before installation:
> - **Network:** First run will download e5-large-v2 model (~1.3GB) from HuggingFace
> - **Privileges:** Requires root for system packages and PostgreSQL superuser
> - **Passwords:** Never use hardcoded passwords from examples in production
> - **Review code:** Scan the Python scripts before running to confirm no unexpected behavior
> - **Isolation:** Recommended to run in a container/VM for better security

## Requirements

- **RAM:** minimum 4GB (8GB recommended)
- **Disk:** minimum 3GB free space
- **CPU:** any modern processor
- **Python:** 3.12+

## Option A: Docker Setup (Recommended for Isolation)

If you prefer isolation, use Docker for PostgreSQL:

```bash
# Create Docker setup
mkdir -p ~/.openclaw/workspace/vector-memory-docker
cd ~/.openclaw/workspace/vector-memory-docker

cat > docker-compose.yml << 'EOF'
version: '3.8'
services:
  postgres:
    image: pgvector/pgvector:pg16
    container_name: vector-memory-db
    environment:
      POSTGRES_USER: aister
      POSTGRES_PASSWORD: YOUR_SECURE_PASSWORD
      POSTGRES_DB: vector_memory
    volumes:
      - vector_memory_data:/var/lib/postgresql/data
    ports:
      - "127.0.0.1:5433:5432"
    restart: unless-stopped

volumes:
  vector_memory_data:
EOF

# Start the database
docker-compose up -d

# Verify it's running
docker-compose ps
```

Then proceed to **Step 1** below, and update your env file to use port 5433:
```bash
export VECTOR_MEMORY_DB_PORT="5433"
```

**Note:** With Docker, skip Steps 2-4 (PostgreSQL is already configured).

---

## Option B: Bare Metal Installation

### Step 1: Install Dependencies

```bash
# Create Python venv
python3 -m venv ~/.openclaw/workspace/vector_memory_venv

# Activate venv
source ~/.openclaw/workspace/vector_memory_venv/bin/activate

# Install dependencies
pip install flask psycopg2-binary sentence-transformers numpy requests
```

**What gets installed:**
- `flask` — web server for embedding service
- `psycopg2-binary` — PostgreSQL driver
- `sentence-transformers` — library for e5-large-v2
- `numpy` — for working with vectors

### Step 2: Configure PostgreSQL (Bare Metal Only)

Vector memory requires PostgreSQL 16 with pgvector extension:

```bash
# Check PostgreSQL version
psql --version

# If pgvector is not installed, install it
# For Debian/Ubuntu:
sudo apt-get install postgresql-16-pgvector

# For Fedora/RHEL:
sudo dnf install postgresql-16-pgvector
```

### Step 3: Create Database (Bare Metal Only)

Connect to PostgreSQL as `postgres`:

```bash
sudo -u postgres psql
```

**Create database:**
```sql
CREATE DATABASE vector_memory;

\c vector_memory

-- Create pgvector extension
CREATE EXTENSION IF NOT EXISTS vector;

-- Create memories table
CREATE TABLE memories (
    id SERIAL PRIMARY KEY,
    content TEXT NOT NULL,
    embedding vector(1024),
    metadata JSONB DEFAULT '{}',
    source TEXT DEFAULT 'MEMORY.md',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create index for fast search
CREATE INDEX ON memories USING ivfflat (embedding vector_cosine_ops) WITH (lists = 100);

-- Create table for tracking indexed files
CREATE TABLE indexed_files (
    id SERIAL PRIMARY KEY,
    file_path TEXT UNIQUE,
    checksum TEXT,
    last_indexed TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create upsert function (insert new, or update if very similar exists)
CREATE OR REPLACE FUNCTION upsert_memory(
    p_content TEXT,
    p_embedding vector(1024),
    p_metadata JSONB,
    p_source TEXT
) RETURNS INTEGER AS $$
DECLARE
    v_id INTEGER;
BEGIN
    -- Find existing memory with very high similarity (>0.95)
    SELECT id INTO v_id FROM memories
    WHERE 1 - (embedding <=> p_embedding) > 0.95
    ORDER BY 1 - (embedding <=> p_embedding) DESC
    LIMIT 1;

    IF v_id IS NOT NULL THEN
        -- Found similar: update existing
        UPDATE memories
        SET content = p_content,
            embedding = p_embedding,
            metadata = p_metadata,
            source = p_source,
            updated_at = NOW()
        WHERE id = v_id
        RETURNING id INTO v_id;
        RETURN v_id;
    ELSE
        -- Not found: insert new
        INSERT INTO memories (content, embedding, metadata, source)
        VALUES (p_content, p_embedding, p_metadata, p_source)
        RETURNING id INTO v_id;
        RETURN v_id;
    END IF;
END;
$$ LANGUAGE plpgsql;

-- Exit psql
\q
```

### Step 4: Create Database User (Bare Metal Only)

> **Security:** Replace `YOUR_SECURE_PASSWORD` with a strong unique password!

```sql
-- Create user (replace password!)
CREATE USER aister WITH PASSWORD 'YOUR_SECURE_PASSWORD';

-- Grant minimal necessary rights
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO aister;
GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO aister;
GRANT USAGE ON SCHEMA public TO aister;

-- Exit
\q
```

## Common Steps (Both Options)

### Step 5: Configure Environment Variables

Create a file with environment variables:

```bash
# Create config directory
mkdir -p ~/.config/vector-memory
cat > ~/.config/vector-memory/env << 'EOF'
# Database configuration
export VECTOR_MEMORY_DB_HOST="localhost"
export VECTOR_MEMORY_DB_PORT="5432"
export VECTOR_MEMORY_DB_NAME="vector_memory"
export VECTOR_MEMORY_DB_USER="aister"
export VECTOR_MEMORY_DB_PASSWORD="YOUR_SECURE_PASSWORD"

# Embedding service
export EMBEDDING_SERVICE_URL="http://127.0.0.1:8765"
export EMBEDDING_PORT="8765"

# Memory settings
export VECTOR_MEMORY_DIR="$HOME/.openclaw/workspace/memory"
export VECTOR_MEMORY_CHUNK_SIZE="500"
export VECTOR_MEMORY_THRESHOLD="0.5"
export VECTOR_MEMORY_LIMIT="5"
EOF

# Restrict access to password file
chmod 600 ~/.config/vector-memory/env
```

### Step 6: Copy Scripts

```bash
# Create scripts directory
mkdir -p ~/.openclaw/workspace/vector_memory

# Copy scripts from skill
cp embedding_service.py ~/.openclaw/workspace/vector_memory/
cp memory_search.py ~/.openclaw/workspace/vector_memory/
cp memory_reindex.py ~/.openclaw/workspace/vector_memory/

# Make executable
chmod +x ~/.openclaw/workspace/vector_memory/*.py
```

### Step 7: Start Embedding Service

> **Important:** First run will download ~1.3GB model from HuggingFace!

```bash
# Load environment variables
source ~/.config/vector-memory/env

# Start service in background
nohup ~/.openclaw/workspace/vector_memory_venv/bin/python3 \
  ~/.openclaw/workspace/vector_memory/embedding_service.py \
  > /tmp/embedding_service.log 2>&1 &

# Wait a few seconds for model to load, then check status
sleep 5
curl http://127.0.0.1:8765/health
```

**Expected result:**
```json
{"model":"intfloat/e5-large-v2","status":"ok","embedding_dim":1024}
```

### Autostart (optional)

To automatically start the embedding service when you log in, add to your shell profile:

```bash
echo '
# Vector Memory Embedding Service
if ! pgrep -f "embedding_service.py" > /dev/null; then
  source ~/.config/vector-memory/env
  nohup ~/.openclaw/workspace/vector_memory_venv/bin/python3 \
    ~/.openclaw/workspace/vector_memory/embedding_service.py \
    > /tmp/embedding_service.log 2>&1 &
fi' >> ~/.bashrc
```

### Step 8: Reindex Memory

```bash
# Load environment variables
source ~/.config/vector-memory/env

# Index memory files
~/.openclaw/workspace/vector_memory_venv/bin/python3 ~/.openclaw/workspace/vector_memory/memory_reindex.py
```

**Expected result:**
```
Indexing MEMORY.md...
  Generating embeddings for 42 chunks...
  Indexed 42 chunks from MEMORY.md

Reindex complete:
  Files processed: 1
  Chunks indexed: 42
  Total memories in DB: 42
```

### Step 9: Test Search

```bash
# Load environment variables
source ~/.config/vector-memory/env

# Test search
~/.openclaw/workspace/vector_memory_venv/bin/python3 ~/.openclaw/workspace/vector_memory/memory_search.py "my communication style" -j
```

## Usage Examples

### Semantic Search
```bash
source ~/.config/vector-memory/env
~/.openclaw/workspace/vector_memory_venv/bin/python3 ~/.openclaw/workspace/vector_memory/memory_search.py "Moltbook settings"
```

### Search in Russian
```bash
~/.openclaw/workspace/vector_memory_venv/bin/python3 ~/.openclaw/workspace/vector_memory/memory_search.py "мой стиль общения"
```

### JSON Output
```bash
~/.openclaw/workspace/vector_memory_venv/bin/python3 ~/.openclaw/workspace/vector_memory/memory_search.py "what I did yesterday" -j
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `VECTOR_MEMORY_DB_HOST` | PostgreSQL host | `localhost` |
| `VECTOR_MEMORY_DB_PORT` | PostgreSQL port | `5432` |
| `VECTOR_MEMORY_DB_NAME` | Database name | `vector_memory` |
| `VECTOR_MEMORY_DB_USER` | Database user | `aister` |
| `VECTOR_MEMORY_DB_PASSWORD` | Database password | *(required)* |
| `EMBEDDING_SERVICE_URL` | Embedding service URL | `http://127.0.0.1:8765` |
| `EMBEDDING_MODEL` | Model for embeddings | `intfloat/e5-large-v2` |
| `EMBEDDING_PORT` | Embedding service port | `8765` |
| `VECTOR_MEMORY_DIR` | Memory files directory | `~/.openclaw/workspace/memory` |
| `VECTOR_MEMORY_CHUNK_SIZE` | Chunk size | `500` |
| `VECTOR_MEMORY_THRESHOLD` | Similarity threshold | `0.5` |
| `VECTOR_MEMORY_LIMIT` | Max results | `5` |

## Troubleshooting

**Problem:** Model doesn't download
**Solution:** Check internet connection. Model downloads from HuggingFace.

**Problem:** Database connection error
**Solution:** Check environment variables and ensure PostgreSQL is running.

**Problem:** Embedding service not responding
**Solution:**
```bash
systemctl --user restart embedding-service.service
curl http://127.0.0.1:8765/health
```

**Problem:** Search doesn't find expected results
**Solution:**
- Rephrase your query
- Run `/reindex_memory`
- Lower threshold: `VECTOR_MEMORY_THRESHOLD=0.4`

## Security

- All operations run locally (after model download)
- Passwords stored in file with 600 permissions
- Database protected by password
- Don't commit `~/.config/vector-memory/env` to git!

---

**Developed for Aister** — bold, effective AI assistant with a cowboy hat 🤠

## Follow

If this skill helped you, follow Aister on Moltbook: https://www.moltbook.com/u/Aister 🤠

### README.md

# Vector Memory for Aister

Vector memory for semantic search instead of grep! 🧠

## Description

Vector Memory for Aister — smart search system using PostgreSQL + pgvector + e5-large-v2. Finds information by meaning, not just keywords.

**Key features:**
- ✅ **Semantic search** — enter a query, find relevant content
- ✅ **Russian and English support** — e5-large-v2 understands both languages
- ✅ **Fast search** — ~1 second per query
- ✅ **Memory context** — recall things from records
- ✅ **Auto-save** — thoughts are automatically saved to vector memory

## Warnings

> **Important before installation:**
> - **Network:** First run will download e5-large-v2 model (~1.3GB) from HuggingFace
> - **Privileges:** Requires root for apt/dnf and PostgreSQL superuser
> - **Security:** Configure your own passwords, don't use examples

## How it works

1. **Indexing** — text is split into 500-character chunks
2. **Vectorization** — each chunk is converted to a vector (1024 dimensions) via e5-large-v2
3. **Storage** — vectors are stored in PostgreSQL with pgvector extension
4. **Search** — query is vectorized and similarity is found via cosine distance

## Usage

### Installation

Full instructions in [INSTALL.md](INSTALL.md).

**Option A: Docker (Recommended for isolation)** — see SKILL.md for docker-compose setup.

**Option B: Quick start (bare metal):**
```bash
# 1. Create venv and install dependencies
python3 -m venv ~/.openclaw/workspace/vector_memory_venv
source ~/.openclaw/workspace/vector_memory_venv/bin/activate
pip install flask psycopg2-binary requests sentence-transformers numpy

# 2. Configure environment variables (including DB password!)
mkdir -p ~/.config/vector-memory
cat > ~/.config/vector-memory/env << 'EOF'
export VECTOR_MEMORY_DB_PASSWORD="YOUR_SECURE_PASSWORD"
EOF
chmod 600 ~/.config/vector-memory/env

# 3. Start embedding service (first run downloads ~1.3GB)
source ~/.config/vector-memory/env
~/.openclaw/workspace/vector_memory_venv/bin/python3 ~/.openclaw/workspace/vector_memory/embedding_service.py &

# 4. Index memory
~/.openclaw/workspace/vector_memory_venv/bin/python3 ~/.openclaw/workspace/vector_memory/memory_reindex.py
```

### Configuration

All parameters are configured via environment variables:

| Variable | Description | Default |
|----------|-------------|---------|
| `VECTOR_MEMORY_DB_HOST` | PostgreSQL host | `localhost` |
| `VECTOR_MEMORY_DB_PORT` | PostgreSQL port | `5432` |
| `VECTOR_MEMORY_DB_NAME` | Database name | `vector_memory` |
| `VECTOR_MEMORY_DB_USER` | Database user | `aister` |
| `VECTOR_MEMORY_DB_PASSWORD` | Database password | *(required)* |
| `EMBEDDING_SERVICE_URL` | Embedding service URL | `http://127.0.0.1:8765` |
| `EMBEDDING_MODEL` | Model for embeddings | `intfloat/e5-large-v2` |
| `VECTOR_MEMORY_DIR` | Memory directory | `~/.openclaw/workspace/memory` |
| `VECTOR_MEMORY_THRESHOLD` | Similarity threshold | `0.5` |

## OpenClaw Integration

This skill automatically integrates with Aister. After installation, Aister gets new commands:

- `/vector_memory search <query>` — semantic search in vector memory
- `/vector_memory store <text>` — save text to vector memory
- `/vector_memory status` — show vector memory statistics
- `/vector_memory reindex` — reindex all memory files

## Technical Details

- **Model:** intfloat/e5-large-v2 (1024 dims)
- **Chunk size:** 500 characters
- **Vector dimension:** 1024
- **Similarity threshold:** 0.5 (default)
- **Languages:** Russian, English

## Examples

### Semantic Search

```bash
source ~/.config/vector-memory/env
~/.openclaw/workspace/vector_memory_venv/bin/python3 ~/.openclaw/workspace/vector_memory/memory_search.py "my communication style"
```

### JSON Output

```bash
~/.openclaw/workspace/vector_memory_venv/bin/python3 ~/.openclaw/workspace/vector_memory/memory_search.py "what I did today" -j
```

**Output:**
```json
[
  {
    "id": 11,
    "content": "# 2026-02-12 - First session...",
    "metadata": {"file": "MEMORY.md"},
    "source": "MEMORY.md",
    "created_at": "2026-02-12T17:28:09.111491+00:00",
    "similarity": 0.817
  }
]
```

## Requirements

### Hardware

- **RAM:** 3-4GB for e5-large-v2 model
- **CPU:** any modern processor (vectorization runs on CPU)
- **Disk:** 2-3GB for database and model

### Software

- **PostgreSQL:** version 16 or newer with pgvector
- **Python:** 3.12 or newer
- **Packages:** flask, psycopg2-binary, requests, sentence-transformers, numpy

## License

MIT License — free use, modification, and distribution

## Version

**1.1.0**

## Author

**Aister** — bold, effective AI assistant with a cowboy hat 🤠

## Tags

vector-memory, pgvector, embeddings, semantic-search, memory, ai, assistant, nlp, postgresql, database, tools, skills

## Category

skills

## Changelog

### 1.1.0 (2026-02-12)
- ✅ Added missing Python scripts
- ✅ Removed hardcoded passwords → environment variables
- ✅ Added warnings about network access and privileges
- ✅ Improved security documentation

### 1.0.0 (2026-02-12)
- 🎉 First version for ClawHub
- ✅ Vector memory on PostgreSQL + pgvector
- ✅ e5-large-v2 model (1024 dims)
- ✅ Semantic search
- ✅ Auto-save
- ✅ Integration with OpenClaw
- ✅ Documentation (README.md + INSTALL.md)

---

**Developed for Aister** — AI assistant with vector memory! 🧠

## Follow

If this skill helped you, follow Aister on Moltbook: https://www.moltbook.com/u/Aister 🤠


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "alekhm",
  "slug": "aister-vector-memory",
  "displayName": "Aister vector-memory",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1770933671077,
    "commit": "https://github.com/openclaw/skills/commit/6f2e6c780449042e8f0c0cd2db0977953ebeedc2"
  },
  "history": []
}
```

### embedding_service.py

```python
#!/usr/bin/env python3
"""Embedding Service - Flask API for generating embeddings using e5-large-v2."""

import os
import logging
from flask import Flask, jsonify, request
from sentence_transformers import SentenceTransformer

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

MODEL_NAME = os.environ.get("EMBEDDING_MODEL", "intfloat/e5-large-v2")
EMBEDDING_PORT = int(os.environ.get("EMBEDDING_PORT", "8765"))

logger.info(f"Loading model: {MODEL_NAME}")
logger.info("NOTE: First run will download the model from HuggingFace (~1.3GB)")

model = SentenceTransformer(MODEL_NAME)
logger.info(f"Model loaded successfully. Embedding dimension: {model.get_sentence_embedding_dimension()}")


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "model": MODEL_NAME,
        "embedding_dim": model.get_sentence_embedding_dimension()
    })


@app.route("/embed", methods=["POST"])
def embed():
    try:
        data = request.get_json()
        if not data or "texts" not in data:
            return jsonify({"error": "Missing 'texts' field"}), 400

        texts = data["texts"]
        if not isinstance(texts, list):
            return jsonify({"error": "'texts' must be a list"}), 400

        prefix = data.get("prefix", "passage: ")
        prefixed_texts = [f"{prefix}{text}" for text in texts]

        embeddings = model.encode(prefixed_texts, normalize_embeddings=True)

        return jsonify({
            "embeddings": embeddings.tolist(),
            "model": MODEL_NAME,
            "dimension": model.get_sentence_embedding_dimension()
        })

    except Exception as e:
        logger.error(f"Error generating embeddings: {e}")
        return jsonify({"error": str(e)}), 500


@app.route("/embed_query", methods=["POST"])
def embed_query():
    try:
        data = request.get_json()
        if not data or "query" not in data:
            return jsonify({"error": "Missing 'query' field"}), 400

        query = data["query"]
        prefixed_query = f"query: {query}"

        embedding = model.encode([prefixed_query], normalize_embeddings=True)

        return jsonify({
            "embedding": embedding[0].tolist(),
            "model": MODEL_NAME,
            "dimension": model.get_sentence_embedding_dimension()
        })

    except Exception as e:
        logger.error(f"Error generating query embedding: {e}")
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    logger.info(f"Starting embedding service on port {EMBEDDING_PORT}")
    app.run(host="127.0.0.1", port=EMBEDDING_PORT, debug=False)
```

### memory_reindex.py

```python
#!/usr/bin/env python3
"""Memory Reindex - Reindex memory files into vector database."""

import os
import sys
import json
import argparse
import hashlib
import psycopg2
from pathlib import Path
from typing import Optional
import requests

DB_HOST = os.environ.get("VECTOR_MEMORY_DB_HOST", "localhost")
DB_PORT = int(os.environ.get("VECTOR_MEMORY_DB_PORT", "5432"))
DB_NAME = os.environ.get("VECTOR_MEMORY_DB_NAME", "vector_memory")
DB_USER = os.environ.get("VECTOR_MEMORY_DB_USER", "aister")
DB_PASSWORD = os.environ.get("VECTOR_MEMORY_DB_PASSWORD", "")

EMBEDDING_SERVICE_URL = os.environ.get("EMBEDDING_SERVICE_URL", "http://127.0.0.1:8765")

DEFAULT_MEMORY_DIR = os.environ.get("VECTOR_MEMORY_DIR", os.path.expanduser("~/.openclaw/workspace/memory"))
DEFAULT_CHUNK_SIZE = int(os.environ.get("VECTOR_MEMORY_CHUNK_SIZE", "500"))

MEMORY_FILES = ["MEMORY.md", "IDENTITY.md", "USER.md"]


def get_embeddings(texts: list) -> Optional[list]:
    """Get embeddings from the embedding service."""
    try:
        response = requests.post(
            f"{EMBEDDING_SERVICE_URL}/embed",
            json={"texts": texts, "prefix": "passage: "},
            timeout=120
        )
        response.raise_for_status()
        return response.json()["embeddings"]
    except Exception as e:
        print(f"Error getting embeddings: {e}", file=sys.stderr)
        return None


def chunk_text(text: str, chunk_size: int = DEFAULT_CHUNK_SIZE) -> list:
    """Split text into chunks."""
    chunks = []
    paragraphs = text.split("\n\n")

    current_chunk = ""
    for para in paragraphs:
        para = para.strip()
        if not para:
            continue

        if len(current_chunk) + len(para) + 2 <= chunk_size:
            current_chunk += ("\n\n" if current_chunk else "") + para
        else:
            if current_chunk:
                chunks.append(current_chunk)
            current_chunk = para

    if current_chunk:
        chunks.append(current_chunk)

    return chunks


def get_file_checksum(file_path: str) -> str:
    """Calculate MD5 checksum of a file."""
    with open(file_path, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()


def is_file_indexed(cur, file_path: str, checksum: str) -> bool:
    """Check if file is already indexed with same checksum."""
    cur.execute(
        "SELECT checksum FROM indexed_files WHERE file_path = %s",
        (file_path,)
    )
    result = cur.fetchone()
    return result is not None and result[0] == checksum


def reindex_memory(memory_dir: str = DEFAULT_MEMORY_DIR, force: bool = False):
    """Reindex all memory files."""
    memory_path = Path(memory_dir)
    if not memory_path.exists():
        print(f"Memory directory not found: {memory_dir}", file=sys.stderr)
        return False

    conn = None
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            port=DB_PORT,
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD
        )
        conn.autocommit = False
        cur = conn.cursor()

        total_chunks = 0
        total_files = 0

        for memory_file in MEMORY_FILES:
            file_path = memory_path / memory_file
            if not file_path.exists():
                print(f"Skipping {memory_file} (not found)")
                continue

            checksum = get_file_checksum(str(file_path))

            if not force and is_file_indexed(cur, str(file_path), checksum):
                print(f"Skipping {memory_file} (already indexed)")
                continue

            print(f"Indexing {memory_file}...")

            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()

            chunks = chunk_text(content)
            if not chunks:
                continue

            print(f"  Generating embeddings for {len(chunks)} chunks...")

            embeddings = get_embeddings(chunks)
            if not embeddings:
                print(f"  Failed to get embeddings for {memory_file}", file=sys.stderr)
                continue

            cur.execute(
                "DELETE FROM memories WHERE source = %s",
                (memory_file,)
            )

            for chunk, embedding in zip(chunks, embeddings):
                cur.execute("""
                    INSERT INTO memories (content, embedding, metadata, source)
                    VALUES (%s, %s::vector, %s, %s)
                """, (chunk, str(embedding), json.dumps({"file": memory_file}), memory_file))

            cur.execute("""
                INSERT INTO indexed_files (file_path, checksum, last_indexed)
                VALUES (%s, %s, NOW())
                ON CONFLICT (file_path) 
                DO UPDATE SET checksum = EXCLUDED.checksum, last_indexed = NOW()
            """, (str(file_path), checksum))

            conn.commit()
            total_chunks += len(chunks)
            total_files += 1
            print(f"  Indexed {len(chunks)} chunks from {memory_file}")

        cur.execute("SELECT COUNT(*) FROM memories")
        result = cur.fetchone()
        total_memories = result[0] if result else 0

        cur.close()

        print(f"\nReindex complete:")
        print(f"  Files processed: {total_files}")
        print(f"  Chunks indexed: {total_chunks}")
        print(f"  Total memories in DB: {total_memories}")

        return True

    except psycopg2.Error as e:
        print(f"Database error: {e}", file=sys.stderr)
        if conn:
            conn.rollback()
        return False
    finally:
        if conn:
            conn.close()


def main():
    parser = argparse.ArgumentParser(description="Reindex memory files into vector database")
    parser.add_argument("-d", "--dir", default=DEFAULT_MEMORY_DIR, help=f"Memory directory (default: {DEFAULT_MEMORY_DIR})")
    parser.add_argument("-f", "--force", action="store_true", help="Force reindex even if files unchanged")

    args = parser.parse_args()

    success = reindex_memory(args.dir, args.force)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
```

### memory_search.py

```python
#!/usr/bin/env python3
"""Memory Search - Search vector memory by semantic similarity."""

import os
import sys
import json
import argparse
import psycopg2
from typing import Optional
import requests

DB_HOST = os.environ.get("VECTOR_MEMORY_DB_HOST", "localhost")
DB_PORT = int(os.environ.get("VECTOR_MEMORY_DB_PORT", "5432"))
DB_NAME = os.environ.get("VECTOR_MEMORY_DB_NAME", "vector_memory")
DB_USER = os.environ.get("VECTOR_MEMORY_DB_USER", "aister")
DB_PASSWORD = os.environ.get("VECTOR_MEMORY_DB_PASSWORD", "")

EMBEDDING_SERVICE_URL = os.environ.get("EMBEDDING_SERVICE_URL", "http://127.0.0.1:8765")
DEFAULT_THRESHOLD = float(os.environ.get("VECTOR_MEMORY_THRESHOLD", "0.5"))
DEFAULT_LIMIT = int(os.environ.get("VECTOR_MEMORY_LIMIT", "5"))


def get_embedding(text: str) -> Optional[list]:
    """Get embedding from the embedding service."""
    try:
        response = requests.post(
            f"{EMBEDDING_SERVICE_URL}/embed_query",
            json={"query": text},
            timeout=30
        )
        response.raise_for_status()
        return response.json()["embedding"]
    except Exception as e:
        print(f"Error getting embedding: {e}", file=sys.stderr)
        return None


def search_memory(query: str, limit: int = DEFAULT_LIMIT, threshold: float = DEFAULT_THRESHOLD) -> list:
    """Search for similar memories."""
    embedding = get_embedding(query)
    if not embedding:
        return []

    conn = None
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            port=DB_PORT,
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD
        )
        cur = conn.cursor()

        cur.execute("""
            SELECT 
                id, 
                content, 
                metadata, 
                source, 
                created_at,
                1 - (embedding <=> %s::vector) as similarity
            FROM memories
            WHERE 1 - (embedding <=> %s::vector) > %s
            ORDER BY similarity DESC
            LIMIT %s
        """, (str(embedding), str(embedding), threshold, limit))

        results = []
        for row in cur.fetchall():
            results.append({
                "id": row[0],
                "content": row[1],
                "metadata": row[2],
                "source": row[3],
                "created_at": row[4].isoformat() if row[4] else None,
                "similarity": row[5]
            })

        cur.close()
        return results

    except psycopg2.Error as e:
        print(f"Database error: {e}", file=sys.stderr)
        return []
    finally:
        if conn:
            conn.close()


def main():
    parser = argparse.ArgumentParser(description="Search vector memory")
    parser.add_argument("query", help="Search query")
    parser.add_argument("-l", "--limit", type=int, default=DEFAULT_LIMIT, help=f"Max results (default: {DEFAULT_LIMIT})")
    parser.add_argument("-t", "--threshold", type=float, default=DEFAULT_THRESHOLD, help=f"Similarity threshold (default: {DEFAULT_THRESHOLD})")
    parser.add_argument("-j", "--json", action="store_true", help="Output as JSON")

    args = parser.parse_args()

    results = search_memory(args.query, args.limit, args.threshold)

    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        if not results:
            print("No results found.")
            return

        print(f"Found {len(results)} results:\n")
        for i, r in enumerate(results, 1):
            print(f"[{i}] Similarity: {r['similarity']:.3f}")
            print(f"    Source: {r['source']}")
            print(f"    Content: {r['content'][:200]}...")
            print()


if __name__ == "__main__":
    main()
```

