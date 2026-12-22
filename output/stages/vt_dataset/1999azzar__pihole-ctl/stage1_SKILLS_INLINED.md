---
name: pihole-ctl
description: Manage and monitor local Pi-hole instance. Query FTL database for statistics (blocked ads, top clients) and control service via CLI. Use when user asks "how many ads blocked", "pihole status", or "update gravity".
---

# Pi-hole Controller

## Usage
- **Role**: Network Guardian.
- **Trigger**: "Check Pi-hole", "Adblock status", "Who is querying top domains?".
- **Output**: JSON stats or CLI command results.

## Capabilities
1.  **Statistics**: Query FTL database for accurate logs (Last 24h, Top Domains).
2.  **Management**: Enable/Disable blocking (`pihole enable/disable`).
3.  **Blocklists**: Update Gravity (`pihole -g`).
4.  **Audit**: Identify chatty clients or top blocked domains.

## Scripts
- `scripts/query_db.py`: Python script using native `sqlite3` library to query Pi-hole stats safely.
  - Requires read permission on `/etc/pihole/pihole-FTL.db`.
  - Usage: `python3 scripts/query_db.py --summary --hours 24`
  - Usage: `python3 scripts/query_db.py --top 10`

## Permissions
- **Database Access**: The user running this skill must have read access to `/etc/pihole/pihole-FTL.db`.
  - Recommended: Add user to `pihole` group (`usermod -aG pihole ubuntu`).
- **Management Commands**: `pihole` CLI commands (enable/disable) require `sudo` or must be run by a user with appropriate permissions.


## Reference Materials
- [Database Schema](references/db-schema.md)

## [Additional Markdown]

### references/db-schema.md

# Pi-hole Database Schema (pihole-FTL.db)

## Tables
- **queries**: Main log table.
  - `timestamp`: Unix timestamp
  - `domain`: Domain requested
  - `status`: 1=Blocked, 2=Allowed, 3=Allowed (Cache)
  - `client`: IP/Name of requestor

- **network**: Device discovery.
  - `hwaddr`: MAC Address
  - `name`: Hostname
  - `firstSeen`, `lastQuery`

## CLI Tools (`pihole`)
- `pihole -g`: Update Gravity (blocklists).
- `pihole -w <domain>`: Whitelist domain.
- `pihole -b <domain>`: Blacklist domain.
- `pihole status`: Check FTL service.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "1999azzar",
  "slug": "pihole-ctl",
  "displayName": "Pihole Ctl",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770940104244,
    "commit": "https://github.com/openclaw/skills/commit/7db880f3688242566d60e7bfd9c698f966fa8cd8"
  },
  "history": []
}
```

### scripts/query_db.py

```python
#!/usr/bin/env python3
import sqlite3
import json
import argparse
import time
import os

# Safe default DB Path
DEFAULT_DB_PATH = "/etc/pihole/pihole-FTL.db"

def query_db(db_path, query, params=None):
    """Run SQL query safely using python-sqlite3 (readonly connection preferred)"""
    if not os.path.exists(db_path):
        return {"error": f"Database file not found at {db_path}. Ensure you have read permissions."}
        
    try:
        # Connect in read-only mode using URI
        conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
        cursor = conn.cursor()
        
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
            
        rows = cursor.fetchall()
        conn.close()
        return rows
    except sqlite3.Error as e:
        return {"error": str(e)}

def get_summary(db_path, hours=24):
    timestamp = int(time.time()) - (hours * 3600)
    
    # Total Queries
    total_res = query_db(db_path, "SELECT count(*) FROM queries WHERE timestamp >= ?", (timestamp,))
    if isinstance(total_res, dict) and "error" in total_res: return total_res
    total = total_res[0][0] if total_res else 0
    
    # Blocked Queries (Common blocked status codes)
    blocked_res = query_db(db_path, "SELECT count(*) FROM queries WHERE timestamp >= ? AND status IN (1,4,5,6,7,8,9,10,11,14,15)", (timestamp,))
    blocked = blocked_res[0][0] if blocked_res else 0
    
    # Calculate percentage
    pct = (blocked / total * 100) if total > 0 else 0.0

    return {
        "period_hours": hours,
        "total_queries": total,
        "blocked_queries": blocked,
        "percent_blocked": round(pct, 2)
    }

def get_top_domains(db_path, limit=10, hours=24):
    timestamp = int(time.time()) - (hours * 3600)
    query = "SELECT domain, count(domain) as cnt FROM queries WHERE timestamp >= ? GROUP BY domain ORDER BY cnt DESC LIMIT ?"
    
    raw = query_db(db_path, query, (timestamp, limit))
    
    results = []
    if isinstance(raw, list):
        for row in raw:
            results.append({"domain": row[0], "count": row[1]})
            
    return results

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Query Pi-hole FTL Database Safely")
    parser.add_argument("--summary", action="store_true", help="Get summary stats")
    parser.add_argument("--top", type=int, help="Get top N domains")
    parser.add_argument("--hours", type=int, default=24, help="Time window in hours (default: 24)")
    parser.add_argument("--db", default=DEFAULT_DB_PATH, help=f"Path to FTL db (default: {DEFAULT_DB_PATH})")
    
    args = parser.parse_args()
    
    output = {}
    
    if args.summary:
        output["summary"] = get_summary(args.db, args.hours)
        
    if args.top:
        output["top_domains"] = get_top_domains(args.db, args.top, args.hours)
        
    print(json.dumps(output, indent=2))
```

