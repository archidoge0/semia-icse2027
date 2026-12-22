---
name: openviking
description: RAG and semantic search via OpenViking Context Database MCP server. Query documents, search knowledge base, add files/URLs to vector memory. Use for document Q&A, knowledge management, AI agent memory, file search, semantic retrieval. Triggers on "openviking", "search documents", "semantic search", "knowledge base", "vector database", "RAG", "query pdf", "document query", "add resource".
---

# OpenViking - Context Database for AI Agents

OpenViking is ByteDance's open-source **Context Database** designed for AI Agents — a next-generation RAG system that replaces flat vector storage with a filesystem paradigm for managing memories, resources, and skills.

**Key Features:**
- **Filesystem paradigm**: Organize context like files with URIs (`viking://resources/...`)
- **Tiered context (L0/L1/L2)**: Abstract → Overview → Full content, loaded on demand
- **Directory recursive retrieval**: Better accuracy than flat vector search
- **MCP server included**: Full RAG pipeline via Model Context Protocol

---

## Quick Check: Is It Set Up?

```bash
test -f ~/code/openviking/examples/mcp-query/ov.conf && echo "Ready" || echo "Needs setup"
curl -s http://localhost:2033/mcp && echo "Running" || echo "Not running"
```

## If Not Set Up → Initialize

Run the init script (one-time):

```bash
bash ~/.openclaw/skills/openviking-mcp/scripts/init.sh
```

This will:
1. Clone OpenViking from `https://github.com/volcengine/OpenViking`
2. Install dependencies with `uv sync`
3. Create `ov.conf` template
4. **Pause for you to add API keys** (embedding.dense.api_key, vlm.api_key)

**Required: Volcengine/Ark API Keys**

| Config Key | Purpose |
|------------|---------|
| `embedding.dense.api_key` | Semantic search embeddings |
| `vlm.api_key` | LLM for answer generation |

Get keys from: https://console.volcengine.com/ark

## Start the Server

```bash
cd ~/code/openviking/examples/mcp-query
uv run server.py
```

Options:
- `--port 2033` - Listen port
- `--host 127.0.0.1` - Bind address
- `--data ./data` - Data directory

Server will be at: `http://127.0.0.1:2033/mcp`

## Connect to Claude

```bash
claude mcp add --transport http openviking http://localhost:2033/mcp
```

Or add to `~/.mcp.json`:
```json
{
  "mcpServers": {
    "openviking": {
      "type": "http",
      "url": "http://localhost:2033/mcp"
    }
  }
}
```

## Tools Available

| Tool | Description |
|------|-------------|
| `query` | Full RAG pipeline — search + LLM answer |
| `search` | Semantic search only, returns docs |
| `add_resource` | Add files, directories, or URLs |

## Example Usage

Once connected via MCP:

```
"Query: What is OpenViking?"
"Search: machine learning papers"
"Add https://example.com/article to knowledge base"
"Add ~/documents/report.pdf"
```

## Troubleshooting

| Issue | Fix |
|-------|-----|
| Port in use | `uv run server.py --port 2034` |
| Auth errors | Check API keys in ov.conf |
| Server not found | Ensure it's running: `curl localhost:2033/mcp` |

## Files

- `ov.conf` - Configuration (API keys, models)
- `data/` - Vector database storage
- `server.py` - MCP server implementation

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zaynjarvis",
  "slug": "openviking",
  "displayName": "OpenViking",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1770968371627,
    "commit": "https://github.com/openclaw/skills/commit/85fcec3efa522e3abfee40c68dfeee8802c2a5a7"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1770644632479,
      "commit": "https://github.com/openclaw/skills/commit/c0bd9800eaf6cc6be42cc49ca46e1fb13c2687e2"
    }
  ]
}
```

### scripts/init.sh

```shell
#!/bin/bash
# OpenViking MCP Server Setup - One-time setup

set -e

REPO_URL="${OPENVIKING_REPO:-https://github.com/volcengine/OpenViking.git}"
INSTALL_DIR="${OPENVIKING_DIR:-$HOME/code/openviking}"

echo "=== OpenViking MCP Server Setup ==="

# Check prerequisites
if ! command -v uv &> /dev/null; then
    echo "❌ uv not found. Install with: curl -LsSf https://astral.sh/uv/install.sh | sh"
    exit 1
fi

# Clone if not exists
if [ -d "$INSTALL_DIR" ]; then
    echo "✓ OpenViking already cloned at $INSTALL_DIR"
else
    echo "→ Cloning OpenViking to $INSTALL_DIR..."
    git clone "$REPO_URL" "$INSTALL_DIR"
fi

cd "$INSTALL_DIR/examples/mcp-query"

# Install dependencies
echo "→ Installing dependencies..."
uv sync

# Create config if not exists
if [ -f "ov.conf" ]; then
    echo "✓ Config already exists (ov.conf)"
else
    echo "→ Creating config template..."
    cp ov.conf.example ov.conf
    echo ""
    echo "⚠️  ACTION REQUIRED: Edit ov.conf and add your API keys:"
    echo "   embedding.dense.api_key - Volcengine/Ark API key for embeddings"
    echo "   vlm.api_key             - Volcengine/Ark API key for LLM"
    echo ""
    echo "   File location: $INSTALL_DIR/examples/mcp-query/ov.conf"
    echo ""
    read -p "Press Enter after you've configured ov.conf..."
fi

echo ""
echo "=== Setup Complete ==="
echo "Start server: cd $INSTALL_DIR/examples/mcp-query && uv run server.py"
echo ""
echo "Tools available:"
echo "  - query: Full RAG pipeline (search + LLM answer)"
echo "  - search: Semantic search only"
echo "  - add_resource: Add files/URLs to knowledge base"
echo ""
echo "Connect to Claude:"
echo "  claude mcp add --transport http openviking http://localhost:2033/mcp"
```

### skill.yaml

```yaml
name: openviking
description: RAG and semantic search via OpenViking Context Database MCP server. Query documents, search knowledge base, add files/URLs to vector memory. Use for document Q&A, knowledge management, AI agent memory, file search, semantic retrieval. Triggers on "openviking", "search documents", "semantic search", "knowledge base", "vector database", "RAG", "query pdf", "document query", "add resource".
version: 1.0.3
author: ZaynJarvis
```

