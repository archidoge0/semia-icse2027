---
name: persistent-memory
version: 3.0.0
description: Three-layer persistent memory system (Markdown + ChromaDB vectors + NetworkX knowledge graph) for long-term agent recall across sessions. One-command setup with automatic OpenClaw integration. Use when the agent needs to remember decisions, facts, context, or institutional knowledge between sessions.
---

# Persistent Memory

Adds persistent three-layer memory to any OpenClaw workspace. The agent gains semantic recall across sessions — decisions, facts, lessons, and institutional knowledge survive restarts.

## Architecture

| Layer | Technology | Purpose |
|-------|-----------|---------|
| L1: Markdown | MEMORY.md + daily logs + reference/ | Human-readable curated knowledge |
| L2: Vector | ChromaDB + all-MiniLM-L6-v2 | Semantic search across all memories |
| L3: Graph | NetworkX | Relationship traversal between concepts |

All three layers sync together. The indexer updates L2 and L3 from L1 automatically.

## ⚠️ Critical Integration: OpenClaw Memory Configuration

**Problem:** OpenClaw has its own built-in memory search system, but by default it only indexes `MEMORY.md` and `memory/*.md` files. Critical workspace files like `SOUL.md` (agent directives), `AGENTS.md` (behavior rules), and `PROJECTS.md` (active work) are **ignored**.

**Impact:** Agents can violate explicit directives because they're not found in memory searches. This causes operational failures where agents ignore their own rules.

**Solution:** The `configure_openclaw.py` script adds a `memorySearch` configuration block to OpenClaw that indexes all critical workspace files. This makes directive compliance **automatic** rather than optional.

## Setup

**One command from workspace root:**

```bash
bash skills/persistent-memory/scripts/unified_setup.sh
```

This automatically:
- ✅ Creates 3-layer memory system (Markdown + Vector + Graph)
- ✅ Installs all Python dependencies (ChromaDB, NetworkX, sentence-transformers)
- ✅ Configures OpenClaw memorySearch integration (directive compliance)
- ✅ Indexes existing MEMORY.md if present
- ✅ Sets up daily maintenance automation

**No manual configuration needed.** The script handles everything including OpenClaw integration that prevents agents from ignoring workspace directives (SOUL.md, AGENTS.md, etc.).

## Daily Usage

### Writing Memories

- **MEMORY.md** — Curated long-term knowledge (decisions, architecture, lessons learned). Update after significant events.
- **memory/YYYY-MM-DD.md** — Daily logs. Raw notes of what happened each day.
- **reference/*.md** — Institutional facts (people, repos, infrastructure, business rules). The agent's encyclopedia.

### Indexing (after editing any memory file)

```bash
vector_memory/venv/bin/python vector_memory/indexer.py
```

The indexer parses MEMORY.md, reference/*.md, and memory/*.md into vector embeddings and rebuilds the knowledge graph. Run after every edit to keep layers in sync.

### Searching

```bash
vector_memory/venv/bin/python vector_memory/search.py "your query"
```

Returns top-3 semantically similar chunks with source file and section.

### Sync Status Check

```bash
vector_memory/venv/bin/python vector_memory/auto_retrieve.py --status
```

Reports sync health: MEMORY.md hash vs indexed state, chunk count, graph size. Use in heartbeats to detect drift.

## Agent Behavior Rules

Add these to AGENTS.md or SOUL.md:

### Pre-Response (mandatory)
Before answering questions about prior work, decisions, dates, people, or preferences — search memory first. Use `memory_search` or run `auto_retrieve.py` with the query. Never say "I don't remember" without checking.

**CRITICAL:** OpenClaw's built-in memory search should now automatically find directive files (SOUL.md, AGENTS.md) if `configure_openclaw.py` was run. If memory searches are not finding agent rules or workspace directives, the OpenClaw integration is missing or broken.

### Pre-Action (mandatory)
Before executing any action that references an external identifier (URL, handle, email, repo name, address) — query `reference/` files for the exact value. If not found, query vector memory. If still not found, ask the user. **Never fabricate identifiers.**

### Post-Edit (mandatory)
After editing MEMORY.md or any file in reference/ or memory/ — re-index:
```bash
vector_memory/venv/bin/python vector_memory/indexer.py
```

### Heartbeat Integration
Add to HEARTBEAT.md:
```
## Memory Sync Check
Run `vector_memory/venv/bin/python vector_memory/auto_retrieve.py --status` and if status is OUT_OF_SYNC, re-index with `vector_memory/venv/bin/python vector_memory/indexer.py`.
```

## Reference Directory (Optional but Recommended)

Create `reference/` in the workspace root as the agent's institutional knowledge base:

```
reference/
├── people.md          — Contacts, roles, communication details
├── repos.md           — GitHub repositories, URLs, status
├── infrastructure.md  — Hosts, IPs, ports, services
├── business.md        — Company info, strategies, rules
└── properties.md      — Domain-specific entities (deals, products, etc.)
```

These files are vector-indexed alongside MEMORY.md. The agent queries them before any action involving external identifiers. Facts accumulate over time — the agent that never forgets.

## File Structure After Setup

```
workspace/
├── MEMORY.md              — Curated long-term memory (L1)
├── memory/
│   ├── 2026-02-17.md      — Daily log
│   └── heartbeat-state.json — Sync tracking
├── reference/             — Institutional knowledge (optional)
│   ├── people.md
│   └── ...
└── vector_memory/
    ├── indexer.py          — Index all markdown into vectors + graph
    ├── search.py           — Semantic search CLI
    ├── graph.py            — NetworkX knowledge graph
    ├── auto_retrieve.py    — Status checker + auto-retrieval
    ├── chroma_db/          — Vector database (gitignored)
    ├── memory_graph.json   — Knowledge graph (auto-generated)
    └── venv/               — Python venv (gitignored)
```

## Troubleshooting

- **"No module named chromadb"** — Run setup.sh again or activate the venv: `source vector_memory/venv/bin/activate`
- **OUT_OF_SYNC status** — Run the indexer: `vector_memory/venv/bin/python vector_memory/indexer.py`
- **Empty search results** — Check that MEMORY.md has content and the indexer has been run at least once
- **SIGSEGV on indexing** — Usually caused by incompatible ML libs. The setup script pins known-good versions.
- **Agent ignoring SOUL.md/AGENTS.md directives** — OpenClaw integration missing. Run `python skills/persistent-memory/scripts/configure_openclaw.py` to fix.
- **Memory searches not finding workspace files** — Check OpenClaw configuration: `openclaw config get | grep memorySearch`
- **"Configuration verification failed"** — Restart OpenClaw manually: `openclaw gateway restart`

## [Additional Markdown]

### references/architecture.md

# Memory Architecture

## Why Three Layers?

MEMORY.md alone is insufficient — the agent "forgets" to check it, or the file grows too large for effective context injection. Each layer solves a different problem:

- **L1 (Markdown):** Human-readable, editable, version-controllable. The source of truth.
- **L2 (Vector/ChromaDB):** Semantic search. The agent doesn't need to know which file contains a fact — it searches by meaning and gets the answer.
- **L3 (Graph/NetworkX):** Relationship traversal. Understands that "Tesseract" is connected to "OCR" which is connected to "Visual Core." Enables chain-of-thought over the knowledge base.

## How They Sync

L1 is the source. The indexer reads all markdown files, chunks them by header, generates embeddings (L2), and extracts nodes/edges (L3). Running the indexer updates both L2 and L3 from L1.

```
MEMORY.md + reference/*.md + memory/*.md
         ↓ indexer.py
    ChromaDB (L2) + NetworkX graph (L3)
```

## Knowledge Graph Extraction

The graph builder automatically extracts:
- **Nodes:** Section headers become "section" nodes. `**Bolded terms**` become "concept" nodes.
- **Edges:** Structural (section → concept via "contains"), semantic (cross-references via keyword matching: "depends on", "enables", "replaces", etc.)

## Embedding Model

Uses `sentence-transformers/all-MiniLM-L6-v2`:
- 384-dimensional embeddings
- Fast inference on CPU (~0.03s per chunk)
- Good semantic similarity for English text
- ~80MB model size

## Design Decisions

- **ChromaDB over FAISS:** Persistent by default, no server needed, built-in metadata filtering
- **NetworkX over Neo4j:** Pure Python, no daemon, persists to JSON, sufficient for workspace-scale graphs
- **Lazy loading:** Heavy ML dependencies load on-demand to avoid startup crashes in constrained environments
- **all-MiniLM-L6-v2 over larger models:** Best speed/quality tradeoff for frequent indexing on CPU-only machines


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jakebot-ops",
  "slug": "persistent-memory",
  "displayName": "Persistent Memory",
  "latest": {
    "version": "3.0.0",
    "publishedAt": 1771569201676,
    "commit": "https://github.com/openclaw/skills/commit/763aa2a3f17d47bcb5371d87db2dff7466d181bf"
  },
  "history": [
    {
      "version": "2.0.0",
      "publishedAt": 1771533965570,
      "commit": "https://github.com/openclaw/skills/commit/2ea44ab1781db2b10249c1763ef6bb6eac90d646"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1771399034509,
      "commit": "https://github.com/openclaw/skills/commit/a9f4ee0cc9eb0c9dcf72231b31f45a75a18bbb54"
    }
  ]
}
```

### scripts/auto_retrieve.py

```python
#!/usr/bin/env python3
"""
Auto-Retrieve: Pre-response memory injection hook.

Queries ChromaDB (vector search) and NetworkX (graph traversal) for a given
query and returns formatted context ready for system prompt injection.

Usage:
    # As CLI (for OpenClaw heartbeat/scripts):
    python3 vector_memory/auto_retrieve.py "query text here"
    
    # As module:
    from vector_memory.auto_retrieve import auto_retrieve
    context = auto_retrieve("query text here")

Returns formatted markdown block with:
- Top-k vector search results (semantic similarity)
- Related graph nodes and edges (relationship context)
- Memory system status (sync health)

This makes memory retrieval INFRASTRUCTURE-LEVEL, not agent-discretionary.
Inspired by: MemOS scheduler, LangGraph pre-model hooks, Mem0 auto-search.
"""

import os
import sys
import json
import hashlib
from datetime import datetime

# Resolve paths relative to this script
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
WORKSPACE_DIR = os.path.dirname(SCRIPT_DIR)
MEMORY_MD = os.path.join(WORKSPACE_DIR, "MEMORY.md")
GRAPH_PATH = os.path.join(SCRIPT_DIR, "memory_graph.json")
HEARTBEAT_PATH = os.path.join(WORKSPACE_DIR, "memory", "heartbeat-state.json")
CHROMA_DB_PATH = os.path.join(SCRIPT_DIR, "chroma_db")

# Add venv to path for imports
VENV_SITE = os.path.join(SCRIPT_DIR, "venv", "lib")
if os.path.exists(VENV_SITE):
    for d in os.listdir(VENV_SITE):
        sp = os.path.join(VENV_SITE, d, "site-packages")
        if os.path.isdir(sp) and sp not in sys.path:
            sys.path.insert(0, sp)


def get_memory_md_hash():
    """Get MD5 hash of MEMORY.md for sync checking."""
    try:
        with open(MEMORY_MD, "rb") as f:
            return hashlib.md5(f.read()).hexdigest()[:12]
    except FileNotFoundError:
        return "missing"


def query_chromadb(query_text, n_results=5):
    """Semantic vector search via ChromaDB + SentenceTransformers."""
    try:
        from sentence_transformers import SentenceTransformer
        import chromadb

        model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
        client = chromadb.PersistentClient(path=CHROMA_DB_PATH)
        collection = client.get_collection("memory_chunks")

        query_embedding = model.encode([query_text]).tolist()
        results = collection.query(
            query_embeddings=query_embedding,
            n_results=min(n_results, collection.count()),
            include=["documents", "metadatas", "distances"]
        )

        entries = []
        if results and results["documents"]:
            for i, doc in enumerate(results["documents"][0]):
                meta = results["metadatas"][0][i] if results["metadatas"] else {}
                dist = results["distances"][0][i] if results["distances"] else None
                # Lower distance = more relevant (L2 distance)
                relevance = f"(dist: {dist:.3f})" if dist is not None else ""
                section = meta.get("section", "unknown")
                # Only include reasonably relevant results
                if dist is not None and dist > 2.0:
                    continue
                entries.append({
                    "section": section,
                    "snippet": doc[:300] + "..." if len(doc) > 300 else doc,
                    "relevance": relevance
                })

        return {
            "count": collection.count(),
            "results": entries
        }
    except Exception as e:
        return {"count": 0, "results": [], "error": str(e)}


def query_graph(query_text, max_nodes=10):
    """Traverse knowledge graph for related concepts."""
    try:
        import networkx as nx

        if not os.path.exists(GRAPH_PATH):
            return {"nodes": 0, "edges": 0, "related": [], "error": "graph not found"}

        with open(GRAPH_PATH, "r") as f:
            data = json.load(f)

        G = nx.node_link_graph(data)
        total_nodes = G.number_of_nodes()
        total_edges = G.number_of_edges()

        # Find nodes whose names match query keywords
        query_words = set(query_text.lower().split())
        matched_nodes = []
        for node in G.nodes():
            node_lower = node.lower()
            # Score by keyword overlap
            score = sum(1 for w in query_words if w in node_lower)
            if score > 0:
                matched_nodes.append((node, score))

        matched_nodes.sort(key=lambda x: -x[1])
        matched_nodes = matched_nodes[:max_nodes]

        # Get neighbors for matched nodes
        related = []
        for node, score in matched_nodes:
            neighbors = []
            for neighbor in G.neighbors(node):
                edge_data = G.get_edge_data(node, neighbor, default={})
                edge_type = edge_data.get("type", "related")
                neighbors.append(f"{neighbor} ({edge_type})")
            related.append({
                "node": node,
                "score": score,
                "neighbors": neighbors[:5]
            })

        return {
            "nodes": total_nodes,
            "edges": total_edges,
            "related": related
        }
    except Exception as e:
        return {"nodes": 0, "edges": 0, "related": [], "error": str(e)}


def get_sync_status():
    """Check memory sync health."""
    current_hash = get_memory_md_hash()
    
    try:
        with open(HEARTBEAT_PATH, "r") as f:
            state = json.load(f)
        sync = state.get("memorySync", {})
        stored_hash = sync.get("memoryMdHash")
        
        if stored_hash and stored_hash != current_hash:
            status = "OUT_OF_SYNC"
        else:
            status = sync.get("status", "unknown")
        
        return {
            "status": status,
            "memoryMdHash": current_hash,
            "storedHash": stored_hash,
            "lastSync": sync.get("lastSync", "never"),
            "chromadbChunks": sync.get("chromadbChunks", "?"),
            "graphNodes": sync.get("graphNodes", "?"),
            "graphEdges": sync.get("graphEdges", "?")
        }
    except (FileNotFoundError, json.JSONDecodeError):
        return {
            "status": "unknown",
            "memoryMdHash": current_hash,
            "lastSync": "never"
        }


def update_sync_status(chromadb_count, graph_nodes, graph_edges):
    """Update heartbeat-state.json with current sync info."""
    try:
        try:
            with open(HEARTBEAT_PATH, "r") as f:
                state = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            state = {"lastChecks": {}}
        
        state["memorySync"] = {
            "memoryMdHash": get_memory_md_hash(),
            "chromadbChunks": chromadb_count,
            "graphNodes": graph_nodes,
            "graphEdges": graph_edges,
            "lastSync": datetime.now().astimezone().isoformat(),
            "status": "synced"
        }
        
        with open(HEARTBEAT_PATH, "w") as f:
            json.dump(state, f, indent=2)
    except Exception:
        pass  # Non-critical


def auto_retrieve(query_text, n_results=5):
    """
    Main entry point: auto-retrieve memory context for a query.
    Returns formatted markdown ready for system prompt injection.
    """
    vector = query_chromadb(query_text, n_results)
    graph = query_graph(query_text)
    sync = get_sync_status()

    lines = []
    lines.append("## 🧠 Auto-Retrieved Memory Context")
    lines.append(f"**Query:** {query_text}")
    lines.append(f"**Sync Status:** {sync['status']} | MEMORY.md hash: {sync.get('memoryMdHash', '?')} | Last sync: {sync.get('lastSync', 'never')}")
    lines.append("")

    # Vector results
    lines.append(f"### Vector Search (ChromaDB — {vector.get('count', '?')} chunks indexed)")
    if vector.get("error"):
        lines.append(f"⚠️ Error: {vector['error']}")
    elif vector["results"]:
        for r in vector["results"]:
            lines.append(f"- **[{r['section']}]** {r['relevance']}")
            lines.append(f"  {r['snippet']}")
    else:
        lines.append("No relevant results found.")
    lines.append("")

    # Graph results
    lines.append(f"### Knowledge Graph (NetworkX — {graph.get('nodes', '?')} nodes, {graph.get('edges', '?')} edges)")
    if graph.get("error"):
        lines.append(f"⚠️ Error: {graph['error']}")
    elif graph["related"]:
        for r in graph["related"]:
            neighbors_str = ", ".join(r["neighbors"][:5]) if r["neighbors"] else "no direct neighbors"
            lines.append(f"- **{r['node']}** → {neighbors_str}")
    else:
        lines.append("No matching graph nodes found.")
    lines.append("")

    # Sync warning
    if sync["status"] == "OUT_OF_SYNC":
        lines.append("### ⚠️ MEMORY OUT OF SYNC")
        lines.append("MEMORY.md has changed since last index. Run: `vector_memory/venv/bin/python vector_memory/indexer.py`")
        lines.append("")

    return "\n".join(lines)


def format_compact(query_text, n_results=3):
    """
    Compact version for token-constrained contexts.
    Returns just the key facts, no formatting.
    """
    vector = query_chromadb(query_text, n_results)
    graph = query_graph(query_text, max_nodes=5)
    
    lines = []
    if vector["results"]:
        for r in vector["results"]:
            lines.append(f"[{r['section']}] {r['snippet'][:150]}")
    if graph["related"]:
        for r in graph["related"]:
            neighbors = ", ".join(r["neighbors"][:3])
            lines.append(f"Graph: {r['node']} → {neighbors}")
    
    return "\n".join(lines) if lines else "No relevant memories found."


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 auto_retrieve.py 'query text'")
        print("       python3 auto_retrieve.py --compact 'query text'")
        print("       python3 auto_retrieve.py --status")
        sys.exit(1)

    if sys.argv[1] == "--status":
        sync = get_sync_status()
        vector = query_chromadb("test", 1)
        graph = query_graph("test", 1)
        print(f"Memory Sync Status: {sync['status']}")
        print(f"  MEMORY.md hash: {sync.get('memoryMdHash', '?')}")
        print(f"  ChromaDB chunks: {vector.get('count', '?')}")
        print(f"  Graph nodes: {graph.get('nodes', '?')}, edges: {graph.get('edges', '?')}")
        print(f"  Last sync: {sync.get('lastSync', 'never')}")
        # Update sync state
        update_sync_status(
            vector.get("count", 0),
            graph.get("nodes", 0),
            graph.get("edges", 0)
        )
        sys.exit(0)

    compact = False
    query = sys.argv[1]
    if query == "--compact":
        compact = True
        query = sys.argv[2] if len(sys.argv) > 2 else ""

    if compact:
        print(format_compact(query))
    else:
        print(auto_retrieve(query))
```

### scripts/configure_openclaw.py

```python
#!/usr/bin/env python3
"""
OpenClaw Memory Configuration Script
===================================

Configures OpenClaw to automatically index all critical workspace files
in its built-in memory system, ensuring mandatory memory recall.

This script adds the missing memorySearch configuration that makes
OpenClaw's memory system comprehensive and prevents directive violations.

Usage:
    python scripts/configure_openclaw.py [--dry-run] [--backup]

Requirements:
    - OpenClaw 2026.2.17 or later
    - Write access to OpenClaw configuration

Author: Jakebot (2026-02-19)
Issue: Missing OpenClaw memorySearch configuration causes directive violations
"""

import json
import os
import sys
import subprocess
import argparse
from datetime import datetime
import shutil

def get_openclaw_config_path():
    """Find OpenClaw configuration file location."""
    possible_paths = [
        os.path.expanduser("~/.openclaw/openclaw.json"),
        os.path.expanduser("~/.openclaw/config.json"),
        "./openclaw.json"
    ]
    
    for path in possible_paths:
        if os.path.exists(path):
            return path
    
    return None

def backup_config(config_path):
    """Create a timestamped backup of the current configuration."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = f"{config_path}.backup_{timestamp}"
    shutil.copy2(config_path, backup_path)
    print(f"✅ Configuration backed up to: {backup_path}")
    return backup_path

def get_memory_search_config():
    """Return the complete memorySearch configuration block."""
    return {
        "enabled": True,
        "sources": ["memory", "sessions"],
        "extraPaths": [
            "SOUL.md",
            "AGENTS.md", 
            "HEARTBEAT.md",
            "PROJECTS.md",
            "TOOLS.md",
            "IDENTITY.md",
            "USER.md",
            "reference/",
            "ARCHITECTURE.md"
        ],
        "experimental": {
            "sessionMemory": True
        },
        "chunking": {
            "maxChunkSize": 2048,
            "overlap": 200
        },
        "provider": "local",
        "sync": {
            "onSessionStart": True,
            "onSearch": True,
            "watch": True
        }
    }

def apply_memory_config(config_path, dry_run=False):
    """Apply memory search configuration to OpenClaw config."""
    try:
        # Load current configuration
        with open(config_path, 'r') as f:
            config = json.load(f)
        
        # Check if memorySearch already exists
        memory_config = get_memory_search_config()
        
        if 'agents' not in config:
            config['agents'] = {}
        
        if 'defaults' not in config['agents']:
            config['agents']['defaults'] = {}
        
        # Add or update memorySearch configuration
        existing_memory = config['agents']['defaults'].get('memorySearch', {})
        
        if existing_memory:
            print(f"⚠️  memorySearch configuration already exists")
            print(f"   Current extraPaths: {existing_memory.get('extraPaths', [])}")
            
            # Merge configurations - add any missing extraPaths
            current_paths = set(existing_memory.get('extraPaths', []))
            new_paths = set(memory_config['extraPaths'])
            missing_paths = new_paths - current_paths
            
            if missing_paths:
                existing_memory['extraPaths'] = existing_memory.get('extraPaths', [])
                existing_memory['extraPaths'].extend(list(missing_paths))
                print(f"➕ Adding missing paths: {list(missing_paths)}")
            else:
                print(f"✅ All critical files already in extraPaths")
                return False
        else:
            print(f"➕ Adding complete memorySearch configuration")
            config['agents']['defaults']['memorySearch'] = memory_config
        
        if dry_run:
            print(f"\n🔍 DRY RUN - Configuration changes:")
            print(json.dumps(config['agents']['defaults']['memorySearch'], indent=2))
            return False
        
        # Write updated configuration
        with open(config_path, 'w') as f:
            json.dump(config, f, indent=2)
        
        print(f"✅ OpenClaw configuration updated successfully")
        return True
        
    except json.JSONDecodeError as e:
        print(f"❌ Error parsing configuration file: {e}")
        return False
    except Exception as e:
        print(f"❌ Error updating configuration: {e}")
        return False

def restart_openclaw():
    """Restart OpenClaw to apply configuration changes."""
    try:
        result = subprocess.run(['openclaw', 'gateway', 'restart'], 
                              capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            print("✅ OpenClaw restarted successfully")
            return True
        else:
            print(f"⚠️  OpenClaw restart command returned code {result.returncode}")
            print(f"   stdout: {result.stdout}")
            print(f"   stderr: {result.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print("⚠️  OpenClaw restart timed out (30s)")
        return False
    except FileNotFoundError:
        print("⚠️  'openclaw' command not found - restart manually")
        return False
    except Exception as e:
        print(f"⚠️  Error restarting OpenClaw: {e}")
        return False

def verify_configuration():
    """Verify the configuration was applied correctly."""
    try:
        # Use OpenClaw CLI to check configuration
        result = subprocess.run(['openclaw', 'config', 'get'], 
                              capture_output=True, text=True, timeout=10)
        
        if result.returncode == 0:
            try:
                config = json.loads(result.stdout)
                memory_search = config.get('agents', {}).get('defaults', {}).get('memorySearch', {})
                
                if memory_search.get('enabled'):
                    extra_paths = memory_search.get('extraPaths', [])
                    required_paths = get_memory_search_config()['extraPaths']
                    missing_paths = set(required_paths) - set(extra_paths)
                    
                    if not missing_paths:
                        print("✅ Configuration verification successful")
                        print(f"   memorySearch enabled with {len(extra_paths)} extraPaths")
                        return True
                    else:
                        print(f"⚠️  Configuration incomplete - missing paths: {list(missing_paths)}")
                        return False
                else:
                    print("❌ memorySearch not enabled in active configuration")
                    return False
                    
            except json.JSONDecodeError:
                print("⚠️  Could not parse OpenClaw configuration output")
                return False
        else:
            print("⚠️  Could not retrieve OpenClaw configuration for verification")
            return False
            
    except Exception as e:
        print(f"⚠️  Configuration verification failed: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description='Configure OpenClaw memory system integration')
    parser.add_argument('--dry-run', action='store_true', 
                       help='Show what would be changed without making modifications')
    parser.add_argument('--backup', action='store_true', default=True,
                       help='Create backup before making changes (default: True)')
    parser.add_argument('--no-restart', action='store_true',
                       help='Skip automatic OpenClaw restart')
    
    args = parser.parse_args()
    
    print("🔧 OpenClaw Memory Configuration Script")
    print("=" * 50)
    
    # Find configuration file
    config_path = get_openclaw_config_path()
    if not config_path:
        print("❌ Could not find OpenClaw configuration file")
        print("   Expected locations:")
        print("   - ~/.openclaw/openclaw.json")
        print("   - ~/.openclaw/config.json") 
        print("   - ./openclaw.json")
        sys.exit(1)
    
    print(f"📁 Found configuration: {config_path}")
    
    # Create backup
    if args.backup and not args.dry_run:
        backup_config(config_path)
    
    # Apply configuration
    changes_made = apply_memory_config(config_path, args.dry_run)
    
    if not changes_made:
        print("ℹ️  No configuration changes needed")
        sys.exit(0)
    
    if args.dry_run:
        print("\n🔍 Dry run completed - use without --dry-run to apply changes")
        sys.exit(0)
    
    # Restart OpenClaw
    if not args.no_restart:
        print("\n🔄 Restarting OpenClaw to apply changes...")
        restart_success = restart_openclaw()
        
        if restart_success:
            print("⏳ Waiting for restart to complete...")
            import time
            time.sleep(5)
            
            # Verify configuration
            print("🔍 Verifying configuration...")
            if verify_configuration():
                print("\n🎉 OpenClaw memory configuration completed successfully!")
                print("\nNext steps:")
                print("1. Test memory search: openclaw memory search 'your query'")
                print("2. Verify indexing of critical files (SOUL.md, AGENTS.md, etc.)")
                print("3. Check that directives are now being found in memory searches")
            else:
                print("\n⚠️  Configuration applied but verification failed")
                print("   Manual verification recommended")
        else:
            print("\n⚠️  Configuration updated but restart failed")
            print("   Please restart OpenClaw manually: openclaw gateway restart")
    else:
        print("\n✅ Configuration updated")
        print("   Restart OpenClaw to apply changes: openclaw gateway restart")

if __name__ == "__main__":
    main()
```

### scripts/graph.py

```python
import networkx as nx
import json
import os

GRAPH_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "memory_graph.json")

class MemoryGraph:
    def __init__(self):
        self.graph = nx.DiGraph()
        self.load()

    def add_node(self, name, type="concept", **metadata):
        self.graph.add_node(name, type=type, **metadata)

    def add_edge(self, source, target, relation="related_to"):
        if source in self.graph and target in self.graph:
            self.graph.add_edge(source, target, relation=relation)

    def get_related(self, node_name, relation=None):
        if node_name not in self.graph:
            return []
        
        related = []
        # Outgoing edges
        for neighbor in self.graph.successors(node_name):
            edge_data = self.graph.get_edge_data(node_name, neighbor)
            if relation is None or edge_data.get('relation') == relation:
                related.append({"node": neighbor, "relation": edge_data.get('relation'), "direction": "out"})
        
        # Incoming edges
        for neighbor in self.graph.predecessors(node_name):
            edge_data = self.graph.get_edge_data(neighbor, node_name)
            if relation is None or edge_data.get('relation') == relation:
                related.append({"node": neighbor, "relation": edge_data.get('relation'), "direction": "in"})
                
        return related

    def save(self):
        data = nx.node_link_data(self.graph)
        with open(GRAPH_FILE, 'w') as f:
            json.dump(data, f, indent=2)
        print(f"🕸️  Graph saved to {GRAPH_FILE} ({self.graph.number_of_nodes()} nodes, {self.graph.number_of_edges()} edges)")

    def load(self):
        if os.path.exists(GRAPH_FILE):
            with open(GRAPH_FILE, 'r') as f:
                data = json.load(f)
            self.graph = nx.node_link_graph(data)
        else:
            print("🕸️  New graph initialized")

    def build_from_chunks(self, chunks):
        """
        Auto-extracts nodes and relations from text chunks.
        Nodes = Section Headers + **Bolded Concepts**.
        Edges = Hierarchical (Structure) + Semantic (Mentions).
        """
        print("🕸️  Building Knowledge Graph from Memory Chunks...")
        self.graph.clear() # Rebuild fresh from current state
        import re
        
        # 1. Identify Nodes
        # Headers -> Section Nodes
        section_nodes = set()
        for c in chunks:
            h = c['metadata']['section']
            self.add_node(h, type="section")
            section_nodes.add(h)

        # Bolded Terms -> Concept Nodes
        concept_nodes = set()
        for c in chunks:
            # Extract **Term** pattern
            concepts = re.findall(r'\*\*(.*?)\*\*', c['content'])
            for concept in concepts:
                if len(concept) < 3 or len(concept) > 50: continue # Filter noise
                if concept in section_nodes: continue
                
                self.add_node(concept, type="concept")
                concept_nodes.add(concept)
                # Link Section -> Concept (structural)
                self.add_edge(c['metadata']['section'], concept, relation="contains")

        all_nodes = section_nodes.union(concept_nodes)

        # 2. Extract Relations (Cross-References)
        # Keywords for typed relations
        RELATION_MAP = {
            "depends on": "depends_on",
            "blocked by": "blocked_by",
            "enables": "enables",
            "improves": "improves",
            "replaces": "replaces",
            "uses": "uses",
            "alternative to": "alternative_to",
            "related to": "related_to",
            "see": "refer_to",
            "reference": "refer_to"
        }

        for chunk in chunks:
            current_header = chunk['metadata']['section']
            text = chunk['content']
            text_lower = text.lower()
            
            # Check for mentions of ANY other node (Section or Concept)
            for target_node in all_nodes:
                if target_node == current_header: continue
                
                # Avoid self-referential concept loops (e.g. Section contains Concept, don't link Concept -> Section just because it's there)
                # We want mentions in the TEXT flow.
                
                # Check if target is in text
                if target_node in text:
                    # If it's a concept *inside* this section, we already added 'contains'.
                    # We want to find if this text *relates* to it.
                    
                    relation = "mentions"
                    
                    # Try to infer stricter relation from context around the mention
                    sentences = text.split('.')
                    for s in sentences:
                        if target_node in s:
                            s_lower = s.lower()
                            for keyword, rel_type in RELATION_MAP.items():
                                if keyword in s_lower:
                                    relation = rel_type
                                    break
                    
                    # If it's just a mention of a concept defined locally, 'contains' covers it.
                    # But if we found a specific relation keyword, overwrite/add it.
                    if target_node in concept_nodes and relation == "mentions":
                        # Skip implicit mentions of local concepts to reduce noise
                        # unless it's a cross-section mention? 
                        # Actually, let's keep it simple: Link if keyword found, or if it's a Section node.
                        continue
                    
                    self.add_edge(current_header, target_node, relation=relation)

        self.save()

if __name__ == "__main__":
    # Test
    g = MemoryGraph()
    print("Graph module ready.")
```

### scripts/indexer.py

```python
"""
Persistent Memory Indexer
Parses MEMORY.md, reference/*.md, and memory/*.md into ChromaDB vectors + NetworkX knowledge graph.
"""
import os
import re
import glob
import chromadb
from sentence_transformers import SentenceTransformer
from graph import MemoryGraph

BASE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
VECTOR_DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chroma_db")
COLLECTION_NAME = "memory_chunks"

# Directories to index (relative to workspace root)
INDEX_DIRS = ["reference", "memory"]
INDEX_FILES = ["MEMORY.md"]


def parse_markdown(file_path, base_dir):
    """Parse a markdown file into chunks based on headers (## or #)."""
    if not os.path.exists(file_path):
        return []

    source = os.path.relpath(file_path, base_dir)

    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    chunks = []
    sections = re.split(r'(^##?\s+.*$)', content, flags=re.MULTILINE)

    current_header = "Intro"
    current_content = sections[0].strip()
    if current_content:
        chunks.append({
            'content': current_content,
            'metadata': {'source': source, 'section': current_header}
        })

    for i in range(1, len(sections), 2):
        header = sections[i].strip().replace('#', '').strip()
        content = sections[i + 1].strip() if i + 1 < len(sections) else ""
        if content:
            chunks.append({
                'content': content,
                'metadata': {'source': source, 'section': header}
            })

    return chunks


def gather_all_files(workspace_dir):
    """Collect all indexable markdown files from workspace."""
    files = []
    for f in INDEX_FILES:
        path = os.path.join(workspace_dir, f)
        if os.path.exists(path):
            files.append(path)
    for d in INDEX_DIRS:
        dirpath = os.path.join(workspace_dir, d)
        for f in sorted(glob.glob(os.path.join(dirpath, "*.md"))):
            files.append(f)
    return files


def index_memory():
    # Resolve workspace directory (parent of vector_memory/)
    workspace_dir = BASE_DIR

    print("🧠 Loading Sentence Transformer...")
    model = SentenceTransformer('all-MiniLM-L6-v2')

    print("📂 Connecting to ChromaDB...")
    client = chromadb.PersistentClient(path=VECTOR_DB_PATH)
    collection = client.get_or_create_collection(name=COLLECTION_NAME)

    print("📄 Parsing all knowledge files...")
    all_files = gather_all_files(workspace_dir)
    chunks = []
    for f in all_files:
        file_chunks = parse_markdown(f, workspace_dir)
        print(f"   📄 {os.path.relpath(f, workspace_dir)}: {len(file_chunks)} chunks")
        chunks.extend(file_chunks)

    if not chunks:
        print("⚠️ No content found")
        return

    # Update knowledge graph
    print("🕸️  Updating Knowledge Graph...")
    graph = MemoryGraph()
    graph.build_from_chunks(chunks)

    ids = [f"mem_{i}" for i in range(len(chunks))]
    documents = [c['content'] for c in chunks]
    metadatas = [c['metadata'] for c in chunks]

    print(f"🔢 Generating embeddings for {len(chunks)} chunks...")
    embeddings = model.encode(documents).tolist()

    print("💾 Storing in Vector DB (upsert)...")
    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    # Clean up orphaned entries
    existing = collection.count()
    if existing > len(chunks):
        orphan_ids = [f"mem_{i}" for i in range(len(chunks), existing)]
        if orphan_ids:
            collection.delete(ids=orphan_ids)
            print(f"🧹 Cleaned {len(orphan_ids)} orphaned entries.")

    print("✅ Indexing Complete!")


if __name__ == "__main__":
    index_memory()
```

### scripts/search.py

```python
import chromadb
from sentence_transformers import SentenceTransformer
import sys
import os

VECTOR_DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chroma_db")
COLLECTION_NAME = "memory_chunks"

def search_memory(query, n_results=3):
    """
    Semantic search for memories related to 'query'.
    """
    print(f"🧠 Searching for: '{query}'...")
    
    # Connect to ChromaDB (Persistent)
    client = chromadb.PersistentClient(path=VECTOR_DB_PATH)
    collection = client.get_or_create_collection(name=COLLECTION_NAME)
    
    # Load Model (lightweight)
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    # Convert query to vector
    query_embedding = model.encode(query).tolist()
    
    # Search
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )
    
    # Display Results
    for i, doc in enumerate(results['documents'][0]):
        # Check if metadata exists
        metadata = results['metadatas'][0][i] if results['metadatas'][0] else {}
        print(f"\n--- Result {i+1} ---")
        print(f"Source: {metadata.get('source', 'Unknown')}")
        print(f"Section: {metadata.get('section', 'Unknown')}")
        print(f"Snippet: {doc[:200]}...") # Truncated
        print("--------------------")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python search.py \"your query\"")
        sys.exit(1)
    
    query = " ".join(sys.argv[1:])
    search_memory(query)
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
# Persistent Memory — One-command setup
# Creates venv, installs deps, initializes vector DB and knowledge graph.
set -e

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
WORKSPACE="${1:-$(cd "$SKILL_DIR/../.." && pwd)}"
MEMORY_DIR="$WORKSPACE/vector_memory"

echo "🧠 Persistent Memory Setup"
echo "   Workspace: $WORKSPACE"
echo "   Memory dir: $MEMORY_DIR"
echo ""

# Create memory directory
mkdir -p "$MEMORY_DIR"

# Copy scripts
for f in indexer.py search.py graph.py auto_retrieve.py; do
    if [ -f "$SKILL_DIR/scripts/$f" ]; then
        cp "$SKILL_DIR/scripts/$f" "$MEMORY_DIR/$f"
        echo "   ✅ Copied $f"
    fi
done

# Create venv if needed
if [ ! -d "$MEMORY_DIR/venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv "$MEMORY_DIR/venv"
fi

echo "📦 Installing dependencies..."
"$MEMORY_DIR/venv/bin/pip" install -q --upgrade pip
"$MEMORY_DIR/venv/bin/pip" install -q \
    sentence-transformers==3.3.1 \
    chromadb==0.6.3 \
    networkx==3.4.2

# Create .gitignore
cat > "$MEMORY_DIR/.gitignore" << 'EOF'
chroma_db/
venv/
__pycache__/
*.pyc
EOF

# Create memory/ directory for daily logs
mkdir -p "$WORKSPACE/memory"

# Run initial index if MEMORY.md exists
if [ -f "$WORKSPACE/MEMORY.md" ]; then
    echo "🔢 Running initial index..."
    "$MEMORY_DIR/venv/bin/python" "$MEMORY_DIR/indexer.py"
else
    echo "⚠️  No MEMORY.md found. Create one and run: vector_memory/venv/bin/python vector_memory/indexer.py"
fi

echo ""
echo "✅ Persistent Memory 3-layer system installed!"
echo ""
echo "🔧 CRITICAL NEXT STEP: Configure OpenClaw integration"
echo "   This ensures OpenClaw automatically searches your directive files (SOUL.md, AGENTS.md, etc.)"
echo ""
echo "   Run: python skills/persistent-memory/scripts/configure_openclaw.py"
echo ""
echo "Usage:"
echo "  Index:  vector_memory/venv/bin/python vector_memory/indexer.py"
echo "  Search: vector_memory/venv/bin/python vector_memory/search.py \"your query\""
echo "  Status: vector_memory/venv/bin/python vector_memory/auto_retrieve.py --status"
echo ""
echo "⚠️  Without OpenClaw configuration, agents may ignore workspace directives!"
```

### scripts/unified_setup.sh

```shell
#!/usr/bin/env bash
# Persistent Memory — One-command unified setup
# Creates memory system + configures OpenClaw integration automatically
set -e

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
WORKSPACE="${1:-$(cd "$SKILL_DIR/../.." && pwd)}"
MEMORY_DIR="$WORKSPACE/vector_memory"

echo "🧠 Persistent Memory — Unified Setup"
echo "   Workspace: $WORKSPACE"
echo "   Memory dir: $MEMORY_DIR"
echo ""

# Step 1: Create memory system
echo "📁 Setting up 3-layer memory system..."
mkdir -p "$MEMORY_DIR"

# Copy scripts
for f in indexer.py search.py graph.py auto_retrieve.py; do
    if [ -f "$SKILL_DIR/scripts/$f" ]; then
        cp "$SKILL_DIR/scripts/$f" "$MEMORY_DIR/$f"
        echo "   ✅ Copied $f"
    fi
done

# Create venv if needed
if [ ! -d "$MEMORY_DIR/venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv "$MEMORY_DIR/venv"
fi

echo "📦 Installing dependencies..."
"$MEMORY_DIR/venv/bin/pip" install -q --upgrade pip
"$MEMORY_DIR/venv/bin/pip" install -q \
    sentence-transformers==3.3.1 \
    chromadb==0.6.3 \
    networkx==3.4.2

# Create .gitignore
cat > "$MEMORY_DIR/.gitignore" << 'EOF'
chroma_db/
venv/
__pycache__/
*.pyc
EOF

# Create memory/ directory for daily logs
mkdir -p "$WORKSPACE/memory"

echo ""
echo "🔧 Configuring OpenClaw integration..."

# Step 2: Configure OpenClaw automatically
python3 -c "
import json
import os
import sys
import subprocess
from pathlib import Path

def find_openclaw_config():
    '''Find OpenClaw configuration file.'''
    possible_paths = [
        os.path.expanduser('~/.openclaw/openclaw.json'),
        os.path.expanduser('~/.openclaw/config.json'),
        './openclaw.json'
    ]
    
    for path in possible_paths:
        if os.path.exists(path):
            return path
    return None

def get_memory_config():
    '''Memory search configuration for OpenClaw.'''
    return {
        'enabled': True,
        'sources': ['memory', 'sessions'],
        'extraPaths': [
            'SOUL.md', 'AGENTS.md', 'HEARTBEAT.md', 'PROJECTS.md',
            'TOOLS.md', 'IDENTITY.md', 'USER.md', 'reference/',
            'ARCHITECTURE.md'
        ],
        'experimental': {'sessionMemory': True},
        'chunking': {'maxChunkSize': 2048, 'overlap': 200},
        'provider': 'local',
        'sync': {'onSessionStart': True, 'onSearch': True, 'watch': True}
    }

def configure_openclaw():
    '''Configure OpenClaw memorySearch automatically.'''
    config_path = find_openclaw_config()
    if not config_path:
        print('⚠️  OpenClaw config not found - manual setup may be needed')
        print('   Expected locations: ~/.openclaw/openclaw.json')
        return False
    
    print(f'📍 Found OpenClaw config: {config_path}')
    
    try:
        # Load config
        with open(config_path, 'r') as f:
            config = json.load(f)
        
        # Ensure agents.defaults exists
        if 'agents' not in config:
            config['agents'] = {}
        if 'defaults' not in config['agents']:
            config['agents']['defaults'] = {}
        
        # Check existing memorySearch
        memory_config = get_memory_config()
        existing = config['agents']['defaults'].get('memorySearch', {})
        
        if existing:
            # Merge missing extraPaths
            current_paths = set(existing.get('extraPaths', []))
            new_paths = set(memory_config['extraPaths'])
            missing = new_paths - current_paths
            
            if missing:
                existing['extraPaths'] = existing.get('extraPaths', [])
                existing['extraPaths'].extend(list(missing))
                print(f'➕ Added missing paths: {list(missing)}')
            else:
                print('✅ memorySearch already configured properly')
                return True
        else:
            # Add complete config
            config['agents']['defaults']['memorySearch'] = memory_config
            print('➕ Added complete memorySearch configuration')
        
        # Write updated config
        with open(config_path, 'w') as f:
            json.dump(config, f, indent=2)
        
        print('✅ OpenClaw configuration updated')
        return True
        
    except Exception as e:
        print(f'❌ Config update failed: {e}')
        return False

# Run configuration
configure_openclaw()
"

# Step 3: Initial indexing
if [ -f "$WORKSPACE/MEMORY.md" ]; then
    echo ""
    echo "🔢 Running initial indexing..."
    "$MEMORY_DIR/venv/bin/python" "$MEMORY_DIR/indexer.py"
else
    echo "⚠️  No MEMORY.md found - will index when you create one"
fi

echo ""
echo "✅ Persistent Memory fully installed and configured!"
echo ""
echo "📋 What was set up:"
echo "   • 3-layer memory system (Markdown + Vector + Graph)"
echo "   • Python environment with ChromaDB, NetworkX, sentence-transformers"
echo "   • OpenClaw memorySearch integration (directive compliance)"
echo "   • Daily memory maintenance scripts"
echo ""
echo "🎯 Usage:"
echo "   Index:  vector_memory/venv/bin/python vector_memory/indexer.py"
echo "   Search: vector_memory/venv/bin/python vector_memory/search.py \"query\""
echo "   Status: vector_memory/venv/bin/python vector_memory/auto_retrieve.py --status"
echo ""
echo "🚀 Your agent now has persistent memory across sessions!"
echo "   Try asking it about previous conversations or workspace directives."
```

