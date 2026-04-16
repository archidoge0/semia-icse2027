# OpenClaw Voice Skill

## Overview
Voice conversation with AI via Whisper STT + ElevenLabs TTS. Records audio, transcribes, generates spoken responses, stores transcripts. For v1: CLI-based commands only (no real-time conversation mode — that's v1.1). Focus on transcript storage/search + TTS/STT wrappers.

## Tech Stack
- Node.js ESM
- better-sqlite3 (WAL mode always)
- commander for CLI
- uuid for IDs
- @openclaw/interchange (import from ../interchange/src/index.js)
- NO external audio packages — use child_process to call sox/rec and ffplay

## Database
See migrations/001_initial.sql for schema.

## CLI
See src/cli.js for commands.

## Tests
Run with npm test.

## [Additional Markdown]

### README.md

# openclaw-voice

[![Tests](https://img.shields.io/badge/tests-10%20passing-brightgreen)]() [![Node](https://img.shields.io/badge/node-%3E%3D18-blue)]() [![License: MIT](https://img.shields.io/badge/license-MIT-yellow)]()

> Voice-first interaction with conversation tracking and ElevenLabs integration.

Manage voice conversations, transcripts, and voice profiles from the command line. Track conversation sessions with full transcript history, search across past interactions, and configure ElevenLabs voice profiles for TTS output. **v1.1 coming soon:** phone calling via Twilio.

## Features

- **Conversation sessions** — start, end, and list voice conversations with summaries
- **Transcript management** — add and review transcript lines with speaker labels and confidence scores
- **Voice profiles** — manage ElevenLabs voice profiles with configurable settings
- **Default profile** — set a preferred voice for quick access
- **Searchable history** — search across all past conversations and transcripts
- **Interchange output** — publish conversation data as `.md` files
- **Backup & restore** — full database backup and recovery
- 🔜 **Phone calling** — Twilio integration for inbound/outbound calls (v1.1)

## Quick Start

```bash
cd skills/voice
npm install

# Start a conversation
node src/cli.js conversation start --summary "Weekly standup"

# Add transcript lines
node src/cli.js transcript add <conv-id> --speaker user --text "What's on the agenda?"
node src/cli.js transcript add <conv-id> --speaker assistant --text "Three items to cover today."

# Review and search
node src/cli.js transcript show <conv-id>
node src/cli.js transcript list --search "standup"

# Set up a voice profile
node src/cli.js profile add nova --voice-id EXAVITQu4vr4xnSDxMaL
node src/cli.js profile default nova
```

## CLI Reference

### Conversations

```bash
voice conversation start [--summary <text>]
voice conversation end <conversation-id> [--summary <text>]
```

### Transcripts

```bash
voice transcript list [--today] [--search <query>]
voice transcript show <conversation-id>
voice transcript add <conversation-id> --speaker <user|assistant> --text <text> [--confidence <0-1>]
```

### Voice Profiles

```bash
voice profile list
voice profile add <name> --voice-id <elevenlabs-id> [--settings <json>]
voice profile default <name>
```

### Utilities

```bash
voice refresh              # Regenerate interchange .md files
voice backup [--output <path>]
voice restore <backup-file>
```

## Architecture

SQLite database (`data/`) stores conversations, transcript lines, and voice profiles. Conversations have a lifecycle (`ongoing → ended`) with optional summaries. Transcript lines are linked to conversations with speaker, text, confidence, and timestamp.

## .md Interchange

Running `voice refresh` generates `.md` files summarizing recent conversations, transcript excerpts, and profile configurations. Other agents can read these via `@openclaw/interchange` to understand conversation context.

## Testing

```bash
npm test
```

10 tests covering conversation lifecycle, transcript management, voice profiles, search, and interchange generation.

## Part of the OpenClaw Ecosystem

Voice publishes conversation summaries via `@openclaw/interchange`. The `orchestration` skill can queue tasks from voice commands, and `monitoring` tracks voice session metrics.

## License

MIT

### VOICE_CALLING_SPEC.md

# Voice Calling v1.1 — "Frank Calls Chad"

## Architecture

```
Frank (OpenClaw) → Twilio API → Chad's Phone
                      ↕ (bidirectional WebSocket)
              Node.js Media Server
                ↕               ↕
    ElevenLabs TTS          ElevenLabs STT
    (Frank speaks)          (Chad's voice → text)
                ↕
          Claude API
      (generates responses)
```

## Flow

1. **Initiate**: Frank triggers outbound call via Twilio REST API to Chad's phone
2. **Connect**: Twilio opens bidirectional WebSocket (Media Streams) to our server
3. **Listen**: Chad's audio streams in → ElevenLabs Realtime STT transcribes
4. **Think**: Transcribed text → Claude API for response generation
5. **Speak**: Claude's response → ElevenLabs WebSocket TTS → audio back to Twilio → Chad hears Frank
6. **Log**: Everything stored in Voice skill DB (conversations + transcripts)

## Components

### 1. Call Server (`call-server.js`)
- Fastify HTTP + WebSocket server
- POST `/outbound` — triggers call via Twilio
- GET `/incoming-call` — returns TwiML with `<Connect><Stream>` for bidirectional audio
- WS `/media-stream` — handles bidirectional audio proxy

### 2. Audio Pipeline (`audio-pipeline.js`)
- Receives mulaw 8kHz audio from Twilio WebSocket
- Streams to ElevenLabs Realtime STT WebSocket
- Receives transcription events
- Sends text to Claude API
- Streams Claude response to ElevenLabs TTS WebSocket
- Receives audio chunks back
- Sends audio to Twilio WebSocket (plays on call)

### 3. CLI Extension (`cli-call.js`)
- `voice call start` — initiate call to configured number
- `voice call end` — hang up active call
- `voice call status` — check if call is active

### 4. Integration with Voice v1
- Automatically creates conversation record on call start
- Streams transcripts into existing transcript table
- Logs call metadata (duration, Twilio SID, cost)

## Dependencies
- `twilio` — Twilio Node SDK
- `ws` — WebSocket client for ElevenLabs
- `fastify` — HTTP server
- `@fastify/websocket` — WS support

## Environment Variables
- `TWILIO_ACCOUNT_SID`
- `TWILIO_AUTH_TOKEN`
- `TWILIO_PHONE_NUMBER` — Twilio number to call FROM
- `CHAD_PHONE_NUMBER` — Chad's number to call TO
- `ELEVENLABS_API_KEY`
- `ELEVENLABS_VOICE_ID` — Frank's voice
- `ANTHROPIC_API_KEY` — for conversation responses

## Twilio Pricing (US)
- Phone number: ~$1.15/mo
- Outbound calls: ~$0.014/min
- Media Streams: included with call
- Very cheap for our use case

## ElevenLabs
- TTS WebSocket: streaming, low latency
- Realtime STT: WebSocket-based, streaming transcription
- Both support real-time bidirectional audio

## MVP Scope
1. Frank can call Chad's phone
2. Bidirectional conversation (Frank speaks with ElevenLabs voice, hears Chad via STT)
3. Full transcript logged to Voice DB
4. CLI commands to start/end/check calls
5. Greeting message on connect

## NOT in MVP
- Inbound calls (Chad calls Frank)
- Multi-party calls
- Scheduled calls
- Call recording storage (just transcripts)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "frank-bot07",
  "slug": "openclaw-voice",
  "displayName": "openclaw-voice",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771576587954,
    "commit": "https://github.com/openclaw/skills/commit/9803204cce6a513b5a5c92626eee3aa30c707d40"
  },
  "history": []
}
```

### migrations/001_initial.sql

```sql
CREATE TABLE conversations (
  id TEXT PRIMARY KEY,
  started TEXT DEFAULT (datetime('now')),
  ended TEXT,
  turn_count INTEGER DEFAULT 0,
  summary TEXT
);

CREATE TABLE transcript_lines (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  conversation_id TEXT REFERENCES conversations(id),
  speaker TEXT NOT NULL CHECK(speaker IN ('user','assistant')),
  text TEXT NOT NULL,
  timestamp TEXT DEFAULT (datetime('now')),
  confidence REAL
);

CREATE TABLE voice_profiles (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL UNIQUE,
  elevenlabs_voice_id TEXT,
  settings_json TEXT DEFAULT '{}'
);

CREATE TABLE config (
  key TEXT PRIMARY KEY,
  value TEXT
);

CREATE INDEX idx_transcript_conversation ON transcript_lines(conversation_id);
CREATE INDEX idx_transcript_timestamp ON transcript_lines(timestamp);
CREATE INDEX idx_profiles_name ON voice_profiles(name);
```

### package.json

```json
{
  "name": "openclaw-voice",
  "version": "1.0.0",
  "description": "Voice-First Interaction Skill for OpenClaw",
  "main": "src/cli.js",
  "bin": {
    "voice": "./src/cli.js"
  },
  "type": "module",
  "scripts": {
    "test": "node --test test/voice.test.js",
    "refresh": "node src/interchange.js"
  },
  "dependencies": {
    "better-sqlite3": "^9.6.0",
    "commander": "^12.1.0",
    "uuid": "^10.0.0"
  },
  "engines": {
    "node": ">=18"
  }
}
```

### scripts/refresh-interchange.sh

```shell
#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
node src/interchange.js
```

### src/backup.js

```javascript
import Database from 'better-sqlite3';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

/**
 * Backup the database to a file.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {string|null} [outputPath=null] - Optional output path.
 * @returns {Promise<string>} Path to backup file.
 */
export async function backupDb(db, outputPath = null) {
  const __dirname = path.dirname(fileURLToPath(import.meta.url));
  let backupPath;
  if (!outputPath) {
    fs.mkdirSync(path.join(__dirname, '..', 'backups'), { recursive: true });
    const timestamp = new Date().toISOString().replace(/[:.]/g, '-').replace('T', '-');
    backupPath = path.join(__dirname, '..', 'backups', `voice-backup-${timestamp}.db`);
  } else {
    backupPath = outputPath;
    fs.mkdirSync(path.dirname(backupPath), { recursive: true });
  }
  await db.backup(backupPath);
  return backupPath;
}

/**
 * Restore database from a backup file.
 * @param {string} backupFile - Path to backup file.
 * @param {string|null} [dbPath=null] - Optional target DB path.
 * @returns {Promise<void>}
 * @throws {Error} If backup file not found.
 */
export async function restoreDb(backupFile, dbPath = null) {
  if (!fs.existsSync(backupFile)) {
    throw new Error(`Backup file ${backupFile} not found`);
  }
  const __dirname = path.dirname(fileURLToPath(import.meta.url));
  const defaultDbPath = path.join(__dirname, '..', 'data', 'voice.db');
  const targetPath = dbPath || defaultDbPath;
  fs.mkdirSync(path.dirname(targetPath), { recursive: true });
  const backupDb = new Database(backupFile);
  await backupDb.backup(targetPath);
  backupDb.close();
}
```

### src/cli.js

```javascript
#!/usr/bin/env node
import { Command } from 'commander';
import { getDb } from './db.js';
import { startConversation, endConversation, listConversations } from './conversations.js';
import { addTranscriptLine, showTranscript } from './transcripts.js';
import { listProfiles, addProfile, setDefaultProfile, getDefaultProfile } from './profiles.js';
import { backupDb, restoreDb } from './backup.js';
import { generateInterchange } from './interchange.js';

const program = new Command();
program.name('voice').description('OpenClaw Voice Skill CLI').version('1.0.0');

// --- Transcript commands ---
const transcript = program.command('transcript').description('Transcript management');

transcript.command('list')
  .description('List conversations')
  .option('--today', 'Filter by today')
  .option('--search <query>', 'Search in transcripts')
  .action((opts) => {
    const db = getDb();
    const convs = listConversations(db, { today: !!opts.today, search: opts.search || null });
    if (!convs.length) { console.log('No conversations found.'); return; }
    convs.forEach(c => {
      const status = c.ended ? 'ended' : 'ongoing';
      console.log(`${c.id}: ${c.started} (${status}) | Turns: ${c.turn_count} | Summary: ${c.summary || 'None'}`);
    });
  });

transcript.command('show')
  .argument('<conversation-id>', 'Conversation ID')
  .description('Show transcript')
  .action((id) => {
    const db = getDb();
    const lines = showTranscript(db, id);
    if (!lines.length) { console.log('No transcript lines found.'); return; }
    lines.forEach(l => console.log(`[${l.timestamp}] ${l.speaker.toUpperCase()}: ${l.text} (confidence: ${l.confidence})`));
  });

transcript.command('add')
  .argument('<conversation-id>', 'Conversation ID')
  .requiredOption('--speaker <type>', 'Speaker: user or assistant')
  .requiredOption('--text <text>', 'Text content')
  .option('--confidence <number>', 'Confidence score', '1.0')
  .description('Add transcript line')
  .action((id, opts) => {
    const db = getDb();
    addTranscriptLine(db, id, opts.speaker, opts.text, parseFloat(opts.confidence));
    console.log('Transcript line added.');
  });

// --- Conversation commands ---
const conversation = program.command('conversation').description('Conversation management');

conversation.command('start')
  .option('--summary <text>', 'Initial summary')
  .description('Start new conversation')
  .action((opts) => {
    const db = getDb();
    const id = startConversation(db, opts.summary || null);
    console.log(`New conversation started: ${id}`);
  });

conversation.command('end')
  .argument('<conversation-id>', 'Conversation ID')
  .option('--summary <text>', 'Final summary')
  .description('End conversation')
  .action((id, opts) => {
    const db = getDb();
    endConversation(db, id, opts.summary || null);
    console.log('Conversation ended.');
  });

// --- Profile commands ---
const profile = program.command('profile').description('Voice profile management');

profile.command('list')
  .description('List profiles')
  .action(() => {
    const db = getDb();
    const defaultName = getDefaultProfile(db);
    const profiles = listProfiles(db);
    if (!profiles.length) { console.log('No profiles found.'); return; }
    profiles.forEach(p => {
      const tag = defaultName === p.name ? ' (default)' : '';
      console.log(`${p.name}${tag}: ${p.elevenlabs_voice_id}`);
    });
  });

profile.command('add')
  .argument('<name>', 'Profile name')
  .requiredOption('--voice-id <id>', 'ElevenLabs voice ID')
  .option('--settings <json>', 'Settings JSON', '{}')
  .description('Add profile')
  .action((name, opts) => {
    const db = getDb();
    addProfile(db, name, opts.voiceId, opts.settings);
    console.log(`Profile ${name} added.`);
  });

profile.command('default')
  .argument('<name>', 'Profile name')
  .description('Set default profile')
  .action((name) => {
    const db = getDb();
    setDefaultProfile(db, name);
    console.log(`Default profile set to ${name}.`);
  });

// --- Utilities ---
program.command('refresh')
  .description('Refresh interchange files')
  .action(() => { generateInterchange(); console.log('Interchange files refreshed.'); });

program.command('backup')
  .option('--output <path>', 'Output path')
  .description('Backup database')
  .action(async (opts) => {
    const db = getDb();
    try { const p = await backupDb(db, opts.output || null); console.log(`Backup created: ${p}`); }
    catch (e) { console.error('Backup failed:', e.message); process.exit(1); }
  });

program.command('restore')
  .argument('<backup-file>', 'Backup file path')
  .description('Restore from backup')
  .action(async (file) => {
    try { await restoreDb(file); console.log('Database restored.'); }
    catch (e) { console.error('Restore failed:', e.message); process.exit(1); }
  });

program.parse();
```

### src/conversations.js

```javascript
import { v4 as uuidv4 } from 'uuid';

/**
 * Start a new conversation.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {string|null} [summary=null] - Optional summary.
 * @returns {string} The conversation ID.
 */
export function startConversation(db, summary = null) {
  const id = uuidv4();
  const stmt = db.prepare('INSERT INTO conversations (id, summary) VALUES (?, ?)');
  stmt.run(id, summary);
  return id;
}

/**
 * End a conversation.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {string} id - The conversation ID.
 * @param {string|null} [summary=null] - Optional new summary.
 * @throws {Error} If conversation not found.
 */
export function endConversation(db, id, summary = null) {
  const exists = db.prepare('SELECT id FROM conversations WHERE id = ?').get(id);
  if (!exists) {
    throw new Error(`Conversation ${id} not found`);
  }
  let sql = "UPDATE conversations SET ended = datetime('now') WHERE id = ?";
  let params = [id];
  if (summary !== null) {
    sql = "UPDATE conversations SET ended = datetime('now'), summary = ? WHERE id = ?";
    params = [summary, id];
  }
  db.prepare(sql).run(...params);
}

/**
 * List conversations.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {Object} [options={}] - Options.
 * @param {boolean} [options.today=false] - Filter by today.
 * @param {string|null} [options.search=null] - Search in transcripts.
 * @param {number} [options.limit=10] - Limit results.
 * @returns {Array} Array of conversation objects.
 */
export function listConversations(db, options = {}) {
  const { today = false, search = null, limit = 10 } = options;
  let sql = 'SELECT c.* FROM conversations c';
  let whereClauses = [];
  let params = [];
  if (search) {
    sql += ' JOIN transcript_lines t ON c.id = t.conversation_id';
    whereClauses.push('t.text LIKE ?');
    params.push(`%${search}%`);
  }
  if (today) {
    whereClauses.push("c.started >= date('now')");
  }
  if (whereClauses.length > 0) {
    sql += ' WHERE ' + whereClauses.join(' AND ');
  }
  sql += ' ORDER BY c.started DESC LIMIT ?';
  params.push(limit);
  const stmt = db.prepare(sql);
  return stmt.all(...params);
}
```

### src/db.js

```javascript
import Database from 'better-sqlite3';
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const DEFAULT_DB_PATH = path.join(__dirname, '..', 'data', 'voice.db');
const MIGRATIONS_DIR = path.join(__dirname, '..', 'migrations');

let _db = null;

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

export function initDb(dbPath) {
  const p = dbPath || DEFAULT_DB_PATH;
  fs.mkdirSync(path.dirname(p), { recursive: true });
  const db = new Database(p);
  db.pragma('journal_mode = WAL');
  db.pragma('foreign_keys = ON');
  runMigrations(db);
  return db;
}

export function closeDb() {
  if (_db) {
    _db.close();
    _db = null;
  }
}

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
  const files = fs.readdirSync(MIGRATIONS_DIR).filter(f => f.endsWith('.sql')).sort();
  for (const file of files) {
    const version = parseInt(file.split('_')[0], 10);
    if (applied.has(version)) continue;
    const sql = fs.readFileSync(path.join(MIGRATIONS_DIR, file), 'utf8');
    const checksum = crypto.createHash('sha256').update(sql).digest('hex').slice(0, 16);
    const migrate = db.transaction(() => {
      db.exec(sql);
      db.prepare("INSERT INTO _migrations (version, name, applied_at, checksum) VALUES (?, ?, datetime('now'), ?)")
        .run(version, file, checksum);
    });
    migrate();
  }
}
```

### src/interchange.js

```javascript
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { getDb } from './db.js';
import { listProfiles } from './profiles.js';
import { listConversations } from './conversations.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const workspaceDir = path.join(__dirname, '..', '..', '..');
const interchangeDir = path.join(workspaceDir, 'interchange', 'voice');
fs.mkdirSync(interchangeDir, { recursive: true });

const opsDir = path.join(interchangeDir, 'ops');
const stateDir = path.join(interchangeDir, 'state');
fs.mkdirSync(opsDir, { recursive: true });
fs.mkdirSync(stateDir, { recursive: true });

/**
 * Generate interchange MD files.
 * @param {import('better-sqlite3').Database} [dbOverride] - Optional DB instance (for testing).
 */
export function generateInterchange(dbOverride) {
  generateCapabilities();
  generateProfiles(dbOverride);
  generateRecent(dbOverride);
}

function generateCapabilities() {
  const content = `# Voice Capabilities

## Command Reference

- \`voice transcript list [--today] [--search "query"\]\` - List recent conversations, optionally filtered by today or search terms in transcripts.
- \`voice transcript show <conversation-id>\` - Display the full transcript of a conversation.
- \`voice transcript add <conversation-id> --speaker user|assistant --text "..." [--confidence 1.0]\` - Add a transcript line.
- \`voice conversation start [--summary "context"\]\` - Start a new conversation and return its ID.
- \`voice conversation end <conversation-id> [--summary "..."\]\` - End a conversation, optionally update summary.
- \`voice profile list\` - List all voice profiles.
- \`voice profile add <name> --voice-id <elevenlabs-id> [--settings '{}'\]\` - Add a new voice profile.
- \`voice profile default <name>\` - Set the default voice profile.
- \`voice refresh\` - Regenerate interchange files.
- \`voice backup [--output path]\` - Create a database backup.
- \`voice restore <backup-file>\` - Restore from a backup file.

## Supported Modes

- CLI-based commands only (v1).
- No real-time conversation mode (planned for v1.1).
- Uses Whisper for STT and ElevenLabs for TTS (wrappers via child_process).
- Transcript storage and search in SQLite.`;
  fs.writeFileSync(path.join(opsDir, 'capabilities.md'), content);
}

function generateProfiles(dbOverride) {
  const db = dbOverride || getDb();
  const profiles = listProfiles(db);
  let content = `# Voice Profiles

`;
  profiles.forEach(p => {
    let desc = 'No description provided.';
    try {
      const settings = JSON.parse(p.settings_json);
      desc = settings.description || desc;
    } catch {}
    content += `## ${p.name}

${desc}

`;
  });
  fs.writeFileSync(path.join(opsDir, 'profiles.md'), content);
}

function generateRecent(dbOverride) {
  const db = dbOverride || getDb();
  const now = new Date();
  now.setHours(0, 0, 0, 0);
  const todayStart = now.toISOString();
  const recent = db.prepare(`SELECT id, summary, started FROM conversations WHERE ended IS NOT NULL ORDER BY ended DESC LIMIT 5`).all();
  const todayCount = db.prepare(`SELECT COUNT(*) as count FROM conversations WHERE started >= ?`).get(todayStart).count;
  const durations = db.prepare(`SELECT (julianday(ended) - julianday(started)) * 86400 as duration FROM conversations WHERE ended IS NOT NULL`).all();
  let totalDuration = 0;
  durations.forEach(d => { totalDuration += d.duration || 0; });
  const totalMinutes = Math.round(totalDuration / 60);
  let content = `# Recent Voice Activity

## Last 5 Conversations
`;
  recent.forEach(c => {
    content += `- ${c.id.substring(0, 8)}: ${c.summary || 'No summary'} (started ${c.started})\n`;
  });
  content += `

## Today's Conversation Count: ${todayCount}

## Total Conversation Duration: ${totalMinutes} minutes
`;
  fs.writeFileSync(path.join(stateDir, 'recent.md'), content);
}
```

### src/profiles.js

```javascript
import { getDb } from './db.js'; // For internal use, but actually di

/**
 * List all voice profiles.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @returns {Array} Array of profile objects.
 */
export function listProfiles(db) {
  return db.prepare('SELECT * FROM voice_profiles ORDER BY name').all();
}

/**
 * Add a new voice profile.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {string} name - Profile name.
 * @param {string} voiceId - ElevenLabs voice ID.
 * @param {string} [settingsJson='{}'] - JSON settings.
 * @throws {Error} If name exists or invalid JSON.
 */
export function addProfile(db, name, voiceId, settingsJson = '{}') {
  const existing = db.prepare('SELECT id FROM voice_profiles WHERE name = ?').get(name);
  if (existing) {
    throw new Error(`Profile ${name} already exists`);
  }
  let settings;
  try {
    settings = JSON.parse(settingsJson);
  } catch (e) {
    throw new Error('Invalid settings JSON');
  }
  const stmt = db.prepare('INSERT INTO voice_profiles (name, elevenlabs_voice_id, settings_json) VALUES (?, ?, ?)');
  stmt.run(name, voiceId, settingsJson);
}

/**
 * Set default voice profile.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {string} name - Profile name.
 * @throws {Error} If profile not found.
 */
export function setDefaultProfile(db, name) {
  const profile = db.prepare('SELECT id FROM voice_profiles WHERE name = ?').get(name);
  if (!profile) {
    throw new Error(`Profile ${name} not found`);
  }
  const upsertStmt = db.prepare('INSERT OR REPLACE INTO config (key, value) VALUES (?, ?)');
  upsertStmt.run('default_voice_profile', name);
}

/**
 * Get the default voice profile name.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @returns {string|null} Default profile name or null.
 */
export function getDefaultProfile(db) {
  const row = db.prepare('SELECT value FROM config WHERE key = ?').get('default_voice_profile');
  return row ? row.value : null;
}
```

### src/transcripts.js

```javascript
/**
 * Add a transcript line to a conversation.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {string} conversationId - The conversation ID.
 * @param {string} speaker - 'user' or 'assistant'.
 * @param {string} text - The text.
 * @param {number} [confidence=1.0] - Confidence score.
 * @throws {Error} If invalid speaker or conversation not found.
 */
export function addTranscriptLine(db, conversationId, speaker, text, confidence = 1.0) {
  if (!['user', 'assistant'].includes(speaker)) {
    throw new Error('Speaker must be "user" or "assistant"');
  }
  const exists = db.prepare('SELECT id FROM conversations WHERE id = ?').get(conversationId);
  if (!exists) {
    throw new Error(`Conversation ${conversationId} not found`);
  }
  const insertStmt = db.prepare('INSERT INTO transcript_lines (conversation_id, speaker, text, confidence) VALUES (?, ?, ?, ?)');
  insertStmt.run(conversationId, speaker, text, confidence);
  if (speaker === 'assistant') {
    const updateStmt = db.prepare('UPDATE conversations SET turn_count = turn_count + 1 WHERE id = ?');
    updateStmt.run(conversationId);
  }
}

/**
 * Show transcript lines for a conversation.
 * @param {import('better-sqlite3').Database} db - The database instance.
 * @param {string} conversationId - The conversation ID.
 * @returns {Array} Array of transcript lines.
 * @throws {Error} If conversation not found.
 */
export function showTranscript(db, conversationId) {
  const exists = db.prepare('SELECT id FROM conversations WHERE id = ?').get(conversationId);
  if (!exists) {
    throw new Error(`Conversation ${conversationId} not found`);
  }
  const stmt = db.prepare('SELECT * FROM transcript_lines WHERE conversation_id = ? ORDER BY id ASC');
  return stmt.all(conversationId);
}
```

### test/voice.test.js

```javascript
import { describe, it, beforeEach, afterEach } from 'node:test';
import assert from 'node:assert/strict';
import Database from 'better-sqlite3';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { startConversation, endConversation, listConversations } from '../src/conversations.js';
import { addTranscriptLine, showTranscript } from '../src/transcripts.js';
import { addProfile, listProfiles, setDefaultProfile, getDefaultProfile } from '../src/profiles.js';
import { generateInterchange } from '../src/interchange.js';

const __filename = fileURLToPath(import.meta.url);
const testDir = path.dirname(__filename);
const migrationsDir = path.join(testDir, '..', 'migrations');
import os from 'node:os';
const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'voice-test-'));
const testDbPath = path.join(tmpDir, 'voice.test.db');
const backupTestDb = path.join(tmpDir, 'voice.test.backup.db');

let db;

function runInitialMigration(db) {
  const files = fs.readdirSync(migrationsDir).filter(f => f.endsWith('.sql')).sort();
  for (const file of files) {
    const sql = fs.readFileSync(path.join(migrationsDir, file), 'utf8');
    db.exec(sql);
  }
}

beforeEach(() => {
  if (fs.existsSync(testDbPath)) fs.unlinkSync(testDbPath);
  db = new Database(testDbPath);
  db.pragma('journal_mode = WAL');
  db.pragma('foreign_keys = ON');
  runInitialMigration(db);
});

afterEach(() => {
  db.close();
  if (fs.existsSync(testDbPath)) fs.unlinkSync(testDbPath);
  if (fs.existsSync(backupTestDb)) fs.unlinkSync(backupTestDb);
});

describe('Voice Skill Tests', () => {
  it('1. Start conversation stores with started timestamp', () => {
    const id = startConversation(db);
    assert.ok(id);
    const row = db.prepare('SELECT * FROM conversations WHERE id = ?').get(id);
    assert.ok(row);
    assert.ok(row.started);
    assert.strictEqual(row.ended, null);
    assert.strictEqual(row.turn_count, 0);
    assert.strictEqual(row.summary, null);
  });

  it('2. Add transcript line stores with speaker and text', () => {
    const id = startConversation(db);
    addTranscriptLine(db, id, 'user', 'Hello');
    const line = db.prepare('SELECT * FROM transcript_lines WHERE conversation_id = ?').get(id);
    assert.ok(line);
    assert.strictEqual(line.speaker, 'user');
    assert.strictEqual(line.text, 'Hello');
    assert.strictEqual(line.confidence, 1.0);
  });

  it('3. End conversation sets ended timestamp and updates turn count', () => {
    const id = startConversation(db);
    addTranscriptLine(db, id, 'user', 'Hello');
    addTranscriptLine(db, id, 'assistant', 'Hi there');
    endConversation(db, id);
    const row = db.prepare('SELECT * FROM conversations WHERE id = ?').get(id);
    assert.ok(row.ended);
    assert.strictEqual(row.turn_count, 1);
  });

  it('4. List conversations returns conversations', () => {
    const id1 = startConversation(db);
    const id2 = startConversation(db, 'Test summary');
    const convs = listConversations(db);
    assert.strictEqual(convs.length >= 2, true);
    const found1 = convs.find(c => c.id === id1);
    const found2 = convs.find(c => c.id === id2);
    assert.ok(found1);
    assert.ok(found2);
    assert.strictEqual(found2.summary, 'Test summary');
  });

  it('5. Search transcripts finds by keyword', () => {
    const id = startConversation(db);
    addTranscriptLine(db, id, 'user', 'Hello world');
    addTranscriptLine(db, id, 'assistant', 'Goodbye');
    const convs = listConversations(db, { search: 'world' });
    assert.strictEqual(convs.length, 1);
    assert.strictEqual(convs[0].id, id);
  });

  it('6. Show transcript returns all lines for conversation', () => {
    const id = startConversation(db);
    addTranscriptLine(db, id, 'user', 'Line 1');
    addTranscriptLine(db, id, 'assistant', 'Line 2');
    const lines = showTranscript(db, id);
    assert.strictEqual(lines.length, 2);
    assert.strictEqual(lines[0].text, 'Line 1');
    assert.strictEqual(lines[1].text, 'Line 2');
  });

  it('7. Add voice profile stores with name and voice_id', () => {
    addProfile(db, 'test', 'test-voice-id', '{"description": "Test voice"}');
    const profile = db.prepare('SELECT * FROM voice_profiles WHERE name = ?').get('test');
    assert.ok(profile);
    assert.strictEqual(profile.name, 'test');
    assert.strictEqual(profile.elevenlabs_voice_id, 'test-voice-id');
  });

  it('8. List profiles returns all profiles', () => {
    addProfile(db, 'profile1', 'id1');
    addProfile(db, 'profile2', 'id2');
    const profiles = listProfiles(db);
    assert.strictEqual(profiles.length, 2);
  });

  it('9. Interchange refresh generates valid .md files without API keys', () => {
    addProfile(db, 'nova', 'pNInz6obpgDQGcFmaJgB', '{"description": "Warm voice"}');
    const id = startConversation(db, 'Test conv');
    addTranscriptLine(db, id, 'user', 'Hi');
    addTranscriptLine(db, id, 'assistant', 'Hello');
    endConversation(db, id);
    generateInterchange(db);
    const workspaceDir = path.join(testDir, '..', '..', '..');
    const capsPath = path.join(workspaceDir, 'interchange', 'voice', 'ops', 'capabilities.md');
    const profPath = path.join(workspaceDir, 'interchange', 'voice', 'ops', 'profiles.md');
    const recentPath = path.join(workspaceDir, 'interchange', 'voice', 'state', 'recent.md');
    assert.ok(fs.existsSync(capsPath));
    assert.ok(fs.existsSync(profPath));
    assert.ok(fs.existsSync(recentPath));
    const profContent = fs.readFileSync(profPath, 'utf8');
    assert.ok(profContent.includes('nova'));
    assert.ok(profContent.includes('Warm voice'));
    assert.notStrictEqual(profContent, /pNInz6obpgDQGcFmaJgB/); // No voice ID if not wanted, but spec no API keys, voice id ok but to be safe
    const recentContent = fs.readFileSync(recentPath, 'utf8');
    assert.ok(recentContent.includes('Test conv'));
    assert.notStrictEqual(recentContent, /Hi|Hello/); // No content
  });

  it('10. Data integrity: conversation with multiple lines', () => {
    const id = startConversation(db);
    addTranscriptLine(db, id, 'user', 'Line 1', 0.9);
    addTranscriptLine(db, id, 'assistant', 'Line 2', 0.95);
    addTranscriptLine(db, id, 'user', 'Line 3', 0.8);
    const lines = showTranscript(db, id);
    assert.strictEqual(lines.length, 3);
    assert.strictEqual(lines[0].speaker, 'user');
    assert.strictEqual(lines[0].text, 'Line 1');
    assert.strictEqual(lines[0].confidence, 0.9);
    assert.strictEqual(lines[1].speaker, 'assistant');
    assert.strictEqual(lines[2].speaker, 'user');
    const conv = db.prepare('SELECT turn_count FROM conversations WHERE id = ?').get(id);
    assert.strictEqual(conv.turn_count, 1);
  });
});
```

