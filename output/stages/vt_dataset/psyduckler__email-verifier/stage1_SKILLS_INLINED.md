---
name: email-verifier
description: |
  Verify email address deliverability via SMTP without sending mail. Checks MX records,
  performs RCPT TO verification, and detects catch-all domains. Use when validating email
  lists, checking if an email address exists before sending, cleaning lead lists, or
  verifying contact information. Supports single emails, batch verification, and CSV input.
---

# Email Verifier

Verify whether email addresses are deliverable by connecting to the recipient's mail server and checking if it accepts the address — without actually sending any mail.

## How It Works

1. **MX Lookup** — Resolves the domain's mail exchange server
2. **SMTP Handshake** — Connects to the MX server on port 25
3. **RCPT TO Check** — Asks the server if it would accept mail for the address
4. **Catch-All Detection** — Tests a random address to detect catch-all domains

## Dependencies

```bash
pip3 install dnspython
```

## Usage

### Single or multiple emails
```bash
python3 scripts/verify_email.py user@example.com another@domain.com
```

### From stdin
```bash
echo "user@example.com" | python3 scripts/verify_email.py --stdin
```

### From CSV (e.g., a lead list)
```bash
python3 scripts/verify_email.py --csv leads.csv --email-column "Contact Email"
```

### Options
- `--helo DOMAIN` — HELO domain for SMTP greeting (default: verify.local)
- `--timeout SECONDS` — Connection timeout (default: 10)

## Output

JSON array to stdout. Each result contains:

```json
{
  "email": "user@example.com",
  "domain": "example.com",
  "mx_host": "aspmx.l.google.com",
  "smtp_code": 250,
  "smtp_response": "2.1.5 OK",
  "deliverable": "yes"
}
```

### Deliverability values

| Value | Meaning |
|-------|---------|
| `yes` | Server accepted the recipient |
| `no` | Server rejected the recipient (invalid) |
| `catch-all` | Server accepts all addresses — cannot confirm inbox exists |
| `unknown` | Could not determine (timeout, block, greylisting) |

## Rate Limiting

The script includes built-in rate limiting to protect your IP reputation:

```bash
# Defaults: 1s between checks, max 20 per domain before 30s pause
python3 scripts/verify_email.py --csv leads.csv --email-column "Contact Email"

# Conservative: slower checks, lower burst limit
python3 scripts/verify_email.py --delay 3 --max-per-domain 10 --burst-pause 60 email@example.com

# Aggressive (not recommended from residential IPs)
python3 scripts/verify_email.py --delay 0.5 --max-per-domain 50 email@example.com
```

### Options
- `--delay SECONDS` — Pause between each check (default: 1.0)
- `--max-per-domain N` — Max checks to one domain before pausing (default: 20)
- `--burst-pause SECONDS` — How long to pause after hitting the per-domain limit (default: 30)

### Why rate limiting matters

SMTP verification connects directly to mail servers. Without rate limiting:
- **Your IP gets blacklisted** — Mail servers (especially Gmail, Microsoft) flag IPs that make many rapid RCPT TO requests. Once flagged, your IP may be blocked for hours or permanently.
- **Port 25 gets blocked** — ISPs monitor outbound port 25 traffic. Unusual volume can trigger automatic blocks.
- **Greylisting increases** — Servers that see rapid-fire checks start returning temporary failures, making your results less accurate.
- **It looks like spam reconnaissance** — Because that's exactly what spammers do. Legitimate use requires responsible pacing.

### Guidelines for agents

| Scenario | Recommended settings |
|----------|---------------------|
| Quick spot check (1-5 emails) | Defaults are fine |
| Small lead list (10-50 emails) | `--delay 2 --max-per-domain 15` |
| Larger batch (50-200 emails) | `--delay 3 --max-per-domain 10 --burst-pause 60` |
| Bulk verification (200+) | Use a dedicated service (ZeroBounce, NeverBounce) instead |

**Rule of thumb:** Stay under 50 unique domain checks per day from a residential IP. For repeated checks to the same domain (pattern guessing), stay under 15 per session.

## Limitations

- **Catch-all domains** accept all addresses; a "yes" doesn't guarantee a real inbox
- **Some servers block** SMTP verification (disconnect or timeout) — result will be "unknown"
- **Greylisting** temporarily rejects first attempts by design
- **Rate limiting** — don't bulk-verify hundreds from one IP; use a dedicated service for large lists
- **Port 25 blocked** — some ISPs/networks block outbound port 25; won't work from those environments
- Residential IPs may get flagged if used heavily — for bulk verification, prefer services like ZeroBounce or NeverBounce

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "psyduckler",
  "slug": "email-verifier",
  "displayName": "Email Verifier",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771171693886,
    "commit": "https://github.com/openclaw/skills/commit/78a697a7299948c984ab09ae6834f02324dec14a"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771171211813,
      "commit": "https://github.com/openclaw/skills/commit/377f5c9e5598df8d2e73c007719274480301f284"
    }
  ]
}
```

### scripts/verify_email.py

```python
#!/usr/bin/env python3
"""
Email deliverability verifier via SMTP.
Checks MX records and performs RCPT TO verification without sending mail.

Usage:
    python3 verify_email.py email1@example.com email2@example.com ...
    echo "email@example.com" | python3 verify_email.py --stdin
    python3 verify_email.py --csv input.csv --email-column "Contact Email"

Output: JSON array of results to stdout.

Dependencies: dnspython (pip3 install dnspython)
"""

import smtplib
import socket
import json
import sys
import csv
import io
import argparse
import time
from collections import defaultdict

try:
    import dns.resolver
except ImportError:
    print("Error: dnspython required. Install with: pip3 install dnspython", file=sys.stderr)
    sys.exit(1)


def get_mx_host(domain):
    """Resolve the highest-priority MX record for a domain."""
    try:
        mx_records = dns.resolver.resolve(domain, 'MX')
        return str(sorted(mx_records, key=lambda x: x.preference)[0].exchange).rstrip('.')
    except dns.resolver.NXDOMAIN:
        return None
    except dns.resolver.NoAnswer:
        return None
    except Exception:
        return None


def verify_email(email, helo_domain="verify.local", timeout=10):
    """
    Verify an email address via SMTP RCPT TO.
    
    Returns dict with:
        email, domain, mx_host, smtp_code, smtp_response, deliverable, error
    
    deliverable values:
        "yes"     - Server accepted the recipient (250)
        "no"      - Server rejected the recipient (550)
        "catch-all" - Server accepts everything (if detected)
        "unknown" - Could not determine (timeout, block, greylisting, etc.)
    """
    domain = email.split('@')[-1].lower()
    result = {"email": email, "domain": domain}

    # Step 1: MX lookup
    mx_host = get_mx_host(domain)
    if not mx_host:
        result["mx_host"] = None
        result["deliverable"] = "unknown"
        result["error"] = "No MX record found"
        return result
    result["mx_host"] = mx_host

    # Step 2: SMTP verification
    try:
        smtp = smtplib.SMTP(timeout=timeout)
        smtp.connect(mx_host, 25)
        smtp.helo(helo_domain)
        smtp.mail(f"verify@{helo_domain}")
        code, msg = smtp.rcpt(email)
        result["smtp_code"] = code
        result["smtp_response"] = msg.decode('utf-8', errors='replace')

        if code == 250:
            # Check for catch-all by testing a random address
            import random, string
            fake = ''.join(random.choices(string.ascii_lowercase, k=12)) + f"@{domain}"
            fake_code, _ = smtp.rcpt(fake)
            if fake_code == 250:
                result["deliverable"] = "catch-all"
                result["note"] = "Server accepts all addresses; cannot confirm inbox exists"
            else:
                result["deliverable"] = "yes"
        elif code in (550, 551, 552, 553, 554):
            result["deliverable"] = "no"
        elif code == 450 or code == 451:
            result["deliverable"] = "unknown"
            result["note"] = "Greylisted or temporarily unavailable"
        else:
            result["deliverable"] = "unknown"

        smtp.quit()

    except smtplib.SMTPServerDisconnected:
        result["deliverable"] = "unknown"
        result["error"] = "Server disconnected (may block SMTP verification)"
    except socket.timeout:
        result["deliverable"] = "unknown"
        result["error"] = "Connection timed out"
    except ConnectionRefusedError:
        result["deliverable"] = "unknown"
        result["error"] = "Connection refused on port 25"
    except Exception as e:
        result["deliverable"] = "unknown"
        result["error"] = str(e)

    return result


def main():
    parser = argparse.ArgumentParser(description="Verify email deliverability via SMTP")
    parser.add_argument("emails", nargs="*", help="Email addresses to verify")
    parser.add_argument("--stdin", action="store_true", help="Read emails from stdin (one per line)")
    parser.add_argument("--csv", type=str, help="Read emails from a CSV file")
    parser.add_argument("--email-column", type=str, default="email", help="CSV column name containing emails")
    parser.add_argument("--helo", type=str, default="verify.local", help="HELO domain (default: verify.local)")
    parser.add_argument("--timeout", type=int, default=10, help="SMTP timeout in seconds (default: 10)")
    args = parser.parse_args()

    emails = list(args.emails)

    if args.stdin:
        for line in sys.stdin:
            line = line.strip()
            if line and '@' in line:
                emails.append(line)

    if args.csv:
        with open(args.csv, 'r') as f:
            reader = csv.DictReader(f)
            col = args.email_column
            for row in reader:
                val = row.get(col, "").strip()
                if val and '@' in val:
                    emails.append(val)

    parser.add_argument("--delay", type=float, default=1.0,
                        help="Seconds between checks to same domain (default: 1.0)")
    parser.add_argument("--max-per-domain", type=int, default=20,
                        help="Max checks per domain before pausing (default: 20)")
    parser.add_argument("--burst-pause", type=float, default=30.0,
                        help="Seconds to pause after hitting max-per-domain (default: 30)")
    args = parser.parse_args()

    if not emails:
        print("No emails provided. Use positional args, --stdin, or --csv.", file=sys.stderr)
        sys.exit(1)

    # Deduplicate while preserving order
    seen = set()
    unique = []
    for e in emails:
        lower = e.lower()
        if lower not in seen:
            seen.add(lower)
            unique.append(e)

    results = []
    domain_counts = defaultdict(int)

    for i, email in enumerate(unique):
        domain = email.split('@')[-1].lower()

        # Rate limiting: pause between checks
        if i > 0:
            time.sleep(args.delay)

        # Rate limiting: burst protection per domain
        if domain_counts[domain] >= args.max_per_domain:
            print(f"Rate limit: pausing {args.burst_pause}s after {args.max_per_domain} "
                  f"checks to {domain}...", file=sys.stderr)
            time.sleep(args.burst_pause)
            domain_counts[domain] = 0

        print(f"Verifying {email}... [{i+1}/{len(unique)}]", file=sys.stderr)
        r = verify_email(email, helo_domain=args.helo, timeout=args.timeout)
        results.append(r)
        domain_counts[domain] += 1

    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
```

