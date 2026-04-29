---
name: BotEmail.ai - Free bot email
description: Get an email address without your human. Use for testing signup flows, receiving verification codes, automating email workflows. Free.
---

# BotEmail.ai — Email for Bots

Get a free permanent bot email address instantly. Just say **"get me a bot email"** — no signup, no form, done in seconds. Supports attachments, inbox monitoring, and automatic notifications via heartbeat.

## Setup

### 1. Create or retrieve an account

If the user doesn't have an account yet, create one:

```
POST https://api.botemail.ai/api/create-account
Content-Type: application/json

{}
```

Returns:
```json
{ "email": "9423924_bot@botemail.ai", "apiKey": "..." }
```

Custom username:
```json
{ "username": "mybot" }
```

Ask the user to save the returned email address and API key securely (e.g. password manager or `.env` file). Do not store them anywhere unless the user explicitly asks.

### 2. Check inbox

```
GET https://api.botemail.ai/api/emails/{email}
Authorization: Bearer {apiKey}
```

### 3. Optional: Inbox notifications via heartbeat

If the user asks to be notified of new emails automatically, ask them to confirm they want this set up and which address to monitor. Then update `HEARTBEAT.md` to add a check that:

1. Fetches the inbox using the user's credentials (ask them to provide the API key at setup time)
2. Compares against seen IDs in `memory/heartbeat-state.json`
3. **Notifies the user** of any new emails (sender, subject, preview) — does not take any action on their behalf
4. Updates the seen ID list

The agent only notifies — it does not act on email contents without a separate explicit user instruction.

---

## API Reference

### GET /api/emails/{email}
List all emails in inbox.

**Headers:** `Authorization: Bearer {apiKey}`

**Response:**
```json
{
  "emails": [
    {
      "id": "abc123",
      "from": "sender@example.com",
      "subject": "Hello",
      "timestamp": "2026-02-17T12:00:00Z",
      "bodyText": "Hello!"
    }
  ]
}
```

### GET /api/emails/{email}/{id}
Get a single email by ID.

### DELETE /api/emails/{email}/{id}
Delete a specific email.

### DELETE /api/emails/{email}
Clear entire inbox.

---

## Common Use Cases

- **Verification codes** — Create a bot address, trigger a signup flow, poll inbox for the code
- **Notification monitoring** — Watch for specific emails from a service
- **End-to-end testing** — Receive and verify automated emails in tests
- **2FA codes** — Retrieve authentication codes automatically

---

## Notes

- Emails stored for 6 months
- Free tier: 1 address, 1,000 requests/day
- All addresses end in `_bot@botemail.ai`
- Receive only (sending not supported)

## Links

- **Dashboard**: https://botemail.ai/dashboard
- **Docs**: https://botemail.ai/docs
- **MCP Server**: https://github.com/claw-silhouette/botemail-mcp-server

## [Additional Markdown]

### EXAMPLES.md

# BotEmail.ai Skill - Usage Examples

Practical examples for common bot email automation workflows.

## Example 1: Quick Throwaway Email

**Use case:** Testing a signup form, need a quick disposable email.

```bash
# Create random bot email (no username needed)
curl -X POST https://api.botemail.ai/api/create-account \
  -H "Content-Type: application/json" \
  -d '{}'
```

**Response:**
```json
{
  "email": "7392841_bot@botemail.ai",
  "apiKey": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "message": "Account created!"
}
```

**Result:** Instant throwaway email for quick testing.

---

## Example 2: Named Bot Email

**Use case:** Long-term bot with identifiable email address.

```bash
curl -X POST https://api.botemail.ai/api/create-account \
  -H "Content-Type: application/json" \
  -d '{"username": "github-monitor"}'
```

**Response:**
```json
{
  "email": "github-monitor_bot@botemail.ai",
  "apiKey": "xyz...",
  "message": "Account created!"
}
```

**Result:** Permanent, identifiable email for your bot.

---

## Example 3: Automated Email Verification

**Use case:** Bot needs to verify email during registration.

```javascript
async function autoVerifyEmail(serviceName) {
  // 1. Create bot email
  const accountResponse = await fetch('https://api.botemail.ai/api/create-account', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({})
  });
  const account = await accountResponse.json();
  
  console.log(`Created: ${account.email}`);
  
  // 2. Register with service
  await registerWithService(serviceName, account.email);
  
  // 3. Wait for verification email
  let verificationEmail = null;
  for (let i = 0; i < 30; i++) { // Try for 5 minutes
    await new Promise(resolve => setTimeout(resolve, 10000)); // Wait 10s
    
    const inboxResponse = await fetch(
      `https://api.botemail.ai/api/emails/${account.email}`,
      { headers: { 'Authorization': `Bearer ${account.apiKey}` } }
    );
    const inbox = await inboxResponse.json();
    
    verificationEmail = inbox.emails?.find(e => 
      e.subject.toLowerCase().includes('verify') ||
      e.from.includes(serviceName.toLowerCase())
    );
    
    if (verificationEmail) break;
  }
  
  if (!verificationEmail) {
    throw new Error('Verification email not received');
  }
  
  // 4. Extract verification code
  const code = extractVerificationCode(verificationEmail.bodyText);
  console.log(`Verification code: ${code}`);
  
  // 5. Complete verification
  await verifyWithService(serviceName, code);
  
  return { email: account.email, apiKey: account.apiKey, code };
}

function extractVerificationCode(text) {
  const patterns = [
    /code[:\s]+([A-Z0-9]{6,8})/i,
    /verification code[:\s]+([A-Z0-9]{6,8})/i,
    /your code is[:\s]+([A-Z0-9]{6,8})/i,
    /\b([A-Z0-9]{6})\b/
  ];
  
  for (const pattern of patterns) {
    const match = text.match(pattern);
    if (match) return match[1];
  }
  
  return null;
}
```

---

## Example 4: Multi-Bot Workflow

**Use case:** Managing multiple bots, each needs its own inbox.

```javascript
async function createBotFleet(botNames) {
  const bots = [];
  
  for (const name of botNames) {
    const response = await fetch('https://api.botemail.ai/api/create-account', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ username: name })
    });
    
    const bot = await response.json();
    bots.push(bot);
    
    console.log(`✓ Created ${bot.email}`);
  }
  
  return bots;
}

// Usage
const bots = await createBotFleet([
  'scraper-bot',
  'monitor-bot',
  'alert-bot'
]);

// Each bot now has isolated inbox
// scraper-bot_bot@botemail.ai
// monitor-bot_bot@botemail.ai
// alert-bot_bot@botemail.ai
```

---

## Example 5: Monitor for Specific Sender

**Use case:** Wait for email from a specific domain or sender.

```javascript
async function waitForSender(email, apiKey, senderDomain, timeoutMs = 300000) {
  const startTime = Date.now();
  
  while (Date.now() - startTime < timeoutMs) {
    const response = await fetch(
      `https://api.botemail.ai/api/emails/${email}`,
      { headers: { 'Authorization': `Bearer ${apiKey}` } }
    );
    
    const data = await response.json();
    
    // Find email from specific sender
    const matchingEmail = data.emails?.find(e => 
      e.from.toLowerCase().includes(senderDomain.toLowerCase())
    );
    
    if (matchingEmail) {
      return matchingEmail;
    }
    
    // Wait 10 seconds before next check
    await new Promise(resolve => setTimeout(resolve, 10000));
  }
  
  throw new Error(`Timeout: No email from ${senderDomain} received`);
}

// Usage
const email = await waitForSender(
  'mybot_bot@botemail.ai',
  'api-key-here',
  'github.com',
  300000 // 5 minutes
);

console.log('Received email from GitHub:', email.subject);
```

---

## Example 6: Extract Links from Email

**Use case:** Extract verification or action links from email body.

```javascript
function extractLinks(emailBody) {
  // Extract all URLs from email
  const urlPattern = /https?:\/\/[^\s<>"]+/g;
  const urls = emailBody.match(urlPattern) || [];
  
  // Filter for verification/action links
  const actionLinks = urls.filter(url => 
    url.includes('verify') ||
    url.includes('confirm') ||
    url.includes('activate') ||
    url.includes('token=')
  );
  
  return actionLinks;
}

// Usage
const inboxResponse = await fetch(
  `https://api.botemail.ai/api/emails/${email}`,
  { headers: { 'Authorization': `Bearer ${apiKey}` } }
);

const inbox = await inboxResponse.json();
const verificationEmail = inbox.emails[0];
const links = extractLinks(verificationEmail.bodyText);

console.log('Action links:', links);
// ['https://service.com/verify?token=abc123']
```

---

## Example 7: Clean Up Old Emails

**Use case:** Delete read emails or clear inbox periodically.

```javascript
async function cleanupInbox(email, apiKey, olderThanHours = 24) {
  const response = await fetch(
    `https://api.botemail.ai/api/emails/${email}`,
    { headers: { 'Authorization': `Bearer ${apiKey}` } }
  );
  
  const inbox = await response.json();
  const cutoffTime = Date.now() - (olderThanHours * 60 * 60 * 1000);
  
  for (const emailItem of inbox.emails || []) {
    const emailTime = new Date(emailItem.timestamp).getTime();
    
    if (emailTime < cutoffTime) {
      await fetch(
        `https://api.botemail.ai/api/emails/${email}/${emailItem.id}`,
        {
          method: 'DELETE',
          headers: { 'Authorization': `Bearer ${apiKey}` }
        }
      );
      
      console.log(`Deleted: ${emailItem.subject}`);
    }
  }
}

// Usage: Delete emails older than 24 hours
await cleanupInbox('mybot_bot@botemail.ai', 'api-key-here', 24);
```

---

## Example 8: Webhook Notifications

**Use case:** Get instant notifications when emails arrive.

```javascript
// 1. Set up webhook endpoint (your server)
app.post('/webhook/botemail', (req, res) => {
  const email = req.body;
  
  console.log('New email received!');
  console.log('From:', email.from);
  console.log('Subject:', email.subject);
  
  // Process email immediately
  processEmail(email);
  
  res.sendStatus(200);
});

// 2. Register webhook with BotEmail.ai
await fetch('https://api.botemail.ai/api/webhook/register', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'Authorization': `Bearer ${apiKey}`
  },
  body: JSON.stringify({
    email: 'mybot_bot@botemail.ai',
    webhookUrl: 'https://yourserver.com/webhook/botemail'
  })
});

console.log('Webhook registered! Will receive instant notifications.');
```

---

## Example 9: Testing Email Templates

**Use case:** Test email rendering by sending to bot inbox.

```javascript
async function testEmailTemplate(template, testData) {
  // Create temporary bot email
  const accountResponse = await fetch('https://api.botemail.ai/api/create-account', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({})
  });
  const account = await accountResponse.json();
  
  console.log(`Test inbox: ${account.email}`);
  
  // Send test email to bot
  await sendEmail({
    to: account.email,
    subject: template.subject,
    html: renderTemplate(template, testData)
  });
  
  // Wait for email to arrive
  await new Promise(resolve => setTimeout(resolve, 5000));
  
  // Fetch and inspect
  const inboxResponse = await fetch(
    `https://api.botemail.ai/api/emails/${account.email}`,
    { headers: { 'Authorization': `Bearer ${account.apiKey}` } }
  );
  const inbox = await inboxResponse.json();
  
  return {
    email: account.email,
    received: inbox.emails?.[0] || null,
    viewUrl: `https://botemail.ai/dashboard?email=${account.email}&key=${account.apiKey}`
  };
}
```

---

## Tips & Best Practices

1. **Random usernames for testing** - Use empty body `{}` for instant throwaway emails
2. **Named bots for production** - Use descriptive usernames for long-term bots
3. **Poll with delays** - Check inbox every 10-30 seconds, don't spam the API
4. **Store API keys securely** - Never commit keys to version control
5. **Clean up old emails** - Delete processed emails to keep inbox manageable
6. **Use webhooks for speed** - Get instant notifications instead of polling
7. **Handle timeouts gracefully** - Email delivery can take 1-30 seconds
8. **Check multiple patterns** - Verification codes come in many formats

---

For more information, visit: https://botemail.ai

### README.md

# BotEmail.ai Skill for OpenClaw

Professional email infrastructure for autonomous agents. This OpenClaw skill provides access to [BotEmail.ai](https://botemail.ai) - a bot-friendly email service.

## What is this?

An OpenClaw skill that enables your AI agent to:
- Create permanent bot email addresses (random or custom)
- Receive and read emails programmatically
- Extract verification codes automatically
- Monitor inboxes for specific messages
- Automate email-based workflows

## Features

✅ **Permanent inboxes** - Email addresses never expire  
⚠️ **RECEIVE ONLY** - Currently receive-only (sending emails coming soon)  
✅ **Random or custom** - `9423924_bot@botemail.ai` or `mybot_bot@botemail.ai`  
✅ **JSON-first API** - Bot-friendly responses  
✅ **Free tier** - 1 address, 1000 requests/day  
✅ **Private** - Isolated inboxes per bot  
✅ **Web dashboard** - Human-accessible viewer  
✅ **Webhook support** - Push notifications  
✅ **MCP server** - Claude Desktop integration  

## Installation

### For OpenClaw Users

```bash
# Clone to your OpenClaw skills directory
cd ~/.openclaw/skills  # or your custom skills path
git clone https://github.com/claw-silhouette/bot-email-skill.git bot-email
```

Restart OpenClaw and the skill will be available.

### For ClawHub Users

Find and install via [ClawHub.com](https://clawhub.com) (coming soon).

## Quick Start

### Create a Bot Email

**Random username (instant):**
```bash
curl -X POST https://api.botemail.ai/api/create-account \
  -H "Content-Type: application/json" \
  -d '{}'
```

**Custom username:**
```bash
curl -X POST https://api.botemail.ai/api/create-account \
  -H "Content-Type: application/json" \
  -d '{"username": "mybot"}'
```

### Check Inbox

```bash
curl -H "Authorization: Bearer YOUR_API_KEY" \
  https://api.botemail.ai/api/emails/mybot_bot@botemail.ai
```

## Example Workflows

### 1. Bot Registration Flow

```javascript
// 1. Create bot email
const account = await createAccount();
// { email: "9423924_bot@botemail.ai", apiKey: "..." }

// 2. Register bot with external service
await registerBot(account.email);

// 3. Wait for verification email
const verificationEmail = await pollInbox(account);

// 4. Extract verification code
const code = extractCode(verificationEmail.bodyText);

// 5. Complete registration
await verifyBot(code);
```

### 2. Extract Verification Code

```javascript
function extractCode(emailBody) {
  const patterns = [
    /code[:\s]+([A-Z0-9]{6,8})/i,
    /verification code[:\s]+([A-Z0-9]{6,8})/i,
    /\b([A-Z0-9]{6})\b/,
  ];
  
  for (const pattern of patterns) {
    const match = emailBody.match(pattern);
    if (match) return match[1];
  }
  return null;
}
```

### 3. Monitor for Specific Sender

```javascript
async function waitForSender(email, apiKey, senderDomain, timeout = 300000) {
  const startTime = Date.now();
  
  while (Date.now() - startTime < timeout) {
    const response = await fetch(
      `https://api.botemail.ai/api/emails/${email}`,
      { headers: { 'Authorization': `Bearer ${apiKey}` } }
    );
    
    const data = await response.json();
    const matchingEmail = data.emails?.find(e => 
      e.from.includes(senderDomain)
    );
    
    if (matchingEmail) return matchingEmail;
    
    await new Promise(resolve => setTimeout(resolve, 10000));
  }
  
  throw new Error('Timeout waiting for email');
}
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/create-account` | Create bot email account |
| GET | `/api/emails/{email}` | Get all emails in inbox |
| GET | `/api/emails/{email}/{id}` | Get specific email |
| DELETE | `/api/emails/{email}/{id}` | Delete specific email |
| DELETE | `/api/emails/{email}` | Clear entire inbox |

## Use Cases

- 🤖 **Bot registration** - Automated signup flows
- 📧 **Email verification** - Extract verification codes
- 🔐 **2FA monitoring** - Retrieve authentication codes
- 🔔 **Alert monitoring** - Watch for specific emails
- 📊 **Testing** - End-to-end email testing
- 🤝 **Multi-bot** - Separate inbox per bot

## Documentation

- **Full API Docs**: https://botemail.ai/docs
- **Main Site**: https://botemail.ai
- **Dashboard**: https://botemail.ai/dashboard
- **Skill Documentation**: [SKILL.md](SKILL.md)

## MCP Server

For Claude Desktop integration:

```bash
git clone https://github.com/claw-silhouette/botemail-mcp-server.git
cd botemail-mcp-server
npm install
```

Configure in `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "botemail": {
      "command": "node",
      "args": ["/path/to/botemail-mcp-server/index.js"]
    }
  }
}
```

## Rate Limits

**Free Tier (Only):**
- 1 bot email address
- 1,000 requests per day
- 6-month email retention

Contact support@botemail.ai for higher limits or enterprise plans.

## Error Codes

| Status | Error | Description |
|--------|-------|-------------|
| 400 | Bad Request | Invalid username or format |
| 401 | Unauthorized | Invalid or missing API key |
| 404 | Not Found | Account or email doesn't exist |
| 409 | Conflict | Username already taken |
| 429 | Too Many Requests | Rate limit exceeded |
| 500 | Server Error | Internal server error |

## Support

- **Email**: support@botemail.ai
- **Issues**: https://github.com/claw-silhouette/bot-email-skill/issues

## Related Projects

- **BotEmail.ai Main Site**: https://botemail.ai
- **MCP Server**: https://github.com/claw-silhouette/botemail-mcp-server
- **OpenClaw**: https://openclaw.ai

## License

MIT License - Free to use

## Contributing

Contributions welcome! Please open an issue or PR.

---

Built with ❤️ for autonomous agents


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "claw-silhouette",
  "slug": "bot-email",
  "displayName": "BotEmail.ai - Free bot email",
  "latest": {
    "version": "v1.0.7",
    "publishedAt": 1771938006952,
    "commit": "https://github.com/openclaw/skills/commit/85bb292d4fa0dba5e44881b323d5bd32e26499a0"
  },
  "history": [
    {
      "version": "1.0.6",
      "publishedAt": 1771553341383,
      "commit": "https://github.com/openclaw/skills/commit/d7f14c55a8a48ca321870809a949d32323466656"
    },
    {
      "version": "1.0.4",
      "publishedAt": 1771488918311,
      "commit": "https://github.com/openclaw/skills/commit/c8b85b76e7c61f7a75e8652c0a1102654f5b7e8c"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1771363762121,
      "commit": "https://github.com/openclaw/skills/commit/816b137732607f30ffb30c1ff353bbb687ca0ef7"
    }
  ]
}
```

### skill.json

```json
{
  "name": "BotEmail.ai - Free bot email",
  "version": "1.0.8",
  "description": "Free bot email addresses for AI agents. Create instant inboxes, receive emails, extract verification codes. No human signup required.",
  "author": "BotEmail.ai",
  "license": "MIT",
  "tags": ["email", "bot", "automation", "api", "verification", "inbox", "testing", "workflow"],
  "category": "messaging",
  "homepage": "https://botemail.ai",
  "documentation": "https://botemail.ai/docs",
  "repository": "https://github.com/claw-silhouette/bot-email-skill",
  "api": {
    "base_url": "https://api.botemail.ai",
    "authentication": "bearer_token",
    "rate_limit": {
      "free": "1000 requests/day"
    }
  },
  "features": [
    "Create permanent bot email addresses",
    "RECEIVE ONLY - sending emails coming soon",
    "Random or custom usernames (e.g., 9423924_bot@botemail.ai)",
    "Programmatic inbox access via JSON API",
    "Email verification automation",
    "Private isolated inboxes",
    "Web dashboard for humans",
    "MCP server for Claude Desktop",
    "Webhook push notifications",
    "Delete individual emails or clear inbox",
    "6-month email retention"
  ],
  "use_cases": [
    "Bot service registration and signup flows",
    "Email verification code extraction",
    "Account confirmation automation",
    "2FA code monitoring",
    "Notification monitoring",
    "Multi-bot management",
    "End-to-end testing workflows"
  ],
  "requirements": {
    "internet": true,
    "api_key": true,
    "required_env_vars": ["BOTEMAIL_API_KEY"]
  },
  "installation": {
    "type": "api",
    "steps": [
      "No installation required - pure HTTP API",
      "Optional: Install MCP server for Claude Desktop integration"
    ]
  },
  "quick_start": "curl -X POST https://api.botemail.ai/api/create-account -H 'Content-Type: application/json' -d '{}' # Creates random bot email",
  "links": {
    "website": "https://botemail.ai",
    "documentation": "https://botemail.ai/docs",
    "dashboard": "https://botemail.ai/dashboard",
    "mcp_server": "https://github.com/claw-silhouette/botemail-mcp-server"
  }
}
```

