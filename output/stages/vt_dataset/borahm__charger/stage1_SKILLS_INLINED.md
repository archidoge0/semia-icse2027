---
name: charger
description: Check EV charger availability (favorites, nearby search) via Google Places.
metadata:
  clawdbot:
    config:
      requiredEnv:
        - GOOGLE_PLACES_API_KEY
      stateDirs:
        - config
        - .cache
---

# charger

Higher-level EV charger checker built on Google Places (New) EV charge data.

This skill includes a `bin/charger` CLI (Node.js) for checking charger availability.

## Setup

- Requirements:
  - Node.js 18+ (Clawdbot already has Node)
  - `GOOGLE_PLACES_API_KEY` (recommended in `~/.clawdbot/.env`)

- Put the CLI on your PATH (example):
  - `ln -sf "$(pwd)"/bin/charger /home/claw/clawd/bin/charger`

- Add a favorite:
  - `charger favorites add home --place-id <placeId>`

## Commands

- Check a favorite / place id / query:
  - `charger check home`
  - `charger check "Wien Energie Charging Station Liniengasse 2 1060 Wien"`

- Find nearby:
  - `charger nearby --lat 48.188472 --lng 16.348854 --radius 2000 --max 10`

## Notifications

The recommended pattern is:

1) `charger` (this skill) produces a clear `Any free: YES|NO` result.
2) A scheduled job (Gateway cron) runs a small helper that only prints output when it should notify.

### Helper script (what actually decides to notify)

This bundle includes `scripts/charger-notify.sh`.

What it does:
- Runs `charger check <target>`
- If `Any free: YES` **and** the last run was not `YES`, it prints a single notification line.
- Otherwise it prints **nothing**.

So: **no output = no notification**.

State:
- Stores last state in `~/.cache/charger-notify/<target>.state` so it only notifies on the change `NO/UNKNOWN → YES`.

Usage:
- `bash scripts/charger-notify.sh home`

Example notification output:
- `EV charger available: Tanke Wien Energie Charging Station — Amtshausgasse 9, 1050 Wien, Austria — 1/2 available (OOS 0) (updated 2026-01-21T21:05:00Z)`

### Typical cron schedule (how you actually get Telegram pings)

Cron is the scheduler. It runs the helper script on a timer and sends you whatever the script prints.
Because the helper prints **only when it becomes available**, you only get messages when it matters.

Check every 10 minutes:
- `*/10 * * * *`

If you want me to wire this into Clawdbot Gateway cron (so you get Telegram pings), tell me:
- target (`home`)
- interval (every 5/10/20 min)
- quiet hours (optional)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "borahm",
  "slug": "charger",
  "displayName": "check charger availbility",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769031640103,
    "commit": "https://github.com/clawdbot/skills/commit/f5851c24badf1176f5f9edac1aa2dbb52e67121a"
  },
  "history": []
}
```

### scripts/charger-notify.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# charger-notify.sh
#
# Prints a notification message ONLY when availability flips from NO/UNKNOWN -> YES.
# Keeps state in ~/.cache/charger-notify/<target>.state
#
# Usage:
#   bash charger-notify.sh <favorite|place-id|query>

if [[ $# -lt 1 || "$1" == "-h" || "$1" == "--help" ]]; then
  cat >&2 <<'EOF'
Usage:
  charger-notify.sh <favorite|place-id|query>

Behavior:
- Runs `charger check <target>`
- If it detects `Any free: YES` and last state was not YES, prints a one-line notification.
- Otherwise prints nothing.

State:
- ~/.cache/charger-notify/<target>.state
EOF
  exit 2
fi

target="$1"

export PATH="/home/claw/clawd/bin:$PATH"

cache_dir="${HOME}/.cache/charger-notify"
mkdir -p "$cache_dir"

safe_target="${target//[^a-zA-Z0-9_.-]/_}"
state_file="$cache_dir/${safe_target}.state"

last=""
if [[ -f "$state_file" ]]; then
  last="$(cat "$state_file" 2>/dev/null || true)"
fi

out="$(charger check "$target" 2>&1 || true)"

# Detect current availability.
current="UNKNOWN"
if echo "$out" | grep -q "^\- Any free: YES$"; then
  current="YES"
elif echo "$out" | grep -q "^\- Any free: NO$"; then
  current="NO"
fi

# Always record current state (so UNKNOWN doesn't spam, but still updates).
echo "$current" > "$state_file"

if [[ "$current" == "YES" && "$last" != "YES" ]]; then
  # Pull details from charger output.
  name="$(echo "$out" | head -n 1)"
  address="$(echo "$out" | sed -n 's/^\- Address: //p' | head -n 1)"
  availability="$(echo "$out" | sed -n 's/^\- Availability: //p' | head -n 1)"
  updated="$(echo "$out" | sed -n 's/^\- Updated: //p' | head -n 1)"

  msg="EV charger available: ${name}"
  if [[ -n "$address" ]]; then
    msg+=" — ${address}"
  fi
  if [[ -n "$availability" ]]; then
    msg+=" — ${availability}"
  fi
  if [[ -n "$updated" ]]; then
    msg+=" (updated ${updated})"
  fi

  echo "$msg"
fi
```

