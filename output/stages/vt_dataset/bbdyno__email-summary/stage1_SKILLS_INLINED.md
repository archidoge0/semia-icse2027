---
name: email-summary
description: Fetches recent emails from Gmail and provides concise summaries. Use when the user wants to check emails, get email summaries, or review their inbox.
homepage: https://github.com/yourusername/email-summary-skill
user-invocable: true
metadata:
  openclaw:
    requires:
      bins:
        - python3
      env:
        - GMAIL_CREDENTIALS_PATH
    os:
      - darwin
      - linux
      - win32
---

# Email Summary Skill

This skill fetches recent emails from your Gmail account and provides AI-powered summaries.

## How it works

When invoked, this skill will:

1. **Authenticate with Gmail API** using credentials at `$GMAIL_CREDENTIALS_PATH`
2. **Fetch recent emails** (default: last 10 unread emails)
3. **Summarize each email** with:
   - Sender and subject
   - Key points from the email body
   - Recommended actions or responses
4. **Present results** in an organized, easy-to-scan format

## Instructions for the Agent

When this skill is invoked:

1. First, verify that the Gmail API credentials exist at the path specified in `$GMAIL_CREDENTIALS_PATH` environment variable
2. Run the helper script located at `{baseDir}/scripts/fetch_emails.py` with the appropriate arguments:
   - Default: `python3 {baseDir}/scripts/fetch_emails.py --count 10`
   - With arguments: `python3 {baseDir}/scripts/fetch_emails.py $ARGUMENTS`
3. Parse the JSON output from the script
4. For each email, provide a concise summary including:
   - **From**: Sender name and email
   - **Subject**: Email subject line
   - **Summary**: 2-3 sentence summary of key points
   - **Action**: Suggested action (reply, archive, flag for follow-up, etc.)
5. Present all summaries in a well-formatted list

## Usage Examples

```
/email-summary
```
Fetches and summarizes the last 10 unread emails.

```
/email-summary --count 20
```
Fetches and summarizes the last 20 unread emails.

```
/email-summary --all
```
Fetches and summarizes all unread emails.

## Setup Requirements

Before using this skill, ensure:
- Gmail API credentials are configured
- Environment variable `GMAIL_CREDENTIALS_PATH` points to your credentials JSON file
- Python 3 and required packages are installed (see setup guide in README.md)

## [Additional Markdown]

### README.md

# Email Summary Skill for OpenClaw

AI-powered email summarization skill that fetches your Gmail messages and provides concise, actionable summaries.

## Features

- Fetch recent unread emails from Gmail
- AI-generated summaries with key points
- Suggested actions for each email
- Configurable number of emails to fetch
- Secure OAuth2 authentication

## Installation

### 1. Install Python Dependencies

```bash
pip install google-auth google-auth-oauthlib google-auth-httplib2 google-api-python-client
```

### 2. Set Up Gmail API Credentials

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project (or select an existing one)
3. Enable the Gmail API:
   - Navigate to "APIs & Services" > "Library"
   - Search for "Gmail API"
   - Click "Enable"
4. Create OAuth2 credentials:
   - Go to "APIs & Services" > "Credentials"
   - Click "Create Credentials" > "OAuth client ID"
   - Choose "Desktop app" as application type
   - Download the credentials JSON file
5. Save the credentials file to a secure location (e.g., `~/.config/gmail/credentials.json`)

### 3. Set Environment Variable

Add this to your shell configuration (`~/.zshrc`, `~/.bashrc`, etc.):

```bash
export GMAIL_CREDENTIALS_PATH="$HOME/.config/gmail/credentials.json"
```

Reload your shell:
```bash
source ~/.zshrc  # or ~/.bashrc
```

### 4. Install the Skill

**Option A: Install to OpenClaw local skills**
```bash
cp -r email-summary ~/.openclaw/skills/
```

**Option B: Install to workspace**
```bash
# In your OpenClaw workspace directory
cp -r email-summary ./skills/
```

## First-Time Setup

The first time you run the skill, you'll need to authorize access:

1. A browser window will open automatically
2. Sign in to your Google account
3. Grant permissions to access Gmail (read-only)
4. The authorization token will be saved for future use

## Usage

In OpenClaw, use the `/email-summary` command:

### Fetch last 10 unread emails (default)
```
/email-summary
```

### Fetch specific number of emails
```
/email-summary --count 20
```

### Fetch all unread emails
```
/email-summary --all
```

## Output Format

The skill provides structured summaries:

```
📧 Email Summary (10 unread messages)

1. From: john@example.com
   Subject: Q1 Budget Review Meeting
   Summary: John is requesting your attendance at the quarterly budget
   review scheduled for next Tuesday at 2 PM. He's asking for department
   expense reports to be submitted beforehand.
   Action: ✅ Reply to confirm attendance and submit expense report

2. From: newsletter@techcompany.com
   Subject: Weekly Tech Digest
   Summary: Latest updates on AI developments, new framework releases,
   and upcoming tech conferences.
   Action: 📚 Archive (informational newsletter)
...
```

## Security & Privacy

- Your credentials are stored locally on your machine
- The skill uses read-only Gmail API access
- No emails are sent to external servers (except OpenClaw's AI for summarization)
- OAuth tokens are saved in `token.json` next to your credentials file

## Troubleshooting

### "GMAIL_CREDENTIALS_PATH not set"
Make sure you've exported the environment variable and restarted OpenClaw.

### "Credentials file not found"
Verify the path in `GMAIL_CREDENTIALS_PATH` is correct and the file exists.

### "Required packages not installed"
Run the pip install command from Installation step 1.

### Authentication browser doesn't open
The script will print a URL - copy and paste it into your browser manually.

## Publishing to ClawHub

To share this skill on ClawHub:

1. Create a GitHub repository for your skill
2. Ensure all files are included (SKILL.md, scripts/, README.md)
3. Update the `homepage` field in SKILL.md with your repo URL
4. Visit [ClawHub](https://clawhub.com) and follow their publishing guidelines
5. Submit your skill for review

## License

MIT License - feel free to modify and share!

## Contributing

Contributions welcome! Please submit issues and pull requests on GitHub.

### examples/sample_output.md

# Sample Email Summary Output

This is an example of what the email summary skill produces:

---

📧 **Email Summary Report**
*Generated: 2026-02-02 14:30:00*
*Unread emails: 5*

---

### 1. 📩 Important: Team Meeting Tomorrow

**From:** Sarah Johnson <sarah.j@company.com>
**Date:** Feb 2, 2026 9:15 AM

**Summary:**
Sarah is reminding the team about tomorrow's quarterly planning meeting at 10 AM in Conference Room B. She's requesting everyone to review the Q1 performance metrics document beforehand and come prepared with their team's goals for Q2.

**Key Points:**
- Meeting time: Tomorrow, 10 AM
- Location: Conference Room B
- Preparation: Review Q1 metrics document
- Agenda: Q2 planning

**Suggested Action:** ✅ **Reply to confirm attendance** and block calendar

---

### 2. 📧 Your package has been delivered

**From:** Shipping Notifications <noreply@logistics.com>
**Date:** Feb 2, 2026 8:42 AM

**Summary:**
Package #TRK-8834729 has been successfully delivered to your address at 8:35 AM. The package was left at the front door. Photo confirmation is available in your account.

**Key Points:**
- Delivery status: Completed
- Time: 8:35 AM
- Location: Front door

**Suggested Action:** 📦 **Archive** (informational only)

---

### 3. 🎯 Action Required: Approve expense report

**From:** Finance Team <finance@company.com>
**Date:** Feb 1, 2026 4:20 PM

**Summary:**
Your approval is needed for Alex Chen's expense report ($1,247.50) from the recent client conference. The report includes hotel, meals, and transportation costs. Approval deadline is end of day Friday.

**Key Points:**
- Amount: $1,247.50
- Requester: Alex Chen
- Purpose: Client conference expenses
- Deadline: Friday EOD

**Suggested Action:** ⚡ **URGENT - Review and approve** by Friday

---

### 4. 📰 Weekly Newsletter: AI Developments

**From:** TechInsights Weekly <newsletter@techinsights.com>
**Date:** Feb 1, 2026 6:00 AM

**Summary:**
This week's newsletter covers major AI announcements including OpenAI's latest model release, new AI regulations in the EU, and a roundup of interesting research papers on multimodal learning.

**Key Points:**
- OpenAI model release
- EU AI regulations update
- Research paper highlights

**Suggested Action:** 📚 **Read later** or archive

---

### 5. 🔔 Reminder: Password expiring soon

**From:** IT Security <security@company.com>
**Date:** Jan 31, 2026 3:15 PM

**Summary:**
Your company account password will expire in 7 days. You're required to change it through the self-service portal. Instructions and link provided in the email.

**Key Points:**
- Expiration: 7 days
- Action: Change password via portal
- Link: Included in email

**Suggested Action:** 🔐 **Take action soon** - change password this week

---

**Summary Statistics:**
- Total unread: 5 emails
- Urgent actions: 1
- Responses needed: 1
- Informational: 2
- Action required: 1


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bbdyno",
  "slug": "email-summary",
  "displayName": "Daily Email Summary",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769997163800,
    "commit": "https://github.com/clawdbot/skills/commit/b02b162fdcd7296008f4d02b3cb5c43cfbc4610e"
  },
  "history": []
}
```

### requirements.txt

```text
google-auth>=2.25.0
google-auth-oauthlib>=1.2.0
google-auth-httplib2>=0.2.0
google-api-python-client>=2.110.0
```

### scripts/fetch_emails.py

```python
#!/usr/bin/env python3
"""
Fetch emails from Gmail using the Gmail API.
Outputs JSON format for easy parsing by the OpenClaw agent.
"""

import os
import sys
import json
import argparse
import base64
from pathlib import Path

try:
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError
except ImportError:
    print(json.dumps({
        "error": "Required packages not installed",
        "message": "Please install: pip install google-auth google-auth-oauthlib google-auth-httplib2 google-api-python-client"
    }))
    sys.exit(1)

# Gmail API scopes
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']


def get_credentials():
    """Authenticate and return Gmail API credentials."""
    creds = None
    credentials_path = os.getenv('GMAIL_CREDENTIALS_PATH')

    if not credentials_path:
        return None, "Environment variable GMAIL_CREDENTIALS_PATH not set"

    credentials_path = Path(credentials_path).expanduser()
    token_path = credentials_path.parent / 'token.json'

    # Token file stores user's access and refresh tokens
    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)

    # If there are no valid credentials, let the user log in
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not credentials_path.exists():
                return None, f"Credentials file not found at {credentials_path}"

            flow = InstalledAppFlow.from_client_secrets_file(
                str(credentials_path), SCOPES)
            creds = flow.run_local_server(port=0)

        # Save the credentials for the next run
        with open(token_path, 'w') as token:
            token.write(creds.to_json())

    return creds, None


def decode_email_body(payload):
    """Extract and decode email body from message payload."""
    body = ""

    if 'parts' in payload:
        for part in payload['parts']:
            if part['mimeType'] == 'text/plain':
                if 'data' in part['body']:
                    body = base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')
                    break
            elif part['mimeType'] == 'text/html' and not body:
                if 'data' in part['body']:
                    body = base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')
    else:
        if 'body' in payload and 'data' in payload['body']:
            body = base64.urlsafe_b64decode(payload['body']['data']).decode('utf-8')

    return body


def get_header_value(headers, name):
    """Get header value by name."""
    for header in headers:
        if header['name'].lower() == name.lower():
            return header['value']
    return ''


def fetch_emails(count=10, fetch_all=False):
    """Fetch emails from Gmail."""
    creds, error = get_credentials()
    if error:
        return {"error": error}

    try:
        service = build('gmail', 'v1', credentials=creds)

        # Fetch unread messages
        query = 'is:unread'
        if fetch_all:
            results = service.users().messages().list(
                userId='me', q=query).execute()
        else:
            results = service.users().messages().list(
                userId='me', q=query, maxResults=count).execute()

        messages = results.get('messages', [])

        if not messages:
            return {"emails": [], "message": "No unread emails found"}

        emails = []
        for msg in messages:
            # Get full message details
            message = service.users().messages().get(
                userId='me', id=msg['id'], format='full').execute()

            headers = message['payload']['headers']
            subject = get_header_value(headers, 'Subject')
            sender = get_header_value(headers, 'From')
            date = get_header_value(headers, 'Date')

            body = decode_email_body(message['payload'])

            # Truncate body to reasonable length (first 1000 chars)
            if len(body) > 1000:
                body = body[:1000] + "..."

            emails.append({
                "id": msg['id'],
                "subject": subject,
                "from": sender,
                "date": date,
                "body": body,
                "snippet": message.get('snippet', '')
            })

        return {"emails": emails, "count": len(emails)}

    except HttpError as error:
        return {"error": f"Gmail API error: {error}"}
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}


def main():
    parser = argparse.ArgumentParser(description='Fetch emails from Gmail')
    parser.add_argument('--count', type=int, default=10,
                        help='Number of emails to fetch (default: 10)')
    parser.add_argument('--all', action='store_true',
                        help='Fetch all unread emails')

    args = parser.parse_args()

    result = fetch_emails(count=args.count, fetch_all=args.all)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
```

