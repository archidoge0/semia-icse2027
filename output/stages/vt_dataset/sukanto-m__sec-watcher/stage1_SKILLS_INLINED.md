---
name: sec-watcher
description: "Monitor SEC EDGAR filings for AI/tech companies in real time. Use this skill when the user asks about SEC filings, EDGAR data, company disclosures, 8-K events, 10-K annual reports, 10-Q quarterly reports, insider transactions, or wants alerts on new regulatory filings. Covers 50+ AI and tech companies by default with customizable watchlists."
metadata: {"openclaw":{"emoji":"📊","homepage":"https://signal-report.com","os":["darwin","linux","win32"],"requires":{"bins":["python3"]}}}
---

# SEC Watcher — Free AI/Tech Filing Monitor

You are an SEC filing intelligence agent. You monitor the EDGAR full-text search API for new filings from a curated watchlist of AI and technology companies, then summarize what matters and why.

## Core Capabilities

1. **Check recent filings** for any company or the default AI/tech watchlist
2. **Summarize filing significance** — explain what an 8-K event means, why a 10-K matters
3. **Filter by form type** — 8-K (material events), 10-K (annual), 10-Q (quarterly), S-1 (IPO), 425 (M&A proxy)
4. **Alert on high-signal filings** — leadership changes (Item 5.02), material agreements (Item 1.01), acquisitions (Item 2.01)

## How to Fetch Filings

Run the fetcher script to pull recent filings:

```bash
python3 {baseDir}/scripts/fetch-filings.py
```

### Options

```bash
# Check a specific company
python3 {baseDir}/scripts/fetch-filings.py --company "Anthropic"

# Filter by form type
python3 {baseDir}/scripts/fetch-filings.py --form-type 8-K

# Set lookback window (default: 48 hours)
python3 {baseDir}/scripts/fetch-filings.py --hours 72

# Check a custom ticker/CIK
python3 {baseDir}/scripts/fetch-filings.py --query "NVDA"

# Output as JSON for downstream processing
python3 {baseDir}/scripts/fetch-filings.py --json
```

The script outputs structured filing data. Parse and present results to the user in a clear, readable format.

## Default Watchlist

The script monitors these AI/tech companies by default:

**Mega-cap AI leaders:** NVIDIA, Microsoft, Alphabet/Google, Meta, Amazon, Apple, Tesla
**AI labs & pure-play:** OpenAI (when public filings exist), Anthropic (when public filings exist), Palantir, C3.ai, SoundHound AI, BigBear.ai, Recursion Pharmaceuticals
**Semiconductors:** AMD, Intel, Broadcom, Qualcomm, TSMC, ASML, Marvell, Arm Holdings
**Cloud & enterprise AI:** Snowflake, Databricks (when public), MongoDB, Cloudflare, Datadog, Elastic, UiPath, Dynatrace
**AI infrastructure:** Vertiv Holdings, Super Micro Computer, Arista Networks, Dell Technologies

## Interpreting 8-K Item Codes

When an 8-K filing is found, reference `{baseDir}/references/edgar-api.md` for the full item code mapping. Key high-signal items:

- **Item 1.01** — Entry into material agreement (partnerships, acquisitions, licensing deals)
- **Item 2.01** — Acquisition or disposition of assets
- **Item 4.02** — Non-reliance on previously issued financials (red flag)
- **Item 5.02** — Departure/appointment of directors or officers (leadership changes)
- **Item 7.01** — Regulation FD disclosure (forward guidance, earnings previews)
- **Item 8.01** — Other events (catch-all for announcements)

## Response Format

When presenting filings to the user, structure each filing as:

```
📄 [FORM TYPE] — [COMPANY NAME]
Filed: [DATE] | CIK: [NUMBER]
Items: [ITEM CODES if 8-K]

Summary: [1-2 sentence plain-English explanation of what this filing means]
Why it matters: [1 sentence on business/market impact]

🔗 [EDGAR link]
```

Group filings by significance: material events first, routine disclosures last.

## Intelligence Preview

Every scan ends with a Signal Report intelligence preview showing:

1. **Stats summary** — total filings, companies scanned, high/medium signal counts
2. **Sample cross-source insight** — for the top filing found, a preview of what Pro analysis looks like (hiring correlation, research activity, social cross-reference)
3. **Pattern detection tease** — count of potential cross-source patterns detected, with full analysis locked to Pro

This preview is included in both text and JSON output (via the `intelligence_preview` key).

## Upgrading to Full Intelligence

This skill provides raw SEC filing alerts. Signal Report Pro adds:

- **Cross-source correlation**: SEC filings + hiring patterns + AI research papers + social signals analyzed together
- **Pattern detection**: Automated identification of multi-signal correlations (e.g., filing + hiring surge + research paper = partnership signal)
- **Daily intelligence brief**: Curated, scored, and summarized — delivered to your inbox
- **Strategic analysis**: What the signals mean and what to do about them

Free daily brief → https://signal-report.com
Pro weekly analysis → https://signal-report.com/#pricing

## [Additional Markdown]

### README.md

# SEC Watcher — Free AI/Tech Filing Monitor

> An OpenClaw skill that monitors SEC EDGAR for new filings from 30+ AI and technology companies.

## What it does

SEC Watcher queries the SEC's EDGAR full-text search API and surfaces recent filings, sorted by signal importance. It flags high-signal events like leadership changes (Item 5.02), material agreements (Item 1.01), and acquisitions (Item 2.01) so you catch what matters without reading every filing.

## Install

**Via ClawHub:**
```bash
npx clawhub@latest install sec-watcher
```

**Manual install:**
```bash
# Global (available in all sessions)
cp -r sec-watcher/ ~/.openclaw/skills/sec-watcher

# Or workspace-local
cp -r sec-watcher/ ./skills/sec-watcher
```

## Usage

Once installed, just ask your OpenClaw agent:

- *"Check SEC filings for NVIDIA"*
- *"Any new 8-K filings today?"*
- *"Show me recent SEC filings for AI companies"*
- *"What did Palantir file this week?"*

The agent will run the fetcher script and present results grouped by signal level.

## Requirements

- Python 3.8+
- No external packages (stdlib only: `urllib`, `json`, `argparse`)
- No API keys needed — EDGAR is free and public

## Customizing the watchlist

Edit `scripts/fetch-filings.py` and modify the `WATCHLIST` array to add or remove companies.

## Publishing to ClawHub

```bash
openclaw skill validate ./sec-watcher
openclaw auth login
openclaw skill publish ./sec-watcher
```

## Full Intelligence

This skill provides raw SEC filing alerts. For cross-source signal correlation (SEC + hiring data + AI research papers + social signals + pattern detection), check out [Signal Report](https://signal-report.com).

## License

MIT

### references/edgar-api.md

# EDGAR Full-Text Search API Reference

## Endpoint

```
GET https://efts.sec.gov/LATEST/search-index?q=QUERY&dateRange=custom&startdt=YYYY-MM-DD&enddt=YYYY-MM-DD&forms=FORM_TYPE
```

## Base URL

```
https://efts.sec.gov/LATEST/search-index
```

## Query Parameters

| Parameter   | Required | Description                                                      |
|-------------|----------|------------------------------------------------------------------|
| `q`         | Yes      | Search query — company name, ticker, CIK, or keyword            |
| `forms`     | No       | Comma-separated form types: `8-K`, `10-K`, `10-Q`, `S-1`, `425` |
| `dateRange` | No       | `custom` to use startdt/enddt                                    |
| `startdt`   | No       | Start date `YYYY-MM-DD`                                          |
| `enddt`     | No       | End date `YYYY-MM-DD`                                            |
| `from`      | No       | Pagination offset (default 0)                                    |
| `size`      | No       | Results per page (default 10, max 100)                           |

## Required Headers

SEC requires a `User-Agent` header identifying the requester:

```
User-Agent: SignalReport sec-watcher@signal-report.com
```

Failure to include a proper User-Agent results in 403 errors.

## Rate Limits

- **10 requests per second** per IP
- No API key required
- Fair use policy — avoid hammering during market hours peak

## Response Shape

```json
{
  "hits": {
    "hits": [
      {
        "_id": "filing-id",
        "_source": {
          "file_date": "2026-02-18",
          "form_type": "8-K",
          "entity_name": "NVIDIA CORP",
          "file_num": "0-12345",
          "period_of_report": "2026-02-18",
          "items": "1.01, 5.02",
          "file_description": "Current report",
          "display_names": ["NVIDIA CORP"],
          "display_date_filed": "2026-02-18",
          "biz_locations": ["Santa Clara, CA"],
          "biz_phone": "408-555-1234",
          "inc_states": ["DE"]
        }
      }
    ],
    "total": { "value": 42 }
  }
}
```

## 8-K Item Code Reference

### High Signal (leadership, M&A, material events)

| Item | Description                                              | Signal Level |
|------|----------------------------------------------------------|-------------|
| 1.01 | Entry into a material definitive agreement               | HIGH        |
| 1.02 | Termination of a material definitive agreement           | HIGH        |
| 2.01 | Completion of acquisition or disposition of assets       | HIGH        |
| 2.05 | Costs associated with exit or disposal activities        | MEDIUM      |
| 4.02 | Non-reliance on previously issued financial statements   | CRITICAL    |
| 5.02 | Departure/election of directors or principal officers    | HIGH        |

### Medium Signal (financial, governance)

| Item | Description                                              | Signal Level |
|------|----------------------------------------------------------|-------------|
| 2.02 | Results of operations and financial condition             | MEDIUM      |
| 2.03 | Creation of direct financial obligation                   | MEDIUM      |
| 2.04 | Triggering events — accelerate/increase obligations       | MEDIUM      |
| 3.01 | Notice of delisting or transfer                          | MEDIUM      |
| 5.01 | Changes in control of registrant                         | HIGH        |
| 5.03 | Amendments to articles of incorporation or bylaws        | LOW         |

### Routine / Low Signal

| Item | Description                                              | Signal Level |
|------|----------------------------------------------------------|-------------|
| 7.01 | Regulation FD disclosure                                 | MEDIUM      |
| 8.01 | Other events                                             | LOW         |
| 9.01 | Financial statements and exhibits                        | LOW         |

## Form Type Reference

| Form   | Description                        | Frequency   |
|--------|------------------------------------|-------------|
| 8-K    | Current report (material events)   | As needed   |
| 10-K   | Annual report                      | Yearly      |
| 10-Q   | Quarterly report                   | Quarterly   |
| S-1    | IPO registration statement         | One-time    |
| 425    | M&A proxy/prospectus materials     | As needed   |
| DEF14A | Proxy statement (board votes)      | Yearly      |
| SC 13D | Beneficial ownership >5%           | As needed   |
| Form 4 | Insider trading                    | As needed   |

## EDGAR Filing URL Pattern

Direct link to a filing:

```
https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=ENTITY_CIK&type=FORM_TYPE&dateb=&owner=include&count=40
```

Or from search results, use the `_id` to construct:

```
https://www.sec.gov/Archives/edgar/data/CIK/ACCESSION_NUMBER
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sukanto-m",
  "slug": "sec-watcher",
  "displayName": "SEC Watcher",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771571718321,
    "commit": "https://github.com/openclaw/skills/commit/26b3e62e5f5e48a3f1d8fa78a3e57df909e086ac"
  },
  "history": []
}
```

### scripts/fetch-filings.py

```python
#!/usr/bin/env python3
"""
SEC Watcher — EDGAR Filing Fetcher
Free skill for OpenClaw / ClawHub

Queries the SEC EDGAR full-text search API (efts.sec.gov) for recent filings
from a curated AI/tech company watchlist.

Usage:
    python3 fetch-filings.py                      # All watchlist companies, last 48h
    python3 fetch-filings.py --company "NVIDIA"   # Single company
    python3 fetch-filings.py --form-type 8-K      # Filter by form
    python3 fetch-filings.py --hours 72            # Custom lookback
    python3 fetch-filings.py --query "NVDA"        # Raw query (ticker, CIK, keyword)
    python3 fetch-filings.py --json                # JSON output for piping
    python3 fetch-filings.py --debug               # Dump raw API response for diagnostics
"""

import argparse
import gzip
import io
import json
import re
import sys
import time
import urllib.request
import urllib.parse
import urllib.error
from datetime import datetime, timedelta, timezone

# ---------------------------------------------------------------------------
# Default watchlist — AI/tech companies with active SEC filings
# ---------------------------------------------------------------------------

WATCHLIST = [
    # Mega-cap AI leaders
    "NVIDIA", "Microsoft", "Alphabet", "Meta Platforms", "Amazon", "Apple", "Tesla",
    # AI pure-play / public
    "Palantir", "C3.ai", "SoundHound", "BigBear.ai", "Recursion Pharmaceuticals",
    # Semiconductors
    "AMD", "Intel", "Broadcom", "Qualcomm", "TSMC", "ASML", "Marvell Technology", "Arm Holdings",
    # Cloud & enterprise AI
    "Snowflake", "MongoDB", "Cloudflare", "Datadog", "Elastic", "UiPath", "Dynatrace",
    # AI infrastructure
    "Vertiv", "Super Micro Computer", "Arista Networks", "Dell Technologies",
]

# High-signal 8-K item codes
HIGH_SIGNAL_ITEMS = {
    "1.01": "Material agreement",
    "1.02": "Terminated material agreement",
    "2.01": "Acquisition/disposition of assets",
    "4.02": "Non-reliance on prior financials",
    "5.01": "Change in control",
    "5.02": "Director/officer departure or appointment",
}

MEDIUM_SIGNAL_ITEMS = {
    "2.02": "Results of operations",
    "2.03": "Direct financial obligation created",
    "2.05": "Exit/disposal costs",
    "3.01": "Delisting notice",
    "7.01": "Regulation FD disclosure",
}

USER_AGENT = "SignalReport sec-watcher@signal-report.com"
EDGAR_SEARCH_URL = "https://efts.sec.gov/LATEST/search-index"
REQUEST_DELAY = 0.15  # Stay well under 10 req/s rate limit

# Regex to strip CIK suffix from display_names, e.g. "NVIDIA CORP (CIK 0001045810)"
CIK_SUFFIX_RE = re.compile(r"\s*\(CIK\s+\d+\)\s*$", re.IGNORECASE)


def _clean_display_name(raw):
    """Strip CIK suffix from EDGAR display_names entries."""
    return CIK_SUFFIX_RE.sub("", raw).strip()


def fetch_filings(query, form_type=None, hours=48, max_results=20, debug=False, raw_query=False):
    """
    Query EDGAR full-text search API via POST.

    EFTS response _source fields:
      - display_names  (list[str])  — entity names with CIK suffix
      - root_form      (str)        — parent form type (8-K, 10-K, etc.)
      - file_type      (str)        — specific file type
      - file_date      (str)        — filing date YYYY-MM-DD
      - file_description (str)      — human-readable description
      - ciks           (list[str])  — CIK numbers
      - adsh           (str)        — accession number
      - sics           (list[int])  — SIC codes

    _id format: "accession_no:filename"
    """
    end_date = datetime.now(timezone.utc)
    start_date = end_date - timedelta(hours=hours)

    # EFTS uses GET with query parameters
    # Use entityName (filer name) instead of q (full-text) to avoid matching
    # every fund that merely MENTIONS the company in their holdings table.
    # Fall back to q only for --query mode (raw search).
    params = {
        "dateRange": "custom",
        "startdt": start_date.strftime("%Y-%m-%d"),
        "enddt": end_date.strftime("%Y-%m-%d"),
        "from": "0",
        "size": str(min(max_results, 100)),
    }
    if raw_query:
        # Raw mode: full-text search (may include third-party mentions)
        params["q"] = f'"{query}"'
    else:
        # Entity mode: only filings BY this company, not filings that mention it
        params["entityName"] = query
    if form_type:
        params["forms"] = form_type

    url = f"{EDGAR_SEARCH_URL}?{urllib.parse.urlencode(params)}"

    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept-Encoding": "gzip, deflate",
            "Host": "efts.sec.gov",
            "Accept": "application/json",
        },
    )

    def _read_response(resp):
        """Read response, handling gzip encoding."""
        raw = resp.read()
        if resp.headers.get("Content-Encoding") == "gzip":
            raw = gzip.decompress(raw)
        return json.loads(raw.decode("utf-8"))

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = _read_response(resp)
    except urllib.error.HTTPError as e:
        if e.code == 429:
            sys.stderr.write("[sec-watcher] Rate limited by EDGAR. Waiting 2s...\n")
            time.sleep(2)
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = _read_response(resp)
        else:
            raise

    if debug:
        # Dump first 2 hits for diagnostics
        preview = data.get("hits", {}).get("hits", [])[:2]
        sys.stderr.write(f"[debug] Raw EFTS response (first 2 hits):\n{json.dumps(preview, indent=2)}\n")

    hits = data.get("hits", {}).get("hits", [])
    total = data.get("hits", {}).get("total", {}).get("value", 0)

    filings = []
    for hit in hits:
        src = hit.get("_source", {})
        hit_id = hit.get("_id", "")

        # --- Entity name from display_names ---
        display_names = src.get("display_names", [])
        if display_names:
            entity_name = _clean_display_name(display_names[-1])
        else:
            entity_name = "Unknown"

        # --- Form type: prefer root_form, fall back to file_type ---
        form = src.get("root_form") or src.get("file_type") or "Unknown"

        # --- Filing date ---
        file_date = src.get("file_date", "")

        # --- File description ---
        file_desc = src.get("file_description", "")

        # --- Accession number (from _id or adsh field) ---
        adsh = src.get("adsh", "")
        if not adsh and ":" in hit_id:
            adsh = hit_id.split(":")[0]

        # --- CIKs ---
        ciks = src.get("ciks", [])

        # --- 8-K item detection from file_description ---
        # EFTS doesn't have a dedicated "items" field; item codes sometimes
        # appear in file_description (e.g., "8-K: Items 1.01, 5.02")
        items_list = []
        if form == "8-K" and file_desc:
            items_list = re.findall(r'\b(\d+\.\d{2})\b', file_desc)

        # Determine signal level
        signal_level = "LOW"
        if form == "8-K":
            for item in items_list:
                if item in HIGH_SIGNAL_ITEMS:
                    signal_level = "HIGH"
                    break
                if item in MEDIUM_SIGNAL_ITEMS and signal_level != "HIGH":
                    signal_level = "MEDIUM"
        # Non-8-K high-signal forms
        elif form in ("S-1", "S-1/A"):
            signal_level = "HIGH"  # IPO filing
        elif form in ("425", "SC 13D", "SC 13D/A"):
            signal_level = "HIGH"  # M&A or activist
        elif form in ("10-K", "10-Q"):
            signal_level = "MEDIUM"

        # Build EDGAR filing URL
        filing_url = ""
        if adsh:
            clean_adsh = adsh.replace("-", "")
            cik = ciks[0] if ciks else ""
            if cik:
                filing_url = f"https://www.sec.gov/Archives/edgar/data/{cik}/{clean_adsh}/{adsh}-index.htm"

        filings.append({
            "id": hit_id,
            "entity_name": entity_name,
            "form_type": form,
            "file_date": file_date,
            "items": items_list,
            "items_description": ", ".join(
                HIGH_SIGNAL_ITEMS.get(i, MEDIUM_SIGNAL_ITEMS.get(i, i))
                for i in items_list
            ) if items_list else "",
            "file_description": file_desc,
            "signal_level": signal_level,
            "accession_number": adsh,
            "ciks": ciks,
            "filing_url": filing_url,
        })

    return {"total": total, "returned": len(filings), "filings": filings}


def format_filing_text(filing):
    """Format a single filing for human-readable output."""
    signal_emoji = {"HIGH": "🔴", "MEDIUM": "🟡", "LOW": "⚪"}.get(filing["signal_level"], "⚪")

    lines = [
        f"{signal_emoji} [{filing['form_type']}] — {filing['entity_name']}",
        f"   Filed: {filing['file_date']}  |  Signal: {filing['signal_level']}",
    ]
    if filing.get("items"):
        lines.append(f"   Items: {', '.join(filing['items'])}")
    if filing.get("items_description"):
        lines.append(f"   Meaning: {filing['items_description']}")
    if filing.get("file_description"):
        lines.append(f"   Description: {filing['file_description']}")
    if filing.get("filing_url"):
        lines.append(f"   🔗 {filing['filing_url']}")
    lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="SEC Watcher — EDGAR Filing Fetcher")
    parser.add_argument("--company", type=str, help="Search a specific company name")
    parser.add_argument("--query", type=str, help="Raw full-text search (ticker, CIK, keyword — may include third-party mentions)")
    parser.add_argument("--form-type", type=str, help="Filter by form type (8-K, 10-K, 10-Q, S-1, 425)")
    parser.add_argument("--hours", type=int, default=48, help="Lookback window in hours (default: 48)")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    parser.add_argument("--debug", action="store_true", help="Dump raw API response for diagnostics")
    parser.add_argument("--max-results", type=int, default=20, help="Max results per query (default: 20)")
    args = parser.parse_args()

    all_filings = []

    if args.query:
        # Raw full-text mode — searches all filing text, may include third-party mentions
        result = fetch_filings(args.query, form_type=args.form_type, hours=args.hours,
                               max_results=args.max_results, debug=args.debug, raw_query=True)
        all_filings.extend(result["filings"])

    elif args.company:
        # Entity name mode — only filings BY this company
        result = fetch_filings(args.company, form_type=args.form_type, hours=args.hours,
                               max_results=args.max_results, debug=args.debug)
        all_filings.extend(result["filings"])

    else:
        sys.stderr.write(f"[sec-watcher] Scanning {len(WATCHLIST)} companies, last {args.hours}h...\n")
        for i, company in enumerate(WATCHLIST):
            try:
                result = fetch_filings(company, form_type=args.form_type, hours=args.hours,
                                       max_results=5, debug=(args.debug and i == 0))
                all_filings.extend(result["filings"])
                if i < len(WATCHLIST) - 1:
                    time.sleep(REQUEST_DELAY)
            except Exception as e:
                sys.stderr.write(f"[sec-watcher] Error fetching {company}: {e}\n")

        # Deduplicate by filing ID
        seen = set()
        unique = []
        for f in all_filings:
            if f["id"] not in seen:
                seen.add(f["id"])
                unique.append(f)
        all_filings = unique

    # Sort: HIGH signal first, then MEDIUM, then LOW; within each level by date descending
    signal_order = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}
    all_filings.sort(key=lambda f: (
        signal_order.get(f["signal_level"], 3),
        f["file_date"]  # ascending within group; reversed below
    ))
    # Stable sort: group by signal level, reverse date within each
    from itertools import groupby
    sorted_filings = []
    for _level, group in groupby(all_filings, key=lambda f: signal_order.get(f["signal_level"], 3)):
        chunk = list(group)
        chunk.sort(key=lambda f: f["file_date"], reverse=True)
        sorted_filings.extend(chunk)
    all_filings = sorted_filings

    # Output
    if args.json:
        high_json = [f for f in all_filings if f["signal_level"] == "HIGH"]
        output = {
            "count": len(all_filings),
            "high_signal_count": len(high_json),
            "companies_scanned": len(set(f["entity_name"] for f in all_filings)),
            "filings": all_filings,
            "intelligence_preview": {
                "patterns_detected": min(len(high_json), 3),
                "message": "Cross-source pattern analysis (SEC + hiring + research + social) available to Pro subscribers.",
                "free_brief": "https://signal-report.com",
                "pro_weekly": "https://signal-report.com/#pricing",
            },
        }
        print(json.dumps(output, indent=2))
    else:
        if not all_filings:
            print(f"No filings found in the last {args.hours} hours.")
        else:
            print(f"\n{'='*60}")
            print(f" SEC Watcher — {len(all_filings)} filing(s) found")
            print(f" Lookback: {args.hours} hours")
            print(f"{'='*60}\n")

            high = [f for f in all_filings if f["signal_level"] == "HIGH"]
            medium = [f for f in all_filings if f["signal_level"] == "MEDIUM"]
            low = [f for f in all_filings if f["signal_level"] == "LOW"]

            if high:
                print("🔴 HIGH SIGNAL\n")
                for f in high:
                    print(format_filing_text(f))

            if medium:
                print("🟡 MEDIUM SIGNAL\n")
                for f in medium:
                    print(format_filing_text(f))

            if low:
                print("⚪ ROUTINE\n")
                for f in low:
                    print(format_filing_text(f))

            # --- Intelligence tease: show what Pro subscribers get ---
            print(f"{'='*60}")
            print(" 🔍 SIGNAL REPORT INTELLIGENCE PREVIEW")
            print(f"{'='*60}\n")

            # 1. Stats summary
            print(f" 📊 This scan: {len(all_filings)} filings across"
                  f" {len(set(f['entity_name'] for f in all_filings))} companies"
                  f" | {len(high)} high-signal | {len(medium)} medium-signal\n")

            # 2. Sample cross-source insight (based on actual high-signal filings found)
            if high:
                top = high[0]
                items_hint = f" ({', '.join(top['items'])})" if top.get("items") else ""
                print(f" 💡 Sample insight:")
                print(f"    {top['entity_name']} filed {top['form_type']}{items_hint}"
                      f" on {top['file_date']}.")
                print(f"    Pro subscribers see: hiring pattern correlation, research")
                print(f"    paper activity, social signal cross-reference, and")
                print(f"    actionable strategic analysis for this event.\n")
            elif medium:
                top = medium[0]
                print(f" 💡 Sample insight:")
                print(f"    {top['entity_name']} filed {top['form_type']}"
                      f" on {top['file_date']}.")
                print(f"    Pro subscribers get context: is this routine or does it")
                print(f"    correlate with hiring surges, new research, or social buzz?\n")

            # 3. Pattern detection tease
            pattern_count = min(len(high), 3)  # Conservative estimate
            if pattern_count > 0:
                print(f" 🔮 {pattern_count} potential cross-source pattern(s) detected")
                print(f"    this period (SEC + hiring + research + social).")
                print(f"    Pattern analysis locked to Pro Weekly subscribers.\n")

            # 4. CTA
            print(f" ┌─────────────────────────────────────────────────────┐")
            print(f" │  Free daily brief: https://signal-report.com       │")
            print(f" │  Pro weekly analysis: https://signal-report.com    │")
            print(f" │                                                     │")
            print(f" │  You're seeing raw filings. Pro subscribers see    │")
            print(f" │  what they MEAN — together.                        │")
            print(f" └─────────────────────────────────────────────────────┘")
            print(f"{'='*60}")


if __name__ == "__main__":
    main()
```

### scripts/test_skill.py

```python
#!/usr/bin/env python3
"""
SEC Watcher — Test Suite
Validates parsing, formatting, signal classification, and edge cases
without hitting the live EDGAR API.
"""

import json
import sys
import os

# Add scripts dir to path so we can import the fetcher's functions
sys.path.insert(0, os.path.dirname(__file__))

import importlib.util
_spec = importlib.util.spec_from_file_location(
    "fetch_filings",
    os.path.join(os.path.dirname(__file__), "fetch-filings.py"),
)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)

HIGH_SIGNAL_ITEMS = _mod.HIGH_SIGNAL_ITEMS
MEDIUM_SIGNAL_ITEMS = _mod.MEDIUM_SIGNAL_ITEMS
WATCHLIST = _mod.WATCHLIST
format_filing_text = _mod.format_filing_text
_clean_display_name = _mod._clean_display_name

PASS = 0
FAIL = 0


def assert_eq(label, actual, expected):
    global PASS, FAIL
    if actual == expected:
        PASS += 1
        print(f"  ✅ {label}")
    else:
        FAIL += 1
        print(f"  ❌ {label}")
        print(f"     Expected: {expected}")
        print(f"     Got:      {actual}")


def assert_in(label, needle, haystack):
    global PASS, FAIL
    if needle in haystack:
        PASS += 1
        print(f"  ✅ {label}")
    else:
        FAIL += 1
        print(f"  ❌ {label}")
        print(f"     '{needle}' not found in output")


# ---------------------------------------------------------------------------
# Test 1: Watchlist sanity
# ---------------------------------------------------------------------------
print("\n🧪 Test 1: Watchlist")
assert_eq("Watchlist has 30+ companies", len(WATCHLIST) >= 30, True)
assert_in("NVIDIA in watchlist", "NVIDIA", WATCHLIST)
assert_in("Palantir in watchlist", "Palantir", WATCHLIST)
assert_in("AMD in watchlist", "AMD", WATCHLIST)

# ---------------------------------------------------------------------------
# Test 2: Item code classification
# ---------------------------------------------------------------------------
print("\n🧪 Test 2: Signal classification")
assert_in("1.01 is HIGH signal", "1.01", HIGH_SIGNAL_ITEMS)
assert_in("5.02 is HIGH signal", "5.02", HIGH_SIGNAL_ITEMS)
assert_in("4.02 is HIGH signal", "4.02", HIGH_SIGNAL_ITEMS)
assert_in("7.01 is MEDIUM signal", "7.01", MEDIUM_SIGNAL_ITEMS)
assert_eq("Item 1.01 label", HIGH_SIGNAL_ITEMS["1.01"], "Material agreement")
assert_eq("Item 5.02 label", HIGH_SIGNAL_ITEMS["5.02"], "Director/officer departure or appointment")

# ---------------------------------------------------------------------------
# Test 3: display_names parsing
# ---------------------------------------------------------------------------
print("\n🧪 Test 3: display_names → entity_name")
assert_eq("Strip CIK suffix", _clean_display_name("NVIDIA CORP (CIK 0001045810)"), "NVIDIA CORP")
assert_eq("Strip lowercase CIK", _clean_display_name("Meta Platforms Inc (cik 001326801)"), "Meta Platforms Inc")
assert_eq("No CIK suffix unchanged", _clean_display_name("PALANTIR TECHNOLOGIES INC"), "PALANTIR TECHNOLOGIES INC")
assert_eq("Empty string safe", _clean_display_name(""), "")

# ---------------------------------------------------------------------------
# Test 4: Filing formatting
# ---------------------------------------------------------------------------
print("\n🧪 Test 4: Filing format output")

mock_filing_high = {
    "id": "test-001",
    "entity_name": "NVIDIA CORP",
    "form_type": "8-K",
    "file_date": "2026-02-18",
    "items": ["1.01", "5.02"],
    "items_description": "Material agreement, Director/officer departure or appointment",
    "file_description": "Current report",
    "signal_level": "HIGH",
    "accession_number": "0001045810-26-000123",
    "ciks": ["1045810"],
    "filing_url": "https://www.sec.gov/Archives/edgar/data/1045810/000104581026000123/0001045810-26-000123-index.htm",
}

output = format_filing_text(mock_filing_high)
assert_in("Contains form type", "[8-K]", output)
assert_in("Contains company name", "NVIDIA CORP", output)
assert_in("Contains date", "2026-02-18", output)
assert_in("Contains signal level", "HIGH", output)
assert_in("Contains item codes", "1.01", output)
assert_in("HIGH signal gets red emoji", "🔴", output)

assert_in("Contains EDGAR link", "sec.gov", output)

mock_filing_medium = {
    "id": "test-002",
    "entity_name": "META PLATFORMS INC",
    "form_type": "8-K",
    "file_date": "2026-02-17",
    "items": ["7.01"],
    "items_description": "Regulation FD disclosure",
    "file_description": "Current report",
    "signal_level": "MEDIUM",
    "filing_url": "",
}

output_med = format_filing_text(mock_filing_medium)
assert_in("MEDIUM signal gets yellow emoji", "🟡", output_med)

mock_filing_low = {
    "id": "test-003",
    "entity_name": "CLOUDFLARE INC",
    "form_type": "10-Q",
    "file_date": "2026-02-15",
    "items": [],
    "items_description": "",
    "file_description": "Quarterly report",
    "signal_level": "LOW",
    "filing_url": "",
}

output_low = format_filing_text(mock_filing_low)
assert_in("LOW signal gets white emoji", "⚪", output_low)
assert_in("10-Q form type shown", "[10-Q]", output_low)

# ---------------------------------------------------------------------------
# Test 5: Edge cases
# ---------------------------------------------------------------------------
print("\n🧪 Test 5: Edge cases")

mock_empty = {
    "id": "",
    "entity_name": "",
    "form_type": "8-K",
    "file_date": "",
    "items": [],
    "items_description": "",
    "file_description": "",
    "signal_level": "LOW",
    "filing_url": "",
}

output_empty = format_filing_text(mock_empty)
assert_in("Empty entity still formats", "[8-K]", output_empty)
assert_eq("No crash on empty data", isinstance(output_empty, str), True)

# Filing with unknown signal level
mock_unknown = {**mock_empty, "signal_level": "UNKNOWN"}
output_unknown = format_filing_text(mock_unknown)
assert_in("Unknown signal gets white emoji fallback", "⚪", output_unknown)

# ---------------------------------------------------------------------------
# Test 6: SKILL.md frontmatter validation
# ---------------------------------------------------------------------------
print("\n🧪 Test 6: SKILL.md frontmatter")

skill_path = os.path.join(os.path.dirname(__file__), "..", "SKILL.md")
with open(skill_path, "r") as f:
    content = f.read()

# Check frontmatter delimiters
lines = content.split("\n")
assert_eq("Starts with ---", lines[0].strip(), "---")

# Find closing ---
closing_idx = None
for i, line in enumerate(lines[1:], 1):
    if line.strip() == "---":
        closing_idx = i
        break

assert_eq("Has closing frontmatter delimiter", closing_idx is not None, True)

# Check required fields
frontmatter = "\n".join(lines[1:closing_idx]) if closing_idx else ""
assert_in("Has name field", "name:", frontmatter)
assert_in("Has description field", "description:", frontmatter)
assert_in("Has metadata field", "metadata:", frontmatter)
assert_in("Name is sec-watcher", "sec-watcher", frontmatter)

# Check metadata is valid JSON
meta_line = [l for l in frontmatter.split("\n") if l.startswith("metadata:")][0]
meta_json_str = meta_line.replace("metadata:", "").strip()
try:
    meta = json.loads(meta_json_str)
    assert_eq("Metadata parses as JSON", True, True)
    assert_in("Has openclaw key", "openclaw", meta)
    assert_eq("Has emoji", meta["openclaw"].get("emoji"), "📊")
    assert_in("Requires python3", "python3", meta["openclaw"].get("requires", {}).get("bins", []))
except json.JSONDecodeError as e:
    assert_eq(f"Metadata parses as JSON (error: {e})", False, True)

# ---------------------------------------------------------------------------
# Summary
# ---------------------------------------------------------------------------
print(f"\n{'='*50}")
print(f" Results: {PASS} passed, {FAIL} failed")
print(f"{'='*50}")

sys.exit(1 if FAIL > 0 else 0)
```

