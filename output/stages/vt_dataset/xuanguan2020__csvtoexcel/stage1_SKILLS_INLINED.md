---
name: csv-to-excel
description: "Convert CSV files to professionally formatted Excel workbooks with Chinese character support, automatic formatting, and multi-sheet capabilities. Use when users need to: (1) Convert single CSV to Excel, (2) Combine multiple CSV files into one Excel with separate sheets, (3) Format CSV data with headers, borders, and auto-adjusted columns, (4) Handle Chinese or other non-ASCII characters in CSV files, or (5) Create professional Excel reports from CSV data."
---

# CSV To Excel Converter

## Overview

This skill enables conversion of CSV files to Excel format with professional formatting, proper encoding handling for Chinese characters, and support for combining multiple CSV files into a single Excel workbook with separate sheets.

## Quick Start

Use the `csv_to_excel.py` script for all conversions:

```bash
# Single CSV to Excel
python scripts/csv_to_excel.py input.csv output.xlsx

# Multiple CSVs to one Excel (each becomes a sheet)
python scripts/csv_to_excel.py file1.csv file2.csv file3.csv --output combined.xlsx

# With custom sheet names
python scripts/csv_to_excel.py sales.csv inventory.csv --output report.xlsx --sheet-names "销售数据" "库存数据"
```

## Features

### Automatic Encoding Detection
- Detects CSV encoding automatically (UTF-8, GBK, GB2312, UTF-8-SIG)
- Ensures Chinese characters display correctly in Excel
- No manual encoding specification needed

### Professional Formatting
- **Header row**: Bold white text on blue background
- **Borders**: Thin borders around all cells
- **Column widths**: Auto-adjusted based on content (handles Chinese characters properly)
- **Frozen panes**: Header row frozen for easy scrolling
- **Alignment**: Headers centered

### Multi-Sheet Support
- Combine multiple CSV files into one Excel workbook
- Each CSV becomes a separate sheet
- Custom sheet names supported
- Sheet names default to CSV filenames (max 31 characters)

## Common Usage Patterns

### Pattern 1: Single File Conversion
User says: "Convert this data.csv to Excel"

```bash
python scripts/csv_to_excel.py data.csv data.xlsx
```

### Pattern 2: Multiple Files to Multi-Sheet Excel
User says: "Combine these CSV files into one Excel, each file as a separate sheet"

```bash
python scripts/csv_to_excel.py sales_2024.csv sales_2025.csv inventory.csv --output report.xlsx
```

Result: `report.xlsx` with 3 sheets named "sales_2024", "sales_2025", "inventory"

### Pattern 3: Custom Sheet Names
User says: "Create an Excel with these CSVs and name the sheets in Chinese"

```bash
python scripts/csv_to_excel.py q1.csv q2.csv q3.csv q4.csv --output 年度报告.xlsx --sheet-names "第一季度" "第二季度" "第三季度" "第四季度"
```

### Pattern 4: Handling Chinese Content
User says: "This CSV has Chinese text and it shows as garbled characters in Excel"

The script automatically detects encoding and handles Chinese characters:
```bash
python scripts/csv_to_excel.py 中文数据.csv 输出.xlsx
```

## Technical Details

### Encoding Support
The script tries these encodings in order:
1. UTF-8
2. GBK (common for Chinese Windows)
3. GB2312 (simplified Chinese)
4. UTF-8-SIG (UTF-8 with BOM)
5. Latin1 (fallback)

### CSV Dialect Detection
- Automatically detects delimiter (comma, semicolon, tab, etc.)
- Handles quoted fields
- Works with various CSV formats

### Column Width Calculation
- Chinese characters counted as 2 width units
- ASCII characters counted as 1 width unit
- Maximum width capped at 50 for readability
- Adds 2 units padding for visual comfort

## Dependencies

The script requires `openpyxl`:

```bash
pip install openpyxl
```

## Troubleshooting

**Issue**: Chinese characters still appear garbled
- **Solution**: The CSV file may have a rare encoding. Try converting the CSV to UTF-8 first using a text editor.

**Issue**: Sheet name error
- **Solution**: Excel sheet names must be ≤31 characters. The script auto-truncates, but you can specify shorter custom names.

**Issue**: Empty sheets created
- **Solution**: Check that CSV files are not empty and are properly formatted.

**Issue**: Script not found
- **Solution**: Run the script from the skill directory or use the full path: `python .kiro/skills/csv-to-excel/scripts/csv_to_excel.py`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xuanguan2020",
  "slug": "csvtoexcel",
  "displayName": "csv to excel",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771151066098,
    "commit": "https://github.com/openclaw/skills/commit/3a73c57ce12159de0d02ce1e1da162b5e99c4195"
  },
  "history": []
}
```

### scripts/csv_to_excel.py

```python
#!/usr/bin/env python3
"""
CSV to Excel Converter with Advanced Formatting

Converts one or multiple CSV files to Excel format with proper formatting,
Chinese character support, and professional styling.

Usage:
    # Single CSV to Excel
    python csv_to_excel.py input.csv output.xlsx
    
    # Multiple CSVs to one Excel (each CSV becomes a sheet)
    python csv_to_excel.py file1.csv file2.csv file3.csv --output combined.xlsx
    
    # With custom sheet names
    python csv_to_excel.py data1.csv data2.csv --output report.xlsx --sheet-names "Sales" "Inventory"
"""

import sys
import csv
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter


def detect_csv_encoding(file_path):
    """
    Detect CSV file encoding to handle Chinese characters properly.
    Tries common encodings: UTF-8, GBK, GB2312, UTF-8-SIG.
    """
    encodings = ['utf-8', 'gbk', 'gb2312', 'utf-8-sig', 'latin1']
    
    for encoding in encodings:
        try:
            with open(file_path, 'r', encoding=encoding) as f:
                f.read()
            return encoding
        except (UnicodeDecodeError, UnicodeError):
            continue
    
    # Default to utf-8 if nothing works
    return 'utf-8'


def read_csv_with_encoding(file_path):
    """
    Read CSV file with proper encoding detection.
    Returns list of rows.
    """
    encoding = detect_csv_encoding(file_path)
    
    with open(file_path, 'r', encoding=encoding, newline='') as f:
        # Try to detect delimiter
        sample = f.read(1024)
        f.seek(0)
        
        sniffer = csv.Sniffer()
        try:
            dialect = sniffer.sniff(sample)
            reader = csv.reader(f, dialect)
        except:
            # Fallback to comma delimiter
            reader = csv.reader(f)
        
        rows = list(reader)
    
    return rows


def format_worksheet(ws, has_header=True):
    """
    Apply professional formatting to worksheet:
    - Bold header row with background color
    - Auto-adjust column widths
    - Add borders
    - Center align headers
    - Freeze header row
    """
    # Header styling
    if has_header and ws.max_row > 0:
        header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF", size=11)
        header_alignment = Alignment(horizontal="center", vertical="center")
        
        for cell in ws[1]:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = header_alignment
        
        # Freeze header row
        ws.freeze_panes = ws['A2']
    
    # Border styling
    thin_border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    
    # Apply borders to all cells
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row, min_col=1, max_col=ws.max_column):
        for cell in row:
            cell.border = thin_border
    
    # Auto-adjust column widths
    for column in ws.columns:
        max_length = 0
        column_letter = get_column_letter(column[0].column)
        
        for cell in column:
            try:
                if cell.value:
                    # Handle Chinese characters (count as 2 width units)
                    cell_value = str(cell.value)
                    length = sum(2 if ord(c) > 127 else 1 for c in cell_value)
                    max_length = max(max_length, length)
            except:
                pass
        
        # Set column width with padding
        adjusted_width = min(max_length + 2, 50)  # Cap at 50 for very long content
        ws.column_dimensions[column_letter].width = adjusted_width


def csv_to_excel(csv_files, output_file, sheet_names=None):
    """
    Convert CSV file(s) to Excel with formatting.
    
    Args:
        csv_files: List of CSV file paths
        output_file: Output Excel file path
        sheet_names: Optional list of sheet names (defaults to CSV filenames)
    """
    wb = Workbook()
    # Remove default sheet
    wb.remove(wb.active)
    
    for idx, csv_file in enumerate(csv_files):
        csv_path = Path(csv_file)
        
        if not csv_path.exists():
            print(f"⚠️  Warning: File not found: {csv_file}")
            continue
        
        # Determine sheet name
        if sheet_names and idx < len(sheet_names):
            sheet_name = sheet_names[idx]
        else:
            sheet_name = csv_path.stem
        
        # Excel sheet names have max 31 characters
        sheet_name = sheet_name[:31]
        
        # Read CSV data
        print(f"📖 Reading: {csv_file}")
        rows = read_csv_with_encoding(csv_file)
        
        if not rows:
            print(f"⚠️  Warning: Empty file: {csv_file}")
            continue
        
        # Create worksheet
        ws = wb.create_sheet(title=sheet_name)
        
        # Write data to worksheet
        for row_data in rows:
            ws.append(row_data)
        
        # Apply formatting
        format_worksheet(ws, has_header=True)
        
        print(f"✅ Added sheet: {sheet_name} ({len(rows)} rows, {len(rows[0]) if rows else 0} columns)")
    
    # Save workbook
    wb.save(output_file)
    print(f"\n🎉 Excel file created: {output_file}")


def main():
    if len(sys.argv) < 3:
        print("Usage:")
        print("  Single CSV:   python csv_to_excel.py input.csv output.xlsx")
        print("  Multiple CSVs: python csv_to_excel.py file1.csv file2.csv --output combined.xlsx")
        print("  With sheet names: python csv_to_excel.py file1.csv file2.csv --output report.xlsx --sheet-names 'Sales' 'Inventory'")
        sys.exit(1)
    
    # Parse arguments
    args = sys.argv[1:]
    csv_files = []
    output_file = None
    sheet_names = None
    
    i = 0
    while i < len(args):
        if args[i] == '--output':
            output_file = args[i + 1]
            i += 2
        elif args[i] == '--sheet-names':
            sheet_names = []
            i += 1
            while i < len(args) and not args[i].startswith('--'):
                sheet_names.append(args[i])
                i += 1
        else:
            csv_files.append(args[i])
            i += 1
    
    # Handle simple case: input.csv output.xlsx
    if len(csv_files) == 2 and output_file is None and not csv_files[1].endswith('.csv'):
        output_file = csv_files[1]
        csv_files = [csv_files[0]]
    
    if not csv_files:
        print("❌ Error: No CSV files specified")
        sys.exit(1)
    
    if not output_file:
        print("❌ Error: No output file specified")
        sys.exit(1)
    
    # Convert
    csv_to_excel(csv_files, output_file, sheet_names)


if __name__ == "__main__":
    main()
```

