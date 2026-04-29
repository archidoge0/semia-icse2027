---
name: x-twitter
description: >
  Personal X (Twitter) analytics — timeline engagement, mentions, follower tracking,
  read any tweet/thread, bookmarks, and combined briefings via X API v2.
  Cost-optimized with persistent local store and daily budget guards.
metadata: {"openclaw":{"emoji":"𝕏","requires":{"bins":["uv"]}}}
---

# X (Twitter) Personal Analytics

Monitor your X account — posts, engagement, mentions, followers. Read any tweet. Built for daily briefings and accountability.

## Triggers

Use this skill when the user asks about:
- Their X / Twitter posts, timeline, or engagement
- Mentions, replies, or who's talking about them on X
- Follower count, profile stats, follower growth
- "What's happening on my X?" / "How are my posts doing?"
- "Check my Twitter mentions" / "Any new replies?"
- Morning briefing / daily social media summary
- "Am I on X too much?" / accountability check
- Reading a specific tweet or thread (user sends a tweet URL)
- "What did @someone say?" / reading other people's tweets
- Bookmarking or saving tweets for later
- X/Twitter analytics or performance

## Prerequisites

Run setup first (imports credentials from `~/.openclaw/.env` or prompts interactively):
```bash
uv run scripts/x_setup.py
```

## Commands

### Briefing — combined morning summary

```bash
# Full briefing: your posts + mentions + profile (last 24h, ~$0.02)
uv run scripts/x_briefing.py

# Custom lookback period
uv run scripts/x_briefing.py --hours 48

# Preview cost
uv run scripts/x_briefing.py --dry-run
```

### Timeline — your posts + engagement

```bash
# Recent posts with engagement metrics
uv run scripts/x_timeline.py recent

# Last 5 posts
uv run scripts/x_timeline.py recent --max 5

# Posts from last 24 hours
uv run scripts/x_timeline.py recent --hours 24

# Top posts by engagement (from local store, no API call)
uv run scripts/x_timeline.py top --days 7

# Refresh metrics for a specific tweet
uv run scripts/x_timeline.py refresh TWEET_ID

# Accountability check — are they on X right now?
uv run scripts/x_timeline.py activity
```

### Mentions — who's talking to/about you

```bash
# Recent mentions
uv run scripts/x_mentions.py recent

# Mentions from last 24 hours
uv run scripts/x_mentions.py recent --hours 24

# Mentions with context (shows what they replied to — costs extra)
uv run scripts/x_mentions.py recent --context
```

### Read — fetch any tweet or thread

```bash
# Read a tweet by URL
uv run scripts/x_read.py https://x.com/user/status/123456

# Read by bare ID
uv run scripts/x_read.py 123456

# Fetch full thread
uv run scripts/x_read.py 123456 --thread

# Preview cost
uv run scripts/x_read.py --dry-run https://x.com/user/status/123456
```

### Bookmarks — save and manage

```bash
# List your bookmarks
uv run scripts/x_bookmarks.py list

# Bookmark a post
uv run scripts/x_bookmarks.py add TWEET_ID

# Remove a bookmark
uv run scripts/x_bookmarks.py remove TWEET_ID
```

### User Profile — stats + follower tracking

```bash
# Your profile stats
uv run scripts/x_user.py me

# Track follower changes over time
uv run scripts/x_user.py me --track

# Look up another user
uv run scripts/x_user.py lookup someuser
```

### Setup & Spend

```bash
# Validate credentials
uv run scripts/x_setup.py --check

# Show config (secrets redacted)
uv run scripts/x_setup.py --show

# Weekly spend summary
uv run scripts/x_setup.py --spend-report

# 30-day spend report
uv run scripts/x_setup.py --spend-report --days 30

# Set budget mode
uv run scripts/x_setup.py --budget-mode relaxed

# Print version
uv run scripts/x_setup.py --version
```

### Cost Control Flags (all scripts)

```bash
# Preview cost without making the API call
uv run scripts/x_timeline.py --dry-run recent

# Override budget guard
uv run scripts/x_timeline.py --force recent

# Skip all budget checks and warnings
uv run scripts/x_timeline.py --no-budget recent
```

## Workflows

### Morning Brief
```bash
uv run scripts/x_briefing.py
```
Single command replaces running timeline + mentions + user separately. Costs ~$0.02.

### Accountability Check
```bash
uv run scripts/x_timeline.py activity
```
Use this when the user should be working — it shows when they last posted and how active they've been. Nudge them if they're spending too much time on X.

### Weekly Review
```bash
uv run scripts/x_timeline.py top --days 7
uv run scripts/x_user.py me --track
```

## Agent Guidelines — READ THIS BEFORE CALLING ANY COMMAND

**Every command costs real money.** The X API charges per request. Follow these rules to minimize spend:

### Rules

1. **Never call the same command twice in one conversation** unless the user explicitly asks for fresh data. The scripts cache locally — if you already ran `recent` this session, just reference those results.
2. **Prefer `top` over `recent` for repeat questions.** `top` reads from the local store for free ($0). `recent` hits the API ($0.005).
3. **Don't use `--context` on mentions by default.** It costs an extra $0.005 per reply thread it fetches. Only add it if the user specifically asks "what were they replying to?"
4. **Use `--max 5` for quick checks.** Default is 10-20. If the user just wants a summary, pull fewer.
5. **Use `--hours 24` for briefings.** Don't pull the full timeline when they just want "what happened today."
6. **Never run all scripts unprompted.** If the user asks "what's happening on my X?", use `x_briefing.py` instead of running 3 separate commands.
7. **For accountability checks, use `activity` only.** It's a single API call. Don't also pull mentions and profile — that triples the cost.
8. **`top` and `refresh` are your friends.** `top` is free (local data). `refresh TWEET_ID` updates just one tweet ($0.005) — use it when they ask "how's my last post doing?" instead of re-pulling the whole timeline.
9. **Watch the daily spend total.** Every command output shows "Today's spend: $X.XXX". If it's approaching the budget limit, tell the user before making more calls.
10. **Never loop or retry on your own.** If a command fails (402, rate limit, etc.), report the error. Don't retry automatically.
11. **x_read.py caches tweets** — if the user asks about the same tweet again, it's already in the local store. No need to re-fetch.
12. **Use x_briefing.py for morning briefings** instead of running timeline + mentions + user separately. It's cheaper ($0.02 vs $0.02 for 3 separate commands) and cleaner output.

### Cost Reference

| Action | Cost | When to use |
|--------|------|-------------|
| `x_briefing.py` | $0.02 | Morning briefing — one command does it all |
| `recent` | $0.005 | Once per briefing, or when user asks for new posts |
| `top` | **$0** | Anytime — serves from local store |
| `activity` | $0.005 | Accountability check, once per session max |
| `refresh ID` | $0.005 | User asks about a specific post's performance |
| `mentions recent` | $0.005 | Once per briefing, or user asks about replies |
| `mentions --context` | $0.005-0.03 | Only when user explicitly wants reply context |
| `x_read.py URL` | $0.005 | User sends a tweet URL or asks to read a post |
| `x_read.py --thread` | $0.005-0.01 | User asks for full thread |
| `x_bookmarks.py list` | $0.005 | User wants to see saved bookmarks |
| `x_bookmarks.py add/remove` | **$0** | Write actions are free |
| `user me` | $0.01 | Profile check, once per day is plenty |
| `user me --track` | $0.01 | Morning brief only — saves follower delta |
| `user lookup` | $0.01 | Only when user asks about another account |
| `--spend-report` | **$0** | Check spending anytime |
| `--dry-run` | **$0** | Preview cost before any command |

### Budget Modes

The user can set a budget enforcement mode via `x_setup.py --budget-mode`:
- **guarded** (default): Warn at 50/80/100%, block at limit
- **relaxed**: Warn at 50/80/100%, never block
- **unlimited**: No warnings, no blocks

### Budget Tiers

The user set a daily budget during setup. The scripts will warn and block when the limit is hit:
- **lite**: $0.03/day (~1 briefing)
- **standard**: $0.10/day (~3-5 checks)
- **intense**: $0.25/day (~10+ checks)

If blocked, tell the user: "Daily X API budget reached. Use --force to override, or wait until tomorrow."

### What NOT to do

- Don't run commands "just to have fresh data" — only fetch when the user needs it
- Don't use `--no-cache` unless debugging
- Don't call `user lookup` on multiple accounts in a loop
- Don't refresh every tweet's metrics — only refresh specific ones the user asks about
- Don't combine `recent` + `mentions` + `user` in one response — use `x_briefing.py` instead

## [Additional Markdown]

### AGENTS.md

# AGENTS.md — X (Twitter) Skill (Machine-Readable Reference)

This file is for AI agents (Claude Code, OpenClaw, Cursor, Copilot, etc.). For human docs, see [README.md](README.md). For setup instructions, see [SETUP.md](SETUP.md).

## Setup

Credentials directory: `~/.openclaw/skills-config/x-twitter/`
Required files: `config.json` (created by setup)

```bash
uv run scripts/x_setup.py  # Interactive setup — imports keys, validates, picks budget tier
```

## Commands

All scripts use `uv run` (auto-installs dependencies). Run from the skill directory. All commands support `--dry-run` to preview cost and `--no-budget` to skip budget checks.

### x_briefing.py — Combined Morning Briefing

```bash
# Full briefing: posts + mentions + profile (~$0.020)
uv run scripts/x_briefing.py

# Custom lookback period
uv run scripts/x_briefing.py --hours 48

# Preview cost
uv run scripts/x_briefing.py --dry-run
```

### x_timeline.py — Your Posts + Engagement

```bash
# Recent posts with engagement metrics (~$0.005)
uv run scripts/x_timeline.py recent
uv run scripts/x_timeline.py recent --max 5
uv run scripts/x_timeline.py recent --hours 24

# Top posts by engagement — FREE, reads from local store
uv run scripts/x_timeline.py top --days 7 --max 10

# Refresh one tweet's metrics (~$0.005)
uv run scripts/x_timeline.py refresh <TWEET_ID>

# Accountability check — how active on X? (~$0.005)
uv run scripts/x_timeline.py activity

# Preview cost without calling API
uv run scripts/x_timeline.py --dry-run recent
```

### x_mentions.py — Mentions & Replies

```bash
# Recent mentions (~$0.005)
uv run scripts/x_mentions.py recent
uv run scripts/x_mentions.py recent --max 10 --hours 24

# Mentions with parent tweet context (~$0.005-0.030) [EXPENSIVE]
uv run scripts/x_mentions.py recent --context
```

### x_read.py — Read Any Tweet or Thread

```bash
# Read a tweet by URL or ID (~$0.005)
uv run scripts/x_read.py https://x.com/user/status/123456
uv run scripts/x_read.py 123456

# Fetch full thread (~$0.005-0.010)
uv run scripts/x_read.py 123456 --thread

# Preview cost
uv run scripts/x_read.py --dry-run https://x.com/user/status/123456
```

### x_bookmarks.py — Bookmarks

```bash
# List bookmarks (~$0.005)
uv run scripts/x_bookmarks.py list
uv run scripts/x_bookmarks.py list --max 10

# Bookmark a post ($0 — free write action)
uv run scripts/x_bookmarks.py add TWEET_ID

# Remove a bookmark ($0 — free write action)
uv run scripts/x_bookmarks.py remove TWEET_ID
```

### x_user.py — Profile & Follower Tracking

```bash
# Your profile stats (~$0.010)
uv run scripts/x_user.py me

# Profile + save follower delta for tracking (~$0.010)
uv run scripts/x_user.py me --track

# Look up another user (~$0.010)
uv run scripts/x_user.py lookup <USERNAME>
```

### x_setup.py — Config & Spend

```bash
# Validate credentials
uv run scripts/x_setup.py --check

# Show config (secrets redacted)
uv run scripts/x_setup.py --show

# Weekly spend summary (FREE)
uv run scripts/x_setup.py --spend-report

# 30-day spend report
uv run scripts/x_setup.py --spend-report --days 30

# Set budget mode
uv run scripts/x_setup.py --budget-mode guarded|relaxed|unlimited

# Print version
uv run scripts/x_setup.py --version

# Reconfigure (change tier, re-enter keys)
uv run scripts/x_setup.py --reconfig
```

## When to Use What

| Task | Command | Cost |
|------|---------|------|
| Morning briefing | `x_briefing.py` | $0.020 |
| "How are my posts doing?" | `x_timeline.py recent --max 5` | $0.005 |
| "What was my best post this week?" | `x_timeline.py top --days 7` | **FREE** |
| "Any new replies or mentions?" | `x_mentions.py recent` | $0.005 |
| "Read this tweet" (user sends URL) | `x_read.py <URL>` | $0.005 |
| "Show me the full thread" | `x_read.py <URL> --thread` | $0.005-0.010 |
| "Save this tweet" | `x_bookmarks.py add <ID>` | **FREE** |
| "Show my bookmarks" | `x_bookmarks.py list` | $0.005 |
| "How many followers do I have?" | `x_user.py me` | $0.010 |
| "Am I on X too much?" | `x_timeline.py activity` | $0.005 |
| "How's that specific tweet doing?" | `x_timeline.py refresh <ID>` | $0.005 |
| "Look up @someone" | `x_user.py lookup someone` | $0.010 |
| "How much have I spent on API?" | `x_setup.py --spend-report` | **FREE** |
| "What would this cost?" | any command `--dry-run` | **FREE** |

## Cost Discipline — CRITICAL

Every command costs real money. Follow these rules:

1. **Never call the same command twice in one conversation** — results are cached locally
2. **Prefer `top` over `recent`** — `top` is free (local store), `recent` hits the API
3. **Don't use `--context` on mentions by default** — costs extra per reply thread
4. **Use `--max 5` for quick checks** — don't pull 20 when 5 suffices
5. **Use `--hours 24` for briefings** — don't pull the full timeline
6. **Use `x_briefing.py` for morning briefings** — not 3 separate commands
7. **Use `--dry-run` when uncertain** — shows cost without spending
8. **Watch budget warnings** — scripts warn at 50%, 80%, and 100% of daily budget
9. **Never loop or retry** — if a command fails, report the error
10. **x_read.py caches tweets** — repeated reads of the same tweet are free from local store

## Budget Modes

Configurable via `x_setup.py --budget-mode`:
- **guarded** (default): Warn at 50/80/100%, block at limit
- **relaxed**: Warn only, never block
- **unlimited**: No warnings, no blocks

## Budget Warnings

Scripts automatically warn at these thresholds (in guarded/relaxed mode):
- **50%**: `[i] Budget note: $0.050 / $0.10 (50%) used today`
- **80%**: `[!] Budget warning: $0.080 / $0.10 (80%) — approaching limit`
- **100%**: `[!] BUDGET EXCEEDED` — script blocks in guarded mode (use `--force` to override)

When blocked, tell the user: "Daily X API budget reached. Use --force to override, or wait until tomorrow."

## Output Formats

- All output is plain text to stdout
- Engagement metrics: `Impressions: 1,234 | Likes: 56 | RTs: 12 | Replies: 3`
- Cost tracking: `Est. API cost: ~$0.005 (1 tweet read)` + `Today's spend: $0.025`
- Expensive commands flagged: `[$$$ EXPENSIVE]`
- Budget warnings: `[!] Budget warning: ...` or `[i] Budget note: ...`
- Tweet links: `https://x.com/handle/status/ID`
- High-follower mentions flagged: `[HIGH-PROFILE]` (>10K followers)

## Error States

- `No config found` → Run `uv run scripts/x_setup.py`
- `401 Unauthorized` → Invalid API keys, re-run setup
- `402 Payment Required` → No API credits, load at developer.x.com
- `403 Forbidden` → App permissions wrong, check developer portal
- `Daily budget exceeded` → At limit, use `--force` or wait
- `Rate limited` → Too many calls, wait 15 minutes

## Data Persistence

Config and data live at `~/.openclaw/skills-config/x-twitter/`:
- `config.json` — credentials, budget tier, budget mode, follower history
- `data/tweets.json` — persistent tweet store (never re-fetched)
- `data/mentions.json` — persistent mention store
- `data/bookmarks.json` — persistent bookmark store
- `data/usage.json` — daily API cost tracking by date

### CONTRIBUTING.md

# Contributing

## Adding a New Command

1. Create `scripts/x_yourcommand.py` with the `# /// script` header for `uv run` compatibility
2. Import shared utilities from `x_common.py`:
   ```python
   sys.path.insert(0, str(Path(__file__).resolve().parent))
   from x_common import load_config, get_client, track_usage, budget_warning, check_budget, handle_api_error
   ```
3. Follow existing patterns: argparse CLI, `--dry-run` support, `--force`/`--no-budget` flags
4. Track API costs via `track_usage()` after every API call
5. Show cost footer on all output: `Est. API cost: ~$X.XXX` + `Today's spend: $X.XXX`
6. Use `handle_api_error()` for consistent error messages (401, 402, 403, 429)

## Testing Checklist

Before submitting:

- [ ] `python3 -c "import ast; ast.parse(open('scripts/x_yourscript.py').read())"` — syntax OK
- [ ] `uv run scripts/x_yourscript.py --dry-run ...` — dry run works without API calls
- [ ] Budget check fires correctly (test with budget at $0)
- [ ] `--force` overrides budget block
- [ ] `--no-budget` suppresses all budget warnings
- [ ] Error handling: test with invalid credentials (401), no credits (402)
- [ ] No hardcoded paths — `grep -r "~/.openclaw/workspace" scripts/` returns nothing
- [ ] Config/data files in `.gitignore` — no secrets committed

## PR Process

1. Fork the repo
2. Create a feature branch
3. Add your command + update SKILL.md, AGENTS.md, README.md command table
4. Run the testing checklist above
5. Open a PR with a description of what the command does and its API cost

## Code Style

- Scripts are standalone (each has its own `# /// script` dependencies block)
- Shared code goes in `x_common.py` (no script header — it's imported, not run directly)
- All API costs tracked in `data/usage.json`
- Budget warnings at 50%, 80%, 100% of daily limit
- Plain text output to stdout — no fancy formatting libraries

### README.md

# X Smart Read

Give your AI agent read access to X without blowing your API budget. Smart caching and budget controls keep it at **~$1-2/month**. Official API only, no scraping.

Works with [Claude Code](https://claude.ai/code), [OpenClaw](https://openclaw.ai), or anything that reads a [SKILL.md](SKILL.md) · [AGENTS.md](AGENTS.md)

## What It Does

**Read**
- Pull any tweet or thread by URL, yours or anyone else's
- Look up any user's profile and stats

**Analytics**
- Engagement metrics on your posts (impressions, likes, RTs, replies, quotes)
- Who's mentioning or quoting you, and their follower count
- Follower tracking with daily delta
- Bookmarks

**Briefings**
- Morning report: posts + mentions + profile + followers in one command
- Weekly spend summary
- Accountability check (flags if you're on X too much)

**Budget controls**
- Three spend modes: guarded (stops at limit), relaxed (warns only), unlimited
- Every tweet cached locally, fetched once, never re-fetched
- Dry-run on any command to preview cost first
- Default daily use means a $1-2 monthly cost. Scale up as needed with extended feature use

## Getting Started

```bash
git clone https://github.com/aaronnev/x-smart-read.git x-twitter
```

Then follow the **[Setup Guide →](SETUP.md)** — walks you through creating an X Developer account, getting your API keys, and configuring your budget. Takes about 10 minutes.

## How to Use

### Ask your agent

You don't need to memorise commands. Just talk to your AI agent naturally:

- *"What did my last 5 tweets do?"*
- *"Who mentioned me today?"*
- *"Read this thread: https://x.com/..."*
- *"Give me my morning X briefing"*
- *"How much have I spent on the API this week?"*
- *"Am I posting too much today?"*

Your agent reads [SKILL.md](SKILL.md) and picks the right script automatically.

### Budget controls

Three modes to control how much you spend:

- **Guarded** (default) — warns you and stops when you hit your daily limit
- **Relaxed** — warns you but keeps going
- **Unlimited** — no limits, no warnings

Every command also supports `--dry-run` to preview what it would cost before making any API calls.

## Commands

For terminal use or if you want to run scripts directly:

| Command | What It Does | Cost |
|---------|-------------|------|
| `x_briefing.py` | Full morning briefing | ~$0.02 |
| `x_read.py URL` | Read any tweet by URL or ID | ~$0.005 |
| `x_read.py URL --thread` | Read full thread | ~$0.005-0.01 |
| `x_timeline.py recent` | Recent posts + engagement | ~$0.005 |
| `x_timeline.py top` | Top posts from local store | $0 |
| `x_timeline.py activity` | Accountability check | ~$0.005 |
| `x_mentions.py recent` | Recent mentions/replies | ~$0.005 |
| `x_bookmarks.py list` | Your saved bookmarks | ~$0.005 |
| `x_bookmarks.py add ID` | Bookmark a post | $0 |
| `x_user.py me` | Your profile stats | ~$0.01 |
| `x_user.py lookup USER` | Any user's profile | ~$0.01 |
| `x_setup.py --spend-report` | Weekly spend summary | $0 |
| `x_setup.py --budget-mode MODE` | Set budget mode | $0 |

All commands support `--dry-run` (preview cost) and `--no-budget` (skip budget checks).

## Cost

X API v2 is pay-per-use. This skill keeps costs low:

| Usage | Daily | Monthly |
|-------|-------|---------|
| Morning briefing only | $0.02 | $0.60 |
| Briefing + a few checks | $0.04 | $1.20 |
| Heavy monitoring | $0.10 | $3.00 |

Cost scales with **check frequency**, not followers. 100 followers or 100K — same price.

## How It Works

```
You ask your agent → Agent reads SKILL.md → runs the right script via uv
                                                      ↓
                                              Script hits X API v2
                                                      ↓
                                         Response stored locally (data/)
                                                      ↓
                                           Clean output → agent → you
```

**3 layers of cost optimization:**
1. **Persistent store** — tweets saved locally on first fetch, never re-fetched
2. **Incremental fetching** — `since_id` means only new tweets cost anything
3. **Budget guard** — tracks every API call, blocks when daily limit hit

### Why not scraping?

X is actively detecting and suspending accounts that use automated scraping, cookie-based tools, or browser automation. This skill uses OAuth 1.0a with your own API keys — no cookies, no headless browsers, no risk.

<img src="assets/nikitabier-api-vs-scraping.png" alt="@nikitabier on API vs scraping policy" width="500">

> @nikitabier [confirmed](https://x.com/nikitabier/status/2022502068486074617): *"Use the official API all you want. But any form of scraping or search that is automated will get caught."*

## FAQ

**Will this cost more if I have a big account?**
No. API cost is per-request, not per-follower.

**What if I go viral?**
Mentions might paginate (more API calls), and the briefing will flag it.

**What's the most expensive thing?**
Reading long threads. A 500-tweet thread = ~5 paginated calls ($0.025).

**Can I see exactly what I've spent?**
`uv run scripts/x_setup.py --spend-report` — daily breakdown with monthly projection.

## Roadmap

- **Search** — find tweets by keyword, filter by engagement, time, author
- **Engagement velocity alerts** — flag posts getting unusual traction early
- **Quote tweet detection** — surface when someone quotes your post
- **Competitor watch** — track accounts, surface their top posts

## Credits

Built by [@aaronnev_](https://x.com/aaronnev_) with [Claude Code](https://claude.ai/code) + [OpenClaw](https://openclaw.ai).

Powered by [tweepy](https://github.com/tweepy/tweepy) and [uv](https://github.com/astral-sh/uv).

## License

Apache-2.0

### SETUP.md

# Setup Guide — X (Twitter) Personal Analytics Skill

Step-by-step walkthrough from zero to working skill.

## Prerequisites

- [uv](https://astral.sh/uv) — Python package runner (handles dependencies automatically)
  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```
- An X (Twitter) account
- $5 minimum to load API credits (see Step 4)

## Step 1: Create an X Developer Account

1. Go to [developer.x.com](https://developer.x.com)
2. Click **Sign Up** (or **Developer Portal** if you already have an account)
3. Sign in with your X account
4. Fill out the required info:
   - What's your use case? Select **"Making a bot"** or **"Exploring the API"**
   - Describe your project (e.g., "Personal analytics dashboard for monitoring my own posts and engagement")
5. Accept the developer agreement
6. You'll land on the Developer Dashboard

## Step 2: Create a Project and App

1. In the Developer Dashboard, click **Projects & Apps** in the sidebar
2. Click **+ Create Project**
3. Fill in:
   - **Project name**: anything (e.g., "Personal Analytics")
   - **Use case**: select what fits (e.g., "Exploring the API")
   - **Description**: brief description
4. Click **Next** — this creates both a Project and an App inside it
5. You'll see your **App** listed under the project

## Step 3: Generate All 5 Keys

From your App settings page:

### API Key & Secret (Consumer Keys)

1. Go to your App → **Keys and tokens** tab
2. Under **Consumer Keys**, click **Regenerate** (or they may already be shown on first creation)
3. Copy both values:
   - **API Key** (also called Consumer Key) — looks like: `7UmWI5z...`
   - **API Key Secret** (also called Consumer Secret) — looks like: `g9NNNTOi...`
4. Save these somewhere safe — you can't see them again

### Access Token & Secret (User Auth)

1. On the same **Keys and tokens** page, scroll to **Authentication Tokens**
2. Under **Access Token and Secret**, click **Generate**
3. Make sure the permissions say **Read** (that's all this skill needs)
4. Copy both values:
   - **Access Token** — looks like: `963201358...-WUoW5r...`
   - **Access Token Secret** — looks like: `CoI5VNuU...`
5. Save these too

### Bearer Token

1. Still on the **Keys and tokens** page, scroll to **Bearer Token**
2. Click **Generate** (or **Regenerate**)
3. Copy the value — looks like: `AAAAAAAAAAAAA...`
4. This one is optional but recommended for some endpoints

**You should now have 5 values saved:**
| Key | Example format |
|-----|---------------|
| API Key | `7UmWI5zKM1M0pK2...` |
| API Key Secret | `g9NNNTOikCuG5iLS...` |
| Access Token | `963201358...-WUoW5r...` |
| Access Token Secret | `CoI5VNuUV5SqRiJK...` |
| Bearer Token | `AAAAAAAAAAAAAAAAAA...` |

## Step 4: Load API Credits

The X API v2 is pay-per-use. You need credits loaded to make any API calls.

1. Go to [developer.x.com](https://developer.x.com) → **Dashboard**
2. Click on your **Project** → look for **API Credits** or **Billing**
3. Click **Add Credits** or **Top Up**
4. Add at least **$5** (minimum purchase)
   - This skill uses ~$0.60-1.50/month for daily briefings
   - $5 will last you 3-8 months of normal use
5. Your credit balance appears on the dashboard

**Cost reference:**
- Tweet read: ~$0.005 per request
- User read: ~$0.01 per request
- A typical morning briefing costs ~$0.02

## Step 5: Install the Skill

```bash
# Clone into your skills directory
cd ~/.openclaw/workspace/skills  # or wherever you keep skills
git clone https://github.com/aaronnev/x-smart-read.git x-smart-read
```

## Step 6: Run Setup

```bash
cd x-smart-read
uv run scripts/x_setup.py
```

The setup wizard will:

1. **Look for credentials** in `~/.openclaw/.env` first. If found, it imports them automatically. If not, it prompts you to paste each key.

2. **Ask for your X handle** (without the @)

3. **Validate credentials** by calling the X API — you'll see your profile info if it works

4. **Choose a budget tier:**

   | Tier | Daily limit | Monthly cost | Best for |
   |------|------------|-------------|----------|
   | **lite** | $0.03/day | ~$0.50/mo | Morning brief only |
   | **standard** | $0.10/day | ~$1.50/mo | Brief + a few checks (recommended) |
   | **intense** | $0.25/day | ~$5/mo | Frequent monitoring |

5. **Save config** to `~/.openclaw/skills-config/x-twitter/config.json` (permissions set to 0600)

### Alternative: Import from .env

If you prefer, create `~/.openclaw/.env` with your keys before running setup:

```env
X_API_KEY=your_api_key_here
X_API_SECRET=your_api_secret_here
X_ACCESS_TOKEN=your_access_token_here
X_ACCESS_SECRET=your_access_token_secret_here
X_BEARER_TOKEN=your_bearer_token_here
```

Then `x_setup.py` will pick them up automatically.

## Step 7: Test It

```bash
# Check your profile (costs ~$0.01)
uv run scripts/x_user.py me

# You should see:
# Profile: Your Name (@yourhandle)
# ========================================
# Followers: 1,234
# Following: 567
# Posts: 890
# ...
```

If that works, try:

```bash
# Pull recent posts (costs ~$0.005)
uv run scripts/x_timeline.py recent --max 5

# Preview cost without making the call
uv run scripts/x_timeline.py --dry-run recent

# Check spend so far
uv run scripts/x_setup.py --spend-report
```

## How Costs Scale

Cost scales with **check frequency**, not content volume. Whether you have 100 or 100K followers, each API call costs the same.

| Usage Pattern | Daily Cost | Monthly Cost |
|--------------|-----------|-------------|
| Morning briefing only | $0.02 | $0.60 |
| Briefing + a few checks | $0.04 | $1.20 |
| Heavy monitoring | $0.10 | $3.00 |

The biggest cost driver is curiosity — reading threads, checking mentions, looking up other users. Posting is free.

## Troubleshooting

### "401 Unauthorized"
- Double-check all 5 keys are correct — one wrong character breaks auth
- Regenerate your Access Token & Secret if unsure
- Make sure your App has at least **Read** permissions

### "402 Payment Required"
- You need API credits loaded. Go to developer.x.com → Billing → Add Credits ($5 min)

### "403 Forbidden"
- Your App may not have the right permissions. Go to App Settings → User authentication settings → make sure Read access is enabled
- You may need to regenerate your Access Token after changing permissions

### "Daily budget exceeded"
- This is the skill protecting your wallet. Wait until tomorrow, or:
  - Use `--force` to override for one command
  - Use `--no-budget` to skip all budget checks/warnings for one command
  - Switch to relaxed mode (warns but never blocks): `uv run scripts/x_setup.py --budget-mode relaxed`
  - Reconfigure with a higher tier: `uv run scripts/x_setup.py --reconfig --tier intense`

### "No config found"
- Run `uv run scripts/x_setup.py` first

### "uv: command not found"
- Install uv: `curl -LsSf https://astral.sh/uv/install.sh | sh`
- Then restart your shell or run `source ~/.bashrc`

### references/x-api-quickref.md

# X API v2 Quick Reference

## Endpoints Used

| Endpoint | Route | Auth | Cost |
|----------|-------|------|------|
| Get Me | `GET /2/users/me` | OAuth 1.0a | ~$0.01 |
| User Tweets | `GET /2/users/:id/tweets` | OAuth 1.0a | ~$0.005 |
| User Mentions | `GET /2/users/:id/mentions` | OAuth 1.0a | ~$0.005 |
| Get User by Username | `GET /2/users/by/username/:username` | Bearer | ~$0.01 |
| Get Tweet | `GET /2/tweets/:id` | Bearer/OAuth | ~$0.005 |
| Batch Get Tweets | `GET /2/tweets?ids=id1,id2,...` | Bearer/OAuth | ~$0.005 |
| Search Recent | `GET /2/tweets/search/recent` | Bearer | ~$0.005 |
| Create Tweet | `POST /2/tweets` | OAuth 1.0a | Free |
| Delete Tweet | `DELETE /2/tweets/:id` | OAuth 1.0a | Free |
| Get Bookmarks | `GET /2/users/:id/bookmarks` | OAuth 1.0a | ~$0.005 |
| Bookmark Tweet | `POST /2/users/:id/bookmarks` | OAuth 1.0a | Free |
| Remove Bookmark | `DELETE /2/users/:id/bookmarks/:tweet_id` | OAuth 1.0a | Free |
| Usage Stats | `GET /2/usage/tweets` | Bearer | Free |

## Tweet Fields

Request via `tweet.fields` parameter:

| Field | Description |
|-------|-------------|
| `created_at` | Tweet creation timestamp (ISO 8601) |
| `text` | Full tweet text |
| `public_metrics` | Engagement counters (see below) |
| `conversation_id` | Root tweet ID of the conversation |
| `in_reply_to_user_id` | User ID being replied to |
| `referenced_tweets` | Array of {type, id} — "replied_to", "quoted", "retweeted" |
| `author_id` | Author's user ID |

## Expansions (FREE — included in same request)

| Expansion | Returns | Use Case |
|-----------|---------|----------|
| `author_id` | User object | Get tweet author's name, handle, followers |
| `referenced_tweets.id` | Tweet object(s) | Get parent/quoted tweet content |
| `referenced_tweets.id.author_id` | User object(s) | Get authors of referenced tweets |
| `in_reply_to_user_id` | User object | Get user being replied to |

## Public Metrics (tweet)

Available in `public_metrics` when requested:

| Metric | Description | Notes |
|--------|-------------|-------|
| `retweet_count` | Number of retweets | Public |
| `reply_count` | Number of replies | Public |
| `like_count` | Number of likes | Public |
| `quote_count` | Number of quote tweets | Public |
| `bookmark_count` | Number of bookmarks | Public |
| `impression_count` | Number of views | Own tweets only (OAuth 1.0a required) |

## User Fields

Request via `user.fields` parameter:

| Field | Description |
|-------|-------------|
| `created_at` | Account creation date |
| `description` | Bio text |
| `location` | Location string |
| `public_metrics` | followers_count, following_count, tweet_count, listed_count |
| `profile_image_url` | Avatar URL |
| `url` | Profile link |
| `verified` | Blue checkmark |
| `verified_type` | "blue", "business", "government", or none |

## Rate Limits

Per-app rate limits (15-minute windows):

| Endpoint | Rate Limit |
|----------|-----------|
| User Tweets | 900 req/15min |
| User Mentions | 450 req/15min |
| Users Lookup | 300 req/15min |
| Tweet Lookup | 300 req/15min |
| Search Recent | 450 req/15min |
| Create Tweet | 200 req/15min (per user) |

tweepy's `wait_on_rate_limit=True` auto-handles 429 responses.

## Pay-Per-Use Pricing (2026)

| Operation | Cost |
|-----------|------|
| Post reads (tweets) | $0.005/request (up to 100 tweets per request) |
| User reads | $0.01/request |
| DM reads | $0.01/request |
| Post creation | Free (included in API access) |
| Bookmarking | Free (write action) |

Note: Batch lookup `GET /2/tweets?ids=id1,...id100` costs $0.005 for up to 100 tweets — not $0.005 per tweet.

## Search Operators (for reference)

Useful if combining with search endpoints:
- `from:username` — tweets by a user
- `to:username` — replies to a user
- `@username` — mentions of a user
- `conversation_id:ID` — all tweets in a thread
- `-is:retweet` — exclude retweets
- `has:links` — tweets with URLs
- `has:media` — tweets with images/video

## Auth Methods

| Method | When | Keys Needed |
|--------|------|-------------|
| OAuth 1.0a (User Context) | Own tweets, mentions, get_me, posting, bookmarks | API Key + Secret + Access Token + Secret |
| Bearer Token (App Context) | Public user lookup, public tweets, search | Bearer Token only |

OAuth 1.0a is required for `impression_count` on your own tweets and all write actions (posting, bookmarking).

## Thread Reconstruction

`conversation_id` is the key — every reply in a thread shares the same conversation_id.

**Best method (< 7 days):** `GET /2/tweets/search/recent?query=conversation_id:ID from:USERNAME`
- Returns all thread parts in one $0.005 call
- Sort by `created_at` ascending for reading order

**Fallback (older threads):** Follow `referenced_tweets` chain upward, batch IDs into `GET /2/tweets?ids=...`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nevaaron",
  "slug": "x-smart-read",
  "displayName": "X Smart Read",
  "latest": {
    "version": "2.0.4",
    "publishedAt": 1771678418607,
    "commit": "https://github.com/openclaw/skills/commit/de94df0b5dd9f0f70c92e8cf9a296c299df1b335"
  },
  "history": []
}
```

### scripts/x_bookmarks.py

```python
#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "tweepy>=4.14.0",
# ]
# ///
"""X (Twitter) bookmarks — save, list, and manage bookmarked posts."""

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import tweepy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from x_common import (
    DATA_DIR, load_config, get_client,
    track_usage, budget_warning, check_budget,
    format_time, time_ago, format_number, handle_api_error,
)

BOOKMARKS_PATH = DATA_DIR / "bookmarks.json"

TWEET_FIELDS = [
    "created_at", "public_metrics", "text", "author_id",
    "conversation_id", "referenced_tweets",
]

USER_FIELDS = ["username", "name", "public_metrics"]


def load_store() -> dict:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if BOOKMARKS_PATH.exists():
        return json.loads(BOOKMARKS_PATH.read_text())
    return {}


def save_store(store: dict):
    BOOKMARKS_PATH.write_text(json.dumps(store, indent=2))


def cmd_list(args):
    config = load_config()
    if not config:
        return

    force = args.force or args.no_budget
    suppress = args.no_budget

    if args.dry_run:
        print("[DRY RUN] x_bookmarks.py list")
        print(f"  Would cost: ~$0.005 (1 tweet read)")
        budget_warning(config, suppress=suppress)
        return

    if not check_budget(config, force):
        return

    client = get_client(config)
    store = load_store()

    try:
        resp = client.get_bookmarks(
            max_results=min(args.max, 100),
            tweet_fields=TWEET_FIELDS,
            expansions=["author_id"],
            user_fields=USER_FIELDS,
            user_auth=True,
        )
    except tweepy.errors.TweepyException as e:
        handle_api_error(e)
        return

    day_usage = track_usage(tweet_reads=1)
    budget_warning(config, suppress=suppress)

    # Build author lookup
    authors = {}
    if resp.includes and "users" in resp.includes:
        for user in resp.includes["users"]:
            authors[str(user.id)] = {
                "username": user.username,
                "name": user.name,
                "followers": user.public_metrics["followers_count"] if user.public_metrics else 0,
            }

    if not resp.data:
        print("No bookmarks found.")
        print(f"\n---\nEst. API cost: ~$0.005 (1 tweet read)")
        print(f"Today's spend: ${day_usage['est_cost']:.3f}")
        return

    # Store and display
    for tweet in resp.data:
        tid = str(tweet.id)
        author = authors.get(str(tweet.author_id), {})
        store[tid] = {
            "id": tid,
            "text": tweet.text,
            "created_at": tweet.created_at.isoformat() if tweet.created_at else None,
            "author_id": str(tweet.author_id) if tweet.author_id else "",
            "author_username": author.get("username", "unknown"),
            "author_name": author.get("name", ""),
            "metrics": dict(tweet.public_metrics) if tweet.public_metrics else {},
            "stored_at": datetime.now(timezone.utc).isoformat(),
        }
    save_store(store)

    print(f"Your Bookmarks ({len(resp.data)} saved)")
    print("=" * 50)

    for i, tweet in enumerate(resp.data, 1):
        tid = str(tweet.id)
        b = store[tid]
        author_handle = b.get("author_username", "unknown")
        created = b.get("created_at", "")

        date_str = ""
        if created:
            try:
                dt = datetime.fromisoformat(created.replace("Z", "+00:00"))
                date_str = dt.strftime("%b %d, %Y")
            except (ValueError, TypeError):
                date_str = created

        text = b.get("text", "")
        if len(text) > 200:
            text = text[:197] + "..."

        pm = b.get("metrics", {})
        likes = pm.get("like_count", 0)
        retweets = pm.get("retweet_count", 0)
        replies = pm.get("reply_count", 0)
        impressions = pm.get("impression_count", 0)

        metrics_parts = []
        if likes:
            metrics_parts.append(f"♥ {format_number(likes)}")
        if retweets:
            metrics_parts.append(f"🔁 {format_number(retweets)}")
        if replies:
            metrics_parts.append(f"💬 {format_number(replies)}")
        if impressions:
            metrics_parts.append(f"📊 {format_number(impressions)}")

        print(f"{i}. @{author_handle} · {date_str}")
        print(f"   \"{text}\"")
        if metrics_parts:
            print(f"   {'  '.join(metrics_parts)}")
        print(f"   https://x.com/{author_handle}/status/{tid}")
        print()

    print(f"---\nEst. API cost: ~$0.005 (1 tweet read)")
    print(f"Today's spend: ${day_usage['est_cost']:.3f}")


def cmd_add(args):
    config = load_config()
    if not config:
        return

    suppress = args.no_budget

    if args.dry_run:
        print(f"[DRY RUN] x_bookmarks.py add {args.tweet_id}")
        print(f"  Would cost: $0 (bookmark is a free write action)")
        return

    client = get_client(config)

    try:
        client.bookmark(args.tweet_id, user_auth=True)
    except tweepy.errors.TweepyException as e:
        handle_api_error(e)
        return

    track_usage()  # Free action, but log it
    budget_warning(config, suppress=suppress)
    print(f"Bookmarked: https://x.com/i/status/{args.tweet_id}")


def cmd_remove(args):
    config = load_config()
    if not config:
        return

    suppress = args.no_budget

    if args.dry_run:
        print(f"[DRY RUN] x_bookmarks.py remove {args.tweet_id}")
        print(f"  Would cost: $0 (remove bookmark is a free write action)")
        return

    client = get_client(config)

    try:
        client.remove_bookmark(args.tweet_id, user_auth=True)
    except tweepy.errors.TweepyException as e:
        handle_api_error(e)
        return

    # Remove from local store too
    store = load_store()
    if args.tweet_id in store:
        del store[args.tweet_id]
        save_store(store)

    track_usage()  # Free action, but log it
    budget_warning(config, suppress=suppress)
    print(f"Removed bookmark: {args.tweet_id}")


def main():
    parser = argparse.ArgumentParser(description="X bookmarks — save and manage bookmarked posts")
    parser.add_argument("--force", action="store_true", help="Override daily budget guard")
    parser.add_argument("--no-budget", action="store_true", help="Skip all budget checks and warnings")
    parser.add_argument("--dry-run", action="store_true", help="Show estimated cost without making API calls")
    subparsers = parser.add_subparsers(dest="command", required=True)

    list_p = subparsers.add_parser("list", help="List your bookmarks")
    list_p.add_argument("--max", type=int, default=20, help="Max bookmarks to show (default: 20)")

    add_p = subparsers.add_parser("add", help="Bookmark a post")
    add_p.add_argument("tweet_id", help="Tweet ID to bookmark")

    remove_p = subparsers.add_parser("remove", help="Remove a bookmark")
    remove_p.add_argument("tweet_id", help="Tweet ID to remove from bookmarks")

    args = parser.parse_args()
    if args.command == "list":
        cmd_list(args)
    elif args.command == "add":
        cmd_add(args)
    elif args.command == "remove":
        cmd_remove(args)


if __name__ == "__main__":
    main()
```

### scripts/x_briefing.py

```python
#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "tweepy>=4.14.0",
# ]
# ///
"""X (Twitter) briefing — combined morning summary of posts, mentions, and profile."""

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import tweepy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from x_common import (
    DATA_DIR, load_config, save_config, get_client,
    track_usage, budget_warning, check_budget,
    format_number, handle_api_error,
)

TWEETS_PATH = DATA_DIR / "tweets.json"
MENTIONS_PATH = DATA_DIR / "mentions.json"

TWEET_FIELDS = [
    "created_at", "public_metrics", "text", "author_id",
    "conversation_id", "in_reply_to_user_id", "referenced_tweets",
]

USER_FIELDS = ["username", "name", "verified", "public_metrics"]

PROFILE_FIELDS = [
    "created_at", "description", "location", "public_metrics",
    "profile_image_url", "url", "verified", "verified_type",
]

HIGH_FOLLOWER_THRESHOLD = 10_000


def load_tweet_store() -> dict:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if TWEETS_PATH.exists():
        return json.loads(TWEETS_PATH.read_text())
    return {}


def save_tweet_store(store: dict):
    TWEETS_PATH.write_text(json.dumps(store, indent=2))


def load_mention_store() -> dict:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if MENTIONS_PATH.exists():
        return json.loads(MENTIONS_PATH.read_text())
    return {}


def save_mention_store(store: dict):
    MENTIONS_PATH.write_text(json.dumps(store, indent=2))


def cmd_briefing(args):
    config = load_config()
    if not config:
        return

    force = args.force or args.no_budget
    suppress = args.no_budget
    hours = args.hours

    if args.dry_run:
        print(f"[DRY RUN] x_briefing.py (last {hours}h)")
        print(f"  Would cost: ~$0.020 (2 tweet reads + 1 user read)")
        print(f"  Breakdown: timeline $0.005 + mentions $0.005 + profile $0.010")
        budget_warning(config, suppress=suppress)
        return

    if not check_budget(config, force):
        return

    client = get_client(config)
    user_id = config["user_id"]
    handle = config["handle"]
    budget_mode = config.get("budget_mode", "guarded")
    auto_paginate = budget_mode in ("relaxed", "unlimited") or args.no_budget
    start_time = datetime.now(timezone.utc) - timedelta(hours=hours)
    api_calls_tweet = 0
    api_calls_user = 0

    tweet_store = load_tweet_store()
    mention_store = load_mention_store()

    # === 1. YOUR POSTS ===
    posts = []
    try:
        pagination_token = None
        while True:
            kwargs = dict(
                id=user_id,
                max_results=100,
                tweet_fields=TWEET_FIELDS,
                exclude=["retweets"],
                start_time=start_time,
                user_auth=True,
            )
            if pagination_token:
                kwargs["pagination_token"] = pagination_token
            resp = client.get_users_tweets(**kwargs)
            api_calls_tweet += 1
            if resp.data:
                for tweet in resp.data:
                    tid = str(tweet.id)
                    data = {
                        "id": tid,
                        "text": tweet.text,
                        "created_at": tweet.created_at.isoformat() if tweet.created_at else None,
                        "metrics": dict(tweet.public_metrics) if tweet.public_metrics else {},
                        "stored_at": datetime.now(timezone.utc).isoformat(),
                    }
                    tweet_store[tid] = data
                    posts.append(data)
                save_tweet_store(tweet_store)
            # Paginate if more results exist
            if resp.meta and resp.meta.get("next_token"):
                if auto_paginate:
                    pagination_token = resp.meta["next_token"]
                else:
                    print(f"  ⚠️  More than {len(posts)} posts in the last {hours}h — use relaxed/unlimited mode or --no-budget to fetch all")
                    break
            else:
                break
    except tweepy.errors.TweepyException as e:
        handle_api_error(e)

    # === 2. MENTIONS ===
    mentions = []
    authors = {}
    try:
        pagination_token = None
        while True:
            kwargs = dict(
                id=user_id,
                max_results=100,
                tweet_fields=TWEET_FIELDS,
                expansions=["author_id"],
                user_fields=USER_FIELDS,
                start_time=start_time,
                user_auth=True,
            )
            if pagination_token:
                kwargs["pagination_token"] = pagination_token
            resp = client.get_users_mentions(**kwargs)
            api_calls_tweet += 1

            if resp.includes and "users" in resp.includes:
                for user in resp.includes["users"]:
                    authors[str(user.id)] = {
                    "username": user.username,
                    "name": user.name,
                    "followers": user.public_metrics["followers_count"] if user.public_metrics else 0,
                }

            if resp.data:
                for tweet in resp.data:
                    tid = str(tweet.id)
                    author = authors.get(str(tweet.author_id), {})
                    data = {
                        "id": tid,
                        "text": tweet.text,
                        "created_at": tweet.created_at.isoformat() if tweet.created_at else None,
                        "author_id": str(tweet.author_id),
                        "author_username": author.get("username", "unknown"),
                        "author_name": author.get("name", ""),
                        "author_followers": author.get("followers", 0),
                        "metrics": dict(tweet.public_metrics) if tweet.public_metrics else {},
                        "stored_at": datetime.now(timezone.utc).isoformat(),
                    }
                    mention_store[tid] = data
                    mentions.append(data)
                save_mention_store(mention_store)
            # Paginate if more results exist
            if resp.meta and resp.meta.get("next_token"):
                if auto_paginate:
                    pagination_token = resp.meta["next_token"]
                else:
                    print(f"  ⚠️  More than {len(mentions)} mentions in the last {hours}h — use relaxed/unlimited mode or --no-budget to fetch all")
                    break
            else:
                break
    except tweepy.errors.TweepyException as e:
        handle_api_error(e)

    # === 3. PROFILE ===
    profile = None
    try:
        resp = client.get_me(user_fields=PROFILE_FIELDS, user_auth=True)
        api_calls_user += 1
        if resp.data:
            profile = resp.data
    except tweepy.errors.TweepyException as e:
        handle_api_error(e)

    # Track usage
    day_usage = track_usage(tweet_reads=api_calls_tweet, user_reads=api_calls_user)
    total_cost = api_calls_tweet * 0.005 + api_calls_user * 0.01

    # === OUTPUT ===
    print(f"X BRIEFING — Last {hours} hours")
    print("=" * 50)

    # Posts section
    print(f"\nYOUR POSTS ({len(posts)} posts)")
    if posts:
        # Find top performer
        top_post = None
        top_impressions = 0
        for p in posts:
            text = p["text"]
            if len(text) > 60:
                text = text[:57] + "..."
            pm = p.get("metrics", {})
            likes = pm.get("like_count", 0)
            retweets = pm.get("retweet_count", 0)
            replies = pm.get("reply_count", 0)
            impressions = pm.get("impression_count", 0)

            metrics_parts = []
            if likes:
                metrics_parts.append(f"♥ {format_number(likes)}")
            if retweets:
                metrics_parts.append(f"🔁 {format_number(retweets)}")
            if replies:
                metrics_parts.append(f"💬 {format_number(replies)}")
            if impressions:
                metrics_parts.append(f"📊 {format_number(impressions)}")

            metrics_str = "  ".join(metrics_parts) if metrics_parts else "no metrics yet"
            print(f"  \"{text}\" — {metrics_str}")

            if impressions > top_impressions:
                top_impressions = impressions
                top_post = p

        if top_post and len(posts) > 1:
            top_text = top_post["text"]
            if len(top_text) > 50:
                top_text = top_text[:47] + "..."
            print(f"  Top performer: \"{top_text}\" ({format_number(top_impressions)} impressions)")
    else:
        print("  No posts in this period.")

    # Mentions section
    print(f"\nMENTIONS ({len(mentions)} new)")
    if mentions:
        for m in mentions:
            username = m.get("author_username", "unknown")
            followers = m.get("author_followers", 0)
            text = m.get("text", "")
            if len(text) > 80:
                text = text[:77] + "..."

            flag = " [HIGH-PROFILE]" if followers >= HIGH_FOLLOWER_THRESHOLD else ""
            marker = "  *" if followers >= HIGH_FOLLOWER_THRESHOLD else "  "
            print(f"{marker}@{username} ({format_number(followers)} followers): \"{text}\"{flag}")
    else:
        print("  No new mentions.")

    # Profile section
    if profile:
        pm = profile.public_metrics
        followers = pm["followers_count"]
        following = pm["following_count"]

        # Follower delta
        delta_str = ""
        history = config.get("follower_history", [])
        if history:
            last = history[-1]
            diff = followers - last["followers"]
            if diff > 0:
                delta_str = f" (+{diff} since {last['date']})"
            elif diff < 0:
                delta_str = f" ({diff} since {last['date']})"

        print(f"\nPROFILE")
        print(f"  Followers: {format_number(followers)}{delta_str}")
        print(f"  Following: {format_number(following)}")

        # Track follower history
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        if not history or history[-1]["date"] != today:
            history.append({
                "date": today,
                "followers": followers,
                "following": following,
                "posts": pm["tweet_count"],
            })
            config["follower_history"] = history[-90:]
            save_config(config)

    # Footer
    budget = config.get("daily_budget", 0.10)
    remaining = max(0, budget - day_usage.get("est_cost", 0))
    print(f"\nBriefing cost: ${total_cost:.2f} | Today's total: ${day_usage['est_cost']:.3f} | Budget: ${remaining:.2f} remaining")
    budget_warning(config, suppress=suppress)


def main():
    parser = argparse.ArgumentParser(description="X briefing — morning summary")
    parser.add_argument("--hours", type=int, default=24, help="Lookback period in hours (default: 24)")
    parser.add_argument("--force", action="store_true", help="Override daily budget guard")
    parser.add_argument("--no-budget", action="store_true", help="Skip all budget checks and warnings")
    parser.add_argument("--dry-run", action="store_true", help="Show estimated cost without making API calls")
    args = parser.parse_args()
    cmd_briefing(args)


if __name__ == "__main__":
    main()
```

### scripts/x_common.py

```python
"""Shared utilities for x-twitter skill scripts."""

import json
from datetime import datetime, timezone
from pathlib import Path

import tweepy

# Paths
CONFIG_DIR = Path.home() / ".openclaw" / "skills-config" / "x-twitter"
CONFIG_PATH = CONFIG_DIR / "config.json"
DATA_DIR = CONFIG_DIR / "data"
USAGE_PATH = DATA_DIR / "usage.json"
SCRIPT_DIR = Path(__file__).resolve().parent

VERSION = "2.0.1"


def load_config() -> dict | None:
    if not CONFIG_PATH.exists():
        print(f"Error: No config found at {CONFIG_PATH}")
        print(f"Run: uv run {SCRIPT_DIR / 'x_setup.py'}")
        return None
    return json.loads(CONFIG_PATH.read_text())


def save_config(config: dict):
    CONFIG_PATH.write_text(json.dumps(config, indent=2))


def get_client(config: dict) -> tweepy.Client:
    return tweepy.Client(
        bearer_token=config.get("bearer_token"),
        consumer_key=config["api_key"],
        consumer_secret=config["api_secret"],
        access_token=config["access_token"],
        access_token_secret=config["access_secret"],
        wait_on_rate_limit=True,
    )


def track_usage(tweet_reads: int = 0, user_reads: int = 0, posts_created: int = 0) -> dict:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    usage = {}
    if USAGE_PATH.exists():
        usage = json.loads(USAGE_PATH.read_text())
    if today not in usage:
        usage[today] = {"tweet_reads": 0, "user_reads": 0, "posts_created": 0, "est_cost": 0.0}
    if "posts_created" not in usage[today]:
        usage[today]["posts_created"] = 0
    usage[today]["tweet_reads"] += tweet_reads
    usage[today]["user_reads"] += user_reads
    usage[today]["posts_created"] += posts_created
    usage[today]["est_cost"] = (usage[today]["tweet_reads"] * 0.005 +
                                 usage[today]["user_reads"] * 0.01)
    USAGE_PATH.write_text(json.dumps(usage, indent=2))
    return usage[today]


def budget_warning(config: dict, suppress: bool = False):
    """Print budget warning at 50%, 80%, 100% thresholds."""
    mode = config.get("budget_mode", "guarded")
    if suppress or mode == "unlimited":
        return
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    budget = config.get("daily_budget", 0.25)
    if not USAGE_PATH.exists() or budget <= 0:
        return
    usage = json.loads(USAGE_PATH.read_text())
    if today not in usage:
        return
    cost = usage[today].get("est_cost", 0.0)
    pct = cost / budget * 100
    if pct >= 100:
        print(f"[!] BUDGET EXCEEDED: ${cost:.3f} / ${budget:.2f} ({pct:.0f}%)")
    elif pct >= 80:
        print(f"[!] Budget warning: ${cost:.3f} / ${budget:.2f} ({pct:.0f}%) — approaching limit")
    elif pct >= 50:
        print(f"[i] Budget note: ${cost:.3f} / ${budget:.2f} ({pct:.0f}%) used today")


def check_budget(config: dict, force: bool = False) -> bool:
    """Check if daily budget is exceeded. Returns True if OK to proceed."""
    mode = config.get("budget_mode", "guarded")
    if force or mode in ("relaxed", "unlimited"):
        return True
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    if USAGE_PATH.exists():
        usage = json.loads(USAGE_PATH.read_text())
        if today in usage and usage[today]["est_cost"] >= config.get("daily_budget", 0.25):
            print(f"Daily budget exceeded (${usage[today]['est_cost']:.3f} / ${config['daily_budget']:.2f})")
            print("Use --force to override.")
            return False
    return True


def format_time(dt) -> str:
    """Format datetime to readable local time."""
    if isinstance(dt, str):
        dt = datetime.fromisoformat(dt.replace("Z", "+00:00"))
    local = dt.astimezone()
    return local.strftime("%Y-%m-%d %H:%M %Z")


def time_ago(dt) -> str:
    """Human-readable time ago."""
    if isinstance(dt, str):
        dt = datetime.fromisoformat(dt.replace("Z", "+00:00"))
    now = datetime.now(timezone.utc)
    diff = now - dt
    if diff.total_seconds() < 60:
        return f"{int(diff.total_seconds())}s ago"
    if diff.total_seconds() < 3600:
        return f"{int(diff.total_seconds() / 60)}m ago"
    if diff.total_seconds() < 86400:
        return f"{int(diff.total_seconds() / 3600)}h ago"
    return f"{diff.days}d ago"


def format_number(n: int) -> str:
    """Format large numbers for display (e.g., 12.3K, 1.5M)."""
    if n >= 1_000_000:
        return f"{n/1_000_000:.1f}M"
    if n >= 10_000:
        return f"{n/1_000:.1f}K"
    return f"{n:,}"


def handle_api_error(e: Exception) -> None:
    """Consistent error handling: 401, 402, 403, 429."""
    msg = str(e)
    if "401" in msg:
        print("Error: Invalid credentials (401). Re-run x_setup.py or check your API keys.")
    elif "402" in msg:
        print("Error: No API credits. Add credits at https://developer.x.com")
    elif "403" in msg:
        print("Error: Forbidden (403). Check your app permissions at developer.x.com")
    elif "429" in msg:
        print("Error: Rate limited (429). Wait 15 minutes and try again.")
    else:
        print(f"Error: {e}")
```

### scripts/x_mentions.py

```python
#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "tweepy>=4.14.0",
# ]
# ///
"""X (Twitter) mentions — who's replying to and talking about you."""

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import tweepy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from x_common import (
    DATA_DIR, USAGE_PATH, load_config, save_config, get_client,
    track_usage, budget_warning, check_budget,
    format_time, time_ago, format_number, handle_api_error,
)

MENTIONS_PATH = DATA_DIR / "mentions.json"

TWEET_FIELDS = [
    "created_at", "public_metrics", "text", "author_id",
    "conversation_id", "in_reply_to_user_id", "referenced_tweets",
]

USER_FIELDS = ["username", "name", "verified", "public_metrics"]


def load_store() -> dict:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if MENTIONS_PATH.exists():
        return json.loads(MENTIONS_PATH.read_text())
    return {}


def save_store(store: dict):
    MENTIONS_PATH.write_text(json.dumps(store, indent=2))


def cmd_recent(args):
    config = load_config()
    if not config:
        return

    force = args.force or args.no_budget
    suppress = args.no_budget

    if args.dry_run:
        cost = "$0.005" if not args.context else "$0.005-0.030"
        print(f"[DRY RUN] x_mentions.py recent")
        print(f"  Would cost: ~{cost} (1 tweet read{' + context lookups' if args.context else ''})")
        if args.context:
            print(f"  Tip: skip --context to save ~$0.025 — only adds parent tweet text")
        budget_warning(config, suppress=suppress)
        return

    if not check_budget(config, force):
        return

    store = load_store()
    client = get_client(config)
    user_id = config["user_id"]

    kwargs = {
        "id": user_id,
        "max_results": min(args.max, 100),
        "tweet_fields": TWEET_FIELDS,
        "expansions": ["author_id"],
        "user_fields": USER_FIELDS,
        "user_auth": True,
    }

    if args.hours:
        kwargs["start_time"] = datetime.now(timezone.utc) - timedelta(hours=args.hours)

    since_id = config.get("last_mention_id")
    if since_id and not args.hours and not args.no_cache:
        kwargs["since_id"] = since_id

    api_calls = 0
    try:
        resp = client.get_users_mentions(**kwargs)
        api_calls = 1
    except tweepy.errors.TweepyException as e:
        handle_api_error(e)
        return

    day_usage = track_usage(tweet_reads=api_calls)
    budget_warning(config, suppress=suppress)

    # Build author lookup from includes
    authors = {}
    if resp.includes and "users" in resp.includes:
        for user in resp.includes["users"]:
            authors[str(user.id)] = {
                "username": user.username,
                "name": user.name,
                "followers": user.public_metrics["followers_count"] if user.public_metrics else 0,
            }

    if not resp.data:
        if not args.no_cache and store:
            stored = sorted(store.values(), key=lambda t: t.get("created_at", ""), reverse=True)
            if args.hours:
                cutoff = (datetime.now(timezone.utc) - timedelta(hours=args.hours)).isoformat()
                stored = [t for t in stored if t.get("created_at", "") >= cutoff]
            stored = stored[:args.max]
            if stored:
                print(f"Your Mentions (from local store, {len(stored)})")
                print("=" * 50)
                for i, m in enumerate(stored, 1):
                    print_mention(m, i)
                print(f"---\n(Served from local store — 0 API calls)")
                print(f"Today's spend: ${day_usage['est_cost']:.3f}")
                return
        print("No new mentions found.")
        print(f"---\nEst. API cost: ~${api_calls * 0.005:.3f}")
        print(f"Today's spend: ${day_usage['est_cost']:.3f}")
        return

    # Store mentions
    mentions = []
    for tweet in resp.data:
        tid = str(tweet.id)
        author = authors.get(str(tweet.author_id), {})
        ref_type = "mention"
        if tweet.referenced_tweets:
            for ref in tweet.referenced_tweets:
                if ref.type == "replied_to":
                    ref_type = "reply"
                elif ref.type == "quoted":
                    ref_type = "quote"

        data = {
            "id": tid,
            "text": tweet.text,
            "created_at": tweet.created_at.isoformat() if tweet.created_at else None,
            "author_id": str(tweet.author_id),
            "author_username": author.get("username", "unknown"),
            "author_name": author.get("name", ""),
            "author_followers": author.get("followers", 0),
            "type": ref_type,
            "metrics": dict(tweet.public_metrics) if tweet.public_metrics else {},
            "stored_at": datetime.now(timezone.utc).isoformat(),
        }
        store[tid] = data
        mentions.append(data)

    save_store(store)

    # Update since_id
    if mentions:
        max_id = max(m["id"] for m in mentions)
        if not since_id or int(max_id) > int(since_id):
            config["last_mention_id"] = max_id
            save_config(config)

    # Context fetching (optional)
    context_calls = 0
    if args.context:
        context_limit = 5
        for m in mentions[:context_limit]:
            if m["type"] == "reply" and m.get("metrics", {}).get("reply_count", 0) >= 0:
                # Try to get the tweet being replied to
                try:
                    for ref in resp.data:
                        if str(ref.id) == m["id"] and ref.referenced_tweets:
                            parent_id = ref.referenced_tweets[0].id
                            parent_resp = client.get_tweet(
                                id=parent_id,
                                tweet_fields=["text", "author_id", "created_at"],
                                user_auth=True,
                            )
                            context_calls += 1
                            if parent_resp.data:
                                m["context_text"] = parent_resp.data.text
                            break
                except Exception:
                    pass
        if context_calls:
            track_usage(tweet_reads=context_calls)
            day_usage = json.loads(USAGE_PATH.read_text()).get(
                datetime.now(timezone.utc).strftime("%Y-%m-%d"), {})

    # Display
    header = "Your Mentions"
    if args.hours:
        header += f" (last {args.hours}h)"
    print(f"{header} ({len(mentions)})")
    print("=" * 50)

    type_counts = {"reply": 0, "quote": 0, "mention": 0}
    for i, m in enumerate(mentions, 1):
        print_mention(m, i)
        type_counts[m.get("type", "mention")] += 1

    total_calls = api_calls + context_calls
    total_cost = total_calls * 0.005
    print(f"---")
    print(f"Summary: {len(mentions)} mentions | {type_counts['reply']} replies, {type_counts['quote']} quotes, {type_counts['mention']} direct")
    if total_cost > 0.02:
        print(f"Est. API cost: ~${total_cost:.3f} ({total_calls} tweet reads) [$$$ EXPENSIVE]")
        print(f"  Tip: skip --context next time to reduce cost")
    else:
        print(f"Est. API cost: ~${total_cost:.3f} ({total_calls} tweet reads)")
    print(f"Today's spend: ${day_usage.get('est_cost', 0):.3f}")


def print_mention(m: dict, index: int):
    """Print a single mention."""
    author = f"@{m.get('author_username', 'unknown')}"
    followers = m.get("author_followers", 0)
    mtype = m.get("type", "mention")

    text = m["text"]
    if len(text) > 200:
        text = text[:197] + "..."

    type_label = {"reply": "replied to your post", "quote": "quoted your post", "mention": "mentioned you"}
    print(f"{index}. {author} {type_label.get(mtype, 'mentioned you')}:")
    print(f"   \"{text}\"")
    print(f"   Posted: {format_time(m['created_at'])} ({time_ago(m['created_at'])})")
    print(f"   Their followers: {format_number(followers)}")

    if "context_text" in m:
        ctx = m["context_text"]
        if len(ctx) > 100:
            ctx = ctx[:97] + "..."
        print(f"   In reply to: \"{ctx}\"")

    print(f"   https://x.com/{m.get('author_username', 'i')}/status/{m['id']}")
    print()


def main():
    parser = argparse.ArgumentParser(description="X mentions — replies & mentions")
    parser.add_argument("--force", action="store_true", help="Override daily budget guard")
    parser.add_argument("--no-budget", action="store_true", help="Skip all budget checks and warnings")
    parser.add_argument("--no-cache", action="store_true", help="Skip local store")
    parser.add_argument("--dry-run", action="store_true", help="Show estimated cost without making API calls")
    subparsers = parser.add_subparsers(dest="command", required=True)

    recent_p = subparsers.add_parser("recent", help="Recent mentions")
    recent_p.add_argument("--max", type=int, default=100, help="Max mentions (default: 100)")
    recent_p.add_argument("--hours", type=int, help="Only mentions from last N hours")
    recent_p.add_argument("--context", action="store_true", help="Fetch parent tweet for replies (costs extra)")

    args = parser.parse_args()
    if args.command == "recent":
        cmd_recent(args)


if __name__ == "__main__":
    main()
```

### scripts/x_read.py

```python
#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "tweepy>=4.14.0",
# ]
# ///
"""X (Twitter) read — fetch any tweet or thread by URL or ID."""

import argparse
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import tweepy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from x_common import (
    DATA_DIR, load_config, save_config, get_client,
    track_usage, budget_warning, check_budget,
    format_time, time_ago, format_number, handle_api_error,
)

TWEETS_PATH = DATA_DIR / "tweets.json"

TWEET_FIELDS = [
    "created_at", "public_metrics", "text", "conversation_id",
    "in_reply_to_user_id", "referenced_tweets", "author_id",
    "note_tweet",
]

USER_FIELDS = ["username", "name", "public_metrics"]

EXPANSIONS = [
    "author_id",
    "referenced_tweets.id",
    "referenced_tweets.id.author_id",
]


def parse_tweet_id(url_or_id: str) -> str | None:
    """Extract tweet ID from URL or bare ID."""
    # Bare numeric ID
    if url_or_id.strip().isdigit():
        return url_or_id.strip()
    # URL patterns: x.com/user/status/ID or twitter.com/user/status/ID
    match = re.search(r'(?:x\.com|twitter\.com)/\w+/status/(\d+)', url_or_id)
    if match:
        return match.group(1)
    return None


def load_store() -> dict:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if TWEETS_PATH.exists():
        return json.loads(TWEETS_PATH.read_text())
    return {}


def save_store(store: dict):
    TWEETS_PATH.write_text(json.dumps(store, indent=2))


def format_tweet_display(tweet_data: dict, authors: dict, indent: str = "") -> str:
    """Format a tweet for display with author info."""
    author_id = tweet_data.get("author_id", "")
    author = authors.get(author_id, {})
    handle = author.get("username", "unknown")
    created = tweet_data.get("created_at", "")

    lines = []
    # Header
    date_str = ""
    if created:
        try:
            dt = datetime.fromisoformat(created.replace("Z", "+00:00"))
            date_str = dt.strftime("%b %d, %Y")
        except (ValueError, TypeError):
            date_str = created
    lines.append(f"{indent}@{handle} · {date_str}")

    # Text — use note_tweet for long-form posts (>280 chars)
    note = tweet_data.get("note_tweet", {})
    text = note.get("text", "") if note else ""
    if not text:
        text = tweet_data.get("text", "")
    for text_line in text.split("\n"):
        lines.append(f"{indent}{text_line}")

    # Metrics
    pm = tweet_data.get("metrics", {})
    likes = pm.get("like_count", 0)
    retweets = pm.get("retweet_count", 0)
    replies = pm.get("reply_count", 0)
    impressions = pm.get("impression_count", 0)

    metrics_parts = []
    if likes:
        metrics_parts.append(f"♥ {format_number(likes)}")
    if retweets:
        metrics_parts.append(f"🔁 {format_number(retweets)}")
    if replies:
        metrics_parts.append(f"💬 {format_number(replies)}")
    if impressions:
        metrics_parts.append(f"📊 {format_number(impressions)} views")
    if metrics_parts:
        lines.append(f"{indent}{'  '.join(metrics_parts)}")

    # URL
    tweet_id = tweet_data.get("id", "")
    lines.append(f"{indent}https://x.com/{handle}/status/{tweet_id}")

    return "\n".join(lines)


def cmd_read(args):
    config = load_config()
    if not config:
        return

    force = args.force or args.no_budget
    suppress = args.no_budget

    tweet_id = parse_tweet_id(args.tweet)
    if not tweet_id:
        print(f"Error: Could not parse tweet ID from '{args.tweet}'")
        print("Expected: tweet URL (https://x.com/user/status/ID) or bare ID")
        return

    if args.dry_run:
        cost = "$0.005" if not args.thread else "$0.005-0.010"
        print(f"[DRY RUN] x_read.py {tweet_id}")
        if args.thread:
            print(f"  Would cost: ~{cost} (1-2 tweet reads for thread)")
        else:
            print(f"  Would cost: ~{cost} (1 tweet read)")
        budget_warning(config, suppress=suppress)
        return

    if not check_budget(config, force):
        return

    client = get_client(config)
    store = load_store()
    api_calls = 0

    # Fetch the target tweet
    try:
        resp = client.get_tweet(
            id=tweet_id,
            tweet_fields=TWEET_FIELDS,
            expansions=EXPANSIONS,
            user_fields=USER_FIELDS,
            user_auth=True,
        )
        api_calls += 1
    except tweepy.errors.TweepyException as e:
        handle_api_error(e)
        return

    if not resp.data:
        day_usage = track_usage(tweet_reads=api_calls)
        budget_warning(config, suppress=suppress)
        print(f"Tweet {tweet_id} not found.")
        print(f"\n---\nEst. API cost: ~${api_calls * 0.005:.3f}")
        print(f"Today's spend: ${day_usage['est_cost']:.3f}")
        return

    tweet = resp.data

    # Build author lookup from includes
    authors = {}
    if resp.includes and "users" in resp.includes:
        for user in resp.includes["users"]:
            authors[str(user.id)] = {
                "username": user.username,
                "name": user.name,
                "followers": user.public_metrics["followers_count"] if user.public_metrics else 0,
            }

    # Build referenced tweets lookup from includes
    ref_tweets = {}
    if resp.includes and "tweets" in resp.includes:
        for rt in resp.includes["tweets"]:
            rt_note = getattr(rt, "note_tweet", None)
            ref_tweets[str(rt.id)] = {
                "id": str(rt.id),
                "text": rt.text,
                "created_at": rt.created_at.isoformat() if rt.created_at else None,
                "author_id": str(rt.author_id) if rt.author_id else "",
                "metrics": dict(rt.public_metrics) if rt.public_metrics else {},
                **({"note_tweet": rt_note} if rt_note else {}),
            }

    # Store the tweet
    note_tweet = getattr(tweet, "note_tweet", None)
    tweet_data = {
        "id": str(tweet.id),
        "text": tweet.text,
        "created_at": tweet.created_at.isoformat() if tweet.created_at else None,
        "author_id": str(tweet.author_id) if tweet.author_id else "",
        "conversation_id": str(tweet.conversation_id) if tweet.conversation_id else None,
        "metrics": dict(tweet.public_metrics) if tweet.public_metrics else {},
        **({"note_tweet": note_tweet} if note_tweet else {}),
        "stored_at": datetime.now(timezone.utc).isoformat(),
    }
    store[str(tweet.id)] = tweet_data
    save_store(store)

    if args.thread:
        # Thread mode — fetch all tweets in the conversation
        thread_tweets = fetch_thread(client, tweet, tweet_data, authors, ref_tweets, store)
        api_calls += thread_tweets["api_calls"]

        day_usage = track_usage(tweet_reads=api_calls)
        budget_warning(config, suppress=suppress)

        print(f"Thread ({len(thread_tweets['tweets'])} posts)")
        print("=" * 50)
        for i, t in enumerate(thread_tweets["tweets"], 1):
            print(format_tweet_display(t, authors))
            if i < len(thread_tweets["tweets"]):
                print("  |")
        print(f"\n---\nEst. API cost: ~${api_calls * 0.005:.3f} ({api_calls} tweet reads)")
        print(f"Today's spend: ${day_usage['est_cost']:.3f}")
    else:
        day_usage = track_usage(tweet_reads=api_calls)
        budget_warning(config, suppress=suppress)

        # Single tweet display
        print(format_tweet_display(tweet_data, authors))

        # Show parent if this is a reply (from expansion, no extra cost)
        if tweet.referenced_tweets:
            for ref in tweet.referenced_tweets:
                ref_id = str(ref.id)
                if ref.type == "replied_to" and ref_id in ref_tweets:
                    parent = ref_tweets[ref_id]
                    parent_author = authors.get(parent.get("author_id", ""), {})
                    parent_handle = parent_author.get("username", "unknown")
                    parent_text = parent.get("text", "")
                    if len(parent_text) > 280:
                        parent_text = parent_text[:277] + "..."
                    print(f"\n↩️ Replying to @{parent_handle}: {parent_text}")
                elif ref.type == "quoted" and ref_id in ref_tweets:
                    quoted = ref_tweets[ref_id]
                    print(f"\n📎 Quoting:")
                    print(format_tweet_display(quoted, authors, indent="  "))

        print(f"\n---\nEst. API cost: ~${api_calls * 0.005:.3f} ({api_calls} tweet read)")
        print(f"Today's spend: ${day_usage['est_cost']:.3f}")


def fetch_thread(client, tweet, tweet_data, authors, ref_tweets, store) -> dict:
    """Fetch all tweets in a thread/conversation."""
    conv_id = str(tweet.conversation_id) if tweet.conversation_id else str(tweet.id)
    author_id = str(tweet.author_id) if tweet.author_id else ""
    author_info = authors.get(author_id, {})
    author_username = author_info.get("username", "")

    extra_calls = 0
    thread_tweets = [tweet_data]

    # Check if tweet is within 7 days (can use search)
    tweet_dt = tweet.created_at if tweet.created_at else None
    within_7_days = False
    if tweet_dt:
        within_7_days = (datetime.now(timezone.utc) - tweet_dt).days < 7

    if within_7_days and author_username:
        # Use search for recent threads — one call gets all parts
        try:
            query = f"conversation_id:{conv_id} from:{author_username}"
            search_resp = client.search_recent_tweets(
                query=query,
                tweet_fields=TWEET_FIELDS,
                expansions=EXPANSIONS,
                user_fields=USER_FIELDS,
                max_results=100,
            )
            extra_calls += 1

            # Add authors from search includes
            if search_resp.includes and "users" in search_resp.includes:
                for user in search_resp.includes["users"]:
                    authors[str(user.id)] = {
                        "username": user.username,
                        "name": user.name,
                        "followers": user.public_metrics["followers_count"] if user.public_metrics else 0,
                    }

            if search_resp.data:
                for t in search_resp.data:
                    tid = str(t.id)
                    if tid == str(tweet.id):
                        continue  # Skip the original tweet
                    t_data = {
                        "id": tid,
                        "text": t.text,
                        "created_at": t.created_at.isoformat() if t.created_at else None,
                        "author_id": str(t.author_id) if t.author_id else "",
                        "conversation_id": str(t.conversation_id) if t.conversation_id else None,
                        "metrics": dict(t.public_metrics) if t.public_metrics else {},
                        "stored_at": datetime.now(timezone.utc).isoformat(),
                    }
                    store[tid] = t_data
                    thread_tweets.append(t_data)

        except tweepy.errors.TweepyException as e:
            handle_api_error(e)

        # If the original tweet isn't the root, fetch the root too
        if str(tweet.id) != conv_id and conv_id not in {t["id"] for t in thread_tweets}:
            try:
                root_resp = client.get_tweet(
                    id=conv_id,
                    tweet_fields=TWEET_FIELDS,
                    expansions=EXPANSIONS,
                    user_fields=USER_FIELDS,
                    user_auth=True,
                )
                extra_calls += 1
                if root_resp.data:
                    if root_resp.includes and "users" in root_resp.includes:
                        for user in root_resp.includes["users"]:
                            authors[str(user.id)] = {
                                "username": user.username,
                                "name": user.name,
                                "followers": user.public_metrics["followers_count"] if user.public_metrics else 0,
                            }
                    root_data = {
                        "id": str(root_resp.data.id),
                        "text": root_resp.data.text,
                        "created_at": root_resp.data.created_at.isoformat() if root_resp.data.created_at else None,
                        "author_id": str(root_resp.data.author_id) if root_resp.data.author_id else "",
                        "conversation_id": conv_id,
                        "metrics": dict(root_resp.data.public_metrics) if root_resp.data.public_metrics else {},
                        "stored_at": datetime.now(timezone.utc).isoformat(),
                    }
                    store[conv_id] = root_data
                    thread_tweets.append(root_data)
            except tweepy.errors.TweepyException:
                pass
    else:
        # Older thread — follow referenced_tweets chain upward, batch fetch
        chain_ids = set()
        # Collect IDs from referenced tweets
        if tweet.referenced_tweets:
            for ref in tweet.referenced_tweets:
                if ref.type == "replied_to":
                    chain_ids.add(str(ref.id))
        # Add any referenced tweets we already have
        for ref_id, ref_data in ref_tweets.items():
            chain_ids.add(ref_id)
            if ref_id not in {t["id"] for t in thread_tweets}:
                thread_tweets.append(ref_data)

        # Batch fetch any chain IDs we don't have yet
        missing_ids = [cid for cid in chain_ids if cid not in {t["id"] for t in thread_tweets}]
        if missing_ids:
            # Batch up to 100 IDs per call
            for batch_start in range(0, len(missing_ids), 100):
                batch = missing_ids[batch_start:batch_start + 100]
                try:
                    batch_resp = client.get_tweets(
                        ids=batch,
                        tweet_fields=TWEET_FIELDS,
                        expansions=EXPANSIONS,
                        user_fields=USER_FIELDS,
                        user_auth=True,
                    )
                    extra_calls += 1
                    if batch_resp.includes and "users" in batch_resp.includes:
                        for user in batch_resp.includes["users"]:
                            authors[str(user.id)] = {
                                "username": user.username,
                                "name": user.name,
                                "followers": user.public_metrics["followers_count"] if user.public_metrics else 0,
                            }
                    if batch_resp.data:
                        for t in batch_resp.data:
                            t_data = {
                                "id": str(t.id),
                                "text": t.text,
                                "created_at": t.created_at.isoformat() if t.created_at else None,
                                "author_id": str(t.author_id) if t.author_id else "",
                                "metrics": dict(t.public_metrics) if t.public_metrics else {},
                                "stored_at": datetime.now(timezone.utc).isoformat(),
                            }
                            store[str(t.id)] = t_data
                            thread_tweets.append(t_data)
                except tweepy.errors.TweepyException as e:
                    handle_api_error(e)

    save_store(store)

    # Sort by created_at ascending for reading order
    thread_tweets.sort(key=lambda t: t.get("created_at", "") or "")

    return {"tweets": thread_tweets, "api_calls": extra_calls}


def main():
    parser = argparse.ArgumentParser(description="X read — fetch any tweet or thread")
    parser.add_argument("tweet", help="Tweet URL or ID")
    parser.add_argument("--thread", action="store_true", help="Fetch full thread/conversation")
    parser.add_argument("--force", action="store_true", help="Override daily budget guard")
    parser.add_argument("--no-budget", action="store_true", help="Skip all budget checks and warnings")
    parser.add_argument("--dry-run", action="store_true", help="Show estimated cost without making API calls")
    args = parser.parse_args()
    cmd_read(args)


if __name__ == "__main__":
    main()
```

### scripts/x_setup.py

```python
#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "tweepy>=4.14.0",
# ]
# ///
"""X (Twitter) skill setup — credential import, validation, and budget config."""

import argparse
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import tweepy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from x_common import CONFIG_DIR, CONFIG_PATH, DATA_DIR, USAGE_PATH, VERSION

ENV_PATH = Path.home() / ".openclaw" / ".env"

BUDGET_TIERS = {
    "lite": {"daily_budget": 0.03, "desc": "Morning brief only, ~$0.50/mo"},
    "standard": {"daily_budget": 0.10, "desc": "Brief + a few checks/day, ~$1.50/mo"},
    "intense": {"daily_budget": 0.25, "desc": "Frequent checks, hourly monitoring, ~$5/mo"},
}

BUDGET_MODES = {
    "guarded": "Warn at 50/80/100%, block at limit (default)",
    "relaxed": "Warn at 50/80/100%, never block",
    "unlimited": "No warnings, no blocks",
}


def load_env(path: Path) -> dict[str, str]:
    """Parse a simple KEY=VALUE .env file."""
    env = {}
    if not path.exists():
        return env
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" in line:
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip("'\"")
    return env


def validate_credentials(api_key: str, api_secret: str, access_token: str,
                         access_secret: str, bearer_token: str) -> dict | None:
    """Validate credentials by calling get_me(). Returns user data or None."""
    try:
        client = tweepy.Client(
            bearer_token=bearer_token,
            consumer_key=api_key,
            consumer_secret=api_secret,
            access_token=access_token,
            access_token_secret=access_secret,
            wait_on_rate_limit=True,
        )
        resp = client.get_me(user_fields=["public_metrics", "created_at", "description"])
        if resp.data:
            return {
                "user_id": str(resp.data.id),
                "username": resp.data.username,
                "name": resp.data.name,
                "followers": resp.data.public_metrics["followers_count"],
                "tweets": resp.data.public_metrics["tweet_count"],
            }
    except tweepy.errors.Unauthorized:
        print("Error: Invalid credentials (401 Unauthorized)")
    except tweepy.errors.Forbidden as e:
        print(f"Error: Access forbidden — {e}")
    except Exception as e:
        print(f"Error: {e}")
    return None


def cmd_setup(args):
    """Interactive setup flow."""
    if CONFIG_PATH.exists() and not args.reconfig:
        config = json.loads(CONFIG_PATH.read_text())
        print(f"Already configured for @{config.get('handle', '?')}")
        print(f"Run with --reconfig to reconfigure, or --check to validate.")
        return

    # Try to import from .env
    env = load_env(ENV_PATH)
    if all(k in env for k in ["X_API_KEY", "X_API_SECRET", "X_ACCESS_TOKEN", "X_ACCESS_SECRET"]):
        print(f"Found X API credentials in {ENV_PATH}")
        api_key = env["X_API_KEY"]
        api_secret = env["X_API_SECRET"]
        access_token = env["X_ACCESS_TOKEN"]
        access_secret = env["X_ACCESS_SECRET"]
        bearer_token = env.get("X_BEARER_TOKEN", "")
    else:
        print("No .env credentials found. Enter your X API keys:")
        print("(Get them at https://developer.x.com)")
        print()
        api_key = input("API Key (Consumer Key): ").strip()
        api_secret = input("API Secret (Consumer Secret): ").strip()
        access_token = input("Access Token: ").strip()
        access_secret = input("Access Token Secret: ").strip()
        bearer_token = input("Bearer Token (optional, press Enter to skip): ").strip()

    # Get handle
    handle = args.handle
    if not handle:
        handle = input("Your X handle (without @): ").strip().lstrip("@")

    print("\nValidating credentials...")
    user = validate_credentials(api_key, api_secret, access_token, access_secret, bearer_token)
    if not user:
        print("Setup failed. Check your credentials and try again.")
        sys.exit(1)

    print(f"Authenticated as @{user['username']} ({user['name']})")
    print(f"  Followers: {user['followers']:,}")
    print(f"  Tweets: {user['tweets']:,}")

    if handle and handle.lower() != user["username"].lower():
        print(f"\nWarning: You entered @{handle} but authenticated as @{user['username']}")
        handle = user["username"]

    # Budget tier
    tier = args.tier or "standard"
    if not args.tier and not args.reconfig:
        print("\nBudget tier (controls daily API spend limit):")
        for name, info in BUDGET_TIERS.items():
            marker = " (default)" if name == "standard" else ""
            print(f"  {name}: {info['desc']}{marker}")
        tier_input = input("Choose tier [standard]: ").strip().lower()
        if tier_input in BUDGET_TIERS:
            tier = tier_input

    budget = BUDGET_TIERS[tier]

    # Save config
    config = {
        "handle": user["username"],
        "user_id": user["user_id"],
        "api_key": api_key,
        "api_secret": api_secret,
        "access_token": access_token,
        "access_secret": access_secret,
        "bearer_token": bearer_token,
        "tier": tier,
        "daily_budget": budget["daily_budget"],
        "budget_mode": "guarded",
        "setup_at": datetime.now(timezone.utc).isoformat(),
        "last_timeline_id": None,
        "last_mention_id": None,
        "follower_history": [],
    }

    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    CONFIG_PATH.write_text(json.dumps(config, indent=2))
    os.chmod(CONFIG_PATH, 0o600)

    print(f"\nSetup complete!")
    print(f"  Config: {CONFIG_PATH}")
    print(f"  Tier: {tier} (${budget['daily_budget']}/day cap)")
    print(f"  Handle: @{user['username']}")

    # First-run sizing info
    if user["tweets"] > 100:
        est_cost = (user["tweets"] / 100) * 0.005
        print(f"\n  Note: You have {user['tweets']:,} tweets.")
        print(f"  Pulling all would cost ~${est_cost:.2f}.")
        print(f"  The skill pulls incrementally (newest first), so daily use is ~$0.02/day.")


def cmd_spend_report(args):
    """Show weekly spend summary."""
    if not CONFIG_PATH.exists():
        print(f"No config found. Run setup first.")
        sys.exit(1)

    config = json.loads(CONFIG_PATH.read_text())
    usage = {}
    if USAGE_PATH.exists():
        usage = json.loads(USAGE_PATH.read_text())
    if not usage:
        print("No usage data yet. Make some API calls first.")
        return

    today = datetime.now(timezone.utc)
    daily_budget = config.get("daily_budget", 0.10)
    mode = config.get("budget_mode", "guarded")

    # Determine period
    days = args.days if args.days else 7
    print(f"Spend Report — last {days} days")
    print("=" * 45)

    total_cost = 0.0
    total_tweet_reads = 0
    total_user_reads = 0
    total_posts_created = 0
    day_count = 0

    for i in range(days):
        day = (today - timedelta(days=i)).strftime("%Y-%m-%d")
        if day in usage:
            d = usage[day]
            cost = d.get("est_cost", 0.0)
            tr = d.get("tweet_reads", 0)
            ur = d.get("user_reads", 0)
            pc = d.get("posts_created", 0)
            total_cost += cost
            total_tweet_reads += tr
            total_user_reads += ur
            total_posts_created += pc
            day_count += 1
            pct = (cost / daily_budget * 100) if daily_budget > 0 else 0
            bar = "#" * min(int(pct / 5), 20)
            print(f"  {day}: ${cost:.3f} / ${daily_budget:.2f} ({pct:.0f}%) {bar}")
        else:
            print(f"  {day}: $0.000 / ${daily_budget:.2f} (0%)")

    print()
    print(f"Total:     ${total_cost:.3f}")
    print(f"Daily avg: ${total_cost / max(day_count, 1):.3f}")
    budget_total = daily_budget * days
    print(f"Budget:    ${budget_total:.2f} ({days}d x ${daily_budget:.2f})")
    pct_used = (total_cost / budget_total * 100) if budget_total > 0 else 0
    print(f"Used:      {pct_used:.1f}% of budget")
    print(f"API calls: {total_tweet_reads} tweet reads, {total_user_reads} user reads, {total_posts_created} posts created")
    print(f"Budget mode: {mode}")

    # Monthly projection
    if day_count > 0:
        monthly = (total_cost / day_count) * 30
        print(f"\nProjected monthly: ~${monthly:.2f}")


def cmd_budget_mode(args):
    """Set budget mode."""
    if not CONFIG_PATH.exists():
        print(f"No config found. Run setup first.")
        sys.exit(1)

    config = json.loads(CONFIG_PATH.read_text())
    old_mode = config.get("budget_mode", "guarded")
    new_mode = args.mode

    config["budget_mode"] = new_mode
    CONFIG_PATH.write_text(json.dumps(config, indent=2))

    print(f"Budget mode: {old_mode} -> {new_mode}")
    print(f"  {BUDGET_MODES[new_mode]}")


def cmd_check(args):
    """Validate existing credentials."""
    if not CONFIG_PATH.exists():
        print(f"No config found at {CONFIG_PATH}")
        print("Run: uv run x_setup.py")
        sys.exit(1)

    config = json.loads(CONFIG_PATH.read_text())
    print(f"Config: {CONFIG_PATH}")
    print(f"Handle: @{config.get('handle', '?')}")
    print(f"Tier: {config.get('tier', '?')} (${config.get('daily_budget', '?')}/day)")
    print(f"Budget mode: {config.get('budget_mode', 'guarded')}")
    print(f"Setup: {config.get('setup_at', '?')}")
    print()

    print("Validating credentials...")
    user = validate_credentials(
        config["api_key"], config["api_secret"],
        config["access_token"], config["access_secret"],
        config.get("bearer_token", ""),
    )
    if user:
        print(f"Credentials valid. @{user['username']} — {user['followers']:,} followers, {user['tweets']:,} tweets")
    else:
        print("Credentials INVALID. Re-run setup or check your API keys.")
        sys.exit(1)


def cmd_show(args):
    """Show config with secrets redacted."""
    if not CONFIG_PATH.exists():
        print(f"No config found at {CONFIG_PATH}")
        sys.exit(1)

    config = json.loads(CONFIG_PATH.read_text())
    redacted = config.copy()
    for key in ["api_key", "api_secret", "access_token", "access_secret", "bearer_token"]:
        val = redacted.get(key, "")
        if val:
            redacted[key] = val[:8] + "..." + val[-4:] if len(val) > 12 else "****"

    print(json.dumps(redacted, indent=2))


def main():
    parser = argparse.ArgumentParser(description="X (Twitter) skill setup")
    parser.add_argument("--check", action="store_true", help="Validate existing credentials")
    parser.add_argument("--show", action="store_true", help="Show config (secrets redacted)")
    parser.add_argument("--reconfig", action="store_true", help="Reconfigure existing setup")
    parser.add_argument("--handle", help="X handle (without @)")
    parser.add_argument("--tier", choices=["lite", "standard", "intense"], help="Budget tier")
    parser.add_argument("--spend-report", action="store_true", help="Show spend summary")
    parser.add_argument("--days", type=int, default=7, help="Days for spend report (default: 7)")
    parser.add_argument("--budget-mode", dest="budget_mode",
                        choices=["guarded", "relaxed", "unlimited"],
                        help="Set budget enforcement mode")
    parser.add_argument("--version", action="store_true", help="Print version")
    args = parser.parse_args()

    if args.version:
        print(f"x-twitter v{VERSION}")
    elif args.spend_report:
        cmd_spend_report(args)
    elif args.budget_mode:
        # Create a simple namespace for cmd_budget_mode
        class ModeArgs:
            mode = args.budget_mode
        cmd_budget_mode(ModeArgs())
    elif args.check:
        cmd_check(args)
    elif args.show:
        cmd_show(args)
    else:
        cmd_setup(args)


if __name__ == "__main__":
    main()
```

### scripts/x_timeline.py

```python
#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "tweepy>=4.14.0",
# ]
# ///
"""X (Twitter) timeline — your posts, engagement metrics, and accountability checks."""

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import tweepy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from x_common import (
    DATA_DIR, load_config, save_config, get_client,
    track_usage, budget_warning, check_budget,
    format_time, time_ago, handle_api_error,
)

TWEETS_PATH = DATA_DIR / "tweets.json"

TWEET_FIELDS = [
    "created_at", "public_metrics", "text", "conversation_id",
    "in_reply_to_user_id", "referenced_tweets",
]


def load_store() -> dict:
    """Load persistent tweet store."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if TWEETS_PATH.exists():
        return json.loads(TWEETS_PATH.read_text())
    return {}


def save_store(store: dict):
    TWEETS_PATH.write_text(json.dumps(store, indent=2))


def format_tweet(tweet_data: dict, index: int, handle: str) -> str:
    """Format a single tweet for display."""
    text = tweet_data["text"]
    if len(text) > 200:
        text = text[:197] + "..."

    pm = tweet_data.get("metrics", {})
    impressions = pm.get("impression_count", 0)
    likes = pm.get("like_count", 0)
    retweets = pm.get("retweet_count", 0)
    replies = pm.get("reply_count", 0)
    quotes = pm.get("quote_count", 0)
    bookmarks = pm.get("bookmark_count", 0)

    engagement = likes + retweets + replies + quotes
    rate = f"{(engagement / impressions * 100):.1f}%" if impressions > 0 else "N/A"

    lines = [f"{index}. {text}"]
    lines.append(f"   Posted: {format_time(tweet_data['created_at'])} ({time_ago(tweet_data['created_at'])})")
    lines.append(f"   Impressions: {impressions:,} | Likes: {likes:,} | RTs: {retweets:,} | Replies: {replies:,} | Quotes: {quotes:,} | Bookmarks: {bookmarks:,}")
    lines.append(f"   Engagement rate: {rate}")
    lines.append(f"   https://x.com/{handle}/status/{tweet_data['id']}")
    return "\n".join(lines)


def store_tweets(tweets, store: dict) -> list[dict]:
    """Store tweets and return as list of dicts."""
    results = []
    for tweet in tweets:
        tid = str(tweet.id)
        data = {
            "id": tid,
            "text": tweet.text,
            "created_at": tweet.created_at.isoformat() if tweet.created_at else None,
            "metrics": dict(tweet.public_metrics) if tweet.public_metrics else {},
            "stored_at": datetime.now(timezone.utc).isoformat(),
        }
        store[tid] = data
        results.append(data)
    return results


def cmd_recent(args):
    config = load_config()
    if not config:
        return

    force = args.force or args.no_budget
    suppress = args.no_budget

    if args.dry_run:
        print("[DRY RUN] x_timeline.py recent")
        print(f"  Would cost: ~$0.005 (1 tweet read)")
        print(f"  Cheaper alternative: 'top' reads from local cache for free")
        budget_warning(config, suppress=suppress)
        return

    if not check_budget(config, force):
        return

    store = load_store()
    client = get_client(config)
    user_id = config["user_id"]
    handle = config["handle"]

    kwargs = {
        "id": user_id,
        "max_results": min(args.max, 100),
        "tweet_fields": TWEET_FIELDS,
        "exclude": ["retweets"],
        "user_auth": True,
    }

    if args.hours:
        kwargs["start_time"] = datetime.now(timezone.utc) - timedelta(hours=args.hours)

    since_id = config.get("last_timeline_id")
    if since_id and not args.hours and not args.no_cache:
        kwargs["since_id"] = since_id

    api_calls = 0
    try:
        resp = client.get_users_tweets(**kwargs)
        api_calls = 1
    except tweepy.errors.TweepyException as e:
        handle_api_error(e)
        return

    day_usage = track_usage(tweet_reads=api_calls)
    budget_warning(config, suppress=suppress)

    if not resp.data:
        # Show from store if available
        if not args.no_cache and store:
            stored = sorted(store.values(), key=lambda t: t.get("created_at", ""), reverse=True)
            if args.hours:
                cutoff = (datetime.now(timezone.utc) - timedelta(hours=args.hours)).isoformat()
                stored = [t for t in stored if t.get("created_at", "") >= cutoff]
            stored = stored[:args.max]
            if stored:
                print(f"Your Recent Posts (from local store, {len(stored)} posts)")
                print("=" * 50)
                for i, t in enumerate(stored, 1):
                    print(format_tweet(t, i, handle))
                    print()
                print(f"---\n(Served from local store — 0 API calls)")
                print(f"Today's spend: ${day_usage['est_cost']:.3f}")
                return
        print("No new posts found.")
        print(f"---\nEst. API cost: ~${api_calls * 0.005:.3f} ({api_calls} tweet read)")
        print(f"Today's spend: ${day_usage['est_cost']:.3f}")
        return

    new_tweets = store_tweets(resp.data, store)
    save_store(store)

    # Update since_id
    if new_tweets:
        max_id = max(t["id"] for t in new_tweets)
        if not since_id or int(max_id) > int(since_id):
            config["last_timeline_id"] = max_id
            save_config(config)

    header = "Your Recent Posts"
    if args.hours:
        header += f" (last {args.hours}h)"
    print(f"{header} ({len(new_tweets)} posts)")
    print("=" * 50)

    total_impressions = 0
    total_engagement = 0

    for i, t in enumerate(new_tweets, 1):
        print(format_tweet(t, i, handle))
        print()
        pm = t.get("metrics", {})
        total_impressions += pm.get("impression_count", 0)
        total_engagement += (pm.get("like_count", 0) + pm.get("retweet_count", 0) +
                            pm.get("reply_count", 0) + pm.get("quote_count", 0))

    rate = f"{(total_engagement / total_impressions * 100):.1f}%" if total_impressions > 0 else "N/A"
    print(f"---")
    print(f"Summary: {len(new_tweets)} posts | {total_impressions:,} impressions | {total_engagement:,} engagements | {rate} rate")
    print(f"Est. API cost: ~${api_calls * 0.005:.3f} ({api_calls} tweet read)")
    print(f"Today's spend: ${day_usage['est_cost']:.3f}")


def cmd_top(args):
    """Show top posts by engagement from local store."""
    config = load_config()
    if not config:
        return

    store = load_store()
    handle = config["handle"]

    if not store:
        print("No posts in local store yet. Run 'recent' first to fetch posts.")
        return

    tweets = list(store.values())

    if args.days:
        cutoff = (datetime.now(timezone.utc) - timedelta(days=args.days)).isoformat()
        tweets = [t for t in tweets if t.get("created_at", "") >= cutoff]

    # Sort by total engagement
    def engagement(t):
        pm = t.get("metrics", {})
        return (pm.get("like_count", 0) + pm.get("retweet_count", 0) +
                pm.get("reply_count", 0) + pm.get("quote_count", 0))

    tweets.sort(key=engagement, reverse=True)
    tweets = tweets[:args.max]

    header = "Top Posts by Engagement"
    if args.days:
        header += f" (last {args.days} days)"
    print(f"{header} ({len(tweets)} posts)")
    print("=" * 50)

    for i, t in enumerate(tweets, 1):
        print(format_tweet(t, i, handle))
        print()

    print("---")
    print("(Served from local store — 0 API calls)")


def cmd_refresh(args):
    """Re-fetch metrics for a specific tweet."""
    config = load_config()
    if not config:
        return

    force = args.force or args.no_budget
    suppress = args.no_budget

    if args.dry_run:
        print(f"[DRY RUN] x_timeline.py refresh {args.tweet_id}")
        print(f"  Would cost: ~$0.005 (1 tweet read)")
        budget_warning(config, suppress=suppress)
        return

    if not check_budget(config, force):
        return

    client = get_client(config)
    handle = config["handle"]
    store = load_store()

    try:
        resp = client.get_tweet(
            id=args.tweet_id,
            tweet_fields=TWEET_FIELDS,
            user_auth=True,
        )
    except tweepy.errors.TweepyException as e:
        handle_api_error(e)
        return

    day_usage = track_usage(tweet_reads=1)
    budget_warning(config, suppress=suppress)

    if not resp.data:
        print(f"Tweet {args.tweet_id} not found.")
        return

    tweet = resp.data
    data = {
        "id": str(tweet.id),
        "text": tweet.text,
        "created_at": tweet.created_at.isoformat() if tweet.created_at else None,
        "metrics": dict(tweet.public_metrics) if tweet.public_metrics else {},
        "stored_at": datetime.now(timezone.utc).isoformat(),
    }
    store[str(tweet.id)] = data
    save_store(store)

    print("Refreshed Metrics")
    print("=" * 50)
    print(format_tweet(data, 1, handle))
    print(f"\n---\nEst. API cost: ~$0.005 (1 tweet read)")
    print(f"Today's spend: ${day_usage['est_cost']:.3f}")


def cmd_activity(args):
    """Accountability check — how active have you been on X?"""
    config = load_config()
    if not config:
        return

    force = args.force or args.no_budget
    suppress = args.no_budget

    if args.dry_run:
        print("[DRY RUN] x_timeline.py activity")
        print(f"  Would cost: ~$0.005 (1 tweet read)")
        budget_warning(config, suppress=suppress)
        return

    if not check_budget(config, force):
        return

    client = get_client(config)
    user_id = config["user_id"]
    handle = config["handle"]
    store = load_store()

    # Fetch recent tweets (last few hours)
    now = datetime.now(timezone.utc)
    try:
        resp = client.get_users_tweets(
            id=user_id,
            max_results=20,
            tweet_fields=TWEET_FIELDS,
            exclude=["retweets"],
            start_time=now - timedelta(hours=24),
            user_auth=True,
        )
    except tweepy.errors.TweepyException as e:
        handle_api_error(e)
        return

    day_usage = track_usage(tweet_reads=1)
    budget_warning(config, suppress=suppress)

    if not resp.data:
        print("Activity Check")
        print("=" * 40)
        print("No posts in the last 24 hours. You've been quiet.")
        print(f"\n---\nEst. API cost: ~$0.005 (1 tweet read)")
        print(f"Today's spend: ${day_usage['est_cost']:.3f}")
        return

    # Store them
    new_tweets = store_tweets(resp.data, store)
    save_store(store)

    # Analyze activity
    posts_24h = len(new_tweets)
    posts_1h = sum(1 for t in new_tweets
                   if datetime.fromisoformat(t["created_at"]) > now - timedelta(hours=1))
    posts_today = sum(1 for t in new_tweets
                      if datetime.fromisoformat(t["created_at"]).date() == now.date())

    latest = max(new_tweets, key=lambda t: t["created_at"])
    latest_dt = datetime.fromisoformat(latest["created_at"])
    latest_text = latest["text"]
    if len(latest_text) > 80:
        latest_text = latest_text[:77] + "..."

    print("Activity Check")
    print("=" * 40)
    print(f"Last post: {time_ago(latest_dt)} — \"{latest_text}\"")
    print(f"Posts today: {posts_today}")
    print(f"Posts this hour: {posts_1h}")
    print(f"Posts last 24h: {posts_24h}")

    # Nudge thresholds
    minutes_since = (now - latest_dt).total_seconds() / 60
    if minutes_since < 10:
        print(f"\n** You posted {int(minutes_since)} minutes ago. Back to work? **")
    elif posts_1h >= 3:
        print(f"\n** {posts_1h} posts in the last hour. That's a lot of X time. **")
    elif posts_today >= 10:
        print(f"\n** {posts_today} posts today. Heavy X day. **")
    else:
        print(f"\n(Looks manageable.)")

    print(f"\n---\nEst. API cost: ~$0.005 (1 tweet read)")
    print(f"Today's spend: ${day_usage['est_cost']:.3f}")


def main():
    parser = argparse.ArgumentParser(description="X timeline — posts & engagement")
    parser.add_argument("--force", action="store_true", help="Override daily budget guard")
    parser.add_argument("--no-budget", action="store_true", help="Skip all budget checks and warnings")
    parser.add_argument("--no-cache", action="store_true", help="Skip local store, always hit API")
    parser.add_argument("--dry-run", action="store_true", help="Show estimated cost without making API calls")
    subparsers = parser.add_subparsers(dest="command", required=True)

    recent_p = subparsers.add_parser("recent", help="Your recent posts with engagement")
    recent_p.add_argument("--max", type=int, default=100, help="Max posts to show (default: 100)")
    recent_p.add_argument("--hours", type=int, help="Only posts from last N hours")

    top_p = subparsers.add_parser("top", help="Top posts by engagement (from local store)")
    top_p.add_argument("--days", type=int, default=7, help="Look back N days (default: 7)")
    top_p.add_argument("--max", type=int, default=100, help="Max posts (default: 100)")

    refresh_p = subparsers.add_parser("refresh", help="Re-fetch metrics for a specific tweet")
    refresh_p.add_argument("tweet_id", help="Tweet ID to refresh")

    subparsers.add_parser("activity", help="Accountability check — how active are you?")

    args = parser.parse_args()
    if args.command == "recent":
        cmd_recent(args)
    elif args.command == "top":
        cmd_top(args)
    elif args.command == "refresh":
        cmd_refresh(args)
    elif args.command == "activity":
        cmd_activity(args)


if __name__ == "__main__":
    main()
```

### scripts/x_user.py

```python
#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "tweepy>=4.14.0",
# ]
# ///
"""X (Twitter) user profile info and follower tracking."""

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import tweepy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from x_common import (
    load_config, save_config, get_client,
    track_usage, budget_warning, check_budget,
    format_number, handle_api_error,
)

USER_FIELDS = [
    "created_at", "description", "location", "public_metrics",
    "profile_image_url", "url", "verified", "verified_type",
]


def cmd_me(args):
    config = load_config()
    if not config:
        return

    force = args.force or args.no_budget
    suppress = args.no_budget

    if args.dry_run:
        print("[DRY RUN] x_user.py me")
        print(f"  Would cost: ~$0.010 (1 user read)")
        budget_warning(config, suppress=suppress)
        return

    if not check_budget(config, force):
        return

    client = get_client(config)
    try:
        resp = client.get_me(user_fields=USER_FIELDS, user_auth=True)
    except tweepy.errors.TweepyException as e:
        handle_api_error(e)
        return

    day_usage = track_usage(user_reads=1)
    budget_warning(config, suppress=suppress)

    if not resp.data:
        print("Error: Could not retrieve profile.")
        return

    u = resp.data
    pm = u.public_metrics

    print(f"Profile: {u.name} (@{u.username})")
    print("=" * 40)
    if u.description:
        print(f"Bio: {u.description}")
    if u.location:
        print(f"Location: {u.location}")
    if u.created_at:
        print(f"Joined: {u.created_at.strftime('%B %Y')}")
    if u.url:
        print(f"URL: {u.url}")
    print()

    followers = pm["followers_count"]
    following = pm["following_count"]
    tweets = pm["tweet_count"]
    listed = pm["listed_count"]

    # Follower delta tracking
    delta_str = ""
    history = config.get("follower_history", [])
    if history:
        last = history[-1]
        diff = followers - last["followers"]
        if diff > 0:
            delta_str = f"  (+{diff} since {last['date']})"
        elif diff < 0:
            delta_str = f"  ({diff} since {last['date']})"

    print(f"Followers:  {format_number(followers)}{delta_str}")
    print(f"Following:  {format_number(following)}")
    print(f"Posts:      {format_number(tweets)}")
    print(f"Listed:     {format_number(listed)}")
    print()
    print(f"https://x.com/{u.username}")

    # Track follower history if --track
    if args.track:
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        # Don't duplicate same-day entries
        if not history or history[-1]["date"] != today:
            history.append({
                "date": today,
                "followers": followers,
                "following": following,
                "posts": tweets,
            })
            # Keep last 90 entries
            config["follower_history"] = history[-90:]
            save_config(config)
            print("\n(Follower history updated)")

    print(f"\n---\nEst. API cost: ~$0.010 (1 user read)")
    print(f"Today's spend: ${day_usage['est_cost']:.3f}")


def cmd_lookup(args):
    config = load_config()
    if not config:
        return

    force = args.force or args.no_budget
    suppress = args.no_budget

    if args.dry_run:
        print(f"[DRY RUN] x_user.py lookup {args.username}")
        print(f"  Would cost: ~$0.010 (1 user read)")
        budget_warning(config, suppress=suppress)
        return

    if not check_budget(config, force):
        return

    client = get_client(config)
    username = args.username.lstrip("@")

    try:
        resp = client.get_user(username=username, user_fields=USER_FIELDS)
    except tweepy.errors.TweepyException as e:
        handle_api_error(e)
        return

    day_usage = track_usage(user_reads=1)
    budget_warning(config, suppress=suppress)

    if not resp.data:
        print(f"Error: User @{username} not found.")
        return

    u = resp.data
    pm = u.public_metrics

    print(f"Profile: {u.name} (@{u.username})")
    print("=" * 40)
    if u.description:
        print(f"Bio: {u.description}")
    if u.location:
        print(f"Location: {u.location}")
    if u.created_at:
        print(f"Joined: {u.created_at.strftime('%B %Y')}")
    if u.url:
        print(f"URL: {u.url}")
    print()
    print(f"Followers:  {format_number(pm['followers_count'])}")
    print(f"Following:  {format_number(pm['following_count'])}")
    print(f"Posts:      {format_number(pm['tweet_count'])}")
    print(f"Listed:     {format_number(pm['listed_count'])}")
    print()
    print(f"https://x.com/{u.username}")
    print(f"\n---\nEst. API cost: ~$0.010 (1 user read)")
    print(f"Today's spend: ${day_usage['est_cost']:.3f}")


def main():
    parser = argparse.ArgumentParser(description="X user profile info")
    parser.add_argument("--force", action="store_true", help="Override daily budget guard")
    parser.add_argument("--no-budget", action="store_true", help="Skip all budget checks and warnings")
    parser.add_argument("--dry-run", action="store_true", help="Show estimated cost without making API calls")
    subparsers = parser.add_subparsers(dest="command", required=True)

    me_parser = subparsers.add_parser("me", help="Your profile stats")
    me_parser.add_argument("--track", action="store_true", help="Save follower count for delta tracking")

    lookup_parser = subparsers.add_parser("lookup", help="Look up any user")
    lookup_parser.add_argument("username", help="X handle (with or without @)")

    args = parser.parse_args()
    if args.command == "me":
        cmd_me(args)
    elif args.command == "lookup":
        cmd_lookup(args)


if __name__ == "__main__":
    main()
```

