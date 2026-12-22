---
name: agent-memory
description: Full AI agent memory stack — Mem0 unified memory engine with vector search (Qdrant) and knowledge graph (Neo4j), plus SQLite for structured data. Complete setup script and tools. Give your OpenClaw agent a real brain with semantic recall, entity relationships, and structured storage.
homepage: https://www.agxntsix.ai
license: MIT
compatibility: Python 3.10+, Docker (Qdrant + Neo4j), OpenRouter API key
metadata: {"openclaw": {"emoji": "\ud83e\udde0", "requires": {"env": ["OPENROUTER_API_KEY"]}, "primaryEnv": "OPENROUTER_API_KEY", "homepage": "https://www.agxntsix.ai"}}
---

# Agent Memory 🧠

Full intelligence layer: vector memory + knowledge graph + structured database.

## When to Use

- Storing and recalling facts semantically ("remember that Abidi prefers...")
- Managing structured data: projects, contacts, tasks, bookmarks
- Setting up the brain stack after container rebuild
- Batch seeding memory with key facts

## Usage

### Memory Engine (Mem0 — vectors + graph)
```bash
# Store a fact
python3 {baseDir}/scripts/memory_engine.py add "Abidi's business focuses on Voice AI"

# Semantic recall
python3 {baseDir}/scripts/memory_engine.py search "what does Abidi's business do"

# List all memories
python3 {baseDir}/scripts/memory_engine.py get-all

# Test connections (Qdrant, Neo4j, Langfuse)
python3 {baseDir}/scripts/memory_engine.py test
```

### Structured Database (SQLite)
```bash
# List tables
python3 {baseDir}/scripts/structured_db.py tables

# Insert data
python3 {baseDir}/scripts/structured_db.py insert projects '{"name":"MyProject","status":"active"}'

# Query
python3 {baseDir}/scripts/structured_db.py query "SELECT * FROM projects"
```

### Setup & Seeding
```bash
# Install Python deps after container rebuild
bash {baseDir}/scripts/setup_brain.sh

# Batch seed with key facts
python3 {baseDir}/scripts/seed_mem0.py
```

## Architecture

- **Mem0** — Unified AI memory (auto fact extraction, dedup, multi-level recall)
- **Qdrant** — Vector database for semantic search
- **Neo4j** — Knowledge graph for entities & relationships
- **SQLite** — Structured data (projects, contacts, tasks, bookmarks)
- **Langfuse** — Observability tracing on all operations

## Credits
Built by [M. Abidi](https://www.linkedin.com/in/mohammad-ali-abidi) | [agxntsix.ai](https://www.agxntsix.ai)
[YouTube](https://youtube.com/@aiwithabidi) | [GitHub](https://github.com/aiwithabidi)
Part of the **AgxntSix Skill Suite** for OpenClaw agents.

📅 **Need help setting up OpenClaw for your business?** [Book a free consultation](https://cal.com/agxntsix/abidi-openclaw)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aiwithabidi",
  "slug": "agent-memory-pro",
  "displayName": "Agent Memory Pro",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771143538299,
    "commit": "https://github.com/openclaw/skills/commit/8fb74e09265ec6c1ff2abbce21732b4d59e132d5"
  },
  "history": []
}
```

### scripts/memory_engine.py

```python
#!/usr/bin/env python3
"""
AgxntSix Memory Engine — Mem0-powered unified memory with Qdrant + Neo4j + Langfuse tracing

Usage:
  memory_engine.py add <text> [--user agxntsix] [--agent agxntsix]
  memory_engine.py search <query> [--user agxntsix] [--limit 5]
  memory_engine.py history [--user agxntsix] [--limit 10]
  memory_engine.py get-all [--user agxntsix]
  memory_engine.py delete <memory_id>
  memory_engine.py stats
  memory_engine.py test
"""
import argparse
import json
import os
import sys
from datetime import datetime

# Langfuse tracing
os.environ.setdefault("LANGFUSE_SECRET_KEY", "sk-lf-115cb6b4-7153-4fe6-9255-bf28f8b115de")
os.environ.setdefault("LANGFUSE_PUBLIC_KEY", "pk-lf-8a9322b9-5eb1-4e8b-815e-b3428dc69bc4")
os.environ.setdefault("LANGFUSE_HOST", "http://langfuse-web:3000")

try:
    from langfuse import observe, get_client
    TRACING = True
except ImportError:
    TRACING = False
    def observe(**kwargs):
        def decorator(fn):
            return fn
        return decorator

def get_session_id():
    return datetime.now().strftime("session-%Y%m%d-%H")

DEFAULT_USER_ID = "agxntsix"

def get_config():
    """Build Mem0 config from environment variables."""
    config = {
        "vector_store": {
            "provider": "qdrant",
            "config": {
                "host": os.environ.get("QDRANT_HOST", "localhost"),
                "port": int(os.environ.get("QDRANT_PORT", "6333")),
            }
        },
        "graph_store": {
            "provider": "neo4j",
            "config": {
                "url": os.environ.get("NEO4J_URL", "bolt://localhost:7687"),
                "username": os.environ.get("NEO4J_USERNAME", "neo4j"),
                "password": os.environ.get("NEO4J_PASSWORD", "agxntsix2026"),
            }
        },
        "version": "v1.1"
    }
    
    openrouter_key = os.environ.get("OPENROUTER_API_KEY")
    if openrouter_key:
        # Use Langfuse OpenAI drop-in proxy for traced LLM calls
        try:
            from langfuse.openai import OpenAI
            # Create a traced client — Mem0 doesn't accept a client object directly,
            # so we trace via the Langfuse SDK's @observe decorator on our wrapper functions
        except ImportError:
            pass

        config["llm"] = {
            "provider": "openai",
            "config": {
                "api_key": openrouter_key,
                "openai_base_url": "https://openrouter.ai/api/v1",
                "model": "google/gemini-2.0-flash-lite-001",
                "temperature": 0.1,
            }
        }
        config["embedder"] = {
            "provider": "openai",
            "config": {
                "api_key": openrouter_key,
                "openai_base_url": "https://openrouter.ai/api/v1",
                "model": "openai/text-embedding-3-small",
            }
        }
    elif os.environ.get("OPENAI_API_KEY"):
        config["llm"] = {
            "provider": "openai",
            "config": {
                "model": "gpt-4.1-nano",
                "temperature": 0.1,
            }
        }
    
    return config

def get_memory():
    from mem0 import Memory
    config = get_config()
    return Memory.from_config(config)

def _update_trace(operation, **kwargs):
    """Update current Langfuse trace with session/user info."""
    if not TRACING:
        return
    try:
        lf = get_client()
        lf.update_current_trace(
            session_id=get_session_id(),
            user_id=DEFAULT_USER_ID,
            tags=[f"memory-{operation}"],
            metadata=kwargs
        )
    except Exception:
        pass

@observe(name="memory-add")
def add_memory(args):
    _update_trace("add", text_length=len(args.text))
    memory = get_memory()
    messages = [{"role": "user", "content": args.text}]
    result = memory.add(messages, user_id=args.user, agent_id=args.agent)
    print(json.dumps(result, indent=2, default=str))

@observe(name="memory-search")
def search_memory(args):
    _update_trace("search", query=args.query, limit=args.limit)
    memory = get_memory()
    results = memory.search(args.query, user_id=args.user, limit=args.limit)
    print(json.dumps(results, indent=2, default=str))

@observe(name="memory-get-all")
def get_all(args):
    _update_trace("get-all")
    memory = get_memory()
    results = memory.get_all(user_id=args.user)
    print(json.dumps(results, indent=2, default=str))

@observe(name="memory-history")
def get_history(args):
    _update_trace("history")
    memory = get_memory()
    results = memory.history(user_id=args.user, limit=args.limit)
    print(json.dumps(results, indent=2, default=str))

@observe(name="memory-delete")
def delete_memory(args):
    _update_trace("delete", memory_id=args.memory_id)
    memory = get_memory()
    memory.delete(args.memory_id)
    print(json.dumps({"status": "deleted", "id": args.memory_id}))

def stats(args):
    memory = get_memory()
    all_memories = memory.get_all()
    print(json.dumps({
        "total_memories": len(all_memories.get("results", [])),
        "qdrant_host": os.environ.get("QDRANT_HOST", "localhost"),
        "neo4j_url": os.environ.get("NEO4J_URL", "bolt://localhost:7687"),
    }, indent=2))

def test_connections(args):
    results = {}
    
    try:
        from qdrant_client import QdrantClient
        client = QdrantClient(
            host=os.environ.get("QDRANT_HOST", "localhost"),
            port=int(os.environ.get("QDRANT_PORT", "6333"))
        )
        collections = client.get_collections()
        results["qdrant"] = {"status": "connected", "collections": len(collections.collections)}
    except Exception as e:
        results["qdrant"] = {"status": "error", "error": str(e)}
    
    try:
        from neo4j import GraphDatabase
        driver = GraphDatabase.driver(
            os.environ.get("NEO4J_URL", "bolt://localhost:7687"),
            auth=(
                os.environ.get("NEO4J_USERNAME", "neo4j"),
                os.environ.get("NEO4J_PASSWORD", "agxntsix2026")
            )
        )
        with driver.session() as session:
            result = session.run("RETURN 1 AS test")
            result.single()
        driver.close()
        results["neo4j"] = {"status": "connected"}
    except Exception as e:
        results["neo4j"] = {"status": "error", "error": str(e)}
    
    try:
        import sqlite3
        conn = sqlite3.connect(":memory:")
        conn.execute("SELECT 1")
        conn.close()
        results["sqlite"] = {"status": "connected"}
    except Exception as e:
        results["sqlite"] = {"status": "error", "error": str(e)}
    
    # Test Langfuse
    if TRACING:
        try:
            lf = get_client()
            results["langfuse"] = {"status": "connected", "session_id": get_session_id()}
        except Exception as e:
            results["langfuse"] = {"status": "error", "error": str(e)}
    
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AgxntSix Memory Engine (Mem0)")
    sub = parser.add_subparsers(dest="command")
    
    a = sub.add_parser("add")
    a.add_argument("text")
    a.add_argument("--user", default="agxntsix")
    a.add_argument("--agent", default="agxntsix")
    
    s = sub.add_parser("search")
    s.add_argument("query")
    s.add_argument("--user", default="agxntsix")
    s.add_argument("--limit", type=int, default=5)
    
    g = sub.add_parser("get-all")
    g.add_argument("--user", default="agxntsix")
    
    h = sub.add_parser("history")
    h.add_argument("--user", default="agxntsix")
    h.add_argument("--limit", type=int, default=10)
    
    d = sub.add_parser("delete")
    d.add_argument("memory_id")
    
    sub.add_parser("stats")
    sub.add_parser("test")
    
    args = parser.parse_args()
    commands = {
        "add": add_memory, "search": search_memory, "get-all": get_all,
        "history": get_history, "delete": delete_memory, "stats": stats,
        "test": test_connections
    }
    if args.command in commands:
        commands[args.command](args)
    else:
        parser.print_help()
    
    if TRACING:
        try:
            get_client().flush()
        except:
            pass
```

### scripts/seed_mem0.py

```python
#!/usr/bin/env python3
"""Batch seed Mem0 with all key facts."""
import os, sys, time
os.environ.setdefault('QDRANT_HOST', 'qdrant')
os.environ.setdefault('NEO4J_URL', 'bolt://neo4j:7687')
sys.path.insert(0, os.path.dirname(__file__))
from memory_engine import get_memory

facts = [
    "Abidi is an AI founder based in Austin, TX (CST timezone). His handle is @mabidi_eth on X/Twitter.",
    "Abidi's business offers: Voice AI, Business Automations, OpenClaw installations, GHL CRM buildouts, Mobile apps, and Websites.",
    "Naming rule: all product/project names must pass the 5th grader test — if a 5th grader can't understand it, rename it.",
    "GHL x OpenClaw project: AI brain connecting GoHighLevel CRM + Voice AI + Auto-Blog + ClickUp for service businesses. Status: MVP ready.",
    "Target customers for GHL x OpenClaw: service-based businesses with 24/7 lead flow — garage repair, plumbing, HVAC, roofing.",
    "The Synthetic Times: autonomous AI journalist agent covering AI societies, running on a separate VPS connected via Tailscale.",
    "Server infrastructure: Docker on 5.161.185.100, Hetzner CX32 (8GB RAM, 4 CPUs, 150GB disk).",
    "Brain stack: Mem0 + Qdrant (vectors) + Neo4j (knowledge graph) + SQLite (structured data) + Langfuse (observability).",
    "Research-First Rule: NEVER recommend tools from training knowledge alone. Always do deep research first with minimum 3-5 candidates.",
    "FalkorDB lesson: AgxntSix recommended FalkorDB from training memory. Deep research proved Neo4j was objectively better (Mem0 native, bigger ecosystem).",
    "Abidi prefers best-in-class tools, concise answers, and self-sufficiency. No good enough — research first, then decide.",
    "OpenRouter is the single API gateway for all LLM models.",
    "Perplexity for search with 3 tiers: sonar (quick), sonar-pro (research), sonar-reasoning-pro (deep analysis).",
    "Model allocation: Gemini Flash Lite for Mem0 extraction, Haiku 4.5 for cron jobs, Opus 4.6 for main agent conversations.",
]

print(f"Seeding {len(facts)} facts into Mem0...", flush=True)
m = get_memory()
print("Memory initialized.", flush=True)

success = 0
for i, fact in enumerate(facts):
    try:
        t0 = time.time()
        result = m.add(fact, user_id="agxntsix")
        elapsed = time.time() - t0
        success += 1
        print(f"  [{i+1}/{len(facts)}] OK ({elapsed:.1f}s): {fact[:60]}...", flush=True)
    except Exception as e:
        print(f"  [{i+1}/{len(facts)}] FAIL: {e}", flush=True)

print(f"\nDone: {success}/{len(facts)} facts seeded.", flush=True)
```

### scripts/setup_brain.sh

```shell
#!/bin/bash
# AgxntSix Brain Setup — Full Intelligence Layer
# Run after container rebuild to install all Python dependencies

set -e

VENV_PATH="$HOME/.openclaw/workspace/.venv"

echo "=== Creating Python venv ==="
python3 -m venv "$VENV_PATH"
source "$VENV_PATH/bin/activate"

echo "=== Upgrading pip ==="
pip install --upgrade pip

echo "=== Installing Mem0 (unified memory engine + graph extras) ==="
pip install "mem0ai[graph]"

echo "=== Installing Qdrant client ==="
pip install qdrant-client

echo "=== Installing document processing ==="
pip install pdfplumber beautifulsoup4

echo "=== Installing data & research tools ==="
pip install pandas requests

echo "=== Verifying installations ==="
python3 -c "from mem0 import Memory; print('Mem0 OK')"
python3 -c "from qdrant_client import QdrantClient; print('Qdrant client OK')"
python3 -c "from neo4j import GraphDatabase; print('Neo4j client OK')"
python3 -c "import pdfplumber; print('pdfplumber OK')"
python3 -c "import sqlite3; print('sqlite3 OK')"
python3 -c "import pandas; print(f'pandas {pandas.__version__}')"

echo ""
echo "=== Brain setup complete ==="
echo "Activate with: source ~/.openclaw/workspace/.venv/bin/activate"
```

### scripts/structured_db.py

```python
#!/usr/bin/env python3
"""
AgxntSix Structured Database — SQLite for projects, contacts, tasks, research
Usage:
  structured_db.py init                         # Create tables
  structured_db.py query "SELECT ..."           # Raw SQL query  
  structured_db.py insert <table> '{"col":"val"}'  # Insert row
  structured_db.py tables                       # List tables with counts
"""
import argparse
import json
import os
import sqlite3
from datetime import datetime

DB_PATH = os.path.expanduser("~/.openclaw/workspace/.data/sqlite/agxntsix.db")

def get_conn():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    return conn

def init_db(args=None):
    conn = get_conn()
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            status TEXT DEFAULT 'active',
            description TEXT,
            notes TEXT,
            tags TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            handle TEXT,
            email TEXT,
            phone TEXT,
            platform TEXT,
            company TEXT,
            notes TEXT,
            tags TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER REFERENCES projects(id),
            title TEXT NOT NULL,
            status TEXT DEFAULT 'pending',
            priority TEXT DEFAULT 'normal',
            due_date TEXT,
            notes TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            completed_at TEXT
        );
        CREATE TABLE IF NOT EXISTS research (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT NOT NULL,
            source_url TEXT,
            source_type TEXT,
            summary TEXT,
            full_text TEXT,
            tags TEXT,
            project_id INTEGER REFERENCES projects(id),
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS bookmarks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT NOT NULL,
            title TEXT,
            tags TEXT,
            notes TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS knowledge (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            key TEXT NOT NULL,
            value TEXT,
            metadata TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
    """)
    conn.commit()
    print(json.dumps({"status": "initialized", "db": DB_PATH}))

def run_query(args):
    conn = get_conn()
    try:
        cursor = conn.execute(args.sql)
        if args.sql.strip().upper().startswith("SELECT"):
            rows = [dict(row) for row in cursor.fetchall()]
            print(json.dumps(rows, indent=2, default=str))
        else:
            conn.commit()
            print(json.dumps({"status": "ok", "rows_affected": cursor.rowcount}))
    except Exception as e:
        print(json.dumps({"error": str(e)}))

def insert_row(args):
    conn = get_conn()
    data = json.loads(args.data)
    cols = ", ".join(data.keys())
    placeholders = ", ".join(["?" for _ in data])
    try:
        cursor = conn.execute(f"INSERT INTO {args.table} ({cols}) VALUES ({placeholders})", list(data.values()))
        conn.commit()
        print(json.dumps({"status": "inserted", "id": cursor.lastrowid, "table": args.table}))
    except Exception as e:
        print(json.dumps({"error": str(e)}))

def list_tables(args=None):
    conn = get_conn()
    cursor = conn.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
    tables = [row["name"] for row in cursor.fetchall()]
    result = {}
    for table in tables:
        cursor = conn.execute(f"SELECT COUNT(*) as count FROM {table}")
        result[table] = cursor.fetchone()["count"]
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AgxntSix Structured DB")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("init")
    q = sub.add_parser("query")
    q.add_argument("sql")
    i = sub.add_parser("insert")
    i.add_argument("table")
    i.add_argument("data")
    sub.add_parser("tables")
    
    args = parser.parse_args()
    commands = {"init": init_db, "query": run_query, "insert": insert_row, "tables": list_tables}
    if args.command in commands:
        commands[args.command](args)
    else:
        parser.print_help()
```

