---
name: azure-doc-ocr
description: |
  Extract text and structured data from documents using Azure Document Intelligence (formerly Form Recognizer).
  Supports OCR for PDFs, images, scanned documents, handwritten text, CJK languages, tables, forms, invoices,
  receipts, ID documents, business cards, and tax forms. Uses the REST API v4.0 (2024-11-30) with prebuilt
  models for various document types.

  Triggers: OCR, text extraction, Azure Document Intelligence, PDF OCR, image OCR, scanned documents,
  handwriting recognition, CJK text extraction, table extraction, invoice processing, receipt scanning,
  ID document recognition, document parsing, form extraction, Azure Form Recognizer
---

# Azure Document Intelligence OCR

Extract text and structured data from documents using Azure Document Intelligence REST API.

## Quick Start

### 1. Environment Setup

Set your Azure Document Intelligence credentials:

```bash
export AZURE_DOC_INTEL_ENDPOINT="https://your-resource.cognitiveservices.azure.com"
export AZURE_DOC_INTEL_KEY="your-api-key"
```

### 2. Single File OCR

```bash
# Basic text extraction from PDF
python scripts/ocr_extract.py document.pdf

# Extract with layout (tables, structure)
python scripts/ocr_extract.py document.pdf --model prebuilt-layout --format markdown

# Process invoice
python scripts/ocr_extract.py invoice.pdf --model prebuilt-invoice --format json

# OCR from URL
python scripts/ocr_extract.py --url "https://example.com/document.pdf"

# Save output to file
python scripts/ocr_extract.py document.pdf --output result.txt

# Extract specific pages
python scripts/ocr_extract.py document.pdf --pages 1-3,5
```

### 3. Batch Processing

```bash
# Process all documents in a folder
python scripts/batch_ocr.py ./documents/

# Custom output directory and format
python scripts/batch_ocr.py ./documents/ --output-dir ./extracted/ --format markdown

# Use layout model with 8 workers
python scripts/batch_ocr.py ./documents/ --model prebuilt-layout --workers 8

# Filter specific extensions
python scripts/batch_ocr.py ./documents/ --ext .pdf,.png
```

## Model Selection Guide

| Document Type | Recommended Model | Use Case |
|---------------|-------------------|----------|
| General text | `prebuilt-read` | Pure text extraction, any document |
| Structured docs | `prebuilt-layout` | Tables, forms, paragraphs, figures |
| Invoices | `prebuilt-invoice` | Vendor info, line items, totals |
| Receipts | `prebuilt-receipt` | Merchant, items, totals, dates |
| IDs/Passports | `prebuilt-idDocument` | Identity documents |
| Business cards | `prebuilt-businessCard` | Contact information |
| W-2 forms | `prebuilt-tax.us.w2` | US tax documents |
| Insurance cards | `prebuilt-healthInsuranceCard.us` | Health insurance info |

See [references/models.md](references/models.md) for detailed model documentation.

## Supported Input Formats

- **PDF**: `.pdf` (including scanned PDFs)
- **Images**: `.png`, `.jpg`, `.jpeg`, `.tiff`, `.bmp`
- **URLs**: Direct links to documents

## Output Formats

- **text**: Plain text concatenation of all extracted content
- **markdown**: Structured output with headers and tables (best with layout model)
- **json**: Raw API response with full extraction details

## Features

- **Handwriting Recognition**: Extracts handwritten text alongside printed text
- **CJK Support**: Full support for Chinese, Japanese, Korean characters
- **Table Extraction**: Preserves table structure (use layout model)
- **Multi-page Processing**: Handles documents with multiple pages
- **Concurrent Processing**: Batch script supports parallel processing
- **URL Input**: Process documents directly from URLs

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `AZURE_DOC_INTEL_ENDPOINT` | Yes | Azure Document Intelligence endpoint URL |
| `AZURE_DOC_INTEL_KEY` | Yes | API subscription key |

## Error Handling

- Invalid credentials: Check endpoint URL and API key
- Unsupported format: Ensure file extension matches supported types
- Timeout: Large documents may need longer processing (max 300s)
- Rate limiting: Reduce concurrent workers for batch processing

## Examples

### Extract text from scanned PDF

```bash
python scripts/ocr_extract.py scanned_contract.pdf --model prebuilt-read
```

### Process invoices with structured output

```bash
python scripts/ocr_extract.py invoice.pdf --model prebuilt-invoice --format json --output invoice_data.json
```

### Batch process with layout analysis

```bash
python scripts/batch_ocr.py ./reports/ --model prebuilt-layout --format markdown --workers 4
```

### Extract specific pages from large document

```bash
python scripts/ocr_extract.py large_doc.pdf --pages 1,3-5,10 --format text
```

## [Additional Markdown]

### references/models.md

# Azure Document Intelligence Prebuilt Models

Reference guide for Azure Document Intelligence prebuilt models (API v4.0, 2024-11-30).

## Model Overview

| Model ID | Purpose | Best For |
|----------|---------|----------|
| `prebuilt-read` | General OCR | Pure text extraction from any document |
| `prebuilt-layout` | Document structure | Tables, forms, paragraphs, figures |
| `prebuilt-invoice` | Invoice processing | Vendor info, line items, totals |
| `prebuilt-receipt` | Receipt scanning | Merchant, items, dates, totals |
| `prebuilt-idDocument` | ID recognition | IDs, passports, driver's licenses |
| `prebuilt-businessCard` | Business cards | Contact information extraction |
| `prebuilt-tax.us.w2` | W-2 tax forms | US employee wage statements |
| `prebuilt-healthInsuranceCard.us` | Insurance cards | Health insurance information |

---

## prebuilt-read

**Description**: General-purpose OCR model optimized for extracting printed and handwritten text from documents. Supports 300+ languages including CJK (Chinese, Japanese, Korean).

**When to Use**:
- Extracting plain text from any document type
- Processing scanned documents and images
- Handwriting recognition
- Multi-language documents
- When you only need text content, not structure

**Key Extracted Fields**:
- `content`: Full extracted text
- `pages`: Per-page text and metadata
- `paragraphs`: Text blocks with bounding regions
- `words`: Individual words with confidence scores
- `lines`: Text lines with spans

**Supported Formats**: PDF, JPEG, PNG, BMP, TIFF, HEIF

**Example**:
```bash
python scripts/ocr_extract.py document.pdf --model prebuilt-read
```

---

## prebuilt-layout

**Description**: Extracts text along with document structure including tables, selection marks, paragraphs, and figures. Ideal for structured documents where layout matters.

**When to Use**:
- Documents with tables or forms
- Structured reports and papers
- Documents with checkboxes or selection marks
- When you need to preserve document structure
- Forms with labeled fields

**Key Extracted Fields**:
- `content`: Full extracted text
- `tables`: Table structure with cells, rows, columns
- `paragraphs`: Structured paragraph blocks
- `selectionMarks`: Checkboxes, radio buttons
- `figures`: Detected figures with captions
- `sections`: Document sections with hierarchy

**Supported Formats**: PDF, JPEG, PNG, BMP, TIFF, HEIF

**Example**:
```bash
python scripts/ocr_extract.py report.pdf --model prebuilt-layout --format markdown
```

---

## prebuilt-invoice

**Description**: Specialized model for extracting key information from invoices. Automatically identifies vendor details, line items, totals, and payment information.

**When to Use**:
- Processing vendor invoices
- Accounts payable automation
- Invoice data entry automation
- Financial document processing

**Key Extracted Fields**:
- `VendorName`: Vendor/supplier name
- `VendorAddress`: Vendor address
- `CustomerName`: Customer/bill-to name
- `CustomerAddress`: Customer address
- `InvoiceId`: Invoice number
- `InvoiceDate`: Invoice date
- `DueDate`: Payment due date
- `PurchaseOrder`: PO number
- `Items`: Line items (description, quantity, unit price, amount)
- `SubTotal`: Subtotal before tax
- `TotalTax`: Tax amount
- `InvoiceTotal`: Total amount due
- `AmountDue`: Amount due
- `PaymentTerm`: Payment terms
- `BillingAddress`: Billing address
- `ShippingAddress`: Shipping address

**Supported Formats**: PDF, JPEG, PNG, BMP, TIFF

**Example**:
```bash
python scripts/ocr_extract.py invoice.pdf --model prebuilt-invoice --format json
```

---

## prebuilt-receipt

**Description**: Extracts key information from sales receipts. Optimized for point-of-sale receipts from retail stores, restaurants, and services.

**When to Use**:
- Expense report automation
- Receipt digitization
- Retail transaction processing
- Restaurant receipt processing

**Key Extracted Fields**:
- `MerchantName`: Store/merchant name
- `MerchantAddress`: Store address
- `MerchantPhoneNumber`: Store phone
- `TransactionDate`: Purchase date
- `TransactionTime`: Purchase time
- `Items`: Purchased items (name, quantity, price)
- `Subtotal`: Subtotal before tax
- `Tax`: Tax amount
- `Tip`: Tip amount (if applicable)
- `Total`: Total amount
- `PaymentMethod`: Payment method used

**Supported Formats**: PDF, JPEG, PNG, BMP, TIFF

**Example**:
```bash
python scripts/ocr_extract.py receipt.jpg --model prebuilt-receipt --format json
```

---

## prebuilt-idDocument

**Description**: Extracts information from identity documents including passports, driver's licenses, and national ID cards from various countries.

**When to Use**:
- Identity verification workflows
- KYC (Know Your Customer) processes
- Customer onboarding
- Document verification

**Key Extracted Fields**:
- `FirstName`: Given name
- `LastName`: Surname
- `DocumentNumber`: ID/passport number
- `DateOfBirth`: Birth date
- `DateOfExpiration`: Expiration date
- `Sex`: Gender
- `Address`: Address (driver's license)
- `CountryRegion`: Issuing country
- `Region`: State/province
- `DocumentType`: Type of ID document
- `Nationality`: Nationality (passports)
- `PlaceOfBirth`: Birth place (passports)
- `MachineReadableZone`: MRZ data (passports)

**Supported Document Types**:
- US Driver's License
- International Passports
- US State IDs
- Social Security Cards
- Residence Permits
- National IDs (various countries)

**Supported Formats**: PDF, JPEG, PNG, BMP, TIFF

**Example**:
```bash
python scripts/ocr_extract.py passport.jpg --model prebuilt-idDocument --format json
```

---

## prebuilt-businessCard

**Description**: Extracts contact information from business cards. Supports cards in various layouts and languages.

**When to Use**:
- CRM data entry
- Contact management
- Networking event follow-up
- Lead capture digitization

**Key Extracted Fields**:
- `ContactNames`: Names on card (first, last)
- `CompanyNames`: Company/organization
- `JobTitles`: Job title/position
- `Departments`: Department name
- `Emails`: Email addresses
- `Phones`: Phone numbers (work, mobile, fax)
- `Addresses`: Physical addresses
- `Websites`: Website URLs

**Supported Formats**: JPEG, PNG, BMP, TIFF

**Example**:
```bash
python scripts/ocr_extract.py card.jpg --model prebuilt-businessCard --format json
```

---

## prebuilt-tax.us.w2

**Description**: Specialized model for extracting information from US W-2 tax forms (Wage and Tax Statement).

**When to Use**:
- Tax preparation software
- Payroll verification
- Financial services automation
- Tax document processing

**Key Extracted Fields**:
- `Employee`: Employee SSN, name, address
- `Employer`: EIN, name, address
- `WagesTipsOtherCompensation`: Box 1 - wages
- `FederalIncomeTaxWithheld`: Box 2 - federal tax
- `SocialSecurityWages`: Box 3
- `SocialSecurityTaxWithheld`: Box 4
- `MedicareWagesAndTips`: Box 5
- `MedicareTaxWithheld`: Box 6
- `SocialSecurityTips`: Box 7
- `AllocatedTips`: Box 8
- `DependentCareBenefits`: Box 10
- `NonQualifiedPlans`: Box 11
- `StateTaxInfo`: State wages and tax
- `LocalTaxInfo`: Local wages and tax
- `TaxYear`: Tax year

**Supported Formats**: PDF, JPEG, PNG, BMP, TIFF

**Example**:
```bash
python scripts/ocr_extract.py w2_form.pdf --model prebuilt-tax.us.w2 --format json
```

---

## prebuilt-healthInsuranceCard.us

**Description**: Extracts information from US health insurance cards including member details and coverage information.

**When to Use**:
- Healthcare patient intake
- Insurance verification
- Medical billing automation
- Eligibility checks

**Key Extracted Fields**:
- `Insurer`: Insurance company name
- `MemberId`: Member ID number
- `MemberName`: Member name
- `GroupNumber`: Group number
- `PlanName`: Plan name
- `PlanType`: Type of plan (HMO, PPO, etc.)
- `DateOfBirth`: Member's date of birth
- `EffectiveDate`: Coverage start date
- `Copays`: Copay information
- `Prescriptions`: Prescription coverage
- `ServiceNumbers`: Customer service phone numbers

**Supported Formats**: JPEG, PNG, BMP, TIFF

**Example**:
```bash
python scripts/ocr_extract.py insurance_card.jpg --model prebuilt-healthInsuranceCard.us --format json
```

---

## Model Selection Decision Tree

```
Need to extract text from a document?
│
├─ Just need plain text? → prebuilt-read
│
├─ Need tables or structure? → prebuilt-layout
│
├─ Is it a specific document type?
│   │
│   ├─ Invoice → prebuilt-invoice
│   ├─ Receipt → prebuilt-receipt
│   ├─ ID/Passport → prebuilt-idDocument
│   ├─ Business card → prebuilt-businessCard
│   ├─ W-2 tax form → prebuilt-tax.us.w2
│   └─ Insurance card → prebuilt-healthInsuranceCard.us
│
└─ Unknown/general document
    ├─ Has tables/forms → prebuilt-layout
    └─ Text only → prebuilt-read
```

## Performance Notes

- **prebuilt-read**: Fastest, best for high-volume text extraction
- **prebuilt-layout**: Slightly slower due to structure analysis
- **Specialized models**: Optimized for their document types, may be slower on large batches

## Supported Languages

- **prebuilt-read/layout**: 300+ languages including all CJK languages
- **Specialized models**: Primarily English, with varying support for other languages

## API Limits

- Max file size: 500 MB (PDF), 50 MB (images)
- Max pages: 2000 pages per document
- Max images in PDF: 2000 images
- Minimum resolution: 50x50 pixels
- Maximum resolution: 10000x10000 pixels


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "li-hongmin",
  "slug": "azure-doc-ocr",
  "displayName": "Azure Document OCR",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771748409580,
    "commit": "https://github.com/openclaw/skills/commit/0c11a418760d549cf93fdc1f541b2e7e22d1fe0b"
  },
  "history": []
}
```

### scripts/batch_ocr.py

```python
#!/usr/bin/env python3
"""
Batch OCR processing for a folder of documents.

Processes multiple documents in parallel using Azure Document Intelligence
via the ocr_extract.py script.
"""

import argparse
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path


DEFAULT_EXTENSIONS = {".pdf", ".png", ".jpg", ".jpeg", ".tiff", ".tif", ".bmp"}


def get_script_path():
    """Get path to ocr_extract.py script."""
    script_dir = Path(__file__).parent
    return script_dir / "ocr_extract.py"


def find_documents(input_dir, extensions):
    """
    Find all documents with matching extensions in directory.

    Args:
        input_dir: Directory to search
        extensions: Set of file extensions to match

    Returns:
        List of Path objects
    """
    documents = []
    input_path = Path(input_dir)

    for ext in extensions:
        documents.extend(input_path.glob(f"*{ext}"))
        documents.extend(input_path.glob(f"*{ext.upper()}"))

    return sorted(set(documents))


def process_file(file_path, output_dir, model, output_format, script_path):
    """
    Process a single file using ocr_extract.py.

    Args:
        file_path: Path to input file
        output_dir: Directory for output files
        model: Model ID to use
        output_format: Output format (text/markdown/json)
        script_path: Path to ocr_extract.py

    Returns:
        Tuple of (file_path, success, error_message)
    """
    ext_map = {"text": ".txt", "markdown": ".md", "json": ".json"}
    output_ext = ext_map.get(output_format, ".txt")
    output_file = output_dir / (file_path.stem + output_ext)

    cmd = [
        sys.executable,
        str(script_path),
        str(file_path),
        "--model", model,
        "--format", output_format,
        "--output", str(output_file)
    ]

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=360
        )

        if result.returncode == 0:
            return (file_path, True, None)
        else:
            error_msg = result.stderr.strip() or result.stdout.strip() or "Unknown error"
            return (file_path, False, error_msg)

    except subprocess.TimeoutExpired:
        return (file_path, False, "Processing timeout (360s)")
    except Exception as e:
        return (file_path, False, str(e))


def main():
    parser = argparse.ArgumentParser(
        description="Batch OCR processing for a folder of documents"
    )
    parser.add_argument(
        "input_dir",
        help="Directory containing documents to process"
    )
    parser.add_argument(
        "--output-dir",
        help="Output directory (default: input_dir/ocr_output)"
    )
    parser.add_argument(
        "--model",
        default="prebuilt-read",
        help="Model ID (default: prebuilt-read)"
    )
    parser.add_argument(
        "--format",
        choices=["text", "markdown", "json"],
        default="text",
        help="Output format (default: text)"
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=4,
        help="Number of parallel workers (default: 4)"
    )
    parser.add_argument(
        "--ext",
        default=".pdf,.png,.jpg,.jpeg,.tiff,.bmp",
        help="Comma-separated list of extensions (default: .pdf,.png,.jpg,.jpeg,.tiff,.bmp)"
    )

    args = parser.parse_args()

    # Validate input directory
    input_path = Path(args.input_dir)
    if not input_path.is_dir():
        print(f"Error: Input directory not found: {args.input_dir}", file=sys.stderr)
        sys.exit(1)

    # Set up output directory
    if args.output_dir:
        output_path = Path(args.output_dir)
    else:
        output_path = input_path / "ocr_output"

    output_path.mkdir(parents=True, exist_ok=True)

    # Parse extensions
    extensions = set(ext.strip().lower() for ext in args.ext.split(","))
    extensions = {ext if ext.startswith(".") else f".{ext}" for ext in extensions}

    # Get script path
    script_path = get_script_path()
    if not script_path.is_file():
        print(f"Error: ocr_extract.py not found at {script_path}", file=sys.stderr)
        sys.exit(1)

    # Find documents
    documents = find_documents(input_path, extensions)

    if not documents:
        print(f"No documents found in {input_path} with extensions: {', '.join(extensions)}")
        sys.exit(0)

    print(f"Found {len(documents)} document(s) to process")
    print(f"Output directory: {output_path}")
    print(f"Model: {args.model}")
    print(f"Format: {args.format}")
    print(f"Workers: {args.workers}")
    print("-" * 50)

    # Process files
    results = []
    completed = 0

    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = {
            executor.submit(
                process_file,
                doc,
                output_path,
                args.model,
                args.format,
                script_path
            ): doc
            for doc in documents
        }

        for future in as_completed(futures):
            completed += 1
            file_path, success, error = future.result()
            results.append((file_path, success, error))

            status = "✓" if success else "✗"
            print(f"[{completed}/{len(documents)}] {status} {file_path.name}")

            if error:
                print(f"    Error: {error}")

    # Summary
    print("-" * 50)
    succeeded = sum(1 for _, success, _ in results if success)
    failed = sum(1 for _, success, _ in results if not success)

    print(f"Total:     {len(documents)}")
    print(f"Succeeded: {succeeded}")
    print(f"Failed:    {failed}")

    if failed > 0:
        print("\nFailed files:")
        for file_path, success, error in results:
            if not success:
                print(f"  - {file_path.name}: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/ocr_extract.py

```python
#!/usr/bin/env python3
"""
Single file OCR using Azure Document Intelligence REST API v4.0.

Extract text and structured data from PDFs and images using Azure's
Document Intelligence service with various prebuilt models.
"""

import argparse
import json
import os
import sys
import time
from pathlib import Path

import requests


CONTENT_TYPES = {
    ".pdf": "application/pdf",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".tiff": "image/tiff",
    ".tif": "image/tiff",
    ".bmp": "image/bmp",
}

API_VERSION = "2024-11-30"
MAX_POLL_TIME = 300
POLL_INTERVAL = 2


def get_credentials():
    """Get Azure Document Intelligence credentials from environment."""
    endpoint = os.environ.get("AZURE_DOC_INTEL_ENDPOINT")
    key = os.environ.get("AZURE_DOC_INTEL_KEY")

    if not endpoint:
        print("Error: AZURE_DOC_INTEL_ENDPOINT environment variable not set", file=sys.stderr)
        sys.exit(1)
    if not key:
        print("Error: AZURE_DOC_INTEL_KEY environment variable not set", file=sys.stderr)
        sys.exit(1)

    return endpoint.rstrip("/"), key


def analyze_document(endpoint, key, model, file_path=None, url=None, pages=None):
    """
    Submit document for analysis and return operation location.

    Args:
        endpoint: Azure Document Intelligence endpoint
        key: API subscription key
        model: Model ID (e.g., prebuilt-read)
        file_path: Path to local file (optional if url provided)
        url: URL to document (optional if file_path provided)
        pages: Page selection string (e.g., "1-3,5")

    Returns:
        Operation location URL for polling
    """
    analyze_url = f"{endpoint}/documentintelligence/documentModels/{model}:analyze"
    params = {"api-version": API_VERSION}

    if pages:
        params["pages"] = pages

    headers = {"Ocp-Apim-Subscription-Key": key}

    if url:
        headers["Content-Type"] = "application/json"
        body = {"urlSource": url}
        response = requests.post(analyze_url, params=params, headers=headers, json=body)
    else:
        ext = Path(file_path).suffix.lower()
        content_type = CONTENT_TYPES.get(ext)
        if not content_type:
            print(f"Error: Unsupported file extension '{ext}'", file=sys.stderr)
            print(f"Supported: {', '.join(CONTENT_TYPES.keys())}", file=sys.stderr)
            sys.exit(1)

        headers["Content-Type"] = content_type
        with open(file_path, "rb") as f:
            body = f.read()
        response = requests.post(analyze_url, params=params, headers=headers, data=body)

    if response.status_code != 202:
        print(f"Error: Failed to submit document (HTTP {response.status_code})", file=sys.stderr)
        try:
            error_detail = response.json()
            print(f"Details: {json.dumps(error_detail, indent=2)}", file=sys.stderr)
        except Exception:
            print(f"Response: {response.text}", file=sys.stderr)
        sys.exit(1)

    operation_location = response.headers.get("Operation-Location")
    if not operation_location:
        print("Error: No Operation-Location header in response", file=sys.stderr)
        sys.exit(1)

    return operation_location


def poll_result(operation_location, key):
    """
    Poll for analysis result until completed or timeout.

    Args:
        operation_location: URL to poll for results
        key: API subscription key

    Returns:
        Analysis result JSON
    """
    headers = {"Ocp-Apim-Subscription-Key": key}
    start_time = time.time()

    while True:
        elapsed = time.time() - start_time
        if elapsed > MAX_POLL_TIME:
            print(f"Error: Polling timeout after {MAX_POLL_TIME} seconds", file=sys.stderr)
            sys.exit(1)

        response = requests.get(operation_location, headers=headers)

        if response.status_code != 200:
            print(f"Error: Failed to poll status (HTTP {response.status_code})", file=sys.stderr)
            print(f"Response: {response.text}", file=sys.stderr)
            sys.exit(1)

        result = response.json()
        status = result.get("status")

        if status == "succeeded":
            return result
        elif status == "failed":
            error = result.get("error", {})
            print(f"Error: Analysis failed", file=sys.stderr)
            print(f"Code: {error.get('code')}", file=sys.stderr)
            print(f"Message: {error.get('message')}", file=sys.stderr)
            sys.exit(1)
        elif status in ("notStarted", "running"):
            time.sleep(POLL_INTERVAL)
        else:
            print(f"Error: Unknown status '{status}'", file=sys.stderr)
            sys.exit(1)


def format_text(result):
    """Extract plain text from analysis result."""
    analyze_result = result.get("analyzeResult", {})
    content = analyze_result.get("content", "")
    return content


def format_markdown(result):
    """Format result as markdown with structure."""
    analyze_result = result.get("analyzeResult", {})
    output_parts = []

    # Add content
    content = analyze_result.get("content", "")
    if content:
        output_parts.append(content)

    # Add tables if present
    tables = analyze_result.get("tables", [])
    for i, table in enumerate(tables):
        output_parts.append(f"\n\n## Table {i + 1}\n")
        rows = {}
        for cell in table.get("cells", []):
            row_idx = cell.get("rowIndex", 0)
            col_idx = cell.get("columnIndex", 0)
            text = cell.get("content", "")
            if row_idx not in rows:
                rows[row_idx] = {}
            rows[row_idx][col_idx] = text

        if rows:
            col_count = max(max(cols.keys()) + 1 for cols in rows.values()) if rows else 0
            for row_idx in sorted(rows.keys()):
                row_cells = [rows[row_idx].get(c, "") for c in range(col_count)]
                output_parts.append("| " + " | ".join(row_cells) + " |")
                if row_idx == 0:
                    output_parts.append("|" + "|".join(["---"] * col_count) + "|")

    return "\n".join(output_parts)


def format_json(result):
    """Return raw JSON result."""
    return json.dumps(result, indent=2, ensure_ascii=False)


def main():
    parser = argparse.ArgumentParser(
        description="Extract text from documents using Azure Document Intelligence"
    )
    parser.add_argument(
        "file_path",
        nargs="?",
        help="Path to document file (PDF or image)"
    )
    parser.add_argument(
        "--url",
        help="URL to document (use instead of file_path)"
    )
    parser.add_argument(
        "--model",
        default="prebuilt-read",
        help="Model ID (default: prebuilt-read)"
    )
    parser.add_argument(
        "--format",
        choices=["text", "markdown", "json"],
        default="text",
        help="Output format (default: text)"
    )
    parser.add_argument(
        "--output",
        "-o",
        help="Output file path (default: stdout)"
    )
    parser.add_argument(
        "--pages",
        help="Page selection (e.g., '1-3,5,7-10')"
    )

    args = parser.parse_args()

    if not args.file_path and not args.url:
        parser.error("Either file_path or --url must be provided")

    if args.file_path and args.url:
        parser.error("Cannot specify both file_path and --url")

    if args.file_path and not os.path.isfile(args.file_path):
        print(f"Error: File not found: {args.file_path}", file=sys.stderr)
        sys.exit(1)

    endpoint, key = get_credentials()

    # Submit for analysis
    operation_location = analyze_document(
        endpoint, key, args.model,
        file_path=args.file_path,
        url=args.url,
        pages=args.pages
    )

    # Poll for result
    result = poll_result(operation_location, key)

    # Format output
    if args.format == "text":
        output = format_text(result)
    elif args.format == "markdown":
        output = format_markdown(result)
    else:
        output = format_json(result)

    # Write output
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"Output written to: {args.output}", file=sys.stderr)
    else:
        print(output)


if __name__ == "__main__":
    main()
```

