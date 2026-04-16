---
metadata.clawdbot:
  name: aura-openclaw
  description: Compile documents into knowledge bases and manage persistent AI agent memory with Aura Core
  version: 0.1.1
  author: Auralith Inc.
  homepage: https://github.com/Auralith-Inc/aura-openclaw
requires:
  env: []
files: ["scripts/*"]
---

# Aura for OpenClaw

Persistent memory and instant knowledge retrieval for your OpenClaw agent. Compile 60+ file formats into queryable `.aura` archives and give your agent a 3-tier memory that survives sessions, compaction, and restarts.

## Setup

```bash
pip install auralith-aura
```

For full document support (PDFs, DOCX, etc.):
```bash
pip install 'aura-core[all]'
```

## What It Looks Like

### Learn an entire codebase

```
You: Learn my project in ~/repos/api-service
Agent: 🔥 Compiling ~/repos/api-service...
       ✅ Compiled 847 files → api-service.aura
       Indexed: Python (312), TypeScript (201), YAML (44), Markdown (73), JSON (217)

You: How does the auth middleware handle token refresh?
Agent: Based on src/middleware/auth.ts (lines 45-89), the auth middleware
       intercepts expired JWTs by checking the `exp` claim. When expired,
       it calls `refreshTokenService.rotate()` which issues a new access
       token and sets it via the `X-Refreshed-Token` response header.
       The original request is then replayed with the new token.
```

### Compile legal docs with PII masking

```
You: Learn everything in ~/legal but mask any personal info
Agent: 🔥 Compiling with PII masking enabled...
       ✅ Compiled → legal.aura
       Masked: 23 emails, 8 phone numbers, 4 SSNs

You: What are the termination conditions in the Series A agreement?
Agent: Per series_a_term_sheet.pdf, Section 7.2 — the agreement may be
       terminated by either party with 30 days written notice if:
       (a) material breach remains uncured after 15 business days,
       (b) insolvency or bankruptcy filing, or
       (c) failure to meet the minimum revenue threshold in Schedule B...
```

### Remember facts across sessions

```
You: Remember that our production database is on us-east-1, the staging
     API key rotates every 30 days, and I prefer verbose error logs.

Agent: ✅ Written to /fact:
       • Production DB region: us-east-1
       • Staging API key rotation: 30-day cycle
       • Preference: verbose error logging

--- next day, new session ---

You: Set up the deployment config for staging
Agent: I remember your staging API key rotates every 30 days — I'll add
       a reminder comment in the config. Also setting error logging to
       verbose per your preference. Targeting us-east-1 since that's
       where your production DB lives...
```

### Track decisions across a long project

```
You: We decided to use PostgreSQL over MongoDB for the user service,
     and the team agreed on GraphQL for the public API.

Agent: ✅ Written to /episodic:
       • Architecture decision: PostgreSQL for user service (over MongoDB)
       • API decision: GraphQL for public-facing API

--- two weeks later ---

You: Wait, should we use MongoDB for the new analytics service?
Agent: Based on your earlier decision log — you chose PostgreSQL over
       MongoDB for the user service citing ACID compliance needs. The
       analytics service has different requirements (write-heavy, schema
       flexibility), so MongoDB could make sense here. Want me to draft
       a comparison?
```

## Commands

### Compile a Knowledge Base

When the user asks you to "learn", "compile", "index", or "remember" files from a directory:

```bash
python {SKILL_DIR}/scripts/compile.py <input_directory> <output_file>
```

Options:
```bash
# Mask PII before compilation
python {SKILL_DIR}/scripts/compile.py ./data knowledge.aura --pii-mask

# Filter low-quality content
python {SKILL_DIR}/scripts/compile.py ./data knowledge.aura --min-quality 0.3
```

### Query the Knowledge Base

```bash
python {SKILL_DIR}/scripts/query.py knowledge.aura "search query here"
```

### Agent Memory

Write to memory tiers:
```bash
python {SKILL_DIR}/scripts/memory.py write pad "scratch note"
python {SKILL_DIR}/scripts/memory.py write fact "verified information"
python {SKILL_DIR}/scripts/memory.py write episodic "session event"
```

Search and manage memory:
```bash
python {SKILL_DIR}/scripts/memory.py query "search query"
python {SKILL_DIR}/scripts/memory.py list
python {SKILL_DIR}/scripts/memory.py usage
python {SKILL_DIR}/scripts/memory.py prune --before 2026-01-01
python {SKILL_DIR}/scripts/memory.py end-session
```

## Memory Tiers

| Tier | What It Stores | Lifecycle |
|------|---------------|-----------|
| **`/pad`** | Working notes, scratch space, in-progress thinking | Transient — cleared between sessions |
| **`/episodic`** | Session transcripts, decisions, conversation history | Auto-archived — retained for reference |
| **`/fact`** | Verified facts, user preferences, learned rules | Persistent — survives indefinitely |

## Supported File Types

Documents: PDF, DOCX, DOC, RTF, ODT, EPUB, TXT, HTML, PPTX, EML
Data: CSV, TSV, XLSX, XLS, Parquet, JSON, JSONL, YAML, TOML
Code: Python, JavaScript, TypeScript, Rust, Go, Java, C/C++, and 20+ more
Markup: Markdown (.md), reStructuredText, LaTeX

## External Endpoints

| URL | Data Sent |
|-----|-----------|
| None | None |

This skill makes **zero network requests**. All processing is local.

## Security & Privacy

- **No data leaves your machine.** All compilation and memory operations run locally.
- The `.aura` format uses `safetensors` (no pickle) — no arbitrary code execution risk.
- Memory files are stored locally at `~/.aura/memory/`.
- No environment variables or API keys are required.
- No telemetry, analytics, or usage reporting.

## Model Invocation Note

This skill is autonomously invoked by the agent as part of its normal operation. The agent decides when to compile documents and manage memory based on user requests. You can disable autonomous invocation in your OpenClaw settings.

## Trust Statement

By using this skill, **no data is sent to any external service**. All processing happens on your local machine. Only install this skill if you trust [Auralith Inc.](https://auralith.org) and have reviewed the source code at [GitHub](https://github.com/Auralith-Inc/aura-openclaw).

## Notes

- Memory uses a Two-Speed WAL: instant writes (~0.001s), background compilation to durable shards.
- For emphasis weighting and training features, see [OMNI Platform](https://omni.auralith.org).

## [Additional Markdown]

### README.md

<p align="center">
  <img src="https://raw.githubusercontent.com/Auralith-Inc/aura-core/main/logo.png" alt="Aura" width="100">
</p>

# 🔥 Aura for OpenClaw

**Persistent memory and instant knowledge retrieval for your OpenClaw agent.**

<p align="center">
  <a href="https://pypi.org/project/auralith-aura/"><img src="https://badge.fury.io/py/auralith-aura.svg" alt="PyPI"></a>
  <a href="https://opensource.org/licenses/Apache-2.0"><img src="https://img.shields.io/badge/License-Apache_2.0-blue.svg" alt="License: Apache 2.0"></a>
</p>

---

## Why Aura?

OpenClaw agents are powerful, but memory is hard. Context compaction can silently drop facts. MEMORY.md doesn't scale. Sessions start fresh.

**Aura gives your agent a real memory system:**

- ✅ **Memories persist across sessions** — facts, preferences, and decisions survive restarts
- ✅ **No context window pollution** — memory lives outside the prompt, retrieved on demand
- ✅ **Scales to thousands of documents** — compiled into indexed `.aura` archives, not flat markdown
- ✅ **Instant writes, zero blocking** — sub-millisecond write-ahead log means your agent is never waiting
- ✅ **Compile any file format** — PDFs, DOCX, code, spreadsheets, emails — 60+ formats into one queryable archive

All processing happens **locally on your machine**. Your data stays on your hardware.

---

## 3-Tier Memory OS

Aura organizes agent memory into three purpose-built tiers:

| Tier | What It Stores | Lifecycle |
|------|---------------|-----------|
| **`/pad`** | Working notes, scratch space, in-progress thinking | Transient — cleared between sessions |
| **`/episodic`** | Session transcripts, conversation history, decisions made | Auto-archived — retained for reference |
| **`/fact`** | Verified facts, user preferences, learned rules | Persistent — survives indefinitely |

### How It Works

1. **Your agent writes to memory instantly** (~0.001s) via a write-ahead log — it's never blocked
2. **At session end**, the WAL compiles into durable `.aura` shards for fast retrieval
3. **On next session start**, your agent queries memory and picks up right where it left off

```python
from aura.memory import AuraMemoryOS

memory = AuraMemoryOS()

# Agent writes to the right tier based on context
memory.write("fact", "User prefers dark mode", source="agent")
memory.write("episodic", "Discussed deployment strategy for Q2 launch")
memory.write("pad", "TODO: check auth module for rate limiting")

# Later — search across all memory
results = memory.query("user preferences")
# → Returns: "User prefers dark mode" with metadata

# End session (compiles WAL to durable shards)
memory.end_session()
```

---

## Knowledge Compilation

Beyond memory, Aura compiles entire folders of documents into a single queryable `.aura` archive:

```
You: Learn everything in my ~/legal/ folder
Agent: 🔥 Compiling ~/legal/ → legal.aura
       ✅ Knowledge base created — documents indexed

You: What does clause 4.2 say about termination?
Agent: Based on contract_v3.pdf, clause 4.2 states...
```

Supports 60+ file formats: PDFs, DOCX, CSV, JSON, HTML, Markdown, Python, JavaScript, and more.

---

## Installation

### 1. Install Aura Core

```bash
pip install auralith-aura
```

### 2. Install the Skill

In OpenClaw, install from ClawHub or add manually:

```
/install aura-knowledge-compiler
```

Or clone this repo into your OpenClaw skills directory.

---

## Usage

### Compile Documents
```
You: Learn everything in ./docs
Agent: 🔥 Compiled → knowledge.aura
```

### Query Knowledge
```
You: How does the auth module work?
Agent: Based on auth_module.py and architecture.md...
```

### Remember Facts
```
You: Remember that I prefer dark mode and my timezone is EST
Agent: ✅ Written to /fact
```

### Recall Memory
```
You: What do you remember about me?
Agent: Found 3 results:
       [fact] User prefers dark mode, timezone EST
       [episodic] Discussed deployment strategy on 2026-02-15
       [pad] TODO: review auth module changes
```

---

## Runs Locally

- **Runs on your local hardware** — any modern laptop or desktop, your setup, your choice
- **Fully offline** — zero internet required after install
- **Cross-platform** — macOS, Windows, Linux, Python 3.8+

Your documents and memory never leave your machine.

---

## Scale Up with OMNI

Need enterprise-scale training pipelines, model fine-tuning, or production agent infrastructure? Check out [**OMNI**](https://omni.auralith.org).

---

## Links

- [Aura Core](https://github.com/Auralith-Inc/aura-core) — The compiler
- [Website](https://aura.auralith.org) — Documentation
- [OMNI Platform](https://omni.auralith.org) — Enterprise scale
- [PyPI](https://pypi.org/project/auralith-aura/) — Install

---

<p align="center">
Made with ❤️ by <a href="https://auralith.org">Auralith Inc.</a>
</p>


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "auralithinc",
  "slug": "aura-openclaw",
  "displayName": "Aura for OpenClaw",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771305862285,
    "commit": "https://github.com/openclaw/skills/commit/bbbfeb378378b85039139b8ae1e2c593f933c261"
  },
  "history": []
}
```

### scripts/compile.py

```python
#!/usr/bin/env python3
"""Aura Compile Script for OpenClaw Integration.

Compiles a directory of files into an .aura knowledge base.
Used as an OpenClaw skill action.

Security Manifest:
    Environment Variables: None
    External Endpoints: None
    Local Files Read: User-specified input directory
    Local Files Written: User-specified .aura output file

Usage:
    python compile.py <input_dir> <output_file> [--pii-mask] [--min-quality 0.3]
"""

import sys


def main():
    if len(sys.argv) < 3:
        print("Usage: python compile.py <input_dir> <output.aura>")
        print("  Options:")
        print("    --pii-mask         Mask PII before compilation")
        print("    --min-quality 0.3  Filter low-quality content")
        sys.exit(1)

    input_dir = sys.argv[1]
    output_file = sys.argv[2]

    # Parse optional flags
    pii_mask = "--pii-mask" in sys.argv
    min_quality = None
    if "--min-quality" in sys.argv:
        idx = sys.argv.index("--min-quality")
        if idx + 1 < len(sys.argv):
            try:
                min_quality = float(sys.argv[idx + 1])
            except ValueError:
                print("❌ --min-quality must be a number (e.g., 0.3)")
                sys.exit(1)

    print(f"🔥 Compiling: {input_dir} → {output_file}")

    try:
        from aura.compiler import compile_directory

        kwargs = {}
        if pii_mask:
            kwargs["pii_mask"] = True
        if min_quality is not None:
            kwargs["min_quality"] = min_quality

        compile_directory(input_dir, output_file, **kwargs)
        print(f"✅ Compiled successfully → {output_file}")

    except ImportError:
        print("❌ aura-core not found. Install with: pip install auralith-aura")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Compilation failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/memory.py

```python
#!/usr/bin/env python3
"""Aura Memory Management Script for OpenClaw Integration.

Provides memory lifecycle commands for AI agents:
  - Write to memory tiers (/pad, /episodic, /fact)
  - List compiled memory shards  
  - Prune old/unwanted memories
  - Show storage usage

Security Manifest:
    Environment Variables: None
    External Endpoints: None
    Local Files Read: ~/.aura/memory/ (memory shards)
    Local Files Written: ~/.aura/memory/ (memory shards, WAL)

Usage:
    python memory.py write <namespace> <content>
    python memory.py list
    python memory.py prune --before 2026-01-01
    python memory.py usage
    python memory.py end-session
"""

import sys
import argparse
from aura.memory import AuraMemoryOS


def main():
    parser = argparse.ArgumentParser(
        description='Aura Memory Management for OpenClaw',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Namespaces:
    /pad       Working notes, scratch space
    /episodic  Session logs, conversation history
    /fact      Verified facts, persistent knowledge

Examples:
    python memory.py write pad "User prefers dark mode"
    python memory.py write fact "API key rotates monthly"
    python memory.py list
    python memory.py usage
    python memory.py prune --before 2026-01-01
    python memory.py end-session
"""
    )
    
    subparsers = parser.add_subparsers(dest='action', help='Memory actions')
    
    # Write
    write_parser = subparsers.add_parser('write', help='Write to a memory tier')
    write_parser.add_argument('namespace', choices=['pad', 'episodic', 'fact'],
                             help='Memory namespace')
    write_parser.add_argument('content', type=str, help='Content to remember')
    write_parser.add_argument('--source', type=str, default='agent',
                             help='Source of the memory (default: agent)')
    write_parser.add_argument('--tags', type=str, nargs='*', default=[],
                             help='Optional tags for classification')
    
    # List
    subparsers.add_parser('list', help='List all memory shards')
    
    # Prune
    prune_parser = subparsers.add_parser('prune', help='Prune memory shards')
    prune_parser.add_argument('--before', type=str, help='Delete shards before date (YYYY-MM-DD)')
    prune_parser.add_argument('--id', type=str, help='Delete specific shard by ID')
    
    # Usage
    subparsers.add_parser('usage', help='Show memory storage usage')
    
    # End session
    subparsers.add_parser('end-session', help='End current session and flush WALs')
    
    # Query
    query_parser = subparsers.add_parser('query', help='Search memory')
    query_parser.add_argument('query_text', type=str, help='Search query')
    query_parser.add_argument('--namespace', type=str, default=None,
                             help='Limit search to namespace')
    query_parser.add_argument('--top-k', type=int, default=5,
                             help='Number of results (default: 5)')
    
    args = parser.parse_args()
    
    if not args.action:
        parser.print_help()
        sys.exit(1)
    
    memory = AuraMemoryOS()
    
    if args.action == 'write':
        entry = memory.write(
            namespace=args.namespace,
            content=args.content,
            source=args.source,
            tags=args.tags
        )
        print(f"✅ Written to /{args.namespace}: {entry.entry_id}")
    
    elif args.action == 'list':
        memory.list_shards()
    
    elif args.action == 'prune':
        if args.before:
            memory.prune_shards(before_date=args.before)
        elif args.id:
            memory.prune_shards(shard_ids=[args.id])
        else:
            print("Specify --before DATE or --id SHARD_ID")
            sys.exit(1)
    
    elif args.action == 'usage':
        memory.show_usage()
    
    elif args.action == 'end-session':
        memory.end_session()
    
    elif args.action == 'query':
        results = memory.query(
            query_text=args.query_text,
            namespace=args.namespace,
            top_k=args.top_k
        )
        if results:
            print(f"🔍 Found {len(results)} result(s):\n")
            for i, r in enumerate(results, 1):
                print(f"  {i}. [{r['namespace']}] (score: {r['score']:.2f})")
                print(f"     {r['content'][:120]}...")
                print(f"     Source: {r['source']}  |  {r['timestamp']}")
                print()
        else:
            print("No results found.")


if __name__ == "__main__":
    main()
```

### scripts/query.py

```python
#!/usr/bin/env python3
"""Aura Query Script for OpenClaw Integration.

Searches through an .aura knowledge base for relevant documents.
Also supports searching agent memory via the Memory OS.

Security Manifest:
    Environment Variables: None
    External Endpoints: None
    Local Files Read: User-specified .aura file, ~/.aura/memory/
    Local Files Written: None

Usage:
    python query.py <aura_file> <search_query>
    python query.py --memory <search_query>
"""

import sys


def query_aura_file(aura_file, query):
    """Search a compiled .aura knowledge base."""
    try:
        from aura.rag import AuraRAGLoader
    except ImportError:
        print("❌ aura-core not installed. Run: pip install auralith-aura")
        sys.exit(1)

    loader = AuraRAGLoader(aura_file)

    print(f"🔍 Searching '{aura_file}' for: {query}")
    print(f"📦 Archive contains {len(loader)} documents")
    print("-" * 60)

    query_lower = query.lower()
    results = []

    for doc_id, text, meta in loader.iterate_texts():
        if not text:
            continue
        text_lower = text.lower()
        score = sum(1 for word in query_lower.split() if word in text_lower)
        if score > 0:
            results.append((score, doc_id, text, meta))

    results.sort(key=lambda x: x[0], reverse=True)

    if not results:
        print("No matching documents found.")
        loader.close()
        return

    for i, (score, doc_id, text, meta) in enumerate(results[:5], 1):
        source = meta.get("source", doc_id)
        preview = text[:300].replace("\n", " ").strip()
        print(f"\n📄 [{i}] {source} (relevance: {score})")
        print(f"   {preview}...")

    print(f"\n✅ Found {len(results)} matching documents (showing top 5)")
    loader.close()


def query_memory(query, namespace=None, top_k=5):
    """Search agent memory via the Memory OS."""
    try:
        from aura.memory import AuraMemoryOS
    except ImportError:
        print("❌ aura-core not installed. Run: pip install auralith-aura")
        sys.exit(1)

    memory = AuraMemoryOS()
    results = memory.query(query, namespace=namespace, top_k=top_k)

    if results:
        print(f"🔍 Found {len(results)} memory result(s):\n")
        for i, r in enumerate(results, 1):
            print(f"  {i}. [{r['namespace']}] (score: {r['score']:.2f})")
            print(f"     {r['content'][:200]}...")
            print(f"     Source: {r['source']}  |  {r['timestamp']}")
            print()
    else:
        print("No matching memories found.")


def main():
    if len(sys.argv) < 3:
        print("Usage:")
        print("  python query.py <aura_file> <search_query>")
        print("  python query.py --memory <search_query>")
        print()
        print("Examples:")
        print('  python query.py knowledge.aura "contract termination clause"')
        print('  python query.py --memory "user preferences"')
        sys.exit(1)

    if sys.argv[1] == "--memory":
        query = " ".join(sys.argv[2:])
        query_memory(query)
    else:
        aura_file = sys.argv[1]
        query = " ".join(sys.argv[2:])
        query_aura_file(aura_file, query)


if __name__ == "__main__":
    main()
```

