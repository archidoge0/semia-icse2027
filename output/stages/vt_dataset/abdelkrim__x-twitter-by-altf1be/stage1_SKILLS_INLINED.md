---
name: x-twitter-by-altf1be
description: "Post tweets, threads, and media to X/Twitter via API v2 — secure OAuth 1.0a, no external npm dependencies."
homepage: https://github.com/ALT-F1-OpenClaw/openclaw-skill-x-twitter
metadata:
  {"openclaw": {"emoji": "🐦", "requires": {"env": ["X_CONSUMER_KEY", "X_CONSUMER_SECRET", "X_ACCESS_TOKEN", "X_ACCESS_TOKEN_SECRET"]}, "primaryEnv": "X_CONSUMER_KEY"}}
---

# X/Twitter by @altf1be

Post tweets, threads, and media to X/Twitter via the X API v2 with secure OAuth 1.0a signing.

## Setup

1. Get API keys from https://developer.x.com
2. Set environment variables (or create `.env` in `{baseDir}`):

```
X_CONSUMER_KEY=your-api-key
X_CONSUMER_SECRET=your-api-secret
X_ACCESS_TOKEN=your-access-token
X_ACCESS_TOKEN_SECRET=your-access-token-secret
```

3. Install dependencies: `cd {baseDir} && npm install`

## Commands

```bash
# Verify connection
node {baseDir}/scripts/xpost.mjs verify

# Post a tweet
node {baseDir}/scripts/xpost.mjs tweet "Hello from OpenClaw! 🦞"

# Post with image
node {baseDir}/scripts/xpost.mjs tweet "Check this out!" --media ./screenshot.png

# Reply to a tweet
node {baseDir}/scripts/xpost.mjs tweet "Great point!" --reply 1234567890

# Post a thread (inline)
node {baseDir}/scripts/xpost.mjs thread "First tweet" "Second tweet" "Third tweet"

# Post a thread (from file, tweets separated by ---)
node {baseDir}/scripts/xpost.mjs thread --file ./thread.md
```

## Thread file format

Create a file with tweets separated by `---`:

```
🚀 Announcing something cool!
---
Here's why it matters...
---
Check it out: https://example.com
#OpenSource #AI
```

## Security

- OAuth 1.0a user context signing (no app-only auth for write operations)
- No credentials printed to stdout
- API calls use pure Node.js `fetch` + built-in `node:crypto` (no third-party HTTP or OAuth libraries)
- Minimal dependencies: only `commander` (CLI framework) and `dotenv` (env loading)

## Author

Abdelkrim BOUJRAF — [ALT-F1 SRL](https://www.alt-f1.be), Brussels 🇧🇪
X: [@altf1be](https://x.com/altf1be)

## [Additional Markdown]

### README.md

# openclaw-skill-x-twitter

OpenClaw skill for X/Twitter — post tweets, threads, and media via X API v2.

## Features

- **Post tweets** — text with optional image attachment
- **Post threads** — multi-tweet threads from inline args or file
- **Reply to tweets** — respond to specific tweets
- **Verify connection** — check API credentials and account info

## Prerequisites

- Node.js 18+
- X/Twitter developer account with Free tier (or higher)
- API keys (Bearer Token, Consumer Key/Secret, Access Token/Secret)

## Setup

```bash
cd openclaw-skill-x-twitter
npm install

cp .env.example .env
# Edit .env with your X API credentials

# Verify connection
node scripts/xpost.mjs verify
```

## Usage

```bash
# Post a tweet
node scripts/xpost.mjs tweet "Hello world!"

# Post with image
node scripts/xpost.mjs tweet "Check this out" --media ./image.png

# Reply to a tweet
node scripts/xpost.mjs tweet "Great post!" --reply 1234567890

# Post a thread (inline)
node scripts/xpost.mjs thread "Tweet 1" "Tweet 2" "Tweet 3"

# Post a thread (from file, separated by ---)
node scripts/xpost.mjs thread --file ./my-thread.md
```

## Usage with OpenClaw

Once installed as a skill, use natural language:

> "Tweet: Just shipped a new feature! 🚀"

> "Post this thread about our SharePoint integration"

> "Reply to that tweet saying thanks"

## License

MIT — see [LICENSE](LICENSE).

## Author

**Abdelkrim BOUJRAF**
[ALT-F1 SRL](https://www.alt-f1.be) — Brussels, Belgium


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "abdelkrim",
  "slug": "x-twitter-by-altf1be",
  "displayName": "Openclaw Skill X Twitter",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771892379255,
    "commit": "https://github.com/openclaw/skills/commit/d2ee7e33b6b50112b86ee6d1120104b4a27d1c24"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "openclaw-skill-x-twitter",
  "version": "1.0.0",
  "description": "OpenClaw skill for X/Twitter — post tweets, threads, and media via X API v2",
  "type": "module",
  "bin": {
    "xpost": "./scripts/xpost.mjs"
  },
  "scripts": {
    "start": "node scripts/xpost.mjs",
    "help": "node scripts/xpost.mjs --help"
  },
  "keywords": [
    "openclaw",
    "twitter",
    "x",
    "tweet",
    "social-media",
    "ai-skill"
  ],
  "author": "Abdelkrim BOUJRAF <abdelkrim@alt-f1.be> (https://www.alt-f1.be)",
  "license": "MIT",
  "homepage": "https://www.alt-f1.be",
  "repository": {
    "type": "git",
    "url": "https://github.com/ALT-F1-OpenClaw/openclaw-skill-x-twitter.git"
  },
  "dependencies": {
    "commander": "^12.0.0",
    "dotenv": "^16.0.0"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### scripts/xpost.mjs

```
#!/usr/bin/env node

/**
 * OpenClaw X/Twitter Skill — CLI for posting tweets, threads, and media via X API v2.
 *
 * @author Abdelkrim BOUJRAF <abdelkrim@alt-f1.be>
 * @license MIT
 * @see https://www.alt-f1.be
 */

import { readFileSync, statSync } from 'node:fs';
import { basename } from 'node:path';
import { createHmac, randomBytes } from 'node:crypto';
import { config } from 'dotenv';
import { Command } from 'commander';

// ── Config ──────────────────────────────────────────────────────────────────

config();

let _cfg;
function getCfg() {
  if (!_cfg) {
    _cfg = {
      consumerKey:      env('X_CONSUMER_KEY'),
      consumerSecret:   env('X_CONSUMER_SECRET'),
      accessToken:      env('X_ACCESS_TOKEN'),
      accessTokenSecret: env('X_ACCESS_TOKEN_SECRET'),
    };
  }
  return _cfg;
}

function env(key) {
  const v = process.env[key];
  if (!v) {
    console.error(`ERROR: Missing required env var ${key}. See .env.example`);
    process.exit(1);
  }
  return v;
}

// ── OAuth 1.0a signing ──────────────────────────────────────────────────────

function oauthSign(method, url, params = {}) {
  const cfg = getCfg();
  const timestamp = Math.floor(Date.now() / 1000).toString();
  const nonce = randomBytes(16).toString('hex');

  const oauthParams = {
    oauth_consumer_key: cfg.consumerKey,
    oauth_nonce: nonce,
    oauth_signature_method: 'HMAC-SHA1',
    oauth_timestamp: timestamp,
    oauth_token: cfg.accessToken,
    oauth_version: '1.0',
  };

  // Combine oauth params + request params for signature base
  const allParams = { ...oauthParams, ...params };
  const paramString = Object.keys(allParams)
    .sort()
    .map(k => `${encodeRFC3986(k)}=${encodeRFC3986(allParams[k])}`)
    .join('&');

  const signatureBase = [
    method.toUpperCase(),
    encodeRFC3986(url),
    encodeRFC3986(paramString),
  ].join('&');

  const signingKey = `${encodeRFC3986(cfg.consumerSecret)}&${encodeRFC3986(cfg.accessTokenSecret)}`;
  const signature = createHmac('sha1', signingKey)
    .update(signatureBase)
    .digest('base64');

  oauthParams.oauth_signature = signature;

  const authHeader = 'OAuth ' + Object.keys(oauthParams)
    .sort()
    .map(k => `${encodeRFC3986(k)}="${encodeRFC3986(oauthParams[k])}"`)
    .join(', ');

  return authHeader;
}

function encodeRFC3986(str) {
  return encodeURIComponent(String(str))
    .replace(/!/g, '%21')
    .replace(/\*/g, '%2A')
    .replace(/'/g, '%27')
    .replace(/\(/g, '%28')
    .replace(/\)/g, '%29');
}

// ── API helpers ─────────────────────────────────────────────────────────────

const API_BASE = 'https://api.x.com/2';
const UPLOAD_BASE = 'https://upload.twitter.com/1.1';

async function apiRequest(method, url, body = null, useOAuth1 = true) {
  const headers = { 'Content-Type': 'application/json' };

  if (useOAuth1) {
    headers['Authorization'] = oauthSign(method, url);
  } else {
    headers['Authorization'] = `Bearer ${getCfg().bearerToken}`;
  }

  const opts = { method, headers };
  if (body) opts.body = JSON.stringify(body);

  const resp = await fetch(url, opts);
  const text = await resp.text();

  let data;
  try { data = JSON.parse(text); } catch { data = text; }

  if (!resp.ok) {
    const errMsg = data?.detail || data?.errors?.[0]?.message || data?.title || text;
    throw new Error(`X API ${resp.status}: ${errMsg}`);
  }

  return data;
}

async function uploadMedia(filePath) {
  const cfg = getCfg();
  const fileBuffer = readFileSync(filePath);
  const stat = statSync(filePath);
  const filename = basename(filePath);

  if (stat.size > 5 * 1024 * 1024) {
    throw new Error(`File too large (${(stat.size / 1048576).toFixed(1)} MB > 5 MB limit for images)`);
  }

  // Determine MIME type
  const ext = filename.toLowerCase().split('.').pop();
  const mimeMap = {
    jpg: 'image/jpeg', jpeg: 'image/jpeg', png: 'image/png',
    gif: 'image/gif', webp: 'image/webp', mp4: 'video/mp4',
  };
  const mimeType = mimeMap[ext] || 'application/octet-stream';

  // Use v1.1 media upload (multipart form)
  const url = `${UPLOAD_BASE}/media/upload.json`;

  const boundary = '----OpenClawBoundary' + randomBytes(8).toString('hex');
  const bodyParts = [];

  // media_data field (base64)
  bodyParts.push(`--${boundary}\r\n`);
  bodyParts.push(`Content-Disposition: form-data; name="media_data"\r\n\r\n`);
  bodyParts.push(fileBuffer.toString('base64'));
  bodyParts.push('\r\n');

  // media_category
  const category = mimeType.startsWith('video') ? 'tweet_video' : 'tweet_image';
  bodyParts.push(`--${boundary}\r\n`);
  bodyParts.push(`Content-Disposition: form-data; name="media_category"\r\n\r\n`);
  bodyParts.push(category);
  bodyParts.push('\r\n');

  bodyParts.push(`--${boundary}--\r\n`);

  const fullBody = bodyParts.join('');

  const authHeader = oauthSign('POST', url);

  const resp = await fetch(url, {
    method: 'POST',
    headers: {
      'Authorization': authHeader,
      'Content-Type': `multipart/form-data; boundary=${boundary}`,
    },
    body: fullBody,
  });

  const text = await resp.text();
  let data;
  try { data = JSON.parse(text); } catch { data = text; }

  if (!resp.ok) {
    throw new Error(`Media upload failed (${resp.status}): ${JSON.stringify(data)}`);
  }

  return data.media_id_string;
}

// ── Commands ────────────────────────────────────────────────────────────────

async function cmdTweet(text, options) {
  const body = { text };

  // Handle media
  if (options.media) {
    const mediaId = await uploadMedia(options.media);
    body.media = { media_ids: [mediaId] };
    console.log(`📎 Media uploaded (ID: ${mediaId})`);
  }

  // Handle reply
  if (options.reply) {
    body.reply = { in_reply_to_tweet_id: options.reply };
  }

  const result = await apiRequest('POST', `${API_BASE}/tweets`, body);
  const tweetId = result.data?.id;
  console.log(`✅ Tweet posted!`);
  console.log(`   ID: ${tweetId}`);
  console.log(`   URL: https://x.com/i/status/${tweetId}`);
  return tweetId;
}

async function cmdThread(options) {
  let tweets;

  if (options.file) {
    const content = readFileSync(options.file, 'utf-8');
    tweets = content.split(/\n---\n/).map(t => t.trim()).filter(Boolean);
  } else if (options.tweets) {
    tweets = options.tweets;
  } else {
    console.error('ERROR: Provide --file or tweets as arguments');
    process.exit(1);
  }

  if (tweets.length === 0) {
    console.error('ERROR: No tweets to post');
    process.exit(1);
  }

  if (tweets.length > 25) {
    console.error(`ERROR: Thread too long (${tweets.length} tweets, max 25)`);
    process.exit(1);
  }

  console.log(`🧵 Posting thread (${tweets.length} tweets)...\n`);

  let previousId = null;
  const postedIds = [];

  for (let i = 0; i < tweets.length; i++) {
    const body = { text: tweets[i] };
    if (previousId) {
      body.reply = { in_reply_to_tweet_id: previousId };
    }

    const result = await apiRequest('POST', `${API_BASE}/tweets`, body);
    previousId = result.data?.id;
    postedIds.push(previousId);
    console.log(`  ${i + 1}/${tweets.length} ✅ https://x.com/i/status/${previousId}`);
  }

  console.log(`\n🧵 Thread posted! First tweet: https://x.com/i/status/${postedIds[0]}`);
}

async function cmdVerify() {
  const url = `${API_BASE}/users/me`;
  const headers = {
    'Authorization': oauthSign('GET', url),
  };
  const resp = await fetch(url, { headers });
  const text = await resp.text();
  let result;
  try { result = JSON.parse(text); } catch { throw new Error(text); }
  if (!resp.ok) throw new Error(`X API ${resp.status}: ${result?.detail || result?.title || text}`);
  const user = result.data;
  console.log('✅ Connection verified!\n');
  console.log(`  Name:     ${user.name}`);
  console.log(`  Handle:   @${user.username}`);
  console.log(`  ID:       ${user.id}`);
}

// ── CLI ─────────────────────────────────────────────────────────────────────

const program = new Command();

program
  .name('xpost')
  .description('OpenClaw X/Twitter Skill — post tweets, threads, and media')
  .version('0.1.0');

program
  .command('tweet')
  .description('Post a tweet')
  .argument('<text>', 'Tweet text (max 280 chars)')
  .option('-m, --media <file>', 'Attach image (jpg/png/gif/webp, max 5MB)')
  .option('-r, --reply <tweet_id>', 'Reply to a tweet')
  .action(wrap(cmdTweet));

program
  .command('thread')
  .description('Post a thread (multiple tweets)')
  .argument('[tweets...]', 'Tweet texts (each becomes a tweet in the thread)')
  .option('-f, --file <file>', 'File with tweets separated by ---')
  .action(wrap(async (tweets, options) => {
    options.tweets = tweets.length > 0 ? tweets : null;
    await cmdThread(options);
  }));

program
  .command('verify')
  .description('Verify API connection and show account info')
  .action(wrap(cmdVerify));

function wrap(fn) {
  return async (...args) => {
    try {
      await fn(...args);
    } catch (err) {
      console.error(`ERROR: ${err.message}`);
      process.exit(1);
    }
  };
}

program.parse();
```

