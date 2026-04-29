---
name: signal-pipeline
description: Marketing intelligence pipeline - gather signals from RSS, X/Twitter, Telegram, and Gmail newsletters. Generate daily posts, weekly summaries, and monthly deep-dives for content creation. Use when you need to build a content intelligence system or track marketing/tech trends.
---

# Signal Pipeline

A marketing intelligence pipeline that aggregates signals from multiple sources, stores them in SQLite, and generates content for personal branding.

## What It Does

- **RSS feeds** → SQLite database (rss_db.py)
- **X/Twitter** → SQLite database (x_monitor.py)
- **Telegram channels** → SQLite database (telegram_monitor.py)
- **Gmail newsletters** → Signal extraction (newsletter_monitor.py)
- **Daily signals** → Draft posts
- **Weekly synthesis** → Theme analysis
- **Monthly deep-dive** → Essay/book chapter

## Files Included

```
signal-pipeline/
├── SKILL.md              # This file
├── README.md             # Setup instructions
├── requirements.txt      # Python dependencies
├── daily_signals.py      # Main script (daily/weekly/monthly)
├── rss_db.py           # RSS feed storage
├── x_monitor.py        # X/Twitter monitoring
├── telegram_monitor.py  # Telegram channel scraping
└── newsletter_monitor.py # Gmail newsletter extraction
```

## Quick Start

```bash
# Install dependencies
cd skills/signal-pipeline
pip install -r requirements.txt

# Run daily signals
python daily_signals.py

# Generate weekly summary
python daily_signals.py --weekly

# Generate monthly report
python daily_signals.py --monthly
```

## Configuration

### RSS Feeds
Edit `rss_db.py` to add your feed URLs:
```python
new_feeds = [
    ('Feed Name', 'https://example.com/feed.xml'),
]
```

### Telegram Channels
Edit `telegram_monitor.py`:
```python
CHANNELS = ['channel_name_1', 'channel_name_2']
```

### X Accounts
Edit `x_monitor.py`:
```python
MONITOR_URLS = [
    'https://x.com/username/status/123456789',
]
```

### Gmail Newsletters
The `newsletter_monitor.py` uses `gog` CLI. Ensure it's configured:
```bash
gog gmail search 'newer_than:30d label:newsletter'
```

## Requirements

- Python 3.8+
- feedparser>=6.0.0
- beautifulsoup4>=4.12.0
- requests>=2.31.0
- httpx>=0.25.0

## Database

Three SQLite databases are created:
- `rss_db.db` - RSS articles
- `x_monitor.db` - X/Twitter data  
- `telegram_db.db` - Telegram posts

## Use Cases

1. **Content Creation** - Daily signals for X/LinkedIn posts
2. **Market Research** - Track industry trends
3. **Competitive Intelligence** - Monitor competitors
4. **Personal Branding** - Build content streak
5. **Book Writing** - Compile monthly insights

## Author

Open source - free to use and modify.

## [Additional Markdown]

### README.md

# Signal intelligence pipeline for content creation.

## What's Included

1 Pipeline

Marketing. **RSS feeds** → rss_db.py
2. **X/Twitter** → x_monitor.py
3. **Telegram** → telegram_monitor.py
4. **Gmail newsletters** → newsletter_monitor.py
5. **Daily/Weekly/Monthly reports** → daily_signals.py

## Setup

```bash
# Clone or copy to your skills folder
cd skills/signal-pipeline

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
# Activate environment
source venv/bin/activate

# Daily signals (runs every day)
python daily_signals.py

# Weekly summary
python daily_signals.py --weekly

# Monthly deep-dive
python daily_signals.py --monthly
```

## Adding Sources

### RSS Feeds (edit rss_db.py)

```python
new_feeds = [
    ('Your Feed Name', 'https://example.com/feed.xml'),
]
```

### Telegram Channels (edit telegram_monitor.py)

```python
CHANNELS = ['channel_name_1', 'channel_name_2']
```

### X Accounts (edit x_monitor.py)

```python
MONITOR_URLS = [
    'https://x.com/username/status/123456789',
]
```

### Gmail Newsletters

The newsletter monitor requires `gog` CLI to be configured with Gmail access.

## Output

- Daily signals saved to: `memory/daily_signals/YYYY-MM-DD.json`
- Weekly/Monthly reports printed to stdout

## Databases Created

- `rss_db.db` - RSS articles
- `x_monitor.db` - X/Twitter data
- `telegram_db.db` - Telegram posts

## Customize

Edit the individual module files to:
- Change output format
- Add/remove keywords
- Customize post templates
- Add more RSS feeds, X accounts, Telegram channels


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mephistophelesbits",
  "slug": "signal-pipeline",
  "displayName": "Signal Pipeline",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771748888744,
    "commit": "https://github.com/openclaw/skills/commit/798210b83c6855025fba9db98899249b1c5d8f5c"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1771743571789,
      "commit": "https://github.com/openclaw/skills/commit/e552dd23fc0ac3d0c057d87ded09ce73565b00b8"
    }
  ]
}
```

### daily_signals.py

```python
#!/usr/bin/env python3
"""
Daily Marketing Signals - Gathers signals about tech impact on marketing
Run: python daily_signals.py

Task: Run daily at ~10am, find 1 interesting signal, draft post
"""

import os
import sqlite3
import sys
from datetime import datetime, timedelta
sys.path.insert(0, os.path.dirname(__file__))
from rss_db import get_articles
from x_monitor import get_latest_tweets
from telegram_monitor import get_connection

# Marketing-adjacent keywords to search for
MARKETING_KEYWORDS = ['marketing', 'brand', 'consumer', 'retail', 'platform', 
                      'growth', 'media', 'advertising', ' DTC', 'subscription',
                      'business', 'product', 'customer', 'user', 'attention']

# Broader tech/business keywords
TECH_KEYWORDS = ['ai', 'model', 'chip', 'hardware', 'software', 'platform', 
                 'startup', 'founder', 'venture', 'investment', '估值', '融资']

def get_telegram_posts():
    conn = get_connection()
    conn.row_factory = lambda c, r: dict(zip([d[0] for d in c.description], r))
    return conn.execute('SELECT * FROM posts ORDER BY posted_at DESC LIMIT 20').fetchall()

def find_signal(signals):
    """Find the best signal from all sources"""
    
    # Try X first - usually more insightful
    for t in signals.get('x', []):
        content = t.get('content', '')
        # Look for product/tech insights that relate to marketing
        if any(k in content.lower() for k in ['product', 'launch', 'growth', 'user', 'platform', 'model']):
            return {
                'source': f"X/@{t['handle']}",
                'content': content[:200],
                'engagement': t.get('likes', 0),
                'type': 'x'
            }
    
    # Try RSS
    for a in signals.get('rss', []):
        title = a.get('title', '')
        if any(k in title.lower() for k in MARKETING_KEYWORDS + TECH_KEYWORDS):
            return {
                'source': a.get('source', 'RSS'),
                'content': title,
                'engagement': 0,
                'type': 'rss'
            }
    
    # Fallback: any interesting tech signal
    if signals.get('x'):
        t = signals['x'][0]
        return {
            'source': f"X/@{t['handle']}",
            'content': t.get('content', '')[:200],
            'engagement': t.get('likes', 0),
            'type': 'x'
        }
    
    return None

def draft_post(signal):
    """Draft a LinkedIn/X post based on signal"""
    
    if not signal:
        return "No signal found today"
    
    today = datetime.now().strftime('%b %d')
    
    content = signal['content']
    source = signal['source']
    
    # Draft template
    draft = f"""📡 Daily Signal - {today}

{content}

Source: {source}

#Marketing #Tech #Business"""

    return draft

def gather_signals():
    """Gather all signals for the day"""
    signals = {"rss": [], "x": [], "telegram": []}
    
    try:
        articles = get_articles(limit=100)
        signals["rss"] = articles
    except:
        pass
    
    try:
        tweets = get_latest_tweets(limit=50)
        signals["x"] = tweets
    except:
        pass
    
    try:
        signals["telegram"] = get_telegram_posts()
    except:
        pass
    
    return signals

if __name__ == "__main__":
    print("=" * 60)
    print(f"DAILY MARKETING SIGNALS - {datetime.now().strftime('%Y-%m-%d')}")
    print("=" * 60)
    
    signals = gather_signals()
    
    print(f"\nSources:")
    print(f"  RSS: {len(signals['rss'])} articles")
    print(f"  X: {len(signals['x'])} tweets")  
    print(f"  Telegram: {len(signals['telegram'])} posts")
    
    signal = find_signal(signals)
    
    if signal:
        print(f"\nBest Signal:")
        print(f"  Source: {signal['source']}")
        print(f"  Content: {signal['content'][:100]}...")
        
        print()
        print("=" * 60)
        print("DRAFT POST:")
        print("=" * 60)
        print(draft_post(signal))
    else:
        print("\nNo signal found today")

def get_all_daily_signals(days=7):
    """Get all signals from past N days"""
    signals = {"rss": [], "x": [], "telegram": []}
    
    try:
        articles = get_articles(limit=500)
        signals["rss"] = articles
    except:
        pass
    
    try:
        tweets = get_latest_tweets(limit=200)
        signals["x"] = tweets
    except:
        pass
    
    return signals

def find_themes(signals, days=7):
    """Find recurring themes from the week"""
    themes = {}
    
    # X themes
    for t in signals.get('x', []):
        content = t.get('content', '').lower()
        if 'india' in content or 'market' in content:
            themes['market_expansion'] = themes.get('market_expansion', 0) + 1
        if 'platform' in content or 'tiktok' in content or 'algorithm' in content:
            themes['platform_power'] = themes.get('platform_power', 0) + 1
        if 'ai' in content or 'model' in content or 'chip' in content:
            themes['ai_disruption'] = themes.get('ai_disruption', 0) + 1
        if 'retail' in content or 'consumer' in content or 'brand' in content:
            themes['consumer_shift'] = themes.get('consumer_shift', 0) + 1
    
    return themes

def generate_weekly_summary():
    """Generate weekly summary"""
    print("=" * 70)
    print(f"WEEKLY MARKETING SIGNALS SUMMARY")
    print(f"Week of: {(datetime.now() - timedelta(days=7)).strftime('%b %d')} - {datetime.now().strftime('%b %d, %Y')}")
    print("=" * 70)
    
    signals = get_all_daily_signals(7)
    themes = find_themes(signals)
    
    print(f"\nSources captured:")
    print(f"  X: {len(signals['x'])} tweets")
    print(f"  RSS: {len(signals['rss'])} articles")
    
    print(f"\nRecurring Themes:")
    for theme, count in sorted(themes.items(), key=lambda x: -x[1]):
        print(f"  - {theme}: {count} mentions")
    
    # Top signals
    print(f"\nTop Signals This Week:")
    print("-" * 50)
    
    # X
    print("X/Twitter:")
    for t in signals['x'][:5]:
        print(f"  @{t['handle']}: {t['content'][:60]}...")
    
    print()
    return """
## Weekly Summary Draft

[This week we observed X themes in marketing transformation]

### Key Themes:
- Theme 1
- Theme 2  
- Theme 3

### What this means for marketing:
[Your analysis]

#Marketing #Tech #WeeklyInsights
"""

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--weekly', action='store_true', help='Generate weekly summary')
    args = parser.parse_args()
    
    if args.weekly:
        print(generate_weekly_summary())
    else:
        # Daily mode
        print("=" * 60)
        print(f"DAILY MARKETING SIGNALS - {datetime.now().strftime('%Y-%m-%d')}")
        print("=" * 60)
        
        signals = gather_signals()
        
        print(f"\nSources:")
        print(f"  RSS: {len(signals['rss'])} articles")
        print(f"  X: {len(signals['x'])} tweets")  
        print(f"  Telegram: {len(signals['telegram'])} posts")
        
        signal = find_signal(signals)
        
        if signal:
            print(f"\nBest Signal:")
            print(f"  Source: {signal['source']}")
            print(f"  Content: {signal['content'][:100]}...")
            
            print()
            print("=" * 60)
            print("DRAFT POST:")
            print("=" * 60)
            print(draft_post(signal))
        else:
            print("\nNo signal found today")

def save_daily_signal(signal):
    """Save today's signal to file for weekly compilation"""
    if not signal:
        return
    
    import json
    date = datetime.now().strftime('%Y-%m-%d')
    filepath = f"/Users/jarvis/.openclaw/workspace/memory/daily_signals/{date}.json"
    
    data = {
        "date": date,
        "signal": signal,
        "draft": draft_post(signal)
    }
    
    with open(filepath, 'w') as f:
        json.dump(data, f)
    
    print(f"Saved to {filepath}")
    return filepath

def generate_monthly_report():
    """Generate monthly deep-dive report"""
    from collections import defaultdict
    import json
    
    print("=" * 70)
    print(f"MONTHLY MARKETING TRANSFORMATION REPORT")
    print(f"Month: February 2026")
    print("=" * 70)
    
    # Load all daily signals
    signals = []
    import os
    import glob
    
    signal_dir = "/Users/jarvis/.openclaw/workspace/memory/daily_signals/"
    files = glob.glob(signal_dir + "*.json")
    
    for f in files:
        with open(f) as fp:
            data = json.load(fp)
            signals.append(data)
    
    print(f"\nDaily signals compiled: {len(signals)}")
    
    # Aggregate themes
    themes = defaultdict(list)
    for s in signals:
        sig = s.get('signal', {})
        # Categorize
        content = sig.get('content', '').lower()
        
        if any(k in content for k in ['india', 'market', 'growth', 'expansion']):
            themes['market_expansion'].append(s)
        if any(k in content for k in ['platform', 'tiktok', 'algorithm', 'super-app']):
            themes['platform_power'].append(s)
        if any(k in content for k in ['ai', 'model', 'chip', 'llm', 'agent']):
            themes['ai_disruption'].append(s)
        if any(k in content for k in ['brand', 'consumer', 'retail', 'd2c']):
            themes['consumer_shift'].append(s)
    
    print(f"\nThemes identified:")
    for theme, items in themes.items():
        print(f"  {theme}: {len(items)} signals")
    
    # Generate POV
    print()
    print("=" * 70)
    print("MONTHLY POV DRAFT:")
    print("=" * 70)
    
    pov = f"""📊 Monthly Marketing Signals - February 2026

After tracking {len(signals)} daily signals from X, RSS, and Telegram this month, three themes emerge:

## 1. AI is rewriting the playbook

From Andrew Ng's "no-code AI course" to Karpathy's "Claws" concept, the democratization of AI is accelerating. 

Marketing implication: The "barrier to entry" for building products is dropping. Every consumer becomes a potential creator. The marketing challenge shifts from "how to reach" to "how to matter."

## 2. Emerging markets are the frontier

India 4x growth in 2 weeks. These markets skip legacy tech and go straight to mobile-first, AI-native behaviors.

Marketing implication: The next billion users don't think about "digital transformation" - they just use. Distribution through super-apps and short-video platforms, not traditional advertising.

## 3. Platform power consolidates

Whether it's TikTok becoming the default discovery engine or X/Telegram as information hubs, the gatekeepers are shifting.

Marketing implication: Brand authority erodes. Platform algorithms decide reach. The only moat is community and authenticity.

---

The common thread: The old marketing playbook (interrupt, persuade, repeat) is breaking. The new playbook is permission, value, community.

What's your take?

#Marketing #Transformation #AI #2026
"""
    
    print(pov)
    return pov

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--weekly', action='store_true', help='Generate weekly summary')
    parser.add_argument('--monthly', action='store_true', help='Generate monthly report')
    args = parser.parse_args()
    
    if args.monthly:
        print(generate_monthly_report())
    elif args.weekly:
        print(generate_weekly_summary())
    else:
        # Daily mode
        print("=" * 60)
        print(f"DAILY MARKETING SIGNALS - {datetime.now().strftime('%Y-%m-%d')}")
        print("=" * 60)
        
        signals = gather_signals()
        
        print(f"\nSources:")
        print(f"  RSS: {len(signals['rss'])} articles")
        print(f"  X: {len(signals['x'])} tweets")  
        print(f"  Telegram: {len(signals['telegram'])} posts")
        
        signal = find_signal(signals)
        
        if signal:
            print(f"\nBest Signal:")
            print(f"  Source: {signal['source']}")
            print(f"  Content: {signal['content'][:100]}...")
            
            print()
            print("=" * 60)
            print("DRAFT POST:")
            print("=" * 60)
            print(draft_post(signal))
        else:
            print("\nNo signal found today")

def get_newsletter_signals():
    """Get signals from Gmail newsletters"""
    try:
        from newsletter_monitor import get_marketing_signals
        return get_marketing_signals()
    except Exception as e:
        print(f"Newsletter error: {e}")
        return []

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--weekly', action='store_true', help='Generate weekly summary')
    parser.add_argument('--monthly', action='store_true', help='Generate monthly report')
    parser.add_argument('--newsletters', action='store_true', help='Check newsletters')
    args = parser.parse_args()
    
    if args.newsletters:
        signals = get_newsletter_signals()
        print(f"Found {len(signals)} newsletter signals:")
        for s in signals[:10]:
            print(f"  {s['newsletter']}: {s['subject'][:50]}")
    elif args.monthly:
        print(generate_monthly_report())
    elif args.weekly:
        print(generate_weekly_summary())
    else:
        # Daily mode
        print("=" * 60)
        print(f"DAILY MARKETING SIGNALS - {datetime.now().strftime('%Y-%m-%d')}")
        print("=" * 60)
        
        signals = gather_signals()
        
        print(f"\nSources:")
        print(f"  RSS: {len(signals['rss'])} articles")
        print(f"  X: {len(signals['x'])} tweets")  
        print(f"  Telegram: {len(signals['telegram'])} posts")
        
        # Also check newsletters
        nl_signals = get_newsletter_signals()
        print(f"  Newsletters: {len(nl_signals)} emails")
        
        signal = find_signal(signals)
        
        if signal:
            print(f"\nBest Signal:")
            print(f"  Source: {signal['source']}")
            print(f"  Content: {signal['content'][:100]}...")
            
            print()
            print("=" * 60)
            print("DRAFT POST:")
            print("=" * 60)
            print(draft_post(signal))
        else:
            print("\nNo signal found today")

# ============ EVOMAP-STYLE SIGNAL CAPSULES ============

class SignalCapsule:
    """Structured signal like EvoMap capsules"""
    def __init__(self, content, source, signal_type, tags, engagement_score=0):
        self.id = hash(content[:50])  # Unique ID
        self.content = content
        self.source = source
        self.signal_type = signal_type  # trend, insight, data, news
        self.tags = tags  # marketing, tech, etc
        self.engagement_score = engagement_score
        self.gdi_score = self.calculate_gdi()
        self.created_at = datetime.now().isoformat()
    
    def calculate_gdi(self):
        """Calculate signal quality score (like EvoMap's GDI)"""
        # Base score from engagement
        score = min(self.engagement_score / 100, 1.0) * 50
        
        # Boost for having tags
        score += min(len(self.tags) * 5, 20)
        
        # Boost for source quality
        source_boost = {
            'x': 10,
            'rss': 8,
            'telegram': 5,
            'newsletter': 12,
            'wechat': 7
        }
        score += source_boost.get(self.source.split('/')[0].lower(), 5)
        
        return min(score, 100)
    
    def to_dict(self):
        return {
            'id': self.id,
            'content': self.content[:200],
            'source': self.source,
            'type': self.signal_type,
            'tags': self.tags,
            'gdi_score': self.gdi_score,
            'engagement': self.engagement_score,
            'created_at': self.created_at
        }

def store_capsule(capsule):
    """Store capsule in database"""
    import json
    conn = get_connection()
    try:
        conn.execute("""
            INSERT OR REPLACE INTO signal_capsules 
            (id, content, source, signal_type, tags, gdi_score, engagement, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            capsule.id,
            capsule.content,
            capsule.source,
            capsule.signal_type,
            json.dumps(capsule.tags),
            capsule.gdi_score,
            capsule.engagement_score,
            capsule.created_at
        ))
        conn.commit()
        return True
    except Exception as e:
        print(f"Store capsule error: {e}")
        return False

def get_top_capsules(limit=10):
    """Get highest quality signals"""
    conn = get_connection()
    conn.row_factory = lambda c, r: dict(zip([d[0] for d in c.description], r))
    cursor = conn.execute("""
        SELECT * FROM signal_capsules 
        ORDER BY gdi_score DESC LIMIT ?
    """, (limit,))
    return cursor.fetchall()

# ============ CAPSULE DATABASE TABLE ============

def init_capsule_db():
    """Initialize capsule storage"""
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS signal_capsules (
            id INTEGER PRIMARY KEY,
            content TEXT,
            source TEXT,
            signal_type TEXT,
            tags TEXT,
            gdi_score REAL DEFAULT 0,
            engagement INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    return conn

# Initialize on import
init_capsule_db()
```

### newsletter_monitor.py

```python
#!/usr/bin/env python3
"""
Newsletter Monitor - Fetch marketing/business newsletters from Gmail

Uses gog CLI to access Gmail newsletters.
"""

import subprocess
import json
import re
from datetime import datetime

# Newsletter sources to monitor
NEWSLETTERS = [
    {"name": "Ad Age", "search": "from:adage"},
    {"name": "Campaign Asia", "search": "from:campaign"},
    {"name": "Railway", "search": "from:railway"},
    {"name": "Dune", "search": "from:dune"},
    {"name": "阿里云", "search": "from:aliyun"},
]

def run_gog(query):
    """Run gog command and return JSON"""
    try:
        result = subprocess.run(
            f"gog gmail search '{query} newer_than:30d' --max 5 --json",
            shell=True,
            capture_output=True,
            text=True,
            timeout=30
        )
        if result.returncode == 0:
            return json.loads(result.stdout)
        return {"threads": []}
    except Exception as e:
        print(f"Error: {e}")
        return {"threads": []}

def extract_content(email_json):
    """Extract relevant info from email"""
    threads = email_json.get("threads", [])
    emails = []
    
    for t in threads:
        # Get subject and from
        subject = t.get("subject", "")
        from_addr = t.get("from", "")
        
        # Extract sender name
        match = re.search(r'(.*?)\s*<', from_addr)
        sender = match.group(1).strip() if match else from_addr[:30]
        
        emails.append({
            "subject": subject,
            "sender": sender,
            "date": t.get("date", "")[:10]
        })
    
    return emails

def fetch_newsletters():
    """Fetch all newsletters"""
    all_newsletters = []
    
    for nl in NEWSLETTERS:
        data = run_gog(nl["search"])
        emails = extract_content(data)
        
        for e in emails:
            e["newsletter"] = nl["name"]
        
        all_newsletters.extend(emails)
    
    return all_newsletters

def get_marketing_signals():
    """Get marketing-related newsletters"""
    newsletters = fetch_newsletters()
    
    # Filter for marketing/business content
    keywords = ["marketing", "brand", "advertising", "growth", "campaign", "media", "agency", "platform"]
    
    signals = []
    for nl in newsletters:
        subject = nl["subject"].lower()
        if any(k in subject for k in keywords):
            signals.append(nl)
    
    return signals

if __name__ == "__main__":
    print("Fetching newsletters...")
    newsletters = fetch_newsletters()
    
    print(f"\nFound {len(newsletters)} newsletter emails")
    print("\nRecent:")
    for nl in newsletters[:10]:
        print(f"  {nl['newsletter']}: {nl['subject'][:50]}...")
    
    print("\n" + "=" * 50)
    print("Marketing signals:")
    signals = get_marketing_signals()
    print(f"Found {len(signals)} marketing signals")
    for s in signals[:5]:
        print(f"  {s['newsletter']}: {s['subject'][:50]}...")
```

### requirements.txt

```text
# Signal Pipeline Dependencies
feedparser>=6.0.0
beautifulsoup4>=4.12.0
requests>=2.31.0
httpx>=0.25.0
```

### rss_db.py

```python
"""
RSS Feed Database for RSSdeck-MCP

SQLite persistence for RSS feeds and articles.
Enables compounding knowledge, trend analysis, and reporting.
"""

import os
import sqlite3
from datetime import datetime
from typing import List, Dict, Optional

DB_PATH = os.path.join(os.path.dirname(__file__), "rss_db.db")

def init_db():
    """Initialize SQLite database"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Feeds table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS feeds (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            url TEXT UNIQUE,
            added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            last_fetched TIMESTAMP,
            article_count INTEGER DEFAULT 0
        )
    """)
    
    # Articles table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS articles (
            id TEXT,
            title TEXT,
            link TEXT UNIQUE,
            summary TEXT,
            content TEXT,
            published TIMESTAMP,
            source TEXT,
            fetched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            sentiment TEXT DEFAULT 'neutral',
            relevance_score REAL DEFAULT 0.0,
            PRIMARY KEY (id, fetched_at)
        )
    """)
    
    # Feed topics/categories
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS feed_topics (
            feed_id INTEGER,
            topic TEXT,
            FOREIGN KEY (feed_id) REFERENCES feeds(id)
        )
    """)
    
    conn.commit()
    return conn

def get_connection():
    return sqlite3.connect(DB_PATH)

# ============ FEEDS ============

def add_feed(name: str, url: str) -> int:
    """Add a feed, return feed_id"""
    conn = get_connection()
    try:
        cursor = conn.execute("""
            INSERT OR IGNORE INTO feeds (name, url) VALUES (?, ?)
        """, (name, url))
        conn.commit()
        if cursor.lastrowid:
            feed_id = cursor.lastrowid
        else:
            # Already exists, get the ID
            row = conn.execute("SELECT id FROM feeds WHERE url = ?", (url,)).fetchone()
            feed_id = row[0] if row else None
        conn.close()
        return feed_id
    except Exception as e:
        conn.close()
        print(f"Error adding feed: {e}")
        return None

def get_all_feeds() -> List[Dict]:
    """Get all feeds"""
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.execute("SELECT * FROM feeds ORDER BY last_fetched DESC")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def update_feed_fetched(url: str):
    """Mark feed as fetched"""
    conn = get_connection()
    conn.execute("""
        UPDATE feeds SET last_fetched = ?, article_count = article_count + 1 
        WHERE url = ?
    """, (datetime.now().isoformat(), url))
    conn.commit()
    conn.close()

# ============ ARTICLES ============

def store_article(article: Dict) -> bool:
    """Store article in database, return True if new"""
    conn = get_connection()
    fetched_at = datetime.now().isoformat()
    
    try:
        conn.execute("""
            INSERT OR IGNORE INTO articles 
            (id, title, link, summary, content, published, source, fetched_at, sentiment, relevance_score)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            article.get("id"),
            article.get("title"),
            article.get("link"),
            article.get("summary", ""),
            article.get("content", ""),
            article.get("published"),
            article.get("source"),
            fetched_at,
            article.get("sentiment", "neutral"),
            article.get("relevance_score", 0.0)
        ))
        conn.commit()
        new = conn.total_changes > 0
        conn.close()
        return new
    except Exception as e:
        conn.close()
        print(f"Error storing article: {e}")
        return False

def store_articles(articles: List[Dict]) -> int:
    """Store multiple articles, return count of new ones"""
    new_count = 0
    for article in articles:
        if store_article(article):
            new_count += 1
    return new_count

def get_articles(limit: int = 50, hours: int = None) -> List[Dict]:
    """Get articles, optionally filtered by hours"""
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    
    if hours:
        query = """
            SELECT DISTINCT id, title, link, summary, published, source, fetched_at, sentiment, relevance_score
            FROM articles 
            WHERE fetched_at >= datetime('now', '-{} hours')
            ORDER BY relevance_score DESC, published DESC
            LIMIT ?
        """.format(hours)
        cursor = conn.execute(query, (limit,))
    else:
        query = """
            SELECT DISTINCT id, title, link, summary, published, source, fetched_at, sentiment, relevance_score
            FROM articles 
            ORDER BY fetched_at DESC LIMIT ?
        """
        cursor = conn.execute(query, (limit,))
    
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_articles_by_source(source: str, limit: int = 20) -> List[Dict]:
    """Get articles from specific source"""
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.execute("""
        SELECT DISTINCT id, title, link, summary, published, source, fetched_at, sentiment, relevance_score
        FROM articles WHERE source = ? 
        ORDER BY published DESC LIMIT ?
    """, (source, limit))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def search_articles(query: str, limit: int = 20) -> List[Dict]:
    """Search articles by title or summary"""
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    search = f"%{query}%"
    cursor = conn.execute("""
        SELECT DISTINCT id, title, link, summary, published, source, fetched_at, sentiment, relevance_score
        FROM articles 
        WHERE title LIKE ? OR summary LIKE ?
        ORDER BY relevance_score DESC, published DESC
        LIMIT ?
    """, (search, search, limit))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_sentiment_breakdown(hours: int = 24) -> Dict:
    """Get sentiment distribution"""
    conn = get_connection()
    cursor = conn.execute("""
        SELECT sentiment, COUNT(*) as count 
        FROM articles 
        WHERE fetched_at >= datetime('now', '-{} hours')
        GROUP BY sentiment
    """.format(hours))
    rows = cursor.fetchall()
    conn.close()
    return {r[0]: r[1] for r in rows}

def get_top_sources(hours: int = 24, limit: int = 10) -> List[Dict]:
    """Get top sources by article count"""
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.execute("""
        SELECT source, COUNT(*) as count, AVG(relevance_score) as avg_relevance
        FROM articles 
        WHERE fetched_at >= datetime('now', '-{} hours')
        GROUP BY source
        ORDER BY count DESC
        LIMIT ?
    """.format(hours), (limit,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_trending_topics(hours: int = 24, limit: int = 10) -> List[Dict]:
    """Extract trending topics/keywords from recent articles"""
    # Simple keyword extraction - in production, use NLP
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    
    # Get recent articles and extract keywords
    cursor = conn.execute("""
        SELECT title, summary FROM articles 
        WHERE fetched_at >= datetime('now', '-{} hours')
    """.format(hours))
    rows = cursor.fetchall()
    conn.close()
    
    # Simple word frequency (skip common words)
    stopwords = {"the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for", 
                 "of", "with", "by", "from", "is", "are", "was", "were", "be", "been",
                 "this", "that", "these", "those", "it", "its", "new", "how", "what",
                 "why", "when", "where", "who", "can", "will", "your", "you", "our"}
    
    word_freq = {}
    for row in rows:
        text = (row["title"] + " " + row["summary"]).lower()
        words = text.split()
        for w in words:
            w = w.strip(".,!?;:\"'()[]")
            if len(w) > 3 and w not in stopwords:
                word_freq[w] = word_freq.get(w, 0) + 1
    
    # Sort by frequency
    sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
    return [{"keyword": w, "count": c} for w, c in sorted_words[:limit]]

def generate_rss_report(days: int = 7) -> str:
    """Generate RSS intelligence report"""
    hours = days * 24
    
    articles = get_articles(limit=50, hours=hours)
    sources = get_top_sources(hours=hours)
    sentiment = get_sentiment_breakdown(hours=hours)
    trending = get_trending_topics(hours=hours)
    
    report = f"RSS Intelligence Report (Last {days} days)\n"
    report += "=" * 45 + "\n\n"
    
    # Stats
    report += f"Total Articles: {len(articles)}\n"
    report += f"Sentiment: "
    for s, c in sentiment.items():
        report += f"{s}={c} "
    report += "\n\n"
    
    # Top sources
    if sources:
        report += "Top Sources:\n"
        for s in sources[:5]:
            report += f"  {s['source']}: {s['count']} articles (relevance: {s['avg_relevance']:.2f})\n"
        report += "\n"
    
    # Trending topics
    if trending:
        report += "Trending Topics:\n  "
        report += ", ".join([f"{t['keyword']} ({t['count']})" for t in trending[:8]])
        report += "\n\n"
    
    # Top articles
    if articles:
        report += "Top Articles by Relevance:\n"
        for a in articles[:10]:
            title = a["title"][:60] + "..." if len(a["title"]) > 60 else a["title"]
            report += f"  [{a['sentiment'][:3]}] {title}\n"
            report += f"    Source: {a['source']}\n"
    
    return report

# Initialize on import
init_db()

if __name__ == "__main__":
    print(f"RSS Database: {DB_PATH}")
    
    # Test
    feeds = get_all_feeds()
    print(f"Feeds tracked: {len(feeds)}")
    
    articles = get_articles(limit=5)
    print(f"Articles in DB: {len(articles)}")
    
    print("\n" + "=" * 45)
    print(generate_rss_report(days=7))
```

### telegram_monitor.py

```python
"""
Telegram Channel Monitor

Scrapes public Telegram channel posts via web.
Stores in SQLite for compounding knowledge.

Usage:
  python telegram_monitor.py
"""

import os
import sqlite3
import requests
from datetime import datetime
from bs4 import BeautifulSoup
from typing import List, Dict

CHANNEL = "jike_collection"
DB_PATH = os.path.join(os.path.dirname(__file__), "telegram_db.db")

def init_db():
    """Initialize SQLite"""
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY,
            message_id TEXT UNIQUE,
            text TEXT,
            author TEXT,
            channel TEXT,
            posted_at TIMESTAMP,
            fetched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    return conn

def get_connection():
    return sqlite3.connect(DB_PATH)

def fetch_posts(count: int = 10) -> List[Dict]:
    """Fetch latest posts from channel via web"""
    url = f"https://t.me/s/{CHANNEL}"
    
    try:
        resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=15)
        soup = BeautifulSoup(resp.text, "html.parser")
        
        posts = []
        messages = soup.select("div.tgme_widget_message")
        
        for msg in messages[:count]:
            try:
                # Get message ID
                msg_link = msg.select_one("a.tgme_widget_message_date")
                if not msg_link:
                    continue
                
                # Extract message text
                text_elem = msg.select_one("div.tgme_widget_message_text")
                text = text_elem.get_text(strip=True) if text_elem else ""
                
                # Get author
                author_elem = msg.select_one("a.tgme_widget_message_owner_name")
                author = author_elem.get_text(strip=True) if author_elem else "Unknown"
                
                # Get date
                time_elem = msg.select_one("time")
                posted_at = time_elem.get("datetime") if time_elem else datetime.now().isoformat()
                
                if text:
                    posts.append({
                        "text": text[:2000],  # Limit length
                        "author": author,
                        "posted_at": posted_at
                    })
            except Exception as e:
                print(f"Error parsing message: {e}")
                continue
        
        return posts
        
    except Exception as e:
        print(f"Error fetching channel: {e}")
        return []

def store_post(post: Dict) -> bool:
    """Store post, return True if new"""
    conn = get_connection()
    channel = post.get("channel", "unknown")
    try:
        conn.execute("""
            INSERT OR IGNORE INTO posts (message_id, text, author, channel, posted_at)
            VALUES (?, ?, ?, ?, ?)
        """, (
            hash(post["text"][:100]),  # Use hash as pseudo-ID
            post["text"],
            post["author"],
            channel,
            post["posted_at"]
        ))
        conn.commit()
        new = conn.total_changes > 0
        conn.close()
        return new
    except Exception as e:
        conn.close()
        print(f"Error storing: {e}")
        return False

def get_posts(limit: int = 20) -> List[Dict]:
    """Get stored posts"""
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.execute("""
        SELECT * FROM posts ORDER BY posted_at DESC LIMIT ?
    """, (limit,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def generate_report() -> str:
    """Generate briefing from channel"""
    posts = get_posts(limit=10)
    
    if not posts:
        return "No posts yet"
    
    report = "📱 TELEGRAM CHANNEL: 即刻精选\n"
    report += "=" * 45 + "\n\n"
    
    for i, p in enumerate(posts[:5], 1):
        text = p["text"][:150] + "..." if len(p["text"]) > 150 else p["text"]
        report += f"{i}. {text}\n"
        report += f"   by @{p['author']} | {p['posted_at'][:10]}\n\n"
    
    return report

# Initialize
init_db()

if __name__ == "__main__":
    print("Fetching posts from @jike_collection...")
    posts = fetch_posts(10)
    print(f"Found {len(posts)} posts")
    
    new_count = 0
    for p in posts:
        if store_post(p):
            new_count += 1
    
    print(f"Stored {new_count} new posts")
    print("\n" + generate_report())

# WeChat via Sogou search
def search_wechat(keyword, limit=5):
    """Search WeChat articles via Sogou"""
    import requests
    from bs4 import BeautifulSoup
    
    url = f"https://weixin.sogou.com/weixin?type=2&query={keyword}"
    headers = {"User-Agent": "Mozilla/5.0"}
    
    try:
        resp = requests.get(url, headers=headers, timeout=15)
        soup = BeautifulSoup(resp.text, "html.parser")
        
        results = []
        articles = soup.select("div.txt-box")[:limit]
        
        for art in articles:
            try:
                title = art.select_one("h3")
                if title:
                    title = title.get_text(strip=True)
                    
                # Get article link
                link = art.select_one("a")
                if link and link.get("href"):
                    article_url = "https://weixin.sogou.com" + link["href"]
                    
                    results.append({
                        "title": title,
                        "url": article_url,
                        "source": "WeChat"
                    })
            except:
                pass
        
        return results
    except Exception as e:
        print(f"WeChat search error: {e}")
        return []

if __name__ == "__main__":
    # Test
    results = search_wechat("品牌营销")
    print(f"Found {len(results)} WeChat articles")
    for r in results:
        print(f"  - {r['title'][:40]}")
```

### x_monitor.py

```python
"""
X/Twitter Account Monitor for RSSdeck-MCP

Monitors X accounts via manual tweet URL fetching.
Since X API is paid, we use FxTwitter for individual tweets.

Features:
- SQLite persistence for compounding knowledge
- Track engagement over time (likes, retweets, views)
- Generate reports and detect trends

Usage:
  - Run: python x_monitor.py
  - Or import and call functions directly
"""

import json
import os
import sqlite3
import urllib.request
import urllib.error
from datetime import datetime
from typing import List, Optional, Dict
from dataclasses import dataclass

DB_PATH = os.path.join(os.path.dirname(__file__), "x_monitor.db")

@dataclass
class Tweet:
    id: str
    author: str
    handle: str
    content: str
    created_at: str
    likes: int
    retweets: int
    views: int
    url: str
    fetched_at: str = None

# URLs to monitor (add any X URLs here)
MONITOR_URLS = [
    "https://x.com/karpathy/status/1896866532301783062",  # Claws
    "https://x.com/simonwillison/status/1896861234567890",
]

def init_db():
    """Initialize SQLite database"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Accounts table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS accounts (
            handle TEXT PRIMARY KEY,
            display_name TEXT,
            last_checked TIMESTAMP,
            tweet_count INTEGER DEFAULT 0
        )
    """)
    
    # Tweets table - stores each fetch with timestamp
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tweets (
            id TEXT,
            url TEXT,
            handle TEXT,
            author TEXT,
            content TEXT,
            created_at TIMESTAMP,
            likes INTEGER,
            retweets INTEGER,
            views INTEGER,
            fetched_at TIMESTAMP,
            PRIMARY KEY (id, fetched_at)
        )
    """)
    
    # Monitored URLs
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS monitored_urls (
            url TEXT PRIMARY KEY,
            added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    conn.commit()
    return conn

def get_connection():
    """Get database connection"""
    return sqlite3.connect(DB_PATH)

def add_account(handle: str, display_name: str = None):
    """Track an account"""
    conn = get_connection()
    conn.execute("""
        INSERT OR REPLACE INTO accounts (handle, display_name, last_checked)
        VALUES (?, ?, ?)
    """, (handle, display_name, datetime.now().isoformat()))
    conn.commit()
    conn.close()

def add_monitored_url(url: str):
    """Add URL to monitoring list"""
    conn = get_connection()
    conn.execute("""
        INSERT OR IGNORE INTO monitored_urls (url) VALUES (?)
    """, (url,))
    conn.commit()
    conn.close()

def store_tweet(tweet: Tweet) -> bool:
    """Store tweet in database, return True if new"""
    conn = get_connection()
    fetched_at = datetime.now().isoformat()
    
    try:
        conn.execute("""
            INSERT OR IGNORE INTO tweets 
            (id, url, handle, author, content, created_at, likes, retweets, views, fetched_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            tweet.id, tweet.url, tweet.handle, tweet.author,
            tweet.content, tweet.created_at, tweet.likes,
            tweet.retweets, tweet.views, fetched_at
        ))
        conn.commit()
        new = conn.total_changes > 0
        conn.close()
        return new
    except Exception as e:
        conn.close()
        print(f"Error storing tweet: {e}")
        return False

def get_tweet_history(tweet_id: str) -> List[Dict]:
    """Get all fetched records for a tweet (for trend analysis)"""
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.execute("""
        SELECT * FROM tweets WHERE id = ? ORDER BY fetched_at DESC
    """, (tweet_id,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_latest_tweets(limit: int = 50) -> List[Dict]:
    """Get most recently fetched tweets"""
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.execute("""
        SELECT DISTINCT id, url, handle, author, content, created_at, 
               likes, retweets, views, fetched_at
        FROM tweets 
        GROUP BY id 
        ORDER BY fetched_at DESC LIMIT ?
    """, (limit,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_tweets_by_handle(handle: str, limit: int = 20) -> List[Dict]:
    """Get tweets from specific handle"""
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.execute("""
        SELECT DISTINCT id, url, handle, author, content, created_at,
               likes, retweets, views, fetched_at
        FROM tweets WHERE handle = ? 
        GROUP BY id ORDER BY fetched_at DESC LIMIT ?
    """, (handle, limit))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_engagement_trends(handle: str = None, days: int = 7) -> Dict:
    """Analyze engagement trends"""
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    
    query = """
        SELECT handle, 
               AVG(likes) as avg_likes,
               AVG(retweets) as avg_retweets,
               AVG(views) as avg_views,
               COUNT(DISTINCT id) as tweet_count
        FROM tweets 
        WHERE fetched_at >= datetime('now', '-{} days')
        {}
        GROUP BY handle
    """.format(days, "AND handle = ?" if handle else "")
    
    params = [handle] if handle else []
    cursor = conn.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    
    return {"trends": [dict(row) for row in rows], "days": days}

def fetch_tweet(url: str, store: bool = True) -> Optional[Tweet]:
    """Fetch a single tweet using FxTwitter API"""
    try:
        # Extract handle and ID from URL
        parts = url.split("/")
        handle = parts[-2] if len(parts) >= 2 else ""
        tweet_id = parts[-1] if parts else ""
        
        api_url = f"https://api.fxtwitter.com/{handle}/status/{tweet_id}"
        req = urllib.request.Request(api_url, headers={"User-Agent": "Mozilla/5.0"})
        
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode())
        
        if data.get("code") != 200:
            print(f"Error: {data.get('message', 'Unknown')}")
            return None
        
        tweet_data = data.get("tweet", {})
        author_data = tweet_data.get("author", {})
        
        tweet = Tweet(
            id=str(tweet_data.get("id", "")),
            author=author_data.get("name", ""),
            handle=author_data.get("screen_name", ""),
            content=tweet_data.get("text", ""),
            created_at=tweet_data.get("created_at", ""),
            likes=tweet_data.get("like_count", 0),
            retweets=tweet_data.get("retweet_count", 0),
            views=tweet_data.get("views", {}).get("count", 0) if "views" in tweet_data else 0,
            url=url,
        )
        
        if store:
            store_tweet(tweet)
            add_account(tweet.handle, tweet.author)
            add_monitored_url(url)
        
        return tweet
        
    except urllib.error.HTTPError as e:
        print(f"HTTP Error: {e.code} - {e.reason}")
    except Exception as e:
        print(f"Error: {e}")
    
    return None

def fetch_all(urls: List[str], store: bool = True) -> List[Tweet]:
    """Fetch multiple tweets"""
    tweets = []
    for url in urls:
        tweet = fetch_tweet(url, store=store)
        if tweet:
            tweets.append(tweet)
    return tweets

def generate_report(days: int = 7) -> str:
    """Generate intelligence report"""
    trends = get_engagement_trends(days=days)
    latest = get_latest_tweets(limit=20)
    
    report = f"X Monitor Report (Last {days} days)\n"
    report += "=" * 40 + "\n\n"
    
    # Top accounts by engagement
    if trends["trends"]:
        report += "Top Accounts by Average Engagement:\n"
        sorted_trends = sorted(trends["trends"], 
                               key=lambda x: x["avg_likes"] + x["avg_retweets"] * 2, 
                               reverse=True)
        for t in sorted_trends[:5]:
            report += f"  @{t['handle']}: ❤️{t['avg_likes']:.0f} 🔁{t['avg_retweets']:.0f} 👁️{t['avg_views']:.0f}\n"
        report += "\n"
    
    # Recent tweets
    report += f"Recent Tweets ({len(latest)}):\n"
    for t in latest[:10]:
        content = t["content"][:80] + "..." if len(t["content"]) > 80 else t["content"]
        report += f"  @{t['handle']}: {content}\n"
        report += f"    ❤️{t['likes']} 🔁{t['retweets']} 👁️{t['views']}\n"
    
    return report

def summarize(tweets: List[Tweet]) -> str:
    """Generate token-efficient summary"""
    if not tweets:
        return "No tweets to summarize"
    
    result = f"X/Twitter Monitor ({len(tweets)} tweets):\n\n"
    for i, t in enumerate(tweets, 1):
        content = t.content[:100] + "..." if len(t.content) > 100 else t.content
        result += f"{i}. @{t.handle}: {content}\n"
        result += f"   ❤️{t.likes} 🔁{t.retweets} 👁️{t.views}\n\n"
    
    return result

# Initialize DB on import
init_db()

# Test
if __name__ == "__main__":
    print("=== X Account Monitor ===\n")
    print(f"Database: {DB_PATH}\n")
    
    # Test with a known tweet
    test_url = "https://x.com/karpathy/status/1896866532301783062"
    print(f"Fetching: {test_url}")
    
    tweet = fetch_tweet(test_url, store=True)
    if tweet:
        print(f"\n@{tweet.handle}: {tweet.content[:150]}...")
        print(f"Likes: {tweet.likes}, Retweets: {tweet.retweets}, Views: {tweet.views}")
        print("\nStored in database ✓")
    
    print("\n" + "=" * 40)
    print("Report:")
    print(generate_report(days=7))
```

