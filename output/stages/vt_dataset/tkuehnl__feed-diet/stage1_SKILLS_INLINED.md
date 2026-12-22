---
name: feed-diet
version: 0.1.1
description: Audit your information diet across HN and RSS feeds — beautiful reports with category breakdowns, ASCII charts, and personalized recommendations.
author: Anvil AI
tags: [productivity, reading, analysis, hacker-news, rss, information-diet, discord, discord-v2]
---

# 🍽️ Feed Diet

Audit your information diet and get a gorgeous report showing what you actually consume.

## Trigger

Activate when the user mentions any of:
- "feed diet"
- "information diet"
- "audit my feeds"
- "what am I reading"
- "analyze my HN"
- "reading habits"
- "content diet"
- "feed report"

## Instructions

### Audit Mode (default)

1. **Determine the data source.** Ask the user for one of:
   - A **Hacker News username** (e.g., "tosh")
   - An **OPML file** path containing RSS feed subscriptions

2. **Fetch the content.** Run the appropriate fetch script:
   ```bash
   # For HN:
   bash "$SKILL_DIR/scripts/hn-fetch.sh" USERNAME 100
   
   # For OPML:
   bash "$SKILL_DIR/scripts/opml-parse.sh" /path/to/feeds.opml
   ```

3. **Classify items.** Pipe the fetched items through the classifier:
   ```bash
   cat items.jsonl | bash "$SKILL_DIR/scripts/classify.sh" > classified.jsonl
   ```
   The classifier uses LLM (if ANTHROPIC_API_KEY or OPENAI_API_KEY is set) or falls back to keyword matching.

4. **Generate the report.** Run the main entry point:
   ```bash
   bash "$SKILL_DIR/scripts/feed-diet.sh" audit --hn USERNAME --limit 100
   ```

5. **Present the report** to the user. The output is Markdown — render it directly.

### Digest Mode (weekly curated reading)

When the user wants a filtered reading list based on their goals:

```bash
bash "$SKILL_DIR/scripts/feed-diet.sh" digest --hn USERNAME --goal "systems programming, distributed systems" --days 7
```

### Quick Reference

| Command | Description |
|---------|-------------|
| `feed-diet audit --hn USER` | Full diet audit for an HN user |
| `feed-diet audit --opml FILE` | Full diet audit from RSS feeds |
| `feed-diet digest --hn USER --goal "X"` | Weekly digest filtered by goals |

### Notes for the Agent

- **Be conversational.** After presenting the report, offer observations like "Looks like you're heavy on news — want me to suggest some deeper technical feeds?"
- **Suggest the digest mode** if the user seems interested in filtering their reading.
- **The report is the star.** Don't summarize it — present it in full. It's designed to be screenshot-worthy.
- If classification seems off, mention that setting an LLM API key improves accuracy.

### Discord v2 Delivery Mode (OpenClaw v2026.2.14+)

When the conversation is happening in a Discord channel:

- Send a compact first summary (top category, diversity score, top 2 recommendations), then ask if the user wants the full report.
- Keep the first response under ~1200 characters and avoid wide category tables in the first message.
- If Discord components are available, include quick actions:
  - `Show Full Diet Report`
  - `Generate Weekly Digest`
  - `Show Recommendations`
- If components are not available, provide the same follow-ups as a numbered list.
- Prefer short follow-up chunks (<=15 lines per message) when sharing long reports.

## References

- `scripts/feed-diet.sh` — Main entry point
- `scripts/hn-fetch.sh` — Hacker News story fetcher
- `scripts/opml-parse.sh` — OPML/RSS feed parser
- `scripts/classify.sh` — Batch content classifier (LLM + fallback)
- `scripts/common.sh` — Shared utilities and formatting

## Examples

### Example 1: HN Audit

**User:** "Audit my HN reading diet — my username is tosh"

**Agent runs:**
```bash
bash "$SKILL_DIR/scripts/feed-diet.sh" audit --hn tosh --limit 50
```

**Output:** A full Markdown report with category breakdown table, top categories with sample items, surprising finds, and recommendations.

### Example 2: Weekly Digest

**User:** "Give me a digest of what's relevant to my work on compilers and programming languages"

**Agent runs:**
```bash
bash "$SKILL_DIR/scripts/feed-diet.sh" digest --hn tosh --goal "compilers, programming languages, parsers" --days 7
```

**Output:** A curated reading list of 10-20 items ranked by relevance to the user's goals.

### Example 3: RSS Feed Audit

**User:** "Here's my OPML file, tell me what my feed diet looks like"

**Agent runs:**
```bash
bash "$SKILL_DIR/scripts/feed-diet.sh" audit --opml /path/to/feeds.opml
```

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## v0.1.1 — 2026-02-16

### Added
- Discord v2 delivery guidance in `SKILL.md` for OpenClaw v2026.2.14+:
  - Compact first response with key diet insights
  - Component-style quick actions
  - Numbered fallback when components are unavailable
- `discord` and `discord-v2` tags in skill metadata

### Changed
- README: added "OpenClaw Discord v2 Ready" compatibility section.
- Script and metadata versions bumped to `0.1.1`.
- README/sample output version strings updated to `0.1.1`.

### Fixed
- `classify.sh`: replaced hand-built JSON request/payload assembly with `jq -n --arg` construction.
- `classify.sh`: LLM request bodies now built via jq and parsed via jq for safer JSON handling.
- `feed-diet.sh`: fallback category assignment now uses jq JSON merge instead of ad-hoc Python mutation.

## v0.1.0 — 2026-02-15

### 🎉 Initial Release

**Feed Diet** — Audit your information diet across HN and RSS feeds.

#### Features
- **HN Audit:** Analyze any Hacker News user's submitted stories by category
- **OPML/RSS Audit:** Parse OPML files, fetch recent items from each feed, classify them
- **Beautiful Reports:** Markdown tables with ASCII bar charts (█ blocks), emoji, percentages
- **7 content categories:** deep-technical, news, opinion, drama, entertainment, tutorial, meta
- **Surprising Finds:** Automated insights ("62% drama — do you really want that?")
- **Recommendations:** Personalized suggestions based on your diet composition
- **Weekly Digest Mode:** Filter content by your goals, get a curated reading list
- **Batch LLM classification:** 25 items per API call for token efficiency
- **Keyword fallback:** Works without an LLM API key (rule-based classification)
- **Parallel fetching:** Concurrent HN API calls for speed

#### Data Sources
- ✅ Hacker News (username → stories)
- ✅ RSS/Atom feeds via OPML

#### Coming in v0.1.2
- Reddit user history
- YouTube subscription analysis
- Feed-by-feed quality scores for OPML
- Trend analysis (how your diet changed over time)

### README.md

# 🍽️ Feed Diet

> **Audit your information diet.** See what you actually consume across Hacker News and RSS feeds — then decide if that's what you want.

Feed Diet fetches your reading history, classifies every item into 7 categories using LLM (or smart keyword matching), and generates a gorgeous report you'll want to screenshot.

## OpenClaw Discord v2 Ready

Compatible with OpenClaw Discord channel behavior documented for v2026.2.14+:
- Compact first summary (top category + recommendations), full report on demand
- Component-style quick actions when available (`Show Full Diet Report`, `Generate Weekly Digest`, `Show Recommendations`)
- Numbered-list fallback when components are unavailable

## Install

```bash
clawhub install feed-diet
```

## Quick Start

```bash
# Audit an HN account
./scripts/feed-diet.sh audit --hn tosh --limit 50

# Audit your RSS feeds
./scripts/feed-diet.sh audit --opml ~/feeds.opml

# Get a goal-focused weekly digest
./scripts/feed-diet.sh digest --hn tosh --goal "systems, compilers, rust" --days 7
```

## What You Get

### Full Diet Report

```
# 🍽️  Feed Diet Report

**Source:** HN user: tosh (last 50 stories)
**Items analyzed:** 50
**Generated by:** Feed Diet v0.1.1

## 📊 Category Breakdown

| Rank | Category | Count | Pct | Distribution |
|------|----------|------:|----:|--------------|
| 1 | 🔬 deep-technical | 22 | 44.0% | `█████████░░░░░░░░░░░` |
| 2 | 📰 news | 11 | 22.0% | `████░░░░░░░░░░░░░░░░` |
| 3 | 💬 opinion | 6 | 12.0% | `██░░░░░░░░░░░░░░░░░░` |
| 4 | 📚 tutorial | 4 | 8.0% | `██░░░░░░░░░░░░░░░░░░` |
| 5 | 🪞 meta | 4 | 8.0% | `██░░░░░░░░░░░░░░░░░░` |
| 6 | 🎮 entertainment | 2 | 4.0% | `█░░░░░░░░░░░░░░░░░░░` |
| 7 | 🔥 drama | 1 | 2.0% | `░░░░░░░░░░░░░░░░░░░░` |

## 🏆 Top Categories

🥇 **🔬 deep-technical** — 44.0% (22 items)
   • What the hell is Forth? (2019)
   • How many registers does an x86-64 CPU have? (2020)
   • Moving Forth (1993)

🥈 **📰 news** — 22.0% (11 items)
   • ByteDance Seed 2.0
   • Starlink is connecting more than 10M active customers
   • MiniMax M2.5 weights

🥉 **💬 opinion** — 12.0% (6 items)
   • OpenAI Should Build Slack
   • Taste for Makers
   • The Final Bottleneck

## 🤔 Surprising Finds

🔬 **44.0% deep-technical** — Impressive depth! You're investing in real understanding.

😤 **0% entertainment** — All work and no play! Consider some lighter content.

💬 **Opinion-to-Tutorial ratio: 1.5:1** — You're reading a lot more opinions than practical guides.

🌈 **Diversity score: 100%** — Excellent variety! You're reading across many categories.

## 💡 Recommendations

1. 📚 **More tutorials:** Active learning beats passive reading. Seek out how-to content.
2. 🎮 **Have some fun:** A healthy diet includes some entertainment and humor.
3. ⚖️ **Balance opinions with practice:** For every opinion piece, read a tutorial or paper.

## 📈 Quick Stats

- **Total items:** 50
- **Categories used:** 7/7
- **Diversity score:** 100%
- **Top 3 concentration:** 78.0%
- **#1 category:** 🔬 deep-technical (44.0%)

---
*Generated by Feed Diet v0.1.1 🍽️*
```

### Weekly Digest

```
# 📬 Weekly Feed Diet Digest

**Goal:** systems programming, compilers, Forth
**Source:** HN user: tosh (last 7 days)
**Matching items:** 12 (showing top 12)

## 🎯 Your Curated Reading List

 1. 🔬 [What the hell is Forth? (2019)](https://blog.information-superhighway.net/...)
 2. 🔬 [How many registers does an x86-64 CPU have?](https://blog.yossarian.net/2020/11/30/...)
 3. 🔬 [Moving Forth (1993)](https://www.bradrodriguez.com/papers/moving1.htm)
 4. 📚 [1x Forth: Chuck Moore on Forth (1999)](https://www.youtube.com/watch?v=NK0NwqF8F0k)
 5. 🔬 [colorForth Tokens (2022)](https://www.youtube.com/watch?v=zl5IEpUBxfc)
 6. 🔬 [jonesforth](https://github.com/nornagon/jonesforth)
 7. 📰 [Cognate](https://cognate-lang.github.io/)
 8. 📰 [uiua 0.18.0](https://www.uiua.org/blog/uiua-0.18.0)
 9. 🔬 [colorForth](https://colorforth.github.io/cf.htm)
10. 📚 [Advent of Code in Forth](https://www.youtube.com/watch?v=jAFz8Maxvr4)

**Digest breakdown:** 🔬 deep-technical: 6, 📰 news: 2, 📚 tutorial: 2

---
*Feed Diet Weekly Digest v0.1.1 🍽️*
```

## Categories

| Category | Emoji | Description |
|----------|-------|-------------|
| `deep-technical` | 🔬 | Papers, systems design, low-level programming |
| `news` | 📰 | Announcements, releases, current events |
| `opinion` | 💬 | Editorials, essays, hot takes |
| `drama` | 🔥 | Controversy, outrage, conflict |
| `entertainment` | 🎮 | Fun, humor, lifestyle, art |
| `tutorial` | 📚 | How-tos, guides, educational content |
| `meta` | 🪞 | Industry navel-gazing, AI hype, meta-discussion |

## Configuration

### LLM Classification (recommended)

Set one of these environment variables for high-quality classification:

```bash
export ANTHROPIC_API_KEY="sk-ant-..."   # Uses Claude
export OPENAI_API_KEY="sk-..."          # Uses GPT-4o-mini
```

Without an API key, Feed Diet falls back to keyword-based classification — decent but not as nuanced.

### Options

| Flag | Default | Description |
|------|---------|-------------|
| `--hn USER` | — | Hacker News username |
| `--opml FILE` | — | Path to OPML file |
| `--limit N` | 100 | Max items to analyze |
| `--goal "X"` | — | Goal topics for digest (comma-separated) |
| `--days N` | 7 | Lookback window for digest |
| `--output FILE` | stdout | Write report to file |

## How It Works

1. **Fetch** — Pulls your submitted stories from HN API or items from RSS feeds
2. **Classify** — Batches of 25 items sent to LLM for categorization (or keyword fallback)
3. **Report** — Generates Markdown with ASCII charts, insights, and recommendations
4. **Digest** — (Optional) Filters items by your stated goals for a curated reading list

## Requirements

- `bash` 4+
- `curl`
- `python3` (for JSON parsing — no pip packages needed)
- Optional: `ANTHROPIC_API_KEY` or `OPENAI_API_KEY` for LLM classification

## Roadmap (v0.1.2+)

- [ ] Reddit user history analysis
- [ ] YouTube subscription audit
- [ ] Feed-by-feed quality scores
- [ ] Diet trend tracking over time
- [ ] Export to HTML with actual pie charts
- [ ] "Focus mode" — block categories during work hours

## License

MIT

---

Built by **[Anvil AI](https://anvil-ai.io)**.



## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tkuehnl",
  "slug": "feed-diet",
  "displayName": "feed-diet",
  "latest": {
    "version": "0.2.1",
    "publishedAt": 1771717266531,
    "commit": "https://github.com/openclaw/skills/commit/a5d1c5de36903901bbe856069fe2f14ba284afed"
  },
  "history": [
    {
      "version": "0.2.0",
      "publishedAt": 1771471504856,
      "commit": "https://github.com/openclaw/skills/commit/9c2bb0dcc8281ef9e46200cfe452932fa717524b"
    },
    {
      "version": "0.1.2",
      "publishedAt": 1771315083365,
      "commit": "https://github.com/openclaw/skills/commit/f42622328337d7a445ca48d8cfdaaa1e356bb22f"
    }
  ]
}
```

### scripts/classify.sh

```shell
#!/usr/bin/env bash
# classify.sh — Batch-classify content items using LLM
# Reads JSON lines from stdin, outputs JSON lines with added "category" field
#
# Usage: cat items.jsonl | ./classify.sh
#
# Each input line must have at minimum: {"title": "...", ...}
# Output adds: {"title": "...", "category": "deep-technical", ...}
#
# Strategy: batches of 25 items per LLM call for token efficiency

set -euo pipefail
source "$(dirname "$0")/common.sh"

BATCH_SIZE="${FEED_DIET_BATCH_SIZE:-25}"

if ! command -v jq >/dev/null 2>&1; then
  err "jq is required for safe JSON construction in classify.sh"
  exit 1
fi

# ─── Read all items ──────────────────────────────────────────────────
ITEMS=()
while IFS= read -r line; do
  [ -z "$line" ] && continue
  ITEMS+=("$line")
done

TOTAL=${#ITEMS[@]}
if [ "$TOTAL" -eq 0 ]; then
  err "No items to classify. Pipe JSON lines to stdin."
  exit 1
fi

info "Classifying ${TOTAL} items in batches of ${BATCH_SIZE}..."

# ─── Process in batches ──────────────────────────────────────────────
CLASSIFIED=0

for ((i = 0; i < TOTAL; i += BATCH_SIZE)); do
  BATCH_END=$((i + BATCH_SIZE))
  [ "$BATCH_END" -gt "$TOTAL" ] && BATCH_END=$TOTAL
  BATCH_COUNT=$((BATCH_END - i))

  # Build the batch JSON array safely via jq
  BATCH_JSON="[]"
  for ((j = i; j < BATCH_END; j++)); do
    ITEM="${ITEMS[$j]}"
    TITLE=$(printf '%s' "$ITEM" | jq -r '.title // .item_title // ""' 2>/dev/null || echo "")
    URL=$(printf '%s' "$ITEM" | jq -r '.url // ""' 2>/dev/null || echo "")

    ENTRY=$(jq -cn --argjson idx "$j" --arg title "$TITLE" --arg url "$URL" \
      '{idx: $idx, title: $title, url: $url}')
    BATCH_JSON=$(jq -cn --argjson arr "$BATCH_JSON" --argjson entry "$ENTRY" '$arr + [$entry]')
  done

  # Build the classification prompt
  PROMPT="Classify each item into exactly one category. Categories:
- deep-technical: In-depth technical content, papers, systems design, low-level programming
- news: Current events, announcements, product releases, launches
- opinion: Takes, editorials, essays, personal perspectives  
- drama: Controversy, outrage, interpersonal conflict, firings, scandals
- entertainment: Fun, humor, lifestyle, games, art
- tutorial: How-tos, guides, educational content, documentation
- meta: Navel-gazing about tech industry itself, AI hype cycles, meta-discussion

Items to classify:
${BATCH_JSON}

Respond with ONLY a JSON array of objects, each with \"idx\" (number) and \"category\" (string).
Example: [{\"idx\":0,\"category\":\"news\"},{\"idx\":1,\"category\":\"deep-technical\"}]
No explanation, no markdown fences, just the JSON array."

  # Call LLM via the agent's classify endpoint or fallback to rule-based
  RESULT=""
  
  # Method 1: Use openclaw llm if available
  if command -v openclaw &>/dev/null; then
    RESULT=$(echo "$PROMPT" | openclaw llm --raw 2>/dev/null) || RESULT=""
  fi

  # Method 2: Use the ANTHROPIC_API_KEY directly
  if [ -z "$RESULT" ] && [ -n "${ANTHROPIC_API_KEY:-}" ]; then
    request_body=$(jq -n \
      --arg model "claude-sonnet-4-20250514" \
      --arg prompt "$PROMPT" \
      '{
        model: $model,
        max_tokens: 1024,
        messages: [{role: "user", content: $prompt}]
      }')
    RESULT=$(printf '%s' "$request_body" | curl -sf --max-time 30 \
      -H "x-api-key: ${ANTHROPIC_API_KEY}" \
      -H "anthropic-version: 2023-06-01" \
      -H "content-type: application/json" \
      -d @- \
      https://api.anthropic.com/v1/messages 2>/dev/null | jq -r '.content[0].text // empty' 2>/dev/null) || RESULT=""
  fi

  # Method 3: Use OPENAI_API_KEY
  if [ -z "$RESULT" ] && [ -n "${OPENAI_API_KEY:-}" ]; then
    request_body=$(jq -n \
      --arg model "gpt-4o-mini" \
      --arg prompt "$PROMPT" \
      '{
        model: $model,
        max_tokens: 1024,
        messages: [{role: "user", content: $prompt}]
      }')
    RESULT=$(printf '%s' "$request_body" | curl -sf --max-time 30 \
      -H "Authorization: Bearer ${OPENAI_API_KEY}" \
      -H "content-type: application/json" \
      -d @- \
      https://api.openai.com/v1/chat/completions 2>/dev/null | jq -r '.choices[0].message.content // empty' 2>/dev/null) || RESULT=""
  fi

  # Method 4: Rule-based fallback (keyword matching)
  if [ -z "$RESULT" ]; then
    warn "No LLM available — using keyword-based classification (set ANTHROPIC_API_KEY or OPENAI_API_KEY for better results)"
    RESULT="[]"
    for ((j = i; j < BATCH_END; j++)); do
      ITEM="${ITEMS[$j]}"
      CATEGORY=$(echo "$ITEM" | python3 -c "
import json, sys, re
item = json.load(sys.stdin)
title = (item.get('title','') or item.get('item_title','')).lower()
url = item.get('url','').lower()
combined = title + ' ' + url

# Score-based classification — each category gets a score, highest wins
scores = {
    'tutorial': 0,
    'drama': 0,
    'opinion': 0,
    'entertainment': 0,
    'meta': 0,
    'deep-technical': 0,
    'news': 0,
}

# Tutorial signals
for w in ['tutorial', 'how to', 'howto', 'guide', 'getting started', 'introduction to', 'learn ', 'beginner', 'step by step', 'walkthrough', 'cookbook', 'cheat sheet', 'tips for', 'primer']:
    if w in title: scores['tutorial'] += 3
for w in ['tutorial', 'howto', 'guide', 'learn']:
    if w in url: scores['tutorial'] += 2

# Drama signals
for w in ['fired', 'scandal', 'controversy', 'toxic', 'outrage', 'lawsuit', 'sues', 'accused', 'backlash', 'layoff', 'layoffs', 'boycott', 'harass', 'abuse', 'whistleblow', 'leak', 'exposed', 'betrayed']:
    if w in title: scores['drama'] += 4
for w in ['drama', 'fight', 'war between', 'feud']:
    if w in title: scores['drama'] += 3

# Opinion signals
for w in ['opinion', 'editorial', 'why i ', 'why you should', 'hot take', 'unpopular', 'manifesto', 'letter to', 'open letter', 'i think', 'we need to talk', 'my experience', 'lessons learned', 'what i learned', 'reflections on', 'in defense of', 'against ', 'the case for', 'the case against', 'stop using', 'you don']:
    if w in title: scores['opinion'] += 3
for w in ['essay', 'take', 'should', 'must', 'need']:
    if w in title: scores['opinion'] += 1
for w in ['paulgraham.com', 'blog', 'medium.com', 'substack']:
    if w in url: scores['opinion'] += 1

# Entertainment signals
for w in ['game', 'humor', 'funny', 'art ', 'music', 'movie', 'meme', 'comic', 'joke', 'easter egg', 'pixel', 'animation', 'demoscene', 'demo ', 'ascii art', 'generative art', 'creative coding', 'toy', 'puzzle', 'fun ', 'play ', 'retro']:
    if w in title: scores['entertainment'] += 3
for w in ['youtube.com']:
    if w in url and not any(t in title for t in ['talk', 'lecture', 'conference', 'presentation']): scores['entertainment'] += 1

# Meta signals
for w in ['state of', 'future of', 'is dead', 'is dying', 'hype', 'bubble', 'hn ', 'hacker news', 'big tech', 'silicon valley', 'tech industry', 'vc ', 'venture capital', 'startup ecosystem', 'ai hype', 'ai bubble', 'tech culture', 'developer experience', 'dx ', 'what happened to']:
    if w in title: scores['meta'] += 3
for w in ['industry', 'market', 'trend']:
    if w in title: scores['meta'] += 1

# Deep-technical signals
for w in ['paper', 'algorithm', 'implementation', 'kernel', 'compiler', 'cpu', 'gpu', 'database', 'distributed system', 'protocol', 'bytecode', 'assembly', 'forth', 'lisp', 'low-level', 'garbage collect', 'parser', 'register', 'cache', 'virtual machine', 'type system', 'formal verif', 'proof', 'theorem', 'optimization', 'scheduler', 'file system', 'filesystem', 'memory model', 'concurrency', 'lock-free', 'b-tree', 'hash table', 'tcp', 'udp', 'syscall', 'interrupt', 'elf ', 'linker', 'loader', 'binary', 'disassemb', 'reverse engineer', 'exploit', 'buffer overflow', 'jit', 'aot', 'ir ', 'llvm', 'codegen', 'instruction set', 'isa ', 'risc', 'cisc', 'fpga', 'verilog', 'hdl', 'simd', 'vector', 'matrix', 'eigenvalue', 'neural net', 'transformer', 'attention', 'backprop', 'gradient']:
    if w in title: scores['deep-technical'] += 3
# URL-based tech signals
for w in ['arxiv.org', '.pdf', 'acm.org', 'ieee.org', 'usenix.org', 'github.com']:
    if w in url: scores['deep-technical'] += 2
# Programming language names in title (strong tech signal)
for w in ['rust ', 'zig ', 'haskell', 'ocaml', 'erlang', 'elixir', 'clojure', 'scheme', 'racket', 'prolog', 'cobol', 'fortran', 'ada ', 'apl', 'smalltalk', 'forth ', 'colorforth']:
    if w in title: scores['deep-technical'] += 2
# General tech terms
for w in ['programming', 'software', 'hardware', 'chip', 'processor', 'architecture', 'networking', 'cryptograph', 'encryption', 'hash', 'compression', 'encoding', 'unicode', 'utf', 'font', 'rendering', 'graphics', 'opengl', 'vulkan', 'webgl', 'shader', 'rasteriz']:
    if w in title: scores['deep-technical'] += 1
# Date patterns like (YYYY) or [YYYY] suggest classic/historical technical content
if re.search(r'[\(\[](19[0-9]{2}|20[01][0-9])[\)\]]', title):
    scores['deep-technical'] += 2

# News signals
for w in ['release', 'launched', 'announces', 'announced', 'ships', 'introduces', 'now available', 'raises', 'funding', 'acquired', 'acquisition', 'ipo', 'series a', 'series b', 'million', 'billion', 'partnership', 'joins', 'hires']:
    if w in title: scores['news'] += 3
for w in ['new', 'update', 'version', 'v1', 'v2', 'v3', 'v4', 'v0.', 'v1.', 'v2.', 'beta', 'alpha', 'preview', 'release candidate', 'rc1', 'rc2', 'stable']:
    if w in title: scores['news'] += 2
# Product names / companies submitting new things
for w in ['apple', 'google', 'microsoft', 'amazon', 'meta ', 'openai', 'anthropic', 'nvidia']:
    if w in title: scores['news'] += 1

# Pick the highest-scoring category (default: news if all tied at 0)
best = max(scores, key=scores.get)
if scores[best] == 0:
    # Title-length heuristic: short titles with URLs tend to be project/news links
    # Longer titles tend to be opinion/essay
    if len(title) > 60:
        best = 'opinion'
    else:
        best = 'news'
print(best)
" 2>/dev/null)
      ENTRY=$(jq -cn --argjson idx "$j" --arg category "$CATEGORY" '{idx: $idx, category: $category}')
      RESULT=$(jq -cn --argjson arr "$RESULT" --argjson entry "$ENTRY" '$arr + [$entry]')
    done
  fi

  # Parse LLM result and merge with original items
  echo "$RESULT" | python3 -c "
import json, sys

# Parse the classification result
text = sys.stdin.read().strip()
# Strip markdown code fences if present
if text.startswith('\`\`\`'):
    text = text.split('\n', 1)[1] if '\n' in text else text[3:]
if text.endswith('\`\`\`'):
    text = text[:text.rfind('\`\`\`')]
text = text.strip()

try:
    classifications = json.loads(text)
except json.JSONDecodeError:
    # Try to extract JSON array from the text
    import re
    match = re.search(r'\[.*\]', text, re.DOTALL)
    if match:
        classifications = json.loads(match.group())
    else:
        classifications = []

# Build lookup
cat_map = {}
valid_cats = {'deep-technical','news','opinion','drama','entertainment','tutorial','meta'}
for c in classifications:
    idx = c.get('idx', -1)
    cat = c.get('category', 'news')
    if cat not in valid_cats:
        cat = 'news'
    cat_map[idx] = cat

# We need to output these for the batch processor
for idx, cat in sorted(cat_map.items()):
    print(json.dumps({'idx': idx, 'category': cat}))
" 2>/dev/null | while IFS= read -r CLASS_LINE; do
    IDX=$(echo "$CLASS_LINE" | python3 -c "import json,sys; print(json.load(sys.stdin)['idx'])" 2>/dev/null)
    CAT=$(echo "$CLASS_LINE" | python3 -c "import json,sys; print(json.load(sys.stdin)['category'])" 2>/dev/null)
    
    if [ -n "$IDX" ] && [ "$IDX" -ge 0 ] 2>/dev/null && [ "$IDX" -lt "$TOTAL" ]; then
      ORIG="${ITEMS[$IDX]}"
      echo "$ORIG" | CAT_ENV="$CAT" python3 -c "
import json, sys, os
item = json.load(sys.stdin)
item['category'] = os.environ['CAT_ENV']
print(json.dumps(item))
" 2>/dev/null
    fi
  done

  CLASSIFIED=$((CLASSIFIED + BATCH_COUNT))
  progress "$CLASSIFIED" "$TOTAL" "classifications"
done

progress_done
info "Classified ${CLASSIFIED} items"
```

### scripts/common.sh

```shell
#!/usr/bin/env bash
# common.sh — Shared utilities for feed-diet skill
# Part of the feed-diet Agent Skill (v0.1.1)

set -euo pipefail

# ─── Resolve SKILL_DIR ───────────────────────────────────────────────
SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SCRIPTS_DIR="${SKILL_DIR}/scripts"
CACHE_DIR="${XDG_CACHE_HOME:-$HOME/.cache}/feed-diet"
mkdir -p "$CACHE_DIR"

# ─── Categories ──────────────────────────────────────────────────────
CATEGORIES=(
  "deep-technical"
  "news"
  "opinion"
  "drama"
  "entertainment"
  "tutorial"
  "meta"
)

CATEGORY_EMOJI_deep_technical="🔬"
CATEGORY_EMOJI_news="📰"
CATEGORY_EMOJI_opinion="💬"
CATEGORY_EMOJI_drama="🔥"
CATEGORY_EMOJI_entertainment="🎮"
CATEGORY_EMOJI_tutorial="📚"
CATEGORY_EMOJI_meta="🪞"

CATEGORY_DESC_deep_technical="In-depth technical content, papers, systems design"
CATEGORY_DESC_news="Current events, announcements, releases"
CATEGORY_DESC_opinion="Takes, editorials, essays"
CATEGORY_DESC_drama="Controversy, outrage, interpersonal conflict"
CATEGORY_DESC_entertainment="Fun, humor, lifestyle"
CATEGORY_DESC_tutorial="How-tos, guides, educational"
CATEGORY_DESC_meta="Navel-gazing about tech industry, AI hype, meta-discussion"

# ─── Helpers ─────────────────────────────────────────────────────────

get_category_emoji() {
  local cat="$1"
  local var="CATEGORY_EMOJI_${cat//-/_}"
  echo "${!var:-❓}"
}

get_category_desc() {
  local cat="$1"
  local var="CATEGORY_DESC_${cat//-/_}"
  echo "${!var:-Unknown}"
}

# Generate a bar of █ blocks proportional to percentage
# Usage: bar_chart 45.2 [max_width]
bar_chart() {
  local pct="${1:-0}"
  local max_width="${2:-20}"
  local blocks
  blocks=$(echo "$pct $max_width" | awk '{printf "%d", ($1 / 100) * $2 + 0.5}')
  local bar=""
  for ((i = 0; i < blocks; i++)); do
    bar+="█"
  done
  # Pad with light blocks for visual reference
  local remaining=$((max_width - blocks))
  for ((i = 0; i < remaining; i++)); do
    bar+="░"
  done
  echo "$bar"
}

# Human-readable timestamp from Unix epoch
human_date() {
  local ts="$1"
  if command -v date &>/dev/null; then
    date -d "@${ts}" '+%Y-%m-%d' 2>/dev/null || date -r "${ts}" '+%Y-%m-%d' 2>/dev/null || echo "unknown"
  else
    echo "unknown"
  fi
}

# Safe JSON string extraction (no jq dependency — uses python3)
json_get() {
  local json="$1"
  local key="$2"
  echo "$json" | KEY_ENV="$key" python3 -c "
import json, sys, os
try:
    data = json.load(sys.stdin)
    val = data.get(os.environ['KEY_ENV'], '')
    if isinstance(val, list):
        print(json.dumps(val))
    else:
        print(val if val is not None else '')
except:
    print('')
" 2>/dev/null
}

# URL-safe fetch with timeout and retries
safe_fetch() {
  local url="$1"
  local max_retries="${2:-2}"
  local timeout="${3:-10}"
  local attempt=0
  while [ $attempt -lt $max_retries ]; do
    local result
    if result=$(curl -sf --max-time "$timeout" "$url" 2>/dev/null); then
      echo "$result"
      return 0
    fi
    attempt=$((attempt + 1))
    [ $attempt -lt $max_retries ] && sleep 1
  done
  return 1
}

# Progress indicator
progress() {
  local current="$1"
  local total="$2"
  local label="${3:-items}"
  if [ -t 2 ]; then
    printf "\r  ⏳ Fetching %s... %d/%d" "$label" "$current" "$total" >&2
  fi
}

progress_done() {
  if [ -t 2 ]; then
    printf "\r  ✅ Done!                              \n" >&2
  fi
}

err() {
  echo "❌ Error: $*" >&2
}

info() {
  echo "ℹ️  $*" >&2
}

warn() {
  echo "⚠️  $*" >&2
}
```

### scripts/feed-diet.sh

```shell
#!/usr/bin/env bash
# feed-diet.sh — Main entry point for the Feed Diet skill
# Audits your information diet and generates a beautiful report
#
# Usage:
#   ./feed-diet.sh audit   --hn USERNAME [--limit N]
#   ./feed-diet.sh audit   --opml FILE [--limit N]
#   ./feed-diet.sh digest  --hn USERNAME --goal "GOALS" [--days N]
#   ./feed-diet.sh report  < classified_items.jsonl
#
# Environment:
#   ANTHROPIC_API_KEY or OPENAI_API_KEY — for LLM classification
#   FEED_DIET_BATCH_SIZE — items per LLM batch (default: 25)

set -euo pipefail
source "$(dirname "$0")/common.sh"

VERSION="0.1.1"

# ─── Argument parsing ────────────────────────────────────────────────
COMMAND="${1:-help}"
shift || true

HN_USER=""
OPML_FILE=""
LIMIT=100
GOAL=""
DAYS=7
OUTPUT_FILE=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --hn)       HN_USER="$2"; shift 2 ;;
    --opml)     OPML_FILE="$2"; shift 2 ;;
    --limit)
      if ! [[ "$2" =~ ^[1-9][0-9]*$ ]]; then
        err "--limit must be a positive integer, got: $2"
        exit 1
      fi
      LIMIT="$2"; shift 2 ;;
    --goal)     GOAL="$2"; shift 2 ;;
    --days)
      if ! [[ "$2" =~ ^[1-9][0-9]*$ ]]; then
        err "--days must be a positive integer, got: $2"
        exit 1
      fi
      DAYS="$2"; shift 2 ;;
    --output|-o) OUTPUT_FILE="$2"; shift 2 ;;
    --help|-h)  COMMAND="help"; shift ;;
    *)          warn "Unknown option: $1"; shift ;;
  esac
done

# ─── Help ─────────────────────────────────────────────────────────────
show_help() {
  cat <<'EOF'

  🍽️  Feed Diet v0.1.1 — Audit Your Information Diet
  ═══════════════════════════════════════════════════

  USAGE:
    feed-diet audit  --hn USERNAME [--limit 100]     Audit HN submissions
    feed-diet audit  --opml feeds.opml [--limit 100] Audit RSS feeds
    feed-diet digest --hn USERNAME --goal "GOALS"    Weekly curated digest
    feed-diet help                                    Show this help

  OPTIONS:
    --hn USERNAME     Hacker News username to analyze
    --opml FILE       Path to OPML file with RSS feeds
    --limit N         Max items to analyze (default: 100)
    --goal "TOPICS"   Goal topics for digest mode (comma-separated)
    --days N          Days to look back for digest (default: 7)
    --output FILE     Write report to file instead of stdout

  EXAMPLES:
    feed-diet audit --hn tosh --limit 50
    feed-diet audit --opml ~/feeds.opml
    feed-diet digest --hn tosh --goal "systems, compilers, rust"

  ENVIRONMENT:
    ANTHROPIC_API_KEY   For LLM-powered classification (recommended)
    OPENAI_API_KEY      Alternative LLM provider
    (Falls back to keyword matching if neither is set)

EOF
}

# ─── Report generation ────────────────────────────────────────────────
generate_report() {
  local items_file="$1"
  local source_label="$2"
  local total
  total=$(wc -l < "$items_file" | tr -d ' ')

  ITEMS_FILE_ENV="$items_file" SOURCE_LABEL_ENV="$source_label" VERSION_ENV="$VERSION" python3 -c "
import json, sys, os
from collections import Counter, defaultdict

# Read classified items
items_file = os.environ['ITEMS_FILE_ENV']
source_label = os.environ['SOURCE_LABEL_ENV']
version = os.environ.get('VERSION_ENV', '0.1.1')
items = []
with open(items_file) as f:
    for line in f:
        line = line.strip()
        if line:
            try:
                items.append(json.loads(line))
            except:
                pass

total = len(items)
if total == 0:
    print('❌ No items to report on.')
    sys.exit(0)

# Count categories
cat_counts = Counter()
cat_items = defaultdict(list)
for item in items:
    cat = item.get('category', 'news')
    cat_counts[cat] += 1
    cat_items[cat].append(item)

# Category metadata
emoji_map = {
    'deep-technical': '🔬',
    'news': '📰',
    'opinion': '💬',
    'drama': '🔥',
    'entertainment': '🎮',
    'tutorial': '📚',
    'meta': '🪞',
}
desc_map = {
    'deep-technical': 'Technical depth',
    'news': 'News & releases',
    'opinion': 'Opinion & essays',
    'drama': 'Drama & controversy',
    'entertainment': 'Fun & entertainment',
    'tutorial': 'Tutorials & guides',
    'meta': 'Meta & industry navel-gazing',
}

# Sort by count descending
sorted_cats = sorted(cat_counts.items(), key=lambda x: -x[1])

# ═══════════════════════════════════════════════════════════════════
# REPORT OUTPUT
# ═══════════════════════════════════════════════════════════════════

print()
print('# 🍽️  Feed Diet Report')
print()
print(f'**Source:** {source_label}')
print(f'**Items analyzed:** {total}')
print(f'**Generated by:** Feed Diet v{version}')
print()

# ─── Category Breakdown Table ─────────────────────────────────────
print('## 📊 Category Breakdown')
print()
print('| Rank | Category | Count | Pct | Distribution |')
print('|------|----------|------:|----:|--------------|')

max_bar = 20
for rank, (cat, count) in enumerate(sorted_cats, 1):
    pct = (count / total) * 100
    blocks = int((pct / 100) * max_bar + 0.5)
    bar = '█' * blocks + '░' * (max_bar - blocks)
    em = emoji_map.get(cat, '❓')
    print(f'| {rank} | {em} {cat} | {count} | {pct:.1f}% | \`{bar}\` |')

print()

# ─── Top Categories Spotlight ─────────────────────────────────────
print('## 🏆 Top Categories')
print()
for rank, (cat, count) in enumerate(sorted_cats[:3], 1):
    pct = (count / total) * 100
    em = emoji_map.get(cat, '❓')
    medal = ['🥇', '🥈', '🥉'][rank - 1]
    desc = desc_map.get(cat, cat)
    print(f'{medal} **{em} {cat}** — {pct:.1f}% ({count} items)')
    # Show top 3 items in this category
    top_items = sorted(cat_items[cat], key=lambda x: x.get('score', 0), reverse=True)[:3]
    for item in top_items:
        title = item.get('title', item.get('item_title', ''))[:70]
        score = item.get('score', '')
        score_str = f' ({score}↑)' if score else ''
        print(f'   • {title}{score_str}')
    print()

# ─── Surprising Finds ────────────────────────────────────────────
print('## 🤔 Surprising Finds')
print()

findings = []
top_cat, top_count = sorted_cats[0]
top_pct = (top_count / total) * 100

# Dominant category warning
if top_pct >= 50:
    em = emoji_map.get(top_cat, '❓')
    if top_cat == 'deep-technical':
        findings.append(f'{em} **{top_pct:.0f}% deep-technical** — You\\'re a depth machine! Over half your diet is serious technical content. Impressive, but make sure you\\'re not drowning in complexity.')
    elif top_cat == 'drama':
        findings.append(f'{em} **{top_pct:.0f}% drama** — Over half your diet is controversy. Your cortisol levels called — they\\'d like a word.')
    elif top_cat == 'news':
        findings.append(f'{em} **{top_pct:.0f}% news** — You\\'re a news firehose. Are you staying informed, or just staying busy?')
    elif top_cat == 'meta':
        findings.append(f'{em} **{top_pct:.0f}% meta** — More than half your reading is about the tech industry itself. You could be building instead.')
    else:
        findings.append(f'{em} **{top_pct:.0f}% {top_cat}** — That\\'s a LOT of {desc_map.get(top_cat, top_cat).lower()}. Is that intentional?')
elif top_pct >= 40:
    em = emoji_map.get(top_cat, '❓')
    findings.append(f'{em} **{top_pct:.0f}% {top_cat}** — This dominates your diet. Consider whether that\\'s by design.')

# Drama check (only if not already the dominant category message)
drama_count = cat_counts.get('drama', 0)
drama_pct = (drama_count / total) * 100 if total > 0 else 0
if drama_pct >= 10 and top_cat != 'drama':
    findings.append(f'🔥 **{drama_pct:.1f}% drama** — Do you really want that much controversy in your diet?')

# Deep technical praise (only if not already the dominant one)
tech_count = cat_counts.get('deep-technical', 0)
tech_pct = (tech_count / total) * 100 if total > 0 else 0
if tech_pct >= 30 and top_cat != 'deep-technical':
    findings.append(f'🔬 **{tech_pct:.1f}% deep-technical** — Impressive depth! You\\'re investing in real understanding.')
elif tech_pct < 10:
    findings.append(f'📉 **Only {tech_pct:.1f}% deep-technical** — Consider adding more in-depth technical content to your diet.')

# Entertainment balance
fun_count = cat_counts.get('entertainment', 0)
fun_pct = (fun_count / total) * 100 if total > 0 else 0
if fun_pct == 0:
    findings.append(f'😤 **0% entertainment** — All work and no play! A healthy diet includes some fun.')
elif fun_pct >= 30:
    findings.append(f'🎮 **{fun_pct:.1f}% entertainment** — Having fun is great, but is this supporting your goals?')

# Meta check
meta_count = cat_counts.get('meta', 0)
meta_pct = (meta_count / total) * 100 if total > 0 else 0
if meta_pct >= 20 and top_cat != 'meta':
    findings.append(f'🪞 **{meta_pct:.1f}% meta** — Lots of industry navel-gazing. Try replacing some with hands-on content.')

# Opinion vs tutorial ratio
opinion_count = cat_counts.get('opinion', 0)
tutorial_count = cat_counts.get('tutorial', 0)
if opinion_count > 0 and tutorial_count > 0:
    ratio = opinion_count / tutorial_count
    if ratio > 3:
        findings.append(f'💬 **Opinion-to-Tutorial ratio: {ratio:.1f}:1** — You\\'re reading more hot takes than how-tos.')
elif opinion_count > 3 and tutorial_count == 0:
    findings.append(f'💬 **{opinion_count} opinions, 0 tutorials** — Lots of takes, no practical guides. Try balancing with some hands-on content.')

# Diversity score
num_cats_used = len([c for c, n in cat_counts.items() if n > 0])
diversity = num_cats_used / 7.0
if diversity >= 0.85:
    findings.append(f'🌈 **Diversity score: {diversity*100:.0f}%** — Excellent variety across categories!')
elif diversity <= 0.4:
    findings.append(f'📦 **Diversity score: {diversity*100:.0f}%** — Your diet is quite narrow. Consider branching out.')

for f in findings:
    print(f)
    print()

if not findings:
    print('Your diet looks pretty balanced! No major red flags. 👍')
    print()

# ─── Recommendations ─────────────────────────────────────────────
print('## 💡 Recommendations')
print()
recs = []
if tech_pct < 15:
    recs.append('📖 **Add depth:** Subscribe to technical blogs (Julia Evans, Eli Bendersky, Dan Luu)')
if drama_pct >= 10:
    recs.append('🧘 **Reduce drama:** Consider unfollowing drama-heavy sources. Your cortisol will thank you.')
if meta_pct >= 15:
    recs.append('🔨 **Build, don\\'t meta:** Replace industry commentary with hands-on projects and tutorials.')
if tutorial_count < 3:
    recs.append('📚 **More tutorials:** Active learning beats passive reading. Seek out how-to content.')
if fun_pct == 0:
    recs.append('🎮 **Have some fun:** A healthy diet includes some entertainment and humor.')
if opinion_count > tutorial_count * 2:
    recs.append('⚖️ **Balance opinions with practice:** For every opinion piece, read a tutorial or paper.')
if diversity < 0.5:
    recs.append('🌈 **Diversify:** Try exploring categories outside your comfort zone.')
if top_pct >= 60:
    recs.append(f'⚖️ **Rebalance:** Your top category is {top_pct:.0f}%. Consider capping any single category at ~40%.')

if recs:
    for i, rec in enumerate(recs, 1):
        print(f'{i}. {rec}')
else:
    print('Your diet looks well-balanced! Keep it up. 🎉')
print()

# ─── Quick Stats ─────────────────────────────────────────────────
print('## 📈 Quick Stats')
print()
print(f'- **Total items:** {total}')
print(f'- **Categories used:** {num_cats_used}/7')
print(f'- **Diversity score:** {diversity*100:.0f}%')
top3_pct = sum(c for _, c in sorted_cats[:3]) / total * 100
print(f'- **Top 3 concentration:** {top3_pct:.1f}%')
print(f'- **#1 category:** {emoji_map.get(sorted_cats[0][0], \"\")} {sorted_cats[0][0]} ({(sorted_cats[0][1]/total*100):.1f}%)')
print()
print('---')
print(f'*Generated by Feed Diet v{version} 🍽️*')
print()
" 2>/dev/null
}

# ─── Digest generation ────────────────────────────────────────────────
generate_digest() {
  local items_file="$1"
  local goal="$2"
  local source_label="$3"

  ITEMS_FILE_ENV="$items_file" GOAL_ENV="$goal" SOURCE_LABEL_ENV="$source_label" VERSION_ENV="$VERSION" python3 -c "
import json, sys, os

goal = os.environ['GOAL_ENV']
goal_keywords = [w.strip().lower() for w in goal.split(',')]
version = os.environ.get('VERSION_ENV', '0.1.1')

items_file = os.environ['ITEMS_FILE_ENV']
source_label = os.environ['SOURCE_LABEL_ENV']
items = []
with open(items_file) as f:
    for line in f:
        line = line.strip()
        if line:
            try:
                items.append(json.loads(line))
            except:
                pass

# Score items by relevance to goals
scored = []
for item in items:
    title = (item.get('title', '') or item.get('item_title', '')).lower()
    url = item.get('url', '').lower()
    cat = item.get('category', '')
    
    score = 0
    matched_goals = []
    for kw in goal_keywords:
        if kw in title or kw in url:
            score += 10
            matched_goals.append(kw)
    
    # Boost deep-technical and tutorial content
    if cat == 'deep-technical':
        score += 5
    elif cat == 'tutorial':
        score += 4
    elif cat == 'opinion':
        score += 1
    
    # Penalize drama and entertainment for goal-focused digest
    if cat == 'drama':
        score -= 3
    elif cat == 'entertainment':
        score -= 2
    
    if score > 0:
        item['relevance_score'] = score
        item['matched_goals'] = matched_goals
        scored.append(item)

# Sort by relevance
scored.sort(key=lambda x: -x['relevance_score'])
top = scored[:20]

emoji_map = {
    'deep-technical': '🔬',
    'news': '📰',
    'opinion': '💬',
    'drama': '🔥',
    'entertainment': '🎮',
    'tutorial': '📚',
    'meta': '🪞',
}

print()
print('# 📬 Weekly Feed Diet Digest')
print()
print(f'**Goal:** {goal}')
print(f'**Source:** {source_label}')
print(f'**Matching items:** {len(scored)} (showing top {len(top)})')
print()

if not top:
    print('No items matched your goals this week. Try broadening your goal keywords.')
    print()
else:
    print('## 🎯 Your Curated Reading List')
    print()
    for i, item in enumerate(top, 1):
        title = item.get('title', item.get('item_title', ''))
        url = item.get('url', '')
        cat = item.get('category', 'news')
        em = emoji_map.get(cat, '❓')
        score = item.get('score', '')
        score_str = f' • {score}↑' if score else ''
        
        if url:
            print(f'{i:2d}. {em} [{title}]({url}){score_str}')
        else:
            print(f'{i:2d}. {em} {title}{score_str}')
    
    print()
    
    # Category breakdown of matches
    from collections import Counter
    match_cats = Counter(item.get('category', 'news') for item in top)
    print('**Digest breakdown:**', ', '.join(f'{emoji_map.get(c,\"\")} {c}: {n}' for c, n in match_cats.most_common()))
    print()

print('---')
print(f'*Feed Diet Weekly Digest v{version} 🍽️*')
print()
" 2>/dev/null
}

# ─── Main dispatch ────────────────────────────────────────────────────
case "$COMMAND" in
  audit)
    ITEMS_FILE=$(mktemp)
    CLASSIFIED_FILE=$(mktemp)
    trap "rm -f '$ITEMS_FILE' '$CLASSIFIED_FILE'" EXIT

    # Fetch items
    if [ -n "$HN_USER" ]; then
      SOURCE_LABEL="HN user: $HN_USER (last ${LIMIT} stories)"
      bash "${SCRIPTS_DIR}/hn-fetch.sh" "$HN_USER" "$LIMIT" > "$ITEMS_FILE"
    elif [ -n "$OPML_FILE" ]; then
      SOURCE_LABEL="OPML: $(basename "$OPML_FILE")"
      bash "${SCRIPTS_DIR}/opml-parse.sh" "$OPML_FILE" "$LIMIT" > "$ITEMS_FILE"
    else
      err "Specify --hn USERNAME or --opml FILE"
      show_help
      exit 1
    fi

    ITEM_COUNT=$(wc -l < "$ITEMS_FILE" | tr -d ' ')
    if [ "$ITEM_COUNT" -eq 0 ]; then
      err "No items fetched. Cannot generate report."
      exit 1
    fi

    # Classify
    cat "$ITEMS_FILE" | bash "${SCRIPTS_DIR}/classify.sh" > "$CLASSIFIED_FILE"

    # Ensure we have classified items (fallback: use items with 'news' category)
    CLASSIFIED_COUNT=$(wc -l < "$CLASSIFIED_FILE" | tr -d ' ')
    if [ "$CLASSIFIED_COUNT" -eq 0 ]; then
      warn "Classification produced no output. Using unclassified items with default category."
      while IFS= read -r line; do
        printf '%s' "$line" | jq -c --arg category "news" '. + {category: $category}' 2>/dev/null
      done < "$ITEMS_FILE" > "$CLASSIFIED_FILE"
    fi

    # Generate report
    if [ -n "$OUTPUT_FILE" ]; then
      generate_report "$CLASSIFIED_FILE" "$SOURCE_LABEL" > "$OUTPUT_FILE"
      info "Report written to: $OUTPUT_FILE"
    else
      generate_report "$CLASSIFIED_FILE" "$SOURCE_LABEL"
    fi
    ;;

  digest)
    if [ -z "$GOAL" ]; then
      err "Digest mode requires --goal \"your topics\""
      show_help
      exit 1
    fi

    ITEMS_FILE=$(mktemp)
    CLASSIFIED_FILE=$(mktemp)
    trap "rm -f '$ITEMS_FILE' '$CLASSIFIED_FILE'" EXIT

    # Calculate since timestamp
    SINCE_EPOCH=$(DAYS_ENV="$DAYS" python3 -c "import time,os; print(int(time.time()) - int(os.environ['DAYS_ENV']) * 86400)" 2>/dev/null)

    if [ -n "$HN_USER" ]; then
      SOURCE_LABEL="HN user: $HN_USER (last ${DAYS} days)"
      bash "${SCRIPTS_DIR}/hn-fetch.sh" "$HN_USER" "$LIMIT" "$SINCE_EPOCH" > "$ITEMS_FILE"
    elif [ -n "$OPML_FILE" ]; then
      SOURCE_LABEL="OPML: $(basename "$OPML_FILE") (recent items)"
      bash "${SCRIPTS_DIR}/opml-parse.sh" "$OPML_FILE" "$LIMIT" > "$ITEMS_FILE"
    else
      err "Specify --hn USERNAME or --opml FILE"
      show_help
      exit 1
    fi

    ITEM_COUNT=$(wc -l < "$ITEMS_FILE" | tr -d ' ')
    if [ "$ITEM_COUNT" -eq 0 ]; then
      err "No items found in the last ${DAYS} days."
      exit 1
    fi

    # Classify
    cat "$ITEMS_FILE" | bash "${SCRIPTS_DIR}/classify.sh" > "$CLASSIFIED_FILE"

    CLASSIFIED_COUNT=$(wc -l < "$CLASSIFIED_FILE" | tr -d ' ')
    if [ "$CLASSIFIED_COUNT" -eq 0 ]; then
      while IFS= read -r line; do
        printf '%s' "$line" | jq -c --arg category "news" '. + {category: $category}' 2>/dev/null
      done < "$ITEMS_FILE" > "$CLASSIFIED_FILE"
    fi

    # Generate digest
    if [ -n "$OUTPUT_FILE" ]; then
      generate_digest "$CLASSIFIED_FILE" "$GOAL" "$SOURCE_LABEL" > "$OUTPUT_FILE"
      info "Digest written to: $OUTPUT_FILE"
    else
      generate_digest "$CLASSIFIED_FILE" "$GOAL" "$SOURCE_LABEL"
    fi
    ;;

  report)
    # Read classified items from stdin
    CLASSIFIED_FILE=$(mktemp)
    trap "rm -f '$CLASSIFIED_FILE'" EXIT
    cat > "$CLASSIFIED_FILE"
    generate_report "$CLASSIFIED_FILE" "piped input"
    ;;

  help|--help|-h)
    show_help
    ;;

  *)
    err "Unknown command: $COMMAND"
    show_help
    exit 1
    ;;
esac
```

### scripts/hn-fetch.sh

```shell
#!/usr/bin/env bash
# hn-fetch.sh — Fetch stories from a Hacker News user account
# Outputs JSON lines: {"id":..., "title":..., "url":..., "score":..., "time":..., "type":"story"}
#
# Usage: ./hn-fetch.sh USERNAME [MAX_ITEMS] [SINCE_EPOCH]

set -euo pipefail
source "$(dirname "$0")/common.sh"

HN_API="https://hacker-news.firebaseio.com/v0"
USERNAME="${1:?Usage: hn-fetch.sh USERNAME [MAX_ITEMS] [SINCE_EPOCH]}"
MAX_ITEMS="${2:-200}"
SINCE_EPOCH="${3:-0}"

CACHE_FILE="${CACHE_DIR}/hn_${USERNAME}_items.jsonl"

# ─── Fetch user profile ──────────────────────────────────────────────
info "Fetching HN profile for '$USERNAME'..."
USER_JSON=$(safe_fetch "${HN_API}/user/${USERNAME}.json" 3 15) || {
  err "Could not fetch HN user '$USERNAME'. Check the username and try again."
  exit 1
}

# Validate user exists
USER_ID=$(json_get "$USER_JSON" "id")
if [ -z "$USER_ID" ] || [ "$USER_ID" = "None" ]; then
  err "HN user '$USERNAME' not found."
  exit 1
fi

KARMA=$(json_get "$USER_JSON" "karma")
info "Found user '$USER_ID' (karma: ${KARMA})"

# ─── Extract submitted item IDs ──────────────────────────────────────
SUBMITTED=$(json_get "$USER_JSON" "submitted")
if [ -z "$SUBMITTED" ] || [ "$SUBMITTED" = "[]" ] || [ "$SUBMITTED" = "" ]; then
  err "User '$USERNAME' has no submitted items."
  exit 1
fi

# Parse IDs into an array (take up to MAX_ITEMS * 3 to account for comments)
FETCH_LIMIT=$((MAX_ITEMS * 4))
IDS=($(echo "$SUBMITTED" | python3 -c "
import json, sys
ids = json.load(sys.stdin)
for i in ids[:${FETCH_LIMIT}]:
    print(i)
" 2>/dev/null))

TOTAL_IDS=${#IDS[@]}
info "Scanning up to ${TOTAL_IDS} items (looking for ${MAX_ITEMS} stories)..."

# ─── Fetch items, filtering for stories ──────────────────────────────
STORY_COUNT=0
FETCHED=0

# Clear cache file
> "$CACHE_FILE"

# Fetch in parallel batches of 10
BATCH_SIZE=10
for ((i = 0; i < TOTAL_IDS; i += BATCH_SIZE)); do
  [ "$STORY_COUNT" -ge "$MAX_ITEMS" ] && break

  # Launch batch
  BATCH_END=$((i + BATCH_SIZE))
  [ "$BATCH_END" -gt "$TOTAL_IDS" ] && BATCH_END=$TOTAL_IDS

  PIDS=()
  TMPFILES=()
  for ((j = i; j < BATCH_END; j++)); do
    ITEM_ID="${IDS[$j]}"
    TMPFILE=$(mktemp)
    TMPFILES+=("$TMPFILE")
    curl -sf --max-time 8 "${HN_API}/item/${ITEM_ID}.json" > "$TMPFILE" 2>/dev/null &
    PIDS+=($!)
  done

  # Wait for batch
  for pid in "${PIDS[@]}"; do
    wait "$pid" 2>/dev/null || true
  done

  # Process results
  for TMPFILE in "${TMPFILES[@]}"; do
    [ "$STORY_COUNT" -ge "$MAX_ITEMS" ] && rm -f "$TMPFILE" && continue
    
    if [ -s "$TMPFILE" ]; then
      ITEM_JSON=$(cat "$TMPFILE")
      
      # Extract fields using python3 for reliability
      RECORD=$(echo "$ITEM_JSON" | python3 -c "
import json, sys
try:
    item = json.load(sys.stdin)
    if item and item.get('type') == 'story' and item.get('title') and not item.get('deleted') and not item.get('dead'):
        ts = item.get('time', 0)
        if ts >= ${SINCE_EPOCH}:
            out = {
                'id': item['id'],
                'title': item.get('title', ''),
                'url': item.get('url', ''),
                'score': item.get('score', 0),
                'time': ts,
                'descendants': item.get('descendants', 0),
                'by': item.get('by', '')
            }
            print(json.dumps(out))
except:
    pass
" 2>/dev/null)

      if [ -n "$RECORD" ]; then
        echo "$RECORD" >> "$CACHE_FILE"
        STORY_COUNT=$((STORY_COUNT + 1))
      fi
    fi

    rm -f "$TMPFILE"
    FETCHED=$((FETCHED + 1))
    progress "$FETCHED" "$TOTAL_IDS" "HN items"
  done
done

progress_done

if [ "$STORY_COUNT" -eq 0 ]; then
  err "No stories found for user '$USERNAME'. They may only have comments."
  exit 1
fi

info "Found ${STORY_COUNT} stories for '$USERNAME'"

# Output the cached results
cat "$CACHE_FILE"
```

### scripts/opml-parse.sh

```shell
#!/usr/bin/env bash
# opml-parse.sh — Parse an OPML file and fetch recent items from each RSS feed
# Outputs JSON lines: {"feed_title":..., "item_title":..., "url":..., "time":...}
#
# Usage: ./opml-parse.sh PATH_TO_OPML [MAX_ITEMS_PER_FEED]

set -euo pipefail
source "$(dirname "$0")/common.sh"

OPML_FILE="${1:?Usage: opml-parse.sh PATH_TO_OPML [MAX_ITEMS_PER_FEED]}"
MAX_PER_FEED="${2:-10}"

if [ ! -f "$OPML_FILE" ]; then
  err "OPML file not found: $OPML_FILE"
  exit 1
fi

CACHE_FILE="${CACHE_DIR}/opml_items.jsonl"
> "$CACHE_FILE"

# ─── Extract feed URLs from OPML ─────────────────────────────────────
info "Parsing OPML file: $OPML_FILE"

FEEDS=$(OPML_FILE_ENV="$OPML_FILE" python3 -c "
import xml.etree.ElementTree as ET
import json, sys, os

tree = ET.parse(os.environ['OPML_FILE_ENV'])
root = tree.getroot()

feeds = []
for outline in root.iter('outline'):
    xml_url = outline.get('xmlUrl', outline.get('xmlurl', ''))
    title = outline.get('title', outline.get('text', 'Unknown Feed'))
    html_url = outline.get('htmlUrl', outline.get('htmlurl', ''))
    if xml_url:
        feeds.append({
            'title': title,
            'xml_url': xml_url,
            'html_url': html_url
        })

for f in feeds:
    print(json.dumps(f))
" 2>/dev/null) || {
  err "Failed to parse OPML file. Is it valid XML?"
  exit 1
}

FEED_COUNT=$(echo "$FEEDS" | grep -c '^{' || echo 0)
if [ "$FEED_COUNT" -eq 0 ]; then
  err "No feeds found in OPML file."
  exit 1
fi

info "Found ${FEED_COUNT} feeds in OPML"

# ─── Fetch items from each feed ──────────────────────────────────────
CURRENT=0
TOTAL_ITEMS=0

while IFS= read -r FEED_JSON; do
  CURRENT=$((CURRENT + 1))
  FEED_TITLE=$(echo "$FEED_JSON" | python3 -c "import json,sys; print(json.load(sys.stdin)['title'])" 2>/dev/null)
  FEED_URL=$(echo "$FEED_JSON" | python3 -c "import json,sys; print(json.load(sys.stdin)['xml_url'])" 2>/dev/null)
  
  progress "$CURRENT" "$FEED_COUNT" "feeds"

  # Validate URL scheme — only allow http/https to prevent SSRF
  case "$FEED_URL" in
    http://*|https://*) ;;
    *)
      warn "Skipping non-HTTP feed URL: $FEED_URL"
      continue
      ;;
  esac

  # Fetch the RSS/Atom feed with timeout
  FEED_XML=$(curl -sf --max-time 10 -L "$FEED_URL" 2>/dev/null) || {
    warn "Could not fetch feed: $FEED_TITLE ($FEED_URL)"
    continue
  }

  # Parse RSS/Atom items
  ITEMS=$(echo "$FEED_XML" | FEED_TITLE_ENV="$FEED_TITLE" MAX_PER_FEED_ENV="$MAX_PER_FEED" python3 -c "
import xml.etree.ElementTree as ET
import json, sys, re, os
from datetime import datetime

feed_title = os.environ['FEED_TITLE_ENV']
max_items = int(os.environ['MAX_PER_FEED_ENV'])

try:
    content = sys.stdin.read()
    root = ET.fromstring(content)
except:
    sys.exit(0)

ns = {
    'atom': 'http://www.w3.org/2005/Atom',
    'dc': 'http://purl.org/dc/elements/1.1/',
    'content': 'http://purl.org/rss/1.0/modules/content/'
}

items = []

# Try RSS format
for item in root.iter('item'):
    title_el = item.find('title')
    link_el = item.find('link')
    if title_el is not None and title_el.text:
        entry = {
            'feed_title': feed_title,
            'item_title': title_el.text.strip(),
            'url': (link_el.text or '').strip() if link_el is not None else '',
            'source': 'rss'
        }
        items.append(entry)
    if len(items) >= max_items:
        break

# Try Atom format if no RSS items found
if not items:
    for entry_el in root.findall('atom:entry', ns) + root.findall('entry'):
        title_el = entry_el.find('atom:title', ns)
        if title_el is None:
            title_el = entry_el.find('title')
        link_el = entry_el.find('atom:link', ns)
        if link_el is None:
            link_el = entry_el.find('link')
        
        if title_el is not None and title_el.text:
            url = ''
            if link_el is not None:
                url = link_el.get('href', link_el.text or '')
            entry = {
                'feed_title': feed_title,
                'item_title': title_el.text.strip(),
                'url': url.strip(),
                'source': 'atom'
            }
            items.append(entry)
        if len(items) >= max_items:
            break

for item in items:
    print(json.dumps(item))
" 2>/dev/null) || continue

  if [ -n "$ITEMS" ]; then
    ITEM_COUNT=$(echo "$ITEMS" | grep -c '^{' || echo 0)
    TOTAL_ITEMS=$((TOTAL_ITEMS + ITEM_COUNT))
    echo "$ITEMS" >> "$CACHE_FILE"
  fi

done <<< "$FEEDS"

progress_done

if [ "$TOTAL_ITEMS" -eq 0 ]; then
  err "No items fetched from any feeds. Check feed URLs and connectivity."
  exit 1
fi

info "Fetched ${TOTAL_ITEMS} items from ${FEED_COUNT} feeds"

cat "$CACHE_FILE"
```

