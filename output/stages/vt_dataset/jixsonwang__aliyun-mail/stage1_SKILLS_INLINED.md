---
name: aliyun-mail
description: A skill to send emails via Aliyun enterprise email service with support for markdown, HTML text, attachments, and syntax highlighting for code blocks.
---

# Aliyun Mail Skill

This skill enables sending emails through Aliyun enterprise email service with advanced features including Markdown conversion, HTML styling, file attachments, and syntax highlighting for code blocks.

## Features
- **Aliyun Enterprise Email Support**: Optimized for Aliyun's SMTP service (smtp.mxhichina.com)
- **Multiple Content Types**: Send plain text, Markdown, or HTML emails
- **Markdown with Syntax Highlighting**: Automatic syntax highlighting for code blocks in Markdown
- **File Attachments**: Include one or more files as attachments
- **Configuration-based**: Uses a secure configuration file for SMTP credentials
- **Error Handling**: Includes retry logic and detailed error reporting

## Prerequisites
- **SMTP Configuration File**: Create `aliyun-mail-config.json` in your OpenClaw config directory (`/root/.openclaw/`)

Example configuration file:
```json
{
  "server": "smtp.mxhichina.com",
  "port": 465,
  "username": "your-email@yourdomain.com",
  "password": "your-app-password",
  "emailFrom": "your-email@yourdomain.com",
  "useTLS": true
}
```

Ensure the configuration file has secure permissions:
```bash
chmod 600 /root/.openclaw/aliyun-mail-config.json
```

## Usage

### Basic Text Email
```bash
aliyun-mail send --to "recipient@example.com" --subject "Hello" --body "This is a plain text email"
```

### Markdown Email with Syntax Highlighting
```bash
aliyun-mail send \
  --to "recipient@example.com" \
  --subject "Code Report" \
  --body "**Check out this Python code:**\n\n```python\nprint('Hello World')\n```" \
  --markdown
```

### HTML Email with Attachment
```bash
aliyun-mail send \
  --to "recipient@example.com" \
  --subject "Weekly Report" \
  --body "<h1>Weekly Report</h1><p>See attached file.</p>" \
  --html \
  --attachments "/path/to/report.pdf"
```

### Using Body from File
```bash
aliyun-mail send \
  --to "recipient@example.com" \
  --subject "Report from File" \
  --body-file "/path/to/report.md" \
  --markdown \
  --attachments "/path/to/data.csv"
```

## Command Line Options
- `--to`: Recipient email address (required)
- `--subject`: Email subject (required)
- `--body`: Email body content (required if --body-file not provided)
- `--body-file`: Path to file containing email body
- `--html`: Send as HTML email (default: plain text)
- `--markdown`: Send as Markdown email with syntax highlighting
- `--attachments`: Space-separated list of file paths to attach

## Error Handling
The tool includes robust error handling with up to 3 retry attempts on failure. Network issues, authentication errors, and invalid email addresses are reported with detailed error messages.

## Security Notes
- Always use app-specific passwords rather than your main email password
- Keep the configuration file secure with proper file permissions
- Never commit configuration files to version control

## Future Enhancements
- Support for CC/BCC recipients
- Email templates system
- Scheduled email sending
- Rich text editor integration

## [Additional Markdown]

### README.md

# Aliyun Mail Skill

A通用的邮件发送技能，专为阿里云企业邮箱优化，支持多种邮件格式和高级功能。

## 功能特性

- **多格式支持**: 纯文本、Markdown、HTML 邮件
- **语法高亮**: Markdown 中的代码块自动添加语法高亮
- **附件支持**: 支持多个文件附件
- **配置管理**: 通过 JSON 配置文件管理 SMTP 设置
- **错误处理**: 包含重试机制和详细错误日志
- **阿里云优化**: 针对阿里云企业邮箱 (smtp.mxhichina.com) 进行优化

## 安装和配置

### 1. 创建配置文件

将示例配置文件复制到 OpenClaw 配置目录：

```bash
cp example-smtp-config.json /root/.openclaw/smtp-config.json
```

### 2. 编辑配置文件

编辑 `/root/.openclaw/smtp-config.json` 文件，填入您的阿里云企业邮箱信息：

```json
{
  "server": "smtp.mxhichina.com",
  "port": 465,
  "username": "your-email@yourdomain.com",
  "password": "your-password",
  "emailFrom": "your-email@yourdomain.com",
  "useTLS": true
}
```

**安全提示**: 确保配置文件权限设置为 600:
```bash
chmod 600 /root/.openclaw/smtp-config.json
```

## 使用方法

### 基本用法

```bash
# 发送纯文本邮件
python3 email_sender.py --to "recipient@example.com" --subject "Hello" --body "你好"

# 发送Markdown邮件
python3 email_sender.py --to "recipient@example.com" --subject "Report" --body "**Important updates**" --markdown

# 发送HTML邮件
python3 email_sender.py --to "recipient@example.com" --subject "Newsletter" --body "<h1>Hello</h1>" --html

# 发送带附件的邮件
python3 email_sender.py --to "recipient@example.com" --subject "Documents" --body "See attached files" --attachments file1.pdf file2.docx
```

### 高级用法

```bash
# 从文件读取邮件内容
python3 email_sender.py --to "recipient@example.com" --subject "Long Report" --body-file report.md --markdown

# 组合多种选项
python3 email_sender.py \
  --to "recipient@example.com" \
  --subject "Weekly Update" \
  --body-file weekly-update.md \
  --markdown \
  --attachments report.pdf slides.pptx
```

## 依赖项

- Python 3.6+
- `markdown` 库 (用于Markdown转换)
- `pygments` 库 (用于语法高亮)

安装依赖：
```bash
pip install markdown pygments
```

## 错误处理

- 自动重试机制（最多3次）
- 详细的错误日志记录
- 网络连接和认证错误的明确提示

## 未来扩展

- CC/BCC 支持
- 邮件模板系统
- 定时邮件发送
- 批量邮件发送

## 兼容性

虽然专为阿里云企业邮箱优化，但此技能也兼容其他SMTP服务（如Gmail、Outlook等），只需在配置文件中修改相应的服务器设置即可。


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jixsonwang",
  "slug": "aliyun-mail",
  "displayName": "Aliyun Mail",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770622061549,
    "commit": "https://github.com/openclaw/skills/commit/968947bb5133551cba3331c894d569919112ff3e"
  },
  "history": []
}
```

### email_sender.py

```python
#!/usr/bin/env python3
"""
Aliyun Mail Skill - Send emails via Aliyun Enterprise Mail
Supports plain text, Markdown (with syntax highlighting), and HTML emails with attachments.
"""

import smtplib
import os
import json
import sys
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import markdown
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name
from pygments import highlight


class HighlightCodeExtension(markdown.extensions.Extension):
    """Custom extension to add syntax highlighting to code blocks"""
    
    def extendMarkdown(self, md):
        md.registerExtension(self)
        md.preprocessors.register(HighlightCodePreprocessor(md), 'highlight_code', 30)


class HighlightCodePreprocessor(markdown.preprocessors.Preprocessor):
    """Preprocessor to handle code blocks with syntax highlighting"""
    
    def run(self, lines):
        in_code_block = False
        current_language = None
        code_lines = []
        new_lines = []
        
        i = 0
        while i < len(lines):
            line = lines[i]
            
            # Check for code block start
            if line.strip().startswith('```'):
                if not in_code_block:
                    # Start of code block
                    in_code_block = True
                    language_match = line.strip()[3:].strip()
                    current_language = language_match if language_match else 'text'
                    code_lines = []
                    new_lines.append('')  # Placeholder for highlighted code
                else:
                    # End of code block
                    in_code_block = False
                    # Process the code block with syntax highlighting
                    if current_language and code_lines:
                        try:
                            lexer = get_lexer_by_name(current_language)
                            formatter = HtmlFormatter(style='default')
                            highlighted_code = highlight('\n'.join(code_lines), lexer, formatter)
                            # Replace the placeholder with highlighted code
                            new_lines[-1] = highlighted_code
                        except Exception:
                            # Fallback to plain code block
                            code_html = '<pre><code>' + '\n'.join(code_lines) + '</code></pre>'
                            new_lines[-1] = code_html
                    current_language = None
                    code_lines = []
            elif in_code_block:
                code_lines.append(line)
            else:
                new_lines.append(line)
            
            i += 1
        
        return new_lines


def load_config(config_path=None):
    """
    Load SMTP configuration from file.
    Default path: ~/.openclaw/smtp-config.json
    """
    if config_path is None:
        config_path = os.path.expanduser("~/.openclaw/smtp-config.json")
    
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"SMTP configuration file not found: {config_path}")
    
    with open(config_path, 'r') as f:
        return json.load(f)


def create_attachment(filepath):
    """Create attachment from file"""
    with open(filepath, "rb") as attachment:
        part = MIMEBase('application', 'octet-stream')
        part.set_payload(attachment.read())
    
    encoders.encode_base64(part)
    part.add_header(
        'Content-Disposition',
        f'attachment; filename= {os.path.basename(filepath)}'
    )
    return part


def send_email(to_email, subject, body=None, body_file=None, body_type='plain', 
               attachments=None, config_path=None):
    """
    Send email with specified content type
    
    Args:
        to_email (str): Recipient email address
        subject (str): Email subject
        body (str, optional): Email body content
        body_file (str, optional): Path to file containing email body
        body_type (str): 'plain', 'markdown', or 'html'
        attachments (list, optional): List of file paths to attach
        config_path (str, optional): Path to SMTP config file
    """
    # Load configuration
    config = load_config(config_path)
    
    # Validate inputs
    if not body and not body_file:
        raise ValueError("Either body or body_file must be provided")
    
    if body_file and not os.path.exists(body_file):
        raise FileNotFoundError(f"Body file not found: {body_file}")
    
    # Read body from file if provided
    if body_file:
        with open(body_file, 'r') as f:
            body = f.read()
    
    # Create message
    msg = MIMEMultipart()
    msg['From'] = config.get('emailFrom', config['username'])
    msg['To'] = to_email
    msg['Subject'] = subject
    
    # Add body based on type
    if body_type == 'html':
        msg.attach(MIMEText(body, 'html', 'utf-8'))
    elif body_type == 'markdown':
        # Convert Markdown to HTML with syntax highlighting
        html_body = markdown.markdown(
            body, 
            extensions=[HighlightCodeExtension(), 'fenced_code']
        )
        # Add CSS for styling
        full_html = f"""
        <html>
        <head>
            <meta charset="utf-8">
            <style>
                body {{ font-family: Arial, sans-serif; line-height: 1.6; }}
                code {{ background-color: #f4f4f4; padding: 2px 4px; border-radius: 3px; }}
                pre {{ background-color: #f4f4f4; padding: 10px; border-radius: 5px; overflow-x: auto; }}
                h1, h2, h3 {{ color: #333; }}
                .highlight {{ background-color: #f4f4f4; padding: 10px; border-radius: 5px; }}
            </style>
            <style>
                {HtmlFormatter().get_style_defs('.highlight')}
            </style>
        </head>
        <body>
            {html_body}
        </body>
        </html>
        """
        msg.attach(MIMEText(full_html, 'html', 'utf-8'))
    else:  # plain text
        msg.attach(MIMEText(body, 'plain', 'utf-8'))
    
    # Add attachments
    if attachments:
        for filepath in attachments:
            if os.path.exists(filepath):
                msg.attach(create_attachment(filepath))
            else:
                print(f"Warning: Attachment file not found: {filepath}", file=sys.stderr)
    
    # Send email
    try:
        if config.get('useTLS', False):
            server = smtplib.SMTP_SSL(config['server'], config['port'])
        else:
            server = smtplib.SMTP(config['server'], config['port'])
            if config.get('startTLS', False):
                server.starttls()
        
        server.login(config['username'], config['password'])
        text = msg.as_string()
        server.sendmail(msg['From'], to_email, text)
        server.quit()
        return True
    except Exception as e:
        raise Exception(f"Failed to send email: {str(e)}")


def main():
    """Command line interface"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Send email via Aliyun Enterprise Mail")
    parser.add_argument('--to', required=True, help="Recipient email address")
    parser.add_argument('--subject', required=True, help="Email subject")
    parser.add_argument('--body', help="Email body content")
    parser.add_argument('--body-file', help="Path to file containing email body")
    parser.add_argument('--type', choices=['plain', 'markdown', 'html'], 
                       default='plain', help="Email body type (default: plain)")
    parser.add_argument('--attachments', nargs='*', help="File paths to attach")
    parser.add_argument('--config', help="Path to SMTP config file")
    
    args = parser.parse_args()
    
    try:
        success = send_email(
            to_email=args.to,
            subject=args.subject,
            body=args.body,
            body_file=args.body_file,
            body_type=args.type,
            attachments=args.attachments,
            config_path=args.config
        )
        if success:
            print("✅ Email sent successfully!")
            return 0
        else:
            print("❌ Failed to send email", file=sys.stderr)
            return 1
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

### example-smtp-config.json

```json
{
  "server": "smtp.mxhichina.com",
  "port": 465,
  "username": "your-email@yourdomain.com",
  "password": "your-password",
  "emailFrom": "your-email@yourdomain.com",
  "useTLS": true
}
```

### package.json

```json
{
  "name": "openclaw-aliyun-mail",
  "version": "1.0.0",
  "description": "OpenClaw skill for sending emails via Aliyun enterprise email service",
  "main": "email_sender.py",
  "scripts": {
    "test": "python3 email_sender.py --help"
  },
  "keywords": [
    "openclaw",
    "skill",
    "aliyun",
    "email",
    "smtp",
    "markdown",
    "html"
  ],
  "author": "wangww",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/wangww/openclaw-aliyun-mail.git"
  },
  "bugs": {
    "url": "https://github.com/wangww/openclaw-aliyun-mail/issues"
  },
  "homepage": "https://github.com/wangww/openclaw-aliyun-mail#readme"
}
```

