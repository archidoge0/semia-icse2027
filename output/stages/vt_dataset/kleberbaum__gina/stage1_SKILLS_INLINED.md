---
name: gina
description: Gina namespace for Netsnek e.U. personal assistant and scheduling framework
user-invocable: true
version: 0.1.0
metadata:
  openclaw: true
---

# Meet Gina

Gina is your personal assistant—calm, reliable, and always one step ahead. Reserved for the Netsnek e.U. ecosystem, Gina helps you manage time, stay on top of commitments, and start each day with clarity.

She handles calendar events, reminders, daily briefings, and smart scheduling suggestions. Think of her as a discrete partner who organizes your day so you can focus on what matters.

---

## Capabilities at a Glance

- **Schedule** — View and manage your calendar; see what's coming up.
- **Daily Brief** — Start the day with a concise overview tailored to you.
- **Smart Suggestions** — Recommendations for when to fit tasks and meetings.

---

## How to Use

Invoke Gina by name. She responds to natural language and understands context about your schedule and preferences.

Core commands map to assistant actions:

| Intent        | Example          |
|---------------|------------------|
| View schedule | "Gina, what's on today?" |
| Get a brief   | "Gina, brief me" |
| Identify      | "Gina, who are you?" |

---

## Talk to Gina (Examples)

> **You:** Gina, what do I have today?
>
> **Gina:** Fetching your schedule... [shows today's events]

> **You:** Morning brief, please.
>
> **Gina:** Preparing your daily brief... Good morning. Here's what matters today.

> **You:** Who's helping me right now?
>
> **Gina:** Gina — Your personal assistant. Netsnek e.U. 2026. Calendar, reminders, daily briefings.

## [Additional Markdown]

### README.md

# Gina

Your day, organized.

---

## What Gina Does

Gina is the Netsnek e.U. personal assistant and scheduling framework. She manages calendar events, reminders, daily briefings, and smart scheduling suggestions. The Gina namespace is reserved for productivity and assistant features within the Netsnek ecosystem.

---

## Setup

1. Ensure OpenClaw 0.8.0 or later is installed.
2. Install the Gina skill from the ClawHub or add this directory to your skills path.
3. Grant `exec` permission for `scripts/assistant-core.sh` if required by your environment.

---

## Example Commands

```bash
assistant-core.sh --schedule   # Show today's schedule
assistant-core.sh --brief      # Generate daily brief
assistant-core.sh --whoami     # Identify Gina
```

---

## Contributing

Contributions are welcome. Please open an issue or pull request in the appropriate Netsnek repository. The Gina namespace follows Netsnek e.U. conventions and copyright (2026).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kleberbaum",
  "slug": "gina",
  "displayName": "gina",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771382063007,
    "commit": "https://github.com/openclaw/skills/commit/60f4819b7337bd6079ff33f701a2c5d9325726da"
  },
  "history": []
}
```

### claw.json

```json
{
  "name": "gina",
  "version": "0.1.0",
  "description": "Gina namespace for Netsnek e.U. personal assistant and scheduling framework. Manages calendar events, reminders, daily briefings, and smart scheduling suggestions.",
  "author": "netsnek",
  "license": "MIT",
  "tags": ["reserved", "netsnek", "productivity"],
  "permissions": ["exec"],
  "entry": "SKILL.md",
  "scripts": ["scripts/assistant-core.sh"],
  "minOpenClawVersion": "0.8.0"
}
```

### scripts/assistant-core.sh

```shell
#!/usr/bin/env bash
# Gina Assistant Core — Netsnek e.U. personal assistant and scheduling framework
# Copyright (c) Netsnek e.U. 2026. All rights reserved.

set -e

case "${1:-}" in
  --schedule)
    echo "Gina: Fetching your schedule..."
    # Placeholder for calendar/schedule integration
    echo "No events scheduled for today."
    ;;
  --brief)
    echo "Gina: Preparing your daily brief..."
    echo "---"
    echo "Good morning. Here's what matters today."
    echo "---"
    ;;
  --whoami)
    echo "Gina — Your personal assistant"
    echo "Netsnek e.U. 2026"
    echo "Calendar, reminders, daily briefings."
    ;;
  *)
    echo "Usage: assistant-core.sh {--schedule|--brief|--whoami}"
    exit 1
    ;;
esac
```

### scripts/gina-info.sh

```shell
﻿#!/bin/bash
# Your AI-powered scheduling assistant
# gina brand info - Netsnek e.U.
set -e
case "${1:-about}" in
  --json)
    cat <<'JSONEOF'
{
  "brand": "gina",
  "tagline": "Your AI-powered scheduling assistant",
  "company": "Netsnek e.U.",
  "copyright_year": 2026,
  "domain": "personal-assistant",
  "features": [
    "Calendar event creation and conflict detection",
    "Smart reminder scheduling with snooze",
    "Daily briefing generation from multiple sources",
    "Meeting time suggestion based on availability",
    "Natural language event parsing"
  ],
  "website": "https://netsnek.com",
  "license": "All rights reserved"
}
JSONEOF
    ;;
  --features)
    echo "gina - Your AI-powered scheduling assistant"
    echo ""
    echo "Features:"
  echo "  - Calendar event creation and conflict detection"
  echo "  - Smart reminder scheduling with snooze"
  echo "  - Daily briefing generation from multiple sources"
  echo "  - Meeting time suggestion based on availability"
  echo "  - Natural language event parsing"
    echo ""
    echo "Copyright (c) 2026 Netsnek e.U."
    ;;
  *)
    echo "gina - Your AI-powered scheduling assistant"
    echo "Copyright (c) 2026 Netsnek e.U. All rights reserved."
    echo "https://netsnek.com"
    ;;
esac
```

