---
name: kaspa-news
description: "Kaspa News — let your Claw know everything about Kaspa in one place: latest news, core development updates, ecosystem launches, community talks, and weekly reports summary. Use when someone asks what’s happening with Kaspa now, including dev/builder activity, top tweets, videos, and Reddit updates. No API keys needed."
metadata: {"clawdbot":{"requires":{"bins":["python3","jq"]}}}
---

# Kaspa News Skill

Query the public kaspa.news API for Kaspa ecosystem intelligence. No API keys needed.

## Quick Start

```bash
SCRIPT="~/.openclaw/workspace/skills/kaspa-news/scripts/kaspa-news.sh"

$SCRIPT focused           # Curated community tweets
$SCRIPT builders           # Ecosystem/builder tweets
$SCRIPT top                # Most viewed tweets
$SCRIPT developers         # Core dev tweets (includes replies)
$SCRIPT videos             # YouTube videos
$SCRIPT reddit             # r/kaspa posts
$SCRIPT pulse              # Latest AI pulse report
```

## Requirements

- `python3` with `requests` module
- `jq`
- Internet access to `https://kaspa.news/api`
- **No API keys, no tokens, no auth** — all endpoints are public

---

## Commands Reference

### `focused` — Curated Community Tweets
Community-curated tweets. Excludes replies. Best for "what's the Kaspa community talking about?"

```bash
$SCRIPT focused              # Latest 10
$SCRIPT focused -n 5         # Latest 5
$SCRIPT focused --since 12   # Last 12 hours only
```

### `builders` — Ecosystem/Builder Tweets
Projects building on Kaspa (labeled "Ecosystem" on kaspa.news frontend). Excludes replies.

```bash
$SCRIPT builders             # Latest 10
$SCRIPT builders -n 20       # Latest 20
```

### `top` — Highest Engagement Tweets
Sorted by view count (most views first). **This is the only command that shows view counts** (👁️).

```bash
$SCRIPT top                  # Top 10 by views
$SCRIPT top -n 3             # Top 3
```

### `developers` — Developer Tweets
Tweets from known Kaspa core developers. **Includes replies** (unlike other tweet commands). Shows dev discussions and technical debates.

The script has a built-in list of known dev usernames, but **this is only for the default `developers` command filter**. Per-user searches (see below) work for ANY username.

```bash
$SCRIPT developers           # Latest 10 dev tweets
$SCRIPT developers -n 15     # Latest 15
```

### `videos` — YouTube Videos
Latest Kaspa-related YouTube videos with view/like counts.

```bash
$SCRIPT videos               # Latest 10
$SCRIPT videos --since 48    # Last 2 days
```

### `reddit` — Reddit Posts
Latest posts from r/kaspa with upvote scores.

```bash
$SCRIPT reddit               # Latest 10
$SCRIPT reddit -n 5          # Latest 5
```

### `pulse` — AI Pulse Report
AI-generated intelligence report summarizing recent Kaspa ecosystem activity. Single latest report.

```bash
$SCRIPT pulse                # Latest report (text summary)
$SCRIPT pulse --sources      # With clickable source links to tweets
$SCRIPT pulse --json         # Full JSON (for custom parsing)
```

---

## Global Options

| Option | Description | Default |
|--------|-------------|---------|
| `-n, --limit N` | Number of items to show | 10 |
| `--since HOURS` | Only items from last N hours | all |
| `--json` | Raw JSON output (for scripting/parsing) | off |
| `--sources` | Show source links in pulse reports | off |
| `-h, --help` | Show help text | — |

---

## Script Output Format

The script outputs **plain text**. Here's exactly what each command produces:

### Tweet Commands (focused, builders, developers)

```
🎯 Focused Tweets

📝 @DailyKaspa (1h)
Nearly $10 million in short positions are stacked around the 0.037 level...
[SOURCE](https://x.com/DailyKaspa/status/2024047412226978031)

💬 @KaspaHub (10h)
Better late than never, I guess.
[SOURCE](https://x.com/KaspaHub/status/2023918673216311580)

↩️ @hashdag (1h)
@asaefstroem @maxibitcat could be, not ruling that out...
[SOURCE](https://x.com/hashdag/status/2024050945718399078)
```

### Top Command (includes view counts)

```
🔥 Top Tweets

📝 @BSCNews (23h) — 👁️ 22179
🚨JUST IN: $KAS, $PI, $ASTER AMONG PROJECTS WITH MOST BULLISH SENTIMENT...
[SOURCE](https://x.com/BSCNews/status/2023709720901534048)

💬 @kaspaunchained (14h) — 👁️ 10663
Private messaging on Kaspa L1. Encrypted payloads riding the BlockDAG...
[SOURCE](https://x.com/kaspaunchained/status/2023845437577257447)
```

### Videos

```
📺 Kaspa Videos

📺 Kaspa Crypto Prediction | Why We Went Bearish?
  📡 Crypto MindSet | 👁️ 80 | ❤️ 3 | 6h
  🔗 https://youtube.com/watch?v=NgO5iW1B_t4
```

### Reddit

```
🟠 Kaspa Reddit

🟠 Did Fred Thiel Dump his Kaspa Bag?
  👤 u/Weekly-Fudge1909 | ⬆️ 10 | 2h
  🔗 https://reddit.com/r/kaspa/comments/1r7o9oi
```

### Pulse

```
📊 Kaspa Pulse Reports

[REPORT HERE](https://kaspa.news/pulse/d6167911-21ab-4135-bccb-a4baf4e4480f)

📊 From Silverscript to TangFi...
  🕐 13h | 🤖 gpt-5.2

  Silverscript compiler goes live on Testnet 12, delivering first high-level
  contract language for Kaspa...
```

---

## 🎨 PRESENTATION RULES (MANDATORY FOR ALL AGENTS)

The script outputs plain text. When you present this to a user, follow these rules **exactly**. This is the approved format — do not deviate.

### Tweet Type Emojis

| Emoji | Meaning |
|-------|---------|
| 📝 | Regular tweet |
| 💬 | Quote tweet (user's own comment only — NOT the quoted source tweet) |
| ↩️ | Reply |

### What the Script Already Does (don't redo these)
- ✅ Picks correct emoji (📝/💬/↩️)
- ✅ Shows relative time ("10h", "1d", "5m" — no "ago")
- ✅ Expands t.co links to real URLs
- ✅ Strips trailing t.co image links
- ✅ Decodes HTML entities (&amp; → &, &gt; → >)
- ✅ Truncates at 300 chars
- ✅ Adds [SOURCE](url) link on every tweet
- ✅ Shows 👁️ views ONLY on `top` command

### What YOU (the presenting agent) Must Do

#### X/Twitter Linkification
Convert plain text @handles, #hashtags, and $CASHTAGS into clickable links:

- `@username` → `[@username](https://x.com/username)` — links to X profile
- `#hashtag` → `[#hashtag](https://x.com/search?q=%23hashtag)` — links to X search
- `$KAS` → `[$KAS](https://x.com/search?q=%24KAS)` — links to X search

**Important:**
- Only linkify REAL handles/hashtags/cashtags
- `#2`, `#4`, `#10BPS` (numbers) are NOT hashtags — leave as-is
- `@` inside email addresses are NOT handles — leave as-is
- Link to **x.com** (NOT twitter.com, NOT Telegram)

#### Pulse Report Formatting
When presenting pulse reports, reformat the summary into grouped sections:

```
📊 **Latest Kaspa Pulse Report** (date)

**"Report Title Here"**

━━━ Core Development ━━━

🔧 **Silverscript** — First high-level smart contract language, live on TN12.

📐 **Covenants** — Enable programmable spending conditions on UTXO.

━━━ Ecosystem ━━━

💵 **TangFi** — Bridging stablecoins (USDT/USDC) to Kaspa L1.

🔐 **Private Messaging** — Encrypted payloads on BlockDAG at 10 BPS.

━━━ Milestones ━━━

📈 600M total transactions on Kaspa mainnet.
```

**Pulse formatting rules:**
- Group by category with `━━━ Category ━━━` separators
- Bold project/feature names
- One line per item, max 1-2 sentences
- Use emojis as bullet prefixes (🔧💵🔐💬🌉⚡🏦📊📈💎🎤📱)
- Key people to name: @hashdag (Yonatan Sompolinsky), @michaelsuttonil (Michael Sutton), @OriNewman (Ori Newman)

---

## 🔍 Per-User Tweet Search

When someone asks for tweets from a **specific person** (e.g., "show me @michaelsuttonil tweets from last 2 weeks"), this works for **ANY username** — not limited to the 9 built-in dev names.

### How to Query

Fetch ALL endpoints and merge (always go wide):

```bash
# Fetch all 4 tweet sources
$SCRIPT focused --json -n 999 > /tmp/focused.json
$SCRIPT builders --json -n 999 > /tmp/builders.json
$SCRIPT top --json -n 999 > /tmp/top.json
$SCRIPT developers --json -n 999 > /tmp/devs.json

# Merge, deduplicate by url, filter by username + date range (safe)
TARGET_USER="michaelsuttonil"
cat /tmp/*.json | jq -s --arg user "$TARGET_USER" 'add | unique_by(.url) | [.[] | select(.author_username == $user)]'
```

Or use the `--json` output and filter with jq/python inline.

**Security note:** never interpolate raw user input directly into jq programs. Always pass user values via `--arg` / `--argjson`.

### How to Present Per-User Results

Group by date (newest first). Standalone posts first, then replies.

```
📅 Feb 17 — Smart contracts and Silverscript progress

📝 @michaelsuttonil
Full tweet text here exactly as-is...
[SOURCE](https://x.com/michaelsuttonil/status/123)

💬 @michaelsuttonil
Quote comment here (user's own words only)...
[SOURCE](https://x.com/michaelsuttonil/status/456)

↩️ To @hashdag: "Reply text shown in quotes..."
[SOURCE](https://x.com/michaelsuttonil/status/789)

---

📅 Feb 16 — TN12 testing and validator discussion

📝 @michaelsuttonil
Another tweet...
[SOURCE](url)
```

**Per-user format rules:**
- `📅 Feb 17` date headers with em dash + brief theme summary
- `---` separator between date groups
- Standalone posts first (📝/💬), replies below (↩️)
- Replies: `↩️ To @recipient: "quoted reply text..."`
- Omit trivial replies ("100%", "sure", "thanks") unless notable
- End with brief editorial summary of themes across the period
- **Always search the FULL time range asked** — never shorten it
- **Show everything found** — don't pre-filter or narrow results

---

## ❌ DO NOT (hard rules)

These are locked rules. Violating any of these = wrong output.

| Rule | Why |
|------|-----|
| ❌ Don't edit, trim, rewrite, or summarize tweet text | Show user's exact words |
| ❌ Don't merge same-author tweets together | Every tweet is separate |
| ❌ Don't show the quoted tweet's source text | Quote tweets show ONLY the user's own comment |
| ❌ Don't show sentiment percentages (bullish/bearish %) | User explicitly forbids this |
| ❌ Don't show "N tweets analyzed" counts | User explicitly forbids this |
| ❌ Don't show model name in pulse output to users | Internal detail |
| ❌ Don't add bold to @usernames in tweet output | Script format is final |
| ❌ Don't add extra emojis or separator lines to tweets | Script format is final |
| ❌ Don't add "(latest N)" to section headers | Clean headers only |
| ❌ Don't add type labels like "— 📝 Tweet" after time | Emoji prefix is enough |
| ❌ Don't use markdown tables for tweets | Use the line-by-line format |
| ❌ Don't say "according to the pulse report" | Just present the info directly |
| ❌ Don't add engagement metrics (❤️/🔁) to any command except `top` | Only `top` shows 👁️ |
| ❌ Don't link @handles to Telegram | Always link to x.com |
| ❌ Don't strip [SOURCE] links | They're always shown |

---

## ✅ DO (best practices)

| Practice | Detail |
|----------|--------|
| ✅ Run the script, present its output | Don't fabricate or cache old data |
| ✅ Linkify @handles → x.com profiles | `[@user](https://x.com/user)` |
| ✅ Linkify #hashtags → x.com search | `[#kaspa](https://x.com/search?q=%23kaspa)` |
| ✅ Linkify $CASHTAGS → x.com search | `[$KAS](https://x.com/search?q=%24KAS)` |
| ✅ Group pulse reports by category | Use ━━━ separators |
| ✅ Bold project names in pulse | Makes scanning easy |
| ✅ Keep it scannable on mobile | Short lines, emojis, no walls of text |
| ✅ For per-user search: go wide | Search ALL endpoints, full time range |
| ✅ Use `--json` for custom filtering | Then format manually |

---

## Trigger Phrases

Use this skill when the user says anything like:
- "kaspa news", "what's happening in kaspa", "kaspa tweets"
- "kaspa pulse", "kaspa report", "kaspa update"
- "kaspa devs", "what are kaspa developers saying"
- "kaspa videos", "kaspa youtube"
- "kaspa reddit"
- "show me tweets from @someone" (per-user search)
- "top kaspa tweets", "trending kaspa"
- Any mention of kaspa.news

---

## Architecture Notes

- **API base**: `https://kaspa.news/api` (fixed; no env override)
- **API returns cached data** — query params like `?limit=` are ignored server-side
- **All filtering is client-side** — script fetches full dataset, filters with jq
- **No auth needed** — all endpoints are public, no API keys
- **No runtime env vars required**
- **Script outputs plain text** — the presenting agent handles linkification
- **FORMAT_LOCK.md** in the skill directory is the canonical format specification

## [Additional Markdown]

### FORMAT_LOCK.md

# FORMAT_LOCK.md — DO NOT CHANGE THIS FORMAT

Approved by vyte on 2026-02-18. Match 1:1 for ALL commands. No additions, no removals, no "improvements".

## Tweet Format (all tweet commands: focused, builders, top, developers)

```
📝 @username (10h)
Full tweet text — user's own words only
[SOURCE](https://x.com/user/status/id)

💬 @username (10h)
User's own comment text only — NOT the quoted tweet's text
[SOURCE](https://x.com/user/status/id)
```

## Rules
- 📝 = regular tweet, 💬 = quote tweet
- Time: short format "10h", "1d", "5m" — NO "ago"
- Full tweet text, NOT summarized, NOT truncated (unless >300 chars)
- Quote tweets: show ONLY the user's own text (their comment). Do NOT show the source quoted tweet text
- Every tweet is separate — never merge/group by author
- SOURCE always shown as `[SOURCE](url)` — renders as clickable "SOURCE" in Telegram
- Strip trailing t.co image links
- Decode HTML entities (&gt; → >, &lt; → <)
- Section headers: title case with category emoji (🔨 Ecosystem Tweets)

## X Links (presentation layer — LLM does this when presenting)
- @handles → `[@handle](https://x.com/handle)` (X profile, NOT Telegram)
- #hashtags → `[#tag](https://x.com/search?q=%23tag)` (X search)
- $CASHTAGS → `[$KAS](https://x.com/search?q=%24KAS)` (X search)
- Only real hashtags — `#2`, `#4` are numbers, NOT hashtags
- Script output stays plain text. LLM adds links at presentation time.

## Per-User Tweet Search (e.g. "show me @michaelsuttonil tweets from last 2 weeks")

When someone asks for tweets from a specific username over a time period:

### How to query
Use ALL public tweet endpoints (go wide):
- `https://kaspa.news/api/developer-tweets`
- `https://kaspa.news/api/focused-tweets`
- `https://kaspa.news/api/builder-tweets`
- `https://kaspa.news/api/kaspa-tweets` (top/engagement feed)

Then:
- Merge and de-duplicate by tweet `id`
- Filter locally by `author.username` + `createdAt` range (jq/python)
- Always use the FULL time range asked — never shorten it
- Show everything found, don't pre-filter

### How to format
Group by date (newest first). Within each date, show standalone posts (📝/💬) first, then notable replies (↩️).

```
📅 Feb 17 — [short description of the day's themes]

📝 @username
Full tweet text...
[SOURCE](url)

💬 @username
Quote tweet text...
[SOURCE](url)

↩️ To @other_user: "Reply text shown in quotes..."
[SOURCE](url)

---

📅 Feb 16 — [description]

📝 @username
...
```

### Rules
- `📅 Feb 17` date headers with em dash + brief theme summary
- `---` separator between date groups
- Standalone posts first (📝/💬), replies below (↩️)
- Replies: `↩️ To @recipient: "quoted reply text..."` — shows who they're replying to
- Replies with just context/people mentioned: `↩️ On [topic] with @user: "text..."`
- Short/trivial replies (e.g. "100%", "Perfect", "sure") can be omitted unless they're funny or notable
- At the end, add a brief editorial summary of the arc/themes across the period
- X linkification still applies (LLM adds @handle, #tag, $CASHTAG links)

## DO NOT
- EDIT, TRIM, SHORTEN, OR REWRITE tweet text — show it EXACTLY as the script outputs it
- Summarize tweets into one-liners
- Add bold formatting to usernames
- Change emoji positions or add extra emojis
- Add separator lines (━━━)
- Add "(latest N)" to headers
- Show the quoted tweet's source text
- Merge same-author tweets together
- Add type labels like "— 📝 Tweet" after the time
- Strip or modify the full tweet text


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "atl4so",
  "slug": "kaspa-news",
  "displayName": "Kaspa News",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771449823689,
    "commit": "https://github.com/openclaw/skills/commit/7597a5c8ce1575add82351e69106c01bf6c3342f"
  },
  "history": []
}
```

### scripts/kaspa-news.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Kaspa News CLI — uses public kaspa.news API endpoints (no API keys)
API_BASE="https://kaspa.news/api"

LIMIT=10
JSON=false
SINCE=""
SOURCES=false
CMD=""

usage() {
  cat <<'EOF'
kaspa-news — Kaspa ecosystem news from public kaspa.news APIs

USAGE:
  kaspa-news <command> [options]

COMMANDS:
  focused     Curated community tweets (no replies)
  builders    Ecosystem/builder tweets (no replies)
  top         Highest engagement tweets (by views)
  developers  Developer tweets (includes replies)
  videos      Latest YouTube videos
  reddit      Latest Reddit posts
  pulse       Latest AI pulse report

OPTIONS:
  -n, --limit N     Number of items (default: 10)
  --json            Raw JSON output
  --since HOURS     Only items from last N hours
  --sources         Show clickable SOURCE links for pulse references
  -h, --help        Show this help
EOF
  exit 0
}

api_get() {
  local endpoint="$1"
  python3 - "$API_BASE" "$endpoint" <<'PY'
import requests, sys
base = sys.argv[1].rstrip('/')
endpoint = sys.argv[2].lstrip('/')
url = f"{base}/{endpoint}"
r = requests.get(url, timeout=30)
r.raise_for_status()
print(r.text)
PY
}

relative_time() {
  local ts="$1"
  local now epoch diff
  now=$(date +%s)
  epoch=$(date -d "${ts}" +%s 2>/dev/null || echo "$now")
  diff=$(( now - epoch ))
  if (( diff < 60 )); then echo "just now"
  elif (( diff < 3600 )); then echo "$(( diff / 60 ))m"
  elif (( diff < 86400 )); then echo "$(( diff / 3600 ))h"
  else echo "$(( diff / 86400 ))d"
  fi
}

apply_since_filter() {
  local data="$1" field="$2"
  if [[ -z "$SINCE" ]]; then
    echo "$data"
    return
  fi

  local cutoff
  cutoff=$(date -u -d "-${SINCE} hours" +%s 2>/dev/null || date -u +%s)

  echo "$data" | jq --arg field "$field" --argjson cutoff "$cutoff" '
    [ .[]
      | select(
          ((.[ $field ] // "")
            | tostring
            | sub("\\.[0-9]+\\+00:00$"; "Z")
            | sub("\\+00:00$"; "Z")
            | fromdateiso8601? // 0
          ) >= $cutoff
        )
    ]
  '
}

apply_limit() {
  local data="$1"
  echo "$data" | jq --argjson n "$LIMIT" '.[0:$n]'
}

decode_html() {
  local text="$1"
  text="${text//&gt;/>}"
  text="${text//&lt;/<}"
  text="${text//&amp;/&}"
  text="${text//&quot;/\"}"
  echo "$text"
}

strip_tco() {
  local text="$1"
  text=$(echo "$text" | sed -E 's/ ?https:\/\/t\.co\/[a-zA-Z0-9]+//g')
  echo "$text"
}

truncate_text() {
  local text="$1" max="${2:-200}"
  text=$(echo "$text" | tr '\n' ' ' | sed 's/  */ /g')
  if (( ${#text} > max )); then
    echo "${text:0:$max}..."
  else
    echo "$text"
  fi
}

expand_tco_links() {
  local text="$1" entities="$2"
  if [[ -z "$entities" || "$entities" == "null" ]]; then
    echo "$text"
    return
  fi

  # SECURITY: never embed untrusted tweet text/entities into inline code.
  # Pass both values as argv to avoid code injection via crafted payloads.
  local result
  result=$(python3 - "$text" "$entities" <<'PY' 2>/dev/null || true
import json, sys

text = sys.argv[1]
entities_raw = sys.argv[2]

try:
    ent = json.loads(entities_raw) if entities_raw else {}
    if isinstance(ent, str):
        ent = json.loads(ent)
    if not isinstance(ent, dict):
        ent = {}

    urls = ent.get('urls', [])
    if isinstance(urls, list):
        for u in urls:
            if not isinstance(u, dict):
                continue
            tco = u.get('url') or ''
            expanded = (u.get('expanded_url') or u.get('display_url') or '')
            if tco and expanded:
                text = text.replace(tco, expanded)
except Exception:
    pass

print(text)
PY
)

  if [[ -z "$result" ]]; then
    echo "$text"
  else
    echo "$result"
  fi
}

load_tweets() {
  local endpoint="${1:-kaspa-tweets}"
  api_get "$endpoint" | jq '
    [ .tweets[]
      | {
          author_username: (.author.username // "unknown"),
          text: (.text // ""),
          url: (.url // ""),
          is_quote: (.is_quote // false),
          is_reply: (.is_reply // false),
          quoted_tweet_author: (.quoted_tweet_author // ""),
          quoted_tweet_text: (.quoted_tweet_text // ""),
          in_reply_to_user: (.in_reply_to_user // ""),
          entities: (.entities // null),
          created_at: (.createdAt // ""),
          view_count: (.public_metrics.view_count // 0),
          category: (.category // "")
        }
    ]
  '
}

# Format tweets — 📝 tweet, 💬 quote, ↩️ reply
format_tweets() {
  local data="$1" include_views="${2:-false}"
  local count
  count=$(echo "$data" | jq 'length')
  for (( i=0; i<count; i++ )); do
    local user text ts url is_quote is_reply entities rel type_emoji views
    user=$(echo "$data" | jq -r ".[$i].author_username // \"unknown\"")
    text=$(echo "$data" | jq -r ".[$i].text // \"\"")
    ts=$(echo "$data" | jq -r ".[$i].created_at // \"\"")
    url=$(echo "$data" | jq -r ".[$i].url // \"\"")
    is_quote=$(echo "$data" | jq -r ".[$i].is_quote // false")
    is_reply=$(echo "$data" | jq -r ".[$i].is_reply // false")
    entities=$(echo "$data" | jq -c ".[$i].entities // null")
    views=$(echo "$data" | jq -r ".[$i].view_count // 0")
    rel=$(relative_time "$ts")

    if [[ "$is_quote" == "true" ]]; then type_emoji="💬"
    elif [[ "$is_reply" == "true" ]]; then type_emoji="↩️"
    else type_emoji="📝"; fi

    text=$(expand_tco_links "$text" "$entities")
    text=$(strip_tco "$text")
    text=$(decode_html "$text")
    text=$(truncate_text "$text" 300)

    if [[ "$include_views" == "true" ]]; then
      echo "${type_emoji} @${user} (${rel}) — 👁️ ${views}"
    else
      echo "${type_emoji} @${user} (${rel})"
    fi
    echo "${text}"
    if [[ -n "$url" && "$url" != "null" ]]; then
      echo "[SOURCE](${url})"
    fi
    echo ""
  done
}

cmd_focused() {
  local data
  data=$(load_tweets "focused-tweets")
  data=$(apply_since_filter "$data" "created_at")
  data=$(echo "$data" | jq 'sort_by(.created_at) | reverse')
  data=$(apply_limit "$data")

  if $JSON; then echo "$data" | jq .; return; fi
  echo "🎯 Focused Tweets"
  echo ""
  format_tweets "$data" "false"
}

cmd_builders() {
  local data
  data=$(load_tweets "builder-tweets")
  data=$(apply_since_filter "$data" "created_at")
  data=$(echo "$data" | jq 'sort_by(.created_at) | reverse')
  data=$(apply_limit "$data")

  if $JSON; then echo "$data" | jq .; return; fi
  echo "🔨 Ecosystem Tweets"
  echo ""
  format_tweets "$data" "false"
}

cmd_top() {
  local data
  data=$(load_tweets "kaspa-tweets")
  data=$(apply_since_filter "$data" "created_at")
  data=$(echo "$data" | jq 'sort_by(.view_count) | reverse')
  data=$(apply_limit "$data")

  if $JSON; then echo "$data" | jq .; return; fi
  echo "🔥 Top Tweets"
  echo ""
  format_tweets "$data" "true"
}

cmd_developers() {
  local data
  data=$(load_tweets "developer-tweets")
  data=$(apply_since_filter "$data" "created_at")
  data=$(echo "$data" | jq 'sort_by(.created_at) | reverse')
  data=$(apply_limit "$data")

  if $JSON; then echo "$data" | jq .; return; fi
  echo "💻 Developer Tweets"
  echo ""
  format_tweets "$data" "false"
}

cmd_videos() {
  local data
  data=$(api_get "kaspa-videos" | jq '
    [ .videos[]
      | {
          video_id: (.id // ""),
          title: (.title // ""),
          channel_title: (.channelTitle // ""),
          published_at: (.publishedAt // ""),
          view_count: (.viewCount // 0),
          like_count: (.likeCount // 0)
        }
    ]
    | sort_by(.published_at)
    | reverse
  ')
  data=$(apply_since_filter "$data" "published_at")
  data=$(apply_limit "$data")

  if $JSON; then echo "$data" | jq .; return; fi
  echo "📺 Kaspa Videos"
  echo ""
  local count
  count=$(echo "$data" | jq 'length')
  for (( i=0; i<count; i++ )); do
    local vid title channel views likes ts rel
    vid=$(echo "$data" | jq -r ".[$i].video_id // \"\"")
    title=$(echo "$data" | jq -r ".[$i].title // \"\"")
    channel=$(echo "$data" | jq -r ".[$i].channel_title // \"\"")
    views=$(echo "$data" | jq -r ".[$i].view_count // 0")
    likes=$(echo "$data" | jq -r ".[$i].like_count // 0")
    ts=$(echo "$data" | jq -r ".[$i].published_at // \"\"")
    rel=$(relative_time "$ts")
    echo "📺 ${title}"
    echo "  📡 ${channel} | 👁️ ${views} | ❤️ ${likes} | ${rel}"
    echo "  🔗 https://youtube.com/watch?v=${vid}"
    echo ""
  done
}

cmd_reddit() {
  local data
  data=$(api_get "reddit-posts" | jq '
    [ .posts[]
      | {
          id: (.id // ""),
          title: (.title // ""),
          author: (.author // ""),
          score: (.score // 0),
          created_at: (.created_at // "")
        }
    ]
    | sort_by(.created_at)
    | reverse
  ')
  data=$(apply_since_filter "$data" "created_at")
  data=$(apply_limit "$data")

  if $JSON; then echo "$data" | jq .; return; fi
  echo "🟠 Kaspa Reddit"
  echo ""
  local count
  count=$(echo "$data" | jq 'length')
  for (( i=0; i<count; i++ )); do
    local rid title author score ts rel
    rid=$(echo "$data" | jq -r ".[$i].id // \"\"")
    title=$(echo "$data" | jq -r ".[$i].title // \"\"")
    author=$(echo "$data" | jq -r ".[$i].author // \"\"")
    score=$(echo "$data" | jq -r ".[$i].score // 0")
    ts=$(echo "$data" | jq -r ".[$i].created_at // \"\"")
    rel=$(relative_time "$ts")
    echo "🟠 ${title}"
    echo "  👤 u/${author} | ⬆️ ${score} | ${rel}"
    echo "  🔗 https://reddit.com/r/kaspa/comments/${rid}"
    echo ""
  done
}

cmd_pulse() {
  local raw report rid ts model title summary rel
  raw=$(api_get "reports")
  report=$(echo "$raw" | jq '.report // {}')

  if $JSON; then echo "$report" | jq .; return; fi

  # --since support
  if [[ -n "$SINCE" ]]; then
    local cutoff epoch
    cutoff=$(date -u -d "-${SINCE} hours" +%s 2>/dev/null || date -u +%s)
    ts=$(echo "$report" | jq -r '.created_at // ""')
    epoch=$(date -d "${ts}" +%s 2>/dev/null || echo 0)
    if (( epoch < cutoff )); then
      echo "📊 Kaspa Pulse"
      echo ""
      echo "No reports in the last ${SINCE}h."
      return
    fi
  fi

  rid=$(echo "$report" | jq -r '.id // ""')
  ts=$(echo "$report" | jq -r '.created_at // ""')
  rel=$(relative_time "$ts")

  # executive_summary may be a JSON string payload or plain text
  local es parsed
  es=$(echo "$report" | jq -r '.executive_summary // ""')
  parsed=$(python3 - "$es" <<'PY'
import json, sys
s = sys.argv[1]
out = {"title": "Untitled", "summary": s}
try:
    obj = json.loads(s)
    if isinstance(obj, dict):
        out["title"] = obj.get("report_title") or "Untitled"
        out["summary"] = obj.get("executive_summary") or s
except Exception:
    pass
print(json.dumps(out))
PY
)
  title=$(echo "$parsed" | jq -r '.title // "Untitled"')
  summary=$(echo "$parsed" | jq -r '.summary // ""')

  echo "📊 Kaspa Pulse"
  echo ""
  echo "[REPORT HERE](https://kaspa.news/pulse/${rid})"
  echo ""
  echo "📊 ${title}"
  echo "  🕐 ${rel}"
  echo ""

  if [[ -n "$summary" && "$summary" != "null" ]]; then
    local short_summary
    short_summary="${summary:0:500}"
    if (( ${#summary} > 500 )); then
      short_summary="${short_summary}..."
    fi
    if $SOURCES; then
      short_summary=$(echo "$short_summary" | sed -E 's/@([a-zA-Z0-9_]+) \[source\]\(([0-9]+)\)/@\1 [SOURCE](https:\/\/x.com\/\1\/status\/\2)/g')
    else
      short_summary=$(echo "$short_summary" | sed -E 's/ - @[a-zA-Z0-9_]+ \[source\]\([0-9]+\)//g')
    fi
    echo "  ${short_summary}"
    echo ""
  fi
}

# Parse args
while [[ $# -gt 0 ]]; do
  case "$1" in
    focused|builders|top|developers|videos|reddit|pulse)
      CMD="$1"; shift ;;
    -n|--limit)
      LIMIT="$2"; shift 2 ;;
    --json)
      JSON=true; shift ;;
    --sources)
      SOURCES=true; shift ;;
    --since)
      SINCE="$2"; shift 2 ;;
    -h|--help)
      usage ;;
    *)
      echo "Unknown: $1. Run with --help"; exit 1 ;;
  esac
done

if [[ -z "$CMD" ]]; then
  usage
fi

"cmd_${CMD}"
```

