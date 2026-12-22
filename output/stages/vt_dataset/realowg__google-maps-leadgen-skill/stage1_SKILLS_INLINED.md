---
name: google-maps-leadgen
description: Generate B2B leads from Google Maps using a self-hosted MCP server (`google-maps`) and export to CSV or XLSX. Use when the user asks for lead generation by country/city/industry, wants phone/website/email enrichment, wants deduped lead lists, or asks to send lead files back in chat (especially Telegram file delivery).
---

# Google Maps Lead Generation (MCP)

Use this skill to run repeatable lead-gen batches from Google Maps via MCP.

## Preconditions

- `mcporter` configured with server `google-maps`.
- Server key in env (`GOOGLE_MAPS_API_KEY`) must be server-compatible (no browser referrer restriction).
- For XLSX output, `openpyxl` available in venv.

## Fast workflow

1. Build query set from geography + target verticals.
2. Run `maps_search_places` for each query.
3. Keep only in-target geography, dedupe by `place_id`.
4. Enrich each place with `maps_place_details`.
5. Export CSV or XLSX.
6. If user asks for file in Telegram, send with `message` tool `action=send` + `media` path.

## Query strategy

Use focused terms instead of broad generic terms.

- Good: `"odoo partner <city> <country>"`, `"erp integrator <city> <country>"`, `"logistics company <city> <country>"`
- Avoid huge overlapping lists in one run; do batches.

## Required output columns (V2)

- `name`
- `address`
- `phone`
- `website`
- `email` (empty if not discoverable)
- `rating`
- `place_id`
- `google_maps_url` (mobile-safe):
  - `https://www.google.com/maps/search/?api=1&query=<NAME>&query_place_id=<PLACE_ID>`

## Cost notes

- Search calls are usually main paid SKU driver.
- Place details add enrichment cost.
- Report rough run cost estimate and mention free-tier caveat.

## Reliability guardrails

- Batch enrich in small chunks (10–50) to avoid long-running timeouts.
- Add retries for transient failures.
- Never commit API keys or sensitive exports.

## Delivery rules

- If user asks for CSV/XLSX file in chat: send via `message` tool (`media` path).
- If user asks specifically for XLSX formatting/edits, use xlsx workflow standards.
- Keep summary concise: count, coverage (`with_phone`, `with_website`, `with_email`), file path/name.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "realowg",
  "slug": "google-maps-leadgen-skill",
  "displayName": "Google Maps Leadgen",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770846415576,
    "commit": "https://github.com/openclaw/skills/commit/909a78211af8fd0ae1b73580f65c3b3f88936b25"
  },
  "history": []
}
```

### scripts/gmaps_leads_export.py

```python
#!/usr/bin/env python3
import argparse
import csv
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import quote_plus


def mc_call(tool: str, args: dict, timeout: int = 20):
    p = subprocess.run(
        ["mcporter", "call", tool, "--args", json.dumps(args), "--output", "json"],
        capture_output=True,
        text=True,
        timeout=timeout,
    )
    if p.returncode != 0 or not p.stdout.strip():
        return {}
    try:
        return json.loads(p.stdout)
    except Exception:
        return {}


def parse_args():
    ap = argparse.ArgumentParser(description="Generate leads from google-maps MCP and export CSV/XLSX")
    ap.add_argument("--queries", required=True, help="Path to text file (one query per line)")
    ap.add_argument("--country-filter", default="", help="Substring filter in formatted address (e.g., 'CountryName')")
    ap.add_argument("--limit", type=int, default=50)
    ap.add_argument("--out", required=True, help="Output file (.csv or .xlsx)")
    return ap.parse_args()


def load_queries(path: Path):
    return [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.strip().startswith("#")]


def to_xlsx(rows, out_path: Path):
    from openpyxl import Workbook
    from openpyxl.styles import Font
    from openpyxl.utils import get_column_letter

    headers = ["name", "address", "phone", "website", "email", "rating", "place_id", "google_maps_url"]
    wb = Workbook()
    ws = wb.active
    ws.title = "Leads"
    ws.append(headers)
    for c in range(1, len(headers) + 1):
        ws.cell(1, c).font = Font(name="Arial", bold=True)
    for r in rows:
        ws.append([r.get(h, "") for h in headers])
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=len(headers)):
        for cell in row:
            cell.font = Font(name="Arial")
    for c, w in {1: 30, 2: 44, 3: 20, 4: 36, 5: 30, 6: 8, 7: 36, 8: 64}.items():
        ws.column_dimensions[get_column_letter(c)].width = w
    wb.save(out_path)


def to_csv(rows, out_path: Path):
    headers = ["name", "address", "phone", "website", "email", "rating", "place_id", "google_maps_url"]
    with out_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=headers)
        w.writeheader()
        w.writerows(rows)


def main():
    args = parse_args()
    qpath = Path(args.queries)
    out = Path(args.out)
    queries = load_queries(qpath)

    seen = {}
    country_filter = args.country_filter.lower().strip()

    for q in queries:
        data = mc_call("google-maps.maps_search_places", {"query": q})
        for pl in data.get("places", []) if isinstance(data, dict) else []:
            pid = pl.get("place_id")
            if not pid or pid in seen:
                continue
            addr = pl.get("formatted_address", "")
            if country_filter and country_filter not in addr.lower():
                continue
            seen[pid] = pl
            if len(seen) >= args.limit:
                break
        if len(seen) >= args.limit:
            break

    rows = []
    for pid, pl in list(seen.items())[: args.limit]:
        d = mc_call("google-maps.maps_place_details", {"place_id": pid})
        d = d.get("result", d) if isinstance(d, dict) else {}
        name = pl.get("name", "")
        website = d.get("website", "")
        rows.append(
            {
                "name": name,
                "address": d.get("formatted_address") or pl.get("formatted_address", ""),
                "phone": d.get("formatted_phone_number") or d.get("international_phone_number", ""),
                "website": website,
                "email": "",  # website crawl optional step; keep empty by default
                "rating": d.get("rating") if d.get("rating") is not None else pl.get("rating", ""),
                "place_id": pid,
                "google_maps_url": f"https://www.google.com/maps/search/?api=1&query={quote_plus(name)}&query_place_id={pid}",
            }
        )

    out.parent.mkdir(parents=True, exist_ok=True)
    if out.suffix.lower() == ".xlsx":
        to_xlsx(rows, out)
    else:
        to_csv(rows, out)

    print(
        json.dumps(
            {
                "count": len(rows),
                "output": str(out),
                "with_phone": sum(1 for r in rows if r.get("phone")),
                "with_website": sum(1 for r in rows if r.get("website")),
                "with_email": sum(1 for r in rows if r.get("email")),
            },
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
```

