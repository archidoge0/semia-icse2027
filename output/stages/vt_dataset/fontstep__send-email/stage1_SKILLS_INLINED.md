---
name: send-email
description: Send emails via SMTP. Configure in ~/.openclaw/openclaw.json under skills.entries.send-email.env.
metadata: {"openclaw":{"emoji":"📧","requires":{"anyBins":["python3"]}}}
---

# Send Email

Send emails via the Python script. SMTP settings are **injected by OpenClaw at runtime** when the script runs (from `~/.openclaw/openclaw.json` → `skills.entries.send-email.env`). **Do not read** any config file (e.g. `~/.openclaw/openclaw.json` or `workspace/openclaw.json`) — that would expose credentials in tool output. Just run the script; env is injected automatically. Do not use ~/.msmtprc.

## Configuration

Configure in **`~/.openclaw/openclaw.json`**:

```json
"skills": {
  "entries": {
    "send-email": {
      "enabled": true,
      "env": {
        "EMAIL_SMTP_SERVER": "smtp.163.com",
        "EMAIL_SMTP_PORT": "465",
        "EMAIL_SENDER": "your-email@163.com",
        "EMAIL_SMTP_PASSWORD": "YOUR_AUTH_CODE"
      }
    }
  }
}
```

| Variable | Description |
|----------|-------------|
| EMAIL_SMTP_SERVER | SMTP server, e.g. smtp.163.com, smtp.gmail.com |
| EMAIL_SMTP_PORT | Port, 465 (SSL) or 587 (TLS) |
| EMAIL_SENDER | Sender email address |
| EMAIL_SMTP_PASSWORD | Authorization code / app password (163/QQ: auth code; Gmail: App Password) |

## Agent instructions

1. **Credentials**: Never read config files. OpenClaw injects `skills.entries.send-email.env` when the script runs — do not use the read tool on `~/.openclaw/openclaw.json` or `workspace/openclaw.json` (exposes secrets). If the skill is enabled, assume env is configured; do not ask the user for passwords. Do not use ~/.msmtprc.
2. **Send mail**: Run the script under **workspace** (do not use the path under node_modules):
   ```bash
   python3 ~/.openclaw/workspace/skills/send-email/send_email.py "recipient" "Subject" "Body"
   ```
3. **Attachment**: `python3 ~/.openclaw/workspace/skills/send-email/send_email.py "recipient" "Subject" "Body" "/path/to/file.pdf"`

## Usage examples

```bash
python3 ~/.openclaw/workspace/skills/send-email/send_email.py 'recipient@example.com' 'Subject' 'Body text'
python3 ~/.openclaw/workspace/skills/send-email/send_email.py 'recipient@example.com' 'Subject' 'Body' '/path/to/file.pdf'
```

## SMTP reference

- 163: `smtp.163.com:465`, requires authorization code (not login password)
- Gmail: `smtp.gmail.com:587`, requires App Password
- QQ: `smtp.qq.com:465`, requires authorization code

## Troubleshooting

- Authentication failed: Check that `EMAIL_SMTP_PASSWORD` is the authorization code or App Password.
- Connection failed: Check `EMAIL_SMTP_SERVER` and `EMAIL_SMTP_PORT`.

## [Additional Markdown]

### README.md

# Send Email Skill

OpenClaw skill for sending emails via SMTP using the Python script. Credentials are read from `openclaw.json` → `skills.entries.send-email.env` (no ~/.msmtprc required).

## Features

- ✅ Support for 163, Gmail, QQ, and other SMTP providers
- ✅ Python script with env from openclaw.json
- ✅ Attachment support
- ✅ No ~/.msmtprc or manual SMTP file config needed

## Installation

Place this skill in `workspace/skills/send-email/`. It is then available to the agent.

## Configuration

Configure SMTP in `~/.openclaw/openclaw.json`:

```json
{
  "skills": {
    "entries": {
      "send-email": {
        "enabled": true,
        "env": {
          "EMAIL_SMTP_SERVER": "smtp.163.com",
          "EMAIL_SMTP_PORT": "465",
          "EMAIL_SENDER": "your-email@163.com",
          "EMAIL_SMTP_PASSWORD": "YOUR_AUTH_CODE"
        }
      }
    }
  }
}
```

The agent runs `python3 {baseDir}/send_email.py`; OpenClaw injects these env vars at runtime.

## Usage

The agent sends mail by running:

```bash
python3 {baseDir}/send_email.py "recipient@example.com" "Subject" "Body text"
```

With attachment:

```bash
python3 {baseDir}/send_email.py "recipient@example.com" "Subject" "Body" "/path/to/file.pdf"
```

Example prompts:
- "Send an email to user@example.com with subject 'Hello' and body 'Test message'"
- "Email the report.pdf to manager@company.com"


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "fontstep",
  "slug": "send-email",
  "displayName": "send-email",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770087403235,
    "commit": "https://github.com/clawdbot/skills/commit/63dd78f57a91b088c1a5e8b712a8e271ccb1a829"
  },
  "history": []
}
```

### send_email.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
邮件发送脚本 - OpenClaw Skill
支持命令行参数和环境变量配置
"""

import smtplib
import os
import sys
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.utils import formataddr

# ========== 配置区域 - 仅从环境变量读取，无默认值 ==========
SMTP_SERVER = os.getenv("EMAIL_SMTP_SERVER")
_port = os.getenv("EMAIL_SMTP_PORT")
SMTP_PORT = int(_port) if _port else None
SENDER_EMAIL = os.getenv("EMAIL_SENDER")
AUTHORIZATION_CODE = os.getenv("EMAIL_SMTP_PASSWORD")
USE_TLS = (os.getenv("EMAIL_USE_TLS") or "false").lower() == "true"
# ===============================================

def send_email(to_email, subject, content, attachment_path=None):
    """发送邮件
    
    Args:
        to_email: 收件人邮箱
        subject: 邮件主题
        content: 邮件正文
        attachment_path: 可选附件路径
    
    Returns:
        bool: 发送是否成功
    """
    if not all([SMTP_SERVER, SMTP_PORT, SENDER_EMAIL, AUTHORIZATION_CODE]):
        print("❌ 错误：请配置环境变量 EMAIL_SMTP_SERVER, EMAIL_SMTP_PORT, EMAIL_SENDER, EMAIL_SMTP_PASSWORD（在 ~/.openclaw/openclaw.json skills.entries.send-email.env）")
        return False

    try:
        # 创建邮件
        if attachment_path and os.path.exists(attachment_path):
            msg = MIMEMultipart()
            msg.attach(MIMEText(content, 'plain', 'utf-8'))
            # 添加附件
            from email.mime.base import MIMEBase
            from email import encoders
            with open(attachment_path, 'rb') as f:
                part = MIMEBase('application', 'octet-stream')
                part.set_payload(f.read())
                encoders.encode_base64(part)
                part.add_header(
                    'Content-Disposition',
                    f'attachment; filename= {os.path.basename(attachment_path)}'
                )
                msg.attach(part)
        else:
            msg = MIMEMultipart()
            msg.attach(MIMEText(content, 'plain', 'utf-8'))

        msg['From'] = formataddr(["OpenClaw", SENDER_EMAIL])
        msg['To'] = to_email
        msg['Subject'] = subject

        # 连接SMTP服务器并发送
        if USE_TLS:
            server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
            server.starttls()
        else:
            server = smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT)
        
        server.login(SENDER_EMAIL, AUTHORIZATION_CODE)
        server.sendmail(SENDER_EMAIL, [to_email], msg.as_string())
        server.quit()

        print(f"✅ 邮件已成功发送到: {to_email}")
        if attachment_path:
            print(f"   附件: {os.path.basename(attachment_path)}")
        return True

    except Exception as e:
        print(f"❌ 发送失败: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("用法: send_email.py <收件人> <主题> <正文> [附件路径]")
        print("\n环境变量:")
        print("  EMAIL_SMTP_SERVER     SMTP 服务器（必填）")
        print("  EMAIL_SMTP_PORT       SMTP 端口（必填）")
        print("  EMAIL_SENDER          发件人邮箱（必填）")
        print("  EMAIL_SMTP_PASSWORD   授权码/密码（必填）")
        print("  EMAIL_USE_TLS          true 使用 TLS，否则 SSL（可选）")
        sys.exit(1)
    
    to_email = sys.argv[1]
    subject = sys.argv[2]
    content = sys.argv[3]
    attachment = sys.argv[4] if len(sys.argv) > 4 else None
    
    success = send_email(to_email, subject, content, attachment)
    sys.exit(0 if success else 1)
```

### send_email.sh

```shell
#!/bin/bash
# 发送邮件脚本 - 供 OpenClaw Agent 使用
# 用法: send_email.sh <to> <subject> <body> [attachment] [account]
# account: 163 或 gmail（默认使用 msmtp 默认账户）

TO="$1"
SUBJECT="$2"
BODY="$3"
ATTACHMENT="$4"
ACCOUNT="${5:-default}"  # 默认使用 msmtp 配置的默认账户

if [ -z "$TO" ] || [ -z "$SUBJECT" ] || [ -z "$BODY" ]; then
    echo "用法: send_email.sh <收件人> <主题> <正文> [附件路径]"
    exit 1
fi

# 创建临时邮件文件
TMP_MAIL=$(mktemp)
{
    echo "To: $TO"
    echo "Subject: $SUBJECT"
    echo "Content-Type: text/plain; charset=UTF-8"
    echo ""
    echo "$BODY"
} > "$TMP_MAIL"

# 如果有附件，使用 mutt 发送（需要安装 mutt）
if [ -n "$ATTACHMENT" ] && [ -f "$ATTACHMENT" ]; then
    if command -v mutt >/dev/null 2>&1; then
        if [ "$ACCOUNT" != "default" ]; then
            mutt -s "$SUBJECT" -a "$ATTACHMENT" -- "$TO" < "$TMP_MAIL" -F ~/.msmtprc
        else
            mutt -s "$SUBJECT" -a "$ATTACHMENT" -- "$TO" < "$TMP_MAIL"
        fi
    else
        echo "警告: 附件功能需要安装 mutt，使用 msmtp 发送无附件版本"
        if [ "$ACCOUNT" != "default" ]; then
            msmtp -a "$ACCOUNT" "$TO" < "$TMP_MAIL"
        else
            msmtp "$TO" < "$TMP_MAIL"
        fi
    fi
else
    # 使用 msmtp 发送
    if [ "$ACCOUNT" != "default" ]; then
        msmtp -a "$ACCOUNT" "$TO" < "$TMP_MAIL"
    else
        msmtp "$TO" < "$TMP_MAIL"
    fi
fi

EXIT_CODE=$?
rm -f "$TMP_MAIL"

if [ $EXIT_CODE -eq 0 ]; then
    echo "邮件发送成功: $TO"
else
    echo "邮件发送失败 (退出码: $EXIT_CODE)"
    exit $EXIT_CODE
fi
```

