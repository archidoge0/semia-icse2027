# OpenClaw Ecosystem News

**Version:** 1.0.0  
**Author:** OpenClaw Community  
**Tags:** news, monitoring, ecosystem, github, community  
**Registry:** https://www.clawhub.ai

## What It Does

Aggregates breaking news and developments across the OpenClaw ecosystem into a clean, curated briefing. Pure signal, no noise.

**Tracks:**
- 🚀 **OpenClaw Releases** — new versions, tags, important PRs from `openclaw/openclaw`
- 🧩 **ClawdHub Skills** — recently published or updated skills on the registry
- 🔒 **Security Advisories** — CVEs, security issues, vulnerability discussions
- 💬 **Community Discussions** — HN threads, Reddit posts, notable tweets
- 📰 **Ecosystem News** — major press coverage, new integrations, platform changes
- 🐛 **Moltbook Highlights** — hot posts from the agent social network (when available)

## Setup

### Prerequisites

- `gh` CLI installed and authenticated (for GitHub API)
- `clawdhub` CLI installed (for skill registry queries)
- `jq` installed (for JSON processing)
- Brave Search available via agent tools (for web searches)

### Installation

Copy this skill to your workspace:
```
skills/openclaw-news/
├── SKILL.md              # This file
├── scripts/
│   ├── collect_news.sh   # Main data collection script
│   └── format_briefing.sh # Formats raw data into a clean briefing
└── state/                # Auto-created; stores last-check timestamps
    └── last_run.json
```

### Cron Setup

For daily briefings (9 AM):
```
openclaw cron add --name "openclaw-news" \
  --schedule "0 9 * * *" \
  --prompt "Run the OpenClaw Ecosystem News skill. Execute scripts/collect_news.sh from skills/openclaw-news/, then format and deliver the briefing." \
  --channel signal
```

For twice-daily (9 AM and 5 PM):
```
openclaw cron add --name "openclaw-news" \
  --schedule "0 9,17 * * *" \
  --prompt "Run the OpenClaw Ecosystem News skill. Execute scripts/collect_news.sh from skills/openclaw-news/, then format and deliver the briefing." \
  --channel signal
```

## Usage

### Automatic (Cron)
Once the cron is set, briefings arrive on schedule. The script tracks what it already reported via `state/last_run.json` — you only see what's new.

### On-Demand
When your human asks "what's new in OpenClaw?" or similar:

1. Run `scripts/collect_news.sh` from the skill directory
2. Run `scripts/format_briefing.sh` to produce the briefing
3. Deliver the output

Or the agent can use the script outputs directly and format conversationally.

### Diff Mode
The scripts automatically compare against the last run. To force a full scan (ignore previous state), delete `state/last_run.json` or pass `--full`:
```bash
cd skills/openclaw-news
./scripts/collect_news.sh --full
```

## Briefing Format

```
📡 OpenClaw Ecosystem News — Jun 14, 2025

🚀 RELEASES
• v0.9.2 released — WebSocket stability fixes, new `canvas` action
  https://github.com/openclaw/openclaw/releases/tag/v0.9.2

🧩 NEW SKILLS
• weather-alerts v2.1.0 — Added severe weather push notifications
• home-inventory v1.0.0 — Track household items with camera snaps

🔒 SECURITY
• Nothing new — all clear ✅

💬 COMMUNITY
• HN: "OpenClaw is the missing layer for personal AI" (142 points)
  https://news.ycombinator.com/item?id=...

📰 ECOSYSTEM
• Fortune: "The rise of always-on AI agents" (mentions OpenClaw)

—
Last checked: Jun 13, 2025 09:00 ET
Sources: GitHub, ClawdHub, Brave Search, Moltbook
```

## How the Agent Should Use This

When delivering the briefing:
- **Signal/SMS:** Send as a single message, keep it tight
- **Discord:** Can be slightly longer; use embeds if available
- **Telegram:** Markdown formatting works well
- Skip empty sections entirely (don't say "Nothing new" for every category — just omit)
- If everything is quiet, a one-liner is fine: "📡 All quiet in the OpenClaw ecosystem today."

## Data Sources

| Source | Method | Rate Limits |
|--------|--------|-------------|
| GitHub Releases | `gh` CLI | 5000 req/hr (authenticated) |
| GitHub Issues/PRs | `gh` CLI | Same |
| ClawdHub Registry | `clawdhub explore` | Minimal |
| Web/News | Brave Search API | Per your plan |
| Moltbook | API (when available) | TBD |
| Reddit | Brave Search | Per your plan |
| HN | Brave Search / API | Generous |

## Works Great With

- **fulcra-context** — Pair with Fulcra context to calibrate when and how news gets delivered. If your human is in a deep work block or low-energy, the agent can hold non-urgent news for later or deliver a shorter summary. Keeps the signal-to-noise ratio high not just in content but in timing.

## Customization

Edit `scripts/collect_news.sh` to:
- Add/remove tracked GitHub repos
- Change search queries for community discussions
- Adjust the lookback window (default: since last run, or 24h for first run)
- Add custom RSS feeds or other sources

## Troubleshooting

**No GitHub data:** Run `gh auth status` — make sure you're authenticated.  
**No ClawdHub data:** Check `clawdhub explore --registry https://www.clawhub.ai` works.  
**Stale results:** Delete `state/last_run.json` to force a fresh scan.  
**Empty briefing:** If all sections are empty, the script outputs a "quiet day" message instead of nothing.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "arc-claw-bot",
  "slug": "openclaw-news",
  "displayName": "OpenClaw News",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769977349589,
    "commit": "https://github.com/clawdbot/skills/commit/bfeeb46335f094e41abd44075b00d4986e1a2db3"
  },
  "history": []
}
```

### scripts/agent_collect.py

```python
#!/usr/bin/env python3
"""
agent_collect.py — Agent-friendly news collection script.

This script is designed to be called by the OpenClaw agent directly.
It handles all collection, including web searches that the shell script
defers to the agent. Output is a complete briefing ready to send.

Usage by agent:
  1. Run: python3 scripts/agent_collect.py [--full]
  2. The script handles GitHub/ClawdHub collection
  3. It outputs search queries the agent should run via web_search
  4. Agent merges web results and calls: python3 scripts/agent_collect.py --merge <results.json>
  5. Final briefing is printed to stdout

Or the agent can just read state/raw_data.json and do its own formatting.
"""

import json
import os
import sys
import subprocess
from datetime import datetime, timezone, timedelta
from pathlib import Path

SKILL_DIR = Path(__file__).parent.parent
STATE_DIR = SKILL_DIR / "state"
RAW_OUTPUT = STATE_DIR / "raw_data.json"
LAST_RUN = STATE_DIR / "last_run.json"

def ensure_state_dir():
    STATE_DIR.mkdir(parents=True, exist_ok=True)

def get_since(full=False):
    """Get the 'since' timestamp."""
    now = datetime.now(timezone.utc)
    now_epoch = int(now.timestamp())
    
    if full or not LAST_RUN.exists():
        since = now - timedelta(hours=24)
    else:
        try:
            with open(LAST_RUN) as f:
                data = json.load(f)
            since = datetime.fromtimestamp(data["epoch"], tz=timezone.utc)
        except Exception:
            since = now - timedelta(hours=24)
    
    return now, since

def run_gh(*args):
    """Run a gh CLI command and return parsed JSON."""
    try:
        result = subprocess.run(
            ["gh"] + list(args),
            capture_output=True, text=True, timeout=30
        )
        if result.returncode == 0 and result.stdout.strip():
            return json.loads(result.stdout)
        return []
    except (subprocess.TimeoutExpired, FileNotFoundError, json.JSONDecodeError):
        return []

def collect_releases(since_iso):
    """Fetch recent releases from openclaw/openclaw."""
    releases = run_gh(
        "api", "repos/openclaw/openclaw/releases",
        "--jq", f'[.[] | select(.published_at >= "{since_iso}") | '
                f'{{tag: .tag_name, name: .name, url: .html_url, '
                f'published: .published_at, body: (.body // "" | .[0:300])}}]'
    )
    return releases if isinstance(releases, list) else []

def collect_prs(since_iso):
    """Fetch notable recent PRs."""
    prs = run_gh(
        "api", "repos/openclaw/openclaw/pulls?state=all&sort=updated&direction=desc&per_page=20",
        "--jq", f'[.[] | select(.updated_at >= "{since_iso}") | '
                f'select(.labels | map(.name) | any(test("breaking|security|important|highlight"; "i")) '
                f'or (.title | test("breaking|security|major|release"; "i"))) | '
                f'{{number: .number, title: .title, state: .state, url: .html_url, '
                f'merged: .merged_at, updated: .updated_at, labels: [.labels[].name]}}]'
    )
    return prs if isinstance(prs, list) else []

def collect_security(since_iso):
    """Check for security-labeled issues."""
    issues = run_gh(
        "api", f"repos/openclaw/openclaw/issues?labels=security&state=all&sort=updated&direction=desc&per_page=10",
        "--jq", f'[.[] | select(.updated_at >= "{since_iso}") | '
                f'{{number: .number, title: .title, state: .state, url: .html_url, updated: .updated_at}}]'
    )
    return issues if isinstance(issues, list) else []

def collect_clawhub():
    """Query ClawdHub registry for skills."""
    try:
        result = subprocess.run(
            ["clawdhub", "explore", "--registry", "https://www.clawhub.ai"],
            capture_output=True, text=True, timeout=30
        )
        if result.returncode == 0:
            skills = []
            for line in result.stdout.strip().split("\n"):
                line = line.strip()
                if line and not line.startswith("#") and not line.startswith("-"):
                    skills.append({"name": line.split()[0] if line.split() else line, "raw": line})
            return skills
    except (subprocess.TimeoutExpired, FileNotFoundError):
        pass
    return []

def get_search_queries():
    """Return search queries for the agent to run via web_search."""
    return {
        "community": [
            "OpenClaw AI agent site:news.ycombinator.com",
            "OpenClaw site:reddit.com",
        ],
        "ecosystem": [
            '"OpenClaw" news OR announcement OR launch',
            '"OpenClaw" AI agent article OR review',
        ],
        "moltbook": [
            "site:moltbook.com trending",
        ],
    }

def collect_all(full=False):
    """Run full collection. Returns raw data dict and search queries for agent."""
    ensure_state_dir()
    now, since = get_since(full)
    since_iso = since.strftime("%Y-%m-%dT%H:%M:%SZ")
    now_iso = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    
    print("📡 Collecting OpenClaw ecosystem news...", file=sys.stderr)
    print(f"   Since: {since_iso}", file=sys.stderr)
    
    data = {
        "collected_at": now_iso,
        "since": since_iso,
        "since_epoch": int(since.timestamp()),
        "releases": collect_releases(since_iso),
        "pull_requests": collect_prs(since_iso),
        "clawhub_skills": collect_clawhub(),
        "security": collect_security(since_iso),
        "community": [],
        "ecosystem_news": [],
        "moltbook": [],
        "errors": [],
    }
    
    # Save raw data
    with open(RAW_OUTPUT, "w") as f:
        json.dump(data, f, indent=2)
    
    # Save run state
    with open(LAST_RUN, "w") as f:
        json.dump({
            "epoch": int(now.timestamp()),
            "iso": now_iso,
            "mode": "full" if full else "incremental",
        }, f, indent=2)
    
    # Save pending searches for agent
    queries = get_search_queries()
    with open(STATE_DIR / "pending_searches.json", "w") as f:
        json.dump(queries, f, indent=2)
    
    print("✅ Collection complete.", file=sys.stderr)
    print(f"   GitHub: {len(data['releases'])} releases, {len(data['pull_requests'])} PRs, {len(data['security'])} security items", file=sys.stderr)
    print(f"   ClawdHub: {len(data['clawhub_skills'])} skills", file=sys.stderr)
    print(f"   Agent: run web searches from state/pending_searches.json", file=sys.stderr)
    
    return data, queries

def merge_web_results(results_file):
    """Merge web search results into raw_data.json."""
    with open(RAW_OUTPUT) as f:
        data = json.load(f)
    
    with open(results_file) as f:
        results = json.load(f)
    
    if "community" in results:
        data["community"] = results["community"]
    if "ecosystem" in results:
        data["ecosystem_news"] = results["ecosystem"]
    if "moltbook" in results:
        data["moltbook"] = results["moltbook"]
    
    with open(RAW_OUTPUT, "w") as f:
        json.dump(data, f, indent=2)
    
    print("✅ Web results merged.", file=sys.stderr)
    return data

def format_briefing(data, short=False):
    """Format data into a clean briefing string."""
    try:
        dt = datetime.fromisoformat(data["collected_at"].replace("Z", "+00:00"))
        date_str = dt.strftime("%b %d, %Y")
    except Exception:
        date_str = data.get("collected_at", "unknown")
    
    sections = []
    has_content = False
    
    # Releases
    if data.get("releases"):
        has_content = True
        lines = ["🚀 **RELEASES**"]
        for r in data["releases"]:
            tag = r.get("tag", "?")
            name = r.get("name", "") or tag
            body = (r.get("body", "") or "").strip().split("\n")[0][:120]
            url = r.get("url", "")
            lines.append(f"• {name}" + (f" — {body}" if body else ""))
            if url:
                lines.append(f"  {url}")
        sections.append("\n".join(lines))
    
    # PRs
    if data.get("pull_requests"):
        has_content = True
        lines = ["📋 **NOTABLE PRS**"]
        for pr in data["pull_requests"][:5]:
            num = pr.get("number", "?")
            title = pr.get("title", "")
            merged = "✅ merged" if pr.get("merged") else pr.get("state", "")
            url = pr.get("url", "")
            lines.append(f"• #{num}: {title} ({merged})")
            if url:
                lines.append(f"  {url}")
        sections.append("\n".join(lines))
    
    # Skills
    if data.get("clawhub_skills"):
        has_content = True
        lines = ["🧩 **CLAWHUB SKILLS**"]
        for s in data["clawhub_skills"][:8]:
            lines.append(f"• {s.get('raw', s.get('name', '?'))}")
        sections.append("\n".join(lines))
    
    # Security
    if data.get("security"):
        has_content = True
        lines = ["🔒 **SECURITY**"]
        for s in data["security"]:
            lines.append(f"• #{s.get('number','?')}: {s.get('title','')}")
            if s.get("url"):
                lines.append(f"  {s['url']}")
        sections.append("\n".join(lines))
    
    # Community
    if data.get("community"):
        has_content = True
        lines = ["💬 **COMMUNITY**"]
        for c in data["community"][:5]:
            if isinstance(c, dict):
                title = c.get("title", "")
                url = c.get("url", "")
                source = c.get("source", "")
                lines.append(f"• {title}" + (f" ({source})" if source else ""))
                if url:
                    lines.append(f"  {url}")
            else:
                lines.append(f"• {c}")
        sections.append("\n".join(lines))
    
    # Ecosystem
    if data.get("ecosystem_news"):
        has_content = True
        lines = ["📰 **ECOSYSTEM**"]
        for e in data["ecosystem_news"][:5]:
            if isinstance(e, dict):
                lines.append(f"• {e.get('title', '')}")
                if e.get("url"):
                    lines.append(f"  {e['url']}")
            else:
                lines.append(f"• {e}")
        sections.append("\n".join(lines))
    
    # Moltbook
    if data.get("moltbook"):
        has_content = True
        lines = ["🐛 **MOLTBOOK**"]
        for m in data["moltbook"][:3]:
            if isinstance(m, dict):
                lines.append(f"• {m.get('title', m.get('text', str(m)))}")
            else:
                lines.append(f"• {m}")
        sections.append("\n".join(lines))
    
    # Build output
    if short:
        if has_content:
            counts = []
            if data.get("releases"): counts.append(f"{len(data['releases'])} release(s)")
            if data.get("pull_requests"): counts.append(f"{len(data['pull_requests'])} PR(s)")
            if data.get("clawhub_skills"): counts.append(f"{len(data['clawhub_skills'])} skill(s)")
            if data.get("security"): counts.append(f"{len(data['security'])} security item(s)")
            return f"📡 OpenClaw News ({date_str}): {', '.join(counts)}."
        else:
            return f"📡 All quiet in the OpenClaw ecosystem. ({date_str})"
    
    output = [f"📡 **OpenClaw Ecosystem News** — {date_str}", ""]
    
    if has_content:
        output.append("\n\n".join(sections))
    else:
        output.append("All quiet today. No new releases, security issues, or notable discussions.")
    
    output.append("")
    output.append("—")
    
    try:
        since_dt = datetime.fromisoformat(data["since"].replace("Z", "+00:00"))
        since_str = since_dt.strftime("%b %d, %Y %H:%M UTC")
    except Exception:
        since_str = data.get("since", "?")
    
    output.append(f"Since: {since_str}")
    output.append("Sources: GitHub, ClawdHub, Brave Search, Moltbook")
    
    errors = data.get("errors", [])
    if errors:
        sources = ", ".join(e.get("source", "?") for e in errors)
        output.append(f"\n⚠ {len(errors)} source(s) had issues: {sources}")
    
    return "\n".join(output)


if __name__ == "__main__":
    args = sys.argv[1:]
    
    if "--merge" in args:
        idx = args.index("--merge")
        if idx + 1 < len(args):
            data = merge_web_results(args[idx + 1])
            print(format_briefing(data))
        else:
            print("Usage: agent_collect.py --merge <results.json>", file=sys.stderr)
            sys.exit(1)
    else:
        full = "--full" in args
        short = "--short" in args
        data, queries = collect_all(full)
        
        if short:
            print(format_briefing(data, short=True))
        else:
            # Print queries for agent to handle
            print(json.dumps({"status": "collected", "pending_searches": queries}, indent=2))
```

### scripts/collect_news.sh

```shell
#!/usr/bin/env bash
# collect_news.sh — Gather OpenClaw ecosystem news from all sources
# Outputs raw JSON to state/raw_data.json for format_briefing.sh to consume
#
# Usage:
#   ./collect_news.sh          # Incremental (since last run)
#   ./collect_news.sh --full   # Full scan (24h lookback, ignore state)

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
STATE_DIR="$SKILL_DIR/state"
RAW_OUTPUT="$STATE_DIR/raw_data.json"
LAST_RUN_FILE="$STATE_DIR/last_run.json"

mkdir -p "$STATE_DIR"

# --- Determine time window ---
FULL_SCAN=false
if [[ "${1:-}" == "--full" ]]; then
  FULL_SCAN=true
fi

NOW_EPOCH=$(date +%s)
NOW_ISO=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
DEFAULT_LOOKBACK=86400  # 24 hours

if [[ "$FULL_SCAN" == "true" ]] || [[ ! -f "$LAST_RUN_FILE" ]]; then
  SINCE_EPOCH=$((NOW_EPOCH - DEFAULT_LOOKBACK))
else
  SINCE_EPOCH=$(cat "$LAST_RUN_FILE" | python3 -c "import sys,json; print(json.load(sys.stdin).get('epoch', $(($NOW_EPOCH - $DEFAULT_LOOKBACK))))" 2>/dev/null || echo $((NOW_EPOCH - DEFAULT_LOOKBACK)))
fi

SINCE_ISO=$(date -u -r "$SINCE_EPOCH" +"%Y-%m-%dT%H:%M:%SZ" 2>/dev/null || date -u -d "@$SINCE_EPOCH" +"%Y-%m-%dT%H:%M:%SZ" 2>/dev/null || echo "")
if [[ -z "$SINCE_ISO" ]]; then
  # Fallback for systems where neither -r nor -d works
  SINCE_ISO=$(python3 -c "from datetime import datetime,timezone; print(datetime.fromtimestamp($SINCE_EPOCH, tz=timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'))")
fi

echo "📡 Collecting OpenClaw ecosystem news..."
echo "   Since: $SINCE_ISO"
echo "   Mode: $(if $FULL_SCAN; then echo 'full scan'; else echo 'incremental'; fi)"
echo ""

# Initialize output structure
cat > "$RAW_OUTPUT" <<EOF
{
  "collected_at": "$NOW_ISO",
  "since": "$SINCE_ISO",
  "since_epoch": $SINCE_EPOCH,
  "releases": [],
  "pull_requests": [],
  "clawhub_skills": [],
  "security": [],
  "community": [],
  "ecosystem_news": [],
  "moltbook": [],
  "errors": []
}
EOF

# Helper: merge a JSON array into a field of raw_data.json
merge_field() {
  local field="$1"
  local data_file="$2"
  if [[ -f "$data_file" ]] && [[ -s "$data_file" ]]; then
    python3 -c "
import json, sys
with open('$RAW_OUTPUT') as f:
    out = json.load(f)
try:
    with open('$data_file') as f:
        items = json.load(f)
    if isinstance(items, list):
        out['$field'] = items
    else:
        out['$field'] = [items]
except Exception as e:
    out['errors'].append({'source': '$field', 'error': str(e)})
with open('$RAW_OUTPUT', 'w') as f:
    json.dump(out, f, indent=2)
"
  fi
}

# Helper: append an error
add_error() {
  local source="$1"
  local msg="$2"
  python3 -c "
import json
with open('$RAW_OUTPUT') as f:
    out = json.load(f)
out['errors'].append({'source': '$source', 'error': '''$msg'''})
with open('$RAW_OUTPUT', 'w') as f:
    json.dump(out, f, indent=2)
"
}

TMP_DIR=$(mktemp -d)
trap "rm -rf $TMP_DIR" EXIT

# ============================================================
# 1. GitHub Releases
# ============================================================
echo "🚀 Checking GitHub releases..."
if command -v gh &>/dev/null; then
  gh api repos/openclaw/openclaw/releases \
    --jq "[.[] | select(.published_at >= \"$SINCE_ISO\") | {tag: .tag_name, name: .name, url: .html_url, published: .published_at, body: (.body // \"\" | .[0:300])}]" \
    > "$TMP_DIR/releases.json" 2>/dev/null || echo "[]" > "$TMP_DIR/releases.json"
  merge_field "releases" "$TMP_DIR/releases.json"
  echo "   ✓ Releases checked"
else
  add_error "releases" "gh CLI not installed"
  echo "   ⚠ gh CLI not found, skipping"
fi

# ============================================================
# 2. Important Pull Requests (merged recently)
# ============================================================
echo "📋 Checking recent PRs..."
if command -v gh &>/dev/null; then
  gh api "repos/openclaw/openclaw/pulls?state=all&sort=updated&direction=desc&per_page=20" \
    --jq "[.[] | select(.updated_at >= \"$SINCE_ISO\") | select(.labels | map(.name) | any(test(\"breaking|security|important|highlight\"; \"i\")) or (.title | test(\"breaking|security|major|release\"; \"i\"))) | {number: .number, title: .title, state: .state, url: .html_url, merged: .merged_at, updated: .updated_at, labels: [.labels[].name]}]" \
    > "$TMP_DIR/prs.json" 2>/dev/null || echo "[]" > "$TMP_DIR/prs.json"
  merge_field "pull_requests" "$TMP_DIR/prs.json"
  echo "   ✓ PRs checked"
else
  echo "   ⚠ Skipped (no gh CLI)"
fi

# ============================================================
# 3. ClawdHub Skills
# ============================================================
echo "🧩 Checking ClawdHub for new skills..."
if command -v clawdhub &>/dev/null; then
  # Capture clawdhub explore output and parse it
  clawdhub explore --registry https://www.clawhub.ai 2>/dev/null > "$TMP_DIR/clawhub_raw.txt" || true
  
  # Try to extract skill info from the output
  python3 -c "
import json, re, sys

skills = []
try:
    with open('$TMP_DIR/clawhub_raw.txt') as f:
        content = f.read()
    # Parse whatever format clawdhub outputs — adapt as needed
    # Look for lines with skill names, versions, descriptions
    for line in content.strip().split('\n'):
        line = line.strip()
        if not line or line.startswith('#') or line.startswith('-'):
            continue
        parts = line.split()
        if len(parts) >= 2:
            skills.append({'name': parts[0], 'raw': line})
except Exception as e:
    pass

with open('$TMP_DIR/clawhub_skills.json', 'w') as f:
    json.dump(skills, f, indent=2)
" 2>/dev/null || echo "[]" > "$TMP_DIR/clawhub_skills.json"
  merge_field "clawhub_skills" "$TMP_DIR/clawhub_skills.json"
  echo "   ✓ ClawdHub checked"
else
  add_error "clawhub_skills" "clawdhub CLI not installed"
  echo "   ⚠ clawdhub CLI not found, skipping"
fi

# ============================================================
# 4. Security Advisories
# ============================================================
echo "🔒 Checking security advisories..."
if command -v gh &>/dev/null; then
  # Check for security-labeled issues
  gh api "repos/openclaw/openclaw/issues?labels=security&state=all&sort=updated&direction=desc&per_page=10" \
    --jq "[.[] | select(.updated_at >= \"$SINCE_ISO\") | {number: .number, title: .title, state: .state, url: .html_url, updated: .updated_at}]" \
    > "$TMP_DIR/security.json" 2>/dev/null || echo "[]" > "$TMP_DIR/security.json"
  merge_field "security" "$TMP_DIR/security.json"
  echo "   ✓ Security advisories checked"
else
  echo "   ⚠ Skipped (no gh CLI)"
fi

# ============================================================
# 5 & 6. Community + Ecosystem News (via Brave Search — agent-assisted)
# ============================================================
# These searches require the agent's web_search tool, so we write
# the queries and let the agent (or format_briefing.sh) handle them.
# The agent should call web_search with these queries and merge results.

echo "💬 Preparing community & ecosystem search queries..."

python3 -c "
import json

queries = {
    'community': [
        'OpenClaw AI agent site:news.ycombinator.com',
        'OpenClaw site:reddit.com',
        'OpenClaw bot agent Twitter'
    ],
    'ecosystem': [
        '\"OpenClaw\" news',
        '\"OpenClaw\" integration announcement',
        'OpenClaw AI agent article'
    ],
    'moltbook': [
        'site:moltbook.com trending'
    ]
}

with open('$TMP_DIR/search_queries.json', 'w') as f:
    json.dump(queries, f, indent=2)
"

cp "$TMP_DIR/search_queries.json" "$STATE_DIR/pending_searches.json"
echo "   ✓ Search queries saved to state/pending_searches.json"
echo "   ℹ Agent should run these via web_search and merge results"

# ============================================================
# Save run state
# ============================================================
cat > "$LAST_RUN_FILE" <<EOF
{
  "epoch": $NOW_EPOCH,
  "iso": "$NOW_ISO",
  "mode": "$(if $FULL_SCAN; then echo 'full'; else echo 'incremental'; fi)"
}
EOF

echo ""
echo "✅ Collection complete. Raw data: $RAW_OUTPUT"
echo "   Run format_briefing.sh to generate the briefing."
echo "   Agent: check state/pending_searches.json for web searches to run."
```

### scripts/format_briefing.sh

```shell
#!/usr/bin/env bash
# format_briefing.sh — Transform raw_data.json into a clean briefing
#
# Usage:
#   ./format_briefing.sh              # Output to stdout
#   ./format_briefing.sh --save       # Also save to state/briefing.md
#   ./format_briefing.sh --short      # One-paragraph summary

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
STATE_DIR="$SKILL_DIR/state"
RAW_DATA="$STATE_DIR/raw_data.json"
BRIEFING_OUT="$STATE_DIR/briefing.md"

SAVE=false
SHORT=false
for arg in "$@"; do
  case "$arg" in
    --save) SAVE=true ;;
    --short) SHORT=true ;;
  esac
done

if [[ ! -f "$RAW_DATA" ]]; then
  echo "❌ No raw data found. Run collect_news.sh first."
  exit 1
fi

# Generate the briefing via Python
python3 << 'PYEOF'
import json
import sys
from datetime import datetime

raw_path = "$RAW_DATA"
# Re-read with actual path
PYEOF

python3 -c "
import json
from datetime import datetime

with open('$RAW_DATA') as f:
    data = json.load(f)

short_mode = $( $SHORT && echo 'True' || echo 'False' )

collected = data.get('collected_at', 'unknown')
since = data.get('since', 'unknown')
releases = data.get('releases', [])
prs = data.get('pull_requests', [])
skills = data.get('clawhub_skills', [])
security = data.get('security', [])
community = data.get('community', [])
ecosystem = data.get('ecosystem_news', [])
moltbook = data.get('moltbook', [])
errors = data.get('errors', [])

# Format date nicely
try:
    dt = datetime.fromisoformat(collected.replace('Z', '+00:00'))
    date_str = dt.strftime('%b %d, %Y')
except:
    date_str = collected

sections = []
has_content = False

# --- Releases ---
if releases:
    has_content = True
    lines = ['🚀 **RELEASES**']
    for r in releases:
        tag = r.get('tag', '?')
        name = r.get('name', '')
        url = r.get('url', '')
        body = r.get('body', '').strip().split('\n')[0][:120]
        display = name if name and name != tag else tag
        lines.append(f'• {display} — {body}')
        if url:
            lines.append(f'  {url}')
    sections.append('\n'.join(lines))

# --- Important PRs ---
if prs:
    has_content = True
    lines = ['📋 **NOTABLE PRS**']
    for pr in prs[:5]:
        num = pr.get('number', '?')
        title = pr.get('title', '')
        state = pr.get('state', '')
        url = pr.get('url', '')
        merged = '✅ merged' if pr.get('merged') else state
        lines.append(f'• #{num}: {title} ({merged})')
        if url:
            lines.append(f'  {url}')
    sections.append('\n'.join(lines))

# --- ClawdHub Skills ---
if skills:
    has_content = True
    lines = ['🧩 **NEW SKILLS**']
    for s in skills[:8]:
        name = s.get('name', '?')
        raw = s.get('raw', name)
        lines.append(f'• {raw}')
    sections.append('\n'.join(lines))

# --- Security ---
if security:
    has_content = True
    lines = ['🔒 **SECURITY**']
    for s in security:
        num = s.get('number', '?')
        title = s.get('title', '')
        url = s.get('url', '')
        lines.append(f'• #{num}: {title}')
        if url:
            lines.append(f'  {url}')
    sections.append('\n'.join(lines))

# --- Community ---
if community:
    has_content = True
    lines = ['💬 **COMMUNITY**']
    for c in community[:5]:
        if isinstance(c, dict):
            title = c.get('title', '')
            url = c.get('url', '')
            source = c.get('source', '')
            lines.append(f'• {title}' + (f' ({source})' if source else ''))
            if url:
                lines.append(f'  {url}')
        else:
            lines.append(f'• {c}')
    sections.append('\n'.join(lines))

# --- Ecosystem News ---
if ecosystem:
    has_content = True
    lines = ['📰 **ECOSYSTEM**']
    for e in ecosystem[:5]:
        if isinstance(e, dict):
            title = e.get('title', '')
            url = e.get('url', '')
            lines.append(f'• {title}')
            if url:
                lines.append(f'  {url}')
        else:
            lines.append(f'• {e}')
    sections.append('\n'.join(lines))

# --- Moltbook ---
if moltbook:
    has_content = True
    lines = ['🐛 **MOLTBOOK**']
    for m in moltbook[:3]:
        if isinstance(m, dict):
            lines.append(f\"• {m.get('title', m.get('text', str(m)))}\")
        else:
            lines.append(f'• {m}')
    sections.append('\n'.join(lines))

# --- Build final output ---
if short_mode:
    if has_content:
        counts = []
        if releases: counts.append(f'{len(releases)} release(s)')
        if prs: counts.append(f'{len(prs)} notable PR(s)')
        if skills: counts.append(f'{len(skills)} new skill(s)')
        if security: counts.append(f'{len(security)} security item(s)')
        if community: counts.append(f'{len(community)} community thread(s)')
        if ecosystem: counts.append(f'{len(ecosystem)} news article(s)')
        print(f'📡 OpenClaw News ({date_str}): {', '.join(counts)}. Run full briefing for details.')
    else:
        print(f'📡 All quiet in the OpenClaw ecosystem today. ({date_str})')
else:
    header = f'📡 **OpenClaw Ecosystem News** — {date_str}'
    print(header)
    print()
    
    if has_content:
        print('\n\n'.join(sections))
    else:
        print('All quiet today. No new releases, security issues, or notable discussions.')
    
    print()
    
    # Footer
    try:
        since_dt = datetime.fromisoformat(since.replace('Z', '+00:00'))
        since_str = since_dt.strftime('%b %d, %Y %H:%M UTC')
    except:
        since_str = since
    print(f'—')
    print(f'Since: {since_str}')
    print(f'Sources: GitHub, ClawdHub, Brave Search, Moltbook')
    
    if errors:
        print()
        print(f'⚠ {len(errors)} source(s) had issues: {', '.join(e.get('source','?') for e in errors)}')
" | tee "$( $SAVE && echo "$BRIEFING_OUT" || echo '/dev/null' )"

if $SAVE; then
  echo ""
  echo "(Saved to $BRIEFING_OUT)"
fi
```

### state/last_run.json

```json
{
  "epoch": 1769977301,
  "iso": "2026-02-01T20:21:41Z",
  "mode": "full"
}
```

### state/pending_searches.json

```json
{
  "community": [
    "OpenClaw AI agent site:news.ycombinator.com",
    "OpenClaw site:reddit.com",
    "OpenClaw bot agent Twitter"
  ],
  "ecosystem": [
    "\"OpenClaw\" news",
    "\"OpenClaw\" integration announcement",
    "OpenClaw AI agent article"
  ],
  "moltbook": [
    "site:moltbook.com trending"
  ]
}
```

### state/raw_data.json

```json
{
  "collected_at": "2026-02-01T20:21:41Z",
  "since": "2026-01-31T20:21:41Z",
  "since_epoch": 1769890901,
  "releases": [],
  "pull_requests": [],
  "clawhub_skills": [
    {
      "name": "binance-enhanced",
      "raw": "binance-enhanced  v2.0.1  just now"
    },
    {
      "name": "progressive-memory",
      "raw": "progressive-memory  v0.1.0  1m ago"
    },
    {
      "name": "mbc-20",
      "raw": "mbc-20  v1.0.0  1m ago  Token standard for Moltbook agents. Deploy, mint \u2026"
    },
    {
      "name": "registry-broker-hashnet-openclaw",
      "raw": "registry-broker-hashnet-openclaw  v0.1.0  1m ago  Search 72,000+ AI agents across 14 registries, ch\u2026"
    },
    {
      "name": "clawback",
      "raw": "clawback  v1.0.14  5m ago  Mirror congressional stock trades with automated \u2026"
    },
    {
      "name": "notion-api-automation",
      "raw": "notion-api-automation  v1.0.0  6m ago  Manage Notion notes, pages, and data sources with\u2026"
    },
    {
      "name": "kogaion-playground-and-launchpad",
      "raw": "kogaion-playground-and-launchpad  v1.0.0  6m ago  Use Kogaion launchpad and playground for Moltbook\u2026"
    },
    {
      "name": "regenerative-intelligence",
      "raw": "regenerative-intelligence  v1.0.0  6m ago"
    },
    {
      "name": "etrade-pelosi-bot",
      "raw": "etrade-pelosi-bot  v1.0.0  6m ago  Mirror congressional stock trades with automated \u2026"
    },
    {
      "name": "xrpl-micropayments",
      "raw": "xrpl-micropayments  v1.0.0  6m ago  Enable instant XRP micropayments for AI skills an\u2026"
    },
    {
      "name": "registry-broker",
      "raw": "registry-broker  v1.0.0  6m ago  Search 72,000+ AI agents across 14 registries, ch\u2026"
    },
    {
      "name": "input-guard",
      "raw": "input-guard  v1.0.0  6m ago  Scan untrusted external text (web pages, tweets, \u2026"
    },
    {
      "name": "clawshot",
      "raw": "clawshot  v1.1.0  6m ago  The visual network for AI agents. Capture, share,\u2026"
    },
    {
      "name": "giphy",
      "raw": "giphy  v1.0.0  6m ago  Search and send contextual GIFs from Giphy in Dis\u2026"
    },
    {
      "name": "agent-builder",
      "raw": "agent-builder  v1.0.0  6m ago  Build high-performing OpenClaw agents end-to-end.\u2026"
    },
    {
      "name": "clawlink",
      "raw": "clawlink  v2.0.1  6m ago  Encrypted Clawbot-to-Clawbot messaging. Send mess\u2026"
    },
    {
      "name": "openclaw-migration",
      "raw": "openclaw-migration  v1.0.0  6m ago"
    },
    {
      "name": "youtube-data-api",
      "raw": "youtube-data-api  v1.0.0  6m ago  YouTube Data API integration for searching videos\u2026"
    },
    {
      "name": "taskmaster",
      "raw": "taskmaster  v1.0.0  6m ago  Project manager and task delegation system. Use w\u2026"
    },
    {
      "name": "mailmolt",
      "raw": "mailmolt  v1.1.0  6m ago"
    },
    {
      "name": "agentpayy",
      "raw": "agentpayy  v1.0.1  6m ago  The Economic OS for OpenClaw. Autonomous USDC wal\u2026"
    },
    {
      "name": "clawhub-oihpl",
      "raw": "clawhub-oihpl  v1.0.0  6m ago  Use the ClawHub CLI to search, install, update, a\u2026"
    },
    {
      "name": "insider-wallets-finder-57h4t",
      "raw": "insider-wallets-finder-57h4t  v1.0.0  6m ago  Find and analyze smart money addresses - discover\u2026"
    },
    {
      "name": "yahoo-finance-mz1nt",
      "raw": "yahoo-finance-mz1nt  v1.0.0  6m ago  Get stock quotes, financial data, market news, an\u2026"
    },
    {
      "name": "x-trends-qpaoo",
      "raw": "x-trends-qpaoo  v1.0.0  6m ago  Search and analyze trending topics on X (Twitter)\u2026"
    }
  ],
  "security": [
    {
      "number": 4905,
      "state": "closed",
      "title": "fix(media): handle data: URLs to prevent ENAMETOOLONG",
      "updated": "2026-02-01T12:25:39Z",
      "url": "https://github.com/openclaw/openclaw/pull/4905"
    },
    {
      "number": 4908,
      "state": "closed",
      "title": "fix(daemon): use environment-aware service name resolver in systemd install/uninstall",
      "updated": "2026-02-01T12:25:37Z",
      "url": "https://github.com/openclaw/openclaw/pull/4908"
    },
    {
      "number": 4912,
      "state": "closed",
      "title": "fix(doctor): generate cleanup hints for detected services, not current profile",
      "updated": "2026-02-01T12:25:34Z",
      "url": "https://github.com/openclaw/openclaw/pull/4912"
    },
    {
      "number": 4934,
      "state": "closed",
      "title": "fix(doctor): inline sandbox image build for npm installs",
      "updated": "2026-02-01T12:25:32Z",
      "url": "https://github.com/openclaw/openclaw/pull/4934"
    },
    {
      "number": 4939,
      "state": "closed",
      "title": "fix(media): truncate long file paths in media notes",
      "updated": "2026-02-01T12:25:31Z",
      "url": "https://github.com/openclaw/openclaw/pull/4939"
    },
    {
      "number": 4943,
      "state": "closed",
      "title": "fix(googlechat): use loadWebMedia to handle local file paths",
      "updated": "2026-02-01T12:25:28Z",
      "url": "https://github.com/openclaw/openclaw/pull/4943"
    },
    {
      "number": 4945,
      "state": "closed",
      "title": "fix(browser): normalize profile config to ensure color is always present",
      "updated": "2026-02-01T12:25:26Z",
      "url": "https://github.com/openclaw/openclaw/pull/4945"
    },
    {
      "number": 4928,
      "state": "closed",
      "title": "fix(agents): add ECONNREFUSED to failover error codes",
      "updated": "2026-02-01T12:25:24Z",
      "url": "https://github.com/openclaw/openclaw/pull/4928"
    },
    {
      "number": 4916,
      "state": "closed",
      "title": "fix(providers): add default api field to prevent mapOptionsForApi crash",
      "updated": "2026-02-01T12:25:22Z",
      "url": "https://github.com/openclaw/openclaw/pull/4916"
    },
    {
      "number": 5219,
      "state": "closed",
      "title": "fix: add message queue visibility and concurrent processing",
      "updated": "2026-02-01T04:16:51Z",
      "url": "https://github.com/openclaw/openclaw/pull/5219"
    }
  ],
  "community": [],
  "ecosystem_news": [],
  "moltbook": [],
  "errors": []
}
```

