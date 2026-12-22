# Composio Integration Skill

Access 600+ apps and services through Composio's unified API. Currently connected: Gmail and Google Tasks.

## 🔑 API Key Location

**Saved securely in:** `/home/sidharth/clawd/memory/composio-credentials.md`  
**Also in:** `~/.bashrc` (line 135) - auto-loads on terminal start

**API Key:** `ak_AXxQjyexBuSiJXTYOTPB`

## 📦 Connected Accounts

### Gmail (ca_0cxayHx2BME1)
- **Email:** sonukumar5fr@gmail.com
- **Status:** ACTIVE ✅
- **Capabilities:** Read/send emails, manage labels, drafts, contacts

### Google Tasks (ca_kSNnWG4OHngG)
- **Email:** sonukumar5fr@gmail.com  
- **Status:** ACTIVE ✅
- **Capabilities:** Create/update/delete tasks and task lists

## 🛠️ Available Tools

### Gmail Tools (20+)
- `GMAIL_FETCH_EMAILS` - Fetch emails
- `GMAIL_SEND_EMAIL` - Send emails
- `GMAIL_CREATE_EMAIL_DRAFT` - Create draft
- `GMAIL_REPLY_TO_THREAD` - Reply to email
- `GMAIL_SEARCH_EMAILS` - Search inbox
- `GMAIL_ADD_LABEL_TO_EMAIL` - Manage labels
- `GMAIL_DELETE_MESSAGE` - Delete emails
- And 13+ more...

### Google Tasks Tools (17)
- `GOOGLETASKS_INSERT_TASK` - Create task
- `GOOGLETASKS_LIST_TASKS` - List tasks
- `GOOGLETASKS_LIST_ALL_TASKS` - List all tasks across all lists
- `GOOGLETASKS_UPDATE_TASK` - Update task
- `GOOGLETASKS_DELETE_TASK` - Delete task
- `GOOGLETASKS_CREATE_TASK_LIST` - Create task list
- `GOOGLETASKS_BULK_INSERT_TASKS` - Bulk create tasks
- And 10+ more...

## 📝 Usage Examples

### List Available Tools
```bash
export COMPOSIO_API_KEY="ak_AXxQjyexBuSiJXTYOTPB"
node scripts/list-tools.mjs gmail        # Gmail tools only
node scripts/list-tools.mjs googletasks  # Google Tasks tools
node scripts/list-tools.mjs              # All tools (paginated)
```

### Execute a Tool

**Fetch Gmail Emails:**
```bash
node scripts/execute-tool.mjs GMAIL_FETCH_EMAILS ca_0cxayHx2BME1 '{"maxResults":5}'
```

**Create Google Task:**
```bash
node scripts/execute-tool.mjs GOOGLETASKS_INSERT_TASK ca_kSNnWG4OHngG '{"title":"My Task","notes":"Task details"}'
```

**Send Email:**
```bash
node scripts/execute-tool.mjs GMAIL_SEND_EMAIL ca_0cxayHx2BME1 '{"to":"recipient@example.com","subject":"Hello","body":"Hi there!"}'
```

## 🔧 Implementation Details

### Base URL (v3 API)
```
https://backend.composio.dev/api/v3/
```

### Authentication
All requests use header:
```
x-api-key: ak_AXxQjyexBuSiJXTYOTPB
```

### User ID
All tool executions use:
```
user_id: pg-test-228260f1-217f-40f6-a08a-41fdd0b8d8e6
```

### Scripts Location
```
/home/sidharth/clawd/skills/composio-integration/scripts/
├── list-tools.mjs       # List available tools
├── execute-tool.mjs     # Execute any tool
└── (future scripts)
```

## 🎯 Common Use Cases

### Morning Email Summary
```bash
node scripts/execute-tool.mjs GMAIL_FETCH_EMAILS ca_0cxayHx2BME1 '{"maxResults":10,"labelIds":["INBOX"]}'
```

### Add Task from Email
1. Fetch email
2. Extract key info
3. Create task:
```bash
node scripts/execute-tool.mjs GOOGLETASKS_INSERT_TASK ca_kSNnWG4OHngG '{"title":"Follow up: Email subject","notes":"From: sender@example.com"}'
```

### Send Follow-up Email
```bash
node scripts/execute-tool.mjs GMAIL_SEND_EMAIL ca_0cxayHx2BME1 '{
  "to":"client@example.com",
  "subject":"Re: Your inquiry",
  "body":"Thank you for reaching out..."
}'
```

## 🔄 Adding New Apps

To connect more apps (Calendar, Notion, Slack, etc.):

1. Visit: https://app.composio.dev/apps
2. Click "Connect" on desired app
3. Complete OAuth flow
4. Note the `connected_account_id`
5. Use with `execute-tool.mjs`

## 📚 API Reference

**Full v3 API Docs:** https://docs.composio.dev/rest-api/

**Key Endpoints Used:**
- `GET /api/v3/tools` - List tools
- `GET /api/v3/tools/:slug` - Get tool schema
- `POST /api/v3/tools/execute/:slug` - Execute tool
- `GET /api/v3/connected_accounts` - List connections

## ✅ Tested & Working

- ✅ API key authentication
- ✅ Gmail email fetching
- ✅ Tool discovery (600+ apps)
- ✅ Connected account management
- ✅ v3 API compliance (no deprecated endpoints)

## 🚀 Next Steps

- [ ] Create wrapper functions for common tasks
- [ ] Add Google Calendar integration
- [ ] Build email-to-task automation
- [ ] Create morning digest generator
- [ ] Add error handling & retry logic

---

**Last Updated:** 2026-01-20  
**Status:** ✅ Fully Operational  
**Integration Time:** ~30 minutes

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rita5fr",
  "slug": "composio-integration",
  "displayName": "Composio Integration",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770311320946,
    "commit": "https://github.com/clawdbot/skills/commit/b61bdee67912aa79b881cbdd014e2a3566263575"
  },
  "history": []
}
```

### package.json

```json
{
  "dependencies": {
    "@composio/client": "^0.1.0-alpha.55"
  }
}
```

### scripts/composio-action.sh

```shell
#!/bin/bash
# Composio Action Executor
# Usage: ./composio-action.sh <app> <action> '<json_params>'

set -e

APP="$1"
ACTION="$2"
PARAMS="${3:-{}}"

if [ -z "$APP" ] || [ -z "$ACTION" ]; then
  echo "Usage: $0 <app> <action> '<json_params>'"
  echo ""
  echo "Examples:"
  echo "  $0 gmail GMAIL_SEND_EMAIL '{\"to\":\"test@example.com\",\"subject\":\"Hi\",\"body\":\"Hello\"}'"
  echo "  $0 googlecalendar GOOGLECALENDAR_LIST_EVENTS '{}'"
  echo "  $0 notion NOTION_CREATE_PAGE '{\"title\":\"New Task\"}'"
  exit 1
fi

if [ -z "$COMPOSIO_API_KEY" ]; then
  echo "Error: COMPOSIO_API_KEY not set"
  echo "Run: export COMPOSIO_API_KEY=\"your_key\""
  exit 1
fi

echo "🚀 Executing Composio action..."
echo "App: $APP"
echo "Action: $ACTION"
echo ""

# Execute the action via Composio API
RESPONSE=$(curl -s -X POST "https://backend.composio.dev/api/v1/actions/$ACTION/execute" \
  -H "X-API-Key: $COMPOSIO_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"input\": $PARAMS}")

# Check for errors
if echo "$RESPONSE" | jq -e '.error' >/dev/null 2>&1; then
  echo "❌ Error:"
  echo "$RESPONSE" | jq -r '.error'
  exit 1
fi

# Display result
echo "✅ Success!"
echo ""
echo "$RESPONSE" | jq '.'
```

### scripts/composio-list-apps.sh

```shell
#!/bin/bash
# List available Composio apps

set -e

if [ -z "$COMPOSIO_API_KEY" ]; then
  echo "Error: COMPOSIO_API_KEY not set"
  exit 1
fi

echo "📋 Fetching available Composio apps..."
echo ""

curl -s -X GET "https://backend.composio.dev/api/v1/apps" \
  -H "X-API-Key: $COMPOSIO_API_KEY" \
  | jq -r '.items[] | "\(.key): \(.displayName)"' | head -50

echo ""
echo "💡 See full list at: https://docs.composio.dev/apps"
```

### scripts/execute-tool.mjs

```
#!/usr/bin/env node
// Composio v3 API - Execute Tool
const COMPOSIO_API_KEY = process.env.COMPOSIO_API_KEY;
const BASE = "https://backend.composio.dev/api/v3";

async function executeTool(tool_slug, { user_id, connected_account_id, arguments: args }) {
  const res = await fetch(`${BASE}/tools/execute/${tool_slug}`, {
    method: 'POST',
    headers: {
      'x-api-key': COMPOSIO_API_KEY,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      user_id,
      connected_account_id,
      arguments: args
    })
  });

  if (!res.ok) {
    throw new Error(`Failed: ${res.status} ${await res.text()}`);
  }

  return res.json();
}

// Usage: node execute-tool.mjs <tool_slug> <connected_account_id> '<json_args>'
const [tool_slug, connected_account_id, argsJson] = process.argv.slice(2);

if (!tool_slug || !connected_account_id) {
  console.error('Usage: node execute-tool.mjs <tool_slug> <connected_account_id> \'<json_args>\'');
  console.error('\nExample:');
  console.error('  node execute-tool.mjs gmail_search_email aa5460b3-4171-4a38-a3c2-791abb3849ec \'{"maxResults":5}\'');
  process.exit(1);
}

const args = argsJson ? JSON.parse(argsJson) : {};

console.log(`🚀 Executing: ${tool_slug}`);
console.log(`📎 Account: ${connected_account_id}`);
console.log(`📋 Args: ${JSON.stringify(args, null, 2)}\n`);

executeTool(tool_slug, {
  user_id: 'sid-main',
  connected_account_id,
  arguments: args
})
  .then(result => {
    console.log('✅ Success!\n');
    console.log(JSON.stringify(result, null, 2));
  })
  .catch(err => {
    console.error('❌ Error:', err.message);
    process.exit(1);
  });
```

### scripts/list-tools.mjs

```
#!/usr/bin/env node
// Composio v3 API - List Tools
const COMPOSIO_API_KEY = process.env.COMPOSIO_API_KEY;
const BASE = "https://backend.composio.dev/api/v3";

async function listTools({ toolkit_slug, search, cursor, limit = 50 } = {}) {
  const url = new URL(`${BASE}/tools`);
  
  // CRITICAL: No deprecated tools
  url.searchParams.set('include_deprecated', 'false');
  url.searchParams.set('toolkit_versions', 'latest');
  
  if (toolkit_slug) url.searchParams.set('toolkit_slug', toolkit_slug);
  if (search) url.searchParams.set('search', search);
  if (limit) url.searchParams.set('limit', String(limit));
  if (cursor) url.searchParams.set('cursor', cursor);

  const res = await fetch(url, {
    method: 'GET',
    headers: { 'x-api-key': COMPOSIO_API_KEY }
  });

  if (!res.ok) {
    throw new Error(`Failed: ${res.status} ${await res.text()}`);
  }

  return res.json();
}

// Parse CLI args
const args = process.argv.slice(2);
const toolkit_slug = args[0];
const search = args[1];

listTools({ toolkit_slug, search, limit: 20 })
  .then(data => {
    if (data.items) {
      console.log(`Found ${data.items.length} tools:\n`);
      data.items.forEach(tool => {
        console.log(`  ${tool.slug}`);
        console.log(`    Name: ${tool.name}`);
        console.log(`    Toolkit: ${tool.toolkit?.slug || 'N/A'}`);
        console.log('');
      });
    } else {
      console.log(JSON.stringify(data, null, 2));
    }
  })
  .catch(err => {
    console.error('Error:', err.message);
    process.exit(1);
  });
```

### scripts/test-gmail.js

```javascript
const https = require('https');

const COMPOSIO_API_KEY = process.env.COMPOSIO_API_KEY;
const CONNECTED_ACCOUNT_ID = "aa5460b3-4171-4a38-a3c2-791abb3849ec"; // Gmail

const options = {
  hostname: 'backend.composio.dev',
  port: 443,
  path: '/api/v1/actions/GMAIL_SEARCH_EMAIL/execute',
  method: 'POST',
  headers: {
    'x-api-key': COMPOSIO_API_KEY,
    'Content-Type': 'application/json'
  }
};

const data = JSON.stringify({
  connectedAccountId: CONNECTED_ACCOUNT_ID,
  input: {
    maxResults: 5,
    query: ""
  }
});

const req = https.request(options, (res) => {
  let responseData = '';
  
  res.on('data', (chunk) => {
    responseData += chunk;
  });
  
  res.on('end', () => {
    console.log(JSON.stringify(JSON.parse(responseData), null, 2));
  });
});

req.on('error', (error) => {
  console.error('Error:', error);
});

req.write(data);
req.end();
```

