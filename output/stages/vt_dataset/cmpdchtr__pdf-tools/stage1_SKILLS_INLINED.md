---
name: pdf-tools
description: View, extract, edit, and manipulate PDF files. Supports text extraction, text editing (overlay and replacement), merging, splitting, rotating pages, and getting PDF metadata. Use when working with PDF documents for reading content, adding/editing text, reorganizing pages, combining files, or extracting information.
---

# PDF Tools

Tools for viewing, extracting, and editing PDF files using Python libraries (pdfplumber and PyPDF2).

## Quick Start

All scripts require dependencies:
```bash
pip3 install pdfplumber PyPDF2
```

## Core Operations

### Extract Text

Extract text from PDF (all pages or specific pages):
```bash
scripts/extract_text.py document.pdf
scripts/extract_text.py document.pdf -p 1 3 5
scripts/extract_text.py document.pdf -o output.txt
```

### Get PDF Info

View metadata and structure:
```bash
scripts/pdf_info.py document.pdf
scripts/pdf_info.py document.pdf -f json
```

### Merge PDFs

Combine multiple PDFs into one:
```bash
scripts/merge_pdfs.py file1.pdf file2.pdf file3.pdf -o merged.pdf
```

### Split PDF

Split into individual pages:
```bash
scripts/split_pdf.py document.pdf -o output_dir/
```

Split by page ranges:
```bash
scripts/split_pdf.py document.pdf -o output_dir/ -m ranges -r "1-3,5-7,10-12"
```

### Rotate Pages

Rotate all pages or specific pages:
```bash
scripts/rotate_pdf.py document.pdf -o rotated.pdf -r 90
scripts/rotate_pdf.py document.pdf -o rotated.pdf -r 180 -p 1 3 5
```

### Edit Text

Add text overlay on a page:
```bash
scripts/edit_text.py document.pdf -o edited.pdf --overlay "New Text" --page 1 --x 100 --y 700
scripts/edit_text.py document.pdf -o edited.pdf --overlay "Watermark" --page 1 --x 200 --y 400 --font-size 20
```

Replace text (limited, works best for simple cases):
```bash
scripts/edit_text.py document.pdf -o edited.pdf --replace "Old Text" "New Text"
```

**Note:** PDF text editing is complex due to the format. The overlay method is more reliable than replacement.

## Workflow Patterns

### Viewing PDF Content

1. Get basic info: `scripts/pdf_info.py file.pdf`
2. Extract text to preview: `scripts/extract_text.py file.pdf -p 1`
3. Extract full text if needed: `scripts/extract_text.py file.pdf -o content.txt`

### Reorganizing PDFs

1. Split into pages: `scripts/split_pdf.py input.pdf -o pages/`
2. Merge selected pages: `scripts/merge_pdfs.py pages/page_1.pdf pages/page_3.pdf -o reordered.pdf`

### Extracting Sections

1. Get page count: `scripts/pdf_info.py document.pdf`
2. Split by ranges: `scripts/split_pdf.py document.pdf -o sections/ -m ranges -r "1-5,10-15"`

## Advanced Usage

For detailed library documentation and advanced patterns, see [references/libraries.md](references/libraries.md).

## Notes

- Page numbers are **1-indexed** in all scripts (page 1 = first page)
- Text extraction works best with text-based PDFs (not scanned images)
- Rotation angles: 90, 180, 270, or -90 (counterclockwise)
- All scripts validate file existence before processing

## [Additional Markdown]

### README.md

# PDF Tools Skill

A comprehensive OpenClaw skill for viewing, extracting, editing, and manipulating PDF files using Python libraries (pdfplumber, PyPDF2, and reportlab).

## Features

- 📄 **Text Extraction** - Extract text from entire PDFs or specific pages
- ✏️ **Text Editing** - Add text overlays to PDF pages with custom positioning and font size
- 📊 **PDF Info** - View metadata, page count, dimensions, and document properties
- 🔗 **Merge PDFs** - Combine multiple PDF files into one
- ✂️ **Split PDFs** - Split by individual pages or custom page ranges
- 🔄 **Rotate Pages** - Rotate pages at 90°, 180°, 270°, or -90° angles

## Installation

### Dependencies

Install required Python packages:

```bash
pip3 install pdfplumber PyPDF2 reportlab
```

### Skill Installation

1. Download `pdf-tools-clawhub.zip`
2. Extract to your OpenClaw skills directory:
   ```bash
   unzip pdf-tools-clawhub.zip -d ~/.openclaw/workspace/skills/
   mv ~/.openclaw/workspace/skills/pdf-tools-for-clawhub ~/.openclaw/workspace/skills/pdf-tools
   ```
3. The skill will be automatically loaded by OpenClaw

## Usage

Simply ask your OpenClaw agent:

- "Extract text from this PDF"
- "Add 'CONFIDENTIAL' text to page 1"
- "Rotate pages 1-3 by 90 degrees"
- "Merge these 3 PDF files"
- "Split this PDF into separate pages"
- "Show me info about this PDF"

The agent will automatically use the appropriate script!

## Scripts Reference

### Extract Text

```bash
scripts/extract_text.py document.pdf
scripts/extract_text.py document.pdf -p 1 3 5
scripts/extract_text.py document.pdf -o output.txt
```

### Edit Text

Add text overlay:
```bash
scripts/edit_text.py input.pdf -o output.pdf --overlay "New Text" --page 1 --x 100 --y 700
scripts/edit_text.py input.pdf -o output.pdf --overlay "Watermark" --page 1 --x 200 --y 400 --font-size 20
```

Replace text (limited due to PDF format complexity):
```bash
scripts/edit_text.py input.pdf -o output.pdf --replace "Old Text" "New Text"
```

**Note:** Text overlay is more reliable than replacement due to PDF format complexity.

### Get PDF Info

```bash
scripts/pdf_info.py document.pdf
scripts/pdf_info.py document.pdf -f json
```

### Merge PDFs

```bash
scripts/merge_pdfs.py file1.pdf file2.pdf file3.pdf -o merged.pdf
```

### Split PDF

Split into individual pages:
```bash
scripts/split_pdf.py document.pdf -o output_dir/
```

Split by page ranges:
```bash
scripts/split_pdf.py document.pdf -o output_dir/ -m ranges -r "1-3,5-7,10-12"
```

### Rotate Pages

```bash
scripts/rotate_pdf.py document.pdf -o rotated.pdf -r 90
scripts/rotate_pdf.py document.pdf -o rotated.pdf -r 180 -p 1 3 5
```

## Advanced Usage

For detailed library documentation and advanced patterns, see [references/libraries.md](references/libraries.md).

## Examples

### Extract and translate a PDF

```bash
# Extract text
scripts/extract_text.py original.pdf -o extracted.txt

# Translate the text (using your preferred method)
# ...

# Create new PDF with translated text (requires custom script or reportlab)
```

### Add watermark to all pages

```bash
# For each page, add overlay with watermark text
scripts/edit_text.py input.pdf -o watermarked.pdf --overlay "DRAFT" --page 1 --x 300 --y 400 --font-size 48
```

## Technical Notes

- **Page numbers** are 1-indexed in all scripts (page 1 = first page)
- **Text extraction** works best with text-based PDFs (not scanned images)
- **Rotation angles** must be 90, 180, 270, or -90 (counterclockwise)
- **Text editing** uses overlay method (more reliable) or simple replacement (limited)
- **Cyrillic support** requires fonts like DejaVuSans or Liberation (auto-detected)

## Limitations

- PDF text replacement is limited due to format complexity (encoding, positioning, fonts)
- For complex text editing, consider: extract → edit → regenerate PDF
- Scanned PDFs require OCR for text extraction (not included)

## Contributing

Found a bug or have a feature request? Please report it on the OpenClaw community forums or GitHub.

## License

MIT License - feel free to modify and distribute.

## Author

Created by @cmpdchtr

### references/libraries.md

# PDF Libraries Reference

This file provides quick reference for the Python libraries used in pdf-tools skill.

## pdfplumber

**Installation:** `pip3 install pdfplumber`

**Best for:** Text extraction, table extraction, page layout analysis

**Key features:**
- Extract text with precise positioning
- Extract tables automatically
- Get page dimensions and metadata
- Access visual elements (lines, rectangles, curves)

**Basic usage:**
```python
import pdfplumber

with pdfplumber.open('file.pdf') as pdf:
    # Get total pages
    total_pages = len(pdf.pages)
    
    # Extract text from a page
    page = pdf.pages[0]
    text = page.extract_text()
    
    # Extract tables
    tables = page.extract_tables()
    
    # Get page dimensions
    width = page.width
    height = page.height
```

## PyPDF2

**Installation:** `pip3 install PyPDF2`

**Best for:** PDF manipulation (merge, split, rotate, watermark)

**Key features:**
- Merge multiple PDFs
- Split PDFs into separate files
- Rotate pages
- Add watermarks
- Encrypt/decrypt PDFs

**Basic usage:**
```python
from PyPDF2 import PdfReader, PdfWriter, PdfMerger

# Reading
reader = PdfReader('input.pdf')
pages = reader.pages
metadata = reader.metadata

# Writing
writer = PdfWriter()
writer.add_page(reader.pages[0])
with open('output.pdf', 'wb') as f:
    writer.write(f)

# Merging
merger = PdfMerger()
merger.append('file1.pdf')
merger.append('file2.pdf')
merger.write('merged.pdf')
merger.close()

# Rotating
page = reader.pages[0]
page.rotate(90)  # clockwise 90 degrees
```

## ReportLab (optional, for creating PDFs from scratch)

**Installation:** `pip3 install reportlab`

**Best for:** Generating new PDFs programmatically

**Basic usage:**
```python
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

c = canvas.Canvas("output.pdf", pagesize=letter)
c.drawString(100, 750, "Hello World")
c.save()
```

## Common Patterns

### Extract text from specific pages
```python
import pdfplumber

with pdfplumber.open('document.pdf') as pdf:
    for page_num in [0, 2, 4]:  # 0-indexed
        page = pdf.pages[page_num]
        text = page.extract_text()
        print(f"Page {page_num + 1}:\n{text}")
```

### Merge PDFs with page ranges
```python
from PyPDF2 import PdfMerger

merger = PdfMerger()
merger.append('file1.pdf', pages=(0, 3))  # First 3 pages
merger.append('file2.pdf')  # All pages
merger.write('output.pdf')
merger.close()
```

### Extract and save all pages as separate PDFs
```python
from PyPDF2 import PdfReader, PdfWriter

reader = PdfReader('input.pdf')
for i, page in enumerate(reader.pages):
    writer = PdfWriter()
    writer.add_page(page)
    with open(f'page_{i+1}.pdf', 'wb') as f:
        writer.write(f)
```

## Text Editing

### Add text overlay to a page
```python
from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from io import BytesIO

# Create overlay
packet = BytesIO()
can = canvas.Canvas(packet, pagesize=letter)
can.setFont("Helvetica", 12)
can.drawString(100, 700, "New Text Here")
can.save()

# Merge with existing PDF
packet.seek(0)
overlay = PdfReader(packet)

reader = PdfReader('input.pdf')
writer = PdfWriter()

page = reader.pages[0]
page.merge_page(overlay.pages[0])
writer.add_page(page)

with open('output.pdf', 'wb') as f:
    writer.write(f)
```

### Simple text replacement (limited)
```python
# Note: PDF format is complex, this works for simple cases only
with open('input.pdf', 'rb') as f:
    pdf_data = f.read()

# Replace at byte level
modified = pdf_data.replace(b'Old Text', b'New Text')

with open('output.pdf', 'wb') as f:
    f.write(modified)
```

**Important:** Direct text replacement in PDFs is unreliable due to PDF format complexity (text encoding, positioning, fonts). For reliable editing:
1. Extract text → Edit → Regenerate PDF, or
2. Use overlay method to add new text on top


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cmpdchtr",
  "slug": "pdf-tools",
  "displayName": "PDF Tools",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770373530803,
    "commit": "https://github.com/openclaw/skills/commit/c609718cf7584c3eb8b2ddf9183658dea8251bef"
  },
  "history": []
}
```

### scripts/edit_text.py

```python
#!/usr/bin/env python3
"""Edit text in PDF files by replacing content."""

import sys
import argparse
from pathlib import Path

try:
    from PyPDF2 import PdfReader, PdfWriter
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import letter
    from io import BytesIO
except ImportError as e:
    print(f"Error: Missing dependency. Run: pip3 install PyPDF2 reportlab", file=sys.stderr)
    sys.exit(1)


def overlay_text(pdf_path, output_path, page_num, text, x, y, font_size=12):
    """
    Add/overlay text on a PDF page.
    
    Args:
        pdf_path: Path to input PDF
        output_path: Path to output PDF
        page_num: Page number (1-indexed)
        text: Text to add
        x: X coordinate (from left)
        y: Y coordinate (from bottom)
        font_size: Font size
    """
    pdf_path = Path(pdf_path)
    
    if not pdf_path.exists():
        print(f"Error: File not found: {pdf_path}", file=sys.stderr)
        sys.exit(1)
    
    reader = PdfReader(str(pdf_path))
    writer = PdfWriter()
    
    total_pages = len(reader.pages)
    
    if not (1 <= page_num <= total_pages):
        print(f"Error: Invalid page number {page_num}. PDF has {total_pages} pages.", file=sys.stderr)
        sys.exit(1)
    
    # Create overlay with text
    packet = BytesIO()
    can = canvas.Canvas(packet, pagesize=letter)
    can.setFont("Helvetica", font_size)
    can.drawString(x, y, text)
    can.save()
    
    packet.seek(0)
    overlay_pdf = PdfReader(packet)
    
    # Merge pages
    for i in range(total_pages):
        page = reader.pages[i]
        
        # Add overlay to target page
        if i == page_num - 1:
            page.merge_page(overlay_pdf.pages[0])
        
        writer.add_page(page)
    
    with open(output_path, 'wb') as f:
        writer.write(f)
    
    print(f"Text added to page {page_num}")
    print(f"Output saved to: {output_path}")


def replace_text_simple(pdf_path, output_path, find_text, replace_text):
    """
    Simple text replacement in PDF metadata and content streams.
    Note: This is basic and may not work for all PDFs due to PDF complexity.
    
    Args:
        pdf_path: Path to input PDF
        output_path: Path to output PDF
        find_text: Text to find
        replace_text: Text to replace with
    """
    pdf_path = Path(pdf_path)
    
    if not pdf_path.exists():
        print(f"Error: File not found: {pdf_path}", file=sys.stderr)
        sys.exit(1)
    
    print("⚠️  Warning: PDF text replacement is limited due to PDF format complexity.")
    print("   This works best for simple text in metadata.")
    print("   For complex editing, consider extracting text, editing, and regenerating PDF.\n")
    
    # Read PDF
    with open(pdf_path, 'rb') as f:
        pdf_data = f.read()
    
    # Simple byte-level replacement (limited)
    find_bytes = find_text.encode('utf-8')
    replace_bytes = replace_text.encode('utf-8')
    
    modified_data = pdf_data.replace(find_bytes, replace_bytes)
    
    # Write output
    with open(output_path, 'wb') as f:
        f.write(modified_data)
    
    if pdf_data != modified_data:
        print(f"✓ Text replacement attempted")
        print(f"  Found and replaced: '{find_text}' → '{replace_text}'")
    else:
        print(f"✗ Text not found: '{find_text}'")
    
    print(f"Output saved to: {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description='Edit text in PDF files',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Add text overlay on page 1
  %(prog)s input.pdf -o output.pdf --overlay "New Text" --page 1 --x 100 --y 700
  
  # Replace text (limited)
  %(prog)s input.pdf -o output.pdf --replace "Old" "New"
        """
    )
    
    parser.add_argument('pdf', help='Path to input PDF')
    parser.add_argument('-o', '--output', required=True, help='Output PDF file path')
    
    # Overlay mode
    parser.add_argument('--overlay', type=str, help='Text to overlay on page')
    parser.add_argument('--page', type=int, help='Page number for overlay (1-indexed)')
    parser.add_argument('--x', type=float, default=100, help='X coordinate (default: 100)')
    parser.add_argument('--y', type=float, default=700, help='Y coordinate (default: 700)')
    parser.add_argument('--font-size', type=int, default=12, help='Font size (default: 12)')
    
    # Replace mode
    parser.add_argument('--replace', nargs=2, metavar=('FIND', 'REPLACE'),
                       help='Replace text: --replace "old" "new"')
    
    args = parser.parse_args()
    
    # Validate mode selection
    if args.overlay and args.replace:
        print("Error: Cannot use --overlay and --replace together. Choose one.", file=sys.stderr)
        sys.exit(1)
    
    if not args.overlay and not args.replace:
        print("Error: Must specify either --overlay or --replace", file=sys.stderr)
        parser.print_help()
        sys.exit(1)
    
    # Overlay mode
    if args.overlay:
        if not args.page:
            print("Error: --page required for overlay mode", file=sys.stderr)
            sys.exit(1)
        
        overlay_text(args.pdf, args.output, args.page, args.overlay, 
                    args.x, args.y, args.font_size)
    
    # Replace mode
    elif args.replace:
        find_text, replace_text = args.replace
        replace_text_simple(args.pdf, args.output, find_text, replace_text)


if __name__ == '__main__':
    main()
```

### scripts/extract_text.py

```python
#!/usr/bin/env python3
"""Extract text from PDF files with page-by-page or full extraction."""

import sys
import argparse
from pathlib import Path

try:
    import pdfplumber
except ImportError:
    print("Error: pdfplumber not installed. Run: pip3 install pdfplumber", file=sys.stderr)
    sys.exit(1)


def extract_text(pdf_path, pages=None, output=None):
    """
    Extract text from PDF.
    
    Args:
        pdf_path: Path to PDF file
        pages: List of page numbers (1-indexed) or None for all pages
        output: Output file path or None for stdout
    """
    pdf_path = Path(pdf_path)
    
    if not pdf_path.exists():
        print(f"Error: File not found: {pdf_path}", file=sys.stderr)
        sys.exit(1)
    
    result = []
    
    with pdfplumber.open(pdf_path) as pdf:
        total_pages = len(pdf.pages)
        
        if pages:
            page_nums = [p - 1 for p in pages if 0 < p <= total_pages]  # Convert to 0-indexed
        else:
            page_nums = range(total_pages)
        
        for page_num in page_nums:
            page = pdf.pages[page_num]
            text = page.extract_text()
            
            if text:
                result.append(f"=== Page {page_num + 1} ===\n{text}\n")
    
    output_text = "\n".join(result)
    
    if output:
        Path(output).write_text(output_text, encoding='utf-8')
        print(f"Text extracted to: {output}")
    else:
        print(output_text)


def main():
    parser = argparse.ArgumentParser(description='Extract text from PDF files')
    parser.add_argument('pdf', help='Path to PDF file')
    parser.add_argument('-p', '--pages', type=int, nargs='+', 
                       help='Specific pages to extract (1-indexed, e.g., -p 1 3 5)')
    parser.add_argument('-o', '--output', help='Output file path (default: stdout)')
    
    args = parser.parse_args()
    
    extract_text(args.pdf, args.pages, args.output)


if __name__ == '__main__':
    main()
```

### scripts/merge_pdfs.py

```python
#!/usr/bin/env python3
"""Merge multiple PDF files into one."""

import sys
import argparse
from pathlib import Path

try:
    from PyPDF2 import PdfMerger
except ImportError:
    print("Error: PyPDF2 not installed. Run: pip3 install PyPDF2", file=sys.stderr)
    sys.exit(1)


def merge_pdfs(pdf_files, output_path):
    """
    Merge multiple PDFs into one.
    
    Args:
        pdf_files: List of PDF file paths to merge
        output_path: Output PDF file path
    """
    merger = PdfMerger()
    
    for pdf_file in pdf_files:
        pdf_path = Path(pdf_file)
        if not pdf_path.exists():
            print(f"Warning: File not found, skipping: {pdf_file}", file=sys.stderr)
            continue
        
        merger.append(str(pdf_path))
        print(f"Added: {pdf_file}")
    
    output_path = Path(output_path)
    merger.write(str(output_path))
    merger.close()
    
    print(f"\nMerged PDF saved to: {output_path}")


def main():
    parser = argparse.ArgumentParser(description='Merge multiple PDF files')
    parser.add_argument('pdfs', nargs='+', help='PDF files to merge')
    parser.add_argument('-o', '--output', required=True, help='Output PDF file path')
    
    args = parser.parse_args()
    merge_pdfs(args.pdfs, args.output)


if __name__ == '__main__':
    main()
```

### scripts/pdf_info.py

```python
#!/usr/bin/env python3
"""Get metadata and structure information from PDF files."""

import sys
import json
import argparse
from pathlib import Path

try:
    import pdfplumber
except ImportError:
    print("Error: pdfplumber not installed. Run: pip3 install pdfplumber", file=sys.stderr)
    sys.exit(1)


def get_pdf_info(pdf_path, format='text'):
    """
    Get PDF metadata and structure info.
    
    Args:
        pdf_path: Path to PDF file
        format: Output format ('text' or 'json')
    """
    pdf_path = Path(pdf_path)
    
    if not pdf_path.exists():
        print(f"Error: File not found: {pdf_path}", file=sys.stderr)
        sys.exit(1)
    
    with pdfplumber.open(pdf_path) as pdf:
        info = {
            'file': str(pdf_path),
            'pages': len(pdf.pages),
            'metadata': pdf.metadata or {},
        }
        
        # Add page sizes
        page_sizes = []
        for i, page in enumerate(pdf.pages, 1):
            page_sizes.append({
                'page': i,
                'width': page.width,
                'height': page.height,
            })
        info['page_sizes'] = page_sizes
        
        if format == 'json':
            print(json.dumps(info, indent=2, ensure_ascii=False))
        else:
            print(f"File: {info['file']}")
            print(f"Pages: {info['pages']}")
            print("\nMetadata:")
            for key, value in info['metadata'].items():
                print(f"  {key}: {value}")
            print("\nPage Sizes:")
            for ps in page_sizes:
                print(f"  Page {ps['page']}: {ps['width']:.1f} x {ps['height']:.1f} pt")


def main():
    parser = argparse.ArgumentParser(description='Get PDF metadata and structure info')
    parser.add_argument('pdf', help='Path to PDF file')
    parser.add_argument('-f', '--format', choices=['text', 'json'], default='text',
                       help='Output format (default: text)')
    
    args = parser.parse_args()
    get_pdf_info(args.pdf, args.format)


if __name__ == '__main__':
    main()
```

### scripts/rotate_pdf.py

```python
#!/usr/bin/env python3
"""Rotate pages in a PDF file."""

import sys
import argparse
from pathlib import Path

try:
    from PyPDF2 import PdfReader, PdfWriter
except ImportError:
    print("Error: PyPDF2 not installed. Run: pip3 install PyPDF2", file=sys.stderr)
    sys.exit(1)


def rotate_pdf(pdf_path, output_path, rotation=90, pages=None):
    """
    Rotate PDF pages.
    
    Args:
        pdf_path: Path to input PDF
        output_path: Path to output PDF
        rotation: Rotation angle (90, 180, 270, or -90)
        pages: List of page numbers (1-indexed) or None for all pages
    """
    pdf_path = Path(pdf_path)
    
    if not pdf_path.exists():
        print(f"Error: File not found: {pdf_path}", file=sys.stderr)
        sys.exit(1)
    
    if rotation not in [90, 180, 270, -90]:
        print(f"Error: Invalid rotation angle: {rotation}. Use 90, 180, 270, or -90", file=sys.stderr)
        sys.exit(1)
    
    reader = PdfReader(str(pdf_path))
    writer = PdfWriter()
    
    total_pages = len(reader.pages)
    
    if pages:
        pages_to_rotate = set(p - 1 for p in pages if 0 < p <= total_pages)  # Convert to 0-indexed
    else:
        pages_to_rotate = set(range(total_pages))
    
    for i in range(total_pages):
        page = reader.pages[i]
        
        if i in pages_to_rotate:
            page.rotate(rotation)
        
        writer.add_page(page)
    
    with open(output_path, 'wb') as f:
        writer.write(f)
    
    print(f"Rotated PDF saved to: {output_path}")
    if pages:
        print(f"Rotated pages: {sorted([p+1 for p in pages_to_rotate])}")
    else:
        print("Rotated all pages")


def main():
    parser = argparse.ArgumentParser(description='Rotate pages in a PDF')
    parser.add_argument('pdf', help='Path to input PDF')
    parser.add_argument('-o', '--output', required=True, help='Output PDF file path')
    parser.add_argument('-r', '--rotation', type=int, default=90, 
                       choices=[90, 180, 270, -90],
                       help='Rotation angle (default: 90)')
    parser.add_argument('-p', '--pages', type=int, nargs='+',
                       help='Specific pages to rotate (1-indexed, e.g., -p 1 3 5)')
    
    args = parser.parse_args()
    rotate_pdf(args.pdf, args.output, args.rotation, args.pages)


if __name__ == '__main__':
    main()
```

### scripts/split_pdf.py

```python
#!/usr/bin/env python3
"""Split PDF into separate files by page or page ranges."""

import sys
import argparse
from pathlib import Path

try:
    from PyPDF2 import PdfReader, PdfWriter
except ImportError:
    print("Error: PyPDF2 not installed. Run: pip3 install PyPDF2", file=sys.stderr)
    sys.exit(1)


def split_pdf(pdf_path, output_dir, mode='pages', ranges=None):
    """
    Split PDF into separate files.
    
    Args:
        pdf_path: Path to input PDF
        output_dir: Directory for output files
        mode: 'pages' (one file per page) or 'ranges' (custom ranges)
        ranges: List of page ranges [(start, end), ...] for mode='ranges' (1-indexed, inclusive)
    """
    pdf_path = Path(pdf_path)
    output_dir = Path(output_dir)
    
    if not pdf_path.exists():
        print(f"Error: File not found: {pdf_path}", file=sys.stderr)
        sys.exit(1)
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    reader = PdfReader(str(pdf_path))
    total_pages = len(reader.pages)
    
    base_name = pdf_path.stem
    
    if mode == 'pages':
        # Split into individual pages
        for i in range(total_pages):
            writer = PdfWriter()
            writer.add_page(reader.pages[i])
            
            output_path = output_dir / f"{base_name}_page_{i+1}.pdf"
            with open(output_path, 'wb') as f:
                writer.write(f)
            
            print(f"Created: {output_path}")
    
    elif mode == 'ranges' and ranges:
        # Split by custom ranges
        for idx, (start, end) in enumerate(ranges, 1):
            writer = PdfWriter()
            
            # Convert to 0-indexed and clamp to valid range
            start_idx = max(0, start - 1)
            end_idx = min(total_pages, end)
            
            for i in range(start_idx, end_idx):
                writer.add_page(reader.pages[i])
            
            output_path = output_dir / f"{base_name}_part_{idx}_pages_{start}-{end}.pdf"
            with open(output_path, 'wb') as f:
                writer.write(f)
            
            print(f"Created: {output_path} (pages {start}-{end})")
    
    print(f"\nAll files saved to: {output_dir}")


def main():
    parser = argparse.ArgumentParser(description='Split PDF into separate files')
    parser.add_argument('pdf', help='Path to input PDF')
    parser.add_argument('-o', '--output-dir', required=True, help='Output directory')
    parser.add_argument('-m', '--mode', choices=['pages', 'ranges'], default='pages',
                       help='Split mode: pages (one per page) or ranges (custom)')
    parser.add_argument('-r', '--ranges', type=str,
                       help='Page ranges for mode=ranges (e.g., "1-3,5-7,10-12")')
    
    args = parser.parse_args()
    
    ranges = None
    if args.mode == 'ranges':
        if not args.ranges:
            print("Error: --ranges required for mode=ranges", file=sys.stderr)
            sys.exit(1)
        
        # Parse ranges like "1-3,5-7,10-12"
        ranges = []
        for r in args.ranges.split(','):
            start, end = map(int, r.strip().split('-'))
            ranges.append((start, end))
    
    split_pdf(args.pdf, args.output_dir, args.mode, ranges)


if __name__ == '__main__':
    main()
```

