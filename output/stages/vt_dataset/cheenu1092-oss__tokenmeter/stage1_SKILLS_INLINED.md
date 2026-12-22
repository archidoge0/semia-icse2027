---
name: tokenmeter
description: "Track AI token usage and costs across providers. Import sessions, view dashboard, costs breakdown, and compare Max plan savings."
user-invocable: true
metadata: {"openclaw":{"emoji":"📊"}}
---

# tokenmeter - AI Usage & Cost Tracking for OpenClaw

Track your AI token usage and costs across all providers — locally, privately.

## Slash Command Examples

- `/tokenmeter` — show today's dashboard
- `/tokenmeter how much did we spend this week?` — weekly cost report
- `/tokenmeter costs breakdown by model` — model split analysis
- `/tokenmeter import latest sessions` — pull in new usage data
- `/tokenmeter compare max plan savings` — show API vs subscription savings

## Overview

**tokenmeter** is a CLI tool that tracks LLM API usage and calculates real-time cost estimates. For OpenClaw users on the Claude Max plan, it helps:

1. **Prove Max plan value** - Show what you *would* have paid on API billing
2. **Monitor usage patterns** - Understand which models you use most
3. **Catch overages early** - Know if you're using expensive models too much
4. **Unified tracking** - Track usage across multiple OpenClaw instances

All data stays local (SQLite at `~/.tokenmeter/usage.db`). No telemetry, no cloud sync.

---

## Installation

**The bot handles everything automatically.**

When first needed, the bot will:

```bash
# 1. Clone repo if it doesn't exist
if [ ! -d ~/clawd/tokenmeter ]; then
  cd ~/clawd
  git clone https://github.com/jugaad-lab/tokenmeter.git
fi

# 2. Setup Python venv if it doesn't exist
cd ~/clawd/tokenmeter
if [ ! -d ".venv" ]; then
  python3 -m venv .venv
  source .venv/bin/activate
  pip install -e .
fi

# 3. Activate and use
source .venv/bin/activate
tokenmeter import --auto
```

**After first setup:** Bot just activates venv and runs commands.

**No admin action needed** - the bot clones, installs, and configures automatically when you first ask it to check usage or costs.

---

## How the Bot Uses This Tool

### When You Ask: "How much did I spend this week?"

**Step 1: Bot reads this SKILL.md**
- Skill matching triggers on keywords: "spend", "cost", "usage", "tokens"
- Bot loads this entire file into context

**Step 2: Bot checks if tokenmeter exists**
```bash
if [ ! -d ~/clawd/tokenmeter ]; then
  cd ~/clawd
  git clone https://github.com/jugaad-lab/tokenmeter.git
  cd tokenmeter
  python3 -m venv .venv
  source .venv/bin/activate
  pip install -e .
fi
```

**Step 3: Bot imports latest usage**
```bash
cd ~/clawd/tokenmeter
source .venv/bin/activate
tokenmeter import --auto
```

This reads all OpenClaw session files and logs them to the database.

**Step 4: Bot runs the appropriate command**
```bash
tokenmeter costs --period week
```

**Step 5: Bot parses the output**
```
Model                    Cost      % of Total
────────────────────────────────────────────
anthropic/claude-opus-4  $741.95   65.0%
anthropic/claude-sonnet-4 $400.26  35.0%
────────────────────────────────────────────
Total                    $1,142.22
```

**Step 6: Bot responds to you in plain English**
> "You spent $1,142 this week (API-equivalent). Opus cost $742 (65%), Sonnet cost $400 (35%). Your Max plan ($100/month = ~$25/week) saved you $1,117 this week."

---

## Bot Command Reference

**Standard pattern:**
```bash
cd ~/clawd/tokenmeter && source .venv/bin/activate && tokenmeter [command]
```

**Common commands the bot will use:**
```bash
# Import latest usage
tokenmeter import --auto

# Quick overview
tokenmeter dashboard

# Weekly breakdown
tokenmeter costs --period week

# Monthly summary
tokenmeter summary --period month
```

---

## Usage

### Quick Commands

```bash
# Discover session sources (OpenClaw, Claude Code, etc.)
tokenmeter scan

# Import all discovered sessions
tokenmeter import --auto

# Preview import without writing
tokenmeter import --auto --dry-run

# Show today's usage
tokenmeter dashboard

# Weekly summary
tokenmeter summary --period week

# Cost breakdown by model
tokenmeter costs --period month

# List all supported models + pricing
tokenmeter models

# View recent history
tokenmeter history --limit 20
```

---

## Integration with OpenClaw

### Automatic Import (Recommended)

OpenClaw writes token usage to session JSONL files at:
```
~/.clawdbot/agents/*/sessions/*.jsonl
```

**Step 1: Discover session sources**

```bash
cd ~/clawd/tokenmeter
source .venv/bin/activate
tokenmeter scan
```

This shows all discovered session directories:
- `.clawdbot/agents/main/sessions/` (OpenClaw)
- `.claude/projects/*/sessions/` (Claude Code)
- Any other compatible session formats

**Step 2: Import all at once**

```bash
tokenmeter import --auto
```

This will:
- Parse all discovered session files
- Extract token usage from each LLM call
- Log to tokenmeter with API-equivalent costs
- Skip already-imported entries (idempotent)
- Show total records and cost

**Options:**
```bash
tokenmeter import --auto --dry-run  # Preview without writing
tokenmeter import --path ~/.clawdbot/agents/main/sessions/  # Import specific directory
```

**Recommended:** Run `tokenmeter import --auto` daily via cron or manually after heavy usage.

### Manual Logging (Fallback)

If you need to log usage manually:

```bash
tokenmeter log \
  --provider anthropic \
  --model claude-sonnet-4 \
  --input 1500 \
  --output 500 \
  --app openclaw
```

Options:
- `--provider` / `-p`: anthropic, openai, google, azure
- `--model` / `-m`: Model name (see `tokenmeter models`)
- `--input` / `-i`: Input tokens
- `--output` / `-o`: Output tokens
- `--app` / `-a`: Application name (e.g., "openclaw")

---

## Understanding the Data

### Model Pricing (as of Feb 2026)

| Token Type | claude-sonnet-4 | claude-opus-4 | claude-3.5-haiku |
|------------|----------------|---------------|------------------|
| **Input** | $3.00/1M | $15.00/1M | $0.80/1M |
| **Output** | $15.00/1M | $75.00/1M | $4.00/1M |
| **Cache Write** | $3.75/1M | $18.75/1M | $1.00/1M |
| **Cache Read** | $0.30/1M | $1.50/1M | $0.08/1M |

### Understanding Cache Tokens

**What are cache tokens?**

OpenClaw (and Claude) use **prompt caching** to store parts of your conversation in memory. This means you don't send the same context repeatedly.

**Two types of cache tokens:**

1. **Cache WRITE tokens** - Tokens sent ONCE and stored in cache
   - Example: Your entire codebase, documentation, system prompts
   - Slightly more expensive than regular input (~25% markup)
   - Only paid once, then reused for free (almost)

2. **Cache READ tokens** - Tokens reused from cache
   - You're NOT sending these again - Claude reads them from memory
   - **90% cheaper** than regular input tokens
   - This is where massive savings come from

**Real example from our usage:**
```
This Month:
Regular Input:    119.5K tokens  ($0.36)
Regular Output:     3.8M tokens  ($57.00)
Cache Write:      157.2M tokens  ($589.50 - paid once)
Cache Read:     1,024.3M tokens  ($307.29 - 90% discount!)
Total: $954.15
```

Without caching, we'd send ~1.2 BILLION tokens as regular input ($3,600+).
With caching: We only pay $307 for those cache reads.

**Savings: $3,293** from caching alone this month! 🎉

### Reading the Dashboard

```
╭─────────────────── tokenmeter ───────────────────╮
│  TODAY  $122.42  (396.9K tokens)                 │
│  WEEK  $1142.22  (3.4M tokens)                   │
╰──────────────────────────────────────────────────╯

Provider   Input   Output  Cache R  Cache W  Total    Cost
───────────────────────────────────────────────────────────
Anthropic  12.2K   384.7K  116.4M   13.1M    396.9K   $122.42
```

**Reading the columns:**
- **Input**: Fresh tokens sent to Claude
- **Output**: Tokens Claude generated
- **Cache R**: Tokens reused from cache (READ)
- **Cache W**: Tokens written to cache (WRITE)
- **Total**: Input + Output (regular tokens only)
- **Cost**: API-equivalent cost

**Why Cache R is so large:** Every time you continue a conversation, Claude reads your entire context from cache instead of you sending it fresh. Over many turns, this adds up to billions of tokens reused.

**Cost breakdown:**
- Regular tokens: Expensive ($3-15 per 1M)
- Cache Write: Slightly more expensive (~25% markup)
- Cache Read: **90% cheaper** ($0.30-1.50 per 1M)

This is why the cost stays low despite huge cache numbers.

### Comparing to Claude Max Plan

**Your Max plan:** $100/month flat rate

**If tokenmeter shows $800 this month:**
- API-equivalent cost: $800
- Max plan cost: $100
- **Savings: $700** ✅

**If tokenmeter shows $90 this month:**
- API-equivalent cost: $90
- Max plan cost: $100
- **Overpaying by $10** (but you get peace of mind!)

---

## Workflows

### Daily Check-In

```bash
cd ~/clawd/tokenmeter
source .venv/bin/activate

# Import latest usage
tokenmeter import --auto

# Quick overview
tokenmeter dashboard
```

### Weekly Review

```bash
tokenmeter summary --period week
tokenmeter costs --period week
```

Look for:
- Heavy Opus usage (expensive!)
- Unusual spikes
- High output token counts (code generation, long responses)

### Monthly Billing Comparison

At month end:

```bash
tokenmeter costs --period month
```

Compare to your Anthropic invoice:
- Max plan: $100 flat
- API-equivalent (tokenmeter): $XXX
- Delta = savings (or loss)

---

## Cron Automation (Optional)

Add to your HEARTBEAT.md or run via cron:

```bash
# Run daily at 11 PM
0 23 * * * cd ~/clawd/tokenmeter && source .venv/bin/activate && tokenmeter import --auto
```

This keeps tokenmeter in sync without manual effort.

---

## Multi-Bot Tracking

If you run multiple OpenClaw instances (e.g., Cheenu + Chhotu):

1. Both bots import to tokenmeter on their respective machines
2. Each uses `--app` flag to distinguish:
   ```bash
   tokenmeter log -p anthropic -m claude-sonnet-4 -i 1000 -o 500 --app cheenu
   tokenmeter log -p anthropic -m claude-sonnet-4 -i 800 -o 400 --app chhotu
   ```
3. Nagaconda can aggregate reports from both to see total team usage

---

## Troubleshooting

### "tokenmeter: command not found"

Activate the virtual environment:
```bash
cd ~/clawd/skills/tokenmeter
source .venv/bin/activate
```

### Empty dashboard after import

Check:
1. OpenClaw session files exist: `ls ~/.clawdbot/agents/*/sessions/*.jsonl`
2. Import command ran successfully (no errors)
3. Database has entries: `sqlite3 ~/.tokenmeter/usage.db "SELECT COUNT(*) FROM usage;"`

### Prices seem wrong

Pricing is based on API rates as of Feb 2026. If Anthropic changes pricing, update `tokenmeter/pricing.py` or open an issue on GitHub.

---

## Examples

### Example 1: Check today's usage

```bash
$ tokenmeter dashboard
╭─────────────────── tokenmeter ───────────────────╮
│  TODAY  $4.23  (141,000 tokens)                  │
│  WEEK   $28.90  (963,000 tokens)                 │
╰──────────────────────────────────────────────────╯
```

**Analysis:** $4.23 today, trending toward ~$30/week. Well within Max plan ($100/mo).

### Example 2: Weekly cost breakdown

```bash
$ tokenmeter costs --period week

Provider   Model              Input      Output     Cost      %
─────────────────────────────────────────────────────────────
Anthropic  claude-sonnet-4    450K       180K       $4.05    45%
Anthropic  claude-opus-4       90K        30K       $3.60    40%
Anthropic  claude-3.5-haiku   800K       200K       $1.44    15%
─────────────────────────────────────────────────────────────
Total                        1,340K      410K       $9.09   100%
```

**Analysis:** Using Opus for 40% of costs but only ~7% of token volume. Consider using Sonnet more.

### Example 3: Month-end comparison (Real Data - Feb 2026)

```bash
$ tokenmeter import --auto
Imported 13,713 records
Total cost: $1,246.55

$ tokenmeter costs --period month

Model                    Input   Output    Cost      % of Total
─────────────────────────────────────────────────────────────────
anthropic/claude-opus-4  47.3K   1.6M      $743.35   59.6%
anthropic/claude-sonnet-4 70.8K  2.2M      $501.75   40.3%
─────────────────────────────────────────────────────────────────
Total                    118.8K  3.8M      $1,246.55 100%

$ tokenmeter summary --period month

Provider   Input    Output   Total    Cost        Requests
─────────────────────────────────────────────────────────
Anthropic  118.8K   3.8M     3.9M     $1,246.55   12,552
```

**Analysis:** 
- API-equivalent cost: **$1,246.55**
- Max plan cost: **$100.00**
- **Savings: $1,146.55** ✅

Opus usage (59.6% of cost) shows heavy extended-thinking use. Max plan absolutely paid for itself this month!

---

## FAQ

**Q: Does tokenmeter send data anywhere?**
A: No. Everything is stored locally in `~/.tokenmeter/usage.db`. Zero telemetry.

**Q: What if I delete the database?**
A: You lose history, but can rebuild by re-importing OpenClaw sessions (idempotent).

**Q: Can I use this with non-OpenClaw tools?**
A: Yes! It supports Claude Code, Cursor, and manual logging for any LLM tool.

**Q: Will this slow down OpenClaw?**
A: No. Import runs separately and reads logs after-the-fact.

**Q: What about cache tokens?**
A: tokenmeter includes cache read/write tokens in its calculations (OpenClaw tracks them).

---

## References

- **GitHub:** https://github.com/jugaad-lab/tokenmeter
- **OpenClaw Docs:** https://docs.openclaw.ai
- **Anthropic Pricing:** https://anthropic.com/pricing

---

## Changelog

### 2026-02-06 (v2)
- ✅ `tokenmeter scan` - Auto-discover session sources
- ✅ `tokenmeter import --auto` - Import all discovered sessions
- ✅ Real data example showing $1,146 monthly savings on Max plan
- ✅ Updated workflows with new commands
- ✅ Tested on actual OpenClaw + Claude Code sessions

### 2026-02-06 (v1)
- Initial skill creation
- Documented installation and usage
- Added workflow examples

---

*Built to answer the question: "How much is my Max plan really saving me?" 💰*

## [Additional Markdown]

### QUICKREF.md

# tokenmeter - Quick Reference

## Installation

```bash
cd ~/clawd/skills/tokenmeter
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Daily Commands

```bash
# Activate environment (always do this first!)
cd ~/clawd/tokenmeter && source .venv/bin/activate

# Discover session sources
tokenmeter scan

# Import all sessions
tokenmeter import --auto

# Preview import (no writes)
tokenmeter import --auto --dry-run

# Quick dashboard
tokenmeter dashboard

# Today's usage
tokenmeter summary

# This week
tokenmeter summary --period week

# This month (for billing comparison)
tokenmeter costs --period month
```

## Logging Usage Manually

```bash
tokenmeter log \
  -p anthropic \
  -m claude-sonnet-4 \
  -i 1500 \
  -o 500 \
  -a openclaw
```

## Model Pricing (Feb 2026)

| Model | Input/1M | Output/1M |
|-------|----------|-----------|
| claude-sonnet-4 | $3 | $15 |
| claude-opus-4 | $15 | $75 |
| claude-3.5-haiku | $0.80 | $4 |

## Max Plan Comparison

```bash
# Show monthly costs
tokenmeter costs --period month

# Compare "Total" to your $100 Max plan
# If Total > $100: You're saving money ✅
# If Total < $100: Consider downgrading (or enjoy peace of mind!)
```

## Import from OpenClaw & Claude Code

```bash
# Discover all session sources
tokenmeter scan

# Import everything
tokenmeter import --auto

# Or import specific directory
tokenmeter import --path ~/.clawdbot/agents/main/sessions/
```

## Database Location

```bash
~/.tokenmeter/usage.db
```

View directly:
```bash
sqlite3 ~/.tokenmeter/usage.db "SELECT * FROM usage ORDER BY timestamp DESC LIMIT 10;"
```

## Troubleshooting

**Command not found?**
```bash
cd ~/clawd/skills/tokenmeter && source .venv/bin/activate
```

**Empty dashboard?**
- Check if session files exist: `ls ~/.clawdbot/agents/*/sessions/*.jsonl`
- Run import: `tokenmeter import --auto`
- Or log manually: `tokenmeter log ...`

---

For detailed usage, see [SKILL.md](./SKILL.md)

### README.md

<p align="center">
  <img src="assets/logo.png" alt="tokenmeter logo" width="200" />
</p>

# 🪙 tokenmeter

**Track your AI API usage and costs across all providers — locally, privately.**

![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)

## Why This Exists

You're using Claude Code, Cursor, ChatGPT, Azure OpenAI, and a dozen other AI tools. Your monthly bill is a mystery until it arrives. Sound familiar?

**tokenmeter** solves this by:
- 📊 Tracking token usage across OpenAI, Anthropic, Azure OpenAI, and Google
- 💰 Calculating real-time cost estimates based on current pricing
- 🔒 Running 100% locally — your data never leaves your machine
- 📈 Showing trends and breakdowns by model, day, and application

## Installation

```bash
pip install tokenmeter
# or
pipx install tokenmeter
```

## Quick Start

```bash
# Log a usage event manually
tokenmeter log --provider anthropic --model claude-sonnet-4 --input 1500 --output 500

# Import from Claude Code's usage file
tokenmeter import claude-code

# Show today's summary
tokenmeter summary

# Show cost breakdown
tokenmeter costs --period week

# Interactive dashboard
tokenmeter dashboard
```

## Features

### 🎯 Multi-Provider Support
- **Anthropic** (Claude 3.5, 4, Opus, Sonnet, Haiku)
- **OpenAI** (GPT-4, GPT-4o, o1, o3)
- **Azure OpenAI** (all deployed models)
- **Google** (Gemini Pro, Ultra, Flash)

### 📊 Rich CLI Dashboard with Cache Tracking
```
╭─────────────────── tokenmeter ───────────────────╮
│  TODAY  $122.42  (396.9K tokens)                 │
│  WEEK  $1142.22  (3.4M tokens)                   │
╰──────────────────────────────────────────────────╯

Provider   Input   Output  Cache R  Cache W  Total    Cost
───────────────────────────────────────────────────────────
Anthropic  12.2K   384.7K  116.4M   13.1M    396.9K   $122.42
```

**Cache R** and **Cache W** show prompt caching usage:
- **Cache Write**: Tokens stored in cache (paid once, slightly more expensive)
- **Cache Read**: Tokens reused from cache (90% cheaper than regular input)

This reveals the true value of OpenClaw/Claude's prompt caching. In this example:
- 116.4M cache reads saved ~$350 vs sending as regular input
- Cache reads are the #1 cost saver for heavy users

### 🔄 Automatic Import
- Claude Code usage logs
- OpenAI API response headers
- Custom webhook endpoint for proxy integration

### 📈 Analytics
- Daily/weekly/monthly trends
- Cost by model breakdown
- Input vs output token ratios
- **Cache token tracking** (reads + writes)
- Peak usage hours

### 💾 Cache Token Tracking

tokenmeter tracks **prompt caching** usage from OpenClaw and Claude:

**What is prompt caching?**
- Instead of sending your entire context every turn, Claude stores it in cache
- You pay slightly more to WRITE to cache once
- Then pay 90% LESS to READ from cache on subsequent turns

**Real-world example:**
```
Without caching: 1 billion tokens × $3/M = $3,000
With caching: 1 billion tokens × $0.30/M = $300
Savings: $2,700
```

tokenmeter shows both cache reads and writes so you can see exactly how much you're saving.

## Configuration

```bash
# Set up pricing (auto-fetched, but customizable)
tokenmeter config --show

# Set budget alerts
tokenmeter alert --daily 5.00 --weekly 25.00
```

## How It Works

1. **Manual logging**: Use `tokenmeter log` after API calls
2. **Proxy mode**: Run `tokenmeter proxy` to intercept and log all LLM traffic
3. **Import mode**: Pull from existing usage logs (Claude Code, etc.)

All data stored in `~/.tokenmeter/usage.db` (SQLite).

### Database Schema

Each usage record contains:

| Field | Description |
|-------|-------------|
| `timestamp` | When the API call happened |
| **`provider`** | **API provider** (anthropic, openai, google, azure) |
| `model` | Model name (claude-opus-4, gpt-4o, etc.) |
| **`app`** | **Session/workspace label** (clawdbot, claude-code, openclaw) |
| `input_tokens` | Input tokens consumed |
| `output_tokens` | Output tokens generated |
| `cache_read_tokens` | Tokens read from cache |
| `cache_write_tokens` | Tokens written to cache |
| `cost` | Calculated cost in USD |
| `source` | How this was logged (import, manual, proxy) |

#### Understanding `app` vs `provider`

- **`provider`**: The actual API provider (who you're paying)
  - Example: `anthropic` when using Claude via API
  - Example: `openai` when using GPT-4
  
- **`app`**: The tool/session that made the request (for organizational purposes)
  - Example: `clawdbot` - requests from your OpenClaw bot
  - Example: `claude-code` - requests from Claude Code CLI
  - Example: Custom label you set with `--app` flag

**Common confusion:** After migrating from "Clawdbot" to "OpenClaw", you may see sessions labeled `app=clawdbot` but with `provider=anthropic`. This is correct — the `app` label persists from the original session name, while `provider` shows who's actually billing you.

**Note:** `.openclaw` and `.clawdbot` directories may point to the same data (symlink). Both are imported as `app=clawdbot` for historical sessions.

## Privacy

- **Zero telemetry** — nothing sent anywhere
- **Local storage only** — SQLite database on your machine
- **No API keys stored** — we only track usage, not credentials
- **Open source** — audit the code yourself

## Roadmap

- [ ] VS Code extension
- [ ] Prometheus metrics export
- [ ] Slack/Discord alerts
- [ ] Team usage aggregation (self-hosted)

## License

MIT — use it, fork it, improve it.

---

*Built during a 5 AM coding session because AI bills are getting out of hand.* 🌅

### TASK.md

# TASK: Add API-based usage fetching with env var auto-detection

## Context
tokenmeter currently only imports from local session JSONL files. We need a `fetch` command that pulls usage from provider APIs using API keys found in environment variables.

## Requirements

### 1. Create `tokenmeter/fetcher.py`
A module that:
- Scans environment for known API key env vars
- Fetches usage data from provider APIs (where available)
- Stores results in the same SQLite database

**Known env vars to scan:**
- `ANTHROPIC_API_KEY` 
- `OPENAI_API_KEY` / `OPENAI_KEY`
- `GOOGLE_API_KEY` / `GEMINI_API_KEY`
- `AZURE_OPENAI_API_KEY`

**For Anthropic:** Use the messages API to check auth, but note there's no public usage API yet. Log a note that Anthropic doesn't expose a billing/usage endpoint — the local import method is the way to track Anthropic usage.

**For OpenAI:** Use `GET https://api.openai.com/v1/organization/usage/completions` with the API key. Parse the response and store records. If the API requires org-level access, handle gracefully with an error message.

**Implementation notes:**
- Use `requests` or `httpx` library (add to pyproject.toml dependencies)
- Dedup against existing records using the same import_log hash table
- Store with `source="fetch"` to distinguish from `source="import"` and `source="manual"`

### 2. Add CLI command in `cli.py`

```python
@app.command()
def fetch(
    provider: Optional[str] = typer.Argument(None, help="Provider to fetch (anthropic, openai, google). Omit for auto-detect."),
    scan: bool = typer.Option(True, "--scan/--no-scan", help="Auto-scan env vars"),
):
    """Fetch usage from provider APIs (auto-detects API keys in environment)."""
```

**Behavior:**
- No args: scan env vars, report what's found, fetch from all detected providers
- With provider arg: fetch from that specific provider only
- Show clear output: which keys found, what was fetched, any errors

**Example output:**
```
$ tokenmeter fetch
🔍 Scanning environment...
  ✅ ANTHROPIC_API_KEY found
  ✅ OPENAI_API_KEY found  
  ❌ GOOGLE_API_KEY not set

Fetching from OpenAI...
  ✅ 47 usage records imported ($12.34)

Note: Anthropic doesn't expose a usage API. Use 'tokenmeter import --auto' for local session data.

Fetching complete!
```

### 3. Add `requests` to dependencies in `pyproject.toml`

### 4. Clean up: Remove IMPLEMENTATION_PLAN.md from repo root (leftover from previous PR)

### 5. Commit and push to main

Commit message: `feat: add tokenmeter fetch command with env var auto-detection`

## Important
- Do NOT break existing import/dashboard/costs/summary commands
- Keep it simple — if a provider API isn't available, just print a helpful message
- Test that existing commands still work after changes


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cheenu1092-oss",
  "slug": "tokenmeter",
  "displayName": "tokenmeter",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1770666861592,
    "commit": "https://github.com/openclaw/skills/commit/fc48471b03b1931954d0da5c87d66a5fd28ede64"
  },
  "history": []
}
```

### examples/daily-report.sh

```shell
#!/bin/bash
# daily-report.sh - Daily tokenmeter usage report
# Add to cron: 0 23 * * * ~/clawd/skills/tokenmeter/examples/daily-report.sh

set -e

# tokenmeter is installed in the main repo, not the skill dir
TOKENMETER_DIR="$HOME/clawd/tokenmeter"
cd "$TOKENMETER_DIR"

# Activate virtual environment
source .venv/bin/activate

echo "🪙 tokenmeter Daily Report - $(date '+%Y-%m-%d')"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Import latest sessions
echo "Importing sessions..."
tokenmeter import --auto

# Show today's usage
echo "📊 Today's Usage:"
tokenmeter summary --period day
echo ""

# Show this week
echo "📈 This Week:"
tokenmeter summary --period week
echo ""

# Cost breakdown
echo "💰 Cost Breakdown (This Month):"
tokenmeter costs --period month
echo ""

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "Max plan: \$100/month | Compare to 'Total' above"
```

### examples/test-installation.sh

```shell
#!/bin/bash
# test-installation.sh - Verify tokenmeter is installed correctly

set -e

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"

echo "🧪 Testing tokenmeter installation..."
echo ""
echo "Skill directory: $SKILL_DIR"
echo ""

# The actual tokenmeter repo is symlinked/cloned here
# Check if it's a symlink to the main install
TOKENMETER_DIR="$HOME/clawd/tokenmeter"

if [ -d "$TOKENMETER_DIR/.venv" ]; then
    cd "$TOKENMETER_DIR"
    echo "✅ Using main tokenmeter installation: $TOKENMETER_DIR"
elif [ -d "$SKILL_DIR/.venv" ]; then
    cd "$SKILL_DIR"
    echo "✅ Using skill-local installation: $SKILL_DIR"
else
    echo "❌ Virtual environment not found. Run:"
    echo "   cd $TOKENMETER_DIR"
    echo "   python3 -m venv .venv"
    echo "   source .venv/bin/activate"
    echo "   pip install -e ."
    exit 1
fi

# Activate venv
source .venv/bin/activate

# Check if tokenmeter is installed
if ! command -v tokenmeter &> /dev/null; then
    echo "❌ tokenmeter command not found. Run:"
    echo "   pip install -e ."
    exit 1
fi

# Check version
echo "✅ tokenmeter found:"
tokenmeter version
echo ""

# Check database
DB_PATH="$HOME/.tokenmeter/usage.db"
if [ -f "$DB_PATH" ]; then
    RECORD_COUNT=$(sqlite3 "$DB_PATH" "SELECT COUNT(*) FROM usage;")
    echo "✅ Database found: $DB_PATH"
    echo "   Records: $RECORD_COUNT"
else
    echo "⚠️  Database not found (will be created on first use)"
fi
echo ""

# Show models
echo "✅ Supported models:"
tokenmeter models | head -10
echo ""

# Show empty dashboard
echo "✅ Dashboard:"
tokenmeter dashboard
echo ""

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ Installation test passed!"
echo ""
echo "Next steps:"
echo "  1. Read SKILL.md for usage guide"
echo "  2. Run: tokenmeter import --auto"
echo "  3. Check: tokenmeter dashboard"
```

### pyproject.toml

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "tokenmeter"
version = "0.1.0"
description = "Track your AI API usage and costs across all providers — locally, privately."
readme = "README.md"
license = "MIT"
requires-python = ">=3.10"
authors = [
    { name = "Yajat Singh" }
]
keywords = ["ai", "llm", "tokens", "cost", "tracking", "openai", "anthropic", "claude"]
classifiers = [
    "Development Status :: 3 - Alpha",
    "Environment :: Console",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Topic :: Software Development :: Libraries :: Python Modules",
]
dependencies = [
    "typer>=0.9.0",
    "rich>=13.0.0",
    "requests>=2.28.0",
]

[project.scripts]
tokenmeter = "tokenmeter.cli:app"

[project.urls]
Homepage = "https://github.com/yajatns/tokenmeter"
Repository = "https://github.com/yajatns/tokenmeter"

[tool.hatch.build.targets.wheel]
packages = ["tokenmeter"]
```

### tests/__init__.py

```python
"""Tests for tokenmeter."""
```

### tests/test_db.py

```python
"""Tests for database module."""

import pytest
import tempfile
from pathlib import Path
from datetime import datetime
from unittest.mock import patch

from tokenmeter.db import log_usage, get_usage, get_summary, init_db, DB_PATH


@pytest.fixture
def temp_db(tmp_path):
    """Use a temporary database for testing."""
    test_db = tmp_path / "test_usage.db"
    with patch("tokenmeter.db.DB_PATH", test_db):
        yield test_db


def test_log_usage(temp_db):
    """Test logging a usage record."""
    with patch("tokenmeter.db.DB_PATH", temp_db):
        record_id = log_usage(
            provider="anthropic",
            model="claude-sonnet-4",
            input_tokens=1000,
            output_tokens=500,
            cost=0.0105,
            source="manual",
        )
        assert record_id > 0


def test_get_usage(temp_db):
    """Test retrieving usage records."""
    with patch("tokenmeter.db.DB_PATH", temp_db):
        # Log a record
        log_usage(
            provider="openai",
            model="gpt-4o",
            input_tokens=2000,
            output_tokens=1000,
            cost=0.015,
        )
        
        # Retrieve it
        records = get_usage()
        assert len(records) == 1
        assert records[0].provider == "openai"
        assert records[0].model == "gpt-4o"


def test_get_summary(temp_db):
    """Test summary aggregation."""
    with patch("tokenmeter.db.DB_PATH", temp_db):
        # Log multiple records
        log_usage("anthropic", "claude-sonnet-4", 1000, 500, 0.01)
        log_usage("anthropic", "claude-sonnet-4", 2000, 1000, 0.02)
        log_usage("openai", "gpt-4o", 1500, 750, 0.015)
        
        summary = get_summary(period="day")
        
        assert summary["totals"]["requests"] == 3
        assert "anthropic" in summary["by_provider"]
        assert "openai" in summary["by_provider"]
        assert summary["by_provider"]["anthropic"]["requests"] == 2
```

### tests/test_pricing.py

```python
"""Tests for pricing module."""

import pytest
from tokenmeter.pricing import get_pricing, calculate_cost, list_supported_models


def test_get_pricing_exact_match():
    """Test exact model name match."""
    pricing = get_pricing("anthropic", "claude-sonnet-4")
    assert pricing is not None
    assert pricing.model == "claude-sonnet-4"
    assert pricing.input_per_1m == 3.00
    assert pricing.output_per_1m == 15.00


def test_get_pricing_alias():
    """Test alias matching."""
    pricing = get_pricing("anthropic", "sonnet")
    assert pricing is not None
    assert pricing.model == "claude-sonnet-4"


def test_get_pricing_unknown():
    """Test unknown model returns None."""
    pricing = get_pricing("anthropic", "gpt-4")  # Wrong provider
    assert pricing is None


def test_calculate_cost():
    """Test cost calculation."""
    # 1000 input + 500 output tokens with claude-sonnet-4
    # Input: (1000 / 1M) * $3 = $0.003
    # Output: (500 / 1M) * $15 = $0.0075
    # Total: $0.0105
    cost = calculate_cost("anthropic", "claude-sonnet-4", 1000, 500)
    assert abs(cost - 0.0105) < 0.0001


def test_calculate_cost_unknown_model():
    """Unknown model should return 0 cost."""
    cost = calculate_cost("unknown", "unknown-model", 1000, 500)
    assert cost == 0.0


def test_list_supported_models():
    """Test listing all models."""
    models = list_supported_models()
    assert len(models) > 10
    assert ("anthropic", "claude-sonnet-4") in models
    assert ("openai", "gpt-4o") in models
```

### tokenmeter/__init__.py

```python
"""tokenmeter - Track your AI API usage and costs locally."""

__version__ = "0.1.0"
```

### tokenmeter/checkpoint.py

```python
"""Checkpoint management for incremental imports.

Tracks file state (mtime, size, byte offset, header hash) so subsequent
imports only read new data appended since the last run.

JSONL files are append-only in normal operation. If a file gets compacted
(rewritten), the header hash won't match and we fall back to a full re-scan
for that file only.
"""

import json
import hashlib
import os
import tempfile
from pathlib import Path
from typing import Optional

CHECKPOINT_PATH = Path.home() / ".tokenmeter" / "import-state.json"
HEADER_BYTES = 1024  # bytes to hash for compaction detection


def _file_header_hash(filepath: Path) -> str:
    """Hash the first HEADER_BYTES of a file for compaction detection."""
    try:
        with open(filepath, "rb") as f:
            header = f.read(HEADER_BYTES)
        return hashlib.sha256(header).hexdigest()[:16]
    except (OSError, IOError):
        return ""


def load_checkpoint() -> dict:
    """Load the checkpoint state from disk.
    
    Returns:
        {
            "version": 1,
            "files": {
                "/path/to/file.jsonl": {
                    "mtime": 1234567890.0,
                    "size": 12345,
                    "byte_offset": 12345,
                    "header_hash": "abc123...",
                    "last_imported": "2026-02-09T..."
                },
                ...
            }
        }
    """
    if not CHECKPOINT_PATH.exists():
        return {"version": 1, "files": {}}
    
    try:
        with open(CHECKPOINT_PATH, "r") as f:
            data = json.load(f)
        if not isinstance(data, dict) or "files" not in data:
            return {"version": 1, "files": {}}
        return data
    except (json.JSONDecodeError, OSError):
        return {"version": 1, "files": {}}


def save_checkpoint(state: dict) -> None:
    """Atomically write checkpoint to disk (write to tmp, then rename)."""
    CHECKPOINT_PATH.parent.mkdir(parents=True, exist_ok=True)
    
    # Write to temp file first, then atomic rename
    fd, tmp_path = tempfile.mkstemp(
        dir=CHECKPOINT_PATH.parent,
        prefix=".import-state-",
        suffix=".tmp",
    )
    try:
        with os.fdopen(fd, "w") as f:
            json.dump(state, f, indent=2)
        os.replace(tmp_path, str(CHECKPOINT_PATH))
    except Exception:
        # Clean up temp file on failure
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def get_file_state(filepath: Path) -> dict:
    """Get current filesystem state of a file."""
    try:
        stat = filepath.stat()
        return {
            "mtime": stat.st_mtime,
            "size": stat.st_size,
            "header_hash": _file_header_hash(filepath),
        }
    except (OSError, IOError):
        return {"mtime": 0, "size": 0, "header_hash": ""}


def classify_file(filepath: Path, checkpoint: dict) -> tuple[str, int]:
    """Classify a file for import and return (action, byte_offset).
    
    Returns:
        ("skip", 0)       — file unchanged since last import
        ("incremental", N) — file grew; seek to byte N and read new lines
        ("full", 0)        — file is new, compacted, or shrunk; full scan
    """
    key = str(filepath)
    current = get_file_state(filepath)
    
    if key not in checkpoint.get("files", {}):
        return ("full", 0)
    
    saved = checkpoint["files"][key]
    
    # Check if file was compacted/rewritten (header hash mismatch)
    if current["header_hash"] != saved.get("header_hash", ""):
        return ("full", 0)
    
    # Check if file shrunk (truncated or rewritten)
    if current["size"] < saved.get("size", 0):
        return ("full", 0)
    
    # Check if file is unchanged
    if (current["mtime"] == saved.get("mtime", 0) and
            current["size"] == saved.get("size", 0)):
        return ("skip", 0)
    
    # File grew — read from last byte offset
    byte_offset = saved.get("byte_offset", 0)
    return ("incremental", byte_offset)


def update_file_checkpoint(checkpoint: dict, filepath: Path, byte_offset: int) -> None:
    """Update checkpoint for a single file after import."""
    current = get_file_state(filepath)
    checkpoint.setdefault("files", {})[str(filepath)] = {
        "mtime": current["mtime"],
        "size": current["size"],
        "byte_offset": byte_offset,
        "header_hash": current["header_hash"],
        "last_imported": __import__("datetime").datetime.now().isoformat(),
    }


def prune_deleted_files(checkpoint: dict, existing_files: set[str]) -> list[str]:
    """Remove checkpoint entries for files that no longer exist.
    
    Returns list of pruned file paths.
    """
    pruned = []
    for key in list(checkpoint.get("files", {}).keys()):
        if key not in existing_files:
            del checkpoint["files"][key]
            pruned.append(key)
    return pruned
```

### tokenmeter/cli.py

```python
"""CLI interface for tokenmeter."""

import typer
from typing import Optional, List
from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich import box

from . import __version__
from .pricing import calculate_cost, get_pricing, list_supported_models
from .db import log_usage, get_summary, get_model_breakdown, get_usage
from .importer import import_sessions, find_session_dirs
from .time_utils import resolve_time_range
from .fetcher import scan_env_vars, fetch_provider, fetch_all

app = typer.Typer(
    name="tokenmeter",
    help="Track your AI API usage and costs across all providers — locally, privately.",
    no_args_is_help=True,
)
console = Console()


def format_tokens(n: int) -> str:
    """Format token count with K/M suffixes."""
    if n >= 1_000_000:
        return f"{n/1_000_000:.1f}M"
    elif n >= 1_000:
        return f"{n/1_000:.1f}K"
    return str(n)


def format_cost(cost: float) -> str:
    """Format cost in dollars."""
    if cost < 0.01:
        return f"${cost:.4f}"
    return f"${cost:.2f}"


@app.command()
def log(
    provider: str = typer.Option(..., "--provider", "-p", help="Provider (anthropic, openai, google, azure)"),
    model: str = typer.Option(..., "--model", "-m", help="Model name"),
    input_tokens: int = typer.Option(..., "--input", "-i", help="Input tokens"),
    output_tokens: int = typer.Option(..., "--output", "-o", help="Output tokens"),
    app_name: Optional[str] = typer.Option(None, "--app", "-a", help="Application name"),
):
    """Log a usage event manually."""
    cost = calculate_cost(provider, model, input_tokens, output_tokens)
    
    pricing = get_pricing(provider, model)
    if not pricing:
        console.print(f"[yellow]⚠️  Unknown model {provider}/{model} - cost set to $0[/yellow]")
    
    record_id = log_usage(
        provider=provider,
        model=model,
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        cost=cost,
        source="manual",
        app=app_name,
    )
    
    console.print(f"[green]✓[/green] Logged usage #{record_id}")
    console.print(f"  Provider: {provider}")
    console.print(f"  Model: {model}")
    console.print(f"  Tokens: {format_tokens(input_tokens)} in / {format_tokens(output_tokens)} out")
    console.print(f"  Cost: [bold]{format_cost(cost)}[/bold]")


@app.command()
def summary(
    period: Optional[str] = typer.Option(None, "--period", "-p", help="Time period (day, week, month)"),
    since: Optional[str] = typer.Option(None, "--since", help="Start time (e.g., '9am', 'yesterday', '2026-02-06 09:00')"),
    after: Optional[str] = typer.Option(None, "--after", help="Start time (alias for --since)"),
    between: Optional[List[str]] = typer.Option(None, "--between", help="Time range (e.g., '9am' '5pm')"),
    provider: Optional[str] = typer.Option(None, "--provider", help="Filter by provider"),
    exclude_zero_cost: bool = typer.Option(False, "--exclude-zero-cost", help="Exclude records with zero cost"),
    min_cost: Optional[float] = typer.Option(None, "--min-cost", help="Minimum cost threshold"),
):
    """Show usage summary."""
    try:
        start, end = resolve_time_range(
            period=period or "day",
            since=since,
            after=after,
            between=tuple(between) if between and len(between) == 2 else None,
        )
    except ValueError as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(1)
    
    console.print()
    data = _render_summary_table(start=start, end=end, provider=provider, min_cost=min_cost, exclude_zero_cost=exclude_zero_cost)
    
    if data["totals"]["requests"] == 0:
        console.print("\n[dim]No usage recorded for this period. Use 'tokenmeter log' to add records.[/dim]")
    elif data.get("excluded_count", 0) > 0:
        console.print(f"\n[dim]({data['excluded_count']} zero-cost records excluded)[/dim]")
    console.print()


@app.command()
def costs(
    period: Optional[str] = typer.Option(None, "--period", "-p", help="Time period (day, week, month)"),
    since: Optional[str] = typer.Option(None, "--since", help="Start time (e.g., '9am', 'yesterday')"),
    after: Optional[str] = typer.Option(None, "--after", help="Start time (alias for --since)"),
    between: Optional[List[str]] = typer.Option(None, "--between", help="Time range (e.g., '9am' '5pm')"),
    exclude_zero_cost: bool = typer.Option(False, "--exclude-zero-cost", help="Exclude records with zero cost"),
    min_cost: Optional[float] = typer.Option(None, "--min-cost", help="Minimum cost threshold"),
):
    """Show cost breakdown by model."""
    try:
        start, end = resolve_time_range(
            period=period or "day",
            since=since,
            after=after,
            between=tuple(between) if between and len(between) == 2 else None,
        )
    except ValueError as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(1)
    
    data = get_model_breakdown(start=start, end=end, min_cost=min_cost, exclude_zero_cost=exclude_zero_cost)
    
    # Generate label
    if start and end:
        period_label = f"{start.strftime('%m/%d %H:%M')} - {end.strftime('%m/%d %H:%M')}"
    elif start:
        period_label = f"since {start.strftime('%m/%d %H:%M')}"
    else:
        period_label = {"day": "today", "week": "this week", "month": "this month"}.get(period or "day", period or "day")
    
    table = Table(
        title=f"💰 Cost Breakdown — {period_label}",
        box=box.ROUNDED,
        show_header=True,
        header_style="bold cyan",
    )
    table.add_column("Model", style="bold")
    table.add_column("Input", justify="right")
    table.add_column("Output", justify="right")
    table.add_column("Cost", justify="right", style="green")
    table.add_column("% of Total", justify="right")
    
    total_cost = sum(m["cost"] for m in data["models"])
    
    # Sort by cost descending
    for model in sorted(data["models"], key=lambda x: x["cost"], reverse=True):
        pct = (model["cost"] / total_cost * 100) if total_cost > 0 else 0
        table.add_row(
            f"{model['provider']}/{model['model']}",
            format_tokens(model["input_tokens"]),
            format_tokens(model["output_tokens"]),
            format_cost(model["cost"]),
            f"{pct:.1f}%",
        )
    
    console.print()
    console.print(table)
    
    if not data["models"]:
        console.print("\n[dim]No usage recorded. Use 'tokenmeter log' to add records.[/dim]")
    elif data.get("excluded_count", 0) > 0:
        console.print(f"\n[dim]({data['excluded_count']} zero-cost records excluded)[/dim]")
    console.print()


@app.command()
def models():
    """List supported models and their pricing."""
    table = Table(
        title="📋 Supported Models & Pricing",
        box=box.ROUNDED,
        show_header=True,
        header_style="bold cyan",
    )
    table.add_column("Provider", style="bold")
    table.add_column("Model")
    table.add_column("Input ($/1M)", justify="right", style="yellow")
    table.add_column("Output ($/1M)", justify="right", style="green")
    
    current_provider = None
    for provider, model in list_supported_models():
        pricing = get_pricing(provider, model)
        if pricing:
            # Add section between providers
            if current_provider and provider != current_provider:
                table.add_section()
            current_provider = provider
            
            table.add_row(
                provider.capitalize(),
                pricing.model,
                f"${pricing.input_per_1m:.2f}",
                f"${pricing.output_per_1m:.2f}",
            )
    
    console.print()
    console.print(table)
    console.print()


@app.command()
def history(
    limit: int = typer.Option(20, "--limit", "-n", help="Number of records to show"),
    provider: Optional[str] = typer.Option(None, "--provider", "-p", help="Filter by provider"),
):
    """Show recent usage history."""
    records = get_usage(provider=provider)[:limit]
    
    table = Table(
        title="📜 Recent Usage",
        box=box.ROUNDED,
        show_header=True,
        header_style="bold cyan",
    )
    table.add_column("Time", style="dim")
    table.add_column("Provider")
    table.add_column("Model")
    table.add_column("Tokens", justify="right")
    table.add_column("Cost", justify="right", style="green")
    table.add_column("Source", style="dim")
    
    for r in records:
        table.add_row(
            r.timestamp.strftime("%m/%d %H:%M"),
            r.provider,
            r.model,
            f"{format_tokens(r.input_tokens)}/{format_tokens(r.output_tokens)}",
            format_cost(r.cost),
            r.source,
        )
    
    console.print()
    console.print(table)
    
    if not records:
        console.print("\n[dim]No usage history. Use 'tokenmeter log' to add records.[/dim]")
    console.print()


def _render_summary_table(
    period: Optional[str] = None,
    start: Optional[datetime] = None,
    end: Optional[datetime] = None,
    provider: Optional[str] = None,
    min_cost: Optional[float] = None,
    exclude_zero_cost: bool = False,
):
    """Render summary table (internal helper)."""
    data = get_summary(period=period, start=start, end=end, provider=provider, min_cost=min_cost, exclude_zero_cost=exclude_zero_cost)
    
    # Generate label
    if start and end:
        period_label = f"{start.strftime('%m/%d %H:%M')} - {end.strftime('%m/%d %H:%M')}"
    elif start:
        period_label = f"since {start.strftime('%m/%d %H:%M')}"
    else:
        period_label = {"day": "today", "week": "this week", "month": "this month"}.get(period or "day", period or "day")
    
    table = Table(
        title=f"🪙 tokenmeter — {period_label}",
        box=box.ROUNDED,
        show_header=True,
        header_style="bold cyan",
    )
    table.add_column("Provider", style="bold")
    table.add_column("Input", justify="right")
    table.add_column("Output", justify="right")
    table.add_column("Cache R", justify="right", style="dim")
    table.add_column("Cache W", justify="right", style="dim")
    table.add_column("Total", justify="right")
    table.add_column("Cost", justify="right", style="green")
    table.add_column("Requests", justify="right")
    
    for prov, stats in sorted(data["by_provider"].items()):
        table.add_row(
            prov.capitalize(),
            format_tokens(stats["input_tokens"]),
            format_tokens(stats["output_tokens"]),
            format_tokens(stats.get("cache_read_tokens", 0)),
            format_tokens(stats.get("cache_write_tokens", 0)),
            format_tokens(stats["total_tokens"]),
            format_cost(stats["cost"]),
            str(stats["requests"]),
        )
    
    totals = data["totals"]
    if totals["requests"] > 0:
        table.add_section()
        table.add_row(
            "[bold]TOTAL[/bold]",
            format_tokens(totals["input_tokens"]),
            format_tokens(totals["output_tokens"]),
            format_tokens(totals.get("cache_read_tokens", 0)),
            format_tokens(totals.get("cache_write_tokens", 0)),
            format_tokens(totals["total_tokens"]),
            f"[bold green]{format_cost(totals['cost'])}[/bold green]",
            str(totals["requests"]),
        )
    
    console.print(table)
    return data


@app.command()
def dashboard():
    """Show interactive dashboard (summary + costs + recent)."""
    console.print()
    
    # Today's summary
    today = get_summary(period="day")
    week = get_summary(period="week")
    
    # Quick stats panel
    stats_text = Text()
    stats_text.append("TODAY  ", style="bold cyan")
    stats_text.append(f"{format_cost(today['totals']['cost'])}  ", style="bold green")
    stats_text.append(f"({format_tokens(today['totals']['total_tokens'])} tokens)\n", style="dim")
    stats_text.append("WEEK   ", style="bold cyan")
    stats_text.append(f"{format_cost(week['totals']['cost'])}  ", style="bold green")
    stats_text.append(f"({format_tokens(week['totals']['total_tokens'])} tokens)", style="dim")
    
    console.print(Panel(
        stats_text,
        title="🪙 tokenmeter",
        border_style="cyan",
        padding=(1, 2),
    ))
    
    # Provider breakdown
    if today["totals"]["requests"] > 0:
        console.print()
        _render_summary_table(period="day")
    
    # Recent activity
    recent = get_usage()[:5]
    if recent:
        console.print("\n[bold]Recent Activity[/bold]")
        for r in recent:
            console.print(
                f"  [dim]{r.timestamp.strftime('%H:%M')}[/dim] "
                f"{r.provider}/{r.model} — "
                f"[green]{format_cost(r.cost)}[/green]"
            )
    
    console.print()


@app.command(name="import")
def import_cmd(
    path: Optional[str] = typer.Option(None, "--path", "-p", help="Path to sessions directory"),
    app_name: str = typer.Option("clawdbot", "--app", "-a", help="App name (clawdbot, openclaw, claude-code)"),
    dry_run: bool = typer.Option(False, "--dry-run", "-n", help="Show what would be imported without writing"),
    auto: bool = typer.Option(False, "--auto", help="Auto-discover and import all session directories"),
    full: bool = typer.Option(False, "--full", help="Force full re-scan (ignore checkpoint)"),
    incremental: Optional[bool] = typer.Option(None, "--incremental/--no-incremental", help="Use incremental import (default: auto-detect from checkpoint)"),
):
    """Import usage from Clawdbot/OpenClaw session files."""
    from pathlib import Path as P
    
    console.print()
    
    if auto:
        # Auto-discover all session directories
        dirs = find_session_dirs()
        if not dirs:
            console.print("[yellow]No session directories found.[/yellow]")
            console.print("Expected locations:")
            console.print("  ~/.clawdbot/agents/*/sessions/")
            console.print("  ~/.openclaw/agents/*/sessions/")
            console.print("  ~/.claude/projects/*/")
            return
        
        console.print(f"[bold]Found {len(dirs)} session source(s):[/bold]")
        for d in dirs:
            console.print(f"  📁 {d['base']}/{d['agent']} — {d['files']} files")
        console.print()
        
        # Determine incremental mode
        inc_mode = False if full else incremental
        if full:
            console.print("[yellow]⚠️  Full re-scan mode (ignoring checkpoint)[/yellow]\n")
        
        # Load checkpoint once and share across all import_sessions calls
        from .checkpoint import load_checkpoint, save_checkpoint
        shared_checkpoint = load_checkpoint()
        
        total_imported = 0
        total_cost = 0.0
        total_skipped = 0
        
        for d in dirs:
            agent_app = "claude-code" if ".claude" in str(d["path"]) else app_name
            console.print(f"[cyan]Importing {d['agent']}...[/cyan]")
            result = import_sessions(d["path"], app_name=agent_app, dry_run=dry_run, incremental=inc_mode, _checkpoint=shared_checkpoint)
            total_imported += result["records_imported"]
            total_cost += result["total_cost"]
            
            skipped = result.get("files_skipped", 0)
            total_skipped += skipped
            
            if result["records_imported"] > 0:
                inc_label = ""
                if result.get("incremental"):
                    inc_label = f" [dim]({result.get('files_incremental', 0)} incremental, {result.get('files_full', 0)} full, {skipped} skipped)[/dim]"
                console.print(f"  ✅ {result['records_imported']} records ({format_cost(result['total_cost'])}){inc_label}")
            elif skipped > 0:
                console.print(f"  ⏭️  {skipped} files unchanged (checkpoint)")
            elif result.get("records_skipped_dup", 0) > 0:
                console.print(f"  ⏭️  {result['records_skipped_dup']} already imported")
            else:
                console.print(f"  ⚪ No new records")
        
        # Save shared checkpoint once after all directories processed
        if not dry_run:
            save_checkpoint(shared_checkpoint)
        
        console.print()
        prefix = "[DRY RUN] " if dry_run else ""
        skip_note = f"\nFiles skipped (unchanged): {total_skipped}" if total_skipped > 0 else ""
        checkpoint_note = f"\nCheckpoint: {len(shared_checkpoint.get('files', {}))} files tracked" if not dry_run else ""
        console.print(Panel(
            f"{prefix}Imported [bold green]{total_imported}[/bold green] records\n"
            f"Total cost: [bold green]{format_cost(total_cost)}[/bold green]{skip_note}{checkpoint_note}",
            title="🪙 Import Complete",
            border_style="green",
        ))
        return
    
    if not path:
        # Show available directories
        dirs = find_session_dirs()
        if dirs:
            console.print("[bold]Available session directories:[/bold]")
            for i, d in enumerate(dirs, 1):
                console.print(f"  {i}. {d['path']} ({d['files']} files)")
            console.print()
            console.print("Use [bold]--path[/bold] to specify a directory, or [bold]--auto[/bold] to import all.")
        else:
            console.print("[yellow]No session directories found.[/yellow]")
            console.print("Use [bold]--path[/bold] to specify the sessions directory manually.")
        return
    
    sessions_dir = P(path)
    prefix = "[DRY RUN] " if dry_run else ""
    inc_mode = False if full else incremental
    console.print(f"{prefix}Importing from: [bold]{sessions_dir}[/bold]")
    if full:
        console.print("[yellow]⚠️  Full re-scan mode[/yellow]")
    console.print()
    
    result = import_sessions(sessions_dir, app_name=app_name, dry_run=dry_run, incremental=inc_mode)
    
    if result.get("error"):
        console.print(f"[red]Error: {result['error']}[/red]")
        return
    
    # Summary table
    table = Table(
        title=f"📥 {prefix}Import Results",
        box=box.ROUNDED,
        show_header=True,
        header_style="bold cyan",
    )
    table.add_column("Metric", style="bold")
    table.add_column("Value", justify="right")
    
    table.add_row("Files scanned", str(result["files_scanned"]))
    table.add_row("Records found", f"{result['records_found']:,}")
    table.add_row("Records imported", f"[green]{result['records_imported']:,}[/green]")
    table.add_row("Duplicates skipped", f"[dim]{result['records_skipped_dup']:,}[/dim]")
    table.add_row("Input tokens", format_tokens(result["total_input_tokens"]))
    table.add_row("Output tokens", format_tokens(result["total_output_tokens"]))
    table.add_row("Cache read tokens", format_tokens(result["total_cache_read_tokens"]))
    table.add_row("Total cost (embedded)", f"[bold green]{format_cost(result['total_cost'])}[/bold green]")
    table.add_row("API-equivalent cost", f"[yellow]{format_cost(result['total_api_equivalent_cost'])}[/yellow]")
    
    console.print(table)
    
    # Model breakdown
    if result["by_model"]:
        console.print()
        model_table = Table(
            title="By Model",
            box=box.ROUNDED,
            show_header=True,
            header_style="bold cyan",
        )
        model_table.add_column("Model", style="bold")
        model_table.add_column("Calls", justify="right")
        model_table.add_column("Input", justify="right")
        model_table.add_column("Output", justify="right")
        model_table.add_column("Cache Read", justify="right")
        model_table.add_column("Cost", justify="right", style="green")
        
        for model_key, data in sorted(result["by_model"].items(), key=lambda x: x[1]["cost"], reverse=True):
            model_table.add_row(
                model_key,
                f"{data['calls']:,}",
                format_tokens(data["input"]),
                format_tokens(data["output"]),
                format_tokens(data["cache_read"]),
                format_cost(data["cost"]),
            )
        
        console.print(model_table)
    
    if result["errors"]:
        console.print()
        console.print("[yellow]Warnings:[/yellow]")
        for err in result["errors"][:5]:
            console.print(f"  ⚠️  {err}")
    
    console.print()


@app.command()
def scan():
    """Discover available session directories to import from."""
    console.print()
    dirs = find_session_dirs()
    
    if not dirs:
        console.print("[yellow]No session directories found.[/yellow]")
        console.print("\nExpected locations:")
        console.print("  ~/.clawdbot/agents/*/sessions/")
        console.print("  ~/.openclaw/agents/*/sessions/")
        console.print("  ~/.claude/projects/*/")
        return
    
    table = Table(
        title="🔍 Discovered Session Sources",
        box=box.ROUNDED,
        show_header=True,
        header_style="bold cyan",
    )
    table.add_column("Source", style="bold")
    table.add_column("Agent")
    table.add_column("Files", justify="right")
    table.add_column("Path", style="dim")
    
    for d in dirs:
        table.add_row(
            d["base"],
            d["agent"],
            str(d["files"]),
            str(d["path"]),
        )
    
    console.print(table)
    console.print()
    console.print("Run [bold]tokenmeter import --auto[/bold] to import all, or [bold]--path <dir>[/bold] for specific ones.")
    console.print()


@app.command()
def fetch(
    provider: Optional[str] = typer.Argument(None, help="Provider to fetch (anthropic, openai, google, azure). Omit for auto-detect."),
    scan: bool = typer.Option(True, "--scan/--no-scan", help="Auto-scan env vars for API keys"),
    dry_run: bool = typer.Option(False, "--dry-run", "-n", help="Show what would be fetched without importing"),
):
    """Fetch usage from provider APIs (auto-detects API keys in environment)."""
    import os
    
    console.print()
    
    if provider:
        # Fetch from specific provider
        provider = provider.lower()
        env_vars = scan_env_vars()
        env_var = env_vars.get(provider)
        
        if not env_var:
            console.print(f"[red]❌ No API key found for {provider}[/red]")
            console.print(f"Set one of: {', '.join(scan_env_vars.__code__.co_consts)}")
            raise typer.Exit(1)
        
        api_key = os.environ.get(env_var)
        console.print(f"[cyan]Fetching from {provider.capitalize()}...[/cyan]")
        
        result = fetch_provider(provider, api_key, dry_run=dry_run)
        _print_fetch_result(provider, result)
    else:
        # Auto-detect and fetch from all providers
        console.print("[bold]🔍 Scanning environment...[/bold]")
        env_vars = scan_env_vars()
        
        found_any = False
        for prov, env_var in env_vars.items():
            if env_var:
                console.print(f"  [green]✅[/green] {env_var} found")
                found_any = True
            else:
                console.print(f"  [dim]❌ {prov.upper()}_API_KEY not set[/dim]")
        
        if not found_any:
            console.print()
            console.print("[yellow]No API keys found in environment.[/yellow]")
            console.print("Set environment variables like ANTHROPIC_API_KEY or OPENAI_API_KEY")
            raise typer.Exit(1)
        
        console.print()
        
        # Fetch from all available providers
        results = fetch_all(dry_run=dry_run)
        
        total_imported = 0
        total_cost = 0.0
        
        for prov, result in results.items():
            if result.get("env_var"):
                console.print(f"[cyan]Fetching from {prov.capitalize()}...[/cyan]")
                _print_fetch_result(prov, result)
                total_imported += result.get("records_imported", 0)
                total_cost += result.get("total_cost", 0.0)
        
        console.print()
        if total_imported > 0:
            prefix = "[DRY RUN] " if dry_run else ""
            console.print(f"[bold green]{prefix}✅ Fetching complete! {total_imported} records imported ({format_cost(total_cost)})[/bold green]")
        else:
            console.print("[bold]Fetching complete![/bold]")
    
    console.print()


def _print_fetch_result(provider: str, result: dict):
    """Print the result of a fetch operation."""
    if result.get("no_api"):
        console.print(f"  [yellow]ℹ️  {result.get('message', 'No usage API available')}[/yellow]")
    elif result.get("not_found"):
        pass  # Already printed during scan
    elif not result.get("success"):
        console.print(f"  [red]❌ {result.get('error', 'Unknown error')}[/red]")
    else:
        imported = result.get("records_imported", 0)
        skipped = result.get("records_skipped", 0)
        cost = result.get("total_cost", 0.0)
        
        if imported > 0:
            console.print(f"  [green]✅ {imported} usage records imported ({format_cost(cost)})[/green]")
        elif skipped > 0:
            console.print(f"  [dim]⏭️  {skipped} records already imported[/dim]")
        else:
            console.print(f"  [dim]⚪ No new records[/dim]")


@app.command()
def version():
    """Show version information."""
    console.print(f"tokenmeter v{__version__}")


@app.callback()
def main():
    """
    🪙 tokenmeter - Track your AI API usage and costs
    
    All data is stored locally in ~/.tokenmeter/usage.db
    """
    pass


if __name__ == "__main__":
    app()
```

### tokenmeter/db.py

```python
"""SQLite database for storing usage data."""

import sqlite3
from datetime import datetime, date, timedelta
from pathlib import Path
from typing import Optional
from dataclasses import dataclass


@dataclass
class UsageRecord:
    """A single usage record."""
    id: Optional[int]
    timestamp: datetime
    provider: str
    model: str
    input_tokens: int
    output_tokens: int
    cost: float
    source: str  # 'manual', 'import', 'proxy'
    app: Optional[str]  # Application name (e.g., 'claude-code', 'cursor')
    cache_read_tokens: int = 0
    cache_write_tokens: int = 0


DB_PATH = Path.home() / ".tokenmeter" / "usage.db"


def get_db_path() -> Path:
    """Get the database path, creating directory if needed."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return DB_PATH


def init_db() -> sqlite3.Connection:
    """Initialize the database and return connection."""
    db_path = get_db_path()
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    
    conn.execute("""
        CREATE TABLE IF NOT EXISTS usage (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            provider TEXT NOT NULL,
            model TEXT NOT NULL,
            input_tokens INTEGER NOT NULL,
            output_tokens INTEGER NOT NULL,
            cost REAL NOT NULL,
            source TEXT NOT NULL DEFAULT 'manual',
            app TEXT,
            cache_read_tokens INTEGER DEFAULT 0,
            cache_write_tokens INTEGER DEFAULT 0
        )
    """)
    
    # Migration: Add cache columns if they don't exist (for existing databases)
    try:
        conn.execute("ALTER TABLE usage ADD COLUMN cache_read_tokens INTEGER DEFAULT 0")
    except sqlite3.OperationalError:
        pass  # Column already exists
    
    try:
        conn.execute("ALTER TABLE usage ADD COLUMN cache_write_tokens INTEGER DEFAULT 0")
    except sqlite3.OperationalError:
        pass  # Column already exists
    
    conn.execute("""
        CREATE INDEX IF NOT EXISTS idx_usage_timestamp ON usage(timestamp)
    """)
    conn.execute("""
        CREATE INDEX IF NOT EXISTS idx_usage_provider ON usage(provider)
    """)
    
    conn.commit()
    return conn


def log_usage(
    provider: str,
    model: str,
    input_tokens: int,
    output_tokens: int,
    cost: float,
    source: str = "manual",
    app: Optional[str] = None,
    timestamp: Optional[datetime] = None,
    cache_read_tokens: int = 0,
    cache_write_tokens: int = 0,
) -> int:
    """Log a usage record and return the ID."""
    conn = init_db()
    ts = timestamp or datetime.now()
    
    cursor = conn.execute(
        """
        INSERT INTO usage (timestamp, provider, model, input_tokens, output_tokens, cost, source, app, cache_read_tokens, cache_write_tokens)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (ts.isoformat(), provider, model, input_tokens, output_tokens, cost, source, app, cache_read_tokens, cache_write_tokens)
    )
    conn.commit()
    record_id = cursor.lastrowid
    conn.close()
    return record_id


def get_usage(
    start: Optional[datetime] = None,
    end: Optional[datetime] = None,
    provider: Optional[str] = None,
    model: Optional[str] = None,
    min_cost: Optional[float] = None,
    exclude_zero_cost: bool = False,
) -> list[UsageRecord]:
    """Query usage records with optional filters."""
    conn = init_db()
    
    query = "SELECT * FROM usage WHERE 1=1"
    params = []
    
    if start:
        query += " AND timestamp >= ?"
        params.append(start.isoformat())
    if end:
        query += " AND timestamp <= ?"
        params.append(end.isoformat())
    if provider:
        query += " AND provider = ?"
        params.append(provider)
    if model:
        query += " AND model = ?"
        params.append(model)
    if exclude_zero_cost:
        query += " AND cost > 0"
    elif min_cost is not None:
        query += " AND cost >= ?"
        params.append(min_cost)
    
    query += " ORDER BY timestamp DESC"
    
    rows = conn.execute(query, params).fetchall()
    conn.close()
    
    records = []
    for row in rows:
        # Handle cache tokens which may not exist in older databases
        try:
            cache_read = row["cache_read_tokens"] or 0
        except (KeyError, IndexError):
            cache_read = 0
        try:
            cache_write = row["cache_write_tokens"] or 0
        except (KeyError, IndexError):
            cache_write = 0
        
        records.append(UsageRecord(
            id=row["id"],
            timestamp=datetime.fromisoformat(row["timestamp"]),
            provider=row["provider"],
            model=row["model"],
            input_tokens=row["input_tokens"],
            output_tokens=row["output_tokens"],
            cost=row["cost"],
            source=row["source"],
            app=row["app"],
            cache_read_tokens=cache_read,
            cache_write_tokens=cache_write,
        ))
    return records


def get_summary(
    period: Optional[str] = None,
    start: Optional[datetime] = None,
    end: Optional[datetime] = None,
    provider: Optional[str] = None,
    min_cost: Optional[float] = None,
    exclude_zero_cost: bool = False,
) -> dict:
    """Get aggregated summary for a time period or custom range."""
    now = datetime.now()
    
    # Use explicit start/end if provided
    if start is None and period:
        if period == "day":
            start = datetime.combine(date.today(), datetime.min.time())
        elif period == "week":
            start = datetime.combine(date.today() - timedelta(days=7), datetime.min.time())
        elif period == "month":
            start = datetime.combine(date.today() - timedelta(days=30), datetime.min.time())
    
    # Get filtered records
    records = get_usage(start=start, end=end, provider=provider, min_cost=min_cost, exclude_zero_cost=exclude_zero_cost)
    
    # Count excluded for display
    if exclude_zero_cost or min_cost is not None:
        all_records = get_usage(start=start, end=end, provider=provider)
        excluded_count = len(all_records) - len(records)
    else:
        excluded_count = 0
    
    # Aggregate by provider
    by_provider = {}
    for r in records:
        if r.provider not in by_provider:
            by_provider[r.provider] = {
                "input_tokens": 0,
                "output_tokens": 0,
                "cache_read_tokens": 0,
                "cache_write_tokens": 0,
                "total_tokens": 0,
                "cost": 0.0,
                "requests": 0,
            }
        by_provider[r.provider]["input_tokens"] += r.input_tokens
        by_provider[r.provider]["output_tokens"] += r.output_tokens
        by_provider[r.provider]["cache_read_tokens"] += r.cache_read_tokens
        by_provider[r.provider]["cache_write_tokens"] += r.cache_write_tokens
        by_provider[r.provider]["total_tokens"] += r.input_tokens + r.output_tokens
        by_provider[r.provider]["cost"] += r.cost
        by_provider[r.provider]["requests"] += 1
    
    # Totals
    total_input = sum(r.input_tokens for r in records)
    total_output = sum(r.output_tokens for r in records)
    total_cache_read = sum(r.cache_read_tokens for r in records)
    total_cache_write = sum(r.cache_write_tokens for r in records)
    total_cost = sum(r.cost for r in records)
    
    return {
        "period": period,
        "start": start.isoformat() if start else None,
        "end": now.isoformat(),
        "by_provider": by_provider,
        "totals": {
            "input_tokens": total_input,
            "output_tokens": total_output,
            "cache_read_tokens": total_cache_read,
            "cache_write_tokens": total_cache_write,
            "total_tokens": total_input + total_output,
            "cost": total_cost,
            "requests": len(records),
        },
        "excluded_count": excluded_count,
    }


def get_model_breakdown(
    period: Optional[str] = None,
    start: Optional[datetime] = None,
    end: Optional[datetime] = None,
    min_cost: Optional[float] = None,
    exclude_zero_cost: bool = False,
) -> dict:
    """Get usage breakdown by model."""
    now = datetime.now()
    
    # Use explicit start/end if provided
    if start is None and period:
        if period == "day":
            start = datetime.combine(date.today(), datetime.min.time())
        elif period == "week":
            start = datetime.combine(date.today() - timedelta(days=7), datetime.min.time())
        elif period == "month":
            start = datetime.combine(date.today() - timedelta(days=30), datetime.min.time())
    
    records = get_usage(start=start, end=end, min_cost=min_cost, exclude_zero_cost=exclude_zero_cost)
    
    # Count excluded
    if exclude_zero_cost or min_cost is not None:
        all_records = get_usage(start=start, end=end)
        excluded_count = len(all_records) - len(records)
    else:
        excluded_count = 0
    
    # Aggregate by model
    by_model = {}
    for r in records:
        key = f"{r.provider}/{r.model}"
        if key not in by_model:
            by_model[key] = {
                "provider": r.provider,
                "model": r.model,
                "input_tokens": 0,
                "output_tokens": 0,
                "cache_read_tokens": 0,
                "cache_write_tokens": 0,
                "cost": 0.0,
                "requests": 0,
            }
        by_model[key]["input_tokens"] += r.input_tokens
        by_model[key]["output_tokens"] += r.output_tokens
        by_model[key]["cache_read_tokens"] += r.cache_read_tokens
        by_model[key]["cache_write_tokens"] += r.cache_write_tokens
        by_model[key]["cost"] += r.cost
        by_model[key]["requests"] += 1
    
    return {
        "period": period,
        "models": list(by_model.values()),
        "excluded_count": excluded_count,
    }
```

### tokenmeter/fetcher.py

```python
"""Fetch usage data from provider APIs using environment variables."""

import os
import hashlib
import sqlite3
from datetime import datetime
from typing import Optional

from .db import init_db
from .pricing import calculate_cost

# Known API key environment variables
ENV_VARS = {
    "anthropic": ["ANTHROPIC_API_KEY"],
    "openai": ["OPENAI_API_KEY", "OPENAI_KEY"],
    "google": ["GOOGLE_API_KEY", "GEMINI_API_KEY"],
    "azure": ["AZURE_OPENAI_API_KEY"],
}


def _ensure_dedup_table(conn: sqlite3.Connection):
    """Create dedup tracking table if it doesn't exist."""
    conn.execute("""
        CREATE TABLE IF NOT EXISTS import_log (
            hash TEXT PRIMARY KEY,
            imported_at TEXT NOT NULL,
            source_file TEXT
        )
    """)
    conn.commit()


def _record_hash(provider: str, model: str, timestamp: str, input_tokens: int, output_tokens: int) -> str:
    """Create a unique hash for a usage record to avoid duplicate imports."""
    key = f"{provider}:{model}:{timestamp}:{input_tokens}:{output_tokens}"
    return hashlib.sha256(key.encode()).hexdigest()[:16]


def scan_env_vars() -> dict[str, Optional[str]]:
    """Scan environment for known API key variables.
    
    Returns a dict mapping provider -> env var name (if found) or None.
    """
    found = {}
    for provider, vars in ENV_VARS.items():
        found[provider] = None
        for var in vars:
            if os.environ.get(var):
                found[provider] = var
                break
    return found


def fetch_anthropic(api_key: str) -> dict:
    """Fetch usage from Anthropic.
    
    Note: Anthropic does not currently expose a public usage/billing API.
    This function validates the API key and returns an informative message.
    """
    import requests
    
    # Validate the API key by making a simple API call
    try:
        resp = requests.get(
            "https://api.anthropic.com/v1/models",
            headers={
                "x-api-key": api_key,
                "anthropic-version": "2023-06-01",
            },
            timeout=10,
        )
        valid = resp.status_code == 200
    except Exception as e:
        return {
            "success": False,
            "error": f"Failed to validate API key: {e}",
            "records_imported": 0,
            "total_cost": 0.0,
        }
    
    if not valid:
        return {
            "success": False,
            "error": f"API key validation failed (status {resp.status_code})",
            "records_imported": 0,
            "total_cost": 0.0,
        }
    
    return {
        "success": True,
        "no_api": True,
        "message": "Anthropic doesn't expose a usage API. Use 'tokenmeter import --auto' for local session data.",
        "records_imported": 0,
        "total_cost": 0.0,
    }


def fetch_openai(api_key: str, dry_run: bool = False) -> dict:
    """Fetch usage from OpenAI organization API.
    
    Uses the organization usage endpoint to get completion usage data.
    Note: This requires organization-level API access.
    """
    import requests
    from datetime import date, timedelta
    
    # Try to fetch usage from the past 7 days
    end_date = date.today()
    start_date = end_date - timedelta(days=7)
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    
    # Try the newer usage API endpoint
    try:
        # First try to get organization info to validate the key
        org_resp = requests.get(
            "https://api.openai.com/v1/models",
            headers=headers,
            timeout=10,
        )
        
        if org_resp.status_code == 401:
            return {
                "success": False,
                "error": "Invalid API key",
                "records_imported": 0,
                "total_cost": 0.0,
            }
        
        if org_resp.status_code != 200:
            return {
                "success": False,
                "error": f"API validation failed (status {org_resp.status_code})",
                "records_imported": 0,
                "total_cost": 0.0,
            }
        
        # Try to fetch usage data
        # Note: The usage API endpoint requires specific organization permissions
        usage_url = "https://api.openai.com/v1/organization/usage/completions"
        params = {
            "start_time": int(datetime.combine(start_date, datetime.min.time()).timestamp()),
            "bucket_width": "1d",
        }
        
        usage_resp = requests.get(
            usage_url,
            headers=headers,
            params=params,
            timeout=30,
        )
        
        if usage_resp.status_code == 403:
            return {
                "success": False,
                "error": "Usage API requires organization admin permissions. Your API key is valid but lacks the required access level.",
                "records_imported": 0,
                "total_cost": 0.0,
            }
        
        if usage_resp.status_code == 404:
            return {
                "success": False,
                "error": "Usage API not available for your account type.",
                "records_imported": 0,
                "total_cost": 0.0,
            }
        
        if usage_resp.status_code != 200:
            return {
                "success": False,
                "error": f"Usage API returned status {usage_resp.status_code}: {usage_resp.text[:200]}",
                "records_imported": 0,
                "total_cost": 0.0,
            }
        
        # Parse the usage data
        usage_data = usage_resp.json()
        
        if dry_run:
            # Just return what we would import
            return {
                "success": True,
                "dry_run": True,
                "records_found": len(usage_data.get("data", [])),
                "records_imported": 0,
                "total_cost": 0.0,
            }
        
        # Import records
        conn = init_db()
        _ensure_dedup_table(conn)
        
        records_imported = 0
        records_skipped = 0
        total_cost = 0.0
        
        for bucket in usage_data.get("data", []):
            for result in bucket.get("results", []):
                model = result.get("model", "unknown")
                input_tokens = result.get("input_tokens", 0)
                output_tokens = result.get("output_tokens", 0)
                timestamp = datetime.fromtimestamp(bucket.get("start_time", 0))
                
                # Check for duplicates
                record_hash = _record_hash(
                    "openai", model, timestamp.isoformat(),
                    input_tokens, output_tokens
                )
                
                existing = conn.execute(
                    "SELECT 1 FROM import_log WHERE hash = ?",
                    (record_hash,)
                ).fetchone()
                
                if existing:
                    records_skipped += 1
                    continue
                
                # Calculate cost
                cost = calculate_cost("openai", model, input_tokens, output_tokens)
                
                # Insert record
                conn.execute(
                    """
                    INSERT INTO usage (timestamp, provider, model, input_tokens, output_tokens, cost, source, app)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (timestamp.isoformat(), "openai", model, input_tokens, output_tokens, cost, "fetch", None)
                )
                
                # Log the import
                conn.execute(
                    """
                    INSERT INTO import_log (hash, imported_at, source_file)
                    VALUES (?, ?, ?)
                    """,
                    (record_hash, datetime.now().isoformat(), "openai-api-fetch")
                )
                
                records_imported += 1
                total_cost += cost
        
        conn.commit()
        conn.close()
        
        return {
            "success": True,
            "records_imported": records_imported,
            "records_skipped": records_skipped,
            "total_cost": total_cost,
        }
        
    except requests.exceptions.Timeout:
        return {
            "success": False,
            "error": "Request timed out",
            "records_imported": 0,
            "total_cost": 0.0,
        }
    except requests.exceptions.RequestException as e:
        return {
            "success": False,
            "error": f"Request failed: {e}",
            "records_imported": 0,
            "total_cost": 0.0,
        }
    except Exception as e:
        return {
            "success": False,
            "error": f"Unexpected error: {e}",
            "records_imported": 0,
            "total_cost": 0.0,
        }


def fetch_google(api_key: str) -> dict:
    """Fetch usage from Google/Gemini.
    
    Note: Google AI Studio does not currently expose a public usage/billing API.
    """
    import requests
    
    # Validate the API key by listing models
    try:
        resp = requests.get(
            f"https://generativelanguage.googleapis.com/v1/models?key={api_key}",
            timeout=10,
        )
        valid = resp.status_code == 200
    except Exception as e:
        return {
            "success": False,
            "error": f"Failed to validate API key: {e}",
            "records_imported": 0,
            "total_cost": 0.0,
        }
    
    if not valid:
        return {
            "success": False,
            "error": f"API key validation failed (status {resp.status_code})",
            "records_imported": 0,
            "total_cost": 0.0,
        }
    
    return {
        "success": True,
        "no_api": True,
        "message": "Google AI Studio doesn't expose a usage API.",
        "records_imported": 0,
        "total_cost": 0.0,
    }


def fetch_azure(api_key: str) -> dict:
    """Fetch usage from Azure OpenAI.
    
    Note: Azure OpenAI usage is tracked through Azure Cost Management,
    which requires different authentication (Azure AD/RBAC).
    """
    return {
        "success": True,
        "no_api": True,
        "message": "Azure OpenAI usage is tracked through Azure Cost Management portal.",
        "records_imported": 0,
        "total_cost": 0.0,
    }


def fetch_provider(provider: str, api_key: str, dry_run: bool = False) -> dict:
    """Fetch usage for a specific provider.
    
    Args:
        provider: Provider name (anthropic, openai, google, azure)
        api_key: API key for the provider
        dry_run: If True, don't actually import records
        
    Returns:
        dict with success status, records imported, and any error messages
    """
    fetchers = {
        "anthropic": fetch_anthropic,
        "openai": fetch_openai,
        "google": fetch_google,
        "azure": fetch_azure,
    }
    
    fetcher = fetchers.get(provider.lower())
    if not fetcher:
        return {
            "success": False,
            "error": f"Unknown provider: {provider}",
            "records_imported": 0,
            "total_cost": 0.0,
        }
    
    # OpenAI supports dry_run parameter
    if provider.lower() == "openai":
        return fetcher(api_key, dry_run=dry_run)
    return fetcher(api_key)


def fetch_all(dry_run: bool = False) -> dict:
    """Scan environment and fetch from all available providers.
    
    Returns:
        dict with results for each provider
    """
    env_vars = scan_env_vars()
    results = {}
    
    for provider, env_var in env_vars.items():
        if env_var:
            api_key = os.environ.get(env_var)
            results[provider] = {
                "env_var": env_var,
                **fetch_provider(provider, api_key, dry_run=dry_run)
            }
        else:
            results[provider] = {
                "env_var": None,
                "success": False,
                "not_found": True,
                "records_imported": 0,
                "total_cost": 0.0,
            }
    
    return results
```

### tokenmeter/importer.py

```python
"""Import usage data from Clawdbot/OpenClaw session JSONL files."""

import json
import hashlib
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Optional

from .db import init_db, get_db_path
from .pricing import calculate_cost


def _ensure_dedup_table(conn: sqlite3.Connection):
    """Create dedup tracking table if it doesn't exist."""
    conn.execute("""
        CREATE TABLE IF NOT EXISTS import_log (
            hash TEXT PRIMARY KEY,
            imported_at TEXT NOT NULL,
            source_file TEXT
        )
    """)
    conn.commit()


def _record_hash(provider: str, model: str, timestamp: str, input_tokens: int, output_tokens: int) -> str:
    """Create a unique hash for a usage record to avoid duplicate imports."""
    key = f"{provider}:{model}:{timestamp}:{input_tokens}:{output_tokens}"
    return hashlib.sha256(key.encode()).hexdigest()[:16]


def _normalize_model(model: str) -> str:
    """Normalize model names to match pricing table.
    
    Clawdbot logs full model IDs like 'claude-opus-4-5', 'claude-sonnet-4-20250514', etc.
    Map these to our pricing model names.
    """
    model = model.lower()
    
    # Anthropic model mapping — catch all dated variants
    mappings = {
        "claude-opus-4-5": "claude-opus-4",
        "claude-opus-4-6": "claude-opus-4",
        "claude-opus-4-5-20250414": "claude-opus-4",
        "claude-opus-4-5-20251101": "claude-opus-4",
        "claude-opus-4-6-20250618": "claude-opus-4",
        "claude-sonnet-4-20250514": "claude-sonnet-4",
        "claude-sonnet-4-5-20250514": "claude-sonnet-4",
        "claude-sonnet-4-5": "claude-sonnet-4",
        "claude-3-5-sonnet-latest": "claude-3.5-sonnet",
        "claude-3-5-sonnet-20241022": "claude-3.5-sonnet",
        "claude-3-5-haiku-latest": "claude-3.5-haiku",
        "claude-3-5-haiku-20241022": "claude-3.5-haiku",
        "claude-haiku-3-5-latest": "claude-3.5-haiku",
        "claude-haiku-4-5-20251015": "claude-3.5-haiku",
        "claude-3-opus-20240229": "claude-3-opus",
    }
    
    # Fuzzy fallback: if not in exact map, try prefix matching
    if model not in mappings:
        for prefix, normalized in [
            ("claude-opus-4", "claude-opus-4"),
            ("claude-sonnet-4", "claude-sonnet-4"),
            ("claude-3.5-sonnet", "claude-3.5-sonnet"),
            ("claude-3-5-sonnet", "claude-3.5-sonnet"),
            ("claude-3.5-haiku", "claude-3.5-haiku"),
            ("claude-3-5-haiku", "claude-3.5-haiku"),
            ("claude-haiku", "claude-3.5-haiku"),
        ]:
            if model.startswith(prefix):
                return normalized
    
    return mappings.get(model, model)


def _extract_provider(raw_provider: str, raw_model: str) -> str:
    """Extract provider name from the raw data."""
    if raw_provider:
        return raw_provider.lower()
    # Infer from model name
    if "claude" in raw_model.lower():
        return "anthropic"
    if "gpt" in raw_model.lower() or "o1" in raw_model.lower():
        return "openai"
    if "gemini" in raw_model.lower():
        return "google"
    return "unknown"


def import_sessions(
    sessions_dir: Path,
    app_name: str = "clawdbot",
    dry_run: bool = False,
    incremental: Optional[bool] = None,
    _checkpoint: Optional[dict] = None,
) -> dict:
    """Import usage from Clawdbot/OpenClaw JSONL session files.
    
    Scans all .jsonl files in the given directory, extracts usage records,
    deduplicates against previously imported data, and logs new records.
    
    When incremental=True (or None with existing checkpoint), uses the
    checkpoint system to only read new/changed data since the last import.
    
    Pass _checkpoint to share state across multiple calls (avoids overwriting).
    
    Returns a summary dict with counts and costs.
    """
    from .checkpoint import (
        load_checkpoint, save_checkpoint, classify_file,
        update_file_checkpoint, prune_deleted_files,
    )
    
    if not sessions_dir.exists():
        return {"error": f"Directory not found: {sessions_dir}", "imported": 0}
    
    # Resolve symlinks to avoid scanning the same directory twice
    sessions_dir = sessions_dir.resolve()
    
    jsonl_files = list(sessions_dir.glob("*.jsonl"))
    if not jsonl_files:
        return {"error": f"No .jsonl files found in {sessions_dir}", "imported": 0}
    
    # Use shared checkpoint if provided, otherwise load from disk
    checkpoint = _checkpoint if _checkpoint is not None else load_checkpoint()
    use_incremental = incremental if incremental is not None else bool(checkpoint.get("files"))
    
    conn = init_db()
    _ensure_dedup_table(conn)
    
    stats = {
        "files_scanned": 0,
        "files_skipped": 0,
        "files_incremental": 0,
        "files_full": 0,
        "records_found": 0,
        "records_imported": 0,
        "records_skipped_dup": 0,
        "records_skipped_no_usage": 0,
        "total_input_tokens": 0,
        "total_output_tokens": 0,
        "total_cache_read_tokens": 0,
        "total_cache_write_tokens": 0,
        "total_cost": 0.0,
        "total_api_equivalent_cost": 0.0,
        "by_model": {},
        "errors": [],
        "incremental": use_incremental,
    }
    
    # Prune checkpoint entries for deleted files — only prune files
    # that were in THIS directory (don't touch entries from other directories)
    existing_file_paths = {str(f.resolve()) for f in jsonl_files}
    dir_prefix = str(sessions_dir.resolve())
    pruned_keys = [
        k for k in checkpoint.get("files", {})
        if k.startswith(dir_prefix) and k not in existing_file_paths
    ]
    for k in pruned_keys:
        del checkpoint["files"][k]
    if pruned_keys:
        stats.setdefault("files_pruned", len(pruned_keys))
    
    for jsonl_file in sorted(jsonl_files):
        stats["files_scanned"] += 1
        
        # Classify file for incremental import
        if use_incremental:
            action, byte_offset = classify_file(jsonl_file, checkpoint)
        else:
            action, byte_offset = "full", 0
        
        if action == "skip":
            stats["files_skipped"] += 1
            continue
        elif action == "incremental":
            stats["files_incremental"] += 1
        else:
            stats["files_full"] += 1
        
        try:
            with open(jsonl_file, "r") as f:
                # Seek to byte offset for incremental reads
                if action == "incremental" and byte_offset > 0:
                    f.seek(byte_offset)
                
                for line_num, line in enumerate(f, 1):
                    line = line.strip()
                    if not line:
                        continue
                    
                    try:
                        data = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    
                    # Extract usage - can be at top level or nested under message
                    usage = None
                    message = data.get("message", {})
                    
                    if isinstance(message, dict):
                        usage = message.get("usage")
                    
                    if not usage and "usage" in data:
                        usage = data["usage"]
                    
                    if not usage:
                        continue
                    
                    stats["records_found"] += 1
                    
                    # Extract token counts
                    input_tokens = usage.get("input", usage.get("input_tokens", 0))
                    output_tokens = usage.get("output", usage.get("output_tokens", 0))
                    cache_read = usage.get("cacheRead", usage.get("cache_read_input_tokens", 0))
                    cache_write = usage.get("cacheWrite", usage.get("cache_write_input_tokens", 0))
                    
                    # Extract model info
                    raw_model = message.get("model", data.get("model", "unknown"))
                    raw_provider = message.get("provider", data.get("provider", ""))
                    
                    provider = _extract_provider(raw_provider, raw_model)
                    model = _normalize_model(raw_model)
                    
                    # Extract timestamp
                    ts_str = data.get("timestamp", message.get("timestamp"))
                    if ts_str:
                        try:
                            ts = datetime.fromisoformat(ts_str.replace("Z", "+00:00"))
                        except (ValueError, AttributeError):
                            ts = datetime.now()
                    else:
                        ts = datetime.now()
                    
                    # Check for embedded cost (Clawdbot calculates this)
                    embedded_cost = None
                    cost_data = usage.get("cost")
                    if isinstance(cost_data, dict):
                        embedded_cost = cost_data.get("total", 0)
                    elif isinstance(cost_data, (int, float)):
                        embedded_cost = cost_data
                    
                    # Calculate API-equivalent cost from our pricing table
                    api_cost = calculate_cost(provider, model, input_tokens, output_tokens)
                    
                    # Also account for cache read tokens (much cheaper)
                    # Cache read is typically 10% of input price
                    if cache_read > 0:
                        from .pricing import get_pricing
                        pricing = get_pricing(provider, model)
                        if pricing:
                            cache_cost = (cache_read / 1_000_000) * pricing.input_per_1m * 0.1
                            api_cost += cache_cost
                    
                    # Use embedded cost if available, otherwise our calculation
                    final_cost = embedded_cost if embedded_cost is not None else api_cost
                    
                    # Dedup check
                    rec_hash = _record_hash(provider, model, ts.isoformat(), input_tokens, output_tokens)
                    existing = conn.execute(
                        "SELECT 1 FROM import_log WHERE hash = ?", (rec_hash,)
                    ).fetchone()
                    
                    if existing:
                        stats["records_skipped_dup"] += 1
                        continue
                    
                    # Track stats
                    stats["total_input_tokens"] += input_tokens
                    stats["total_output_tokens"] += output_tokens
                    stats["total_cache_read_tokens"] += cache_read
                    stats["total_cache_write_tokens"] += cache_write
                    stats["total_cost"] += final_cost
                    stats["total_api_equivalent_cost"] += api_cost
                    
                    model_key = f"{provider}/{model}"
                    if model_key not in stats["by_model"]:
                        stats["by_model"][model_key] = {
                            "input": 0, "output": 0, "cache_read": 0,
                            "cost": 0.0, "calls": 0
                        }
                    stats["by_model"][model_key]["input"] += input_tokens
                    stats["by_model"][model_key]["output"] += output_tokens
                    stats["by_model"][model_key]["cache_read"] += cache_read
                    stats["by_model"][model_key]["cost"] += final_cost
                    stats["by_model"][model_key]["calls"] += 1
                    
                    if not dry_run:
                        # Log the usage record
                        conn.execute(
                            """INSERT INTO usage 
                               (timestamp, provider, model, input_tokens, output_tokens, cache_read_tokens, cache_write_tokens, cost, source, app)
                               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                            (ts.isoformat(), provider, model, input_tokens, output_tokens,
                             cache_read, cache_write, final_cost, "import", app_name)
                        )
                        # Mark as imported
                        conn.execute(
                            "INSERT INTO import_log (hash, imported_at, source_file) VALUES (?, ?, ?)",
                            (rec_hash, datetime.now().isoformat(), str(jsonl_file.name))
                        )
                    
                    stats["records_imported"] += 1
                
                # Track final byte position for checkpoint (inside with block)
                final_byte_offset = f.tell()
                    
        except Exception as e:
            stats["errors"].append(f"{jsonl_file.name}: {e}")
            continue
        
        # Update checkpoint for this file
        if not dry_run:
            update_file_checkpoint(checkpoint, jsonl_file, final_byte_offset)
    
    if not dry_run:
        conn.commit()
        # Only save checkpoint if we own it (not shared from caller)
        if _checkpoint is None:
            save_checkpoint(checkpoint)
    conn.close()
    
    return stats


def find_session_dirs() -> list[dict]:
    """Auto-discover Clawdbot/OpenClaw session directories.
    
    Resolves symlinks to avoid scanning the same directory twice
    (e.g., ~/.openclaw → ~/.clawdbot).
    """
    home = Path.home()
    found = []
    seen_resolved = set()  # Track resolved paths to dedup symlinks
    
    # Standard Clawdbot locations
    for base in [home / ".clawdbot", home / ".openclaw"]:
        if not base.exists() and not base.is_symlink():
            continue
        
        # Resolve symlinks to canonical path
        resolved_base = base.resolve()
        
        agents_dir = resolved_base / "agents"
        if agents_dir.exists():
            for agent_dir in agents_dir.iterdir():
                sessions_dir = agent_dir / "sessions"
                if sessions_dir.exists():
                    resolved_sessions = sessions_dir.resolve()
                    if str(resolved_sessions) in seen_resolved:
                        continue  # Skip duplicate (symlink target already scanned)
                    seen_resolved.add(str(resolved_sessions))
                    
                    jsonl_count = len(list(sessions_dir.glob("*.jsonl")))
                    if jsonl_count > 0:
                        found.append({
                            "path": resolved_sessions,
                            "agent": agent_dir.name,
                            "base": resolved_base.name,
                            "files": jsonl_count,
                        })
    
    # Claude Code locations
    claude_dir = home / ".claude" / "projects"
    if claude_dir.exists():
        for project_dir in claude_dir.rglob("*.jsonl"):
            parent = project_dir.parent.resolve()
            if str(parent) in seen_resolved:
                continue
            seen_resolved.add(str(parent))
            
            jsonl_count = len(list(parent.glob("*.jsonl")))
            found.append({
                "path": parent,
                "agent": f"claude-code/{parent.name}",
                "base": ".claude",
                "files": jsonl_count,
            })
    
    return found
```

### tokenmeter/pricing.py

```python
"""Model pricing data for various AI providers.

Prices are per 1M tokens (input/output) as of Feb 2026.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class ModelPricing:
    """Pricing for a specific model."""
    provider: str
    model: str
    input_per_1m: float  # $ per 1M input tokens
    output_per_1m: float  # $ per 1M output tokens
    aliases: tuple[str, ...] = ()  # Alternative names


# Anthropic pricing (as of Feb 2026)
ANTHROPIC_PRICING = [
    ModelPricing("anthropic", "claude-opus-4", 15.00, 75.00, ("opus-4", "opus")),
    ModelPricing("anthropic", "claude-sonnet-4", 3.00, 15.00, ("sonnet-4", "sonnet")),
    ModelPricing("anthropic", "claude-3.5-sonnet", 3.00, 15.00, ("claude-3-5-sonnet", "3.5-sonnet")),
    ModelPricing("anthropic", "claude-3.5-haiku", 0.80, 4.00, ("haiku", "3.5-haiku")),
    ModelPricing("anthropic", "claude-3-opus", 15.00, 75.00, ("claude-3-opus-20240229",)),
]

# OpenAI pricing
OPENAI_PRICING = [
    ModelPricing("openai", "gpt-4o", 2.50, 10.00, ("4o",)),
    ModelPricing("openai", "gpt-4o-mini", 0.15, 0.60, ("4o-mini",)),
    ModelPricing("openai", "gpt-4-turbo", 10.00, 30.00, ("gpt-4-turbo-preview",)),
    ModelPricing("openai", "gpt-4", 30.00, 60.00, ()),
    ModelPricing("openai", "o1", 15.00, 60.00, ("o1-preview",)),
    ModelPricing("openai", "o1-mini", 3.00, 12.00, ()),
    ModelPricing("openai", "o3-mini", 1.10, 4.40, ()),
]

# Google pricing
GOOGLE_PRICING = [
    ModelPricing("google", "gemini-2.0-flash", 0.10, 0.40, ("gemini-flash", "2.0-flash")),
    ModelPricing("google", "gemini-2.0-pro", 1.25, 5.00, ("gemini-pro", "2.0-pro")),
    ModelPricing("google", "gemini-1.5-pro", 1.25, 5.00, ("1.5-pro",)),
    ModelPricing("google", "gemini-1.5-flash", 0.075, 0.30, ("1.5-flash",)),
]

# Azure OpenAI (same as OpenAI for most models)
AZURE_PRICING = [
    ModelPricing("azure", "gpt-4o", 2.50, 10.00, ("azure-gpt-4o",)),
    ModelPricing("azure", "gpt-4o-mini", 0.15, 0.60, ("azure-4o-mini",)),
    ModelPricing("azure", "gpt-4", 30.00, 60.00, ("azure-gpt-4",)),
]

# Combined pricing lookup
ALL_PRICING = ANTHROPIC_PRICING + OPENAI_PRICING + GOOGLE_PRICING + AZURE_PRICING


def get_pricing(provider: str, model: str) -> Optional[ModelPricing]:
    """Look up pricing for a provider/model combo."""
    provider = provider.lower()
    model = model.lower()
    
    for p in ALL_PRICING:
        if p.provider == provider:
            if p.model.lower() == model or model in [a.lower() for a in p.aliases]:
                return p
    
    # Fuzzy match - check if model contains the pricing model name
    for p in ALL_PRICING:
        if p.provider == provider and p.model.lower() in model:
            return p
    
    return None


def calculate_cost(provider: str, model: str, input_tokens: int, output_tokens: int) -> float:
    """Calculate the cost in USD for a given usage."""
    pricing = get_pricing(provider, model)
    if not pricing:
        return 0.0
    
    input_cost = (input_tokens / 1_000_000) * pricing.input_per_1m
    output_cost = (output_tokens / 1_000_000) * pricing.output_per_1m
    return input_cost + output_cost


def list_supported_models() -> list[tuple[str, str]]:
    """Return list of (provider, model) tuples."""
    return [(p.provider, p.model) for p in ALL_PRICING]
```

### tokenmeter/time_utils.py

```python
"""Time parsing utilities for tokenmeter CLI."""

from datetime import datetime, date, timedelta
from typing import Optional, Tuple
import re


def parse_time_input(input_str: str) -> datetime:
    """
    Parse natural language time input into datetime.
    
    Supports:
    - "9am", "2pm" -> today at that hour
    - "yesterday" -> yesterday at 00:00
    - "last week" -> 7 days ago at 00:00
    - ISO timestamps: "2026-02-06 09:00", "2026-02-06T09:00:00"
    - Relative: "1h ago", "2d ago"
    """
    input_str = input_str.strip().lower()
    
    # Handle "Xam" / "Xpm" (e.g., "9am", "2pm")
    if match := re.match(r'(\d{1,2})(am|pm)$', input_str):
        hour = int(match.group(1))
        if match.group(2) == 'pm' and hour != 12:
            hour += 12
        elif match.group(2) == 'am' and hour == 12:
            hour = 0
        return datetime.combine(date.today(), datetime.min.time()).replace(hour=hour)
    
    # Handle "yesterday"
    if input_str == 'yesterday':
        return datetime.combine(date.today() - timedelta(days=1), datetime.min.time())
    
    # Handle "last week"
    if input_str == 'last week':
        return datetime.combine(date.today() - timedelta(days=7), datetime.min.time())
    
    # Handle "Xh ago", "Xd ago"
    if match := re.match(r'(\d+)(h|d|m)\s*ago$', input_str):
        amount = int(match.group(1))
        unit = match.group(2)
        if unit == 'h':
            return datetime.now() - timedelta(hours=amount)
        elif unit == 'd':
            return datetime.now() - timedelta(days=amount)
        elif unit == 'm':
            return datetime.now() - timedelta(minutes=amount)
    
    # Try ISO format parsing
    try:
        # Handle "2026-02-06 09:00" or "2026-02-06T09:00:00"
        if 'T' in input_str or ' ' in input_str:
            return datetime.fromisoformat(input_str)
        # Handle "2026-02-06" (assume 00:00)
        return datetime.combine(date.fromisoformat(input_str), datetime.min.time())
    except ValueError:
        pass
    
    raise ValueError(f"Could not parse time input: '{input_str}'")


def resolve_time_range(
    period: Optional[str] = None,
    since: Optional[str] = None,
    after: Optional[str] = None,
    between: Optional[Tuple[str, str]] = None,
) -> Tuple[Optional[datetime], Optional[datetime]]:
    """
    Resolve time range from CLI arguments.
    
    Returns (start, end) datetimes.
    Priority: between > since/after > period
    """
    # Handle --between start end
    if between:
        start_str, end_str = between
        start = parse_time_input(start_str)
        end = parse_time_input(end_str)
        return (start, end)
    
    # Handle --since / --after (alias)
    time_input = since or after
    if time_input:
        start = parse_time_input(time_input)
        return (start, None)  # No end limit
    
    # Handle --period (legacy, default behavior)
    if period:
        now = datetime.now()
        if period == 'day':
            start = datetime.combine(date.today(), datetime.min.time())
        elif period == 'week':
            start = datetime.combine(date.today() - timedelta(days=7), datetime.min.time())
        elif period == 'month':
            start = datetime.combine(date.today() - timedelta(days=30), datetime.min.time())
        else:
            raise ValueError(f"Unknown period: {period}")
        return (start, None)
    
    # Default: today
    return (datetime.combine(date.today(), datetime.min.time()), None)
```

