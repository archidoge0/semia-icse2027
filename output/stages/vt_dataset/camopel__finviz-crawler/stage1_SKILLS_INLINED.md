---
name: finviz-crawler
description: Continuous financial news crawler for finviz.com with SQLite storage, article extraction, and query tool. Use when monitoring financial markets, building news digests, or needing a local financial news database. Runs as a background daemon or systemd service.
metadata: {"openclaw":{"requires":{"bins":["python3"]}}}
---

# finviz-crawler

## Why This Skill?

📰 **Your own financial news database** — most finance skills just wrap an API for one-shot queries. This skill runs continuously, building a local archive of every headline and article from Finviz. Query your history anytime — no API limits, no missing data.

🆓 **No API key, no subscription** — scrapes finviz.com directly using Crawl4AI + RSS. Bloomberg, Reuters, Yahoo Finance, CNBC articles extracted automatically. Zero cost.

🤖 **Built for AI summarization** — the query tool outputs clean text/JSON optimized for LLM digests. Pair with an OpenClaw cron job for automated morning briefings, evening wrap-ups, or weekly investment summaries.

💾 **Auto-cleanup** — configurable expiry automatically deletes old articles from both the database and disk. Set `--expiry-days 30` to keep a month of history, or `0` to keep everything forever.

🔄 **Daemon architecture** — runs as a background service that starts/stops with OpenClaw. No manual intervention needed after setup. Works with systemd (Linux) and launchd (macOS).

## Install

```bash
python3 scripts/install.py
```

Works on **macOS, Linux, and Windows**. Installs Python packages (`crawl4ai`, `feedparser`), sets up Playwright browsers, creates data directories, and verifies everything.

### Manual install
```bash
pip install crawl4ai feedparser
crawl4ai-setup  # or: python -m playwright install chromium
```

## Usage

### Run the crawler
```bash
# Default: ~/workspace/finviz/, 7-day expiry
python3 scripts/finviz_crawler.py

# Custom paths and settings
python3 scripts/finviz_crawler.py --db /path/to/finviz.db --articles-dir /path/to/articles/

# Keep 30 days of articles
python3 scripts/finviz_crawler.py --expiry-days 30

# Never auto-delete (keep everything)
python3 scripts/finviz_crawler.py --expiry-days 0

# Custom crawl interval (default: 300s)
python3 scripts/finviz_crawler.py --sleep 600
```

### Query articles
```bash
# Last 24 hours of headlines
python3 scripts/finviz_query.py --hours 24

# Titles only (compact, good for LLM summarization)
python3 scripts/finviz_query.py --hours 12 --titles-only

# With full article content
python3 scripts/finviz_query.py --hours 12 --with-content

# List downloaded articles with content status
python3 scripts/finviz_query.py --list-articles --hours 24

# Database stats
python3 scripts/finviz_query.py --stats
```

### Manage tickers
```bash
# List all tracked tickers
python3 scripts/finviz_query.py --list-tickers

# Add single ticker (auto-generates keywords from symbol)
python3 scripts/finviz_query.py --add-ticker NVDA

# Add with custom keywords
python3 scripts/finviz_query.py --add-ticker "NVDA:nvidia,jensen huang"

# Add multiple tickers (batch)
python3 scripts/finviz_query.py --add-ticker NVDA TSLA AAPL
python3 scripts/finviz_query.py --add-ticker "NVDA:nvidia,jensen" "TSLA:tesla,elon musk"

# Remove tickers (batch)
python3 scripts/finviz_query.py --remove-ticker NVDA TSLA

# Custom DB path
python3 scripts/finviz_query.py --list-tickers --db /path/to/finviz.db
```

Tickers are stored in the `tickers` table inside `finviz.db` alongside articles. The crawler reads this table each cycle to know which ticker pages to scrape.

### Configuration

| Setting | CLI flag | Env var | Default |
|---------|----------|---------|---------|
| Database path | `--db` | — | `~/workspace/finviz/finviz.db` |
| Articles directory | `--articles-dir` | — | `~/workspace/finviz/articles/` |
| Crawl interval | `--sleep` | — | `300` (5 min) |
| Article expiry | `--expiry-days` | `FINVIZ_EXPIRY_DAYS` | `7` days |
| Timezone | — | `FINVIZ_TZ` or `TZ` | System default |

## 💬 Chat Commands (OpenClaw Agent)

When this skill is installed, the agent recognizes `/finviz` as a shortcut:

| Command | Action |
|---------|--------|
| `/finviz list` | Show tracked tickers |
| `/finviz add NVDA, TSLA` | Add tickers to track |
| `/finviz remove NVDA` | Remove a ticker |
| `/finviz stats` | Show article/ticker counts |
| `/finviz help` | Show available commands |

The agent runs these via the `finviz_query.py` CLI internally.

## 📱 PrivateApp Dashboard

A companion mobile dashboard is available in [PrivateApp](https://github.com/camopel/PrivateApp) — a personal PWA dashboard for your home server.

The **Finviz** app provides:
- Headlines browser with time-range filters (12h / 24h / Week)
- Ticker-specific news filtering
- LLM-powered summaries on demand

Install PrivateApp, and the Finviz dashboard is built-in — no extra setup needed.

## Architecture

**Crawler daemon** (`finviz_crawler.py`):
- Crawls finviz.com/news.ashx headlines every 5 minutes
- Fetches article content via Crawl4AI (Playwright) or RSS (paywalled sites)
- Bot/paywall detection rejects garbage content
- Per-domain rate limiting, user-agent rotation
- Deduplicates via SHA-256 title hash
- Auto-expires old articles (configurable)
- Clean shutdown on SIGTERM/SIGINT

**Query tool** (`finviz_query.py`):
- Read-only SQLite queries (no HTTP, stdlib only)
- Filter by time window, export titles or full content
- Designed for LLM summarization pipelines

## Run as a service (optional)

### systemd (Linux)
```ini
[Unit]
Description=Finviz News Crawler

[Service]
ExecStart=python3 /path/to/scripts/finviz_crawler.py --expiry-days 30
Restart=on-failure
RestartSec=30

[Install]
WantedBy=default.target
```

### launchd (macOS)
```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key><string>com.finviz.crawler</string>
    <key>ProgramArguments</key>
    <array>
        <string>python3</string>
        <string>/path/to/scripts/finviz_crawler.py</string>
        <string>--expiry-days</string>
        <string>30</string>
    </array>
    <key>RunAtLoad</key><true/>
    <key>KeepAlive</key><true/>
</dict>
</plist>
```

## Data layout
```
~/workspace/finviz/
├── finviz.db          # SQLite: articles + tickers (single DB)
├── articles/          # Full article content as .md files
│   ├── market/        # General market headlines
│   ├── nvda/          # Per-ticker articles
│   └── tsla/
└── summaries/         # LLM summary cache (.json)
```

## Cron integration

Pair with an OpenClaw cron job for automated digests:
```
Schedule: 0 6 * * * (6 AM daily)
Task: Query last 24h → LLM summarize → deliver to Matrix/Telegram/Discord
```

## [Additional Markdown]

### README.md

# finviz-crawler

A continuous financial news crawler that scrapes headlines and articles from [Finviz](https://finviz.com), stores them in SQLite, and provides a query interface.

Powers the **📰 Market News** app in [PrivateApp](https://github.com/camopel/PrivateApp).

## Install

```bash
python3 scripts/install.py
```

This will:
- Install Python dependencies (`crawl4ai`, `feedparser`)
- Create data directory at `~/workspace/finviz/`
- Set up a SQLite database with default tickers
- Create a background service (systemd on Linux, launchd on macOS)

## Usage

### Run the crawler

```bash
# Crawl once
python3 scripts/finviz_crawler.py

# Crawl and delete articles older than 30 days
python3 scripts/finviz_crawler.py --expiry-days 30
```

### Query articles

```bash
# List tickers being tracked
python3 scripts/finviz_query.py --list-tickers

# Recent headlines (last 24h)
python3 scripts/finviz_query.py --hours 24 --titles-only

# Add/remove tickers
python3 scripts/finviz_query.py --add-ticker NVDA:nvidia,jensen
python3 scripts/finviz_query.py --remove-ticker MSFT

# Output JSON
python3 scripts/finviz_query.py --hours 48 --format json
```

## Default Tickers

The installer seeds these tickers by default:

| Symbol | Keywords |
|--------|----------|
| QQQ | qqq, nasdaq |
| AMZN | amazon, amzn, aws |
| GOOGL | google, googl, alphabet |
| TSLA | tesla, tsla, elon musk |
| META | meta, facebook, zuckerberg |
| NVDA | nvidia, nvda, jensen |

Add your own with `--add-ticker SYMBOL:keyword1,keyword2`.

## Data

Articles are stored in `~/workspace/finviz/`:
- `finviz.db` — SQLite database (articles, tickers, settings)
- `articles/` — Full article text as Markdown files
- `finviz_settings.db` — Ticker and keyword configuration

## Background Service

The installer creates a service that runs the crawler continuously (restarts on failure):

```bash
# Linux
systemctl --user status finviz-crawler
systemctl --user start finviz-crawler
journalctl --user -u finviz-crawler -f

# macOS
launchctl list | grep finviz
```

## Requirements

- Python 3.10+
- ~512MB RAM, ~1GB disk per 10K articles
- macOS or Linux

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "camopel",
  "slug": "finviz-crawler",
  "displayName": "finviz-crawler",
  "latest": {
    "version": "3.0.0",
    "publishedAt": 1771798145349,
    "commit": "https://github.com/openclaw/skills/commit/8d09bc359690104e888348a177a0f1fb18cfa648"
  },
  "history": []
}
```

### scripts/finviz_crawler.py

```python
#!/usr/bin/env python3
"""
finviz-crawler v3.2 — Crawl4AI + RSS hybrid financial news crawler.

Architecture:
  - SQLite stores METADATA ONLY
  - Title stored LOWERCASE in DB (dedup key via sha256 hash)
  - publish_at = system local time in ISO 8601 (configurable via FINVIZ_TZ or TZ env)
  - article_path NULL until written to disk; real filename after crawl
  - Full article content stored as .md files on disk (underscore_joined filenames)
  - Crawl4AI with Playwright for crawlable sites (Reuters, Yahoo, BBC, etc.)
  - RSS feeds for paywalled sites (Bloomberg, MarketWatch) — summaries only
  - Bot/paywall detection rejects garbage content
  - Per-domain rate limiting, user-agent rotation, robots.txt respected
  - Clean shutdown on SIGTERM/SIGINT

Usage:
    python3 finviz_crawler.py [--db PATH] [--articles-dir PATH] [--sleep SECONDS]
"""
import argparse
import asyncio
import hashlib
import logging
import os
import re
import signal
import sqlite3
import time
import unicodedata
from datetime import datetime, timedelta
from pathlib import Path
from urllib.parse import urlparse
from zoneinfo import ZoneInfo

import feedparser
from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig

def _detect_local_tz() -> ZoneInfo:
    """Detect local timezone from env or system. Fallback to UTC."""
    for env_key in ("FINVIZ_TZ", "TZ"):
        tz_name = os.environ.get(env_key)
        if tz_name:
            try:
                return ZoneInfo(tz_name)
            except Exception:
                pass
    try:
        with open("/etc/timezone") as f:
            return ZoneInfo(f.read().strip())
    except Exception:
        pass
    return ZoneInfo("UTC")

LOCAL_TZ = _detect_local_tz()

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------
FINVIZ_NEWS_URL = "https://finviz.com/news.ashx"
FINVIZ_QUOTE_URL = "https://finviz.com/quote.ashx?t={ticker}&p=d"
DEFAULT_DB = os.path.expanduser("~/Downloads/Finviz/finviz.db")
DEFAULT_ARTICLES_DIR = os.path.expanduser("~/Downloads/Finviz/articles")
DEFAULT_SLEEP = 300
DOMAIN_DELAY = 3.0
BATCH_SIZE = 50
MAX_RETRIES = 3
EXPIRY_DAYS = int(os.environ.get("FINVIZ_EXPIRY_DAYS", "7"))  # overwritten by CLI --expiry-days

# Tickers to scrape news for (loaded from DB or env)
DEFAULT_TICKERS = ["QQQ", "AMZN", "GOOGL", "TSLA", "META", "NVDA"]


def _load_tickers() -> list[str]:
    """Load tickers from DB tickers table, plus defaults as fallback."""
    db_path = os.path.expanduser("~/Downloads/Finviz/finviz.db")
    if os.path.exists(db_path):
        try:
            conn = sqlite3.connect(db_path)
            rows = conn.execute("SELECT symbol FROM tickers").fetchall()
            conn.close()
            if rows:
                tickers = [r[0] for r in rows]
                # Add any extras from env
                env_tickers = os.environ.get("FINVIZ_TICKERS", "")
                if env_tickers:
                    for t in env_tickers.split(","):
                        t = t.strip().upper()
                        if t and t not in tickers:
                            tickers.append(t)
                return tickers
        except Exception:
            pass
    # Fallback to defaults + env
    tickers = list(DEFAULT_TICKERS)
    env_tickers = os.environ.get("FINVIZ_TICKERS", "")
    if env_tickers:
        for t in env_tickers.split(","):
            t = t.strip().upper()
            if t and t not in tickers:
                tickers.append(t)
    return tickers

AD_DOMAINS = {
    "adclick.g.doubleclick.net", "googleads.g.doubleclick.net",
    "ad.doubleclick.net", "pagead2.googlesyndication.com",
    "ads.google.com", "adsrvr.org",
}

# Domains that block crawlers — use RSS instead
RSS_FEEDS = {
    "bloomberg.com": [
        "https://feeds.bloomberg.com/markets/news.rss",
        "https://feeds.bloomberg.com/technology/news.rss",
    ],
    "marketwatch.com": [
        "https://feeds.marketwatch.com/marketwatch/topstories",
        "https://feeds.marketwatch.com/marketwatch/marketpulse",
    ],
}
RSS_DOMAINS = set(RSS_FEEDS.keys())

# Bot-blocked / paywall / captcha patterns
BOT_BLOCK_PATTERNS = [
    r"we.ve detected unusual activity",
    r"please click the box below",
    r"are you a robot",
    r"captcha",
    r"access denied",
    r"enable javascript.*cookies",
    r"subscribe to continue reading",
    r"create a free account to continue",
    r"this content is for subscribers",
]
BOT_BLOCK_RE = re.compile("|".join(BOT_BLOCK_PATTERNS), re.IGNORECASE)

USER_AGENTS = [
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64; rv:134.0) Gecko/20100101 Firefox/134.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:134.0) Gecko/20100101 Firefox/134.0",
]

log = logging.getLogger("finviz-crawler")

# ---------------------------------------------------------------------------
# Shutdown
# ---------------------------------------------------------------------------
shutdown_event = asyncio.Event()


def _handle_signal(signum, _frame):
    log.info("Received %s — requesting clean shutdown", signal.Signals(signum).name)
    shutdown_event.set()


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def extract_domain(url: str) -> str:
    try:
        d = re.sub(r"^www\.", "", urlparse(url).netloc.lower())
        return d if d else "unknown"
    except Exception:
        return "unknown"


def sanitize_filename(title: str, max_len: int = 120) -> str:
    """Turn a title into a human-readable underscore_joined filename."""
    s = unicodedata.normalize("NFKD", title)
    s = s.encode("ascii", "ignore").decode("ascii").lower()
    s = re.sub(r"[^\w\s]", "", s)
    s = re.sub(r"\s+", "_", s).strip("_")
    if len(s) > max_len:
        s = s[:max_len].rsplit("_", 1)[0]
    return s or "untitled"


def title_hash(title: str) -> str:
    """sha256 hash of normalized lowercase title for dedup."""
    normalized = re.sub(r"\s+", " ", title.strip().lower())
    return hashlib.sha256(normalized.encode()).hexdigest()[:16]


def now_seattle() -> str:
    """Current time in America/Los_Angeles as ISO 8601."""
    return datetime.now(LOCAL_TZ).isoformat()


def is_bot_blocked(content: str) -> bool:
    """Reject bot-detection / paywall / captcha content."""
    if not content:
        return True
    if len(content) < 2000 and BOT_BLOCK_RE.search(content):
        return True
    if len(content) < 200:
        return True
    return False


def clean_html(html_str: str) -> str:
    """Strip HTML tags from RSS summary content."""
    text = re.sub(r"<[^>]+>", " ", html_str)
    text = re.sub(r"&\w+;", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


# ---------------------------------------------------------------------------
# Database
# ---------------------------------------------------------------------------
def init_db(db_path: str) -> sqlite3.Connection:
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA busy_timeout=5000")

    conn.execute("""
        CREATE TABLE IF NOT EXISTS articles (
            id           INTEGER PRIMARY KEY AUTOINCREMENT,
            title_hash   TEXT    UNIQUE NOT NULL,
            title        TEXT    NOT NULL,
            url          TEXT    NOT NULL,
            domain       TEXT    NOT NULL DEFAULT 'unknown',
            source       TEXT    NOT NULL DEFAULT 'unknown',
            publish_at   TEXT    NOT NULL,
            article_path TEXT,
            fetched_at   TEXT    NOT NULL,
            crawled_at   TEXT    NOT NULL DEFAULT '',
            status       TEXT    NOT NULL DEFAULT 'pending',
            retry_count  INTEGER NOT NULL DEFAULT 0
        )
    """)

    conn.execute("CREATE INDEX IF NOT EXISTS idx_title_hash ON articles(title_hash)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_status ON articles(status)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_fetched ON articles(fetched_at)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_publish ON articles(publish_at)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_domain ON articles(domain)")

    # Add ticker column if missing (for ticker-specific news)
    try:
        conn.execute("SELECT ticker FROM articles LIMIT 1")
    except sqlite3.OperationalError:
        conn.execute("ALTER TABLE articles ADD COLUMN ticker TEXT DEFAULT NULL")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_ticker ON articles(ticker)")
        conn.commit()
    conn.commit()
    return conn


def title_exists(conn: sqlite3.Connection, title: str) -> bool:
    return conn.execute(
        "SELECT 1 FROM articles WHERE title_hash = ?", (title_hash(title),)
    ).fetchone() is not None


def insert_headline(conn: sqlite3.Connection, item: dict, ticker: str | None = None):
    ts = now_seattle()
    domain = item.get("domain") or extract_domain(item["url"])
    source = item.get("source") or domain
    title_lower = item["title"].strip().lower()

    conn.execute(
        """INSERT OR IGNORE INTO articles
           (title_hash, title, url, domain, source, publish_at, fetched_at,
            status, retry_count, crawled_at, ticker)
           VALUES (?, ?, ?, ?, ?, ?, ?, 'pending', 0, '', ?)""",
        (
            title_hash(item["title"]),
            title_lower,
            item["url"],
            domain,
            source,
            ts,
            ts,
            ticker,
        ),
    )


def insert_rss_article(conn: sqlite3.Connection, title: str, url: str,
                        domain: str, summary: str, articles_dir: str,
                        ticker: str | None = None) -> bool:
    """Insert an RSS article directly as done (with summary content on disk).
    Returns True if new article was inserted."""
    if title_exists(conn, title):
        return False

    ts = now_seattle()
    title_lower = title.strip().lower()
    thash = title_hash(title)

    # Save summary to disk
    filename = save_article(articles_dir, title_lower, url, domain, ts,
                            f"*[RSS summary — full article behind paywall]*\n\n{summary}",
                            ticker=ticker)

    conn.execute(
        """INSERT OR IGNORE INTO articles
           (title_hash, title, url, domain, source, publish_at, fetched_at,
            status, retry_count, crawled_at, article_path, ticker)
           VALUES (?, ?, ?, ?, ?, ?, ?, 'done', 0, ?, ?, ?)""",
        (thash, title_lower, url, domain, domain, ts, ts, ts, filename, ticker),
    )
    return True


def get_pending(conn: sqlite3.Connection, limit: int = BATCH_SIZE) -> list[dict]:
    rows = conn.execute(
        """SELECT title_hash, title, url, domain, retry_count, fetched_at, publish_at, ticker
           FROM articles
           WHERE status = 'pending' AND retry_count < ?
           ORDER BY CASE WHEN ticker IS NOT NULL THEN 0 ELSE 1 END,
                    fetched_at ASC
           LIMIT ?""",
        (MAX_RETRIES, limit),
    ).fetchall()
    return [
        {"title_hash": r[0], "title": r[1], "url": r[2], "domain": r[3],
         "retry_count": r[4], "fetched_at": r[5], "publish_at": r[6], "ticker": r[7]}
        for r in rows
    ]


def mark_done(conn: sqlite3.Connection, thash: str, article_path: str):
    conn.execute(
        "UPDATE articles SET status='done', crawled_at=?, article_path=? WHERE title_hash=?",
        (now_seattle(), article_path, thash),
    )
    conn.commit()


def mark_retry(conn: sqlite3.Connection, thash: str):
    conn.execute(
        """UPDATE articles SET retry_count = retry_count + 1,
           status = CASE WHEN retry_count >= ? THEN 'failed' ELSE 'pending' END
           WHERE title_hash = ?""",
        (MAX_RETRIES - 1, thash),
    )
    conn.commit()


def db_stats(conn: sqlite3.Connection) -> dict:
    r = {}
    for status in ("done", "pending", "failed"):
        r[status] = conn.execute(
            "SELECT COUNT(*) FROM articles WHERE status=?", (status,)
        ).fetchone()[0]
    r["total"] = sum(r.values())
    return r


def expire_old_articles(conn: sqlite3.Connection, articles_dir: str,
                        days: int = EXPIRY_DAYS) -> dict:
    """Delete DB rows and .md files older than `days` days. Returns counts."""
    cutoff = (datetime.now(LOCAL_TZ) - timedelta(days=days)).isoformat()
    stats = {"db_deleted": 0, "files_deleted": 0, "file_errors": 0}

    # Get article_path for files to delete
    rows = conn.execute(
        "SELECT article_path FROM articles WHERE publish_at < ? AND article_path IS NOT NULL",
        (cutoff,),
    ).fetchall()

    for (filename,) in rows:
        filepath = os.path.join(articles_dir, filename)
        try:
            if os.path.exists(filepath):
                os.remove(filepath)
                stats["files_deleted"] += 1
                # Clean empty subfolder
                parent = os.path.dirname(filepath)
                if parent != articles_dir and os.path.isdir(parent) and not os.listdir(parent):
                    os.rmdir(parent)
        except Exception as e:
            stats["file_errors"] += 1
            log.warning("  Expiry: failed to delete %s: %s", filename, e)

    # Delete all old rows (including those without article_path)
    cursor = conn.execute("DELETE FROM articles WHERE publish_at < ?", (cutoff,))
    stats["db_deleted"] = cursor.rowcount
    conn.commit()

    return stats


# ---------------------------------------------------------------------------
# Article file storage
# ---------------------------------------------------------------------------
def save_article(articles_dir: str, title: str, url: str, domain: str,
                 publish_at: str, content: str, ticker: str | None = None) -> str:
    """Save article as .md file in ticker subfolder. Returns relative path (ticker/filename)."""
    subfolder = (ticker or "market").lower()
    target_dir = os.path.join(articles_dir, subfolder)
    Path(target_dir).mkdir(parents=True, exist_ok=True)

    filename = sanitize_filename(title) + ".md"
    filepath = os.path.join(target_dir, filename)

    if os.path.exists(filepath):
        with open(filepath, "r", errors="replace") as f:
            first_line = f.readline()
        if title.lower() not in first_line.lower():
            filename = f"{sanitize_filename(title)}_{title_hash(title)[:8]}.md"
            filepath = os.path.join(target_dir, filename)

    with open(filepath, "w") as f:
        f.write(f"# {title}\n\n")
        f.write(f"- **URL:** {url}\n")
        f.write(f"- **Source:** {domain}\n")
        f.write(f"- **Published:** {publish_at}\n")
        f.write(f"- **Crawled:** {now_seattle()}\n\n")
        f.write("---\n\n")
        f.write(content)

    return f"{subfolder}/{filename}"


# ---------------------------------------------------------------------------
# RSS feed fetcher — for paywalled domains
# ---------------------------------------------------------------------------
def fetch_rss_articles(conn: sqlite3.Connection, articles_dir: str) -> dict:
    """Fetch RSS feeds for paywalled domains. Insert new articles directly as done."""
    stats = {"new": 0, "skipped": 0, "errors": 0}

    for domain, feeds in RSS_FEEDS.items():
        for feed_url in feeds:
            try:
                d = feedparser.parse(feed_url)
                if not d.entries:
                    log.warning("  RSS empty: %s", feed_url)
                    continue

                for entry in d.entries:
                    title = entry.get("title", "").strip()
                    url = entry.get("link", "")
                    summary = clean_html(entry.get("summary", ""))

                    if not title or len(title) < 10 or not summary:
                        continue

                    if insert_rss_article(conn, title, url, domain, summary, articles_dir):
                        stats["new"] += 1
                        log.info("  📡 RSS [%s]: \"%s\"", domain, title[:70])
                    else:
                        stats["skipped"] += 1

            except Exception as e:
                stats["errors"] += 1
                log.error("  RSS error (%s): %s", feed_url, str(e)[:100])

    conn.commit()
    return stats


# ---------------------------------------------------------------------------
# Finviz headline parsing
# ---------------------------------------------------------------------------
def parse_finviz_headlines(html: str) -> list[dict]:
    items = []
    seen_titles = set()

    pattern = re.compile(
        r'(\d{1,2}:\d{2}(?:AM|PM)).*?'
        r'<a[^>]+href="([^"]+)"[^>]*class="[^"]*nn-tab-link[^"]*"[^>]*>\s*(.+?)\s*</a>',
        re.DOTALL | re.IGNORECASE,
    )
    for m in pattern.finditer(html):
        time_str, url, raw_title = m.group(1), m.group(2), m.group(3)
        title = re.sub(r"<[^>]+>", "", raw_title).strip()
        domain = extract_domain(url)
        norm = title.lower().strip()
        if not title or len(title) < 10 or norm in seen_titles or domain in AD_DOMAINS:
            continue
        seen_titles.add(norm)
        items.append({"time": time_str, "title": title, "url": url,
                       "source": domain, "domain": domain})

    # Fallback pattern
    if not items:
        pattern2 = re.compile(
            r'(\d{1,2}:\d{2}(?:AM|PM)).*?'
            r'<a[^>]+href="(https?://[^"]+)"[^>]*>\s*(.+?)\s*</a>',
            re.DOTALL | re.IGNORECASE,
        )
        for m in pattern2.finditer(html):
            time_str, url, raw_title = m.group(1), m.group(2), m.group(3)
            title = re.sub(r"<[^>]+>", "", raw_title).strip()
            domain = extract_domain(url)
            norm = title.lower().strip()
            if (not title or len(title) < 10 or norm in seen_titles
                    or "finviz.com" in url or domain in AD_DOMAINS):
                continue
            seen_titles.add(norm)
            items.append({"time": time_str, "title": title, "url": url,
                           "source": domain, "domain": domain})

    return items


# ---------------------------------------------------------------------------
# Ticker-specific headline parsing (from finviz.com/quote.ashx?t=TICKER)
# ---------------------------------------------------------------------------
def parse_ticker_headlines(html: str) -> list[dict]:
    """Parse news headlines from a finviz ticker quote page (news-table)."""
    items = []
    seen_titles = set()

    # Pattern matches the news-table structure:
    # <td>Feb-21-26 10:28PM</td> or <td>06:01PM</td>
    # <a class="tab-link-news" href="...">title</a>
    pattern = re.compile(
        r'<td[^>]*>\s*((?:[A-Z][a-z]{2}-\d{2}-\d{2}\s+)?\d{1,2}:\d{2}(?:AM|PM))\s*</td>'
        r'.*?<a\s+class="tab-link-news"\s+href="([^"]+)"[^>]*>([^<]+)</a>',
        re.DOTALL | re.IGNORECASE,
    )
    for m in pattern.finditer(html):
        time_str, url, title = m.group(1).strip(), m.group(2), m.group(3).strip()
        domain = extract_domain(url)
        norm = title.lower().strip()
        if not title or len(title) < 10 or norm in seen_titles or domain in AD_DOMAINS:
            continue
        seen_titles.add(norm)
        items.append({"time": time_str, "title": title, "url": url,
                       "source": domain, "domain": domain})

    return items


async def crawl_ticker_headlines(crawler: AsyncWebCrawler, ticker: str,
                                  conn: sqlite3.Connection, ua_idx: int) -> int:
    """Scrape news headlines for a specific ticker from finviz quote page."""
    url = FINVIZ_QUOTE_URL.format(ticker=ticker)
    ua = USER_AGENTS[ua_idx % len(USER_AGENTS)]
    config = CrawlerRunConfig(
        page_timeout=30000,
        wait_until="domcontentloaded",
        delay_before_return_html=2,
        user_agent=ua,
        exclude_all_images=True,
        verbose=False,
    )
    try:
        result = await crawler.arun(url=url, config=config)
        if not result.success or not result.html:
            log.warning("Ticker %s fetch failed: %s", ticker, result.error_message or "unknown")
            return 0

        headlines = parse_ticker_headlines(result.html)
        new_count = 0
        for item in headlines:
            if not title_exists(conn, item["title"]):
                insert_headline(conn, item, ticker=ticker)
                new_count += 1
                log.info("  NEW [%s]: \"%s\" (%s)", ticker, item["title"][:70], item["source"])
        conn.commit()
        log.info("Ticker %s: %d new / %d total headlines", ticker, new_count, len(headlines))
        return new_count
    except Exception as e:
        log.error("Ticker %s error: %s", ticker, str(e)[:100])
        return 0


# ---------------------------------------------------------------------------
# Crawl4AI article fetcher — skips RSS domains
# ---------------------------------------------------------------------------
async def crawl_articles(crawler: AsyncWebCrawler, articles: list[dict],
                         conn: sqlite3.Connection, articles_dir: str,
                         ua_idx: int) -> dict:
    stats = {"crawled": 0, "failed": 0, "skipped_rss": 0}
    if not articles:
        return stats

    # Interleave across domains for politeness
    by_domain: dict[str, list[dict]] = {}
    for a in articles:
        by_domain.setdefault(a["domain"], []).append(a)
    interleaved: list[dict] = []
    domain_lists = list(by_domain.values())
    max_len = max(len(v) for v in domain_lists) if domain_lists else 0
    for i in range(max_len):
        for dl in domain_lists:
            if i < len(dl):
                interleaved.append(dl[i])

    for idx, article in enumerate(interleaved):
        if shutdown_event.is_set():
            log.info("Shutdown requested — stopping article crawl")
            break

        url = article["url"]
        title = article["title"]
        domain = article["domain"]
        retries = article["retry_count"]
        publish = article["publish_at"]
        thash = article["title_hash"]
        ticker = article.get("ticker")

        # Skip RSS domains — they're handled by fetch_rss_articles
        if domain in RSS_DOMAINS:
            # Mark as failed so they don't stay pending forever
            # (RSS may or may not have this specific article)
            mark_retry(conn, thash)
            stats["skipped_rss"] += 1
            continue

        ua = USER_AGENTS[(ua_idx + idx) % len(USER_AGENTS)]

        log.info("[%d/%d] Crawling: \"%s\"", idx + 1, len(interleaved), title[:80])
        log.info("  URL: %s", url[:120])
        log.info("  Domain: %s | Retry: %d/%d | Published: %s",
                 domain, retries, MAX_RETRIES, publish[:19])

        try:
            config = CrawlerRunConfig(
                only_text=True,
                check_robots_txt=True,
                page_timeout=20000,
                wait_until="domcontentloaded",
                user_agent=ua,
                exclude_all_images=True,
                exclude_external_links=True,
                remove_overlay_elements=True,
                verbose=False,
            )
            t0 = time.monotonic()
            result = await crawler.arun(url=url, config=config)
            elapsed = time.monotonic() - t0

            content = None
            if result.success and result.markdown:
                md = result.markdown
                content = md.raw_markdown if hasattr(md, "raw_markdown") else str(md)
            elif result.success and result.html:
                text = re.sub(r"<script[^>]*>.*?</script>", "", result.html,
                              flags=re.DOTALL | re.IGNORECASE)
                text = re.sub(r"<style[^>]*>.*?</style>", "", text,
                              flags=re.DOTALL | re.IGNORECASE)
                text = re.sub(r"<[^>]+>", " ", text)
                text = re.sub(r"\s+", " ", text).strip()
                if len(text) > 200:
                    content = text

            if content and not is_bot_blocked(content) and len(content) > 200:
                filename = save_article(articles_dir, title, url, domain, publish, content, ticker=ticker)
                mark_done(conn, thash, filename)
                stats["crawled"] += 1
                log.info("  ✓ Done in %.1fs — %d chars → %s", elapsed, len(content), filename)
            else:
                mark_retry(conn, thash)
                stats["failed"] += 1
                reason = "bot-blocked" if (content and is_bot_blocked(content)) else "no content"
                log.warning("  ✗ Failed in %.1fs — %s (%d chars)", elapsed, reason,
                            len(content) if content else 0)

        except Exception as e:
            mark_retry(conn, thash)
            stats["failed"] += 1
            log.error("  ✗ Exception: %s", str(e)[:150])

        # Per-domain rate limit
        await interruptible_sleep(DOMAIN_DELAY)

    return stats


# ---------------------------------------------------------------------------
# Async helpers
# ---------------------------------------------------------------------------
async def interruptible_sleep(seconds: float):
    try:
        await asyncio.wait_for(shutdown_event.wait(), timeout=seconds)
    except asyncio.TimeoutError:
        pass


async def crawl_headlines(crawler: AsyncWebCrawler, ua_idx: int) -> list[dict]:
    ua = USER_AGENTS[ua_idx % len(USER_AGENTS)]
    config = CrawlerRunConfig(
        page_timeout=30000,
        wait_until="domcontentloaded",
        delay_before_return_html=2,
        user_agent=ua,
        exclude_all_images=True,
        verbose=False,
    )
    result = await crawler.arun(url=FINVIZ_NEWS_URL, config=config)
    if result.success and result.html:
        return parse_finviz_headlines(result.html)
    log.warning("Headline fetch failed: %s", result.error_message or "unknown")
    return []


# ---------------------------------------------------------------------------
# Main loop
# ---------------------------------------------------------------------------
async def run_daemon(args):
    conn = init_db(args.db)
    articles_dir = args.articles_dir
    Path(articles_dir).mkdir(parents=True, exist_ok=True)
    ua_idx = 0
    cycle = 0

    browser_config = BrowserConfig(
        headless=True,
        browser_type="chromium",
        text_mode=True,
        light_mode=True,
        verbose=False,
        extra_args=["--disable-gpu", "--no-sandbox", "--disable-dev-shm-usage"],
    )

    log.info("Starting Crawl4AI browser...")
    async with AsyncWebCrawler(config=browser_config) as crawler:
        log.info("Browser ready. Entering main loop.")

        while not shutdown_event.is_set():
            cycle += 1
            t0 = time.monotonic()
            log.info("=== Cycle %d ===", cycle)

            # 1. Fetch finviz headlines
            try:
                headlines = await crawl_headlines(crawler, ua_idx)
                ua_idx += 1
                log.info("Parsed %d finviz headlines", len(headlines))
            except Exception as e:
                log.error("Headline fetch error: %s", e)
                headlines = []

            if shutdown_event.is_set():
                break

            # 2. Insert new headlines
            new_count = 0
            for item in headlines:
                if not title_exists(conn, item["title"]):
                    insert_headline(conn, item)
                    new_count += 1
                    log.info("  NEW: [%s] \"%s\" (%s)",
                             item["time"], item["title"][:70], item["source"])
            conn.commit()
            log.info("New finviz: %d / %d total", new_count, len(headlines))

            if shutdown_event.is_set():
                break

            # 3. Fetch RSS feeds (Bloomberg, MarketWatch)
            log.info("Fetching RSS feeds...")
            rss_stats = fetch_rss_articles(conn, articles_dir)
            log.info("RSS: new=%d skipped=%d errors=%d",
                     rss_stats["new"], rss_stats["skipped"], rss_stats["errors"])

            if shutdown_event.is_set():
                break

            # 3b. Crawl ticker-specific headlines
            tickers = _load_tickers()
            if tickers:
                log.info("Scraping ticker news for: %s", ", ".join(tickers))
                for ticker in tickers:
                    if shutdown_event.is_set():
                        break
                    await crawl_ticker_headlines(crawler, ticker, conn, ua_idx)
                    ua_idx += 1
                    await interruptible_sleep(2)  # Be polite between ticker pages

            if shutdown_event.is_set():
                break

            # 4. Crawl pending articles (non-RSS domains only)
            pending = get_pending(conn, limit=BATCH_SIZE)
            stats_before = db_stats(conn)
            log.info("Pending: %d (batch: %d) | DB: %s",
                     stats_before["pending"], len(pending), stats_before)

            if pending and not shutdown_event.is_set():
                cstats = await crawl_articles(
                    crawler, pending, conn, articles_dir, ua_idx
                )
                ua_idx += cstats["crawled"] + cstats["failed"]
                log.info("Crawl: done=%d failed=%d skipped_rss=%d",
                         cstats["crawled"], cstats["failed"], cstats["skipped_rss"])

            # 5. Expire old articles (configurable, 0=disabled)
            _expiry = getattr(args, 'expiry_days', EXPIRY_DAYS)
            if _expiry > 0:
                exp = expire_old_articles(conn, articles_dir, days=_expiry)
                if exp["db_deleted"]:
                    log.info("Expiry: %d rows deleted, %d files removed (>%dd old)",
                             exp["db_deleted"], exp["files_deleted"], _expiry)

            elapsed = time.monotonic() - t0
            final = db_stats(conn)
            article_count = len(list(Path(articles_dir).rglob("*.md")))
            log.info("Cycle %d done in %.1fs | DB: %s | Articles on disk: %d",
                     cycle, elapsed, final, article_count)

            # 6. Sleep
            if not shutdown_event.is_set():
                log.info("Sleeping %ds...", args.sleep)
                await interruptible_sleep(args.sleep)

    conn.close()
    log.info("finviz-crawler exiting cleanly")


def main():
    parser = argparse.ArgumentParser(description="Finviz crawler v3.2 (Crawl4AI + RSS)")
    parser.add_argument("--db", default=DEFAULT_DB, help="SQLite database path")
    parser.add_argument("--articles-dir", default=DEFAULT_ARTICLES_DIR, help="Directory for .md article files")
    parser.add_argument("--sleep", type=int, default=DEFAULT_SLEEP, help="Seconds between crawl cycles (default: 300)")
    parser.add_argument("--expiry-days", type=int, default=EXPIRY_DAYS, help="Auto-delete articles older than N days (default: 7, 0=never)")
    parser.add_argument("--verbose", "-v", action="store_true")
    args = parser.parse_args()

    # Override module-level expiry from CLI
    global EXPIRY_DAYS
    EXPIRY_DAYS = args.expiry_days

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    signal.signal(signal.SIGTERM, _handle_signal)
    signal.signal(signal.SIGINT, _handle_signal)

    log.info("finviz-crawler v3.2 starting (db=%s, articles=%s, sleep=%ds)",
             args.db, args.articles_dir, args.sleep)

    asyncio.run(run_daemon(args))


if __name__ == "__main__":
    main()
```

### scripts/finviz_query.py

```python
#!/usr/bin/env python3
"""
finviz-query — Read from the crawler's SQLite DB + article files for summarization.
Used by cron jobs. SQLite has metadata, article content is on disk as .md files.

Usage:
    python3 finviz_query.py --hours 12              # last 12h by publish_at
    python3 finviz_query.py --hours 168             # last 7 days
    python3 finviz_query.py --hours 12 --titles-only # compact headline list
    python3 finviz_query.py --stats                  # DB + disk stats
    python3 finviz_query.py --list-tickers           # show tracked tickers
    python3 finviz_query.py --add-ticker NVDA        # add ticker(s) to track
    python3 finviz_query.py --add-ticker "NVDA:nvidia,jensen" "TSLA:tesla,elon"
    python3 finviz_query.py --remove-ticker NVDA TSLA  # remove ticker(s)
    python3 finviz_query.py --list-articles --hours 24  # list downloaded articles
"""
import argparse
import json
import os
import sqlite3
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

DEFAULT_DB = os.path.expanduser("~/Downloads/Finviz/finviz.db")
DEFAULT_ARTICLES_DIR = os.path.expanduser("~/Downloads/Finviz/articles")


def get_conn(db_path: str) -> sqlite3.Connection:
    if not os.path.exists(db_path):
        print(json.dumps({"error": f"Database not found: {db_path}"}))
        sys.exit(1)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("""CREATE TABLE IF NOT EXISTS tickers (
        symbol TEXT PRIMARY KEY,
        keywords TEXT NOT NULL DEFAULT '[]',
        added_at TEXT NOT NULL
    )""")
    conn.commit()
    return conn


def list_tickers(db: str) -> None:
    conn = get_conn(db)
    rows = conn.execute("SELECT symbol, keywords, added_at FROM tickers ORDER BY symbol").fetchall()
    conn.close()
    if not rows:
        print("No tickers tracked. Add with: --add-ticker NVDA")
        return
    print(f"{'Symbol':<10} {'Keywords':<40} {'Added'}")
    print("-" * 70)
    for r in rows:
        kw = ", ".join(json.loads(r["keywords"]))
        added = r["added_at"][:10]
        print(f"{r['symbol']:<10} {kw:<40} {added}")
    print(f"\n{len(rows)} ticker(s) tracked")


def add_tickers(db: str, specs: list[str]) -> None:
    conn = get_conn(db)
    now = datetime.now(timezone.utc).isoformat()
    added = []
    for spec in specs:
        # Format: "NVDA" or "NVDA:nvidia,jensen huang"
        if ":" in spec:
            sym, kw_str = spec.split(":", 1)
            keywords = [k.strip() for k in kw_str.split(",") if k.strip()]
        else:
            sym = spec.strip()
            keywords = [sym.lower()]
        sym = sym.strip().upper()
        if not sym:
            continue
        conn.execute(
            "INSERT OR REPLACE INTO tickers (symbol, keywords, added_at) VALUES (?, ?, ?)",
            (sym, json.dumps(keywords), now),
        )
        added.append(sym)
    conn.commit()
    conn.close()
    if added:
        print(f"Added: {', '.join(added)}")
    else:
        print("Nothing to add")


def remove_tickers(db: str, symbols: list[str], articles_db: str = DEFAULT_DB, articles_dir: str = DEFAULT_ARTICLES_DIR) -> None:
    conn = get_conn(db)
    removed = []
    for sym in symbols:
        sym = sym.strip().upper()
        cur = conn.execute("DELETE FROM tickers WHERE symbol = ?", (sym,))
        if cur.rowcount:
            removed.append(sym)
    conn.commit()
    conn.close()

    if not removed:
        print("No matching tickers found")
        return

    # Delete articles from finviz DB and disk
    if os.path.exists(articles_db):
        fconn = sqlite3.connect(articles_db)
        fconn.row_factory = sqlite3.Row
        for sym in removed:
            # Delete files from disk (subfolder)
            subfolder = os.path.join(articles_dir, sym.lower())
            file_count = 0
            if os.path.isdir(subfolder):
                import shutil
                file_count = len([f for f in os.listdir(subfolder) if f.endswith(".md")])
                shutil.rmtree(subfolder)

            # Also delete any old flat-path files referenced in DB
            rows = fconn.execute(
                "SELECT article_path FROM articles WHERE ticker = ? AND article_path IS NOT NULL",
                (sym,),
            ).fetchall()
            for r in rows:
                fp = os.path.join(articles_dir, r["article_path"])
                if os.path.exists(fp):
                    os.remove(fp)
                    file_count += 1

            # Delete DB rows
            cur = fconn.execute("DELETE FROM articles WHERE ticker = ?", (sym,))
            db_count = cur.rowcount
            print(f"  {sym}: {db_count} DB rows, {file_count} files removed")
        fconn.commit()
        fconn.close()

    print(f"Removed: {', '.join(removed)}")


def list_articles(conn: sqlite3.Connection, articles_dir: str, hours: float) -> None:
    cutoff = (datetime.now(timezone.utc) - timedelta(hours=hours)).isoformat()
    rows = conn.execute(
        """SELECT title, url, domain, publish_at, article_path, ticker
           FROM articles WHERE publish_at >= ? AND status = 'done'
           ORDER BY publish_at DESC""",
        (cutoff,),
    ).fetchall()

    has_content = 0
    for r in rows:
        ap = r["article_path"] or ""
        has_file = "✓" if ap and os.path.exists(os.path.join(articles_dir, ap)) else "✗"
        ticker = r["ticker"] or "—"
        pub = r["publish_at"][:16] if r["publish_at"] else "?"
        if has_file == "✓":
            has_content += 1
        print(f"[{pub}] [{ticker:<6}] {has_file} {r['title'][:80]}")

    print(f"\n{len(rows)} articles in last {hours}h ({has_content} with content)")


def query_recent(conn: sqlite3.Connection, articles_dir: str,
                 hours: float | None = None, since: str | None = None,
                 include_content: bool = False) -> list[dict]:
    if since:
        cutoff = since
    elif hours:
        cutoff = (datetime.now(timezone.utc) - timedelta(hours=hours)).isoformat()
    else:
        cutoff = (datetime.now(timezone.utc) - timedelta(hours=12)).isoformat()

    rows = conn.execute(
        """SELECT title, url, domain, source, publish_at, article_path,
                  fetched_at, crawled_at, status, retry_count
           FROM articles
           WHERE publish_at >= ? AND status = 'done'
           ORDER BY publish_at DESC""",
        (cutoff,),
    ).fetchall()

    results = []
    for r in rows:
        item = dict(r)
        if include_content and item.get("article_path"):
            fpath = os.path.join(articles_dir, item["article_path"])
            if os.path.exists(fpath):
                with open(fpath, "r", errors="replace") as f:
                    item["content"] = f.read()
            else:
                item["content"] = None
        results.append(item)

    return results


def db_stats(conn: sqlite3.Connection, articles_dir: str) -> dict:
    stats = {}
    for status in ("done", "pending", "failed"):
        stats[status] = conn.execute(
            "SELECT COUNT(*) FROM articles WHERE status=?", (status,)
        ).fetchone()[0]
    stats["total"] = sum(stats.values())

    stats["oldest"] = conn.execute("SELECT MIN(publish_at) FROM articles").fetchone()[0]
    stats["newest"] = conn.execute("SELECT MAX(publish_at) FROM articles").fetchone()[0]

    last_24h = conn.execute(
        "SELECT COUNT(*) FROM articles WHERE publish_at >= ?",
        ((datetime.now(timezone.utc) - timedelta(hours=24)).isoformat(),),
    ).fetchone()[0]
    stats["last_24h"] = last_24h

    # Disk stats
    articles_path = Path(articles_dir)
    if articles_path.exists():
        files = list(articles_path.rglob("*.md"))
        stats["articles_on_disk"] = len(files)
        stats["total_size_mb"] = round(sum(f.stat().st_size for f in files) / 1048576, 2)
    else:
        stats["articles_on_disk"] = 0
        stats["total_size_mb"] = 0

    return stats


def main():
    parser = argparse.ArgumentParser(description="Query finviz crawler DB")
    parser.add_argument("--db", default=DEFAULT_DB)
    parser.add_argument("--articles-dir", default=DEFAULT_ARTICLES_DIR)
    parser.add_argument("--db", default=DEFAULT_DB)
    parser.add_argument("--hours", type=float, default=12,
                        help="Articles published in last N hours (default: 12)")
    parser.add_argument("--since", help="Articles since ISO date (overrides --hours)")
    parser.add_argument("--stats", action="store_true")
    parser.add_argument("--titles-only", action="store_true")
    parser.add_argument("--with-content", action="store_true",
                        help="Include article content from disk")
    parser.add_argument("--list-tickers", action="store_true",
                        help="List tracked tickers")
    parser.add_argument("--add-ticker", nargs="+", metavar="SPEC",
                        help="Add ticker(s): NVDA or NVDA:nvidia,jensen")
    parser.add_argument("--remove-ticker", nargs="+", metavar="SYMBOL",
                        help="Remove ticker(s): NVDA TSLA")
    parser.add_argument("--list-articles", action="store_true",
                        help="List downloaded articles with status")
    args = parser.parse_args()

    # Ticker management (doesn't need main DB)
    if args.list_tickers:
        list_tickers(args.db)
        return
    if args.add_ticker:
        add_tickers(args.db, args.add_ticker)
        return
    if args.remove_ticker:
        remove_tickers(args.db, args.remove_ticker, args.db, args.articles_dir)
        return

    conn = get_conn(args.db)

    if args.stats:
        print(json.dumps(db_stats(conn, args.articles_dir), indent=2))
        return

    if args.list_articles:
        list_articles(conn, args.articles_dir, args.hours)
        return

    articles = query_recent(
        conn, args.articles_dir,
        hours=args.hours, since=args.since,
        include_content=args.with_content,
    )

    if args.titles_only:
        for a in articles:
            pub = a.get("publish_at", "")[:16]
            print(f"[{pub}] {a['title']}  ({a.get('domain', '')})")
    else:
        output = {
            "query": {"hours": args.hours, "since": args.since},
            "count": len(articles),
            "articles": articles,
        }
        print(json.dumps(output, indent=2, default=str))


if __name__ == "__main__":
    main()
```

### scripts/install.py

```python
#!/usr/bin/env python3
"""
Cross-platform install script for finviz-crawler.
Works on macOS, Linux, and Windows (Python 3.10+).
"""
import subprocess
import sys
import shutil
import os
import json
import sqlite3
from datetime import datetime, timezone


DEFAULT_TICKERS = {
    "QQQ": ["qqq", "nasdaq"],
    "AMZN": ["amazon", "amzn", "aws"],
    "GOOGL": ["google", "googl", "alphabet"],
    "TSLA": ["tesla", "tsla", "elon musk"],
    "META": ["meta", "facebook", "zuckerberg"],
    "NVDA": ["nvidia", "nvda", "jensen"],
}


def run(cmd, check=True):
    print(f"  → {' '.join(cmd)}")
    return subprocess.run(cmd, check=check, capture_output=True, text=True)


def pip_install(packages):
    """Install packages using pip, preferring --user on non-venv systems."""
    pip_cmd = [sys.executable, "-m", "pip", "install"]
    if not (hasattr(sys, "real_prefix") or (hasattr(sys, "base_prefix") and sys.base_prefix != sys.prefix)):
        pip_cmd.append("--user")
    pip_cmd.extend(packages)
    result = run(pip_cmd, check=False)
    if result.returncode != 0:
        print("  ⚠️  pip install failed, retrying without --user...")
        run([sys.executable, "-m", "pip", "install"] + packages)


def setup_tickers_db(settings_dir):
    """Create tickers SQLite DB with default tickers."""
    os.makedirs(settings_dir, exist_ok=True)
    db_path = os.path.join(settings_dir, "finviz.db")
    conn = sqlite3.connect(db_path)
    conn.execute("""CREATE TABLE IF NOT EXISTS tickers (
        symbol TEXT PRIMARY KEY,
        keywords TEXT NOT NULL DEFAULT '[]',
        added_at TEXT NOT NULL
    )""")
    now = datetime.now(timezone.utc).isoformat()
    added = []
    for sym, kw in DEFAULT_TICKERS.items():
        cur = conn.execute("SELECT 1 FROM tickers WHERE symbol = ?", (sym,))
        if not cur.fetchone():
            conn.execute(
                "INSERT INTO tickers (symbol, keywords, added_at) VALUES (?, ?, ?)",
                (sym, json.dumps(kw), now),
            )
            added.append(sym)
    conn.commit()
    total = conn.execute("SELECT COUNT(*) FROM tickers").fetchone()[0]
    conn.close()
    if added:
        print(f"  Added default tickers: {', '.join(added)}")
    print(f"  📊 Tickers DB: {db_path} ({total} tickers)")
    return db_path


def setup_systemd_service(script_dir, python_exe):
    """Create and enable systemd user service (Linux only)."""
    service_dir = os.path.expanduser("~/.config/systemd/user")
    os.makedirs(service_dir, exist_ok=True)
    crawler_path = os.path.join(script_dir, "finviz_crawler.py")

    service_content = f"""[Unit]
Description=Finviz Financial News Crawler
After=network-online.target

[Service]
Type=simple
ExecStart={python_exe} {crawler_path} --expiry-days 30
Restart=on-failure
RestartSec=30
Environment=PYTHONUNBUFFERED=1

[Install]
WantedBy=default.target
"""
    service_path = os.path.join(service_dir, "finviz-crawler.service")
    with open(service_path, "w") as f:
        f.write(service_content)
    print(f"  📝 Service file: {service_path}")

    run(["systemctl", "--user", "daemon-reload"], check=False)
    run(["systemctl", "--user", "enable", "finviz-crawler.service"], check=False)
    print("  ✅ Service enabled (will start on login)")
    print("  Start now with: systemctl --user start finviz-crawler.service")


def setup_launchd_plist(script_dir, python_exe):
    """Create launchd plist (macOS only)."""
    plist_dir = os.path.expanduser("~/Library/LaunchAgents")
    os.makedirs(plist_dir, exist_ok=True)
    crawler_path = os.path.join(script_dir, "finviz_crawler.py")
    log_path = os.path.expanduser("~/Library/Logs/finviz-crawler.log")

    plist_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key><string>com.finviz.crawler</string>
    <key>ProgramArguments</key>
    <array>
        <string>{python_exe}</string>
        <string>{crawler_path}</string>
        <string>--expiry-days</string>
        <string>30</string>
    </array>
    <key>RunAtLoad</key><true/>
    <key>KeepAlive</key><true/>
    <key>StandardOutPath</key><string>{log_path}</string>
    <key>StandardErrorPath</key><string>{log_path}</string>
</dict>
</plist>"""
    plist_path = os.path.join(plist_dir, "com.finviz.crawler.plist")
    with open(plist_path, "w") as f:
        f.write(plist_content)
    print(f"  📝 Plist file: {plist_path}")
    print("  Start now with: launchctl load ~/Library/LaunchAgents/com.finviz.crawler.plist")


def main():
    print("🔧 Installing finviz-crawler...\n")

    # 1. Check Python version
    v = sys.version_info
    print(f"Python: {v.major}.{v.minor}.{v.micro}")
    if v < (3, 10):
        print("❌ Python 3.10+ required")
        sys.exit(1)
    print(f"  ✅ Python {v.major}.{v.minor}\n")

    # 2. Install Python packages
    print("Installing Python packages...")
    pip_install(["crawl4ai", "feedparser"])

    # 3. Install Playwright browsers (required by crawl4ai)
    print("\nInstalling Playwright browsers (used by crawl4ai)...")
    result = run([sys.executable, "-m", "crawl4ai.install"], check=False)
    if result.returncode != 0:
        crawl4ai_setup = shutil.which("crawl4ai-setup")
        if crawl4ai_setup:
            run([crawl4ai_setup], check=False)
        else:
            print("  Falling back to playwright install...")
            run([sys.executable, "-m", "playwright", "install", "chromium"], check=False)

    # 4. Create data directories
    data_dir = os.path.expanduser("~/Downloads/Finviz")
    articles_dir = os.path.join(data_dir, "articles")
    os.makedirs(articles_dir, exist_ok=True)
    print(f"\n  📁 Data directory: {data_dir}")
    print(f"  📁 Articles directory: {articles_dir}")

    # 5. Create tickers DB with defaults
    print("\nSetting up tickers database...")
    settings_dir = os.path.expanduser("~/Downloads/Finviz")
    setup_tickers_db(settings_dir)

    # 6. Set up service (platform-specific)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    python_exe = sys.executable
    platform = sys.platform

    print("\nSetting up background service...")
    if platform == "linux":
        setup_systemd_service(script_dir, python_exe)
    elif platform == "darwin":
        setup_launchd_plist(script_dir, python_exe)
    else:
        print("  ⚠️  Auto-service not supported on this platform.")
        print(f"  Run manually: {python_exe} {os.path.join(script_dir, 'finviz_crawler.py')}")

    # 7. Verify
    print("\n🔍 Verifying installation...")
    errors = []

    try:
        import crawl4ai  # noqa: F401
        print("  ✅ crawl4ai")
    except ImportError:
        errors.append("crawl4ai")
        print("  ❌ crawl4ai")

    try:
        import feedparser  # noqa: F401
        print("  ✅ feedparser")
    except ImportError:
        errors.append("feedparser")
        print("  ❌ feedparser")

    try:
        from zoneinfo import ZoneInfo  # noqa: F401
        print("  ✅ zoneinfo")
    except ImportError:
        errors.append("zoneinfo (Python 3.9+ required)")
        print("  ❌ zoneinfo")

    query_script = os.path.join(script_dir, "finviz_query.py")
    if os.path.exists(query_script):
        result = run([sys.executable, query_script, "--list-tickers"], check=False)
        if result.returncode == 0:
            print("  ✅ query script")
        else:
            print("  ⚠️  query script (check errors above)")

    if errors:
        print(f"\n❌ Missing: {', '.join(errors)}")
        print("   Try: pip install " + " ".join(errors))
        sys.exit(1)
    else:
        print("\n✅ Installation complete!")
        print("\nManage tickers:")
        print(f"  python3 {query_script} --list-tickers")
        print(f"  python3 {query_script} --add-ticker NVDA:nvidia,jensen")
        print(f"  python3 {query_script} --remove-ticker MSFT")
        print("\nQuery articles:")
        print(f"  python3 {query_script} --hours 24 --titles-only")


if __name__ == "__main__":
    main()
```

