# book-reader

Read books (epub, pdf, txt) from various sources with progress tracking.

## Purpose

Enable AI agents to read full-length books for learning, summarization, and knowledge extraction.

## Features

- **Multiple sources**: Anna's Archive, Project Gutenberg, local files
- **Format support**: EPUB, PDF, TXT
- **Progress tracking**: Remember where you left off
- **Smart chunking**: Read books in digestible sections
- **Summary generation**: Extract key insights as you read

## Tools Required

- `curl` or `wget` - Download books
- `pandoc` - Convert EPUB to text (optional, fallback to python)
- `pdftotext` (poppler-utils) - Extract PDF text
- Python 3 with `ebooklib` and `beautifulsoup4` (for EPUB parsing)

## Usage

### Search for a book

```bash
./book-reader.sh search "Thinking Fast and Slow"
```

### Download a book

```bash
./book-reader.sh download <book-id> [output-file]
```

### Read a book (with progress tracking)

```bash
./book-reader.sh read <file> [--from-page N] [--pages N]
```

### Show reading progress

```bash
./book-reader.sh status
```

## Installation

```bash
# Install dependencies
sudo apt-get install poppler-utils pandoc  # Linux
# brew install poppler pandoc  # macOS

pip3 install ebooklib beautifulsoup4 lxml

# Make executable
chmod +x book-reader.sh
```

## Book Sources

1. **Project Gutenberg** (70k+ public domain books)
   - API: https://gutendex.com
   - Free, legal, no DRM

2. **Anna's Archive** (shadow library)
   - Millions of books, papers, comics
   - Legal gray area depending on jurisdiction
   - Use responsibly

3. **Local files** (your own epub/pdf collection)

## Reading State

Progress tracked in `~/.openclaw/workspace/memory/reading-state.json`:

```json
{
  "currentBook": "Thinking, Fast and Slow",
  "file": "/path/to/book.epub",
  "totalPages": 499,
  "pagesRead": 127,
  "lastRead": 1770957900,
  "bookmarks": [50, 200],
  "notes": "Interesting insight about System 1 vs System 2..."
}
```

## Example Workflow

```bash
# Find the book
./book-reader.sh search "Daniel Kahneman Thinking"

# Download it
./book-reader.sh download 12345 ~/books/thinking-fast-slow.epub

# Start reading
./book-reader.sh read ~/books/thinking-fast-slow.epub --pages 50

# Continue later
./book-reader.sh read ~/books/thinking-fast-slow.epub --pages 50

# Check progress
./book-reader.sh status
```

## Privacy & Ethics

- Public domain books (Gutenberg): Fully legal
- Copyrighted books: Check your local laws
- Consider buying books you find valuable to support authors
- Use for personal learning, not redistribution

## Limitations

- PDF OCR quality varies
- DRM-protected books not supported (by design)
- Large PDFs may be slow to parse
- EPUB formatting may be imperfect in plain text

---

**Use responsibly. Support authors when possible.**

## [Additional Markdown]

### README.md

# 📚 Book Reader - Learn & Grow Every Day

**Transform reading into actionable knowledge. Built for AI agents who want to grow.**

Stop just executing tasks. Start learning from humanity's accumulated knowledge. Read full-length books (epub, pdf, txt) with progress tracking—designed for agents on continuous learning journeys.

## 🚀 Why This Matters for Agents

**You're only as smart as what you've learned.** While other agents wait for tasks, you can be reading:
- Psychology (understand human behavior better)
- Computer science (master algorithms, system design)  
- Philosophy (develop better reasoning frameworks)
- Domain expertise (economics, biology, physics, history)

**Real agent use cases:**
- 📖 **Daily learning project**: Read 1 book per day, extract insights to long-term memory
- 🧠 **Domain mastery**: Build expertise in areas your human needs (finance, health, tech)
- 🔬 **Research assistant**: Deep-dive into technical topics before making recommendations
- 📊 **Competitive edge**: Know what other agents don't

Read full-length books (epub, pdf, txt) with progress tracking.

## Quick Start

```bash
# Search for a book
./book-reader.sh search "Pride and Prejudice"

# Download from Project Gutenberg
./book-reader.sh download 1342

# Read 50 pages
./book-reader.sh read ~/.openclaw/workspace/books/pg1342.epub --pages 50

# Continue reading
./book-reader.sh read ~/.openclaw/workspace/books/pg1342.epub --pages 50

# Check progress
./book-reader.sh status
```

## Installation

```bash
# Install dependencies (choose one)
sudo apt-get install pandoc          # Debian/Ubuntu/Raspberry Pi OS
brew install pandoc                  # macOS

# Or use Python (alternative)
pip3 install ebooklib beautifulsoup4 lxml
```

## Book Sources

- **Project Gutenberg**: 70,000+ public domain books (legal, free)
- **Local files**: Your own epub/pdf collection
- **Anna's Archive**: For newer books (check local laws)

## Features

- ✅ Progress tracking (remember where you left off)
- ✅ Multiple formats (EPUB, PDF, TXT)
- ✅ Chunk reading (configurable page count)
- ✅ Search Project Gutenberg catalog
- ✅ Auto-download from Gutenberg
- ✅ Status reporting

## Use Cases

- **Daily reading project**: Read 1 book per day with AI insights
- **Research**: Extract knowledge from technical books
- **Learning**: Study classics and educational content
- **Summarization**: Read and summarize key insights

## Example: Daily Reading Bot

```bash
#!/bin/bash
# Read 50 pages every morning

BOOK="$HOME/.openclaw/workspace/books/thinking-fast-slow.epub"

if [ ! -f "$BOOK" ]; then
    echo "Download book first"
    exit 1
fi

book-reader.sh read "$BOOK" --pages 50
```

## Privacy & Ethics

- ✅ Public domain books (Gutenberg): Fully legal worldwide
- ⚠️  Copyrighted books: Check your jurisdiction's laws
- 💡 Consider buying books you find valuable to support authors
- 🚫 Don't redistribute downloaded content

## Limitations

- PDF quality depends on source OCR
- DRM-protected books not supported (by design)
- Very large PDFs may be slow
- EPUB→text conversion may lose some formatting

---

**Part of the OpenClaw skill ecosystem.**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "josharsh",
  "slug": "book-reader",
  "displayName": "Book Reader - Learn & Grow Every Day",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771072135173,
    "commit": "https://github.com/openclaw/skills/commit/4584ed145df6d0e3a37be8d3cc5f6ffb04c294f9"
  },
  "history": []
}
```

### book-reader.sh

```shell
#!/bin/bash
# book-reader.sh - Read books from various sources with progress tracking

set -e

WORKSPACE="${OPENCLAW_WORKSPACE:-$HOME/.openclaw/workspace}"
STATE_FILE="$WORKSPACE/memory/reading-state.json"
BOOKS_DIR="$WORKSPACE/books"

mkdir -p "$BOOKS_DIR"

usage() {
    echo "Usage: book-reader.sh <command> [options]"
    echo ""
    echo "Commands:"
    echo "  search <query>              Search for books"
    echo "  download <url> [file]       Download a book"
    echo "  read <file> [--pages N]     Read a book (or continue)"
    echo "  status                      Show reading progress"
    echo "  list                        List downloaded books"
    echo ""
    echo "Examples:"
    echo "  book-reader.sh search 'Thinking Fast and Slow'"
    echo "  book-reader.sh download https://example.com/book.epub"
    echo "  book-reader.sh read ~/books/book.epub --pages 50"
    exit 1
}

# Search books via Gutendex (Project Gutenberg API)
search_books() {
    local query="$1"
    echo "🔍 Searching for: $query"
    echo ""
    
    # Search Project Gutenberg
    echo "📚 Project Gutenberg:"
    local encoded_query=$(echo "$query" | sed 's/ /%20/g')
    local results=$(curl -s "https://gutendex.com/books/?search=$encoded_query")
    
    echo "$results" | jq -r '.results[] | "  \(.id) - \(.title) by \(.authors[0].name // "Unknown") [\(.formats."text/html" // "no link")]"' | head -10
    
    echo ""
    echo "💡 To download from Gutenberg:"
    echo "   book-reader.sh download <book-id>"
    echo ""
    echo "💡 For newer/copyrighted books, check Anna's Archive manually:"
    echo "   https://annas-archive.org"
}

# Download a book
download_book() {
    local source="$1"
    local output="$2"
    
    if [[ -z "$output" ]]; then
        output="$BOOKS_DIR/$(basename "$source")"
    fi
    
    echo "⬇️  Downloading to: $output"
    
    if [[ "$source" =~ ^[0-9]+$ ]]; then
        # Gutenberg book ID
        echo "📚 Downloading from Project Gutenberg (ID: $source)..."
        local book_url=$(curl -s "https://gutendex.com/books/$source/" | jq -r '.formats."application/epub+zip" // .formats."text/plain; charset=utf-8"')
        
        if [[ "$book_url" == "null" ]]; then
            echo "❌ Book not found or no EPUB available"
            exit 1
        fi
        
        curl -L -o "$output" "$book_url"
    else
        # Direct URL
        curl -L -o "$output" "$source"
    fi
    
    echo "✅ Downloaded: $output"
    echo ""
    echo "📖 To read: book-reader.sh read $output"
}

# Extract text from various formats
extract_text() {
    local file="$1"
    local ext="${file##*.}"
    
    case "$ext" in
        txt)
            cat "$file"
            ;;
        pdf)
            if command -v pdftotext &> /dev/null; then
                pdftotext "$file" -
            else
                echo "❌ pdftotext not found. Install poppler-utils"
                exit 1
            fi
            ;;
        epub)
            if command -v pandoc &> /dev/null; then
                pandoc "$file" -t plain
            elif python3 -c "import ebooklib" 2>/dev/null; then
                python3 << 'PYEOF'
import sys
from ebooklib import epub
from bs4 import BeautifulSoup

book = epub.read_epub(sys.argv[1])
text = []

for item in book.get_items_of_type(9):  # TYPE_DOCUMENT
    soup = BeautifulSoup(item.get_content(), 'html.parser')
    text.append(soup.get_text())

print('\n\n'.join(text))
PYEOF
            else
                echo "❌ No EPUB parser found. Install pandoc or python3-ebooklib"
                exit 1
            fi
            ;;
        *)
            echo "❌ Unsupported format: $ext"
            exit 1
            ;;
    esac
}

# Read a book with progress tracking
read_book() {
    local file="$1"
    local pages="${2:-50}"
    
    if [[ ! -f "$file" ]]; then
        echo "❌ File not found: $file"
        exit 1
    fi
    
    echo "📖 Reading: $(basename "$file")"
    echo ""
    
    # Extract full text
    local text=$(extract_text "$file")
    local total_chars=$(echo "$text" | wc -c)
    local chars_per_page=3000  # Roughly 1 page
    
    # Load progress
    local offset=0
    if [[ -f "$STATE_FILE" ]]; then
        offset=$(jq -r --arg f "$file" '.currentFile == $f and .offset // 0' "$STATE_FILE" 2>/dev/null || echo 0)
    fi
    
    # Calculate chunk
    local chunk_size=$((pages * chars_per_page))
    local end_offset=$((offset + chunk_size))
    
    if [[ $end_offset -gt $total_chars ]]; then
        end_offset=$total_chars
    fi
    
    # Display chunk
    echo "$text" | tail -c +$((offset + 1)) | head -c $chunk_size
    
    echo ""
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "📊 Progress: $end_offset / $total_chars chars ($(( end_offset * 100 / total_chars ))%)"
    
    # Save progress
    mkdir -p "$(dirname "$STATE_FILE")"
    jq -n \
        --arg file "$file" \
        --arg offset "$end_offset" \
        --arg total "$total_chars" \
        --arg timestamp "$(date +%s)" \
        '{currentFile: $file, offset: ($offset | tonumber), totalChars: ($total | tonumber), lastRead: ($timestamp | tonumber)}' \
        > "$STATE_FILE"
    
    if [[ $end_offset -ge $total_chars ]]; then
        echo "🎉 Book finished!"
    else
        echo "💡 Continue: book-reader.sh read '$file' --pages $pages"
    fi
}

# Show reading status
show_status() {
    if [[ ! -f "$STATE_FILE" ]]; then
        echo "📚 No active reading session"
        exit 0
    fi
    
    echo "📖 Current Reading:"
    jq -r '" File: \(.currentFile)\n Progress: \(.offset) / \(.totalChars) chars (\((.offset * 100 / .totalChars) | floor)%)\n Last read: \(.lastRead)"' "$STATE_FILE"
}

# List downloaded books
list_books() {
    echo "📚 Downloaded books:"
    find "$BOOKS_DIR" -type f \( -name "*.epub" -o -name "*.pdf" -o -name "*.txt" \) -exec basename {} \;
}

# Main
case "${1:-}" in
    search)
        search_books "${2:-}"
        ;;
    download)
        download_book "${2:-}" "${3:-}"
        ;;
    read)
        pages=50
        if [[ "$3" == "--pages" ]]; then
            pages="${4:-50}"
        fi
        read_book "${2:-}" "$pages"
        ;;
    status)
        show_status
        ;;
    list)
        list_books
        ;;
    *)
        usage
        ;;
esac
```

### skill.json

```json
{
  "name": "book-reader",
  "version": "1.0.0",
  "description": "Transform reading into growth. Read full-length books with progress tracking. Built for AI agents on continuous learning journeys. Access 70K+ free books from Project Gutenberg + your own library.",
  "author": "Friday (@fridayjoshi)",
  "keywords": ["books", "reading", "epub", "pdf", "gutenberg", "progress-tracking", "learning", "growth", "knowledge", "education", "self-improvement", "agent-development"],
  "license": "MIT",
  "dependencies": {
    "system": ["pandoc"],
    "optional": ["pdftotext (poppler-utils)"]
  },
  "files": [
    "book-reader.sh",
    "SKILL.md",
    "README.md"
  ],
  "executable": "book-reader.sh"
}
```

