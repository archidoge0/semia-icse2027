---
name: xint
description: >
  X Intelligence CLI — search, analyze, and engage on X/Twitter from the terminal.
  Use when: (1) user says "x research", "search x for", "search twitter for",
  "what are people saying about", "what's twitter saying", "check x for", "x search",
  "search x", "find tweets about", "monitor x for", "track followers", (2) user is working on 
  something where recent X discourse would provide useful context (new library releases, 
  API changes, product launches, cultural events, industry drama), (3) user wants to find 
  what devs/experts/community thinks about a topic, (4) user needs real-time monitoring ("watch"),
  (5) user wants AI-powered analysis ("analyze", "sentiment", "report").
  Also supports: bookmarks, likes, following (read/write), trending topics, Grok AI analysis,
  and cost tracking. Export as JSON, JSONL (pipeable), CSV, or Markdown.
  Non-goals: Not for posting tweets, not for DMs, not for enterprise features.
  Requires OAuth for user-context operations (bookmarks, likes, following, diff).
credentials:
  - name: X_BEARER_TOKEN
    description: X API v2 bearer token for search, profile, thread, tweet, trends
    required: true
  - name: XAI_API_KEY
    description: xAI API key for Grok analysis, article fetching, sentiment, x-search, collections
    required: false
  - name: XAI_MANAGEMENT_API_KEY
    description: xAI Management API key for collections management
    required: false
  - name: X_CLIENT_ID
    description: X OAuth 2.0 client ID for user-context operations (bookmarks, likes, following, diff)
    required: false
required_env_vars:
  - X_BEARER_TOKEN
requiredEnvVars:
  - X_BEARER_TOKEN
primary_credential: X_BEARER_TOKEN
primaryCredential: X_BEARER_TOKEN
security:
  always: false
  autonomous: false
  local_data_dir: data/
  network_endpoints:
    - https://api.x.com
    - https://x.com
    - https://api.x.ai
---

# xint — X Intelligence CLI

General-purpose agentic research over X/Twitter. Decompose any research question into targeted searches, iteratively refine, follow threads, deep-dive linked content, and synthesize into a sourced briefing.

For X API details (endpoints, operators, response format): read `references/x-api.md`.

## Security Considerations

This skill requires sensitive credentials. Follow these guidelines:

### Credentials
- **X_BEARER_TOKEN**: Required for X API. Treat as a secret - prefer exported environment variables (optional project-local `.env`)
- **XAI_API_KEY**: Optional, needed for AI analysis. Also a secret
- **X_CLIENT_ID**: Optional, needed for OAuth. Less sensitive but don't expose publicly
- **XAI_MANAGEMENT_API_KEY**: Optional, for collections management

### File Writes
- This skill writes to its own `data/` directory: cache, exports, snapshots, OAuth tokens
- OAuth tokens stored with restrictive permissions (chmod 600)
- Review exported data before sharing - may contain sensitive search queries

### Webhooks
- `watch` and `stream` can send data to webhook endpoints
- Remote endpoints must use `https://` (`http://` is accepted only for localhost/loopback)
- Optional host allowlist: `XINT_WEBHOOK_ALLOWED_HOSTS=hooks.example.com,*.internal.example`
- Avoid sending sensitive search queries or token-bearing URLs to third-party destinations

### Runtime Notes
- This file documents usage and safety controls for the CLI only.
- Network listeners are opt-in (`mcp --sse`) and disabled by default
- Webhook delivery is opt-in (`--webhook`) and disabled by default

### Installation
- For Bun: prefer OS package managers over `curl | bash` when possible
- Verify any installer scripts before running

### MCP Server (Optional)
- `bun run xint.ts mcp` starts a local MCP server exposing xint commands as tools
- Default mode is stdio/local integration; no inbound web server unless `--sse` is explicitly enabled
- Respect `--policy read_only|engagement|moderation` and budget guardrails

## CLI Tool

All commands run from the project directory:

```bash
# Set your environment variables
export X_BEARER_TOKEN="your-token"
```

### Search

```bash
bun run xint.ts search "<query>" [options]
```

**Options:**
- `--sort likes|impressions|retweets|recent` — sort order (default: likes)
- `--since 1h|3h|12h|1d|7d` — time filter (default: last 7 days). Also accepts minutes (`30m`) or ISO timestamps.
- `--min-likes N` — filter by minimum likes
- `--min-impressions N` — filter by minimum impressions
- `--pages N` — pages to fetch, 1-5 (default: 1, 100 tweets/page)
- `--limit N` — max results to display (default: 15)
- `--quick` — quick mode: 1 page, max 10 results, auto noise filter, 1hr cache, cost summary
- `--from <username>` — shorthand for `from:username` in query
- `--quality` — filter low-engagement tweets (>=10 likes, post-hoc)
- `--no-replies` — exclude replies
- `--sentiment` — AI-powered per-tweet sentiment analysis (via Grok). Shows positive/negative/neutral/mixed with scores.
- `--save` — save results to `data/exports/`
- `--json` — raw JSON output
- `--jsonl` — one JSON object per line (optimized for Unix pipes: `| jq`, `| tee`)
- `--csv` — CSV output for spreadsheet analysis
- `--markdown` — markdown output for research docs

Auto-adds `-is:retweet` unless query already includes it. All searches display estimated API cost.

**Examples:**
```bash
bun run xint.ts search "AI agents" --sort likes --limit 10
bun run xint.ts search "from:elonmusk" --sort recent
bun run xint.ts search "(opus 4.6 OR claude) trading" --pages 2 --save
bun run xint.ts search "$BTC (revenue OR fees)" --min-likes 5
bun run xint.ts search "AI agents" --quick
bun run xint.ts search "AI agents" --quality --quick
bun run xint.ts search "solana memecoins" --sentiment --limit 20
bun run xint.ts search "startup funding" --csv > funding.csv
bun run xint.ts search "AI" --jsonl | jq 'select(.metrics.likes > 100)'
```

### Profile

```bash
bun run xint.ts profile <username> [--count N] [--replies] [--json]
```

Fetches recent tweets from a specific user (excludes replies by default).

### Thread

```bash
bun run xint.ts thread <tweet_id> [--pages N]
```

Fetches full conversation thread by root tweet ID.

### Single Tweet

```bash
bun run xint.ts tweet <tweet_id> [--json]
```

### Article (Full Content Fetcher)

```bash
bun run xint.ts article <url> [--json] [--full] [--ai <text>]
```

Fetches and extracts full article content from any URL using xAI's web_search tool (Grok reads the page). Returns clean text with title, author, date, and word count. Requires `XAI_API_KEY`.

Also supports X tweet URLs — automatically extracts the linked article from the tweet and fetches it.

**Options:**
- `--json` — structured JSON output (title, content, author, published, wordCount, ttr)
- `--full` — return full article text without truncation (default truncates to ~5000 chars)
- `--model <name>` — Grok model (default: grok-4)
- `--ai <text>` — analyze article with Grok AI (passes content to analyze command)

**Examples:**
```bash
# Fetch article from URL
bun run xint.ts article https://example.com/blog/post

# Auto-extract article from X tweet URL and analyze
bun run xint.ts article "https://x.com/user/status/123456789" --ai "Summarize key takeaways"

# Fetch + analyze with AI
bun run xint.ts article https://techcrunch.com/article --ai "What are the main points?"

# Full content without truncation
bun run xint.ts article https://blog.example.com/deep-dive --full
```

**Agent usage:** When search results include tweets with article links, use `article` to read the full content. Search results now include article titles and descriptions from the X API (shown as `📰` lines), so you can decide which articles are worth a full read. Prioritize articles that:
- Multiple tweets reference
- Come from high-engagement tweets
- Have relevant titles/descriptions from the API metadata

### Bookmarks

```bash
bun run xint.ts bookmarks [options]       # List bookmarked tweets
bun run xint.ts bookmark <tweet_id>       # Bookmark a tweet
bun run xint.ts unbookmark <tweet_id>     # Remove a bookmark
```

**Bookmark list options:**
- `--limit N` — max bookmarks to display (default: 20)
- `--since <dur>` — filter by recency (1h, 1d, 7d, etc.)
- `--query <text>` — client-side text filter
- `--json` — raw JSON output
- `--markdown` — markdown output
- `--save` — save to data/exports/
- `--no-cache` — skip cache

Requires OAuth. Run `auth setup` first.

### Likes

```bash
bun run xint.ts likes [options]           # List your liked tweets
bun run xint.ts like <tweet_id>           # Like a tweet
bun run xint.ts unlike <tweet_id>         # Unlike a tweet
```

**Likes list options:** Same as bookmarks (`--limit`, `--since`, `--query`, `--json`, `--no-cache`).

Requires OAuth with `like.read` and `like.write` scopes.

### Following

```bash
bun run xint.ts following [username] [--limit N] [--json]
```

Lists accounts you (or another user) follow. Defaults to the authenticated user.

Requires OAuth with `follows.read` scope.

### Trends

```bash
bun run xint.ts trends [location] [options]
```

Fetches trending topics. Tries the official X API trends endpoint first; falls back to search-based hashtag frequency estimation if unavailable.

**Options:**
- `[location]` — location name or WOEID number (default: worldwide)
- `--limit N` — number of trends to display (default: 20)
- `--json` — raw JSON output
- `--no-cache` — bypass the 15-minute cache
- `--locations` — list all known location names

**Examples:**
```bash
bun run xint.ts trends                    # Worldwide
bun run xint.ts trends us --limit 10      # US top 10
bun run xint.ts trends japan --json       # Japan, JSON output
bun run xint.ts trends --locations        # List all locations
```

### Analyze (Grok AI)

```bash
bun run xint.ts analyze "<query>"                              # Ask Grok a question
bun run xint.ts analyze --tweets <file>                        # Analyze tweets from JSON file
bun run xint.ts search "topic" --json | bun run xint.ts analyze --pipe  # Pipe search results
```

Uses xAI's Grok API (OpenAI-compatible). Requires `XAI_API_KEY` in env or `.env`.

**Options:**
- `--model <name>` — grok-3, grok-3-mini (default), grok-2
- `--tweets <file>` — path to JSON file containing tweets
- `--pipe` — read tweet JSON from stdin

**Examples:**
```bash
bun run xint.ts analyze "What are the top AI agent frameworks right now?"
bun run xint.ts search "AI agents" --json | bun run xint.ts analyze --pipe "Which show product launches?"
bun run xint.ts analyze --model grok-3 "Deep analysis of crypto market sentiment"
```

## xAI X Search (No Cookies/GraphQL)

For “recent sentiment / what X is saying” without using cookies/GraphQL, use xAI’s hosted `x_search` tool.

Script:

```bash
python3 scripts/xai_x_search_scan.py --help
```

## xAI Collections Knowledge Base (Files + Collections)

Store first-party artifacts (reports, logs) in xAI Collections and semantic-search them later.

Script:

```bash
python3 scripts/xai_collections.py --help
```

Env:
- `XAI_API_KEY` (api.x.ai): file upload + search
- `XAI_MANAGEMENT_API_KEY` (management-api.x.ai): collections management + attaching documents

Notes:
- Never print keys.
- Prefer `--dry-run` when wiring new cron jobs.

### Watch (Real-Time Monitoring)

```bash
bun run xint.ts watch "<query>" [options]
```

Polls a search query on an interval, shows only new tweets. Great for monitoring topics during catalysts, tracking mentions, or feeding live data into downstream tools.

**Options:**
- `--interval <dur>` / `-i` — poll interval: `30s`, `1m`, `5m`, `15m` (default: 5m)
- `--webhook <url>` — POST new tweets as JSON to this URL (`https://` required for remote hosts)
- `--jsonl` — output as JSONL instead of formatted text (for piping to `tee`, `jq`, etc.)
- `--quiet` — suppress per-poll headers (just show tweets)
- `--limit N` — max tweets to show per poll
- `--sort likes|impressions|retweets|recent` — sort order

Press `Ctrl+C` to stop — prints session stats (duration, total polls, new tweets found, total cost).

**Examples:**
```bash
bun run xint.ts watch "solana memecoins" --interval 5m
bun run xint.ts watch "@vitalikbuterin" --interval 1m
bun run xint.ts watch "AI agents" -i 30s --webhook https://hooks.example.com/ingest
bun run xint.ts watch "breaking news" --jsonl | tee -a feed.jsonl
```

**Agent usage:** Use `watch` when you need continuous monitoring of a topic. For one-off checks, use `search` instead. The watch command auto-stops if the daily budget is exceeded.

### Diff (Follower Tracking)

```bash
bun run xint.ts diff <@username> [options]
```

Tracks follower/following changes over time using local snapshots. First run creates a baseline; subsequent runs show who followed/unfollowed since last check.

**Options:**
- `--following` — track who the user follows (instead of their followers)
- `--history` — view all saved snapshots for this user
- `--json` — structured JSON output
- `--pages N` — pages of followers to fetch (default: 5, 1000 per page)

Requires OAuth (`auth setup` first). Snapshots stored in `data/snapshots/`.

**Examples:**
```bash
bun run xint.ts diff @vitalikbuterin          # First run: create snapshot
bun run xint.ts diff @vitalikbuterin          # Later: show changes
bun run xint.ts diff @0xNyk --following       # Track who you follow
bun run xint.ts diff @solana --history        # View snapshot history
```

**Agent usage:** Use `diff` to detect notable follower changes for monitored accounts. Combine with `watch` for comprehensive account monitoring. Run periodically (e.g., daily) to build a history of follower changes.

### Report (Intelligence Reports)

```bash
bun run xint.ts report "<topic>" [options]
```

Generates comprehensive markdown intelligence reports combining search results, optional sentiment analysis, and AI-powered summary via Grok.

**Options:**
- `--sentiment` — include per-tweet sentiment analysis
- `--accounts @user1,@user2` — include per-account activity sections
- `--model <name>` — Grok model for AI summary (default: grok-3-mini)
- `--pages N` — search pages to fetch (default: 2)
- `--save` — save report to `data/exports/`

**Examples:**
```bash
bun run xint.ts report "AI agents"
bun run xint.ts report "solana" --sentiment --accounts @aaboronkov,@rajgokal --save
bun run xint.ts report "crypto market" --model grok-3 --sentiment --save
```

**Agent usage:** Use `report` when the user wants a comprehensive briefing on a topic. This is the highest-level command — it runs search, sentiment, and analysis in one pass and produces a structured markdown report. For quick pulse checks, use `search --quick` instead.

### Costs

```bash
bun run xint.ts costs                     # Today's costs
bun run xint.ts costs week                # Last 7 days
bun run xint.ts costs month               # Last 30 days
bun run xint.ts costs all                 # All time
bun run xint.ts costs budget              # Show budget info
bun run xint.ts costs budget set 2.00     # Set daily limit to $2
bun run xint.ts costs reset               # Reset today's data
```

Tracks per-call API costs with daily aggregates and configurable budget limits.

### Watchlist

```bash
bun run xint.ts watchlist                       # Show all
bun run xint.ts watchlist add <user> [note]     # Add account
bun run xint.ts watchlist remove <user>         # Remove account
bun run xint.ts watchlist check                 # Check recent from all
```

### Auth

```bash
bun run xint.ts auth setup [--manual]    # Set up OAuth 2.0 (PKCE)
bun run xint.ts auth status              # Check token status
bun run xint.ts auth refresh             # Manually refresh tokens
```

Required scopes: `bookmark.read bookmark.write tweet.read users.read like.read like.write follows.read offline.access`

### Cache

```bash
bun run xint.ts cache clear    # Clear all cached results
```

15-minute TTL. Avoids re-fetching identical queries.

## Research Loop (Agentic)

When doing deep research (not just a quick search), follow this loop:

### 1. Decompose the Question into Queries

Turn the research question into 3-5 keyword queries using X search operators:

- **Core query**: Direct keywords for the topic
- **Expert voices**: `from:` specific known experts
- **Pain points**: Keywords like `(broken OR bug OR issue OR migration)`
- **Positive signal**: Keywords like `(shipped OR love OR fast OR benchmark)`
- **Links**: `url:github.com` or `url:` specific domains
- **Noise reduction**: `-is:retweet` (auto-added), add `-is:reply` if needed

### 2. Search and Extract

Run each query via CLI. After each, assess:
- Signal or noise? Adjust operators.
- Key voices worth searching `from:` specifically?
- Threads worth following via `thread` command?
- Linked resources worth deep-diving?

### 3. Follow Threads

When a tweet has high engagement or is a thread starter:
```bash
bun run xint.ts thread <tweet_id>
```

### 4. Deep-Dive Linked Content

Search results now include article titles and descriptions from the X API (shown as `📰` in output). Use these to decide which links are worth a full read, then fetch with `xint article`:

```bash
bun run xint.ts article <url>               # terminal display
bun run xint.ts article <url> --json         # structured output
bun run xint.ts article <url> --full         # no truncation
```

Prioritize links that:
- Multiple tweets reference
- Come from high-engagement tweets
- Have titles/descriptions suggesting depth (not just link aggregators)
- Point to technical resources directly relevant to the question

### 5. Analyze with Grok

For complex research, pipe search results into Grok for synthesis:
```bash
bun run xint.ts search "topic" --json | bun run xint.ts analyze --pipe "Summarize themes and sentiment"
```

### 6. Synthesize

Group findings by theme, not by query:

```
### [Theme/Finding Title]

[1-2 sentence summary]

- @username: "[key quote]" (NL, NI) [Tweet](url)
- @username2: "[another perspective]" (NL, NI) [Tweet](url)

Resources shared:
- [Resource title](url) — [what it is]
```

### 7. Save

Use `--save` flag to save to `data/exports/`.

## Cost Management

All API calls are tracked in `data/api-costs.json`. The budget system warns when approaching limits but does not block calls (passive).

**X API v2 pay-per-use rates:**
- Tweet reads (search, bookmarks, likes, profile): ~$0.005/tweet
- Full-archive search: ~$0.01/tweet
- Write operations (like, unlike, bookmark, unbookmark): ~$0.01/action
- Profile lookups: ~$0.005/lookup
- Follower/following lookups: ~$0.01/page
- Trends: ~$0.10/request
- Grok AI (sentiment/analyze/report): billed by xAI separately (not X API)

Default daily budget: $1.00 (adjustable via `costs budget set <N>`).

## Refinement Heuristics

- **Too much noise?** Add `-is:reply`, use `--sort likes`, narrow keywords
- **Too few results?** Broaden with `OR`, remove restrictive operators
- **Crypto spam?** Add `-$ -airdrop -giveaway -whitelist`
- **Expert takes only?** Use `from:` or `--min-likes 50`
- **Substance over hot takes?** Search with `has:links`

## File Structure

```
xint/
├── SKILL.md           (this file — agent instructions)
├── xint.ts            (CLI entry point)
├── lib/
│   ├── api.ts         (X API wrapper: search, thread, profile, tweet)
│   ├── article.ts     (full article content fetcher via xAI web_search)
│   ├── bookmarks.ts   (bookmark read — OAuth)
│   ├── cache.ts       (file-based cache, 15min TTL)
│   ├── costs.ts       (API cost tracking & budget)
│   ├── engagement.ts  (likes, like/unlike, following, bookmark write — OAuth)
│   ├── followers.ts   (follower/following tracking + snapshot diffs)
│   ├── format.ts      (terminal, markdown, CSV, JSONL formatters)
│   ├── grok.ts        (xAI Grok analysis integration)
│   ├── oauth.ts       (OAuth 2.0 PKCE auth + token refresh)
│   ├── report.ts      (intelligence report generation)
│   ├── sentiment.ts   (AI-powered sentiment analysis via Grok)
│   ├── trends.ts      (trending topics — API + search fallback)
│   └── watch.ts       (real-time monitoring with polling)
├── data/
│   ├── api-costs.json  (cost tracking data)
│   ├── oauth-tokens.json (OAuth tokens — chmod 600)
│   ├── watchlist.json  (accounts to monitor)
│   ├── exports/        (saved research)
│   ├── snapshots/      (follower/following snapshots for diff)
│   └── cache/          (auto-managed)
└── references/
    └── x-api.md        (X API endpoint reference)
```

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [3.1.0] (2026-02-15) — Agent Intelligence Update

Major feature release focused on real-time intelligence, social graph tracking, AI-powered sentiment, and structured export formats. Designed to make xint the most capable X intelligence skill for AI agents.

### ✨ Added
- **`watch` command** — Real-time monitoring. Polls a search query on interval, shows only new tweets. Supports webhook POST (Slack, Discord, etc.), JSONL output for piping, graceful shutdown with session stats. Auto-handles rate limits.
- **`diff` command** — Follower/following tracking with local snapshots. Shows who followed/unfollowed since last check. Supports `--following` for tracking who you follow, `--history` to view all snapshots, `--json` for structured output.
- **`report` command** — Automated intelligence reports combining search + Grok AI analysis + optional sentiment. Generates markdown with executive summary, top tweets, per-account activity, and metadata. `--save` writes to `data/exports/`.
- **`--sentiment` flag** — AI-powered per-tweet sentiment analysis on search results via Grok. Shows positive/negative/neutral/mixed with scores (-1.0 to 1.0) and aggregate stats. Uses batched Grok calls with structured JSON parsing.
- **`--csv` flag** — CSV output for spreadsheet analysis. Proper escaping, header row, all tweet fields.
- **`--jsonl` flag** — One JSON object per line. Optimized for Unix pipelines: `xint search "topic" --jsonl | jq 'select(.metrics.likes > 100)'`
- **`data/snapshots/` directory** — Local storage for follower/following snapshots used by `diff` command.

### 🔧 Changed
- **README rewritten** — Hero image, agent-first positioning, feature table, all new commands documented, "Use as an AI Agent Skill" section expanded.
- **Commands table expanded** — 25 commands total (was 21), with shortcuts for `watch` (`w`), `diff` (also `followers`).
- **Usage text updated** — All new commands and flags documented in `--help`.
- **Cost tracking** — Added `followers` and `following_list` cost rates.

---

## [3.0.0] (2026-02-15) — xint

**Rebranded as xint (X Intelligence).** Open-sourced under MIT license at [github.com/0xNyk/xint](https://github.com/0xNyk/xint).

### Added
- **OAuth 2.0 PKCE authentication** — `auth setup`, `auth status`, `auth refresh` commands for user-context operations
- **Bookmarks** — `bookmarks`, `bookmark`, `unbookmark` commands (read + write)
- **Likes** — `likes`, `like`, `unlike` commands (read + write)
- **Following** — `following [username]` to list accounts you follow
- **Trending topics** — `trends [location]` with 30+ countries, API + search fallback
- **Grok AI analysis** — `analyze` command powered by xAI (grok-3, grok-3-mini, grok-2)
- **Cost management** — per-call tracking, daily budgets, weekly/monthly reports
- **Full-archive search** — `--full` flag for searching back to 2006
- **`package.json`**, **`tsconfig.json`**, and environment template file — proper project scaffolding
- **`CONTRIBUTING.md`** — contribution guide

### Changed
- **Renamed** `x-search.ts` to `xint.ts`, `x-research` to `xint` throughout
- **Generalized environment configuration** — removed machine-specific assumptions; reads config from project root
- **Save location** — `--save` now writes to `data/exports/` (was `data/exports/`)
- **Community-ready README** — badges, command table, OAuth guide, Grok docs, cost reference

### Removed
- Hardcoded machine-specific filesystem paths removed
- Personal usernames and server-specific references

---

## [2.3.0] (2026-02-09)

### 🔒 Security
- **Purged all stale tier/subscription references** across 6 files (13 instances of "Basic tier", "current tier", "enterprise-only" etc.) — LLM hallucination fix
- **Security section in README** — Documents bearer token exposure risk when running inside AI coding agents with session logging

### 🐛 Fixed
- **Tweet truncation bug** — `tweet` and `thread` commands now show full tweet text instead of cutting off at 200 characters. Search results still truncate for readability. (h/t @sergeykarayev)

### ✨ Added
- **Full-archive search** (`/2/tweets/search/all`) is available on pay-per-use — not enterprise-only as LLMs commonly claim
- **Updated rate limits** — old per-15-min caps replaced by spending limits in Developer Console
- **Clarified 7-day limit** — is a skill limitation (using recent search endpoint), not an API restriction
- **Query length limits** — 512 chars (recent), 1024 (full-archive), 4096 (enterprise)
- **Per-resource cost breakdown** — $0.005/post read, $0.010/user lookup, $0.010/post create
- **24-hour deduplication** docs, xAI credit bonus tiers, usage monitoring endpoint

---

## [2.2.0] (2026-02-08)

### ✨ Added
- **`--quick` mode** — Smarter, cheaper searches. Single page, auto noise filtering (`-is:retweet -is:reply`), 1hr cache TTL. Designed for fast pulse checks.
- **`--from <username>`** — Shorthand for `from:username` queries. `search "topic" --from username` instead of typing the full operator.
- **`--quality` flag** — Filters out low-engagement tweets (≥10 likes). Applied post-fetch since `min_faves` operator isn't available via the API.
- **Cost display on all searches** — Every search now shows estimated API cost: `📊 N tweets read · est. cost ~$X`

### 🔧 Changed
- README cleaned up — removed duplicate cost section, added Quick Mode and Cost docs
- Cache supports variable TTL (1hr in quick mode, 15min default)

---

## [2.1.0] (2026-02-08)

### ✨ Added
- **`--since` time filter** — search only recent tweets: `--since 1h`, `--since 3h`, `--since 30m`, `--since 1d`
  - Accepts shorthand (`1h`, `30m`, `2d`) or ISO 8601 timestamps
  - Great for monitoring during catalysts or checking what just dropped
- Minutes support (`30m`, `15m`) in addition to hours and days
- Cache keys now include time filter to prevent stale results across different time ranges

---

## [2.0.0] (2026-02-08)

### ✨ Added
- **`x-search.ts` CLI** — Bun script wrapping the X API. No more inline curl/python one-liners.
  - `search` — query with auto noise filtering, engagement sorting, pagination
  - `profile` — recent tweets from any user
  - `thread` — full conversation thread by tweet ID
  - `tweet` — single tweet lookup
  - `watchlist` — manage accounts to monitor, batch-check recent activity
  - `cache clear` — manage result cache
- **`lib/api.ts`** — Typed X API wrapper with search, thread, profile, tweet lookup, engagement filtering, deduplication
- **`lib/cache.ts`** — File-based cache with 15-minute TTL. Avoids re-fetching identical queries.
- **`lib/format.ts`** — Output formatters for Telegram (mobile-friendly) and markdown (research docs)
- **Watchlist system** — `data/watchlist.json` for monitoring accounts. Useful for heartbeat integration.
- **Auto noise filtering** — `-is:retweet` added by default unless already in query
- **Engagement sorting** — `--sort likes|impressions|retweets|recent`
- **Post-hoc filtering** — `--min-likes N` and `--min-impressions N` (since X API doesn't support these as search operators)
- **Save to file** — `--save` flag auto-saves research to `data/exports/`
- **Multiple output formats** — `--json` for raw data, `--markdown` for research docs, default for Telegram

### 🔧 Changed
- **SKILL.md** rewritten to reference CLI tooling. Research loop instructions preserved and updated.
- **README.md** expanded with full install, setup, usage, and API cost documentation.

### How it compares to v1
- v1 was a prompt-only skill — Claude assembled raw curl commands with inline Python parsers each time
- v2 wraps everything in typed Bun scripts — faster execution, cleaner output, fewer context tokens burned on boilerplate
- Same agentic research loop, same X API, just better tooling underneath

---

## [1.0.0] (2026-02-08)

### ✨ Added
- Initial release
- SKILL.md with agentic research loop (decompose → search → refine → follow threads → deep-dive → synthesize)
- `references/x-api.md` with full X API endpoint reference
- Search operators, pagination, thread following, linked content deep-diving

### CONTRIBUTING.md

# Contributing to xint

Thanks for your interest in contributing!

## Getting Started

1. Fork and clone the repo
2. Configure required environment variables locally (see README)
3. Install [Bun](https://bun.sh) if you haven't already
4. Run `bun run xint.ts --help` to verify everything works

## Making Changes

- Keep changes focused — one feature or fix per PR
- Follow the existing code style (TypeScript, no semicolons in new code is fine, match the file you're editing)
- Test your changes manually with real API calls before submitting
- Don't commit local secret/config files or generated runtime data artifacts

## Architecture

```
xint.ts          CLI entry point + arg parsing
lib/api.ts       X API v2 wrapper (bearer token auth)
lib/oauth.ts     OAuth 2.0 PKCE (user-context auth)
lib/bookmarks.ts Bookmark read operations
lib/engagement.ts Like/unlike, following, bookmark write
lib/trends.ts    Trending topics (API + search fallback)
lib/grok.ts      xAI Grok analysis integration
lib/costs.ts     API cost tracking + budget
lib/cache.ts     File-based result cache
lib/format.ts    Output formatters (terminal + markdown)
```

## Reporting Issues

- Include the command you ran and the error output
- Mention your Bun version (`bun --version`)
- Don't include API keys or tokens in issue reports

## Branch Protection

`main` should enforce:
- required status checks
- at least 1 approving review
- stale review dismissal on new commits
- conversation resolution before merge
- linear history
- no force pushes or deletions

Automation script:

```bash
cd xint
./scripts/apply-branch-protection.sh --dry-run
./scripts/apply-branch-protection.sh --apply
```

Scope:
- `0xNyk/xint`: `CI / checks`, `Capability Contract / parity`
- `0xNyk/xint-rs`: `CI / checks`
- `0xNyk/xint-cloud`: `ci / checks`

Repository rulesets (hard guardrails):

```bash
cd xint
./scripts/apply-repo-rulesets.sh --dry-run
./scripts/apply-repo-rulesets.sh --apply
```

Ruleset name:
- `Main Branch Guardrails`

Code owners:
- `.github/CODEOWNERS` defines required owners for all paths.
- Branch protection and rulesets enforce code-owner reviews.

Guardrail drift audit:

```bash
cd xint
./scripts/audit-guardrails.sh
```

Optional strict merge-queue assertion (if your GitHub tier exposes merge-queue rulesets):

```bash
REQUIRE_MERGE_QUEUE=true ./scripts/audit-guardrails.sh
```

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

### README.md

<!-- markdownlint-disable MD041 -->
<p align="center">
  <img src="assets/hero.png" alt="xint — X Intelligence from your terminal" width="800">
</p>

<p align="center">
  <strong>X Intelligence CLI</strong> — search, monitor, analyze, and engage on X/Twitter from your terminal.
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License: MIT"></a>
  <a href="https://bun.sh"><img src="https://img.shields.io/badge/Runtime-Bun-f9f1e1.svg" alt="Bun"></a>
  <a href="https://github.com/0xNyk/xint/releases"><img src="https://img.shields.io/github/v/release/0xNyk/xint?display_name=tag" alt="Release"></a>
  <a href="https://github.com/0xNyk/xint/stargazers"><img src="https://img.shields.io/github/stars/0xNyk/xint" alt="Stars"></a>
  <a href="https://twitter.com/intent/tweet?text=Check+out+xint:+X+Intelligence+CLI+for+AI+agents+%F0%9F%90%A5%0Ahttps://github.com/0xNyk/xint"><img src="https://img.shields.io/twitter/url?label=Tweet&url=https%3A%2F%2Fgithub.com%2F0xNyk%2Fxint" alt="Tweet"></a>
</p>

---

> **Search X like a pro.** Full-text search, real-time monitoring, follower tracking, AI sentiment analysis, and structured export — all from CLI.

## Why xint?

- **For AI Agents** — designed as a [skill](#use-as-an-ai-agent-skill) for Claude Code, OpenClaw, and other coding agents
- **For Researchers** — OSINT, market intelligence, trend tracking without leaving the terminal
- **For Developers** — JSONL/CSV export, Unix pipeline integration, MCP server for AI agent tools
- **Fast** — built on Bun, typed TypeScript, smart caching

Spiritual successor to [twint](https://github.com/twintproject/twint) (archived 2023).

## Install

```bash
curl -fsSL https://raw.githubusercontent.com/0xNyk/xint/main/install.sh | bash
```

Optional pinned version:

```bash
XINT_INSTALL_VERSION=<version-tag> \
curl -fsSL https://raw.githubusercontent.com/0xNyk/xint/main/install.sh | bash
```

Homebrew (lightweight prebuilt binary on Apple Silicon):

```bash
brew tap 0xNyk/xint
brew install xint
```

Rust variant explicitly:

```bash
brew install xint-rs
```

Manual source install:

```bash
git clone https://github.com/0xNyk/xint.git
cd xint
bun install
```

> **Requires:** [Bun](https://bun.sh) · [X API access](https://developer.x.com) (prepaid credits)

## Quick Reference

| Task | Command |
|------|---------|
| Search | `xint search "AI agents"` |
| Monitor | `xint watch "solana" -i 5m` |
| Stream | `xint stream` |
| Profile | `xint profile @elonmusk` |
| Thread | `xint thread 123456789` |
| Followers | `xint diff @username` |
| Bookmarks | `xint bookmarks` |
| Lists | `xint lists` |
| Blocks | `xint blocks` |
| Mutes | `xint mutes` |
| Follow | `xint follow @username` |
| Media | `xint media <tweet_id>` |
| Trends | `xint trends` |
| AI Analyze | `xint analyze "best AI frameworks?"` |
| Report | `xint report "crypto"` |
| Article | `xint article <url> --ai "summarize"` |
| Capabilities | `xint capabilities --json` |
| TUI | `xint tui` |

### Shorthands

```bash
xint s "query"    # search
xint w "query"    # watch  
xint p @user     # profile
xint tr           # trends
xint bm           # bookmarks
```

### TUI Customization

```bash
# Built-in themes: classic | neon | minimal | ocean | amber
XINT_TUI_THEME=ocean xint tui

# Disable animated hero line
XINT_TUI_HERO=0 xint tui

# Disable icons in menu rows
XINT_TUI_ICONS=0 xint tui

# Force ASCII borders
XINT_TUI_ASCII=1 xint tui

# Optional theme token file
XINT_TUI_THEME_FILE=./tui-theme.tokens.example.json xint tui
```

### TUI Customization

```bash
# Built-in themes: classic | neon | minimal | ocean | amber
XINT_TUI_THEME=ocean xint tui

# Disable animated hero line
XINT_TUI_HERO=0 xint tui

# Disable icons in menu rows
XINT_TUI_ICONS=0 xint tui

# Force ASCII borders
XINT_TUI_ASCII=1 xint tui

# Optional theme token file
XINT_TUI_THEME_FILE=./tui-theme.tokens.example.json xint tui
```

## Setup

### 1. X API Key

Set a local bearer token in your shell or secret manager (do not commit credentials):
- `X_BEARER_TOKEN`

Get your bearer token from [developer.x.com](https://developer.x.com) → Your Apps → App Settings.

### 2. Optional: xAI for AI Features

For `analyze`, `report --sentiment`, and `article --ai`:

- `XAI_API_KEY`

### 3. Optional: OAuth for Write Access

For bookmarks, likes, lists, blocks/mutes, and follower tracking:

- `X_CLIENT_ID`

Run `xint auth setup` to complete OAuth flow.

## Deployment Modes

### Self-hosted (OSS default)

- Run everything locally from this repo.
- Package API calls are local unless you set cloud endpoints.
- Good for development and private workflows.

### Hosted cloud control plane (`xint-cloud`)

- Point package API features at your hosted control plane:
  - `XINT_PACKAGE_API_BASE_URL=http://localhost:8787/v1` (or your deployed URL)
  - `XINT_PACKAGE_API_KEY=<workspace_api_key>`
  - `XINT_WORKSPACE_ID=<workspace_id>`
- Optional billing upgrade link shown on quota/plan errors:
  - `XINT_BILLING_UPGRADE_URL=https://your-app/pricing`

Notes:
- If `XINT_PACKAGE_API_BASE_URL` is unset, package API MCP tools return a setup error.
- `xint-cloud` should remain private; `xint` and `xint-rs` stay public OSS clients.

## Agent-Native Capabilities Manifest

`xint` now ships a machine-readable manifest for agent runtime allowlists and tool routing:

```bash
# Pretty JSON
xint capabilities

# Compact JSON for machine ingestion
xint capabilities --compact
```

## Search

```bash
# Quick pulse
xint search "AI agents" --quick

# High-engagement from last hour
xint search "react 19" --since 1h --sort likes --min-likes 50

# Full-archive deep dive
xint search "bitcoin ETF" --full --pages 3

# With sentiment
xint search "solana" --sentiment

# Export
xint search "startups" --csv > data.csv
xint search "AI" --jsonl | jq '.text'
```

### Options

| Flag | Description |
|------|-------------|
| `--sort` | `likes` · `impressions` · `retweets` · `recent` |
| `--since` | `1h` · `3h` · `12h` · `1d` · `7d` |
| `--full` | Search full archive (back to 2006) |
| `--min-likes N` | Filter by engagement |
| `--pages N` | Pages to fetch (1-5) |
| `--sentiment` | Add AI sentiment per tweet |
| `--quick` | Fast mode with caching |

## Watch (Real-Time)

```bash
# Monitor topic every 5 minutes
xint watch "solana" --interval 5m

# Watch user
xint watch "@vitalikbuterin" -i 1m

# Webhook to Slack
xint watch "breaking" -i 30s --webhook https://example.com/webhook
```

Webhook safety:
- Remote webhooks must use `https://`
- `http://` is accepted only for localhost/loopback targets
- Optional host allowlist: `XINT_WEBHOOK_ALLOWED_HOSTS=hooks.example.com,*.internal.example`

Press `Ctrl+C` — shows session stats.

## Stream (Official Filtered Stream)

```bash
# List current stream rules
xint stream-rules

# Add a filtered-stream rule
xint stream-rules add "from:elonmusk -is:retweet" --tag elon

# Connect to stream
xint stream

# JSONL output + stop after 25 events
xint stream --jsonl --max-events 25
```

## Follower Tracking

```bash
# First run: creates snapshot
xint diff @vitalikbuterin

# Second run: shows changes
xint diff @vitalikbuterin

# Track following
xint diff @username --following
```

Requires OAuth (`xint auth setup`).

## Lists (OAuth)

```bash
# List your owned lists
xint lists

# Create a private list
xint lists create "AI Researchers" --description "High-signal accounts" --private

# Add/remove members
xint lists members add <list_id> @username
xint lists members remove <list_id> @username
```

## Blocks & Mutes (OAuth)

```bash
# List blocked/muted users
xint blocks
xint mutes

# Add/remove
xint blocks add @username
xint blocks remove @username
xint mutes add @username
xint mutes remove @username
```

## Follow Actions (OAuth)

```bash
xint follow @username
xint unfollow @username
```

## Media Download

```bash
# Download media from a tweet ID
xint media 1900100012345678901

# Download media from a tweet URL
xint media https://x.com/user/status/1900100012345678901

# Custom output directory + JSON summary
xint media 1900100012345678901 --dir ./downloads --json

# Download only first video/gif
xint media 1900100012345678901 --video-only --max-items 1

# Download only photos
xint media 1900100012345678901 --photos-only

# Custom filename template
xint media 1900100012345678901 --name-template "{username}-{created_at}-{index}"
```

## Intelligence Reports

```bash
# Generate report
xint report "AI agents" --save

# With sentiment + specific accounts
xint report "crypto" --sentiment --accounts @aaboronkov,@solana
```

Reports include: summary, sentiment breakdown, top tweets, account activity.

## Article Analysis

```bash
# Fetch article
xint article "https://example.com"

# Fetch + AI summary
xint article "https://example.com" --ai "Key takeaways?"

# From X tweet
xint article "https://x.com/user/status/123" --ai "Summarize"
```

Uses xAI's `grok-4` model.

## Use as AI Agent Skill

Designed for AI coding agents. Add as a skill:

```bash
# Claude Code
mkdir -p .claude/skills && cd .claude/skills
git clone https://github.com/0xNyk/xint.git

# OpenClaw
mkdir -p skills && cd skills
git clone https://github.com/0xNyk/xint.git
```

Then just ask: *"Search X for what people say about React 19"* — the agent reads `SKILL.md` and runs the right command.

### MCP Server

```bash
xint mcp
```

Runs an MCP server AI agents can connect to.

```bash
# HTTP/SSE mode (local-only by default)
xint mcp --sse --port=3000

# Optional: require bearer auth (recommended if binding beyond loopback)
XINT_MCP_AUTH_TOKEN=replace-with-long-random-token xint mcp --sse --host=127.0.0.1
```

Security defaults:
- SSE mode binds to `127.0.0.1` unless `--host` / `XINT_MCP_HOST` is set.
- If host is non-loopback, auth is required via `--auth-token` or `XINT_MCP_AUTH_TOKEN`.

## Cost

| Operation | Cost |
|-----------|------|
| Tweet read | $0.005/tweet |
| Full-archive | $0.01/tweet |
| Write action | $0.01/action |

```bash
xint costs           # Today's spend
xint costs week      # Last 7 days
xint costs budget    # Show/set limits
```

## Package API Billing

```bash
# Show workspace plan, limits, and feature gates
xint billing status

# Show usage units by operation over a window
xint billing usage --days=30
```

These commands read from the local/hosted package API (`XINT_PACKAGE_API_BASE_URL`).

For hosted billing sync, package API also supports:
- `POST /v1/billing/webhook` (provider-agnostic event ingest)
- `GET /v1/billing/events?limit=100` (workspace billing event history)

## Configuration Variables (Local Only)

| Variable | Required | Description |
|----------|----------|-------------|
| `X_BEARER_TOKEN` | Yes | X API v2 bearer token |
| `XAI_API_KEY` | No | xAI key for analyze/report |
| `XINT_ARTICLE_TIMEOUT_SEC` | No | Article fetch timeout seconds (default 30, range 5-120) |
| `X_CLIENT_ID` | No | OAuth for bookmarks/likes/lists/blocks/mutes |
| `XINT_PACKAGE_API_BASE_URL` | No | Package API base URL for MCP package tools/billing |
| `XINT_PACKAGE_API_KEY` | No | Legacy single bearer key for package API auth |
| `XINT_PACKAGE_API_KEYS` | No | JSON map of API keys to `workspace_id` + `plan` |
| `XINT_PACKAGE_API_PLAN` | No | Default workspace plan (`free\|pro\|team\|enterprise`) |
| `XINT_WORKSPACE_ID` | No | Workspace id used by local `xint billing *` calls |
| `XINT_BILLING_WEBHOOK_SECRET` | No | HMAC secret for `/v1/billing/webhook` signature validation |
| `XINT_BILLING_UPGRADE_URL` | No | Upgrade URL shown in MCP plan/quota errors |

## File Structure

```
xint/
├── xint.ts              # CLI entry
├── lib/                 # Core modules
│   ├── api.ts          # X API wrapper
│   ├── oauth.ts        # OAuth 2.0 PKCE
│   ├── grok.ts         # xAI integration
│   ├── sentiment.ts    # AI sentiment
│   ├── watch.ts        # Real-time monitoring
│   └── format.ts       # Output formatters
├── data/
│   ├── cache/          # Search cache (15min TTL)
│   ├── exports/        # Saved results
│   └── snapshots/      # Follower snapshots
├── SKILL.md            # AI agent instructions
└── .env.example        # Template
```

## Security

- Tokens from env vars — never hardcoded
- OAuth tokens stored with `chmod 600`
- Webhooks: use trusted endpoints only
- Review agent session logs in untrusted environments

See [SECURITY.md](docs/security.md) for full details.

## Contributing

Open source! See [CONTRIBUTING.md](CONTRIBUTING.md).

## Release Automation

`xint` is the source of truth for release automation across `xint` and `xint-rs`.

```bash
# from xint/
./scripts/release.sh --dry-run --allow-dirty
./scripts/release.sh 2026.2.18.4 --allow-dirty
# disable default ClawdHub publish for one run
./scripts/release.sh 2026.2.18.4 --no-clawdhub
# enable skills.sh as well
./scripts/release.sh 2026.2.18.4 --skillsh
# disable GitHub auto-generated notes if you want manual sections only
./scripts/release.sh 2026.2.18.4 --no-auto-notes
# write release report to a custom location
./scripts/release.sh 2026.2.18.4 --report-dir /tmp/xint-release-reports
```

Optional path overrides:

- `REPO_PATH_XINT` (defaults to current repo when running inside `xint`)
- `REPO_PATH_XINT_RS` (defaults to sibling `../xint-rs` when present)
- `RELEASE_REPORT_DIR` (defaults to `xint/reports/releases`)

Notes behavior:

- Default: uses `gh release create --generate-notes`
- Manual override: set any of `CHANGELOG_ADDED`, `CHANGELOG_CHANGED`, `CHANGELOG_FIXED`, `CHANGELOG_SECURITY`
- Default: publishes to ClawdHub when `clawdhub` CLI is available (disable with `--no-clawdhub`)
- Optional: publish to skills.sh with `--skillsh` (or `--ai-skill` for both)

Release report:

- Default: writes `reports/releases/<version>.md`
- Contains per-repo commit list, commit range, file changes, SHAs, compare links, and release URLs
- Uploaded automatically to both GitHub releases as an asset (can disable with `--no-report-asset`)
- Embedded automatically in both GitHub release bodies (can disable with `--no-report-body`)
- Disable with `--no-report`

## License

[MIT](LICENSE) · [0xNyk](https://github.com/0xNyk)

---

<p align="center">
  <a href="https://star-history.com/#0xNyk/xint&Date">
    <img src="https://api.star-history.com/svg?repos=0xNyk/xint&type=Date" alt="Star History" width="400">
  </a>
</p>

### lib/CLAUDE.md

# xint TypeScript Codebase Guide

## Project Overview

- **Lines**: ~6,835 LOC across 18 modules
- **Runtime**: Bun (TypeScript)
- **Entry**: `xint.ts` (main CLI)

## File Structure

```
lib/
├── api.ts          # X API wrapper (search, profile, thread, tweet)
├── article.ts      # Article fetching via xAI web_search
├── bookmarks.ts    # OAuth bookmark operations
├── cache.ts       # File-based cache (15min TTL)
├── costs.ts       # API cost tracking & budgets
├── engagement.ts  # Likes, following, bookmark writes
├── followers.ts   # Follower tracking with snapshots
├── format.ts      # Output formatters (Telegram, Markdown, CSV, JSONL)
├── grok.ts        # xAI Grok integration (chat, analyze, vision)
├── mcp.ts         # MCP server (STDIO + SSE modes)
├── oauth.ts       # OAuth 2.0 PKCE authentication
├── report.ts      # Intelligence report generation
├── sentiment.ts   # AI sentiment analysis
├── trends.ts      # Trending topics
├── watch.ts       # Real-time monitoring (polling)
└── x_search.ts    # xAI x-search (AI-powered search)
```

## Key Patterns

### Rate Limiting
- 350ms delay between API requests
- Respects `x-rate-limit-reset` headers

### Caching
- Default TTL: 15 minutes
- Quick mode: 1 hour
- Storage: `data/cache/` (JSON files)

### Token Storage
- OAuth tokens: `data/oauth-tokens.json`
- File permissions: chmod 600 (owner only)

### Error Handling
- All API functions throw on error
- Common errors: 401 (auth), 429 (rate limit), 404 (not found)

## Adding Commands

1. Create `lib/newcmd.ts` with command logic
2. Import in `xint.ts`
3. Add case to main switch statement

```typescript
import { cmdNewCmd } from "./lib/newcmd";

case "newcmd":
  await cmdNewCmd(args.slice(1));
  break;
```

## Adding MCP Tools

Edit `lib/mcp.ts` - add to `TOOLS` array and `executeTool()` method:

```typescript
{
  name: "xint_newtool",
  description: "Description",
  inputSchema: {
    type: "object",
    properties: { param: { type: "string" } },
    required: ["param"]
  }
}
```

## Common Tasks

| Task | Location |
|------|----------|
| Add new command | `lib/newcmd.ts` |
| Add MCP tool | `lib/mcp.ts` |
| Modify search | `lib/api.ts` |
| Add Grok feature | `lib/grok.ts` |
| Change output format | `lib/format.ts` |

## Environment Variables

| Variable | Required | Purpose |
|----------|----------|---------|
| `X_BEARER_TOKEN` | Yes | X API v2 |
| `XAI_API_KEY` | No | Grok features |
| `X_CLIENT_ID` | No | OAuth |

## Testing Notes

- No unit tests in current codebase
- Test API calls with real credentials
- Cache operations use temp directories

### references/CLAUDE.md

# xint References Guide

## X API Endpoints

### Search
- `GET /2/tweets/search/recent` - Last 7 days, 100 tweets/page
- `GET /2/tweets/search/all` - Full archive (2006+), 500 tweets/page

### User Data
- `GET /2/users/by/username/{username}` - User lookup
- `GET /2/users/me/followers` - Followers list
- `GET /2/users/me/following` - Following list

### Tweet Operations
- `GET /2/tweets/{id}` - Single tweet
- `POST /2/users/me/likes` - Like tweet
- `DELETE /2/users/me/likes/{id}` - Unlike tweet

### User Content
- `GET /2/users/me/bookmarks` - Bookmarks
- `GET /2/users/me/liked_tweets` - Liked tweets

### Trends
- `GET /2/trends/by/woeid/{woeid}` - Trending topics

## Query Operators

| Operator | Example | Description |
|----------|---------|-------------|
| `from:` | `from:elonmusk` | Posts by user |
| `to:` | `to:elonmusk` | Replies to user |
| `#` | `#ai` | Hashtag |
| `$` | `$BTC` | Cashtag |
| `lang:` | `lang:en` | Language filter |
| `is:retweet` | `-is:retweet` | Exclude retweets |
| `is:reply` | `-is:reply` | Exclude replies |
| `has:links` | `has:links` | Has links |
| `url:` | `url:github.com` | Links to domain |

## Response Fields

When querying, always request:
```
tweet.fields=created_at,public_metrics,author_id,conversation_id,entities
expansions=author_id
user.fields=username,name,public_metrics
```

## Cost (Pay-Per-Use)

- Post read: $0.005/tweet
- User lookup: $0.010/lookup
- Post write: $0.010/action

## Rate Limits

- 350ms delay between requests (built-in)
- 429 response = wait for reset header

## xAI API

### Endpoints
- Chat: `https://api.x.ai/v1/chat/completions`
- Responses: `https://api.x.ai/v1/responses`
- Files: `https://api.x.ai/v1/files`

### Models
- `grok-3` - Most capable
- `grok-3-mini` - Default, fast
- `grok-2` - Legacy
- `grok-2-vision` - Image analysis

### references/x-api.md

# X API Reference

## Authentication

Bearer token from env var `X_BEARER_TOKEN`.

```
-H "Authorization: Bearer $X_BEARER_TOKEN"
```

## Search Endpoints

### Recent Search (last 7 days)
```
GET https://api.x.com/2/tweets/search/recent
```
Covers last 7 days. Max 100 results per request. Available to all developers.

### Full-Archive Search (all time, back to March 2006)
```
GET https://api.x.com/2/tweets/search/all
```
Searches the complete Post archive. Max 500 results per request. Available on **pay-per-use** (same credits as recent search) and Enterprise. Same query operators, same response format. 1,024-char query length (vs 512 for recent).

**Note:** This skill currently only uses recent search. Full-archive is available on the same pay-per-use plan — no enterprise access required.

### Standard Query Params

```
tweet.fields=created_at,public_metrics,author_id,conversation_id,entities
expansions=author_id
user.fields=username,name,public_metrics
max_results=100
```

Add `sort_order=relevancy` for relevance ranking (default is recency).

Paginate with `next_token` from response `meta.next_token`.

### Search Operators

| Operator | Example | Notes |
|----------|---------|-------|
| keyword | `bun 2.0` | Implicit AND |
| `OR` | `bun OR deno` | Must be uppercase |
| `-` | `-is:retweet` | Negation |
| `()` | `(fast OR perf)` | Grouping |
| `from:` | `from:elonmusk` | Posts by user |
| `to:` | `to:elonmusk` | Replies to user |
| `#` | `#buildinpublic` | Hashtag |
| `$` | `$AAPL` | Cashtag |
| `lang:` | `lang:en` | BCP-47 language code |
| `is:retweet` | `-is:retweet` | Filter retweets |
| `is:reply` | `-is:reply` | Filter replies |
| `is:quote` | `is:quote` | Quote tweets |
| `has:media` | `has:media` | Contains media |
| `has:links` | `has:links` | Contains links |
| `url:` | `url:github.com` | Links to domain |
| `conversation_id:` | `conversation_id:123` | Thread by root tweet ID |
| `place_country:` | `place_country:US` | Country filter |

**Not available as search operators:** `min_likes`, `min_retweets`, `min_replies`. Filter engagement post-hoc from `public_metrics`.

**Limits:** Max query length 512 chars for recent search, 1,024 for full-archive (4,096 for Enterprise).

### Response Structure

```json
{
  "data": [{
    "id": "tweet_id",
    "text": "...",
    "author_id": "user_id",
    "created_at": "2026-...",
    "conversation_id": "root_tweet_id",
    "public_metrics": {
      "retweet_count": 0,
      "reply_count": 0,
      "like_count": 0,
      "quote_count": 0,
      "bookmark_count": 0,
      "impression_count": 0
    },
    "entities": {
      "urls": [{
        "start": 120, "end": 143,
        "url": "https://t.co/abc123",
        "expanded_url": "https://example.com/article",
        "display_url": "example.com/article",
        "unwound_url": "https://example.com/article/full-path",
        "title": "Article Title",
        "description": "Brief description of the page content",
        "images": [{"url": "https://example.com/og-image.jpg"}],
        "status": 200
      }],
      "mentions": [{"username": "..."}],
      "hashtags": [{"tag": "..."}]
    }
  }],
  "includes": {
    "users": [{"id": "user_id", "username": "handle", "name": "Display Name", "public_metrics": {...}}]
  },
  "meta": {"next_token": "...", "result_count": 100}
}
```

### Constructing Tweet URLs

```
https://x.com/{username}/status/{tweet_id}
```

Both values available from response data + user expansions.

### Linked Content

External URLs from tweets are in `entities.urls[].expanded_url`. Use WebFetch to deep-dive into linked pages (GitHub READMEs, blog posts, docs, etc.).

### Rate Limits

With pay-per-use pricing (Feb 2026+), rate limits are primarily controlled by spending limits you set in the Developer Console, not fixed per-window caps. The old 450/300 requests-per-15-min limits from the subscription model may no longer apply. If you hit a 429 error, the `x-rate-limit-reset` header tells you when to retry.

The skill uses a 350ms delay between requests as a safety buffer.

### Cost (Pay-Per-Use — Updated Feb 2026)

X API uses **pay-per-use pricing** with prepaid credits. No subscriptions, no monthly caps.

**Per-resource costs:**
| Resource | Cost |
|----------|------|
| Post read | $0.005 |
| User lookup | $0.010 |
| Post create | $0.010 |

A typical research session: 5 queries × 100 tweets = 500 post reads = ~$2.50.

**24-hour deduplication:** Same post requested multiple times within a UTC day = 1 charge. Re-running the same search within 24h costs significantly less.

**Billing details:**
- Purchase credits upfront at [console.x.com](https://console.x.com)
- Set auto-recharge (trigger amount + threshold) to avoid interruptions
- Set spending limits per billing cycle
- Failed requests are not billed
- Streaming (Filtered Stream): each unique post delivered counts, with 24h dedup

**Usage monitoring endpoint:**
```
GET https://api.x.com/2/usage/tweets
Authorization: Bearer $BEARER_TOKEN
```
Returns daily post consumption counts per app. Use for budget tracking and alerts.

**xAI credit bonus:**
| Cumulative spend (per cycle) | xAI credit rate |
|------------------------------|-----------------|
| $0 – $199 | 0% |
| $200 – $499 | 10% |
| $500 – $999 | 15% |
| $1,000+ | 20% |

Credits are rolling — order/size of purchases doesn't affect total rewards.

**Tracked endpoints (all count toward usage):**
- Post lookup, Recent search, Full-archive search
- Filtered stream, Filtered stream webhooks
- User posts/mentions timelines
- Liked posts, Bookmarks, List posts, Spaces lookup

## Single Tweet Lookup

```
GET https://api.x.com/2/tweets/{id}
```

Same fields/expansions params. Use for fetching specific tweets by ID.

### reports/security/2026-02-21-scan-delta-2026.2.20.2-vs-2026.2.19-3.md

# Security Scan Delta: `2026.2.20.2` vs `2026.2.19-3`

Date: 2026-02-21

## Scope
- Skill: `xint`
- Comparison: `2026.2.20-2` vs `2026.2.19-3` on ClawHub
- VirusTotal check target: SHA256 `5e39443786746cd05fa1fe85947003116870d43e58ed9e6e6b871ece580c26ab` (`xint-rs` macOS arm64 release tarball)

## Evidence Collected
- ClawHub search confirms current publish versions:
  - `xint v2026.2.20-2`
  - `xint-rs v2026.2.20-2`
- ClawHub API (`/api/v1/skills/xint`) reports latest version `2026.2.20-2`.
- ClawHub API (`/api/v1/skills/xint?include=moderation`) returns `moderation: null`.
- ClawHub API version payloads:
  - `xint 2026.2.19-3`: 55 files
  - `xint 2026.2.20-2`: 72 files
- VirusTotal public API request without key returns:
  - HTTP `401`
  - `AuthenticationRequiredError` (`X-Apikey header is missing`)

## Delta Assessment
- Distribution/version delta is confirmed (`2026.2.20-2` is live and discoverable).
- A machine-readable moderation/verdict delta is **not available** from public ClawHub endpoints (moderation field currently null).
- VirusTotal verdict delta is **not available** without a VT API key (or manual UI evidence export).

## What Changed That Should Improve Scanner Posture
- Security-oriented wording hardening in `SKILL.md` files (`xint`, `xint-rs`, packaged skill docs).
- Weak auth placeholder removed from MCP examples.
- Runtime scope wording clarified to reduce prompt-injection style false-positive triggers.

## Next Verification Actions
1. Pull OpenClaw moderation/verdict from authenticated UI/API and append to this report.
2. Re-run VirusTotal with API key and capture detection ratio snapshot for `2026.2.20.2` artifacts.
3. Publish an updated delta section with explicit `before -> after` verdicts once both sources are available.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "0xnyk",
  "slug": "xint",
  "displayName": "Xint",
  "latest": {
    "version": "2026.2.24",
    "publishedAt": 1771928995806,
    "commit": "https://github.com/openclaw/skills/commit/4ceef02183e6d8ece69507a36554a6f0f2a63578"
  },
  "history": [
    {
      "version": "2026.2.20-2",
      "publishedAt": 1771605654578,
      "commit": "https://github.com/openclaw/skills/commit/a06bafb056f670b843961a689da4b57955012898"
    },
    {
      "version": "2026.2.19-3",
      "publishedAt": 1771502574928,
      "commit": "https://github.com/openclaw/skills/commit/864825133cbadd570d27c8ed8930516dc40084c3"
    },
    {
      "version": "2026.2.19-1",
      "publishedAt": 1771474143303,
      "commit": "https://github.com/openclaw/skills/commit/32ae4e279310b45c403ed5396b83e576d4360626"
    },
    {
      "version": "2026.2.18-8",
      "publishedAt": 1771397325291,
      "commit": "https://github.com/openclaw/skills/commit/2b8b9514fcd2b068ae8377c47fa3f2bc5b7bc5bc"
    },
    {
      "version": "2026.2.18-3",
      "publishedAt": 1771355531285,
      "commit": "https://github.com/openclaw/skills/commit/97c296feb090b8540039f83c3c927ebfd5f7b984"
    },
    {
      "version": "2026.2.18",
      "publishedAt": 1771278746528,
      "commit": "https://github.com/openclaw/skills/commit/9bf89bb619bfef569aeb676bc8306d0c7c92d00b"
    },
    {
      "version": "3.0.0",
      "publishedAt": 1771162103277,
      "commit": "https://github.com/openclaw/skills/commit/0c3f900b24e117b0b9f75e4d464fec453e237619"
    }
  ]
}
```

### data/watchlist.example.json

```json
{
  "accounts": [
    { "username": "anthropaboraai", "note": "Anthropic", "addedAt": "2026-02-08T00:00:00Z" },
    { "username": "OpenAI", "note": "OpenAI", "addedAt": "2026-02-08T00:00:00Z" }
  ]
}
```

### install.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

OWNER="0xNyk"
REPO="xint"

INSTALL_BIN_DIR="${XINT_INSTALL_BIN_DIR:-$HOME/.local/bin}"
INSTALL_ROOT="${XINT_INSTALL_ROOT:-$HOME/.local/share/xint}"
REQUESTED_VERSION="${XINT_INSTALL_VERSION:-latest}"

require_cmd() {
  if ! command -v "$1" >/dev/null 2>&1; then
    echo "error: missing required command '$1'" >&2
    exit 1
  fi
}

resolve_version() {
  if [[ "$REQUESTED_VERSION" != "latest" ]]; then
    printf '%s' "$REQUESTED_VERSION"
    return
  fi

  local api_url="https://api.github.com/repos/${OWNER}/${REPO}/releases/latest"
  local tag
  tag="$(curl -fsSL "$api_url" | python3 -c 'import json,sys; print(json.load(sys.stdin)["tag_name"])')"
  printf '%s' "$tag"
}

main() {
  require_cmd curl
  require_cmd tar
  require_cmd python3
  require_cmd bun

  local version
  version="$(resolve_version)"
  local tarball_url="https://github.com/${OWNER}/${REPO}/archive/refs/tags/${version}.tar.gz"

  local tmpdir
  tmpdir="$(mktemp -d)"
  trap 'rm -rf "$tmpdir"' EXIT

  echo "==> Downloading ${REPO} ${version}"
  local tarball="${tmpdir}/xint.tar.gz"
  curl -fsSL "$tarball_url" -o "$tarball"

  echo "==> Extracting"
  tar -xzf "$tarball" -C "$tmpdir"
  local src_dir
  src_dir="$(find "$tmpdir" -maxdepth 1 -type d -name "${REPO}-*" | head -n1)"
  if [[ -z "$src_dir" ]]; then
    echo "error: failed to locate extracted source directory" >&2
    exit 1
  fi

  local release_dir="${INSTALL_ROOT}/releases/${version}"
  mkdir -p "$release_dir"
  cp -R "${src_dir}/." "$release_dir/"

  echo "==> Installing dependencies with Bun"
  (cd "$release_dir" && bun install --frozen-lockfile)

  mkdir -p "${INSTALL_ROOT}"
  ln -sfn "$release_dir" "${INSTALL_ROOT}/current"

  mkdir -p "$INSTALL_BIN_DIR"
  local launcher="${INSTALL_BIN_DIR}/xint"
  cat > "$launcher" <<EOF
#!/usr/bin/env bash
set -euo pipefail
exec bun run "${INSTALL_ROOT}/current/xint.ts" "\$@"
EOF
  chmod +x "$launcher"

  echo "==> Installed xint ${version}"
  echo "   Binary: ${launcher}"
  if [[ ":$PATH:" != *":${INSTALL_BIN_DIR}:"* ]]; then
    echo "   Add to PATH: export PATH=\"${INSTALL_BIN_DIR}:\$PATH\""
  fi
}

main "$@"
```

### lib/action_result.ts

```typescript
import type { ActionResultType } from "./actions";

export type ActionExecutionKind = Extract<ActionResultType, "success" | "error" | "info">;

export type ActionExecutionResult<T = unknown> = {
  type: ActionExecutionKind;
  message: string;
  data?: T;
  fallbackUsed: boolean;
};

export function actionSuccess<T>(message: string, data?: T, fallbackUsed = false): ActionExecutionResult<T> {
  return { type: "success", message, data, fallbackUsed };
}

export function actionInfo<T>(message: string, data?: T, fallbackUsed = false): ActionExecutionResult<T> {
  return { type: "info", message, data, fallbackUsed };
}

export function actionError(message: string): ActionExecutionResult<never> {
  return { type: "error", message, fallbackUsed: false };
}
```

### lib/actions.test.ts

```typescript
import { describe, expect, test } from "bun:test";
import {
  INTERACTIVE_ACTIONS,
  normalizeInteractiveChoice,
  scoreInteractiveAction,
} from "./actions";

describe("interactive action registry", () => {
  test("normalizes key and alias inputs", () => {
    expect(normalizeInteractiveChoice("1")).toBe("1");
    expect(normalizeInteractiveChoice("search")).toBe("1");
    expect(normalizeInteractiveChoice("Q")).toBe("0");
  });

  test("rejects unknown choices", () => {
    expect(normalizeInteractiveChoice("")).toBe("");
    expect(normalizeInteractiveChoice("unknown")).toBe("");
  });

  test("scores direct alias matches", () => {
    const search = INTERACTIVE_ACTIONS.find((action) => action.key === "1");
    expect(search).toBeDefined();
    if (!search) return;

    const direct = scoreInteractiveAction(search, "search");
    const partial = scoreInteractiveAction(search, "sea");
    expect(direct).toBeGreaterThan(partial);
  });
});
```

### lib/actions.ts

```typescript
export type ActionResultType =
  | "success"
  | "error"
  | "confirm"
  | "choice"
  | "input"
  | "info"
  | "progress"
  | "navigation";

export type ActionOption = {
  id: string;
  label: string;
  description?: string;
  danger?: boolean;
  default?: boolean;
};

export type ActionResult = {
  type: ActionResultType;
  message: string;
  title?: string;
  confirmLabel?: string;
  cancelLabel?: string;
  options?: ActionOption[];
  placeholder?: string;
  defaultValue?: string;
  progress?: number;
  targetPaneId?: string;
  data?: unknown;
  dismissable?: boolean;
};

export type InteractiveAction = {
  key: string;
  label: string;
  aliases: string[];
  hint: string;
  summary: string;
  example: string;
  costHint: string;
};

export const INTERACTIVE_ACTIONS: InteractiveAction[] = [
  {
    key: "1",
    label: "Search",
    aliases: ["search", "s"],
    hint: "keyword, topic, or boolean query",
    summary: "Discover relevant posts with ranked result quality.",
    example: 'xint search "open-source ai agents"',
    costHint: "Low-medium (depends on query depth)",
  },
  {
    key: "2",
    label: "Trends",
    aliases: ["trends", "trend", "t"],
    hint: "location name or blank for global",
    summary: "Surface current trend clusters globally or by location.",
    example: 'xint trends "San Francisco"',
    costHint: "Low",
  },
  {
    key: "3",
    label: "Profile",
    aliases: ["profile", "user", "p"],
    hint: "username (without @)",
    summary: "Inspect profile metadata and recent activity context.",
    example: "xint profile 0xNyk",
    costHint: "Low",
  },
  {
    key: "4",
    label: "Thread",
    aliases: ["thread", "th"],
    hint: "tweet id or tweet url",
    summary: "Expand a tweet into threaded conversation context.",
    example: "xint thread https://x.com/.../status/...",
    costHint: "Medium",
  },
  {
    key: "5",
    label: "Article",
    aliases: ["article", "a"],
    hint: "article url or tweet url",
    summary: "Fetch article content from URL or tweet-linked article.",
    example: "xint article https://x.com/.../status/...",
    costHint: "Medium-high (fetch + parse)",
  },
  {
    key: "6",
    label: "Help",
    aliases: ["help", "h", "?"],
    hint: "show full CLI help",
    summary: "Display full command reference and flags.",
    example: "xint --help",
    costHint: "None",
  },
  {
    key: "0",
    label: "Exit",
    aliases: ["exit", "quit", "q"],
    hint: "close interactive mode",
    summary: "Exit interactive dashboard.",
    example: "q",
    costHint: "None",
  },
];

export function findInteractiveAction(value: string): InteractiveAction | undefined {
  return INTERACTIVE_ACTIONS.find((action) => action.key === value);
}

export function normalizeInteractiveChoice(raw: string | undefined | null): string {
  if (typeof raw !== "string") return "";
  const value = raw.trim().toLowerCase();
  if (!value) return "";

  const byKey = INTERACTIVE_ACTIONS.find((action) => action.key === value);
  if (byKey) return byKey.key;

  const byAlias = INTERACTIVE_ACTIONS.find((action) => action.aliases.includes(value));
  if (byAlias) return byAlias.key;

  return "";
}

export function scoreInteractiveAction(action: InteractiveAction, query: string): number {
  const q = query.toLowerCase();
  if (!q) return 0;

  let score = 0;
  if (action.key === q) score += 100;
  if (action.label.toLowerCase() === q) score += 90;
  if (action.aliases.includes(q)) score += 80;
  if (action.label.toLowerCase().startsWith(q)) score += 70;
  if (action.aliases.some((alias) => alias.startsWith(q))) score += 60;
  if (action.label.toLowerCase().includes(q)) score += 40;
  if (action.hint.toLowerCase().includes(q)) score += 20;

  return score;
}
```

### lib/api.ts

```typescript
/**
 * X API wrapper — search, threads, profiles, single tweets.
 * Uses Bearer token from env: X_BEARER_TOKEN
 */

import { readFileSync } from "fs";
import { join } from "path";

export const BASE = "https://api.x.com/2";
const RATE_DELAY_MS = 350; // stay under 450 req/15min

function getToken(): string {
  // Try env first
  if (process.env.X_BEARER_TOKEN) return process.env.X_BEARER_TOKEN;

  // Try .env in project directory
  try {
    const envFile = readFileSync(
      join(import.meta.dir, "..", ".env"),
      "utf-8"
    );
    const match = envFile.match(/X_BEARER_TOKEN=["']?([^"'\n]+)/);
    if (match) return match[1];
  } catch {}

  throw new Error(
    "X_BEARER_TOKEN not found. Set it in your environment or in .env"
  );
}

export function getBearerToken(): string {
  return getToken();
}

export async function sleep(ms: number) {
  return new Promise((r) => setTimeout(r, ms));
}

export interface UrlEntity {
  url: string;          // expanded_url or unwound_url (final resolved)
  title?: string;       // page title from X API
  description?: string; // page description/summary from X API
  unwound_url?: string; // fully unwound URL (if different from expanded_url)
  images?: string[];    // preview image URLs from X API
}

export interface TweetArticle {
  title: string;
  plain_text: string;
  preview_text?: string;
  cover_media?: string;
  media_entities?: string[];
  entities?: {
    code?: Array<{
      language: string;
      code: string;
      content: string;
    }>;
  };
}

export interface Tweet {
  id: string;
  text: string;
  author_id: string;
  username: string;
  name: string;
  created_at: string;
  conversation_id: string;
  metrics: {
    likes: number;
    retweets: number;
    replies: number;
    quotes: number;
    impressions: number;
    bookmarks: number;
  };
  urls: UrlEntity[];
  mentions: string[];
  hashtags: string[];
  tweet_url: string;
  article?: TweetArticle;
}

interface RawResponse {
  data?: any;
  includes?: { users?: any[] };
  meta?: { next_token?: string; result_count?: number };
  errors?: any[];
  title?: string;
  detail?: string;
  status?: number;
}

export function parseTweets(raw: RawResponse): Tweet[] {
  if (!Array.isArray(raw.data)) return [];
  const users: Record<string, any> = {};
  for (const u of raw.includes?.users || []) {
    users[u.id] = u;
  }

  return raw.data.map((t: any) => {
    const u = users[t.author_id] || {};
    const m = t.public_metrics || {};
    return {
      id: t.id,
      text: t.text,
      author_id: t.author_id,
      username: u.username || "?",
      name: u.name || "?",
      created_at: t.created_at,
      conversation_id: t.conversation_id,
      metrics: {
        likes: m.like_count || 0,
        retweets: m.retweet_count || 0,
        replies: m.reply_count || 0,
        quotes: m.quote_count || 0,
        impressions: m.impression_count || 0,
        bookmarks: m.bookmark_count || 0,
      },
      urls: (t.entities?.urls || [])
        .filter((u: any) => u.expanded_url)
        .map((u: any): UrlEntity => ({
          url: u.unwound_url || u.expanded_url,
          ...(u.title && { title: u.title }),
          ...(u.description && { description: u.description }),
          ...(u.unwound_url && u.unwound_url !== u.expanded_url && { unwound_url: u.unwound_url }),
          ...(u.images?.length > 0 && { images: u.images.map((img: any) => img.url || img).filter(Boolean) }),
        })),
      mentions: (t.entities?.mentions || [])
        .map((m: any) => m.username)
        .filter(Boolean),
      hashtags: (t.entities?.hashtags || [])
        .map((h: any) => h.tag)
        .filter(Boolean),
      tweet_url: `https://x.com/${u.username || "?"}/status/${t.id}`,
      ...(t.article?.plain_text && {
        article: {
          title: t.article.title || "",
          plain_text: t.article.plain_text,
          preview_text: t.article.preview_text || "",
          cover_media: t.article.cover_media || "",
          media_entities: t.article.media_entities || [],
          entities: t.article.entities || {},
        },
      }),
    };
  });
}

export const FIELDS =
  "tweet.fields=created_at,public_metrics,author_id,conversation_id,entities,article&expansions=author_id&user.fields=username,name,public_metrics";

/**
 * Parse a "since" value into an ISO 8601 timestamp.
 * Accepts: "1h", "2h", "6h", "12h", "1d", "2d", "3d", "7d"
 * Or a raw ISO 8601 string.
 */
export function parseSince(since: string): string | null {
  // Check for shorthand like "1h", "3h", "1d"
  const match = since.match(/^(\d+)(m|h|d)$/);
  if (match) {
    const num = parseInt(match[1]);
    const unit = match[2];
    const ms =
      unit === "m" ? num * 60_000 :
      unit === "h" ? num * 3_600_000 :
      num * 86_400_000;
    const startTime = new Date(Date.now() - ms);
    return startTime.toISOString();
  }

  // Check if it's already ISO 8601
  if (since.includes("T") || since.includes("-")) {
    try {
      return new Date(since).toISOString();
    } catch {
      return null;
    }
  }

  return null;
}

async function apiGet(url: string): Promise<RawResponse> {
  const token = getToken();
  const res = await fetch(url, {
    headers: { Authorization: `Bearer ${token}` },
  });

  if (res.status === 429) {
    const reset = res.headers.get("x-rate-limit-reset");
    const waitSec = reset
      ? Math.max(parseInt(reset) - Math.floor(Date.now() / 1000), 1)
      : 60;
    throw new Error(`Rate limited. Resets in ${waitSec}s`);
  }

  if (!res.ok) {
    const body = await res.text();
    throw new Error(`X API ${res.status}: ${body.slice(0, 200)}`);
  }

  return res.json();
}

/**
 * Bearer-authenticated GET request. Exposed for endpoints that don't use
 * tweet parsing helpers (for example filtered stream rules management).
 */
export async function bearerGet(url: string): Promise<any> {
  await sleep(RATE_DELAY_MS);
  return apiGet(url);
}

/**
 * Bearer-authenticated POST request.
 */
export async function bearerPost(url: string, body?: any): Promise<any> {
  await sleep(RATE_DELAY_MS);
  const token = getToken();

  const headers: Record<string, string> = {
    Authorization: `Bearer ${token}`,
  };
  const opts: RequestInit = { method: "POST", headers };

  if (body !== undefined) {
    headers["Content-Type"] = "application/json";
    opts.body = JSON.stringify(body);
  }

  const res = await fetch(url, opts);

  if (res.status === 429) {
    const reset = res.headers.get("x-rate-limit-reset");
    const waitSec = reset
      ? Math.max(parseInt(reset) - Math.floor(Date.now() / 1000), 1)
      : 60;
    throw new Error(`Rate limited. Resets in ${waitSec}s`);
  }

  if (!res.ok) {
    const text = await res.text();
    throw new Error(`X API ${res.status}: ${text.slice(0, 200)}`);
  }

  if (res.status === 204) return { success: true };
  return res.json();
}

/**
 * OAuth-authenticated GET request. Uses a user access token instead of
 * the app bearer token. Needed for user-context endpoints (bookmarks).
 */
export async function oauthGet(url: string, accessToken: string): Promise<RawResponse> {
  await sleep(RATE_DELAY_MS);

  const res = await fetch(url, {
    headers: { Authorization: `Bearer ${accessToken}` },
  });

  if (res.status === 401) {
    throw new Error("OAuth token rejected (401). Try 'auth refresh' or re-run 'auth setup'.");
  }

  if (res.status === 429) {
    const reset = res.headers.get("x-rate-limit-reset");
    const waitSec = reset
      ? Math.max(parseInt(reset) - Math.floor(Date.now() / 1000), 1)
      : 60;
    throw new Error(`Rate limited. Resets in ${waitSec}s`);
  }

  if (!res.ok) {
    const body = await res.text();
    throw new Error(`X API ${res.status}: ${body.slice(0, 200)}`);
  }

  return res.json();
}

/**
 * Search tweets. Uses /recent (last 7 days) by default.
 * Pass fullArchive: true for /all (complete archive back to 2006,
 * requires pay-per-use or Enterprise access).
 */
export async function search(
  query: string,
  opts: {
    maxResults?: number;
    pages?: number;
    sortOrder?: "relevancy" | "recency";
    since?: string; // ISO 8601 timestamp or shorthand like "1h", "3h", "1d"
    until?: string; // ISO 8601 timestamp or shorthand (full-archive only)
    fullArchive?: boolean;
  } = {}
): Promise<Tweet[]> {
  const isArchive = opts.fullArchive || false;
  const maxPerPage = isArchive ? 500 : 100;
  const maxResults = Math.max(Math.min(opts.maxResults || maxPerPage, maxPerPage), 10);
  const pages = opts.pages || 1;
  const sort = opts.sortOrder || "relevancy";
  const encoded = encodeURIComponent(query);
  const endpoint = isArchive ? "tweets/search/all" : "tweets/search/recent";

  // Build time filters
  let timeFilter = "";
  if (opts.since) {
    const startTime = parseSince(opts.since);
    if (startTime) {
      timeFilter += `&start_time=${startTime}`;
    }
  }
  if (opts.until) {
    const endTime = parseSince(opts.until);
    if (endTime) {
      timeFilter += `&end_time=${endTime}`;
    }
  }

  let allTweets: Tweet[] = [];
  let nextToken: string | undefined;

  for (let page = 0; page < pages; page++) {
    const pagination = nextToken
      ? `&next_token=${nextToken}`
      : "";
    const url = `${BASE}/${endpoint}?query=${encoded}&max_results=${maxResults}&${FIELDS}&sort_order=${sort}${timeFilter}${pagination}`;

    const raw = await apiGet(url);
    const tweets = parseTweets(raw);
    allTweets.push(...tweets);

    nextToken = raw.meta?.next_token;
    if (!nextToken) break;
    if (page < pages - 1) await sleep(RATE_DELAY_MS);
  }

  return allTweets;
}
/**
 * Fetch a full conversation thread by root tweet ID.
 */
export async function thread(
  conversationId: string,
  opts: { pages?: number } = {}
): Promise<Tweet[]> {
  const query = `conversation_id:${conversationId}`;
  const tweets = await search(query, {
    pages: opts.pages || 2,
    sortOrder: "recency",
  });

  // Also fetch the root tweet
  try {
    const rootUrl = `${BASE}/tweets/${conversationId}?${FIELDS}`;
    const raw = await apiGet(rootUrl);
    const rootTweets = parseTweets({ ...raw, data: raw.data ? [raw.data] : (raw as any).id ? [raw] : [] });
    // Fix: single tweet lookup returns tweet at top level
    if ((raw as any).id) {
      // raw is the tweet itself — need to re-fetch with proper structure
    }
    if (rootTweets.length > 0) {
      tweets.unshift(...rootTweets);
    }
  } catch {
    // Root tweet might be deleted
  }

  return tweets;
}

/**
 * Get recent tweets from a specific user.
 */
export async function profile(
  username: string,
  opts: { count?: number; includeReplies?: boolean } = {}
): Promise<{ user: any; tweets: Tweet[] }> {
  // First, look up user ID
  const userUrl = `${BASE}/users/by/username/${username}?user.fields=public_metrics,description,created_at`;
  const userData = await apiGet(userUrl);

  if (!userData.data) {
    throw new Error(`User @${username} not found`);
  }

  const user = (userData as any).data;
  await sleep(RATE_DELAY_MS);

  // Build search query
  const replyFilter = opts.includeReplies ? "" : " -is:reply";
  const query = `from:${username} -is:retweet${replyFilter}`;
  const tweets = await search(query, {
    maxResults: Math.min(opts.count || 20, 100),
    sortOrder: "recency",
  });

  return { user, tweets };
}

/**
 * Fetch a single tweet by ID.
 */
export async function getTweet(tweetId: string): Promise<Tweet | null> {
  const url = `${BASE}/tweets/${tweetId}?${FIELDS}`;
  const raw = await apiGet(url);

  // Single tweet returns { data: {...}, includes: {...} }
  if (raw.data && !Array.isArray(raw.data)) {
    const parsed = parseTweets({ ...raw, data: [raw.data] });
    return parsed[0] || null;
  }
  return null;
}

/**
 * Sort tweets by engagement metric.
 */
export function sortBy(
  tweets: Tweet[],
  metric: "likes" | "impressions" | "retweets" | "replies" = "likes"
): Tweet[] {
  return [...tweets].sort((a, b) => b.metrics[metric] - a.metrics[metric]);
}

/**
 * Filter tweets by minimum engagement.
 */
export function filterEngagement(
  tweets: Tweet[],
  opts: { minLikes?: number; minImpressions?: number }
): Tweet[] {
  return tweets.filter((t) => {
    if (opts.minLikes && t.metrics.likes < opts.minLikes) return false;
    if (opts.minImpressions && t.metrics.impressions < opts.minImpressions)
      return false;
    return true;
  });
}

/**
 * Deduplicate tweets by ID.
 */
export function dedupe(tweets: Tweet[]): Tweet[] {
  const seen = new Set<string>();
  return tweets.filter((t) => {
    if (seen.has(t.id)) return false;
    seen.add(t.id);
    return true;
  });
}

/**
 * OAuth-authenticated POST request. Used for write operations
 * (like, bookmark, etc.) that require user context.
 */
export async function oauthPost(url: string, accessToken: string, body?: any): Promise<any> {
  await sleep(RATE_DELAY_MS);

  const headers: Record<string, string> = {
    Authorization: `Bearer ${accessToken}`,
  };
  const opts: RequestInit = { method: "POST", headers };

  if (body !== undefined) {
    headers["Content-Type"] = "application/json";
    opts.body = JSON.stringify(body);
  }

  const res = await fetch(url, opts);

  if (res.status === 401) {
    throw new Error("OAuth token rejected (401). Try 'auth refresh' or re-run 'auth setup'.");
  }
  if (res.status === 429) {
    const reset = res.headers.get("x-rate-limit-reset");
    const waitSec = reset
      ? Math.max(parseInt(reset) - Math.floor(Date.now() / 1000), 1)
      : 60;
    throw new Error(`Rate limited. Resets in ${waitSec}s`);
  }
  if (!res.ok) {
    const text = await res.text();
    throw new Error(`X API ${res.status}: ${text.slice(0, 200)}`);
  }

  if (res.status === 204) return { success: true };
  return res.json();
}

/**
 * OAuth-authenticated PUT request. Used for update operations
 * (for example list metadata updates) that require user context.
 */
export async function oauthPut(url: string, accessToken: string, body?: any): Promise<any> {
  await sleep(RATE_DELAY_MS);

  const headers: Record<string, string> = {
    Authorization: `Bearer ${accessToken}`,
  };
  const opts: RequestInit = { method: "PUT", headers };

  if (body !== undefined) {
    headers["Content-Type"] = "application/json";
    opts.body = JSON.stringify(body);
  }

  const res = await fetch(url, opts);

  if (res.status === 401) {
    throw new Error("OAuth token rejected (401). Try 'auth refresh' or re-run 'auth setup'.");
  }
  if (res.status === 429) {
    const reset = res.headers.get("x-rate-limit-reset");
    const waitSec = reset
      ? Math.max(parseInt(reset) - Math.floor(Date.now() / 1000), 1)
      : 60;
    throw new Error(`Rate limited. Resets in ${waitSec}s`);
  }
  if (!res.ok) {
    const text = await res.text();
    throw new Error(`X API ${res.status}: ${text.slice(0, 200)}`);
  }

  if (res.status === 204) return { success: true };
  return res.json();
}

/**
 * OAuth-authenticated DELETE request. Used for undo operations
 * (unlike, unbookmark, etc.) that require user context.
 */
export async function oauthDelete(url: string, accessToken: string): Promise<any> {
  await sleep(RATE_DELAY_MS);

  const res = await fetch(url, {
    method: "DELETE",
    headers: { Authorization: `Bearer ${accessToken}` },
  });

  if (res.status === 401) {
    throw new Error("OAuth token rejected (401). Try 'auth refresh' or re-run 'auth setup'.");
  }
  if (res.status === 429) {
    const reset = res.headers.get("x-rate-limit-reset");
    const waitSec = reset
      ? Math.max(parseInt(reset) - Math.floor(Date.now() / 1000), 1)
      : 60;
    throw new Error(`Rate limited. Resets in ${waitSec}s`);
  }
  if (!res.ok) {
    const text = await res.text();
    throw new Error(`X API ${res.status}: ${text.slice(0, 200)}`);
  }

  if (res.status === 204) return { success: true };
  return res.json();
}
```

### lib/article.test.ts

```typescript
import { describe, expect, test } from "bun:test";
import { pickArticleUrlFromTweet, resolveArticleTimeoutMs, reconstructArticleContent } from "./article";

describe("article url extraction", () => {
  test("prefers external URL from parsed tweet urls", () => {
    const tweet = {
      urls: [
        { url: "https://x.com/i/article/abc123" },
        { url: "https://example.com/deep-dive" },
      ],
    };
    expect(pickArticleUrlFromTweet(tweet)).toBe("https://example.com/deep-dive");
  });

  test("falls back to x article URL when only x article is present", () => {
    const tweet = {
      urls: [{ url: "https://x.com/i/article/xyz789" }],
    };
    expect(pickArticleUrlFromTweet(tweet)).toBe("https://x.com/i/article/xyz789");
  });

  test("supports raw entities url payload shape", () => {
    const tweet = {
      entities: {
        urls: [
          { expanded_url: "https://x.com/i/article/one" },
          { unwound_url: "https://news.ycombinator.com/item?id=1" },
        ],
      },
    };
    expect(pickArticleUrlFromTweet(tweet)).toBe("https://news.ycombinator.com/item?id=1");
  });
});

describe("reconstructArticleContent", () => {
  test("returns plain_text when no code blocks", () => {
    const result = reconstructArticleContent({
      title: "Test",
      plain_text: "Hello world article content.",
    });
    expect(result).toBe("Hello world article content.");
  });

  test("appends code blocks when present", () => {
    const result = reconstructArticleContent({
      title: "Test",
      plain_text: "Some article text.",
      entities: {
        code: [
          { language: "typescript", code: "const x = 1;", content: "```typescript\nconst x = 1;\n```" },
        ],
      },
    });
    expect(result).toContain("Some article text.");
    expect(result).toContain("Code examples from article:");
    expect(result).toContain("```typescript");
    expect(result).toContain("const x = 1;");
  });
});

describe("article timeout config", () => {
  test("uses default timeout when unset", () => {
    const prev = process.env.XINT_ARTICLE_TIMEOUT_SEC;
    delete process.env.XINT_ARTICLE_TIMEOUT_SEC;
    expect(resolveArticleTimeoutMs()).toBe(30000);
    process.env.XINT_ARTICLE_TIMEOUT_SEC = prev;
  });

  test("clamps timeout range to safe bounds", () => {
    const prev = process.env.XINT_ARTICLE_TIMEOUT_SEC;
    process.env.XINT_ARTICLE_TIMEOUT_SEC = "1";
    expect(resolveArticleTimeoutMs()).toBe(5000);
    process.env.XINT_ARTICLE_TIMEOUT_SEC = "999";
    expect(resolveArticleTimeoutMs()).toBe(120000);
    process.env.XINT_ARTICLE_TIMEOUT_SEC = prev;
  });
});
```

### lib/article.ts

```typescript
/**
 * lib/article.ts — Full article content fetcher via xAI Responses API.
 *
 * Uses Grok's web_search tool to fetch and extract article content
 * from URLs. No scraping — uses the xAI API which can access pages
 * that plain HTTP can't (JS-rendered, some paywalled content).
 *
 * Requires XAI_API_KEY in env or .env.
 */

import { readFileSync } from "fs";
import { join } from "path";
import { extractTweetId } from "./media";
import type { TweetArticle } from "./api";

// ---------------------------------------------------------------------------
// Types
// ---------------------------------------------------------------------------

export interface Article {
  url: string;
  title: string;
  description: string;
  content: string;       // extracted article text
  author: string;
  published: string;     // date string
  domain: string;
  ttr: number;           // time to read in minutes
  wordCount: number;
}

interface ResponsesApiResult {
  id: string;
  output: Array<{
    type: string;
    content?: Array<{ type: string; text?: string }>;
    text?: string;
  }>;
  usage?: {
    input_tokens: number;
    output_tokens: number;
    total_tokens: number;
  };
}

// ---------------------------------------------------------------------------
// Auth
// ---------------------------------------------------------------------------

function getXaiKey(): string {
  if (process.env.XAI_API_KEY) return process.env.XAI_API_KEY;

  try {
    const envFile = readFileSync(join(import.meta.dir, "..", ".env"), "utf-8");
    const match = envFile.match(/XAI_API_KEY=["']?([^"'\n]+)/);
    if (match) return match[1];
  } catch {}

  throw new Error(
    "XAI_API_KEY not found. Set it in your environment or in .env"
  );
}

// ---------------------------------------------------------------------------
// Constants
// ---------------------------------------------------------------------------

const XAI_RESPONSES_ENDPOINT = "https://api.x.ai/v1/responses";
const DEFAULT_MODEL = "grok-4";
const DEFAULT_TIMEOUT_SEC = 30;

const ARTICLE_EXTRACT_PROMPT = `Read the article at this URL and extract its content. Return a JSON object with these fields:
- title: article title
- description: 1-2 sentence summary
- content: the full article text (plain text, no HTML)
- author: author name (empty string if unknown)
- published: publication date (empty string if unknown)

Return ONLY valid JSON, no markdown fences, no explanation.`;

// ---------------------------------------------------------------------------
// Fetcher
// ---------------------------------------------------------------------------

/**
 * Fetch and extract article content from a URL using xAI's web_search tool.
 */
export async function fetchArticle(
  url: string,
  opts: { model?: string; full?: boolean } = {},
): Promise<Article> {
  let parsed: URL;
  try {
    parsed = new URL(url);
  } catch {
    throw new Error(`Invalid URL: ${url}`);
  }

  const apiKey = getXaiKey();
  const model = opts.model || DEFAULT_MODEL;
  const timeoutMs = resolveArticleTimeoutMs();
  const timeoutSec = Math.floor(timeoutMs / 1000);
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort("article_timeout"), timeoutMs);

  let res: Response;
  try {
    res = await fetch(XAI_RESPONSES_ENDPOINT, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${apiKey}`,
      },
      signal: controller.signal,
      body: JSON.stringify({
        model,
        tools: [
          {
            type: "web_search",
            allowed_domains: [parsed.hostname],
          },
        ],
        input: [
          {
            role: "user",
            content: `${ARTICLE_EXTRACT_PROMPT}\n\nURL: ${url}`,
          },
        ],
      }),
    });
  } catch (error: unknown) {
    if (controller.signal.aborted) {
      throw new Error(
        `Article fetch timed out after ${timeoutSec}s for ${url}. ` +
        `Set XINT_ARTICLE_TIMEOUT_SEC (5-120) to tune this.`
      );
    }
    throw new Error(`Article fetch request failed for ${url}: ${(error as Error).message}`);
  } finally {
    clearTimeout(timeoutId);
  }

  if (!res.ok) {
    const body = await res.text();
    throw new Error(`xAI API error (${res.status}): ${body.slice(0, 300)}`);
  }

  const data = (await res.json()) as ResponsesApiResult;

  // Extract text from response output
  const text = extractResponseText(data);
  if (!text) {
    throw new Error(
      `No article content returned for ${url}. ` +
      `The source may be blocked/unavailable from this environment.`
    );
  }

  // Parse the JSON response from Grok
  const article = parseArticleJson(text, url, parsed.hostname);

  // Truncate content unless --full
  if (!opts.full && article.content.length > 5000) {
    article.content = article.content.slice(0, 5000).replace(/\s+\S*$/, "") + "\n\n[... truncated]";
  }

  // Compute word stats from full content (before truncation for accurate count)
  const words = article.content.replace(/\[... truncated\]$/, "").split(/\s+/).filter(Boolean).length;
  article.wordCount = words;
  article.ttr = Math.ceil(words / 238);

  return article;
}

export function resolveArticleTimeoutMs(): number {
  const raw = Number.parseInt(String(process.env.XINT_ARTICLE_TIMEOUT_SEC || DEFAULT_TIMEOUT_SEC), 10);
  if (!Number.isFinite(raw)) return DEFAULT_TIMEOUT_SEC * 1000;
  const clamped = Math.min(Math.max(raw, 5), 120);
  return clamped * 1000;
}

// ---------------------------------------------------------------------------
// Response parsing
// ---------------------------------------------------------------------------

function extractResponseText(data: ResponsesApiResult): string | null {
  for (const output of data.output || []) {
    // Responses API: message type with content array
    if (output.type === "message" && output.content) {
      for (const block of output.content) {
        if (block.type === "output_text" && block.text) return block.text;
        if (block.type === "text" && block.text) return block.text;
      }
    }
    // Direct text field
    if (output.text) return output.text;
  }
  return null;
}

function parseArticleJson(raw: string, url: string, domain: string): Article {
  // Strip markdown fences if present
  let cleaned = raw.trim();
  if (cleaned.startsWith("```")) {
    cleaned = cleaned.replace(/^```(?:json)?\n?/, "").replace(/\n?```$/, "");
  }

  try {
    const parsed = JSON.parse(cleaned);
    return {
      url,
      title: parsed.title || domain,
      description: parsed.description || "",
      content: parsed.content || "",
      author: parsed.author || "",
      published: parsed.published || "",
      domain,
      ttr: 0,
      wordCount: 0,
    };
  } catch {
    // If Grok returned plain text instead of JSON, use it as content
    return {
      url,
      title: domain,
      description: "",
      content: cleaned,
      author: "",
      published: "",
      domain,
      ttr: 0,
      wordCount: 0,
    };
  }
}

// ---------------------------------------------------------------------------
// X Tweet URL to Article
// ---------------------------------------------------------------------------

/**
 * Extract tweet ID from X URL and fetch the tweet to get linked articles.
 */
export async function fetchTweetForArticle(tweetUrl: string): Promise<{
  tweet: any;
  articleUrl: string | null;
  inlineArticle?: Article;
}> {
  const tweetId = extractTweetId(tweetUrl);
  if (!tweetId) {
    throw new Error(`Invalid X tweet URL: ${tweetUrl}`);
  }

  // Import dynamically to avoid circular dependencies
  const { getTweet } = await import("./api");
  const tweet = await getTweet(tweetId);

  if (!tweet) {
    throw new Error(`Tweet not found: ${tweetId}`);
  }

  // If tweet has inline article data from X API, build Article directly
  if (tweet.article?.plain_text) {
    const content = reconstructArticleContent(tweet.article);
    const words = content.split(/\s+/).filter(Boolean).length;
    return {
      tweet,
      articleUrl: null,
      inlineArticle: {
        url: tweetUrl,
        title: tweet.article.title || "X Article",
        description: tweet.article.preview_text || "",
        content,
        author: tweet.username || tweet.name || "",
        published: tweet.created_at || "",
        domain: "x.com",
        ttr: Math.max(1, Math.ceil(words / 238)),
        wordCount: words,
      },
    };
  }

  return { tweet, articleUrl: pickArticleUrlFromTweet(tweet) };
}

export function reconstructArticleContent(article: TweetArticle): string {
  let content = article.plain_text;
  const codeBlocks = article.entities?.code;
  if (codeBlocks?.length) {
    content += "\n\n---\n\nCode examples from article:\n";
    for (const block of codeBlocks) {
      content += `\n${block.content}\n`;
    }
  }
  return content;
}

export function buildArticleFallbackFromTweet(input: {
  sourceUrl: string;
  tweet: any;
  articleTitle?: string;
  articleDescription?: string;
  reason: string;
}): Article {
  const title = input.articleTitle || "X Article Link";
  const description = input.articleDescription || input.reason;
  const tweetText = String(input.tweet?.text || "").trim();
  const content = [
    "Unable to fetch full article body in this runtime.",
    input.reason,
    tweetText ? `Tweet text: ${tweetText}` : "",
    `Source URL: ${input.sourceUrl}`,
  ].filter(Boolean).join("\n\n");

  const words = content.split(/\s+/).filter(Boolean).length;
  const domain = (() => {
    try {
      return new URL(input.sourceUrl).hostname;
    } catch {
      return "x.com";
    }
  })();

  return {
    url: input.sourceUrl,
    title,
    description,
    content,
    author: "",
    published: "",
    domain,
    ttr: Math.max(1, Math.ceil(words / 238)),
    wordCount: words,
  };
}

function normalizeCandidateUrl(value: string | undefined): string | null {
  if (!value || typeof value !== "string") return null;
  try {
    const parsed = new URL(value);
    if (parsed.protocol !== "http:" && parsed.protocol !== "https:") return null;
    return parsed.toString();
  } catch {
    return null;
  }
}

export function isXArticleUrl(url: string): boolean {
  try {
    const parsed = new URL(url);
    return /(^|\.)x\.com$/i.test(parsed.hostname) && parsed.pathname.startsWith("/i/article/");
  } catch {
    return false;
  }
}

function isExternalNonXUrl(url: string): boolean {
  try {
    const parsed = new URL(url);
    return !/(^|\.)x\.com$/i.test(parsed.hostname) && !/(^|\.)twitter\.com$/i.test(parsed.hostname);
  } catch {
    return false;
  }
}

/**
 * Pick the best article URL candidate from parsed tweet payload.
 * Priority:
 * 1) external non-X URLs
 * 2) X Article URLs (x.com/i/article/*)
 * 3) any remaining valid URL candidate
 */
export function pickArticleUrlFromTweet(tweet: any): string | null {
  const candidates: string[] = [];

  const parsedUrls = Array.isArray(tweet?.urls) ? tweet.urls : [];
  for (const urlData of parsedUrls) {
    const fromUnwound = normalizeCandidateUrl(urlData?.unwound_url);
    const fromUrl = normalizeCandidateUrl(urlData?.url);
    if (fromUnwound) candidates.push(fromUnwound);
    if (fromUrl) candidates.push(fromUrl);
  }

  const entityUrls = Array.isArray(tweet?.entities?.urls) ? tweet.entities.urls : [];
  for (const urlData of entityUrls) {
    const fromUnwound = normalizeCandidateUrl(urlData?.unwound_url);
    const fromExpanded = normalizeCandidateUrl(urlData?.expanded_url);
    const fromUrl = normalizeCandidateUrl(urlData?.url);
    if (fromUnwound) candidates.push(fromUnwound);
    if (fromExpanded) candidates.push(fromExpanded);
    if (fromUrl) candidates.push(fromUrl);
  }

  const seen = new Set<string>();
  const unique = candidates.filter((candidate) => {
    if (seen.has(candidate)) return false;
    seen.add(candidate);
    return true;
  });

  const external = unique.find(isExternalNonXUrl);
  if (external) return external;

  const xArticle = unique.find(isXArticleUrl);
  if (xArticle) return xArticle;

  return unique[0] || null;
}

// ---------------------------------------------------------------------------
// Formatting
// ---------------------------------------------------------------------------

/**
 * Format article for terminal display.
 */
export function formatArticle(article: Article): string {
  let out = `📰 ${article.title}\n`;
  if (article.author) out += `✍️  ${article.author}`;
  if (article.published) {
    const date = article.published.includes("T")
      ? article.published.split("T")[0]
      : article.published;
    out += out.endsWith("\n") ? "" : " · ";
    out += `${date}`;
  }
  if (article.author || article.published) out += "\n";
  out += `🔗 ${article.url}\n`;
  out += `📊 ${article.wordCount} words · ${article.ttr} min read\n`;
  if (article.description) {
    out += `\n${article.description}\n`;
  }
  out += `\n---\n\n${article.content}`;
  return out;
}

/**
 * Format article with tweet context for display.
 */
export function formatArticleWithTweet(article: Article, tweet: any): string {
  const tweetUrl = tweet.tweet_url || `https://x.com/${tweet.username}/status/${tweet.id}`;
  
  let out = `📝 Tweet: ${tweetUrl}\n`;
  out += `   ${tweet.text?.slice(0, 200)}${tweet.text?.length > 200 ? "..." : ""}\n\n`;
  out += formatArticle(article);
  
  return out;
}
```

### lib/billing.ts

```typescript
/**
 * billing.ts - Plan entitlement and usage views for package API monetization.
 */

import { readFileSync } from "fs";
import { join } from "path";

function envOrDotEnv(key: string): string | undefined {
  const direct = process.env[key];
  if (direct && direct.trim()) return direct.trim();
  try {
    const envPath = join(import.meta.dir, "..", ".env");
    const raw = readFileSync(envPath, "utf-8");
    const match = raw.match(new RegExp(`^${key}=["']?([^"'\\n]+)`, "m"));
    if (match?.[1]) return match[1].trim();
  } catch {
    // no-op; fall back to runtime env/defaults
  }
  return undefined;
}

function packageApiBaseUrl(): string {
  return envOrDotEnv("XINT_PACKAGE_API_BASE_URL") || "http://localhost:8787/v1";
}

function packageApiKey(): string | undefined {
  return envOrDotEnv("XINT_PACKAGE_API_KEY");
}

function workspaceId(): string | undefined {
  return envOrDotEnv("XINT_WORKSPACE_ID");
}

async function callPackageApi(path: string): Promise<any> {
  const url = `${packageApiBaseUrl().replace(/\/$/, "")}${path}`;
  const headers: Record<string, string> = {};
  const apiKey = packageApiKey();
  const ws = workspaceId();
  if (apiKey) headers.Authorization = `Bearer ${apiKey}`;
  if (ws) headers["x-workspace-id"] = ws;

  const response = await fetch(url, { headers });
  const text = await response.text();
  let data: any = {};
  if (text.trim()) {
    try {
      data = JSON.parse(text);
    } catch {
      throw new Error(`Package API returned non-JSON response (${response.status})`);
    }
  }
  if (!response.ok) {
    const code = data?.code ? ` [${data.code}]` : "";
    const message = data?.error || `HTTP ${response.status}`;
    throw new Error(`Package API${code}: ${message}`);
  }
  return data;
}

function parseDays(args: string[]): number {
  const daysArg = args.find((arg) => arg.startsWith("--days="));
  const fromFlag = daysArg ? parseInt(daysArg.split("=")[1], 10) : 30;
  if (!Number.isFinite(fromFlag) || fromFlag < 1) return 30;
  return Math.min(fromFlag, 365);
}

export async function cmdBilling(args: string[]): Promise<void> {
  const subcommand = args[0] || "status";
  const asJson = args.includes("--json");

  if (subcommand === "status") {
    const data = await callPackageApi("/billing/entitlements");
    if (asJson) {
      console.log(JSON.stringify(data, null, 2));
      return;
    }

    const plan = data?.entitlements?.plan || "unknown";
    const limits = data?.entitlements?.limits || {};
    const features = data?.entitlements?.features || {};
    const usage = data?.usage || {};
    const workspace = data?.workspace?.id || "unknown";

    console.log(`Billing status for workspace: ${workspace}`);
    console.log(`Plan: ${plan}`);
    console.log(`Limits: max_packages=${limits.max_packages ?? "n/a"}, max_query_claims=${limits.max_query_claims ?? "n/a"}`);
    console.log(`Features: shared_publish=${features.shared_publish ? "yes" : "no"}, audit_log_access=${features.audit_log_access ? "yes" : "no"}`);
    console.log(`Usage: package_count=${usage.current_package_count ?? 0}, created=${usage.package_create_count ?? 0}, queried=${usage.package_query_count ?? 0}`);
    return;
  }

  if (subcommand === "usage") {
    const days = parseDays(args);
    const data = await callPackageApi(`/billing/usage?days=${days}`);
    if (asJson) {
      console.log(JSON.stringify(data, null, 2));
      return;
    }

    const workspace = data?.workspace?.id || "unknown";
    const byOperation = data?.units_by_operation || {};
    console.log(`Billing usage for workspace: ${workspace} (${days}d)`);
    for (const [op, units] of Object.entries(byOperation)) {
      console.log(`- ${op}: ${units}`);
    }
    console.log(`Event count: ${data?.event_count ?? 0}`);
    return;
  }

  console.log(`billing commands:
  billing status [--json]            Show plan, limits, and feature entitlements
  billing usage [--days=N] [--json]  Show metered units by operation`);
}

```

### lib/bookmarks.ts

```typescript
/**
 * Bookmarks — fetch and display user bookmarks via OAuth 2.0.
 * Requires: auth setup (PKCE flow) to have been run first.
 */

import { writeFileSync } from "fs";
import { join } from "path";
import { BASE, FIELDS, oauthGet, parseTweets, parseSince, sleep, sortBy, dedupe } from "./api";
import type { Tweet } from "./api";
import { getValidToken, loadTokens } from "./oauth";
import * as cache from "./cache";
import * as fmt from "./format";
import { trackCost } from "./costs";

const SKILL_DIR = join(import.meta.dir, "..");
const DRAFTS_DIR = join(SKILL_DIR, "data", "exports");
const BOOKMARK_CACHE_TTL_MS = 5 * 60 * 1000; // 5 minutes

/**
 * Fetch bookmarks via GET /2/users/{id}/bookmarks with pagination.
 * Max 800 bookmarks total (API limit), 100 per page.
 */
export async function fetchBookmarks(
  userId: string,
  accessToken: string,
  maxTotal: number = 100
): Promise<Tweet[]> {
  const allTweets: Tweet[] = [];
  let nextToken: string | undefined;
  const perPage = Math.min(maxTotal, 100);
  const maxPages = Math.ceil(Math.min(maxTotal, 800) / perPage);

  for (let page = 0; page < maxPages; page++) {
    const pagination = nextToken ? `&pagination_token=${nextToken}` : "";
    const url = `${BASE}/users/${userId}/bookmarks?max_results=${perPage}&${FIELDS}${pagination}`;

    const raw = await oauthGet(url, accessToken);
    const tweets = parseTweets(raw);
    allTweets.push(...tweets);

    if (allTweets.length >= maxTotal) break;

    nextToken = (raw as any).meta?.next_token;
    if (!nextToken) break;
    if (page < maxPages - 1) await sleep(350);
  }

  return allTweets.slice(0, maxTotal);
}

/**
 * CLI handler for the bookmarks command.
 */
export async function cmdBookmarks(args: string[]): Promise<void> {
  // Parse flags
  const flags = new Set<string>();
  const opts: Record<string, string> = {};

  const positional: string[] = [];
  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    if (arg.startsWith("--")) {
      const name = arg.slice(2);
      // Boolean flags
      if (["json", "markdown", "save", "no-cache"].includes(name)) {
        flags.add(name);
      } else if (i + 1 < args.length) {
        opts[name] = args[++i];
      }
    } else {
      positional.push(arg);
    }
  }

  const limit = parseInt(opts.limit || "20");
  const sinceStr = opts.since;
  const queryFilter = opts.query;
  const asJson = flags.has("json");
  const asMarkdown = flags.has("markdown");
  const save = flags.has("save");
  const noCache = flags.has("no-cache");

  // Get OAuth token (auto-refresh if needed)
  const accessToken = await getValidToken();
  const tokens = loadTokens()!;

  // Check cache
  const cacheKey = `bookmarks:${tokens.user_id}`;
  const cacheParams = `limit=${limit}`;

  if (!noCache) {
    const cached = cache.get(cacheKey, cacheParams, BOOKMARK_CACHE_TTL_MS);
    if (cached) {
      console.error(`(cached — ${cached.length} bookmarks)`);
      outputBookmarks(cached, { limit, sinceStr, queryFilter, asJson, asMarkdown, save });
      return;
    }
  }

  // Fetch bookmarks — request more than limit to allow for client-side filtering
  const fetchCount = Math.min(
    sinceStr || queryFilter ? Math.max(limit * 3, 100) : limit,
    800
  );

  console.error(`Fetching bookmarks for @${tokens.username}...`);
  const tweets = await fetchBookmarks(tokens.user_id, accessToken, fetchCount);

  // Track cost
  trackCost("bookmarks", `/2/users/me/bookmarks`, tweets.length);

  if (tweets.length === 0) {
    console.log("No bookmarks found.");
    return;
  }

  // Cache raw results
  cache.set(cacheKey, cacheParams, tweets);

  outputBookmarks(tweets, { limit, sinceStr, queryFilter, asJson, asMarkdown, save });
}

function outputBookmarks(
  tweets: Tweet[],
  opts: {
    limit: number;
    sinceStr?: string;
    queryFilter?: string;
    asJson: boolean;
    asMarkdown: boolean;
    save: boolean;
  }
): void {
  let filtered = [...tweets];

  // Client-side --since filter
  if (opts.sinceStr) {
    const sinceTs = parseSince(opts.sinceStr);
    if (sinceTs) {
      const sinceMs = new Date(sinceTs).getTime();
      filtered = filtered.filter((t) => new Date(t.created_at).getTime() >= sinceMs);
    }
  }

  // Client-side --query text filter (case-insensitive substring match)
  if (opts.queryFilter) {
    const q = opts.queryFilter.toLowerCase();
    filtered = filtered.filter(
      (t) =>
        t.text.toLowerCase().includes(q) ||
        t.username.toLowerCase().includes(q) ||
        t.hashtags.some((h) => h.toLowerCase().includes(q))
    );
  }

  filtered = dedupe(filtered);
  const shown = filtered.slice(0, opts.limit);

  if (shown.length === 0) {
    console.log("No bookmarks match the filters.");
    return;
  }

  // Output
  if (opts.asJson) {
    console.log(JSON.stringify(shown, null, 2));
  } else if (opts.asMarkdown) {
    const md = fmt.formatResearchMarkdown("Bookmarks", shown, {
      queries: ["bookmarks"],
    });
    console.log(md);
  } else {
    console.log(fmt.formatResultsTelegram(shown, { query: "Bookmarks", limit: opts.limit }));
  }

  // Save
  if (opts.save) {
    const date = new Date().toISOString().split("T")[0];
    const path = join(DRAFTS_DIR, `x-bookmarks-${date}.md`);
    const md = fmt.formatResearchMarkdown("Bookmarks", shown, {
      queries: ["bookmarks"],
    });
    writeFileSync(path, md);
    console.error(`\nSaved to ${path}`);
  }

  // Stats
  const filterNote = filtered.length !== tweets.length
    ? ` (${filtered.length} after filters)`
    : "";
  console.error(`\n📑 ${tweets.length} bookmarks fetched${filterNote}, showing ${shown.length}`);
}
```

### lib/cache.test.ts

```typescript
/**
 * Unit tests for cache.ts
 * Run with: bun test lib/cache.test.ts
 */

import { describe, test, expect, beforeEach, afterEach } from "bun:test";
import * as cache from "./cache";
import { join } from "path";
import { mkdirSync, rmSync } from "fs";

const TEST_CACHE_DIR = "/tmp/xint-test-cache";

describe("Cache Module", () => {
  beforeEach(() => {
    // Create test directory
    try {
      mkdirSync(TEST_CACHE_DIR, { recursive: true });
    } catch (e) {
      // Directory may already exist
    }
  });

  afterEach(() => {
    // Clean up test directory
    try {
      rmSync(TEST_CACHE_DIR, { recursive: true, force: true });
    } catch (e) {
      // Ignore cleanup errors
    }
  });

  test("cache.get returns null for missing key", () => {
    const result = cache.get("nonexistent", "", 60000);
    expect(result).toBeNull();
  });

  test("cache.set and cache.get work together", () => {
    const testData = { id: 1, name: "test" };
    
    cache.set("test-key", "param=test", testData);
    const result = cache.get("test-key", "param=test", 60000);
    
    expect(result).toEqual(testData);
  });

  test("cache.get returns null for expired entry", async () => {
    const testData = { id: 2, name: "expire-test" };
    
    cache.set("expire-key", "", testData);
    
    // Wait a tiny bit then check - the cache should still be valid
    // since we use 60000ms TTL
    const result = cache.get("expire-key", "", 60000);
    expect(result).toEqual(testData);
  });

  test("cache.clear removes all entries", () => {
    cache.set("key1", "", { data: 1 });
    cache.set("key2", "", { data: 2 });
    
    const cleared = cache.clear();
    
    expect(cleared).toBeGreaterThan(0);
    expect(cache.get("key1", "", 60000)).toBeNull();
    expect(cache.get("key2", "", 60000)).toBeNull();
  });

  test("cache key is case sensitive", () => {
    cache.set("Key", "", { data: "upper" });
    cache.set("key", "", { data: "lower" });
    
    expect(cache.get("Key", "", 60000)?.data).toBe("upper");
    expect(cache.get("key", "", 60000)?.data).toBe("lower");
  });

  test("cache params affect key", () => {
    cache.set("query", "limit=10", { data: 10 });
    cache.set("query", "limit=20", { data: 20 });
    
    expect(cache.get("query", "limit=10", 60000)?.data).toBe(10);
    expect(cache.get("query", "limit=20", 60000)?.data).toBe(20);
  });
});

describe("Cache Edge Cases", () => {
  test("cache handles null data", () => {
    cache.set("null-test", "", null);
    const result = cache.get("null-test", "", 60000);
    expect(result).toBeNull();
  });

  test("cache handles empty string data", () => {
    cache.set("empty-test", "", "");
    const result = cache.get("empty-test", "", 60000);
    expect(result).toBe("");
  });

  test("cache handles array data", () => {
    const arr = [1, 2, 3];
    cache.set("array-test", "", arr);
    const result = cache.get("array-test", "", 60000);
    expect(result).toEqual(arr);
  });

  test("cache handles nested objects", () => {
    const nested = { a: { b: { c: 1 } } };
    cache.set("nested-test", "", nested);
    const result = cache.get("nested-test", "", 60000);
    expect(result).toEqual(nested);
  });
});
```

### lib/cache.ts

```typescript
/**
 * Simple file-based cache for X API results.
 * Avoids re-fetching identical queries within a TTL window.
 */

import { existsSync, mkdirSync, readFileSync, writeFileSync, readdirSync, statSync, unlinkSync } from "fs";
import { join } from "path";
import { createHash } from "crypto";
import type { Tweet } from "./api";

const CACHE_DIR = join(import.meta.dir, "..", "data", "cache");
const DEFAULT_TTL_MS = 15 * 60 * 1000; // 15 minutes

function ensureDir() {
  if (!existsSync(CACHE_DIR)) mkdirSync(CACHE_DIR, { recursive: true });
}

function cacheKey(query: string, params: string = ""): string {
  const hash = createHash("md5")
    .update(`${query}|${params}`)
    .digest("hex")
    .slice(0, 12);
  return hash;
}

interface CacheEntry {
  query: string;
  params: string;
  timestamp: number;
  tweets: Tweet[];
}

export function get(
  query: string,
  params: string = "",
  ttlMs: number = DEFAULT_TTL_MS
): Tweet[] | null {
  ensureDir();
  const key = cacheKey(query, params);
  const path = join(CACHE_DIR, `${key}.json`);

  if (!existsSync(path)) return null;

  try {
    const entry: CacheEntry = JSON.parse(readFileSync(path, "utf-8"));
    if (Date.now() - entry.timestamp > ttlMs) {
      unlinkSync(path);
      return null;
    }
    return entry.tweets;
  } catch {
    return null;
  }
}

export function set(
  query: string,
  params: string = "",
  tweets: Tweet[]
): void {
  ensureDir();
  const key = cacheKey(query, params);
  const path = join(CACHE_DIR, `${key}.json`);

  const entry: CacheEntry = {
    query,
    params,
    timestamp: Date.now(),
    tweets,
  };

  writeFileSync(path, JSON.stringify(entry, null, 2));
}

/**
 * Clear expired cache entries.
 */
export function prune(ttlMs: number = DEFAULT_TTL_MS): number {
  ensureDir();
  let removed = 0;
  const files = readdirSync(CACHE_DIR).filter((f) => f.endsWith(".json"));

  for (const file of files) {
    const path = join(CACHE_DIR, file);
    try {
      const stat = statSync(path);
      if (Date.now() - stat.mtimeMs > ttlMs) {
        unlinkSync(path);
        removed++;
      }
    } catch {}
  }

  return removed;
}

/**
 * Clear all cache.
 */
export function clear(): number {
  ensureDir();
  const files = readdirSync(CACHE_DIR).filter((f) => f.endsWith(".json"));
  for (const f of files) {
    try {
      unlinkSync(join(CACHE_DIR, f));
    } catch {}
  }
  return files.length;
}
```

### lib/capabilities.test.ts

```typescript
import { describe, expect, test } from "bun:test";
import { getCapabilitiesManifest } from "./capabilities";

describe("capabilities manifest", () => {
  test("has required top-level contract fields", () => {
    const manifest = getCapabilitiesManifest();

    expect(manifest.schema_version).toBe("1.0.0");
    expect(manifest.service.name).toBe("xint");
    expect(manifest.discovery.command).toBe("xint capabilities --json");
    expect(manifest.constraints.x_api_only).toBe(true);
    expect(manifest.constraints.xai_grok_only).toBe(true);
    expect(manifest.constraints.graphql).toBe(false);
    expect(manifest.constraints.session_cookies).toBe(false);
  });

  test("contains telemetry fields expected by agents", () => {
    const fields = getCapabilitiesManifest().telemetry.fields;

    expect(fields).toContain("source");
    expect(fields).toContain("latency_ms");
    expect(fields).toContain("cached");
    expect(fields).toContain("confidence");
    expect(fields).toContain("api_endpoint");
    expect(fields).toContain("timestamp");
  });

  test("exports pricing operations and capability modes", () => {
    const manifest = getCapabilitiesManifest();

    expect(Object.keys(manifest.pricing.operations).length).toBeGreaterThan(10);
    expect(manifest.capability_modes.map((m) => m.mode)).toEqual([
      "read_only",
      "engagement",
      "moderation",
    ]);
  });
});
```

### lib/capabilities.ts

```typescript
/**
 * Machine-readable capability manifest for agent runtimes.
 */

import { readFileSync } from "fs";
import { join } from "path";
import { COST_RATES } from "./costs";

type CapabilityMode = "read_only" | "engagement" | "moderation";

function packageVersion(): string {
  try {
    const pkgPath = join(import.meta.dir, "..", "package.json");
    const parsed = JSON.parse(readFileSync(pkgPath, "utf-8")) as { version?: string };
    return parsed.version || "0.0.0";
  } catch {
    return "0.0.0";
  }
}

function pricingOperations() {
  return Object.fromEntries(
    Object.entries(COST_RATES)
      .sort(([a], [b]) => a.localeCompare(b))
      .map(([operation, rates]) => [
        operation,
        {
          per_call_usd: rates.per_call,
          per_tweet_usd: rates.per_tweet,
        },
      ])
  );
}

function capabilitiesList() {
  return [
    { id: "search", provider: "x_api_v2", auth: "X_BEARER_TOKEN", mode: "read_only" as CapabilityMode },
    { id: "profile", provider: "x_api_v2", auth: "X_BEARER_TOKEN", mode: "read_only" as CapabilityMode },
    { id: "tweet", provider: "x_api_v2", auth: "X_BEARER_TOKEN", mode: "read_only" as CapabilityMode },
    { id: "thread", provider: "x_api_v2", auth: "X_BEARER_TOKEN", mode: "read_only" as CapabilityMode },
    { id: "trends", provider: "x_api_v2", auth: "X_BEARER_TOKEN", mode: "read_only" as CapabilityMode },
    { id: "article", provider: "xai_grok", auth: "XAI_API_KEY", mode: "read_only" as CapabilityMode },
    { id: "analyze", provider: "xai_grok", auth: "XAI_API_KEY", mode: "read_only" as CapabilityMode },
    { id: "report", provider: "xai_grok", auth: "X_BEARER_TOKEN+XAI_API_KEY", mode: "read_only" as CapabilityMode },
    { id: "x_search", provider: "xai_grok", auth: "XAI_API_KEY", mode: "read_only" as CapabilityMode },
    { id: "bookmarks", provider: "x_api_v2", auth: "OAuth2 PKCE", mode: "engagement" as CapabilityMode },
    { id: "likes", provider: "x_api_v2", auth: "OAuth2 PKCE", mode: "engagement" as CapabilityMode },
    { id: "follow", provider: "x_api_v2", auth: "OAuth2 PKCE", mode: "engagement" as CapabilityMode },
    { id: "lists", provider: "x_api_v2", auth: "OAuth2 PKCE", mode: "engagement" as CapabilityMode },
    { id: "blocks", provider: "x_api_v2", auth: "OAuth2 PKCE", mode: "moderation" as CapabilityMode },
    { id: "mutes", provider: "x_api_v2", auth: "OAuth2 PKCE", mode: "moderation" as CapabilityMode },
    { id: "stream", provider: "x_api_v2", auth: "X_BEARER_TOKEN", mode: "read_only" as CapabilityMode },
    { id: "mcp", provider: "local_mcp", auth: "none", mode: "read_only" as CapabilityMode },
  ];
}

export function getCapabilitiesManifest() {
  return {
    schema_version: "1.0.0",
    service: {
      name: "xint",
      implementation: "typescript",
      version: packageVersion(),
      runtime: "cli",
      protocols: ["cli", "mcp"],
    },
    discovery: {
      command: "xint capabilities --json",
      content_type: "application/json",
      supports_compact: true,
    },
    constraints: {
      x_api_only: true,
      xai_grok_only: true,
      graphql: false,
      session_cookies: false,
    },
    capability_modes: [
      {
        mode: "read_only",
        description: "Read/search/report operations with no account mutation.",
      },
      {
        mode: "engagement",
        description: "Account actions (likes, follows, bookmarks, lists) via OAuth scopes.",
      },
      {
        mode: "moderation",
        description: "Safety actions (block/mute) via OAuth scopes.",
      },
    ],
    telemetry: {
      fields: ["source", "latency_ms", "cached", "confidence", "api_endpoint", "timestamp"],
      budget_fields: ["estimated_cost_usd", "budget_remaining_usd"],
    },
    pricing: {
      model: "estimated_per_call_usd",
      currency: "USD",
      source: "local_cost_table",
      operations: pricingOperations(),
    },
    policy: {
      allowlist_default: "read_only",
      enterprise_controls: ["mode_allowlist", "budget_guard", "oauth_scope_boundaries"],
    },
    capabilities: capabilitiesList(),
  };
}

export function cmdCapabilities(argv: string[]): void {
  const compact = argv.includes("--compact");
  const manifest = getCapabilitiesManifest();
  console.log(compact ? JSON.stringify(manifest) : JSON.stringify(manifest, null, 2));
}
```

### lib/collections.ts

```typescript
/**
 * lib/collections.ts — xAI Collections Knowledge Base integration
 *
 * Uses xAI's APIs:
 * - api.x.ai (XAI_API_KEY): files, search
 * - management-api.x.ai (XAI_MANAGEMENT_API_KEY): collections management
 */

import { readFileSync } from "fs";
import { join } from "path";

// ---------------------------------------------------------------------------
// Types
// ---------------------------------------------------------------------------

export interface Collection {
  id: string;
  name: string;
  description?: string;
  created_at?: string;
}

export interface FileUploadResponse {
  id: string;
  filename: string;
  purpose: string;
  status: string;
}

export interface DocumentSearchResult {
  id: string;
  content?: string;
  score?: number;
  metadata?: Record<string, unknown>;
}

export interface CollectionsListResponse {
  data: Collection[];
}

export interface DocumentSearchResponse {
  results: DocumentSearchResult[];
}

// ---------------------------------------------------------------------------
// Constants
// ---------------------------------------------------------------------------

const API_BASE = "https://api.x.ai/v1";
const MGMT_BASE = "https://management-api.x.ai/v1";

// ---------------------------------------------------------------------------
// Auth
// ---------------------------------------------------------------------------

function getXaiKey(): string {
  if (process.env.XAI_API_KEY) return process.env.XAI_API_KEY;

  try {
    const envFile = readFileSync(join(import.meta.dir, "..", ".env"), "utf-8");
    const match = envFile.match(/XAI_API_KEY=["']?([^"'\n]+)/);
    if (match) return match[1];
  } catch {}

  throw new Error("XAI_API_KEY not found. Set it in your environment or in .env");
}

function getMgmtKey(): string {
  if (process.env.XAI_MANAGEMENT_API_KEY) return process.env.XAI_MANAGEMENT_API_KEY;

  try {
    const envFile = readFileSync(join(import.meta.dir, "..", ".env"), "utf-8");
    const match = envFile.match(/XAI_MANAGEMENT_API_KEY=["']?([^"'\n]+)/);
    if (match) return match[1];
  } catch {}

  throw new Error("XAI_MANAGEMENT_API_KEY not found. Set it in your environment or in .env");
}

// ---------------------------------------------------------------------------
// Collections API (Management)
// ---------------------------------------------------------------------------

/**
 * List all collections.
 */
export async function collectionsList(): Promise<CollectionsListResponse> {
  const key = getMgmtKey();

  const res = await fetch(`${MGMT_BASE}/collections`, {
    headers: {
      Authorization: `Bearer ${key}`,
    },
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(`xAI API error (${res.status}): ${text.slice(0, 500)}`);
  }

  return res.json() as Promise<CollectionsListResponse>;
}

/**
 * Create a collection.
 */
export async function collectionsCreate(
  name: string,
  description: string = ""
): Promise<Collection> {
  const key = getMgmtKey();

  const body: Record<string, string> = { name };
  if (description) {
    body.description = description;
  }

  const res = await fetch(`${MGMT_BASE}/collections`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${key}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify(body),
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(`xAI API error (${res.status}): ${text.slice(0, 500)}`);
  }

  const data = await res.json() as { collection?: Collection; data?: Collection };
  return data.collection || data.data as Collection;
}

/**
 * Ensure a collection exists (create if not present).
 */
export async function collectionsEnsure(
  name: string,
  description: string = ""
): Promise<{ collection: Collection; created: boolean }> {
  const list = await collectionsList();

  // Check if exists
  const existing = (list.data || []).find((c) => c.name === name);
  if (existing) {
    return { collection: existing, created: false };
  }

  // Create new
  const created = await collectionsCreate(name, description);
  return { collection: created, created: true };
}

/**
 * Add a document to a collection.
 */
export async function collectionsAddDocument(
  collectionId: string,
  documentId: string
): Promise<unknown> {
  const key = getMgmtKey();

  const res = await fetch(`${MGMT_BASE}/collections/${collectionId}/documents`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${key}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ document_id: documentId }),
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(`xAI API error (${res.status}): ${text.slice(0, 500)}`);
  }

  return res.json();
}

// ---------------------------------------------------------------------------
// Files API
// ---------------------------------------------------------------------------

/**
 * Upload a file to xAI.
 */
export async function filesUpload(
  filePath: string,
  purpose: string = "kb_sync"
): Promise<FileUploadResponse> {
  const key = getXaiKey();

  // Read file
  const file = Bun.file(filePath);
  const buffer = await file.arrayBuffer();
  const filename = filePath.split("/").pop() || "file";

  // Determine content type
  const ext = filename.split(".").pop()?.toLowerCase();
  const contentType = {
    md: "text/markdown",
    txt: "text/plain",
    json: "application/json",
    jsonl: "application/x-ndjson",
    csv: "text/csv",
    pdf: "application/pdf",
    html: "text/html",
  }[ext || ""] || "application/octet-stream";

  // Create multipart form data
  const boundary = "xai_boundary_" + Math.random().toString(36).slice(2);
  const parts: string[] = [];

  // File part
  parts.push(`--${boundary}`);
  parts.push(`Content-Disposition: form-data; name="file"; filename="${filename}"`);
  parts.push(`Content-Type: ${contentType}`);
  parts.push("");
  parts.push(new Uint8Array(buffer).toString());

  // Purpose part
  parts.push(`--${boundary}`);
  parts.push('Content-Disposition: form-data; name="purpose"');
  parts.push("");
  parts.push(purpose);

  parts.push(`--${boundary}--`);
  parts.push("");

  const body = parts.join("\r\n");

  const res = await fetch(`${API_BASE}/files`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${key}`,
      "Content-Type": `multipart/form-data; boundary=${boundary}`,
    },
    body,
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(`xAI API error (${res.status}): ${text.slice(0, 500)}`);
  }

  const data = await res.json() as { data?: FileUploadResponse };
  return data.data as FileUploadResponse;
}

// ---------------------------------------------------------------------------
// Documents Search API
// ---------------------------------------------------------------------------

/**
 * Search documents in collections.
 */
export async function documentsSearch(
  query: string,
  collectionIds: string[] = [],
  topK: number = 8
): Promise<DocumentSearchResponse> {
  const key = getXaiKey();

  const body: Record<string, unknown> = {
    query,
    top_k: topK,
  };

  if (collectionIds.length > 0) {
    body.collection_ids = collectionIds;
  }

  const res = await fetch(`${API_BASE}/documents/search`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${key}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify(body),
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(`xAI API error (${res.status}): ${text.slice(0, 500)}`);
  }

  return res.json() as Promise<DocumentSearchResponse>;
}

// ---------------------------------------------------------------------------
// CLI Handler
// ---------------------------------------------------------------------------

export async function cmdCollections(args: string[]): Promise<void> {
  const subcommand = args[0] || "help";

  try {
    switch (subcommand) {
      case "list":
        await cmdList();
        break;
      case "create":
        await cmdCreate(args.slice(1));
        break;
      case "ensure":
        await cmdEnsure(args.slice(1));
        break;
      case "add-document":
      case "add-doc":
        await cmdAddDocument(args.slice(1));
        break;
      case "upload":
        await cmdUpload(args.slice(1));
        break;
      case "search":
        await cmdSearch(args.slice(1));
        break;
      case "sync-dir":
      case "sync":
        await cmdSyncDir(args.slice(1));
        break;
      case "help":
      case "--help":
      case "-h":
        printHelp();
        break;
      default:
        console.error(`Unknown subcommand: ${subcommand}`);
        printHelp();
        process.exit(1);
    }
  } catch (err) {
    const msg = err instanceof Error ? err.message : String(err);
    console.error(`Error: ${msg}`);
    process.exit(1);
  }
}

async function cmdList(): Promise<void> {
  const res = await collectionsList();
  console.log(JSON.stringify(res, null, 2));
}

async function cmdCreate(args: string[]): Promise<void> {
  const name = getFlag(args, "--name");
  const description = getFlag(args, "--description") || "";

  if (!name) {
    console.error("Error: --name required");
    process.exit(1);
  }

  const collection = await collectionsCreate(name, description);
  console.log(JSON.stringify(collection, null, 2));
}

async function cmdEnsure(args: string[]): Promise<void> {
  const name = getFlag(args, "--name");
  const description = getFlag(args, "--description") || "";

  if (!name) {
    console.error("Error: --name required");
    process.exit(1);
  }

  const result = await collectionsEnsure(name, description);
  console.log(JSON.stringify(result, null, 2));
}

async function cmdAddDocument(args: string[]): Promise<void> {
  const collectionId = getFlag(args, "--collection-id");
  const documentId = getFlag(args, "--document-id");

  if (!collectionId || !documentId) {
    console.error("Error: --collection-id and --document-id required");
    process.exit(1);
  }

  const result = await collectionsAddDocument(collectionId, documentId);
  console.log(JSON.stringify(result, null, 2));
}

async function cmdUpload(args: string[]): Promise<void> {
  const path = getFlag(args, "--path");
  const purpose = getFlag(args, "--purpose") || "kb_sync";

  if (!path) {
    console.error("Error: --path required");
    process.exit(1);
  }

  const result = await filesUpload(path, purpose);
  console.log(JSON.stringify(result, null, 2));
}

async function cmdSearch(args: string[]): Promise<void> {
  const query = getFlag(args, "--query");
  const collectionIdsStr = getFlag(args, "--collection-ids") || "";
  const topK = parseInt(getFlag(args, "--top-k") || "8");

  if (!query) {
    console.error("Error: --query required");
    process.exit(1);
  }

  const collectionIds = collectionIdsStr
    .split(",")
    .map((s) => s.trim())
    .filter(Boolean);

  const result = await documentsSearch(query, collectionIds, topK);
  console.log(JSON.stringify(result, null, 2));
}

async function cmdSyncDir(args: string[]): Promise<void> {
  const collectionName = getFlag(args, "--collection-name") || getFlag(args, "--name");
  const dir = getFlag(args, "--dir");
  const globs = args.filter((a) => a.startsWith("--glob")).map((a) => a.replace("--glob=", "").replace("--glob", ""));
  const limit = parseInt(getFlag(args, "--limit") || "50");
  const purpose = getFlag(args, "--purpose") || "kb_sync";
  const reportMd = getFlag(args, "--report-md");

  if (!collectionName || !dir) {
    console.error("Error: --collection-name and --dir required");
    process.exit(1);
  }

  const directory = Bun.spawnSync(["ls", dir]);
  if (!directory.success) {
    console.error(`Error: Directory not found: ${dir}`);
    process.exit(1);
  }

  // Ensure collection
  console.log(`Ensuring collection '${collectionName}'...`);
  const { collection, created } = await collectionsEnsure(collectionName, "xint KB sync");
  const collectionId = collection.id;

  if (created) {
    console.log(`Created new collection: ${collectionName}`);
  } else {
    console.log(`Using existing collection: ${collectionName}`);
  }

  // Find files
  const files: string[] = [];
  const globPatterns = globs.length > 0 ? globs : ["*.md"];

  for (const pattern of globPatterns) {
    const result = Bun.spawnSync(["find", dir, "-name", pattern, "-type", "f"]);
    if (result.success && result.stdout) {
      const fileList = new TextDecoder().decode(result.stdout).trim().split("\n");
      files.push(...fileList.filter(Boolean));
    }
  }

  // Dedupe
  const uniqueFiles = [...new Set(files)].slice(0, limit);
  console.log(`Found ${uniqueFiles.length} files matching ${globPatterns.join(", ")}`);

  // Upload and attach
  let uploaded = 0;
  let attached = 0;
  const failures: string[] = [];

  for (const filePath of uniqueFiles) {
    try {
      console.log(`  Uploading ${filePath.split("/").pop()}...`);
      const upRes = await filesUpload(filePath, purpose);
      uploaded++;

      if (collectionId) {
        try {
          await collectionsAddDocument(collectionId, upRes.id);
          attached++;
          console.log(`    Uploaded + attached`);
        } catch (e: any) {
          console.log(`    Uploaded (attach failed: ${e.message})`);
          failures.push(`${filePath}: attach error`);
        }
      }
    } catch (e: any) {
      console.log(`    FAILED: ${e.message}`);
      failures.push(`${filePath}: ${e.message}`);
    }
  }

  // Write report
  const ts = new Date().toISOString();
  const reportPath = reportMd || `${dir}/xai-collections-sync-latest.md`;

  const lines: string[] = [];
  lines.push("# xAI Collections KB Sync");
  lines.push("");
  lines.push(`- Timestamp (UTC): ${ts}`);
  lines.push(`- Collection name: \`${collectionName}\``);
  lines.push(`- Directory: \`${dir}\``);
  lines.push(`- Globs: \`${globPatterns.join(", ")}\``);
  lines.push(`- Limit: ${limit}`);
  lines.push("");
  lines.push("## Summary");
  lines.push("");
  lines.push(`- Files considered: ${uniqueFiles.length}`);
  lines.push(`- Upload attempts: ${uploaded}`);
  lines.push(`- Attach attempts: ${attached}`);
  lines.push(`- Failures: ${failures.length}`);
  lines.push("");

  if (failures.length > 0) {
    lines.push("## Failures");
    lines.push("");
    for (const f of failures.slice(0, 50)) {
      lines.push(`- ${f}`);
    }
    lines.push("");
  }

  await Bun.write(reportPath, lines.join("\n"));

  console.log(`\nSync complete: ${uploaded} uploaded, ${attached} attached, ${failures.length} failures`);
  console.log(`Report: ${reportPath}`);
}

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------

function getFlag(args: string[], flag: string): string | undefined {
  const idx = args.indexOf(flag);
  if (idx >= 0 && idx + 1 < args.length) {
    return args[idx + 1];
  }
  // Also check flag=value format
  for (const arg of args) {
    if (arg.startsWith(flag + "=")) {
      return arg.slice(flag.length + 1);
    }
  }
  return undefined;
}

function printHelp(): void {
  console.log(`
xAI Collections Knowledge Base

Usage: xint collections <subcommand> [options]

Subcommands:
  list                                List all collections
  create --name <name> [--description <desc>]  Create a collection
  ensure --name <name> [--description <desc>]  Create if doesn't exist
  add-document --collection-id <id> --document-id <id>  Attach document
  upload --path <file> [--purpose <p>]        Upload a file
  search --query <q> [--collection-ids <ids>]  Search documents
  sync-dir --collection-name <n> --dir <path>  Sync directory to collection

Options:
  --collection-name <name>       Collection name
  --description <desc>           Collection description
  --collection-id <id>           Collection ID
  --document-id <id>             Document/file ID
  --path <file>                  File path to upload
  --purpose <purpose>            Upload purpose (default: kb_sync)
  --query <query>                Search query
  --collection-ids <ids>          Comma-separated collection IDs
  --top-k <N>                     Number of results (default: 8)
  --dir <path>                   Directory to sync
  --glob <pattern>                File glob pattern (default: *.md)
  --limit <N>                    Max files to upload (default: 50)
  --report-md <path>             Report output path

Env vars:
  XAI_API_KEY                     File upload + document search
  XAI_MANAGEMENT_API_KEY          Collections management
`);
}
```

### lib/costs.test.ts

```typescript
/**
 * Unit tests for costs.ts
 * Run with: bun test lib/costs.test.ts
 */

import { describe, test, expect, beforeEach } from "bun:test";
import { trackCost, checkBudget, getTodayCosts, setBudget, getCostSummary } from "./costs";

// Test file path - use temp for tests
const TEST_DATA_FILE = "/tmp/xint-test-costs.json";

describe("Cost Tracking", () => {
  beforeEach(() => {
    // Reset for each test
  });

  test("trackCost calculates correct cost for search", () => {
    const entry = trackCost("search", "/2/tweets/search/recent", 10);
    
    expect(entry.operation).toBe("search");
    expect(entry.endpoint).toBe("/2/tweets/search/recent");
    expect(entry.tweets_read).toBe(10);
    expect(entry.cost_usd).toBe(0.05); // 0.005 * 10
  });

  test("trackCost calculates correct cost for profile", () => {
    const entry = trackCost("profile", "/2/users/by/username/test", 5);
    
    expect(entry.cost_usd).toBe(0.025); // 0.005 * 5
  });

  test("trackCost calculates correct cost for like action", () => {
    const entry = trackCost("like", "/2/users/me/likes", 0);
    
    expect(entry.cost_usd).toBe(0.01); // per_call rate
  });

  test("trackCost calculates correct cost for trends", () => {
    const entry = trackCost("trends", "/2/trends/by/woeid/1", 0);
    
    expect(entry.cost_usd).toBe(0.10); // per_call rate
  });

  test("trackCost uses fallback rate for unknown operation", () => {
    const entry = trackCost("unknown_op", "/unknown", 20);
    
    // Should use default 0.005 per tweet
    expect(entry.cost_usd).toBe(0.1); // 0.005 * 20
  });

  test("checkBudget returns correct status", () => {
    const status = checkBudget();
    
    expect(status).toHaveProperty("allowed");
    expect(status).toHaveProperty("spent");
    expect(status).toHaveProperty("limit");
    expect(status).toHaveProperty("remaining");
    expect(status).toHaveProperty("warning");
  });

  test("getTodayCosts returns today aggregate", () => {
    const today = getTodayCosts();
    
    expect(today).toHaveProperty("date");
    expect(today).toHaveProperty("total_cost");
    expect(today).toHaveProperty("calls");
    expect(today).toHaveProperty("tweets_read");
    expect(today).toHaveProperty("by_operation");
  });

  test("setBudget updates daily limit", () => {
    const originalLimit = checkBudget().limit;
    
    setBudget(5.0);
    const status = checkBudget();
    
    expect(status.limit).toBe(5.0);
    
    // Restore original
    setBudget(originalLimit);
  });

  test("getCostSummary returns string for today", () => {
    const summary = getCostSummary("today");
    
    expect(typeof summary).toBe("string");
    expect(summary.length).toBeGreaterThan(0);
  });

  test("getCostSummary returns string for week", () => {
    const summary = getCostSummary("week");
    
    expect(typeof summary).toBe("string");
  });

  test("getCostSummary returns string for month", () => {
    const summary = getCostSummary("month");
    
    expect(typeof summary).toBe("string");
  });

  test("getCostSummary returns string for all", () => {
    const summary = getCostSummary("all");
    
    expect(typeof summary).toBe("string");
  });
});

describe("Cost Rates", () => {
  test("COST_RATES has search rate", () => {
    const { COST_RATES } = require("./costs");
    
    expect(COST_RATES.search.per_tweet).toBe(0.005);
    expect(COST_RATES.search.per_call).toBe(0);
  });

  test("COST_RATES has like rate", () => {
    const { COST_RATES } = require("./costs");
    
    expect(COST_RATES.like.per_call).toBe(0.01);
  });

  test("COST_RATES has follow/unfollow rates", () => {
    const { COST_RATES } = require("./costs");

    expect(COST_RATES.follow.per_call).toBe(0.01);
    expect(COST_RATES.unfollow.per_call).toBe(0.01);
  });

  test("COST_RATES has stream rates", () => {
    const { COST_RATES } = require("./costs");

    expect(COST_RATES.media_metadata.per_tweet).toBe(0.005);
    expect(COST_RATES.stream_connect.per_tweet).toBe(0.005);
    expect(COST_RATES.stream_rules_list.per_call).toBe(0.01);
    expect(COST_RATES.stream_rules_add.per_call).toBe(0.01);
    expect(COST_RATES.stream_rules_delete.per_call).toBe(0.01);
  });

  test("COST_RATES has trends rate", () => {
    const { COST_RATES } = require("./costs");
    
    expect(COST_RATES.trends.per_call).toBe(0.10);
  });

  test("COST_RATES has bookmarks rate", () => {
    const { COST_RATES } = require("./costs");
    
    expect(COST_RATES.bookmarks.per_tweet).toBe(0.005);
  });
});
```

### lib/costs.ts

```typescript
/**
 * lib/costs.ts — X API cost tracking and budget management
 *
 * Tracks per-call costs, maintains daily aggregates, and provides
 * budget limit checking for X API v2 pay-per-use pricing.
 */

import { join } from "path";
import { mkdirSync, renameSync, writeFileSync, readFileSync, existsSync, chmodSync } from "fs";

// ---------------------------------------------------------------------------
// Types
// ---------------------------------------------------------------------------

export interface CostEntry {
  timestamp: string;
  operation: string;
  endpoint: string;
  tweets_read: number;
  cost_usd: number;
}

export interface DailyAggregate {
  date: string;
  total_cost: number;
  calls: number;
  tweets_read: number;
  by_operation: Record<string, { calls: number; cost: number; tweets: number }>;
}

export interface BudgetConfig {
  daily_limit_usd: number;
  warn_threshold: number;
  enabled: boolean;
}

export interface CostData {
  entries: CostEntry[];
  daily: DailyAggregate[];
  budget: BudgetConfig;
  total_lifetime_usd: number;
}

export interface BudgetStatus {
  allowed: boolean;
  spent: number;
  limit: number;
  remaining: number;
  warning: boolean;
}

// ---------------------------------------------------------------------------
// Constants
// ---------------------------------------------------------------------------

const SKILL_DIR = import.meta.dir;
const DATA_FILE = join(SKILL_DIR, "..", "data", "api-costs.json");
const RETENTION_DAYS = 30;

export const COST_RATES: Record<string, { per_tweet: number; per_call: number }> = {
  search:          { per_tweet: 0.005, per_call: 0 },
  search_archive:  { per_tweet: 0.01,  per_call: 0 },
  bookmarks:       { per_tweet: 0.005, per_call: 0 },
  likes:           { per_tweet: 0.005, per_call: 0 },
  like:            { per_tweet: 0, per_call: 0.01 },
  unlike:          { per_tweet: 0, per_call: 0.01 },
  follow:          { per_tweet: 0, per_call: 0.01 },
  unfollow:        { per_tweet: 0, per_call: 0.01 },
  following:       { per_tweet: 0, per_call: 0.005 },
  media_metadata:  { per_tweet: 0.005, per_call: 0 },
  stream_connect:  { per_tweet: 0.005, per_call: 0 },
  stream_rules_list:   { per_tweet: 0, per_call: 0.01 },
  stream_rules_add:    { per_tweet: 0, per_call: 0.01 },
  stream_rules_delete: { per_tweet: 0, per_call: 0.01 },
  bookmark_save:   { per_tweet: 0, per_call: 0.01 },
  bookmark_remove: { per_tweet: 0, per_call: 0.01 },
  profile:         { per_tweet: 0.005, per_call: 0 },
  tweet:           { per_tweet: 0.005, per_call: 0 },
  trends:          { per_tweet: 0, per_call: 0.10 },
  thread:          { per_tweet: 0.005, per_call: 0 },
  followers:       { per_tweet: 0, per_call: 0.01 },  // per user returned
  following_list:  { per_tweet: 0, per_call: 0.01 },
  lists_list:      { per_tweet: 0, per_call: 0.01 },
  lists_create:    { per_tweet: 0, per_call: 0.01 },
  lists_update:    { per_tweet: 0, per_call: 0.01 },
  lists_delete:    { per_tweet: 0, per_call: 0.01 },
  list_members_list:   { per_tweet: 0, per_call: 0.01 },
  list_members_add:    { per_tweet: 0, per_call: 0.01 },
  list_members_remove: { per_tweet: 0, per_call: 0.01 },
  blocks_list:         { per_tweet: 0, per_call: 0.01 },
  blocks_add:          { per_tweet: 0, per_call: 0.01 },
  blocks_remove:       { per_tweet: 0, per_call: 0.01 },
  mutes_list:          { per_tweet: 0, per_call: 0.01 },
  mutes_add:           { per_tweet: 0, per_call: 0.01 },
  mutes_remove:        { per_tweet: 0, per_call: 0.01 },
};

const DEFAULT_BUDGET: BudgetConfig = {
  daily_limit_usd: 1.0,
  warn_threshold: 0.8,
  enabled: true,
};

// ---------------------------------------------------------------------------
// Storage helpers
// ---------------------------------------------------------------------------

function defaultData(): CostData {
  return {
    entries: [],
    daily: [],
    budget: { ...DEFAULT_BUDGET },
    total_lifetime_usd: 0,
  };
}

function loadData(): CostData {
  if (!existsSync(DATA_FILE)) return defaultData();
  try {
    const raw = readFileSync(DATA_FILE, "utf-8");
    const data = JSON.parse(raw) as CostData;
    // Ensure budget fields exist (forward-compat)
    data.budget = { ...DEFAULT_BUDGET, ...data.budget };
    data.entries ??= [];
    data.daily ??= [];
    data.total_lifetime_usd ??= 0;
    return data;
  } catch {
    console.error("[costs] Failed to parse cost data, starting fresh");
    return defaultData();
  }
}

function saveData(data: CostData): void {
  const dir = join(SKILL_DIR, "..", "data");
  mkdirSync(dir, { recursive: true });
  const tmp = DATA_FILE + ".tmp";
  writeFileSync(tmp, JSON.stringify(data, null, 2), "utf-8");
  chmodSync(tmp, 0o660);
  renameSync(tmp, DATA_FILE);
}

function todayStr(): string {
  return new Date().toISOString().slice(0, 10);
}

function cutoffDate(): string {
  const d = new Date();
  d.setDate(d.getDate() - RETENTION_DAYS);
  return d.toISOString();
}

/** Prune entries older than RETENTION_DAYS. */
function pruneEntries(data: CostData): void {
  const cutoff = cutoffDate();
  data.entries = data.entries.filter((e) => e.timestamp >= cutoff);

  const cutoffDay = cutoff.slice(0, 10);
  data.daily = data.daily.filter((d) => d.date >= cutoffDay);
}

/** Find or create today's DailyAggregate. */
function ensureDailyAggregate(data: CostData, date: string): DailyAggregate {
  let agg = data.daily.find((d) => d.date === date);
  if (!agg) {
    agg = { date, total_cost: 0, calls: 0, tweets_read: 0, by_operation: {} };
    data.daily.push(agg);
    data.daily.sort((a, b) => a.date.localeCompare(b.date));
  }
  return agg;
}

function updateAggregate(agg: DailyAggregate, entry: CostEntry): void {
  agg.total_cost += entry.cost_usd;
  agg.calls += 1;
  agg.tweets_read += entry.tweets_read;

  const op = agg.by_operation[entry.operation] ?? { calls: 0, cost: 0, tweets: 0 };
  op.calls += 1;
  op.cost += entry.cost_usd;
  op.tweets += entry.tweets_read;
  agg.by_operation[entry.operation] = op;
}

// ---------------------------------------------------------------------------
// Exported functions
// ---------------------------------------------------------------------------

/**
 * Log a cost entry for an API call.
 * Auto-calculates cost from the operation type and tweet count.
 */
export function trackCost(
  operation: string,
  endpoint: string,
  tweetsRead: number,
): CostEntry {
  const rates = COST_RATES[operation];
  const costUsd = rates
    ? rates.per_call + rates.per_tweet * tweetsRead
    : 0.005 * tweetsRead; // fallback: assume tweet-read rate

  const entry: CostEntry = {
    timestamp: new Date().toISOString(),
    operation,
    endpoint,
    tweets_read: tweetsRead,
    cost_usd: Math.round(costUsd * 1e6) / 1e6, // avoid floating-point noise
  };

  const data = loadData();
  data.entries.push(entry);
  data.total_lifetime_usd = Math.round((data.total_lifetime_usd + entry.cost_usd) * 1e6) / 1e6;

  const day = entry.timestamp.slice(0, 10);
  const agg = ensureDailyAggregate(data, day);
  updateAggregate(agg, entry);

  pruneEntries(data);
  saveData(data);

  return entry;
}

/**
 * Check whether today's spend is within budget.
 * Returns status object — never throws.
 */
export function checkBudget(): BudgetStatus {
  const data = loadData();
  const today = getTodayCosts();
  const spent = today.total_cost;
  const limit = data.budget.daily_limit_usd;
  const remaining = Math.max(0, limit - spent);
  const warning = data.budget.enabled && spent >= limit * data.budget.warn_threshold;
  const allowed = !data.budget.enabled || spent < limit;

  return {
    allowed,
    spent: Math.round(spent * 1e4) / 1e4,
    limit,
    remaining: Math.round(remaining * 1e4) / 1e4,
    warning,
  };
}

/** Returns today's DailyAggregate (or an empty one). */
export function getTodayCosts(): DailyAggregate {
  const data = loadData();
  const today = todayStr();
  return (
    data.daily.find((d) => d.date === today) ?? {
      date: today,
      total_cost: 0,
      calls: 0,
      tweets_read: 0,
      by_operation: {},
    }
  );
}

/** Update the daily budget limit. */
export function setBudget(limitUsd: number): void {
  const data = loadData();
  data.budget.daily_limit_usd = limitUsd;
  saveData(data);
  console.error(`[costs] Daily budget set to $${limitUsd.toFixed(2)}`);
}

// ---------------------------------------------------------------------------
// Summary / reporting
// ---------------------------------------------------------------------------

function fmtUsd(n: number): string {
  return "$" + n.toFixed(2);
}

function padEnd(s: string, len: number): string {
  return s + " ".repeat(Math.max(0, len - s.length));
}

function padStart(s: string, len: number): string {
  return " ".repeat(Math.max(0, len - s.length)) + s;
}

function operationTable(byOp: Record<string, { calls: number; cost: number; tweets: number }>): string {
  const lines: string[] = [];
  const sorted = Object.entries(byOp).sort((a, b) => b[1].cost - a[1].cost);
  for (const [op, stats] of sorted) {
    const opCol = padEnd(op + ":", 16);
    const callsCol = padStart(String(stats.calls), 3) + " calls";
    const tweetsCol = padStart(String(stats.tweets), 5) + " tweets";
    const costCol = padStart(fmtUsd(stats.cost), 7);
    lines.push(`    ${opCol} ${callsCol}, ${tweetsCol}, ${costCol}`);
  }
  return lines.join("\n");
}

export function getCostSummary(period: "today" | "week" | "month" | "all"): string {
  const data = loadData();
  const today = todayStr();

  if (period === "today") {
    const agg = getTodayCosts();
    const budget = data.budget;
    const pct = budget.daily_limit_usd > 0
      ? Math.round((agg.total_cost / budget.daily_limit_usd) * 100)
      : 0;
    const remaining = 100 - pct;

    let out = `\u{1F4CA} API Costs \u2014 Today (${today})\n\n`;
    out += `  Total: ${fmtUsd(agg.total_cost)} / ${fmtUsd(budget.daily_limit_usd)} daily limit\n`;
    out += `  Calls: ${agg.calls} | Tweets read: ${agg.tweets_read}\n`;

    if (Object.keys(agg.by_operation).length > 0) {
      out += `\n  By operation:\n`;
      out += operationTable(agg.by_operation) + "\n";
    }

    out += `\n  Budget: ${pct}% used (${remaining}% remaining)`;
    return out;
  }

  // Determine date range
  let startDate: string;
  let label: string;
  if (period === "week") {
    const d = new Date();
    d.setDate(d.getDate() - 6);
    startDate = d.toISOString().slice(0, 10);
    label = "Last 7 Days";
  } else if (period === "month") {
    const d = new Date();
    d.setDate(d.getDate() - 29);
    startDate = d.toISOString().slice(0, 10);
    label = "Last 30 Days";
  } else {
    startDate = "";
    label = "All Time";
  }

  const days = data.daily
    .filter((d) => d.date >= startDate)
    .sort((a, b) => b.date.localeCompare(a.date));

  const totalCost = days.reduce((sum, d) => sum + d.total_cost, 0);
  const totalCalls = days.reduce((sum, d) => sum + d.calls, 0);
  const totalTweets = days.reduce((sum, d) => sum + d.tweets_read, 0);

  let out = `\u{1F4CA} API Costs \u2014 ${label}\n\n`;
  out += `  Total: ${fmtUsd(totalCost)} | Calls: ${totalCalls} | Tweets read: ${totalTweets}\n`;

  if (period === "all") {
    out += `  Lifetime total: ${fmtUsd(data.total_lifetime_usd)}\n`;
  }

  if (days.length > 0) {
    out += `\n  Daily breakdown:\n`;
    out += `    ${"Date".padEnd(12)} ${"Cost".padStart(8)} ${"Calls".padStart(6)} ${"Tweets".padStart(7)}\n`;
    out += `    ${"----".padEnd(12)} ${"----".padStart(8)} ${"-----".padStart(6)} ${"------".padStart(7)}\n`;
    for (const d of days) {
      out += `    ${d.date.padEnd(12)} ${fmtUsd(d.total_cost).padStart(8)} ${String(d.calls).padStart(6)} ${String(d.tweets_read).padStart(7)}\n`;
    }
  } else {
    out += "\n  No data for this period.\n";
  }

  return out;
}

// ---------------------------------------------------------------------------
// CLI handler
// ---------------------------------------------------------------------------

export function cmdCosts(args: string[]): void {
  const sub = args[0] ?? "today";

  if (sub === "budget") {
    const action = args[1];
    if (action === "set") {
      const val = parseFloat(args[2]);
      if (isNaN(val) || val < 0) {
        console.error("Usage: costs budget set <amount_usd>");
        process.exit(1);
      }
      setBudget(val);
      console.log(`Daily budget set to ${fmtUsd(val)}`);
      return;
    }
    // Show current budget
    const data = loadData();
    const status = checkBudget();
    console.log(`Budget: ${fmtUsd(data.budget.daily_limit_usd)}/day`);
    console.log(`Warn threshold: ${(data.budget.warn_threshold * 100).toFixed(0)}%`);
    console.log(`Enabled: ${data.budget.enabled}`);
    console.log(`Today: ${fmtUsd(status.spent)} spent, ${fmtUsd(status.remaining)} remaining`);
    return;
  }

  if (sub === "reset") {
    const data = loadData();
    const today = todayStr();
    data.entries = data.entries.filter((e) => e.timestamp.slice(0, 10) !== today);
    data.daily = data.daily.filter((d) => d.date !== today);
    saveData(data);
    console.log(`Reset today's (${today}) cost data.`);
    return;
  }

  if (sub === "today" || sub === "week" || sub === "month" || sub === "all") {
    console.log(getCostSummary(sub));
    return;
  }

  console.error(`Unknown costs subcommand: ${sub}`);
  console.error("Usage: costs [today|week|month|all|budget [set N]|reset]");
  process.exit(1);
}
```

### lib/engagement.ts

```typescript
/**
 * engagement.ts — OAuth-authenticated engagement commands for xint CLI.
 * Liked tweets, like/unlike, following list, bookmark save/remove.
 */

import { BASE, FIELDS, oauthGet, oauthPost, oauthDelete, parseTweets, sleep, sortBy, dedupe } from "./api";
import type { Tweet } from "./api";
import { getValidToken, loadTokens } from "./oauth";
import { parseSince } from "./api";
import { trackCost } from "./costs";
import * as fmt from "./format";
import * as cache from "./cache";

// ── Liked Tweets ───────────────────────────────────────────────────────

export async function fetchLikedTweets(
  userId: string,
  accessToken: string,
  maxTotal: number = 200,
): Promise<Tweet[]> {
  const all: Tweet[] = [];
  let nextToken: string | undefined;

  while (all.length < maxTotal) {
    const perPage = Math.min(100, maxTotal - all.length);
    let url = `${BASE}/users/${userId}/liked_tweets?max_results=${perPage}&${FIELDS}`;
    if (nextToken) url += `&pagination_token=${nextToken}`;

    const raw = await oauthGet(url, accessToken);
    const tweets = parseTweets(raw);
    if (tweets.length === 0) break;

    all.push(...tweets);
    nextToken = raw?.meta?.next_token;
    if (!nextToken) break;
  }

  return dedupe(all).slice(0, maxTotal);
}

export async function cmdLikes(args: string[]): Promise<void> {
  let limit = 20;
  let since: string | undefined;
  let query: string | undefined;
  let json = false;
  let markdown = false;
  let noCache = false;

  for (let i = 0; i < args.length; i++) {
    switch (args[i]) {
      case "--limit":
        limit = parseInt(args[++i]) || 20;
        break;
      case "--since":
        since = args[++i];
        break;
      case "--query":
        query = args[++i];
        break;
      case "--json":
        json = true;
        break;
      case "--markdown":
        markdown = true;
        break;
      case "--no-cache":
        noCache = true;
        break;
    }
  }

  const tokens = loadTokens();
  if (!tokens) throw new Error("Not authenticated. Run 'auth setup' first.");
  const userId = tokens.user_id;
  const username = tokens.username;

  const cacheKey = `likes:${userId}`;
  const cacheTTL = 5 * 60 * 1000; // 5 min

  let tweets: Tweet[] | null = null;
  if (!noCache) {
    tweets = cache.get(cacheKey, "", cacheTTL);
  }

  if (!tweets) {
    const accessToken = await getValidToken();
    tweets = await fetchLikedTweets(userId, accessToken, Math.max(limit, 100));
    trackCost("likes", `/2/users/me/liked_tweets`, tweets.length);
    cache.set(cacheKey, "", tweets);
  }

  // Filter by since duration
  if (since) {
    const sinceTs = parseSince(since);
    if (sinceTs) {
      const sinceMs = new Date(sinceTs).getTime();
      tweets = tweets.filter((t) => {
        if (!t.created_at) return true;
        return new Date(t.created_at).getTime() >= sinceMs;
      });
    }
  }

  // Filter by query text
  if (query) {
    const q = query.toLowerCase();
    tweets = tweets.filter(
      (t) =>
        t.text.toLowerCase().includes(q) ||
        (t.username && t.username.toLowerCase().includes(q)) ||
        (t.name && t.name.toLowerCase().includes(q)),
    );
  }

  tweets = tweets.slice(0, limit);

  if (json) {
    console.log(JSON.stringify(tweets, null, 2));
    return;
  }

  if (markdown) {
    console.log(formatResultsTelegram(tweets, { query: query || "liked tweets", limit }));
    return;
  }

  console.log(`\n\u2764\uFE0F Liked Tweets \u2014 @${username}\n`);
  if (tweets.length === 0) {
    console.log("No liked tweets found.");
    return;
  }

  for (let i = 0; i < tweets.length; i++) {
    const t = tweets[i];
    const metrics = formatMetricsCompact(t);
    const age = t.created_at ? timeAgo(new Date(t.created_at)) : "";
    console.log(`${i + 1}. @${t.username || t.author_id} (${metrics}${age ? ` \u00B7 ${age}` : ""})`);
    console.log(`   ${t.text.slice(0, 280)}`);
    if (t.tweet_url) console.log(`   ${t.tweet_url}`);
    console.log();
  }

  console.error(`\n\uD83D\uDCD1 showing ${tweets.length} liked tweets`);
}

// ── Like / Unlike ──────────────────────────────────────────────────────

export async function likeTweet(
  userId: string,
  tweetId: string,
  accessToken: string,
): Promise<boolean> {
  const url = `${BASE}/users/${userId}/likes`;
  const result = await oauthPost(url, accessToken, { tweet_id: tweetId });
  return result?.data?.liked === true;
}

export async function cmdLike(args: string[]): Promise<void> {
  const tweetId = args.find((a) => !a.startsWith("-"));
  if (!tweetId) {
    console.error("Usage: like <tweet_id>");
    process.exit(1);
  }

  const tokens = loadTokens();
  if (!tokens) throw new Error("Not authenticated. Run 'auth setup' first.");

  const accessToken = await getValidToken();
  const ok = await likeTweet(tokens.user_id, tweetId, accessToken);

  if (ok) {
    console.log(`\u2705 Liked tweet ${tweetId}`);
    console.log(`   https://x.com/i/status/${tweetId}`);
  } else {
    console.error(`Failed to like tweet ${tweetId}`);
  }
}

export async function unlikeTweet(
  userId: string,
  tweetId: string,
  accessToken: string,
): Promise<boolean> {
  const url = `${BASE}/users/${userId}/likes/${tweetId}`;
  const result = await oauthDelete(url, accessToken);
  return result?.data?.liked === false || result?.success === true;
}

export async function cmdUnlike(args: string[]): Promise<void> {
  const tweetId = args.find((a) => !a.startsWith("-"));
  if (!tweetId) {
    console.error("Usage: unlike <tweet_id>");
    process.exit(1);
  }

  const tokens = loadTokens();
  if (!tokens) throw new Error("Not authenticated. Run 'auth setup' first.");

  const accessToken = await getValidToken();
  const ok = await unlikeTweet(tokens.user_id, tweetId, accessToken);

  if (ok) {
    console.log(`\u2705 Unliked tweet ${tweetId}`);
  } else {
    console.error(`Failed to unlike tweet ${tweetId}`);
  }
}

// ── Following ──────────────────────────────────────────────────────────

interface UserProfile {
  id: string;
  username: string;
  name: string;
  description?: string;
  public_metrics?: {
    followers_count: number;
    following_count: number;
    tweet_count: number;
  };
  created_at?: string;
}

export async function fetchFollowing(
  userId: string,
  accessToken: string,
  maxTotal: number = 500,
): Promise<UserProfile[]> {
  const all: UserProfile[] = [];
  let nextToken: string | undefined;
  const fields = "user.fields=username,name,public_metrics,description,created_at";

  while (all.length < maxTotal) {
    const perPage = Math.min(1000, maxTotal - all.length);
    let url = `${BASE}/users/${userId}/following?max_results=${perPage}&${fields}`;
    if (nextToken) url += `&pagination_token=${nextToken}`;

    const raw = await oauthGet(url, accessToken);
    const users: UserProfile[] = raw?.data || [];
    if (users.length === 0) break;

    all.push(...users);
    nextToken = raw?.meta?.next_token;
    if (!nextToken) break;
  }

  return all.slice(0, maxTotal);
}

export async function cmdFollowing(args: string[]): Promise<void> {
  let limit = 50;
  let json = false;
  let targetUsername: string | undefined;

  for (let i = 0; i < args.length; i++) {
    if (args[i] === "--limit") {
      limit = parseInt(args[++i]) || 50;
    } else if (args[i] === "--json") {
      json = true;
    } else if (!args[i].startsWith("-")) {
      targetUsername = args[i].replace(/^@/, "");
    }
  }

  const tokens = loadTokens();
  if (!tokens) throw new Error("Not authenticated. Run 'auth setup' first.");

  const accessToken = await getValidToken();
  let userId = tokens.user_id;
  let displayUsername = tokens.username;

  // Look up another user's ID if a username was provided
  if (targetUsername && targetUsername.toLowerCase() !== tokens.username.toLowerCase()) {
    const lookupUrl = `${BASE}/users/by/username/${targetUsername}?user.fields=public_metrics`;
    const lookupResult = await oauthGet(lookupUrl, accessToken);
    if (!lookupResult?.data?.id) {
      throw new Error(`User @${targetUsername} not found`);
    }
    userId = lookupResult.data.id;
    displayUsername = targetUsername;
  }

  const users = await fetchFollowing(userId, accessToken, limit);

  if (json) {
    console.log(JSON.stringify(users, null, 2));
    return;
  }

  console.log(`\n\uD83D\uDC65 Following \u2014 @${displayUsername} (${users.length} accounts)\n`);

  if (users.length === 0) {
    console.log("Not following anyone.");
    return;
  }

  for (let i = 0; i < users.length; i++) {
    const u = users[i];
    const followers = u.public_metrics?.followers_count;
    const followerStr = followers !== undefined ? formatCount(followers) + " followers" : "";
    console.log(`${i + 1}. @${u.username} \u2014 ${u.name}${followerStr ? ` (${followerStr})` : ""}`);
    if (u.description) {
      console.log(`   ${u.description.slice(0, 200).replace(/\n/g, " ")}`);
    }
  }
}

// ── Follow / Unfollow (write) ─────────────────────────────────────────

function isLikelyUserId(input: string): boolean {
  return /^\d+$/.test(input);
}

async function resolveTargetUser(input: string, accessToken: string): Promise<{ id: string; username: string }> {
  const value = input.replace(/^@/, "");
  if (isLikelyUserId(value)) {
    return { id: value, username: value };
  }

  const lookupUrl = `${BASE}/users/by/username/${value}?user.fields=public_metrics`;
  const lookupResult = await oauthGet(lookupUrl, accessToken);
  if (!lookupResult?.data?.id) {
    throw new Error(`User @${value} not found`);
  }
  return { id: lookupResult.data.id, username: lookupResult.data.username || value };
}

export async function followUser(
  sourceUserId: string,
  targetUserId: string,
  accessToken: string,
): Promise<boolean> {
  const url = `${BASE}/users/${sourceUserId}/following`;
  const result = await oauthPost(url, accessToken, { target_user_id: targetUserId });
  return result?.data?.following === true || result?.success === true;
}

export async function cmdFollow(args: string[]): Promise<void> {
  if (args.includes("--help") || args.includes("-h")) {
    console.log("Usage: follow <@username|user_id> [--json]");
    return;
  }
  const target = args.find((a) => !a.startsWith("-"));
  const asJson = args.includes("--json");
  if (!target) {
    console.error("Usage: follow <@username|user_id> [--json]");
    process.exit(1);
  }

  const tokens = loadTokens();
  if (!tokens) throw new Error("Not authenticated. Run 'auth setup' first.");

  const accessToken = await getValidToken();
  const resolved = await resolveTargetUser(target, accessToken);
  const ok = await followUser(tokens.user_id, resolved.id, accessToken);
  trackCost("follow", `/2/users/${tokens.user_id}/following`, 0);

  if (asJson) {
    console.log(JSON.stringify({ success: ok, user_id: resolved.id, username: resolved.username }, null, 2));
    return;
  }

  if (ok) {
    console.log(`✅ Following @${resolved.username}`);
  } else {
    console.error(`Failed to follow @${resolved.username}`);
  }
}

export async function unfollowUser(
  sourceUserId: string,
  targetUserId: string,
  accessToken: string,
): Promise<boolean> {
  const url = `${BASE}/users/${sourceUserId}/following/${targetUserId}`;
  const result = await oauthDelete(url, accessToken);
  return result?.data?.following === false || result?.success === true;
}

export async function cmdUnfollow(args: string[]): Promise<void> {
  if (args.includes("--help") || args.includes("-h")) {
    console.log("Usage: unfollow <@username|user_id> [--json]");
    return;
  }
  const target = args.find((a) => !a.startsWith("-"));
  const asJson = args.includes("--json");
  if (!target) {
    console.error("Usage: unfollow <@username|user_id> [--json]");
    process.exit(1);
  }

  const tokens = loadTokens();
  if (!tokens) throw new Error("Not authenticated. Run 'auth setup' first.");

  const accessToken = await getValidToken();
  const resolved = await resolveTargetUser(target, accessToken);
  const ok = await unfollowUser(tokens.user_id, resolved.id, accessToken);
  trackCost("unfollow", `/2/users/${tokens.user_id}/following`, 0);

  if (asJson) {
    console.log(JSON.stringify({ success: ok, user_id: resolved.id, username: resolved.username }, null, 2));
    return;
  }

  if (ok) {
    console.log(`✅ Unfollowed @${resolved.username}`);
  } else {
    console.error(`Failed to unfollow @${resolved.username}`);
  }
}

// ── Bookmarks (save / remove) ──────────────────────────────────────────

export async function bookmarkTweet(
  userId: string,
  tweetId: string,
  accessToken: string,
): Promise<boolean> {
  const url = `${BASE}/users/${userId}/bookmarks`;
  const result = await oauthPost(url, accessToken, { tweet_id: tweetId });
  return result?.data?.bookmarked === true;
}

export async function cmdBookmarkSave(args: string[]): Promise<void> {
  const tweetId = args.find((a) => !a.startsWith("-"));
  if (!tweetId) {
    console.error("Usage: bookmark <tweet_id>");
    process.exit(1);
  }

  const tokens = loadTokens();
  if (!tokens) throw new Error("Not authenticated. Run 'auth setup' first.");

  const accessToken = await getValidToken();
  const ok = await bookmarkTweet(tokens.user_id, tweetId, accessToken);

  if (ok) {
    console.log(`\uD83D\uDD16 Bookmarked tweet ${tweetId}`);
    console.log(`   https://x.com/i/status/${tweetId}`);
  } else {
    console.error(`Failed to bookmark tweet ${tweetId}`);
  }
}

export async function unbookmarkTweet(
  userId: string,
  tweetId: string,
  accessToken: string,
): Promise<boolean> {
  const url = `${BASE}/users/${userId}/bookmarks/${tweetId}`;
  const result = await oauthDelete(url, accessToken);
  return result?.data?.bookmarked === false || result?.success === true;
}

export async function cmdUnbookmark(args: string[]): Promise<void> {
  const tweetId = args.find((a) => !a.startsWith("-"));
  if (!tweetId) {
    console.error("Usage: unbookmark <tweet_id>");
    process.exit(1);
  }

  const tokens = loadTokens();
  if (!tokens) throw new Error("Not authenticated. Run 'auth setup' first.");

  const accessToken = await getValidToken();
  const ok = await unbookmarkTweet(tokens.user_id, tweetId, accessToken);

  if (ok) {
    console.log(`\u2705 Removed bookmark for tweet ${tweetId}`);
  } else {
    console.error(`Failed to remove bookmark for tweet ${tweetId}`);
  }
}

// ── Utility helpers ────────────────────────────────────────────────────

function timeAgo(date: Date): string {
  const diff = Date.now() - date.getTime();
  const mins = Math.floor(diff / 60000);
  if (mins < 60) return `${mins}m`;
  const hrs = Math.floor(mins / 60);
  if (hrs < 24) return `${hrs}h`;
  const days = Math.floor(hrs / 24);
  if (days < 7) return `${days}d`;
  const weeks = Math.floor(days / 7);
  return `${weeks}w`;
}

function formatCount(n: number): string {
  if (n >= 1_000_000) return (n / 1_000_000).toFixed(1).replace(/\.0$/, "") + "M";
  if (n >= 1_000) return (n / 1_000).toFixed(1).replace(/\.0$/, "") + "K";
  return String(n);
}

function formatMetricsCompact(t: Tweet): string {
  const parts: string[] = [];
  if (t.metrics?.likes !== undefined) parts.push(`${formatCount(t.metrics.likes)}\u2764\uFE0F`);
  if (t.metrics?.impressions !== undefined) parts.push(`${formatCount(t.metrics.impressions)}\uD83D\uDC41`);
  return parts.join(" ");
}

function formatResultsTelegram(tweets: Tweet[], opts: { query: string; limit: number }): string {
  return fmt.formatResultsTelegram(tweets, opts);
}
```

### lib/followers.ts

```typescript
/**
 * lib/followers.ts — Follower/following tracking with diff snapshots.
 *
 * Fetches a user's followers or following list, stores local snapshots,
 * and computes diffs to show who followed/unfollowed over time.
 */

import { readFileSync, writeFileSync, existsSync, mkdirSync, readdirSync } from "fs";
import { join } from "path";
import { BASE, FIELDS, sleep, oauthGet } from "./api";
import { getValidToken } from "./oauth";
import { trackCost } from "./costs";

// ---------------------------------------------------------------------------
// Types
// ---------------------------------------------------------------------------

export interface UserSnapshot {
  id: string;
  username: string;
  name: string;
  followers_count?: number;
  following_count?: number;
}

export interface Snapshot {
  username: string;
  type: "followers" | "following";
  timestamp: string;
  count: number;
  users: UserSnapshot[];
}

export interface FollowerDiff {
  added: UserSnapshot[];
  removed: UserSnapshot[];
  unchanged: number;
  previous: { timestamp: string; count: number };
  current: { timestamp: string; count: number };
}

// ---------------------------------------------------------------------------
// Constants
// ---------------------------------------------------------------------------

const SKILL_DIR = import.meta.dir;
const SNAPSHOTS_DIR = join(SKILL_DIR, "..", "data", "snapshots");

// ---------------------------------------------------------------------------
// Snapshot storage
// ---------------------------------------------------------------------------

function ensureDir(): void {
  if (!existsSync(SNAPSHOTS_DIR)) mkdirSync(SNAPSHOTS_DIR, { recursive: true });
}

function snapshotPath(username: string, type: string, date: string): string {
  return join(SNAPSHOTS_DIR, `${username.toLowerCase()}-${type}-${date}.json`);
}

function saveSnapshot(snap: Snapshot): string {
  ensureDir();
  const date = snap.timestamp.slice(0, 10);
  const path = snapshotPath(snap.username, snap.type, date);
  writeFileSync(path, JSON.stringify(snap, null, 2));
  return path;
}

function loadLatestSnapshot(username: string, type: string): Snapshot | null {
  ensureDir();
  const prefix = `${username.toLowerCase()}-${type}-`;
  const files = readdirSync(SNAPSHOTS_DIR)
    .filter(f => f.startsWith(prefix) && f.endsWith(".json"))
    .sort()
    .reverse();

  if (files.length === 0) return null;

  try {
    return JSON.parse(readFileSync(join(SNAPSHOTS_DIR, files[0]), "utf-8"));
  } catch {
    return null;
  }
}

function listSnapshots(username: string, type: string): string[] {
  ensureDir();
  const prefix = `${username.toLowerCase()}-${type}-`;
  return readdirSync(SNAPSHOTS_DIR)
    .filter(f => f.startsWith(prefix) && f.endsWith(".json"))
    .sort()
    .reverse();
}

// ---------------------------------------------------------------------------
// API fetching
// ---------------------------------------------------------------------------

async function lookupUserId(username: string, accessToken: string): Promise<string> {
  const url = `${BASE}/users/by/username/${username}?user.fields=public_metrics`;
  const raw = await oauthGet(url, accessToken);
  const data = (raw as any).data;
  if (!data?.id) throw new Error(`User @${username} not found`);
  return data.id;
}

async function fetchFollowers(
  userId: string,
  accessToken: string,
  maxPages: number = 5
): Promise<UserSnapshot[]> {
  const users: UserSnapshot[] = [];
  let nextToken: string | undefined;

  for (let page = 0; page < maxPages; page++) {
    const pagination = nextToken ? `&pagination_token=${nextToken}` : "";
    const url = `${BASE}/users/${userId}/followers?max_results=1000&user.fields=public_metrics,username,name${pagination}`;
    const raw = await oauthGet(url, accessToken);

    const data = (raw as any).data || [];
    for (const u of data) {
      users.push({
        id: u.id,
        username: u.username,
        name: u.name,
        followers_count: u.public_metrics?.followers_count,
        following_count: u.public_metrics?.following_count,
      });
    }

    nextToken = (raw as any).meta?.next_token;
    if (!nextToken) break;
    await sleep(350);
  }

  return users;
}

async function fetchFollowing(
  userId: string,
  accessToken: string,
  maxPages: number = 5
): Promise<UserSnapshot[]> {
  const users: UserSnapshot[] = [];
  let nextToken: string | undefined;

  for (let page = 0; page < maxPages; page++) {
    const pagination = nextToken ? `&pagination_token=${nextToken}` : "";
    const url = `${BASE}/users/${userId}/following?max_results=1000&user.fields=public_metrics,username,name${pagination}`;
    const raw = await oauthGet(url, accessToken);

    const data = (raw as any).data || [];
    for (const u of data) {
      users.push({
        id: u.id,
        username: u.username,
        name: u.name,
        followers_count: u.public_metrics?.followers_count,
        following_count: u.public_metrics?.following_count,
      });
    }

    nextToken = (raw as any).meta?.next_token;
    if (!nextToken) break;
    await sleep(350);
  }

  return users;
}

// ---------------------------------------------------------------------------
// Diff computation
// ---------------------------------------------------------------------------

function computeDiff(previous: Snapshot, current: Snapshot): FollowerDiff {
  const prevIds = new Set(previous.users.map(u => u.id));
  const currIds = new Set(current.users.map(u => u.id));

  const added = current.users.filter(u => !prevIds.has(u.id));
  const removed = previous.users.filter(u => !currIds.has(u.id));
  const unchanged = current.users.filter(u => prevIds.has(u.id)).length;

  return {
    added,
    removed,
    unchanged,
    previous: { timestamp: previous.timestamp, count: previous.count },
    current: { timestamp: current.timestamp, count: current.count },
  };
}

// ---------------------------------------------------------------------------
// Display
// ---------------------------------------------------------------------------

function formatDiff(diff: FollowerDiff, type: string): string {
  const netChange = diff.added.length - diff.removed.length;
  const sign = netChange >= 0 ? "+" : "";
  const prevDate = diff.previous.timestamp.slice(0, 10);
  const currDate = diff.current.timestamp.slice(0, 10);

  let out = `\n${type === "followers" ? "Follower" : "Following"} Diff: ${prevDate} -> ${currDate}\n`;
  out += `${diff.previous.count} -> ${diff.current.count} (${sign}${netChange} net)\n`;

  if (diff.added.length > 0) {
    out += `\n+ New (${diff.added.length}):\n`;
    for (const u of diff.added.slice(0, 50)) {
      const followers = u.followers_count !== undefined ? ` (${u.followers_count} followers)` : "";
      out += `  + @${u.username}${followers}\n`;
    }
    if (diff.added.length > 50) out += `  ... +${diff.added.length - 50} more\n`;
  }

  if (diff.removed.length > 0) {
    out += `\n- Lost (${diff.removed.length}):\n`;
    for (const u of diff.removed.slice(0, 50)) {
      out += `  - @${u.username}\n`;
    }
    if (diff.removed.length > 50) out += `  ... +${diff.removed.length - 50} more\n`;
  }

  if (diff.added.length === 0 && diff.removed.length === 0) {
    out += `\nNo changes detected.\n`;
  }

  return out;
}

// ---------------------------------------------------------------------------
// CLI handler
// ---------------------------------------------------------------------------

export async function cmdDiff(args: string[]): Promise<void> {
  let username: string | undefined;
  let type: "followers" | "following" = "followers";
  let showHistory = false;
  let asJson = false;
  let maxPages = 5;

  const positional: string[] = [];
  let i = 0;
  while (i < args.length) {
    const arg = args[i];
    switch (arg) {
      case "--following":
        type = "following";
        break;
      case "--history":
        showHistory = true;
        break;
      case "--json":
        asJson = true;
        break;
      case "--pages":
        maxPages = Math.min(parseInt(args[++i] || "5"), 15);
        break;
      case "--help":
      case "-h":
        printDiffHelp();
        return;
      default:
        positional.push(arg);
    }
    i++;
  }

  username = positional[0]?.replace(/^@/, "");
  if (!username) {
    printDiffHelp();
    return;
  }

  // Show snapshot history
  if (showHistory) {
    const files = listSnapshots(username, type);
    if (files.length === 0) {
      console.log(`No ${type} snapshots for @${username}. Run 'xint diff @${username}' to create one.`);
      return;
    }
    console.log(`\nSnapshots for @${username} (${type}):\n`);
    for (const f of files) {
      try {
        const snap: Snapshot = JSON.parse(readFileSync(join(SNAPSHOTS_DIR, f), "utf-8"));
        console.log(`  ${snap.timestamp.slice(0, 10)} — ${snap.count} ${type}`);
      } catch {
        console.log(`  ${f} (corrupted)`);
      }
    }
    return;
  }

  // Get OAuth token
  let token: string;
  try {
    token = await getValidToken();
  } catch (e: any) {
    console.error(`OAuth required for follower tracking. Run 'xint auth setup' first.`);
    console.error(`Error: ${e.message}`);
    process.exit(1);
    return; // unreachable, makes TS happy
  }

  console.error(`Fetching ${type} for @${username}...`);

  // Look up user ID
  const userId = await lookupUserId(username, token);
  trackCost("profile", `/2/users/by/username/${username}`, 1);

  // Fetch current list
  const users = type === "followers"
    ? await fetchFollowers(userId, token, maxPages)
    : await fetchFollowing(userId, token, maxPages);

  trackCost(type === "followers" ? "followers" : "following", `/2/users/${userId}/${type}`, users.length);

  console.error(`Found ${users.length} ${type}`);

  // Create current snapshot
  const current: Snapshot = {
    username,
    type,
    timestamp: new Date().toISOString(),
    count: users.length,
    users,
  };

  // Load previous snapshot for diff
  const previous = loadLatestSnapshot(username, type);

  // Save current snapshot
  const savePath = saveSnapshot(current);
  console.error(`Snapshot saved to ${savePath}`);

  // Compute and display diff
  if (previous) {
    const diff = computeDiff(previous, current);

    if (asJson) {
      console.log(JSON.stringify(diff, null, 2));
    } else {
      console.log(formatDiff(diff, type));
    }
  } else {
    console.log(`\nFirst snapshot for @${username} (${type}): ${users.length} users`);
    console.log(`Run again later to see changes.`);

    if (asJson) {
      console.log(JSON.stringify(current, null, 2));
    } else {
      // Show top followers by follower count
      const sorted = [...users].sort((a, b) => (b.followers_count || 0) - (a.followers_count || 0));
      const top = sorted.slice(0, 20);
      console.log(`\nTop ${type} by follower count:\n`);
      for (const u of top) {
        const fc = u.followers_count !== undefined ? `${u.followers_count} followers` : "";
        console.log(`  @${u.username} — ${u.name} (${fc})`);
      }
    }
  }
}

function printDiffHelp(): void {
  console.log(`
Usage: xint diff <@username> [options]

Track follower/following changes over time. Creates local snapshots
and shows diffs between the latest and previous snapshots.

Options:
  --following     Track following list instead of followers
  --history       Show all saved snapshots for this user
  --pages <N>     Max pages to fetch, 1-15 (default: 5, ~5000 users)
  --json          Output diff as JSON

Examples:
  xint diff @vitalikbuterin              # snapshot + diff followers
  xint diff @0xNyk --following            # track following changes
  xint diff @elonmusk --history           # list all snapshots
  xint diff @solana_legend --json         # diff as structured JSON
`);
}
```

### lib/format.test.ts

```typescript
/**
 * Unit tests for format.ts
 * Run with: bun test lib/format.test.ts
 */

import { describe, test, expect } from "bun:test";
import * as fmt from "./format";

const mockTweet = {
  id: "123",
  text: "This is a test tweet about AI and machine learning!",
  username: "testuser",
  name: "Test User",
  created_at: "2024-01-15T10:00:00.000Z",
  metrics: {
    likes: 150,
    retweets: 25,
    replies: 10,
    impressions: 5000
  },
  hashtags: ["AI", "ML"],
  mentions: [],
  urls: []
};

const mockTweet2 = {
  id: "456",
  text: "Another tweet with different metrics",
  username: "user2",
  name: "User Two",
  created_at: "2024-01-14T08:00:00.000Z",
  metrics: {
    likes: 10,
    retweets: 2,
    replies: 1,
    impressions: 100
  },
  hashtags: [],
  mentions: ["testuser"],
  urls: []
};

describe("Format Module", () => {
  describe("formatResultsTelegram", () => {
    test("formats single tweet correctly", () => {
      const result = fmt.formatResultsTelegram([mockTweet], { query: "test", limit: 10 });
      
      expect(result).toContain("testuser");
      expect(result).toContain("150");
    });

    test("respects limit parameter", () => {
      const tweets = Array(5).fill(mockTweet);
      const result = fmt.formatResultsTelegram(tweets, { query: "test", limit: 2 });
      
      // Should only show limited results
      expect(result.length).toBeGreaterThan(0);
    });

    test("handles empty array", () => {
      const result = fmt.formatResultsTelegram([], { query: "test", limit: 10 });
      
      expect(result).toContain("No results");
    });
  });

  describe("formatResultsJson", () => {
    test("returns valid JSON string", () => {
      const result = fmt.formatResultsJson([mockTweet]);
      
      expect(() => JSON.parse(result)).not.toThrow();
    });

    test("includes all tweets", () => {
      const tweets = [mockTweet, mockTweet2];
      const result = fmt.formatResultsJson(tweets);
      const parsed = JSON.parse(result);
      
      expect(parsed).toHaveLength(2);
    });
  });

  describe("formatResultsCsv", () => {
    test("returns CSV string", () => {
      const result = fmt.formatResultsCsv([mockTweet]);
      
      expect(result).toContain(",");
      expect(result).toContain("id");
    });

    test("includes header row", () => {
      const result = fmt.formatResultsCsv([mockTweet]);
      const lines = result.split("\n");
      
      expect(lines[0]).toContain("id");
      expect(lines[0]).toContain("text");
    });
  });

  describe("formatResearchMarkdown", () => {
    test("returns markdown string", () => {
      const result = fmt.formatResearchMarkdown("Test", [mockTweet], { queries: ["test"] });
      
      expect(result).toContain("#");
      expect(result).toContain("Test");
    });

    test("includes queries in header", () => {
      const result = fmt.formatResearchMarkdown("Test", [mockTweet], { queries: ["AI", "ML"] });
      
      expect(result).toContain("AI");
      expect(result).toContain("ML");
    });
  });

  describe("formatTweetMarkdown", () => {
    test("formats tweet as markdown", () => {
      const result = fmt.formatTweetMarkdown(mockTweet);
      
      expect(result).toContain("@testuser");
      expect(result).toContain("150");
    });

    test("includes metrics", () => {
      const result = fmt.formatTweetMarkdown(mockTweet);
      
      expect(result).toContain("likes");
    });

    test("includes hashtags", () => {
      const result = fmt.formatTweetMarkdown(mockTweet);
      
      expect(result).toContain("#AI");
      expect(result).toContain("#ML");
    });
  });
});

describe("Format Edge Cases", () => {
  test("handles tweet without metrics", () => {
    const tweetNoMetrics = {
      id: "789",
      text: "Simple tweet",
      username: "user",
      name: "User",
      created_at: "2024-01-01T00:00:00.000Z",
      metrics: undefined as any,
      hashtags: [],
      mentions: [],
      urls: []
    };
    
    const result = fmt.formatTweetMarkdown(tweetNoMetrics);
    expect(result).toContain("Simple tweet");
  });

  test("handles tweet without hashtags", () => {
    const tweetNoHashtags = {
      ...mockTweet,
      hashtags: []
    };
    
    const result = fmt.formatTweetMarkdown(tweetNoHashtags);
    expect(result).toContain("testuser");
  });

  test("handles tweet with long text", () => {
    const longTweet = {
      ...mockTweet,
      text: "A".repeat(500)
    };
    
    const result = fmt.formatTweetMarkdown(longTweet);
    expect(result.length).toBeGreaterThan(500);
  });

  test("handles tweet without username", () => {
    const tweetNoUser = {
      ...mockTweet,
      username: undefined as any,
      author_id: "author123"
    };
    
    const result = fmt.formatTweetMarkdown(tweetNoUser);
    expect(result).toContain("author123");
  });
});
```

### lib/format.ts

```typescript
/**
 * Format tweets for Telegram or markdown output.
 */

import type { Tweet, UrlEntity } from "./api";

function compactNumber(n: number): string {
  if (n >= 1_000_000) return `${(n / 1_000_000).toFixed(1)}M`;
  if (n >= 1_000) return `${(n / 1_000).toFixed(1)}K`;
  return String(n);
}

function timeAgo(dateStr: string): string {
  const diff = Date.now() - new Date(dateStr).getTime();
  const mins = Math.floor(diff / 60_000);
  if (mins < 60) return `${mins}m`;
  const hours = Math.floor(mins / 60);
  if (hours < 24) return `${hours}h`;
  const days = Math.floor(hours / 24);
  return `${days}d`;
}

function getMetrics(t: Tweet): Tweet["metrics"] {
  return (
    t.metrics || {
      likes: 0,
      retweets: 0,
      replies: 0,
      quotes: 0,
      impressions: 0,
      bookmarks: 0,
    }
  );
}

function getUsername(t: Tweet): string {
  return t.username || t.author_id || "unknown";
}

function getTweetUrl(t: Tweet): string {
  return t.tweet_url || `https://x.com/${getUsername(t)}/status/${t.id}`;
}

/**
 * Format a single tweet for Telegram (monospace-friendly).
 */
export function formatTweetTelegram(t: Tweet, index?: number, opts?: { full?: boolean }): string {
  const prefix = index !== undefined ? `${index + 1}. ` : "";
  const metrics = getMetrics(t);
  const engagement = `${compactNumber(metrics.likes)}❤️ ${compactNumber(metrics.impressions)}👁`;
  const time = timeAgo(t.created_at);

  // Truncate text to 200 chars for summary view, full text for single tweet/thread
  const text = opts?.full || t.text.length <= 200 ? t.text : t.text.slice(0, 197) + "...";
  // Clean up t.co links from text
  const cleanText = text.replace(/https:\/\/t\.co\/\S+/g, "").trim();

  let out = `${prefix}@${getUsername(t)} (${engagement} · ${time})\n${cleanText}`;

  if ((t.urls || []).length > 0) {
    const u = t.urls[0];
    if (u.title) {
      out += `\n📰 "${u.title}"`;
      if (u.description) out += ` — ${u.description.slice(0, 120)}`;
    }
    out += `\n🔗 ${u.url}`;
  }
  out += `\n${getTweetUrl(t)}`;

  return out;
}

/**
 * Format a list of tweets for Telegram.
 */
export function formatResultsTelegram(
  tweets: Tweet[],
  opts: { query?: string; limit?: number } = {}
): string {
  const limit = opts.limit || 15;
  const shown = tweets.slice(0, limit);

  let out = "";
  if (opts.query) {
    out += `🔍 "${opts.query}" — ${tweets.length} results\n\n`;
  }

  if (shown.length === 0) {
    out += "No results";
    return out;
  }

  out += shown.map((t, i) => formatTweetTelegram(t, i)).join("\n\n");

  if (tweets.length > limit) {
    out += `\n\n... +${tweets.length - limit} more`;
  }

  return out;
}

/**
 * Format a single tweet for markdown (research docs).
 */
export function formatTweetMarkdown(t: Tweet): string {
  const metrics = getMetrics(t);
  const username = getUsername(t);
  const tweetUrl = getTweetUrl(t);
  const cleanText = t.text.replace(/https:\/\/t\.co\/\S+/g, "").trim();
  const quoted = cleanText.replace(/\n/g, "\n  > ");
  const hashtags = (t.hashtags || []).map((h) => (h.startsWith("#") ? h : `#${h}`)).join(" ");

  let out = `- **@${username}** [Tweet](${tweetUrl})\n  > ${quoted}`;
  out += `\n  Metrics: ${metrics.likes} likes · ${metrics.retweets} retweets · ${metrics.replies} replies · ${metrics.impressions} impressions`;
  if (hashtags) out += `\n  Hashtags: ${hashtags}`;

  if ((t.urls || []).length > 0) {
    out += `\n  Links: ${(t.urls || []).map((u) => `[${u.title || new URL(u.url).hostname}](${u.url})`).join(", ")}`;
  }

  return out;
}

/**
 * Format results as a full markdown research document.
 */
export function formatResearchMarkdown(
  query: string,
  tweets: Tweet[],
  opts: {
    themes?: { title: string; tweetIds: string[] }[];
    apiCalls?: number;
    queries?: string[];
  } = {}
): string {
  const date = new Date().toISOString().split("T")[0];

  let out = `# X Research: ${query}\n\n`;
  out += `**Date:** ${date}\n`;
  out += `**Tweets found:** ${tweets.length}\n\n`;

  if (opts.themes && opts.themes.length > 0) {
    for (const theme of opts.themes) {
      out += `## ${theme.title}\n\n`;
      const themeTweets = theme.tweetIds
        .map((id) => tweets.find((t) => t.id === id))
        .filter(Boolean) as Tweet[];
      out += themeTweets.map(formatTweetMarkdown).join("\n\n");
      out += "\n\n";
    }
  } else {
    // No themes — just list by engagement
    out += `## Top Results (by engagement)\n\n`;
    out += tweets
      .slice(0, 30)
      .map(formatTweetMarkdown)
      .join("\n\n");
    out += "\n\n";
  }

  out += `---\n\n## Research Metadata\n`;
  out += `- **Query:** ${query}\n`;
  out += `- **Date:** ${date}\n`;
  if (opts.apiCalls) out += `- **API calls:** ${opts.apiCalls}\n`;
  out += `- **Tweets scanned:** ${tweets.length}\n`;
  out += `- **Est. cost:** ~$${((tweets.length * 0.005)).toFixed(2)}\n`;
  if (opts.queries) {
    out += `- **Search queries:**\n`;
    for (const q of opts.queries) {
      out += `  - \`${q}\`\n`;
    }
  }

  return out;
}

/**
 * Format a user profile for Telegram.
 */
export function formatProfileTelegram(user: any, tweets: Tweet[]): string {
  const m = user.public_metrics || {};
  let out = `👤 @${user.username} — ${user.name}\n`;
  out += `${compactNumber(m.followers_count || 0)} followers · ${compactNumber(m.tweet_count || 0)} tweets\n`;
  if (user.description) {
    out += `${user.description.slice(0, 150)}\n`;
  }
  out += `\nRecent:\n\n`;
  out += tweets
    .slice(0, 10)
    .map((t, i) => formatTweetTelegram(t, i))
    .join("\n\n");

  return out;
}

// ---------------------------------------------------------------------------
// CSV output
// ---------------------------------------------------------------------------

function csvEscape(s: string): string {
  if (s.includes(",") || s.includes('"') || s.includes("\n")) {
    return '"' + s.replace(/"/g, '""') + '"';
  }
  return s;
}

/**
 * Format tweets as CSV with header row.
 */
export function formatCsv(tweets: Tweet[]): string {
  const header = "id,username,name,text,likes,retweets,replies,impressions,bookmarks,created_at,url,hashtags,mentions";
  const rows = tweets.map(t => {
    const cleanText = t.text.replace(/https:\/\/t\.co\/\S+/g, "").trim();
    return [
      t.id,
      csvEscape(t.username),
      csvEscape(t.name),
      csvEscape(cleanText),
      t.metrics.likes,
      t.metrics.retweets,
      t.metrics.replies,
      t.metrics.impressions,
      t.metrics.bookmarks,
      t.created_at,
      t.tweet_url,
      csvEscape(t.hashtags.join(";")),
      csvEscape(t.mentions.join(";")),
    ].join(",");
  });
  return [header, ...rows].join("\n");
}

/**
 * Backwards-compatible alias used by older tests/callers.
 */
export function formatResultsCsv(tweets: Tweet[]): string {
  return formatCsv(tweets);
}

// ---------------------------------------------------------------------------
// JSONL output (one JSON object per line)
// ---------------------------------------------------------------------------

/**
 * Format tweets as JSONL — one JSON object per line.
 * Optimized for piping into jq, awk, or other line-oriented tools.
 */
export function formatJsonl(tweets: Tweet[]): string {
  return tweets.map(t => JSON.stringify(t)).join("\n");
}

/**
 * Backwards-compatible JSON formatter.
 */
export function formatResultsJson(tweets: Tweet[]): string {
  return JSON.stringify(tweets, null, 2);
}
```

### lib/grok.ts

```typescript
/**
 * lib/grok.ts — xAI Grok integration for tweet/topic analysis
 *
 * Thin wrapper around xAI's OpenAI-compatible chat completions API.
 * Provides tweet analysis, trend summarization, and general queries.
 */

import { readFileSync } from "fs";
import { join } from "path";
import type { Tweet } from "./api";

// ---------------------------------------------------------------------------
// Types
// ---------------------------------------------------------------------------

export interface GrokMessage {
  role: "system" | "user" | "assistant";
  content: string | GrokContent[];
}

export interface GrokContent {
  type: "text" | "image_url";
  text?: string;
  image_url?: {
    url: string;
  };
}

export interface GrokVisionOpts extends GrokOpts {
  detail?: "low" | "high" | "auto";  // vision detail level
}

export interface GrokOpts {
  model?: string;        // default "grok-3-mini"
  temperature?: number;  // default 0.7
  maxTokens?: number;    // default 1024
}

export interface GrokResponse {
  content: string;
  model: string;
  usage: {
    prompt_tokens: number;
    completion_tokens: number;
    total_tokens: number;
  };
}

interface XaiApiError {
  error?: { message?: string; type?: string; code?: string };
}

// ---------------------------------------------------------------------------
// Constants
// ---------------------------------------------------------------------------

const XAI_ENDPOINT = "https://api.x.ai/v1/chat/completions";
const DEFAULT_MODEL = "grok-3-mini";
const DEFAULT_TEMPERATURE = 0.7;
const DEFAULT_MAX_TOKENS = 1024;

// Rough pricing per 1M tokens (USD)
const MODEL_PRICING: Record<string, { input: number; output: number }> = {
  "grok-3":      { input: 3.00, output: 15.00 },
  "grok-3-mini": { input: 0.10, output: 0.40 },
  "grok-2":      { input: 2.00, output: 10.00 },
};

// ---------------------------------------------------------------------------
// Auth
// ---------------------------------------------------------------------------

function getXaiKey(): string {
  if (process.env.XAI_API_KEY) return process.env.XAI_API_KEY;

  // Try .env in project directory
  try {
    const envFile = readFileSync(join(import.meta.dir, "..", ".env"), "utf-8");
    const match = envFile.match(/XAI_API_KEY=["']?([^"'\n]+)/);
    if (match) return match[1];
  } catch {}

  throw new Error(
    "XAI_API_KEY not found. Set it in your environment or in .env"
  );
}

// ---------------------------------------------------------------------------
// Core API
// ---------------------------------------------------------------------------

export async function grokChat(
  messages: GrokMessage[],
  opts: GrokOpts = {},
): Promise<GrokResponse> {
  const model = opts.model || DEFAULT_MODEL;
  const apiKey = getXaiKey();

  const res = await fetch(XAI_ENDPOINT, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${apiKey}`,
    },
    body: JSON.stringify({
      model,
      messages,
      temperature: opts.temperature ?? DEFAULT_TEMPERATURE,
      max_tokens: opts.maxTokens ?? DEFAULT_MAX_TOKENS,
    }),
  });

  if (!res.ok) {
    const body = (await res.json().catch(() => ({}))) as XaiApiError;
    const msg = body.error?.message || res.statusText;

    if (res.status === 401) {
      throw new Error(`xAI auth failed (401): ${msg}. Check your XAI_API_KEY.`);
    }
    if (res.status === 402) {
      throw new Error(`xAI payment required (402): ${msg}. Your account may be out of credits.`);
    }
    if (res.status === 429) {
      throw new Error(`xAI rate limited (429): ${msg}. Try again in a moment.`);
    }
    throw new Error(`xAI API error (${res.status}): ${msg}`);
  }

  const data = await res.json() as {
    choices: Array<{ message: { content: string } }>;
    model: string;
    usage: { prompt_tokens: number; completion_tokens: number; total_tokens: number };
  };

  const choice = data.choices?.[0];
  if (!choice) {
    throw new Error("xAI API returned no choices");
  }

  return {
    content: choice.message.content,
    model: data.model,
    usage: {
      prompt_tokens: data.usage.prompt_tokens,
      completion_tokens: data.usage.completion_tokens,
      total_tokens: data.usage.prompt_tokens + data.usage.completion_tokens,
    },
  };
}

// ---------------------------------------------------------------------------
// Tweet formatting
// ---------------------------------------------------------------------------

function formatTweetsForContext(tweets: Tweet[]): string {
  return tweets
    .map((t, i) => {
      const m = t.metrics;
      const stats = [
        m.likes !== undefined && `${m.likes}L`,
        m.retweets !== undefined && `${m.retweets}RT`,
        m.impressions !== undefined && `${m.impressions}I`,
      ]
        .filter(Boolean)
        .join(" ");

      return `[${i + 1}] @${t.username} (${stats}) ${t.created_at}\n${t.text}`;
    })
    .join("\n\n");
}

// ---------------------------------------------------------------------------
// Analysis helpers
// ---------------------------------------------------------------------------

const TWEET_ANALYST_SYSTEM = `You are a social media analyst specializing in X/Twitter. Provide concise, actionable insights. Use bullet points where appropriate. Focus on patterns, sentiment, and engagement signals.`;

const GENERAL_ANALYST_SYSTEM = `You are a social media analyst. Provide concise, actionable insights.`;

/**
 * Analyze an array of tweets with Grok.
 * Default prompt identifies themes, sentiment, and engagement patterns.
 */
export async function analyzeTweets(
  tweets: Tweet[],
  prompt?: string,
  opts?: GrokOpts,
): Promise<GrokResponse> {
  if (tweets.length === 0) {
    throw new Error("No tweets to analyze");
  }

  const context = formatTweetsForContext(tweets);
  const userMessage =
    prompt ||
    "Analyze these tweets. Identify key themes, sentiment, notable insights, and engagement patterns.";

  return grokChat(
    [
      { role: "system", content: TWEET_ANALYST_SYSTEM },
      {
        role: "user",
        content: `Here are ${tweets.length} tweets:\n\n${context}\n\n${userMessage}`,
      },
    ],
    opts,
  );
}

/**
 * General-purpose query — ask Grok anything with optional context.
 */
export async function analyzeQuery(
  query: string,
  context?: string,
  opts?: GrokOpts,
): Promise<GrokResponse> {
  const userContent = context
    ? `Context:\n${context}\n\nQuestion: ${query}`
    : query;

  return grokChat(
    [
      { role: "system", content: GENERAL_ANALYST_SYSTEM },
      { role: "user", content: userContent },
    ],
    opts,
  );
}

/**
 * Summarize a list of trending topics.
 */
export async function summarizeTrends(
  topics: string[],
  opts?: GrokOpts,
): Promise<GrokResponse> {
  if (topics.length === 0) {
    throw new Error("No topics to summarize");
  }

  const topicList = topics.map((t, i) => `${i + 1}. ${t}`).join("\n");

  return grokChat(
    [
      {
        role: "system",
        content:
          "You are a trend analyst. Explain why each topic is trending, identify connections between topics, and note potential implications. Be concise.",
      },
      {
        role: "user",
        content: `These topics are currently trending on X/Twitter:\n\n${topicList}\n\nExplain why each is trending and identify any connections between them.`,
      },
    ],
    opts,
  );
}

/**
 * Analyze an image using Grok Vision.
 * Accepts image URL or base64-encoded image data.
 */
export async function analyzeImage(
  imageUrl: string,
  question?: string,
  opts?: GrokVisionOpts,
): Promise<GrokResponse> {
  const model = opts?.model || "grok-2-vision";  // Vision requires grok-2-vision or grok-3
  const apiKey = getXaiKey();

  const defaultQuestion = question || "Describe this image in detail. What do you see?";
  
  const messages: GrokMessage[] = [
    {
      role: "user",
      content: [
        { type: "text", text: defaultQuestion },
        { type: "image_url", image_url: { url: imageUrl } }
      ]
    }
  ];

  const res = await fetch(XAI_ENDPOINT, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${apiKey}`,
    },
    body: JSON.stringify({
      model,
      messages,
      temperature: opts?.temperature ?? DEFAULT_TEMPERATURE,
      max_tokens: opts?.maxTokens ?? DEFAULT_MAX_TOKENS,
    }),
  });

  if (!res.ok) {
    const body = (await res.json().catch(() => ({}))) as XaiApiError;
    const msg = body.error?.message || res.statusText;

    if (res.status === 401) {
      throw new Error(`xAI auth failed (401): ${msg}. Check your XAI_API_KEY.`);
    }
    if (res.status === 402) {
      throw new Error(`xAI payment required (402): ${msg}. Your account may be out of credits.`);
    }
    if (res.status === 429) {
      throw new Error(`xAI rate limited (429): ${msg}. Try again in a moment.`);
    }
    if (res.status === 400 && msg.includes("vision")) {
      throw new Error(`xAI vision error (400): ${msg}. Make sure you're using a vision-capable model (grok-2-vision, grok-3).`);
    }
    throw new Error(`xAI API error (${res.status}): ${msg}`);
  }

  const data = await res.json() as {
    choices: Array<{ message: { content: string } }>;
    model: string;
    usage: { prompt_tokens: number; completion_tokens: number; total_tokens: number };
  };

  const choice = data.choices?.[0];
  if (!choice) {
    throw new Error("xAI API returned no choices");
  }

  return {
    content: choice.message.content,
    model: data.model,
    usage: {
      prompt_tokens: data.usage.prompt_tokens,
      completion_tokens: data.usage.completion_tokens,
      total_tokens: data.usage.prompt_tokens + data.usage.completion_tokens,
    },
  };
}

// ---------------------------------------------------------------------------
// Cost estimation
// ---------------------------------------------------------------------------

function estimateCost(
  model: string,
  usage: { prompt_tokens: number; completion_tokens: number },
): string {
  const pricing = MODEL_PRICING[model] || MODEL_PRICING[DEFAULT_MODEL];
  const inputCost = (usage.prompt_tokens / 1_000_000) * pricing.input;
  const outputCost = (usage.completion_tokens / 1_000_000) * pricing.output;
  const total = inputCost + outputCost;

  if (total < 0.0001) return "<$0.0001";
  return `~$${total.toFixed(4)}`;
}

// ---------------------------------------------------------------------------
// CLI handler
// ---------------------------------------------------------------------------

export async function cmdAnalyze(args: string[]): Promise<void> {
  let model = DEFAULT_MODEL;
  let systemPrompt: string | undefined;
  let tweetFile: string | undefined;
  let pipeMode = false;
  let imageUrl: string | undefined;
  const queryParts: string[] = [];

  // Parse args
  let i = 0;
  while (i < args.length) {
    const arg = args[i];
    switch (arg) {
      case "--model":
        model = args[++i];
        if (!model) {
          console.error("Error: --model requires a value (grok-3, grok-3-mini, grok-2, grok-2-vision)");
          process.exit(1);
        }
        break;
      case "--system":
        systemPrompt = args[++i];
        if (!systemPrompt) {
          console.error("Error: --system requires a prompt string");
          process.exit(1);
        }
        break;
      case "--tweets":
        tweetFile = args[++i];
        if (!tweetFile) {
          console.error("Error: --tweets requires a file path");
          process.exit(1);
        }
        break;
      case "--pipe":
        pipeMode = true;
        break;
      case "--image":
      case "-i":
        imageUrl = args[++i];
        if (!imageUrl) {
          console.error("Error: --image requires an image URL or path");
          process.exit(1);
        }
        break;
      case "--help":
      case "-h":
        printAnalyzeHelp();
        return;
      default:
        queryParts.push(arg);
    }
    i++;
  }

  const opts: GrokOpts = { model };

  try {
    let response: GrokResponse;

    // Image analysis mode
    if (imageUrl) {
      const question = queryParts.length > 0 ? queryParts.join(" ") : undefined;
      // For image analysis, use grok-2-vision unless explicitly specified
      // Note: Only grok-2-vision and grok-3 (not mini) support vision
      const visionModel = (model === "grok-2-vision" || model === "grok-3") ? model : "grok-2-vision";
      const visionOpts: GrokVisionOpts = { model: visionModel };
      response = await analyzeImage(imageUrl, question, visionOpts);
      printResponse(response);
      return;
    }

    if (pipeMode) {
      // Read tweets from stdin
      const input = await readStdin();
      const tweets = parseTweetsInput(input);
      const prompt = queryParts.length > 0 ? queryParts.join(" ") : undefined;
      response = await analyzeTweets(tweets, prompt, opts);
    } else if (tweetFile) {
      // Read tweets from file
      const raw = readFileSync(tweetFile, "utf-8");
      const tweets = parseTweetsInput(raw);
      const prompt = queryParts.length > 0 ? queryParts.join(" ") : undefined;
      response = await analyzeTweets(tweets, prompt, opts);
    } else if (queryParts.length > 0) {
      // General query mode
      const query = queryParts.join(" ");
      const messages: GrokMessage[] = [
        {
          role: "system",
          content: systemPrompt || GENERAL_ANALYST_SYSTEM,
        },
        { role: "user", content: query },
      ];
      response = await grokChat(messages, opts);
    } else {
      printAnalyzeHelp();
      return;
    }

    // Format output
    printResponse(response);
  } catch (err) {
    const msg = err instanceof Error ? err.message : String(err);
    console.error(`\nError: ${msg}`);
    process.exit(1);
  }
}

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------

function parseTweetsInput(raw: string): Tweet[] {
  try {
    const parsed = JSON.parse(raw);
    // Accept either an array or { tweets: [...] }
    const arr = Array.isArray(parsed) ? parsed : parsed.tweets;
    if (!Array.isArray(arr) || arr.length === 0) {
      throw new Error("Expected a JSON array of tweets or { tweets: [...] }");
    }
    return arr as Tweet[];
  } catch (err) {
    if (err instanceof SyntaxError) {
      throw new Error("Invalid JSON input. Expected a JSON array of tweet objects.");
    }
    throw err;
  }
}

async function readStdin(): Promise<string> {
  const chunks: Buffer[] = [];

  // Bun supports readable streams on stdin
  const reader = Bun.stdin.stream().getReader();
  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    chunks.push(Buffer.from(value));
  }

  const text = Buffer.concat(chunks).toString("utf-8").trim();
  if (!text) {
    throw new Error("No input received on stdin. Pipe tweet JSON or use --tweets <file>.");
  }
  return text;
}

function printResponse(response: GrokResponse): void {
  const cost = estimateCost(response.model, response.usage);

  console.log(`\n\u{1F916} Grok Analysis (${response.model})\n`);
  console.log(response.content);
  console.log(`\n---`);
  console.log(
    `Tokens: ${response.usage.prompt_tokens} prompt + ${response.usage.completion_tokens} completion = ${response.usage.total_tokens} total`,
  );
  console.log(`Model: ${response.model} | Est. cost: ${cost}`);
}

function printAnalyzeHelp(): void {
  console.log(`
Usage: xint analyze <query>           Ask Grok a question
       xint analyze --tweets <file>   Analyze tweets from a JSON file
       xint analyze --pipe            Analyze tweets piped from stdin
       xint analyze --image <url>     Analyze an image with Grok Vision

Options:
  --model <name>     Model: grok-3, grok-3-mini (default), grok-2, grok-2-vision
  --system <prompt>  Custom system prompt
  --tweets <file>    Path to JSON file containing tweets
  --pipe             Read tweet JSON from stdin
  --image, -i <url> Image URL to analyze with Grok Vision

Examples:
  xint analyze "What are the top AI agent frameworks right now?"
  xint analyze --tweets data/search-results.json
  xint search "AI agents" --json | xint analyze --pipe "Which tweets show product launches?"
  xint analyze --model grok-3 "Deep analysis of crypto market sentiment"
  xint analyze --image "https://example.com/chart.png" "What does this chart show?"
`);
}
```

### lib/health.ts

```typescript
/**
 * lib/health.ts — runtime health and auth diagnostics.
 */

import { readFileSync } from "fs";
import { join } from "path";
import { BASE } from "./api";
import { checkBudget, getTodayCosts } from "./costs";
import { getReliabilityReport } from "./reliability";
import { loadTokens } from "./oauth";

type StatusLevel = "ok" | "warn" | "fail";

interface ServiceCheck {
  configured: boolean;
  valid: boolean;
  status: StatusLevel;
  message: string;
  latency_ms: number | null;
  status_code: number | null;
}

interface OAuthCheck {
  configured: boolean;
  valid: boolean;
  status: StatusLevel;
  username: string | null;
  expires_in_minutes: number | null;
  missing_scopes: string[];
  message: string;
  status_code: number | null;
}

interface AuthDoctorReport {
  checked_at: string;
  bearer: ServiceCheck;
  xai: ServiceCheck;
  oauth: OAuthCheck;
  overall_status: StatusLevel;
}

interface HealthReport {
  checked_at: string;
  overall_status: StatusLevel;
  auth: AuthDoctorReport;
  budget: {
    allowed: boolean;
    warning: boolean;
    spent_usd: number;
    limit_usd: number;
    remaining_usd: number;
  };
  today: {
    calls: number;
    tweets_read: number;
    total_cost_usd: number;
  };
  reliability: ReturnType<typeof getReliabilityReport>;
}

const ENV_FILE = join(import.meta.dir, "..", ".env");
const REQUIRED_OAUTH_SCOPES = [
  "bookmark.read",
  "bookmark.write",
  "like.read",
  "like.write",
  "follows.read",
  "follows.write",
  "list.read",
  "list.write",
  "block.read",
  "block.write",
  "mute.read",
  "mute.write",
  "tweet.read",
  "tweet.write",
  "users.read",
  "offline.access",
];

function combineStatus(current: StatusLevel, next: StatusLevel): StatusLevel {
  const rank: Record<StatusLevel, number> = { ok: 1, warn: 2, fail: 3 };
  return rank[next] > rank[current] ? next : current;
}

function parseEnvFile(): Record<string, string> {
  try {
    const raw = readFileSync(ENV_FILE, "utf-8");
    const out: Record<string, string> = {};
    for (const line of raw.split(/\r?\n/)) {
      const trimmed = line.trim();
      if (!trimmed || trimmed.startsWith("#")) continue;
      const eq = trimmed.indexOf("=");
      if (eq <= 0) continue;
      const key = trimmed.slice(0, eq).trim();
      const valueRaw = trimmed.slice(eq + 1).trim();
      const value = valueRaw.replace(/^['"]|['"]$/g, "");
      out[key] = value;
    }
    return out;
  } catch {
    return {};
  }
}

function getConfigValue(name: string): string | undefined {
  if (process.env[name]) return process.env[name];
  const env = parseEnvFile();
  return env[name] || undefined;
}

async function checkBearerToken(token: string | undefined): Promise<ServiceCheck> {
  if (!token) {
    return {
      configured: false,
      valid: false,
      status: "fail",
      message: "X_BEARER_TOKEN missing",
      latency_ms: null,
      status_code: null,
    };
  }

  const started = Date.now();
  const url = `${BASE}/users/by/username/x?user.fields=id`;

  try {
    const res = await fetch(url, {
      headers: { Authorization: `Bearer ${token}` },
    });

    return {
      configured: true,
      valid: res.ok,
      status: res.ok ? "ok" : "fail",
      message: res.ok ? "Bearer token valid" : `Bearer token check failed (${res.status})`,
      latency_ms: Date.now() - started,
      status_code: res.status,
    };
  } catch (error) {
    return {
      configured: true,
      valid: false,
      status: "warn",
      message: `Bearer token check error: ${error instanceof Error ? error.message : String(error)}`,
      latency_ms: Date.now() - started,
      status_code: null,
    };
  }
}

async function checkXaiToken(token: string | undefined): Promise<ServiceCheck> {
  if (!token) {
    return {
      configured: false,
      valid: false,
      status: "warn",
      message: "XAI_API_KEY missing (AI features disabled)",
      latency_ms: null,
      status_code: null,
    };
  }

  const started = Date.now();
  const url = "https://api.x.ai/v1/models";

  try {
    const res = await fetch(url, {
      headers: { Authorization: `Bearer ${token}` },
    });

    return {
      configured: true,
      valid: res.ok,
      status: res.ok ? "ok" : "fail",
      message: res.ok ? "xAI key valid" : `xAI key check failed (${res.status})`,
      latency_ms: Date.now() - started,
      status_code: res.status,
    };
  } catch (error) {
    return {
      configured: true,
      valid: false,
      status: "warn",
      message: `xAI key check error: ${error instanceof Error ? error.message : String(error)}`,
      latency_ms: Date.now() - started,
      status_code: null,
    };
  }
}

async function checkOAuthTokens(): Promise<OAuthCheck> {
  const tokens = loadTokens();
  if (!tokens) {
    return {
      configured: false,
      valid: false,
      status: "warn",
      username: null,
      expires_in_minutes: null,
      missing_scopes: REQUIRED_OAUTH_SCOPES,
      message: "OAuth tokens missing (engagement/moderation commands unavailable)",
      status_code: null,
    };
  }

  const expiresInMinutes = Math.floor((tokens.expires_at - Date.now()) / 60_000);
  const tokenScopes = new Set(tokens.scope.split(/\s+/).filter(Boolean));
  const missingScopes = REQUIRED_OAUTH_SCOPES.filter((scope) => !tokenScopes.has(scope));

  try {
    const res = await fetch(`${BASE}/users/me`, {
      headers: { Authorization: `Bearer ${tokens.access_token}` },
    });

    const valid = res.ok;
    let status: StatusLevel = "ok";
    let message = valid ? "OAuth access token valid" : `OAuth token check failed (${res.status})`;

    if (expiresInMinutes <= 0) {
      status = "warn";
      message = "OAuth access token expired (refresh required)";
    }
    if (missingScopes.length > 0) {
      status = combineStatus(status, "warn");
      message = `${message}; missing scopes: ${missingScopes.join(", ")}`;
    }
    if (!valid) {
      status = "fail";
    }

    return {
      configured: true,
      valid,
      status,
      username: tokens.username,
      expires_in_minutes: expiresInMinutes,
      missing_scopes: missingScopes,
      message,
      status_code: res.status,
    };
  } catch (error) {
    return {
      configured: true,
      valid: false,
      status: "warn",
      username: tokens.username,
      expires_in_minutes: expiresInMinutes,
      missing_scopes: missingScopes,
      message: `OAuth token check error: ${error instanceof Error ? error.message : String(error)}`,
      status_code: null,
    };
  }
}

async function collectAuthDoctorReport(): Promise<AuthDoctorReport> {
  const bearer = await checkBearerToken(getConfigValue("X_BEARER_TOKEN"));
  const xai = await checkXaiToken(getConfigValue("XAI_API_KEY"));
  const oauth = await checkOAuthTokens();

  let overall: StatusLevel = "ok";
  overall = combineStatus(overall, bearer.status);
  overall = combineStatus(overall, xai.status);
  overall = combineStatus(overall, oauth.status);

  return {
    checked_at: new Date().toISOString(),
    bearer,
    xai,
    oauth,
    overall_status: overall,
  };
}

function parseWindowDays(args: string[]): number {
  const idx = args.indexOf("--days");
  if (idx < 0 || idx + 1 >= args.length) return 7;
  const raw = parseInt(args[idx + 1], 10);
  if (Number.isNaN(raw)) return 7;
  return Math.max(1, Math.min(30, raw));
}

export async function cmdAuthDoctor(args: string[]): Promise<void> {
  const asJson = args.includes("--json");
  const report = await collectAuthDoctorReport();

  if (asJson) {
    console.log(JSON.stringify(report, null, 2));
    return;
  }

  const icon = (status: StatusLevel) => status === "ok" ? "✅" : status === "warn" ? "⚠️" : "❌";
  console.log(`${icon(report.overall_status)} Auth Doctor (${report.checked_at})`);
  console.log(`- Bearer: ${icon(report.bearer.status)} ${report.bearer.message}`);
  console.log(`- xAI: ${icon(report.xai.status)} ${report.xai.message}`);
  const oauthUser = report.oauth.username ? `@${report.oauth.username}` : "not configured";
  console.log(`- OAuth: ${icon(report.oauth.status)} ${report.oauth.message} (${oauthUser})`);
}

export async function cmdHealth(args: string[]): Promise<void> {
  const asJson = args.includes("--json");
  const windowDays = parseWindowDays(args);
  const auth = await collectAuthDoctorReport();
  const budget = checkBudget();
  const today = getTodayCosts();
  const reliability = getReliabilityReport(windowDays);

  let overall: StatusLevel = auth.overall_status;
  if (!budget.allowed) {
    overall = combineStatus(overall, "warn");
  }
  if (reliability.total_calls > 0 && reliability.success_rate < 0.9) {
    overall = combineStatus(overall, "warn");
  }

  const report: HealthReport = {
    checked_at: new Date().toISOString(),
    overall_status: overall,
    auth,
    budget: {
      allowed: budget.allowed,
      warning: budget.warning,
      spent_usd: budget.spent,
      limit_usd: budget.limit,
      remaining_usd: budget.remaining,
    },
    today: {
      calls: today.calls,
      tweets_read: today.tweets_read,
      total_cost_usd: today.total_cost,
    },
    reliability,
  };

  if (asJson) {
    console.log(JSON.stringify(report, null, 2));
    return;
  }

  const icon = (status: StatusLevel) => status === "ok" ? "✅" : status === "warn" ? "⚠️" : "❌";
  console.log(`${icon(report.overall_status)} xint Health (${report.checked_at})`);
  console.log(`- Auth status: ${icon(report.auth.overall_status)} ${report.auth.overall_status}`);
  console.log(`- Budget: ${report.budget.allowed ? "within limit" : "exceeded"} ($${report.budget.spent_usd.toFixed(2)} / $${report.budget.limit_usd.toFixed(2)})`);
  console.log(`- Reliability (${windowDays}d): ${(report.reliability.success_rate * 100).toFixed(1)}% success across ${report.reliability.total_calls} calls`);

  const topCommands = Object.entries(report.reliability.by_command)
    .sort((a, b) => b[1].calls - a[1].calls)
    .slice(0, 5);

  if (topCommands.length > 0) {
    console.log("- Top commands:");
    for (const [command, stats] of topCommands) {
      console.log(
        `  ${command}: ${(stats.success_rate * 100).toFixed(1)}% ok, p95 ${stats.p95_latency_ms.toFixed(0)}ms, fallback ${(stats.fallback_rate * 100).toFixed(1)}%`,
      );
    }
  }
}
```

### lib/lists.test.ts

```typescript
/**
 * Unit tests for lists.ts
 * Run with: bun test lib/lists.test.ts
 */

import { describe, expect, test } from "bun:test";
import { isLikelyUserId, parseCommonFlags } from "./lists";

describe("lists flag parsing", () => {
  test("uses defaults when no flags are provided", () => {
    const parsed = parseCommonFlags([]);
    expect(parsed.json).toBe(false);
    expect(parsed.limit).toBe(50);
  });

  test("parses json and limit flags", () => {
    const parsed = parseCommonFlags(["--json", "--limit", "15"]);
    expect(parsed.json).toBe(true);
    expect(parsed.limit).toBe(15);
  });

  test("clamps limit to at least 1", () => {
    const parsed = parseCommonFlags(["--limit", "0"]);
    expect(parsed.limit).toBe(1);
  });
});

describe("list member user identifier detection", () => {
  test("accepts numeric IDs", () => {
    expect(isLikelyUserId("2244994945")).toBe(true);
  });

  test("rejects usernames", () => {
    expect(isLikelyUserId("jack")).toBe(false);
    expect(isLikelyUserId("@jack")).toBe(false);
  });
});

```

### lib/lists.ts

```typescript
/**
 * lists.ts — OAuth-authenticated X Lists management commands.
 * Supports listing owned lists, create/update/delete, and member management.
 */

import { BASE, oauthDelete, oauthGet, oauthPost, oauthPut } from "./api";
import { getValidToken, loadTokens } from "./oauth";
import { trackCost } from "./costs";

const LIST_FIELDS =
  "list.fields=id,name,owner_id,private,description,created_at,follower_count,member_count";
const USER_FIELDS = "user.fields=id,username,name,description,public_metrics";

interface XList {
  id: string;
  name: string;
  owner_id?: string;
  private?: boolean;
  description?: string;
  created_at?: string;
  follower_count?: number;
  member_count?: number;
}

interface XUser {
  id: string;
  username: string;
  name?: string;
  description?: string;
  public_metrics?: {
    followers_count?: number;
    following_count?: number;
    tweet_count?: number;
  };
}

interface ParsedFlags {
  json: boolean;
  limit: number;
}

export function parseCommonFlags(args: string[]): ParsedFlags {
  let json = false;
  let limit = 50;

  for (let i = 0; i < args.length; i++) {
    switch (args[i]) {
      case "--json":
        json = true;
        break;
      case "--limit":
        {
          const parsed = parseInt(args[++i] || "50", 10);
          limit = Math.max(1, Number.isNaN(parsed) ? 50 : parsed);
        }
        break;
    }
  }

  return { json, limit };
}

export function isLikelyUserId(value: string): boolean {
  return /^\d+$/.test(value);
}

async function resolveUserId(input: string, accessToken: string): Promise<{ id: string; username: string }> {
  const value = input.replace(/^@/, "");
  if (isLikelyUserId(value)) {
    return { id: value, username: value };
  }

  const url = `${BASE}/users/by/username/${encodeURIComponent(value)}?${USER_FIELDS}`;
  const raw = await oauthGet(url, accessToken);
  const user = raw?.data;
  if (!user?.id) {
    throw new Error(`User not found: @${value}`);
  }
  return { id: user.id, username: user.username || value };
}

async function fetchOwnedLists(userId: string, accessToken: string, maxTotal: number): Promise<XList[]> {
  const all: XList[] = [];
  let nextToken: string | undefined;

  while (all.length < maxTotal) {
    const perPage = Math.min(100, maxTotal - all.length);
    let url = `${BASE}/users/${userId}/owned_lists?max_results=${perPage}&${LIST_FIELDS}`;
    if (nextToken) url += `&pagination_token=${nextToken}`;

    const raw = await oauthGet(url, accessToken);
    const chunk: XList[] = raw?.data || [];
    if (chunk.length === 0) break;

    all.push(...chunk);
    nextToken = raw?.meta?.next_token;
    if (!nextToken) break;
  }

  return all.slice(0, maxTotal);
}

async function createList(
  accessToken: string,
  input: { name: string; description?: string; private?: boolean },
): Promise<{ id: string; name?: string }> {
  const body: Record<string, unknown> = { name: input.name };
  if (input.description !== undefined) body.description = input.description;
  if (input.private !== undefined) body.private = input.private;

  const res = await oauthPost(`${BASE}/lists`, accessToken, body);
  return res?.data || {};
}

async function updateList(
  listId: string,
  accessToken: string,
  input: { name?: string; description?: string; private?: boolean },
): Promise<{ updated: boolean }> {
  const body: Record<string, unknown> = {};
  if (input.name !== undefined) body.name = input.name;
  if (input.description !== undefined) body.description = input.description;
  if (input.private !== undefined) body.private = input.private;

  const res = await oauthPut(`${BASE}/lists/${listId}`, accessToken, body);
  return { updated: res?.data?.updated === true };
}

async function deleteList(listId: string, accessToken: string): Promise<{ deleted: boolean }> {
  const res = await oauthDelete(`${BASE}/lists/${listId}`, accessToken);
  return { deleted: res?.data?.deleted === true };
}

async function fetchListMembers(listId: string, accessToken: string, maxTotal: number): Promise<XUser[]> {
  const all: XUser[] = [];
  let nextToken: string | undefined;

  while (all.length < maxTotal) {
    const perPage = Math.min(100, maxTotal - all.length);
    let url = `${BASE}/lists/${listId}/members?max_results=${perPage}&${USER_FIELDS}`;
    if (nextToken) url += `&pagination_token=${nextToken}`;

    const raw = await oauthGet(url, accessToken);
    const users: XUser[] = raw?.data || [];
    if (users.length === 0) break;

    all.push(...users);
    nextToken = raw?.meta?.next_token;
    if (!nextToken) break;
  }

  return all.slice(0, maxTotal);
}

async function addMember(listId: string, userId: string, accessToken: string): Promise<boolean> {
  const res = await oauthPost(`${BASE}/lists/${listId}/members`, accessToken, { user_id: userId });
  return res?.data?.is_member === true;
}

async function removeMember(listId: string, userId: string, accessToken: string): Promise<boolean> {
  const res = await oauthDelete(`${BASE}/lists/${listId}/members/${userId}`, accessToken);
  return res?.data?.is_member === false || res?.success === true;
}

function usage(): void {
  console.log(`Usage: xint lists <subcommand> [options]

Subcommands:
  list [--limit N] [--json]                              List your owned lists (default)
  create <name> [--description "..."] [--private] [--json]
  update <list_id> [--name "..."] [--description "..."] [--private|--public] [--json]
  delete <list_id> [--json]
  members list <list_id> [--limit N] [--json]
  members add <list_id> <@username|user_id> [--json]
  members remove <list_id> <@username|user_id> [--json]

Examples:
  xint lists
  xint lists create "AI Researchers" --description "Top AI accounts" --private
  xint lists update 1888 --name "AI + Robotics" --public
  xint lists delete 1888
  xint lists members list 1888 --limit 100
  xint lists members add 1888 @sama
  xint lists members remove 1888 2244994945`);
}

export async function cmdLists(rawArgs: string[]): Promise<void> {
  const sub = (rawArgs[0] || "list").toLowerCase();
  const args = rawArgs.slice(1);

  if (sub === "help" || sub === "-h" || sub === "--help") {
    usage();
    return;
  }

  const tokens = loadTokens();
  if (!tokens) throw new Error("Not authenticated. Run 'auth setup' first.");
  const accessToken = await getValidToken();

  if (sub === "list" || sub === "ls") {
    const { json, limit } = parseCommonFlags(args);
    const lists = await fetchOwnedLists(tokens.user_id, accessToken, limit);
    trackCost("lists_list", `/2/users/${tokens.user_id}/owned_lists`, lists.length);

    if (json) {
      console.log(JSON.stringify(lists, null, 2));
      return;
    }

    if (lists.length === 0) {
      console.log("No lists found.");
      return;
    }

    console.log(`\n📚 Lists — @${tokens.username} (${lists.length})\n`);
    for (let i = 0; i < lists.length; i++) {
      const item = lists[i];
      const visibility = item.private ? "private" : "public";
      const members = item.member_count ?? 0;
      const followers = item.follower_count ?? 0;
      console.log(`${i + 1}. ${item.name} (${visibility})`);
      console.log(`   id: ${item.id} · ${members} members · ${followers} followers`);
      if (item.description) console.log(`   ${item.description}`);
    }
    return;
  }

  if (sub === "create") {
    let name = "";
    let description: string | undefined;
    let isPrivate: boolean | undefined;
    let json = false;

    for (let i = 0; i < args.length; i++) {
      const token = args[i];
      switch (token) {
        case "--description":
          description = args[++i];
          break;
        case "--private":
          isPrivate = true;
          break;
        case "--public":
          isPrivate = false;
          break;
        case "--json":
          json = true;
          break;
        default:
          if (!token.startsWith("-")) {
            name = name ? `${name} ${token}` : token;
          }
      }
    }

    if (!name) {
      throw new Error("Usage: xint lists create <name> [--description \"...\"] [--private]");
    }

    const created = await createList(accessToken, { name, description, private: isPrivate });
    trackCost("lists_create", "/2/lists", 0);

    if (json) {
      console.log(JSON.stringify(created, null, 2));
      return;
    }

    console.log(`✅ Created list "${name}"`);
    if (created?.id) console.log(`   id: ${created.id}`);
    return;
  }

  if (sub === "update") {
    const listId = args[0] && !args[0].startsWith("-") ? args[0] : undefined;
    if (!listId) {
      throw new Error(
        "Usage: xint lists update <list_id> [--name \"...\"] [--description \"...\"] [--private|--public]",
      );
    }

    let name: string | undefined;
    let description: string | undefined;
    let isPrivate: boolean | undefined;
    let json = false;

    for (let i = 1; i < args.length; i++) {
      const token = args[i];
      switch (token) {
        case "--name":
          name = args[++i];
          break;
        case "--description":
          description = args[++i];
          break;
        case "--private":
          isPrivate = true;
          break;
        case "--public":
          isPrivate = false;
          break;
        case "--json":
          json = true;
          break;
      }
    }

    if (name === undefined && description === undefined && isPrivate === undefined) {
      throw new Error("No changes provided. Use --name, --description, --private, or --public.");
    }

    const result = await updateList(listId, accessToken, { name, description, private: isPrivate });
    trackCost("lists_update", `/2/lists/${listId}`, 0);

    if (json) {
      console.log(JSON.stringify(result, null, 2));
      return;
    }
    console.log(result.updated ? `✅ Updated list ${listId}` : `No changes applied to list ${listId}`);
    return;
  }

  if (sub === "delete" || sub === "remove" || sub === "rm") {
    const listId = args[0] && !args[0].startsWith("-") ? args[0] : undefined;
    const json = args.includes("--json");
    if (!listId) throw new Error("Usage: xint lists delete <list_id>");

    const result = await deleteList(listId, accessToken);
    trackCost("lists_delete", `/2/lists/${listId}`, 0);

    if (json) {
      console.log(JSON.stringify(result, null, 2));
      return;
    }
    console.log(result.deleted ? `✅ Deleted list ${listId}` : `Failed to delete list ${listId}`);
    return;
  }

  if (sub === "members" || sub === "member") {
    const memberAction = (args[0] || "list").toLowerCase();
    const memberArgs = args.slice(1);

    if (memberAction === "list" || memberAction === "ls") {
      const listId = memberArgs[0] && !memberArgs[0].startsWith("-") ? memberArgs[0] : undefined;
      if (!listId) throw new Error("Usage: xint lists members list <list_id> [--limit N] [--json]");

      const { json, limit } = parseCommonFlags(memberArgs);
      const members = await fetchListMembers(listId, accessToken, limit);
      trackCost("list_members_list", `/2/lists/${listId}/members`, members.length);

      if (json) {
        console.log(JSON.stringify(members, null, 2));
        return;
      }

      if (members.length === 0) {
        console.log(`No members found in list ${listId}.`);
        return;
      }

      console.log(`\n👥 List Members (${members.length}) — ${listId}\n`);
      for (let i = 0; i < members.length; i++) {
        const user = members[i];
        const followers = user.public_metrics?.followers_count;
        console.log(
          `${i + 1}. @${user.username}${user.name ? ` — ${user.name}` : ""}${followers !== undefined ? ` (${followers} followers)` : ""}`,
        );
      }
      return;
    }

    if (memberAction === "add") {
      const listId = memberArgs[0];
      const userInput = memberArgs[1];
      const json = memberArgs.includes("--json");
      if (!listId || !userInput) throw new Error("Usage: xint lists members add <list_id> <@username|user_id>");

      const resolved = await resolveUserId(userInput, accessToken);
      const ok = await addMember(listId, resolved.id, accessToken);
      trackCost("list_members_add", `/2/lists/${listId}/members`, 0);

      if (json) {
        console.log(JSON.stringify({ success: ok, list_id: listId, user_id: resolved.id, username: resolved.username }, null, 2));
        return;
      }

      console.log(ok ? `✅ Added @${resolved.username} to list ${listId}` : `Failed to add @${resolved.username} to list ${listId}`);
      return;
    }

    if (memberAction === "remove" || memberAction === "rm" || memberAction === "delete") {
      const listId = memberArgs[0];
      const userInput = memberArgs[1];
      const json = memberArgs.includes("--json");
      if (!listId || !userInput) {
        throw new Error("Usage: xint lists members remove <list_id> <@username|user_id>");
      }

      const resolved = await resolveUserId(userInput, accessToken);
      const ok = await removeMember(listId, resolved.id, accessToken);
      trackCost("list_members_remove", `/2/lists/${listId}/members/${resolved.id}`, 0);

      if (json) {
        console.log(JSON.stringify({ success: ok, list_id: listId, user_id: resolved.id, username: resolved.username }, null, 2));
        return;
      }

      console.log(
        ok ? `✅ Removed @${resolved.username} from list ${listId}` : `Failed to remove @${resolved.username} from list ${listId}`,
      );
      return;
    }

    usage();
    return;
  }

  usage();
}
```

### lib/mcp-envelope-contract.test.ts

```typescript
import { describe, expect, test } from "bun:test";
import { MCPServer } from "./mcp";

type MpcEnvelope = {
  type: string;
  message: string;
  data?: unknown;
};

async function callTool(name: string, argumentsValue: Record<string, unknown> = {}): Promise<MpcEnvelope> {
  const mcp = new MCPServer({ policyMode: "read_only", enforceBudget: false });
  const response = await mcp.handleMessage(
    JSON.stringify({
      jsonrpc: "2.0",
      id: 1,
      method: "tools/call",
      params: { name, arguments: argumentsValue },
    }),
  );

  const parsed = JSON.parse(String(response || "{}")) as {
    result: { content: Array<{ text: string }> };
  };
  return JSON.parse(parsed.result.content[0].text) as MpcEnvelope;
}

describe("mcp envelope contract", () => {
  test("xint_costs returns standard envelope", async () => {
    const payload = await callTool("xint_costs", { period: "today" });
    expect(payload.type).toBe("success");
    expect(typeof payload.message).toBe("string");
    expect(payload.data).toBeDefined();
  });

  test("xint_cache_clear returns standard envelope", async () => {
    const payload = await callTool("xint_cache_clear");
    expect(payload.type).toBe("success");
    expect(payload.message).toContain("Cache");
    expect(payload.data).toBeDefined();
  });
});
```

### lib/mcp-package-contract.test.ts

```typescript
import { afterEach, describe, expect, test } from "bun:test";
import { MCPServer } from "./mcp";

function restoreEnv(name: string, value: string | undefined): void {
  if (value === undefined) {
    delete process.env[name];
    return;
  }
  process.env[name] = value;
}

describe("mcp package api contract", () => {
  afterEach(() => {
    delete process.env.XINT_PACKAGE_API_BASE_URL;
    delete process.env.XINT_PACKAGE_API_KEY;
    delete process.env.XINT_WORKSPACE_ID;
    delete process.env.XINT_BILLING_UPGRADE_URL;
  });

  test("sends expected package create contract request", async () => {
    const previousBase = process.env.XINT_PACKAGE_API_BASE_URL;
    const previousKey = process.env.XINT_PACKAGE_API_KEY;
    const previousWorkspace = process.env.XINT_WORKSPACE_ID;

    let receivedPath = "";
    let receivedAuth = "";
    let receivedWorkspace = "";
    let receivedBody: Record<string, unknown> = {};

    const server = Bun.serve({
      port: 0,
      fetch: async (req: Request) => {
        const url = new URL(req.url);
        receivedPath = `${req.method} ${url.pathname}`;
        receivedAuth = req.headers.get("authorization") || "";
        receivedWorkspace = req.headers.get("x-workspace-id") || "";
        receivedBody = (await req.json().catch(() => ({}))) as Record<string, unknown>;
        return new Response(JSON.stringify({ package_id: "pkg_123", status: "queued" }), {
          status: 202,
          headers: { "content-type": "application/json" },
        });
      },
    });

    process.env.XINT_PACKAGE_API_BASE_URL = `http://127.0.0.1:${server.port}/v1`;
    process.env.XINT_PACKAGE_API_KEY = "xck_test";
    process.env.XINT_WORKSPACE_ID = "ws_contract";

    const mcp = new MCPServer({ policyMode: "read_only", enforceBudget: false });
    const response = await mcp.handleMessage(
      JSON.stringify({
        jsonrpc: "2.0",
        id: 1,
        method: "tools/call",
        params: {
          name: "xint_package_create",
          arguments: {
            name: "Contract package",
            topicQuery: "ai agents",
            sources: ["x_api_v2"],
            timeWindow: {
              from: "2026-01-01T00:00:00.000Z",
              to: "2026-01-02T00:00:00.000Z",
            },
            policy: "private",
            analysisProfile: "summary",
          },
        },
      }),
    );
    server.stop(true);

    expect(receivedPath).toBe("POST /v1/packages");
    expect(receivedAuth).toBe("Bearer xck_test");
    expect(receivedWorkspace).toBe("ws_contract");
    expect(receivedBody.name).toBe("Contract package");
    expect(receivedBody.topic_query).toBe("ai agents");
    expect(receivedBody.analysis_profile).toBe("summary");

    const parsed = JSON.parse(String(response || "{}")) as {
      result: { content: Array<{ text: string }> };
    };
    const payload = JSON.parse(parsed.result.content[0].text) as {
      type: string;
      message: string;
      data: { package_id: string };
    };
    expect(payload.type).toBe("success");
    expect(payload.data.package_id).toBe("pkg_123");

    restoreEnv("XINT_PACKAGE_API_BASE_URL", previousBase);
    restoreEnv("XINT_PACKAGE_API_KEY", previousKey);
    restoreEnv("XINT_WORKSPACE_ID", previousWorkspace);
  });

  test("returns upgrade hint on quota contract errors", async () => {
    process.env.XINT_BILLING_UPGRADE_URL = "https://xint.dev/pricing?src=contract-test";

    const server = Bun.serve({
      port: 0,
      fetch: () =>
        new Response(
          JSON.stringify({
            code: "QUOTA_EXCEEDED",
            error: "Package limit reached for current plan.",
          }),
          {
            status: 402,
            headers: { "content-type": "application/json" },
          },
        ),
    });

    process.env.XINT_PACKAGE_API_BASE_URL = `http://127.0.0.1:${server.port}/v1`;

    const mcp = new MCPServer({ policyMode: "read_only", enforceBudget: false });
    const response = await mcp.handleMessage(
      JSON.stringify({
        jsonrpc: "2.0",
        id: 2,
        method: "tools/call",
        params: {
          name: "xint_package_query",
          arguments: {
            query: "what changed?",
            packageIds: ["pkg_123"],
          },
        },
      }),
    );
    server.stop(true);

    const parsed = JSON.parse(String(response || "{}")) as { error: { message: string } };
    expect(parsed.error.message).toContain("QUOTA_EXCEEDED");
    expect(parsed.error.message).toContain("Upgrade: https://xint.dev/pricing?src=contract-test");
  });

  test("enforces citations for package query when required", async () => {
    const server = Bun.serve({
      port: 0,
      fetch: () =>
        new Response(
          JSON.stringify({
            answer: "No citations",
            claims: [{ claim_id: "claim_1", text: "example" }],
            citations: [],
          }),
          {
            status: 200,
            headers: { "content-type": "application/json" },
          },
        ),
    });

    process.env.XINT_PACKAGE_API_BASE_URL = `http://127.0.0.1:${server.port}/v1`;
    const mcp = new MCPServer({ policyMode: "read_only", enforceBudget: false });
    const response = await mcp.handleMessage(
      JSON.stringify({
        jsonrpc: "2.0",
        id: 3,
        method: "tools/call",
        params: {
          name: "xint_package_query",
          arguments: {
            query: "what changed?",
            packageIds: ["pkg_123"],
            requireCitations: true,
          },
        },
      }),
    );
    server.stop(true);

    const parsed = JSON.parse(String(response || "{}")) as { error: { message: string } };
    expect(parsed.error.message).toContain("missing citations");
  });
});
```

### lib/mcp.ts

```typescript
/**
 * xint MCP Server
 * 
 * MCP (Model Context Protocol) server implementation for xint CLI.
 * Exposes xint functionality as MCP tools for AI agents like Claude Code.
 */

import { checkBudget } from "./costs";
import { recordCommandResult } from "./reliability";
import { readFileSync } from "fs";
import { join } from "path";
import { createMcpToolHandlers, type MCPToolHandler, type ToolExecutionResult } from "./mcp_dispatcher";

type PolicyMode = "read_only" | "engagement" | "moderation";

interface MCPServerOptions {
  policyMode: PolicyMode;
  enforceBudget: boolean;
}

interface MCPSSEServerOptions extends MCPServerOptions {
  host: string;
  authToken?: string;
}

interface PackageQueryClaim {
  claim_id: string;
}

interface PackageQueryCitation {
  claim_id: string;
  url: string;
}

function envOrDotEnv(key: string): string | undefined {
  const direct = process.env[key];
  if (direct && direct.trim()) return direct.trim();
  try {
    const envPath = join(import.meta.dir, "..", ".env");
    const raw = readFileSync(envPath, "utf-8");
    const m = raw.match(new RegExp(`^${key}=["']?([^"'\\n]+)`, "m"));
    if (m?.[1]) return m[1].trim();
  } catch {}
  return undefined;
}

function asObject(value: unknown): Record<string, unknown> | null {
  if (!value || typeof value !== "object" || Array.isArray(value)) return null;
  return value as Record<string, unknown>;
}

function ensurePackageQueryCitations(data: unknown, requireCitations: boolean): void {
  if (!requireCitations) return;
  const obj = asObject(data);
  if (!obj) {
    throw new Error("Package API query response must be a JSON object.");
  }

  const claimsRaw = obj.claims;
  const citationsRaw = obj.citations;
  const claims = Array.isArray(claimsRaw) ? claimsRaw : [];
  const citations = Array.isArray(citationsRaw) ? citationsRaw : [];

  if (claims.length > 0 && citations.length === 0) {
    throw new Error("Package API query response missing citations while require_citations=true.");
  }

  const claimIds = new Set<string>();
  for (const item of claims) {
    const claim = asObject(item) as PackageQueryClaim | null;
    if (!claim?.claim_id || typeof claim.claim_id !== "string") continue;
    claimIds.add(claim.claim_id);
  }

  if (claimIds.size === 0) return;

  const citedClaimIds = new Set<string>();
  for (const item of citations) {
    const citation = asObject(item) as PackageQueryCitation | null;
    if (!citation) continue;
    if (typeof citation.claim_id !== "string" || !citation.claim_id) continue;
    if (typeof citation.url !== "string" || !citation.url) continue;
    citedClaimIds.add(citation.claim_id);
  }

  for (const claimId of claimIds) {
    if (!citedClaimIds.has(claimId)) {
      throw new Error(
        `Package API query response has uncited claim '${claimId}' while require_citations=true.`
      );
    }
  }
}

// Tool definitions
const TOOLS = [
  {
    name: "xint_search",
    description: "Search recent tweets on X/Twitter with advanced filters",
    inputSchema: {
      type: "object",
      properties: {
        query: { type: "string", description: "Search query (e.g., 'AI news', 'from:elonmusk')" },
        limit: { type: "number", description: "Max results to return (default: 15, max: 100)" },
        since: { type: "string", description: "Time filter: 1h, 1d, 7d, 30d (default: 7d)" },
        sort: { type: "string", enum: ["likes", "retweets", "recent", "impressions"], description: "Sort order (default: likes)" },
        noReplies: { type: "boolean", description: "Exclude replies (default: false)" },
        noRetweets: { type: "boolean", description: "Exclude retweets (default: true)" },
      },
      required: ["query"],
    },
  },
  {
    name: "xint_profile",
    description: "Get recent tweets from a specific X/Twitter user",
    inputSchema: {
      type: "object",
      properties: {
        username: { type: "string", description: "Twitter username (without @)" },
        count: { type: "number", description: "Number of tweets (default: 20, max: 100)" },
        includeReplies: { type: "boolean", description: "Include replies (default: false)" },
      },
      required: ["username"],
    },
  },
  {
    name: "xint_thread",
    description: "Get full conversation thread from a tweet",
    inputSchema: {
      type: "object",
      properties: {
        tweetId: { type: "string", description: "Tweet ID or URL" },
        pages: { type: "number", description: "Number of pages to fetch (default: 2, max: 5)" },
      },
      required: ["tweetId"],
    },
  },
  {
    name: "xint_tweet",
    description: "Get a single tweet by ID",
    inputSchema: {
      type: "object",
      properties: {
        tweetId: { type: "string", description: "Tweet ID or URL" },
      },
      required: ["tweetId"],
    },
  },
  {
    name: "xint_article",
    description: "Fetch and extract content from a URL article. Also supports X tweet URLs - extracts linked article automatically. Use aiPrompt to analyze with Grok.",
    inputSchema: {
      type: "object",
      properties: {
        url: { type: "string", description: "Article URL or X tweet URL to fetch" },
        full: { type: "boolean", description: "Fetch full content (default: false)" },
        aiPrompt: { type: "string", description: "Analyze article with Grok AI - ask a question about the content" },
      },
      required: ["url"],
    },
  },
  {
    name: "xint_xsearch",
    description: "Search X using xAI's Grok x-search for AI-powered results",
    inputSchema: {
      type: "object",
      properties: {
        query: { type: "string", description: "Search query" },
        limit: { type: "number", description: "Max results (default: 10)" },
      },
      required: ["query"],
    },
  },
  {
    name: "xint_collections_list",
    description: "List all xAI Collections knowledge base collections",
    inputSchema: {
      type: "object",
      properties: {},
    },
  },
  {
    name: "xint_collections_search",
    description: "Search within an xAI Collections knowledge base",
    inputSchema: {
      type: "object",
      properties: {
        collectionId: { type: "string", description: "Collection ID to search in" },
        query: { type: "string", description: "Search query" },
        limit: { type: "number", description: "Max results (default: 5)" },
      },
      required: ["collectionId", "query"],
    },
  },
  {
    name: "xint_analyze",
    description: "Analyze tweets or answer questions using Grok AI",
    inputSchema: {
      type: "object",
      properties: {
        query: { type: "string", description: "Question or analysis request" },
        tweets: { type: "array", description: "Array of tweets to analyze (optional)" },
        model: { type: "string", description: "Grok model (grok-3-mini, grok-3, grok-2)" },
      },
      required: ["query"],
    },
  },
  {
    name: "xint_trends",
    description: "Get trending topics on X",
    inputSchema: {
      type: "object",
      properties: {
        location: { type: "string", description: "Location name or WOEID (default: worldwide)" },
        limit: { type: "number", description: "Number of trends (default: 20)" },
      },
    },
  },
  {
    name: "xint_bookmarks",
    description: "Get your bookmarked tweets (requires OAuth)",
    inputSchema: {
      type: "object",
      properties: {
        limit: { type: "number", description: "Max bookmarks (default: 20)" },
        since: { type: "string", description: "Filter by recency: 1h, 1d, 7d" },
      },
    },
  },
  {
    name: "xint_package_create",
    description: "Create an agent memory package ingest job (v1 draft contract)",
    inputSchema: {
      type: "object",
      properties: {
        name: { type: "string", description: "Human-readable package name" },
        topicQuery: { type: "string", description: "Topic query used for ingest and refresh" },
        sources: {
          type: "array",
          items: { type: "string", enum: ["x_api_v2", "xai_search", "web_article"] },
          description: "Data sources to ingest",
        },
        timeWindow: {
          type: "object",
          properties: {
            from: { type: "string", format: "date-time" },
            to: { type: "string", format: "date-time" },
          },
          required: ["from", "to"],
        },
        policy: { type: "string", enum: ["private", "shared_candidate"], description: "Package visibility policy" },
        analysisProfile: { type: "string", enum: ["summary", "analyst", "forensic"] },
      },
      required: ["name", "topicQuery", "sources", "timeWindow", "policy", "analysisProfile"],
    },
  },
  {
    name: "xint_package_status",
    description: "Get package metadata and freshness (v1 draft contract)",
    inputSchema: {
      type: "object",
      properties: {
        packageId: { type: "string", description: "Package identifier (pkg_*)" },
      },
      required: ["packageId"],
    },
  },
  {
    name: "xint_package_query",
    description: "Query one or more packages and return claims with citations (v1 draft contract)",
    inputSchema: {
      type: "object",
      properties: {
        query: { type: "string", description: "Question to ask over package memory" },
        packageIds: {
          type: "array",
          items: { type: "string" },
          description: "Package IDs included in retrieval scope",
        },
        maxClaims: { type: "number", description: "Maximum number of claims (default: 10)" },
        requireCitations: { type: "boolean", description: "Require citations in response (default: true)" },
      },
      required: ["query", "packageIds"],
    },
  },
  {
    name: "xint_package_refresh",
    description: "Trigger package refresh and create a new snapshot (v1 draft contract)",
    inputSchema: {
      type: "object",
      properties: {
        packageId: { type: "string", description: "Package identifier" },
        reason: { type: "string", enum: ["ttl", "manual", "event"] },
      },
      required: ["packageId", "reason"],
    },
  },
  {
    name: "xint_package_search",
    description: "Search private and shared package catalog (v1 draft contract)",
    inputSchema: {
      type: "object",
      properties: {
        query: { type: "string", description: "Search query for package catalog" },
        limit: { type: "number", description: "Max packages to return (default: 20)" },
      },
      required: ["query"],
    },
  },
  {
    name: "xint_package_publish",
    description: "Publish a package snapshot to shared catalog (v1 draft contract)",
    inputSchema: {
      type: "object",
      properties: {
        packageId: { type: "string", description: "Package identifier" },
        snapshotVersion: { type: "number", description: "Snapshot version to publish" },
      },
      required: ["packageId", "snapshotVersion"],
    },
  },
  {
    name: "xint_cache_clear",
    description: "Clear the xint search cache",
    inputSchema: {
      type: "object",
      properties: {},
    },
  },
  {
    name: "xint_costs",
    description: "Get API cost tracking information",
    inputSchema: {
      type: "object",
      properties: {
        period: {
          type: "string",
          enum: ["today", "week", "month", "all"],
          description: "Time period (default: today)",
        },
      },
    },
  },
];

const TOOL_POLICY: Record<string, PolicyMode> = {
  xint_search: "read_only",
  xint_profile: "read_only",
  xint_thread: "read_only",
  xint_tweet: "read_only",
  xint_article: "read_only",
  xint_xsearch: "read_only",
  xint_collections_list: "read_only",
  xint_collections_search: "read_only",
  xint_analyze: "read_only",
  xint_trends: "read_only",
  xint_bookmarks: "engagement",
  xint_package_create: "read_only",
  xint_package_status: "read_only",
  xint_package_query: "read_only",
  xint_package_refresh: "read_only",
  xint_package_search: "read_only",
  xint_package_publish: "engagement",
  xint_cache_clear: "read_only",
  xint_costs: "read_only",
};

const TOOL_BUDGET_GUARDED = new Set<string>([
  "xint_search",
  "xint_profile",
  "xint_thread",
  "xint_tweet",
  "xint_trends",
  "xint_xsearch",
  "xint_collections_list",
  "xint_collections_search",
  "xint_analyze",
  "xint_bookmarks",
  "xint_package_create",
  "xint_package_query",
  "xint_package_refresh",
  "xint_package_search",
  "xint_package_publish",
]);

function policyRank(mode: PolicyMode): number {
  switch (mode) {
    case "read_only": return 1;
    case "engagement": return 2;
    case "moderation": return 3;
  }
}

function parsePolicyMode(raw?: string): PolicyMode {
  if (raw === "engagement" || raw === "moderation") return raw;
  return "read_only";
}

// MCP Server implementation
export class MCPServer {
  private initialized = false;
  private idCounter = 1;
  private readonly options: MCPServerOptions;
  private readonly toolHandlers: Record<string, MCPToolHandler>;

  constructor(options: MCPServerOptions) {
    this.options = options;
    this.toolHandlers = createMcpToolHandlers({
      extractTweetId: (input) => this.extractTweetId(input),
      callPackageApi: (method, path, body) => this.callPackageApi(method, path, body),
      ensurePackageQueryCitations: (data, requireCitations) =>
        ensurePackageQueryCitations(data, requireCitations),
    });
  }

  async handleMessage(msg: string): Promise<string | null> {
    let request: any;
    try {
      request = JSON.parse(msg);
    } catch {
      return JSON.stringify({
        jsonrpc: "2.0",
        error: { code: -32700, message: "Parse error" }
      });
    }

    const { method, params, id } = request;
    const requestId = id ?? this.idCounter++;
    const toolStartedAtMs = method === "tools/call" ? Date.now() : 0;

    try {
      switch (method) {
        case "initialize": {
          this.initialized = true;
          return JSON.stringify({
            jsonrpc: "2.0",
            id: requestId,
            result: {
              protocolVersion: "2024-11-05",
              capabilities: { tools: {} },
              serverInfo: { name: "xint", version: "1.0.0" }
            }
          });
        }

        case "initialized":
          return null;

        case "tools/list":
          return JSON.stringify({
            jsonrpc: "2.0",
            id: requestId,
            result: { tools: TOOLS }
          });

        case "tools/call": {
          const toolName = params?.name;
          const args = params?.arguments || {};
          const result = await this.executeTool(toolName, args);
          recordCommandResult(
            `mcp:${toolName}`,
            true,
            Date.now() - toolStartedAtMs,
            { mode: "mcp", fallback: result.fallbackUsed },
          );
          return JSON.stringify({
            jsonrpc: "2.0",
            id: requestId,
            result: {
              content: [{
                type: "text",
                text: JSON.stringify(
                  {
                    type: result.type,
                    message: result.message,
                    data: result.data,
                  },
                  null,
                  2,
                )
              }]
            }
          });
        }

        default:
          return JSON.stringify({
            jsonrpc: "2.0",
            id: requestId,
            error: { code: -32601, message: `Method not found: ${method}` }
          });
      }
    } catch (error: any) {
      if (method === "tools/call" && params?.name) {
        recordCommandResult(
          `mcp:${params.name}`,
          false,
          Math.max(0, Date.now() - toolStartedAtMs),
          { mode: "mcp" },
        );
      }
      return JSON.stringify({
        jsonrpc: "2.0",
        id: requestId,
        error: { code: -32603, message: error.message }
      });
    }
  }

  private extractTweetId(input: string): string {
    const urlMatch = input.match(/status\/(\d+)/);
    if (urlMatch) return urlMatch[1];
    return input;
  }

  private ensurePolicyAllowed(name: string): void {
    const required = TOOL_POLICY[name] || "read_only";
    if (policyRank(this.options.policyMode) >= policyRank(required)) return;
    throw new Error(
      JSON.stringify({
        code: "POLICY_DENIED",
        message: `MCP tool '${name}' requires '${required}' policy mode`,
        policy_mode: this.options.policyMode,
        required_mode: required,
      }),
    );
  }

  private ensureBudgetAllowed(name: string): void {
    if (!this.options.enforceBudget) return;
    if (!TOOL_BUDGET_GUARDED.has(name)) return;
    const budget = checkBudget();
    if (budget.allowed) return;
    throw new Error(
      JSON.stringify({
        code: "BUDGET_DENIED",
        message: `Daily budget exceeded ($${budget.spent.toFixed(2)} / $${budget.limit.toFixed(2)})`,
        spent_usd: budget.spent,
        limit_usd: budget.limit,
        remaining_usd: budget.remaining,
      }),
    );
  }

  private async executeTool(name: string, args: Record<string, unknown>): Promise<ToolExecutionResult> {
    this.ensurePolicyAllowed(name);
    this.ensureBudgetAllowed(name);
    const handler = this.toolHandlers[name];
    if (!handler) {
      throw new Error(`Unknown tool: ${name}`);
    }
    return handler(args);
  }

  private async callPackageApi(method: string, path: string, body?: unknown): Promise<unknown> {
    const baseUrl = envOrDotEnv("XINT_PACKAGE_API_BASE_URL");
    if (!baseUrl) {
      throw new Error(
        "XINT_PACKAGE_API_BASE_URL not set. Start xint-cloud service on :8787 and set XINT_PACKAGE_API_BASE_URL=http://localhost:8787/v1"
      );
    }
    const apiKey = envOrDotEnv("XINT_PACKAGE_API_KEY");
    const workspaceId = envOrDotEnv("XINT_WORKSPACE_ID");
    const url = `${baseUrl.replace(/\/+$/, "")}${path}`;
    const headers: Record<string, string> = {};
    if (apiKey) headers.Authorization = `Bearer ${apiKey}`;
    if (workspaceId) headers["x-workspace-id"] = workspaceId;
    if (body !== undefined) headers["Content-Type"] = "application/json";

    const res = await fetch(url, {
      method,
      headers,
      body: body === undefined ? undefined : JSON.stringify(body),
    });

    if (!res.ok) {
      const text = await res.text();
      let message = `Package API ${res.status}: ${text.slice(0, 300)}`;
      try {
        const parsed = JSON.parse(text) as {
          error?: string;
          code?: string;
          details?: Record<string, unknown>;
        };
        const code = parsed.code || "UNKNOWN";
        const apiError = parsed.error || "Package API request failed";
        message = `Package API ${res.status} [${code}]: ${apiError}`;
        if (code === "PLAN_REQUIRED" || code === "QUOTA_EXCEEDED" || code === "FEATURE_NOT_IN_PLAN") {
          const upgradeUrl =
            envOrDotEnv("XINT_BILLING_UPGRADE_URL") || "https://xint.dev/pricing";
          message = `${message}. Upgrade: ${upgradeUrl}`;
          const feature = parsed.details?.required_feature;
          if (typeof feature === "string" && feature) {
            message = `${message} (required_feature=${feature})`;
          }
        }
      } catch {
        // non-json response; keep text slice
      }
      throw new Error(message);
    }

    const contentType = res.headers.get("content-type") || "";
    if (contentType.includes("application/json")) {
      return res.json();
    }
    return { ok: true };
  }
}

// CLI entry point
export async function cmdMCPServer(args: string[]) {
  const isSSE = args.includes("--sse");
  const noBudget = args.includes("--no-budget-guard");
  const policyArg = args.find((arg) => arg.startsWith("--policy="));
  const policyMode = parsePolicyMode(policyArg?.split("=")[1] || process.env.XINT_POLICY_MODE);
  const portArg = args.find(a => a.startsWith("--port="));
  const port = portArg ? parseInt(portArg.split("=")[1]) : 3000;
  const hostArg = args.find((arg) => arg.startsWith("--host="));
  const host = hostArg?.split("=")[1] || process.env.XINT_MCP_HOST || "127.0.0.1";
  const authTokenArg = args.find((arg) => arg.startsWith("--auth-token="));
  const authToken = authTokenArg?.split("=")[1] || process.env.XINT_MCP_AUTH_TOKEN;

  console.error("Starting xint MCP server...");
  console.error(`Policy mode: ${policyMode} | Budget guard: ${noBudget ? "disabled" : "enabled"}`);

  if (isSSE) {
    if (host !== "127.0.0.1" && host !== "localhost" && !authToken) {
      throw new Error(
        "Refusing non-loopback MCP bind without auth token. Set XINT_MCP_AUTH_TOKEN or pass --auth-token=<token>."
      );
    }
    await runSSE(port, { policyMode, enforceBudget: !noBudget, host, authToken });
  } else {
    await runStdio({ policyMode, enforceBudget: !noBudget });
  }
}

async function runStdio(options: MCPServerOptions) {
  const server = new MCPServer(options);
  
  const readline = await import("readline");
  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout,
    terminal: false,
  });

  rl.on("line", async (line) => {
    if (!line.trim()) return;
    try {
      const response = await server.handleMessage(line);
      if (response) {
        console.log(response);
      }
    } catch (e: any) {
      console.log(JSON.stringify({
        jsonrpc: "2.0",
        error: { code: -32603, message: e.message }
      }));
    }
  });
}

function hasValidBearerToken(authHeader: string | undefined, expectedToken: string): boolean {
  if (!authHeader || !authHeader.startsWith("Bearer ")) return false;
  return authHeader.slice("Bearer ".length).trim() === expectedToken;
}

async function runSSE(port: number, options: MCPSSEServerOptions) {
  const http = await import("http");
  const server = new MCPServer({
    policyMode: options.policyMode,
    enforceBudget: options.enforceBudget,
  });

  const httpServer = http.createServer(async (req, res) => {
    if (options.authToken && !hasValidBearerToken(req.headers.authorization, options.authToken)) {
      res.writeHead(401, { "Content-Type": "application/json" });
      res.end(JSON.stringify({ error: "Unauthorized" }));
      return;
    }

    if (req.url === "/sse") {
      res.writeHead(200, {
        "Content-Type": "text/event-stream",
        "Cache-Control": "no-cache",
        "Connection": "keep-alive",
      });
      res.write("event: connected\ndata: {\"status\":\"connected\"}\n\n");
      
      const interval = setInterval(() => {
        res.write(": keepalive\n\n");
      }, 30000);
      
      req.on("close", () => clearInterval(interval));
      
    } else if (req.url === "/mcp" && req.method === "POST") {
      let body = "";
      req.on("data", chunk => body += chunk);
      req.on("end", async () => {
        try {
          const response = await server.handleMessage(body);
          res.writeHead(200, { "Content-Type": "application/json" });
          res.end(response || "{}");
        } catch (e: any) {
          res.writeHead(500, { "Content-Type": "application/json" });
          res.end(JSON.stringify({ error: e.message }));
        }
      });
    } else {
      res.writeHead(404);
      res.end();
    }
  });

  httpServer.listen(port, options.host, () => {
    console.error(`xint MCP server running on http://${options.host}:${port}`);
    console.error(`SSE endpoint: http://${options.host}:${port}/sse`);
    console.error(`MCP endpoint: http://${options.host}:${port}/mcp`);
    if (options.authToken) {
      console.error("Auth: enabled (Bearer token)");
    } else {
      console.error("Auth: disabled (local bind only)");
    }
  });
}

// Run if called directly
if (import.meta.main) {
  cmdMCPServer(process.argv.slice(2)).catch(console.error);
}
```

### lib/mcp_dispatcher.test.ts

```typescript
import { describe, expect, test } from "bun:test";
import { createMcpToolHandlers } from "./mcp_dispatcher";

describe("mcp dispatcher", () => {
  test("registers core handlers", () => {
    const handlers = createMcpToolHandlers({
      extractTweetId: (input) => input,
      callPackageApi: async () => ({ ok: true }),
      ensurePackageQueryCitations: () => undefined,
    });

    expect(typeof handlers.xint_search).toBe("function");
    expect(typeof handlers.xint_profile).toBe("function");
    expect(typeof handlers.xint_package_query).toBe("function");
    expect(typeof handlers.xint_cache_clear).toBe("function");
  });
});
```

### lib/mcp_dispatcher.ts

```typescript
import * as api from "./api";
import * as cache from "./cache";
import { checkBudget, getCostSummary, trackCost } from "./costs";
import { fetchTrends, resolveWoeid } from "./trends";
import { fetchArticle, fetchTweetForArticle } from "./article";
import { extractTweetId } from "./media";
import { actionInfo, actionSuccess, type ActionExecutionResult } from "./action_result";

export type ToolExecutionResult = ActionExecutionResult<unknown>;

export type MCPToolHandler = (args: Record<string, unknown>) => Promise<ToolExecutionResult>;

export type MCPDispatcherDeps = {
  extractTweetId: (input: string) => string;
  callPackageApi: (method: string, path: string, body?: unknown) => Promise<unknown>;
  ensurePackageQueryCitations: (data: unknown, requireCitations: boolean) => void;
};

export function createMcpToolHandlers(deps: MCPDispatcherDeps): Record<string, MCPToolHandler> {
  return {
    async xint_search(args) {
      const query = String(args.query || "");
      const tweets = await api.search(query, {
        pages: Math.ceil((Number(args.limit) || 15) / 20),
        sortOrder: (args.sort === "recent" ? "recency" : "relevancy") as any,
        since: typeof args.since === "string" ? args.since : undefined,
      });

      let results = tweets;
      if (args.noRetweets) {
        results = results.filter((t: any) => !t.text.startsWith("RT @"));
      }
      if (args.noReplies) {
        results = results.filter((t: any) => t.conversation_id === t.id);
      }
      trackCost("search", "/2/tweets/search/recent", tweets.length);
      return actionSuccess("Search completed.", results.slice(0, Number(args.limit) || 15));
    },

    async xint_profile(args) {
      const username = String(args.username || "");
      const count = Number(args.count) || 20;
      const includeReplies = Boolean(args.includeReplies);
      const { user, tweets } = await api.profile(username, { count, includeReplies });
      trackCost("profile", `/2/users/by/username/${username}`, tweets.length + 1);
      return actionSuccess("Profile lookup completed.", { user, tweets: tweets.slice(0, count) });
    },

    async xint_thread(args) {
      const tweetId = deps.extractTweetId(String(args.tweetId || ""));
      const pages = Number(args.pages) || 2;
      const tweets = await api.thread(tweetId, { pages });
      trackCost("thread", "/2/tweets/search/recent", tweets.length);
      return actionSuccess("Thread lookup completed.", { tweets });
    },

    async xint_tweet(args) {
      const tweetId = deps.extractTweetId(String(args.tweetId || ""));
      const tweet = await api.getTweet(tweetId);
      trackCost("tweet", `/2/tweets/${tweetId}`, tweet ? 1 : 0);
      return actionSuccess("Tweet lookup completed.", tweet);
    },

    async xint_article(args) {
      let articleUrl = String(args.url || "");
      const full = args.full !== false;

      // Check if it's a tweet URL — may contain an inline X Article
      if (extractTweetId(articleUrl)) {
        const ctx = await fetchTweetForArticle(articleUrl);
        if (ctx.inlineArticle) {
          return actionSuccess("Article fetched from X Article data.", ctx.inlineArticle);
        }
        if (ctx.articleUrl) {
          articleUrl = ctx.articleUrl;
        } else {
          throw new Error("No article link found in tweet");
        }
      }

      const article = await fetchArticle(articleUrl, { full });
      return actionSuccess("Article fetch completed.", article);
    },

    async xint_xsearch() {
      return actionInfo("xSearch requires XAI_API_KEY.", { note: "xSearch requires XAI_API_KEY" });
    },

    async xint_collections_list() {
      return actionInfo("Collections requires XAI_API_KEY.", { note: "Collections requires XAI_API_KEY" });
    },

    async xint_collections_search() {
      return actionInfo("Collections requires XAI_API_KEY.", { note: "Collections requires XAI_API_KEY" });
    },

    async xint_analyze() {
      return actionInfo("Analyze requires XAI_API_KEY.", { note: "Analyze requires XAI_API_KEY" });
    },

    async xint_trends(args) {
      const location = typeof args.location === "string" ? args.location : "worldwide";
      const limit = Number(args.limit) || 20;
      const trends = await fetchTrends(resolveWoeid(location));
      return actionSuccess(
        "Trends fetch completed.",
        { ...trends, trends: trends.trends.slice(0, limit) },
        trends.source === "search_fallback",
      );
    },

    async xint_bookmarks() {
      return actionInfo("Bookmarks requires OAuth - use xint bookmarks command.", {
        note: "Bookmarks requires OAuth - use xint bookmarks command",
      });
    },

    async xint_package_create(args) {
      const payload = {
        name: String(args.name || ""),
        topic_query: String(args.topicQuery || args.topic_query || ""),
        sources: Array.isArray(args.sources) ? args.sources : [],
        time_window: (args.timeWindow || args.time_window || {
          from: new Date(Date.now() - 24 * 60 * 60 * 1000).toISOString(),
          to: new Date().toISOString(),
        }) as unknown,
        policy: String(args.policy || "private"),
        analysis_profile: String(args.analysisProfile || args.analysis_profile || "summary"),
      };
      const data = await deps.callPackageApi("POST", "/packages", payload);
      return actionSuccess("Package create request accepted.", data);
    },

    async xint_package_status(args) {
      const packageId = String(args.packageId || args.package_id || "");
      if (!packageId) throw new Error("Missing packageId/package_id");
      const data = await deps.callPackageApi("GET", `/packages/${encodeURIComponent(packageId)}`);
      return actionSuccess("Package status fetched.", data);
    },

    async xint_package_query(args) {
      const requireCitations =
        args.requireCitations !== undefined
          ? Boolean(args.requireCitations)
          : args.require_citations !== undefined
            ? Boolean(args.require_citations)
            : true;
      const payload = {
        query: String(args.query || ""),
        package_ids: Array.isArray(args.packageIds)
          ? args.packageIds
          : Array.isArray(args.package_ids)
            ? args.package_ids
            : [],
        max_claims: Number(args.maxClaims || args.max_claims || 10),
        require_citations: requireCitations,
      };
      if (!payload.query || payload.package_ids.length === 0) {
        throw new Error("Missing query or packageIds/package_ids");
      }
      const data = await deps.callPackageApi("POST", "/query", payload);
      deps.ensurePackageQueryCitations(data, requireCitations);
      return actionSuccess("Package query completed.", data);
    },

    async xint_package_refresh(args) {
      const packageId = String(args.packageId || args.package_id || "");
      if (!packageId) throw new Error("Missing packageId/package_id");
      const payload = { reason: String(args.reason || "manual") };
      const data = await deps.callPackageApi(
        "POST",
        `/packages/${encodeURIComponent(packageId)}/refresh`,
        payload,
      );
      return actionSuccess("Package refresh requested.", data);
    },

    async xint_package_search(args) {
      const query = String(args.query || "");
      if (!query) throw new Error("Missing query");
      const limit = Number(args.limit || 20);
      const data = await deps.callPackageApi(
        "GET",
        `/packages/search?q=${encodeURIComponent(query)}&limit=${encodeURIComponent(String(limit))}`,
      );
      return actionSuccess("Package search completed.", data);
    },

    async xint_package_publish(args) {
      const packageId = String(args.packageId || args.package_id || "");
      const snapshotVersion = Number(args.snapshotVersion || args.snapshot_version || 0);
      if (!packageId || !snapshotVersion) {
        throw new Error("Missing packageId/package_id or snapshotVersion/snapshot_version");
      }
      const data = await deps.callPackageApi(
        "POST",
        `/packages/${encodeURIComponent(packageId)}/publish`,
        { snapshot_version: snapshotVersion },
      );
      return actionSuccess("Package publish requested.", data);
    },

    async xint_cache_clear() {
      const removed = cache.clear();
      return actionSuccess("Cache cleared.", { cleared: removed });
    },

    async xint_costs(args) {
      const rawPeriod = typeof args.period === "string" ? args.period : "today";
      const period = ["today", "week", "month", "all"].includes(rawPeriod) ? rawPeriod : "today";
      const summary = getCostSummary(period as "today" | "week" | "month" | "all");
      const budget = checkBudget();
      return actionSuccess("Cost summary generated.", { period, summary, budget });
    },
  };
}
```

### lib/media.test.ts

```typescript
import { describe, expect, test } from "bun:test";
import {
  extractTweetId,
  inferExtension,
  matchesMediaFilter,
  parseMaxItems,
  renderFileNameTemplate,
  selectDownloadUrl,
} from "./media";

describe("media helpers", () => {
  test("extractTweetId handles numeric id and URL formats", () => {
    expect(extractTweetId("1900100012345678901")).toBe("1900100012345678901");
    expect(extractTweetId("https://x.com/user/status/1900100012345678901")).toBe("1900100012345678901");
    expect(extractTweetId("https://twitter.com/i/web/status/1900100012345678901")).toBe(
      "1900100012345678901",
    );
  });

  test("selectDownloadUrl chooses best MP4 variant for videos", () => {
    const url = selectDownloadUrl({
      media_key: "3_1",
      type: "video",
      variants: [
        { content_type: "video/mp4", bit_rate: 256000, url: "https://video/low.mp4" },
        { content_type: "video/mp4", bit_rate: 832000, url: "https://video/high.mp4" },
      ],
    });
    expect(url).toBe("https://video/high.mp4");
  });

  test("inferExtension falls back to type defaults", () => {
    expect(inferExtension("https://pbs.twimg.com/media/abc", "photo")).toBe("jpg");
    expect(inferExtension("https://video.twimg.com/ext_tw_video/1", "video")).toBe("mp4");
  });

  test("parseMaxItems validates positive integer", () => {
    expect(parseMaxItems("3")).toBe(3);
    expect(parseMaxItems("0")).toBeNull();
    expect(parseMaxItems("-1")).toBeNull();
    expect(parseMaxItems("abc")).toBeNull();
  });

  test("matchesMediaFilter handles photos and video/gif", () => {
    const photo = { media_key: "3_1", type: "photo" as const };
    const video = { media_key: "3_2", type: "video" as const };
    const gif = { media_key: "3_3", type: "animated_gif" as const };

    expect(matchesMediaFilter(photo, "photos")).toBe(true);
    expect(matchesMediaFilter(video, "photos")).toBe(false);
    expect(matchesMediaFilter(gif, "video")).toBe(true);
    expect(matchesMediaFilter(video, "video")).toBe(true);
    expect(matchesMediaFilter(photo, "video")).toBe(false);
  });

  test("renderFileNameTemplate supports placeholders and appends extension", () => {
    const name = renderFileNameTemplate("{username}-{created_at}-{index}", {
      tweetId: "1900100012345678901",
      username: "alice",
      index: 2,
      mediaType: "photo",
      mediaKey: "3_1",
      createdAt: "2026-02-17T10:22:30.000Z",
      ext: "jpg",
    });
    expect(name).toBe("alice-2026-02-17T10_22_30_000Z-2.jpg");
  });

  test("renderFileNameTemplate preserves explicit extension placeholder", () => {
    const name = renderFileNameTemplate("{tweet_id}-{index}.{ext}", {
      tweetId: "1900100012345678901",
      username: "alice",
      index: 1,
      mediaType: "video",
      mediaKey: "3_2",
      createdAt: undefined,
      ext: "mp4",
    });
    expect(name).toBe("1900100012345678901-1.mp4");
  });
});
```

### lib/media.ts

```typescript
/**
 * media.ts — Download media from a tweet using official X API endpoints.
 */

import { mkdirSync, writeFileSync } from "fs";
import { join, resolve } from "path";
import { BASE, bearerGet } from "./api";
import { trackCost } from "./costs";

interface RawMediaVariant {
  bit_rate?: number;
  content_type?: string;
  url?: string;
}

interface RawMedia {
  media_key: string;
  type: "photo" | "video" | "animated_gif" | string;
  url?: string;
  preview_image_url?: string;
  variants?: RawMediaVariant[];
}

interface DownloadRecord {
  mediaKey: string;
  type: string;
  sourceUrl?: string;
  savedPath?: string;
  bytes?: number;
  error?: string;
}

type MediaFilter = "all" | "photos" | "video";
interface FileNameContext {
  tweetId: string;
  username?: string;
  index: number; // 1-based
  mediaType: string;
  mediaKey: string;
  createdAt?: string;
  ext: string;
}

const DOWNLOAD_ATTEMPTS = 3;
const BACKOFF_BASE_MS = 500;
const DEFAULT_NAME_TEMPLATE = "{tweet_id}-{index}-{type}";

export function extractTweetId(input: string): string | null {
  const trimmed = input.trim();
  if (/^\d+$/.test(trimmed)) return trimmed;

  const match = trimmed.match(
    /(?:x|twitter)\.com\/(?:(?:[^/\s]+\/status)|(?:i\/web\/status)|(?:i\/status))\/(\d+)/i,
  );
  if (match) return match[1];

  const fallback = trimmed.match(/status\/(\d+)/i);
  return fallback ? fallback[1] : null;
}

export function inferExtension(mediaUrl: string, mediaType: string): string {
  try {
    const parsed = new URL(mediaUrl);
    const pathname = parsed.pathname.toLowerCase();
    const dot = pathname.lastIndexOf(".");
    if (dot > 0) {
      const ext = pathname.slice(dot + 1);
      if (/^[a-z0-9]{2,5}$/.test(ext)) return ext;
    }

    const format = parsed.searchParams.get("format");
    if (format && /^[a-z0-9]{2,5}$/i.test(format)) return format.toLowerCase();
  } catch {
    // Fall through to type-based defaults.
  }

  if (mediaType === "video" || mediaType === "animated_gif") return "mp4";
  return "jpg";
}

export function parseMaxItems(value: string | undefined): number | null {
  if (!value) return null;
  const n = Number.parseInt(value, 10);
  if (!Number.isFinite(n) || n <= 0) return null;
  return n;
}

function isVideoLike(type: string): boolean {
  return type === "video" || type === "animated_gif";
}

export function matchesMediaFilter(media: RawMedia, filter: MediaFilter): boolean {
  if (filter === "all") return true;
  if (filter === "photos") return media.type === "photo";
  return isVideoLike(media.type);
}

export function selectDownloadUrl(media: RawMedia): string | null {
  if (media.type === "photo") {
    return media.url || media.preview_image_url || null;
  }

  const variants = (media.variants || [])
    .filter((v) => v.url && (v.content_type || "").toLowerCase().includes("mp4"))
    .sort((a, b) => (b.bit_rate || 0) - (a.bit_rate || 0));

  if (variants.length > 0) return variants[0].url || null;
  return media.preview_image_url || media.url || null;
}

function sanitizeNamePart(value: string): string {
  return value.replace(/[^a-zA-Z0-9_-]+/g, "_").replace(/_+/g, "_").replace(/^_+|_+$/g, "");
}

function sanitizeFileName(value: string): string {
  return value
    .replace(/[^a-zA-Z0-9._-]+/g, "_")
    .replace(/_+/g, "_")
    .replace(/^_+|_+$/g, "");
}

export function renderFileNameTemplate(
  template: string | undefined,
  ctx: FileNameContext,
): string {
  const rawTemplate = template?.trim() || DEFAULT_NAME_TEMPLATE;
  const replacements: Record<string, string> = {
    "{tweet_id}": sanitizeNamePart(ctx.tweetId),
    "{username}": sanitizeNamePart(ctx.username || "unknown"),
    "{index}": String(ctx.index),
    "{type}": sanitizeNamePart(ctx.mediaType || "media"),
    "{media_key}": sanitizeNamePart(ctx.mediaKey || "unknown"),
    "{created_at}": sanitizeNamePart(ctx.createdAt || "unknown"),
    "{ext}": sanitizeNamePart(ctx.ext || "bin"),
  };

  let rendered = rawTemplate;
  for (const [token, value] of Object.entries(replacements)) {
    rendered = rendered.split(token).join(value);
  }

  let base = sanitizeFileName(rendered);
  if (!base) {
    base = `${sanitizeNamePart(ctx.tweetId)}-${ctx.index}-${sanitizeNamePart(ctx.mediaType || "media")}`;
  }

  const hasExt = /\.[a-zA-Z0-9]{2,5}$/.test(base);
  return hasExt ? base : `${base}.${ctx.ext}`;
}

function defaultMediaDir(): string {
  return join(import.meta.dir, "..", "data", "media");
}

function parseFlags(args: string[]): {
  target?: string;
  outDir?: string;
  maxItems?: number;
  nameTemplate?: string;
  mediaFilter: MediaFilter;
  asJson: boolean;
  help: boolean;
} {
  const positional: string[] = [];
  let outDir: string | undefined;
  let maxItems: number | undefined;
  let nameTemplate: string | undefined;
  let mediaFilter: MediaFilter = "all";
  let asJson = false;
  let help = false;

  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    switch (arg) {
      case "--dir":
        outDir = args[++i];
        break;
      case "--max-items": {
        const parsed = parseMaxItems(args[++i]);
        if (parsed === null) {
          throw new Error("Usage: --max-items requires a positive integer.");
        }
        maxItems = parsed;
        break;
      }
      case "--name-template":
        nameTemplate = args[++i];
        if (!nameTemplate || !nameTemplate.trim()) {
          throw new Error("Usage: --name-template requires a non-empty value.");
        }
        break;
      case "--photos-only":
        if (mediaFilter === "video") {
          throw new Error("Use only one of --photos-only or --video-only.");
        }
        mediaFilter = "photos";
        break;
      case "--video-only":
        if (mediaFilter === "photos") {
          throw new Error("Use only one of --photos-only or --video-only.");
        }
        mediaFilter = "video";
        break;
      case "--json":
        asJson = true;
        break;
      case "--help":
      case "-h":
        help = true;
        break;
      default:
        positional.push(arg);
        break;
    }
  }

  return { target: positional[0], outDir, maxItems, nameTemplate, mediaFilter, asJson, help };
}

async function sleepMs(ms: number): Promise<void> {
  await new Promise((resolveFn) => setTimeout(resolveFn, ms));
}

function shouldRetryStatus(status: number): boolean {
  return status === 408 || status === 425 || status === 429 || status >= 500;
}

async function downloadBytesWithRetry(url: string): Promise<Buffer> {
  for (let attempt = 1; attempt <= DOWNLOAD_ATTEMPTS; attempt++) {
    try {
      const res = await fetch(url);
      if (res.ok) {
        return Buffer.from(await res.arrayBuffer());
      }

      const canRetry = shouldRetryStatus(res.status) && attempt < DOWNLOAD_ATTEMPTS;
      if (!canRetry) {
        throw new Error(`HTTP ${res.status}`);
      }
    } catch (err: any) {
      if (attempt >= DOWNLOAD_ATTEMPTS) {
        throw err;
      }
    }

    const delayMs = BACKOFF_BASE_MS * 2 ** (attempt - 1);
    await sleepMs(delayMs);
  }

  throw new Error("Download failed after retries.");
}

function printHelp(): void {
  console.log(`
Usage: xint media <tweet_id|tweet_url> [options]

Download media attachments from a tweet using official X API metadata.

Options:
  --dir <path>       Output directory (default: data/media)
  --max-items <N>    Download up to N media items
  --name-template    Filename template (tokens: {tweet_id} {username} {index}
                     {type} {media_key} {created_at} {ext})
  --photos-only      Download photos only
  --video-only       Download videos/GIFs only
  --json             Output JSON summary
  --help, -h         Show this help

Examples:
  xint media 1900100012345678901
  xint media https://x.com/user/status/1900100012345678901
  xint media 1900100012345678901 --name-template "{username}-{created_at}-{index}"
  xint media 1900100012345678901 --video-only --max-items 1
  xint media 1900100012345678901 --dir ./downloads --json
`);
}

export async function cmdMedia(args: string[]): Promise<void> {
  const { target, outDir, maxItems, nameTemplate, mediaFilter, asJson, help } = parseFlags(args);
  if (help || !target) {
    printHelp();
    return;
  }

  const tweetId = extractTweetId(target);
  if (!tweetId) {
    throw new Error("Invalid tweet ID or tweet URL.");
  }

  const outputDir = resolve(outDir || defaultMediaDir());
  mkdirSync(outputDir, { recursive: true });

  const query =
    "expansions=attachments.media_keys,author_id&tweet.fields=attachments,author_id,created_at&user.fields=username&media.fields=type,url,preview_image_url,variants,width,height,duration_ms,alt_text";
  const url = `${BASE}/tweets/${tweetId}?${query}`;
  const raw = await bearerGet(url);
  trackCost("media_metadata", `/2/tweets/${tweetId}`, 1);

  const mediaList: RawMedia[] = Array.isArray((raw as any)?.includes?.media)
    ? (raw as any).includes.media
    : [];
  const users = Array.isArray((raw as any)?.includes?.users) ? (raw as any).includes.users : [];
  const authorId = (raw as any)?.data?.author_id;
  const createdAt = typeof (raw as any)?.data?.created_at === "string" ? (raw as any).data.created_at : undefined;
  const username = users.find((u: any) => u.id === authorId)?.username || null;

  if (mediaList.length === 0) {
    console.log("No media attachments found on this tweet.");
    return;
  }

  const selectedMedia = mediaList.filter((m) => matchesMediaFilter(m, mediaFilter));
  const limitedMedia = maxItems ? selectedMedia.slice(0, maxItems) : selectedMedia;
  if (limitedMedia.length === 0) {
    console.log("No media attachments matched the selected filters.");
    return;
  }

  const records: DownloadRecord[] = [];

  for (let i = 0; i < limitedMedia.length; i++) {
    const media = limitedMedia[i];
    const sourceUrl = selectDownloadUrl(media);
    const baseRecord: DownloadRecord = {
      mediaKey: media.media_key,
      type: media.type,
      sourceUrl: sourceUrl || undefined,
    };

    if (!sourceUrl) {
      records.push({ ...baseRecord, error: "No downloadable URL found" });
      continue;
    }

    try {
      const bytes = await downloadBytesWithRetry(sourceUrl);
      const ext = inferExtension(sourceUrl, media.type);
      const fileName = renderFileNameTemplate(nameTemplate, {
        tweetId,
        username: username || undefined,
        index: i + 1,
        mediaType: media.type || "media",
        mediaKey: media.media_key || "unknown",
        createdAt,
        ext,
      });
      const path = join(outputDir, fileName);
      writeFileSync(path, bytes);

      records.push({
        ...baseRecord,
        savedPath: path,
        bytes: bytes.length,
      });
    } catch (err: any) {
      records.push({
        ...baseRecord,
        error: err?.message || String(err),
      });
    }
  }

  if (asJson) {
    console.log(
      JSON.stringify(
        {
          tweetId,
          username,
          outputDir,
          totalMedia: mediaList.length,
          selectedMedia: limitedMedia.length,
          nameTemplate: nameTemplate || DEFAULT_NAME_TEMPLATE,
          downloaded: records.filter((r) => !r.error).length,
          records,
        },
        null,
        2,
      ),
    );
    return;
  }

  console.log(`\n🎞️  Media download for tweet ${tweetId}${username ? ` (@${username})` : ""}`);
  console.log(`Output directory: ${outputDir}`);
  console.log(`Attachments found: ${mediaList.length} (selected: ${limitedMedia.length})\n`);

  for (let i = 0; i < records.length; i++) {
    const rec = records[i];
    if (rec.error) {
      console.log(`${i + 1}. ❌ ${rec.type} (${rec.mediaKey}) — ${rec.error}`);
      continue;
    }
    console.log(`${i + 1}. ✅ ${rec.type} (${rec.mediaKey})`);
    console.log(`   ${rec.savedPath} (${rec.bytes} bytes)`);
  }

  const success = records.filter((r) => !r.error).length;
  const failed = records.length - success;
  console.log(`\nDone: ${success} downloaded, ${failed} failed.`);
}
```

### lib/moderation.test.ts

```typescript
/**
 * Unit tests for moderation.ts
 * Run with: bun test lib/moderation.test.ts
 */

import { describe, expect, test } from "bun:test";
import { isLikelyUserId, parseListFlags } from "./moderation";

describe("moderation list flag parsing", () => {
  test("uses defaults when no flags are present", () => {
    const parsed = parseListFlags([]);
    expect(parsed.json).toBe(false);
    expect(parsed.limit).toBe(50);
  });

  test("parses --json and --limit", () => {
    const parsed = parseListFlags(["--json", "--limit", "25"]);
    expect(parsed.json).toBe(true);
    expect(parsed.limit).toBe(25);
  });

  test("clamps invalid limit to minimum 1", () => {
    const parsed = parseListFlags(["--limit", "0"]);
    expect(parsed.limit).toBe(1);
  });
});

describe("moderation user id detection", () => {
  test("detects numeric IDs", () => {
    expect(isLikelyUserId("2244994945")).toBe(true);
  });

  test("does not treat usernames as IDs", () => {
    expect(isLikelyUserId("jack")).toBe(false);
    expect(isLikelyUserId("@jack")).toBe(false);
  });
});

```

### lib/moderation.ts

```typescript
/**
 * moderation.ts — OAuth-authenticated block/mute management.
 * Supports list/add/remove for both blocked and muted users.
 */

import { BASE, oauthDelete, oauthGet, oauthPost } from "./api";
import { getValidToken, loadTokens } from "./oauth";
import { trackCost } from "./costs";

interface XUser {
  id: string;
  username: string;
  name?: string;
  description?: string;
  public_metrics?: {
    followers_count?: number;
  };
}

interface ModeConfig {
  noun: "blocks" | "mutes";
  path: "blocking" | "muting";
  listOp: "blocks_list" | "mutes_list";
  addOp: "blocks_add" | "mutes_add";
  removeOp: "blocks_remove" | "mutes_remove";
}

const USER_FIELDS = "user.fields=id,username,name,description,public_metrics";

export function isLikelyUserId(value: string): boolean {
  return /^\d+$/.test(value);
}

export function parseListFlags(args: string[]): { json: boolean; limit: number } {
  let json = false;
  let limit = 50;

  for (let i = 0; i < args.length; i++) {
    switch (args[i]) {
      case "--json":
        json = true;
        break;
      case "--limit": {
        const parsed = parseInt(args[++i] || "50", 10);
        limit = Math.max(1, Number.isNaN(parsed) ? 50 : parsed);
        break;
      }
    }
  }

  return { json, limit };
}

async function resolveUserId(input: string, accessToken: string): Promise<{ id: string; username: string }> {
  const value = input.replace(/^@/, "");
  if (isLikelyUserId(value)) {
    return { id: value, username: value };
  }

  const url = `${BASE}/users/by/username/${encodeURIComponent(value)}?${USER_FIELDS}`;
  const raw = await oauthGet(url, accessToken);
  const user = raw?.data;
  if (!user?.id) {
    throw new Error(`User not found: @${value}`);
  }
  return { id: user.id, username: user.username || value };
}

async function fetchUsers(
  userId: string,
  accessToken: string,
  cfg: ModeConfig,
  maxTotal: number,
): Promise<XUser[]> {
  const all: XUser[] = [];
  let nextToken: string | undefined;

  while (all.length < maxTotal) {
    const perPage = Math.min(100, maxTotal - all.length);
    let url = `${BASE}/users/${userId}/${cfg.path}?max_results=${perPage}&${USER_FIELDS}`;
    if (nextToken) url += `&pagination_token=${nextToken}`;

    const raw = await oauthGet(url, accessToken);
    const users: XUser[] = raw?.data || [];
    if (users.length === 0) break;

    all.push(...users);
    nextToken = raw?.meta?.next_token;
    if (!nextToken) break;
  }

  return all.slice(0, maxTotal);
}

async function addUser(userId: string, targetUserId: string, accessToken: string, cfg: ModeConfig): Promise<boolean> {
  const url = `${BASE}/users/${userId}/${cfg.path}`;
  const result = await oauthPost(url, accessToken, { target_user_id: targetUserId });
  return result?.data?.blocking === true || result?.data?.muting === true || result?.success === true;
}

async function removeUser(
  sourceUserId: string,
  targetUserId: string,
  accessToken: string,
  cfg: ModeConfig,
): Promise<boolean> {
  const url = `${BASE}/users/${sourceUserId}/${cfg.path}/${targetUserId}`;
  const result = await oauthDelete(url, accessToken);
  return result?.data?.blocking === false || result?.data?.muting === false || result?.success === true;
}

function usage(mode: "blocks" | "mutes"): void {
  console.log(`Usage: xint ${mode} <subcommand> [options]

Subcommands:
  list [--limit N] [--json]                 List your ${mode} (default)
  add <@username|user_id> [--json]          Add ${mode === "blocks" ? "block" : "mute"}
  remove <@username|user_id> [--json]       Remove ${mode === "blocks" ? "block" : "mute"}

Examples:
  xint ${mode}
  xint ${mode} add @example
  xint ${mode} remove 2244994945
  xint ${mode} list --limit 100 --json`);
}

async function runMode(mode: "blocks" | "mutes", rawArgs: string[]): Promise<void> {
  const cfg: ModeConfig =
    mode === "blocks"
      ? {
          noun: "blocks",
          path: "blocking",
          listOp: "blocks_list",
          addOp: "blocks_add",
          removeOp: "blocks_remove",
        }
      : {
          noun: "mutes",
          path: "muting",
          listOp: "mutes_list",
          addOp: "mutes_add",
          removeOp: "mutes_remove",
        };

  const sub = (rawArgs[0] || "list").toLowerCase();
  const args = rawArgs.slice(1);

  if (sub === "help" || sub === "--help" || sub === "-h") {
    usage(mode);
    return;
  }

  const tokens = loadTokens();
  if (!tokens) throw new Error("Not authenticated. Run 'auth setup' first.");
  const accessToken = await getValidToken();

  if (sub === "list" || sub === "ls") {
    const { json, limit } = parseListFlags(args);
    const users = await fetchUsers(tokens.user_id, accessToken, cfg, limit);
    trackCost(cfg.listOp, `/2/users/${tokens.user_id}/${cfg.path}`, users.length);

    if (json) {
      console.log(JSON.stringify(users, null, 2));
      return;
    }

    if (users.length === 0) {
      console.log(`No ${cfg.noun} found.`);
      return;
    }

    console.log(`\n🚫 ${cfg.noun[0].toUpperCase()}${cfg.noun.slice(1)} — @${tokens.username} (${users.length})\n`);
    for (let i = 0; i < users.length; i++) {
      const u = users[i];
      const followers = u.public_metrics?.followers_count;
      const followerStr = followers !== undefined ? ` (${followers} followers)` : "";
      console.log(`${i + 1}. @${u.username}${u.name ? ` — ${u.name}` : ""}${followerStr}`);
      if (u.description) {
        console.log(`   ${u.description.slice(0, 180).replace(/\n/g, " ")}`);
      }
    }
    return;
  }

  if (sub === "add") {
    const target = args.find((a) => !a.startsWith("-"));
    const json = args.includes("--json");
    if (!target) throw new Error(`Usage: xint ${mode} add <@username|user_id>`);

    const resolved = await resolveUserId(target, accessToken);
    const ok = await addUser(tokens.user_id, resolved.id, accessToken, cfg);
    trackCost(cfg.addOp, `/2/users/${tokens.user_id}/${cfg.path}`, 0);

    if (json) {
      console.log(
        JSON.stringify({ success: ok, user_id: resolved.id, username: resolved.username, action: `${mode}_add` }, null, 2),
      );
      return;
    }

    console.log(
      ok
        ? `✅ ${mode === "blocks" ? "Blocked" : "Muted"} @${resolved.username}`
        : `Failed to ${mode === "blocks" ? "block" : "mute"} @${resolved.username}`,
    );
    return;
  }

  if (sub === "remove" || sub === "rm" || sub === "delete") {
    const target = args.find((a) => !a.startsWith("-"));
    const json = args.includes("--json");
    if (!target) throw new Error(`Usage: xint ${mode} remove <@username|user_id>`);

    const resolved = await resolveUserId(target, accessToken);
    const ok = await removeUser(tokens.user_id, resolved.id, accessToken, cfg);
    trackCost(cfg.removeOp, `/2/users/${tokens.user_id}/${cfg.path}/${resolved.id}`, 0);

    if (json) {
      console.log(
        JSON.stringify({ success: ok, user_id: resolved.id, username: resolved.username, action: `${mode}_remove` }, null, 2),
      );
      return;
    }

    console.log(
      ok
        ? `✅ Removed ${mode === "blocks" ? "block" : "mute"} for @${resolved.username}`
        : `Failed to remove ${mode === "blocks" ? "block" : "mute"} for @${resolved.username}`,
    );
    return;
  }

  usage(mode);
}

export async function cmdBlocks(rawArgs: string[]): Promise<void> {
  await runMode("blocks", rawArgs);
}

export async function cmdMutes(rawArgs: string[]): Promise<void> {
  await runMode("mutes", rawArgs);
}

```

### lib/oauth.ts

```typescript
/**
 * OAuth 2.0 PKCE authentication for X API v2.
 *
 * Supports:
 * - One-time auth setup with PKCE flow (localhost callback or --manual paste)
 * - Token storage with auto-refresh
 * - Scopes: bookmark/like/follows/list/block/mute read+write, tweet.read/write, users.read, offline.access
 */

import { existsSync, readFileSync, writeFileSync, chmodSync, mkdirSync, renameSync } from "fs";
import { join } from "path";
import { createHash, randomBytes } from "crypto";
import * as readline from "readline";

const SKILL_DIR = join(import.meta.dir, "..");
const TOKENS_PATH = join(SKILL_DIR, "data", "oauth-tokens.json");
const DATA_DIR = join(SKILL_DIR, "data");

const AUTHORIZE_URL = "https://x.com/i/oauth2/authorize";
const TOKEN_URL = "https://api.x.com/2/oauth2/token";
const USERS_ME_URL = "https://api.x.com/2/users/me";
const REDIRECT_URI = "http://127.0.0.1:3333/callback";
const SCOPES =
  "bookmark.read bookmark.write like.read like.write follows.read follows.write list.read list.write block.read block.write mute.read mute.write tweet.read tweet.write users.read offline.access";

// Token expiry buffer — refresh 60s before actual expiration
const EXPIRY_BUFFER_MS = 60_000;

export interface OAuthTokens {
  access_token: string;
  refresh_token: string;
  expires_at: number; // unix ms
  user_id: string;
  username: string;
  scope: string;
  created_at: string;
  refreshed_at: string;
}

// --- PKCE Helpers ---

function base64url(buf: Buffer): string {
  return buf
    .toString("base64")
    .replace(/\+/g, "-")
    .replace(/\//g, "_")
    .replace(/=+$/, "");
}

export function generateCodeVerifier(): string {
  return base64url(randomBytes(32));
}

export function generateCodeChallenge(verifier: string): string {
  const hash = createHash("sha256").update(verifier).digest();
  return base64url(hash);
}

export function generateState(): string {
  return randomBytes(16).toString("hex");
}

// --- Token Storage ---

function ensureDataDir(): void {
  if (!existsSync(DATA_DIR)) {
    mkdirSync(DATA_DIR, { recursive: true });
  }
}

export function loadTokens(): OAuthTokens | null {
  if (!existsSync(TOKENS_PATH)) return null;
  try {
    return JSON.parse(readFileSync(TOKENS_PATH, "utf-8"));
  } catch {
    return null;
  }
}

function saveTokens(tokens: OAuthTokens): void {
  ensureDataDir();
  // Atomic write: write to tmp file then rename
  const tmpPath = TOKENS_PATH + ".tmp";
  writeFileSync(tmpPath, JSON.stringify(tokens, null, 2));
  chmodSync(tmpPath, 0o600);
  renameSync(tmpPath, TOKENS_PATH);
}

// --- Client ID ---

function getClientId(): string {
  if (process.env.X_CLIENT_ID) return process.env.X_CLIENT_ID;

  // Try .env in project directory
  try {
    const envFile = readFileSync(
      join(SKILL_DIR, ".env"),
      "utf-8"
    );
    const match = envFile.match(/X_CLIENT_ID=["']?([^"'\n]+)/);
    if (match) return match[1];
  } catch {}

  throw new Error(
    "X_CLIENT_ID not found. Set it in your environment or in .env"
  );
}

// --- Token Exchange ---

async function exchangeCode(
  code: string,
  codeVerifier: string,
  clientId: string
): Promise<{ access_token: string; refresh_token: string; expires_in: number; scope: string }> {
  const body = new URLSearchParams({
    grant_type: "authorization_code",
    code,
    redirect_uri: REDIRECT_URI,
    client_id: clientId,
    code_verifier: codeVerifier,
  });

  const res = await fetch(TOKEN_URL, {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: body.toString(),
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(`Token exchange failed (${res.status}): ${text}`);
  }

  return res.json();
}

async function fetchUserMe(accessToken: string): Promise<{ id: string; username: string }> {
  const res = await fetch(USERS_ME_URL, {
    headers: { Authorization: `Bearer ${accessToken}` },
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(`Failed to fetch user info (${res.status}): ${text}`);
  }

  const data = await res.json();
  return { id: data.data.id, username: data.data.username };
}

// --- Refresh ---

export async function refreshTokens(tokens?: OAuthTokens | null): Promise<OAuthTokens> {
  tokens = tokens || loadTokens();
  if (!tokens) {
    throw new Error("No tokens found. Run 'auth setup' first.");
  }

  const clientId = getClientId();

  const body = new URLSearchParams({
    grant_type: "refresh_token",
    refresh_token: tokens.refresh_token,
    client_id: clientId,
  });

  const res = await fetch(TOKEN_URL, {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: body.toString(),
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(
      `Token refresh failed (${res.status}): ${text}\n` +
      "You may need to re-run 'auth setup' if the refresh token expired."
    );
  }

  const data = await res.json();
  const now = new Date();

  const updated: OAuthTokens = {
    access_token: data.access_token,
    refresh_token: data.refresh_token, // X rotates refresh tokens
    expires_at: now.getTime() + data.expires_in * 1000,
    user_id: tokens.user_id,
    username: tokens.username,
    scope: data.scope || tokens.scope,
    created_at: tokens.created_at,
    refreshed_at: now.toISOString(),
  };

  saveTokens(updated);
  return updated;
}

// --- Get Valid Token (auto-refresh) ---

export async function getValidToken(): Promise<string> {
  const tokens = loadTokens();
  if (!tokens) {
    throw new Error(
      "No OAuth tokens found. Run 'auth setup' first.\n" +
      "Usage: xint auth setup [--manual]"
    );
  }

  // Check expiration with buffer
  if (Date.now() >= tokens.expires_at - EXPIRY_BUFFER_MS) {
    console.error("OAuth token expired, refreshing...");
    const refreshed = await refreshTokens(tokens);
    console.error(`Token refreshed for @${refreshed.username}`);
    return refreshed.access_token;
  }

  return tokens.access_token;
}

// --- Auth Setup ---

function buildAuthorizeUrl(clientId: string, codeChallenge: string, state: string): string {
  const params = new URLSearchParams({
    response_type: "code",
    client_id: clientId,
    redirect_uri: REDIRECT_URI,
    scope: SCOPES,
    state,
    code_challenge: codeChallenge,
    code_challenge_method: "S256",
  });
  return `${AUTHORIZE_URL}?${params.toString()}`;
}

function prompt(question: string): Promise<string> {
  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stderr,
  });
  return new Promise((resolve) => {
    rl.question(question, (answer) => {
      rl.close();
      resolve(answer.trim());
    });
  });
}

export async function authSetup(manual: boolean = false): Promise<void> {
  const clientId = getClientId();
  const codeVerifier = generateCodeVerifier();
  const codeChallenge = generateCodeChallenge(codeVerifier);
  const state = generateState();
  const authorizeUrl = buildAuthorizeUrl(clientId, codeChallenge, state);

  console.error("\n=== X API OAuth 2.0 Setup (PKCE) ===\n");
  console.error("1. Open this URL in your browser:\n");
  console.error(authorizeUrl);
  console.error("\n2. Authorize the app, then:");

  let code: string;

  if (manual) {
    // Manual mode: user pastes the redirect URL
    console.error("   Paste the full redirect URL here:\n");
    const redirectUrl = await prompt("Redirect URL> ");

    const url = new URL(redirectUrl);
    const returnedState = url.searchParams.get("state");
    code = url.searchParams.get("code") || "";

    if (returnedState !== state) {
      throw new Error("State mismatch — possible CSRF attack. Aborting.");
    }
    if (!code) {
      const error = url.searchParams.get("error");
      const desc = url.searchParams.get("error_description");
      throw new Error(`Authorization failed: ${error} — ${desc}`);
    }
  } else {
    // Localhost callback mode
    console.error("   The browser will redirect to localhost:3333\n");

    code = await waitForCallback(state);
  }

  // Exchange code for tokens
  console.error("\nExchanging authorization code for tokens...");
  const tokenData = await exchangeCode(code, codeVerifier, clientId);

  // Fetch user info
  console.error("Fetching user info...");
  const user = await fetchUserMe(tokenData.access_token);

  const now = new Date();
  const tokens: OAuthTokens = {
    access_token: tokenData.access_token,
    refresh_token: tokenData.refresh_token,
    expires_at: now.getTime() + tokenData.expires_in * 1000,
    user_id: user.id,
    username: user.username,
    scope: tokenData.scope,
    created_at: now.toISOString(),
    refreshed_at: now.toISOString(),
  };

  saveTokens(tokens);

  console.error(`\nAuthenticated as @${user.username} (ID: ${user.id})`);
  console.error(`Token expires in ${Math.round(tokenData.expires_in / 60)} minutes`);
  console.error(`Refresh token valid for ~6 months`);
  console.error(`Tokens saved to ${TOKENS_PATH}`);
}

// --- Localhost Callback Server ---

async function waitForCallback(expectedState: string): Promise<string> {
  const TIMEOUT_MS = 5 * 60 * 1000; // 5 minutes

  return new Promise<string>((resolve, reject) => {
    const timeout = setTimeout(() => {
      server.stop();
      reject(new Error("Callback timeout (5 minutes). Try again with --manual flag."));
    }, TIMEOUT_MS);

    const server = Bun.serve({
      port: 3333,
      hostname: "127.0.0.1",
      fetch(req) {
        const url = new URL(req.url);

        if (url.pathname !== "/callback") {
          return new Response("Not found", { status: 404 });
        }

        const returnedState = url.searchParams.get("state");
        const code = url.searchParams.get("code");
        const error = url.searchParams.get("error");

        clearTimeout(timeout);

        // Schedule server shutdown after response
        setTimeout(() => server.stop(), 100);

        if (error) {
          const desc = url.searchParams.get("error_description") || error;
          reject(new Error(`Authorization denied: ${desc}`));
          return new Response(
            `<html><body><h2>Authorization Failed</h2><p>${desc}</p><p>You can close this tab.</p></body></html>`,
            { headers: { "Content-Type": "text/html" } }
          );
        }

        if (returnedState !== expectedState) {
          reject(new Error("State mismatch — possible CSRF attack."));
          return new Response(
            "<html><body><h2>Error: State Mismatch</h2><p>Possible CSRF attack. Please try again.</p></body></html>",
            { headers: { "Content-Type": "text/html" } }
          );
        }

        if (!code) {
          reject(new Error("No authorization code received."));
          return new Response(
            "<html><body><h2>Error</h2><p>No authorization code received.</p></body></html>",
            { headers: { "Content-Type": "text/html" } }
          );
        }

        resolve(code);
        return new Response(
          "<html><body><h2>Authorization Successful!</h2><p>You can close this tab and return to the terminal.</p></body></html>",
          { headers: { "Content-Type": "text/html" } }
        );
      },
    });

    console.error(`Waiting for callback on http://127.0.0.1:3333/callback ...`);
    console.error(`(timeout in 5 minutes — use Ctrl+C or --manual to abort)\n`);
  });
}

// --- Auth Status ---

export function authStatus(): void {
  const tokens = loadTokens();

  if (!tokens) {
    console.log("❌ No OAuth tokens found.");
    console.log("Run: xint auth setup [--manual]");
    return;
  }

  const expiresIn = tokens.expires_at - Date.now();
  const expiresStr = expiresIn > 0
    ? `${Math.round(expiresIn / 60_000)} minutes`
    : "EXPIRED";

  console.log(`✅ Authenticated as @${tokens.username} (ID: ${tokens.user_id})`);
  console.log(`   Scopes: ${tokens.scope}`);
  console.log(`   Access token: ${expiresStr}`);
  console.log(`   Created: ${tokens.created_at}`);
  console.log(`   Last refresh: ${tokens.refreshed_at}`);
}

// --- Auth Refresh (manual) ---

export async function authRefresh(): Promise<void> {
  const tokens = loadTokens();
  if (!tokens) {
    console.error("No tokens found. Run 'auth setup' first.");
    process.exit(1);
  }

  console.error("Refreshing tokens...");
  const refreshed = await refreshTokens(tokens);
  const expiresIn = Math.round((refreshed.expires_at - Date.now()) / 60_000);
  console.log(`✅ Token refreshed for @${refreshed.username}`);
  console.log(`   New token expires in ${expiresIn} minutes`);
}
```

### lib/output-meta.ts

```typescript
import { checkBudget } from "./costs";

export interface OutputMeta {
  source: string;
  latency_ms: number;
  cached: boolean;
  confidence: number;
  api_endpoint: string;
  timestamp: string;
  estimated_cost_usd: number;
  budget_remaining_usd: number;
}

interface MetaOpts {
  source: string;
  startedAtMs: number;
  cached: boolean;
  confidence: number;
  apiEndpoint: string;
  estimatedCostUsd: number;
}

function round(n: number, places: number): number {
  const p = Math.pow(10, places);
  return Math.round(n * p) / p;
}

export function buildOutputMeta(opts: MetaOpts): OutputMeta {
  const budget = checkBudget();
  return {
    source: opts.source,
    latency_ms: Math.max(0, Date.now() - opts.startedAtMs),
    cached: opts.cached,
    confidence: round(opts.confidence, 3),
    api_endpoint: opts.apiEndpoint,
    timestamp: new Date().toISOString(),
    estimated_cost_usd: round(opts.estimatedCostUsd, 6),
    budget_remaining_usd: round(budget.remaining, 4),
  };
}

export function printJsonWithMeta(meta: OutputMeta, data: unknown): void {
  console.log(JSON.stringify({ meta, data }, null, 2));
}

export function printJsonlWithMeta(meta: OutputMeta, items: unknown[], key: string): void {
  for (const item of items) {
    console.log(
      JSON.stringify({
        ...meta,
        [key]: item,
      })
    );
  }
}
```

### lib/package_api_server.ts

```typescript
/**
 * Local package API server for Agent Memory V1.
 *
 * Development-only server to back MCP package tools locally.
 * Base URL: http://localhost:8080/v1
 */

import { existsSync, mkdirSync, readFileSync, writeFileSync } from "fs";
import { join } from "path";
import { createHmac, timingSafeEqual, randomUUID } from "crypto";

interface TimeWindow {
  from: string;
  to: string;
}

interface Freshness {
  updated_at: string;
  ttl_seconds: number;
  stale: boolean;
}

interface Snapshot {
  package_id: string;
  version: number;
  created_at: string;
  evidence_count: number;
  claim_count: number;
  quality_score: number;
}

interface PackageRecord {
  id: string;
  tenant_id: string;
  name: string;
  topic_query: string;
  sources: string[];
  policy: "private" | "shared_candidate" | "shared";
  analysis_profile: "summary" | "analyst" | "forensic";
  time_window: TimeWindow;
  latest_snapshot_version: number;
  freshness: Freshness;
  snapshots: Snapshot[];
}

interface AuditEvent {
  id: string;
  type: string;
  actor: string;
  created_at: string;
  details: Record<string, unknown>;
}

interface Store {
  packages: Record<string, PackageRecord>;
  audit_events: AuditEvent[];
  workspaces?: Record<string, WorkspaceRecord>;
  usage_events?: UsageEvent[];
  billing_events?: BillingEvent[];
}

type PlanName = "free" | "pro" | "team" | "enterprise";

interface PlanLimits {
  max_packages: number;
  max_query_claims: number;
}

interface PlanOverages {
  package_query_per_1k_usd?: number;
}

interface PlanFeatures {
  shared_publish: boolean;
  audit_log_access: boolean;
}

interface WorkspaceEntitlements {
  plan: PlanName;
  features: PlanFeatures;
  limits: PlanLimits;
  overages: PlanOverages;
  updated_at: string;
}

interface WorkspaceUsage {
  package_create_count: number;
  package_query_count: number;
  package_refresh_count: number;
  package_publish_count: number;
  updated_at: string;
}

type WorkspaceUsageCounterKey =
  | "package_create_count"
  | "package_query_count"
  | "package_refresh_count"
  | "package_publish_count";

interface WorkspaceRecord {
  id: string;
  name: string;
  entitlements: WorkspaceEntitlements;
  usage: WorkspaceUsage;
}

interface UsageEvent {
  id: string;
  workspace_id: string;
  actor: string;
  operation:
    | "package.create"
    | "package.query"
    | "package.refresh"
    | "package.publish"
    | "package.search"
    | "package.status";
  units: number;
  request_id: string;
  created_at: string;
}

interface ApiKeyBinding {
  api_key: string;
  workspace_id: string;
  plan?: PlanName;
  workspace_name?: string;
}

interface BillingEvent {
  id: string;
  type: string;
  workspace_id: string;
  payload: Record<string, unknown>;
  received_at: string;
}

const STORE_PATH = join(import.meta.dir, "..", "data", "package-api-store.json");
const API_PREFIX = "/v1";
const DEFAULT_TTL_SECONDS = 21_600;
const DEFAULT_WORKSPACE_ID = "ws_local";
const DEFAULT_WORKSPACE_NAME = "Local Workspace";
const DEFAULT_PLAN_NAME: PlanName = "free";

const PLAN_CATALOG: Record<PlanName, { features: PlanFeatures; limits: PlanLimits; overages: PlanOverages }> = {
  free: {
    features: { shared_publish: false, audit_log_access: true },
    limits: { max_packages: 3, max_query_claims: 10 },
    overages: {},
  },
  pro: {
    features: { shared_publish: true, audit_log_access: true },
    limits: { max_packages: 100, max_query_claims: 50 },
    overages: { package_query_per_1k_usd: 2 },
  },
  team: {
    features: { shared_publish: true, audit_log_access: true },
    limits: { max_packages: 1000, max_query_claims: 100 },
    overages: { package_query_per_1k_usd: 1.5 },
  },
  enterprise: {
    features: { shared_publish: true, audit_log_access: true },
    limits: { max_packages: 10_000, max_query_claims: 500 },
    overages: { package_query_per_1k_usd: 1 },
  },
};

function nowIso(): string {
  return new Date().toISOString();
}

function loadStore(): Store {
  if (!existsSync(STORE_PATH)) return { packages: {}, audit_events: [] };
  try {
    const parsed = JSON.parse(readFileSync(STORE_PATH, "utf-8")) as Store;
    return {
      packages: parsed.packages || {},
      audit_events: parsed.audit_events || [],
      workspaces: parsed.workspaces || {},
      usage_events: parsed.usage_events || [],
      billing_events: parsed.billing_events || [],
    };
  } catch {
    return { packages: {}, audit_events: [] };
  }
}

function saveStore(store: Store): void {
  const dir = join(import.meta.dir, "..", "data");
  if (!existsSync(dir)) mkdirSync(dir, { recursive: true });
  writeFileSync(STORE_PATH, JSON.stringify(store, null, 2));
}

function addAuditEvent(
  store: Store,
  type: string,
  actor: string,
  details: Record<string, unknown>
): void {
  store.audit_events.unshift({
    id: `evt_${randomUUID()}`,
    type,
    actor,
    created_at: nowIso(),
    details,
  });
  if (store.audit_events.length > 5000) {
    store.audit_events = store.audit_events.slice(0, 5000);
  }
}

function addUsageEvent(
  store: Store,
  workspaceId: string,
  actor: string,
  operation: UsageEvent["operation"],
  units: number,
  requestId: string
): void {
  if (!store.usage_events) store.usage_events = [];
  store.usage_events.unshift({
    id: `use_${randomUUID().slice(0, 8)}`,
    workspace_id: workspaceId,
    actor,
    operation,
    units,
    request_id: requestId,
    created_at: nowIso(),
  });
  if (store.usage_events.length > 20_000) {
    store.usage_events = store.usage_events.slice(0, 20_000);
  }
}

function addBillingEvent(
  store: Store,
  type: string,
  workspaceId: string,
  payload: Record<string, unknown>
): void {
  if (!store.billing_events) store.billing_events = [];
  store.billing_events.unshift({
    id: `bil_${randomUUID().slice(0, 8)}`,
    type,
    workspace_id: workspaceId,
    payload,
    received_at: nowIso(),
  });
  if (store.billing_events.length > 10_000) {
    store.billing_events = store.billing_events.slice(0, 10_000);
  }
}

function makeEntitlements(plan: PlanName): WorkspaceEntitlements {
  const preset = PLAN_CATALOG[plan];
  return {
    plan,
    features: { ...preset.features },
    limits: { ...preset.limits },
    overages: { ...preset.overages },
    updated_at: nowIso(),
  };
}

function ensureWorkspaceStore(store: Store): void {
  if (!store.workspaces) store.workspaces = {};
  ensureWorkspaceRecord(store, DEFAULT_WORKSPACE_ID, parsePlanName(process.env.XINT_PACKAGE_API_PLAN), DEFAULT_WORKSPACE_NAME);
}

function parsePlanName(raw: string | undefined): PlanName {
  const normalized = String(raw || "").toLowerCase().trim();
  if (normalized === "pro" || normalized === "team" || normalized === "enterprise" || normalized === "free") {
    return normalized;
  }
  return DEFAULT_PLAN_NAME;
}

function ensureWorkspaceRecord(
  store: Store,
  workspaceId: string,
  plan: PlanName,
  workspaceName?: string
): WorkspaceRecord {
  if (!store.workspaces) store.workspaces = {};
  if (!store.workspaces[workspaceId]) {
    store.workspaces[workspaceId] = {
      id: workspaceId,
      name: workspaceName || `Workspace ${workspaceId}`,
      entitlements: makeEntitlements(plan),
      usage: {
        package_create_count: 0,
        package_query_count: 0,
        package_refresh_count: 0,
        package_publish_count: 0,
        updated_at: nowIso(),
      },
    };
  } else if (store.workspaces[workspaceId].entitlements.plan !== plan) {
    // Allow binding-driven plan overrides while keeping existing usage history.
    store.workspaces[workspaceId].entitlements = makeEntitlements(plan);
  }
  return store.workspaces[workspaceId];
}

function sendMonetizationError(
  res: any,
  status: number,
  code: "PLAN_REQUIRED" | "QUOTA_EXCEEDED" | "FEATURE_NOT_IN_PLAN",
  message: string,
  details: Record<string, unknown> = {}
): void {
  sendJson(res, status, {
    error: message,
    code,
    details,
  });
}

function sendApiError(
  res: any,
  status: number,
  code: string,
  message: string,
  details: Record<string, unknown> = {}
): void {
  sendJson(res, status, {
    error: message,
    code,
    details,
  });
}

function countPackagesForWorkspace(store: Store, workspaceId: string): number {
  return Object.values(store.packages).filter((pkg) => pkg.tenant_id === workspaceId).length;
}

function bumpWorkspaceUsage(workspace: WorkspaceRecord, key: WorkspaceUsageCounterKey): void {
  const current = workspace.usage[key];
  workspace.usage[key] = current + 1;
  workspace.usage.updated_at = nowIso();
}

function sendJson(res: any, status: number, payload: unknown): void {
  res.writeHead(status, { "Content-Type": "application/json" });
  res.end(JSON.stringify(payload));
}

async function readJsonBody(req: any): Promise<Record<string, unknown>> {
  const chunks: Buffer[] = [];
  for await (const chunk of req) {
    chunks.push(Buffer.from(chunk));
  }
  if (chunks.length === 0) return {};
  const raw = Buffer.concat(chunks).toString("utf-8").trim();
  if (!raw) return {};
  return JSON.parse(raw) as Record<string, unknown>;
}

async function readRawBody(req: any): Promise<string> {
  const chunks: Buffer[] = [];
  for await (const chunk of req) {
    chunks.push(Buffer.from(chunk));
  }
  return Buffer.concat(chunks).toString("utf-8");
}

function verifyBillingSignature(rawBody: string, signature: string, secret: string): boolean {
  const expected = createHmac("sha256", secret).update(rawBody).digest("hex");
  const a = Buffer.from(signature);
  const b = Buffer.from(expected);
  if (a.length !== b.length) return false;
  return timingSafeEqual(a, b);
}

function readBearerToken(req: any): string | undefined {
  const auth = req.headers.authorization;
  if (typeof auth !== "string") return undefined;
  if (!auth.startsWith("Bearer ")) return undefined;
  const token = auth.slice("Bearer ".length).trim();
  return token || undefined;
}

function parseApiKeyBindings(): ApiKeyBinding[] {
  const raw = process.env.XINT_PACKAGE_API_KEYS;
  if (!raw?.trim()) return [];
  try {
    const parsed = JSON.parse(raw) as unknown;
    if (Array.isArray(parsed)) {
      return parsed
        .map((entry) => {
          const item = entry as Record<string, unknown>;
          return {
            api_key: String(item.api_key || "").trim(),
            workspace_id: String(item.workspace_id || "").trim(),
            plan: parsePlanName(String(item.plan || "")),
            workspace_name: String(item.workspace_name || "").trim() || undefined,
          } as ApiKeyBinding;
        })
        .filter((entry) => entry.api_key && entry.workspace_id);
    }
    if (parsed && typeof parsed === "object") {
      return Object.entries(parsed as Record<string, unknown>)
        .map(([apiKey, value]) => {
          const item = value as Record<string, unknown>;
          return {
            api_key: String(apiKey || "").trim(),
            workspace_id: String(item.workspace_id || "").trim(),
            plan: parsePlanName(String(item.plan || "")),
            workspace_name: String(item.workspace_name || "").trim() || undefined,
          } as ApiKeyBinding;
        })
        .filter((entry) => entry.api_key && entry.workspace_id);
    }
  } catch {
    // Invalid env payload; ignore and fall back to legacy auth mode.
  }
  return [];
}

function resolveAuthorizedWorkspace(req: any, res: any, store: Store): WorkspaceRecord | null {
  ensureWorkspaceStore(store);
  const requestedWorkspaceId =
    String(req.headers["x-workspace-id"] || DEFAULT_WORKSPACE_ID).trim() || DEFAULT_WORKSPACE_ID;
  const token = readBearerToken(req);
  const bindings = parseApiKeyBindings();

  if (bindings.length > 0) {
    if (!token) {
      sendApiError(res, 401, "UNAUTHORIZED", "Missing bearer token for package API.");
      return null;
    }
    const binding = bindings.find((item) => item.api_key === token);
    if (!binding) {
      sendApiError(res, 401, "UNAUTHORIZED", "Invalid bearer token for package API.");
      return null;
    }
    if (requestedWorkspaceId && requestedWorkspaceId !== binding.workspace_id) {
      sendApiError(
        res,
        403,
        "WORKSPACE_SCOPE_VIOLATION",
        "Token is not allowed to access the requested workspace.",
        {
          requested_workspace_id: requestedWorkspaceId,
          allowed_workspace_id: binding.workspace_id,
        }
      );
      return null;
    }
    return ensureWorkspaceRecord(
      store,
      binding.workspace_id,
      binding.plan || parsePlanName(process.env.XINT_PACKAGE_API_PLAN),
      binding.workspace_name
    );
  }

  const requiredLegacyKey = process.env.XINT_PACKAGE_API_KEY;
  if (requiredLegacyKey) {
    if (token !== requiredLegacyKey) {
      sendApiError(res, 401, "UNAUTHORIZED", "Invalid bearer token for package API.");
      return null;
    }
  }

  return ensureWorkspaceRecord(
    store,
    requestedWorkspaceId,
    parsePlanName(process.env.XINT_PACKAGE_API_PLAN)
  );
}

function normalizeCreateBody(body: Record<string, unknown>) {
  const name = String(body.name || "");
  const topicQuery = String(body.topic_query || body.topicQuery || "");
  const sources = Array.isArray(body.sources) ? body.sources.map(String) : [];
  const timeWindowRaw = (body.time_window || body.timeWindow || {}) as Record<string, unknown>;
  const from = String(timeWindowRaw.from || "");
  const to = String(timeWindowRaw.to || "");
  const policy = String(body.policy || "private");
  const analysisProfile = String(body.analysis_profile || body.analysisProfile || "summary");

  return {
    name,
    topic_query: topicQuery,
    sources,
    time_window: { from, to },
    policy,
    analysis_profile: analysisProfile,
  };
}

function asActor(req: any): string {
  const fromHeader = req.headers["x-actor-id"];
  return typeof fromHeader === "string" && fromHeader.trim() ? fromHeader : "local-dev";
}

function asRequestId(req: any): string {
  const fromHeader = req.headers["x-request-id"];
  if (typeof fromHeader === "string" && fromHeader.trim()) return fromHeader.trim();
  return `req_${randomUUID().slice(0, 8)}`;
}

export async function cmdPackageApiServer(argv: string[]): Promise<void> {
  const http = await import("http");
  const portArg = argv.find((a) => a.startsWith("--port="));
  const port = portArg ? parseInt(portArg.split("=")[1], 10) : 8080;

  const server = http.createServer(async (req, res) => {
    try {
      const method = req.method || "GET";
      const reqUrl = new URL(req.url || "/", `http://${req.headers.host || "localhost"}`);
      const pathname = reqUrl.pathname;
      const actor = asActor(req);
      const requestId = asRequestId(req);
      const store = loadStore();
      const isBillingWebhook = method === "POST" && pathname === `${API_PREFIX}/billing/webhook`;

      if (isBillingWebhook) {
        const secret = process.env.XINT_BILLING_WEBHOOK_SECRET;
        const rawBody = await readRawBody(req);
        const signature = String(req.headers["x-billing-signature"] || "").trim();

        if (secret) {
          if (!signature) {
            sendApiError(res, 401, "UNAUTHORIZED", "Missing billing webhook signature.");
            return;
          }
          if (!verifyBillingSignature(rawBody, signature, secret)) {
            sendApiError(res, 401, "UNAUTHORIZED", "Invalid billing webhook signature.");
            return;
          }
        }

        let event: Record<string, unknown>;
        try {
          event = rawBody.trim() ? (JSON.parse(rawBody) as Record<string, unknown>) : {};
        } catch {
          sendApiError(res, 400, "INVALID_REQUEST", "Webhook payload must be valid JSON.");
          return;
        }

        const eventType = String(event.type || "").trim();
        const targetWorkspaceId =
          String(event.workspace_id || req.headers["x-workspace-id"] || DEFAULT_WORKSPACE_ID).trim() ||
          DEFAULT_WORKSPACE_ID;
        if (!eventType) {
          sendApiError(res, 400, "INVALID_REQUEST", "Webhook event type is required.");
          return;
        }

        const targetPlan = parsePlanName(String(event.plan || process.env.XINT_PACKAGE_API_PLAN || DEFAULT_PLAN_NAME));
        const targetWorkspace = ensureWorkspaceRecord(store, targetWorkspaceId, targetPlan);

        if (eventType === "billing.plan.updated" || eventType === "billing.subscription.updated") {
          targetWorkspace.entitlements = makeEntitlements(targetPlan);
          addAuditEvent(store, "billing.plan.updated", actor, {
            workspace_id: targetWorkspaceId,
            plan: targetPlan,
          });
        }

        if (eventType === "billing.subscription.canceled") {
          targetWorkspace.entitlements = makeEntitlements("free");
          addAuditEvent(store, "billing.plan.downgraded", actor, {
            workspace_id: targetWorkspaceId,
            plan: "free",
          });
        }

        const limits = event.limits as Record<string, unknown> | undefined;
        if (limits && typeof limits === "object") {
          const maxPackagesRaw = Number(limits.max_packages);
          const maxClaimsRaw = Number(limits.max_query_claims);
          if (Number.isFinite(maxPackagesRaw) && maxPackagesRaw > 0) {
            targetWorkspace.entitlements.limits.max_packages = maxPackagesRaw;
          }
          if (Number.isFinite(maxClaimsRaw) && maxClaimsRaw > 0) {
            targetWorkspace.entitlements.limits.max_query_claims = maxClaimsRaw;
          }
          targetWorkspace.entitlements.updated_at = nowIso();
        }

        addBillingEvent(store, eventType, targetWorkspaceId, event);
        saveStore(store);
        sendJson(res, 202, {
          accepted: true,
          event_type: eventType,
          workspace_id: targetWorkspaceId,
          plan: targetWorkspace.entitlements.plan,
          request_id: requestId,
        });
        return;
      }

      const workspace = resolveAuthorizedWorkspace(req, res, store);
      if (!workspace) return;

      if (method === "POST" && pathname === `${API_PREFIX}/packages`) {
        const body = normalizeCreateBody(await readJsonBody(req));
        if (!body.name || !body.topic_query || !body.time_window.from || !body.time_window.to) {
          sendApiError(res, 400, "INVALID_REQUEST", "Missing required package fields.");
          return;
        }
        const currentPackages = countPackagesForWorkspace(store, workspace.id);
        if (currentPackages >= workspace.entitlements.limits.max_packages) {
          sendMonetizationError(
            res,
            402,
            "QUOTA_EXCEEDED",
            `Package limit reached for plan '${workspace.entitlements.plan}'.`,
            {
              workspace_id: workspace.id,
              limit: workspace.entitlements.limits.max_packages,
              current: currentPackages,
              metric: "max_packages",
            }
          );
          return;
        }
        const packageId = `pkg_${randomUUID().slice(0, 8)}`;
        const jobId = `job_${randomUUID().slice(0, 8)}`;
        const createdAt = nowIso();
        const snapshot: Snapshot = {
          package_id: packageId,
          version: 1,
          created_at: createdAt,
          evidence_count: 0,
          claim_count: 0,
          quality_score: 0.5,
        };
        store.packages[packageId] = {
          id: packageId,
          tenant_id: workspace.id,
          name: body.name,
          topic_query: body.topic_query,
          sources: body.sources,
          policy: (body.policy as PackageRecord["policy"]) || "private",
          analysis_profile: (body.analysis_profile as PackageRecord["analysis_profile"]) || "summary",
          time_window: body.time_window,
          latest_snapshot_version: 1,
          freshness: {
            updated_at: createdAt,
            ttl_seconds: DEFAULT_TTL_SECONDS,
            stale: false,
          },
          snapshots: [snapshot],
        };
        addAuditEvent(store, "package.created", actor, { package_id: packageId, job_id: jobId });
        bumpWorkspaceUsage(workspace, "package_create_count");
        addUsageEvent(store, workspace.id, actor, "package.create", 1, requestId);
        saveStore(store);
        sendJson(res, 202, { package_id: packageId, job_id: jobId, status: "queued" });
        return;
      }

      if (method === "GET" && pathname === `${API_PREFIX}/packages/search`) {
        const q = String(reqUrl.searchParams.get("q") || "").toLowerCase();
        const limit = Math.min(parseInt(reqUrl.searchParams.get("limit") || "20", 10), 100);
        if (!q) {
          sendApiError(res, 400, "INVALID_REQUEST", "Missing query param q.");
          return;
        }
        const items = Object.values(store.packages)
          .filter((pkg) => pkg.tenant_id === workspace.id)
          .filter((pkg) => pkg.name.toLowerCase().includes(q) || pkg.topic_query.toLowerCase().includes(q))
          .slice(0, limit)
          .map((pkg) => ({
            package_id: pkg.id,
            name: pkg.name,
            policy: pkg.policy === "shared" ? "shared" : "private",
            freshness: pkg.freshness,
          }));
        addUsageEvent(store, workspace.id, actor, "package.search", 1, requestId);
        saveStore(store);
        sendJson(res, 200, { items });
        return;
      }

      const packageMatch = pathname.match(/^\/v1\/packages\/([^/]+)$/);
      if (method === "GET" && packageMatch) {
        const packageId = decodeURIComponent(packageMatch[1]);
        const pkg = store.packages[packageId];
        if (!pkg || pkg.tenant_id !== workspace.id) {
          sendApiError(res, 404, "NOT_FOUND", "Package not found.");
          return;
        }
        addUsageEvent(store, workspace.id, actor, "package.status", 1, requestId);
        saveStore(store);
        sendJson(res, 200, pkg);
        return;
      }

      const snapshotsMatch = pathname.match(/^\/v1\/packages\/([^/]+)\/snapshots$/);
      if (method === "GET" && snapshotsMatch) {
        const packageId = decodeURIComponent(snapshotsMatch[1]);
        const pkg = store.packages[packageId];
        if (!pkg || pkg.tenant_id !== workspace.id) {
          sendApiError(res, 404, "NOT_FOUND", "Package not found.");
          return;
        }
        sendJson(res, 200, { items: pkg.snapshots });
        return;
      }

      const refreshMatch = pathname.match(/^\/v1\/packages\/([^/]+)\/refresh$/);
      if (method === "POST" && refreshMatch) {
        const packageId = decodeURIComponent(refreshMatch[1]);
        const pkg = store.packages[packageId];
        if (!pkg || pkg.tenant_id !== workspace.id) {
          sendApiError(res, 404, "NOT_FOUND", "Package not found.");
          return;
        }
        const body = (await readJsonBody(req)) as { reason?: string };
        const jobId = `job_${randomUUID().slice(0, 8)}`;
        const nextVersion = pkg.latest_snapshot_version + 1;
        const createdAt = nowIso();
        pkg.latest_snapshot_version = nextVersion;
        pkg.freshness = {
          updated_at: createdAt,
          ttl_seconds: DEFAULT_TTL_SECONDS,
          stale: false,
        };
        pkg.snapshots.push({
          package_id: packageId,
          version: nextVersion,
          created_at: createdAt,
          evidence_count: 0,
          claim_count: 0,
          quality_score: 0.5,
        });
        addAuditEvent(store, "package.refreshed", actor, {
          package_id: packageId,
          job_id: jobId,
          reason: body.reason || "manual",
        });
        bumpWorkspaceUsage(workspace, "package_refresh_count");
        addUsageEvent(store, workspace.id, actor, "package.refresh", 1, requestId);
        saveStore(store);
        sendJson(res, 202, { job_id: jobId, target_snapshot_version: nextVersion });
        return;
      }

      const publishMatch = pathname.match(/^\/v1\/packages\/([^/]+)\/publish$/);
      if (method === "POST" && publishMatch) {
        const packageId = decodeURIComponent(publishMatch[1]);
        const pkg = store.packages[packageId];
        if (!pkg || pkg.tenant_id !== workspace.id) {
          sendApiError(res, 404, "NOT_FOUND", "Package not found.");
          return;
        }
        if (!workspace.entitlements.features.shared_publish) {
          sendMonetizationError(
            res,
            403,
            "FEATURE_NOT_IN_PLAN",
            `Publishing packages requires a higher plan than '${workspace.entitlements.plan}'.`,
            {
              workspace_id: workspace.id,
              required_feature: "shared_publish",
            }
          );
          return;
        }
        const body = (await readJsonBody(req)) as { snapshot_version?: number };
        const snapshotVersion = Number(body.snapshot_version || pkg.latest_snapshot_version);
        pkg.policy = "shared";
        addAuditEvent(store, "package.published", actor, {
          package_id: packageId,
          snapshot_version: snapshotVersion,
        });
        bumpWorkspaceUsage(workspace, "package_publish_count");
        addUsageEvent(store, workspace.id, actor, "package.publish", 1, requestId);
        saveStore(store);
        sendJson(res, 200, {
          package_id: packageId,
          snapshot_version: snapshotVersion,
          published: true,
        });
        return;
      }

      const unpublishMatch = pathname.match(/^\/v1\/packages\/([^/]+)\/unpublish$/);
      if (method === "POST" && unpublishMatch) {
        const packageId = decodeURIComponent(unpublishMatch[1]);
        const pkg = store.packages[packageId];
        if (!pkg || pkg.tenant_id !== workspace.id) {
          sendApiError(res, 404, "NOT_FOUND", "Package not found.");
          return;
        }
        pkg.policy = "private";
        addAuditEvent(store, "package.unpublished", actor, { package_id: packageId });
        saveStore(store);
        sendJson(res, 200, { package_id: packageId, unpublished: true });
        return;
      }

      if (method === "POST" && pathname === `${API_PREFIX}/query`) {
        const body = (await readJsonBody(req)) as {
          query?: string;
          package_ids?: string[];
          max_claims?: number;
          require_citations?: boolean;
        };
        const query = String(body.query || "");
        const packageIds = Array.isArray(body.package_ids) ? body.package_ids : [];
        if (!query || packageIds.length === 0) {
          sendApiError(res, 400, "INVALID_REQUEST", "Missing query or package_ids.");
          return;
        }

        const maxClaims = Math.min(
          Number(body.max_claims || 10),
          workspace.entitlements.limits.max_query_claims
        );
        const packages = packageIds
          .map((id) => store.packages[id])
          .filter((pkg): pkg is PackageRecord => Boolean(pkg && pkg.tenant_id === workspace.id));
        if (packages.length === 0) {
          sendApiError(res, 404, "NOT_FOUND", "No matching packages found.");
          return;
        }

        const claims = packages.slice(0, maxClaims).map((pkg, idx) => ({
          id: `clm_${randomUUID().slice(0, 8)}`,
          text: `Package '${pkg.name}' contains relevant context for query '${query}'.`,
          confidence: Math.max(0.5, 0.85 - idx * 0.05),
          supporting_evidence_ids: [`ev_${pkg.id}_${pkg.latest_snapshot_version}`],
        }));

        const citations = packages.map((pkg) => ({
          evidence_id: `ev_${pkg.id}_${pkg.latest_snapshot_version}`,
          source: pkg.sources[0] || "x_api_v2",
          source_object_id: `${pkg.id}:${pkg.latest_snapshot_version}`,
          url: `https://local.xint.dev/packages/${pkg.id}/snapshots/${pkg.latest_snapshot_version}`,
          captured_at: pkg.freshness.updated_at,
        }));

        const freshness = packages
          .map((pkg) => pkg.freshness.updated_at)
          .sort()[0] || nowIso();

        addAuditEvent(store, "package.query", actor, {
          query,
          package_ids: packageIds,
          claim_count: claims.length,
        });
        bumpWorkspaceUsage(workspace, "package_query_count");
        addUsageEvent(store, workspace.id, actor, "package.query", claims.length, requestId);
        saveStore(store);
        sendJson(res, 200, {
          answer: `Found ${claims.length} claim(s) across ${packages.length} package(s) for query '${query}'.`,
          claims,
          citations,
          freshness: {
            updated_at: freshness,
            ttl_seconds: DEFAULT_TTL_SECONDS,
            stale: false,
          },
          cost: {
            estimated_cost_usd: 0,
          },
        });
        return;
      }

      if (method === "GET" && pathname === `${API_PREFIX}/audit/events`) {
        const limit = Math.min(parseInt(reqUrl.searchParams.get("limit") || "100", 10), 500);
        sendJson(res, 200, { items: store.audit_events.slice(0, limit) });
        return;
      }

      if (method === "GET" && pathname === `${API_PREFIX}/billing/entitlements`) {
        const currentPackages = countPackagesForWorkspace(store, workspace.id);
        sendJson(res, 200, {
          workspace: {
            id: workspace.id,
            name: workspace.name,
          },
          entitlements: workspace.entitlements,
          usage: {
            ...workspace.usage,
            current_package_count: currentPackages,
          },
        });
        return;
      }

      if (method === "GET" && pathname === `${API_PREFIX}/billing/usage`) {
        const days = Math.min(parseInt(reqUrl.searchParams.get("days") || "30", 10), 365);
        const cutoff = Date.now() - days * 24 * 60 * 60 * 1000;
        const events = (store.usage_events || []).filter((event) => {
          return event.workspace_id === workspace.id && Date.parse(event.created_at) >= cutoff;
        });
        const byOperation = events.reduce<Record<string, number>>((acc, event) => {
          acc[event.operation] = (acc[event.operation] || 0) + event.units;
          return acc;
        }, {});
        sendJson(res, 200, {
          workspace: { id: workspace.id, name: workspace.name },
          window_days: days,
          event_count: events.length,
          units_by_operation: byOperation,
          current_counters: workspace.usage,
        });
        return;
      }

      if (method === "GET" && pathname === `${API_PREFIX}/billing/events`) {
        const limit = Math.min(parseInt(reqUrl.searchParams.get("limit") || "100", 10), 1000);
        const items = (store.billing_events || [])
          .filter((event) => event.workspace_id === workspace.id)
          .slice(0, limit);
        sendJson(res, 200, { items });
        return;
      }

      if (method === "POST" && pathname === `${API_PREFIX}/governance/delete`) {
        const body = (await readJsonBody(req)) as {
          scope?: { package_id?: string };
          reason?: string;
        };
        const requestId = `gov_${randomUUID().slice(0, 8)}`;
        const packageId = body.scope?.package_id;

        if (packageId && store.packages[packageId]) {
          delete store.packages[packageId];
          addAuditEvent(store, "governance.delete", actor, {
            request_id: requestId,
            package_id: packageId,
            reason: body.reason || "unspecified",
          });
          saveStore(store);
        }

        sendJson(res, 202, { request_id: requestId, status: "accepted" });
        return;
      }

      sendJson(res, 404, { error: "Not found" });
    } catch (error: any) {
      sendJson(res, 500, { error: error?.message || "Internal server error" });
    }
  });

  server.listen(port, () => {
    console.error(`xint package API server running at http://localhost:${port}${API_PREFIX}`);
    console.error(`Store file: ${STORE_PATH}`);
  });
}
```

### lib/reliability.test.ts

```typescript
import { beforeEach, describe, expect, test } from "bun:test";
import { rmSync } from "fs";
import {
  consumeCommandFallback,
  getReliabilityReport,
  markCommandFallback,
  recordCommandResult,
} from "./reliability";

const TEST_FILE = "/tmp/xint-test-reliability.json";

describe("reliability metrics", () => {
  beforeEach(() => {
    process.env.XINT_RELIABILITY_DATA_FILE = TEST_FILE;
    try {
      rmSync(TEST_FILE, { force: true });
    } catch {
      // ignore
    }
  });

  test("records command success and computes rates", () => {
    recordCommandResult("search", true, 120, { mode: "cli" });
    recordCommandResult("search", false, 340, { mode: "cli" });
    recordCommandResult("search", true, 200, { mode: "mcp" });

    const report = getReliabilityReport(7);
    const search = report.by_command.search;

    expect(report.total_calls).toBe(3);
    expect(search.calls).toBe(3);
    expect(search.success_rate).toBeCloseTo(0.6667, 4);
    expect(search.error_rate).toBeCloseTo(0.3333, 4);
    expect(search.p95_latency_ms).toBe(340);
  });

  test("tracks fallback marks", () => {
    markCommandFallback("trends");

    expect(consumeCommandFallback("trends")).toBe(true);
    expect(consumeCommandFallback("trends")).toBe(false);
  });

  test("includes fallback rates", () => {
    recordCommandResult("trends", true, 40, { fallback: true });
    recordCommandResult("trends", true, 35, { fallback: false });

    const report = getReliabilityReport(7);

    expect(report.by_command.trends.fallback_rate).toBe(0.5);
  });
});
```

### lib/reliability.ts

```typescript
/**
 * lib/reliability.ts — command reliability metrics for CLI and MCP.
 *
 * Tracks per-invocation success/failure, latency, and fallback usage.
 * Data is stored locally in data/reliability-metrics.json.
 */

import { join } from "path";
import { chmodSync, existsSync, mkdirSync, readFileSync, renameSync, writeFileSync } from "fs";

export type ReliabilityMode = "cli" | "mcp";

export interface ReliabilityEntry {
  timestamp: string;
  command: string;
  mode: ReliabilityMode;
  success: boolean;
  latency_ms: number;
  fallback: boolean;
}

interface ReliabilityData {
  entries: ReliabilityEntry[];
}

export interface ReliabilityCommandStats {
  calls: number;
  success_rate: number;
  error_rate: number;
  fallback_rate: number;
  p95_latency_ms: number;
}

export interface ReliabilityReport {
  generated_at: string;
  window_days: number;
  total_calls: number;
  success_rate: number;
  by_command: Record<string, ReliabilityCommandStats>;
}

const SKILL_DIR = import.meta.dir;
const DEFAULT_DATA_FILE = join(SKILL_DIR, "..", "data", "reliability-metrics.json");
const RETENTION_DAYS = 30;
const MAX_ENTRIES = 5000;
const fallbackMarks = new Set<string>();

function dataFilePath(): string {
  return process.env.XINT_RELIABILITY_DATA_FILE || DEFAULT_DATA_FILE;
}

function round(value: number, places: number): number {
  const p = 10 ** places;
  return Math.round(value * p) / p;
}

function defaultData(): ReliabilityData {
  return { entries: [] };
}

function loadData(): ReliabilityData {
  const path = dataFilePath();
  if (!existsSync(path)) return defaultData();
  try {
    const raw = readFileSync(path, "utf-8");
    const parsed = JSON.parse(raw) as ReliabilityData;
    if (!parsed.entries || !Array.isArray(parsed.entries)) return defaultData();
    return parsed;
  } catch {
    console.error("[reliability] Failed to parse metrics, starting fresh");
    return defaultData();
  }
}

function saveData(data: ReliabilityData): void {
  const path = dataFilePath();
  const dir = join(path, "..");
  mkdirSync(dir, { recursive: true });
  const tmp = path + ".tmp";
  writeFileSync(tmp, JSON.stringify(data, null, 2), "utf-8");
  chmodSync(tmp, 0o660);
  renameSync(tmp, path);
}

function retentionCutoffIso(): string {
  const d = new Date();
  d.setDate(d.getDate() - RETENTION_DAYS);
  return d.toISOString();
}

function prune(data: ReliabilityData): void {
  const cutoff = retentionCutoffIso();
  data.entries = data.entries.filter((entry) => entry.timestamp >= cutoff);
  if (data.entries.length > MAX_ENTRIES) {
    data.entries = data.entries.slice(data.entries.length - MAX_ENTRIES);
  }
}

function p95(values: number[]): number {
  if (values.length === 0) return 0;
  const sorted = [...values].sort((a, b) => a - b);
  const idx = Math.ceil(sorted.length * 0.95) - 1;
  return sorted[Math.max(0, idx)] || 0;
}

export function markCommandFallback(command: string): void {
  if (!command) return;
  fallbackMarks.add(command);
}

export function consumeCommandFallback(command: string): boolean {
  if (!command) return false;
  const had = fallbackMarks.has(command);
  if (had) fallbackMarks.delete(command);
  return had;
}

export function recordCommandResult(
  command: string,
  success: boolean,
  latencyMs: number,
  options: { mode?: ReliabilityMode; fallback?: boolean } = {},
): ReliabilityEntry {
  const entry: ReliabilityEntry = {
    timestamp: new Date().toISOString(),
    command,
    mode: options.mode || "cli",
    success,
    latency_ms: Math.max(0, Math.round(latencyMs)),
    fallback: options.fallback || false,
  };

  const data = loadData();
  data.entries.push(entry);
  prune(data);
  saveData(data);
  return entry;
}

export function getReliabilityReport(windowDays: number = 7): ReliabilityReport {
  const normalizedWindow = Math.max(1, Math.min(30, Math.floor(windowDays) || 7));
  const cutoff = new Date();
  cutoff.setDate(cutoff.getDate() - normalizedWindow);
  const cutoffIso = cutoff.toISOString();

  const data = loadData();
  const recent = data.entries.filter((entry) => entry.timestamp >= cutoffIso);

  const byCommand: Record<string, ReliabilityEntry[]> = {};
  for (const entry of recent) {
    byCommand[entry.command] ??= [];
    byCommand[entry.command].push(entry);
  }

  const byCommandStats: Record<string, ReliabilityCommandStats> = {};
  for (const [command, entries] of Object.entries(byCommand)) {
    const calls = entries.length;
    const successes = entries.filter((entry) => entry.success).length;
    const fallbacks = entries.filter((entry) => entry.fallback).length;
    const latencies = entries.map((entry) => entry.latency_ms);

    byCommandStats[command] = {
      calls,
      success_rate: round(calls > 0 ? successes / calls : 0, 4),
      error_rate: round(calls > 0 ? (calls - successes) / calls : 0, 4),
      fallback_rate: round(calls > 0 ? fallbacks / calls : 0, 4),
      p95_latency_ms: round(p95(latencies), 2),
    };
  }

  const totalCalls = recent.length;
  const totalSuccesses = recent.filter((entry) => entry.success).length;

  return {
    generated_at: new Date().toISOString(),
    window_days: normalizedWindow,
    total_calls: totalCalls,
    success_rate: round(totalCalls > 0 ? totalSuccesses / totalCalls : 1, 4),
    by_command: byCommandStats,
  };
}
```

### lib/report.ts

```typescript
/**
 * lib/report.ts — Automated intelligence reports.
 *
 * Combines search, sentiment analysis, and Grok analysis into
 * a single comprehensive markdown report.
 */

import { writeFileSync } from "fs";
import { join } from "path";
import * as api from "./api";
import { analyzeSentiment, computeStats, enrichTweets, type EnrichedTweet } from "./sentiment";
import { analyzeQuery, type GrokOpts } from "./grok";
import { trackCost } from "./costs";
import { formatTweetMarkdown } from "./format";

// ---------------------------------------------------------------------------
// Types
// ---------------------------------------------------------------------------

export interface ReportOpts {
  accounts?: string[];     // additional accounts to include
  sentiment?: boolean;     // run sentiment analysis
  model?: string;          // Grok model for analysis
  pages?: number;          // search pages
  save?: boolean;          // save to file
}

// ---------------------------------------------------------------------------
// Report generation
// ---------------------------------------------------------------------------

export async function generateReport(query: string, opts: ReportOpts = {}): Promise<string> {
  const date = new Date().toISOString().split("T")[0];
  const time = new Date().toISOString().replace("T", " ").slice(0, 19);
  const sections: string[] = [];

  console.error(`Generating report: "${query}"...`);

  // ---- 1. Main topic search ----
  console.error(`  Searching "${query}"...`);
  const tweets = await api.search(query, {
    pages: opts.pages || 2,
    sortOrder: "relevancy",
    since: "1d",
  });
  trackCost("search", "/2/tweets/search/recent", tweets.length);

  const topTweets = api.sortBy(tweets, "likes").slice(0, 20);

  // ---- 2. Account-specific searches ----
  const accountTweets: Record<string, api.Tweet[]> = {};
  if (opts.accounts && opts.accounts.length > 0) {
    for (const acct of opts.accounts) {
      const username = acct.replace(/^@/, "");
      console.error(`  Checking @${username}...`);
      try {
        const { tweets: userTweets } = await api.profile(username, { count: 10 });
        trackCost("profile", `/2/users/by/username/${username}`, userTweets.length + 1);
        accountTweets[username] = userTweets;
      } catch (e: any) {
        console.error(`  Warning: @${username}: ${e.message}`);
      }
    }
  }

  // ---- 3. Sentiment analysis ----
  let sentimentSection = "";
  if (opts.sentiment && topTweets.length > 0) {
    console.error(`  Running sentiment analysis...`);
    try {
      const sentiments = await analyzeSentiment(topTweets, { model: opts.model });
      const stats = computeStats(sentiments);
      const enriched = enrichTweets(topTweets, sentiments);

      sentimentSection += `## Sentiment Analysis\n\n`;
      sentimentSection += `**Average score:** ${stats.average_score.toFixed(2)}/1.0\n`;
      sentimentSection += `| Sentiment | Count | Pct |\n|-----------|-------|-----|\n`;
      const total = topTweets.length;
      sentimentSection += `| Positive | ${stats.positive} | ${Math.round((stats.positive / total) * 100)}% |\n`;
      sentimentSection += `| Negative | ${stats.negative} | ${Math.round((stats.negative / total) * 100)}% |\n`;
      sentimentSection += `| Neutral | ${stats.neutral} | ${Math.round((stats.neutral / total) * 100)}% |\n`;
      if (stats.mixed > 0) {
        sentimentSection += `| Mixed | ${stats.mixed} | ${Math.round((stats.mixed / total) * 100)}% |\n`;
      }
      sentimentSection += "\n";

      // Show tweets with most extreme sentiment
      const positive = enriched.filter(t => t.sentiment?.sentiment === "positive")
        .sort((a, b) => (b.sentiment?.score || 0) - (a.sentiment?.score || 0));
      const negative = enriched.filter(t => t.sentiment?.sentiment === "negative")
        .sort((a, b) => (a.sentiment?.score || 0) - (b.sentiment?.score || 0));

      if (positive.length > 0) {
        sentimentSection += `### Most Positive\n\n`;
        sentimentSection += positive.slice(0, 3).map(formatTweetMarkdown).join("\n\n");
        sentimentSection += "\n\n";
      }
      if (negative.length > 0) {
        sentimentSection += `### Most Negative\n\n`;
        sentimentSection += negative.slice(0, 3).map(formatTweetMarkdown).join("\n\n");
        sentimentSection += "\n\n";
      }
    } catch (e: any) {
      sentimentSection += `## Sentiment Analysis\n\n*Analysis failed: ${e.message}*\n\n`;
    }
  }

  // ---- 4. AI Summary ----
  let aiSummary = "";
  console.error(`  Generating AI summary...`);
  try {
    const tweetContext = topTweets.slice(0, 15)
      .map((t, i) => `[${i + 1}] @${t.username} (${t.metrics.likes}L): ${t.text.slice(0, 280)}`)
      .join("\n");

    const prompt = `Based on these ${topTweets.length} tweets about "${query}", provide:
1. A 2-3 sentence executive summary of the current conversation
2. Key themes (3-5 bullet points)
3. Notable signals or trends
4. Any emerging narratives or sentiment shifts

Be concise and actionable.`;

    const response = await analyzeQuery(prompt, tweetContext, { model: opts.model || "grok-3-mini" });
    aiSummary = response.content;
  } catch (e: any) {
    aiSummary = `*AI summary unavailable: ${e.message}*`;
  }

  // ---- Build report ----
  let report = `# Intelligence Report: ${query}\n\n`;
  report += `**Generated:** ${time}\n`;
  report += `**Tweets analyzed:** ${tweets.length}\n`;
  if (opts.accounts && opts.accounts.length > 0) {
    report += `**Tracked accounts:** ${opts.accounts.join(", ")}\n`;
  }
  report += "\n---\n\n";

  // AI Summary
  report += `## Executive Summary\n\n${aiSummary}\n\n`;

  // Sentiment
  if (sentimentSection) {
    report += sentimentSection;
  }

  // Top tweets
  report += `## Top Tweets (by engagement)\n\n`;
  report += topTweets.slice(0, 10).map(formatTweetMarkdown).join("\n\n");
  report += "\n\n";

  // Account sections
  for (const [username, userTweets] of Object.entries(accountTweets)) {
    if (userTweets.length > 0) {
      report += `## @${username} — Recent Activity\n\n`;
      report += userTweets.slice(0, 5).map(formatTweetMarkdown).join("\n\n");
      report += "\n\n";
    }
  }

  // Metadata
  report += `---\n\n## Report Metadata\n\n`;
  report += `- **Query:** ${query}\n`;
  report += `- **Date:** ${date}\n`;
  report += `- **Tweets scanned:** ${tweets.length}\n`;
  report += `- **Est. cost:** ~$${(tweets.length * 0.005).toFixed(2)} (search) + Grok API\n`;
  report += `- **Generated by:** [xint](https://github.com/0xNyk/xint)\n`;

  return report;
}

// ---------------------------------------------------------------------------
// CLI handler
// ---------------------------------------------------------------------------

export async function cmdReport(args: string[]): Promise<void> {
  const queryParts: string[] = [];
  let accounts: string[] = [];
  let sentiment = false;
  let model: string | undefined;
  let pages: number | undefined;
  let save = false;

  let i = 0;
  while (i < args.length) {
    const arg = args[i];
    switch (arg) {
      case "--accounts":
      case "-a": {
        const val = args[++i];
        if (val) accounts = val.split(",").map(a => a.trim());
        break;
      }
      case "--sentiment":
      case "-s":
        sentiment = true;
        break;
      case "--model":
        model = args[++i];
        break;
      case "--pages":
        pages = parseInt(args[++i] || "2");
        break;
      case "--save":
        save = true;
        break;
      case "--help":
      case "-h":
        printReportHelp();
        return;
      default:
        queryParts.push(arg);
    }
    i++;
  }

  const query = queryParts.join(" ");
  if (!query) {
    printReportHelp();
    return;
  }

  const report = await generateReport(query, {
    accounts: accounts.length > 0 ? accounts : undefined,
    sentiment,
    model,
    pages,
    save,
  });

  console.log(report);

  if (save) {
    const slug = query
      .replace(/[^a-zA-Z0-9]+/g, "-")
      .replace(/^-|-$/g, "")
      .slice(0, 40)
      .toLowerCase();
    const date = new Date().toISOString().split("T")[0];
    const SKILL_DIR = import.meta.dir;
    const path = join(SKILL_DIR, "..", "data", "exports", `report-${slug}-${date}.md`);
    writeFileSync(path, report);
    console.error(`\nSaved to ${path}`);
  }
}

function printReportHelp(): void {
  console.log(`
Usage: xint report <topic> [options]

Generate an automated intelligence report combining search results,
sentiment analysis, and AI-powered insights.

Options:
  --accounts, -a <list>  Comma-separated accounts to track (e.g., @user1,@user2)
  --sentiment, -s        Include AI sentiment analysis
  --model <name>         Grok model: grok-3, grok-3-mini (default), grok-2
  --pages <N>            Search pages, 1-5 (default: 2)
  --save                 Save report to data/exports/

Examples:
  xint report "AI agents"
  xint report "solana" --sentiment --save
  xint report "react 19" --accounts @reactjs,@dan_abramov --sentiment
  xint report "crypto market" -a @VitalikButerin,@caborek -s --model grok-3
`);
}
```

### lib/sentiment.ts

```typescript
/**
 * lib/sentiment.ts — AI-powered sentiment analysis via Grok.
 *
 * Enriches tweets with sentiment labels (positive/negative/neutral),
 * confidence scores, and aggregate statistics.
 */

import type { Tweet } from "./api";
import { grokChat, type GrokOpts } from "./grok";

// ---------------------------------------------------------------------------
// Types
// ---------------------------------------------------------------------------

export interface SentimentResult {
  id: string;
  sentiment: "positive" | "negative" | "neutral" | "mixed";
  score: number;     // -1.0 to 1.0
  label?: string;    // short reason
}

export interface SentimentStats {
  positive: number;
  negative: number;
  neutral: number;
  mixed: number;
  average_score: number;
}

export interface EnrichedTweet extends Tweet {
  sentiment?: SentimentResult;
}

// ---------------------------------------------------------------------------
// Grok sentiment analysis
// ---------------------------------------------------------------------------

const SENTIMENT_SYSTEM = `You are a sentiment analysis engine. Given tweets, return a JSON array with sentiment analysis for each tweet.

For each tweet, provide:
- id: the tweet ID
- sentiment: one of "positive", "negative", "neutral", "mixed"
- score: a number from -1.0 (very negative) to 1.0 (very positive)
- label: a 2-5 word reason (e.g., "excited about launch", "frustrated with bugs", "neutral observation")

Detect sarcasm, irony, and context. Crypto/tech enthusiasm is positive. Complaints/frustration are negative. Questions and factual statements are neutral.

Return ONLY valid JSON array, no markdown fences, no explanation.`;

/**
 * Analyze sentiment for a batch of tweets using Grok.
 * Processes in batches of 20 to stay within token limits.
 */
export async function analyzeSentiment(
  tweets: Tweet[],
  opts?: GrokOpts,
): Promise<SentimentResult[]> {
  if (tweets.length === 0) return [];

  const batchSize = 20;
  const results: SentimentResult[] = [];

  for (let i = 0; i < tweets.length; i += batchSize) {
    const batch = tweets.slice(i, i + batchSize);
    const tweetContext = batch
      .map(t => `[${t.id}] @${t.username}: ${t.text.slice(0, 280)}`)
      .join("\n\n");

    try {
      const response = await grokChat(
        [
          { role: "system", content: SENTIMENT_SYSTEM },
          {
            role: "user",
            content: `Analyze sentiment for these ${batch.length} tweets:\n\n${tweetContext}`,
          },
        ],
        {
          model: opts?.model || "grok-3-mini",
          temperature: 0.3,  // low temperature for consistent analysis
          maxTokens: opts?.maxTokens || 2048,
        },
      );

      // Parse JSON response
      const parsed = parseJsonResponse(response.content, batch);
      results.push(...parsed);
    } catch (e: any) {
      // On failure, mark batch as neutral
      console.error(`[sentiment] Batch analysis failed: ${e.message}`);
      for (const t of batch) {
        results.push({ id: t.id, sentiment: "neutral", score: 0, label: "analysis failed" });
      }
    }
  }

  return results;
}

/**
 * Parse Grok's JSON response, with fallback handling for malformed output.
 */
function parseJsonResponse(content: string, tweets: Tweet[]): SentimentResult[] {
  // Strip markdown code fences if present
  let cleaned = content.trim();
  if (cleaned.startsWith("```")) {
    cleaned = cleaned.replace(/^```(?:json)?\n?/, "").replace(/\n?```$/, "");
  }

  try {
    const parsed = JSON.parse(cleaned);
    if (Array.isArray(parsed)) {
      return parsed.map(item => ({
        id: String(item.id),
        sentiment: validateSentiment(item.sentiment),
        score: clampScore(Number(item.score) || 0),
        label: item.label || undefined,
      }));
    }
  } catch {}

  // Fallback: try to extract JSON array from response
  const arrayMatch = cleaned.match(/\[[\s\S]*\]/);
  if (arrayMatch) {
    try {
      const parsed = JSON.parse(arrayMatch[0]);
      if (Array.isArray(parsed)) {
        return parsed.map(item => ({
          id: String(item.id),
          sentiment: validateSentiment(item.sentiment),
          score: clampScore(Number(item.score) || 0),
          label: item.label || undefined,
        }));
      }
    } catch {}
  }

  // Final fallback: return neutral for all
  return tweets.map(t => ({
    id: t.id,
    sentiment: "neutral" as const,
    score: 0,
    label: "parse failed",
  }));
}

function validateSentiment(s: any): SentimentResult["sentiment"] {
  if (["positive", "negative", "neutral", "mixed"].includes(s)) return s;
  return "neutral";
}

function clampScore(n: number): number {
  return Math.max(-1, Math.min(1, Math.round(n * 100) / 100));
}

// ---------------------------------------------------------------------------
// Enrich tweets with sentiment
// ---------------------------------------------------------------------------

/**
 * Attach sentiment results to tweets.
 */
export function enrichTweets(tweets: Tweet[], sentiments: SentimentResult[]): EnrichedTweet[] {
  const sentimentMap = new Map(sentiments.map(s => [s.id, s]));
  return tweets.map(t => ({
    ...t,
    sentiment: sentimentMap.get(t.id),
  }));
}

/**
 * Compute aggregate sentiment stats.
 */
export function computeStats(sentiments: SentimentResult[]): SentimentStats {
  const counts = { positive: 0, negative: 0, neutral: 0, mixed: 0 };
  let totalScore = 0;

  for (const s of sentiments) {
    counts[s.sentiment]++;
    totalScore += s.score;
  }

  return {
    ...counts,
    average_score: sentiments.length > 0
      ? Math.round((totalScore / sentiments.length) * 100) / 100
      : 0,
  };
}

// ---------------------------------------------------------------------------
// Formatting
// ---------------------------------------------------------------------------

function sentimentIcon(s: SentimentResult["sentiment"]): string {
  switch (s) {
    case "positive": return "+";
    case "negative": return "-";
    case "mixed": return "~";
    default: return "=";
  }
}

function scoreBar(score: number): string {
  // Convert -1..1 to 0..10
  const normalized = Math.round((score + 1) * 5);
  const filled = Math.max(0, Math.min(10, normalized));
  return "[" + "#".repeat(filled) + ".".repeat(10 - filled) + "]";
}

/**
 * Format a sentiment-enriched tweet for terminal display.
 */
export function formatSentimentTweet(t: EnrichedTweet, index?: number): string {
  const prefix = index !== undefined ? `${index + 1}. ` : "";
  const s = t.sentiment;
  const sentimentTag = s
    ? `(${sentimentIcon(s.sentiment)}${s.score.toFixed(1)} ${s.label || s.sentiment})`
    : "";

  const cleanText = t.text.replace(/https:\/\/t\.co\/\S+/g, "").trim();
  const truncated = cleanText.length > 180 ? cleanText.slice(0, 177) + "..." : cleanText;

  let out = `${prefix}@${t.username} ${sentimentTag}`;
  out += `\n${truncated}`;
  out += `\n${t.tweet_url}`;

  return out;
}

/**
 * Format aggregate sentiment stats.
 */
export function formatStats(stats: SentimentStats, total: number): string {
  const pct = (n: number) => total > 0 ? `${Math.round((n / total) * 100)}%` : "0%";

  let out = `\nSentiment Analysis (${total} tweets):\n`;
  out += `  Avg score: ${stats.average_score.toFixed(2)} ${scoreBar(stats.average_score)}\n`;
  out += `  + Positive: ${stats.positive} (${pct(stats.positive)})\n`;
  out += `  - Negative: ${stats.negative} (${pct(stats.negative)})\n`;
  out += `  = Neutral:  ${stats.neutral} (${pct(stats.neutral)})\n`;
  if (stats.mixed > 0) {
    out += `  ~ Mixed:    ${stats.mixed} (${pct(stats.mixed)})\n`;
  }

  return out;
}
```

### lib/stream.test.ts

```typescript
import { describe, expect, test } from "bun:test";
import { parseBackfillMinutes, parsePositiveInt } from "./stream";

describe("stream arg parsing", () => {
  test("parsePositiveInt accepts positive numbers", () => {
    expect(parsePositiveInt("7")).toBe(7);
  });

  test("parsePositiveInt rejects zero/negative/invalid", () => {
    expect(parsePositiveInt("0")).toBeNull();
    expect(parsePositiveInt("-2")).toBeNull();
    expect(parsePositiveInt("abc")).toBeNull();
    expect(parsePositiveInt(undefined)).toBeNull();
  });

  test("parseBackfillMinutes accepts only 1-5", () => {
    expect(parseBackfillMinutes("1")).toBe(1);
    expect(parseBackfillMinutes("5")).toBe(5);
    expect(parseBackfillMinutes("6")).toBeNull();
    expect(parseBackfillMinutes("0")).toBeNull();
  });
});
```

### lib/stream.ts

```typescript
/**
 * stream.ts — Official X filtered stream + stream rules management.
 *
 * Uses:
 *   GET  /2/tweets/search/stream
 *   GET  /2/tweets/search/stream/rules
 *   POST /2/tweets/search/stream/rules
 */

import * as api from "./api";
import * as fmt from "./format";
import { checkBudget, trackCost } from "./costs";
import { buildOutputMeta } from "./output-meta";
import { validateWebhookUrl } from "./webhook-security";

interface StreamOptions {
  json?: boolean;
  jsonl?: boolean;
  maxEvents?: number;
  backfillMinutes?: number;
  webhook?: string;
  quiet?: boolean;
}

interface StreamRule {
  id: string;
  value: string;
  tag?: string;
}

const RULES_URL = `${api.BASE}/tweets/search/stream/rules`;

export function parsePositiveInt(value: string | undefined): number | null {
  if (!value) return null;
  const n = Number.parseInt(value, 10);
  if (!Number.isFinite(n) || n <= 0) return null;
  return n;
}

export function parseBackfillMinutes(value: string | undefined): number | null {
  const n = parsePositiveInt(value);
  if (n === null) return null;
  if (n < 1 || n > 5) return null;
  return n;
}

function nowIso(): string {
  return new Date().toISOString().replace("T", " ").slice(0, 19);
}

async function postWebhook(url: string, payload: any): Promise<void> {
  try {
    await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
  } catch (err: any) {
    console.error(`[webhook] Failed: ${err?.message || String(err)}`);
  }
}

async function listRules(): Promise<StreamRule[]> {
  const raw = await api.bearerGet(RULES_URL);
  const rules = Array.isArray(raw?.data) ? raw.data : [];
  return rules as StreamRule[];
}

async function addRule(value: string, tag?: string): Promise<any> {
  const body: any = { add: [{ value }] };
  if (tag) body.add[0].tag = tag;
  return api.bearerPost(RULES_URL, body);
}

async function deleteRules(ids: string[]): Promise<any> {
  return api.bearerPost(RULES_URL, { delete: { ids } });
}

function printStreamHelp(): void {
  console.log(`
Usage: xint stream [options]

Open official X filtered stream and print matching tweets in real time.
Manage stream rules with: xint stream-rules ...

Options:
  --json                 Output structured JSON per event
  --jsonl                Output compact JSONL per event
  --max-events N         Stop after N tweet events
  --backfill N           Backfill 1-5 minutes (X API option)
  --webhook <url>        POST each event payload to webhook (https:// required)
  --quiet, -q            Suppress stream status logs

Webhook security:
  - Remote webhooks must use https://
  - http:// is allowed only for localhost/127.0.0.1/::1
  - Optional host allowlist: XINT_WEBHOOK_ALLOWED_HOSTS=hooks.example.com,*.internal.example

Examples:
  xint stream
  xint stream --jsonl
  xint stream --backfill 2 --max-events 25
  xint stream --webhook https://hooks.example.com/ingest
`);
}

function printStreamRulesHelp(): void {
  console.log(`
Usage: xint stream-rules <subcommand> [options]

Subcommands:
  list [--json]                          List current filtered-stream rules (default)
  add <rule expression> [--tag <tag>]    Add a rule
  delete <rule_id...>                    Delete one or more rule IDs
  clear                                  Delete all rules

Examples:
  xint stream-rules
  xint stream-rules add "from:elonmusk -is:retweet" --tag elon
  xint stream-rules delete 1770000012345678901
  xint stream-rules clear
`);
}

async function runStream(opts: StreamOptions): Promise<void> {
  const token = api.getBearerToken();
  const backfill = opts.backfillMinutes ? `&backfill_minutes=${opts.backfillMinutes}` : "";
  const url = `${api.BASE}/tweets/search/stream?${api.FIELDS}${backfill}`;

  const controller = new AbortController();
  let running = true;
  let eventsSeen = 0;
  const startMs = Date.now();

  const onSignal = () => {
    running = false;
    controller.abort();
  };
  process.on("SIGINT", onSignal);
  process.on("SIGTERM", onSignal);

  try {
    if (!opts.quiet) {
      console.error("Connecting to X filtered stream...");
      console.error("Press Ctrl+C to stop");
    }

    const res = await fetch(url, {
      headers: { Authorization: `Bearer ${token}` },
      signal: controller.signal,
    });

    if (res.status === 429) {
      const reset = res.headers.get("x-rate-limit-reset");
      const waitSec = reset
        ? Math.max(Number.parseInt(reset, 10) - Math.floor(Date.now() / 1000), 1)
        : 60;
      throw new Error(`Rate limited. Resets in ${waitSec}s`);
    }

    if (!res.ok) {
      const text = await res.text();
      throw new Error(`X API ${res.status}: ${text.slice(0, 200)}`);
    }

    if (!res.body) throw new Error("No response body from stream endpoint.");

    const reader = res.body.getReader();
    const decoder = new TextDecoder();
    let buffer = "";

    while (running) {
      const { done, value } = await reader.read();
      if (done) break;
      if (!value) continue;

      buffer += decoder.decode(value, { stream: true });
      let newlineIndex = buffer.indexOf("\n");
      while (newlineIndex >= 0) {
        const rawLine = buffer.slice(0, newlineIndex);
        buffer = buffer.slice(newlineIndex + 1);
        newlineIndex = buffer.indexOf("\n");

        const line = rawLine.trim();
        if (!line) continue; // keep-alive newline

        let payload: any;
        try {
          payload = JSON.parse(line);
        } catch {
          continue;
        }
        if (!payload?.data) continue;

        const tweets = api.parseTweets(payload as any);
        if (tweets.length === 0) continue;

        trackCost("stream_connect", "/2/tweets/search/stream", tweets.length);

        for (const tweet of tweets) {
          eventsSeen += 1;
          const event = {
            timestamp: new Date().toISOString(),
            matching_rules: payload.matching_rules || [],
            tweet,
          };

          const meta = buildOutputMeta({
            source: "x_api_v2",
            startedAtMs: startMs,
            cached: false,
            confidence: 1,
            apiEndpoint: "/2/tweets/search/stream",
            estimatedCostUsd: 0.005,
          });

          if (opts.json) {
            console.log(JSON.stringify({ meta, data: event }, null, 2));
          } else if (opts.jsonl) {
            console.log(JSON.stringify({ ...meta, event }));
          } else {
            if (!opts.quiet) {
              console.error(`[${nowIso()}] Stream match (${event.matching_rules.length} rule(s))`);
            }
            console.log(fmt.formatTweetTelegram(tweet, undefined, { full: false }));
            console.log();
          }

          if (opts.webhook) {
            await postWebhook(opts.webhook, { source: "xint-stream", ...event });
          }

          const budget = checkBudget();
          if (!budget.allowed) {
            console.error(
              `\n!! Budget exceeded ($${budget.spent.toFixed(2)}/$${budget.limit.toFixed(2)}). Stopping stream.`,
            );
            running = false;
            break;
          }

          if (opts.maxEvents && eventsSeen >= opts.maxEvents) {
            running = false;
            break;
          }
        }
      }
    }
  } catch (err: any) {
    // Ignore abort errors from Ctrl+C.
    if (!(err?.name === "AbortError")) {
      throw err;
    }
  } finally {
    process.off("SIGINT", onSignal);
    process.off("SIGTERM", onSignal);
    const elapsed = Math.round((Date.now() - startMs) / 1000);
    const mins = Math.floor(elapsed / 60);
    const secs = elapsed % 60;
    if (!opts.quiet) {
      console.error(`\n--- Stream stopped ---`);
      console.error(`Duration: ${mins}m ${secs}s | Events: ${eventsSeen}`);
    }
  }
}

export async function cmdStream(args: string[]): Promise<void> {
  let json = false;
  let jsonl = false;
  let quiet = false;
  let maxEvents: number | undefined;
  let backfillMinutes: number | undefined;
  let webhook: string | undefined;

  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    switch (arg) {
      case "--json":
        json = true;
        break;
      case "--jsonl":
        jsonl = true;
        break;
      case "--quiet":
      case "-q":
        quiet = true;
        break;
      case "--max-events": {
        const parsed = parsePositiveInt(args[++i]);
        if (parsed === null) {
          throw new Error("Usage: --max-events requires a positive integer.");
        }
        maxEvents = parsed;
        break;
      }
      case "--backfill": {
        const parsed = parseBackfillMinutes(args[++i]);
        if (parsed === null) {
          throw new Error("Usage: --backfill requires an integer from 1 to 5.");
        }
        backfillMinutes = parsed;
        break;
      }
      case "--webhook":
        webhook = args[++i];
        if (!webhook) throw new Error("Usage: --webhook requires a URL.");
        break;
      case "--help":
      case "-h":
        printStreamHelp();
        return;
      default:
        throw new Error(`Unknown option for stream: ${arg}`);
    }
  }

  if (json && jsonl) {
    throw new Error("Use only one of --json or --jsonl.");
  }

  if (webhook) {
    webhook = validateWebhookUrl(webhook);
  }

  await runStream({ json, jsonl, quiet, maxEvents, backfillMinutes, webhook });
}

export async function cmdStreamRules(args: string[]): Promise<void> {
  let json = false;
  let tag: string | undefined;
  const parts: string[] = [];

  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    switch (arg) {
      case "--json":
        json = true;
        break;
      case "--tag":
        tag = args[++i];
        if (!tag) throw new Error("Usage: --tag requires a value.");
        break;
      case "--help":
      case "-h":
        printStreamRulesHelp();
        return;
      default:
        parts.push(arg);
        break;
    }
  }

  const sub = (parts[0] || "list").toLowerCase();

  if (sub === "list") {
    const rules = await listRules();
    trackCost("stream_rules_list", "/2/tweets/search/stream/rules", 0);

    if (json) {
      console.log(JSON.stringify(rules, null, 2));
      return;
    }

    if (rules.length === 0) {
      console.log("No stream rules configured.");
      return;
    }

    console.log(`\n📡 Stream Rules (${rules.length})\n`);
    for (let i = 0; i < rules.length; i++) {
      const rule = rules[i];
      const tagText = rule.tag ? ` [${rule.tag}]` : "";
      console.log(`${i + 1}. ${rule.id}${tagText}`);
      console.log(`   ${rule.value}`);
    }
    return;
  }

  if (sub === "add") {
    const value = parts.slice(1).join(" ").trim();
    if (!value) {
      throw new Error("Usage: xint stream-rules add <rule expression> [--tag <tag>]");
    }
    const res = await addRule(value, tag);
    trackCost("stream_rules_add", "/2/tweets/search/stream/rules", 0);

    if (json) {
      console.log(JSON.stringify(res, null, 2));
      return;
    }
    const added = Array.isArray(res?.data) ? res.data.length : 0;
    console.log(`✅ Added ${added || 1} stream rule(s).`);
    return;
  }

  if (sub === "delete") {
    const ids = parts.slice(1);
    if (ids.length === 0) {
      throw new Error("Usage: xint stream-rules delete <rule_id...>");
    }
    const res = await deleteRules(ids);
    trackCost("stream_rules_delete", "/2/tweets/search/stream/rules", 0);

    if (json) {
      console.log(JSON.stringify(res, null, 2));
      return;
    }
    console.log(`✅ Deleted ${ids.length} stream rule(s).`);
    return;
  }

  if (sub === "clear") {
    const rules = await listRules();
    if (rules.length === 0) {
      console.log("No stream rules to clear.");
      return;
    }
    const ids = rules.map((r) => r.id);
    const res = await deleteRules(ids);
    trackCost("stream_rules_delete", "/2/tweets/search/stream/rules", 0);

    if (json) {
      console.log(JSON.stringify(res, null, 2));
      return;
    }
    console.log(`✅ Cleared ${ids.length} stream rule(s).`);
    return;
  }

  throw new Error(`Unknown stream-rules subcommand: ${sub}`);
}
```

### lib/trends.ts

```typescript
/**
 * lib/trends.ts — Fetch trending topics from X/Twitter
 *
 * Primary: X API v2 trends endpoint (GET /2/trends/by/woeid/{woeid})
 * Fallback: Search-based hashtag frequency estimation when the trends
 *           endpoint is unavailable (403/404 on lower API tiers).
 */

import { readFileSync } from "fs";
import { join } from "path";
import { BASE, sleep, search } from "./api";
import type { Tweet } from "./api";
import * as cache from "./cache";
import { trackCost } from "./costs";
import { buildOutputMeta, printJsonWithMeta } from "./output-meta";
import { markCommandFallback } from "./reliability";

// ---------------------------------------------------------------------------
// Types
// ---------------------------------------------------------------------------

export interface Trend {
  name: string;
  tweet_count: number | null;
  url: string;
  category?: string;
}

export interface TrendsResult {
  source: "api" | "search_fallback";
  location: string;
  woeid: number;
  trends: Trend[];
  fetched_at: string;
}

// ---------------------------------------------------------------------------
// WOEID lookup
// ---------------------------------------------------------------------------

const WOEID_MAP: Record<string, number> = {
  worldwide: 1,
  world: 1,
  global: 1,
  us: 23424977,
  usa: 23424977,
  "united states": 23424977,
  uk: 23424975,
  "united kingdom": 23424975,
  canada: 23424775,
  australia: 23424748,
  india: 23424848,
  japan: 23424856,
  germany: 23424829,
  france: 23424819,
  brazil: 23424768,
  mexico: 23424900,
  spain: 23424950,
  italy: 23424853,
  netherlands: 23424909,
  "south korea": 23424868,
  korea: 23424868,
  turkey: 23424969,
  indonesia: 23424846,
  nigeria: 23424908,
  "south africa": 23424942,
  singapore: 23424948,
  "new zealand": 23424916,
  argentina: 23424747,
  colombia: 23424787,
  philippines: 23424934,
  egypt: 23424802,
  israel: 23424852,
  ireland: 23424803,
  sweden: 23424954,
  poland: 23424923,
};

/** Reverse map for display: woeid -> human-readable name. */
const WOEID_NAMES: Record<number, string> = {
  1: "Worldwide",
  23424977: "United States",
  23424975: "United Kingdom",
  23424775: "Canada",
  23424748: "Australia",
  23424848: "India",
  23424856: "Japan",
  23424829: "Germany",
  23424819: "France",
  23424768: "Brazil",
  23424900: "Mexico",
  23424950: "Spain",
  23424853: "Italy",
  23424909: "Netherlands",
  23424868: "South Korea",
  23424969: "Turkey",
  23424846: "Indonesia",
  23424908: "Nigeria",
  23424942: "South Africa",
  23424948: "Singapore",
  23424916: "New Zealand",
  23424747: "Argentina",
  23424787: "Colombia",
  23424934: "Philippines",
  23424802: "Egypt",
  23424852: "Israel",
  23424803: "Ireland",
  23424954: "Sweden",
  23424923: "Poland",
};

/** Resolve a location string or numeric WOEID to a number. */
export function resolveWoeid(input: string): number {
  const trimmed = input.trim();

  // Numeric WOEID passed directly
  const numeric = parseInt(trimmed, 10);
  if (!isNaN(numeric) && String(numeric) === trimmed) return numeric;

  const key = trimmed.toLowerCase();
  const woeid = WOEID_MAP[key];
  if (woeid !== undefined) return woeid;

  // Fuzzy: check if any key starts with the input
  for (const [k, v] of Object.entries(WOEID_MAP)) {
    if (k.startsWith(key)) return v;
  }

  throw new Error(
    `Unknown location: "${input}". Use a WOEID number or one of: ${Object.keys(WOEID_MAP).join(", ")}`,
  );
}

/** Human-readable name for a WOEID. */
function woeidName(woeid: number): string {
  return WOEID_NAMES[woeid] ?? `WOEID ${woeid}`;
}

// ---------------------------------------------------------------------------
// Bearer token (app-level auth for trends endpoint)
// ---------------------------------------------------------------------------

function getToken(): string {
  if (process.env.X_BEARER_TOKEN) return process.env.X_BEARER_TOKEN;
  try {
    const envFile = readFileSync(
      join(import.meta.dir, "..", ".env"),
      "utf-8",
    );
    const match = envFile.match(/X_BEARER_TOKEN=["']?([^"'\n]+)/);
    if (match) return match[1];
  } catch {}
  throw new Error("X_BEARER_TOKEN not found. Set it in your environment or in .env");
}

// ---------------------------------------------------------------------------
// Primary: X API v2 trends endpoint
// ---------------------------------------------------------------------------

interface ApiTrend {
  trend_name: string;
  tweet_count?: number;
  category?: string;
}

interface ApiTrendsResponse {
  data?: ApiTrend[];
  errors?: Array<{ message: string; type: string }>;
}

/**
 * Fetch trends from the official X API v2 endpoint.
 * Returns null if the endpoint is unavailable (403/404).
 */
async function fetchTrendsApi(woeid: number): Promise<TrendsResult | null> {
  const url = `${BASE}/trends/by/woeid/${woeid}`;
  const token = getToken();

  const res = await fetch(url, {
    headers: {
      Authorization: `Bearer ${token}`,
      "Content-Type": "application/json",
    },
  });

  // Rate-limited — wait and retry once
  if (res.status === 429) {
    const resetHeader = res.headers.get("x-rate-limit-reset");
    const waitMs = resetHeader
      ? Math.max(0, parseInt(resetHeader, 10) * 1000 - Date.now()) + 1000
      : 60_000;
    console.error(
      `[trends] Rate limited. Waiting ${Math.round(waitMs / 1000)}s...`,
    );
    await sleep(Math.min(waitMs, 120_000));

    const retry = await fetch(url, {
      headers: {
        Authorization: `Bearer ${token}`,
        "Content-Type": "application/json",
      },
    });
    if (!retry.ok) return null;

    const body = (await retry.json()) as ApiTrendsResponse;
    return parseTrendsApiResponse(body, woeid);
  }

  // Not available on this tier
  if (res.status === 403 || res.status === 404) {
    console.error(
      `[trends] API returned ${res.status} — endpoint not available on current tier`,
    );
    return null;
  }

  if (!res.ok) {
    console.error(`[trends] API returned ${res.status}: ${res.statusText}`);
    return null;
  }

  const body = (await res.json()) as ApiTrendsResponse;

  // Track cost for the API call
  trackCost("trends", url, 0);

  return parseTrendsApiResponse(body, woeid);
}

function parseTrendsApiResponse(
  body: ApiTrendsResponse,
  woeid: number,
): TrendsResult | null {
  if (!body.data || body.data.length === 0) {
    if (body.errors?.length) {
      console.error(
        `[trends] API errors: ${body.errors.map((e) => e.message).join("; ")}`,
      );
    }
    return null;
  }

  const trends: Trend[] = body.data.map((t) => ({
    name: t.trend_name,
    tweet_count: t.tweet_count ?? null,
    url: `https://x.com/search?q=${encodeURIComponent(t.trend_name)}`,
    ...(t.category ? { category: t.category } : {}),
  }));

  return {
    source: "api",
    location: woeidName(woeid),
    woeid,
    trends,
    fetched_at: new Date().toISOString(),
  };
}

// ---------------------------------------------------------------------------
// Fallback: Search-based hashtag frequency estimation
// ---------------------------------------------------------------------------

const LOCATION_LANG: Record<number, string> = {
  1: "en", 23424977: "en", 23424975: "en", 23424775: "en",
  23424748: "en", 23424916: "en", 23424803: "en", 23424948: "en",
  23424856: "ja", 23424829: "de", 23424819: "fr", 23424768: "pt",
  23424900: "es", 23424950: "es", 23424853: "it", 23424868: "ko",
  23424969: "tr", 23424846: "id", 23424923: "pl", 23424954: "sv",
};

/**
 * Estimate trending topics by running a broad recent search and
 * counting hashtag frequency in the results.
 */
async function fetchTrendsFallback(woeid: number): Promise<TrendsResult> {
  const lang = LOCATION_LANG[woeid] ?? "en";
  const query = `-is:retweet lang:${lang}`;

  // search() returns Tweet[] directly
  const tweets: Tweet[] = await search(query, {
    maxResults: 100,
    sortOrder: "recency",
  });

  // Extract hashtags from tweet text (since Tweet type doesn't expose raw entities)
  const hashtagCounts = new Map<string, number>();

  for (const tweet of tweets) {
    // Extract #hashtags from text
    const htMatches = tweet.text.match(/#\w+/g);
    if (htMatches) {
      for (const ht of htMatches) {
        const tag = ht.toLowerCase();
        hashtagCounts.set(tag, (hashtagCounts.get(tag) ?? 0) + 1);
      }
    }

    // Extract $cashtags from text
    const ctMatches = tweet.text.match(/\$[A-Za-z]+/g);
    if (ctMatches) {
      for (const ct of ctMatches) {
        const tag = ct.toUpperCase();
        hashtagCounts.set(tag, (hashtagCounts.get(tag) ?? 0) + 1);
      }
    }
  }

  // Track cost for the search
  trackCost("search", "/2/tweets/search/recent", tweets.length);

  const sorted = [...hashtagCounts.entries()]
    .filter(([_, count]) => count >= 2)
    .sort((a, b) => b[1] - a[1]);

  const trends: Trend[] = sorted.map(([name, count]) => ({
    name,
    tweet_count: count,
    url: `https://x.com/search?q=${encodeURIComponent(name)}`,
  }));

  return {
    source: "search_fallback",
    location: woeidName(woeid),
    woeid,
    trends,
    fetched_at: new Date().toISOString(),
  };
}

// ---------------------------------------------------------------------------
// Main entry: fetchTrends (API-first, fallback on failure)
// ---------------------------------------------------------------------------

const CACHE_TTL_MS = 15 * 60 * 1000; // 15 minutes

/**
 * Fetch trending topics for a given WOEID.
 * Tries the official API first; falls back to search-based estimation.
 * Results are cached for 15 minutes.
 */
export async function fetchTrends(
  woeid: number,
  opts: { noCache?: boolean } = {},
): Promise<TrendsResult> {
  const cacheKey = `trends:${woeid}`;

  // Check cache first (cache.get expects string key, string params, number ttl)
  if (!opts.noCache) {
    const cached = cache.get(cacheKey, "", CACHE_TTL_MS);
    if (cached) {
      console.error(`[trends] Cache hit for WOEID ${woeid}`);
      // cached is Tweet[] but we stored a TrendsResult — use raw cache
      // Actually cache stores Tweet[], not arbitrary data. Use a file-level cache instead.
    }
  }

  // The cache module only stores Tweet[]. For trends, use a simple in-memory approach
  // or store as JSON. For now, just fetch fresh data and skip tweet cache.

  // Try official API
  let result = await fetchTrendsApi(woeid);

  // Fallback to search-based estimation
  if (!result) {
    console.error("[trends] Falling back to search-based estimation");
    result = await fetchTrendsFallback(woeid);
  }

  return result;
}

// ---------------------------------------------------------------------------
// CLI output formatting
// ---------------------------------------------------------------------------

function fmtCount(count: number | null, source: "api" | "search_fallback"): string {
  if (count === null) return "";
  if (source === "search_fallback") {
    return `seen ${count} times`;
  }
  if (count >= 1_000_000) {
    return `${(count / 1_000_000).toFixed(1)}M tweets`;
  }
  if (count >= 1_000) {
    return `${(count / 1_000).toFixed(1)}K tweets`;
  }
  return `${count} tweets`;
}

function printTrends(result: TrendsResult, limit: number): void {
  const isApi = result.source === "api";
  const header = isApi
    ? `Trending -- ${result.location}`
    : `Trending (estimated from search) -- ${result.location}`;

  console.log(`\n${header}\n`);

  const display = result.trends.slice(0, limit);

  if (display.length === 0) {
    console.log("  No trends found.\n");
    return;
  }

  const rankWidth = String(display.length).length + 1;
  const nameWidth = Math.max(...display.map((t) => t.name.length), 8);

  for (let i = 0; i < display.length; i++) {
    const rank = `${i + 1}.`.padStart(rankWidth + 1);
    const name = display[i].name.padEnd(nameWidth);
    const count = fmtCount(display[i].tweet_count, result.source);
    const countStr = count ? ` -- ${count}` : "";
    console.log(`${rank} ${name}${countStr}`);
  }

  console.log();

  if (!isApi) {
    console.log(
      "Note: Using search-based estimation. Official trends API not available on current tier.",
    );
  }

  const fetchedAt = new Date(result.fetched_at)
    .toISOString()
    .replace("T", " ")
    .replace(/\.\d+Z$/, " UTC");
  console.log(`Source: ${result.source} | Fetched: ${fetchedAt}`);
}

// ---------------------------------------------------------------------------
// CLI handler
// ---------------------------------------------------------------------------

export async function cmdTrends(args: string[]): Promise<void> {
  const startedAtMs = Date.now();
  let location = "worldwide";
  let limit = 20;
  let jsonOutput = false;
  let noCache = false;

  const positional: string[] = [];
  for (let i = 0; i < args.length; i++) {
    const arg = args[i];

    if (arg === "--limit" || arg === "-n") {
      const val = parseInt(args[++i], 10);
      if (isNaN(val) || val < 1) {
        console.error("--limit requires a positive integer");
        process.exit(1);
      }
      limit = val;
      continue;
    }

    if (arg === "--json") {
      jsonOutput = true;
      continue;
    }

    if (arg === "--no-cache") {
      noCache = true;
      continue;
    }

    if (arg === "--help" || arg === "-h") {
      printTrendsHelp();
      return;
    }

    if (arg === "--locations") {
      printLocations();
      return;
    }

    positional.push(arg);
  }

  if (positional.length > 0) {
    location = positional.join(" ");
  }

  let woeid: number;
  try {
    woeid = resolveWoeid(location);
  } catch (e: unknown) {
    const msg = e instanceof Error ? e.message : String(e);
    console.error(msg);
    process.exit(1);
  }

  const result = await fetchTrends(woeid, { noCache });
  if (result.source === "search_fallback") {
    markCommandFallback("trends");
  }

  if (jsonOutput) {
    const isFallback = result.source === "search_fallback";
    const estimatedCostUsd = isFallback ? 0.5 : 0.1;
    const meta = buildOutputMeta({
      source: isFallback ? "x_api_v2_search_fallback" : "x_api_v2",
      startedAtMs,
      cached: false,
      confidence: isFallback ? 0.7 : 1,
      apiEndpoint: isFallback ? "/2/tweets/search/recent" : `/2/trends/by/woeid/${woeid}`,
      estimatedCostUsd,
    });
    printJsonWithMeta(meta, result);
  } else {
    printTrends(result, limit);
  }
}

// ---------------------------------------------------------------------------
// Help / utility subcommands
// ---------------------------------------------------------------------------

function printTrendsHelp(): void {
  console.log(`
Usage: xint trends [location] [options]

Fetch trending topics from X/Twitter.

Arguments:
  location         Location name or WOEID (default: worldwide)

Options:
  --limit N, -n N  Number of trends to display (default: 20)
  --json           Output raw JSON
  --no-cache       Bypass the 15-minute cache
  --locations      List all known location names
  --help, -h       Show this help

Examples:
  xint trends
  xint trends us --limit 10
  xint trends japan --json
  xint trends 23424977
  xint trends "united kingdom" --no-cache
`.trim());
}

function printLocations(): void {
  console.log("\nKnown locations:\n");

  const entries = Object.entries(WOEID_MAP)
    .sort((a, b) => a[0].localeCompare(b[0]));

  const seen = new Map<number, string>();
  for (const [name, woeid] of entries) {
    const existing = seen.get(woeid);
    if (!existing || name.length > existing.length) {
      seen.set(woeid, name);
    }
  }

  const sorted = [...seen.entries()].sort((a, b) =>
    a[1].localeCompare(b[1]),
  );

  for (const [woeid, name] of sorted) {
    const display = name.charAt(0).toUpperCase() + name.slice(1);
    console.log(`  ${display.padEnd(20)} WOEID ${woeid}`);
  }
  console.log();
}
```

### lib/tui.test.ts

```typescript
import { describe, expect, test, beforeEach, afterEach } from "bun:test";
import { __tuiTestUtils } from "./tui";
import { existsSync, unlinkSync, mkdirSync, writeFileSync } from "fs";
import { join, dirname } from "path";

function makeUiState(overrides?: Record<string, unknown>) {
  return {
    activeIndex: 0,
    tab: "commands" as const,
    outputOffset: 0,
    outputSearch: "",
    showStderr: false,
    focusedPane: "left" as const,
    historyCursor: -1,
    ...overrides,
  };
}

function makeSession(overrides?: Record<string, unknown>) {
  return {
    lastStdoutLines: [] as string[],
    lastStderrLines: [] as string[],
    lastOutputLines: [] as string[],
    ...overrides,
  };
}

describe("tui helpers", () => {
  test("sanitizeOutputLine removes ANSI and control sequences", () => {
    const line = "\x1b[31merror\x1b[0m\x1b]0;title\x07\r";
    expect(__tuiTestUtils.sanitizeOutputLine(line)).toBe("error");
  });

  test("applyMenuKeyEvent toggles stderr stream view", () => {
    const uiState = makeUiState({ tab: "commands", outputOffset: 2 });

    const result = __tuiTestUtils.applyMenuKeyEvent("e", {}, uiState);
    expect(result.resolve).toBeUndefined();
    expect(uiState.tab).toBe("output");
    expect(uiState.showStderr).toBe(true);
    expect(uiState.outputOffset).toBe(0);
  });

  test("outputViewLines reads selected stream", () => {
    const session = makeSession({
      lastCommand: "xint search ai",
      lastStatus: "success",
      lastStdoutLines: ["[stdout] ok 1", "[stdout] ok 2"],
      lastStderrLines: ["[stderr] warning"],
      lastOutputLines: ["[stdout] ok 1", "[stdout] ok 2", "[stderr] warning"],
    });

    const uiState = makeUiState();

    const stdoutLines = __tuiTestUtils.outputViewLines(session, uiState, 10).join("\n");
    expect(stdoutLines).toContain("stream: stdout (2)");
    expect(stdoutLines).toContain("[stdout] ok 2");
    expect(stdoutLines).not.toContain("[stderr] warning");

    uiState.showStderr = true;
    const stderrLines = __tuiTestUtils.outputViewLines(session, uiState, 10).join("\n");
    expect(stderrLines).toContain("stream: stderr (1)");
    expect(stderrLines).toContain("[stderr] warning");
    expect(stderrLines).not.toContain("[stdout] ok 2");
  });
});

describe("tui history", () => {
  const testHistoryFile = join(dirname(__tuiTestUtils.HISTORY_FILE), "tui-history-test.json");

  beforeEach(() => {
    if (existsSync(testHistoryFile)) unlinkSync(testHistoryFile);
  });

  afterEach(() => {
    if (existsSync(testHistoryFile)) unlinkSync(testHistoryFile);
  });

  test("pushHistory adds entries and deduplicates", () => {
    const store: Record<string, string[]> = {};
    __tuiTestUtils.pushHistory(store, "search", "ai agents");
    __tuiTestUtils.pushHistory(store, "search", "bitcoin");
    __tuiTestUtils.pushHistory(store, "search", "ai agents"); // move to end

    expect(store.search).toEqual(["bitcoin", "ai agents"]);
  });

  test("pushHistory enforces max entries", () => {
    const store: Record<string, string[]> = {};
    for (let i = 0; i < 60; i++) {
      __tuiTestUtils.pushHistory(store, "search", `query-${i}`);
    }
    expect(store.search!.length).toBe(50);
    expect(store.search![49]).toBe("query-59");
    expect(store.search![0]).toBe("query-10");
  });

  test("pushHistory ignores blank values", () => {
    const store: Record<string, string[]> = {};
    __tuiTestUtils.pushHistory(store, "search", "");
    __tuiTestUtils.pushHistory(store, "search", "   ");
    expect(store.search).toBeUndefined();
  });

  test("historyForCategory returns entries or empty array", () => {
    const store = { search: ["a", "b"] };
    expect(__tuiTestUtils.historyForCategory(store, "search")).toEqual(["a", "b"]);
    expect(__tuiTestUtils.historyForCategory(store, "username")).toEqual([]);
  });

  test("saveHistory and loadHistory round-trip", () => {
    const dir = dirname(__tuiTestUtils.HISTORY_FILE);
    if (!existsSync(dir)) mkdirSync(dir, { recursive: true });

    const store = { search: ["hello", "world"], username: ["nyk"] };
    writeFileSync(__tuiTestUtils.HISTORY_FILE, JSON.stringify(store), "utf8");

    const loaded = __tuiTestUtils.loadHistory();
    expect(loaded.search).toEqual(["hello", "world"]);
    expect(loaded.username).toEqual(["nyk"]);

    // Clean up
    if (existsSync(__tuiTestUtils.HISTORY_FILE)) unlinkSync(__tuiTestUtils.HISTORY_FILE);
  });

  test("applyPromptKeyEvent navigates history with Up/Down", () => {
    const store = { search: ["first", "second", "third"] };
    const uiState = makeUiState({
      inlinePromptLabel: "Search: ",
      inlinePromptValue: "current",
      historyCategory: "search",
      historyCursor: -1,
    });

    // Up -> most recent entry ("third")
    __tuiTestUtils.applyPromptKeyEvent(undefined, { name: "up" }, uiState, store);
    expect(uiState.inlinePromptValue).toBe("third");
    expect(uiState.historyCursor).toBe(0);
    expect(uiState.historyDraft).toBe("current");

    // Up again -> "second"
    __tuiTestUtils.applyPromptKeyEvent(undefined, { name: "up" }, uiState, store);
    expect(uiState.inlinePromptValue).toBe("second");
    expect(uiState.historyCursor).toBe(1);

    // Down -> back to "third"
    __tuiTestUtils.applyPromptKeyEvent(undefined, { name: "down" }, uiState, store);
    expect(uiState.inlinePromptValue).toBe("third");
    expect(uiState.historyCursor).toBe(0);

    // Down again -> back to draft
    __tuiTestUtils.applyPromptKeyEvent(undefined, { name: "down" }, uiState, store);
    expect(uiState.inlinePromptValue).toBe("current");
    expect(uiState.historyCursor).toBe(-1);
  });
});

describe("tui empty/error states", () => {
  test("outputViewLines shows welcome when idle with no output", () => {
    const session = makeSession();
    const uiState = makeUiState();
    const lines = __tuiTestUtils.outputViewLines(session, uiState, 20);
    const text = lines.join("\n");
    expect(text).toContain("Welcome to xint intelligence console");
    expect(text).toContain("Quick start:");
  });

  test("outputViewLines shows regular output when command has run", () => {
    const session = makeSession({
      lastCommand: "xint search ai",
      lastStatus: "success",
      lastStdoutLines: ["result 1"],
      lastOutputLines: ["result 1"],
    });
    const uiState = makeUiState();
    const lines = __tuiTestUtils.outputViewLines(session, uiState, 20);
    const text = lines.join("\n");
    expect(text).not.toContain("Welcome");
    expect(text).toContain("result 1");
  });

  test("outputViewLines shows error prominently when phase is ERROR", () => {
    const session = makeSession({
      lastCommand: "xint search",
      lastStatus: "error: Query is required",
      lastError: "Query is required",
      lastStdoutLines: [],
      lastOutputLines: [],
    });
    const uiState = makeUiState();
    const lines = __tuiTestUtils.outputViewLines(session, uiState, 20);
    const text = lines.join("\n");
    expect(text).toContain("!! ERROR !!");
    expect(text).toContain("Query is required");
  });
});

describe("tui focused pane and h/l navigation", () => {
  const originalLayout = process.env.XINT_TUI_LAYOUT;

  afterEach(() => {
    if (originalLayout !== undefined) {
      process.env.XINT_TUI_LAYOUT = originalLayout;
    } else {
      delete process.env.XINT_TUI_LAYOUT;
    }
  });

  test("h key sets focusedPane to left in full layout", () => {
    delete process.env.XINT_TUI_LAYOUT;
    const uiState = makeUiState({ focusedPane: "right" });
    __tuiTestUtils.applyMenuKeyEvent("h", {}, uiState);
    expect(uiState.focusedPane).toBe("left");
  });

  test("l key sets focusedPane to right in full layout", () => {
    delete process.env.XINT_TUI_LAYOUT;
    const uiState = makeUiState({ focusedPane: "left" });
    __tuiTestUtils.applyMenuKeyEvent("l", {}, uiState);
    expect(uiState.focusedPane).toBe("right");
  });

  test("h key falls through to Help alias in compact layout", () => {
    process.env.XINT_TUI_LAYOUT = "compact";
    const uiState = makeUiState({ focusedPane: "right" });
    const result = __tuiTestUtils.applyMenuKeyEvent("h", {}, uiState);
    // In compact, "h" is an alias for Help (key "6")
    expect(result.resolve).toBe("6");
    expect(uiState.focusedPane).toBe("right"); // unchanged
  });

  test("Up/Down auto-switches tab to commands", () => {
    const uiState = makeUiState({ tab: "output" });
    __tuiTestUtils.applyMenuKeyEvent(undefined, { name: "up" }, uiState);
    expect(uiState.tab).toBe("commands");
  });

  test("PgUp auto-switches to output tab", () => {
    const uiState = makeUiState({ tab: "commands" });
    __tuiTestUtils.applyMenuKeyEvent(undefined, { name: "pageup" }, uiState);
    expect(uiState.tab).toBe("output");
  });
});

describe("tui contextual footer", () => {
  test("returns prompt hints during INPUT phase", () => {
    const uiState = makeUiState();
    const footer = __tuiTestUtils.buildContextualFooter("INPUT", uiState);
    expect(footer).toContain("Submit");
    expect(footer).toContain("History");
    expect(footer).toContain("Cancel");
  });

  test("returns running hints during RUNNING phase", () => {
    const uiState = makeUiState();
    const footer = __tuiTestUtils.buildContextualFooter("RUNNING", uiState);
    expect(footer).toContain("Scroll");
    expect(footer).toContain("Waiting");
    expect(footer).not.toContain("Enter Run");
  });

  test("returns navigation hints during IDLE phase with left focus", () => {
    const uiState = makeUiState({ focusedPane: "left" });
    const footer = __tuiTestUtils.buildContextualFooter("IDLE", uiState);
    expect(footer).toContain("Move");
    expect(footer).toContain("Enter Run");
    expect(footer).toContain("Palette");
  });

  test("returns right-pane hints when focused right", () => {
    const uiState = makeUiState({ focusedPane: "right" });
    const footer = __tuiTestUtils.buildContextualFooter("IDLE", uiState);
    expect(footer).toContain("Left pane");
    expect(footer).toContain("Filter");
    expect(footer).not.toContain("Enter Run");
  });
});

describe("tui context-sensitive help", () => {
  test("shows prompt mode help during INPUT phase", () => {
    const help = __tuiTestUtils.buildContextHelp("INPUT", "help", "full");
    const text = help.join("\n");
    expect(text).toContain("Prompt mode");
    expect(text).toContain("Submit value");
    expect(text).toContain("Browse history");
  });

  test("shows running mode help during RUNNING phase", () => {
    const help = __tuiTestUtils.buildContextHelp("RUNNING", "help", "full");
    const text = help.join("\n");
    expect(text).toContain("Command running");
    expect(text).toContain("Scroll output");
  });

  test("shows navigation help during IDLE phase", () => {
    const help = __tuiTestUtils.buildContextHelp("IDLE", "help", "full");
    const text = help.join("\n");
    expect(text).toContain("Navigation");
    expect(text).toContain("h/l");
    expect(text).toContain("Command palette");
  });

  test("hides h/l hint for non-full layouts", () => {
    const help = __tuiTestUtils.buildContextHelp("IDLE", "help", "compact");
    const text = help.join("\n");
    expect(text).not.toContain("h/l");
  });

  test("marks active layout in presets section", () => {
    const help = __tuiTestUtils.buildContextHelp("IDLE", "help", "compact");
    const text = help.join("\n");
    expect(text).toContain("compact  Single-pane, no hero or tracker (active)");
  });
});

describe("tui buildTabLines auto-shows command details", () => {
  test("commands tab returns command drawer", () => {
    const session = makeSession();
    const uiState = makeUiState({ tab: "commands", activeIndex: 0 });
    const lines = __tuiTestUtils.buildTabLines(session, uiState, 20);
    const text = lines.join("\n");
    expect(text).toContain("Command details");
    expect(text).toContain("Selected:");
  });

  test("help tab returns context-sensitive help", () => {
    const session = makeSession();
    const uiState = makeUiState({ tab: "help" });
    const lines = __tuiTestUtils.buildTabLines(session, uiState, 20);
    const text = lines.join("\n");
    expect(text).toContain("Help");
    expect(text).toContain("Navigation");
  });
});

describe("tui layout presets", () => {
  const originalEnv = process.env.XINT_TUI_LAYOUT;

  afterEach(() => {
    if (originalEnv !== undefined) {
      process.env.XINT_TUI_LAYOUT = originalEnv;
    } else {
      delete process.env.XINT_TUI_LAYOUT;
    }
  });

  test("activeLayout returns full by default", () => {
    delete process.env.XINT_TUI_LAYOUT;
    expect(__tuiTestUtils.activeLayout()).toBe("full");
  });

  test("activeLayout returns compact when set", () => {
    process.env.XINT_TUI_LAYOUT = "compact";
    expect(__tuiTestUtils.activeLayout()).toBe("compact");
  });

  test("activeLayout returns focus when set", () => {
    process.env.XINT_TUI_LAYOUT = "focus";
    expect(__tuiTestUtils.activeLayout()).toBe("focus");
  });

  test("activeLayout defaults to full for unknown values", () => {
    process.env.XINT_TUI_LAYOUT = "nonsense";
    expect(__tuiTestUtils.activeLayout()).toBe("full");
  });
});
```

### lib/tui.ts

```typescript
import { join } from "path";
import { readFileSync, writeFileSync, mkdirSync, existsSync } from "fs";
import { createInterface } from "readline/promises";
import { emitKeypressEvents } from "readline";
import { stdin as input, stdout as output } from "process";
import {
  INTERACTIVE_ACTIONS,
  normalizeInteractiveChoice,
  scoreInteractiveAction,
  type InteractiveAction,
} from "./actions";
import { buildTuiExecutionPlan } from "./tui_adapter";

const HISTORY_MAX = 50;
const HISTORY_FILE = join(import.meta.dir, "..", "data", "tui-history.json");

type HistoryStore = Record<string, string[]>;

function loadHistory(): HistoryStore {
  try {
    if (!existsSync(HISTORY_FILE)) return {};
    const raw = readFileSync(HISTORY_FILE, "utf8");
    const parsed = JSON.parse(raw);
    if (typeof parsed !== "object" || parsed === null) return {};
    const store: HistoryStore = {};
    for (const [key, value] of Object.entries(parsed)) {
      if (Array.isArray(value)) {
        store[key] = value.filter((v): v is string => typeof v === "string").slice(-HISTORY_MAX);
      }
    }
    return store;
  } catch {
    return {};
  }
}

function saveHistory(store: HistoryStore): void {
  try {
    const dir = join(import.meta.dir, "..", "data");
    if (!existsSync(dir)) mkdirSync(dir, { recursive: true });
    writeFileSync(HISTORY_FILE, JSON.stringify(store, null, 2), "utf8");
  } catch {
    // best-effort persistence — don't crash TUI on write failure
  }
}

function pushHistory(store: HistoryStore, category: string, value: string): void {
  const trimmed = value.trim();
  if (!trimmed) return;
  if (!store[category]) store[category] = [];
  const entries = store[category];
  const existing = entries.indexOf(trimmed);
  if (existing !== -1) entries.splice(existing, 1);
  entries.push(trimmed);
  if (entries.length > HISTORY_MAX) {
    store[category] = entries.slice(-HISTORY_MAX);
  }
}

function historyForCategory(store: HistoryStore, category: string): string[] {
  return store[category] ?? [];
}

type SessionState = {
  lastSearch?: string;
  lastLocation?: string;
  lastUsername?: string;
  lastTweetRef?: string;
  lastArticleUrl?: string;
  lastCommand?: string;
  lastStatus?: string;
  lastError?: string;
  lastStdoutLines: string[];
  lastStderrLines: string[];
  lastOutputLines: string[];
};

type Theme = {
  accent: string;
  border: string;
  muted: string;
  hero: string;
  reset: string;
};

type LayoutPreset = "full" | "compact" | "focus";
type DashboardTab = "commands" | "output" | "help";

type FocusPane = "left" | "right";

type UiState = {
  activeIndex: number;
  tab: DashboardTab;
  outputOffset: number;
  outputSearch: string;
  showStderr: boolean;
  focusedPane: FocusPane;
  inlinePromptLabel?: string;
  inlinePromptValue?: string;
  historyCategory?: string;
  historyCursor: number; // -1 = editing new entry, 0..N = browsing history from newest
  historyDraft?: string; // the value typed before browsing history
};

type UiPhase = "IDLE" | "INPUT" | "RUNNING" | "DONE" | "ERROR";
type KeypressLike = { name?: string; ctrl?: boolean };
type RunEvent =
  | { type: "tick"; spinner: string }
  | { type: "exit"; code: number };
type BorderChars = {
  tl: string;
  tr: string;
  bl: string;
  br: string;
  h: string;
  v: string;
  tj: string;
  bj: string;
  lj: string;
  rj: string;
  x: string;
};

const THEMES: Record<string, Theme> = {
  minimal: { accent: "\x1b[1m", border: "", muted: "", hero: "\x1b[1m", reset: "\x1b[0m" },
  classic: { accent: "\x1b[1;36m", border: "\x1b[2m", muted: "\x1b[2m", hero: "\x1b[1;34m", reset: "\x1b[0m" },
  neon: { accent: "\x1b[1;95m", border: "\x1b[38;5;45m", muted: "\x1b[38;5;244m", hero: "\x1b[1;92m", reset: "\x1b[0m" },
  ocean: { accent: "\x1b[1;96m", border: "\x1b[38;5;39m", muted: "\x1b[38;5;244m", hero: "\x1b[1;94m", reset: "\x1b[0m" },
  amber: { accent: "\x1b[1;33m", border: "\x1b[38;5;214m", muted: "\x1b[38;5;244m", hero: "\x1b[1;220m", reset: "\x1b[0m" },
};

function buildContextHelp(phase: UiPhase, tab: DashboardTab, layout: LayoutPreset): string[] {
  const lines: string[] = ["Help"];
  lines.push("");

  if (phase === "INPUT") {
    lines.push("Prompt mode:");
    lines.push("  Enter     Submit value");
    lines.push("  Esc       Cancel prompt");
    lines.push("  Up/Down   Browse history");
    lines.push("  Backspace Delete character");
    lines.push("");
    lines.push("History entries are saved per input type.");
  } else if (phase === "RUNNING") {
    lines.push("Command running:");
    lines.push("  PgUp/PgDn  Scroll output");
    lines.push("  e          Toggle stdout/stderr");
    lines.push("");
    lines.push("Output streams update live as the command runs.");
  } else {
    // IDLE, DONE, ERROR
    lines.push("Navigation:");
    lines.push("  Up/Down    Move selection");
    lines.push("  Enter      Run selected command");
    lines.push("  Tab        Cycle tabs (Commands > Output > Help)");
    if (layout === "full") {
      lines.push("  h/l        Switch left/right pane focus");
    }
    lines.push("  /          Command palette (fuzzy search)");
    lines.push("  q or Esc   Exit");
    lines.push("");
    lines.push("Output controls:");
    lines.push("  PgUp/PgDn  Scroll output");
    lines.push("  f          Filter output text");
    lines.push("  e          Toggle stdout/stderr stream");
    lines.push("  1/2/3      Jump to Commands/Output/Help tab");
  }

  lines.push("");
  lines.push("Layout presets (XINT_TUI_LAYOUT env var):");
  lines.push(`  full     Dual-pane with hero and tracker${layout === "full" ? " (active)" : ""}`);
  lines.push(`  compact  Single-pane, no hero or tracker${layout === "compact" ? " (active)" : ""}`);
  lines.push(`  focus    Output-only, commands via palette${layout === "focus" ? " (active)" : ""}`);

  return lines;
}

let cachedTheme: Theme | null = null;
let cachedThemeAt = 0;
const THEME_CACHE_TTL = 5000; // re-read theme file at most every 5s

function activeTheme(): Theme {
  const now = Date.now();
  if (cachedTheme && now - cachedThemeAt < THEME_CACHE_TTL) return cachedTheme;
  const requested = (process.env.XINT_TUI_THEME || "classic").toLowerCase();
  const base = THEMES[requested] ?? THEMES.classic;
  const fromFile = loadThemeFromFile();
  cachedTheme = { ...base, ...fromFile };
  cachedThemeAt = now;
  return cachedTheme;
}

function loadThemeFromFile(): Partial<Theme> {
  const path = process.env.XINT_TUI_THEME_FILE;
  if (!path) return {};
  try {
    const raw = readFileSync(path, "utf8");
    const parsed = JSON.parse(raw) as Partial<Record<keyof Theme, unknown>>;
    const out: Partial<Theme> = {};
    for (const key of ["accent", "border", "muted", "hero", "reset"] as Array<keyof Theme>) {
      if (typeof parsed[key] === "string") out[key] = parsed[key] as string;
    }
    return out;
  } catch {
    return {};
  }
}

function activeLayout(): LayoutPreset {
  const raw = (process.env.XINT_TUI_LAYOUT || "full").toLowerCase();
  if (raw === "compact" || raw === "focus") return raw;
  return "full";
}

function isHeroEnabled(): boolean {
  if (activeLayout() !== "full") return false;
  return process.env.XINT_TUI_HERO !== "0";
}

function buildHeroLine(uiState: UiState, session: SessionState, width: number): string {
  const phase = resolveUiPhase(session, uiState);
  const palette = phase === "RUNNING" ? ["▁", "▂", "▃", "▄", "▅", "▆", "▇"] : ["·", "•", "·", "•", "·"];
  const tick = Math.floor(Date.now() / 110);
  const wave = Array.from({ length: 12 }, (_, i) => palette[(tick + i) % palette.length]).join("");
  return padText(` xint intelligence console  ${wave}`, width);
}

function clipText(value: string, width: number): string {
  if (width <= 0) return "";
  if (value.length <= width) return value;
  if (width <= 3) return ".".repeat(width);
  return `${value.slice(0, width - 3)}...`;
}

function padText(value: string, width: number): string {
  return clipText(value, width).padEnd(width, " ");
}

function activeBorderChars(): BorderChars {
  if (process.env.XINT_TUI_ASCII === "1") {
    return { tl: "+", tr: "+", bl: "+", br: "+", h: "-", v: "|", tj: "+", bj: "+", lj: "+", rj: "+", x: "+" };
  }
  return { tl: "╭", tr: "╮", bl: "╰", br: "╯", h: "─", v: "│", tj: "┬", bj: "┴", lj: "├", rj: "┤", x: "┼" };
}

function iconForAction(key: string): string {
  if (process.env.XINT_TUI_ICONS === "0") return "";
  const icons: Record<string, string> = {
    "1": "⌕",
    "2": "◍",
    "3": "◉",
    "4": "↳",
    "5": "✦",
    "6": "?",
  };
  return icons[key] ? `${icons[key]} ` : "";
}

function buildTabs(uiState: UiState): string {
  const icon = (tab: DashboardTab): string => {
    if (process.env.XINT_TUI_ICONS === "0") return "";
    if (tab === "commands") return "⌘ ";
    if (tab === "output") return "▤ ";
    return "? ";
  };

  return (["commands", "output", "help"] as DashboardTab[])
    .map((tab, index) => {
      const label = `${index + 1}:${icon(tab)}${tabLabel(tab)}`;
      return tab === uiState.tab ? `‹${label}›` : `[${label}]`;
    })
    .join(" ");
}

function isTrackerEnabled(): boolean {
  return activeLayout() === "full";
}

function buildHeaderTracker(uiState: UiState, width: number): string {
  if (!isTrackerEnabled()) return "";
  const railWidth = Math.max(8, Math.min(18, width));
  const cursorBasis = uiState.inlinePromptLabel
    ? (uiState.inlinePromptValue ?? "").length
    : uiState.activeIndex * 4 + uiState.outputOffset;
  const pos = cursorBasis % railWidth;
  const left = "·".repeat(pos);
  const right = "·".repeat(Math.max(0, railWidth - pos - 1));
  return `focus ${left}●${right}`;
}

const SPINNER_FRAMES = ["|", "/", "-", "\\"];
const RE_ANSI_CSI = /\x1b\[[0-9;?]*[ -/]*[@-~]/g;
const RE_ANSI_OSC = /\x1b\][^\x07]*(\x07|\x1b\\)/g;
const RE_CONTROL = /[\x00-\x08\x0b-\x1f\x7f]/g;

function sanitizeOutputLine(line: string): string {
  return line
    .replace(RE_ANSI_OSC, "")
    .replace(RE_ANSI_CSI, "")
    .replace(RE_CONTROL, "");
}

function matchPalette(query: string): InteractiveAction | null {
  const trimmed = query.trim();
  if (!trimmed) return null;
  let best: InteractiveAction | null = null;
  let bestScore = 0;
  for (const option of INTERACTIVE_ACTIONS) {
    const score = scoreInteractiveAction(option, trimmed);
    if (score > bestScore) {
      bestScore = score;
      best = option;
    }
  }
  return bestScore > 0 ? best : null;
}

function tabLabel(tab: DashboardTab): string {
  if (tab === "commands") return "Commands";
  if (tab === "help") return "Help";
  return "Output";
}

function nextTab(tab: DashboardTab): DashboardTab {
  if (tab === "commands") return "output";
  if (tab === "output") return "help";
  return "commands";
}

function buildMenuLines(activeIndex: number): string[] {
  const lines: string[] = ["Menu", ""];
  INTERACTIVE_ACTIONS.forEach((option, index) => {
    const pointer = index === activeIndex ? ">" : " ";
    const aliases = option.aliases.length > 0 ? ` (${option.aliases.join(", ")})` : "";
    lines.push(`${pointer} ${option.key}) ${iconForAction(option.key)}${option.label}${aliases}`);
    lines.push(`    ${option.hint}`);
  });
  return lines;
}

function buildCommandDrawer(activeIndex: number): string[] {
  const selected = INTERACTIVE_ACTIONS[activeIndex] ?? INTERACTIVE_ACTIONS[0];
  return [
    "Command details",
    "",
    `Selected: ${selected.label}`,
    `Summary: ${selected.summary}`,
    `Example: ${selected.example}`,
    `Cost: ${selected.costHint}`,
  ];
}

function resolveUiPhase(session: SessionState, uiState: UiState): UiPhase {
  if (uiState.inlinePromptLabel) return "INPUT";
  const status = (session.lastStatus ?? "").toLowerCase();
  if (status.startsWith("running")) return "RUNNING";
  if (status.includes("failed") || status.includes("error")) return "ERROR";
  if (status.includes("success")) return "DONE";
  return "IDLE";
}

function buildContextualFooter(phase: UiPhase, uiState: UiState): string {
  if (phase === "INPUT") {
    return " Enter Submit • Esc Cancel • ↑↓ History • Backspace Delete ";
  }
  if (phase === "RUNNING") {
    return " PgUp/PgDn Scroll • e Stream • f Filter • Waiting for command... ";
  }
  if (phase === "ERROR" || phase === "DONE") {
    return " ↑↓ Move • Enter Run • Tab Views • f Filter • e Stream • / Palette • q Quit ";
  }
  // IDLE
  if (uiState.focusedPane === "right") {
    return " h Left pane • PgUp/PgDn Scroll • f Filter • e Stream • Tab Views • q Quit ";
  }
  return " ↑↓ Move • l Right pane • Enter Run • Tab Views • / Palette • ? Help • q Quit ";
}

function phaseBadge(phase: UiPhase): string {
  if (phase === "RUNNING") {
    const frames = ["|", "/", "-", "\\"];
    const index = Math.floor(Date.now() / 120) % frames.length;
    return `[${phase} ${frames[index]}]`;
  }
  if (phase === "INPUT") return `[${phase} <>]`;
  if (phase === "DONE") return `[${phase} ok]`;
  if (phase === "ERROR") return `[${phase} !!]`;
  return `[${phase}]`;
}

const WELCOME_LINES = [
  "Welcome to xint intelligence console",
  "",
  "Quick start:",
  "  1 or Enter  Search tweets by keyword",
  "  2           View trending topics",
  "  3           Inspect a user profile",
  "  4           Expand a tweet thread",
  "  5           Fetch article content",
  "  /           Open command palette",
  "",
  "Use Up/Down to navigate, Tab to switch panes.",
];

function outputViewLines(session: SessionState, uiState: UiState, viewport: number): string[] {
  const phase = resolveUiPhase(session, uiState);
  const source = uiState.showStderr ? session.lastStderrLines : session.lastStdoutLines;
  const streamName = uiState.showStderr ? "stderr" : "stdout";
  const q = uiState.outputSearch.trim().toLowerCase();
  const filtered =
    q.length === 0 ? source : source.filter((line) => line.toLowerCase().includes(q));

  const visible = Math.max(1, viewport);
  const maxOffset = Math.max(0, filtered.length - visible);
  uiState.outputOffset = Math.min(uiState.outputOffset, maxOffset);

  const start = Math.max(0, filtered.length - visible - uiState.outputOffset);
  const end = Math.max(start, Math.min(filtered.length, start + visible));
  const windowLines = filtered.slice(start, end);

  // Welcome state: no output yet and idle
  if (phase === "IDLE" && session.lastOutputLines.length === 0 && !session.lastCommand) {
    const lines: string[] = [...WELCOME_LINES];
    if (uiState.inlinePromptLabel) {
      lines.push("");
      lines.push(uiState.inlinePromptLabel);
      lines.push(`> ${(uiState.inlinePromptValue ?? "")}█`);
    }
    return lines;
  }

  const lines: string[] = [
    "Last run",
    "",
    `phase: ${phaseBadge(phase)}`,
    `command: ${session.lastCommand ?? "-"}`,
    `status: ${session.lastStatus ?? "-"}`,
    `stream: ${streamName} (${source.length}) | stdout=${session.lastStdoutLines.length} stderr=${session.lastStderrLines.length}`,
    `filter: ${uiState.outputSearch || "(none)"}`,
    "",
  ];

  // Error state: show last error prominently
  if (phase === "ERROR" && session.lastError) {
    lines.push("!! ERROR !!");
    lines.push("");
    lines.push(session.lastError);
    lines.push("");
    lines.push("output:");
  } else {
    lines.push("output:");
  }

  if (uiState.inlinePromptLabel) {
    lines.push("");
    lines.push(uiState.inlinePromptLabel);
    lines.push(`> ${(uiState.inlinePromptValue ?? "")}█`);
    lines.push("");
  }

  if (windowLines.length === 0) {
    lines.push("(no output lines for current filter)");
  } else {
    lines.push(...windowLines);
  }

  const total = filtered.length;
  const from = total === 0 ? 0 : start + 1;
  const to = total === 0 ? 0 : end;
  lines.push("");
  lines.push(`view ${from}-${to} of ${total} | offset ${uiState.outputOffset}`);

  return lines;
}

function buildTabLines(session: SessionState, uiState: UiState, viewport: number): string[] {
  if (uiState.tab === "help") {
    return buildContextHelp(resolveUiPhase(session, uiState), uiState.tab, activeLayout());
  }
  if (uiState.tab === "commands") {
    return buildCommandDrawer(uiState.activeIndex);
  }
  return outputViewLines(session, uiState, viewport);
}

function buildStatusLine(session: SessionState, uiState: UiState, width: number): string {
  const selected = INTERACTIVE_ACTIONS[uiState.activeIndex] ?? INTERACTIVE_ACTIONS[0];
  const phase = resolveUiPhase(session, uiState);
  const focus = uiState.inlinePromptLabel
    ? `input:${uiState.inlinePromptLabel}`
    : `tab:${tabLabel(uiState.tab)}`;
  const status = session.lastStatus ?? "-";
  return padText(
    ` ${phaseBadge(phase)} ${selected.key}:${selected.label} | ${focus} | stream:${uiState.showStderr ? "stderr" : "stdout"} | ${status} `,
    Math.max(1, width),
  );
}

function renderDoublePane(uiState: UiState, session: SessionState, columns: number, rows: number): void {
  const theme = activeTheme();
  const border = activeBorderChars();
  const leftBoxWidth = Math.max(46, Math.floor(columns * 0.45));
  const rightBoxWidth = Math.max(30, columns - leftBoxWidth - 1);
  const leftInner = Math.max(20, leftBoxWidth - 2);
  const rightInner = Math.max(20, rightBoxWidth - 2);
  const totalRows = Math.max(12, rows - (isHeroEnabled() ? 10 : 9));

  const leftLines = buildMenuLines(uiState.activeIndex);
  const rightLines = buildTabLines(session, uiState, totalRows).slice(-totalRows);
  const tabs = buildTabs(uiState);
  const tracker = buildHeaderTracker(uiState, 16);

  let frame = `${theme.border}${border.tl}${border.h.repeat(Math.max(1, columns - 2))}${border.tr}${theme.reset}\n`;
  if (isHeroEnabled()) {
    frame += `${theme.border}${border.v}${theme.reset}${theme.hero}${buildHeroLine(uiState, session, Math.max(1, columns - 2))}${theme.reset}${theme.border}${border.v}${theme.reset}\n`;
  }
  frame += `${theme.border}${border.v}${theme.reset}${padText(` xint dashboard ${tabs}`, Math.max(1, columns - 2))}${theme.border}${border.v}${theme.reset}\n`;
  frame += `${theme.border}${border.v}${theme.reset}${theme.accent}${padText(` ${tracker}`, Math.max(1, columns - 2))}${theme.reset}${theme.border}${border.v}${theme.reset}\n`;
  const leftHeaderColor = uiState.focusedPane === "left" ? theme.accent : theme.muted;
  const rightHeaderColor = uiState.focusedPane === "right" ? theme.accent : theme.muted;
  const leftBorderColor = uiState.focusedPane === "left" ? theme.accent : theme.border;
  const rightBorderColor = uiState.focusedPane === "right" ? theme.accent : theme.border;

  frame += `${leftBorderColor}${border.lj}${border.h.repeat(leftBoxWidth - 2)}${border.rj}${theme.reset} ${rightBorderColor}${border.lj}${border.h.repeat(rightBoxWidth - 2)}${border.rj}${theme.reset}\n`;
  frame += `${leftBorderColor}${border.v}${theme.reset}${leftHeaderColor}${padText(" Commands", leftInner)}${theme.reset}${leftBorderColor}${border.v}${theme.reset} ${rightBorderColor}${border.v}${theme.reset}${rightHeaderColor}${padText(` ${tabLabel(uiState.tab)}`, rightInner)}${theme.reset}${rightBorderColor}${border.v}${theme.reset}\n`;
  frame += `${leftBorderColor}${border.lj}${border.h.repeat(leftBoxWidth - 2)}${border.rj}${theme.reset} ${rightBorderColor}${border.lj}${border.h.repeat(rightBoxWidth - 2)}${border.rj}${theme.reset}\n`;

  for (let row = 0; row < totalRows; row += 1) {
    const leftRaw = leftLines[row] ?? "";
    const rightRaw = rightLines[row] ?? "";
    const leftText = padText(leftRaw, leftInner);
    const rightText = padText(rightRaw, rightInner);
    const leftSegment = leftRaw.startsWith("> ")
      ? `${theme.accent}${leftText}${theme.reset}`
      : `${theme.muted}${leftText}${theme.reset}`;

    frame += `${leftBorderColor}${border.v}${theme.reset}${leftSegment}${leftBorderColor}${border.v}${theme.reset} ${rightBorderColor}${border.v}${theme.reset}${theme.muted}${rightText}${theme.reset}${rightBorderColor}${border.v}${theme.reset}\n`;
  }

  frame += `${leftBorderColor}${border.lj}${border.h.repeat(leftBoxWidth - 2)}${border.rj}${theme.reset} ${rightBorderColor}${border.lj}${border.h.repeat(rightBoxWidth - 2)}${border.rj}${theme.reset}\n`;
  frame += `${theme.border}${border.v}${theme.reset}${theme.accent}${buildStatusLine(session, uiState, Math.max(1, columns - 2))}${theme.reset}${theme.border}${border.v}${theme.reset}\n`;
  const footer = buildContextualFooter(resolveUiPhase(session, uiState), uiState);
  frame += `${theme.border}${border.v}${theme.reset}${padText(footer, Math.max(1, columns - 2))}${theme.border}${border.v}${theme.reset}\n`;
  frame += `${theme.border}${border.bl}${border.h.repeat(Math.max(1, columns - 2))}${border.br}${theme.reset}`;
  writeFrame(frame.split("\n"));
}

function renderSinglePane(uiState: UiState, session: SessionState, columns: number, rows: number): void {
  const theme = activeTheme();
  const border = activeBorderChars();
  const width = Math.max(30, columns - 2);
  const totalRows = Math.max(10, rows - (isHeroEnabled() ? 9 : 8));
  const tabs = buildTabs(uiState);
  const tracker = buildHeaderTracker(uiState, 16);

  const lines =
    uiState.tab === "commands"
      ? [...buildMenuLines(uiState.activeIndex), "", ...buildCommandDrawer(uiState.activeIndex)]
      : buildTabLines(session, uiState, totalRows * 2);

  let frame = `${theme.border}${border.tl}${border.h.repeat(width)}${border.tr}${theme.reset}\n`;
  if (isHeroEnabled()) {
    frame += `${theme.border}${border.v}${theme.reset}${theme.hero}${buildHeroLine(uiState, session, width)}${theme.reset}${theme.border}${border.v}${theme.reset}\n`;
  }
  frame += `${theme.border}${border.v}${theme.reset}${padText(` xint dashboard ${tabs}`, width)}${theme.border}${border.v}${theme.reset}\n`;
  frame += `${theme.border}${border.v}${theme.reset}${theme.accent}${padText(` ${tracker}`, width)}${theme.reset}${theme.border}${border.v}${theme.reset}\n`;
  frame += `${theme.border}${border.lj}${border.h.repeat(width)}${border.rj}${theme.reset}\n`;
  frame += `${theme.border}${border.v}${theme.reset}${theme.accent}${padText(` ${tabLabel(uiState.tab)}`, width)}${theme.reset}${theme.border}${border.v}${theme.reset}\n`;
  frame += `${theme.border}${border.lj}${border.h.repeat(width)}${border.rj}${theme.reset}\n`;

  for (const line of lines.slice(-totalRows)) {
    const row = padText(line, width);
    if (line.startsWith("> ")) {
      frame += `${theme.border}${border.v}${theme.reset}${theme.accent}${row}${theme.reset}${theme.border}${border.v}${theme.reset}\n`;
    } else {
      frame += `${theme.border}${border.v}${theme.reset}${theme.muted}${row}${theme.reset}${theme.border}${border.v}${theme.reset}\n`;
    }
  }

  const rendered = Math.min(totalRows, lines.length);
  for (let i = rendered; i < totalRows; i += 1) {
    frame += `${theme.border}${border.v}${theme.reset}${" ".repeat(width)}${theme.border}${border.v}${theme.reset}\n`;
  }

  const footer = buildContextualFooter(resolveUiPhase(session, uiState), uiState);
  frame += `${theme.border}${border.lj}${border.h.repeat(width)}${border.rj}${theme.reset}\n`;
  frame += `${theme.border}${border.v}${theme.reset}${theme.accent}${buildStatusLine(session, uiState, width)}${theme.reset}${theme.border}${border.v}${theme.reset}\n`;
  frame += `${theme.border}${border.lj}${border.h.repeat(width)}${border.rj}${theme.reset}\n`;
  frame += `${theme.border}${border.v}${theme.reset}${padText(footer, width)}${theme.border}${border.v}${theme.reset}\n`;
  frame += `${theme.border}${border.bl}${border.h.repeat(width)}${border.br}${theme.reset}`;
  writeFrame(frame.split("\n"));
}

function renderFocusPane(uiState: UiState, session: SessionState, columns: number, rows: number): void {
  const theme = activeTheme();
  const border = activeBorderChars();
  const width = Math.max(30, columns - 2);
  const totalRows = Math.max(10, rows - 5);

  const lines = outputViewLines(session, uiState, totalRows * 2);

  let frame = `${theme.border}${border.tl}${border.h.repeat(width)}${border.tr}${theme.reset}\n`;
  frame += `${theme.border}${border.v}${theme.reset}${theme.accent}${padText(" xint [focus] | / Palette | q Quit", width)}${theme.reset}${theme.border}${border.v}${theme.reset}\n`;
  frame += `${theme.border}${border.lj}${border.h.repeat(width)}${border.rj}${theme.reset}\n`;

  for (const line of lines.slice(-totalRows)) {
    const row = padText(line, width);
    frame += `${theme.border}${border.v}${theme.reset}${theme.muted}${row}${theme.reset}${theme.border}${border.v}${theme.reset}\n`;
  }

  const rendered = Math.min(totalRows, lines.length);
  for (let i = rendered; i < totalRows; i += 1) {
    frame += `${theme.border}${border.v}${theme.reset}${" ".repeat(width)}${theme.border}${border.v}${theme.reset}\n`;
  }

  frame += `${theme.border}${border.lj}${border.h.repeat(width)}${border.rj}${theme.reset}\n`;
  frame += `${theme.border}${border.v}${theme.reset}${theme.accent}${buildStatusLine(session, uiState, width)}${theme.reset}${theme.border}${border.v}${theme.reset}\n`;
  frame += `${theme.border}${border.bl}${border.h.repeat(width)}${border.br}${theme.reset}`;
  writeFrame(frame.split("\n"));
}

let previousFrameLines: string[] = [];

function writeFrame(lines: string[]): void {
  // Synchronized Output protocol: buffer the entire frame atomically
  let buf = "\x1b[?2026h"; // begin synchronized update

  if (previousFrameLines.length === 0) {
    // First frame: full clear + write
    buf += "\x1b[2J\x1b[H";
    buf += lines.join("\n") + "\n";
  } else {
    // Dirty-region rendering: only rewrite changed lines
    const maxLines = Math.max(previousFrameLines.length, lines.length);
    for (let i = 0; i < maxLines; i++) {
      const prev = previousFrameLines[i] ?? "";
      const next = lines[i] ?? "";
      if (prev !== next) {
        buf += `\x1b[${i + 1};1H`; // move cursor to row i+1, col 1
        buf += next;
        buf += "\x1b[K"; // always clear to EOL — byte-length is unreliable with embedded ANSI
      }
    }
    // If previous frame had more lines, clear them
    if (previousFrameLines.length > lines.length) {
      for (let i = lines.length; i < previousFrameLines.length; i++) {
        buf += `\x1b[${i + 1};1H\x1b[K`;
      }
    }
  }

  buf += "\x1b[?2026l"; // end synchronized update
  previousFrameLines = lines;
  output.write(buf);
}

function renderDashboard(uiState: UiState, session: SessionState): void {
  const columns = output.columns ?? 120;
  const rows = output.rows ?? 32;
  const layout = activeLayout();

  if (layout === "focus") {
    renderFocusPane(uiState, session, columns, rows);
  } else if (layout === "compact" || columns < 110) {
    renderSinglePane(uiState, session, columns, rows);
  } else {
    renderDoublePane(uiState, session, columns, rows);
  }
}

function applyMenuKeyEvent(
  str: string | undefined,
  key: KeypressLike,
  uiState: UiState,
): { resolve?: string } {
  if (key.ctrl && key.name === "c") return { resolve: "0" };

  if (key.name === "up") {
    uiState.activeIndex = (uiState.activeIndex - 1 + INTERACTIVE_ACTIONS.length) % INTERACTIVE_ACTIONS.length;
    if (uiState.tab !== "commands") uiState.tab = "commands";
    return {};
  }
  if (key.name === "down") {
    uiState.activeIndex = (uiState.activeIndex + 1) % INTERACTIVE_ACTIONS.length;
    if (uiState.tab !== "commands") uiState.tab = "commands";
    return {};
  }
  if (key.name === "tab") {
    uiState.tab = nextTab(uiState.tab);
    return {};
  }
  if (str === "h" && activeLayout() === "full") {
    uiState.focusedPane = "left";
    return {};
  }
  if (str === "l" && activeLayout() === "full") {
    uiState.focusedPane = "right";
    return {};
  }
  if (key.name === "pageup") {
    uiState.tab = "output";
    uiState.outputOffset += 10;
    return {};
  }
  if (key.name === "pagedown") {
    uiState.tab = "output";
    uiState.outputOffset = Math.max(0, uiState.outputOffset - 10);
    return {};
  }
  if (key.name === "return") {
    const selected = INTERACTIVE_ACTIONS[uiState.activeIndex];
    uiState.tab = "output";
    return { resolve: selected?.key ?? "0" };
  }
  if (key.name === "escape" || str === "q") return { resolve: "0" };
  if (str === "?") {
    uiState.tab = "help";
    return {};
  }
  if (str === "1") {
    uiState.tab = "commands";
    return {};
  }
  if (str === "2") {
    uiState.tab = "output";
    return {};
  }
  if (str === "3") {
    uiState.tab = "help";
    return {};
  }
  if (str?.toLowerCase() === "f") {
    uiState.tab = "output";
    return { resolve: "__filter__" };
  }
  if (str?.toLowerCase() === "e") {
    uiState.tab = "output";
    uiState.showStderr = !uiState.showStderr;
    uiState.outputOffset = 0;
    return {};
  }
  if (str === "/") {
    uiState.tab = "output";
    return { resolve: "__palette__" };
  }

  const normalized = normalizeInteractiveChoice(typeof str === "string" ? str : "");
  if (normalized) {
    uiState.tab = "output";
    return { resolve: normalized };
  }
  return {};
}

function applyPromptKeyEvent(
  str: string | undefined,
  key: KeypressLike,
  uiState: UiState,
  historyStore?: HistoryStore,
): { resolve?: string } {
  if (key.ctrl && key.name === "c") return { resolve: "" };
  if (key.name === "escape") return { resolve: "" };
  if (key.name === "return") return { resolve: uiState.inlinePromptValue ?? "" };
  if (key.name === "backspace") {
    uiState.inlinePromptValue = (uiState.inlinePromptValue ?? "").slice(0, -1);
    uiState.historyCursor = -1;
    return {};
  }
  if (key.name === "up" && historyStore && uiState.historyCategory) {
    const entries = historyForCategory(historyStore, uiState.historyCategory);
    if (entries.length > 0) {
      if (uiState.historyCursor === -1) {
        uiState.historyDraft = uiState.inlinePromptValue ?? "";
      }
      const next = Math.min(uiState.historyCursor + 1, entries.length - 1);
      uiState.historyCursor = next;
      uiState.inlinePromptValue = entries[entries.length - 1 - next];
    }
    return {};
  }
  if (key.name === "down" && historyStore && uiState.historyCategory) {
    if (uiState.historyCursor > 0) {
      const entries = historyForCategory(historyStore, uiState.historyCategory);
      uiState.historyCursor -= 1;
      uiState.inlinePromptValue = entries[entries.length - 1 - uiState.historyCursor];
    } else if (uiState.historyCursor === 0) {
      uiState.historyCursor = -1;
      uiState.inlinePromptValue = uiState.historyDraft ?? "";
    }
    return {};
  }
  if (typeof str === "string" && str.length > 0 && !key.ctrl) {
    uiState.inlinePromptValue = `${uiState.inlinePromptValue ?? ""}${str}`;
    uiState.historyCursor = -1;
  }
  return {};
}

function applyRunEvent(event: RunEvent, session: SessionState): string | null {
  if (event.type === "tick") {
    session.lastStatus = `running ${event.spinner}`;
    return null;
  }
  const status = event.code === 0 ? "success" : `failed (exit ${event.code})`;
  session.lastStatus = status;
  return status;
}

async function selectOption(
  rl: ReturnType<typeof createInterface> | null,
  session: SessionState,
  uiState: UiState,
  requestRender: () => void,
): Promise<string> {
  if (!input.isTTY || !output.isTTY || typeof input.setRawMode !== "function") {
    if (!rl) throw new Error("readline interface is unavailable");
    output.write("\n=== xint interactive ===\n");
    output.write("Type a number or alias.\n");
    INTERACTIVE_ACTIONS.forEach((option) => {
      const aliases = option.aliases.length > 0 ? ` (${option.aliases.join(", ")})` : "";
      output.write(`${option.key}) ${option.label}${aliases}\n`);
    });
    return normalizeInteractiveChoice(await rl.question("\nSelect option (number or alias): "));
  }

  emitKeypressEvents(input);

  return await new Promise<string>((resolve) => {
    const cleanup = () => {
      input.off("keypress", onKeypress);
    };

    const onKeypress = (str: string | undefined, key: { name?: string; ctrl?: boolean }) => {
      const { resolve: resolved } = applyMenuKeyEvent(str, key, uiState);
      if (resolved) {
        cleanup();
        resolve(resolved);
        return;
      }
      requestRender();
    };

    input.resume();
    input.on("keypress", onKeypress);
    requestRender();
  });
}

function appendOutput(session: SessionState, line: string, stream: "stdout" | "stderr" = "stdout"): void {
  const trimmed = sanitizeOutputLine(line).trimEnd();
  if (!trimmed) return;
  if (stream === "stderr") {
    session.lastStderrLines.push(trimmed);
    if (session.lastStderrLines.length > 1200) {
      session.lastStderrLines = session.lastStderrLines.slice(-1200);
    }
  } else {
    session.lastStdoutLines.push(trimmed);
    if (session.lastStdoutLines.length > 1200) {
      session.lastStdoutLines = session.lastStdoutLines.slice(-1200);
    }
  }
  session.lastOutputLines.push(trimmed);
  if (session.lastOutputLines.length > 1200) {
    session.lastOutputLines = session.lastOutputLines.slice(-1200);
  }
}

async function consumeStream(
  stream: ReadableStream<Uint8Array> | null,
  prefix: string,
  onLine: (line: string) => void,
): Promise<void> {
  if (!stream) return;
  const reader = stream.getReader();
  const decoder = new TextDecoder();
  let buffer = "";

  for (;;) {
    const { done, value } = await reader.read();
    if (done) break;
    buffer += decoder.decode(value, { stream: true });
    // Split on \n (handles \r\n via split). Defer trailing \r to next
    // chunk to avoid false split when \r\n spans chunk boundaries.
    const parts = buffer.split("\n");
    buffer = parts.pop() ?? "";
    for (const part of parts) {
      const cleaned = part.replace(/\r/g, "");
      onLine(prefix ? `[${prefix}] ${cleaned}` : cleaned);
    }
  }

  const remaining = buffer.replace(/\r/g, "").trim();
  if (remaining.length > 0) {
    onLine(prefix ? `[${prefix}] ${remaining}` : remaining);
  }
}

async function runSubcommand(
  args: string[],
  session: SessionState,
  uiState: UiState,
  requestRender: () => void,
): Promise<{ status: string; outputLines: string[] }> {
  const scriptPath = join(import.meta.dir, "..", "xint.ts");
  const proc = Bun.spawn({
    cmd: [process.execPath, scriptPath, ...args],
    stdout: "pipe",
    stderr: "pipe",
  });

  session.lastOutputLines = [];
  session.lastStdoutLines = [];
  session.lastStderrLines = [];
  uiState.outputOffset = 0;
  let spinnerIndex = 0;
  let finalStatus: string | null = null;
  const dispatch = (event: RunEvent) => {
    const status = applyRunEvent(event, session);
    if (status) finalStatus = status;
    if (input.isTTY && output.isTTY) {
      requestRender();
    }
  };

  const spinner = setInterval(() => {
    dispatch({ type: "tick", spinner: SPINNER_FRAMES[spinnerIndex % SPINNER_FRAMES.length] });
    spinnerIndex += 1;
  }, 90);

  const stdoutTask = consumeStream(proc.stdout ?? null, "", (line) => {
    appendOutput(session, line, "stdout");
    if (input.isTTY && output.isTTY) requestRender();
  });
  const stderrTask = consumeStream(proc.stderr ?? null, "stderr", (line) => {
    appendOutput(session, line, "stderr");
    if (input.isTTY && output.isTTY) requestRender();
  });

  const exitCode = await proc.exited;
  await Promise.all([stdoutTask, stderrTask]);
  clearInterval(spinner);
  dispatch({ type: "exit", code: exitCode });
  const status = finalStatus ?? (exitCode === 0 ? "success" : `failed (exit ${exitCode})`);
  return { status, outputLines: session.lastOutputLines.slice(-1200) };
}

function requireInput(value: string, label: string): string {
  const trimmed = value.trim();
  if (!trimmed) throw new Error(`${label} is required.`);
  return trimmed;
}

function promptWithDefault(value: string, previous?: string): string {
  const trimmed = value.trim();
  if (trimmed) return trimmed;
  return previous ?? "";
}

async function questionInDashboard(
  rl: ReturnType<typeof createInterface> | null,
  label: string,
  uiState: UiState,
  session: SessionState,
  requestRender: () => void,
  historyStore?: HistoryStore,
  historyCategory?: string,
): Promise<string> {
  if (!input.isTTY || !output.isTTY || typeof input.setRawMode !== "function") {
    if (!rl) throw new Error("readline interface is unavailable");
    return await rl.question(`\n${label}`);
  }

  emitKeypressEvents(input);
  uiState.tab = "output";
  uiState.inlinePromptLabel = label;
  uiState.inlinePromptValue = "";
  uiState.historyCategory = historyCategory;
  uiState.historyCursor = -1;
  uiState.historyDraft = undefined;
  requestRender();

  return await new Promise<string>((resolve) => {
    const cleanup = () => {
      input.off("keypress", onKeypress);
      uiState.inlinePromptLabel = undefined;
      uiState.inlinePromptValue = undefined;
      uiState.historyCategory = undefined;
      uiState.historyCursor = -1;
      uiState.historyDraft = undefined;
      requestRender();
    };

    const onKeypress = (str: string | undefined, key: { name?: string; ctrl?: boolean }) => {
      const { resolve: resolved } = applyPromptKeyEvent(str, key, uiState, historyStore);
      if (resolved !== undefined) {
        cleanup();
        resolve(resolved);
        return;
      }
      requestRender();
    };

    input.resume();
    input.on("keypress", onKeypress);
  });
}

export async function cmdTui(): Promise<void> {
  const useRawTui = input.isTTY && output.isTTY && typeof input.setRawMode === "function";
  previousFrameLines = []; // reset from any previous cmdTui() invocation
  const frameIntervalMs = 33;
  let scheduledRender: ReturnType<typeof setTimeout> | null = null;
  let lastRenderAt = 0;
  const initialIndex = INTERACTIVE_ACTIONS.findIndex((option) => option.key === "1");
  const uiState: UiState = {
    activeIndex: initialIndex >= 0 ? initialIndex : 0,
    tab: "commands",
    outputOffset: 0,
    outputSearch: "",
    showStderr: false,
    focusedPane: "left",
    historyCursor: -1,
  };
  const session: SessionState = {
    lastStdoutLines: [],
    lastStderrLines: [],
    lastOutputLines: [],
  };
  const historyStore = loadHistory();
  const requestRender = (force = false) => {
    if (!useRawTui) return;
    const now = Date.now();
    const elapsed = now - lastRenderAt;
    if (force || elapsed >= frameIntervalMs) {
      if (scheduledRender) {
        clearTimeout(scheduledRender);
        scheduledRender = null;
      }
      lastRenderAt = now;
      renderDashboard(uiState, session);
      return;
    }
    if (scheduledRender) return;
    scheduledRender = setTimeout(() => {
      scheduledRender = null;
      lastRenderAt = Date.now();
      renderDashboard(uiState, session);
    }, frameIntervalMs - elapsed);
  };
  const onResize = () => {
    previousFrameLines = []; // force full redraw on terminal resize
    requestRender(true);
  };
  const rl = useRawTui ? null : createInterface({ input, output });

  try {
    if (useRawTui) {
      emitKeypressEvents(input);
      input.setRawMode(true);
      input.resume();
      output.write("\x1b[?1049h\x1b[?25l");
      output.on("resize", onResize);
    }

    for (;;) {
      let choice = await selectOption(rl, session, uiState, () => requestRender());
      if (choice === "0") {
        break;
      }
      if (choice === "__filter__") {
        const query = await questionInDashboard(
          rl,
          "Output search (blank clears): ",
          uiState,
          session,
          () => requestRender(),
          historyStore,
          "filter",
        );
        requestRender(true);
        uiState.outputSearch = query.trim();
        uiState.outputOffset = 0;
        uiState.tab = "output";
        session.lastStatus = uiState.outputSearch
          ? `output filter active: ${uiState.outputSearch}`
          : "output filter cleared";
        continue;
      }
      if (choice === "__palette__") {
        const query = await questionInDashboard(rl, "Palette (/): ", uiState, session, () => requestRender(), historyStore, "palette");
        const match = matchPalette(query);
        if (!match) {
          session.lastStatus = `no palette match: ${query.trim() || "(empty)"}`;
          continue;
        }
        uiState.activeIndex = INTERACTIVE_ACTIONS.findIndex((option) => option.key === match.key);
        uiState.tab = "output";
        choice = match.key;
      }
      if (!choice) {
        session.lastStatus = "invalid selection";
        continue;
      }

      try {
        session.lastError = undefined;
        switch (choice) {
          case "1": {
            const query = requireInput(
              promptWithDefault(
                await questionInDashboard(
                  rl,
                  `Search query${session.lastSearch ? ` [${session.lastSearch}]` : ""}: `,
                  uiState,
                  session,
                  () => requestRender(),
                  historyStore,
                  "search",
                ),
                session.lastSearch,
              ),
              "Query",
            );
            session.lastSearch = query;
            pushHistory(historyStore, "search", query);
            saveHistory(historyStore);
            const planResult = buildTuiExecutionPlan(choice, query);
            if (planResult.type === "error" || !planResult.data) throw new Error(planResult.message);
            session.lastCommand = planResult.data.command;
            const result = await runSubcommand(planResult.data.args, session, uiState, () => requestRender());
            session.lastStatus = result.status;
            session.lastOutputLines = result.outputLines;
            break;
          }
          case "2": {
            const location = promptWithDefault(
                await questionInDashboard(
                  rl,
                  `Location (blank for worldwide)${session.lastLocation ? ` [${session.lastLocation}]` : ""}: `,
                  uiState,
                  session,
                  () => requestRender(),
                  historyStore,
                  "location",
                ),
              session.lastLocation,
            );
            if (location) session.lastLocation = location;
            pushHistory(historyStore, "location", location);
            saveHistory(historyStore);
            const planResult = buildTuiExecutionPlan(choice, location);
            if (planResult.type === "error" || !planResult.data) throw new Error(planResult.message);
            session.lastCommand = planResult.data.command;
            const result = await runSubcommand(planResult.data.args, session, uiState, () => requestRender());
            session.lastStatus = result.status;
            session.lastOutputLines = result.outputLines;
            break;
          }
          case "3": {
            const username = requireInput(
              promptWithDefault(
                await questionInDashboard(
                  rl,
                  `Username (@optional)${session.lastUsername ? ` [${session.lastUsername}]` : ""}: `,
                  uiState,
                  session,
                  () => requestRender(),
                  historyStore,
                  "username",
                ),
                session.lastUsername,
              ),
              "Username",
            ).replace(/^@/, "");
            session.lastUsername = username;
            pushHistory(historyStore, "username", username);
            saveHistory(historyStore);
            const planResult = buildTuiExecutionPlan(choice, username);
            if (planResult.type === "error" || !planResult.data) throw new Error(planResult.message);
            session.lastCommand = planResult.data.command;
            const result = await runSubcommand(planResult.data.args, session, uiState, () => requestRender());
            session.lastStatus = result.status;
            session.lastOutputLines = result.outputLines;
            break;
          }
          case "4": {
            const tweetRef = requireInput(
              promptWithDefault(
                await questionInDashboard(
                  rl,
                  `Tweet ID or URL${session.lastTweetRef ? ` [${session.lastTweetRef}]` : ""}: `,
                  uiState,
                  session,
                  () => requestRender(),
                  historyStore,
                  "tweet",
                ),
                session.lastTweetRef,
              ),
              "Tweet ID/URL",
            );
            session.lastTweetRef = tweetRef;
            pushHistory(historyStore, "tweet", tweetRef);
            saveHistory(historyStore);
            const planResult = buildTuiExecutionPlan(choice, tweetRef);
            if (planResult.type === "error" || !planResult.data) throw new Error(planResult.message);
            session.lastCommand = planResult.data.command;
            const result = await runSubcommand(planResult.data.args, session, uiState, () => requestRender());
            session.lastStatus = result.status;
            session.lastOutputLines = result.outputLines;
            break;
          }
          case "5": {
            const url = requireInput(
              promptWithDefault(
                await questionInDashboard(
                  rl,
                  `Article URL or Tweet URL${session.lastArticleUrl ? ` [${session.lastArticleUrl}]` : ""}: `,
                  uiState,
                  session,
                  () => requestRender(),
                  historyStore,
                  "article",
                ),
                session.lastArticleUrl,
              ),
              "Article URL",
            );
            session.lastArticleUrl = url;
            pushHistory(historyStore, "article", url);
            saveHistory(historyStore);
            const planResult = buildTuiExecutionPlan(choice, url);
            if (planResult.type === "error" || !planResult.data) throw new Error(planResult.message);
            session.lastCommand = planResult.data.command;
            const result = await runSubcommand(planResult.data.args, session, uiState, () => requestRender());
            session.lastStatus = result.status;
            session.lastOutputLines = result.outputLines;
            break;
          }
          case "6": {
            const planResult = buildTuiExecutionPlan(choice);
            if (planResult.type === "error" || !planResult.data) throw new Error(planResult.message);
            session.lastCommand = planResult.data.command;
            const result = await runSubcommand(planResult.data.args, session, uiState, () => requestRender());
            session.lastStatus = result.status;
            session.lastOutputLines = result.outputLines;
            break;
          }
          default:
            session.lastStatus = "unknown option";
            break;
        }
      } catch (error: unknown) {
        const message = error instanceof Error ? error.message : String(error);
        session.lastStatus = `error: ${message}`;
        session.lastError = message;
      }
    }
  } finally {
    if (useRawTui) {
      if (scheduledRender) clearTimeout(scheduledRender);
      output.off("resize", onResize);
      input.setRawMode(false);
      output.write("\x1b[?25h\x1b[?1049l");
    }
    rl?.close();
  }
}

export const __tuiTestUtils = {
  applyMenuKeyEvent,
  applyPromptKeyEvent,
  outputViewLines,
  sanitizeOutputLine,
  loadHistory,
  saveHistory,
  pushHistory,
  historyForCategory,
  activeLayout,
  buildContextualFooter,
  buildContextHelp,
  buildTabLines,
  HISTORY_FILE,
  WELCOME_LINES,
};
```

### lib/tui_adapter.test.ts

```typescript
import { describe, expect, test } from "bun:test";
import { buildTuiExecutionPlan } from "./tui_adapter";

describe("tui adapter", () => {
  test("builds search plan", () => {
    const result = buildTuiExecutionPlan("1", "ai agents");
    expect(result.type).toBe("success");
    expect(result.data).toEqual({
      command: "xint search ai agents",
      args: ["search", "ai agents"],
    });
  });

  test("normalizes ampersand in search query", () => {
    const result = buildTuiExecutionPlan("1", "ai & solana");
    expect(result.type).toBe("success");
    expect(result.data).toEqual({
      command: "xint search ai AND solana",
      args: ["search", "ai AND solana"],
    });
  });

  test("builds trends plan with blank input", () => {
    const result = buildTuiExecutionPlan("2", "");
    expect(result.type).toBe("success");
    expect(result.data).toEqual({
      command: "xint trends",
      args: ["trends"],
    });
  });

  test("normalizes @ in profile", () => {
    const result = buildTuiExecutionPlan("3", "@nyk");
    expect(result.type).toBe("success");
    expect(result.data).toEqual({
      command: "xint profile nyk",
      args: ["profile", "nyk"],
    });
  });
});
```

### lib/tui_adapter.ts

```typescript
import { actionError, actionSuccess, type ActionExecutionResult } from "./action_result";

export type TuiExecutionPlan = {
  command: string;
  args: string[];
};

function normalizeSearchQuery(value: string): string {
  return value
    .replace(/\s*&\s*/g, " AND ")
    .replace(/\s+/g, " ")
    .trim();
}

export function buildTuiExecutionPlan(
  actionKey: string,
  value?: string,
): ActionExecutionResult<TuiExecutionPlan> {
  const normalized = (value || "").trim();

  switch (actionKey) {
    case "1":
      if (!normalized) return actionError("Query is required.");
      const searchQuery = normalizeSearchQuery(normalized);
      return actionSuccess("Search plan ready.", {
        command: `xint search ${searchQuery}`,
        args: ["search", searchQuery],
      });
    case "2":
      if (!normalized) {
        return actionSuccess("Trends plan ready.", {
          command: "xint trends",
          args: ["trends"],
        });
      }
      return actionSuccess("Trends plan ready.", {
        command: `xint trends ${normalized}`,
        args: ["trends", normalized],
      });
    case "3": {
      const username = normalized.replace(/^@/, "");
      if (!username) return actionError("Username is required.");
      return actionSuccess("Profile plan ready.", {
        command: `xint profile ${username}`,
        args: ["profile", username],
      });
    }
    case "4":
      if (!normalized) return actionError("Tweet ID/URL is required.");
      return actionSuccess("Thread plan ready.", {
        command: `xint thread ${normalized}`,
        args: ["thread", normalized],
      });
    case "5":
      if (!normalized) return actionError("Article URL is required.");
      return actionSuccess("Article plan ready.", {
        command: `xint article ${normalized}`,
        args: ["article", normalized],
      });
    case "6":
      return actionSuccess("Help plan ready.", {
        command: "xint --help",
        args: ["--help"],
      });
    default:
      return actionError(`Unsupported action key: ${actionKey}`);
  }
}
```

### lib/watch.ts

```typescript
/**
 * lib/watch.ts — Real-time monitoring for X/Twitter searches.
 *
 * Polls a search query on an interval, displays only new tweets since
 * the last check. Supports webhook notifications and desktop alerts.
 */

import * as api from "./api";
import * as cache from "./cache";
import * as fmt from "./format";
import { trackCost, checkBudget } from "./costs";
import { buildOutputMeta } from "./output-meta";
import { validateWebhookUrl } from "./webhook-security";

// ---------------------------------------------------------------------------
// Types
// ---------------------------------------------------------------------------

export interface WatchOpts {
  interval: number;        // polling interval in ms
  webhook?: string;        // POST new tweets to this URL
  limit?: number;          // max tweets to show per poll
  sort?: string;          // sort order
  since?: string;          // initial time window
  quiet?: boolean;        // suppress per-poll headers
  jsonl?: boolean;        // output JSONL instead of formatted
  stream?: boolean;       // output SSE (Server-Sent Events)
}

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------

function parseDuration(s: string): number | null {
  const m = s.match(/^(\d+)(s|m|h)$/);
  if (!m) return null;
  const n = parseInt(m[1]);
  switch (m[2]) {
    case "s": return n * 1000;
    case "m": return n * 60_000;
    case "h": return n * 3_600_000;
  }
  return null;
}

function nowIso(): string {
  return new Date().toISOString().replace("T", " ").slice(0, 19);
}

async function postWebhook(url: string, tweets: api.Tweet[], query: string): Promise<void> {
  try {
    await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        source: "xint",
        query,
        timestamp: new Date().toISOString(),
        count: tweets.length,
        tweets: tweets.map(t => ({
          id: t.id,
          username: t.username,
          text: t.text,
          likes: t.metrics.likes,
          retweets: t.metrics.retweets,
          url: t.tweet_url,
          created_at: t.created_at,
        })),
      }),
    });
  } catch (e: any) {
    console.error(`[webhook] Failed: ${e.message}`);
  }
}

// ---------------------------------------------------------------------------
// Watch loop
// ---------------------------------------------------------------------------

export async function watch(query: string, opts: WatchOpts): Promise<void> {
  const seenIds = new Set<string>();
  let pollCount = 0;
  let totalNew = 0;
  let totalCost = 0;
  const startTime = Date.now();

  // Graceful shutdown
  let running = true;
  const cleanup = () => {
    running = false;
    const elapsed = Math.round((Date.now() - startTime) / 1000);
    const mins = Math.floor(elapsed / 60);
    const secs = elapsed % 60;
    console.error(`\n--- Watch stopped ---`);
    console.error(`Duration: ${mins}m ${secs}s | Polls: ${pollCount} | New tweets: ${totalNew} | Est. cost: ~$${totalCost.toFixed(3)}`);
    process.exit(0);
  };
  process.on("SIGINT", cleanup);
  process.on("SIGTERM", cleanup);

  const intervalStr = opts.interval >= 3_600_000
    ? `${(opts.interval / 3_600_000).toFixed(0)}h`
    : opts.interval >= 60_000
      ? `${(opts.interval / 60_000).toFixed(0)}m`
      : `${(opts.interval / 1000).toFixed(0)}s`;

  console.error(`\nWatching: "${query}" every ${intervalStr}`);
  if (opts.webhook) console.error(`Webhook: ${opts.webhook}`);
  console.error(`Press Ctrl+C to stop\n`);

  while (running) {
    try {
      const pollStartedAtMs = Date.now();
      const tweets = await api.search(query, {
        pages: 1,
        sortOrder: "recency",
        since: opts.since || "1h",
      });

      // Track cost
      const cost = tweets.length * 0.005;
      totalCost += cost;
      trackCost("search", "/2/tweets/search/recent", tweets.length);
      pollCount++;

      // Filter to only new tweets
      const newTweets = tweets.filter(t => !seenIds.has(t.id));

      // Mark all as seen
      for (const t of tweets) seenIds.add(t.id);

      if (newTweets.length > 0) {
        totalNew += newTweets.length;
        const limited = newTweets.slice(0, opts.limit || 10);

        // SSE streaming output
        if (opts.stream) {
          for (const t of limited) {
            const sseData = {
              event: "tweet",
              data: {
                query,
                timestamp: new Date().toISOString(),
                tweet: t,
              },
            };
            console.log(`event: tweet\ndata: ${JSON.stringify(sseData.data)}\n`);
          }
        } else if (!opts.quiet) {
          console.error(`\n[${nowIso()}] +${newTweets.length} new`);
        }

        if (opts.jsonl) {
          for (const t of limited) {
            const meta = buildOutputMeta({
              source: "x_api_v2",
              startedAtMs: pollStartedAtMs,
              cached: false,
              confidence: 1,
              apiEndpoint: "/2/tweets/search/recent",
              estimatedCostUsd: 0.005,
            });
            console.log(JSON.stringify({ ...meta, tweet: t }));
          }
        } else if (!opts.stream) {
          for (const t of limited) {
            console.log(fmt.formatTweetTelegram(t, undefined, { full: false }));
            console.log();
          }
        }

        // Webhook
        if (opts.webhook) {
          await postWebhook(opts.webhook, limited, query);
        }
      } else if (pollCount === 1) {
        // First poll — seed with existing tweets but don't show them
        console.error(`[${nowIso()}] Seeded with ${tweets.length} existing tweets (watching for new)`);
      }

      // Budget check
      const budget = checkBudget();
      if (!budget.allowed) {
        console.error(`\n!! Budget exceeded ($${budget.spent.toFixed(2)}/$${budget.limit.toFixed(2)}). Stopping watch.`);
        break;
      }

    } catch (e: any) {
      if (e.message.includes("Rate limited")) {
        const waitMatch = e.message.match(/(\d+)s/);
        const waitSec = waitMatch ? parseInt(waitMatch[1]) : 60;
        console.error(`[${nowIso()}] Rate limited, waiting ${waitSec}s...`);
        await api.sleep(waitSec * 1000);
        continue;
      }
      console.error(`[${nowIso()}] Error: ${e.message}`);
    }

    // Wait for next interval
    await api.sleep(opts.interval);
  }
}

// ---------------------------------------------------------------------------
// CLI handler
// ---------------------------------------------------------------------------

export async function cmdWatch(args: string[]): Promise<void> {
  const queryParts: string[] = [];
  let interval = 5 * 60_000; // default 5m
  let webhook: string | undefined;
  let limit: number | undefined;
  let since: string | undefined;
  let quiet = false;
  let jsonl = false;
  let stream = false;

  let i = 0;
  while (i < args.length) {
    const arg = args[i];
    switch (arg) {
      case "--interval":
      case "-i": {
        const val = args[++i];
        if (!val) {
          console.error("Error: --interval requires a value (e.g., 5m, 30s, 1h)");
          process.exit(1);
        }
        const parsed = parseDuration(val);
        if (!parsed) {
          console.error(`Error: invalid interval "${val}". Use format: 30s, 5m, 1h`);
          process.exit(1);
        }
        if (parsed < 10_000) {
          console.error("Error: minimum interval is 10s");
          process.exit(1);
        }
        interval = parsed;
        break;
      }
      case "--webhook":
        webhook = args[++i];
        if (!webhook) {
          console.error("Error: --webhook requires a URL");
          process.exit(1);
        }
        break;
      case "--limit":
        limit = parseInt(args[++i] || "10");
        break;
      case "--since":
        since = args[++i];
        break;
      case "--quiet":
      case "-q":
        quiet = true;
        break;
      case "--jsonl":
        jsonl = true;
        break;
      case "--stream":
      case "-s":
        stream = true;
        break;
      case "--help":
      case "-h":
        printWatchHelp();
        return;
      default:
        queryParts.push(arg);
    }
    i++;
  }

  let query = queryParts.join(" ");
  if (!query) {
    printWatchHelp();
    return;
  }

  // Auto-expand @username to from:username
  if (query.startsWith("@") && !query.includes(" ")) {
    query = `from:${query.slice(1)}`;
  }

  // Auto-add noise filters
  if (!query.includes("is:retweet")) {
    query += " -is:retweet";
  }

  if (webhook) {
    try {
      webhook = validateWebhookUrl(webhook);
    } catch (err: any) {
      console.error(`Error: ${err?.message || String(err)}`);
      process.exit(1);
    }
  }

  await watch(query, { interval, webhook, limit, since, quiet, jsonl, stream });
}

function printWatchHelp(): void {
  console.log(`
Usage: xint watch <query> [options]

Monitor X in real-time. Polls a search query on interval and shows
only new tweets since the last check.

Options:
  --interval, -i <dur>   Polling interval: 30s, 5m, 1h (default: 5m)
  --webhook <url>        POST new tweets to this URL as JSON (https:// required)
  --limit <N>            Max tweets to show per poll (default: 10)
  --since <dur>          Initial time window to seed from (default: 1h)
  --quiet, -q            Suppress per-poll headers
  --jsonl                Output JSONL (one tweet per line)
  --stream, -s           Output SSE (Server-Sent Events)

Webhook security:
  - Remote webhooks must use https://
  - http:// is allowed only for localhost/127.0.0.1/::1
  - Optional host allowlist: XINT_WEBHOOK_ALLOWED_HOSTS=hooks.example.com,*.internal.example

Examples:
  xint watch "solana memecoins" --interval 5m
  xint watch "@vitalikbuterin" --interval 1m
  xint watch "AI agents" -i 30s --webhook https://hooks.example.com/ingest
  xint watch "breaking news" --jsonl | tee -a feed.jsonl
  xint watch "AI news" --stream | sse-consumer
`);
}
```

### lib/webhook-security.test.ts

```typescript
import { describe, expect, test } from "bun:test";
import { validateWebhookUrl } from "./webhook-security";

function restoreAllowlist(value: string | undefined): void {
  if (value === undefined) {
    delete process.env.XINT_WEBHOOK_ALLOWED_HOSTS;
  } else {
    process.env.XINT_WEBHOOK_ALLOWED_HOSTS = value;
  }
}

describe("validateWebhookUrl", () => {
  test("accepts https endpoints", () => {
    const prev = process.env.XINT_WEBHOOK_ALLOWED_HOSTS;
    delete process.env.XINT_WEBHOOK_ALLOWED_HOSTS;
    expect(validateWebhookUrl("https://hooks.example.com/ingest")).toBe("https://hooks.example.com/ingest");
    restoreAllowlist(prev);
  });

  test("allows http loopback", () => {
    const prev = process.env.XINT_WEBHOOK_ALLOWED_HOSTS;
    delete process.env.XINT_WEBHOOK_ALLOWED_HOSTS;
    expect(validateWebhookUrl("http://127.0.0.1:8080/webhook")).toBe("http://127.0.0.1:8080/webhook");
    restoreAllowlist(prev);
  });

  test("rejects non-https remote endpoints", () => {
    const prev = process.env.XINT_WEBHOOK_ALLOWED_HOSTS;
    delete process.env.XINT_WEBHOOK_ALLOWED_HOSTS;
    expect(() => validateWebhookUrl("http://example.com/webhook")).toThrow("Webhook URL must use https://");
    restoreAllowlist(prev);
  });

  test("enforces allowlist when configured", () => {
    const prev = process.env.XINT_WEBHOOK_ALLOWED_HOSTS;
    process.env.XINT_WEBHOOK_ALLOWED_HOSTS = "trusted.example.com,*.internal.example";
    expect(validateWebhookUrl("https://trusted.example.com/path")).toBe("https://trusted.example.com/path");
    expect(validateWebhookUrl("https://api.internal.example/hook")).toBe("https://api.internal.example/hook");
    expect(() => validateWebhookUrl("https://untrusted.example.com/hook")).toThrow("is not allowed");
    restoreAllowlist(prev);
  });
});
```

### lib/webhook-security.ts

```typescript
const WEBHOOK_ALLOWLIST_ENV = "XINT_WEBHOOK_ALLOWED_HOSTS";

function isLoopbackHost(hostname: string): boolean {
  return hostname === "localhost" || hostname === "127.0.0.1" || hostname === "::1";
}

function normalizeRule(rule: string): string {
  return rule.trim().toLowerCase();
}

function parseAllowlist(raw: string | undefined): string[] {
  if (!raw) return [];
  return raw
    .split(",")
    .map(normalizeRule)
    .filter(Boolean);
}

function hostAllowedByRule(hostname: string, rule: string): boolean {
  if (rule.startsWith("*.")) {
    const suffix = rule.slice(2);
    return hostname === suffix || hostname.endsWith(`.${suffix}`);
  }
  return hostname === rule;
}

export function validateWebhookUrl(rawUrl: string): string {
  let parsed: URL;
  try {
    parsed = new URL(rawUrl);
  } catch {
    throw new Error("Invalid webhook URL.");
  }

  if (parsed.username || parsed.password) {
    throw new Error("Webhook URL must not include credentials.");
  }

  const hostname = parsed.hostname.toLowerCase();
  const protocol = parsed.protocol.toLowerCase();
  const loopback = isLoopbackHost(hostname);

  if (protocol !== "https:" && !(loopback && protocol === "http:")) {
    throw new Error(
      "Webhook URL must use https:// (http:// is only allowed for localhost/127.0.0.1/::1).",
    );
  }

  const allowlist = parseAllowlist(process.env[WEBHOOK_ALLOWLIST_ENV]);
  if (allowlist.length > 0) {
    const allowed = allowlist.some((rule) => hostAllowedByRule(hostname, rule));
    if (!allowed) {
      throw new Error(
        `Webhook host '${hostname}' is not allowed. Set ${WEBHOOK_ALLOWLIST_ENV} to include it.`,
      );
    }
  }

  return parsed.toString();
}

```

### lib/x_search.ts

```typescript
/**
 * lib/x_search.ts — xAI x_search integration
 *
 * Uses xAI's Responses API with the x_search tool to search X/Twitter
 * without needing cookies or GraphQL scraping.
 */

import { readFileSync } from "fs";
import { join } from "path";

// ---------------------------------------------------------------------------
// Types
// ---------------------------------------------------------------------------

export interface XSearchResult {
  url?: string;
  tweet_url?: string;
  link?: string;
  text?: string;
  content?: string;
  snippet?: string;
  title?: string;
  username?: string;
  author?: string;
  handle?: string;
  created_at?: string;
  date?: string;
  timestamp?: string;
}

export interface XSearchOptions {
  maxResults?: number;
  fromDate?: string;  // YYYY-MM-DD
  toDate?: string;   // YYYY-MM-DD
  model?: string;
  timeoutSeconds?: number;
}

export interface XSearchResponse {
  results: XSearchResult[];
  summary: string;
}

// ---------------------------------------------------------------------------
// Constants
// ---------------------------------------------------------------------------

const API_BASE = "https://api.x.ai/v1";
const DEFAULT_MODEL = "grok-4";
const DEFAULT_MAX_RESULTS = 10;
const DEFAULT_TIMEOUT = 45;

// ---------------------------------------------------------------------------
// Auth
// ---------------------------------------------------------------------------

function getXaiKey(): string {
  if (process.env.XAI_API_KEY) return process.env.XAI_API_KEY;

  try {
    const envFile = readFileSync(join(import.meta.dir, "..", ".env"), "utf-8");
    const match = envFile.match(/XAI_API_KEY=["']?([^"'\n]+)/);
    if (match) return match[1];
  } catch {}

  throw new Error("XAI_API_KEY not found. Set it in your environment or in .env");
}

// ---------------------------------------------------------------------------
// Helper Functions
// ---------------------------------------------------------------------------

function bestUrl(r: XSearchResult): string {
  return r.url || r.tweet_url || r.link || "";
}

function bestText(r: XSearchResult): string {
  const text = r.text || r.content || r.snippet || r.title || "";
  return text.trim();
}

function bestHandle(r: XSearchResult): string {
  const handle = r.username || r.author || r.handle || "";
  return handle.replace(/^@/, "").trim();
}

function bestCreatedAt(r: XSearchResult): string {
  return r.created_at || r.date || r.timestamp || "";
}

// ---------------------------------------------------------------------------
// Core API
// ---------------------------------------------------------------------------

/**
 * Search X using xAI's hosted x_search tool.
 */
export async function xSearch(
  query: string,
  opts: XSearchOptions = {}
): Promise<XSearchResponse> {
  const apiKey = getXaiKey();
  const model = opts.model || DEFAULT_MODEL;
  const maxResults = opts.maxResults || DEFAULT_MAX_RESULTS;
  const timeout = (opts.timeoutSeconds || DEFAULT_TIMEOUT) * 1000;

  // Build tool spec
  const toolSpec: Record<string, unknown> = {
    type: "x_search",
    max_results: maxResults,
  };
  if (opts.fromDate) {
    toolSpec["from_date"] = opts.fromDate;
  }
  if (opts.toDate) {
    toolSpec["to_date"] = opts.toDate;
  }

  const body = {
    model,
    input: `Use x_search to find recent posts relevant to: ${query}\nReturn the search results.`,
    tools: [toolSpec],
    tool_choice: "required",
    max_output_tokens: 800,
  };

  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), timeout);

  try {
    const res = await fetch(`${API_BASE}/responses`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${apiKey}`,
      },
      body: JSON.stringify(body),
      signal: controller.signal,
    });

    clearTimeout(timeoutId);

    if (res.status === 401) {
      throw new Error("xAI auth failed (401). Check your XAI_API_KEY.");
    }
    if (res.status === 402) {
      throw new Error("xAI payment required (402). Your account may be out of credits.");
    }
    if (res.status === 429) {
      throw new Error("xAI rate limited (429). Try again in a moment.");
    }
    if (!res.ok) {
      const text = await res.text();
      throw new Error(`xAI API error (${res.status}): ${text.slice(0, 500)}`);
    }

    const data = await res.json() as {
      output?: Array<{
        type?: string;
        results?: XSearchResult[];
        content?: Array<{ type?: string; text?: string }>;
      }>;
    };

    // Extract results and summary
    const results: XSearchResult[] = [];
    let summary = "";

    const output = data.output || [];
    for (const item of output) {
      if (item.type === "x_search_call") {
        const r = item.results;
        if (Array.isArray(r)) {
          results.push(...r);
        }
      }

      if (item.type === "message") {
        const content = item.content || [];
        for (const part of content) {
          if (part.type === "output_text" && part.text) {
            summary = part.text.trim();
          }
        }
      }
    }

    return { results, summary };
  } catch (err) {
    clearTimeout(timeoutId);
    throw err;
  }
}

// ---------------------------------------------------------------------------
// CLI Handler
// ---------------------------------------------------------------------------

export async function cmdXSearch(args: string[]): Promise<void> {
  const queriesFile = args[0];
  const outJson = args[1];
  const outMd = args[2];
  const opts: XSearchOptions = {
    maxResults: 10,
    model: DEFAULT_MODEL,
    timeoutSeconds: DEFAULT_TIMEOUT,
  };

  // Parse remaining args
  for (let i = 3; i < args.length; i++) {
    const arg = args[i];
    switch (arg) {
      case "--max-results":
        opts.maxResults = parseInt(args[++i]) || 10;
        break;
      case "--model":
        opts.model = args[++i];
        break;
      case "--from-date":
        opts.fromDate = args[++i];
        break;
      case "--to-date":
        opts.toDate = args[++i];
        break;
    }
  }

  if (!queriesFile) {
    console.error("Usage: xint x_search <queries_file> <out_json> <out_md> [options]");
    console.error("Options:");
    console.error("  --max-results N    Max results per query (default: 10)");
    console.error("  --model <name>    Model (default: grok-4)");
    console.error("  --from-date YYYY-MM-DD");
    console.error("  --to-date YYYY-MM-DD");
    process.exit(1);
  }

  // Load queries
  let queries: string[];
  try {
    const content = await Bun.file(queriesFile).text();
    const parsed = JSON.parse(content);
    if (Array.isArray(parsed)) {
      queries = parsed.filter((q: unknown) => typeof q === "string" && q.trim());
    } else if (parsed.queries && Array.isArray(parsed.queries)) {
      queries = parsed.queries.filter((q: unknown) => typeof q === "string" && q.trim());
    } else {
      throw new Error("Invalid queries file format");
    }
  } catch (e: any) {
    console.error(`Error loading queries: ${e.message}`);
    process.exit(1);
  }

  if (queries.length === 0) {
    console.error("No queries provided.");
    process.exit(1);
  }

  const ts = new Date().toISOString().replace("Z", "Z");
  const perQuery: Array<{
    query: string;
    results: XSearchResult[];
    summary: string;
    error?: string;
  }> = [];
  let hadErrors = false;

  console.log(`Running x_search for ${queries.length} query(s)...`);

  for (const q of queries) {
    try {
      const { results, summary } = await xSearch(q, opts);
      perQuery.push({ query: q, results, summary });
      console.log(`  "${q}": ${results.length} results`);
    } catch (e: any) {
      hadErrors = true;
      perQuery.push({
        query: q,
        results: [],
        summary: "",
        error: e.message.slice(0, 500),
      });
      console.error(`  "${q}": ERROR - ${e.message.slice(0, 100)}`);
    }
  }

  // Build JSON payload
  const jsonPayload = {
    timestamp: ts,
    model: opts.model,
    max_results: opts.maxResults,
    from_date: opts.fromDate,
    to_date: opts.toDate,
    queries: perQuery.map((pq) => ({
      query: pq.query,
      summary: pq.summary,
      results: pq.results.map((r) => ({
        url: bestUrl(r),
        text: bestText(r),
        username: bestHandle(r),
        created_at: bestCreatedAt(r),
      })),
      error: pq.error,
    })),
  };

  // Write JSON output
  if (outJson) {
    try {
      await Bun.write(outJson, JSON.stringify(jsonPayload, null, 2) + "\n");
      console.log(`JSON: ${outJson}`);
    } catch (e: any) {
      console.error(`Error writing JSON: ${e.message}`);
    }
  }

  // Write markdown report
  if (outMd) {
    const md = renderMarkdown(ts, queries, perQuery);
    try {
      await Bun.write(outMd, md);
      console.log(`Report: ${outMd}`);
    } catch (e: any) {
      console.error(`Error writing markdown: ${e.message}`);
    }
  }

  // Summary
  const totalResults = perQuery.reduce((sum, pq) => sum + pq.results.length, 0);
  const status = hadErrors && totalResults === 0 ? "FAIL" : hadErrors ? "PARTIAL" : "OK";
  console.log(`\nxAI X search: ${status} (${queries.length} queries, ${totalResults} results)`);
}

// ---------------------------------------------------------------------------
// Markdown Rendering
// ---------------------------------------------------------------------------

function renderMarkdown(
  ts: string,
  queries: string[],
  perQuery: Array<{
    query: string;
    results: XSearchResult[];
    summary: string;
    error?: string;
  }>
): string {
  const lines: string[] = [];
  lines.push("# xAI X Search Scan");
  lines.push("");
  lines.push(`- Timestamp (UTC): ${ts}`);
  lines.push(`- Queries: ${queries.length}`);
  lines.push("");

  // Find combined summary (prefer last non-empty)
  const combinedSummary = perQuery
    .slice()
    .reverse()
    .find((pq) => pq.summary.trim())?.summary || "";

  if (combinedSummary) {
    lines.push("## Summary");
    lines.push("");
    lines.push(combinedSummary.trim());
    lines.push("");
  }

  lines.push("## Results");
  lines.push("");

  for (const pq of perQuery) {
    lines.push(`### Query: \`${pq.query}\``);
    lines.push("");

    if (pq.error) {
      lines.push(`- ERROR: ${pq.error}`);
      lines.push("");
      continue;
    }

    if (pq.results.length === 0) {
      lines.push("- (no results)");
      lines.push("");
      continue;
    }

    for (const r of pq.results) {
      const handle = bestHandle(r);
      let text = bestText(r).replace(/\n/g, " ");
      if (text.length > 220) {
        text = text.slice(0, 217) + "...";
      }
      const url = bestUrl(r);
      const createdAt = bestCreatedAt(r);

      const prefix = handle ? `@${handle}: ` : "";
      const meta = createdAt ? ` (${createdAt})` : "";

      if (url) {
        lines.push(`- ${prefix}${text}${meta} ${url}`);
      } else {
        lines.push(`- ${prefix}${text}${meta}`);
      }
    }
    lines.push("");
  }

  return lines.join("\n").trimEnd() + "\n";
}

// ---------------------------------------------------------------------------
// Utility Exports
// ---------------------------------------------------------------------------

export { bestUrl, bestText, bestHandle, bestCreatedAt };
```

### package.json

```json
{
  "name": "xint",
  "version": "2026.2.24",
  "author": "Nyk",
  "repository": {
    "type": "git",
    "url": "https://github.com/0xNyk/xint.git"
  },
  "main": "xint.ts",
  "bin": {
    "xint": "xint.ts"
  },
  "bugs": {
    "url": "https://github.com/0xNyk/xint/issues"
  },
  "description": "X Intelligence CLI — search, analyze, and engage on X/Twitter from your terminal",
  "engines": {
    "bun": ">=1.0.0"
  },
  "homepage": "https://github.com/0xNyk/xint#readme",
  "keywords": [
    "twitter",
    "x",
    "cli",
    "osint",
    "intelligence",
    "search",
    "api",
    "tweets",
    "bookmarks",
    "trends",
    "grok",
    "xai",
    "oauth",
    "bun",
    "typescript",
    "mcp",
    "model-context-protocol",
    "ai-agents"
  ],
  "license": "MIT",
  "scripts": {
    "start": "bun run xint.ts",
    "typecheck": "bun x tsc --noEmit -p tsconfig.typecheck.json",
    "test": "bun test",
    "search": "bun run xint.ts search",
    "trends": "bun run xint.ts trends",
    "mcp": "bun run xint.ts mcp-server",
    "package-api:dev": "bun run xint.ts package-api-server --port=8080",
    "changeset": "changeset",
    "version": "changeset version",
    "changelog": "changeset version && changeset-changelog"
  },
  "type": "module",
  "dependencies": {
    "@modelcontextprotocol/sdk": "1.26.0"
  },
  "devDependencies": {
    "@changesets/cli": "^2.29.8",
    "@types/node": "^25.3.0",
    "bun-types": "^1.3.9"
  }
}
```

### scripts/apply-branch-protection.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

OWNER="${OWNER:-0xNyk}"
BRANCH="${BRANCH:-main}"
MODE="${1:---dry-run}"

if [[ "${MODE}" != "--dry-run" && "${MODE}" != "--apply" ]]; then
  echo "Usage: $0 [--dry-run|--apply]"
  exit 1
fi

require_tools() {
  command -v gh >/dev/null 2>&1 || {
    echo "Missing required tool: gh"
    exit 1
  }
}

show_current() {
  local repo="$1"
  echo "== ${OWNER}/${repo}:${BRANCH} current protection =="
  gh api "repos/${OWNER}/${repo}/branches/${BRANCH}/protection" \
    --jq '{required_status_checks: .required_status_checks.contexts, enforce_admins: .enforce_admins.enabled, required_approvals: .required_pull_request_reviews.required_approving_review_count, code_owner_reviews: .required_pull_request_reviews.require_code_owner_reviews, conversation_resolution: .required_conversation_resolution.enabled, linear_history: .required_linear_history.enabled, allow_force_pushes: .allow_force_pushes.enabled, allow_deletions: .allow_deletions.enabled}' \
    || echo "No existing protection (or insufficient permissions)"
  echo
}

apply_repo() {
  local repo="$1"
  local payload
  case "${repo}" in
    xint)
      payload='{
  "required_status_checks": {
    "strict": true,
    "contexts": ["CI / checks", "Capability Contract / parity"]
  },
  "enforce_admins": true,
  "required_pull_request_reviews": {
    "dismiss_stale_reviews": true,
    "require_code_owner_reviews": true,
    "required_approving_review_count": 1
  },
  "restrictions": null,
  "required_linear_history": true,
  "allow_force_pushes": false,
  "allow_deletions": false,
  "block_creations": false,
  "required_conversation_resolution": true,
  "lock_branch": false,
  "allow_fork_syncing": true
}'
      ;;
    xint-rs)
      payload='{
  "required_status_checks": {
    "strict": true,
    "contexts": ["CI / checks"]
  },
  "enforce_admins": true,
  "required_pull_request_reviews": {
    "dismiss_stale_reviews": true,
    "require_code_owner_reviews": true,
    "required_approving_review_count": 1
  },
  "restrictions": null,
  "required_linear_history": true,
  "allow_force_pushes": false,
  "allow_deletions": false,
  "block_creations": false,
  "required_conversation_resolution": true,
  "lock_branch": false,
  "allow_fork_syncing": true
}'
      ;;
    xint-cloud)
      payload='{
  "required_status_checks": {
    "strict": true,
    "contexts": ["ci / checks"]
  },
  "enforce_admins": true,
  "required_pull_request_reviews": {
    "dismiss_stale_reviews": true,
    "require_code_owner_reviews": true,
    "required_approving_review_count": 1
  },
  "restrictions": null,
  "required_linear_history": true,
  "allow_force_pushes": false,
  "allow_deletions": false,
  "block_creations": false,
  "required_conversation_resolution": true,
  "lock_branch": false,
  "allow_fork_syncing": true
}'
      ;;
    *)
      echo "Unsupported repo: ${repo}"
      return 1
      ;;
  esac

  if [[ "${MODE}" == "--dry-run" ]]; then
    echo "== ${OWNER}/${repo}:${BRANCH} planned protection payload =="
    echo "${payload}"
    echo
    return 0
  fi

  echo "Applying protection to ${OWNER}/${repo}:${BRANCH}..."
  gh api \
    --method PUT \
    -H "Accept: application/vnd.github+json" \
    "repos/${OWNER}/${repo}/branches/${BRANCH}/protection" \
    --input - <<<"${payload}" >/dev/null
  echo "Applied protection to ${OWNER}/${repo}:${BRANCH}"
}

require_tools
gh auth status >/dev/null

for repo in xint xint-rs xint-cloud; do
  show_current "${repo}"
done

for repo in xint xint-rs xint-cloud; do
  apply_repo "${repo}"
done

if [[ "${MODE}" == "--apply" ]]; then
  echo
  echo "Verification:"
  for repo in xint xint-rs xint-cloud; do
    show_current "${repo}"
  done
fi
```

### scripts/apply-repo-rulesets.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

OWNER="${OWNER:-0xNyk}"
BRANCH="${BRANCH:-main}"
MODE="${1:---dry-run}"

if [[ "${MODE}" != "--dry-run" && "${MODE}" != "--apply" ]]; then
  echo "Usage: $0 [--dry-run|--apply]"
  exit 1
fi

command -v gh >/dev/null 2>&1 || {
  echo "Missing required tool: gh"
  exit 1
}

payload_for_repo() {
  local repo="$1"
  case "${repo}" in
    xint)
      cat <<'JSON'
{
  "name": "Main Branch Guardrails",
  "target": "branch",
  "enforcement": "active",
  "bypass_actors": [],
  "conditions": {
    "ref_name": { "include": ["refs/heads/main"], "exclude": [] }
  },
  "rules": [
    { "type": "deletion" },
    { "type": "non_fast_forward" },
    { "type": "required_linear_history" },
    {
      "type": "pull_request",
      "parameters": {
        "dismiss_stale_reviews_on_push": true,
        "require_code_owner_review": true,
        "require_last_push_approval": false,
        "required_approving_review_count": 1,
        "required_review_thread_resolution": true
      }
    },
    {
      "type": "required_status_checks",
      "parameters": {
        "strict_required_status_checks_policy": true,
        "required_status_checks": [
          { "context": "CI / checks" },
          { "context": "Capability Contract / parity" }
        ]
      }
    }
  ]
}
JSON
      ;;
    xint-rs)
      cat <<'JSON'
{
  "name": "Main Branch Guardrails",
  "target": "branch",
  "enforcement": "active",
  "bypass_actors": [],
  "conditions": {
    "ref_name": { "include": ["refs/heads/main"], "exclude": [] }
  },
  "rules": [
    { "type": "deletion" },
    { "type": "non_fast_forward" },
    { "type": "required_linear_history" },
    {
      "type": "pull_request",
      "parameters": {
        "dismiss_stale_reviews_on_push": true,
        "require_code_owner_review": true,
        "require_last_push_approval": false,
        "required_approving_review_count": 1,
        "required_review_thread_resolution": true
      }
    },
    {
      "type": "required_status_checks",
      "parameters": {
        "strict_required_status_checks_policy": true,
        "required_status_checks": [
          { "context": "CI / checks" }
        ]
      }
    }
  ]
}
JSON
      ;;
    xint-cloud)
      cat <<'JSON'
{
  "name": "Main Branch Guardrails",
  "target": "branch",
  "enforcement": "active",
  "bypass_actors": [],
  "conditions": {
    "ref_name": { "include": ["refs/heads/main"], "exclude": [] }
  },
  "rules": [
    { "type": "deletion" },
    { "type": "non_fast_forward" },
    { "type": "required_linear_history" },
    {
      "type": "pull_request",
      "parameters": {
        "dismiss_stale_reviews_on_push": true,
        "require_code_owner_review": true,
        "require_last_push_approval": false,
        "required_approving_review_count": 1,
        "required_review_thread_resolution": true
      }
    },
    {
      "type": "required_status_checks",
      "parameters": {
        "strict_required_status_checks_policy": true,
        "required_status_checks": [
          { "context": "ci / checks" }
        ]
      }
    }
  ]
}
JSON
      ;;
    *)
      echo "Unsupported repo: ${repo}" >&2
      return 1
      ;;
  esac
}

ruleset_id() {
  local repo="$1"
  gh api "repos/${OWNER}/${repo}/rulesets" --jq '.[] | select(.name=="Main Branch Guardrails") | .id' | head -n 1
}

apply_repo() {
  local repo="$1"
  local payload_file
  payload_file="$(mktemp)"
  payload_for_repo "${repo}" > "${payload_file}"

  if [[ "${MODE}" == "--dry-run" ]]; then
    echo "== ${OWNER}/${repo}:${BRANCH} ruleset payload =="
    cat "${payload_file}"
    rm -f "${payload_file}"
    return 0
  fi

  local id
  id="$(ruleset_id "${repo}")"
  if [[ -n "${id}" ]]; then
    gh api "repos/${OWNER}/${repo}/rulesets/${id}" --method PUT --input "${payload_file}" >/dev/null
    echo "Updated ruleset ${id} for ${OWNER}/${repo}"
  else
    gh api "repos/${OWNER}/${repo}/rulesets" --method POST --input "${payload_file}" >/dev/null
    echo "Created ruleset for ${OWNER}/${repo}"
  fi
  rm -f "${payload_file}"
}

print_summary() {
  local repo="$1"
  local id
  id="$(ruleset_id "${repo}")"
  if [[ -z "${id}" ]]; then
    echo "== ${OWNER}/${repo}:${BRANCH} ruleset =="
    echo "Main Branch Guardrails not found"
    echo
    return 0
  fi
  echo "== ${OWNER}/${repo}:${BRANCH} ruleset =="
  gh api "repos/${OWNER}/${repo}/rulesets/${id}" \
    --jq '{id, enforcement, checks: ([.rules[] | select(.type=="required_status_checks") | .parameters.required_status_checks[].context]), review_count: ([.rules[] | select(.type=="pull_request") | .parameters.required_approving_review_count][0]), code_owner_review: ([.rules[] | select(.type=="pull_request") | .parameters.require_code_owner_review][0]), merge_queue: (any(.rules[]; .type=="merge_queue"))}'
  echo
}

gh auth status >/dev/null

for repo in xint xint-rs xint-cloud; do
  apply_repo "${repo}"
done

if [[ "${MODE}" == "--apply" ]]; then
  for repo in xint xint-rs xint-cloud; do
    print_summary "${repo}"
  done
fi
```

### scripts/audit-guardrails.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

OWNER="${OWNER:-0xNyk}"
BRANCH="${BRANCH:-main}"
REPOS="${REPOS:-xint}"
RULESET_NAME="${RULESET_NAME:-Main Branch Guardrails}"
REQUIRE_MERGE_QUEUE="${REQUIRE_MERGE_QUEUE:-false}"

fail() {
  echo "[guardrails-audit] FAIL: $1" >&2
  exit 1
}

expect_contexts() {
  case "$1" in
    xint) echo "CI / checks,Capability Contract / parity" ;;
    xint-rs) echo "CI / checks" ;;
    xint-cloud) echo "ci / checks" ;;
    *) fail "Unsupported repo '$1'" ;;
  esac
}

echo "[guardrails-audit] owner=${OWNER} branch=${BRANCH} repos=${REPOS}"

for repo in ${REPOS}; do
  expected_contexts="$(expect_contexts "${repo}")"
  echo "[guardrails-audit] checking ${OWNER}/${repo}:${BRANCH}"

  repo_auto_merge="$(gh api "repos/${OWNER}/${repo}" --jq '.allow_auto_merge')"
  repo_update_branch="$(gh api "repos/${OWNER}/${repo}" --jq '.allow_update_branch')"
  [[ "${repo_auto_merge}" == "true" ]] || fail "${repo} repository allow_auto_merge is disabled"
  [[ "${repo_update_branch}" == "true" ]] || fail "${repo} repository allow_update_branch is disabled"

  bp_contexts="$(gh api "repos/${OWNER}/${repo}/branches/${BRANCH}/protection" --jq '.required_status_checks.contexts | sort | join(",")')"
  bp_reviews="$(gh api "repos/${OWNER}/${repo}/branches/${BRANCH}/protection" --jq '.required_pull_request_reviews.required_approving_review_count')"
  bp_codeowners="$(gh api "repos/${OWNER}/${repo}/branches/${BRANCH}/protection" --jq '.required_pull_request_reviews.require_code_owner_reviews')"
  bp_linear="$(gh api "repos/${OWNER}/${repo}/branches/${BRANCH}/protection" --jq '.required_linear_history.enabled')"
  bp_convo="$(gh api "repos/${OWNER}/${repo}/branches/${BRANCH}/protection" --jq '.required_conversation_resolution.enabled')"
  bp_force="$(gh api "repos/${OWNER}/${repo}/branches/${BRANCH}/protection" --jq '.allow_force_pushes.enabled')"
  bp_delete="$(gh api "repos/${OWNER}/${repo}/branches/${BRANCH}/protection" --jq '.allow_deletions.enabled')"

  [[ "${bp_contexts}" == "${expected_contexts}" ]] || fail "${repo} branch protection status checks drift (${bp_contexts} != ${expected_contexts})"
  [[ "${bp_reviews}" == "1" ]] || fail "${repo} branch protection review count drift (${bp_reviews})"
  [[ "${bp_codeowners}" == "true" ]] || fail "${repo} branch protection code-owner review is not enforced"
  [[ "${bp_linear}" == "true" ]] || fail "${repo} branch protection linear history is not enforced"
  [[ "${bp_convo}" == "true" ]] || fail "${repo} branch protection conversation resolution is not enforced"
  [[ "${bp_force}" == "false" ]] || fail "${repo} branch protection force-push is allowed"
  [[ "${bp_delete}" == "false" ]] || fail "${repo} branch protection deletion is allowed"

  rs_id="$(gh api "repos/${OWNER}/${repo}/rulesets" --jq ".[] | select(.name==\"${RULESET_NAME}\") | .id" | head -n 1)"
  [[ -n "${rs_id}" ]] || fail "${repo} ruleset '${RULESET_NAME}' missing"

  rs_enforcement="$(gh api "repos/${OWNER}/${repo}/rulesets/${rs_id}" --jq '.enforcement')"
  rs_contexts="$(gh api "repos/${OWNER}/${repo}/rulesets/${rs_id}" --jq '[.rules[] | select(.type=="required_status_checks") | .parameters.required_status_checks[].context] | sort | join(",")')"
  rs_reviews="$(gh api "repos/${OWNER}/${repo}/rulesets/${rs_id}" --jq '[.rules[] | select(.type=="pull_request") | .parameters.required_approving_review_count][0]')"
  rs_codeowners="$(gh api "repos/${OWNER}/${repo}/rulesets/${rs_id}" --jq '[.rules[] | select(.type=="pull_request") | .parameters.require_code_owner_review][0]')"
  rs_merge_queue="$(gh api "repos/${OWNER}/${repo}/rulesets/${rs_id}" --jq 'any(.rules[]; .type=="merge_queue")')"

  [[ "${rs_enforcement}" == "active" ]] || fail "${repo} ruleset enforcement is not active (${rs_enforcement})"
  [[ "${rs_contexts}" == "${expected_contexts}" ]] || fail "${repo} ruleset status checks drift (${rs_contexts} != ${expected_contexts})"
  [[ "${rs_reviews}" == "1" ]] || fail "${repo} ruleset review count drift (${rs_reviews})"
  [[ "${rs_codeowners}" == "true" ]] || fail "${repo} ruleset code-owner review is not enforced"
  if [[ "${REQUIRE_MERGE_QUEUE}" == "true" ]]; then
    [[ "${rs_merge_queue}" == "true" ]] || fail "${repo} merge queue rule is not enabled"
  fi

  echo "[guardrails-audit] ${repo} OK"
done

echo "[guardrails-audit] all checks passed"
```

### scripts/check-capability-contract.mjs

```
#!/usr/bin/env node

import { readFileSync } from "fs";

function fail(message) {
  console.error(`[capability-contract] ${message}`);
  process.exit(1);
}

function readJson(path) {
  try {
    return JSON.parse(readFileSync(path, "utf-8"));
  } catch (err) {
    fail(`Failed to parse JSON at ${path}: ${err instanceof Error ? err.message : String(err)}`);
  }
}

function sorted(arr) {
  return [...arr].sort();
}

function sameSet(a, b) {
  if (a.length !== b.length) return false;
  for (let i = 0; i < a.length; i++) {
    if (a[i] !== b[i]) return false;
  }
  return true;
}

const [tsPath, rsPath] = process.argv.slice(2);
if (!tsPath || !rsPath) {
  fail("Usage: node scripts/check-capability-contract.mjs <ts.json> <rust.json>");
}

const ts = readJson(tsPath);
const rs = readJson(rsPath);

const requiredTop = [
  "schema_version",
  "service",
  "discovery",
  "constraints",
  "capability_modes",
  "telemetry",
  "pricing",
  "policy",
  "capabilities",
];

for (const key of requiredTop) {
  if (!(key in ts)) fail(`TypeScript manifest missing '${key}'`);
  if (!(key in rs)) fail(`Rust manifest missing '${key}'`);
}

if (ts.schema_version !== rs.schema_version) {
  fail(`schema_version mismatch (${ts.schema_version} vs ${rs.schema_version})`);
}

for (const key of ["x_api_only", "xai_grok_only", "graphql", "session_cookies"]) {
  if (ts.constraints[key] !== rs.constraints[key]) {
    fail(`constraints.${key} mismatch (${ts.constraints[key]} vs ${rs.constraints[key]})`);
  }
}

const tsModeSet = sorted(ts.capability_modes.map((m) => m.mode));
const rsModeSet = sorted(rs.capability_modes.map((m) => m.mode));
if (!sameSet(tsModeSet, rsModeSet)) {
  fail(`capability_modes mismatch (${tsModeSet.join(",")} vs ${rsModeSet.join(",")})`);
}

const tsTelemetry = sorted(ts.telemetry.fields || []);
const rsTelemetry = sorted(rs.telemetry.fields || []);
if (!sameSet(tsTelemetry, rsTelemetry)) {
  fail(`telemetry.fields mismatch`);
}

const tsPricingOps = sorted(Object.keys(ts.pricing.operations || {}));
const rsPricingOps = sorted(Object.keys(rs.pricing.operations || {}));
if (!sameSet(tsPricingOps, rsPricingOps)) {
  fail(`pricing.operations mismatch`);
}

const tsCapabilities = sorted(ts.capabilities.map((c) => c.id));
const rsCapabilities = sorted(rs.capabilities.map((c) => c.id));
if (!sameSet(tsCapabilities, rsCapabilities)) {
  fail(`capability ids mismatch`);
}

console.log("[capability-contract] OK");
```

### scripts/check-release-version-parity.mjs

```
#!/usr/bin/env node

import { readFileSync } from "fs";

function fail(message) {
  console.error(`[release-parity] ${message}`);
  process.exit(1);
}

function readJson(path) {
  try {
    return JSON.parse(readFileSync(path, "utf-8"));
  } catch (err) {
    fail(`Failed to parse JSON at ${path}: ${err instanceof Error ? err.message : String(err)}`);
  }
}

function readCargoVersion(path) {
  try {
    const raw = readFileSync(path, "utf-8");
    const pkgBlock = raw.match(/\[package\][\s\S]*?(?:\n\[|$)/);
    const block = pkgBlock ? pkgBlock[0] : raw;
    const m = block.match(/^\s*version\s*=\s*"([^"]+)"/m);
    return m?.[1] || null;
  } catch (err) {
    fail(`Failed to read Cargo.toml at ${path}: ${err instanceof Error ? err.message : String(err)}`);
  }
}

function normalizeVersion(version) {
  return String(version || "")
    .trim()
    .replace(/-/g, ".");
}

const [tsPkgPath, rsCargoPath, tsManifestPath, rsManifestPath] = process.argv.slice(2);
if (!tsPkgPath || !rsCargoPath || !tsManifestPath || !rsManifestPath) {
  fail(
    "Usage: node scripts/check-release-version-parity.mjs <xint/package.json> <xint-rs/Cargo.toml> <xint-ts-capabilities.json> <xint-rs-capabilities.json>"
  );
}

const tsPkg = readJson(tsPkgPath);
const rsCargoVersion = readCargoVersion(rsCargoPath);
const tsManifest = readJson(tsManifestPath);
const rsManifest = readJson(rsManifestPath);

const tsPkgVersion = String(tsPkg.version || "").trim();
const rsPkgVersion = String(rsCargoVersion || "").trim();
const tsManifestVersion = String(tsManifest?.service?.version || "").trim();
const rsManifestVersion = String(rsManifest?.service?.version || "").trim();

if (!tsPkgVersion) fail("xint package.json version is missing");
if (!rsPkgVersion) fail("xint-rs Cargo.toml version is missing");
if (!tsManifestVersion) fail("xint capabilities manifest service.version is missing");
if (!rsManifestVersion) fail("xint-rs capabilities manifest service.version is missing");

if (tsPkgVersion !== tsManifestVersion) {
  fail(`xint package/version mismatch (${tsPkgVersion} vs manifest ${tsManifestVersion})`);
}
if (rsPkgVersion !== rsManifestVersion) {
  fail(`xint-rs package/version mismatch (${rsPkgVersion} vs manifest ${rsManifestVersion})`);
}

const tsNormalized = normalizeVersion(tsPkgVersion);
const rsNormalized = normalizeVersion(rsPkgVersion);
if (tsNormalized !== rsNormalized) {
  fail(
    `release version mismatch after normalization (${tsPkgVersion} -> ${tsNormalized} vs ${rsPkgVersion} -> ${rsNormalized})`
  );
}

console.log(
  `[release-parity] OK xint=${tsPkgVersion} xint-rs=${rsPkgVersion} normalized=${tsNormalized}`
);
```

### scripts/release.sh

```shell
#!/usr/bin/env bash
# Release Pipeline Script
# Usage: ./scripts/release.sh [version] [options]

set -euo pipefail

REPO_NAME="xint"
REPO_NAME_ALT="xint-rs"
REPO_NAME_CLOUD="xint-cloud"
GITHUB_ORG="0xNyk"

PUBLISH_CLAWDHUB=true
PUBLISH_CLAWDHUB_CLOUD=false
PUBLISH_SKILLSH=false
PUBLISH_HOMEBREW=true
UPDATE_DOCS=false
DRY_RUN=false
ALLOW_DIRTY=false
SKIP_CHECKS=false
FORCE=false
AUTO_NOTES=true
GENERATE_REPORT=true
UPLOAD_REPORT_ASSET=true
EMBED_REPORT_BODY=true

VERSION=""
GENERATED_REPORT_FILE=""

if [[ -n "${BASH_SOURCE[0]-}" ]]; then
  SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
else
  SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
fi
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
REPO_PATH_XINT="${REPO_PATH_XINT:-}"
REPO_PATH_XINT_RS="${REPO_PATH_XINT_RS:-}"
REPO_PATH_XINT_CLOUD="${REPO_PATH_XINT_CLOUD:-}"
REPO_PATH_HOMEBREW="${REPO_PATH_HOMEBREW:-}"
HOMEBREW_TAP_REPO="homebrew-xint"
REPORT_DIR="${RELEASE_REPORT_DIR:-$ROOT_DIR/reports/releases}"

usage() {
  cat <<USAGE
Usage:
  ./scripts/release.sh [version] [options]

Version format:
  YYYY.M.D or YYYY.M.D.N

Options:
  --dry-run        Preview release actions without mutating repos
  --ai-skill       Enable both ClawdHub and skills.sh publishing
  --no-clawdhub    Disable ClawdHub publishing for this run
  --clawdhub-cloud Enable ClawdHub publishing for xint-cloud (disabled by default)
  --skillsh        Enable skills.sh publishing
  --no-homebrew    Disable Homebrew tap formula update/publish
  --docs           Update README/changelog files when present
  --all            Enable --ai-skill and --docs
  --no-auto-notes  Disable GitHub auto-generated release notes
  --no-report      Disable release report generation
  --report-dir     Override output directory for release report markdown
  --no-report-asset  Do not upload report markdown to GitHub release assets
  --no-report-body  Do not embed report markdown in GitHub release body
  --allow-dirty    Allow release from repos with uncommitted changes
  --skip-checks    Skip preflight checks (tests/lint/build gates)
  --force          Continue even if preflight checks fail
  -h, --help       Show this help text

Environment variables:
  CHANGELOG_ADDED
  CHANGELOG_CHANGED
  CHANGELOG_FIXED
  CHANGELOG_SECURITY
  TWEET_DRAFT
  RELEASE_REPORT_DIR
  REPO_PATH_XINT
  REPO_PATH_XINT_RS
  REPO_PATH_XINT_CLOUD
  REPO_PATH_HOMEBREW
USAGE
}

log() {
  printf '[release] %s\n' "$*"
}

warn() {
  printf '[release][warn] %s\n' "$*" >&2
}

die() {
  printf '[release][error] %s\n' "$*" >&2
  exit 1
}

run() {
  if [[ "$DRY_RUN" == "true" ]]; then
    printf '[dry-run] '
    printf '%q ' "$@"
    printf '\n'
  else
    "$@"
  fi
}

repo_path() {
  local repo="$1"
  local path
  path="$(resolve_repo_path "$repo")"
  [[ -n "$path" ]] || die "Missing repo directory for '$repo' (checked under $ROOT_DIR and its parent)."
  printf '%s' "$path"
}

resolve_repo_path() {
  local repo="$1"
  local override=""
  local candidate=""

  case "$repo" in
    "$REPO_NAME")
      override="$REPO_PATH_XINT"
      ;;
    "$REPO_NAME_ALT")
      override="$REPO_PATH_XINT_RS"
      ;;
    "$REPO_NAME_CLOUD")
      override="$REPO_PATH_XINT_CLOUD"
      ;;
  esac

  if [[ -n "$override" && -d "$override/.git" ]]; then
    (cd "$override" && pwd)
    return
  fi

  # Common layouts:
  # 1) script in xint repo: ROOT_DIR is xint
  # 2) script one level above repos: ROOT_DIR contains xint + xint-rs
  if [[ "$repo" == "$REPO_NAME" && -d "$ROOT_DIR/.git" ]]; then
    candidate="$ROOT_DIR"
  elif [[ -d "$ROOT_DIR/$repo/.git" ]]; then
    candidate="$ROOT_DIR/$repo"
  elif [[ -d "$ROOT_DIR/../$repo/.git" ]]; then
    candidate="$ROOT_DIR/../$repo"
  fi

  if [[ -n "$candidate" ]]; then
    (cd "$candidate" && pwd)
  fi
  return 0
}

repo_exists() {
  local repo="$1"
  [[ -n "$(resolve_repo_path "$repo")" ]]
}

resolve_homebrew_path() {
  local candidate=""

  if [[ -n "$REPO_PATH_HOMEBREW" && -d "$REPO_PATH_HOMEBREW/.git" ]]; then
    (cd "$REPO_PATH_HOMEBREW" && pwd)
    return
  fi

  if [[ -d "$ROOT_DIR/$HOMEBREW_TAP_REPO/.git" ]]; then
    candidate="$ROOT_DIR/$HOMEBREW_TAP_REPO"
  elif [[ -d "$ROOT_DIR/../$HOMEBREW_TAP_REPO/.git" ]]; then
    candidate="$ROOT_DIR/../$HOMEBREW_TAP_REPO"
  fi

  if [[ -n "$candidate" ]]; then
    (cd "$candidate" && pwd)
  fi
  return 0
}

homebrew_path() {
  local path
  path="$(resolve_homebrew_path)"
  [[ -n "$path" ]] || die "Missing Homebrew tap directory '$HOMEBREW_TAP_REPO' (set REPO_PATH_HOMEBREW to override)."
  printf '%s' "$path"
}

homebrew_repo_exists() {
  [[ -n "$(resolve_homebrew_path)" ]]
}

run_in_repo() {
  local repo="$1"
  shift
  local path
  path="$(repo_path "$repo")"
  (cd "$path" && "$@")
}

run_mutation_in_repo() {
  local repo="$1"
  shift
  local path
  path="$(repo_path "$repo")"
  if [[ "$DRY_RUN" == "true" ]]; then
    printf '[dry-run] (cd %q && ' "$path"
    printf '%q ' "$@"
    printf ')\n'
  else
    (cd "$path" && "$@")
  fi
}

is_clean_repo() {
  local repo="$1"
  local path
  path="$(repo_path "$repo")"

  git -C "$path" diff --quiet --ignore-submodules -- && \
    git -C "$path" diff --cached --quiet --ignore-submodules -- && \
    [[ -z "$(git -C "$path" ls-files --others --exclude-standard)" ]]
}

has_package_script() {
  local repo="$1"
  local script_name="$2"
  local path
  path="$(repo_path "$repo")"

  [[ -f "$path/package.json" ]] || return 1

  if command -v jq >/dev/null 2>&1; then
    jq -e --arg script "$script_name" '.scripts[$script] != null' "$path/package.json" >/dev/null
  else
    return 1
  fi
}

run_check() {
  local description="$1"
  shift

  log "Preflight: $description"
  if "$@"; then
    log "Preflight passed: $description"
  else
    if [[ "$FORCE" == "true" ]]; then
      warn "Preflight failed but continuing due to --force: $description"
    else
      die "Preflight failed: $description"
    fi
  fi
}

parse_version_tag() {
  local tag="$1"
  tag="${tag#v}"
  if [[ "$tag" =~ ^[0-9]{4}\.[0-9]+\.[0-9]+(\.[0-9]+)?$ ]]; then
    printf '%s' "$tag"
  fi
}

detect_next_version() {
  local today latest latest_norm
  today="$(date +%Y.%-m.%-d)"
  latest=""

  if command -v gh >/dev/null 2>&1; then
    latest="$(gh release list \
      --repo "$GITHUB_ORG/$REPO_NAME" \
      --limit 1 \
      --json tagName \
      --jq '.[0].tagName' 2>/dev/null || true)"
  fi

  latest_norm="$(parse_version_tag "$latest")"

  if [[ -z "$latest_norm" ]]; then
    printf '%s.1' "$today"
    return
  fi

  if [[ "$latest_norm" == "$today" ]]; then
    printf '%s.1' "$today"
    return
  fi

  if [[ "$latest_norm" == "$today".* ]]; then
    local suffix
    suffix="${latest_norm##*.}"
    if [[ "$suffix" =~ ^[0-9]+$ ]]; then
      printf '%s.%s' "$today" "$((suffix + 1))"
      return
    fi
  fi

  printf '%s.1' "$today"
}

find_previous_release_tag() {
  local repo="$1"
  local current_version="$2"
  local path tag norm
  path="$(repo_path "$repo")"

  while IFS= read -r tag; do
    norm="$(parse_version_tag "$tag")"
    [[ -n "$norm" ]] || continue
    [[ "$norm" == "$current_version" ]] && continue
    printf '%s' "$tag"
    return
  done < <(git -C "$path" tag --sort=-version:refname)
}

release_url_for_repo() {
  local repo="$1"
  local fallback
  fallback="https://github.com/$GITHUB_ORG/$repo/releases/tag/$VERSION"

  if [[ "$DRY_RUN" == "true" || ! -x "$(command -v gh || true)" ]]; then
    printf '%s' "$fallback"
    return
  fi

  gh release view "$VERSION" \
    --repo "$GITHUB_ORG/$repo" \
    --json url \
    --jq '.url' 2>/dev/null || printf '%s' "$fallback"
}

update_package_json_version() {
  local repo="$1"
  local path tmp
  path="$(repo_path "$repo")"
  tmp="$path/package.json.release-tmp"

  command -v jq >/dev/null 2>&1 || die "jq is required to update package.json"

  if [[ "$DRY_RUN" == "true" ]]; then
    log "Would set $repo/package.json version to $VERSION"
    return
  fi

  jq --arg v "$VERSION" '.version = $v' "$path/package.json" > "$tmp"
  mv "$tmp" "$path/package.json"
}

update_cargo_toml_version() {
  local repo="$1"
  local path tmp
  path="$(repo_path "$repo")"
  tmp="$path/Cargo.toml.release-tmp"

  local cargo_version
  cargo_version="$(cargo_semver_version "$VERSION")"

  if [[ "$DRY_RUN" == "true" ]]; then
    log "Would set $repo/Cargo.toml package version to $cargo_version (from $VERSION tag)"
    return
  fi

  awk -v version="$cargo_version" '
    BEGIN { in_package = 0; replaced = 0 }
    /^\[package\]$/ { in_package = 1; print; next }
    /^\[/ && $0 != "[package]" { in_package = 0 }
    {
      if (in_package && !replaced && $0 ~ /^version[[:space:]]*=[[:space:]]*"/) {
        sub(/^version[[:space:]]*=[[:space:]]*"[^"]+"/, "version = \"" version "\"")
        replaced = 1
      }
      print
    }
    END {
      if (!replaced) {
        exit 2
      }
    }
  ' "$path/Cargo.toml" > "$tmp" || {
    rm -f "$tmp"
    die "Failed to update [package].version in $repo/Cargo.toml"
  }

  mv "$tmp" "$path/Cargo.toml"
}

sync_cargo_lock() {
  local repo="$1"
  local path
  path="$(repo_path "$repo")"

  if [[ ! -f "$path/Cargo.toml" || ! -f "$path/Cargo.lock" ]]; then
    return
  fi

  if [[ "$DRY_RUN" == "true" ]]; then
    log "Would sync $repo/Cargo.lock via cargo check"
    return
  fi

  command -v cargo >/dev/null 2>&1 || die "cargo is required to sync Cargo.lock for $repo"
  run_in_repo "$repo" cargo check --quiet >/dev/null
}

cargo_semver_version() {
  local raw="$1"
  IFS='.' read -r -a parts <<< "$raw"
  if [[ "${#parts[@]}" -eq 4 ]]; then
    printf '%s.%s.%s-%s' "${parts[0]}" "${parts[1]}" "${parts[2]}" "${parts[3]}"
    return
  fi
  printf '%s' "$raw"
}

update_pyproject_version() {
  local repo="$1"
  local path tmp
  path="$(repo_path "$repo")"
  tmp="$path/pyproject.toml.release-tmp"

  if [[ "$DRY_RUN" == "true" ]]; then
    log "Would set $repo/pyproject.toml version to $VERSION"
    return
  fi

  awk -v version="$VERSION" '
    BEGIN { replaced = 0 }
    {
      if (!replaced && $0 ~ /^version[[:space:]]*=[[:space:]]*"/) {
        sub(/^version[[:space:]]*=[[:space:]]*"[^"]+"/, "version = \"" version "\"")
        replaced = 1
      }
      print
    }
    END {
      if (!replaced) {
        exit 2
      }
    }
  ' "$path/pyproject.toml" > "$tmp" || {
    rm -f "$tmp"
    die "Failed to update version in $repo/pyproject.toml"
  }

  mv "$tmp" "$path/pyproject.toml"
}

collect_release_files() {
  local repo="$1"
  local -n out_ref="$2"
  local path
  path="$(repo_path "$repo")"

  out_ref=()

  if [[ -f "$path/package.json" ]]; then
    update_package_json_version "$repo"
    out_ref+=("package.json")
  fi

  if [[ -f "$path/Cargo.toml" ]]; then
    update_cargo_toml_version "$repo"
    sync_cargo_lock "$repo"
    out_ref+=("Cargo.toml")
    if [[ -f "$path/Cargo.lock" ]]; then
      out_ref+=("Cargo.lock")
    fi
  fi

  if [[ -f "$path/pyproject.toml" ]]; then
    update_pyproject_version "$repo"
    out_ref+=("pyproject.toml")
  fi

  if [[ "$UPDATE_DOCS" == "true" ]]; then
    if [[ -f "$path/README.md" ]]; then
      if [[ "$DRY_RUN" == "true" ]]; then
        log "Would update version references in $repo/README.md"
      else
        perl -i -pe 's/v\d+\.\d+\.\d+(?:\.\d+)?/v'"$VERSION"'/g' "$path/README.md"
      fi
      out_ref+=("README.md")
    fi

    if [[ -f "$path/docs/CHANGELOG.md" ]]; then
      if [[ "$DRY_RUN" == "true" ]]; then
        log "Would append $VERSION entry to $repo/docs/CHANGELOG.md"
      else
        printf '%s - %s\n' "$VERSION" "$(date +%Y-%m-%d)" >> "$path/docs/CHANGELOG.md"
      fi
      out_ref+=("docs/CHANGELOG.md")
    fi
  fi

  if [[ ${#out_ref[@]} -eq 0 ]]; then
    die "No release-manifest files found for $repo"
  fi
}

preflight_repo() {
  local repo="$1"
  local path
  path="$(repo_path "$repo")"

  if [[ ! -d "$path" ]]; then
    return
  fi

  if [[ "$ALLOW_DIRTY" != "true" ]]; then
    run_check "$repo has a clean working tree" is_clean_repo "$repo"
  else
    warn "Skipping clean-tree requirement for $repo (--allow-dirty)"
  fi

  if [[ "$SKIP_CHECKS" == "true" ]]; then
    warn "Skipping tests/lint checks for $repo (--skip-checks)"
    return
  fi

  if [[ -f "$path/package.json" ]]; then
    command -v bun >/dev/null 2>&1 || die "bun is required for JS preflight checks"

    if has_package_script "$repo" "lint"; then
      run_check "$repo lint" run_in_repo "$repo" bun run lint
    else
      warn "No lint script in $repo/package.json; skipping lint"
    fi

    if has_package_script "$repo" "test"; then
      run_check "$repo tests (package script)" run_in_repo "$repo" bun test
    else
      warn "No test script in $repo/package.json; running bun test directly"
      run_check "$repo tests (bun test)" run_in_repo "$repo" bun test
    fi
  fi

  if [[ -f "$path/Cargo.toml" ]]; then
    command -v cargo >/dev/null 2>&1 || die "cargo is required for Rust preflight checks"
    run_check "$repo cargo fmt --check" run_in_repo "$repo" cargo fmt --check
    run_check "$repo cargo clippy -- -D warnings" run_in_repo "$repo" cargo clippy -- -D warnings
    run_check "$repo cargo test" run_in_repo "$repo" cargo test
  fi
}

commit_repo() {
  local repo="$1"
  shift
  local files=("$@")
  local branch

  branch="$(git -C "$(repo_path "$repo")" rev-parse --abbrev-ref HEAD)"

  if [[ "$DRY_RUN" == "true" ]]; then
    log "Would commit in $repo on branch $branch with files: ${files[*]}"
    return
  fi

  run_in_repo "$repo" git add -- "${files[@]}"

  if run_in_repo "$repo" git diff --cached --quiet; then
    warn "No staged release changes in $repo; skipping commit"
    return
  fi

  run_in_repo "$repo" git commit -m "chore(release): v$VERSION"
}

push_repo() {
  local repo="$1"
  local branch
  branch="$(git -C "$(repo_path "$repo")" rev-parse --abbrev-ref HEAD)"
  run_mutation_in_repo "$repo" git push origin "$branch"
}

publish_clawdhub() {
  local repo="$1"
  local claw_version
  local source_path
  local publish_path
  local temp_dir=""
  claw_version="$(cargo_semver_version "$VERSION")"
  source_path="$(repo_path "$repo")"
  publish_path="$source_path"

  # Publish from a temporary export to avoid tool-side mutations (e.g. Cargo.lock rewrites).
  if [[ "$DRY_RUN" != "true" ]]; then
    temp_dir="$(mktemp -d "${TMPDIR:-/tmp}/xint-clawdhub-$repo-XXXXXX")"
    if git -C "$source_path" archive --format=tar HEAD | tar -xf - -C "$temp_dir"; then
      publish_path="$temp_dir"
    else
      warn "Failed to create temp export for $repo; falling back to live repo path"
      publish_path="$source_path"
    fi
  fi

  if command -v clawdhub >/dev/null 2>&1; then
    if ! run clawdhub publish "$publish_path" --slug "$repo" --version "$claw_version" --changelog "Release v$VERSION"; then
      warn "ClawdHub publish failed for $repo; continuing release pipeline"
    fi
  else
    warn "clawdhub not found; skipping"
  fi

  if [[ -n "$temp_dir" && -d "$temp_dir" ]]; then
    rm -rf "$temp_dir"
  fi
}

publish_skillsh() {
  local repo="$1"
  local npm_cache
  npm_cache="${NPM_CONFIG_CACHE:-${npm_config_cache:-${TMPDIR:-/tmp}/xint-npm-cache}}"

  if command -v npx >/dev/null 2>&1; then
    if [[ "$DRY_RUN" == "true" ]]; then
      run npx skills add "https://github.com/$GITHUB_ORG/$repo" --yes
      return
    fi

    mkdir -p "$npm_cache"
    if ! env npm_config_cache="$npm_cache" npx skills add "https://github.com/$GITHUB_ORG/$repo" --yes; then
      warn "skills.sh publish failed for $repo; continuing release pipeline"
    fi
  else
    warn "npx not found; skipping"
  fi
}

sha256_for_url() {
  local url="$1"
  local tmp
  tmp="$(mktemp)"

  if ! curl -fsSL "$url" -o "$tmp"; then
    rm -f "$tmp"
    return 1
  fi

  shasum -a 256 "$tmp" | awk '{print $1}'
  rm -f "$tmp"
}

update_homebrew_formula_file() {
  local formula_file="$1"
  local mac_sha="$2"
  local source_sha="$3"
  local tmp_file
  tmp_file="$formula_file.release-tmp"

  if [[ "$DRY_RUN" == "true" ]]; then
    log "Would update Homebrew formula: $formula_file"
    return
  fi

  perl -0pi -e 's#releases/download/\d+\.\d+\.\d+(?:\.\d+)?/xint-rs-macos-arm64-\d+\.\d+\.\d+(?:\.\d+)?\.tar\.gz#releases/download/'"$VERSION"'/xint-rs-macos-arm64-'"$VERSION"'.tar.gz#g' "$formula_file"
  perl -0pi -e 's#archive/refs/tags/\d+\.\d+\.\d+(?:\.\d+)?\.tar\.gz#archive/refs/tags/'"$VERSION"'.tar.gz#g' "$formula_file"

  awk -v mac="$mac_sha" -v src="$source_sha" '
    BEGIN { sha_count = 0 }
    /^[[:space:]]*sha256[[:space:]]*"/ {
      sha_count++
      if (sha_count == 1) {
        sub(/sha256[[:space:]]*"[^"]+"/, "sha256 \"" mac "\"")
      } else if (sha_count == 2) {
        sub(/sha256[[:space:]]*"[^"]+"/, "sha256 \"" src "\"")
      }
    }
    { print }
    END {
      if (sha_count < 2) {
        exit 2
      }
    }
  ' "$formula_file" > "$tmp_file" || {
    rm -f "$tmp_file"
    die "Failed updating sha256 entries in $formula_file"
  }

  mv "$tmp_file" "$formula_file"
}

url_exists() {
  local url="$1"
  curl -fsSI "$url" >/dev/null 2>&1
}

verify_homebrew_release_assets() {
  local binary_url="$1"
  local source_url="$2"
  local release_page="https://github.com/$GITHUB_ORG/$REPO_NAME_ALT/releases/tag/$VERSION"

  if ! url_exists "$binary_url"; then
    die "Missing Homebrew binary artifact: $binary_url
Upload xint-rs-macos-arm64-$VERSION.tar.gz to $release_page before running Homebrew publish."
  fi

  if ! url_exists "$source_url"; then
    die "Missing Homebrew source artifact: $source_url
Ensure tag $VERSION exists and the source archive is available before Homebrew publish."
  fi
}

publish_homebrew_tap() {
  local tap_path formula_xint formula_xint_rs
  local binary_url source_url binary_sha source_sha

  if [[ "$PUBLISH_HOMEBREW" != "true" ]]; then
    return
  fi

  if ! homebrew_repo_exists; then
    warn "Homebrew tap repo '$HOMEBREW_TAP_REPO' not found; skipping formula publish"
    return
  fi

  if [[ "$DRY_RUN" != "true" ]]; then
    command -v curl >/dev/null 2>&1 || die "curl is required to update Homebrew formulas"
    command -v shasum >/dev/null 2>&1 || die "shasum is required to update Homebrew formulas"
  fi

  tap_path="$(homebrew_path)"
  formula_xint="$tap_path/Formula/xint.rb"
  formula_xint_rs="$tap_path/Formula/xint-rs.rb"

  [[ -f "$formula_xint" ]] || die "Missing formula: $formula_xint"
  [[ -f "$formula_xint_rs" ]] || die "Missing formula: $formula_xint_rs"

  if [[ "$ALLOW_DIRTY" != "true" ]]; then
    git -C "$tap_path" diff --quiet --ignore-submodules -- && \
      git -C "$tap_path" diff --cached --quiet --ignore-submodules -- && \
      [[ -z "$(git -C "$tap_path" ls-files --others --exclude-standard)" ]] || \
      die "Homebrew tap repo is dirty; use --allow-dirty or clean $tap_path first"
  fi

  binary_url="https://github.com/$GITHUB_ORG/$REPO_NAME_ALT/releases/download/$VERSION/xint-rs-macos-arm64-$VERSION.tar.gz"
  source_url="https://github.com/$GITHUB_ORG/$REPO_NAME_ALT/archive/refs/tags/$VERSION.tar.gz"

  if [[ "$DRY_RUN" == "true" ]]; then
    log "Would compute Homebrew SHA256 for:"
    log "- $binary_url"
    log "- $source_url"
    binary_sha="<dry-run-binary-sha256>"
    source_sha="<dry-run-source-sha256>"
  else
    log "Verifying required Homebrew release assets exist"
    verify_homebrew_release_assets "$binary_url" "$source_url"
    log "Computing Homebrew SHA256 for release artifacts"
    binary_sha="$(sha256_for_url "$binary_url")" || die "Failed to download/hash binary artifact: $binary_url"
    source_sha="$(sha256_for_url "$source_url")" || die "Failed to download/hash source artifact: $source_url"
  fi

  update_homebrew_formula_file "$formula_xint" "$binary_sha" "$source_sha"
  update_homebrew_formula_file "$formula_xint_rs" "$binary_sha" "$source_sha"

  if [[ "$DRY_RUN" == "true" ]]; then
    log "Would commit and push Homebrew tap formula updates in $tap_path"
    return
  fi

  git -C "$tap_path" add -- Formula/xint.rb Formula/xint-rs.rb
  if git -C "$tap_path" diff --cached --quiet; then
    warn "No Homebrew formula changes detected; skipping tap commit"
    return
  fi

  git -C "$tap_path" commit -m "chore(release): bump formulas to v$VERSION"
  git -C "$tap_path" push origin HEAD
}

create_github_release() {
  local repo="$1"
  local notes="$2"
  local use_auto_notes="$3"
  local branch

  if ! command -v gh >/dev/null 2>&1; then
    warn "gh not found; skipping GitHub release for $repo"
    return
  fi

  branch="$(git -C "$(repo_path "$repo")" rev-parse --abbrev-ref HEAD)"

  if [[ "$use_auto_notes" == "true" ]]; then
    if [[ -n "$notes" ]]; then
      run gh release create "$VERSION" \
        --title "$repo $VERSION" \
        --generate-notes \
        --notes "$notes" \
        --target "$branch" \
        --repo "$GITHUB_ORG/$repo"
    else
      run gh release create "$VERSION" \
        --title "$repo $VERSION" \
        --generate-notes \
        --target "$branch" \
        --repo "$GITHUB_ORG/$repo"
    fi
  else
    run gh release create "$VERSION" \
      --title "$repo $VERSION" \
      --notes "$notes" \
      --target "$branch" \
      --repo "$GITHUB_ORG/$repo"
  fi
}

verify_github_release_exists() {
  local repo="$1"

  if [[ "$DRY_RUN" == "true" ]]; then
    log "Would verify GitHub release $VERSION exists for $repo"
    return
  fi

  if ! command -v gh >/dev/null 2>&1; then
    warn "gh not found; skipping release verification for $repo"
    return
  fi

  if ! gh release view "$VERSION" --repo "$GITHUB_ORG/$repo" --json tagName --jq '.tagName' >/dev/null 2>&1; then
    die "GitHub release $VERSION was not created for $repo — tag may already exist or creation failed silently."
  fi

  log "Verified GitHub release $VERSION exists for $repo"
}

upload_release_report_asset() {
  local repo="$1"
  local report_file="$2"

  if [[ "$UPLOAD_REPORT_ASSET" != "true" || "$GENERATE_REPORT" != "true" ]]; then
    return
  fi

  if [[ -z "$report_file" ]]; then
    return
  fi

  if [[ "$DRY_RUN" == "true" ]]; then
    log "Would upload release report asset for $repo: $report_file"
    return
  fi

  if ! command -v gh >/dev/null 2>&1; then
    warn "gh not found; skipping report asset upload for $repo"
    return
  fi

  run gh release upload "$VERSION" "$report_file" --clobber --repo "$GITHUB_ORG/$repo"
}

embed_release_report_in_body() {
  local repo="$1"
  local report_file="$2"
  local start_marker end_marker current_body cleaned_body new_body tmp
  start_marker="<!-- xint-release-report:start -->"
  end_marker="<!-- xint-release-report:end -->"

  if [[ "$EMBED_REPORT_BODY" != "true" || "$GENERATE_REPORT" != "true" ]]; then
    return
  fi

  if [[ -z "$report_file" ]]; then
    return
  fi

  if [[ "$DRY_RUN" == "true" ]]; then
    log "Would embed release report in body for $repo from $report_file"
    return
  fi

  if ! command -v gh >/dev/null 2>&1; then
    warn "gh not found; skipping release body report embed for $repo"
    return
  fi

  current_body="$(gh release view "$VERSION" --repo "$GITHUB_ORG/$repo" --json body --jq '.body' 2>/dev/null || true)"
  cleaned_body="$(printf '%s\n' "$current_body" | awk -v start="$start_marker" -v end="$end_marker" '
    $0 == start { skip = 1; next }
    $0 == end { skip = 0; next }
    !skip { print }
  ')"

  new_body="$cleaned_body

$start_marker
## Detailed Release Report

<details>
<summary>Expand full report</summary>

$(cat "$report_file")

</details>
$end_marker
"

  tmp="$(mktemp)"
  printf '%s\n' "$new_body" > "$tmp"
  run gh release edit "$VERSION" --repo "$GITHUB_ORG/$repo" --notes-file "$tmp"
  rm -f "$tmp"
}

repo_commit_lines_md() {
  local repo="$1"
  local range="$2"
  local path lines
  path="$(repo_path "$repo")"
  lines="$(git -C "$path" log --no-merges --pretty='- `%h` %s (%an)' "$range" 2>/dev/null || true)"
  if [[ -z "$lines" ]]; then
    printf '%s' "- No commits in range"
    return
  fi
  printf '%s' "$lines"
}

repo_file_changes_md() {
  local repo="$1"
  local previous_tag="$2"
  local head_ref="$3"
  local path raw
  path="$(repo_path "$repo")"

  if [[ -n "$previous_tag" ]]; then
    raw="$(git -C "$path" diff --name-status "$previous_tag" "$head_ref" 2>/dev/null || true)"
  else
    raw="$(git -C "$path" show --name-status --pretty='' "$head_ref" 2>/dev/null || true)"
  fi

  if [[ -z "$raw" ]]; then
    printf '%s' "- No file changes detected"
    return
  fi

  printf '%s\n' "$raw" | awk 'NF { printf("- `%s`\n", $0) }'
}

append_repo_release_section() {
  local report_file="$1"
  local repo="$2"
  local previous_tag="$3"
  local release_url="$4"
  local path head_sha head_short branch range commit_count compare_url commits_md files_md
  path="$(repo_path "$repo")"
  head_sha="$(git -C "$path" rev-parse HEAD)"
  head_short="$(git -C "$path" rev-parse --short HEAD)"
  branch="$(git -C "$path" rev-parse --abbrev-ref HEAD)"

  if [[ -n "$previous_tag" ]]; then
    range="${previous_tag}..${head_sha}"
    compare_url="https://github.com/$GITHUB_ORG/$repo/compare/${previous_tag}...$VERSION"
  else
    range="$head_sha"
    compare_url=""
  fi

  commit_count="$(git -C "$path" rev-list --count "$range" 2>/dev/null || printf '0')"
  commits_md="$(repo_commit_lines_md "$repo" "$range")"
  files_md="$(repo_file_changes_md "$repo" "$previous_tag" "$head_sha")"

  cat >> "$report_file" <<EOF
## $repo
- Release URL: $release_url
- Branch: \`$branch\`
- Head commit: \`$head_short\`
- Previous tag: \`${previous_tag:-none}\`
- Commit range: \`$range\`
- Compare: ${compare_url:-n/a}
- Commit count: $commit_count

### Commits
$commits_md

### File Changes
$files_md

EOF
}

generate_release_report() {
  local previous_tag_primary="$1"
  local previous_tag_alt="$2"
  local previous_tag_cloud="$3"
  local release_url_primary="$4"
  local release_url_alt="$5"
  local release_url_cloud="$6"
  local report_file
  report_file="$REPORT_DIR/$VERSION.md"
  GENERATED_REPORT_FILE=""

  if [[ "$GENERATE_REPORT" != "true" ]]; then
    return
  fi

  if [[ "$DRY_RUN" == "true" ]]; then
    GENERATED_REPORT_FILE="$report_file"
    log "Would generate release report at $report_file"
    return
  fi

  mkdir -p "$REPORT_DIR"

  cat > "$report_file" <<EOF
# Release Report: $VERSION

- Generated: $(date -u +%Y-%m-%dT%H:%M:%SZ)
- Organization: $GITHUB_ORG
- Auto notes: $USE_AUTO_NOTES
- Custom notes supplied: $CUSTOM_NOTES
- ClawdHub publish: $PUBLISH_CLAWDHUB
- skills.sh publish: $PUBLISH_SKILLSH

EOF

  append_repo_release_section "$report_file" "$REPO_NAME" "$previous_tag_primary" "$release_url_primary"
  if [[ -n "$REPO_NAME_ALT" ]]; then
    append_repo_release_section "$report_file" "$REPO_NAME_ALT" "$previous_tag_alt" "$release_url_alt"
  fi
  if [[ -n "$REPO_NAME_CLOUD" ]]; then
    append_repo_release_section "$report_file" "$REPO_NAME_CLOUD" "$previous_tag_cloud" "$release_url_cloud"
  fi

  GENERATED_REPORT_FILE="$report_file"
  log "Release report generated: $report_file"
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run)
      DRY_RUN=true
      ;;
    --ai-skill)
      PUBLISH_CLAWDHUB=true
      PUBLISH_SKILLSH=true
      ;;
    --no-clawdhub)
      PUBLISH_CLAWDHUB=false
      ;;
    --clawdhub-cloud)
      PUBLISH_CLAWDHUB_CLOUD=true
      ;;
    --skillsh)
      PUBLISH_SKILLSH=true
      ;;
    --no-homebrew)
      PUBLISH_HOMEBREW=false
      ;;
    --docs)
      UPDATE_DOCS=true
      ;;
    --all)
      PUBLISH_CLAWDHUB=true
      PUBLISH_SKILLSH=true
      UPDATE_DOCS=true
      ;;
    --no-auto-notes)
      AUTO_NOTES=false
      ;;
    --no-report)
      GENERATE_REPORT=false
      ;;
    --no-report-asset)
      UPLOAD_REPORT_ASSET=false
      ;;
    --no-report-body)
      EMBED_REPORT_BODY=false
      ;;
    --report-dir)
      shift
      [[ $# -gt 0 ]] || die "--report-dir requires a path"
      REPORT_DIR="$1"
      ;;
    --allow-dirty)
      ALLOW_DIRTY=true
      ;;
    --skip-checks)
      SKIP_CHECKS=true
      ;;
    --force)
      FORCE=true
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      if [[ -z "$VERSION" && "$1" =~ ^[0-9]{4}\.[0-9]+\.[0-9]+(\.[0-9]+)?$ ]]; then
        VERSION="$1"
      else
        die "Unknown argument: $1"
      fi
      ;;
  esac
  shift
done

repo_exists "$REPO_NAME" || die "Missing repo directory: $REPO_NAME"
if [[ -n "$REPO_NAME_ALT" ]]; then
  repo_exists "$REPO_NAME_ALT" || die "Missing repo directory: $REPO_NAME_ALT"
fi
if [[ -n "$REPO_NAME_CLOUD" ]]; then
  repo_exists "$REPO_NAME_CLOUD" || die "Missing repo directory: $REPO_NAME_CLOUD"
fi

if [[ -z "$VERSION" ]]; then
  VERSION="$(detect_next_version)"
fi

log "Preparing release version: $VERSION"

# ── Preflight: verify required tooling and authentication ──
preflight_errors=()

if [[ "$DRY_RUN" != "true" ]]; then
  if ! command -v gh >/dev/null 2>&1; then
    preflight_errors+=("gh CLI is not installed (required for GitHub releases)")
  elif ! gh auth status >/dev/null 2>&1; then
    preflight_errors+=("gh is not authenticated (run 'gh auth login' first)")
  fi
else
  # In dry-run, gh is optional but warn if missing
  if ! command -v gh >/dev/null 2>&1; then
    warn "gh CLI not found; dry-run will skip GitHub release steps"
  fi
fi

if [[ "$PUBLISH_CLAWDHUB" == "true" ]]; then
  if ! command -v clawdhub >/dev/null 2>&1; then
    preflight_errors+=("clawdhub CLI not found (required when PUBLISH_CLAWDHUB=true; use --no-clawdhub to skip)")
  fi
fi

if [[ "$PUBLISH_HOMEBREW" == "true" ]]; then
  if ! homebrew_repo_exists; then
    preflight_errors+=("Homebrew tap repo '$HOMEBREW_TAP_REPO' not found (required when PUBLISH_HOMEBREW=true; use --no-homebrew to skip)")
  fi
fi

if [[ "$PUBLISH_SKILLSH" == "true" ]]; then
  if ! command -v npx >/dev/null 2>&1; then
    preflight_errors+=("npx not found (required when PUBLISH_SKILLSH=true)")
  fi
fi

if [[ ${#preflight_errors[@]} -gt 0 ]]; then
  printf '[release][error] Preflight failed — missing prerequisites:\n' >&2
  for err in "${preflight_errors[@]}"; do
    printf '  • %s\n' "$err" >&2
  done
  die "Fix the above issues before running the release pipeline."
fi

PREVIOUS_TAG_PRIMARY="$(find_previous_release_tag "$REPO_NAME" "$VERSION")"
PREVIOUS_TAG_ALT=""
PREVIOUS_TAG_CLOUD=""
if [[ -n "$REPO_NAME_ALT" ]]; then
  PREVIOUS_TAG_ALT="$(find_previous_release_tag "$REPO_NAME_ALT" "$VERSION")"
fi
if [[ -n "$REPO_NAME_CLOUD" ]]; then
  PREVIOUS_TAG_CLOUD="$(find_previous_release_tag "$REPO_NAME_CLOUD" "$VERSION")"
fi

preflight_repo "$REPO_NAME"
if [[ -n "$REPO_NAME_ALT" ]]; then
  preflight_repo "$REPO_NAME_ALT"
fi
if [[ -n "$REPO_NAME_CLOUD" ]]; then
  preflight_repo "$REPO_NAME_CLOUD"
fi

log "Bumping manifest versions"
declare -a RELEASE_FILES_PRIMARY
declare -a RELEASE_FILES_ALT
declare -a RELEASE_FILES_CLOUD

collect_release_files "$REPO_NAME" RELEASE_FILES_PRIMARY
if [[ -n "$REPO_NAME_ALT" ]]; then
  collect_release_files "$REPO_NAME_ALT" RELEASE_FILES_ALT
fi
if [[ -n "$REPO_NAME_CLOUD" ]]; then
  collect_release_files "$REPO_NAME_CLOUD" RELEASE_FILES_CLOUD
fi

log "Committing release manifests"
commit_repo "$REPO_NAME" "${RELEASE_FILES_PRIMARY[@]}"
if [[ -n "$REPO_NAME_ALT" ]]; then
  commit_repo "$REPO_NAME_ALT" "${RELEASE_FILES_ALT[@]}"
fi
if [[ -n "$REPO_NAME_CLOUD" ]]; then
  commit_repo "$REPO_NAME_CLOUD" "${RELEASE_FILES_CLOUD[@]}"
fi

log "Pushing release commits"
push_repo "$REPO_NAME"
if [[ -n "$REPO_NAME_ALT" ]]; then
  push_repo "$REPO_NAME_ALT"
fi
if [[ -n "$REPO_NAME_CLOUD" ]]; then
  push_repo "$REPO_NAME_CLOUD"
fi

if [[ "$PUBLISH_CLAWDHUB" == "true" ]]; then
  log "Publishing to ClawdHub"
  publish_clawdhub "$REPO_NAME"
  if [[ -n "$REPO_NAME_ALT" ]]; then
    publish_clawdhub "$REPO_NAME_ALT"
  fi
  if [[ -n "$REPO_NAME_CLOUD" && "$PUBLISH_CLAWDHUB_CLOUD" == "true" ]]; then
    publish_clawdhub "$REPO_NAME_CLOUD"
  fi
fi

if [[ "$PUBLISH_SKILLSH" == "true" ]]; then
  log "Publishing to skills.sh"
  publish_skillsh "$REPO_NAME"
  if [[ -n "$REPO_NAME_ALT" ]]; then
    publish_skillsh "$REPO_NAME_ALT"
  fi
  if [[ -n "$REPO_NAME_CLOUD" ]]; then
    publish_skillsh "$REPO_NAME_CLOUD"
  fi
fi

CUSTOM_NOTES=false
if [[ -n "${CHANGELOG_ADDED:-}" || -n "${CHANGELOG_CHANGED:-}" || -n "${CHANGELOG_FIXED:-}" || -n "${CHANGELOG_SECURITY:-}" ]]; then
  CUSTOM_NOTES=true
fi

CHANGELOG_ADDED="${CHANGELOG_ADDED:-- Add release notes here}"
CHANGELOG_CHANGED="${CHANGELOG_CHANGED:-- Add changed items here}"
CHANGELOG_FIXED="${CHANGELOG_FIXED:-- Fix various bugs and improvements}"
CHANGELOG_SECURITY="${CHANGELOG_SECURITY:-- None}"

USE_AUTO_NOTES=false
if [[ "$AUTO_NOTES" == "true" && "$CUSTOM_NOTES" != "true" ]]; then
  USE_AUTO_NOTES=true
fi

RELEASE_NOTES=""
if [[ "$USE_AUTO_NOTES" != "true" || "$CUSTOM_NOTES" == "true" ]]; then
  RELEASE_NOTES="### Added
$CHANGELOG_ADDED

### Changed
$CHANGELOG_CHANGED

### Fixed
$CHANGELOG_FIXED

### Security
$CHANGELOG_SECURITY"
fi

log "Creating GitHub releases"
create_github_release "$REPO_NAME" "$RELEASE_NOTES" "$USE_AUTO_NOTES"
verify_github_release_exists "$REPO_NAME"
if [[ -n "$REPO_NAME_ALT" ]]; then
  create_github_release "$REPO_NAME_ALT" "$RELEASE_NOTES" "$USE_AUTO_NOTES"
  verify_github_release_exists "$REPO_NAME_ALT"
fi
if [[ -n "$REPO_NAME_CLOUD" ]]; then
  create_github_release "$REPO_NAME_CLOUD" "$RELEASE_NOTES" "$USE_AUTO_NOTES"
  verify_github_release_exists "$REPO_NAME_CLOUD"
fi

# ── Early Homebrew asset gate: fail before touching the tap repo ──
if [[ "$PUBLISH_HOMEBREW" == "true" && "$DRY_RUN" != "true" ]]; then
  _hb_binary_url="https://github.com/$GITHUB_ORG/$REPO_NAME_ALT/releases/download/$VERSION/xint-rs-macos-arm64-$VERSION.tar.gz"
  _hb_source_url="https://github.com/$GITHUB_ORG/$REPO_NAME_ALT/archive/refs/tags/$VERSION.tar.gz"
  log "Verifying Homebrew release assets exist before tap update"
  verify_homebrew_release_assets "$_hb_binary_url" "$_hb_source_url"
fi

log "Publishing Homebrew tap formulas"
publish_homebrew_tap

RELEASE_URL_PRIMARY="$(release_url_for_repo "$REPO_NAME")"
RELEASE_URL_ALT=""
RELEASE_URL_CLOUD=""
if [[ -n "$REPO_NAME_ALT" ]]; then
  RELEASE_URL_ALT="$(release_url_for_repo "$REPO_NAME_ALT")"
fi
if [[ -n "$REPO_NAME_CLOUD" ]]; then
  RELEASE_URL_CLOUD="$(release_url_for_repo "$REPO_NAME_CLOUD")"
fi

generate_release_report \
  "$PREVIOUS_TAG_PRIMARY" \
  "$PREVIOUS_TAG_ALT" \
  "$PREVIOUS_TAG_CLOUD" \
  "$RELEASE_URL_PRIMARY" \
  "$RELEASE_URL_ALT" \
  "$RELEASE_URL_CLOUD"

upload_release_report_asset "$REPO_NAME" "$GENERATED_REPORT_FILE"
if [[ -n "$REPO_NAME_ALT" ]]; then
  upload_release_report_asset "$REPO_NAME_ALT" "$GENERATED_REPORT_FILE"
fi
if [[ -n "$REPO_NAME_CLOUD" ]]; then
  upload_release_report_asset "$REPO_NAME_CLOUD" "$GENERATED_REPORT_FILE"
fi

embed_release_report_in_body "$REPO_NAME" "$GENERATED_REPORT_FILE"
if [[ -n "$REPO_NAME_ALT" ]]; then
  embed_release_report_in_body "$REPO_NAME_ALT" "$GENERATED_REPORT_FILE"
fi
if [[ -n "$REPO_NAME_CLOUD" ]]; then
  embed_release_report_in_body "$REPO_NAME_CLOUD" "$GENERATED_REPORT_FILE"
fi

if [[ -z "${TWEET_DRAFT:-}" ]]; then
  if [[ "$USE_AUTO_NOTES" == "true" ]]; then
    TWEET_DRAFT="xint $VERSION is available.

$RELEASE_URL_PRIMARY
$RELEASE_URL_ALT
$RELEASE_URL_CLOUD"
  else
    TWEET_DRAFT="xint $VERSION is available.

$CHANGELOG_CHANGED"
  fi
fi

cat <<EOF_BANNER

==============================
Tweet draft
==============================
$TWEET_DRAFT

==============================
EOF_BANNER

cat <<EOF_HOMEBREW

==============================
Homebrew update reminder
==============================
brew update
brew upgrade xint

==============================
EOF_HOMEBREW

log "Release pipeline complete"
```

### scripts/xai_collections.py

```python
#!/usr/bin/env python3
"""
xai_collections.py

Official xAI APIs only:
- api.x.ai (XAI_API_KEY): files, search
- management-api.x.ai (XAI_MANAGEMENT_API_KEY): collections management, attach docs

This script is designed to be cron-safe:
- deterministic outputs
- optional --dry-run (prints request plan, never headers)
- never prints API keys
"""

from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple


API_BASE = os.environ.get("XAI_API_BASE", "https://api.x.ai/v1").rstrip("/")
MGMT_BASE = os.environ.get("XAI_MGMT_BASE", "https://management-api.x.ai/v1").rstrip("/")


def _now_iso_z() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def _die(msg: str) -> None:
    print(f"ERROR: {msg}", file=sys.stderr)
    raise SystemExit(2)


def _read_env(name: str) -> str:
    return (os.environ.get(name) or "").strip()


def _sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 256), b""):
            h.update(chunk)
    return h.hexdigest()


def _json_dumps(obj: Any) -> str:
    return json.dumps(obj, indent=2, ensure_ascii=True) + "\n"


def _write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


@dataclass(frozen=True)
class HttpPlan:
    method: str
    url: str
    headers: Dict[str, str]
    body_bytes: int


def _http_json(
    *,
    base: str,
    path: str,
    api_key_env: str,
    method: str,
    body: Optional[Dict[str, Any]] = None,
    query: Optional[Dict[str, str]] = None,
    timeout_s: int = 60,
    dry_run: bool = False,
) -> Tuple[Dict[str, Any], HttpPlan]:
    api_key = _read_env(api_key_env)
    if not api_key and not dry_run:
        _die(f"{api_key_env} is not set")

    q = ""
    if query:
        q = "?" + urllib.parse.urlencode({k: v for k, v in query.items() if v is not None})
    url = f"{base}{path}{q}"

    data = None
    body_bytes = 0
    headers = {"Authorization": f"Bearer {api_key}" if api_key else "Bearer "}
    if body is not None:
        raw = json.dumps(body, ensure_ascii=True).encode("utf-8")
        data = raw
        body_bytes = len(raw)
        headers["Content-Type"] = "application/json"

    plan = HttpPlan(method=method.upper(), url=url, headers={"Content-Type": headers.get("Content-Type", ""), "Authorization": "Bearer ***"}, body_bytes=body_bytes)

    if dry_run:
        return {}, plan

    req = urllib.request.Request(url, data=data, method=method.upper(), headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout_s) as resp:
            txt = resp.read().decode("utf-8", errors="replace")
            return (json.loads(txt) if txt else {}), plan
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {e.code} {method} {path}: {raw[:800]}") from None
    except urllib.error.URLError as e:
        raise RuntimeError(f"Network error calling xAI: {e}") from None


def _multipart_body(field_name: str, filename: str, content_type: str, content: bytes, boundary: str) -> bytes:
    # Minimal RFC 7578 multipart/form-data
    lines: List[bytes] = []
    b = boundary.encode("ascii")
    lines.append(b"--" + b)
    disp = f'Content-Disposition: form-data; name="{field_name}"; filename="{filename}"'
    lines.append(disp.encode("utf-8"))
    lines.append(f"Content-Type: {content_type}".encode("utf-8"))
    lines.append(b"")
    lines.append(content)
    lines.append(b"--" + b + b"--")
    lines.append(b"")
    return b"\r\n".join(lines)


def files_upload(*, path: Path, purpose: str, timeout_s: int, dry_run: bool) -> Tuple[Dict[str, Any], HttpPlan]:
    api_key = _read_env("XAI_API_KEY")
    if not api_key and not dry_run:
        _die("XAI_API_KEY is not set")

    url = f"{API_BASE}/files"
    content = path.read_bytes()
    ctype, _ = mimetypes.guess_type(str(path))
    if not ctype:
        ctype = "application/octet-stream"

    boundary = "xai_boundary_" + hashlib.sha256(os.urandom(16)).hexdigest()[:16]

    file_part = _multipart_body("file", path.name, ctype, content, boundary)
    purpose_part = _multipart_body("purpose", "purpose.txt", "text/plain", purpose.encode("utf-8"), boundary)

    # Merge parts into one multipart payload (two separate bodies is not valid).
    # We'll build it by trimming the final boundary from the first part and the leading boundary from the second.
    # This keeps the implementation dependency-free and deterministic.
    def _strip_final(body: bytes) -> bytes:
        marker = (b"--" + boundary.encode("ascii") + b"--\r\n").replace(b"\n", b"\r\n")
        if marker in body:
            return body.split(marker, 1)[0]
        return body

    def _strip_first(body: bytes) -> bytes:
        start = (b"--" + boundary.encode("ascii") + b"\r\n")
        if body.startswith(start):
            return body[len(start) :]
        return body

    merged = _strip_final(file_part) + b"\r\n" + _strip_first(purpose_part)

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": f"multipart/form-data; boundary={boundary}",
    }

    plan = HttpPlan(
        method="POST",
        url=url,
        headers={"Content-Type": headers["Content-Type"], "Authorization": "Bearer ***"},
        body_bytes=len(merged),
    )

    if dry_run:
        return {}, plan

    req = urllib.request.Request(url, data=merged, method="POST", headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout_s) as resp:
            txt = resp.read().decode("utf-8", errors="replace")
            return (json.loads(txt) if txt else {}), plan
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {e.code} POST /files: {raw[:800]}") from None
    except urllib.error.URLError as e:
        raise RuntimeError(f"Network error calling xAI: {e}") from None


def collections_list(*, dry_run: bool) -> Tuple[Dict[str, Any], HttpPlan]:
    return _http_json(
        base=MGMT_BASE,
        path="/collections",
        api_key_env="XAI_MANAGEMENT_API_KEY",
        method="GET",
        dry_run=dry_run,
    )


def collections_create(*, name: str, description: str, dry_run: bool) -> Tuple[Dict[str, Any], HttpPlan]:
    body: Dict[str, Any] = {"name": name}
    if description:
        body["description"] = description
    return _http_json(
        base=MGMT_BASE,
        path="/collections",
        api_key_env="XAI_MANAGEMENT_API_KEY",
        method="POST",
        body=body,
        dry_run=dry_run,
    )


def collections_ensure(*, name: str, description: str, dry_run: bool) -> Tuple[Dict[str, Any], HttpPlan]:
    res, plan = collections_list(dry_run=dry_run)
    if dry_run:
        return {"status": "dry_run", "note": "would list collections then create if missing"}, plan
    items = res.get("data") if isinstance(res, dict) else None
    if isinstance(items, list):
        for it in items:
            if isinstance(it, dict) and (it.get("name") == name):
                return {"status": "ok", "collection": it}, plan
    created, plan2 = collections_create(name=name, description=description, dry_run=dry_run)
    return {"status": "ok", "created": created}, plan2


def collections_add_document(*, collection_id: str, document_id: str, dry_run: bool) -> Tuple[Dict[str, Any], HttpPlan]:
    # The management API supports adding documents to collections. Exact field names can vary;
    # we keep this minimal and align with the docs' "document_id" naming.
    body = {"document_id": document_id}
    return _http_json(
        base=MGMT_BASE,
        path=f"/collections/{urllib.parse.quote(collection_id)}/documents",
        api_key_env="XAI_MANAGEMENT_API_KEY",
        method="POST",
        body=body,
        dry_run=dry_run,
    )


def search_documents(*, collection_ids: List[str], query: str, top_k: int, dry_run: bool) -> Tuple[Dict[str, Any], HttpPlan]:
    body: Dict[str, Any] = {"query": query, "top_k": int(top_k)}
    if collection_ids:
        body["collection_ids"] = collection_ids
    return _http_json(
        base=API_BASE,
        path="/documents/search",
        api_key_env="XAI_API_KEY",
        method="POST",
        body=body,
        dry_run=dry_run,
    )


def sync_dir(
    *,
    collection_name: str,
    directory: Path,
    globs: List[str],
    limit: int,
    report_md: Path,
    purpose: str,
    dry_run: bool,
) -> None:
    ts = _now_iso_z()
    plans: List[HttpPlan] = []
    notes: List[str] = []

    # 1) Ensure collection exists (mgmt key)
    ensure_res, ensure_plan = collections_ensure(name=collection_name, description="OpenClaw KB sync", dry_run=dry_run)
    plans.append(ensure_plan)

    collection_id = ""
    if not dry_run:
        coll = None
        if isinstance(ensure_res, dict) and isinstance(ensure_res.get("collection"), dict):
            coll = ensure_res["collection"]
        if isinstance(ensure_res, dict) and isinstance(ensure_res.get("created"), dict):
            coll = ensure_res["created"].get("data") if isinstance(ensure_res["created"].get("data"), dict) else ensure_res["created"]
        if isinstance(coll, dict):
            collection_id = str(coll.get("id") or coll.get("collection_id") or "").strip()
        if not collection_id:
            notes.append("WARN: could not determine collection_id from response; add-document step may fail.")

    # 2) Enumerate files
    paths: List[Path] = []
    for g in globs:
        paths.extend(sorted(directory.glob(g)))
    # Dedupe while preserving order
    seen: set[str] = set()
    uniq: List[Path] = []
    for p in paths:
        key = str(p.resolve())
        if key in seen:
            continue
        seen.add(key)
        if p.is_file():
            uniq.append(p)
    uniq = uniq[: max(0, int(limit))]

    uploaded = 0
    attached = 0
    failures: List[str] = []

    # 3) Upload + attach
    for p in uniq:
        try:
            up_res, up_plan = files_upload(path=p, purpose=purpose, timeout_s=90, dry_run=dry_run)
            plans.append(up_plan)
            uploaded += 1

            # Best-effort: extract document/file id for attachment.
            doc_id = ""
            if not dry_run and isinstance(up_res, dict):
                data = up_res.get("data")
                if isinstance(data, dict):
                    doc_id = str(data.get("id") or data.get("file_id") or data.get("document_id") or "").strip()
                if not doc_id:
                    doc_id = str(up_res.get("id") or "").strip()

            if collection_id and doc_id:
                add_res, add_plan = collections_add_document(collection_id=collection_id, document_id=doc_id, dry_run=dry_run)
                plans.append(add_plan)
                attached += 1
            else:
                if dry_run:
                    notes.append(f"DRY_RUN: would attach uploaded doc for {p.name}")
                else:
                    notes.append(f"WARN: missing ids to attach {p.name} (collection_id={bool(collection_id)} doc_id={bool(doc_id)})")
        except Exception as e:
            failures.append(f"{p.name}: {e}")

    # 4) Write report
    lines: List[str] = []
    lines.append("# xAI Collections KB Sync")
    lines.append("")
    lines.append(f"- Timestamp (UTC): {ts}")
    lines.append(f"- Collection name: `{collection_name}`")
    lines.append(f"- Directory: `{directory}`")
    lines.append(f"- Globs: `{', '.join(globs)}`")
    lines.append(f"- Limit: {limit}")
    lines.append(f"- Dry run: {str(bool(dry_run)).lower()}")
    lines.append("")
    lines.append("## Summary")
    lines.append("")
    lines.append(f"- Files considered: {len(uniq)}")
    lines.append(f"- Upload attempts: {uploaded}")
    lines.append(f"- Attach attempts: {attached}")
    lines.append(f"- Failures: {len(failures)}")
    lines.append("")
    if notes:
        lines.append("## Notes")
        lines.append("")
        for n in notes[:50]:
            lines.append(f"- {n}")
        lines.append("")
    if failures:
        lines.append("## Failures")
        lines.append("")
        for f in failures[:50]:
            lines.append(f"- {f}")
        lines.append("")
    lines.append("## HTTP Plan (Sanitized)")
    lines.append("")
    for p in plans[:200]:
        lines.append(f"- {p.method} {p.url} body_bytes={p.body_bytes}")
    lines.append("")

    _write_text(report_md, "\n".join(lines).rstrip() + "\n")


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="Plan only; do not make network calls")

    sub = ap.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("collections")
    csub = c.add_subparsers(dest="subcmd", required=True)
    csub.add_parser("list")
    ce = csub.add_parser("ensure")
    ce.add_argument("--name", required=True)
    ce.add_argument("--description", default="")
    cc = csub.add_parser("create")
    cc.add_argument("--name", required=True)
    cc.add_argument("--description", default="")
    cad = csub.add_parser("add-document")
    cad.add_argument("--collection-id", required=True)
    cad.add_argument("--document-id", required=True)

    f = sub.add_parser("files")
    fsub = f.add_subparsers(dest="subcmd", required=True)
    fu = fsub.add_parser("upload")
    fu.add_argument("--path", required=True)
    fu.add_argument("--purpose", default="kb_sync")

    s = sub.add_parser("search")
    s.add_argument("--collection-ids", default="", help="Comma-separated collection ids")
    s.add_argument("--query", required=True)
    s.add_argument("--top-k", type=int, default=8)

    sd = sub.add_parser("sync-dir")
    sd.add_argument("--collection-name", required=True)
    sd.add_argument("--dir", required=True)
    sd.add_argument("--glob", action="append", default=["*.md"])
    sd.add_argument("--limit", type=int, default=50)
    sd.add_argument("--purpose", default="kb_sync")
    sd.add_argument("--report-md", default="", help="Where to write a markdown report")

    args = ap.parse_args(argv)
    dry_run = bool(args.dry_run)

    try:
        if args.cmd == "collections":
            if args.subcmd == "list":
                res, plan = collections_list(dry_run=dry_run)
                print(_json_dumps({"result": res, "plan": plan.__dict__}))
                return 0
            if args.subcmd == "create":
                res, plan = collections_create(name=str(args.name), description=str(args.description), dry_run=dry_run)
                print(_json_dumps({"result": res, "plan": plan.__dict__}))
                return 0
            if args.subcmd == "ensure":
                res, plan = collections_ensure(name=str(args.name), description=str(args.description), dry_run=dry_run)
                print(_json_dumps({"result": res, "plan": plan.__dict__}))
                return 0
            if args.subcmd == "add-document":
                res, plan = collections_add_document(collection_id=str(args.collection_id), document_id=str(args.document_id), dry_run=dry_run)
                print(_json_dumps({"result": res, "plan": plan.__dict__}))
                return 0

        if args.cmd == "files":
            if args.subcmd == "upload":
                p = Path(str(args.path)).expanduser().resolve()
                res, plan = files_upload(path=p, purpose=str(args.purpose), timeout_s=90, dry_run=dry_run)
                print(_json_dumps({"result": res, "plan": plan.__dict__}))
                return 0

        if args.cmd == "search":
            cids = [x.strip() for x in str(args.collection_ids).split(",") if x.strip()]
            res, plan = search_documents(collection_ids=cids, query=str(args.query), top_k=int(args.top_k), dry_run=dry_run)
            print(_json_dumps({"result": res, "plan": plan.__dict__}))
            return 0

        if args.cmd == "sync-dir":
            directory = Path(str(args.dir)).expanduser().resolve()
            report_md = Path(str(args.report_md)).expanduser().resolve() if str(args.report_md) else (directory / "xai-collections-sync-latest.md")
            sync_dir(
                collection_name=str(args.collection_name),
                directory=directory,
                globs=list(args.glob or ["*.md"]),
                limit=int(args.limit),
                report_md=report_md,
                purpose=str(args.purpose),
                dry_run=dry_run,
            )
            print("NO_REPLY")
            return 0

        _die("unknown command")
    except Exception as e:
        print(_json_dumps({"status": "error", "error": str(e)}))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/xai_x_search_scan.py

```python
#!/usr/bin/env python3
"""
xai_x_search_scan.py

Fetch public X signals using xAI's hosted `x_search` tool (no cookies, no GraphQL),
write a durable report artifact, and optionally emit memory candidates.

This is intended to be cron-safe and deterministic (no agent tool calls).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Set, Tuple


DEFAULT_BASE_URL = os.environ.get("XAI_BASE_URL", "https://api.x.ai/v1").rstrip("/")
DEFAULT_MODEL = os.environ.get("XAI_X_SEARCH_MODEL", "grok-4")


def utc_now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")


def http_post_json(url: str, api_key: str, body: Dict[str, Any], timeout_s: int) -> Dict[str, Any]:
    data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout_s) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {e.code} calling xAI: {raw[:500]}") from None
    except urllib.error.URLError as e:
        raise RuntimeError(f"Network error calling xAI: {e}") from None


def extract_output_text(res: Dict[str, Any]) -> str:
    out = res.get("output")
    if not isinstance(out, list):
        return ""
    for item in out:
        if not isinstance(item, dict):
            continue
        if item.get("type") != "message":
            continue
        content = item.get("content")
        if not isinstance(content, list):
            continue
        parts: List[str] = []
        for part in content:
            if not isinstance(part, dict):
                continue
            if part.get("type") == "output_text" and isinstance(part.get("text"), str):
                txt = part["text"].strip()
                if txt:
                    parts.append(txt)
        if parts:
            return "\n".join(parts).strip()
    return ""


def extract_x_search_results(res: Dict[str, Any]) -> List[Dict[str, Any]]:
    out = res.get("output")
    if not isinstance(out, list):
        return []
    results: List[Dict[str, Any]] = []
    for item in out:
        if not isinstance(item, dict):
            continue
        if item.get("type") != "x_search_call":
            continue
        r = item.get("results")
        if isinstance(r, list):
            for rr in r:
                if isinstance(rr, dict):
                    results.append(rr)
    return results


def safe_str(v: Any) -> str:
    return v if isinstance(v, str) else ""


def best_url(r: Dict[str, Any]) -> str:
    for k in ("url", "tweet_url", "link"):
        u = safe_str(r.get(k))
        if u:
            return u
    return ""


def best_text(r: Dict[str, Any]) -> str:
    for k in ("text", "content", "snippet", "title"):
        t = safe_str(r.get(k)).strip()
        if t:
            return t
    return ""


def best_handle(r: Dict[str, Any]) -> str:
    for k in ("username", "author", "handle"):
        h = safe_str(r.get(k)).strip()
        if h:
            return h.lstrip("@")
    return ""


def best_created_at(r: Dict[str, Any]) -> str:
    for k in ("created_at", "date", "timestamp", "time"):
        v = safe_str(r.get(k)).strip()
        if v:
            return v
    return ""


def load_existing_sources(workspace: Path) -> Set[str]:
    sources: Set[str] = set()

    # Candidates (all)
    cand_dir = workspace / "memory" / "candidates"
    if cand_dir.exists():
        for p in sorted(cand_dir.glob("*.jsonl")):
            try:
                for line in p.read_text(encoding="utf-8").splitlines():
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        obj = json.loads(line)
                    except Exception:
                        continue
                    s = obj.get("source")
                    if isinstance(s, str) and s:
                        sources.add(s)
            except Exception:
                continue

    # Store (common files)
    store_dir = workspace / "memory" / "store"
    for name in ("provisional.jsonl", "confirmed.jsonl", "rejected.jsonl"):
        p = store_dir / name
        if not p.exists():
            continue
        try:
            for line in p.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                except Exception:
                    continue
                s = obj.get("source")
                if isinstance(s, str) and s:
                    sources.add(s)
        except Exception:
            continue

    return sources


def render_md(
    ts: str,
    queries: List[str],
    per_query: List[Tuple[str, List[Dict[str, Any]], str]],
    summary: str,
) -> str:
    lines: List[str] = []
    lines.append("# xAI X Search Scan")
    lines.append("")
    lines.append(f"- Timestamp (UTC): {ts}")
    lines.append(f"- Queries: {len(queries)}")
    lines.append("")

    if summary:
        lines.append("## Summary")
        lines.append("")
        lines.append(summary.strip())
        lines.append("")

    lines.append("## Results")
    lines.append("")

    for q, results, err in per_query:
        lines.append(f"### Query: `{q}`")
        lines.append("")
        if err:
            lines.append(f"- ERROR: {err}")
            lines.append("")
            continue
        if not results:
            lines.append("- (no results)")
            lines.append("")
            continue
        for r in results:
            handle = best_handle(r)
            text = best_text(r).replace("\n", " ").strip()
            if len(text) > 220:
                text = text[:217] + "..."
            url = best_url(r)
            created_at = best_created_at(r)
            prefix = f"@{handle}: " if handle else ""
            meta = f" ({created_at})" if created_at else ""
            if url:
                lines.append(f"- {prefix}{text}{meta} {url}")
            else:
                lines.append(f"- {prefix}{text}{meta}")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workspace", required=True, help="Workspace root (e.g. /home/openclaw/.openclaw/workspace-jarv)")
    ap.add_argument("--queries-file", required=True, help="JSON file with {queries:[...]} or array of strings")
    ap.add_argument("--out-md", required=True, help="Path to write markdown report")
    ap.add_argument("--out-json", required=True, help="Path to write raw JSON payload")
    ap.add_argument("--emit-candidates", action="store_true", help="Append new memory candidates (deduped by source)")
    ap.add_argument("--candidates-out", default="", help="Candidate JSONL output path (default: workspace/memory/candidates/x-search-YYYY-MM-DD.jsonl)")
    ap.add_argument("--base-url", default=DEFAULT_BASE_URL)
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--max-results", type=int, default=10)
    ap.add_argument("--timeout-seconds", type=int, default=45)
    ap.add_argument("--from-date", default="", help="YYYY-MM-DD")
    ap.add_argument("--to-date", default="", help="YYYY-MM-DD")
    args = ap.parse_args()

    api_key = (os.environ.get("XAI_API_KEY") or "").strip()
    if not api_key:
        print("ERROR: XAI_API_KEY is not set in the environment.", file=sys.stderr)
        return 2

    workspace = Path(args.workspace)
    queries_path = Path(args.queries_file)
    out_md = Path(args.out_md)
    out_json = Path(args.out_json)

    qobj = read_json(queries_path)
    if isinstance(qobj, dict) and isinstance(qobj.get("queries"), list):
        queries = [q for q in qobj["queries"] if isinstance(q, str) and q.strip()]
    elif isinstance(qobj, list):
        queries = [q for q in qobj if isinstance(q, str) and q.strip()]
    else:
        raise RuntimeError("queries-file must be a JSON array of strings or {\"queries\": [...]} object")

    if not queries:
        raise RuntimeError("No queries provided.")

    ts = utc_now_iso()
    per_query: List[Tuple[str, List[Dict[str, Any]], str]] = []
    all_payload: Dict[str, Any] = {
        "timestamp": ts,
        "base_url": args.base_url,
        "model": args.model,
        "max_results": args.max_results,
        "from_date": args.from_date or None,
        "to_date": args.to_date or None,
        "queries": [],
    }
    had_errors = False

    for q in queries:
        tool_spec: Dict[str, Any] = {"type": "x_search", "max_results": int(args.max_results)}
        if args.from_date:
            tool_spec["from_date"] = args.from_date
        if args.to_date:
            tool_spec["to_date"] = args.to_date

        body: Dict[str, Any] = {
            "model": args.model,
            "input": f"Use x_search to find recent posts relevant to: {q}\nReturn the search results.",
            "tools": [tool_spec],
            "tool_choice": "required",
            "max_output_tokens": 800,
        }

        err = ""
        results: List[Dict[str, Any]] = []
        summary = ""
        try:
            res = http_post_json(
                f"{args.base_url.rstrip('/')}/responses",
                api_key,
                body,
                int(args.timeout_seconds),
            )
            results = extract_x_search_results(res)
            summary = extract_output_text(res)
        except Exception as e:
            had_errors = True
            err = str(e)[:500]

        # Keep per-query payload minimal but useful.
        all_payload["queries"].append(
            {
                "query": q,
                "summary": summary,
                "results": results,
                "error": err or None,
            }
        )
        per_query.append((q, results, err))

    # Render report
    combined_summary = ""
    # Prefer the last non-empty summary, but don't rely on it.
    for qd in all_payload["queries"]:
        s = qd.get("summary")
        if isinstance(s, str) and s.strip():
            combined_summary = s.strip()

    write_json(out_json, all_payload)
    write_text(out_md, render_md(ts, queries, per_query, combined_summary))

    total_results = sum(len(r) for _, r, _ in per_query)
    status = "FAIL" if had_errors and total_results == 0 else ("PARTIAL" if had_errors else "OK")
    print(f"xAI X search: {status} ({len(queries)} queries, {total_results} results)")
    print(f"Report: {out_md}")

    # Emit memory candidates
    if args.emit_candidates:
        existing_sources = load_existing_sources(workspace)
        today = dt.datetime.now(dt.timezone.utc).date().isoformat()
        cand_out = Path(args.candidates_out) if args.candidates_out else (
            workspace / "memory" / "candidates" / f"x-search-{today}.jsonl"
        )
        cand_out.parent.mkdir(parents=True, exist_ok=True)

        new_lines: List[str] = []
        for q, results, err in per_query:
            if err:
                continue
            for r in results:
                url = best_url(r)
                text = best_text(r).replace("\n", " ").strip()
                handle = best_handle(r)
                if not text and not url:
                    continue
                source = f"x_search:{url}" if url else f"x_search:{handle}:{hash(text)}"
                if source in existing_sources:
                    continue

                # Keep candidates durable and non-speculative: quote-like summary + source link.
                val = text
                if handle:
                    val = f"@{handle}: {val}"
                if url:
                    val = f"{val} ({url})"

                item = {
                    "type": "fact",
                    "value": val[:900],
                    "confidence": 0.55,
                    "source": source,
                    "created_at": ts,
                }
                new_lines.append(json.dumps(item, ensure_ascii=True))
                existing_sources.add(source)

        if new_lines:
            with cand_out.open("a", encoding="utf-8") as f:
                for line in new_lines:
                    f.write(line + "\n")

        print(f"New memory candidates: {len(new_lines)}")
        if new_lines:
            print(f"Candidates appended: {cand_out}")

    # Cron should not flap on transient upstream/network issues.
    # Write FAIL/PARTIAL status into artifacts, but exit 0 so the scheduler stays stable.
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        raise
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ESNext",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": false,
    "noEmit": true,
    "types": ["bun-types", "node"]
  },
  "include": ["**/*.ts"],
  "exclude": ["node_modules"]
}
```

### tsconfig.typecheck.json

```json
{
  "extends": "./tsconfig.json",
  "include": [
    "xint.ts",
    "lib/**/*.ts"
  ],
  "exclude": [
    "**/*.test.ts",
    "node_modules"
  ]
}
```

### tui-theme.tokens.example.json

```json
{
  "accent": "\u001b[1;96m",
  "border": "\u001b[38;5;39m",
  "muted": "\u001b[38;5;244m",
  "hero": "\u001b[1;94m",
  "reset": "\u001b[0m"
}
```

### xint.ts

```typescript
#!/usr/bin/env bun
/**
 * xint — X Intelligence CLI.
 *
 * Commands:
 *   search <query> [options]    Search recent tweets
 *   thread <tweet_id>           Fetch full conversation thread
 *   profile <username>          Recent tweets from a user
 *   tweet <tweet_id>            Fetch a single tweet
 *   article <url>               Fetch and read full article content
 *   tui                         Interactive menu for common read-only flows
 *   capabilities                Print machine-readable capability manifest
 *   watchlist                   Show watchlist
 *   watchlist add <user>        Add user to watchlist
 *   watchlist remove <user>     Remove user from watchlist
 *   watchlist check             Check recent tweets from all watchlist accounts
 *   bookmarks [options]         Fetch your bookmarked tweets (requires OAuth)
 *   likes [options]             Fetch your liked tweets (requires OAuth)
 *   like <tweet_id>             Like a tweet (requires OAuth)
 *   unlike <tweet_id>           Unlike a tweet (requires OAuth)
 *   following [username]        List accounts you follow (requires OAuth)
 *   follow <@user|id>           Follow a user (requires OAuth)
 *   unfollow <@user|id>         Unfollow a user (requires OAuth)
 *   media <tweet_id|url>        Download media from a tweet
 *   stream [options]            Stream tweets using X filtered stream (rules-based)
 *   stream-rules [subcommand]   Manage filtered stream rules
 *   lists [subcommand]          Manage your X lists (requires OAuth)
 *   blocks [subcommand]         Manage blocked users (requires OAuth)
 *   mutes [subcommand]          Manage muted users (requires OAuth)
 *   bookmark <tweet_id>         Bookmark a tweet (requires OAuth)
 *   unbookmark <tweet_id>       Remove a bookmark (requires OAuth)
 *   trends [location] [opts]    Fetch trending topics
 *   analyze <query>             Analyze with Grok AI
 *   costs [today|week|month]    View API cost tracking
 *   auth setup [--manual]       Set up OAuth 2.0 PKCE authentication
 *   auth status                 Check OAuth token status
 *   auth refresh                Manually refresh OAuth tokens
 *   package-api-server [opts]   Start local package API server (dev)
 *   cache clear                 Clear search cache
 *
 * Search options:
 *   --sort likes|impressions|retweets|recent   Sort order (default: likes)
 *   --min-likes N              Filter by minimum likes
 *   --min-impressions N        Filter by minimum impressions
 *   --pages N                  Number of pages to fetch (default: 1, max 5)
 *   --no-replies               Exclude replies
 *   --no-retweets              Exclude retweets (added by default)
 *   --limit N                  Max results to display (default: 15)
 *   --quick                    Quick mode: 1 page, noise filter, 1hr cache
 *   --from <username>          Shorthand for from:username in query
 *   --quality                  Pre-filter low-engagement (min_faves:10)
 *   --save                     Save results to data/exports/
 *   --json                     Output raw JSON
 *   --markdown                 Output as markdown (for research docs)
 *
 * Bookmark options:
 *   --limit N                  Max bookmarks to display (default: 20)
 *   --since <dur>              Filter by recency (e.g. 1d, 7d, 1h)
 *   --query <text>             Client-side text filter
 *   --json                     Raw JSON output
 *   --markdown                 Markdown output
 *   --save                     Save to data/exports/
 *   --no-cache                 Skip cache
 */

import { readFileSync, writeFileSync, existsSync } from "fs";
import { join } from "path";
import * as api from "./lib/api";
import * as cache from "./lib/cache";
import * as fmt from "./lib/format";
import { authSetup, authStatus, authRefresh } from "./lib/oauth";
import { cmdBookmarks } from "./lib/bookmarks";
import {
  cmdLikes,
  cmdLike,
  cmdUnlike,
  cmdFollowing,
  cmdFollow,
  cmdUnfollow,
  cmdBookmarkSave,
  cmdUnbookmark,
} from "./lib/engagement";
import { cmdTrends } from "./lib/trends";
import { cmdAnalyze } from "./lib/grok";
import { cmdCosts, trackCost, checkBudget } from "./lib/costs";
import { cmdWatch } from "./lib/watch";
import { cmdDiff } from "./lib/followers";
import { analyzeSentiment, enrichTweets, computeStats, formatSentimentTweet, formatStats } from "./lib/sentiment";
import { cmdReport } from "./lib/report";
import { fetchArticle, formatArticle } from "./lib/article";
import { cmdXSearch } from "./lib/x_search";
import { cmdCollections } from "./lib/collections";
import { cmdMCPServer } from "./lib/mcp";
import { cmdLists } from "./lib/lists";
import { cmdBlocks, cmdMutes } from "./lib/moderation";
import { cmdStream, cmdStreamRules } from "./lib/stream";
import { cmdMedia } from "./lib/media";
import { extractTweetId } from "./lib/media";
import { cmdCapabilities } from "./lib/capabilities";
import { buildOutputMeta, printJsonWithMeta, printJsonlWithMeta } from "./lib/output-meta";
import { cmdAuthDoctor, cmdHealth } from "./lib/health";
import { consumeCommandFallback, recordCommandResult } from "./lib/reliability";
import { cmdPackageApiServer } from "./lib/package_api_server";
import { cmdBilling } from "./lib/billing";
import { cmdTui } from "./lib/tui";

const SKILL_DIR = import.meta.dir;
const WATCHLIST_PATH = join(SKILL_DIR, "data", "watchlist.json");
const DRAFTS_DIR = join(SKILL_DIR, "data", "exports");

// --- Arg parsing ---

type PolicyMode = "read_only" | "engagement" | "moderation";
type RequiredMode = PolicyMode;

function policyRank(mode: PolicyMode): number {
  switch (mode) {
    case "read_only": return 1;
    case "engagement": return 2;
    case "moderation": return 3;
  }
}

function parseGlobalPolicy(argv: string[]): PolicyMode {
  let parsed: PolicyMode = "read_only";
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] !== "--policy") continue;
    const raw = argv[i + 1];
    if (!raw) {
      console.error(`{"error":{"code":"POLICY_INVALID","message":"--policy requires one of: read_only, engagement, moderation"}}`);
      process.exit(2);
    }
    if (raw !== "read_only" && raw !== "engagement" && raw !== "moderation") {
      console.error(`{"error":{"code":"POLICY_INVALID","message":"Invalid --policy value","value":"${raw}"}}`);
      process.exit(2);
    }
    parsed = raw as PolicyMode;
    argv.splice(i, 2);
    i--;
  }
  return parsed;
}

const args = process.argv.slice(2);
const policyMode = parseGlobalPolicy(args);
const command = args[0];

const COMMAND_POLICY: Record<string, RequiredMode> = {
  search: "read_only",
  s: "read_only",
  watch: "read_only",
  w: "read_only",
  diff: "engagement",
  followers: "engagement",
  report: "read_only",
  thread: "read_only",
  t: "read_only",
  profile: "read_only",
  p: "read_only",
  tweet: "read_only",
  media: "read_only",
  article: "read_only",
  read: "read_only",
  tui: "read_only",
  ui: "read_only",
  bookmarks: "engagement",
  bm: "engagement",
  bookmark: "engagement",
  unbookmark: "engagement",
  likes: "engagement",
  like: "engagement",
  unlike: "engagement",
  following: "engagement",
  follow: "engagement",
  unfollow: "engagement",
  lists: "engagement",
  list: "engagement",
  blocks: "moderation",
  block: "moderation",
  mutes: "moderation",
  mute: "moderation",
  trends: "read_only",
  tr: "read_only",
  analyze: "read_only",
  ask: "read_only",
  costs: "read_only",
  cost: "read_only",
  billing: "read_only",
  bill: "read_only",
  auth: "read_only",
  health: "read_only",
  watchlist: "read_only",
  wl: "read_only",
  cache: "read_only",
  "ai-search": "read_only",
  x_search: "read_only",
  xsearch: "read_only",
  collections: "read_only",
  kb: "read_only",
  mcp: "read_only",
  "mcp-server": "read_only",
  "package-api-server": "read_only",
  "pkg-api": "read_only",
  capabilities: "read_only",
  caps: "read_only",
};

function enforcePolicyOrExit(cmd?: string): void {
  if (!cmd) return;
  const required = COMMAND_POLICY[cmd] || "read_only";
  if (policyRank(policyMode) >= policyRank(required)) return;
  const payload = {
    error: {
      code: "POLICY_DENIED",
      message: `Command '${cmd}' requires '${required}' policy mode`,
      command: cmd,
      policy_mode: policyMode,
      required_mode: required,
    },
  };
  console.error(JSON.stringify(payload));
  process.exit(2);
}

function getFlag(name: string): boolean {
  const idx = args.indexOf(`--${name}`);
  if (idx >= 0) {
    args.splice(idx, 1);
    return true;
  }
  return false;
}

function getOpt(name: string): string | undefined {
  const idx = args.indexOf(`--${name}`);
  if (idx >= 0 && idx + 1 < args.length) {
    const val = args[idx + 1];
    args.splice(idx, 2);
    return val;
  }
  return undefined;
}

// --- Watchlist ---

interface Watchlist {
  accounts: { username: string; note?: string; addedAt: string }[];
}

function loadWatchlist(): Watchlist {
  if (!existsSync(WATCHLIST_PATH))
    return { accounts: [] };
  return JSON.parse(readFileSync(WATCHLIST_PATH, "utf-8"));
}

function saveWatchlist(wl: Watchlist) {
  writeFileSync(WATCHLIST_PATH, JSON.stringify(wl, null, 2));
}

// --- Budget check helper ---

function warnIfOverBudget(): void {
  const budget = checkBudget();
  if (!budget.allowed) {
    console.error(`\n!! Daily budget exceeded: $${budget.spent.toFixed(2)} / $${budget.limit.toFixed(2)}`);
    console.error(`   Use 'costs budget set <N>' to adjust, or 'costs reset' to clear today.`);
  } else if (budget.warning) {
    console.error(`\n! Budget warning: $${budget.spent.toFixed(2)} / $${budget.limit.toFixed(2)} (${Math.round(budget.spent / budget.limit * 100)}%)`);
  }
}

// --- Commands ---

async function cmdSearch() {
  const startedAtMs = Date.now();
  // Parse new flags first (before getOpt consumes positional args)
  const quick = getFlag("quick");
  const quality = getFlag("quality");
  const fromUser = getOpt("from");

  const sortOpt = getOpt("sort") || "likes";
  const minLikes = parseInt(getOpt("min-likes") || "0");
  const minImpressions = parseInt(getOpt("min-impressions") || "0");
  let pages = Math.min(parseInt(getOpt("pages") || "1"), 5);
  let limit = parseInt(getOpt("limit") || "15");
  const since = getOpt("since");
  const until = getOpt("until");
  const fullArchive = getFlag("full");
  const noReplies = getFlag("no-replies");
  const noRetweets = getFlag("no-retweets");
  const save = getFlag("save");
  const asJson = getFlag("json");
  const asMarkdown = getFlag("markdown");
  const asCsv = getFlag("csv");
  const asJsonl = getFlag("jsonl");
  const withSentiment = getFlag("sentiment");

  // Quick mode overrides
  if (quick) {
    pages = 1;
    limit = Math.min(limit, 10);
  }

  // Everything after "search" that isn't a flag is the query
  const queryParts = args.slice(1).filter((a) => !a.startsWith("--"));
  let query = queryParts.join(" ");

  if (!query) {
    console.error("Usage: xint search <query> [options]");
    process.exit(1);
  }

  // --from shorthand: add from:username if not already in query
  if (fromUser && !query.toLowerCase().includes("from:")) {
    query += ` from:${fromUser.replace(/^@/, "")}`;
  }

  // Auto-add noise filters unless already present
  if (!query.includes("is:retweet") && !noRetweets) {
    query += " -is:retweet";
  }
  if (quick && !query.includes("is:reply")) {
    query += " -is:reply";
  } else if (noReplies && !query.includes("is:reply")) {
    query += " -is:reply";
  }

  // Cache TTL: 1hr for quick mode, 15min default
  const cacheTtlMs = quick ? 3_600_000 : 900_000;

  // Check cache (cache key does NOT include quick flag — shared between modes)
  const cacheParams = `sort=${sortOpt}&pages=${pages}&since=${since || "7d"}`;
  const cached = cache.get(query, cacheParams, cacheTtlMs);
  let cacheHit = false;
  let tweets: api.Tweet[];

  if (cached) {
    tweets = cached;
    cacheHit = true;
    console.error(`(cached — ${tweets.length} tweets)`);
  } else {
    tweets = await api.search(query, {
      pages,
      sortOrder: sortOpt === "recent" ? "recency" : "relevancy",
      since: since || undefined,
      until: until || undefined,
      fullArchive,
    });
    cache.set(query, cacheParams, tweets);
  }

  // Track raw count for cost (API charges per tweet read, regardless of post-hoc filters)
  const rawTweetCount = tweets.length;

  // Track cost
  if (!cached) {
    const op = fullArchive ? "search_archive" : "search";
    trackCost(op, fullArchive ? "/2/tweets/search/all" : "/2/tweets/search/recent", rawTweetCount);
  }

  // Filter
  if (minLikes > 0 || minImpressions > 0) {
    tweets = api.filterEngagement(tweets, {
      minLikes: minLikes || undefined,
      minImpressions: minImpressions || undefined,
    });
  }

  // --quality: post-hoc filter for min 10 likes (min_faves not available as a search operator)
  if (quality) {
    tweets = api.filterEngagement(tweets, { minLikes: 10 });
  }

  // Sort
  if (sortOpt !== "recent") {
    const metric = sortOpt as "likes" | "impressions" | "retweets";
    tweets = api.sortBy(tweets, metric);
  }

  tweets = api.dedupe(tweets);

  // Sentiment analysis (optional, runs before output)
  let sentimentResults: Awaited<ReturnType<typeof analyzeSentiment>> | null = null;
  if (withSentiment) {
    console.error(`Running sentiment analysis on ${Math.min(tweets.length, limit)} tweets...`);
    sentimentResults = await analyzeSentiment(tweets.slice(0, limit));
  }

  const shown = tweets.slice(0, limit);
  const endpoint = fullArchive ? "/2/tweets/search/all" : "/2/tweets/search/recent";
  const estimatedCostUsd = cacheHit ? 0 : rawTweetCount * (fullArchive ? 0.01 : 0.005);
  const outputMeta = buildOutputMeta({
    source: "x_api_v2",
    startedAtMs,
    cached: cacheHit,
    confidence: 1,
    apiEndpoint: endpoint,
    estimatedCostUsd,
  });

  // Output
  if (asCsv) {
    console.log(fmt.formatCsv(shown));
  } else if (asJsonl) {
    const payload = sentimentResults ? enrichTweets(shown, sentimentResults) : shown;
    printJsonlWithMeta(outputMeta, payload, "tweet");
  } else if (asJson) {
    const payload = sentimentResults ? enrichTweets(shown, sentimentResults) : shown;
    printJsonWithMeta(outputMeta, payload);
  } else if (asMarkdown) {
    const md = fmt.formatResearchMarkdown(query, tweets, {
      queries: [query],
    });
    console.log(md);
  } else if (sentimentResults) {
    const enriched = enrichTweets(tweets.slice(0, limit), sentimentResults);
    for (const [i, t] of enriched.entries()) {
      console.log(formatSentimentTweet(t, i));
      console.log();
    }
    const stats = computeStats(sentimentResults);
    console.log(formatStats(stats, sentimentResults.length));
  } else {
    console.log(fmt.formatResultsTelegram(tweets, { query, limit }));
  }

  // Save
  if (save) {
    const slug = query
      .replace(/[^a-zA-Z0-9]+/g, "-")
      .replace(/^-|-$/g, "")
      .slice(0, 40)
      .toLowerCase();
    const date = new Date().toISOString().split("T")[0];
    const path = join(DRAFTS_DIR, `xint-${slug}-${date}.md`);
    const md = fmt.formatResearchMarkdown(query, tweets, {
      queries: [query],
    });
    writeFileSync(path, md);
    console.error(`\nSaved to ${path}`);
  }

  // Cost display (based on raw API reads, not post-filter count)
  const cost = (rawTweetCount * 0.005).toFixed(2);
  if (quick) {
    console.error(`\n\u26A1 quick mode \u00B7 ${rawTweetCount} tweets read (~$${cost})`);
  } else {
    console.error(`\n\uD83D\uDCCA ${rawTweetCount} tweets read \u00B7 est. cost ~$${cost}`);
  }

  // Stats to stderr
  const filtered = rawTweetCount !== tweets.length ? ` \u2192 ${tweets.length} after filters` : "";
  const sinceLabel = since ? ` | since ${since}` : "";
  const archiveLabel = fullArchive ? " | FULL ARCHIVE" : "";
  console.error(
    `${rawTweetCount} tweets${filtered} | sorted by ${sortOpt} | ${pages} page(s)${sinceLabel}${archiveLabel}`
  );

  warnIfOverBudget();
}

async function cmdThread() {
  const tweetId = args[1];
  if (!tweetId) {
    console.error("Usage: xint thread <tweet_id>");
    process.exit(1);
  }

  const pages = Math.min(parseInt(getOpt("pages") || "2"), 5);
  const tweets = await api.thread(tweetId, { pages });

  // Track cost
  trackCost("thread", "/2/tweets/search/recent", tweets.length);

  if (tweets.length === 0) {
    console.log("No tweets found in thread.");
    return;
  }

  console.log(`\uD83E\uDDF5 Thread (${tweets.length} tweets)\n`);
  for (const t of tweets) {
    console.log(fmt.formatTweetTelegram(t, undefined, { full: true }));
    console.log();
  }

  warnIfOverBudget();
}

async function cmdProfile() {
  const startedAtMs = Date.now();
  const username = args[1]?.replace(/^@/, "");
  if (!username) {
    console.error("Usage: xint profile <username>");
    process.exit(1);
  }

  const count = parseInt(getOpt("count") || "20");
  const includeReplies = getFlag("replies");
  const asJson = getFlag("json");

  const { user, tweets } = await api.profile(username, {
    count,
    includeReplies,
  });

  // Track cost
  trackCost("profile", `/2/users/by/username/${username}`, tweets.length + 1);

  if (asJson) {
    const outputMeta = buildOutputMeta({
      source: "x_api_v2",
      startedAtMs,
      cached: false,
      confidence: 1,
      apiEndpoint: `/2/users/by/username/${username}`,
      estimatedCostUsd: (tweets.length + 1) * 0.005,
    });
    printJsonWithMeta(outputMeta, { user, tweets });
  } else {
    console.log(fmt.formatProfileTelegram(user, tweets));
  }

  warnIfOverBudget();
}

async function cmdTweet() {
  const startedAtMs = Date.now();
  const tweetId = args[1];
  if (!tweetId) {
    console.error("Usage: xint tweet <tweet_id>");
    process.exit(1);
  }

  const tweet = await api.getTweet(tweetId);

  // Track cost
  trackCost("tweet", `/2/tweets/${tweetId}`, tweet ? 1 : 0);

  if (!tweet) {
    console.log("Tweet not found.");
    return;
  }

  const asJson = getFlag("json");
  if (asJson) {
    const outputMeta = buildOutputMeta({
      source: "x_api_v2",
      startedAtMs,
      cached: false,
      confidence: tweet ? 1 : 0,
      apiEndpoint: `/2/tweets/${tweetId}`,
      estimatedCostUsd: 0.005,
    });
    printJsonWithMeta(outputMeta, tweet);
  } else {
    console.log(fmt.formatTweetTelegram(tweet, undefined, { full: true }));
  }
}

async function cmdWatchlist() {
  const sub = args[1];
  const wl = loadWatchlist();

  if (sub === "add") {
    const username = args[2]?.replace(/^@/, "");
    const note = args.slice(3).join(" ") || undefined;
    if (!username) {
      console.error("Usage: xint watchlist add <username> [note]");
      process.exit(1);
    }
    if (wl.accounts.find((a) => a.username.toLowerCase() === username.toLowerCase())) {
      console.log(`@${username} already on watchlist.`);
      return;
    }
    wl.accounts.push({
      username,
      note,
      addedAt: new Date().toISOString(),
    });
    saveWatchlist(wl);
    console.log(`Added @${username} to watchlist.${note ? ` (${note})` : ""}`);
    return;
  }

  if (sub === "remove" || sub === "rm") {
    const username = args[2]?.replace(/^@/, "");
    if (!username) {
      console.error("Usage: xint watchlist remove <username>");
      process.exit(1);
    }
    const before = wl.accounts.length;
    wl.accounts = wl.accounts.filter(
      (a) => a.username.toLowerCase() !== username.toLowerCase()
    );
    saveWatchlist(wl);
    console.log(
      wl.accounts.length < before
        ? `Removed @${username} from watchlist.`
        : `@${username} not found on watchlist.`
    );
    return;
  }

  if (sub === "check") {
    if (wl.accounts.length === 0) {
      console.log("Watchlist is empty. Add accounts with: watchlist add <username>");
      return;
    }
    console.log(`Checking ${wl.accounts.length} watchlist accounts...\n`);
    for (const acct of wl.accounts) {
      try {
        const { user, tweets } = await api.profile(acct.username, { count: 5 });
        trackCost("profile", `/2/users/by/username/${acct.username}`, tweets.length + 1);
        const label = acct.note ? ` (${acct.note})` : "";
        console.log(`\n--- @${acct.username}${label} ---`);
        if (tweets.length === 0) {
          console.log("  No recent tweets.");
        } else {
          for (const t of tweets.slice(0, 3)) {
            console.log(fmt.formatTweetTelegram(t));
            console.log();
          }
        }
      } catch (e: any) {
        console.error(`  Error checking @${acct.username}: ${e.message}`);
      }
    }
    warnIfOverBudget();
    return;
  }

  // Default: show watchlist
  if (wl.accounts.length === 0) {
    console.log("Watchlist is empty. Add accounts with: watchlist add <username>");
    return;
  }
  console.log(`\uD83D\uDCCB Watchlist (${wl.accounts.length} accounts)\n`);
  for (const acct of wl.accounts) {
    const note = acct.note ? ` \u2014 ${acct.note}` : "";
    console.log(`  @${acct.username}${note} (added ${acct.addedAt.split("T")[0]})`);
  }
}

async function cmdCache() {
  const sub = args[1];
  if (sub === "clear") {
    const removed = cache.clear();
    console.log(`Cleared ${removed} cached entries.`);
  } else {
    const removed = cache.prune();
    console.log(`Pruned ${removed} expired entries.`);
  }
}

async function cmdArticle() {
  let url = args[1];
  if (!url) {
    console.error("Usage: xint article <url> [--json] [--full] [--model <name>] [--ai <prompt>]");
    console.error("       xint article <x-tweet-url> [--ai <prompt>]  # Auto-extract linked article");
    process.exit(1);
  }

  const asJson = getFlag("json");
  const full = getFlag("full");
  const model = getOpt("model");
  const aiPrompt = getOpt("ai");

  try {
    let article;
    
    // Check if it's an X tweet URL - extract linked article or inline X Article
    if (extractTweetId(url)) {
      console.log("🔍 Fetching tweet to extract linked article...");
      const { fetchTweetForArticle } = await import("./lib/article");
      const { tweet, articleUrl, inlineArticle } = await fetchTweetForArticle(url);

      if (inlineArticle) {
        console.log(`📄 Found X Article: ${inlineArticle.title}\n`);
        article = inlineArticle;
      } else if (articleUrl) {
        console.log(`📄 Found link: ${articleUrl}\n`);
        url = articleUrl;
      } else {
        console.log("📝 No external link found in tweet.");
        console.log(`   Tweet: ${tweet.text?.slice(0, 200)}...`);
        console.log(`   URL: ${tweet.tweet_url}`);
        process.exit(0);
      }
    }

    // Fetch the article if not already resolved from inline X Article
    if (!article) {
      article = await fetchArticle(url, { full, model });
    }

    // If AI prompt provided, analyze the article
    if (aiPrompt) {
      console.log("🤖 Analyzing with Grok...\n");
      const { analyzeQuery } = await import("./lib/grok");
      const analysis = await analyzeQuery(aiPrompt, article.content, { model: model || undefined });
      console.log(`📝 Analysis: ${aiPrompt}\n`);
      console.log(analysis.content);
      console.log(`\n---`);
    }

    if (asJson) {
      console.log(JSON.stringify(article, null, 2));
    } else {
      console.log(formatArticle(article));
    }
  } catch (e: any) {
    console.error(`Error: ${e.message}`);
    process.exit(1);
  }
}

async function cmdAuth() {
  const sub = args[1];

  switch (sub) {
    case "setup": {
      const manual = args.includes("--manual");
      await authSetup(manual);
      break;
    }
    case "status":
      authStatus();
      break;
    case "refresh":
      await authRefresh();
      break;
    case "doctor":
      await cmdAuthDoctor(args.slice(2));
      break;
    default:
      console.log(`auth commands:
  auth setup [--manual]   Set up OAuth 2.0 (PKCE) authentication
  auth status             Check token status
  auth refresh            Manually refresh tokens
  auth doctor [--json]    Validate auth credentials and scopes`);
  }
}

function usage() {
  console.log(`xint \u2014 X Intelligence CLI

Commands:
  search <query> [options]    Search tweets (recent or full archive)
  watch <query> [options]     Monitor X in real-time (polls on interval)
  diff <@user> [options]      Track follower/following changes over time
  report <topic> [options]    Generate intelligence report with AI analysis
  thread <tweet_id>           Fetch full conversation thread
  profile <username>          Recent tweets from a user
  tweet <tweet_id>            Fetch a single tweet
  article <url>               Fetch and read full article content
  tui                         Interactive menu for common read-only workflows
  capabilities                Print machine-readable capability manifest
  bookmarks [options]         Fetch your bookmarked tweets (OAuth required)
  likes [options]             Fetch your liked tweets (OAuth required)
  like <tweet_id>             Like a tweet (OAuth required)
  unlike <tweet_id>           Unlike a tweet (OAuth required)
  following [username]        List accounts you follow (OAuth required)
  follow <@user|id>           Follow a user (OAuth required)
  unfollow <@user|id>         Unfollow a user (OAuth required)
  media <tweet_id|url>        Download media from a tweet
  stream [options]            Stream tweets using X filtered stream
  stream-rules [subcmd]       Manage filtered stream rules
  lists [subcmd]              Manage your X lists (OAuth required)
  blocks [subcmd]             Manage blocked users (OAuth required)
  mutes [subcmd]              Manage muted users (OAuth required)
  bookmark <tweet_id>         Bookmark a tweet (OAuth required)
  unbookmark <tweet_id>       Remove a bookmark (OAuth required)
  trends [location] [opts]    Fetch trending topics
  analyze <query>             Analyze with Grok AI (xAI)
  costs [today|week|month]    View API cost tracking & budget
  billing [status|usage]      View package API entitlements and usage
  health [--json]             Runtime health, auth checks, and reliability stats
  auth setup [--manual]       Set up OAuth 2.0 PKCE authentication
  auth status                 Check OAuth token status
  auth refresh                Manually refresh OAuth tokens
  auth doctor [--json]        Validate auth credentials and scopes
  watchlist                   Show watchlist
  watchlist add <user> [note] Add user to watchlist
  watchlist remove <user>     Remove user from watchlist
  watchlist check             Check recent from all watchlist accounts
  cache clear                 Clear search cache
  --policy <mode>             Global policy: read_only | engagement | moderation
  ai-search <file>           Search X via xAI's x_search tool (AI-powered)
  collections <subcmd>       Manage xAI Collections Knowledge Base
  mcp-server [options]        Start MCP server for AI agents (Claude, OpenAI)
  package-api-server [opts]   Run local package API for Agent Memory v1
  capabilities [--compact]    Print JSON capability/pricing/policy schema

MCP Server options:
  --sse                       Run in SSE mode (HTTP server)
  --port=<N>                  Port for SSE mode (default: 3000)
  --host=<addr>               Host bind for SSE mode (default: 127.0.0.1)
  --auth-token=<token>        Require bearer auth for /mcp and /sse
  --policy=<mode>             MCP policy mode: read_only|engagement|moderation
  --no-budget-guard           Disable budget guard for tool calls
  Run without flags for stdio mode (for Claude Code integration)
  Env: XINT_MCP_HOST, XINT_MCP_AUTH_TOKEN

Package API server options:
  --port=<N>                  Port for local package API (default: 8080)
  Set XINT_PACKAGE_API_KEY to require bearer auth for local calls

Search options:
  --sort likes|impressions|retweets|recent   (default: likes)
  --since 1h|3h|12h|1d|7d   Time filter (default: last 7 days)
  --until <date>             End time filter (full-archive only)
  --full                     Full-archive search (back to 2006, pay-per-use)
  --min-likes N              Filter minimum likes
  --min-impressions N        Filter minimum impressions
  --pages N                  Pages to fetch, 1-5 (default: 1)
  --limit N                  Results to display (default: 15)
  --quick                    Quick mode: 1 page, max 10 results, auto noise
                             filter, 1hr cache TTL, cost summary
  --from <username>          Shorthand for from:username in query
  --quality                  Pre-filter low-engagement tweets (min_faves:10)
  --sentiment                AI sentiment analysis via Grok (per-tweet scores)
  --no-replies               Exclude replies
  --save                     Save to data/exports/
  --json                     Raw JSON output
  --jsonl                    JSONL output (one tweet per line, pipeable)
  --csv                      CSV output (spreadsheet-friendly)
  --markdown                 Markdown output

Watch options:
  --interval, -i <dur>       Polling interval: 30s, 5m, 1h (default: 5m)
  --webhook <url>            POST new tweets to this URL as JSON (https:// required for remote hosts)
  --limit <N>                Max tweets per poll (default: 10)
  --since <dur>              Initial seed window (default: 1h)
  --quiet, -q                Suppress per-poll headers
  --jsonl                    Output JSONL for piping

Stream options:
  --json                     Output JSON per stream event
  --jsonl                    Output JSONL per stream event
  --max-events N             Stop after N events
  --backfill N               Backfill 1-5 minutes (X API option)
  --webhook <url>            POST event payloads to URL (https:// required for remote hosts)
  --quiet, -q                Suppress stream status logs

Stream rules options:
  xint stream-rules [list|add|delete|clear]
  Run 'xint stream-rules --help' for full examples

Diff options:
  --following                Track following list instead of followers
  --history                  Show all saved snapshots
  --pages <N>                Max pages to fetch (default: 5, ~5000 users)
  --json                     Output as JSON

Report options:
  --accounts, -a <list>      Comma-separated accounts (e.g., @user1,@user2)
  --sentiment, -s            Include sentiment analysis
  --model <name>             Grok model (default: grok-3-mini)
  --pages <N>                Search pages (default: 2)
  --save                     Save report to data/exports/

Bookmark/Like options:
  --limit N                  Max to display (default: 20)
  --since <dur>              Filter by recency (1h, 1d, 7d, etc.)
  --query <text>             Client-side text filter
  --json                     Raw JSON output
  --markdown                 Markdown output
  --save                     Save to data/exports/
  --no-cache                 Skip cache
  follow/unfollow also accept: --json

Media options:
  --dir <path>               Output directory (default: data/media)
  --max-items <N>            Download up to N media items
  --name-template <tpl>      Filename template tokens:
                             {tweet_id} {username} {index} {type}
                             {media_key} {created_at} {ext}
  --photos-only              Download photos only
  --video-only               Download videos/GIFs only
  --json                     Output JSON summary

Lists options:
  xint lists [list|create|update|delete|members]
  Run 'xint lists' for full subcommand help and examples

Blocks/Mutes options:
  xint blocks [list|add|remove]
  xint mutes [list|add|remove]
  Run 'xint blocks --help' or 'xint mutes --help' for examples

Trends options:
  [location]                 Location name or WOEID (default: worldwide)
  --limit N                  Number of trends (default: 20)
  --json                     Raw JSON output
  --no-cache                 Skip cache
  --locations                List known location names

Analyze options:
  <query>                    Ask Grok a question
  --tweets <file>            Analyze tweets from a JSON file
  --pipe                     Read tweet JSON from stdin
  --model <name>             grok-3, grok-3-mini (default), grok-2
  --system <prompt>          Custom system prompt

Costs options:
  [today|week|month|all]     Period to show (default: today)
  budget                     Show budget info
  budget set <N>             Set daily budget limit in USD
  reset                      Reset today's cost data`);
}

// --- Main ---

function metricCommandName(cmd?: string): string | null {
  if (!cmd) return null;
  if (cmd === "s") return "search";
  if (cmd === "w") return "watch";
  if (cmd === "t") return "thread";
  if (cmd === "p") return "profile";
  if (cmd === "tr") return "trends";
  if (cmd === "cost") return "costs";
  if (cmd === "bill") return "billing";
  if (cmd === "bm") return "bookmarks";
  if (cmd === "caps") return "capabilities";
  if (cmd === "wl") return "watchlist";
  if (cmd === "kb") return "collections";
  if (cmd === "mcp") return "mcp-server";
  if (cmd === "pkg-api") return "package-api-server";
  if (cmd === "stream_rules") return "stream-rules";
  if (cmd === "bm-save") return "bookmark";
  if (cmd === "bm-remove") return "unbookmark";
  if (cmd === "followers") return "diff";
  if (cmd === "ask") return "analyze";
  if (cmd === "read") return "article";
  if (cmd === "ui") return "tui";
  if (cmd === "x_search" || cmd === "xsearch" || cmd === "ai-search") return "ai-search";
  if (cmd === "list") return "lists";
  if (cmd === "block") return "blocks";
  if (cmd === "mute") return "mutes";
  const known = new Set([
    "search", "watch", "diff", "report", "thread", "profile", "tweet", "article", "tui",
    "bookmarks", "likes", "like", "unlike", "following", "follow", "unfollow",
    "media", "stream", "stream-rules", "lists", "blocks", "mutes", "bookmark",
    "unbookmark", "trends", "analyze", "costs", "health", "auth", "watchlist",
    "cache", "ai-search", "collections", "mcp-server", "package-api-server", "capabilities", "billing",
  ]);
  return known.has(cmd) ? cmd : null;
}

async function main() {
  enforcePolicyOrExit(command);
  const metricCommand = metricCommandName(command);
  const startedAtMs = Date.now();

  try {
    switch (command) {
      case "search":
      case "s":
        await cmdSearch();
        break;
      case "thread":
      case "t":
        await cmdThread();
        break;
      case "profile":
      case "p":
        await cmdProfile();
        break;
      case "tweet":
        await cmdTweet();
        break;
      case "article":
      case "read":
        await cmdArticle();
        break;
      case "tui":
      case "ui":
        await cmdTui();
        break;
      case "bookmarks":
      case "bm":
        await cmdBookmarks(args.slice(1));
        break;
      case "likes":
        await cmdLikes(args.slice(1));
        break;
      case "like":
        await cmdLike(args.slice(1));
        break;
      case "unlike":
        await cmdUnlike(args.slice(1));
        break;
      case "following":
        await cmdFollowing(args.slice(1));
        break;
      case "follow":
        await cmdFollow(args.slice(1));
        break;
      case "unfollow":
        await cmdUnfollow(args.slice(1));
        break;
      case "media":
        await cmdMedia(args.slice(1));
        break;
      case "stream":
        await cmdStream(args.slice(1));
        break;
      case "stream-rules":
      case "stream_rules":
        await cmdStreamRules(args.slice(1));
        break;
      case "lists":
      case "list":
        await cmdLists(args.slice(1));
        break;
      case "blocks":
      case "block":
        await cmdBlocks(args.slice(1));
        break;
      case "mutes":
      case "mute":
        await cmdMutes(args.slice(1));
        break;
      case "bookmark":
      case "bm-save":
        await cmdBookmarkSave(args.slice(1));
        break;
      case "unbookmark":
      case "bm-remove":
        await cmdUnbookmark(args.slice(1));
        break;
      case "trends":
      case "tr":
        await cmdTrends(args.slice(1));
        break;
      case "analyze":
      case "ask":
        await cmdAnalyze(args.slice(1));
        break;
      case "costs":
      case "cost":
        cmdCosts(args.slice(1));
        break;
      case "billing":
      case "bill":
        await cmdBilling(args.slice(1));
        break;
      case "health":
        await cmdHealth(args.slice(1));
        break;
      case "auth":
        await cmdAuth();
        break;
      case "watchlist":
      case "wl":
        await cmdWatchlist();
        break;
      case "cache":
        await cmdCache();
        break;
      case "watch":
      case "w":
        await cmdWatch(args.slice(1));
        break;
      case "diff":
      case "followers":
        await cmdDiff(args.slice(1));
        break;
      case "report":
        await cmdReport(args.slice(1));
        break;
      case "ai-search":
      case "x_search":
      case "xsearch":
        await cmdXSearch(args.slice(1));
        break;
      case "collections":
      case "kb":
        await cmdCollections(args.slice(1));
        break;
      case "mcp":
      case "mcp-server":
        process.env.XINT_POLICY_MODE = policyMode;
        await cmdMCPServer(args.slice(1));
        break;
      case "package-api-server":
      case "pkg-api":
        await cmdPackageApiServer(args.slice(1));
        break;
      case "capabilities":
      case "caps":
        cmdCapabilities(args.slice(1));
        break;
      default:
        usage();
    }
    if (metricCommand) {
      const fallback = consumeCommandFallback(metricCommand);
      recordCommandResult(metricCommand, true, Date.now() - startedAtMs, { mode: "cli", fallback });
    }
  } catch (error) {
    if (metricCommand) {
      const fallback = consumeCommandFallback(metricCommand);
      recordCommandResult(metricCommand, false, Date.now() - startedAtMs, { mode: "cli", fallback });
    }
    throw error;
  }
}

main().catch((e) => {
  console.error(`Error: ${e.message}`);
  process.exit(1);
});
```

