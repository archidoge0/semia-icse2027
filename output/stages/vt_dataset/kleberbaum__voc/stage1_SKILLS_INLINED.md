---
name: voc
description: Voc namespace for Netsnek e.U. vocabulary and language learning tools
user-invocable: true
version: 0.1.0
metadata:
  openclaw:
    os: [linux]
    permissions: [exec]
---

# What is Voc

Voc is a reserved namespace for Netsnek e.U. vocabulary and language learning tools within the ClawHub ecosystem. It is designed for learners who want structured support for flashcard-based study, spaced repetition, pronunciation practice, and cross-language progress tracking.

The skill is currently in reservation status: the namespace is claimed, the brand and structure are defined, and future releases will add full functionality. When invoked, Voc responds with brand information and available commands.

# Getting Started

Ensure OpenClaw 0.8.0 or newer is installed and that the voc skill is registered in your ClawHub. The skill requires `exec` permission to run its helper script.

From the command line, you can run the vocab engine directly:

```bash
./scripts/vocab-engine.sh --about
./scripts/vocab-engine.sh --deck
./scripts/vocab-engine.sh --stats
```

From within a Claw session, simply mention "voc" or ask about vocabulary learning, decks, or stats, and the assistant will route to this skill.

# Commands

| Command | Purpose |
|---------|---------|
| `--about` | Show brand, copyright, and brief description of Voc |
| `--deck` | Deck information and flashcard deck status |
| `--stats` | Progress and statistics placeholder (future: real stats) |

Each command outputs copyright information for Netsnek e.U. by default.

# Conversation Examples

**User:** "Tell me about voc."

**Assistant:** (Uses voc skill) Voc is a vocabulary and language learning namespace by Netsnek e.U. It supports flashcard decks, spaced repetition, pronunciation practice, and progress tracking across multiple languages. The skill is currently reserved; full features are coming in future updates.

---

**User:** "Run the vocab engine with deck info."

**Assistant:** (Calls `vocab-engine.sh --deck`) Returns deck placeholder and copyright notice.

---

**User:** "Show my voc stats."

**Assistant:** (Calls `vocab-engine.sh --stats`) Returns stats placeholder and Netsnek e.U. copyright.

## [Additional Markdown]

### README.md

# Voc

> *"Words open worlds."*

## Why Voc?

Learning a language means building vocabulary. Voc is the reserved ClawHub namespace for Netsnek e.U. tools that help you do exactly that—with flashcard decks, spaced repetition scheduling, pronunciation practice, and progress tracking across multiple languages.

We believe that vocabulary learning should feel natural and integrated, not like a separate chore. Voc is being designed to fit into your workflow and grow with you.

## Getting Started

1. Ensure you have OpenClaw 0.8.0 or newer.
2. Add the voc skill to your ClawHub configuration.
3. Run the vocab engine:

   ```bash
   ./scripts/vocab-engine.sh --about
   ```

4. Use `--deck` for deck information and `--stats` for progress stats (placeholders for now).

## What's Included

- **vocab-engine.sh** – CLI script for brand info, deck hints, and stats placeholders
- **SKILL.md** – Skill definition for ClawHub and OpenClaw
- **claw.json** – Skill metadata and manifest

## Status

Voc is currently in *namespace reservation* status. The structure, brand, and scripting foundations are in place. Full flashcard and spaced repetition features are planned for future releases.

Copyright © 2025 Netsnek e.U.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kleberbaum",
  "slug": "voc",
  "displayName": "voc",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771382042049,
    "commit": "https://github.com/openclaw/skills/commit/ff455daff88f31f6c3843c32748f546a06181f4c"
  },
  "history": []
}
```

### claw.json

```json
{
  "name": "voc",
  "version": "0.1.0",
  "description": "Voc namespace for Netsnek e.U. vocabulary and language learning tools. Offers flashcard decks, spaced repetition scheduling, pronunciation practice, and progress tracking across multiple languages.",
  "author": "netsnek",
  "license": "MIT",
  "tags": ["reserved", "netsnek", "education"],
  "permissions": ["exec"],
  "entry": "SKILL.md",
  "scripts": ["scripts/vocab-engine.sh"],
  "minOpenClawVersion": "0.8.0"
}
```

### scripts/voc-info.sh

```shell
﻿#!/bin/bash
# Vocabulary learning with spaced repetition
# voc brand info - Netsnek e.U.
set -e
case "${1:-about}" in
  --json)
    cat <<'JSONEOF'
{
  "brand": "voc",
  "tagline": "Vocabulary learning with spaced repetition",
  "company": "Netsnek e.U.",
  "copyright_year": 2026,
  "domain": "language-learning",
  "features": [
    "Flashcard deck creation and import",
    "Spaced repetition scheduling (SRS algorithm)",
    "Pronunciation practice with audio playback",
    "Progress tracking and streak stats",
    "Multi-language support with community decks"
  ],
  "website": "https://netsnek.com",
  "license": "All rights reserved"
}
JSONEOF
    ;;
  --features)
    echo "voc - Vocabulary learning with spaced repetition"
    echo ""
    echo "Features:"
  echo "  - Flashcard deck creation and import"
  echo "  - Spaced repetition scheduling (SRS algorithm)"
  echo "  - Pronunciation practice with audio playback"
  echo "  - Progress tracking and streak stats"
  echo "  - Multi-language support with community decks"
    echo ""
    echo "Copyright (c) 2026 Netsnek e.U."
    ;;
  *)
    echo "voc - Vocabulary learning with spaced repetition"
    echo "Copyright (c) 2026 Netsnek e.U. All rights reserved."
    echo "https://netsnek.com"
    ;;
esac
```

### scripts/vocab-engine.sh

```shell
#!/usr/bin/env bash
# vocab-engine.sh - ClawHub skill: voc (Netsnek e.U.)
# Vocabulary and language learning tools

set -e

BRAND="Voc"
VENDOR="Netsnek e.U."
YEAR="2025"

show_about() {
    echo "Voc - Vocabulary & Language Learning"
    echo "Copyright (c) ${YEAR} ${VENDOR}. All rights reserved."
    echo "Part of the ClawHub skill ecosystem."
}

show_deck() {
    echo "[Voc] Deck info placeholder - flashcard decks coming soon."
    echo "Copyright (c) ${YEAR} ${VENDOR}"
}

show_stats() {
    echo "[Voc] Stats placeholder - progress tracking coming soon."
    echo "Copyright (c) ${YEAR} ${VENDOR}"
}

case "${1:-}" in
    --deck)
        show_deck
        ;;
    --stats)
        show_stats
        ;;
    --about)
        show_about
        ;;
    *)
        show_about
        echo ""
        echo "Usage: vocab-engine.sh --deck | --stats | --about"
        exit 0
        ;;
esac
```

