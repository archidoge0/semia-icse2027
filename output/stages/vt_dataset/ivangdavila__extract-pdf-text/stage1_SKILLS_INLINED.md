---
name: Extract PDF Text
slug: extract-pdf-text
version: 1.0.2
homepage: https://clawic.com/skills/extract-pdf-text
description: Extract text from PDF files using PyMuPDF. Parse tables, forms, and complex layouts. Supports OCR for scanned documents.
changelog: Remove internal build file that was accidentally included
metadata: {"clawdbot":{"emoji":"📄","requires":{"bins":["python3"],"pip":["pymupdf"]},"os":["linux","darwin","win32"],"install":[{"id":"pymupdf","kind":"pip","package":"PyMuPDF","label":"Install PyMuPDF"}]}}
---

## When to Use

Agent needs to extract text from PDFs. Use PyMuPDF (fitz) for fast local extraction. Works with text-based documents, scanned pages with OCR, forms, and complex layouts.

## Quick Reference

| Topic | File |
|-------|------|
| Code examples | `examples.md` |
| OCR setup | `ocr.md` |
| Troubleshooting | `troubleshooting.md` |

## Core Rules

### 1. Install PyMuPDF First

```bash
pip install PyMuPDF
```

Import as `fitz` (historical name):
```python
import fitz  # PyMuPDF
```

### 2. Basic Text Extraction

```python
import fitz

doc = fitz.open("document.pdf")
text = ""
for page in doc:
    text += page.get_text()
doc.close()
```

### 3. Pick the Right Method

| PDF Type | Method |
|----------|--------|
| Text-based | `page.get_text()` — fast, accurate |
| Scanned | OCR with pytesseract — slower |
| Mixed | Check each page, use OCR when needed |

### 4. Check for Text Before OCR

```python
def needs_ocr(page):
    text = page.get_text().strip()
    return len(text) < 50  # Likely scanned if very little text
```

### 5. Handle Errors Gracefully

```python
try:
    doc = fitz.open(path)
except fitz.FileDataError:
    print("Invalid or corrupted PDF")
except fitz.PasswordError:
    doc = fitz.open(path, password="secret")
```

## Extraction Traps

| Trap | What Happens | Fix |
|------|--------------|-----|
| OCR on text PDF | Slow + worse accuracy | Check `get_text()` first |
| Forget to close doc | Memory leak | Use `with` or `doc.close()` |
| Assume page order | Wrong reading flow | Use `sort=True` in get_text() |
| Ignore encoding | Garbled characters | PyMuPDF handles UTF-8 |

## Scope

This skill provides instructions for using PyMuPDF to extract PDF text.

This skill ONLY:
- Gives code examples for PyMuPDF
- Explains OCR setup when needed
- Troubleshoots common issues

This skill NEVER:
- Accesses files without user request
- Sends data externally
- Modifies original PDFs

## Security & Privacy

**All processing is local:**
- PyMuPDF runs entirely on your machine
- No external API calls
- No data leaves your system

## Output Formats

### Plain Text
```python
text = page.get_text()
```

### Structured (dict)
```python
blocks = page.get_text("dict")["blocks"]
for b in blocks:
    if b["type"] == 0:  # text block
        for line in b["lines"]:
            for span in line["spans"]:
                print(span["text"], span["size"])
```

### JSON
```python
import json
data = page.get_text("json")
parsed = json.loads(data)
```

## Full Example

```python
import fitz

def extract_pdf(path):
    """Extract text from PDF, with OCR fallback for scanned pages."""
    doc = fitz.open(path)
    results = []
    
    for i, page in enumerate(doc):
        text = page.get_text()
        method = "text"
        
        # If very little text, might be scanned
        if len(text.strip()) < 50:
            # OCR would go here (see ocr.md)
            method = "needs_ocr"
        
        results.append({
            "page": i + 1,
            "text": text,
            "method": method
        })
    
    doc.close()
    return {
        "pages": len(results),
        "content": results,
        "word_count": sum(len(r["text"].split()) for r in results)
    }

# Usage
result = extract_pdf("document.pdf")
print(f"Extracted {result['word_count']} words from {result['pages']} pages")
```

## Feedback

- Useful? `clawhub star extract-pdf-text`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### examples.md

# Code Examples — Extract PDF Text

## Basic Extraction

```python
import fitz  # PyMuPDF

# Open and extract
doc = fitz.open("document.pdf")
full_text = ""
for page in doc:
    full_text += page.get_text()
doc.close()
```

## With Context Manager

```python
import fitz

with fitz.open("document.pdf") as doc:
    for page in doc:
        print(page.get_text())
# Auto-closes when done
```

## Extract Specific Pages

```python
import fitz

doc = fitz.open("document.pdf")

# First 5 pages only
for page in doc[:5]:
    print(page.get_text())

# Specific page (0-indexed)
text = doc[2].get_text()  # Page 3

doc.close()
```

## Get Metadata

```python
import fitz

doc = fitz.open("document.pdf")
meta = doc.metadata

print(f"Title: {meta.get('title')}")
print(f"Author: {meta.get('author')}")
print(f"Pages: {doc.page_count}")

doc.close()
```

## Batch Processing

```python
import fitz
from pathlib import Path

def extract_all(folder):
    results = {}
    for pdf in Path(folder).glob("*.pdf"):
        try:
            doc = fitz.open(pdf)
            text = "".join(page.get_text() for page in doc)
            results[pdf.name] = {
                "text": text,
                "pages": doc.page_count,
                "words": len(text.split())
            }
            doc.close()
        except Exception as e:
            results[pdf.name] = {"error": str(e)}
    return results

# Usage
all_docs = extract_all("./pdfs/")
```

## Preserve Structure (Blocks)

```python
import fitz

doc = fitz.open("document.pdf")
page = doc[0]

# Get structured blocks
blocks = page.get_text("dict")["blocks"]

for block in blocks:
    if block["type"] == 0:  # Text block
        for line in block["lines"]:
            line_text = " ".join(span["text"] for span in line["spans"])
            print(line_text)

doc.close()
```

## Extract Tables (Basic)

```python
import fitz

doc = fitz.open("document.pdf")
page = doc[0]

# Find tables by looking for grid-like text
tables = page.find_tables()
for table in tables:
    for row in table.extract():
        print(row)

doc.close()
```

## Password Protected PDF

```python
import fitz

try:
    doc = fitz.open("protected.pdf")
except fitz.PasswordError:
    doc = fitz.open("protected.pdf", password="secret123")

# Or check first
doc = fitz.open("protected.pdf")
if doc.is_encrypted:
    doc.authenticate("secret123")
```

## Word Count Function

```python
import fitz

def count_words(pdf_path):
    doc = fitz.open(pdf_path)
    total = 0
    per_page = []
    
    for page in doc:
        words = len(page.get_text().split())
        per_page.append(words)
        total += words
    
    doc.close()
    return {
        "total": total,
        "per_page": per_page,
        "average": total / len(per_page) if per_page else 0
    }
```

### ocr.md

# OCR Setup — Extract PDF Text

## When to Use OCR

PyMuPDF extracts embedded text instantly. OCR is only needed for:
- Scanned documents (images of pages)
- PDFs where text is actually an image
- Very old PDFs with non-standard encoding

## Install Tesseract

**macOS:**
```bash
brew install tesseract
```

**Ubuntu/Debian:**
```bash
sudo apt install tesseract-ocr
```

**Python binding:**
```bash
pip install pytesseract
```

## OCR with PyMuPDF + Tesseract

```python
import fitz
import pytesseract
from PIL import Image
import io

def ocr_page(page, lang="eng"):
    """OCR a single page using Tesseract."""
    # Render page to image
    pix = page.get_pixmap(dpi=300)
    img = Image.open(io.BytesIO(pix.tobytes()))
    
    # Run OCR
    text = pytesseract.image_to_string(img, lang=lang)
    return text

# Usage
doc = fitz.open("scanned.pdf")
for page in doc:
    text = ocr_page(page, lang="eng")
    print(text)
```

## Auto-Detect: Text vs Scanned

```python
def extract_smart(pdf_path, ocr_lang="eng"):
    """Extract text, using OCR only when needed."""
    doc = fitz.open(pdf_path)
    results = []
    
    for page in doc:
        text = page.get_text().strip()
        
        if len(text) > 50:
            # Has text, no OCR needed
            results.append({"text": text, "method": "native"})
        else:
            # Likely scanned, use OCR
            ocr_text = ocr_page(page, ocr_lang)
            results.append({"text": ocr_text, "method": "ocr"})
    
    doc.close()
    return results
```

## Language Codes

| Language | Code |
|----------|------|
| English | `eng` |
| Spanish | `spa` |
| French | `fra` |
| German | `deu` |
| Chinese | `chi_sim` |

**Multiple languages:**
```python
text = pytesseract.image_to_string(img, lang="eng+spa")
```

## Tips for Better OCR

1. **Use 300 DPI** — lower quality = worse accuracy
2. **Specify language** — don't rely on auto-detect
3. **Clean images** — remove noise before OCR
4. **Check results** — OCR isn't perfect

### troubleshooting.md

# Troubleshooting — Extract PDF Text

## Empty Output

**Cause:** PDF is scanned (images, not text).

```python
# Check if page has text
text = page.get_text()
if len(text.strip()) < 50:
    print("Likely scanned — use OCR")
```

**Fix:** See `ocr.md` for OCR setup.

## Import Error

**Cause:** PyMuPDF not installed.

```bash
pip install PyMuPDF
```

**Note:** Import as `fitz`, not `pymupdf`:
```python
import fitz  # Correct
```

## Password Required

```python
import fitz

doc = fitz.open("protected.pdf")
if doc.is_encrypted:
    success = doc.authenticate("password")
    if not success:
        print("Wrong password")
```

## Corrupted PDF

```python
import fitz

try:
    doc = fitz.open("file.pdf")
except fitz.FileDataError:
    print("PDF is corrupted or invalid")
```

## Memory Issues (Large PDFs)

**Cause:** Loading entire PDF at once.

**Fix:** Process page by page:
```python
doc = fitz.open("huge.pdf")
for i, page in enumerate(doc):
    text = page.get_text()
    process(text)  # Handle immediately
    # Don't accumulate in memory
doc.close()
```

## Wrong Character Encoding

**Cause:** Usually not PyMuPDF's fault — PDF has bad encoding.

PyMuPDF handles UTF-8 automatically. If you see garbled text:
1. Try `page.get_text("text")` explicitly
2. Check if PDF is actually scanned (use OCR)
3. PDF may have custom fonts — text may be images

## Text in Wrong Order

**Cause:** PDF has complex layout.

**Fix:** Use sort parameter:
```python
text = page.get_text(sort=True)  # Sort by position
```

## Tables Not Extracted Properly

**Cause:** Tables are just positioned text.

**Fix:** Use table extraction:
```python
tables = page.find_tables()
for table in tables:
    for row in table.extract():
        print(row)
```

## Slow Extraction

| Cause | Fix |
|-------|-----|
| OCR on text PDF | Check `get_text()` first |
| High DPI for OCR | Use 300, not higher |
| Processing in loop | Batch if possible |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "extract-pdf-text",
  "displayName": "Extract PDF Text",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771460669549,
    "commit": "https://github.com/openclaw/skills/commit/2c6001421a73170fa8c023e61fa638644839e8ca"
  },
  "history": []
}
```

