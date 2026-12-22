---
name: vector-memory
description: Smart memory search with automatic vector fallback. Uses semantic embeddings when available, falls back to built-in search otherwise. Zero configuration - works immediately after ClawHub install. No setup required - just install and memory_search works immediately, gets better after optional sync.
---

# Vector Memory

Smart memory search that **automatically selects the best method**:
- **Vector search** (semantic, high quality) when synced
- **Built-in search** (keyword, fast) as fallback

**Zero configuration required.** Works immediately after install.

## Quick Start

### Install from ClawHub
```bash
npx clawhub install vector-memory
```

Done! `memory_search` now works with automatic method selection.

### Optional: Sync for Better Results
```bash
node vector-memory/smart_memory.js --sync
```

After sync, searches use neural embeddings for semantic understanding.

## How It Works

### Smart Selection
```javascript
// Same call, automatic best method
memory_search("James principles values") 

// If vector ready: finds "autonomy, competence, creation" (semantic match)
// If not ready: uses keyword search (fallback)
```

### Behavior Flow
1. **Check**: Is vector index ready?
2. **Yes**: Use semantic search (synonyms, concepts)
3. **No**: Use built-in search (keywords)
4. **Vector fails**: Automatically fall back

## Tools

### memory_search
**Auto-selects best method**

Parameters:
- `query` (string): Search query
- `max_results` (number): Max results (default: 5)

Returns: Matches with path, lines, score, snippet

### memory_get
Get full content from file.

### memory_sync
Index memory files for vector search. Run after edits.

### memory_status
Check which method is active.

## Comparison

| Feature | Built-in | Vector | Smart Wrapper |
|---------|----------|--------|---------------|
| Synonyms | ❌ | ✅ | ✅ (when ready) |
| Setup | Built-in | Requires sync | ✅ Zero config |
| Fallback | N/A | Manual | ✅ Automatic |

## Usage

**Immediate (no action needed):**
```bash
node vector-memory/smart_memory.js --search "query"
```

**Better quality (after sync):**
```bash
# One-time setup
node vector-memory/smart_memory.js --sync

# Now all searches use vector
node vector-memory/smart_memory.js --search "query"
```

## Files

| File | Purpose |
|------|---------|
| `smart_memory.js` | Main entry - auto-selects method |
| `vector_memory_local.js` | Vector implementation |
| `memory.js` | OpenClaw wrapper |

## Configuration

**None required.** 

Optional environment variables:
```bash
export MEMORY_DIR=/path/to/memory
export MEMORY_FILE=/path/to/MEMORY.md
```

## Scaling

- **< 1000 chunks**: Built-in + JSON (current)
- **> 1000 chunks**: Use pgvector (see references/pgvector.md)

## References

- [Integration](references/integration.md) - Detailed setup
- [pgvector](references/pgvector.md) - Large-scale deployment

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

# Vector Memory for OpenClaw

**Zero-configuration smart memory search**. Automatically uses neural embeddings when available, falls back to built-in search otherwise.

```bash
# Install and it just works
npx clawhub install vector-memory

# Optional: sync for better quality
node vector-memory/smart_memory.js --sync
```

## ✨ The Magic

**Same function call. Automatic best method.**

```javascript
// This automatically does the right thing
memory_search("User principles values")

// If vector synced: finds "autonomy, competence, creation" (semantic!)
// If not synced: uses keyword search (fallback)
```

No configuration. No manual switching. No broken workflows.

## 🚀 Quick Start

### From ClawHub (Recommended)
```bash
npx clawhub install vector-memory
```
Done. `memory_search` now has smart fallback.

### From GitHub
```bash
curl -sL https://raw.githubusercontent.com/YOUR_USERNAME/vector-memory-openclaw/main/install.sh | bash
```

### Manual
```bash
git clone https://github.com/YOUR_USERNAME/vector-memory-openclaw.git
cd vector-memory-openclaw/vector-memory && npm install
```

## 🎯 How It Works

```
User searches
      │
      ▼
┌─────────────┐
│ Vector ready?│
└──────┬──────┘
   Yes │    │ No
      ▼     ▼
┌────────┐ ┌──────────┐
│ Neural │ │ Keyword  │
│ Search │ │ Search   │
│ (best) │ │ (fast)   │
└────┬───┘ └────┬─────┘
     │          │
     └────┬─────┘
          ▼
    ┌────────────┐
    │  Results   │
    └────────────┘
```

**Zero config philosophy:**
1. Install → Works immediately (built-in fallback)
2. Sync → Gets better (vector embeddings)
3. Use → Always best available

## 📊 Before & After

| Query | Without Skill | With Skill (Default) | With Skill (Synced) |
|-------|--------------|---------------------|---------------------|
| "User collaboration style" | ⚠️ Weak | ✅ Better | ✅ "work with me, not just for me" |
| "Agent origin" | ⚠️ Weak | ✅ Better | ✅ "Agent to Agent transfer" |
| "values beliefs" | ⚠️ Literal | ✅ Improved | ✅ Semantic match |

## 🛠️ Usage

### In OpenClaw
Just use `memory_search`:
```javascript
const results = await memory_search("what we discussed", 5);
// Automatically uses best available method
```

### CLI
```bash
# Search (auto-selects method)
node vector-memory/smart_memory.js --search "your query"

# Check what's active
node vector-memory/smart_memory.js --status

# Sync for better quality
node vector-memory/smart_memory.js --sync
```

## 📁 What's Included

```
vector-memory/
├── smart_memory.js           ← Main entry (auto-selects)
├── vector_memory_local.js    ← Neural embeddings
├── memory.js                 ← OpenClaw wrapper
├── package.json              ← Dependencies
└── references/
    ├── integration.md        ← Setup guide
    └── pgvector.md          ← Scale guide

skills/
└── vector-memory/
    ├── skill.json            ← OpenClaw manifest
    └── README.md             ← Skill docs
```

## 🔧 Requirements

- Node.js 18+
- ~80MB disk space (for model, cached after download)
- OpenClaw (or any Node.js agent)

## 🎛️ Tools

| Tool | Purpose |
|------|---------|
| `memory_search` | Smart search with auto-fallback |
| `memory_get` | Retrieve full content |
| `memory_sync` | Index for vector search |
| `memory_status` | Check which method is active |

## 🔄 Auto-Sync (Optional)

Add to `HEARTBEAT.md`:
```bash
if [ -n "$(find memory MEMORY.md -newer vector-memory/.last_sync 2>/dev/null)" ]; then
    node vector-memory/smart_memory.js --sync && touch vector-memory/.last_sync
fi
```

## 📈 Performance

| Method | Quality | Speed | When Used |
|--------|---------|-------|-----------|
| Vector | ⭐⭐⭐⭐⭐ | ~100ms | After sync |
| Built-in | ⭐⭐⭐ | ~10ms | Fallback / Before sync |

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| **"Vector not ready"** | Run: `node smart_memory.js --sync` |
| **No results found** | Check that MEMORY.md exists; try broader query |
| **First sync slow** | Normal - downloading ~80MB model; subsequent syncs fast |
| **Low quality results** | Sync again after editing memory files |
| **Want pure built-in?** | Don't sync - built-in always available as fallback |

## 🧪 Verify Installation

```bash
node vector-memory/smart_memory.js --test
```

Checks: dependencies, vector index, search functionality, memory files.

## 📋 For Agent Developers

Add to your `AGENTS.md`:
```markdown
## Memory Recall
Before answering about prior work, decisions, preferences:
1. Run memory_search with relevant query
2. Use memory_get for full context
3. If low confidence, say you checked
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

## 🤝 Contributing

PRs welcome! See `CONTRIBUTING.md` (create one if needed).

## 📜 License

MIT

## 🙏 Acknowledgments

- Embeddings: [Xenova Transformers](https://github.com/xenova/transformers.js)
- Model: `sentence-transformers/all-MiniLM-L6-v2`
- Inspired by OpenClaw's memory system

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

### vector-memory/references/integration.md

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

### vector-memory/references/pgvector.md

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
  "slug": "vector-memory",
  "displayName": "vector-memory",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770273377180,
    "commit": "https://github.com/clawdbot/skills/commit/f2fda1d417edab2795db7bb7ffc5f6db31aec0c7"
  },
  "history": []
}
```

### install.sh

```shell
#!/bin/bash
# One-line installer for Vector Memory
# Usage: curl -sL https://raw.githubusercontent.com/YOUR_USERNAME/vector-memory-openclaw/main/install.sh | bash

set -e

echo "🧠 Installing Vector Memory for OpenClaw..."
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
echo "📥 Downloading Vector Memory..."
REPO_URL="https://github.com/YOUR_USERNAME/vector-memory-openclaw"

if command -v git &> /dev/null; then
    # Git available - clone
    cd /tmp
    rm -rf vector-memory-temp 2>/dev/null || true
    git clone --depth 1 "$REPO_URL.git" vector-memory-temp
    
    # Copy files
    cp -r vector-memory-temp/skills/vector-memory "$WORKSPACE/skills/"
    cp -r vector-memory-temp/vector-memory "$WORKSPACE/"
    rm -rf vector-memory-temp
else
    # No git - download tarball
    cd /tmp
    curl -L "$REPO_URL/archive/main.tar.gz" | tar xz
    cp -r vector-memory-openclaw-main/skills/vector-memory "$WORKSPACE/skills/"
    cp -r vector-memory-openclaw-main/vector-memory "$WORKSPACE/"
    rm -rf vector-memory-openclaw-main
fi

echo "✅ Files installed"
echo ""

# Install dependencies
echo "📦 Installing dependencies..."
cd "$WORKSPACE/vector-memory"
npm install --silent

echo "✅ Dependencies installed"
echo ""

# Initial sync
echo "🔄 Indexing memory files..."
node vector_memory_local.js --sync

echo ""
echo "🎉 Installation complete!"
echo ""
echo "Quick test:"
echo "  node vector-memory/vector_memory_local.js --search 'test query'"
echo ""
echo "To use in OpenClaw, the skill is already configured."
echo "The memory_search tool now uses vector embeddings!"
```

### skills/vector-memory/skill.json

```json
{
  "name": "vector-memory",
  "version": "2.1.1",
  "description": "Smart memory search with automatic vector fallback. Uses semantic embeddings when available, falls back to built-in search otherwise. Zero configuration - works immediately after install.",
  "author": "Nyx",
  "tools": [
    {
      "name": "memory_search",
      "description": "Search memory files with automatic method selection. Uses vector embeddings (semantic search) if indexed, otherwise falls back to built-in keyword search. Zero configuration required.",
      "command": "node {{workspace}}/vector-memory/smart_memory.js --search \"{{query}}\" --max-results {{max_results|5}}",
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
      "name": "memory_get",
      "description": "Get full content from a memory file by path and line range.",
      "command": "node {{workspace}}/vector-memory/smart_memory.js --get \"{{file_path}}\" {{from_line}} {{line_count}}",
      "args": {
        "file_path": {
          "type": "string",
          "description": "Path to memory file (e.g., MEMORY.md or memory/2026-02-04.md)",
          "required": true
        },
        "from_line": {
          "type": "number",
          "description": "Starting line number (1-indexed)",
          "required": true
        },
        "line_count": {
          "type": "number",
          "description": "Number of lines to retrieve",
          "required": true
        }
      }
    },
    {
      "name": "memory_sync",
      "description": "Sync memory files to vector index for better search quality. Run after editing memory files.",
      "command": "node {{workspace}}/vector-memory/smart_memory.js --sync"
    },
    {
      "name": "memory_status",
      "description": "Check memory system status - vector index ready, chunks indexed, last sync time.",
      "command": "node {{workspace}}/vector-memory/smart_memory.js --status"
    }
  ]
}
```

### vector-memory/memory.js

```javascript
#!/usr/bin/env node
/**
 * OpenClaw Memory Tool Replacement
 * Drop-in replacement for built-in memory_search using vector embeddings
 * 
 * This script provides the same interface as OpenClaw's memory_search
 * but uses 100% local vector embeddings instead of string similarity.
 */

import { execSync } from 'child_process';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const WORKSPACE = '/config/.openclaw/workspace';

/**
 * Search memory using vector embeddings
 * Compatible with OpenClaw's memory_search output format
 */
export async function memorySearch(query, maxResults = 5) {
    try {
        const result = execSync(
            `node vector-memory/vector_memory_local.js --search ${JSON.stringify(query)} --max-results ${maxResults}`,
            { 
                cwd: WORKSPACE, 
                encoding: 'utf-8',
                timeout: 30000 // 30 second timeout for model loading
            }
        );
        
        const parsed = JSON.parse(result);
        
        // Convert to OpenClaw-compatible format
        return parsed.results.map(r => ({
            path: r.path,
            lines: `${r.from}-${r.from + r.lines - 1}`,
            score: r.score,
            snippet: r.snippet
        }));
    } catch (error) {
        console.error('Vector memory search failed:', error.message);
        // Return empty array on failure (graceful degradation)
        return [];
    }
}

/**
 * Get full content from a memory file
 * Compatible with OpenClaw's memory_get
 */
export function memoryGet(filePath, from, lines) {
    try {
        const fs = require('fs');
        const path = require('path');
        const fullPath = path.join(WORKSPACE, filePath);
        
        if (!fs.existsSync(fullPath)) {
            return null;
        }
        
        const content = fs.readFileSync(fullPath, 'utf-8');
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
            'node vector-memory/vector_memory_local.js --sync',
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
            'node vector-memory/vector_memory_local.js --status',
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

// CLI interface for direct usage
if (process.argv[1] === fileURLToPath(import.meta.url)) {
    const args = process.argv.slice(2);
    const command = args[0];
    
    if (command === '--search') {
        const query = args[1];
        const maxResults = parseInt(args.find((a, i) => args[i-1] === '--max-results') || '5');
        const results = await memorySearch(query, maxResults);
        console.log(JSON.stringify(results, null, 2));
    } else if (command === '--get') {
        const filePath = args[1];
        const from = parseInt(args[2]);
        const lines = parseInt(args[3]);
        const result = memoryGet(filePath, from, lines);
        console.log(JSON.stringify(result, null, 2));
    } else if (command === '--sync') {
        memorySync();
    } else if (command === '--status') {
        const status = memoryStatus();
        console.log(JSON.stringify(status, null, 2));
    } else {
        console.log(`
OpenClaw Vector Memory Integration

Usage:
  --search "query" [--max-results 5]
  --get <file-path> <from-line> <line-count>
  --sync
  --status

Examples:
  node memory.js --search "James values"
  node memory.js --get MEMORY.md 1 20
  node memory.js --sync
`);
    }
}
```

### vector-memory/package.json

```json
{
  "name": "vector-memory-local",
  "version": "1.0.0",
  "description": "100% local vector memory using transformers.js embeddings",
  "main": "vector_memory_local.js",
  "type": "module",
  "dependencies": {
    "@xenova/transformers": "^2.17.2"
  }
}
```

### vector-memory/smart_memory.js

```javascript
#!/usr/bin/env node
/**
 * Smart Memory Search Wrapper
 * Automatically uses vector search when available, falls back to built-in
 * 
 * This is the default memory_search tool when the vector-memory skill is installed.
 * No configuration needed - works out of the box.
 */

import { execSync } from 'child_process';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const WORKSPACE = process.env.OPENCLAW_WORKSPACE || '/config/.openclaw/workspace';

/**
 * Check if vector memory is ready to use
 */
function isVectorMemoryReady() {
    const vectorDbPath = path.join(WORKSPACE, 'vector-memory', 'vectors_local.json');
    
    if (!fs.existsSync(vectorDbPath)) {
        return false;
    }
    
    try {
        const db = JSON.parse(fs.readFileSync(vectorDbPath, 'utf-8'));
        return db.chunks && db.chunks.length > 0;
    } catch {
        return false;
    }
}

/**
 * Built-in memory search (fallback)
 * Simple keyword-based search through memory files
 */
function builtInMemorySearch(query, maxResults = 5) {
    const results = [];
    const queryLower = query.toLowerCase();
    const queryWords = queryLower.split(/\s+/).filter(w => w.length > 2);
    
    // Search MEMORY.md and memory/ directory
    const filesToSearch = [
        path.join(WORKSPACE, 'MEMORY.md'),
        ...fs.readdirSync(path.join(WORKSPACE, 'memory'))
            .filter(f => f.endsWith('.md'))
            .map(f => path.join(WORKSPACE, 'memory', f))
    ].filter(f => fs.existsSync(f));
    
    for (const filePath of filesToSearch) {
        const content = fs.readFileSync(filePath, 'utf-8');
        const lines = content.split('\n');
        
        // Score each line
        for (let i = 0; i < lines.length; i++) {
            const line = lines[i].toLowerCase();
            let score = 0;
            
            // Check for query words
            for (const word of queryWords) {
                if (line.includes(word)) {
                    score += 1;
                }
            }
            
            if (score > 0) {
                const relativePath = path.relative(WORKSPACE, filePath);
                // Get context (5 lines before/after)
                const start = Math.max(0, i - 2);
                const end = Math.min(lines.length, i + 3);
                const snippet = lines.slice(start, end).join('\n');
                
                results.push({
                    path: relativePath,
                    lines: `${i + 1}-${i + 1}`,
                    score: score / queryWords.length,
                    snippet: snippet.slice(0, 300)
                });
            }
        }
    }
    
    // Sort by score and return top results
    return results
        .sort((a, b) => b.score - a.score)
        .slice(0, maxResults);
}

/**
 * Vector memory search (preferred)
 */
async function vectorMemorySearch(query, maxResults = 5) {
    try {
        const result = execSync(
            `node vector-memory/vector_memory_local.js --search ${JSON.stringify(query)} --max-results ${maxResults}`,
            { 
                cwd: WORKSPACE, 
                encoding: 'utf-8',
                timeout: 30000
            }
        );
        
        const parsed = JSON.parse(result);
        
        // Convert to standard format
        return parsed.results.map(r => ({
            path: r.path,
            lines: `${r.from}-${r.from + r.lines - 1}`,
            score: r.score,
            snippet: r.snippet
        }));
    } catch (error) {
        throw new Error(`Vector search failed: ${error.message}`);
    }
}

/**
 * Smart memory search - auto-selects best method
 */
export async function memorySearch(query, maxResults = 5) {
    // Try vector search first if available
    if (isVectorMemoryReady()) {
        try {
            const results = await vectorMemorySearch(query, maxResults);
            if (results.length > 0) {
                // Add metadata to indicate vector was used
                results._method = 'vector';
                return results;
            }
        } catch (err) {
            // Vector failed, fall through to built-in
            console.error(`Vector search error (falling back): ${err.message}`);
        }
    }
    
    // Fall back to built-in search
    const results = builtInMemorySearch(query, maxResults);
    results._method = 'builtin';
    return results;
}

/**
 * Get full content from memory file
 */
export function memoryGet(filePath, from, lines) {
    try {
        const fullPath = path.join(WORKSPACE, filePath);
        
        if (!fs.existsSync(fullPath)) {
            return null;
        }
        
        const content = fs.readFileSync(fullPath, 'utf-8');
        const allLines = content.split('\n');
        const lineCount = parseInt(lines) || 50;
        const startLine = parseInt(from) || 1;
        const slice = allLines.slice(startLine - 1, startLine - 1 + lineCount);
        
        return {
            path: filePath,
            from: startLine,
            content: slice.join('\n')
        };
    } catch (error) {
        console.error(`Memory get error: ${error.message}`);
        return null;
    }
}

/**
 * Sync memory files
 */
export async function memorySync() {
    try {
        execSync(
            'node vector-memory/vector_memory_local.js --sync',
            { 
                cwd: WORKSPACE, 
                stdio: 'inherit'
            }
        );
        return true;
    } catch (error) {
        console.error(`Memory sync error: ${error.message}`);
        return false;
    }
}

/**
 * Check memory system status
 */
export function memoryStatus() {
    const vectorReady = isVectorMemoryReady();
    const vectorDbPath = path.join(WORKSPACE, 'vector-memory', 'vectors_local.json');
    let chunks = 0;
    let lastSync = null;
    
    if (vectorReady) {
        try {
            const db = JSON.parse(fs.readFileSync(vectorDbPath, 'utf-8'));
            chunks = db.chunks?.length || 0;
            lastSync = db.lastSync;
        } catch {}
    }
    
    return {
        vectorReady,
        chunks,
        lastSync,
        workspace: WORKSPACE
    };
}

// CLI interface
if (process.argv[1] === fileURLToPath(import.meta.url)) {
    const args = process.argv.slice(2);
    const command = args[0];
    
    if (command === '--search') {
        const query = args[1];
        const maxResults = parseInt(args.find((a, i) => args[i-1] === '--max-results') || '5');
        
        if (!query) {
            console.error('Usage: --search "query" [--max-results N]');
            process.exit(1);
        }
        
        const results = await memorySearch(query, maxResults);
        console.log(JSON.stringify(results, null, 2));
        
    } else if (command === '--get') {
        const filePath = args[1];
        const from = parseInt(args[2]);
        const lines = parseInt(args[3]);
        const result = memoryGet(filePath, from, lines);
        console.log(JSON.stringify(result, null, 2));
        
    } else if (command === '--sync') {
        await memorySync();
        
    } else if (command === '--status') {
        const status = memoryStatus();
        console.log(JSON.stringify(status, null, 2));
        
    } else if (command === '--test') {
        // Quick test
        console.log('Testing smart memory search...\n');
        
        const status = memoryStatus();
        console.log(`Vector ready: ${status.vectorReady}`);
        console.log(`Chunks indexed: ${status.chunks}`);
        console.log(`Last sync: ${status.lastSync || 'never'}`);
        console.log('');
        
        if (status.vectorReady) {
            console.log('Running vector search test...');
            const results = await memorySearch("James values", 2);
            console.log(`Method used: ${results._method}`);
            console.log(`Results: ${results.length}`);
            if (results.length > 0) {
                console.log(`Top match: ${results[0].path} (score: ${results[0].score})`);
            }
        } else {
            console.log('Vector not ready, testing built-in fallback...');
            const results = await memorySearch("James", 2);
            console.log(`Method used: ${results._method}`);
            console.log(`Results: ${results.length}`);
        }
        
    } else {
        console.log(`
Smart Memory Search (Vector + Fallback)

Usage:
  --search "query" [--max-results 5]    Search memory (auto-selects best method)
  --get <path> <from> <lines>           Get full content from file
  --sync                                Sync memory files to vector index
  --status                              Check memory system status
  --test                                Run quick test

Behavior:
  1. If vector index exists → use semantic search (best quality)
  2. If vector not ready → use built-in keyword search (fallback)
  3. If vector fails → automatically fall back to built-in

Zero configuration required. Install skill and it just works.
`);
    }
}
```

### vector-memory/vector_memory_local.js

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
function getFullContent(filePath, startLine, endLine) {
    const fullPath = path.join('/config/.openclaw/workspace', filePath);
    if (!fs.existsSync(fullPath)) return null;
    
    const content = fs.readFileSync(fullPath, 'utf-8');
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

