---
name: pdf-extract
description: "Extract text from PDF files for LLM processing"
metadata:
  {
    "openclaw":
      {
        "emoji": "📄",
        "requires": { "bins": ["pdftotext"] },
        "install":
          [
            {
              "id": "dnf",
              "kind": "dnf",
              "package": "poppler-utils",
              "bins": ["pdftotext"],
              "label": "Install via dnf",
            },
          ],
      },
  }
---

# PDF Extract

Extract text from PDF files for LLM processing. Uses `pdftotext` from the poppler-utils package to convert PDF documents into plain text.

## Commands

```bash
# Extract all text from a PDF
pdf-extract "document.pdf"

# Extract text from specific pages
pdf-extract "document.pdf" --pages 1-5
```

## Install

```bash
sudo dnf install poppler-utils
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xejrax",
  "slug": "pdf-extract",
  "displayName": "Pdf Extract",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770135673109,
    "commit": "https://github.com/clawdbot/skills/commit/4b865856b1b74176c0c0abacca288ac69cdb35b2"
  },
  "history": []
}
```

