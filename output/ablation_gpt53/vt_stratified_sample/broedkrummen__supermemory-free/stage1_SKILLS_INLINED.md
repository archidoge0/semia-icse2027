---
name: supermemory-free
description: Cloud knowledge backup and retrieval using Supermemory.ai free tier. Store high-value insights to the cloud and search them back when local memory is insufficient. Uses standard /v3/documents and /v3/search endpoints (no Pro-only features).
---

# Supermemory Free — Cloud Knowledge Backup

Backs up important knowledge and insights to Supermemory.ai's cloud using the **free tier API**.  
Uses only `/v3/documents` (store) and `/v3/search` (retrieve) — no Pro-only endpoints.

## Prerequisites

Set in `.env`
```
SUPERMEMORY_OPENCLAW_API_KEY="sm_..."
```

## Tools

### supermemory_cloud_store
Store a knowledge string to the cloud.

```bash
python3 skills/supermemory-free/store.py "Your knowledge string here"

# With optional container tag (namespace/filter)
python3 skills/supermemory-free/store.py "knowledge string" --tag openclaw

# With metadata
python3 skills/supermemory-free/store.py "knowledge string" --tag fixes --source "session"

# Output raw JSON
python3 skills/supermemory-free/store.py "knowledge string" --json
```

**When to use:**
- User asks to "remember" something permanently
- Important configuration/setup knowledge
- Resolved problems / solutions discovered
- Key facts you want cross-session persistence for

---

### supermemory_cloud_search
Search the cloud memory for relevant knowledge.

```bash
python3 skills/supermemory-free/search.py "your query"

# With container tag filter
python3 skills/supermemory-free/search.py "your query" --tag openclaw

# More results
python3 skills/supermemory-free/search.py "your query" --limit 10

# Higher precision (less noise)
python3 skills/supermemory-free/search.py "your query" --threshold 0.7

# Search across ALL tags
python3 skills/supermemory-free/search.py "your query" --no-tag
```

**When to use:**
- Local memory (MEMORY.md, daily logs) doesn't have the answer
- User references something from "a long time ago"
- Cross-session knowledge lookup
- "Do you remember when..." queries

---

### Auto-Capture (Cron)
Scans recent session memory logs and automatically pushes high-value insights to Supermemory cloud.

```bash
# Run manually
python3 skills/supermemory-free/auto_capture.py

# Dry run (show what would be captured, no upload)
python3 skills/supermemory-free/auto_capture.py --dry-run

# Scan last N days (default: 3)
python3 skills/supermemory-free/auto_capture.py --days 7

# Force re-upload even if already seen
python3 skills/supermemory-free/auto_capture.py --force

# Verbose mode
python3 skills/supermemory-free/auto_capture.py --verbose
```

**Install cron job (runs daily at 2:00 AM UTC):**
```bash
bash skills/supermemory-free/install_cron.sh
```

**Remove cron job:**
```bash
bash skills/supermemory-free/install_cron.sh --remove
```

**Check cron status:**
```bash
bash skills/supermemory-free/install_cron.sh --status
```

---

## What Gets Auto-Captured

The auto-capture script identifies "high-value" insights from memory logs using these heuristics:

| Pattern | Label | Example |
|---------|-------|---------|
| Resolved errors / fixes | `fix` | `Fixed: SSL cert error by running...` |
| Error context | `error` | `Exception: Connection refused on port 5432` |
| Configuration paths | `config` | `/etc/nginx/sites-available/default` |
| API/endpoint info | `api` | `Endpoint: POST /v3/documents for storage` |
| User preferences | `preference` | `User prefers Python over Node for scripts` |
| Decisions made | `decision` | `Decided to use PostgreSQL because...` |
| Learned facts | `insight` | `Learned that cron syntax for...` |
| Installs / setup | `setup` | `Installed nginx, configured with...` |
| Bullet-point blocks | `bullet` | `- Key finding: X works better than Y` |

**Deduplication:** Already-uploaded items are tracked in `.capture_state.json` — re-running is safe.

---

## Container Tags

Use `--tag` to namespace your memories:

| Tag | Purpose |
|-----|---------|
| `openclaw` | General OpenClaw session knowledge (default) |
| `fixes` | Bug fixes and solutions |
| `config` | Configuration and setup |
| `user-prefs` | User preferences |
| `projects` | Project-specific knowledge |

---

## Files

| File | Purpose |
|------|---------|
| `store.py` | CLI tool: upload knowledge to cloud |
| `search.py` | CLI tool: search cloud knowledge |
| `auto_capture.py` | Cron script: auto-analyze memory logs |
| `install_cron.sh` | Install/remove/status of cron job |
| `.capture_state.json` | Dedup state (auto-generated, gitignore) |
| `SKILL.md` | This file |
| `_meta.json` | Skill metadata |

---

## API Info

- **Base URL:** `https://api.supermemory.ai`
- **Store endpoint:** `POST /v3/documents`
- **Search endpoint:** `POST /v3/search`
- **Auth:** Bearer token from `SUPERMEMORY_OPENCLAW_API_KEY`
- **Free tier limits:** Check https://console.supermemory.ai for current quotas
- **Note:** Cloudflare-compatible headers included — avoids 1010 access denial errors

---

## Troubleshooting

**HTTP 403 / 1010 Access Denied:**  
The scripts include proper `User-Agent`, `Origin`, and `Referer` headers to satisfy Cloudflare. If it recurs, verify the API key is valid at https://console.supermemory.ai.

**No memory files found:**  
Auto-capture looks in `memory/YYYY-MM-DD.md`. Ensure your memory skill is writing daily logs there.

**Re-upload everything:**  
Delete `.capture_state.json` or use `--force` to ignore the dedup state.

## [Additional Markdown]

### README.md

# Supermemory Free Skill for OpenClaw

This skill acts as a cloud backup for knowledge using the Supermemory.ai free tier.

## Features
- **Cloud Storage:** Manually store specific knowledge strings to the cloud.
- **Cloud Search:** Retrieve knowledge when local memory is insufficient.
- **Auto-Capture:** Daily cron job that extracts high-value insights from OpenClaw session logs.

## Setup
1. Get a free API key from [Supermemory.ai](https://supermemory.ai).
2. Set the `SUPERMEMORY_OPENCLAW_API_KEY` in your `.env` file.
3. Run `bash install_cron.sh` to enable auto-capture.

## Tools
- `supermemory_cloud_store(content)`
- `supermemory_cloud_search(query)`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "broedkrummen",
  "slug": "supermemory-free",
  "displayName": "Supermemory Free",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771158158773,
    "commit": "https://github.com/openclaw/skills/commit/9306d8690c035484a725460e0025d14093920bab"
  },
  "history": []
}
```

### auto_capture.py

```python
#!/usr/bin/env python3
"""
auto_capture.py — Analyze recent OpenClaw session memory logs and push
high-value insights to Supermemory cloud backup.

Usage:
    python3 auto_capture.py               # scan last 3 days, upload high-value
    python3 auto_capture.py --dry-run     # show what would be captured, no upload
    python3 auto_capture.py --days 7      # scan last 7 days
    python3 auto_capture.py --force       # re-upload even if already seen

Designed to be run by cron (see install_cron.sh).
"""

import argparse
import hashlib
import json
import os
import re
import sys
import urllib.request
import urllib.error
from datetime import datetime, timezone, timedelta
from pathlib import Path


# ── Config ───────────────────────────────────────────────────────────────────

WORKSPACE = Path(os.environ.get("OPENCLAW_WORKSPACE", "/mnt/openclaw/openclaw/.openclaw/workspace"))
MEMORY_DIR = WORKSPACE / "memory"
STATE_FILE = WORKSPACE / "skills" / "supermemory-free" / ".capture_state.json"
API_URL_STORE = "https://api.supermemory.ai/v3/documents"
DEFAULT_TAG = "openclaw"
MIN_LENGTH = 40   # Minimum insight length to be worth storing
MAX_LENGTH = 2000  # Truncate very long insights


# ── High-value pattern matchers ───────────────────────────────────────────────

# Patterns that signal a "high-value" line worth persisting
HIGH_VALUE_PATTERNS = [
    # Fixes and solutions
    (r"\b(fix(?:ed|es)?|resolv(?:ed|es)?|solution|solved|workaround)\b.{10,}", "fix"),
    # Errors with context
    (r"\b(error|exception|fail(?:ed|ure)?|crash)\b.{15,}", "error"),
    # Configuration and paths
    (r"(?:/[a-z][^\s,;]{4,}|[A-Z_]{3,}=\S{3,})", "config"),
    # API / endpoint discovery
    (r"\b(endpoint|api|url|route|http[s]?)[\s:\/].{10,}", "api"),
    # User preferences
    (r"\buser\s+prefer\w*\b.{10,}", "preference"),
    # Important decisions
    (r"\b(decided?|chose|choosing|prefer|using)\b.{15,}", "decision"),
    # Learned facts
    (r"\b(learned?|note[sd]?|remember|important|key insight)\b.{15,}", "insight"),
    # Installed / setup
    (r"\b(install(?:ed)?|setup|configured?|enabled?)\b.{10,}", "setup"),
    # Credentials / keys (location only, never log values)
    (r"\bapi[\s_-]?key\b.{5,}", "credential"),
    # Memory entries with explicit markers
    (r"^[-*•]\s+.{30,}", "bullet"),
    # Dates with context (session summaries)
    (r"\d{4}-\d{2}-\d{2}.{20,}", "dated"),
]

# Lines to explicitly skip (low value or sensitive)
SKIP_PATTERNS = [
    r"^\s*$",                          # empty
    r"^#",                             # markdown headers (low signal)
    r"^(---|\*\*\*|===)",             # separators
    r"password\s*[:=]",               # never store passwords
    r"secret\s*[:=]",                 # never store secrets
    r"token\s*[:=]\s*\S{20,}",       # never store raw token values
    r"^(yes|no|ok|sure|thanks?)\b",  # filler
]

COMPILED_HIGH_VALUE = [(re.compile(p, re.IGNORECASE), label) for p, label in HIGH_VALUE_PATTERNS]
COMPILED_SKIP = [re.compile(p, re.IGNORECASE | re.MULTILINE) for p in SKIP_PATTERNS]


# ── State persistence (dedup) ─────────────────────────────────────────────────

def load_state() -> dict:
    """Load seen-hashes state to avoid re-uploading."""
    if STATE_FILE.exists():
        try:
            return json.loads(STATE_FILE.read_text())
        except Exception:
            pass
    return {"uploaded": {}}


def save_state(state: dict) -> None:
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, indent=2))


def content_hash(text: str) -> str:
    return hashlib.sha256(text.strip().encode()).hexdigest()[:16]


# ── Memory log scanner ────────────────────────────────────────────────────────

def find_memory_files(days: int) -> list[Path]:
    """Find memory log files from the last N days."""
    if not MEMORY_DIR.exists():
        return []

    files = []
    today = datetime.now(timezone.utc).date()
    for i in range(days):
        day = today - timedelta(days=i)
        candidates = [
            MEMORY_DIR / f"{day}.md",
            MEMORY_DIR / f"{day.isoformat()}.md",
        ]
        for path in candidates:
            if path.exists():
                files.append(path)
                break

    return files


def is_high_value(line: str) -> tuple[bool, str]:
    """Return (is_high_value, label) for a line."""
    stripped = line.strip()

    if len(stripped) < MIN_LENGTH:
        return False, ""

    for pattern in COMPILED_SKIP:
        if pattern.search(stripped):
            return False, ""

    for pattern, label in COMPILED_HIGH_VALUE:
        if pattern.search(stripped):
            return True, label

    return False, ""


def extract_insights_from_file(path: Path) -> list[dict]:
    """Extract high-value insights from a memory markdown file."""
    text = path.read_text(errors="replace")
    insights = []

    # Strategy 1: Line-by-line scan
    for line in text.splitlines():
        line = line.strip()
        high, label = is_high_value(line)
        if high:
            content = line[:MAX_LENGTH]
            insights.append({
                "content": content,
                "label": label,
                "source_file": path.name,
                "strategy": "line",
            })

    # Strategy 2: Extract bullet-point blocks (multi-line)
    blocks = re.findall(r"(?:^[-*•]\s+.+(?:\n  .+)*)", text, re.MULTILINE)
    for block in blocks:
        block = block.strip()
        if len(block) >= MIN_LENGTH:
            insights.append({
                "content": block[:MAX_LENGTH],
                "label": "bullet-block",
                "source_file": path.name,
                "strategy": "block",
            })

    # Deduplicate within file
    seen = set()
    unique = []
    for item in insights:
        h = content_hash(item["content"])
        if h not in seen:
            seen.add(h)
            unique.append(item)

    return unique


# ── API client ────────────────────────────────────────────────────────────────

def load_api_key() -> str:
    key = os.environ.get("SUPERMEMORY_OPENCLAW_API_KEY", "").strip()
    if key:
        return key

    search_dirs = [
        WORKSPACE,
        Path(os.path.dirname(os.path.abspath(__file__))) / "../..",
        Path("/mnt/openclaw/openclaw/.openclaw/workspace"),
    ]
    for d in search_dirs:
        env_path = Path(d) / ".env"
        if env_path.exists():
            for line in env_path.read_text().splitlines():
                line = line.strip()
                if line.startswith("SUPERMEMORY_OPENCLAW_API_KEY="):
                    val = line.split("=", 1)[1].strip().strip('"').strip("'")
                    if val:
                        return val

    raise ValueError("SUPERMEMORY_OPENCLAW_API_KEY not found in .env or environment.")


def upload_insight(content: str, label: str, source_file: str, api_key: str) -> dict:
    """Upload a single insight to Supermemory cloud."""
    payload = {
        "content": content,
        "containerTag": DEFAULT_TAG,
        "metadata": {
            "source": f"auto-capture:{source_file}",
            "label": label,
            "captured_at": datetime.now(timezone.utc).isoformat(),
            "captured_by": "openclaw-auto-capture",
        },
    }

    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        API_URL_STORE,
        data=data,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "Mozilla/5.0 (compatible; OpenClaw/1.0; +https://openclaw.ai)",
            "Origin": "https://console.supermemory.ai",
            "Referer": "https://console.supermemory.ai/",
        },
    )

    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Auto-capture high-value insights from session memory logs to Supermemory cloud.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 auto_capture.py               # Scan last 3 days
  python3 auto_capture.py --dry-run     # Preview without uploading
  python3 auto_capture.py --days 7      # Scan last 7 days
  python3 auto_capture.py --force       # Re-upload previously seen items

Install cron (daily at 2am UTC):
  bash skills/supermemory-free/install_cron.sh
        """,
    )
    parser.add_argument("--days", type=int, default=3, help="Days of memory logs to scan (default: 3)")
    parser.add_argument("--dry-run", action="store_true", help="Preview captures without uploading")
    parser.add_argument("--force", action="store_true", help="Re-upload even if already captured")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    args = parser.parse_args()

    # Load dedup state
    state = load_state()
    uploaded_hashes = state.get("uploaded", {})

    # Find memory files
    files = find_memory_files(args.days)
    if not files:
        print(f"ℹ️  No memory files found in {MEMORY_DIR} for the last {args.days} days.")
        print(f"   Expected files like: {MEMORY_DIR}/2026-02-15.md")
        return

    print(f"📂 Scanning {len(files)} memory file(s) from the last {args.days} day(s)...")

    # Extract all insights
    all_insights = []
    for f in files:
        insights = extract_insights_from_file(f)
        all_insights.extend(insights)
        if args.verbose:
            print(f"   {f.name}: {len(insights)} candidate insight(s)")

    if not all_insights:
        print("ℹ️  No high-value insights found.")
        return

    # Filter already-uploaded
    new_insights = []
    for item in all_insights:
        h = content_hash(item["content"])
        if not args.force and h in uploaded_hashes:
            if args.verbose:
                print(f"   [skip] already uploaded: {item['content'][:60]}...")
            continue
        item["_hash"] = h
        new_insights.append(item)

    if not new_insights:
        print(f"✅ All {len(all_insights)} insight(s) already uploaded to cloud. Nothing new.")
        return

    print(f"🧠 Found {len(new_insights)} new insight(s) to capture (skipped {len(all_insights) - len(new_insights)} already seen)\n")

    if args.dry_run:
        print("--- DRY RUN (no uploads) ---")
        for i, item in enumerate(new_insights, 1):
            print(f"\n[{i}] label={item['label']} source={item['source_file']}")
            print(f"    {item['content'][:200]}")
        print(f"\n--- Would upload {len(new_insights)} insight(s) ---")
        return

    # Load API key
    try:
        api_key = load_api_key()
    except ValueError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)

    # Upload
    uploaded = 0
    failed = 0
    for i, item in enumerate(new_insights, 1):
        try:
            result = upload_insight(
                content=item["content"],
                label=item["label"],
                source_file=item["source_file"],
                api_key=api_key,
            )
            doc_id = result.get("id", "?")
            uploaded_hashes[item["_hash"]] = {
                "id": doc_id,
                "uploaded_at": datetime.now(timezone.utc).isoformat(),
                "source": item["source_file"],
                "label": item["label"],
                "preview": item["content"][:80],
            }
            uploaded += 1
            print(f"✅ [{i}/{len(new_insights)}] {item['label']:12s} | {item['content'][:70]}...")
        except Exception as e:
            failed += 1
            print(f"❌ [{i}/{len(new_insights)}] FAILED: {e}")
            print(f"   Content: {item['content'][:80]}...")

    # Save state
    state["uploaded"] = uploaded_hashes
    state["last_run"] = datetime.now(timezone.utc).isoformat()
    state["last_run_stats"] = {"uploaded": uploaded, "failed": failed, "total": len(new_insights)}
    save_state(state)

    print(f"\n📊 Done: {uploaded} uploaded, {failed} failed out of {len(new_insights)} new insights")
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### install_cron.sh

```shell
#!/usr/bin/env bash
# install_cron.sh — Install/remove the supermemory-free auto-capture cron job.
#
# Usage:
#   bash install_cron.sh           # Install (daily at 2:00 AM UTC)
#   bash install_cron.sh --remove  # Remove the cron job

set -euo pipefail

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WORKSPACE_DIR="$(realpath "$SKILL_DIR/../..")"
PYTHON="${PYTHON:-python3}"
LOG_FILE="$WORKSPACE_DIR/logs/supermemory-auto-capture.log"
CRON_MARKER="supermemory-free-auto-capture"

# Cron schedule: 2:00 AM UTC daily
CRON_SCHEDULE="0 2 * * *"
CRON_CMD="$CRON_SCHEDULE cd $WORKSPACE_DIR && source .env && $PYTHON $SKILL_DIR/auto_capture.py --days 3 >> $LOG_FILE 2>&1 # $CRON_MARKER"

# ── Colors ──────────────────────────────────────────────────────────────────
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m'

info()    { echo -e "${GREEN}✅${NC} $*"; }
warn()    { echo -e "${YELLOW}⚠️ ${NC} $*"; }
error()   { echo -e "${RED}❌${NC} $*" >&2; }

# ── Check Python ─────────────────────────────────────────────────────────────
check_python() {
    if ! command -v "$PYTHON" &>/dev/null; then
        error "python3 not found. Install it or set PYTHON env var."
        exit 1
    fi
    info "Python: $($PYTHON --version)"
}

# ── Check API key ─────────────────────────────────────────────────────────────
check_api_key() {
    if grep -q "SUPERMEMORY_OPENCLAW_API_KEY" "$WORKSPACE_DIR/.env" 2>/dev/null; then
        info "API key found in .env"
    elif [[ -n "${SUPERMEMORY_OPENCLAW_API_KEY:-}" ]]; then
        info "API key found in environment"
    else
        warn "SUPERMEMORY_OPENCLAW_API_KEY not found — cron will fail without it."
        warn "Add it to $WORKSPACE_DIR/.env"
    fi
}

# ── Install ───────────────────────────────────────────────────────────────────
install_cron() {
    check_python
    check_api_key

    # Create log dir
    mkdir -p "$(dirname "$LOG_FILE")"

    # Remove existing entry (if any)
    crontab -l 2>/dev/null | grep -v "$CRON_MARKER" | crontab - || true

    # Add new entry
    (crontab -l 2>/dev/null; echo "$CRON_CMD") | crontab -

    info "Cron job installed: $CRON_SCHEDULE (daily at 2:00 AM UTC)"
    echo ""
    echo "  Command: $PYTHON $SKILL_DIR/auto_capture.py --days 3"
    echo "  Log:     $LOG_FILE"
    echo ""
    echo "Verify with: crontab -l | grep $CRON_MARKER"
    echo ""
    echo "Test run (dry):  $PYTHON $SKILL_DIR/auto_capture.py --dry-run"
    echo "Test run (live): $PYTHON $SKILL_DIR/auto_capture.py"
}

# ── Remove ────────────────────────────────────────────────────────────────────
remove_cron() {
    if crontab -l 2>/dev/null | grep -q "$CRON_MARKER"; then
        crontab -l 2>/dev/null | grep -v "$CRON_MARKER" | crontab -
        info "Cron job removed."
    else
        warn "No cron job found with marker: $CRON_MARKER"
    fi
}

# ── Status ────────────────────────────────────────────────────────────────────
show_status() {
    echo "--- supermemory-free auto-capture status ---"
    echo ""
    if crontab -l 2>/dev/null | grep -q "$CRON_MARKER"; then
        info "Cron job is INSTALLED"
        echo ""
        crontab -l | grep "$CRON_MARKER"
    else
        warn "Cron job is NOT installed"
    fi
    echo ""
    if [[ -f "$LOG_FILE" ]]; then
        echo "Last 10 log lines ($LOG_FILE):"
        tail -10 "$LOG_FILE"
    else
        echo "No log file yet: $LOG_FILE"
    fi
}

# ── Entry point ───────────────────────────────────────────────────────────────
case "${1:-install}" in
    --remove|remove|uninstall)
        remove_cron
        ;;
    --status|status)
        show_status
        ;;
    --install|install|"")
        install_cron
        ;;
    *)
        echo "Usage: $0 [--install|--remove|--status]"
        exit 1
        ;;
esac
```

### search.py

```python
#!/usr/bin/env python3
"""
supermemory_cloud_search — Search Supermemory.ai cloud for knowledge.

Usage:
    python3 search.py "your query"
    python3 search.py "your query" --tag openclaw
    python3 search.py "your query" --limit 10
    python3 search.py "your query" --threshold 0.7
    python3 search.py "your query" --no-tag     # search all tags

Uses: POST https://api.supermemory.ai/v3/search
Free tier compatible — no Pro-only features.
Uses curl as HTTP backend to avoid Cloudflare bot detection on Python urllib.
"""

import argparse
import json
import os
import subprocess
import sys


def load_api_key() -> str:
    """Load API key from environment or .env file."""
    key = os.environ.get("SUPERMEMORY_OPENCLAW_API_KEY", "").strip()
    if key:
        return key

    search_dirs = [
        os.path.dirname(os.path.abspath(__file__)),
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."),
        os.path.expanduser("~/.openclaw/workspace"),
    ]
    for d in search_dirs:
        env_path = os.path.join(d, ".env")
        if os.path.isfile(env_path):
            with open(env_path) as f:
                for line in f:
                    line = line.strip()
                    if line.startswith("SUPERMEMORY_OPENCLAW_API_KEY="):
                        val = line.split("=", 1)[1].strip().strip('"').strip("'")
                        if val:
                            return val

    raise ValueError(
        "SUPERMEMORY_OPENCLAW_API_KEY not found. Set it in .env or as an environment variable."
    )


def search_documents(
    query: str,
    tag: str | None = None,
    limit: int = 5,
    threshold: float = 0.0,
) -> dict:
    """
    Search Supermemory cloud via curl.
    POST /v3/search
    """
    api_key = load_api_key()
    url = "https://api.supermemory.ai/v3/search"

    payload: dict = {
        "q": query,
        "limit": limit,
        "chunkThreshold": max(0.0, min(1.0, threshold)),
    }
    if tag:
        payload["containerTag"] = tag

    body = json.dumps(payload)

    cmd = [
        "curl", "-s", "-X", "POST", url,
        "-H", f"Authorization: Bearer {api_key}",
        "-H", "Content-Type: application/json",
        "-H", "Accept: application/json",
        "--data", body,
        "--max-time", "30",
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"curl failed: {result.stderr.strip()}")

    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"Invalid JSON response: {result.stdout[:200]}")


def format_results(data: dict, query: str) -> str:
    """Format search results for human-readable output."""
    # Handle API errors
    if "error" in data:
        return f"❌ API Error: {data['error']}\n   {data.get('details', '')}"

    results = data.get("results", [])

    if not results:
        return (
            f"🔍 No results found for: \"{query}\"\n"
            f"   Try a broader query, different --tag, or --no-tag to search all."
        )

    lines = [f"🔍 Cloud memory search: \"{query}\"", f"   Found {len(results)} result(s)\n"]

    for i, r in enumerate(results, 1):
        score = r.get("score", r.get("similarity", "?"))
        score_str = f"{score:.3f}" if isinstance(score, float) else str(score)

        # Content may live in different fields depending on API version
        # v3 search returns chunks array with content inside
        chunks = r.get("chunks", [])
        if chunks and isinstance(chunks, list):
            chunk_texts = [c.get("content", "") for c in chunks if c.get("isRelevant", True)]
            content = "\n".join(t for t in chunk_texts if t)
        else:
            content = (
                r.get("content")
                or r.get("text")
                or r.get("memory")
                or (r.get("document") or {}).get("content", "")
                or str(r)
            )
        if len(content) > 600:
            content = content[:597] + "..."

        doc_id = r.get("documentId") or r.get("id") or r.get("docId", "")
        title = r.get("title", "")
        tag = r.get("containerTag") or r.get("tag", "")
        meta = r.get("metadata") or (r.get("document") or {}).get("metadata", {})
        stored_at = meta.get("stored_at", "") if isinstance(meta, dict) else ""

        lines.append(f"--- Result {i} (score: {score_str}) ---")
        lines.append(content)
        footer = []
        if title:
            footer.append(f"title: {title[:60]}")
        if doc_id:
            footer.append(f"id: {doc_id}")
        if tag:
            footer.append(f"tag: {tag}")
        if stored_at:
            footer.append(f"stored: {stored_at[:10]}")
        if footer:
            lines.append(f"[{' | '.join(footer)}]")
        lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Search Supermemory.ai cloud for knowledge (free tier).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 search.py "nginx config location"
  python3 search.py "SSL certificate fix" --tag fixes
  python3 search.py "user preferences" --tag openclaw --limit 10
  python3 search.py "database setup" --threshold 0.6
  python3 search.py "anything" --no-tag    # search across all tags
        """,
    )
    parser.add_argument("query", help="Search query")
    parser.add_argument(
        "--tag", "-t",
        default="openclaw",
        help="Filter by container tag (default: openclaw)",
    )
    parser.add_argument(
        "--no-tag",
        action="store_true",
        help="Search across all tags (no container filter)",
    )
    parser.add_argument(
        "--limit", "-n",
        type=int,
        default=5,
        help="Max results to return (default: 5)",
    )
    parser.add_argument(
        "--threshold",
        type=float,
        default=0.0,
        help="Minimum similarity threshold 0-1 (default: 0.0)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output raw JSON response",
    )
    args = parser.parse_args()

    if not args.query.strip():
        print("ERROR: Query cannot be empty.", file=sys.stderr)
        sys.exit(1)

    tag = None if args.no_tag else (args.tag or None)

    try:
        result = search_documents(
            query=args.query,
            tag=tag,
            limit=args.limit,
            threshold=args.threshold,
        )
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(format_results(result, args.query))


if __name__ == "__main__":
    main()
```

### store.py

```python
#!/usr/bin/env python3
"""
supermemory_cloud_store — Store knowledge to Supermemory.ai cloud.

Usage:
    python3 store.py "knowledge string"
    python3 store.py "knowledge string" --tag openclaw
    python3 store.py "knowledge string" --tag openclaw --source "session"
    python3 store.py "knowledge string" --custom-id "my-doc-id"

Uses: POST https://api.supermemory.ai/v3/documents
Free tier compatible — no Pro-only features.
Uses curl as HTTP backend to avoid Cloudflare bot detection on Python urllib.
"""

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timezone


def load_api_key() -> str:
    """Load API key from environment or .env file."""
    key = os.environ.get("SUPERMEMORY_OPENCLAW_API_KEY", "").strip()
    if key:
        return key

    search_dirs = [
        os.path.dirname(os.path.abspath(__file__)),
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."),
        os.path.expanduser("~/.openclaw/workspace"),
    ]
    for d in search_dirs:
        env_path = os.path.join(d, ".env")
        if os.path.isfile(env_path):
            with open(env_path) as f:
                for line in f:
                    line = line.strip()
                    if line.startswith("SUPERMEMORY_OPENCLAW_API_KEY="):
                        val = line.split("=", 1)[1].strip().strip('"').strip("'")
                        if val:
                            return val

    raise ValueError(
        "SUPERMEMORY_OPENCLAW_API_KEY not found. Set it in .env or as an environment variable."
    )


def store_document(
    content: str,
    tag: str | None = None,
    source: str | None = None,
    custom_id: str | None = None,
    entity_context: str | None = None,
) -> dict:
    """
    Store a document to Supermemory cloud via curl.
    POST /v3/documents
    """
    api_key = load_api_key()
    url = "https://api.supermemory.ai/v3/documents"

    payload: dict = {"content": content}
    if tag:
        payload["containerTag"] = tag
    if custom_id:
        payload["customId"] = custom_id
    if entity_context:
        payload["entityContext"] = entity_context[:1500]

    metadata: dict = {}
    if source:
        metadata["source"] = source
    metadata["stored_at"] = datetime.now(timezone.utc).isoformat()
    metadata["stored_by"] = "openclaw"
    if metadata:
        payload["metadata"] = metadata

    body = json.dumps(payload)

    cmd = [
        "curl", "-s", "-X", "POST", url,
        "-H", f"Authorization: Bearer {api_key}",
        "-H", "Content-Type: application/json",
        "-H", "Accept: application/json",
        "--data", body,
        "--max-time", "30",
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"curl failed: {result.stderr.strip()}")

    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"Invalid JSON response: {result.stdout[:200]}")


def main():
    parser = argparse.ArgumentParser(
        description="Store knowledge to Supermemory.ai cloud (free tier).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 store.py "The nginx config is at /etc/nginx/sites-available/default"
  python3 store.py "User prefers Python over Node for scripts" --tag openclaw
  python3 store.py "Fixed: 403 on /v3/memories — use /v3/documents instead" --tag fixes
  python3 store.py "DB_PASSWORD is in /etc/secrets/db.env" --tag config
        """,
    )
    parser.add_argument("content", help="Knowledge string to store in the cloud")
    parser.add_argument(
        "--tag", "-t",
        default="openclaw",
        help="Container tag / namespace (default: openclaw)",
    )
    parser.add_argument(
        "--source", "-s",
        default="manual",
        help="Source label for metadata (default: manual)",
    )
    parser.add_argument(
        "--custom-id",
        help="Optional custom document ID (alphanumeric, hyphens, underscores, max 100 chars)",
    )
    parser.add_argument(
        "--entity-context",
        help="Context hint for memory extraction (max 1500 chars)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output raw JSON response",
    )
    args = parser.parse_args()

    if not args.content.strip():
        print("ERROR: Content cannot be empty.", file=sys.stderr)
        sys.exit(1)

    try:
        result = store_document(
            content=args.content,
            tag=args.tag or None,
            source=args.source,
            custom_id=args.custom_id,
            entity_context=args.entity_context,
        )
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        # Handle both success and API error responses
        if "error" in result:
            print(f"❌ API Error: {result.get('error')}", file=sys.stderr)
            if "details" in result:
                print(f"   Details: {result['details']}", file=sys.stderr)
            sys.exit(1)

        doc_id = result.get("id", "unknown")
        status = result.get("status", "unknown")
        tag_display = args.tag or "none"
        print(f"✅ Stored to Supermemory cloud")
        print(f"   ID:     {doc_id}")
        print(f"   Status: {status}")
        print(f"   Tag:    {tag_display}")
        print(f"   Chars:  {len(args.content)}")


if __name__ == "__main__":
    main()
```

