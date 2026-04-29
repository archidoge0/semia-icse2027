---
name: google-messages
description: Send and receive SMS/RCS via Google Messages web interface (messages.google.com). Use when asked to "send a text", "check texts", "SMS", "text message", "Google Messages", or forward incoming texts to other channels.
metadata: {"openclaw": {"emoji": "💬", "requires": {"tools": ["browser"], "bins": ["node"], "env": ["SMS_NOTIFICATION_TARGET", "SMS_NOTIFICATION_CHANNEL"]}}}
---

# Google Messages Browser Skill

Automate SMS/RCS messaging via messages.google.com using the `browser` tool.

## Overview

Google Messages for Web allows you to send/receive texts from your Android phone via browser. This skill automates that interface.

**Requirements:**
- Android phone with Google Messages app
- Phone and computer on same network (for initial QR pairing)
- Browser profile with persistent session (use `openclaw` or your preferred profile)

**Note:** Replace `profile=openclaw` in examples with your preferred browser profile if different.

---

## Quick Reference

| Action | Command |
|--------|---------|
| Open pairing page | `browser action=open profile=openclaw targetUrl="https://messages.google.com/web/authentication"` |
| Check session | `browser action=snapshot profile=openclaw` — look for conversation list vs QR code |
| Take screenshot | `browser action=screenshot profile=openclaw` |

---

## Initial Setup (QR Pairing)

First-time setup requires scanning a QR code:

1. **Open Google Messages Web**
   ```
   browser action=open profile=openclaw targetUrl="https://messages.google.com/web/authentication"
   ```

2. **Screenshot the QR code** and share with user
   ```
   browser action=screenshot profile=openclaw
   ```

3. **User scans with phone:**
   - Open Google Messages app on Android
   - Tap ⋮ menu → "Device pairing" → "QR code scanner"
   - Scan the QR code

4. **Verify connection** — snapshot should show conversation list, not QR code

**Important:** Enable "Remember this computer" to persist the session.

---

## Sending Messages

1. **Navigate to conversations**
   ```
   browser action=navigate profile=openclaw targetUrl="https://messages.google.com/web/conversations"
   ```

2. **Take snapshot and find conversation**
   ```
   browser action=snapshot profile=openclaw
   ```
   Look for the contact in the conversation list, note the `ref`.

3. **Click conversation**
   ```
   browser action=act profile=openclaw request={"kind": "click", "ref": "<ref>"}
   ```

4. **Type message** (find textarea ref from snapshot)
   ```
   browser action=act profile=openclaw request={"kind": "type", "ref": "<input_ref>", "text": "Your message"}
   ```

5. **Click send** (find send button ref)
   ```
   browser action=act profile=openclaw request={"kind": "click", "ref": "<send_ref>"}
   ```

---

## Receiving Messages (Real-time Notifications)

This skill includes a webhook system for real-time incoming SMS notifications.

### Components

1. **sms-webhook-server.js** — receives notifications, forwards to OpenClaw channels
2. **sms-observer.js** — browser script that watches for new messages

### Setup

1. **Set environment variables:**
   ```bash
   export SMS_NOTIFICATION_TARGET="telegram:YOUR_CHAT_ID"
   export SMS_NOTIFICATION_CHANNEL="telegram"
   ```

2. **Start webhook server:**
   ```bash
   node <skill>/sms-webhook-server.js
   ```

3. **Inject observer into browser** (see `references/observer-injection.md`)

### Systemd Service (Persistent)

```bash
cp <skill>/systemd/google-messages-webhook.service ~/.config/systemd/user/
# Edit service file: set SMS_NOTIFICATION_TARGET in Environment=
systemctl --user daemon-reload
systemctl --user enable --now google-messages-webhook
```

---

## Reading Messages

See `references/snippets.md` for JavaScript snippets to:
- Get recent conversations
- Get messages in current conversation
- Check session status

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| QR code shown | Session expired, re-pair |
| Elements not found | Google updated UI, check snapshot for new selectors |
| Send button disabled | Message input empty or phone disconnected |
| Observer not detecting | Check browser console for `[SMS Observer]` logs |
| Webhook not receiving | Verify server running: `curl http://127.0.0.1:19888/health` |

---

## Selectors Reference

Google Messages uses Angular components. These may change with updates.

| Element | Selector |
|---------|----------|
| Conversation list | `mws-conversations-list` |
| Conversation item | `mws-conversation-list-item` |
| Message input | `textarea[aria-label*="message"]` |
| Send button | `button[aria-label*="Send"]` |
| QR code | `mw-qr-code` |

---

## Limitations

- Phone must be online (messages sync through phone)
- Browser tab must stay open for notifications
- Session expires after ~14 days of inactivity
- Observer lost on page reload (re-inject needed)

---

## Security

- Webhook listens on localhost only (127.0.0.1)
- No credentials stored (session in browser cookies)
- QR pairing links to your phone — treat as sensitive

---

## License

Apache-2.0

## [Additional Markdown]

### README.md

# Google Messages Skill for OpenClaw

Send and receive SMS/RCS messages via Google Messages web interface using browser automation.

## Features

- 📤 **Send SMS** — Compose and send text messages
- 📥 **Receive notifications** — Real-time alerts when new messages arrive
- 🔍 **Read conversations** — Query recent messages and conversation history
- 🔗 **OpenClaw integration** — Forward incoming SMS to Telegram, WhatsApp, or other channels

## Requirements

- [OpenClaw](https://github.com/openclaw/openclaw) with browser automation
- Android phone with Google Messages app
- Node.js 18+

## Quick Start

### 1. Install the skill

```bash
# Clone to your skills directory
git clone https://github.com/kesslerio/google-messages-openclaw-skill.git ~/.openclaw/skills/google-messages
```

### 2. Pair with your phone

Ask your OpenClaw agent:
```
"Open Google Messages and show me the QR code"
```

Or manually:
1. Go to https://messages.google.com/web
2. Open Google Messages on your phone
3. Tap ⋮ → Device pairing → QR code scanner
4. Scan the code

### 3. Enable notifications (optional)

Start the webhook server to receive incoming message alerts:

```bash
# Set your notification target
export SMS_NOTIFICATION_TARGET="telegram:YOUR_CHAT_ID"
export SMS_NOTIFICATION_CHANNEL="telegram"

# Start the server
node ~/.openclaw/skills/google-messages/sms-webhook-server.js
```

Then inject the observer into the browser tab. See `references/observer-injection.md` for details.

## Usage

### Sending messages

Ask your OpenClaw agent:
- "Text John that I'm running late"
- "Send an SMS to 555-1234 saying hello"
- "Message Mom on Google Messages"

### Checking messages

- "Check my texts"
- "Any new SMS messages?"
- "What did John text me?"

## Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `SMS_WEBHOOK_PORT` | Port for webhook server | `19888` |
| `SMS_NOTIFICATION_TARGET` | OpenClaw target (e.g., `telegram:123456`) | _(none)_ |
| `SMS_NOTIFICATION_CHANNEL` | Channel type | `telegram` |

### Systemd Service

For persistent notifications, install as a user service:

```bash
cp systemd/google-messages-webhook.service ~/.config/systemd/user/
# Edit service file: uncomment and set Environment= lines
systemctl --user daemon-reload
systemctl --user enable --now google-messages-webhook
```

## How It Works

1. **Browser automation** — Uses OpenClaw's browser tool to control messages.google.com
2. **MutationObserver** — Injects a script that watches the DOM for new messages
3. **Webhook** — When new messages arrive, POSTs to a local server
4. **Forwarding** — Webhook server uses `openclaw message send` to forward to your preferred channel

## Files

```
google-messages-skill/
├── SKILL.md                    # OpenClaw skill definition
├── sms-webhook-server.js       # Webhook server for notifications
├── sms-observer.js             # Browser injection script (full version)
├── references/
│   ├── snippets.md             # JavaScript helper snippets
│   └── observer-injection.md   # How to inject the observer
├── scripts/
│   └── start-webhook.sh        # Helper to start webhook
└── systemd/
    └── google-messages-webhook.service
```

## Limitations

- Phone must be online (messages sync through phone)
- Browser tab must stay open for notifications
- Session expires after ~14 days of inactivity
- QR re-pairing needed after session expiry
- Observer lost on page reload

## Security

- Webhook server listens only on localhost
- No credentials stored (session in browser profile cookies)
- Observer script runs only on messages.google.com

## License

Apache-2.0

## Contributing

Issues and PRs welcome at https://github.com/kesslerio/google-messages-openclaw-skill

### references/observer-injection.md

# Injecting the SMS Observer

The SMS observer watches for incoming messages and forwards them to the webhook server.

## Prerequisites

1. Webhook server running: `node <skill>/sms-webhook-server.js`
2. Google Messages page loaded and paired
3. Browser tab open at messages.google.com

## Injection Command

Use the browser tool to inject the observer script:

```
browser action=act profile=openclaw request={"kind": "evaluate", "fn": "<minified_observer>"}
```

## Minified Observer Script

Copy this entire script for the `fn` parameter:

```javascript
(function(){var WEBHOOK_URL='http://127.0.0.1:19888/sms-inbound',CHECK_INTERVAL=2000,lastSeenMessages=new Map,initialized=false,observerAttached=false;function logAlways(){console.log.apply(console,['[SMS Observer]'].concat(Array.prototype.slice.call(arguments)))}function getConversations(){var convos=[],items=document.querySelectorAll('mws-conversation-list-item,[data-e2e-conversation],[role="option"]');items.forEach(function(item,i){var nameEl=item.querySelector('h2,[data-e2e-conversation-name],.name'),previewEl=item.querySelector('[data-e2e-conversation-snippet],.snippet'),timeEl=item.querySelector('[data-e2e-conversation-timestamp],.timestamp,time'),preview='';if(previewEl)preview=previewEl.innerText||'';if(!preview){var divs=item.querySelectorAll('div');for(var j=0;j<divs.length;j++){var t=divs[j].innerText;if(t&&t.trim().length>5&&t.trim().length<200){preview=t.trim();break}}}convos.push({contact:nameEl?nameEl.innerText.trim():'Unknown',preview:preview.substring(0,150),time:timeEl?timeEl.innerText.trim():''})});return convos}function checkForNewMessages(){var conversations=getConversations();if(!initialized){conversations.forEach(function(c){lastSeenMessages.set(c.contact,{preview:c.preview,time:c.time})});initialized=true;logAlways('Initialized with',conversations.length,'conversations');return}conversations.forEach(function(c){var lastSeen=lastSeenMessages.get(c.contact);var isNew=!lastSeen||(lastSeen.preview!==c.preview&&c.preview);var isIncoming=c.preview&&!c.preview.startsWith('You:');if(isNew&&isIncoming){logAlways('New message:',c.contact,'-',c.preview.substring(0,50));fetch(WEBHOOK_URL,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({contact:c.contact,preview:c.preview,time:c.time,timestamp:Date.now()})}).then(function(r){if(!r.ok)logAlways('Webhook error',r.status)}).catch(function(e){logAlways('Webhook error:',e.message)})}lastSeenMessages.set(c.contact,{preview:c.preview,time:c.time})})}function setupObserver(){if(observerAttached)return;var target=document.querySelector('mws-conversations-list,[data-e2e-conversation-list],nav,main');if(!target){setTimeout(setupObserver,2000);return}var observer=new MutationObserver(function(){clearTimeout(window._smsTO);window._smsTO=setTimeout(checkForNewMessages,500)});observer.observe(target,{childList:true,subtree:true,characterData:true});observerAttached=true;logAlways('Observer attached to',target.tagName);checkForNewMessages();setInterval(checkForNewMessages,CHECK_INTERVAL)}logAlways('Starting...');logAlways('Webhook:',WEBHOOK_URL);if(document.readyState==='complete')setupObserver();else window.addEventListener('load',setupObserver);window._smsObserver={check:checkForNewMessages,getConversations:getConversations};return'SMS Observer injected'})()
```

## Verifying Injection

After injection, check the browser console for:
```
[SMS Observer] Starting...
[SMS Observer] Webhook: http://127.0.0.1:19888/sms-inbound
[SMS Observer] Observer attached to MAIN
[SMS Observer] Initialized with N conversations
```

## Debugging

Access the observer API in browser console:
```javascript
window._smsObserver.check()           // Force check for new messages
window._smsObserver.getConversations() // Get current conversation list
```

## Re-injection

The observer is lost when the page reloads. Re-inject after:
- Page refresh
- Browser restart
- Session re-pairing

### references/snippets.md

# JavaScript Snippets for Google Messages

Use with `browser action=act request={"kind": "evaluate", "fn": "..."}`.

## Check Session Status

```javascript
(() => {
  if (document.querySelector('mw-qr-code, [data-e2e-qr-code]')) return 'QR_REQUIRED';
  if (document.querySelector('mws-conversations-list, [data-e2e-conversation-list]')) return 'SESSION_ACTIVE';
  if (document.querySelector('mat-spinner, .loading')) return 'LOADING';
  return 'UNKNOWN';
})()
```

## Get Recent Conversations

```javascript
(() => {
  const convos = document.querySelectorAll('mws-conversation-list-item');
  const results = [];
  
  for (let i = 0; i < Math.min(convos.length, 10); i++) {
    const name = convos[i].querySelector('h2')?.innerText || 'Unknown';
    const preview = convos[i].querySelector('[data-e2e-conversation-snippet]')?.innerText || '';
    const time = convos[i].querySelector('[data-e2e-conversation-timestamp]')?.innerText || '';
    
    results.push({ 
      name: name.trim(), 
      preview: preview.trim().substring(0, 50), 
      time: time.trim() 
    });
  }
  
  return JSON.stringify(results, null, 2);
})()
```

## Get Messages in Current Conversation

```javascript
(() => {
  const messages = document.querySelectorAll('mws-message-wrapper');
  const results = [];
  const start = Math.max(0, messages.length - 10);
  
  for (let i = start; i < messages.length; i++) {
    const msg = messages[i];
    const text = msg.querySelector('[data-e2e-message-text]')?.innerText || '';
    const time = msg.querySelector('[data-e2e-message-timestamp]')?.innerText || '';
    const isOutgoing = msg.classList.contains('outgoing');
    
    if (text) {
      results.push({ 
        text: text.trim(), 
        time: time.trim(), 
        direction: isOutgoing ? 'sent' : 'received' 
      });
    }
  }
  
  return JSON.stringify(results, null, 2);
})()
```

## Open Conversation by Contact Name

```javascript
(async () => {
  const CONTACT = 'John Doe';  // Change this
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  
  const convos = document.querySelectorAll('mws-conversation-list-item');
  
  for (const convo of convos) {
    const name = convo.querySelector('h2')?.innerText || '';
    if (name.toLowerCase().includes(CONTACT.toLowerCase())) {
      convo.click();
      await sleep(500);
      return 'OPENED: ' + name;
    }
  }
  
  return 'NOT_FOUND: ' + CONTACT;
})()
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kesslerio",
  "slug": "google-messages-openclaw-skill",
  "displayName": "Google Messages",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769928644580,
    "commit": "https://github.com/clawdbot/skills/commit/37250c98cecde64569a6349a4e1bf563b2e24fb2"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "google-messages-skill",
  "version": "1.0.0",
  "description": "OpenClaw skill for Google Messages SMS/RCS automation",
  "main": "sms-webhook-server.js",
  "scripts": {
    "start": "node sms-webhook-server.js",
    "webhook": "node sms-webhook-server.js"
  },
  "keywords": [
    "openclaw",
    "sms",
    "google-messages",
    "rcs",
    "automation",
    "browser"
  ],
  "author": "OpenClaw",
  "license": "Apache-2.0",
  "repository": {
    "type": "git",
    "url": "https://github.com/openclaw/google-messages-skill.git"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### scripts/start-webhook.sh

```shell
#!/usr/bin/env bash
# Start the SMS webhook server
#
# Usage: ./start-webhook.sh
#
# Environment variables (set before running):
#   SMS_NOTIFICATION_TARGET  - Where to send notifications (e.g., "telegram:123456")
#   SMS_NOTIFICATION_CHANNEL - Channel type (default: telegram)
#   SMS_WEBHOOK_PORT         - Port to listen on (default: 19888)

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

# Check for node
if ! command -v node &> /dev/null; then
    echo "Error: node is not installed"
    exit 1
fi

# Check for openclaw (needed for forwarding)
if ! command -v openclaw &> /dev/null; then
    echo "Warning: openclaw CLI not found - forwarding will fail"
fi

# Check for required environment
if [ -z "$SMS_NOTIFICATION_TARGET" ]; then
    echo "Warning: SMS_NOTIFICATION_TARGET not set"
    echo "Notifications will be logged but not forwarded"
    echo ""
    echo "Set it like:"
    echo "  export SMS_NOTIFICATION_TARGET='telegram:123456789'"
    echo ""
fi

cd "$SCRIPT_DIR"
exec node sms-webhook-server.js
```

### sms-observer.js

```javascript
/**
 * MutationObserver script to detect new SMS messages in Google Messages web.
 * Inject this into the messages.google.com page via browser automation.
 * 
 * Configuration:
 *   Set WEBHOOK_URL below or pass via query param when injecting.
 * 
 * Usage:
 *   1. Load messages.google.com in browser
 *   2. Inject this script via browser evaluate
 *   3. Script watches for new messages and POSTs to webhook
 * 
 * Debug:
 *   Access window._smsObserver in browser console for debugging.
 */

(function(config) {
  // Configuration
  const WEBHOOK_URL = config?.webhookUrl || 'http://127.0.0.1:19888/sms-inbound';
  const CHECK_INTERVAL = config?.checkInterval || 2000; // ms between polls
  const DEBUG = config?.debug || false;
  
  // State
  let lastSeenMessages = new Map(); // contact -> { preview, time }
  let initialized = false;
  let observerAttached = false;
  
  function log(...args) {
    if (DEBUG || args[0]?.startsWith?.('New message')) {
      console.log('[SMS Observer]', ...args);
    }
  }
  
  function logAlways(...args) {
    console.log('[SMS Observer]', ...args);
  }
  
  /**
   * Extract conversation data from the DOM
   */
  function getConversations() {
    const convos = [];
    const items = document.querySelectorAll(
      'mws-conversation-list-item, ' +
      '[data-e2e-conversation], ' +
      '[role="option"]'
    );
    
    items.forEach((item, i) => {
      // Try multiple selectors for each element
      const nameEl = item.querySelector(
        'h2, ' +
        '[data-e2e-conversation-name], ' +
        '.name, ' +
        '[class*="conversation-name"]'
      );
      
      const previewEl = item.querySelector(
        '[data-e2e-conversation-snippet], ' +
        '.snippet, ' +
        '[class*="snippet"], ' +
        '[class*="preview"]'
      );
      
      const timeEl = item.querySelector(
        '[data-e2e-conversation-timestamp], ' +
        '.timestamp, ' +
        'time, ' +
        '[class*="timestamp"]'
      );
      
      const unreadEl = item.querySelector(
        '.unread-count, ' +
        '[data-e2e-unread], ' +
        '.unread, ' +
        '[class*="unread"]'
      );
      
      // Extract preview text
      let preview = '';
      if (previewEl) {
        preview = previewEl.innerText || previewEl.textContent || '';
      }
      
      // Fallback: look for div with message-like content
      if (!preview) {
        const allDivs = item.querySelectorAll('div');
        for (const div of allDivs) {
          const text = div.innerText?.trim();
          if (text && 
              text.length > 5 && 
              text.length < 200 && 
              text !== nameEl?.innerText?.trim()) {
            preview = text;
            break;
          }
        }
      }
      
      convos.push({
        index: i,
        contact: nameEl?.innerText?.trim() || 'Unknown',
        preview: preview.trim().substring(0, 150),
        time: timeEl?.innerText?.trim() || '',
        hasUnread: !!unreadEl || 
                   item.classList.contains('unread') || 
                   item.querySelector('.unread') !== null
      });
    });
    
    return convos;
  }
  
  /**
   * Check for new messages and notify webhook
   */
  function checkForNewMessages() {
    const conversations = getConversations();
    
    if (!initialized) {
      // First run - just record state, don't notify
      conversations.forEach(c => {
        lastSeenMessages.set(c.contact, { preview: c.preview, time: c.time });
      });
      initialized = true;
      logAlways('Initialized with', conversations.length, 'conversations');
      return;
    }
    
    // Check for new or changed messages
    conversations.forEach(c => {
      const lastSeen = lastSeenMessages.get(c.contact);
      
      // Detect new incoming message
      const isNewMessage = !lastSeen || 
        (lastSeen.preview !== c.preview && c.preview);
      const isIncoming = c.preview && !c.preview.startsWith('You:');
      
      if (isNewMessage && isIncoming) {
        logAlways('New message detected:', c.contact, '-', c.preview.substring(0, 50));
        
        // POST to webhook
        fetch(WEBHOOK_URL, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            contact: c.contact,
            preview: c.preview,
            time: c.time,
            timestamp: Date.now(),
            hasUnread: c.hasUnread
          })
        }).then(r => {
          if (r.ok) log('Webhook notified');
          else logAlways('Webhook returned', r.status);
        }).catch(e => {
          logAlways('Webhook error:', e.message);
        });
      }
      
      // Update tracked state
      lastSeenMessages.set(c.contact, { preview: c.preview, time: c.time });
    });
  }
  
  /**
   * Set up MutationObserver on the conversation list
   */
  function setupObserver() {
    if (observerAttached) {
      log('Observer already attached');
      return;
    }
    
    // Try multiple selectors for the conversation container
    const target = document.querySelector(
      'mws-conversations-list, ' +
      '[data-e2e-conversation-list], ' +
      'nav[role="navigation"], ' +
      'main'
    );
    
    if (!target) {
      log('Conversation list not found, retrying in 2s...');
      setTimeout(setupObserver, 2000);
      return;
    }
    
    const observer = new MutationObserver((mutations) => {
      // Debounce - wait for DOM to settle
      clearTimeout(window._smsObserverTimeout);
      window._smsObserverTimeout = setTimeout(checkForNewMessages, 500);
    });
    
    observer.observe(target, {
      childList: true,
      subtree: true,
      characterData: true,
      attributes: true,
      attributeFilter: ['class'] // Catch unread state changes
    });
    
    observerAttached = true;
    logAlways('MutationObserver attached to', target.tagName);
    
    // Initial check
    checkForNewMessages();
    
    // Backup polling (in case mutations are missed)
    setInterval(checkForNewMessages, CHECK_INTERVAL);
  }
  
  // Start
  logAlways('Starting SMS observer...');
  logAlways('Webhook URL:', WEBHOOK_URL);
  
  if (document.readyState === 'complete') {
    setupObserver();
  } else {
    window.addEventListener('load', setupObserver);
  }
  
  // Expose API for debugging and management
  window._smsObserver = {
    check: checkForNewMessages,
    getConversations,
    lastSeen: lastSeenMessages,
    config: { WEBHOOK_URL, CHECK_INTERVAL, DEBUG },
    reinit: () => {
      initialized = false;
      lastSeenMessages.clear();
      checkForNewMessages();
    }
  };
  
  logAlways('SMS Observer loaded. Access window._smsObserver for debugging.');
  
  return 'SMS Observer injected successfully';
  
// Pass config object when evaluating, or use defaults
})(typeof __SMS_OBSERVER_CONFIG__ !== 'undefined' ? __SMS_OBSERVER_CONFIG__ : {});
```

### sms-webhook-server.js

```javascript
#!/usr/bin/env node
/**
 * Webhook server to receive SMS notifications from Google Messages
 * browser MutationObserver and forward to OpenClaw channels.
 * 
 * Usage:
 *   node sms-webhook-server.js
 * 
 * Environment variables:
 *   SMS_WEBHOOK_PORT        - Port to listen on (default: 19888)
 *   SMS_NOTIFICATION_TARGET - OpenClaw target (e.g., "telegram:123456789")
 *   SMS_NOTIFICATION_CHANNEL - Channel type (e.g., "telegram", "whatsapp")
 * 
 * Or edit the constants below.
 */

const http = require('http');
const { execSync } = require('child_process');

// Configuration - edit these or use environment variables
const PORT = process.env.SMS_WEBHOOK_PORT || 19888;
const NOTIFICATION_TARGET = process.env.SMS_NOTIFICATION_TARGET || ''; // e.g., 'telegram:123456789'
const NOTIFICATION_CHANNEL = process.env.SMS_NOTIFICATION_CHANNEL || 'telegram';

// Rate limiting to prevent spam
const rateLimitMap = new Map();
const RATE_LIMIT_MS = 5000; // Minimum ms between notifications for same contact

function shouldNotify(contact) {
  const now = Date.now();
  const lastNotified = rateLimitMap.get(contact) || 0;
  
  if (now - lastNotified < RATE_LIMIT_MS) {
    return false;
  }
  
  rateLimitMap.set(contact, now);
  return true;
}

function forwardToOpenClaw(data) {
  if (!NOTIFICATION_TARGET) {
    console.log('⚠️  No NOTIFICATION_TARGET configured, skipping forward');
    return;
  }
  
  const msg = `📱 SMS from ${data.contact || 'Unknown'}: ${data.preview || data.message || '(no content)'}`;
  
  try {
    const cmd = `openclaw message send -t "${NOTIFICATION_TARGET}" --channel ${NOTIFICATION_CHANNEL} -m "${msg.replace(/"/g, '\\"').replace(/\n/g, ' ')}"`;
    execSync(cmd, { timeout: 15000, stdio: 'pipe' });
    console.log('✅ Forwarded to', NOTIFICATION_CHANNEL);
  } catch (e) {
    console.error('❌ Failed to forward:', e.message);
  }
}

const server = http.createServer((req, res) => {
  // CORS headers for browser fetch
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'POST, GET, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type');
  
  if (req.method === 'OPTIONS') {
    res.writeHead(204);
    res.end();
    return;
  }
  
  if (req.method === 'POST' && req.url === '/sms-inbound') {
    let body = '';
    req.on('data', chunk => body += chunk);
    req.on('end', () => {
      try {
        const data = JSON.parse(body);
        console.log('\n📱 New SMS:', JSON.stringify(data, null, 2));
        
        // Rate limit check
        if (!shouldNotify(data.contact)) {
          console.log('⏱️  Rate limited, skipping notification');
          res.writeHead(200, { 'Content-Type': 'application/json' });
          res.end(JSON.stringify({ ok: true, rateLimited: true }));
          return;
        }
        
        // Forward to OpenClaw
        forwardToOpenClaw(data);
        
        res.writeHead(200, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify({ ok: true }));
      } catch (e) {
        console.error('Parse error:', e);
        res.writeHead(400, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify({ error: 'Invalid JSON' }));
      }
    });
  } else if (req.method === 'GET' && req.url === '/health') {
    res.writeHead(200, { 'Content-Type': 'text/plain' });
    res.end('ok');
  } else if (req.method === 'GET' && req.url === '/config') {
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({
      port: PORT,
      notificationTarget: NOTIFICATION_TARGET ? '(configured)' : '(not set)',
      notificationChannel: NOTIFICATION_CHANNEL
    }));
  } else {
    res.writeHead(404, { 'Content-Type': 'text/plain' });
    res.end('Not found');
  }
});

server.listen(PORT, '127.0.0.1', () => {
  console.log(`🎧 SMS webhook server listening on http://127.0.0.1:${PORT}`);
  console.log('');
  console.log('Endpoints:');
  console.log('  POST /sms-inbound  - Receive SMS notifications');
  console.log('  GET  /health       - Health check');
  console.log('  GET  /config       - Show configuration');
  console.log('');
  console.log('Configuration:');
  console.log(`  Target:  ${NOTIFICATION_TARGET || '(not set - notifications disabled)'}`);
  console.log(`  Channel: ${NOTIFICATION_CHANNEL}`);
  console.log('');
  if (!NOTIFICATION_TARGET) {
    console.log('⚠️  Set SMS_NOTIFICATION_TARGET environment variable to enable forwarding');
    console.log('   Example: SMS_NOTIFICATION_TARGET="telegram:123456789" node sms-webhook-server.js');
  }
});
```

