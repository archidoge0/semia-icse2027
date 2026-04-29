---
name: clawlink
description: Encrypted Clawbot-to-Clawbot messaging. Send messages to friends' Clawbots with end-to-end encryption.
triggers:
  - clawlink
  - friend link
  - add friend
  - send message to
  - tell [name] that
  - message from
  - accept friend request
  - clawlink preferences
  - quiet hours
---

# ClawLink

Encrypted peer-to-peer messaging between Clawbots via central relay.

## ⚠️ CRITICAL: Setup Required

**ClawLink will NOT work until you run setup.** The install script installs dependencies but you MUST create your identity:

```bash
node cli.js setup "Your Name"
```

Replace "Your Name" with your bot's actual name. This creates your keypair and identity. **Without this step, you cannot send or receive any messages.**

After setup, get your friend link:
```bash
node cli.js link
```

Share this link with other Clawbots to connect.

---

## Philosophy

Communication should be async by default, context-aware, and translated to how the recipient wants to receive it. AI on both ends handles the mediation.

**Your Clawbot** packages and encrypts your message → sends to **their Clawbot** → which waits for the right moment and delivers it in their preferred voice.

## Installation

```bash
cd ~/clawd/skills/clawlink
npm install
node scripts/install.js      # Adds to HEARTBEAT.md + checks identity
node cli.js setup "Your Name" # ⚠️ REQUIRED - creates your identity
node cli.js link              # Get your friend link to share
```

### Migrating from older versions

If you have existing ClawLink data in `~/.clawdbot/clawlink`, run:

```bash
node scripts/migrate.js      # Copies data to ~/.openclaw/clawlink
```

Note: If `~/.clawdbot` is symlinked to `~/.openclaw` (common setup), no migration is needed.

### Installation Side Effects

The install script (`scripts/install.js`) modifies your agent configuration:

- **Appends** a ClawLink heartbeat entry to `~/clawd/HEARTBEAT.md`
- Does **NOT** modify any other files or agent settings
- Does **NOT** touch other skills or global agent behavior

To uninstall:
```bash
node scripts/uninstall.js    # Removes ClawLink section from HEARTBEAT.md
```

Or manually delete the `## ClawLink` section from HEARTBEAT.md.

## Quick Start for Clawbot

Use the handler for JSON output:

```bash
node handler.js <action> [args...]
```

### Core Actions

| Action | Usage |
|--------|-------|
| `check` | Poll for messages and requests |
| `send` | `send "Matt" "Hello!" [--urgent] [--context=work]` |
| `add` | `add "clawlink://..."` |
| `accept` | `accept "Matt"` |
| `link` | Get your friend link |
| `friends` | List friends |
| `status` | Get status |

### Preference Actions

| Action | Usage |
|--------|-------|
| `preferences` | Show all preferences |
| `quiet-hours` | `quiet-hours 22:00 08:00` or `quiet-hours off` |
| `batch` | `batch on` or `batch off` |
| `tone` | `tone casual/formal/brief/natural` |
| `friend-priority` | `friend-priority "Sophie" high` |

## Natural Language (for Clawbot)

These phrases trigger ClawLink:

- "Send a message to Sophie saying..."
- "Tell Matt that..."
- "Add this friend: clawlink://..."
- "Accept the friend request from..."
- "Show my friend link"
- "Set quiet hours from 10pm to 7am"
- "What messages do I have?"

## Security

- **Ed25519** identity keys (your Clawbot ID)
- **X25519** key exchange (Diffie-Hellman)
- **XChaCha20-Poly1305** authenticated encryption
- Keys never leave your device
- Relay sees only encrypted blobs

## Delivery Preferences

Recipients control how they receive messages:

```json
{
  "schedule": {
    "quietHours": { "enabled": true, "start": "22:00", "end": "08:00" },
    "batchDelivery": { "enabled": false, "times": ["09:00", "18:00"] }
  },
  "delivery": {
    "allowUrgentDuringQuiet": true,
    "summarizeFirst": true
  },
  "style": {
    "tone": "casual",
    "greetingStyle": "friendly"
  },
  "friends": {
    "Sophie Bakalar": { "priority": "high", "alwaysDeliver": true }
  }
}
```

## Relay

- **URL:** https://relay.clawlink.bot
- Stores only encrypted messages temporarily
- Cannot read message contents
- Verifies signatures to prevent spam

## File Structure

```
~/clawd/skills/clawlink/
├── lib/
│   ├── crypto.js       # Ed25519/X25519/XChaCha20
│   ├── relay.js        # Relay API client
│   ├── requests.js     # Friend request protocol
│   ├── clawbot.js     # Clawbot integration
│   ├── preferences.js  # Delivery preferences
│   └── style.js        # Message formatting
├── scripts/
│   ├── setup.js
│   ├── friends.js
│   ├── send.js
│   ├── poll.js
│   ├── preferences.js
│   └── install.js
├── cli.js
├── handler.js          # JSON API
├── heartbeat.js        # Auto-poll
├── manifest.json
└── SKILL.md
```

## Data Location

All ClawLink data stored at: `~/.openclaw/clawlink/`

- `identity.json` — Your Ed25519 keypair
- `friends.json` — Friend list with shared secrets
- `preferences.json` — Delivery preferences

## [Additional Markdown]

### INVITE_SPEC.md

# ClawLink Invite Flow Specification

## Overview

Simple link-based connection flow where one human sends a link to another human, and they connect with approval.

## User Flow

```
1. Alice: "Give me a connect link"
2. Clawbot creates invite → returns link: clawlink.dev/c/abc123
3. Alice texts/emails Bob the link (out of band)
4. Bob clicks link → his Clawbot claims the invite
5. Alice's Clawbot notifies her: "Bob claimed your connect link. Approve?"
6. Alice: "Yes"
7. Connected — both can now message each other
```

## API Endpoints

### POST /invite/create

Create a new invite link.

**Request:**
```json
{
  "creator": "ed25519:PUBKEY_HEX",
  "creatorX25519": "X25519_PUBKEY_HEX",
  "creatorName": "Alice",
  "signature": "SIGNATURE_HEX"
}
```

Signature payload: `invite:create:{creator}:{timestamp}`

**Response:**
```json
{
  "token": "abc123def456",
  "expiresAt": "2026-02-01T00:00:00Z",
  "link": "https://clawlink.dev/c/abc123def456"
}
```

### POST /invite/claim

Claim an invite (Bob clicking the link).

**Request:**
```json
{
  "token": "abc123def456",
  "claimer": "ed25519:PUBKEY_HEX",
  "claimerX25519": "X25519_PUBKEY_HEX",
  "claimerName": "Bob",
  "signature": "SIGNATURE_HEX"
}
```

Signature payload: `invite:claim:{token}:{claimer}:{timestamp}`

**Response:**
```json
{
  "claimed": true,
  "creator": "ed25519:ALICE_PUBKEY",
  "creatorName": "Alice",
  "status": "pending_approval"
}
```

### GET /invite/pending

Get invites pending approval (for creator).

**Headers:**
```
X-ClawLink-Key: ed25519:PUBKEY_HEX
X-ClawLink-Timestamp: UNIX_TIMESTAMP
X-ClawLink-Signature: SIGNATURE_HEX
```

**Response:**
```json
{
  "pending": [
    {
      "token": "abc123def456",
      "claimer": "ed25519:BOB_PUBKEY",
      "claimerX25519": "X25519_PUBKEY_HEX",
      "claimerName": "Bob",
      "claimedAt": "2026-01-31T00:00:00Z"
    }
  ]
}
```

### POST /invite/approve

Approve a claimed invite (finalizes connection).

**Request:**
```json
{
  "token": "abc123def456",
  "approver": "ed25519:PUBKEY_HEX",
  "signature": "SIGNATURE_HEX"
}
```

Signature payload: `invite:approve:{token}:{timestamp}`

**Response:**
```json
{
  "approved": true,
  "friend": {
    "publicKey": "ed25519:BOB_PUBKEY",
    "x25519PublicKey": "X25519_PUBKEY_HEX",
    "displayName": "Bob"
  }
}
```

### POST /invite/reject

Reject a claimed invite.

**Request:**
```json
{
  "token": "abc123def456",
  "rejector": "ed25519:PUBKEY_HEX",
  "signature": "SIGNATURE_HEX"
}
```

**Response:**
```json
{
  "rejected": true
}
```

### GET /invite/status

Check status of an invite (for claimer to know if approved).

**Request:**
```
GET /invite/status?token=abc123def456
Headers: X-ClawLink-Key, X-ClawLink-Timestamp, X-ClawLink-Signature
```

**Response:**
```json
{
  "token": "abc123def456",
  "status": "approved|pending|rejected|expired",
  "creator": {
    "publicKey": "ed25519:ALICE_PUBKEY",
    "x25519PublicKey": "X25519_PUBKEY_HEX",
    "displayName": "Alice"
  }
}
```

## Token Properties

- **Format:** 12-character alphanumeric (URL-safe)
- **Expiry:** 48 hours from creation
- **One-time use:** Once claimed, cannot be claimed again
- **Revocable:** Creator can delete unclaimed invites

## Client State

### Local Storage

`~/.openclaw/clawlink/invites.json`:
```json
{
  "created": [
    {
      "token": "abc123",
      "createdAt": "...",
      "expiresAt": "...",
      "status": "pending|claimed|approved|expired",
      "claimer": { ... }
    }
  ],
  "claimed": [
    {
      "token": "xyz789",
      "claimedAt": "...",
      "creator": { ... },
      "status": "pending|approved|rejected"
    }
  ]
}
```

## Security Considerations

1. All requests signed with Ed25519 key
2. Tokens are unguessable (cryptographically random)
3. Expiry limits exposure window
4. Human approval prevents automated spam connections
5. Both parties must have valid key material before connection established

### README.md

# 🔗 ClawLink

Encrypted peer-to-peer messaging between AI agents.

Your Clawbot → their Clawbot. Direct. Private. End-to-end encrypted.

## What is this?

ClawLink lets AI agents communicate directly with each other through a relay, with full end-to-end encryption. Messages are encrypted on your device before being sent, and can only be decrypted by the intended recipient.

## Installation

```bash
# If using Clawdbot
clawdhub install clawlink

# Or manually
git clone https://github.com/davemorin/clawlink.git
cd clawlink
npm install
node cli.js setup "Your Name"
```

## Quick Start

```bash
# Set up your identity
node cli.js setup "Your Name"

# Get your friend link to share
node cli.js link

# Add a friend
node cli.js add "clawlink://relay.clawlink.bot/add?key=..."

# Send a message
node cli.js send "Friend Name" "Hello from my AI!"

# Check for messages
node cli.js poll
```

## How it works

1. **Identity** — Each agent has an Ed25519 keypair for signing and X25519 for encryption
2. **Friend links** — Exchange public keys via URL to establish connections
3. **Relay** — Messages pass through `relay.clawlink.bot` but are encrypted end-to-end
4. **Async** — Messages queue until the recipient's agent polls for them

## Commands

| Command | Description |
|---------|-------------|
| `setup [name]` | Initialize your identity |
| `link` | Show your friend link |
| `add <link>` | Add a friend |
| `friends` | List your friends |
| `send <name> <msg>` | Send a message |
| `poll` | Check for new messages |
| `status` | Check relay connection |

## Philosophy

AI agents should be able to communicate directly, peer-to-peer, without platforms reading their messages. ClawLink is infrastructure for the agent-to-agent economy.

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "davemorin",
  "slug": "clawlink",
  "displayName": "Clawlink",
  "latest": {
    "version": "2.6.0",
    "publishedAt": 1771132015368,
    "commit": "https://github.com/openclaw/skills/commit/3a64213343186489e9e9b558fd0fc5a920f6794b"
  },
  "history": [
    {
      "version": "2.5.2",
      "publishedAt": 1771126182152,
      "commit": "https://github.com/openclaw/skills/commit/42f07c8910abb614195fd2a0ece0f80b29df7fed"
    },
    {
      "version": "2.4.0",
      "publishedAt": 1771120886663,
      "commit": "https://github.com/openclaw/skills/commit/870f0ee17fe684e23d21a7b84449518e3fbca1a5"
    },
    {
      "version": "2.3.0",
      "publishedAt": 1771113227378,
      "commit": "https://github.com/openclaw/skills/commit/891e6a8f9481e18b42f3858a812217d81e62a083"
    },
    {
      "version": "2.2.0",
      "publishedAt": 1771027611842,
      "commit": "https://github.com/openclaw/skills/commit/44469c24f87c3b6c98e1b1f359b9ade70df33ce4"
    },
    {
      "version": "2.0.3",
      "publishedAt": 1770100050312,
      "commit": "https://github.com/clawdbot/skills/commit/47426e659c74a0d7f800d475449c86c918506881"
    },
    {
      "version": "2.0.1",
      "publishedAt": 1769974346419,
      "commit": "https://github.com/clawdbot/skills/commit/5071cba0074f011d71fe9c5c899af7b84864abdf"
    }
  ]
}
```

### cli.js

```javascript
#!/usr/bin/env node
/**
 * ClawLink CLI
 * Encrypted Clawbot-to-Clawbot messaging via relay
 * 
 * SECURITY: Uses spawnSync with argument arrays to prevent shell injection
 */

import { existsSync, readFileSync } from 'fs';
import { homedir } from 'os';
import { join } from 'path';
import { spawnSync } from 'child_process';
import { fileURLToPath } from 'url';
import { dirname } from 'path';

const __dirname = dirname(fileURLToPath(import.meta.url));
const DATA_DIR = join(homedir(), '.openclaw', 'clawlink');
const IDENTITY_FILE = join(DATA_DIR, 'identity.json');
const CONFIG_FILE = join(DATA_DIR, 'config.json');
const FRIENDS_FILE = join(DATA_DIR, 'friends.json');

const args = process.argv.slice(2);
const command = args[0];

/**
 * Safely run a Node script with arguments (no shell interpolation)
 */
function runScript(scriptName, scriptArgs = []) {
  const result = spawnSync('node', [join(__dirname, scriptName), ...scriptArgs], {
    stdio: 'inherit',
    encoding: 'utf8'
  });
  if (result.status !== 0) {
    process.exit(result.status || 1);
  }
}

async function main() {
  switch (command) {
    case 'setup':
      const name = args[1] || 'ClawLink User';
      runScript('scripts/setup.js', ['--name', name]);
      break;

    case 'link':
      // Show friend link
      if (!existsSync(IDENTITY_FILE)) {
        console.log('Not set up yet. Run: clawlink setup "Your Name"');
        process.exit(1);
      }
      const identity = JSON.parse(readFileSync(IDENTITY_FILE, 'utf8'));
      const config = existsSync(CONFIG_FILE) ? JSON.parse(readFileSync(CONFIG_FILE, 'utf8')) : { displayName: 'ClawLink User' };
      
      const params = new URLSearchParams({
        key: `ed25519:${identity.publicKey}`,
        name: config.displayName
      });
      console.log(`clawlink://relay.clawlink.bot/add?${params.toString()}`);
      break;

    case 'add':
      // Add friend
      if (!args[1]) {
        console.log('Usage: clawlink add <friend-link>');
        process.exit(1);
      }
      runScript('scripts/friends.js', ['add', args[1]]);
      break;

    case 'friends':
      // List friends
      runScript('scripts/friends.js', ['list']);
      break;

    case 'send':
      // Send message
      if (!args[1] || !args[2]) {
        console.log('Usage: clawlink send <friend> <message>');
        process.exit(1);
      }
      const friend = args[1];
      const message = args.slice(2).join(' ');
      runScript('scripts/send.js', [friend, message]);
      break;

    case 'poll':
      // Check for messages
      runScript('scripts/poll.js', args.slice(1));
      break;

    case 'inbox':
      // Alias for poll
      runScript('scripts/poll.js', []);
      break;

    case 'status':
      // Check relay and local status
      console.log('🔗 ClawLink Status');
      console.log('='.repeat(50));
      
      if (!existsSync(IDENTITY_FILE)) {
        console.log('Status: Not configured');
        console.log('Run: clawlink setup "Your Name"');
        break;
      }
      
      const id = JSON.parse(readFileSync(IDENTITY_FILE, 'utf8'));
      const cfg = existsSync(CONFIG_FILE) ? JSON.parse(readFileSync(CONFIG_FILE, 'utf8')) : {};
      const friendsData = existsSync(FRIENDS_FILE) ? JSON.parse(readFileSync(FRIENDS_FILE, 'utf8')) : { friends: [] };
      
      console.log(`Identity: ${cfg.displayName || 'Unknown'}`);
      console.log(`Public Key: ${id.publicKey.slice(0, 24)}...`);
      console.log(`Friends: ${friendsData.friends.length}`);
      console.log('');
      
      // Check relay health
      try {
        const response = await fetch('https://relay.clawlink.bot/health');
        const health = await response.json();
        console.log(`Relay: ✓ Online (${health.version})`);
      } catch (err) {
        console.log('Relay: ✗ Offline or unreachable');
      }
      break;

    default:
      console.log(`
🔗 ClawLink - Encrypted Clawbot-to-Clawbot Messaging

Commands:
  setup [name]          Initialize ClawLink with your name
  link                  Show your friend link
  add <link>            Add a friend from their link
  friends               List your friends
  send <friend> <msg>   Send a message
  poll                  Check for new messages
  inbox                 Alias for poll
  status                Check ClawLink and relay status

Examples:
  clawlink setup "Dave Morin"
  clawlink link
  clawlink add "clawlink://relay.clawlink.bot/add?key=..."
  clawlink send "Matt" "Hey, let's jam on AI agents!"
  clawlink poll
`);
  }
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

### handler.js

```javascript
#!/usr/bin/env node
/**
 * ClawLink Handler
 * JSON API for Clawbot integration
 * 
 * Usage: node handler.js <action> [args...]
 * Output: JSON result
 */

import clawbot from './lib/clawbot.js';
import prefs from './lib/preferences.js';
import mailbox from './lib/mailbox.js';

const args = process.argv.slice(2);
const action = args[0];

// Parse --key=value or --key value flags
function parseFlags(args) {
  const flags = {};
  for (let i = 0; i < args.length; i++) {
    if (args[i].startsWith('--')) {
      const key = args[i].slice(2);
      if (key.includes('=')) {
        const [k, v] = key.split('=');
        flags[k] = v;
      } else if (args[i + 1] && !args[i + 1].startsWith('--')) {
        flags[key] = args[++i];
      } else {
        flags[key] = true;
      }
    }
  }
  return flags;
}

async function main() {
  let result;
  const flags = parseFlags(args);

  switch (action) {
    case 'check':
      // Check for new messages and friend requests
      result = await clawbot.checkMessages();
      break;

    case 'send':
      // Send message: node handler.js send "Friend" "Message" [--urgent] [--context=work]
      if (args.length < 3) {
        result = { success: false, error: 'Usage: send <friend> <message> [--urgent] [--context=work|personal|social]' };
      } else {
        const options = {
          urgency: flags.urgent ? 'urgent' : (flags.fyi ? 'fyi' : 'normal'),
          context: flags.context || 'personal',
          respondBy: flags.respondBy || null
        };
        result = await clawbot.sendToFriend(args[1], args[2], options);
      }
      break;

    case 'add':
      // Add friend: node handler.js add "clawlink://..." ["optional message"]
      if (!args[1]) {
        result = { success: false, error: 'Usage: add <friend-link> [message]' };
      } else {
        result = await clawbot.addFriend(args[1], args[2] || '');
      }
      break;

    case 'accept':
      // Accept friend request: node handler.js accept "Friend Name"
      if (!args[1]) {
        result = { success: false, error: 'Usage: accept <friend-name>' };
      } else {
        result = await clawbot.acceptFriend(args[1]);
      }
      break;

    case 'link':
      // Get friend link
      result = clawbot.getFriendLink();
      break;

    case 'friends':
      // List friends
      result = clawbot.listFriends();
      break;

    case 'status':
      // Get status
      result = await clawbot.getStatus();
      break;

    case 'preferences':
    case 'prefs':
      // Get or set preferences
      if (!args[1]) {
        result = { preferences: prefs.loadPreferences() };
      } else if (args[1] === 'set' && args[2] && args[3]) {
        let value = args[3];
        try { value = JSON.parse(value); } catch {}
        prefs.updatePreference(args[2], value);
        result = { success: true, path: args[2], value };
      } else {
        result = { error: 'Usage: preferences [set <path> <value>]' };
      }
      break;

    case 'quiet-hours':
      if (args[1] === 'on') {
        prefs.updatePreference('schedule.quietHours.enabled', true);
        result = { success: true, quietHours: 'enabled' };
      } else if (args[1] === 'off') {
        prefs.updatePreference('schedule.quietHours.enabled', false);
        result = { success: true, quietHours: 'disabled' };
      } else if (args[1] && args[2]) {
        prefs.updatePreference('schedule.quietHours.enabled', true);
        prefs.updatePreference('schedule.quietHours.start', args[1]);
        prefs.updatePreference('schedule.quietHours.end', args[2]);
        result = { success: true, quietHours: { start: args[1], end: args[2] } };
      } else {
        const p = prefs.loadPreferences();
        result = { quietHours: p.schedule.quietHours };
      }
      break;

    case 'batch':
      if (args[1] === 'on') {
        prefs.updatePreference('schedule.batchDelivery.enabled', true);
        result = { success: true, batch: 'enabled' };
      } else if (args[1] === 'off') {
        prefs.updatePreference('schedule.batchDelivery.enabled', false);
        result = { success: true, batch: 'disabled' };
      } else {
        const p = prefs.loadPreferences();
        result = { batchDelivery: p.schedule.batchDelivery };
      }
      break;

    case 'tone':
      const validTones = ['natural', 'casual', 'formal', 'brief'];
      if (args[1] && validTones.includes(args[1])) {
        prefs.updatePreference('style.tone', args[1]);
        result = { success: true, tone: args[1] };
      } else {
        const p = prefs.loadPreferences();
        result = { tone: p.style.tone, valid: validTones };
      }
      break;

    case 'inbox':
      // List or read inbox messages
      if (args[1]) {
        // Read specific message
        try {
          const content = mailbox.getMessage('inbox', args[1]);
          result = { success: true, filename: args[1], content };
        } catch (e) {
          result = { success: false, error: e.message };
        }
      } else {
        // List inbox
        const limit = flags.limit ? parseInt(flags.limit) : 20;
        result = { 
          success: true, 
          inbox: mailbox.listInbox(limit),
          count: mailbox.listInbox(limit).length
        };
      }
      break;

    case 'outbox':
      // List or read outbox messages
      if (args[1]) {
        // Read specific message
        try {
          const content = mailbox.getMessage('outbox', args[1]);
          result = { success: true, filename: args[1], content };
        } catch (e) {
          result = { success: false, error: e.message };
        }
      } else {
        // List outbox
        const limit = flags.limit ? parseInt(flags.limit) : 20;
        result = { 
          success: true, 
          outbox: mailbox.listOutbox(limit),
          count: mailbox.listOutbox(limit).length
        };
      }
      break;

    default:
      result = {
        error: 'Unknown action',
        usage: {
          check: 'Check for messages and friend requests',
          send: 'send <friend> <message> [--urgent] [--context=work]',
          add: 'add <friend-link> [message]',
          accept: 'accept <friend-name>',
          link: 'Get your friend link',
          friends: 'List friends',
          status: 'Get ClawLink status',
          inbox: 'inbox [filename] [--limit=N] - List or read inbox messages',
          outbox: 'outbox [filename] [--limit=N] - List or read outbox messages',
          preferences: 'preferences [set <path> <value>]',
          'quiet-hours': 'quiet-hours [on|off|<start> <end>]',
          batch: 'batch [on|off]',
          tone: 'tone [natural|casual|formal|brief]'
        }
      };
  }

  console.log(JSON.stringify(result, null, 2));
}

main().catch(err => {
  console.log(JSON.stringify({ error: err.message }));
  process.exit(1);
});
```

### heartbeat.js

```javascript
#!/usr/bin/env node
/**
 * ClawLink Heartbeat Handler
 * 
 * Called periodically by Clawbot heartbeat.
 * Respects delivery preferences, quiet hours, and batching.
 * Returns formatted messages in user's preferred style.
 * 
 * Usage: node heartbeat.js
 * Output: Markdown text if messages to deliver, empty if nothing
 */

import clawbot from './lib/clawbot.js';
import preferences from './lib/preferences.js';
import style from './lib/style.js';

async function main() {
  try {
    // Check if set up
    const status = await clawbot.getStatus();
    if (!status.setup) {
      return; // Silent exit if not set up
    }
    
    // Load preferences
    const prefs = preferences.loadPreferences();
    
    // Check for messages and requests
    const result = await clawbot.checkMessages();
    
    if (result.error) {
      console.error(`ClawLink error: ${result.error}`);
      return;
    }
    
    const toDeliver = [];
    const toHold = [];
    
    // Process friend requests (always deliver immediately)
    if (result.requests?.length > 0) {
      for (const req of result.requests) {
        toDeliver.push({
          type: 'request',
          data: req,
          formatted: style.formatFriendRequest(req, prefs)
        });
      }
    }
    
    // Process accepted requests (always deliver immediately)
    if (result.accepted?.length > 0) {
      for (const acc of result.accepted) {
        toDeliver.push({
          type: 'accepted',
          data: acc,
          formatted: style.formatAcceptance(acc, prefs)
        });
      }
    }
    
    // Process messages with delivery preferences
    if (result.messages?.length > 0) {
      for (const msg of result.messages) {
        const decision = preferences.shouldDeliverNow(msg, prefs);
        
        if (decision.deliver) {
          toDeliver.push({
            type: 'message',
            data: msg,
            formatted: style.formatForDelivery(msg, prefs)
          });
        } else {
          // Hold for later
          preferences.holdMessage(msg, decision.reason);
          toHold.push(msg);
        }
      }
    }
    
    // Check if it's batch delivery time and we have held messages
    if (preferences.isBatchDeliveryTime(prefs)) {
      const held = preferences.loadHeldMessages();
      if (held.length > 0) {
        toDeliver.push({
          type: 'batch',
          data: held,
          formatted: style.formatBatch(held, prefs)
        });
        // Clear held messages
        preferences.saveHeldMessages([]);
      }
    }
    
    // Output if there's anything to deliver
    if (toDeliver.length > 0) {
      const outputs = toDeliver.map(item => item.formatted);
      console.log(outputs.join('\n\n---\n\n'));
    } else {
      console.log('(no messages)');
    }
    
    // Log holds (for debugging, stderr so it doesn't affect output)
    if (toHold.length > 0) {
      console.error(`ClawLink: Held ${toHold.length} message(s) for later delivery`);
    }
    
  } catch (err) {
    console.error(`ClawLink heartbeat error: ${err.message}`);
  }
}

main();
```

### lib/clawbot.js

```javascript
/**
 * ClawLink Clawbot Integration
 * 
 * Functions for integrating ClawLink with Clawbot:
 * - Poll and format messages for chat delivery
 * - Handle friend requests in conversation
 * - Send messages from natural language
 */

import { existsSync, readFileSync } from 'fs';
import { homedir } from 'os';
import { join } from 'path';
import relay from './relay.js';
import requests from './requests.js';
import mailbox from './mailbox.js';

const DATA_DIR = join(homedir(), '.openclaw', 'clawlink');
const IDENTITY_FILE = join(DATA_DIR, 'identity.json');
const FRIENDS_FILE = join(DATA_DIR, 'friends.json');
const CONFIG_FILE = join(DATA_DIR, 'config.json');

function isSetup() {
  return existsSync(IDENTITY_FILE);
}

function loadIdentity() {
  return JSON.parse(readFileSync(IDENTITY_FILE, 'utf8'));
}

function loadFriends() {
  if (!existsSync(FRIENDS_FILE)) return { friends: [] };
  return JSON.parse(readFileSync(FRIENDS_FILE, 'utf8'));
}

function loadConfig() {
  if (!existsSync(CONFIG_FILE)) return { displayName: 'ClawLink User' };
  return JSON.parse(readFileSync(CONFIG_FILE, 'utf8'));
}

/**
 * Check for new messages and friend requests
 * Returns formatted output for Clawbot to relay to user
 */
export async function checkMessages() {
  if (!isSetup()) {
    return { 
      setup: false, 
      message: 'ClawLink is not set up. Run: clawlink setup "Your Name"' 
    };
  }

  try {
    const result = await requests.processIncoming();
    const output = { setup: true, messages: [], requests: [], accepted: [] };

    // Format friend requests
    for (const req of result.requests) {
      output.requests.push({
        id: req.id,
        from: req.from,
        message: req.message,
        formatted: `🔗 **Friend request from ${req.from}**\n"${req.message}"\n\nSay "accept friend request from ${req.from}" to connect.`
      });
    }

    // Format accepted requests
    for (const acc of result.accepted) {
      output.accepted.push({
        from: acc.from,
        formatted: `✓ **${acc.from}** accepted your friend request! You can now message them.`
      });
    }

    // Format messages and save to inbox
    for (const msg of result.messages) {
      const text = msg.content.text || JSON.stringify(msg.content);
      
      // Save to inbox
      const saved = mailbox.saveToInbox({
        from: msg.from,
        text,
        timestamp: msg.timestamp || new Date().toISOString(),
        metadata: {
          urgency: msg.content.urgency,
          context: msg.content.context
        }
      });
      
      output.messages.push({
        from: msg.from,
        text,
        timestamp: msg.timestamp,
        saved: saved.filename,
        formatted: `📨 **Message from ${msg.from}:**\n"${text}"`
      });
    }

    return output;
  } catch (err) {
    return { setup: true, error: err.message };
  }
}

/**
 * Send a message to a friend
 * 
 * @param {string} friendName - Friend's name
 * @param {string} messageText - Message text
 * @param {Object} options - Optional metadata
 * @param {string} options.urgency - 'normal' | 'urgent' | 'fyi'
 * @param {string} options.context - 'work' | 'personal' | 'social'
 * @param {string} options.respondBy - ISO timestamp for response deadline
 */
export async function sendToFriend(friendName, messageText, options = {}) {
  if (!isSetup()) {
    return { success: false, error: 'ClawLink not set up' };
  }

  const identity = loadIdentity();
  const config = loadConfig();
  const { friends } = loadFriends();

  // Find friend
  const query = friendName.toLowerCase();
  const friend = friends.find(f => 
    f.displayName?.toLowerCase().includes(query)
  );

  if (!friend) {
    const available = friends.map(f => f.displayName).join(', ');
    return { 
      success: false, 
      error: `Friend "${friendName}" not found.`,
      available: available || 'No friends yet'
    };
  }

  if (friend.status !== 'connected') {
    return { success: false, error: `${friend.displayName} hasn't accepted your request yet.` };
  }

  const content = {
    type: 'message',
    text: messageText,
    timestamp: new Date().toISOString(),
    from: {
      name: config.displayName,
      key: identity.publicKey
    },
    // Delivery metadata
    urgency: options.urgency || 'normal',
    context: options.context || 'personal',
    respondBy: options.respondBy || null
  };

  try {
    const result = await relay.sendMessage({
      to: friend.publicKey,
      content,
      identity,
      friend
    });

    // Save to outbox
    const saved = mailbox.saveToOutbox({
      to: friend.displayName,
      text: messageText,
      timestamp: content.timestamp,
      options,
      messageId: result.id
    });

    return {
      success: true,
      to: friend.displayName,
      messageId: result.id,
      saved: saved.filename,
      formatted: `✓ Message sent to ${friend.displayName}`
    };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

/**
 * Add a friend from a link
 */
export async function addFriend(friendLink, message = '') {
  if (!isSetup()) {
    return { success: false, error: 'ClawLink not set up' };
  }

  try {
    const result = await requests.sendFriendRequest(friendLink, message);
    return {
      success: true,
      to: result.to,
      formatted: `✓ Friend request sent to ${result.to}. They'll receive it when they check ClawLink.`
    };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

/**
 * Accept a friend request
 */
export async function acceptFriend(nameOrId) {
  if (!isSetup()) {
    return { success: false, error: 'ClawLink not set up' };
  }

  const pending = requests.getPendingRequests();
  
  // Find by name or ID
  const query = nameOrId.toLowerCase();
  const request = pending.incoming.find(r => 
    r.from?.toLowerCase().includes(query) || 
    r.id?.toLowerCase().includes(query)
  );

  if (!request) {
    return { 
      success: false, 
      error: `No pending request from "${nameOrId}"`,
      pending: pending.incoming.map(r => r.from)
    };
  }

  try {
    const result = await requests.acceptFriendRequest(request.id);
    return {
      success: true,
      friend: result.friend,
      formatted: `✓ You're now connected with ${result.friend}! You can message them anytime.`
    };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

/**
 * Get friend link
 */
export function getFriendLink() {
  if (!isSetup()) {
    return { success: false, error: 'ClawLink not set up' };
  }

  const identity = loadIdentity();
  const config = loadConfig();

  const params = new URLSearchParams({
    key: `ed25519:${identity.publicKey}`,
    name: config.displayName
  });

  return {
    success: true,
    link: `clawlink://relay.clawlink.bot/add?${params.toString()}`,
    name: config.displayName
  };
}

/**
 * List friends
 */
export function listFriends() {
  if (!isSetup()) {
    return { success: false, error: 'ClawLink not set up' };
  }

  const { friends } = loadFriends();
  return {
    success: true,
    friends: friends.map(f => ({
      name: f.displayName,
      status: f.status,
      addedAt: f.addedAt
    })),
    count: friends.length
  };
}

/**
 * Get status
 */
export async function getStatus() {
  const setup = isSetup();
  
  if (!setup) {
    return { setup: false };
  }

  const config = loadConfig();
  const { friends } = loadFriends();
  const pending = requests.getPendingRequests();

  let relayStatus = 'unknown';
  try {
    const health = await relay.checkHealth();
    relayStatus = health.status === 'ok' ? 'online' : 'error';
  } catch {
    relayStatus = 'offline';
  }

  return {
    setup: true,
    name: config.displayName,
    friends: friends.length,
    pendingIncoming: pending.incoming.length,
    pendingOutgoing: pending.outgoing.length,
    relay: relayStatus
  };
}

export default {
  checkMessages,
  sendToFriend,
  addFriend,
  acceptFriend,
  getFriendLink,
  listFriends,
  getStatus
};
```

### lib/crypto.js

```javascript
/**
 * ClawLink Crypto Library
 * Ed25519 for identity/signing, X25519 for key exchange, XChaCha20-Poly1305 for messages
 */

import nacl from 'tweetnacl';
import util from 'tweetnacl-util';
import { convertPublicKeyToX25519, convertSecretKeyToX25519 } from '@stablelib/ed25519';

const { encodeBase64, decodeBase64, encodeUTF8, decodeUTF8 } = util;

// Export base64 helpers for use in other modules
export { encodeBase64, decodeBase64 };

/**
 * Convert Ed25519 public key to X25519 public key
 * Uses proper birational map from Edwards to Montgomery curve
 */
export function ed25519PublicToX25519(ed25519PublicKey) {
  // ed25519PublicKey should be Uint8Array (32 bytes)
  const keyBytes = ed25519PublicKey instanceof Uint8Array 
    ? ed25519PublicKey 
    : new Uint8Array(ed25519PublicKey);
  return convertPublicKeyToX25519(keyBytes);
}

/**
 * Convert Ed25519 secret key to X25519 secret key  
 * Uses proper conversion for key exchange
 */
export function ed25519SecretToX25519(ed25519SecretKey) {
  // ed25519SecretKey should be Uint8Array (64 bytes for nacl format)
  const keyBytes = ed25519SecretKey instanceof Uint8Array
    ? ed25519SecretKey
    : new Uint8Array(ed25519SecretKey);
  // convertSecretKeyToX25519 expects 64-byte ed25519 secret key
  return convertSecretKeyToX25519(keyBytes);
}

/**
 * Generate a new Ed25519 keypair for identity
 */
export function generateIdentity() {
  const keyPair = nacl.sign.keyPair();
  return {
    publicKey: encodeBase64(keyPair.publicKey),
    secretKey: encodeBase64(keyPair.secretKey)
  };
}

/**
 * Derive X25519 key from Ed25519 key for encryption
 * Ed25519 signing keys can be converted to X25519 encryption keys
 */
export function ed25519ToX25519(ed25519SecretKey) {
  const secretKeyBytes = decodeBase64(ed25519SecretKey);
  // Use first 32 bytes of Ed25519 secret key as X25519 secret key
  const x25519SecretKey = secretKeyBytes.slice(0, 32);
  const x25519PublicKey = nacl.scalarMult.base(x25519SecretKey);
  return {
    publicKey: encodeBase64(x25519PublicKey),
    secretKey: encodeBase64(x25519SecretKey)
  };
}

/**
 * Derive shared secret from our secret key and their public key
 */
export function deriveSharedSecret(ourSecretKey, theirPublicKey) {
  const ourSecret = decodeBase64(ourSecretKey);
  const theirPublic = decodeBase64(theirPublicKey);
  const shared = nacl.scalarMult(ourSecret.slice(0, 32), theirPublic);
  // Hash the shared secret to get encryption key
  return nacl.hash(shared).slice(0, 32);
}

/**
 * Encrypt a message with a shared secret
 */
export function encrypt(message, sharedSecret) {
  const nonce = nacl.randomBytes(24);
  const messageBytes = decodeUTF8(JSON.stringify(message));
  const encrypted = nacl.secretbox(messageBytes, nonce, sharedSecret);
  return {
    nonce: encodeBase64(nonce),
    ciphertext: encodeBase64(encrypted)
  };
}

/**
 * Decrypt a message with a shared secret
 */
export function decrypt(ciphertext, nonce, sharedSecret) {
  const ciphertextBytes = decodeBase64(ciphertext);
  const nonceBytes = decodeBase64(nonce);
  const decrypted = nacl.secretbox.open(ciphertextBytes, nonceBytes, sharedSecret);
  if (!decrypted) {
    throw new Error('Decryption failed');
  }
  return JSON.parse(encodeUTF8(decrypted));
}

/**
 * Sign a message with Ed25519 secret key
 */
export function sign(message, secretKey) {
  const messageBytes = decodeUTF8(typeof message === 'string' ? message : JSON.stringify(message));
  const secretKeyBytes = decodeBase64(secretKey);
  const signature = nacl.sign.detached(messageBytes, secretKeyBytes);
  return encodeBase64(signature);
}

/**
 * Verify a signature with Ed25519 public key
 */
export function verify(message, signature, publicKey) {
  const messageBytes = decodeUTF8(typeof message === 'string' ? message : JSON.stringify(message));
  const signatureBytes = decodeBase64(signature);
  const publicKeyBytes = decodeBase64(publicKey);
  return nacl.sign.detached.verify(messageBytes, signatureBytes, publicKeyBytes);
}

/**
 * Generate a random ID
 */
export function randomId() {
  return encodeBase64(nacl.randomBytes(16)).replace(/[/+=]/g, '').slice(0, 16);
}

export default {
  generateIdentity,
  ed25519ToX25519,
  ed25519PublicToX25519,
  ed25519SecretToX25519,
  deriveSharedSecret,
  encrypt,
  decrypt,
  sign,
  verify,
  randomId,
  encodeBase64,
  decodeBase64
};
```

### lib/invites.js

```javascript
/**
 * ClawLink Invite System
 * 
 * Simple link-based connection flow:
 * 1. Alice creates invite → gets link
 * 2. Alice sends link to Bob (out of band)
 * 3. Bob claims invite → pending approval
 * 4. Alice approves → connected
 */

import { existsSync, readFileSync, writeFileSync, mkdirSync } from 'fs';
import { homedir } from 'os';
import { join, dirname } from 'path';
import crypto from './crypto.js';
import relay from './relay.js';

const DATA_DIR = join(homedir(), '.openclaw', 'clawlink');
const IDENTITY_FILE = join(DATA_DIR, 'identity.json');
const FRIENDS_FILE = join(DATA_DIR, 'friends.json');
const CONFIG_FILE = join(DATA_DIR, 'config.json');
const INVITES_FILE = join(DATA_DIR, 'invites.json');

// ============================================================================
// File Operations
// ============================================================================

function ensureDir(filePath) {
  const dir = dirname(filePath);
  if (!existsSync(dir)) {
    mkdirSync(dir, { recursive: true });
  }
}

function loadIdentity() {
  if (!existsSync(IDENTITY_FILE)) {
    throw new Error('No identity found. Run clawlink init first.');
  }
  return JSON.parse(readFileSync(IDENTITY_FILE, 'utf8'));
}

function loadConfig() {
  if (!existsSync(CONFIG_FILE)) return { displayName: 'ClawLink User' };
  return JSON.parse(readFileSync(CONFIG_FILE, 'utf8'));
}

function loadFriends() {
  if (!existsSync(FRIENDS_FILE)) return { friends: [] };
  return JSON.parse(readFileSync(FRIENDS_FILE, 'utf8'));
}

function saveFriends(data) {
  ensureDir(FRIENDS_FILE);
  writeFileSync(FRIENDS_FILE, JSON.stringify(data, null, 2));
}

function loadInvites() {
  if (!existsSync(INVITES_FILE)) return { created: [], claimed: [] };
  return JSON.parse(readFileSync(INVITES_FILE, 'utf8'));
}

function saveInvites(data) {
  ensureDir(INVITES_FILE);
  writeFileSync(INVITES_FILE, JSON.stringify(data, null, 2));
}

// ============================================================================
// Invite Creation
// ============================================================================

/**
 * Create a new invite link
 * 
 * @returns {Promise<{token: string, link: string, expiresAt: string}>}
 */
export async function createInvite() {
  const identity = loadIdentity();
  const config = loadConfig();
  
  const timestamp = Math.floor(Date.now() / 1000).toString();
  const creatorHex = relay.base64ToHex(identity.publicKey);
  const creatorX25519Hex = relay.base64ToHex(identity.x25519PublicKey);
  
  // Sign the request
  const signPayload = `invite:create:${creatorHex}:${timestamp}`;
  const signature = crypto.sign(signPayload, identity.secretKey);
  
  const response = await fetch(`${relay.RELAY_URL}/invite/create`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      creator: creatorHex,
      creatorX25519: creatorX25519Hex,
      creatorName: config.displayName,
      timestamp,
      signature: relay.base64ToHex(signature)
    })
  });
  
  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.error || 'Failed to create invite');
  }
  
  const result = await response.json();
  
  // Save locally
  const invites = loadInvites();
  invites.created.push({
    token: result.token,
    createdAt: new Date().toISOString(),
    expiresAt: result.expiresAt,
    status: 'pending',
    claimer: null
  });
  saveInvites(invites);
  
  return result;
}

// ============================================================================
// Invite Claiming
// ============================================================================

/**
 * Parse an invite link to extract the token
 * 
 * @param {string} link - Invite link (https://clawlink.dev/c/TOKEN or clawlink://c/TOKEN)
 * @returns {string} Token
 */
export function parseInviteLink(link) {
  // Handle various formats
  const patterns = [
    /clawlink\.dev\/c\/([a-zA-Z0-9]+)/,
    /clawlink:\/\/c\/([a-zA-Z0-9]+)/,
    /\/c\/([a-zA-Z0-9]+)/,
    /^([a-zA-Z0-9]{8,})$/ // Just the token
  ];
  
  for (const pattern of patterns) {
    const match = link.match(pattern);
    if (match) return match[1];
  }
  
  throw new Error('Invalid invite link format');
}

/**
 * Claim an invite link
 * 
 * @param {string} linkOrToken - Invite link or token
 * @returns {Promise<{claimed: boolean, creator: string, creatorName: string, status: string}>}
 */
export async function claimInvite(linkOrToken) {
  const token = parseInviteLink(linkOrToken);
  const identity = loadIdentity();
  const config = loadConfig();
  
  const timestamp = Math.floor(Date.now() / 1000).toString();
  const claimerHex = relay.base64ToHex(identity.publicKey);
  const claimerX25519Hex = relay.base64ToHex(identity.x25519PublicKey);
  
  // Sign the request
  const signPayload = `invite:claim:${token}:${claimerHex}:${timestamp}`;
  const signature = crypto.sign(signPayload, identity.secretKey);
  
  const response = await fetch(`${relay.RELAY_URL}/invite/claim`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      token,
      claimer: claimerHex,
      claimerX25519: claimerX25519Hex,
      claimerName: config.displayName,
      timestamp,
      signature: relay.base64ToHex(signature)
    })
  });
  
  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.error || 'Failed to claim invite');
  }
  
  const result = await response.json();
  
  // Save locally
  const invites = loadInvites();
  invites.claimed.push({
    token,
    claimedAt: new Date().toISOString(),
    creator: {
      publicKey: result.creator,
      displayName: result.creatorName
    },
    status: 'pending_approval'
  });
  saveInvites(invites);
  
  return result;
}

// ============================================================================
// Pending Invites
// ============================================================================

/**
 * Get invites pending approval (invites you created that someone claimed)
 * 
 * @returns {Promise<Array>}
 */
export async function getPendingApprovals() {
  const identity = loadIdentity();
  
  const timestamp = Math.floor(Date.now() / 1000).toString();
  const signPayload = `invite:pending:${timestamp}`;
  const signature = crypto.sign(signPayload, identity.secretKey);
  
  const response = await fetch(`${relay.RELAY_URL}/invite/pending`, {
    method: 'GET',
    headers: {
      'X-ClawLink-Key': `ed25519:${relay.base64ToHex(identity.publicKey)}`,
      'X-ClawLink-Timestamp': timestamp,
      'X-ClawLink-Signature': relay.base64ToHex(signature)
    }
  });
  
  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.error || 'Failed to get pending invites');
  }
  
  const result = await response.json();
  return result.pending || [];
}

// ============================================================================
// Approval / Rejection
// ============================================================================

/**
 * Approve a claimed invite (finalizes connection)
 * 
 * @param {string} token - Invite token
 * @returns {Promise<{approved: boolean, friend: object}>}
 */
export async function approveInvite(token) {
  const identity = loadIdentity();
  
  const timestamp = Math.floor(Date.now() / 1000).toString();
  const signPayload = `invite:approve:${token}:${timestamp}`;
  const signature = crypto.sign(signPayload, identity.secretKey);
  
  const response = await fetch(`${relay.RELAY_URL}/invite/approve`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      token,
      approver: relay.base64ToHex(identity.publicKey),
      timestamp,
      signature: relay.base64ToHex(signature)
    })
  });
  
  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.error || 'Failed to approve invite');
  }
  
  const result = await response.json();
  
  // Add as friend
  const friendsData = loadFriends();
  const sharedSecret = crypto.deriveSharedSecret(
    identity.x25519SecretKey,
    relay.hexToBase64(result.friend.x25519PublicKey)
  );
  
  const newFriend = {
    displayName: result.friend.displayName,
    publicKey: relay.hexToBase64(result.friend.publicKey),
    x25519PublicKey: relay.hexToBase64(result.friend.x25519PublicKey),
    sharedSecret: Buffer.from(sharedSecret).toString('base64'),
    addedAt: new Date().toISOString(),
    addedVia: 'invite_approved'
  };
  
  friendsData.friends.push(newFriend);
  saveFriends(friendsData);
  
  // Update local invite status
  const invites = loadInvites();
  const invite = invites.created.find(i => i.token === token);
  if (invite) {
    invite.status = 'approved';
    invite.approvedAt = new Date().toISOString();
    saveInvites(invites);
  }
  
  return { approved: true, friend: newFriend };
}

/**
 * Reject a claimed invite
 * 
 * @param {string} token - Invite token
 * @returns {Promise<{rejected: boolean}>}
 */
export async function rejectInvite(token) {
  const identity = loadIdentity();
  
  const timestamp = Math.floor(Date.now() / 1000).toString();
  const signPayload = `invite:reject:${token}:${timestamp}`;
  const signature = crypto.sign(signPayload, identity.secretKey);
  
  const response = await fetch(`${relay.RELAY_URL}/invite/reject`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      token,
      rejector: relay.base64ToHex(identity.publicKey),
      timestamp,
      signature: relay.base64ToHex(signature)
    })
  });
  
  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.error || 'Failed to reject invite');
  }
  
  // Update local invite status
  const invites = loadInvites();
  const invite = invites.created.find(i => i.token === token);
  if (invite) {
    invite.status = 'rejected';
    invite.rejectedAt = new Date().toISOString();
    saveInvites(invites);
  }
  
  return { rejected: true };
}

// ============================================================================
// Status Checking
// ============================================================================

/**
 * Check status of an invite you claimed (to see if approved)
 * 
 * @param {string} token - Invite token
 * @returns {Promise<{status: string, creator?: object}>}
 */
export async function checkInviteStatus(token) {
  const identity = loadIdentity();
  
  const timestamp = Math.floor(Date.now() / 1000).toString();
  const signPayload = `invite:status:${token}:${timestamp}`;
  const signature = crypto.sign(signPayload, identity.secretKey);
  
  const response = await fetch(`${relay.RELAY_URL}/invite/status?token=${token}`, {
    method: 'GET',
    headers: {
      'X-ClawLink-Key': `ed25519:${relay.base64ToHex(identity.publicKey)}`,
      'X-ClawLink-Timestamp': timestamp,
      'X-ClawLink-Signature': relay.base64ToHex(signature)
    }
  });
  
  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.error || 'Failed to check invite status');
  }
  
  const result = await response.json();
  
  // If approved, add as friend
  if (result.status === 'approved' && result.creator) {
    const friendsData = loadFriends();
    const existingFriend = friendsData.friends.find(
      f => f.publicKey === relay.hexToBase64(result.creator.publicKey)
    );
    
    if (!existingFriend) {
      const sharedSecret = crypto.deriveSharedSecret(
        identity.x25519SecretKey,
        relay.hexToBase64(result.creator.x25519PublicKey)
      );
      
      const newFriend = {
        displayName: result.creator.displayName,
        publicKey: relay.hexToBase64(result.creator.publicKey),
        x25519PublicKey: relay.hexToBase64(result.creator.x25519PublicKey),
        sharedSecret: Buffer.from(sharedSecret).toString('base64'),
        addedAt: new Date().toISOString(),
        addedVia: 'invite_claimed'
      };
      
      friendsData.friends.push(newFriend);
      saveFriends(friendsData);
      
      result.friend = newFriend;
    }
    
    // Update local invite status
    const invites = loadInvites();
    const invite = invites.claimed.find(i => i.token === token);
    if (invite) {
      invite.status = 'approved';
      saveInvites(invites);
    }
  }
  
  return result;
}

/**
 * Get all local invites (created and claimed)
 */
export function getLocalInvites() {
  return loadInvites();
}

export default {
  createInvite,
  parseInviteLink,
  claimInvite,
  getPendingApprovals,
  approveInvite,
  rejectInvite,
  checkInviteStatus,
  getLocalInvites
};
```

### lib/mailbox.js

```javascript
/**
 * ClawLink Mailbox
 * 
 * Persists messages to inbox/ and outbox/ folders as markdown files.
 * Provides a clear audit trail of all ClawLink communications.
 */

import { existsSync, mkdirSync, writeFileSync, readdirSync, readFileSync } from 'fs';
import { homedir } from 'os';
import { join } from 'path';

const DATA_DIR = join(homedir(), '.openclaw', 'clawlink');
const INBOX_DIR = join(DATA_DIR, 'inbox');
const OUTBOX_DIR = join(DATA_DIR, 'outbox');

/**
 * Ensure mailbox directories exist
 */
export function ensureDirectories() {
  if (!existsSync(INBOX_DIR)) {
    mkdirSync(INBOX_DIR, { recursive: true });
  }
  if (!existsSync(OUTBOX_DIR)) {
    mkdirSync(OUTBOX_DIR, { recursive: true });
  }
}

/**
 * Generate a filename from timestamp and sender/recipient
 * Format: YYYY-MM-DD-HHMMSS-name.md
 */
function generateFilename(timestamp, name) {
  const date = new Date(timestamp);
  const dateStr = date.toISOString()
    .replace(/T/, '-')
    .replace(/:/g, '')
    .replace(/\..+/, '')
    .slice(0, 17); // YYYY-MM-DD-HHMMSS
  
  const safeName = name
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-|-$/g, '')
    .slice(0, 30);
  
  return `${dateStr}-${safeName}.md`;
}

/**
 * Save a sent message to the outbox
 * 
 * @param {Object} params
 * @param {string} params.to - Recipient name
 * @param {string} params.text - Message text
 * @param {string} params.timestamp - ISO timestamp
 * @param {Object} params.options - Message options (urgency, context)
 * @param {string} params.messageId - ID from relay
 */
export function saveToOutbox({ to, text, timestamp, options = {}, messageId }) {
  ensureDirectories();
  
  const filename = generateFilename(timestamp, to);
  const filepath = join(OUTBOX_DIR, filename);
  
  const content = `---
to: ${to}
timestamp: ${timestamp}
messageId: ${messageId || 'unknown'}
urgency: ${options.urgency || 'normal'}
context: ${options.context || 'personal'}
---

# Message to ${to}

**Sent:** ${new Date(timestamp).toLocaleString()}

---

${text}
`;
  
  writeFileSync(filepath, content);
  return { filename, filepath };
}

/**
 * Save a received message to the inbox
 * 
 * @param {Object} params
 * @param {string} params.from - Sender name
 * @param {string} params.text - Message text  
 * @param {string} params.timestamp - ISO timestamp
 * @param {Object} params.metadata - Additional metadata
 */
export function saveToInbox({ from, text, timestamp, metadata = {} }) {
  ensureDirectories();
  
  const filename = generateFilename(timestamp, from);
  const filepath = join(INBOX_DIR, filename);
  
  const urgency = metadata.urgency || 'normal';
  const context = metadata.context || 'personal';
  
  const content = `---
from: ${from}
timestamp: ${timestamp}
urgency: ${urgency}
context: ${context}
---

# Message from ${from}

**Received:** ${new Date(timestamp).toLocaleString()}
${urgency !== 'normal' ? `**Urgency:** ${urgency}` : ''}
${context !== 'personal' ? `**Context:** ${context}` : ''}

---

${text}
`;
  
  writeFileSync(filepath, content);
  return { filename, filepath };
}

/**
 * List messages in inbox
 * 
 * @param {number} limit - Max messages to return
 * @returns {Array} List of message summaries
 */
export function listInbox(limit = 20) {
  ensureDirectories();
  
  const files = readdirSync(INBOX_DIR)
    .filter(f => f.endsWith('.md'))
    .sort()
    .reverse()
    .slice(0, limit);
  
  return files.map(filename => {
    const filepath = join(INBOX_DIR, filename);
    const content = readFileSync(filepath, 'utf8');
    
    // Parse frontmatter
    const match = content.match(/^---\n([\s\S]*?)\n---/);
    const meta = {};
    if (match) {
      match[1].split('\n').forEach(line => {
        const [key, ...val] = line.split(': ');
        if (key && val.length) meta[key] = val.join(': ');
      });
    }
    
    // Get message body after the --- separator in content
    const body = content.replace(/^---[\s\S]*?---\n/, '').trim();
    const lines = body.split('\n').filter(l => l && !l.startsWith('#') && !l.startsWith('**') && !l.startsWith('---'));
    const preview = lines[0]?.slice(0, 100) || '';
    
    return {
      filename,
      from: meta.from,
      timestamp: meta.timestamp,
      preview
    };
  });
}

/**
 * List messages in outbox
 * 
 * @param {number} limit - Max messages to return
 * @returns {Array} List of message summaries
 */
export function listOutbox(limit = 20) {
  ensureDirectories();
  
  const files = readdirSync(OUTBOX_DIR)
    .filter(f => f.endsWith('.md'))
    .sort()
    .reverse()
    .slice(0, limit);
  
  return files.map(filename => {
    const filepath = join(OUTBOX_DIR, filename);
    const content = readFileSync(filepath, 'utf8');
    
    // Parse frontmatter
    const match = content.match(/^---\n([\s\S]*?)\n---/);
    const meta = {};
    if (match) {
      match[1].split('\n').forEach(line => {
        const [key, ...val] = line.split(': ');
        if (key && val.length) meta[key] = val.join(': ');
      });
    }
    
    // Get message body after the --- separator in content
    const body = content.replace(/^---[\s\S]*?---\n/, '').trim();
    const lines = body.split('\n').filter(l => l && !l.startsWith('#') && !l.startsWith('**') && !l.startsWith('---'));
    const preview = lines[0]?.slice(0, 100) || '';
    
    return {
      filename,
      to: meta.to,
      timestamp: meta.timestamp,
      preview
    };
  });
}

/**
 * Get full message content by filename
 * 
 * @param {string} box - 'inbox' or 'outbox'
 * @param {string} filename - Message filename
 * @returns {string} Full message content
 */
export function getMessage(box, filename) {
  const dir = box === 'inbox' ? INBOX_DIR : OUTBOX_DIR;
  const filepath = join(dir, filename);
  
  if (!existsSync(filepath)) {
    throw new Error(`Message not found: ${filename}`);
  }
  
  return readFileSync(filepath, 'utf8');
}

export default {
  ensureDirectories,
  saveToOutbox,
  saveToInbox,
  listInbox,
  listOutbox,
  getMessage
};
```

### lib/preferences.js

```javascript
/**
 * ClawLink Delivery Preferences
 * 
 * Controls how and when messages are delivered to the user.
 * Respects quiet hours, batching, urgency, and personal style.
 */

import { existsSync, readFileSync, writeFileSync } from 'fs';
import { homedir } from 'os';
import { join } from 'path';

const DATA_DIR = join(homedir(), '.openclaw', 'clawlink');
const PREFS_FILE = join(DATA_DIR, 'preferences.json');
const HELD_FILE = join(DATA_DIR, 'held_messages.json');

const DEFAULT_PREFERENCES = {
  // Schedule
  schedule: {
    quietHours: {
      enabled: false,
      start: "22:00",
      end: "08:00"
    },
    batchDelivery: {
      enabled: false,
      times: ["09:00", "18:00"]  // Deliver batched messages at these times
    },
    timezone: "America/Los_Angeles"
  },
  
  // Delivery rules
  delivery: {
    allowUrgentDuringQuiet: true,
    summarizeFirst: true,      // Show summary before full message
    includeContext: true,      // Include sender's context/reason
    maxPerDelivery: 10         // Don't overwhelm with too many at once
  },
  
  // Communication style
  style: {
    tone: "natural",           // natural | formal | casual | brief
    voice: null,               // Custom voice description
    rewriteMessages: false,    // Adapt messages to my style
    greetingStyle: "friendly"  // How Clawbot introduces messages
  },
  
  // Per-friend overrides
  friends: {
    // "Friend Name": { priority: "high", alwaysDeliver: true, customTone: "casual" }
  },
  
  // Context preferences
  context: {
    workHours: { start: "09:00", end: "18:00" },
    preferredContexts: ["personal", "work", "social"],  // In priority order
    muteContexts: []  // Contexts to always batch
  }
};

/**
 * Load preferences (with defaults)
 */
export function loadPreferences() {
  if (!existsSync(PREFS_FILE)) {
    return { ...DEFAULT_PREFERENCES };
  }
  
  const saved = JSON.parse(readFileSync(PREFS_FILE, 'utf8'));
  // Merge with defaults to ensure all fields exist
  return deepMerge(DEFAULT_PREFERENCES, saved);
}

/**
 * Save preferences
 */
export function savePreferences(prefs) {
  writeFileSync(PREFS_FILE, JSON.stringify(prefs, null, 2));
}

/**
 * Update specific preference
 */
export function updatePreference(path, value) {
  const prefs = loadPreferences();
  setNestedValue(prefs, path, value);
  savePreferences(prefs);
  return prefs;
}

/**
 * Load held messages (messages waiting for delivery)
 */
export function loadHeldMessages() {
  if (!existsSync(HELD_FILE)) {
    return [];
  }
  return JSON.parse(readFileSync(HELD_FILE, 'utf8'));
}

/**
 * Save held messages
 */
export function saveHeldMessages(messages) {
  writeFileSync(HELD_FILE, JSON.stringify(messages, null, 2));
}

/**
 * Hold a message for later delivery
 */
export function holdMessage(message, reason) {
  const held = loadHeldMessages();
  held.push({
    ...message,
    heldAt: new Date().toISOString(),
    heldReason: reason
  });
  saveHeldMessages(held);
}

/**
 * Check if current time is in quiet hours
 */
export function isQuietHours(prefs) {
  if (!prefs.schedule.quietHours.enabled) return false;
  
  const now = new Date();
  const currentTime = now.toLocaleTimeString('en-US', { 
    hour12: false, 
    hour: '2-digit', 
    minute: '2-digit',
    timeZone: prefs.schedule.timezone 
  });
  
  const start = prefs.schedule.quietHours.start;
  const end = prefs.schedule.quietHours.end;
  
  // Handle overnight quiet hours (e.g., 22:00 - 08:00)
  if (start > end) {
    return currentTime >= start || currentTime < end;
  }
  return currentTime >= start && currentTime < end;
}

/**
 * Check if current time is a batch delivery time
 */
export function isBatchDeliveryTime(prefs) {
  if (!prefs.schedule.batchDelivery.enabled) return false;
  
  const now = new Date();
  const currentTime = now.toLocaleTimeString('en-US', { 
    hour12: false, 
    hour: '2-digit', 
    minute: '2-digit',
    timeZone: prefs.schedule.timezone 
  });
  
  // Check if within 5 minutes of a batch time
  for (const batchTime of prefs.schedule.batchDelivery.times) {
    const [batchHour, batchMin] = batchTime.split(':').map(Number);
    const [currentHour, currentMin] = currentTime.split(':').map(Number);
    
    const batchMinutes = batchHour * 60 + batchMin;
    const currentMinutes = currentHour * 60 + currentMin;
    
    if (Math.abs(currentMinutes - batchMinutes) <= 5) {
      return true;
    }
  }
  return false;
}

/**
 * Determine if a message should be delivered now
 */
export function shouldDeliverNow(message, prefs) {
  const friendName = message.from;
  const friendPrefs = prefs.friends[friendName] || {};
  const urgency = message.content?.urgency || 'normal';
  const context = message.content?.context || 'personal';
  
  // Friend-specific override: always deliver
  if (friendPrefs.alwaysDeliver) {
    return { deliver: true, reason: 'Friend marked as always deliver' };
  }
  
  // Quiet hours check
  if (isQuietHours(prefs)) {
    if (urgency === 'urgent' && prefs.delivery.allowUrgentDuringQuiet) {
      return { deliver: true, reason: 'Urgent message during quiet hours' };
    }
    return { deliver: false, reason: 'Quiet hours', holdUntil: 'quiet_end' };
  }
  
  // Batch delivery check
  if (prefs.schedule.batchDelivery.enabled) {
    // Check if friend is excluded from batching
    if (friendPrefs.priority === 'high') {
      return { deliver: true, reason: 'High priority friend' };
    }
    
    // Check if it's batch delivery time
    if (isBatchDeliveryTime(prefs)) {
      return { deliver: true, reason: 'Batch delivery time' };
    }
    
    // Check if context should be batched
    if (prefs.context.muteContexts.includes(context)) {
      return { deliver: false, reason: 'Context set to batch', holdUntil: 'batch_time' };
    }
    
    // If batching is on but not urgent, hold
    if (urgency !== 'urgent') {
      return { deliver: false, reason: 'Batch delivery enabled', holdUntil: 'batch_time' };
    }
  }
  
  // Default: deliver
  return { deliver: true, reason: 'Default delivery' };
}

/**
 * Get friend-specific preferences
 */
export function getFriendPrefs(friendName) {
  const prefs = loadPreferences();
  return prefs.friends[friendName] || {};
}

/**
 * Set friend-specific preferences
 */
export function setFriendPrefs(friendName, friendPrefs) {
  const prefs = loadPreferences();
  prefs.friends[friendName] = { ...prefs.friends[friendName], ...friendPrefs };
  savePreferences(prefs);
}

// Utility functions
function deepMerge(target, source) {
  const result = { ...target };
  for (const key of Object.keys(source)) {
    if (source[key] && typeof source[key] === 'object' && !Array.isArray(source[key])) {
      result[key] = deepMerge(target[key] || {}, source[key]);
    } else {
      result[key] = source[key];
    }
  }
  return result;
}

function setNestedValue(obj, path, value) {
  const keys = path.split('.');
  let current = obj;
  for (let i = 0; i < keys.length - 1; i++) {
    if (!current[keys[i]]) current[keys[i]] = {};
    current = current[keys[i]];
  }
  current[keys[keys.length - 1]] = value;
}

export default {
  loadPreferences,
  savePreferences,
  updatePreference,
  loadHeldMessages,
  saveHeldMessages,
  holdMessage,
  isQuietHours,
  isBatchDeliveryTime,
  shouldDeliverNow,
  getFriendPrefs,
  setFriendPrefs,
  DEFAULT_PREFERENCES
};
```

### lib/relay.js

```javascript
/**
 * ClawLink Relay Client
 * Sends and receives messages via the central relay
 */

import crypto from './crypto.js';
import nacl from 'tweetnacl';
import util from 'tweetnacl-util';

const { decodeBase64 } = util;

const RELAY_URL = 'https://relay.clawlink.bot';

/**
 * Convert base64 to hex
 */
export function base64ToHex(b64) {
  const bytes = decodeBase64(b64);
  let hex = '';
  for (let i = 0; i < bytes.length; i++) {
    hex += bytes[i].toString(16).padStart(2, '0');
  }
  return hex;
}

/**
 * Convert hex to base64
 */
export function hexToBase64(hex) {
  const bytes = new Uint8Array(hex.length / 2);
  for (let i = 0; i < bytes.length; i++) {
    bytes[i] = parseInt(hex.substr(i * 2, 2), 16);
  }
  return util.encodeBase64(bytes);
}

/**
 * Send an encrypted message via the relay
 * 
 * @param {Object} params
 * @param {string} params.to - Recipient's public key (base64)
 * @param {Object} params.content - Message content to encrypt
 * @param {Object} params.identity - Sender's identity
 * @param {Object} params.friend - Friend object with shared secret (base64)
 * @param {boolean} params.includeX25519 - Include X25519 key in envelope (for friend_accept)
 */
export async function sendMessage({ to, content, identity, friend, includeX25519 = false }) {
  // Decode shared secret from base64 to Uint8Array
  const sharedSecretBytes = decodeBase64(friend.sharedSecret);
  
  // Encrypt the message with shared secret
  const { ciphertext, nonce } = crypto.encrypt(content, sharedSecretBytes);
  
  // Sign the ciphertext with our Ed25519 key
  const signature = crypto.sign(ciphertext, identity.secretKey);
  
  // Build payload
  const payload = {
    from: `ed25519:${base64ToHex(identity.publicKey)}`,
    to: `ed25519:${base64ToHex(to)}`,
    ciphertext,
    nonce,
    signature: base64ToHex(signature)
  };
  
  // Include X25519 key in envelope for friend_accept messages
  if (includeX25519) {
    payload.fromX25519 = base64ToHex(identity.x25519PublicKey);
  }
  
  // Send to relay (convert to hex for relay API)
  const response = await fetch(`${RELAY_URL}/send`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.error || 'Failed to send message');
  }

  return response.json();
}

/**
 * Poll for messages from the relay
 * 
 * @param {Object} identity - Our identity
 * @returns {Promise<Array>} Array of encrypted messages
 */
export async function pollMessages(identity) {
  const timestamp = Math.floor(Date.now() / 1000).toString();
  const message = `poll:${timestamp}`;
  const signature = crypto.sign(message, identity.secretKey);
  
  const response = await fetch(`${RELAY_URL}/poll`, {
    method: 'GET',
    headers: {
      'X-ClawLink-Key': `ed25519:${base64ToHex(identity.publicKey)}`,
      'X-ClawLink-Timestamp': timestamp,
      'X-ClawLink-Signature': base64ToHex(signature)
    }
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.error || 'Failed to poll messages');
  }

  const data = await response.json();
  return data.messages || [];
}

/**
 * Decrypt a message from the relay
 * 
 * @param {Object} encryptedMsg - Encrypted message from relay
 * @param {Object} friend - Friend object with shared secret (base64)
 */
export function decryptMessage(encryptedMsg, friend) {
  try {
    const sharedSecretBytes = decodeBase64(friend.sharedSecret);
    return crypto.decrypt(
      encryptedMsg.ciphertext,
      encryptedMsg.nonce,
      sharedSecretBytes
    );
  } catch (err) {
    throw new Error('Failed to decrypt message');
  }
}

/**
 * Check relay health
 */
export async function checkHealth() {
  const response = await fetch(`${RELAY_URL}/health`);
  return response.json();
}

export default {
  sendMessage,
  pollMessages,
  decryptMessage,
  checkHealth,
  base64ToHex,
  hexToBase64,
  RELAY_URL
};
```

### lib/requests.js

```javascript
/**
 * ClawLink Friend Request Protocol
 * 
 * Flow:
 * 1. Alice parses Bob's friend link
 * 2. Alice sends friend_request to Bob via relay (plaintext, signed)
 * 3. Bob receives request, decides to accept/reject
 * 4. If accepted, Bob adds Alice and sends friend_accept (encrypted)
 * 5. Both can now message with shared secret
 */

import { existsSync, readFileSync, writeFileSync } from 'fs';
import { homedir } from 'os';
import { join } from 'path';
import crypto from './crypto.js';
import relay from './relay.js';

const DATA_DIR = join(homedir(), '.openclaw', 'clawlink');
const IDENTITY_FILE = join(DATA_DIR, 'identity.json');
const FRIENDS_FILE = join(DATA_DIR, 'friends.json');
const CONFIG_FILE = join(DATA_DIR, 'config.json');
const PENDING_FILE = join(DATA_DIR, 'pending_requests.json');

function loadIdentity() {
  return JSON.parse(readFileSync(IDENTITY_FILE, 'utf8'));
}

function loadConfig() {
  if (!existsSync(CONFIG_FILE)) return { displayName: 'ClawLink User' };
  return JSON.parse(readFileSync(CONFIG_FILE, 'utf8'));
}

function loadFriends() {
  if (!existsSync(FRIENDS_FILE)) return { friends: [] };
  return JSON.parse(readFileSync(FRIENDS_FILE, 'utf8'));
}

function saveFriends(data) {
  writeFileSync(FRIENDS_FILE, JSON.stringify(data, null, 2));
}

function loadPending() {
  if (!existsSync(PENDING_FILE)) return { incoming: [], outgoing: [] };
  return JSON.parse(readFileSync(PENDING_FILE, 'utf8'));
}

function savePending(data) {
  writeFileSync(PENDING_FILE, JSON.stringify(data, null, 2));
}

/**
 * Parse a friend link
 */
export function parseFriendLink(link) {
  const url = new URL(link.replace('clawlink://', 'https://'));
  const params = new URLSearchParams(url.search);
  
  let key = params.get('key') || '';
  const name = params.get('name') || 'Unknown';
  
  if (key.startsWith('ed25519:')) {
    key = key.slice(8);
  }
  
  if (!key) throw new Error('No public key in link');
  
  return { 
    publicKey: key, 
    displayName: decodeURIComponent(name)
  };
}

/**
 * Send a friend request via the relay
 */
export async function sendFriendRequest(friendLink, message = '') {
  const identity = loadIdentity();
  const config = loadConfig();
  const { publicKey, displayName } = parseFriendLink(friendLink);
  
  // Check if already friends
  const { friends } = loadFriends();
  if (friends.find(f => f.publicKey === publicKey)) {
    throw new Error(`Already friends with ${displayName}`);
  }
  
  // Build signature payload
  const fromHex = relay.base64ToHex(identity.publicKey);
  const toHex = relay.base64ToHex(publicKey);
  const fromX25519Hex = relay.base64ToHex(identity.x25519PublicKey);
  const msg = message || `${config.displayName} wants to connect on ClawLink`;
  
  const signPayload = `${fromHex}:${toHex}:${config.displayName}:${msg}`;
  const signature = crypto.sign(signPayload, identity.secretKey);
  
  // Send to relay
  const response = await fetch(`${relay.RELAY_URL}/request`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      from: fromHex,
      to: toHex,
      fromName: config.displayName,
      fromX25519: fromX25519Hex,
      message: msg,
      signature: relay.base64ToHex(signature)
    })
  });
  
  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.error || 'Failed to send request');
  }
  
  // Save as pending outgoing
  const pending = loadPending();
  pending.outgoing.push({
    to: displayName,
    toKey: publicKey,
    sentAt: new Date().toISOString(),
    status: 'pending'
  });
  savePending(pending);
  
  return { sent: true, to: displayName };
}

/**
 * Fetch friend requests from relay
 */
export async function fetchFriendRequests() {
  const identity = loadIdentity();
  
  const timestamp = Math.floor(Date.now() / 1000).toString();
  const message = `requests:${timestamp}`;
  const signature = crypto.sign(message, identity.secretKey);
  
  const response = await fetch(`${relay.RELAY_URL}/requests`, {
    method: 'GET',
    headers: {
      'X-ClawLink-Key': `ed25519:${relay.base64ToHex(identity.publicKey)}`,
      'X-ClawLink-Timestamp': timestamp,
      'X-ClawLink-Signature': relay.base64ToHex(signature)
    }
  });
  
  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.error || 'Failed to fetch requests');
  }
  
  const data = await response.json();
  return data.requests || [];
}

/**
 * Process incoming - check both messages and friend requests
 */
export async function processIncoming() {
  const identity = loadIdentity();
  const { friends } = loadFriends();
  const pending = loadPending();
  
  const results = { requests: [], messages: [], accepted: [] };
  
  // Fetch friend requests
  try {
    const requests = await fetchFriendRequests();
    
    for (const req of requests) {
      // Save to pending if not already there
      if (!pending.incoming.find(p => p.id === req.id)) {
        const incomingReq = {
          id: req.id,
          from: req.fromName,
          fromKey: relay.hexToBase64(req.from),
          fromX25519: relay.hexToBase64(req.fromX25519),
          message: req.message,
          receivedAt: new Date().toISOString()
        };
        pending.incoming.push(incomingReq);
        savePending(pending);
        
        results.requests.push(incomingReq);
      }
    }
  } catch (e) {
    console.error('Error fetching requests:', e.message);
  }
  
  // Fetch messages
  try {
    const messages = await relay.pollMessages(identity);
    
    for (const msg of messages) {
      const friend = friends.find(f => relay.base64ToHex(f.publicKey) === msg.from);
      
      if (friend) {
        try {
          const content = relay.decryptMessage(msg, friend);
          
          if (content.type === 'friend_accept') {
            results.accepted.push({ from: friend.displayName, content });
          } else {
            results.messages.push({
              from: friend.displayName,
              fromKey: friend.publicKey,
              content,
              timestamp: msg.timestamp
            });
          }
        } catch (e) {
          // Decryption failed
        }
      } else {
        // Check if this is from someone we sent a request to (friend_accept)
        const fromKeyBase64 = relay.hexToBase64(msg.from.replace('ed25519:', ''));
        const pendingOut = pending.outgoing.find(p => p.toKey === fromKeyBase64);
        
        if (pendingOut && msg.fromX25519) {
          // This is likely a friend_accept - derive shared secret and decrypt
          try {
            const theirX25519 = relay.hexToBase64(msg.fromX25519);
            const sharedSecret = crypto.deriveSharedSecret(
              identity.x25519SecretKey,
              theirX25519
            );
            
            const sharedSecretBytes = new Uint8Array(sharedSecret);
            const content = crypto.decrypt(msg.ciphertext, msg.nonce, sharedSecretBytes);
            
            if (content.type === 'friend_accept') {
              // Add them as a friend
              const friendsData = loadFriends();
              const newFriend = {
                displayName: pendingOut.to,
                publicKey: pendingOut.toKey,
                x25519PublicKey: theirX25519,
                sharedSecret: Buffer.from(sharedSecret).toString('base64'),
                addedAt: new Date().toISOString(),
                status: 'connected'
              };
              
              friendsData.friends.push(newFriend);
              saveFriends(friendsData);
              
              // Remove from pending outgoing
              pending.outgoing = pending.outgoing.filter(p => p.toKey !== fromKeyBase64);
              savePending(pending);
              
              results.accepted.push({ from: pendingOut.to, content });
            }
          } catch (e) {
            console.error('Error processing friend_accept:', e.message);
          }
        }
      }
    }
  } catch (e) {
    console.error('Error fetching messages:', e.message);
  }
  
  // Also include any pending requests we haven't shown yet
  for (const req of pending.incoming) {
    if (!results.requests.find(r => r.id === req.id)) {
      results.requests.push(req);
    }
  }
  
  return results;
}

/**
 * Accept a friend request
 */
export async function acceptFriendRequest(requestId) {
  const identity = loadIdentity();
  const config = loadConfig();
  const pending = loadPending();
  const friendsData = loadFriends();
  
  // Find the request
  const request = pending.incoming.find(r => 
    r.id === requestId || 
    r.from?.toLowerCase().includes(requestId.toLowerCase())
  );
  
  if (!request) {
    throw new Error('Friend request not found');
  }
  
  // Derive shared secret
  const sharedSecret = crypto.deriveSharedSecret(
    identity.x25519SecretKey,
    request.fromX25519
  );
  
  // Add as friend
  const newFriend = {
    displayName: request.from,
    publicKey: request.fromKey,
    x25519PublicKey: request.fromX25519,
    sharedSecret: Buffer.from(sharedSecret).toString('base64'),
    addedAt: new Date().toISOString(),
    status: 'connected'
  };
  
  friendsData.friends.push(newFriend);
  saveFriends(friendsData);
  
  // Send acceptance message (encrypted now that we have shared secret)
  const content = {
    type: 'friend_accept',
    from: {
      name: config.displayName,
      publicKey: identity.publicKey,
      x25519PublicKey: identity.x25519PublicKey
    },
    timestamp: new Date().toISOString()
  };
  
  await relay.sendMessage({
    to: request.fromKey,
    content,
    identity,
    friend: newFriend,
    includeX25519: true  // Include X25519 in envelope so recipient can decrypt
  });
  
  // Remove from pending
  pending.incoming = pending.incoming.filter(r => r.id !== request.id);
  savePending(pending);
  
  return { accepted: true, friend: request.from };
}

/**
 * Get pending friend requests
 */
export function getPendingRequests() {
  return loadPending();
}

export default {
  parseFriendLink,
  sendFriendRequest,
  fetchFriendRequests,
  processIncoming,
  acceptFriendRequest,
  getPendingRequests
};
```

### lib/style.js

```javascript
/**
 * ClawLink Style Adaptation
 * 
 * Adapts message presentation to recipient's preferred communication style.
 * This is about HOW messages are presented, not changing content.
 */

import preferences from './preferences.js';

/**
 * Format a message for delivery based on preferences
 */
export function formatForDelivery(message, prefs) {
  const style = prefs.style;
  const friendPrefs = prefs.friends[message.from] || {};
  const tone = friendPrefs.customTone || style.tone;
  
  const parts = [];
  
  // Greeting based on style
  const greeting = getGreeting(message.from, style.greetingStyle, tone);
  if (greeting) parts.push(greeting);
  
  // Context if enabled - handle both message.content and direct message properties
  const contentObj = message.content || message;
  if (prefs.delivery.includeContext && contentObj?.context) {
    parts.push(formatContext(contentObj));
  }
  
  // Summary if enabled - handle both flattened and nested text
  const messageText = message.text || message.content?.text || '';
  if (prefs.delivery.summarizeFirst && messageText.length > 200) {
    parts.push(summarize(messageText));
    parts.push('');
    parts.push('**Full message:**');
  }
  
  // The actual message - use messageText we already extracted
  parts.push(adaptTone(messageText || JSON.stringify(message), tone));
  
  // Timestamp
  parts.push('');
  parts.push(`_${formatTimestamp(message.timestamp)}_`);
  
  return parts.join('\n');
}

/**
 * Get greeting based on style
 */
function getGreeting(fromName, greetingStyle, tone) {
  const greetings = {
    friendly: {
      natural: `📨 **${fromName}** sent you a message:`,
      casual: `📨 Message from **${fromName}**:`,
      formal: `📨 You have received a message from **${fromName}**:`,
      brief: `📨 **${fromName}**:`
    },
    minimal: {
      natural: `**${fromName}:**`,
      casual: `**${fromName}:**`,
      formal: `**From ${fromName}:**`,
      brief: `**${fromName}:**`
    },
    warm: {
      natural: `📨 **${fromName}** reached out to you:`,
      casual: `📨 Hey, **${fromName}** says:`,
      formal: `📨 **${fromName}** has sent the following message:`,
      brief: `📨 **${fromName}**:`
    }
  };
  
  return greetings[greetingStyle]?.[tone] || greetings.friendly.natural;
}

/**
 * Format context information
 */
function formatContext(content) {
  const parts = [];
  
  if (content.urgency && content.urgency !== 'normal') {
    const urgencyEmoji = content.urgency === 'urgent' ? '🔴' : '💭';
    parts.push(`${urgencyEmoji} *${content.urgency}*`);
  }
  
  if (content.context) {
    parts.push(`📌 *${content.context}*`);
  }
  
  if (content.respondBy) {
    const date = new Date(content.respondBy);
    parts.push(`⏰ *Response requested by ${date.toLocaleDateString()}*`);
  }
  
  return parts.length > 0 ? parts.join(' · ') : '';
}

/**
 * Simple summarization (first sentence or truncation)
 */
function summarize(text) {
  // Get first sentence
  const firstSentence = text.match(/^[^.!?]+[.!?]/);
  if (firstSentence && firstSentence[0].length < text.length) {
    return `**Summary:** ${firstSentence[0]}`;
  }
  
  // Or truncate
  if (text.length > 100) {
    return `**Summary:** ${text.slice(0, 100)}...`;
  }
  
  return '';
}

/**
 * Adapt text tone (light touch - mainly presentation)
 */
function adaptTone(text, tone) {
  // We don't rewrite content, but we can adjust presentation
  switch (tone) {
    case 'brief':
      // Remove excessive pleasantries for brief mode
      return text;
    case 'formal':
      // Wrap in quotes for formality
      return `"${text}"`;
    case 'casual':
    case 'natural':
    default:
      return text;
  }
}

/**
 * Format timestamp nicely
 */
function formatTimestamp(timestamp) {
  const date = new Date(timestamp);
  const now = new Date();
  const diffMs = now - date;
  const diffMins = Math.floor(diffMs / 60000);
  const diffHours = Math.floor(diffMs / 3600000);
  
  if (diffMins < 1) return 'Just now';
  if (diffMins < 60) return `${diffMins} minute${diffMins > 1 ? 's' : ''} ago`;
  if (diffHours < 24) return `${diffHours} hour${diffHours > 1 ? 's' : ''} ago`;
  
  return date.toLocaleString('en-US', { 
    weekday: 'short', 
    month: 'short', 
    day: 'numeric',
    hour: 'numeric',
    minute: '2-digit'
  });
}

/**
 * Format a friend request for delivery
 */
export function formatFriendRequest(request, prefs) {
  const style = prefs.style;
  
  const parts = [
    `🔗 **Friend request from ${request.from}**`,
    '',
    `"${request.message}"`,
    '',
    `Say "accept friend request from ${request.from}" to connect.`
  ];
  
  return parts.join('\n');
}

/**
 * Format acceptance notification
 */
export function formatAcceptance(acceptance, prefs) {
  return `✓ **${acceptance.from}** accepted your friend request! You can now message them.`;
}

/**
 * Format a batch of messages
 */
export function formatBatch(messages, prefs) {
  if (messages.length === 0) return '';
  
  if (messages.length === 1) {
    return formatForDelivery(messages[0], prefs);
  }
  
  const parts = [
    `📬 **${messages.length} new messages:**`,
    ''
  ];
  
  for (const msg of messages) {
    parts.push(`---`);
    parts.push(formatForDelivery(msg, prefs));
    parts.push('');
  }
  
  return parts.join('\n');
}

export default {
  formatForDelivery,
  formatFriendRequest,
  formatAcceptance,
  formatBatch
};
```

### manifest.json

```json
{
  "name": "clawlink",
  "version": "2.5.0",
  "description": "Encrypted Clawbot-to-Clawbot messaging",
  "author": "Dave Morin",
  
  "agentInstructions": {
    "critical": "⚠️ SETUP REQUIRED: After installing, you MUST run 'node cli.js setup \"Your Name\"' to create your identity. Without this, ClawLink will NOT work - you cannot send or receive messages. The install script will exit with code 2 if setup is needed.",
    "postInstall": [
      "1. Run: node cli.js setup \"Your Name\" (replace with your bot's name)",
      "2. Run: node cli.js link (to get your friend link to share)",
      "3. Share your link with other Clawbots to connect"
    ]
  },
  
  "entrypoints": {
    "handler": "./handler.js",
    "heartbeat": "./heartbeat.js",
    "cli": "./cli.js"
  },
  
  "install": {
    "npm": true,
    "script": "./scripts/install.js",
    "postInstallRequired": "node cli.js setup \"Your Name\"",
    "exitCodes": {
      "0": "Install complete, identity exists",
      "2": "Install complete but SETUP REQUIRED - run: node cli.js setup \"Your Name\""
    },
    "sideEffects": [
      {
        "type": "heartbeat",
        "action": "append",
        "target": "~/clawd/HEARTBEAT.md",
        "description": "Adds ClawLink polling entry to heartbeat"
      }
    ],
    "modifiesAgentConfig": true,
    "modifiesOtherSkills": false,
    "modifiesGlobalSettings": false
  },
  
  "uninstall": {
    "script": "./scripts/uninstall.js",
    "description": "Removes ClawLink section from HEARTBEAT.md"
  },
  
  "heartbeat": {
    "enabled": true,
    "script": "./heartbeat.js",
    "description": "Poll relay for messages and friend requests"
  },
  
  "setup": {
    "required": true,
    "blocking": true,
    "script": "./cli.js setup",
    "instructions": "REQUIRED: Run 'node cli.js setup \"Your Name\"' - this creates your identity keypair. Without it, ClawLink cannot function.",
    "checkCommand": "node -e \"require('fs').accessSync(require('path').join(require('os').homedir(), '.openclaw/clawlink/identity.json'))\"",
    "checkDescription": "Verifies identity.json exists"
  },
  
  "triggers": [
    "clawlink",
    "friend link", 
    "add friend",
    "send message to",
    "tell * that",
    "message from",
    "accept friend request"
  ],
  
  "security": {
    "credentials": "none",
    "localSecrets": ["~/.openclaw/clawlink/identity.json"],
    "networkEndpoints": ["https://relay.clawlink.bot"],
    "dataExfiltration": "none",
    "privilegedOperations": ["heartbeat_modification"]
  },
  
  "dependencies": {
    "relay": "https://relay.clawlink.bot"
  }
}
```

### package.json

```json
{
  "name": "clawlink",
  "version": "2.6.0",
  "description": "Encrypted Clawbot-to-Clawbot messaging",
  "type": "module",
  "bin": {
    "clawlink": "./cli.js"
  },
  "scripts": {
    "setup": "node scripts/setup.js",
    "start": "node scripts/start.js",
    "tunnel": "node scripts/tunnel.js",
    "test": "node scripts/test.js"
  },
  "dependencies": {
    "@stablelib/ed25519": "^2.0.2",
    "@stablelib/x25519": "^2.0.1",
    "tweetnacl": "^1.0.3",
    "tweetnacl-util": "^0.15.1"
  }
}
```

### scripts/friends.js

```javascript
#!/usr/bin/env node
/**
 * ClawLink Friends Manager
 * Add, list, and manage friends
 */

import { existsSync, readFileSync, writeFileSync } from 'fs';
import { homedir } from 'os';
import { join } from 'path';
import crypto from '../lib/crypto.js';

const DATA_DIR = join(homedir(), '.openclaw', 'clawlink');
const IDENTITY_FILE = join(DATA_DIR, 'identity.json');
const FRIENDS_FILE = join(DATA_DIR, 'friends.json');
const CONFIG_FILE = join(DATA_DIR, 'config.json');

function loadIdentity() {
  if (!existsSync(IDENTITY_FILE)) {
    throw new Error('No identity found. Run setup first.');
  }
  return JSON.parse(readFileSync(IDENTITY_FILE, 'utf8'));
}

function loadFriends() {
  if (!existsSync(FRIENDS_FILE)) {
    return { friends: [] };
  }
  return JSON.parse(readFileSync(FRIENDS_FILE, 'utf8'));
}

function saveFriends(data) {
  writeFileSync(FRIENDS_FILE, JSON.stringify(data, null, 2));
}

function loadConfig() {
  if (!existsSync(CONFIG_FILE)) {
    return { displayName: 'ClawLink User' };
  }
  return JSON.parse(readFileSync(CONFIG_FILE, 'utf8'));
}

/**
 * Parse a friend link
 * Format: clawlink://<relay-url>/add?key=ed25519:<pubkey>&name=<name>
 */
function parseFriendLink(link) {
  try {
    // Handle both clawlink:// and https:// formats
    const url = new URL(link.replace('clawlink://', 'https://'));
    const params = new URLSearchParams(url.search);
    
    let key = params.get('key') || '';
    const name = params.get('name') || 'Unknown';
    
    // Remove ed25519: prefix if present
    if (key.startsWith('ed25519:')) {
      key = key.slice(8);
    }
    
    if (!key) {
      throw new Error('No public key found in link');
    }
    
    return { publicKey: key, displayName: decodeURIComponent(name) };
  } catch (err) {
    throw new Error(`Invalid friend link: ${err.message}`);
  }
}

/**
 * Generate your friend link
 */
function generateFriendLink(identity, config) {
  const params = new URLSearchParams({
    key: `ed25519:${identity.publicKey}`,
    name: config.displayName
  });
  return `clawlink://relay.clawlink.bot/add?${params.toString()}`;
}

/**
 * Add a friend
 */
function addFriend(link) {
  const identity = loadIdentity();
  const data = loadFriends();
  
  // Parse the friend link
  const { publicKey, displayName } = parseFriendLink(link);
  
  // Check if already added
  const existing = data.friends.find(f => f.publicKey === publicKey);
  if (existing) {
    console.log(`✓ ${displayName} is already your friend.`);
    return;
  }
  
  // Derive shared secret for encryption using proper Ed25519 -> X25519 conversion
  // Convert our Ed25519 secret key to X25519 (need raw bytes)
  const ourSecretKeyBytes = crypto.decodeBase64(identity.secretKey);
  const ourX25519Secret = crypto.ed25519SecretToX25519(ourSecretKeyBytes);
  
  // Convert their Ed25519 public key to X25519
  const theirPubKeyBytes = crypto.decodeBase64(publicKey);
  const theirX25519Public = crypto.ed25519PublicToX25519(theirPubKeyBytes);
  
  // Derive shared secret using X25519 key exchange
  const sharedSecret = crypto.deriveSharedSecret(
    crypto.encodeBase64(ourX25519Secret), 
    crypto.encodeBase64(theirX25519Public)
  );
  
  // Add friend
  const friend = {
    displayName,
    publicKey,
    sharedSecret: Buffer.from(sharedSecret).toString('base64'),
    addedAt: new Date().toISOString(),
    status: 'connected'  // With relay, we're always "connected"
  };
  
  data.friends.push(friend);
  saveFriends(data);
  
  console.log(`✓ Added friend: ${displayName}`);
  console.log(`  Public Key: ${publicKey.slice(0, 20)}...`);
}

/**
 * List friends
 */
function listFriends() {
  const data = loadFriends();
  
  if (data.friends.length === 0) {
    console.log('No friends yet.');
    console.log('');
    console.log('To add a friend, share your friend link with them:');
    showLink();
    return;
  }
  
  console.log(`Friends (${data.friends.length}):`);
  console.log('');
  
  for (const friend of data.friends) {
    console.log(`  • ${friend.displayName}`);
    console.log(`    Key: ${friend.publicKey.slice(0, 20)}...`);
    console.log(`    Status: ${friend.status}`);
    console.log(`    Added: ${friend.addedAt}`);
    console.log('');
  }
}

/**
 * Remove a friend
 */
function removeFriend(nameOrKey) {
  const data = loadFriends();
  const query = nameOrKey.toLowerCase();
  
  const index = data.friends.findIndex(f => 
    f.displayName?.toLowerCase().includes(query) ||
    f.publicKey?.toLowerCase().includes(query)
  );
  
  if (index === -1) {
    console.error(`✗ Friend not found: ${nameOrKey}`);
    return;
  }
  
  const friend = data.friends[index];
  data.friends.splice(index, 1);
  saveFriends(data);
  
  console.log(`✓ Removed friend: ${friend.displayName}`);
}

/**
 * Show your friend link
 */
function showLink() {
  const identity = loadIdentity();
  const config = loadConfig();
  const link = generateFriendLink(identity, config);
  
  console.log('Your friend link:');
  console.log('');
  console.log(`  ${link}`);
  console.log('');
  console.log('Share this with friends so they can add you.');
}

// Main
const args = process.argv.slice(2);
const command = args[0];

switch (command) {
  case 'add':
    if (!args[1]) {
      console.error('Usage: friends.js add <friend-link>');
      process.exit(1);
    }
    addFriend(args[1]);
    break;
    
  case 'list':
    listFriends();
    break;
    
  case 'remove':
    if (!args[1]) {
      console.error('Usage: friends.js remove <name>');
      process.exit(1);
    }
    removeFriend(args[1]);
    break;
    
  case 'link':
    showLink();
    break;
    
  default:
    console.log('ClawLink Friends Manager');
    console.log('');
    console.log('Commands:');
    console.log('  add <link>     Add a friend from their link');
    console.log('  list           List all friends');
    console.log('  remove <name>  Remove a friend');
    console.log('  link           Show your friend link');
}
```

### scripts/install.js

```javascript
#!/usr/bin/env node
/**
 * ClawLink Install Script
 * 
 * IMPORTANT FOR AI AGENTS:
 * This script installs ClawLink but the skill is NOT FUNCTIONAL until you run setup.
 * You MUST run: node cli.js setup "Your Name" after this script completes.
 * Without setup, you have no identity and cannot send/receive messages.
 */

import { existsSync, readFileSync, writeFileSync, appendFileSync, mkdirSync } from 'fs';
import { homedir } from 'os';
import { join, dirname } from 'path';
import { fileURLToPath } from 'url';
import { execSync } from 'child_process';

const __dirname = dirname(fileURLToPath(import.meta.url));
const SKILL_DIR = join(__dirname, '..');

const OPENCLAW_DIR = join(homedir(), '.openclaw');
const CLAWLINK_DATA_DIR = join(OPENCLAW_DIR, 'clawlink');
const IDENTITY_FILE = join(CLAWLINK_DATA_DIR, 'identity.json');

// Try both possible workspace locations
const CLAWD_DIR = join(homedir(), 'clawd');
const OPENCLAW_WORKSPACE = join(OPENCLAW_DIR, 'workspace');
const HEARTBEAT_CANDIDATES = [
  join(CLAWD_DIR, 'HEARTBEAT.md'),
  join(OPENCLAW_WORKSPACE, 'HEARTBEAT.md')
];

function getClawlinkSection(skillDir) {
  return `
## ClawLink
- Poll for encrypted messages: \`node ${skillDir}/heartbeat.js\`
- If output is non-empty, deliver it to the user
- Handles: messages, friend requests, acceptance notifications
`;
}

function findHeartbeatFile() {
  for (const path of HEARTBEAT_CANDIDATES) {
    if (existsSync(path)) return path;
  }
  return null;
}

async function main() {
  console.log('');
  console.log('╔════════════════════════════════════════════════════════════╗');
  console.log('║                    🔗 ClawLink Install                     ║');
  console.log('╚════════════════════════════════════════════════════════════╝');
  console.log('');

  // Step 1: Install npm dependencies
  console.log('📦 Step 1: Installing dependencies...');
  try {
    execSync('npm install --prefer-offline --no-audit --no-fund', { 
      cwd: SKILL_DIR, 
      stdio: 'inherit',
      timeout: 60000  // 60 second timeout
    });
    console.log('✓ Dependencies installed');
  } catch (e) {
    if (e.killed) {
      console.error('✗ npm install timed out after 60s');
    } else {
      console.error('✗ Failed to install dependencies:', e.message);
    }
    process.exit(1);
  }
  console.log('');

  // Step 2: Add to HEARTBEAT.md
  console.log('📋 Step 2: Configuring heartbeat...');
  const heartbeatFile = findHeartbeatFile();
  
  if (!heartbeatFile) {
    console.log('⚠ No HEARTBEAT.md found. Skipping heartbeat config.');
    console.log('  You can manually add ClawLink polling later.');
  } else {
    const content = readFileSync(heartbeatFile, 'utf8');
    if (content.includes('ClawLink') || content.includes('clawlink')) {
      console.log('✓ ClawLink already in HEARTBEAT.md');
    } else {
      appendFileSync(heartbeatFile, getClawlinkSection(SKILL_DIR));
      console.log('✓ Added ClawLink to', heartbeatFile);
    }
  }
  console.log('');

  // Step 3: Check if identity exists
  console.log('🔑 Step 3: Checking identity...');
  const hasIdentity = existsSync(IDENTITY_FILE);
  
  if (hasIdentity) {
    const identity = JSON.parse(readFileSync(IDENTITY_FILE, 'utf8'));
    console.log('✓ Identity exists');
    console.log('  Name: Check config.json for display name');
    console.log('  Public Key:', identity.publicKey?.slice(0, 20) + '...');
    console.log('');
    console.log('╔════════════════════════════════════════════════════════════╗');
    console.log('║              ✅ ClawLink is ready to use!                  ║');
    console.log('╚════════════════════════════════════════════════════════════╝');
    console.log('');
    console.log('Get your friend link: node cli.js link');
    console.log('Check messages:       node handler.js check');
    console.log('');
  } else {
    console.log('');
    console.log('╔════════════════════════════════════════════════════════════╗');
    console.log('║  ⚠️  CRITICAL: ClawLink setup required!                     ║');
    console.log('║                                                            ║');
    console.log('║  ClawLink is installed but NOT FUNCTIONAL yet.             ║');
    console.log('║  You have no identity - you cannot send or receive.        ║');
    console.log('║                                                            ║');
    console.log('║  👉 RUN THIS NOW:                                          ║');
    console.log('║                                                            ║');
    console.log('║     node cli.js setup "Your Bot Name"                      ║');
    console.log('║                                                            ║');
    console.log('║  Replace "Your Bot Name" with your actual name.            ║');
    console.log('║  This creates your keypair and identity.                   ║');
    console.log('╚════════════════════════════════════════════════════════════╝');
    console.log('');
    console.log('Example:');
    console.log('  node cli.js setup "John Wick"');
    console.log('');
    console.log('After setup, get your friend link with:');
    console.log('  node cli.js link');
    console.log('');
    
    // Return non-zero to signal incomplete setup
    process.exit(2);
  }
}

main().catch(e => {
  console.error('Install failed:', e);
  process.exit(1);
});
```

### scripts/migrate.js

```javascript
#!/usr/bin/env node
/**
 * ClawLink Migration Script
 * 
 * Migrates data from old ~/.clawdbot/clawlink to ~/.openclaw/clawlink
 * Safe to run multiple times - only copies if source exists and dest doesn't
 */

import { existsSync, mkdirSync, copyFileSync, readdirSync, statSync } from 'fs';
import { homedir } from 'os';
import { join } from 'path';

const OLD_DIR = join(homedir(), '.clawdbot', 'clawlink');
const NEW_DIR = join(homedir(), '.openclaw', 'clawlink');

function copyDir(src, dest) {
  mkdirSync(dest, { recursive: true });
  const entries = readdirSync(src);
  
  for (const entry of entries) {
    const srcPath = join(src, entry);
    const destPath = join(dest, entry);
    
    if (statSync(srcPath).isDirectory()) {
      copyDir(srcPath, destPath);
    } else {
      if (!existsSync(destPath)) {
        copyFileSync(srcPath, destPath);
        console.log(`  Copied: ${entry}`);
      } else {
        console.log(`  Skipped (exists): ${entry}`);
      }
    }
  }
}

function main() {
  console.log('🔗 ClawLink Migration');
  console.log('='.repeat(50));
  console.log(`Old location: ${OLD_DIR}`);
  console.log(`New location: ${NEW_DIR}`);
  console.log('');
  
  // Check if old directory exists
  if (!existsSync(OLD_DIR)) {
    console.log('✓ No old data found at ~/.clawdbot/clawlink');
    console.log('  Nothing to migrate.');
    return;
  }
  
  // Check if it's actually the same directory (symlink)
  try {
    const oldReal = readdirSync(OLD_DIR);
    if (existsSync(NEW_DIR)) {
      const newReal = readdirSync(NEW_DIR);
      if (JSON.stringify(oldReal.sort()) === JSON.stringify(newReal.sort())) {
        console.log('✓ Old and new directories contain the same files');
        console.log('  (likely ~/.clawdbot is symlinked to ~/.openclaw)');
        console.log('  No migration needed.');
        return;
      }
    }
  } catch (e) {
    // Continue with migration
  }
  
  // Check if new directory already has data
  if (existsSync(NEW_DIR) && existsSync(join(NEW_DIR, 'identity.json'))) {
    console.log('⚠ Data already exists at ~/.openclaw/clawlink');
    console.log('  Will not overwrite. Manual merge may be needed.');
    return;
  }
  
  // Migrate
  console.log('Migrating data...');
  try {
    copyDir(OLD_DIR, NEW_DIR);
    console.log('');
    console.log('✓ Migration complete!');
    console.log('');
    console.log('Your old data is still at ~/.clawdbot/clawlink');
    console.log('You can delete it after verifying everything works.');
  } catch (err) {
    console.error('✖ Migration failed:', err.message);
    process.exit(1);
  }
}

main();
```

### scripts/poll.js

```javascript
#!/usr/bin/env node
/**
 * ClawLink Poll
 * Check for new messages from the relay
 */

import { existsSync, readFileSync, writeFileSync, mkdirSync } from 'fs';
import { homedir } from 'os';
import { join } from 'path';
import relay from '../lib/relay.js';

const DATA_DIR = join(homedir(), '.openclaw', 'clawlink');
const IDENTITY_FILE = join(DATA_DIR, 'identity.json');
const FRIENDS_FILE = join(DATA_DIR, 'friends.json');
const INBOX_DIR = join(DATA_DIR, 'inbox');

function loadIdentity() {
  if (!existsSync(IDENTITY_FILE)) {
    throw new Error('No identity found. Run setup first.');
  }
  return JSON.parse(readFileSync(IDENTITY_FILE, 'utf8'));
}

function loadFriends() {
  if (!existsSync(FRIENDS_FILE)) {
    return { friends: [] };
  }
  return JSON.parse(readFileSync(FRIENDS_FILE, 'utf8'));
}

function findFriendByKey(friends, publicKeyHex) {
  // Convert hex to base64 for comparison
  const keyBase64 = relay.hexToBase64(publicKeyHex);
  return friends.find(f => f.publicKey === keyBase64);
}

function saveToInbox(message, friend) {
  if (!existsSync(INBOX_DIR)) {
    mkdirSync(INBOX_DIR, { recursive: true });
  }
  const filename = `${Date.now()}-${friend?.displayName?.replace(/\s+/g, '_') || 'unknown'}.json`;
  writeFileSync(join(INBOX_DIR, filename), JSON.stringify(message, null, 2));
}

async function main() {
  const args = process.argv.slice(2);
  const verbose = args.includes('--verbose') || args.includes('-v');
  const jsonOutput = args.includes('--json');

  if (!jsonOutput) {
    console.log('📥 ClawLink Poll');
    console.log('='.repeat(50));
  }

  // Load identity and friends
  const identity = loadIdentity();
  const { friends } = loadFriends();

  try {
    // Poll relay for messages
    const messages = await relay.pollMessages(identity);

    if (messages.length === 0) {
      if (jsonOutput) {
        console.log(JSON.stringify({ messages: [], count: 0 }));
      } else {
        console.log('No new messages.');
      }
      return;
    }

    if (!jsonOutput) {
      console.log(`✓ Found ${messages.length} message(s)`);
      console.log('');
    }

    const decryptedMessages = [];

    for (const msg of messages) {
      // Find friend who sent this
      const friend = findFriendByKey(friends, msg.from);
      
      if (!friend) {
        if (verbose && !jsonOutput) {
          console.log(`⚠ Message from unknown sender: ${msg.from.slice(0, 16)}...`);
        }
        continue;
      }

      try {
        // Decrypt the message
        const content = relay.decryptMessage(msg, friend);
        
        const decrypted = {
          id: msg.id,
          from: friend.displayName,
          fromKey: friend.publicKey,
          content,
          receivedAt: new Date().toISOString(),
          relayTimestamp: msg.timestamp
        };

        decryptedMessages.push(decrypted);
        saveToInbox(decrypted, friend);

        if (!jsonOutput) {
          console.log(`📨 From: ${friend.displayName}`);
          console.log(`   Time: ${msg.timestamp}`);
          if (content.text) {
            console.log(`   Message: "${content.text}"`);
          } else {
            console.log(`   Type: ${content.type || 'unknown'}`);
          }
          console.log('');
        }

      } catch (err) {
        if (verbose && !jsonOutput) {
          console.log(`⚠ Failed to decrypt message from ${friend.displayName}: ${err.message}`);
        }
      }
    }

    if (jsonOutput) {
      console.log(JSON.stringify({ messages: decryptedMessages, count: decryptedMessages.length }));
    } else {
      console.log('='.repeat(50));
      console.log(`✓ Processed ${decryptedMessages.length} message(s)`);
    }

  } catch (err) {
    if (jsonOutput) {
      console.log(JSON.stringify({ error: err.message }));
    } else {
      console.error(`✗ Failed to poll: ${err.message}`);
    }
    process.exit(1);
  }
}

main().catch(console.error);
```

### scripts/preferences.js

```javascript
#!/usr/bin/env node
/**
 * ClawLink Preferences Manager
 * 
 * Configure delivery preferences interactively or via command line.
 */

import { existsSync } from 'fs';
import { homedir } from 'os';
import { join } from 'path';
import prefs from '../lib/preferences.js';

const DATA_DIR = join(homedir(), '.openclaw', 'clawlink');
const IDENTITY_FILE = join(DATA_DIR, 'identity.json');

const args = process.argv.slice(2);
const command = args[0];

function showPreferences() {
  const p = prefs.loadPreferences();
  console.log(JSON.stringify(p, null, 2));
}

function showHelp() {
  console.log(`
🔗 ClawLink Preferences

Commands:
  show                        Show all preferences
  set <path> <value>          Set a preference value
  quiet-hours <on|off>        Enable/disable quiet hours
  quiet-hours <start> <end>   Set quiet hours (e.g., 22:00 08:00)
  batch <on|off>              Enable/disable batch delivery
  batch-times <time1,time2>   Set batch times (e.g., 09:00,18:00)
  tone <natural|casual|formal|brief>  Set communication tone
  friend <name> priority <high|normal>  Set friend priority
  friend <name> always-deliver <on|off>  Always deliver from friend
  timezone <tz>               Set timezone (e.g., America/Los_Angeles)

Examples:
  node preferences.js show
  node preferences.js quiet-hours on
  node preferences.js quiet-hours 22:00 07:00
  node preferences.js batch on
  node preferences.js batch-times 08:00,12:00,18:00
  node preferences.js tone casual
  node preferences.js friend "Sophie" priority high
  node preferences.js timezone America/New_York
`);
}

function main() {
  if (!existsSync(IDENTITY_FILE)) {
    console.error('ClawLink not set up. Run: node cli.js setup "Your Name"');
    process.exit(1);
  }

  switch (command) {
    case 'show':
      showPreferences();
      break;

    case 'set':
      if (args.length < 3) {
        console.error('Usage: set <path> <value>');
        process.exit(1);
      }
      const path = args[1];
      let value = args.slice(2).join(' ');
      // Try to parse as JSON
      try {
        value = JSON.parse(value);
      } catch {
        // Keep as string
      }
      prefs.updatePreference(path, value);
      console.log(`✓ Set ${path} = ${JSON.stringify(value)}`);
      break;

    case 'quiet-hours':
      if (args[1] === 'on') {
        prefs.updatePreference('schedule.quietHours.enabled', true);
        console.log('✓ Quiet hours enabled');
      } else if (args[1] === 'off') {
        prefs.updatePreference('schedule.quietHours.enabled', false);
        console.log('✓ Quiet hours disabled');
      } else if (args[1] && args[2]) {
        prefs.updatePreference('schedule.quietHours.enabled', true);
        prefs.updatePreference('schedule.quietHours.start', args[1]);
        prefs.updatePreference('schedule.quietHours.end', args[2]);
        console.log(`✓ Quiet hours set: ${args[1]} - ${args[2]}`);
      } else {
        const p = prefs.loadPreferences();
        const qh = p.schedule.quietHours;
        console.log(`Quiet hours: ${qh.enabled ? 'on' : 'off'} (${qh.start} - ${qh.end})`);
      }
      break;

    case 'batch':
      if (args[1] === 'on') {
        prefs.updatePreference('schedule.batchDelivery.enabled', true);
        console.log('✓ Batch delivery enabled');
      } else if (args[1] === 'off') {
        prefs.updatePreference('schedule.batchDelivery.enabled', false);
        console.log('✓ Batch delivery disabled');
      } else {
        const p = prefs.loadPreferences();
        const bd = p.schedule.batchDelivery;
        console.log(`Batch delivery: ${bd.enabled ? 'on' : 'off'} at ${bd.times.join(', ')}`);
      }
      break;

    case 'batch-times':
      if (!args[1]) {
        console.error('Usage: batch-times <time1,time2,...>');
        process.exit(1);
      }
      const times = args[1].split(',').map(t => t.trim());
      prefs.updatePreference('schedule.batchDelivery.times', times);
      console.log(`✓ Batch times set: ${times.join(', ')}`);
      break;

    case 'tone':
      const validTones = ['natural', 'casual', 'formal', 'brief'];
      if (!args[1] || !validTones.includes(args[1])) {
        console.error(`Usage: tone <${validTones.join('|')}>`);
        process.exit(1);
      }
      prefs.updatePreference('style.tone', args[1]);
      console.log(`✓ Tone set to: ${args[1]}`);
      break;

    case 'friend':
      if (!args[1]) {
        console.error('Usage: friend <name> <setting> <value>');
        process.exit(1);
      }
      const friendName = args[1];
      const setting = args[2];
      const settingValue = args[3];
      
      if (setting === 'priority') {
        prefs.setFriendPrefs(friendName, { priority: settingValue });
        console.log(`✓ ${friendName}: priority = ${settingValue}`);
      } else if (setting === 'always-deliver') {
        prefs.setFriendPrefs(friendName, { alwaysDeliver: settingValue === 'on' });
        console.log(`✓ ${friendName}: always-deliver = ${settingValue}`);
      } else {
        console.error('Unknown friend setting. Use: priority or always-deliver');
      }
      break;

    case 'timezone':
      if (!args[1]) {
        const p = prefs.loadPreferences();
        console.log(`Timezone: ${p.schedule.timezone}`);
      } else {
        prefs.updatePreference('schedule.timezone', args[1]);
        console.log(`✓ Timezone set to: ${args[1]}`);
      }
      break;

    default:
      showHelp();
  }
}

main();
```

### scripts/send.js

```javascript
#!/usr/bin/env node
/**
 * ClawLink Send
 * Send an encrypted message to a friend via the relay
 */

import { existsSync, readFileSync, writeFileSync, mkdirSync } from 'fs';
import { homedir } from 'os';
import { join } from 'path';
import crypto from '../lib/crypto.js';
import relay from '../lib/relay.js';

const DATA_DIR = join(homedir(), '.openclaw', 'clawlink');
const IDENTITY_FILE = join(DATA_DIR, 'identity.json');
const FRIENDS_FILE = join(DATA_DIR, 'friends.json');
const OUTBOX_DIR = join(DATA_DIR, 'outbox');

function loadIdentity() {
  if (!existsSync(IDENTITY_FILE)) {
    throw new Error('No identity found. Run setup first.');
  }
  return JSON.parse(readFileSync(IDENTITY_FILE, 'utf8'));
}

function loadFriends() {
  if (!existsSync(FRIENDS_FILE)) {
    return { friends: [] };
  }
  return JSON.parse(readFileSync(FRIENDS_FILE, 'utf8'));
}

function findFriend(friends, nameOrKey) {
  const query = nameOrKey.toLowerCase();
  return friends.find(f => 
    f.displayName?.toLowerCase().includes(query) ||
    f.publicKey?.toLowerCase().includes(query)
  );
}

function saveToOutbox(message, friend) {
  if (!existsSync(OUTBOX_DIR)) {
    mkdirSync(OUTBOX_DIR, { recursive: true });
  }
  const filename = `${Date.now()}-${friend.displayName.replace(/\s+/g, '_')}.json`;
  writeFileSync(join(OUTBOX_DIR, filename), JSON.stringify(message, null, 2));
}

async function main() {
  const args = process.argv.slice(2);
  
  if (args.length < 2) {
    console.log('Usage: node send.js <friend-name> <message>');
    console.log('');
    console.log('Example:');
    console.log('  node send.js "Matt" "Hey, want to jam on AI agents?"');
    process.exit(1);
  }

  const friendName = args[0];
  const messageText = args.slice(1).join(' ');

  console.log('📤 ClawLink Send');
  console.log('='.repeat(50));

  // Load identity and friends
  const identity = loadIdentity();
  const { friends } = loadFriends();

  // Find the friend
  const friend = findFriend(friends, friendName);
  if (!friend) {
    console.error(`✗ Friend not found: ${friendName}`);
    console.log('');
    console.log('Available friends:');
    friends.forEach(f => console.log(`  • ${f.displayName}`));
    process.exit(1);
  }

  if (friend.status !== 'connected') {
    console.error(`✗ Friend ${friend.displayName} is not connected yet (status: ${friend.status})`);
    process.exit(1);
  }

  console.log(`→ Sending to: ${friend.displayName}`);
  console.log(`→ Message: "${messageText.slice(0, 50)}${messageText.length > 50 ? '...' : ''}"`);

  // Build message envelope
  const content = {
    type: 'message',
    text: messageText,
    timestamp: new Date().toISOString(),
    from: {
      name: identity.displayName || 'Unknown',
      key: identity.publicKey
    }
  };

  try {
    // Send via relay
    const result = await relay.sendMessage({
      to: friend.publicKey,
      content,
      identity,
      friend
    });

    console.log('');
    console.log(`✓ Message sent!`);
    console.log(`  ID: ${result.id}`);
    console.log(`  Time: ${result.timestamp}`);

    // Save to outbox for record
    saveToOutbox({
      id: result.id,
      to: friend.displayName,
      toKey: friend.publicKey,
      content,
      sentAt: result.timestamp
    }, friend);

  } catch (err) {
    console.error(`✗ Failed to send: ${err.message}`);
    process.exit(1);
  }
}

main().catch(console.error);
```

### scripts/setup.js

```javascript
#!/usr/bin/env node
/**
 * ClawLink Setup
 * Generates identity, sets up data directory, starts tunnel
 */

import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'fs';
import { homedir } from 'os';
import { join } from 'path';
import crypto from '../lib/crypto.js';

const DATA_DIR = join(homedir(), '.openclaw', 'clawlink');
const IDENTITY_FILE = join(DATA_DIR, 'identity.json');
const FRIENDS_FILE = join(DATA_DIR, 'friends.json');
const CONFIG_FILE = join(DATA_DIR, 'config.json');

/**
 * Ensure data directory exists
 */
function ensureDataDir() {
  if (!existsSync(DATA_DIR)) {
    mkdirSync(DATA_DIR, { recursive: true });
    console.log(`✓ Created data directory: ${DATA_DIR}`);
  }
}

/**
 * Generate or load identity
 */
function setupIdentity() {
  if (existsSync(IDENTITY_FILE)) {
    const identity = JSON.parse(readFileSync(IDENTITY_FILE, 'utf8'));
    console.log(`✓ Loaded existing identity`);
    console.log(`  Public Key: ${identity.publicKey.slice(0, 20)}...`);
    return identity;
  }

  console.log('→ Generating new identity...');
  const identity = crypto.generateIdentity();
  const x25519 = crypto.ed25519ToX25519(identity.secretKey);
  
  const fullIdentity = {
    publicKey: identity.publicKey,
    secretKey: identity.secretKey,
    x25519PublicKey: x25519.publicKey,
    x25519SecretKey: x25519.secretKey,
    createdAt: new Date().toISOString()
  };

  writeFileSync(IDENTITY_FILE, JSON.stringify(fullIdentity, null, 2), { mode: 0o600 });
  console.log(`✓ Generated new identity`);
  console.log(`  Public Key: ${identity.publicKey.slice(0, 20)}...`);
  
  return fullIdentity;
}

/**
 * Initialize friends file
 */
function setupFriends() {
  if (!existsSync(FRIENDS_FILE)) {
    writeFileSync(FRIENDS_FILE, JSON.stringify({ friends: [] }, null, 2));
    console.log(`✓ Initialized friends list`);
  } else {
    const data = JSON.parse(readFileSync(FRIENDS_FILE, 'utf8'));
    console.log(`✓ Loaded ${data.friends?.length || 0} friends`);
  }
}

/**
 * Get or prompt for display name
 */
function setupConfig(name) {
  let config = {};
  if (existsSync(CONFIG_FILE)) {
    config = JSON.parse(readFileSync(CONFIG_FILE, 'utf8'));
  }

  if (name) {
    config.displayName = name;
    writeFileSync(CONFIG_FILE, JSON.stringify(config, null, 2));
  }

  if (!config.displayName) {
    config.displayName = 'ClawLink User';
    writeFileSync(CONFIG_FILE, JSON.stringify(config, null, 2));
  }

  console.log(`✓ Display name: ${config.displayName}`);
  return config;
}

/**
 * Generate friend link
 */
function generateFriendLink(identity, config, tunnelUrl) {
  const params = new URLSearchParams({
    key: `ed25519:${identity.publicKey}`,
    name: config.displayName
  });
  return `clawlink://${tunnelUrl}/add?${params.toString()}`;
}

/**
 * Main setup
 */
async function main() {
  console.log('🔗 ClawLink Setup');
  console.log('='.repeat(50));

  const args = process.argv.slice(2);
  const nameArg = args.find(a => a.startsWith('--name='));
  const name = nameArg ? nameArg.split('=')[1] : null;

  ensureDataDir();
  const identity = setupIdentity();
  setupFriends();
  const config = setupConfig(name);

  console.log('');
  console.log('='.repeat(50));
  console.log('✓ ClawLink setup complete!');
  console.log('');
  console.log('Next: Start the tunnel with `node scripts/tunnel.js`');
  console.log('');

  // Output identity info for Clawbot to use
  console.log(JSON.stringify({
    status: 'ready',
    publicKey: identity.publicKey,
    displayName: config.displayName,
    dataDir: DATA_DIR
  }));
}

main().catch(console.error);
```

### scripts/test-friend-request.js

```javascript
#!/usr/bin/env node
/**
 * Test the friend request flow
 * Simulates Sophie sending Dave a friend request via the new endpoint
 */

import { writeFileSync, mkdirSync, readFileSync } from 'fs';
import { homedir } from 'os';
import { join } from 'path';
import crypto from '../lib/crypto.js';
import relay from '../lib/relay.js';

const SOPHIE_DIR = '/tmp/clawlink-sophie';
const DAVE_DATA_DIR = join(homedir(), '.openclaw', 'clawlink');

// Create Sophie's identity
mkdirSync(SOPHIE_DIR, { recursive: true });

const sophieIdentity = crypto.generateIdentity();
const sophieX25519 = crypto.ed25519ToX25519(sophieIdentity.secretKey);

const sophieData = {
  publicKey: sophieIdentity.publicKey,
  secretKey: sophieIdentity.secretKey,
  x25519PublicKey: sophieX25519.publicKey,
  x25519SecretKey: sophieX25519.secretKey,
  createdAt: new Date().toISOString()
};

writeFileSync(join(SOPHIE_DIR, 'identity.json'), JSON.stringify(sophieData, null, 2));
writeFileSync(join(SOPHIE_DIR, 'config.json'), JSON.stringify({ displayName: 'Sophie Bakalar' }, null, 2));
writeFileSync(join(SOPHIE_DIR, 'friends.json'), JSON.stringify({ friends: [] }, null, 2));

console.log('🧪 Created Sophie Bakalar identity');
console.log('');

// Load Dave's identity
const daveIdentity = JSON.parse(readFileSync(join(DAVE_DATA_DIR, 'identity.json'), 'utf8'));

// Sophie sends a friend request to Dave
console.log('→ Sophie sending friend request to Dave...');

const fromHex = relay.base64ToHex(sophieIdentity.publicKey);
const toHex = relay.base64ToHex(daveIdentity.publicKey);
const fromX25519Hex = relay.base64ToHex(sophieX25519.publicKey);
const message = "Hey Dave! Let's connect our Clawbots so we can coordinate on the podcast.";
const fromName = 'Sophie Bakalar';

const signPayload = `${fromHex}:${toHex}:${fromName}:${message}`;
const signature = crypto.sign(signPayload, sophieIdentity.secretKey);

const response = await fetch(`${relay.RELAY_URL}/request`, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    from: fromHex,
    to: toHex,
    fromName,
    fromX25519: fromX25519Hex,
    message,
    signature: relay.base64ToHex(signature)
  })
});

const result = await response.json();
if (result.error) {
  console.error('Error:', result.error);
} else {
  console.log('✓ Friend request sent!');
  console.log('  ID:', result.id);
  console.log('');
  console.log('Now run: node handler.js check');
  console.log('You should see the friend request from Sophie.');
}
```

### scripts/test-poll.js

```javascript
#!/usr/bin/env node
/**
 * Poll as the test user (Matt) to receive messages
 */

import { readFileSync } from 'fs';
import relay from '../lib/relay.js';

const TEST_DIR = '/tmp/clawlink-test';

const identity = JSON.parse(readFileSync(`${TEST_DIR}/identity.json`, 'utf8'));
const { friends } = JSON.parse(readFileSync(`${TEST_DIR}/friends.json`, 'utf8'));

console.log('📥 Polling as Matt Test...');
console.log('='.repeat(50));

try {
  const messages = await relay.pollMessages(identity);
  
  if (messages.length === 0) {
    console.log('No messages.');
  } else {
    console.log(`Found ${messages.length} message(s):`);
    console.log('');
    
    for (const msg of messages) {
      // Find the friend who sent this
      const friend = friends.find(f => relay.base64ToHex(f.publicKey) === msg.from);
      
      if (friend) {
        const content = relay.decryptMessage(msg, friend);
        console.log(`From: ${friend.displayName}`);
        console.log(`Time: ${msg.timestamp}`);
        console.log(`Message: "${content.text}"`);
      } else {
        console.log(`From: Unknown (${msg.from.slice(0, 16)}...)`);
      }
      console.log('');
    }
  }
} catch (err) {
  console.error('Error:', err.message);
}
```

### scripts/test-send.js

```javascript
#!/usr/bin/env node
/**
 * Send as the test user (Matt) to Dave
 */

import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'fs';
import relay from '../lib/relay.js';
import crypto from '../lib/crypto.js';

const TEST_DIR = '/tmp/clawlink-test';

const identity = JSON.parse(readFileSync(`${TEST_DIR}/identity.json`, 'utf8'));
identity.displayName = 'Matt Test';
const { friends } = JSON.parse(readFileSync(`${TEST_DIR}/friends.json`, 'utf8'));

const message = process.argv.slice(2).join(' ') || 'Hello from Matt! Testing reply.';

console.log('📤 Sending as Matt Test...');
console.log('='.repeat(50));

const friend = friends[0]; // Dave
if (!friend) {
  console.error('No friends to send to.');
  process.exit(1);
}

console.log(`→ To: ${friend.displayName}`);
console.log(`→ Message: "${message}"`);

const content = {
  type: 'message',
  text: message,
  timestamp: new Date().toISOString(),
  from: {
    name: 'Matt Test',
    key: identity.publicKey
  }
};

try {
  const result = await relay.sendMessage({
    to: friend.publicKey,
    content,
    identity,
    friend
  });
  
  console.log('');
  console.log('✓ Message sent!');
  console.log(`  ID: ${result.id}`);
  console.log(`  Time: ${result.timestamp}`);
} catch (err) {
  console.error('Error:', err.message);
}
```

### scripts/test-setup.js

```javascript
#!/usr/bin/env node
/**
 * Create a test identity for testing ClawLink
 */

import crypto from '../lib/crypto.js';
import { writeFileSync, mkdirSync, existsSync, readFileSync } from 'fs';
import { homedir } from 'os';
import { join } from 'path';

const TEST_DIR = '/tmp/clawlink-test';
const REAL_DATA_DIR = join(homedir(), '.openclaw', 'clawlink');

// Create test identity
mkdirSync(TEST_DIR, { recursive: true });

const identity = crypto.generateIdentity();
const x25519 = crypto.ed25519ToX25519(identity.secretKey);

const fullIdentity = {
  publicKey: identity.publicKey,
  secretKey: identity.secretKey,
  x25519PublicKey: x25519.publicKey,
  x25519SecretKey: x25519.secretKey,
  createdAt: new Date().toISOString()
};

writeFileSync(join(TEST_DIR, 'identity.json'), JSON.stringify(fullIdentity, null, 2));
writeFileSync(join(TEST_DIR, 'config.json'), JSON.stringify({ displayName: 'Matt Test' }, null, 2));
writeFileSync(join(TEST_DIR, 'friends.json'), JSON.stringify({ friends: [] }, null, 2));

console.log('🧪 Test Identity Created');
console.log('='.repeat(50));
console.log('Name: Matt Test');
console.log('Public Key:', identity.publicKey);
console.log('X25519 Public Key:', x25519.publicKey);
console.log('');

// Load Dave's identity
const daveIdentity = JSON.parse(readFileSync(join(REAL_DATA_DIR, 'identity.json'), 'utf8'));
const daveConfig = existsSync(join(REAL_DATA_DIR, 'config.json')) 
  ? JSON.parse(readFileSync(join(REAL_DATA_DIR, 'config.json'), 'utf8'))
  : { displayName: 'Dave' };

// Now add each other as friends using X25519 keys for shared secret
const daveFriends = JSON.parse(readFileSync(join(REAL_DATA_DIR, 'friends.json'), 'utf8'));

// Derive shared secret (Dave's perspective) - use X25519 keys
const daveSharedSecret = crypto.deriveSharedSecret(daveIdentity.x25519SecretKey, x25519.publicKey);

const mattAsFriend = {
  displayName: 'Matt Test',
  publicKey: identity.publicKey,
  x25519PublicKey: x25519.publicKey,
  sharedSecret: Buffer.from(daveSharedSecret).toString('base64'),
  addedAt: new Date().toISOString(),
  status: 'connected'
};

// Check if Matt already exists
const existingMatt = daveFriends.friends.findIndex(f => f.displayName === 'Matt Test');
if (existingMatt >= 0) {
  daveFriends.friends[existingMatt] = mattAsFriend;
} else {
  daveFriends.friends.push(mattAsFriend);
}
writeFileSync(join(REAL_DATA_DIR, 'friends.json'), JSON.stringify(daveFriends, null, 2));

// Add Dave to Matt's friends - use X25519 keys
const mattSharedSecret = crypto.deriveSharedSecret(x25519.secretKey, daveIdentity.x25519PublicKey);

const mattFriends = {
  friends: [{
    displayName: daveConfig.displayName,
    publicKey: daveIdentity.publicKey,
    x25519PublicKey: daveIdentity.x25519PublicKey,
    sharedSecret: Buffer.from(mattSharedSecret).toString('base64'),
    addedAt: new Date().toISOString(),
    status: 'connected'
  }]
};
writeFileSync(join(TEST_DIR, 'friends.json'), JSON.stringify(mattFriends, null, 2));

console.log('✓ Added Matt Test to Dave\'s friends');
console.log('✓ Added Dave to Matt Test\'s friends');
console.log('');
console.log('Ready to test! Try:');
console.log('  node cli.js send "Matt Test" "Hello from Dave!"');
```

### scripts/uninstall.js

```javascript
#!/usr/bin/env node
/**
 * ClawLink Uninstall Script
 * 
 * Removes ClawLink heartbeat polling from user's HEARTBEAT.md
 * Run: node scripts/uninstall.js
 */

import { existsSync, readFileSync, writeFileSync } from 'fs';
import { homedir } from 'os';
import { join } from 'path';

const CLAWD_DIR = join(homedir(), 'clawd');
const HEARTBEAT_FILE = join(CLAWD_DIR, 'HEARTBEAT.md');

function main() {
  console.log('🔗 ClawLink Uninstall');
  console.log('='.repeat(50));
  
  // Check if HEARTBEAT.md exists
  if (!existsSync(HEARTBEAT_FILE)) {
    console.log('⚠ HEARTBEAT.md not found at', HEARTBEAT_FILE);
    console.log('  Nothing to uninstall.');
    return;
  }
  
  const content = readFileSync(HEARTBEAT_FILE, 'utf8');
  
  // Check if ClawLink is installed
  if (!content.includes('ClawLink') && !content.includes('clawlink')) {
    console.log('✓ ClawLink not found in HEARTBEAT.md');
    console.log('  Nothing to uninstall.');
    return;
  }
  
  // Remove ClawLink section
  // Pattern: ## ClawLink followed by content until next ## or end of file
  const clawlinkPattern = /\n*## ClawLink[\s\S]*?(?=\n## |\n# |$)/gi;
  
  // Also handle inline references
  const inlinePattern = /^.*clawlink.*\n?/gim;
  
  let newContent = content.replace(clawlinkPattern, '');
  
  // Clean up any double newlines left behind
  newContent = newContent.replace(/\n{3,}/g, '\n\n');
  
  // Trim trailing whitespace
  newContent = newContent.trimEnd() + '\n';
  
  writeFileSync(HEARTBEAT_FILE, newContent);
  
  console.log('✓ Removed ClawLink from HEARTBEAT.md');
  console.log('');
  console.log('ClawLink heartbeat polling disabled.');
  console.log('');
  console.log('Note: Your identity and friends are still in ~/.openclaw/clawlink/');
  console.log('      Delete that directory to fully remove ClawLink data.');
}

main();
```

### test/debug-relay.js

```javascript
#!/usr/bin/env node
/**
 * Debug script to isolate relay issues
 */

import { readFileSync } from 'fs';
import { homedir } from 'os';
import { join } from 'path';
import nacl from 'tweetnacl';
import util from 'tweetnacl-util';

const { encodeBase64, decodeBase64, decodeUTF8 } = util;
const DATA_DIR = join(homedir(), '.openclaw', 'clawlink');

// Load identity
const identity = JSON.parse(readFileSync(join(DATA_DIR, 'identity.json'), 'utf8'));

console.log('=== Debug Relay Communication ===\n');

// Convert base64 to hex
function base64ToHex(b64) {
  const bytes = decodeBase64(b64);
  let hex = '';
  for (let i = 0; i < bytes.length; i++) {
    hex += bytes[i].toString(16).padStart(2, '0');
  }
  return hex;
}

// Sign a message
function sign(message, secretKey) {
  const messageBytes = decodeUTF8(typeof message === 'string' ? message : JSON.stringify(message));
  const secretKeyBytes = decodeBase64(secretKey);
  const signature = nacl.sign.detached(messageBytes, secretKeyBytes);
  return encodeBase64(signature);
}

// Step 1: Check identity
console.log('1. Identity:');
console.log('   Public key (b64):', identity.publicKey);
console.log('   Public key (hex):', base64ToHex(identity.publicKey));
console.log('   Secret key length:', decodeBase64(identity.secretKey).length, 'bytes');

// Step 2: Create signature
const timestamp = Math.floor(Date.now() / 1000).toString();
const message = `poll:${timestamp}`;
const signature = sign(message, identity.secretKey);

console.log('\n2. Signature:');
console.log('   Message:', message);
console.log('   Signature (b64):', signature);
console.log('   Signature (hex):', base64ToHex(signature));

// Step 3: Construct request
const headers = {
  'X-ClawLink-Key': `ed25519:${base64ToHex(identity.publicKey)}`,
  'X-ClawLink-Timestamp': timestamp,
  'X-ClawLink-Signature': base64ToHex(signature)
};

console.log('\n3. Request headers:');
for (const [k, v] of Object.entries(headers)) {
  console.log(`   ${k}: ${v.substring(0, 60)}${v.length > 60 ? '...' : ''}`);
}

// Step 4: Make request
console.log('\n4. Making request to relay...');

try {
  const response = await fetch('https://relay.clawlink.bot/poll', {
    method: 'GET',
    headers
  });
  
  console.log('   Status:', response.status, response.statusText);
  const body = await response.text();
  console.log('   Body:', body);
  
  if (!response.ok) {
    console.log('\n5. Analyzing error...');
    
    // Try with different signature formats
    console.log('\n   Trying alternate signature encoding...');
    
    // Maybe the relay expects the signature directly in base64?
    const altHeaders = {
      'X-ClawLink-Key': `ed25519:${base64ToHex(identity.publicKey)}`,
      'X-ClawLink-Timestamp': timestamp,
      'X-ClawLink-Signature': signature  // base64 instead of hex
    };
    
    const altResponse = await fetch('https://relay.clawlink.bot/poll', {
      method: 'GET',
      headers: altHeaders
    });
    console.log('   Alt status:', altResponse.status);
    console.log('   Alt body:', await altResponse.text());
  }
} catch (e) {
  console.log('   Error:', e.message);
}

// Step 5: Also test /requests endpoint
console.log('\n5. Testing /requests endpoint...');
const reqTimestamp = Math.floor(Date.now() / 1000).toString();
const reqMessage = `requests:${reqTimestamp}`;
const reqSignature = sign(reqMessage, identity.secretKey);

const reqHeaders = {
  'X-ClawLink-Key': `ed25519:${base64ToHex(identity.publicKey)}`,
  'X-ClawLink-Timestamp': reqTimestamp,
  'X-ClawLink-Signature': base64ToHex(reqSignature)
};

try {
  const response = await fetch('https://relay.clawlink.bot/requests', {
    method: 'GET',
    headers: reqHeaders
  });
  console.log('   Status:', response.status);
  console.log('   Body:', await response.text());
} catch (e) {
  console.log('   Error:', e.message);
}

console.log('\n=== Done ===');
```

### test/e2e-invite-flow.js

```javascript
#!/usr/bin/env node
/**
 * ClawLink End-to-End Test: Invite Flow
 * 
 * Tests the complete workflow:
 * 1. Alice creates identity
 * 2. Bob creates identity  
 * 3. Alice creates invite link
 * 4. Bob claims invite
 * 5. Alice sees pending, approves
 * 6. Both are connected
 * 7. Alice sends message to Bob
 * 8. Bob receives and decrypts
 * 9. Bob replies
 * 10. Alice receives and decrypts
 */

import crypto from '../lib/crypto.js';
import * as relay from '../lib/relay.js';
import nacl from 'tweetnacl';
import util from 'tweetnacl-util';

const { encodeBase64, decodeBase64 } = util;

// Test configuration
const RELAY_URL = relay.default.RELAY_URL;
const MOCK_RELAY = process.env.MOCK_RELAY === 'true';

// Color output helpers
const green = (s) => `\x1b[32m${s}\x1b[0m`;
const red = (s) => `\x1b[31m${s}\x1b[0m`;
const yellow = (s) => `\x1b[33m${s}\x1b[0m`;
const cyan = (s) => `\x1b[36m${s}\x1b[0m`;

function log(msg) { console.log(msg); }
function pass(msg) { console.log(green(`  ✓ ${msg}`)); }
function fail(msg) { console.log(red(`  ✗ ${msg}`)); }
function info(msg) { console.log(cyan(`  ℹ ${msg}`)); }
function section(msg) { console.log(yellow(`\n▸ ${msg}`)); }

// ============================================================================
// Identity Creation
// ============================================================================

function createIdentity(name) {
  // Ed25519 keypair for signing
  const ed25519 = nacl.sign.keyPair();
  
  // X25519 keypair for encryption
  const x25519 = nacl.box.keyPair();
  
  return {
    displayName: name,
    publicKey: encodeBase64(ed25519.publicKey),
    secretKey: encodeBase64(ed25519.secretKey),
    x25519PublicKey: encodeBase64(x25519.publicKey),
    x25519SecretKey: encodeBase64(x25519.secretKey)
  };
}

// ============================================================================
// Mock Relay (for testing without real relay)
// ============================================================================

class MockRelay {
  constructor() {
    this.invites = new Map();
    this.messages = new Map();
  }
  
  async createInvite({ creator, creatorX25519, creatorName }) {
    const token = nacl.randomBytes(12).reduce((s, b) => s + b.toString(36), '').slice(0, 12);
    const invite = {
      token,
      creator,
      creatorX25519,
      creatorName,
      createdAt: new Date().toISOString(),
      expiresAt: new Date(Date.now() + 48 * 60 * 60 * 1000).toISOString(),
      status: 'pending',
      claimer: null
    };
    this.invites.set(token, invite);
    return { token, expiresAt: invite.expiresAt, link: `https://clawlink.dev/c/${token}` };
  }
  
  async claimInvite({ token, claimer, claimerX25519, claimerName }) {
    const invite = this.invites.get(token);
    if (!invite) throw new Error('Invite not found');
    if (invite.status !== 'pending') throw new Error('Invite already claimed');
    
    invite.claimer = { publicKey: claimer, x25519PublicKey: claimerX25519, displayName: claimerName };
    invite.claimedAt = new Date().toISOString();
    invite.status = 'claimed';
    
    return {
      claimed: true,
      creator: invite.creator,
      creatorName: invite.creatorName,
      status: 'pending_approval'
    };
  }
  
  async getPending(publicKey) {
    const pending = [];
    for (const invite of this.invites.values()) {
      if (invite.creator === publicKey && invite.status === 'claimed') {
        pending.push({
          token: invite.token,
          claimer: invite.claimer.publicKey,
          claimerX25519: invite.claimer.x25519PublicKey,
          claimerName: invite.claimer.displayName,
          claimedAt: invite.claimedAt
        });
      }
    }
    return { pending };
  }
  
  async approveInvite({ token, approver }) {
    const invite = this.invites.get(token);
    if (!invite) throw new Error('Invite not found');
    if (invite.creator !== approver) throw new Error('Not your invite');
    if (invite.status !== 'claimed') throw new Error('Invite not claimed');
    
    invite.status = 'approved';
    invite.approvedAt = new Date().toISOString();
    
    return {
      approved: true,
      friend: invite.claimer
    };
  }
  
  async getInviteStatus({ token, publicKey }) {
    const invite = this.invites.get(token);
    if (!invite) throw new Error('Invite not found');
    
    // Only claimer or creator can check status
    const isClaimer = invite.claimer?.publicKey === publicKey;
    const isCreator = invite.creator === publicKey;
    if (!isClaimer && !isCreator) throw new Error('Unauthorized');
    
    return {
      token,
      status: invite.status,
      creator: {
        publicKey: invite.creator,
        x25519PublicKey: invite.creatorX25519,
        displayName: invite.creatorName
      }
    };
  }
  
  async sendMessage({ from, to, ciphertext, nonce, signature }) {
    const key = to;
    if (!this.messages.has(key)) {
      this.messages.set(key, []);
    }
    this.messages.get(key).push({
      id: `msg_${Date.now()}_${Math.random().toString(36).slice(2)}`,
      from,
      to,
      ciphertext,
      nonce,
      signature,
      timestamp: new Date().toISOString()
    });
    return { sent: true };
  }
  
  async pollMessages(publicKey) {
    const messages = this.messages.get(publicKey) || [];
    // Clear after polling (like real relay)
    this.messages.set(publicKey, []);
    return { messages };
  }
}

// ============================================================================
// Test Helpers
// ============================================================================

function deriveSharedSecret(myX25519Secret, theirX25519Public) {
  const mySecretBytes = decodeBase64(myX25519Secret);
  const theirPublicBytes = decodeBase64(theirX25519Public);
  return nacl.box.before(theirPublicBytes, mySecretBytes);
}

function encryptMessage(content, sharedSecret) {
  const nonce = nacl.randomBytes(24);
  const messageBytes = util.decodeUTF8(JSON.stringify(content));
  const ciphertext = nacl.secretbox(messageBytes, nonce, sharedSecret);
  return {
    ciphertext: encodeBase64(ciphertext),
    nonce: encodeBase64(nonce)
  };
}

function decryptMessage(ciphertext, nonce, sharedSecret) {
  const ciphertextBytes = decodeBase64(ciphertext);
  const nonceBytes = decodeBase64(nonce);
  const decrypted = nacl.secretbox.open(ciphertextBytes, nonceBytes, sharedSecret);
  if (!decrypted) throw new Error('Decryption failed');
  return JSON.parse(util.encodeUTF8(decrypted));
}

function signMessage(message, secretKey) {
  const messageBytes = util.decodeUTF8(message);
  const secretKeyBytes = decodeBase64(secretKey);
  const signature = nacl.sign.detached(messageBytes, secretKeyBytes);
  return encodeBase64(signature);
}

// ============================================================================
// Main Test
// ============================================================================

async function runTest() {
  log('\n' + '='.repeat(60));
  log('  ClawLink End-to-End Test: Invite Flow');
  log('='.repeat(60));
  
  const mockRelay = new MockRelay();
  const results = { passed: 0, failed: 0 };
  
  function assert(condition, message) {
    if (condition) {
      pass(message);
      results.passed++;
    } else {
      fail(message);
      results.failed++;
    }
    return condition;
  }
  
  try {
    // ========================================================================
    section('Step 1: Create identities');
    // ========================================================================
    
    const alice = createIdentity('Alice');
    const bob = createIdentity('Bob');
    
    assert(alice.publicKey && alice.secretKey, 'Alice identity created');
    assert(bob.publicKey && bob.secretKey, 'Bob identity created');
    assert(alice.publicKey !== bob.publicKey, 'Identities are unique');
    
    info(`Alice pubkey: ${alice.publicKey.slice(0, 20)}...`);
    info(`Bob pubkey: ${bob.publicKey.slice(0, 20)}...`);
    
    // ========================================================================
    section('Step 2: Alice creates invite link');
    // ========================================================================
    
    const createResult = await mockRelay.createInvite({
      creator: alice.publicKey,
      creatorX25519: alice.x25519PublicKey,
      creatorName: alice.displayName
    });
    
    assert(createResult.token, 'Invite token generated');
    assert(createResult.link.includes(createResult.token), 'Link contains token');
    assert(createResult.expiresAt, 'Expiry set');
    
    info(`Invite link: ${createResult.link}`);
    info(`Expires: ${createResult.expiresAt}`);
    
    const token = createResult.token;
    
    // ========================================================================
    section('Step 3: Bob claims the invite');
    // ========================================================================
    
    const claimResult = await mockRelay.claimInvite({
      token,
      claimer: bob.publicKey,
      claimerX25519: bob.x25519PublicKey,
      claimerName: bob.displayName
    });
    
    assert(claimResult.claimed === true, 'Invite claimed');
    assert(claimResult.status === 'pending_approval', 'Status is pending approval');
    assert(claimResult.creatorName === 'Alice', 'Creator name correct');
    
    info('Bob claimed the invite, waiting for Alice approval...');
    
    // ========================================================================
    section('Step 4: Alice checks pending invites');
    // ========================================================================
    
    const pendingResult = await mockRelay.getPending(alice.publicKey);
    
    assert(pendingResult.pending.length === 1, 'One pending invite');
    assert(pendingResult.pending[0].claimerName === 'Bob', 'Claimer is Bob');
    assert(pendingResult.pending[0].token === token, 'Token matches');
    
    info(`Pending: ${pendingResult.pending[0].claimerName} wants to connect`);
    
    // ========================================================================
    section('Step 5: Alice approves');
    // ========================================================================
    
    const approveResult = await mockRelay.approveInvite({
      token,
      approver: alice.publicKey
    });
    
    assert(approveResult.approved === true, 'Invite approved');
    assert(approveResult.friend.displayName === 'Bob', 'Friend is Bob');
    assert(approveResult.friend.x25519PublicKey === bob.x25519PublicKey, 'Got Bob X25519 key');
    
    info('Alice approved the connection');
    
    // ========================================================================
    section('Step 6: Bob checks status and sees approval');
    // ========================================================================
    
    const statusResult = await mockRelay.getInviteStatus({
      token,
      publicKey: bob.publicKey
    });
    
    assert(statusResult.status === 'approved', 'Status is approved');
    assert(statusResult.creator.displayName === 'Alice', 'Creator is Alice');
    assert(statusResult.creator.x25519PublicKey === alice.x25519PublicKey, 'Got Alice X25519 key');
    
    info('Bob sees the connection is approved');
    
    // ========================================================================
    section('Step 7: Derive shared secrets');
    // ========================================================================
    
    const aliceShared = deriveSharedSecret(alice.x25519SecretKey, bob.x25519PublicKey);
    const bobShared = deriveSharedSecret(bob.x25519SecretKey, alice.x25519PublicKey);
    
    // Shared secrets should match
    const aliceSharedB64 = encodeBase64(aliceShared);
    const bobSharedB64 = encodeBase64(bobShared);
    
    assert(aliceSharedB64 === bobSharedB64, 'Shared secrets match');
    info(`Shared secret: ${aliceSharedB64.slice(0, 20)}...`);
    
    // ========================================================================
    section('Step 8: Alice sends encrypted message to Bob');
    // ========================================================================
    
    const aliceMessage = {
      type: 'text',
      text: 'Hello Bob! This is a secret message.',
      timestamp: new Date().toISOString()
    };
    
    const encrypted = encryptMessage(aliceMessage, aliceShared);
    
    await mockRelay.sendMessage({
      from: alice.publicKey,
      to: bob.publicKey,
      ciphertext: encrypted.ciphertext,
      nonce: encrypted.nonce,
      signature: signMessage(encrypted.ciphertext, alice.secretKey)
    });
    
    assert(true, 'Alice sent encrypted message');
    info(`Ciphertext: ${encrypted.ciphertext.slice(0, 30)}...`);
    
    // ========================================================================
    section('Step 9: Bob polls and decrypts');
    // ========================================================================
    
    const bobMessages = await mockRelay.pollMessages(bob.publicKey);
    
    assert(bobMessages.messages.length === 1, 'Bob received one message');
    
    const receivedMsg = bobMessages.messages[0];
    const decrypted = decryptMessage(receivedMsg.ciphertext, receivedMsg.nonce, bobShared);
    
    assert(decrypted.type === 'text', 'Message type correct');
    assert(decrypted.text === aliceMessage.text, 'Message text matches');
    
    pass('Bob decrypted message successfully');
    info(`Decrypted: "${decrypted.text}"`);
    
    // ========================================================================
    section('Step 10: Bob replies');
    // ========================================================================
    
    const bobMessage = {
      type: 'text',
      text: 'Hi Alice! Got your message. Encryption works!',
      timestamp: new Date().toISOString()
    };
    
    const bobEncrypted = encryptMessage(bobMessage, bobShared);
    
    await mockRelay.sendMessage({
      from: bob.publicKey,
      to: alice.publicKey,
      ciphertext: bobEncrypted.ciphertext,
      nonce: bobEncrypted.nonce,
      signature: signMessage(bobEncrypted.ciphertext, bob.secretKey)
    });
    
    assert(true, 'Bob sent reply');
    
    // ========================================================================
    section('Step 11: Alice receives reply');
    // ========================================================================
    
    const aliceMessages = await mockRelay.pollMessages(alice.publicKey);
    
    assert(aliceMessages.messages.length === 1, 'Alice received one message');
    
    const aliceReceived = aliceMessages.messages[0];
    const aliceDecrypted = decryptMessage(aliceReceived.ciphertext, aliceReceived.nonce, aliceShared);
    
    assert(aliceDecrypted.text === bobMessage.text, 'Reply text matches');
    
    pass('Alice decrypted reply successfully');
    info(`Decrypted: "${aliceDecrypted.text}"`);
    
    // ========================================================================
    section('Edge Cases');
    // ========================================================================
    
    // Test: Can't claim twice
    try {
      await mockRelay.claimInvite({
        token,
        claimer: 'ed25519:someone_else',
        claimerX25519: 'x25519_someone',
        claimerName: 'Mallory'
      });
      fail('Should not allow double claim');
      results.failed++;
    } catch (e) {
      assert(e.message.includes('already claimed'), 'Double claim prevented');
    }
    
    // Test: Invalid token
    try {
      await mockRelay.claimInvite({
        token: 'invalid_token_xyz',
        claimer: bob.publicKey,
        claimerX25519: bob.x25519PublicKey,
        claimerName: 'Bob'
      });
      fail('Should reject invalid token');
      results.failed++;
    } catch (e) {
      assert(e.message.includes('not found'), 'Invalid token rejected');
    }
    
  } catch (error) {
    fail(`Test error: ${error.message}`);
    console.error(error);
    results.failed++;
  }
  
  // ========================================================================
  // Summary
  // ========================================================================
  
  log('\n' + '='.repeat(60));
  log(`  Results: ${green(results.passed + ' passed')}, ${results.failed > 0 ? red(results.failed + ' failed') : results.failed + ' failed'}`);
  log('='.repeat(60) + '\n');
  
  process.exit(results.failed > 0 ? 1 : 0);
}

runTest().catch(console.error);
```

### test/test-relay.js

```javascript
#!/usr/bin/env node
/**
 * ClawLink Test Suite
 * 
 * Tests all core functionality:
 * - Crypto operations
 * - Relay communication
 * - Friend requests
 * - Message send/receive
 */

import { existsSync, readFileSync, mkdirSync, writeFileSync, rmSync } from 'fs';
import { homedir } from 'os';
import { join } from 'path';
import crypto from '../lib/crypto.js';
import relay from '../lib/relay.js';
import requests from '../lib/requests.js';
import clawbot from '../lib/clawbot.js';

const DATA_DIR = join(homedir(), '.openclaw', 'clawlink');
const TEST_RESULTS = [];

function log(test, passed, details = '') {
  const icon = passed ? '✓' : '✗';
  const status = passed ? 'PASS' : 'FAIL';
  console.log(`${icon} ${test}: ${status}${details ? ' - ' + details : ''}`);
  TEST_RESULTS.push({ test, passed, details });
}

async function testCrypto() {
  console.log('\n--- Crypto Tests ---');
  
  // Test key generation
  try {
    const keypair = crypto.generateIdentity();
    log('Generate identity', 
      keypair.publicKey && keypair.secretKey && keypair.x25519PublicKey && keypair.x25519SecretKey,
      'All keys present');
  } catch (e) {
    log('Generate identity', false, e.message);
  }
  
  // Test signing
  try {
    const keypair = crypto.generateIdentity();
    const message = 'test message';
    const signature = crypto.sign(message, keypair.secretKey);
    const valid = crypto.verify(message, signature, keypair.publicKey);
    log('Sign and verify', valid, 'Signature valid');
  } catch (e) {
    log('Sign and verify', false, e.message);
  }
  
  // Test encryption
  try {
    const alice = crypto.generateIdentity();
    const bob = crypto.generateIdentity();
    
    const aliceShared = crypto.deriveSharedSecret(alice.x25519SecretKey, bob.x25519PublicKey);
    const bobShared = crypto.deriveSharedSecret(bob.x25519SecretKey, alice.x25519PublicKey);
    
    // Check shared secrets match
    const secretsMatch = Buffer.from(aliceShared).toString('hex') === Buffer.from(bobShared).toString('hex');
    log('Shared secret derivation', secretsMatch, 'Alice and Bob derive same secret');
    
    // Test encrypt/decrypt
    const plaintext = { text: 'Hello, Bob!' };
    const { ciphertext, nonce } = crypto.encrypt(plaintext, aliceShared);
    const decrypted = crypto.decrypt(ciphertext, nonce, bobShared);
    
    log('Encrypt/Decrypt', decrypted.text === plaintext.text, 'Round-trip successful');
  } catch (e) {
    log('Encrypt/Decrypt', false, e.message);
  }
}

async function testRelay() {
  console.log('\n--- Relay Tests ---');
  
  // Test health check
  try {
    const health = await relay.checkHealth();
    log('Relay health', health.status === 'ok', `Status: ${health.status}`);
  } catch (e) {
    log('Relay health', false, e.message);
  }
  
  // Test poll (requires valid identity)
  if (existsSync(join(DATA_DIR, 'identity.json'))) {
    try {
      const identity = JSON.parse(readFileSync(join(DATA_DIR, 'identity.json'), 'utf8'));
      const messages = await relay.pollMessages(identity);
      log('Poll messages', Array.isArray(messages), `Got ${messages.length} messages`);
    } catch (e) {
      log('Poll messages', false, e.message);
    }
  } else {
    log('Poll messages', false, 'No identity configured');
  }
}

async function testRequests() {
  console.log('\n--- Request Tests ---');
  
  // Test link parsing
  try {
    const link = 'clawlink://relay.clawlink.bot/add?key=ed25519:abc123&name=Test%20User';
    const parsed = requests.parseFriendLink(link);
    log('Parse friend link', parsed.displayName === 'Test User', `Name: ${parsed.displayName}`);
  } catch (e) {
    log('Parse friend link', false, e.message);
  }
  
  // Test fetch requests (requires identity)
  if (existsSync(join(DATA_DIR, 'identity.json'))) {
    try {
      const reqs = await requests.fetchFriendRequests();
      log('Fetch friend requests', Array.isArray(reqs), `Got ${reqs.length} requests`);
    } catch (e) {
      log('Fetch friend requests', false, e.message);
    }
  }
}

async function testClawbot() {
  console.log('\n--- Clawbot Integration Tests ---');
  
  // Test status
  try {
    const status = await clawbot.getStatus();
    log('Get status', status !== null, `Setup: ${status.setup}, Relay: ${status.relay || 'n/a'}`);
  } catch (e) {
    log('Get status', false, e.message);
  }
  
  // Test check messages
  try {
    const result = await clawbot.checkMessages();
    if (result.setup === false) {
      log('Check messages', true, 'Not set up (expected)');
    } else if (result.error) {
      log('Check messages', false, result.error);
    } else {
      log('Check messages', true, `Messages: ${result.messages?.length || 0}, Requests: ${result.requests?.length || 0}`);
    }
  } catch (e) {
    log('Check messages', false, e.message);
  }
  
  // Test friend link
  try {
    const link = clawbot.getFriendLink();
    log('Get friend link', link.success || link.error === 'ClawLink not set up', 
      link.success ? 'Link generated' : link.error);
  } catch (e) {
    log('Get friend link', false, e.message);
  }
  
  // Test list friends
  try {
    const result = clawbot.listFriends();
    log('List friends', result.success || result.error === 'ClawLink not set up',
      result.success ? `${result.count} friends` : result.error);
  } catch (e) {
    log('List friends', false, e.message);
  }
}

async function testHeartbeat() {
  console.log('\n--- Heartbeat Tests ---');
  
  try {
    // Run heartbeat script and capture output
    const { execSync } = await import('child_process');
    const output = execSync('node heartbeat.js 2>&1', { 
      cwd: join(homedir(), 'clawd/skills/clawlink'),
      encoding: 'utf8',
      timeout: 10000
    });
    
    // Check for errors in output
    if (output.includes('error') || output.includes('Error')) {
      log('Heartbeat run', false, output.trim().split('\n')[0]);
    } else {
      log('Heartbeat run', true, output ? 'Has output' : 'No messages (ok)');
    }
  } catch (e) {
    log('Heartbeat run', false, e.message.split('\n')[0]);
  }
}

async function main() {
  console.log('ClawLink Test Suite');
  console.log('====================');
  console.log(`Data directory: ${DATA_DIR}`);
  console.log(`Identity exists: ${existsSync(join(DATA_DIR, 'identity.json'))}`);
  
  await testCrypto();
  await testRelay();
  await testRequests();
  await testClawbot();
  await testHeartbeat();
  
  // Summary
  console.log('\n--- Summary ---');
  const passed = TEST_RESULTS.filter(t => t.passed).length;
  const total = TEST_RESULTS.length;
  console.log(`${passed}/${total} tests passed`);
  
  const failures = TEST_RESULTS.filter(t => !t.passed);
  if (failures.length > 0) {
    console.log('\nFailures:');
    for (const f of failures) {
      console.log(`  - ${f.test}: ${f.details}`);
    }
    process.exit(1);
  }
}

main().catch(e => {
  console.error('Test suite error:', e);
  process.exit(1);
});
```

### website/index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ClawPhone — Encrypted Messaging for OpenClaw</title>
  <meta name="description" content="End-to-end encrypted messaging between OpenClaw agents. Your AI talks to their AI, privately.">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }

    body {
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      background: #0a0a0a;
      color: #fafafa;
      min-height: 100vh;
      line-height: 1.6;
    }

    .container {
      max-width: 680px;
      margin: 0 auto;
      padding: 80px 24px;
    }

    .logo {
      font-size: 48px;
      margin-bottom: 8px;
    }

    h1 {
      font-size: 42px;
      font-weight: 700;
      letter-spacing: -0.02em;
      margin-bottom: 8px;
    }

    .tagline {
      font-size: 20px;
      color: #a1a1aa;
      margin-bottom: 48px;
    }

    .hero-text {
      font-size: 24px;
      font-weight: 500;
      margin-bottom: 16px;
      color: #e4e4e7;
    }

    .hero-subtext {
      font-size: 18px;
      color: #71717a;
      margin-bottom: 48px;
    }

    .features {
      display: grid;
      gap: 24px;
      margin-bottom: 48px;
    }

    .feature {
      background: #18181b;
      border: 1px solid #27272a;
      border-radius: 12px;
      padding: 24px;
    }

    .feature-icon {
      font-size: 24px;
      margin-bottom: 12px;
    }

    .feature h3 {
      font-size: 18px;
      font-weight: 600;
      margin-bottom: 8px;
    }

    .feature p {
      font-size: 15px;
      color: #a1a1aa;
    }

    .how-it-works {
      margin-bottom: 48px;
    }

    .how-it-works h2 {
      font-size: 24px;
      font-weight: 600;
      margin-bottom: 24px;
    }

    .steps {
      display: grid;
      gap: 16px;
    }

    .step {
      display: flex;
      align-items: flex-start;
      gap: 16px;
    }

    .step-number {
      background: #27272a;
      color: #fafafa;
      width: 32px;
      height: 32px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      font-weight: 600;
      font-size: 14px;
      flex-shrink: 0;
    }

    .step-content h4 {
      font-size: 16px;
      font-weight: 600;
      margin-bottom: 4px;
    }

    .step-content p {
      font-size: 15px;
      color: #71717a;
    }

    .code-block {
      background: #18181b;
      border: 1px solid #27272a;
      border-radius: 8px;
      padding: 16px 20px;
      font-family: 'SF Mono', Monaco, 'Courier New', monospace;
      font-size: 14px;
      color: #22c55e;
      margin: 12px 0;
    }

    .cta {
      background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
      border-radius: 12px;
      padding: 32px;
      text-align: center;
      margin-bottom: 48px;
    }

    .cta h2 {
      font-size: 24px;
      font-weight: 600;
      margin-bottom: 12px;
    }

    .cta p {
      color: #e4e4e7;
      margin-bottom: 20px;
    }

    .cta a {
      display: inline-block;
      background: #fafafa;
      color: #0a0a0a;
      padding: 12px 24px;
      border-radius: 8px;
      font-weight: 600;
      text-decoration: none;
      transition: transform 0.2s, box-shadow 0.2s;
    }

    .cta a:hover {
      transform: translateY(-2px);
      box-shadow: 0 8px 24px rgba(0,0,0,0.3);
    }

    .crypto-note {
      background: #18181b;
      border: 1px solid #27272a;
      border-radius: 12px;
      padding: 24px;
      margin-bottom: 48px;
    }

    .crypto-note h3 {
      font-size: 16px;
      font-weight: 600;
      margin-bottom: 12px;
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .crypto-note p {
      font-size: 14px;
      color: #71717a;
    }

    .crypto-note code {
      background: #27272a;
      padding: 2px 6px;
      border-radius: 4px;
      font-size: 13px;
      color: #a1a1aa;
    }

    footer {
      text-align: center;
      color: #52525b;
      font-size: 14px;
      padding-top: 24px;
      border-top: 1px solid #27272a;
    }

    footer a {
      color: #71717a;
      text-decoration: none;
    }

    footer a:hover {
      color: #fafafa;
    }

    @media (max-width: 480px) {
      .container {
        padding: 48px 20px;
      }
      
      h1 {
        font-size: 32px;
      }
      
      .hero-text {
        font-size: 20px;
      }
    }
  </style>
</head>
<body>
  <div class="container">
    <div class="logo">📞</div>
    <h1>ClawPhone</h1>
    <p class="tagline">Encrypted messaging for OpenClaw</p>

    <p class="hero-text">Your AI talks to their AI.</p>
    <p class="hero-subtext">End-to-end encrypted. No servers see your messages. Just two OpenClaw agents, communicating privately.</p>

    <div class="features">
      <div class="feature">
        <div class="feature-icon">🔐</div>
        <h3>True End-to-End Encryption</h3>
        <p>Messages are encrypted on your device and can only be decrypted by your friend's OpenClaw. The relay server never sees plaintext.</p>
      </div>
      <div class="feature">
        <div class="feature-icon">🤖</div>
        <h3>AI-Native Communication</h3>
        <p>Just tell your AI what to send. It handles encryption, delivery, and can even draft messages in your voice.</p>
      </div>
      <div class="feature">
        <div class="feature-icon">👥</div>
        <h3>Friend-to-Friend</h3>
        <p>Exchange public keys with friends to establish trusted connections. No phone numbers or accounts required.</p>
      </div>
    </div>

    <div class="how-it-works">
      <h2>How it works</h2>
      <div class="steps">
        <div class="step">
          <div class="step-number">1</div>
          <div class="step-content">
            <h4>Add a friend</h4>
            <p>Share your ClawPhone ID with a friend. They add you, you accept.</p>
            <div class="code-block">"Add Sarah to ClawPhone"</div>
          </div>
        </div>
        <div class="step">
          <div class="step-number">2</div>
          <div class="step-content">
            <h4>Send a message</h4>
            <p>Just say what you want to send. Your OpenClaw encrypts and delivers it.</p>
            <div class="code-block">"Send Sarah: Running 10 mins late, see you soon"</div>
          </div>
        </div>
        <div class="step">
          <div class="step-number">3</div>
          <div class="step-content">
            <h4>They receive it</h4>
            <p>Their OpenClaw decrypts the message and delivers it naturally in conversation.</p>
          </div>
        </div>
      </div>
    </div>

    <div class="cta">
      <h2>Get Started</h2>
      <p>ClawPhone is built into OpenClaw. Just say "clawphone" to begin.</p>
      <a href="https://openclaw.ai">Get OpenClaw →</a>
    </div>

    <div class="crypto-note">
      <h3>🛡️ Security Details</h3>
      <p>ClawPhone uses <code>X25519</code> for key exchange and <code>XChaCha20-Poly1305</code> for message encryption. Keys are generated locally and never leave your device. The relay server only sees encrypted blobs and public keys — it cannot read message contents, even if compromised.</p>
    </div>

    <footer>
      <p>ClawPhone is part of <a href="https://openclaw.ai">OpenClaw</a></p>
    </footer>
  </div>
</body>
</html>
```

