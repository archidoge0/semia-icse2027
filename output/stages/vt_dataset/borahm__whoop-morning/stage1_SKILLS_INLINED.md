---
name: whoop-morning
description: Check WHOOP recovery/sleep/strain each morning and send suggestions.
metadata:
  clawdbot:
    config:
      requiredEnv:
        - WHOOP_CLIENT_ID
        - WHOOP_CLIENT_SECRET
        - WHOOP_REFRESH_TOKEN
---

# whoop-morning

Morning WHOOP check-in:
- fetches your latest WHOOP data (Recovery, Sleep, Cycle/Strain)
- generates a short set of suggestions for the day

## Setup

### 1) Create WHOOP OAuth credentials

You already have:
- `WHOOP_CLIENT_ID`
- `WHOOP_CLIENT_SECRET`

Store these in `~/.clawdbot/.env`.

### 2) Authorize once (get refresh token)

Run:

```bash
/home/claw/clawd/skills/whoop-morning/bin/whoop-auth --scopes offline read:recovery read:sleep read:cycles read:profile
```

This prints an authorization URL.
Open it in your browser, approve, and paste the `code` back into the terminal.

The script will exchange it for tokens and write `WHOOP_REFRESH_TOKEN=...` to `~/.clawdbot/.env`.

### 3) Run the morning report

```bash
/home/claw/clawd/skills/whoop-morning/bin/whoop-morning
```

## Automation

Recommended: schedule with Gateway cron (daily, morning).
The cron job should run `whoop-morning` and send its output as a message.

## Notes

- This skill uses WHOOP OAuth2:
  - auth URL: `https://api.prod.whoop.com/oauth/oauth2/auth`
  - token URL: `https://api.prod.whoop.com/oauth/oauth2/token`
- WHOOP rotates refresh tokens; avoid running multiple refreshes in parallel.
- API availability/fields can change; if WHOOP returns 401/400 during token refresh, re-run `whoop-auth`.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "borahm",
  "slug": "whoop-morning",
  "displayName": "WHOOP Morning",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1769169068876,
    "commit": "https://github.com/clawdbot/skills/commit/15d172a2837bdddf9b734a620213af00b693c55d"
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

