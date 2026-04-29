---
name: personal-finance
description: Manage personal finances, track spending by category, set budgets, and receive reminders for EMIs and one-time annual expenses. Use for logging expenses, checking budget status, or setting up financial reminders.
---

# Personal Finance

Track spending, manage budgets, and stay on top of recurring payments (EMIs) and one-time annual expenses using a local SQLite backend.

## Preset Categories
The skill starts with: `Food`, `Rent`, `Utilities`, `Travel`, `Entertainment`, `Shopping`, `Health`, `Misc`.

## Core Features
- **Categorized Tracking**: Log expenses into preset or custom categories.
- **Dynamic Categories**: Add new categories on the fly.
- **SQLite Backend**: All data is stored in `finance.db`.

## Setup
1. Run `scripts/init_db.py` to initialize the database (already done).
2. Ask the user if they want to add custom categories or set budgets for the presets.

## Logging Expenses
Record spends into `finance.db`. 
Example: "Spent 500 on Food for lunch" -> Insert into transactions table.

## Scheduled Tasks
- **Weekly Digest**: Summarize SQLite `transactions` table.
- **Reminders**: Check `schedules` table for EMIs and One-time spends.

## [Additional Markdown]

### references/finance_data.md

# Personal Finance Data

## Categories & Budgets
- Categories: []
- Monthly Budgets: {}

## Recurring Spends (EMIs)
- EMIs: []

## One-time Spends
- One-time: []

## Monthly Ledger
- Transactions: []


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aka-anoop",
  "slug": "personal-finance",
  "displayName": "Personal Finance Tracker",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770310867007,
    "commit": "https://github.com/clawdbot/skills/commit/adf22de6c8e169ceb80342e6233e813b5244e810"
  },
  "history": []
}
```

### scripts/init_db.py

```python
import sqlite3
import os
import sys

DB_PATH = os.path.expanduser("~/.openclaw/workspace/skills/personal-finance/finance.db")

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Categories table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            budget REAL DEFAULT 0
        )
    ''')
    
    # Transactions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_id INTEGER,
            amount REAL NOT NULL,
            description TEXT,
            date TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (category_id) REFERENCES categories (id)
        )
    ''')
    
    # Recurring (EMIs) and One-time table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS schedules (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT CHECK(type IN ('EMI', 'ONE_TIME')),
            name TEXT NOT NULL,
            amount REAL,
            frequency TEXT,
            due_date TEXT,
            last_notified TEXT,
            FOREIGN KEY (name) REFERENCES categories (name)
        )
    ''')
    
    # Default Categories
    presets = ['Food', 'Rent', 'Utilities', 'Travel', 'Entertainment', 'Shopping', 'Health', 'Misc']
    for cat in presets:
        cursor.execute("INSERT OR IGNORE INTO categories (name) VALUES (?)", (cat,))
    
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print(f"Database initialized at {DB_PATH}")
```

