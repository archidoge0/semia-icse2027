---
name: shipment-tracker
description: "Track packages across carriers (USPS, UPS, FedEx, DHL, Amazon, OnTrac, LaserShip). Use when: user asks about package status, adds a tracking number, wants delivery updates, or mentions shipments. Reads a markdown shipments file, auto-detects carrier from tracking number patterns, and checks status. Hybrid approach: tries direct HTTP first, recommends browser-use for JS-heavy carrier pages. ⚠️ Privacy: browser-use fallback sends tracking data to cloud services."
---

# Shipment Tracker

Track packages across multiple carriers from a markdown shipments file. Auto-detects carrier from tracking number patterns. Hybrid status checking: tries direct HTTP first, falls back to recommending browser-use for full tracking details.

## Shipments File Format

The skill reads a markdown file with a table of active shipments:

```markdown
# Active Shipments

| Order | Item | Carrier | Tracking | Link | Added |
|-------|------|---------|----------|------|-------|
| Acme #1234 | Widget | USPS | 9449050899562006763949 | [Track](https://...) | 2026-02-19 |
```

- **Carrier** and **Link** are optional — auto-detected from tracking number pattern
- Remove entries once delivered to keep the file clean
- Default location: `memory/shipments.md` in the workspace

## Usage

```bash
# Check all active shipments
python3 scripts/shipment_tracker.py memory/shipments.md

# JSON output for integrations
python3 scripts/shipment_tracker.py memory/shipments.md --format json

# Detect carrier from a tracking number
python3 scripts/shipment_tracker.py --detect 9449050899562006763949
```

## Carrier Detection

Automatically identifies carrier from tracking number patterns:

| Carrier | Pattern Examples |
|---------|-----------------|
| USPS | 92, 93, 94, 95 + 20-26 digits |
| UPS | 1Z + 16 alphanumeric |
| FedEx | 12, 15, or 20 digits; 7489 prefix |
| DHL | 10-11 digits or 3 letters + 7 digits |
| Amazon | TBA + 12+ digits |
| OnTrac | C or D + 14 digits |
| LaserShip | L + letter + 8+ digits |

## Status Checking (Hybrid)

1. **Direct HTTP** — Attempts to extract status from carrier tracking pages via urllib. Works for basic status on USPS and some other carriers.
2. **Browser-use fallback** — When HTTP fails or carriers use JS-heavy pages, the script provides the exact browser-use command to run.

When the script output includes `needs_browser_use: true`, it will provide a complete browser-use command:

```python
python3 -c "
import asyncio
from browser_use import Agent, Browser, ChatBrowserUse
async def main():
    browser = Browser(use_cloud=True)
    llm = ChatBrowserUse()
    agent = Agent(
        task='Go to <tracking_url> and extract the current tracking status, delivery date, and location',
        llm=llm, browser=browser
    )
    result = await agent.run(max_steps=10)
    print('TRACKING:', result)
asyncio.run(main())
"
```

This ensures reliable tracking across all carriers, even those with aggressive bot detection.

**When browser-use is needed:**
- UPS, FedEx, Amazon (heavily JS-based tracking pages)
- USPS when basic parsing fails (complex status updates)
- Any carrier with CAPTCHA or bot detection
- Sites that require user interaction or form submission

## Workflow

1. User provides a tracking number → run `--detect` to identify carrier
2. Add to `memory/shipments.md` with order details
3. Morning briefing or on-demand: run the script to check all shipments
4. For shipments needing browser-use:
   - **Non-sensitive packages:** Use the provided browser-use command
   - **Privacy-sensitive packages:** Manual browser check instead (data stays local)
5. When delivered: remove from the shipments file

**Privacy guidance:** For medical supplies, personal items, or confidential orders, consider manual tracking to avoid sending shipment details to cloud services.

## System Access

**Direct skill execution:**
- **File reads:** One markdown file (path provided as argument)
- **Network:** HTTPS GET to carrier tracking pages (e.g., `tools.usps.com`) — read-only, no authentication
- **No file writes, no subprocess calls, no shell execution**

**Browser-use fallback (privacy implications):**
When the skill recommends browser-use commands, **external data transmission occurs**:
- **Tracking numbers** and **order information** sent to cloud browser service
- **Package details** processed by external LLM (ChatBrowserUse)
- **Carrier tracking URLs** accessed via cloud infrastructure

**Privacy consideration:** Browser-use fallback involves third-party services that may log or process shipment data. For sensitive packages, consider manual browser tracking instead of the provided browser-use commands.

## Requirements

- Python 3.10+
- Outbound HTTPS access to carrier tracking sites
- browser-use (optional, for full tracking on JS-heavy sites)

## [Additional Markdown]

### README.md

# Shipment Tracker

[![ClawHub](https://img.shields.io/badge/ClawHub-shipment--tracker-blue)](https://clawhub.ai/pfrederiksen/shipment-tracker)
[![Version](https://img.shields.io/badge/version-1.0.0-green)]()

An [OpenClaw](https://openclaw.ai) skill for tracking packages across multiple carriers. Auto-detects carrier from tracking number patterns and checks delivery status using a hybrid approach (direct HTTP + browser-use fallback).

## Features

- 📦 **Multi-carrier** — USPS, UPS, FedEx, DHL, Amazon, OnTrac, LaserShip
- 🔍 **Auto-detection** — identifies carrier from tracking number pattern
- 🔗 **Tracking URLs** — generates correct tracking page link per carrier
- 🌐 **Hybrid status** — tries direct HTTP first, recommends browser-use for JS-heavy sites
- 📋 **Markdown format** — reads shipments from a simple markdown table
- 🔒 **Clean security** — no subprocess, no shell, no file writes, stdlib only

## Installation

```bash
clawhub install shipment-tracker
```

## Usage

```bash
# Check all active shipments
python3 scripts/shipment_tracker.py memory/shipments.md

# JSON output
python3 scripts/shipment_tracker.py memory/shipments.md --format json

# Detect carrier from tracking number
python3 scripts/shipment_tracker.py --detect 1Z999AA10123456784
```

## Requirements

- Python 3.10+
- Outbound HTTPS to carrier tracking sites
- browser-use (optional, for full tracking on JS-heavy sites)

## License

MIT

## Links

- [ClawHub](https://clawhub.ai/pfrederiksen/shipment-tracker)
- [OpenClaw](https://openclaw.ai)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "pfrederiksen",
  "slug": "shipment-tracker",
  "displayName": "Shipment Tracker",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1771887291233,
    "commit": "https://github.com/openclaw/skills/commit/fb1e1b6e260b3f574b0d18988933980ef4ac8f95"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1771887023329,
      "commit": "https://github.com/openclaw/skills/commit/26954de38fcde53f50ed29b1ded416fd4ee80669"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1771705685438,
      "commit": "https://github.com/openclaw/skills/commit/bd3e75f489fc657be0c2a4f77fa1ea0ea1f117c9"
    }
  ]
}
```

### scripts/shipment_tracker.py

```python
#!/usr/bin/env python3
"""
Shipment Tracker

Track packages across multiple carriers by reading a shipments markdown file.
Detects carrier from tracking number patterns and checks status via carrier
tracking pages using urllib (no browser needed for basic status).

Read-only on the shipments file — does not modify it. The agent handles
updates (marking delivered, removing entries) based on the output.

Usage:
    python3 shipment_tracker.py /path/to/shipments.md
    python3 shipment_tracker.py /path/to/shipments.md --format json
    python3 shipment_tracker.py --detect 9449050899562006763949

Carriers supported:
    USPS, UPS, FedEx, DHL, Amazon, OnTrac, LaserShip

No subprocess calls. No shell execution. No file writes.
Network: HTTPS GET to carrier tracking pages only.
"""

import json
import re
import sys
import urllib.request
import urllib.error
from pathlib import Path
from typing import NamedTuple


class Shipment(NamedTuple):
    order: str
    item: str
    carrier: str
    tracking: str
    link: str
    added: str


# Carrier detection patterns (order matters — more specific first)
_CARRIER_PATTERNS: list[tuple[str, re.Pattern]] = [
    ("USPS", re.compile(r"^(94|93|92|94\d{18,22}|7\d{19}|82\d{8})$")),
    ("USPS", re.compile(r"^(9[2-5]\d{20,26})$")),
    ("UPS", re.compile(r"^1Z[A-Z0-9]{16}$", re.IGNORECASE)),
    ("FedEx", re.compile(r"^(\d{12}|\d{15}|\d{20}|96\d{20}|61\d{18})$")),
    ("FedEx", re.compile(r"^7489\d{16}$")),
    ("DHL", re.compile(r"^\d{10,11}$")),
    ("DHL", re.compile(r"^[A-Z]{3}\d{7}$", re.IGNORECASE)),
    ("Amazon", re.compile(r"^TBA\d{12,}$", re.IGNORECASE)),
    ("OnTrac", re.compile(r"^(C|D)\d{14}$")),
    ("LaserShip", re.compile(r"^L[A-Z]\d{8,}$", re.IGNORECASE)),
]

# Carrier tracking URL templates
_TRACKING_URLS: dict[str, str] = {
    "USPS": "https://tools.usps.com/go/TrackConfirmAction.action?tLabels={tracking}",
    "UPS": "https://www.ups.com/track?tracknum={tracking}",
    "FedEx": "https://www.fedex.com/fedextrack/?trknbr={tracking}",
    "DHL": "https://www.dhl.com/us-en/home/tracking/tracking-parcel.html?submit=1&tracking-id={tracking}",
    "Amazon": "https://track.amazon.com/tracking/{tracking}",
    "OnTrac": "https://www.ontrac.com/tracking/?number={tracking}",
    "LaserShip": "https://www.lasership.com/track/{tracking}",
}


def detect_carrier(tracking: str) -> str | None:
    """Detect carrier from tracking number pattern."""
    clean = tracking.strip().replace(" ", "")
    for carrier, pattern in _CARRIER_PATTERNS:
        if pattern.match(clean):
            return carrier
    return None


def get_tracking_url(carrier: str, tracking: str) -> str:
    """Generate the tracking URL for a carrier and tracking number."""
    template = _TRACKING_URLS.get(carrier)
    if template:
        return template.format(tracking=tracking)
    return ""


def parse_shipments_file(path: str) -> list[Shipment]:
    """Parse a markdown shipments file with a table format.

    Expected format:
    | Order | Item | Carrier | Tracking | Link | Added |
    |-------|------|---------|----------|------|-------|
    | ... | ... | ... | ... | ... | ... |
    """
    shipments: list[Shipment] = []
    try:
        text = Path(path).read_text(encoding="utf-8")
    except (FileNotFoundError, PermissionError) as e:
        print(f"Error reading shipments file: {e}", file=sys.stderr)
        return shipments

    lines = text.strip().split("\n")
    header_found = False
    col_indices: dict[str, int] = {}

    for line in lines:
        line = line.strip()
        if not line.startswith("|"):
            continue

        cells = [c.strip() for c in line.split("|")[1:-1]]  # skip empty first/last from split

        # Skip separator rows
        if all(re.match(r"^[-:]+$", c) for c in cells):
            continue

        # Detect header row
        if not header_found:
            lower_cells = [c.lower() for c in cells]
            for i, cell in enumerate(lower_cells):
                if "order" in cell:
                    col_indices["order"] = i
                elif "item" in cell:
                    col_indices["item"] = i
                elif "carrier" in cell:
                    col_indices["carrier"] = i
                elif "tracking" in cell:
                    col_indices["tracking"] = i
                elif "link" in cell:
                    col_indices["link"] = i
                elif "added" in cell or "date" in cell:
                    col_indices["added"] = i
            header_found = True
            continue

        # Parse data rows
        if header_found and len(cells) >= 2:
            def get_col(name: str, default: str = "") -> str:
                idx = col_indices.get(name)
                if idx is not None and idx < len(cells):
                    return cells[idx]
                return default

            tracking = get_col("tracking")
            carrier = get_col("carrier")
            link_raw = get_col("link")

            # Extract URL from markdown link syntax [text](url)
            link_match = re.search(r"\[.*?\]\((.*?)\)", link_raw)
            link = link_match.group(1) if link_match else link_raw

            # Auto-detect carrier if not specified
            if not carrier and tracking:
                carrier = detect_carrier(tracking) or "Unknown"

            # Auto-generate tracking link if not provided
            if not link and tracking and carrier:
                link = get_tracking_url(carrier, tracking)

            if tracking:
                shipments.append(Shipment(
                    order=get_col("order"),
                    item=get_col("item"),
                    carrier=carrier,
                    tracking=tracking,
                    link=link,
                    added=get_col("added"),
                ))

    return shipments


def check_usps_status(tracking: str) -> dict | None:
    """Try to get USPS status via their tracking page.

    Returns basic status info or None if unable to parse.
    This is a best-effort approach — USPS pages are JS-heavy,
    so this may only work for basic status extraction.
    For full tracking history, use browser-use.
    """
    url = f"https://tools.usps.com/go/TrackConfirmAction.action?tLabels={tracking}"
    try:
        req = urllib.request.Request(url, headers={
            "User-Agent": "Mozilla/5.0 (compatible; shipment-tracker/1.0)",
            "Accept": "text/html",
        })
        with urllib.request.urlopen(req, timeout=15) as resp:
            html = resp.read().decode("utf-8", errors="replace")

            # Try to extract status from meta tags or structured data
            status_match = re.search(
                r'class="[^"]*delivery_status[^"]*"[^>]*>([^<]+)', html
            )
            if status_match:
                return {"status": status_match.group(1).strip(), "source": "web"}

            # Try tracking banner
            banner_match = re.search(
                r'class="[^"]*tb-status[^"]*"[^>]*>([^<]+)', html
            )
            if banner_match:
                return {"status": banner_match.group(1).strip(), "source": "web"}

            return None
    except (urllib.error.URLError, OSError):
        return None


def check_status(shipment: Shipment) -> dict:
    """Check tracking status for a shipment.

    Strategy:
    1. Try basic HTTP request first (fast, VirusTotal-compliant)
    2. If HTTP fails, provide structured guidance for browser-use fallback
    """
    result = {
        "order": shipment.order,
        "item": shipment.item,
        "carrier": shipment.carrier,
        "tracking": shipment.tracking,
        "tracking_url": shipment.link or get_tracking_url(shipment.carrier, shipment.tracking),
        "added": shipment.added,
        "status": None,
        "method": None,
        "needs_browser_use": False,
    }

    # Try basic HTTP check first (carrier-specific)
    carrier_base = shipment.carrier.split()[0].upper() if shipment.carrier else ""
    
    if carrier_base == "USPS":
        usps_status = check_usps_status(shipment.tracking)
        if usps_status:
            result["status"] = usps_status["status"]
            result["method"] = "http"
            return result
    
    # TODO: Add basic HTTP checks for other carriers (UPS, FedEx, etc.)
    
    # HTTP method failed or not implemented for this carrier
    result["status"] = "Needs browser-use check"
    result["method"] = "manual"
    result["needs_browser_use"] = True
    result["browser_use_command"] = f"""python3 -c "
import asyncio
from browser_use import Agent, Browser, ChatBrowserUse
async def main():
    browser = Browser(use_cloud=True)
    llm = ChatBrowserUse()
    agent = Agent(
        task='Go to {result["tracking_url"]} and extract the current tracking status, delivery date, and location',
        llm=llm, browser=browser
    )
    result = await agent.run(max_steps=10)
    print('TRACKING:', result)
asyncio.run(main())
\""""
    
    return result


def main() -> None:
    output_format = "text"
    detect_mode = False
    shipments_path = None

    args = sys.argv[1:]
    i = 0
    while i < len(args):
        if args[i] == "--format" and i + 1 < len(args):
            output_format = args[i + 1]
            i += 2
        elif args[i] == "--detect" and i + 1 < len(args):
            detect_mode = True
            tracking_num = args[i + 1]
            i += 2
        else:
            shipments_path = args[i]
            i += 1

    # Carrier detection mode
    if detect_mode:
        carrier = detect_carrier(tracking_num)
        url = get_tracking_url(carrier, tracking_num) if carrier else ""
        result = {
            "tracking": tracking_num,
            "carrier": carrier or "Unknown",
            "tracking_url": url,
        }
        if output_format == "json":
            print(json.dumps(result, indent=2))
        else:
            print(f"Tracking: {tracking_num}")
            print(f"Carrier:  {carrier or 'Unknown'}")
            if url:
                print(f"URL:      {url}")
        return

    # Shipment tracking mode
    if not shipments_path:
        print("Usage: shipment_tracker.py <shipments.md> [--format json]", file=sys.stderr)
        print("       shipment_tracker.py --detect <tracking_number>", file=sys.stderr)
        sys.exit(1)

    shipments = parse_shipments_file(shipments_path)

    if not shipments:
        result = {"shipments": [], "count": 0}
        if output_format == "json":
            print(json.dumps(result, indent=2))
        else:
            print("No active shipments found.")
        return

    results = []
    for s in shipments:
        status = check_status(s)
        results.append(status)

    browser_use_count = sum(1 for r in results if r.get("needs_browser_use", False))
    
    output = {
        "shipments": results,
        "count": len(results),
        "needs_browser_use_count": browser_use_count,
    }

    if output_format == "json":
        print(json.dumps(output, indent=2))
    else:
        print(f"📦 {len(results)} active shipment(s)")
        if browser_use_count > 0:
            print(f"🌐 {browser_use_count} need(s) browser-use for detailed tracking")
        print()
        
        for r in results:
            print(f"  {r['item'] or r['order'] or 'Package'}")
            print(f"    Carrier:  {r['carrier']}")
            print(f"    Tracking: {r['tracking']}")
            print(f"    Status:   {r['status']}")
            print(f"    Method:   {r.get('method', 'unknown')}")
            print(f"    URL:      {r['tracking_url']}")
            
            if r.get("needs_browser_use"):
                print(f"    🌐 Browser-use command:")
                print(f"        {r.get('browser_use_command', '').strip()}")
            print()


if __name__ == "__main__":
    main()
```

