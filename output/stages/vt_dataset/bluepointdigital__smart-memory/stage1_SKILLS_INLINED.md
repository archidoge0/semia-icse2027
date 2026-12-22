---
name: smart-memory
description: Context-aware memory for AI agents with dual retrieval modes — fast vector search or curated Focus Agent synthesis. SQLite backend, zero configuration, local embeddings.
---

# Smart Memory v2.1 - Focus Agent Edition

**Drop-in replacement for OpenClaw's memory system** with superior search quality and optional curated retrieval via Focus Agent.

## Features

- **Hybrid Search**: Combines FTS5 keyword search (BM25) with semantic vector search
- **Focus Agent**: Multi-pass curation for complex queries (retrieve → rank → synthesize)
- **Dual Modes**: Fast (direct) or Focus (curated) — toggle anytime
- **SQLite Backend**: Single-file database, no external services
- **100% Local**: Embeddings run locally with Transformers.js (no API keys)
- **Auto-Optimization**: Uses sqlite-vec when available for native vector ops
- **Zero Configuration**: Works immediately after install

## Installation

```bash
npx clawhub install smart-memory
```

Or from ClawHub: https://clawhub.ai/BluePointDigital/smart-memory

## Quick Start

### 1. Sync Memory
```bash
node smart-memory/smart_memory.js --sync
```

### 2. Search (Fast Mode - Default)
```bash
node smart-memory/smart_memory.js --search "James values principles"
```

### 3. Enable Focus Mode (Curated Retrieval)
```bash
node smart-memory/smart_memory.js --focus
node smart-memory/smart_memory.js --search "complex decision about project direction"
```

### 4. Disable Focus Mode
```bash
node smart-memory/smart_memory.js --unfocus
```

## Search Modes

### Fast Mode (Default)
Direct vector similarity search. Best for:
- Simple lookups
- Quick fact retrieval
- Routine queries

```bash
node smart-memory/smart_memory.js --search "git remote"
```

### Focus Mode (Curated)
Multi-pass curation via Focus Agent. Best for:
- Complex decisions
- Multi-fact synthesis
- Planning and strategy
- Comparing options

```bash
node smart-memory/smart_memory.js --focus
node smart-memory/smart_memory.js --search "What did we decide about BluePointDigital architecture?"
```

**How Focus Mode Works:**
1. **Retrieve** 20+ chunks (broad net)
2. **Rank** by weighted relevance (vector + term matching + source boost)
3. **Synthesize** into coherent narrative
4. **Deliver** structured context with confidence scores

## How It Works

### Hybrid Search Algorithm

1. **FTS5** finds exact keyword matches (BM25 ranking)
2. **Vector search** finds semantic matches (cosine similarity)
3. **Merged results** using weighted scoring:
   - 70% vector score + 30% keyword score
   - Catches both "what you mean" and "exact tokens"

### Focus Agent Curation

When enabled, searches go through additional processing:

```
Query: "What did we decide about BluePointDigital?"

┌─────────────────┐
│  Retrieve 20+   │  ← Vector similarity
│    chunks       │
└────────┬────────┘
         ▼
┌─────────────────┐
│   Weighted      │  ← Term matching
│    Ranking      │    Source boosting
│                 │    Recency boost
└────────┬────────┘
         ▼
┌─────────────────┐
│   Select Top 5  │  ← Threshold filtering
└────────┬────────┘
         ▼
┌─────────────────┐
│   Synthesize    │  ← Group by source
│   Narrative     │    Extract key facts
└────────┬────────┘
         ▼
    Structured output with confidence
```

## Tools

### memory_search
```javascript
memory_search({
    query: "deployment configuration",
    maxResults: 5
})
```

Returns (Fast Mode):
```json
{
    "query": "deployment configuration",
    "mode": "fast",
    "results": [
        {
            "path": "MEMORY.md",
            "from": 42,
            "lines": 8,
            "score": 0.89,
            "snippet": "..."
        }
    ]
}
```

Returns (Focus Mode):
```json
{
    "query": "deployment configuration",
    "mode": "focus",
    "confidence": 0.87,
    "sources": ["MEMORY.md", "memory/2026-02-05.md"],
    "synthesis": "Relevant context for: \"deployment configuration\"\n\nFrom MEMORY.md:\n  • Docker setup uses docker-compose...\n  • Production deployment on AWS...\n\nFrom memory/2026-02-05.md:\n  • Decided to use Railway instead...",
    "facts": [
        {
            "content": "Docker setup uses docker-compose...",
            "source": "MEMORY.md",
            "lines": "42-50",
            "confidence": 0.89
        }
    ]
}
```

### memory_get
```javascript
memory_get({
    path: "MEMORY.md",
    from: 42,
    lines: 10
})
```

### memory_mode (Focus Toggle)
```javascript
memory_mode('focus')    // Enable curated retrieval
memory_mode('fast')     // Disable curated retrieval
memory_mode()           // Get current mode status
```

## CLI Commands

```bash
# Sync memory files
node smart_memory.js --sync

# Search (uses current mode)
node smart_memory.js --search "query" [--max-results N]

# Search with mode override
node smart_memory.js --search "query" --focus
node smart_memory.js --search "query" --fast

# Toggle modes
node smart_memory.js --focus      # Enable focus mode
node smart_memory.js --unfocus    # Disable focus mode
node smart_memory.js --fast       # Same as --unfocus

# Check status
node smart_memory.js --status     # Database stats + current mode
node smart_memory.js --mode       # Current mode details

# Focus agent only
node focus_agent.js --search "query"
node focus_agent.js --suggest "query"  # Check if focus recommended

# Mode management
node memory_mode.js focus
node memory_mode.js unfocus
node memory_mode.js status
```

## Performance

| Feature | Fallback | With sqlite-vec |
|---------|----------|-----------------|
| Keyword search | FTS5 (native) | FTS5 (native) |
| Vector search | JS cosine | Native KNN |
| Focus curation | +50-100ms | +50-100ms |
| Speed | ~100 chunks/sec | ~10,000 chunks/sec |
| Memory | All in RAM | DB handles it |

## When to Use Focus Mode

Use `--focus` or enable focus mode when:
- Query involves multiple related concepts
- You need synthesized context, not raw chunks
- Making decisions that require understanding relationships
- Summarizing project history
- Comparing options mentioned in different files

Don't use focus mode when:
- Quick fact lookup (phone number, command syntax)
- You need exact text matches
- Latency matters more than context quality

## Installation: sqlite-vec (Optional)

For best performance, install sqlite-vec:

```bash
# macOS
brew install sqlite-vec

# Ubuntu/Debian
# Download from https://github.com/asg017/sqlite-vec/releases
# Place vec0.so in ~/.local/lib/ or /usr/local/lib/
```

Without it: Works fine, just slower on large databases.

## File Structure

```
smart-memory/
├── smart_memory.js      # Main CLI
├── focus_agent.js       # Curated retrieval engine
├── memory_mode.js       # Mode toggle commands
├── memory.js            # OpenClaw wrapper
├── db.js                # SQLite layer
├── search.js            # Hybrid search
├── chunker.js           # Token-based chunking
├── embed.js             # Transformers.js embeddings
└── vector-memory.db     # SQLite database (auto-created)
```

## Environment Variables

```bash
MEMORY_DIR=/path/to/memory        # Default: ./memory
MEMORY_FILE=/path/to/MEMORY.md    # Default: ./MEMORY.md
MEMORY_DB_PATH=/path/to/db.sqlite # Default: ./vector-memory.db
```

## Comparison: v1 vs v2 vs v2.1

| | v1 (JSON) | v2 (SQLite) | v2.1 (Focus Agent) |
|--|-----------|-------------|-------------------|
| Search | Vector only | Hybrid (BM25 + Vector) | Hybrid + Focus Curation |
| Storage | JSON file | SQLite | SQLite |
| Scale | ~1000 chunks | Unlimited | Unlimited |
| Keyword match | Weak | Strong (FTS5) | Strong (FTS5) |
| Context curation | No | No | Yes (toggle) |
| Setup | Zero config | Zero config | Zero config |

## License

MIT

## [Additional Markdown]

### AGENTS.md

## Memory Recall - Vector Memory Skill

Before answering questions about prior work, decisions, dates, people, preferences, or todos:

1. **Run memory_search** with relevant query
   ```javascript
   const results = await memory_search("what we discussed about projects", 5);
   ```

2. **Use memory_get** to pull full context if needed
   ```javascript
   const fullContent = memory_get("MEMORY.md", 1, 20);
   ```

3. **If low confidence after search**, say you checked
   > "I searched my memory but don't see specific notes about this topic."

### When to Search

**Always search before:**
- Answering questions about past conversations
- Referencing previous decisions
- Recalling user preferences
- Continuing work on prior projects
- Summarizing what was discussed

**Search queries should be:**
- Natural language (e.g., "James values and principles")
- Conceptual (e.g., "Nyx origin story")
- Not just keywords (semantic search understands meaning)

### How It Works

This agent uses **vector memory** with automatic fallback:

1. **If synced:** Uses neural embeddings for semantic search
   - Finds conceptually related content
   - Understands synonyms ("principles" finds "values")
   - Better relevance, more context

2. **If not synced:** Uses built-in keyword search
   - Works immediately after install
   - No configuration needed
   - Graceful fallback

3. **Sync to improve:**
   ```bash
   node vector-memory/smart_memory.js --sync
   ```

### Memory Structure

```
workspace/
├── MEMORY.md              # Curated long-term memory
└── memory/
    ├── logs/              # Daily logs (YYYY-MM-DD.md)
    ├── projects/          # Project-specific notes
    ├── decisions/         # Important choices
    └── lessons/           # Mistakes learned
```

### Verification

Test that memory is working:
```bash
node vector-memory/smart_memory.js --test
```

Expected: Shows vector status, chunk count, and confirms search functional.

### Troubleshooting

| Issue | Solution |
|-------|----------|
| "Vector not ready" | Run: `node vector-memory/smart_memory.js --sync` |
| No results | Check that MEMORY.md or memory/ files exist |
| First sync slow | Normal - downloading ~80MB model |
| Search irrelevant | Sync again after editing memory files |

---

*Part of Vector Memory skill for OpenClaw*
*100% local semantic search with zero configuration*

### CHANGELOG.md

# Changelog

## [2.1.2] - 2026-02-06

### Security
- **CRITICAL**: Fixed path traversal vulnerabilities in multiple files:
  - `memory.js`: `memoryGet()` function
  - `vector_memory_local.js`: `getFullContent()` function
- Added path resolution validation to ensure all file access stays within workspace
- Added allowlist check to restrict access to `MEMORY.md`, `memory/*.md`, and `.hot_memory.md` only
- Blocks attempts like `../../../etc/passwd` or nested traversal patterns

## [2.1.1] - 2026-02-05

### Added
- AGENTS.md template for memory recall instructions
- MEMORY_STRUCTURE.md with directory organization guide
- Test script (`--test` command) for verification
- Troubleshooting table in README
- Better onboarding documentation

## [2.1.0] - 2026-02-04

### Added
- Smart wrapper with automatic fallback (vector → built-in)
- Zero-configuration philosophy
- Graceful degradation when vector not ready

## [2.0.0] - 2026-02-04

### Added
- 100% local embeddings using `all-MiniLM-L6-v2` via Transformers.js
- No API calls required
- Semantic chunking (by headers, not just lines)
- Cosine similarity scoring
- JSON storage for personal-scale use
- OpenClaw skill manifest
- Programmatic API wrapper (`memory.js`)

### Changed
- Replaced word-frequency embeddings with neural embeddings
- Improved retrieval quality significantly
- Better chunking strategy (semantic boundaries)

## [1.0.0] - 2026-02-04

### Added
- Initial version with word-frequency embeddings
- Simple JSON storage
- Basic CLI interface
- pgvector support (Docker-based)

### Notes
- Word-frequency method works but has limited semantic understanding
- Neural embeddings (v2) recommended for production use

### MEMORY_STRUCTURE.md

# Suggested Memory Structure

Keep your memory organized for better retrieval:

```
workspace/
├── MEMORY.md                 # Curated long-term (the good stuff)
│   ├── Origin Story
│   ├── Core Values/Principles
│   ├── Active Projects
│   ├── Important Decisions
│   └── Key Relationships
│
└── memory/
    ├── logs/                 # Daily activity logs
    │   └── YYYY-MM-DD.md
    │
    ├── projects/             # Project-specific context
    │   ├── project-alpha.md
    │   └── website-redesign.md
    │
    ├── decisions/            # Important choices made
    │   └── YYYY-MM-decisions.md
    │
    ├── lessons/              # Mistakes and learnings
    │   └── mistakes-learned.md
    │
    └── people/               # Contact preferences, context
        └── contacts.md
```

## Quick Templates

### Daily Log (memory/logs/YYYY-MM-DD.md)
```markdown
# 2026-02-05 — Daily Log

## 09:00 — Project Kickoff
- Discussed architecture with James
- Decision: Use React for frontend
- Follow-up: Research state management

## 14:00 — Code Review
- Reviewed PR #42
- Learned: Prefer async/await over callbacks
```

### Project Note (memory/projects/[name].md)
```markdown
# Project Alpha

## Goal
Build X to solve Y

## Decisions
- Tech stack: React + Node
- Hosting: Vercel

## Status
In progress - 60% complete

## Next Steps
- [ ] Implement auth
- [ ] Design database schema
```

### Decision Log (memory/decisions/YYYY-MM.md)
```markdown
# February 2026 Decisions

## 2026-02-05 — Frontend Framework
**Decision:** Use React instead of Vue
**Context:** Team has more React experience
**Consequences:** Faster development, easier hiring
```

## Why This Structure?

| Directory | Purpose | Search Benefit |
|-----------|---------|----------------|
| `logs/` | Raw daily activity | "What did we do Tuesday?" |
| `projects/` | Project context | "What's the status of Alpha?" |
| `decisions/` | Important choices | "Why did we choose React?" |
| `lessons/` | Mistakes learned | "What went wrong last time?" |
| `people/` | Contact context | "What's James's preference?" |

## Sync After Organizing

After restructuring:
```bash
node vector-memory/smart_memory.js --sync
```

This re-indexes everything for optimal search.

### README.md

# Smart Memory for OpenClaw

**Context-aware memory system with dual retrieval modes** — fast vector search when you need speed, curated Focus Agent when you need depth.

```bash
# Install and it just works
npx clawhub install smart-memory

# Optional: sync for better quality
node smart-memory/smart_memory.js --sync
```

## ✨ The Magic

**Same function call. Two modes. You choose.**

```javascript
// Fast mode (default): Direct vector search
memory_search("User principles values")

// Focus mode: Multi-pass curation for complex decisions
memory_mode('focus')
memory_search("What did we decide about the architecture?")
```

| Mode | Best For | How It Works |
|------|----------|--------------|
| **Fast** | Quick lookups, facts | Direct vector similarity (~10ms) |
| **Focus** | Decisions, synthesis | Retrieve → Rank → Synthesize (~100ms) |

## 🚀 Quick Start

### From ClawHub (Recommended)
```bash
npx clawhub install smart-memory
```
Done. `memory_search` now works with automatic mode selection.

### From GitHub
```bash
curl -sL https://raw.githubusercontent.com/BluePointDigital/smart-memory/main/install.sh | bash
```

### Manual
```bash
git clone https://github.com/BluePointDigital/smart-memory.git
cd smart-memory/smart-memory && npm install
```

## 🎯 How It Works

### Dual Retrieval Modes

```
User searches
      │
      ▼
┌─────────────┐
│  Fast Mode? │
└──────┬──────┘
   Yes │    │ No (Focus Mode)
      ▼     ▼
┌────────┐ ┌─────────────┐
│ Vector │ │ Retrieve 20+│
│ Search │ │ chunks      │
└────┬───┘ └──────┬──────┘
     │            ▼
     │     ┌─────────────┐
     │     │ Rank &      │
     │     │ Synthesize  │
     │     └──────┬──────┘
     │            ▼
     │     ┌─────────────┐
     │     │ Curated     │
     │     │ Narrative   │
     └─────┴──────┬──────┘
                  ▼
           ┌────────────┐
           │  Results   │
           └────────────┘
```

### Zero Config Philosophy
1. **Install** → Works immediately (built-in fallback)
2. **Sync** → Gets better (vector embeddings)
3. **Choose mode** → Fast for speed, Focus for depth
4. **Use** → Always best available

## 🎛️ Toggle Modes

```bash
# Enable Focus mode (curated retrieval)
node smart-memory/smart_memory.js --focus

# Disable Focus mode (back to fast)
node smart-memory/smart_memory.js --unfocus

# Check current mode
node smart-memory/smart_memory.js --mode
```

## 📊 Before & After

| Query | Without Skill | With Skill (Fast) | With Skill (Focus) |
|-------|--------------|-------------------|-------------------|
| "User collaboration style" | ⚠️ Weak | ✅ Better | ✅ "work with me, not just for me" + context |
| "What did we decide?" | ⚠️ Scattered | ✅ Related chunks | ✅ Synthesized decision narrative |
| "Compare options A and B" | ⚠️ Manual work | ✅ Related hits | ✅ Structured comparison with sources |

## 🛠️ Usage

### In OpenClaw

```javascript
// Fast search (default)
const results = await memory_search("deployment config", 5);

// Enable focus for complex queries
memory_mode('focus');
const deepResults = await memory_search("architecture decisions", 5);
// Returns: { synthesis, facts, sources, confidence }
```

### CLI

```bash
# Search (uses current mode)
node smart-memory/smart_memory.js --search "your query"

# Search with mode override
node smart-memory/smart_memory.js --search "your query" --focus
node smart-memory/smart_memory.js --search "your query" --fast

# Toggle modes
node smart-memory/smart_memory.js --focus      # Enable focus
node smart-memory/smart_memory.js --unfocus    # Disable focus

# Check status
node smart-memory/smart_memory.js --status
```

## 📁 What's Included

```
smart-memory/
├── smart_memory.js        ← Main entry (auto-selects mode)
├── focus_agent.js         ← Curated retrieval engine
├── memory_mode.js         ← Mode toggle commands
├── db.js                  ← SQLite + hybrid search
├── memory.js              ← OpenClaw wrapper
├── package.json           ← Dependencies
└── references/
    ├── integration.md     ← Setup guide
    └── pgvector.md        ← Scale guide

skills/
└── vector-memory/         ← OpenClaw skill manifest
    ├── skill.json
    └── README.md
```

## 🔧 Requirements

- Node.js 18+
- ~80MB disk space (for model, cached after download)
- OpenClaw (or any Node.js agent)

## 🎛️ Tools

| Tool | Purpose |
|------|---------|
| `memory_search` | Smart search with mode awareness |
| `memory_get` | Retrieve full content |
| `memory_sync` | Index for vector search |
| `memory_mode` | Toggle fast/focus modes |
| `memory_status` | Check mode and database stats |

## 🔄 Auto-Sync (Optional)

Add to `HEARTBEAT.md`:
```bash
if [ -n "$(find memory MEMORY.md -newer smart-memory/.last_sync 2>/dev/null)" ]; then
    node smart-memory/smart_memory.js --sync && touch smart-memory/.last_sync
fi
```

## 📈 Performance

| Mode | Quality | Speed | Best For |
|------|---------|-------|----------|
| Fast | ⭐⭐⭐⭐ | ~10ms | Quick lookups, facts |
| Focus | ⭐⭐⭐⭐⭐ | ~100ms | Decisions, synthesis, planning |

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| **"Vector not ready"** | Run: `node smart_memory.js --sync` |
| **No results found** | Check that MEMORY.md exists; try broader query |
| **First sync slow** | Normal - downloading ~80MB model; subsequent syncs fast |
| **Focus mode too slow** | Switch to fast: `node smart_memory.js --unfocus` |
| **Want pure built-in?** | Don't sync - built-in always available as fallback |

## 🧪 Verify Installation

```bash
node smart-memory/smart_memory.js --status
```

Checks: dependencies, vector index, search functionality, memory files, current mode.

## 📋 For Agent Developers

Add to your `AGENTS.md`:
```markdown
## Memory Recall
Before answering about prior work, decisions, preferences:
1. Run memory_search with relevant query
2. Use memory_get for full context
3. Enable focus mode for complex decisions: memory_mode('focus')
4. If low confidence, say you checked
```

See full template in `AGENTS.md`.

## 🗂️ Suggested Memory Structure

```
workspace/
├── MEMORY.md              # Curated long-term memory
└── memory/
    ├── logs/              # Daily activity (YYYY-MM-DD.md)
    ├── projects/          # Project-specific notes
    ├── decisions/         # Important choices
    └── lessons/           # Mistakes learned
```

See `MEMORY_STRUCTURE.md` for templates.

## 🔗 Links

- **GitHub**: https://github.com/BluePointDigital/smart-memory
- **ClawHub**: https://clawhub.ai/BluePointDigital/smart-memory
- **Issues**: https://github.com/BluePointDigital/smart-memory/issues

## 📜 License

MIT

## 🙏 Acknowledgments

- Embeddings: [Xenova Transformers](https://github.com/xenova/transformers.js)
- Model: `sentence-transformers/all-MiniLM-L6-v2`
- Inspired by OpenClaw's memory system and Cognee's knowledge graphs

### skills/vector-memory/README.md

# Vector Memory Skill

Smart memory search with **zero configuration**. Automatically uses semantic vector embeddings when available, falls back to built-in search otherwise.

## 🎯 How It Works

```
┌─────────────────┐
│  User searches  │
└────────┬────────┘
         │
    ┌────▼────┐
    │ Vector  │ ←── Semantic understanding
    │ ready?  │     (synonyms, concepts)
    └────┬────┘
    Yes  │  No
    ┌────┘  └────┐
    ▼            ▼
┌────────┐  ┌──────────┐
│ Vector │  │ Built-in │ ←── Keyword matching
│ Search │  │ Search   │     (fallback)
└────────┘  └──────────┘
    │            │
    └──────┬─────┘
           ▼
    ┌──────────────┐
    │ Return results│
    └──────────────┘
```

**No setup required.** Install the skill and `memory_search` immediately works—just better when you sync.

## 🚀 Installation

### From ClawHub
```bash
npx clawhub install vector-memory
```

### From GitHub
```bash
curl -sL https://raw.githubusercontent.com/YOUR_USERNAME/vector-memory-openclaw/main/install.sh | bash
```

### Manual
```bash
git clone https://github.com/YOUR_USERNAME/vector-memory-openclaw.git
cd vector-memory-openclaw/vector-memory && npm install
```

## ✨ What You Get

### Immediate (No Sync Required)
- `memory_search` works with built-in keyword search
- `memory_get` retrieves full content
- All standard memory operations functional

### After First Sync (Recommended)
```bash
node vector-memory/smart_memory.js --sync
```

- **Semantic search** - "principles" finds "values"
- **Concept matching** - "values" finds "principles"
- **Better relevance** - Neural embeddings understand meaning

## 🛠️ Tools

### memory_search
**Automatically selects best method**

```javascript
// Works immediately (uses built-in)
memory_search("James values")

// Works better after sync (uses vector)
memory_search("James values")  // Same call, better results!
```

**Parameters:**
- `query` (string): What to search for
- `max_results` (number): Max results (default: 5)

**Returns:** Array of matches with path, lines, score, snippet

### memory_get
Get full content from a file.

```javascript
memory_get("MEMORY.md", 1, 20)  // Get lines 1-20
```

### memory_sync
Index memory files for vector search.

```bash
node vector-memory/smart_memory.js --sync
```

Run this after editing memory files.

### memory_status
Check which method is active.

```bash
node vector-memory/smart_memory.js --status
```

## 📊 Comparison

| Query | Before (Built-in) | After (Vector) |
|-------|------------------|----------------|
| "James principles" | ⚠️ Weak matches | ✅ "What He Values" section |
| "Nyx origin" | ⚠️ Literal match | ✅ "The Transfer" section |
| "values beliefs" | ⚠️ Weak match | ✅ Strong semantic match |

**Same function call. Better results after sync.**

## 🔧 How to Use

### In OpenClaw
Just use `memory_search` normally:

```javascript
// This automatically uses best available method
const results = await memory_search("what did we discuss about projects");
```

### CLI
```bash
# Search (auto-selects method)
node vector-memory/smart_memory.js --search "your query"

# Force check status
node vector-memory/smart_memory.js --status

# Sync for better results
node vector-memory/smart_memory.js --sync
```

## 🔄 Auto-Sync (Optional)

Add to `HEARTBEAT.md`:
```bash
# Sync memory if files changed
if [ -n "$(find memory MEMORY.md -newer vector-memory/.last_sync 2>/dev/null)" ]; then
    node vector-memory/smart_memory.js --sync
    touch vector-memory/.last_sync
fi
```

## 📁 File Structure

```
vector-memory/
├── smart_memory.js           ← Main entry (auto-selects method)
├── vector_memory_local.js    ← Vector implementation
├── memory.js                 ← OpenClaw wrapper
└── package.json
```

**You only need to call `smart_memory.js`** - it handles everything.

## 🎯 Zero-Config Philosophy

1. **Install** → Works immediately (built-in fallback)
2. **Sync** → Gets better (vector embeddings)
3. **Use** → Always best available method

No configuration files. No environment variables. No manual switching.

## 🐛 Troubleshooting

**"Vector not ready" in status**
- Normal on first install. Run `--sync` to index.

**Search returns few results**
- May be using built-in fallback. Run `--sync` for vector search.

**First sync is slow**
- Downloads ~80MB model. Subsequent syncs are fast.

**Want to force built-in search?**
- Just don't sync. Built-in is always available as fallback.

## 📈 Performance

| Method | Quality | Speed | Requirements |
|--------|---------|-------|--------------|
| Vector | ⭐⭐⭐⭐⭐ | ~100ms | Synced index |
| Built-in | ⭐⭐⭐ | ~10ms | None (fallback) |

Vector is used automatically when available. Built-in is instant fallback.

## 📝 Version History

- **v2.1.0** - Smart wrapper with automatic fallback
- **v2.0.0** - 100% local embeddings
- **v1.0.0** - Initial release

## 🤝 Contributing

PRs welcome! Particularly:
- Better fallback algorithms
- Additional storage backends
- Framework integrations

## 📜 License

MIT

### smart-memory/references/integration.md

# Integration Guide

## For OpenClaw Agents

### Method 1: Skill Installation

1. Copy `skills/vector-memory/` to your agent's `skills/` directory
2. Copy `vector-memory/` implementation folder
3. Install dependencies: `cd vector-memory && npm install`
4. Index memory: `node vector_memory_local.js --sync`
5. Use via skill system

### Method 2: Direct Tool Replacement

Replace built-in `memory_search` with:

```javascript
// In your agent's tools configuration
{
  "name": "memory_search",
  "command": "node /path/to/vector-memory/vector_memory_local.js --search {{query}} --max-results {{max_results}}"
}
```

### Method 3: Programmatic

```javascript
import { memorySearch, memoryGet, memorySync } from './vector-memory/memory.js';

// Search
const results = await memorySearch("James values", 5);

// Get full content
const content = memoryGet("MEMORY.md", 1, 20);

// Sync after edits
memorySync();
```

## For Other Frameworks

### LangChain (Python)

```python
from sentence_transformers import SentenceTransformer
from langchain_community.vectorstores import FAISS

model = SentenceTransformer('all-MiniLM-L6-v2')
embeddings = model.encode(texts)
vectorstore = FAISS.from_embeddings(embeddings, texts)
```

### N8N

Use Function node with `@xenova/transformers`:
```javascript
const { pipeline } = require('@xenova/transformers');
const embedder = await pipeline('feature-extraction', 'Xenova/all-MiniLM-L6-v2');
const embedding = await embedder(query, { pooling: 'mean' });
```

### Custom Agents

Core pattern:
1. Load model: `SentenceTransformer('all-MiniLM-L6-v2')`
2. Embed chunks: `model.encode(chunks)`
3. Store: JSON, SQLite, or vector DB
4. Search: Cosine similarity between query and stored embeddings
5. Return: Full content from source files

## Environment Setup

### Required
- Node.js 18+ (for OpenClaw version)
- npm or yarn

### Optional
- Docker (for pgvector version)
- OpenAI API key (for pgvector version)

## Directory Structure

```
workspace/
├── skills/
│   └── vector-memory/          # Skill manifest
│       ├── skill.json
│       └── README.md
├── vector-memory/              # Implementation
│   ├── vector_memory_local.js  # Local embeddings
│   ├── memory.js               # OpenClaw wrapper
│   ├── package.json
│   └── node_modules/
├── memory/                     # Your memory files
│   └── *.md
└── MEMORY.md                   # Main memory file
```

## Sharing Between Agents

Shareable:
- `skill.json`
- `vector_memory_local.js`
- `memory.js`
- `package.json`

Not shareable (agent-specific):
- `vectors_local.json` (rebuild per agent)
- `node_modules/` (reinstall per agent)
- `.cache/transformers/` (model downloads per agent)

## Auto-Sync

Add to heartbeat or cron:
```bash
# Sync if memory files changed
if [ -n "$(find memory MEMORY.md -newer vector-memory/.last_sync 2>/dev/null)" ]; then
    node vector-memory/vector_memory_local.js --sync
    touch vector-memory/.last_sync
fi
```

### smart-memory/references/pgvector.md

# pgvector Version

For large-scale deployments (>1000 chunks) or team use, use the pgvector version with PostgreSQL.

## Prerequisites

- Docker
- OpenAI API key (for embeddings)

## Setup

```bash
# Start pgvector
docker-compose -f docker-compose.yml up -d

# Sync memory
node vector_memory.js --sync
```

## Configuration

Environment variables:
```bash
export PG_HOST=localhost
export PG_PORT=5433
export PG_DATABASE=memory
export PG_USER=openclaw
export PG_PASSWORD=openclaw_memory_2025
export OPENAI_API_KEY=sk-...
```

## Usage

Same CLI as local version:
```bash
node vector_memory.js --search "query"
node vector_memory.js --sync
node vector_memory.js --status
```

## When to Use

| Scenario | Use |
|----------|-----|
| Personal agent | Local version |
| Team/shared | pgvector version |
| > 1000 memory chunks | pgvector version |
| Need real-time sync | pgvector version |

## Migration

To migrate from local to pgvector:
1. Set up pgvector (see above)
2. Run `node vector_memory.js --sync`
3. Point skill.json to `vector_memory.js` instead of `vector_memory_local.js`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bluepointdigital",
  "slug": "smart-memory",
  "displayName": "Smart Memory",
  "latest": {
    "version": "2.1.2",
    "publishedAt": 1770399301716,
    "commit": "https://github.com/openclaw/skills/commit/aa66418ae475a75631de0011fe7ab8865fe949cb"
  },
  "history": []
}
```

### install.sh

```shell
#!/bin/bash
# One-line installer for Smart Memory
# Usage: curl -sL https://raw.githubusercontent.com/BluePointDigital/smart-memory/main/install.sh | bash

set -e

echo "🧠 Installing Smart Memory for OpenClaw..."
echo ""

# Detect OpenClaw workspace
if [ -d "$HOME/.openclaw/workspace" ]; then
    WORKSPACE="$HOME/.openclaw/workspace"
elif [ -d "/config/.openclaw/workspace" ]; then
    WORKSPACE="/config/.openclaw/workspace"
else
    echo "❌ Could not find OpenClaw workspace"
    echo "Please run from your OpenClaw workspace directory"
    exit 1
fi

echo "📁 Found workspace: $WORKSPACE"
echo ""

# Check for Node.js
if ! command -v node &> /dev/null; then
    echo "❌ Node.js not found. Please install Node.js 18+"
    exit 1
fi

NODE_VERSION=$(node --version | cut -d'v' -f2 | cut -d'.' -f1)
if [ "$NODE_VERSION" -lt 18 ]; then
    echo "❌ Node.js version $NODE_VERSION found. Please upgrade to 18+"
    exit 1
fi

echo "✅ Node.js $(node --version) found"
echo ""

# Clone or download
echo "📥 Downloading Smart Memory..."
REPO_URL="https://github.com/BluePointDigital/smart-memory"

if command -v git &> /dev/null; then
    # Git available - clone
    cd /tmp
    rm -rf smart-memory-temp 2>/dev/null || true
    git clone --depth 1 "$REPO_URL.git" smart-memory-temp
    
    # Copy files
    cp -r smart-memory-temp/skills/vector-memory "$WORKSPACE/skills/"
    cp -r smart-memory-temp/smart-memory "$WORKSPACE/"
    rm -rf smart-memory-temp
else
    # No git - download tarball
    cd /tmp
    curl -L "$REPO_URL/archive/main.tar.gz" | tar xz
    cp -r smart-memory-main/skills/vector-memory "$WORKSPACE/skills/"
    cp -r smart-memory-main/smart-memory "$WORKSPACE/"
    rm -rf smart-memory-main
fi

echo "✅ Files installed"
echo ""

# Install dependencies
echo "📦 Installing dependencies..."
cd "$WORKSPACE/smart-memory"
npm install --silent

echo "✅ Dependencies installed"
echo ""

# Initial sync
echo "🔄 Indexing memory files..."
node smart_memory.js --sync

echo ""
echo "🎉 Installation complete!"
echo ""
echo "Quick test:"
echo "  node smart-memory/smart_memory.js --search 'test query'"
echo ""
echo "To use Focus Mode:"
echo "  node smart-memory/smart_memory.js --focus"
echo ""
echo "The memory_search tool now uses Smart Memory with dual retrieval modes!"
```

### skills/vector-memory/skill.json

```json
{
  "name": "smart-memory",
  "version": "2.1.1",
  "description": "Smart memory with hybrid search (BM25 + vectors) and Focus Agent for curated retrieval. SQLite backend, zero configuration, local embeddings.",
  "author": "Nyx",
  "tools": [
    {
      "name": "memory_search",
      "description": "Search memory files with automatic method selection. Uses vector embeddings (semantic search) if indexed, otherwise falls back to built-in keyword search. Supports Focus Mode for complex queries.",
      "command": "node {{workspace}}/smart-memory/smart_memory.js --search \"{{query}}\" --max-results {{max_results|5}}",
      "args": {
        "query": {
          "type": "string",
          "description": "The search query - natural language, concepts, or keywords",
          "required": true
        },
        "max_results": {
          "type": "number",
          "description": "Maximum number of results to return",
          "default": 5
        }
      }
    },
    {
      "name": "memory_sync",
      "description": "Sync memory files to vector index for better search quality. Run after editing memory files.",
      "command": "node {{workspace}}/smart-memory/smart_memory.js --sync"
    },
    {
      "name": "memory_status",
      "description": "Check memory system status - vector index ready, chunks indexed, last sync time, current mode.",
      "command": "node {{workspace}}/smart-memory/smart_memory.js --status"
    },
    {
      "name": "memory_mode",
      "description": "Toggle between Fast mode (direct search) and Focus mode (curated retrieval with synthesis).",
      "command": "node {{workspace}}/smart-memory/smart_memory.js --mode {{mode}}",
      "args": {
        "mode": {
          "type": "string",
          "description": "Search mode: 'fast' for direct vector search, 'focus' for curated multi-pass retrieval",
          "enum": ["fast", "focus"],
          "required": true
        }
      }
    }
  ]
}
```

### smart-memory/chunker.js

```javascript
/**
 * Token-based text chunking with overlap
 * Uses approximate word count as token proxy (~0.75 tokens/word)
 */

const TARGET_TOKENS = 300;
const OVERLAP_TOKENS = 80;
const WORDS_PER_TOKEN = 0.75;

const TARGET_WORDS = Math.round(TARGET_TOKENS * WORDS_PER_TOKEN); // ~225 words
const OVERLAP_WORDS = Math.round(OVERLAP_TOKENS * WORDS_PER_TOKEN); // ~60 words

/**
 * Split text into semantic chunks based on headers and token limits
 * @param {string} text - Full text content
 * @param {number} startLine - Starting line number (1-indexed)
 * @returns {Array<{content: string, startLine: number, endLine: number}>}
 */
export function createChunks(text, startLine = 1) {
    const lines = text.split('\n');
    const chunks = [];
    
    // First, split by headers to preserve semantic boundaries
    const sections = splitByHeaders(lines);
    
    for (const section of sections) {
        const sectionChunks = chunkSection(section.lines, section.startLine);
        chunks.push(...sectionChunks);
    }
    
    return chunks;
}

/**
 * Split lines into sections based on markdown headers
 */
function splitByHeaders(lines) {
    const sections = [];
    let currentSection = { lines: [], startLine: 1 };
    
    for (let i = 0; i < lines.length; i++) {
        const line = lines[i];
        
        // Check if this is a header line
        if (/^#{1,6}\s/.test(line)) {
            // Save previous section if it has content
            if (currentSection.lines.length > 0) {
                sections.push(currentSection);
            }
            // Start new section
            currentSection = { lines: [line], startLine: i + 1 };
        } else {
            currentSection.lines.push(line);
        }
    }
    
    // Don't forget the last section
    if (currentSection.lines.length > 0) {
        sections.push(currentSection);
    }
    
    return sections;
}

/**
 * Chunk a section into token-sized pieces with overlap
 */
function chunkSection(lines, sectionStartLine) {
    const chunks = [];
    const words = [];
    const wordLineMap = []; // Track which line each word came from
    
    // Convert lines to words with line tracking
    for (let i = 0; i < lines.length; i++) {
        const line = lines[i];
        const lineWords = line.split(/\s+/).filter(w => w.length > 0);
        
        for (const word of lineWords) {
            words.push(word);
            wordLineMap.push(sectionStartLine + i);
        }
    }
    
    if (words.length === 0) {
        return [];
    }
    
    // Create overlapping chunks
    let pos = 0;
    while (pos < words.length) {
        const endPos = Math.min(pos + TARGET_WORDS, words.length);
        
        // Get words for this chunk
        const chunkWords = words.slice(pos, endPos);
        const chunkStartLine = wordLineMap[pos];
        const chunkEndLine = wordLineMap[endPos - 1] || chunkStartLine;
        
        // Reconstruct text preserving original line breaks where possible
        const chunkContent = reconstructText(lines, chunkStartLine - sectionStartLine, chunkEndLine - sectionStartLine);
        
        chunks.push({
            content: chunkContent,
            startLine: chunkStartLine,
            endLine: chunkEndLine,
        });
        
        // Move forward with overlap
        const advance = Math.max(1, TARGET_WORDS - OVERLAP_WORDS);
        pos += advance;
        
        // Avoid infinite loop on tiny chunks
        if (endPos >= words.length) break;
    }
    
    return chunks;
}

/**
 * Reconstruct text from original lines between start and end indices
 */
function reconstructText(lines, startIdx, endIdx) {
    const selectedLines = lines.slice(startIdx, endIdx + 1);
    return selectedLines.join('\n').trim();
}

/**
 * Estimate token count from text
 * @param {string} text
 * @returns {number}
 */
export function estimateTokens(text) {
    return Math.ceil(text.split(/\s+/).filter(w => w.length > 0).length / WORDS_PER_TOKEN);
}
```

### smart-memory/db.js

```javascript
/**
 * SQLite database layer with FTS5 and optional sqlite-vec support
 */

import Database from 'better-sqlite3';
import path from 'path';
import fs from 'fs';

const DEFAULT_DB_PATH = path.join(process.cwd(), 'vector-memory.db');

// Track sqlite-vec availability
let sqliteVecAvailable = false;
let sqliteVecPath = null;

/**
 * Initialize database with schema
 * @param {string} dbPath - Path to SQLite database
 * @returns {Database}
 */
export function initDatabase(dbPath = DEFAULT_DB_PATH) {
    const dbDir = path.dirname(dbPath);
    if (!fs.existsSync(dbDir)) {
        fs.mkdirSync(dbDir, { recursive: true });
    }
    
    const db = new Database(dbPath);
    db.pragma('journal_mode = WAL'); // Better concurrency
    
    // Check for sqlite-vec extension
    checkSqliteVec(db);
    
    // Create tables
    createSchema(db);
    
    return db;
}

/**
 * Check if sqlite-vec extension is available
 */
function checkSqliteVec(db) {
    // Common paths for sqlite-vec
    const possiblePaths = [
        '/usr/lib/sqlite3/vec0.so',
        '/usr/local/lib/sqlite3/vec0.so',
        path.join(process.cwd(), 'vec0.so'),
        path.join(process.env.HOME || '', '.local/lib/vec0.so'),
    ];
    
    for (const extPath of possiblePaths) {
        if (fs.existsSync(extPath)) {
            try {
                db.loadExtension(extPath);
                sqliteVecAvailable = true;
                sqliteVecPath = extPath;
                console.error(`✓ sqlite-vec loaded: ${extPath}`);
                return;
            } catch (err) {
                // Try next path
            }
        }
    }
    
    // Try without path (system installed)
    try {
        db.loadExtension('vec0');
        sqliteVecAvailable = true;
        sqliteVecPath = 'vec0 (system)';
        console.error('✓ sqlite-vec loaded (system)');
    } catch (err) {
        console.error('ℹ sqlite-vec not available, using JS cosine similarity');
    }
}

/**
 * Create database schema
 */
function createSchema(db) {
    // Main chunks table
    db.exec(`
        CREATE TABLE IF NOT EXISTS chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            path TEXT NOT NULL,
            start_line INTEGER NOT NULL,
            end_line INTEGER NOT NULL,
            content TEXT NOT NULL,
            content_hash TEXT NOT NULL,
            embedding BLOB,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(path, start_line, end_line)
        );
        
        CREATE INDEX IF NOT EXISTS idx_chunks_path ON chunks(path);
        CREATE INDEX IF NOT EXISTS idx_chunks_hash ON chunks(content_hash);
    `);
    
    // FTS5 virtual table for full-text search
    db.exec(`
        CREATE VIRTUAL TABLE IF NOT EXISTS fts_chunks USING fts5(
            content,
            content='chunks',
            content_rowid='id'
        );
        
        -- Triggers to keep FTS index in sync
        CREATE TRIGGER IF NOT EXISTS chunks_ai AFTER INSERT ON chunks BEGIN
            INSERT INTO fts_chunks(rowid, content) VALUES (new.id, new.content);
        END;
        
        CREATE TRIGGER IF NOT EXISTS chunks_ad AFTER DELETE ON chunks BEGIN
            INSERT INTO fts_chunks(fts_chunks, rowid, content) VALUES ('delete', old.id, old.content);
        END;
        
        CREATE TRIGGER IF NOT EXISTS chunks_au AFTER UPDATE ON chunks BEGIN
            INSERT INTO fts_chunks(fts_chunks, rowid, content) VALUES ('delete', old.id, old.content);
            INSERT INTO fts_chunks(rowid, content) VALUES (new.id, new.content);
        END;
    `);
    
    // Virtual table for sqlite-vec if available
    if (sqliteVecAvailable) {
        try {
            db.exec(`
                CREATE VIRTUAL TABLE IF NOT EXISTS vec_chunks USING vec0(
                    chunk_id INTEGER PRIMARY KEY,
                    embedding float[384]
                );
            `);
            console.error('✓ vec0 virtual table created');
        } catch (err) {
            console.error('⚠ Failed to create vec0 table:', err.message);
            sqliteVecAvailable = false;
        }
    }
    
    // Metadata table
    db.exec(`
        CREATE TABLE IF NOT EXISTS meta (
            key TEXT PRIMARY KEY,
            value TEXT
        );
    `);
    
    // Memory settings table (for mode toggles, etc.)
    db.exec(`
        CREATE TABLE IF NOT EXISTS memory_settings (
            key TEXT PRIMARY KEY,
            value TEXT,
            updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
        );
    `);
}

/**
 * Check if sqlite-vec is available
 * @returns {boolean}
 */
export function isSqliteVecAvailable() {
    return sqliteVecAvailable;
}

/**
 * Insert or update a chunk
 * @param {Database} db
 * @param {Object} chunk
 * @param {Float32Array} embedding
 */
export function upsertChunk(db, chunk, embedding) {
    const embeddingBlob = Buffer.from(embedding.buffer);
    
    const insert = db.prepare(`
        INSERT INTO chunks (path, start_line, end_line, content, content_hash, embedding)
        VALUES (?, ?, ?, ?, ?, ?)
        ON CONFLICT(path, start_line, end_line) DO UPDATE SET
            content = excluded.content,
            content_hash = excluded.content_hash,
            embedding = excluded.embedding,
            updated_at = CURRENT_TIMESTAMP
        RETURNING id
    `);
    
    const result = insert.get(
        chunk.path,
        chunk.startLine,
        chunk.endLine,
        chunk.content,
        chunk.hash,
        embeddingBlob
    );
    
    const chunkId = result.id;
    
    // Also insert into vec0 table if available
    if (sqliteVecAvailable) {
        try {
            const insertVec = db.prepare(`
                INSERT INTO vec_chunks (chunk_id, embedding)
                VALUES (?, ?)
                ON CONFLICT(chunk_id) DO UPDATE SET
                    embedding = excluded.embedding
            `);
            insertVec.run(chunkId, embeddingBlob);
        } catch (err) {
            // vec0 insert failed, continue without it
        }
    }
    
    return chunkId;
}

/**
 * Delete chunks for a specific file
 * @param {Database} db
 * @param {string} filePath
 */
export function deleteFileChunks(db, filePath) {
    // Delete from vec0 first (if available) to maintain FK consistency
    if (sqliteVecAvailable) {
        try {
            const deleteVec = db.prepare(`
                DELETE FROM vec_chunks 
                WHERE chunk_id IN (SELECT id FROM chunks WHERE path = ?)
            `);
            deleteVec.run(filePath);
        } catch (err) {
            // Continue even if vec0 delete fails
        }
    }
    
    const deleteChunks = db.prepare('DELETE FROM chunks WHERE path = ?');
    return deleteChunks.run(filePath).changes;
}

/**
 * Get all chunks for a file (for checking if sync needed)
 * @param {Database} db
 * @param {string} filePath
 * @returns {Array}
 */
export function getFileChunks(db, filePath) {
    const stmt = db.prepare('SELECT content_hash FROM chunks WHERE path = ?');
    return stmt.all(filePath);
}

/**
 * Search using sqlite-vec (k-nearest neighbors)
 * @param {Database} db
 * @param {Float32Array} queryEmbedding
 * @param {number} limit
 * @returns {Array}
 */
export function searchVectorKNN(db, queryEmbedding, limit = 20) {
    const embeddingBlob = Buffer.from(queryEmbedding.buffer);
    
    const stmt = db.prepare(`
        SELECT 
            c.id,
            c.path,
            c.start_line,
            c.end_line,
            c.content,
            distance as vec_distance
        FROM vec_chunks
        JOIN chunks c ON c.id = vec_chunks.chunk_id
        WHERE embedding MATCH ?
        ORDER BY distance
        LIMIT ?
    `);
    
    return stmt.all(embeddingBlob, limit);
}

/**
 * Search using FTS5 (BM25 ranking)
 * @param {Database} db
 * @param {string} query
 * @param {number} limit
 * @returns {Array}
 */
export function searchFTS(db, query, limit = 20) {
    // Sanitize query for FTS5
    const sanitizedQuery = query
        .replace(/"/g, '""')  // Escape quotes
        .split(/\s+/)
        .map(term => `"${term}"`)
        .join(' OR ');
    
    const stmt = db.prepare(`
        SELECT 
            c.id,
            c.path,
            c.start_line,
            c.end_line,
            c.content,
            rank as fts_rank
        FROM fts_chunks
        JOIN chunks c ON c.id = fts_chunks.rowid
        WHERE fts_chunks MATCH ?
        ORDER BY rank
        LIMIT ?
    `);
    
    return stmt.all(sanitizedQuery, limit);
}

/**
 * Get all chunks with embeddings (for JS cosine fallback)
 * @param {Database} db
 * @returns {Array}
 */
export function getAllChunksWithEmbeddings(db) {
    const stmt = db.prepare('SELECT id, path, start_line, end_line, content, embedding FROM chunks WHERE embedding IS NOT NULL');
    return stmt.all();
}

/**
 * Set metadata value
 * @param {Database} db
 * @param {string} key
 * @param {string} value
 */
export function setMeta(db, key, value) {
    const stmt = db.prepare('INSERT OR REPLACE INTO meta (key, value) VALUES (?, ?)');
    stmt.run(key, value);
}

/**
 * Get metadata value
 * @param {Database} db
 * @param {string} key
 * @returns {string|null}
 */
export function getMeta(db, key) {
    const stmt = db.prepare('SELECT value FROM meta WHERE key = ?');
    const result = stmt.get(key);
    return result ? result.value : null;
}

/**
 * Set memory setting value
 * @param {Database} db
 * @param {string} key
 * @param {string} value
 */
export function setSetting(db, key, value) {
    const stmt = db.prepare(`
        INSERT INTO memory_settings (key, value, updated_at) 
        VALUES (?, ?, CURRENT_TIMESTAMP)
        ON CONFLICT(key) DO UPDATE SET
            value = excluded.value,
            updated_at = CURRENT_TIMESTAMP
    `);
    stmt.run(key, value);
}

/**
 * Get memory setting value
 * @param {Database} db
 * @param {string} key
 * @returns {string|null}
 */
export function getSetting(db, key) {
    const stmt = db.prepare('SELECT value FROM memory_settings WHERE key = ?');
    const result = stmt.get(key);
    return result ? result.value : null;
}

/**
 * Get database statistics
 * @param {Database} db
 * @returns {Object}
 */
export function getStats(db) {
    const chunkCount = db.prepare('SELECT COUNT(*) as count FROM chunks').get().count;
    const lastSync = getMeta(db, 'last_sync');
    const modelName = getMeta(db, 'model_name');
    
    return {
        chunkCount,
        lastSync,
        modelName,
        sqliteVecAvailable,
    };
}
```

### smart-memory/embed.js

```javascript
/**
 * Local embeddings using Transformers.js
 * Model: all-MiniLM-L6-v2 (384 dims, ~80MB)
 */

import { pipeline, env } from '@xenova/transformers';
import path from 'path';
import { fileURLToPath } from 'url';
import fs from 'fs';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const MODEL_NAME = 'Xenova/all-MiniLM-L6-v2';
const EMBEDDING_DIM = 384;

// Cache directory in workspace
const CACHE_DIR = path.join(process.cwd(), '.cache', 'transformers');
env.cacheDir = CACHE_DIR;

// Lazy-loaded pipeline
let embedder = null;
let modelLoading = false;
let loadPromise = null;

/**
 * Get or create the embedding pipeline
 * @returns {Promise<Object>}
 */
export async function getEmbedder() {
    if (embedder) return embedder;
    if (loadPromise) return loadPromise;
    
    loadPromise = loadModel();
    return loadPromise;
}

async function loadModel() {
    console.error(`Loading embedding model: ${MODEL_NAME}`);
    console.error(`Cache directory: ${CACHE_DIR}`);
    
    try {
        embedder = await pipeline('feature-extraction', MODEL_NAME, {
            quantized: true, // Smaller, faster model
        });
        
        console.error('✓ Model loaded successfully');
        return embedder;
    } catch (err) {
        console.error('✗ Failed to load model:', err.message);
        throw err;
    }
}

/**
 * Get embedding for text
 * @param {string} text - Text to embed
 * @returns {Promise<Float32Array>} - 384-dimensional embedding
 */
export async function getEmbedding(text) {
    const pipe = await getEmbedder();
    
    // Truncate very long text (model has ~512 token limit)
    const truncatedText = text.slice(0, 2000);
    
    const result = await pipe(truncatedText, {
        pooling: 'mean',
        normalize: true,
    });
    
    return result.data; // Float32Array
}

/**
 * Get embeddings for multiple texts (batch processing)
 * @param {string[]} texts - Array of texts
 * @returns {Promise<Float32Array[]>}
 */
export async function getEmbeddings(texts) {
    const embeddings = [];
    
    for (let i = 0; i < texts.length; i++) {
        const emb = await getEmbedding(texts[i]);
        embeddings.push(emb);
        
        // Progress indicator
        if ((i + 1) % 5 === 0 || i === texts.length - 1) {
            process.stderr.write(`. (${i + 1}/${texts.length})\r`);
        }
    }
    
    console.error(); // New line after progress
    return embeddings;
}

/**
 * Get embedding dimension
 * @returns {number}
 */
export function getEmbeddingDimension() {
    return EMBEDDING_DIM;
}

/**
 * Convert embedding to Buffer for SQLite storage
 * @param {Float32Array} embedding
 * @returns {Buffer}
 */
export function embeddingToBuffer(embedding) {
    return Buffer.from(embedding.buffer);
}

/**
 * Convert Buffer back to Float32Array
 * @param {Buffer} buffer
 * @returns {Float32Array}
 */
export function bufferToEmbedding(buffer) {
    return new Float32Array(buffer.buffer, buffer.byteOffset, EMBEDDING_DIM);
}

/**
 * Compute cosine similarity between two embeddings
 * @param {Float32Array} a
 * @param {Float32Array} b
 * @returns {number} - Similarity score 0-1
 */
export function cosineSimilarity(a, b) {
    let dotProduct = 0;
    let normA = 0;
    let normB = 0;
    
    for (let i = 0; i < a.length; i++) {
        dotProduct += a[i] * b[i];
        normA += a[i] * a[i];
        normB += b[i] * b[i];
    }
    
    const denominator = Math.sqrt(normA) * Math.sqrt(normB);
    return denominator === 0 ? 0 : dotProduct / denominator;
}
```

### smart-memory/focus_agent.js

```javascript
#!/usr/bin/env node
/**
 * Focus Agent - Context Curation System
 * 
 * Multi-pass retrieval for high-quality context:
 *   1. Retrieve: Broad fetch from vector DB (20+ chunks)
 *   2. Rank: Score relevance to query using embeddings
 *   3. Synthesize: Rewrite selected chunks into coherent narrative
 * 
 * Usage:
 *   node focus_agent.js --search "query" [--max-results 5]
 */

import path from 'path';
import { fileURLToPath } from 'url';
import { initDatabase } from './db.js';
import { getEmbedding, cosineSimilarity } from './embed.js';
import { vectorSearch } from './search.js';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const DB_PATH = process.env.MEMORY_DB_PATH || path.join(__dirname, 'vector-memory.db');

/**
 * Configuration for focus curation
 */
const FOCUS_CONFIG = {
    retrievalCount: 20,      // How many chunks to retrieve initially
    selectionCount: 5,       // How many to keep after ranking
    synthesisMaxTokens: 1500, // Max length of synthesized context
    relevanceThreshold: 0.3,  // Minimum similarity score to keep
};

/**
 * Calculate weighted relevance score for a chunk
 * Combines vector similarity with structural signals
 * 
 * @param {Object} chunk - The chunk with vector score
 * @param {Float32Array} queryEmbedding - Query embedding
 * @param {string} query - Original query text
 * @returns {number} - Weighted relevance score (0-1)
 */
function calculateRelevance(chunk, queryEmbedding, query) {
    // Base: Vector similarity (already calculated)
    let score = chunk.vectorScore || chunk.score || chunk.hybridScore || 0;
    
    // Boost: Query terms appear in content
    const queryTerms = query.toLowerCase().split(/\s+/);
    const contentLower = chunk.content.toLowerCase();
    const termMatches = queryTerms.filter(term => contentLower.includes(term)).length;
    const termBoost = (termMatches / queryTerms.length) * 0.15;
    
    // Boost: Content from structured files (MEMORY.md, decisions, etc.)
    const pathLower = chunk.path.toLowerCase();
    let sourceBoost = 0;
    if (pathLower.includes('memory.md')) sourceBoost = 0.1;
    else if (pathLower.includes('decision')) sourceBoost = 0.08;
    else if (pathLower.includes('project')) sourceBoost = 0.05;
    
    // Boost: Recency (if date in filename)
    const dateMatch = pathLower.match(/(\d{4})-(\d{2})-(\d{2})/);
    if (dateMatch) {
        const fileDate = new Date(`${dateMatch[1]}-${dateMatch[2]}-${dateMatch[3]}`);
        const daysAgo = (Date.now() - fileDate.getTime()) / (1000 * 60 * 60 * 24);
        if (daysAgo < 7) sourceBoost += 0.05;  // Within a week
        else if (daysAgo < 30) sourceBoost += 0.02;  // Within a month
    }
    
    return Math.min(1, score + termBoost + sourceBoost);
}

/**
 * Rank chunks by relevance and select top N
 * 
 * @param {Array} chunks - Retrieved chunks
 * @param {Float32Array} queryEmbedding - Query embedding
 * @param {string} query - Original query
 * @returns {Array} - Ranked and selected chunks
 */
function rankAndSelect(chunks, queryEmbedding, query) {
    // Calculate weighted scores
    const scored = chunks.map(chunk => ({
        ...chunk,
        weightedScore: calculateRelevance(chunk, queryEmbedding, query)
    }));
    
    // Sort by weighted score descending
    scored.sort((a, b) => b.weightedScore - a.weightedScore);
    
    // Filter by threshold and take top N
    const selected = scored
        .filter(c => c.weightedScore >= FOCUS_CONFIG.relevanceThreshold)
        .slice(0, FOCUS_CONFIG.selectionCount);
    
    return selected;
}

/**
 * Synthesize selected chunks into coherent narrative
 * 
 * This is a lightweight synthesis that structures the context
 * for the main agent. Can be enhanced with LLM-based synthesis.
 * 
 * @param {Array} selectedChunks - Top-ranked chunks
 * @param {string} query - Original query
 * @returns {Object} - Synthesized context
 */
function synthesizeContext(selectedChunks, query) {
    if (selectedChunks.length === 0) {
        return {
            facts: [],
            synthesis: "No relevant memories found for this query.",
            confidence: 0,
            sources: []
        };
    }
    
    // Group by source file for narrative flow
    const bySource = {};
    for (const chunk of selectedChunks) {
        if (!bySource[chunk.path]) {
            bySource[chunk.path] = [];
        }
        bySource[chunk.path].push(chunk);
    }
    
    // Build synthesis
    const facts = selectedChunks.map(c => ({
        content: c.content.slice(0, 300).replace(/\n/g, ' ').trim(),
        source: c.path,
        lines: `${c.startLine}-${c.endLine}`,
        confidence: Math.round(c.weightedScore * 100) / 100
    }));
    
    // Generate narrative synthesis
    let synthesis = `Relevant context for: "${query}"\n\n`;
    
    for (const [path, chunks] of Object.entries(bySource)) {
        synthesis += `From ${path}:\n`;
        for (const chunk of chunks) {
            const content = chunk.content.slice(0, 250).replace(/\n/g, ' ').trim();
            synthesis += `  • ${content}${chunk.content.length > 250 ? '...' : ''}\n`;
        }
        synthesis += '\n';
    }
    
    // Calculate overall confidence
    const avgConfidence = selectedChunks.reduce((sum, c) => sum + c.weightedScore, 0) / selectedChunks.length;
    
    return {
        facts,
        synthesis: synthesis.trim(),
        confidence: Math.round(avgConfidence * 100) / 100,
        sources: Object.keys(bySource),
        chunkCount: selectedChunks.length
    };
}

/**
 * Perform focused search with curation
 * 
 * @param {string} query - Search query
 * @param {Object} options - Search options
 * @returns {Object} - Curated results with synthesis
 */
export async function focusSearch(query, options = {}) {
    const config = { ...FOCUS_CONFIG, ...options };
    
    console.error(`[Focus Mode] Searching: "${query}"`);
    
    // Step 1: Retrieve broad set
    const db = initDatabase(DB_PATH);
    const queryEmbedding = await getEmbedding(query);
    
    console.error(`[Focus Mode] Retrieving ${config.retrievalCount} chunks...`);
    const rawResults = vectorSearch(db, queryEmbedding, config.retrievalCount);
    
    if (rawResults.length === 0) {
        db.close();
        return synthesizeContext([], query);
    }
    
    console.error(`[Focus Mode] Retrieved ${rawResults.length} chunks, ranking...`);
    
    // Step 2: Rank and select
    const selected = rankAndSelect(rawResults, queryEmbedding, query);
    console.error(`[Focus Mode] Selected ${selected.length} chunks above threshold`);
    
    // Step 3: Synthesize
    const result = synthesizeContext(selected, query);
    
    db.close();
    
    console.error(`[Focus Mode] Confidence: ${result.confidence}, Sources: ${result.sources.join(', ')}`);
    
    return result;
}

/**
 * Quick check if focus mode should be suggested
 * Based on query complexity signals
 * 
 * @param {string} query - Search query
 * @returns {boolean} - Whether focus mode is recommended
 */
export function shouldSuggestFocus(query) {
    const complexitySignals = [
        /\b(decide|decision|choose|plan|strategy)\b/i,
        /\b(compare|contrast|difference between|versus|vs)\b/i,
        /\b(why|how should|what if|pros and cons)\b/i,
        /\b(summarize|overview|explain)\b/i,
        /\b(project|initiative|goal|objective)\b/i,
    ];
    
    const queryLower = query.toLowerCase();
    const signalCount = complexitySignals.filter(pattern => pattern.test(queryLower)).length;
    
    // Also check query length (longer = more complex)
    const wordCount = query.split(/\s+/).length;
    
    return signalCount >= 2 || wordCount > 10;
}

/**
 * CLI handler
 */
async function main() {
    const args = process.argv.slice(2);
    const command = args[0];
    
    switch (command) {
        case '--search': {
            const query = args[1];
            if (!query) {
                console.error('Usage: --search "query" [--max-results N]');
                process.exit(1);
            }
            
            const maxResultsIdx = args.indexOf('--max-results');
            const maxResults = maxResultsIdx >= 0 
                ? parseInt(args[maxResultsIdx + 1]) || 5
                : 5;
            
            const result = await focusSearch(query, { selectionCount: maxResults });
            console.log(JSON.stringify(result, null, 2));
            break;
        }
        
        case '--suggest': {
            const query = args[1];
            if (!query) {
                console.error('Usage: --suggest "query"');
                process.exit(1);
            }
            
            const suggest = shouldSuggestFocus(query);
            console.log(JSON.stringify({ 
                query, 
                suggestFocus: suggest,
                reason: suggest 
                    ? 'Query complexity signals detected' 
                    : 'Standard query, fast mode sufficient'
            }, null, 2));
            break;
        }
            
        default:
            console.log(`
Focus Agent - Context Curation System

Performs multi-pass retrieval for high-quality context:
  1. Retrieve: Broad fetch (${FOCUS_CONFIG.retrievalCount} chunks)
  2. Rank: Weighted relevance scoring
  3. Synthesize: Coherent narrative output

Usage:
  node focus_agent.js --search "query" [--max-results 5]
    Perform focused search with curation

  node focus_agent.js --suggest "query"
    Check if focus mode is recommended for query

Configuration (environment variables):
  MEMORY_DB_PATH  - Path to SQLite database

Focus mode is ideal for:
  - Complex decisions
  - Multi-fact queries
  - Planning and strategy
  - Comparing options
  - Summarizing project context
`);
    }
}

// Only run main if this file is executed directly (not imported)
if (import.meta.url === `file://${process.argv[1]}`) {
    main().catch(err => {
        console.error('Error:', err.message);
        process.exit(1);
    });
}
```

### smart-memory/hot_memory.js

```javascript
#!/usr/bin/env node
/**
 * Hot Memory - Working Memory for Active Context
 * 
 * Reads and parses .hot_memory.md for quick access to:
 * - Active projects
 * - Recent decisions
 * - Open questions
 * - Recent topics
 * 
 * Hot memory is checked FIRST before expensive vector searches.
 */

import fs from 'fs';
import path from 'path';

const HOT_MEMORY_PATH = process.env.HOT_MEMORY_PATH || '/config/.openclaw/workspace/memory/.hot_memory.md';

/**
 * Parse hot memory file content into structured data
 */
function parseHotMemory(content) {
    const data = {
        lastUpdated: null,
        recentDecisions: [],
        openQuestions: [],
        recentTopics: [],
        activeProject: null,
        raw: content,
    };
    
    // Extract last updated timestamp
    const updatedMatch = content.match(/Last Updated:\s*([^\n]+)/);
    if (updatedMatch) {
        data.lastUpdated = updatedMatch[1].trim();
    }
    
    // Extract sections
    const sections = {
        'Recent Decisions': 'recentDecisions',
        'Open Questions': 'openQuestions',
        'Recent Topics': 'recentTopics',
        'Active Project': 'activeProject',
    };
    
    for (const [sectionName, key] of Object.entries(sections)) {
        const sectionRegex = new RegExp(`##\\s*${sectionName}\\s*\\n([^#]*)`, 'i');
        const match = content.match(sectionRegex);
        
        if (match) {
            const sectionContent = match[1].trim();
            
            if (key === 'activeProject') {
                // Active project is typically a single line
                data[key] = sectionContent.split('\n')[0].trim();
            } else {
                // Other sections are lists
                const items = sectionContent
                    .split('\n')
                    .map(line => line.trim())
                    .filter(line => line.startsWith('-') || line.startsWith('*'))
                    .map(line => line.replace(/^[-*]\s*/, '').trim())
                    .filter(line => line.length > 0);
                data[key] = items;
            }
        }
    }
    
    return data;
}

/**
 * Read hot memory file
 * @returns {Object} { found: boolean, data: Object|null, lastUpdated: string|null }
 */
export function readHotMemory() {
    try {
        if (!fs.existsSync(HOT_MEMORY_PATH)) {
            return {
                found: false,
                data: null,
                lastUpdated: null,
                message: 'No .hot_memory.md file found',
            };
        }
        
        const content = fs.readFileSync(HOT_MEMORY_PATH, 'utf-8');
        const data = parseHotMemory(content);
        
        return {
            found: true,
            data,
            lastUpdated: data.lastUpdated,
            path: HOT_MEMORY_PATH,
        };
    } catch (err) {
        return {
            found: false,
            data: null,
            lastUpdated: null,
            error: err.message,
        };
    }
}

/**
 * Search hot memory for relevant context
 * Simple keyword matching against all text content
 * @param {string} query - Search query
 * @returns {Object} { found: boolean, matches: Array, context: Object }
 */
export function searchHotMemory(query) {
    const hotMemory = readHotMemory();
    
    if (!hotMemory.found) {
        return {
            found: false,
            matches: [],
            context: null,
        };
    }
    
    const queryLower = query.toLowerCase();
    const queryWords = queryLower.split(/\s+/).filter(w => w.length > 2);
    const matches = [];
    
    // Search in active project
    if (hotMemory.data.activeProject) {
        const projectLower = hotMemory.data.activeProject.toLowerCase();
        const score = calculateRelevance(projectLower, queryLower, queryWords);
        if (score > 0) {
            matches.push({
                type: 'activeProject',
                content: hotMemory.data.activeProject,
                score,
            });
        }
    }
    
    // Search in recent decisions
    for (const decision of hotMemory.data.recentDecisions) {
        const decisionLower = decision.toLowerCase();
        const score = calculateRelevance(decisionLower, queryLower, queryWords);
        if (score > 0) {
            matches.push({
                type: 'recentDecision',
                content: decision,
                score,
            });
        }
    }
    
    // Search in open questions
    for (const question of hotMemory.data.openQuestions) {
        const questionLower = question.toLowerCase();
        const score = calculateRelevance(questionLower, queryLower, queryWords);
        if (score > 0) {
            matches.push({
                type: 'openQuestion',
                content: question,
                score,
            });
        }
    }
    
    // Search in recent topics
    for (const topic of hotMemory.data.recentTopics) {
        const topicLower = topic.toLowerCase();
        const score = calculateRelevance(topicLower, queryLower, queryWords);
        if (score > 0) {
            matches.push({
                type: 'recentTopic',
                content: topic,
                score,
            });
        }
    }
    
    // Sort by relevance score
    matches.sort((a, b) => b.score - a.score);
    
    return {
        found: true,
        matches: matches.slice(0, 5), // Top 5 matches
        context: {
            activeProject: hotMemory.data.activeProject,
            hasRecentDecisions: hotMemory.data.recentDecisions.length > 0,
            hasOpenQuestions: hotMemory.data.openQuestions.length > 0,
        },
    };
}

/**
 * Calculate simple relevance score
 */
function calculateRelevance(text, query, queryWords) {
    let score = 0;
    
    // Exact match gets highest score
    if (text.includes(query)) {
        score += 10;
    }
    
    // Word matches
    for (const word of queryWords) {
        if (text.includes(word)) {
            score += 1;
        }
    }
    
    return score;
}

/**
 * Get quick context for session start
 * Returns essential info without full parsing
 */
export function getQuickContext() {
    const hotMemory = readHotMemory();
    
    if (!hotMemory.found) {
        return null;
    }
    
    return {
        activeProject: hotMemory.data.activeProject,
        recentDecisions: hotMemory.data.recentDecisions.slice(0, 3),
        openQuestions: hotMemory.data.openQuestions.slice(0, 2),
    };
}

// CLI interface
if (process.argv[1] === new URL(import.meta.url).pathname) {
    const args = process.argv.slice(2);
    const command = args[0];
    
    if (command === '--read') {
        const result = readHotMemory();
        console.log(JSON.stringify(result, null, 2));
    } else if (command === '--search') {
        const query = args[1];
        if (!query) {
            console.error('Usage: --search "query"');
            process.exit(1);
        }
        const result = searchHotMemory(query);
        console.log(JSON.stringify(result, null, 2));
    } else {
        console.log(`
Hot Memory - Quick Context Access

Usage:
  node hot_memory.js --read
    Read and parse .hot_memory.md

  node hot_memory.js --search "query"
    Search hot memory for relevant context

This module provides instant access to active context
before running expensive vector searches.
`);
    }
}
```

### smart-memory/memory.js

```javascript
#!/usr/bin/env node
/**
 * OpenClaw Memory Tool Integration
 * Drop-in replacement for built-in memory_search using local vector embeddings
 * 
 * Features:
 * - Checks .hot_memory.md FIRST (instant)
 * - Falls back to vector search (semantic + BM25)
 * - 100% local, no API keys needed
 * - Compatible with OpenClaw memory tool interface
 */

import { execSync } from 'child_process';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const WORKSPACE = '/config/.openclaw/workspace';
const HOT_MEMORY_PATH = path.join(WORKSPACE, 'memory', '.hot_memory.md');

/**
 * Read hot memory file for instant context
 */
function readHotMemory() {
    try {
        if (!fs.existsSync(HOT_MEMORY_PATH)) {
            return null;
        }
        return fs.readFileSync(HOT_MEMORY_PATH, 'utf-8');
    } catch (err) {
        return null;
    }
}

/**
 * Search hot memory for relevant context (simple keyword matching)
 */
function searchHotMemory(query) {
    const content = readHotMemory();
    if (!content) return null;
    
    const queryLower = query.toLowerCase();
    const lines = content.split('\n');
    const matches = [];
    
    for (let i = 0; i < lines.length; i++) {
        const line = lines[i];
        if (line.toLowerCase().includes(queryLower)) {
            matches.push({
                path: 'memory/.hot_memory.md',
                line: i + 1,
                content: line.trim(),
                source: 'hot_memory',
            });
        }
    }
    
    return matches.length > 0 ? matches : null;
}

/**
 * Search memory using vector embeddings
 * Checks hot memory FIRST, then does vector search
 */
export async function memorySearch(query, maxResults = 5) {
    // First, check hot memory (instant)
    const hotMatches = searchHotMemory(query);
    
    try {
        // Run vector search
        const result = execSync(
            `node ${path.join(__dirname, 'smart_memory.js')} --search ${JSON.stringify(query)} --max-results ${maxResults} --no-hot`,
            { 
                cwd: WORKSPACE, 
                encoding: 'utf-8',
                timeout: 60000 // 60 second timeout for model loading
            }
        );
        
        const parsed = JSON.parse(result);
        
        // If we have hot memory matches, prepend them
        if (hotMatches && hotMatches.length > 0) {
            const hotResults = hotMatches.map(m => ({
                path: m.path,
                lines: `${m.line}`,
                score: 1.0, // Hot memory gets highest priority
                snippet: m.content,
                source: 'hot_memory',
            }));
            
            // Combine: hot memory first, then vector results
            parsed.results = [...hotResults, ...parsed.results.slice(0, maxResults - hotResults.length)];
        }
        
        // Convert to OpenClaw-compatible format
        return parsed.results.map(r => ({
            path: r.path,
            lines: typeof r.lines === 'number' ? `${r.from}-${r.from + r.lines - 1}` : r.lines,
            score: r.score,
            snippet: r.snippet,
            source: r.source || 'vector',
        }));
    } catch (error) {
        console.error('Vector memory search failed:', error.message);
        
        // Fallback to hot memory only
        if (hotMatches) {
            return hotMatches.map(m => ({
                path: m.path,
                lines: `${m.line}`,
                score: 0.9,
                snippet: m.content,
                source: 'hot_memory',
            }));
        }
        
        return [];
    }
}

/**
 * Get full content from a memory file
 * SECURE: Prevents path traversal by resolving and validating path
 */
export function memoryGet(filePath, from, lines) {
    try {
        // Resolve to absolute path and normalize
        const requestedPath = path.resolve(WORKSPACE, filePath);
        const workspaceRoot = path.resolve(WORKSPACE);
        
        // SECURITY: Ensure the resolved path is within the workspace
        if (!requestedPath.startsWith(workspaceRoot)) {
            console.error('Security: Path traversal attempt blocked:', filePath);
            return null;
        }
        
        // Only allow .md files from memory/ or MEMORY.md
        const relativePath = path.relative(workspaceRoot, requestedPath);
        const isAllowed = relativePath === 'MEMORY.md' || 
                          relativePath.startsWith('memory/') ||
                          relativePath.startsWith('.hot_memory.md');
        
        if (!isAllowed) {
            console.error('Security: Path outside allowed memory directories:', filePath);
            return null;
        }
        
        if (!fs.existsSync(requestedPath)) {
            return null;
        }
        
        const content = fs.readFileSync(requestedPath, 'utf-8');
        const allLines = content.split('\n');
        const slice = allLines.slice(from - 1, from - 1 + lines);
        
        return {
            path: filePath,
            from,
            content: slice.join('\n')
        };
    } catch (error) {
        console.error('Memory get failed:', error.message);
        return null;
    }
}

/**
 * Sync memory files to vector index
 */
export function memorySync() {
    try {
        execSync(
            `node ${path.join(__dirname, 'smart_memory.js')} --sync`,
            { 
                cwd: WORKSPACE, 
                stdio: 'inherit'
            }
        );
        return true;
    } catch (error) {
        console.error('Memory sync failed:', error.message);
        return false;
    }
}

/**
 * Check memory status
 */
export function memoryStatus() {
    try {
        const result = execSync(
            `node ${path.join(__dirname, 'smart_memory.js')} --status`,
            { 
                cwd: WORKSPACE, 
                encoding: 'utf-8'
            }
        );
        return JSON.parse(result);
    } catch (error) {
        return { status: 'error', error: error.message };
    }
}

/**
 * Read hot memory directly
 */
export function memoryHot() {
    const content = readHotMemory();
    return {
        found: !!content,
        content: content,
    };
}

// CLI interface for direct usage
if (process.argv[1] === new URL(import.meta.url).pathname) {
    const args = process.argv.slice(2);
    const command = args[0];
    
    if (command === '--search') {
        const query = args[1];
        const maxResults = parseInt(args.find((a, i) => args[i-1] === '--max-results') || '5');
        
        if (!query) {
            console.error('Usage: --search "query" [--max-results 5]');
            process.exit(1);
        }
        
        const results = await memorySearch(query, maxResults);
        console.log(JSON.stringify(results, null, 2));
        
    } else if (command === '--get') {
        const filePath = args[1];
        const from = parseInt(args[2]);
        const lines = parseInt(args[3]);
        
        if (!filePath || !from || !lines) {
            console.error('Usage: --get <file-path> <from-line> <line-count>');
            process.exit(1);
        }
        
        const result = memoryGet(filePath, from, lines);
        console.log(JSON.stringify(result, null, 2));
        
    } else if (command === '--sync') {
        memorySync();
        
    } else if (command === '--status') {
        const status = memoryStatus();
        console.log(JSON.stringify(status, null, 2));
        
    } else if (command === '--hot') {
        const hot = memoryHot();
        console.log(JSON.stringify(hot, null, 2));
        
    } else {
        console.log(`
Smart Memory - OpenClaw Integration

Features:
  • Checks .hot_memory.md FIRST (instant)
  • Falls back to vector search (semantic + BM25)
  • 100% local, no API keys

Usage:
  node memory.js --search "query" [--max-results 5]
  node memory.js --get <file-path> <from-line> <line-count>
  node memory.js --sync
  node memory.js --status
  node memory.js --hot

Examples:
  node memory.js --search "James values"
  node memory.js --get MEMORY.md 1 20
  node memory.js --sync
  node memory.js --hot
`);
    }
}
```

### smart-memory/memory_bridge.js

```javascript
/**
 * Memory Bridge - OpenClaw Integration
 * 
 * Call this at session start to load hot memory
 * Track things during session
 * Generate summary at end
 */

import { initSession, trackDuringSession, generateSummary, saveSessionSummary, setProjectState, formatHotMemoryForContext } from './session_memory.js';

/**
 * Initialize session and return hot memory for context
 */
export function loadSessionContext() {
    const hotMemory = initSession();
    
    // Format as string for OpenClaw context
    const parts = ['# Session Context\n'];
    
    hotMemory.forEach(item => {
        switch (item.type) {
            case 'hot_memory':
                parts.push(item.content);
                break;
            case 'last_session':
                const summary = JSON.parse(item.content);
                parts.push(`## Previous Session (${summary.startTime})`);
                parts.push(`Topics: ${summary.topics.join(', ')}`);
                if (summary.decisions.length) {
                    parts.push(`Key decisions: ${summary.decisions.map(d => d.text).join('; ')}`);
                }
                if (summary.openQuestions.length) {
                    parts.push(`Still open: ${summary.openQuestions.map(q => q.text).join('; ')}`);
                }
                break;
            case 'active_projects':
                parts.push('## Active Projects');
                parts.push(item.content);
                break;
        }
    });
    
    return parts.join('\n\n');
}

/**
 * Track a decision during the session
 */
export function recordDecision(text) {
    trackDuringSession('decision', text);
}

/**
 * Track an open question
 */
export function recordQuestion(text) {
    trackDuringSession('open_question', text);
}

/**
 * Track current topic
 */
export function recordTopic(text) {
    trackDuringSession('topic', text);
}

/**
 * Track mood/context
 */
export function recordMood(text) {
    trackDuringSession('mood', text);
}

/**
 * Track active project
 */
export function recordProject(name, status) {
    trackDuringSession('project', name);
    setProjectState(name, status);
}

/**
 * End session and save summary
 */
export function endSession() {
    const summary = generateSummary();
    const filepath = saveSessionSummary(summary);
    return {
        summary,
        filepath,
        formatted: `Session ended. Duration: ${summary.durationMinutes} minutes. ` +
                   `Topics: ${summary.topics.join(', ')}. ` +
                   `Decisions made: ${summary.decisions.length}`,
    };
}

// Export for use in other modules
export { initSession, trackDuringSession, generateSummary, saveSessionSummary, setProjectState };
```

### smart-memory/memory_mode.js

```javascript
#!/usr/bin/env node
/**
 * Memory Mode Toggle
 * 
 * Toggle between fast (standard) and focus (curated) retrieval modes
 * 
 * Usage:
 *   node memory_mode.js focus      # Enable focus mode
 *   node memory_mode.js unfocus    # Disable focus mode
 *   node memory_mode.js status     # Check current mode
 */

import path from 'path';
import { fileURLToPath } from 'url';
import { initDatabase, getMeta, setMeta } from './db.js';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const DB_PATH = process.env.MEMORY_DB_PATH || path.join(__dirname, 'vector-memory.db');
const MODE_KEY = 'search_mode';

/**
 * Get current search mode
 * @returns {string} 'fast' or 'focus'
 */
export function getSearchMode() {
    const db = initDatabase(DB_PATH);
    const mode = getMeta(db, MODE_KEY) || 'fast';
    db.close();
    return mode;
}

/**
 * Set search mode
 * @param {string} mode - 'fast' or 'focus'
 */
export function setSearchMode(mode) {
    if (!['fast', 'focus'].includes(mode)) {
        throw new Error(`Invalid mode: ${mode}. Use 'fast' or 'focus'.`);
    }
    
    const db = initDatabase(DB_PATH);
    setMeta(db, MODE_KEY, mode);
    db.close();
    
    return mode;
}

/**
 * Toggle focus mode on
 */
export function enableFocus() {
    setSearchMode('focus');
    return {
        mode: 'focus',
        description: 'Curated retrieval via Focus Agent',
        behavior: 'Searches will use multi-pass curation (retrieve → rank → synthesize)'
    };
}

/**
 * Toggle focus mode off (back to fast)
 */
export function disableFocus() {
    setSearchMode('fast');
    return {
        mode: 'fast',
        description: 'Standard retrieval',
        behavior: 'Searches use direct vector similarity'
    };
}

/**
 * Get mode status
 */
export function getModeStatus() {
    const mode = getSearchMode();
    
    if (mode === 'focus') {
        return {
            mode: 'focus',
            active: true,
            description: 'Curated retrieval via Focus Agent',
            behavior: 'Searches use multi-pass curation (retrieve → rank → synthesize)',
            toggle: 'Run "node memory_mode.js unfocus" to switch to fast mode'
        };
    }
    
    return {
        mode: 'fast',
        active: false,
        description: 'Standard retrieval',
        behavior: 'Searches use direct vector similarity',
        toggle: 'Run "node memory_mode.js focus" to enable focus mode'
    };
}

/**
 * CLI handler
 */
async function main() {
    const args = process.argv.slice(2);
    const command = args[0];
    
    switch (command) {
        case 'focus':
            const focusResult = enableFocus();
            console.log(JSON.stringify(focusResult, null, 2));
            break;
            
        case 'unfocus':
        case 'fast':
            const fastResult = disableFocus();
            console.log(JSON.stringify(fastResult, null, 2));
            break;
            
        case 'status':
            const status = getModeStatus();
            console.log(JSON.stringify(status, null, 2));
            break;
            
        default:
            console.log(`
Memory Mode Toggle

Toggle between fast (standard) and focus (curated) retrieval modes.

Usage:
  node memory_mode.js focus      # Enable focus mode (curated retrieval)
  node memory_mode.js unfocus    # Disable focus mode (standard retrieval)
  node memory_mode.js status     # Check current mode

Modes:
  fast   - Direct vector similarity search (quick, cheap)
  focus  - Multi-pass curation via Focus Agent (deeper, higher quality)

When in focus mode:
  1. Search retrieves broad set (20+ chunks)
  2. Focus Agent ranks and selects most relevant
  3. Synthesis produces coherent context narrative
  4. Main agent receives curated, focused context

Environment:
  MEMORY_DB_PATH  - Path to SQLite database (default: ./vector-memory.db)
`);
    }
}

// Only run main if this file is executed directly (not imported)
if (import.meta.url === `file://${process.argv[1]}`) {
    main().catch(err => {
        console.error('Error:', err.message);
        process.exit(1);
    });
}
```

### smart-memory/package.json

```json
{
  "name": "smart-memory",
  "version": "2.1.2",
  "description": "Smart memory with SQLite backend and hybrid search (FTS5 + vectors)",
  "type": "module",
  "main": "smart_memory.js",
  "scripts": {
    "sync": "node smart_memory.js --sync",
    "search": "node smart_memory.js --search",
    "status": "node smart_memory.js --status"
  },
  "dependencies": {
    "@xenova/transformers": "^2.17.2",
    "better-sqlite3": "^11.5.0"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### smart-memory/search.js

```javascript
/**
 * Hybrid search combining FTS5 (keyword) and vector similarity
 */

import {
    searchVectorKNN,
    searchFTS,
    getAllChunksWithEmbeddings,
    isSqliteVecAvailable,
} from './db.js';
import { cosineSimilarity } from './embed.js';

// Default weights for hybrid scoring
const VECTOR_WEIGHT = 0.7;
const TEXT_WEIGHT = 0.3;
const CANDIDATE_MULTIPLIER = 4;

/**
 * Perform hybrid search (BM25 + vector)
 * @param {Database} db
 * @param {string} query - Search query text
 * @param {Float32Array} queryEmbedding - Query embedding vector
 * @param {Object} options
 * @returns {Array} - Ranked results
 */
export function hybridSearch(db, query, queryEmbedding, options = {}) {
    const {
        maxResults = 5,
        vectorWeight = VECTOR_WEIGHT,
        textWeight = TEXT_WEIGHT,
    } = options;
    
    const candidateLimit = maxResults * CANDIDATE_MULTIPLIER;
    
    // Gather candidates from both sources
    const vectorCandidates = getVectorCandidates(db, queryEmbedding, candidateLimit);
    const textCandidates = getTextCandidates(db, query, candidateLimit);
    
    // Merge and score candidates
    const merged = mergeCandidates(vectorCandidates, textCandidates, vectorWeight, textWeight);
    
    // Return top results
    return merged.slice(0, maxResults);
}

/**
 * Get vector similarity candidates
 */
function getVectorCandidates(db, queryEmbedding, limit) {
    if (isSqliteVecAvailable()) {
        // Use native sqlite-vec KNN search
        const results = searchVectorKNN(db, queryEmbedding, limit);
        
        return results.map(r => ({
            id: r.id,
            path: r.path,
            startLine: r.start_line,
            endLine: r.end_line,
            content: r.content,
            vectorScore: 1 - (r.vec_distance / 2), // Convert distance to similarity (approximate)
            textScore: null,
        }));
    } else {
        // Fall back to JS cosine similarity
        const allChunks = getAllChunksWithEmbeddings(db);
        
        const scored = allChunks.map(chunk => {
            const embedding = new Float32Array(chunk.embedding.buffer, chunk.embedding.byteOffset, 384);
            return {
                id: chunk.id,
                path: chunk.path,
                startLine: chunk.start_line,
                endLine: chunk.end_line,
                content: chunk.content,
                vectorScore: cosineSimilarity(queryEmbedding, embedding),
                textScore: null,
            };
        });
        
        return scored
            .filter(c => c.vectorScore > 0.3)
            .sort((a, b) => b.vectorScore - a.vectorScore)
            .slice(0, limit);
    }
}

/**
 * Get FTS5 text search candidates
 */
function getTextCandidates(db, query, limit) {
    const results = searchFTS(db, query, limit);
    
    return results.map(r => {
        // Convert BM25 rank to 0-1 score (lower rank is better)
        // BM25 ranks are negative, smaller absolute value = better
        const rank = Math.abs(r.fts_rank);
        const textScore = 1 / (1 + rank);
        
        return {
            id: r.id,
            path: r.path,
            startLine: r.start_line,
            endLine: r.end_line,
            content: r.content,
            vectorScore: null,
            textScore,
        };
    });
}

/**
 * Merge candidates from both sources and compute hybrid scores
 */
function mergeCandidates(vectorCandidates, textCandidates, vectorWeight, textWeight) {
    const candidateMap = new Map();
    
    // Normalize weights
    const totalWeight = vectorWeight + textWeight;
    const normVectorWeight = vectorWeight / totalWeight;
    const normTextWeight = textWeight / totalWeight;
    
    // Add vector candidates
    for (const c of vectorCandidates) {
        candidateMap.set(c.id, { ...c });
    }
    
    // Merge text candidates
    for (const c of textCandidates) {
        const existing = candidateMap.get(c.id);
        if (existing) {
            existing.textScore = c.textScore;
        } else {
            candidateMap.set(c.id, { ...c });
        }
    }
    
    // Compute hybrid scores
    const merged = Array.from(candidateMap.values()).map(c => {
        const vScore = c.vectorScore ?? 0;
        const tScore = c.textScore ?? 0;
        
        // If one score is missing, boost the other
        let hybridScore;
        if (c.vectorScore === null) {
            hybridScore = tScore;
        } else if (c.textScore === null) {
            hybridScore = vScore;
        } else {
            hybridScore = (normVectorWeight * vScore) + (normTextWeight * tScore);
        }
        
        return {
            ...c,
            hybridScore,
        };
    });
    
    // Sort by hybrid score
    return merged.sort((a, b) => b.hybridScore - a.hybridScore);
}

/**
 * Pure vector search (fallback when FTS5 unavailable)
 * @param {Database} db
 * @param {Float32Array} queryEmbedding
 * @param {number} maxResults
 * @returns {Array}
 */
export function vectorSearch(db, queryEmbedding, maxResults = 5) {
    const candidates = getVectorCandidates(db, queryEmbedding, maxResults);
    
    return candidates.map(c => ({
        ...c,
        hybridScore: c.vectorScore,
    }));
}

/**
 * Pure text search (fallback when embeddings unavailable)
 * @param {Database} db
 * @param {string} query
 * @param {number} maxResults
 * @returns {Array}
 */
export function textSearch(db, query, maxResults = 5) {
    const candidates = getTextCandidates(db, query, maxResults);
    
    return candidates.map(c => ({
        ...c,
        hybridScore: c.textScore,
    }));
}
```

### smart-memory/session_memory.js

```javascript
/**
 * Session Memory - Auto-generate and load session summaries
 * 
 * Features:
 * - Auto-summarize sessions when they end
 * - Store summaries with metadata (topics, mood, decisions)
 * - Load hot context on session start
 * - Track active projects and pending items
 */

import fs from 'fs';
import path from 'path';
import crypto from 'crypto';

const MEMORY_DIR = process.env.MEMORY_DIR || '/config/.openclaw/workspace/memory';
const STATE_FILE = path.join(MEMORY_DIR, '.session_state.json');
const HOT_MEMORY_FILE = path.join(MEMORY_DIR, '.hot_memory.md');
const CURRENT_SESSION_FILE = path.join(MEMORY_DIR, '.current_session.json');

/**
 * Get current session state (from file or fresh)
 */
function getCurrentSession() {
    if (fs.existsSync(CURRENT_SESSION_FILE)) {
        try {
            return JSON.parse(fs.readFileSync(CURRENT_SESSION_FILE, 'utf-8'));
        } catch {
            // ignore
        }
    }
    return {
        startTime: null,
        topics: [],
        decisions: [],
        openQuestions: [],
        mood: null,
        projectContext: null,
    };
}

/**
 * Save current session state
 */
function saveCurrentSession(session) {
    fs.writeFileSync(CURRENT_SESSION_FILE, JSON.stringify(session, null, 2));
}

/**
 * Clear current session
 */
function clearCurrentSession() {
    if (fs.existsSync(CURRENT_SESSION_FILE)) {
        fs.unlinkSync(CURRENT_SESSION_FILE);
    }
}

/**
 * Initialize a new session
 */
export function initSession() {
    const session = {
        startTime: new Date().toISOString(),
        topics: [],
        decisions: [],
        openQuestions: [],
        mood: null,
        projectContext: null,
    };
    saveCurrentSession(session);
    
    // Load hot memory if exists
    return loadHotMemory();
}

/**
 * Load hot memory for session start
 */
function loadHotMemory() {
    const hotContext = [];
    
    // 1. Load .hot_memory.md if exists
    if (fs.existsSync(HOT_MEMORY_FILE)) {
        const hotContent = fs.readFileSync(HOT_MEMORY_FILE, 'utf-8');
        hotContext.push({
            type: 'hot_memory',
            content: hotContent,
            source: '.hot_memory.md',
        });
    }
    
    // 2. Load last session summary if exists
    const summaries = getRecentSummaries(1);
    if (summaries.length > 0) {
        hotContext.push({
            type: 'last_session',
            content: summaries[0].content,
            source: summaries[0].file,
        });
    }
    
    // 3. Load active projects
    const projects = getActiveProjects();
    if (projects.length > 0) {
        hotContext.push({
            type: 'active_projects',
            content: projects.map(p => `- ${p.name}: ${p.status}`).join('\n'),
            source: 'project_state',
        });
    }
    
    return hotContext;
}

/**
 * Track something during the session
 */
export function trackDuringSession(type, content) {
    const session = getCurrentSession();
    
    if (!session.startTime) {
        session.startTime = new Date().toISOString();
    }
    
    switch (type) {
        case 'topic':
            if (!session.topics.includes(content)) {
                session.topics.push(content);
            }
            break;
        case 'decision':
            session.decisions.push({
                text: content,
                timestamp: new Date().toISOString(),
            });
            break;
        case 'open_question':
            session.openQuestions.push({
                text: content,
                timestamp: new Date().toISOString(),
            });
            break;
        case 'mood':
            session.mood = content;
            break;
        case 'project':
            session.projectContext = content;
            break;
    }
    
    saveCurrentSession(session);
}

/**
 * Generate session summary
 */
export function generateSummary() {
    const session = getCurrentSession();
    const endTime = new Date().toISOString();
    const duration = session.startTime 
        ? Math.round((new Date(endTime) - new Date(session.startTime)) / 60000)
        : 0;
    
    const summary = {
        startTime: session.startTime,
        endTime,
        durationMinutes: duration,
        topics: session.topics,
        decisions: session.decisions,
        openQuestions: session.openQuestions,
        mood: session.mood,
        projectContext: session.projectContext,
    };
    
    return summary;
}

/**
 * Save session summary to disk
 */
export function saveSessionSummary(summary) {
    const date = new Date().toISOString().split('T')[0];
    const time = new Date().toTimeString().slice(0, 5).replace(':', '');
    const filename = `${date}-${time}-summary.json`;
    const filepath = path.join(MEMORY_DIR, filename);
    
    fs.writeFileSync(filepath, JSON.stringify(summary, null, 2));
    
    // Also append to hot memory
    updateHotMemory(summary);
    
    // Clear current session
    clearCurrentSession();
    
    return filepath;
}

/**
 * Update hot memory file with recent context
 */
function updateHotMemory(summary) {
    const sections = [];
    
    sections.push(`# Hot Memory - Last Updated: ${summary.endTime}\n`);
    
    if (summary.decisions.length > 0) {
        sections.push(`## Recent Decisions\n`);
        summary.decisions.forEach(d => {
            sections.push(`- ${d.text}`);
        });
        sections.push('');
    }
    
    if (summary.openQuestions.length > 0) {
        sections.push(`## Open Questions\n`);
        summary.openQuestions.forEach(q => {
            sections.push(`- ${q.text}`);
        });
        sections.push('');
    }
    
    if (summary.topics.length > 0) {
        sections.push(`## Recent Topics\n`);
        summary.topics.forEach(t => {
            sections.push(`- ${t}`);
        });
        sections.push('');
    }
    
    if (summary.projectContext) {
        sections.push(`## Active Project\n`);
        sections.push(summary.projectContext);
        sections.push('');
    }
    
    fs.writeFileSync(HOT_MEMORY_FILE, sections.join('\n'));
}

/**
 * Get recent session summaries
 */
function getRecentSummaries(count = 5) {
    if (!fs.existsSync(MEMORY_DIR)) return [];
    
    return fs.readdirSync(MEMORY_DIR)
        .filter(f => f.endsWith('-summary.json'))
        .sort()
        .reverse()
        .slice(0, count)
        .map(f => ({
            file: f,
            content: fs.readFileSync(path.join(MEMORY_DIR, f), 'utf-8'),
        }));
}

/**
 * Get active projects from state
 */
function getActiveProjects() {
    if (!fs.existsSync(STATE_FILE)) return [];
    
    try {
        const state = JSON.parse(fs.readFileSync(STATE_FILE, 'utf-8'));
        return state.projects || [];
    } catch {
        return [];
    }
}

/**
 * Set project state
 */
export function setProjectState(projectName, status, details = {}) {
    let state = { projects: [] };
    
    if (fs.existsSync(STATE_FILE)) {
        try {
            state = JSON.parse(fs.readFileSync(STATE_FILE, 'utf-8'));
        } catch {
            // ignore
        }
    }
    
    const existingIndex = state.projects.findIndex(p => p.name === projectName);
    const project = {
        name: projectName,
        status,
        lastUpdated: new Date().toISOString(),
        ...details,
    };
    
    if (existingIndex >= 0) {
        state.projects[existingIndex] = project;
    } else {
        state.projects.push(project);
    }
    
    fs.writeFileSync(STATE_FILE, JSON.stringify(state, null, 2));
}

/**
 * Format hot memory for loading into context
 */
export function formatHotMemoryForContext() {
    const hot = loadHotMemory();
    
    const parts = ['## Hot Memory Context\n'];
    
    hot.forEach(item => {
        switch (item.type) {
            case 'hot_memory':
                parts.push(`### Current State\n${item.content}\n`);
                break;
            case 'last_session':
                const summary = JSON.parse(item.content);
                parts.push(`### Last Session (${summary.startTime})\n`);
                if (summary.decisions.length) {
                    parts.push('**Decisions:** ' + summary.decisions.map(d => d.text).join('; '));
                }
                if (summary.openQuestions.length) {
                    parts.push('**Open:** ' + summary.openQuestions.map(q => q.text).join('; '));
                }
                parts.push('');
                break;
            case 'active_projects':
                parts.push(`### Active Projects\n${item.content}\n`);
                break;
        }
    });
    
    return parts.join('\n');
}

// CLI interface
if (import.meta.url === `file://${process.argv[1]}`) {
    const args = process.argv.slice(2);
    const command = args[0];
    
    switch (command) {
        case '--init':
            initSession();
            console.log('Session initialized');
            break;
            
        case '--track':
            const type = args[1];
            const content = args.slice(2).join(' ');
            trackDuringSession(type, content);
            console.log(`Tracked: ${type} = ${content}`);
            break;
            
        case '--summary':
            const summary = generateSummary();
            const filepath = saveSessionSummary(summary);
            console.log(`Summary saved: ${filepath}`);
            console.log(JSON.stringify(summary, null, 2));
            break;
            
        case '--hot':
            console.log(formatHotMemoryForContext());
            break;
            
        case '--project':
            const projectName = args[1];
            const status = args[2];
            setProjectState(projectName, status);
            console.log(`Project ${projectName}: ${status}`);
            break;
            
        default:
            console.log(`
Session Memory - Context Management

Usage:
  node session_memory.js --init
    Initialize a new session (load hot memory)

  node session_memory.js --track <type> <content>
    Track something during session (topic|decision|open_question|mood|project)

  node session_memory.js --summary
    Generate and save session summary

  node session_memory.js --hot
    Show formatted hot memory for context loading

  node session_memory.js --project <name> <status>
    Set project status
`);
    }
}
```

### smart-memory/smart_memory.js

```javascript
#!/usr/bin/env node
/**
 * Smart Memory - Main CLI Entry Point
 * 
 * Hybrid search with SQLite backend:
 * - FTS5 for keyword search
 * - Vector embeddings for semantic search
 * - Auto-detects sqlite-vec for native vector ops
 * - Hot memory priority: checks .hot_memory.md first
 * 
 * Usage:
 *   node smart_memory.js --sync
 *   node smart_memory.js --search "query" [--max-results 5]
 *   node smart_memory.js --status
 *   node smart_memory.js --hot          # Read hot memory only
 */

import fs from 'fs';
import path from 'path';
import crypto from 'crypto';
import { fileURLToPath } from 'url';

import { initDatabase, upsertChunk, deleteFileChunks, setMeta, getMeta, getStats } from './db.js';
import { createChunks } from './chunker.js';
import { getEmbedding, getEmbeddingDimension } from './embed.js';
import { hybridSearch, vectorSearch, textSearch } from './search.js';
import { getSearchMode, enableFocus, disableFocus, getModeStatus } from './memory_mode.js';
import { focusSearch, shouldSuggestFocus } from './focus_agent.js';
import { readHotMemory, searchHotMemory } from './hot_memory.js';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

// Configuration
const MEMORY_DIR = process.env.MEMORY_DIR || '/config/.openclaw/workspace/memory';
const MEMORY_FILE = process.env.MEMORY_FILE || '/config/.openclaw/workspace/MEMORY.md';
const DB_PATH = process.env.MEMORY_DB_PATH || path.join(__dirname, 'vector-memory.db');

/**
 * Compute hash of file content
 */
function hashContent(content) {
    return crypto.createHash('sha256').update(content).digest('hex');
}

/**
 * Sync a single file to the database
 */
async function syncFile(db, filePath) {
    const content = fs.readFileSync(filePath, 'utf-8');
    const contentHash = hashContent(content);
    const relativePath = path.relative('/config/.openclaw/workspace', filePath);
    
    // Check if file needs syncing
    const existingChunks = db.prepare('SELECT content_hash FROM chunks WHERE path = ? LIMIT 1').all(relativePath);
    if (existingChunks.length > 0 && existingChunks[0].content_hash === contentHash) {
        return { path: relativePath, chunks: 0, skipped: true };
    }
    
    // Delete old chunks for this file
    deleteFileChunks(db, relativePath);
    
    // Create chunks
    const chunks = createChunks(content, 1);
    console.error(`  ${relativePath}: ${chunks.length} chunks`);
    
    let embedded = 0;
    for (const chunk of chunks) {
        try {
            const embedding = await getEmbedding(chunk.content.slice(0, 2000));
            upsertChunk(db, {
                path: relativePath,
                startLine: chunk.startLine,
                endLine: chunk.endLine,
                content: chunk.content,
                hash: contentHash,
            }, embedding);
            embedded++;
        } catch (err) {
            console.error(`    Error embedding chunk: ${err.message}`);
        }
    }
    
    return { path: relativePath, chunks: embedded, skipped: false };
}

/**
 * Sync all memory files
 */
async function syncAll() {
    console.error('Starting memory sync...\n');
    
    const db = initDatabase(DB_PATH);
    const results = [];
    
    // Sync MEMORY.md
    if (fs.existsSync(MEMORY_FILE)) {
        results.push(await syncFile(db, MEMORY_FILE));
    }
    
    // Sync memory/ directory
    if (fs.existsSync(MEMORY_DIR)) {
        const files = fs.readdirSync(MEMORY_DIR)
            .filter(f => f.endsWith('.md'))
            .map(f => path.join(MEMORY_DIR, f));
        
        for (const file of files) {
            results.push(await syncFile(db, file));
        }
    }
    
    // Update metadata
    setMeta(db, 'last_sync', new Date().toISOString());
    setMeta(db, 'model_name', 'Xenova/all-MiniLM-L6-v2');
    setMeta(db, 'embedding_dim', String(getEmbeddingDimension()));
    
    const totalChunks = results.reduce((sum, r) => sum + r.chunks, 0);
    const skippedFiles = results.filter(r => r.skipped).length;
    
    console.error(`\n✓ Sync complete: ${totalChunks} chunks (${skippedFiles} files unchanged)`);
    
    db.close();
}

/**
 * Search memory (fast mode - direct vector similarity)
 */
async function performSearchFast(query, maxResults = 5, includeHot = true) {
    const output = {
        query,
        mode: 'fast',
    };
    
    // Check hot memory first if requested
    if (includeHot) {
        const hotResults = searchHotMemory(query);
        if (hotResults.found) {
            output.hotMemory = hotResults;
        }
    }
    
    const db = initDatabase(DB_PATH);
    
    console.error(`[Fast Mode] Searching: "${query}"\n`);
    
    // Get query embedding
    const queryEmbedding = await getEmbedding(query);
    
    // Perform hybrid search
    const results = hybridSearch(db, query, queryEmbedding, { maxResults });
    
    // Format output
    output.results = results.map(r => ({
        path: r.path,
        from: r.startLine,
        lines: r.endLine - r.startLine + 1,
        score: Math.round(r.hybridScore * 100) / 100,
        snippet: r.content.slice(0, 500) + (r.content.length > 500 ? '...' : ''),
    }));
    
    console.log(JSON.stringify(output, null, 2));
    
    db.close();
}

/**
 * Search memory (focus mode - curated retrieval)
 */
async function performSearchFocus(query, maxResults = 5, includeHot = true) {
    const output = {
        query,
        mode: 'focus',
    };
    
    // Check hot memory first if requested
    if (includeHot) {
        const hotResults = searchHotMemory(query);
        if (hotResults.found) {
            output.hotMemory = hotResults;
        }
    }
    
    const result = await focusSearch(query, { selectionCount: maxResults });
    
    // Combine results
    output.confidence = result.confidence;
    output.sources = result.sources;
    output.synthesis = result.synthesis;
    output.facts = result.facts;
    
    console.log(JSON.stringify(output, null, 2));
}

/**
 * Search memory (auto-detect mode based on current setting)
 */
async function performSearch(query, maxResults = 5, forceMode = null, includeHot = true) {
    const mode = forceMode || getSearchMode();
    
    if (mode === 'focus') {
        await performSearchFocus(query, maxResults, includeHot);
    } else {
        await performSearchFast(query, maxResults, includeHot);
    }
}

/**
 * Get status
 */
function showStatus() {
    const db = initDatabase(DB_PATH);
    const stats = getStats(db);
    const mode = getSearchMode();
    
    // Also check hot memory
    const hotMemory = readHotMemory();
    
    const output = {
        status: 'ok',
        database: DB_PATH,
        model: stats.modelName || 'Xenova/all-MiniLM-L6-v2',
        embeddingDimension: getEmbeddingDimension(),
        sqliteVec: stats.sqliteVecAvailable,
        chunks: stats.chunkCount,
        lastSync: stats.lastSync,
        searchMode: mode,
        hotMemory: hotMemory.found ? {
            lastUpdated: hotMemory.lastUpdated,
            hasActiveProject: !!hotMemory.data?.activeProject,
            hasRecentDecisions: (hotMemory.data?.recentDecisions?.length || 0) > 0,
        } : null,
    };
    
    console.log(JSON.stringify(output, null, 2));
    
    db.close();
}

/**
 * Read hot memory
 */
function showHotMemory() {
    const hotMemory = readHotMemory();
    
    if (!hotMemory.found) {
        console.log(JSON.stringify({
            found: false,
            message: 'No .hot_memory.md file found',
        }, null, 2));
        return;
    }
    
    console.log(JSON.stringify(hotMemory, null, 2));
}

/**
 * Main CLI handler
 */
async function main() {
    const args = process.argv.slice(2);
    const command = args[0];
    
    switch (command) {
        case '--sync':
            await syncAll();
            break;
            
        case '--search': {
            const query = args[1];
            if (!query) {
                console.error('Usage: --search "query" [--max-results N] [--focus] [--no-hot]');
                process.exit(1);
            }
            
            const maxResultsIdx = args.indexOf('--max-results');
            const maxResults = maxResultsIdx >= 0 
                ? parseInt(args[maxResultsIdx + 1]) || 5
                : 5;
            
            const forceFocus = args.includes('--focus');
            const forceFast = args.includes('--fast');
            const noHot = args.includes('--no-hot');
            
            let forceMode = null;
            if (forceFocus) forceMode = 'focus';
            if (forceFast) forceMode = 'fast';
            
            await performSearch(query, maxResults, forceMode, !noHot);
            break;
        }
            
        case '--status':
            showStatus();
            break;
            
        case '--hot':
            showHotMemory();
            break;
            
        case '--focus': {
            const result = enableFocus();
            console.error('[Focus Mode] Enabled');
            console.log(JSON.stringify(result, null, 2));
            break;
        }
            
        case '--unfocus':
        case '--fast': {
            const result = disableFocus();
            console.error('[Focus Mode] Disabled');
            console.log(JSON.stringify(result, null, 2));
            break;
        }
            
        case '--mode': {
            const result = getModeStatus();
            console.log(JSON.stringify(result, null, 2));
            break;
        }
            
        default:
            console.log(`
Smart Memory v2.1 - Hybrid Search with SQLite + Focus Agent

Usage:
  node smart_memory.js --sync
    Index all memory files (MEMORY.md + memory/*.md)

  node smart_memory.js --search "query" [--max-results N] [--focus|--fast] [--no-hot]
    Search memory using current mode (or override with --focus/--fast)
    Checks .hot_memory.md first, then vector search (use --no-hot to skip)

  node smart_memory.js --status
    Show database statistics, current mode, and hot memory status

  node smart_memory.js --hot
    Read .hot_memory.md directly (working memory)

  node smart_memory.js --focus
    Enable Focus Mode (curated retrieval)

  node smart_memory.js --unfocus (or --fast)
    Disable Focus Mode (standard retrieval)

  node smart_memory.js --mode
    Show current search mode status

Modes:
  fast (default)
    Direct vector similarity search + hot memory check
    Quick, efficient for simple lookups
    
  focus
    Multi-pass curation via Focus Agent + hot memory check:
      1. Check .hot_memory.md for active context
      2. Retrieve 20+ chunks via vector search
      3. Rank by weighted relevance
      4. Synthesize into coherent narrative
    Higher quality for complex decisions

Environment:
  MEMORY_DIR      - Path to memory directory (default: ./memory)
  MEMORY_FILE     - Path to MEMORY.md (default: ./MEMORY.md)
  MEMORY_DB_PATH  - Path to SQLite database (default: ./vector-memory.db)
`);
    }
}

main().catch(err => {
    console.error('Error:', err.message);
    process.exit(1);
});
```

### smart-memory/vector_memory_local.js

```javascript
#!/usr/bin/env node
/**
 * Local Vector Memory using Transformers.js
 * 100% local embeddings - no API calls, no Docker
 * 
 * Model: all-MiniLM-L6-v2 (384 dims, ~80MB)
 * Storage: JSON file (same format as simple version)
 */

import fs from 'fs';
import path from 'path';
import crypto from 'crypto';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

// Paths
const MEMORY_DIR = '/config/.openclaw/workspace/memory';
const MEMORY_FILE = '/config/.openclaw/workspace/MEMORY.md';
const VECTOR_DB_PATH = '/config/.openclaw/workspace/vector-memory/vectors_local.json';
const MODEL_NAME = 'Xenova/all-MiniLM-L6-v2';

// Lazy-loaded pipeline
let embedder = null;

async function getEmbedder() {
    if (embedder) return embedder;
    
    console.error('Loading embedding model (first time, ~80MB)...');
    
    // Dynamic import for ES modules
    const { pipeline, env } = await import('@xenova/transformers');
    
    // Use local cache in workspace
    env.cacheDir = '/config/.openclaw/workspace/.cache/transformers';
    
    embedder = await pipeline('feature-extraction', MODEL_NAME, {
        quantized: true, // Smaller, faster
    });
    
    console.error('Model loaded!');
    return embedder;
}

// Get embedding for text
async function getEmbedding(text) {
    const pipe = await getEmbedder();
    const result = await pipe(text, { pooling: 'mean', normalize: true });
    return Array.from(result.data);
}

// Cosine similarity
function cosineSimilarity(vec1, vec2) {
    let dot = 0, mag1 = 0, mag2 = 0;
    for (let i = 0; i < vec1.length; i++) {
        dot += vec1[i] * vec2[i];
        mag1 += vec1[i] * vec1[i];
        mag2 += vec2[i] * vec2[i];
    }
    return dot / (Math.sqrt(mag1) * Math.sqrt(mag2) || 1);
}

// Semantic chunking (split on headers/paragraphs, not just lines)
function semanticChunks(text) {
    // Split on markdown headers or double newlines
    const sections = text.split(/\n(?=#{1,6}\s)/).filter(s => s.trim());
    
    const chunks = [];
    let currentLine = 1;
    
    for (const section of sections) {
        const lines = section.split('\n');
        const lineCount = lines.length;
        
        // If section is too big, split it
        if (lineCount > 100) {
            for (let i = 0; i < lines.length; i += 50) {
                const chunkLines = lines.slice(i, i + 50);
                chunks.push({
                    content: chunkLines.join('\n'),
                    startLine: currentLine + i,
                    endLine: currentLine + Math.min(i + 50, lines.length) - 1,
                });
            }
        } else {
            chunks.push({
                content: section,
                startLine: currentLine,
                endLine: currentLine + lineCount - 1,
            });
        }
        
        currentLine += lineCount;
    }
    
    return chunks;
}

// Load/create database
function loadDB() {
    if (fs.existsSync(VECTOR_DB_PATH)) {
        return JSON.parse(fs.readFileSync(VECTOR_DB_PATH, 'utf-8'));
    }
    return { chunks: [], lastSync: null, model: MODEL_NAME };
}

function saveDB(db) {
    fs.mkdirSync(path.dirname(VECTOR_DB_PATH), { recursive: true });
    fs.writeFileSync(VECTOR_DB_PATH, JSON.stringify(db, null, 2));
}

function hashFile(content) {
    return crypto.createHash('md5').update(content).digest('hex');
}

// Sync a file
async function syncFile(filePath, db) {
    const content = fs.readFileSync(filePath, 'utf-8');
    const fileHash = hashFile(content);
    const relativePath = path.relative('/config/.openclaw/workspace', filePath);
    
    // Remove old chunks
    const beforeCount = db.chunks.length;
    db.chunks = db.chunks.filter(c => c.path !== relativePath);
    
    // Create semantic chunks
    const chunks = semanticChunks(content);
    console.error(`Embedding ${chunks.length} chunks for ${relativePath}...`);
    
    let embedded = 0;
    for (const chunk of chunks) {
        try {
            const embedding = await getEmbedding(chunk.content.slice(0, 500));
            db.chunks.push({
                path: relativePath,
                startLine: chunk.startLine,
                endLine: chunk.endLine,
                content: chunk.content,
                embedding: embedding,
                hash: fileHash,
            });
            embedded++;
            
            // Progress indicator
            if (embedded % 5 === 0) {
                process.stderr.write('.');
            }
        } catch (err) {
            console.error(`\nError embedding chunk: ${err.message}`);
        }
    }
    
    console.error(` done (${embedded} chunks)`);
    return embedded;
}

// Sync all files
async function syncAll() {
    console.error('Starting local vector memory sync...');
    console.error(`Model: ${MODEL_NAME}\n`);
    
    const db = loadDB();
    let total = 0;
    
    if (fs.existsSync(MEMORY_FILE)) {
        total += await syncFile(MEMORY_FILE, db);
    }
    
    if (fs.existsSync(MEMORY_DIR)) {
        const files = fs.readdirSync(MEMORY_DIR)
            .filter(f => f.endsWith('.md'))
            .map(f => path.join(MEMORY_DIR, f));
        
        for (const file of files) {
            total += await syncFile(file, db);
        }
    }
    
    db.lastSync = new Date().toISOString();
    saveDB(db);
    
    console.error(`\nTotal embedded: ${total} chunks`);
    console.error(`Database: ${VECTOR_DB_PATH}`);
}

// Search
async function search(query, maxResults = 5) {
    const db = loadDB();
    
    if (db.chunks.length === 0) {
        console.error('No chunks indexed. Run --sync first.');
        return [];
    }
    
    console.error(`Searching: "${query}"`);
    const queryEmbedding = await getEmbedding(query);
    
    // Score all chunks
    const scored = db.chunks.map(chunk => ({
        ...chunk,
        score: cosineSimilarity(queryEmbedding, chunk.embedding),
    }));
    
    // Sort and filter
    const results = scored
        .filter(c => c.score > 0.3)
        .sort((a, b) => b.score - a.score)
        .slice(0, maxResults);
    
    // Merge adjacent chunks from same file
    const merged = [];
    let current = null;
    
    for (const r of results) {
        if (current && current.path === r.path && r.startLine <= current.endLine + 5) {
            // Merge
            current.content += '\n' + r.content;
            current.endLine = r.endLine;
            current.score = Math.max(current.score, r.score);
        } else {
            if (current) merged.push(current);
            current = { ...r };
        }
    }
    if (current) merged.push(current);
    
    return merged.slice(0, maxResults);
}

// Get full content from file
// SECURE: Prevents path traversal by resolving and validating path
function getFullContent(filePath, startLine, endLine) {
    const WORKSPACE = '/config/.openclaw/workspace';
    
    // Resolve to absolute path and normalize
    const requestedPath = path.resolve(WORKSPACE, filePath);
    const workspaceRoot = path.resolve(WORKSPACE);
    
    // SECURITY: Ensure the resolved path is within the workspace
    if (!requestedPath.startsWith(workspaceRoot)) {
        console.error('Security: Path traversal attempt blocked:', filePath);
        return null;
    }
    
    // Only allow .md files from memory/ or MEMORY.md
    const relativePath = path.relative(workspaceRoot, requestedPath);
    const isAllowed = relativePath === 'MEMORY.md' || 
                      relativePath.startsWith('memory/') ||
                      relativePath.startsWith('.hot_memory.md');
    
    if (!isAllowed) {
        console.error('Security: Path outside allowed memory directories:', filePath);
        return null;
    }
    
    if (!fs.existsSync(requestedPath)) return null;
    
    const content = fs.readFileSync(requestedPath, 'utf-8');
    const lines = content.split('\n');
    const slice = lines.slice(startLine - 1, endLine);
    
    return {
        path: filePath,
        from: startLine,
        content: slice.join('\n'),
    };
}

// CLI
async function main() {
    const args = process.argv.slice(2);
    const command = args[0];
    
    if (command === '--sync') {
        await syncAll();
    } else if (command === '--search') {
        const query = args[1];
        const maxResults = parseInt(args.find((a, i) => args[i-1] === '--max-results') || '5');
        
        if (!query) {
            console.error('Usage: --search "query" [--max-results N]');
            process.exit(1);
        }
        
        const results = await search(query, maxResults);
        
        // Fetch full content
        const fullResults = results.map(r => {
            const full = getFullContent(r.path, r.startLine, r.endLine);
            return full ? {
                ...full,
                score: r.score,
            } : null;
        }).filter(Boolean);
        
        console.log(JSON.stringify({
            query,
            results: fullResults.map(r => ({
                path: r.path,
                from: r.from,
                lines: r.content.split('\n').length,
                score: Math.round(r.score * 100) / 100,
                snippet: r.content.slice(0, 500) + (r.content.length > 500 ? '...' : ''),
            })),
        }, null, 2));
    } else if (command === '--status') {
        const db = loadDB();
        console.log(JSON.stringify({
            status: 'ok',
            model: db.model || 'unknown',
            chunks: db.chunks.length,
            lastSync: db.lastSync,
        }, null, 2));
    } else {
        console.log(`
Local Vector Memory (100% Local)
Model: ${MODEL_NAME}

Usage:
  node vector_memory_local.js --sync
  node vector_memory_local.js --search "query" [--max-results 5]
  node vector_memory_local.js --status

First run will download ~80MB model to .cache/transformers/
`);
    }
}

main().catch(err => {
    console.error('Error:', err);
    process.exit(1);
});
```

