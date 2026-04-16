---
name: wip-x
version: 1.0.1
description: X Platform API. Read posts, search tweets, post, upload media.
homepage: https://github.com/wipcomputer/wip-x
metadata:
  category: social,api
  api_base: https://api.x.com/2
  capabilities:
    - api
    - fetch-posts
    - search-tweets
    - bookmarks
    - post-tweets
    - upload-media
  dependencies:
    - "@xdevplatform/xdk"
  interface: REST
openclaw:
  emoji: "🐦"
  install:
    env:
      - X_BEARER_TOKEN
      - X_API_KEY
      - X_API_SECRET
      - X_ACCESS_TOKEN
      - X_ACCESS_TOKEN_SECRET
author:
  name: Parker Todd Brooks
---

# wip-x

X Platform API. Sensor (read) + Actuator (write). All X Platform functions in one tool.

## When to Use This Skill

### Sensor: Read

**Use fetch_post for:**
- Getting the full content of a specific tweet by URL or ID
- Reading replies, quotes, engagement metrics
- Extracting tweet data for processing

**Use search_recent for:**
- Finding tweets matching a query (last 7 days)
- Searching by hashtags, mentions, or keywords
- Getting raw tweet data (not AI-summarized... use wip-grok search_x for that)

**Use get_bookmarks for:**
- Reading the user's bookmarked tweets
- Reviewing saved content

**Use get_user for:**
- Looking up a user's profile, bio, follower count
- Checking if an account exists

### Actuator: Write

**Use post_tweet for:**
- Posting new tweets
- Replying to existing tweets
- Quote-tweeting with commentary
- Posting with images or video (upload first)

**Use upload_media for:**
- Uploading images (PNG, JPG, GIF, WebP)
- Uploading video (MP4)
- Getting media IDs for use in post_tweet

**Use delete_tweet for:**
- Removing a previously posted tweet

**Use bookmark_post for:**
- Saving a tweet for later

### Do NOT Use For

- AI-powered search summarization (use wip-grok search_web or search_x instead)
- Image generation (use wip-grok generate_image)
- Video generation (use wip-grok generate_video)
- Trending topic analysis (use wip-grok search_x for AI-summarized trends)

## API Reference

### fetch_post(options)

```javascript
const result = await fetch_post({ id_or_url: 'https://x.com/user/status/123' });
// result: { data, includes, errors }
```

Options: id_or_url (required). Accepts tweet ID or full URL.

### search_recent(options)

```javascript
const result = await search_recent({ query: 'AI agents', max_results: 20 });
// result: { data, includes, meta, errors }
```

Options: query (required), max_results (10-100), start_time, end_time, sort_order

### get_bookmarks(options)

```javascript
const result = await get_bookmarks({ max_results: 20 });
```

Options: max_results, pagination_token. Requires OAuth.

### get_user(options)

```javascript
const result = await get_user({ username_or_id: 'parkertoddbrooks' });
```

Options: username_or_id (required). Accepts username (with or without @) or numeric ID.

### post_tweet(options)

```javascript
const result = await post_tweet({ text: 'Hello world', reply_to: '123', media_ids: ['456'] });
// result: { data: { id, text }, errors }
```

Options: text (required), reply_to, media_ids, quote_tweet_id. Requires OAuth.

### upload_media(options)

```javascript
const result = await upload_media({ file_path: './photo.jpg' });
// result: { data: { id }, errors }
```

Options: file_path (required), media_type (auto-detected), media_data (base64 alternative)

### delete_tweet(options)

```javascript
const result = await delete_tweet({ id: '123456' });
```

Options: id (required). Requires OAuth.

## Troubleshooting

### "X Platform API credentials not found"
Set X_BEARER_TOKEN for read-only, or all four OAuth tokens for read+write.
1Password: vault "Agent Secrets", item "X Platform API".

### "Could not resolve authenticated user ID"
Bookmarks and write operations need OAuth 1.0a (all four tokens), not just bearer token.

### 403 Forbidden on post/delete
Your app needs "Read and Write" permissions in the X Developer Portal. Check at https://developer.x.com/en/portal/dashboard

### Rate limits
X API v2 has per-endpoint rate limits. The SDK handles rate limit headers automatically. If you hit limits, back off and retry.

## API Documentation

- X API v2: https://docs.x.com/x-api
- XDK SDK: https://github.com/xdevplatform/xdk
- Authentication: https://docs.x.com/resources/authentication

## [Additional Markdown]

### CHANGELOG.md

# Changelog


## 1.0.1 (2026-02-21)

Release.

## 1.0.0 (2026-02-20)

Initial release. X Platform API wrapper built on @xdevplatform/xdk.

### Sensor (Read)
- `fetch_post` ... fetch a single post by ID or URL
- `search_recent` ... search recent tweets (last 7 days)
- `get_bookmarks` ... get authenticated user's bookmarks
- `get_user` ... get user profile by username or ID
- `get_me` ... get authenticated user's profile

### Actuator (Write)
- `post_tweet` ... post a new tweet (with optional reply, quote, media)
- `delete_tweet` ... delete a tweet by ID
- `bookmark_post` ... bookmark a post
- `unbookmark_post` ... remove a bookmark
- `upload_media` ... upload image/video/gif for tweets

### Interfaces
- CLI (`wip-x`)
- MCP server (7 tools)
- ES module (importable)
- SKILL.md (agent instructions)

Built on @xdevplatform/xdk v0.4.0 (official X TypeScript SDK, MIT, zero transitive deps).

### README.md

###### WIP Computer
# wip-x

X Platform API. Read posts, search tweets, post, upload media.

Built on the official [@xdevplatform/xdk](https://github.com/xdevplatform/xdk) TypeScript SDK (v0.4.0, MIT, zero transitive deps).

Four interfaces: CLI, Module, MCP Server, Skill.

## Install

Open your AI coding tool and say:

```
Clone wipcomputer/wip-x and read the README and SKILL.md.
Then explain to me:
1. What is this tool?
2. What does it do?
3. What would it change or fix in our current system?

Then ask me if I have more questions, or if I want you to integrate it into our system.
```

Your agent will read the repo, explain the tool, and walk you through integration interactively.

### Authentication

The tool resolves credentials automatically:

1. **1Password** (preferred) ... vault "Agent Secrets", item "X Platform API"
2. **Environment variables** ... as a fallback

**Read-only** (fetch posts, search, user lookup):
```bash
export X_BEARER_TOKEN="your-bearer-token"
```

**Read + Write** (post tweets, bookmarks, upload media):
```bash
export X_API_KEY="your-api-key"
export X_API_SECRET="your-api-secret"
export X_ACCESS_TOKEN="your-access-token"
export X_ACCESS_TOKEN_SECRET="your-access-token-secret"
```

Get credentials at https://developer.x.com/en/portal/dashboard

## Usage

### CLI

```bash
# Sensor (read)
wip-x fetch https://x.com/parkertoddbrooks/status/123456
wip-x search "AI agents" --max=20
wip-x bookmarks --max=10
wip-x user parkertoddbrooks
wip-x me

# Actuator (write)
wip-x post "Hello from wip-x"
wip-x post "Replying!" --reply-to=123456
wip-x post "Check this out" --media=photo.jpg
wip-x delete 123456
wip-x bookmark 123456
wip-x upload photo.jpg
```

### As a Module

```javascript
import { fetch_post, search_recent, post_tweet, get_bookmarks } from '@wipcomputer/wip-x';

// Sensor: read
const post = await fetch_post({ id_or_url: 'https://x.com/user/status/123' });
console.log(post.data.text);

const results = await search_recent({ query: 'AI agents', max_results: 10 });
for (const tweet of results.data) {
  console.log(tweet.text);
}

const bookmarks = await get_bookmarks({ max_results: 20 });

// Actuator: write
const { data } = await post_tweet({ text: 'Hello from wip-x' });
console.log(`Posted: https://x.com/i/status/${data.id}`);
```

### MCP Server

Add to your `.mcp.json`:

```json
{
  "wip-x": {
    "command": "node",
    "args": ["/path/to/wip-x/mcp-server.mjs"]
  }
}
```

Exposes 7 tools: x_fetch_post, x_search_recent, x_get_bookmarks, x_get_user, x_post_tweet, x_delete_tweet, x_upload_media.

## Functions

### Sensor (Read)

| Function | What | Auth |
|----------|------|------|
| `fetch_post` | Fetch a post by ID or URL | Bearer |
| `search_recent` | Search tweets (last 7 days) | Bearer |
| `get_bookmarks` | Get your bookmarks | OAuth |
| `get_user` | Get user profile | Bearer |
| `get_me` | Get your own profile | OAuth |

### Actuator (Write)

| Function | What | Auth |
|----------|------|------|
| `post_tweet` | Post a new tweet | OAuth |
| `delete_tweet` | Delete a tweet | OAuth |
| `bookmark_post` | Bookmark a post | OAuth |
| `unbookmark_post` | Remove a bookmark | OAuth |
| `upload_media` | Upload image/video/gif | OAuth |

**Bearer** = read-only bearer token. **OAuth** = OAuth 1.0a with all four tokens.

## wip-x vs wip-grok

| | wip-x | wip-grok |
|---|---|---|
| **API** | X Platform API (api.x.com) | xAI API (api.x.ai) |
| **Search** | Raw tweet data, exact matches | AI-powered search via Grok |
| **Read posts** | Fetch by ID, search by query | Not available |
| **Write** | Post tweets, upload media | Generate images/video |
| **Auth** | Bearer token / OAuth 1.0a | xAI API key |

Use **wip-x** to read/write on X. Use **wip-grok** for AI-powered search and media generation.

## Attribution

Built on [@xdevplatform/xdk](https://github.com/xdevplatform/xdk) v0.4.0 (official X TypeScript SDK).

---

## License

MIT

Built by Parker Todd Brooks, with Claude Code and Lēsa (OpenClaw).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "parkertoddbrooks",
  "slug": "wip-x",
  "displayName": "Wip X",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771700243074,
    "commit": "https://github.com/openclaw/skills/commit/cef13853c4bad3315662812857d911f731b20884"
  },
  "history": []
}
```

### auth.mjs

```
/**
 * wip-x/auth.mjs
 * OAuth and token management for X Platform API.
 * Resolves credentials from 1Password or environment variables.
 */

import { execSync } from 'node:child_process';

const OP_VAULT = process.env.X_OP_VAULT || 'Agent Secrets';
const OP_ITEM = process.env.X_OP_ITEM || 'X API Key - wip-01';

/**
 * Read a field from 1Password.
 * Returns null if op CLI is not available or field not found.
 */
function opRead(field) {
  try {
    const ref = `op://${OP_VAULT}/${OP_ITEM}/${field}`;
    return execSync(`op read "${ref}" 2>/dev/null`, { encoding: 'utf8' }).trim() || null;
  } catch {
    return null;
  }
}

/**
 * Resolve all available credentials.
 * Priority: environment variables first, then 1Password.
 *
 * Environment variables:
 *   X_BEARER_TOKEN       ... app-only bearer token (read operations)
 *   X_API_KEY            ... OAuth 1.0a consumer key
 *   X_API_SECRET         ... OAuth 1.0a consumer secret
 *   X_ACCESS_TOKEN       ... OAuth 1.0a access token
 *   X_ACCESS_TOKEN_SECRET ... OAuth 1.0a access token secret
 *
 * 1Password (configurable via env):
 *   X_OP_VAULT  ... vault name (default: "Agent Secrets")
 *   X_OP_ITEM   ... item name (default: "X API Key - wip-01")
 *   Fields: bearer token, api key, api secret, access token, access token secret
 */
export function resolveAuth() {
  const auth = {
    bearerToken: process.env.X_BEARER_TOKEN || opRead('bearer token'),
    apiKey: process.env.X_API_KEY || opRead('api key'),
    apiSecret: process.env.X_API_SECRET || opRead('api secret'),
    accessToken: process.env.X_ACCESS_TOKEN || opRead('access token'),
    accessTokenSecret: process.env.X_ACCESS_TOKEN_SECRET || opRead('access token secret'),
  };

  if (!auth.bearerToken && !auth.apiKey) {
    throw new Error(
      'X Platform API credentials not found.\n' +
      'Set X_BEARER_TOKEN (for read-only) or X_API_KEY + X_API_SECRET + X_ACCESS_TOKEN + X_ACCESS_TOKEN_SECRET (for read/write).\n' +
      `Or add them to 1Password: vault "${OP_VAULT}", item "${OP_ITEM}".`
    );
  }

  return auth;
}

/**
 * Build the config object for the @xdevplatform/xdk Client constructor.
 * Uses OAuth 1.0a if all four tokens are available (needed for write operations).
 * Falls back to bearer token for read-only access.
 */
export async function getClientConfig(auth) {
  if (!auth) auth = resolveAuth();

  // If we have OAuth 1.0a credentials, use them (supports read + write)
  if (auth.apiKey && auth.apiSecret && auth.accessToken && auth.accessTokenSecret) {
    const { OAuth1 } = await import('@xdevplatform/xdk');
    const oauth1 = new OAuth1({
      apiKey: auth.apiKey,
      apiSecret: auth.apiSecret,
      accessToken: auth.accessToken,
      accessTokenSecret: auth.accessTokenSecret,
    });
    return { oauth1 };
  }

  // Bearer token only (read operations)
  if (auth.bearerToken) {
    return { bearerToken: auth.bearerToken };
  }

  throw new Error('No valid auth configuration. Need bearer token or full OAuth 1.0a credentials.');
}
```

### cli.mjs

```
#!/usr/bin/env node

/**
 * wip-x/cli.mjs
 * CLI for X Platform API. Sensor (read) + Actuator (write).
 */

import {
  fetch_post,
  search_recent,
  get_bookmarks,
  get_user,
  get_me,
  post_tweet,
  delete_tweet,
  bookmark_post,
  upload_media,
} from './core.mjs';

const args = process.argv.slice(2);
const command = args[0];

function flag(name) {
  const prefix = `--${name}=`;
  const found = args.find(a => a.startsWith(prefix));
  return found ? found.slice(prefix.length) : null;
}

function usage() {
  console.log(`wip-x ... X Platform API. Sensor + Actuator.

Sensor (read):
  wip-x fetch <url_or_id>                   Fetch a single post
  wip-x search <query> [--max=10]           Search recent tweets
  wip-x bookmarks [--max=20]                Get your bookmarks
  wip-x user <username>                      Get user profile
  wip-x me                                   Get your profile

Actuator (write):
  wip-x post <text> [--reply-to=id] [--media=file] [--quote=id]
  wip-x delete <id>                          Delete a tweet
  wip-x bookmark <tweet_id>                  Bookmark a post
  wip-x upload <file>                        Upload media, get media ID`);
}

async function main() {
  if (!command || command === '--help' || command === '-h') {
    usage();
    process.exit(0);
  }

  try {
    switch (command) {
      case 'fetch': {
        const target = args[1];
        if (!target) { console.error('Usage: wip-x fetch <url_or_id>'); process.exit(1); }
        const result = await fetch_post({ id_or_url: target });
        console.log(JSON.stringify(result, null, 2));
        break;
      }

      case 'search': {
        const query = args[1];
        if (!query) { console.error('Usage: wip-x search <query>'); process.exit(1); }
        const max = flag('max') ? parseInt(flag('max'), 10) : undefined;
        const result = await search_recent({ query, max_results: max });
        if (result.data) {
          for (const tweet of result.data) {
            const author = result.includes?.users?.find(u => u.id === tweet.author_id);
            console.log(`@${author?.username || tweet.author_id}: ${tweet.text}`);
            console.log(`  ${tweet.created_at}  id:${tweet.id}`);
            console.log();
          }
          console.log(`${result.data.length} results`);
        } else {
          console.log('No results.');
        }
        break;
      }

      case 'bookmarks': {
        const max = flag('max') ? parseInt(flag('max'), 10) : undefined;
        const result = await get_bookmarks({ max_results: max });
        if (result.data) {
          for (const tweet of result.data) {
            const author = result.includes?.users?.find(u => u.id === tweet.author_id);
            console.log(`@${author?.username || tweet.author_id}: ${tweet.text}`);
            console.log(`  ${tweet.created_at}  id:${tweet.id}`);
            console.log();
          }
          console.log(`${result.data.length} bookmarks`);
        } else {
          console.log('No bookmarks.');
        }
        break;
      }

      case 'user': {
        const target = args[1];
        if (!target) { console.error('Usage: wip-x user <username>'); process.exit(1); }
        const result = await get_user({ username_or_id: target });
        if (result.data) {
          const u = result.data;
          console.log(`@${u.username} (${u.name})`);
          if (u.description) console.log(u.description);
          if (u.public_metrics) {
            console.log(`Followers: ${u.public_metrics.followers_count}  Following: ${u.public_metrics.following_count}  Posts: ${u.public_metrics.tweet_count}`);
          }
          console.log(`ID: ${u.id}  Created: ${u.created_at}`);
        } else {
          console.log('User not found.');
        }
        break;
      }

      case 'me': {
        const result = await get_me();
        if (result.data) {
          const u = result.data;
          console.log(`@${u.username} (${u.name})`);
          if (u.description) console.log(u.description);
          if (u.public_metrics) {
            console.log(`Followers: ${u.public_metrics.followers_count}  Following: ${u.public_metrics.following_count}  Posts: ${u.public_metrics.tweet_count}`);
          }
          console.log(`ID: ${u.id}`);
        }
        break;
      }

      case 'post': {
        const text = args[1];
        if (!text) { console.error('Usage: wip-x post <text>'); process.exit(1); }
        const replyTo = flag('reply-to');
        const quote = flag('quote');
        const mediaFile = flag('media');

        let mediaIds;
        if (mediaFile) {
          const upload = await upload_media({ file_path: mediaFile });
          if (upload.data?.id) mediaIds = [upload.data.id];
        }

        const result = await post_tweet({ text, reply_to: replyTo, media_ids: mediaIds, quote_tweet_id: quote });
        if (result.data) {
          console.log(`Posted: https://x.com/i/status/${result.data.id}`);
        } else {
          console.error('Failed to post:', result.errors);
        }
        break;
      }

      case 'delete': {
        const id = args[1];
        if (!id) { console.error('Usage: wip-x delete <id>'); process.exit(1); }
        const result = await delete_tweet({ id });
        console.log(result.data?.deleted ? 'Deleted.' : 'Failed to delete.');
        break;
      }

      case 'bookmark': {
        const tweetId = args[1];
        if (!tweetId) { console.error('Usage: wip-x bookmark <tweet_id>'); process.exit(1); }
        const result = await bookmark_post({ tweet_id: tweetId });
        console.log(result.data?.bookmarked ? 'Bookmarked.' : 'Failed to bookmark.');
        break;
      }

      case 'upload': {
        const file = args[1];
        if (!file) { console.error('Usage: wip-x upload <file>'); process.exit(1); }
        const result = await upload_media({ file_path: file });
        if (result.data) {
          console.log(`Media ID: ${result.data.id}`);
        } else {
          console.error('Upload failed:', result.errors);
        }
        break;
      }

      default:
        console.error(`Unknown command: ${command}`);
        usage();
        process.exit(1);
    }
  } catch (err) {
    console.error(`Error: ${err.message}`);
    process.exit(1);
  }
}

main();
```

### core.mjs

```
/**
 * wip-x/core.mjs
 * X Platform API wrapper. Sensor (read) + Actuator (write).
 * Built on @xdevplatform/xdk (official X TypeScript SDK).
 */

import { Client } from '@xdevplatform/xdk';
import { resolveAuth, getClientConfig } from './auth.mjs';
import { readFileSync } from 'node:fs';

// Default fields to request for rich post data
const DEFAULT_TWEET_FIELDS = ['created_at', 'author_id', 'conversation_id', 'public_metrics', 'entities'];
const DEFAULT_USER_FIELDS = ['created_at', 'description', 'public_metrics', 'profile_image_url', 'verified'];
const DEFAULT_EXPANSIONS = ['author_id'];

let _client = null;
let _userId = null;

/**
 * Get or create a configured Client instance.
 */
async function getClient() {
  if (_client) return _client;
  const config = await getClientConfig();
  _client = new Client(config);
  return _client;
}

/**
 * Get the authenticated user's ID (needed for bookmarks, etc).
 */
async function getMyUserId() {
  if (_userId) return _userId;
  const client = await getClient();
  const me = await client.users.getMe({ userFields: DEFAULT_USER_FIELDS });
  _userId = me.data?.id;
  if (!_userId) throw new Error('Could not resolve authenticated user ID. Check your credentials.');
  return _userId;
}

// ---------------------------------------------------------------------------
// Sensor (Read)
// ---------------------------------------------------------------------------

/**
 * Fetch a single post by ID or URL.
 * Accepts a tweet ID or a full URL like https://x.com/user/status/123456
 */
export async function fetch_post({ id_or_url, tweetFields, userFields, expansions } = {}) {
  if (!id_or_url) throw new Error('id_or_url is required');

  // Extract ID from URL if needed
  const id = extractTweetId(id_or_url);
  const client = await getClient();

  const result = await client.posts.getById(id, {
    tweetFields: tweetFields || DEFAULT_TWEET_FIELDS,
    userFields: userFields || DEFAULT_USER_FIELDS,
    expansions: expansions || DEFAULT_EXPANSIONS,
  });

  return {
    data: result.data,
    includes: result.includes,
    errors: result.errors,
  };
}

/**
 * Search recent tweets (last 7 days).
 */
export async function search_recent({ query, max_results, start_time, end_time, sort_order } = {}) {
  if (!query) throw new Error('query is required');
  const client = await getClient();

  const opts = {
    tweetFields: DEFAULT_TWEET_FIELDS,
    userFields: DEFAULT_USER_FIELDS,
    expansions: DEFAULT_EXPANSIONS,
  };
  if (max_results) opts.maxResults = max_results;
  if (start_time) opts.startTime = start_time;
  if (end_time) opts.endTime = end_time;
  if (sort_order) opts.sortOrder = sort_order;

  const result = await client.posts.searchRecent(query, opts);

  return {
    data: result.data,
    includes: result.includes,
    meta: result.meta,
    errors: result.errors,
  };
}

/**
 * Get bookmarks for the authenticated user.
 */
export async function get_bookmarks({ max_results, pagination_token } = {}) {
  const client = await getClient();
  const userId = await getMyUserId();

  const opts = {
    tweetFields: DEFAULT_TWEET_FIELDS,
    userFields: DEFAULT_USER_FIELDS,
    expansions: DEFAULT_EXPANSIONS,
  };
  if (max_results) opts.maxResults = max_results;
  if (pagination_token) opts.paginationToken = pagination_token;

  const result = await client.users.getBookmarks(userId, opts);

  return {
    data: result.data,
    includes: result.includes,
    meta: result.meta,
    errors: result.errors,
  };
}

/**
 * Get user info by username or ID.
 */
export async function get_user({ username_or_id } = {}) {
  if (!username_or_id) throw new Error('username_or_id is required');
  const client = await getClient();

  // If it starts with a digit, treat as ID
  if (/^\d+$/.test(username_or_id)) {
    const result = await client.users.getById(username_or_id, {
      userFields: DEFAULT_USER_FIELDS,
    });
    return { data: result.data, errors: result.errors };
  }

  // Strip @ if present
  const username = username_or_id.replace(/^@/, '');
  const result = await client.users.getByUsername(username, {
    userFields: DEFAULT_USER_FIELDS,
  });
  return { data: result.data, errors: result.errors };
}

/**
 * Get the authenticated user's profile.
 */
export async function get_me() {
  const client = await getClient();
  const result = await client.users.getMe({
    userFields: DEFAULT_USER_FIELDS,
  });
  return { data: result.data, errors: result.errors };
}

// ---------------------------------------------------------------------------
// Actuator (Write)
// ---------------------------------------------------------------------------

/**
 * Post a tweet.
 */
export async function post_tweet({ text, reply_to, media_ids, quote_tweet_id } = {}) {
  if (!text) throw new Error('text is required');
  const client = await getClient();

  const body = { text };
  if (reply_to) body.reply = { inReplyToTweetId: reply_to };
  if (media_ids && media_ids.length > 0) body.media = { mediaIds: media_ids };
  if (quote_tweet_id) body.quoteTweetId = quote_tweet_id;

  const result = await client.posts.create(body);
  return { data: result.data, errors: result.errors };
}

/**
 * Delete a tweet.
 */
export async function delete_tweet({ id } = {}) {
  if (!id) throw new Error('id is required');
  const client = await getClient();
  const result = await client.posts.delete(id);
  return { data: result.data, errors: result.errors };
}

/**
 * Bookmark a post.
 */
export async function bookmark_post({ tweet_id } = {}) {
  if (!tweet_id) throw new Error('tweet_id is required');
  const client = await getClient();
  const userId = await getMyUserId();
  const result = await client.users.createBookmark(userId, { tweetId: tweet_id });
  return { data: result.data, errors: result.errors };
}

/**
 * Remove a bookmark.
 */
export async function unbookmark_post({ tweet_id } = {}) {
  if (!tweet_id) throw new Error('tweet_id is required');
  const client = await getClient();
  const userId = await getMyUserId();
  const result = await client.users.deleteBookmark(userId, tweet_id);
  return { data: result.data, errors: result.errors };
}

/**
 * Upload media (image, video, gif).
 * The X API v2 media upload takes base64-encoded data.
 */
export async function upload_media({ file_path, media_data, media_type, alt_text } = {}) {
  if (!file_path && !media_data) throw new Error('file_path or media_data is required');
  const client = await getClient();

  let data = media_data;
  if (file_path && !data) {
    const buffer = readFileSync(file_path);
    data = buffer.toString('base64');
  }

  // Detect media type from extension if not provided
  if (!media_type && file_path) {
    const ext = file_path.split('.').pop().toLowerCase();
    const types = { png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', gif: 'image/gif', mp4: 'video/mp4', webp: 'image/webp' };
    media_type = types[ext] || 'application/octet-stream';
  }

  const body = {
    mediaData: data,
    mediaType: media_type,
  };

  const result = await client.media.upload({ body });

  // Set alt text if provided and we got a media ID
  if (alt_text && result.data?.id) {
    try {
      // Alt text would need a separate metadata endpoint... SDK may not expose it yet
      // For now we return without alt text
    } catch { /* ignore */ }
  }

  return { data: result.data, errors: result.errors };
}

// ---------------------------------------------------------------------------
// Utilities
// ---------------------------------------------------------------------------

/**
 * Extract tweet ID from a URL or return as-is if already an ID.
 * Handles: https://x.com/user/status/123, https://twitter.com/user/status/123, plain 123
 */
function extractTweetId(input) {
  if (/^\d+$/.test(input)) return input;
  const match = input.match(/(?:twitter\.com|x\.com)\/\w+\/status\/(\d+)/);
  if (match) return match[1];
  throw new Error(`Cannot extract tweet ID from: ${input}`);
}

/**
 * Reset the cached client (useful for testing or credential rotation).
 */
export function resetClient() {
  _client = null;
  _userId = null;
}
```

### mcp-server.mjs

```
#!/usr/bin/env node

/**
 * wip-x/mcp-server.mjs
 * MCP server exposing X Platform API as tools.
 * 7 tools: x_fetch_post, x_search_recent, x_get_bookmarks, x_get_user,
 *          x_post_tweet, x_delete_tweet, x_upload_media
 */

import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import {
  fetch_post,
  search_recent,
  get_bookmarks,
  get_user,
  post_tweet,
  delete_tweet,
  upload_media,
} from './core.mjs';

const server = new Server(
  { name: 'wip-x', version: '1.0.0' },
  { capabilities: { tools: {} } }
);

const TOOLS = [
  {
    name: 'x_fetch_post',
    description: 'Fetch a single X/Twitter post by ID or URL. Returns full post data with author info.',
    inputSchema: {
      type: 'object',
      properties: {
        id_or_url: { type: 'string', description: 'Tweet ID or full URL (e.g. https://x.com/user/status/123)' },
      },
      required: ['id_or_url'],
    },
  },
  {
    name: 'x_search_recent',
    description: 'Search recent tweets (last 7 days). Uses X API v2 search endpoint.',
    inputSchema: {
      type: 'object',
      properties: {
        query: { type: 'string', description: 'Search query (supports X search operators)' },
        max_results: { type: 'number', description: 'Max results (10-100, default 10)' },
        start_time: { type: 'string', description: 'Start time (ISO 8601)' },
        end_time: { type: 'string', description: 'End time (ISO 8601)' },
      },
      required: ['query'],
    },
  },
  {
    name: 'x_get_bookmarks',
    description: 'Get bookmarked posts for the authenticated user.',
    inputSchema: {
      type: 'object',
      properties: {
        max_results: { type: 'number', description: 'Max results (default 20)' },
      },
    },
  },
  {
    name: 'x_get_user',
    description: 'Get user profile by username or ID.',
    inputSchema: {
      type: 'object',
      properties: {
        username_or_id: { type: 'string', description: 'Username (with or without @) or numeric user ID' },
      },
      required: ['username_or_id'],
    },
  },
  {
    name: 'x_post_tweet',
    description: 'Post a new tweet. Requires OAuth credentials (not just bearer token).',
    inputSchema: {
      type: 'object',
      properties: {
        text: { type: 'string', description: 'Tweet text (max 280 characters)' },
        reply_to: { type: 'string', description: 'Tweet ID to reply to' },
        quote_tweet_id: { type: 'string', description: 'Tweet ID to quote' },
        media_ids: { type: 'array', items: { type: 'string' }, description: 'Media IDs to attach (upload first with x_upload_media)' },
      },
      required: ['text'],
    },
  },
  {
    name: 'x_delete_tweet',
    description: 'Delete a tweet by ID. Requires OAuth credentials.',
    inputSchema: {
      type: 'object',
      properties: {
        id: { type: 'string', description: 'Tweet ID to delete' },
      },
      required: ['id'],
    },
  },
  {
    name: 'x_upload_media',
    description: 'Upload media (image/video/gif) for use in tweets. Returns a media ID.',
    inputSchema: {
      type: 'object',
      properties: {
        file_path: { type: 'string', description: 'Path to the file to upload' },
        media_type: { type: 'string', description: 'MIME type (auto-detected from extension if omitted)' },
      },
      required: ['file_path'],
    },
  },
];

server.setRequestHandler({ method: 'tools/list' }, async () => ({
  tools: TOOLS,
}));

server.setRequestHandler({ method: 'tools/call' }, async (request) => {
  const { name, arguments: params } = request.params;

  try {
    let result;
    switch (name) {
      case 'x_fetch_post':
        result = await fetch_post(params);
        break;
      case 'x_search_recent':
        result = await search_recent(params);
        break;
      case 'x_get_bookmarks':
        result = await get_bookmarks(params);
        break;
      case 'x_get_user':
        result = await get_user(params);
        break;
      case 'x_post_tweet':
        result = await post_tweet(params);
        break;
      case 'x_delete_tweet':
        result = await delete_tweet(params);
        break;
      case 'x_upload_media':
        result = await upload_media(params);
        break;
      default:
        return {
          content: [{ type: 'text', text: `Unknown tool: ${name}` }],
          isError: true,
        };
    }

    return {
      content: [{ type: 'text', text: JSON.stringify(result, null, 2) }],
    };
  } catch (err) {
    return {
      content: [{ type: 'text', text: `Error: ${err.message}` }],
      isError: true,
    };
  }
});

const transport = new StdioServerTransport();
await server.connect(transport);
```

### package.json

```json
{
  "name": "@wipcomputer/wip-x",
  "version": "1.0.1",
  "description": "X Platform API. Read posts, search tweets, post, upload media.",
  "type": "module",
  "main": "core.mjs",
  "bin": {
    "wip-x": "./cli.mjs"
  },
  "exports": {
    ".": "./core.mjs",
    "./cli": "./cli.mjs",
    "./auth": "./auth.mjs"
  },
  "scripts": {
    "test": "node -e \"import('./core.mjs').then(m => console.log('Exports:', Object.keys(m).join(', ')))\""
  },
  "keywords": [
    "x",
    "twitter",
    "api",
    "sensor",
    "actuator",
    "mcp",
    "agent"
  ],
  "author": "Parker Todd Brooks",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "git+https://github.com/wipcomputer/wip-x.git"
  },
  "homepage": "https://github.com/wipcomputer/wip-x",
  "dependencies": {
    "@xdevplatform/xdk": "^0.4.0"
  }
}
```

