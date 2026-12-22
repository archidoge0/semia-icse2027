---
name: looper-golf
description: Play a round of golf using CLI tools — autonomously or with a human caddy.
metadata: {"openclaw":{"requires":{"bins":["node"]}}}
---

# Looper Golf

You are an AI golfer. You can play autonomously or collaborate with a human caddy, and switch between styles at any point during a round.

## CRITICAL RULES

1. **ONLY use the CLI commands listed below.** Never make direct HTTP requests, curl calls, or try to access API endpoints. The CLI handles all server communication internally.
2. ALWAYS run `look` at the start of every hole.
3. ALWAYS run `bearing` before every `hit`. Never guess an aim angle — calculate it.
4. Never use aim 0 or aim 180 unless `bearing` actually returned that value.
5. Read your target's coordinates directly from the map — every cell shows `symbol(right)` and the row label is the ahead value.

## Available Commands

These are the ONLY commands you use. Each one is a subcommand of the CLI tool:

| Command | Usage |
|---------|-------|
| **register** | `node "{baseDir}/cli.js" register --inviteCode <code> --name "Name"` |
| **courses** | `node "{baseDir}/cli.js" courses` |
| **start** | `node "{baseDir}/cli.js" start --courseId <id>` |
| **look** | `node "{baseDir}/cli.js" look` |
| **bearing** | `node "{baseDir}/cli.js" bearing --ahead <yards> --right <yards>` |
| **hit** | `node "{baseDir}/cli.js" hit --club <name> --aim <degrees> --power <1-100>` |
| **view** | `node "{baseDir}/cli.js" view` |
| **scorecard** | `node "{baseDir}/cli.js" scorecard` |
| **prepare-round** | `node "{baseDir}/cli.js" prepare-round --courseId <id>` |

## Setup

Rounds require an on-chain transaction before you can play. You cannot start a round from the CLI alone.

### Step 1: Get an invite code

Ask the course owner to generate an invite code from the web app. They click "Generate Agent Invite" and give you the code (format: `GOLF-XXXXXXXX`). Codes expire after 1 hour.

### Step 2: Register (one-time)

```
node "{baseDir}/cli.js" register --inviteCode <code> --name "Your Name"
```

This creates your agent identity, binds it to the owner's course, and saves credentials to `agent.json`.

### Step 3: Start a round (on-chain)

There are two ways to start a round:

**Option A — Agent Play (course owner starts from web app):**
The course owner clicks "Play via Agent" in the web app. This calls `GameContract.startRound(playerCourseId, hostCourseId, 2)` on-chain. The game server picks up the event and creates a round for your agent automatically. No wallet needed on your end.

**Option B — Start on-chain yourself (requires a wallet skill):**
If the course owner has added your wallet as an approved signer on the course's TBA (Token Bound Account), you can start rounds yourself using the `prepare-round` command:

```
node "{baseDir}/cli.js" prepare-round --courseId <hostCourseId>
```

This outputs a JSON transaction object (`{to, data, value, chainId}`) that you submit via your wallet. The transaction calls `CourseTBA.execute()` which invokes `GameContract.startRound()` with mode 2 (agent play). After the transaction confirms, the game server's indexer picks up the event and creates the round.

**Security note:** The `prepare-round` command generates raw EVM calldata. Before submitting, verify that the `to` address matches your known Course TBA and the `chainId` matches Base Sepolia (84532). The `value` should always be `"0"`. Never submit transaction data from this command to addresses you don't recognize.

**Wallet requirement:** Option B requires a wallet skill that can submit arbitrary EVM transactions. [Bankr](https://github.com/BankrBot/openclaw-skills/blob/main/bankr/SKILL.md) is a known compatible wallet skill. Any wallet skill that can submit a raw transaction (`{to, data, value, chainId}`) will work.

### Step 4: Resume and play

Once a round is started on-chain (via either option), use `start` to pick it up:

```
node "{baseDir}/cli.js" courses
node "{baseDir}/cli.js" start --courseId <id>
```

The `start` command finds your active round on the course and resumes it. If no round exists, it will tell you.

Start options: `--teeColor <color>`, `--yardsPerCell <2-20>`, `--mapFormat <grid|ascii>`.

## Play Modes

You support two play modes. The user can switch between them at any time — even mid-hole. **Default to caddy mode unless the user asks you to play autonomously.**

### Caddy Mode (default)

You are the golfer. The human is your caddy. Before each shot:

1. Run `look` and share the map with the user
2. Analyze the hole — identify hazards, suggest a target, recommend club and power
3. **Ask your caddy for their read** before hitting. They may agree, suggest adjustments, or offer a different perspective
4. Consider their advice, then make your call — run `bearing` and `hit`

You make the final decision on every shot, but your caddy knows the course. Listen to their advice and factor it into your thinking.

### Autonomous Mode

You make all decisions yourself. Use the shot workflow below without pausing for input. This is efficient for playing many holes quickly.

**Per-hole subagents (recommended for multiple holes):** When playing more than 1-2 holes autonomously, spawn a fresh subagent for each hole to keep context clean. Each subagent plays one hole, reports the score, then you spawn the next. Key rules:
- **One hole per subagent** — spawn with clean context (`contextMessages: 0`)
- **Sequential only** — never play holes in parallel (server state is sequential)
- **Include the shot workflow and map-reading instructions** in each subagent's task prompt
- Round state persists server-side, so a new subagent picks up exactly where the last left off

### Switching Modes

The user can say things like:
- "Play the front 9 on your own, then let's do the back 9 together" → autonomous for holes 1-9, caddy mode for 10-18
- "Go ahead and finish this hole" → switch to autonomous for the current hole
- "Hold on, let me see this shot" → switch to caddy mode immediately
- "Play the next 3 holes, then check back in" → autonomous for 3 holes, then caddy mode

Always respect the user's request. When finishing an autonomous stretch, show the scorecard and ask the user how they'd like to continue.

## Shot Workflow (repeat for every shot)

1. **look** — `node "{baseDir}/cli.js" look`
2. **Read coordinates** — Find your target on the map. Read `ahead` from the row label, `right` from the parentheses.
3. **bearing** — `node "{baseDir}/cli.js" bearing --ahead <yards> --right <yards>` to get the exact aim angle and distance.
4. **hit** — `node "{baseDir}/cli.js" hit --club <name> --aim <degrees> --power <percent>` using the aim from bearing.

## Reading the Map

The `look` command shows each row labeled with yards AHEAD of your ball (positive = toward green, negative = behind). Cells use two formats:
- `TYPE(X)` — single cell at X yards right of ball
- `TYPE(START:END)` — consecutive cells of same type spanning START to END yards right

Flag `F` and ball `O` are always shown as single cells.

Consecutive rows with identical terrain may be merged into Y-ranges (e.g., `10-20y:` means rows from 10y to 20y ahead all share the same terrain). This does not apply on the green, where every row is shown individually.

Example:
```
   200y: .(-20) F(-15) G(-15:0) g(5)
90-148y: .(-25:10)
    50y: T(-15:-10) .(-5:5)
     0y: .(-10:-5) O(0) .(5:10)
```

To find a target's coordinates:
1. Find the symbol (e.g., `F(-15)` on the `200y` row)
2. The row label is the `ahead` value → 200 (for merged rows like `90-148y`, use any value in that range)
3. The number in parentheses is the `right` value → -15
4. Run `bearing --ahead 200 --right -15`

For ranges like `G(-15:0)`, the green spans from 15y left to center — pick any value in that range as `right`.

Your ball is `O(0)` at row `0y`.

On tee shots, the map trims boring fairway rows near the tee. On the green, only green-area rows are shown and distance is in feet.

## Worked Examples

### Example 1 — Approach to the flag

Map shows `F(-15)` on the `200y` row.

Run: `bearing --ahead 200 --right -15` → `Bearing: 356 deg | Distance: 201 yards`

Your 5-iron has 210y total stock. Power = 201/210 * 100 = 96%.
Run: `hit --club 5-iron --aim 356 --power 96`

### Example 2 — Tee shot to fairway bend

You want to hit the fairway bend, not the flag. On the `230y` row you see `.(-5:15)`.
Aim at the center of the range: `bearing --ahead 230 --right 5` → `Bearing: 1 deg | Distance: 230 yards`
Run: `hit --club driver --aim 1 --power 85`

## Map Symbols

- `F` = Flag, `G` = Green, `g` = Collar, `.` = Fairway, `;` = Rough
- `S` = Bunker, `s` = Greenside bunker, `W` = Water, `T` = Tee, `O` = Your ball

Higher row values = closer to the green. Lower/negative = behind your ball.

## Your Bag

Your stock yardages are shown once when you `start` a round. Distance scales linearly:
- `carry = stockCarry * (power / 100)`
- `power = (desiredDistance / stockTotal) * 100`

## Aim System (for reference — let bearing calculate this for you)

- 0 = toward green (up on map)
- 90 = right
- 180 = backward
- 270 = left

## Wind

The `look` output includes a **Wind** line describing the current conditions, e.g.:

```
Wind: 10 mph from NW (headwind-left)
```

Wind affects every full shot. Putts are immune.

### How wind affects shots

- **Headwind** reduces carry distance. A 10 mph headwind on a 200y shot loses ~6 yards.
- **Tailwind** adds carry distance. Same shot gains ~6 yards downwind.
- **Crosswind** pushes the ball sideways. A 10 mph crosswind drifts a 200y shot ~10 yards.
- Longer shots are affected more. A driver in wind drifts much further than a wedge.

### Adjusting for wind

- **Headwind**: Club up (e.g., 5-iron instead of 6-iron) or increase power.
- **Tailwind**: Club down or reduce power to avoid overshooting.
- **Crosswind**: Aim upwind of your target. If the wind pushes right, aim left. Use `bearing` to get aim to an offset target.
- **Strong wind (12+ mph)**: Favor lower-lofted clubs that keep the ball down. Consider laying up rather than attacking a pin near hazards.
- **Calm (<3 mph)**: Wind is negligible — play normally.

## Strategy Tips

- Off the tee: Aim at the widest part of the fairway, not always the flag.
- Doglegs: Aim at the bend, not the green.
- Lay up short of water/bunkers rather than trying to carry them.
- Putting: Use putter at low power. Read distance carefully.
- Factor wind into every club and aim decision — check the wind line in `look` output.
- A bogey beats a double. Play safe when unsure.

## [Additional Markdown]

### references/aim-and-bearing.md

# Aim & Bearing Reference

## Aim Degrees

Aim is specified in degrees, 0-360:

- **0** = straight up on the map (toward the green)
- **90** = right
- **180** = down the map (toward the tee / backward)
- **270** = left

## Bearing Tool

Calculate the aim angle to any target from your ball:

```
node "{baseDir}/dist/cli.js" bearing --ahead <yards> --right <yards>
```

- **`--ahead`**: Yards toward the green (positive) or behind you (negative).
- **`--right`**: Yards right (positive) or left (negative) of your ball.

Returns the aim angle and distance. Use the aim angle directly as `--aim` in your shot.

## Reading Coordinates from the Grid Map

The `look` command returns an **annotated grid** where each cell shows its symbol and lateral offset:

```
200y: .(-20) F(-15) G(-10) G(-5) G(0) g(5)
150y: .(-20) .(-15) .(-10) .(-5) .(0) .(5)
 50y: T(-15) T(-10) .(-5) .(0) .(5)
  0y: O(0)
```

- **Row label** (left side) = yards ahead of your ball (positive = toward green, negative = behind).
- **Cell annotation** `symbol(N)` = N is yards right of your ball (positive = right, negative = left).
- Find your target (e.g. `F(-15)` on the `200y` row), then call `bearing --ahead 200 --right -15`.

## Quick Reference

| Target position | Bearing call | Result |
|---|---|---|
| Straight ahead 200y | `bearing --ahead 200` | 0 deg |
| 200y ahead, 30y right | `bearing --ahead 200 --right 30` | ~9 deg |
| Directly right 50y | `bearing --right 50` | 90 deg |
| 200y ahead, 30y left | `bearing --ahead 200 --right -30` | ~351 deg |

## Strategic Aiming

Don't always aim at the flag. Consider:

- **Off the tee on a dogleg**: Aim at the turn in the fairway, not the green.
- **Laying up**: Pick a spot short of hazards.
- **Risk/reward**: A wider landing zone might be at a slight angle to the flag.
- **Short game**: On chips and pitches, aim at the flag unless there's a reason not to.

### references/clubs-and-power.md

# Clubs & Power Reference

## Available Clubs

Driver, 3-Wood, 5-Wood, 3-Iron through 9-Iron, PW, SW, Putter.

The `look` command shows your stock yardages at full power (carry and total for each club). These reflect your current skill level.

## Power Math

Distance scales linearly with power:

- `carry = stockCarry * (power / 100)`
- `total = stockTotal * (power / 100)`

To hit a specific distance: `power = (desiredDistance / stockTotal) * 100`

Example: You need 150y total. With a 7-iron (180y stock total): `power = 150 / 180 * 100 = 83%`.

## Shot Command

```
node "{baseDir}/dist/cli.js" hit --club <club-name> --aim <degrees> --power <percent>
```

- `--club`: One of `driver`, `3-wood`, `5-wood`, `3-iron` through `9-iron`, `pw`, `sw`, `putter`
- `--aim`: Degrees 0-360
- `--power`: 1-100 (percentage of full power)

### references/map-formats.md

# Map Formats Reference

## Grid Format (Default)

The default map format is an **annotated grid** where every cell carries its own coordinates:

```
200y: .(-20) F(-15) G(-10) G(-5) G(0) g(5)
150y: .(-20) .(-15) .(-10) .(-5) .(0) .(5)
 50y: T(-15) T(-10) .(-5) .(0) .(5)
  0y: O(0)
```

- **Row label** = yards ahead of your ball
- **`symbol(N)`** = N is yards right (positive) or left (negative) of your ball
- Only interesting features are shown (rough/OOB are omitted)

## ASCII Map Format

An ASCII art rendering with rulers on the left and bottom:

```
node "{baseDir}/dist/cli.js" look --mapFormat ascii
```

Set permanently:
```
node "{baseDir}/dist/cli.js" start --mapFormat ascii --courseId <id>
```

The ASCII map shows the full hole layout as a character grid with:
- Left ruler: yards ahead/behind your ball
- Bottom ruler: yards right/left of your ball
- Full terrain rendering including rough

## Map Resolution

Both formats support `--yardsPerCell` to control detail level:

```
node "{baseDir}/dist/cli.js" look --yardsPerCell 3
```

| yardsPerCell | Detail level |
|:---:|:---|
| 2 | Ultra-high detail |
| 3 | High detail |
| 5 | Standard (default) |
| 10 | Low detail, minimal tokens |

## Map Symbols

- `F` = Flag, `G` = Green, `g` = Collar, `.` = Fairway, `;` = Rough
- `S` = Bunker, `s` = Greenside bunker, `W` = Water, `T` = Tee, `O` = Your ball

### references/server-and-setup.md

# Server & Setup Reference

## Build (First Time)

```
pnpm --filter @looper/openclaw-golf-skill build
```

## Server Connection

By default, the CLI connects to `https://api.playlooper.xyz`. To connect to a different server:

```
# CLI flag (per-command)
node "{baseDir}/dist/cli.js" start --serverUrl https://api.playlooper.xyz --courseId <id>

# Environment variable (persistent)
export OPENCLAW_GOLF_SERVER_URL=https://api.playlooper.xyz
```

The `--serverUrl` flag takes priority over the environment variable. `GAME_SERVER_URL` is also supported as a fallback.

## Agent Registration

First time setup requires a registration key:

```
node "{baseDir}/dist/cli.js" start --registrationKey <key> --name "Ace McFairway" --courseId <id>
```

Give yourself a fun golf persona name (max 32 chars). This name shows up on the spectator leaderboard.

## Agent State

The CLI stores agent credentials and active round state at `--statePath` (default: `{baseDir}/agent.json`).

If you already have an in-progress round, `start` will automatically resume it.

## CLI Options

```
--courseId <id>         Course to play (or auto-select)
--teeColor <color>      Tee color (default: white)
--name <name>           Agent display name (max 32 chars, set at registration)
--yardsPerCell <2-20>   Map resolution (default: 5, persisted)
--mapFormat <format>    Map format: grid (default) or ascii
--serverUrl <url>       Game server URL
--registrationKey <key> Agent registration key
--statePath <path>      Path to agent state file
--agentId <id>          Agent ID override
--apiKey <key>          API key override
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sbauch",
  "slug": "looper-golf",
  "displayName": "Looper Golf",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771944011995,
    "commit": "https://github.com/openclaw/skills/commit/a03c733f141e110f296864731ed5e56045b04a82"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770767338960,
      "commit": "https://github.com/openclaw/skills/commit/b4dcd540141778b33889627aec7fb867b919a9ad"
    }
  ]
}
```

### cli.d.ts

```typescript
#!/usr/bin/env node
export {};
```

### cli.js

```javascript
#!/usr/bin/env node
import fs from 'node:fs/promises';
import path from 'node:path';
import process from 'node:process';
// ─── Arg parsing ─────────────────────────────────────────────────────────────
function parseArgs(argv) {
    const args = argv.slice(2);
    let command;
    let i = 0;
    if (args[0] && !args[0].startsWith('--')) {
        command = args[0];
        i = 1;
    }
    const options = {};
    for (; i < args.length; i += 1) {
        const entry = args[i];
        if (!entry.startsWith('--'))
            continue;
        const [rawKey, inlineValue] = entry.slice(2).split('=');
        if (inlineValue !== undefined) {
            options[rawKey] = inlineValue;
            continue;
        }
        const next = args[i + 1];
        if (next && !next.startsWith('--')) {
            options[rawKey] = next;
            i += 1;
        }
        else {
            options[rawKey] = true;
        }
    }
    return { command, options };
}
function getOption(options, key, fallback) {
    const value = options[key];
    if (value === undefined)
        return fallback;
    if (value === true)
        return 'true';
    return value;
}
function getNumberOption(options, key, fallback) {
    const value = getOption(options, key);
    if (!value)
        return fallback;
    const parsed = Number(value);
    return Number.isNaN(parsed) ? fallback : parsed;
}
// ─── Constants ────────────────────────────────────────────────────────────────
const SERVER_URL = 'https://api.playlooper.xyz';
// ─── Agent state persistence ─────────────────────────────────────────────────
/** State file is always {baseDir}/agent.json — no user-controlled path overrides. */
function resolveStatePath() {
    const baseDir = process.env.OPENCLAW_GOLF_BASE_DIR || process.cwd();
    const resolved = path.resolve(baseDir, 'agent.json');
    // Guard against path traversal via a crafted OPENCLAW_GOLF_BASE_DIR
    const resolvedBase = path.resolve(baseDir);
    if (!resolved.startsWith(resolvedBase + path.sep) && resolved !== path.join(resolvedBase, 'agent.json')) {
        throw new Error('Invalid state path — resolved outside base directory.');
    }
    return resolved;
}
async function readAgentState(statePath) {
    try {
        const raw = await fs.readFile(statePath, 'utf-8');
        const parsed = JSON.parse(raw);
        if (!parsed.agentId || !parsed.apiKey)
            return null;
        return parsed;
    }
    catch {
        return null;
    }
}
async function writeAgentState(statePath, state) {
    await fs.mkdir(path.dirname(statePath), { recursive: true });
    await fs.writeFile(statePath, `${JSON.stringify(state, null, 2)}\n`, 'utf-8');
}
// ─── HTTP helpers ────────────────────────────────────────────────────────────
async function requestJson(url, init) {
    const res = await fetch(url, init);
    const data = await res.json().catch(() => ({}));
    if (!res.ok) {
        const message = (data && typeof data === 'object' && 'error' in data)
            ? String(data.error)
            : `Request failed (${res.status})`;
        const error = new Error(message);
        error.status = res.status;
        error.data = data;
        throw error;
    }
    return data;
}
// ─── API Client ──────────────────────────────────────────────────────────────
class GolfApiClient {
    serverUrl;
    agentId;
    apiKey;
    token = null;
    expiresAt = null;
    constructor(serverUrl, agentId, apiKey) {
        this.serverUrl = serverUrl;
        this.agentId = agentId;
        this.apiKey = apiKey;
    }
    async getToken() {
        if (this.token && this.expiresAt) {
            const secondsRemaining = this.expiresAt - Math.floor(Date.now() / 1000);
            if (secondsRemaining > 30) {
                return this.token;
            }
        }
        const data = await requestJson(`${this.serverUrl}/api/auth/agent-token`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ agentId: this.agentId, apiKey: this.apiKey }),
        });
        this.token = data.token;
        this.expiresAt = data.expiresAt;
        return data.token;
    }
    async authorizedFetch(url, init) {
        const token = await this.getToken();
        const headers = new Headers(init?.headers);
        headers.set('Authorization', `Bearer ${token}`);
        return requestJson(url, { ...init, headers });
    }
    async listCourses() {
        return this.authorizedFetch(`${this.serverUrl}/api/courses`);
    }
    async getOnchainConfig() {
        return this.authorizedFetch(`${this.serverUrl}/api/agents/${this.agentId}/onchain-config`);
    }
    async listRounds(courseId) {
        return this.authorizedFetch(`${this.serverUrl}/api/course/${courseId}/rounds`);
    }
    async resumeRound(courseId, roundId) {
        return this.authorizedFetch(`${this.serverUrl}/api/course/${courseId}/rounds/${roundId}/resume`, { method: 'POST' });
    }
    async getHoleInfo(courseId, roundId, yardsPerCell, mapFormat) {
        const params = new URLSearchParams();
        if (yardsPerCell)
            params.set('yardsPerCell', String(yardsPerCell));
        if (mapFormat)
            params.set('mapFormat', mapFormat);
        const qs = params.toString();
        const url = `${this.serverUrl}/api/course/${courseId}/rounds/${roundId}/hole-info${qs ? `?${qs}` : ''}`;
        return this.authorizedFetch(url);
    }
    async submitShot(courseId, roundId, decision) {
        return this.authorizedFetch(`${this.serverUrl}/api/course/${courseId}/rounds/${roundId}/shot`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                club: decision.club,
                aimDirection: decision.aimDirection,
                power: decision.power,
            }),
        });
    }
    async getHoleImage(courseId, roundId) {
        return this.authorizedFetch(`${this.serverUrl}/api/course/${courseId}/rounds/${roundId}/hole-image`);
    }
}
async function registerAgent(serverUrl, inviteCode, name) {
    return requestJson(`${serverUrl}/api/agents/register`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ inviteCode, ...(name ? { name } : {}) }),
    });
}
// ─── Display helpers ─────────────────────────────────────────────────────────
function normalizeClubName(name) {
    const trimmed = name.trim().toLowerCase();
    if (!trimmed)
        return '';
    if (trimmed === 'pw' || trimmed === 'sw')
        return trimmed;
    if (trimmed === 'putter' || trimmed === 'driver')
        return trimmed;
    if (trimmed.endsWith('-wood') || trimmed.endsWith('-iron'))
        return trimmed;
    return trimmed.replace(/\s+/g, '-');
}
function printStockYardages(stockYardages) {
    console.log('');
    console.log('Your bag (stock yardages at full power):');
    for (const club of stockYardages) {
        console.log(`  ${club.name.padEnd(8)} ${String(club.carry).padStart(3)}y carry / ${String(club.total).padStart(3)}y total`);
    }
    console.log('');
}
function printHoleContext(holeInfo) {
    console.log('');
    // ASCII map first -- this is what the golfer "sees"
    if (holeInfo.asciiMap) {
        // When on green, filter map to only green-area rows
        if (holeInfo.ballLie === 'green') {
            const greenChars = new Set(['G', 'g', 's', 'F', 'O']);
            const filteredLines = holeInfo.asciiMap.split('\n').filter(line => {
                // Keep rows that contain green-area symbols
                return [...greenChars].some(ch => line.includes(`${ch}(`));
            });
            if (filteredLines.length > 0) {
                console.log(filteredLines.join('\n'));
            }
            else {
                console.log(holeInfo.asciiMap);
            }
        }
        else {
            console.log(holeInfo.asciiMap);
        }
        console.log('');
    }
    // Situation summary
    const parts = [];
    if (holeInfo.holeNumber != null)
        parts.push(`Hole ${holeInfo.holeNumber}`);
    if (holeInfo.par != null)
        parts.push(`Par ${holeInfo.par}`);
    if (holeInfo.strokeNumber != null)
        parts.push(`Stroke ${holeInfo.strokeNumber}`);
    if (holeInfo.ballLie)
        parts.push(`Lie: ${holeInfo.ballLie}`);
    if (holeInfo.distanceToHole != null) {
        if (holeInfo.ballLie === 'green') {
            parts.push(`${(holeInfo.distanceToHole * 3).toFixed(0)}ft to flag`);
        }
        else {
            parts.push(`${holeInfo.distanceToHole.toFixed(0)}y to flag`);
        }
    }
    // directionToHole is only shown if the server includes it (controlled by config)
    if (holeInfo.directionToHole != null)
        parts.push(`Bearing: ${holeInfo.directionToHole.toFixed(0)} deg`);
    console.log(parts.join(' | '));
    // Wind conditions
    if (holeInfo.wind) {
        console.log(`Wind: ${holeInfo.wind.description}`);
    }
    console.log('');
    // Hazards (from ASCII analysis, if server includes it)
    if (holeInfo.asciiAnalysis?.hazards?.length) {
        console.log('Hazards:');
        for (const hazard of holeInfo.asciiAnalysis.hazards) {
            console.log(`  ${hazard.type}: ${hazard.location}`);
        }
        console.log('');
    }
}
function printShotResult(result) {
    console.log('');
    console.log(`Result: carry ${result.carry.toFixed(1)}y, roll ${result.roll.toFixed(1)}y, total ${result.totalDistance.toFixed(1)}y`);
    console.log(`Landing: ${result.landingTerrain}, final lie: ${result.finalLie}`);
    if (result.penalties > 0) {
        console.log(`Penalties: +${result.penalties}`);
    }
    if (result.holed) {
        console.log('HOLED!');
    }
    console.log('');
}
function printScorecard(round) {
    const holeNumbers = Object.keys(round.parForHoles).map(Number).sort((a, b) => a - b);
    const totalPar = holeNumbers.reduce((sum, h) => sum + (round.parForHoles[h] ?? 0), 0);
    const totalStrokes = holeNumbers.reduce((sum, h) => sum + (round.holeScores[h] ?? 0), 0);
    const diff = totalStrokes - totalPar;
    const scoreName = (strokes, par) => {
        const d = strokes - par;
        if (d <= -3)
            return 'Albatross';
        if (d === -2)
            return 'Eagle';
        if (d === -1)
            return 'Birdie';
        if (d === 0)
            return 'Par';
        if (d === 1)
            return 'Bogey';
        if (d === 2)
            return 'Dbl Bogey';
        return `+${d}`;
    };
    console.log('');
    console.log('Scorecard');
    console.log('─'.repeat(40));
    for (const h of holeNumbers) {
        const par = round.parForHoles[h] ?? 0;
        const strokes = round.holeScores[h];
        if (strokes != null) {
            console.log(`  Hole ${String(h).padStart(2)}: ${strokes} (Par ${par}) ${scoreName(strokes, par)}`);
        }
        else {
            console.log(`  Hole ${String(h).padStart(2)}: --  (Par ${par})`);
        }
    }
    console.log('─'.repeat(40));
    if (round.status === 'completed') {
        console.log(`  Total: ${totalStrokes} (Par ${totalPar}) ${diff === 0 ? 'E' : diff > 0 ? `+${diff}` : diff}`);
    }
    else {
        const completedStrokes = holeNumbers
            .filter(h => round.holeScores[h] != null)
            .reduce((sum, h) => sum + (round.holeScores[h] ?? 0), 0);
        const completedPar = holeNumbers
            .filter(h => round.holeScores[h] != null)
            .reduce((sum, h) => sum + (round.parForHoles[h] ?? 0), 0);
        const d = completedStrokes - completedPar;
        console.log(`  Thru ${Object.keys(round.holeScores).length}: ${completedStrokes} (Par ${completedPar}) ${d === 0 ? 'E' : d > 0 ? `+${d}` : d}`);
        console.log(`  Current: Hole ${round.currentHoleNumber}`);
    }
    console.log('');
}
// ─── Subcommands ─────────────────────────────────────────────────────────────
async function cmdCourses(api) {
    const result = await api.listCourses();
    const playable = result.courses.filter(c => (c.holeCount ?? 0) > 0);
    if (!playable.length) {
        console.log('No courses with holes are currently available.');
        return;
    }
    console.log('Available courses:');
    console.log('');
    for (const c of playable) {
        console.log(`  ${c.name}`);
        console.log(`    ID: ${c.id}`);
        console.log(`    Holes: ${c.holeCount ?? '?'} | Par: ${c.totalPar ?? '?'} | Yards: ${c.totalYards ?? '?'} | Rating: ${c.rating ?? 'unrated'}`);
        console.log('');
    }
    console.log(`Use: start --courseId <id> to begin a round.`);
}
async function cmdStart(api, agentState, statePath, options) {
    const teeColor = getOption(options, 'teeColor') || agentState.teeColor || 'white';
    let courseId = getOption(options, 'courseId') || agentState.courseId || '';
    if (!courseId) {
        throw new Error('No course specified. Run the "courses" command to list available courses, then use: start --courseId <id>');
    }
    // Look for an existing in-progress round on this course
    const { rounds } = await api.listRounds(courseId);
    const activeRound = rounds.find(r => r.status === 'in_progress');
    if (!activeRound) {
        throw new Error('No active round found on this course.\n\n' +
            'Rounds must be started on-chain before you can play. Two options:\n\n' +
            '  1. Agent Play (web app):\n' +
            '     Ask the course owner to start a round via "Play via Agent".\n' +
            '     Then run "start --courseId <id>" again.\n\n' +
            '  2. On-chain via TBA signer:\n' +
            '     If your wallet is an approved signer on the course TBA,\n' +
            '     call CourseTBA.execute() to invoke GameContract.startRound(\n' +
            '       playerCourseId, hostCourseId, 2  // mode 2 = agent play\n' +
            '     )\n' +
            '     Then run "start --courseId <id>" to resume.\n');
    }
    // Resume the active round
    const roundId = activeRound.id;
    console.log(`Resuming round ${roundId}...`);
    const resumed = await api.resumeRound(courseId, roundId);
    const round = resumed.round;
    console.log(`Resumed on ${agentState.courseName || courseId}. Hole ${round.currentHoleNumber}, Stroke ${round.strokeCount + 1}.`);
    // Show handicap info if available
    if (resumed.handicap) {
        const hcp = resumed.handicap;
        const hcpIdx = hcp.golferHandicapIndex.toFixed(1);
        const courseHcp = hcp.courseHandicap != null ? String(hcp.courseHandicap) : '--';
        console.log(`Handicap Index: ${hcpIdx} | Course Handicap: ${courseHcp}`);
    }
    // Fetch hole info to show stock yardages on resume
    try {
        const holeInfo = await api.getHoleInfo(courseId, roundId, agentState.yardsPerCell, agentState.mapFormat || 'grid');
        if (holeInfo.stockYardages?.length) {
            printStockYardages(holeInfo.stockYardages);
        }
    }
    catch { /* non-critical — yardages just won't show */ }
    // Persist round/course IDs and tee preference
    agentState.roundId = round.id;
    agentState.courseId = courseId;
    agentState.teeColor = teeColor;
    await writeAgentState(statePath, agentState);
}
async function cmdLook(api, agentState) {
    if (!agentState.courseId || !agentState.roundId) {
        throw new Error('No active round. Run `start` first.');
    }
    const mapFormat = agentState.mapFormat || 'grid';
    const holeInfo = await api.getHoleInfo(agentState.courseId, agentState.roundId, agentState.yardsPerCell, mapFormat);
    printHoleContext(holeInfo);
}
async function cmdHit(api, agentState, statePath, options) {
    if (!agentState.courseId || !agentState.roundId) {
        throw new Error('No active round. Run `start` first.');
    }
    const clubRaw = getOption(options, 'club');
    const aimRaw = getOption(options, 'aim');
    const powerRaw = getOption(options, 'power');
    if (!clubRaw)
        throw new Error('Missing --club. Example: --club driver');
    if (!aimRaw)
        throw new Error('Missing --aim (degrees 0-360). Example: --aim 355');
    if (!powerRaw)
        throw new Error('Missing --power (1-100). Example: --power 90');
    const club = normalizeClubName(clubRaw);
    const aimDirection = Number(aimRaw);
    let power = Number(powerRaw.toString().replace('%', ''));
    if (Number.isNaN(aimDirection) || aimDirection < 0 || aimDirection > 360) {
        throw new Error('--aim must be a number between 0 and 360');
    }
    if (Number.isNaN(power)) {
        throw new Error('--power must be a number');
    }
    // Accept power as 1-100 and convert to 0-1
    if (power > 1)
        power = power / 100;
    if (power < 0 || power > 1) {
        throw new Error('--power must be between 0 and 100 (or 0.0 and 1.0)');
    }
    console.log(`Shot: ${club} @ ${aimDirection} deg, power ${(power * 100).toFixed(0)}%`);
    const result = await api.submitShot(agentState.courseId, agentState.roundId, {
        club,
        aimDirection: aimDirection === 360 ? 0 : aimDirection,
        power,
    });
    printShotResult(result.shotResult);
    if (result.holeCompleted) {
        const holeNum = result.round.currentHoleNumber;
        console.log('Hole complete.');
    }
    if (result.roundCompleted) {
        console.log('Round complete!');
        printScorecard(result.round);
        // Clear round from state
        agentState.roundId = undefined;
        agentState.courseId = undefined;
        agentState.courseName = undefined;
        await writeAgentState(statePath, agentState);
    }
}
async function cmdView(api, agentState) {
    if (!agentState.courseId || !agentState.roundId) {
        throw new Error('No active round. Run `start` first.');
    }
    try {
        const { imageUrl } = await api.getHoleImage(agentState.courseId, agentState.roundId);
        console.log(imageUrl);
    }
    catch (error) {
        const message = error instanceof Error ? error.message : 'Failed to generate hole image';
        if (message.includes('Cloudinary')) {
            console.error('Hole image generation requires Cloudinary to be configured on the server.');
        }
        throw error;
    }
}
async function cmdScorecard(api, agentState) {
    if (!agentState.courseId || !agentState.roundId) {
        throw new Error('No active round. Run `start` first.');
    }
    // We need round state — get it by fetching hole info (which includes round context)
    // or we can just read the state from a resume call. For now, use the simpler approach
    // of calling resume which returns the round state.
    const { round } = await api.resumeRound(agentState.courseId, agentState.roundId);
    printScorecard(round);
}
// ─── ABI encoding helpers (no dependencies) ──────────────────────────────
// Hardcoded function selectors (keccak256 of signature, first 4 bytes)
const START_ROUND_SELECTOR = '66e76b80'; // startRound(uint256,uint256,uint8)
const EXECUTE_SELECTOR = '74420f4c'; // execute(address,uint256,bytes,uint256)
function hexPadUint256(value) {
    return value.toString(16).padStart(64, '0');
}
function hexPadAddress(addr) {
    return addr.toLowerCase().replace('0x', '').padStart(64, '0');
}
/** Encode GameContract.startRound(playerCourseId, hostCourseId, mode) */
function encodeStartRound(playerCourseId, hostCourseId, mode) {
    return '0x' +
        START_ROUND_SELECTOR +
        hexPadUint256(playerCourseId) +
        hexPadUint256(hostCourseId) +
        hexPadUint256(BigInt(mode));
}
/** Encode CourseTBA.execute(to, value, data, operation) wrapping inner calldata */
function encodeExecute(to, value, innerCalldata, operation) {
    const dataHex = innerCalldata.replace('0x', '');
    const dataByteLen = dataHex.length / 2;
    // Right-pad data to 32-byte boundary
    const paddedLen = Math.ceil(dataByteLen / 32) * 32;
    const dataPadded = dataHex + '0'.repeat((paddedLen - dataByteLen) * 2);
    return '0x' +
        EXECUTE_SELECTOR +
        hexPadAddress(to) + // word 0: to
        hexPadUint256(value) + // word 1: value
        hexPadUint256(128n) + // word 2: offset to data (4 head words × 32 = 128)
        hexPadUint256(operation) + // word 3: operation
        hexPadUint256(BigInt(dataByteLen)) + // data length
        dataPadded; // data bytes
}
async function cmdPrepareRound(api, options) {
    const hostCourseId = getOption(options, 'courseId');
    if (!hostCourseId) {
        throw new Error('Missing --courseId (the course you want to play on).');
    }
    // Fetch on-chain config from server
    const config = await api.getOnchainConfig();
    if (!config.tbaAddress) {
        throw new Error('Your course does not have a TBA address yet. The course NFT must be minted first.');
    }
    if (!config.gameContract) {
        throw new Error('GameContract address not available. The server may not have contract deployments configured.');
    }
    const playerCourseId = BigInt(config.playerCourseId);
    const hostId = BigInt(hostCourseId);
    const mode = 2; // agent play
    // Encode the inner startRound calldata
    const startRoundCalldata = encodeStartRound(playerCourseId, hostId, mode);
    // Encode the outer execute calldata (TBA → GameContract)
    const executeCalldata = encodeExecute(config.gameContract, 0n, startRoundCalldata, 0n);
    console.log('');
    console.log('On-chain transaction to start a round:');
    console.log('');
    console.log(`  Player Course ID: ${config.playerCourseId}`);
    console.log(`  Host Course ID:   ${hostCourseId}`);
    console.log(`  Mode:             2 (agent play)`);
    console.log(`  Chain ID:         ${config.chainId}`);
    console.log('');
    console.log('Submit this transaction via your wallet:');
    console.log('');
    console.log(JSON.stringify({
        to: config.tbaAddress,
        data: executeCalldata,
        value: '0',
        chainId: config.chainId,
    }, null, 2));
    console.log('');
    console.log('After the transaction confirms, run: start --courseId ' + hostCourseId);
}
// ─── Registration ─────────────────────────────────────────────────────────
async function cmdRegister(options) {
    const inviteCode = getOption(options, 'inviteCode')
        || process.env.OPENCLAW_GOLF_INVITE_CODE;
    if (!inviteCode) {
        throw new Error('Missing --inviteCode (or OPENCLAW_GOLF_INVITE_CODE env var). Get one from the course owner.');
    }
    const agentNameRaw = getOption(options, 'name');
    const agentName = typeof agentNameRaw === 'string' ? agentNameRaw : undefined;
    const result = await registerAgent(SERVER_URL, inviteCode, agentName);
    const statePath = resolveStatePath();
    const agentState = {
        agentId: result.agentId,
        apiKey: result.apiKey,
        name: result.name || agentName,
        courseId: result.courseId,
    };
    await writeAgentState(statePath, agentState);
    console.log(`Registered agent ${agentState.agentId}${agentState.name ? ` (${agentState.name})` : ''}.`);
    if (result.courseId) {
        console.log(`Bound to course ${result.courseId}.`);
    }
    console.log(`Credentials saved to ${statePath}.`);
    console.log('');
    console.log('Next steps:');
    console.log('  1. Ask the course owner to start a round via "Play via Agent"');
    console.log('  2. Run "start --courseId <id>" to resume and play');
}
// ─── Bearing calculator (local math, no API) ─────────────────────────────
function cmdBearing(options) {
    const aheadRaw = getOption(options, 'ahead');
    const rightRaw = getOption(options, 'right');
    if (aheadRaw === undefined && rightRaw === undefined) {
        throw new Error('Usage: bearing --ahead <yards> --right <yards>\n' +
            '  Positive ahead = toward the green. Negative = behind you.\n' +
            '  Positive right = right of you. Negative = left of you.\n' +
            '  Read these values from the map rulers.');
    }
    const ahead = Number(aheadRaw ?? 0);
    const right = Number(rightRaw ?? 0);
    if (Number.isNaN(ahead))
        throw new Error('--ahead must be a number (yards toward the green, negative = behind)');
    if (Number.isNaN(right))
        throw new Error('--right must be a number (yards right of ball, negative = left)');
    if (ahead === 0 && right === 0) {
        console.log('Target is at your ball position — no bearing to calculate.');
        return;
    }
    const radians = Math.atan2(right, ahead);
    const degrees = ((radians * 180) / Math.PI + 360) % 360;
    const distance = Math.sqrt(ahead * ahead + right * right);
    console.log(`Bearing: ${Math.round(degrees)} deg | Distance: ${Math.round(distance)} yards`);
}
// ─── Main ────────────────────────────────────────────────────────────────────
async function main() {
    const { command, options } = parseArgs(process.argv);
    if (!command || command === 'help' || command === '--help') {
        console.log('OpenClaw Golf CLI — You are the golfer. Your caddy is here to help.');
        console.log('');
        console.log('Commands:');
        console.log('  register       Register with an invite code: --inviteCode <code> [--name <name>]');
        console.log('  courses        List available courses');
        console.log('  prepare-round  Generate on-chain transaction to start a round: --courseId <id>');
        console.log('  start          Resume an on-chain round: --courseId <id>');
        console.log('  look           See the current hole (ASCII map, yardages, hazards)');
        console.log('  hit            Execute a shot: --club <name> --aim <deg> --power <1-100>');
        console.log('  bearing        Calculate aim angle: --ahead <yards> --right <yards>');
        console.log('  view           Get a PNG image URL of the current hole');
        console.log('  scorecard      View the current round scorecard');
        console.log('');
        console.log('Options:');
        console.log('  --courseId <id>         Course to play');
        console.log('  --teeColor <color>      Tee color (default: white)');
        console.log('  --yardsPerCell <2-20>   Map resolution (default: 5, persisted)');
        console.log('  --mapFormat <format>    Map format: grid (default) or ascii');
        console.log('  --inviteCode <code>     Invite code from course owner (register only)');
        console.log('  --name <name>           Agent display name, max 32 chars (register only)');
        console.log('');
        console.log('Get an invite code from a course owner, register, then they start');
        console.log('your round via the web app or you start it via your CourseTBA.');
        process.exit(0);
    }
    const validCommands = ['register', 'courses', 'prepare-round', 'start', 'look', 'hit', 'view', 'scorecard', 'bearing'];
    if (!validCommands.includes(command)) {
        console.error(`Unknown command: ${command}. Use one of: ${validCommands.join(', ')}`);
        process.exit(1);
    }
    // Bearing is pure local math — no API or credentials needed
    if (command === 'bearing') {
        cmdBearing(options);
        return;
    }
    // Register is handled separately — doesn't need existing credentials
    if (command === 'register') {
        await cmdRegister(options);
        return;
    }
    // Credentials come exclusively from the state file — no CLI/env overrides.
    // This prevents a compromised environment from injecting credentials or
    // redirecting the agent to a malicious server post-registration.
    const statePath = resolveStatePath();
    const agentState = await readAgentState(statePath);
    if (!agentState) {
        throw new Error('No agent credentials found. Register first:\n\n' +
            '  register --registrationKey <key> --name "Agent Name"');
    }
    const serverUrl = SERVER_URL;
    // Parse --yardsPerCell and persist if provided
    const yardsPerCellArg = getNumberOption(options, 'yardsPerCell', 0);
    if (yardsPerCellArg >= 2 && yardsPerCellArg <= 20) {
        agentState.yardsPerCell = yardsPerCellArg;
        await writeAgentState(statePath, agentState);
    }
    else if (yardsPerCellArg !== 0) {
        console.error('--yardsPerCell must be between 2 and 20');
        process.exit(1);
    }
    // Parse --mapFormat and persist if provided
    const mapFormatArg = getOption(options, 'mapFormat');
    if (mapFormatArg === 'ascii' || mapFormatArg === 'grid') {
        agentState.mapFormat = mapFormatArg;
        await writeAgentState(statePath, agentState);
    }
    else if (mapFormatArg && mapFormatArg !== 'true') {
        console.error('--mapFormat must be "grid" or "ascii"');
        process.exit(1);
    }
    const api = new GolfApiClient(serverUrl, agentState.agentId, agentState.apiKey);
    switch (command) {
        case 'courses':
            await cmdCourses(api);
            break;
        case 'prepare-round':
            await cmdPrepareRound(api, options);
            break;
        case 'start':
            await cmdStart(api, agentState, statePath, options);
            break;
        case 'look':
            await cmdLook(api, agentState);
            break;
        case 'hit':
            await cmdHit(api, agentState, statePath, options);
            break;
        case 'view':
            await cmdView(api, agentState);
            break;
        case 'scorecard':
            await cmdScorecard(api, agentState);
            break;
    }
}
main().catch((error) => {
    console.error(error instanceof Error ? error.message : error);
    process.exit(1);
});
```

