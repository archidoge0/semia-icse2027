---
name: mineru-pdf
description: Parse PDF documents with MinerU MCP to extract text, tables, and formulas. Supports multiple backends including MLX-accelerated inference on Apple Silicon.
homepage: https://github.com/TINKPA/mcp-mineru
metadata:
  {
    "openclaw":
      {
        "emoji": "📄",
        "requires": { "bins": ["uvx"] },
        "install":
          [
            {
              "id": "uvx",
              "kind": "uvx",
              "package": "mcp-mineru",
              "label": "Install mcp-mineru via uvx (auto-managed)",
            },
          ],
      },
  }
---

# MinerU PDF Parser

Parse PDF documents using MinerU MCP to extract structured content including text, tables, and formulas with MLX acceleration on Apple Silicon.

## Installation

### Option 1: Install MinerU MCP (for Claude Code)

```bash
claude mcp add --transport stdio --scope user mineru -- \
  uvx --from mcp-mineru python -m mcp_mineru.server
```

This installs and configures MinerU for all Claude projects. Models are downloaded on first use.

### Option 2: Use Direct Tool (preserves files)

The skill includes a direct parsing tool that saves output to a persistent directory:

```bash
python /Users/lwj04/clawd/skills/mineru-pdf/parse.py <pdf_path> <output_dir> [options]
```

**Advantages:**
- ✅ Files are saved permanently (not auto-deleted)
- ✅ Full control over output location
- ✅ No MCP overhead
- ✅ Works with any Python environment that has MinerU

## Quick Start

### Method 1: Using the Direct Tool (Recommended)

```bash
# Parse entire PDF
python /Users/lwj04/clawd/skills/mineru-pdf/parse.py \
  "/path/to/document.pdf" \
  "/path/to/output"

# Parse specific pages
python /Users/lwj04/clawd/skills/mineru-pdf/parse.py \
  "/path/to/document.pdf" \
  "/path/to/output" \
  --start-page 0 --end-page 2

# Use Apple Silicon optimization
python /Users/lwj04/clawd/skills/mineru-pdf/parse.py \
  "/path/to/document.pdf" \
  "/path/to/output" \
  --backend vlm-mlx-engine

# Text only (faster)
python /Users/lwj04/clawd/skills/mineru-pdf/parse.py \
  "/path/to/document.pdf" \
  "/path/to/output" \
  --no-table --no-formula
```

### Method 2: Using MinerU MCP (Temporary Files)

### Parse a PDF document

```bash
uvx --from mcp-mineru python -c "
import asyncio
from mcp_mineru.server import call_tool

async def parse_pdf():
    result = await call_tool(
        name='parse_pdf',
        arguments={
            'file_path': '/path/to/document.pdf',
            'backend': 'pipeline',
            'formula_enable': True,
            'table_enable': True,
            'start_page': 0,
            'end_page': -1  # -1 for all pages
        }
    )
    if hasattr(result, 'content'):
        for item in result.content:
            if hasattr(item, 'text'):
                print(item.text)
                break

asyncio.run(parse_pdf())
"
```

### Check system capabilities

```bash
uvx --from mcp-mineru python -c "
import asyncio
from mcp_mineru.server import call_tool

async def list_backends():
    result = await call_tool(
        name='list_backends',
        arguments={}
    )
    if hasattr(result, 'content'):
        for item in result.content:
            if hasattr(item, 'text'):
                print(item.text)
                break

asyncio.run(list_backends())
"
```

## Parameters

### parse_pdf

**Required:**
- `file_path` - Absolute path to the PDF file

**Optional:**
- `backend` - Processing backend (default: `pipeline`)
  - `pipeline` - Fast, general-purpose (recommended)
  - `vlm-mlx-engine` - Fastest on Apple Silicon (M1/M2/M3/M4)
  - `vlm-transformers` - Slowest but most accurate
- `formula_enable` - Enable formula recognition (default: `true`)
- `table_enable` - Enable table recognition (default: `true`)
- `start_page` - Starting page (0-indexed, default: `0`)
- `end_page` - Ending page (default: `-1` for all pages)

### list_backends

No parameters required. Returns system information and backend recommendations.

## Usage Examples

### Extract tables from a specific page range

```bash
uvx --from mcp-mineru python -c "
import asyncio
from mcp_mineru.server import call_tool

async def parse_pdf():
    result = await call_tool(
        name='parse_pdf',
        arguments={
            'file_path': '/path/to/document.pdf',
            'backend': 'pipeline',
            'table_enable': True,
            'start_page': 5,
            'end_page': 10
        }
    )
    if hasattr(result, 'content'):
        for item in result.content:
            if hasattr(item, 'text'):
                print(item.text)
                break

asyncio.run(parse_pdf())
"
```

### Parse with formula recognition only (faster)

```bash
uvx --from mcp-mineru python -c "
import asyncio
from mcp_mineru.server import call_tool

async def parse_pdf():
    result = await call_tool(
        name='parse_pdf',
        arguments={
            'file_path': '/path/to/document.pdf',
            'backend': 'vlm-mlx-engine',
            'formula_enable': True,
            'table_enable': False  # Disable for speed
        }
    )
    if hasattr(result, 'content'):
        for item in result.content:
            if hasattr(item, 'text'):
                print(item.text)
                break

asyncio.run(parse_pdf())
"
```

### Parse single page (fastest for testing)

```bash
uvx --from mcp-mineru python -c "
import asyncio
from mcp_mineru.server import call_tool

async def parse_pdf():
    result = await call_tool(
        name='parse_pdf',
        arguments={
            'file_path': '/path/to/document.pdf',
            'backend': 'pipeline',
            'formula_enable': False,
            'table_enable': False,
            'start_page': 0,
            'end_page': 0
        }
    )
    if hasattr(result, 'content'):
        for item in result.content:
            if hasattr(item, 'text'):
                print(item.text)
                break

asyncio.run(parse_pdf())
"
```

## Performance

On Apple Silicon M4 (16GB RAM):
- `pipeline`: ~32s/page, CPU-only, good quality
- `vlm-mlx-engine`: ~38s/page, Apple Silicon optimized, excellent quality
- `vlm-transformers`: ~148s/page, highest quality, slowest

**Note:** First run downloads models (can take 5-10 minutes). Models are cached in `~/.cache/uv/` for faster subsequent runs.

## Output Format

Returns structured Markdown with:
- Document metadata (file, backend, pages, settings)
- Extracted text with preserved structure
- Tables formatted as Markdown tables
- Formulas converted to LaTeX

## Supported Formats

- PDF documents (`.pdf`)
- JPEG images (`.jpg`, `.jpeg`)
- PNG images (`.png`)
- Other image formats (WebP, GIF, etc.)

## Troubleshooting

### Module not found error

If you get "No module named 'mcp_mineru'", make sure you installed it:

```bash
claude mcp add --transport stdio --scope user mineru -- \
  uvx --from mcp-mineru python -m mcp_mineru.server
```

### Slow processing on first run

This is normal. MinerU downloads ML models on first use. Subsequent runs will be much faster.

### Timeout errors

Increase timeout for large documents or use smaller page ranges for testing.

## Notes

- Output is returned as Markdown text
- Tables are preserved in Markdown format
- Mathematical formulas are converted to LaTeX
- Works with scanned documents (OCR built-in)
- Optimized for Apple Silicon (M1/M2/M3/M4) with MLX backend

## File Persistence

### Why Files Get Deleted (MCP Method)

The MinerU MCP server uses Python's `tempfile.TemporaryDirectory()`, which automatically deletes files when the context exits. This is by design to prevent temporary files from accumulating.

### How to Preserve Files

**Method A: Use the Direct Tool (Recommended)**

The skill provides `parse.py` which saves files to a persistent directory:

```bash
python /Users/lwj04/clawd/skills/mineru-pdf/parse.py \
  /path/to/input.pdf \
  /path/to/output_dir
```

**Advantages:**
- ✅ Files are never auto-deleted
- ✅ Full control over output location
- ✅ Can be used in batch processing
- ✅ No MCP connection needed

**Generated Structure:**
```
/path/to/output_dir/
├── input.pdf_name/
│   └── auto/          # or vlm/ depending on backend
│       ├── input.pdf_name.md
│       └── images/
│           └── *.jpg
└── input.pdf_name_parsed.md  # Copy at root for easy access
```

**Method B: Redirect MCP Output**

If using the MCP method, capture the output and save it:

```bash
# Capture to file
claude -p "Parse this PDF: /path/to/file.pdf" > /tmp/output.md

# Or use within a script that saves the result
```

### Comparison

| Feature | Direct Tool | MCP Method |
|----------|-------------|-------------|
| Files persisted | ✅ Yes | ❌ No (auto-deleted) |
| Custom output dir | ✅ Yes | ❌ No (temp only) |
| Claude Code integration | ⚠️ Manual | ✅ Native |
| Speed | ✅ Fast | ⚠️ MCP overhead |
| Offline use | ✅ Yes | ⚠️ Needs Claude Code |

### Recommendation

- **Use Direct Tool** when you need to keep the files for later use
- **Use MCP Method** when working within Claude Code and only need the text content

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "etoile04",
  "slug": "mineru-pdf",
  "displayName": "Mineru Pdf",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770960215748,
    "commit": "https://github.com/openclaw/skills/commit/5c177f31569989998798f5690d9dd4c5b96f2548"
  },
  "history": []
}
```

### parse.py

```python
#!/usr/bin/env python3
"""
MinerU PDF Parser with Persistent Output
Wrapper for MinerU MCP that preserves generated files.

Usage: python /Users/lwj04/clawd/skills/mineru-pdf/parse.py <pdf_path> <output_dir> [options]

Or from OpenClaw:
bash command="python /Users/lwj04/clawd/skills/mineru-pdf/parse.py <pdf_path> <output_dir> [options]"
"""
import asyncio
import argparse
import sys
from pathlib import Path


async def parse_pdf(pdf_path: str, output_dir: str,
                  backend: str = "pipeline",
                  formula_enable: bool = True,
                  table_enable: bool = True,
                  start_page: int = 0,
                  end_page: int = -1) -> int:
    """
    Parse PDF with MinerU and save to persistent output directory.

    Args:
        pdf_path: Path to PDF file
        output_dir: Where to save generated files (will be created if needed)
        backend: Processing backend (pipeline, vlm-mlx-engine, vlm-transformers)
        formula_enable: Whether to enable formula recognition
        table_enable: Whether to enable table recognition
        start_page: Starting page (0-indexed)
        end_page: Ending page (-1 for all pages)

    Returns:
        0 on success, 1 on error
    """
    # Import MinerU
    from mineru.cli.common import aio_do_parse

    # Validate input
    pdf_path = Path(pdf_path)
    if not pdf_path.exists():
        print(f"❌ Error: PDF file not found: {pdf_path}")
        return 1

    if not pdf_path.suffix.lower() == '.pdf':
        print(f"❌ Error: Not a PDF file: {pdf_path}")
        return 1

    # Create output directory
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"📖 PDF: {pdf_path}")
    print(f"📁 Output: {output_dir}")
    print(f"⚙️  Backend: {backend}")
    print(f"   Formula: {'✅' if formula_enable else '❌'}")
    print(f"   Table: {'✅' if table_enable else '❌'}")
    print(f"   Pages: {start_page} → {end_page if end_page >= 0 else 'end'}")
    print()

    # Read PDF
    with open(pdf_path, "rb") as f:
        pdf_bytes = f.read()

    pdf_name = pdf_path.stem

    # Parse with MinerU
    try:
        await aio_do_parse(
            output_dir=str(output_dir),
            pdf_file_names=[pdf_name],
            pdf_bytes_list=[pdf_bytes],
            p_lang_list=["ch", "en"],  # Chinese + English
            backend=backend,
            parse_method="auto",
            formula_enable=formula_enable,
            table_enable=table_enable,
            server_url=None,
            f_draw_layout_bbox=False,
            f_draw_span_bbox=False,
            f_dump_md=True,
            f_dump_middle_json=False,
            f_dump_model_output=False,
            f_dump_orig_pdf=False,
            f_dump_content_list=False,
            start_page_id=start_page,
            end_page_id=end_page if end_page >= 0 else 99999,
        )
    except Exception as e:
        print(f"❌ Error during parsing: {e}")
        import traceback
        traceback.print_exc()
        return 1

    # Find generated files
    parse_method = "vlm" if backend.startswith("vlm") else "auto"
    md_file = output_dir / pdf_name / parse_method / f"{pdf_name}.md"

    if md_file.exists():
        print(f"✅ Parsing completed successfully!")
        print(f"📄 Markdown: {md_file}")
        print(f"📊 Size: {md_file.stat().st_size:,} bytes")

        # Also save a copy to root of output_dir for easier access
        copy_path = output_dir / f"{pdf_name}_parsed.md"
        copy_path.write_text(md_file.read_text(encoding="utf-8"), encoding="utf-8")
        print(f"📋 Copy: {copy_path}")

        # List generated images
        images_dir = md_file.parent / "images"
        if images_dir.exists():
            images = list(images_dir.glob("*.jpg")) + list(images_dir.glob("*.png"))
            print(f"🖼️  Images: {len(images)} files in {images_dir}")
            for img in images[:5]:  # Show first 5
                print(f"      - {img.name}")
            if len(images) > 5:
                print(f"      ... and {len(images) - 5} more")

        print()
        print(f"📂 Output directory structure:")
        print(f"   {output_dir}/")
        print(f"   ├── {pdf_name}/")
        print(f"   │   └── {parse_method}/")
        print(f"   │       ├── {pdf_name}.md")
        print(f"   │       └── images/")
        print(f"   └── {pdf_name}_parsed.md")

        return 0
    else:
        print(f"❌ Error: Failed to generate markdown output")
        print(f"   Expected: {md_file}")
        print(f"   Output directory contents:")
        if output_dir.exists():
            for item in sorted(output_dir.rglob("*")):
                if item.is_file():
                    print(f"      - {item.relative_to(output_dir)}")
        return 1


def main():
    parser = argparse.ArgumentParser(
        description="MinerU PDF Parser with Persistent Output",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Parse entire PDF
  python parse.py document.pdf ./output

  # Parse specific pages (1-3, 0-indexed)
  python parse.py document.pdf ./output --start-page 0 --end-page 2

  # Use Apple Silicon optimization
  python parse.py document.pdf ./output --backend vlm-mlx-engine

  # Text only (faster, no tables/formulas)
  python parse.py document.pdf ./output --no-table --no-formula
        """
    )

    parser.add_argument("pdf_path", help="Path to PDF file")
    parser.add_argument("output_dir", help="Output directory (will be created if needed)")

    parser.add_argument("--backend", default="pipeline",
                        choices=["pipeline", "vlm-mlx-engine", "vlm-transformers"],
                        help="Processing backend (default: pipeline)")
    parser.add_argument("--no-formula", action="store_false", dest="formula_enable",
                        help="Disable formula recognition (faster)")
    parser.add_argument("--no-table", action="store_false", dest="table_enable",
                        help="Disable table recognition (faster)")
    parser.add_argument("--start-page", type=int, default=0,
                        help="Start page (0-indexed, default: 0)")
    parser.add_argument("--end-page", type=int, default=-1,
                        help="End page (default: -1 for all pages)")

    args = parser.parse_args()

    return asyncio.run(parse_pdf(
        pdf_path=args.pdf_path,
        output_dir=args.output_dir,
        backend=args.backend,
        formula_enable=args.formula_enable,
        table_enable=args.table_enable,
        start_page=args.start_page,
        end_page=args.end_page
    ))


if __name__ == "__main__":
    sys.exit(main())
```

### test.sh

```shell
#!/bin/bash
# Test script for MinerU PDF parsing

PDF_FILE="${1:-/Users/lwj04/.openclaw/media/inbound/4088222---c7382f48-d754-4ae4-87d6-fd12e12cc43f.pdf}"
START_PAGE="${2:-0}"
END_PAGE="${3:-0}"

echo "Parsing PDF: $PDF_FILE"
echo "Page range: $START_PAGE to $END_PAGE"
echo ""

uvx --from mcp-mineru python -c "
import asyncio
from mcp_mineru.server import call_tool

async def parse_pdf():
    result = await call_tool(
        name='parse_pdf',
        arguments={
            'file_path': '$PDF_FILE',
            'backend': 'pipeline',
            'formula_enable': True,
            'table_enable': True,
            'start_page': $START_PAGE,
            'end_page': $END_PAGE
        }
    )
    if hasattr(result, 'content'):
        for item in result.content:
            if hasattr(item, 'text'):
                print(item.text)
                break

asyncio.run(parse_pdf())
"
```

