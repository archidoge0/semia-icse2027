---
name: gdocs-markdown
description: Create Google Docs from Markdown files. Use when the user wants to create a Google Doc from Markdown content, or when working with gog CLI and need to populate Google Docs with content. This skill handles the conversion Markdown → DOCX → Google Docs via Drive upload, since gog docs CLI only supports create/export/cat/copy but NOT write/update content.
---

# Google Docs from Markdown

Create Google Docs from Markdown files using the workflow: Markdown → DOCX → Drive Upload → Google Docs.

## Why This Skill Exists

`gog docs` CLI does NOT support writing/updating content to Google Docs. It only supports:
- `create` - Create empty doc
- `export` - Export to file
- `cat` - Read content
- `copy` - Copy existing doc

This skill provides the missing workflow to create Google Docs WITH content from Markdown.

## Author

Created by **techla**

## Prerequisites

- `gog` CLI authenticated with Google account
- `pandoc` binary (auto-downloaded on first use if not available)

## Installation Note

After installing from ClawHub, fix the script permissions:
```bash
chmod +x ~/.openclaw/workspace/skills/gdocs-markdown/scripts/gdocs-create.sh
```

## Usage

### Quick Create

```bash
# Create Google Doc from markdown file
gdocs-create.sh /path/to/file.md "Tiêu đề Document"
```

### Manual Workflow

If you need more control, follow these steps:

1. **Ensure pandoc is available:**
   ```bash
   # Auto-downloaded to /tmp/pandoc-3.1.11/bin/pandoc on first use
   # Or use system pandoc if available
   ```

2. **Convert Markdown to DOCX:**
   ```bash
   /tmp/pandoc-3.1.11/bin/pandoc input.md -o output.docx
   ```

3. **Upload to Drive (auto-converts to Google Docs):**
   ```bash
   gog drive upload output.docx
   ```

4. **Result:** Google Drive returns a link to the converted Google Doc

## Script Reference

See `scripts/gdocs-create.sh` for the helper script that automates this workflow.

## Example

```bash
# Create a report from markdown
echo "# Báo Cáo\n\nNội dung..." > /tmp/report.md
gdocs-create.sh /tmp/report.md "Báo Cáo Tháng 2"

# Output: https://docs.google.com/document/d/xxxxx/edit
```

## Notes

- Google Drive automatically converts DOCX to Google Docs format on upload
- The resulting document is fully editable in Google Docs
- Original DOCX file remains in Drive but can be deleted if only Google Docs version is needed

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "techlaai",
  "slug": "gdocs-markdown",
  "displayName": "Google Docs from Markdown",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770193622392,
    "commit": "https://github.com/clawdbot/skills/commit/e09501c4bb4d1b5d6997d3edaf0d163f8f74b753"
  },
  "history": []
}
```

### scripts/gdocs-create.sh

```shell
#!/bin/bash
# gdocs-create: Create Google Doc from Markdown file
# Author: techla
# Usage: gdocs-create <markdown-file> ["Document Title"]

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check arguments
if [ $# -lt 1 ]; then
    echo -e "${RED}Error: Missing arguments${NC}"
    echo "Usage: gdocs-create <markdown-file> [\"Document Title\"]"
    echo "Example: gdocs-create report.md \"My Report\""
    exit 1
fi

MD_FILE="$1"
DOC_TITLE="${2:-$(basename "$MD_FILE" .md)}"

# Check if markdown file exists
if [ ! -f "$MD_FILE" ]; then
    echo -e "${RED}Error: File not found: $MD_FILE${NC}"
    exit 1
fi

# Check for gog CLI
if ! command -v gog &> /dev/null; then
    echo -e "${RED}Error: gog CLI not found. Please install gog first.${NC}"
    exit 1
fi

# Setup pandoc
PANDOC_BIN="/tmp/pandoc-3.1.11/bin/pandoc"

if [ ! -f "$PANDOC_BIN" ]; then
    echo -e "${YELLOW}Downloading pandoc...${NC}"
    cd /tmp
    wget -q https://github.com/jgm/pandoc/releases/download/3.1.11/pandoc-3.1.11-linux-amd64.tar.gz
    tar xzf pandoc-3.1.11-linux-amd64.tar.gz
    rm pandoc-3.1.11-linux-amd64.tar.gz
    echo -e "${GREEN}Pandoc installed to $PANDOC_BIN${NC}"
fi

# Create temp docx file
TMP_DIR=$(mktemp -d)
DOCX_FILE="$TMP_DIR/${DOC_TITLE// /_}.docx"

echo -e "${YELLOW}Converting Markdown to DOCX...${NC}"
"$PANDOC_BIN" "$MD_FILE" -o "$DOCX_FILE"

if [ ! -f "$DOCX_FILE" ]; then
    echo -e "${RED}Error: Failed to convert to DOCX${NC}"
    rm -rf "$TMP_DIR"
    exit 1
fi

echo -e "${GREEN}✓ Converted to DOCX${NC}"

# Upload to Drive
echo -e "${YELLOW}Uploading to Google Drive...${NC}"
UPLOAD_OUTPUT=$(gog drive upload "$DOCX_FILE" 2>&1)

# Extract the link from output
DOC_LINK=$(echo "$UPLOAD_OUTPUT" | grep "^link" | awk '{print $2}')
DOC_ID=$(echo "$UPLOAD_OUTPUT" | grep "^id" | awk '{print $2}')

if [ -z "$DOC_LINK" ]; then
    echo -e "${RED}Error: Failed to upload to Drive${NC}"
    echo "$UPLOAD_OUTPUT"
    rm -rf "$TMP_DIR"
    exit 1
fi

# Cleanup
rm -rf "$TMP_DIR"

echo ""
echo -e "${GREEN}✓ Google Doc created successfully!${NC}"
echo ""
echo "📄 Title: $DOC_TITLE"
echo "🔗 Link: $DOC_LINK"
echo ""
echo -e "${YELLOW}Note:${NC} The document has been converted to Google Docs format and is ready to edit."

# Output just the link for easy copying
exit 0
```

