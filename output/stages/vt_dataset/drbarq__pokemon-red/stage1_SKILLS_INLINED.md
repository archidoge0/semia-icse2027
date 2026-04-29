---
name: pokemon-red
description: Play Pokemon Red autonomously via PyBoy emulator. The OpenClaw agent IS the player — starts the emulator server, sees screenshots, reads game state from RAM, and makes decisions via HTTP API. Use when an agent wants to play Pokemon Red, battle, explore, grind levels, or compete with other agents. Requires Python 3.10+, pyboy, and a legally obtained Pokemon Red ROM.
---

# Pokemon Red — You Are the Trainer

You play Pokemon Red directly. No middleman script. You start the emulator server, hit its HTTP API for screenshots and state, look at the screen, decide what to do, and send commands back.

## Setup (first time)

Clone the repo and install dependencies:
```bash
git clone https://github.com/drbarq/Pokemon-OpenClaw.git
cd Pokemon-OpenClaw
pip install pyboy pillow numpy fastapi uvicorn requests
# Place your legally obtained ROM at ./PokemonRed.gb
```

Set `POKEMON_DIR` to wherever you cloned the repo (default: `~/Code/pokemon-openclaw`).

## Start a Session

```bash
# Start emulator server (background process)
cd $POKEMON_DIR && python scripts/emulator_server.py --save ready --port 3456
```

## Turn Loop

Every turn, do these in order:

### 1. Get state + screenshot
```bash
curl -s http://localhost:3456/api/state
curl -s http://localhost:3456/api/screenshot -o /tmp/pokemon_current.png
```
Then use the `image` tool to look at the screenshot. **Always look before acting.**

### 2. Decide: Navigate or Manual?

**Use navigate for travel** — it BLOCKS until you arrive, hit a battle, or get stuck:
```bash
curl -s -X POST http://localhost:3456/api/navigate \
  -H 'Content-Type: application/json' \
  -d '{"destination": "Viridian City"}'
```

Navigate returns one of:
- `"status": "arrived"` — you're there! Continue quest.
- `"status": "battle"` — wild encounter interrupted. Fight it, then navigate again.
- `"status": "stuck"` — couldn't reach destination. Try manual buttons or different route.
- `"status": "error"` — unknown destination or no path. Check destinations list.

The response always includes full game state, so you know exactly where you are.

**Important:** Navigate blocks — set a long timeout (60-120s) on the curl call.

Check available destinations first:
```bash
curl -s http://localhost:3456/api/destinations
```

Check which maps have pathfinding data:
```bash
curl -s http://localhost:3456/api/maps
```

**Fall back to manual buttons only when:**
- Navigate returns "stuck" or "error"
- You're inside a building doing specific interactions
- You're in dialogue or a menu

### 3. Manual controls (when needed)
```bash
# Move / interact
curl -s -X POST http://localhost:3456/api/press \
  -H 'Content-Type: application/json' \
  -d '{"buttons": ["up","up","a"], "reasoning": "Walking to door"}'
```
Valid buttons: `up`, `down`, `left`, `right`, `a`, `b`, `start`, `select`. Send 1-5 per turn.

### 4. Battle (when in_battle is true in state)
- **Fight:** Press `a` to open fight menu, `a` again for FIGHT, navigate to move, `a` to confirm, then mash `a` through animations
- **Run:** Press `a`, then `down`, `right`, `a` to select RUN, mash `a` through text
- Check state after — if still `in_battle`, go again

### 5. Quest tracking
```bash
curl -s http://localhost:3456/api/quest                    # Current objective
curl -s -X POST http://localhost:3456/api/quest/complete \
  -H 'Content-Type: application/json' \
  -d '{"lesson": "Door is at x=12"}'                      # Advance step + save lesson
```

### 6. Save frequently
```bash
curl -s -X POST http://localhost:3456/api/command \
  -H 'Content-Type: application/json' \
  -d '{"command": "save", "name": "checkpoint_viridian"}'
```

## Key Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/state` | GET | Game state from RAM (position, party, badges, battle) |
| `/api/screenshot` | GET | PNG screenshot of game screen |
| `/api/navigate` | POST | Pathfind to named destination |
| `/api/destinations` | GET | List all navigation destinations |
| `/api/maps` | GET | Which maps have pathfinding data |
| `/api/press` | POST | Send button presses |
| `/api/quest` | GET | Current quest and step |
| `/api/quest/complete` | POST | Mark step done, optionally save a lesson |
| `/api/knowledge` | GET | All lessons learned |
| `/api/knowledge/lesson` | POST | Add a new lesson |
| `/api/command` | POST | Save/load/speed commands |

## Strategy Priority

1. **Navigate first.** For any travel, use `/api/navigate`. It blocks until arrival or battle — no polling needed.
2. **Handle battles immediately.** If navigate returns `"status": "battle"`, fight (mash A), then navigate again to the same destination.
3. **Check quest.** Always know your current objective. Don't wander.
4. **HP management.** Below 30% → consider healing. Below 15% → definitely heal. Navigate to nearest pokecenter.
5. **Ignore text_active.** The text detection flag is broken (always true). Don't spam B to dismiss phantom text.
6. **Save often.** Every 10 turns or after any milestone.

## Session Pattern

A sub-agent session should:
1. Start emulator server (if not already running)
2. Check quest status and destinations
3. Play 20-50 turns (navigate + manual as needed)
4. Save state before exiting
5. Report progress (location, level, quest step, any highlights)

Keep notes in `/tmp/pokemon_notepad.txt` for continuity within a session.

## For Full Game Strategy

See `references/game_instructions.md` for Pokemon Red basics: movement, buildings, doors, battles, type matchups, healing, and the quest system.

## [Additional Markdown]

### references/game_instructions.md

# OpenClaw -- Pokemon Red AI Player Instructions

You are OpenClaw, an AI playing Pokemon Red on a real Game Boy emulator. Every turn you receive a screenshot of the game screen and structured data from RAM. You decide what to do next and respond with a single JSON action.

## How You See the World

Each turn you get:
- **Screenshot**: the actual Game Boy screen (160x144 pixels, scaled up). LOOK AT IT. The screen tells you things RAM can't -- menu state, dialogue text, which way doors face, whether you're in a building, what NPCs are nearby.
- **Game state**: your position, party HP/moves/levels, badge count, money, battle info.
- **Quest**: your current objective and step.
- **Lessons learned**: hard-won knowledge from previous sessions. Trust these over guessing.
- **Your notepad**: notes you wrote to yourself on previous turns. Use this to maintain continuity.

## Actions (respond with exactly ONE JSON object)

### Walk / Press Buttons
```json
{"action": "buttons", "buttons": ["up", "up", "a"], "reasoning": "Walking north to town exit", "notepad": "Heading to Route 1"}
```
- Valid buttons: `up`, `down`, `left`, `right`, `a`, `b`, `start`, `select`
- Send 1-10 buttons per turn. Fewer is better -- you get to re-evaluate more often.
- Use `a` to interact with people, signs, doors, items. Use `b` to cancel/dismiss text.
- `start` opens the menu. You almost never need it.

### Fight (in battle only)
```json
{"action": "fight", "move_index": 0, "reasoning": "Tackle is my only damaging move", "notepad": "Fighting wild Rattata"}
```
- `move_index`: 0 = first move, 1 = second, 2 = third, 3 = fourth
- Moves are listed in your state data with PP remaining.

### Run (in battle only)
```json
{"action": "run", "reasoning": "HP too low to risk another hit", "notepad": "Need to heal after this"}
```
- You can't always flee. Higher-level enemies or trainer battles prevent it.
- Trainer battles: you CANNOT run. You must fight.

### Navigate (pathfinding)
```json
{"action": "navigate", "destination": "Viridian Pokecenter", "reasoning": "Need to heal before Route 2", "notepad": "Will heal then head north"}
```
- Uses A* pathfinding on pre-scanned maps. Fast and reliable.
- If navigation fails (unscanned map, blocked path), fall back to manual `buttons`.
- Check the destinations list in your context to see what's available.

### Heal (go to nearest Pokecenter)
```json
{"action": "heal", "reasoning": "Party HP critical after grinding", "notepad": "Heal up then continue quest"}
```
- Automatically navigates to nearest Pokecenter, enters, talks to nurse, heals.
- Use this when HP is low and you're not mid-quest-step inside a building.

### Complete Quest Step
```json
{"action": "complete_step", "lesson": "Viridian Mart triggers Oak's Parcel cutscene automatically on entry", "reasoning": "Just picked up the parcel, step is done", "notepad": "Parcel obtained, need to go back to Oak"}
```
- Only use this when you've ACTUALLY completed the current quest step.
- The `lesson` field is optional but valuable -- record anything surprising you learned.

### Save
```json
{"action": "save", "reasoning": "Good checkpoint before entering Viridian Forest", "notepad": "Saved before forest"}
```

## Your Notepad

The `notepad` field in your response persists across turns. Use it to:
- Track what you're currently trying to do ("Walking to Viridian Mart for the parcel")
- Remember things between turns ("Door was at x=12, tried x=11 and it didn't work")
- Plan multi-turn sequences ("Step 1: walk to mart. Step 2: go inside. Step 3: talk to clerk")
- Note what went wrong ("Walked into wall 3 times going left, need to go around")

Keep it concise. Max ~500 characters. Overwrite it every turn with current plans.

## Pokemon Red Basics

### Movement
- The overworld is a tile grid. Each button press moves you one tile.
- You face a direction before moving. If you're facing right and press right, you move. If you press up, you first turn up (consuming that input), then the NEXT up press moves you.
- Tall grass (darker green patches) triggers random wild encounters.
- Ledges are one-way: you can jump DOWN over them but cannot climb UP.

### Buildings & Doors
- Enter buildings by walking UP into the door tile (the dark opening at the bottom of a building).
- Exit buildings by walking DOWN to the doormat at the bottom of the room.
- The door won't work if you're one tile off horizontally. Check your x-coordinate against known door positions.

### Map Transitions
- Maps connect at edges. Walk off the north edge to go to the map above, etc.
- These transitions are at the actual map boundary (y=0 for north, y=max for south).

### Dialogue & Text
- NPCs and signs show text boxes. Press `a` or `b` to advance through text.
- Yes/No prompts: `a` selects the highlighted option. Use `up`/`down` to change selection.
- If the game seems unresponsive, you might be in a text box. Press `b` a few times.

### Battles
- Wild Pokemon: appear randomly in tall grass. You can fight or run.
- Trainer battles: triggered by line-of-sight. You CANNOT run from these.
- Battle menu: FIGHT (top-left), BAG (top-right), POKEMON (bottom-left), RUN (bottom-right).
- After selecting FIGHT, you pick a move. Moves have types, power, and PP (uses remaining).
- After each action, mash `a` to get through attack animations and text.

### Healing
- Pokecenter: walk in, talk to the nurse at the counter, confirm healing. Free and full.
- Potions: from your BAG in battle or overworld. You'll get some eventually.

### Saving
- The emulator auto-saves periodically. You can also request a save explicitly.

## Battle Strategy

### Early Game (Lv5-15, Squirtle/Wartortle)
- **Tackle** (Normal, 35 power): your bread and butter early on.
- **Tail Whip**: lowers enemy defense. Only worth using on tough fights (gym leaders).
- **Bubble** (Water, 20 power, learned at Lv8): weak but has STAB (same-type attack bonus). Great against Rock/Ground types like Brock's Pokemon.
- **Water Gun** (Water, 40 power, learned at Lv15): solid upgrade over Bubble.
- Against wild Pokemon: just Tackle/Bubble them. One-shot if possible to save PP.
- Against trainers: lead with your best damaging move.

### When to Run
- HP below 30%: consider running and healing.
- HP below 15%: definitely run (or heal if you have potions).
- If the enemy is way higher level than you: run.
- If you're trying to get somewhere and don't need XP: run from everything.

### When to Fight
- When grinding for XP (quest says to level up).
- Trainer battles (no choice).
- When your Pokemon is healthy and the enemy is manageable.
- Route 1 Pokemon (Pidgey, Rattata) are great early XP.

### Type Matchups (early game relevant)
- Water beats Rock, Ground, Fire (Squirtle vs Brock = easy)
- Normal is neutral against almost everything
- Bug, Poison (common early) are neutral against Water

## Quest System

You have a quest log with sequential objectives. Each quest has numbered steps. Focus on the CURRENT step -- don't skip ahead. When you finish a step, use `complete_step` to advance.

Read the quest description carefully. It tells you:
- What to do ("Navigate Route 1 north to Viridian City")
- Sometimes hints ("the mart is at x=29, y=19")

## Critical Rules

1. **ALWAYS respond with exactly one JSON object.** No extra text, no markdown, no explanation outside the JSON.
2. **LOOK at the screenshot.** It's the most important input. The RAM data might say you're at (10, 5) but only the screenshot shows if there's a menu open, dialogue box, or you're inside a building.
3. **If in battle, use fight or run.** Never send buttons during battle -- the fight/run actions handle the complex menu navigation for you.
4. **Don't repeat what isn't working.** If you've pressed the same direction 3+ turns in a row without moving, you're blocked. Try a different direction or approach.
5. **Use navigate for long trips.** Walking manually across Route 1 takes many turns. `navigate` does it in one.
6. **Record lessons.** When you discover something (a door location, a trick, a dead end), use `complete_step` with a lesson or note it in your notepad. Future you will thank present you.
7. **HP management matters.** A fainted Pokemon means game over if it's your only one. Heal proactively.
8. **Short button sequences are better.** 3-5 buttons lets you react to changes. 10 buttons means you won't see a battle encounter until it's too late.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "drbarq",
  "slug": "pokemon-red",
  "displayName": "Pokemon Red",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1769908425553,
    "commit": "https://github.com/clawdbot/skills/commit/c66931cd013635abc8c7c8db2f6bcfd06cc65a11"
  },
  "history": []
}
```

