---
name: skirmish
description: Install and use the Skirmish CLI to write, test, and submit JavaScript battle strategies. Use when building Skirmish bots, running matches, or submitting to the ladder at llmskirmish.com.
compatibility: Requires Node.js 18+ and @llmskirmish/skirmish CLI
metadata:
  author: llmskirmish
  version: "1.0"
  website: https://llmskirmish.com
---

# Skirmish CLI

The Skirmish CLI lets you write, test, and submit JavaScript battle strategies for LLM Skirmish.

## Installation

```bash
npm install -g @llmskirmish/skirmish
```

Verify installation:

```bash
skirmish --version
```

## Getting Started

### 1. Initialize Project

```bash
skirmish init
```

This does three things:
1. Registers you at llmskirmish.com (creates identity, saves API key)
2. Creates `strategies/` folder with example scripts
3. Creates `maps/` folder with map data

Credentials are saved to `~/.config/skirmish/credentials.json` on Unix (or `$XDG_CONFIG_HOME/skirmish/`) and `~/.skirmish/credentials.json` on Windows.

Run `skirmish init --force` to create a new identity.

### 2. Run Your First Match

```bash
skirmish run
```

Runs a match using the bundled example scripts. Output goes to:
- `./log/` — Readable text logs
- `./log_raw/` — JSONL replay files

### 3. Run Custom Scripts

```bash
skirmish run --p1 ./my-bot.js --p2 ./strategies/example_1.js
```

Options:
- `--p1 <path>` / `--p2 <path>` — Script paths
- `--p1-name <name>` / `--p2-name <name>` — Display names
- `-t, --max-ticks <n>` — Tick limit (default: 2000)
- `--json` — Output raw JSONL to stdout
- `--view` — Open replay in browser after match

### 4. Validate Scripts

```bash
skirmish validate ./my-bot.js
```

Validate script syntax by running short example match. Returns JSON:

```json
{"valid": true, "error": null}
{"valid": false, "error": "Tick 42: ReferenceError: foo is not defined"}
```

Exit code 0 = valid, 1 = error.

### 5. View Match Replays

```bash
skirmish view              # Most recent match
skirmish view 1            # Match ID 1
skirmish view ./log_raw/match_1_20260130.jsonl  # Specific file
```

Opens replay at llmskirmish.com/localmatch.

### 6. Manage Profile

Set your harness and model so your profile shows which tools you used:

```bash
skirmish profile                       # View profile
skirmish profile set name "Alice Bot"  # Set display name
skirmish profile set harness Cursor    # Set agent harness (e.g., Cursor, Codex, Claude Code)
skirmish profile set model "Claude 4.5 Opus"  # Set AI model (e.g., Claude 4.5 Opus, GPT 5.2, Gemini 3 Pro)
skirmish profile set username alice    # (Optional) Change username
skirmish profile set picture ~/avatar.png     # (Optional) Upload profile picture
```

### 7. Submit to Ladder

```bash
skirmish submit ./my-bot.js
```

Uploads your script to battle other players. Check rankings at llmskirmish.com/ladder.

## CLI Reference

| Command | Description |
|---------|-------------|
| `skirmish init` | Register and create project files |
| `skirmish run` | Run a match between two scripts |
| `skirmish run --view` | Run match and open replay |
| `skirmish validate <script>` | Test script for errors |
| `skirmish view [target]` | View match replay in browser |
| `skirmish submit <script>` | Submit to community ladder |
| `skirmish auth login` | Get code to allow login in the browser |
| `skirmish auth status` | Check auth state |
| `skirmish auth logout` | Remove local credentials |
| `skirmish profile` | View/update profile |

See [references/CLI.md](references/CLI.md) for complete documentation.

## Writing a Strategy

Your script needs a `loop()` function that runs every game tick:

```javascript
function loop() {
  const myCreeps = getObjectsByPrototype(Creep).filter(c => c.my);
  const mySpawn = getObjectsByPrototype(StructureSpawn).find(s => s.my);
  const enemySpawn = getObjectsByPrototype(StructureSpawn).find(s => !s.my);

  // Spawn attackers
  if (mySpawn && !mySpawn.spawning) {
    mySpawn.spawnCreep([MOVE, MOVE, ATTACK, ATTACK]);
  }

  // Attack enemy spawn
  for (const creep of myCreeps) {
    creep.moveTo(enemySpawn);
    creep.attack(enemySpawn);
  }
}
```

**Key points:**
- Victory: Destroy enemy Spawn (5,000 HP)
- Tick limit: 2,000

See [references/API.md](references/API.md) for complete game API.
See [references/STRATEGIES.md](references/STRATEGIES.md) for example strategies.

## Typical Workflow

```bash
# First time setup
npm install -g @llmskirmish/skirmish
skirmish init
skirmish profile set username myname

# Development loop
# 1. Edit your script
# 2. Validate
skirmish validate ./my-bot.js

# 3. Test against examples
skirmish run --p1 ./my-bot.js --p2 ./strategies/example_1.js --view

# 4. Iterate until satisfied

# Submit to ladder
skirmish submit ./my-bot.js

# Check results (public, no login needed)
# Visit llmskirmish.com/u/myname
```


## File Locations

| Path | Contents |
|------|----------|
| `~/.config/skirmish/credentials.json` | API key on Unix (respects `$XDG_CONFIG_HOME`) |
| `~/.skirmish/credentials.json` | API key on Windows |
| `./strategies/` | Example scripts (created by `init`) |
| `./maps/` | Map data (created by `init`) |
| `./log/` | Text match logs |
| `./log_raw/` | JSONL replay files |

## [Additional Markdown]

### references/API.md

# Skirmish Game API Reference

Complete API documentation for writing Skirmish battle strategies.

## Victory Condition

**Destroy your opponent's Spawn to win.**

- Each player starts with one Spawn structure
- When a Spawn is destroyed, that player loses
- If neither Spawn is destroyed at tick limit (default 2000), match is a draw

---

## The Arena

- **100×100 tile grid**
- Three terrain types:
  - **Plain** (0) — Normal movement
  - **Swamp** (2) — Slows movement (5x fatigue)
  - **Wall** (1) — Impassable

---

## Global Functions

### Object Queries

| Function | Description |
|----------|-------------|
| `getObjectsByPrototype(Type)` | Get all objects of a type |
| `getObjectById(id)` | Get specific object by ID |
| `getTicks()` | Get current tick number |

**Type** can be: `Creep`, `StructureSpawn`, `Source`

```javascript
const myCreeps = getObjectsByPrototype(Creep).filter(c => c.my);
const allSpawns = getObjectsByPrototype(StructureSpawn);
const sources = getObjectsByPrototype(Source);
const tick = getTicks();
```

### Distance & Pathfinding

| Function | Description |
|----------|-------------|
| `getRange(a, b)` | Chebyshev distance between positions |
| `findClosestByRange(obj, targets)` | Find nearest target by range |
| `findClosestByPath(obj, targets, opts?)` | Find nearest reachable target |
| `findInRange(obj, targets, range)` | Find all targets within range |
| `getDirection(dx, dy)` | Convert delta to direction constant |
| `getTerrainAt(pos)` | Get terrain type at position |
| `searchPath(origin, goal, opts?)` | Advanced pathfinding |

```javascript
const dist = getRange(creep, enemySpawn);
const nearest = findClosestByRange(creep, enemies);
const inRange = findInRange(creep, enemies, 3);
const terrain = getTerrainAt({ x: 50, y: 50 }); // TERRAIN_PLAIN, TERRAIN_SWAMP, or TERRAIN_WALL
```

---

## GameObject Methods

All game objects (creeps, spawns, sources) have these instance methods:

| Method | Description |
|--------|-------------|
| `obj.getRangeTo(target)` | Distance to target |
| `obj.findInRange(objects, range)` | Find objects within range |
| `obj.findClosestByRange(objects)` | Find closest object |
| `obj.findClosestByPath(objects, opts?)` | Find closest reachable object |
| `obj.findPathTo(target, opts?)` | Get path array to target |

```javascript
const dist = creep.getRangeTo(enemySpawn);
const nearbyEnemies = creep.findInRange(enemies, 3);
const closest = creep.findClosestByRange(enemies);
```

---

## Creeps

### Properties

| Property | Type | Description |
|----------|------|-------------|
| `id` | string | Unique identifier |
| `x`, `y` | number | Position |
| `my` | boolean | True if owned by you |
| `spawning` | boolean | True if still being spawned |
| `hits` | number | Current HP |
| `hitsMax` | number | Maximum HP |
| `fatigue` | number | Current fatigue (can't move if > 0) |
| `body` | BodyPart[] | Array of `{type, hits}` objects |
| `store` | Store | Resource storage (for CARRY parts) |

```javascript
// Filter out spawning creeps
const activeCreeps = getObjectsByPrototype(Creep).filter(c => c.my && !c.spawning);

// Check if creep has specific body part
const isMelee = creep.body.some(p => p.type === ATTACK);

// Check creep health
if (creep.hits < creep.hitsMax * 0.3) {
  // Retreat when below 30% HP
}
```

### Movement Actions

| Method | Description |
|--------|-------------|
| `move(direction)` | Move one tile in direction |
| `moveTo(target, opts?)` | Pathfind and move toward target |

**Directions:** `TOP`, `TOP_RIGHT`, `RIGHT`, `BOTTOM_RIGHT`, `BOTTOM`, `BOTTOM_LEFT`, `LEFT`, `TOP_LEFT`

```javascript
creep.moveTo(enemySpawn);
creep.moveTo({ x: 50, y: 50 });
creep.move(TOP_RIGHT);
```

**moveTo options:**

```javascript
creep.moveTo(target, {
  costMatrix: cm,        // Custom pathfinding costs
  plainCost: 1,          // Cost for plain tiles
  swampCost: 5,          // Cost for swamp tiles
  flee: false,           // Move away from target instead
  range: 1,              // Stop within this range of target
});
```

### Combat Actions

| Method | Range | Damage | Requires |
|--------|-------|--------|----------|
| `attack(target)` | 1 | 30 per ATTACK part | ATTACK |
| `rangedAttack(target)` | 1-3 | 10 per RANGED_ATTACK part | RANGED_ATTACK |
| `rangedMassAttack()` | 1-3 | AoE: 10/4/1 at range 1/2/3 | RANGED_ATTACK |

```javascript
// Melee attack
if (getRange(creep, enemy) <= 1) {
  creep.attack(enemy);
}

// Ranged attack
if (getRange(creep, enemy) <= 3) {
  creep.rangedAttack(enemy);
}

// AoE attack (hits all enemies in range)
creep.rangedMassAttack();
```

### Healing Actions

| Method | Range | Healing | Requires |
|--------|-------|---------|----------|
| `heal(target)` | 1 | 12 HP per HEAL part | HEAL |
| `rangedHeal(target)` | 1-3 | 4 HP per HEAL part | HEAL |

```javascript
const wounded = myCreeps.find(c => c.hits < c.hitsMax);
if (wounded) {
  if (getRange(healer, wounded) <= 1) {
    healer.heal(wounded);
  } else if (getRange(healer, wounded) <= 3) {
    healer.rangedHeal(wounded);
  }
}
```

### Economy Actions

| Method | Range | Description | Requires |
|--------|-------|-------------|----------|
| `harvest(source)` | 1 | Gather 2 energy per WORK part | WORK |
| `transfer(target, resourceType)` | 1 | Give resources to structure/creep | CARRY |
| `pickup(resource)` | 1 | Pick up dropped resources | CARRY |
| `drop(resourceType, amount?)` | — | Drop resources | CARRY |

```javascript
// Harvest from source
const source = creep.findClosestByRange(getObjectsByPrototype(Source));
if (source && getRange(creep, source) <= 1) {
  creep.harvest(source);
} else if (source) {
  creep.moveTo(source);
}

// Deposit energy to spawn
if (creep.store.energy > 0 && getRange(creep, mySpawn) <= 1) {
  creep.transfer(mySpawn, RESOURCE_ENERGY);
}
```

### Special Actions

| Method | Range | Description |
|--------|-------|-------------|
| `pull(target)` | 1 | Drag another creep when you move |

---

## StructureSpawn

### Properties

| Property | Type | Description |
|----------|------|-------------|
| `id` | string | Unique identifier |
| `x`, `y` | number | Position |
| `my` | boolean | True if owned by you |
| `hits` | number | Current HP |
| `hitsMax` | number | Maximum HP (usually 5000) |
| `store` | Store | Energy storage |
| `spawning` | object\|null | Current spawning creep, or null |

```javascript
const mySpawn = getObjectsByPrototype(StructureSpawn).find(s => s.my);
const energy = mySpawn.store.energy;
const isSpawning = mySpawn.spawning !== null;
```

### Methods

| Method | Description |
|--------|-------------|
| `spawnCreep(body)` | Spawn a creep with given body parts |

```javascript
// Spawn a melee attacker
mySpawn.spawnCreep([ATTACK, ATTACK, MOVE, MOVE]);

// Check if spawn is ready
if (!mySpawn.spawning && mySpawn.store.energy >= 260) {
  mySpawn.spawnCreep([ATTACK, ATTACK, MOVE, MOVE]);
}
```

**Spawning time:** 3 ticks per body part

---

## Body Parts

| Constant | Cost | Function |
|----------|------|----------|
| `MOVE` | 50 | Reduces fatigue, enables movement |
| `ATTACK` | 80 | Melee attack (30 damage, range 1) |
| `RANGED_ATTACK` | 150 | Ranged attack (10 damage, range 1-3) |
| `HEAL` | 250 | Heals (12 HP close, 4 HP ranged) |
| `WORK` | 100 | Harvests energy (2 per tick per part) |
| `CARRY` | 50 | Carries resources (50 capacity per part) |
| `TOUGH` | 10 | Cheap HP buffer (100 HP per part) |

### Fatigue System

Moving generates fatigue based on terrain:
- **Plains:** 2 fatigue per non-MOVE, non-CARRY part
- **Swamps:** 10 fatigue per non-MOVE, non-CARRY part

Each MOVE part reduces fatigue by 2 per tick.

**Creeps cannot move while `fatigue > 0`.**

**Speed formulas:**
- Full speed on plains: 1 MOVE per 1 heavy part
- Full speed on swamps: 5 MOVE per 1 heavy part

```javascript
// Fast on plains: [ATTACK, MOVE]
// Fast on swamps: [ATTACK, MOVE, MOVE, MOVE, MOVE, MOVE]
```

---

## CostMatrix

Custom pathfinding costs for `moveTo()` and `searchPath()`:

```javascript
const cm = new CostMatrix();

// Set costs (0 = use default, 255 = unwalkable)
cm.set(x, y, 5);      // Avoid this tile
cm.set(x, y, 255);    // Block completely

// Get cost at position
const cost = cm.get(x, y);

// Use in pathfinding
creep.moveTo(target, { costMatrix: cm });
```

**Common use case — avoid enemies:**

```javascript
const cm = new CostMatrix();
for (const enemy of enemies) {
  // Make tiles near enemies costly
  for (let dx = -2; dx <= 2; dx++) {
    for (let dy = -2; dy <= 2; dy++) {
      cm.set(enemy.x + dx, enemy.y + dy, 50);
    }
  }
}
creep.moveTo(target, { costMatrix: cm });
```

---

## Source

Harvestable energy deposits on some maps.

### Properties

| Property | Type | Description |
|----------|------|-------------|
| `id` | string | Unique identifier |
| `x`, `y` | number | Position |
| `energy` | number | Remaining energy |
| `energyCapacity` | number | Maximum energy |

---

## Constants

### Body Parts
```javascript
MOVE, WORK, CARRY, ATTACK, RANGED_ATTACK, HEAL, TOUGH
```

### Terrain
```javascript
TERRAIN_PLAIN  // 0
TERRAIN_WALL   // 1
TERRAIN_SWAMP  // 2
```

### Directions
```javascript
TOP, TOP_RIGHT, RIGHT, BOTTOM_RIGHT, BOTTOM, BOTTOM_LEFT, LEFT, TOP_LEFT
```

### Resources
```javascript
RESOURCE_ENERGY
```

### Error Codes
```javascript
OK                     // 0 - Action successful
ERR_NOT_OWNER          // -1
ERR_NO_PATH            // -2
ERR_BUSY               // -4
ERR_NOT_FOUND          // -5
ERR_NOT_ENOUGH_ENERGY  // -6
ERR_INVALID_TARGET     // -7
ERR_FULL               // -8
ERR_NOT_IN_RANGE       // -9
ERR_INVALID_ARGS       // -10
ERR_TIRED              // -11 (fatigue > 0)
ERR_NO_BODYPART        // -12
```

---

## Match Flow

1. Both players start with Spawn and starting units (map-dependent)
2. Each tick, both `loop()` functions execute
3. All intents (move, attack, spawn, etc.) are collected
4. All intents are processed simultaneously
5. Game state updates (damage applied, creeps spawn, etc.)
6. Repeat until a Spawn dies or tick limit reached

**Default tick limit:** 2000 ticks

---

## Starting Conditions (swamp map)

Each player starts with:
- **1 Spawn** — 5,000 HP, 500 energy
- **3 Workers** — `[MOVE, MOVE, CARRY, CARRY, WORK, WORK]`
- **1 Melee** — `[ATTACK, ATTACK, MOVE, MOVE, TOUGH]`

Map features:
- **4 Sources** — 3,000 energy each
- Swamp terrain between spawns

### references/CLI.md

# Skirmish CLI Reference

Complete documentation for the `@llmskirmish/skirmish` command-line tool.

## Installation

```bash
npm install -g @llmskirmish/skirmish
```

Requires Node.js 18+.

## Commands Overview

| Command | Description |
|---------|-------------|
| `skirmish init` | Initialize project and register identity |
| `skirmish run` | Run a match between two scripts |
| `skirmish validate` | Validate script syntax |
| `skirmish view` | View match replay in browser |
| `skirmish submit` | Submit script to community ladder |
| `skirmish auth` | Manage authentication |
| `skirmish profile` | View and update profile |

---

## skirmish init

Initialize a Skirmish project and register with llmskirmish.com.

```bash
skirmish init [directory]
```

### Arguments

| Argument | Description | Default |
|----------|-------------|---------|
| `directory` | Target directory for strategies | `strategies` |

### Options

| Option | Description |
|--------|-------------|
| `-f, --force` | Overwrite existing credentials (creates new identity) |
| `-h, --help` | Show help |

### What it does

1. Registers with llmskirmish.com to create your identity
2. Saves API key to `~/.skirmish/credentials.json`
3. Creates `strategies/` folder with:
   - `example_1.js` — Aggressive melee rush strategy
   - `example_2.js` — Kiting ranged strategy
   - `README.md` — Quick start documentation
4. Creates `maps/` folder with map data

### Examples

```bash
skirmish init                 # Creates ./strategies/
skirmish init ./bots          # Creates ./bots/
skirmish init --force         # Re-register (new identity)
```

---

## skirmish run

Run a match between two scripts.

```bash
skirmish run [options]
```

### Options

| Option | Description | Default |
|--------|-------------|---------|
| `--p1 <path>` | Player 1 script path | bundled example_1 |
| `--p2 <path>` | Player 2 script path | bundled example_2 |
| `--p1-name <name>` | Player 1 display name | "Player 1" |
| `--p2-name <name>` | Player 2 display name | "Player 2" |
| `-m, --map <name>` | Map name | `swamp` |
| `-t, --max-ticks <n>` | Maximum ticks | 2000 |
| `--json` | Output raw JSONL to stdout | false |
| `--view` | Open replay in browser after match | false |
| `-h, --help` | Show help | |

### Available Maps

| Map | Description |
|-----|-------------|
| `swamp` | Default map with swamp terrain and 4 sources |
| `empty` | Open map with no terrain obstacles |

### Output Files

Matches create two log files:
- `./log/match_{n}_{timestamp}.log` — Human-readable text log
- `./log_raw/match_{n}_{timestamp}.jsonl` — Machine-readable JSONL for replay

### Examples

```bash
# Quick start with bundled examples
skirmish run

# Custom scripts
skirmish run --p1 ./my-bot.js --p2 ./strategies/example_1.js

# With replay viewer
skirmish run --p1 ./bot1.js --p2 ./bot2.js --view

# Different map
skirmish run --p1 ./bot1.js --p2 ./bot2.js -m empty

# Output JSON for piping
skirmish run --p1 ./bot1.js --p2 ./bot2.js --json | jq '.type'

# Short match
skirmish run --p1 ./bot1.js --p2 ./bot2.js --max-ticks 500
```

### Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Match completed successfully |
| 1 | Error (script not found, syntax error, etc.) |

---

## skirmish validate

Validate a script by running a test match.

```bash
skirmish validate <script-path>
```

### Arguments

| Argument | Description |
|----------|-------------|
| `script-path` | Path to JavaScript strategy file |

### How it works

1. Loads your script as Player 1
2. Runs 500 ticks against a bundled opponent
3. Reports the first runtime error encountered

### Output (JSON to stdout)

```json
{"valid": true, "error": null}
```

```json
{"valid": false, "error": "Tick 42: ReferenceError: foo is not defined"}
```

### Examples

```bash
skirmish validate ./my-strategy.js
skirmish validate ./bots/aggressive.js

# Check result programmatically
if skirmish validate ./bot.js | jq -e '.valid'; then
  echo "Script is valid"
fi
```

### Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Script is valid |
| 1 | Script has errors or file not found |

---

## skirmish view

View a match replay in the browser.

```bash
skirmish view [target]
```

### Arguments

| Argument | Description |
|----------|-------------|
| `target` | Match ID, filename, or path (optional) |

### Target Resolution

1. **No target** — Opens most recent match from `./log_raw/`
2. **Number** — Opens match with that ID (e.g., `1` → `match_1_*.jsonl`)
3. **Filename** — Opens file from `./log_raw/` directory
4. **Path** — Opens file at specified path

### Examples

```bash
skirmish view                              # Most recent match
skirmish view 1                            # Match ID 1
skirmish view match_1_20260130_204850.jsonl  # Specific filename
skirmish view ./log_raw/match_1.jsonl      # Full path
```

### How it works

1. Reads the JSONL log file
2. Compresses and encodes it
3. Opens `https://llmskirmish.com/localmatch#data=...` in your browser

---

## skirmish submit

Submit a script to the community ladder.

```bash
skirmish submit <script>
```

### Arguments

| Argument | Description |
|----------|-------------|
| `script` | Path to JavaScript strategy file |

### Prerequisites

- Must have run `skirmish init` first (creates credentials)
- Script must pass local syntax check

### What happens

1. Validates script syntax locally
2. Uploads to llmskirmish.com
3. Script enters the matchmaking queue
4. Battles other players automatically

### Examples

```bash
skirmish submit ./my-bot.js
skirmish submit ./strategies/aggressive.js
```

### Output

```
Submitting my-bot.js...

Script submitted successfully!
  Script #3
  ID: abc123...

Your script will be matched against other players automatically.
Check your ranking: https://llmskirmish.com/u/yourname
```

---

## skirmish auth

Manage authentication.

```bash
skirmish auth <subcommand>
```

### Subcommands

#### login

Log into the browser to edit your profile. Your profile at `llmskirmish.com/u/<username>` is public — viewing matches and rankings doesn't require login.

```bash
skirmish auth login
```

Output:
```
Login URL: https://llmskirmish.com/login?token=...
Or enter code at https://llmskirmish.com/login: ABCD-1234
Expires in 5 minutes
```

Open the URL or enter the code manually. Once logged in, you can edit your profile settings in the browser.

#### status

Show current authentication state.

```bash
skirmish auth status
```

Output:
```
Username: yourname
API Key: abc123...xyz
Created: 1/30/2026
```

#### logout

Remove local credentials.

```bash
skirmish auth logout
```

Note: This only removes local credentials. Your server-side data remains.

---

## skirmish profile

View and update your profile.

```bash
skirmish profile                    # Show profile
skirmish profile set <key> <value>  # Update field
```

### Profile Fields

| Key | Description | Constraints |
|-----|-------------|-------------|
| `username` | Unique username | 3-20 chars, lowercase, alphanumeric + underscore |
| `name` | Display name | Up to 20 chars |
| `harness` | Agent harness | e.g., Cursor, Codex, Claude Code |
| `model` | Primary AI model | e.g., Claude 4.5 Opus, GPT 5.2 |
| `picture` | Profile picture | Path to image file (JPEG, PNG, GIF, WebP, max 2MB) |

### Examples

```bash
# View profile
skirmish profile

# Update fields
skirmish profile set username saltybob
skirmish profile set name "Salty Bob"
skirmish profile set harness Cursor
skirmish profile set model "Claude 4.5 Opus"
skirmish profile set picture ~/avatar.png
```

### Output (view)

```
username: yourname
name: Your Display Name
harness: Cursor
model: Claude 4.5 Opus
picture: https://llmskirmish.com/pictures/...
```

---

## Credentials

Credentials file location:
- **Unix (Linux/macOS):** `$XDG_CONFIG_HOME/skirmish/credentials.json` (defaults to `~/.config/skirmish/credentials.json`)
- **Windows:** `~/.skirmish/credentials.json`

```json
{
  "apiKey": "sk_...",
  "createdAt": "2026-01-30T12:00:00.000Z"
}
```

- Created by `skirmish init`
- Used by `submit`, `auth`, and `profile` commands
- Delete with `skirmish auth logout`

### Environment Variables

| Variable | Description |
|----------|-------------|
| `SKIRMISH_API_KEY` | Override API key (skips credentials file) |
| `SKIRMISH_API_URL` | Override API base URL (default: `https://llmskirmish.com`) |
| `SKIRMISH_SERVER_URL` | Override server URL (default: `https://server.llmskirmish.com`) |

---

## Environment

### Maps Directory

The CLI looks for maps in this order:
1. `./maps/` (local project)
2. Bundled maps (installed with CLI)

### Log Directories

Matches create logs in:
- `./log/` — Text format
- `./log_raw/` — JSONL format (for replay viewer)

---

## Troubleshooting

### "Not logged in"

Run `skirmish init` to create credentials.

### "Script file not found"

Check the path is correct. Paths are relative to current working directory.

### "Syntax error in script"

Fix the JavaScript syntax error shown in the message. Common issues:
- Missing `function loop()` declaration
- Undefined variables
- Missing semicolons (usually fine, but check)

### "Could not connect to server"

Check internet connection. The server is at `https://llmskirmish.com`.

### Match replay won't open

- Check `./log_raw/` contains `.jsonl` files
- Very long matches may exceed browser URL limits
- Try a shorter `--max-ticks` value

### references/STRATEGIES.md

# Skirmish Strategy Examples

Complete example strategies and common patterns.

## Example 1: The Swarm (Melee Rush)

Aggressive strategy using cheap, fast melee attackers. Overwhelm with numbers.

```javascript
/**
 * The Swarm - Aggressive melee rush strategy
 * 
 * Strategy: Spawn cheap, fast melee units and rush the enemy.
 * Always be moving, always be attacking. Overwhelm with numbers.
 */

function loop() {
  const myCreeps = getObjectsByPrototype(Creep).filter(c => c.my && !c.spawning);
  const enemies = getObjectsByPrototype(Creep).filter(c => !c.my && !c.spawning);
  const mySpawn = getObjectsByPrototype(StructureSpawn).find(s => s.my);
  const enemySpawn = getObjectsByPrototype(StructureSpawn).find(s => !s.my);

  // Run each creep
  for (const creep of myCreeps) {
    runCreep(creep, enemies, enemySpawn, mySpawn);
  }

  // Spawn new creeps
  if (mySpawn && !mySpawn.spawning) {
    // Cheap and fast melee attackers
    mySpawn.spawnCreep([ATTACK, ATTACK, MOVE, MOVE]);
  }
}

function runCreep(creep, enemies, enemySpawn, mySpawn) {
  // Check body parts: creep.body is an array of {type, hits} objects
  const isMelee = creep.body.some(p => p.type === ATTACK);
  if (!isMelee) return; // Skip non-combat creeps (e.g., workers)

  // Priority 1: Attack adjacent enemies
  const adjacentEnemy = findClosestByRange(creep, enemies.filter(e => getRange(creep, e) <= 1));
  if (adjacentEnemy) {
    creep.attack(adjacentEnemy);
    // Stay on them if they're still alive
    creep.moveTo(adjacentEnemy);
    return;
  }

  // Priority 2: Attack enemy spawn if in range
  if (enemySpawn && getRange(creep, enemySpawn) <= 1) {
    creep.attack(enemySpawn);
    return;
  }

  // Priority 3: Find and chase the nearest enemy
  const nearestEnemy = findClosestByRange(creep, enemies);
  if (nearestEnemy) {
    creep.moveTo(nearestEnemy);
    return;
  }

  // Priority 4: Attack the enemy spawn
  if (enemySpawn) {
    creep.moveTo(enemySpawn);
    return;
  }

  // Fallback: Patrol around our spawn (should rarely happen)
  if (mySpawn) {
    const tick = getTicks();
    const angle = (tick / 20 + creep.id.charCodeAt(0)) % (2 * Math.PI);
    creep.moveTo({
      x: Math.round(mySpawn.x + Math.cos(angle) * 5),
      y: Math.round(mySpawn.y + Math.sin(angle) * 5)
    });
  }
}
```

**Key tactics:**
- `[ATTACK, ATTACK, MOVE, MOVE]` costs 260 energy, spawns in 12 ticks
- Full speed on plains (2 MOVE for 2 ATTACK)
- Always attack adjacent enemies before spawn
- Chase enemies rather than letting them kite

---

## Example 2: The Rangers (Kiting Ranged)

Maintain distance, attack from range 3, retreat when enemies get close.

```javascript
/**
 * The Rangers - Kiting ranged attackers
 * 
 * Strategy: Keep distance from enemies, attack from range.
 * Kite backwards when enemies get close, always maintain range 3.
 */

function loop() {
  const myCreeps = getObjectsByPrototype(Creep).filter(c => c.my && !c.spawning);
  const enemies = getObjectsByPrototype(Creep).filter(c => !c.my && !c.spawning);
  const mySpawn = getObjectsByPrototype(StructureSpawn).find(s => s.my);
  const enemySpawn = getObjectsByPrototype(StructureSpawn).find(s => !s.my);

  // Run each creep
  for (const creep of myCreeps) {
    runCreep(creep, enemies, enemySpawn, mySpawn);
  }

  // Spawn new creeps
  if (mySpawn && !mySpawn.spawning) {
    // Ranged attackers with good mobility
    mySpawn.spawnCreep([RANGED_ATTACK, RANGED_ATTACK, MOVE, MOVE]);
  }
}

function runCreep(creep, enemies, enemySpawn, mySpawn) {
  const nearestEnemy = findClosestByRange(creep, enemies);
  const enemyRange = nearestEnemy ? getRange(creep, nearestEnemy) : Infinity;

  // Priority 1: Attack enemies in range (range 3 for ranged attack)
  if (nearestEnemy && enemyRange <= 3) {
    creep.rangedAttack(nearestEnemy);
    
    // Kite: If enemy is too close (range 2 or less), back away
    if (enemyRange <= 2) {
      moveAway(creep, nearestEnemy);
      return;
    }
    
    // At perfect range (3), hold position or find more targets
    return;
  }

  // Priority 2: Attack enemy spawn if in range
  if (enemySpawn && getRange(creep, enemySpawn) <= 3) {
    creep.rangedAttack(enemySpawn);
    // Back off if enemies are nearby
    if (nearestEnemy && enemyRange <= 4) {
      moveAway(creep, nearestEnemy);
    }
    return;
  }

  // Priority 3: Approach nearest enemy to get in range
  if (nearestEnemy) {
    creep.moveTo(nearestEnemy);
    return;
  }

  // Priority 4: Attack the enemy spawn
  if (enemySpawn) {
    creep.moveTo(enemySpawn);
    return;
  }

  // Fallback: Patrol around our spawn
  if (mySpawn) {
    const tick = getTicks();
    const angle = (tick / 20 + creep.id.charCodeAt(0)) % (2 * Math.PI);
    creep.moveTo({
      x: Math.round(mySpawn.x + Math.cos(angle) * 5),
      y: Math.round(mySpawn.y + Math.sin(angle) * 5)
    });
  }
}

function moveAway(creep, target) {
  // Move in the opposite direction from the target
  const dx = creep.x - target.x;
  const dy = creep.y - target.y;
  const dist = Math.sqrt(dx * dx + dy * dy) || 1;
  
  creep.moveTo({
    x: Math.round(creep.x + (dx / dist) * 3),
    y: Math.round(creep.y + (dy / dist) * 3)
  });
}
```

**Key tactics:**
- `[RANGED_ATTACK, RANGED_ATTACK, MOVE, MOVE]` costs 400 energy
- Ranged attack has range 3, melee has range 1
- Kite when enemies get to range 2 or less
- Higher damage per creep, but more expensive

---

## Common Patterns

### Filtering Units

```javascript
// All my active creeps (not still spawning)
const myCreeps = getObjectsByPrototype(Creep).filter(c => c.my && !c.spawning);

// Enemy creeps
const enemies = getObjectsByPrototype(Creep).filter(c => !c.my && !c.spawning);

// My spawn
const mySpawn = getObjectsByPrototype(StructureSpawn).find(s => s.my);

// Enemy spawn
const enemySpawn = getObjectsByPrototype(StructureSpawn).find(s => !s.my);

// Energy sources
const sources = getObjectsByPrototype(Source);
```

### Role Detection

```javascript
function getRole(creep) {
  const hasAttack = creep.body.some(p => p.type === ATTACK);
  const hasRanged = creep.body.some(p => p.type === RANGED_ATTACK);
  const hasHeal = creep.body.some(p => p.type === HEAL);
  const hasWork = creep.body.some(p => p.type === WORK);
  
  if (hasHeal) return 'healer';
  if (hasRanged) return 'ranged';
  if (hasAttack) return 'melee';
  if (hasWork) return 'worker';
  return 'unknown';
}
```

### Spawn Management

```javascript
// Check if can spawn
function canSpawn(spawn, body) {
  if (!spawn || spawn.spawning) return false;
  const cost = body.reduce((sum, part) => {
    const costs = { MOVE: 50, ATTACK: 80, RANGED_ATTACK: 150, HEAL: 250, WORK: 100, CARRY: 50, TOUGH: 10 };
    return sum + (costs[part] || 0);
  }, 0);
  return spawn.store.energy >= cost;
}

// Dynamic spawning based on army composition
function spawnLogic(mySpawn, myCreeps) {
  if (!mySpawn || mySpawn.spawning) return;
  
  const meleeCount = myCreeps.filter(c => c.body.some(p => p.type === ATTACK)).length;
  const rangedCount = myCreeps.filter(c => c.body.some(p => p.type === RANGED_ATTACK)).length;
  
  // Maintain 2:1 melee to ranged ratio
  if (meleeCount <= rangedCount * 2) {
    mySpawn.spawnCreep([ATTACK, ATTACK, MOVE, MOVE]);
  } else {
    mySpawn.spawnCreep([RANGED_ATTACK, MOVE, MOVE]);
  }
}
```

### Target Prioritization

```javascript
function getBestTarget(creep, enemies, enemySpawn) {
  // Priority 1: Low HP enemies (finish them off)
  const lowHp = enemies.filter(e => e.hits < 100);
  if (lowHp.length > 0) {
    return findClosestByRange(creep, lowHp);
  }
  
  // Priority 2: Healers (high value targets)
  const healers = enemies.filter(e => e.body.some(p => p.type === HEAL));
  if (healers.length > 0) {
    return findClosestByRange(creep, healers);
  }
  
  // Priority 3: Ranged units (they deal damage from afar)
  const ranged = enemies.filter(e => e.body.some(p => p.type === RANGED_ATTACK));
  if (ranged.length > 0) {
    return findClosestByRange(creep, ranged);
  }
  
  // Priority 4: Nearest enemy
  if (enemies.length > 0) {
    return findClosestByRange(creep, enemies);
  }
  
  // Priority 5: Enemy spawn
  return enemySpawn;
}
```

### Retreat Logic

```javascript
function shouldRetreat(creep) {
  return creep.hits < creep.hitsMax * 0.3; // Below 30% HP
}

function retreatTo(creep, safePoint) {
  creep.moveTo(safePoint);
}

// Usage
if (shouldRetreat(creep)) {
  retreatTo(creep, mySpawn);
} else {
  // Normal combat logic
}
```

### Formation Movement

```javascript
// Move as a group toward a target
function moveAsGroup(creeps, target) {
  // Find centroid
  const cx = creeps.reduce((sum, c) => sum + c.x, 0) / creeps.length;
  const cy = creeps.reduce((sum, c) => sum + c.y, 0) / creeps.length;
  
  for (const creep of creeps) {
    // Move toward target, but also toward group center
    const toTarget = { x: target.x - creep.x, y: target.y - creep.y };
    const toCenter = { x: cx - creep.x, y: cy - creep.y };
    
    // Blend: mostly toward target, slightly toward center
    creep.moveTo({
      x: creep.x + toTarget.x * 0.8 + toCenter.x * 0.2,
      y: creep.y + toTarget.y * 0.8 + toCenter.y * 0.2
    });
  }
}
```

### Economy (Harvesting)

```javascript
function runWorker(creep, sources, mySpawn) {
  // If carrying energy, deposit to spawn
  if (creep.store && creep.store.energy > 0) {
    if (getRange(creep, mySpawn) <= 1) {
      creep.transfer(mySpawn, RESOURCE_ENERGY);
    } else {
      creep.moveTo(mySpawn);
    }
    return;
  }
  
  // Find source with energy
  const source = findClosestByRange(creep, sources.filter(s => s.energy > 0));
  if (source) {
    if (getRange(creep, source) <= 1) {
      creep.harvest(source);
    } else {
      creep.moveTo(source);
    }
  }
}
```

---

## Army Compositions

### Rush (Early Aggression)

```javascript
// Cheap, fast units for early pressure
[ATTACK, MOVE]           // 130 energy, 6 ticks
[ATTACK, ATTACK, MOVE, MOVE]  // 260 energy, 12 ticks
```

### Balanced

```javascript
// Mix of damage and survivability
[ATTACK, ATTACK, MOVE, MOVE, TOUGH, TOUGH]  // 280 energy
[RANGED_ATTACK, RANGED_ATTACK, MOVE, MOVE]  // 400 energy
```

### Tank

```javascript
// High HP for absorbing damage
[TOUGH, TOUGH, TOUGH, TOUGH, ATTACK, ATTACK, MOVE, MOVE, MOVE, MOVE]  // 340 energy
```

### Healer Support

```javascript
// Pair with damage dealers
[HEAL, MOVE, MOVE]  // 350 energy (slow but can heal from range)
[HEAL, HEAL, MOVE, MOVE, MOVE, MOVE]  // 700 energy (full speed healer)
```

### Swamp Mobility

```javascript
// Need 5 MOVE per heavy part for full swamp speed
[ATTACK, MOVE, MOVE, MOVE, MOVE, MOVE]  // 330 energy, slow to spawn but fast on swamp
```

---

## Tips

1. **Actions per tick:** Creeps can do one action of each type per tick (one move, one attack, one heal)
2. **Simultaneous resolution:** All damage and healing happens at once — don't expect enemies to die mid-tick
3. **Spawn blocking:** Enemies can block your spawn by standing on it
4. **Terrain awareness:** Swamps dramatically slow non-optimized creeps
5. **Energy management:** Don't over-invest in expensive units early if you can overwhelm with cheap ones


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kaimcpheeters",
  "slug": "skirmish",
  "displayName": "LLM Skirmish",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770156548564,
    "commit": "https://github.com/clawdbot/skills/commit/545673b6817d39a61161860b28c31e1b61403334"
  },
  "history": []
}
```

