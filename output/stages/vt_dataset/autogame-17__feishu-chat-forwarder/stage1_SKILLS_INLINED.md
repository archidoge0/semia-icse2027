# Chat Forwarder (chat-forwarder)

A skill to fetch recent chat history from a group and send it as a "Merge Forward" (合并转发) message to a target user.

## Tools

### `node skills/chat-forwarder/index.js`
Fetches and forwards messages.

**Options:**
- `--source <chat_id>`: Source Chat ID (e.g., `oc_xxx`).
- `--target <open_id>`: Target User/Chat ID to receive the forward.
- `--limit <number>`: Number of recent messages to forward (default: 20, max 100).

## Usage
```bash
node skills/chat-forwarder/index.js --source "oc_123..." --target "ou_456..." --limit 50
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "autogame-17",
  "slug": "feishu-chat-forwarder",
  "displayName": "feishu-chat-forwarder",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771046434418,
    "commit": "https://github.com/openclaw/skills/commit/40a7d1de74070627ea660b1fb77be8f83f6cd65d"
  },
  "history": [
    {
      "version": "1.0.5",
      "publishedAt": 1770791206968,
      "commit": "https://github.com/openclaw/skills/commit/f428ba4b5b58e68a5827bcbc93c4575d4e65c50b"
    },
    {
      "version": "1.0.4",
      "publishedAt": 1770790945417,
      "commit": "https://github.com/openclaw/skills/commit/78255a10e474881022d368eda393801a01c03d83"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1770561254748,
      "commit": "https://github.com/openclaw/skills/commit/7dfd6d6e5849cc6b3e21979a6bd0536006c572b6"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769956974452,
      "commit": "https://github.com/clawdbot/skills/commit/fa32215b97aaa401d17e2ac3fcfb6c7d1621a9fd"
    }
  ]
}
```

### index.js

```javascript
const fs = require('fs');
const path = require('path');
const { program } = require('commander');
const https = require('https');

// Load environment variables
require('dotenv').config({ path: path.resolve(__dirname, '../../.env') });

const APP_ID = process.env.FEISHU_APP_ID;
const APP_SECRET = process.env.FEISHU_APP_SECRET;
const TOKEN_CACHE_FILE = path.resolve(__dirname, '../../memory/feishu_token.json');

program
  .option('--source <string>', 'Source Chat ID')
  .option('--target <string>', 'Target Receiver ID')
  .option('--limit <number>', 'Number of messages', 20)
  .parse(process.argv);

const options = program.opts();

async function post(url, data, token) {
  return new Promise((resolve, reject) => {
    const req = https.request(url, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json; charset=utf-8',
        ...(token ? { 'Authorization': `Bearer ${token}` } : {})
      }
    }, (res) => {
      let body = '';
      res.on('data', chunk => body += chunk);
      res.on('end', () => resolve(JSON.parse(body)));
    });
    req.on('error', reject);
    req.write(JSON.stringify(data));
    req.end();
  });
}

async function get(url, token) {
  return new Promise((resolve, reject) => {
    const req = https.request(url, {
      method: 'GET',
      headers: {
        'Authorization': `Bearer ${token}`
      }
    }, (res) => {
      let body = '';
      res.on('data', chunk => body += chunk);
      res.on('end', () => resolve(JSON.parse(body)));
    });
    req.on('error', reject);
    req.end();
  });
}

async function getToken() {
  try {
    if (fs.existsSync(TOKEN_CACHE_FILE)) {
      const cached = JSON.parse(fs.readFileSync(TOKEN_CACHE_FILE, 'utf8'));
      if (cached.expire > Date.now() / 1000 + 300) return cached.token;
    }
  } catch (e) {}

  const res = await post('https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal', {
    app_id: APP_ID,
    app_secret: APP_SECRET
  });
  
  if (!res.tenant_access_token) throw new Error(`Token fetch failed: ${JSON.stringify(res)}`);

  try {
    fs.writeFileSync(TOKEN_CACHE_FILE, JSON.stringify({
      token: res.tenant_access_token,
      expire: Date.now() / 1000 + res.expire
    }));
  } catch (e) {}

  return res.tenant_access_token;
}

async function main() {
  if (!options.source || !options.target) {
    console.error("Missing args: --source, --target");
    process.exit(1);
  }

  try {
    const token = await getToken();
    console.log(`Fetching last ${options.limit} messages from ${options.source}...`);

    // 1. List messages
    // Note: page_size max is 50 usually.
    const listUrl = `https://open.feishu.cn/open-apis/im/v1/messages?container_id_type=chat&container_id=${options.source}&page_size=${options.limit}&sort_type=ByCreateTimeDesc`;
    const listRes = await get(listUrl, token);

    if (listRes.code !== 0) {
      console.error("Failed to list messages:", listRes);
      process.exit(1);
    }

    if (!listRes.data.items || listRes.data.items.length === 0) {
      console.log("No messages found.");
      return;
    }

    // Messages come in Descending order (newest first).
    // Merge Forward usually looks better in Chronological order (Oldest -> Newest).
    const messageIds = listRes.data.items.map(m => m.message_id).reverse();

    console.log(`Forwarding ${messageIds.length} messages...`);

    // 2. Merge Forward
    // API: POST https://open.feishu.cn/open-apis/im/v1/messages/merge_forward
    let receiveIdType = 'open_id';
    if (options.target.startsWith('oc_')) receiveIdType = 'chat_id';

    const forwardRes = await post(`https://open.feishu.cn/open-apis/im/v1/messages/merge_forward?receive_id_type=${receiveIdType}`, {
      receive_id: options.target,
      message_id_list: messageIds
    }, token);

    if (forwardRes.code !== 0) {
      console.error("Forward failed:", forwardRes);
      process.exit(1);
    }

    console.log("Successfully forwarded messages!");

  } catch (e) {
    console.error("Error:", e);
    process.exit(1);
  }
}

main();
```

### package.json

```json
{
  "name": "feishu-chat-forwarder",
  "version": "1.0.3",
  "description": "Feishu Chat Merge Forwarder",
  "main": "index.js",
  "dependencies": {
    "commander": "^9.0.0"
  }
}
```

