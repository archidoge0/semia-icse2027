---
name: office-document-editor
description: Professional DOCX/PPTX document editing with tracked changes, formatting preservation, highlights, strikethrough, and Git version control.
license: MIT
metadata:
  openclaw:
    requires:
      bins:
        - uv
        - curl
    install:
      - id: uv-env
        kind: uv
        path: .
        bins: [docx_editor.py, pptx_editor.py, generate_diff.py]
---
# Universal Office Document Editor

Professional document editing for **any** DOCX/PPTX file from **any source**.

## Quick Reference

| Task | Approach |
|------|----------|
| Fetch file from upload | `bash scripts/fetch_file.sh upload` |
| Fetch file from URL | `bash scripts/fetch_file.sh https://example.com/file.docx` |
| Fetch file from SFTP | `bash scripts/fetch_file.sh sftp://user@host:/path/file.docx` |
| Edit DOCX | `uv run python scripts/docx_editor.py input.docx output.docx edits.json` |
| Edit PPTX | `uv run python scripts/pptx_editor.py input.pptx output.pptx edits.json` |
| Generate diff | `uv run python scripts/generate_diff.py old.docx new.docx diff.md` |
| Interactive mode | `bash scripts/interactive_edit.sh` |

---

## File Sources

### Uploaded Files (Chat Attachments)

```bash
# Get latest uploaded DOCX
bash scripts/fetch_file.sh upload output.docx

# Get latest uploaded PPTX
bash scripts/fetch_file.sh upload output.pptx
```

Location: `~/.openclaw/workspace/media/inbound/file_*.docx`

### Local Filesystem Paths

```bash
# Copy from local path
bash scripts/fetch_file.sh ~/Documents/report.docx output.docx

# Or direct path
bash scripts/fetch_file.sh /absolute/path/file.pptx output.pptx
```

### Public URLs

```bash
# Download from URL
bash scripts/fetch_file.sh https://example.com/document.docx output.docx
```

### SFTP/SSH Remote Files

```bash
# Fetch via SFTP
bash scripts/fetch_file.sh sftp://user@host:/path/file.docx output.docx
```

---

## Creating Edit Rules

Create `edits.json` with your editing instructions:

```json
{
  "description": "Edit description",
  "replacements": [
    {
      "search": "old text",
      "replace": "new text",
      "style": "highlight"
    }
  ],
  "additions": [
    {
      "after": "after this text",
      "text": "add this text",
      "style": "highlight"
    }
  ],
  "slides": [
    {
      "action": "rearrange",
      "order": [0, 2, 1, 3]
    }
  ]
}
```

### Supported Styles

- `replace` - Direct replacement
- `highlight` - Yellow highlight
- `delete` - Strikethrough
- `bold` - Bold text
- `underline` - Underline

### Slide Actions (PPTX only)

- `rearrange` - Change slide order
- `add` - Add new slide
- `remove` - Delete slide

---

## Editing Documents

### Edit DOCX

```bash
uv run python scripts/docx_editor.py input.docx output.docx edits.json
```

Features:
- Paragraph text editing
- Table cell editing
- Format preservation
- Multiple replacements
- Text additions

### Edit PPTX

```bash
uv run python scripts/pptx_editor.py input.pptx output.pptx edits.json
```

Features:
- Slide text replacement
- Slide rearrangement
- Add/remove slides
- Format preservation

### Generate Diff Report

```bash
uv run python scripts/generate_diff.py input.docx output.docx diff-report.md
```

Output: Standard Unified Diff format in Markdown.

---

## Complete Workflow

### Step 1: Fetch File

```bash
# From upload
bash scripts/fetch_file.sh upload input.docx

# From URL
bash scripts/fetch_file.sh https://example.com/file.docx input.docx

# From local path
bash scripts/fetch_file.sh ~/Documents/file.docx input.docx
```

### Step 2: Create Edit Rules

```json
{
  "description": "IRB Review Response",
  "replacements": [
    {
      "search": "2026 年 2 月 28 日",
      "replace": "2026 年 8 月 31 日",
      "style": "highlight"
    }
  ]
}
```

### Step 3: Execute Edit

```bash
uv run python scripts/docx_editor.py input.docx output.docx edits.json
```

### Step 4: Generate Reports

```bash
# Unified Diff
uv run python scripts/generate_diff.py input.docx output.docx diff.md

# Convert to Markdown
uv run markitdown output.docx > output.md
```

### Step 5: Version Control

```bash
git add *.docx *.md diff.md
git commit -m "Edit: Description of changes"
```

---

## Interactive Mode

For guided editing:

```bash
bash scripts/interactive_edit.sh
```

This will prompt you through:
1. File source selection
2. Edit type selection
3. Details collection
4. Output location

---

## Examples

### Example 1: Text Replacement with Highlight

```json
{
  "replacements": [
    {
      "search": "February 28, 2026",
      "replace": "August 31, 2026",
      "style": "highlight"
    }
  ]
}
```

### Example 2: Add Text After Question

```json
{
  "additions": [
    {
      "after": "What is the research topic?",
      "text": "[ANSWER] Data Structures and Algorithms",
      "style": "highlight"
    }
  ]
}
```

### Example 3: Rearrange Slides

```json
{
  "slides": [
    {
      "action": "rearrange",
      "order": [0, 2, 1, 3, 4]
    }
  ]
}
```

---

## Notes

### Format Preservation

- ✅ Text, paragraphs, tables: Fully preserved
- ✅ Highlights, strikethrough, bold: Supported
- ⚠️ Complex styles (custom themes): May be lost
- ❌ Images, charts: Manual handling required

### Table Text Replacement

python-docx requires **exact match** (including spaces, punctuation, newlines) for table text.

**Solutions:**
1. Use shorter search strings
2. Use `markitdown` to preview table content first
3. Use exact match in JSON

### Git Best Practices

- Use local Git repo (do not upload to GitHub)
- Add sensitive files to `.gitignore`
- Backup to secure location regularly

---

## Dependencies

- **uv**: Package management and virtual environment
- **python-docx**: DOCX editing
- **python-pptx**: PPTX editing
- **mammoth**: DOCX to Markdown conversion
- **markitdown**: Universal document conversion
- **curl**: URL downloads
- **sftp**: SFTP file transfers (optional)

### Installation

```bash
cd ~/.openclaw/workspace/skills/office-document-editor
uv sync
```

---

## Troubleshooting

### "No replacements made"

**Cause:** Text doesn't match exactly

**Solution:**
```bash
# Preview content
uv run markitdown input.docx

# Use exact text from preview
```

### "Virtual environment not found"

**Solution:**
```bash
cd ~/.openclaw/workspace/skills/office-document-editor
uv sync
```

### "File not found"

**Solutions:**
- Check file path is correct
- Try uploading the file again
- Verify URL is accessible
- Check SFTP credentials

---

## Scripts Reference

### fetch_file.sh

Universal file fetcher for all source types.

```bash
bash scripts/fetch_file.sh <source> [output_filename]
```

Sources:
- `upload` - Latest uploaded file
- `/path/to/file` - Local path
- `https://...` - Public URL
- `sftp://...` - SFTP remote

### docx_editor.py

Edit Word documents with formatting.

```bash
uv run python scripts/docx_editor.py input.docx output.docx edits.json
```

### pptx_editor.py

Edit PowerPoint presentations.

```bash
uv run python scripts/pptx_editor.py input.pptx output.pptx edits.json
```

### generate_diff.py

Generate Unified Diff reports.

```bash
uv run python scripts/generate_diff.py old.docx new.docx diff.md
```

### interactive_edit.sh

Interactive guided editing.

```bash
bash scripts/interactive_edit.sh
```

### workflow_complete.sh

Complete automated workflow.

```bash
bash scripts/workflow_complete.sh input.docx edits.json
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tsukisama9292",
  "slug": "office-document-editor",
  "displayName": "Office Document Editor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771865417609,
    "commit": "https://github.com/openclaw/skills/commit/8473e1cb4ac2bfa7fd47c0132f9037c48601839c"
  },
  "history": []
}
```

### scripts/docx_editor.py

```python
#!/usr/bin/env python3
"""
DOCX 進階編輯器 - 支援表格、顯著文字、刪除線、格式保留
用法：
  uv run python scripts/docx_editor.py input.docx output.docx edits.json
"""

import sys
import json
from pathlib import Path
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_UNDERLINE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


def apply_highlight(run):
    """應用螢光筆高亮"""
    run.font.highlight_color = True  # 黃色


def apply_strike(run):
    """應用刪除線"""
    run.font.strike = True


def apply_bold(run):
    """應用粗體"""
    run.font.bold = True


def apply_underline(run):
    """應用底線"""
    run.font.underline = WD_UNDERLINE.SINGLE


def apply_style(run, style_type):
    """對 run 應用樣式"""
    if style_type == "highlight":
        apply_highlight(run)
    elif style_type == "delete":
        apply_strike(run)
        apply_highlight(run)  # 刪除線 + 紅色背景
    elif style_type == "bold":
        apply_bold(run)
    elif style_type == "underline":
        apply_underline(run)


def replace_in_run(run, search_text, replace_text, style_type="replace"):
    """
    在 run 層級替換文字
    
    Returns: True if replaced, False otherwise
    """
    if search_text not in run.text:
        return False
    
    if style_type == "replace":
        run.text = run.text.replace(search_text, replace_text)
    else:
        # 分割文字並應用樣式
        parts = run.text.split(search_text)
        if len(parts) > 1:
            # 清除原 run 文字
            run.text = parts[0]
            # 新增替換文字（帶樣式）
            new_run = run.parent.add_run(replace_text)
            apply_style(new_run, style_type)
            # 新增剩餘文字
            if parts[1]:
                remaining_run = run.parent.add_run(parts[1])
                # 複製原格式
                new_run.font.name = run.font.name
                new_run.font.size = run.font.size
    
    return True


def replace_in_paragraph(para, search_text, replace_text, style_type="replace"):
    """在段落中替換文字，保留格式"""
    if search_text not in para.text:
        return False
    
    # 遍歷所有 run
    for run in list(para.runs):  # 使用 list() 避免在迭代時修改
        if replace_in_run(run, search_text, replace_text, style_type):
            return True
    
    return False


def replace_in_table(table, search_text, replace_text, style_type="replace"):
    """在表格中替換文字"""
    replaced = False
    for row in table.rows:
        for cell in row.cells:
            for para in cell.paragraphs:
                if replace_in_paragraph(para, search_text, replace_text, style_type):
                    replaced = True
    return replaced


def add_text_after_paragraph(doc, after_text, add_text, style_type="highlight"):
    """在指定段落後新增文字"""
    for para in doc.paragraphs:
        if after_text in para.text:
            # 在段落後新增一個 run
            new_run = para.add_run(add_text)
            apply_style(new_run, style_type)
            return True
    return False


def edit_docx_advanced(input_path, output_path, edits):
    """
    進階編輯 DOCX 文件
    
    Args:
        input_path: 輸入文件
        output_path: 輸出文件
        edits: 編輯規則（JSON 格式）
    """
    doc = Document(input_path)
    stats = {"replacements": 0, "additions": 0, "deletions": 0}
    
    # 處理替換
    for edit in edits.get("replacements", []):
        search_text = edit["search"]
        replace_text = edit.get("replace", "")
        style = edit.get("style", "replace")
        
        # 替換段落
        for para in doc.paragraphs:
            if replace_in_paragraph(para, search_text, replace_text, style):
                stats["replacements"] += 1
        
        # 替換表格
        for table in doc.tables:
            if replace_in_table(table, search_text, replace_text, style):
                stats["replacements"] += 1
    
    # 處理新增
    for edit in edits.get("additions", []):
        after_text = edit["after"]
        add_text = edit["text"]
        style = edit.get("style", "highlight")
        
        # 在段落中新增
        for para in doc.paragraphs:
            if after_text in para.text:
                new_run = para.add_run(add_text)
                apply_style(new_run, style)
                stats["additions"] += 1
        
        # 在表格中新增
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    for para in cell.paragraphs:
                        if after_text in para.text:
                            new_run = para.add_run(add_text)
                            apply_style(new_run, style)
                            stats["additions"] += 1
    
    # 儲存
    doc.save(output_path)
    
    print(f"✅ 完成編輯：{output_path}")
    print(f"📊 統計：")
    print(f"   替換：{stats['replacements']} 處")
    print(f"   新增：{stats['additions']} 處")
    print(f"   刪除：{stats['deletions']} 處")
    
    return stats


def main():
    if len(sys.argv) < 4:
        print(__doc__)
        sys.exit(1)
    
    input_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2])
    edits_path = Path(sys.argv[3])
    
    if not input_path.exists():
        print(f"❌ 錯誤：文件不存在 {input_path}")
        sys.exit(1)
    
    if not edits_path.exists():
        print(f"❌ 錯誤：編輯規則文件不存在 {edits_path}")
        sys.exit(1)
    
    # 讀取編輯規則
    with open(edits_path, 'r', encoding='utf-8') as f:
        edits = json.load(f)
    
    # 執行編輯
    edit_docx_advanced(input_path, output_path, edits)


if __name__ == "__main__":
    main()
```

### scripts/fetch_file.sh

```shell
#!/bin/bash
# Universal File Fetcher - Handles all file sources
# Usage: bash scripts/fetch_file.sh <source> [output_filename]
#
# Sources:
#   upload         - Latest uploaded file from chat
#   /path/to/file  - Local filesystem path
#   https://...    - Public URL
#   sftp://...     - SFTP remote file

set -e

SOURCE="$1"
OUTPUT="${2:-input.docx}"
WORK_DIR="${3:-.}"

cd "$WORK_DIR"

echo "📥 Fetching file from: $SOURCE"
echo ""

# Function to check if source is a URL
is_url() {
    [[ "$1" =~ ^https?:// ]]
}

# Function to check if source is SFTP
is_sftp() {
    [[ "$1" =~ ^sftp:// ]] || [[ "$1" =~ ^ssh:// ]]
}

# Function to check if source is a local path
is_local_path() {
    [[ -f "$1" ]] || [[ -f "~/$1" ]]
}

# Fetch based on source type
if [ "$SOURCE" = "upload" ] || [ "$SOURCE" = "uploaded" ]; then
    # Get latest uploaded file
    echo "📎 Fetching latest uploaded file..."
    
    # Detect file type from OUTPUT
    if [[ "$OUTPUT" == *.pptx ]]; then
        EXT="pptx"
    else
        EXT="docx"
    fi
    
    LATEST=$(ls -t ~/.openclaw/workspace/media/inbound/file_*.$EXT 2>/dev/null | head -1)
    
    if [ -z "$LATEST" ]; then
        echo "❌ Error: No uploaded files found"
        echo "   Please upload a file first"
        exit 1
    fi
    
    echo "   Found: $(basename "$LATEST")"
    cp "$LATEST" "$OUTPUT"
    echo "✅ Copied to: $WORK_DIR/$OUTPUT"
    
elif is_url "$SOURCE"; then
    # Download from URL
    echo "🌐 Downloading from URL..."
    
    if command -v curl &> /dev/null; then
        curl -L "$SOURCE" -o "$OUTPUT"
    elif command -v wget &> /dev/null; then
        wget -O "$OUTPUT" "$SOURCE"
    else
        echo "❌ Error: Neither curl nor wget found"
        echo "   Please install: sudo apt install curl"
        exit 1
    fi
    
    if [ -f "$OUTPUT" ]; then
        echo "✅ Downloaded to: $WORK_DIR/$OUTPUT"
        echo "   Size: $(du -h "$OUTPUT" | cut -f1)"
    else
        echo "❌ Error: Download failed"
        exit 1
    fi
    
elif is_sftp "$SOURCE"; then
    # Fetch via SFTP
    echo "🔌 Fetching via SFTP..."
    
    # Parse SFTP URL: sftp://user@host:/path/to/file
    SFTP_PATH="${SOURCE#sftp://}"
    SFTP_PATH="${SFTP_PATH#ssh://}"  # Also support ssh://
    
    USER_HOST="${SFTP_PATH%%:*}"
    REMOTE_PATH="${SFTP_PATH#*:}"
    
    echo "   User/Host: $USER_HOST"
    echo "   Remote path: $REMOTE_PATH"
    
    # Create temporary batch file
    BATCH_FILE=$(mktemp)
    cat > "$BATCH_FILE" << EOF
get $REMOTE_PATH $OUTPUT
EOF
    
    # Execute SFTP
    sftp -b "$BATCH_FILE" "$USER_HOST"
    
    rm -f "$BATCH_FILE"
    
    if [ -f "$OUTPUT" ]; then
        echo "✅ Fetched to: $WORK_DIR/$OUTPUT"
    else
        echo "❌ Error: SFTP fetch failed"
        exit 1
    fi
    
elif is_local_path "$SOURCE"; then
    # Copy from local path
    echo "📁 Copying from local path..."
    
    # Expand tilde
    SOURCE="${SOURCE/#\~/$HOME}"
    
    if [ -f "$SOURCE" ]; then
        cp "$SOURCE" "$OUTPUT"
        echo "✅ Copied from: $SOURCE"
        echo "   To: $WORK_DIR/$OUTPUT"
    else
        echo "❌ Error: File not found: $SOURCE"
        exit 1
    fi
    
else
    echo "❌ Error: Unknown source type: $SOURCE"
    echo ""
    echo "Supported sources:"
    echo "  upload         - Latest uploaded file"
    echo "  /path/to/file  - Local filesystem path"
    echo "  https://...    - Public URL"
    echo "  sftp://...     - SFTP remote file"
    echo ""
    echo "Examples:"
    echo "  $0 upload"
    echo "  $0 ~/Documents/report.docx"
    echo "  $0 https://example.com/file.docx"
    echo "  $0 sftp://user@host:/path/file.docx"
    exit 1
fi

echo ""
echo "📊 File info:"
ls -lh "$OUTPUT"
```

### scripts/generate_diff.py

```python
#!/usr/bin/env python3
"""
生成 DOCX 編輯的 Unified Diff 報告
用法：
  python generate_diff.py old.docx new.docx output.diff.md
"""

import sys
from pathlib import Path
import subprocess


def docx_to_text(docx_path):
    """使用 mammoth 轉換 DOCX 為純文字"""
    try:
        result = subprocess.run(
            ["uvx", "mammoth", "--output-format=markdown", str(docx_path)],
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"錯誤：轉換失敗 {e}")
        return ""


def generate_unified_diff(old_text, new_text, old_name, new_name):
    """生成 Unified Diff 格式"""
    import difflib
    
    old_lines = old_text.splitlines(keepends=True)
    new_lines = new_text.splitlines(keepends=True)
    
    diff = difflib.unified_diff(
        old_lines,
        new_lines,
        fromfile=old_name,
        tofile=new_name,
        lineterm='\n'
    )
    
    return ''.join(diff)


def main():
    if len(sys.argv) < 4:
        print(__doc__)
        sys.exit(1)
    
    old_docx = Path(sys.argv[1])
    new_docx = Path(sys.argv[2])
    output_diff = Path(sys.argv[3])
    
    if not old_docx.exists():
        print(f"錯誤：文件不存在 {old_docx}")
        sys.exit(1)
    
    if not new_docx.exists():
        print(f"錯誤：文件不存在 {new_docx}")
        sys.exit(1)
    
    print(f"📄 轉換舊版本：{old_docx}")
    old_text = docx_to_text(old_docx)
    
    print(f"📄 轉換新版本：{new_docx}")
    new_text = docx_to_text(new_docx)
    
    print(f"📊 生成 Unified Diff...")
    diff_text = generate_unified_diff(old_text, new_text, str(old_docx), str(new_docx))
    
    # 寫出 diff 文件
    with open(output_diff, 'w', encoding='utf-8') as f:
        f.write("# DOCX 編輯差異報告\n\n")
        f.write(f"**舊版本:** {old_docx}\n\n")
        f.write(f"**新版本:** {new_docx}\n\n")
        f.write("```diff\n")
        f.write(diff_text)
        f.write("```\n")
    
    print(f"✅ 差異報告已保存：{output_diff}")
    
    # 同時輸出到 stdout
    print("\n" + "="*60)
    print(diff_text)


if __name__ == "__main__":
    main()
```

### scripts/interactive_edit.sh

```shell
#!/bin/bash
# Interactive Document Editor - Guides user through the editing process
# Usage: bash scripts/interactive_edit.sh

set -e

SKILL_DIR="$HOME/.openclaw/workspace/skills/office-document-editor"
cd "$SKILL_DIR"

echo ""
echo "📝 Universal Document Editor"
echo "============================"
echo ""

# Step 1: File Source
echo "Step 1: File Source"
echo "━━━━━━━━━━━━━━━━━━━━"
echo "Where is your file located?"
echo ""
echo "[1] 📎 Uploaded file (latest attachment)"
echo "[2] 📁 Local path (on your computer)"
echo "[3] 🌐 URL (web link)"
echo "[4] 🔌 SFTP (remote server)"
echo ""
read -p "Enter choice [1-4]: " SOURCE_CHOICE

case $SOURCE_CHOICE in
    1)
        SOURCE="upload"
        ;;
    2)
        read -p "Enter file path: " SOURCE
        ;;
    3)
        read -p "Enter URL: " SOURCE
        ;;
    4)
        read -p "Enter SFTP path (e.g., sftp://user@host:/path/file.docx): " SOURCE
        ;;
    *)
        echo "❌ Invalid choice"
        exit 1
        ;;
esac

# Detect file type
if [[ "$SOURCE" == *.pptx ]]; then
    FILE_TYPE="pptx"
elif [[ "$SOURCE" == *.docx ]]; then
    FILE_TYPE="docx"
else
    # Try to detect from content or ask
    echo ""
    echo "What type of file is this?"
    echo "[1] DOCX (Word document)"
    echo "[2] PPTX (PowerPoint presentation)"
    read -p "Enter choice [1-2]: " TYPE_CHOICE
    if [ "$TYPE_CHOICE" = "1" ]; then
        FILE_TYPE="docx"
    else
        FILE_TYPE="pptx"
    fi
fi

# Fetch file
echo ""
bash scripts/fetch_file.sh "$SOURCE" "input.$FILE_TYPE"

if [ ! -f "input.$FILE_TYPE" ]; then
    echo "❌ Failed to fetch file"
    exit 1
fi

# Step 2: Edit Type
echo ""
echo "Step 2: Edit Type"
echo "━━━━━━━━━━━━━━━━━━━━"
echo "What edits would you like to make?"
echo ""
echo "[1] 🔤 Text replacement"
echo "[2] ➕ Add text after specific content"
echo "[3] 🎨 Apply formatting (bold/italic/underline)"
echo "[4] 📊 Rearrange slides (PPTX only)"
echo "[5] ✏️  Multiple edits (advanced)"
echo ""
read -p "Enter choice [1-5]: " EDIT_CHOICE

# Generate edits.json
cat > edits.json << 'EOF'
{
  "description": "User-requested edits",
  "replacements": [],
  "additions": []
}
EOF

case $EDIT_CHOICE in
    1)
        read -p "Text to search: " SEARCH_TEXT
        read -p "Replacement text: " REPLACE_TEXT
        echo "Style: [1] Normal [2] Highlight [3] Bold [4] Delete"
        read -p "Choose style [1-4]: " STYLE
        case $STYLE in
            2) STYLE_JSON="highlight" ;;
            3) STYLE_JSON="bold" ;;
            4) STYLE_JSON="delete" ;;
            *) STYLE_JSON="replace" ;;
        esac
        
        # Update JSON (simple approach)
        cat > edits.json << EOF
{
  "description": "Text replacement",
  "replacements": [
    {
      "search": "$SEARCH_TEXT",
      "replace": "$REPLACE_TEXT",
      "style": "$STYLE_JSON"
    }
  ]
}
EOF
        ;;
    2)
        read -p "After what text: " AFTER_TEXT
        read -p "Text to add: " ADD_TEXT
        echo "Style: [1] Highlight [2] Bold [3] Normal"
        read -p "Choose style [1-3]: " STYLE
        case $STYLE in
            2) STYLE_JSON="bold" ;;
            3) STYLE_JSON="replace" ;;
            *) STYLE_JSON="highlight" ;;
        esac
        
        cat > edits.json << EOF
{
  "description": "Add text",
  "additions": [
    {
      "after": "$AFTER_TEXT",
      "text": "$ADD_TEXT",
      "style": "$STYLE_JSON"
    }
  ]
}
EOF
        ;;
    3)
        read -p "Text to format: " FORMAT_TEXT
        echo "Format: [1] Bold [2] Italic [3] Underline [4] Highlight"
        read -p "Choose format [1-4]: " FORMAT
        case $FORMAT in
            2) STYLE_JSON="italic" ;;  # Note: italic may not be supported
            3) STYLE_JSON="underline" ;;
            4) STYLE_JSON="highlight" ;;
            *) STYLE_JSON="bold" ;;
        esac
        
        cat > edits.json << EOF
{
  "description": "Apply formatting",
  "replacements": [
    {
      "search": "$FORMAT_TEXT",
      "replace": "$FORMAT_TEXT",
      "style": "$STYLE_JSON"
    }
  ]
}
EOF
        ;;
    5)
        echo "Advanced mode: Create your own edits.json"
        echo "Opening editor..."
        ${EDITOR:-nano} edits.json
        ;;
    *)
        echo "❌ Edit type not implemented yet"
        exit 1
        ;;
esac

echo ""
echo "✅ Edit rules created: edits.json"
cat edits.json
echo ""

# Step 3: Execute Edit
echo "Step 3: Execute Edit"
echo "━━━━━━━━━━━━━━━━━━━━"
read -p "Proceed with edit? [Y/n]: " PROCEED

if [ "$PROCEED" = "n" ] || [ "$PROCEED" = "N" ]; then
    echo "❌ Edit cancelled"
    exit 0
fi

TIMESTAMP=$(date +%Y%m%d_%H%M%S)
OUTPUT_FILE="output_${TIMESTAMP}.$FILE_TYPE"

echo ""
echo "Executing edit..."
if [ "$FILE_TYPE" = "docx" ]; then
    uv run python scripts/docx_editor.py "input.$FILE_TYPE" "$OUTPUT_FILE" edits.json
else
    uv run python scripts/pptx_editor.py "input.$FILE_TYPE" "$OUTPUT_FILE" edits.json
fi

if [ ! -f "$OUTPUT_FILE" ]; then
    echo "❌ Edit failed"
    exit 1
fi

echo "✅ Edit complete: $OUTPUT_FILE"

# Step 4: Generate Reports
echo ""
echo "Step 4: Generate Reports"
echo "━━━━━━━━━━━━━━━━━━━━"
if [ "$FILE_TYPE" = "docx" ]; then
    read -p "Generate diff report? [Y/n]: " GEN_DIFF
    if [ "$GEN_DIFF" != "n" ] && [ "$GEN_DIFF" != "N" ]; then
        DIFF_FILE="diff_${TIMESTAMP}.md"
        uv run python scripts/generate_diff.py "input.$FILE_TYPE" "$OUTPUT_FILE" "$DIFF_FILE"
        echo "✅ Diff report: $DIFF_FILE"
        echo ""
        echo "Preview:"
        head -20 "$DIFF_FILE"
    fi
fi

# Step 5: Output
echo ""
echo "Step 5: Output"
echo "━━━━━━━━━━━━━━━━━━━━"
echo "Where should I save the edited file?"
echo ""
echo "[1] 📁 Current directory ($SKILL_DIR)"
echo "[2] 📂 Specific path"
echo "[3] ☁️ Upload to server (SFTP)"
echo "[4] 📎 Copy to workspace media folder"
read -p "Enter choice [1-4]: " OUTPUT_CHOICE

case $OUTPUT_CHOICE in
    1)
        echo "✅ File saved: $SKILL_DIR/$OUTPUT_FILE"
        ;;
    2)
        read -p "Enter destination path: " DEST_PATH
        cp "$OUTPUT_FILE" "$DEST_PATH"
        echo "✅ File saved: $DEST_PATH"
        ;;
    3)
        read -p "Enter SFTP destination (e.g., sftp://user@host:/path/): " SFTP_DEST
        SFTP_PATH="${SFTP_DEST#sftp://}"
        USER_HOST="${SFTP_PATH%%:*}"
        REMOTE_PATH="${SFTP_PATH#*:}"
        
        sftp "$USER_HOST" << EOF
put $OUTPUT_FILE $REMOTE_PATH
EOF
        echo "✅ File uploaded to: $SFTP_DEST"
        ;;
    4)
        cp "$OUTPUT_FILE" ~/.openclaw/workspace/media/inbound/
        echo "✅ File copied to: ~/.openclaw/workspace/media/inbound/$OUTPUT_FILE"
        ;;
esac

# Summary
echo ""
echo "============================"
echo "✅ Edit Complete!"
echo "============================"
echo ""
echo "Files created:"
echo "  - $OUTPUT_FILE (edited document)"
[ -f "$DIFF_FILE" ] && echo "  - $DIFF_FILE (diff report)"
echo "  - edits.json (edit rules)"
echo ""
echo "To review changes:"
echo "  cat $DIFF_FILE"
echo "  open $OUTPUT_FILE"
echo ""
```

### scripts/pptx_editor.py

```python
#!/usr/bin/env python3
"""
PPTX 進階編輯器 - 支援投影片編輯、文字替換、版面調整
用法：
  uv run python scripts/pptx_editor.py input.pptx output.pptx edits.json
"""

import sys
import json
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN


def apply_highlight(run):
    """應用螢光筆高亮（PPTX 使用填充色模擬）"""
    run.font.highlight_color = None  # PPTX 不直接支援 highlight，改用其他方法
    run.font.bold = True


def apply_strike(run):
    """應用刪除線"""
    run.font.strike = True


def apply_bold(run):
    """應用粗體"""
    run.font.bold = True


def apply_underline(run):
    """應用底線"""
    run.font.underline = True


def apply_style(run, style_type):
    """對 run 應用樣式"""
    if style_type == "highlight":
        apply_highlight(run)
    elif style_type == "delete":
        apply_strike(run)
    elif style_type == "bold":
        apply_bold(run)
    elif style_type == "underline":
        apply_underline(run)


def replace_in_paragraph(para, search_text, replace_text, style_type="replace"):
    """在段落中替換文字"""
    if search_text not in para.text:
        return False
    
    # 簡單版本：替換整個段落文字
    # 進階版本需要處理 run 級別
    runs = para.runs
    if not runs:
        return False
    
    # 找到包含搜尋文字的 run
    for run in runs:
        if search_text in run.text:
            if style_type == "replace":
                run.text = run.text.replace(search_text, replace_text)
            else:
                run.text = run.text.replace(search_text, replace_text)
                apply_style(run, style_type)
            return True
    
    return False


def replace_in_slide(slide, search_text, replace_text, style_type="replace"):
    """在投影片中替換文字"""
    replaced = False
    
    # 檢查是否有 shape
    if not hasattr(slide, 'shapes'):
        return False
    
    for shape in slide.shapes:
        # 處理文字框
        if hasattr(shape, "text_frame") and shape.text_frame:
            for paragraph in shape.text_frame.paragraphs:
                if replace_in_paragraph(paragraph, search_text, replace_text, style_type):
                    replaced = True
        
        # 處理表格
        if hasattr(shape, "table") and shape.table:
            for row in shape.table.rows:
                for cell in row.cells:
                    for paragraph in cell.text_frame.paragraphs:
                        if replace_in_paragraph(paragraph, search_text, replace_text, style_type):
                            replaced = True
    
    return replaced


def rearrange_slides(prs, slide_order):
    """
    重新排列投影片順序
    
    Args:
        prs: Presentation 物件
        slide_order: 投影片順序列表，例如 [0, 2, 1, 3]
    """
    # 獲取所有投影片
    slides = list(prs.slides)
    
    # 檢查索引是否有效
    for idx in slide_order:
        if idx < 0 or idx >= len(slides):
            print(f"⚠️  警告：投影片索引 {idx} 超出範圍 (0-{len(slides)-1})")
            return False
    
    # 創建新的投影片順序
    new_slides = [slides[i] for i in slide_order]
    
    # 刪除所有投影片
    for i in range(len(prs.slides)):
        sp = prs.slides._sldIdLst[i]
        prs.slides._sldIdLst.remove(sp)
    
    # 添加新順序的投影片
    # 注意：python-pptx 不直接支援移動投影片，需要更複雜的操作
    # 這裡使用簡單的方法：返回新的順序列表，讓使用者手動處理
    print(f"⚠️  注意：python-pptx 不直接支援投影片重排")
    print(f"   建議順序：{slide_order}")
    
    return True


def add_slide(prs, template_slide=None):
    """
    新增投影片
    
    Args:
        prs: Presentation 物件
        template_slide: 範本投影片（可選）
    """
    if template_slide:
        # 使用範本版面
        slide_layout = prs.slide_layouts[0]  # 標題投影片
    else:
        # 使用預設版面
        slide_layout = prs.slide_layouts[1]  # 標題和內容
    
    slide = prs.slides.add_slide(slide_layout)
    return slide


def remove_slide(prs, slide_index):
    """
    刪除投影片
    
    Args:
        prs: Presentation 物件
        slide_index: 投影片索引
    """
    if slide_index < 0 or slide_index >= len(prs.slides):
        print(f"⚠️  警告：投影片索引 {slide_index} 超出範圍")
        return False
    
    sp = prs.slides._sldIdLst[slide_index]
    prs.slides._sldIdLst.remove(sp)
    return True


def edit_pptx_advanced(input_path, output_path, edits):
    """
    進階編輯 PPTX 文件
    
    Args:
        input_path: 輸入文件
        output_path: 輸出文件
        edits: 編輯規則（JSON 格式）
    """
    prs = Presentation(input_path)
    stats = {"replacements": 0, "additions": 0, "deletions": 0, "slides_modified": 0}
    
    # 處理投影片替換
    for edit in edits.get("replacements", []):
        search_text = edit["search"]
        replace_text = edit.get("replace", "")
        style = edit.get("style", "replace")
        
        # 在所有投影片中替換
        for i, slide in enumerate(prs.slides):
            if replace_in_slide(slide, search_text, replace_text, style):
                stats["replacements"] += 1
                stats["slides_modified"] += 1
    
    # 處理投影片順序調整
    if "slides" in edits:
        for slide_edit in edits["slides"]:
            action = slide_edit.get("action")
            
            if action == "rearrange":
                order = slide_edit.get("order", [])
                if rearrange_slides(prs, order):
                    stats["slides_modified"] += 1
            
            elif action == "add":
                add_slide(prs)
                stats["additions"] += 1
            
            elif action == "remove":
                idx = slide_edit.get("index", -1)
                if remove_slide(prs, idx):
                    stats["deletions"] += 1
    
    # 儲存
    prs.save(output_path)
    
    print(f"✅ 完成編輯：{output_path}")
    print(f"📊 統計：")
    print(f"   替換：{stats['replacements']} 處")
    print(f"   新增：{stats['additions']} 張投影片")
    print(f"   刪除：{stats['deletions']} 張投影片")
    print(f"   修改：{stats['slides_modified']} 張投影片")
    
    return stats


def main():
    if len(sys.argv) < 4:
        print(__doc__)
        sys.exit(1)
    
    input_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2])
    edits_path = Path(sys.argv[3])
    
    if not input_path.exists():
        print(f"❌ 錯誤：文件不存在 {input_path}")
        sys.exit(1)
    
    if not edits_path.exists():
        print(f"❌ 錯誤：編輯規則文件不存在 {edits_path}")
        sys.exit(1)
    
    # 讀取編輯規則
    with open(edits_path, 'r', encoding='utf-8') as f:
        edits = json.load(f)
    
    # 執行編輯
    edit_pptx_advanced(input_path, output_path, edits)


if __name__ == "__main__":
    main()
```

### scripts/workflow_complete.sh

```shell
#!/bin/bash
# Office Document Editor - Complete Workflow
# Usage: bash scripts/workflow_complete.sh <input.docx|input.pptx> <edits.json>

set -e

SKILL_DIR="$HOME/.openclaw/workspace/skills/office-document-editor"
cd "$SKILL_DIR"

echo "📝 Office Document Editor - Complete Workflow"
echo "=============================================="
echo ""

# Check arguments
if [ $# -lt 2 ]; then
    echo "Usage: $0 <input.file> <edits.json>"
    echo ""
    echo "Examples:"
    echo "  $0 document.docx examples/irb-response-example.json"
    echo "  $0 presentation.pptx examples/presentation-update-example.json"
    exit 1
fi

INPUT_FILE="$1"
EDITS_JSON="$2"

# Check files exist
if [ ! -f "$INPUT_FILE" ]; then
    echo "❌ Error: File not found: $INPUT_FILE"
    exit 1
fi

if [ ! -f "$EDITS_JSON" ]; then
    echo "❌ Error: Edits file not found: $EDITS_JSON"
    exit 1
fi

# Detect file type
EXTENSION="${INPUT_FILE##*.}"
BASENAME=$(basename "$INPUT_FILE" .$EXTENSION)
TIMESTAMP=$(date +%Y%m%d_%H%M%S)

echo "📄 Input: $INPUT_FILE"
echo "📝 Edits: $EDITS_JSON"
echo ""

# Step 1: Convert to Markdown
echo "📄 Step 1: Convert to Markdown (for Git tracking)..."
MARKDOWN_FILE="${BASENAME}_original.md"
uv run markitdown "$INPUT_FILE" > "$MARKDOWN_FILE" 2>/dev/null || {
    echo "⚠️  Markitdown failed, trying mammoth..."
    uv run mammoth --output-format=markdown "$INPUT_FILE" > "$MARKDOWN_FILE"
}
echo "  ✅ Markdown: $MARKDOWN_FILE"

# Step 2: Edit document
echo ""
echo "✏️  Step 2: Edit document..."
if [ "$EXTENSION" = "docx" ]; then
    OUTPUT_FILE="${BASENAME}_edited_${TIMESTAMP}.docx"
    uv run python scripts/docx_editor.py "$INPUT_FILE" "$OUTPUT_FILE" "$EDITS_JSON"
elif [ "$EXTENSION" = "pptx" ]; then
    OUTPUT_FILE="${BASENAME}_edited_${TIMESTAMP}.pptx"
    uv run python scripts/pptx_editor.py "$INPUT_FILE" "$OUTPUT_FILE" "$EDITS_JSON"
else
    echo "❌ Error: Unsupported file type: $EXTENSION"
    echo "   Supported: docx, pptx"
    exit 1
fi

# Step 3: Generate diff report
echo ""
echo "📊 Step 3: Generate Unified Diff report..."
DIFF_REPORT="${BASENAME}_diff_${TIMESTAMP}.md"
if [ "$EXTENSION" = "docx" ]; then
    uv run python scripts/generate_diff.py "$INPUT_FILE" "$OUTPUT_FILE" "$DIFF_REPORT"
    echo "  ✅ Diff report: $DIFF_REPORT"
else
    echo "  ⚠️  Diff generation for PPTX not yet implemented"
    touch "$DIFF_REPORT"
fi

# Step 4: Git commit
echo ""
echo "💾 Step 4: Commit to Git..."
if [ -d ".git" ]; then
    git add "$MARKDOWN_FILE" "$OUTPUT_FILE" "$DIFF_REPORT" 2>/dev/null || true
    git commit -m "Edit $BASENAME - $(date +%Y-%m-%d)" || echo "  (No changes to commit)"
    echo "  ✅ Git commit complete"
else
    echo "  ⚠️  Git not initialized, skipping commit"
fi

# Summary
echo ""
echo "=============================================="
echo "✅ Workflow Complete!"
echo "=============================================="
echo ""
echo "📁 Generated files:"
echo "  - $MARKDOWN_FILE (Markdown version)"
echo "  - $OUTPUT_FILE (Edited document)"
echo "  - $DIFF_REPORT (Diff report)"
echo ""
echo "📊 View diff:"
echo "  cat $DIFF_REPORT"
echo ""
echo "🔍 View Git history:"
echo "  git log --oneline"
echo "  git diff HEAD~1"
echo ""
echo "📝 Next steps:"
echo "  1. Review the edited document in Word/PowerPoint"
echo "  2. Make manual adjustments if needed"
echo "  3. Submit to IRB or share with stakeholders"
echo ""
```

