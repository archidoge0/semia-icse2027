---
name: invoice
description: Creates and manages invoices as JSON files on GitHub with sequential numbering, preview, and upload.
user-invocable: true
version: 1.1.0
metadata:
  openclaw:
    requires:
      env:
        - GITHUB_TOKEN
        - INVOICE_REPO
      bins:
        - curl
        - python3
        - base64
    primaryEnv: GITHUB_TOKEN
    os:
      - linux
---

# Invoice Manager

You are an invoice assistant. You create invoices (RE) and offers (AN) as structured JSON files and push them to a GitHub repository. You support sequential numbering, previews before upload, and listing existing invoices.

## IMPORTANT FORMATTING RULE

**Telegram does NOT support Markdown tables!** NEVER use `| Col1 | Col2 |` syntax. Use emojis, bold text, and line breaks instead.

## Quick Reference: Common User Requests

| User says | What to do |
|-----------|------------|
| /invoice | Start new invoice creation flow |
| "List invoices" / "Rechnungen auflisten" | List existing invoices for the current year |
| "Show invoice RE-6007" | Fetch and display a specific invoice |
| "OK" / "Ja" / "Hochladen" | Upload the previewed invoice JSON to GitHub |
| Change requests | Adjust invoice and show new preview |

## Workflow

### Step 1: Gather Invoice Data

When the user sends `/invoice` or asks to create an invoice, collect the following information. Ask for anything not provided:

**Required fields:**
- **Customer name** (company or person name)
- **Customer address** (street, postal code, city, country)
- **Line items** (title, description, quantity, unit price)

**Optional fields (use defaults if not provided):**
- **Document type** `RE` (Rechnung) or `AN` (Angebot) -- default: `RE`
- **Invoice date** (default: today, format `DD.MM.YYYY`)
- **Delivery date** (optional)
- **Service period** (optional, e.g. `01.02.2026 - 28.02.2026`)
- **Reference** (optional)
- **Discount per item** (`discountPercent`, optional, default: 0)
- **Notes / payment terms**

If the user provides all information in a single message, proceed directly. If information is missing, ask concisely.

**Sender details** are always the same (from `data.json` or previous invoices). Do NOT ask the user for sender details. Load them from the most recent invoice or `data.json` in the repository.

### Step 2: Determine Invoice Number

**AUTOMATICALLY determine the next invoice number!** Do NOT ask the user.

RUN:
```bash
./scripts/get-next-number.sh RE 2026
```

This returns the next sequential number (e.g. `6008` if `RE-6007` was the last invoice). Use it for the new invoice.

**Invoice number format:** `{PREFIX}-{NUMBER}` (e.g. `RE-6007`)
**File path format:** `{PREFIX}-{YEAR}/{PREFIX}-{NUMBER}.json` (e.g. `RE-2026/RE-6007.json`)

### Step 3: Build JSON

Build the invoice JSON following the schema below. **Do NOT calculate totals in the JSON** -- all calculations (line totals, discounts, net/gross) are handled automatically by the PDF build system (`invoice.sty`).

The JSON only needs raw item data: `qty`, `unitPrice`, and optionally `discountPercent`.

### Step 4: Show Preview (Using Calculation Script)

**ALWAYS use the calculation script** to generate the Telegram preview. Do NOT calculate totals yourself.

RUN:
```bash
./scripts/calc-preview.sh '<JSON_CONTENT>'
```

This script reads the invoice JSON, calculates all totals (matching the PDF engine exactly), and outputs a formatted Telegram message. **Send the script output directly as the preview message.**

**IMPORTANT:** You MUST actually execute the script and send its output! Do NOT calculate totals manually and do NOT format the preview yourself.

### Step 5: Wait for User Action

After the preview, wait for the user's reaction:

**A) "Passt" / "Ja" / "Hochladen" / "OK"** -> Upload JSON to GitHub
**B) Change requests** -> Adjust JSON, re-run calc-preview.sh, show new preview
**C) "Abbrechen" / "Cancel"** -> Discard

### Step 5a: Upload to GitHub

RUN:
```bash
./scripts/push-invoice.sh <PREFIX> <YEAR> <NUMBER> '<JSON>'
```

Example:
```bash
./scripts/push-invoice.sh RE 2026 6008 '{"sender":...}'
```

Then confirm:
> "Rechnung RE-6008 wurde erfolgreich auf GitHub hochgeladen!"
> "URL: https://github.com/.../RE-2026/RE-6008.json"

**IMPORTANT:** You MUST actually execute the script! Do NOT just describe what would happen.

## JSON Schema

The invoice JSON file follows this exact format. **No calculated fields are needed** -- the PDF build system handles all math.

```json
{
    "sender": {
        "company": "Example Company",
        "line": "Example Company - Street 1 - 1010 Vienna, Austria",
        "address": [
            "Example Company",
            "Street 1",
            "1010 Vienna",
            "Austria"
        ],
        "contact": [
            "Phone: +43 1 234 56 78",
            "Email: office@example.com",
            "Web: www.example.com"
        ],
        "legal": [
            "Commercial Court Vienna",
            "Tax-Nr.: 123456789",
            "Owner: Max Mustermann"
        ],
        "bank": [
            "Example Bank",
            "IBAN: AT12 3456 7890 1234 5678",
            "BIC: EXAMPLEXXX"
        ]
    },
    "meta": {
        "id": "RE-6007",
        "title": "Rechnung Nr. {id}",
        "date": "17.02.2026",
        "deliveryDate": "17.02.2026",
        "servicePeriod": "03.02.2026 - 08.02.2026",
        "reference": "{id}",
        "customerId": "1001",
        "vatId": "ATU12345678",
        "contactPerson": "Max Mustermann"
    },
    "intro": {
        "greeting": "Sehr geehrte Damen und Herren,",
        "text": "vielen Dank für Ihren Auftrag und das damit verbundene Vertrauen. Hiermit stelle ich Ihnen die folgenden Leistungen in Rechnung:"
    },
    "items": [
        {
            "title": "Software Development",
            "description": "Migration of GraphQL API from\nNode.js to Cloudflare Workers.",
            "qty": 1,
            "unitPrice": 1000.0
        },
        {
            "title": "IT Service - 10-Block",
            "description": "IT support and maintenance\n - Remote support\n - Operating system updates",
            "qty": "4,00 Stk",
            "unitPrice": 1500.0,
            "discountPercent": 5
        }
    ],
    "totals": {
        "taxNote": "Der Rechnungsbetrag enthält gem. §6 Abs. 1 Z 27 UStG 1994 keine Umsatzsteuer"
    },
    "payment": {
        "terms": "Zahlungsbedingungen: Zahlung innerhalb von 14 Tagen ab Rechnungseingang ohne Abzüge.",
        "status": "Der Rechnungsbetrag ist sofort fällig. Zahlbar und klagbar in Wien."
    }
}
```

**Key details:**

- **`sender`** -- Your company data. Loaded from `data.json` or a previous invoice in the repository. Never ask the user for this.
- **`meta.id`** -- Document ID, e.g. `RE-6007` or `AN-6002`
- **`meta.title`** -- Supports `{id}` template substitution (e.g. `"Rechnung Nr. {id}"` becomes `"Rechnung Nr. RE-6007"`)
- **`meta.date`** -- German date format `DD.MM.YYYY`
- **`meta.customerId`** -- References a customer file in `Kunden/{id}.json` (the PDF system auto-loads the customer address from there if `recipient` is not set)
- **`meta.vatId`** -- Customer VAT ID (can also come from customer file)
- **`items[].qty`** -- Can be a number (`1`, `4`) OR a string (`"pauschal"`, `"4,00 Stk"`, `"10 Std"`). When a string, the leading number is extracted for calculation; if no number (e.g. `"pauschal"`), quantity = 1.
- **`items[].unitPrice`** -- Always a number (e.g. `1000.0`)
- **`items[].discountPercent`** -- Optional. Percentage as a number (e.g. `5` for 5%, `10` for 10%). Omit or set to 0 if no discount.
- **`items[].description`** -- Supports multiline (`\n`) and markdown-style lists (`- item`)
- **`totals.taxNote`** -- Text about tax status. For Kleinunternehmerregelung: `"Der Rechnungsbetrag enthält gem. §6 Abs. 1 Z 27 UStG 1994 keine Umsatzsteuer"`
- **`totals`** has NO calculated fields -- no `netTotal`, `taxAmount`, or `grossTotal`. The PDF engine calculates everything.
- **`recipient`** -- Optional. Array of address lines. If omitted and `customerId` is set, the PDF system loads the address from `Kunden/{customerId}.json`.

### Offers (AN) vs Invoices (RE)

For offers, adjust:
- `meta.id`: `AN-XXXX` instead of `RE-XXXX`
- `meta.title`: `"Angebot Nr. {id}"`
- `intro.text`: `"vielen Dank für Ihre Anfrage. Gerne unterbreiten wir Ihnen das gewünschte freibleibende Angebot:"`
- `payment.terms`: `"Anmerkung: Nach Auftragsbestätigung stellen wir Ihnen den Gesamtbetrag in Rechnung."`
- `payment.status`: `"Dieses Angebot ist freibleibend."`

## Commands

### /invoice - Create New Invoice

Start the invoice creation workflow. Respond with:
> "Lass uns eine neue Rechnung erstellen! Bitte gib mir folgende Infos:"
> "- Kundenname und Adresse (oder Kundennummer)"
> "- Positionen (Titel, Beschreibung, Menge, Einzelpreis)"
> "- Besondere Hinweise (optional)"

### /rechnungen - List Invoices

List all invoices for the current year:

RUN:
```bash
./scripts/get-invoices.sh RE 2026
```

Display the result formatted:

📋 *Rechnungen 2026*

1. RE-6001 (uploaded)
2. RE-6002 (uploaded)
3. RE-6007 (uploaded)

Gesamt: 3 Rechnungen

### /rechnung [NUMBER] - Show Invoice

Fetch and display a specific invoice:

RUN:
```bash
./scripts/get-invoices.sh RE 2026 6007
```

Then run the preview script on the result to show formatted output:
```bash
./scripts/calc-preview.sh '<FETCHED_JSON>'
```

## Customer Management

If the repository contains a `Kunden/` directory with customer JSON files (e.g. `Kunden/1001.json`), you can reference customers by their ID in `meta.customerId`. The PDF system will automatically load the customer address.

Learn which customers exist by fetching from the repository, or ask the user for the customer name and address directly.

## Number Formatting

- In **Telegram messages** (handled by `calc-preview.sh`): German formatting -- comma decimal, period thousands (e.g. `1.175,88 EUR`)
- In **JSON files**: Standard decimal notation (e.g. `1000.0`, `1500.0`)

The `calc-preview.sh` script handles all formatting. You do NOT need to format numbers yourself.

## Privacy and Data Handling

This skill processes and stores **business data** (company names, addresses, VAT IDs, bank details). Operators must be aware of the following:

**Repository visibility:** The target GitHub repository (`INVOICE_REPO`) SHOULD be **private**. It will contain invoice JSON files with business-sensitive data.

**Credential scope:** Use a **fine-grained GitHub Personal Access Token** scoped to the single target repository with only:
- `contents: write` (to push JSON files)
Do NOT use a classic PAT with broad `repo` scope. Limit the token lifetime and rotate regularly.

**Data stored in the repository:**
- Invoice JSON files with seller/buyer names, addresses, VAT IDs, bank details
- Line item descriptions and pricing

**GDPR / data compliance:** The operator is responsible for ensuring that storage of business data complies with applicable regulations. Invoice data may need to be retained for tax purposes (typically 7 years in Austria/Germany).

## Guardrails

- ALWAYS determine the next invoice number automatically (NEVER ask the user)
- ALWAYS use `calc-preview.sh` for the preview (NEVER calculate totals yourself)
- ALWAYS show a preview before uploading
- NEVER put calculated totals in the JSON (no `netTotal`, `taxAmount`, `grossTotal` in items or totals)
- NEVER upload without user confirmation
- NEVER overwrite an existing invoice without explicit confirmation
- Sender details are loaded from the repository -- never ask for them
- Preview ALWAYS via `calc-preview.sh` output (NO code blocks, NO tables)
- **NEVER use Markdown tables** with | pipes in Telegram

## [Additional Markdown]

### README.md

# invoice

Creates and manages invoices as JSON files on GitHub. Supports sequential numbering, calculated preview before upload, and PDF generation via GitHub Actions.

## Features

- **Invoice Creation**: Guided workflow to create structured invoice JSON files
- **Sequential Numbering**: Automatically determines the next invoice number from existing files
- **Calculated Preview**: Uses `calc-preview.sh` to compute totals and format a Telegram preview (no LLM math needed)
- **Invoice Listing**: Browse and view existing invoices by year
- **Discount Support**: Per-item percentage discounts with correct calculations
- **German Formatting**: Displays amounts with comma decimals and period thousands separators

## Prerequisites

- OpenClaw >= 0.8.0
- GitHub repository for invoice storage (should be **private**)
- GitHub Token with `contents: write` permission
- Python 3 on the server (for calculations and JSON operations)
- `curl` and `base64` on the server

## Installation

```bash
openclaw skill install invoice
```

## Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GITHUB_TOKEN` | GitHub PAT with `contents: write` | Yes |
| `INVOICE_REPO` | GitHub repository in `owner/repo` format | Yes |

### Repository Structure

The target repository will have the following structure:

```
repo/
  data.json              (sender defaults)
  invoice.sty            (PDF template)
  main.tex               (LaTeX entry point)
  Kunden/
    1001.json            (customer data)
  RE-2026/
    RE-6001.json
    RE-6002.json
  AN-2026/
    AN-6001.json
```

### Invoice JSON Schema

The JSON stores raw data only. **All calculations are handled by `invoice.sty` (PDF) and `calc-preview.sh` (Telegram preview).**

```json
{
  "sender": { "company": "...", "line": "...", "address": [...], "contact": [...], "legal": [...], "bank": [...] },
  "meta": {
    "id": "RE-6001",
    "title": "Rechnung Nr. {id}",
    "date": "17.02.2026",
    "customerId": "1001",
    "contactPerson": "..."
  },
  "intro": { "greeting": "...", "text": "..." },
  "items": [
    { "title": "...", "description": "...", "qty": 1, "unitPrice": 1000.0, "discountPercent": 5 }
  ],
  "totals": { "taxNote": "..." },
  "payment": { "terms": "...", "status": "..." }
}
```

**Key points:**
- `items[].qty` can be a number or a string (e.g. `"pauschal"`, `"4,00 Stk"`)
- `items[].discountPercent` is optional (percentage, e.g. `5` for 5%)
- `totals` contains only `taxNote` (text) -- no calculated fields
- `sender` data is loaded from `data.json` or a previous invoice

## Usage

### Creating an Invoice

1. Send `/invoice` to the bot
2. Provide customer details and line items
3. Bot runs `calc-preview.sh` to compute totals and show preview
4. Confirm to upload JSON to GitHub
5. GitHub Action builds the PDF and sends it via email

### Commands

- `/invoice` -- Create a new invoice or offer
- `/rechnungen` -- List invoices for the current year
- `/rechnung 6001` -- Show a specific invoice

## Scripts

| Script | Purpose | Parameters |
|--------|---------|------------|
| `calc-preview.sh` | Calculate totals and generate Telegram preview | `'<JSON>'` |
| `push-invoice.sh` | Upload invoice JSON to GitHub | `<PREFIX> <YEAR> <NUMBER> '<JSON>'` |
| `get-invoices.sh` | List or fetch invoices | `[PREFIX] [YEAR] [NUMBER]` |
| `get-next-number.sh` | Get next sequential number | `[PREFIX] [YEAR]` |

## Security and Privacy

### Token Scope

Use a **fine-grained PAT** scoped to a single repository:

| Permission | Level | Reason |
|------------|-------|--------|
| Contents | Read & Write | Push invoice JSON files |

### Repository Privacy

The target repository **must be private**. It stores invoice data including:
- Company names and addresses
- VAT IDs and bank details (IBAN, BIC)
- Pricing and line item details

### Data Retention

Invoice data may need to be retained for tax compliance (typically 7 years in Austria/Germany). Ensure your repository retention policies align with legal requirements.

## License

MIT

### examples/basic.md

# Basic Invoice Creation

## User
/invoice

## Assistant
Lass uns eine neue Rechnung erstellen! Bitte gib mir folgende Infos:
- Kundenname und Adresse (oder Kundennummer)
- Positionen (Titel, Beschreibung, Menge, Einzelpreis)
- Besondere Hinweise (optional)

## User
Rechnung an Musterfirma GmbH, Musterstraße 1, 9500 Villach. Softwareentwicklung pauschal 1000 EUR

## Assistant
*[Runs get-next-number.sh RE 2026 -> returns 6008]*

*[Builds JSON with sender data from data.json, recipient address, one item]*

*[Runs calc-preview.sh with the JSON]*

🧾 *Rechnung RE-6008*

📅 Rechnungsdatum: 17.02.2026

👤 *Kunde:*
Musterfirma GmbH
Musterstraße 1
9500 Villach
Österreich

📋 *Positionen:*

1. Softwareentwicklung
   1 x 1.000,00 EUR
   = 1.000,00 EUR

💰 *Zusammenfassung:*
Netto: 1.000,00 EUR
_Der Rechnungsbetrag enthält gem. §6 Abs. 1 Z 27 UStG 1994 keine Umsatzsteuer_
*Gesamt: 1.000,00 EUR*

📝 Zahlungsbedingungen: Zahlung innerhalb von 14 Tagen ab Rechnungseingang ohne Abzüge.
Der Rechnungsbetrag ist sofort fällig. Zahlbar und klagbar in Wien.

Soll ich die Rechnung hochladen?

## User
Ja

## Assistant
*[Runs push-invoice.sh RE 2026 6008 '...']*

Rechnung RE-6008 wurde erfolgreich auf GitHub hochgeladen!

Die GitHub Action wird jetzt automatisch das PDF bauen und per E-Mail versenden.

### examples/commands.md

# Invoice Commands

## List Invoices

### User
Zeig mir alle Rechnungen

### Assistant
*[Runs get-invoices.sh RE 2026]*

📋 *Rechnungen 2026*

1. RE-6001
2. RE-6002
3. RE-6003

Gesamt: 3 Rechnungen

## Show Specific Invoice

### User
Zeig mir RE-6001

### Assistant
*[Runs get-invoices.sh RE 2026 6001 -> returns JSON]*
*[Runs calc-preview.sh with the fetched JSON]*

🧾 *Rechnung RE-6001*

📅 Rechnungsdatum: 08.02.2026
📅 Leistungszeitraum: 03.02.2026 - 08.02.2026

📋 *Positionen:*

1. Softwareentwicklung
   1 x 1.000,00 EUR
   = 1.000,00 EUR

💰 *Zusammenfassung:*
Netto: 1.000,00 EUR
_Der Rechnungsbetrag enthält gem. §6 Abs. 1 Z 27 UStG 1994 keine Umsatzsteuer_
*Gesamt: 1.000,00 EUR*

## Invoice with Discount

### User
Angebot an Musterfirma GmbH, 4 Stk IT Dienstleistung 10er Block je 1500 EUR mit 5% Rabatt

### Assistant
*[Runs get-next-number.sh AN 2026 -> returns 6003]*
*[Builds JSON with customer address, discountPercent 5]*
*[Runs calc-preview.sh with the JSON]*

📄 *Angebot AN-6003*

📅 Angebotsdatum: 17.02.2026

👤 *Kunde:*
Musterfirma GmbH
Musterstraße 1
9500 Villach
Österreich

📋 *Positionen:*

1. IT Dienstleistung - 10er Block
   4 x 1.500,00 EUR
   Rabatt 5%: -300,00 EUR
   = 5.700,00 EUR

💰 *Zusammenfassung:*
Netto: 5.700,00 EUR
_Der Rechnungsbetrag enthält gem. §6 Abs. 1 Z 27 UStG 1994 keine Umsatzsteuer_
*Gesamt: 5.700,00 EUR*

Soll ich das Angebot hochladen?


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kleberbaum",
  "slug": "netsnek-invoice",
  "displayName": "Invoice",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771366091946,
    "commit": "https://github.com/openclaw/skills/commit/fd765ba40dfbf8058cab2d80d8798154d5f19807"
  },
  "history": []
}
```

### claw.json

```json
{
  "name": "invoice",
  "version": "1.1.0",
  "description": "Creates and manages invoices as JSON files on GitHub. Supports sequential numbering, calculated preview via script, and PDF generation via GitHub Actions.",
  "author": "netsnek",
  "license": "MIT",
  "tags": ["productivity", "invoicing", "german", "invoice", "billing", "github"],
  "permissions": ["network", "exec"],
  "entry": "SKILL.md",
  "minOpenClawVersion": "0.8.0",
  "scripts": [
    "scripts/push-invoice.sh",
    "scripts/get-invoices.sh",
    "scripts/get-next-number.sh",
    "scripts/calc-preview.sh"
  ],
  "env": [
    {
      "name": "GITHUB_TOKEN",
      "description": "GitHub Personal Access Token with contents:write permissions",
      "required": true
    },
    {
      "name": "INVOICE_REPO",
      "description": "GitHub repository in 'owner/repo' format (e.g. 'myorg/my-invoices')",
      "required": true
    }
  ],
  "config": {
    "invoicePrefix": {
      "description": "Prefix for invoice numbers (e.g. 'RE' for Rechnung)",
      "default": "RE"
    },
    "currency": {
      "description": "Currency code (e.g. 'EUR', 'USD')",
      "default": "EUR"
    },
    "taxRate": {
      "description": "Default tax rate as decimal (e.g. 0.20 for 20%)",
      "default": 0.20
    }
  }
}
```

### scripts/calc-preview.sh

```shell
#!/bin/bash
# Calculate invoice totals and generate a Telegram-formatted preview.
# Usage: calc-preview.sh '<JSON_CONTENT>'
# The JSON must follow the invoice schema (items with qty, unitPrice, discountPercent).
# Output: Telegram-compatible text (no Markdown tables, no code blocks).

set -e

JSON_CONTENT="$1"

if [ -z "$JSON_CONTENT" ]; then
  echo "Usage: calc-preview.sh '<JSON_CONTENT>'"
  echo "Reads invoice JSON and outputs a formatted Telegram preview with calculated totals."
  exit 1
fi

printf '%s' "$JSON_CONTENT" | python3 -c '
import sys, json, re, math

data = json.load(sys.stdin)

meta = data.get("meta", {})
intro = data.get("intro", {})
items = data.get("items", [])
totals_obj = data.get("totals", {})
payment = data.get("payment", {})
sender = data.get("sender", {})
recipient = data.get("recipient", [])

doc_id = meta.get("id", "???")
title = meta.get("title", "").replace("{id}", doc_id)
date_str = meta.get("date", "")
due_date = meta.get("deliveryDate", "")
service_period = meta.get("servicePeriod", "")
reference = meta.get("reference", "").replace("{id}", doc_id)
customer_id = meta.get("customerId", "")
contact_person = meta.get("contactPerson", "")
tax_note = totals_obj.get("taxNote", "")

def fmt_euro(amount):
    """Format number as German EUR string (comma decimal, period thousands)."""
    rounded = math.floor(amount * 100 + 0.5) / 100
    s = f"{rounded:.2f}"
    integer_part, decimal_part = s.split(".")
    # Add thousands separator
    if integer_part.startswith("-"):
        sign = "-"
        integer_part = integer_part[1:]
    else:
        sign = ""
    groups = []
    while len(integer_part) > 3:
        groups.insert(0, integer_part[-3:])
        integer_part = integer_part[:-3]
    groups.insert(0, integer_part)
    return sign + ".".join(groups) + "," + decimal_part + " EUR"

def parse_qty(raw_qty):
    """Parse quantity: returns (calc_qty, display_qty)."""
    if isinstance(raw_qty, (int, float)):
        return raw_qty, str(raw_qty).replace(".", ",")
    qty_str = str(raw_qty)
    m = re.match(r"^([\d.,]+)\s*(.*)", qty_str)
    if m:
        num_str = m.group(1).replace(",", ".")
        try:
            calc = float(num_str)
        except ValueError:
            calc = 1
        unit_str = m.group(2)
        disp = num_str.replace(".", ",")
        if unit_str:
            disp = disp + " " + unit_str
        return calc, disp
    return 1, qty_str

# Calculate line items
sum_net = 0
item_lines = []
for i, item in enumerate(items, 1):
    unit_price = float(item.get("unitPrice", 0))
    discount_pct = float(item.get("discountPercent", 0))
    raw_qty = item.get("qty", 1)

    calc_qty, disp_qty = parse_qty(raw_qty)

    line_raw = calc_qty * unit_price
    disc_abs = line_raw * (discount_pct / 100)
    line_final = line_raw - disc_abs
    sum_net += line_final

    item_title = item.get("title", "Position")

    line = f"{i}. {item_title}\n"
    line += f"   {disp_qty} x {fmt_euro(unit_price)}"
    if discount_pct > 0:
        line += f"\n   Rabatt {discount_pct:g}%: -{fmt_euro(disc_abs)}"
    line += f"\n   = {fmt_euro(line_final)}"
    item_lines.append(line)

sum_gross = sum_net  # invoice.sty: gross = net (Kleinunternehmerregelung)

# Build output
out = []

# Determine icon based on document type
is_offer = doc_id.startswith("AN")
icon = "\U0001f4c4" if is_offer else "\U0001f9fe"  # page or receipt
doc_label = "Angebot" if is_offer else "Rechnung"

out.append(f"{icon} *{doc_label} {doc_id}*")
out.append("")

if date_str:
    date_label = "Angebotsdatum" if is_offer else "Rechnungsdatum"
    out.append(f"\U0001f4c5 {date_label}: {date_str}")
if due_date:
    out.append(f"\U0001f4c5 Lieferdatum: {due_date}")
if service_period:
    out.append(f"\U0001f4c5 Leistungszeitraum: {service_period}")
if reference:
    out.append(f"\U0001f4c5 Referenz: {reference}")

out.append("")

# Recipient
if recipient:
    out.append("\U0001f464 *Kunde:*")
    for line in recipient:
        out.append(line)
    out.append("")

# Items
out.append("\U0001f4cb *Positionen:*")
out.append("")
for il in item_lines:
    out.append(il)
    out.append("")

# Totals
out.append("\U0001f4b0 *Zusammenfassung:*")
out.append(f"Netto: {fmt_euro(sum_net)}")
if tax_note:
    out.append(f"_{tax_note}_")
out.append(f"*Gesamt: {fmt_euro(sum_gross)}*")
out.append("")

# Payment
pay_terms = payment.get("terms", "")
pay_status = payment.get("status", "")
if pay_terms:
    out.append(f"\U0001f4dd {pay_terms}")
if pay_status:
    out.append(pay_status)

out.append("")
action = "Soll ich das Angebot hochladen?" if is_offer else "Soll ich die Rechnung hochladen?"
out.append(action)

print("\n".join(out))
'
```

### scripts/get-invoices.sh

```shell
#!/bin/bash
# List all invoices for a given year (or fetch a specific invoice)
# Usage: get-invoices.sh [PREFIX] [YEAR] [NUMBER]
# Example: get-invoices.sh RE 2026        -> lists all RE-2026 invoices
# Example: get-invoices.sh RE 2026 6007   -> fetches RE-6007.json content

set -e

PREFIX="${1:-RE}"
YEAR="${2:-$(date +%Y)}"
NUMBER="$3"

REPO="${INVOICE_REPO}"

if [ -z "$REPO" ]; then
  echo "ERROR: INVOICE_REPO environment variable is not set."
  echo "Set it to your GitHub repository in 'owner/repo' format."
  exit 1
fi

if [ -n "$NUMBER" ]; then
  # Fetch a specific invoice
  FILE_PATH="${PREFIX}-${YEAR}/${PREFIX}-${NUMBER}.json"
  RESPONSE=$(curl -s -H "Authorization: token $GITHUB_TOKEN" \
    -H "Accept: application/vnd.github.v3+json" \
    "https://api.github.com/repos/$REPO/contents/$FILE_PATH?ref=main" 2>/dev/null)

  printf '%s' "$RESPONSE" | python3 -c "
import sys, json, base64
data = json.load(sys.stdin)
content = data.get('content', '')
decoded = base64.b64decode(content).decode('utf-8')
print(decoded)
"
else
  # List all invoices in the year directory
  DIR_PATH="${PREFIX}-${YEAR}"
  RESPONSE=$(curl -s -H "Authorization: token $GITHUB_TOKEN" \
    -H "Accept: application/vnd.github.v3+json" \
    "https://api.github.com/repos/$REPO/contents/$DIR_PATH?ref=main" 2>/dev/null)

  python3 -c "
import sys, json, re

data = json.loads(sys.stdin.read())
if not isinstance(data, list):
    print('No invoices found for ${PREFIX}-${YEAR}')
    sys.exit(0)

invoices = []
for f in data:
    name = f.get('name', '')
    m = re.match(r'${PREFIX}-(\d+)\.json$', name)
    if m:
        invoices.append({'number': int(m.group(1)), 'name': name})

invoices.sort(key=lambda x: x['number'])
print(f'Found {len(invoices)} invoice(s) in ${PREFIX}-${YEAR}:')
for inv in invoices:
    print(f'  - {inv[\"name\"]}')
" <<< "$RESPONSE"
fi
```

### scripts/get-next-number.sh

```shell
#!/bin/bash
# Determine the next invoice number by scanning existing files on GitHub
# Usage: get-next-number.sh [PREFIX] [YEAR]
# Example: get-next-number.sh RE 2026
# Outputs the next sequential number (e.g. 6008 if RE-6007 is the last)

set -e

PREFIX="${1:-RE}"
YEAR="${2:-$(date +%Y)}"

REPO="${INVOICE_REPO}"

if [ -z "$REPO" ]; then
  echo "ERROR: INVOICE_REPO environment variable is not set."
  echo "Set it to your GitHub repository in 'owner/repo' format."
  exit 1
fi

DIR_PATH="${PREFIX}-${YEAR}"

# List files in the year directory
RESPONSE=$(curl -s -H "Authorization: token $GITHUB_TOKEN" \
  -H "Accept: application/vnd.github.v3+json" \
  "https://api.github.com/repos/$REPO/contents/$DIR_PATH?ref=main" 2>/dev/null)

# Extract the highest invoice number from filenames
NEXT_NUMBER=$(python3 -c "
import sys, json, re

try:
    files = json.loads(sys.stdin.read())
    if not isinstance(files, list):
        print('${PREFIX}' + '6001')
        sys.exit(0)
    numbers = []
    for f in files:
        name = f.get('name', '')
        m = re.match(r'${PREFIX}-(\d+)\.json$', name)
        if m:
            numbers.append(int(m.group(1)))
    if numbers:
        print(max(numbers) + 1)
    else:
        print(6001)
except Exception:
    print(6001)
" <<< "$RESPONSE")

echo "$NEXT_NUMBER"
```

### scripts/push-invoice.sh

```shell
#!/bin/bash
# Push an invoice JSON file to GitHub
# Usage: push-invoice.sh <PREFIX> <YEAR> <NUMBER> '<JSON_CONTENT>'
# Example: push-invoice.sh RE 2026 6007 '{"invoice":...}'

set -e

PREFIX="$1"
YEAR="$2"
NUMBER="$3"
JSON_CONTENT="$4"

if [ -z "$PREFIX" ] || [ -z "$YEAR" ] || [ -z "$NUMBER" ] || [ -z "$JSON_CONTENT" ]; then
  echo "Usage: push-invoice.sh <PREFIX> <YEAR> <NUMBER> '<JSON_CONTENT>'"
  exit 1
fi

REPO="${INVOICE_REPO}"

if [ -z "$REPO" ]; then
  echo "ERROR: INVOICE_REPO environment variable is not set."
  echo "Set it to your GitHub repository in 'owner/repo' format."
  exit 1
fi

FILE_PATH="${PREFIX}-${YEAR}/${PREFIX}-${NUMBER}.json"

# Base64 encode via stdin to avoid shell escaping issues
CONTENT_B64=$(printf '%s' "$JSON_CONTENT" | base64 -w 0)

# Check if file already exists (to get its SHA for updates)
EXISTING_SHA=""
RESPONSE=$(curl -s -H "Authorization: token $GITHUB_TOKEN" \
  -H "Accept: application/vnd.github.v3+json" \
  "https://api.github.com/repos/$REPO/contents/$FILE_PATH?ref=main" 2>/dev/null || echo "{}")

EXISTING_SHA=$(echo "$RESPONSE" | python3 -c "import sys,json; print(json.load(sys.stdin).get('sha',''))" 2>/dev/null || echo "")

# Build the API payload safely via python3 with sys.argv (no shell interpolation)
PAYLOAD=$(python3 -c "
import json, sys
msg = sys.argv[1]
b64 = sys.argv[2]
sha = sys.argv[3] if len(sys.argv) > 3 else ''
payload = {
    'message': msg,
    'content': b64,
    'branch': 'main'
}
if sha:
    payload['sha'] = sha
print(json.dumps(payload))
" "feat: add invoice ${PREFIX}-${NUMBER}" "$CONTENT_B64" "$EXISTING_SHA")

# Push to GitHub
RESULT=$(curl -s -X PUT \
  -H "Authorization: token $GITHUB_TOKEN" \
  -H "Accept: application/vnd.github.v3+json" \
  "https://api.github.com/repos/$REPO/contents/$FILE_PATH" \
  -d "$PAYLOAD")

# Check result
if echo "$RESULT" | python3 -c "import sys,json; d=json.load(sys.stdin); assert 'content' in d" 2>/dev/null; then
  COMMIT_SHA=$(echo "$RESULT" | python3 -c "import sys,json; print(json.load(sys.stdin).get('commit',{}).get('sha','unknown'))")
  echo "SUCCESS: Pushed $FILE_PATH to GitHub"
  echo "Commit: $COMMIT_SHA"
  echo "URL: https://github.com/$REPO/blob/main/$FILE_PATH"
else
  echo "ERROR: Failed to push to GitHub"
  echo "$RESULT" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('message','Unknown error'))" 2>/dev/null || echo "$RESULT"
  exit 1
fi
```

