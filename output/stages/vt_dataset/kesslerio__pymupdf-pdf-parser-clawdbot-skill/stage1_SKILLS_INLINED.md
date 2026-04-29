---
name: pymupdf-pdf
description: Fast local PDF parsing with PyMuPDF (fitz) for Markdown/JSON outputs and optional images/tables. Use when speed matters more than robustness, or as a fallback while heavier parsers are unavailable. Default to single-PDF parsing with per-document output folders.
---

# PyMuPDF PDF

## Overview
Parse PDFs locally using PyMuPDF for fast, lightweight extraction into Markdown by default, with optional JSON and image/table outputs in a per-document directory.

## Prereqs / when to read references
If you hit import errors (PyMuPDF not installed) or Nix `libstdc++` issues, read:
- `references/pymupdf-notes.md`

## Quick start (single PDF)
```bash
# Run from the skill directory
./scripts/pymupdf_parse.py /path/to/file.pdf \
  --format md \
  --outroot ./pymupdf-output
```

## Options
- `--format md|json|both` (default: `md`)
- `--images` to extract images
- `--tables` to extract a simple line-based table JSON (quick/rough)
- `--outroot DIR` to change output root
- `--lang` adds a language hint into JSON output metadata

## Output conventions
- Create `./pymupdf-output/<pdf-basename>/` by default.
- Markdown output: `output.md`
- JSON output: `output.json` (includes `lang`)
- Images: `images/` subdir
- Tables: `tables.json` (rough line-based)

## Notes
- PyMuPDF is fast but less robust on complex PDFs.
- For more robust parsing, use a heavy-duty OCR parser (e.g., MinerU) if installed.

## [Additional Markdown]

### README.md

# PyMuPDF PDF Parser - Clawdbot Skill

A [Clawdbot](https://github.com/clawdbot/clawdbot) skill for fast, lightweight PDF parsing using [PyMuPDF](https://pymupdf.readthedocs.io/) (fitz). Ideal for quick text extraction when speed matters.

## Features

- **Fast processing** — Parses PDFs in ~1 second per page
- **Lightweight** — Single pip dependency, no heavy models
- **Markdown output** — Clean text extraction with page markers
- **JSON output** — Simple structured text per page
- **Image extraction** — Optional embedded image extraction
- **NixOS compatible** — Includes notes for libstdc++ issues

## Installation

### Prerequisites

1. **Python 3.8+**
2. **PyMuPDF**: `pip install pymupdf`
3. **Clawdbot** installed

### Install the skill

```bash
# Clone the repo
git clone https://github.com/kesslerio/PyMuPDF-PDF-Parser-Clawdbot-Skill.git

# Or copy the pymupdf-pdf/ folder to your Clawdbot skills directory
cp -r PyMuPDF-PDF-Parser-Clawdbot-Skill/pymupdf-pdf ~/.clawdbot/skills/

# Install dependency
pip install pymupdf
```

### NixOS users

If you hit `libstdc++` import errors:

```bash
export LD_LIBRARY_PATH=/nix/store/<your-gcc-lib-path>/lib
```

See `pymupdf-pdf/references/pymupdf-notes.md` for details.

## Usage

### Quick start

```bash
# Run from the skill directory
./scripts/pymupdf_parse.py /path/to/document.pdf
```

### Options

```bash
./scripts/pymupdf_parse.py /path/to/document.pdf --format json
./scripts/pymupdf_parse.py /path/to/document.pdf --format both --images
./scripts/pymupdf_parse.py /path/to/document.pdf --outroot ./my-output
```

| Option | Default | Description |
|--------|---------|-------------|
| `--format` | `md` | Output format: `md`, `json`, or `both` |
| `--outroot` | `./pymupdf-output` | Output root directory |
| `--images` | off | Extract embedded images |
| `--tables` | off | Extract line-based table approximation |
| `--lang` | `en` | Language hint (stored in JSON metadata) |

## Output

Creates a per-document folder under the output root:

```
./pymupdf-output/
└── document-name/
    ├── output.md      # Markdown with page markers
    ├── output.json    # Simple JSON (~1KB, text per page)
    ├── images/        # Extracted images (if --images)
    └── tables.json    # Line-based tables (if --tables)
```

### Output quality

PyMuPDF produces **fast, minimal output**:
- Plain text extraction (no layout preservation)
- Simple JSON with text per page
- Optional image extraction

**Best for:** Quick text extraction, batch processing, or when speed matters.

## Comparison with MinerU

| Aspect | PyMuPDF | MinerU |
|--------|---------|--------|
| Speed | Fast (~1s/page) | Slower (~15-30s/page) |
| JSON output | Minimal (~1KB, text only) | Rich (~50KB+, layout data) |
| Image extraction | Optional | Automatic |
| Layout preservation | Basic | Excellent |
| Dependencies | Light (pip install) | Heavy (~20GB models) |

**Use PyMuPDF when:** Speed matters or for simple text extraction.  
**Use MinerU when:** Quality and structure matter more than speed.

## License

Apache 2.0

## Contributing

Issues and PRs welcome. Please test changes with various PDF types before submitting.

## Related

- [MinerU PDF Parser Skill](https://github.com/kesslerio/MinerU-PDF-Parser-Clawdbot-Skill) — Rich, layout-aware alternative
- [PyMuPDF](https://pymupdf.readthedocs.io/) — The underlying PDF library
- [Clawdbot](https://github.com/clawdbot/clawdbot) — The AI agent framework

### references/pymupdf-notes.md

# PyMuPDF Notes

- Fast local parsing via PyMuPDF (`fitz`).
- Less robust than specialized PDF parsers; table extraction is minimal.
- `page.get_text("markdown")` gives quick Markdown output.
- `page.get_text("text")` provides plain text for JSON.
- Image extraction uses `page.get_images(full=True)` and `Pixmap`.

Install:
```bash
pip install pymupdf
```

Nix note (if import fails with libstdc++ missing):
```bash
# Find a gcc lib path and export it:
ls /nix/store/*gcc*/lib/libstdc++.so.6 2>/dev/null | head -1
export LD_LIBRARY_PATH=/nix/store/<your-gcc-lib-hash>-gcc-<version>-lib/lib
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kesslerio",
  "slug": "pymupdf-pdf-parser-clawdbot-skill",
  "displayName": "PyMuPDF PDF Parser Clawdbot Skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769196431096,
    "commit": "https://github.com/clawdbot/skills/commit/fb4209469405e434a07e8b3c035e2b02cbd5a0d9"
  },
  "history": []
}
```

### scripts/pymupdf_parse.py

```python
#!/usr/bin/env python3
"""Parse PDFs with PyMuPDF (fitz) into Markdown/JSON quickly (less robust)."""
import argparse
import json
import os
from pathlib import Path

import fitz  # PyMuPDF


def extract_markdown(doc: fitz.Document) -> str:
    parts = []
    for i, page in enumerate(doc, start=1):
        try:
            text = page.get_text("markdown")
        except Exception:
            # Fallback for PyMuPDF versions without markdown support
            text = page.get_text("text")
        if text:
            parts.append(f"\n\n<!-- page {i} -->\n\n")
            parts.append(text)
    return "".join(parts).strip() + "\n"


def extract_json(doc: fitz.Document, lang: str) -> dict:
    pages = []
    for i, page in enumerate(doc, start=1):
        pages.append({
            "page": i,
            "text": page.get_text("text")
        })
    return {"lang": lang, "pages": pages}


def extract_images(doc: fitz.Document, outdir: Path) -> int:
    count = 0
    for i, page in enumerate(doc, start=1):
        for img_index, img in enumerate(page.get_images(full=True), start=1):
            xref = img[0]
            pix = fitz.Pixmap(doc, xref)
            if pix.n < 5:
                img_path = outdir / f"page-{i}-img-{img_index}.png"
                pix.save(img_path)
            else:
                pix = fitz.Pixmap(fitz.csRGB, pix)
                img_path = outdir / f"page-{i}-img-{img_index}.png"
                pix.save(img_path)
            count += 1
    return count


def extract_tables_basic(doc: fitz.Document) -> list:
    # PyMuPDF doesn't provide robust table extraction. This is a placeholder
    # returning line-based text per page for quick parsing.
    tables = []
    for i, page in enumerate(doc, start=1):
        text = page.get_text("text")
        tables.append({"page": i, "lines": text.splitlines()})
    return tables


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("pdf", help="Path to PDF")
    parser.add_argument("--outroot", default="./pymupdf-output", help="Output root dir")
    parser.add_argument("--format", default="md", choices=["md", "json", "both"], help="Output format")
    parser.add_argument("--images", action="store_true", help="Extract images")
    parser.add_argument("--tables", action="store_true", help="Extract simple tables (lines)")
    parser.add_argument("--lang", default="en", help="Language (informational only)")
    args = parser.parse_args()

    pdf_path = Path(args.pdf)
    if not pdf_path.exists():
        raise SystemExit(f"Input not found: {pdf_path}")

    outdir = Path(args.outroot) / pdf_path.stem
    outdir.mkdir(parents=True, exist_ok=True)

    with fitz.open(pdf_path) as doc:
        if args.format in ("md", "both"):
            md = extract_markdown(doc)
            (outdir / "output.md").write_text(md, encoding="utf-8")

        if args.format in ("json", "both"):
            data = extract_json(doc, args.lang)
            (outdir / "output.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

        if args.images:
            img_dir = outdir / "images"
            img_dir.mkdir(exist_ok=True)
            extract_images(doc, img_dir)

        if args.tables:
            tables = extract_tables_basic(doc)
            (outdir / "tables.json").write_text(json.dumps(tables, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Done. Output: {outdir}")


if __name__ == "__main__":
    main()
```

