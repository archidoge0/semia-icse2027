---
name: pdf-reader
description: Extract text, search inside PDFs, and produce summaries.
homepage: "https://pymupdf.readthedocs.io"
metadata:
  {
    "openclaw":
      {
        "emoji": "📄",
        "requires": { "bins": ["python3"], "pip": ["PyMuPDF"] },
        "install":
          [
            {
              "id": "pymupdf",
              "kind": "pip",
              "package": "PyMuPDF",
              "label": "Install PyMuPDF",
            },
          ],
        "version": "1.1.0",
      },
  }
---

# PDF Reader Skill

The `pdf-reader` skill provides functionality to extract text and retrieve metadata from PDF files using PyMuPDF (fitz).

## Tool API

The skill provides two commands:

### extract
Extracts plain text from the specified PDF file.

- **Parameters:**
  - `file_path` (string, required): Path to the PDF file to extract text from.
  - `--max_pages` (integer, optional): Maximum number of pages to extract.

**Usage:**
```bash
python3 skills/pdf-reader/reader.py extract /path/to/document.pdf
python3 skills/pdf-reader/reader.py extract /path/to/document.pdf --max_pages 5
```

**Output:** Plain text content from the PDF.

### metadata
Retrieve metadata about the document.

- **Parameters:**
  - `file_path` (string, required): Path to the PDF file.

**Usage:**
```bash
python3 skills/pdf-reader/reader.py metadata /path/to/document.pdf
```

**Output:** JSON object with PDF metadata including:
- `title`: Document title
- `author`: Document author
- `subject`: Document subject
- `creator`: Application that created the PDF
- `producer`: PDF producer
- `creationDate`: Creation date
- `modDate`: Modification date
- `format`: PDF format version
- `encryption`: Encryption info (if any)

## Implementation Notes

- Uses **PyMuPDF** (imported as `pymupdf`) for fast, reliable PDF processing
- Supports encrypted PDFs (will return error if password required)
- Handles large PDFs efficiently with `max_pages` option
- Returns structured JSON for metadata command

## Example

```bash
# Extract text from first 3 pages
python3 skills/pdf-reader/reader.py extract report.pdf --max_pages 3

# Get document metadata
python3 skills/pdf-reader/reader.py metadata report.pdf
# Output:
# {
#   "title": "Annual Report 2024",
#   "author": "John Doe",
#   "creationDate": "D:20240115120000",
#   ...
# }
```

## Error Handling

- Returns error message if file not found or not a valid PDF
- Returns error if PDF is encrypted and requires password
- Gracefully handles corrupted or malformed PDFs

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "iyeque",
  "slug": "iyeque-pdf-reader",
  "displayName": "PDF Reader (Iyeque)",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771326951970,
    "commit": "https://github.com/openclaw/skills/commit/99b45b2dbe09c1ac5b8848bf1154515980faedc8"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771064906270,
      "commit": "https://github.com/openclaw/skills/commit/d63d813465033fa39a6cde82899e56da287a71c7"
    }
  ]
}
```

### reader.py

```python
import sys
import argparse
import json
import pymupdf

def extract_text(file_path, max_pages=None):
    try:
        doc = pymupdf.open(file_path)
        text = ""
        for i, page in enumerate(doc):
            if max_pages and i >= int(max_pages):
                break
            text += page.get_text() + "\n"
        return text
    except Exception as e:
        return f"Error: {str(e)}"

def get_metadata(file_path):
    try:
        doc = pymupdf.open(file_path)
        return doc.metadata
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["extract", "metadata"])
    parser.add_argument("file_path")
    parser.add_argument("--max_pages", type=int, default=None)
    
    args = parser.parse_args()
    
    if args.command == "extract":
        print(extract_text(args.file_path, args.max_pages))
    elif args.command == "metadata":
        print(json.dumps(get_metadata(args.file_path), indent=2))
```

