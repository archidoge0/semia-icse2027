---
name: ms-outlook-teams-assistant
description: "Track and nag about Microsoft Outlook email and (optionally) Microsoft Teams messages on a Windows machine, without relying on web versions. Use when the user asks to: (1) monitor inbox/mentions and remind them on Telegram/Teams until dismissed, (2) draft short, personable, low-jargon email replies from an existing Outlook thread, (3) surface action items from the last N days (default 7). Works via Outlook Desktop automation (COM) and optionally Microsoft Graph for Teams if configured."
---

# MS Outlook + Teams Assistant (Desktop-first)

## What this skill does

- **Inbox nagging (Outlook Desktop)**: find messages from the last 7 days that likely need a reply, then send reminders until dismissed.
- **Email reply drafting**: produce concise drafts that match the user’s tone rules (conversational, spartan, polite; simple English; short; reduce redundancy; avoid em dashes).
- **Teams tracking (optional)**: if Microsoft Graph is configured and permitted by tenant policy, track recent Teams chat messages that likely need a reply and nag similarly.

## Safety defaults

- Do **not** auto-send emails or Teams messages.
- Create **drafts** in Outlook, or paste drafts into Telegram for approval.
- For reminders: send to **Telegram** by default; only send to Teams if explicitly enabled.

## Setup (one time)

### A) Outlook Desktop automation (recommended)

1. Ensure Outlook Desktop is installed and signed in.
2. Install the Python dependency (ask before doing this on the machine):
   - `pip install pywin32`
3. Create a config file:
   - Copy `references/config.example.json` → `references/config.json` and fill it.
   - IMPORTANT: Do not commit `references/config.json` if it contains personal IDs.

### B) Teams via Graph (optional)

Only if you can create an Entra ID app registration and grant permissions.

- Copy `references/config.example.json` → `references/config.json` and fill `teams.tenantId`, `teams.clientId`, and `teams.scopes`.
- Then run `scripts/teams_scan.py` once to complete Device Code sign-in.

See `references/teams-graph-setup.md`.

## Core workflows

### 1) Scan and remind (Outlook)

Use `scripts/scan_outlook.py`.

### 1b) Scan Teams (Graph)

Use `scripts/teams_scan.py`.

Parameters:
- `--days 7` (default)

First run will print a **device code** sign-in message (follow it once).

Parameters:
- `--days 7` (default)
- `--mode report|telegram` (default: report)
- `--max-items 200`

Heuristics (editable in config):
- Within last N days
- Not from obvious broadcast sources
- Prefer threads where user is **To:** (not only CC) OR subject/body contains direct asks
- Prefer messages not replied by user (best-effort)

Output:
- A list of actionable items with: subject, sender, received time, why it was flagged.

Then:
- If `--mode telegram`, send a single concise reminder message with bullet items.

### 2) Dismiss / snooze an item

This skill uses a local state file to avoid nag loops.

- Dismiss: add the message’s `internetMessageId` (or subject+timestamp fallback) to the dismissed list.
- Snooze: store a `snoozeUntil` timestamp.

Use `scripts/state.py` helpers (or edit JSON directly if needed).

### 3) Draft an email reply (Outlook)

Use `scripts/draft_reply.py`.

### 4) Generate reminders (no send)

Use `scripts/scan_all.py` to update cached scan results, then `scripts/remind.py` to generate a Telegram-ready reminder message (it does not send).
It applies:
- 1:1 Teams → remind when `needsReply=true`
- Group Teams → remind when `mentionedMe=true` AND `needsReply=true`
- Outlook → remind for flagged items

The agent should send the output to Telegram if non-empty.

Inputs:
- Either a message `EntryID` (preferred) or search by subject + recent window.

Behavior:
- Extract the thread (best-effort) + key metadata.
- Generate 2 drafts:
  - **Short** (2–5 sentences)
  - **Normal** (5–10 sentences)
- Apply tone rules from `references/writing-style.md`.

Outputs:
- Print drafts to stdout.
- Optionally create an Outlook **draft reply** (no sending) if `--create-draft` is set.

## When you need more context from the user

Ask only what you cannot infer:
- Which email to reply to (subject / sender / when)
- The user’s intent (agree/decline/ask for info/confirm timeline)
- Any constraints (deadlines, attachments, names)

Keep questions minimal (max 3 at a time).

## [Additional Markdown]

### README.md

# ms-outlook-teams-assistant
Desktop-first Outlook + Teams nagging + email reply drafting for OpenClaw (Windows).

### references/teams-graph-setup.md

# Teams via Microsoft Graph (optional)

This is optional because many tenants restrict Teams message access.

## What you need

- Ability to create an Entra ID (Azure AD) **App Registration**
- Admin consent for permissions (often required)

## Typical permissions (varies by tenant policy)

- Read chats/mentions: `Chat.Read`, `Chat.ReadBasic`, possibly `ChannelMessage.Read.All` (for channels)
- Send message (if you want reminders in Teams): `ChatMessage.Send` (or webhook approach)

## Auth

Recommended for local scripts:
- Device Code flow (interactive sign-in)

## Notes

- Even with Graph, Teams message APIs can be limited.
- If you can’t get permissions approved, fall back to Telegram reminders + Outlook-only tracking.

### references/writing-style.md

# Writing style (Abhinav)

Default tone:
- Conversational, spartan, personable, polite
- Non-marketing tone
- Simple English words
- Short and to the point
- Reduce redundancy
- Avoid corporate jargon
- Avoid em dashes (—)

Patterns:
- Prefer short paragraphs (1–3 sentences)
- Prefer concrete asks/next steps
- If unsure, ask a single clarifying question at the end

Do:
- “Works for me.” / “Sounds good.” / “I can do X by Y.”
- “Can you confirm …?”
- “Thanks — I’ll take care of it.” (use hyphen only if needed; otherwise rewrite)

Avoid:
- “Hope you’re doing well.” (unless relationship warrants it)
- “As per my last email”, “touch base”, “circle back”, “going forward”
- Long preambles


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "abhinavjp",
  "slug": "ms-outlook-teams-assistant",
  "displayName": "MS Outlook + Teams Assistant",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769884391692,
    "commit": "https://github.com/clawdbot/skills/commit/844486dc43e79bc3700be295a96e803a17672a76"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769870792116,
      "commit": "https://github.com/clawdbot/skills/commit/53cc4f2d9a1250a3821a13c9c8fc6f7183982848"
    }
  ]
}
```

### references/config.example.json

```json
{
  "outlook": {
    "mailbox": "", 
    "days": 7,
    "maxItems": 200,
    "broadcastSenderDomains": ["no-reply", "noreply"],
    "broadcastSubjectKeywords": ["newsletter", "notification", "automated"],
    "actionKeywords": ["please", "can you", "could you", "need", "action", "review", "approve", "urgent"],
    "ignoreIfOnlyCc": true
  },
  "reminders": {
    "channel": "telegram",
    "target": "Abhinav",
    "repeatHours": 6,
    "maxAgeDays": 7
  },
  "state": {
    "path": "state/state.json"
  }
}
```

### scripts/dismiss.py

```python
"""Dismiss an item key from reminders.

We dismiss by index from the last reminder run. We store the mapping in state/last_batch.json.

Usage:
  python scripts/dismiss.py --config references/config.json --number 1
"""

from __future__ import annotations

import argparse
import json
import os
import time


def _load(path: str) -> dict:
    if not os.path.exists(path):
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def _save(path: str, data: dict) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join("references", "config.json"))
    ap.add_argument("--number", type=int, required=True)
    args = ap.parse_args()

    cfg_path = os.path.abspath(args.config)
    skill_dir = os.path.dirname(os.path.dirname(cfg_path))

    state_path = os.path.join(skill_dir, "state", "reminders.json")
    batch_path = os.path.join(skill_dir, "state", "last_batch.json")

    st = _load(state_path)
    batch = _load(batch_path)
    keys = batch.get("keys", [])

    idx = args.number - 1
    if idx < 0 or idx >= len(keys):
        raise SystemExit(f"Invalid number {args.number}. Last batch had {len(keys)} items.")

    key = keys[idx]
    st.setdefault("dismissed", {})[key] = time.time()

    _save(state_path, st)
    print(f"DISMISSED {args.number}: {key}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/draft_reply.py

```python
"""Draft email replies for an Outlook Desktop message.

Requires: pywin32 (win32com)

This script can:
- Locate a recent message by subject keyword
- Print reply drafts (short + normal)
- Optionally create an Outlook Draft Reply (does NOT send)

NOTE: Actual text generation is done by the OpenClaw agent; this script is for
retrieval + creating the Outlook draft container.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timedelta

try:
    import win32com.client  # type: ignore
except Exception:
    print("Missing dependency: pywin32. Install with: pip install pywin32", file=sys.stderr)
    raise


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mailbox", default=None, help="Mailbox display name (optional)")
    ap.add_argument("--subject", required=True, help="Subject keyword to search")
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--out", default="thread.json")
    ap.add_argument("--create-draft", action="store_true")
    args = ap.parse_args()

    outlook = win32com.client.Dispatch("Outlook.Application")
    ns = outlook.GetNamespace("MAPI")

    if args.mailbox:
        root = ns.Folders.Item(args.mailbox)
        try:
            inbox = root.Folders.Item("Inbox")
        except Exception:
            inbox = root
    else:
        inbox = ns.GetDefaultFolder(6)  # Inbox

    items = inbox.Items
    items.Sort("[ReceivedTime]", True)

    since = datetime.now() - timedelta(days=args.days)
    subj_kw = args.subject.lower()

    target = None
    for msg in items:
        try:
            received = msg.ReceivedTime
            received_dt = datetime.fromtimestamp(received.timestamp())
        except Exception:
            # Fallback if timestamp not available
            try:
                received_dt = datetime.fromtimestamp(received)
            except Exception:
                continue

        if received_dt < since:
            break

        try:
            subject = (msg.Subject or "")
        except Exception:
            continue

        if subj_kw in subject.lower():
            target = msg
            break

    if not target:
        print(f"No message found in last {args.days} days for subject containing: {args.subject}", file=sys.stderr)
        return 2

    # Extract minimal thread context
    data = {
        "subject": target.Subject,
        "sender": getattr(target, "SenderName", ""),
        "senderEmail": getattr(target, "SenderEmailAddress", ""),
        "received": str(getattr(target, "ReceivedTime", "")),
        "to": getattr(target, "To", ""),
        "cc": getattr(target, "CC", ""),
        "body": (target.Body or "")[:8000],
    }

    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    if args.create_draft:
        reply = target.Reply()
        # Leave Body empty for the agent to fill, but keep the container open as Draft.
        reply.Save()
        print("Created Outlook draft reply.")

    print(f"Wrote thread context to: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/remind.py

```python
"""Generate a Telegram reminder message for pending Outlook/Teams items.

This script:
- Reads cached scan results from state/latest_outlook.json + state/latest_teams.json (written by scan_all.py)
- Applies nagging rules
- Uses a local state file to avoid spamming (per-item cooldown)

It DOES NOT send messages itself.

Output:
  Prints either an empty string (no reminder) or a ready-to-send message.
"""

from __future__ import annotations

import argparse
import json
import os
import time
from datetime import datetime


def _load_json(path: str) -> dict:
    """Load JSON file.

    Be tolerant of empty/partially-written cache files (e.g., if a scan job was
    interrupted). In that case, treat as empty.
    """

    try:
        with open(path, "r", encoding="utf-8") as f:
            raw = f.read().strip()
            if not raw:
                return {}
            return json.loads(raw)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def _load_state(path: str) -> dict:
    if not os.path.exists(path):
        return {"last_sent": {}, "dismissed": {}}
    return _load_json(path)


def _save_state(path: str, state: dict) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)


def _now() -> float:
    return time.time()


def _one_line(s: str, n: int = 220) -> str:
    s = (s or "").replace("\r", " ").replace("\n", " ").strip()
    if len(s) <= n:
        return s
    return s[: n - 1] + "…"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join("references", "config.json"))
    ap.add_argument("--cooldown-hours", type=float, default=None)
    ap.add_argument("--max-items", type=int, default=8)
    args = ap.parse_args()

    cfg_path = os.path.abspath(args.config)
    skill_dir = os.path.dirname(os.path.dirname(cfg_path))

    cfg = _load_json(cfg_path)
    cooldown_h = args.cooldown_hours
    if cooldown_h is None:
        cooldown_h = float(cfg.get("reminders", {}).get("repeatHours", 6))
    cooldown_s = cooldown_h * 3600

    state_path = os.path.join(skill_dir, "state", "reminders.json")
    st = _load_state(state_path)
    last_sent: dict[str, float] = st.get("last_sent", {})
    dismissed: dict[str, float] = st.get("dismissed", {})

    now = _now()

    candidates: list[dict] = []

    cache_dir = os.path.join(skill_dir, "state")

    out_cache = os.path.join(cache_dir, "latest_outlook.json")
    out_json = _load_json(out_cache)
    for it in out_json.get("items", []) or []:
        key = f"outlook:{it.get('key')}"
        candidates.append(
            {
                "source": "outlook",
                "key": key,
                "title": it.get("subject", "(no subject)"),
                "who": it.get("sender", ""),
                "when": it.get("received", ""),
                "why": it.get("reason", ""),
                "shouldNag": True,
                "meta": it,
            }
        )

    teams_cache = os.path.join(cache_dir, "latest_teams.json")
    t_json = _load_json(teams_cache)
    for it in t_json.get("items", []) or []:
        key = f"teams:{it.get('chatId')}:{it.get('messageId')}"
        is_group = (it.get("chatType") or "").lower() in ("group", "meeting")
        mentioned_me = bool(it.get("mentionedMe"))
        needs_reply = bool(it.get("needsReply"))

        if is_group:
            should_nag = mentioned_me and needs_reply
        else:
            should_nag = needs_reply

        candidates.append(
            {
                "source": "teams",
                "key": key,
                "title": it.get("topic") or "(Teams chat)",
                "who": it.get("from", ""),
                "when": it.get("created", ""),
                "why": it.get("reason", ""),
                "broadcast": bool(it.get("broadcast")),
                "mentionedMe": mentioned_me,
                "needsReply": needs_reply,
                "shouldNag": should_nag,
                "preview": it.get("preview", ""),
                "webUrl": it.get("webUrl"),
                "myReplyPreview": it.get("myReplyPreview", ""),
                "meta": it,
            }
        )

    nag = [c for c in candidates if c.get("shouldNag")]
    nag = [c for c in nag if c.get("key") not in dismissed]

    send: list[dict] = []
    for c in nag:
        ls = float(last_sent.get(c["key"], 0) or 0)
        if now - ls >= cooldown_s:
            send.append(c)

    if not send:
        return 0

    send = send[: args.max_items]

    lines: list[str] = []
    lines.append("Reminder: pending messages (needs reply)")
    lines.append("")

    for idx, c in enumerate(send, start=1):
        if c["source"] == "outlook":
            lines.append(f"{idx}) [Outlook] {c['title']} — {c.get('who','')} ({c.get('when','')})")
            why = (c.get("why") or "").strip()
            if why:
                lines.append(f"    why: {why}")
        else:
            flags = []
            if c.get("broadcast"):
                flags.append("broadcast")
            if c.get("mentionedMe"):
                flags.append("tagged")
            ftxt = f" [{' / '.join(flags)}]" if flags else ""
            lines.append(f"{idx}) [Teams]{ftxt} {c['title']} — {c.get('who','')} ({c.get('when','')})")

            why = (c.get("why") or "").strip()
            if why:
                lines.append(f"    why: {why}")

            preview = _one_line(c.get("preview", ""))
            if preview:
                lines.append(f"    msg: {preview}")

            myrp = _one_line(c.get("myReplyPreview", ""), 120)
            if myrp and "deferral" in (c.get("why") or ""):
                lines.append(f"    your reply: {myrp}")

            if c.get("webUrl"):
                lines.append(f"    link: {c['webUrl']}")

    lines.append("")
    lines.append("Reply here with: 'dismiss <number>' to stop nagging for an item.")

    for c in send:
        last_sent[c["key"]] = now

    st["last_sent"] = last_sent
    st["dismissed"] = dismissed
    st["updated_at"] = datetime.utcnow().isoformat(timespec="seconds") + "Z"
    _save_state(state_path, st)

    batch_path = os.path.join(skill_dir, "state", "last_batch.json")
    _save_state(batch_path, {"keys": [c["key"] for c in send], "updated_at": st["updated_at"]})

    print("\n".join(lines).strip())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/scan_all.py

```python
"""Run Outlook + Teams scans and cache results to state/.

This is separated from remind.py so reminder generation is fast and does not hang.

Usage:
  python scripts/scan_all.py --config references/config.json

Outputs:
  - state/latest_outlook.json
  - state/latest_teams.json
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
from datetime import datetime


def _load_json(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def _write_json(path: str, data: dict) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def _run_json_to_file(cmd: list[str], cwd: str, timeout_s: int, out_path: str) -> dict:
    """Run a JSON-printing command and write stdout to out_path.

    Avoids deadlocks from large stdout when using capture_output.
    """
    os.makedirs(os.path.dirname(out_path), exist_ok=True)

    # Important: don't pipe stderr. Some tools (notably MSAL device-code flows)
    # can print a lot to stderr, which can deadlock if piped.
    err_path = out_path + ".stderr.txt"
    with open(out_path, "w", encoding="utf-8") as out_f, open(err_path, "w", encoding="utf-8") as err_f:
        p = subprocess.run(cmd, cwd=cwd, stdout=out_f, stderr=err_f, text=True, timeout=timeout_s)

    if p.returncode != 0:
        stderr = ""
        try:
            with open(err_path, "r", encoding="utf-8") as f:
                stderr = f.read()
        except Exception:
            stderr = "(failed to read stderr log)"
        raise RuntimeError(f"Command failed: {' '.join(cmd)}\nSTDERR:\n{stderr}")

    return _load_json(out_path)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join("references", "config.json"))
    ap.add_argument("--outlook-timeout", type=int, default=45)
    ap.add_argument("--teams-timeout", type=int, default=60)
    args = ap.parse_args()

    cfg_path = os.path.abspath(args.config)
    skill_dir = os.path.dirname(os.path.dirname(cfg_path))
    cfg = _load_json(cfg_path)

    out_dir = os.path.join(skill_dir, "state")

    # Outlook
    out_path = os.path.join(out_dir, "latest_outlook.json")
    try:
        o = cfg.get("outlook", {})
        out_json = _run_json_to_file(
            [
                "python",
                os.path.join("scripts", "scan_outlook.py"),
                "--config",
                os.path.relpath(cfg_path, skill_dir),
                "--days",
                str(int(o.get("days", 7))),
                "--max-items",
                str(int(o.get("maxItems", 200))),
            ],
            cwd=skill_dir,
            timeout_s=args.outlook_timeout,
            out_path=out_path,
        )
    except Exception as e:
        out_json = {"error": str(e)}
        _write_json(out_path, out_json)

    out_json = _load_json(out_path)
    out_json["cachedAt"] = datetime.utcnow().isoformat(timespec="seconds") + "Z"
    _write_json(out_path, out_json)

    # Teams
    teams_path = os.path.join(out_dir, "latest_teams.json")
    try:
        if cfg.get("teams", {}).get("enabled"):
            t_json = _run_json_to_file(
                [
                    "python",
                    os.path.join("scripts", "teams_scan.py"),
                    "--config",
                    os.path.relpath(cfg_path, skill_dir),
                    "--days",
                    str(int(cfg.get("outlook", {}).get("days", 7))),
                ],
                cwd=skill_dir,
                timeout_s=args.teams_timeout,
                out_path=teams_path,
            )
        else:
            t_json = {"disabled": True}
            _write_json(teams_path, t_json)
    except Exception as e:
        t_json = {"error": str(e)}
        _write_json(teams_path, t_json)

    t_json = _load_json(teams_path)
    t_json["cachedAt"] = datetime.utcnow().isoformat(timespec="seconds") + "Z"
    _write_json(teams_path, t_json)

    print("OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/scan_outlook.py

```python
"""Scan Outlook Desktop inbox for recent messages that likely need a reply.

Requires: pywin32 (win32com)

This is intentionally best-effort. Outlook/MAPI threading and "already replied" detection
is imperfect, so we combine a few weak signals.

Usage:
  python scripts/scan_outlook.py --days 7 --max-items 200 --mode report
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from datetime import datetime, timedelta

try:
    import win32com.client  # type: ignore
except Exception as e:
    print("Missing dependency: pywin32. Install with: pip install pywin32", file=sys.stderr)
    raise

from state import load_state, is_snoozed


def load_config(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def normalize(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip())


def message_key(msg) -> str:
    # Prefer stable IDs when available
    try:
        imid = getattr(msg, "InternetMessageID", None)
        if imid:
            return f"imid:{imid}"
    except Exception:
        pass
    # Fallback
    try:
        subj = normalize(getattr(msg, "Subject", ""))
        received = getattr(msg, "ReceivedTime", None)
        received_s = str(received) if received else ""
        sender = normalize(getattr(msg, "SenderEmailAddress", ""))
        return f"fallback:{sender}|{received_s}|{subj}"
    except Exception:
        return f"fallback:{id(msg)}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join("references", "config.json"))
    ap.add_argument("--days", type=int, default=None)
    ap.add_argument("--max-items", type=int, default=None)
    ap.add_argument("--mode", choices=["report"], default="report")
    args = ap.parse_args()

    cfg = load_config(args.config)
    o = cfg.get("outlook", {})
    days = args.days if args.days is not None else int(o.get("days", 7))
    max_items = args.max_items if args.max_items is not None else int(o.get("maxItems", 200))

    state_path = cfg.get("state", {}).get("path", os.path.join("state", "state.json"))
    st = load_state(state_path)

    since = datetime.now() - timedelta(days=days)

    outlook = win32com.client.Dispatch("Outlook.Application")
    ns = outlook.GetNamespace("MAPI")

    mailbox = o.get("mailbox") or None
    if mailbox:
        root = ns.Folders.Item(mailbox)
    else:
        root = ns.GetDefaultFolder(6)  # olFolderInbox

    # If mailbox was provided, look for Inbox under it
    inbox = root
    try:
        if mailbox:
            inbox = root.Folders.Item("Inbox")
    except Exception:
        inbox = root

    items = inbox.Items
    items.Sort("[ReceivedTime]", True)

    action_keywords = [k.lower() for k in o.get("actionKeywords", [])]
    subject_bcast = [k.lower() for k in o.get("broadcastSubjectKeywords", [])]
    sender_bcast = [k.lower() for k in o.get("broadcastSenderDomains", [])]
    body_bcast = [k.lower() for k in o.get("broadcastBodyKeywords", [])]
    ignore_cc_only = bool(o.get("ignoreIfOnlyCc", True))

    flagged = []
    scanned = 0

    for msg in items:
        if scanned >= max_items:
            break
        scanned += 1

        try:
            received = msg.ReceivedTime
            # COM datetime -> python datetime
            received_dt = datetime.fromtimestamp(time.mktime(received.timetuple()))
        except Exception:
            continue

        if received_dt < since:
            break

        try:
            subject = normalize(msg.Subject)
            body = (msg.Body or "")
            sender = normalize(getattr(msg, "SenderEmailAddress", ""))
            to_line = normalize(getattr(msg, "To", ""))
            cc_line = normalize(getattr(msg, "CC", ""))
            unread = bool(getattr(msg, "UnRead", False))
        except Exception:
            continue

        key = message_key(msg)
        if key in st.dismissed:
            continue
        if is_snoozed(st, key):
            continue

        subj_l = subject.lower()
        sender_l = sender.lower()

        # Broadcast-ish filters
        if any(k in subj_l for k in subject_bcast):
            continue
        if any(k in sender_l for k in sender_bcast):
            continue
        body_lite = (body or "")[:4000].lower()
        if any(k in body_lite for k in body_bcast):
            continue

        # CC-only heuristic
        if ignore_cc_only and to_line.strip() == "" and cc_line.strip() != "":
            # Not perfect, but reduces noise
            continue

        # Action-needed heuristic
        text_l = (subject + "\n" + body[:2000]).lower()
        hits = [k for k in action_keywords if k in text_l]

        # If unread, we still flag even without keyword hits.
        if not unread and not hits:
            continue

        reason = []
        if unread:
            reason.append("unread")
        if hits:
            reason.append("keywords: " + ", ".join(sorted(set(hits))[:6]))

        flagged.append(
            {
                "key": key,
                "subject": subject,
                "sender": sender,
                "received": received_dt.isoformat(timespec="minutes"),
                "to": to_line,
                "cc": cc_line,
                "reason": "; ".join(reason),
            }
        )

    print(json.dumps({"since": since.isoformat(timespec="minutes"), "count": len(flagged), "items": flagged[:50]}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/state.py

```python
import json
import os
import time
from dataclasses import dataclass
from typing import Any, Dict


@dataclass
class State:
    dismissed: Dict[str, float]
    snoozed_until: Dict[str, float]


def load_state(path: str) -> State:
    if not os.path.exists(path):
        return State(dismissed={}, snoozed_until={})
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return State(
        dismissed=data.get("dismissed", {}),
        snoozed_until=data.get("snoozed_until", {}),
    )


def save_state(path: str, state: State) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(
            {
                "dismissed": state.dismissed,
                "snoozed_until": state.snoozed_until,
                "updated_at": time.time(),
            },
            f,
            ensure_ascii=False,
            indent=2,
        )


def is_snoozed(state: State, key: str, now: float | None = None) -> bool:
    now = now or time.time()
    until = state.snoozed_until.get(key)
    return bool(until and until > now)
```

### scripts/teams_scan.py

```python
"""Scan Microsoft Teams for recent items that likely need a reply.

This uses Microsoft Graph + MSAL device code flow (delegated permissions).

Improvements vs naive scans:
- Includes a short message preview so reminders are actionable.
- Best-effort "already replied" detection in 1:1 chats.
- If the user replied but clearly deferred ("I'll do it later"), keep nagging.

Usage:
  python scripts/teams_scan.py --config references/config.json --days 7

Output: JSON with items.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone

import msal
import requests


def load_config(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def _strip_html(s: str) -> str:
    """Very small HTML-to-text helper for Graph message bodies.

    Graph returns HTML. We don't want to pull in heavy parsers here.
    Preserve emoji alt text when present.
    """

    s = s or ""

    # Newlines
    s = s.replace("<br>", "\n").replace("<br/>", "\n").replace("<br />", "\n")
    s = s.replace("&nbsp;", " ")

    # Preserve Teams emoji alt="😅" etc.
    s = re.sub(r"<emoji[^>]*\salt=\"([^\"]+)\"[^>]*></emoji>", r"\1", s, flags=re.IGNORECASE)

    # Replace <at ...>Name</at> with Name
    s = re.sub(r"<at[^>]*>(.*?)</at>", r"\1", s, flags=re.IGNORECASE | re.DOTALL)

    # Drop remaining tags
    s = re.sub(r"<[^>]+>", "", s)

    return s


def _preview(s: str, n: int = 240) -> str:
    s = re.sub(r"\s+", " ", (s or "").strip())
    if len(s) <= n:
        return s
    return s[: n - 1] + "…"


def iso_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def graph_get(token: str, url: str, params: dict | None = None) -> dict:
    r = requests.get(url, headers={"Authorization": f"Bearer {token}"}, params=params, timeout=30)
    if r.status_code >= 400:
        raise RuntimeError(f"Graph GET failed {r.status_code}: {r.text}")
    return r.json()


def acquire_token(cfg: dict) -> str:
    tcfg = cfg.get("teams", {})
    tenant_id = tcfg.get("tenantId")
    client_id = tcfg.get("clientId")
    scopes = tcfg.get("scopes") or ["User.Read"]
    if not tenant_id or not client_id:
        raise RuntimeError("Missing teams.tenantId or teams.clientId in config")

    cache_path = tcfg.get("tokenCachePath") or os.path.join("state", "teams_token_cache.bin")
    cache = msal.SerializableTokenCache()
    if os.path.exists(cache_path):
        cache.deserialize(open(cache_path, "r", encoding="utf-8").read())

    app = msal.PublicClientApplication(
        client_id=client_id,
        authority=f"https://login.microsoftonline.com/{tenant_id}",
        token_cache=cache,
    )

    accounts = app.get_accounts()
    result = None
    if accounts:
        result = app.acquire_token_silent(scopes, account=accounts[0])

    if not result:
        flow = app.initiate_device_flow(scopes=scopes)
        if "user_code" not in flow:
            raise RuntimeError(f"Failed to initiate device flow: {flow}")
        print(flow["message"], file=sys.stderr)
        result = app.acquire_token_by_device_flow(flow)

    if "access_token" not in result:
        raise RuntimeError(f"Token acquisition failed: {result}")

    if cache.has_state_changed:
        os.makedirs(os.path.dirname(cache_path), exist_ok=True)
        with open(cache_path, "w", encoding="utf-8") as f:
            f.write(cache.serialize())

    return result["access_token"]


def _parse_graph_dt(s: str) -> datetime:
    """Parse Graph timestamps reliably on Python 3.10.

    Graph may return fractional seconds with 1–7 digits.
    We normalize the fraction to 6 digits.
    """

    s = s.replace("Z", "+00:00")
    if "." in s:
        head, tail = s.split(".", 1)
        if "+" in tail:
            frac, tz = tail.split("+", 1)
            tz = "+" + tz
        elif "-" in tail[1:]:
            frac, tz = tail.split("-", 1)
            tz = "-" + tz
        else:
            frac, tz = tail, ""
        frac = (frac + "000000")[:6]
        s = f"{head}.{frac}{tz}"
    return datetime.fromisoformat(s)


def _is_deferral(text: str) -> bool:
    """Heuristic: user replied but explicitly deferred the action."""

    t = (text or "").lower()
    patterns = [
        "later",
        "tomorrow",
        "next week",
        "after some time",
        "in some time",
        "will do",
        "i'll do",
        "i will do",
        "will check",
        "i'll check",
        "i will check",
        "will get back",
        "i'll get back",
        "remind me",
        "ping me",
    ]
    return any(p in t for p in patterns)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join("references", "config.json"))
    ap.add_argument("--days", type=int, default=7)
    args = ap.parse_args()

    cfg = load_config(args.config)
    token = acquire_token(cfg)

    since = datetime.now(timezone.utc) - timedelta(days=args.days)

    me = graph_get(token, "https://graph.microsoft.com/v1.0/me")
    my_id = me.get("id")

    tcfg = cfg.get("teams", {})
    action_keywords = [k.lower() for k in (tcfg.get("actionKeywords") or [])]
    monitor = tcfg.get("monitor", {}) or {}
    include_one_on_one = bool(monitor.get("includeOneOnOne", True))
    include_group = bool(monitor.get("includeGroup", True))

    items: list[dict] = []

    max_chats = int(monitor.get("maxChats", 20))
    max_msgs = int(monitor.get("maxMessagesPerChat", 20))

    chats = graph_get(token, "https://graph.microsoft.com/v1.0/me/chats", params={"$top": max_chats})
    for chat in chats.get("value", []):
        chat_id = chat.get("id")
        if not chat_id:
            continue

        chat_type = (chat.get("chatType") or "").lower()  # oneOnOne|group|meeting
        is_group = chat_type in ("group", "meeting")
        if is_group and not include_group:
            continue
        if (not is_group) and (not include_one_on_one):
            continue

        msgs = graph_get(
            token,
            f"https://graph.microsoft.com/v1.0/chats/{chat_id}/messages",
            params={"$top": max_msgs, "$orderby": "createdDateTime desc"},
        )

        latest_my_reply_dt: datetime | None = None
        latest_my_reply_text: str = ""

        for m in msgs.get("value", []):
            created = m.get("createdDateTime")
            if not created:
                continue
            created_dt = _parse_graph_dt(created)
            if created_dt < since:
                continue

            body_html = ((m.get("body") or {}).get("content")) or ""
            body_text = _strip_html(body_html)
            body_l = body_text.lower()

            frm = ((m.get("from") or {}).get("user") or {})
            from_name = frm.get("displayName", "")
            from_id = frm.get("id", "")

            if my_id and from_id and from_id == my_id:
                if latest_my_reply_dt is None:
                    latest_my_reply_dt = created_dt
                    latest_my_reply_text = body_text
                continue

            mentions = m.get("mentions") or []
            mentioned_me = (
                any((((x.get("mentioned") or {}).get("user") or {}).get("id")) == my_id for x in mentions)
                if my_id
                else False
            )

            mentioned_all = False
            for x in mentions:
                mentioned = (x.get("mentioned") or {})
                display = (mentioned.get("displayName") or "")
                if display and display.lower() in ("everyone", "all", "team"):
                    mentioned_all = True
            if "@everyone" in body_l or "@all" in body_l:
                mentioned_all = True

            is_question = "?" in body_text
            keyword_hits = [k for k in action_keywords if k and k in body_l]

            needs_reply = False
            reason: list[str] = []

            if (chat_type not in ("group", "meeting")):
                if is_question:
                    needs_reply = True
                    reason.append("question")
                if keyword_hits:
                    needs_reply = True
                    reason.append("keywords: " + ", ".join(sorted(set(keyword_hits))[:5]))

                replied_after = bool(latest_my_reply_dt and latest_my_reply_dt > created_dt)
                deferred = bool(replied_after and _is_deferral(latest_my_reply_text))
                if needs_reply and replied_after and not deferred:
                    needs_reply = False
                    reason.append("replied_after")
                elif needs_reply and replied_after and deferred:
                    reason.append("replied_after_deferral")

            else:
                if mentioned_me and bool(monitor.get("flagGroupIfMentionedMe", True)):
                    needs_reply = True
                    reason.append("mentioned_you")
                if mentioned_all and bool(monitor.get("flagGroupBroadcast", True)):
                    reason.append("broadcast")
                    if is_question or keyword_hits:
                        needs_reply = True

            items.append(
                {
                    "kind": "teams.chat.message",
                    "chatId": chat_id,
                    "chatType": chat.get("chatType"),
                    "topic": chat.get("topic"),
                    "messageId": m.get("id"),
                    "webUrl": m.get("webUrl"),
                    "created": created,
                    "from": from_name,
                    "fromId": from_id,
                    "preview": _preview(body_text, 240),
                    "mentionedMe": bool(mentioned_me),
                    "broadcast": bool(mentioned_all),
                    "question": bool(is_question),
                    "keywordHits": keyword_hits[:8],
                    "needsReply": bool(needs_reply),
                    "reason": "; ".join(reason) if reason else "",
                    "myReplyCreated": latest_my_reply_dt.isoformat(timespec="seconds") if latest_my_reply_dt else None,
                    "myReplyPreview": _preview(latest_my_reply_text, 120) if latest_my_reply_text else "",
                }
            )

    # Windows console may be cp1252; ensure we can print emojis/unicode.
    payload = json.dumps(
        {
            "generatedAt": iso_now(),
            "since": since.isoformat(timespec="seconds"),
            "count": len(items),
            "items": items[:50],
        },
        ensure_ascii=False,
        indent=2,
    )
    sys.stdout.buffer.write(payload.encode("utf-8"))
    sys.stdout.buffer.write(b"\n")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

