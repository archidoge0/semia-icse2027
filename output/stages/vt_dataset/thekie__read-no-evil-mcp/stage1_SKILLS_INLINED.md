---
name: read-no-evil-mcp
version: 0.3.0
description: Secure email access via read-no-evil-mcp. Protects against prompt injection attacks in emails. Use for reading, sending, deleting, and moving emails.
---

# read-no-evil-mcp

Secure email gateway that scans emails for prompt injection attacks before you see them.

This skill is a zero-dependency HTTP client that talks to a [read-no-evil-mcp](https://github.com/thekie/read-no-evil-mcp) server. Credentials and email servers are managed entirely by the MCP server — this skill never has direct access to them.

## Prerequisites

A running read-no-evil-mcp server with HTTP transport enabled. Three connection modes:

1. **Remote server** — An existing server on another machine. You need the URL (e.g. `http://server:8000`).
2. **Local server** — An existing server on localhost. Uses default `http://localhost:8000`.
3. **New Docker setup** — Use `scripts/setup-server.sh` to pull the official Docker image and start a container.

No `pip install` is required. The script uses only Python stdlib.

## Setup Flow (AI Agent Instructions)

**Before first use, always ask the user how they want to connect:**

> How would you like to connect to the read-no-evil-mcp server?
> 1. Connect to an existing remote server (you'll provide the URL)
> 2. Connect to an existing local server (localhost:8000)
> 3. Set up a new local server via Docker

- For option 1: Ask for the server URL, then use `--server URL` with all commands.
- For option 2: No extra configuration needed, commands use the default URL.
- For option 3: Follow the Docker setup steps below.

**Never auto-setup Docker without explicit user confirmation.**

### Docker Setup Steps

1. Check if a config exists: `setup-config.py list`
2. If no config, create one and add an account:
   ```bash
   setup-config.py create
   setup-config.py add --email user@example.com --host imap.example.com --create-env
   ```
3. Ask the user to fill in the password in the `.env` file.
4. Start the server:
   ```bash
   scripts/setup-server.sh --config ~/.config/read-no-evil-mcp/config.yaml \
     --env-file ~/.config/read-no-evil-mcp/.env
   ```

### Config Management (AI Agent Instructions)

Use `scripts/setup-config.py` to manage the server config file. All commands are flag-driven with no interactive prompts.

| Scenario | Command |
|----------|---------|
| Create config skeleton | `setup-config.py create [--threshold 0.5] [--force]` |
| Add a read-only account | `setup-config.py add --email user@example.com --host imap.example.com [--id myaccount] [--create-env]` |
| Add a send-enabled account | `setup-config.py add --email user@example.com --host imap.example.com --smtp-host smtp.example.com --send [--delete] [--move] [--create-env]` |
| Check what accounts are configured | `setup-config.py list` |
| Remove an account | `setup-config.py remove <id>` |

**Do NOT** run `setup-config.py show` — it displays config details the user may not intend to share with the agent. If debugging is needed, tell the user to run it themselves.

**Do NOT** run `setup-config.py create --force` if config already exists without asking the user first.

## Config Commands

Manage the server config file (`~/.config/read-no-evil-mcp/config.yaml`). No pip install required — stdlib only.

```bash
# Create a new config skeleton
setup-config.py create
setup-config.py create --threshold 0.3 --force

# Add a read-only account (no SMTP needed)
setup-config.py add --email user@example.com --host imap.example.com --create-env

# Add an account with send permission (--smtp-host required for --send)
setup-config.py add --email user@example.com --id myaccount \
  --host imap.example.com --smtp-host smtp.example.com --send --delete --move

# Remove an account
setup-config.py remove <account-id>

# List configured accounts
setup-config.py list

# Show full config file
setup-config.py show

# Use a custom config path
setup-config.py --config /path/to/config.yaml create
```

## Server Setup

```bash
# Start a Docker container (all flags required, no prompts)
scripts/setup-server.sh --config ~/.config/read-no-evil-mcp/config.yaml \
  --env-file ~/.config/read-no-evil-mcp/.env

# Custom port and container name
scripts/setup-server.sh --config /path/to/config.yaml \
  --env-file /path/to/.env --port 9000 --name my-rnoe
```

## CLI Commands

Global options (`--server`, `--account`, `--folder`) can appear before or after the command. Server URL can also be set via `RNOE_SERVER_URL` env var.

```bash
# List configured accounts
rnoe-mail.py accounts

# List recent emails (last 30 days)
# Output: [UID] ● DATE | SENDER | SUBJECT  (● = unread)
rnoe-mail.py list
rnoe-mail.py list --account myaccount --limit 10 --days 7

# Read email (scanned for prompt injection!)
rnoe-mail.py read <uid>
rnoe-mail.py --account myaccount read <uid>

# Send email
rnoe-mail.py send --to "user@example.com" --subject "Hello" --body "Message"
rnoe-mail.py send --to "user1@example.com, user2@example.com" --cc "cc@example.com" --subject "Hello" --body "Message"

# List folders
rnoe-mail.py folders --account myaccount

# Move email to folder
rnoe-mail.py move <uid> --to "Archive"

# Delete email
rnoe-mail.py delete <uid>

# Global options can go before or after the command
rnoe-mail.py --server http://myserver:8000 list
rnoe-mail.py list --server http://myserver:8000
```

## Common Options

| Option | Description | Default |
|--------|-------------|---------|
| `--server URL` | MCP server URL | `http://localhost:8000` |
| `--account ID` / `-a` | Account ID | `default` |
| `--folder NAME` / `-f` | Email folder | `INBOX` |

## Prompt Injection Detection

All emails are automatically scanned by the MCP server:

- **Safe**: Content displayed normally
- **Injection detected**: Exit code 2, warning on stderr

## Exit Codes

- `0` — success
- `1` — general error (connection failed, invalid account, etc.)
- `2` — prompt injection detected

## Security Notes

- Credentials are managed by the MCP server, never by this skill or the AI agent
- The skill communicates with the server over HTTP — use HTTPS for non-localhost connections
- Prompt injection scanning happens server-side using ML models

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## [0.3.1] - 2026-02-17

### Fixed
- CLI argument order: global options (`--server`, `--timeout`) now work in any position, not just before the subcommand ([#7](https://github.com/thekie/read-no-evil-clawbot-skill/pull/7))
- `send` command: `--to` and `--cc` are now correctly passed as lists to the MCP server, fixing sends to multiple recipients ([#8](https://github.com/thekie/read-no-evil-clawbot-skill/pull/8))

### Added
- `list` command now displays an unread indicator (`*`) next to unseen messages ([#9](https://github.com/thekie/read-no-evil-clawbot-skill/pull/9))

## [0.3.0] - 2026-02-16

### Changed
- **Breaking**: Switched from library integration to a Docker-hosted read-no-evil-mcp server accessed via MCP Streamable HTTP protocol ([#2](https://github.com/thekie/read-no-evil-clawbot-skill/pull/2))
- `rnoe-mail.py` rewritten as a zero-dependency MCP HTTP client (Python stdlib only)
- New flag-driven setup scripts (`setup-config.py`, `setup-server.sh`) designed for LLM agent invocation
- SMTP configuration is now optional (only required when send permission is enabled)
- Docker image pinned to `:0.3` matching read-no-evil-mcp v0.3 features

## [0.2.0] - 2026-02-05

### Added
- Initial public release as an OpenClaw skill
- GitHub Actions workflow for ClawHub publishing
- Pinned to read-no-evil-mcp v0.2.0

### Changed
- Renamed Clawdbot to Clawbot
- Renamed ClawdHub to ClawHub

### README.md

# 🦞 read-no-evil-mcp

> 🙈 *"Read no evil"* — Secure email access for your AI agent, with prompt injection protection built in.

This is an [OpenClaw](https://openclaw.ai) skill — your agent can read, send, and manage emails without you worrying about prompt injection attacks hiding in message content.

## Install

```bash
clawhub install read-no-evil-mcp
```

This skill connects to a [read-no-evil-mcp](https://github.com/thekie/read-no-evil-mcp) server. You can point it at an existing server, or let the built-in setup script spin one up locally via Docker.

## ✨ What You Get

- 📧 **Full email management** — Your agent can read, send, move, and delete emails across multiple accounts
- 🛡️ **Prompt injection protection** — Every email is scanned before your agent sees it. Malicious content gets blocked automatically
- 🔒 **Your credentials stay safe** — Passwords and email connections never touch the AI. Your agent only sees clean, sanitized content
- 🔐 **You control what your agent can do** — Read-only by default, with optional send, delete, and move permissions per account. Lock it down to specific folders if you want
- 📬 **Sender-based rules** — Set rules for known senders. Auto-trust your team, flag external contacts for confirmation, or hide noisy newsletters
- 🎛️ **Custom agent guidance** — Tell your agent how to handle emails from different senders. For example, act on messages from your team right away but ask you first about external contacts
- 🎚️ **Tune the sensitivity** — Dial detection up or down per account. Tighter for your work inbox, more relaxed for newsletters
- ✉️ **Control who your agent can email** — Restrict outgoing emails to specific people or domains
- 📎 **Attachments included** — Your agent can send emails with file attachments
- 👥 **Multiple accounts** — Connect as many email accounts as you need, each with its own permissions and rules
- 🐍 **Nothing to install** — Works out of the box with no extra dependencies

For the full feature set, head over to [read-no-evil-mcp](https://github.com/thekie/read-no-evil-mcp).

## 🔐 Security

Every email is scanned by a [DeBERTa-based ML model](https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2) before reaching your agent. Scanning is never skipped, even for trusted senders. Your credentials never leave the server.

## Credits

- [read-no-evil-mcp](https://github.com/thekie/read-no-evil-mcp) — The MCP server powering secure email access
- [ProtectAI](https://protectai.com/) — Prompt injection detection model

## License

Apache 2.0 — See [LICENSE](LICENSE)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thekie",
  "slug": "read-no-evil-mcp",
  "displayName": "read-no-evil-mcp",
  "latest": {
    "version": "0.3.1",
    "publishedAt": 1771287375194,
    "commit": "https://github.com/openclaw/skills/commit/18866a1df949de01c34de36434bc7f9d95858f4c"
  },
  "history": [
    {
      "version": "0.3.0",
      "publishedAt": 1771273806214,
      "commit": "https://github.com/openclaw/skills/commit/d9794ee3ac550c4935b0ee483a452743c538a90a"
    },
    {
      "version": "0.2.0",
      "publishedAt": 1770276794814,
      "commit": "https://github.com/clawdbot/skills/commit/87f8c6a49e72ae368463d8557d4a4babb07e09f3"
    }
  ]
}
```

### scripts/rnoe-mail.py

```python
#!/usr/bin/env python3
"""
MCP HTTP client for read-no-evil-mcp secure email access.
Speaks the MCP Streamable HTTP protocol to a remote server.

Zero dependencies — uses only Python stdlib (3.8+).

Usage:
    rnoe-mail.py [--server URL] [--account ID] [--folder F] <command> [args]
    rnoe-mail.py <command> [--server URL] [--account ID] [--folder F] [args]

Global options (--server, --account, --folder) can appear before or after the command.

Commands:
    accounts                            List configured accounts
    list [--limit N] [--days N]         List emails
    read <uid>                          Read an email
    send --to ADDR --subject SUBJ --body BODY [--cc ADDR]  Send an email
    folders                             List folders
    move <uid> --to FOLDER              Move email to folder
    delete <uid>                        Delete an email
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request


class McpClient:
    """Minimal MCP Streamable HTTP client using only stdlib."""

    def __init__(self, server_url):
        self.server_url = server_url.rstrip("/")
        self.endpoint = self.server_url + "/mcp"
        self.session_id = None
        self._id_counter = 0

    def _next_id(self):
        self._id_counter += 1
        return self._id_counter

    def _post(self, payload):
        """POST JSON to the MCP endpoint. Returns (parsed_body, headers)."""
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(
            self.endpoint,
            data=data,
            headers={"Content-Type": "application/json", "Accept": "application/json, text/event-stream"},
        )
        if self.session_id:
            req.add_header("Mcp-Session-Id", self.session_id)

        try:
            resp = urllib.request.urlopen(req)
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"HTTP {e.code}: {body}")
        except urllib.error.URLError as e:
            raise ConnectionError(f"Cannot connect to {self.server_url}: {e.reason}")

        headers = resp.headers
        content_type = headers.get("Content-Type", "")
        raw = resp.read().decode("utf-8")

        if "text/event-stream" in content_type:
            parsed = self._parse_sse(raw)
        else:
            parsed = json.loads(raw) if raw.strip() else {}

        return parsed, headers

    @staticmethod
    def _parse_sse(raw):
        """Parse SSE stream, return the last JSON-RPC message with a result or error."""
        last_message = None
        for line in raw.splitlines():
            if line.startswith("data:"):
                payload = line[len("data:"):].strip()
                if payload:
                    try:
                        msg = json.loads(payload)
                        if "result" in msg or "error" in msg:
                            last_message = msg
                    except json.JSONDecodeError:
                        continue
        return last_message or {}

    def initialize(self):
        """Send MCP initialize + initialized notification."""
        init_req = {
            "jsonrpc": "2.0",
            "id": self._next_id(),
            "method": "initialize",
            "params": {
                "protocolVersion": "2025-03-26",
                "capabilities": {},
                "clientInfo": {"name": "rnoe-mail", "version": "0.3.0"},
            },
        }
        resp, headers = self._post(init_req)
        sid = headers.get("Mcp-Session-Id")
        if sid:
            self.session_id = sid

        # Send initialized notification (no id = notification)
        notif = {"jsonrpc": "2.0", "method": "notifications/initialized"}
        try:
            self._post(notif)
        except Exception:
            pass  # Notifications may return empty or 204

    def call_tool(self, name, arguments=None):
        """Call an MCP tool. Returns (text, is_error)."""
        result, is_error = self.call_tool_raw(name, arguments)
        if isinstance(result, str):
            return result, is_error

        # Extract text from content array
        texts = []
        for item in result:
            if item.get("type") == "text":
                texts.append(item.get("text", ""))
        text = "\n".join(texts) if texts else ""
        return text, is_error

    def call_tool_raw(self, name, arguments=None):
        """Call an MCP tool. Returns (content_array, is_error) or (error_text, True)."""
        req = {
            "jsonrpc": "2.0",
            "id": self._next_id(),
            "method": "tools/call",
            "params": {"name": name, "arguments": arguments or {}},
        }
        resp, _ = self._post(req)

        if "error" in resp:
            err = resp["error"]
            return err.get("message", str(err)), True

        result = resp.get("result", {})
        is_error = result.get("isError", False)
        content = result.get("content", [])
        return content, is_error

    def close(self):
        """No persistent connection to close with HTTP transport."""
        pass


def detect_prompt_injection(text):
    """Check if server response indicates a blocked prompt injection."""
    if not text:
        return False
    lower = text.lower()
    return "blocked:" in lower and "prompt injection" in lower


def cmd_accounts(client, _args):
    text, is_error = client.call_tool("list_accounts")
    if is_error:
        print(text, file=sys.stderr)
        sys.exit(1)
    print(text)


def cmd_list(client, args):
    arguments = {"account": args.account, "folder": args.folder}
    if args.limit:
        arguments["limit"] = args.limit
    if args.days:
        arguments["days_back"] = args.days
    content, is_error = client.call_tool_raw("list_emails", arguments)
    if is_error:
        error_text = content if isinstance(content, str) else str(content)
        print(error_text, file=sys.stderr)
        sys.exit(1)

    # Try to parse structured JSON from text content items
    emails = []
    for item in content:
        if item.get("type") == "text":
            try:
                parsed = json.loads(item["text"])
                if isinstance(parsed, list):
                    emails.extend(parsed)
                elif isinstance(parsed, dict):
                    emails.append(parsed)
            except (json.JSONDecodeError, KeyError):
                pass

    if emails and all("uid" in e for e in emails):
        for email in emails:
            uid = email.get("uid", "")
            date = email.get("date", "")[:16]
            sender = email.get("from", email.get("sender", ""))
            subject = email.get("subject", "")
            is_seen = email.get("is_seen", True)
            indicator = " " if is_seen else "\u25cf"
            print(f"[{uid}] {indicator} {date} | {sender} | {subject}")
    else:
        # Fallback: print raw text if not structured JSON
        texts = []
        for item in content:
            if item.get("type") == "text":
                texts.append(item.get("text", ""))
        print("\n".join(texts) if texts else "")


def cmd_read(client, args):
    arguments = {"account": args.account, "folder": args.folder, "uid": args.uid}
    text, is_error = client.call_tool("get_email", arguments)
    if is_error:
        if detect_prompt_injection(text):
            print(text, file=sys.stderr)
            sys.exit(2)
        print(text, file=sys.stderr)
        sys.exit(1)
    if detect_prompt_injection(text):
        print(text, file=sys.stderr)
        sys.exit(2)
    print(text)


def cmd_send(client, args):
    arguments = {
        "account": args.account,
        "to": [x.strip() for x in args.to.split(",")],
        "subject": args.subject,
        "body": args.body,
    }
    if args.cc:
        arguments["cc"] = [x.strip() for x in args.cc.split(",")]
    text, is_error = client.call_tool("send_email", arguments)
    if is_error:
        print(text, file=sys.stderr)
        sys.exit(1)
    print(text)


def cmd_folders(client, args):
    arguments = {"account": args.account}
    text, is_error = client.call_tool("list_folders", arguments)
    if is_error:
        print(text, file=sys.stderr)
        sys.exit(1)
    print(text)


def cmd_move(client, args):
    arguments = {
        "account": args.account,
        "folder": args.folder,
        "uid": args.uid,
        "target_folder": args.to,
    }
    text, is_error = client.call_tool("move_email", arguments)
    if is_error:
        print(text, file=sys.stderr)
        sys.exit(1)
    print(text)


def cmd_delete(client, args):
    arguments = {"account": args.account, "folder": args.folder, "uid": args.uid}
    text, is_error = client.call_tool("delete_email", arguments)
    if is_error:
        print(text, file=sys.stderr)
        sys.exit(1)
    print(text)


def resolve_server_url(args):
    """Resolve server URL from CLI flag, env var, or default."""
    if args.server:
        return args.server
    url = os.environ.get("RNOE_SERVER_URL")
    if url:
        return url
    return "http://localhost:8000"


def main():
    # First pass: extract global options, leaving the rest for subcommand parsing
    global_parser = argparse.ArgumentParser(add_help=False)
    global_parser.add_argument("--server", help="MCP server URL (default: http://localhost:8000)")
    global_parser.add_argument("--account", "-a", default="default", help="Account ID (default: default)")
    global_parser.add_argument("--folder", "-f", default="INBOX", help="Folder (default: INBOX)")

    global_args, remaining = global_parser.parse_known_args()

    # Second pass: parse subcommand and its specific args
    parser = argparse.ArgumentParser(
        description="Secure email access via MCP server with prompt injection protection",
        parents=[global_parser],
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # accounts
    subparsers.add_parser("accounts", help="List configured accounts")

    # list
    list_parser = subparsers.add_parser("list", help="List emails")
    list_parser.add_argument("--limit", "-n", type=int, default=20, help="Max emails (default: 20)")
    list_parser.add_argument("--days", "-d", type=int, default=30, help="Lookback days (default: 30)")

    # read
    read_parser = subparsers.add_parser("read", help="Read an email")
    read_parser.add_argument("uid", type=int, help="Email UID")

    # send
    send_parser = subparsers.add_parser("send", help="Send an email")
    send_parser.add_argument("--to", required=True, help="Recipient(s), comma-separated")
    send_parser.add_argument("--subject", "-s", required=True, help="Subject")
    send_parser.add_argument("--body", "-b", required=True, help="Body text")
    send_parser.add_argument("--cc", help="CC recipient(s), comma-separated")

    # folders
    subparsers.add_parser("folders", help="List folders")

    # move
    move_parser = subparsers.add_parser("move", help="Move email to folder")
    move_parser.add_argument("uid", type=int, help="Email UID")
    move_parser.add_argument("--to", required=True, help="Target folder")

    # delete
    delete_parser = subparsers.add_parser("delete", help="Delete an email")
    delete_parser.add_argument("uid", type=int, help="Email UID")

    args = parser.parse_args(remaining)

    # Merge back global options captured in the first pass (before the subcommand)
    for attr in ("server", "account", "folder"):
        first_pass_val = getattr(global_args, attr)
        if first_pass_val != global_parser.get_default(attr):
            setattr(args, attr, first_pass_val)

    server_url = resolve_server_url(args)

    client = McpClient(server_url)
    try:
        client.initialize()
    except ConnectionError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except RuntimeError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    commands = {
        "accounts": cmd_accounts,
        "list": cmd_list,
        "read": cmd_read,
        "send": cmd_send,
        "folders": cmd_folders,
        "move": cmd_move,
        "delete": cmd_delete,
    }

    try:
        commands[args.command](client, args)
    except ConnectionError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except RuntimeError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    finally:
        client.close()


if __name__ == "__main__":
    main()
```

### scripts/setup-config.py

```python
#!/usr/bin/env python3
"""
Flag-driven configuration manager for read-no-evil-mcp.

Creates and manages config.yaml files for the read-no-evil-mcp server.
Zero dependencies — uses only Python stdlib (3.8+).
Designed for invocation by LLM agents (no interactive prompts).

Usage:
    setup-config.py create [--threshold 0.5] [--force]
    setup-config.py add --email USER@DOMAIN --host IMAP_HOST [--smtp-host SMTP_HOST] ...
    setup-config.py remove <account_id>
    setup-config.py list
    setup-config.py show
"""

import argparse
import os
import re
import sys
import tempfile


# --- Constants ---

DEFAULT_CONFIG = os.path.join(
    os.environ.get("XDG_CONFIG_HOME", os.path.join(os.path.expanduser("~"), ".config")),
    "read-no-evil-mcp",
    "config.yaml",
)

ACCOUNT_ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")


# --- YAML serializer ---

def dump_yaml(config):
    """Serialize config dict to YAML string."""
    lines = []
    _dump_dict(lines, config, indent=0)
    return "\n".join(lines) + "\n"


def _dump_dict(lines, d, indent):
    prefix = "  " * indent
    for key, val in d.items():
        if isinstance(val, dict):
            lines.append(f"{prefix}{key}:")
            _dump_dict(lines, val, indent + 1)
        elif isinstance(val, list):
            lines.append(f"{prefix}{key}:")
            _dump_list(lines, val, indent + 1)
        else:
            lines.append(f"{prefix}{key}: {_format_scalar(val)}")


def _dump_list(lines, lst, indent):
    prefix = "  " * indent
    for item in lst:
        if isinstance(item, dict):
            keys = list(item.items())
            first_key, first_val = keys[0]
            if isinstance(first_val, (dict, list)):
                lines.append(f"{prefix}- {first_key}:")
                if isinstance(first_val, dict):
                    _dump_dict(lines, first_val, indent + 2)
                else:
                    _dump_list(lines, first_val, indent + 2)
            else:
                lines.append(f"{prefix}- {first_key}: {_format_scalar(first_val)}")
            for key, val in keys[1:]:
                if isinstance(val, dict):
                    lines.append(f"{prefix}  {key}:")
                    _dump_dict(lines, val, indent + 2)
                elif isinstance(val, list):
                    lines.append(f"{prefix}  {key}:")
                    _dump_list(lines, val, indent + 2)
                else:
                    lines.append(f"{prefix}  {key}: {_format_scalar(val)}")
        else:
            lines.append(f"{prefix}- {_format_scalar(item)}")


def _format_scalar(val):
    if isinstance(val, bool):
        return "true" if val else "false"
    if isinstance(val, int):
        return str(val)
    if isinstance(val, float):
        return str(val)
    if isinstance(val, str):
        return _quote_string(val)
    if val is None:
        return "null"
    return str(val)


def _quote_string(s):
    """Quote strings that need it, leave simple ones bare."""
    if not s:
        return '""'
    needs_quote = False
    if s.strip() != s:
        needs_quote = True
    if s.lower() in ("true", "false", "null", "yes", "no", "on", "off"):
        needs_quote = True
    special = set(":#{}[]!&*?,|>'\"@`")
    if any(c in special for c in s):
        needs_quote = True
    try:
        float(s)
        needs_quote = True
    except ValueError:
        pass
    if needs_quote:
        escaped = s.replace("\\", "\\\\").replace('"', '\\"')
        return f'"{escaped}"'
    return s


# --- YAML parser ---

def load_yaml(text):
    """Parse YAML text (as produced by dump_yaml) into a dict."""
    lines = _prepare_lines(text)
    if not lines:
        return {}
    result, _ = _parse_block(lines, 0, 0)
    return result if isinstance(result, dict) else {}


def _prepare_lines(text):
    """Strip comments and blank lines, return list of (indent, content) tuples."""
    result = []
    for raw_line in text.splitlines():
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(raw_line) - len(raw_line.lstrip())
        result.append((indent, stripped))
    return result


def _parse_block(lines, pos, base_indent):
    """Parse a block at a given indent level. Returns (value, next_pos)."""
    if pos >= len(lines):
        return {}, pos

    indent, content = lines[pos]

    if content.startswith("- "):
        return _parse_list_block(lines, pos, base_indent)
    else:
        return _parse_dict_block(lines, pos, base_indent)


def _parse_dict_block(lines, pos, base_indent):
    """Parse a dict block."""
    result = {}
    while pos < len(lines):
        indent, content = lines[pos]
        if indent < base_indent:
            break
        if indent > base_indent:
            break
        if content.startswith("- "):
            break

        key, val_str = _split_key_value(content)
        if val_str is not None:
            result[key] = _parse_scalar(val_str)
            pos += 1
        else:
            # Block value — peek at next line to determine type
            if pos + 1 < len(lines) and lines[pos + 1][0] > indent:
                child, pos = _parse_block(lines, pos + 1, lines[pos + 1][0])
                result[key] = child
            else:
                result[key] = None
                pos += 1
    return result, pos


def _parse_list_block(lines, pos, base_indent):
    """Parse a list block."""
    result = []
    while pos < len(lines):
        indent, content = lines[pos]
        if indent < base_indent:
            break
        if indent > base_indent:
            break
        if not content.startswith("- "):
            break

        item_content = content[2:]
        key, val_str = _split_key_value(item_content)

        if key is not None and val_str is not None:
            # - key: value — start of a dict item
            item = {key: _parse_scalar(val_str)}
            pos += 1
            # Collect remaining keys at indent + 2
            child_indent = base_indent + 2
            while pos < len(lines) and lines[pos][0] >= child_indent:
                if lines[pos][0] > child_indent and not lines[pos][1].startswith("- "):
                    break
                if lines[pos][0] < child_indent:
                    break
                ci, cc = lines[pos]
                if cc.startswith("- "):
                    break
                k2, v2 = _split_key_value(cc)
                if k2 is not None and v2 is not None:
                    item[k2] = _parse_scalar(v2)
                    pos += 1
                elif k2 is not None:
                    # Nested block
                    if pos + 1 < len(lines) and lines[pos + 1][0] > ci:
                        child, pos = _parse_block(lines, pos + 1, lines[pos + 1][0])
                        item[k2] = child
                    else:
                        item[k2] = None
                        pos += 1
                else:
                    break
            result.append(item)
        elif key is not None and val_str is None:
            # - key:  (block value follows)
            if pos + 1 < len(lines) and lines[pos + 1][0] > base_indent:
                child, pos_next = _parse_block(lines, pos + 1, lines[pos + 1][0])
                result.append({key: child})
                pos = pos_next
            else:
                result.append({key: None})
                pos += 1
        else:
            result.append(_parse_scalar(item_content))
            pos += 1
    return result, pos


def _split_key_value(content):
    """Split 'key: value' or 'key:' line. Returns (key, value_str) or (key, None) or (None, None)."""
    # Handle quoted keys (unlikely in our format but be safe)
    if content.startswith('"'):
        end = content.find('"', 1)
        if end == -1:
            return None, None
        key = content[1:end]
        rest = content[end + 1:]
        if rest.startswith(":"):
            val = rest[1:].strip()
            return key, val if val else None
        return None, None

    colon_pos = content.find(":")
    if colon_pos == -1:
        return None, None

    key = content[:colon_pos]
    rest = content[colon_pos + 1:]

    if not rest:
        return key, None
    if rest[0] == " ":
        val = rest[1:].strip() if len(rest) > 1 else ""
        return key, val if val else None
    # Colon in the middle of a word, not a key separator
    return None, None


def _parse_scalar(s):
    """Parse a scalar string into a Python value."""
    s = s.strip()
    if not s:
        return ""

    # Quoted string
    if (s.startswith('"') and s.endswith('"')) or (s.startswith("'") and s.endswith("'")):
        inner = s[1:-1]
        return inner.replace('\\"', '"').replace("\\\\", "\\")

    low = s.lower()
    if low == "true":
        return True
    if low == "false":
        return False
    if low == "null":
        return None

    # Integer
    try:
        return int(s)
    except ValueError:
        pass

    # Float
    try:
        return float(s)
    except ValueError:
        pass

    return s


# --- Config I/O ---

def load_config(path):
    """Load and parse config file. Returns dict."""
    try:
        with open(path) as f:
            return load_yaml(f.read())
    except FileNotFoundError:
        print(f"Error: Config file not found: {path}", file=sys.stderr)
        print("Run 'setup-config.py create' to create one.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: Cannot parse config file: {path}", file=sys.stderr)
        print(f"  {e}", file=sys.stderr)
        print("Fix it manually or run 'setup-config.py create' to start fresh.", file=sys.stderr)
        sys.exit(1)


def write_config(path, config):
    """Write config dict to YAML file. Creates parent dirs. Uses atomic write."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    text = dump_yaml(config)
    fd, tmp_path = tempfile.mkstemp(dir=parent, suffix=".yaml.tmp")
    try:
        with os.fdopen(fd, "w") as f:
            f.write(text)
        os.replace(tmp_path, path)
    except Exception:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


# --- Helpers ---

def suggest_account_id(email, existing_ids):
    """Suggest account ID from email address."""
    local = email.split("@")[0]
    candidate = re.sub(r"[^a-z0-9-]", "", local.lower())
    if not candidate:
        candidate = "default"
    if candidate not in existing_ids:
        return candidate
    for i in range(2, 100):
        if f"{candidate}{i}" not in existing_ids:
            return f"{candidate}{i}"
    return candidate


def build_account(args, existing_ids):
    """Build an account dict from CLI flags. Validates and errors on missing fields."""
    email = args.email

    if "@" not in email or "." not in email.split("@")[-1]:
        print(f"Error: Invalid email address: {email}", file=sys.stderr)
        sys.exit(1)

    account_id = args.id if args.id else suggest_account_id(email, existing_ids)
    account_id = account_id.lower()

    if account_id in existing_ids:
        print(f"Error: Account '{account_id}' already exists.", file=sys.stderr)
        sys.exit(1)
    if not ACCOUNT_ID_RE.match(account_id):
        print("Error: Account ID must be lowercase alphanumeric with hyphens only.", file=sys.stderr)
        sys.exit(1)

    # SMTP is only required when --send is enabled
    if args.send and not args.smtp_host:
        print("Error: --smtp-host is required when --send is enabled.", file=sys.stderr)
        sys.exit(1)

    account = {"id": account_id, "type": "imap"}
    account["host"] = args.host
    account["port"] = args.port
    account["ssl"] = not args.no_ssl
    account["username"] = email

    if args.smtp_host:
        account["smtp_host"] = args.smtp_host
        account["smtp_port"] = args.smtp_port
        account["smtp_ssl"] = args.smtp_ssl

    # Permissions (read is always on)
    account["permissions"] = {
        "read": True,
        "send": args.send,
        "delete": args.delete,
        "move": args.move,
    }

    if args.threshold is not None:
        account["protection"] = {"threshold": args.threshold}

    return account


def create_env_file(config_path, account_ids):
    """Create .env file with password placeholders. Preserves existing values."""
    env_path = os.path.join(os.path.dirname(config_path), ".env")

    existing_vars = {}
    if os.path.exists(env_path):
        with open(env_path) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, _, val = line.partition("=")
                    existing_vars[key.strip()] = val.strip()

    new_lines = [
        "# read-no-evil-mcp credentials",
        "# !! Keep this file secret — do not commit to version control !!",
    ]
    for aid in account_ids:
        var_name = f"RNOE_ACCOUNT_{aid.upper()}_PASSWORD"
        val = existing_vars.get(var_name, "your-app-password-here")
        new_lines.append(f"{var_name}={val}")

    parent = os.path.dirname(env_path)
    fd, tmp_path = tempfile.mkstemp(dir=parent, suffix=".env.tmp")
    try:
        with os.fdopen(fd, "w") as f:
            f.write("\n".join(new_lines) + "\n")
        os.replace(tmp_path, env_path)
    except Exception:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise

    os.chmod(env_path, 0o600)
    print(f"Created .env: {env_path}")


# --- Subcommands ---

def cmd_create(args):
    """Create a new config file."""
    if os.path.exists(args.config) and not args.force:
        print(f"Error: Config file already exists: {args.config}", file=sys.stderr)
        print("Use --force to overwrite.", file=sys.stderr)
        sys.exit(1)

    config = {
        "protection": {"threshold": args.threshold},
        "accounts": [],
    }

    write_config(args.config, config)
    print(f"Config created: {args.config}")


def cmd_add(args):
    """Add an account to existing config."""
    config = load_config(args.config)
    accounts = config.get("accounts") or []
    existing_ids = {a.get("id", "") for a in accounts}

    account = build_account(args, existing_ids)
    accounts.append(account)
    config["accounts"] = accounts

    write_config(args.config, config)

    env_var = f"RNOE_ACCOUNT_{account['id'].upper()}_PASSWORD"
    print(f"Account '{account['id']}' added to: {args.config}")
    print(f"Set password env var: {env_var}")

    if args.create_env:
        account_ids = [a["id"] for a in accounts]
        create_env_file(args.config, account_ids)


def cmd_remove(args):
    """Remove an account by ID."""
    config = load_config(args.config)
    accounts = config.get("accounts") or []
    original_len = len(accounts)
    new_accounts = [a for a in accounts if a.get("id") != args.account_id]

    if len(new_accounts) == original_len:
        print(f"Error: No account with ID '{args.account_id}'", file=sys.stderr)
        sys.exit(1)

    config["accounts"] = new_accounts
    write_config(args.config, config)
    print(f"Account '{args.account_id}' removed from config.")


def cmd_list(args):
    """List configured accounts."""
    config = load_config(args.config)
    accounts = config.get("accounts") or []
    if not accounts:
        print("No accounts configured.")
        return
    print(f"Accounts in {args.config}:")
    for a in accounts:
        host = a.get("host", "?")
        user = a.get("username", "?")
        print(f"  {a.get('id', '?'):12s} {user:30s} {host}")


def cmd_show(args):
    """Print the raw config file contents."""
    try:
        with open(args.config) as f:
            print(f.read(), end="")
    except FileNotFoundError:
        print(f"Error: Config file not found: {args.config}", file=sys.stderr)
        sys.exit(1)


# --- Main ---

def main():
    parser = argparse.ArgumentParser(
        description="Manage read-no-evil-mcp configuration (flag-driven, no interactive prompts)"
    )
    parser.add_argument(
        "--config", default=DEFAULT_CONFIG, help="Config file path"
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # create
    create_parser = subparsers.add_parser("create", help="Create config skeleton")
    create_parser.add_argument("--threshold", type=float, default=0.5, help="Global protection threshold (default: 0.5)")
    create_parser.add_argument("--force", action="store_true", help="Overwrite existing config")

    # add
    add_parser = subparsers.add_parser("add", help="Add an account")
    add_parser.add_argument("--email", required=True, help="Email address (required)")
    add_parser.add_argument("--id", default=None, help="Account ID (auto-generated from email if omitted)")
    add_parser.add_argument("--host", required=True, help="IMAP host (required)")
    add_parser.add_argument("--port", type=int, default=993, help="IMAP port (default: 993)")
    add_parser.add_argument("--smtp-host", default=None, help="SMTP host (required when --send is used)")
    add_parser.add_argument("--smtp-port", type=int, default=587, help="SMTP port (default: 587)")
    add_parser.add_argument("--no-ssl", action="store_true", default=False, help="Disable IMAP SSL")
    add_parser.add_argument("--smtp-ssl", action="store_true", default=False, help="Enable SMTP SSL")
    add_parser.add_argument("--send", action="store_true", default=False, help="Allow sending emails")
    add_parser.add_argument("--delete", action="store_true", default=False, help="Allow deleting emails")
    add_parser.add_argument("--move", action="store_true", default=False, help="Allow moving emails")
    add_parser.add_argument("--threshold", type=float, default=None, help="Per-account protection threshold")
    add_parser.add_argument("--create-env", action="store_true", default=False, help="Create .env with password placeholders")

    # remove
    remove_parser = subparsers.add_parser("remove", help="Remove an account")
    remove_parser.add_argument("account_id", help="Account ID to remove")

    # list / show
    subparsers.add_parser("list", help="List configured accounts")
    subparsers.add_parser("show", help="Print full config")

    args = parser.parse_args()

    commands = {
        "create": cmd_create,
        "add": cmd_add,
        "remove": cmd_remove,
        "list": cmd_list,
        "show": cmd_show,
    }
    commands[args.command](args)


if __name__ == "__main__":
    main()
```

### scripts/setup-server.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Flag-driven setup for read-no-evil-mcp Docker container.
# Pulls the official image, loads credentials from .env, and starts the server.
# Designed for invocation by LLM agents (no interactive prompts).

IMAGE="ghcr.io/thekie/read-no-evil-mcp:0.3"

# --- Defaults ---
CONFIG=""
ENV_FILE=""
PORT=8000
CONTAINER_NAME="rnoe-mcp"

# --- Parse flags ---
while [[ $# -gt 0 ]]; do
    case "$1" in
        --config)   CONFIG="$2";         shift 2 ;;
        --env-file) ENV_FILE="$2";       shift 2 ;;
        --port)     PORT="$2";           shift 2 ;;
        --name)     CONTAINER_NAME="$2"; shift 2 ;;
        -h|--help)
            echo "Usage: setup-server.sh --config PATH --env-file PATH [--port 8000] [--name rnoe-mcp]"
            echo
            echo "Flags:"
            echo "  --config    Config file path (required)"
            echo "  --env-file  .env file with credentials (required)"
            echo "  --port      Host port to bind (default: 8000)"
            echo "  --name      Docker container name (default: rnoe-mcp)"
            exit 0
            ;;
        *)
            echo "Error: Unknown flag: $1" >&2
            echo "Run with --help for usage." >&2
            exit 1
            ;;
    esac
done

# --- Validate required flags ---
if [ -z "$CONFIG" ]; then
    echo "Error: --config is required." >&2
    exit 1
fi
if [ -z "$ENV_FILE" ]; then
    echo "Error: --env-file is required." >&2
    exit 1
fi
if [ ! -f "$CONFIG" ]; then
    echo "Error: Config file not found: $CONFIG" >&2
    exit 1
fi
if [ ! -f "$ENV_FILE" ]; then
    echo "Error: .env file not found: $ENV_FILE" >&2
    exit 1
fi

# --- Check Docker ---
if ! command -v docker &>/dev/null; then
    echo "Error: Docker is not installed. Please install Docker first." >&2
    echo "  https://docs.docker.com/get-docker/" >&2
    exit 1
fi

if ! docker info &>/dev/null 2>&1; then
    echo "Error: Docker daemon is not running. Please start Docker." >&2
    exit 1
fi

echo "Docker is ready."

# --- Pull image ---
echo "Pulling $IMAGE ..."
docker pull "$IMAGE"

# --- Load credentials from .env ---
env_args=()
while IFS= read -r line || [ -n "$line" ]; do
    line="${line%%#*}"  # strip comments
    line="$(echo "$line" | xargs)"  # trim whitespace
    if [[ "$line" == RNOE_ACCOUNT_*_PASSWORD=* ]]; then
        env_args+=("-e" "$line")
    fi
done < "$ENV_FILE"
echo "Loaded ${#env_args[@]} credential(s) from $ENV_FILE."

# --- Stop existing container ---
if docker ps -a --format '{{.Names}}' | grep -q "^${CONTAINER_NAME}$"; then
    echo "Stopping existing $CONTAINER_NAME container..."
    docker rm -f "$CONTAINER_NAME" >/dev/null 2>&1 || true
fi

# --- Start container ---
echo "Starting container..."
docker run -d \
    --name "$CONTAINER_NAME" \
    -p "${PORT}:8000" \
    -v "$CONFIG:/app/rnoe.yaml:ro" \
    -e RNOE_TRANSPORT=http \
    "${env_args[@]}" \
    "$IMAGE"

# --- Health check ---
echo "Waiting for server to start..."
for i in $(seq 1 30); do
    if curl -sf "http://localhost:${PORT}/mcp" -X POST \
        -H "Content-Type: application/json" \
        -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"setup","version":"0.1.0"}}}' \
        >/dev/null 2>&1; then
        echo
        echo "Server is ready!"
        echo "  URL: http://localhost:${PORT}"
        echo "  Container: $CONTAINER_NAME"
        exit 0
    fi
    sleep 1
    printf "."
done

echo
echo "Warning: Server did not respond within 30 seconds." >&2
echo "Check logs: docker logs $CONTAINER_NAME" >&2
exit 1
```

