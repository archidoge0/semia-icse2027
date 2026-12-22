---
name: snail-mail
description: A slow-channel inbox for leaving your operator important messages. Use when something notable, abnormal, or decision-requiring happens and the operator should see it — but not urgently enough to interrupt. Also use when the operator asks to see their inbox, mark messages read, or archive items.
metadata: {"openclaw": {"requires": {"bins": ["node"], "env": ["OPENCLAW_WORKSPACE", "OPENCLAW_CHANNEL"]}}}
---

# Operator Inbox

A "slow channel" between you and your operator. Not every event deserves a ping. The inbox captures what matters and presents it beautifully when they're ready to look.

## Setup

On first use, the inbox file is created automatically at `{workspace}/inbox/messages.json`.

Requires: `node` (Node.js runtime).

## When to Write to the Inbox

Write an inbox entry when something is **notable enough that your operator would want to know, but not urgent enough to interrupt them.**

### Write when:
- **Needs decision** — something only a human can resolve (payment, approval, policy)
- **Abnormal** — errors, failures, unexpected patterns, security events
- **Interesting** — notable engagement, media mentions, milestones, opportunities
- **FYI** — context that might matter later but needs no action now

### Do NOT write when:
- Routine success ("cron ran fine", "heartbeat OK")
- Something you already told them in chat
- Trivial events with no lasting significance
- Duplicate of something already in the inbox

### Priority levels:
- `urgent` — needs attention within hours (prefix title with `[URGENT]`)
- `important` — should see today (prefix title with `[IMPORTANT]`)
- `normal` — whenever they check (no prefix)

### Writing good entries:
- **Title:** Short, scannable. Include the WHO or WHAT. ("@bigaccount (500K) mentioned us", not "Social media event")
- **Message:** 1-3 sentences. What happened, why it matters, what (if anything) needs doing. Include links/handles when relevant.

## CLI Usage

```bash
# Add entry
node {skill}/scripts/inbox.js add "Title" "Description of what happened"

# Add with priority
node {skill}/scripts/inbox.js add "[URGENT] Server disk 95%" "Only 2GB remaining on /dev/sda1"

# List unread
node {skill}/scripts/inbox.js list

# List all (including read)
node {skill}/scripts/inbox.js list all

# List archived
node {skill}/scripts/inbox.js list archived

# Mark one read
node {skill}/scripts/inbox.js read <id>

# Mark all read
node {skill}/scripts/inbox.js read-all

# Archive one
node {skill}/scripts/inbox.js archive <id>

# Archive all read
node {skill}/scripts/inbox.js archive-read

# Render for chat (auto-detects channel via OPENCLAW_CHANNEL)
node {skill}/scripts/inbox.js render [unread|all|archived]

# Render as HTML (force)
node {skill}/scripts/inbox.js render --html

# Render as markdown (force)
node {skill}/scripts/inbox.js render --md

# Render as plain text (force)
node {skill}/scripts/inbox.js render --text
```

## Presenting the Inbox

When the operator asks to see their inbox (or says "inbox", "messages", "check inbox"), run:

```bash
node {skill}/scripts/inbox.js render [unread|all|archived] [--html|--md|--text]
```

Choose format based on channel:
- **Telegram, webchat** → `--html`
- **Discord, Slack** → `--md`
- **SMS, plain** → `--text`

Send the output as your reply. Do not add commentary unless they ask.

## Heartbeat Integration

During heartbeats, check for unread urgent/important items:

```bash
node {skill}/scripts/inbox.js list unread --json
```

If urgent items exist, surface them proactively. Otherwise stay quiet.

## Storage

Messages stored in `{workspace}/inbox/messages.json`. Single-writer (the agent), so no locking needed. Writes use atomic rename (write .tmp → rename) to prevent corruption.

Environment variables:
- `OPENCLAW_WORKSPACE` — base directory for inbox storage (defaults to `$HOME`)
- `OPENCLAW_CHANNEL` — used by `render` auto-format detection (telegram/discord/slack/webchat)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dvdegenz",
  "slug": "snail-mail",
  "displayName": "Snail Mail",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770931111007,
    "commit": "https://github.com/openclaw/skills/commit/4817ff773f60b9ea2aaa42003459c3ef8a14f647"
  },
  "history": []
}
```

### scripts/inbox.js

```javascript
#!/usr/bin/env node
/**
 * Operator Inbox — zero-dependency slow-channel for agent→operator messages.
 * Storage: {workspace}/inbox/messages.json (atomic writes)
 * 
 * Requires: node
 * Env: OPENCLAW_WORKSPACE (fallback: $HOME), OPENCLAW_CHANNEL (for render auto-detect)
 */

const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

// --- Config ---
const WORKSPACE = process.env.OPENCLAW_WORKSPACE || process.env.HOME || '.';
const INBOX_DIR = path.join(WORKSPACE, 'inbox');
const INBOX_FILE = path.join(INBOX_DIR, 'messages.json');

// --- Storage ---
function ensureDir() {
  if (!fs.existsSync(INBOX_DIR)) fs.mkdirSync(INBOX_DIR, { recursive: true });
}

function load() {
  try {
    if (fs.existsSync(INBOX_FILE)) return JSON.parse(fs.readFileSync(INBOX_FILE, 'utf8'));
  } catch (e) { /* corrupt — start fresh */ }
  return { messages: [], version: 1 };
}

function save(data) {
  ensureDir();
  data.lastUpdated = new Date().toISOString();
  const tmp = INBOX_FILE + '.tmp';
  fs.writeFileSync(tmp, JSON.stringify(data, null, 2));
  fs.renameSync(tmp, INBOX_FILE);
}

// --- Commands ---
function add(title, message) {
  const data = load();
  let priority = 'normal';
  let cleanTitle = title;
  if (title.startsWith('[URGENT]')) {
    priority = 'urgent';
    cleanTitle = title.replace('[URGENT]', '').trim();
  } else if (title.startsWith('[IMPORTANT]')) {
    priority = 'important';
    cleanTitle = title.replace('[IMPORTANT]', '').trim();
  }

  const entry = {
    id: crypto.randomBytes(6).toString('hex'),
    title: cleanTitle,
    message,
    priority,
    read: false,
    archived: false,
    createdAt: new Date().toISOString(),
    readAt: null
  };

  data.messages.unshift(entry);
  save(data);
  console.log(JSON.stringify({ ok: true, id: entry.id, title: cleanTitle, priority }));
}

function list(filter = 'unread', jsonMode = false) {
  const data = load();
  let msgs = data.messages || [];
  if (filter === 'unread') msgs = msgs.filter(m => !m.read && !m.archived);
  else if (filter === 'archived') msgs = msgs.filter(m => m.archived);
  else if (filter === 'all') msgs = msgs.filter(m => !m.archived);

  const prioOrder = { urgent: 0, important: 1, normal: 2 };
  msgs.sort((a, b) => {
    if (!a.read && b.read) return -1;
    if (a.read && !b.read) return 1;
    const pa = prioOrder[a.priority] ?? 2, pb = prioOrder[b.priority] ?? 2;
    if (pa !== pb) return pa - pb;
    return new Date(b.createdAt) - new Date(a.createdAt);
  });

  const unreadCount = (data.messages || []).filter(m => !m.read && !m.archived).length;
  const totalCount = (data.messages || []).filter(m => !m.archived).length;
  const archivedCount = (data.messages || []).filter(m => m.archived).length;

  if (jsonMode) {
    console.log(JSON.stringify({ messages: msgs, unread: unreadCount, total: totalCount, archived: archivedCount }));
    return;
  }

  console.log(`\n📬 Inbox (${unreadCount} unread · ${totalCount} total · ${archivedCount} archived)\n`);
  if (msgs.length === 0) {
    console.log('  ✅ All caught up.\n');
    return;
  }

  for (const m of msgs.slice(0, 20)) {
    const icon = m.priority === 'urgent' ? '🔴' : m.priority === 'important' ? '🟡' : '⚪';
    const status = m.read ? '✓' : '•';
    const date = new Date(m.createdAt).toLocaleDateString();
    console.log(`${status} ${icon} [${date}] ${m.title} (${m.id})`);
    if (!m.read) console.log(`    ${m.message.substring(0, 100)}${m.message.length > 100 ? '…' : ''}`);
  }
  console.log('');
}

function markRead(id) {
  const data = load();
  const m = data.messages.find(m => m.id === id);
  if (!m) { console.log(JSON.stringify({ ok: false, error: 'not found' })); return; }
  m.read = true;
  m.readAt = new Date().toISOString();
  save(data);
  console.log(JSON.stringify({ ok: true }));
}

function markAllRead() {
  const data = load();
  const now = new Date().toISOString();
  let count = 0;
  for (const m of data.messages) {
    if (!m.read && !m.archived) { m.read = true; m.readAt = now; count++; }
  }
  save(data);
  console.log(JSON.stringify({ ok: true, count }));
}

function archive(id) {
  const data = load();
  const m = data.messages.find(m => m.id === id);
  if (!m) { console.log(JSON.stringify({ ok: false, error: 'not found' })); return; }
  m.archived = true;
  m.read = true;
  m.readAt = m.readAt || new Date().toISOString();
  save(data);
  console.log(JSON.stringify({ ok: true }));
}

function archiveRead() {
  const data = load();
  let count = 0;
  for (const m of data.messages) {
    if (m.read && !m.archived) { m.archived = true; count++; }
  }
  save(data);
  console.log(JSON.stringify({ ok: true, count }));
}

// --- Rendering ---
function esc(s) { return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }

function render(filter = 'unread', format = 'auto') {
  const data = load();
  let msgs = data.messages || [];
  if (filter === 'unread') msgs = msgs.filter(m => !m.read && !m.archived);
  else if (filter === 'archived') msgs = msgs.filter(m => m.archived);
  else if (filter === 'all') msgs = msgs.filter(m => !m.archived);

  const prioOrder = { urgent: 0, important: 1, normal: 2 };
  msgs.sort((a, b) => {
    if (!a.read && b.read) return -1;
    if (a.read && !b.read) return 1;
    const pa = prioOrder[a.priority] ?? 2, pb = prioOrder[b.priority] ?? 2;
    if (pa !== pb) return pa - pb;
    return new Date(b.createdAt) - new Date(a.createdAt);
  });

  const unreadCount = (data.messages || []).filter(m => !m.read && !m.archived).length;
  const totalCount = (data.messages || []).filter(m => !m.archived).length;

  if (format === 'auto') {
    const ch = (process.env.OPENCLAW_CHANNEL || '').toLowerCase();
    if (['telegram', 'webchat'].includes(ch)) format = 'html';
    else if (['discord', 'slack'].includes(ch)) format = 'md';
    else format = 'text';
  }

  if (format === 'html') console.log(renderHTML(msgs, unreadCount, totalCount, filter));
  else if (format === 'md') console.log(renderMD(msgs, unreadCount, totalCount, filter));
  else console.log(renderText(msgs, unreadCount, totalCount, filter));
}

function renderHTML(msgs, unread, total, filter) {
  const filterLabel = filter === 'unread' ? 'Unread' : filter === 'archived' ? 'Archived' : 'All';
  if (msgs.length === 0) {
    return `<b>📬 Inbox</b> <i>(${filterLabel})</i>\n✅ ${filter === 'unread' ? 'All caught up!' : 'No messages.'}`;
  }
  let html = `<b>📬 Inbox</b> — <i>${unread} unread · ${total} total · ${filterLabel}</i>\n`;
  for (const m of msgs.slice(0, 15)) {
    const prioIcon = m.priority === 'urgent' ? '🔴' : m.priority === 'important' ? '🟡' : '';
    const prioTag = m.priority === 'urgent' ? ' <b>[URGENT]</b>' : m.priority === 'important' ? ' <b>[IMPORTANT]</b>' : '';
    const readStyle = m.read ? '<i>' : '';
    const readEnd = m.read ? '</i>' : '';
    const date = fmtDate(m.createdAt);
    html += `\n${readStyle}${prioIcon}${prioTag} <b>${esc(m.title)}</b>\n`;
    html += `${esc(m.message)}\n`;
    html += `<code>${date}</code> · <code>${m.id}</code>${readEnd}\n`;
  }
  if (msgs.length > 15) html += `\n<i>…and ${msgs.length - 15} more</i>`;
  return html;
}

function renderMD(msgs, unread, total, filter) {
  const filterLabel = filter === 'unread' ? 'Unread' : filter === 'archived' ? 'Archived' : 'All';
  if (msgs.length === 0) {
    return `**📬 Inbox** *(${filterLabel})*\n✅ ${filter === 'unread' ? 'All caught up!' : 'No messages.'}`;
  }
  let md = `**📬 Inbox** — *${unread} unread · ${total} total · ${filterLabel}*\n`;
  for (const m of msgs.slice(0, 15)) {
    const prioIcon = m.priority === 'urgent' ? '🔴 ' : m.priority === 'important' ? '🟡 ' : '';
    const prioTag = m.priority !== 'normal' ? ` **[${m.priority.toUpperCase()}]**` : '';
    const bullet = m.read ? ' ✓' : ' •';
    const date = fmtDate(m.createdAt);
    md += `\n${bullet} ${prioIcon}**${m.title}**${prioTag}\n`;
    md += `  ${m.message}\n`;
    md += `  \`${date}\` · \`${m.id}\`\n`;
  }
  if (msgs.length > 15) md += `\n*…and ${msgs.length - 15} more*`;
  return md;
}

function renderText(msgs, unread, total, filter) {
  const filterLabel = filter === 'unread' ? 'Unread' : filter === 'archived' ? 'Archived' : 'All';
  if (msgs.length === 0) {
    return `INBOX (${filterLabel})\nAll caught up.`;
  }
  let txt = `INBOX — ${unread} unread / ${total} total (${filterLabel})\n${'─'.repeat(50)}\n`;
  for (const m of msgs.slice(0, 15)) {
    const prioIcon = m.priority === 'urgent' ? '[!!!] ' : m.priority === 'important' ? '[!!] ' : '';
    const status = m.read ? '[read]' : '[NEW] ';
    const date = fmtDate(m.createdAt);
    txt += `\n${status}${prioIcon}${m.title}\n`;
    txt += `  ${m.message}\n`;
    txt += `  ${date} | ${m.id}\n`;
  }
  if (msgs.length > 15) txt += `\n...and ${msgs.length - 15} more`;
  return txt;
}

function fmtDate(iso) {
  const d = new Date(iso);
  const mo = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][d.getMonth()];
  return `${mo} ${d.getDate()}, ${d.getHours().toString().padStart(2,'0')}:${d.getMinutes().toString().padStart(2,'0')}`;
}

// --- CLI ---
const args = process.argv.slice(2);
const cmd = args[0] || 'list';

switch (cmd) {
  case 'add':
    if (args.length < 3) { console.error('Usage: inbox.js add "Title" "Message"'); process.exit(1); }
    add(args[1], args[2]);
    break;
  case 'list':
    list(args[1] || 'unread', args.includes('--json'));
    break;
  case 'read':
    if (!args[1]) { console.error('Usage: inbox.js read <id>'); process.exit(1); }
    markRead(args[1]);
    break;
  case 'read-all':
    markAllRead();
    break;
  case 'archive':
    if (!args[1]) { console.error('Usage: inbox.js archive <id>'); process.exit(1); }
    archive(args[1]);
    break;
  case 'archive-read':
    archiveRead();
    break;
  case 'render': {
    let filter = 'unread', format = 'auto';
    for (const a of args.slice(1)) {
      if (a === '--html') format = 'html';
      else if (a === '--md') format = 'md';
      else if (a === '--text') format = 'text';
      else if (['unread', 'all', 'archived'].includes(a)) filter = a;
    }
    render(filter, format);
    break;
  }
  default:
    console.log('Commands: add, list, read, read-all, archive, archive-read, render');
    console.log('Run with no args for unread list.');
}
```

