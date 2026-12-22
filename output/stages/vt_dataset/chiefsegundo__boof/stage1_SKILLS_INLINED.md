---
name: boof
description: "Convert PDFs and documents to markdown, index them locally for RAG retrieval, and analyze them token-efficiently. Use when asked to: read/analyze/summarize a PDF, process a document, boof a file, extract information from papers/decks/NOFOs, or when you need to work with large documents without filling the context window. Supports batch processing and cross-document queries."
---

# Boof 🍑

Local-first document processing: PDF → markdown → RAG index → token-efficient analysis.

Documents stay local. Only relevant chunks go to the LLM. Maximum knowledge absorption, minimum token burn.

## Quick Reference

### Convert + index a document
```bash
bash {SKILL_DIR}/scripts/boof.sh /path/to/document.pdf
```

### Convert with custom collection name
```bash
bash {SKILL_DIR}/scripts/boof.sh /path/to/document.pdf --collection my-project
```

### Query indexed content
```bash
qmd query "your question" -c collection-name
```

## Core Workflow

1. **Boof it:** Run `boof.sh` on a PDF. This converts it to markdown via Marker (local ML, no API) and indexes it into QMD for semantic search.

2. **Query it:** Use `qmd query` to retrieve only the relevant chunks. Send those chunks to the LLM — not the entire document.

3. **Analyze it:** The LLM sees focused, relevant excerpts. No wasted tokens, no lost-in-the-middle problems.

## When to Use Each Approach

**"Analyze this specific aspect of the paper"** → Boof + query (cheapest, most focused)

**"Summarize this entire document"** → Boof, then read the markdown section by section. Summarize each section individually, then merge summaries. See [advanced-usage.md](references/advanced-usage.md).

**"Compare findings across multiple papers"** → Boof all papers into one collection, then query across them.

**"Find where the paper discusses X"** → `qmd search "X" -c collection` for exact match, `qmd query "X" -c collection` for semantic match.

## Output Location

Converted markdown files are saved to `knowledge/boofed/` by default (override with `--output-dir`).

## Setup

If `boof.sh` reports missing dependencies, see [setup-guide.md](references/setup-guide.md) for installation instructions (Marker + QMD).

## Environment

- `MARKER_ENV` — Path to marker-pdf Python venv (default: `~/.openclaw/tools/marker-env`)
- `QMD_BIN` — Path to qmd binary (default: `~/.bun/bin/qmd`)
- `BOOF_OUTPUT_DIR` — Default output directory (default: `~/.openclaw/workspace/knowledge/boofed`)

## [Additional Markdown]

### references/advanced-usage.md

# Boof — Advanced Usage

## Section-by-Section Summarization

For full-document summaries that don't miss content, use chunk-then-merge:

1. Boof the document (converts + indexes)
2. Read the markdown and identify section headers
3. Summarize each section individually (small context, focused attention)
4. Merge section summaries into a cohesive overview

This avoids the "lost in the middle" problem where LLMs skip content in the middle of long documents.

## Batch Processing

Boof multiple documents into the same collection:

```bash
# Process all PDFs in a folder
for pdf in /path/to/papers/*.pdf; do
  ./scripts/boof.sh "$pdf" --collection "research-papers" --output-dir ./boofed
done

# Now query across all papers at once
qmd query "lithium extraction methods" -c research-papers
```

## Custom Collections

Organize documents by project:

```bash
# Battery VIP conference materials
boof.sh deck.pdf --collection battery-vip
boof.sh speaker-bios.pdf --collection battery-vip

# DOE grant materials
boof.sh nofo-2026.pdf --collection doe-grants
boof.sh technical-volume.pdf --collection doe-grants

# Query within a specific project
qmd query "eligibility requirements" -c doe-grants
```

## Query Patterns for Agents

When an agent needs to analyze a boofed document:

```bash
# Targeted retrieval (5 most relevant chunks)
qmd query "what are the key findings about membrane durability" -c paper-name -n 5

# Full-text search (exact matches)
qmd search "LiFePO4" -c paper-name

# Get more results for comprehensive analysis
qmd query "experimental results" -c paper-name -n 15

# Output as JSON (for programmatic use)
qmd query "cost analysis" -c paper-name --json
```

## Token Efficiency Comparison

| Approach | Tokens per query | Full doc coverage |
|----------|-----------------|-------------------|
| Full PDF in context | 50,000-150,000 | ⚠️ Lost in middle |
| RAG (top 5 chunks) | 2,000-5,000 | ✅ Targeted |
| RAG (top 15 chunks) | 6,000-15,000 | ✅ Broader |
| Section summaries | 15,000-25,000 | ✅ Complete |

## Re-indexing

After updating or adding documents:

```bash
# Re-index all collections
qmd update

# Rebuild embeddings
qmd embed -f
```

### references/setup-guide.md

# Boof — Setup Guide

## Prerequisites

- **macOS** with Apple Silicon (M1/M2/M3/M4) or Linux
- **Python 3.11-3.13** (3.14 has compatibility issues with Pillow/PyTorch)
- **bun** (for QMD installation) — install from https://bun.sh

## Step 1: Install Marker (PDF → Markdown converter)

Marker runs locally on your machine using ML models. No API keys needed. First run downloads ~2GB of models.

```bash
# Create isolated Python environment (don't pollute system Python)
python3.13 -m venv ~/.openclaw/tools/marker-env

# Install marker-pdf + missing dependency
~/.openclaw/tools/marker-env/bin/pip install marker-pdf psutil

# Verify installation
~/.openclaw/tools/marker-env/bin/marker_single --help
```

**macOS note:** If Python 3.13 isn't installed: `brew install python@3.13`

**First run:** Marker downloads OCR and layout detection models (~2GB) on first use. This is a one-time cost. Subsequent runs are fast.

### Optional: Create convenience wrapper

```bash
mkdir -p ~/.openclaw/tools/bin
cat > ~/.openclaw/tools/bin/marker << 'EOF'
#!/bin/bash
~/.openclaw/tools/marker-env/bin/marker "$@"
EOF
chmod +x ~/.openclaw/tools/bin/marker
```

## Step 2: Install QMD (Local RAG indexing + retrieval)

QMD (Quick Markdown Database) provides local semantic search over markdown files. It uses local GGUF models — no API keys, no cloud.

```bash
# Install via bun (NOT npm — the npm package is a placeholder)
bun install -g https://github.com/tobi/qmd

# Verify installation
~/.bun/bin/qmd status
```

**First run:** QMD downloads embedding and reranker models (~1-2GB total) on first query. One-time cost.

### Configure QMD for OpenClaw

If using with OpenClaw's memory system, set the QMD path in your config (`~/.openclaw/openclaw.json`):

```json5
{
  memory: {
    backend: "qmd",
    qmd: {
      command: "~/.bun/bin/qmd",  // Full path to qmd binary
      limits: {
        timeoutMs: 30000  // First query needs time for model downloads
      }
    }
  }
}
```

## Step 3: Install the Boof Skill

### For OpenClaw users:

```bash
# Copy the skill to your skills directory
cp -r path/to/boof ~/.openclaw/workspace/skills/boof

# Or install from ClewHub (when published):
# openclaw skills install boof
```

### Standalone usage:

The `boof.sh` script works independently of OpenClaw:

```bash
# Set environment variables (or use defaults)
export MARKER_ENV=~/.openclaw/tools/marker-env
export QMD_BIN=~/.bun/bin/qmd

# Run directly
./scripts/boof.sh /path/to/document.pdf
```

## Verify Everything Works

```bash
# Test with any PDF
./scripts/boof.sh ~/Downloads/some-paper.pdf

# Query the indexed content
~/.bun/bin/qmd query "what is the main finding?" -c some-paper

# You should see relevant snippets from the document
```

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError: psutil` | `~/.openclaw/tools/marker-env/bin/pip install psutil` |
| `Failed to build Pillow` | Use Python 3.13, not 3.14: `brew install python@3.13` |
| `qmd: command not found` | Use full path: `~/.bun/bin/qmd`, or add `~/.bun/bin` to PATH |
| QMD queries timeout | Set `timeoutMs: 30000` — first run downloads models |
| Marker hangs on first run | It's downloading models (~2GB). Wait 2-5 minutes. |
| `npm install -g qmd` installs wrong package | The npm `qmd` package is a placeholder. Must use: `bun install -g https://github.com/tobi/qmd` |

## Hardware Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| RAM | 8GB | 16GB+ |
| Disk | 5GB (models) | 10GB+ |
| CPU | Any (ARM or x86) | Apple Silicon (uses MPS acceleration) |
| GPU | Not required | Apple Silicon GPU accelerates Marker |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chiefsegundo",
  "slug": "boof",
  "displayName": "Boof",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770994819385,
    "commit": "https://github.com/openclaw/skills/commit/2e739dc9e0a3794b8559b15b36b9aea134e7a2e2"
  },
  "history": []
}
```

### scripts/boof.sh

```shell
#!/usr/bin/env bash
# boof.sh — Convert a PDF/document to markdown and index it for RAG retrieval
# Usage: boof.sh <input_file> [--collection <name>] [--output-dir <dir>]
#
# Requirements:
#   - marker-pdf (Python venv at $MARKER_ENV or ~/.openclaw/tools/marker-env)
#   - qmd (installed via: bun install -g https://github.com/tobi/qmd)
#
# What it does:
#   1. Converts PDF → markdown using Marker (local, no API calls)
#   2. Indexes the markdown into QMD for RAG retrieval
#   3. Outputs the path to the converted markdown file

set -euo pipefail

# --- Config ---
MARKER_ENV="${MARKER_ENV:-$HOME/.openclaw/tools/marker-env}"
QMD_BIN="${QMD_BIN:-$(command -v qmd 2>/dev/null || echo "$HOME/.bun/bin/qmd")}"
DEFAULT_OUTPUT_DIR="${BOOF_OUTPUT_DIR:-$HOME/.openclaw/workspace/knowledge/boofed}"

# --- Parse args ---
INPUT_FILE=""
COLLECTION=""
OUTPUT_DIR="$DEFAULT_OUTPUT_DIR"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --collection) COLLECTION="$2"; shift 2 ;;
    --output-dir) OUTPUT_DIR="$2"; shift 2 ;;
    --help|-h)
      echo "Usage: boof.sh <input_file> [--collection <name>] [--output-dir <dir>]"
      echo ""
      echo "Convert a PDF to markdown and index it for RAG retrieval."
      echo ""
      echo "Options:"
      echo "  --collection <name>   QMD collection name (default: derived from filename)"
      echo "  --output-dir <dir>    Output directory (default: $DEFAULT_OUTPUT_DIR)"
      echo ""
      echo "Environment variables:"
      echo "  MARKER_ENV            Path to marker-pdf venv (default: ~/.openclaw/tools/marker-env)"
      echo "  QMD_BIN               Path to qmd binary (default: ~/.bun/bin/qmd)"
      echo "  BOOF_OUTPUT_DIR       Default output directory"
      exit 0
      ;;
    *) INPUT_FILE="$1"; shift ;;
  esac
done

if [[ -z "$INPUT_FILE" ]]; then
  echo "Error: No input file specified." >&2
  echo "Usage: boof.sh <input_file> [--collection <name>] [--output-dir <dir>]" >&2
  exit 1
fi

if [[ ! -f "$INPUT_FILE" ]]; then
  echo "Error: File not found: $INPUT_FILE" >&2
  exit 1
fi

# --- Validate dependencies ---
MARKER_BIN="$MARKER_ENV/bin/marker_single"
if [[ ! -f "$MARKER_BIN" ]]; then
  echo "Error: marker-pdf not found at $MARKER_ENV" >&2
  echo "Install: python3.13 -m venv $MARKER_ENV && $MARKER_ENV/bin/pip install marker-pdf psutil" >&2
  exit 1
fi

if [[ ! -x "$QMD_BIN" ]] && [[ ! -f "$QMD_BIN" ]]; then
  echo "Error: qmd not found at $QMD_BIN" >&2
  echo "Install: bun install -g https://github.com/tobi/qmd" >&2
  exit 1
fi

# --- Derive names ---
BASENAME=$(basename "$INPUT_FILE" | sed 's/\.[^.]*$//')
SAFE_NAME=$(echo "$BASENAME" | tr '[:upper:]' '[:lower:]' | sed 's/[^a-z0-9]/-/g' | sed 's/--*/-/g' | sed 's/^-//;s/-$//')
COLLECTION="${COLLECTION:-$SAFE_NAME}"

# --- Step 1: Convert to markdown ---
echo "🍑 Boofing: $INPUT_FILE"
echo "   → Converting to markdown..."
mkdir -p "$OUTPUT_DIR"

"$MARKER_BIN" "$INPUT_FILE" \
  --output_dir "$OUTPUT_DIR" \
  --output_format markdown \
  --disable_image_extraction \
  2>&1 | grep -v "^$" | sed 's/^/   /'

# Find the output markdown file
MD_FILE=$(find "$OUTPUT_DIR" -name "*.md" -newer "$INPUT_FILE" -o -name "${BASENAME}*.md" 2>/dev/null | head -1)
if [[ -z "$MD_FILE" ]]; then
  # Marker creates a subfolder with the basename
  MD_FILE=$(find "$OUTPUT_DIR/$BASENAME" -name "*.md" 2>/dev/null | head -1)
fi

if [[ -z "$MD_FILE" ]]; then
  echo "Error: Could not find converted markdown file in $OUTPUT_DIR" >&2
  exit 1
fi

echo "   ✅ Markdown: $MD_FILE"

# --- Step 2: Index with QMD ---
echo "   → Indexing for RAG retrieval..."

# Add as a collection if qmd is available
if "$QMD_BIN" collection add "$(dirname "$MD_FILE")" --name "$COLLECTION" --mask "*.md" 2>&1 | sed 's/^/   /'; then
  echo "   → Building embeddings..."
  "$QMD_BIN" embed 2>&1 | tail -3 | sed 's/^/   /'
  echo "   ✅ Indexed as collection: $COLLECTION"
else
  echo "   ⚠️  QMD indexing failed (non-fatal). Markdown file still available." >&2
fi

# --- Done ---
echo ""
echo "🍑 Boofed successfully!"
echo "   Markdown: $MD_FILE"
echo "   Collection: $COLLECTION"
echo ""
echo "Query with:"
echo "   qmd query 'your question here' -c $COLLECTION"
```

