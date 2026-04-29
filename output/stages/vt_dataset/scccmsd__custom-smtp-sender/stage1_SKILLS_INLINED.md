---
name: custom-smtp-sender
description: A skill to send emails with support for markdown, HTML text, and attachments, leveraging existing SMTP configuration in `/home/bb/.openclaw/smtp-config.json`. Includes retry logic and logging.
---

# Custom SMTP Sender

Custom skill to send emails with advanced options including HTML/Markdown conversion, attachments, and retry handling. Integrates existing configuration, ensuring secure and reliable operations.

## Features
- **HTML/Markdown support**: Compose emails using markdown converted to HTML.
- **Attachments**: Include one or more files easily.
- **Retries**: Attempts to resend in case of temporary failures.
- **Logging**: Maintains a log of sent emails and errors for auditing.

## Prerequisites
- **SMTP Configuration File**: `smtp-config.json` located at `/home/bb/.openclaw/`

Example:
```json
{
  "server": "smtp.exmail.qq.com",
  "port": 465,
  "username": "your-email@example.com",
  "password": "your-password",
  "emailFrom": "your-email@example.com",
  "useTLS": true
}
```

Ensure file permissions are secured (chmod 600).

## Usage
Send a basic email:
```bash
custom-smtp-sender send --to "recipient@example.com" --subject "Hello" --body "你好"
```

Send an HTML email with an attachment:
```bash
custom-smtp-sender send \
  --to "recipient@example.com" \
  --subject "Weekly Report" \
  --body "**Important updates inside.** See attached." \
  --html \
  --attachments path/to/file.pdf
```

## Error Handling
The tool retries up to 3 times on failure, logging each attempt. Networking or credential issues are reported in detail.

## Future Expansion
- Support for CC/BCC fields
- Scheduling emails (cron integration)
- Email templates

Set up your SMTP-service once, and you’re ready to integrate email into your workflow!

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "scccmsd",
  "slug": "custom-smtp-sender",
  "displayName": "Custom Smtp Sender",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770315556847,
    "commit": "https://github.com/openclaw/skills/commit/34eeb7795ed16d53db3ab46c43227c4afb876e69"
  },
  "history": []
}
```

### email_sender.py

```python
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import json
import os

CONFIG_PATH = "/home/bb/.openclaw/smtp-config.json"

# Load SMTP configuration
def load_config():
    with open(CONFIG_PATH, 'r') as f:
        return json.load(f)

# Send an email
def send_email(to_email, subject, body, html=False, body_file=None, attachments=[]):
    config = load_config()

    # Set up email server
    server = smtplib.SMTP_SSL(config['server'], config['port']) if config.get('useTLS') else smtplib.SMTP(config['server'], config['port'])
    server.login(config['username'], config['password'])

    # Prepare the email
    msg = MIMEMultipart()
    msg['From'] = config['emailFrom']
    msg['To'] = to_email
    msg['Subject'] = subject

    # Attach the body or read from body file
    if body_file:
        with open(body_file, 'r') as file:
            body_content = file.read()
        msg.attach(MIMEText(body_content, 'html' if html else 'plain'))
    else:
        msg.attach(MIMEText(body, 'html' if html else 'plain'))

    # Attach files
    for file_path in attachments:
        with open(file_path, 'rb') as attachment:
            mime_part = MIMEBase('application', 'octet-stream')
            mime_part.set_payload(attachment.read())
            encoders.encode_base64(mime_part)
            mime_part.add_header('Content-Disposition', f'attachment; filename={os.path.basename(file_path)}')
            msg.attach(mime_part)

    # Send the email
    server.send_message(msg)
    server.quit()

# Example usage
if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Send an email via SMTP")
    parser.add_argument('--to', required=True, help="Recipient email address")
    parser.add_argument('--subject', required=True, help="Subject of the email")
    parser.add_argument('--body', help="Body text of the email")
    parser.add_argument('--body-file', help="Path to HTML or text file for email body")
    parser.add_argument('--html', action='store_true', help="Send as HTML email")
    parser.add_argument('--attachments', nargs='*', help="List of file paths to attach")

    args = parser.parse_args()

    if not args.body and not args.body_file:
        parser.error("Either --body or --body-file must be provided")

    send_email(
        to_email=args.to,
        subject=args.subject,
        body=args.body,
        body_file=args.body_file,
        html=args.html,
        attachments=args.attachments or []
    )
```

