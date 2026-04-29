---
name: helpscout
description: Fetch and reply to Helpscout conversations
metadata:
  {
    "openclaw":
      {
        "requires": { "env": ["API_KEY", "APP_SECRET", "INBOX_IDS"] },
      },
  }
---

# Helpscout Skill

## Description

This skill interacts with Helpscout to fetch conversations from specific inboxes and send replies. It is designed to streamline customer support operations directly from OpenClaw.

## Features
- Fetch conversations from multiple Helpscout inboxes
- Send replies to conversations (customer-visible or internal notes)
- Filter by status, folder, assignee, customer, tags, and more
- Sort conversations by various fields
- Embed thread data directly in the response
- Securely authenticate using an API key and App Secret
- Handle potential errors like invalid credentials or network issues gracefully

## Setup Instructions

To use this skill, you need to configure Helpscout credentials and specify the IDs of the inboxes you want to fetch conversations from.

### 1. Retrieve Helpscout API Key & App Secret
1. Go to your Helpscout account.
2. Navigate to **Manage > Apps**.
3. Create or open your app to retrieve the following details:
   - **API Key**
   - **App Secret**

### 2. Collect Inbox IDs
1. Retrieve the IDs of the inboxes you want to fetch conversations from using Helpscout's [API documentation](https://developer.helpscout.com/).

### 3. Save Credentials in OpenClaw
Use the following command to save your Helpscout credentials:

```bash
cat ~/.openclaw/openclaw.json | jq '.skills.entries.helpscout = {
  enabled: true,
  env: {
    API_KEY: "your-api-key",
    APP_SECRET: "your-app-secret",
    INBOX_IDS: ["inbox-id-1", "inbox-id-2"]
  }
}' | openclaw gateway config.apply
```

### 4. Verify Configuration
To ensure the credentials are properly set, check your configuration:

```bash
openclaw gateway config.get
```
Make sure the `helpscout` object looks correct (avoid sharing the `API_KEY` or `APP_SECRET`).

## Usage

### Basic Usage
Fetch all active conversations from configured inboxes:

```javascript
const { fetchAllInboxes } = require('./index.js');

// Fetch all active conversations (default)
const results = await fetchAllInboxes();
```

### Advanced Filtering

```javascript
const { fetchConversations } = require('./index.js');

// Fetch closed conversations from a specific inbox
const conversations = await fetchConversations(321755, {
  status: 'closed',
  sortField: 'modifiedAt',
  sortOrder: 'desc',
  page: 1
});

// Fetch conversations assigned to a specific user
const assigned = await fetchConversations(321755, {
  assignedTo: 782728,
  status: 'active'
});

// Fetch conversations with a specific tag
const tagged = await fetchConversations(321755, {
  tag: 'urgent',
  status: 'active'
});

// Fetch conversations with embedded threads
const withThreads = await fetchConversations(321755, {
  embed: 'threads',
  status: 'active'
});

// Advanced search query
const searched = await fetchConversations(321755, {
  query: '(customerEmail:user@example.com)',
  status: 'all'
});
```

### Sending Replies

```javascript
const { sendReply } = require('./index.js');

// Send a customer-visible reply (will send email)
await sendReply(3227506031, {
  text: 'Hi there,\n\nThanks for your message!\n\nBest regards,',
  inboxId: 321755  // Required to auto-fetch customer ID
});

// Send a reply without emailing the customer (imported)
await sendReply(3227506031, {
  text: 'Draft reply - not sent to customer yet',
  customerId: 856475517,  // Or provide inboxId to auto-fetch
  imported: true
});

// Send a reply and close the conversation
await sendReply(3227506031, {
  text: 'All done! Let me know if you need anything else.',
  inboxId: 321755,
  status: 'closed'
});

// Create an internal note
const { createNote } = require('./index.js');
await createNote(3227506031, 'Internal note: Customer called, issue resolved.');
```

### sendReply Options

| Parameter | Type | Description |
|-----------|------|-------------|
| `text` | string | **Required.** The reply text (HTML supported) |
| `inboxId` | number | Inbox ID - required if `customerId` not provided (auto-fetches customer) |
| `customerId` | number | Customer ID - if not provided, will be auto-fetched using `inboxId` |
| `imported` | boolean | Mark as imported (won't email customer). Default: `false` |
| `status` | string | Conversation status after reply: `active`, `pending`, `closed`. Optional. |
| `userId` | number | User ID sending the reply. Optional (defaults to authenticated user). |

### createNote

| Parameter | Type | Description |
|-----------|------|-------------|
| `text` | string | **Required.** The note text (HTML supported) |

### Available Options (fetchConversations)

| Parameter | Type | Description |
|-----------|------|-------------|
| `status` | string | Filter by status: `active`, `pending`, `closed`, `spam`, or `all` (default: `active`) |
| `folderId` | number | Filter by folder ID |
| `assignedTo` | number | Filter by user ID |
| `customerId` | number | Filter by customer ID |
| `number` | number | Filter by conversation number |
| `modifiedSince` | string | ISO8601 date to filter conversations modified after this date |
| `sortField` | string | Sort field: `createdAt`, `mailboxId`, `modifiedAt`, `number`, `score`, `status`, `subject` (default: `createdAt`) |
| `sortOrder` | string | Sort order: `asc` or `desc` (default: `desc`) |
| `tag` | string | Filter by tag name |
| `query` | string | Advanced search query in `fieldId:value` format |
| `embed` | string | Comma-separated list of resources to embed: `threads` |
| `page` | number | Page number for pagination (default: 1) |



### Security Best Practices
- Never hardcode credentials into your codebase.
- Use OpenClaw's `config.apply` system for securely managing sensitive details.
- Avoid sharing sensitive parts of your configuration output (`API_KEY` and `APP_SECRET`) with others.

## Contribution Guidelines
- Ensure compliance with Helpscout's API usage policies.
- Add documentation for any new features added.

## [Additional Markdown]

### references/helpscout-api.md

# HelpScout API Documentation Reference

This file contains quick-reference details for interacting with the HelpScout API.

## Authentication
- **Bearer Token**
- Base URL: `https://api.helpscout.net`

Headers:
```http
Authorization: Bearer YOUR_API_KEY
Content-Type: application/json
```

## Endpoints

### 1. List Conversations
- **Endpoint:** `/v2/conversations`
- **Method:** GET
- **Description:** Fetch a list of all conversations.

### 2. Create Conversation
- **Endpoint:** `/v2/conversations`
- **Method:** POST
- **Body:**
```json
{
    "subject": "Test Conversation",
    "status": "active",
    "type": "email"
}
```
- **Description:** Create a new conversation.

### 3. Update Conversation
- **Endpoint:** `/v2/conversations/{id}`
- **Method:** PATCH
- **Description:** Update an existing conversation using its ID.

## Best Practices
- Use pagination when fetching large datasets.
- Handle rate-limiting errors (HTTP 429) by retrying after a delay.

## References
- Full API Documentation: [HelpScout API Docs](https://developer.helpscout.com/)


## [Inlined Source Files]

### __mocks__/openclaw-config.js

```javascript
// Mock openclaw-config for testing
const config = {
  get: jest.fn((key) => {
    const mockConfig = {
      "helpscout.API_KEY": "mock-api-key",
      "helpscout.APP_SECRET": "mock-app-secret",
      "helpscout.INBOX_IDS": ["mock-inbox-id-1", "mock-inbox-id-2"]
    };
    return mockConfig[key];
  })
};

module.exports = config;
```

### _meta.json

```json
{
  "owner": "fabiensebban",
  "slug": "helpscout",
  "displayName": "Helpscout",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771099184149,
    "commit": "https://github.com/openclaw/skills/commit/ee3699df6450686e63dfb30322458ac106892c80"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770676968943,
      "commit": "https://github.com/openclaw/skills/commit/413c5a998f37f5798ac1211134ef67d758c101d4"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769983038201,
      "commit": "https://github.com/clawdbot/skills/commit/10990a6dc969b131dcd476d34f9b99c7da6754ec"
    }
  ]
}
```

### config.schema.json

```json
{
  "helpscout": {
    "API_KEY": {
      "description": "Your Helpscout API Key",
      "required": true,
      "sensitive": true
    },
    "APP_SECRET": {
      "description": "Your Helpscout App Secret",
      "required": true,
      "sensitive": true
    },
    "INBOX_IDS": {
      "description": "An array of Helpscout Inbox IDs to fetch conversations from",
      "required": true,
      "sensitive": false
    }
  }
}
```

### index.js

```javascript
const { getCredentials } = require('./scripts/getCredentials');
const { getToken } = require('./scripts/getToken');
const { fetchConversations } = require('./scripts/fetchConversations');
const { sendReply, createNote } = require('./scripts/sendReply');

/**
 * Fetch conversations from all configured inboxes
 * @param {Object} options - Optional query parameters (see fetchConversations for details)
 * @returns {Promise<Array>} - Array of results, one per inbox
 */
async function fetchAllInboxes(options = {}) {
  const { inboxIds } = getCredentials();
  const results = await Promise.all(
    inboxIds.map(inboxId => fetchConversations(inboxId, options))
  );
  return results;
}

module.exports = { 
  getCredentials, 
  getToken, 
  fetchConversations,
  fetchAllInboxes,
  sendReply,
  createNote
};
```

### jest.config.js

```javascript
module.exports = {
  testEnvironment: 'node',
  transformIgnorePatterns: ["/node_modules/(?!node-fetch)/"]
};
```

### package.json

```json
{
  "name": "helpscout",
  "version": "1.0.1",
  "private": true,
  "scripts": {
    "test": "jest"
  },
  "devDependencies": {
    "clawdhub": "^0.3.0",
    "jest": "^29.0.0",
    "nock": "^13.0.0"
  },
  "dependencies": {
    "node-fetch": "^2.6.8",
    "undici": "^7.20.0"
  }
}
```

### scripts/fetchConversations.js

```javascript
const fetch = require('node-fetch');
const { getToken } = require('./getToken');

// Fetch conversations from a specific inbox
async function fetchConversations({ inboxId = null,
                                    status = null,
                                    folderId = null,
                                    assignedTo = null,
                                    customerId = null,
                                    number = null,
                                    modifiedSince = null,
                                    sortField = null,
                                    sortOrder = null,
                                    tag = null,
                                    query = null,
                                    page = null}) {
  const token = await getToken();
  const parameters = new URLSearchParams({
    mailbox: inboxId,
    status: status,
    folderId: folderId,
    assignedTo: assignedTo,
    customerId: customerId,
    number: number,
    modifiedSince: modifiedSince,
    sortField: sortField,
    sortOrder: sortOrder,
    tag: tag,
    query: query,
    page: page
  });

  // Filter out null parameters
  for (const [key, value] of parameters.entries()) {
    if (value === null) {
      parameters.delete(key);
    }
  }

  const response = await fetch(`https://api.helpscout.net/v2/conversations?${parameters}`, {
    method: 'GET',
    headers: {
      'Authorization': `Bearer ${token}`
    }
  });

  if (!response.ok) {
    throw new Error(`Failed to fetch conversations: ${response.status} ${response.statusText}`);
  }

  const conversations = await response.json();
  return conversations;
}

module.exports = { fetchConversations };
```

### scripts/getCredentials.js

```javascript
const config = require('openclaw-config');

// Loads Helpscout API credentials securely
function getCredentials() {
  const apiKey = config.get("helpscout.API_KEY");
  const appSecret = config.get("helpscout.APP_SECRET");
  const inboxIds = config.get("helpscout.INBOX_IDS");

  if (!apiKey || !appSecret || !Array.isArray(inboxIds) || inboxIds.length === 0) {
    throw new Error("Invalid Helpscout credentials. Please configure your API key, app secret, and at least one Inbox ID using the OpenClaw config system.");
  }

  return { apiKey, appSecret, inboxIds };
}

module.exports = { getCredentials };
```

### scripts/getToken.js

```javascript
const fetch = require('node-fetch');
const { getCredentials } = require('./getCredentials');

// Fetch Helpscout OAuth token
async function getToken() {
  const { apiKey, appSecret } = getCredentials();

  const response = await fetch('https://api.helpscout.net/v2/oauth2/token', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/x-www-form-urlencoded'
    },
    body: new URLSearchParams({
      grant_type: 'client_credentials',
      client_id: apiKey,
      client_secret: appSecret
    })
  });

  if (!response.ok) {
    throw new Error(`Failed to get Helpscout token: ${response.status} ${response.statusText}`);
  }

  const data = await response.json();
  return data.access_token;
}

module.exports = { getToken };
```

### scripts/sendReply.js

```javascript
const fetch = require('node-fetch');
const { getToken } = require('./getToken');
const { fetchConversations } = require('./fetchConversations');

/**
 * Get primary customer ID from a conversation
 * @param {number} conversationId - The conversation ID
 * @param {number} inboxId - The inbox ID
 * @returns {Promise<number>} - Customer ID
 */
async function getConversationCustomerId(conversationId, inboxId) {
  const result = await fetchConversations(inboxId, {
    number: conversationId,
    embed: ''
  });
  
  if (!result._embedded || !result._embedded.conversations || result._embedded.conversations.length === 0) {
    throw new Error(`Conversation ${conversationId} not found`);
  }
  
  const conversation = result._embedded.conversations[0];
  return conversation.primaryCustomer.id;
}

/**
 * Create a note on a Helpscout conversation
 * @param {number} conversationId - The conversation ID
 * @param {string} text - The note text (plain text or HTML)
 * @returns {Promise<Object>} - Response from Helpscout API
 */
async function createNote(conversationId, text) {
  if (!text) {
    throw new Error('Note text is required');
  }

  const token = await getToken();

  const payload = {
    text: text
  };

  const response = await fetch(`https://api.helpscout.net/v2/conversations/${conversationId}/notes`, {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify(payload)
  });

  if (!response.ok) {
    const errorBody = await response.text();
    throw new Error(`Failed to create note: ${response.status} ${response.statusText} - ${errorBody}`);
  }

  // 201 Created - location header contains the new resource ID
  const location = response.headers.get('location');
  const noteId = location ? location.split('/').pop() : null;

  return {
    success: true,
    conversationId,
    noteId,
    status: response.status,
    statusText: response.statusText
  };
}

/**
 * Send a customer-visible reply to a Helpscout conversation
 * @param {number} conversationId - The conversation ID
 * @param {Object} options - Reply options
 * @param {string} options.text - The reply text (plain text or HTML)
 * @param {number} [options.inboxId] - Inbox ID (required if customerId not provided - will auto-fetch customer)
 * @param {number} [options.customerId] - Customer ID (if not provided, will be fetched from conversation)
 * @param {boolean} [options.imported=false] - Mark as imported (won't send email to customer)
 * @param {string} [options.status] - Conversation status after reply: 'active', 'pending', 'closed'
 * @param {number} [options.userId] - User ID sending the reply (defaults to authenticated user)
 * @returns {Promise<Object>} - Response from Helpscout API
 
  NOTE: For now, this skill is not allowed the send replies, so this function is not exported.
        Only notes can be created in a Helpscout ticket.
*/
async function sendReply(conversationId, options = {}) {
  const { text, inboxId, customerId, imported = false, status, userId } = options;

  if (!text) {
    throw new Error('Reply text is required');
  }

  // Get customer ID if not provided
  let customerIdToUse = customerId;
  if (!customerIdToUse) {
    if (!inboxId) {
      throw new Error('Either customerId or inboxId must be provided');
    }
    customerIdToUse = await getConversationCustomerId(conversationId, inboxId);
  }

  const token = await getToken();

  const payload = {
    text: text,
    imported: imported,
    customer: {
      id: customerIdToUse
    }
  };

  // Set status if provided
  if (status) {
    payload.status = status;
  }

  // Set user if provided
  if (userId) {
    payload.user = userId;
  }

  const response = await fetch(`https://api.helpscout.net/v2/conversations/${conversationId}/reply`, {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify(payload)
  });

  if (!response.ok) {
    const errorBody = await response.text();
    throw new Error(`Failed to send reply: ${response.status} ${response.statusText} - ${errorBody}`);
  }

  // 201 Created - location header contains the new resource ID
  const location = response.headers.get('location');
  const replyId = location ? location.split('/').pop() : null;

  return {
    success: true,
    conversationId,
    replyId,
    customerId: customerIdToUse,
    status: response.status,
    statusText: response.statusText
  };
}

module.exports = { /* sendReply ,*/ createNote };
```

### tests/token.test.js

```javascript
jest.mock('openclaw-config'); // Automatically mock openclaw-config
const nock = require('nock');
const { getToken } = require('../index');

describe('Helpscout Skill Tests with Mocked Config', () => {
  beforeEach(() => {
    nock.cleanAll();
  });

  afterAll(() => {
    nock.restore();
  });

  test('Should fetch Helpscout OAuth token', async () => {
    nock('https://api.helpscout.net')
      .post('/v2/oauth2/token')
      .reply(200, { access_token: 'mocked-token' });

    const token = await getToken();
    expect(token).toBe('mocked-token');
  });

  test('Should throw error for invalid credentials', async () => {
    nock('https://api.helpscout.net')
      .post('/v2/oauth2/token')
      .reply(400, { error: 'invalid_client' });

    await expect(getToken()).rejects.toThrow('Failed to get Helpscout token');
  });

  test('Should handle network errors gracefully', async () => {
    nock('https://api.helpscout.net')
      .post('/v2/oauth2/token')
      .replyWithError('Network error');

    await expect(getToken()).rejects.toThrow('request to https://api.helpscout.net/v2/oauth2/token failed, reason: Network error');
  });
});
```

