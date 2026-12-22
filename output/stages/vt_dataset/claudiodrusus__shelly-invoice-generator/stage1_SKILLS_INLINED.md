# Invoice Generator

Generate professional invoices in Markdown or HTML from simple inputs.

## Usage

```bash
./generate-invoice.sh \
  --client "Acme Corp" \
  --email "billing@acme.com" \
  --date "2026-02-22" \
  --due "2026-03-22" \
  --item "Web Development|40|150.00" \
  --item "Design Review|5|120.00" \
  --tax 10 \
  --currency USD \
  --invoice-number INV-001 \
  --from "Shelly Labs" \
  --format html
```

### Parameters

| Flag | Description | Default |
|------|-------------|---------|
| `--client` | Client name (required) | — |
| `--email` | Client email | — |
| `--date` | Invoice date | today |
| `--due` | Due date | +30 days |
| `--item` | `"Description\|Qty\|Rate"` (repeatable) | — |
| `--tax` | Tax percentage | 0 |
| `--currency` | Currency code | USD |
| `--invoice-number` | Invoice ID | INV-{timestamp} |
| `--from` | Your name/company | — |
| `--format` | `md` or `html` | md |
| `--output` | Output file path | stdout |

### Output

- **Markdown**: Clean table-based invoice
- **HTML**: Uses `template.html` — professional, print-ready

### Examples

```bash
# Quick markdown invoice
./generate-invoice.sh --client "Bob" --item "Consulting|10|100" --format md

# HTML invoice saved to file
./generate-invoice.sh --client "Acme" --item "Dev|40|150" --format html --output invoice.html
```

## [Additional Markdown]

### example-output.md

# Invoice INV-2026-001

**From:** Shelly Labs  
**To:** Acme Corp (billing@acme.com)

**Date:** 2026-02-22  
**Due:** 2026-03-24

| Description | Qty | Rate | Amount |
|---|---|---|---|
| Web Development | 40 | 150.00 | 6000.00 |
| Design Review | 5 | 120.00 | 600.00 |
| | | **Subtotal** | **USD 6600.00** |
| | | **Tax (10%)** | **USD 660.00** |
| | | **Total** | **USD 7260.00** |



## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "claudiodrusus",
  "slug": "shelly-invoice-generator",
  "displayName": "Invoice Generator Pro",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771792470067,
    "commit": "https://github.com/openclaw/skills/commit/eaf6666860033c52f1d8793f15f7a80037a36ec4"
  },
  "history": []
}
```

### generate-invoice.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Invoice Generator — create professional invoices from CLI inputs
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

# Defaults
CLIENT="" CLIENT_EMAIL="" FROM="Shelly Labs"
DATE=$(date +%Y-%m-%d) DUE="" INVOICE_NUMBER=""
TAX=0 CURRENCY="USD" FORMAT="md" OUTPUT=""
ITEMS=()

usage() {
  echo "Usage: $0 --client NAME --item 'Desc|Qty|Rate' [options]"
  echo "See SKILL.md for full docs."
  exit 1
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --client) CLIENT="$2"; shift 2;;
    --email) CLIENT_EMAIL="$2"; shift 2;;
    --from) FROM="$2"; shift 2;;
    --date) DATE="$2"; shift 2;;
    --due) DUE="$2"; shift 2;;
    --invoice-number) INVOICE_NUMBER="$2"; shift 2;;
    --item) ITEMS+=("$2"); shift 2;;
    --tax) TAX="$2"; shift 2;;
    --currency) CURRENCY="$2"; shift 2;;
    --format) FORMAT="$2"; shift 2;;
    --output) OUTPUT="$2"; shift 2;;
    -h|--help) usage;;
    *) echo "Unknown: $1"; usage;;
  esac
done

[[ -z "$CLIENT" ]] && { echo "Error: --client required"; exit 1; }
[[ ${#ITEMS[@]} -eq 0 ]] && { echo "Error: at least one --item required"; exit 1; }
[[ -z "$DUE" ]] && DUE=$(date -v+30d +%Y-%m-%d 2>/dev/null || date -d "+30 days" +%Y-%m-%d 2>/dev/null || echo "N/A")
[[ -z "$INVOICE_NUMBER" ]] && INVOICE_NUMBER="INV-$(date +%s)"

# Calculate
SUBTOTAL=0
ITEM_LINES=()
ITEM_ROWS_HTML=""
ITEM_ROWS_MD=""

for item in "${ITEMS[@]}"; do
  IFS='|' read -r desc qty rate <<< "$item"
  amount=$(echo "$qty * $rate" | bc)
  SUBTOTAL=$(echo "$SUBTOTAL + $amount" | bc)
  amt_fmt=$(printf "%.2f" "$amount")
  rate_fmt=$(printf "%.2f" "$rate")
  ITEM_ROWS_HTML+="      <tr><td>${desc}</td><td>${qty}</td><td>${rate_fmt}</td><td>${amt_fmt}</td></tr>\n"
  ITEM_ROWS_MD+="| ${desc} | ${qty} | ${rate_fmt} | ${amt_fmt} |\n"
done

TAX_AMOUNT=$(printf "%.2f" "$(echo "$SUBTOTAL * $TAX / 100" | bc -l)")
TOTAL=$(printf "%.2f" "$(echo "$SUBTOTAL + $TAX_AMOUNT" | bc -l)")
SUBTOTAL=$(printf "%.2f" "$SUBTOTAL")

out() {
  if [[ -n "$OUTPUT" ]]; then echo -e "$1" > "$OUTPUT"; echo "Written to $OUTPUT"
  else echo -e "$1"; fi
}

if [[ "$FORMAT" == "html" ]]; then
  TPL=$(cat "$SCRIPT_DIR/template.html")
  TPL="${TPL//\{\{INVOICE_NUMBER\}\}/$INVOICE_NUMBER}"
  TPL="${TPL//\{\{DATE\}\}/$DATE}"
  TPL="${TPL//\{\{DUE_DATE\}\}/$DUE}"
  TPL="${TPL//\{\{FROM\}\}/$FROM}"
  TPL="${TPL//\{\{CLIENT\}\}/$CLIENT}"
  TPL="${TPL//\{\{CLIENT_EMAIL\}\}/$CLIENT_EMAIL}"
  TPL="${TPL//\{\{CURRENCY\}\}/$CURRENCY}"
  TPL="${TPL//\{\{SUBTOTAL\}\}/$SUBTOTAL}"
  TPL="${TPL//\{\{TAX_RATE\}\}/$TAX}"
  TPL="${TPL//\{\{TAX_AMOUNT\}\}/$TAX_AMOUNT}"
  TPL="${TPL//\{\{TOTAL\}\}/$TOTAL}"
  ROWS=$(echo -e "$ITEM_ROWS_HTML")
  TPL="${TPL//\{\{ITEMS_ROWS\}\}/$ROWS}"
  out "$TPL"
else
  MD="# Invoice ${INVOICE_NUMBER}\n\n"
  MD+="**From:** ${FROM}  \n**To:** ${CLIENT}"
  [[ -n "$CLIENT_EMAIL" ]] && MD+=" (${CLIENT_EMAIL})"
  MD+="\n\n**Date:** ${DATE}  \n**Due:** ${DUE}\n\n"
  MD+="| Description | Qty | Rate | Amount |\n|---|---|---|---|\n"
  MD+="$(echo -e "$ITEM_ROWS_MD")\n"
  MD+="| | | **Subtotal** | **${CURRENCY} ${SUBTOTAL}** |\n"
  MD+="| | | **Tax (${TAX}%)** | **${CURRENCY} ${TAX_AMOUNT}** |\n"
  MD+="| | | **Total** | **${CURRENCY} ${TOTAL}** |\n"
  out "$MD"
fi
```

### template.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Invoice {{INVOICE_NUMBER}}</title>
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body { font-family: 'Helvetica Neue', Arial, sans-serif; color: #333; background: #f5f5f5; }
  .invoice { max-width: 800px; margin: 40px auto; background: #fff; padding: 48px; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.08); }
  .header { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 40px; border-bottom: 3px solid #2563eb; padding-bottom: 24px; }
  .header h1 { font-size: 28px; color: #2563eb; letter-spacing: 2px; }
  .meta { text-align: right; font-size: 14px; color: #666; }
  .meta strong { color: #333; }
  .parties { display: flex; justify-content: space-between; margin-bottom: 32px; }
  .parties div { font-size: 14px; line-height: 1.6; }
  .parties .label { font-weight: 700; color: #2563eb; text-transform: uppercase; font-size: 11px; letter-spacing: 1px; margin-bottom: 4px; }
  table { width: 100%; border-collapse: collapse; margin-bottom: 24px; }
  thead th { background: #2563eb; color: #fff; padding: 12px 16px; text-align: left; font-size: 13px; text-transform: uppercase; letter-spacing: 0.5px; }
  thead th:last-child, thead th:nth-child(2), thead th:nth-child(3) { text-align: right; }
  tbody td { padding: 12px 16px; border-bottom: 1px solid #eee; font-size: 14px; }
  tbody td:last-child, tbody td:nth-child(2), tbody td:nth-child(3) { text-align: right; }
  tbody tr:hover { background: #f8fafc; }
  .totals { display: flex; justify-content: flex-end; }
  .totals table { width: 280px; }
  .totals td { padding: 8px 16px; font-size: 14px; border: none; }
  .totals tr:last-child td { font-size: 18px; font-weight: 700; color: #2563eb; border-top: 2px solid #2563eb; padding-top: 12px; }
  .footer { margin-top: 40px; padding-top: 16px; border-top: 1px solid #eee; font-size: 12px; color: #999; text-align: center; }
  @media print { body { background: #fff; } .invoice { box-shadow: none; margin: 0; } }
</style>
</head>
<body>
<div class="invoice">
  <div class="header">
    <h1>INVOICE</h1>
    <div class="meta">
      <div><strong>{{INVOICE_NUMBER}}</strong></div>
      <div>Date: {{DATE}}</div>
      <div>Due: {{DUE_DATE}}</div>
    </div>
  </div>
  <div class="parties">
    <div>
      <div class="label">From</div>
      <div>{{FROM}}</div>
    </div>
    <div style="text-align:right">
      <div class="label">Bill To</div>
      <div>{{CLIENT}}</div>
      <div>{{CLIENT_EMAIL}}</div>
    </div>
  </div>
  <table>
    <thead><tr><th>Description</th><th>Qty</th><th>Rate</th><th>Amount</th></tr></thead>
    <tbody>
{{ITEMS_ROWS}}
    </tbody>
  </table>
  <div class="totals">
    <table>
      <tr><td>Subtotal</td><td>{{CURRENCY}} {{SUBTOTAL}}</td></tr>
      <tr><td>Tax ({{TAX_RATE}}%)</td><td>{{CURRENCY}} {{TAX_AMOUNT}}</td></tr>
      <tr><td>Total</td><td>{{CURRENCY}} {{TOTAL}}</td></tr>
    </table>
  </div>
  <div class="footer">Generated with Invoice Generator by Shelly 🦞</div>
</div>
</body>
</html>
```

