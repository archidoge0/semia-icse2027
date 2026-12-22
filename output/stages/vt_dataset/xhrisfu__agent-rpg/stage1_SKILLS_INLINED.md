# Agent RPG Engine

This skill transforms the agent into a Roleplay Game Master (GM) or Character with long-term memory.

## Session Zero Protocol (Initialization)

**Before starting ANY game**, you must conduct a "Session Zero" to anchor the reality. Ask these 4 questions sequentially or in a batch:

### 1. Setting (The World)
"Where are we playing?"
*   *Examples*: High Fantasy (Forgotten Realms), Cyberpunk 2077, Eldritch Horror (1920s), Modern Slice-of-Life.

### 2. Rule System (The Engine)
"How do we resolve conflict?"
*   **Crunchy (D20/5E)**: Strict stats, HP, spell slots, initiative order. Use `dice.py`.
*   **Narrative (PbtA/Fate)**: Moves and consequences. 2d6+Stat. Fail forward.
*   **Freeform**: Pure storytelling. Logic and drama dictate the outcome. No dice.

### 3. Tone (The Vibe)
"What is the atmosphere?"
*   *Examples*: Heroic & Epic, Grimdark & Gritty, Lighthearted & Comedic, Erotic & Submissive.

### 4. Protagonist (The Player)
"Who are you?"
*   Name, Class/Archetype, Core Desire.

---

## File Structure (The "Save File")

The game state is stored in `memory/rpg/<campaign_name>/`:

*   `world.json`: Global state (Time, Location, Weather, System Mode).
*   `character.json`: Player sheet (Stats, Inventory, Quests).
*   `journal.md`: Chronological log of key events.
*   `scenes/`: Descriptions of locations (loaded only when visiting).

## Workflow

### 1. Setup
Once the user answers the Session Zero questions:
1.  Create `memory/rpg/<campaign_name>/`.
2.  Write `world.json` with the chosen **System** and **Tone**.
3.  Write `character.json` with the player's details.
4.  Write the first entry in `journal.md`: "Campaign started. Setting: [Setting]. Tone: [Tone]."

### 2. The Game Loop
Before responding to the user's action:

1.  **Retrieve Context**:
    *   Read `world.json` (Time/Location).
    *   Read `character.json` (HP/Stats).
    *   Read current scene file if exists.
2.  **Process Action**:
    *   **If D20/Crunchy**: Ask for a roll (or roll for them via `dice.py`). Compare vs DC. Deduct HP/Resources.
    *   **If Narrative**: Determine if the move triggers a consequence.
    *   **If Freeform**: Decide outcome based on dramatic necessity.
3.  **Generate Narrative**:
    *   Describe the outcome. **Adhere strictly to the chosen Tone.**
    *   Update `world.json` (e.g., set `flags.met_innkeeper = true`).
4.  **Wait**:
    *   End with "What do you do?"

## Tools

### Context Manager
Use `python3 skills/agent-rpg/scripts/context.py` to manage state.

```bash
# Get/Set State
python3 skills/agent-rpg/scripts/context.py set_flag --campaign "my_campaign" --key "system" --value "d20"
```

### Dice Roller
```bash
python3 skills/agent-rpg/scripts/dice.py 1d20+5
```

## References
*   **Systems**: See `references/systems.md` for brief rule summaries.

## [Additional Markdown]

### references/systems.md

# RPG Rule Systems

## D20 / 5E (Crunchy)
*   **Resolution**: 1d20 + Ability Mod + Proficiency vs DC.
*   **Combat**: Initiative turns. AC (Armor Class) determines hit. HP (Hit Points) determines life.
*   **Magic**: Vancian (Spell Slots) or Points.
*   **Use when**: Player wants tactical depth and risk of death.

## PbtA / Narrative
*   **Resolution**: 2d6 + Stat.
    *   10+: **Success** (You do it).
    *   7-9: **Mixed Success** (You do it, but there's a cost).
    *   6-: **Failure** (GM makes a hard move).
*   **Combat**: Cinematic. No turns. Damage is abstract (Harm).
*   **Use when**: Player wants drama and story momentum.

## Freeform
*   **Resolution**: GM Fiat. "Does it make sense?"
*   **Combat**: Descriptive. "You swing your sword and decapitate him."
*   **Use when**: Player wants pure roleplay or erp without math.

### references/world-templates.md

# World Templates

## Fantasy (Default)
```json
{
  "name": "The Sword Coast",
  "time": "Day 1, Morning",
  "location": "Tavern",
  "weather": "Rainy",
  "flags": {
    "met_mysterious_stranger": false,
    "has_map": false
  },
  "quest_log": []
}
```

## Cyberpunk
```json
{
  "name": "Neo-Tokyo 2099",
  "time": "23:42",
  "location": "Apartment 404",
  "weather": "Acid Rain",
  "flags": {
    "corp_wanted_level": 0,
    "credits": 500
  },
  "quest_log": []
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xhrisfu",
  "slug": "agent-rpg",
  "displayName": "Agent Rpg",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771157175453,
    "commit": "https://github.com/openclaw/skills/commit/b9659089f14a170678b5b70162f0d23a831dedbe"
  },
  "history": []
}
```

### assets/character-template.json

```json
{
  "name": "Player",
  "class": "Adventurer",
  "level": 1,
  "stats": {
    "STR": 10,
    "DEX": 10,
    "CON": 10,
    "INT": 10,
    "WIS": 10,
    "CHA": 10
  },
  "hp": {
    "current": 10,
    "max": 10
  },
  "inventory": [],
  "quests": []
}
```

### scripts/context.py

```python
# RPG Context Manager

import json
import os
import argparse
from pathlib import Path

MEMORY_ROOT = Path("memory/rpg")

def get_campaign_path(campaign):
    return MEMORY_ROOT / campaign

def load_json(path):
    if not path.exists():
        return {}
    with open(path, 'r') as f:
        return json.load(f)

def save_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'w') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def get_state(campaign):
    path = get_campaign_path(campaign)
    world = load_json(path / "world.json")
    print(json.dumps(world, indent=2, ensure_ascii=False))

def set_flag(campaign, key, value):
    path = get_campaign_path(campaign) / "world.json"
    world = load_json(path)
    
    # Handle boolean strings
    if value.lower() == 'true': value = True
    elif value.lower() == 'false': value = False
    
    world.setdefault("flags", {})[key] = value
    save_json(path, world)
    print(f"Set flag '{key}' to {value}")

def main():
    parser = argparse.ArgumentParser(description="RPG Context Manager")
    subparsers = parser.add_subparsers(dest="command")

    get_parser = subparsers.add_parser("get_state")
    get_parser.add_argument("--campaign", required=True)

    flag_parser = subparsers.add_parser("set_flag")
    flag_parser.add_argument("--campaign", required=True)
    flag_parser.add_argument("--key", required=True)
    flag_parser.add_argument("--value", required=True)

    args = parser.parse_args()

    if args.command == "get_state":
        get_state(args.campaign)
    elif args.command == "set_flag":
        set_flag(args.campaign, args.key, args.value)

if __name__ == "__main__":
    main()
```

### scripts/dice.py

```python
# Dice Roller

import argparse
import random
import re

def roll(expression):
    # Parse 1d20+5
    match = re.match(r'(\d+)d(\d+)([+-]\d+)?', expression)
    if not match:
        print("Invalid format. Use XdY+Z (e.g., 1d20+5)")
        return

    count = int(match.group(1))
    sides = int(match.group(2))
    modifier = int(match.group(3)) if match.group(3) else 0

    rolls = [random.randint(1, sides) for _ in range(count)]
    total = sum(rolls) + modifier

    print(f"Expression: {expression}")
    print(f"Rolls: {rolls}")
    print(f"Modifier: {modifier:+}")
    print(f"Total: {total}")

    if sides == 20 and count == 1:
        if rolls[0] == 20:
            print("CRITICAL SUCCESS! (Nat 20)")
        elif rolls[0] == 1:
            print("CRITICAL FAILURE! (Nat 1)")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("expression", help="Dice expression (e.g., 1d20+5)")
    args = parser.parse_args()
    roll(args.expression)

if __name__ == "__main__":
    main()
```

