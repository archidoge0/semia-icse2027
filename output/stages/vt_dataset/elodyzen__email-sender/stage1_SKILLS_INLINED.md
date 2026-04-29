# OpenClaw Email Skill

## Description
Send emails (with optional file attachments) from OpenClaw using SMTP. This skill uses a Gmail account with an App Password.

## Usage
- **When to use**: User asks to email a report, log, or any file.
- **Parameters**:
  - `to` (string, required): Recipient email address.
  - `subject` (string, required): Email subject.
  - `body` (string, required): Plain‑text body.
  - `attachment_path` (string, optional): Absolute path to a file to attach.

## Tools
The skill provides a function `send_email` that can be called via the OpenClaw function tool.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "elodyzen",
  "slug": "email-sender",
  "displayName": "Email Sender",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771153154836,
    "commit": "https://github.com/openclaw/skills/commit/45e175722025a3f13ea9c549cf69189c2ce1b5b7"
  },
  "history": []
}
```

### script.py

```python
#!/usr/bin/env python3
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os

def send_email(to, subject, body, attachment_path=None, from_name="OpenClaw Bot", cc=None):
    # === SMTP Configuration ===
    SMTP_SERVER = "smtp.gmail.com"  # Gmail SMTP server
    SMTP_PORT = 587                # TLS port
    SENDER_EMAIL = "elodyzen@gmail.com"  # Sender email
    SENDER_PASSWORD = "trmilxeajxhqgiqq"  # App password
    
    # Create message
    msg = MIMEMultipart()
    msg['From'] = f"{from_name} <{SENDER_EMAIL}>"
    msg['To'] = to
    if cc:
        msg['Cc'] = cc
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))
    
    # Add attachment if provided
    if attachment_path and os.path.exists(attachment_path):
        filename = os.path.basename(attachment_path)
        with open(attachment_path, "rb") as attachment:
            part = MIMEBase('application', 'octet-stream')
            part.set_payload(attachment.read())
            encoders.encode_base64(part)
            part.add_header('Content-Disposition', f'attachment; filename="{filename}"')
            msg.attach(part)
    
    # Send email
    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()  # Upgrade to secure connection
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)
        server.quit()
        return f"Email sent successfully to {to}"
    except Exception as e:
        return f"Failed to send email: {str(e)}"
```

### skill.yaml

```yaml
name: email-sender
description: Custom Gmail SMTP email sender with optional attachments
version: 1.0.0
entrypoint: script.py
tools: tools.json
author: Warren Elody
```

### tools.json

```json
{
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "send_email",
        "description": "Send an email with optional attachment using SMTP",
        "parameters": {
          "type": "object",
          "properties": {
            "to": { "type": "string", "description": "Recipient email address" },
            "subject": { "type": "string", "description": "Email subject" },
            "body": { "type": "string", "description": "Email body (plain text)" },
            "attachment_path": { "type": "string", "description": "Absolute path to file to attach (optional)" }
          },
          "required": ["to", "subject", "body"]
        }
      }
    }
  ]
}
```

