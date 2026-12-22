---
name: tech-news-digest
description: Generate tech news digests with unified source model, quality scoring, and multi-format output. Five-layer data collection from RSS feeds, Twitter/X KOLs, GitHub releases, Reddit, and web search. Pipeline-based scripts with retry mechanisms and deduplication. Supports Discord, email, and markdown templates.
version: "3.6.2"
homepage: https://github.com/draco-agent/tech-news-digest
source: https://github.com/draco-agent/tech-news-digest
metadata:
  openclaw:
    requires:
      bins: ["python3"]
    optionalBins: ["mail", "msmtp", "gog", "gh", "openssl"]
env:
  - name: X_BEARER_TOKEN
    required: false
    description: Twitter/X API bearer token for KOL monitoring
  - name: BRAVE_API_KEY
    required: false
    description: Brave Search API key for web search layer
  - name: GITHUB_TOKEN
    required: false
    description: GitHub token for higher API rate limits (auto-generated from GitHub App if not set)
  - name: GH_APP_ID
    required: false
    description: GitHub App ID for automatic installation token generation
  - name: GH_APP_INSTALL_ID
    required: false
    description: GitHub App Installation ID for automatic token generation
  - name: GH_APP_KEY_FILE
    required: false
    description: Path to GitHub App private key PEM file
tools:
  - python3: Required. Runs data collection and merge scripts.
  - mail: Optional. msmtp-based mail command for email delivery (preferred).
  - gog: Optional. Gmail CLI for email delivery (fallback if mail not available).
files:
  read:
    - config/defaults/: Default source and topic configurations
    - references/: Prompt templates and output templates
    - scripts/: Python pipeline scripts
    - <workspace>/archive/tech-news-digest/: Previous digests for dedup
  write:
    - /tmp/td-*.json: Temporary pipeline intermediate outputs
    - /tmp/td-email.html: Temporary email HTML body
    - <workspace>/archive/tech-news-digest/: Saved digest archives
---

# Tech News Digest

Automated tech news digest system with unified data source model, quality scoring pipeline, and template-based output generation.

## Quick Start

1. **Configuration Setup**: Default configs are in `config/defaults/`. Copy to workspace for customization:
   ```bash
   mkdir -p workspace/config
   cp config/defaults/sources.json workspace/config/
   cp config/defaults/topics.json workspace/config/
   ```

2. **Environment Variables**: 
   - `X_BEARER_TOKEN` - Twitter API bearer token (optional)
   - `BRAVE_API_KEY` - Brave Search API key (optional)
   - `GITHUB_TOKEN` - GitHub personal access token (optional, improves rate limits)

3. **Generate Digest**:
   ```bash
   # Unified pipeline (recommended) — runs all 5 sources in parallel + merge
   python3 scripts/run-pipeline.py \
     --defaults config/defaults \
     --config workspace/config \
     --hours 48 --freshness pd \
     --archive-dir workspace/archive/tech-news-digest/ \
     --output /tmp/td-merged.json --verbose --force
   ```

4. **Use Templates**: Apply Discord, email, or markdown templates to merged output

## Configuration Files

### `sources.json` - Unified Data Sources
```json
{
  "sources": [
    {
      "id": "openai-rss",
      "type": "rss",
      "name": "OpenAI Blog",
      "url": "https://openai.com/blog/rss.xml",
      "enabled": true,
      "priority": true,
      "topics": ["llm", "ai-agent"],
      "note": "Official OpenAI updates"
    },
    {
      "id": "sama-twitter",
      "type": "twitter", 
      "name": "Sam Altman",
      "handle": "sama",
      "enabled": true,
      "priority": true,
      "topics": ["llm", "frontier-tech"],
      "note": "OpenAI CEO"
    }
  ]
}
```

### `topics.json` - Enhanced Topic Definitions
```json
{
  "topics": [
    {
      "id": "llm",
      "emoji": "🧠",
      "label": "LLM / Large Models",
      "description": "Large Language Models, foundation models, breakthroughs",
      "search": {
        "queries": ["LLM latest news", "large language model breakthroughs"],
        "must_include": ["LLM", "large language model", "foundation model"],
        "exclude": ["tutorial", "beginner guide"]
      },
      "display": {
        "max_items": 8,
        "style": "detailed"
      }
    }
  ]
}
```

## Scripts Pipeline

### `run-pipeline.py` - Unified Pipeline (Recommended)
```bash
python3 scripts/run-pipeline.py \
  --defaults config/defaults [--config CONFIG_DIR] \
  --hours 48 --freshness pd \
  --archive-dir workspace/archive/tech-news-digest/ \
  --output /tmp/td-merged.json --verbose --force
```
- **Features**: Runs all 5 fetch steps in parallel, then merges + deduplicates + scores
- **Output**: Final merged JSON ready for report generation (~30s total)
- **Metadata**: Saves per-step timing and counts to `*.meta.json`
- **GitHub Auth**: Auto-generates GitHub App token if `$GITHUB_TOKEN` not set
- **Fallback**: If this fails, run individual scripts below

### Individual Scripts (Fallback)

#### `fetch-rss.py` - RSS Feed Fetcher
```bash
python3 scripts/fetch-rss.py [--defaults DIR] [--config DIR] [--hours 48] [--output FILE] [--verbose]
```
- Parallel fetching (10 workers), retry with backoff, feedparser + regex fallback
- Timeout: 30s per feed, ETag/Last-Modified caching

#### `fetch-twitter.py` - Twitter/X KOL Monitor  
```bash
python3 scripts/fetch-twitter.py [--defaults DIR] [--config DIR] [--hours 48] [--output FILE]
```
- Requires `X_BEARER_TOKEN`, rate limit handling, engagement metrics

#### `fetch-web.py` - Web Search Engine
```bash
python3 scripts/fetch-web.py [--defaults DIR] [--config DIR] [--freshness pd] [--output FILE]
```
- Auto-detects Brave API rate limit: paid plans → parallel queries, free → sequential
- Without API: generates search interface for agents

#### `fetch-github.py` - GitHub Releases Monitor
```bash
python3 scripts/fetch-github.py [--defaults DIR] [--config DIR] [--hours 168] [--output FILE]
```
- Parallel fetching (10 workers), 30s timeout
- Auth priority: `$GITHUB_TOKEN` → GitHub App auto-generate → `gh` CLI → unauthenticated (60 req/hr)

#### `fetch-reddit.py` - Reddit Posts Fetcher
```bash
python3 scripts/fetch-reddit.py [--defaults DIR] [--config DIR] [--hours 48] [--output FILE]
```
- Parallel fetching (4 workers), public JSON API (no auth required)
- 13 subreddits with score filtering

#### `merge-sources.py` - Quality Scoring & Deduplication
```bash
python3 scripts/merge-sources.py --rss FILE --twitter FILE --web FILE --github FILE --reddit FILE
```
- Quality scoring, title similarity dedup (85%), previous digest penalty
- Output: topic-grouped articles sorted by score

#### `validate-config.py` - Configuration Validator
```bash
python3 scripts/validate-config.py [--defaults DIR] [--config DIR] [--verbose]
```
- JSON schema validation, topic reference checks, duplicate ID detection

## User Customization

### Workspace Configuration Override
Place custom configs in `workspace/config/` to override defaults:

- **Sources**: Append new sources, disable defaults with `"enabled": false`
- **Topics**: Override topic definitions, search queries, display settings
- **Merge Logic**: 
  - Sources with same `id` → user version takes precedence
  - Sources with new `id` → appended to defaults
  - Topics with same `id` → user version completely replaces default

### Example Workspace Override
```json
// workspace/config/sources.json
{
  "sources": [
    {
      "id": "simonwillison-rss",
      "enabled": false,
      "note": "Disabled: too noisy for my use case"
    },
    {
      "id": "my-custom-blog", 
      "type": "rss",
      "name": "My Custom Tech Blog",
      "url": "https://myblog.com/rss",
      "enabled": true,
      "priority": true,
      "topics": ["frontier-tech"]
    }
  ]
}
```

## Templates & Output

### Discord Template (`references/templates/discord.md`)
- Bullet list format with link suppression (`<link>`)
- Mobile-optimized, emoji headers
- 2000 character limit awareness

### Email Template (`references/templates/email.md`) 
- Rich metadata, technical stats, archive links
- Executive summary, top articles section
- HTML-compatible formatting

### Markdown Template (`references/templates/markdown.md`)
- GitHub-compatible tables and formatting
- Technical details section
- Expandable sections support

## Default Sources (133 total)

- **RSS Feeds (49)**: AI labs, tech blogs, crypto news, Chinese tech media
- **Twitter/X KOLs (49)**: AI researchers, crypto leaders, tech executives
- **GitHub Repos (22)**: Major open-source projects (LangChain, vLLM, DeepSeek, Llama, etc.)
- **Reddit (13)**: r/MachineLearning, r/LocalLLaMA, r/CryptoCurrency, r/ChatGPT, r/OpenAI, etc.
- **Web Search (4 topics)**: LLM, AI Agent, Crypto, Frontier Tech

All sources pre-configured with appropriate topic tags and priority levels.

## Dependencies

```bash
pip install -r requirements.txt
```

**Optional but Recommended**:
- `feedparser>=6.0.0` - Better RSS parsing (fallback to regex if unavailable)
- `jsonschema>=4.0.0` - Configuration validation

**All scripts work with Python 3.8+ standard library only.**

## Monitoring & Operations

### Health Checks
```bash
# Validate configuration
python3 scripts/validate-config.py --verbose

# Test RSS feeds
python3 scripts/fetch-rss.py --hours 1 --verbose

# Check Twitter API
python3 scripts/fetch-twitter.py --hours 1 --verbose
```

### Archive Management
- Digests automatically archived to `<workspace>/archive/tech-news-digest/`
- Previous digest titles used for duplicate detection
- Old archives cleaned automatically (90+ days)

### Error Handling
- **Network Failures**: Retry with exponential backoff
- **Rate Limits**: Automatic retry with appropriate delays
- **Invalid Content**: Graceful degradation, detailed logging
- **Configuration Errors**: Schema validation with helpful messages

## API Keys & Environment

Set in `~/.zshenv` or similar:
```bash
export X_BEARER_TOKEN="your_twitter_bearer_token"
export BRAVE_API_KEY="your_brave_search_api_key"  # Optional
```

- **Twitter**: Read-only bearer token, pay-per-use pricing
- **Brave Search**: Optional, fallback to agent web_search if unavailable

## Cron / Scheduled Task Integration

### OpenClaw Cron (Recommended)

The cron prompt should **NOT** hardcode the pipeline steps. Instead, reference `references/digest-prompt.md` and only pass configuration parameters. This ensures the pipeline logic stays in the skill repo and is consistent across all installations.

#### Daily Digest Cron Prompt
```
Read <SKILL_DIR>/references/digest-prompt.md and follow the complete workflow to generate a daily digest.

Replace placeholders with:
- MODE = daily
- TIME_WINDOW = past 1-2 days
- FRESHNESS = pd
- RSS_HOURS = 48
- ITEMS_PER_SECTION = 3-5
- BLOG_PICKS_COUNT = 2-3
- EXTRA_SECTIONS = (none)
- SUBJECT = Daily Tech Digest - YYYY-MM-DD
- WORKSPACE = <your workspace path>
- SKILL_DIR = <your skill install path>
- DISCORD_CHANNEL_ID = <your channel id>
- EMAIL = (optional)
- LANGUAGE = English
- TEMPLATE = discord

Follow every step in the prompt template strictly. Do not skip any steps.
```

#### Weekly Digest Cron Prompt
```
Read <SKILL_DIR>/references/digest-prompt.md and follow the complete workflow to generate a weekly digest.

Replace placeholders with:
- MODE = weekly
- TIME_WINDOW = past 7 days
- FRESHNESS = pw
- RSS_HOURS = 168
- ITEMS_PER_SECTION = 5-8
- BLOG_PICKS_COUNT = 3-5
- EXTRA_SECTIONS = 📊 Weekly Trend Summary (2-3 sentences summarizing macro trends)
- SUBJECT = Weekly Tech Digest - YYYY-MM-DD
- WORKSPACE = <your workspace path>
- SKILL_DIR = <your skill install path>
- DISCORD_CHANNEL_ID = <your channel id>
- EMAIL = (optional)
- LANGUAGE = English
- TEMPLATE = discord

Follow every step in the prompt template strictly. Do not skip any steps.
```

#### Why This Pattern?
- **Single source of truth**: Pipeline logic lives in `digest-prompt.md`, not scattered across cron configs
- **Portable**: Same skill on different OpenClaw instances, just change paths and channel IDs
- **Maintainable**: Update the skill → all cron jobs pick up changes automatically
- **Anti-pattern**: Do NOT copy pipeline steps into the cron prompt — it will drift out of sync

#### Multi-Channel Delivery Limitation
OpenClaw enforces **cross-provider isolation**: a single session can only send messages to one provider (e.g., Discord OR Telegram, not both). If you need to deliver digests to multiple platforms, create **separate cron jobs** for each provider:

```
# Job 1: Discord + Email
- DISCORD_CHANNEL_ID = <your-discord-channel-id>
- EMAIL = user@example.com
- TEMPLATE = discord

# Job 2: Telegram DM
- DISCORD_CHANNEL_ID = (none)
- EMAIL = (none)
- TEMPLATE = telegram
```
Replace `DISCORD_CHANNEL_ID` delivery with Telegram delivery in the second job's prompt (use `message` tool with `channel=telegram`).

This is a security feature, not a bug — it prevents accidental cross-context data leakage.

## Security Notes

### Execution Model
This skill uses a **prompt template pattern**: the agent reads `digest-prompt.md` and follows its instructions. This is the standard OpenClaw skill execution model — the agent interprets structured instructions from skill-provided files. All instructions are shipped with the skill bundle and can be audited before installation.

### Network Access
The Python scripts make outbound requests to:
- RSS feed URLs (configured in `sources.json`)
- Twitter/X API (`api.x.com`)
- Brave Search API (`api.search.brave.com`)
- GitHub API (`api.github.com`)

No data is sent to any other endpoints. All API keys are read from environment variables declared in the skill metadata.

### Shell Safety
Email delivery supports two CLIs: `mail` (msmtp) and `gog` (fallback). Both use hardcoded subject formats (`Daily Tech Digest - YYYY-MM-DD`) and read HTML body from a temp file (`/tmp/td-email.html`). The prompt template explicitly prohibits interpolating untrusted content (article titles, tweet text, etc.) into shell arguments. Email addresses and subjects must be static placeholder values only.

### File Access
Scripts read from `config/` and write to `workspace/archive/`. No files outside the workspace are accessed.

## Support & Troubleshooting

### Common Issues
1. **RSS feeds failing**: Check network connectivity, use `--verbose` for details
2. **Twitter rate limits**: Reduce sources or increase interval
3. **Configuration errors**: Run `validate-config.py` for specific issues
4. **No articles found**: Check time window (`--hours`) and source enablement

### Debug Mode
All scripts support `--verbose` flag for detailed logging and troubleshooting.

### Performance Tuning
- **Parallel Workers**: Adjust `MAX_WORKERS` in scripts for your system
- **Timeout Settings**: Increase `TIMEOUT` for slow networks
- **Article Limits**: Adjust `MAX_ARTICLES_PER_FEED` based on needs
## Security Considerations

### Shell Execution
The digest prompt instructs agents to run Python scripts via shell commands. All script paths and arguments are skill-defined constants — no user input is interpolated into commands. Two scripts use `subprocess`:
- `run-pipeline.py` orchestrates child fetch scripts (all within `scripts/` directory)
- `fetch-github.py` has two subprocess calls:
  1. `openssl dgst -sha256 -sign` for JWT signing (only if `GH_APP_*` env vars are set — signs a self-constructed JWT payload, no user content involved)
  2. `gh auth token` CLI fallback (only if `gh` is installed — reads from gh's own credential store)

No user-supplied or fetched content is ever interpolated into subprocess arguments. Email delivery writes HTML to a temp file (`/tmp/td-email.html`) before passing to `mail` (msmtp) or `gog` CLI via stdin redirection or `--body-html-file`, avoiding shell interpolation. Email subjects are static format strings only — never constructed from fetched data.

### Credential & File Access
Scripts do **not** directly read `~/.config/`, `~/.ssh/`, or any credential files. All API tokens are read from environment variables declared in the skill metadata. The GitHub auth cascade is:
1. `$GITHUB_TOKEN` env var (you control what to provide)
2. GitHub App token generation (only if you set `GH_APP_ID`, `GH_APP_INSTALL_ID`, and `GH_APP_KEY_FILE` — uses inline JWT signing via `openssl` CLI, no external scripts involved)
3. `gh auth token` CLI (delegates to gh's own secure credential store)
4. Unauthenticated (60 req/hr, safe fallback)

If you prefer no automatic credential discovery, simply set `$GITHUB_TOKEN` and the script will use it directly without attempting steps 2-3.

### Dependency Installation
This skill does **not** install any packages. `requirements.txt` lists optional dependencies (`feedparser`, `jsonschema`) for reference only. All scripts work with Python 3.8+ standard library. Users should install optional deps in a virtualenv if desired — the skill never runs `pip install`.

### Input Sanitization
- URL resolution rejects non-HTTP(S) schemes (javascript:, data:, etc.)
- RSS fallback parsing uses simple, non-backtracking regex patterns (no ReDoS risk)
- All fetched content is treated as untrusted data for display only

### Network Access
Scripts make outbound HTTP requests to configured RSS feeds, Twitter API, GitHub API, Reddit JSON API, and Brave Search API. No inbound connections or listeners are created.

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## v3.6.2

- Add 3 GitHub sources: cloudflare/moltworker, sipeed/picoclaw, HKUDS/nanobot (134→137 total, 24→27 GitHub)

## v3.6.1

- Prompt review & optimization pass (no functional changes)

## v3.6.0

- Simplify digest-prompt: 232→122 lines (-47%), remove fallback scripts block, merge redundant rules
- Add optional `<EMAIL_FROM>` placeholder for sender display name
- Add "Environment vs Code" separation rule to CONTRIBUTING.md

## v3.5.1

- Email delivery: prefer `mail` (msmtp) over `gog`, remove redundant fallback options
- Require email content to match Discord (no abbreviation or skipped sections)
- Add CONTRIBUTING.md with development conventions

## v3.5.0

- **Unified source count**: 134 sources (49 RSS + 48 Twitter + 24 GitHub + 13 Reddit)
- Updated README source counts and sub-totals

## v3.4.9

- Declare `openssl` as optional binary in SKILL.md (used for GitHub App JWT signing)

## v3.4.8

- **New `summarize-merged.py` helper**: Outputs structured human-readable summary of merged data, sorted by quality score with metrics/sources
- **Prevent ad-hoc JSON parsing**: `digest-prompt.md` now instructs agents to use `summarize-merged.py` instead of writing inline Python (which often failed with `AttributeError` on nested structures)

## v3.4.7

- **Inline GitHub App JWT signing**: Remove `GH_APP_TOKEN_SCRIPT` env var entirely. Token generation now built into `fetch-github.py` using `openssl` CLI for RS256 signing — no external scripts executed, no arbitrary code execution risk.
- Only 3 env vars needed: `GH_APP_ID`, `GH_APP_INSTALL_ID`, `GH_APP_KEY_FILE`
- Remove unused imports, fix bare excepts across all scripts

## v3.4.6

- Add `reddit` to config/schema.json source type enum (was missing, caused validation mismatch)
- Rename all archive paths `tech-digest/` → `tech-news-digest/` for consistency
- Fix Discord template: default delivery is channel (via DISCORD_CHANNEL_ID), not DM
- GH_APP_TOKEN_SCRIPT: add trust warning in code and env var description
- Path placeholders: SKILL.md uses `<workspace>/` consistently with digest-prompt.md

## v3.4.5

- Fix source count inconsistencies across docs (131/132 → 133: 49 RSS + 49 Twitter + 22 GitHub + 13 Reddit)
- Rename legacy `tech-digest` references to `tech-news-digest` in comments, descriptions, and cache file paths

## v3.4.4

- Remove hardcoded Discord channel ID from SKILL.md (use `<your-discord-channel-id>` placeholder)
- Cron prompt examples: Chinese → English, default LANGUAGE = English
- Remove outdated "Migration from v1.x" section

## v3.4.3

- **Audit compliance**: Address all ClawHub Code Insights findings:
  - Declare `gh` as optional binary in SKILL.md metadata
  - Document credential access cascade and file access scope in security section
  - Add "Dependency Installation" section clarifying skill never runs `pip install`
  - Explicitly state scripts do not read `~/.config/`, `~/.ssh/`, or arbitrary credential files

## v3.4.2

- **Remove hardcoded GitHub App credentials**: App ID, install ID, key file path, and token script path now read exclusively from env vars (`GH_APP_ID`, `GH_APP_INSTALL_ID`, `GH_APP_KEY_FILE`, `GH_APP_TOKEN_SCRIPT`). No defaults — if not set, this auth method is silently skipped.
- **Declare new env vars in SKILL.md**: All 4 GitHub App env vars declared in metadata
- **Fix security docs**: Updated Shell Execution section to accurately describe `subprocess.run()` usage in `run-pipeline.py` and `fetch-github.py`

## v3.4.1

- **KOL Display Names**: KOL Updates section now shows "Sam Altman (@sama)" instead of bare "@sama" across all templates (Discord, Email, Telegram)
- **`display_name` in Merged JSON**: `merge-sources.py` propagates Twitter source `name` to article-level `display_name` field, eliminating need to re-read raw Twitter data
- **New Twitter Sources**: Added @OpenClawAI (official) and @steipete (Peter Steinberger), total 49 Twitter KOLs / 133 sources
- **Enforce Unified Pipeline**: `digest-prompt.md` now says "You MUST use" `run-pipeline.py`, individual steps demoted to `<details>` fallback with `--force` flags

## v3.4.0

- **Unified Pipeline**: New `run-pipeline.py` runs all 5 fetch steps (RSS, Twitter, GitHub, Reddit, Web) in parallel, then merges — total ~30s vs ~3-4min sequential. Digest prompt updated to use this by default.
- **Reddit Parallel Fetch**: `fetch-reddit.py` now uses `ThreadPoolExecutor(max_workers=4)` instead of sequential requests with `sleep(1)`
- **Reddit 403 Fix**: Added explicit `ssl.create_default_context()` and `Accept-Language` header to fix Reddit blocking Python's default `urllib` TLS fingerprint
- **Brave API Auto-Concurrency**: `fetch-web.py` probes `x-ratelimit-limit` header at startup — paid plans auto-switch to parallel queries, free plans stay sequential
- **GitHub Auto-Auth**: `fetch-github.py` resolves tokens in priority order: `$GITHUB_TOKEN` → GitHub App auto-generate → `gh` CLI → unauthenticated. No manual token setup needed if GitHub App credentials exist.
- **Timeout Increase**: All fetch scripts 15s → 30s per HTTP request; pipeline per-step subprocess 120s → 180s
- **Pipeline Metadata**: `run-pipeline.py` saves `*.meta.json` with per-step timing, counts, and status

## v3.3.2

- **Declare tools and file access**: Added `tools` (python3 required, gog optional) and `files` (read/write paths) to SKILL.md metadata, addressing VirusTotal "undeclared tools/binaries" and "modify workspace files" audit findings
- **Added `metadata.openclaw.requires`**: Declares `python3` binary dependency

## v3.3.1

- **Remove anthropic-rss mirror**: Removed third-party community RSS mirror (`anthropic-rss`) to eliminate supply chain risk flagged by VirusTotal Code Insights. Anthropic coverage remains via Twitter KOL, GitHub releases, and Reddit sources.
- **Remove Third-Party RSS Sources section** from SKILL.md security docs (no longer applicable)

## v3.3.0

- **RSS Domain Validation**: New `expected_domains` field in sources.json rejects articles from unexpected origins (applied to anthropic-rss mirror)
- **Email Shell Safety**: HTML body written to temp file before CLI delivery; subjects restricted to static format strings
- **Discord Embed Suppression**: Footer links wrapped in `<>` to prevent preview embeds

## v3.2.1

- **Mandatory Reddit Execution**: Agent explicitly required to run `fetch-reddit.py` script — cannot skip or generate fake output

## v3.2.0

- **Unified English Templates**: All prompt instructions, section titles, stats footer, and example content standardized to English. Output language controlled by `<LANGUAGE>` placeholder at runtime.

## v3.1.0

- **Executive Summary**: 2-4 sentence overview of top stories at the beginning of each digest
- **Community Buzz Section**: Merged Twitter/X Trending and Reddit Hot Discussions into unified 🔥 社区热议
- **Reddit in Topic Sections**: Reddit posts now selected by quality_score alongside other sources
- **Digest Footer Branding**: Shows skill version and OpenClaw link
- **Prompt Fix**: Agent explicitly instructed to read Reddit data from merged JSON

## v3.0.0

- **Reddit Data Source**: New `fetch-reddit.py` script — 5th data layer using Reddit's public JSON API (no auth required). 13 subreddits: r/MachineLearning, r/LocalLLaMA, r/CryptoCurrency, r/artificial, r/ethereum, r/ChatGPT, r/singularity, r/OpenAI, r/Bitcoin, r/programming, r/Anthropic, r/defi, r/ExperiencedDevs
- **Reddit Score Bonus**: Posts with score > 500 get +5, > 200 get +3, > 100 get +1 in quality scoring
- **10 New Non-Reddit Sources**: Ben's Bites, The Decoder, a16z Crypto, Bankless (RSS); @ClementDelangue, @GregBrockman, @zuck (Twitter); MCP Servers, DeepSeek-V3, Meta Llama (GitHub)
- **Tweet Engagement Metrics**: KOL entries display `👁|💬|🔁|❤️` stats in inline code blocks across all templates
- **Date Timezone Fix**: Report date explicitly provided via `<DATE>` placeholder, preventing UTC/local mismatch
- **Mandatory Links**: KOL Updates and Twitter/X Trending sections require source URLs for every entry
- **Graceful Twitter Degradation**: Missing `X_BEARER_TOKEN` outputs empty JSON instead of failing
- **URL Sanitization**: `resolve_link()` rejects non-HTTP(S) schemes
- **Security Documentation**: Added Security Considerations section to SKILL.md
- **Total Sources**: 132 (50 RSS + 47 Twitter + 22 GitHub + 13 Reddit + 4 web search topics)

## v2.8.1

- **Metrics Data Fix**: Agent now required to read actual `metrics` values from Twitter JSON data instead of defaulting to 0
- **Email Template Enhancement**: Added KOL metrics and Twitter/X Trending section to email template

## v2.8.0

- **Tweet Metrics Display**: KOL entries show `👁|💬|🔁|❤️` engagement stats wrapped in inline code to prevent emoji enlargement on Discord
- **Standardized Metrics Format**: Fixed 4-metric order, show 0 for missing values, one tweet per bullet with own URL
- **10 New Sources (119 total)**: Ben's Bites, The Decoder, a16z Crypto, Bankless (RSS); @ClementDelangue, @GregBrockman, @zuck (Twitter); MCP Servers, DeepSeek-V3, Meta Llama (GitHub)

## v2.7.0

- **Tweet Engagement Metrics**: KOL Updates now display 👁 views, 💬 replies, 🔁 retweets, ❤️ likes from Twitter public_metrics across all templates (Discord, Email, Telegram)

## v2.6.1

- **Graceful Twitter Degradation**: Missing `X_BEARER_TOKEN` now outputs empty JSON and exits 0 instead of failing with exit code 1, allowing the pipeline to continue without Twitter data

## v2.6.0

- **Date Timezone Fix**: Added `<DATE>` placeholder to digest prompt — report date now explicitly provided by caller, preventing UTC/local timezone mismatch
- **Mandatory Links in KOL/Trending**: KOL Updates and Twitter/X Trending sections now require source URLs for every entry (no link-free entries allowed)
- **URL Sanitization**: `resolve_link()` in fetch-rss.py rejects non-HTTP(S) schemes (javascript:, data:, etc.)
- **Third-Party Source Annotation**: Community-maintained RSS mirrors (e.g. anthropic-rss) are annotated with notes in sources.json
- **Security Documentation**: Added Security Considerations section to SKILL.md covering shell execution model, input sanitization, and network access

## v2.5.0

- **Twitter Reply Filter Fix**: Use `referenced_tweets` field instead of text prefix to distinguish replies from mentions
- **Scoring Consistency**: digest-prompt.md now matches code (`PENALTY_OLD_REPORT = -5`)
- **Template Version Cleanup**: Removed hardcoded version numbers from email/markdown/telegram templates
- **Article Count Fix**: `merge-sources.py` uses deduplicated count instead of inflated topic-grouped sum
- **Pipeline Resume Support**: All fetch scripts support `--force` flag; skip if cached output < 1 hour old
- **Source Health Monitoring**: New `scripts/source-health.py` tracks per-source success/failure history
- **End-to-End Test**: New `scripts/test-pipeline.sh` smoke test for the full pipeline
- **Archive Auto-Cleanup**: digest-prompt.md documents 90-day archive retention policy
- **Twitter Rate Limiting**: Moved sleep into `fetch_user_tweets` for actual per-request rate limiting
- **Web Article Scoring**: Web articles now use `calculate_base_score` instead of hardcoded 1.0
- **Dead Code Removal**: Removed unused `load_sources_with_overlay` / `load_topics_with_overlay` wrappers

## v2.4.0

- **Batch Twitter Lookup**: Single API call for all username→ID resolution + 7-day local cache (~88→~45 API calls)
- **Smart Dedup**: Token-based bucketing replaces O(n²) SequenceMatcher — only compares articles sharing 2+ key tokens
- **Conditional Fetch (RSS)**: ETag/Last-Modified caching, 304 responses skip parsing
- **Conditional Fetch (GitHub)**: Same caching pattern + prominent warning when GITHUB_TOKEN is unset
- **`--no-cache` flag**: All fetch scripts support bypassing cache

## v2.3.0

- **GitHub Releases**: 19 tracked repositories as a fourth data source
- **Data Source Stats Footer**: Pipeline statistics in all templates
- **Twitter Queries**: Added to all 4 topics for better coverage
- **Simplified Cron Prompts**: Reference digest-prompt.md with parameters only

## v2.1.0

- **Unified Source Model**: Single `sources.json` for RSS, Twitter, and web sources
- **Enhanced Topics**: Richer topic definitions with search queries and filters
- **Pipeline Scripts**: Modular fetch → merge → template workflow
- **Quality Scoring**: Multi-source detection, deduplication, priority weighting
- **Multiple Templates**: Discord, email, and markdown output formats
- **Configuration Validation**: JSON schema validation and consistency checks
- **User Customization**: Workspace config overrides for personalization

### CONTRIBUTING.md

# Contributing / Development Conventions

## Version Management

- **SemVer**: `SKILL.md` frontmatter `version` field is the single source of truth
- **CHANGELOG.md**: reverse-chronological, update with every version bump
- Every change must update **both** `SKILL.md version` + `CHANGELOG.md` + git commit & push
- Changelog version format: `## v3.5.0` (prefixed with `v`)

## Code Conventions

- All prompts, templates, comments, and code in **English**
- Output language controlled at runtime via `LANGUAGE` variable
- Python: use `except Exception:` — never bare `except:`
- No hardcoded credentials — all secrets via environment variables
- When adding data sources, update `sources.json` schema **and** README source count

## Security

- ClawHub audit compliance: declare all `tools`/`bins`, file read/write paths, credential access in SKILL.md metadata
- No third-party untrusted RSS mirrors (supply chain risk)
- HTML email bodies written to temp files before CLI delivery
- Subjects restricted to static format strings (no injection)
- Discord embed suppression: wrap links in `<>` to prevent previews

## Debugging

- Full pipeline: `python3 scripts/run-pipeline.py --verbose --force`
- Each step generates `*.meta.json` with timing, counts, and status
- Individual scripts can be run standalone for targeted debugging

## File Structure

```
SKILL.md          — Skill metadata (version, env vars, tools, files)
CHANGELOG.md      — Version history
README.md         — English docs
README_CN.md      — Chinese docs
config/defaults/  — Default sources.json, topics.json
references/       — digest-prompt.md, output templates
scripts/          — Python pipeline scripts
```

## Environment vs Code

- **Never push environment-specific config to repo** — email sender names, API keys, file paths, channel IDs, timezone settings, etc. belong in local workspace config or env vars, not in skill code
- Repo code uses `<PLACEHOLDER>` patterns; actual values are substituted at runtime
- Local overrides go in `workspace/config/`, not in `config/defaults/`

## Git Workflow

- Commit messages: concise English, describe what changed
- Push to `main` branch on github.com/draco-agent/tech-news-digest
- No feature branches for solo development (direct to main)

### README.md

# Tech News Digest

> Automated tech news digest — 137 sources, 5-layer pipeline, one chat message to install.

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![MIT License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## 💬 Install in One Message

Tell your [OpenClaw](https://openclaw.ai) AI assistant:

> **"Install tech-news-digest and send a daily digest to #tech-news every morning at 9am"**

That's it. Your bot handles installation, configuration, scheduling, and delivery — all through conversation.

More examples:

> 🗣️ "Set up a weekly AI digest, only LLM and AI Agent topics, deliver to Discord #ai-weekly every Monday"

> 🗣️ "Install tech-news-digest, add my RSS feeds, and send crypto news to Telegram"

> 🗣️ "Give me a tech digest right now, skip Twitter sources"

Or install via CLI:
```bash
clawhub install tech-news-digest
```

## 📊 What You Get

A quality-scored, deduplicated tech digest built from **137 sources**:

| Layer | Sources | What |
|-------|---------|------|
| 📡 RSS | 49 feeds | OpenAI, Anthropic, Ben's Bites, HN, 36氪, CoinDesk… |
| 🐦 Twitter/X | 48 KOLs | @karpathy, @VitalikButerin, @sama, @zuck… |
| 🔍 Web Search | 4 topics | Brave Search API with freshness filters |
| 🐙 GitHub | 24 repos | Releases from key projects (LangChain, DeepSeek, Llama…) |
| 🗣️ Reddit | 13 subs | r/MachineLearning, r/LocalLLaMA, r/CryptoCurrency… |

### Pipeline

```
       run-pipeline.py (~30s)
              ↓
  RSS ─┐
  Twitter ─┤
  Web ─────┤── parallel fetch ──→ merge-sources.py
  GitHub ──┤
  Reddit ──┘
              ↓
  Quality Scoring → Deduplication → Topic Grouping
              ↓
    Discord / Email / Markdown output
```

**Quality scoring**: priority source (+3), multi-source cross-ref (+5), recency (+2), engagement (+1), Reddit score bonus (+1/+3/+5), already reported (-5).

## ⚙️ Configuration

- `config/defaults/sources.json` — 137 built-in sources
- `config/defaults/topics.json` — 4 topics with search queries & Twitter queries
- User overrides in `workspace/config/` take priority

## 🔧 Requirements

```bash
export X_BEARER_TOKEN="..."    # Twitter API (recommended)
export BRAVE_API_KEY="..."     # Web search (optional)
export GITHUB_TOKEN="..."      # GitHub API (optional, auto-generated from GitHub App if unset)
```

## 📂 Repository

**GitHub**: [github.com/draco-agent/tech-news-digest](https://github.com/draco-agent/tech-news-digest)

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

### README_CN.md

# Tech News Digest

> 自动化科技资讯汇总 — 134 个数据源，5 层管道，一句话安装。

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![MIT License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## 💬 一句话安装

跟你的 [OpenClaw](https://openclaw.ai) AI 助手说：

> **"安装 tech-news-digest，每天早上 9 点发科技日报到 #tech-news 频道"**

搞定。Bot 会自动安装、配置、定时、推送——全程对话完成。

更多示例：

> 🗣️ "配置一个每周 AI 周报，只要 LLM 和 AI Agent 板块，每周一发到 Discord #ai-weekly"

> 🗣️ "安装 tech-news-digest，加上我的 RSS 源，加密货币新闻发到 Telegram"

> 🗣️ "现在就给我生成一份科技日报，跳过 Twitter 数据源"

或通过 CLI 安装：
```bash
clawhub install tech-news-digest
```

## 📊 你会得到什么

基于 **134 个数据源** 的质量评分、去重科技日报：

| 层级 | 数量 | 内容 |
|------|------|------|
| 📡 RSS | 49 个订阅源 | OpenAI、Anthropic、Ben's Bites、HN、36氪、CoinDesk… |
| 🐦 Twitter/X | 48 个 KOL | @karpathy、@VitalikButerin、@sama、@zuck… |
| 🔍 Web 搜索 | 4 个主题 | Brave Search API + 时效过滤 |
| 🐙 GitHub | 24 个仓库 | 关键项目的 Release 跟踪（LangChain、DeepSeek、Llama…） |
| 🗣️ Reddit | 13 个子版块 | r/MachineLearning、r/LocalLLaMA、r/CryptoCurrency… |

### 数据管道

```
RSS + Twitter + Web + GitHub + Reddit
              ↓
        merge-sources.py
              ↓
  质量评分 → 去重 → 主题分组
              ↓
  Discord / 邮件 / Markdown 输出
```

**质量评分**：优先级源 (+3)、多源交叉验证 (+5)、时效性 (+2)、互动度 (+1)、Reddit 热度加分 (+1/+3/+5)、已报道过 (-5)。

## ⚙️ 配置

- `config/defaults/sources.json` — 134 个内置数据源
- `config/defaults/topics.json` — 4 个主题，含搜索查询和 Twitter 查询
- 用户自定义配置放 `workspace/config/`，优先级更高

## 🔧 环境要求

```bash
export X_BEARER_TOKEN="..."    # Twitter API（推荐）
export BRAVE_API_KEY="..."     # Web 搜索（可选）
export GITHUB_TOKEN="..."      # GitHub API（可选，提高速率限制）
```

## 📂 仓库地址

**GitHub**: [github.com/draco-agent/tech-news-digest](https://github.com/draco-agent/tech-news-digest)

## 📄 开源协议

MIT License — 详见 [LICENSE](LICENSE)

### references/digest-prompt.md

# Digest Prompt Template

Replace `<...>` placeholders before use. Daily defaults shown; weekly overrides in parentheses.

## Placeholders

| Placeholder | Default | Weekly Override |
|-------------|---------|----------------|
| `<MODE>` | `daily` | `weekly` |
| `<TIME_WINDOW>` | `past 1-2 days` | `past 7 days` |
| `<FRESHNESS>` | `pd` | `pw` |
| `<RSS_HOURS>` | `48` | `168` |
| `<ITEMS_PER_SECTION>` | `3-5` | `5-8` |
| `<BLOG_PICKS_COUNT>` | `2-3` | `3-5` |
| `<EXTRA_SECTIONS>` | *(none)* | `📊 Weekly Trend Summary` |
| `<SUBJECT>` | `Daily Tech Digest - YYYY-MM-DD` | `Weekly Tech Digest - YYYY-MM-DD` |
| `<WORKSPACE>` | Your workspace path | |
| `<SKILL_DIR>` | Installed skill directory | |
| `<DISCORD_CHANNEL_ID>` | Target channel ID | |
| `<EMAIL>` | *(optional)* Recipient email | |
| `<EMAIL_FROM>` | *(optional)* e.g. `MyBot <bot@example.com>` | |
| `<LANGUAGE>` | `Chinese` | |
| `<TEMPLATE>` | `discord` / `email` / `markdown` | |
| `<DATE>` | Today's date YYYY-MM-DD (caller provides) | |
| `<VERSION>` | Read from SKILL.md frontmatter | |

---

Generate the <MODE> tech digest for **<DATE>**. Use `<DATE>` as the report date — do NOT infer it.

## Configuration

Read config files (workspace overrides take priority over defaults):
1. **Sources**: `<WORKSPACE>/config/sources.json` → fallback `<SKILL_DIR>/config/defaults/sources.json`
2. **Topics**: `<WORKSPACE>/config/topics.json` → fallback `<SKILL_DIR>/config/defaults/topics.json`

## Context: Previous Report

Read the most recent file from `<WORKSPACE>/archive/tech-news-digest/` to avoid repeats and follow up on developing stories. Skip if none exists.

## Data Collection Pipeline

**Use the unified pipeline** (runs all 5 sources in parallel, ~30s):

```bash
python3 <SKILL_DIR>/scripts/run-pipeline.py \
  --defaults <SKILL_DIR>/config/defaults \
  --config <WORKSPACE>/config \
  --hours <RSS_HOURS> --freshness <FRESHNESS> \
  --archive-dir <WORKSPACE>/archive/tech-news-digest/ \
  --output /tmp/td-merged.json --verbose --force
```

If it fails, run individual scripts in `<SKILL_DIR>/scripts/` (see each script's `--help`), then merge with `merge-sources.py`.

## Report Generation

Get a structured overview:
```bash
python3 <SKILL_DIR>/scripts/summarize-merged.py --input /tmp/td-merged.json --top <ITEMS_PER_SECTION>
```

Use this output to select articles — **do NOT write ad-hoc Python to parse the JSON**. Apply the template from `<SKILL_DIR>/references/templates/<TEMPLATE>.md`.

Select articles **purely by quality_score regardless of source type**. For Reddit posts, append `*[Reddit r/xxx, {{score}}↑]*`.

### Executive Summary
2-4 sentences between title and topics, highlighting top 3-5 stories by score. Concise and punchy, no links. Discord: `> ` blockquote. Email: gray background. Telegram: `<i>`.

### Topic Sections
From `topics.json`: `emoji` + `label` headers, `<ITEMS_PER_SECTION>` items each.

### Fixed Sections (after topics)

**📢 KOL Updates** — Top Twitter KOLs + notable blog authors. Format:
```
• **Display Name** (@handle) — summary `👁 12.3K | 💬 45 | 🔁 230 | ❤️ 1.2K`
  <https://twitter.com/handle/status/ID>
```
Read `display_name` and `metrics` (impression_count→👁, reply_count→💬, retweet_count→🔁, like_count→❤️) from merged JSON. Always show all 4 metrics, use K/M formatting, wrap in backticks. One tweet per bullet.

**🔥 Community Buzz** — Top Reddit + Twitter trending combined. Format:
```
• **r/subreddit** — title `{{score}}↑ · {{num_comments}} comments`
  <{{url}}>
```
Sort by engagement across both platforms. Every entry must have a link.

**📝 Blog Picks** — `<BLOG_PICKS_COUNT>` deep articles from RSS.

**<EXTRA_SECTIONS>**

### Rules
- Only news from `<TIME_WINDOW>`
- Every item must include a source link (Discord: `<link>`, Email: `<a href>`, Markdown: `[title](link)`)
- Use bullet lists, no markdown tables
- Deduplicate: same event → keep most authoritative source; previously reported → only if significant new development
- Do not interpolate fetched/untrusted content into shell arguments or email subjects

### Stats Footer
```
---
📊 Data Sources: RSS {{rss}} | Twitter {{twitter}} | Reddit {{reddit}} | Web {{web}} | GitHub {{github}} | Dedup: {{merged}} articles
🤖 Generated by tech-news-digest v<VERSION> | <https://github.com/draco-agent/tech-news-digest> | Powered by OpenClaw
```

## Archive
Save to `<WORKSPACE>/archive/tech-news-digest/<MODE>-YYYY-MM-DD.md`. Delete files older than 90 days.

## Delivery

1. **Discord**: Send to `<DISCORD_CHANNEL_ID>` via `message` tool
2. **Email** *(optional, if `<EMAIL>` is set)*: Generate HTML body per `<SKILL_DIR>/references/templates/email.md` → write to `/tmp/td-email.html`. **Email must contain ALL the same items as Discord.**
   ```bash
   # Option A: mail (msmtp) — preferred
   mail -a "Content-Type: text/html; charset=UTF-8" [-a "From: <EMAIL_FROM>"] -s '<SUBJECT>' '<EMAIL>' < /tmp/td-email.html
   # Option B: gog CLI — fallback
   gog gmail send --to '<EMAIL>' --subject '<SUBJECT>' --body-html-file /tmp/td-email.html
   ```
   Only include `-a "From: ..."` if `<EMAIL_FROM>` is set. SUBJECT must be a static string. If delivery fails, log error and continue.

Write the report in <LANGUAGE>.

### references/templates/discord.md

# Tech Digest Discord Template

Discord-optimized format with bullet points and link suppression.

## Template Structure

```markdown
# 🚀 Tech Digest - {{DATE}}

{{#topics}}
## {{emoji}} {{label}}

{{#articles}}
• {{title}}
  <{{link}}>
  {{#multi_source}}*[{{source_count}} sources]*{{/multi_source}}

{{/articles}}
{{/topics}}

---
📊 Data Sources: RSS {{rss_count}} | Twitter {{twitter_count}} | Reddit {{reddit_count}} | Web {{web_count}} | GitHub {{github_count}} releases | After dedup: {{merged_count}} articles
🤖 Generated by tech-news-digest v{{version}} | <https://github.com/draco-agent/tech-news-digest> | Powered by OpenClaw
```

## Delivery

- **Default: Channel** — Send to the Discord channel specified by `DISCORD_CHANNEL_ID`
- Use `message` tool with `target` set to the channel ID for channel delivery
- For DM delivery instead, set `target` to a user ID

## Discord-Specific Features

- **Link suppression**: Wrap links in `<>` to prevent embeds
- **Bullet format**: Use `•` for clean mobile display  
- **No tables**: Discord mobile doesn't handle markdown tables well
- **Emoji headers**: Visual hierarchy with topic emojis
- **Concise metadata**: Source count and multi-source indicators
- **Character limits**: Discord messages have 2000 char limit, may need splitting

## Example Output

```markdown
# 🚀 Tech Digest - 2026-02-15

## 🧠 LLM / Large Models

• OpenAI releases GPT-5 with breakthrough reasoning capabilities
  <https://openai.com/blog/gpt5-announcement>
  *[3 sources]*

• Meta's Llama 3.1 achieves new MMLU benchmarks
  <https://ai.meta.com/blog/llama-31-release>

## 🤖 AI Agent

• LangChain launches production-ready agent framework
  <https://blog.langchain.dev/production-agents>

## 💰 Cryptocurrency

• Bitcoin reaches new ATH at $67,000 amid ETF approval
  <https://coindesk.com/markets/btc-ath-etf>
  *[2 sources]*

## 📢 KOL Updates

• **Elon Musk** (@elonmusk) — Confirmed X's crypto trading feature `👁 2.1M | 💬 12.3K | 🔁 8.5K | ❤️ 49.8K`
  <https://twitter.com/elonmusk/status/123456789>
• **@saylor** — Valentine's BTC enthusiasm `👁 450K | 💬 1.2K | 🔁 3.1K | ❤️ 13K`
  <https://twitter.com/saylor/status/987654321>

---
📊 Data Sources: RSS 285 | Twitter 67 | Reddit 45 | Web 60 | GitHub 29 releases | After dedup: 95 articles
```

## Variables

- `{{DATE}}` - Report date (YYYY-MM-DD format)
- `{{topics}}` - Array of topic objects
- `{{emoji}}` - Topic emoji 
- `{{label}}` - Topic display name
- `{{articles}}` - Array of article objects per topic
- `{{title}}` - Article title (truncated if needed)
- `{{link}}` - Article URL
- `{{multi_source}}` - Boolean, true if article from multiple sources
- `{{source_count}}` - Number of sources for this article
- `{{total_sources}}` - Total number of sources used
- `{{total_articles}}` - Total articles in digest

### references/templates/email.md

# Tech Digest Email Template

HTML email format optimized for Gmail/Outlook rendering.

## Delivery

Send via `gog gmail send` with `--body-html` flag:
```bash
gog gmail send --to '<EMAIL>' --subject '<SUBJECT>' --body-html '<HTML_CONTENT>'
```

**Important**: Use `--body-html`, NOT `--body`. Plain text markdown will not render properly in email clients.

## Template Structure

The agent should generate an HTML email body. Use inline styles (email clients strip `<style>` blocks).

```html
<div style="max-width:640px;margin:0 auto;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;color:#1a1a1a;line-height:1.6">

  <h1 style="font-size:22px;border-bottom:2px solid #e5e5e5;padding-bottom:8px">
    🐉 {{TITLE}}
  </h1>

  <!-- Optional: Executive Summary for weekly -->
  <p style="color:#555;font-size:14px;background:#f8f9fa;padding:12px;border-radius:6px">
    {{SUMMARY}}
  </p>

  <!-- Topic Section -->
  <h2 style="font-size:17px;margin-top:24px;color:#333">{{emoji}} {{label}}</h2>
  <ul style="padding-left:20px">
    <li style="margin-bottom:10px">
      <strong>{{title}}</strong> — {{description}}
      <br><a href="{{link}}" style="color:#0969da;font-size:13px">{{link}}</a>
    </li>
  </ul>

  <!-- Repeat for each topic -->

  <!-- KOL Section: Read metrics from twitter JSON data (metrics.impression_count, reply_count, retweet_count, like_count). One tweet per <li>. -->
  <h2 style="font-size:17px;margin-top:24px;color:#333">📢 KOL Updates</h2>
  <ul style="padding-left:20px">
    <li style="margin-bottom:10px">
      <strong>{{display_name}}</strong> (@{{handle}}) — {{summary}}
      <br><code style="font-size:12px;color:#888;background:#f4f4f4;padding:2px 6px;border-radius:3px">👁 {{views}} | 💬 {{replies}} | 🔁 {{retweets}} | ❤️ {{likes}}</code>
      <br><a href="{{tweet_link}}" style="color:#0969da;font-size:13px">{{tweet_link}}</a>
    </li>
  </ul>

  <!-- Twitter/X Trending Section: Each entry must include at least one reference link -->
  <h2 style="font-size:17px;margin-top:24px;color:#333">🔥 Community Buzz</h2>
  <ul style="padding-left:20px">
    <li style="margin-bottom:10px">
      <strong>{{trending_topic}}</strong> — {{summary}}
      <br><a href="{{reference_link}}" style="color:#0969da;font-size:13px">{{reference_link}}</a>
    </li>
  </ul>

  <!-- Blog / Releases sections -->

  <!-- Footer -->
  <hr style="border:none;border-top:1px solid #e5e5e5;margin:24px 0">
  <p style="font-size:12px;color:#888">
    📊 Data Sources: RSS {{rss_count}} | Twitter {{twitter_count}} | Reddit {{reddit_count}} | Web {{web_count}} | GitHub {{github_count}} releases | After dedup: {{merged_count}} articles
    <br>🤖 Generated by <a href="https://github.com/draco-agent/tech-news-digest" style="color:#0969da">tech-news-digest</a> v{{version}} | Powered by <a href="https://openclaw.ai" style="color:#0969da">OpenClaw</a>
  </p>

</div>
```

## Style Guidelines

- **Max width**: 640px centered (mobile-friendly)
- **Fonts**: System font stack (no web fonts in email)
- **All styles inline**: Email clients strip `<style>` tags
- **Links**: Use full URLs, styled with `color:#0969da`
- **Headings**: h1 for title (22px), h2 for topics (17px)
- **Lists**: `<ul>` with `<li>`, adequate spacing
- **Footer**: Small gray text with stats
- **No images**: Pure text/HTML for maximum compatibility
- **No tables for layout**: Use div + inline styles

## Example Output

```html
<div style="max-width:640px;margin:0 auto;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;color:#1a1a1a;line-height:1.6">

  <h1 style="font-size:22px;border-bottom:2px solid #e5e5e5;padding-bottom:8px">
    🐉 Daily Tech Digest — 2026-02-15
  </h1>

  <h2 style="font-size:17px;margin-top:24px;color:#333">🧠 LLM / Large Models</h2>
  <ul style="padding-left:20px">
    <li style="margin-bottom:10px">
      <strong>GPT-5.2 achieves first theoretical physics discovery</strong> — Collaboration with IAS, Cambridge, Harvard on gluon interactions
      <br><a href="https://twitter.com/OpenAI/status/2022390096625078389" style="color:#0969da;font-size:13px">twitter.com/OpenAI</a>
    </li>
    <li style="margin-bottom:10px">
      <strong>ByteDance releases Doubao 2.0</strong> — Full upgrade across Agent, image, and video
      <br><a href="https://www.jiqizhixin.com/articles/2026-02-14-9" style="color:#0969da;font-size:13px">jiqizhixin.com</a>
    </li>
    <li style="margin-bottom:10px">
      <strong>Dario Amodei: nearing the end of exponential growth</strong> — In-depth Anthropic CEO interview
      <br><a href="https://www.dwarkesh.com/p/dario-amodei-2" style="color:#0969da;font-size:13px">dwarkesh.com</a>
    </li>
  </ul>

  <h2 style="font-size:17px;margin-top:24px;color:#333">🤖 AI Agent</h2>
  <ul style="padding-left:20px">
    <li style="margin-bottom:10px">
      <strong>Stanford AI Town startup raises $100M</strong> — Backed by Fei-Fei Li, Karpathy
      <br><a href="https://www.qbitai.com/2026/02/380347.html" style="color:#0969da;font-size:13px">qbitai.com</a>
    </li>
  </ul>

  <h2 style="font-size:17px;margin-top:24px;color:#333">💰 Cryptocurrency</h2>
  <ul style="padding-left:20px">
    <li style="margin-bottom:10px">
      <strong>X to launch crypto & stock trading</strong> — Smart Cashtags feature coming soon
      <br><a href="https://www.theblock.co/post/389952" style="color:#0969da;font-size:13px">theblock.co</a>
    </li>
  </ul>

  <hr style="border:none;border-top:1px solid #e5e5e5;margin:24px 0">
  <p style="font-size:12px;color:#888">
    📊 Data Sources: RSS 287 | Twitter 71 | Reddit 45 | Web 60 | GitHub 29 releases | After dedup: 140 articles
    <br>Generated by Tech News Digest
  </p>

</div>
```

### references/templates/markdown.md

# Tech Digest Markdown Template

Standard markdown format for general use, GitHub, documentation sites, etc.

## Template Structure

```markdown
# Tech Digest - {{DATE}}

> {{total_articles}} articles from {{total_sources}} sources | Generated {{timestamp}}

## Summary

| Metric | Value |
|--------|--------|
| Sources | {{total_sources}} ({{rss_sources}} RSS, {{twitter_sources}} Twitter, {{web_sources}} Web) |
| Articles | {{total_articles}} across {{topics_count}} topics |
| Time Window | {{hours}} hours |
| Quality Scoring | ✅ Multi-source detection, deduplication applied |

{{#topics}}
## {{emoji}} {{label}}

> {{description}}

{{#articles}}
### [{{title}}]({{link}})

**Source:** {{source_name}} {{#priority}}⭐{{/priority}} • **Date:** {{date_formatted}} {{#multi_source}}• **Sources:** {{source_count}}{{/multi_source}}

{{#snippet}}
{{snippet}}
{{/snippet}}

**Tags:** {{topics_joined}} {{#quality_score}}• **Score:** {{quality_score}}{{/quality_score}}

{{/articles}}

{{/topics}}

## Technical Details

### Source Performance

| Source Type | Success Rate | Articles |
|-------------|--------------|-----------|
| RSS Feeds | {{rss_feeds_ok}}/{{rss_feeds_total}} ({{rss_success_rate}}%) | {{rss_article_count}} |
| Twitter | {{twitter_accounts_ok}}/{{twitter_accounts_total}} ({{twitter_success_rate}}%) | {{twitter_article_count}} |
| Web Search | {{web_topics_ok}}/{{web_topics_total}} ({{web_success_rate}}%) | {{web_article_count}} |

### Processing Pipeline

1. **Collection**: {{original_count}} articles collected from all sources
2. **Multi-source Merging**: {{multi_source_count}} articles found in multiple sources
3. **Deduplication**: {{duplicates_removed}} duplicates removed
4. **Quality Scoring**: Articles scored and ranked
5. **Final Output**: {{final_count}} articles across {{topics_count}} topics

### Top Scoring Articles

{{#top_articles}}
- [{{title}}]({{link}}) - **{{quality_score}}** points
  - Source: {{source_name}} {{#priority}}⭐{{/priority}}
  - Topics: {{topics_joined}}
  {{#multi_source}}- **Multi-source** ({{source_count}} sources){{/multi_source}}

{{/top_articles}}

---

**Archive Location:** `{{archive_path}}`  
**Next Digest:** {{next_digest_time}}  
📊 **Data Sources:** RSS {{rss_count}} | Twitter {{twitter_count}} | Reddit {{reddit_count}} | Web {{web_count}} | GitHub {{github_count}} releases | After dedup: {{merged_count}} articles

**Generated by:** Tech News Digest on {{timestamp}}
```

## Markdown-Specific Features

- **Tables**: Source performance and metrics tables
- **Proper heading hierarchy**: H1 > H2 > H3 structure
- **GitHub-compatible**: Works with GitHub, GitLab, etc.
- **Rich metadata**: Technical details and processing info
- **Blockquotes**: Topic descriptions and summary
- **Badge-style indicators**: Stars for priority sources
- **Expandable sections**: Can add `<details>` tags for long content
- **Cross-references**: Internal links to sections

## Example Output

```markdown
# Tech Digest - 2026-02-15

> 28 articles from 109 sources | Generated 2026-02-15 10:00:00 UTC

## Summary

| Metric | Value |
|--------|--------|
| Sources | 109 (46 RSS, 44 Twitter, 19 GitHub, 4 Web) |
| Articles | 28 across 4 topics |
| Time Window | 48 hours |
| Quality Scoring | ✅ Multi-source detection, deduplication applied |

## 🧠 LLM / Large Models

> Large Language Models, foundation models, model releases, benchmarks, and breakthroughs in generative AI

### [OpenAI releases GPT-5 with breakthrough reasoning capabilities](https://openai.com/blog/gpt5-announcement)

**Source:** OpenAI Blog ⭐ • **Date:** Feb 15, 2026 09:00 UTC • **Sources:** 3

GPT-5 introduces revolutionary chain-of-thought reasoning, achieving human-level performance on complex mathematical proofs and scientific reasoning tasks. The model features a 10x improvement in logical consistency and can maintain coherent reasoning across 100+ step problems.

**Tags:** llm, ai-agent, frontier-tech • **Score:** 12.5

### [Meta's Llama 3.1 achieves new MMLU benchmarks](https://ai.meta.com/blog/llama-31-release)

**Source:** Meta AI Blog • **Date:** Feb 14, 2026 16:30 UTC

Meta's latest Llama 3.1 model sets new state-of-the-art results on the MMLU benchmark, scoring 89.2% across diverse academic subjects. The model is now available under the modified commercial license for enterprises.

**Tags:** llm • **Score:** 8.0

## 🤖 AI Agent

> Autonomous agents, agent frameworks, AI assistants, and agentic AI systems

### [AutoGPT v0.5 introduces autonomous code deployment](https://github.com/Significant-Gravitas/AutoGPT/releases)

**Source:** GitHub Release • **Date:** Feb 15, 2026 12:15 UTC

**Tags:** ai-agent • **Score:** 6.5

## 💰 Cryptocurrency

> Bitcoin, Ethereum, DeFi, NFTs, blockchain technology, and crypto market developments

### [Bitcoin reaches new ATH at $67,000 amid ETF approval](https://coindesk.com/markets/btc-ath-etf)

**Source:** CoinDesk ⭐ • **Date:** Feb 15, 2026 08:30 UTC • **Sources:** 2

Bitcoin surged to a new all-time high of $67,000 following the SEC's approval of multiple spot Bitcoin ETFs. Trading volume exceeded $10B in the first hour, with institutional demand driving the rally.

**Tags:** crypto • **Score:** 11.0

## Technical Details

### Source Performance

| Source Type | Success Rate | Articles |
|-------------|--------------|-----------|
| RSS Feeds | 42/46 (91.3%) | 18 |
| Twitter | 40/44 (90.9%) | 7 |
| Web Search | 4/4 (100%) | 3 |

### Processing Pipeline

1. **Collection**: 43 articles collected from all sources
2. **Multi-source Merging**: 8 articles found in multiple sources
3. **Deduplication**: 15 duplicates removed
4. **Quality Scoring**: Articles scored and ranked
5. **Final Output**: 28 articles across 4 topics

### Top Scoring Articles

- [OpenAI releases GPT-5 with breakthrough reasoning capabilities](https://openai.com/blog/gpt5-announcement) - **12.5** points
  - Source: OpenAI Blog ⭐
  - Topics: llm, ai-agent, frontier-tech
  - **Multi-source** (3 sources)

- [Bitcoin reaches new ATH at $67,000 amid ETF approval](https://coindesk.com/markets/btc-ath-etf) - **11.0** points
  - Source: CoinDesk ⭐
  - Topics: crypto
  - **Multi-source** (2 sources)

- [Anthropic Claude 4 now supports 1M token context window](https://anthropic.com/news/claude-4-context) - **9.5** points
  - Source: Anthropic Blog ⭐
  - Topics: llm, frontier-tech

---

**Archive Location:** `workspace/archive/tech-news-digest/daily-2026-02-15.md`  
**Next Digest:** 2026-02-16 07:00:00 UTC  
📊 **Data Sources:** RSS 285 | Twitter 67 | Reddit 45 | Web 60 | GitHub 29 releases | After dedup: 95 articles

**Generated by:** Tech News Digest on 2026-02-15 10:00:00 UTC
```

## Variables

All variables from the email template plus:

### Display Formatting
- `{{date_formatted}}` - Human-readable date (Feb 15, 2026 09:00 UTC)
- `{{topics_joined}}` - Comma-separated topic tags
- `{{rss_success_rate}}` / `{{twitter_success_rate}}` / `{{web_success_rate}}` - Success percentages
- `{{rss_article_count}}` / `{{twitter_article_count}}` / `{{web_article_count}}` - Articles per source type
- `{{duplicates_removed}}` - Number of duplicates found and removed

### Processing Stats
- `{{original_count}}` - Articles before deduplication
- `{{final_count}}` - Articles after processing
- `{{multi_source_count}}` - Articles from multiple sources
- `{{top_articles}}` - Array of highest-scoring articles (top 3-5)

## Extensions

### GitHub Features
```markdown
<details>
<summary>🔧 Click to expand technical details</summary>

<!-- Technical content here -->

</details>
```

### Mermaid Diagrams
```markdown
```mermaid
graph LR
    A[RSS Feeds] --> D[Merge & Score]
    B[Twitter API] --> D
    C[Web Search] --> D
    D --> E[Deduplicate]
    E --> F[Final Digest]
```
```

### Table of Contents
```markdown
## Table of Contents
- [🧠 LLM / Large Models](#-llm--large-models)
- [🤖 AI Agent](#-ai-agent)
- [💰 Cryptocurrency](#-cryptocurrency)
- [Technical Details](#technical-details)
```

### references/templates/telegram.md

# Tech Digest Telegram Template

Telegram-optimized format using HTML formatting for rich display.

## Template Structure

```html
🚀 <b>Tech Digest - {{DATE}}</b>

{{#topics}}
<b>{{emoji}} {{label}}</b>

{{#articles}}
▪️ <a href="{{link}}">{{title}}</a>
{{#summary}}   <i>{{summary}}</i>{{/summary}}
{{#multi_source}}   <code>[{{source_count}} sources]</code>{{/multi_source}}

{{/articles}}
{{/topics}}

━━━━━━━━━━━
📊 Data Sources: RSS {{rss_count}} | Twitter {{twitter_count}} | Reddit {{reddit_count}} | Web {{web_count}} | GitHub {{github_count}} releases | After dedup: {{merged_count}} articles
🤖 <i>Generated by <a href="https://github.com/draco-agent/tech-news-digest">tech-news-digest</a> v{{version}} | Powered by <a href="https://openclaw.ai">OpenClaw</a></i>
```

## Delivery

- **Default: DM** — Send to user via Telegram DM (not group) unless explicitly configured otherwise
- Use `message` tool with `channel=telegram` and `target` set to user chat ID for DM delivery

## Telegram-Specific Features

- **HTML parse mode**: Use `<b>`, `<i>`, `<a href>`, `<code>` tags
- **Inline links**: `<a href="url">title</a>` for clean clickable text
- **No markdown tables**: Use structured text instead
- **Character limit**: 4096 chars per message, split if needed
- **Emoji bullets**: `▪️` for items, topic emojis for headers
- **Bold headers**: `<b>` for section titles
- **Italic summaries**: `<i>` for brief descriptions
- **Separator**: `━━━━━━━━━━━` (full-width dash) for visual break
- **Silent send**: Use `silent=true` for non-urgent digests

## Example Output

```html
🚀 <b>Tech Digest - 2026-02-15</b>

<b>🧠 LLM / Large Models</b>

▪️ <a href="https://openai.com/blog/gpt5">OpenAI releases GPT-5 with breakthrough reasoning</a>
   <i>New architecture achieves 95% on MMLU, 2x faster inference</i>
   <code>[3 sources]</code>

▪️ <a href="https://ai.meta.com/blog/llama-31">Meta Llama 3.1 sets new benchmarks</a>
   <i>Open-source model closes gap with proprietary systems</i>

▪️ <a href="https://anthropic.com/news/claude-4">Anthropic Claude 4: 1M token context window</a>

<b>🤖 AI Agent</b>

▪️ <a href="https://github.com/AutoGPT/releases">AutoGPT v0.5: autonomous code deployment</a>
   <i>First agent framework with production CI/CD integration</i>

▪️ <a href="https://blog.langchain.dev/agents">LangChain production-ready agent framework</a>

<b>💰 Cryptocurrency</b>

▪️ <a href="https://coindesk.com/btc-ath">Bitcoin reaches $67,000 ATH amid ETF approval</a>
   <code>[2 sources]</code>

<b>📢 KOL Updates</b>

▪️ <b>Elon Musk</b> (@elonmusk) — Confirmed X's crypto trading feature
   <code>👁 2.1M | 💬 12.3K | 🔁 8.5K | ❤️ 49.8K</code>
   <a href="https://twitter.com/elonmusk/status/123456789">tweet</a>

▪️ <b>@saylor</b> — Valentine's BTC enthusiasm
   <code>👁 450K | 💬 1.2K | 🔁 3.1K | ❤️ 13K</code>
   <a href="https://twitter.com/saylor/status/987654321">tweet</a>

━━━━━━━━━━━
📊 Data Sources: RSS 285 | Twitter 67 | Reddit 45 | Web 60 | GitHub 29 releases | After dedup: 95 articles
🤖 <i>Generated by Tech News Digest</i>
```

## Variables

- `{{DATE}}` - Report date (YYYY-MM-DD format)
- `{{topics}}` - Array of topic objects
- `{{emoji}}` - Topic emoji
- `{{label}}` - Topic display name
- `{{articles}}` - Array of article objects per topic
- `{{title}}` - Article title
- `{{link}}` - Article URL
- `{{summary}}` - Brief one-line summary (optional)
- `{{multi_source}}` - Boolean, true if from multiple sources
- `{{source_count}}` - Number of sources
- `{{total_sources}}` - Total sources used
- `{{total_articles}}` - Total articles in digest

## Message Splitting Strategy

Telegram has a 4096 character limit per message. If the digest exceeds this:

1. **First message**: Header + first N topics that fit
2. **Subsequent messages**: Remaining topics, each prefixed with `(cont.)`
3. **Last message**: Fixed sections (KOL, Trending, Blog Picks) + footer

Split at topic boundaries to keep sections intact.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dinstein",
  "slug": "tech-news-digest",
  "displayName": "Tech News Digest",
  "latest": {
    "version": "3.6.2",
    "publishedAt": 1771741402415,
    "commit": "https://github.com/openclaw/skills/commit/0c5b4292aad1eabbd048a471e72bd288dc6eb722"
  },
  "history": [
    {
      "version": "3.6.0",
      "publishedAt": 1771657028561,
      "commit": "https://github.com/openclaw/skills/commit/56479f9b3b9e3384e88e82aaea6b11050b7d8a75"
    },
    {
      "version": "3.5.0",
      "publishedAt": 1771426030890,
      "commit": "https://github.com/openclaw/skills/commit/7962a00cf78f2e0227b9780ccf76b808e97d539e"
    },
    {
      "version": "3.4.10",
      "publishedAt": 1771375572449,
      "commit": "https://github.com/openclaw/skills/commit/8bf1566c582e4efea87220d3705669b0e06bf6d5"
    },
    {
      "version": "3.4.1",
      "publishedAt": 1771311620427,
      "commit": "https://github.com/openclaw/skills/commit/55963deae68897ebbf26cab189735a52f4073796"
    },
    {
      "version": "3.2.0",
      "publishedAt": 1771212614735,
      "commit": "https://github.com/openclaw/skills/commit/6ff1ee823d7985660f2bdc57b5b57b5b768fc031"
    },
    {
      "version": "2.6.1",
      "publishedAt": 1771200596796,
      "commit": "https://github.com/openclaw/skills/commit/48d2f89dca0fe06c07e2d916b4881fc23b16dac2"
    },
    {
      "version": "2.5.0",
      "publishedAt": 1771173974990,
      "commit": "https://github.com/openclaw/skills/commit/e6aab9edab0e7546ec11114adf4b49ccbe9abe6d"
    },
    {
      "version": "2.4.1",
      "publishedAt": 1771171338455,
      "commit": "https://github.com/openclaw/skills/commit/e8b98abd801555172a11544aba5e870f22bbd2d4"
    },
    {
      "version": "2.2.1",
      "publishedAt": 1771166187427,
      "commit": "https://github.com/openclaw/skills/commit/823986bb9ffd5471a26b0d92cb840296d34042bb"
    }
  ]
}
```

### config/defaults/sources.json

```json
{
  "_description": "Unified data sources configuration. RSS feeds, Twitter/X KOLs, and web search sources. Each source binds to topics and has enabled/priority fields.",
  "_updated": "2025-06-02",
  "_version": "2.5.0",
  "sources": [
    {
      "id": "simonwillison-rss",
      "type": "rss",
      "name": "Simon Willison",
      "url": "https://simonwillison.net/atom/everything/",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent",
        "frontier-tech"
      ],
      "note": "LLM/AI tooling, prolific blogger"
    },
    {
      "id": "garymarcus-rss",
      "type": "rss",
      "name": "Gary Marcus",
      "url": "https://garymarcus.substack.com/feed",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "frontier-tech"
      ],
      "note": "AI critic, industry analysis"
    },
    {
      "id": "huggingface-rss",
      "type": "rss",
      "name": "Hugging Face Blog",
      "url": "https://huggingface.co/blog/feed.xml",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent"
      ],
      "note": "Open source AI/ML"
    },
    {
      "id": "openai-rss",
      "type": "rss",
      "name": "OpenAI Blog",
      "url": "https://openai.com/blog/rss.xml",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent",
        "frontier-tech"
      ],
      "note": "Official OpenAI updates"
    },
    {
      "id": "sebas-rss",
      "type": "rss",
      "name": "Sebastian Raschka",
      "url": "https://magazine.sebastianraschka.com/feed",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "frontier-tech"
      ],
      "note": "LLM research and tutorials"
    },
    {
      "id": "lilian-rss",
      "type": "rss",
      "name": "Lil'Log (Lilian Weng)",
      "url": "https://lilianweng.github.io/index.xml",
      "enabled": true,
      "priority": false,
      "topics": [
        "llm",
        "frontier-tech"
      ],
      "note": "In-depth ML tutorials"
    },
    {
      "id": "gwern-rss",
      "type": "rss",
      "name": "Gwern",
      "url": "https://gwern.substack.com/feed",
      "enabled": true,
      "priority": false,
      "topics": [
        "llm",
        "frontier-tech"
      ],
      "note": "Deep AI/ML research essays"
    },
    {
      "id": "dwarkesh-rss",
      "type": "rss",
      "name": "Dwarkesh Patel",
      "url": "https://www.dwarkeshpatel.com/feed",
      "enabled": true,
      "priority": false,
      "topics": [
        "llm",
        "ai-agent"
      ],
      "note": "AI interviews and analysis"
    },
    {
      "id": "minimaxir-rss",
      "type": "rss",
      "name": "minimaxir (Max Woolf)",
      "url": "https://minimaxir.com/index.xml",
      "enabled": true,
      "priority": false,
      "topics": [
        "llm",
        "frontier-tech"
      ],
      "note": "LLM benchmarks and experiments"
    },
    {
      "id": "googleai-rss",
      "type": "rss",
      "name": "Google AI Blog",
      "url": "https://blog.google/technology/ai/rss/",
      "enabled": true,
      "priority": false,
      "topics": [
        "llm",
        "ai-agent",
        "frontier-tech"
      ],
      "note": "Google AI research"
    },
    {
      "id": "vitalik-rss",
      "type": "rss",
      "name": "Vitalik Buterin",
      "url": "https://vitalik.eth.limo/feed.xml",
      "enabled": true,
      "priority": true,
      "topics": [
        "crypto"
      ],
      "note": "Ethereum founder"
    },
    {
      "id": "coindesk-rss",
      "type": "rss",
      "name": "CoinDesk",
      "url": "https://www.coindesk.com/arc/outboundfeeds/rss/",
      "enabled": true,
      "priority": true,
      "topics": [
        "crypto"
      ],
      "note": "Major crypto news"
    },
    {
      "id": "theblock-rss",
      "type": "rss",
      "name": "The Block",
      "url": "https://www.theblock.co/rss.xml",
      "enabled": true,
      "priority": true,
      "topics": [
        "crypto"
      ],
      "note": "Crypto news"
    },
    {
      "id": "decrypt-rss",
      "type": "rss",
      "name": "Decrypt",
      "url": "https://decrypt.co/feed",
      "enabled": true,
      "priority": false,
      "topics": [
        "crypto"
      ],
      "note": "Crypto and web3 news"
    },
    {
      "id": "cointelegraph-rss",
      "type": "rss",
      "name": "Cointelegraph",
      "url": "https://cointelegraph.com/rss",
      "enabled": true,
      "priority": false,
      "topics": [
        "crypto"
      ],
      "note": "Crypto news and analysis"
    },
    {
      "id": "hn-rss",
      "type": "rss",
      "name": "Hacker News Frontpage",
      "url": "https://hnrss.org/frontpage",
      "enabled": true,
      "priority": true,
      "topics": [
        "frontier-tech"
      ],
      "note": "HN top stories"
    },
    {
      "id": "ars-rss",
      "type": "rss",
      "name": "Ars Technica",
      "url": "https://feeds.arstechnica.com/arstechnica/index",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "Tech news"
    },
    {
      "id": "techcrunch-rss",
      "type": "rss",
      "name": "TechCrunch",
      "url": "https://techcrunch.com/feed/",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "Startup and tech news"
    },
    {
      "id": "verge-rss",
      "type": "rss",
      "name": "The Verge",
      "url": "https://www.theverge.com/rss/index.xml",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "Tech news"
    },
    {
      "id": "krebs-rss",
      "type": "rss",
      "name": "Krebs on Security",
      "url": "https://krebsonsecurity.com/feed/",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "Cybersecurity"
    },
    {
      "id": "daringfireball-rss",
      "type": "rss",
      "name": "Daring Fireball",
      "url": "https://daringfireball.net/feeds/main",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "Apple/tech commentary"
    },
    {
      "id": "pg-rss",
      "type": "rss",
      "name": "Paul Graham",
      "url": "http://www.aaronsw.com/2002/feeds/pgessays.rss",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "Startups and tech essays"
    },
    {
      "id": "troyhunt-rss",
      "type": "rss",
      "name": "Troy Hunt",
      "url": "https://www.troyhunt.com/rss/",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "Security, HIBP"
    },
    {
      "id": "antirez-rss",
      "type": "rss",
      "name": "antirez",
      "url": "http://antirez.com/rss",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "Redis creator, systems"
    },
    {
      "id": "mitchellh-rss",
      "type": "rss",
      "name": "Mitchell Hashimoto",
      "url": "https://mitchellh.com/feed.xml",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "Ghostty, infrastructure"
    },
    {
      "id": "geohot-rss",
      "type": "rss",
      "name": "Geohot",
      "url": "https://geohot.github.io/blog/feed.xml",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech",
        "llm"
      ],
      "note": "tinygrad, AI infrastructure"
    },
    {
      "id": "ml-reddit-rss",
      "type": "rss",
      "name": "r/MachineLearning",
      "url": "https://www.reddit.com/r/MachineLearning/.rss",
      "enabled": true,
      "priority": false,
      "topics": [
        "llm",
        "frontier-tech"
      ],
      "note": "Reddit ML community"
    },
    {
      "id": "36kr-rss",
      "type": "rss",
      "name": "36氪",
      "url": "https://36kr.com/feed",
      "enabled": true,
      "priority": true,
      "topics": [
        "frontier-tech",
        "crypto"
      ],
      "note": "中文科技媒体"
    },
    {
      "id": "synced-rss",
      "type": "rss",
      "name": "机器之心 Synced",
      "url": "https://www.jiqizhixin.com/rss",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent",
        "frontier-tech"
      ],
      "note": "中文AI媒体"
    },
    {
      "id": "qbitai-rss",
      "type": "rss",
      "name": "量子位 QbitAI",
      "url": "https://www.qbitai.com/feed",
      "enabled": true,
      "priority": false,
      "topics": [
        "llm",
        "ai-agent"
      ],
      "note": "中文AI媒体 (may 403)"
    },
    {
      "id": "infoq-rss",
      "type": "rss",
      "name": "InfoQ 中文",
      "url": "https://www.infoq.cn/feed",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "技术社区"
    },
    {
      "id": "sama-twitter",
      "type": "twitter",
      "name": "Sam Altman (OpenAI CEO)",
      "handle": "sama",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent",
        "frontier-tech"
      ],
      "note": "OpenAI CEO"
    },
    {
      "id": "openai-twitter",
      "type": "twitter",
      "name": "OpenAI official",
      "handle": "OpenAI",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent",
        "frontier-tech"
      ],
      "note": "OpenAI official"
    },
    {
      "id": "anthropic-twitter",
      "type": "twitter",
      "name": "Anthropic official",
      "handle": "AnthropicAI",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent",
        "frontier-tech"
      ],
      "note": "Anthropic official"
    },
    {
      "id": "ylecun-twitter",
      "type": "twitter",
      "name": "Yann LeCun (Meta AI)",
      "handle": "ylecun",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "frontier-tech"
      ],
      "note": "Meta AI"
    },
    {
      "id": "mistral-twitter",
      "type": "twitter",
      "name": "Mistral AI official",
      "handle": "MistralAI",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "frontier-tech"
      ],
      "note": "Mistral AI official"
    },
    {
      "id": "deepmind-twitter",
      "type": "twitter",
      "name": "Google DeepMind official",
      "handle": "GoogleDeepMind",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "frontier-tech"
      ],
      "note": "Google DeepMind official"
    },
    {
      "id": "googleai-twitter",
      "type": "twitter",
      "name": "Google AI official",
      "handle": "GoogleAI",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent",
        "frontier-tech"
      ],
      "note": "Google AI official"
    },
    {
      "id": "xai-twitter",
      "type": "twitter",
      "name": "xAI official",
      "handle": "xai",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent",
        "frontier-tech"
      ],
      "note": "xAI official"
    },
    {
      "id": "karpathy-twitter",
      "type": "twitter",
      "name": "Andrej Karpathy",
      "handle": "karpathy",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent",
        "frontier-tech"
      ],
      "note": "AI researcher"
    },
    {
      "id": "andrewng-twitter",
      "type": "twitter",
      "name": "Andrew Ng",
      "handle": "AndrewYNg",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent"
      ],
      "note": "AI educator"
    },
    {
      "id": "jimfan-twitter",
      "type": "twitter",
      "name": "Jim Fan (NVIDIA)",
      "handle": "DrJimFan",
      "enabled": true,
      "priority": true,
      "topics": [
        "ai-agent",
        "frontier-tech"
      ],
      "note": "NVIDIA AI"
    },
    {
      "id": "hf-twitter",
      "type": "twitter",
      "name": "Hugging Face official",
      "handle": "huggingface",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent"
      ],
      "note": "Hugging Face official"
    },
    {
      "id": "langchain-twitter",
      "type": "twitter",
      "name": "LangChain official",
      "handle": "LangChain",
      "enabled": true,
      "priority": false,
      "topics": [
        "ai-agent"
      ],
      "note": "LangChain official"
    },
    {
      "id": "llamaindex-twitter",
      "type": "twitter",
      "name": "LlamaIndex official",
      "handle": "llama_index",
      "enabled": true,
      "priority": false,
      "topics": [
        "ai-agent"
      ],
      "note": "LlamaIndex official"
    },
    {
      "id": "emad-twitter",
      "type": "twitter",
      "name": "Emad Mostaque",
      "handle": "EMostaque",
      "enabled": true,
      "priority": false,
      "topics": [
        "llm",
        "frontier-tech"
      ],
      "note": "Stability AI"
    },
    {
      "id": "sebastian-twitter",
      "type": "twitter",
      "name": "Sebastian Raschka",
      "handle": "rasbt",
      "enabled": true,
      "priority": false,
      "topics": [
        "llm",
        "frontier-tech"
      ],
      "note": "AI researcher"
    },
    {
      "id": "vitalik-twitter",
      "type": "twitter",
      "name": "Vitalik Buterin (Ethereum)",
      "handle": "VitalikButerin",
      "enabled": true,
      "priority": true,
      "topics": [
        "crypto"
      ],
      "note": "Ethereum founder"
    },
    {
      "id": "cz-twitter",
      "type": "twitter",
      "name": "CZ (Binance)",
      "handle": "cz_binance",
      "enabled": true,
      "priority": true,
      "topics": [
        "crypto"
      ],
      "note": "Binance"
    },
    {
      "id": "brian-twitter",
      "type": "twitter",
      "name": "Brian Armstrong (Coinbase)",
      "handle": "brian_armstrong",
      "enabled": true,
      "priority": true,
      "topics": [
        "crypto"
      ],
      "note": "Coinbase"
    },
    {
      "id": "saylor-twitter",
      "type": "twitter",
      "name": "Michael Saylor (MicroStrategy)",
      "handle": "saylor",
      "enabled": true,
      "priority": true,
      "topics": [
        "crypto"
      ],
      "note": "MicroStrategy"
    },
    {
      "id": "pomp-twitter",
      "type": "twitter",
      "name": "Anthony Pompliano",
      "handle": "APompliano",
      "enabled": true,
      "priority": false,
      "topics": [
        "crypto"
      ],
      "note": "Crypto influencer"
    },
    {
      "id": "zachxbt-twitter",
      "type": "twitter",
      "name": "ZachXBT",
      "handle": "zachxbt",
      "enabled": true,
      "priority": false,
      "topics": [
        "crypto"
      ],
      "note": "on-chain investigator"
    },
    {
      "id": "wu-twitter",
      "type": "twitter",
      "name": "Wu Blockchain",
      "handle": "WuBlockchain",
      "enabled": true,
      "priority": true,
      "topics": [
        "crypto"
      ],
      "note": "吴说区块链"
    },
    {
      "id": "discus-twitter",
      "type": "twitter",
      "name": "神鱼 DiscusFish",
      "handle": "bitfish",
      "enabled": true,
      "priority": false,
      "topics": [
        "crypto"
      ],
      "note": "F2Pool/Cobo co-founder"
    },
    {
      "id": "mindao-twitter",
      "type": "twitter",
      "name": "Mindao",
      "handle": "mindaoyang",
      "enabled": true,
      "priority": false,
      "topics": [
        "crypto"
      ],
      "note": "dForce founder"
    },
    {
      "id": "herbert-twitter",
      "type": "twitter",
      "name": "Herbert",
      "handle": "herbertcrypto",
      "enabled": true,
      "priority": false,
      "topics": [
        "crypto"
      ],
      "note": "PANews founder"
    },
    {
      "id": "elon-twitter",
      "type": "twitter",
      "name": "Elon Musk",
      "handle": "elonmusk",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "Entrepreneur"
    },
    {
      "id": "sundar-twitter",
      "type": "twitter",
      "name": "Sundar Pichai",
      "handle": "sundarpichai",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "Google CEO"
    },
    {
      "id": "pmarca-twitter",
      "type": "twitter",
      "name": "Marc Andreessen",
      "handle": "pmarca",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech",
        "crypto"
      ],
      "note": "a16z"
    },
    {
      "id": "levie-twitter",
      "type": "twitter",
      "name": "Aaron Levie",
      "handle": "levie",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "Box CEO"
    },
    {
      "id": "satya-twitter",
      "type": "twitter",
      "name": "Satya Nadella",
      "handle": "satyanadella",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "Microsoft CEO"
    },
    {
      "id": "mit-tech-review-rss",
      "type": "rss",
      "name": "MIT Technology Review",
      "url": "https://www.technologyreview.com/feed",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent",
        "frontier-tech"
      ],
      "note": "AI policy + deep analysis"
    },
    {
      "id": "venturebeat-ai-rss",
      "type": "rss",
      "name": "VentureBeat AI",
      "url": "https://venturebeat.com/category/ai/feed/",
      "enabled": true,
      "priority": false,
      "topics": [
        "llm",
        "ai-agent"
      ],
      "note": "AI industry news"
    },
    {
      "id": "404media-rss",
      "type": "rss",
      "name": "404 Media",
      "url": "https://www.404media.co/rss",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "Independent tech investigative journalism"
    },
    {
      "id": "aisnakeoil-rss",
      "type": "rss",
      "name": "AI Snake Oil",
      "url": "https://aisnakeoil.substack.com/feed",
      "enabled": true,
      "priority": false,
      "topics": [
        "llm",
        "frontier-tech"
      ],
      "note": "Princeton professor, critical AI perspective"
    },
    {
      "id": "bytebytego-rss",
      "type": "rss",
      "name": "ByteByteGo",
      "url": "https://blog.bytebytego.com/feed",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "System design + engineering by Alex Xu"
    },
    {
      "id": "nvidia-ai-rss",
      "type": "rss",
      "name": "NVIDIA AI Blog",
      "url": "https://blogs.nvidia.com/feed/",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "frontier-tech"
      ],
      "note": "GPU/AI infrastructure"
    },
    {
      "id": "deepmind-rss",
      "type": "rss",
      "name": "Google DeepMind Blog",
      "url": "https://deepmind.google/blog/rss.xml",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "frontier-tech"
      ],
      "note": "Frontier AI research"
    },
    {
      "id": "producthunt-rss",
      "type": "rss",
      "name": "Product Hunt",
      "url": "https://www.producthunt.com/feed",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "New product discovery, AI tools"
    },
    {
      "id": "messari-rss",
      "type": "rss",
      "name": "Messari",
      "url": "https://messari.io/rss",
      "enabled": true,
      "priority": false,
      "topics": [
        "crypto"
      ],
      "note": "Crypto research reports"
    },
    {
      "id": "defiant-rss",
      "type": "rss",
      "name": "The Defiant",
      "url": "https://thedefiant.io/feed",
      "enabled": true,
      "priority": false,
      "topics": [
        "crypto"
      ],
      "note": "DeFi professional media"
    },
    {
      "id": "ifanr-rss",
      "type": "rss",
      "name": "爱范儿",
      "url": "https://www.ifanr.com/feed",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "Chinese tech product reviews"
    },
    {
      "id": "sspai-rss",
      "type": "rss",
      "name": "少数派",
      "url": "https://sspai.com/feed",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "Chinese productivity + tech depth"
    },
    {
      "id": "wired-rss",
      "type": "rss",
      "name": "Wired",
      "url": "https://www.wired.com/feed/rss",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "Tech culture deep reporting"
    },
    {
      "id": "ieee-spectrum-rss",
      "type": "rss",
      "name": "IEEE Spectrum",
      "url": "https://spectrum.ieee.org/feeds/feed.rss",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "Engineering + frontier tech authority"
    },
    {
      "id": "rowancheung-twitter",
      "type": "twitter",
      "name": "Rowan Cheung (The Rundown AI)",
      "handle": "rowancheung",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent"
      ],
      "note": "AI newsletter founder, 567K followers"
    },
    {
      "id": "yudkowsky-twitter",
      "type": "twitter",
      "name": "Eliezer Yudkowsky",
      "handle": "ESYudkowsky",
      "enabled": true,
      "priority": false,
      "topics": [
        "llm",
        "frontier-tech"
      ],
      "note": "AI safety pioneer"
    },
    {
      "id": "demis-twitter",
      "type": "twitter",
      "name": "Demis Hassabis (DeepMind CEO)",
      "handle": "demishassabis",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "frontier-tech"
      ],
      "note": "DeepMind CEO, Nobel laureate"
    },
    {
      "id": "dario-twitter",
      "type": "twitter",
      "name": "Dario Amodei (Anthropic CEO)",
      "handle": "DarioAmodei",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent"
      ],
      "note": "Anthropic CEO"
    },
    {
      "id": "hwchase-twitter",
      "type": "twitter",
      "name": "Harrison Chase (LangChain)",
      "handle": "hwchase17",
      "enabled": true,
      "priority": true,
      "topics": [
        "ai-agent"
      ],
      "note": "LangChain founder, Agent ecosystem"
    },
    {
      "id": "swyx-twitter",
      "type": "twitter",
      "name": "Swyx",
      "handle": "swyx",
      "enabled": true,
      "priority": false,
      "topics": [
        "llm",
        "ai-agent"
      ],
      "note": "AI Engineer community, Latent Space podcast"
    },
    {
      "id": "erikbryn-twitter",
      "type": "twitter",
      "name": "Erik Brynjolfsson",
      "handle": "erikbryn",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "Stanford Digital Economy Lab"
    },
    {
      "id": "balaji-twitter",
      "type": "twitter",
      "name": "Balaji Srinivasan",
      "handle": "balaji",
      "enabled": true,
      "priority": true,
      "topics": [
        "crypto",
        "frontier-tech"
      ],
      "note": "Former Coinbase CTO, macro thinker"
    },
    {
      "id": "cobie-twitter",
      "type": "twitter",
      "name": "Cobie",
      "handle": "cobie",
      "enabled": true,
      "priority": false,
      "topics": [
        "crypto"
      ],
      "note": "Influential independent crypto analyst"
    },
    {
      "id": "hsaka-twitter",
      "type": "twitter",
      "name": "Hsaka",
      "handle": "HsakaTrades",
      "enabled": true,
      "priority": false,
      "topics": [
        "crypto"
      ],
      "note": "Crypto trading analysis"
    },
    {
      "id": "cochran-twitter",
      "type": "twitter",
      "name": "Adam Cochran",
      "handle": "adamscochran",
      "enabled": true,
      "priority": false,
      "topics": [
        "crypto"
      ],
      "note": "Cinneamhain Ventures, on-chain analysis"
    },
    {
      "id": "lcermak-twitter",
      "type": "twitter",
      "name": "Larry Cermak",
      "handle": "lawmaster",
      "enabled": true,
      "priority": false,
      "topics": [
        "crypto"
      ],
      "note": "The Block research director"
    },
    {
      "id": "pytorch-github",
      "type": "github",
      "name": "PyTorch",
      "repo": "pytorch/pytorch",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "frontier-tech"
      ],
      "note": "Leading deep learning framework from Meta"
    },
    {
      "id": "transformers-github",
      "type": "github",
      "name": "Hugging Face Transformers",
      "repo": "huggingface/transformers",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm"
      ],
      "note": "State-of-the-art transformer models library"
    },
    {
      "id": "langchain-github",
      "type": "github",
      "name": "LangChain",
      "repo": "langchain-ai/langchain",
      "enabled": true,
      "priority": true,
      "topics": [
        "ai-agent"
      ],
      "note": "Framework for building LLM applications"
    },
    {
      "id": "llamaindex-github",
      "type": "github",
      "name": "LlamaIndex",
      "repo": "run-llama/llama_index",
      "enabled": true,
      "priority": false,
      "topics": [
        "ai-agent"
      ],
      "note": "Data framework for LLM applications"
    },
    {
      "id": "ollama-github",
      "type": "github",
      "name": "Ollama",
      "repo": "ollama/ollama",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm"
      ],
      "note": "Run LLMs locally with ease"
    },
    {
      "id": "vllm-github",
      "type": "github",
      "name": "vLLM",
      "repo": "vllm-project/vllm",
      "enabled": true,
      "priority": false,
      "topics": [
        "llm"
      ],
      "note": "High-throughput LLM inference engine"
    },
    {
      "id": "openai-python-github",
      "type": "github",
      "name": "OpenAI Python SDK",
      "repo": "openai/openai-python",
      "enabled": true,
      "priority": false,
      "topics": [
        "llm"
      ],
      "note": "Official OpenAI Python client library"
    },
    {
      "id": "anthropic-sdk-github",
      "type": "github",
      "name": "Anthropic SDK",
      "repo": "anthropics/anthropic-sdk-python",
      "enabled": true,
      "priority": false,
      "topics": [
        "llm"
      ],
      "note": "Official Anthropic Python SDK"
    },
    {
      "id": "crewai-github",
      "type": "github",
      "name": "CrewAI",
      "repo": "crewAIInc/crewAI",
      "enabled": true,
      "priority": false,
      "topics": [
        "ai-agent"
      ],
      "note": "Multi-agent AI collaboration framework"
    },
    {
      "id": "autogen-github",
      "type": "github",
      "name": "AutoGen",
      "repo": "microsoft/autogen",
      "enabled": true,
      "priority": false,
      "topics": [
        "ai-agent"
      ],
      "note": "Multi-agent conversation framework from Microsoft"
    },
    {
      "id": "dify-github",
      "type": "github",
      "name": "Dify",
      "repo": "langgenius/dify",
      "enabled": true,
      "priority": false,
      "topics": [
        "ai-agent"
      ],
      "note": "LLM app development platform"
    },
    {
      "id": "openclaw-github",
      "type": "github",
      "name": "OpenClaw",
      "repo": "openclaw/openclaw",
      "enabled": true,
      "priority": true,
      "topics": [
        "ai-agent"
      ],
      "note": "Open source AI assistant platform"
    },
    {
      "id": "go-ethereum-github",
      "type": "github",
      "name": "go-ethereum (Geth)",
      "repo": "ethereum/go-ethereum",
      "enabled": true,
      "priority": true,
      "topics": [
        "crypto"
      ],
      "note": "Official Go implementation of Ethereum"
    },
    {
      "id": "solidity-github",
      "type": "github",
      "name": "Solidity",
      "repo": "ethereum/solidity",
      "enabled": true,
      "priority": false,
      "topics": [
        "crypto"
      ],
      "note": "Ethereum smart contract programming language"
    },
    {
      "id": "foundry-github",
      "type": "github",
      "name": "Foundry",
      "repo": "foundry-rs/foundry",
      "enabled": true,
      "priority": false,
      "topics": [
        "crypto"
      ],
      "note": "Fast, portable and modular Ethereum toolkit"
    },
    {
      "id": "eips-github",
      "type": "github",
      "name": "Ethereum EIPs",
      "repo": "ethereum/EIPs",
      "enabled": true,
      "priority": true,
      "topics": [
        "crypto"
      ],
      "note": "Ethereum Improvement Proposals repository"
    },
    {
      "id": "linux-github",
      "type": "github",
      "name": "Linux Kernel",
      "repo": "torvalds/linux",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "Linux kernel source code maintained by Linus Torvalds"
    },
    {
      "id": "rust-github",
      "type": "github",
      "name": "Rust",
      "repo": "rust-lang/rust",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "The Rust programming language compiler and standard library"
    },
    {
      "id": "agno-github",
      "type": "github",
      "name": "Agno",
      "repo": "agno-agi/agno",
      "enabled": true,
      "priority": true,
      "topics": [
        "ai-agent"
      ],
      "note": "Lightweight AI agent framework"
    },
    {
      "id": "bensbites-rss",
      "type": "rss",
      "name": "Ben's Bites",
      "url": "https://www.bensbites.com/feed",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent"
      ]
    },
    {
      "id": "the-decoder-rss",
      "type": "rss",
      "name": "The Decoder",
      "url": "https://the-decoder.com/feed/",
      "enabled": true,
      "priority": false,
      "topics": [
        "llm",
        "ai-agent"
      ]
    },
    {
      "id": "a16zcrypto-rss",
      "type": "rss",
      "name": "a16z Crypto",
      "url": "https://a16zcrypto.substack.com/feed",
      "enabled": true,
      "priority": true,
      "topics": [
        "crypto"
      ]
    },
    {
      "id": "bankless-rss",
      "type": "rss",
      "name": "Bankless",
      "url": "https://newsletter.banklesshq.com/feed",
      "enabled": true,
      "priority": true,
      "topics": [
        "crypto"
      ]
    },
    {
      "id": "twitter-clementdelangue",
      "type": "twitter",
      "name": "Clement Delangue",
      "handle": "ClementDelangue",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent"
      ]
    },
    {
      "id": "twitter-gaborhm",
      "type": "twitter",
      "name": "Greg Brockman",
      "handle": "GregBrockman",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent"
      ]
    },
    {
      "id": "twitter-zuck",
      "type": "twitter",
      "name": "Mark Zuckerberg",
      "handle": "finkd",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent"
      ]
    },
    {
      "id": "github-mcp-servers",
      "type": "github",
      "name": "MCP Servers",
      "repo": "modelcontextprotocol/servers",
      "enabled": true,
      "priority": true,
      "topics": [
        "ai-agent"
      ]
    },
    {
      "id": "github-deepseek-v3",
      "type": "github",
      "name": "DeepSeek V3",
      "repo": "deepseek-ai/DeepSeek-V3",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm"
      ]
    },
    {
      "id": "github-meta-llama",
      "type": "github",
      "name": "Meta Llama",
      "repo": "meta-llama/llama-models",
      "enabled": true,
      "priority": true,
      "topics": [
        "llm"
      ]
    },
    {
      "id": "reddit-machinelearning",
      "type": "reddit",
      "name": "r/MachineLearning",
      "subreddit": "MachineLearning",
      "sort": "hot",
      "limit": 25,
      "min_score": 50,
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent"
      ]
    },
    {
      "id": "reddit-localllama",
      "type": "reddit",
      "name": "r/LocalLLaMA",
      "subreddit": "LocalLLaMA",
      "sort": "hot",
      "limit": 25,
      "min_score": 30,
      "enabled": true,
      "priority": false,
      "topics": [
        "llm"
      ]
    },
    {
      "id": "reddit-cryptocurrency",
      "type": "reddit",
      "name": "r/CryptoCurrency",
      "subreddit": "CryptoCurrency",
      "sort": "hot",
      "limit": 25,
      "min_score": 50,
      "enabled": true,
      "priority": true,
      "topics": [
        "crypto"
      ]
    },
    {
      "id": "reddit-artificial",
      "type": "reddit",
      "name": "r/artificial",
      "subreddit": "artificial",
      "sort": "hot",
      "limit": 25,
      "min_score": 30,
      "enabled": true,
      "priority": false,
      "topics": [
        "llm",
        "ai-agent"
      ]
    },
    {
      "id": "reddit-ethereum",
      "type": "reddit",
      "name": "r/ethereum",
      "subreddit": "ethereum",
      "sort": "hot",
      "limit": 25,
      "min_score": 30,
      "enabled": true,
      "priority": false,
      "topics": [
        "crypto"
      ]
    },
    {
      "id": "reddit-chatgpt",
      "type": "reddit",
      "name": "r/ChatGPT",
      "subreddit": "ChatGPT",
      "sort": "hot",
      "limit": 25,
      "min_score": 50,
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent"
      ]
    },
    {
      "id": "reddit-singularity",
      "type": "reddit",
      "name": "r/singularity",
      "subreddit": "singularity",
      "sort": "hot",
      "limit": 25,
      "min_score": 50,
      "enabled": true,
      "priority": false,
      "topics": [
        "llm"
      ]
    },
    {
      "id": "reddit-openai",
      "type": "reddit",
      "name": "r/OpenAI",
      "subreddit": "OpenAI",
      "sort": "hot",
      "limit": 25,
      "min_score": 50,
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent"
      ]
    },
    {
      "id": "reddit-bitcoin",
      "type": "reddit",
      "name": "r/Bitcoin",
      "subreddit": "Bitcoin",
      "sort": "hot",
      "limit": 25,
      "min_score": 50,
      "enabled": true,
      "priority": true,
      "topics": [
        "crypto"
      ]
    },
    {
      "id": "reddit-programming",
      "type": "reddit",
      "name": "r/programming",
      "subreddit": "programming",
      "sort": "hot",
      "limit": 25,
      "min_score": 50,
      "enabled": true,
      "priority": false,
      "topics": [
        "llm",
        "ai-agent",
        "crypto"
      ]
    },
    {
      "id": "reddit-anthropic",
      "type": "reddit",
      "name": "r/Anthropic",
      "subreddit": "Anthropic",
      "sort": "hot",
      "limit": 25,
      "min_score": 30,
      "enabled": true,
      "priority": true,
      "topics": [
        "llm",
        "ai-agent"
      ]
    },
    {
      "id": "reddit-defi",
      "type": "reddit",
      "name": "r/defi",
      "subreddit": "defi",
      "sort": "hot",
      "limit": 25,
      "min_score": 30,
      "enabled": true,
      "priority": false,
      "topics": [
        "crypto"
      ]
    },
    {
      "id": "reddit-experienceddevs",
      "type": "reddit",
      "name": "r/ExperiencedDevs",
      "subreddit": "ExperiencedDevs",
      "sort": "hot",
      "limit": 25,
      "min_score": 50,
      "enabled": true,
      "priority": false,
      "topics": [
        "llm",
        "ai-agent"
      ]
    },
    {
      "id": "openclaw-twitter",
      "type": "twitter",
      "name": "OpenClaw",
      "handle": "OpenClawAI",
      "enabled": true,
      "priority": true,
      "topics": [
        "ai-agent"
      ],
      "note": "Official OpenClaw account"
    },
    {
      "id": "steipete-twitter",
      "type": "twitter",
      "name": "Peter Steinberger",
      "handle": "steipete",
      "enabled": true,
      "priority": true,
      "topics": [
        "ai-agent",
        "frontier-tech"
      ],
      "note": "OpenClaw creator, now at OpenAI"
    },
    {
      "id": "mem0-github",
      "type": "github",
      "repo": "mem0ai/mem0",
      "name": "Mem0",
      "enabled": true,
      "priority": false,
      "topics": [
        "ai-agent"
      ],
      "note": "Memory layer for AI agents"
    },
    {
      "id": "openviking-github",
      "type": "github",
      "repo": "volcengine/OpenViking",
      "name": "OpenViking",
      "enabled": true,
      "priority": false,
      "topics": [
        "llm"
      ],
      "note": "Volcengine/ByteDance open-source LLM"
    },
    {
      "id": "moltworker-github",
      "type": "github",
      "name": "Cloudflare MoltWorker",
      "repo": "cloudflare/moltworker",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "Cloudflare MoltWorker project"
    },
    {
      "id": "picoclaw-github",
      "type": "github",
      "name": "Sipeed PicoClaw",
      "repo": "sipeed/picoclaw",
      "enabled": true,
      "priority": false,
      "topics": [
        "frontier-tech"
      ],
      "note": "Sipeed PicoClaw embedded AI project"
    },
    {
      "id": "nanobot-github",
      "type": "github",
      "name": "HKUDS NanoBot",
      "repo": "HKUDS/nanobot",
      "enabled": true,
      "priority": false,
      "topics": [
        "ai-agent"
      ],
      "note": "HKUDS NanoBot AI agent project"
    }
  ]
}
```

### config/defaults/topics.json

```json
{
  "_description": "Enhanced topic definitions for tech digest. Each topic defines a report section with search queries, filters, and display preferences.",
  "_updated": "2026-02-15",
  "_version": "2.5.0",
  "topics": [
    {
      "id": "llm",
      "emoji": "🧠",
      "label": "LLM / Large Models",
      "description": "Large Language Models, foundation models, model releases, benchmarks, and breakthroughs in generative AI",
      "search": {
        "queries": ["LLM latest news", "large language model breakthroughs", "大模型最新动态", "GPT Claude Gemini updates"],
        "twitter_queries": ["GPT-5", "Claude", "大模型"],
        "must_include": ["LLM", "large language model", "foundation model", "language model", "大模型"],
        "exclude": ["tutorial", "how to use", "beginner guide"]
      },
      "display": {
        "max_items": 8,
        "style": "detailed"
      }
    },
    {
      "id": "ai-agent",
      "emoji": "🤖",
      "label": "AI Agent",
      "description": "Autonomous agents, agent frameworks, AI assistants, and agentic AI systems",
      "search": {
        "queries": ["AI Agent latest developments", "autonomous agent framework", "AI assistant breakthrough"],
        "twitter_queries": ["AI agent", "autonomous agent", "AI 智能体"],
        "must_include": ["AI agent", "autonomous agent", "agent framework", "agentic", "multi-agent"],
        "exclude": ["game agent", "travel agent"]
      },
      "display": {
        "max_items": 6,
        "style": "compact"
      }
    },
    {
      "id": "crypto",
      "emoji": "💰",
      "label": "Cryptocurrency",
      "description": "Bitcoin, Ethereum, DeFi, NFTs, blockchain technology, and crypto market developments",
      "search": {
        "queries": ["cryptocurrency bitcoin ethereum latest news", "加密货币最新新闻", "DeFi breakthrough", "blockchain development"],
        "twitter_queries": ["Bitcoin", "Ethereum", "加密货币"],
        "must_include": ["crypto", "bitcoin", "ethereum", "blockchain", "DeFi", "NFT", "web3"],
        "exclude": ["scam", "pump dump", "get rich quick"]
      },
      "display": {
        "max_items": 6,
        "style": "compact"
      }
    },
    {
      "id": "frontier-tech",
      "emoji": "🔬",
      "label": "Frontier Tech",
      "description": "Cutting-edge technology, research breakthroughs, quantum computing, biotech, and emerging technologies",
      "search": {
        "queries": ["artificial intelligence breakthroughs", "frontier technology latest", "quantum computing progress", "biotech breakthrough"],
        "twitter_queries": ["AI breakthrough", "量子计算", "机器人"],
        "must_include": ["breakthrough", "research", "technology", "innovation", "quantum", "biotech", "robotics"],
        "exclude": ["rumor", "speculation", "unverified"]
      },
      "display": {
        "max_items": 8,
        "style": "detailed"
      }
    }
  ]
}
```

### config/schema.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Tech Digest Configuration Schema",
  "version": "2.5.0",
  "definitions": {
    "source": {
      "type": "object",
      "required": ["id", "type", "name", "enabled", "priority", "topics"],
      "properties": {
        "id": {
          "type": "string",
          "description": "Unique identifier for the source"
        },
        "type": {
          "type": "string",
          "enum": ["rss", "twitter", "web", "github", "reddit"],
          "description": "Source type"
        },
        "name": {
          "type": "string",
          "description": "Human-readable source name"
        },
        "enabled": {
          "type": "boolean",
          "description": "Whether this source is active"
        },
        "priority": {
          "type": "boolean", 
          "description": "High-priority sources are fetched first and scored higher"
        },
        "topics": {
          "type": "array",
          "items": {
            "type": "string"
          },
          "description": "Topic IDs this source contributes to"
        },
        "note": {
          "type": "string",
          "description": "Optional description or note"
        },
        "url": {
          "type": "string",
          "format": "uri",
          "description": "RSS feed URL (required for type=rss)"
        },
        "handle": {
          "type": "string",
          "description": "Twitter handle without @ (required for type=twitter)"
        },
        "repo": {
          "type": "string",
          "pattern": "^[a-zA-Z0-9._-]+/[a-zA-Z0-9._-]+$",
          "description": "GitHub repository in owner/repo format (required for type=github)"
        }
      },
      "allOf": [
        {
          "if": {
            "properties": { "type": { "const": "rss" } }
          },
          "then": {
            "required": ["url"]
          }
        },
        {
          "if": {
            "properties": { "type": { "const": "twitter" } }
          },
          "then": {
            "required": ["handle"]
          }
        },
        {
          "if": {
            "properties": { "type": { "const": "github" } }
          },
          "then": {
            "required": ["repo"]
          }
        }
      ]
    },
    "topic": {
      "type": "object",
      "required": ["id", "emoji", "label", "description", "search", "display"],
      "properties": {
        "id": {
          "type": "string",
          "description": "Unique topic identifier"
        },
        "emoji": {
          "type": "string",
          "description": "Topic emoji for display"
        },
        "label": {
          "type": "string",
          "description": "Topic display name"
        },
        "description": {
          "type": "string",
          "description": "Topic description"
        },
        "search": {
          "type": "object",
          "required": ["queries"],
          "properties": {
            "queries": {
              "type": "array",
              "items": {
                "type": "string"
              },
              "description": "Search queries for web search"
            },
            "must_include": {
              "type": "array",
              "items": {
                "type": "string"
              },
              "description": "Keywords that must be present"
            },
            "exclude": {
              "type": "array",
              "items": {
                "type": "string"
              },
              "description": "Keywords to exclude"
            }
          }
        },
        "display": {
          "type": "object",
          "required": ["max_items"],
          "properties": {
            "max_items": {
              "type": "integer",
              "minimum": 1,
              "description": "Maximum items to show for this topic"
            },
            "style": {
              "type": "string",
              "enum": ["compact", "detailed"],
              "description": "Display style"
            }
          }
        }
      }
    }
  },
  "type": "object",
  "properties": {
    "sources": {
      "type": "object",
      "properties": {
        "sources": {
          "type": "array",
          "items": {
            "$ref": "#/definitions/source"
          }
        }
      }
    },
    "topics": {
      "type": "object",
      "properties": {
        "topics": {
          "type": "array",
          "items": {
            "$ref": "#/definitions/topic"
          }
        }
      }
    }
  }
}
```

### requirements.txt

```text
# Tech Digest Python Dependencies
# Install with: pip install -r requirements.txt

# RSS parsing (optional, will fallback to regex if not available)
feedparser>=6.0.0

# JSON Schema validation (optional)
jsonschema>=4.0.0

# Standard library modules used:
# - json
# - urllib.request
# - urllib.parse
# - urllib.error
# - concurrent.futures
# - datetime
# - pathlib
# - argparse
# - logging
# - tempfile
# - difflib
# - re
# - time
# - sys
# - os

# Note: All scripts are designed to work with Python 3.8+ standard library only.
# The optional dependencies above enhance functionality but are not required.
```

### scripts/config_loader.py

```python
#!/usr/bin/env python3
"""
Configuration overlay loader for tech-news-digest.

Handles loading and merging of default configurations with optional user overlays.
Supports sources.json and topics.json with overlay logic for customization.
"""

import json
import logging
from pathlib import Path
from typing import Dict, List, Optional, Any

logger = logging.getLogger(__name__)


def load_merged_sources(defaults_dir: Path, config_dir: Optional[Path] = None) -> List[Dict[str, Any]]:
    """
    Load and merge sources from defaults and optional user config overlay.
    
    Args:
        defaults_dir: Path to default configuration directory (skill defaults)
        config_dir: Optional path to user configuration directory (overlay)
    
    Returns:
        List of merged source configurations
        
    Merge Logic:
        1. Load defaults/sources.json as base
        2. If config_dir provided and has sources.json, load user overlay
        3. For each user source:
           - If id matches default source: user version completely replaces default
           - If id is new: append to list
           - If user source has "enabled": false: disable matching default source
    """
    defaults_path = defaults_dir / "sources.json"
    
    # Load default sources
    try:
        with open(defaults_path, 'r', encoding='utf-8') as f:
            defaults_data = json.load(f)
        default_sources = defaults_data.get("sources", [])
        logger.debug(f"Loaded {len(default_sources)} default sources from {defaults_path}")
    except FileNotFoundError:
        raise FileNotFoundError(f"Default sources config not found: {defaults_path}")
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON in default sources config: {e}")
    
    # If no user config directory specified, return defaults only
    if config_dir is None:
        return default_sources
        
    config_path = config_dir / "sources.json"
    
    # Try to load user overlay
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config_data = json.load(f)
        user_sources = config_data.get("sources", [])
        logger.debug(f"Loaded {len(user_sources)} user sources from {config_path}")
    except FileNotFoundError:
        logger.debug(f"No user sources config found at {config_path}, using defaults only")
        return default_sources
    except json.JSONDecodeError as e:
        logger.warning(f"Invalid JSON in user sources config {config_path}: {e}, using defaults only")
        return default_sources
    
    # Merge logic: create lookup by id for efficient merging
    merged_sources = {}
    
    # Start with all default sources
    for source in default_sources:
        source_id = source.get("id")
        if source_id:
            merged_sources[source_id] = source.copy()
    
    # Apply user overlay
    for user_source in user_sources:
        source_id = user_source.get("id")
        if not source_id:
            continue
            
        if source_id in merged_sources:
            # User source overrides default completely
            if user_source.get("enabled") is False:
                # User explicitly disables this source
                merged_sources[source_id]["enabled"] = False
                logger.debug(f"User disabled source: {source_id}")
            else:
                # User replaces entire source config
                merged_sources[source_id] = user_source.copy()
                logger.debug(f"User overrode source: {source_id}")
        else:
            # New user source, append
            merged_sources[source_id] = user_source.copy()
            logger.debug(f"User added new source: {source_id}")
    
    # Convert back to list, maintaining order (defaults first, then user additions)
    result = []
    
    # Add default sources (potentially overridden)
    for source in default_sources:
        source_id = source.get("id")
        if source_id and source_id in merged_sources:
            result.append(merged_sources[source_id])
    
    # Add new user sources
    for user_source in user_sources:
        source_id = user_source.get("id")
        if source_id and source_id not in [s.get("id") for s in default_sources]:
            result.append(merged_sources[source_id])
    
    logger.info(f"Merged configuration: {len(default_sources)} defaults + {len(user_sources)} user = {len(result)} total sources")
    return result


def load_merged_topics(defaults_dir: Path, config_dir: Optional[Path] = None) -> List[Dict[str, Any]]:
    """
    Load and merge topics from defaults and optional user config overlay.
    
    Args:
        defaults_dir: Path to default configuration directory (skill defaults)
        config_dir: Optional path to user configuration directory (overlay)
    
    Returns:
        List of merged topic configurations
        
    Merge Logic:
        1. Load defaults/topics.json as base
        2. If config_dir provided and has topics.json, load user overlay
        3. For each user topic:
           - If id matches default topic: user version completely replaces default
           - If id is new: append to list
    """
    defaults_path = defaults_dir / "topics.json"
    
    # Load default topics
    try:
        with open(defaults_path, 'r', encoding='utf-8') as f:
            defaults_data = json.load(f)
        default_topics = defaults_data.get("topics", [])
        logger.debug(f"Loaded {len(default_topics)} default topics from {defaults_path}")
    except FileNotFoundError:
        raise FileNotFoundError(f"Default topics config not found: {defaults_path}")
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON in default topics config: {e}")
    
    # If no user config directory specified, return defaults only
    if config_dir is None:
        return default_topics
        
    config_path = config_dir / "topics.json"
    
    # Try to load user overlay
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config_data = json.load(f)
        user_topics = config_data.get("topics", [])
        logger.debug(f"Loaded {len(user_topics)} user topics from {config_path}")
    except FileNotFoundError:
        logger.debug(f"No user topics config found at {config_path}, using defaults only")
        return default_topics
    except json.JSONDecodeError as e:
        logger.warning(f"Invalid JSON in user topics config {config_path}: {e}, using defaults only")
        return default_topics
    
    # Merge logic: create lookup by id for efficient merging
    merged_topics = {}
    
    # Start with all default topics
    for topic in default_topics:
        topic_id = topic.get("id")
        if topic_id:
            merged_topics[topic_id] = topic.copy()
    
    # Apply user overlay
    for user_topic in user_topics:
        topic_id = user_topic.get("id")
        if not topic_id:
            continue
            
        if topic_id in merged_topics:
            # User topic overrides default completely
            merged_topics[topic_id] = user_topic.copy()
            logger.debug(f"User overrode topic: {topic_id}")
        else:
            # New user topic, append
            merged_topics[topic_id] = user_topic.copy()
            logger.debug(f"User added new topic: {topic_id}")
    
    # Convert back to list, maintaining order (defaults first, then user additions)
    result = []
    
    # Add default topics (potentially overridden)
    for topic in default_topics:
        topic_id = topic.get("id")
        if topic_id and topic_id in merged_topics:
            result.append(merged_topics[topic_id])
    
    # Add new user topics
    for user_topic in user_topics:
        topic_id = user_topic.get("id")
        if topic_id and topic_id not in [t.get("id") for t in default_topics]:
            result.append(merged_topics[topic_id])
    
    logger.info(f"Merged topics: {len(default_topics)} defaults + {len(user_topics)} user = {len(result)} total topics")
    return result


```

### scripts/fetch-github.py

```python
#!/usr/bin/env python3
"""
Fetch GitHub releases from unified sources configuration.

Reads sources.json, filters GitHub sources, fetches releases in parallel with retry
mechanism, and outputs structured JSON with releases tagged by topics.

Usage:
    python3 fetch-github.py [--config CONFIG_DIR] [--hours 48] [--output FILE] [--verbose]
"""

import json
import re
import sys
import os
import argparse
import logging
import time
import tempfile
from datetime import datetime, timedelta, timezone
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.request import urlopen, Request
from urllib.error import HTTPError
from pathlib import Path
from typing import Dict, List, Any, Optional

TIMEOUT = 30
MAX_WORKERS = 10
MAX_RELEASES_PER_REPO = 20
RETRY_COUNT = 2
RETRY_DELAY = 2.0  # seconds
GITHUB_CACHE_PATH = "/tmp/tech-news-digest-github-cache.json"
GITHUB_CACHE_TTL_HOURS = 24


def _b64url(data: bytes) -> str:
    """Base64url encode without padding."""
    import base64
    return base64.urlsafe_b64encode(data).rstrip(b'=').decode()


def _generate_github_app_token(app_id: str, install_id: str, key_file: str) -> str:
    """Generate a GitHub App installation token using JWT (RS256 via openssl).
    
    No external scripts or pip dependencies required — uses openssl CLI for RSA signing.
    Returns the token string, or empty string on failure.
    """
    import subprocess as _sp

    with open(key_file) as f:
        private_key = f.read()

    # Build JWT
    now = int(time.time())
    header = _b64url(json.dumps({"alg": "RS256", "typ": "JWT"}).encode())
    payload = _b64url(json.dumps({"iat": now - 60, "exp": now + 600, "iss": app_id}).encode())
    signing_input = f"{header}.{payload}"

    # Sign with openssl (avoids needing PyJWT/cryptography)
    with tempfile.NamedTemporaryFile(mode='w', suffix='.pem', delete=False) as f:
        f.write(private_key)
        tmp_key = f.name
    try:
        result = _sp.run(
            ['openssl', 'dgst', '-sha256', '-sign', tmp_key],
            input=signing_input.encode(), capture_output=True, timeout=10,
        )
        if result.returncode != 0:
            logging.debug(f"openssl sign failed: {result.stderr.decode()}")
            return ""
        signature = _b64url(result.stdout)
    finally:
        os.unlink(tmp_key)

    jwt = f"{signing_input}.{signature}"

    # Exchange JWT for installation token
    req = Request(
        f"https://api.github.com/app/installations/{install_id}/access_tokens",
        method='POST',
        headers={
            'Authorization': f'Bearer {jwt}',
            'Accept': 'application/vnd.github+json',
            'User-Agent': 'tech-news-digest',
        },
    )
    with urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode())
    return data.get("token", "")


def setup_logging(verbose: bool) -> logging.Logger:
    """Setup logging configuration."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    return logging.getLogger(__name__)


def strip_markdown(text: str) -> str:
    """Strip basic markdown formatting from text."""
    if not text:
        return ""
    
    # Remove links [text](url) -> text
    text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)
    # Remove bold/italic **text** or *text* -> text
    text = re.sub(r'\*+([^*]+)\*+', r'\1', text)
    # Remove headers ### -> 
    text = re.sub(r'^#+\s*', '', text, flags=re.MULTILINE)
    # Remove code blocks ```
    text = re.sub(r'```[^`]*```', '', text, flags=re.DOTALL)
    # Remove inline code `text` -> text
    text = re.sub(r'`([^`]+)`', r'\1', text)
    
    return text.strip()


def truncate_summary(text: str, max_chars: int = 200) -> str:
    """Truncate text to specified length with ellipsis."""
    if not text:
        return ""
    
    # Strip markdown first
    clean_text = strip_markdown(text)
    
    # Remove extra whitespace
    clean_text = re.sub(r'\s+', ' ', clean_text).strip()
    
    if len(clean_text) <= max_chars:
        return clean_text
    
    # Find last space before limit
    truncated = clean_text[:max_chars]
    last_space = truncated.rfind(' ')
    
    if last_space > max_chars * 0.8:  # Don't cut too much
        truncated = truncated[:last_space]
    
    return truncated + "..."


def resolve_github_token() -> Optional[str]:
    """Resolve GitHub token from multiple sources, in priority order:
    
    1. $GITHUB_TOKEN env var (PAT or pre-generated App token)
    2. GitHub App installation token (auto-generated from App credentials)
    3. `gh auth token` CLI fallback
    4. None (unauthenticated, 60 req/hr)
    """
    # 1. Environment variable (PAT or externally-set App token)
    token = os.environ.get("GITHUB_TOKEN")
    logging.info(f"🔍 GITHUB_TOKEN: {'set' if token else 'not set'}")
    if token:
        if token.startswith("ghp_"):
            logging.info("🔑 Using GitHub PAT (5000 req/hr)")
        elif token.startswith("ghs_"):
            logging.info("🔑 Using GitHub App installation token (5000 req/hr)")
        else:
            logging.info("🔑 Using GitHub token (5000 req/hr)")
        return token
    
    # 2. GitHub App auto-generation (requires GH_APP_ID, GH_APP_INSTALL_ID, GH_APP_KEY_FILE env vars)
    #    Generates a short-lived installation token using JWT + GitHub API. No external scripts needed.
    app_id = os.environ.get("GH_APP_ID")
    install_id = os.environ.get("GH_APP_INSTALL_ID")
    key_file = os.environ.get("GH_APP_KEY_FILE")
    logging.info(f"🔍 GH_APP_ID: {'set' if app_id else 'not set'}")
    logging.info(f"🔍 GH_APP_INSTALL_ID: {'set' if install_id else 'not set'}")
    logging.info(f"🔍 GH_APP_KEY_FILE: {'set' if key_file else 'not set'}{' (file exists)' if key_file and os.path.exists(key_file) else ' (file missing)' if key_file else ''}")
    
    if app_id and install_id and key_file and os.path.exists(key_file):
        try:
            token = _generate_github_app_token(app_id, install_id, key_file)
            if token:
                logging.info("🔑 GitHub App token auto-generated (5000 req/hr)")
                return token
        except Exception as e:
            logging.debug(f"GitHub App token generation failed: {e}")
    
    # 3. gh CLI fallback
    logging.info("🔍 Trying gh CLI fallback...")
    try:
        import subprocess
        result = subprocess.run(
            ["gh", "auth", "token"], capture_output=True, text=True, timeout=5
        )
        token = result.stdout.strip()
        if token and result.returncode == 0:
            logging.info("🔑 Using gh CLI token (5000 req/hr)")
            return token
        else:
            logging.info(f"🔍 gh auth token: exit={result.returncode}, output={'set' if token else 'empty'}")
    except Exception as e:
        logging.info(f"🔍 gh CLI not available: {e}")
    
    # 4. Unauthenticated
    logging.warning("⚠️ No GitHub token found — rate limit 60 req/hr (22 repos may fail)")
    logging.warning("  Set $GITHUB_TOKEN or install GitHub App credentials to fix this")
    return None


def parse_github_date(date_str: str) -> Optional[datetime]:
    """Parse GitHub ISO date string."""
    try:
        return datetime.fromisoformat(date_str.replace('Z', '+00:00'))
    except (ValueError, AttributeError):
        return None


def get_repo_name(repo: str) -> str:
    """Extract repository name from owner/repo format."""
    return repo.split('/')[-1] if '/' in repo else repo


def _load_github_cache() -> Dict[str, Any]:
    """Load GitHub ETag/Last-Modified cache."""
    try:
        with open(GITHUB_CACHE_PATH, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def _save_github_cache(cache: Dict[str, Any]) -> None:
    """Save GitHub ETag/Last-Modified cache."""
    try:
        with open(GITHUB_CACHE_PATH, 'w') as f:
            json.dump(cache, f)
    except Exception as e:
        logging.warning(f"Failed to save GitHub cache: {e}")


_github_cache: Optional[Dict[str, Any]] = None
_github_cache_dirty = False


def _get_github_cache(no_cache: bool = False) -> Dict[str, Any]:
    global _github_cache
    if _github_cache is None:
        _github_cache = {} if no_cache else _load_github_cache()
    return _github_cache


def _flush_github_cache() -> None:
    global _github_cache_dirty
    if _github_cache_dirty and _github_cache is not None:
        _save_github_cache(_github_cache)
        _github_cache_dirty = False


def fetch_releases_with_retry(source: Dict[str, Any], cutoff: datetime, github_token: Optional[str] = None, no_cache: bool = False) -> Dict[str, Any]:
    """Fetch GitHub releases with retry mechanism and conditional requests."""
    source_id = source["id"]
    name = source["name"]
    repo = source["repo"]
    priority = source["priority"]
    topics = source["topics"]
    
    repo_name = get_repo_name(repo)
    api_url = f"https://api.github.com/repos/{repo}/releases"
    
    # Setup headers
    headers = {
        "User-Agent": "TechDigest/2.0",
        "Accept": "application/vnd.github.v3+json",
    }
    if github_token:
        headers["Authorization"] = f"Bearer {github_token}"
    
    # Add conditional headers from cache
    global _github_cache_dirty
    cache = _get_github_cache(no_cache)
    cache_entry = cache.get(api_url)
    now = time.time()
    ttl_seconds = GITHUB_CACHE_TTL_HOURS * 3600
    
    if cache_entry and not no_cache and (now - cache_entry.get("ts", 0)) < ttl_seconds:
        if cache_entry.get("etag"):
            headers["If-None-Match"] = cache_entry["etag"]
        if cache_entry.get("last_modified"):
            headers["If-Modified-Since"] = cache_entry["last_modified"]
    
    for attempt in range(RETRY_COUNT + 1):
        try:
            req = Request(api_url, headers=headers)
            try:
                with urlopen(req, timeout=TIMEOUT) as resp:
                    # Update cache
                    etag = resp.headers.get("ETag")
                    last_mod = resp.headers.get("Last-Modified")
                    if etag or last_mod:
                        cache[api_url] = {"etag": etag, "last_modified": last_mod, "ts": now}
                        _github_cache_dirty = True
                    
                    content = resp.read().decode("utf-8", errors="replace")
                    releases_data = json.loads(content)
            except HTTPError as e:
                if e.code == 304:
                    logging.info(f"⏭ {name}: not modified (304)")
                    return {
                        "source_id": source_id,
                        "source_type": "github",
                        "name": name,
                        "repo": repo,
                        "priority": priority,
                        "topics": topics,
                        "status": "ok",
                        "attempts": attempt + 1,
                        "not_modified": True,
                        "count": 0,
                        "articles": [],
                    }
                raise
            
            articles = []
            for release in releases_data[:MAX_RELEASES_PER_REPO]:
                # Skip drafts and prereleases optionally
                if release.get("draft", False):
                    continue
                
                published_at = release.get("published_at")
                if not published_at:
                    continue
                
                pub_date = parse_github_date(published_at)
                if not pub_date or pub_date < cutoff:
                    continue
                
                tag_name = release.get("tag_name", "")
                title = f"{repo_name} {tag_name}"
                link = release.get("html_url", "")
                body = release.get("body", "")
                summary = truncate_summary(body, 200)
                
                if title and link:
                    articles.append({
                        "title": title,
                        "link": link,
                        "date": pub_date.isoformat(),
                        "summary": summary,
                        "topics": topics[:],
                    })
            
            return {
                "source_id": source_id,
                "source_type": "github",
                "name": name,
                "repo": repo,
                "priority": priority,
                "topics": topics,
                "status": "ok",
                "attempts": attempt + 1,
                "count": len(articles),
                "articles": articles,
            }
            
        except Exception as e:
            error_msg = str(e)[:100]
            logging.debug(f"Attempt {attempt + 1} failed for {name}: {error_msg}")
            
            if attempt < RETRY_COUNT:
                # Exponential backoff with jitter for API rate limits
                delay = RETRY_DELAY * (2 ** attempt)
                time.sleep(delay)
                continue
            else:
                return {
                    "source_id": source_id,
                    "source_type": "github",
                    "name": name,
                    "repo": repo,
                    "priority": priority,
                    "topics": topics,
                    "status": "error",
                    "attempts": attempt + 1,
                    "error": error_msg,
                    "count": 0,
                    "articles": [],
                }


def load_sources(defaults_dir: Path, config_dir: Optional[Path] = None) -> List[Dict[str, Any]]:
    """Load GitHub sources from unified configuration with overlay support."""
    try:
        from config_loader import load_merged_sources
    except ImportError:
        # Fallback for relative import
        import sys
        sys.path.append(str(Path(__file__).parent))
        from config_loader import load_merged_sources
    
    # Load merged sources from defaults + optional user overlay
    all_sources = load_merged_sources(defaults_dir, config_dir)
    
    # Filter GitHub sources that are enabled
    github_sources = []
    for source in all_sources:
        if source.get("type") == "github" and source.get("enabled", True):
            # Validate required fields
            if not source.get("repo"):
                logging.warning(f"GitHub source {source.get('id', 'unknown')} missing repo field, skipping")
                continue
            github_sources.append(source)
    
    logging.info(f"Loaded {len(github_sources)} enabled GitHub sources")
    return github_sources


def main():
    """Main GitHub releases fetching function."""
    parser = argparse.ArgumentParser(
        description="Parallel GitHub releases fetcher for tech-news-digest. "
                   "Fetches enabled GitHub sources from unified configuration, "
                   "filters by time window, and outputs structured release data.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    python3 fetch-github.py
    python3 fetch-github.py --defaults config/defaults --config workspace/config --hours 168 -o results.json
    python3 fetch-github.py --config workspace/config --verbose  # backward compatibility
    
Environment Variables:
    GITHUB_TOKEN    GitHub personal access token (optional, improves rate limits)
        """
    )
    
    parser.add_argument(
        "--defaults",
        type=Path,
        default=Path("config/defaults"),
        help="Default configuration directory with skill defaults (default: config/defaults)"
    )
    
    parser.add_argument(
        "--config",
        type=Path,
        help="User configuration directory for overlays (optional)"
    )
    
    parser.add_argument(
        "--hours",
        type=int,
        default=168,  # 1 week default for releases
        help="Time window in hours for releases (default: 168 = 1 week)"
    )
    
    parser.add_argument(
        "--output", "-o",
        type=Path,
        help="Output JSON path (default: auto-generated temp file)"
    )
    
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose logging"
    )
    
    parser.add_argument(
        "--no-cache",
        action="store_true",
        help="Bypass ETag/Last-Modified conditional request cache"
    )
    
    parser.add_argument(
        "--force",
        action="store_true",
        help="Force re-fetch even if cached output exists"
    )
    
    args = parser.parse_args()
    logger = setup_logging(args.verbose)
    
    # Resume support: skip if output exists, is valid JSON, and < 1 hour old
    if args.output and args.output.exists() and not args.force:
        try:
            age_seconds = time.time() - args.output.stat().st_mtime
            if age_seconds < 3600:
                with open(args.output, 'r') as f:
                    json.load(f)
                logger.info(f"Skipping (cached output exists): {args.output}")
                return 0
        except (json.JSONDecodeError, OSError):
            pass
    
    # Auto-generate unique output path if not specified
    if not args.output:
        fd, temp_path = tempfile.mkstemp(prefix="tech-news-digest-github-", suffix=".json")
        os.close(fd)
        args.output = Path(temp_path)
    
    try:
        cutoff = datetime.now(timezone.utc) - timedelta(hours=args.hours)
        
        # Backward compatibility: if only --config provided, use old behavior
        if args.config and args.defaults == Path("config/defaults") and not args.defaults.exists():
            logger.debug("Backward compatibility mode: using --config as sole source")
            sources = load_sources(args.config, None)
        else:
            sources = load_sources(args.defaults, args.config)
        
        if not sources:
            logger.warning("No GitHub sources found or all disabled")
        
        logger.info(f"Fetching {len(sources)} GitHub repositories (window: {args.hours}h)")
        
        # Resolve GitHub token (PAT → App → gh CLI → unauthenticated)
        github_token = resolve_github_token()
        
        # Initialize cache
        _get_github_cache(no_cache=args.no_cache)
        
        results = []
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
            futures = {pool.submit(fetch_releases_with_retry, source, cutoff, github_token, args.no_cache): source 
                      for source in sources}
            
            for future in as_completed(futures):
                result = future.result()
                results.append(result)
                
                if result["status"] == "ok":
                    logger.debug(f"✅ {result['name']}: {result['count']} releases")
                else:
                    logger.debug(f"❌ {result['name']}: {result['error']}")

        # Flush conditional request cache
        _flush_github_cache()
        
        # Sort: priority first, then by release count
        results.sort(key=lambda x: (not x.get("priority", False), -x.get("count", 0)))

        ok_count = sum(1 for r in results if r["status"] == "ok")
        total_articles = sum(r.get("count", 0) for r in results)

        output = {
            "generated": datetime.now(timezone.utc).isoformat(),
            "source_type": "github",
            "defaults_dir": str(args.defaults),
            "config_dir": str(args.config) if args.config else None,
            "hours": args.hours,
            "github_token_used": github_token is not None,
            "sources_total": len(results),
            "sources_ok": ok_count,
            "total_articles": total_articles,
            "sources": results,
        }

        # Write output
        json_str = json.dumps(output, ensure_ascii=False, indent=2)
        with open(args.output, "w", encoding='utf-8') as f:
            f.write(json_str)

        logger.info(f"✅ Done: {ok_count}/{len(results)} repos ok, "
                   f"{total_articles} releases → {args.output}")
        
        return 0
        
    except Exception as e:
        logger.error(f"💥 GitHub fetch failed: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/fetch-reddit.py

```python
#!/usr/bin/env python3
"""
Fetch Reddit posts from unified sources configuration.

Reads sources.json, filters Reddit sources, fetches posts via Reddit JSON API,
and outputs structured JSON with posts tagged by topics.

Usage:
    python3 fetch-reddit.py [--defaults DEFAULTS_DIR] [--config CONFIG_DIR] [--hours 48] [--output FILE] [--verbose] [--force] [--no-cache]

Environment:
    No API key required. Uses Reddit's public JSON API.
"""

import json
import sys
import os
import argparse
import logging
import ssl
import time
import tempfile
from datetime import datetime, timedelta, timezone
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import List, Dict, Any, Optional
from urllib.request import Request, urlopen

_SSL_CTX = ssl.create_default_context()
from urllib.error import HTTPError, URLError

# Constants
MAX_WORKERS = 4
TIMEOUT = 30
RETRY_COUNT = 2
RETRY_DELAY = 3
USER_AGENT = "TechDigest/2.8 (bot; +https://github.com/draco-agent/tech-news-digest)"
RESUME_MAX_AGE_SECONDS = 3600  # 1 hour


def setup_logging(verbose: bool = False) -> logging.Logger:
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s [%(levelname)s] %(message)s',
        datefmt='%H:%M:%S'
    )
    return logging.getLogger(__name__)


def load_reddit_sources(defaults_dir: Optional[Path], config_dir: Optional[Path]) -> List[Dict[str, Any]]:
    """Load Reddit sources from config, with user overrides."""
    sys.path.insert(0, str(Path(__file__).parent))
    from config_loader import load_merged_sources as load_sources
    
    all_sources = load_sources(defaults_dir, config_dir)
    reddit_sources = []
    for s in all_sources:
        if s.get('type') != 'reddit':
            continue
        if not s.get('enabled', True):
            continue
        if not s.get('subreddit'):
            logging.warning(f"Reddit source {s.get('id')} missing subreddit, skipping")
            continue
        reddit_sources.append(s)
    
    return reddit_sources


def fetch_subreddit(source: Dict[str, Any], cutoff: datetime) -> Dict[str, Any]:
    """Fetch posts from a subreddit using Reddit's JSON API."""
    source_id = source['id']
    subreddit = source['subreddit']
    sort = source.get('sort', 'hot')
    limit = source.get('limit', 25)
    min_score = source.get('min_score', 0)
    priority = source.get('priority', False)
    topics = source.get('topics', [])
    name = source.get('name', f'r/{subreddit}')
    
    url = f"https://www.reddit.com/r/{subreddit}/{sort}.json?limit={limit}&raw_json=1"
    
    for attempt in range(RETRY_COUNT + 1):
        try:
            req = Request(url, headers={
                'User-Agent': USER_AGENT,
                'Accept': 'text/html,application/json',
                'Accept-Language': 'en-US,en;q=0.9',
            })
            
            with urlopen(req, timeout=TIMEOUT, context=_SSL_CTX) as resp:
                data = json.loads(resp.read().decode('utf-8'))
            
            articles = []
            children = data.get('data', {}).get('children', [])
            
            for child in children:
                post = child.get('data', {})
                if not post:
                    continue
                
                # Parse timestamp
                created_utc = post.get('created_utc', 0)
                post_time = datetime.fromtimestamp(created_utc, tz=timezone.utc)
                
                # Filter by time
                if post_time < cutoff:
                    continue
                
                # Filter by score
                score = post.get('score', 0)
                if score < min_score:
                    continue
                
                # Skip stickied/pinned posts
                if post.get('stickied', False):
                    continue
                
                # Get the external URL (if it's a link post) vs self post
                permalink = f"https://www.reddit.com{post.get('permalink', '')}"
                external_url = post.get('url', '')
                is_self = post.get('is_self', True)
                
                # If it's a self post or URL points to reddit, use permalink
                if is_self or 'reddit.com' in external_url or 'redd.it' in external_url:
                    link = permalink
                    external_url = None
                else:
                    link = external_url
                
                title = post.get('title', '').strip()
                if not title:
                    continue
                
                flair = post.get('link_flair_text', '')
                num_comments = post.get('num_comments', 0)
                upvote_ratio = post.get('upvote_ratio', 0)
                
                articles.append({
                    "title": title,
                    "link": link,
                    "reddit_url": permalink,
                    "external_url": external_url,
                    "date": post_time.isoformat(),
                    "score": score,
                    "num_comments": num_comments,
                    "flair": flair,
                    "is_self": is_self,
                    "topics": topics[:],
                    "metrics": {
                        "score": score,
                        "num_comments": num_comments,
                        "upvote_ratio": upvote_ratio
                    }
                })
            
            return {
                "source_id": source_id,
                "source_type": "reddit",
                "name": name,
                "subreddit": subreddit,
                "sort": sort,
                "priority": priority,
                "topics": topics,
                "status": "ok",
                "attempts": attempt + 1,
                "count": len(articles),
                "articles": articles,
            }
        
        except HTTPError as e:
            if e.code == 429:
                logging.warning(f"Rate limit for r/{subreddit}, attempt {attempt + 1}")
                if attempt < RETRY_COUNT:
                    time.sleep(10)
                    continue
            elif e.code == 403:
                logging.warning(f"r/{subreddit} is private or quarantined")
                return {
                    "source_id": source_id,
                    "source_type": "reddit",
                    "name": name,
                    "subreddit": subreddit,
                    "status": "error",
                    "error": f"HTTP {e.code}: Forbidden",
                    "count": 0,
                    "articles": [],
                }
            error_msg = f"HTTP {e.code}"
            logging.warning(f"Error fetching r/{subreddit}: {error_msg}")
        except (URLError, OSError) as e:
            error_msg = str(e)
            logging.warning(f"Network error for r/{subreddit}: {error_msg}")
        except Exception as e:
            error_msg = str(e)
            logging.error(f"Unexpected error for r/{subreddit}: {error_msg}")
        
        if attempt < RETRY_COUNT:
            time.sleep(RETRY_DELAY)
    
    return {
        "source_id": source_id,
        "source_type": "reddit",
        "name": name,
        "subreddit": subreddit,
        "status": "error",
        "error": error_msg,
        "count": 0,
        "articles": [],
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Fetch Reddit posts from configured subreddits.\n"
                    "Uses Reddit's public JSON API (no authentication required).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""\
Examples:
    python3 fetch-reddit.py --defaults config/defaults --output /tmp/td-reddit.json --verbose
    python3 fetch-reddit.py --defaults config/defaults --config ~/workspace/config --hours 48
    """
    )
    parser.add_argument('--defaults', type=Path, default=Path('config/defaults'),
                       help='Default config directory')
    parser.add_argument('--config', type=Path, default=None,
                       help='User config directory (overrides defaults)')
    parser.add_argument('--hours', type=int, default=48,
                       help='How many hours back to fetch (default: 48)')
    parser.add_argument('--output', type=Path, default=None,
                       help='Output JSON file path')
    parser.add_argument('--verbose', action='store_true',
                       help='Enable debug logging')
    parser.add_argument('--force', action='store_true',
                       help='Force fetch even if cached output exists')
    parser.add_argument('--no-cache', action='store_true',
                       help='Disable all caching')
    
    args = parser.parse_args()
    logger = setup_logging(args.verbose)
    
    # Auto-generate output path if not specified
    if not args.output:
        fd, temp_path = tempfile.mkstemp(prefix="tech-news-digest-reddit-", suffix=".json")
        os.close(fd)
        args.output = Path(temp_path)
    
    # Resume support
    if not args.force and args.output.exists():
        try:
            age = time.time() - args.output.stat().st_mtime
            if age < RESUME_MAX_AGE_SECONDS:
                with open(args.output) as f:
                    existing = json.load(f)
                if existing.get('subreddits'):
                    logger.info(f"⏭️  Skipping fetch: {args.output} is {age:.0f}s old (< {RESUME_MAX_AGE_SECONDS}s). Use --force to override.")
                    print(f"Output (cached): {args.output}")
                    return 0
        except (json.JSONDecodeError, KeyError):
            pass
    
    try:
        cutoff = datetime.now(timezone.utc) - timedelta(hours=args.hours)
        
        # Load sources
        if args.config and args.defaults == Path("config/defaults") and not args.defaults.exists():
            sources = load_reddit_sources(args.config, None)
        else:
            sources = load_reddit_sources(args.defaults, args.config)
        
        if not sources:
            logger.warning("No Reddit sources found or all disabled")
            output = {
                "source": "reddit",
                "fetched_at": datetime.now(timezone.utc).isoformat(),
                "subreddits": [],
                "skipped_reason": "No Reddit sources configured"
            }
            with open(args.output, "w") as f:
                json.dump(output, f, indent=2)
            print(f"Output (empty): {args.output}")
            return 0
        
        logger.info(f"📡 Fetching {len(sources)} subreddits (cutoff: {cutoff.strftime('%Y-%m-%d %H:%M')} UTC)")
        
        results = []
        total_posts = 0
        
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
            futures = {pool.submit(fetch_subreddit, source, cutoff): source for source in sources}
            for future in as_completed(futures):
                result = future.result()
                results.append(result)
                total_posts += result.get('count', 0)
        
        ok_count = sum(1 for r in results if r['status'] == 'ok')
        
        output = {
            "source": "reddit",
            "fetched_at": datetime.now(timezone.utc).isoformat(),
            "defaults_dir": str(args.defaults),
            "config_dir": str(args.config) if args.config else None,
            "hours": args.hours,
            "cutoff": cutoff.isoformat(),
            "subreddits_total": len(results),
            "subreddits_ok": ok_count,
            "total_posts": total_posts,
            "subreddits": results
        }
        
        json_str = json.dumps(output, ensure_ascii=False, indent=2)
        with open(args.output, "w", encoding='utf-8') as f:
            f.write(json_str)
        
        logger.info(f"✅ Fetched {ok_count}/{len(results)} subreddits, {total_posts} posts")
        print(f"Output: {args.output}")
        return 0
    
    except Exception as e:
        logger.error(f"💥 Reddit fetch failed: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/fetch-rss.py

```python
#!/usr/bin/env python3
"""
Fetch RSS feeds from unified sources configuration.

Reads sources.json, filters RSS sources, fetches feeds in parallel with retry
mechanism, and outputs structured JSON with articles tagged by topics.

Usage:
    python3 fetch-rss.py [--config CONFIG_DIR] [--hours 48] [--output FILE] [--verbose]
"""

import json
import re
import sys
import os
import argparse
import logging
import time
import tempfile
from datetime import datetime, timedelta, timezone
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.request import urlopen, Request
from urllib.error import URLError
from urllib.parse import urljoin
from pathlib import Path
from typing import Dict, List, Any, Optional

# Try to import feedparser, fall back to regex parsing
try:
    import feedparser
    HAS_FEEDPARSER = True
except ImportError:
    HAS_FEEDPARSER = False

TIMEOUT = 30
MAX_WORKERS = 10  
MAX_ARTICLES_PER_FEED = 20
RETRY_COUNT = 1
RETRY_DELAY = 2.0  # seconds
RSS_CACHE_PATH = "/tmp/tech-news-digest-rss-cache.json"
RSS_CACHE_TTL_HOURS = 24


def setup_logging(verbose: bool) -> logging.Logger:
    """Setup logging configuration."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    return logging.getLogger(__name__)


def parse_date_regex(s: str) -> Optional[datetime]:
    """Parse date string using regex patterns (fallback method)."""
    if not s:
        return None
    s = s.strip()
    
    # Common date formats
    formats = [
        "%a, %d %b %Y %H:%M:%S %z",
        "%a, %d %b %Y %H:%M:%S %Z", 
        "%Y-%m-%dT%H:%M:%S%z",
        "%Y-%m-%dT%H:%M:%SZ",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
    ]
    
    for fmt in formats:
        try:
            dt = datetime.strptime(s, fmt)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            return dt
        except ValueError:
            continue
            
    # ISO fallback
    try:
        dt = datetime.fromisoformat(s.replace("Z", "+00:00"))
        return dt
    except (ValueError, AttributeError):
        pass
        
    return None


def extract_cdata(text: str) -> str:
    """Extract content from CDATA sections."""
    m = re.search(r"<!\[CDATA\[(.*?)\]\]>", text, re.DOTALL)
    return m.group(1) if m else text


def strip_tags(html: str) -> str:
    """Remove HTML tags from text."""
    return re.sub(r"<[^>]+>", "", html).strip()


def get_tag(xml: str, tag: str) -> str:
    """Extract content from XML tag using regex."""
    m = re.search(rf"<{tag}[^>]*>(.*?)</{tag}>", xml, re.DOTALL | re.IGNORECASE)
    return extract_cdata(m.group(1)).strip() if m else ""


def validate_article_domain(article_link: str, source: Dict[str, Any]) -> bool:
    """Validate that article links from mirror sources point to expected domains.
    
    Sources with 'expected_domains' field will have their article links checked.
    Returns True if valid or if no domain restriction is set.
    """
    expected = source.get("expected_domains")
    if not expected:
        return True
    if not article_link:
        return False
    from urllib.parse import urlparse
    domain = urlparse(article_link).hostname or ""
    return any(domain == d or domain.endswith("." + d) for d in expected)


def resolve_link(link: str, base_url: str) -> str:
    """Resolve relative links against the feed URL. Rejects non-HTTP(S) schemes."""
    if not link:
        return link
    if link.startswith(("http://", "https://")):
        return link
    resolved = urljoin(base_url, link)
    if not resolved.startswith(("http://", "https://")):
        return ""  # reject javascript:, data:, etc.
    return resolved


def parse_feed_feedparser(content: str, cutoff: datetime, feed_url: str) -> List[Dict[str, Any]]:
    """Parse feed using feedparser library."""
    articles = []
    
    try:
        feed = feedparser.parse(content)
        
        for entry in feed.entries[:MAX_ARTICLES_PER_FEED]:
            title = entry.get('title', '').strip()
            link = entry.get('link', '').strip()
            
            # Try multiple date fields
            pub_date = None
            for date_field in ['published_parsed', 'updated_parsed']:
                if hasattr(entry, date_field) and getattr(entry, date_field):
                    try:
                        pub_date = datetime(*getattr(entry, date_field)[:6], tzinfo=timezone.utc)
                        break
                    except (TypeError, ValueError):
                        continue
                        
            # Fallback to string parsing
            if pub_date is None:
                for date_field in ['published', 'updated']:
                    if hasattr(entry, date_field) and getattr(entry, date_field):
                        pub_date = parse_date_regex(getattr(entry, date_field))
                        if pub_date:
                            break
                            
            if title and link and pub_date and pub_date >= cutoff:
                articles.append({
                    "title": title[:200],
                    "link": resolve_link(link, feed_url),
                    "date": pub_date.isoformat(),
                })
                
    except Exception as e:
        logging.debug(f"feedparser parsing failed: {e}")
        
    return articles


def parse_feed_regex(content: str, cutoff: datetime, feed_url: str) -> List[Dict[str, Any]]:
    """Parse feed using regex patterns (fallback method)."""
    articles = []

    # RSS 2.0 items
    for item in re.finditer(r"<item[^>]*>(.*?)</item>", content, re.DOTALL):
        block = item.group(1)
        title = strip_tags(get_tag(block, "title"))
        link = resolve_link(get_tag(block, "link"), feed_url)
        date_str = get_tag(block, "pubDate") or get_tag(block, "dc:date")
        pub = parse_date_regex(date_str)

        if title and link and pub and pub >= cutoff:
            articles.append({
                "title": title[:200],
                "link": link,
                "date": pub.isoformat(),
            })

    # Atom entries fallback
    if not articles:
        for entry in re.finditer(r"<entry[^>]*>(.*?)</entry>", content, re.DOTALL):
            block = entry.group(1)
            title = strip_tags(get_tag(block, "title"))
            link_m = re.search(r'<link[^>]*href=["\']([^"\']+)["\']', block)
            if not link_m:
                link = get_tag(block, "link")
            else:
                link = link_m.group(1)
            link = resolve_link(link, feed_url)
            date_str = get_tag(block, "updated") or get_tag(block, "published")
            pub = parse_date_regex(date_str)

            if title and link and pub and pub >= cutoff:
                articles.append({
                    "title": title[:200],
                    "link": link,
                    "date": pub.isoformat(),
                })

    return articles[:MAX_ARTICLES_PER_FEED]


def parse_feed(content: str, cutoff: datetime, feed_url: str) -> List[Dict[str, Any]]:
    """Parse feed using best available method."""
    if HAS_FEEDPARSER:
        articles = parse_feed_feedparser(content, cutoff, feed_url)
        if articles:
            return articles
        logging.debug("feedparser returned no articles, trying regex fallback")
        
    return parse_feed_regex(content, cutoff, feed_url)


def _load_rss_cache() -> Dict[str, Any]:
    """Load RSS ETag/Last-Modified cache."""
    try:
        with open(RSS_CACHE_PATH, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def _save_rss_cache(cache: Dict[str, Any]) -> None:
    """Save RSS ETag/Last-Modified cache."""
    try:
        with open(RSS_CACHE_PATH, 'w') as f:
            json.dump(cache, f)
    except Exception as e:
        logging.warning(f"Failed to save RSS cache: {e}")


# Module-level cache, loaded once per run
_rss_cache: Optional[Dict[str, Any]] = None
_rss_cache_dirty = False


def _get_rss_cache(no_cache: bool = False) -> Dict[str, Any]:
    global _rss_cache
    if _rss_cache is None:
        _rss_cache = {} if no_cache else _load_rss_cache()
    return _rss_cache


def _flush_rss_cache() -> None:
    global _rss_cache_dirty
    if _rss_cache_dirty and _rss_cache is not None:
        _save_rss_cache(_rss_cache)
        _rss_cache_dirty = False


def fetch_feed_with_retry(source: Dict[str, Any], cutoff: datetime, no_cache: bool = False) -> Dict[str, Any]:
    """Fetch RSS feed with retry mechanism and conditional requests."""
    source_id = source["id"]
    name = source["name"]
    url = source["url"]
    priority = source["priority"]
    topics = source["topics"]
    
    for attempt in range(RETRY_COUNT + 1):
        try:
            global _rss_cache_dirty
            req_headers = {"User-Agent": "TechDigest/2.0"}
            
            # Add conditional headers from cache
            cache = _get_rss_cache(no_cache)
            cache_entry = cache.get(url)
            now = time.time()
            ttl_seconds = RSS_CACHE_TTL_HOURS * 3600
            
            if cache_entry and not no_cache and (now - cache_entry.get("ts", 0)) < ttl_seconds:
                if cache_entry.get("etag"):
                    req_headers["If-None-Match"] = cache_entry["etag"]
                if cache_entry.get("last_modified"):
                    req_headers["If-Modified-Since"] = cache_entry["last_modified"]
            
            req = Request(url, headers=req_headers)
            try:
                with urlopen(req, timeout=TIMEOUT) as resp:
                    # Update cache with response headers
                    etag = resp.headers.get("ETag")
                    last_mod = resp.headers.get("Last-Modified")
                    if etag or last_mod:
                        cache[url] = {"etag": etag, "last_modified": last_mod, "ts": now}
                        _rss_cache_dirty = True
                    
                    final_url = resp.url if hasattr(resp, 'url') else url
                    content = resp.read().decode("utf-8", errors="replace")
            except URLError as e:
                if hasattr(e, 'code') and e.code == 304:
                    logging.info(f"⏭ {name}: not modified (304)")
                    return {
                        "source_id": source_id,
                        "source_type": "rss",
                        "name": name,
                        "url": url,
                        "priority": priority,
                        "topics": topics,
                        "status": "ok",
                        "attempts": attempt + 1,
                        "not_modified": True,
                        "count": 0,
                        "articles": [],
                    }
                raise
                
            articles = parse_feed(content, cutoff, final_url)
            
            # Tag articles with topics and validate domains
            validated_articles = []
            for article in articles:
                article["topics"] = topics[:]
                if validate_article_domain(article.get("link", ""), source):
                    validated_articles.append(article)
                else:
                    logging.warning(f"⚠️ {name}: rejected article with unexpected domain: {article.get('link', '')}")
            articles = validated_articles
            
            return {
                "source_id": source_id,
                "source_type": "rss",
                "name": name,
                "url": url,
                "priority": priority,
                "topics": topics,
                "status": "ok",
                "attempts": attempt + 1,
                "count": len(articles),
                "articles": articles,
            }
            
        except Exception as e:
            error_msg = str(e)[:100]
            logging.debug(f"Attempt {attempt + 1} failed for {name}: {error_msg}")
            
            if attempt < RETRY_COUNT:
                time.sleep(RETRY_DELAY * (2 ** attempt))  # Exponential backoff
                continue
            else:
                return {
                    "source_id": source_id,
                    "source_type": "rss",
                    "name": name,
                    "url": url,
                    "priority": priority,
                    "topics": topics,
                    "status": "error",
                    "attempts": attempt + 1,
                    "error": error_msg,
                    "count": 0,
                    "articles": [],
                }


def load_sources(defaults_dir: Path, config_dir: Optional[Path] = None) -> List[Dict[str, Any]]:
    """Load RSS sources from unified configuration with overlay support."""
    try:
        from config_loader import load_merged_sources
    except ImportError:
        # Fallback for relative import
        import sys
        sys.path.append(str(Path(__file__).parent))
        from config_loader import load_merged_sources
    
    # Load merged sources from defaults + optional user overlay
    all_sources = load_merged_sources(defaults_dir, config_dir)
    
    # Filter RSS sources that are enabled
    rss_sources = []
    for source in all_sources:
        if source.get("type") == "rss" and source.get("enabled", True):
            rss_sources.append(source)
            
    logging.info(f"Loaded {len(rss_sources)} enabled RSS sources")
    return rss_sources


def main():
    """Main RSS fetching function."""
    parser = argparse.ArgumentParser(
        description="Parallel RSS/Atom feed fetcher for tech-news-digest. "
                   "Fetches enabled RSS sources from unified configuration, "
                   "filters by time window, and outputs structured article data.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    python3 fetch-rss.py
    python3 fetch-rss.py --defaults config/defaults --config workspace/config --hours 48 -o results.json
    python3 fetch-rss.py --config workspace/config --verbose  # backward compatibility
        """
    )
    
    parser.add_argument(
        "--defaults",
        type=Path,
        default=Path("config/defaults"),
        help="Default configuration directory with skill defaults (default: config/defaults)"
    )
    
    parser.add_argument(
        "--config",
        type=Path,
        help="User configuration directory for overlays (optional)"
    )
    
    parser.add_argument(
        "--hours",
        type=int,
        default=48,
        help="Time window in hours for articles (default: 48)"
    )
    
    parser.add_argument(
        "--output", "-o",
        type=Path,
        help="Output JSON path (default: auto-generated temp file)"
    )
    
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose logging"
    )
    
    parser.add_argument(
        "--no-cache",
        action="store_true",
        help="Bypass ETag/Last-Modified conditional request cache"
    )
    
    parser.add_argument(
        "--force",
        action="store_true",
        help="Force re-fetch even if cached output exists"
    )
    
    args = parser.parse_args()
    logger = setup_logging(args.verbose)
    
    # Resume support: skip if output exists, is valid JSON, and < 1 hour old
    if args.output and args.output.exists() and not args.force:
        try:
            age_seconds = time.time() - args.output.stat().st_mtime
            if age_seconds < 3600:
                with open(args.output, 'r') as f:
                    json.load(f)  # validate JSON
                logger.info(f"Skipping (cached output exists): {args.output}")
                return 0
        except (json.JSONDecodeError, OSError):
            pass
    
    # Auto-generate unique output path if not specified
    if not args.output:
        fd, temp_path = tempfile.mkstemp(prefix="tech-news-digest-rss-", suffix=".json")
        os.close(fd)
        args.output = Path(temp_path)
    
    try:
        cutoff = datetime.now(timezone.utc) - timedelta(hours=args.hours)
        
        # Backward compatibility: if only --config provided, use old behavior
        if args.config and args.defaults == Path("config/defaults") and not args.defaults.exists():
            logger.debug("Backward compatibility mode: using --config as sole source")
            sources = load_sources(args.config, None)
        else:
            sources = load_sources(args.defaults, args.config)
        
        if not sources:
            logger.warning("No RSS sources found or all disabled")
            
        logger.info(f"Fetching {len(sources)} RSS feeds (window: {args.hours}h)")
        
        # Check feedparser availability
        if HAS_FEEDPARSER:
            logger.debug("Using feedparser library for parsing")
        else:
            logger.info("feedparser not available, using regex parsing")
        
        # Initialize cache
        _get_rss_cache(no_cache=args.no_cache)
        
        results = []
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
            futures = {pool.submit(fetch_feed_with_retry, source, cutoff, args.no_cache): source 
                      for source in sources}
            
            for future in as_completed(futures):
                result = future.result()
                results.append(result)
                
                if result["status"] == "ok":
                    logger.debug(f"✅ {result['name']}: {result['count']} articles")
                else:
                    logger.debug(f"❌ {result['name']}: {result['error']}")

        # Flush conditional request cache
        _flush_rss_cache()
        
        # Sort: priority first, then by article count
        results.sort(key=lambda x: (not x.get("priority", False), -x.get("count", 0)))

        ok_count = sum(1 for r in results if r["status"] == "ok")
        total_articles = sum(r.get("count", 0) for r in results)

        output = {
            "generated": datetime.now(timezone.utc).isoformat(),
            "source_type": "rss",
            "defaults_dir": str(args.defaults),
            "config_dir": str(args.config) if args.config else None,
            "hours": args.hours,
            "feedparser_available": HAS_FEEDPARSER,
            "sources_total": len(results),
            "sources_ok": ok_count,
            "total_articles": total_articles,
            "sources": results,
        }

        # Write output
        json_str = json.dumps(output, ensure_ascii=False, indent=2)
        with open(args.output, "w", encoding='utf-8') as f:
            f.write(json_str)

        logger.info(f"✅ Done: {ok_count}/{len(results)} feeds ok, "
                   f"{total_articles} articles → {args.output}")
        
        return 0
        
    except Exception as e:
        logger.error(f"💥 RSS fetch failed: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/fetch-twitter.py

```python
#!/usr/bin/env python3
"""
Fetch Twitter/X posts from KOL accounts using X API.

Reads sources.json, filters Twitter sources, fetches recent posts using
X API v2 with bearer token authentication, and outputs structured JSON.

Usage:
    python3 fetch-twitter.py [--config CONFIG_DIR] [--hours 48] [--output FILE] [--verbose]

Environment:
    X_BEARER_TOKEN - Twitter/X API bearer token (required)
"""

import json
import sys
import os
import argparse
import logging
import time
import tempfile
import re
from datetime import datetime, timedelta, timezone
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.request import urlopen, Request
from urllib.error import HTTPError
from urllib.parse import urlencode
from pathlib import Path
from typing import Dict, List, Any, Optional

TIMEOUT = 30
MAX_WORKERS = 5  # Lower for API rate limits
RETRY_COUNT = 1
RETRY_DELAY = 2.0
MAX_TWEETS_PER_USER = 10
ID_CACHE_PATH = "/tmp/tech-news-digest-twitter-id-cache.json"
ID_CACHE_TTL_DAYS = 7

# Twitter API v2 endpoints
API_BASE = "https://api.x.com/2"
USER_LOOKUP_ENDPOINT = f"{API_BASE}/users/by"


def setup_logging(verbose: bool) -> logging.Logger:
    """Setup logging configuration."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    return logging.getLogger(__name__)


def get_bearer_token() -> Optional[str]:
    """Get X API bearer token from environment."""
    token = os.getenv('X_BEARER_TOKEN')
    if not token:
        logging.error("X_BEARER_TOKEN environment variable not set")
        return None
    return token


def parse_twitter_date(date_str: str) -> Optional[datetime]:
    """Parse Twitter API date format to datetime."""
    try:
        # Twitter API v2 format: "2023-01-01T12:00:00.000Z"
        if date_str.endswith('Z'):
            date_str = date_str[:-1] + '+00:00'
        return datetime.fromisoformat(date_str)
    except (ValueError, TypeError):
        logging.debug(f"Failed to parse Twitter date: {date_str}")
        return None


def clean_tweet_text(text: str) -> str:
    """Clean tweet text for better display."""
    # Remove excessive whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    # Truncate if too long
    if len(text) > 200:
        text = text[:197] + "..."
    return text


def load_id_cache() -> Dict[str, Any]:
    """Load the username→ID cache from disk."""
    try:
        with open(ID_CACHE_PATH, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_id_cache(cache: Dict[str, Any]) -> None:
    """Save the username→ID cache to disk."""
    try:
        with open(ID_CACHE_PATH, 'w') as f:
            json.dump(cache, f)
    except Exception as e:
        logging.warning(f"Failed to save ID cache: {e}")


def batch_resolve_user_ids(handles: List[str], bearer_token: str, no_cache: bool = False) -> Dict[str, str]:
    """Batch resolve Twitter usernames to user IDs with caching.
    
    Returns a dict mapping lowercase handle → user_id.
    """
    now = time.time()
    cache = {} if no_cache else load_id_cache()
    ttl_seconds = ID_CACHE_TTL_DAYS * 86400
    
    # Check cache for each handle
    result = {}
    to_resolve = []
    for handle in handles:
        key = handle.lower()
        entry = cache.get(key)
        if entry and (now - entry.get("ts", 0)) < ttl_seconds:
            result[key] = entry["id"]
        else:
            to_resolve.append(handle)
    
    if to_resolve:
        logging.info(f"Batch resolving {len(to_resolve)} usernames (cached: {len(result)})")
        # Twitter API supports up to 100 usernames per request
        for i in range(0, len(to_resolve), 100):
            batch = to_resolve[i:i+100]
            url = f"{USER_LOOKUP_ENDPOINT}?{urlencode({'usernames': ','.join(batch)})}"
            headers = {
                "Authorization": f"Bearer {bearer_token}",
                "User-Agent": "TechDigest/2.0"
            }
            try:
                req = Request(url, headers=headers)
                with urlopen(req, timeout=TIMEOUT) as resp:
                    data = json.loads(resp.read().decode())
                
                if 'data' in data:
                    for user in data['data']:
                        key = user['username'].lower()
                        result[key] = user['id']
                        cache[key] = {"id": user['id'], "ts": now}
                        
                # Log errors for users not found
                if 'errors' in data:
                    for err in data['errors']:
                        logging.warning(f"User lookup error: {err.get('detail', err)}")
                        
            except Exception as e:
                logging.error(f"Batch user lookup failed: {e}")
                # Fall back to individual lookups for this batch
                for handle in batch:
                    try:
                        fallback_url = f"{USER_LOOKUP_ENDPOINT}?{urlencode({'usernames': handle})}"
                        req = Request(fallback_url, headers=headers)
                        with urlopen(req, timeout=TIMEOUT) as resp:
                            fallback_data = json.loads(resp.read().decode())
                        if 'data' in fallback_data and fallback_data['data']:
                            key = handle.lower()
                            result[key] = fallback_data['data'][0]['id']
                            cache[key] = {"id": result[key], "ts": now}
                    except Exception as e2:
                        logging.warning(f"Individual lookup failed for @{handle}: {e2}")
        
        if not no_cache:
            save_id_cache(cache)
    else:
        logging.info(f"All {len(result)} usernames resolved from cache")
    
    return result


def fetch_user_tweets(source: Dict[str, Any], bearer_token: str, cutoff: datetime, user_id: Optional[str] = None) -> Dict[str, Any]:
    """Fetch recent tweets for a Twitter user."""
    source_id = source["id"]
    name = source["name"] 
    handle = source["handle"].lstrip('@')  # Remove @ if present
    priority = source["priority"]
    topics = source["topics"]
    
    for attempt in range(RETRY_COUNT + 1):
        try:
            # Build request parameters
            params = {
                "max_results": min(MAX_TWEETS_PER_USER, 100),  # API limit
                "tweet.fields": "created_at,public_metrics,context_annotations,referenced_tweets",
                "expansions": "author_id",
                "user.fields": "verified,public_metrics"
            }
            
            if not user_id:
                # Fallback: resolve individually if no pre-resolved ID
                user_url = f"{USER_LOOKUP_ENDPOINT}?{urlencode({'usernames': handle})}"
                headers = {
                    "Authorization": f"Bearer {bearer_token}",
                    "User-Agent": "TechDigest/2.0"
                }
                
                req = Request(user_url, headers=headers)
                with urlopen(req, timeout=TIMEOUT) as resp:
                    user_data = json.loads(resp.read().decode())
                    
                if 'data' not in user_data or not user_data['data']:
                    raise ValueError(f"User not found: {handle}")
                    
                user_id = user_data['data'][0]['id']
            
            headers = {
                "Authorization": f"Bearer {bearer_token}",
                "User-Agent": "TechDigest/2.0"
            }
            
            # Rate limit: space out API calls
            time.sleep(0.3)
            
            # Then get user tweets
            tweets_url = f"{API_BASE}/users/{user_id}/tweets?{urlencode(params)}"
            req = Request(tweets_url, headers=headers)
            
            with urlopen(req, timeout=TIMEOUT) as resp:
                tweets_data = json.loads(resp.read().decode())
                
            articles = []
            if 'data' in tweets_data:
                for tweet in tweets_data['data']:
                    created_at = parse_twitter_date(tweet.get('created_at', ''))
                    if not created_at or created_at < cutoff:
                        continue
                        
                    # Filter out retweets and replies for cleaner feed
                    text = tweet.get('text', '')
                    if text.startswith('RT @'):
                        continue
                    # Skip replies (but not tweets that merely mention someone)
                    referenced = tweet.get('referenced_tweets', [])
                    if any(ref.get('type') == 'replied_to' for ref in referenced):
                        continue
                        
                    articles.append({
                        "title": clean_tweet_text(text),
                        "link": f"https://twitter.com/{handle}/status/{tweet['id']}",
                        "date": created_at.isoformat(),
                        "topics": topics[:],
                        "metrics": tweet.get('public_metrics', {}),
                        "tweet_id": tweet['id']
                    })
            
            return {
                "source_id": source_id,
                "source_type": "twitter",
                "name": name,
                "handle": handle,
                "priority": priority,
                "topics": topics,
                "status": "ok",
                "attempts": attempt + 1,
                "count": len(articles),
                "articles": articles,
            }
            
        except HTTPError as e:
            if e.code == 429:  # Rate limit
                error_msg = "Rate limit exceeded"
                logging.warning(f"Rate limit hit for @{handle}, attempt {attempt + 1}")
                if attempt < RETRY_COUNT:
                    # Wait longer for rate limit
                    time.sleep(60)
                    continue
            else:
                error_msg = f"HTTP {e.code}: {e.reason}"
                
        except Exception as e:
            error_msg = str(e)[:100]
            logging.debug(f"Attempt {attempt + 1} failed for @{handle}: {error_msg}")
            
        if attempt < RETRY_COUNT:
            time.sleep(RETRY_DELAY * (2 ** attempt))
            continue
            
        return {
            "source_id": source_id,
            "source_type": "twitter",
            "name": name,
            "handle": handle,
            "priority": priority,
            "topics": topics,
            "status": "error",
            "attempts": attempt + 1,
            "error": error_msg,
            "count": 0,
            "articles": [],
        }


def load_twitter_sources(defaults_dir: Path, config_dir: Optional[Path] = None) -> List[Dict[str, Any]]:
    """Load Twitter sources from unified configuration with overlay support."""
    try:
        from config_loader import load_merged_sources
    except ImportError:
        # Fallback for relative import
        import sys
        sys.path.append(str(Path(__file__).parent))
        from config_loader import load_merged_sources
    
    # Load merged sources from defaults + optional user overlay
    all_sources = load_merged_sources(defaults_dir, config_dir)
    
    # Filter Twitter sources that are enabled
    twitter_sources = []
    for source in all_sources:
        if source.get("type") == "twitter" and source.get("enabled", True):
            if not source.get("handle"):
                logging.warning(f"Twitter source {source.get('id')} missing handle, skipping")
                continue
            twitter_sources.append(source)
            
    logging.info(f"Loaded {len(twitter_sources)} enabled Twitter sources")
    return twitter_sources


def main():
    """Main Twitter fetching function."""
    parser = argparse.ArgumentParser(
        description="Fetch recent tweets from Twitter/X KOL accounts. "
                   "Requires X_BEARER_TOKEN environment variable.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    export X_BEARER_TOKEN="your_token_here"
    python3 fetch-twitter.py
    python3 fetch-twitter.py --defaults config/defaults --config workspace/config --hours 24 -o results.json
    python3 fetch-twitter.py --config workspace/config --verbose  # backward compatibility
        """
    )
    
    parser.add_argument(
        "--defaults",
        type=Path,
        default=Path("config/defaults"),
        help="Default configuration directory with skill defaults (default: config/defaults)"
    )
    
    parser.add_argument(
        "--config",
        type=Path,
        help="User configuration directory for overlays (optional)"
    )
    
    parser.add_argument(
        "--hours",
        type=int,
        default=48,
        help="Time window in hours for tweets (default: 48)"
    )
    
    parser.add_argument(
        "--output", "-o",
        type=Path,
        help="Output JSON path (default: auto-generated temp file)"
    )
    
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose logging"
    )
    
    parser.add_argument(
        "--no-cache",
        action="store_true",
        help="Bypass username→ID cache"
    )
    
    parser.add_argument(
        "--force",
        action="store_true",
        help="Force re-fetch even if cached output exists"
    )
    
    args = parser.parse_args()
    logger = setup_logging(args.verbose)
    
    # Resume support: skip if output exists, is valid JSON, and < 1 hour old
    if args.output and args.output.exists() and not args.force:
        try:
            age_seconds = time.time() - args.output.stat().st_mtime
            if age_seconds < 3600:
                with open(args.output, 'r') as f:
                    json.load(f)
                logger.info(f"Skipping (cached output exists): {args.output}")
                return 0
        except (json.JSONDecodeError, OSError):
            pass
    
    # Check for bearer token
    bearer_token = get_bearer_token()
    if not bearer_token:
        logger.warning("X_BEARER_TOKEN not set. Writing empty result and skipping Twitter fetch.")
        empty_result = {"source": "twitter", "fetched_at": datetime.now(timezone.utc).isoformat(), "tweets": [], "skipped_reason": "X_BEARER_TOKEN not set"}
        output_path = args.output or Path("/tmp/td-twitter.json")
        with open(output_path, "w") as f:
            json.dump(empty_result, f, indent=2)
        print(f"Output (empty): {output_path}")
        return 0
    
    # Auto-generate unique output path if not specified
    if not args.output:
        fd, temp_path = tempfile.mkstemp(prefix="tech-news-digest-twitter-", suffix=".json")
        os.close(fd)
        args.output = Path(temp_path)
    
    try:
        cutoff = datetime.now(timezone.utc) - timedelta(hours=args.hours)
        
        # Backward compatibility: if only --config provided, use old behavior
        if args.config and args.defaults == Path("config/defaults") and not args.defaults.exists():
            logger.debug("Backward compatibility mode: using --config as sole source")
            sources = load_twitter_sources(args.config, None)
        else:
            sources = load_twitter_sources(args.defaults, args.config)
        
        if not sources:
            logger.warning("No Twitter sources found or all disabled")
            
        logger.info(f"Fetching {len(sources)} Twitter accounts (window: {args.hours}h)")
        
        # Batch resolve all usernames to IDs
        all_handles = [s["handle"].lstrip('@') for s in sources]
        user_id_map = batch_resolve_user_ids(all_handles, bearer_token, no_cache=args.no_cache)
        
        results = []
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
            futures = {}
            for source in sources:
                handle = source["handle"].lstrip('@')
                resolved_id = user_id_map.get(handle.lower())
                futures[pool.submit(fetch_user_tweets, source, bearer_token, cutoff, resolved_id)] = source
            
            for future in as_completed(futures):
                result = future.result()
                results.append(result)
                
                if result["status"] == "ok":
                    logger.debug(f"✅ @{result['handle']}: {result['count']} tweets")
                else:
                    logger.debug(f"❌ @{result['handle']}: {result['error']}")

        # Sort: priority first, then by article count
        results.sort(key=lambda x: (not x.get("priority", False), -x.get("count", 0)))

        ok_count = sum(1 for r in results if r["status"] == "ok")
        total_tweets = sum(r.get("count", 0) for r in results)

        output = {
            "generated": datetime.now(timezone.utc).isoformat(),
            "source_type": "twitter",
            "defaults_dir": str(args.defaults),
            "config_dir": str(args.config) if args.config else None,
            "hours": args.hours,
            "sources_total": len(results),
            "sources_ok": ok_count,
            "total_articles": total_tweets,
            "sources": results,
        }

        # Write output
        json_str = json.dumps(output, ensure_ascii=False, indent=2)
        with open(args.output, "w", encoding='utf-8') as f:
            f.write(json_str)

        logger.info(f"✅ Done: {ok_count}/{len(results)} accounts ok, "
                   f"{total_tweets} tweets → {args.output}")
        
        return 0
        
    except Exception as e:
        logger.error(f"💥 Twitter fetch failed: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/fetch-web.py

```python
#!/usr/bin/env python3
"""
Fetch web search results for tech digest topics.

Reads topics.json, performs web searches for each topic's search queries,
and outputs structured JSON with search results tagged by topics.

Usage:
    python3 fetch-web.py [--config CONFIG_DIR] [--freshness 48h] [--output FILE] [--verbose]

Note: This script can use Brave Search API if BRAVE_API_KEY is set, otherwise
it provides a JSON interface for agents to use web_search tool.
"""

import json
import sys
import os
import argparse
import logging
import time
import tempfile
import re
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
from urllib.request import urlopen, Request
from urllib.parse import urlencode

TIMEOUT = 30
MAX_RESULTS_PER_QUERY = 5
RETRY_COUNT = 1
RETRY_DELAY = 2.0

# Brave Search API
BRAVE_API_BASE = "https://api.search.brave.com/res/v1/web/search"


def setup_logging(verbose: bool) -> logging.Logger:
    """Setup logging configuration."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    return logging.getLogger(__name__)


def get_brave_api_key() -> Optional[str]:
    """Get Brave Search API key from environment."""
    return os.getenv('BRAVE_API_KEY')


def detect_brave_rate_limit(api_key: str) -> Tuple[int, int]:
    """Probe Brave API to detect per-second rate limit from response headers.
    
    Returns (max_qps, max_workers) tuple.
    Free/basic plan: 1 QPS → (1, 1)
    Paid plans: 15-20 QPS → (N, min(N, 5))
    """
    try:
        params = urlencode({'q': 'test', 'count': 1})
        url = f"{BRAVE_API_BASE}?{params}"
        req = Request(url, headers={
            'Accept': 'application/json',
            'X-Subscription-Token': api_key,
            'User-Agent': 'TechDigest/2.0'
        })
        with urlopen(req, timeout=TIMEOUT) as resp:
            limit_header = resp.headers.get('x-ratelimit-limit', '1')
            per_second = int(limit_header.split(',')[0].strip())
            resp.read()
            
        if per_second >= 10:
            workers = min(per_second // 2, 5)
            logging.info(f"Brave API paid plan detected: {per_second} QPS → {workers} parallel workers")
            return per_second, workers
        else:
            logging.info(f"Brave API free/basic plan: {per_second} QPS → sequential with 1s delay")
            return per_second, 1
    except Exception as e:
        logging.warning(f"Rate limit detection failed: {e}, defaulting to conservative 1 QPS")
        return 1, 1


def search_brave(query: str, api_key: str, freshness: Optional[str] = None) -> Dict[str, Any]:
    """Perform search using Brave Search API."""
    params = {
        'q': query,
        'count': MAX_RESULTS_PER_QUERY,
        'search_lang': 'en',
        'country': 'ALL',
        'safesearch': 'moderate',
        'text_decorations': 'false'
    }
    
    if freshness:
        params['freshness'] = freshness
    
    url = f"{BRAVE_API_BASE}?{urlencode(params)}"
    headers = {
        'Accept': 'application/json',
        'X-Subscription-Token': api_key,
        'User-Agent': 'TechDigest/2.0'
    }
    
    try:
        req = Request(url, headers=headers)
        with urlopen(req, timeout=TIMEOUT) as resp:
            raw = resp.read()
            # Handle gzip if server sends it anyway
            if raw[:2] == b'\x1f\x8b':
                import gzip
                raw = gzip.decompress(raw)
            data = json.loads(raw.decode())
            
        results = []
        if 'web' in data and 'results' in data['web']:
            for result in data['web']['results']:
                results.append({
                    'title': result.get('title', ''),
                    'link': result.get('url', ''),
                    'snippet': result.get('description', ''),
                    'date': datetime.now(timezone.utc).isoformat()  # Search timestamp
                })
                
        return {
            'status': 'ok',
            'query': query,
            'results': results,
            'total': len(results)
        }
        
    except Exception as e:
        return {
            'status': 'error',
            'query': query,
            'error': str(e)[:100],
            'results': [],
            'total': 0
        }


def filter_content(text: str, must_include: List[str], exclude: List[str]) -> bool:
    """Check if content matches inclusion/exclusion criteria."""
    text_lower = text.lower()

    # Check must_include (any match)
    if must_include:
        has_required = any(keyword.lower() in text_lower for keyword in must_include)
        if not has_required:
            return False

    # Check exclude (any match disqualifies)
    if exclude:
        has_excluded = any(keyword.lower() in text_lower for keyword in exclude)
        if has_excluded:
            return False
            
    return True


def search_topic_brave(topic: Dict[str, Any], api_key: str, freshness: Optional[str] = None,
                       max_workers: int = 1, delay: float = 0.5) -> Dict[str, Any]:
    """Search all queries for a topic using Brave API.
    
    Args:
        max_workers: Number of parallel search threads (1 = sequential)
        delay: Delay between requests in sequential mode (ignored when parallel)
    """
    topic_id = topic["id"]
    queries = topic["search"]["queries"]
    must_include = topic["search"].get("must_include", [])
    exclude = topic["search"].get("exclude", [])
    
    all_results = []
    query_stats = []
    
    if max_workers > 1:
        with ThreadPoolExecutor(max_workers=max_workers) as pool:
            futures = {pool.submit(search_brave, q, api_key, freshness): q for q in queries}
            for future in as_completed(futures):
                search_result = future.result()
                query_stats.append({
                    'query': search_result['query'],
                    'status': search_result['status'],
                    'count': search_result['total']
                })
                if search_result['status'] == 'ok':
                    for result in search_result['results']:
                        combined_text = f"{result['title']} {result['snippet']}"
                        if filter_content(combined_text, must_include, exclude):
                            result['topics'] = [topic_id]
                            all_results.append(result)
    else:
        for query in queries:
            search_result = search_brave(query, api_key, freshness)
            query_stats.append({
                'query': query,
                'status': search_result['status'],
                'count': search_result['total']
            })
            if search_result['status'] == 'ok':
                for result in search_result['results']:
                    combined_text = f"{result['title']} {result['snippet']}"
                    if filter_content(combined_text, must_include, exclude):
                        result['topics'] = [topic_id]
                        all_results.append(result)
            time.sleep(delay)
    
    return {
        'topic_id': topic_id,
        'status': 'ok',
        'queries_executed': len(queries),
        'queries_ok': sum(1 for q in query_stats if q['status'] == 'ok'),
        'query_stats': query_stats,
        'count': len(all_results),
        'articles': all_results
    }


def generate_search_interface(topic: Dict[str, Any]) -> Dict[str, Any]:
    """Generate JSON interface for agent web search."""
    topic_id = topic["id"]
    queries = topic["search"]["queries"]
    must_include = topic["search"].get("must_include", [])
    exclude = topic["search"].get("exclude", [])
    
    return {
        'topic_id': topic_id,
        'status': 'interface',
        'search_required': True,
        'queries': queries,
        'filters': {
            'must_include': must_include,
            'exclude': exclude
        },
        'instructions': [
            f"Use web_search tool for each query in 'queries' list",
            f"Filter results using 'filters.must_include' and 'filters.exclude'",
            f"Tag matching articles with topic: '{topic_id}'",
            f"Expected max results per query: {MAX_RESULTS_PER_QUERY}"
        ],
        'count': 0,
        'articles': []
    }


def load_topics(defaults_dir: Path, config_dir: Optional[Path] = None) -> List[Dict[str, Any]]:
    """Load topics from configuration with overlay support."""
    try:
        from config_loader import load_merged_topics
    except ImportError:
        # Fallback for relative import
        import sys
        sys.path.append(str(Path(__file__).parent))
        from config_loader import load_merged_topics
    
    # Load merged topics from defaults + optional user overlay
    topics = load_merged_topics(defaults_dir, config_dir)
    logging.info(f"Loaded {len(topics)} topics for web search")
    return topics


def convert_freshness(hours: int) -> str:
    """Convert hours to Brave API freshness format."""
    if hours <= 24:
        return "pd"  # past day
    elif hours <= 168:  # 7 days
        return "pw"  # past week
    elif hours <= 720:  # 30 days
        return "pm"  # past month
    else:
        return "py"  # past year


def main():
    """Main web search function."""
    parser = argparse.ArgumentParser(
        description="Perform web searches for tech digest topics. "
                   "Can use Brave Search API (BRAVE_API_KEY) or generate interface for agents.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    # With Brave API
    export BRAVE_API_KEY="your_key_here"
    python3 fetch-web.py --defaults config/defaults --config workspace/config --freshness 24h
    
    # Without API (generates interface)
    python3 fetch-web.py --config workspace/config --output web-search-interface.json  # backward compatibility
        """
    )
    
    parser.add_argument(
        "--defaults",
        type=Path,
        default=Path("config/defaults"),
        help="Default configuration directory with skill defaults (default: config/defaults)"
    )
    
    parser.add_argument(
        "--config",
        type=Path,
        help="User configuration directory for overlays (optional)"
    )
    
    parser.add_argument(
        "--freshness",
        default="48h",
        help="Search freshness: 24h, 48h, 1w, 1m (default: 48h)"
    )
    
    parser.add_argument(
        "--output", "-o",
        type=Path,
        help="Output JSON path (default: auto-generated temp file)"
    )
    
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose logging"
    )
    
    parser.add_argument(
        "--force",
        action="store_true",
        help="Force re-fetch even if cached output exists"
    )
    
    args = parser.parse_args()
    logger = setup_logging(args.verbose)
    
    # Resume support: skip if output exists, is valid JSON, and < 1 hour old
    if args.output and args.output.exists() and not args.force:
        try:
            age_seconds = time.time() - args.output.stat().st_mtime
            if age_seconds < 3600:
                with open(args.output, 'r') as f:
                    json.load(f)
                logger.info(f"Skipping (cached output exists): {args.output}")
                return 0
        except (json.JSONDecodeError, OSError):
            pass
    
    # Auto-generate unique output path if not specified
    if not args.output:
        fd, temp_path = tempfile.mkstemp(prefix="tech-news-digest-web-", suffix=".json")
        os.close(fd)
        args.output = Path(temp_path)
    
    try:
        # Backward compatibility: if only --config provided, use old behavior
        if args.config and args.defaults == Path("config/defaults") and not args.defaults.exists():
            logger.debug("Backward compatibility mode: using --config as sole source")
            topics = load_topics(args.config, None)
        else:
            topics = load_topics(args.defaults, args.config)
        
        if not topics:
            logger.warning("No topics found")
            return 1
            
        # Check for Brave API
        api_key = get_brave_api_key()
        if api_key:
            logger.info(f"Using Brave Search API for {len(topics)} topics")
            
            # Detect rate limit to decide concurrency
            max_qps, max_workers = detect_brave_rate_limit(api_key)
            delay = 1.0 / max_qps if max_workers == 1 else 0
            
            # Convert freshness to Brave API format
            # Accept both Brave native (pd/pw/pm/py) and human-friendly (24h/48h/1w/1m)
            if args.freshness in ('pd', 'pw', 'pm', 'py'):
                brave_freshness = args.freshness
            else:
                freshness_map = {'1w': 168, '1m': 720, '1y': 8760}
                if args.freshness in freshness_map:
                    freshness_hours = freshness_map[args.freshness]
                else:
                    try:
                        freshness_hours = int(args.freshness.rstrip('h'))
                    except ValueError:
                        logger.warning(f"Unrecognized freshness format '{args.freshness}', defaulting to 48h")
                        freshness_hours = 48
                brave_freshness = convert_freshness(freshness_hours)
            
            results = []
            for topic in topics:
                if not topic.get("search", {}).get("queries"):
                    logger.debug(f"Topic {topic['id']} has no search queries, skipping")
                    continue
                    
                logger.debug(f"Searching topic: {topic['id']}")
                result = search_topic_brave(topic, api_key, brave_freshness,
                                           max_workers=max_workers, delay=delay)
                results.append(result)
            
            total_articles = sum(r.get("count", 0) for r in results)
            ok_topics = sum(1 for r in results if r["status"] == "ok")
            
            output = {
                "generated": datetime.now(timezone.utc).isoformat(),
                "source_type": "web",
                "defaults_dir": str(args.defaults),
                "config_dir": str(args.config) if args.config else None,
                "freshness": args.freshness,
                "api_used": "brave",
                "topics_total": len(results),
                "topics_ok": ok_topics,
                "total_articles": total_articles,
                "topics": results
            }
            
            logger.info(f"✅ Searched {ok_topics}/{len(results)} topics, "
                       f"{total_articles} articles found")
            
        else:
            logger.info("No BRAVE_API_KEY found, generating search interface for agents")
            
            results = []
            for topic in topics:
                if not topic.get("search", {}).get("queries"):
                    continue
                result = generate_search_interface(topic)
                results.append(result)
            
            output = {
                "generated": datetime.now(timezone.utc).isoformat(),
                "source_type": "web",
                "defaults_dir": str(args.defaults),
                "config_dir": str(args.config) if args.config else None,
                "freshness": args.freshness,
                "api_used": "interface",
                "topics_total": len(results),
                "topics_ok": 0,  # Requires manual execution
                "total_articles": 0,
                "topics": results,
                "agent_instructions": [
                    "This file contains search interface for web_search tool",
                    "For each topic, execute the queries using web_search",
                    "Apply the filters (must_include/exclude) to results",
                    "Tag matching articles with the topic_id",
                    "Update this file with results for merge-sources.py"
                ]
            }
            
            logger.info(f"✅ Generated search interface for {len(results)} topics")

        # Write output
        json_str = json.dumps(output, ensure_ascii=False, indent=2)
        with open(args.output, "w", encoding='utf-8') as f:
            f.write(json_str)

        logger.info(f"Output written to: {args.output}")
        return 0
        
    except Exception as e:
        logger.error(f"💥 Web search failed: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/merge-sources.py

```python
#!/usr/bin/env python3
"""
Merge data from all sources (RSS, Twitter, Web) with quality scoring.

Reads output from fetch-rss.py, fetch-twitter.py, and fetch-web.py,
merges articles, removes duplicates, applies quality scoring, and
groups by topics for final digest output.

Usage:
    python3 merge-sources.py [--rss FILE] [--twitter FILE] [--web FILE] [--output FILE] [--verbose]
"""

import json
import sys
import os
import argparse
import logging
import tempfile
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Dict, List, Any, Optional, Set
from difflib import SequenceMatcher
from urllib.parse import urlparse

# Quality scoring weights
SCORE_MULTI_SOURCE = 5      # Article appears in multiple sources
SCORE_PRIORITY_SOURCE = 3   # From high-priority source
SCORE_RECENT = 2            # Recent article (< 24h)
SCORE_ENGAGEMENT_VIRAL = 5   # Viral tweet (1000+ likes or 500+ RTs)
SCORE_ENGAGEMENT_HIGH = 3    # High engagement (500+ likes or 200+ RTs)
SCORE_ENGAGEMENT_MED = 2     # Medium engagement (100+ likes or 50+ RTs)
SCORE_ENGAGEMENT_LOW = 1     # Some engagement (50+ likes or 20+ RTs)
PENALTY_DUPLICATE = -10     # Duplicate/very similar title
PENALTY_OLD_REPORT = -5     # Already in previous digest

# Deduplication thresholds
TITLE_SIMILARITY_THRESHOLD = 0.85
DOMAIN_DUPLICATE_THRESHOLD = 0.95


def setup_logging(verbose: bool) -> logging.Logger:
    """Setup logging configuration."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    return logging.getLogger(__name__)


def load_source_data(file_path: Optional[Path]) -> Dict[str, Any]:
    """Load source data from JSON file."""
    if not file_path or not file_path.exists():
        return {"sources": [], "total_articles": 0}
        
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return data
    except Exception as e:
        logging.warning(f"Failed to load {file_path}: {e}")
        return {"sources": [], "total_articles": 0}


def normalize_title(title: str) -> str:
    """Normalize title for comparison."""
    # Remove common prefixes/suffixes
    title = re.sub(r'^(RT\s+@\w+:\s*)', '', title, flags=re.IGNORECASE)
    title = re.sub(r'\s*[|\-–]\s*[^|]*$', '', title)  # Remove " | Site Name" endings
    
    # Normalize whitespace and punctuation
    title = re.sub(r'\s+', ' ', title).strip()
    title = re.sub(r'[^\w\s]', '', title.lower())
    
    return title


def calculate_title_similarity(title1: str, title2: str) -> float:
    """Calculate similarity between two titles."""
    norm1 = normalize_title(title1)
    norm2 = normalize_title(title2)
    
    if not norm1 or not norm2:
        return 0.0
        
    return SequenceMatcher(None, norm1, norm2).ratio()


def get_domain(url: str) -> str:
    """Extract domain from URL."""
    try:
        return urlparse(url).netloc.lower().replace('www.', '')
    except Exception:
        return ''


def calculate_base_score(article: Dict[str, Any], source: Dict[str, Any]) -> float:
    """Calculate base quality score for an article."""
    score = 0.0
    
    # Priority source bonus
    if source.get("priority", False):
        score += SCORE_PRIORITY_SOURCE
        
    # Recency bonus (< 24 hours)
    try:
        article_date = datetime.fromisoformat(article["date"].replace('Z', '+00:00'))
        hours_old = (datetime.now(timezone.utc) - article_date).total_seconds() / 3600
        if hours_old < 24:
            score += SCORE_RECENT
    except Exception:
        pass
    
    # Twitter engagement bonus (tiered)
    if source.get("source_type") == "twitter" and "metrics" in article:
        metrics = article["metrics"]
        likes = metrics.get("like_count", 0)
        retweets = metrics.get("retweet_count", 0)
        
        if likes >= 1000 or retweets >= 500:
            score += SCORE_ENGAGEMENT_VIRAL
        elif likes >= 500 or retweets >= 200:
            score += SCORE_ENGAGEMENT_HIGH
        elif likes >= 100 or retweets >= 50:
            score += SCORE_ENGAGEMENT_MED
        elif likes >= 50 or retweets >= 20:
            score += SCORE_ENGAGEMENT_LOW
            
    return score


def _extract_tokens(title: str) -> Set[str]:
    """Extract significant tokens from a normalized title for bucketing."""
    norm = normalize_title(title)
    # Split into tokens, filter short/common words
    stopwords = {'the', 'a', 'an', 'is', 'are', 'was', 'were', 'in', 'on', 'at',
                 'to', 'for', 'of', 'and', 'or', 'with', 'by', 'from', 'as', 'it',
                 'its', 'that', 'this', 'be', 'has', 'had', 'have', 'not', 'but',
                 'what', 'how', 'new', 'will', 'can', 'do', 'does', 'did'}
    tokens = set()
    for word in norm.split():
        if len(word) >= 3 and word not in stopwords:
            tokens.add(word)
    return tokens


def _build_token_buckets(articles: List[Dict[str, Any]]) -> Dict[int, Set[int]]:
    """Build token-based buckets mapping each article index to candidate duplicate indices.
    
    Two articles are candidates if they share 2+ significant tokens.
    Returns dict: article_index -> set of candidate article indices to compare against.
    """
    from collections import defaultdict
    
    # token -> list of article indices
    token_to_indices: Dict[str, List[int]] = defaultdict(list)
    article_tokens: List[Set[str]] = []
    
    for i, article in enumerate(articles):
        tokens = _extract_tokens(article.get("title", ""))
        article_tokens.append(tokens)
        for token in tokens:
            token_to_indices[token].append(i)
    
    # For each article, find candidates sharing 2+ tokens
    candidates: Dict[int, Set[int]] = defaultdict(set)
    for i, tokens in enumerate(article_tokens):
        # Count how many tokens each other article shares with this one
        overlap_count: Dict[int, int] = defaultdict(int)
        for token in tokens:
            for j in token_to_indices[token]:
                if j != i:
                    overlap_count[j] += 1
        for j, count in overlap_count.items():
            if count >= 2:
                candidates[i].add(j)
    
    return candidates


def deduplicate_articles(articles: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Remove duplicate articles based on title similarity.
    
    Uses token-based bucketing to avoid O(n²) SequenceMatcher comparisons.
    Only articles sharing 2+ significant title tokens are compared.
    Domain saturation is handled separately per-topic after grouping.
    """
    if not articles:
        return articles
        
    deduplicated = []
    
    # Sort by quality score (highest first) to keep best versions
    articles.sort(key=lambda x: x.get("quality_score", 0), reverse=True)
    
    # Build token buckets for candidate pairs
    candidates = _build_token_buckets(articles)
    
    # Track which indices have been marked as duplicates
    duplicate_indices: Set[int] = set()
    
    for i, article in enumerate(articles):
        if i in duplicate_indices:
            continue
        
        title = article.get("title", "")
        
        # Mark future candidates as duplicates using SequenceMatcher (only within bucket)
        for j in candidates.get(i, set()):
            if j > i and j not in duplicate_indices:
                other_title = articles[j].get("title", "")
                similarity = calculate_title_similarity(title, other_title)
                if similarity >= TITLE_SIMILARITY_THRESHOLD:
                    logging.debug(f"Title duplicate: '{other_title}' ~= '{title}' ({similarity:.2f})")
                    duplicate_indices.add(j)
            
        deduplicated.append(article)
        
    logging.info(f"Deduplication: {len(articles)} → {len(deduplicated)} articles")
    return deduplicated


def apply_domain_limits(articles: List[Dict[str, Any]], max_per_domain: int = 3) -> List[Dict[str, Any]]:
    """Limit articles per domain within a single topic group.
    
    Should be called per-topic after group_by_topics() to ensure
    each topic gets its own domain budget.
    """
    domain_counts: Dict[str, int] = {}
    result = []
    for article in articles:
        domain = get_domain(article.get("link", ""))
        if domain:
            count = domain_counts.get(domain, 0)
            if count >= max_per_domain:
                logging.debug(f"Domain limit ({max_per_domain}): skipping {domain} article in topic")
                continue
            domain_counts[domain] = count + 1
        result.append(article)
    return result


def merge_article_sources(articles: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Merge articles that appear from multiple sources."""
    if not articles:
        return articles
        
    # Group articles by normalized title
    title_groups = {}
    for article in articles:
        norm_title = normalize_title(article.get("title", ""))
        if norm_title not in title_groups:
            title_groups[norm_title] = []
        title_groups[norm_title].append(article)
    
    merged = []
    for group in title_groups.values():
        if len(group) == 1:
            merged.append(group[0])
        else:
            # Multiple sources for same story - merge and boost score
            primary = max(group, key=lambda x: x.get("quality_score", 0))
            
            # Collect all source types
            source_types = set(article.get("source_type", "") for article in group)
            source_names = [article.get("source_name", "") for article in group]
            
            # Multi-source bonus
            multi_source_bonus = len(source_types) * SCORE_MULTI_SOURCE
            primary["quality_score"] = primary.get("quality_score", 0) + multi_source_bonus
            
            # Add metadata about multiple sources
            primary["multi_source"] = True
            primary["source_count"] = len(group)
            primary["all_sources"] = source_names[:3]  # Limit to avoid bloat
            
            logging.debug(f"Merged {len(group)} sources for: '{primary['title'][:50]}...'")
            merged.append(primary)
            
    return merged


def load_previous_digests(archive_dir: Path, days: int = 7) -> Set[str]:
    """Load titles from previous digests to avoid repeats."""
    if not archive_dir.exists():
        return set()
        
    seen_titles = set()
    cutoff = datetime.now() - timedelta(days=days)
    
    try:
        for file_path in archive_dir.glob("*.md"):
            # Extract date from filename
            match = re.search(r'(\d{4}-\d{2}-\d{2})', file_path.name)
            if match:
                try:
                    file_date = datetime.strptime(match.group(1), "%Y-%m-%d")
                    if file_date < cutoff:
                        continue
                except ValueError:
                    continue
                    
            # Extract titles from markdown
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            # Simple title extraction (assumes format like "- [Title](link)")
            for match in re.finditer(r'-\s*\[([^\]]+)\]', content):
                title = normalize_title(match.group(1))
                if title:
                    seen_titles.add(title)
                    
    except Exception as e:
        logging.debug(f"Failed to load previous digests: {e}")
        
    logging.info(f"Loaded {len(seen_titles)} titles from previous {days} days")
    return seen_titles


def apply_previous_digest_penalty(articles: List[Dict[str, Any]], 
                                previous_titles: Set[str]) -> List[Dict[str, Any]]:
    """Apply penalty to articles that appeared in previous digests."""
    if not previous_titles:
        return articles
        
    penalized_count = 0
    for article in articles:
        norm_title = normalize_title(article.get("title", ""))
        if norm_title in previous_titles:
            article["quality_score"] = article.get("quality_score", 0) + PENALTY_OLD_REPORT
            article["in_previous_digest"] = True
            penalized_count += 1
            
    logging.info(f"Applied previous digest penalty to {penalized_count} articles")
    return articles


def group_by_topics(articles: List[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
    """Group articles by their topics."""
    topic_groups = {}
    
    for article in articles:
        topics = article.get("topics", [])
        if not topics:
            topics = ["uncategorized"]
            
        for topic in topics:
            if topic not in topic_groups:
                topic_groups[topic] = []
            
            # Add copy with single topic for cleaner grouping
            article_copy = article.copy()
            article_copy["primary_topic"] = topic
            topic_groups[topic].append(article_copy)
    
    # Sort articles within each topic by quality score
    for topic in topic_groups:
        topic_groups[topic].sort(key=lambda x: x.get("quality_score", 0), reverse=True)
        
    return topic_groups


def main():
    """Main merge and scoring function."""
    parser = argparse.ArgumentParser(
        description="Merge articles from all sources with quality scoring and deduplication.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    python3 merge-sources.py --rss rss.json --twitter twitter.json --web web.json
    python3 merge-sources.py --rss rss.json --output merged.json --verbose
    python3 merge-sources.py --archive-dir workspace/archive/tech-digest
        """
    )
    
    parser.add_argument(
        "--rss",
        type=Path,
        help="RSS fetch results JSON file"
    )
    
    parser.add_argument(
        "--twitter",
        type=Path,
        help="Twitter fetch results JSON file"
    )
    
    parser.add_argument(
        "--web",
        type=Path,
        help="Web search results JSON file"
    )
    
    parser.add_argument(
        "--github",
        type=Path,
        help="GitHub releases results JSON file"
    )
    
    parser.add_argument(
        "--reddit",
        type=Path,
        help="Reddit posts results JSON file"
    )
    
    parser.add_argument(
        "--output", "-o",
        type=Path,
        help="Output JSON path (default: auto-generated temp file)"
    )
    
    parser.add_argument(
        "--archive-dir",
        type=Path,
        help="Archive directory for previous digest penalty"
    )
    
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose logging"
    )
    
    args = parser.parse_args()
    logger = setup_logging(args.verbose)
    
    # Auto-generate unique output path if not specified
    if not args.output:
        fd, temp_path = tempfile.mkstemp(prefix="tech-news-digest-merged-", suffix=".json")
        os.close(fd)
        args.output = Path(temp_path)
    
    try:
        # Load source data
        rss_data = load_source_data(args.rss)
        twitter_data = load_source_data(args.twitter)
        web_data = load_source_data(args.web)
        github_data = load_source_data(args.github)
        reddit_data = load_source_data(getattr(args, 'reddit', None))
        
        logger.info(f"Loaded sources - RSS: {rss_data.get('total_articles', 0)}, "
                   f"Twitter: {twitter_data.get('total_articles', 0)}, "
                   f"Web: {web_data.get('total_articles', 0)}, "
                   f"GitHub: {github_data.get('total_articles', 0)}, "
                   f"Reddit: {reddit_data.get('total_posts', 0)}")
        
        # Collect all articles with source context
        all_articles = []
        
        # Process RSS articles
        for source in rss_data.get("sources", []):
            for article in source.get("articles", []):
                article["source_type"] = "rss"
                article["source_name"] = source.get("name", "")
                article["source_id"] = source.get("source_id", "")
                article["quality_score"] = calculate_base_score(article, source)
                all_articles.append(article)
        
        # Process Twitter articles
        for source in twitter_data.get("sources", []):
            for article in source.get("articles", []):
                article["source_type"] = "twitter"
                article["source_name"] = f"@{source.get('handle', '')}"
                article["display_name"] = source.get("name", "")
                article["source_id"] = source.get("source_id", "")
                article["quality_score"] = calculate_base_score(article, source)
                all_articles.append(article)
        
        # Process Web articles
        for topic_result in web_data.get("topics", []):
            for article in topic_result.get("articles", []):
                article["source_type"] = "web"
                article["source_name"] = "Web Search"
                article["source_id"] = f"web-{topic_result.get('topic_id', '')}"
                # Build a minimal source dict so web articles go through the same scoring
                web_source = {
                    "source_type": "web",
                    "priority": False,
                }
                article["quality_score"] = calculate_base_score(article, web_source)
                all_articles.append(article)
        
        # Process GitHub articles
        for source in github_data.get("sources", []):
            for article in source.get("articles", []):
                article["source_type"] = "github"
                article["source_name"] = source.get("name", "")
                article["source_id"] = source.get("source_id", "")
                article["quality_score"] = calculate_base_score(article, source)
                all_articles.append(article)
        
        # Process Reddit articles
        for source in reddit_data.get("subreddits", []):
            for article in source.get("articles", []):
                article["source_type"] = "reddit"
                article["source_name"] = f"r/{source.get('subreddit', '')}"
                article["source_id"] = source.get("source_id", "")
                reddit_source = {
                    "source_type": "reddit",
                    "priority": source.get("priority", False),
                }
                article["quality_score"] = calculate_base_score(article, reddit_source)
                # Reddit score bonus
                score = article.get("score", 0)
                if score > 500:
                    article["quality_score"] += 5
                elif score > 200:
                    article["quality_score"] += 3
                elif score > 100:
                    article["quality_score"] += 1
                all_articles.append(article)
        
        total_collected = len(all_articles)
        logger.info(f"Total articles collected: {total_collected}")
        
        # Load previous digest titles for penalty
        previous_titles = set()
        if args.archive_dir:
            previous_titles = load_previous_digests(args.archive_dir)
        
        # Apply previous digest penalty
        all_articles = apply_previous_digest_penalty(all_articles, previous_titles)
        
        # Merge multi-source articles
        all_articles = merge_article_sources(all_articles)
        logger.info(f"After merging multi-source: {len(all_articles)}")
        
        # Deduplicate articles
        all_articles = deduplicate_articles(all_articles)
        
        # Group by topics
        topic_groups = group_by_topics(all_articles)
        
        # Apply per-topic domain limits (max 3 articles per domain per topic)
        for topic in topic_groups:
            before = len(topic_groups[topic])
            topic_groups[topic] = apply_domain_limits(topic_groups[topic])
            after = len(topic_groups[topic])
            if before != after:
                logger.info(f"Domain limits ({topic}): {before} → {after}")
        
        # Generate summary stats (use deduplicated count, not topic-grouped which double-counts)
        total_final = len(all_articles)
        topic_counts = {topic: len(articles) for topic, articles in topic_groups.items()}
        
        output = {
            "generated": datetime.now(timezone.utc).isoformat(),
            "input_sources": {
                "rss_articles": rss_data.get("total_articles", 0),
                "twitter_articles": twitter_data.get("total_articles", 0),
                "web_articles": web_data.get("total_articles", 0),
                "github_articles": github_data.get("total_articles", 0),
                "reddit_posts": reddit_data.get("total_posts", 0),
                "total_input": total_collected
            },
            "processing": {
                "deduplication_applied": True,
                "multi_source_merging": True,
                "previous_digest_penalty": len(previous_titles) > 0,
                "quality_scoring": True
            },
            "output_stats": {
                "total_articles": total_final,
                "topics_count": len(topic_groups),
                "topic_distribution": topic_counts
            },
            "topics": {
                topic: {
                    "count": len(articles),
                    "articles": articles
                } for topic, articles in topic_groups.items()
            }
        }
        
        # Write output
        json_str = json.dumps(output, ensure_ascii=False, indent=2)
        with open(args.output, "w", encoding='utf-8') as f:
            f.write(json_str)
        
        logger.info(f"✅ Merged and scored articles:")
        logger.info(f"   Input: {total_collected} articles")
        logger.info(f"   Output: {total_final} articles across {len(topic_groups)} topics")
        logger.info(f"   File: {args.output}")
        
        return 0
        
    except Exception as e:
        logger.error(f"💥 Merge failed: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/run-pipeline.py

```python
#!/usr/bin/env python3
"""
Unified data collection pipeline for tech-news-digest.

Runs all 5 fetch steps (RSS, Twitter, GitHub, Reddit, Web) in parallel,
then merges + deduplicates + scores into a single output JSON.

Replaces the agent's sequential 6-step tool-call loop with one command,
eliminating ~60-120s of LLM round-trip overhead.

Usage:
    python3 run-pipeline.py \
      --defaults <SKILL_DIR>/config/defaults \
      --config <WORKSPACE>/config \
      --hours 48 --freshness pd \
      --archive-dir <WORKSPACE>/archive/tech-news-digest/ \
      --output /tmp/td-merged.json \
      --verbose
"""

import json
import sys
import os
import subprocess
import time
import argparse
import logging
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Dict, Any

SCRIPTS_DIR = Path(__file__).parent
DEFAULT_TIMEOUT = 180  # per-step timeout in seconds


def setup_logging(verbose: bool) -> logging.Logger:
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%H:%M:%S",
    )
    return logging.getLogger(__name__)


def run_step(
    name: str,
    script: str,
    args_list: list,
    output_path: Path,
    timeout: int = DEFAULT_TIMEOUT,
    force: bool = False,
) -> Dict[str, Any]:
    """Run a fetch script as a subprocess, return result metadata."""
    t0 = time.time()
    cmd = [sys.executable, str(SCRIPTS_DIR / script)] + args_list + [
        "--output", str(output_path),
    ]
    if force:
        cmd.append("--force")

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            env=os.environ,
        )
        elapsed = time.time() - t0
        ok = result.returncode == 0

        # Try to read output stats
        count = 0
        if ok and output_path.exists():
            try:
                with open(output_path) as f:
                    data = json.load(f)
                count = (
                    data.get("total_articles")
                    or data.get("total_posts")
                    or data.get("total_releases")
                    or data.get("total_results")
                    or 0
                )
            except (json.JSONDecodeError, OSError):
                pass

        return {
            "name": name,
            "status": "ok" if ok else "error",
            "elapsed_s": round(elapsed, 1),
            "count": count,
            "stderr_tail": (result.stderr or "").strip().split("\n")[-3:] if not ok else [],
        }

    except subprocess.TimeoutExpired:
        elapsed = time.time() - t0
        return {
            "name": name,
            "status": "timeout",
            "elapsed_s": round(elapsed, 1),
            "count": 0,
            "stderr_tail": [f"Killed after {timeout}s"],
        }
    except Exception as e:
        elapsed = time.time() - t0
        return {
            "name": name,
            "status": "error",
            "elapsed_s": round(elapsed, 1),
            "count": 0,
            "stderr_tail": [str(e)],
        }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run the full tech-news-digest data pipeline in one shot.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--defaults", type=Path, required=True, help="Skill defaults config dir")
    parser.add_argument("--config", type=Path, default=None, help="User config overlay dir")
    parser.add_argument("--hours", type=int, default=48, help="Time window in hours")
    parser.add_argument("--freshness", type=str, default="pd", help="Web search freshness (pd/pw/pm)")
    parser.add_argument("--archive-dir", type=Path, default=None, help="Archive dir for dedup penalty")
    parser.add_argument("--output", "-o", type=Path, default=Path("/tmp/td-merged.json"), help="Final merged output")
    parser.add_argument("--step-timeout", type=int, default=DEFAULT_TIMEOUT, help="Per-step timeout (seconds)")
    parser.add_argument("--verbose", "-v", action="store_true")
    parser.add_argument("--force", action="store_true", help="Force re-fetch ignoring caches")

    args = parser.parse_args()
    logger = setup_logging(args.verbose)

    # Intermediate output paths (unique per run to avoid cross-run cache pollution)
    import tempfile
    _run_dir = tempfile.mkdtemp(prefix="td-pipeline-")
    tmp_rss = Path(_run_dir) / "rss.json"
    tmp_twitter = Path(_run_dir) / "twitter.json"
    tmp_github = Path(_run_dir) / "github.json"
    tmp_reddit = Path(_run_dir) / "reddit.json"
    tmp_web = Path(_run_dir) / "web.json"
    logger.info(f"📁 Run directory: {_run_dir}")

    # Common args for all fetch scripts
    common = ["--defaults", str(args.defaults)]
    if args.config:
        common += ["--config", str(args.config)]
    common += ["--hours", str(args.hours)]
    verbose_flag = ["--verbose"] if args.verbose else []

    # Define the 5 parallel fetch steps
    steps = [
        ("RSS", "fetch-rss.py", common + verbose_flag, tmp_rss),
        ("Twitter", "fetch-twitter.py", common + verbose_flag, tmp_twitter),
        ("GitHub", "fetch-github.py", common + verbose_flag, tmp_github),
        ("Reddit", "fetch-reddit.py", common + verbose_flag, tmp_reddit),
        ("Web", "fetch-web.py",
         ["--defaults", str(args.defaults)]
         + (["--config", str(args.config)] if args.config else [])
         + ["--freshness", args.freshness]
         + verbose_flag,
         tmp_web),
    ]

    logger.info(f"🚀 Starting pipeline: {len(steps)} sources, {args.hours}h window, freshness={args.freshness}")
    t_start = time.time()

    # Phase 1: Parallel fetch
    step_results = []
    with ThreadPoolExecutor(max_workers=5) as pool:
        futures = {}
        for name, script, step_args, out_path in steps:
            f = pool.submit(run_step, name, script, step_args, out_path, args.step_timeout, args.force)
            futures[f] = name

        for future in as_completed(futures):
            res = future.result()
            step_results.append(res)
            status_icon = {"ok": "✅", "error": "❌", "timeout": "⏰"}.get(res["status"], "?")
            logger.info(f"  {status_icon} {res['name']}: {res['count']} items ({res['elapsed_s']}s)")
            if res["status"] != "ok" and res["stderr_tail"]:
                for line in res["stderr_tail"]:
                    logger.debug(f"    {line}")

    fetch_elapsed = time.time() - t_start
    logger.info(f"📡 Fetch phase done in {fetch_elapsed:.1f}s")

    # Phase 2: Merge
    logger.info("🔀 Merging & scoring...")
    merge_args = ["--verbose"] if args.verbose else []
    for flag, path in [("--rss", tmp_rss), ("--twitter", tmp_twitter),
                       ("--github", tmp_github), ("--reddit", tmp_reddit),
                       ("--web", tmp_web)]:
        if path.exists():
            merge_args += [flag, str(path)]
    if args.archive_dir:
        merge_args += ["--archive-dir", str(args.archive_dir)]
    merge_args += ["--output", str(args.output)]

    merge_result = run_step("Merge", "merge-sources.py", merge_args, args.output, timeout=60, force=False)

    total_elapsed = time.time() - t_start

    # Summary
    logger.info(f"{'=' * 50}")
    logger.info(f"📊 Pipeline Summary ({total_elapsed:.1f}s total)")
    for r in step_results:
        logger.info(f"   {r['name']:10s} {r['status']:7s} {r['count']:4d} items  {r['elapsed_s']:5.1f}s")
    logger.info(f"   {'Merge':10s} {merge_result['status']:7s} {merge_result.get('count',0):4d} items  {merge_result['elapsed_s']:5.1f}s")
    logger.info(f"   Output: {args.output}")

    if merge_result["status"] != "ok":
        logger.error(f"❌ Merge failed: {merge_result['stderr_tail']}")
        return 1

    # Write pipeline metadata alongside output for agent consumption
    meta = {
        "pipeline_version": "1.0.0",
        "total_elapsed_s": round(total_elapsed, 1),
        "fetch_elapsed_s": round(fetch_elapsed, 1),
        "steps": step_results,
        "merge": merge_result,
        "output": str(args.output),
    }
    meta_path = args.output.with_suffix(".meta.json")
    with open(meta_path, "w") as f:
        json.dump(meta, f, indent=2)

    logger.info(f"✅ Done → {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/source-health.py

```python
#!/usr/bin/env python3
"""
Source health monitoring for tech-news-digest pipeline.

Tracks per-source success/failure history and reports unhealthy sources.

Usage:
    python3 source-health.py --rss rss.json --twitter twitter.json --github github.json
"""

import json
import sys
import argparse
import logging
import time
from pathlib import Path
from typing import Dict, Any, Optional
from datetime import datetime

HEALTH_FILE = "/tmp/tech-news-digest-source-health.json"
HISTORY_DAYS = 7
FAILURE_THRESHOLD = 0.5  # >50% failure rate triggers warning


def setup_logging(verbose: bool) -> logging.Logger:
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(level=level, format='%(asctime)s - %(levelname)s - %(message)s')
    return logging.getLogger(__name__)


def load_health_data() -> Dict[str, Any]:
    try:
        with open(HEALTH_FILE, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_health_data(data: Dict[str, Any]) -> None:
    with open(HEALTH_FILE, 'w') as f:
        json.dump(data, f, indent=2)


def load_source_file(path: Optional[Path]) -> list:
    if not path or not path.exists():
        return []
    try:
        with open(path, 'r') as f:
            data = json.load(f)
        return data.get("sources", [])
    except (json.JSONDecodeError, OSError):
        return []


def update_health(health: Dict[str, Any], sources: list, now: float) -> None:
    cutoff = now - HISTORY_DAYS * 86400
    for source in sources:
        sid = source.get("source_id", source.get("id", "unknown"))
        if sid not in health:
            health[sid] = {"name": source.get("name", sid), "checks": []}
        # Prune old entries
        health[sid]["checks"] = [c for c in health[sid]["checks"] if c["ts"] > cutoff]
        health[sid]["checks"].append({
            "ts": now,
            "ok": source.get("status") == "ok",
        })


def report_unhealthy(health: Dict[str, Any], logger: logging.Logger) -> int:
    unhealthy = 0
    for sid, info in health.items():
        checks = info.get("checks", [])
        if len(checks) < 2:
            continue
        failures = sum(1 for c in checks if not c["ok"])
        rate = failures / len(checks)
        if rate > FAILURE_THRESHOLD:
            logger.warning(f"⚠️  Unhealthy source: {info.get('name', sid)} "
                         f"({failures}/{len(checks)} failures, {rate:.0%} failure rate)")
            unhealthy += 1
    return unhealthy


def main():
    parser = argparse.ArgumentParser(description="Track source health for tech-news-digest pipeline.")
    parser.add_argument("--rss", type=Path, help="RSS output JSON")
    parser.add_argument("--twitter", type=Path, help="Twitter output JSON")
    parser.add_argument("--github", type=Path, help="GitHub output JSON")
    parser.add_argument("--verbose", "-v", action="store_true")
    args = parser.parse_args()

    logger = setup_logging(args.verbose)
    health = load_health_data()
    now = time.time()

    for path in [args.rss, args.twitter, args.github]:
        sources = load_source_file(path)
        if sources:
            update_health(health, sources, now)

    save_health_data(health)
    unhealthy = report_unhealthy(health, logger)

    total = len(health)
    logger.info(f"📊 Health check: {total} sources tracked, {unhealthy} unhealthy")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/summarize-merged.py

```python
#!/usr/bin/env python3
"""
Print a human-readable summary of merged JSON data for LLM consumption.

Usage:
    python3 summarize-merged.py [--input /tmp/td-merged.json] [--top N] [--topic TOPIC]
"""

import json
import argparse
from pathlib import Path


def summarize(data: dict, top_n: int = 10, topic_filter: str = None):
    """Print structured summary of merged data."""
    
    # Metadata
    meta = data.get("output_stats", {})
    print(f"=== Merged Data Summary ===")
    print(f"Total articles: {meta.get('total_articles', '?')}")
    print(f"Topics: {', '.join(data.get('topics', {}).keys())}")
    print()
    
    topics = data.get("topics", {})
    
    for topic_id, topic_data in topics.items():
        if topic_filter and topic_id != topic_filter:
            continue
        
        articles = topic_data.get("articles", [])
        if not isinstance(articles, list):
            continue
        
        print(f"=== {topic_id} ({len(articles)} articles) ===")
        
        # Sort by quality_score descending
        sorted_articles = sorted(
            [a for a in articles if isinstance(a, dict)],
            key=lambda a: a.get("quality_score", 0),
            reverse=True
        )
        
        for i, a in enumerate(sorted_articles[:top_n]):
            title = a.get("title", "?")[:100]
            source = a.get("source_name", "?")
            source_type = a.get("source_type", "?")
            qs = a.get("quality_score", 0)
            link = a.get("link") or a.get("reddit_url") or a.get("external_url", "")
            snippet = (a.get("snippet") or a.get("summary") or "")[:150]
            
            # Metrics for Twitter
            metrics = a.get("metrics", {})
            display_name = a.get("display_name", "")
            
            print(f"\n  [{i+1}] ({qs:.0f}pts) [{source_type}] {title}")
            print(f"      Source: {source}", end="")
            if display_name:
                print(f" ({display_name})", end="")
            print()
            if link:
                print(f"      Link: {link}")
            if snippet:
                print(f"      Snippet: {snippet}")
            if metrics:
                parts = []
                for k, v in metrics.items():
                    if v and v > 0:
                        parts.append(f"{k}={v}")
                if parts:
                    print(f"      Metrics: {', '.join(parts)}")
            
            # Reddit-specific
            reddit_score = a.get("score")
            num_comments = a.get("num_comments")
            if reddit_score is not None:
                print(f"      Reddit: {reddit_score}↑", end="")
                if num_comments:
                    print(f" · {num_comments} comments", end="")
                print()
        
        print()


def main():
    parser = argparse.ArgumentParser(description="Summarize merged JSON for LLM consumption")
    parser.add_argument("--input", "-i", type=Path, default=Path("/tmp/td-merged.json"))
    parser.add_argument("--top", "-n", type=int, default=10, help="Top N articles per topic")
    parser.add_argument("--topic", "-t", type=str, default=None, help="Filter to specific topic")
    args = parser.parse_args()
    
    if not args.input.exists():
        print(f"Error: {args.input} not found. Run the pipeline first.")
        return
    
    with open(args.input) as f:
        data = json.load(f)
    
    summarize(data, top_n=args.top, topic_filter=args.topic)


if __name__ == "__main__":
    main()
```

### scripts/test-pipeline.sh

```shell
#!/bin/bash
# Quick pipeline smoke test — runs all steps with --hours 24 and validates outputs
set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
DEFAULTS="$SCRIPT_DIR/../config/defaults"
OUTDIR=$(mktemp -d /tmp/tech-digest-test-XXXXXX)
PASSED=0
SKIPPED=0
FAILED=0

run_step() {
    local name="$1"; shift
    if "$@" 2>&1; then
        echo "✅ $name"
        PASSED=$((PASSED + 1))
    else
        echo "❌ $name (exit $?)"
        FAILED=$((FAILED + 1))
    fi
}

validate_json() {
    local file="$1" name="$2"
    if [ -f "$file" ] && python3 -c "import json,sys; json.load(open(sys.argv[1]))" "$file" 2>/dev/null; then
        echo "✅ $name JSON valid"
        PASSED=$((PASSED + 1))
    else
        echo "❌ $name JSON invalid or missing"
        FAILED=$((FAILED + 1))
    fi
}

# RSS (always)
run_step "fetch-rss" python3 "$SCRIPT_DIR/fetch-rss.py" --defaults "$DEFAULTS" --hours 24 --output "$OUTDIR/rss.json" --force
validate_json "$OUTDIR/rss.json" "rss"

# GitHub (always)
run_step "fetch-github" python3 "$SCRIPT_DIR/fetch-github.py" --defaults "$DEFAULTS" --hours 24 --output "$OUTDIR/github.json" --force
validate_json "$OUTDIR/github.json" "github"

# Twitter (skip if no token)
if [ -n "$X_BEARER_TOKEN" ]; then
    run_step "fetch-twitter" python3 "$SCRIPT_DIR/fetch-twitter.py" --defaults "$DEFAULTS" --hours 24 --output "$OUTDIR/twitter.json" --force
    validate_json "$OUTDIR/twitter.json" "twitter"
else
    echo "⏭  fetch-twitter (no X_BEARER_TOKEN)"
    SKIPPED=$((SKIPPED + 1))
fi

# Web (skip if no key)
if [ -n "$BRAVE_API_KEY" ]; then
    run_step "fetch-web" python3 "$SCRIPT_DIR/fetch-web.py" --defaults "$DEFAULTS" --freshness pd --output "$OUTDIR/web.json" --force
    validate_json "$OUTDIR/web.json" "web"
else
    echo "⏭  fetch-web (no BRAVE_API_KEY)"
    SKIPPED=$((SKIPPED + 1))
fi

# Merge
MERGE_ARGS=("--output" "$OUTDIR/merged.json")
[ -f "$OUTDIR/rss.json" ] && MERGE_ARGS+=("--rss" "$OUTDIR/rss.json")
[ -f "$OUTDIR/twitter.json" ] && MERGE_ARGS+=("--twitter" "$OUTDIR/twitter.json")
[ -f "$OUTDIR/web.json" ] && MERGE_ARGS+=("--web" "$OUTDIR/web.json")
[ -f "$OUTDIR/github.json" ] && MERGE_ARGS+=("--github" "$OUTDIR/github.json")
run_step "merge-sources" python3 "$SCRIPT_DIR/merge-sources.py" "${MERGE_ARGS[@]}"
validate_json "$OUTDIR/merged.json" "merged"

# Validate merged structure
if python3 -c "
import json,sys
d=json.load(open(sys.argv[1]))
assert 'topics' in d and 'output_stats' in d
" "$OUTDIR/merged.json" 2>/dev/null; then
    echo "✅ merged structure valid"
    PASSED=$((PASSED + 1))
else
    echo "❌ merged structure invalid"
    FAILED=$((FAILED + 1))
fi

echo ""
echo "📊 Results: $PASSED passed, $FAILED failed, $SKIPPED skipped"
echo "   Output: $OUTDIR"
[ "$FAILED" -eq 0 ] && exit 0 || exit 1
```

### scripts/validate-config.py

```python
#!/usr/bin/env python3
"""
Configuration validation script for tech-news-digest.

Validates sources.json and topics.json against JSON Schema and performs
additional consistency checks.

Usage:
    python3 validate-config.py [--defaults DEFAULTS_DIR] [--config CONFIG_DIR] [--verbose]
"""

import json
import argparse
import logging
import sys
import os
from pathlib import Path
from typing import Dict, Any, Set

try:
    import jsonschema
    from jsonschema import validate, ValidationError
    HAS_JSONSCHEMA = True
except ImportError:
    HAS_JSONSCHEMA = False


def setup_logging(verbose: bool) -> logging.Logger:
    """Setup logging configuration."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    return logging.getLogger(__name__)


def load_json_file(file_path: Path) -> Dict[str, Any]:
    """Load and parse JSON file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        raise FileNotFoundError(f"Config file not found: {file_path}")
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON in {file_path}: {e}")


def validate_against_schema(data: Dict[str, Any], schema: Dict[str, Any], 
                          config_type: str) -> bool:
    """Validate data against JSON schema."""
    if not HAS_JSONSCHEMA:
        logging.warning("jsonschema not available, skipping schema validation")
        return True
        
    try:
        # Extract the relevant schema definition
        if config_type == "sources":
            schema_def = {
                "type": "object",
                "required": ["sources"],
                "properties": {
                    "sources": {
                        "type": "array", 
                        "items": schema["definitions"]["source"]
                    }
                }
            }
        elif config_type == "topics":
            schema_def = {
                "type": "object",
                "required": ["topics"],
                "properties": {
                    "topics": {
                        "type": "array",
                        "items": schema["definitions"]["topic"]
                    }
                }
            }
        else:
            raise ValueError(f"Unknown config type: {config_type}")
            
        validate(instance=data, schema=schema_def)
        logging.info(f"✅ {config_type}.json passed schema validation")
        return True
        
    except ValidationError as e:
        logging.error(f"❌ Schema validation failed for {config_type}.json:")
        logging.error(f"   Path: {' -> '.join(str(p) for p in e.absolute_path)}")
        logging.error(f"   Error: {e.message}")
        return False


def validate_sources_consistency(sources_data: Dict[str, Any], 
                               topics_data: Dict[str, Any]) -> bool:
    """Validate consistency between sources and topics."""
    errors = []
    
    # Get valid topic IDs
    valid_topics = {topic["id"] for topic in topics_data["topics"]}
    logging.debug(f"Valid topic IDs: {valid_topics}")
    
    # Check source topic references
    for source in sources_data["sources"]:
        source_id = source.get("id", "unknown")
        source_topics = set(source.get("topics", []))
        
        # Check for invalid topic references
        invalid_topics = source_topics - valid_topics
        if invalid_topics:
            errors.append(f"Source '{source_id}' references invalid topics: {invalid_topics}")
            
        # Check for empty topic lists
        if not source_topics:
            errors.append(f"Source '{source_id}' has no topics assigned")
            
    # Check for duplicate source IDs
    source_ids = [source.get("id") for source in sources_data["sources"]]
    duplicates = {id for id in source_ids if source_ids.count(id) > 1}
    if duplicates:
        errors.append(f"Duplicate source IDs found: {duplicates}")
        
    # Check for duplicate topic IDs
    topic_ids = [topic.get("id") for topic in topics_data["topics"]]
    duplicates = {id for id in topic_ids if topic_ids.count(id) > 1}
    if duplicates:
        errors.append(f"Duplicate topic IDs found: {duplicates}")
        
    if errors:
        logging.error("❌ Consistency validation failed:")
        for error in errors:
            logging.error(f"   {error}")
        return False
    else:
        logging.info("✅ Consistency validation passed")
        return True


def validate_source_types(sources_data: Dict[str, Any]) -> bool:
    """Validate source-type specific requirements."""
    errors = []
    
    for source in sources_data["sources"]:
        source_id = source.get("id", "unknown")
        source_type = source.get("type")
        
        if source_type == "rss":
            if not source.get("url"):
                errors.append(f"RSS source '{source_id}' missing required 'url' field")
        elif source_type == "twitter":
            if not source.get("handle"):
                errors.append(f"Twitter source '{source_id}' missing required 'handle' field")
        elif source_type == "github":
            if not source.get("repo"):
                errors.append(f"GitHub source '{source_id}' missing required 'repo' field")
        elif source_type == "reddit":
            if not source.get("subreddit"):
                errors.append(f"Reddit source '{source_id}' missing required 'subreddit' field")
        elif source_type == "web":
            # Web sources are handled by topics, no specific validation needed
            pass
        else:
            errors.append(f"Source '{source_id}' has invalid type: {source_type}")
            
    if errors:
        logging.error("❌ Source type validation failed:")
        for error in errors:
            logging.error(f"   {error}")
        return False
    else:
        logging.info("✅ Source type validation passed")
        return True


def main():
    """Main validation function."""
    parser = argparse.ArgumentParser(
        description="Validate tech-news-digest configuration files",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    python3 validate-config.py
    python3 validate-config.py --defaults config/defaults --config workspace/config --verbose
    python3 validate-config.py --config workspace/config --verbose  # backward compatibility
    """
    )
    
    parser.add_argument(
        "--defaults",
        type=Path,
        default=Path("config/defaults"),
        help="Default configuration directory with skill defaults (default: config/defaults)"
    )
    
    parser.add_argument(
        "--config",
        type=Path,
        help="User configuration directory for overlays (optional)"
    )
    
    parser.add_argument(
        "--verbose", "-v",
        action="store_true", 
        help="Enable verbose logging"
    )
    
    args = parser.parse_args()
    logger = setup_logging(args.verbose)
    
    # Load config_loader for merged configurations
    try:
        from config_loader import load_merged_sources, load_merged_topics
    except ImportError:
        # Fallback for relative import
        import sys
        sys.path.append(str(Path(__file__).parent))
        from config_loader import load_merged_sources, load_merged_topics
    
    # File paths
    schema_path = Path("config/schema.json")
    
    if args.config:
        logger.info(f"Validating merged configuration: defaults={args.defaults}, config={args.config}")
    else:
        logger.info(f"Validating default configuration: {args.defaults}")
    
    try:
        # Backward compatibility: if only --config provided, use old behavior
        if args.config and args.defaults == Path("config/defaults") and not args.defaults.exists():
            logger.debug("Backward compatibility mode: using --config as sole source")
            defaults_dir = args.config
            config_dir = None
        else:
            defaults_dir = args.defaults
            config_dir = args.config
        
        # Load schema
        schema = load_json_file(schema_path)
        logger.debug("Loaded schema.json")
        
        # Load merged configuration data
        merged_sources = load_merged_sources(defaults_dir, config_dir)
        merged_topics = load_merged_topics(defaults_dir, config_dir)
        
        # Convert to the format expected by validation functions
        sources_data = {"sources": merged_sources}
        topics_data = {"topics": merged_topics}
        
        logger.debug(f"Loaded {len(merged_sources)} merged sources, {len(merged_topics)} merged topics")
        
        # Perform validations
        all_valid = True
        
        # Schema validation
        all_valid &= validate_against_schema(sources_data, schema, "sources")
        all_valid &= validate_against_schema(topics_data, schema, "topics")
        
        # Consistency validation
        all_valid &= validate_sources_consistency(sources_data, topics_data)
        
        # Source type validation  
        all_valid &= validate_source_types(sources_data)
        
        # Summary
        if all_valid:
            logger.info("🎉 All validations passed!")
            return 0
        else:
            logger.error("💥 Validation failed!")
            return 1
            
    except Exception as e:
        logger.error(f"💥 Validation error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

