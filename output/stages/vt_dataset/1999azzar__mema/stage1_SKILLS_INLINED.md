---
name: mema
description: Mema's personal brain - SQLite metadata index for documents and Redis short-term context buffer. Use for organizing workspace knowledge paths and managing ephemeral session state.
metadata: {"openclaw":{"requires":{"bins":["python3"],"env":["REDIS_HOST","REDIS_PORT"]},"install":[{"id":"pip-deps","kind":"exec","command":"pip install -r requirements.txt"}]}}
---
# Mema Brain (Centralized Memory)

Standardized memory system providing a Metadata Index (SQLite) and Short-Term Context (Redis).

## Core Components

### 1. Document Index (SQLite)
- **Primary Path:** `~/.openclaw/memory/main.sqlite`
- **Capability:** Stores file paths, titles, and tags. 
- **Note:** This is a **Metadata Index only**. It does not ingest or provide full-text search of file contents.

### 2. Short-Term Memory (Redis)
- **Key Prefix:** `mema:mental:*`
- **Purpose:** Ephemeral state management and cross-session context passing.
- **TTL:** Default 6 hours (21600 seconds).

## Core Workflows

### Indexing Knowledge
Record a file's location and tags in the local database.
- **Usage**: `python3 $WORKSPACE/skills/mema/scripts/mema.py index <path> [--tag <tag>]`

### Searching Index
List indexed paths filtered by tag or recency.
- **Usage**: `python3 $WORKSPACE/skills/mema/scripts/mema.py list [--tag <tag>]`

### Mental State (Redis)
Manage key-value pairs in the `mema:mental` namespace.
- **Set**: `python3 $WORKSPACE/skills/mema/scripts/mema.py mental set <key> <value> [--ttl N]`
- **Get**: `python3 $WORKSPACE/skills/mema/scripts/mema.py mental get <key>`

## Setup
1. Copy `env.example.txt` to `.env`.
2. Configure `REDIS_HOST` and `REDIS_PORT` (defaults: localhost:6379).
3. Initialize the SQLite schema:
   `python3 $WORKSPACE/skills/mema/scripts/mema.py init`

## Reliability & Security
- **Data Privacy**: All data is stored locally.
- **Network Safety**: Only point `REDIS_HOST` to trusted instances.
- **Path Isolation**: Database operations are confined to the `~/.openclaw/memory` directory.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "1999azzar",
  "slug": "mema",
  "displayName": "Mema Brain",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1771266880950,
    "commit": "https://github.com/openclaw/skills/commit/2ce97bacb8bcf920072cfa5f32910dc56827254d"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770939637946,
      "commit": "https://github.com/openclaw/skills/commit/a747b6a3506c29853c0653ac18de1895fc11529a"
    }
  ]
}
```

### assets/schema.sql

```sql
-- Mema Brain Schema

-- Documents (Long-term Memory)
CREATE TABLE IF NOT EXISTS documents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    document_id TEXT UNIQUE NOT NULL,
    path TEXT NOT NULL,
    title TEXT,
    tag TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_tag ON documents(tag);
CREATE INDEX IF NOT EXISTS idx_updated ON documents(updated_at);
CREATE INDEX IF NOT EXISTS idx_document_id ON documents(document_id);

-- Skills Tracking
CREATE TABLE IF NOT EXISTS skills (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    skill_id TEXT UNIQUE NOT NULL,
    skill_name TEXT NOT NULL,
    tag TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    error_count INTEGER DEFAULT 0,
    last_error_at DATETIME,
    success_count INTEGER DEFAULT 0,
    last_success_at DATETIME,
    last_use_at DATETIME,
    usage_count INTEGER DEFAULT 0
);
```

### env.example.txt

```text
REDIS_HOST=localhost
REDIS_PORT=6379
# DB_PATH=~/.openclaw/memory/main.sqlite
```

### requirements.txt

```text
redis>=5.0.0
```

### scripts/mema.py

```python
#!/usr/bin/env python3
import sqlite3
import redis
import argparse
import os
import sys
import hashlib
import datetime
from pathlib import Path

# Config
DB_PATH = os.path.expanduser("~/.openclaw/memory/main.sqlite")
SCHEMA_PATH = os.path.join(os.path.dirname(__file__), "../assets/schema.sql")
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
REDIS_PREFIX = "mema:mental"

def get_db():
    Path(DB_PATH).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    with open(SCHEMA_PATH, 'r') as f:
        conn.executescript(f.read())
    conn.commit()
    print(f"✓ Database initialized at {DB_PATH}")

def index_doc(path, title=None, tag=None):
    if not path:
        print("Error: Path required")
        sys.exit(1)
    
    doc_id = hashlib.sha256(path.encode()).hexdigest()[:16]
    title = title or os.path.basename(path)
    
    conn = get_db()
    conn.execute("""
        INSERT INTO documents (document_id, path, title, tag, updated_at)
        VALUES (?, ?, ?, ?, datetime('now'))
        ON CONFLICT(document_id) DO UPDATE SET
            path=excluded.path, title=excluded.title, 
            tag=excluded.tag, updated_at=datetime('now')
    """, (doc_id, path, title, tag))
    conn.commit()
    print(f"✓ Indexed: {title} ({doc_id})")

def list_docs(tag=None, since=None):
    query = "SELECT document_id, title, tag, updated_at FROM documents WHERE 1=1"
    params = []
    if tag:
        query += " AND tag LIKE ?"
        params.append(f"%{tag}%")
    if since:
        query += " AND updated_at >= ?"
        params.append(since)
    
    query += " ORDER BY updated_at DESC"
    
    conn = get_db()
    cursor = conn.execute(query, params)
    for row in cursor:
        print(f"[{row['updated_at']}] {row['title']} ({row['tag'] or 'no-tag'}) - ID: {row['document_id']}")

def mental_op(action, key=None, value=None, ttl=21600):
    r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)
    
    if action == "set":
        if not key:
            print("Error: key is required for 'set' action", file=sys.stderr)
            return False
        if value is None:
            print("Error: value is required for 'set' action", file=sys.stderr)
            return False
        full_key = f"{REDIS_PREFIX}:{key}"
        r.set(full_key, value, ex=ttl)
        print(f"✓ Set {key} (TTL: {ttl}s)")
        return True
    elif action == "get":
        if not key:
            print("Error: key is required for 'get' action", file=sys.stderr)
            return False
        full_key = f"{REDIS_PREFIX}:{key}"
        val = r.get(full_key)
        print(val if val else "(nil)")
        return True
    elif action == "list":
        for k in r.scan_iter(match=f"{REDIS_PREFIX}:*"):
            print(k.replace(f"{REDIS_PREFIX}:", ""))
        return True
    elif action == "clear":
        if key:
            full_key = f"{REDIS_PREFIX}:{key}"
            r.delete(full_key)
            print(f"✓ Cleared {key}")
        else:
            keys_to_delete = list(r.scan_iter(match=f"{REDIS_PREFIX}:*"))
            if keys_to_delete:
                r.delete(*keys_to_delete)
            print("✓ Cleared all mental state")
        return True
    return False

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Mema Brain v2")
    subparsers = parser.add_subparsers(dest="command")
    
    # Init
    subparsers.add_parser("init")
    
    # Index
    p_idx = subparsers.add_parser("index")
    p_idx.add_argument("path")
    p_idx.add_argument("--title")
    p_idx.add_argument("--tag")
    
    # List
    p_list = subparsers.add_parser("list")
    p_list.add_argument("--tag")
    p_list.add_argument("--since")
    
    # Mental
    p_mental = subparsers.add_parser("mental")
    p_mental.add_argument("action", choices=["set", "get", "list", "clear"])
    p_mental.add_argument("key", nargs="?")
    p_mental.add_argument("value", nargs="?")
    p_mental.add_argument("--ttl", type=int, default=21600)

    args = parser.parse_args()
    
    try:
        if args.command == "init":
            init_db()
        elif args.command == "index":
            index_doc(args.path, args.title, args.tag)
        elif args.command == "list":
            list_docs(args.tag, args.since)
        elif args.command == "mental":
            # Fix args for mental
            if args.action in ["set", "get", "clear"]:
                # If args.key is actually action arg (argparse weirdness with subparsers)
                if not args.key and len(sys.argv) > 3:
                     args.key = sys.argv[3]
                if args.action == "set" and not args.value and len(sys.argv) > 4:
                     args.value = " ".join(sys.argv[4:])
            
            success = mental_op(args.action, args.key, args.value, args.ttl)
            if not success:
                sys.exit(1)
        else:
            parser.print_help()
    except redis.RedisError as e:
        print(f"Redis Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
```

