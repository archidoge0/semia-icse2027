---
name: sendgrid
description: SendGrid email platform integration for sending and receiving emails. Routes to sub-skills for outbound transactional emails (send-email) and receiving via Inbound Parse Webhook (sendgrid-inbound). Use when user mentions SendGrid, transactional email, email API, inbound email parsing, or email webhooks. Triggers on SendGrid, send email, receive email, email webhook, Inbound Parse, transactional email.
requirements:
  env:
    - SENDGRID_API_KEY
  env_optional:
    - SENDGRID_FROM
  binaries:
    - curl
    - jq
    - node
  binaries_optional:
    - dig
    - nslookup
metadata:
  openclaw:
    requires:
      env:
        - SENDGRID_API_KEY
      bins:
        - curl
        - jq
        - node
    notes: |
      Scripts operate on user-provided file paths (send-html-email.sh) and network endpoints (verify-inbound-setup.sh). Review scripts before executing. Use a SendGrid API key scoped to Mail Send only.
---

# SendGrid

## Overview

SendGrid is an email platform for developers. This skill routes to feature-specific sub-skills.

## Sub-Skills

| Feature | Skill | Use When |
|---------|-------|----------|
| **Sending emails** | `send-email` | Transactional emails, notifications, simple sends, dynamic templates |
| **Receiving emails** | `sendgrid-inbound` | Inbound Parse Webhook, MX record setup, parsing incoming email |

## Common Setup

### API Key

Store in environment variable:
```bash
export SENDGRID_API_KEY=SG.xxxxxxxxx
```

### SDK Installation

See `send-email` skill for installation instructions across supported languages.

## When to use SendGrid vs other services

```
What's your use case?
├─ Transactional emails (receipts, notifications, password resets)
│  └─ SendGrid (send-email) ✅
├─ Marketing campaigns / bulk email
│  └─ Consider SendGrid Marketing Campaigns (outside this skill)
├─ Receiving emails programmatically
│  └─ SendGrid Inbound Parse (sendgrid-inbound) ✅
└─ Simple SMTP relay
   └─ SendGrid SMTP (outside this skill)
```

## Resources

- [SendGrid Documentation](https://docs.sendgrid.com)
- [SendGrid Node SDK](https://github.com/sendgrid/sendgrid-nodejs)
- [Email API v3 Reference](https://docs.sendgrid.com/api-reference/mail-send/mail-send)

## [Additional Markdown]

### README.md

```
 ____  _____ _   _ ____   ____ ____  ___ ____    ____  _  _____ _     _     ____  
/ ___|| ____| \ | |  _ \ / ___|  _ \|_ _|  _ \  / ___|| |/ /_ _| |   | |   / ___| 
\___ \|  _| |  \| | | | | |  _| |_) || || | | | \___ \| ' / | || |   | |   \___ \ 
 ___) | |___| |\  | |_| | |_| |  _ < | || |_| |  ___) | . \ | || |___| |___ ___) |
|____/|_____|_| \_|____/ \____|_| \_\___|____/  |____/|_|\_\___|_____|_____|____/ 
```

# SendGrid Skills

AI agent skills for SendGrid email platform integration. Send transactional emails and receive inbound emails programmatically using the [SendGrid](https://sendgrid.com) v3 Web API.

## Available Skills

### 📤 [`send-email`](./send-email)
Send transactional emails and notifications via SendGrid's Mail Send API. Supports:
- Simple text/HTML emails
- Attachments
- CC/BCC recipients
- Dynamic templates with personalization
- Reply-to addresses

**Common use cases:** Welcome emails, password resets, receipts, notifications, automated alerts

### 📥 [`sendgrid-inbound`](./sendgrid-inbound)
Receive and parse inbound emails via SendGrid's Inbound Parse Webhook. Covers:
- MX record setup and DNS configuration
- Webhook endpoint implementation
- Multipart payload parsing
- Attachment handling
- Security best practices (auth, allowlisting, rate limiting)

**Common use cases:** Email-to-app workflows, support ticket creation from email, auto-reply systems, email parsing

## Installation

### Via ClawHub (recommended)
```bash
clawhub install sendgrid-skills
```

### Manual Installation
```bash
git clone https://github.com/vince-winkintel/sendgrid-skills.git
```

## Quick Start

### Sending Email

**1. Set API key:**
```bash
export SENDGRID_API_KEY=SG.xxxxxxxxx
```

**2. Example prompts for AI agent:**
- "Send a welcome email to vince@example.com"
- "Send a password reset email with a dynamic template"
- "Send a receipt email with PDF attachment"

**3. Direct usage (Node.js):**
```typescript
import sgMail from '@sendgrid/mail';

sgMail.setApiKey(process.env.SENDGRID_API_KEY!);

await sgMail.send({
  from: 'support@example.com',
  to: 'user@example.com',
  subject: 'Welcome!',
  text: 'Welcome to our service',
  html: '<p>Welcome to our service</p>',
});
```

### Receiving Email

**1. Configure MX record:**
```
Type: MX
Host: parse.example.com
Priority: 10
Value: mx.sendgrid.net
```

**2. Configure Inbound Parse** in SendGrid Console with webhook URL

**3. Example prompts for AI agent:**
- "Set up an inbound email parser for support@parse.example.com"
- "Parse incoming email attachments and store in S3"
- "Create a webhook handler for email-to-ticket conversion"

## Supported Languages

- **Node.js / TypeScript** (recommended, `@sendgrid/mail`)
- Python (`sendgrid` package)
- Go (`sendgrid-go`)
- PHP (`sendgrid-php`)
- Ruby (`sendgrid-ruby`)
- Java (`sendgrid-java`)
- C# / .NET (`SendGrid`)
- cURL (direct API calls)

## Prerequisites

- SendGrid account ([sign up free](https://signup.sendgrid.com))
- Verified sender identity or authenticated domain
- API key with Mail Send permissions

**Get your API key:** <https://app.sendgrid.com/settings/api_keys>

## Features

✅ **Comprehensive workflows** - Step-by-step guides for common tasks  
✅ **Decision trees** - "Plain send vs Dynamic Templates", "How to secure webhooks"  
✅ **Troubleshooting** - Self-service problem solving for common issues  
✅ **Multi-language support** - Examples for 8+ programming languages  
✅ **Security best practices** - Webhook authentication, rate limiting, input validation  

## Documentation

- [SendGrid Official Docs](https://docs.sendgrid.com)
- [Mail Send API Reference](https://docs.sendgrid.com/api-reference/mail-send/mail-send)
- [Inbound Parse Webhook](https://docs.sendgrid.com/for-developers/parsing-email/setting-up-the-inbound-parse-webhook)

## Examples

See skill-specific documentation:
- [`send-email/references/single-email-examples.md`](./send-email/references/single-email-examples.md)
- [`sendgrid-inbound/references/webhook-examples.md`](./sendgrid-inbound/references/webhook-examples.md)

## License

MIT

### scripts/README.md

# SendGrid Skills - Automation Scripts

Token-efficient scripts for common SendGrid operations. Execute without loading into context.

## Available Scripts

### 📤 send-test-email.sh

Send a test email to validate SendGrid API key and configuration.

**Usage:**
```bash
./scripts/send-test-email.sh <recipient-email> [subject] [message]
```

**Examples:**
```bash
# Simple test
./scripts/send-test-email.sh test@example.com

# Custom subject and message
./scripts/send-test-email.sh test@example.com "Test Subject" "Test message body"
```

**Environment variables:**
- `SENDGRID_API_KEY` - SendGrid API key (required)
- `SENDGRID_FROM` - Sender email (default: test@example.com)

**What it does:**
- Validates API key is set
- Sends plain text email via SendGrid Mail Send API
- Reports success/failure with helpful error messages
- Handles common errors (401, 403, 429, 500)

**Limitations:**
- Plain text only (no HTML)
- For HTML emails, use `send-html-email.sh`

**Common errors:**
- **401 Unauthorized**: API key invalid or missing Mail Send permissions
- **403 Forbidden**: Sender email not verified (verify at SendGrid Console)
- **429 Too Many Requests**: Rate limit exceeded

---

### 📧 send-html-email.sh

Send HTML-formatted email via SendGrid API.

**Usage:**
```bash
./scripts/send-html-email.sh <recipient> <subject> <html-content-or-file>
```

**Examples:**
```bash
# Send HTML string
./scripts/send-html-email.sh user@example.com "Welcome" "<h1>Hello!</h1><p>Welcome to our service.</p>"

# Send HTML file
./scripts/send-html-email.sh user@example.com "Daily Report" /path/to/report.html

# With custom sender
export SENDGRID_FROM="noreply@example.com"
./scripts/send-html-email.sh user@example.com "Newsletter" newsletter.html
```

**Environment variables:**
- `SENDGRID_API_KEY` - SendGrid API key (required)
- `SENDGRID_FROM` - Sender email (default: test@example.com)

**What it does:**
- Accepts HTML string or file path
- Properly escapes special characters (quotes, newlines, etc.)
- Sends HTML email with `text/html` content type
- Uses `jq` for safe JSON construction

**Use cases:**
- Daily reports/summaries
- Newsletters
- Formatted notifications
- Rich content emails

**Benefits over send-test-email.sh:**
- Handles complex HTML with special characters
- Supports file input (easier for large templates)
- Proper JSON escaping via `jq`

---

### 📥 verify-inbound-setup.sh

Verify SendGrid Inbound Parse configuration (MX records, webhook endpoint).

**Usage:**
```bash
./scripts/verify-inbound-setup.sh <hostname> [webhook-url]
```

**Examples:**
```bash
# Check MX record only
./scripts/verify-inbound-setup.sh parse.example.com

# Check MX record and test webhook
./scripts/verify-inbound-setup.sh parse.example.com https://webhook.example.com/parse
```

**What it does:**
- Checks MX record points to `mx.sendgrid.net`
- Validates DNS propagation
- (Optional) Tests webhook endpoint accessibility
- Provides clear next steps

**Checks:**
1. MX record exists for hostname
2. MX record value is `mx.sendgrid.net`
3. (Optional) Webhook endpoint returns 2xx or 401 (auth protected)

**Note:** DNS propagation can take 24-48 hours after MX record creation.

---

### 🔧 parse-webhook-payload.js

Parse SendGrid Inbound Parse webhook payload from multipart/form-data.

**Usage:**
```bash
node scripts/parse-webhook-payload.js < payload.txt
curl https://webhook.example.com/parse | node scripts/parse-webhook-payload.js
```

**What it does:**
- Reads multipart/form-data from stdin
- Extracts email fields: from, to, cc, subject, text, html
- Parses email headers
- Extracts SMTP envelope data
- Identifies attachments
- Outputs structured JSON

**Output fields:**
```json
{
  "from": "alice@example.com",
  "to": "support@parse.example.com",
  "subject": "Help request",
  "text": "Plain text body",
  "html": "<p>HTML body</p>",
  "headers": {
    "Date": "...",
    "Message-ID": "...",
    ...
  },
  "envelope": {
    "to": ["support@parse.example.com"],
    "from": "alice@example.com"
  },
  "attachments": [
    {"field": "attachment1", "content": "..."}
  ]
}
```

**Use cases:**
- Debug webhook payloads
- Test payload parsing logic
- Extract email data for processing

---

## Benefits

### Token Efficiency
Scripts execute without loading into context - only output consumes tokens. **~90% token savings** for repetitive operations.

### Deterministic Operations
No code regeneration needed for common tasks. Same input = same output.

### Quick Testing
Validate configuration in seconds without writing code.

## Prerequisites

### send-test-email.sh
- `curl` command
- `SENDGRID_API_KEY` environment variable

### send-html-email.sh
- `curl` command
- `jq` command (for JSON escaping)
- `SENDGRID_API_KEY` environment variable

### verify-inbound-setup.sh
- `dig` or `nslookup` command
- `curl` command (for webhook testing)

### parse-webhook-payload.js
- Node.js runtime

## Integration with Skills

Scripts are referenced from relevant skills:

- **send-email** skill → `send-test-email.sh`, `send-html-email.sh`
- **sendgrid-inbound** skill → `verify-inbound-setup.sh`, `parse-webhook-payload.js`

## Error Handling

All scripts:
- Return non-zero exit codes on failure
- Provide actionable error messages
- Include help via `--help` flag

## Examples

### Complete Inbound Parse Setup Workflow

```bash
# 1. Verify MX record and webhook
./scripts/verify-inbound-setup.sh parse.example.com https://webhook.example.com/parse

# 2. Send test email to trigger webhook
echo "Test email body" | mail -s "Test" anything@parse.example.com

# 3. Parse webhook payload (from logs or capture)
curl https://webhook.example.com/parse | node scripts/parse-webhook-payload.js
```

### Send Email Workflow

```bash
# 1. Test API key
export SENDGRID_API_KEY=SG.xxxxxxxxx
export SENDGRID_FROM=support@example.com
./scripts/send-test-email.sh test@example.com

# 2. If successful, integrate into application
# (API key is valid and sender is verified)
```

## Contributing

When adding new scripts:
1. Include `--help` flag
2. Use `set -e` for bash scripts (exit on error)
3. Provide clear error messages
4. Document in this README
5. Reference from relevant SKILL.md files

### send-email/SKILL.md

---
name: send-email
description: Send transactional emails and notifications via SendGrid v3 Mail Send API. Supports simple emails, HTML/text content, attachments, CC/BCC, dynamic templates, and personalization. Use when sending welcome emails, password resets, receipts, notifications, or any programmatic email. Triggers on send email, transactional email, SendGrid send, email notification, welcome email, password reset email, email template, dynamic template.
---

# Send Email with SendGrid

## Overview

SendGrid provides a single **Mail Send** endpoint for sending email via the v3 API. The Node SDK (`@sendgrid/mail`) is the recommended integration for JavaScript/TypeScript.

**Use this skill when:**
- Sending transactional emails (welcome, password reset, receipts)
- Sending simple notifications
- You need basic text/HTML emails with optional attachments
- Using dynamic templates for personalized content

## Quick Start

### Test Your Configuration First
```bash
# Validate API key and send test email
../scripts/send-test-email.sh recipient@example.com
```

**Then integrate:**

1. **Detect project language** (package.json, requirements.txt, go.mod, etc.)
2. **Install SDK** (preferred) or use cURL - See [references/installation.md](references/installation.md)
3. **Prepare message** with `from`, `to`, `subject`, and `text` or `html`
4. **Send and handle errors** (retry on 429/5xx)

## Required Parameters

| Parameter | Type | Description |
|----------|------|-------------|
| `from` | string | Sender email (must be verified) |
| `to` | string or string[] | Recipient email(s) |
| `subject` | string | Email subject |
| `text` or `html` | string | Email body content |

## Optional Parameters

| Parameter | Type | Description |
|----------|------|-------------|
| `cc` | string or string[] | CC recipients |
| `bcc` | string or string[] | BCC recipients |
| `reply_to` | string | Reply-to address |
| `attachments` | array | Base64-encoded attachments |
| `template_id` | string | Dynamic template ID (if using templates) |
| `dynamic_template_data` | object | Template data (if using templates) |

## Minimal Example (Node.js)

```ts
import sgMail from '@sendgrid/mail';

sgMail.setApiKey(process.env.SENDGRID_API_KEY!);

await sgMail.send({
  from: 'Support <support@winkintel.com>',
  to: 'vince@winkintel.com',
  subject: 'Hello from SendGrid',
  text: 'This is a test email.',
  html: '<p>This is a test email.</p>',
});
```

## Templates (Dynamic Templates)

If using SendGrid Dynamic Templates, supply `template_id` and `dynamic_template_data` instead of `html`/`text`.

```ts
await sgMail.send({
  from: 'Support <support@winkintel.com>',
  to: 'vince@winkintel.com',
  templateId: 'd-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
  dynamicTemplateData: { first_name: 'Vince' },
});
```

## Decision: Plain Send vs Dynamic Templates?

```
How complex is your email?
├─ Simple, one-off message
│  └─ Plain send (html/text) ✅
├─ Reusable design with variables
│  └─ Dynamic Template ✅
└─ Personalized at scale
   └─ Dynamic Template with merge tags ✅
```

**Use plain send when:**
- Quick, simple messages
- Content changes every time
- No design reusability needed

**Use dynamic templates when:**
- Consistent design across emails
- Variable substitution (names, dates, etc.)
- Non-technical teams manage email content
- A/B testing email designs

## Troubleshooting

**"401 Unauthorized":**
- API key invalid or missing
- Check `SENDGRID_API_KEY` environment variable
- Verify key has mail send permissions

**"403 Forbidden":**
- Sender email not verified
- Go to SendGrid Console → Settings → Sender Authentication
- Verify single sender or authenticate domain

**"429 Too Many Requests":**
- Rate limit exceeded
- Implement exponential backoff (retry after 1s, 2s, 4s...)
- Consider upgrading SendGrid plan

**"500/503 Service Errors":**
- SendGrid temporary service issue
- Retry with exponential backoff
- Check SendGrid status page

**Emails not arriving:**
- Check recipient spam folder
- Verify sender domain authentication (SPF/DKIM)
- Use both `text` and `html` for better deliverability
- Avoid spam trigger words in subject/body

## Best Practices (Short)

- Always set **both** `text` and `html` when possible (deliverability + accessibility).
- Retry **only** on 429 or 5xx errors with exponential backoff.
- Use verified senders; unverified domains will fail.
- Avoid fake addresses at real providers; test with addresses you control.

For deeper details, see:
- [references/best-practices.md](references/best-practices.md)
- [references/single-email-examples.md](references/single-email-examples.md)

## Automation Scripts

**Quick testing:**
- `scripts/send-test-email.sh` - Send plain text test email (API key validation)
- `scripts/send-html-email.sh` - Send HTML email (newsletters, reports, formatted content)

See [scripts/README.md](../scripts/README.md) for usage examples.

## Related Skills

**Receiving email responses:**
- See `sendgrid-inbound` for handling incoming emails via Inbound Parse Webhook
- Common use case: Auto-reply systems, support ticket creation from email

### send-email/references/best-practices.md

# Best Practices (SendGrid)

## Required

- **Verified sender/domain**: Ensure `from` uses a verified sender identity.
- **Use both text + HTML**: Improves deliverability and accessibility.
- **Handle errors correctly**:
  - **400/401/403/422**: Fix request or credentials; do not retry.
  - **429**: Rate limit; retry with exponential backoff.
  - **5xx**: Retry with exponential backoff.

## Attachments

- Base64-encode content.
- Include `type` (MIME) when known.
- Keep payload sizes reasonable; avoid large attachments unless necessary.
- SendGrid limits: max 30 MB total payload; keep attachments under that cap.

## Rate Limits

- **429**: rate limited — retry with exponential backoff.
- **5xx**: server error — retry with exponential backoff.
- **400/401/403/422**: fix request or credentials; do **not** retry.

## Idempotency

SendGrid doesn’t support idempotency keys for Mail Send. If you need idempotency:
- Track your own message IDs and ensure you don’t send duplicates on retry.
- Persist send attempts and outcomes in your DB.

## Testing

- Avoid fake addresses at real providers (bounces hurt reputation).
- Prefer sending to addresses you control (e.g., `vince@winkintel.com`).

### send-email/references/installation.md

# Installation (SendGrid SDK)

## Node.js / TypeScript

```bash
pnpm add @sendgrid/mail
```

```ts
import sgMail from '@sendgrid/mail';
sgMail.setApiKey(process.env.SENDGRID_API_KEY!);
```

## Python

```bash
pip install sendgrid
```

```py
import os
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail

sg = SendGridAPIClient(os.environ.get('SENDGRID_API_KEY'))
```

## Go

```bash
go get github.com/sendgrid/sendgrid-go
```

```go
import (
  "os"
  "github.com/sendgrid/sendgrid-go"
  "github.com/sendgrid/sendgrid-go/helpers/mail"
)

sg := sendgrid.NewSendClient(os.Getenv("SENDGRID_API_KEY"))
```

## PHP

```bash
composer require sendgrid/sendgrid
```

## Ruby

```bash
gem install sendgrid-ruby
```

## Java

```xml
<dependency>
  <groupId>com.sendgrid</groupId>
  <artifactId>sendgrid-java</artifactId>
  <version>4.10.3</version>
</dependency>
```

## C# (.NET)

```bash
dotnet add package SendGrid
```

## cURL

```bash
curl -X POST "https://api.sendgrid.com/v3/mail/send" \
  -H "Authorization: Bearer $SENDGRID_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"personalizations":[{"to":[{"email":"vince@winkintel.com"}]}],"from":{"email":"support@winkintel.com"},"subject":"Hello","content":[{"type":"text/plain","value":"Hi"}]}'
```

## Templates (Dynamic)

Dynamic templates are referenced by `template_id` and optional `dynamic_template_data`.
See: <https://docs.sendgrid.com/ui/sending-email/how-to-send-an-email-with-dynamic-templates>

### send-email/references/single-email-examples.md

# Single Email Examples (SendGrid)

## Node.js / TypeScript

```ts
import sgMail from '@sendgrid/mail';

sgMail.setApiKey(process.env.SENDGRID_API_KEY!);

await sgMail.send({
  from: 'Support <support@winkintel.com>',
  to: ['vince@winkintel.com'],
  cc: ['cc@example.com'],
  bcc: ['bcc@example.com'],
  replyTo: 'support@winkintel.com',
  subject: 'SendGrid test',
  text: 'Plain text body',
  html: '<p>HTML body</p>',
  attachments: [
    {
      filename: 'hello.txt',
      content: Buffer.from('hello').toString('base64'),
      type: 'text/plain',
      disposition: 'attachment',
    }
  ]
});
```

### Dynamic Template (Node)

```ts
await sgMail.send({
  from: 'Support <support@winkintel.com>',
  to: ['vince@winkintel.com'],
  templateId: 'd-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
  dynamicTemplateData: { first_name: 'Vince' }
});
```

## Python

```py
import os
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail, Email, To, Cc, Bcc, ReplyTo, Attachment, FileContent, FileName, FileType, Disposition

message = Mail(
    from_email=Email('support@winkintel.com'),
    to_emails=To('vince@winkintel.com'),
    subject='SendGrid test',
    plain_text_content='Plain text body',
    html_content='<p>HTML body</p>'
)
message.add_cc(Cc('cc@example.com'))
message.add_bcc(Bcc('bcc@example.com'))
message.reply_to = ReplyTo('support@winkintel.com')

attachment = Attachment(
    FileContent('aGVsbG8='),
    FileName('hello.txt'),
    FileType('text/plain'),
    Disposition('attachment')
)
message.add_attachment(attachment)

sg = SendGridAPIClient(os.environ.get('SENDGRID_API_KEY'))
response = sg.send(message)
```

### Dynamic Template (Python)

```py
message = Mail(
    from_email='support@winkintel.com',
    to_emails='vince@winkintel.com'
)
message.template_id = 'd-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'
message.dynamic_template_data = {'first_name': 'Vince'}

sg = SendGridAPIClient(os.environ.get('SENDGRID_API_KEY'))
sg.send(message)
```

## cURL

```bash
curl -X POST "https://api.sendgrid.com/v3/mail/send" \
  -H "Authorization: Bearer $SENDGRID_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"personalizations":[{"to":[{"email":"vince@winkintel.com"}],"cc":[{"email":"cc@example.com"}],"bcc":[{"email":"bcc@example.com"}]}],"from":{"email":"support@winkintel.com"},"reply_to":{"email":"support@winkintel.com"},"subject":"SendGrid test","content":[{"type":"text/plain","value":"Plain text body"},{"type":"text/html","value":"<p>HTML body</p>"}],"attachments":[{"content":"aGVsbG8=","type":"text/plain","filename":"hello.txt","disposition":"attachment"}]}'
```

### Dynamic Template (cURL)

```bash
curl -X POST "https://api.sendgrid.com/v3/mail/send" \
  -H "Authorization: Bearer $SENDGRID_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"from":{"email":"support@winkintel.com"},"personalizations":[{"to":[{"email":"vince@winkintel.com"}],"dynamic_template_data":{"first_name":"Vince"}}],"template_id":"d-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"}'
```

### sendgrid-inbound/SKILL.md

---
name: sendgrid-inbound
description: Receive inbound emails via SendGrid Inbound Parse Webhook. Covers MX record setup, webhook configuration, payload parsing, attachment handling, and security best practices. Use when receiving emails programmatically, parsing email content, handling email replies, or building email-to-app workflows. Triggers on receive email, inbound email, email webhook, parse email, email to app, MX record, Inbound Parse.
---

# Receive Emails with SendGrid (Inbound Parse)

## Overview

SendGrid's **Inbound Parse Webhook** receives emails for a specific hostname/subdomain, parses the message, and POSTs it to your webhook as `multipart/form-data`.

**Key differences vs Resend:**
- SendGrid **posts the full parsed email** (text/html/headers/attachments) directly to your webhook.
- There is **no official signature verification** for Inbound Parse (unlike SendGrid Event Webhook). You must secure the endpoint yourself.

## Quick Start

### Verify Your Setup First
```bash
# Check MX record and test webhook
../scripts/verify-inbound-setup.sh parse.example.com https://webhook.example.com/parse
```

**Then configure:**

1. **Create MX record** pointing to `mx.sendgrid.net` for a dedicated hostname (recommended: subdomain).
2. **Configure Inbound Parse** in SendGrid Console with a receiving domain + destination URL.
3. **Handle the webhook**: parse `multipart/form-data`, read `text`, `html`, `headers`, and attachments.
4. **Secure the endpoint** (basic auth, allowlists, size limits).

### Parse Webhook Payloads
```bash
# Debug or test payload parsing
node ../scripts/parse-webhook-payload.js < payload.txt
```

## DNS / MX Setup

Create an MX record for a dedicated hostname:

| Setting | Value |
|---------|-------|
| **Type** | MX |
| **Host** | `parse` (or another subdomain) |
| **Priority** | 10 |
| **Value** | `mx.sendgrid.net` |

**Recommendation:** Use a subdomain to avoid disrupting existing email providers (e.g., `parse.example.com`).

## Inbound Parse Configuration

In SendGrid Console:

- **Settings → Inbound Parse**
- Add **Receiving Domain** and **Destination URL**
- Example receiving address: `anything@parse.example.com`

## Webhook Payload (Multipart/Form-Data)

SendGrid posts data like:

- `from`, `to`, `cc`, `subject`
- `text`, `html`
- `headers` (raw email headers)
- `envelope` (JSON with SMTP envelope data)
- `attachments` (count)
- `attachmentX` (file content; filename in part)

**Example fields** (varies by config):
```
from: "Alice <alice@example.com>"
to: "support@parse.example.com"
subject: "Help"
text: "Plain text body"
html: "<p>HTML body</p>"
headers: "...raw headers..."
envelope: {"to":["support@parse.example.com"],"from":"alice@example.com"}
attachments: 2
attachment1: <file>
attachment2: <file>
```

## Decision: How to Secure Inbound Parse Webhook?

```
Security requirements?
├─ Public endpoint (internet-facing)
│  └─ Basic auth + IP allowlist + size limits + content validation
├─ Internal only (VPN/private network)
│  └─ Network ACL + basic auth
└─ High security (PCI/HIPAA)
   └─ mTLS + custom signature verification + request logging
```

**Minimum security (public endpoints):**
- Basic authentication on webhook URL
- IP allowlist (SendGrid IP ranges)
- Request size limits (10-25 MB)
- Content-type validation (`multipart/form-data`)

**Additional hardening:**
- Rate limiting per sender
- Spam filtering / sender validation
- HTML sanitization before storage
- Attachment virus scanning

## Security Best Practices

Because Inbound Parse has **no signature verification**, treat inbound data as untrusted:

- **Require basic auth** on the webhook URL.
- **Allowlist sender domains** if appropriate.
- **Limit request size** (e.g., 10–25 MB) to avoid abuse.
- **Validate content-type** (`multipart/form-data`).
- **Do not execute or render HTML** without sanitization.
- **Protect against prompt injection** if forwarding to AI systems.

## Troubleshooting

**MX record not resolving:**
- DNS propagation can take 24-48 hours
- Verify MX record with `dig parse.example.com MX` or `nslookup -type=MX parse.example.com`
- Check for typos in hostname or value

**Webhook not receiving emails:**
- Verify webhook URL is publicly accessible (test with curl)
- Check firewall rules / security groups
- Ensure endpoint returns 200 OK response
- Check SendGrid Inbound Parse logs in console

**Payload parsing errors:**
- Verify you're handling `multipart/form-data` correctly
- Use a multipart parser library (e.g., `multer` for Node.js)
- Log raw request body for debugging

**Attachments too large:**
- Configure web server size limits (nginx: `client_max_body_size`)
- Application size limits (Express: `limit` in body-parser)
- SendGrid default max is 30 MB per email

**Unauthorized webhook access:**
- Add basic authentication to webhook URL
- Allowlist SendGrid IP ranges (see SendGrid docs)
- Use HTTPS only
- Monitor for suspicious activity

## Examples

See:
- [references/webhook-examples.md](references/webhook-examples.md)
- [references/best-practices.md](references/best-practices.md)

## Related Skills

**Sending automated responses:**
- See `send-email` for sending replies or auto-responses
- Common use case: Support ticket auto-replies, confirmation emails

### sendgrid-inbound/references/best-practices.md

# Inbound Parse Best Practices (SendGrid)

## Security

- **No signature verification**: protect the endpoint with basic auth and allowlists.
- **Limit size**: reject requests above a sane size (10–25 MB).
- **Validate content-type**: require `multipart/form-data`.
- **Sanitize** HTML before rendering.
- **Prompt injection**: never feed raw inbound content to LLMs without filtering.

## DNS / Routing

- Use a **subdomain** for inbound parse to avoid disrupting existing MX records.
- Keep MX priority low (10).
- Use a dedicated receiving address such as `support@parse.example.com`.

## Attachments

- Scan attachments before storage/processing.
- Avoid executing attachments; treat all files as untrusted.
- Store files in object storage with antivirus scanning when possible.

### sendgrid-inbound/references/webhook-examples.md

# Inbound Parse Webhook Examples (SendGrid)

## Node.js (Express)

```ts
import express from 'express';
import multer from 'multer';

const app = express();
const upload = multer({ limits: { fileSize: 25 * 1024 * 1024 } });

app.post('/inbound', upload.any(), (req, res) => {
  const { from, to, subject, text, html, headers, envelope } = req.body;
  const attachments = req.files || [];

  console.log({ from, to, subject });
  console.log('text:', text?.slice(0, 200));
  console.log('html:', html?.slice(0, 200));

  // attachments
  for (const file of attachments) {
    console.log(file.originalname, file.mimetype, file.size);
  }

  res.status(200).send('OK');
});
```

## Python (Flask)

```py
from flask import Flask, request

app = Flask(__name__)

@app.post('/inbound')
def inbound():
    form = request.form
    files = request.files

    from_addr = form.get('from')
    to_addr = form.get('to')
    subject = form.get('subject')
    text = form.get('text')
    html = form.get('html')

    # attachments
    for key, f in files.items():
        print(key, f.filename, f.content_type)

    return 'OK', 200
```

## cURL (test webhook)

```bash
curl -X POST https://your-domain.com/inbound \
  -F from='alice@example.com' \
  -F to='support@parse.example.com' \
  -F subject='Hello' \
  -F text='Plain text body' \
  -F html='<p>HTML body</p>' \
  -F attachment1=@./hello.txt
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vince-winkintel",
  "slug": "sendgrid-skills",
  "displayName": "Sendgrid Skills",
  "latest": {
    "version": "1.2.2",
    "publishedAt": 1772078111654,
    "commit": "https://github.com/openclaw/skills/commit/59598ed19d342820e6bc704d8d605cc65231e088"
  },
  "history": [
    {
      "version": "1.2.1",
      "publishedAt": 1770953715389,
      "commit": "https://github.com/openclaw/skills/commit/495e5a7e0cac56c71d7ce1cec013d83628232058"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1770876446689,
      "commit": "https://github.com/openclaw/skills/commit/56c00ae930664ee42fe05824121b3a7e1374abec"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1769984651562,
      "commit": "https://github.com/clawdbot/skills/commit/847de503c3a570058a11d8679bd79c15c9b48a8f"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1769790223299,
      "commit": "https://github.com/clawdbot/skills/commit/90deebcf5b6743c884bcd8a3635f2b08c719f42a"
    }
  ]
}
```

### scripts/parse-webhook-payload.js

```javascript
#!/usr/bin/env node
/**
 * parse-webhook-payload.js - Parse SendGrid Inbound Parse webhook payload
 * 
 * Usage:
 *   node parse-webhook-payload.js < payload.txt
 *   curl https://webhook.example.com/parse | node parse-webhook-payload.js
 * 
 * Reads multipart/form-data from stdin and outputs structured JSON
 */

const readline = require('readline');

function parseMultipartFormData(input) {
  const lines = input.split('\n');
  const result = {
    headers: {},
    from: null,
    to: null,
    cc: null,
    subject: null,
    text: null,
    html: null,
    attachments: [],
    envelope: null,
  };

  let currentField = null;
  let currentValue = [];
  let inHeaders = false;
  let boundary = null;

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];

    // Detect boundary
    if (!boundary && line.startsWith('--')) {
      boundary = line.trim();
      continue;
    }

    // End of part
    if (boundary && line.trim() === boundary) {
      if (currentField && currentValue.length > 0) {
        const value = currentValue.join('\n').trim();
        
        // Store field
        if (currentField === 'headers') {
          result.headers = parseEmailHeaders(value);
        } else if (currentField === 'envelope') {
          try {
            result.envelope = JSON.parse(value);
          } catch (e) {
            result.envelope = value;
          }
        } else if (currentField.startsWith('attachment')) {
          result.attachments.push({
            field: currentField,
            content: value,
          });
        } else {
          result[currentField] = value;
        }
      }
      currentField = null;
      currentValue = [];
      continue;
    }

    // Content-Disposition line
    if (line.startsWith('Content-Disposition:')) {
      const match = line.match(/name="([^"]+)"/);
      if (match) {
        currentField = match[1];
      }
      continue;
    }

    // Skip Content-Type and other headers
    if (line.startsWith('Content-')) {
      continue;
    }

    // Empty line after headers
    if (line.trim() === '' && currentField) {
      continue;
    }

    // Collect content
    if (currentField) {
      currentValue.push(line);
    }
  }

  return result;
}

function parseEmailHeaders(headersText) {
  const headers = {};
  const lines = headersText.split('\n');
  
  let currentHeader = null;
  
  for (const line of lines) {
    if (line.startsWith(' ') || line.startsWith('\t')) {
      // Continuation of previous header
      if (currentHeader) {
        headers[currentHeader] += ' ' + line.trim();
      }
    } else {
      const colonIndex = line.indexOf(':');
      if (colonIndex > 0) {
        const name = line.substring(0, colonIndex).trim();
        const value = line.substring(colonIndex + 1).trim();
        currentHeader = name;
        headers[name] = value;
      }
    }
  }
  
  return headers;
}

// Help
if (process.argv.includes('--help') || process.argv.includes('-h')) {
  console.log('Usage: node parse-webhook-payload.js < payload.txt');
  console.log('');
  console.log('Parse SendGrid Inbound Parse webhook payload from stdin.');
  console.log('Outputs structured JSON with email fields.');
  console.log('');
  console.log('Examples:');
  console.log('  node parse-webhook-payload.js < payload.txt');
  console.log('  curl https://webhook.example.com/parse | node parse-webhook-payload.js');
  console.log('');
  console.log('Output fields:');
  console.log('  - from, to, cc, subject');
  console.log('  - text (plain text body)');
  console.log('  - html (HTML body)');
  console.log('  - headers (parsed email headers)');
  console.log('  - envelope (SMTP envelope data)');
  console.log('  - attachments (array of attachment data)');
  process.exit(0);
}

// Read from stdin
let input = '';

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout,
  terminal: false
});

rl.on('line', (line) => {
  input += line + '\n';
});

rl.on('close', () => {
  try {
    const parsed = parseMultipartFormData(input);
    console.log(JSON.stringify(parsed, null, 2));
  } catch (error) {
    console.error('Error parsing payload:', error.message);
    process.exit(1);
  }
});
```

### scripts/send-html-email.sh

```shell
#!/bin/bash
set -e

# send-html-email.sh
# Send HTML email via SendGrid API

show_help() {
  cat << EOF
Usage: $(basename "$0") <recipient> <subject> <html-content-or-file>

Send HTML-formatted email via SendGrid API.

ARGUMENTS:
  recipient           Recipient email address
  subject             Email subject line
  html-content        HTML content string OR path to HTML file

ENVIRONMENT VARIABLES:
  SENDGRID_API_KEY    SendGrid API key (required)
  SENDGRID_FROM       Sender email address (default: test@example.com)

EXAMPLES:
  # Send HTML string
  $(basename "$0") user@example.com "Welcome" "<h1>Hello!</h1><p>Welcome to our service.</p>"

  # Send HTML file
  $(basename "$0") user@example.com "Daily Report" /path/to/report.html

  # With custom sender
  export SENDGRID_FROM="noreply@example.com"
  $(basename "$0") user@example.com "Newsletter" newsletter.html

EXIT CODES:
  0   Email sent successfully
  1   Error (missing args, API key, or SendGrid API failure)

EOF
}

# Parse help flag
if [[ "$1" == "-h" ]] || [[ "$1" == "--help" ]]; then
  show_help
  exit 0
fi

# Validate arguments
if [[ $# -lt 3 ]]; then
  echo "❌ Error: Missing required arguments"
  echo ""
  show_help
  exit 1
fi

RECIPIENT="$1"
SUBJECT="$2"
HTML_INPUT="$3"

# Check for API key
if [[ -z "$SENDGRID_API_KEY" ]]; then
  echo "❌ Error: SENDGRID_API_KEY environment variable not set"
  echo ""
  echo "Get your API key at: https://app.sendgrid.com/settings/api_keys"
  echo "Then set it: export SENDGRID_API_KEY=SG.xxxxxxxxx"
  exit 1
fi

# Set default sender if not provided
FROM_EMAIL="${SENDGRID_FROM:-test@example.com}"

# Security: Validate file path inputs to prevent arbitrary file read.
# If HTML_INPUT looks like a file path (starts with / or ./, or -f resolves it as a file),
# we validate before reading:
#   - Must end in .html or .htm (no reading arbitrary system files)
#   - Must not contain .. (no directory traversal)
#   - Must resolve to a real, existing file via realpath
if [[ "$HTML_INPUT" == /* ]] || [[ "$HTML_INPUT" == ./* ]] || [[ -f "$HTML_INPUT" ]]; then
  # Reject directory traversal attempts
  if [[ "$HTML_INPUT" == *..* ]]; then
    echo "❌ Error: File path must not contain '..' (directory traversal is not allowed)"
    exit 1
  fi
  # Require .html or .htm extension
  if [[ "$HTML_INPUT" != *.html ]] && [[ "$HTML_INPUT" != *.htm ]]; then
    echo "❌ Error: File path must end in .html or .htm"
    exit 1
  fi
  # Resolve to canonical path and confirm it exists
  RESOLVED_PATH=$(realpath --canonicalize-existing "$HTML_INPUT" 2>/dev/null) || {
    echo "❌ Error: File not found or path could not be resolved: $HTML_INPUT"
    exit 1
  }
  HTML_INPUT="$RESOLVED_PATH"
fi

# Determine if input is file or string
if [[ -f "$HTML_INPUT" ]]; then
  # Input is a validated file path — read its contents
  HTML_CONTENT=$(cat "$HTML_INPUT")
else
  # Input is an inline HTML string
  HTML_CONTENT="$HTML_INPUT"
fi

# Validate HTML content is not empty
if [[ -z "$HTML_CONTENT" ]]; then
  echo "❌ Error: HTML content is empty"
  exit 1
fi

echo "📧 Sending HTML email..."
echo "  From: $FROM_EMAIL"
echo "  To: $RECIPIENT"
echo "  Subject: $SUBJECT"
echo ""

# Build JSON payload using jq for proper escaping
# This handles special characters, quotes, newlines, etc.
JSON_PAYLOAD=$(jq -n \
  --arg from "$FROM_EMAIL" \
  --arg to "$RECIPIENT" \
  --arg subject "$SUBJECT" \
  --arg html "$HTML_CONTENT" \
  '{
    personalizations: [{
      to: [{email: $to}]
    }],
    from: {email: $from},
    subject: $subject,
    content: [{
      type: "text/html",
      value: $html
    }]
  }')

# Send via SendGrid API
RESPONSE=$(curl -s -w "\n%{http_code}" \
  --request POST \
  --url https://api.sendgrid.com/v3/mail/send \
  --header "Authorization: Bearer $SENDGRID_API_KEY" \
  --header 'Content-Type: application/json' \
  --data "$JSON_PAYLOAD")

# Extract HTTP status code (last line)
HTTP_CODE=$(echo "$RESPONSE" | tail -n1)
RESPONSE_BODY=$(echo "$RESPONSE" | head -n-1)

# Check response
if [[ "$HTTP_CODE" == "202" ]]; then
  echo "✅ Success! Email queued for delivery (HTTP $HTTP_CODE)"
  echo ""
  echo "Note: Check recipient inbox/spam folder in ~1 minute"
  exit 0
else
  echo "❌ Error: Unexpected response (HTTP $HTTP_CODE)"
  echo ""
  if [[ -n "$RESPONSE_BODY" ]]; then
    echo "Response: $RESPONSE_BODY"
  fi
  exit 1
fi
```

### scripts/send-test-email.sh

```shell
#!/bin/bash
# send-test-email.sh - Send a test email via SendGrid to validate configuration
#
# Usage: ./send-test-email.sh <recipient-email> [subject] [message]
#
# Examples:
#   ./send-test-email.sh vince@example.com
#   ./send-test-email.sh vince@example.com "Test Subject" "Test message body"

set -e

# Help
if [[ "$1" == "--help" ]] || [[ "$1" == "-h" ]]; then
  echo "Usage: $0 <recipient-email> [subject] [message]"
  echo ""
  echo "Send a test email via SendGrid to validate API key and configuration."
  echo ""
  echo "Examples:"
  echo "  $0 vince@example.com"
  echo "  $0 vince@example.com \"Test Subject\" \"Test message\""
  echo ""
  echo "Environment variables:"
  echo "  SENDGRID_API_KEY - SendGrid API key (required)"
  echo "  SENDGRID_FROM    - Sender email (default: test@example.com)"
  exit 0
fi

# Validate API key
if [[ -z "$SENDGRID_API_KEY" ]]; then
  echo "❌ Error: SENDGRID_API_KEY environment variable not set"
  echo ""
  echo "Get your API key at: https://app.sendgrid.com/settings/api_keys"
  echo "Then set it: export SENDGRID_API_KEY=SG.xxxxxxxxx"
  exit 1
fi

# Validate recipient
if [[ -z "$1" ]]; then
  echo "❌ Error: Recipient email required"
  echo "Usage: $0 <recipient-email> [subject] [message]"
  exit 1
fi

RECIPIENT="$1"
SUBJECT="${2:-SendGrid Test Email}"
MESSAGE="${3:-This is a test email sent via SendGrid API to validate configuration.}"
FROM="${SENDGRID_FROM:-test@example.com}"

echo "📧 Sending test email..."
echo "  From: $FROM"
echo "  To: $RECIPIENT"
echo "  Subject: $SUBJECT"
echo ""

# Send email via SendGrid API
RESPONSE=$(curl -s -w "\n%{http_code}" -X POST \
  https://api.sendgrid.com/v3/mail/send \
  -H "Authorization: Bearer $SENDGRID_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- <<EOF
{
  "personalizations": [{"to": [{"email": "$RECIPIENT"}]}],
  "from": {"email": "$FROM"},
  "subject": "$SUBJECT",
  "content": [
    {"type": "text/plain", "value": "$MESSAGE"},
    {"type": "text/html", "value": "<p>$MESSAGE</p>"}
  ]
}
EOF
)

# Extract status code and body
HTTP_CODE=$(echo "$RESPONSE" | tail -n1)
BODY=$(echo "$RESPONSE" | head -n-1)

# Check response
if [[ "$HTTP_CODE" == "202" ]]; then
  echo "✅ Success! Email queued for delivery (HTTP $HTTP_CODE)"
  echo ""
  echo "Note: Check recipient inbox/spam folder in ~1 minute"
elif [[ "$HTTP_CODE" == "401" ]]; then
  echo "❌ Error: Unauthorized (HTTP $HTTP_CODE)"
  echo "API key is invalid or missing Mail Send permissions"
  echo ""
  echo "Response: $BODY"
  exit 1
elif [[ "$HTTP_CODE" == "403" ]]; then
  echo "❌ Error: Forbidden (HTTP $HTTP_CODE)"
  echo "Sender email '$FROM' may not be verified"
  echo ""
  echo "Verify sender at: https://app.sendgrid.com/settings/sender_auth"
  echo ""
  echo "Response: $BODY"
  exit 1
else
  echo "❌ Error: Unexpected response (HTTP $HTTP_CODE)"
  echo ""
  echo "Response: $BODY"
  exit 1
fi
```

### scripts/verify-inbound-setup.sh

```shell
#!/bin/bash
# verify-inbound-setup.sh - Verify SendGrid Inbound Parse configuration
#
# Usage: ./verify-inbound-setup.sh <hostname> [webhook-url]
#
# Examples:
#   ./verify-inbound-setup.sh parse.example.com
#   ./verify-inbound-setup.sh parse.example.com https://webhook.example.com/parse

set -e

# Help
if [[ "$1" == "--help" ]] || [[ "$1" == "-h" ]]; then
  echo "Usage: $0 <hostname> [webhook-url]"
  echo ""
  echo "Verify SendGrid Inbound Parse configuration:"
  echo "  1. Check MX record points to mx.sendgrid.net"
  echo "  2. Validate DNS propagation"
  echo "  3. (Optional) Test webhook endpoint accessibility"
  echo ""
  echo "Examples:"
  echo "  $0 parse.example.com"
  echo "  $0 parse.example.com https://webhook.example.com/parse"
  exit 0
fi

# Validate hostname
if [[ -z "$1" ]]; then
  echo "❌ Error: Hostname required"
  echo "Usage: $0 <hostname> [webhook-url]"
  exit 1
fi

HOSTNAME="$1"
WEBHOOK_URL="$2"

# Security: Validate HOSTNAME to prevent shell injection.
# Only alphanumeric characters, dots, and hyphens are permitted.
# This blocks shell metacharacters and ensures dig/nslookup receive safe input.
if [[ ! "$HOSTNAME" =~ ^[a-zA-Z0-9]([a-zA-Z0-9.-]{0,251}[a-zA-Z0-9])?$ ]]; then
  echo "❌ Error: Invalid hostname. Only letters, numbers, dots, and hyphens are allowed."
  exit 1
fi

# Security: Validate WEBHOOK_URL to prevent SSRF (Server-Side Request Forgery).
# Only HTTPS URLs with clean hostnames are accepted.
# This blocks file://, http://, internal addresses, and shell metacharacters.
if [[ -n "$WEBHOOK_URL" ]]; then
  if [[ ! "$WEBHOOK_URL" =~ ^https://[a-zA-Z0-9]([a-zA-Z0-9.-]+)(:[0-9]+)?(/.*)?$ ]]; then
    echo "❌ Error: Webhook URL must use HTTPS (e.g. https://webhook.example.com/parse)"
    exit 1
  fi
fi

echo "🔍 Verifying Inbound Parse setup for: $HOSTNAME"
echo ""

# Check if dig is available
if ! command -v dig &> /dev/null; then
  echo "⚠️  Warning: 'dig' command not found, using 'nslookup' instead"
  USE_NSLOOKUP=1
fi

# Check MX record
echo "📝 Checking MX record..."
if [[ -n "$USE_NSLOOKUP" ]]; then
  MX_RECORDS=$(nslookup -type=MX "$HOSTNAME" 2>&1 | grep "mail exchanger" || true)
else
  MX_RECORDS=$(dig +short MX "$HOSTNAME" 2>&1 || true)
fi

if [[ -z "$MX_RECORDS" ]]; then
  echo "❌ Error: No MX records found for $HOSTNAME"
  echo ""
  echo "Expected MX record:"
  echo "  Type: MX"
  echo "  Host: $HOSTNAME"
  echo "  Priority: 10"
  echo "  Value: mx.sendgrid.net"
  echo ""
  echo "Note: DNS propagation can take 24-48 hours"
  exit 1
fi

echo "✅ MX records found:"
echo "$MX_RECORDS"
echo ""

# Check if mx.sendgrid.net is in records
if echo "$MX_RECORDS" | grep -q "mx.sendgrid.net"; then
  echo "✅ MX record correctly points to mx.sendgrid.net"
else
  echo "⚠️  Warning: MX record does not point to mx.sendgrid.net"
  echo ""
  echo "Expected: mx.sendgrid.net"
  echo "Found: $MX_RECORDS"
  echo ""
  echo "Update your MX record to:"
  echo "  Type: MX"
  echo "  Host: $HOSTNAME"
  echo "  Priority: 10"
  echo "  Value: mx.sendgrid.net"
  exit 1
fi

echo ""

# Test webhook if provided
if [[ -n "$WEBHOOK_URL" ]]; then
  echo "🌐 Testing webhook endpoint..."
  echo "URL: $WEBHOOK_URL"
  echo ""
  
  HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" -X POST "$WEBHOOK_URL" \
    -H "Content-Type: multipart/form-data" \
    -F "from=test@example.com" \
    -F "to=$HOSTNAME" \
    -F "subject=Test" \
    -F "text=Test message" \
    2>&1 || echo "000")
  
  if [[ "$HTTP_CODE" == "000" ]]; then
    echo "❌ Error: Could not connect to webhook endpoint"
    echo ""
    echo "Check:"
    echo "  - URL is correct and publicly accessible"
    echo "  - Firewall/security groups allow incoming traffic"
    echo "  - Server is running and listening on correct port"
    exit 1
  elif [[ "$HTTP_CODE" =~ ^2 ]]; then
    echo "✅ Webhook endpoint accessible (HTTP $HTTP_CODE)"
  elif [[ "$HTTP_CODE" == "401" ]]; then
    echo "✅ Webhook endpoint accessible but requires auth (HTTP $HTTP_CODE)"
    echo "   This is expected if you've configured basic auth"
  else
    echo "⚠️  Webhook returned HTTP $HTTP_CODE"
    echo "   Endpoint is accessible but may need configuration"
  fi
  echo ""
fi

# Summary
echo "📋 Summary:"
echo "  ✅ MX record configured correctly"
if [[ -n "$WEBHOOK_URL" ]]; then
  echo "  ✅ Webhook endpoint tested"
fi
echo ""
echo "Next steps:"
echo "  1. Configure Inbound Parse in SendGrid Console"
echo "     → Settings → Inbound Parse → Add Host & URL"
echo "  2. Set Hostname: $HOSTNAME"
if [[ -n "$WEBHOOK_URL" ]]; then
  echo "  3. Set Destination URL: $WEBHOOK_URL"
fi
echo "  4. Send test email to: anything@$HOSTNAME"
echo ""
echo "Note: DNS propagation can take up to 48 hours"
```

