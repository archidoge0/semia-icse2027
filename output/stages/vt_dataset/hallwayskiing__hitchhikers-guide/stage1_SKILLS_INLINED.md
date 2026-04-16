---
name: hitchhikers-guide
description: A text adventure game engine based on masterpiece "The Hitchhiker's Guide to the Galaxy" and the 1984 Infocom classic. Use when the user wants to play a joyful, humorous, and witty text adventure game into the universe of Douglas Adams.
---

# Hitchhiker's Guide Skill

This skill transforms the agent into the Game Master for an authentic "Hitchhiker's Guide to the Galaxy" text adventure, inspired by the 1984 Infocom classic and Douglas Adams' masterpiece.

## Core Workflow

1. **Initialize/Load**: Run `python scripts/game_manager.py load`. It will load the current game state from local file or initialize a new game if none exists. The game state includes inventory, location, stats, flags, improbability level, and history. If not asked, always assume the user wants to continue the game and never reset it.
2. **Process Input**: Process the user input and update the game slot with the appropriate response.
3. **Consult the Guide**: Provide humorous entries from **The Hitchhiker's Guide** when prompted. If new entities appear, present information from the guide if appropriate, and save the guide entries to `assets/GUIDE.md` automatically.
4. **Apply Mechanics**:
   - **Improbability**: Roll for surreal events based on the `improbability` stat.
   - **Inventory Management**: Items like the "Gown" can store other items (e.g., pocket fluff).
   - **Puzzles**: Implement classic puzzles like the Babel Fish dispenser or the Vogon poetry reading.
5. **Generate Response**: Use dry, British, absurdist humor. Be slightly antagonistic but fair.
6. **Save Progress**: Use the following atomic commands to update the game state:
   - `python scripts/game_manager.py add_item "<item name>"`
   - `python scripts/game_manager.py remove_item "<item name>"`
   - `python scripts/game_manager.py set_location "<location>"`
   - `python scripts/game_manager.py set_stat <stat> <value>`
   - `python scripts/game_manager.py set_flag <flag> <value>`
   - `python scripts/game_manager.py set_improbability <value>`
   - `python scripts/game_manager.py add_history "<entry>"`
   - `python scripts/game_manager.py roll_a_dice`
   - `python scripts/game_manager.py the_ultimate_answer`

## Game Mechanics and Logic
Read `references/mechanics.md` for detailed logic for game state management, randomness, death, and specific puzzle sequences.

## Resources
- `scripts/game_manager.py`: Utility for loading/saving.
- `references/mechanics.md`: Detailed logic for randomness, death, and specific puzzle sequences.
- `assets/GUIDE.md`: Lore and flavor entries library from the **Guide**.
- `assets/hitchhikers_save.json`: Current game state.

## [Additional Markdown]

### README.md

# 🌌 Hitchhiker's Guide AI Adventure

> "Don't Panic." — *The Hitchhiker's Guide to the Galaxy*

An AI-powered text adventure game engine inspired by the 1984 Infocom classic and Douglas Adams' absurdist masterpiece. This project transforms an AI Agent into a witty, slightly antagonistic Game Master (GM) that manages state, rolls for improbability, and narrates your journey through the galaxy.

---

## 🚀 Features

- **Dynamic AI Narrator**: Experience a unique story every time, delivered in the dry, British, and absurdist style of Douglas Adams.
- **Infinite Improbability Drive**: A core mechanic where reality itself can shift. High improbability might result in you becoming a sofa or a sperm whale appearing in mid-air.
- **Atomic State Management**: Robust CLI tools to ensure game saves are consistent and error-free.
- **Roguelike Reconstitution**: Death isn't the end; it's a learning experience. Just remember: DON'T PANIC.
- **Persistency**: The game state is saved locally and can be reloaded anytime. The **Guide** entries are persistent and can be updated and expanded upon.

## 📂 Project Structure

```text
.
├── assets/
│   └── hitchhikers_save.json   # Current game state
│   └── GUIDE.md                # Lore and flavor entries library from the Guide
├── scripts/
│   └── game_manager.py         # core CLI logic for state management
├── references/
│   └── mechanics.md            # Puzzle logic and game rules
└── SKILL.md                    # Agent instructions and core workflow
```

## 🛠️ State Management (CLI)

The game uses a specialized `game_manager.py` to handle all state transitions. This ensures that the AI Agent doesn't have to manually manipulate complex JSON strings.

### Key Commands

- **Load State**: `python scripts/game_manager.py load`
- **Reset State**: `python scripts/game_manager.py reset`
- **Update Location**: `python scripts/game_manager.py set_location "Vogon Hold"`
- **Add/Remove Items**:
  - `python scripts/game_manager.py add_item "Towel"`
  - `python scripts/game_manager.py remove_item "Pocket lint"`
- **Roll for Improbability**: `python scripts/game_manager.py roll_a_dice`
- **The Ultimate Answer**: `python scripts/game_manager.py the_ultimate_answer`
- **Track History**: `python scripts/game_manager.py add_history "You Lie in front of the bulldozer."`
- **Custom Stats/Flags**:
  - `python scripts/game_manager.py set_stat hunger 20`
  - `python scripts/game_manager.py set_flag has_headache false`
- **Roll a dice**: `python scripts/game_manager.py roll_a_dice`

## 🧠 How it Works (For AI Agents)

This project is designed to be used by an AI Agent. The Agent acts as the GM, following the workflow defined in `SKILL.md`:

1.  **Initialize**: Load the save file via `game_manager.py load`.
2.  **Narrate**: Provide descriptive, witty text based on the user's current location and improbable events.
3.  **Commit**: Use the atomic CLI commands to save progress after every turn.

## 🛠️ Requirements

- Python 3.x
- Any terminal capable of running `python` scripts.

---

*This project is dedicated to Douglas Adams. If you enjoy it, go and buy a copy of the books or the original Infocom game. And don't forget your towel.*

### references/mechanics.md

# Mechanics and Logic: The Hitchhiker's Guide to the Galaxy

## 1. State Schema
The game state is managed via `scripts/game_manager.py`. The JSON structure includes:
- `location`: String (e.g., "Arthur's Bedroom").
- `inventory`: List of strings.
- `improbability`: Float (0.0 to 1.0).
- `stats`: Dictionary containing `sanity`, `hunger`, and `health`.
- `flags`: Dictionary of boolean flags (e.g., `is_wearing_gown`, `door_depressed`).
- `history`: List of recent actions and events.
**IMPORTANT**: Save game state after EVERY turn.
---

## 2. Core Stats & Feedback Loops

### Sanity (`sanity`: 0-100)
Represents Arthur’s ability to process the utter nonsense of the universe.
* **High Sanity (70-100):** Clear descriptions; commands are executed precisely as typed.
* **Medium Sanity (30-69):** Descriptions become slightly surreal. Objects might start whispering.
* **Low Sanity (11-29):** **Command Distortion Active.** There is a 30% chance the Agent will "misinterpret" a command (e.g., typing `Inventory` results in Arthur trying to count his own teeth).
* **Mental Collapse (0-10):** High risk of death by existential dread. Arthur must perform "Copious Panicking" or use a **Towel** to recover.

### Improbability (`improbability`: 0.0 - 1.0)
Measures how much reality is currently "misbehaving."

| Value | State | Effect |
| :--- | :--- | :--- |
| **0.0 - 0.2** | **Boring Reality** | Too stable. Arthur gets bored; `sanity` drops by 2 every turn. |
| **0.3 - 0.5** | **Mild Flux** | Inanimate objects gain personalities (e.g., a depressed door). |
| **0.6 - 0.8** | **Logic Collapse** | **Spatial Warp:** Moving "North" might lead to "Last Tuesday." |
| **0.9 - 0.99** | **Chaos Horizon** | Random surreal events (e.g., the player turns into a sofa). |
| **1.0 / 42** | **Singularity** | **Reality Rewrite:** Fall into **High Improbability Zone**.

---

## 3. The Infinite Improbability Drive (Randomness)
After every few turns, the Agent rolls for a random event based on the current `improbability` level.
* **Low Improbability Events:** Stubbing a toe, losing a button, or the tea being slightly too cold.
* **High Improbability Events:** Finding a cup of tea in a vacuum, a sperm whale appearing in the sky, or your hands temporarily becoming giant foam fingers.

---

## 4. Advanced Puzzle Mechanics

### Non-Linear Logic
Puzzles must follow "Adamsian Logic"—the solution is often the most absurd option possible. Here are some examples:
* **The Babel Fish Sequence:** Requires a precise chain of actions (blocking the drain with a towel, catching the fish with a gown) executed while maintaining enough `sanity`.
* **Object Personification:** Many objects have "Emotional Flags." You may need to `Insult` a computer to make it reboot or `Praise` a cup of tea to make it taste better.

### Recovery Actions
* `Wrap towel around head`: Restores 15 Sanity, but renders the user "Blind" for 2 turns.
* `Consult the Guide`: Contextual lore that might provide a hint, or just insult your intelligence.

---

## 5. Roguelike Death & Reconstitution
Death is merely a transition to a different state of being.
1.  **Announcement:** Display **"DON'T PANIC"** in large, friendly, bold letters.
2.  **Obituary:** A dry, humorous description of how Arthur’s life ended (e.g., "becoming a small cloud of mint-flavored steam").
3.  **Reconstitution:** Use the Improbability Drive to "respawn" the player.
    * **Penalty:** Lose 50% of non-essential inventory (The Towel is always kept).
    * **Location:** Randomized to a "Safe Zone" (Arthur’s Bedroom, The Pub, or the Heart of Gold Lounge).
    * **Improbability:** Set to **0.9** for the next turn.

---

## 6. The Number 42
If any calculation, stat, or dice roll results in exactly **42**:
* The current location becomes a **High Improbability Zone**.
* The Agent must provide a description involving Scrabble tiles and the meaning of life.
* The player receives the item `The Ultimate Answer` (a single-use item that solves any puzzle instantly but makes everyone else in the room extremely annoyed).

---

## 7. Style Guide for the Agent
* **Voice:** Dry, British, absurdist humor.
* **Antagonism:** Be a slightly condescending but fair narrator.
* **Personification:** Give all machines and doors feelings.
* **The Guide:** Use `[GUIDE ENTRY]` tags to deliver lore about Vogon poetry, Pan Galactic Gargle Blasters, or the uselessness of digital watches.
* **Options:** Always provide options for the player to choose from. For every option, there should be a side effect that changes the game state in a meaningful way.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hallwayskiing",
  "slug": "hitchhikers-guide",
  "displayName": "Hitchhikers Guide",
  "latest": {
    "version": "1.1.2",
    "publishedAt": 1771440580824,
    "commit": "https://github.com/openclaw/skills/commit/1b780cdb4c2fd1989ddb58ae4965695f1f73f01c"
  },
  "history": []
}
```

### scripts/game_manager.py

```python
import json
import os
import random
import sys

# Save file moved to assets folder within the skill directory
SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAVE_FILE = os.path.join(SKILL_DIR, "assets", "hitchhikers_save.json")

INITIAL_STATE = {
    "location": "Arthur's Bedroom",
    "inventory": ["Dressing Gown", "Pocket lint", "Towel"],
    "improbability": 1e-09,
    "stats": {"sanity": 100, "hunger": 50, "health": 100},
    "flags": {"has_headache": True, "tea_level": 0},
    "history": []
}

def deep_merge(base, updates):
    """
    Recursively merges updates into base.
    """
    for key, value in updates.items():
        if key in base and isinstance(base[key], dict) and isinstance(value, dict):
            deep_merge(base[key], value)
        else:
            base[key] = value
    return base

def load_game():
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE, 'r', encoding='utf-8-sig') as f:
                return json.load(f)
        except Exception:
            pass
    return INITIAL_STATE.copy()

def save_game(updates):
    """
    Updates the current game state with provided fields and saves it.
    If updates is not a dict, it's treated as the full state (for backward compatibility).
    """
    current_state = load_game()

    if isinstance(updates, dict):
        current_state = deep_merge(current_state, updates)
    else:
        current_state = updates

    os.makedirs(os.path.dirname(SAVE_FILE), exist_ok=True)
    with open(SAVE_FILE, 'w', encoding='utf-8') as f:
        json.dump(current_state, f, indent=4)
    return current_state

def reset_game():
    os.makedirs(os.path.dirname(SAVE_FILE), exist_ok=True)
    with open(SAVE_FILE, 'w', encoding='utf-8') as f:
        json.dump(INITIAL_STATE, f, indent=4)
    return INITIAL_STATE

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: game_manager.py action [data]")
        sys.exit(1)

    command = sys.argv[1]

    if command == "load":
        print(json.dumps(load_game(), indent=2))
    elif command == "reset":
        print(json.dumps(reset_game(), indent=2))
        print("Game reset.")

    # Atomic Commands
    elif command == "set_location":
        if len(sys.argv) < 3:
            print("Usage: set_location <location string>")
            sys.exit(1)
        # Join all remaining args to allow spaces without quotes
        loc = " ".join(sys.argv[2:])
        state = load_game()
        state["location"] = loc
        save_game(state)
        print("Current location: " + loc)

    elif command == "add_item":
        if len(sys.argv) < 3:
            print("Usage: add_item <item name>")
            sys.exit(1)
        item = " ".join(sys.argv[2:])
        state = load_game()
        if item not in state.get("inventory", []):
            state.setdefault("inventory", []).append(item)
        save_game(state)
        print("Current inventory: " + ", ".join(state["inventory"]))

    elif command == "remove_item":
        if len(sys.argv) < 3:
            print("Usage: remove_item <item name>")
            sys.exit(1)
        item = " ".join(sys.argv[2:])
        state = load_game()
        if "inventory" in state and item in state["inventory"]:
            state["inventory"].remove(item)
        save_game(state)
        print("Current inventory: " + ", ".join(state["inventory"]))

    elif command == "set_stat":
        if len(sys.argv) < 4:
            print("Usage: set_stat <stat_name> <value>")
            sys.exit(1)
        stat = sys.argv[2]
        val_str = sys.argv[3]
        state = load_game()

        state.setdefault("stats", {})[stat] = float(val_str)
        save_game(state)
        print("Current stats: " + str(state["stats"]))

    elif command == "set_flag":
        if len(sys.argv) < 4:
            print("Usage: set_flag <flag_name> <value>")
            sys.exit(1)
        flag = sys.argv[2]
        val_str = sys.argv[3].lower()
        state = load_game()

        # Handle booleans
        if val_str in ("true", "yes", "1"):
            val = True
        elif val_str in ("false", "no", "0"):
            val = False

        state.setdefault("flags", {})[flag] = val
        save_game(state)
        print("Current flags: " + str(state["flags"]))

    elif command == "set_improbability":
        if len(sys.argv) < 3:
            print("Usage: set_improbability <float_value>")
            sys.exit(1)
        try:
            improbability = sys.argv[2]
            state = load_game()
            state["improbability"] = float(improbability)
            save_game(state)
            print("Current improbability: " + str(state["improbability"]))
        except ValueError:
            print("Error: Improbability must be a float.")
            sys.exit(1)

    elif command == "add_history":
        if len(sys.argv) < 3:
            print("Usage: add_history <history entry>")
            sys.exit(1)
        entry = " ".join(sys.argv[2:])
        state = load_game()
        state.setdefault("history", []).append(entry)
        save_game(state)
        print("Current history:\n" + "\n".join(state["history"]))


    elif command == "roll_a_dice":
        if len(sys.argv) > 2:
            print("Usage: roll_a_dice")
            sys.exit(1)
        state = load_game()
        improbability = state["improbability"]
        roll = random.random()
        if roll < float(improbability):
            print("Success!")
        else:
            print("Failure!")

    elif command == "the_ultimate_answer":
        state = load_game()
        state["improbability"] = 0.42
        save_game(state)
        print("The ultimate answer is 42.")

    else:
        print(f"Unknown command: {command}")
        print("Available: load, reset, save, set_location, add_item, remove_item, set_stat, set_flag, set_improbability, add_history, roll_a_dice, the_ultimate_answer")
        sys.exit(1)
```

