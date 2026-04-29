---
name: protonmail
description: Read, search, and scan ProtonMail via IMAP bridge (Proton Bridge or hydroxide). Includes daily digest for important emails.
metadata: {"clawdbot":{"emoji":"📧","requires":{"bins":["python3"]}}}
---

# ProtonMail Skill

Access ProtonMail via IMAP using either:
- **Proton Bridge** (official, recommended)
- **hydroxide** (third-party, headless)

## Setup

### Option 1: Proton Bridge (Docker)

```bash
# Pull and run
docker run -d --name=protonmail-bridge \
  -v protonmail:/root \
  -p 143:143 -p 1025:25 \
  --restart=unless-stopped \
  shenxn/protonmail-bridge

# Initial login (interactive)
docker run --rm -it -v protonmail:/root shenxn/protonmail-bridge init
# Then: login → enter credentials → info (shows bridge password) → exit
```

### Option 2: hydroxide (Headless)

```bash
# Install
git clone https://github.com/emersion/hydroxide.git
cd hydroxide && go build ./cmd/hydroxide

# Login
./hydroxide auth your@email.com

# Run as service
./hydroxide serve
```

## Configuration

Create config file at `~/.config/protonmail-bridge/config.env`:

```bash
PROTONMAIL_HOST=127.0.0.1
PROTONMAIL_PORT=143
PROTONMAIL_USER=your@email.com
PROTONMAIL_PASS=your-bridge-password
```

Or set environment variables directly.

## Usage

```bash
# List mailboxes
protonmail.py mailboxes

# Show recent inbox
protonmail.py inbox --limit 10

# Show unread emails
protonmail.py unread

# Search emails
protonmail.py search "keyword"

# Read specific email
protonmail.py read 123
```

## Daily Scan

The `daily-scan.py` script identifies important emails based on:
- Important senders (banks, government, schools)
- Urgent keywords (DE/EN/NL)

Configure important patterns in the script or via environment variables.

## Sieve Filters (ProtonMail)

Recommended Sieve filter for auto-sorting:

```sieve
require ["fileinto", "imap4flags"];

# Important emails - flag them
if anyof (
    address :contains "From" ["@bank", "@government"],
    header :contains "Subject" ["Urgent", "Dringend", "Belangrijk"]
) {
    addflag "\\Flagged";
}

# Newsletters - auto-read and move
if anyof (
    address :contains "From" "newsletter@",
    address :contains "From" "noreply@"
) {
    addflag "\\Seen";
    fileinto "Newsletter";
    stop;
}
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "durchblick-nl",
  "slug": "protonmail",
  "displayName": "ProtonMail",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1768890874197,
    "commit": "https://github.com/clawdbot/skills/commit/54452f4e95701c217bce7ee9f90410f12a9acd87"
  },
  "history": []
}
```

### daily-scan.py

```python
#!/usr/bin/env python3
"""Daily ProtonMail scan - identifies important emails.

Configuration via environment variables:
    PROTONMAIL_HOST  - IMAP host (default: 127.0.0.1)
    PROTONMAIL_PORT  - IMAP port (default: 143)
    PROTONMAIL_USER  - Email address
    PROTONMAIL_PASS  - Bridge password

Or config file at ~/.config/protonmail-bridge/config.env

Customize important patterns via:
    PROTONMAIL_IMPORTANT_SENDERS  - Comma-separated sender patterns
    PROTONMAIL_URGENT_KEYWORDS    - Comma-separated keywords
    PROTONMAIL_IGNORE_PATTERNS    - Comma-separated ignore patterns
"""

import imaplib
import os
from email.header import decode_header
from datetime import datetime, timedelta
from pathlib import Path
import re

# Load configuration
def get_config():
    """Load configuration from environment or config file."""
    config = {
        'host': '127.0.0.1',
        'port': 143,
        'user': None,
        'password': None,
    }
    
    config_file = Path.home() / ".config/protonmail-bridge/config.env"
    if config_file.exists():
        for line in config_file.read_text().splitlines():
            if '=' in line and not line.startswith('#'):
                key, value = line.split('=', 1)
                key = key.strip()
                value = value.strip().strip('"').strip("'")
                if key == 'PROTONMAIL_HOST':
                    config['host'] = value
                elif key == 'PROTONMAIL_PORT':
                    config['port'] = int(value)
                elif key == 'PROTONMAIL_USER':
                    config['user'] = value
                elif key == 'PROTONMAIL_PASS':
                    config['password'] = value
    
    config['host'] = os.environ.get('PROTONMAIL_HOST', config['host'])
    config['port'] = int(os.environ.get('PROTONMAIL_PORT', config['port']))
    config['user'] = os.environ.get('PROTONMAIL_USER', config['user'])
    config['password'] = os.environ.get('PROTONMAIL_PASS', config['password'])
    
    # Legacy hydroxide password file
    if not config['password']:
        legacy_file = Path.home() / ".config/hydroxide/bridge-password"
        if legacy_file.exists():
            config['password'] = legacy_file.read_text().strip()
    
    return config


CONFIG = get_config()

# Default important sender patterns (customize via PROTONMAIL_IMPORTANT_SENDERS)
DEFAULT_IMPORTANT_SENDERS = [
    # Banks & Finance (generic)
    "bank", "finance", "paypal", "stripe",
    # Government (generic)
    "gov", "government", "admin", "official",
    # Health
    "health", "insurance", "medical", "hospital",
    # School & Education
    "school", "university", "college", "education",
]

# Default urgent keywords (DE/EN/NL)
DEFAULT_URGENT_KEYWORDS = [
    # English
    "urgent", "important", "action required", "deadline", "reminder", 
    "expiring", "immediate", "critical", "asap",
    # German
    "dringend", "wichtig", "frist", "mahnung", "kündigung", 
    "handlungsbedarf", "sofort", "termin", "erinnerung",
    # Dutch
    "belangrijk", "actie vereist", "herinnering", "vervaldatum", 
    "betalingsherinnering", "aanmaning", "deadline",
]

# Default ignore patterns (newsletters, etc.)
DEFAULT_IGNORE_PATTERNS = [
    "newsletter", "noreply", "no-reply", "marketing", "promo",
    "unsubscribe", "notification", "digest", "updates@",
]

# Load custom patterns from environment
def get_patterns(env_var, defaults):
    """Get patterns from environment or use defaults."""
    custom = os.environ.get(env_var, '')
    if custom:
        return [p.strip().lower() for p in custom.split(',') if p.strip()]
    return defaults

IMPORTANT_SENDERS = get_patterns('PROTONMAIL_IMPORTANT_SENDERS', DEFAULT_IMPORTANT_SENDERS)
URGENT_KEYWORDS = get_patterns('PROTONMAIL_URGENT_KEYWORDS', DEFAULT_URGENT_KEYWORDS)
IGNORE_PATTERNS = get_patterns('PROTONMAIL_IGNORE_PATTERNS', DEFAULT_IGNORE_PATTERNS)


def decode_mime(header):
    """Decode MIME encoded header."""
    if not header:
        return ""
    try:
        decoded = decode_header(header)
        return ''.join(
            p.decode(e or 'utf-8', errors='replace') if isinstance(p, bytes) else p 
            for p, e in decoded
        )
    except:
        return str(header)


def is_important(from_addr, subject):
    """Check if email is important based on sender or subject."""
    from_lower = from_addr.lower()
    subject_lower = subject.lower()
    
    # Skip ignored senders
    for pattern in IGNORE_PATTERNS:
        if pattern in from_lower:
            return False, None
    
    # Check important senders
    for pattern in IMPORTANT_SENDERS:
        if pattern in from_lower:
            return True, f"Sender: {pattern}"
    
    # Check urgent keywords
    for keyword in URGENT_KEYWORDS:
        if keyword in subject_lower:
            return True, f"Keyword: {keyword}"
    
    return False, None


def main():
    if not CONFIG['user'] or not CONFIG['password']:
        print("❌ Missing credentials. Set PROTONMAIL_USER and PROTONMAIL_PASS")
        return 1
    
    imap = imaplib.IMAP4(CONFIG['host'], CONFIG['port'])
    imap.login(CONFIG['user'], CONFIG['password'])
    imap.select('INBOX', readonly=True)
    
    # Get today's date for filtering (last 24h)
    since_date = (datetime.now() - timedelta(days=1)).strftime("%d-%b-%Y")
    
    # Search for recent unseen emails
    _, messages = imap.search(None, f'(UNSEEN SINCE {since_date})')
    msg_ids = messages[0].split() if messages[0] else []
    
    important_emails = []
    total_unread = 0
    
    # Get total unread count
    _, all_unseen = imap.search(None, 'UNSEEN')
    total_unread = len(all_unseen[0].split()) if all_unseen[0] else 0
    
    for msg_id in msg_ids[-50:]:  # Limit to last 50
        _, data = imap.fetch(msg_id, '(BODY.PEEK[HEADER.FIELDS (FROM SUBJECT DATE)])')
        if not data or not data[0]:
            continue
        
        raw = data[0][1].decode('utf-8', errors='replace')
        
        from_addr = ""
        subject = ""
        date = ""
        
        for line in raw.split('\n'):
            line_lower = line.lower()
            if line_lower.startswith('from:'):
                from_addr = decode_mime(line[5:].strip())
            elif line_lower.startswith('subject:'):
                subject = decode_mime(line[8:].strip())
            elif line_lower.startswith('date:'):
                date = line[5:].strip()[:20]
        
        important, reason = is_important(from_addr, subject)
        if important:
            important_emails.append({
                'from': from_addr[:50],
                'subject': subject[:60],
                'date': date,
                'reason': reason
            })
    
    imap.logout()
    
    # Output summary
    print(f"📬 **ProtonMail Daily Digest**")
    print(f"")
    print(f"📊 **Stats:** {total_unread} unread emails total")
    print(f"")
    
    if important_emails:
        print(f"⭐ **{len(important_emails)} important emails (last 24h):**")
        print(f"")
        for email in important_emails:
            print(f"• **{email['subject']}**")
            print(f"  From: {email['from']}")
            print(f"  ({email['reason']})")
            print(f"")
    else:
        print(f"✅ No important emails in the last 24h.")
    
    return len(important_emails)


if __name__ == '__main__':
    exit(main() or 0)
```

### protonmail.py

```python
#!/usr/bin/env python3
"""ProtonMail CLI via IMAP bridge (Proton Bridge or hydroxide).

Configuration via environment variables:
    PROTONMAIL_HOST  - IMAP host (default: 127.0.0.1)
    PROTONMAIL_PORT  - IMAP port (default: 143)
    PROTONMAIL_USER  - Email address
    PROTONMAIL_PASS  - Bridge password

Or config file at ~/.config/protonmail-bridge/config.env
"""

import argparse
import imaplib
import email
import os
from email.header import decode_header
from pathlib import Path
import sys

# Configuration with fallbacks
def get_config():
    """Load configuration from environment or config file."""
    config = {
        'host': '127.0.0.1',
        'port': 143,
        'user': None,
        'password': None,
    }
    
    # Try config file first
    config_file = Path.home() / ".config/protonmail-bridge/config.env"
    if config_file.exists():
        for line in config_file.read_text().splitlines():
            if '=' in line and not line.startswith('#'):
                key, value = line.split('=', 1)
                key = key.strip()
                value = value.strip().strip('"').strip("'")
                if key == 'PROTONMAIL_HOST':
                    config['host'] = value
                elif key == 'PROTONMAIL_PORT':
                    config['port'] = int(value)
                elif key == 'PROTONMAIL_USER':
                    config['user'] = value
                elif key == 'PROTONMAIL_PASS':
                    config['password'] = value
    
    # Environment variables override config file
    config['host'] = os.environ.get('PROTONMAIL_HOST', config['host'])
    config['port'] = int(os.environ.get('PROTONMAIL_PORT', config['port']))
    config['user'] = os.environ.get('PROTONMAIL_USER', config['user'])
    config['password'] = os.environ.get('PROTONMAIL_PASS', config['password'])
    
    # Legacy: try hydroxide password file
    if not config['password']:
        legacy_file = Path.home() / ".config/hydroxide/bridge-password"
        if legacy_file.exists():
            config['password'] = legacy_file.read_text().strip()
    
    return config


CONFIG = get_config()


def decode_mime_header(header):
    """Decode MIME encoded header."""
    if not header:
        return ""
    decoded_parts = decode_header(header)
    result = []
    for part, encoding in decoded_parts:
        if isinstance(part, bytes):
            result.append(part.decode(encoding or 'utf-8', errors='replace'))
        else:
            result.append(part)
    return ''.join(result)


def connect():
    """Connect and login to IMAP."""
    if not CONFIG['user'] or not CONFIG['password']:
        raise ValueError(
            "Missing credentials. Set PROTONMAIL_USER and PROTONMAIL_PASS "
            "environment variables or create ~/.config/protonmail-bridge/config.env"
        )
    
    imap = imaplib.IMAP4(CONFIG['host'], CONFIG['port'])
    imap.login(CONFIG['user'], CONFIG['password'])
    return imap


def cmd_mailboxes(args):
    """List all mailboxes."""
    imap = connect()
    status, mailboxes = imap.list()
    print("📁 Mailboxes:\n")
    for mb in mailboxes:
        print(f"  {mb.decode()}")
    imap.logout()


def cmd_inbox(args):
    """List recent emails from inbox."""
    imap = connect()
    imap.select('INBOX')
    
    status, messages = imap.search(None, 'ALL')
    msg_ids = messages[0].split()
    
    limit = args.limit or 10
    recent_ids = msg_ids[-limit:]
    
    print(f"📬 INBOX ({len(msg_ids)} total, showing last {len(recent_ids)}):\n")
    
    for msg_id in reversed(recent_ids):
        status, data = imap.fetch(msg_id, '(BODY[HEADER.FIELDS (FROM SUBJECT DATE)])')
        if status == 'OK':
            header = data[0][1].decode('utf-8', errors='replace')
            
            from_addr = ""
            subject = ""
            date = ""
            
            for line in header.split('\n'):
                line = line.strip()
                if line.lower().startswith('from:'):
                    from_addr = decode_mime_header(line[5:].strip())
                elif line.lower().startswith('subject:'):
                    subject = decode_mime_header(line[8:].strip())
                elif line.lower().startswith('date:'):
                    date = line[5:].strip()
            
            print(f"[{msg_id.decode()}] {date[:20]}")
            print(f"  From: {from_addr[:60]}")
            print(f"  Subject: {subject[:70]}")
            print()
    
    imap.logout()


def cmd_search(args):
    """Search emails by keyword."""
    imap = connect()
    imap.select('INBOX')
    
    status, messages = imap.search(None, f'(OR SUBJECT "{args.query}" BODY "{args.query}")')
    msg_ids = messages[0].split()
    
    limit = args.limit or 20
    recent_ids = msg_ids[-limit:]
    
    print(f"🔍 Search results for '{args.query}' ({len(msg_ids)} found, showing {len(recent_ids)}):\n")
    
    for msg_id in reversed(recent_ids):
        status, data = imap.fetch(msg_id, '(BODY[HEADER.FIELDS (FROM SUBJECT DATE)])')
        if status == 'OK':
            header = data[0][1].decode('utf-8', errors='replace')
            
            from_addr = ""
            subject = ""
            date = ""
            
            for line in header.split('\n'):
                line = line.strip()
                if line.lower().startswith('from:'):
                    from_addr = decode_mime_header(line[5:].strip())
                elif line.lower().startswith('subject:'):
                    subject = decode_mime_header(line[8:].strip())
                elif line.lower().startswith('date:'):
                    date = line[5:].strip()
            
            print(f"[{msg_id.decode()}] {date[:20]}")
            print(f"  From: {from_addr[:60]}")
            print(f"  Subject: {subject[:70]}")
            print()
    
    imap.logout()


def cmd_read(args):
    """Read a specific email by message ID."""
    imap = connect()
    imap.select('INBOX')
    
    status, data = imap.fetch(str(args.message_id), '(RFC822)')
    if status != 'OK':
        print(f"❌ Message {args.message_id} not found")
        imap.logout()
        return
    
    raw_email = data[0][1]
    msg = email.message_from_bytes(raw_email)
    
    print(f"📧 Message {args.message_id}")
    print(f"{'='*60}")
    print(f"From: {decode_mime_header(msg['From'])}")
    print(f"To: {decode_mime_header(msg['To'])}")
    print(f"Date: {msg['Date']}")
    print(f"Subject: {decode_mime_header(msg['Subject'])}")
    print(f"{'='*60}\n")
    
    if msg.is_multipart():
        for part in msg.walk():
            content_type = part.get_content_type()
            if content_type == "text/plain":
                body = part.get_payload(decode=True)
                if body:
                    print(body.decode('utf-8', errors='replace'))
                break
    else:
        body = msg.get_payload(decode=True)
        if body:
            print(body.decode('utf-8', errors='replace'))
    
    imap.logout()


def cmd_unread(args):
    """List unread emails."""
    imap = connect()
    imap.select('INBOX')
    
    status, messages = imap.search(None, 'UNSEEN')
    msg_ids = messages[0].split()
    
    limit = args.limit or 20
    recent_ids = msg_ids[-limit:]
    
    print(f"📭 Unread emails ({len(msg_ids)} total, showing {len(recent_ids)}):\n")
    
    for msg_id in reversed(recent_ids):
        status, data = imap.fetch(msg_id, '(BODY.PEEK[HEADER.FIELDS (FROM SUBJECT DATE)])')
        if status == 'OK':
            header = data[0][1].decode('utf-8', errors='replace')
            
            from_addr = ""
            subject = ""
            date = ""
            
            for line in header.split('\n'):
                line = line.strip()
                if line.lower().startswith('from:'):
                    from_addr = decode_mime_header(line[5:].strip())
                elif line.lower().startswith('subject:'):
                    subject = decode_mime_header(line[8:].strip())
                elif line.lower().startswith('date:'):
                    date = line[5:].strip()
            
            print(f"[{msg_id.decode()}] {date[:20]}")
            print(f"  From: {from_addr[:60]}")
            print(f"  Subject: {subject[:70]}")
            print()
    
    imap.logout()


def main():
    parser = argparse.ArgumentParser(
        description="ProtonMail CLI via IMAP bridge",
        epilog="Set PROTONMAIL_USER and PROTONMAIL_PASS environment variables for credentials."
    )
    subparsers = parser.add_subparsers(dest='command', help='Commands')
    
    subparsers.add_parser('mailboxes', help='List mailboxes')
    
    inbox_parser = subparsers.add_parser('inbox', help='List recent inbox emails')
    inbox_parser.add_argument('--limit', '-l', type=int, default=10, help='Number of emails')
    
    unread_parser = subparsers.add_parser('unread', help='List unread emails')
    unread_parser.add_argument('--limit', '-l', type=int, default=20, help='Number of emails')
    
    search_parser = subparsers.add_parser('search', help='Search emails')
    search_parser.add_argument('query', help='Search query')
    search_parser.add_argument('--limit', '-l', type=int, default=20, help='Max results')
    
    read_parser = subparsers.add_parser('read', help='Read specific email')
    read_parser.add_argument('message_id', type=int, help='Message ID')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    commands = {
        'mailboxes': cmd_mailboxes,
        'inbox': cmd_inbox,
        'unread': cmd_unread,
        'search': cmd_search,
        'read': cmd_read,
    }
    
    try:
        commands[args.command](args)
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
```

