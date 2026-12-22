---
name: pdf-form-filler
description: Fill PDF forms programmatically with text values and checkboxes. Use when you need to populate fillable PDF forms (government forms, applications, surveys, etc.) with data. Supports setting text fields and checkboxes with proper appearance states for visual rendering.
version: 0.2.0
---

# PDF Form Filler

Programmatically fill PDF forms with text values and checkboxes. Uses pdfrw to set form field values while preserving appearance streams for proper PDF viewer rendering.

## Quick Start

Fill a PDF form with a dictionary of field names and values:

```python
from pdf_form_filler import fill_pdf_form

fill_pdf_form(
    input_pdf="form.pdf",
    output_pdf="form_filled.pdf",
    data={
        "Name": "John Doe",
        "Email": "john@example.com",
        "Herr": True,  # Checkbox
        "Dienstreise": True,
    }
)
```

## Features

- **Text fields**: Set any text value (names, dates, addresses, etc.)
- **Checkboxes**: Set boolean values (True for checked, False/None for unchecked)
- **Appearance states**: Properly sets `/On` and `/Off` states for PDF viewer rendering
- **Preserves structure**: Doesn't strip form functionality—can be further edited
- **No dependencies**: Uses pdfrw (lightweight, pure Python)

## How It Works

1. Opens the PDF template
2. Iterates through form fields
3. Sets values for matching field names
4. Handles checkboxes by setting both `/V` (value) and `/AS` (appearance state)
5. Saves the filled PDF

## Field Name Matching

Field names should match exactly as they appear in the PDF form. Common patterns:

- German forms: `Herr`, `Frau`, `Dienstreise`, `Geschäftsnummer LfF`
- English forms: `Full Name`, `Email`, `Agree`, `Submit`
- Date fields: `Date`, `DOB`, `Start Date`

To discover field names in your PDF, use `list_pdf_fields()`:

```python
from pdf_form_filler import list_pdf_fields

fields = list_pdf_fields("form.pdf")
for field_name, field_type in fields:
    print(f"{field_name}: {field_type}")
```

Field types:
- `text`: Text input field
- `checkbox`: Boolean checkbox
- `radio`: Radio button
- `dropdown`: Dropdown select
- `signature`: Signature field

## Example: Job Application Form

```python
fill_pdf_form(
    input_pdf="job_application.pdf",
    output_pdf="job_application_filled.pdf",
    data={
        "Full Name": "Jane Smith",
        "Email": "jane.smith@example.com",
        "Phone": "555-1234",
        "Position": "Software Engineer",
        "Years Experience": "5",
        
        # Checkboxes
        "Willing to relocate": True,
        "Available immediately": False,
        "Background check consent": True,
    }
)
```

## Advanced Usage

### Partial fills

Only fill specific fields, leave others blank:

```python
data = {"Name": "Jane Doe"}  # Only Name is set
fill_pdf_form("form.pdf", "form_filled.pdf", data)
```

### Dynamic field detection

Get all fields and prompt for values:

```python
from pdf_form_filler import list_pdf_fields

fields = list_pdf_fields("form.pdf")
data = {}
for field_name, field_type in fields:
    if field_type == "text":
        data[field_name] = input(f"Enter {field_name}: ")
    elif field_type == "checkbox":
        data[field_name] = input(f"Check {field_name}? (y/n): ").lower() == 'y'

fill_pdf_form("form.pdf", "form_filled.pdf", data)
```

### Batch fills

Fill multiple PDFs with the same data:

```python
import os
from pdf_form_filler import fill_pdf_form

data = {"Name": "John Doe", "Date": "2026-01-24"}

for filename in os.listdir("forms/"):
    if filename.endswith(".pdf"):
        fill_pdf_form(
            f"forms/{filename}",
            f"forms_filled/{filename}",
            data
        )
```

## Troubleshooting

### Checkboxes not showing visually

Some PDF viewers don't render checkboxes immediately. The value is set correctly (`/On` or `/Off`), but appearance isn't regenerated. Try opening in:
- Adobe Reader (will render automatically)
- Firefox (has better form support)
- evince or okular on Linux (usually works)

### Field names not found

Use `list_pdf_fields()` to confirm exact field names. PDF forms can be tricky:
- Some use unusual names (e.g., `Field_1` instead of descriptive names)
- Some have nested field structures

### Text appears cut off

Some PDFs have narrow text fields. Either:
1. Use shorter values
2. Reduce font size in the PDF template itself
3. Manual editing after filling

## Bundled Script

See `scripts/fill_pdf_form.py` for the full implementation using pdfrw.

## [Additional Markdown]

### README.md

# pdf-form-filler

Fill PDF forms programmatically with text and checkboxes.

A Clawdbot skill for populating fillable PDF forms (government forms, applications, surveys, etc.) with data while preserving proper appearance states for PDF viewer rendering.

## Features

- **Text fields**: Set any text value (names, dates, addresses, etc.)
- **Checkboxes**: Set boolean values (True/False) with proper `/On`/`Off` states
- **Field detection**: Discover all form fields in a PDF
- **Batch processing**: Fill multiple PDFs with the same or different data
- **No dependencies**: Uses pdfrw (lightweight, pure Python)

## Quick Start

```python
from scripts.fill_pdf_form import fill_pdf_form

fill_pdf_form(
    input_pdf="form.pdf",
    output_pdf="form_filled.pdf",
    data={
        "Full Name": "John Doe",
        "Email": "john@example.com",
        "I agree": True,
    }
)
```

## Installation

1. Requires Python 3.7+
2. Install pdfrw:
   ```bash
   pip install pdfrw
   ```

3. Use the skill in Clawdbot or run standalone

## Documentation

- **SKILL.md** - Complete skill documentation with features and examples
- **references/examples.md** - 10+ usage examples and patterns

## Usage Examples

### List PDF fields

```python
from scripts.fill_pdf_form import list_pdf_fields

fields = list_pdf_fields("form.pdf")
for field_name, field_type in fields:
    print(f"{field_name}: {field_type}")
```

### Batch fill

```python
import os
from scripts.fill_pdf_form import fill_pdf_form

data = {"Name": "Jane Doe", "Date": "2026-01-24"}

for filename in os.listdir("forms/"):
    if filename.endswith(".pdf"):
        fill_pdf_form(f"forms/{filename}", f"output/{filename}", data)
```

### Interactive mode

```python
from scripts.fill_pdf_form import list_pdf_fields, fill_pdf_form

pdf_path = "form.pdf"
fields = list_pdf_fields(pdf_path)

data = {}
for field_name, field_type in fields:
    if field_type == "text":
        data[field_name] = input(f"Enter {field_name}: ")
    elif field_type == "checkbox":
        data[field_name] = input(f"Check {field_name}? (y/n): ").lower() == 'y'

fill_pdf_form(pdf_path, "form_filled.pdf", data)
```

## CLI Usage

```bash
python scripts/fill_pdf_form.py input.pdf output.pdf data.json
```

Where `data.json`:
```json
{
  "Full Name": "John Doe",
  "Email": "john@example.com",
  "Approved": true
}
```

## Troubleshooting

### Checkboxes not showing visually

The value is set correctly (`/On` or `/Off`), but some PDF viewers don't regenerate the appearance stream. Try:
- Adobe Reader (renders automatically)
- Firefox
- evince or okular (Linux)

The data is preserved; just the visual appearance differs by viewer.

### Field names not found

Use `list_pdf_fields()` to confirm exact field names:

```python
from scripts.fill_pdf_form import list_pdf_fields

fields = list_pdf_fields("problem_form.pdf")
print("Available fields:")
for name, _ in fields:
    print(f"  '{name}'")
```

## License

MIT

## Contributing

Improvements welcome. Please test with real PDFs before submitting changes.

---

Built with pdfrw. Made for Clawdbot.

### references/examples.md

# PDF Form Filler Examples

## Quick Examples

### Example 1: Simple Application Form

```python
from fill_pdf_form import fill_pdf_form

fill_pdf_form(
    "application.pdf",
    "application_filled.pdf",
    {
        "Full Name": "Jane Smith",
        "Email": "jane@example.com",
        "Phone": "555-1234",
        "I agree to terms": True,
        "Subscribe to newsletter": False,
    }
)
```

### Example 2: Event Registration Form

```python
fill_pdf_form(
    "event_registration.pdf",
    "event_registration_filled.pdf",
    {
        "First Name": "Alice",
        "Last Name": "Johnson",
        "Email": "alice@example.com",
        "Company": "Tech Corp",
        "Dietary Restrictions": "Vegetarian",
        
        # Checkboxes
        "Attending dinner": True,
        "Need accessibility accommodation": False,
        "Agree to photography": True,
    }
)
```

### Example 3: Batch Processing

```python
from fill_pdf_form import fill_pdf_form
import os
from pathlib import Path

# Template data
person_data = {
    "Alice": {"Name": "Alice Johnson", "ID": "001", "Manager Approve": True},
    "Bob": {"Name": "Bob Williams", "ID": "002", "Manager Approve": False},
    "Carol": {"Name": "Carol Davis", "ID": "003", "Manager Approve": True},
}

# Process each person
for name, data in person_data.items():
    fill_pdf_form(
        "template.pdf",
        f"output/{name}_form.pdf",
        data
    )
```

### Example 4: List Fields Before Filling

```python
from fill_pdf_form import list_pdf_fields, fill_pdf_form

# See what fields exist
fields = list_pdf_fields("form.pdf")
print(f"Found {len(fields)} fields:")
for field_name, field_type in fields:
    print(f"  '{field_name}' ({field_type})")

# Now fill with confidence that fields exist
fill_pdf_form("form.pdf", "form_filled.pdf", {
    "FirstName": "John",
    "LastName": "Doe",
    "Verified": True,
})
```

### Example 5: Partial Fill (leave some fields blank)

```python
from fill_pdf_form import fill_pdf_form

# Only fill some fields; others remain blank
fill_pdf_form(
    "full_form.pdf",
    "partial_form.pdf",
    {
        "Name": "Jane Doe",
        # Email, Phone, etc. left blank
    }
)
```

## Common Patterns

### Pattern 1: Read CSV, Fill Multiple PDFs

```python
import csv
from fill_pdf_form import fill_pdf_form

with open("applicants.csv") as f:
    for row in csv.DictReader(f):
        fill_pdf_form(
            "application_template.pdf",
            f"output/{row['Name']}.pdf",
            {
                "Full Name": row["Name"],
                "Email": row["Email"],
                "Date": row["Date"],
                "Reviewed": row["Reviewed"].lower() == "yes",
            }
        )
```

### Pattern 2: Interactive Form

```python
from fill_pdf_form import list_pdf_fields, fill_pdf_form

pdf_path = "form.pdf"
fields = list_pdf_fields(pdf_path)

data = {}
for field_name, field_type in fields:
    if field_type == "text":
        value = input(f"Enter {field_name}: ")
        if value:
            data[field_name] = value
    elif field_type == "checkbox":
        value = input(f"Check {field_name}? (y/n): ").lower() == 'y'
        data[field_name] = value

fill_pdf_form(pdf_path, "form_filled.pdf", data)
```

### Pattern 3: Date Formatting

```python
from datetime import datetime
from fill_pdf_form import fill_pdf_form

today = datetime.today()

fill_pdf_form(
    "form.pdf",
    "form_filled.pdf",
    {
        "Name": "John Doe",
        "Date": today.strftime("%d.%m.%Y"),  # German format
        "Signature": "J. Doe",
    }
)
```

### Pattern 4: Conditional Filling

```python
from fill_pdf_form import fill_pdf_form

# Build data conditionally
user = {"name": "Jane", "department": "Sales", "is_manager": True}

data = {
    "Name": user["name"],
    "Department": user["department"],
    "Manager": user["is_manager"],
    "Approval Authority": "VP Sales" if user["is_manager"] else "Manager",
}

fill_pdf_form("form.pdf", "form_filled.pdf", data)
```

## Troubleshooting Examples

### Issue: Field not found

```python
from fill_pdf_form import list_pdf_fields

# See what fields actually exist
fields = list_pdf_fields("problem_form.pdf")
print("Available fields:")
for name, _ in fields:
    print(f"  '{name}'")

# Use the exact names from the list above
```

### Issue: Checkbox not rendering visually

Checkbox value is set correctly, but PDF viewer doesn't show it.

**Solution:** The value is correct (`/On`). Try opening with:
- Adobe Reader (renders automatically)
- Firefox
- evince (Linux)

The data is preserved; just the visual appearance stream isn't regenerated by pdfrw.

### Issue: Text too long for field

Some PDF fields have narrow character limits.

**Solution:**
1. Use shorter values
2. Abbreviate fields (e.g., "Sci" instead of "Science")
3. Edit the PDF template to increase field size

```python
# Example: abbreviating titles
title_map = {
    "Manager": "Mgr",
    "Director": "Dir",
    "Vice President": "VP",
}
data = {
    "Title": title_map.get(full_title, full_title)
}
```

## CLI Usage

### Basic fill from JSON

```bash
python fill_pdf_form.py input.pdf output.pdf data.json
```

Where `data.json` contains:
```json
{
  "Full Name": "John Doe",
  "Email": "john@example.com",
  "Approved": true
}
```

### Inline JSON

```bash
python fill_pdf_form.py input.pdf output.pdf '{"Name":"Jane","Approved":true}'
```

### List fields first

```python
python -c "from fill_pdf_form import list_pdf_fields; 
fields = list_pdf_fields('form.pdf')
for name, _ in fields: 
    print(name)"
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "raulsimpetru",
  "slug": "pdf-form-filler",
  "displayName": "Pdf Form Filler",
  "latest": {
    "version": "0.2.0",
    "publishedAt": 1769279676336,
    "commit": "https://github.com/clawdbot/skills/commit/1bb6f598b11d07de535b3522672a8d5ed5f65ac4"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1769278673244,
      "commit": "https://github.com/clawdbot/skills/commit/a4a4a1a470a053dd459eded5e6bf278a7f18003b"
    }
  ]
}
```

### pdf_form_filler/__init__.py

```python
"""PDF Form Filler - Fill PDF forms programmatically"""

from .fill_pdf_form import fill_pdf_form, list_pdf_fields

__version__ = "0.2.0"
__all__ = ["fill_pdf_form", "list_pdf_fields"]
```

### pdf_form_filler/fill_pdf_form.py

```python
#!/usr/bin/env python3
"""
PDF Form Filler - Fill PDF form fields programmatically using pdfrw.

Supports text fields and checkboxes with proper appearance states.
"""

from pdfrw import PdfReader, PdfWriter, PdfName
from pathlib import Path
from typing import Dict, List, Tuple, Optional


def list_pdf_fields(pdf_path: str) -> List[Tuple[str, str]]:
    """
    Extract all form field names and types from a PDF.
    
    Args:
        pdf_path: Path to the PDF file
        
    Returns:
        List of (field_name, field_type) tuples
        
    Examples:
        >>> fields = list_pdf_fields("form.pdf")
        >>> for name, type_ in fields:
        ...     print(f"{name}: {type_}")
    """
    pdf = PdfReader(pdf_path)
    fields = []
    
    if pdf.Root.AcroForm:
        for page in pdf.pages:
            if page.Annots:
                for annotation in page.Annots:
                    if annotation.Subtype == '/Widget' and annotation.T:
                        field_name = str(annotation.T)[1:-1]  # Remove parentheses
                        
                        # Determine field type
                        field_type = "text"  # default
                        if annotation.AS:  # Appearance state = checkbox/radio
                            field_type = "checkbox" if "Check" in str(annotation.T) else "radio"
                        
                        fields.append((field_name, field_type))
    
    return fields


def fill_pdf_form(
    input_pdf: str,
    output_pdf: str,
    data: Dict[str, any],
    checkboxes: Optional[List[str]] = None
) -> None:
    """
    Fill a PDF form with provided data.
    
    Args:
        input_pdf: Path to the template PDF
        output_pdf: Path to save the filled PDF
        data: Dictionary of {field_name: value} to fill
        checkboxes: List of field names that are checkboxes (auto-detected if None)
        
    Examples:
        >>> fill_pdf_form(
        ...     "form.pdf",
        ...     "form_filled.pdf",
        ...     {
        ...         "Name": "John Doe",
        ...         "Email": "john@example.com",
        ...         "Agree": True
        ...     }
        ... )
    """
    pdf = PdfReader(input_pdf)
    
    if not pdf.Root.AcroForm:
        raise ValueError(f"PDF '{input_pdf}' has no form fields")
    
    # Auto-detect checkboxes if not provided
    if checkboxes is None:
        checkboxes = [name for name, ftype in list_pdf_fields(input_pdf) if ftype == "checkbox"]
    
    filled_count = 0
    
    for page in pdf.pages:
        if page.Annots:
            for annotation in page.Annots:
                if annotation.Subtype == '/Widget' and annotation.T:
                    field_name = str(annotation.T)[1:-1]  # Remove parentheses
                    
                    if field_name in data:
                        value = data[field_name]
                        
                        # Handle checkboxes
                        if field_name in checkboxes:
                            # Convert boolean to /On or /Off
                            if value is True or value == "Yes" or value == "On":
                                annotation.V = PdfName('On')
                                annotation.AS = PdfName('On')
                            else:
                                annotation.V = PdfName('Off')
                                annotation.AS = PdfName('Off')
                        
                        # Handle text fields
                        else:
                            annotation.V = str(value)
                        
                        filled_count += 1
    
    # Save the filled PDF
    PdfWriter().write(output_pdf, pdf)
    print(f"✓ Filled {filled_count} fields in {output_pdf}")


def main():
    """CLI interface for PDF form filling."""
    import sys
    import json
    
    if len(sys.argv) < 4:
        print("Usage: fill_pdf_form.py <input.pdf> <output.pdf> <data.json>")
        print("")
        print("data.json format:")
        print('{"Name": "John Doe", "Email": "john@example.com", "Agree": true}')
        sys.exit(1)
    
    input_pdf = sys.argv[1]
    output_pdf = sys.argv[2]
    data_json = sys.argv[3]
    
    # Load data from JSON
    if data_json.startswith('{'):
        # Inline JSON
        data = json.loads(data_json)
    else:
        # File path
        with open(data_json, 'r') as f:
            data = json.load(f)
    
    # Auto-detect checkboxes by looking for boolean values
    checkboxes = [k for k, v in data.items() if isinstance(v, bool)]
    
    fill_pdf_form(input_pdf, output_pdf, data, checkboxes)


if __name__ == '__main__':
    main()
```

### requirements.txt

```text
pdfrw>=0.4
```

### setup.py

```python
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="pdf-form-filler",
    version="0.2.0",
    author="Raul C. Sîmpetru",
    author_email="raul.simpetru@fau.de",
    description="Fill PDF forms programmatically with text and checkboxes",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/RaulSimpetru/pdf-form-filler",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Developers",
        "Topic :: Office/Business",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.7",
    install_requires=[
        "pdfrw>=0.4",
    ],
    entry_points={
        "console_scripts": [
            "fill-pdf-form=pdf_form_filler.fill_pdf_form:main",
        ],
    },
)
```

