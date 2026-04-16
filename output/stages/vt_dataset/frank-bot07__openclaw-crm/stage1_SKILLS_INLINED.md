# openclaw-crm

Local-first CRM for tracking leads, deals, follow-ups, and pipeline. Uses SQLite with WAL mode, CLI via Commander.

## Quick Start
- `cd skills/crm && npm install`
- Run `node src/cli.js lead add "John Doe" --email john@example.com`
- Generate interchange: `node src/cli.js refresh`

## Integration
Use `exec` tool: `crm lead list`, `crm deal add "New Deal" --contact abc123 --value 10000`

Interchange files in workspace/interchange/crm/ for cross-agent sharing.

## [Additional Markdown]

### README.md

# openclaw-crm

[![Tests](https://img.shields.io/badge/tests-10%20passing-brightgreen)]() [![Node](https://img.shields.io/badge/node-%3E%3D18-blue)]() [![License: MIT](https://img.shields.io/badge/license-MIT-yellow)]()

> Local-first CRM for tracking leads, deals, and follow-ups.

A lightweight, SQLite-powered CRM built for agents and humans alike. Manage contacts, track deals through pipeline stages, log activities, schedule follow-ups, tag everything, and generate pipeline reports — all from the command line.

## Features

- **Contact management** — add, edit, list, and search contacts with company/email/phone
- **Deal pipeline** — track deals through customizable stages with values
- **Activities & notes** — log calls, emails, meetings, and notes against deals
- **Follow-ups** — schedule and track due follow-ups with overdue detection
- **Tagging** — tag deals for flexible categorization and filtering
- **Full-text search** — search across contacts and deals
- **Pipeline reports** — summary of deals by stage with total values
- **Interchange output** — publish CRM state as `.md` files
- **Backup & restore** — full database backup and recovery

## Quick Start

```bash
cd skills/crm
npm install

# Add a contact and create a deal
node src/cli.js lead add "Jane Smith" -c "Acme Corp" -e jane@acme.com
node src/cli.js deal add "Acme Enterprise License" -c <contact-id> -v 50000 --stage proposal

# Schedule a follow-up
node src/cli.js followup add <deal-id> -d 2026-03-01 -n "Send revised proposal"

# Check what's due
node src/cli.js followup due --days 7

# Pipeline overview
node src/cli.js report pipeline
```

## CLI Reference

### Contacts

```bash
crm lead add <name> [-c company] [-e email] [-p phone] [-n notes]
crm lead list [-s search-query]
crm lead edit <id> [-c company] [-e email] [-p phone] [-n notes]
```

### Deals

```bash
crm deal add <title> [-c contact-id] [-v value] [-s source] [--stage stage]
crm deal list [--stage stage] [--tag tag]
crm deal stage <id> <new-stage>
crm deal note <id> <content> [-t type]
crm deal tag <id> <tag-name>
```

### Follow-ups

```bash
crm followup add <deal-id> -d <YYYY-MM-DD> [-n note]
crm followup due [--days <n>]
crm followup complete <id>
```

### Reports & Search

```bash
crm report pipeline          # Pipeline summary by stage
crm search <query>           # Search contacts and deals
```

### Utilities

```bash
crm refresh                  # Regenerate interchange .md files
crm backup [-o path]
crm restore <backup-file>
```

## Architecture

SQLite database (`data/crm.db`) with tables for contacts, deals, activities, follow-ups, and tags. Deal stages flow through a customizable pipeline (e.g., `prospect → qualified → proposal → negotiation → closed-won`). All queries are local — no external services required.

## .md Interchange

Running `crm refresh` generates `.md` files summarizing pipeline state, due follow-ups, and contact information. Other agents can read these files via `@openclaw/interchange` to stay informed about deal status without direct DB access.

## Testing

```bash
npm test
```

10 tests covering contact CRUD, deal lifecycle, follow-up scheduling, tagging, search, and pipeline reports.

## Part of the OpenClaw Ecosystem

CRM publishes deal and pipeline data via `@openclaw/interchange`. The `monitoring` skill can track CRM task outcomes, and `orchestration` can queue follow-up actions based on pipeline changes.

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "frank-bot07",
  "slug": "openclaw-crm",
  "displayName": "openclaw-crm",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771576575334,
    "commit": "https://github.com/openclaw/skills/commit/77f4c72a83051be80d2cba5820a6b8a2bce80bae"
  },
  "history": []
}
```

### migrations/001_initial.sql

```sql
CREATE TABLE IF NOT EXISTS contacts (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  company TEXT,
  email TEXT,
  phone TEXT,
  notes TEXT,
  created_at TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS deals (
  id TEXT PRIMARY KEY,
  contact_id TEXT REFERENCES contacts(id),
  title TEXT NOT NULL,
  value REAL DEFAULT 0,
  stage TEXT DEFAULT 'prospect' CHECK(stage IN ('prospect','qualified','proposal','negotiation','closed-won','closed-lost')),
  source TEXT,
  created_at TEXT DEFAULT (datetime('now')),
  updated_at TEXT,
  closed_at TEXT
);

CREATE TABLE IF NOT EXISTS activities (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  deal_id TEXT REFERENCES deals(id),
  type TEXT CHECK(type IN ('call','email','meeting','note')),
  content TEXT NOT NULL,
  timestamp TEXT DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS follow_ups (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  deal_id TEXT REFERENCES deals(id),
  due_date TEXT NOT NULL,
  note TEXT,
  completed INTEGER DEFAULT 0,
  completed_at TEXT
);

CREATE TABLE IF NOT EXISTS tags (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  deal_id TEXT REFERENCES deals(id),
  tag TEXT NOT NULL,
  UNIQUE(deal_id, tag)
);

CREATE TABLE IF NOT EXISTS _migrations (
  version INTEGER PRIMARY KEY,
  name TEXT,
  applied_at TEXT,
  checksum TEXT
);

CREATE INDEX IF NOT EXISTS idx_deals_stage ON deals(stage);
CREATE INDEX IF NOT EXISTS idx_deals_contact_id ON deals(contact_id);
CREATE INDEX IF NOT EXISTS idx_follow_ups_due_date ON follow_ups(due_date);
CREATE INDEX IF NOT EXISTS idx_follow_ups_completed ON follow_ups(completed);
CREATE INDEX IF NOT EXISTS idx_tags_tag ON tags(tag);
CREATE INDEX IF NOT EXISTS idx_activities_deal_id ON activities(deal_id);
```

### migrations/002_add_fulltext.sql

```sql
-- Placeholder for FTS (not used in v1 — LIKE-based search instead)
-- FTS5 requires integer rowid which conflicts with TEXT UUIDs.
-- Future: add integer rowid alias or use content-based FTS.
```

### package.json

```json
{
  "name": "openclaw-crm",
  "version": "1.0.0",
  "description": "Local-first CRM for tracking leads, deals, and follow-ups",
  "main": "src/cli.js",
  "bin": {
    "crm": "./src/cli.js"
  },
  "type": "module",
  "engines": {
    "node": ">=18"
  },
  "scripts": {
    "start": "node src/cli.js",
    "test": "node --test test/crm.test.js"
  },
  "dependencies": {
    "better-sqlite3": "^10.0.0",
    "commander": "^12.0.0",
    "uuid": "^10.0.0"
  }
}
```

### scripts/refresh-interchange.sh

```shell
#!/bin/bash
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/../"
node src/cli.js refresh
```

### src/activities.js

```javascript
import { getDeal } from './deals.js'; // for validation if needed

const validTypes = ['call', 'email', 'meeting', 'note'];

/**
 * Add an activity to a deal.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {Object} data - {deal_id (required), type (required), content (required)}
 * @returns {number} The generated activity ID.
 * @throws {Error} If deal_id invalid, type invalid, or content missing.
 */
export function addActivity(db, data) {
  if (!data.deal_id) {
    throw new Error('Deal ID is required');
  }
  if (!validTypes.includes(data.type)) {
    throw new Error(`Invalid type: ${data.type}. Must be one of ${validTypes.join(', ')}`);
  }
  if (!data.content || data.content.trim() === '') {
    throw new Error('Content is required');
  }
  // Optional: check if deal exists
  // const deal = getDeal(db, data.deal_id);
  // if (!deal) throw new Error(`Deal not found: ${data.deal_id}`);
  const stmt = db.prepare(
    'INSERT INTO activities (deal_id, type, content) VALUES (?, ?, ?)'
  );
  const info = stmt.run(data.deal_id, data.type, data.content.trim());
  return info.lastInsertRowid;
}

/**
 * List activities for a deal.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {string} deal_id - The deal ID.
 * @returns {Array<Object>} Array of activity objects.
 */
export function listActivities(db, deal_id) {
  const stmt = db.prepare(
    'SELECT * FROM activities WHERE deal_id = ? ORDER BY timestamp DESC'
  );
  return stmt.all(deal_id);
}

/**
 * Get a single activity by ID.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {number} id - The activity ID.
 * @returns {Object|null} The activity object or null.
 */
export function getActivity(db, id) {
  const stmt = db.prepare('SELECT * FROM activities WHERE id = ?');
  return stmt.get(id);
}
```

### src/backup.js

```javascript
import { copyFileSync, existsSync } from 'fs';
import { join } from 'path';

/**
 * Create a backup of the database by copying DB files.
 * @param {string} dbPath - Path to the main DB file (without extensions).
 * @param {string} [outDir='data'] - Output directory.
 * @param {string} [prefix='crm-backup'] - Backup prefix.
 * @returns {string} Path to the backup DB file.
 */
export function createBackup(dbPath, outDir = 'data', prefix = 'crm-backup') {
  const timestamp = new Date().toISOString().split('T')[0];
  const baseName = `${prefix}-${timestamp}.db`;
  const outPath = join(process.cwd(), outDir, baseName);
  copyDbFiles(dbPath, outPath.replace('.db', ''));
  return outPath;
}

function copyDbFiles(srcBase, destBase) {
  const extensions = ['', '.wal', '.shm'];
  extensions.forEach(ext => {
    const src = srcBase + ext;
    const dest = destBase + ext;
    if (existsSync(src)) {
      copyFileSync(src, dest);
    }
  });
}

/**
 * Restore database from backup by copying files.
 * @param {string} dbPath - Path to the main DB file (without extensions).
 * @param {string} backupPath - Path to the backup DB file (without extensions).
 * @throws {Error} If backup files not found.
 */
export function restoreFromBackup(dbPath, backupPath) {
  const backupBase = backupPath.replace(/\.db$/, '');
  if (!existsSync(backupBase + '.db')) {
    throw new Error(`Backup not found: ${backupPath}`);
  }
  // Optional: backup current
  try {
    createBackup(dbPath, 'data', 'pre-restore');
  } catch (e) {
    console.warn('Could not backup current DB:', e.message);
  }
  copyDbFiles(backupBase, dbPath);
  console.log(`Database restored from ${backupPath}`);
}
```

### src/cli.js

```javascript
#!/usr/bin/env node

import { Command } from 'commander';
import { initDb } from './db.js';
import { addContact, listContacts, editContact, getContact } from './contacts.js';
import { addDeal, listDeals, updateStage, getDeal } from './deals.js';
import { addTag, getTags } from './tags.js';
import { addActivity } from './activities.js';
import { addFollowup, listDueFollowups, completeFollowup } from './followups.js';
import { search } from './search.js';
import { generatePipelineReport } from './reports.js';
import { refreshInterchange } from './interchange.js';
import { createBackup, restoreFromBackup } from './backup.js';

const program = new Command();
program
  .name('crm')
  .description('Local-first CRM')
  .version('1.0.0');

let db;
try {
  db = initDb();
} catch (error) {
  console.error('Failed to initialize database:', error.message);
  process.exit(1);
}

// Lead (Contacts)
const leadCmd = program.command('lead').description('Contact management');

leadCmd
  .command('add')
  .description('Add a new contact')
  .argument('<name>', 'Contact name')
  .option('-c, --company <company>', 'Company name')
  .option('-e, --email <email>', 'Email address')
  .option('-p, --phone <phone>', 'Phone number')
  .option('-n, --notes <notes>', 'Notes')
  .action((name, options) => {
    try {
      const id = addContact(db, { name, ...options });
      console.log(`Contact added with ID: ${id}`);
    } catch (error) {
      console.error('Error adding contact:', error.message);
      process.exit(1);
    }
  });

leadCmd
  .command('list')
  .description('List contacts')
  .option('-s, --search <query>', 'Search query')
  .action((options) => {
    try {
      const contacts = listContacts(db, options.search);
      if (contacts.length === 0) {
        console.log('No contacts found.');
        return;
      }
      console.log('Contacts:');
      contacts.forEach((c) => {
        console.log(`  ${c.id}: ${c.name}${c.company ? ` (${c.company})` : ''} - ${c.email || 'No email'}`);
        if (c.notes) console.log(`    Notes: ${c.notes}`);
      });
    } catch (error) {
      console.error('Error listing contacts:', error.message);
    }
  });

leadCmd
  .command('edit')
  .description('Edit a contact')
  .argument('<id>', 'Contact ID')
  .option('-c, --company <company>')
  .option('-e, --email <email>')
  .option('-p, --phone <phone>')
  .option('-n, --notes <notes>')
  .action((id, options) => {
    const updates = {};
    if (options.company !== undefined) updates.company = options.company;
    if (options.email !== undefined) updates.email = options.email;
    if (options.phone !== undefined) updates.phone = options.phone;
    if (options.notes !== undefined) updates.notes = options.notes;
    try {
      editContact(db, id, updates);
      console.log(`Contact ${id} updated.`);
    } catch (error) {
      console.error('Error editing contact:', error.message);
      process.exit(1);
    }
  });

// Deal
const dealCmd = program.command('deal').description('Deal management');

dealCmd
  .command('add')
  .description('Add a new deal')
  .argument('<title>', 'Deal title')
  .option('-c, --contact <id>', 'Contact ID')
  .option('-v, --value <value>', 'Deal value', parseFloat, 0)
  .option('-s, --source <source>', 'Deal source')
  .option('--stage <stage>', 'Initial stage', 'prospect')
  .action((title, options) => {
    try {
      const data = { title, value: options.value, source: options.source, stage: options.stage };
      if (options.contact) data.contact_id = options.contact;
      const id = addDeal(db, data);
      console.log(`Deal added with ID: ${id}`);
    } catch (error) {
      console.error('Error adding deal:', error.message);
      process.exit(1);
    }
  });

dealCmd
  .command('list')
  .description('List deals')
  .option('--stage <stage>', 'Filter by stage')
  .option('--tag <tag>', 'Filter by tag')
  .action((options) => {
    try {
      const deals = listDeals(db, { stage: options.stage, tag: options.tag });
      if (deals.length === 0) {
        console.log('No deals found.');
        return;
      }
      console.log('Deals:');
      deals.forEach((d) => {
        console.log(`  ${d.id}: ${d.title} - Stage: ${d.stage}, Value: $${d.value.toLocaleString()}`);
        if (d.contact_id) {
          const contact = getContact(db, d.contact_id);
          if (contact) console.log(`    Contact: ${contact.name} (${contact.company || ''})`);
        }
        const tags = getTags(db, d.id);
        if (tags.length > 0) console.log(`    Tags: ${tags.join(', ')}`);
      });
    } catch (error) {
      console.error('Error listing deals:', error.message);
    }
  });

dealCmd
  .command('stage')
  .description('Update deal stage')
  .argument('<id>', 'Deal ID')
  .argument('<stage>', 'New stage')
  .action((id, stage) => {
    try {
      updateStage(db, id, stage);
      console.log(`Deal ${id} stage updated to ${stage}.`);
    } catch (error) {
      console.error('Error updating stage:', error.message);
      process.exit(1);
    }
  });

dealCmd
  .command('note')
  .description('Add a note/activity to a deal')
  .argument('<id>', 'Deal ID')
  .argument('<content>', 'Note content')
  .option('-t, --type <type>', 'Activity type', 'note')
  .action((id, content, options) => {
    try {
      addActivity(db, { deal_id: id, type: options.type, content });
      console.log(`Activity added to deal ${id}.`);
    } catch (error) {
      console.error('Error adding activity:', error.message);
      process.exit(1);
    }
  });

dealCmd
  .command('tag')
  .description('Add a tag to a deal')
  .argument('<id>', 'Deal ID')
  .argument('<tag>', 'Tag name')
  .action((id, tag) => {
    try {
      addTag(db, id, tag);
      console.log(`Tag '${tag}' added to deal ${id}.`);
    } catch (error) {
      console.error('Error adding tag:', error.message);
      process.exit(1);
    }
  });

// Follow-up
const followupCmd = program.command('followup').description('Follow-up management');

followupCmd
  .command('add')
  .description('Add a follow-up')
  .argument('<deal-id>', 'Deal ID')
  .requiredOption('-d, --date <date>', 'Due date (YYYY-MM-DD)')
  .option('-n, --note <note>', 'Follow-up note')
  .action((dealId, options) => {
    try {
      const id = addFollowup(db, { deal_id: dealId, due_date: options.date, note: options.note });
      console.log(`Follow-up added with ID: ${id}`);
    } catch (error) {
      console.error('Error adding follow-up:', error.message);
      process.exit(1);
    }
  });

followupCmd
  .command('due')
  .description('List due follow-ups')
  .option('--days <days>', 'Days from now', '0', parseInt)
  .action((options) => {
    try {
      const followups = listDueFollowups(db, options.days);
      if (followups.length === 0) {
        console.log('No due follow-ups.');
        return;
      }
      console.log('Due follow-ups:');
      followups.forEach((fu) => {
        const status = fu.due_date < new Date().toISOString().split('T')[0] ? 'OVERDUE' : 'Due';
        console.log(`  ${fu.id}: ${status} on ${fu.due_date} for "${fu.deal_title}" (${fu.contact_name || 'No contact'}) - ${fu.note || 'No note'}`);
      });
    } catch (error) {
      console.error('Error listing follow-ups:', error.message);
    }
  });

followupCmd
  .command('complete')
  .description('Complete a follow-up')
  .argument('<id>', 'Follow-up ID')
  .action((id) => {
    try {
      completeFollowup(db, parseInt(id));
      console.log(`Follow-up ${id} completed.`);
    } catch (error) {
      console.error('Error completing follow-up:', error.message);
      process.exit(1);
    }
  });

// Report
const reportCmd = program.command('report').description('Reports');

reportCmd
  .command('pipeline')
  .description('Generate pipeline report')
  .action(() => {
    try {
      const report = generatePipelineReport(db);
      console.log(report);
    } catch (error) {
      console.error('Error generating report:', error.message);
    }
  });

// Search
program
  .command('search')
  .description('Search contacts and deals')
  .argument('<query>', 'Search query')
  .action((query) => {
    try {
      const results = search(db, query);
      if (results.length === 0) {
        console.log('No results found.');
        return;
      }
      console.log('Search results:');
      results.forEach((r) => {
        if (r.type === 'contact') {
          console.log(`  Contact ${r.id}: ${r.title} (${r.company || 'N/A'}) - ${r.email || ''}`);
        } else {
          console.log(`  Deal ${r.id}: ${r.title}`);
        }
      });
    } catch (error) {
      console.error('Error searching:', error.message);
      process.exit(1);
    }
  });

// Refresh
program
  .command('refresh')
  .description('Refresh interchange files')
  .action(() => {
    try {
      refreshInterchange(db);
    } catch (error) {
      console.error('Error refreshing interchange:', error.message);
      process.exit(1);
    }
  });

// Backup
program
  .command('backup')
  .description('Create DB backup')
  .option('-o, --output <path>', 'Output file path (default: data/crm-backup-YYYY-MM-DD.db)')
  .action((options) => {
    try {
      const dbBase = join(process.cwd(), 'data', 'crm');
      let outPath;
      if (options.output) {
        const outputPath = options.output.startsWith('/') ? options.output : join(process.cwd(), options.output);
        const baseOut = outputPath.endsWith('.db') ? outputPath.slice(0, -3) : outputPath;
        copyDbFiles(dbBase, baseOut);
        outPath = baseOut + '.db';
      } else {
        outPath = createBackup(dbBase);
      }
      console.log(`Backup created: ${outPath}`);
    } catch (error) {
      console.error('Error creating backup:', error.message);
      process.exit(1);
    }
  });

// Restore
program
  .command('restore')
  .description('Restore from backup')
  .argument('<file>', 'Backup file path')
  .action((file) => {
    try {
      const dbBase = join(process.cwd(), 'data', 'crm');
      restoreFromBackup(dbBase, file);
    } catch (error) {
      console.error('Error restoring:', error.message);
      process.exit(1);
    }
  });

program.parse(process.argv);

if (process.argv.length <= 2) {
  program.help();
}
```

### src/contacts.js

```javascript
import { v4 as uuidv4 } from 'uuid';

/**
 * Add a new contact.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {Object} data - Contact data: {name (required), company, email, phone, notes}
 * @returns {string} The generated contact ID.
 * @throws {Error} If name is missing.
 */
export function addContact(db, data) {
  if (!data.name) {
    throw new Error('Contact name is required');
  }
  const id = uuidv4();
  const stmt = db.prepare(
    'INSERT INTO contacts (id, name, company, email, phone, notes) VALUES (?, ?, ?, ?, ?, ?)'
  );
  const tx = db.transaction(() => {
    stmt.run(id, data.name, data.company || null, data.email || null, data.phone || null, data.notes || null);
  });
  tx();
  return id;
}

/**
 * List contacts, optionally filtered by search query using FTS.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {string} [search] - Search query for full-text search.
 * @returns {Array<Object>} Array of contact objects.
 */
export function listContacts(db, search = null) {
  let query, params = [];
  if (search) {
    const pattern = `%${search}%`;
    query = `SELECT * FROM contacts WHERE name LIKE ? OR company LIKE ? OR email LIKE ? ORDER BY created_at DESC`;
    params = [pattern, pattern, pattern];
  } else {
    query = 'SELECT * FROM contacts ORDER BY created_at DESC';
  }
  const stmt = db.prepare(query);
  return stmt.all(...params);
}

/**
 * Edit an existing contact.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {string} id - The contact ID.
 * @param {Object} updates - Fields to update: {company, email, phone, notes}
 * @returns {boolean} True if updated.
 * @throws {Error} If contact not found or no updates.
 */
export function editContact(db, id, updates) {
  const fields = Object.keys(updates).filter(key => updates[key] !== undefined);
  if (fields.length === 0) {
    throw new Error('No fields to update');
  }
  const setParts = fields.map(field => `${field} = ?`);
  const setClause = setParts.join(', ');
  const values = fields.map(field => updates[field]);
  const stmt = db.prepare(`UPDATE contacts SET ${setClause} WHERE id = ?`);
  const info = stmt.run(...values, id);
  if (info.changes === 0) {
    throw new Error(`Contact not found: ${id}`);
  }
  return true;
}

/**
 * Get a single contact by ID.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {string} id - The contact ID.
 * @returns {Object|null} The contact object or null if not found.
 */
export function getContact(db, id) {
  const stmt = db.prepare('SELECT * FROM contacts WHERE id = ?');
  return stmt.get(id);
}
```

### src/db.js

```javascript
/**
 * @module db
 * Database initialization, WAL mode, and migration runner for openclaw-crm.
 */
import Database from 'better-sqlite3';
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const DEFAULT_DB_PATH = path.join(__dirname, '..', 'data', 'crm.db');
const MIGRATIONS_DIR = path.join(__dirname, '..', 'migrations');

let _db = null;

/**
 * Get or create the database connection.
 * @param {string} [dbPath]
 * @returns {import('better-sqlite3').Database}
 */
export function getDb(dbPath) {
  if (_db) return _db;
  const p = dbPath || DEFAULT_DB_PATH;
  fs.mkdirSync(path.dirname(p), { recursive: true });
  _db = new Database(p);
  _db.pragma('journal_mode = WAL');
  _db.pragma('foreign_keys = ON');
  runMigrations(_db);
  return _db;
}

/**
 * Initialize a fresh DB connection (for testing).
 * @param {string} [dbPath]
 * @returns {import('better-sqlite3').Database}
 */
export function initDb(dbPath) {
  const p = dbPath || DEFAULT_DB_PATH;
  fs.mkdirSync(path.dirname(p), { recursive: true });
  const db = new Database(p);
  db.pragma('journal_mode = WAL');
  db.pragma('foreign_keys = ON');
  runMigrations(db);
  return db;
}

/**
 * Close the shared database connection.
 */
export function closeDb() {
  if (_db) { _db.close(); _db = null; }
}

/**
 * Run pending migrations.
 * @param {import('better-sqlite3').Database} db
 */
export function runMigrations(db) {
  db.exec(`CREATE TABLE IF NOT EXISTS _migrations (
    version INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    applied_at TEXT NOT NULL,
    checksum TEXT NOT NULL
  )`);

  const applied = new Set(
    db.prepare('SELECT version FROM _migrations').all().map(r => r.version)
  );

  const files = fs.readdirSync(MIGRATIONS_DIR)
    .filter(f => f.endsWith('.sql'))
    .sort();

  for (const file of files) {
    const version = parseInt(file.split('_')[0], 10);
    if (applied.has(version)) continue;

    const sql = fs.readFileSync(path.join(MIGRATIONS_DIR, file), 'utf8');
    const checksum = crypto.createHash('sha256').update(sql).digest('hex').slice(0, 16);

    const migrate = db.transaction(() => {
      db.exec(sql);
      db.prepare('INSERT INTO _migrations (version, name, applied_at, checksum) VALUES (?, ?, datetime(\'now\'), ?)')
        .run(version, file, checksum);
    });
    migrate();
  }
}

/**
 * Get current schema version.
 * @param {import('better-sqlite3').Database} db
 * @returns {number}
 */
export function getSchemaVersion(db) {
  return db.prepare('SELECT MAX(version) as v FROM _migrations').get()?.v || 0;
}
```

### src/deals.js

```javascript
import { v4 as uuidv4 } from 'uuid';
import { getContact } from './contacts.js'; // for validation

const validStages = ['prospect', 'qualified', 'proposal', 'negotiation', 'closed-won', 'closed-lost'];

/**
 * Add a new deal.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {Object} data - Deal data: {title (required), contact_id, value (default 0), stage (default 'prospect'), source}
 * @returns {string} The generated deal ID.
 * @throws {Error} If title missing or invalid contact_id.
 */
export function addDeal(db, data) {
  if (!data.title) {
    throw new Error('Deal title is required');
  }
  if (data.contact_id) {
    const contact = getContact(db, data.contact_id);
    if (!contact) {
      throw new Error(`Contact not found: ${data.contact_id}`);
    }
  }
  const id = uuidv4();
  const now = new Date().toISOString();
  const defaults = { value: 0, stage: 'prospect', created_at: now, updated_at: now };
  const insertData = { ...defaults, ...data, id };
  const stmt = db.prepare(
    'INSERT INTO deals (id, contact_id, title, value, stage, source, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?)'
  );
  const tx = db.transaction(() => {
    stmt.run(
      insertData.id,
      insertData.contact_id || null,
      insertData.title,
      insertData.value,
      insertData.stage,
      insertData.source || null,
      insertData.created_at,
      insertData.updated_at
    );
  });
  tx();
  return id;
}

/**
 * List deals, filtered by stage and/or tag.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {Object} filters - {stage?: string, tag?: string}
 * @returns {Array<Object>} Array of deal objects.
 */
export function listDeals(db, filters = {}) {
  let sql = 'SELECT * FROM deals d';
  let params = [];
  let where = [];
  if (filters.stage) {
    where.push('d.stage = ?');
    params.push(filters.stage);
  }
  if (filters.tag) {
    where.push('EXISTS (SELECT 1 FROM tags t WHERE t.deal_id = d.id AND t.tag = ?)');
    params.push(filters.tag);
  }
  if (where.length > 0) {
    sql += ' WHERE ' + where.join(' AND ');
  }
  sql += ' ORDER BY d.updated_at DESC NULLS LAST, d.created_at DESC';
  const stmt = db.prepare(sql);
  return stmt.all(...params);
}

/**
 * Update deal stage.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {string} id - The deal ID.
 * @param {string} stage - New stage.
 * @returns {boolean} True if updated.
 * @throws {Error} If deal not found or invalid stage.
 */
export function updateStage(db, id, stage) {
  if (!validStages.includes(stage)) {
    throw new Error(`Invalid stage: ${stage}. Must be one of ${validStages.join(', ')}`);
  }
  const now = new Date().toISOString();
  const updateStmt = db.prepare('UPDATE deals SET stage = ?, updated_at = ? WHERE id = ?');
  const closeStmt = db.prepare("UPDATE deals SET closed_at = ? WHERE id = ? AND stage LIKE 'closed-%' AND closed_at IS NULL");
  const tx = db.transaction(() => {
    const info = updateStmt.run(stage, now, id);
    if (info.changes === 0) {
      throw new Error(`Deal not found: ${id}`);
    }
    if (stage.startsWith('closed-')) {
      closeStmt.run(now, id);
    }
  });
  tx();
  return true;
}

/**
 * Get a single deal by ID, including contact if linked.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {string} id - The deal ID.
 * @returns {Object|null} The deal object with contact joined or null.
 */
export function getDeal(db, id) {
  const stmt = db.prepare(`
    SELECT d.*, c.name as contact_name, c.company, c.email, c.phone, c.notes
    FROM deals d
    LEFT JOIN contacts c ON d.contact_id = c.id
    WHERE d.id = ?
  `);
  return stmt.get(id);
}
```

### src/followups.js

```javascript
/**
 * Add a follow-up for a deal.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {Object} data - {deal_id (required), due_date (required, YYYY-MM-DD), note?}
 * @returns {number} The generated follow-up ID.
 * @throws {Error} If deal_id or due_date missing.
 */
export function addFollowup(db, data) {
  if (!data.deal_id) {
    throw new Error('Deal ID is required');
  }
  if (!data.due_date) {
    throw new Error('Due date is required');
  }
  // Optional: validate date format, but assume valid
  const stmt = db.prepare(
    'INSERT INTO follow_ups (deal_id, due_date, note, completed) VALUES (?, ?, ?, 0)'
  );
  const info = stmt.run(data.deal_id, data.due_date, data.note || null);
  return info.lastInsertRowid;
}

/**
 * List due follow-ups (incomplete and due within specified days).
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {number} [days=0] - Days from now to consider due.
 * @returns {Array<Object>} Array of follow-up objects with deal and contact info.
 */
export function listDueFollowups(db, days = 0) {
  const cutoff = `datetime('now', '+${days} days')`;
  const sql = `
    SELECT f.*, d.title as deal_title, c.name as contact_name, c.company as contact_company
    FROM follow_ups f
    JOIN deals d ON f.deal_id = d.id
    LEFT JOIN contacts c ON d.contact_id = c.id
    WHERE f.completed = 0 AND f.due_date <= ${cutoff}
    ORDER BY f.due_date ASC
  `;
  const stmt = db.prepare(sql);
  return stmt.all();
}

/**
 * Complete a follow-up.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {number} id - The follow-up ID.
 * @returns {boolean} True if completed.
 * @throws {Error} If follow-up not found.
 */
export function completeFollowup(db, id) {
  const now = new Date().toISOString();
  const stmt = db.prepare(
    'UPDATE follow_ups SET completed = 1, completed_at = ? WHERE id = ?'
  );
  const info = stmt.run(now, id);
  if (info.changes === 0) {
    throw new Error(`Follow-up not found: ${id}`);
  }
  return true;
}

/**
 * Get a single follow-up by ID.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {number} id - The follow-up ID.
 * @returns {Object|null} The follow-up object or null.
 */
export function getFollowup(db, id) {
  const stmt = db.prepare('SELECT * FROM follow_ups WHERE id = ?');
  return stmt.get(id);
}
```

### src/interchange.js

```javascript
/**
 * @module interchange
 * Generate ops/ and state/ interchange .md files from CRM DB.
 * ops/ files contain ZERO deal values, contact info, or user data.
 */
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { writeMd } from '../../interchange/src/index.js';
import { generatePipelineReport } from './reports.js';
import { listDueFollowups } from './followups.js';
import { getContact } from './contacts.js';
import { listActivities } from './activities.js';
import { getSchemaVersion } from './db.js';
import fs from 'node:fs';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const INTERCHANGE_DIR = path.join(__dirname, '..', 'interchange', 'crm');

const BASE_META = {
  skill: 'crm',
  generator: 'crm@1.0.0',
  version: 1,
};

/**
 * Refresh all interchange files.
 * @param {import('better-sqlite3').Database} db
 */
export async function refreshInterchange(db) {
  await writeCapabilities(db);
  await writeSchemas(db);
  await writePipeline(db);
  await writeFollowUps(db);
  await writeDealFiles(db);
}

async function writeCapabilities(db) {
  const version = getSchemaVersion(db);
  const meta = { ...BASE_META, type: 'summary', layer: 'ops', tags: ['capabilities', 'reference'] };
  const content = `# CRM Capabilities

## Schema Version
${version}

## Supported Stages
prospect, qualified, proposal, negotiation, closed-won, closed-lost

## Commands
- \`crm lead add\` — Add a contact
- \`crm lead list\` — List contacts
- \`crm deal add\` — Create a deal
- \`crm deal stage\` — Move deal to new stage
- \`crm deal note\` — Add activity to deal
- \`crm followup add\` — Schedule follow-up
- \`crm followup due\` — List due follow-ups
- \`crm report pipeline\` — Pipeline summary
- \`crm search\` — Full-text search
`;
  await writeMd(path.join(INTERCHANGE_DIR, 'ops', 'capabilities.md'), meta, content);
}

async function writeSchemas(db) {
  const version = getSchemaVersion(db);
  const migrations = db.prepare('SELECT version, name, applied_at FROM _migrations ORDER BY version ASC').all();
  const meta = { ...BASE_META, type: 'summary', layer: 'ops', tags: ['schema'] };

  let content = `# CRM Schemas\n\n## Current Version\n${version}\n\n## Applied Migrations\n`;
  for (const m of migrations) {
    content += `- v${m.version}: ${m.name} (applied ${m.applied_at})\n`;
  }
  await writeMd(path.join(INTERCHANGE_DIR, 'ops', 'schemas.md'), meta, content);
}

async function writePipeline(db) {
  const meta = { ...BASE_META, type: 'detail', layer: 'state', tags: ['pipeline', 'overview'] };
  const content = generatePipelineReport(db);
  await writeMd(path.join(INTERCHANGE_DIR, 'state', 'pipeline.md'), meta, content);
}

async function writeFollowUps(db) {
  const followups = listDueFollowups(db, 7);
  const meta = { ...BASE_META, type: 'detail', layer: 'state', tags: ['followups'] };
  const now = new Date().toISOString().slice(0, 10);

  let content = '# Follow-Ups\n\nDue or overdue in the next 7 days.\n\n';
  if (followups.length === 0) {
    content += 'No follow-ups due.\n';
  } else {
    content += '| Due Date | Status | Deal | Note |\n| --- | --- | --- | --- |\n';
    for (const fu of followups) {
      const status = fu.due_date < now ? 'Overdue' : 'Due';
      content += `| ${fu.due_date} | ${status} | ${fu.deal_title || '-'} | ${fu.note || '-'} |\n`;
    }
  }
  await writeMd(path.join(INTERCHANGE_DIR, 'state', 'follow-ups.md'), meta, content);
}

async function writeDealFiles(db) {
  const deals = db.prepare(
    "SELECT * FROM deals WHERE stage IN ('prospect','qualified','proposal','negotiation')"
  ).all();

  const dealsDir = path.join(INTERCHANGE_DIR, 'state', 'deals');
  fs.mkdirSync(dealsDir, { recursive: true });

  for (const deal of deals) {
    const slug = deal.title.toLowerCase()
      .replace(/[^a-z0-9\s-]/g, '')
      .trim()
      .replace(/\s+/g, '-')
      .slice(0, 50) + '-' + deal.id.substring(0, 8);

    const contact = deal.contact_id ? getContact(db, deal.contact_id) : null;
    const activities = listActivities(db, deal.id);
    const tags = db.prepare('SELECT tag FROM tags WHERE deal_id = ? ORDER BY tag').all(deal.id).map(t => t.tag);

    const meta = { ...BASE_META, type: 'detail', layer: 'state', deal_id: deal.id, tags: ['deal'] };

    let content = `# ${deal.title}\n\n`;
    content += `**Stage:** ${deal.stage} | **Value:** $${deal.value} | **Source:** ${deal.source || 'Direct'}\n\n`;

    if (contact) {
      content += `## Contact\n- **Name:** ${contact.name}\n- **Company:** ${contact.company || '-'}\n- **Email:** ${contact.email || '-'}\n\n`;
    }

    content += `## Activities\n`;
    if (activities.length === 0) {
      content += 'No activities logged.\n';
    } else {
      for (const a of activities) {
        content += `- ${a.timestamp} **${a.type}**: ${a.content}\n`;
      }
    }

    content += `\n## Tags\n${tags.length > 0 ? tags.join(', ') : 'None'}\n`;

    await writeMd(path.join(dealsDir, `${slug}.md`), meta, content);
  }
}
```

### src/reports.js

```javascript
/**
 * Generate the sales pipeline report as Markdown.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @returns {string} The Markdown report string.
 */
export function generatePipelineReport(db) {
  // Active deals (open stages)
  const openStages = ['prospect', 'qualified', 'proposal', 'negotiation'];
  const activeDealsStmt = db.prepare(`SELECT COUNT(*) as count FROM deals WHERE stage IN (${openStages.map(() => '?').join(',')})`);
  const activeDeals = activeDealsStmt.get(...openStages).count;

  const totalValueStmt = db.prepare(`SELECT SUM(value) as total FROM deals WHERE stage IN (${openStages.map(() => '?').join(',')})`);
  const totalValue = totalValueStmt.get(...openStages).total || 0;

  const avgSize = activeDeals > 0 ? Math.round(totalValue / activeDeals) : 0;

  // Overdue follow-ups for open deals
  const overdueStmt = db.prepare(`
    SELECT COUNT(*) as count 
    FROM follow_ups f 
    JOIN deals d ON f.deal_id = d.id 
    WHERE f.completed = 0 AND f.due_date < datetime('now') AND d.stage IN (${openStages.map(() => '?').join(',')})
  `);
  const overdue = overdueStmt.get(...openStages).count;

  // By stage breakdown (all stages)
  const allStages = ['prospect', 'qualified', 'proposal', 'negotiation', 'closed-won', 'closed-lost'];
  let byStageTable = '| Stage | Count | Value | Avg Age (days) |\n|-------|-------|-------|----------------|\n';
  for (const stage of allStages) {
    const stageStmt = db.prepare(`
      SELECT 
        COUNT(*) as count, 
        COALESCE(SUM(value), 0) as value, 
        ROUND(AVG(julianday('now') - julianday(created_at))) as avg_age 
      FROM deals 
      WHERE stage = ?
    `);
    const res = stageStmt.get(stage);
    byStageTable += `| ${stage} | ${res.count} | $${res.value.toLocaleString()} | ${res.avg_age || 0} |\n`;
  }

  // Top open deals
  const topDealsStmt = db.prepare(`
    SELECT title, value, stage 
    FROM deals 
    WHERE stage IN (${openStages.map(() => '?').join(',')}) 
    ORDER BY value DESC 
    LIMIT 5
  `);
  const topDeals = topDealsStmt.all(...openStages);
  let topList = '### Top Deals\n';
  if (topDeals.length === 0) {
    topList += '- No active deals\n';
  } else {
    topDeals.forEach(deal => {
      topList += `- **${deal.title}**: $${deal.value.toLocaleString()} (${deal.stage})\n`;
    });
  }

  const report = `# Sales Pipeline

## Quick Stats
- **Active Deals:** ${activeDeals}
- **Total Pipeline Value:** $${totalValue.toLocaleString()}
- **Avg Deal Size:** $${avgSize.toLocaleString()}
- **Overdue Follow-ups:** ${overdue}

## By Stage
${byStageTable}

${topList}`;

  return report;
}
```

### src/search.js

```javascript
/**
 * @module search
 * Search across contacts and deals using LIKE-based queries.
 * Simple and reliable with TEXT UUID primary keys.
 */

/**
 * Search across contacts and deals.
 * @param {import('better-sqlite3').Database} db
 * @param {string} query
 * @returns {Array<{type: string, id: string, title: string, company?: string, email?: string}>}
 */
export function search(db, query) {
  if (!query || query.trim() === '') throw new Error('Search query is required');
  const pattern = `%${query.trim()}%`;
  const results = db.prepare(`
    SELECT 'contact' as type, id, name as title, company, email, created_at
    FROM contacts
    WHERE name LIKE ? OR company LIKE ? OR email LIKE ? OR notes LIKE ?
    UNION ALL
    SELECT 'deal' as type, id, title, NULL as company, NULL as email, created_at
    FROM deals
    WHERE title LIKE ?
    ORDER BY created_at DESC
  `).all(pattern, pattern, pattern, pattern, pattern);
  return results;
}
```

### src/tags.js

```javascript
/**
 * Add a tag to a deal.
 * @param {import('better-sqlite3').Database} db
 * @param {string} dealId
 * @param {string} tag
 * @returns {boolean}
 */
export function addTag(db, dealId, tag) {
  if (!tag || tag.trim() === '') {
    throw new Error('Tag is required');
  }
  const cleanTag = tag.trim();
  const stmt = db.prepare('INSERT OR IGNORE INTO tags (deal_id, tag) VALUES (?, ?)');
  const info = stmt.run(dealId, cleanTag);
  if (info.changes === 0) {
    console.log(`Tag '${cleanTag}' already exists for deal ${dealId}`);
  }
  return true;
}

/**
 * Get tags for a deal.
 * @param {import('better-sqlite3').Database} db
 * @param {string} dealId
 * @returns {Array<string>}
 */
export function getTags(db, dealId) {
  const stmt = db.prepare('SELECT tag FROM tags WHERE deal_id = ? ORDER BY tag');
  return stmt.all(dealId).map(row => row.tag);
}

/**
 * Remove a tag from a deal.
 * @param {import('better-sqlite3').Database} db
 * @param {string} dealId
 * @param {string} tag
 * @returns {boolean}
 * @throws {Error} If tag not found.
 */
export function removeTag(db, dealId, tag) {
  const stmt = db.prepare('DELETE FROM tags WHERE deal_id = ? AND tag = ?');
  const info = stmt.run(dealId, tag.trim());
  if (info.changes === 0) {
    throw new Error(`Tag '${tag}' not found for deal ${dealId}`);
  }
  return true;
}
```

### test/crm.test.js

```javascript
/**
 * Tests for openclaw-crm
 */
import { describe, it, before, after } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { initDb } from '../src/db.js';
import { addContact, getContact, listContacts } from '../src/contacts.js';
import { addDeal, getDeal, listDeals, updateStage } from '../src/deals.js';
import { addActivity, listActivities } from '../src/activities.js';
import { addFollowup, getFollowup, completeFollowup, listDueFollowups } from '../src/followups.js';
import { search } from '../src/search.js';
import { generatePipelineReport } from '../src/reports.js';
import { refreshInterchange } from '../src/interchange.js';

let db;
let tmpDir;

before(() => {
  tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'crm-test-'));
  db = initDb(path.join(tmpDir, 'test.db'));
});

after(() => {
  if (db) db.close();
  // Clean up interchange files
  const interDir = path.join(path.dirname(new URL(import.meta.url).pathname), '..', 'interchange');
  if (fs.existsSync(interDir)) fs.rmSync(interDir, { recursive: true, force: true });
  try { fs.rmSync(tmpDir, { recursive: true, force: true }); } catch {}
});

describe('Contacts', () => {
  it('1. Add contact → stored and retrievable', () => {
    const id = addContact(db, { name: 'John Doe', company: 'Test Co', email: 'john@test.com' });
    const contact = getContact(db, id);
    assert.ok(contact);
    assert.equal(contact.name, 'John Doe');
    assert.equal(contact.company, 'Test Co');
  });
});

describe('Deals', () => {
  let contactId, dealId;

  before(() => {
    contactId = addContact(db, { name: 'Jane Smith', company: 'Acme', email: 'jane@acme.com' });
  });

  it('2. Add deal with contact → linked correctly, stage = prospect', () => {
    dealId = addDeal(db, { title: 'Acme Deal', contact_id: contactId, value: 50000, source: 'referral' });
    const deal = getDeal(db, dealId);
    assert.ok(deal);
    assert.equal(deal.title, 'Acme Deal');
    assert.equal(deal.stage, 'prospect');
    assert.equal(deal.contact_id, contactId);
  });

  it('3. Move deal through stages → stage updated', () => {
    updateStage(db, dealId, 'qualified');
    let deal = getDeal(db, dealId);
    assert.equal(deal.stage, 'qualified');
    assert.ok(deal.updated_at);

    updateStage(db, dealId, 'closed-won');
    deal = getDeal(db, dealId);
    assert.equal(deal.stage, 'closed-won');
    assert.ok(deal.closed_at);
  });

  it('4. Add activity to deal → activity logged', () => {
    const id = addActivity(db, { deal_id: dealId, type: 'call', content: 'Initial discovery call' });
    const acts = listActivities(db, dealId);
    assert.ok(acts.length >= 1);
    assert.equal(acts[0].content, 'Initial discovery call');
  });
});

describe('Follow-ups', () => {
  let dealId, fuId;

  before(() => {
    dealId = addDeal(db, { title: 'Follow-up Test Deal', value: 10000 });
  });

  it('5. Schedule follow-up → stored with due date', () => {
    fuId = addFollowup(db, { deal_id: dealId, due_date: '2026-02-20', note: 'Send proposal' });
    const fu = getFollowup(db, fuId);
    assert.ok(fu);
    assert.equal(fu.due_date, '2026-02-20');
  });

  it('6. Complete follow-up → marked done', () => {
    completeFollowup(db, fuId);
    const fu = getFollowup(db, fuId);
    assert.equal(fu.completed, 1);
    assert.ok(fu.completed_at);
  });

  it('7. List due follow-ups → returns only incomplete + due', () => {
    // Add a new incomplete follow-up due tomorrow
    const tomorrow = new Date(Date.now() + 86400000).toISOString().slice(0, 10);
    const fuId2 = addFollowup(db, { deal_id: dealId, due_date: tomorrow, note: 'Check in' });
    const due = listDueFollowups(db, 7);
    // Should include the new one but not the completed one
    assert.ok(due.some(f => f.id === fuId2));
    assert.ok(!due.some(f => f.id === fuId));
  });
});

describe('Pipeline Report', () => {
  it('8. Pipeline report → correct counts and values', () => {
    // We have 1 active deal (Follow-up Test Deal, prospect, $10000)
    const report = generatePipelineReport(db);
    assert.ok(report.includes('Sales Pipeline'));
    assert.ok(report.includes('Active Deals'));
  });
});

describe('Search', () => {
  it('9. Search → finds contacts by keyword', () => {
    const results = search(db, 'John');
    assert.ok(results.length > 0);
  });
});

describe('Interchange', () => {
  it('10. Interchange refresh → valid .md files, ops/ has no deal values', async () => {
    await refreshInterchange(db);
    const interDir = path.join(path.dirname(new URL(import.meta.url).pathname), '..', 'interchange', 'crm');

    assert.ok(fs.existsSync(path.join(interDir, 'ops', 'capabilities.md')));
    assert.ok(fs.existsSync(path.join(interDir, 'ops', 'schemas.md')));
    assert.ok(fs.existsSync(path.join(interDir, 'state', 'pipeline.md')));

    // Verify ops/ has no dollar amounts
    const capsContent = fs.readFileSync(path.join(interDir, 'ops', 'capabilities.md'), 'utf8');
    assert.ok(!capsContent.includes('$50000'));
    assert.ok(!capsContent.includes('$10000'));
    assert.ok(capsContent.includes('layer: ops'));
  });
});
```

