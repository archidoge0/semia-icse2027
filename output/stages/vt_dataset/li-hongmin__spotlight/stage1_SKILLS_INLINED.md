---
name: spotlight
description: Search files and content using macOS Spotlight indexing (mdfind). Use when the user asks to search local files, documents, or directories on macOS. Supports text content search inside PDFs, Word documents, text files, and more. Much faster than grep for large document collections. Only works on macOS systems with Spotlight enabled.
---

# Spotlight Search

Search local files using macOS Spotlight indexing system.

## When to Use

Use this skill when:
- User asks to search files or directories on macOS
- Need to find documents containing specific text
- Searching large document collections (faster than grep)
- Need to search inside PDFs, Word docs, or other indexed formats

## Quick Start

```bash
scripts/spotlight-search.sh <directory> <query> [--limit N]
```

**Examples:**

```bash
scripts/spotlight-search.sh ~/Documents "machine learning"
scripts/spotlight-search.sh ~/research "neural networks" --limit 10
scripts/spotlight-search.sh ~/Downloads "meeting notes" --limit 5
```

## Search Features

- **Fast**: Uses system-level Spotlight index (no file scanning)
- **Content-aware**: Searches inside PDF, docx, txt, md, etc.
- **Multilingual**: Supports Chinese, Japanese, and all languages
- **Metadata**: Returns file path, type, and size

## Output Format

```
🔍 Searching in /path/to/directory for: query

✅ Found N results (showing up to M):

📄 /full/path/to/file.pdf [pdf, 2.3M]
📄 /full/path/to/document.txt [txt, 45K]
📁 /full/path/to/folder/
```

## Supported File Types

Spotlight automatically indexes:
- Text files (txt, md, csv, json, xml, etc.)
- Documents (pdf, docx, pages, rtf, etc.)
- Code files (py, js, java, c, etc.)
- Emails and contacts
- Images (with embedded metadata/OCR)

## Limitations

- **macOS only**: Requires Spotlight indexing
- **Indexed directories only**: External drives may not be indexed
- **Keyword search**: Not semantic (use embedding-based search for semantic queries)
- **Privacy**: Respects Spotlight privacy settings (excluded directories won't appear)

## Check Indexing Status

```bash
# Check if a volume is indexed
mdutil -s /path/to/volume

# Enable indexing (requires admin)
sudo mdutil -i on /path/to/volume
```

## Integration with LLM Workflows

**Pattern: Search + Extract + Summarize**

1. Use `spotlight-search.sh` to find relevant files
2. Use `read` tool to extract content from top results
3. Summarize or answer user's question based on extracted content

**Example workflow:**

```
User: "Find all documents about machine learning in my research folder"

1. Run: spotlight-search.sh ~/research "machine learning" --limit 10
2. Read top 3-5 results with read tool
3. Summarize findings for user
```

## Advanced Query Syntax

Spotlight supports advanced query operators:

```bash
# Exact phrase
spotlight-search.sh ~/Documents "\"machine learning\""

# AND operator
spotlight-search.sh ~/Documents "neural AND networks"

# OR operator
spotlight-search.sh ~/Documents "AI OR artificial intelligence"

# Metadata queries
spotlight-search.sh ~/Documents "kMDItemContentType == 'com.adobe.pdf'"
```

## Troubleshooting

**No results found:**
- Check if directory is indexed: `mdutil -s /path`
- Wait for indexing to complete (new files may take minutes)
- Verify Spotlight is enabled in System Preferences

**Incorrect results:**
- Spotlight uses fuzzy matching and synonyms
- Use exact phrase search: `"exact phrase"`
- Check privacy settings (some folders may be excluded)

## Performance

- **Instant**: Pre-indexed, no file scanning needed
- **Scales well**: Handles millions of files
- **Low CPU**: No processing overhead (vs grep/ripgrep)

**Comparison:**

| Tool | Speed | Content Search | Multilingual |
|------|-------|----------------|--------------|
| Spotlight | ⚡ Instant | ✅ Yes | ✅ Yes |
| grep/ripgrep | 🐢 Slow | ✅ Yes | ✅ Yes |
| find | ⚡ Fast | ❌ No | N/A |

## Platform Notes

- **macOS only**: This skill requires macOS Spotlight
- **Linux alternative**: Use `grep -r` or `ripgrep`
- **Windows alternative**: Use Windows Search or Everything search

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "li-hongmin",
  "slug": "spotlight",
  "displayName": "Spotlight",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1771877703907,
    "commit": "https://github.com/openclaw/skills/commit/4b282ec047c4a42d4e6637266120b509bf25f2c4"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771876962789,
      "commit": "https://github.com/openclaw/skills/commit/270ca4ffbf8d36a87eab17523fe74524e168625c"
    }
  ]
}
```

### scripts/spotlight-search.sh

```shell
#!/bin/bash
# spotlight-search.sh - 使用 macOS Spotlight 搜索文件
# 用法: spotlight-search.sh <directory> <query> [--limit N]

set -euo pipefail

# 忽略 SIGPIPE (当 head 提前退出时)
trap '' PIPE

show_usage() {
    cat << EOF
Usage: spotlight-search.sh <directory> <query> [--limit N]

Arguments:
  <directory>  Directory path to search
  <query>      Search query
  --limit N    Maximum number of results (default: 20)

Examples:
  spotlight-search.sh ~/Documents "project plan"
  spotlight-search.sh ~/research "machine learning" --limit 10
EOF
}

# 参数解析
if [ $# -lt 2 ]; then
    show_usage
    exit 1
fi

DIRECTORY="$1"
QUERY="$2"
LIMIT=20

# 检查可选参数
shift 2
while [ $# -gt 0 ]; do
    case "$1" in
        --limit)
            LIMIT="$2"
            shift 2
            ;;
        *)
            echo "Unknown argument: $1" >&2
            show_usage
            exit 1
            ;;
    esac
done

# Check if directory exists
if [ ! -d "$DIRECTORY" ]; then
    echo "Error: Directory not found: $DIRECTORY" >&2
    exit 1
fi

# Expand path (handle ~ etc)
DIRECTORY=$(cd "$DIRECTORY" && pwd)

# Search using mdfind
# -onlyin: limit search scope
# 2>/dev/null: ignore error messages
echo "🔍 Searching in $DIRECTORY for: $QUERY"
echo ""

results=$(mdfind -onlyin "$DIRECTORY" "$QUERY" 2>/dev/null | head -n "$LIMIT")

if [ -z "$results" ]; then
    echo "❌ No results found"
    exit 0
fi

# Count results
count=$(echo "$results" | wc -l | tr -d ' ')
echo "✅ Found $count results (showing up to $LIMIT):"
echo ""

# Output results
echo "$results" | while IFS= read -r file; do
    # 获取文件类型
    ext="${file##*.}"
    
    # 获取文件大小
    if [ -f "$file" ]; then
        size=$(ls -lh "$file" | awk '{print $5}')
        echo "📄 $file [$ext, $size]"
    elif [ -d "$file" ]; then
        echo "📁 $file/"
    else
        echo "❓ $file"
    fi
done

exit 0
```

