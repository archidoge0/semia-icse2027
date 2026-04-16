---
name: google-workspace-byok
description: |
  Google Calendar and Gmail integration using your own GCP project credentials (BYoK — Bring Your Own Key).
  Direct OAuth2 auth against your own Google Cloud project. Read calendars, events, and emails across multiple Google accounts.
  Use this skill when users want to check their calendar, read emails, or manage schedules.
  Supports: listing/reading emails, Gmail search queries, downloading attachments, extracting text from PDF attachments,
  listing calendars, listing/getting events, checking free/busy status, and managing multiple Google accounts.
---

# Google Workspace BYoK (Bring Your Own Key)

Direct Google Calendar and Gmail API access using your own GCP project OAuth2 credentials. Supports multiple Google accounts.

## Prerequisites

- **Node.js** (v18+)
- A **Google Cloud project** with Calendar and Gmail APIs enabled
- OAuth2 **Desktop app** credentials from your GCP project

## Setup

### Step 1: Install Dependencies

```bash
cd {baseDir}/scripts && npm install
```

This installs `googleapis` (Google API client) and `mupdf` (PDF text extraction for email attachments).

### Step 2: Create a Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com) and create a new project (or use an existing one)
2. Enable the **Google Calendar API** and **Gmail API**:
   - Go to **APIs & Services → Library**
   - Search for "Google Calendar API" → click **Enable**
   - Search for "Gmail API" → click **Enable**

### Step 3: Configure the OAuth Consent Screen

1. Go to **Google Auth Platform → Audience** ([direct link](https://console.cloud.google.com/auth/audience))
2. If prompted, configure the consent screen:
   - **App name**: anything (e.g., "OpenClaw")
   - **User support email**: your email
   - **Scopes**: skip (the auth script requests scopes at runtime)
3. If your app is in **Testing** publishing status (the default), add every Google account you want to authorize as a **test user**:
   - Under **Test users**, click **Add users**
   - Enter the email addresses of each account you'll connect
   - Save

> **⚠️ Important:** Apps in "Testing" status have a **7-day token expiry**. To get long-lived tokens, publish your app to "Production" in the Audience settings. For personal Gmail accounts (External user type), you can skip Google's verification review — you'll just see an "unverified app" warning during consent. This is fine for personal use.

### Step 4: Create OAuth Credentials

1. Go to **Google Auth Platform → Clients** ([direct link](https://console.cloud.google.com/auth/clients))
2. Click **Create Client** → choose **Desktop app** as the application type
3. Name it whatever you like (e.g., "OpenClaw")
4. Click **Create** and **download the credentials JSON**
5. Run the setup script:

```bash
node {baseDir}/scripts/setup.js --credentials /path/to/downloaded-credentials.json
```

This copies your credentials to `~/.openclaw/google-workspace-byok/credentials.json`.

### Step 5: Authorize Google Accounts

For each Google account you want to connect:

```bash
node {baseDir}/scripts/auth.js --account <label>
```

The `<label>` is a friendly name you'll use to reference this account (e.g., "personal", "work", "household").

**Auth flow:**
1. The script prints an authorization URL
2. Open the URL in your browser and sign in with the Google account
3. Grant the requested permissions
4. You'll be redirected to `http://localhost/...` — **the page won't load, and that's expected**
5. Copy the **full URL** from your browser's address bar and paste it back into the script
6. The script exchanges the code for tokens and saves them

**Scopes requested (default — read/write):**
- `calendar` — Full read/write access to Google Calendar
- `gmail.readonly` — Read-only access to Gmail

Pass `--readonly` to request read-only calendar access instead.

Tokens are stored in `~/.openclaw/google-workspace-byok/tokens/<label>.json`.

## Usage

All scripts are in `{baseDir}/scripts/`. Run them with `node`.

### Calendar

```bash
# List all calendars
node {baseDir}/scripts/calendar.js --account <label> --action list-calendars

# List upcoming events (default: next 7 days, primary calendar)
node {baseDir}/scripts/calendar.js --account <label> --action events

# List events with options
node {baseDir}/scripts/calendar.js --account <label> --action events --calendar <calendarId> --days <number> --max <number>

# Get a specific event
node {baseDir}/scripts/calendar.js --account <label> --action get-event --calendar <calendarId> --event-id <eventId>

# Check free/busy
node {baseDir}/scripts/calendar.js --account <label> --action freebusy --days <number>
```

### Gmail

```bash
# List recent emails (default: 10)
node {baseDir}/scripts/gmail.js --account <label> --action list

# Search emails
node {baseDir}/scripts/gmail.js --account <label> --action list --query "from:someone@example.com" --max 20

# Read a specific email (includes attachment metadata with IDs)
node {baseDir}/scripts/gmail.js --account <label> --action read --message-id <messageId>

# Download all attachments from an email
node {baseDir}/scripts/gmail.js --account <label> --action attachment --message-id <messageId> --out-dir /tmp/attachments

# Download a specific attachment
node {baseDir}/scripts/gmail.js --account <label> --action attachment --message-id <messageId> --attachment-id <id> --out-dir /tmp

# List labels
node {baseDir}/scripts/gmail.js --account <label> --action labels
```

Gmail search uses the same query syntax as the Gmail web search box (e.g., `is:unread`, `from:`, `newer_than:1d`, `has:attachment`).

### Reading PDF Attachments

The skill includes `mupdf` for extracting text from PDF attachments — useful for newsletters, invoices, school letters, etc. It handles multilingual text (Japanese, Chinese, etc.) well.

```bash
# 1. Download the attachment
mkdir -p /tmp/attachments
node {baseDir}/scripts/gmail.js --account <label> --action attachment --message-id <id> --out-dir /tmp/attachments

# 2. Extract text from the PDF
node --input-type=module -e "
import * as mupdf from '{baseDir}/scripts/node_modules/mupdf/dist/mupdf.js';
import fs from 'fs';
const data = fs.readFileSync('/tmp/attachments/filename.pdf');
const doc = mupdf.Document.openDocument(data, 'application/pdf');
for (let i = 0; i < doc.countPages(); i++) {
  const page = doc.loadPage(i);
  console.log(page.toStructuredText('preserve-whitespace').asText());
}
"
```

> **Note:** `mupdf` is an ESM module — use `node --input-type=module` with `import` syntax, not `require()`.

### Account Management

```bash
# List configured accounts
node {baseDir}/scripts/accounts.js --action list

# Check token status
node {baseDir}/scripts/accounts.js --action status --account <label>
```

## File Layout

```
~/.openclaw/google-workspace-byok/
├── credentials.json          # Your GCP OAuth credentials
└── tokens/
    ├── personal.json          # Token for "personal" account
    └── work.json              # Token for "work" account
```

## Troubleshooting

### `Error 403: access_denied` — "has not completed the Google verification process"
Your app is in **Testing** mode and the Google account isn't listed as a test user. Fix: **Google Auth Platform → Audience → Test users → Add** the email.

### `Error: invalid_grant`
The refresh token expired or was revoked. Re-run `node {baseDir}/scripts/auth.js --account <label>` to re-authorize.

### Tokens expire after 7 days
Apps in "Testing" publishing status issue tokens that expire after 7 days. Publish your app to "Production" for long-lived tokens. For personal Gmail (External user type), you can skip verification and just accept the "unverified app" warning.

### `Error: redirect_uri_mismatch`
Your credentials.json doesn't include `http://localhost` as a redirect URI. Edit your OAuth client in GCP Console → **Authorized redirect URIs** → add `http://localhost`.

### `npm install` fails or `mupdf` won't install
`mupdf` requires a C++ build toolchain on some platforms. If it fails, you can still use all other features — PDF text extraction is the only feature that requires it. Try: `npm install --ignore-scripts` to skip native compilation, then install `mupdf` separately if needed.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kyesh",
  "slug": "google-workspace-byok",
  "displayName": "Google Workspace BYOK",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771212623293,
    "commit": "https://github.com/openclaw/skills/commit/85b96f969e6b877da3298ad94c28a85b94a129ea"
  },
  "history": []
}
```

### scripts/accounts.js

```javascript
/**
 * Account management script — list and check status of configured accounts.
 * 
 * Usage:
 *   node accounts.js --action <action> [options]
 * 
 * Actions:
 *   list                        List all configured accounts
 *   status                      Check token status for an account
 * 
 * Options:
 *   --account <label>           Account label (for status)
 */

const fs = require('fs');
const { google } = require('googleapis');
const {
  CREDENTIALS_PATH,
  listAccounts,
  getAuthClient,
  loadToken,
  parseArgs,
} = require('./shared');

const args = parseArgs(process.argv);
const action = args.action || 'list';

async function run() {
  switch (action) {
    case 'list': {
      const hasCredentials = fs.existsSync(CREDENTIALS_PATH);
      const accounts = listAccounts();

      console.log(JSON.stringify({
        credentialsConfigured: hasCredentials,
        accountCount: accounts.length,
        accounts: accounts.map(label => {
          try {
            const token = loadToken(label);
            return {
              label,
              hasAccessToken: !!token.access_token,
              hasRefreshToken: !!token.refresh_token,
              expiryDate: token.expiry_date
                ? new Date(token.expiry_date).toISOString()
                : null,
              scopes: token.scope ? token.scope.split(' ') : [],
            };
          } catch {
            return { label, error: 'Failed to load token' };
          }
        }),
      }, null, 2));
      break;
    }

    case 'status': {
      if (!args.account) {
        console.error('--account is required for status');
        process.exit(1);
      }

      try {
        const auth = getAuthClient(args.account);
        const oauth2 = google.oauth2({ version: 'v2', auth });
        const userInfo = await oauth2.userinfo.get();

        const token = loadToken(args.account);

        console.log(JSON.stringify({
          account: args.account,
          status: 'active',
          email: userInfo.data.email,
          name: userInfo.data.name,
          picture: userInfo.data.picture,
          scopes: token.scope ? token.scope.split(' ') : [],
          expiryDate: token.expiry_date
            ? new Date(token.expiry_date).toISOString()
            : null,
        }, null, 2));
      } catch (err) {
        console.log(JSON.stringify({
          account: args.account,
          status: 'error',
          error: err.message,
        }, null, 2));
      }
      break;
    }

    default:
      console.error(`Unknown action: ${action}`);
      console.error('Available: list, status');
      process.exit(1);
  }
}

run().catch((err) => {
  console.error(`Accounts error: ${err.message}`);
  process.exit(1);
});
```

### scripts/auth.js

```javascript
/**
 * Auth script — runs the OAuth2 consent flow for a Google account.
 * 
 * Uses a manual code-paste flow:
 *   1. Generates an auth URL with redirect to http://localhost
 *   2. User opens URL in browser, authorizes, gets redirected
 *   3. Google redirects to http://localhost (which won't load — that's fine)
 *   4. User copies the full redirect URL (or just the code param) and pastes it back
 *   5. Script exchanges the code for tokens
 * 
 * Usage: node auth.js --account <label>
 */

const readline = require('readline');
const { URL } = require('url');
const {
  SCOPES_READONLY,
  SCOPES_READWRITE,
  loadCredentials,
  saveToken,
  parseArgs,
} = require('./shared');
const { google } = require('googleapis');

const args = parseArgs(process.argv);

if (!args.account) {
  console.error('Usage: node auth.js --account <label>');
  console.error('  label: friendly name like "ken", "household", "work"');
  process.exit(1);
}

const accountLabel = args.account;

// Use a fixed redirect URI for the manual flow
const REDIRECT_URI = 'http://localhost';

async function run() {
  const creds = loadCredentials();

  // Use read/write scopes by default; pass --readonly for read-only
  const scopes = args.readonly ? SCOPES_READONLY : SCOPES_READWRITE;

  const oauth2 = new google.auth.OAuth2(
    creds.client_id,
    creds.client_secret,
    REDIRECT_URI
  );

  const authUrl = oauth2.generateAuthUrl({
    access_type: 'offline',
    scope: scopes,
    prompt: 'consent',
    redirect_uri: REDIRECT_URI,
  });

  console.log(`\nAuthorize the "${accountLabel}" account:\n`);
  console.log(`1. Open this URL in your browser:\n`);
  console.log(authUrl);
  console.log(`\n2. Sign in and grant access.`);
  console.log(`3. You'll be redirected to a page that won't load (http://localhost/...) — that's expected.`);
  console.log(`4. Copy the FULL URL from your browser's address bar and paste it below.\n`);
  console.log(`   (Or just paste the "code" parameter value if you prefer)\n`);

  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout,
  });

  const input = await new Promise((resolve) => {
    rl.question('Paste URL or code here: ', (answer) => {
      rl.close();
      resolve(answer.trim());
    });
  });

  // Extract the authorization code
  let code;
  try {
    // Try parsing as a full URL first
    const url = new URL(input);
    code = url.searchParams.get('code');
    if (!code) {
      throw new Error('No "code" parameter found in URL');
    }
  } catch {
    // Not a valid URL — treat the entire input as the code
    code = input;
  }

  if (!code) {
    console.error('No authorization code provided.');
    process.exit(1);
  }

  console.log('\nExchanging code for tokens...');

  try {
    const { tokens } = await oauth2.getToken({ code, redirect_uri: REDIRECT_URI });
    saveToken(accountLabel, tokens);

    console.log(`\n✓ Account "${accountLabel}" authorized and tokens saved!`);
    console.log(`  Scopes: ${scopes.join(', ')}`);
  } catch (err) {
    console.error(`\n✗ Token exchange failed: ${err.message}`);
    if (err.message.includes('invalid_grant')) {
      console.error('  The code may have expired. Try again with a fresh URL.');
    }
    process.exit(1);
  }
}

run().catch((err) => {
  console.error('Auth error:', err.message);
  process.exit(1);
});
```

### scripts/calendar.js

```javascript
/**
 * Calendar script — read calendar data via Google Calendar API.
 * 
 * Usage:
 *   node calendar.js --account <label> --action <action> [options]
 * 
 * Actions:
 *   list-calendars              List all calendars
 *   events                      List upcoming events
 *   get-event                   Get a specific event
 *   freebusy                    Check free/busy status
 * 
 * Options:
 *   --calendar <id>             Calendar ID (default: "primary")
 *   --days <number>             Number of days to look ahead (default: 7)
 *   --max <number>              Max results (default: 20)
 *   --event-id <id>             Event ID (for get-event)
 *   --query <text>              Search text for events
 */

const { google } = require('googleapis');
const { getAuthClient, parseArgs } = require('./shared');

const args = parseArgs(process.argv);

if (!args.account) {
  console.error('Usage: node calendar.js --account <label> --action <action>');
  process.exit(1);
}

const action = args.action || 'events';
const calendarId = args.calendar || 'primary';
const days = parseInt(args.days || '7', 10);
const maxResults = parseInt(args.max || '20', 10);

async function run() {
  const auth = getAuthClient(args.account);
  const calendar = google.calendar({ version: 'v3', auth });

  switch (action) {
    case 'list-calendars': {
      const res = await calendar.calendarList.list();
      const calendars = res.data.items || [];
      const output = calendars.map(c => ({
        id: c.id,
        summary: c.summary,
        description: c.description || null,
        primary: c.primary || false,
        accessRole: c.accessRole,
        timeZone: c.timeZone,
        backgroundColor: c.backgroundColor,
      }));
      console.log(JSON.stringify(output, null, 2));
      break;
    }

    case 'events': {
      const now = new Date();
      const future = new Date(now.getTime() + days * 24 * 60 * 60 * 1000);
      
      const params = {
        calendarId,
        timeMin: now.toISOString(),
        timeMax: future.toISOString(),
        maxResults,
        singleEvents: true,
        orderBy: 'startTime',
      };
      
      if (args.query) {
        params.q = args.query;
      }

      const res = await calendar.events.list(params);
      const events = (res.data.items || []).map(e => ({
        id: e.id,
        summary: e.summary,
        description: e.description || null,
        location: e.location || null,
        start: e.start.dateTime || e.start.date,
        end: e.end.dateTime || e.end.date,
        allDay: !!e.start.date,
        status: e.status,
        creator: e.creator ? e.creator.email : null,
        organizer: e.organizer ? e.organizer.email : null,
        attendees: (e.attendees || []).map(a => ({
          email: a.email,
          name: a.displayName || null,
          responseStatus: a.responseStatus,
        })),
        htmlLink: e.htmlLink,
        calendarId,
      }));
      
      console.log(JSON.stringify({
        account: args.account,
        calendarId,
        timeRange: { from: now.toISOString(), to: future.toISOString() },
        count: events.length,
        events,
      }, null, 2));
      break;
    }

    case 'get-event': {
      if (!args['event-id']) {
        console.error('--event-id is required for get-event');
        process.exit(1);
      }
      const res = await calendar.events.get({
        calendarId,
        eventId: args['event-id'],
      });
      const e = res.data;
      console.log(JSON.stringify({
        id: e.id,
        summary: e.summary,
        description: e.description || null,
        location: e.location || null,
        start: e.start.dateTime || e.start.date,
        end: e.end.dateTime || e.end.date,
        allDay: !!e.start.date,
        status: e.status,
        creator: e.creator,
        organizer: e.organizer,
        attendees: e.attendees || [],
        recurrence: e.recurrence || null,
        reminders: e.reminders || null,
        htmlLink: e.htmlLink,
      }, null, 2));
      break;
    }

    case 'freebusy': {
      const now = new Date();
      const future = new Date(now.getTime() + days * 24 * 60 * 60 * 1000);
      
      const res = await calendar.freebusy.query({
        requestBody: {
          timeMin: now.toISOString(),
          timeMax: future.toISOString(),
          items: [{ id: calendarId }],
        },
      });

      const busy = res.data.calendars[calendarId]?.busy || [];
      console.log(JSON.stringify({
        account: args.account,
        calendarId,
        timeRange: { from: now.toISOString(), to: future.toISOString() },
        busySlots: busy,
      }, null, 2));
      break;
    }

    default:
      console.error(`Unknown action: ${action}`);
      console.error('Available: list-calendars, events, get-event, freebusy');
      process.exit(1);
  }
}

run().catch((err) => {
  console.error(`Calendar error: ${err.message}`);
  if (err.message.includes('invalid_grant') || err.message.includes('Token has been expired')) {
    console.error(`\nToken may be expired. Re-authorize:\n  node auth.js --account ${args.account}`);
  }
  process.exit(1);
});
```

### scripts/gmail.js

```javascript
/**
 * Gmail script — read emails via Gmail API.
 * 
 * Usage:
 *   node gmail.js --account <label> --action <action> [options]
 * 
 * Actions:
 *   list                        List recent emails
 *   read                        Read a specific email
 *   labels                      List all labels
 *   attachment                  Download an attachment
 * 
 * Options:
 *   --query <text>              Gmail search query (e.g., "is:unread", "from:someone@example.com")
 *   --max <number>              Max results (default: 10)
 *   --message-id <id>           Message ID (for read/attachment)
 *   --attachment-id <id>        Attachment ID (for attachment action)
 *   --filename <name>           Filename to save attachment as
 *   --out-dir <path>            Output directory for attachment (default: /tmp)
 *   --label <id>                Label ID filter (default: INBOX)
 */

const fs = require('fs');
const path = require('path');
const { google } = require('googleapis');
const { getAuthClient, parseArgs } = require('./shared');

const args = parseArgs(process.argv);

if (!args.account) {
  console.error('Usage: node gmail.js --account <label> --action <action>');
  process.exit(1);
}

const action = args.action || 'list';
const maxResults = parseInt(args.max || '10', 10);

/**
 * Decode base64url encoded string
 */
function decodeBase64Url(str) {
  if (!str) return '';
  const base64 = str.replace(/-/g, '+').replace(/_/g, '/');
  return Buffer.from(base64, 'base64').toString('utf8');
}

/**
 * Extract the plain text body from a message payload.
 */
function extractBody(payload) {
  // Simple message with body data
  if (payload.body && payload.body.data) {
    return decodeBase64Url(payload.body.data);
  }

  // Multipart message — look for text/plain first, then text/html
  if (payload.parts) {
    // Try text/plain first
    for (const part of payload.parts) {
      if (part.mimeType === 'text/plain' && part.body && part.body.data) {
        return decodeBase64Url(part.body.data);
      }
    }
    // Recurse into nested multipart
    for (const part of payload.parts) {
      if (part.parts) {
        const nested = extractBody(part);
        if (nested) return nested;
      }
    }
    // Fall back to text/html
    for (const part of payload.parts) {
      if (part.mimeType === 'text/html' && part.body && part.body.data) {
        const html = decodeBase64Url(part.body.data);
        // Strip HTML tags for readability
        return html.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
      }
    }
  }

  return '(no readable body)';
}

/**
 * Get header value by name
 */
function getHeader(headers, name) {
  const h = headers.find(h => h.name.toLowerCase() === name.toLowerCase());
  return h ? h.value : null;
}

async function run() {
  const auth = getAuthClient(args.account);
  const gmail = google.gmail({ version: 'v1', auth });

  switch (action) {
    case 'list': {
      const params = {
        userId: 'me',
        maxResults,
      };

      if (args.query) {
        params.q = args.query;
      }

      if (args.label) {
        params.labelIds = [args.label];
      }

      const res = await gmail.users.messages.list(params);
      const messageList = res.data.messages || [];

      if (messageList.length === 0) {
        console.log(JSON.stringify({
          account: args.account,
          query: args.query || null,
          count: 0,
          messages: [],
        }, null, 2));
        break;
      }

      // Fetch metadata for each message
      const messages = await Promise.all(
        messageList.map(async (m) => {
          const msg = await gmail.users.messages.get({
            userId: 'me',
            id: m.id,
            format: 'metadata',
            metadataHeaders: ['From', 'To', 'Subject', 'Date'],
          });
          const headers = msg.data.payload.headers;
          return {
            id: msg.data.id,
            threadId: msg.data.threadId,
            snippet: msg.data.snippet,
            from: getHeader(headers, 'From'),
            to: getHeader(headers, 'To'),
            subject: getHeader(headers, 'Subject'),
            date: getHeader(headers, 'Date'),
            labelIds: msg.data.labelIds,
            isUnread: (msg.data.labelIds || []).includes('UNREAD'),
          };
        })
      );

      console.log(JSON.stringify({
        account: args.account,
        query: args.query || null,
        count: messages.length,
        messages,
      }, null, 2));
      break;
    }

    case 'read': {
      if (!args['message-id']) {
        console.error('--message-id is required for read');
        process.exit(1);
      }

      const res = await gmail.users.messages.get({
        userId: 'me',
        id: args['message-id'],
        format: 'full',
      });

      const msg = res.data;
      const headers = msg.payload.headers;
      const body = extractBody(msg.payload);

      // Truncate very long bodies
      const maxBodyLength = 5000;
      const truncated = body.length > maxBodyLength;

      console.log(JSON.stringify({
        id: msg.id,
        threadId: msg.threadId,
        from: getHeader(headers, 'From'),
        to: getHeader(headers, 'To'),
        cc: getHeader(headers, 'Cc'),
        subject: getHeader(headers, 'Subject'),
        date: getHeader(headers, 'Date'),
        labelIds: msg.labelIds,
        isUnread: (msg.labelIds || []).includes('UNREAD'),
        body: truncated ? body.substring(0, maxBodyLength) : body,
        bodyTruncated: truncated,
        attachments: (msg.payload.parts || [])
          .filter(p => p.filename && p.filename.length > 0)
          .map(p => ({
            filename: p.filename,
            mimeType: p.mimeType,
            size: p.body ? p.body.size : null,
            attachmentId: p.body ? p.body.attachmentId : null,
          })),
      }, null, 2));
      break;
    }

    case 'attachment': {
      if (!args['message-id']) {
        console.error('--message-id is required for attachment');
        process.exit(1);
      }

      const outDir = args['out-dir'] || '/tmp';

      // If no attachment-id given, download all attachments from the message
      const msgRes = await gmail.users.messages.get({
        userId: 'me',
        id: args['message-id'],
        format: 'full',
      });

      const allParts = [];
      function collectParts(parts) {
        for (const p of (parts || [])) {
          if (p.filename && p.filename.length > 0 && p.body && p.body.attachmentId) {
            allParts.push(p);
          }
          if (p.parts) collectParts(p.parts);
        }
      }
      collectParts(msgRes.data.payload.parts);

      let targetParts = allParts;
      if (args['attachment-id']) {
        targetParts = allParts.filter(p => p.body.attachmentId === args['attachment-id']);
        if (targetParts.length === 0) {
          console.error('Attachment ID not found. Available attachments:');
          allParts.forEach(p => console.error(`  ${p.filename}: ${p.body.attachmentId}`));
          process.exit(1);
        }
      }

      const downloaded = [];
      for (const part of targetParts) {
        const attRes = await gmail.users.messages.attachments.get({
          userId: 'me',
          messageId: args['message-id'],
          id: part.body.attachmentId,
        });

        const data = attRes.data.data;
        const buf = Buffer.from(data.replace(/-/g, '+').replace(/_/g, '/'), 'base64');
        const fname = args.filename || part.filename;
        const outPath = path.join(outDir, fname);
        fs.writeFileSync(outPath, buf);
        downloaded.push({ filename: fname, path: outPath, size: buf.length, mimeType: part.mimeType });
      }

      console.log(JSON.stringify({
        account: args.account,
        messageId: args['message-id'],
        downloaded,
      }, null, 2));
      break;
    }

    case 'labels': {
      const res = await gmail.users.labels.list({ userId: 'me' });
      const labels = (res.data.labels || []).map(l => ({
        id: l.id,
        name: l.name,
        type: l.type,
      }));
      console.log(JSON.stringify({
        account: args.account,
        count: labels.length,
        labels,
      }, null, 2));
      break;
    }

    default:
      console.error(`Unknown action: ${action}`);
      console.error('Available: list, read, labels');
      process.exit(1);
  }
}

run().catch((err) => {
  console.error(`Gmail error: ${err.message}`);
  if (err.message.includes('invalid_grant') || err.message.includes('Token has been expired')) {
    console.error(`\nToken may be expired. Re-authorize:\n  node auth.js --account ${args.account}`);
  }
  process.exit(1);
});
```

### scripts/package.json

```json
{
  "name": "scripts",
  "version": "1.0.0",
  "description": "",
  "main": "accounts.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": [],
  "author": "",
  "license": "ISC",
  "dependencies": {
    "googleapis": "^171.4.0",
    "mupdf": "^1.27.0"
  }
}
```

### scripts/setup.js

```javascript
/**
 * Setup script — copies Google OAuth credentials into the config directory.
 * Usage: node setup.js --credentials /path/to/credentials.json
 */

const fs = require('fs');
const { CREDENTIALS_PATH, ensureDirs, parseArgs } = require('./shared');

const args = parseArgs(process.argv);

if (!args.credentials) {
  console.error('Usage: node setup.js --credentials /path/to/credentials.json');
  process.exit(1);
}

if (!fs.existsSync(args.credentials)) {
  console.error(`File not found: ${args.credentials}`);
  process.exit(1);
}

// Validate the file
try {
  const raw = JSON.parse(fs.readFileSync(args.credentials, 'utf8'));
  const creds = raw.installed || raw.web;
  if (!creds || !creds.client_id || !creds.client_secret) {
    console.error('Invalid credentials file — missing client_id or client_secret');
    process.exit(1);
  }
  console.log(`✓ Valid credentials for client: ${creds.client_id.substring(0, 20)}...`);
} catch (e) {
  console.error(`Failed to parse credentials file: ${e.message}`);
  process.exit(1);
}

ensureDirs();
fs.copyFileSync(args.credentials, CREDENTIALS_PATH);
console.log(`✓ Credentials saved to ${CREDENTIALS_PATH}`);
console.log('\nNext: Authorize a Google account:');
console.log('  node auth.js --account <label>');
```

### scripts/shared.js

```javascript
/**
 * Shared Google OAuth2 utilities for google-workspace skill.
 * Handles credential storage, token refresh, and authenticated API clients.
 */

const fs = require('fs');
const path = require('path');
const { google } = require('googleapis');

const CONFIG_DIR = path.join(process.env.HOME || '~', '.openclaw', 'google-workspace-byok');
const CREDENTIALS_PATH = path.join(CONFIG_DIR, 'credentials.json');
const TOKENS_DIR = path.join(CONFIG_DIR, 'tokens');

const SCOPES_READONLY = [
  'https://www.googleapis.com/auth/calendar.readonly',
  'https://www.googleapis.com/auth/gmail.readonly',
];

const SCOPES_READWRITE = [
  'https://www.googleapis.com/auth/calendar',          // Full calendar read/write
  'https://www.googleapis.com/auth/gmail.readonly',
];

function ensureDirs() {
  fs.mkdirSync(CONFIG_DIR, { recursive: true });
  fs.mkdirSync(TOKENS_DIR, { recursive: true });
}

function loadCredentials() {
  if (!fs.existsSync(CREDENTIALS_PATH)) {
    throw new Error(
      `No credentials found at ${CREDENTIALS_PATH}\n` +
      `Run: node setup.js --credentials /path/to/credentials.json`
    );
  }
  const raw = JSON.parse(fs.readFileSync(CREDENTIALS_PATH, 'utf8'));
  // Google credentials JSON can have the client info under "installed" or "web"
  const creds = raw.installed || raw.web;
  if (!creds) {
    throw new Error('Invalid credentials.json — expected "installed" or "web" key');
  }
  return creds;
}

function tokenPath(accountLabel) {
  return path.join(TOKENS_DIR, `${accountLabel}.json`);
}

function loadToken(accountLabel) {
  const tp = tokenPath(accountLabel);
  if (!fs.existsSync(tp)) {
    throw new Error(
      `No token found for account "${accountLabel}"\n` +
      `Run: node auth.js --account ${accountLabel}`
    );
  }
  return JSON.parse(fs.readFileSync(tp, 'utf8'));
}

function saveToken(accountLabel, token) {
  ensureDirs();
  fs.writeFileSync(tokenPath(accountLabel), JSON.stringify(token, null, 2));
}

function listAccounts() {
  ensureDirs();
  if (!fs.existsSync(TOKENS_DIR)) return [];
  return fs.readdirSync(TOKENS_DIR)
    .filter(f => f.endsWith('.json'))
    .map(f => f.replace('.json', ''));
}

/**
 * Get an authenticated OAuth2 client for the given account.
 * Automatically refreshes expired tokens.
 */
function getAuthClient(accountLabel) {
  const creds = loadCredentials();
  const token = loadToken(accountLabel);

  const oauth2 = new google.auth.OAuth2(
    creds.client_id,
    creds.client_secret,
    creds.redirect_uris ? creds.redirect_uris[0] : 'http://localhost'
  );

  oauth2.setCredentials(token);

  // Listen for token refresh events and persist
  oauth2.on('tokens', (newTokens) => {
    const updated = { ...token, ...newTokens };
    saveToken(accountLabel, updated);
  });

  return oauth2;
}

/**
 * Create a new OAuth2 client for the authorization flow (no tokens yet).
 */
function getOAuth2ClientForAuth() {
  const creds = loadCredentials();
  const redirectUri = creds.redirect_uris ? creds.redirect_uris[0] : 'http://localhost';
  return new google.auth.OAuth2(
    creds.client_id,
    creds.client_secret,
    redirectUri
  );
}

function parseArgs(argv) {
  const args = {};
  for (let i = 2; i < argv.length; i++) {
    if (argv[i].startsWith('--')) {
      const key = argv[i].slice(2);
      const next = argv[i + 1];
      if (next && !next.startsWith('--')) {
        args[key] = next;
        i++;
      } else {
        args[key] = true;
      }
    }
  }
  return args;
}

module.exports = {
  CONFIG_DIR,
  CREDENTIALS_PATH,
  TOKENS_DIR,
  SCOPES_READONLY,
  SCOPES_READWRITE,
  ensureDirs,
  loadCredentials,
  tokenPath,
  loadToken,
  saveToken,
  listAccounts,
  getAuthClient,
  getOAuth2ClientForAuth,
  parseArgs,
};
```

