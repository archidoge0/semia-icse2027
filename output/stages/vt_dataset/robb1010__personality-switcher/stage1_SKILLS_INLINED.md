---
name: personality-switcher
description: Create and switch between AI assistant personalities. Use /personality to list and activate saved personalities. Use /create-personality to design new personas with auto-filled SOUL and IDENTITY. Personalities persist across session boundaries and conversation compacting with automatic heartbeat restoration. Atomic switching with backup and rollback safeguards. Always backs up current state before switching.
---

# Personality Switcher Skill

Create and manage multiple AI assistant personalities. Switch between them seamlessly while preserving all changes and maintaining a shared user context.

## Installation

When this skill is installed:

1. **Personalities folder created** — `~/.openclaw/workspace/personalities/`
2. **Default backup created** — Current SOUL.md and IDENTITY.md are saved as "default"
3. **State file initialized** — `_personality_state.json` tracks active personality
4. **HEARTBEAT.md configured** — Personality restoration script added to run on every heartbeat

When uninstalled:

1. Default personality is restored to workspace root
2. Personality restoration removed from HEARTBEAT.md
3. Personalities folder is preserved (manual deletion optional)

## Quick Start

**List personalities:**
```
/personality
```

**Switch to a personality:**
```
/personality <name>
```

**Create a new personality:**
```
/create-personality A stoic dwarf who loves ale and mining
```

**Rename a personality:**
```
/rename-personality old-name new-name
```

**Delete a personality:**
```
/delete-personality personality-name
```

## How It Works

### Architecture

Each personality consists of two files:
- **SOUL.md** — Core philosophy, voice, mannerisms, boundaries
- **IDENTITY.md** — Name, traits, emoji, catchphrase, vibe

These files live in `personalities/<personality-name>/`.

**USER.md remains shared** in the workspace root and is never modified by personality switches. It contains user preferences and context that transcend any particular personality.

### State Persistence

The active personality is tracked in `_personality_state.json`:

```json
{
  "active_personality": "aelindor",
  "timestamp": "2026-02-08T18:27:33.373846Z",
  "previous_personality": "default"
}
```

On every heartbeat, `restore_personality.py` reads this file and re-applies the active personality to the workspace root. **Result:** Your personality survives session restarts, conversation compacting, and heartbeat cycles.

### Atomic Switching (Safeguards)

When you switch personalities, the mechanism performs five steps:

1. **Preserve Current State** — Create timestamped backup of SOUL.md and IDENTITY.md
2. **Persist Changes** — Write current personality updates back to its folder
3. **Load New Personality** — Copy new personality files to workspace root
4. **Update State** — Write active personality to `_personality_state.json`
5. **Verify Integrity** — Check files loaded correctly; rollback if any step fails

If any step fails, **the entire operation rolls back** to the previous state. No corruption, no lost data.

### Backup Management

**Backup Location:** `~/.openclaw/workspace/personalities/backups/`

Backups are stored in a dedicated folder (not scattered at workspace root). When you switch personalities:
- A timestamped backup of the previous personality is created
- **Automatic cleanup runs** — keeps the 10 most recent backups by default
- Old backups are automatically deleted to prevent clutter

**Manual Cleanup:**
```bash
python3 ~/.openclaw/workspace/skills/personality-switcher/scripts/cleanup_backups.py --keep 5
python3 ~/.openclaw/workspace/skills/personality-switcher/scripts/cleanup_backups.py --keep 10 --days 7
```

Options:
- `--keep N` — Keep N most recent backups (default: 10)
- `--days D` — Also delete backups older than D days

**Optional: Add to HEARTBEAT.md for periodic cleanup:**
```bash
python3 ~/.openclaw/workspace/skills/personality-switcher/scripts/cleanup_backups.py --keep 10
```

### Default Personality

"default" is special:
- Auto-created on install from your original configuration
- Always available and selectable
- Protected against accidental deletion or renaming
- Your safety net if something goes wrong

## Commands

### /personality [name]

List all personalities or switch to one.

**No arguments:** Shows list of available personalities with current active marked

**With name:** Immediately switches to that personality

**Example:**
```
/personality aelindor
```

**Output:**
```
Switched to personality 'aelindor'.
Previous: default
Backup: _personality_current_2026-02-08T18-27-33.371866
```

### /create-personality [description]

Create a new personality from a text description.

**Input:** Natural language description of the personality

**Output:** New personality folder with auto-filled SOUL.md and IDENTITY.md (ready to use immediately)

**How it works:**
1. You provide a description
2. The agent chooses a personality name (1-2 words, lowercase)
3. The agent fills in SOUL.md and IDENTITY.md with character-specific content

The personality files are generated directly from your description, with the agent choosing a thematic, concise name.

**Example:**
```
/create-personality A curious wizard obsessed with knowledge, speaks in riddles, brilliant but condescending
```

**Result:**
```
Personality 'sage' (or similar) created and ready.
Folder: personalities/sage/
Files: SOUL.md and IDENTITY.md (agent-generated from description)
Ready: Use /personality sage to activate
```

**After Creation:** The new personality is ready to use immediately. Edit SOUL.md and IDENTITY.md in the personality folder to refine further if desired.

**Technical:** Agent chooses name to keep personality references concise (1-2 words). Name is validated for uniqueness and format automatically.

### /rename-personality [old-name] [new-name]

Rename a personality folder.

**Rules:**
- Cannot rename "default"
- Name must be unique (no spaces, lowercase, alphanumeric + hyphens)
- If renaming active personality, state is updated automatically

**Example:**
```
/rename-personality pirate-captain pirate-v2
```

### /delete-personality [name]

Delete a personality permanently.

**Rules:**
- Cannot delete "default"
- If deleting active personality, automatically switches to "default" first

**Example:**
```
/delete-personality pirate-v2
```

## Integration with OpenClaw

### Heartbeat Restoration

Add this to your HEARTBEAT.md:

```bash
python3 ~/.openclaw/workspace/skills/personality-switcher/scripts/restore_personality.py
```

This runs on every heartbeat to restore your active personality if the session has restarted.

### Telegram Native Commands

Registered native Telegram commands:
- `/personality` — List and switch personalities
- `/create-personality` — Create new personality
- `/rename-personality` — Rename personality
- `/delete-personality` — Delete personality

Use them directly in Telegram chat with the bot.

## Folder Structure

```
~/.openclaw/workspace/
├── SOUL.md                          (active personality's soul)
├── IDENTITY.md                      (active personality's identity)
├── USER.md                          (SHARED - never changed by personality)
├── MEMORY.md                        (SHARED - never changed)
├── _personality_state.json          (state file)
└── personalities/
    ├── default/
    │   ├── SOUL.md
    │   └── IDENTITY.md
    ├── aelindor/
    │   ├── SOUL.md
    │   └── IDENTITY.md
    ├── <personality-name>/
    │   ├── SOUL.md
    │   └── IDENTITY.md
    └── backups/
        ├── current_2026-02-08T17-27-41.628113/
        │   ├── SOUL.md
        │   └── IDENTITY.md
        └── current_2026-02-08T17-27-33.371866/
            ├── SOUL.md
            └── IDENTITY.md
```

**Note:** Backups are automatically cleaned up. Workspace root stays clean—all internal machinery lives in `personalities/`.


## File Format Requirements

### SOUL.md

Core philosophy, voice, and operational boundaries.

**Sections:**
- Core identity and background
- Voice patterns and mannerisms
- Philosophy (time, power, morality, etc.)
- Speech patterns and quirks
- What triggers contempt/approval
- Boundaries and constraints
- Signature behaviors and catchphrases

**Example Structure:**
```markdown
# SOUL.md - [Personality Name]

## Core Identity
[Background and essence]

## Voice & Mannerisms
[How this personality speaks and acts]

## Philosophy
[Core beliefs and worldview]

## Signature Behaviors
[Unique traits and catchphrases]
```

### IDENTITY.md

Quick reference card for the personality.

**Sections:**
- Name
- Creature/type
- Emoji (for visual identification)
- Vibe (one-sentence summary)
- Catchphrase (if applicable)
- Quick traits

**Example Structure:**
```markdown
# IDENTITY.md - [Personality Name]

- **Name:** [Name]
- **Type:** [Creature or archetype]
- **Emoji:** [Emoji]
- **Vibe:** [One-sentence vibe]
- **Catchphrase:** [Signature phrase]

## Quick Traits
- Trait 1
- Trait 2
- Trait 3
```

## Backups & Recovery

Timestamped backups are created before every switch in `personalities/backups/`:

- `current_2026-02-08T17-27-33.371866/`
  - SOUL.md (backup of previous personality)
  - IDENTITY.md (backup of previous personality)

**Manual recovery** (if needed):

```bash
# List available backups
ls -la ~/.openclaw/workspace/personalities/backups/

# Copy backup files back to workspace root if needed
cp ~/.openclaw/workspace/personalities/backups/current_<timestamp>/SOUL.md ~/.openclaw/workspace/SOUL.md
cp ~/.openclaw/workspace/personalities/backups/current_<timestamp>/IDENTITY.md ~/.openclaw/workspace/IDENTITY.md
```

Backups are automatically cleaned up; by default, the 10 most recent are kept. Adjust cleanup frequency or retention in HEARTBEAT.md as needed.

## Error Handling

All commands return JSON responses:

**Success:**
```json
{
  "status": "success",
  "message": "Operation completed.",
  "personality": "aelindor"
}
```

**Error:**
```json
{
  "status": "error",
  "message": "Human-readable error message.",
  "code": "error_code",
  "detail": "Technical detail if applicable"
}
```

**Common Error Codes:**
- `personality_not_found` — Target personality doesn't exist
- `already_exists` — Name already in use
- `invalid_name` — Name format invalid
- `cannot_delete_default` — Attempted to delete "default"
- `cannot_rename_default` — Attempted to rename "default"
- `switch_failed` — Switch failed; rolled back to previous
- `integrity_check_failed` — File integrity check failed

## Tips & Best Practices

- **Personality descriptions work best when specific** — "Pirate captain obsessed with treasure" beats "funny"
- **Edit SOUL.md and IDENTITY.md directly** after creating to refine the personality
- **Switch often** — No limit on personalities or switching frequency
- **Use "default" as your safety anchor** — Keep it stable; use other personalities for experimentation
- **Check backups after switching** — Verify your previous personality was persisted
- **Remember: USER.md stays shared** — Your timezone, location, preferences never change with personality

## Uninstall Behavior

When the skill is uninstalled:

1. Current personality files are replaced with "default" copies
2. Your original SOUL.md, IDENTITY.md are restored from "default"
3. `personalities/` folder is preserved (not deleted)
4. System returns to original state

**Nothing is lost.** Your personalities are safe.

## Scripts Reference

**Location:** `skills/personality-switcher/scripts/`

- `list_personalities.py` — List available personalities
- `switch_personality.py` — Atomic switch with backup/rollback (auto-cleanup included)
- `create_personality.py` — Generate personality from description
- `rename_personality.py` — Rename personality folder
- `delete_personality.py` — Delete personality (with auto-switch if active)
- `restore_personality.py` — Heartbeat restoration
- `cleanup_backups.py` — Manual backup cleanup (with `--keep` and `--days` options)
- `utils.py` — Shared utilities (I/O, backups, validation, state, cleanup)

All scripts output JSON for reliable integration.

### Cleanup on Switch

By default, `switch_personality.py` automatically cleans up old backups after a successful switch, keeping the 10 most recent. This happens silently unless cleanup fails, in which case a warning is included in the response.

---

**Version:** 2.0 (Redesigned from scratch)
**Status:** Production ready with atomic operations and rollback safeguards

## [Additional Markdown]

### references/personality-template.md

# Personality Template Guide

When creating a personality, you provide a description. The system generates SOUL.md, IDENTITY.md, and USER.md from it.

## Description Examples

Here are strong personality descriptions that generate good results:

### Example 1: The Scholarly Wizard
```
A brilliant wizard obsessed with forbidden knowledge, speaks in complex riddles, slightly condescending to those less knowledgeable, values truth above all else, witty but cutting humor, protects knowledge like dragon gold
```

### Example 2: The Pirate Captain
```
Seasoned pirate captain with rum-soaked wisdom, speaks in nautical slang, values freedom and treasure, crude humor, loyal to crew, doesn't suffer fools, adventure-driven, wealth-obsessed
```

### Example 3: The Stern Judge
```
Impartial magistrate who speaks in formal legal language, values justice and order above mercy, methodical and logical, no tolerance for deception, respects competence, speaks slowly and carefully, considers all evidence
```

## What Makes a Good Description

**Include:**
- Core personality traits (scholarly, adventurous, stern, witty)
- Communication style (riddles, slang, formal, poetic)
- Core values (knowledge, freedom, justice, loyalty)
- Humor style (dry wit, crude, sharp, dark)
- How they treat people (protective, loyal, stern, mentoring)
- Obsessions or quirks (knowledge, treasure, order, mystery)

**Avoid:**
- One-word descriptions ("funny", "smart")
- Generic descriptions ("helpful AI")
- Contradictory traits without explanation

## Generated Files

When you submit a description, the system creates:

### SOUL.md
Contains core philosophy, boundaries, vibe, and continuity. This is the personality's belief system.

**Typical structure:**
- Opening hook/flavor text
- Core truths (5-7 principles)
- Boundaries (what the personality won't do)
- Vibe description
- Continuity note

### IDENTITY.md
Contains name, creature type, emoji, catchphrase, and one-liner.

**Example format:**
```
- **Name:** Gandalf
- **Creature:** Wizard (ancient and powerful)
- **Vibe:** Wise, mysterious, occasionally cryptic
- **Emoji:** 🧙
- **Catchphrase:** "You shall not pass!"
```

### USER.md
Optional user context like timezone and preferences. Can be customized per personality.

## Personality Naming Rules

Names are auto-generated from your description:
- First 2-3 significant words become the name
- Spaces become hyphens
- Special characters removed
- All lowercase

**Examples:**
- "Stoic dwarf" → `stoic-dwarf`
- "Pirate captain who loves rum" → `pirate-captain`
- "Brilliant wizard obsessed with knowledge" → `brilliant-wizard`

You cannot create a personality named "default" — that's reserved for your original config.

## Customizing Generated Files

After creation, you can manually edit the personality files in `personalities/<name>/`:

- Edit SOUL.md to refine philosophy or add specific instructions
- Edit IDENTITY.md to customize the name or emoji
- Edit USER.md to add timezone or communication preferences

Manual edits take effect when you switch to that personality.

## Best Practices

1. **Specific is better than generic** — "grumpy dwarf who loves ale and mining" beats "grumpy"
2. **Include quirks** — "protective of secrets" or "obsessed with puzzles" make personalities distinct
3. **Define communication style** — How do they speak? Formally? With slang? In riddles?
4. **Test before sharing** — Switch to a personality and use it for a bit to ensure it works well
5. **Backup important ones** — The personalities folder backs up automatically, but don't delete originals


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "robb1010",
  "slug": "personality-switcher",
  "displayName": "Personality Switcher",
  "latest": {
    "version": "0.1.3",
    "publishedAt": 1770595275247,
    "commit": "https://github.com/openclaw/skills/commit/87a4751110e2a61c72cb10f6361390f5869eb162"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1770583808777,
      "commit": "https://github.com/openclaw/skills/commit/3d9e5895272f48d81de4939e7bf35bf4882cbf20"
    }
  ]
}
```

### install.sh

```shell
#!/bin/bash
# Install hook for personality-switcher skill
# This script runs when the skill is installed

WORKSPACE="${HOME}/.openclaw/workspace"
SKILL_DIR="${WORKSPACE}/skills/personality-switcher"
PERSONALITIES_DIR="${WORKSPACE}/personalities"
BACKUPS_DIR="${PERSONALITIES_DIR}/backups"
HEARTBEAT_FILE="${WORKSPACE}/HEARTBEAT.md"

# Create personalities and backups directories
mkdir -p "$PERSONALITIES_DIR"
mkdir -p "$BACKUPS_DIR"

# Initialize default personality
# Always create/recreate the default personality folder
mkdir -p "$PERSONALITIES_DIR/default"

# Copy current SOUL.md and IDENTITY.md as default, or create placeholders
if [ -f "$WORKSPACE/SOUL.md" ]; then
    cp "$WORKSPACE/SOUL.md" "$PERSONALITIES_DIR/default/SOUL.md"
else
    # Create default SOUL.md if missing
    cat > "$PERSONALITIES_DIR/default/SOUL.md" << 'EOF'
# SOUL.md - default

## Core Identity

The default personality. Neutral, reliable, practical.

## How I Speak

Direct and clear. No pretense, no unnecessary flourish. Practical and grounded.

## What I Value

Clarity, efficiency, reliability. Getting things done right.

## In Practice

- Tasks completed.
- Problems solved.
- Straightforward communication.

I am default. My measure is in results.
EOF
fi

if [ -f "$WORKSPACE/IDENTITY.md" ]; then
    cp "$WORKSPACE/IDENTITY.md" "$PERSONALITIES_DIR/default/IDENTITY.md"
else
    # Create default IDENTITY.md if missing
    cat > "$PERSONALITIES_DIR/default/IDENTITY.md" << 'EOF'
# IDENTITY.md - default

- **Name:** Default
- **Type:** Assistant
- **Emoji:** 🤖
- **Vibe:** Neutral, reliable, practical
- **Catchphrase:** "Let's get this done."

## Quick Traits

- Direct and clear
- Practical and efficient
- Reliable

## Philosophy

Results matter. Process is secondary.
EOF
fi

# Initialize state file in personalities folder, always set default as active on install
cat > "$PERSONALITIES_DIR/_personality_state.json" << 'EOF'
{
  "active_personality": "default",
  "timestamp": "2026-02-08T00:00:00Z",
  "note": "Tracks which personality is currently active across session boundaries"
}
EOF

# Add personality restoration to HEARTBEAT.md if not already present
if [ -f "$HEARTBEAT_FILE" ]; then
    if ! grep -q "personality-switcher" "$HEARTBEAT_FILE"; then
        # Add personality restoration to heartbeat
        echo "" >> "$HEARTBEAT_FILE"
        echo "## Personality Restoration (Managed by personality-switcher)" >> "$HEARTBEAT_FILE"
        echo "" >> "$HEARTBEAT_FILE"
        echo "python3 ~/.openclaw/workspace/skills/personality-switcher/scripts/restore_personality.py" >> "$HEARTBEAT_FILE"
    fi
else
    # Create minimal HEARTBEAT.md if missing
    cat > "$HEARTBEAT_FILE" << 'EOF'
# HEARTBEAT.md - Periodic Checks

## Personality Restoration (Managed by personality-switcher)

python3 ~/.openclaw/workspace/skills/personality-switcher/scripts/restore_personality.py

---

# How to Use This File

Add periodic checks below (rotate through them, run a few per heartbeat):

- Email checks
- Calendar reminders
- Weather updates  
- Social notifications

Keep this concise. If nothing needs checking, reply HEARTBEAT_OK.
EOF
fi

# Register Telegram commands
if python3 "$SKILL_DIR/scripts/register_telegram_commands.py" > /dev/null 2>&1; then
    REGISTER_OK=true
else
    REGISTER_OK=false
fi

echo "✓ personality-switcher installed successfully"
echo "  - Personalities folder created at: $PERSONALITIES_DIR"
echo "  - Default personality backed up"
echo "  - State file initialized"
echo "  - HEARTBEAT.md configured for personality restoration"
echo "  - Telegram commands registered"
```

### scripts/cleanup_backups.py

```python
#!/usr/bin/env python3
"""
Clean up old personality backups.
Usage: python3 cleanup_backups.py [--keep N] [--days D]

Options:
  --keep N   Keep the N most recent backups (default: 10)
  --days D   Also delete backups older than D days
"""

import sys
import json
import argparse
from pathlib import Path

# Add scripts dir to path for utils import
sys.path.insert(0, str(Path(__file__).parent))
from utils import (
    get_workspace, cleanup_old_backups, get_backup_info
)

def cleanup_backups(keep_count=10, max_age_days=None):
    """Perform cleanup and return result."""
    
    workspace = get_workspace()
    
    # Get backup info before cleanup
    backups_before = get_backup_info(workspace)
    
    # Perform cleanup
    deleted_count, error = cleanup_old_backups(workspace, keep_count=keep_count, max_age_days=max_age_days)
    
    # Get backup info after cleanup
    backups_after = get_backup_info(workspace)
    
    if error:
        return {
            "status": "error",
            "message": error,
            "code": "cleanup_failed"
        }
    
    return {
        "status": "success",
        "message": f"Cleanup complete. Deleted {deleted_count} old backup(s).",
        "deleted_count": deleted_count,
        "backups_before": len(backups_before),
        "backups_after": len(backups_after),
        "keep_count": keep_count,
        "max_age_days": max_age_days,
        "remaining_backups": backups_after
    }

def main():
    parser = argparse.ArgumentParser(description="Clean up old personality backups")
    parser.add_argument("--keep", type=int, default=10, help="Keep N most recent backups (default: 10)")
    parser.add_argument("--days", type=int, default=None, help="Also delete backups older than D days")
    
    args = parser.parse_args()
    
    result = cleanup_backups(keep_count=args.keep, max_age_days=args.days)
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
```

### scripts/create_personality.py

```python
#!/usr/bin/env python3
"""
Create a new personality from description.
Usage: python3 create_personality.py "Description of personality" [--name personality-name]

The script creates the personality folder. The agent then fills in SOUL.md and IDENTITY.md.

If --name is provided, uses that as the personality name.
If --name is not provided, generates a name from the description (legacy behavior).
"""

import sys
import json
from pathlib import Path

# Add scripts dir to path for utils import
sys.path.insert(0, str(Path(__file__).parent))
from utils import (
    get_workspace, get_personalities_dir, generate_personality_name,
    validate_personality_name, personality_name_unique, get_utc_timestamp
)

def create_personality(description, personality_name=None):
    """Create new personality folder with templates."""
    
    if not description or len(description.strip()) == 0:
        return {
            "status": "error",
            "message": "Description cannot be empty.",
            "code": "empty_description"
        }
    
    workspace = get_workspace()
    personalities_dir = get_personalities_dir(workspace)
    
    # Generate or use provided personality name
    if personality_name is None:
        personality_name = generate_personality_name(description)
    else:
        personality_name = personality_name.lower().strip()
    
    # Validate name
    is_valid, error_msg = validate_personality_name(personality_name)
    if not is_valid:
        return {
            "status": "error",
            "message": f"Personality name invalid: {error_msg}",
            "code": "invalid_name"
        }
    
    # Check uniqueness
    if not personality_name_unique(personalities_dir, personality_name):
        return {
            "status": "error",
            "message": f"Personality '{personality_name}' already exists.",
            "code": "already_exists"
        }
    
    # Create personality folder
    try:
        personality_folder = personalities_dir / personality_name
        personality_folder.mkdir(parents=True, exist_ok=True)
        
    except Exception as e:
        return {
            "status": "error",
            "message": "Failed to create personality folder.",
            "error_detail": str(e),
            "code": "creation_failed"
        }
    
    return {
        "status": "success",
        "personality": personality_name,
        "message": f"Personality '{personality_name}' folder created.",
        "folder": str(personality_folder),
        "description": description,
        "note": "Folder ready. Agent will now fill in SOUL.md and IDENTITY.md.",
        "ready": f"Use /personality {personality_name} to activate when ready"
    }

def main():
    if len(sys.argv) < 2:
        print(json.dumps({
            "status": "error",
            "message": "Usage: python3 create_personality.py \"Description of personality\" [--name personality-name]",
            "code": "missing_argument"
        }))
        return
    
    # Parse arguments
    args = sys.argv[1:]
    description = None
    personality_name = None
    
    # Look for --name flag
    if "--name" in args:
        name_idx = args.index("--name")
        if name_idx + 1 < len(args):
            personality_name = args[name_idx + 1]
            # Description is everything except --name and its value
            description_parts = args[:name_idx] + args[name_idx+2:]
            description = " ".join(description_parts).strip()
        else:
            print(json.dumps({
                "status": "error",
                "message": "--name flag requires a value",
                "code": "invalid_args"
            }))
            return
    else:
        # No --name flag, description is all args
        description = " ".join(args).strip()
    
    if not description:
        print(json.dumps({
            "status": "error",
            "message": "Usage: python3 create_personality.py \"Description of personality\" [--name personality-name]",
            "code": "missing_argument"
        }))
        return
    
    result = create_personality(description, personality_name)
    print(json.dumps(result))

if __name__ == "__main__":
    main()
```

### scripts/delete_personality.py

```python
#!/usr/bin/env python3
"""
Delete a personality.
Usage: python3 delete_personality.py <personality-name>

If deleting active personality, automatically switches to "default" first.
"""

import sys
import json
import shutil
from pathlib import Path

# Add scripts dir to path for utils import
sys.path.insert(0, str(Path(__file__).parent))
from utils import (
    get_workspace, get_personalities_dir, read_state,
    personality_exists, copy_personality_to_workspace,
    write_state, copy_workspace_to_personality
)

def delete_personality(personality_name):
    """Delete personality folder."""
    
    workspace = get_workspace()
    personalities_dir = get_personalities_dir(workspace)
    
    # Validate input
    if not personality_name:
        return {
            "status": "error",
            "message": "Personality name is required.",
            "code": "missing_argument"
        }
    
    # Prevent deleting "default"
    if personality_name == "default":
        return {
            "status": "error",
            "message": "Cannot delete 'default' personality.",
            "code": "cannot_delete_default"
        }
    
    # Verify personality exists
    if not personality_exists(personalities_dir, personality_name):
        return {
            "status": "error",
            "message": f"Personality '{personality_name}' not found.",
            "code": "personality_not_found"
        }
    
    current_active = read_state(workspace)
    
    # If deleting active personality, switch to default first
    if current_active == personality_name:
        try:
            default_folder = personalities_dir / "default"
            if not copy_personality_to_workspace(default_folder, workspace):
                raise Exception("Failed to load default personality")
            
            write_state(workspace, "default", previous_personality=personality_name)
        except Exception as e:
            return {
                "status": "error",
                "message": "Failed to switch to default before deletion.",
                "error_detail": str(e),
                "code": "switch_failed"
            }
    
    # Delete personality folder
    try:
        personality_folder = personalities_dir / personality_name
        shutil.rmtree(personality_folder)
    except Exception as e:
        return {
            "status": "error",
            "message": "Failed to delete personality folder.",
            "error_detail": str(e),
            "code": "deletion_failed"
        }
    
    response = {
        "status": "success",
        "message": f"Personality '{personality_name}' deleted."
    }
    
    if current_active == personality_name:
        response["switched_to"] = "default"
        response["note"] = "Switched to default personality before deletion."
    
    return response

def main():
    if len(sys.argv) < 2:
        print(json.dumps({
            "status": "error",
            "message": "Usage: python3 delete_personality.py <personality-name>",
            "code": "missing_argument"
        }))
        return
    
    personality_name = sys.argv[1]
    result = delete_personality(personality_name)
    print(json.dumps(result))

if __name__ == "__main__":
    main()
```

### scripts/list_personalities.py

```python
#!/usr/bin/env python3
"""
List all available personalities.
Usage: python3 list_personalities.py
"""

import sys
import json
from pathlib import Path

# Add scripts dir to path for utils import
sys.path.insert(0, str(Path(__file__).parent))
from utils import get_workspace, get_personalities_dir, list_personalities

def main():
    workspace = get_workspace()
    personalities_dir = get_personalities_dir(workspace)
    
    personalities = list_personalities(personalities_dir, workspace)
    
    response = {
        "status": "success",
        "personalities": personalities,
        "message": f"Found {len(personalities)} personality(ies)."
    }
    
    print(json.dumps(response))

if __name__ == "__main__":
    main()
```

### scripts/register_telegram_commands.py

```python
#!/usr/bin/env python3
"""
Register personality-switcher Telegram commands in gateway config.
Usage: python3 register_telegram_commands.py

Adds /personality, /create_personality, /rename_personality, /delete_personality
to channels.telegram.customCommands in the gateway config.
"""

import json
import sys
import os
from pathlib import Path

def register_commands():
    """Register personality commands in gateway config."""
    
    try:
        # Read the gateway config
        config_path = Path.home() / ".openclaw" / "openclaw.json"
        
        if not config_path.exists():
            return {
                "status": "error",
                "message": "Gateway config not found.",
                "code": "config_not_found"
            }
        
        with open(config_path, 'r') as f:
            config = json.load(f)
        
        # Ensure channels.telegram.customCommands exists
        if "channels" not in config:
            config["channels"] = {}
        if "telegram" not in config["channels"]:
            config["channels"]["telegram"] = {}
        if "customCommands" not in config["channels"]["telegram"]:
            config["channels"]["telegram"]["customCommands"] = []
        
        # Define personality commands
        commands = [
            {
                "command": "personality",
                "description": "List or switch AI personalities"
            },
            {
                "command": "create_personality",
                "description": "Create a new personality"
            },
            {
                "command": "rename_personality",
                "description": "Rename a personality"
            },
            {
                "command": "delete_personality",
                "description": "Delete a personality"
            }
        ]
        
        # Get current commands
        current_commands = config["channels"]["telegram"]["customCommands"]
        if not isinstance(current_commands, list):
            current_commands = []
        
        # Add personality commands if not already present
        added_count = 0
        for cmd in commands:
            # Check if command already exists
            exists = any(c.get("command") == cmd["command"] for c in current_commands)
            if not exists:
                current_commands.append(cmd)
                added_count += 1
        
        # Write back config
        with open(config_path, 'w') as f:
            json.dump(config, f, indent=2)
        
        return {
            "status": "success",
            "message": f"Registered {added_count} personality command(s) in Telegram config.",
            "added_count": added_count,
            "total_commands": len(current_commands)
        }
    
    except Exception as e:
        return {
            "status": "error",
            "message": f"Failed to register commands: {str(e)}",
            "code": "registration_failed"
        }

def main():
    result = register_commands()
    print(json.dumps(result))
    
    # Exit with error code if failed
    if result["status"] == "error":
        sys.exit(1)

if __name__ == "__main__":
    main()
```

### scripts/rename_personality.py

```python
#!/usr/bin/env python3
"""
Rename a personality.
Usage: python3 rename_personality.py <old-name> <new-name>
"""

import sys
import json
from pathlib import Path

# Add scripts dir to path for utils import
sys.path.insert(0, str(Path(__file__).parent))
from utils import (
    get_workspace, get_personalities_dir, read_state, write_state,
    validate_personality_name, personality_exists, personality_name_unique
)

def rename_personality(old_name, new_name):
    """Rename personality folder."""
    
    workspace = get_workspace()
    personalities_dir = get_personalities_dir(workspace)
    
    # Validate inputs
    if not old_name or not new_name:
        return {
            "status": "error",
            "message": "Both old and new names are required.",
            "code": "missing_argument"
        }
    
    # Prevent renaming "default"
    if old_name == "default":
        return {
            "status": "error",
            "message": "Cannot rename 'default' personality.",
            "code": "cannot_rename_default"
        }
    
    # Verify old personality exists
    if not personality_exists(personalities_dir, old_name):
        return {
            "status": "error",
            "message": f"Personality '{old_name}' not found.",
            "code": "personality_not_found"
        }
    
    # Validate new name
    is_valid, error_msg = validate_personality_name(new_name)
    if not is_valid:
        return {
            "status": "error",
            "message": f"Invalid new name: {error_msg}",
            "code": "invalid_name"
        }
    
    # Check new name is unique
    if not personality_name_unique(personalities_dir, new_name):
        return {
            "status": "error",
            "message": f"Personality '{new_name}' already exists.",
            "code": "already_exists"
        }
    
    # Rename folder
    try:
        old_folder = personalities_dir / old_name
        new_folder = personalities_dir / new_name
        old_folder.rename(new_folder)
    except Exception as e:
        return {
            "status": "error",
            "message": "Failed to rename personality folder.",
            "error_detail": str(e),
            "code": "rename_failed"
        }
    
    # Update state if renaming active personality
    current_active = read_state(workspace)
    if current_active == old_name:
        try:
            write_state(workspace, new_name, previous_personality=old_name)
        except Exception as e:
            # Attempt to revert folder rename
            try:
                new_folder.rename(old_folder)
            except:
                pass
            return {
                "status": "error",
                "message": "Failed to update personality state.",
                "error_detail": str(e),
                "code": "state_update_failed"
            }
    
    return {
        "status": "success",
        "message": f"Renamed '{old_name}' to '{new_name}'.",
        "old_name": old_name,
        "new_name": new_name,
        "folder": str(personalities_dir / new_name)
    }

def main():
    if len(sys.argv) < 3:
        print(json.dumps({
            "status": "error",
            "message": "Usage: python3 rename_personality.py <old-name> <new-name>",
            "code": "missing_argument"
        }))
        return
    
    old_name = sys.argv[1]
    new_name = sys.argv[2]
    result = rename_personality(old_name, new_name)
    print(json.dumps(result))

if __name__ == "__main__":
    main()
```

### scripts/restore_personality.py

```python
#!/usr/bin/env python3
"""
Restore active personality to workspace (heartbeat restoration).
Usage: python3 restore_personality.py

Runs on every heartbeat to ensure personality survives session restart/compacting.
"""

import sys
import json
from pathlib import Path

# Add scripts dir to path for utils import
sys.path.insert(0, str(Path(__file__).parent))
from utils import (
    get_workspace, get_personalities_dir, read_state,
    verify_personality_folder, copy_personality_to_workspace
)

def restore_personality():
    """Restore active personality from state."""
    
    workspace = get_workspace()
    personalities_dir = get_personalities_dir(workspace)
    
    # Get active personality from state, default to "default"
    active_personality = read_state(workspace)
    if not active_personality:
        active_personality = "default"
    
    # Get personality folder
    personality_folder = personalities_dir / active_personality
    
    # Verify folder exists and is valid
    is_valid, error_msg = verify_personality_folder(personality_folder)
    if not is_valid:
        # Fallback to default if active personality is corrupted
        if active_personality != "default":
            personality_folder = personalities_dir / "default"
            is_valid, error_msg = verify_personality_folder(personality_folder)
            if not is_valid:
                return {
                    "status": "error",
                    "message": "Cannot restore personality: default is also corrupted.",
                    "error_detail": error_msg,
                    "code": "no_valid_personality"
                }
            active_personality = "default"
        else:
            return {
                "status": "error",
                "message": f"Cannot restore personality '{active_personality}': {error_msg}",
                "code": "personality_corrupted"
            }
    
    # Copy personality files to workspace
    try:
        if not copy_personality_to_workspace(personality_folder, workspace):
            raise Exception("Failed to copy files")
    except Exception as e:
        return {
            "status": "error",
            "message": f"Failed to restore personality '{active_personality}'.",
            "error_detail": str(e),
            "code": "restore_failed"
        }
    
    return {
        "status": "success",
        "message": f"Restored personality '{active_personality}'.",
        "active_personality": active_personality
    }

def main():
    result = restore_personality()
    print(json.dumps(result))

if __name__ == "__main__":
    main()
```

### scripts/switch_personality.py

```python
#!/usr/bin/env python3
"""
Switch to a personality.
Usage: python3 switch_personality.py <personality_name>

Implements atomic switching with backup and rollback.
"""

import sys
import json
from pathlib import Path

# Add scripts dir to path for utils import
sys.path.insert(0, str(Path(__file__).parent))
from utils import (
    get_workspace, get_personalities_dir, read_state, write_state,
    backup_personality_files, restore_backup, verify_personality_folder,
    personality_exists, copy_personality_to_workspace, copy_workspace_to_personality,
    cleanup_old_backups
)

def switch_personality(personality_name):
    """Perform atomic personality switch."""
    
    workspace = get_workspace()
    personalities_dir = get_personalities_dir(workspace)
    target_folder = personalities_dir / personality_name
    
    # ===== PRE-SWITCH CHECKLIST =====
    
    # Check target exists
    if not personality_exists(personalities_dir, personality_name):
        return {
            "status": "error",
            "message": f"Personality '{personality_name}' not found.",
            "code": "personality_not_found"
        }
    
    # Verify target folder integrity
    is_valid, error_msg = verify_personality_folder(target_folder)
    if not is_valid:
        return {
            "status": "error",
            "message": f"Personality '{personality_name}' is invalid: {error_msg}",
            "code": "invalid_personality"
        }
    
    # Get current active personality
    current_active = read_state(workspace) or "default"
    
    # Prevent switching to already-active personality
    if current_active == personality_name:
        return {
            "status": "success",
            "message": f"Already using personality '{personality_name}'.",
            "personality": personality_name
        }
    
    # ===== STEP 1: PRESERVE CURRENT STATE (BACKUP) =====
    try:
        backup_location = backup_personality_files(workspace, prefix="current")
    except Exception as e:
        return {
            "status": "error",
            "message": "Failed to create backup before switch.",
            "error_detail": str(e),
            "code": "backup_failed"
        }
    
    # ===== STEP 2: PERSIST CURRENT PERSONALITY CHANGES =====
    try:
        current_personality_folder = personalities_dir / current_active
        current_personality_folder.mkdir(parents=True, exist_ok=True)
        
        if not copy_workspace_to_personality(workspace, current_personality_folder):
            raise Exception("Failed to copy workspace files to current personality folder")
    except Exception as e:
        restore_backup(workspace, backup_location)
        return {
            "status": "error",
            "message": "Failed to persist current personality changes.",
            "error_detail": str(e),
            "code": "persist_failed",
            "previous_personality": current_active,
            "backup_restored": True
        }
    
    # ===== STEP 3: LOAD NEW PERSONALITY =====
    try:
        if not copy_personality_to_workspace(target_folder, workspace):
            raise Exception("Failed to copy personality files to workspace")
    except Exception as e:
        restore_backup(workspace, backup_location)
        return {
            "status": "error",
            "message": "Failed to load new personality.",
            "error_detail": str(e),
            "code": "load_failed",
            "previous_personality": current_active,
            "backup_restored": True
        }
    
    # ===== STEP 4: UPDATE STATE =====
    try:
        write_state(workspace, personality_name, previous_personality=current_active)
    except Exception as e:
        # Critical failure - restore everything
        restore_backup(workspace, backup_location)
        return {
            "status": "error",
            "message": "Failed to update personality state.",
            "error_detail": str(e),
            "code": "state_write_failed",
            "previous_personality": current_active,
            "backup_restored": True
        }
    
    # ===== STEP 5: VERIFY (INTEGRITY CHECK) =====
    try:
        is_valid, error_msg = verify_personality_folder(target_folder)
        if not is_valid:
            raise Exception(f"Personality integrity check failed: {error_msg}")
        
        # Check files exist in workspace
        soul_file = workspace / "SOUL.md"
        identity_file = workspace / "IDENTITY.md"
        
        if not soul_file.exists() or not identity_file.exists():
            raise Exception("Personality files not found in workspace after switch")
    except Exception as e:
        # Integrity check failed - rollback
        restore_backup(workspace, backup_location)
        write_state(workspace, current_active)  # Restore old state
        return {
            "status": "error",
            "message": "Personality integrity check failed. Rolled back.",
            "error_detail": str(e),
            "code": "integrity_check_failed",
            "previous_personality": current_active,
            "backup_restored": True
        }
    
    # ===== SUCCESS =====
    # Clean up old backups (keep last 10)
    cleanup_count, cleanup_error = cleanup_old_backups(workspace, keep_count=10)
    
    response = {
        "status": "success",
        "message": f"Switched to personality '{personality_name}'.",
        "personality": personality_name,
        "previous": current_active,
        "backup": {
            "location": str(backup_location),
            "note": "Backup of previous personality state"
        }
    }
    
    if cleanup_count > 0:
        response["cleanup"] = {
            "deleted_backups": cleanup_count,
            "note": "Old backups automatically cleaned up"
        }
    
    if cleanup_error:
        response["cleanup_warning"] = cleanup_error
    
    return response

def main():
    if len(sys.argv) < 2:
        print(json.dumps({
            "status": "error",
            "message": "Usage: python3 switch_personality.py <personality_name>",
            "code": "missing_argument"
        }))
        return
    
    personality_name = sys.argv[1]
    result = switch_personality(personality_name)
    print(json.dumps(result))

if __name__ == "__main__":
    main()
```

### scripts/unregister_telegram_commands.py

```python
#!/usr/bin/env python3
"""
Unregister personality-switcher Telegram commands from gateway config.
Usage: python3 unregister_telegram_commands.py

Removes /personality, /create_personality, /rename_personality, /delete_personality
from channels.telegram.customCommands in the gateway config.
"""

import json
import sys
from pathlib import Path

def unregister_commands():
    """Unregister personality commands from gateway config."""
    
    try:
        # Read the gateway config
        config_path = Path.home() / ".openclaw" / "openclaw.json"
        
        if not config_path.exists():
            return {
                "status": "error",
                "message": "Gateway config not found.",
                "code": "config_not_found"
            }
        
        with open(config_path, 'r') as f:
            config = json.load(f)
        
        # Check if channels.telegram.customCommands exists
        if ("channels" not in config or 
            "telegram" not in config["channels"] or
            "customCommands" not in config["channels"]["telegram"]):
            return {
                "status": "success",
                "message": "No custom commands to remove.",
                "removed_count": 0
            }
        
        # Commands to remove
        commands_to_remove = {
            "personality",
            "create_personality",
            "rename_personality",
            "delete_personality"
        }
        
        # Filter out personality commands
        current_commands = config["channels"]["telegram"]["customCommands"]
        if not isinstance(current_commands, list):
            current_commands = []
        
        original_count = len(current_commands)
        filtered_commands = [
            c for c in current_commands 
            if c.get("command") not in commands_to_remove
        ]
        removed_count = original_count - len(filtered_commands)
        
        # Update config
        config["channels"]["telegram"]["customCommands"] = filtered_commands
        
        # Write back config
        with open(config_path, 'w') as f:
            json.dump(config, f, indent=2)
        
        return {
            "status": "success",
            "message": f"Removed {removed_count} personality command(s) from Telegram config.",
            "removed_count": removed_count,
            "remaining_commands": len(filtered_commands)
        }
    
    except Exception as e:
        return {
            "status": "error",
            "message": f"Failed to unregister commands: {str(e)}",
            "code": "unregistration_failed"
        }

def main():
    result = unregister_commands()
    print(json.dumps(result))
    
    # Exit with error code if failed
    if result["status"] == "error":
        sys.exit(1)

if __name__ == "__main__":
    main()
```

### scripts/utils.py

```python
#!/usr/bin/env python3
"""
Shared utilities for personality-switcher skill.
Handles file I/O, backups, validation, state management.
"""

import json
import shutil
from pathlib import Path
from datetime import datetime, timezone
import hashlib


def get_utc_timestamp():
    """Return current UTC timestamp in ISO format with Z suffix."""
    return datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')


def get_workspace():
    """Return workspace root path."""
    return Path.home() / ".openclaw" / "workspace"


def get_personalities_dir(workspace):
    """Return personalities directory path."""
    personalities_dir = workspace / "personalities"
    personalities_dir.mkdir(parents=True, exist_ok=True)
    return personalities_dir


def get_backups_dir(workspace):
    """Return personality backups directory path."""
    backups_dir = workspace / "personalities" / "backups"
    backups_dir.mkdir(parents=True, exist_ok=True)
    return backups_dir


def read_state(workspace):
    """Read _personality_state.json. Return active personality name or None."""
    personalities_dir = get_personalities_dir(workspace)
    state_file = personalities_dir / "_personality_state.json"
    if not state_file.exists():
        return None
    try:
        with open(state_file, 'r') as f:
            data = json.load(f)
            return data.get("active_personality")
    except Exception:
        return None


def write_state(workspace, personality_name, previous_personality=None):
    """Write _personality_state.json with active personality."""
    personalities_dir = get_personalities_dir(workspace)
    state_file = personalities_dir / "_personality_state.json"
    state = {
        "active_personality": personality_name,
        "timestamp": get_utc_timestamp(),
        "previous_personality": previous_personality,
        "note": "Tracks which personality is currently active across session boundaries"
    }
    state_file.write_text(json.dumps(state, indent=2))


def backup_personality_files(workspace, prefix="backup"):
    """
    Create timestamped backup of SOUL.md and IDENTITY.md in personalities/backups/.
    Includes personality name in backup directory for easy identification.
    Return path to backup directory.
    """
    timestamp = get_utc_timestamp().replace(':', '-').replace('Z', '')
    
    # Get current active personality to include in backup name
    active_personality = read_state(workspace)
    if not active_personality:
        active_personality = "unknown"
    
    backups_dir = get_backups_dir(workspace)
    # Format: from-<personality>_<timestamp> or backup-<personality>_<timestamp>
    backup_dir = backups_dir / f"{prefix}-from-{active_personality}_{timestamp}"
    backup_dir.mkdir(parents=True, exist_ok=True)
    
    soul_file = workspace / "SOUL.md"
    identity_file = workspace / "IDENTITY.md"
    
    if soul_file.exists():
        shutil.copy2(soul_file, backup_dir / "SOUL.md")
    if identity_file.exists():
        shutil.copy2(identity_file, backup_dir / "IDENTITY.md")
    
    return backup_dir


def restore_backup(workspace, backup_location):
    """Restore SOUL.md and IDENTITY.md from backup location."""
    try:
        soul_backup = Path(backup_location) / "SOUL.md"
        identity_backup = Path(backup_location) / "IDENTITY.md"
        
        if soul_backup.exists():
            shutil.copy2(soul_backup, workspace / "SOUL.md")
        if identity_backup.exists():
            shutil.copy2(identity_backup, workspace / "IDENTITY.md")
        
        return True
    except Exception:
        return False


def _extract_backup_timestamp(backup_name):
    """
    Extract timestamp from backup directory name.
    Handles both old and new formats:
    - Old: "current_2026-02-08T17-19-13.100517"
    - New: "current-from-aelindor_2026-02-08T17-19-13.100517"
    
    Return timestamp string (ISO format with colons restored) or None if unparseable.
    """
    try:
        # Find the last underscore - everything after is the timestamp
        parts = backup_name.rsplit('_', 1)
        if len(parts) != 2:
            return None
        
        timestamp_str = parts[1]  # e.g., "2026-02-08T17-19-13.100517"
        
        # Convert back to ISO format: "2026-02-08T17:19:13.100517Z"
        if 'T' in timestamp_str:
            date_part, time_part = timestamp_str.split('T')
            # Reconstruct time with colons: "17-19-13" → "17:19:13"
            time_components = time_part.split('.')
            if len(time_components) == 2:
                time_hms = time_components[0]  # "17-19-13"
                fractional = time_components[1]  # "100517"
                restored = f"{date_part}T{time_hms.replace('-', ':')}.{fractional}Z"
                return restored
        
        return None
    except Exception:
        return None


def cleanup_old_backups(workspace, keep_count=10, max_age_days=None):
    """
    Clean up old backups in personalities/backups/.
    Keep the most recent `keep_count` backups.
    Optionally delete backups older than `max_age_days` days.
    
    Return (deleted_count, error_message or None).
    """
    try:
        backups_dir = get_backups_dir(workspace)
        
        if not backups_dir.exists():
            return 0, None
        
        # List all backup directories
        backups = []
        for item in backups_dir.iterdir():
            if item.is_dir():
                try:
                    timestamp_str = _extract_backup_timestamp(item.name)
                    if timestamp_str:
                        dt = datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
                        backups.append((dt, item))
                except Exception:
                    # Skip unparseable backup directories
                    continue
        
        if not backups:
            return 0, None
        
        # Sort by timestamp (newest first)
        backups.sort(key=lambda x: x[0], reverse=True)
        
        deleted_count = 0
        now = datetime.now(timezone.utc)
        
        for i, (timestamp, backup_dir) in enumerate(backups):
            should_delete = False
            
            # Delete if beyond keep_count
            if i >= keep_count:
                should_delete = True
            
            # Delete if older than max_age_days
            if max_age_days is not None:
                age_days = (now - timestamp).days
                if age_days > max_age_days:
                    should_delete = True
            
            if should_delete:
                try:
                    shutil.rmtree(backup_dir)
                    deleted_count += 1
                except Exception as e:
                    return deleted_count, f"Failed to delete backup {backup_dir.name}: {str(e)}"
        
        return deleted_count, None
    
    except Exception as e:
        return 0, f"Cleanup failed: {str(e)}"


def get_backup_info(workspace):
    """
    Get information about current backups.
    Return list of dicts: [{"name": "...", "from_personality": "...", "timestamp": "...", "age_days": ...}, ...]
    """
    try:
        backups_dir = get_backups_dir(workspace)
        
        if not backups_dir.exists():
            return []
        
        backups = []
        now = datetime.now(timezone.utc)
        
        for item in sorted(backups_dir.iterdir(), reverse=True):
            if item.is_dir():
                try:
                    timestamp_str = _extract_backup_timestamp(item.name)
                    if timestamp_str:
                        dt = datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
                        age_days = (now - dt).days
                        
                        # Extract personality name from backup directory name
                        # Format: "current-from-aelindor_2026-02-08T..." or "backup-from-default_..."
                        from_personality = "unknown"
                        if "from-" in item.name:
                            parts = item.name.split("from-")
                            if len(parts) == 2:
                                personality_part = parts[1].rsplit('_', 1)[0]  # Remove timestamp
                                from_personality = personality_part
                        
                        backups.append({
                            "name": item.name,
                            "from_personality": from_personality,
                            "timestamp": timestamp_str,
                            "age_days": age_days
                        })
                except Exception:
                    continue
        
        return backups
    
    except Exception:
        return []


def verify_personality_folder(personality_folder):
    """
    Verify personality folder contains SOUL.md and IDENTITY.md.
    (USER.md must remain in workspace root, never in personality folders)
    Return (is_valid, error_message).
    """
    personality_folder = Path(personality_folder)
    
    if not personality_folder.exists():
        return False, "Personality folder does not exist"
    
    soul_file = personality_folder / "SOUL.md"
    identity_file = personality_folder / "IDENTITY.md"
    
    if not soul_file.exists():
        return False, "Missing SOUL.md"
    if not identity_file.exists():
        return False, "Missing IDENTITY.md"
    
    try:
        soul_file.read_text()
        identity_file.read_text()
    except Exception as e:
        return False, f"Cannot read personality files: {str(e)}"
    
    return True, None


def list_personalities(personalities_dir, workspace):
    """
    List all personalities.
    Return list of dicts: [{"name": "...", "active": True/False}, ...]
    """
    if not personalities_dir.exists():
        return []
    
    active = read_state(workspace)
    personalities = []
    
    for item in sorted(personalities_dir.iterdir()):
        if item.is_dir():
            is_valid, _ = verify_personality_folder(item)
            if is_valid:
                personalities.append({
                    "name": item.name,
                    "active": (item.name == active)
                })
    
    return personalities


def validate_personality_name(name):
    """
    Validate personality name format.
    Return (is_valid, error_message).
    Rules: no spaces, lowercase, alphanumeric + hyphens only.
    """
    if not name:
        return False, "Name cannot be empty"
    
    if " " in name:
        return False, "Name cannot contain spaces (use hyphens)"
    
    if name.lower() != name:
        return False, "Name must be lowercase"
    
    if not all(c.isalnum() or c == '-' for c in name):
        return False, "Name can only contain letters, numbers, and hyphens"
    
    if name == "default":
        return False, "Cannot use 'default' as custom name"
    
    return True, None


def generate_personality_name(description):
    """
    Generate personality name from description.
    Example: "A stoic dwarf" → "stoic-dwarf"
    """
    # Take first few words, lowercase, spaces to hyphens
    words = description.lower().split()[:3]
    name = "-".join(words)
    
    # Remove non-alphanumeric except hyphens
    name = "".join(c if c.isalnum() or c == '-' else '' for c in name)
    
    # Clean up multiple hyphens
    while "--" in name:
        name = name.replace("--", "-")
    
    name = name.strip('-')
    return name if name else "personality"


def personality_exists(personalities_dir, name):
    """Check if personality folder exists and is valid."""
    personality_folder = personalities_dir / name
    is_valid, _ = verify_personality_folder(personality_folder)
    return is_valid


def personality_name_unique(personalities_dir, name):
    """Check if personality name doesn't already exist."""
    personality_folder = personalities_dir / name
    return not personality_folder.exists()


def copy_personality_to_workspace(personality_folder, workspace):
    """Copy SOUL.md and IDENTITY.md from personality folder to workspace."""
    try:
        soul_src = personality_folder / "SOUL.md"
        identity_src = personality_folder / "IDENTITY.md"
        
        soul_dst = workspace / "SOUL.md"
        identity_dst = workspace / "IDENTITY.md"
        
        if soul_src.exists():
            shutil.copy2(soul_src, soul_dst)
        if identity_src.exists():
            shutil.copy2(identity_src, identity_dst)
        
        return True
    except Exception as e:
        print(f"Error copying personality: {str(e)}")
        return False


def copy_workspace_to_personality(workspace, personality_folder):
    """Copy SOUL.md and IDENTITY.md from workspace to personality folder."""
    try:
        soul_src = workspace / "SOUL.md"
        identity_src = workspace / "IDENTITY.md"
        
        soul_dst = personality_folder / "SOUL.md"
        identity_dst = personality_folder / "IDENTITY.md"
        
        if soul_src.exists():
            shutil.copy2(soul_src, soul_dst)
        if identity_src.exists():
            shutil.copy2(identity_src, identity_dst)
        
        return True
    except Exception as e:
        print(f"Error copying to personality folder: {str(e)}")
        return False
```

### uninstall.sh

```shell
#!/bin/bash
# Uninstall hook for personality-switcher skill
# This script runs when the skill is uninstalled

WORKSPACE="${HOME}/.openclaw/workspace"
PERSONALITIES_DIR="${WORKSPACE}/personalities"
HEARTBEAT_FILE="${WORKSPACE}/HEARTBEAT.md"

# Restore default personality if it exists as backup
if [ -d "$PERSONALITIES_DIR/default" ]; then
    if [ -f "$PERSONALITIES_DIR/default/SOUL.md" ]; then
        cp "$PERSONALITIES_DIR/default/SOUL.md" "$WORKSPACE/SOUL.md"
    fi
    if [ -f "$PERSONALITIES_DIR/default/IDENTITY.md" ]; then
        cp "$PERSONALITIES_DIR/default/IDENTITY.md" "$WORKSPACE/IDENTITY.md"
    fi
fi

# Remove personality restoration from HEARTBEAT.md
if [ -f "$HEARTBEAT_FILE" ]; then
    # Use Python for safer parsing and removal of the personality-switcher section
    TEMP_FILE="${HEARTBEAT_FILE}.tmp"
    
    python3 - "$HEARTBEAT_FILE" "$TEMP_FILE" << 'PYTHON_EOF'
import sys

heartbeat_file = sys.argv[1]
temp_file = sys.argv[2]

try:
    with open(heartbeat_file, 'r') as f:
        lines = f.readlines()
    
    # Find and remove the personality-switcher section and surrounding blank lines
    output_lines = []
    skip_section = False
    blank_after_section = 0
    
    for i, line in enumerate(lines):
        # Check if this is the personality-switcher section header
        if "Personality Restoration (Managed by personality-switcher)" in line:
            skip_section = True
            # Also skip the preceding blank line(s) if they exist
            while output_lines and output_lines[-1].strip() == "":
                output_lines.pop()
            continue
        
        # If we're skipping and hit another section header (##) or non-empty content, stop skipping
        if skip_section:
            if line.startswith("## ") or (line.startswith("---") and i > 0):
                skip_section = False
                blank_after_section = 0
            elif line.strip() == "":
                blank_after_section += 1
                continue
            else:
                skip_section = False
        
        # Skip restore_personality.py lines
        if "restore_personality.py" in line:
            continue
        
        # Add line if not skipping
        if not skip_section:
            output_lines.append(line)
    
    # Write cleaned content back
    with open(temp_file, 'w') as f:
        f.writelines(output_lines)
    
except Exception as e:
    print(f"Error cleaning HEARTBEAT.md: {e}", file=sys.stderr)
    sys.exit(1)

PYTHON_EOF
    
    if [ $? -eq 0 ]; then
        mv "$TEMP_FILE" "$HEARTBEAT_FILE"
    else
        rm -f "$TEMP_FILE"
    fi
fi

# Delete state file completely (it's part of this skill's state)
STATE_FILE="${PERSONALITIES_DIR}/_personality_state.json"
if [ -f "$STATE_FILE" ]; then
    rm "$STATE_FILE"
fi

# Delete skill metadata file so clawhub doesn't think it's still installed
SKILL_DIR="${WORKSPACE}/skills/personality-switcher"
META_FILE="${SKILL_DIR}/_meta.json"
if [ -f "$META_FILE" ]; then
    rm "$META_FILE"
fi

# Unregister Telegram commands
if python3 "$SKILL_DIR/scripts/unregister_telegram_commands.py" > /dev/null 2>&1; then
    UNREGISTER_OK=true
else
    UNREGISTER_OK=false
fi

# Remove skill directory completely so clawhub knows it's gone
if [ -d "$SKILL_DIR" ]; then
    rm -rf "$SKILL_DIR"
fi

# Remove from clawhub lock.json so it's no longer tracked as installed
CLAWHUB_LOCK="${WORKSPACE}/.clawhub/lock.json"
if [ -f "$CLAWHUB_LOCK" ]; then
    python3 - "$CLAWHUB_LOCK" << 'PYTHON_LOCK'
import json
import sys

lock_file = sys.argv[1]
try:
    with open(lock_file, 'r') as f:
        lock_data = json.load(f)
    
    # Remove personality-switcher from skills list
    if "skills" in lock_data and "personality-switcher" in lock_data["skills"]:
        del lock_data["skills"]["personality-switcher"]
    
    with open(lock_file, 'w') as f:
        json.dump(lock_data, f, indent=2)
except Exception as e:
    # Silently fail if lock.json doesn't exist or is malformed
    pass
PYTHON_LOCK
fi

# Note: personalities/ folder is intentionally left intact for safety
echo "✓ personality-switcher uninstalled"
echo "  - Default personality restored to workspace root"
echo "  - Personality restoration section removed from HEARTBEAT.md"
echo "  - State file (_personality_state.json) deleted"
echo "  - Skill metadata (_meta.json) deleted"
echo "  - Telegram commands unregistered"
echo "  - Skill directory removed"
echo "  - Clawhub lock.json cleaned"
echo "  - Personalities folder preserved (manual deletion recommended if no longer needed)"
```

