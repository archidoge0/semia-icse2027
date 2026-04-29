---
name: Linkfuse
description: Create a Linkfuse affiliate short link from any URL. Trigger this skill when the user wants to create a Linkfuse link, shorten an affiliate URL, or says "/linkfuse". Requires LINKFUSE_TOKEN environment variable.
compatibility: Requires Node.js 18+, network access and valid Linkfuse API key
metadata:
  source: https://www.linkfuse.net
  clawdbot:
    emoji: 🧠
    requires:
      env:
        - LINKFUSE_TOKEN
  env:
    - name: LINKFUSE_TOKEN
      required: true
      description: Bearer token from https://app.linkfuse.net/user/external-token
---
# Linkfuse Skill

Creates an affiliate short link via the Linkfuse REST API — same API used by the Chrome and Firefox extensions.

## Trigger Conditions

Use this skill when the user:
- Says `/linkfuse [url]`
- Asks to "create a Linkfuse link" for a URL
- Wants to shorten an affiliate/Amazon URL via Linkfuse

## Authentication

This skill reads the Bearer token exclusively from the `LINKFUSE_TOKEN` environment variable. If it is not set, tell the user:

> `LINKFUSE_TOKEN` is not set. Get your token from `https://app.linkfuse.net/user/external-token` and add it to your environment:
> ```
> export LINKFUSE_TOKEN=your_token_here
> ```
> Then retry.

Do not proceed without a token.

## Workflow

### Step 1 — Get the URL

If the user did not provide a URL, ask for one before proceeding.

### Step 2 — Create the link

```bash
node scripts/create-link.js --url "<url>"
```

- **Exit 0**: stdout contains JSON `{ "url": "...", "title": "..." }` — proceed to Step 3.
- **Exit 2 (Unauthorized)**: Tell the user their `LINKFUSE_TOKEN` is invalid or expired and they should update it.
- **Exit 1**: Display the stderr error message to the user.

### Step 3 — Display result

Show the user:
```
✓ Link created: <short-url>
  Title: <title>
```

Offer to copy the short URL to the clipboard:
```bash
echo -n "<short-url>" | xclip -selection clipboard 2>/dev/null || echo -n "<short-url>" | pbcopy 2>/dev/null || true
```

## Notes

- `allowRecycle: true` is sent with every request — if the same URL was shortened before, the existing link is returned rather than creating a duplicate.
- The `X-API-CLIENT: claude-skill` header identifies this client to the server.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "oliverw",
  "slug": "linkfuse",
  "displayName": "Linkfuse",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1771511737738,
    "commit": "https://github.com/openclaw/skills/commit/7d2a94676cd88fc9148b0dd55827af6ab73a019d"
  },
  "history": []
}
```

### scripts/config.js

```javascript
'use strict';

module.exports = {
  endpoints: {
    createLink: 'https://app.linkfuse.net/api/v1/links',
  },
};
```

### scripts/create-link.js

```javascript
#!/usr/bin/env node
'use strict';

/**
 * create-link.js — Create a Linkfuse affiliate link
 *
 * Usage:
 *   node create-link.js --url <url>
 *
 * Requires LINKFUSE_TOKEN environment variable.
 *
 * Exit codes:
 *   0  — success, prints JSON { url, title } to stdout
 *   1  — error (missing token, network failure, API error)
 *   2  — 401 Unauthorized (token invalid or expired)
 */

const config = require('./config');

function parseArgs(argv) {
  const args = {};
  for (let i = 2; i < argv.length; i++) {
    if (argv[i] === '--url') args.url = argv[++i];
  }
  return args;
}

async function main() {
  const token = process.env.LINKFUSE_TOKEN;
  if (!token) {
    process.stderr.write('LINKFUSE_TOKEN environment variable is not set.\n');
    process.exit(1);
  }

  const { url } = parseArgs(process.argv);
  if (!url) {
    process.stderr.write('Usage: node create-link.js --url <url>\n');
    process.exit(1);
  }

  let response;
  try {
    response = await fetch(config.endpoints.createLink, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`,
        'X-API-CLIENT': 'claude-skill',
      },
      body: JSON.stringify({ url, allowRecycle: true }),
    });
  } catch (err) {
    process.stderr.write(`Network error: ${err.message}\n`);
    process.exit(1);
  }

  if (response.status === 401) {
    process.stderr.write('UNAUTHORIZED: LINKFUSE_TOKEN is invalid or expired.\n');
    process.exit(2);
  }

  if (!response.ok) {
    const body = await response.text().catch(() => '');
    process.stderr.write(`API error ${response.status}: ${body}\n`);
    process.exit(1);
  }

  const data = await response.json();
  process.stdout.write(JSON.stringify({ url: data.url, title: data.title }) + '\n');
  process.exit(0);
}

main();
```

