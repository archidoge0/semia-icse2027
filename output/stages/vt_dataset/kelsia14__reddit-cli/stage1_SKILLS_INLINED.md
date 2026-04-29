---
name: reddit-cli
version: 1.0.2
description: Reddit CLI using cookies for authentication. Read posts, search, and get subreddit info.
author: kelsia14
---

# Reddit CLI

Read Reddit using your session cookies. No API key needed.

## Quick start

```bash
reddit-cli posts programming 10       # Get 10 hot posts
reddit-cli posts gaming 5 top         # Get top 5 posts
reddit-cli search "python tutorial"   # Search all Reddit
reddit-cli search "help" --sub linux  # Search in subreddit
reddit-cli info AskReddit             # Subreddit info
reddit-cli check                      # Test connection
```

## Commands

### Get posts from subreddit
```bash
reddit-cli posts <subreddit> [limit] [sort]
```
- limit: number of posts (default: 10)
- sort: hot, new, top, rising (default: hot)

### Search Reddit
```bash
reddit-cli search <query> [--sub <subreddit>] [limit]
```

### Get subreddit info
```bash
reddit-cli info <subreddit>
```

### Check connection
```bash
reddit-cli check
```

## Environment

Set these in `~/.bashrc`:
```bash
export REDDIT_SESSION="your_reddit_session_cookie"
export TOKEN_V2="your_token_v2_cookie"  # optional
```

## Getting cookies

1. Go to reddit.com (logged in)
2. DevTools (F12) → Application → Cookies → reddit.com
3. Copy `reddit_session` value
4. Optionally copy `token_v2` value

## Notes

- Cookies expire, you may need to refresh them periodically
- Respects Reddit's rate limits
- For personal use only

## [Additional Markdown]

### README.md

# reddit-cli 📮

A simple Reddit CLI that uses your browser cookies for authentication. No API key needed.

Built for [Clawdbot](https://github.com/clawdbot/clawdbot) but works standalone too.

## Installation

```bash
# Clone the repo
git clone https://github.com/kelsia14/reddit-cli.git

# Or just download the script
curl -o reddit-cli.js https://raw.githubusercontent.com/kelsia14/reddit-cli/main/scripts/reddit-cli.js
```

## Setup

1. Go to [reddit.com](https://reddit.com) (logged in)
2. Open DevTools (F12) → Application → Cookies → reddit.com
3. Copy the `reddit_session` cookie value
4. Set it as an environment variable:

```bash
export REDDIT_SESSION="your_cookie_value_here"
export TOKEN_V2="your_token_v2_here"  # optional, but recommended
```

Add these to your `~/.bashrc` or `~/.zshrc` to persist them.

## Usage

```bash
# Get posts from a subreddit
node reddit-cli.js posts programming 10       # 10 hot posts
node reddit-cli.js posts gaming 5 top         # top 5 posts
node reddit-cli.js posts news 20 new          # 20 newest posts

# Search Reddit
node reddit-cli.js search "python tutorial"           # search all
node reddit-cli.js search "help" --sub linux 10       # search in subreddit

# Get subreddit info
node reddit-cli.js info AskReddit

# Check if your cookies work
node reddit-cli.js check
```

## Commands

| Command | Description |
|---------|-------------|
| `posts <subreddit> [limit] [sort]` | Get posts (sort: hot, new, top, rising) |
| `search <query> [--sub <subreddit>] [limit]` | Search Reddit |
| `info <subreddit>` | Get subreddit info |
| `check` | Verify cookie authentication |

## For Clawdbot Users

Install as a skill:
```bash
# Copy to your skills folder
cp -r reddit-cli /path/to/clawd/skills/
```

The skill will be available once Clawdbot restarts.

## Notes

- Cookies expire periodically, you may need to refresh them
- Be respectful of Reddit's rate limits
- For personal use only

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kelsia14",
  "slug": "reddit-cli",
  "displayName": "Reddit Cli",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1769376678049,
    "commit": "https://github.com/clawdbot/skills/commit/586e891ce4dd00cfcfd3ea3c8b0647bc090f186a"
  },
  "history": []
}
```

### scripts/reddit-cli.js

```javascript
#!/usr/bin/env node

const https = require('https');

// Read cookies from env
const REDDIT_SESSION = process.env.REDDIT_SESSION || '';
const TOKEN_V2 = process.env.TOKEN_V2 || '';

const COOKIES = [
  REDDIT_SESSION && `reddit_session=${REDDIT_SESSION}`,
  TOKEN_V2 && `token_v2=${TOKEN_V2}`,
].filter(Boolean).join('; ');

const USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36';

function request(url) {
  return new Promise((resolve, reject) => {
    const urlObj = new URL(url);
    const options = {
      hostname: urlObj.hostname,
      path: urlObj.pathname + urlObj.search,
      method: 'GET',
      headers: {
        'User-Agent': USER_AGENT,
        'Cookie': COOKIES,
        'Accept': 'application/json',
      }
    };

    const req = https.request(options, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        try {
          resolve(JSON.parse(data));
        } catch (e) {
          reject(new Error(`Failed to parse JSON: ${data.substring(0, 200)}`));
        }
      });
    });
    req.on('error', reject);
    req.end();
  });
}

async function getPosts(subreddit, limit = 10, sort = 'hot') {
  const url = `https://www.reddit.com/r/${subreddit}/${sort}.json?limit=${limit}`;
  const data = await request(url);
  
  if (data.error) {
    throw new Error(`Reddit error: ${data.error} - ${data.message}`);
  }

  const posts = data.data?.children || [];
  return posts.map(p => ({
    title: p.data.title,
    author: p.data.author,
    score: p.data.score,
    comments: p.data.num_comments,
    url: p.data.url,
    permalink: `https://reddit.com${p.data.permalink}`,
    created: new Date(p.data.created_utc * 1000).toISOString(),
    selftext: p.data.selftext?.substring(0, 300) || '',
  }));
}

async function search(query, subreddit = null, limit = 10) {
  let url = `https://www.reddit.com/search.json?q=${encodeURIComponent(query)}&limit=${limit}&sort=relevance&t=month`;
  if (subreddit) {
    url = `https://www.reddit.com/r/${subreddit}/search.json?q=${encodeURIComponent(query)}&limit=${limit}&restrict_sr=on&sort=relevance&t=month`;
  }
  
  const data = await request(url);
  
  if (data.error) {
    throw new Error(`Reddit error: ${data.error} - ${data.message}`);
  }

  const posts = data.data?.children || [];
  return posts.map(p => ({
    title: p.data.title,
    author: p.data.author,
    subreddit: p.data.subreddit,
    score: p.data.score,
    comments: p.data.num_comments,
    permalink: `https://reddit.com${p.data.permalink}`,
    created: new Date(p.data.created_utc * 1000).toISOString(),
  }));
}

async function getSubredditInfo(subreddit) {
  const url = `https://www.reddit.com/r/${subreddit}/about.json`;
  const data = await request(url);
  
  if (data.error) {
    throw new Error(`Reddit error: ${data.error} - ${data.message}`);
  }

  const d = data.data;
  return {
    name: d.display_name,
    title: d.title,
    subscribers: d.subscribers,
    active: d.accounts_active,
    description: d.public_description,
    created: new Date(d.created_utc * 1000).toISOString(),
  };
}

function formatPost(post, index) {
  let out = `${index}. ${post.title}\n`;
  out += `   👤 u/${post.author} | ⬆️ ${post.score} | 💬 ${post.comments}\n`;
  if (post.subreddit) out += `   📍 r/${post.subreddit}\n`;
  out += `   🔗 ${post.permalink}\n`;
  if (post.selftext) out += `   📝 ${post.selftext.substring(0, 150)}...\n`;
  return out;
}

async function main() {
  const args = process.argv.slice(2);
  const command = args[0];

  if (!command || command === 'help' || command === '--help') {
    console.log(`
reddit-cli - Reddit CLI using cookies

Usage:
  reddit-cli posts <subreddit> [limit] [sort]   Get posts from subreddit
  reddit-cli search <query> [--sub <subreddit>] Search Reddit
  reddit-cli info <subreddit>                   Get subreddit info
  reddit-cli check                              Check if cookies work

Environment:
  REDDIT_SESSION    reddit_session cookie value
  TOKEN_V2          token_v2 cookie value (optional)

Examples:
  reddit-cli posts programming 10 hot
  reddit-cli search "python tutorial" --sub learnpython
  reddit-cli info AskReddit
`);
    return;
  }

  try {
    if (command === 'check') {
      console.log('Checking cookies...');
      console.log(`REDDIT_SESSION: ${REDDIT_SESSION ? '✓ set' : '✗ not set'}`);
      console.log(`TOKEN_V2: ${TOKEN_V2 ? '✓ set' : '✗ not set'}`);
      
      // Try a simple request
      const info = await getSubredditInfo('reddit');
      console.log(`\n✓ Connection works! r/reddit has ${info.subscribers.toLocaleString()} subscribers`);
      return;
    }

    if (command === 'posts') {
      const subreddit = args[1];
      const limit = parseInt(args[2]) || 10;
      const sort = args[3] || 'hot';
      
      if (!subreddit) {
        console.error('Usage: reddit-cli posts <subreddit> [limit] [sort]');
        process.exit(1);
      }

      console.log(`📮 r/${subreddit} - ${sort} posts\n${'─'.repeat(50)}\n`);
      const posts = await getPosts(subreddit, limit, sort);
      posts.forEach((p, i) => console.log(formatPost(p, i + 1)));
      return;
    }

    if (command === 'search') {
      const query = args[1];
      let subreddit = null;
      let limit = 10;
      
      for (let i = 2; i < args.length; i++) {
        if (args[i] === '--sub' || args[i] === '-s') {
          subreddit = args[++i];
        } else if (!isNaN(args[i])) {
          limit = parseInt(args[i]);
        }
      }

      if (!query) {
        console.error('Usage: reddit-cli search <query> [--sub <subreddit>] [limit]');
        process.exit(1);
      }

      console.log(`🔍 Search: "${query}"${subreddit ? ` in r/${subreddit}` : ''}\n${'─'.repeat(50)}\n`);
      const posts = await search(query, subreddit, limit);
      posts.forEach((p, i) => console.log(formatPost(p, i + 1)));
      return;
    }

    if (command === 'info') {
      const subreddit = args[1];
      if (!subreddit) {
        console.error('Usage: reddit-cli info <subreddit>');
        process.exit(1);
      }

      const info = await getSubredditInfo(subreddit);
      console.log(`📮 r/${info.name}`);
      console.log(`   ${info.title}`);
      console.log(`   👥 ${info.subscribers.toLocaleString()} subscribers`);
      console.log(`   🟢 ${info.active?.toLocaleString() || '?'} online`);
      console.log(`   📅 Created: ${info.created}`);
      if (info.description) console.log(`   📝 ${info.description}`);
      return;
    }

    console.error(`Unknown command: ${command}`);
    process.exit(1);

  } catch (error) {
    console.error(`Error: ${error.message}`);
    process.exit(1);
  }
}

main();
```

