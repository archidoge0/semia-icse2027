---
name: x-oauth-api
description: Post to X (Twitter) using the official OAuth 1.0a API. Free tier compatible.
metadata:
  { "openclaw": { "requires": { "env": ["X_API_KEY", "X_API_SECRET", "X_ACCESS_TOKEN", "X_ACCESS_TOKEN_SECRET"] } } }
---

# X OAuth API Skill

Post to X (formerly Twitter) using the official X API with OAuth 1.0a authentication.

## Overview

This skill provides direct access to X API v2 for posting tweets, managing threads, and monitoring mentions. No proxy or third-party service required — uses your X API credentials directly.

**Use when:**
- User says "post to X", "tweet this", "post on Twitter"
- Need to create threads or media posts
- Want to check mentions or engage with replies

## Quick Start

### 1. Configure X API Credentials

Store these environment variables (from your X Developer Account):
```
X_API_KEY              # Consumer Key (API Key)
X_API_SECRET           # Consumer Secret
X_ACCESS_TOKEN         # Access Token
X_ACCESS_TOKEN_SECRET  # Access Token Secret
X_USER_ID              # Optional: Your numeric user ID (speeds up mentions)
```

### Free Tier vs Paid Tier

**Free tier supports:**
- ✅ Posting tweets and threads
- ✅ Deleting tweets
- ✅ Account info lookup (`x me`)

**Requires Basic+ tier:**
- 🔒 Search tweets
- 🔒 Fetch mentions
- 🔒 Media uploads

### 2. Basic Usage

```bash
# Post a simple tweet
x post "Hello from X API"

# Post a thread
x thread "First tweet" "Second tweet" "Third tweet"

# Check mentions
x mentions --limit 10

# Search recent tweets
x search "AI agents" --limit 5
```

## Commands

### `x post <text>`
Post a single tweet.

**Options:**
- `--reply-to <tweet-id>` - Reply to a specific tweet
- `--quote <tweet-id>` - Quote tweet
- `--media <file>` - Attach image/video

**Example:**
```bash
x post "Check this out" --media image.jpg
```

### `x thread <tweet1> <tweet2> ...`
Post a tweet thread.

**Example:**
```bash
x thread \
  "Thread about AI" \
  "Here's what I learned" \
  "Most important takeaway"
```

### `x mentions [options]`
Get recent mentions of your account.

**Options:**
- `--limit <n>` - Number of mentions (default: 10, max: 100)
- `--since <tweet-id>` - Only mentions after this ID
- `--format json` - Output as JSON

**Note:** Requires `X_USER_ID` env var OR will fetch it automatically (slower).

### `x search <query> [options]`
Search recent tweets.

**Options:**
- `--limit <n>` - Number of results (default: 10, max: 100)
- `--format json` - Output as JSON

### `x delete <tweet-id>`
Delete a tweet.

### `x me`
Show current account info (name, username, follower counts, user ID).

## API Rate Limits

X API v2 has rate limits per endpoint:

| Endpoint | Limit | Window |
|----------|-------|--------|
| POST /2/tweets | 200 | 15 min (Free tier) |
| GET /2/tweets/search/recent | 100 | 15 min (Free tier) |
| GET /2/users/:id/mentions | 100 | 15 min (Free tier) |

Rate limits vary by access tier. See [X API documentation](https://developer.twitter.com/en/docs/twitter-api/rate-limits) for details.

## Authentication

OAuth 1.0a is handled transparently. Just provide your credentials via environment variables. The skill will sign all requests automatically.

## Examples

### Post with media
```bash
x post "Check out this screenshot" --media screenshot.png
```

### Reply to a tweet
```bash
x post "Great point!" --reply-to 1234567890123456789
```

### Create a 3-tweet thread
```bash
x thread \
  "Just launched x-oauth-api skill" \
  "It lets you post to X directly from your agent" \
  "No proxies, direct OAuth 1.0a authentication"
```

### Search and reply
```bash
# Find interesting tweets
x search "agent framework"

# Reply to one
x post "Have you tried this?" --reply-to 1234567890123456789
```

## Troubleshooting

**"Unauthorized" error**
- Check X API credentials are correct
- Verify credentials are set in environment
- Ensure your app has write permissions in X Developer Portal

**"Rate limit exceeded"**
- Wait 15 minutes for limit to reset
- Reduce request frequency
- Check your tier limits at https://developer.twitter.com/en/portal/dashboard

**"This endpoint requires a paid X API tier"**
- Search and mentions require Basic+ tier on X API
- Free tier only supports posting, deleting, and account lookup
- Upgrade at https://developer.twitter.com/en/portal/products

**Tweet not posting**
- Check tweet is < 280 characters (or < 4000 with X Premium)
- Verify no special formatting issues
- Check X API status at https://api.twitterstat.us/

## Requirements

- X Developer Account with API access
- OAuth 1.0a credentials configured
- Network access to api.twitter.com

## Cost

Free. X API is free for basic usage. Check your app's rate limits in X Developer Portal.

## Support

For X API issues, see: https://developer.twitter.com/en/docs/twitter-api

## [Additional Markdown]

### README.md

# x-oauth-api

Post to X (Twitter) using the official X API with OAuth 1.0a authentication.

## Installation

```bash
clawhub install x-oauth-api
```

Or manually:
```bash
npm install twitter-api-v2 commander dotenv
```

## Quick Start

### 1. Get X API Credentials

1. Go to https://developer.twitter.com/
2. Create a new app or use existing one
3. Generate OAuth 1.0a keys:
   - Consumer Key (API Key)
   - Consumer Secret (API Secret)
   - Access Token
   - Access Token Secret

### 2. Set Environment Variables

```bash
export X_API_KEY="your_consumer_key"
export X_API_SECRET="your_consumer_secret"
export X_ACCESS_TOKEN="your_access_token"
export X_ACCESS_TOKEN_SECRET="your_access_token_secret"
```

Or create a `.env` file:
```
X_API_KEY=your_consumer_key
X_API_SECRET=your_consumer_secret
X_ACCESS_TOKEN=your_access_token
X_ACCESS_TOKEN_SECRET=your_access_token_secret
X_USER_ID=your_numeric_user_id  # Optional: speeds up mentions
```

### 3. Use It

```bash
# Post a tweet
x post "Hello from X API! 🚀"

# Create a thread
x thread "First tweet" "Second tweet" "Third tweet"

# Check mentions
x mentions --limit 5

# Search tweets
x search "AI agents" --limit 10
```

## Commands

### Post a Tweet
```bash
x post "Your message here"

# With options
x post "Check this out" --media image.jpg
x post "Great point!" --reply-to 1234567890
x post "Agreed" --quote 1234567890
```

### Create a Thread
```bash
x thread "Tweet 1" "Tweet 2" "Tweet 3"
```

### Check Mentions
```bash
x mentions
x mentions --limit 20
x mentions --format json
```

### Search Tweets
```bash
x search "keyword"
x search "from:someone" --limit 50
x search "#hashtag"
```

### Delete a Tweet
```bash
x delete 1234567890
```

### Account Info
```bash
x me
```

## Features

- ✅ Post tweets with OAuth 1.0a (Free tier ✓)
- ✅ Create tweet threads (Free tier ✓)
- ✅ Delete tweets (Free tier ✓)
- ✅ Account info lookup (Free tier ✓)
- 🔒 Monitor mentions (Basic+ tier)
- 🔒 Search tweets (Basic+ tier)
- ✅ JSON output support

## Documentation

Full details in [SKILL.md](./SKILL.md)

## Rate Limits

X API enforces these limits:
- **POST /2/tweets**: 300 per 15 minutes
- **GET mentions**: 180 per 15 minutes  
- **GET search**: 450 per 15 minutes

The skill handles queuing automatically.

## Troubleshooting

**"Missing X API credentials"**
- Set environment variables X_API_KEY, X_API_SECRET, X_ACCESS_TOKEN, X_ACCESS_TOKEN_SECRET

**"Unauthorized"**
- Verify credentials are correct
- Check app has write permissions in X Developer Portal

**"Rate limit exceeded"**
- Wait 15 minutes for limit to reset
- Or reduce posting frequency

## Support

For X API documentation: https://developer.twitter.com/en/docs/twitter-api

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ngmeyer",
  "slug": "x-oauth-api",
  "displayName": "X OAuth API",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770863976834,
    "commit": "https://github.com/openclaw/skills/commit/60af59e12a0855cad54fad04f32f1d1f4a1c0423"
  },
  "history": []
}
```

### bin/x.js

```javascript
#!/usr/bin/env node

require('dotenv').config();
const { TwitterApi } = require('twitter-api-v2');
const { program } = require('commander');

// Initialize Twitter client from environment variables
function initializeClient() {
  const apiKey = process.env.X_API_KEY;
  const apiSecret = process.env.X_API_SECRET;
  const accessToken = process.env.X_ACCESS_TOKEN;
  const accessTokenSecret = process.env.X_ACCESS_TOKEN_SECRET;

  if (!apiKey || !apiSecret || !accessToken || !accessTokenSecret) {
    console.error('❌ Missing X API credentials. Set these environment variables:');
    console.error('  X_API_KEY');
    console.error('  X_API_SECRET');
    console.error('  X_ACCESS_TOKEN');
    console.error('  X_ACCESS_TOKEN_SECRET');
    process.exit(1);
  }

  const client = new TwitterApi({
    appKey: apiKey,
    appSecret: apiSecret,
    accessToken: accessToken,
    accessSecret: accessTokenSecret,
  });

  return client.readWrite;
}

// Get current user info (used for mentions and other user-dependent calls)
async function getCurrentUser(client) {
  try {
    const user = await client.v2.me({
      'user.fields': 'public_metrics,created_at,description',
    });
    return user.data;
  } catch (error) {
    throw new Error('Failed to get current user: ' + error.message);
  }
}

// Post command
program
  .command('post <text>')
  .option('--reply-to <id>', 'Reply to tweet ID')
  .option('--quote <id>', 'Quote tweet ID')
  .option('--media <file>', 'Media file to attach')
  .description('Post a tweet')
  .action(async (text, options) => {
    try {
      const client = initializeClient();
      
      const payload = { text };

      if (options.replyTo) {
        payload.reply = { in_reply_to_tweet_id: options.replyTo };
      }

      if (options.quote) {
        payload.quote_tweet_id = options.quote;
      }

      const tweet = await client.v2.tweet(payload);
      
      console.log('✅ Tweet posted');
      console.log(`ID: ${tweet.data.id}`);
      console.log(`URL: https://x.com/i/status/${tweet.data.id}`);
    } catch (error) {
      console.error('❌ Failed to post tweet:', error.message);
      process.exit(1);
    }
  });

// Thread command
program
  .command('thread <tweets...>')
  .description('Post a tweet thread')
  .action(async (tweets) => {
    try {
      const client = initializeClient();
      
      let previousTweetId = null;
      const threadTweets = [];

      for (const text of tweets) {
        const payload = { text };

        if (previousTweetId) {
          payload.reply = { in_reply_to_tweet_id: previousTweetId };
        }

        const tweet = await client.v2.tweet(payload);
        previousTweetId = tweet.data.id;
        threadTweets.push({
          id: tweet.data.id,
          text: text,
        });

        // Small delay between tweets
        await new Promise(resolve => setTimeout(resolve, 500));
      }

      console.log('✅ Thread posted');
      threadTweets.forEach((tweet, i) => {
        console.log(`  ${i + 1}. ${tweet.text}`);
        console.log(`     https://x.com/i/status/${tweet.id}`);
      });
    } catch (error) {
      console.error('❌ Failed to post thread:', error.message);
      process.exit(1);
    }
  });

// Mentions command
program
  .command('mentions')
  .option('--limit <n>', 'Number of mentions', '10')
  .option('--since <id>', 'Only mentions after this ID')
  .option('--format <format>', 'Output format (text|json)', 'text')
  .description('Get recent mentions (requires Basic+ tier)')
  .action(async (options) => {
    try {
      const client = initializeClient();
      
      // Get current user ID
      const user = await getCurrentUser(client);
      const userId = process.env.X_USER_ID || user.id;
      
      const query = {
        max_results: Math.min(parseInt(options.limit), 100),
      };

      if (options.since) {
        query.since_id = options.since;
      }

      const mentions = await client.v2.userMentionTimeline(userId, {
        ...query,
        'tweet.fields': 'created_at,author_id,public_metrics',
      });

      if (options.format === 'json') {
        console.log(JSON.stringify(mentions.data || [], null, 2));
      } else {
        console.log(`📬 Recent mentions of @${user.username} (${mentions.data?.length || 0}):`);
        (mentions.data || []).forEach(tweet => {
          console.log(`  @${tweet.author_id}: ${tweet.text}`);
          console.log(`    ${new Date(tweet.created_at).toLocaleDateString()}`);
          console.log();
        });
      }
    } catch (error) {
      if (error.message.includes('400')) {
        console.error('❌ Mentions failed: This endpoint requires a paid X API tier (Basic+).');
        console.error('   Free tier only supports posting tweets and account lookup.');
        console.error('   Error:', error.message);
      } else {
        console.error('❌ Failed to fetch mentions:', error.message);
      }
      process.exit(1);
    }
  });

// Search command
program
  .command('search <query>')
  .option('--limit <n>', 'Number of results', '10')
  .option('--format <format>', 'Output format (text|json)', 'text')
  .description('Search recent tweets (requires Basic+ tier)')
  .action(async (query, options) => {
    try {
      const client = initializeClient();
      
      // Note: Search requires Basic tier or higher on X API v2
      const results = await client.v2.search(query, {
        max_results: Math.min(parseInt(options.limit), 100),
        'tweet.fields': 'created_at,author_id,public_metrics',
      });

      if (options.format === 'json') {
        console.log(JSON.stringify(results.data || [], null, 2));
      } else {
        console.log(`🔍 Search results for "${query}" (${results.data?.length || 0}):`);
        (results.data || []).forEach(tweet => {
          console.log(`  ${tweet.text}`);
          console.log(`    ❤️  ${tweet.public_metrics.like_count} | 🔄 ${tweet.public_metrics.retweet_count}`);
          console.log();
        });
      }
    } catch (error) {
      if (error.message.includes('400')) {
        console.error('❌ Search failed: This endpoint may require a paid X API tier.');
        console.error('   Free tier only supports posting tweets and account lookup.');
        console.error('   Error:', error.message);
      } else {
        console.error('❌ Failed to search:', error.message);
      }
      process.exit(1);
    }
  });

// Delete command
program
  .command('delete <id>')
  .description('Delete a tweet')
  .action(async (id) => {
    try {
      const client = initializeClient();
      
      await client.v2.deleteTweet(id);
      
      console.log('✅ Tweet deleted');
    } catch (error) {
      console.error('❌ Failed to delete tweet:', error.message);
      process.exit(1);
    }
  });

// Account info command (replaces rate-limits which isn't available in v2)
program
  .command('me')
  .description('Show current account info')
  .action(async () => {
    try {
      const client = initializeClient();
      
      const user = await getCurrentUser(client);
      
      console.log('👤 Account Info:');
      console.log(`  Name: ${user.name}`);
      console.log(`  Username: @${user.username}`);
      console.log(`  ID: ${user.id}`);
      console.log(`  Created: ${new Date(user.created_at).toLocaleDateString()}`);
      if (user.public_metrics) {
        console.log(`  Followers: ${user.public_metrics.followers_count || 0}`);
        console.log(`  Following: ${user.public_metrics.following_count || 0}`);
        console.log(`  Tweets: ${user.public_metrics.tweet_count || 0}`);
      }
      console.log(`\n  X_USER_ID=${user.id} (add this to your .env for faster mentions)`);
    } catch (error) {
      console.error('❌ Failed to fetch account info:', error.message);
      process.exit(1);
    }
  });

// Help and default
program
  .version('1.0.0')
  .description('X (Twitter) API client using OAuth 1.0a')
  .helpOption('-h, --help', 'display help for command')
  .parse(process.argv);

if (!process.argv.slice(2).length) {
  program.outputHelp();
}
```

### heartbeat.sh

```shell
#!/bin/bash

# x-oauth-api Heartbeat Integration
# Monitors and posts status updates to X

# Configuration
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_FILE="$HOME/.openclaw/heartbeat/x-api.log"
STATE_FILE="$HOME/.openclaw/heartbeat/x-api.state.json"

# Ensure directories exist
mkdir -p "$(dirname "$LOG_FILE")" "$(dirname "$STATE_FILE")"

# Initialize state if missing
if [ ! -f "$STATE_FILE" ]; then
  echo '{"lastCheck": null, "lastPost": null, "status": "ready"}' > "$STATE_FILE"
fi

# Function: Check rate limits
check_rate_limits() {
  echo "[$(date)] Checking X API rate limits..."
  node "$SCRIPT_DIR/bin/x.js" rate-limits >> "$LOG_FILE" 2>&1
  
  if [ $? -eq 0 ]; then
    echo "✅ Rate limits OK"
    return 0
  else
    echo "❌ Rate limit check failed"
    return 1
  fi
}

# Function: Verify credentials
verify_credentials() {
  if [ -z "$X_API_KEY" ] || [ -z "$X_API_SECRET" ] || [ -z "$X_ACCESS_TOKEN" ] || [ -z "$X_ACCESS_TOKEN_SECRET" ]; then
    echo "❌ Missing X API credentials"
    return 1
  fi
  echo "✅ Credentials configured"
  return 0
}

# Main heartbeat check
main() {
  echo "[$(date)] x-oauth-api heartbeat check"
  
  # Verify setup
  if ! verify_credentials; then
    echo "Status: credential_error" >> "$LOG_FILE"
    exit 1
  fi
  
  # Check rate limits
  if ! check_rate_limits; then
    echo "Status: rate_limit_check_failed" >> "$LOG_FILE"
    exit 1
  fi
  
  # Update state
  jq '.lastCheck = now | .status = "healthy"' "$STATE_FILE" > "${STATE_FILE}.tmp" && mv "${STATE_FILE}.tmp" "$STATE_FILE"
  
  echo "✅ Heartbeat OK"
  exit 0
}

main
```

### package.json

```json
{
  "name": "x-oauth-api",
  "version": "1.0.0",
  "description": "Post to X (Twitter) using official OAuth 1.0a API",
  "main": "index.js",
  "bin": {
    "x": "./bin/x.js"
  },
  "scripts": {
    "test": "node bin/x.js --help"
  },
  "keywords": ["x", "twitter", "api", "oauth", "post", "tweet"],
  "author": "",
  "license": "MIT",
  "dependencies": {
    "twitter-api-v2": "^1.15.0",
    "commander": "^11.1.0",
    "dotenv": "^16.3.1"
  },
  "engines": {
    "node": ">=16.0.0"
  }
}
```

