---
name: token-panel-ultimate
version: 2.1.1
description: "Know exactly where your AI tokens go. Multi-provider tracking, budget alerts, and a REST API—all in one dashboard."
metadata:
  openclaw:
    owner: kn7623hrcwt6rg73a67xw3wyx580asdw
    category: monitoring
    tags:
      - tokens
      - usage
      - budget
      - anthropic
      - openai
      - gemini
      - manus
      - dashboard
    license: MIT
    notes:
      security: "Runs a local REST API on localhost:8765 for usage tracking. SQLite database stored locally. Reads provider usage from local transcripts and official APIs using your existing credentials. No external data sharing, no cloud dependencies. Systemd service runs as your user, not root."
---

# Token Panel Ultimate

**One dashboard for every token you spend.** Anthropic, Gemini, OpenAI, Manus—tracked, stored, and queryable before the bill arrives.

## Why This Exists

You've checked your Anthropic console, squinted at the OpenAI dashboard, opened a Gemini tab, and still weren't sure where last Tuesday's $14 went. Token Panel Ultimate puts all four providers in one place so the answer is always one query away.

## What It Does

- **Multi-Provider Tracking** — Anthropic, Gemini, OpenAI, and Manus in a single SQLite database
- **Budget Alerts** — Set monthly limits per provider. Get warned before you overspend, not after
- **REST API** — Query usage programmatically on port 8765. Plug it into your own scripts or dashboards
- **Transcript Parsing** — Automatically extracts token counts from OpenClaw session transcripts
- **Zero Dependencies** — SQLite storage. No Postgres, no Redis, no cloud account required
- **Runs as a Daemon** — Systemd service keeps it alive in the background

## Quick Start

```bash
pip install -r requirements.txt
python3 api.py
```

## Architecture

```
OpenClaw Plugin → Budget Collector API → SQLite DB
                        ↓
                Transcripts / Anthropic API / Manus Tracker
```

## API Endpoints

| Method | Path              | Description                  |
|--------|-------------------|------------------------------|
| GET    | /usage            | All provider usage           |
| GET    | /usage/:provider  | Usage for a single provider  |
| GET    | /budget           | Current budget limits        |
| POST   | /budget           | Set or update budget limits  |

*Clone it. Fork it. Break it. Make it yours.*

👉 Explore the full project: [github.com/globalcaos/clawdbot-moltbot-openclaw](https://github.com/globalcaos/clawdbot-moltbot-openclaw)

## [Additional Markdown]

### BUDGET_README.md

# Budget Collector

Standalone service for tracking AI provider usage and costs.

**Location:** `~/src/budget-collector/`

## Features

- 📊 Track usage from multiple providers (Anthropic, Gemini, Manus, OpenAI)
- 💰 Set monthly budgets with alerts
- 📁 Parse OpenClaw transcripts for usage data
- 🔌 REST API for OpenClaw plugin integration
- 🗄️ SQLite database (no external dependencies)

## Architecture

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────┐
│ OpenClaw Plugin │────▶│ Budget Collector │────▶│ SQLite DB   │
│ (read-only)     │     │ API (port 8765)  │     │ budget.db   │
└─────────────────┘     └──────────────────┘     └─────────────┘
                               │
                    ┌──────────┼──────────┐
                    ▼          ▼          ▼
              Transcripts   Anthropic    Manus
              (local)       Usage API    Tracker
```

## Quick Start

```bash
# Install dependencies
cd ~/src/budget-collector
pip install -r requirements.txt

# Initialize database with default budgets
python collector.py --init-budgets

# Run collector once
python collector.py

# Start API server
uvicorn api:app --port 8765
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/status` | GET | Overall budget status (for agent) |
| `/budgets` | GET | All budget configurations |
| `/budgets` | POST | Set/update a budget |
| `/usage` | POST | Record a usage event |
| `/manus/task` | POST | Record Manus task |
| `/summary/monthly` | GET | Monthly usage summary |
| `/summary/daily/{provider}` | GET | Daily breakdown |

## Configuration

### Environment Variables

```bash
# Optional - for direct API access
export ANTHROPIC_ADMIN_API_KEY="sk-admin-..."
export MANUS_API_KEY="..."
export GOOGLE_API_KEY="..."
```

### Default Budgets

```python
anthropic: $100/month
gemini: $50/month
manus: 500 credits/month
openai: $50/month
```

## Systemd Service

```bash
# Install service
sudo cp budget-collector.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable budget-collector
sudo systemctl start budget-collector

# Check status
sudo systemctl status budget-collector
```

## Database Location

`~/.openclaw/data/budget.db`

## Usage from OpenClaw

The API returns status in agent-friendly format:

```bash
curl http://localhost:8765/status
```

```json
{
  "overall": "ok",
  "summary": "anthropic=45% ($45.00/$100.00) | manus=60% (300/500 credits)",
  "alerts": [],
  "budgets": [...]
}
```

## Files

```
~/src/budget-collector/
├── api.py              # FastAPI server
├── collector.py        # Collection daemon
├── db.py               # SQLite database
├── parsers/
│   ├── anthropic.py    # Anthropic Usage API
│   ├── gemini.py       # Gemini cost calculator
│   ├── manus.py        # Manus task tracker
│   └── transcript.py   # OpenClaw log parser
├── requirements.txt
├── budget-collector.service
└── README.md
```

## Independence from OpenClaw

This service is **completely standalone**:
- Own codebase in `~/src/budget-collector/`
- Own SQLite database
- Own systemd service
- No modifications to OpenClaw core
- Survives OpenClaw updates/merges

OpenClaw integration is via a read-only plugin that queries this API.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "globalcaos",
  "slug": "token-panel-ultimate",
  "displayName": "Token Panel Ultimate",
  "latest": {
    "version": "2.1.1",
    "publishedAt": 1771659218719,
    "commit": "https://github.com/openclaw/skills/commit/c80b7a8ccc65f41c72e942eebf05f9b58d95eb03"
  },
  "history": [
    {
      "version": "1.0.8",
      "publishedAt": 1771022820483,
      "commit": "https://github.com/openclaw/skills/commit/ef2a84418b9869912d0eaa8c02cd87be67a2b882"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1770649135859,
      "commit": "https://github.com/openclaw/skills/commit/a938f93383d76f3fec2255a7a53c11bd62137095"
    },
    {
      "version": "1.0.5",
      "publishedAt": 1770593368252,
      "commit": "https://github.com/openclaw/skills/commit/19cf90ae79ab96421ba1eb9cd3969421eeab069c"
    },
    {
      "version": "1.0.4",
      "publishedAt": 1770593239868,
      "commit": "https://github.com/openclaw/skills/commit/092287edc23bcc21a3b4db7951008570df670009"
    }
  ]
}
```

### api.py

```python
"""
Budget Collector HTTP API

Exposes endpoints for OpenClaw plugin to query budget data.
Run with: uvicorn api:app --port 8765
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime
from typing import Optional
import db

app = FastAPI(
    title="Budget Collector API",
    description="Track AI provider usage and budgets",
    version="1.0.0",
)

# Allow OpenClaw to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================================
# Models
# ============================================================================

class UsageRecord(BaseModel):
    provider: str
    model: str
    input_tokens: int
    output_tokens: int
    cost_usd: float = 0
    session_key: Optional[str] = None
    cache_read_tokens: int = 0
    cache_write_tokens: int = 0

class ManusTask(BaseModel):
    task_id: str
    credits_used: int
    status: str = "completed"
    description: Optional[str] = None

class BudgetConfig(BaseModel):
    provider: str
    monthly_limit: float
    alert_threshold: float = 0.8


# ============================================================================
# Endpoints
# ============================================================================

@app.get("/")
def root():
    return {"status": "ok", "service": "budget-collector"}


@app.get("/health")
def health():
    return {"status": "healthy", "timestamp": datetime.utcnow().isoformat()}


# --- Usage Recording ---

@app.post("/usage")
def record_usage(record: UsageRecord):
    """Record a usage event from any provider."""
    conn = db.get_connection()
    db.record_usage(
        conn,
        provider=record.provider,
        model=record.model,
        input_tokens=record.input_tokens,
        output_tokens=record.output_tokens,
        cost_usd=record.cost_usd,
        session_key=record.session_key,
        cache_read=record.cache_read_tokens,
        cache_write=record.cache_write_tokens,
    )
    return {"status": "recorded"}


@app.post("/manus/task")
def record_manus_task(task: ManusTask):
    """Record a Manus task completion."""
    conn = db.get_connection()
    db.record_manus_task(
        conn,
        task_id=task.task_id,
        credits_used=task.credits_used,
        status=task.status,
        description=task.description,
    )
    return {"status": "recorded"}


# --- Budget Management ---

@app.post("/budgets")
def set_budget(config: BudgetConfig):
    """Set or update a monthly budget."""
    conn = db.get_connection()
    db.set_budget(conn, config.provider, config.monthly_limit, config.alert_threshold)
    return {"status": "updated"}


@app.get("/budgets")
def get_budgets():
    """Get current budget status for all providers."""
    conn = db.get_connection()
    return {"budgets": db.get_budget_status(conn)}


@app.get("/budgets/{provider}")
def get_budget(provider: str):
    """Get budget for a specific provider."""
    conn = db.get_connection()
    budget = db.get_budget(conn, provider)
    if not budget:
        raise HTTPException(status_code=404, detail=f"No budget set for {provider}")
    return budget


# --- Queries ---

@app.get("/summary/monthly")
def get_monthly_summary(year: int = None, month: int = None):
    """Get monthly usage summary."""
    now = datetime.utcnow()
    year = year or now.year
    month = month or now.month
    
    conn = db.get_connection()
    return {
        "year": year,
        "month": month,
        "providers": db.get_monthly_summary(conn, year, month),
    }


@app.get("/summary/daily/{provider}")
def get_daily_breakdown(provider: str, days: int = 30):
    """Get daily breakdown for a provider."""
    conn = db.get_connection()
    return {
        "provider": provider,
        "days": db.get_daily_breakdown(conn, provider, days),
    }


@app.get("/status")
def get_status():
    """Get overall budget status (for agent system prompt)."""
    conn = db.get_connection()
    budgets = db.get_budget_status(conn)
    
    # Build status string for agent
    alerts = []
    status_parts = []
    
    for b in budgets:
        provider = b["provider"]
        pct = b["percent"]
        status = b["status"]
        
        if provider == "manus":
            status_parts.append(f"{provider}={pct:.0f}% ({b['used']}/{b['limit']} credits)")
        else:
            status_parts.append(f"{provider}={pct:.0f}% (${b['used']:.2f}/${b['limit']:.2f})")
        
        if status == "critical":
            alerts.append(f"🔴 CRITICAL: {provider} at {pct:.0f}%")
        elif status == "warning":
            alerts.append(f"🟠 WARNING: {provider} at {pct:.0f}%")
    
    overall = "critical" if any(b["status"] == "critical" for b in budgets) else \
              "warning" if any(b["status"] == "warning" for b in budgets) else "ok"
    
    return {
        "overall": overall,
        "summary": " | ".join(status_parts),
        "alerts": alerts,
        "budgets": budgets,
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8765)
```

### collector.py

```python
#!/usr/bin/env python3
"""
Budget Collector Daemon

Periodically collects usage data from:
1. OpenClaw transcript files (local)
2. Anthropic Usage API (if configured)
3. Manus task tracking (manual + polling)

Run with: python collector.py
Or as service: systemctl start budget-collector
"""

import asyncio
import argparse
import logging
from datetime import datetime, timedelta
from pathlib import Path

import db
from parsers.transcript import TranscriptParser
from parsers.anthropic import AnthropicParser
from parsers.manus import ManusParser
from parsers.gemini import GeminiParser

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger("budget-collector")


class BudgetCollector:
    """Main collector daemon."""
    
    def __init__(self):
        self.conn = db.get_connection()
        self.transcript_parser = TranscriptParser()
        self.anthropic_parser = AnthropicParser()
        self.manus_parser = ManusParser()
        self.gemini_parser = GeminiParser()
        
        # Track last scan time
        self.last_scan = None
        self.state_file = Path.home() / ".openclaw" / "data" / "collector-state.json"
    
    def scan_transcripts(self):
        """Scan OpenClaw transcripts for new usage data."""
        logger.info("Scanning transcripts...")
        
        # Only scan files modified since last scan
        since = self.last_scan
        count = 0
        
        for usage in self.transcript_parser.scan_all_sessions(since=since):
            # Calculate cost if not present
            if usage.get("cost_usd", 0) == 0:
                if usage["provider"] == "anthropic":
                    usage["cost_usd"] = self.anthropic_parser.calculate_cost(
                        usage["model"],
                        usage["input_tokens"],
                        usage["output_tokens"],
                        usage.get("cache_read_tokens", 0),
                        usage.get("cache_write_tokens", 0),
                    )
                elif usage["provider"] == "gemini":
                    usage["cost_usd"] = self.gemini_parser.calculate_cost(
                        usage["model"],
                        usage["input_tokens"],
                        usage["output_tokens"],
                    )
            
            # Record to database
            db.record_usage(
                self.conn,
                provider=usage["provider"],
                model=usage["model"],
                input_tokens=usage["input_tokens"],
                output_tokens=usage["output_tokens"],
                cost_usd=usage.get("cost_usd", 0),
                cache_read=usage.get("cache_read_tokens", 0),
                cache_write=usage.get("cache_write_tokens", 0),
                recorded_at=usage.get("timestamp"),
            )
            count += 1
        
        logger.info(f"Recorded {count} usage events from transcripts")
        self.last_scan = datetime.utcnow()
        return count
    
    async def fetch_anthropic_usage(self, days: int = 1):
        """Fetch usage from Anthropic API."""
        if not self.anthropic_parser.is_configured():
            logger.info("Anthropic API not configured, skipping")
            return 0
        
        logger.info(f"Fetching Anthropic usage for last {days} days...")
        count = 0
        
        for i in range(days):
            date = datetime.utcnow() - timedelta(days=i)
            records = await self.anthropic_parser.fetch_daily_usage(date)
            
            for record in records:
                cost = self.anthropic_parser.calculate_cost(
                    record["model"],
                    record["input_tokens"],
                    record["output_tokens"],
                    record.get("cache_read_tokens", 0),
                    record.get("cache_write_tokens", 0),
                )
                
                db.record_usage(
                    self.conn,
                    provider="anthropic",
                    model=record["model"],
                    input_tokens=record["input_tokens"],
                    output_tokens=record["output_tokens"],
                    cost_usd=cost,
                    cache_read=record.get("cache_read_tokens", 0),
                    cache_write=record.get("cache_write_tokens", 0),
                    recorded_at=datetime.fromisoformat(record["date"]),
                )
                count += 1
        
        logger.info(f"Recorded {count} Anthropic usage records")
        return count
    
    def print_status(self):
        """Print current budget status."""
        budgets = db.get_budget_status(self.conn)
        
        print("\n" + "=" * 60)
        print("BUDGET STATUS")
        print("=" * 60)
        
        for b in budgets:
            status_icon = "🔴" if b["status"] == "critical" else \
                         "🟠" if b["status"] == "warning" else "🟢"
            
            if b["provider"] == "manus":
                print(f"{status_icon} {b['provider']:12} {b['percent']:5.1f}% | "
                      f"{b['used']:>6} / {b['limit']:>6} credits | "
                      f"remaining: {b['remaining']}")
            else:
                print(f"{status_icon} {b['provider']:12} {b['percent']:5.1f}% | "
                      f"${b['used']:>7.2f} / ${b['limit']:>7.2f} | "
                      f"remaining: ${b['remaining']:.2f}")
        
        print("=" * 60 + "\n")
    
    async def run_once(self):
        """Run a single collection cycle."""
        logger.info("Starting collection cycle...")
        
        # Scan local transcripts
        self.scan_transcripts()
        
        # Fetch from APIs if configured
        await self.fetch_anthropic_usage(days=1)
        
        # Print status
        self.print_status()
        
        logger.info("Collection cycle complete")
    
    async def run_daemon(self, interval_minutes: int = 30):
        """Run as a daemon, collecting periodically."""
        logger.info(f"Starting daemon (interval: {interval_minutes} min)")
        
        while True:
            try:
                await self.run_once()
            except Exception as e:
                logger.error(f"Collection error: {e}")
            
            await asyncio.sleep(interval_minutes * 60)


def main():
    parser = argparse.ArgumentParser(description="Budget Collector")
    parser.add_argument("--daemon", action="store_true", help="Run as daemon")
    parser.add_argument("--interval", type=int, default=30, help="Daemon interval (minutes)")
    parser.add_argument("--init-budgets", action="store_true", help="Initialize default budgets")
    args = parser.parse_args()
    
    collector = BudgetCollector()
    
    if args.init_budgets:
        logger.info("Initializing default budgets...")
        db.set_budget(collector.conn, "anthropic", 100.0, 0.8)
        db.set_budget(collector.conn, "gemini", 50.0, 0.8)
        db.set_budget(collector.conn, "manus", 500, 0.8)
        db.set_budget(collector.conn, "openai", 50.0, 0.8)
        logger.info("Default budgets set")
    
    if args.daemon:
        asyncio.run(collector.run_daemon(args.interval))
    else:
        asyncio.run(collector.run_once())


if __name__ == "__main__":
    main()
```

### db.py

```python
"""
Budget Collector - SQLite Database Schema

Stores usage data from multiple AI providers:
- Anthropic (Claude)
- Manus AI
- Google Gemini
"""

import sqlite3
from pathlib import Path
from datetime import datetime
from typing import Optional
import json

DEFAULT_DB_PATH = Path.home() / ".openclaw" / "data" / "budget.db"


def get_connection(db_path: Optional[Path] = None) -> sqlite3.Connection:
    """Get a database connection, creating tables if needed."""
    path = db_path or DEFAULT_DB_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    
    conn = sqlite3.connect(str(path))
    conn.row_factory = sqlite3.Row
    _init_schema(conn)
    return conn


def _init_schema(conn: sqlite3.Connection):
    """Initialize database schema."""
    conn.executescript("""
        -- Provider usage records (tokens, costs)
        CREATE TABLE IF NOT EXISTS usage_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            provider TEXT NOT NULL,           -- 'anthropic', 'gemini', 'openai'
            model TEXT,                       -- 'claude-opus-4', 'gemini-2.5-pro', etc.
            session_key TEXT,                 -- OpenClaw session identifier
            input_tokens INTEGER DEFAULT 0,
            output_tokens INTEGER DEFAULT 0,
            cache_read_tokens INTEGER DEFAULT 0,
            cache_write_tokens INTEGER DEFAULT 0,
            cost_usd REAL DEFAULT 0,
            recorded_at TEXT NOT NULL,        -- ISO timestamp
            metadata TEXT,                    -- JSON for extra fields
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        
        CREATE INDEX IF NOT EXISTS idx_usage_provider ON usage_records(provider);
        CREATE INDEX IF NOT EXISTS idx_usage_recorded ON usage_records(recorded_at);
        CREATE INDEX IF NOT EXISTS idx_usage_session ON usage_records(session_key);
        
        -- Manus task records (credit-based)
        CREATE TABLE IF NOT EXISTS manus_tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_id TEXT UNIQUE NOT NULL,
            credits_used INTEGER NOT NULL,
            status TEXT,                      -- 'completed', 'error', 'running'
            description TEXT,
            started_at TEXT,
            completed_at TEXT,
            metadata TEXT,                    -- JSON for extra fields
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        
        CREATE INDEX IF NOT EXISTS idx_manus_task ON manus_tasks(task_id);
        CREATE INDEX IF NOT EXISTS idx_manus_completed ON manus_tasks(completed_at);
        
        -- Budget configuration
        CREATE TABLE IF NOT EXISTS budgets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            provider TEXT UNIQUE NOT NULL,
            monthly_limit REAL,               -- USD for tokens, credits for Manus
            alert_threshold REAL DEFAULT 0.8, -- Alert at 80%
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        
        -- Daily aggregates (for fast dashboard queries)
        CREATE TABLE IF NOT EXISTS daily_summary (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,               -- YYYY-MM-DD
            provider TEXT NOT NULL,
            total_input_tokens INTEGER DEFAULT 0,
            total_output_tokens INTEGER DEFAULT 0,
            total_cost_usd REAL DEFAULT 0,
            total_credits INTEGER DEFAULT 0,  -- For Manus
            request_count INTEGER DEFAULT 0,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(date, provider)
        );
        
        CREATE INDEX IF NOT EXISTS idx_daily_date ON daily_summary(date);
    """)
    conn.commit()


# ============================================================================
# Usage Records (Anthropic, Gemini, OpenAI)
# ============================================================================

def record_usage(
    conn: sqlite3.Connection,
    provider: str,
    model: str,
    input_tokens: int,
    output_tokens: int,
    cost_usd: float = 0,
    session_key: str = None,
    cache_read: int = 0,
    cache_write: int = 0,
    metadata: dict = None,
    recorded_at: datetime = None,
):
    """Record a usage event from a provider."""
    ts = (recorded_at or datetime.utcnow()).isoformat()
    conn.execute("""
        INSERT INTO usage_records 
        (provider, model, session_key, input_tokens, output_tokens, 
         cache_read_tokens, cache_write_tokens, cost_usd, recorded_at, metadata)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        provider, model, session_key, input_tokens, output_tokens,
        cache_read, cache_write, cost_usd, ts,
        json.dumps(metadata) if metadata else None
    ))
    conn.commit()
    
    # Update daily summary
    date = ts[:10]
    conn.execute("""
        INSERT INTO daily_summary (date, provider, total_input_tokens, total_output_tokens, total_cost_usd, request_count)
        VALUES (?, ?, ?, ?, ?, 1)
        ON CONFLICT(date, provider) DO UPDATE SET
            total_input_tokens = total_input_tokens + excluded.total_input_tokens,
            total_output_tokens = total_output_tokens + excluded.total_output_tokens,
            total_cost_usd = total_cost_usd + excluded.total_cost_usd,
            request_count = request_count + 1
    """, (date, provider, input_tokens, output_tokens, cost_usd))
    conn.commit()


# ============================================================================
# Manus Tasks
# ============================================================================

def record_manus_task(
    conn: sqlite3.Connection,
    task_id: str,
    credits_used: int,
    status: str = "completed",
    description: str = None,
    started_at: datetime = None,
    completed_at: datetime = None,
    metadata: dict = None,
):
    """Record a Manus task completion."""
    now = datetime.utcnow().isoformat()
    conn.execute("""
        INSERT INTO manus_tasks (task_id, credits_used, status, description, started_at, completed_at, metadata)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(task_id) DO UPDATE SET
            credits_used = excluded.credits_used,
            status = excluded.status,
            completed_at = excluded.completed_at
    """, (
        task_id, credits_used, status, description,
        started_at.isoformat() if started_at else None,
        (completed_at or datetime.utcnow()).isoformat(),
        json.dumps(metadata) if metadata else None
    ))
    conn.commit()
    
    # Update daily summary
    date = now[:10]
    conn.execute("""
        INSERT INTO daily_summary (date, provider, total_credits, request_count)
        VALUES (?, 'manus', ?, 1)
        ON CONFLICT(date, provider) DO UPDATE SET
            total_credits = total_credits + excluded.total_credits,
            request_count = request_count + 1
    """, (date, credits_used))
    conn.commit()


# ============================================================================
# Budget Management
# ============================================================================

def set_budget(conn: sqlite3.Connection, provider: str, monthly_limit: float, alert_threshold: float = 0.8):
    """Set or update a monthly budget for a provider."""
    conn.execute("""
        INSERT INTO budgets (provider, monthly_limit, alert_threshold, updated_at)
        VALUES (?, ?, ?, CURRENT_TIMESTAMP)
        ON CONFLICT(provider) DO UPDATE SET
            monthly_limit = excluded.monthly_limit,
            alert_threshold = excluded.alert_threshold,
            updated_at = CURRENT_TIMESTAMP
    """, (provider, monthly_limit, alert_threshold))
    conn.commit()


def get_budget(conn: sqlite3.Connection, provider: str) -> Optional[dict]:
    """Get budget for a provider."""
    row = conn.execute(
        "SELECT * FROM budgets WHERE provider = ?", (provider,)
    ).fetchone()
    return dict(row) if row else None


# ============================================================================
# Queries
# ============================================================================

def get_monthly_summary(conn: sqlite3.Connection, year: int, month: int) -> list[dict]:
    """Get summary for a specific month."""
    date_prefix = f"{year:04d}-{month:02d}"
    rows = conn.execute("""
        SELECT 
            provider,
            SUM(total_input_tokens) as input_tokens,
            SUM(total_output_tokens) as output_tokens,
            SUM(total_cost_usd) as cost_usd,
            SUM(total_credits) as credits,
            SUM(request_count) as requests
        FROM daily_summary
        WHERE date LIKE ?
        GROUP BY provider
    """, (f"{date_prefix}%",)).fetchall()
    return [dict(r) for r in rows]


def get_daily_breakdown(conn: sqlite3.Connection, provider: str, days: int = 30) -> list[dict]:
    """Get daily breakdown for a provider."""
    rows = conn.execute("""
        SELECT * FROM daily_summary
        WHERE provider = ?
        ORDER BY date DESC
        LIMIT ?
    """, (provider, days)).fetchall()
    return [dict(r) for r in rows]


def get_budget_status(conn: sqlite3.Connection) -> list[dict]:
    """Get current budget status for all providers."""
    now = datetime.utcnow()
    year, month = now.year, now.month
    
    results = []
    for budget in conn.execute("SELECT * FROM budgets").fetchall():
        budget = dict(budget)
        provider = budget["provider"]
        
        # Get month-to-date usage
        summary = conn.execute("""
            SELECT 
                SUM(total_cost_usd) as cost_usd,
                SUM(total_credits) as credits
            FROM daily_summary
            WHERE provider = ? AND date LIKE ?
        """, (provider, f"{year:04d}-{month:02d}%")).fetchone()
        
        if provider == "manus":
            used = (summary["credits"] or 0) if summary else 0
        else:
            used = (summary["cost_usd"] or 0) if summary else 0
        
        limit = budget["monthly_limit"] or 0
        pct = (used / limit * 100) if limit > 0 else 0
        
        results.append({
            "provider": provider,
            "limit": limit,
            "used": used,
            "remaining": max(0, limit - used),
            "percent": round(pct, 1),
            "status": "critical" if pct >= 100 else "warning" if pct >= budget["alert_threshold"] * 100 else "ok",
            "alert_threshold": budget["alert_threshold"],
        })
    
    return results


if __name__ == "__main__":
    # Test the database
    conn = get_connection()
    print("Database initialized at:", DEFAULT_DB_PATH)
    
    # Set some test budgets
    set_budget(conn, "anthropic", 100.0)
    set_budget(conn, "manus", 500)
    set_budget(conn, "gemini", 50.0)
    
    print("Budgets:", get_budget_status(conn))
```

### package.json

```json
{
  "name": "token-panel-ultimate",
  "version": "1.0.8",
  "description": "Track AI usage across Claude Max, ChatGPT, Gemini & Manus in one OpenClaw dashboard. 5-hour/7-day rolling windows, per-model rate limits, credit balances, reset times. Webchat widget overlay. Never hit rate limits by surprise.",
  "keywords": [
    "api-usage",
    "budget",
    "chatgpt",
    "claude-max",
    "cost-tracking",
    "dashboard",
    "gemini",
    "manus",
    "openai",
    "openclaw",
    "rate-limits",
    "token-counting",
    "tokens",
    "usage",
    "usage-tracking",
    "widget"
  ],
  "license": "MIT",
  "author": "Oscar Serra",
  "repository": "https://github.com/globalcaos/clawdbot-moltbot-openclaw",
  "openclaw": {
    "emoji": "🎛️"
  }
}
```

### parsers/__init__.py

```python
"""Budget Collector Parsers"""
from .anthropic import AnthropicParser
from .manus import ManusParser
from .gemini import GeminiParser
from .transcript import TranscriptParser

__all__ = ["AnthropicParser", "ManusParser", "GeminiParser", "TranscriptParser"]
```

### parsers/anthropic.py

```python
"""
Anthropic Usage API Parser

Fetches usage data from Anthropic's Admin API.
Requires ANTHROPIC_ADMIN_API_KEY environment variable.

API Docs: https://platform.claude.com/docs/en/build-with-claude/usage-cost-api
"""

import os
import httpx
from datetime import datetime, timedelta
from typing import Optional
import logging

logger = logging.getLogger(__name__)

# Pricing per million tokens (as of 2026)
PRICING = {
    "claude-opus-4-5": {"input": 5.0, "output": 25.0},
    "claude-opus-4": {"input": 5.0, "output": 25.0},
    "claude-sonnet-4-5": {"input": 3.0, "output": 15.0},
    "claude-sonnet-4": {"input": 3.0, "output": 15.0},
    "claude-haiku-4-5": {"input": 1.0, "output": 5.0},
    "claude-haiku-4": {"input": 0.25, "output": 1.25},
    "claude-3-5-sonnet": {"input": 3.0, "output": 15.0},
    "claude-3-opus": {"input": 15.0, "output": 75.0},
    "claude-3-sonnet": {"input": 3.0, "output": 15.0},
    "claude-3-haiku": {"input": 0.25, "output": 1.25},
}

# Cache discount
CACHE_READ_DISCOUNT = 0.1  # 90% off for cache reads
CACHE_WRITE_PREMIUM = 1.25  # 25% extra for cache writes


class AnthropicParser:
    """Parse usage data from Anthropic's API."""
    
    def __init__(self, admin_api_key: Optional[str] = None):
        self.api_key = admin_api_key or os.getenv("ANTHROPIC_ADMIN_API_KEY")
        self.base_url = "https://api.anthropic.com/v1"
        
    def is_configured(self) -> bool:
        """Check if the parser has required credentials."""
        return bool(self.api_key)
    
    def calculate_cost(
        self,
        model: str,
        input_tokens: int,
        output_tokens: int,
        cache_read_tokens: int = 0,
        cache_write_tokens: int = 0,
    ) -> float:
        """Calculate cost for a request."""
        # Normalize model name
        model_key = model.lower().replace("anthropic/", "")
        pricing = PRICING.get(model_key, PRICING.get("claude-sonnet-4"))
        
        if not pricing:
            logger.warning(f"Unknown model: {model}, using default pricing")
            pricing = {"input": 3.0, "output": 15.0}
        
        # Calculate costs (per million tokens)
        input_cost = (input_tokens / 1_000_000) * pricing["input"]
        output_cost = (output_tokens / 1_000_000) * pricing["output"]
        
        # Cache adjustments
        cache_read_cost = (cache_read_tokens / 1_000_000) * pricing["input"] * CACHE_READ_DISCOUNT
        cache_write_cost = (cache_write_tokens / 1_000_000) * pricing["input"] * CACHE_WRITE_PREMIUM
        
        return input_cost + output_cost + cache_read_cost + cache_write_cost
    
    async def fetch_daily_usage(self, date: datetime) -> list[dict]:
        """Fetch usage for a specific day from the Admin API."""
        if not self.api_key:
            logger.warning("ANTHROPIC_ADMIN_API_KEY not set, skipping API fetch")
            return []
        
        date_str = date.strftime("%Y-%m-%d")
        
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(
                    f"{self.base_url}/organizations/usage",
                    headers={
                        "x-api-key": self.api_key,
                        "anthropic-version": "2023-06-01",
                    },
                    params={
                        "start_date": date_str,
                        "end_date": date_str,
                    },
                    timeout=30,
                )
                response.raise_for_status()
                data = response.json()
                
                records = []
                for usage in data.get("usage", []):
                    records.append({
                        "model": usage.get("model", "unknown"),
                        "input_tokens": usage.get("input_tokens", 0),
                        "output_tokens": usage.get("output_tokens", 0),
                        "cache_read_tokens": usage.get("cache_read_tokens", 0),
                        "cache_write_tokens": usage.get("cache_write_tokens", 0),
                        "date": date_str,
                    })
                
                return records
                
            except httpx.HTTPError as e:
                logger.error(f"Failed to fetch Anthropic usage: {e}")
                return []
    
    def parse_response_usage(self, response: dict) -> dict:
        """Parse usage from an API response (for real-time tracking)."""
        usage = response.get("usage", {})
        model = response.get("model", "unknown")
        
        input_tokens = usage.get("input_tokens", 0)
        output_tokens = usage.get("output_tokens", 0)
        cache_read = usage.get("cache_read_input_tokens", 0)
        cache_write = usage.get("cache_creation_input_tokens", 0)
        
        cost = self.calculate_cost(model, input_tokens, output_tokens, cache_read, cache_write)
        
        return {
            "provider": "anthropic",
            "model": model,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "cache_read_tokens": cache_read,
            "cache_write_tokens": cache_write,
            "cost_usd": cost,
        }


# Singleton instance
_parser = None

def get_parser() -> AnthropicParser:
    global _parser
    if _parser is None:
        _parser = AnthropicParser()
    return _parser
```

### parsers/gemini.py

```python
"""
Google Gemini Usage Parser

Tracks Gemini API usage via:
1. Real-time response parsing
2. Google Cloud Billing API (requires service account)

Pricing Docs: https://ai.google.dev/gemini-api/docs/pricing
"""

import os
from datetime import datetime
from typing import Optional
import logging

logger = logging.getLogger(__name__)

# Pricing per million tokens (as of 2026)
# Context-dependent pricing: standard (≤200K) vs long (>200K)
PRICING = {
    "gemini-2.5-pro": {
        "standard": {"input": 2.0, "output": 12.0},
        "long": {"input": 4.0, "output": 18.0},
    },
    "gemini-2.5-flash": {
        "standard": {"input": 0.15, "output": 0.60},
        "long": {"input": 0.30, "output": 1.20},
    },
    "gemini-2.0-flash": {
        "standard": {"input": 0.10, "output": 0.40},
        "long": {"input": 0.10, "output": 0.40},
    },
    "gemini-3-pro": {
        "standard": {"input": 2.0, "output": 12.0},
        "long": {"input": 4.0, "output": 18.0},
    },
    "gemini-3-pro-image": {
        "standard": {"input": 2.0, "output": 12.0},
        "long": {"input": 4.0, "output": 18.0},
    },
}

# Threshold for long context pricing
LONG_CONTEXT_THRESHOLD = 200_000


class GeminiParser:
    """Parse usage data from Gemini API responses."""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
        
    def is_configured(self) -> bool:
        """Check if the parser has required credentials."""
        return bool(self.api_key)
    
    def calculate_cost(
        self,
        model: str,
        input_tokens: int,
        output_tokens: int,
        context_length: int = 0,
    ) -> float:
        """Calculate cost for a Gemini request."""
        # Normalize model name
        model_key = model.lower()
        for key in PRICING:
            if key in model_key:
                pricing = PRICING[key]
                break
        else:
            logger.warning(f"Unknown Gemini model: {model}, using flash pricing")
            pricing = PRICING["gemini-2.5-flash"]
        
        # Determine if long context pricing applies
        total_context = context_length + input_tokens
        tier = "long" if total_context > LONG_CONTEXT_THRESHOLD else "standard"
        
        rates = pricing[tier]
        input_cost = (input_tokens / 1_000_000) * rates["input"]
        output_cost = (output_tokens / 1_000_000) * rates["output"]
        
        return input_cost + output_cost
    
    def parse_response_usage(self, response: dict, model: str = None) -> dict:
        """Parse usage from a Gemini API response."""
        # Gemini returns usage in usageMetadata
        usage = response.get("usageMetadata", {})
        
        input_tokens = usage.get("promptTokenCount", 0)
        output_tokens = usage.get("candidatesTokenCount", 0)
        total_tokens = usage.get("totalTokenCount", input_tokens + output_tokens)
        
        # Try to get model from response or use provided
        model_name = model or response.get("modelVersion", "gemini-2.5-flash")
        
        cost = self.calculate_cost(model_name, input_tokens, output_tokens)
        
        return {
            "provider": "gemini",
            "model": model_name,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "total_tokens": total_tokens,
            "cost_usd": cost,
        }
    
    def parse_streaming_usage(self, chunks: list[dict], model: str = None) -> dict:
        """Aggregate usage from streaming response chunks."""
        total_input = 0
        total_output = 0
        model_name = model
        
        for chunk in chunks:
            usage = chunk.get("usageMetadata", {})
            # Streaming usually has cumulative counts in the last chunk
            if "promptTokenCount" in usage:
                total_input = max(total_input, usage["promptTokenCount"])
            if "candidatesTokenCount" in usage:
                total_output = max(total_output, usage["candidatesTokenCount"])
            if not model_name and "modelVersion" in chunk:
                model_name = chunk["modelVersion"]
        
        model_name = model_name or "gemini-2.5-flash"
        cost = self.calculate_cost(model_name, total_input, total_output)
        
        return {
            "provider": "gemini",
            "model": model_name,
            "input_tokens": total_input,
            "output_tokens": total_output,
            "cost_usd": cost,
        }


# Singleton instance
_parser = None

def get_parser() -> GeminiParser:
    global _parser
    if _parser is None:
        _parser = GeminiParser()
    return _parser
```

### parsers/manus.py

```python
"""
Manus AI Task Tracker

Tracks Manus task completions and credit usage.
Since Manus doesn't have a public API for usage, this relies on:
1. Manual recording via the collector API
2. Parsing webhook responses
3. Scraping the dashboard (optional)

Manus Docs: https://manus.im/docs/introduction/plans
"""

import os
import httpx
from datetime import datetime
from typing import Optional
import logging
import json

logger = logging.getLogger(__name__)

# Manus API endpoints
MANUS_API_BASE = "https://api.manus.ai/v1"


class ManusParser:
    """Track Manus AI task usage."""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("MANUS_API_KEY")
        
    def is_configured(self) -> bool:
        """Check if the parser has required credentials."""
        return bool(self.api_key)
    
    async def get_task_status(self, task_id: str) -> Optional[dict]:
        """Fetch task status from Manus API."""
        if not self.api_key:
            logger.warning("MANUS_API_KEY not set")
            return None
        
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(
                    f"{MANUS_API_BASE}/tasks/{task_id}",
                    headers={"API_KEY": self.api_key},
                    timeout=30,
                )
                response.raise_for_status()
                return response.json()
            except httpx.HTTPError as e:
                logger.error(f"Failed to fetch Manus task {task_id}: {e}")
                return None
    
    def parse_task_response(self, response: dict) -> dict:
        """Parse a Manus task response into our format."""
        return {
            "task_id": response.get("task_id", "unknown"),
            "credits_used": response.get("credit_usage", 0),
            "status": response.get("status", "unknown"),
            "description": response.get("prompt", "")[:200],  # Truncate
            "started_at": response.get("created_at"),
            "completed_at": response.get("completed_at"),
            "metadata": {
                "task_url": response.get("task_url"),
                "output_count": len(response.get("output", [])),
            }
        }
    
    async def poll_active_tasks(self, task_ids: list[str]) -> list[dict]:
        """Poll multiple tasks for their current status."""
        results = []
        for task_id in task_ids:
            status = await self.get_task_status(task_id)
            if status:
                results.append(self.parse_task_response(status))
        return results
    
    def estimate_credits(self, description: str) -> dict:
        """Estimate credit usage based on task description.
        
        Based on observed patterns:
        - Simple queries: 2-5 credits
        - Research tasks: 10-30 credits
        - Complex multi-step: 30-100 credits
        - Deep research with browsing: 50-200 credits
        """
        desc_lower = description.lower()
        
        # Keywords that indicate complexity
        research_keywords = ["research", "analyze", "comprehensive", "detailed", "explore"]
        browse_keywords = ["browse", "search", "find", "look up", "website"]
        multi_step_keywords = ["step by step", "multiple", "compare", "list of"]
        
        base = 5
        
        if any(k in desc_lower for k in research_keywords):
            base += 20
        if any(k in desc_lower for k in browse_keywords):
            base += 15
        if any(k in desc_lower for k in multi_step_keywords):
            base += 10
        
        # Length factor
        if len(description) > 500:
            base += 10
        elif len(description) > 200:
            base += 5
        
        return {
            "min": max(2, int(base * 0.5)),
            "expected": base,
            "max": int(base * 2.5),
        }


# Singleton instance
_parser = None

def get_parser() -> ManusParser:
    global _parser
    if _parser is None:
        _parser = ManusParser()
    return _parser
```

### parsers/transcript.py

```python
"""
OpenClaw Transcript Parser

Parses OpenClaw session files (.jsonl) to extract usage data.
This allows tracking even without API keys by reading local logs.

Session files are at: ~/.openclaw/agents/<agent>/sessions/*.jsonl
"""

import json
from pathlib import Path
from datetime import datetime
from typing import Generator, Optional
import logging

logger = logging.getLogger(__name__)

DEFAULT_SESSIONS_DIR = Path.home() / ".openclaw" / "agents"


class TranscriptParser:
    """Parse OpenClaw transcript files for usage data."""
    
    def __init__(self, sessions_dir: Optional[Path] = None):
        self.sessions_dir = sessions_dir or DEFAULT_SESSIONS_DIR
    
    def find_session_files(self, agent: str = "main", since: datetime = None) -> list[Path]:
        """Find session files, optionally filtered by modification time."""
        agent_dir = self.sessions_dir / agent / "sessions"
        if not agent_dir.exists():
            return []
        
        files = []
        for f in agent_dir.glob("*.jsonl"):
            # Skip deleted/archived
            if ".deleted." in f.name or ".archived." in f.name:
                continue
            
            if since:
                mtime = datetime.fromtimestamp(f.stat().st_mtime)
                if mtime < since:
                    continue
            
            files.append(f)
        
        return sorted(files, key=lambda f: f.stat().st_mtime, reverse=True)
    
    def parse_session(self, path: Path) -> Generator[dict, None, None]:
        """Parse a session file and yield usage records."""
        try:
            with open(path, "r") as f:
                for line_num, line in enumerate(f, 1):
                    line = line.strip()
                    if not line:
                        continue
                    
                    try:
                        event = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    
                    # Look for assistant messages with usage data
                    if event.get("role") == "assistant":
                        usage = self._extract_usage(event)
                        if usage:
                            usage["session_file"] = str(path)
                            usage["line_number"] = line_num
                            yield usage
                            
        except Exception as e:
            logger.error(f"Failed to parse {path}: {e}")
    
    def _extract_usage(self, event: dict) -> Optional[dict]:
        """Extract usage data from an event."""
        # Check for usage in various locations
        usage = event.get("usage") or event.get("_usage") or {}
        
        if not usage:
            # Try nested in metadata
            meta = event.get("metadata", {})
            usage = meta.get("usage", {})
        
        if not usage:
            return None
        
        # Extract tokens
        input_tokens = usage.get("input_tokens", 0) or usage.get("prompt_tokens", 0)
        output_tokens = usage.get("output_tokens", 0) or usage.get("completion_tokens", 0)
        
        if input_tokens == 0 and output_tokens == 0:
            return None
        
        # Determine provider and model
        model = event.get("model", "") or usage.get("model", "")
        provider = self._detect_provider(model)
        
        # Try to get timestamp
        timestamp = event.get("timestamp") or event.get("created_at")
        if timestamp and isinstance(timestamp, (int, float)):
            timestamp = datetime.fromtimestamp(timestamp / 1000 if timestamp > 1e12 else timestamp)
        elif timestamp and isinstance(timestamp, str):
            try:
                timestamp = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
            except:
                timestamp = None
        
        return {
            "provider": provider,
            "model": model,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "cache_read_tokens": usage.get("cache_read_input_tokens", 0),
            "cache_write_tokens": usage.get("cache_creation_input_tokens", 0),
            "timestamp": timestamp,
        }
    
    def _detect_provider(self, model: str) -> str:
        """Detect provider from model name."""
        model_lower = model.lower()
        
        if "claude" in model_lower or "anthropic" in model_lower:
            return "anthropic"
        elif "gemini" in model_lower or "google" in model_lower:
            return "gemini"
        elif "gpt" in model_lower or "openai" in model_lower:
            return "openai"
        elif "deepseek" in model_lower:
            return "deepseek"
        elif "qwen" in model_lower:
            return "qwen"
        else:
            return "unknown"
    
    def scan_all_sessions(
        self, 
        agents: list[str] = None, 
        since: datetime = None
    ) -> Generator[dict, None, None]:
        """Scan all session files and yield usage records."""
        agents = agents or ["main"]
        
        for agent in agents:
            for session_file in self.find_session_files(agent, since):
                for usage in self.parse_session(session_file):
                    usage["agent"] = agent
                    yield usage


# Singleton instance
_parser = None

def get_parser() -> TranscriptParser:
    global _parser
    if _parser is None:
        _parser = TranscriptParser()
    return _parser
```

### requirements.txt

```text
fastapi>=0.100.0
uvicorn>=0.23.0
httpx>=0.24.0
pydantic>=2.0.0
```

### scripts/budget-panel-widget.user.js

```javascript
// ==UserScript==
// @name         OpenClaw Budget Panel v4
// @namespace    https://openclaw.ai
// @version      4.0.0
// @description  Real-time budget panel — Claude, ChatGPT, Gemini, Manus
// @match        http://127.0.0.1:18789/*
// @match        http://localhost:18789/*
// @run-at       document-idle
// @grant        GM_xmlhttpRequest
// @connect      file://*
// ==/UserScript==

(function () {
  "use strict";

  // Paths to usage JSON files (update if different)
  const USAGE_FILES = {
    claude: "/home/globalcaos/.openclaw/workspace/memory/claude-usage.json",
    gemini: "/home/globalcaos/.openclaw/workspace/memory/gemini-usage.json",
    manus: "/home/globalcaos/.openclaw/workspace/memory/manus-usage.json",
  };

  // Gemini models in fallback order (performance-ranked)
  const GEMINI_MODELS = [
    { key: "gemini-3-pro", name: "3 Pro", rpm: 25, tpm: 1000000, rpd: 250 },
    { key: "gemini-2.5-pro", name: "2.5 Pro", rpm: 25, tpm: 1000000, rpd: 250 },
    { key: "gemini-2.5-flash", name: "2.5 Flash", rpm: 2000, tpm: 4000000, rpd: null },
    { key: "gemini-3-flash", name: "3 Flash", rpm: 1000, tpm: 1000000, rpd: 10000 },
    { key: "gemini-2.0-flash", name: "2.0 Flash", rpm: 2000, tpm: 4000000, rpd: null },
    { key: "gemini-2.0-flash-lite", name: "2.0 Lite", rpm: 2000, tpm: 4000000, rpd: null },
  ];

  function init() {
    if (document.getElementById("budget-panel-widget")) return;

    const style = document.createElement("style");
    style.textContent = `
      #budget-panel-widget {
        position: fixed;
        bottom: 20px;
        left: 20px;
        width: 260px;
        max-height: 75vh;
        background: #d0d0d0;
        border: 1px solid #b0b0b0;
        border-radius: 12px;
        box-shadow: 0 8px 32px rgba(0,0,0,0.4);
        font-family: 'SF Mono', 'Consolas', monospace;
        font-size: 11px;
        color: #333;
        z-index: 10000;
        overflow: hidden;
      }
      #budget-panel-widget.collapsed { width: 120px; }
      #budget-panel-widget.collapsed .bpw-content { display: none; }
      .bpw-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 10px 12px;
        background: #f5f5f5;
        cursor: move;
        border-bottom: 1px solid #e0e0e0;
      }
      .bpw-title { font-weight: 700; font-size: 12px; color: #333; }
      .bpw-controls { display: flex; gap: 8px; }
      .bpw-btn {
        background: none;
        border: none;
        color: #888;
        font-size: 14px;
        cursor: pointer;
        padding: 2px 6px;
        border-radius: 4px;
        transition: all 0.2s;
      }
      .bpw-btn:hover { color: #fff; background: rgba(255,255,255,0.1); }
      .bpw-content { padding: 10px; overflow-y: auto; max-height: calc(75vh - 50px); }
      .bpw-section {
        margin-bottom: 10px;
        padding: 10px;
        background: #f9f9f9;
        border: 1px solid #e8e8e8;
        border-radius: 8px;
      }
      .bpw-section:last-child { margin-bottom: 0; }
      .bpw-section-header {
        display: flex;
        justify-content: space-between;
        margin-bottom: 8px;
        font-weight: 600;
        font-size: 11px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        color: #aaa;
      }
      .bpw-row { margin-bottom: 8px; }
      .bpw-row:last-child { margin-bottom: 0; }
      .bpw-label { display: flex; justify-content: space-between; margin-bottom: 3px; font-size: 10px; }
      .bpw-name { color: #888; }
      .bpw-value { font-weight: 700; }
      .bpw-bar { height: 6px; background: #e0e0e0; border-radius: 3px; overflow: hidden; }
      .bpw-fill { height: 100%; border-radius: 3px; transition: width 0.3s ease; }
      .bpw-detail { font-size: 9px; color: #666; margin-top: 2px; }
      .bpw-reset { font-size: 8px; color: #888; margin-top: 2px; }
      .bpw-model { padding: 6px; background: #fff; border: 1px solid #eee; border-radius: 6px; margin-bottom: 6px; }
      .bpw-model:last-child { margin-bottom: 0; }
      .bpw-model-name { font-size: 10px; font-weight: 600; margin-bottom: 4px; color: #333; }
      .bpw-active { border-left: 3px solid #22c55e; }
      .bpw-exhausted { border-left: 3px solid #ef4444; opacity: 0.6; }
      .bpw-unlimited { color: #22c55e; font-size: 9px; font-weight: 600; }
      .bpw-exceeded { color: #ef4444; animation: pulse 1s infinite; }
      .bpw-plan { font-size: 9px; color: #22c55e; font-weight: 600; margin-left: 6px; }
      .bpw-live { font-size: 8px; color: #22c55e; animation: blink 2s infinite; }
      @keyframes pulse { 0%, 100% { opacity: 1; } 50% { opacity: 0.5; } }
      @keyframes blink { 0%, 100% { opacity: 1; } 50% { opacity: 0.3; } }
    `;
    document.head.appendChild(style);

    const panel = document.createElement("div");
    panel.id = "budget-panel-widget";
    panel.innerHTML = `
      <div class="bpw-header">
        <span class="bpw-title">🎛️ Resources</span>
        <div class="bpw-controls">
          <button class="bpw-btn bpw-refresh" title="Refresh">↻</button>
          <button class="bpw-btn bpw-toggle">−</button>
        </div>
      </div>
      <div class="bpw-content">Loading...</div>
    `;
    document.body.appendChild(panel);

    let collapsed = false;
    panel.querySelector(".bpw-toggle").onclick = () => {
      collapsed = !collapsed;
      panel.classList.toggle("collapsed", collapsed);
      panel.querySelector(".bpw-toggle").textContent = collapsed ? "+" : "−";
    };
    panel.querySelector(".bpw-refresh").onclick = () => refresh();

    // Dragging
    let drag = false,
      ox = 0,
      oy = 0;
    panel.querySelector(".bpw-header").onmousedown = (e) => {
      if (e.target.classList.contains("bpw-btn")) return;
      drag = true;
      ox = e.clientX - panel.offsetLeft;
      oy = e.clientY - panel.offsetTop;
    };
    document.onmousemove = (e) => {
      if (drag) {
        panel.style.left = e.clientX - ox + "px";
        panel.style.top = e.clientY - oy + "px";
        panel.style.bottom = "auto";
      }
    };
    document.onmouseup = () => {
      drag = false;
    };

    function getColor(pct) {
      if (pct >= 100) return "#ef4444";
      if (pct >= 90) return "#f97316";
      if (pct >= 70) return "#eab308";
      if (pct >= 50) return "#84cc16";
      return "#22c55e";
    }

    function formatResetTime(isoStr) {
      if (!isoStr) return "";
      try {
        const d = new Date(isoStr);
        const now = new Date();
        const diffMs = d - now;
        if (diffMs < 0) return "now";
        const hours = Math.floor(diffMs / 3600000);
        const mins = Math.floor((diffMs % 3600000) / 60000);
        if (hours > 24) return d.toLocaleDateString("en-GB", { day: "numeric", month: "short" });
        if (hours > 0) return `${hours}h ${mins}m`;
        return `${mins}m`;
      } catch {
        return "";
      }
    }

    function renderBar(name, pct, detail = "", resetTime = "") {
      const color = getColor(pct);
      const resetHtml = resetTime ? `<div class="bpw-reset">↻ ${resetTime}</div>` : "";
      return `<div class="bpw-row">
        <div class="bpw-label">
          <span class="bpw-name">${name}</span>
          <span class="bpw-value ${pct >= 100 ? "bpw-exceeded" : ""}" style="color:${color}">${pct.toFixed(0)}%</span>
        </div>
        <div class="bpw-bar"><div class="bpw-fill" style="width:${Math.min(pct, 100)}%;background:${color}"></div></div>
        ${detail ? `<div class="bpw-detail">${detail}</div>` : ""}
        ${resetHtml}
      </div>`;
    }

    function renderUnlimited(name) {
      return `<div class="bpw-row">
        <div class="bpw-label"><span class="bpw-name">${name}</span><span class="bpw-unlimited">∞ UNLIMITED</span></div>
        <div class="bpw-bar"><div class="bpw-fill" style="width:5%;background:#22c55e"></div></div>
      </div>`;
    }

    function render(data) {
      let html = "";

      // CLAUDE - Real data from OAuth API
      const c = data.claude || {};
      const plan = c.plan || "max";
      const tier = c.rateLimitTier || "";
      const fiveHour = c.limits?.five_hour || {};
      const sevenDay = c.limits?.seven_day || {};

      const isLive = c.fetchedAt && Date.now() - new Date(c.fetchedAt).getTime() < 600000; // 10 min
      const liveIndicator = isLive ? '<span class="bpw-live">● LIVE</span>' : "";

      html += `<div class="bpw-section">
        <div class="bpw-section-header">
          <span>Claude<span class="bpw-plan">${plan.toUpperCase()}</span></span>
          ${liveIndicator}
        </div>
        ${renderBar("5h Window", fiveHour.utilization || 0, "", formatResetTime(fiveHour.resets_at))}
        ${renderBar("7-Day", sevenDay.utilization || 0, "", formatResetTime(sevenDay.resets_at))}
      </div>`;

      // GEMINI - show active + exhausted chain
      html += `<div class="bpw-section">
        <div class="bpw-section-header"><span>Gemini</span><span style="font-size:8px;color:#666">↻ 08:00 CET</span></div>`;

      const geminiUsage = data.gemini || {};
      let foundActive = false;

      for (const model of GEMINI_MODELS) {
        const g = geminiUsage[model.key] || {};
        const usage = g.usage || {};
        const limits = g.limits || {};

        // Calculate max percentage across RPM, TPM, RPD
        const metrics = [
          { name: "RPD", used: usage.rpd || 0, limit: limits.rpd },
          { name: "RPM", used: usage.rpm || 0, limit: limits.rpm },
          { name: "TPM", used: usage.tpm || 0, limit: limits.tpm },
        ];

        let pct = 0,
          metric = "RPD",
          used = 0,
          limit = 0;
        for (const m of metrics) {
          if (m.limit && m.limit > 0) {
            const p = (m.used / m.limit) * 100;
            if (p > pct) {
              pct = p;
              metric = m.name;
              used = m.used;
              limit = m.limit;
            }
          }
        }

        const isUnlimited = limits.rpd === null && pct === 0;
        const isExhausted = pct >= 100;

        if (isExhausted || !foundActive) {
          const statusClass = isExhausted ? "bpw-exhausted" : "bpw-active";
          const statusIcon = isExhausted ? "🔴" : "🟢";
          const detail =
            limit > 0
              ? `${Number(used).toLocaleString()}/${Number(limit).toLocaleString()} ${metric}`
              : "";

          html += `<div class="bpw-model ${statusClass}">
            <div class="bpw-model-name">${statusIcon} ${model.name}</div>
            ${isUnlimited ? renderUnlimited(metric) : renderBar(metric, pct, detail)}
          </div>`;

          if (!isExhausted) foundActive = true;
        }

        if (foundActive && !isExhausted) break;
      }

      html += `</div>`;

      // MANUS
      const m = data.manus || {};
      const mDaily = m.daily || {};
      const mMonthly = m.monthly || {};

      html += `<div class="bpw-section">
        <div class="bpw-section-header"><span>Manus Pro</span><span style="font-size:8px;color:#666">↻ 01:00</span></div>
        ${renderBar("Daily", mDaily.pct || 0, `${mDaily.used || 0}/${mDaily.limit || 300}`)}
        ${renderBar("Monthly", mMonthly.pct || 0, `${mMonthly.used || 0}/${mMonthly.limit || 4000}`)}
        ${m.addon ? `<div class="bpw-detail" style="margin-top:4px;">💰 ${m.addon.toLocaleString()} addon credits</div>` : ""}
      </div>`;

      // CHATGPT / OPENAI — only show models in our fallback chain
      const chatgpt = data.chatgpt;
      if (chatgpt && chatgpt.api_key_status !== "missing") {
        // Our configured fallback models (edit this list to match your setup)
        const OUR_MODELS = ["gpt-4o"];
        const chatModels = chatgpt.models || {};
        const showModels = Object.entries(chatModels).filter(([m]) => OUR_MODELS.includes(m));

        if (showModels.length > 0) {
          html += `<div class="bpw-section">
            <div class="bpw-section-header"><span>ChatGPT</span><span style="font-size:8px;color:#666">API</span></div>`;
          for (const [model, info] of showModels) {
            const pct = info.utilization_pct || 0;
            const req = info.requests || {};
            const detail = `${req.remaining || 0}/${req.limit || 0} req left`;
            html += renderBar(model, pct, detail);
          }
          html += `</div>`;
        }
      }

      // Footer
      const updateTime = data.claude?.fetchedAt
        ? new Date(data.claude.fetchedAt).toLocaleTimeString()
        : new Date().toLocaleTimeString();
      html += `<div style="font-size:8px;color:#888;text-align:center;margin-top:6px;">Updated: ${updateTime}</div>`;

      panel.querySelector(".bpw-content").innerHTML = html;
    }

    // Read local JSON file using fetch to local server or fallback to defaults
    async function loadUsageFiles() {
      const data = {
        claude: { limits: { five_hour: { utilization: 0 }, seven_day: { utilization: 0 } } },
        gemini: {},
        manus: { daily: { pct: 0 }, monthly: { pct: 0 } },
        chatgpt: null,
      };

      // Try to fetch from OpenClaw's plugin endpoint
      try {
        const app = document.querySelector("openclaw-app");
        console.log(
          "[Budget] app:",
          !!app,
          "client:",
          !!app?.client,
          "request:",
          !!app?.client?.request,
        );
        if (app?.client?.request) {
          const result = await app.client.request("budget.usage", {}).catch((e) => {
            console.error("[Budget] Request failed:", e);
            return null;
          });
          console.log("[Budget] Raw result:", JSON.stringify(result, null, 2));
          console.log(
            "[Budget] Gemini keys:",
            result?.gemini ? Object.keys(result.gemini) : "none",
          );
          if (result) {
            if (result.claude) data.claude = result.claude;
            if (result.gemini) data.gemini = result.gemini;
            if (result.manus) data.manus = result.manus;
            if (result.chatgpt) data.chatgpt = result.chatgpt;
          }
        }
      } catch (e) {
        console.error("[Budget] Gateway fetch failed:", e);
      }

      return data;
    }

    async function refresh() {
      try {
        const data = await loadUsageFiles();
        render(data);
      } catch (e) {
        console.error("[Budget]", e);
        panel.querySelector(".bpw-content").innerHTML =
          '<div style="color:#ef4444;">Error loading data</div>';
      }
    }

    // Initial load and periodic refresh
    setTimeout(refresh, 1500);
    setInterval(refresh, 30000);
    console.log("[Budget Panel] v4.0.0 - Claude + ChatGPT + Gemini + Manus");
  }

  if (document.readyState === "complete") setTimeout(init, 800);
  else window.addEventListener("load", () => setTimeout(init, 800));
})();
```

### scripts/chatgpt-usage-fetch.py

```python
#!/usr/bin/env python3
"""
ChatGPT Usage Fetcher
Probes OpenAI API rate limits by model via minimal API calls.
Extracts x-ratelimit-* headers to show remaining capacity.

Usage:
    ./chatgpt-usage-fetch.py              # Print usage
    ./chatgpt-usage-fetch.py --update     # Update chatgpt-usage.json
    ./chatgpt-usage-fetch.py --json       # Output raw JSON

Requires: OPENAI_API_KEY env var
"""

import json
import os
import sys
import urllib.request
import urllib.error
from datetime import datetime
from pathlib import Path

USAGE_JSON_PATH = Path.home() / '.openclaw/workspace/memory/chatgpt-usage.json'

# Models to probe for rate limits (1 token each, cheap)
PROBE_MODELS = [
    "gpt-4o",
]

# ChatGPT Plus known limits (Feb 2026)
PLUS_LIMITS = {
    "gpt-4o":       {"cap": 150, "window": "3hr rolling"},
    "o3":           {"cap": 100, "window": "weekly (Sun UTC)"},
    "o4-mini":      {"cap": 300, "window": "daily (midnight UTC)"},
    "o4-mini-high": {"cap": 100, "window": "daily (midnight UTC)"},
    "gpt-4.5":      {"cap": 50,  "window": "weekly"},
    "dall-e-3":     {"cap": 50,  "window": "3hr rolling"},
}


def get_api_key():
    key = os.environ.get('OPENAI_API_KEY')
    if not key:
        env_path = Path.home() / '.openclaw/.env'
        if env_path.exists():
            for line in env_path.read_text().splitlines():
                if line.startswith('OPENAI_API_KEY='):
                    key = line.split('=', 1)[1].strip()
                    break
    return key


def probe_model(api_key, model):
    """Make a 1-token call and extract rate limit headers."""
    data = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": "x"}],
        "max_tokens": 1
    }).encode()

    req = urllib.request.Request(
        'https://api.openai.com/v1/chat/completions',
        data=data,
        headers={
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        }
    )

    def extract_headers(resp_headers):
        h = {}
        for name in resp_headers:
            nl = name.lower()
            if 'ratelimit' in nl or 'limit' in nl:
                h[name] = resp_headers[name]
        return h

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            result = json.loads(resp.read())
            headers = extract_headers(resp.headers)
            return {
                "status": "ok",
                "model_used": result.get("model"),
                "tokens_used": result.get("usage", {}).get("total_tokens", 0),
                "rate_limits": {
                    "limit_requests": headers.get("x-ratelimit-limit-requests"),
                    "remaining_requests": headers.get("x-ratelimit-remaining-requests"),
                    "limit_tokens": headers.get("x-ratelimit-limit-tokens"),
                    "remaining_tokens": headers.get("x-ratelimit-remaining-tokens"),
                    "reset_requests": headers.get("x-ratelimit-reset-requests"),
                    "reset_tokens": headers.get("x-ratelimit-reset-tokens"),
                },
            }
    except urllib.error.HTTPError as e:
        headers = extract_headers(e.headers)
        return {
            "status": "error",
            "code": e.code,
            "message": e.read().decode()[:200],
            "rate_limits": {
                "limit_requests": headers.get("x-ratelimit-limit-requests"),
                "remaining_requests": headers.get("x-ratelimit-remaining-requests"),
                "limit_tokens": headers.get("x-ratelimit-limit-tokens"),
                "remaining_tokens": headers.get("x-ratelimit-remaining-tokens"),
            },
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}


def build_output(probes):
    """Build standardized output."""
    models = {}
    total_tokens_used = 0

    for model, result in probes.items():
        rl = result.get("rate_limits", {})
        limit_req = rl.get("limit_requests")
        remain_req = rl.get("remaining_requests")

        utilization = None
        if limit_req and remain_req:
            try:
                used = int(limit_req) - int(remain_req)
                utilization = round((used / int(limit_req)) * 100, 1)
            except (ValueError, ZeroDivisionError):
                pass

        models[model] = {
            "status": result.get("status"),
            "model_used": result.get("model_used", model),
            "rate_limits": rl,
            "utilization_pct": utilization,
        }

        if result.get("tokens_used"):
            total_tokens_used += result["tokens_used"]

    return {
        "provider": "openai",
        "fetchedAt": datetime.utcnow().isoformat() + 'Z',
        "api_key_status": "valid",
        "probe_cost_tokens": total_tokens_used,
        "models": models,
        "plus_subscription_limits": PLUS_LIMITS,
    }


def print_usage(output):
    """Pretty print."""
    def bar(pct):
        if pct is None:
            return '?' * 20
        filled = int(pct / 5)
        return '█' * filled + '░' * (20 - filled)

    print("\n╔══════════════════════════════════════════════╗")
    print("║         CHATGPT / OPENAI API USAGE           ║")
    print("╠══════════════════════════════════════════════╣")

    print(f"║ API Key: ✅ valid                             ║")
    print(f"║ Probe cost: {output.get('probe_cost_tokens', 0)} tokens                      ║")
    print("║──────────────────────────────────────────────║")
    print("║ API Rate Limits (per model):                 ║")

    for model, info in output.get("models", {}).items():
        rl = info.get("rate_limits", {})
        pct = info.get("utilization_pct")
        status = info.get("status", "?")

        if status == "ok":
            remain = rl.get("remaining_requests", "?")
            limit = rl.get("limit_requests", "?")
            pct_str = f"{pct:.0f}%" if pct is not None else "?"
            print(f"║  {model:<16} {bar(pct)} {pct_str:>4}  ║")
            print(f"║    {remain}/{limit} req  |  {rl.get('remaining_tokens','?')}/{rl.get('limit_tokens','?')} tok ║")
        else:
            code = info.get("code", "?")
            print(f"║  {model:<16} ❌ {code}                      ║")

    print("║──────────────────────────────────────────────║")
    print("║ ChatGPT Plus Caps (subscription):            ║")
    for model, limits in PLUS_LIMITS.items():
        print(f"║  {model:<16} {limits['cap']:>4} msg / {limits['window']:<16}║")

    print("╚══════════════════════════════════════════════╝\n")


def main():
    args = sys.argv[1:]
    api_key = get_api_key()

    if not api_key:
        print("❌ No OPENAI_API_KEY found.", file=sys.stderr)
        sys.exit(1)

    # Probe each model
    probes = {}
    for model in PROBE_MODELS:
        probes[model] = probe_model(api_key, model)

    output = build_output(probes)

    if '--json' in args:
        print(json.dumps(output, indent=2))
    elif '--update' in args:
        USAGE_JSON_PATH.parent.mkdir(parents=True, exist_ok=True)
        with open(USAGE_JSON_PATH, 'w') as f:
            json.dump(output, f, indent=2)
        print(f"✓ Updated {USAGE_JSON_PATH}")
        for model, info in output["models"].items():
            pct = info.get("utilization_pct")
            pct_str = f"{pct:.0f}%" if pct is not None else "N/A"
            remain = info.get("rate_limits", {}).get("remaining_requests", "?")
            limit = info.get("rate_limits", {}).get("limit_requests", "?")
            print(f"  {model}: {remain}/{limit} requests ({pct_str} used)")
    else:
        print_usage(output)


if __name__ == '__main__':
    main()
```

### scripts/claude-usage-fetch.py

```python
#!/usr/bin/env python3
"""
Claude Max Usage Fetcher
Extracts OAuth token from Claude Code credentials and fetches real-time usage.
Writes to claude-usage.json for the Budget Panel widget.

Usage:
    ./claude-usage-fetch.py              # Print usage
    ./claude-usage-fetch.py --update     # Update claude-usage.json
    ./claude-usage-fetch.py --json       # Output raw JSON
"""

import json
import os
import sys
import urllib.request
from datetime import datetime
from pathlib import Path

CREDENTIALS_PATH = Path.home() / '.claude' / '.credentials.json'
USAGE_JSON_PATH = Path.home() / '.openclaw/workspace/memory/claude-usage.json'
API_URL = 'https://api.anthropic.com/api/oauth/usage'

def get_oauth_token():
    """Extract OAuth token from Claude Code credentials."""
    if not CREDENTIALS_PATH.exists():
        raise FileNotFoundError(f"Claude Code credentials not found at {CREDENTIALS_PATH}")
    
    with open(CREDENTIALS_PATH) as f:
        creds = json.load(f)
    
    oauth = creds.get('claudeAiOauth', {})
    token = oauth.get('accessToken')
    
    if not token:
        raise ValueError("No accessToken found in credentials")
    
    return token, oauth

def fetch_usage(token):
    """Fetch usage from Anthropic OAuth API."""
    req = urllib.request.Request(
        API_URL,
        headers={
            'Accept': 'application/json',
            'Content-Type': 'application/json',
            'User-Agent': 'claude-code/2.0.32',
            'Authorization': f'Bearer {token}',
            'anthropic-beta': 'oauth-2025-04-20'
        }
    )
    
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read())

def format_reset_time(iso_str):
    """Convert ISO timestamp to human-readable local time."""
    if not iso_str:
        return None
    dt = datetime.fromisoformat(iso_str.replace('+00:00', '+00:00'))
    # Convert to local time (simple approach)
    return dt.strftime('%Y-%m-%d %H:%M UTC')

def update_usage_json(usage_data, oauth_info):
    """Update claude-usage.json with fetched data."""
    five_hour = usage_data.get('five_hour', {}) or {}
    seven_day = usage_data.get('seven_day', {}) or {}
    seven_day_sonnet = usage_data.get('seven_day_sonnet', {}) or {}
    seven_day_opus = usage_data.get('seven_day_opus', {}) or {}
    extra = usage_data.get('extra_usage', {}) or {}
    
    output = {
        "mode": "subscription",
        "plan": oauth_info.get('subscriptionType', 'unknown'),
        "rateLimitTier": oauth_info.get('rateLimitTier', 'unknown'),
        "fetchedAt": datetime.utcnow().isoformat() + 'Z',
        "limits": {
            "five_hour": {
                "utilization": five_hour.get('utilization', 0),
                "resets_at": five_hour.get('resets_at'),
                "resets_at_human": format_reset_time(five_hour.get('resets_at'))
            },
            "seven_day": {
                "utilization": seven_day.get('utilization', 0),
                "resets_at": seven_day.get('resets_at'),
                "resets_at_human": format_reset_time(seven_day.get('resets_at'))
            },
            "seven_day_sonnet": {
                "utilization": seven_day_sonnet.get('utilization', 0),
                "resets_at": seven_day_sonnet.get('resets_at')
            },
            "seven_day_opus": {
                "utilization": (seven_day_opus.get('utilization', 0) if seven_day_opus else 0),
                "resets_at": (seven_day_opus.get('resets_at') if seven_day_opus else None)
            }
        },
        "extra_usage": {
            "enabled": extra.get('is_enabled', False),
            "monthly_limit": extra.get('monthly_limit'),
            "used_credits": extra.get('used_credits'),
            "utilization": extra.get('utilization')
        }
    }
    
    USAGE_JSON_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(USAGE_JSON_PATH, 'w') as f:
        json.dump(output, f, indent=2)
    
    return output

def print_usage(usage_data):
    """Print formatted usage to terminal."""
    five_hour = usage_data.get('five_hour', {}) or {}
    seven_day = usage_data.get('seven_day', {}) or {}
    seven_day_sonnet = usage_data.get('seven_day_sonnet', {}) or {}
    
    def bar(pct):
        filled = int(pct / 5)
        return '█' * filled + '░' * (20 - filled)
    
    print("\n╔══════════════════════════════════════════╗")
    print("║       CLAUDE MAX USAGE (REAL-TIME)       ║")
    print("╠══════════════════════════════════════════╣")
    
    # 5-hour
    pct = five_hour.get('utilization', 0)
    reset = format_reset_time(five_hour.get('resets_at')) or 'N/A'
    print(f"║ 5-Hour:  {bar(pct)} {pct:5.1f}% ║")
    print(f"║          Resets: {reset:<22} ║")
    
    # 7-day
    pct = seven_day.get('utilization', 0)
    reset = format_reset_time(seven_day.get('resets_at')) or 'N/A'
    print(f"║ 7-Day:   {bar(pct)} {pct:5.1f}% ║")
    print(f"║          Resets: {reset:<22} ║")
    
    # 7-day Sonnet (if used)
    pct = seven_day_sonnet.get('utilization', 0)
    if pct > 0:
        print(f"║ Sonnet:  {bar(pct)} {pct:5.1f}% ║")
    
    print("╚══════════════════════════════════════════╝\n")

def main():
    args = sys.argv[1:]
    
    try:
        token, oauth_info = get_oauth_token()
        usage_data = fetch_usage(token)
        
        if '--json' in args:
            print(json.dumps(usage_data, indent=2))
        elif '--update' in args:
            output = update_usage_json(usage_data, oauth_info)
            print(f"✓ Updated {USAGE_JSON_PATH}")
            print(f"  5h: {output['limits']['five_hour']['utilization']}%  |  7d: {output['limits']['seven_day']['utilization']}%")
        else:
            print_usage(usage_data)
            
    except FileNotFoundError as e:
        print(f"❌ {e}", file=sys.stderr)
        print("   Install Claude Code and login first: npm install -g @anthropic-ai/claude-code", file=sys.stderr)
        sys.exit(1)
    except urllib.error.HTTPError as e:
        print(f"❌ API Error {e.code}: {e.reason}", file=sys.stderr)
        if e.code == 401:
            print("   Token expired. Run: claude /login", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
```

### scripts/gemini-usage-fetch.py

```python
#!/usr/bin/env python3
"""
Gemini API Usage Fetcher
Probes Gemini models via minimal API calls to verify key validity,
lists available models, and documents free/paid tier rate limits.

Unlike OpenAI, Google does not expose rate-limit headers or usage
counters via the API. This script:
  1. Validates the API key
  2. Lists available models
  3. Probes key models with 1-token calls to confirm access
  4. Reports known free-tier rate limits (hardcoded from docs)

Usage:
    ./gemini-usage-fetch.py              # Print usage
    ./gemini-usage-fetch.py --update     # Update gemini-usage.json
    ./gemini-usage-fetch.py --json       # Output raw JSON

Requires: GEMINI_API_KEY env var
"""

import json
import os
import sys
import urllib.request
import urllib.error
from datetime import datetime
from pathlib import Path

USAGE_JSON_PATH = Path.home() / '.openclaw/workspace/memory/gemini-usage.json'
BASE_URL = 'https://generativelanguage.googleapis.com/v1beta'

# Models to probe (the ones OpenClaw actually uses)
PROBE_MODELS = [
    "gemini-2.5-pro",
    "gemini-2.5-flash",
    "gemini-2.0-flash",
]

# Free tier rate limits (from https://ai.google.dev/gemini-api/docs/rate-limits, Feb 2026)
FREE_TIER_LIMITS = {
    "gemini-2.5-pro": {
        "rpm": 5, "rpd": 25, "tpm": 250_000,
        "tier": "free", "note": "Thinking model, lower free limits"
    },
    "gemini-2.5-flash": {
        "rpm": 10, "rpd": 500, "tpm": 250_000,
        "tier": "free", "note": "Fast + thinking"
    },
    "gemini-2.0-flash": {
        "rpm": 15, "rpd": 1500, "tpm": 1_000_000,
        "tier": "free", "note": "Workhorse model"
    },
    "gemini-2.0-flash-lite": {
        "rpm": 30, "rpd": 1500, "tpm": 1_000_000,
        "tier": "free", "note": "Lightweight"
    },
}

# Paid tier limits
PAID_TIER_LIMITS = {
    "gemini-2.5-pro": {
        "rpm": 150, "rpd": 10_000, "tpm": 1_000_000,
        "tier": "paid"
    },
    "gemini-2.5-flash": {
        "rpm": 2000, "rpd": 10_000, "tpm": 4_000_000,
        "tier": "paid"
    },
    "gemini-2.0-flash": {
        "rpm": 2000, "rpd": 10_000, "tpm": 4_000_000,
        "tier": "paid"
    },
}


def get_api_key():
    key = os.environ.get('GEMINI_API_KEY')
    if not key:
        env_path = Path.home() / '.openclaw/.env'
        if env_path.exists():
            for line in env_path.read_text().splitlines():
                if line.startswith('GEMINI_API_KEY='):
                    key = line.split('=', 1)[1].strip()
                    break
    return key


def list_models(api_key):
    """List available models."""
    url = f'{BASE_URL}/models?key={api_key}'
    try:
        with urllib.request.urlopen(url, timeout=10) as resp:
            data = json.loads(resp.read())
            return [m['name'].split('/')[-1] for m in data.get('models', [])]
    except Exception as e:
        return {"error": str(e)}


def probe_model(api_key, model):
    """Make a 1-token call to verify access and get token counts."""
    url = f'{BASE_URL}/models/{model}:generateContent?key={api_key}'
    data = json.dumps({
        "contents": [{"parts": [{"text": "x"}]}],
        "generationConfig": {"maxOutputTokens": 1}
    }).encode()

    req = urllib.request.Request(url, data=data, headers={
        'Content-Type': 'application/json'
    })

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            result = json.loads(resp.read())
            usage = result.get('usageMetadata', {})
            return {
                "status": "ok",
                "promptTokens": usage.get('promptTokenCount', 0),
                "completionTokens": usage.get('candidatesTokenCount', 0),
                "totalTokens": usage.get('totalTokenCount', 0),
            }
    except urllib.error.HTTPError as e:
        body = e.read().decode()[:300]
        return {"status": "error", "code": e.code, "message": body}
    except Exception as e:
        return {"status": "error", "message": str(e)}


def detect_tier(api_key):
    """Try to detect if we're on free or paid tier.
    Free tier keys start with 'AIza' (AI Studio keys).
    Paid tier typically uses service accounts or billing-linked projects.
    """
    if api_key.startswith('AIza'):
        return "free"
    return "unknown"


def build_output(api_key, probes, available_models):
    tier = detect_tier(api_key)
    limits = FREE_TIER_LIMITS if tier == "free" else PAID_TIER_LIMITS

    models = {}
    total_probe_tokens = 0

    for model, result in probes.items():
        model_limits = limits.get(model, FREE_TIER_LIMITS.get(model, {}))
        models[model] = {
            "status": result.get("status"),
            "probe_tokens": result.get("totalTokens", 0),
            "rate_limits": {
                "rpm": model_limits.get("rpm"),
                "rpd": model_limits.get("rpd"),
                "tpm": model_limits.get("tpm"),
            },
            "note": model_limits.get("note", ""),
        }
        total_probe_tokens += result.get("totalTokens", 0)

    return {
        "provider": "google",
        "fetchedAt": datetime.utcnow().isoformat() + 'Z',
        "api_key_status": "valid",
        "detected_tier": tier,
        "probe_cost_tokens": total_probe_tokens,
        "available_models_count": len(available_models) if isinstance(available_models, list) else 0,
        "models": models,
        "all_rate_limits": {
            "free": FREE_TIER_LIMITS,
            "paid": PAID_TIER_LIMITS,
        },
    }


def print_usage(output):
    tier = output.get('detected_tier', '?')
    tier_icon = '🆓' if tier == 'free' else '💰' if tier == 'paid' else '❓'

    print(f"\n╔══════════════════════════════════════════════╗")
    print(f"║         GEMINI API USAGE                     ║")
    print(f"╠══════════════════════════════════════════════╣")
    print(f"║ API Key: ✅ valid                             ║")
    print(f"║ Tier: {tier_icon} {tier:<10}                            ║")
    print(f"║ Probe cost: {output.get('probe_cost_tokens', 0)} tokens                      ║")
    print(f"║ Available models: {output.get('available_models_count', '?'):<4}                       ║")
    print(f"║──────────────────────────────────────────────║")
    print(f"║ Model Status & Rate Limits ({tier} tier):      ║")

    for model, info in output.get("models", {}).items():
        status = info.get("status", "?")
        rl = info.get("rate_limits", {})
        if status == "ok":
            rpm = rl.get("rpm", "?")
            rpd = rl.get("rpd", "?")
            tpm = rl.get("tpm", "?")
            tpm_k = f"{tpm//1000}K" if isinstance(tpm, int) else tpm
            note = info.get("note", "")
            print(f"║  ✅ {model:<22} {rpm:>4} rpm  {rpd:>5} rpd ║")
            print(f"║     {tpm_k:>6} tpm  {note:<28}║")
        else:
            code = info.get("code", "?")
            print(f"║  ❌ {model:<22} HTTP {code:<16}  ║")

    print(f"║──────────────────────────────────────────────║")
    print(f"║ ⚠ Google does not expose usage counters      ║")
    print(f"║   via API. Limits shown are from docs.       ║")
    print(f"╚══════════════════════════════════════════════╝\n")


def main():
    args = sys.argv[1:]
    api_key = get_api_key()

    if not api_key:
        print("❌ No GEMINI_API_KEY found.", file=sys.stderr)
        sys.exit(1)

    # List available models
    available = list_models(api_key)

    # Probe key models
    probes = {}
    for model in PROBE_MODELS:
        probes[model] = probe_model(api_key, model)

    output = build_output(api_key, probes, available)

    if '--json' in args:
        print(json.dumps(output, indent=2))
    elif '--update' in args:
        USAGE_JSON_PATH.parent.mkdir(parents=True, exist_ok=True)
        with open(USAGE_JSON_PATH, 'w') as f:
            json.dump(output, f, indent=2)
        print(f"✓ Updated {USAGE_JSON_PATH}")
        for model, info in output["models"].items():
            status = info.get("status", "?")
            rl = info.get("rate_limits", {})
            print(f"  {model}: {status} | {rl.get('rpm','?')} rpm, {rl.get('rpd','?')} rpd")
    else:
        print_usage(output)


if __name__ == '__main__':
    main()
```

### scripts/manus-usage-fetch.py

```python
#!/usr/bin/env python3
"""Manus credit usage fetcher.

Fetches task history from Manus API, calculates credit usage,
and updates memory/manus-usage.json for the token panel widget.

Usage:
    python3 manus-usage-fetch.py              # Pretty print
    python3 manus-usage-fetch.py --update     # Update JSON file
    python3 manus-usage-fetch.py --json       # Raw JSON output

Env:
    MANUS_API_KEY  - Required. Manus API key.

Credit structure (Pro plan):
    - Monthly: 4,000 credits (resets on renewal date)
    - Daily refresh: 300 credits (resets at 01:00 local)
    - Addon: Purchased credits (never expire)
"""

import argparse
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError

API_BASE = "https://api.manus.ai/v1"
DEFAULT_OUTPUT = Path.home() / ".openclaw/workspace/memory/manus-usage.json"

# Plan defaults (Pro)
MONTHLY_LIMIT = 4000
DAILY_REFRESH_LIMIT = 300
DAILY_RESET_HOUR = 1  # 01:00 local


def fetch_tasks(api_key: str) -> list:
    """Fetch all tasks from Manus API."""
    url = f"{API_BASE}/tasks"
    req = Request(url, headers={"API_KEY": api_key})
    try:
        with urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read())
            return data.get("data", [])
    except HTTPError as e:
        print(f"Error fetching tasks: {e.code} {e.reason}", file=sys.stderr)
        sys.exit(1)


def compute_usage(tasks: list, existing_data: dict) -> dict:
    """Compute credit usage from task list."""
    now = datetime.now()
    today_start = now.replace(hour=DAILY_RESET_HOUR, minute=0, second=0, microsecond=0)
    if now < today_start:
        today_start -= timedelta(days=1)

    # Get renewal date from existing data or default
    renewal_date = existing_data.get("renewal_date", "2026-09-29")

    # Addon credits from existing (can't be derived from API)
    addon = existing_data.get("credits", {}).get("breakdown", {}).get("addon", 0)

    # Calculate totals
    total_credits = 0
    monthly_used = 0
    daily_used = 0
    today_tasks = []

    for t in tasks:
        credits = t.get("credit_usage", 0)
        if not isinstance(credits, (int, float)):
            continue
        total_credits += credits

        ts = datetime.fromtimestamp(int(t["created_at"]))

        # Daily (since last reset at 01:00)
        if ts >= today_start:
            daily_used += credits
            today_tasks.append({
                "task": t.get("metadata", {}).get("task_title", "untitled")[:80],
                "credits": credits,
                "time": ts.strftime("%H:%M"),
            })

    # Monthly used = total credits this billing period
    # Since we can't know exact renewal cycle from API, use all-time for now
    # and let the user correct via existing data
    monthly_used = existing_data.get("credits", {}).get("breakdown", {}).get("monthly", {}).get("used", 0)

    # Recalculate from tasks in current month (rough approximation)
    month_start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    monthly_credits_this_month = sum(
        t.get("credit_usage", 0)
        for t in tasks
        if isinstance(t.get("credit_usage"), (int, float))
        and datetime.fromtimestamp(int(t["created_at"])) >= month_start
    )

    daily_remaining = max(0, DAILY_REFRESH_LIMIT - daily_used)

    return {
        "plan": "pro",
        "renewal_date": renewal_date,
        "last_updated": now.strftime("%Y-%m-%dT%H:%M:%S"),
        # Flat fields for gateway budget-panel plugin compatibility
        "credits_used": monthly_credits_this_month,
        "credits_budget": MONTHLY_LIMIT,
        "credits": {
            "total_all_time": total_credits,
            "breakdown": {
                "monthly": {
                    "used": monthly_credits_this_month,
                    "limit": MONTHLY_LIMIT,
                    "remaining": max(0, MONTHLY_LIMIT - monthly_credits_this_month),
                },
                "addon": addon,
            },
            "daily_refresh": {
                "used": daily_used,
                "remaining": daily_remaining,
                "limit": DAILY_REFRESH_LIMIT,
                "reset_time": f"{DAILY_RESET_HOUR:02d}:00 local",
                "period_start": today_start.strftime("%Y-%m-%dT%H:%M:%S"),
            },
        },
        "today": {
            "tasks": len(today_tasks),
            "credits_used": daily_used,
            "breakdown": today_tasks,
        },
        "notes": {
            "cost_per_credit": "~$0.01",
            "monthly_reset": f"On renewal date ({renewal_date})",
            "daily_refresh": f"{DAILY_REFRESH_LIMIT} credits refresh at {DAILY_RESET_HOUR:02d}:00 each day",
            "total_tasks_fetched": len(tasks),
        },
    }


def main():
    parser = argparse.ArgumentParser(description="Fetch Manus credit usage")
    parser.add_argument("--update", action="store_true", help="Update JSON file")
    parser.add_argument("--json", action="store_true", help="Raw JSON output")
    parser.add_argument("--output", type=str, default=str(DEFAULT_OUTPUT), help="Output file path")
    args = parser.parse_args()

    api_key = os.environ.get("MANUS_API_KEY")
    if not api_key:
        # Fallback: Try to read from ~/.openclaw/openclaw.json
        try:
            config_path = Path.home() / ".openclaw/openclaw.json"
            if config_path.exists():
                data = json.loads(config_path.read_text())
                api_key = data.get("env", {}).get("MANUS_API_KEY")
        except Exception:
            pass

    if not api_key:
        print("Error: MANUS_API_KEY not set", file=sys.stderr)
        sys.exit(1)

    # Load existing data for addon credits & renewal date
    output_path = Path(args.output)
    existing = {}
    if output_path.exists():
        try:
            existing = json.loads(output_path.read_text())
        except json.JSONDecodeError:
            pass

    tasks = fetch_tasks(api_key)
    usage = compute_usage(tasks, existing)

    if args.json:
        print(json.dumps(usage, indent=2))
    elif args.update:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(json.dumps(usage, indent=2) + "\n")
        print(f"✔ Updated {output_path}")
        # Print summary
        c = usage["credits"]
        d = c["daily_refresh"]
        m = c["breakdown"]["monthly"]
        print(f"  Daily:   {d['used']}/{d['limit']} ({d['remaining']} remaining)")
        print(f"  Monthly: {m['used']}/{m['limit']} ({m['remaining']} remaining)")
        print(f"  Today:   {usage['today']['tasks']} tasks, {usage['today']['credits_used']} credits")
    else:
        # Pretty print
        c = usage["credits"]
        d = c["daily_refresh"]
        m = c["breakdown"]["monthly"]
        print("═══ Manus Credit Usage ═══")
        print(f"  Daily:   {d['used']:>4}/{d['limit']} ({d['remaining']} remaining) [resets {d['reset_time']}]")
        print(f"  Monthly: {m['used']:>4}/{m['limit']} ({m['remaining']} remaining)")
        print(f"  Addon:   {c['breakdown']['addon']}")
        print(f"  All-time: {c['total_all_time']} credits across {usage['notes']['total_tasks_fetched']} tasks")
        print(f"\n  Today: {usage['today']['tasks']} tasks, {usage['today']['credits_used']} credits")
        for t in usage["today"]["breakdown"]:
            print(f"    {t['time']} | {t['credits']:>4} cr | {t['task']}")
        print(f"\n  Last updated: {usage['last_updated']}")


if __name__ == "__main__":
    main()
```

