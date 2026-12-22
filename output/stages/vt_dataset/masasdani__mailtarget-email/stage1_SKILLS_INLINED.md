---
name: mailtarget-email
description: Send transactional and marketing emails via Mailtarget API. Manage sending domains, templates, API keys, and sub-accounts. Use when the agent needs to send emails, manage email templates, configure sending domains, or handle any email infrastructure task through Mailtarget (mailtarget.co). Supports HTML emails, attachments, click/open tracking, template-based sending with substitution data, CC/BCC, reply-to, and custom headers.
---

# Mailtarget Email

Send emails and manage email infrastructure via the [Mailtarget](https://mailtarget.co) API.

## Setup

Set the `MAILTARGET_API_KEY` environment variable with your Mailtarget API key.

Get your API key from the [Mailtarget dashboard](https://app.mailtarget.co) → Settings → API Keys.

## Sending Email

Use `curl` or any HTTP client. All requests go to `https://transmission.mailtarget.co/v1` with `Authorization: Bearer $MAILTARGET_API_KEY`.

### Simple send

```bash
curl -X POST https://transmission.mailtarget.co/v1/layang/transmissions \
  -H "Authorization: Bearer $MAILTARGET_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "to": [{"email": "recipient@example.com", "name": "Recipient"}],
    "from": {"email": "noreply@yourdomain.com", "name": "Your App"},
    "subject": "Hello from Mailtarget",
    "bodyHtml": "<h1>Hello!</h1><p>This is a test email.</p>",
    "bodyText": "Hello! This is a test email."
  }'
```

A successful response returns `{"message": "Transmission received", "transmissionId": "..."}`.

### Template-based send

Use `templateId` with `substitutionData` instead of bodyHtml/bodyText:

```json
{
  "to": [{"email": "user@example.com", "name": "User"}],
  "from": {"email": "noreply@yourdomain.com", "name": "Your App"},
  "subject": "Welcome, {{name}}!",
  "templateId": "welcome-template",
  "substitutionData": {"name": "User", "company": "Acme"}
}
```

### Tracking options

Control click and open tracking per transmission:

```json
{
  "optionsAttributes": {
    "clickTracking": true,
    "openTracking": true,
    "transactional": true
  }
}
```

Set `transactional: true` for transactional emails (password resets, receipts) to bypass unsubscribe preferences.

### Attachments

Include base64-encoded attachments:

```json
{
  "attachments": [{
    "filename": "report.pdf",
    "mimeType": "application/pdf",
    "value": "<base64-encoded-content>"
  }]
}
```

## Managing Templates

- List: `GET /template?page=1&size=10&search=keyword`
- Create: `POST /template` with `{"id": "slug", "name": "Display Name", "html": "<html>..."}`

## Managing Sending Domains

- List: `GET /domain/sending`
- Create: `POST /domain/sending` with `{"domain": "example.com"}`
- Verify: `PUT /domain/sending/{id}/verify-txt`
- Check SPF: `GET /domain/sending/{id}/spf-suggestion`

## Autonomous Domain Setup (with cloudflare-dns skill)

When paired with the `cloudflare-dns` skill, the agent can set up a sending domain end-to-end with zero manual DNS editing:

1. Create sending domain: `POST /domain/sending` with `{"domain": "example.com"}`
2. Read required DNS records from the response: `spfHostname`, `spfValue`, `dkimHostname`, `dkimValue`, `cnameHostname`, `cnameValue`
3. Add SPF TXT record in Cloudflare using `spfHostname` and `spfValue`
4. Add DKIM TXT record in Cloudflare using `dkimHostname` and `dkimValue`
5. Add CNAME record in Cloudflare using `cnameHostname` and `cnameValue` (set `proxied: false`)
6. Verify domain: `PUT /domain/sending/{id}/verify-txt`
7. Confirm status via `GET /domain/sending/{id}` — check `spfVerified`, `dkimVerified`, `cnameVerified`

Install the companion skill: `clawhub install cloudflare-dns`

## Getting Started

New to Mailtarget + OpenClaw? See [references/getting-started.md](references/getting-started.md) for a 5-minute setup guide.

## Full API Reference

See [references/api.md](references/api.md) for complete endpoint documentation including API key management, sub-accounts, and permissions.

## [Additional Markdown]

### references/api.md

# Mailtarget API Reference

Base URL: `https://transmission.mailtarget.co/v1`

Auth: `Authorization: Bearer <API_KEY>`

## Transmission

### Send Email
`POST /layang/transmissions`

```json
{
  "subject": "string (required)",
  "from": {
    "email": "sender@example.com (required)",
    "name": "Sender Name"
  },
  "replyTo": [{"email": "string", "name": "string"}],
  "to": [{"email": "string (required)", "name": "string"}],
  "cc": [{"email": "string", "name": "string"}],
  "bcc": [{"email": "string", "name": "string"}],
  "bodyText": "plain text fallback",
  "bodyHtml": "<p>HTML content</p>",
  "headers": [{"name": "string", "value": "string"}],
  "attachments": [{
    "contentId": "string",
    "disposition": "string",
    "filename": "string",
    "mimeType": "string",
    "value": "base64-encoded content"
  }],
  "metadata": {"key": "value"},
  "optionsAttributes": {
    "clickTracking": true,
    "openTracking": true,
    "transactional": true
  },
  "templateId": "string",
  "substitutionData": {"key": "value"}
}
```

**Success (200):**
```json
{"message": "Transmission received", "transmissionId": "abc123"}
```

**Error (400):**
```json
{"error": "string", "message": "string"}
```

## Templates

### List Templates
`GET /template?page=1&size=10&search=string`

**Response (200):**
```json
{"count": 1, "data": [{"id": "string", "name": "string", "createdAt": 0, "updatedAt": 0}]}
```

### Create Template
`POST /template`
```json
{"id": "my-template", "name": "My Template", "html": "<html>...</html>"}
```

## Sending Domains

### List Domains
`GET /domain/sending?page=1&size=10&search=string&status=string`

**Response (200):**
```json
{
  "count": 1,
  "sendingDomain": [{
    "id": 1, "domain": "example.com", "status": "verified",
    "default": true, "types": ["sending"], "assignment": "string",
    "companyId": 1, "subAccountID": 1, "subAccountName": "string"
  }]
}
```

### Create Sending Domain
`POST /domain/sending`
```json
{"domain": "example.com", "assignment": "Share with all Subaccounts", "note": "string"}
```

### Get Domain Detail
`GET /domain/sending/{id}`

### Delete Domain
`DELETE /domain/sending/{id}`

### Get Unverified SPF
`GET /domain/sending/unverified-spf`

### Get SPF Suggestion
`GET /domain/sending/{id}/spf-suggestion`

### Verify TXT Domain
`PUT /domain/sending/{id}/verify-txt`

## API Keys

### List Keys
`GET /api-key?page=1&size=10&search=string&sort=string&subAccountId=1&permissionType=string`

### Create Key
`POST /api-key`
```json
{"name": "string", "allowedIp": "123.123.123.123", "permissionIds": [1]}
```

### Get Key Detail
`GET /api-key/{id}`

### Update Key
`PUT /api-key/{id}`

### Delete Key
`DELETE /api-key/{id}`

## Sub Accounts

### List Sub Accounts
`GET /sub-account?page=1&size=10&search=string`

### Create Sub Account
`POST /sub-account`

### Get / Update / Delete Sub Account
`GET|PUT|DELETE /sub-account/{id}`

## Permissions

### List Permissions
`GET /permission`

### references/getting-started.md

# Getting Started with Mailtarget + OpenClaw

Send your first email in under 5 minutes.

## Prerequisites

- [OpenClaw](https://openclaw.ai) installed and running
- A [Mailtarget](https://mailtarget.co) account with API access
- A verified sending domain in Mailtarget

## Step 1: Install the Skill

```bash
clawhub install mailtarget-email
```

## Step 2: Get Your API Key

1. Log in to [app.mailtarget.co](https://app.mailtarget.co)
2. Go to **Settings → API Keys**
3. Click **Create API Key**
4. Copy the key

## Step 3: Configure OpenClaw

Add your API key to the OpenClaw gateway environment:

```bash
openclaw env set MAILTARGET_API_KEY=your_api_key_here
```

Or export it in your shell:

```bash
export MAILTARGET_API_KEY=your_api_key_here
```

## Step 4: Send Your First Email

Just tell your agent:

> "Send a test email to hello@example.com from noreply@mydomain.com with the subject 'Hello from OpenClaw' and a simple welcome message."

The agent handles the rest — writing the HTML, calling the API, confirming delivery.

## Step 5: Try More

Here are things you can ask your agent to do:

- **"Send a campaign to these 50 contacts with personalized greetings"** — uses substitution data
- **"Create an HTML email template for our weekly newsletter"** — stores it via the Template API
- **"List our sending domains and check which ones are verified"** — domain management
- **"Send a transactional receipt email with a PDF attachment"** — attachments + transactional flag

## What's Happening Under the Hood

```
You (vision) → OpenClaw Agent (execution) → Mailtarget API (delivery)
```

- **You** decide what to send and who to send it to
- **OpenClaw** writes the content, builds the HTML, calls the API
- **Mailtarget** handles delivery, authentication (SPF/DKIM/DMARC), tracking, and reliability

## Tracking & Events

Enable open and click tracking by telling your agent:

> "Send the email with open tracking and click tracking enabled."

The agent sets `openTracking: true` and `clickTracking: true` in the API call. Mailtarget fires webhook events for opens, clicks, bounces, and deliveries.

## Troubleshooting

| Problem | Fix |
|---|---|
| `401 Unauthorized` | Check your API key is correct and active |
| `400 Bad Request` | Verify the `from` email uses a verified sending domain |
| Email not arriving | Check spam folder; verify SPF/DKIM records for your domain |
| `MAILTARGET_API_KEY` not found | Ensure the env var is set in the gateway environment |

## Resources

- [Mailtarget API Docs](https://developer.mailtarget.co)
- [Mailtarget Dashboard](https://app.mailtarget.co)
- [OpenClaw Docs](https://docs.openclaw.ai)
- [ClawHub Marketplace](https://clawhub.ai)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "masasdani",
  "slug": "mailtarget-email",
  "displayName": "Mailtarget Email",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1771830791956,
    "commit": "https://github.com/openclaw/skills/commit/e1da3548ce6e1753841808ce81c1870b1617a2be"
  },
  "history": []
}
```

### references/getting-started.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Getting Started with Mailtarget + OpenClaw</title>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; line-height: 1.7; color: #1a1a1a; max-width: 740px; margin: 0 auto; padding: 40px 20px; }
    h1 { font-size: 2em; margin-bottom: 8px; }
    h1 + p { font-size: 1.15em; color: #555; margin-bottom: 32px; }
    h2 { font-size: 1.35em; margin: 36px 0 12px; padding-bottom: 6px; border-bottom: 1px solid #e5e5e5; }
    h3 { font-size: 1.1em; margin: 20px 0 8px; }
    p { margin: 12px 0; }
    ul, ol { margin: 12px 0 12px 24px; }
    li { margin: 6px 0; }
    a { color: #0066cc; text-decoration: none; }
    a:hover { text-decoration: underline; }
    code { background: #f4f4f4; padding: 2px 6px; border-radius: 4px; font-size: 0.9em; font-family: 'SF Mono', Menlo, monospace; }
    pre { background: #1e1e1e; color: #d4d4d4; padding: 16px 20px; border-radius: 8px; overflow-x: auto; margin: 16px 0; }
    pre code { background: none; padding: 0; color: inherit; }
    blockquote { border-left: 3px solid #0066cc; padding: 12px 16px; margin: 16px 0; background: #f0f7ff; border-radius: 0 6px 6px 0; }
    blockquote p { margin: 0; color: #333; }
    table { width: 100%; border-collapse: collapse; margin: 16px 0; }
    th, td { text-align: left; padding: 10px 14px; border: 1px solid #e0e0e0; }
    th { background: #f8f8f8; font-weight: 600; }
    .diagram { background: #f8f8f8; padding: 20px; border-radius: 8px; text-align: center; font-family: 'SF Mono', Menlo, monospace; font-size: 1.05em; margin: 16px 0; color: #333; }
    .highlight-box { background: #f0f7ff; border: 1px solid #cce0ff; border-radius: 8px; padding: 20px; margin: 20px 0; }
    .highlight-box h3 { margin-top: 0; color: #0050aa; }
    strong { font-weight: 600; }
    hr { border: none; border-top: 1px solid #e5e5e5; margin: 36px 0; }
  </style>
</head>
<body>

  <h1>Getting Started with Mailtarget + OpenClaw</h1>
  <p>Send your first email in under 5 minutes.</p>

  <h2>Prerequisites</h2>
  <ul>
    <li><a href="https://openclaw.ai">OpenClaw</a> installed and running</li>
    <li>A <a href="https://mailtarget.co">Mailtarget</a> account with API access</li>
    <li>A verified sending domain in Mailtarget (or let the agent set one up — see <a href="#domain-setup">Domain Setup</a> below)</li>
  </ul>

  <h2>Step 1: Install the Skill</h2>
  <pre><code>clawhub install mailtarget-email</code></pre>

  <h2>Step 2: Get Your API Key</h2>
  <ol>
    <li>Log in to <a href="https://app.mailtarget.co">app.mailtarget.co</a></li>
    <li>Go to <strong>Settings → API Keys</strong></li>
    <li>Click <strong>Create API Key</strong></li>
    <li>Copy the key</li>
  </ol>

  <h2>Step 3: Configure OpenClaw</h2>
  <p>Add your API key to the OpenClaw gateway environment:</p>
  <pre><code>openclaw env set MAILTARGET_API_KEY=your_api_key_here</code></pre>
  <p>Or export it in your shell:</p>
  <pre><code>export MAILTARGET_API_KEY=your_api_key_here</code></pre>

  <h2>Step 4: Send Your First Email</h2>
  <p>Just tell your agent:</p>
  <blockquote>
    <p>"Send a test email to hello@example.com from noreply@mydomain.com with the subject 'Hello from OpenClaw' and a simple welcome message."</p>
  </blockquote>
  <p>The agent handles the rest — writing the HTML, calling the API, confirming delivery.</p>

  <h2>Step 5: Try More</h2>
  <p>Here are things you can ask your agent to do:</p>
  <ul>
    <li><strong>"Send a campaign to these 50 contacts with personalized greetings"</strong> — uses substitution data</li>
    <li><strong>"Create an HTML email template for our weekly newsletter"</strong> — stores it via the Template API</li>
    <li><strong>"List our sending domains and check which ones are verified"</strong> — domain management</li>
    <li><strong>"Send a transactional receipt email with a PDF attachment"</strong> — attachments + transactional flag</li>
  </ul>

  <hr>

  <h2 id="domain-setup">Autonomous Domain Setup (SPF / DKIM / DMARC)</h2>

  <div class="highlight-box">
    <h3>🚀 Zero Manual DNS Editing</h3>
    <p>If your domain is on Cloudflare, the agent can set up email authentication entirely by itself. No DNS dashboard required.</p>
  </div>

  <h3>What You Need</h3>
  <ul>
    <li>Mailtarget API key (from Step 2 above)</li>
    <li>Cloudflare API token with <strong>DNS Write</strong> permission (<a href="https://dash.cloudflare.com/profile/api-tokens">create one here</a>)</li>
    <li>Your Cloudflare Zone ID (found on the domain overview page)</li>
  </ul>

  <p>Configure the Cloudflare credentials:</p>
  <pre><code>openclaw env set CLOUDFLARE_API_TOKEN=your_token_here
openclaw env set CLOUDFLARE_ZONE_ID=your_zone_id_here</code></pre>

  <h3>Just Tell Your Agent</h3>
  <blockquote>
    <p>"Set up example.com as a sending domain in Mailtarget with full email authentication."</p>
  </blockquote>

  <h3>What the Agent Does</h3>
  <ol>
    <li><strong>Creates the sending domain</strong> in Mailtarget</li>
    <li><strong>Reads the required DNS records</strong> — SPF value, DKIM selector &amp; key, CNAME for tracking</li>
    <li><strong>Adds SPF TXT record</strong> in Cloudflare (or merges into existing SPF)</li>
    <li><strong>Adds DKIM TXT record</strong> in Cloudflare</li>
    <li><strong>Adds CNAME record</strong> for click/open tracking</li>
    <li><strong>Verifies the domain</strong> in Mailtarget</li>
    <li><strong>Confirms</strong> all records pass verification</li>
  </ol>

  <p>The entire process takes about 30 seconds. Fully autonomous.</p>

  <h3>For Non-Cloudflare Domains</h3>
  <p>The agent will still create the domain and read the required DNS values. It will then provide you with the exact records to add manually:</p>
  <ul>
    <li>SPF TXT record — hostname and value</li>
    <li>DKIM TXT record — selector hostname and public key</li>
    <li>CNAME record — tracking domain</li>
  </ul>
  <p>After you add them, tell the agent to verify.</p>

  <hr>

  <h2>What's Happening Under the Hood</h2>
  <div class="diagram">You (vision) → OpenClaw Agent (execution) → Mailtarget API (delivery)</div>
  <ul>
    <li><strong>You</strong> decide what to send and who to send it to</li>
    <li><strong>OpenClaw</strong> writes the content, builds the HTML, sets up domains, calls the API</li>
    <li><strong>Mailtarget</strong> handles delivery, authentication (SPF/DKIM/DMARC), tracking, and reliability</li>
  </ul>

  <h2>Tracking &amp; Events</h2>
  <p>Enable open and click tracking by telling your agent:</p>
  <blockquote>
    <p>"Send the email with open tracking and click tracking enabled."</p>
  </blockquote>
  <p>The agent sets <code>openTracking: true</code> and <code>clickTracking: true</code> in the API call. Mailtarget fires webhook events for opens, clicks, bounces, and deliveries.</p>

  <h2>Troubleshooting</h2>
  <table>
    <thead>
      <tr><th>Problem</th><th>Fix</th></tr>
    </thead>
    <tbody>
      <tr><td><code>401 Unauthorized</code></td><td>Check your API key is correct and active</td></tr>
      <tr><td><code>400 Bad Request</code></td><td>Verify the <code>from</code> email uses a verified sending domain</td></tr>
      <tr><td>Email not arriving</td><td>Check spam folder; verify SPF/DKIM records for your domain</td></tr>
      <tr><td><code>MAILTARGET_API_KEY</code> not found</td><td>Ensure the env var is set in the gateway environment</td></tr>
      <tr><td>Domain verification fails</td><td>DNS propagation can take up to 5 minutes — tell the agent to retry</td></tr>
    </tbody>
  </table>

  <h2>Resources</h2>
  <ul>
    <li><a href="https://developer.mailtarget.co">Mailtarget API Docs</a></li>
    <li><a href="https://app.mailtarget.co">Mailtarget Dashboard</a></li>
    <li><a href="https://docs.openclaw.ai">OpenClaw Docs</a></li>
    <li><a href="https://clawhub.ai">ClawHub Marketplace</a></li>
  </ul>

</body>
</html>
```

