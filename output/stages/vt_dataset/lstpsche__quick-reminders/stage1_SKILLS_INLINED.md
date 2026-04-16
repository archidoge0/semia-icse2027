---
name: quick-reminders
description: "Zero-LLM one-shot reminders (<48h) via nohup sleep + openclaw message send, operated via {baseDir}/scripts/nohup-reminder.sh."
metadata: {"openclaw":{"emoji":"⏰","requires":{"bins":["jq","openclaw"]}}}
user-invocable: true
---

# Quick Reminders

One-shot reminders for **< 2 days ahead**. Agent composes the final delivery text at creation time. At fire time a background process sends it via `openclaw message send` — zero LLM tokens.

## Guardrail — 2+ days? Use calendar instead

If the user asks for a reminder **2 or more days from now**, do NOT use this skill.
Instead, create a calendar event (if the user has a calendar or an appropriate skill is available) with an appropriate reminder notification.
Explain briefly: "I'll add it to your calendar with a reminder so it won't be lost."

---

All operations go through the CLI:
`bash {baseDir}/scripts/nohup-reminder.sh <command> [args]`

> If `{baseDir}` is not resolved, use workspace-relative: `bash ./skills/quick-reminders/scripts/nohup-reminder.sh <command> [args]`

`--target`: Delivery target from TOOLS.md (§ Reminders). Required for `add`.
Format depends on channel (e.g. Telegram chat ID, WhatsApp E.164 number, Discord channel ID).
If missing in TOOLS.md — check `session_status` tool for `deliveryContext.to` (strip channel prefix like `telegram:`), save to TOOLS.md, and use it.

**Channel:** Telegram by default. Override with `--channel <name>` (e.g. `whatsapp`, `discord`, `signal`, `imessage`).

---

## Commands

### Add
```
nohup-reminder.sh add "Reminder text here" --target <chat_id> -t TIME [--channel CH] [-z TIMEZONE]
```
- Text: the **exact message** the user will receive. Compose it yourself — keep your voice, add a CTA or helpful note when relevant.
- `-t`: relative (`30s`, `20m`, `2h`, `1d`, `1h30m`) or absolute ISO-8601 (`2026-02-07T16:00:00+03:00`)
- `-z`: IANA timezone for naive absolute times (default: system local)

### List
```
nohup-reminder.sh list
```
Auto-prunes fired entries.

### Remove
```
nohup-reminder.sh remove ID [ID ...]
nohup-reminder.sh remove --all
```

---

## Composing the reminder message

The reminder should feel like a **friend texting you**, not a system notification. No robotic phrasing.

**Never:**
- "Reminder: call John"
- "This is your reminder to..."
- "You asked to be reminded about..."
- "Task: load dishwasher"

**Instead — sound human:**
- "Hey, you wanted to call John"
- "Time to call John back"
- "So... dishwasher time"
- "I know you hate it, but the dishwasher won't load itself"
- "Package is waiting — go grab it"

**Guidelines:**
- Use casual openers: "Hey", "So...", "Heads up", "{UserName}", or just dive in
- Okay to add light humor or empathy when it fits ("I know, I know...")
- Keep it short — one line, no formalities
- The user reads this out of context hours later; it should still make sense

---

## Examples (copy-paste ready, replace `<chat_id>` with actual ID)

User: "Remind me to call John in 2 hours"
```bash
bash {baseDir}/scripts/nohup-reminder.sh add "Hey, you wanted to call John" --target <chat_id> -t 2h
```

User: "Remind me in 20 minutes to grab the laundry"
```bash
bash {baseDir}/scripts/nohup-reminder.sh add "Laundry's ready — go grab it" --target <chat_id> -t 20m
```

User: "Set a reminder for today at 6pm — pick up the package"
```bash
bash {baseDir}/scripts/nohup-reminder.sh add "Package is waiting for you" --target <target> -t "2026-02-07T18:00:00" -z "America/New_York"
```

User: "Remind me via WhatsApp in 30 min to check the oven"
```bash
bash {baseDir}/scripts/nohup-reminder.sh add "Check the oven!" --target +15551234567 -t 30m --channel whatsapp
```

User: "What reminders do I have?"
```bash
bash {baseDir}/scripts/nohup-reminder.sh list
```

User: "Cancel reminder #3"
```bash
bash {baseDir}/scripts/nohup-reminder.sh remove 3
```

User: "Cancel reminders 1 and 4"
```bash
bash {baseDir}/scripts/nohup-reminder.sh remove 1 4
```

User: "Clear all my reminders"
```bash
bash {baseDir}/scripts/nohup-reminder.sh remove --all
```

---

## Rules

1. **Compose the delivery text yourself at creation time.** No LLM runs when it fires.
2. Text must make sense to the user out of context.
3. Confirm with **one short word/phrase** — e.g. "Will do", "Will remind you", "Got it", in future tense. Not "Done", "Added", "Created", "Reminder X is set for Y". No IDs, no times, no details.
4. To change: remove old, then add new.

## [Additional Markdown]

### README.md

# quick-reminders (OpenClaw Skill)

Zero-LLM one-shot reminders delivered via `openclaw message send`. The agent composes the reminder text **at creation time**; at fire time a background process sends it with no LLM invocation — zero tokens consumed on delivery.

Uses `nohup sleep` under the hood, so it's lightweight and doesn't require external schedulers.

Recommended for short-horizon reminders (typically under 48 hours).

---

## Requirements

* `jq` — install via `brew install jq` (macOS) or your package manager
* `openclaw` CLI in PATH (ships with any OpenClaw install)

---

## How it works

1. User asks: "Remind me to X in Y minutes."
2. Agent composes a natural-language reminder message and calls the CLI script.
3. The script spawns a detached `nohup sleep <seconds> && openclaw message send ...` process.
4. When the timer fires, the message is delivered and the reminder auto-cleans from the tracking file.

All state is stored in `./reminders.json` (workspace root) — one JSON array of active reminders with IDs, PIDs, text, and fire times.

---

## Setup

Add your preferred delivery channel and target to `TOOLS.md` so the agent knows where to send reminders without asking:

```markdown
## Reminders
- Delivery target (Telegram): 268203409
```

Replace the channel name and ID with your own (e.g. WhatsApp E.164 number, Discord channel ID). The agent reads this at reminder creation time and passes it to `--target` and `--channel` automatically.

---

## CLI usage

```bash
# Set a reminder (relative time)
bash ./skills/quick-reminders/scripts/nohup-reminder.sh add "Call John back!" --target <chat_id> -t 2h

# Set a reminder (absolute time with timezone)
bash ./skills/quick-reminders/scripts/nohup-reminder.sh add "Pick up the package" --target <chat_id> -t "2026-02-07T18:00:00" -z "America/New_York"

# Set a reminder via WhatsApp
bash ./skills/quick-reminders/scripts/nohup-reminder.sh add "Check the oven!" --target +15551234567 -t 30m --channel whatsapp

# List active reminders
bash ./skills/quick-reminders/scripts/nohup-reminder.sh list

# Cancel by ID
bash ./skills/quick-reminders/scripts/nohup-reminder.sh remove 3

# Cancel multiple
bash ./skills/quick-reminders/scripts/nohup-reminder.sh remove 1 4

# Cancel all
bash ./skills/quick-reminders/scripts/nohup-reminder.sh remove --all

# Help
bash ./skills/quick-reminders/scripts/nohup-reminder.sh help
```

### Flags

| Flag | Used with | Description |
|------|-----------|-------------|
| `--target ID` | `add` | Delivery target (e.g. Telegram chat ID, WhatsApp E.164, Discord channel). Required. |
| `-t TIME` | `add` | When to fire. Relative (`30s`, `20m`, `2h`, `1d`, `1h30m`) or absolute ISO-8601. Required. |
| `--channel CH` | `add` | Delivery channel (default: `telegram`). E.g. `whatsapp`, `discord`, `signal`. Optional. |
| `-z TZ` | `add` | IANA timezone for naive absolute times (default: system local). Optional. |
| `--all` | `remove` | Cancel all active reminders. |

---

## Security & data access

### What the skill needs and why

| Data | Purpose | Source |
|------|---------|--------|
| **Delivery target** (e.g. Telegram chat ID) | Passed to `openclaw message send --target` so the reminder reaches the right chat. | Read from `TOOLS.md` (§ Reminders) at creation time; if missing, the agent falls back to `session_status` tool's `deliveryContext.to` and saves it to `TOOLS.md` for future use. |
| **Delivery channel** (e.g. `telegram`) | Passed to `openclaw message send --channel` to route through the correct messaging channel. | Defaults to `telegram`; overridden via `--channel` flag when the user requests a different channel. |
| **Reminder text** | The exact message delivered to the user at fire time. | Composed by the agent at creation time; stored in a temp file (`/tmp/oclaw-rem-<key>-<id>.msg`, mode 0600) until delivery, then deleted. |

### What it reads and writes

| Path | Access | Why |
|------|--------|-----|
| `TOOLS.md` | Read (always), write (once, if delivery target missing) | Reads the delivery target. Writes it once if discovered from session context — so it doesn't need to be looked up again. |
| `./reminders.json` | Read/write | Tracks active reminders (ID, PID, text, fire time). Auto-pruned on every operation. |
| `/tmp/oclaw-rem-<key>-<id>.msg` | Write (create), read (at fire), delete (after fire or cancel) | Holds reminder text as a plain file to avoid shell quoting issues in the background process. |

### Credentials

The skill itself declares **no API keys or tokens**. Message delivery is handled entirely by the `openclaw` CLI, which uses whatever authentication and channel credentials are already configured in your OpenClaw instance. The skill does not read, store, or transmit any credentials directly.

### Background processes

Each reminder spawns **one detached `nohup` process** that sleeps for the specified duration, then calls `openclaw message send` and self-removes from `reminders.json`. These processes:
- Run under the same user as the OpenClaw gateway.
- Are visible via standard process tools (`ps`, Activity Monitor).
- Are killed and cleaned up when cancelled via `remove`.
- Do **not** survive machine reboots.

### Model invocation

`disable-model-invocation` is **not set** — the agent can create reminders autonomously from natural conversation (e.g. "remind me in 20 min"). This is intentional for a personal assistant workflow. If you prefer explicit-only invocation, add `disable-model-invocation: true` to the SKILL.md frontmatter; the skill will then only respond to the `/quick-reminders` slash command.

---

## Limitations

* **Does not survive machine reboot.** The reminder is a background `sleep` process — if the machine restarts, pending reminders are lost.
* **Best for < 48 hours.** For longer-horizon reminders, use a calendar event with a notification or openclaw cron instead.
* **Gateway must be running** at fire time for `openclaw message send` to deliver.
* **Best-effort delivery** — no delivery receipt or retry on failure.
* **Auto-cleanup after fire attempt** — reminder metadata is removed after scheduled execution even if delivery fails.

---

## Notes

* **Channel-agnostic** — defaults to Telegram but works with any channel supported by `openclaw message send` (WhatsApp, Discord, Slack, Signal, iMessage, etc.). Pass `--channel <name>` to override.
* The script is BSD/GNU portable — handles both macOS (`date -j`) and Linux (`date -d`) date parsing.
* Fired reminders self-clean: the runner script calls `remove <id>` after delivery, so the tracking file stays tidy.
* Temp files (`/tmp/oclaw-rem-<workspace-key>-<id>.msg` - holds the reminder text as a plain file to avoid quoting nightmares) are cleaned up on both fire and manual removal.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lstpsche",
  "slug": "quick-reminders",
  "displayName": "Quick Reminders",
  "latest": {
    "version": "1.1.4",
    "publishedAt": 1770770097854,
    "commit": "https://github.com/openclaw/skills/commit/3685d760f49e09472d9a376342f4071feb3af910"
  },
  "history": [
    {
      "version": "1.1.2",
      "publishedAt": 1770767529171,
      "commit": "https://github.com/openclaw/skills/commit/26050c13fcda57fc35dd482852d29741fbf16c8b"
    },
    {
      "version": "1.1.1",
      "publishedAt": 1770495072244,
      "commit": "https://github.com/openclaw/skills/commit/bedcdc3445a39fe9f40d4816256cfb49816e48e3"
    }
  ]
}
```

### scripts/nohup-reminder.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# --- config (env overrides) ---
REMINDERS_JSON="${REMINDERS_JSON:-$(pwd)/reminders.json}"
REMINDER_TARGET="${REMINDER_TARGET:-}"
SCRIPT_PATH="$(cd "$(dirname "$0")" && pwd)/$(basename "$0")"
LOCK_DIR="${REMINDERS_LOCK_DIR:-${REMINDERS_JSON}.lock}"
LOCK_HELD=0
WORKSPACE_KEY="$(printf '%s' "$REMINDERS_JSON" | cksum | awk '{print $1}')"

die() { echo "error: $*" >&2; exit 2; }

check_deps() {
  command -v jq >/dev/null 2>&1 || die "jq not found (brew install jq)"
  command -v openclaw >/dev/null 2>&1 || die "openclaw not found in PATH"
}

ensure_json() { [[ -f "$REMINDERS_JSON" ]] || echo '[]' > "$REMINDERS_JSON"; }

acquire_lock() {
  local attempts=0 max_attempts=200
  while ! mkdir "$LOCK_DIR" 2>/dev/null; do
    attempts=$((attempts + 1))
    (( attempts < max_attempts )) || die "timed out waiting for lock: $LOCK_DIR"
    sleep 0.05
  done
  LOCK_HELD=1
  trap 'release_lock' EXIT INT TERM
}

release_lock() {
  if (( LOCK_HELD )); then
    rmdir "$LOCK_DIR" 2>/dev/null || true
    LOCK_HELD=0
  fi
  trap - EXIT INT TERM
}

write_json() {
  local tmp_json
  tmp_json=$(mktemp "${REMINDERS_JSON}.tmp.XXXXXX")
  if ! jq "$@" "$REMINDERS_JSON" > "$tmp_json"; then
    rm -f "$tmp_json"
    die "failed to update reminders store"
  fi
  mv "$tmp_json" "$REMINDERS_JSON"
}

# --- date helpers (BSD/GNU portable) ---
if date -j -f "%Y" "2000" "+%s" >/dev/null 2>&1; then _BSD=1; else _BSD=0; fi

_epoch_to_iso() {
  (( _BSD )) && date -r "$1" "+%Y-%m-%dT%H:%M:%S%z" || date -d "@$1" "+%Y-%m-%dT%H:%M:%S%z"
}

_parse_abs_to_epoch() {
  local str="${1/ /T}" tz="$2" has_tz=0 epoch

  # Normalize timezone markers
  if [[ "$str" =~ ^(.+[0-9])([+-])([0-9]{2}):([0-9]{2})$ ]]; then
    has_tz=1
    (( _BSD )) && str="${BASH_REMATCH[1]}${BASH_REMATCH[2]}${BASH_REMATCH[3]}${BASH_REMATCH[4]}"
  elif [[ "$str" =~ [+-][0-9]{4}$ ]]; then
    has_tz=1
  elif [[ "$str" =~ Z$ ]]; then
    has_tz=1
    (( _BSD )) && str="${str%Z}+0000"
  fi

  local use_tz=""
  [[ -n "$tz" && $has_tz -eq 0 ]] && use_tz="$tz"

  if (( _BSD )); then
    local fmts
    (( has_tz )) && fmts=("%Y-%m-%dT%H:%M:%S%z" "%Y-%m-%dT%H:%M%z") \
                 || fmts=("%Y-%m-%dT%H:%M:%S" "%Y-%m-%dT%H:%M")
    for fmt in "${fmts[@]}"; do
      if [[ -n "$use_tz" ]]; then
        epoch=$(TZ="$use_tz" date -j -f "$fmt" "$str" "+%s" 2>/dev/null) && { echo "$epoch"; return 0; }
      else
        epoch=$(date -j -f "$fmt" "$str" "+%s" 2>/dev/null) && { echo "$epoch"; return 0; }
      fi
    done
  else
    if [[ -n "$use_tz" ]]; then
      epoch=$(TZ="$use_tz" date -d "$str" "+%s" 2>/dev/null) && { echo "$epoch"; return 0; }
    else
      epoch=$(date -d "$str" "+%s" 2>/dev/null) && { echo "$epoch"; return 0; }
    fi
  fi
  return 1
}

# --- time parsing (sets DELAY_SECS, FIRES_AT) ---
parse_time() {
  local input="$1" tz="${2:-}" now
  now=$(date +%s)

  # Relative: 30s, 20m, 2h, 1d, 1h30m, 2d12h
  if [[ "$input" =~ ^[0-9] && "$input" =~ [smhd]$ && ! "$input" =~ [^0-9smhd] ]]; then
    local total=0 tmp="$input"
    while [[ "$tmp" =~ ^([0-9]+)([smhd])(.*)$ ]]; do
      local n="${BASH_REMATCH[1]}" u="${BASH_REMATCH[2]}"
      tmp="${BASH_REMATCH[3]}"
      case "$u" in
        s) total=$((total + n)) ;; m) total=$((total + n * 60)) ;;
        h) total=$((total + n * 3600)) ;; d) total=$((total + n * 86400)) ;;
      esac
    done
    [[ $total -gt 0 ]] || die "duration must be positive"
    DELAY_SECS=$total
    FIRES_AT=$(_epoch_to_iso $((now + total)))
    return 0
  fi

  # Absolute ISO-8601
  local target_epoch
  target_epoch=$(_parse_abs_to_epoch "$input" "$tz") \
    || die "unrecognized time format (use relative like 2h or ISO-8601)"
  local delta=$((target_epoch - now))
  [[ $delta -gt 0 ]] || die "time is in the past"
  DELAY_SECS=$delta
  FIRES_AT=$(_epoch_to_iso "$target_epoch")
}

prune() {
  local now_epoch
  now_epoch=$(date +%s)
  write_json --argjson now "$now_epoch" '[.[] | select((.fires_epoch // 0) > $now)]'
}

# --- usage ---
usage() {
  cat <<'EOF'
nohup-reminder — one-shot reminders via nohup sleep + openclaw message send

Env:
  REMINDERS_JSON   tracking file      (default: ./reminders.json)

Commands:
  add "text" --target ID -t TIME [--channel CH] [-z TZ]    set a reminder
  list                                       show active reminders
  remove ID [ID ...]                         cancel reminders
  remove --all                               cancel all reminders
  help                                       this message

TIME formats:
  Relative:  30s  20m  2h  1d  1h30m  2d12h
  Absolute:  2026-02-07T16:00:00+03:00
             2026-02-07T16:00:00         (uses -z or local tz)
             2026-02-07 16:00
EOF
}

usage_add() {
  cat <<'EOF'
nohup-reminder add — set a one-shot reminder

Usage:  add "Reminder text" --target ID -t TIME [--channel CH] [-z TIMEZONE]

  "text"         exact message delivered to user (first positional arg, required)
  --target ID    delivery target, e.g. Telegram chat ID (required)
  -t TIME        when to fire: relative (20m, 2h) or ISO-8601 (required)
  --channel CH   delivery channel (default: telegram)
  -z TZ          IANA timezone for naive absolute times (default: system local)

Examples:
  add "Call John back!" -t 2h
  add "Doctor appointment now" -t "2026-02-07T15:00:00" -z "Europe/Minsk"
  add "Take a break!" -t 1h30m
EOF
}

usage_remove() {
  cat <<'EOF'
nohup-reminder remove — cancel pending reminders

Usage:
  remove ID [ID ...]     cancel one or more reminders by ID
  remove --all           cancel all active reminders

ID is the numeric identifier shown by `list`.
EOF
}

# --- commands ---
cmd_add() {
  for arg in "$@"; do [[ "$arg" == "--help" || "$arg" == "-h" ]] && { usage_add; exit 0; }; done

  local text="" time_str="" tz_str="" channel="telegram"
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --target) shift; REMINDER_TARGET="${1:-}"; [[ -n "$REMINDER_TARGET" ]] || die "--target requires a value" ;;
      --channel) shift; channel="${1:-}"; [[ -n "$channel" ]] || die "--channel requires a value" ;;
      -t) shift; time_str="${1:-}"; [[ -n "$time_str" ]] || die "-t requires a value" ;;
      -z) shift; tz_str="${1:-}"; [[ -n "$tz_str" ]] || die "-z requires a value" ;;
      -*) die "unknown flag: $1" ;;
      *)  [[ -z "$text" ]] && text="$1" || die "unexpected arg: $1" ;;
    esac
    shift
  done

  [[ -n "$text" ]] || die "reminder text required (first positional arg)"
  [[ -n "$REMINDER_TARGET" ]] || die "--target required (Telegram chat ID); see TOOLS.md § Reminders"
  [[ -n "$time_str" ]] || die "-t TIME required"

  parse_time "$time_str" "$tz_str"
  prune

  local id fires_epoch msg_file
  id=$(( $(jq -r 'map(.id) | max // 0' "$REMINDERS_JSON") + 1 ))
  fires_epoch=$(( $(date +%s) + DELAY_SECS ))
  msg_file="/tmp/oclaw-rem-${WORKSPACE_KEY}-${id}.msg"

  (umask 077; printf '%s' "$text" > "$msg_file")

  # Launch detached worker; message text is read from file at fire time.
  nohup bash -c '
    delay="$1"
    channel="$2"
    target="$3"
    msg_file="$4"
    script_path="$5"
    reminder_id="$6"
    reminders_json="$7"

    sleep "$delay"
    openclaw message send --channel "$channel" --target "$target" --message "$(cat "$msg_file")" || true
    REMINDERS_JSON="$reminders_json" "$script_path" remove "$reminder_id" 2>/dev/null || true
  ' _ "$DELAY_SECS" "$channel" "$REMINDER_TARGET" "$msg_file" "$SCRIPT_PATH" "$id" "$REMINDERS_JSON" > /dev/null 2>&1 &
  local pid=$!
  disown "$pid" 2>/dev/null || true

  write_json --argjson id "$id" --argjson pid "$pid" --arg text "$text" \
    --arg fires_at "$FIRES_AT" --argjson fires_epoch "$fires_epoch" \
    --arg created_at "$(date +%Y-%m-%dT%H:%M:%S%z)" --arg msg_file "$msg_file" \
    '. + [{id: $id, pid: $pid, text: $text, fires_at: $fires_at, fires_epoch: $fires_epoch, created_at: $created_at, msg_file: $msg_file}]'

  echo "ok: reminder #${id} set for ${FIRES_AT}"
}

cmd_list() {
  prune
  if [[ $(jq 'length' "$REMINDERS_JSON") -eq 0 ]]; then
    echo "No active reminders."
  else
    jq -r '.[] | "#\(.id) | \(.fires_at) | \(.text)"' "$REMINDERS_JSON"
  fi
}

_kill_one() {
  local id="$1" pid msg_file
  pid=$(jq -r --argjson id "$id" '.[] | select(.id == $id) | (.pid // empty)' "$REMINDERS_JSON")
  msg_file=$(jq -r --argjson id "$id" '.[] | select(.id == $id) | (.msg_file // empty)' "$REMINDERS_JSON")
  [[ -n "$pid" ]] || { echo "warning: reminder #${id} not found" >&2; return 1; }
  [[ "$pid" =~ ^[0-9]+$ ]] && kill "$pid" 2>/dev/null || true
  if [[ -n "$msg_file" ]]; then
    rm -f "$msg_file"
  else
    rm -f "/tmp/oclaw-rem-${WORKSPACE_KEY}-${id}.msg" "/tmp/oclaw-rem-${id}.msg"
  fi
  write_json --argjson id "$id" '[.[] | select(.id != $id)]'
  echo "ok: reminder #${id} canceled"
}

cmd_remove() {
  [[ $# -ge 1 ]] || die "usage: remove ID [ID ...] | --all"
  [[ "$1" == "--help" || "$1" == "-h" ]] && { usage_remove; exit 0; }

  if [[ "$1" == "--all" ]]; then
    prune
    local ids
    ids=$(jq -r '.[].id' "$REMINDERS_JSON")
    [[ -n "$ids" ]] || { echo "No active reminders."; return; }
    for id in $ids; do _kill_one "$id"; done
    return
  fi

  for id in "$@"; do
    [[ "$id" =~ ^[0-9]+$ ]] || die "ID must be an integer: $id"
    _kill_one "$id"
  done
}

# --- main ---
main() {
  check_deps
  ensure_json

  if [[ $# -eq 0 || "$1" == "help" || "$1" == "-h" || "$1" == "--help" ]]; then
    usage; exit 0
  fi

  local cmd="$1"; shift
  case "$cmd" in
    add)    acquire_lock; cmd_add "$@"; release_lock ;;
    list)   acquire_lock; cmd_list "$@"; release_lock ;;
    remove) acquire_lock; cmd_remove "$@"; release_lock ;;
    *)      die "unknown command: $cmd (try: help)" ;;
  esac
}

main "$@"
```

