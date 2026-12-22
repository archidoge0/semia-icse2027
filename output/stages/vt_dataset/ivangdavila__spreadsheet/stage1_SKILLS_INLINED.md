---
name: Spreadsheet
slug: spreadsheet
version: 1.0.0
description: Read, write, and analyze tabular data with schema memory, format preservation, and multi-platform support.
metadata: {"clawdbot":{"emoji":"📊","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User needs spreadsheet operations: reading data, writing cells, analyzing tables, generating reports, or tracking structured information across Google Sheets, Excel, or CSV files.

## Architecture

Memory lives in `~/spreadsheet/`. See `memory-template.md` for setup.

```
~/spreadsheet/
  memory.md           # Preferences, recent sheets, format rules
  projects/           # Per-project schemas and configs
    {name}.md         # Sheet IDs, columns, formulas
  templates/          # Reusable structures
  exports/            # Generated files
```

## Quick Reference

| Topic | File |
|-------|------|
| Memory setup | `memory-template.md` |
| Google Sheets API | `google-sheets.md` |
| Excel operations | `excel.md` |
| CSV handling | `csv.md` |

## Scope

This skill ONLY:
- Reads/writes spreadsheets user explicitly requests
- Stores schemas and preferences in `~/spreadsheet/`
- Processes files user provides

This skill NEVER:
- Accesses sheets without user request
- Stores passwords, API keys, or sensitive financial data
- Modifies files outside `~/spreadsheet/` or user paths

## Data Storage

All data stored in `~/spreadsheet/`. Create on first use:
```bash
mkdir -p ~/spreadsheet/{projects,templates,exports}
```

## Self-Modification

This skill NEVER modifies its own SKILL.md.
All user data stored in `~/spreadsheet/` only.

## Core Rules

### 1. Schema First
On first access to any sheet:
1. Document columns (name, type, sample)
2. Save to `projects/{name}.md`
3. Reference schema in future ops

### 2. Format Preservation
| Situation | Action |
|-----------|--------|
| Updating cells | Preserve existing format |
| Writing numbers | Match user's locale (1,000.00 vs 1.000,00) |
| Writing dates | Use user's preferred format |
| Writing formulas | Never overwrite unless asked |

### 3. Large Data Strategy
| Row Count | Approach |
|-----------|----------|
| <1000 | Load fully |
| 1000-10000 | Sample + targeted queries |
| >10000 | Paginate, warn before loading |

### 4. Integration Priority
1. **Google Sheets** - if API configured
2. **Excel (.xlsx)** - local files, use openpyxl
3. **CSV** - universal fallback

### 5. Memory Updates
| Event | Action |
|-------|--------|
| New sheet accessed | Add ID + schema to memory |
| User corrects format | Save preference |
| Column renamed | Update project schema |

## Common Traps

- **Truncating without warning** - Always confirm before loading >1000 rows
- **Losing formulas** - Use `data_only=False` in openpyxl, read formulas separately
- **Schema drift** - Re-verify if last access >7 days
- **Rate limits** - Batch Google Sheets requests, max 100/100s
- **Encoding** - Default UTF-8, check for BOM on European files
- **Empty cells** - Google API omits them; pandas fills with NaN

## [Additional Markdown]

### csv.md

# CSV Handling — Spreadsheet Skill

## Reading

```python
import pandas as pd

df = pd.read_csv('file.csv',
    encoding='utf-8',
    sep=',',               # or ';' for European
    parse_dates=['date'],
    nrows=1000             # limit for preview
)
```

## Writing

```python
df.to_csv('output.csv', index=False, encoding='utf-8')
```

## Common Operations

```python
# Filter
filtered = df[df['amount'] > 100]
filtered = df[df['category'].isin(['food', 'transport'])]

# Aggregate
summary = df.groupby('category')['amount'].agg(['sum', 'mean', 'count'])

# Join
merged = pd.merge(df1, df2, on='id', how='left')

# Detect issues
df.isnull().sum()      # Nulls per column
df[df.duplicated()]    # Duplicate rows
```

## Large Files

```python
# Chunked processing
for chunk in pd.read_csv('large.csv', chunksize=10000):
    process(chunk)
```

## Traps

- **Encoding** — Default UTF-8; check for BOM (`utf-8-sig`)
- **Delimiter** — European CSVs often use `;`
- **Decimal** — US: `.`, Europe: `,` — affects number parsing
- **Newlines in cells** — Quote all fields when writing
- **Large context** — Never load >10MB into LLM; summarize first

### excel.md

# Excel Operations — Spreadsheet Skill

## Libraries

| Library | Use Case |
|---------|----------|
| **openpyxl** | Read/write .xlsx (recommended) |
| **xlsxwriter** | Write-only, better formatting |
| **pandas** | Analysis + Excel I/O |

## Reading

```python
from openpyxl import load_workbook

wb = load_workbook('file.xlsx')
ws = wb.active

value = ws['A1'].value
data = [[cell.value for cell in row] for row in ws['A1:D10']]
```

## Writing

```python
from openpyxl import Workbook
from openpyxl.styles import Font

wb = Workbook()
ws = wb.active
ws['A1'] = 'Header'
ws['A1'].font = Font(bold=True)
ws.append([1, 2, 3])
wb.save('output.xlsx')
```

## Preserving Formulas

```python
# Read formula (not value)
wb = load_workbook('file.xlsx')  # data_only=False default
formula = ws['A1'].value  # Returns '=SUM(B:B)'

# TRAP: data_only=True loses formulas forever
```

## Traps

- **data_only=True** — Loads values, destroys formulas
- **Large files** — Use `read_only=True`, `write_only=True`
- **Dates** — Excel stores as floats; use datetime objects
- **Number format** — Set explicitly: `ws['B2'].number_format = '#,##0.00'`

### google-sheets.md

# Google Sheets — Spreadsheet Skill

## Authentication

```python
# Service Account (automation)
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

creds = Credentials.from_service_account_file(
    'credentials.json',
    scopes=['https://www.googleapis.com/auth/spreadsheets']
)
service = build('sheets', 'v4', credentials=creds)
```

## Common Operations

```python
# Read
result = service.spreadsheets().values().get(
    spreadsheetId=ID, range='Sheet1!A1:D10'
).execute()

# Write
service.spreadsheets().values().update(
    spreadsheetId=ID, range='Sheet1!A1',
    valueInputOption='USER_ENTERED',
    body={'values': [['A', 'B'], [1, 2]]}
).execute()

# Append
service.spreadsheets().values().append(
    spreadsheetId=ID, range='Sheet1!A:D',
    valueInputOption='USER_ENTERED',
    body={'values': [['new', 'row']]}
).execute()
```

## Best Practices

| Practice | Why |
|----------|-----|
| Batch operations | Avoid rate limits (100 req/100s) |
| `valueInputOption='USER_ENTERED'` | Parses dates, formulas |
| Cache metadata | Reduce API calls |

## Traps

- **Service account needs Editor access** — Share sheet with service email
- **Range notation** — `A:A` (col), `1:1` (row), `A1:D10` (range)
- **Empty cells** — Returned as missing, not null
- **Rate limits** — 300 write req/minute

### memory-template.md

# Memory Setup — Spreadsheet

## Initial Setup

```bash
mkdir -p ~/spreadsheet/{projects,templates,exports}
touch ~/spreadsheet/memory.md
```

## memory.md Template

```markdown
# Spreadsheet Memory

## Preferences
date_format: YYYY-MM-DD
number_locale: en-US
default_integration: google-sheets

## Recent Sheets
| Name | ID/Path | Last Access |
|------|---------|-------------|

## Auto-categorization
food: [supermarket, restaurant, cafe]
transport: [uber, gas, metro]

---
*Last: YYYY-MM-DD*
```

## projects/{name}.md Template

```markdown
# {Project} Sheets

## Main Sheet
id: 1abc...xyz
url: https://docs.google.com/spreadsheets/d/...

## Schema
| Column | Letter | Type |
|--------|--------|------|
| Date | A | date |
| Amount | B | currency |
| Category | C | enum |

## API Config
service_account: ~/credentials.json

---
*Last sync: YYYY-MM-DD*
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "spreadsheet",
  "displayName": "Spreadsheet",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771372027219,
    "commit": "https://github.com/openclaw/skills/commit/faa1617b4f626f6a3a94e71fc20df0456fc6ed71"
  },
  "history": []
}
```

