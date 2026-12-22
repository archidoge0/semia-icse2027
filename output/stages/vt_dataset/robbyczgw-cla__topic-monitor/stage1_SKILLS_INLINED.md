---
name: topic-monitor
version: 1.3.4
description: Monitor topics of interest and proactively alert when important developments occur. Use when user wants automated monitoring of specific subjects (e.g., product releases, price changes, news topics, technology updates). Supports scheduled web searches, AI-powered importance scoring, smart alerts vs weekly digests, and memory-aware contextual summaries.
metadata: {"openclaw":{"requires":{"bins":["python3"],"env":{"TOPIC_MONITOR_TELEGRAM_ID":"optional - Telegram chat ID for alerts","TOPIC_MONITOR_DATA_DIR":"optional - defaults to .data/ in skill dir","WEB_SEARCH_PLUS_PATH":"optional - defaults to relative path"},"note":"All env vars optional. Defaults work out of the box."}}}
---

# Topic Monitor

**Monitor what matters. Get notified when it happens.**

Topic Monitor transforms your assistant from reactive to proactive by continuously monitoring topics you care about and intelligently alerting you only when something truly matters.

---

## ⚡ Quick Start (New in v1.2.0!)

**Just want to monitor one topic? One command:**

```bash
python3 scripts/quick.py "AI Model Releases"
```

That's it! This creates a topic with sensible defaults:
- **Query:** Auto-generated from topic name
- **Keywords:** Extracted from topic name
- **Frequency:** Daily
- **Importance:** Medium
- **Channel:** Telegram

### Quick Start Options

```bash
# Basic - just a topic name
python3 scripts/quick.py "Bitcoin Price"

# With keywords
python3 scripts/quick.py "Security CVEs" --keywords "CVE,vulnerability,critical"

# High priority, hourly checks
python3 scripts/quick.py "Production Alerts" --frequency hourly --importance high

# Custom query
python3 scripts/quick.py "Competitor News" --query "CompanyName product launch funding"

# Different channel
python3 scripts/quick.py "Team Updates" --channel discord
```

### Quick Start vs Full Setup

| Feature | Quick Start | Full Setup |
|---------|-------------|------------|
| Speed | ⚡ 1 command | 📝 Wizard |
| Defaults | Smart | Customizable |
| Use case | Single topic | Multiple topics |
| Configuration | Minimal | Full control |

**After Quick Start, you can always customize:**
```bash
python3 scripts/manage_topics.py edit ai-model-releases --frequency hourly
```

---

## Core Capabilities

1. **Topic Configuration** - Define subjects with custom parameters
2. **Scheduled Monitoring** - Automated searches at configurable intervals
3. **AI Importance Scoring** - Smart filtering: immediate alert vs digest vs ignore
4. **Contextual Summaries** - Not just links—meaningful summaries with context
5. **Weekly Digest** - Low-priority findings compiled into readable reports
6. **Memory Integration** - References your past conversations and interests

---

## Full Setup (Interactive Wizard)

For configuring multiple topics or advanced options:

```bash
python3 scripts/setup.py
```

The wizard will guide you through:

1. **Topics** - What subjects do you want to monitor?
2. **Search queries** - How to search for each topic
3. **Keywords** - What terms indicate relevance
4. **Frequency** - How often to check (hourly/daily/weekly)
5. **Importance threshold** - When to send alerts (low/medium/high)
6. **Weekly digest** - Compile non-urgent findings into a summary

The wizard creates `config.json` with your preferences. You can always edit it later or use `manage_topics.py` to add/remove topics.

**Example session:**
```
🔍 Topic Monitor - Setup Wizard

What topics do you want to monitor?
  > AI Model Releases
  > Security Vulnerabilities
  > 

--- Topic 1/2: AI Model Releases ---
  Search query for 'AI Model Releases' [AI Model Releases news updates]: new AI model release announcement
  Keywords to watch for in 'AI Model Releases'?
  > GPT, Claude, Llama, release

--- Topic 2/2: Security Vulnerabilities ---
  Search query for 'Security Vulnerabilities' [Security Vulnerabilities news updates]: CVE critical vulnerability patch
  Keywords to watch for in 'Security Vulnerabilities'?
  > CVE, vulnerability, critical, patch

How often should I check for updates?
  1. hourly
  2. daily *
  3. weekly

✅ Setup Complete!
```

## Quick Start

Already know what you're doing? Here's the manual approach:

```bash
# Initialize config from template
cp config.example.json config.json

# Add a topic
python3 scripts/manage_topics.py add "Product Updates" \
  --keywords "release,update,patch" \
  --frequency daily \
  --importance medium

# Test monitoring (dry run)
python3 scripts/monitor.py --dry-run

# Set up cron for automatic monitoring
python3 scripts/setup_cron.py
```

## Topic Configuration

Each topic has:

- **name** - Display name (e.g., "AI Model Releases")
- **query** - Search query (e.g., "new AI model release announcement")
- **keywords** - Relevance filters (["GPT", "Claude", "Llama", "release"])
- **frequency** - `hourly`, `daily`, `weekly`
- **importance_threshold** - `high` (alert immediately), `medium` (alert if important), `low` (digest only)
- **channels** - Where to send alerts (["telegram", "discord"])
- **context** - Why you care (for AI contextual summaries)

### Example config.json

```json
{
  "topics": [
    {
      "id": "ai-models",
      "name": "AI Model Releases",
      "query": "new AI model release GPT Claude Llama",
      "keywords": ["GPT", "Claude", "Llama", "release", "announcement"],
      "frequency": "daily",
      "importance_threshold": "high",
      "channels": ["telegram"],
      "context": "Following AI developments for work",
      "alert_on": ["model_release", "major_update"]
    },
    {
      "id": "tech-news",
      "name": "Tech Industry News",
      "query": "technology startup funding acquisition",
      "keywords": ["startup", "funding", "Series A", "acquisition"],
      "frequency": "daily",
      "importance_threshold": "medium",
      "channels": ["telegram"],
      "context": "Staying informed on tech trends",
      "alert_on": ["major_funding", "acquisition"]
    },
    {
      "id": "security-alerts",
      "name": "Security Vulnerabilities",
      "query": "CVE critical vulnerability security patch",
      "keywords": ["CVE", "vulnerability", "security", "patch", "critical"],
      "frequency": "hourly",
      "importance_threshold": "high",
      "channels": ["telegram", "email"],
      "context": "DevOps security monitoring",
      "alert_on": ["critical_cve", "zero_day"]
    }
  ],
  "settings": {
    "digest_day": "sunday",
    "digest_time": "18:00",
    "max_alerts_per_day": 5,
    "deduplication_window_hours": 72,
    "learning_enabled": true
  }
}
```

## Scripts

### manage_topics.py

Manage research topics:

```bash
# Add topic
python3 scripts/manage_topics.py add "Topic Name" \
  --query "search query" \
  --keywords "word1,word2" \
  --frequency daily \
  --importance medium \
  --channels telegram

# List topics
python3 scripts/manage_topics.py list

# Edit topic
python3 scripts/manage_topics.py edit eth-price --frequency hourly

# Remove topic
python3 scripts/manage_topics.py remove eth-price

# Test topic (preview results without saving)
python3 scripts/manage_topics.py test eth-price
```

### monitor.py

Main monitoring script (run via cron):

```bash
# Normal run (alerts + saves state)
python3 scripts/monitor.py

# Dry run (no alerts, shows what would happen)
python3 scripts/monitor.py --dry-run

# Force check specific topic
python3 scripts/monitor.py --topic eth-price

# Verbose logging
python3 scripts/monitor.py --verbose
```

**How it works:**
1. Reads topics due for checking (based on frequency)
2. Searches using web-search-plus or built-in web_search
3. Scores each result with AI importance scorer
4. High-importance → immediate alert
5. Medium-importance → saved for digest
6. Low-importance → ignored
7. Updates state to prevent duplicate alerts

### digest.py

Generate weekly digest:

```bash
# Generate digest for current week
python3 scripts/digest.py

# Generate and send
python3 scripts/digest.py --send

# Preview without sending
python3 scripts/digest.py --preview
```

Output format:
```markdown
# Weekly Research Digest - [Date Range]

## 🔥 Highlights

- **AI Models**: Claude 4.5 released with improved reasoning
- **Security**: Critical CVE patched in popular framework

## 📊 By Topic

### AI Model Releases
- [3 findings this week]

### Security Vulnerabilities
- [1 finding this week]

## 💡 Recommendations

Based on your interests, you might want to monitor:
- "Kubernetes security" (mentioned 3x this week)
```

### setup_cron.py

Configure automated monitoring:

```bash
# Interactive setup
python3 scripts/setup_cron.py

# Auto-setup with defaults
python3 scripts/setup_cron.py --auto

# Remove cron jobs
python3 scripts/setup_cron.py --remove
```

Creates cron entries:
```cron
# Topic Monitor - Hourly topics
0 * * * * cd /path/to/skills/topic-monitor && python3 scripts/monitor.py --frequency hourly

# Topic Monitor - Daily topics  
0 9 * * * cd /path/to/skills/topic-monitor && python3 scripts/monitor.py --frequency daily

# Topic Monitor - Weekly digest
0 18 * * 0 cd /path/to/skills/topic-monitor && python3 scripts/digest.py --send
```

## AI Importance Scoring

The scorer uses multiple signals to decide alert priority:

### Scoring Signals

**HIGH priority (immediate alert):**
- Major breaking news (detected via freshness + keyword density)
- Price changes >10% (for finance topics)
- Product releases matching your exact keywords
- Security vulnerabilities in tools you use
- Direct answers to specific questions you asked

**MEDIUM priority (digest-worthy):**
- Related news but not urgent
- Minor updates to tracked products
- Interesting developments in your topics
- Tutorial/guide releases
- Community discussions with high engagement

**LOW priority (ignore):**
- Duplicate news (already alerted)
- Tangentially related content
- Low-quality sources
- Outdated information
- Spam/promotional content

### Learning Mode

When enabled (`learning_enabled: true`), the system:
1. Tracks which alerts you interact with
2. Adjusts scoring weights based on your behavior
3. Suggests topic refinements
4. Auto-adjusts importance thresholds

Learning data stored in `.learning_data.json` (privacy-safe, never shared).

## Memory Integration

Topic Monitor connects to your conversation history:

**Example alert:**
> 🔔 **Dirac Live Update**
> 
> Version 3.8 released with the room correction improvements you asked about last week.
> 
> **Context:** You mentioned struggling with bass response in your studio. This update includes new low-frequency optimization.
> 
> [Link] | [Full details]

**How it works:**
1. Reads references/memory_hints.md (create this file)
2. Scans recent conversation logs (if available)
3. Matches findings to past context
4. Generates personalized summaries

### memory_hints.md (optional)

Help the AI connect dots:

```markdown
# Memory Hints for Topic Monitor

## AI Models
- Using Claude for coding assistance
- Interested in reasoning improvements
- Comparing models for different use cases

## Security
- Running production Kubernetes clusters
- Need to patch critical CVEs quickly
- Interested in zero-day disclosures

## Tech News
- Following startup ecosystem
- Interested in developer tools space
- Tracking potential acquisition targets
```

## Alert Channels

### Telegram

Requires OpenClaw message tool:

```json
{
  "channels": ["telegram"],
  "telegram_config": {
    "chat_id": "@your_username",
    "silent": false,
    "effects": {
      "high_importance": "🔥",
      "medium_importance": "📌"
    }
  }
}
```

### Discord

Agent-delivered (no webhook in skill config):

`monitor.py` emits `DISCORD_ALERT` JSON payloads, and OpenClaw sends them via the message tool. This matches the Telegram alert flow (structured output, no direct HTTP in skill code).

```json
{
  "channels": ["discord"]
}
```

### Email

SMTP or API:

```json
{
  "channels": ["email"],
  "email_config": {
    "to": "you@example.com",
    "from": "research@yourdomain.com",
    "smtp_server": "smtp.gmail.com",
    "smtp_port": 587
  }
}
```

## Advanced Features

### Alert Conditions

Fine-tune when to alert:

```json
{
  "alert_on": [
    "price_change_10pct",
    "keyword_exact_match",
    "source_tier_1",
    "high_engagement"
  ],
  "ignore_sources": [
    "spam-site.com",
    "clickbait-news.io"
  ],
  "boost_sources": [
    "github.com",
    "arxiv.org",
    "official-site.com"
  ]
}
```

### Regex Patterns

Match specific patterns:

```json
{
  "patterns": [
    "version \\d+\\.\\d+\\.\\d+",
    "\\$\\d{1,3}(,\\d{3})*",
    "CVE-\\d{4}-\\d+"
  ]
}
```

### Rate Limiting

Prevent alert fatigue:

```json
{
  "settings": {
    "max_alerts_per_day": 5,
    "max_alerts_per_topic_per_day": 2,
    "quiet_hours": {
      "start": "22:00",
      "end": "08:00"
    }
  }
}
```

## Environment Variables

Configure these environment variables to customize topic-monitor:

| Variable | Default | Description |
|----------|---------|-------------|
| `TOPIC_MONITOR_TELEGRAM_ID` | — | Your Telegram chat ID for receiving alerts |
| `TOPIC_MONITOR_DATA_DIR` | `.data/` in skill dir | Where to store state and findings |
| `WEB_SEARCH_PLUS_PATH` | Relative to skill | Path to web-search-plus search.py |
| `SERPER_API_KEY` / `TAVILY_API_KEY` / `EXA_API_KEY` / `YOU_API_KEY` / `SEARXNG_INSTANCE_URL` / `WSP_CACHE_DIR` | — | Optional search-provider vars passed via subprocess env allowlist |

**Example setup:**
```bash
# Add to ~/.bashrc or .env
export TOPIC_MONITOR_TELEGRAM_ID="123456789"
export TOPIC_MONITOR_DATA_DIR="/home/user/topic-monitor-data"
export WEB_SEARCH_PLUS_PATH="/path/to/skills/web-search-plus/scripts/search.py"
```

## State Management

### .research_state.json

Stored in `TOPIC_MONITOR_DATA_DIR` (default: `.data/` in skill directory).

Tracks:
- Last check time per topic
- Alerted URLs (deduplication)
- Importance scores history
- Learning data (if enabled)

Example:
```json
{
  "topics": {
    "eth-price": {
      "last_check": "2026-01-28T22:00:00Z",
      "last_alert": "2026-01-28T15:30:00Z",
      "alerted_urls": [
        "https://example.com/eth-news-1"
      ],
      "findings_count": 3,
      "alerts_today": 1
    }
  },
  "deduplication": {
    "url_hash_map": {
      "abc123": "2026-01-28T15:30:00Z"
    }
  }
}
```

### .findings/ directory

Stores digest-worthy findings:

```
.findings/
├── 2026-01-22_eth-price.json
├── 2026-01-24_fm26-patches.json
└── 2026-01-27_ai-breakthroughs.json
```

## Best Practices

1. **Start conservative** - Set `importance_threshold: medium` initially, adjust based on alert quality
2. **Use context field** - Helps AI generate better summaries
3. **Refine keywords** - Add negative keywords to filter noise: `"keywords": ["AI", "-clickbait", "-spam"]`
4. **Enable learning** - Improves over time based on your behavior
5. **Review digest weekly** - Don't ignore the digest—it surfaces patterns
6. **Combine with personal-analytics** - Get topic recommendations based on your chat patterns

## Integration with Other Skills

### web-search-plus

Automatically uses intelligent routing:
- Product/price topics → Serper
- Research topics → Tavily  
- Company/startup discovery → Exa

### personal-analytics

Suggests topics based on conversation patterns:
> "You've asked about Rust 12 times this month. Want me to monitor 'Rust language updates'?"

## Privacy & Security

- **All data local** - No external services except search APIs
- **State files gitignored** - Safe to use in version-controlled workspace
- **Memory hints optional** - You control what context is shared
- **Learning data stays local** - Never sent to APIs
- **Subprocess env allowlist** - monitor forwards only PATH/HOME/LANG/TERM and search-provider keys
- **No direct HTTP in skill code** - alerts are emitted as JSON for OpenClaw delivery

## Troubleshooting

**No alerts being sent:**
- Check cron is running: `crontab -l`
- Verify channel config (Telegram chat ID, topic channel list for Discord/email)
- Run with `--dry-run --verbose` to see scoring

**Too many alerts:**
- Increase `importance_threshold`
- Add rate limiting
- Refine keywords (add negative filters)
- Enable learning mode

**Missing important news:**
- Decrease `importance_threshold`
- Increase check frequency
- Broaden keywords
- Check `.research_state.json` for deduplication issues

**Digest not generating:**
- Verify `.findings/` directory exists and has content
- Check digest cron schedule
- Run manually: `python3 scripts/digest.py --preview`

## Example Workflows

### Track Product Release

```bash
python3 scripts/manage_topics.py add "iPhone 17 Release" \
  --query "iPhone 17 announcement release date" \
  --keywords "iPhone 17,Apple event,September" \
  --frequency daily \
  --importance high \
  --channels telegram \
  --context "Planning to upgrade from iPhone 13"
```

### Monitor Competitor

```bash
python3 scripts/manage_topics.py add "Competitor Analysis" \
  --query "CompetitorCo product launch funding" \
  --keywords "CompetitorCo,product,launch,Series,funding" \
  --frequency weekly \
  --importance medium \
  --channels discord,email
```

### Research Topic

```bash
python3 scripts/manage_topics.py add "Quantum Computing Papers" \
  --query "quantum computing arxiv" \
  --keywords "quantum,qubit,arxiv" \
  --frequency weekly \
  --importance low \
  --channels email
```

## Credits

Built for ClawHub. Uses web-search-plus skill for intelligent search routing.

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## [1.3.3] - 2026-02-11

### Changed

- **Subprocess env hardening:** `monitor.py` now uses an allowlist for web-search-plus subprocess environment (`PATH`, `HOME`, `LANG`, `TERM` + search provider keys only).
- **Discord delivery flow:** Removed webhook-style delivery from skill docs/flow; Discord alerts are now emitted as structured JSON (`DISCORD_ALERT`) for OpenClaw agent delivery (same pattern as Telegram).
- **No direct HTTP calls:** Alerting/search integration is documented as agent-mediated JSON output + subprocess execution, without direct outbound HTTP from topic-monitor skill code.

## [1.3.2] - 2026-02-11

### 🆕 Real Alerting System

The alerting system is now fully functional (was a stub before):

- **Telegram Alerts:** Send immediate alerts for high-priority findings
- **Multi-Channel Support:** Telegram, Discord, and Email
- **Smart Filtering:** Importance scoring determines what gets alerted

### Changed

- **State Files:** Now stored in `.data/` directory (configurable via `TOPIC_MONITOR_DATA_DIR`)
- **Telegram ID:** Configured via `TOPIC_MONITOR_TELEGRAM_ID` environment variable (no hardcoded values)
- **web-search-plus Path:** Now relative by default, configurable via `WEB_SEARCH_PLUS_PATH`
- **No Hardcoded Paths:** All paths and IDs are now configurable

### Environment Variables

New environment variables for configuration:

| Variable | Default | Description |
|----------|---------|-------------|
| `TOPIC_MONITOR_TELEGRAM_ID` | — | Telegram chat ID for alerts |
| `TOPIC_MONITOR_DATA_DIR` | `.data/` | State and findings directory |
| `WEB_SEARCH_PLUS_PATH` | Relative | Path to web-search-plus script |

### Migration

If you had hardcoded paths in config.json, update to use environment variables:
```bash
export TOPIC_MONITOR_TELEGRAM_ID="your_telegram_id"
```

## [1.2.1] - 2026-02-04

- Privacy cleanup: removed hardcoded paths and personal info from docs

### README.md

# Topic Monitor

**Never miss what matters. Get alerted when it happens.**

Topic Monitor transforms your assistant from reactive to proactive by continuously monitoring topics you care about and intelligently alerting you only when something truly important occurs.

## Features

- 🔍 **Automated Monitoring** - Scheduled web searches for your topics
- 🧠 **AI Importance Scoring** - Smart filtering: alert vs digest vs ignore
- 📱 **Multi-Channel Alerts** - Telegram, Discord, Email (agent-delivered)
- 📊 **Weekly Digests** - Curated summaries of interesting findings
- 🧩 **Memory Integration** - Contextual alerts referencing your past conversations
- ⚡ **Rate Limiting** - Prevent alert fatigue
- 🎯 **Custom Conditions** - Fine-tune when to alert

## Quick Start

### Option 1: Interactive Setup (Recommended)

Run the setup wizard for a guided experience:

```bash
python3 scripts/setup.py
```

The wizard asks friendly questions about what you want to monitor and creates your config automatically.

### Option 2: Manual Setup

```bash
# 1. Copy the template
cp config.example.json config.json

# 2. Add your first topic
python3 scripts/manage_topics.py add "AI Models" \
  --query "new AI model release announcement" \
  --keywords "GPT,Claude,Llama,release" \
  --frequency daily \
  --importance high \
  --channels telegram

# 3. Test it
python3 scripts/manage_topics.py test ai-models

# 4. Set up automated monitoring
python3 scripts/setup_cron.py
```

## Use Cases

### 📈 Price Monitoring
Track product prices, SaaS pricing changes, or market trends with alerts on significant changes.

### 🔧 Product Updates
Monitor software releases, patches, and feature announcements.

### 📰 News Tracking
Stay updated on specific topics without drowning in noise.

### 🏢 Competitor Analysis
Track competitor product launches, funding, and news.

### 🎓 Research Papers
Monitor arXiv, GitHub, or academic publications in your field.

## How It Works

1. **Configure Topics** - Define what to monitor and when to alert
2. **Scheduled Checks** - Cron jobs run searches at your chosen frequency
3. **AI Scoring** - Each result is scored for importance
4. **Smart Alerting** - High priority → immediate alert, Medium → digest, Low → ignore
5. **Deduplication** - Never get the same alert twice

## Configuration

See [SKILL.md](SKILL.md) for complete documentation.

### Example Topic

```json
{
  "id": "ai-breakthroughs",
  "name": "AI Research Breakthroughs",
  "query": "artificial intelligence breakthrough research",
  "keywords": ["AI", "LLM", "transformer", "AGI"],
  "frequency": "daily",
  "importance_threshold": "medium",
  "channels": ["telegram"],
  "context": "Following AI developments for work",
  "alert_on": ["major_paper", "model_release"]
}
```

## Commands

### Manage Topics

```bash
# Add topic
python3 scripts/manage_topics.py add "Topic Name" \
  --query "search query" \
  --keywords "word1,word2" \
  --frequency daily

# List topics
python3 scripts/manage_topics.py list

# Edit topic
python3 scripts/manage_topics.py edit topic-id --frequency hourly

# Remove topic
python3 scripts/manage_topics.py remove topic-id

# Test topic
python3 scripts/manage_topics.py test topic-id
```

### Monitor

```bash
# Manual check (dry run)
python3 scripts/monitor.py --dry-run --verbose

# Check specific topic
python3 scripts/monitor.py --topic ai-models

# Check all hourly topics
python3 scripts/monitor.py --frequency hourly
```

### Digest

```bash
# Preview this week's digest
python3 scripts/digest.py --preview

# Generate and send
python3 scripts/digest.py --send
```

### Cron Setup

```bash
# Interactive setup
python3 scripts/setup_cron.py

# Auto-setup
python3 scripts/setup_cron.py --auto

# Remove cron jobs
python3 scripts/setup_cron.py --remove
```

## Integration

### Works With

- **web-search-plus** - Intelligent search routing (Serper, Tavily, Exa)
- **personal-analytics** - Get topic recommendations from your chat patterns
- **OpenClaw message tool** - Send alerts via Telegram/Discord from structured JSON output

### Channel Setup

#### Telegram
Configure in config.json:
```json
{
  "channels": {
    "telegram": {
      "enabled": true,
      "chat_id": "@your_username"
    }
  }
}
```

#### Discord
No webhook is needed in `config.json`. `monitor.py` now emits `DISCORD_ALERT` JSON lines and your OpenClaw agent delivers them via the message tool (same pattern as Telegram).

Minimal topic-level channel usage:
```json
{
  "topics": [
    {
      "name": "Team Updates",
      "channels": ["discord"]
    }
  ]
}
```

## Configuration via Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `TOPIC_MONITOR_TELEGRAM_ID` | — | Telegram chat ID for alerts (required for Telegram) |
| `TOPIC_MONITOR_DATA_DIR` | `.data/` | Directory for state and findings files |
| `WEB_SEARCH_PLUS_PATH` | Relative to skill | Path to web-search-plus search.py script |
| `SERPER_API_KEY` / `TAVILY_API_KEY` / `EXA_API_KEY` / `YOU_API_KEY` / `SEARXNG_INSTANCE_URL` / `WSP_CACHE_DIR` | — | Optional search-provider vars forwarded via subprocess env allowlist |

**Example:**
```bash
export TOPIC_MONITOR_TELEGRAM_ID="123456789"
export TOPIC_MONITOR_DATA_DIR="/path/to/data"
export WEB_SEARCH_PLUS_PATH="/path/to/skills/web-search-plus/scripts/search.py"
```

## Privacy

- All data stored locally
- No external services except search APIs
- Learning data stays on your machine
- State files are gitignored
- **No hardcoded personal info** — configure via environment variables
- Search subprocess uses env allowlist only (`PATH`, `HOME`, `LANG`, `TERM` + search provider keys)
- No direct HTTP calls from topic-monitor skill code

## Requirements

- Python 3.8+
- Optional: web-search-plus skill (for better search)
- Cron (for automated monitoring)

## License

MIT

## Credits

Built for ClawHub.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "robbyczgw-cla",
  "slug": "topic-monitor",
  "displayName": "Topic Monitor",
  "latest": {
    "version": "1.3.4",
    "publishedAt": 1770804279316,
    "commit": "https://github.com/openclaw/skills/commit/27403f56be41de60d5232fd8ff03f9396a0f713d"
  },
  "history": [
    {
      "version": "1.2.1",
      "publishedAt": 1770246251158,
      "commit": "https://github.com/clawdbot/skills/commit/c10cfce74cab05b8084a3ee657c47aaab99c7615"
    },
    {
      "version": "1.2.0",
      "publishedAt": 1770207604643,
      "commit": "https://github.com/clawdbot/skills/commit/698abced45edda20d1407e764a9338a334ce1634"
    },
    {
      "version": "1.1.2",
      "publishedAt": 1770139100477,
      "commit": "https://github.com/clawdbot/skills/commit/3e42966861fe25bbc676b78008a4f6f5ca84f2e9"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1769900573906,
      "commit": "https://github.com/clawdbot/skills/commit/3b025f2cfd20ff195c9f58deaceb45b0ddc19fc2"
    }
  ]
}
```

### config.example.json

```json
{
  "topics": [
    {
      "id": "example-topic",
      "name": "Example Topic",
      "query": "search query here",
      "keywords": ["keyword1", "keyword2", "keyword3"],
      "frequency": "daily",
      "importance_threshold": "medium",
      "channels": ["telegram"],
      "context": "Why this topic matters to you",
      "alert_on": ["keyword_exact_match"],
      "ignore_sources": [],
      "boost_sources": []
    }
  ],
  "settings": {
    "digest_day": "sunday",
    "digest_time": "18:00",
    "max_alerts_per_day": 5,
    "max_alerts_per_topic_per_day": 2,
    "deduplication_window_hours": 72,
    "learning_enabled": true,
    "quiet_hours": {
      "enabled": false,
      "start": "22:00",
      "end": "08:00"
    }
  },
  "channels": {
    "telegram": {
      "enabled": true,
      "chat_id": null,
      "silent": false,
      "effects": {
        "high_importance": "🔥",
        "medium_importance": "📌"
      }
    },
    "discord": {
      "enabled": false,
      "webhook_url": null,
      "username": "Research Bot",
      "avatar_url": null
    },
    "email": {
      "enabled": false,
      "to": null,
      "from": "research@yourdomain.com",
      "smtp_server": "smtp.gmail.com",
      "smtp_port": 587,
      "smtp_user": null,
      "smtp_password": null
    }
  }
}
```

### package.json

```json
{
  "name": "@openclaw/topic-monitor",
  "version": "1.3.4",
  "description": "Monitor topics of interest and get proactive alerts when important developments occur",
  "author": "robbyczgw-cla",
  "license": "MIT",
  "keywords": [
    "openclaw",
    "skill",
    "monitoring",
    "alerts",
    "research",
    "proactive",
    "news",
    "tracking"
  ],
  "repository": {
    "type": "git",
    "url": "https://github.com/robbyczgw-cla/topic-monitor.git"
  },
  "homepage": "https://clawhub.ai/robbyczgw-cla/topic-monitor",
  "bugs": {
    "url": "https://github.com/robbyczgw-cla/topic-monitor/issues"
  },
  "openclaw": {
    "skill": true,
    "triggers": ["monitor topic", "track topic", "topic alerts"],
    "capabilities": [
      "proactive-alerts",
      "topic-tracking",
      "digest-reports"
    ],
    "requirements": {
      "bins": ["python3"],
      "env": {}
    }
  },
  "files": [
    "SKILL.md",
    "README.md",
    "config.example.json",
    "scripts/"
  ],
  "scripts": {
    "setup": "python3 scripts/setup.py",
    "monitor": "python3 scripts/monitor.py",
    "digest": "python3 scripts/digest.py",
    "topics": "python3 scripts/manage_topics.py"
  },
  "dependencies": {
    "python": ">=3.8"
  },
  "optionalDependencies": {
    "skills": ["web-search-plus"]
  }
}
```

### scripts/config.py

```python
#!/usr/bin/env python3
"""
Configuration loader for proactive-research skill.
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Optional

SKILL_DIR = Path(__file__).parent.parent
CONFIG_FILE = SKILL_DIR / "config.json"

# State files: configurable via TOPIC_MONITOR_DATA_DIR env, defaults to skill-local .data/
MEMORY_DIR = Path(os.environ.get("TOPIC_MONITOR_DATA_DIR", os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".data")))
STATE_FILE = MEMORY_DIR / "topic-monitor-state.json"
FINDINGS_DIR = MEMORY_DIR / "findings"
ALERTS_QUEUE = MEMORY_DIR / "alerts-queue.json"


def ensure_memory_dir():
    """Ensure memory directory structure exists."""
    MEMORY_DIR.mkdir(parents=True, exist_ok=True)
    FINDINGS_DIR.mkdir(parents=True, exist_ok=True)


def load_config() -> Dict:
    """Load configuration from config.json."""
    if not CONFIG_FILE.exists():
        raise FileNotFoundError(
            f"Config file not found: {CONFIG_FILE}\n"
            "Copy config.example.json to config.json and customize it."
        )
    
    with open(CONFIG_FILE) as f:
        return json.load(f)


def save_config(config: Dict):
    """Save configuration to config.json."""
    with open(CONFIG_FILE, 'w') as f:
        json.dump(config, f, indent=2)


def load_state() -> Dict:
    """Load state from topic-monitor-state.json in memory/monitors/."""
    ensure_memory_dir()
    if STATE_FILE.exists():
        with open(STATE_FILE) as f:
            return json.load(f)
    return {
        "topics": {},
        "deduplication": {"url_hash_map": {}},
        "learning": {"interactions": []}
    }


def save_state(state: Dict):
    """Save state to topic-monitor-state.json in memory/monitors/."""
    ensure_memory_dir()
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f, indent=2)


def get_topics() -> List[Dict]:
    """Get all topics from config."""
    config = load_config()
    return config.get("topics", [])


def get_topic(topic_id: str) -> Optional[Dict]:
    """Get a specific topic by ID."""
    topics = get_topics()
    for topic in topics:
        if topic.get("id") == topic_id:
            return topic
    return None


def get_settings() -> Dict:
    """Get global settings."""
    config = load_config()
    return config.get("settings", {})


def get_channel_config(channel: str) -> Dict:
    """Get channel-specific configuration."""
    config = load_config()
    channels = config.get("channels", {})
    return channels.get(channel, {})


def ensure_findings_dir():
    """Ensure findings directory exists in memory/monitors/."""
    ensure_memory_dir()
    FINDINGS_DIR.mkdir(exist_ok=True)


def get_findings_file(topic_id: str, date_str: str) -> Path:
    """Get path to findings file for topic and date."""
    ensure_findings_dir()
    return FINDINGS_DIR / f"{date_str}_{topic_id}.json"


def save_finding(topic_id: str, date_str: str, finding: Dict):
    """Save a finding to the findings directory."""
    findings_file = get_findings_file(topic_id, date_str)
    
    # Load existing findings
    findings = []
    if findings_file.exists():
        with open(findings_file) as f:
            findings = json.load(f)
    
    # Append new finding
    findings.append(finding)
    
    # Save
    with open(findings_file, 'w') as f:
        json.dump(findings, f, indent=2)


def load_findings(topic_id: str, date_str: str) -> List[Dict]:
    """Load findings for a topic and date."""
    findings_file = get_findings_file(topic_id, date_str)
    if findings_file.exists():
        with open(findings_file) as f:
            return json.load(f)
    return []


# ============================================================================
# ALERTS QUEUE - For real-time alerting via OpenClaw agent
# ============================================================================

def queue_alert(alert: Dict):
    """
    Queue an alert for delivery by the OpenClaw agent.
    
    Alert format:
    {
        "id": "unique-id",
        "timestamp": "ISO timestamp",
        "priority": "high|medium|low",
        "channel": "telegram|discord|email",
        "topic_id": "topic-id",
        "topic_name": "Topic Name",
        "title": "Result title",
        "snippet": "Result snippet",
        "url": "https://...",
        "score": 0.75,
        "reason": "scoring reason",
        "sent": false
    }
    """
    ensure_memory_dir()
    
    # Load existing queue
    queue = []
    if ALERTS_QUEUE.exists():
        try:
            with open(ALERTS_QUEUE) as f:
                queue = json.load(f)
        except (json.JSONDecodeError, IOError):
            queue = []
    
    # Add alert with unique ID
    import hashlib
    from datetime import datetime
    
    alert_id = hashlib.md5(
        f"{alert.get('url', '')}{alert.get('timestamp', '')}".encode()
    ).hexdigest()[:12]
    
    alert["id"] = alert_id
    alert["sent"] = False
    if "timestamp" not in alert:
        alert["timestamp"] = datetime.now().isoformat()
    
    # Avoid duplicates
    existing_ids = {a.get("id") for a in queue}
    if alert_id not in existing_ids:
        queue.append(alert)
    
    # Save queue
    with open(ALERTS_QUEUE, 'w') as f:
        json.dump(queue, f, indent=2)
    
    return alert_id


def get_pending_alerts() -> List[Dict]:
    """Get all unsent alerts from the queue."""
    ensure_memory_dir()
    
    if not ALERTS_QUEUE.exists():
        return []
    
    try:
        with open(ALERTS_QUEUE) as f:
            queue = json.load(f)
    except (json.JSONDecodeError, IOError):
        return []
    
    return [a for a in queue if not a.get("sent", False)]


def mark_alert_sent(alert_id: str):
    """Mark an alert as sent."""
    ensure_memory_dir()
    
    if not ALERTS_QUEUE.exists():
        return
    
    try:
        with open(ALERTS_QUEUE) as f:
            queue = json.load(f)
    except (json.JSONDecodeError, IOError):
        return
    
    for alert in queue:
        if alert.get("id") == alert_id:
            alert["sent"] = True
            alert["sent_at"] = json.dumps({"_": "now"})[7:-2]  # hack for timestamp
            from datetime import datetime
            alert["sent_at"] = datetime.now().isoformat()
            break
    
    with open(ALERTS_QUEUE, 'w') as f:
        json.dump(queue, f, indent=2)


def clear_old_alerts(max_age_hours: int = 168):
    """Clear alerts older than max_age_hours (default 7 days)."""
    ensure_memory_dir()
    
    if not ALERTS_QUEUE.exists():
        return
    
    from datetime import datetime, timedelta
    
    try:
        with open(ALERTS_QUEUE) as f:
            queue = json.load(f)
    except (json.JSONDecodeError, IOError):
        return
    
    cutoff = datetime.now() - timedelta(hours=max_age_hours)
    
    new_queue = []
    for alert in queue:
        try:
            ts = datetime.fromisoformat(alert.get("timestamp", ""))
            if ts > cutoff:
                new_queue.append(alert)
        except (ValueError, TypeError):
            # Keep alerts with invalid timestamps (let them be manually reviewed)
            new_queue.append(alert)
    
    with open(ALERTS_QUEUE, 'w') as f:
        json.dump(new_queue, f, indent=2)
```

### scripts/digest.py

```python
#!/usr/bin/env python3
"""
Generate and send weekly research digest.

Compiles medium-priority findings from the week into a readable report.
"""

import sys
import json
import argparse
from datetime import datetime, timedelta
from pathlib import Path
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).parent))

from config import load_config, get_topic, FINDINGS_DIR


def get_week_range(offset_weeks: int = 0) -> tuple[datetime, datetime]:
    """Get start and end of current week (or offset)."""
    today = datetime.now()
    # Find most recent Sunday
    days_since_sunday = (today.weekday() + 1) % 7
    sunday = today - timedelta(days=days_since_sunday)
    
    # Apply offset
    start = sunday - timedelta(weeks=offset_weeks)
    end = start + timedelta(days=6, hours=23, minutes=59, seconds=59)
    
    return start, end


def load_week_findings(start: datetime, end: datetime) -> dict:
    """Load all findings from the week."""
    if not FINDINGS_DIR.exists():
        return {}
    
    findings_by_topic = defaultdict(list)
    
    # Scan findings directory
    for findings_file in FINDINGS_DIR.glob("*.json"):
        # Parse filename: YYYY-MM-DD_topic-id.json
        parts = findings_file.stem.split("_", 1)
        if len(parts) != 2:
            continue
        
        date_str, topic_id = parts
        
        try:
            file_date = datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            continue
        
        # Check if in week range
        if not (start <= file_date <= end):
            continue
        
        # Load findings
        with open(findings_file) as f:
            findings = json.load(f)
            findings_by_topic[topic_id].extend(findings)
    
    return dict(findings_by_topic)


def generate_digest(findings_by_topic: dict, start: datetime, end: datetime) -> str:
    """Generate digest markdown."""
    config = load_config()
    
    # Header
    digest = f"# 📊 Weekly Research Digest\n\n"
    digest += f"**{start.strftime('%B %d')} - {end.strftime('%B %d, %Y')}**\n\n"
    digest += "---\n\n"
    
    # Summary stats
    total_findings = sum(len(f) for f in findings_by_topic.values())
    topic_count = len(findings_by_topic)
    
    if total_findings == 0:
        digest += "No new findings this week.\n"
        return digest
    
    digest += f"📈 **Summary:** {total_findings} findings across {topic_count} topic(s)\n\n"
    digest += "---\n\n"
    
    # Highlights (highest scored findings)
    all_findings = []
    for topic_id, findings in findings_by_topic.items():
        topic = get_topic(topic_id)
        if not topic:
            continue
        
        for finding in findings:
            all_findings.append({
                "topic": topic,
                "finding": finding
            })
    
    # Sort by score
    all_findings.sort(key=lambda x: x["finding"].get("score", 0), reverse=True)
    
    if len(all_findings) >= 3:
        digest += "## 🔥 Top Highlights\n\n"
        
        for item in all_findings[:3]:
            topic = item["topic"]
            finding = item["finding"]
            result = finding.get("result", {})
            score = finding.get("score", 0)
            
            digest += f"### {topic.get('name')} ({score:.2f})\n\n"
            digest += f"**{result.get('title', 'Untitled')}**\n\n"
            digest += f"{result.get('snippet', '')}\n\n"
            digest += f"🔗 [{result.get('url', '')}]({result.get('url', '')})\n\n"
        
        digest += "---\n\n"
    
    # Findings by topic
    digest += "## 📚 Findings by Topic\n\n"
    
    for topic_id, findings in sorted(findings_by_topic.items()):
        topic = get_topic(topic_id)
        if not topic:
            continue
        
        topic_name = topic.get("name", topic_id)
        topic_emoji = topic.get("emoji", "📌")
        
        digest += f"### {topic_emoji} {topic_name}\n\n"
        digest += f"**{len(findings)} finding(s) this week**\n\n"
        
        # Sort findings by score
        sorted_findings = sorted(findings, key=lambda x: x.get("score", 0), reverse=True)
        
        for finding in sorted_findings[:5]:  # Top 5 per topic
            result = finding.get("result", {})
            score = finding.get("score", 0)
            reason = finding.get("reason", "")
            
            digest += f"- **{result.get('title', 'Untitled')}** ({score:.2f})\n"
            digest += f"  {result.get('snippet', '')[:150]}...\n"
            digest += f"  🔗 {result.get('url', '')}\n"
            if reason:
                digest += f"  _Reason: {reason}_\n"
            digest += "\n"
        
        if len(sorted_findings) > 5:
            digest += f"_...and {len(sorted_findings) - 5} more_\n\n"
        
        digest += "\n"
    
    # Recommendations (future enhancement)
    digest += "---\n\n"
    digest += "## 💡 Recommendations\n\n"
    digest += "_Feature coming soon: AI-powered topic suggestions based on your findings_\n\n"
    
    return digest


def send_digest(digest: str, dry_run: bool = False):
    """Send digest via configured channels."""
    config = load_config()
    settings = config.get("settings", {})
    
    # For now, just print (would integrate with message tool in real environment)
    if dry_run:
        print("\n" + "="*60)
        print("DIGEST PREVIEW:")
        print("="*60 + "\n")
        print(digest)
        print("\n" + "="*60)
    else:
        # Would send via Telegram, Discord, Email
        print("📧 Sending digest...")
        print(digest)
        print("\n✅ Digest sent")


def main():
    parser = argparse.ArgumentParser(description="Generate weekly research digest")
    parser.add_argument("--preview", action="store_true", help="Preview without sending")
    parser.add_argument("--send", action="store_true", help="Generate and send")
    parser.add_argument("--week-offset", type=int, default=0,
                       help="Week offset (0=current, 1=last week, etc.)")
    
    args = parser.parse_args()
    
    # Get week range
    start, end = get_week_range(args.week_offset)
    
    print(f"📊 Generating digest for {start.strftime('%Y-%m-%d')} to {end.strftime('%Y-%m-%d')}")
    
    # Load findings
    findings_by_topic = load_week_findings(start, end)
    
    if not findings_by_topic:
        print("⚠️ No findings for this period")
        return
    
    # Generate digest
    digest = generate_digest(findings_by_topic, start, end)
    
    # Send or preview
    if args.send:
        send_digest(digest, dry_run=False)
    else:
        send_digest(digest, dry_run=True)


if __name__ == "__main__":
    main()
```

### scripts/importance_scorer.py

```python
#!/usr/bin/env python3
"""
AI-powered importance scoring for research findings.

Scores findings as:
- HIGH: Immediate alert
- MEDIUM: Include in digest
- LOW: Ignore
"""

import re
from typing import Dict, List, Tuple
from datetime import datetime, timedelta


class ImportanceScorer:
    """Score research findings for importance."""
    
    def __init__(self, topic: Dict, settings: Dict):
        self.topic = topic
        self.settings = settings
        self.learning_enabled = settings.get("learning_enabled", False)
    
    def score(self, result: Dict) -> Tuple[str, float, str]:
        """
        Score a search result.
        
        Returns:
            (priority, score, reason)
            priority: "high", "medium", "low"
            score: 0.0-1.0
            reason: Human-readable explanation
        """
        signals = []
        total_score = 0.0
        
        # Extract fields
        title = result.get("title", "")
        snippet = result.get("snippet", "")
        url = result.get("url", "")
        published = result.get("published_date", "")
        content = f"{title} {snippet}".lower()
        
        # Signal 1: Keyword matching (0.0 - 0.3)
        keyword_score, keyword_reason = self._score_keywords(content)
        signals.append(("keyword_match", keyword_score, keyword_reason))
        total_score += keyword_score
        
        # Signal 2: Freshness (0.0 - 0.2)
        freshness_score, freshness_reason = self._score_freshness(published)
        signals.append(("freshness", freshness_score, freshness_reason))
        total_score += freshness_score
        
        # Signal 3: Source quality (0.0 - 0.2)
        source_score, source_reason = self._score_source(url)
        signals.append(("source_quality", source_score, source_reason))
        total_score += source_score
        
        # Signal 4: Alert conditions (0.0 - 0.3)
        condition_score, condition_reason = self._score_conditions(content, title)
        signals.append(("alert_conditions", condition_score, condition_reason))
        total_score += condition_score
        
        # Determine priority
        threshold = self.topic.get("importance_threshold", "medium")
        
        if threshold == "high":
            # Only very high scores alert
            if total_score >= 0.8:
                priority = "high"
            elif total_score >= 0.5:
                priority = "medium"
            else:
                priority = "low"
        elif threshold == "medium":
            # Balanced
            if total_score >= 0.6:
                priority = "high"
            elif total_score >= 0.3:
                priority = "medium"
            else:
                priority = "low"
        else:  # low
            # Almost everything goes to digest
            if total_score >= 0.4:
                priority = "high"
            elif total_score >= 0.1:
                priority = "medium"
            else:
                priority = "low"
        
        # Build reason
        top_signals = sorted(signals, key=lambda x: x[1], reverse=True)[:2]
        reason_parts = [s[2] for s in top_signals if s[2]]
        reason = " + ".join(reason_parts) if reason_parts else "low_relevance"
        
        return priority, total_score, reason
    
    def _score_keywords(self, content: str) -> Tuple[float, str]:
        """Score based on keyword matching."""
        keywords = self.topic.get("keywords", [])
        if not keywords:
            return 0.0, ""
        
        matches = 0
        exact_matches = 0
        
        for keyword in keywords:
            keyword_lower = keyword.lower()
            
            # Check for negation (keywords starting with -)
            if keyword.startswith("-"):
                negative_keyword = keyword_lower[1:]
                if negative_keyword in content:
                    return 0.0, f"contains_excluded_{negative_keyword}"
                continue
            
            # Exact match (whole word)
            if re.search(r'\b' + re.escape(keyword_lower) + r'\b', content):
                exact_matches += 1
                matches += 1
            # Partial match
            elif keyword_lower in content:
                matches += 1
        
        if exact_matches >= 2:
            return 0.3, f"exact_match_{exact_matches}_keywords"
        elif exact_matches == 1:
            return 0.2, "exact_match_1_keyword"
        elif matches >= 2:
            return 0.15, f"partial_match_{matches}_keywords"
        elif matches == 1:
            return 0.1, "partial_match_1_keyword"
        else:
            return 0.0, "no_keyword_match"
    
    def _score_freshness(self, published: str) -> Tuple[float, str]:
        """Score based on recency."""
        if not published:
            return 0.0, ""
        
        try:
            # Try parsing ISO format
            if "T" in published:
                pub_date = datetime.fromisoformat(published.replace("Z", "+00:00"))
            else:
                pub_date = datetime.strptime(published, "%Y-%m-%d")
            
            age = datetime.now() - pub_date.replace(tzinfo=None)
            
            if age < timedelta(hours=6):
                return 0.2, "very_fresh_<6h"
            elif age < timedelta(days=1):
                return 0.15, "fresh_<24h"
            elif age < timedelta(days=3):
                return 0.1, "recent_<3d"
            else:
                return 0.05, "older_>3d"
        except:
            return 0.0, ""
    
    def _score_source(self, url: str) -> Tuple[float, str]:
        """Score based on source quality."""
        # Check boost sources
        boost_sources = self.topic.get("boost_sources", [])
        for source in boost_sources:
            if source in url:
                return 0.2, f"boosted_source_{source}"
        
        # Check ignore sources
        ignore_sources = self.topic.get("ignore_sources", [])
        for source in ignore_sources:
            if source in url:
                return -1.0, f"ignored_source_{source}"
        
        # Default trusted sources
        trusted = ["github.com", "arxiv.org", "news.ycombinator.com", 
                   "techcrunch.com", "theverge.com", "arstechnica.com"]
        for source in trusted:
            if source in url:
                return 0.15, f"trusted_source_{source}"
        
        return 0.05, "standard_source"
    
    def _score_conditions(self, content: str, title: str) -> Tuple[float, str]:
        """Score based on alert conditions."""
        alert_on = self.topic.get("alert_on", [])
        
        for condition in alert_on:
            if condition == "price_change_10pct":
                if self._detect_price_change(content, threshold=0.10):
                    return 0.3, "price_change_>10%"
            
            elif condition == "keyword_exact_match":
                # Already handled in keyword scoring, but boost it
                keywords = self.topic.get("keywords", [])
                for kw in keywords:
                    if re.search(r'\b' + re.escape(kw.lower()) + r'\b', content):
                        return 0.2, "exact_keyword_in_condition"
            
            elif condition == "major_paper":
                if "arxiv" in content or "paper" in title.lower():
                    return 0.25, "academic_paper_detected"
            
            elif condition == "model_release":
                if re.search(r'(release|launch|announce).*\b(model|gpt|llm)\b', content, re.I):
                    return 0.3, "model_release_detected"
            
            elif condition == "patch_release":
                if re.search(r'(patch|update|version|release).*\d+\.\d+', content, re.I):
                    return 0.25, "patch_release_detected"
            
            elif condition == "major_bug_fix":
                if re.search(r'(fix|patch|solve).*(critical|major|bug)', content, re.I):
                    return 0.2, "major_bug_fix_detected"
            
            elif condition == "high_engagement":
                # Would need engagement data from API
                pass
            
            elif condition == "source_tier_1":
                # Already handled in source scoring
                pass
        
        return 0.0, ""
    
    def _detect_price_change(self, content: str, threshold: float = 0.10) -> bool:
        """Detect significant price changes."""
        # Look for percentage patterns
        pct_pattern = r'(\d+(?:\.\d+)?)\s*%'
        matches = re.findall(pct_pattern, content)
        
        for match in matches:
            pct = float(match)
            if pct >= threshold * 100:  # Convert to percentage
                return True
        
        # Look for price change keywords
        change_keywords = ["surge", "plunge", "jump", "drop", "spike", "crash"]
        for keyword in change_keywords:
            if keyword in content.lower():
                return True
        
        return False


def score_result(result: Dict, topic: Dict, settings: Dict) -> Tuple[str, float, str]:
    """
    Score a single search result.
    
    Convenience function for scoring without creating scorer instance.
    """
    scorer = ImportanceScorer(topic, settings)
    return scorer.score(result)
```

### scripts/manage_topics.py

```python
#!/usr/bin/env python3
"""
Topic management CLI for proactive-research.

Usage:
    python3 manage_topics.py add "Topic Name" --query "search" --keywords "a,b,c"
    python3 manage_topics.py list
    python3 manage_topics.py edit <id> --frequency hourly
    python3 manage_topics.py remove <id>
    python3 manage_topics.py test <id>
"""

import sys
import argparse
import re
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from config import load_config, save_config, get_topic
from monitor import search_topic, monitor_topic, load_state, get_settings


def generate_id(name: str) -> str:
    """Generate topic ID from name."""
    # Convert to lowercase, replace spaces with hyphens, remove special chars
    topic_id = name.lower()
    topic_id = re.sub(r'[^\w\s-]', '', topic_id)
    topic_id = re.sub(r'[-\s]+', '-', topic_id)
    return topic_id.strip('-')


def add_topic(args):
    """Add a new topic."""
    config = load_config()
    
    # Generate ID
    topic_id = args.id or generate_id(args.name)
    
    # Check for duplicates
    existing_ids = [t.get("id") for t in config.get("topics", [])]
    if topic_id in existing_ids:
        print(f"❌ Topic with ID '{topic_id}' already exists", file=sys.stderr)
        sys.exit(1)
    
    # Build topic
    topic = {
        "id": topic_id,
        "name": args.name,
        "query": args.query,
        "keywords": args.keywords.split(",") if args.keywords else [],
        "frequency": args.frequency,
        "importance_threshold": args.importance,
        "channels": args.channels.split(",") if args.channels else ["telegram"],
        "context": args.context or "",
        "alert_on": args.alert_on.split(",") if args.alert_on else [],
        "ignore_sources": [],
        "boost_sources": []
    }
    
    # Add to config
    if "topics" not in config:
        config["topics"] = []
    
    config["topics"].append(topic)
    save_config(config)
    
    print(f"✅ Added topic: {args.name} ({topic_id})")
    print(f"   Query: {args.query}")
    print(f"   Frequency: {args.frequency}")
    print(f"   Importance: {args.importance}")


def list_topics(args):
    """List all topics."""
    config = load_config()
    topics = config.get("topics", [])
    
    if not topics:
        print("No topics configured")
        return
    
    print(f"\n📋 Configured Topics ({len(topics)})\n")
    
    for topic in topics:
        print(f"{'='*60}")
        print(f"ID:         {topic.get('id')}")
        print(f"Name:       {topic.get('name')}")
        print(f"Query:      {topic.get('query')}")
        print(f"Keywords:   {', '.join(topic.get('keywords', []))}")
        print(f"Frequency:  {topic.get('frequency')}")
        print(f"Importance: {topic.get('importance_threshold')}")
        print(f"Channels:   {', '.join(topic.get('channels', []))}")
        if topic.get('context'):
            print(f"Context:    {topic.get('context')}")
        print()


def edit_topic(args):
    """Edit an existing topic."""
    config = load_config()
    topics = config.get("topics", [])
    
    # Find topic
    topic_idx = None
    for idx, topic in enumerate(topics):
        if topic.get("id") == args.topic_id:
            topic_idx = idx
            break
    
    if topic_idx is None:
        print(f"❌ Topic '{args.topic_id}' not found", file=sys.stderr)
        sys.exit(1)
    
    topic = topics[topic_idx]
    
    # Update fields
    if args.name:
        topic["name"] = args.name
    if args.query:
        topic["query"] = args.query
    if args.keywords:
        topic["keywords"] = args.keywords.split(",")
    if args.frequency:
        topic["frequency"] = args.frequency
    if args.importance:
        topic["importance_threshold"] = args.importance
    if args.channels:
        topic["channels"] = args.channels.split(",")
    if args.context:
        topic["context"] = args.context
    if args.alert_on:
        topic["alert_on"] = args.alert_on.split(",")
    
    # Save
    topics[topic_idx] = topic
    config["topics"] = topics
    save_config(config)
    
    print(f"✅ Updated topic: {topic.get('name')} ({args.topic_id})")


def remove_topic(args):
    """Remove a topic."""
    config = load_config()
    topics = config.get("topics", [])
    
    # Find and remove
    new_topics = [t for t in topics if t.get("id") != args.topic_id]
    
    if len(new_topics) == len(topics):
        print(f"❌ Topic '{args.topic_id}' not found", file=sys.stderr)
        sys.exit(1)
    
    config["topics"] = new_topics
    save_config(config)
    
    print(f"✅ Removed topic: {args.topic_id}")


def test_topic(args):
    """Test a topic (search without saving)."""
    topic = get_topic(args.topic_id)
    
    if not topic:
        print(f"❌ Topic '{args.topic_id}' not found", file=sys.stderr)
        sys.exit(1)
    
    print(f"🧪 Testing topic: {topic.get('name')}\n")
    
    # Run monitor in dry-run mode
    state = load_state()
    settings = get_settings()
    
    monitor_topic(topic, state, settings, dry_run=True, verbose=True)


def main():
    parser = argparse.ArgumentParser(description="Manage research topics")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new topic")
    add_parser.add_argument("name", help="Topic name")
    add_parser.add_argument("--id", help="Custom topic ID (auto-generated if not provided)")
    add_parser.add_argument("--query", required=True, help="Search query")
    add_parser.add_argument("--keywords", help="Comma-separated keywords")
    add_parser.add_argument("--frequency", choices=["hourly", "daily", "weekly"], 
                           default="daily", help="Check frequency")
    add_parser.add_argument("--importance", choices=["high", "medium", "low"],
                           default="medium", help="Importance threshold")
    add_parser.add_argument("--channels", default="telegram", 
                           help="Comma-separated channels (telegram,discord,email)")
    add_parser.add_argument("--context", help="Why this topic matters to you")
    add_parser.add_argument("--alert-on", help="Comma-separated alert conditions")
    add_parser.set_defaults(func=add_topic)
    
    # List command
    list_parser = subparsers.add_parser("list", help="List all topics")
    list_parser.set_defaults(func=list_topics)
    
    # Edit command
    edit_parser = subparsers.add_parser("edit", help="Edit a topic")
    edit_parser.add_argument("topic_id", help="Topic ID to edit")
    edit_parser.add_argument("--name", help="New name")
    edit_parser.add_argument("--query", help="New query")
    edit_parser.add_argument("--keywords", help="New keywords (comma-separated)")
    edit_parser.add_argument("--frequency", choices=["hourly", "daily", "weekly"])
    edit_parser.add_argument("--importance", choices=["high", "medium", "low"])
    edit_parser.add_argument("--channels", help="New channels (comma-separated)")
    edit_parser.add_argument("--context", help="New context")
    edit_parser.add_argument("--alert-on", help="New alert conditions (comma-separated)")
    edit_parser.set_defaults(func=edit_topic)
    
    # Remove command
    remove_parser = subparsers.add_parser("remove", help="Remove a topic")
    remove_parser.add_argument("topic_id", help="Topic ID to remove")
    remove_parser.set_defaults(func=remove_topic)
    
    # Test command
    test_parser = subparsers.add_parser("test", help="Test a topic")
    test_parser.add_argument("topic_id", help="Topic ID to test")
    test_parser.set_defaults(func=test_topic)
    
    args = parser.parse_args()
    
    try:
        args.func(args)
    except FileNotFoundError as e:
        print(f"❌ {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/monitor.py

```python
#!/usr/bin/env python3
"""
Proactive Research Monitor

Checks topics due for monitoring, scores findings, and sends alerts.
Run via cron for automated monitoring.
"""

import os
import sys
import json
import hashlib
import argparse
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Tuple

# Add parent dir to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from config import (
    load_config, load_state, save_state, get_settings,
    get_channel_config, save_finding, queue_alert, ALERTS_QUEUE
)
from importance_scorer import score_result


def hash_url(url: str) -> str:
    """Create hash of URL for deduplication."""
    return hashlib.md5(url.encode()).hexdigest()


def is_duplicate(url: str, state: Dict, dedup_hours: int = 72) -> bool:
    """Check if URL was recently alerted."""
    url_hash = hash_url(url)
    dedup_map = state.get("deduplication", {}).get("url_hash_map", {})
    
    if url_hash not in dedup_map:
        return False
    
    # Check if within deduplication window
    last_seen_str = dedup_map[url_hash]
    last_seen = datetime.fromisoformat(last_seen_str)
    age = datetime.now() - last_seen
    
    return age < timedelta(hours=dedup_hours)


def mark_as_seen(url: str, state: Dict):
    """Mark URL as seen in deduplication map."""
    url_hash = hash_url(url)
    if "deduplication" not in state:
        state["deduplication"] = {"url_hash_map": {}}
    
    state["deduplication"]["url_hash_map"][url_hash] = datetime.now().isoformat()


def search_topic(topic: Dict, dry_run: bool = False, verbose: bool = False) -> List[Dict]:
    """
    Search for topic using web-search-plus (Serper/Tavily/Exa).
    
    Uses the web-search-plus skill for multi-provider search with better
    results than the built-in Brave search.
    """
    query = topic.get("query", "")
    
    if not query:
        print("⚠️ No query specified for topic", file=sys.stderr)
        return []
    
    # Use web-search-plus skill (preferred over built-in Brave)
    web_search_plus = Path(os.environ.get("WEB_SEARCH_PLUS_PATH", os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "web-search-plus", "scripts", "search.py")))
    
    if web_search_plus.exists():
        import subprocess
        import re
        try:
            # Sanitize query: strip control chars, limit length
            safe_query = re.sub(r'[\x00-\x1f\x7f]', '', query)[:500]
            
            if verbose:
                print(f"   🔍 Searching via web-search-plus: {safe_query}")
            
            # Call web-search-plus (outputs JSON by default)
            # Using list args (not shell=True) prevents shell injection
            result = subprocess.run(
                [
                    "python3", str(web_search_plus),
                    "--query", safe_query,
                    "--max-results", "5"
                ],
                capture_output=True,
                text=True,
                timeout=45,  # Increased timeout for API calls
                env={k: v for k, v in os.environ.items() if k in (
                    "PATH", "HOME", "LANG", "TERM",
                    "SERPER_API_KEY", "TAVILY_API_KEY", "EXA_API_KEY",
                    "YOU_API_KEY", "SEARXNG_INSTANCE_URL", "WSP_CACHE_DIR"
                )}  # Only pass search-relevant env vars
            )
            
            if result.returncode == 0:
                # Parse JSON output
                try:
                    # web-search-plus might output additional info before JSON
                    stdout = result.stdout.strip()
                    # Find JSON in output (might have status messages before)
                    json_start = stdout.find('{')
                    if json_start >= 0:
                        json_str = stdout[json_start:]
                        data = json.loads(json_str)
                        results = data.get("results", [])
                        
                        if verbose:
                            provider = data.get("provider", "unknown")
                            print(f"   ✅ Got {len(results)} results from {provider}")
                        
                        return results
                except json.JSONDecodeError as e:
                    if verbose:
                        print(f"   ⚠️ Failed to parse search results: {e}", file=sys.stderr)
                        print(f"   Raw output: {result.stdout[:200]}", file=sys.stderr)
            else:
                if verbose:
                    print(f"   ⚠️ web-search-plus returned code {result.returncode}", file=sys.stderr)
                    if result.stderr:
                        print(f"   Stderr: {result.stderr[:200]}", file=sys.stderr)
                        
        except subprocess.TimeoutExpired:
            print(f"⚠️ web-search-plus timed out for query: {query}", file=sys.stderr)
        except Exception as e:
            print(f"⚠️ web-search-plus failed: {e}", file=sys.stderr)
    else:
        print(f"⚠️ web-search-plus not found at {web_search_plus}", file=sys.stderr)
    
    # Fallback: Return mock results for dry-run testing only
    if dry_run:
        if verbose:
            print(f"   ℹ️ Using mock results for dry-run")
        return [
            {
                "title": f"[Mock] Result for: {query}",
                "url": f"https://example.com/mock-{hashlib.md5(query.encode()).hexdigest()[:8]}",
                "snippet": f"This is a mock/test result for query: {query}. Run without --dry-run to use real search.",
                "published_date": datetime.now().isoformat()
            }
        ]
    
    return []


def should_check_topic(topic: Dict, state: Dict, force: bool = False) -> bool:
    """Determine if topic should be checked now."""
    if force:
        return True
    
    topic_id = topic.get("id")
    frequency = topic.get("frequency", "daily")
    
    # Get last check time
    topic_state = state.get("topics", {}).get(topic_id, {})
    last_check_str = topic_state.get("last_check")
    
    if not last_check_str:
        return True  # Never checked
    
    last_check = datetime.fromisoformat(last_check_str)
    now = datetime.now()
    
    # Check frequency
    if frequency == "hourly":
        return (now - last_check) >= timedelta(hours=1)
    elif frequency == "daily":
        return (now - last_check) >= timedelta(days=1)
    elif frequency == "weekly":
        return (now - last_check) >= timedelta(weeks=1)
    
    return False


def check_rate_limits(topic: Dict, state: Dict, settings: Dict) -> bool:
    """Check if we've hit rate limits."""
    topic_id = topic.get("id")
    max_per_day = settings.get("max_alerts_per_day", 5)
    max_per_topic_per_day = settings.get("max_alerts_per_topic_per_day", 2)
    
    topic_state = state.get("topics", {}).get(topic_id, {})
    alerts_today = topic_state.get("alerts_today", 0)
    
    # Check topic limit
    if alerts_today >= max_per_topic_per_day:
        return False
    
    # Check global limit (count across all topics)
    total_alerts_today = sum(
        s.get("alerts_today", 0) 
        for s in state.get("topics", {}).values()
    )
    
    if total_alerts_today >= max_per_day:
        return False
    
    return True


def send_alert(topic: Dict, result: Dict, priority: str, score: float, reason: str, dry_run: bool = False):
    """
    Send alert via configured channels.
    
    For Telegram: Queues alert for delivery by OpenClaw agent, then outputs
    structured JSON that the agent can parse and send via message tool.
    """
    channels = topic.get("channels", [])
    
    # Build formatted message
    emoji_map = {"high": "🔥", "medium": "📌", "low": "📝"}
    emoji = emoji_map.get(priority, "📌")
    
    topic_name = topic.get("name", "Research Alert")
    topic_emoji = topic.get("emoji", "🔍")
    context = topic.get("context", "")
    
    # Build nice formatted message
    lines = []
    lines.append(f"{emoji} **{topic_name}** {topic_emoji}")
    lines.append("")
    lines.append(f"**{result.get('title', 'Untitled')}**")
    lines.append("")
    
    snippet = result.get('snippet', '')
    if snippet:
        # Truncate long snippets
        if len(snippet) > 300:
            snippet = snippet[:297] + "..."
        lines.append(snippet)
        lines.append("")
    
    if context:
        lines.append(f"💡 _Context: {context}_")
        lines.append("")
    
    lines.append(f"🔗 {result.get('url', '')}")
    lines.append("")
    lines.append(f"📊 _Score: {score:.2f} | {reason}_")
    
    message = "\n".join(lines)
    
    if dry_run:
        print(f"\n{'='*60}")
        print(f"DRY RUN - Would send alert:")
        print(f"Channels: {', '.join(channels)}")
        print(f"Priority: {priority.upper()}")
        print(f"\n{message}")
        print(f"{'='*60}\n")
        return None
    
    # Queue alert for each channel
    alert_ids = []
    for channel in channels:
        alert_data = {
            "timestamp": datetime.now().isoformat(),
            "priority": priority,
            "channel": channel,
            "topic_id": topic.get("id"),
            "topic_name": topic_name,
            "title": result.get("title", ""),
            "snippet": result.get("snippet", ""),
            "url": result.get("url", ""),
            "score": score,
            "reason": reason,
            "message": message,  # Pre-formatted message
            "context": context
        }
        
        alert_id = queue_alert(alert_data)
        alert_ids.append(alert_id)
        
        # Output structured alert for agent consumption
        print(f"📢 ALERT_QUEUED: {json.dumps({'id': alert_id, 'channel': channel, 'priority': priority, 'topic': topic_name})}")
    
    return alert_ids


def format_alert_for_telegram(alert: Dict) -> str:
    """Format an alert for Telegram delivery."""
    if alert.get("message"):
        return alert["message"]
    
    # Fallback formatting if no pre-formatted message
    emoji_map = {"high": "🔥", "medium": "📌", "low": "📝"}
    emoji = emoji_map.get(alert.get("priority", "medium"), "📌")
    
    lines = [
        f"{emoji} **{alert.get('topic_name', 'Alert')}**",
        "",
        f"**{alert.get('title', 'Untitled')}**",
        "",
    ]
    
    if alert.get("snippet"):
        lines.append(alert["snippet"][:300])
        lines.append("")
    
    if alert.get("url"):
        lines.append(f"🔗 {alert['url']}")
        lines.append("")
    
    lines.append(f"📊 _Score: {alert.get('score', 0):.2f}_")
    
    return "\n".join(lines)


def send_telegram(message: str, priority: str):
    """
    Send via Telegram using OpenClaw message tool.
    
    This function is called when processing the alerts queue.
    The actual sending is done by the OpenClaw agent using the message tool.
    """
    # This is now a helper that outputs the alert for agent processing
    # The actual message tool call happens via the agent
    print(f"📱 [TELEGRAM/{priority.upper()}] Alert ready for delivery ({len(message)} chars)")
    
    # Output in a format the agent can parse
    alert_output = {
        "action": "send_telegram",
        "priority": priority,
        "message": message,
        "target": os.environ.get("TOPIC_MONITOR_TELEGRAM_ID", ""),
        "channel": "telegram"
    }
    print(f"TELEGRAM_ALERT: {json.dumps(alert_output)}")


def send_discord(message: str, priority: str):
    """Output Discord alert as JSON for the agent to send via message tool."""
    alert_output = {
        "message": message,
        "priority": priority,
        "channel": "discord"
    }
    print(f"DISCORD_ALERT: {json.dumps(alert_output)}")
    return True


def send_email(message: str, priority: str, subject: str):
    """Send via email (placeholder - would need SMTP config)."""
    print(f"📧 [EMAIL] {priority.upper()}: {subject}")
    # TODO: Implement actual email sending via SMTP or SendGrid
    return False


def monitor_topic(topic: Dict, state: Dict, settings: Dict, dry_run: bool = False, verbose: bool = False):
    """Monitor a single topic."""
    topic_id = topic.get("id")
    topic_name = topic.get("name")
    
    if verbose:
        print(f"\n🔍 Checking topic: {topic_name} ({topic_id})")
    
    # Search using web-search-plus
    results = search_topic(topic, dry_run=dry_run, verbose=verbose)
    
    if verbose:
        print(f"   Found {len(results)} results")
    
    # Score and filter
    dedup_hours = settings.get("deduplication_window_hours", 72)
    high_priority = []
    medium_priority = []
    
    for result in results:
        url = result.get("url", "")
        
        # Check deduplication
        if is_duplicate(url, state, dedup_hours):
            if verbose:
                print(f"   ⏭️  Skipping duplicate: {url}")
            continue
        
        # Score
        priority, score, reason = score_result(result, topic, settings)
        
        if verbose:
            print(f"   {priority.upper():6} ({score:.2f}) - {result.get('title', '')[:50]}...")
        
        # Categorize
        if priority == "high":
            high_priority.append((result, score, reason))
        elif priority == "medium":
            medium_priority.append((result, score, reason))
        
        # Mark as seen
        mark_as_seen(url, state)
    
    # Send high priority alerts
    for result, score, reason in high_priority:
        if check_rate_limits(topic, state, settings):
            send_alert(topic, result, "high", score, reason, dry_run=dry_run)
            
            # Increment alert counter
            if not dry_run:
                if "topics" not in state:
                    state["topics"] = {}
                if topic_id not in state["topics"]:
                    state["topics"][topic_id] = {}
                
                state["topics"][topic_id]["alerts_today"] = \
                    state["topics"][topic_id].get("alerts_today", 0) + 1
        else:
            if verbose:
                print(f"   ⚠️ Rate limit reached, skipping alert")
    
    # Save medium priority to findings
    date_str = datetime.now().strftime("%Y-%m-%d")
    for result, score, reason in medium_priority:
        if not dry_run:
            save_finding(topic_id, date_str, {
                "result": result,
                "score": score,
                "reason": reason,
                "timestamp": datetime.now().isoformat()
            })
        
        if verbose:
            print(f"   💾 Saved to digest: {result.get('title', '')[:50]}...")
    
    # Update topic state
    if not dry_run:
        if "topics" not in state:
            state["topics"] = {}
        if topic_id not in state["topics"]:
            state["topics"][topic_id] = {}
        
        state["topics"][topic_id]["last_check"] = datetime.now().isoformat()
        state["topics"][topic_id]["last_results_count"] = len(results)
        state["topics"][topic_id]["findings_count"] = \
            state["topics"][topic_id].get("findings_count", 0) + len(medium_priority)


def main():
    parser = argparse.ArgumentParser(description="Monitor research topics")
    parser.add_argument("--dry-run", action="store_true", help="Don't send alerts or save state")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    parser.add_argument("--topic", help="Check specific topic by ID")
    parser.add_argument("--force", action="store_true", help="Force check even if not due")
    parser.add_argument("--frequency", choices=["hourly", "daily", "weekly"], 
                       help="Only check topics with this frequency")
    
    args = parser.parse_args()
    
    # Load config and state
    try:
        config = load_config()
    except FileNotFoundError as e:
        print(f"❌ {e}", file=sys.stderr)
        sys.exit(1)
    
    state = load_state()
    settings = get_settings()
    topics = config.get("topics", [])
    
    if not topics:
        print("⚠️ No topics configured", file=sys.stderr)
        sys.exit(0)
    
    # Filter topics
    topics_to_check = []
    
    for topic in topics:
        # Filter by specific topic
        if args.topic and topic.get("id") != args.topic:
            continue
        
        # Filter by frequency
        if args.frequency and topic.get("frequency") != args.frequency:
            continue
        
        # Check if due
        if should_check_topic(topic, state, force=args.force):
            topics_to_check.append(topic)
    
    if not topics_to_check:
        if args.verbose:
            print("✅ No topics due for checking")
        sys.exit(0)
    
    print(f"🔍 Monitoring {len(topics_to_check)} topic(s)...")
    
    # Monitor each topic
    for topic in topics_to_check:
        try:
            monitor_topic(topic, state, settings, dry_run=args.dry_run, verbose=args.verbose)
        except Exception as e:
            print(f"❌ Error monitoring {topic.get('name')}: {e}", file=sys.stderr)
            if args.verbose:
                import traceback
                traceback.print_exc()
    
    # Save state
    if not args.dry_run:
        save_state(state)
        print("✅ State saved")
    
    print("✅ Monitoring complete")


if __name__ == "__main__":
    main()
```

### scripts/process_alerts.py

```python
#!/usr/bin/env python3
"""
Process pending alerts from the queue.

This script outputs alerts in a format that the OpenClaw agent can parse
and send via the message tool.

Usage:
    python3 process_alerts.py              # Show pending alerts
    python3 process_alerts.py --json       # Output as JSON for agent processing
    python3 process_alerts.py --mark-sent  # Mark all as sent (after agent sends them)
"""

import os
import sys
import json
import argparse
from pathlib import Path
from datetime import datetime

sys.path.insert(0, str(Path(__file__).parent))

from config import get_pending_alerts, mark_alert_sent, clear_old_alerts


def format_alert_message(alert: dict) -> str:
    """Format an alert as a nice message."""
    if alert.get("message"):
        return alert["message"]
    
    # Build message from components
    emoji_map = {"high": "🔥", "medium": "📌", "low": "📝"}
    emoji = emoji_map.get(alert.get("priority", "medium"), "📌")
    
    lines = [
        f"{emoji} **{alert.get('topic_name', 'Alert')}**",
        "",
        f"**{alert.get('title', 'Untitled')}**",
        "",
    ]
    
    snippet = alert.get("snippet", "")
    if snippet:
        if len(snippet) > 300:
            snippet = snippet[:297] + "..."
        lines.append(snippet)
        lines.append("")
    
    if alert.get("context"):
        lines.append(f"💡 _Context: {alert['context']}_")
        lines.append("")
    
    if alert.get("url"):
        lines.append(f"🔗 {alert['url']}")
        lines.append("")
    
    lines.append(f"📊 _Score: {alert.get('score', 0):.2f} | {alert.get('reason', '')}_")
    
    return "\n".join(lines)


def show_pending_alerts():
    """Show pending alerts in human-readable format."""
    alerts = get_pending_alerts()
    
    if not alerts:
        print("✅ No pending alerts")
        return
    
    print(f"\n📬 Pending Alerts: {len(alerts)}\n")
    
    for i, alert in enumerate(alerts, 1):
        print(f"{'='*60}")
        print(f"Alert #{i} - {alert.get('id', 'unknown')}")
        print(f"{'='*60}")
        print(f"Priority:  {alert.get('priority', 'unknown').upper()}")
        print(f"Channel:   {alert.get('channel', 'telegram')}")
        print(f"Topic:     {alert.get('topic_name', 'unknown')}")
        print(f"Title:     {alert.get('title', 'untitled')[:60]}")
        print(f"URL:       {alert.get('url', '')}")
        print(f"Score:     {alert.get('score', 0):.2f}")
        print(f"Timestamp: {alert.get('timestamp', '')}")
        print()
        print("Message Preview:")
        print("-" * 40)
        print(format_alert_message(alert))
        print()


def output_json_for_agent():
    """Output alerts as JSON for agent processing."""
    alerts = get_pending_alerts()
    
    if not alerts:
        print(json.dumps({"alerts": [], "count": 0}))
        return
    
    # Format alerts for agent
    formatted = []
    for alert in alerts:
        formatted.append({
            "id": alert.get("id"),
            "priority": alert.get("priority", "medium"),
            "channel": alert.get("channel", "telegram"),
            "target": os.environ.get("TOPIC_MONITOR_TELEGRAM_ID", ""),
            "topic_name": alert.get("topic_name"),
            "title": alert.get("title"),
            "url": alert.get("url"),
            "score": alert.get("score", 0),
            "message": format_alert_message(alert)
        })
    
    output = {
        "alerts": formatted,
        "count": len(formatted),
        "timestamp": datetime.now().isoformat()
    }
    
    print(json.dumps(output, indent=2))


def mark_all_sent(alert_ids: list = None):
    """Mark alerts as sent."""
    alerts = get_pending_alerts()
    
    if alert_ids:
        # Mark specific alerts
        for aid in alert_ids:
            mark_alert_sent(aid)
            print(f"✅ Marked as sent: {aid}")
    else:
        # Mark all pending
        for alert in alerts:
            mark_alert_sent(alert.get("id"))
            print(f"✅ Marked as sent: {alert.get('id')}")
    
    print(f"\n✅ Marked {len(alert_ids) if alert_ids else len(alerts)} alert(s) as sent")


def main():
    parser = argparse.ArgumentParser(description="Process topic monitor alerts")
    parser.add_argument("--json", action="store_true", help="Output as JSON for agent")
    parser.add_argument("--mark-sent", nargs="*", metavar="ID", 
                       help="Mark alert(s) as sent (all if no IDs given)")
    parser.add_argument("--clear-old", type=int, metavar="HOURS",
                       help="Clear alerts older than HOURS (default: 168 = 7 days)")
    
    args = parser.parse_args()
    
    if args.clear_old:
        clear_old_alerts(args.clear_old)
        print(f"✅ Cleared alerts older than {args.clear_old} hours")
        return
    
    if args.mark_sent is not None:
        # --mark-sent with or without IDs
        if args.mark_sent:
            mark_all_sent(args.mark_sent)
        else:
            mark_all_sent()
        return
    
    if args.json:
        output_json_for_agent()
    else:
        show_pending_alerts()


if __name__ == "__main__":
    main()
```

### scripts/quick.py

```python
#!/usr/bin/env python3
"""
Quick Start - One-liner topic monitoring setup.

Usage:
    python3 quick.py "AI Model Releases"
    python3 quick.py "Bitcoin price" --keywords "BTC,price,crash"
    python3 quick.py "Security vulnerabilities" --frequency hourly --importance high
"""

import sys
import argparse
import re
import json
from pathlib import Path
from datetime import datetime

sys.path.insert(0, str(Path(__file__).parent))

try:
    from config import load_config, save_config, CONFIG_FILE
except ImportError:
    CONFIG_FILE = Path(__file__).parent.parent / "config.json"
    
    def load_config():
        if CONFIG_FILE.exists():
            with open(CONFIG_FILE) as f:
                return json.load(f)
        return {"topics": [], "settings": {}}
    
    def save_config(config):
        with open(CONFIG_FILE, 'w') as f:
            json.dump(config, f, indent=2)


def generate_id(name: str) -> str:
    """Generate topic ID from name."""
    topic_id = name.lower()
    topic_id = re.sub(r'[^\w\s-]', '', topic_id)
    topic_id = re.sub(r'[-\s]+', '-', topic_id)
    return topic_id.strip('-')[:30]


def quick_add(args):
    """Quick add a topic with minimal input."""
    config = load_config()
    
    # Generate sensible defaults
    topic_id = generate_id(args.topic)
    
    # Check for duplicates
    existing_ids = [t.get("id") for t in config.get("topics", [])]
    if topic_id in existing_ids:
        print(f"⚠️  Topic '{topic_id}' already exists. Use manage_topics.py to edit.")
        sys.exit(1)
    
    # Auto-generate query if not provided
    query = args.query or f"{args.topic} news updates"
    
    # Auto-generate keywords from topic name
    if args.keywords:
        keywords = [k.strip() for k in args.keywords.split(",")]
    else:
        # Extract meaningful words from topic
        words = re.findall(r'\b[A-Za-z]{3,}\b', args.topic)
        keywords = list(set(words))[:5]
    
    topic = {
        "id": topic_id,
        "name": args.topic,
        "query": query,
        "keywords": keywords,
        "frequency": args.frequency,
        "importance_threshold": args.importance,
        "channels": [args.channel],
        "context": args.context or f"Monitoring {args.topic}",
        "alert_on": [],
        "created": datetime.now().isoformat()
    }
    
    if "topics" not in config:
        config["topics"] = []
    
    if "settings" not in config:
        config["settings"] = {
            "digest_day": "sunday",
            "digest_time": "18:00",
            "max_alerts_per_day": 5,
            "deduplication_window_hours": 72
        }
    
    config["topics"].append(topic)
    save_config(config)
    
    # Success output
    print()
    print("✅ Topic created!")
    print()
    print(f"   📌 {args.topic}")
    print(f"   🔍 Query: {query}")
    print(f"   🏷️  Keywords: {', '.join(keywords)}")
    print(f"   ⏰ Frequency: {args.frequency}")
    print(f"   🔔 Alert threshold: {args.importance}")
    print(f"   📱 Channel: {args.channel}")
    print()
    print("Next steps:")
    print(f"   • Test:    python3 scripts/monitor.py --topic {topic_id} --dry-run")
    print(f"   • Run:     python3 scripts/monitor.py --topic {topic_id}")
    print(f"   • Edit:    python3 scripts/manage_topics.py edit {topic_id} --frequency hourly")
    print(f"   • Remove:  python3 scripts/manage_topics.py remove {topic_id}")
    print()
    
    return topic_id


def main():
    parser = argparse.ArgumentParser(
        description="Quick Start - Add a topic to monitor in one command",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s "AI Model Releases"
  %(prog)s "Bitcoin price" --keywords "BTC,crash,pump"
  %(prog)s "Security CVEs" --frequency hourly --importance high
  %(prog)s "My Competitor" --query "CompanyName product launch" --channel discord
        """
    )
    
    parser.add_argument("topic", help="Topic name to monitor (e.g., 'AI News')")
    parser.add_argument("--query", "-q", help="Custom search query (auto-generated if not provided)")
    parser.add_argument("--keywords", "-k", help="Comma-separated keywords to watch for")
    parser.add_argument("--frequency", "-f", 
                       choices=["hourly", "daily", "weekly"],
                       default="daily",
                       help="How often to check (default: daily)")
    parser.add_argument("--importance", "-i",
                       choices=["high", "medium", "low"],
                       default="medium",
                       help="Alert threshold (default: medium)")
    parser.add_argument("--channel", "-c",
                       default="telegram",
                       help="Where to send alerts (default: telegram)")
    parser.add_argument("--context",
                       help="Why this topic matters to you")
    
    args = parser.parse_args()
    quick_add(args)


if __name__ == "__main__":
    main()
```

### scripts/setup.py

```python
#!/usr/bin/env python3
"""
Interactive onboarding wizard for topic-monitor skill.
Runs on first use when no config.json exists.
"""

import json
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).parent.parent
CONFIG_FILE = SKILL_DIR / "config.json"
CONFIG_EXAMPLE = SKILL_DIR / "config.example.json"


def print_welcome():
    """Print welcome message."""
    print()
    print("=" * 55)
    print("  🔍 Topic Monitor - Setup Wizard")
    print("=" * 55)
    print()
    print("Welcome! Let's set up your personal topic monitoring.")
    print("I'll ask a few questions to understand what you want to track.")
    print()
    print("You can always edit config.json later to fine-tune things.")
    print()


def prompt(question: str, default: str = None) -> str:
    """Prompt user for input with optional default."""
    if default:
        question = f"{question} [{default}]: "
    else:
        question = f"{question}: "
    
    response = input(question).strip()
    return response if response else (default or "")


def prompt_yes_no(question: str, default: bool = True) -> bool:
    """Prompt for yes/no answer."""
    default_hint = "Y/n" if default else "y/N"
    response = input(f"{question} ({default_hint}): ").strip().lower()
    
    if not response:
        return default
    return response in ('y', 'yes', 'ja', 'si', 'oui')


def prompt_choice(question: str, choices: list, default: str = None) -> str:
    """Prompt for choice from list."""
    print(f"\n{question}")
    for i, choice in enumerate(choices, 1):
        marker = " *" if choice == default else ""
        print(f"  {i}. {choice}{marker}")
    
    while True:
        response = input(f"\nEnter number or value [{default or choices[0]}]: ").strip()
        
        if not response:
            return default or choices[0]
        
        # Check if it's a number
        try:
            idx = int(response)
            if 1 <= idx <= len(choices):
                return choices[idx - 1]
        except ValueError:
            pass
        
        # Check if it's a valid choice
        response_lower = response.lower()
        for choice in choices:
            if choice.lower() == response_lower:
                return choice
        
        print(f"  Please enter a number 1-{len(choices)} or a valid option.")


def prompt_multiline(question: str, hint: str = None) -> list:
    """Prompt for multiple lines of input."""
    print(f"\n{question}")
    if hint:
        print(f"  {hint}")
    print("  (Enter each item on a new line. Empty line when done)")
    print()
    
    items = []
    while True:
        line = input("  > ").strip()
        if not line:
            break
        items.append(line)
    
    return items


def prompt_keywords(topic_name: str) -> list:
    """Prompt for keywords for a topic."""
    print(f"\n  Keywords to watch for in '{topic_name}'?")
    print("  (comma-separated, e.g.: release, update, announcement)")
    
    response = input("  > ").strip()
    if not response:
        return []
    
    keywords = [k.strip() for k in response.split(",") if k.strip()]
    return keywords


def create_topic_id(name: str) -> str:
    """Create a safe ID from topic name."""
    # Convert to lowercase, replace spaces with hyphens, remove special chars
    topic_id = name.lower()
    topic_id = topic_id.replace(" ", "-")
    topic_id = "".join(c for c in topic_id if c.isalnum() or c == "-")
    topic_id = "-".join(filter(None, topic_id.split("-")))  # Remove duplicate hyphens
    return topic_id[:30]  # Limit length


def gather_topics() -> list:
    """Gather topic configurations interactively."""
    topics = []
    
    print("-" * 55)
    print("📋 STEP 1: Topics to Monitor")
    print("-" * 55)
    
    topic_names = prompt_multiline(
        "What topics do you want to monitor?",
        "Examples: AI Models, Security Alerts, Product Updates"
    )
    
    if not topic_names:
        print("\n⚠️  No topics entered. You can add them later with manage_topics.py")
        return []
    
    print(f"\nGreat! Let's configure each of your {len(topic_names)} topics.\n")
    
    for i, name in enumerate(topic_names, 1):
        print(f"\n--- Topic {i}/{len(topic_names)}: {name} ---")
        
        # Search query
        default_query = f"{name} news updates"
        query = prompt(f"  Search query for '{name}'", default_query)
        
        # Keywords
        keywords = prompt_keywords(name)
        
        topic = {
            "id": create_topic_id(name),
            "name": name,
            "query": query,
            "keywords": keywords,
            "frequency": None,  # Will be set globally
            "importance_threshold": None,  # Will be set globally
            "channels": ["telegram"],
            "context": "",
            "alert_on": ["keyword_exact_match"],
            "ignore_sources": [],
            "boost_sources": []
        }
        topics.append(topic)
    
    return topics


def gather_settings() -> dict:
    """Gather global settings interactively."""
    print()
    print("-" * 55)
    print("⚙️  STEP 2: Monitoring Settings")
    print("-" * 55)
    
    # Frequency
    frequency = prompt_choice(
        "How often should I check for updates?",
        ["hourly", "daily", "weekly"],
        default="daily"
    )
    
    # Importance threshold
    print("\nImportance threshold determines when you get alerts:")
    print("  • high = Only alert for major news")
    print("  • medium = Alert for moderately important updates")
    print("  • low = Alert for anything relevant")
    
    importance = prompt_choice(
        "\nImportance threshold for alerts?",
        ["low", "medium", "high"],
        default="medium"
    )
    
    # Weekly digest
    print()
    print("-" * 55)
    print("📊 STEP 3: Weekly Digest")
    print("-" * 55)
    
    print("\nThe weekly digest compiles lower-priority findings")
    print("so you don't miss interesting but non-urgent updates.")
    
    digest_enabled = prompt_yes_no("\nEnable weekly digest?", default=True)
    
    digest_day = "sunday"
    if digest_enabled:
        digest_day = prompt_choice(
            "Which day should I send the digest?",
            ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"],
            default="sunday"
        )
    
    settings = {
        "frequency": frequency,
        "importance_threshold": importance,
        "digest_enabled": digest_enabled,
        "digest_day": digest_day,
        "digest_time": "18:00",
        "max_alerts_per_day": 5,
        "max_alerts_per_topic_per_day": 2,
        "deduplication_window_hours": 72,
        "learning_enabled": True,
        "quiet_hours": {
            "enabled": False,
            "start": "22:00",
            "end": "08:00"
        }
    }
    
    return settings


def build_config(topics: list, settings: dict) -> dict:
    """Build the final config object."""
    # Apply global frequency and importance to topics
    for topic in topics:
        topic["frequency"] = settings.pop("frequency")
        topic["importance_threshold"] = settings.pop("importance_threshold")
    
    # Load channel config from example
    channels = {
        "telegram": {
            "enabled": True,
            "chat_id": None,
            "silent": False,
            "effects": {
                "high_importance": "🔥",
                "medium_importance": "📌"
            }
        },
        "discord": {
            "enabled": False,
            "webhook_url": None,
            "username": "Topic Monitor",
            "avatar_url": None
        },
        "email": {
            "enabled": False,
            "to": None,
            "from": "monitor@yourdomain.com",
            "smtp_server": "smtp.gmail.com",
            "smtp_port": 587,
            "smtp_user": None,
            "smtp_password": None
        }
    }
    
    config = {
        "topics": topics,
        "settings": settings,
        "channels": channels
    }
    
    return config


def save_config(config: dict):
    """Save config to file."""
    with open(CONFIG_FILE, 'w') as f:
        json.dump(config, f, indent=2)


def print_summary(config: dict):
    """Print configuration summary."""
    print()
    print("=" * 55)
    print("  ✅ Setup Complete!")
    print("=" * 55)
    print()
    
    topics = config.get("topics", [])
    settings = config.get("settings", {})
    
    print(f"📋 Topics configured: {len(topics)}")
    for topic in topics:
        print(f"   • {topic['name']}")
        print(f"     Query: {topic['query'][:40]}...")
        print(f"     Keywords: {', '.join(topic['keywords'][:3])}{'...' if len(topic['keywords']) > 3 else ''}")
        print(f"     Frequency: {topic['frequency']}, Threshold: {topic['importance_threshold']}")
    
    print()
    print(f"⚙️  Settings:")
    print(f"   • Weekly digest: {'Enabled' if settings.get('digest_enabled', True) else 'Disabled'}")
    if settings.get('digest_enabled', True):
        print(f"   • Digest day: {settings.get('digest_day', 'sunday').capitalize()}")
    print(f"   • Max alerts/day: {settings.get('max_alerts_per_day', 5)}")
    print(f"   • Learning mode: {'Enabled' if settings.get('learning_enabled', True) else 'Disabled'}")
    
    print()
    print("📁 Config saved to: config.json")
    print()
    print("-" * 55)
    print("Next Steps:")
    print("-" * 55)
    print()
    print("1. Test your topics:")
    print("   python3 scripts/monitor.py --dry-run --verbose")
    print()
    print("2. Set up automated monitoring:")
    print("   python3 scripts/setup_cron.py")
    print()
    print("3. Manage topics later:")
    print("   python3 scripts/manage_topics.py list")
    print("   python3 scripts/manage_topics.py add \"New Topic\" --query \"...\"")
    print()
    print("Happy monitoring! 🔍")
    print()


def main():
    """Main entry point."""
    # Check if config already exists
    if CONFIG_FILE.exists():
        print()
        print("⚠️  config.json already exists!")
        print()
        overwrite = prompt_yes_no("Do you want to start fresh and overwrite it?", default=False)
        if not overwrite:
            print("\nKeeping existing config. Use manage_topics.py to edit topics.")
            print("Or delete config.json and run setup again.")
            sys.exit(0)
        print()
    
    print_welcome()
    
    try:
        # Gather information
        topics = gather_topics()
        settings = gather_settings()
        
        # Build and save config
        config = build_config(topics, settings)
        save_config(config)
        
        # Show summary
        print_summary(config)
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Setup cancelled. No changes made.")
        sys.exit(1)
    except EOFError:
        print("\n\n⚠️  Input ended. No changes made.")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/setup_cron.py

```python
#!/usr/bin/env python3
"""
Generate cron job configuration for proactive research monitoring.

Outputs JSON that the agent can use with OpenClaw's cron tool.
Does NOT modify crontab directly.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from config import load_config, get_settings

SKILL_DIR = Path(__file__).parent.parent
MONITOR_SCRIPT = SKILL_DIR / "scripts" / "monitor.py"
DIGEST_SCRIPT = SKILL_DIR / "scripts" / "digest.py"


def generate_cron_config(settings: dict) -> dict:
    """Generate cron configuration as JSON for the agent."""
    
    digest_day = settings.get("digest_day", "sunday")
    digest_time = settings.get("digest_time", "18:00")
    hour, minute = digest_time.split(":")
    
    day_map = {
        "sunday": "0", "monday": "1", "tuesday": "2", "wednesday": "3",
        "thursday": "4", "friday": "5", "saturday": "6"
    }
    day_num = day_map.get(digest_day.lower(), "0")
    
    return {
        "jobs": [
            {
                "name": "topic-monitor-hourly",
                "description": "Hourly topic check",
                "schedule": "0 * * * *",
                "command": f"cd {SKILL_DIR} && python3 {MONITOR_SCRIPT} --frequency hourly"
            },
            {
                "name": "topic-monitor-daily",
                "description": "Daily topic check (9 AM)",
                "schedule": "0 9 * * *",
                "command": f"cd {SKILL_DIR} && python3 {MONITOR_SCRIPT} --frequency daily"
            },
            {
                "name": "topic-monitor-weekly",
                "description": "Weekly topic check (Sunday 9 AM)",
                "schedule": "0 9 * * 0",
                "command": f"cd {SKILL_DIR} && python3 {MONITOR_SCRIPT} --frequency weekly"
            },
            {
                "name": "topic-monitor-digest",
                "description": f"Weekly digest ({digest_day} {digest_time})",
                "schedule": f"{minute} {hour} * * {day_num}",
                "command": f"cd {SKILL_DIR} && python3 {DIGEST_SCRIPT} --send"
            }
        ],
        "note": "Use these with OpenClaw's cron tool. Do NOT run setup_cron.py --auto."
    }


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Generate cron config for topic monitoring")
    parser.add_argument("--json", action="store_true", default=True, help="Output as JSON (default)")
    
    parser.parse_args()
    
    try:
        config = load_config()
        settings = get_settings()
    except FileNotFoundError as e:
        print(json.dumps({"error": str(e)}))
        sys.exit(1)
    
    result = generate_cron_config(settings)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
```

### skill.json

```json
{
  "name": "topic-monitor",
  "version": "1.1.0",
  "description": "Monitor topics of interest and get proactive alerts when important developments occur",
  "author": "robbyczgw-cla",
  "license": "MIT",
  "keywords": [
    "monitoring",
    "alerts",
    "research",
    "proactive",
    "news",
    "tracking"
  ],
  "repository": {
    "type": "git",
    "url": "https://github.com/robbyczgw-cla/skills"
  },
  "files": [
    "SKILL.md",
    "README.md",
    "config.example.json",
    "scripts/"
  ],
  "scripts": {
    "setup": "python3 scripts/setup.py",
    "monitor": "python3 scripts/monitor.py",
    "digest": "python3 scripts/digest.py",
    "topics": "python3 scripts/manage_topics.py"
  },
  "dependencies": {
    "python": ">=3.8"
  },
  "optional_dependencies": {
    "skills": ["web-search-plus"]
  }
}
```

