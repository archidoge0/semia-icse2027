---
name: whoop
description: WHOOP morning check-in (recovery/sleep/strain) with suggestions.
metadata:
  clawdbot:
    config:
      requiredEnv:
        - WHOOP_CLIENT_ID
        - WHOOP_CLIENT_SECRET
        - WHOOP_REFRESH_TOKEN
---

# whoop

WHOOP morning check-in:
- fetches your latest WHOOP data (Recovery, Sleep, Cycle/Strain)
- generates a short set of suggestions for the day

## Quick Start (User + Bot)

### What the user does (one-time)

1) Create a WHOOP app and get credentials:
- `WHOOP_CLIENT_ID`
- `WHOOP_CLIENT_SECRET`

2) In the WHOOP developer dashboard, set Redirect URL:
- `https://localhost:3000/callback`

3) Put secrets into `~/.clawdbot/.env`:

```bash
WHOOP_CLIENT_ID=...
WHOOP_CLIENT_SECRET=...
```

4) Authorize once (get refresh token):

```bash
node /home/claw/clawd/skills/whoop/bin/whoop-auth --redirect-uri https://localhost:3000/callback
```

- Open the printed URL on your phone/browser
- Tap Allow/Authorize
- Copy the `code` from the callback URL and paste it back

This writes `WHOOP_REFRESH_TOKEN=...` into `~/.clawdbot/.env`.

### What the bot does (each run)

Run:

```bash
node /home/claw/clawd/skills/whoop/bin/whoop-morning
```

Then send the output back to the user.

## Automation (daily)

Recommended: schedule with Gateway cron (daily morning).
- Command: `node /home/claw/clawd/skills/whoop/bin/whoop-morning`
- Bot should send the output as a message.

## Notes

- OAuth endpoints:
  - auth: `https://api.prod.whoop.com/oauth/oauth2/auth`
  - token: `https://api.prod.whoop.com/oauth/oauth2/token`
- Requires `offline` scope to receive refresh tokens.
- WHOOP rotates refresh tokens; the newest refresh token must be saved.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "borahm",
  "slug": "whoop",
  "displayName": "WHOOP",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769169054224,
    "commit": "https://github.com/clawdbot/skills/commit/3c294d451a2905d5728c78279f20c9018d7cd00c"
  },
  "history": []
}
```

### lib/tokens.js

```javascript
const fs = require('fs');
const path = require('path');

const CACHE_DIR = `${process.env.HOME || '/home/claw'}/.cache/whoop-morning`;
const TOKENS_PATH = path.join(CACHE_DIR, 'tokens.json');

function readTokens() {
  try {
    const raw = fs.readFileSync(TOKENS_PATH, 'utf8');
    const json = JSON.parse(raw);
    if (!json || typeof json !== 'object') return null;
    return json;
  } catch {
    return null;
  }
}

function writeTokens(tokens) {
  fs.mkdirSync(CACHE_DIR, { recursive: true });
  fs.writeFileSync(TOKENS_PATH, JSON.stringify(tokens, null, 2) + '\n');
}

function isAccessTokenValid(tokens) {
  if (!tokens?.access_token || typeof tokens.access_token !== 'string') return false;
  const expiresAtMs = tokens.expires_at_ms;
  if (typeof expiresAtMs !== 'number') return false;
  // Refresh 2 minutes early.
  return Date.now() + 120_000 < expiresAtMs;
}

module.exports = {
  readTokens,
  writeTokens,
  isAccessTokenValid,
  TOKENS_PATH,
};
```

