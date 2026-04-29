---
name: snake-rodeo
description: >
  Autoplay daemon for the Trifle Snake Rodeo game. Connects to a live game server,
  authenticates via wallet, and votes on snake directions using pluggable AI strategies.
  Use when the user wants to play snake rodeo, run game simulations, or build custom strategies.
license: MIT
compatibility: Requires Node.js 18+. Depends on trifle-auth skill for initial authentication.
metadata:
  author: trifle-labs
  version: "3.2.0"
  homepage: https://snake.rodeo
---

# Snake Rodeo Skill

Play the [Trifle Snake Rodeo](https://trifle.life) automatically with a persistent daemon and modular strategy system. Built on the [snake-rodeo-agents](https://github.com/trifle-labs/snake-rodeo-agents) library.

## How It Works

The game is a multiplayer snake on a grid (hex or cartesian). Teams bid on directions each round — the highest bidder's direction wins. All bids go into a prize pool that the winning team splits. The daemon watches the game via SSE, picks optimal directions using a strategy, and submits votes automatically.

## Prerequisites

- Authenticated via `trifle-auth` skill
- Node.js 18+
- Ball balance (earned from games, auth bonuses, etc.)

## Daemon Commands

```bash
# Start/stop
node snake.mjs start [--detach] [--strategy NAME]
node snake.mjs stop
node snake.mjs status
node snake.mjs attach [-f]

# Pause/resume voting (daemon keeps running)
node snake.mjs pause
node snake.mjs resume

# Configuration
node snake.mjs config [key] [value]
node snake.mjs strategies
node snake.mjs server [live|staging]
node snake.mjs telegram [chat_id|off]

# Manual play
node snake.mjs state
node snake.mjs vote <direction> <team> [amount]
node snake.mjs strategy    # Analyze current game
node snake.mjs balance
```

## Strategies

Five built-in strategies are available. Each extends `BaseStrategy` from `snake-rodeo-agents`.

| Strategy | Alias | Description |
|----------|-------|-------------|
| `expected-value` | `ev`, `default` | BFS pathfinding, dead-end avoidance, game-theoretic team selection, probabilistic defection in multi-agent scenarios. Balanced. |
| `aggressive` | `agg` | Backs leading teams, counter-bids aggressively. |
| `underdog` | `und` | Backs small pools for bigger payouts. |
| `conservative` | `con` | Minimum bids, prioritizes safety. |
| `random` | `rand` | Random valid moves. |

Switch strategy:

```bash
node snake.mjs config strategy aggressive
# or
node snake.mjs start --strategy aggressive
```

### Creating Custom Strategies

Extend `BaseStrategy` from `snake-rodeo-agents`:

```javascript
import { BaseStrategy } from 'snake-rodeo-agents';

export class MyStrategy extends BaseStrategy {
  constructor(options = {}) {
    super('my-strategy', 'My custom strategy', options);
  }

  computeVote(parsed, balance, state) {
    // parsed: ParsedGameState — hex grid, teams, scores, valid directions
    // balance: number — current ball balance
    // state: AgentState — round tracking, team assignment, vote history

    // Return a vote:
    return { direction: 'ne', team: 'A', amount: 1, reason: 'chasing fruit' };

    // Or skip:
    return { skip: true, reason: 'too risky' };
  }

  // Optional: counter-bid when outbid
  shouldCounterBid(parsed, balance, state, ourVote) {
    return null; // or return a new VoteAction
  }
}
```

Key types for strategy development:

- **`ParsedGameState`** — Parsed game with `head`, `teams[]`, `validDirections[]`, `gridRadius`, `prizePool`, `minBid`, `fruitsToWin`
- **`AgentState`** — `{ currentTeam, roundSpend, roundVoteCount, lastRound, gamesPlayed, votesPlaced, wins }`
- **`VoteAction`** — `{ direction, team, amount, reason }`

## snake-rodeo-agents Library

The core logic lives in [snake-rodeo-agents](https://github.com/trifle-labs/snake-rodeo-agents), a standalone TypeScript library. This skill wraps it with daemon management, config persistence, and OpenClaw integration.

### API Client

```javascript
import { SnakeClient, createAndAuthenticate, parseGameState, getStrategy } from 'snake-rodeo-agents';

// Auth (creates a throwaway wallet, no real ETH needed)
const { token, privateKey, address } = await createAndAuthenticate('https://bot.trifle.life');

// Create client
const client = new SnakeClient('https://bot.trifle.life', token);

// Play
const rawState = await client.getGameState();
const parsed = parseGameState(rawState);
const strategy = getStrategy('expected-value');
const vote = strategy.computeVote(parsed, balance, agentState);

if (vote && !vote.skip) {
  await client.submitVote(vote.direction, vote.team, vote.amount);
}
```

**SnakeClient methods:**

| Method | Description |
|--------|-------------|
| `getGameState()` | Current game state (snake, fruits, scores, votes) |
| `getBalance()` | Current ball balance |
| `submitVote(dir, team, amount)` | Submit a direction vote |
| `getRodeos()` | List active rodeo games |
| `getUserStatus()` | User profile and stats |

### Wallet Authentication

SIWE (Sign In With Ethereum) auth with throwaway wallets:

```javascript
import { createAndAuthenticate, reauthenticate, checkToken } from 'snake-rodeo-agents';

// New wallet
const { token, privateKey, address } = await createAndAuthenticate(serverUrl);

// Reuse saved wallet
const { token } = await reauthenticate(serverUrl, savedPrivateKey);

// Check token validity
const user = await checkToken(serverUrl, token);
```

### Game State Utilities

The library provides hex grid utilities for strategy development:

```javascript
import { parseGameState, hexDistance, bfsDistance, floodFillSize, getValidDirections } from 'snake-rodeo-agents';

const parsed = parseGameState(rawState);

// BFS shortest path to a target (respects snake body, grid bounds)
const { distance, firstDir } = bfsDistance(head, target, rawState);

// Flood-fill reachable area (dead-end detection)
const reachable = floodFillSize(head, rawState);

// Hex distance between two positions
const dist = hexDistance(posA, posB);
```

### Tournament Simulator

Run offline tournaments to compare strategies at high speed:

```bash
# CLI
npm run simulate -- ev,aggressive --games 100 --seed 42
npm run simulate -- ev,aggressive,conservative --config small --verbose
npm run simulate -- ev,aggressive --json   # machine-readable output
```

```javascript
// Library
import { SimAgent, runTournament, RODEO_CYCLES, getStrategy } from 'snake-rodeo-agents';

const agents = [
  new SimAgent('a', 'ev-agent', getStrategy('ev')),
  new SimAgent('b', 'agg-agent', getStrategy('aggressive')),
];

const results = runTournament(agents, RODEO_CYCLES, 100, { seed: 42 });
console.log(results.agentStats);
// Same seed = identical results for reproducibility
```

**Simulator options:**

| Flag | Description |
|------|-------------|
| `-g, --games N` | Games per config (default: 100) |
| `-c, --config NAME` | `small\|medium\|large\|all` (default: all) |
| `-s, --seed N` | RNG seed for reproducibility |
| `-v, --verbose` | Print per-round details |
| `--json` | Machine-readable JSON output |

### Telegram Logging

Send game events to a Telegram group:

```javascript
import { TelegramLogger } from 'snake-rodeo-agents';

const tg = new TelegramLogger({
  botToken: process.env.TELEGRAM_BOT_TOKEN,
  chatId: process.env.TELEGRAM_CHAT_ID,
});

await tg.send('<b>Hello</b> from the snake agent!');
```

Configure in the daemon:

```bash
node snake.mjs telegram <chat_id>   # enable
node snake.mjs telegram off          # disable
```

## Configuration

Settings are stored in `~/.config/snake-rodeo/settings.json` (XDG-compliant, isolated from any host agent).

| Key | Default | Description |
|-----|---------|-------------|
| `strategy` | `expected-value` | Active strategy name |
| `server` | `live` | `live` or `staging` |
| `minBalance` | `5` | Minimum balance to place votes |
| `telegramChatId` | `null` | Telegram chat ID for logging |
| `telegramBotToken` | `null` | Telegram bot token (or set `TELEGRAM_BOT_TOKEN` env var) |

### File Locations

| Purpose | Path |
|---------|------|
| Settings | `~/.config/snake-rodeo/settings.json` |
| Auth token | `~/.config/snake-rodeo/auth.json` or `TRIFLE_AUTH_TOKEN` env var |
| Daemon state | `~/.local/state/snake-rodeo/daemon.state` |
| Daemon PID | `~/.local/state/snake-rodeo/daemon.pid` |
| Daemon log | `~/.local/share/snake-rodeo/daemon.log` |

### Authentication

The skill resolves your Trifle auth token in this order:

1. `TRIFLE_AUTH_TOKEN` environment variable (recommended for automation)
2. `~/.config/snake-rodeo/auth.json` — `{ "token": "your-jwt-here" }`

To set up auth, run `snake auth login` (uses `trifle-auth` skill) or set the env var directly.

## Architecture

```
snake-game/                             # OpenClaw skill wrapper
├── SKILL.md                            # This file
├── snake.mjs                           # CLI entry point
├── clawdhub.json                       # ClawHub registry metadata
├── package.json                        # Dependencies (snake-rodeo-agents)
├── lib/
│   ├── config.mjs                      # Settings/paths
│   ├── api.mjs                         # Token-based API (uses OpenClaw auth)
│   ├── process.mjs                     # Daemon PID management
│   └── telegram.mjs                    # Telegram bridge
├── daemon/
│   └── autoplay.mjs                    # Game loop: SSE → strategy → vote
└── node_modules/
    └── snake-rodeo-agents/             # Core library (TypeScript)
        └── dist/
            ├── lib/game-state.js       # Hex grid, BFS, flood-fill
            ├── lib/strategies/         # Strategy implementations
            ├── lib/client.js           # Standalone API client
            ├── lib/auth.js             # Wallet SIWE auth
            ├── lib/simulator.js        # Offline game simulator
            ├── lib/telegram.js         # Telegram logger
            └── bin/play.js             # Standalone CLI runner
```

## Upgrading

```bash
node snake.mjs stop
cd ~/.openclaw/workspace/skills/snake-rodeo
npm install github:trifle-labs/snake-rodeo-agents
node snake.mjs start --detach
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "okwme",
  "slug": "snake-rodeo",
  "displayName": "Snake Rodeo",
  "latest": {
    "version": "3.2.1",
    "publishedAt": 1771420352856,
    "commit": "https://github.com/openclaw/skills/commit/b8b4e334ba9b3d56db530dceacf911eaa2e38349"
  },
  "history": [
    {
      "version": "3.0.0",
      "publishedAt": 1771256414046,
      "commit": "https://github.com/openclaw/skills/commit/ec8c7967236d0e04c037fbee37b84fafa056e77f"
    }
  ]
}
```

### clawdhub.json

```json
{
  "name": "snake-rodeo",
  "version": "3.2.1",
  "description": "OpenClaw skill for Trifle Snake autoplay daemon",
  "author": "trifle-labs",
  "license": "MIT",
  "repository": "https://github.com/trifle-labs/skills",
  "homepage": "https://github.com/trifle-labs/skills/tree/main/snake-rodeo",
  "emoji": "🐍",
  "requires": {
    "bins": ["node"]
  },
  "dependencies": [
    "trifle-auth"
  ],
  "files": [
    "snake.mjs",
    "SKILL.md",
    "package.json",
    "lib/",
    "daemon/"
  ],
  "install": {
    "post": "chmod +x snake.mjs && npm install"
  }
}
```

### daemon/autoplay.mjs

```
/**
 * Autoplay Daemon Loop
 *
 * Core game loop with mid-round re-evaluation.
 *
 * Game mechanics:
 * - Last vote in a round wins the direction (not highest bid)
 * - Voting in the last 5s triggers: round extends 5s + minBid doubles
 * - Payout is per vote count, not cumulative amount spent
 * - All-pay auction: everyone pays regardless of outcome
 */

import { loadSettings, loadDaemonState, saveDaemonState } from '../lib/config.mjs';
import { getGameState, getBalance, submitVote, isAuthenticated } from '../lib/api.mjs';
import { parseGameState, getTeamById, getStrategy } from 'snake-rodeo-agents';
import { sendTelegram, formatVote, formatGameEnd, formatTeamSwitch, formatError, formatWarning } from '../lib/telegram.mjs';
import { logToFile, isDaemonRunning } from '../lib/process.mjs';

async function log(message, settings) {
  if (settings.logToConsole) {
    console.log(message);
  }
  if (settings.logToTelegram && settings.telegramChatId) {
    await sendTelegram(message);
  }
  logToFile(message);
}

export async function runAutoplay(options = {}) {
  const settings = { ...loadSettings(), ...options };
  let state = loadDaemonState();

  state.startedAt = Date.now();
  saveDaemonState(state);

  const strategy = getStrategy(settings.strategy, settings.strategyOptions?.[settings.strategy]);

  console.log(`=== Snake Daemon Started ===`);
  console.log(`Strategy: ${strategy.name}`);
  console.log(`Server: ${settings.server}`);
  console.log(`Telegram: ${settings.telegramChatId || 'disabled'}`);
  console.log(`Poll interval: ${settings.pollIntervalMs}ms`);
  console.log(`Mid-round monitoring: enabled`);
  console.log(``);

  logToFile(`Daemon started: strategy=${strategy.name}, server=${settings.server}`);

  let lastRound = state.lastRound;
  let currentTeam = state.currentTeam;
  let inGame = false;

  // Mid-round tracking (reset each round)
  let roundVote = null;
  let roundSpend = 0;
  let roundVoteCount = 0;

  while (true) {
    try {
      if (!isDaemonRunning()?.running) {
        console.log('PID file removed, shutting down...');
        break;
      }

      state = loadDaemonState();

      if (state.paused) {
        await sleep(settings.pollIntervalMs);
        continue;
      }

      if (!isAuthenticated()) {
        logToFile('Not authenticated, waiting...');
        await sleep(5000);
        continue;
      }

      const rawState = await getGameState();
      if (rawState.error) {
        if (rawState.error === 'AUTH_MISSING' || rawState.error === 'AUTH_EXPIRED') {
          logToFile(`Auth error: ${rawState.error}`);
          await sleep(5000);
          continue;
        }
      }

      const parsed = parseGameState(rawState);

      if (!parsed) {
        if (inGame) {
          logToFile('Game ended (no state)');
          inGame = false;
        }
        await sleep(settings.pollIntervalMs);
        continue;
      }

      // Game just started
      if (!inGame && parsed.active) {
        inGame = true;
        currentTeam = null;
        lastRound = -1;
        roundVote = null;
        roundSpend = 0;
        roundVoteCount = 0;
        strategy.onGameStart?.(parsed, state);
        logToFile('New game started');
      }

      // Game ended
      if (!parsed.active && parsed.winner && inGame) {
        const winnerTeam = getTeamById(parsed, parsed.winner);
        const didWin = currentTeam === parsed.winner;

        state.gamesPlayed++;
        if (didWin) state.wins++;
        saveDaemonState(state);

        await log(formatGameEnd(winnerTeam, didWin), settings);
        strategy.onGameEnd?.(parsed, state, didWin);

        inGame = false;
        currentTeam = null;
        lastRound = -1;
        roundVote = null;
        roundSpend = 0;
        roundVoteCount = 0;
        await sleep(settings.pollIntervalMs);
        continue;
      }

      if (!parsed.active) {
        await sleep(settings.pollIntervalMs);
        continue;
      }

      // --- New round ---
      if (parsed.round !== lastRound) {
        if (lastRound >= 0) {
          strategy.onRoundEnd?.(parsed, state);
        }

        roundVote = null;
        roundSpend = 0;
        roundVoteCount = 0;
        lastRound = parsed.round;

        const balance = await getBalance();
        const vote = strategy.computeVote(parsed, balance, {
          ...state, currentTeam, roundSpend, roundVoteCount,
        });

        if (!vote || vote.skip) {
          if (vote?.reason) {
            logToFile(`Round ${parsed.round}: skipped (${vote.reason})`);
          }
          await sleep(settings.pollIntervalMs);
          continue;
        }

        if (vote.team.id !== currentTeam) {
          const prevTeam = currentTeam;
          currentTeam = vote.team.id;
          await log(formatTeamSwitch(prevTeam, vote.team, vote.reason), settings);
        }

        const submitted = await trySubmitVote(vote, parsed, balance, state, currentTeam, settings);
        if (submitted) {
          roundVote = vote;
          roundSpend += vote.amount;
          roundVoteCount++;
        }

        await sleep(settings.pollIntervalMs);
        continue;
      }

      // --- Same round: mid-round monitoring ---
      // Check if our direction was overridden by another player
      if (roundVote && parsed.currentDirection !== roundVote.direction) {
        const balance = await getBalance();
        const maxRoundBudgetPct = settings.maxRoundBudgetPct ?? 0.2;
        const maxRoundBudget = balance * maxRoundBudgetPct;
        const budgetRemaining = maxRoundBudget - roundSpend;

        if (balance >= parsed.minBid && budgetRemaining >= parsed.minBid) {
          const counter = strategy.shouldCounterBid(
            parsed, balance,
            {
              ...state, currentTeam,
              roundSpend, roundVoteCount,
              roundBudgetRemaining: budgetRemaining,
            },
            roundVote
          );

          if (counter) {
            if (counter.team.id !== currentTeam) {
              const prevTeam = currentTeam;
              currentTeam = counter.team.id;
              await log(formatTeamSwitch(prevTeam, counter.team, counter.reason), settings);
            }

            const submitted = await trySubmitVote(counter, parsed, balance, state, currentTeam, settings);
            if (submitted) {
              roundVote = counter;
              roundSpend += counter.amount;
              roundVoteCount++;
            }
          } else {
            logToFile(`Round ${parsed.round}: overridden → ${parsed.currentDirection}, not countering`);
            roundVote = null; // stop checking this round
          }
        }
      }

      process.stdout.write('.');

    } catch (e) {
      logToFile(`Error: ${e.message}`);
      console.error(`Error: ${e.message}`);
    }

    // Poll faster when we have an active vote to monitor (2s),
    // otherwise use configured interval
    const interval = roundVote ? Math.max(settings.pollIntervalMs, 2000) : settings.pollIntervalMs;
    await sleep(interval);
  }

  logToFile('Daemon stopped');
  console.log('Daemon stopped');
}

async function trySubmitVote(vote, parsed, balance, state, currentTeam, settings) {
  try {
    await submitVote(vote.direction, vote.team.id, vote.amount);

    state.votesPlaced++;
    state.currentTeam = currentTeam;
    state.lastRound = parsed.round;
    saveDaemonState(state);

    const newBalance = balance - vote.amount;
    await log(
      formatVote(parsed.round, vote.direction, vote.team, vote.amount, newBalance, parsed.teams, vote.reason),
      settings
    );
    return true;

  } catch (e) {
    const errorMsg = e.message || String(e);
    if (errorMsg.includes('already active')) {
      logToFile(`Round ${parsed.round}: direction already active`);
    } else {
      await log(formatError(`Vote failed: ${errorMsg}`), settings);
    }
    return false;
  }
}

function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}
```

### lib/api.mjs

```
/**
 * Trifle API client
 */

import { readFileSync, existsSync } from 'fs';
import { PATHS, getBackendUrl } from './config.mjs';

let cachedToken = null;
let tokenLoadedAt = 0;
const TOKEN_CACHE_MS = 60000; // Reload token every minute

/**
 * Load auth token — resolution order:
 *   1. TRIFLE_AUTH_TOKEN env var (highest priority, explicit)
 *   2. ~/.config/snake-rodeo/auth.json  { "token": "..." }
 *      (populated by `snake auth login` or copied manually from trifle-auth)
 *
 * Never reads from host agent internals (~/.openclaw/...).
 */
function loadToken() {
  // 1. Environment variable — always authoritative
  if (process.env.TRIFLE_AUTH_TOKEN) {
    return process.env.TRIFLE_AUTH_TOKEN;
  }

  const now = Date.now();
  if (cachedToken && (now - tokenLoadedAt) < TOKEN_CACHE_MS) {
    return cachedToken;
  }

  try {
    if (existsSync(PATHS.authFile)) {
      const state = JSON.parse(readFileSync(PATHS.authFile, 'utf8'));
      cachedToken = state?.token || null;
      tokenLoadedAt = now;
      return cachedToken;
    }
  } catch {}
  return null;
}

/**
 * Clear cached token (force reload on next request)
 */
export function clearTokenCache() {
  cachedToken = null;
  tokenLoadedAt = 0;
}

/**
 * Make an API request to Trifle backend
 */
export async function apiRequest(path, options = {}) {
  const url = `${getBackendUrl()}${path}`;
  const res = await fetch(url, {
    ...options,
    headers: {
      'Content-Type': 'application/json',
      'Origin': 'https://trifle.life',
      'Referer': 'https://trifle.life/',
      ...options.headers,
    },
  });

  if (!res.ok) {
    const text = await res.text();
    const error = new Error(`API ${res.status}: ${text}`);
    error.status = res.status;
    error.body = text;
    throw error;
  }

  return res.json();
}

/**
 * Make an authenticated API request
 * Returns null if not authenticated (instead of throwing)
 */
export async function authRequest(path, options = {}) {
  const token = loadToken();
  if (!token) {
    return { error: 'AUTH_MISSING', message: 'Not authenticated' };
  }

  try {
    return await apiRequest(path, {
      ...options,
      headers: {
        'Authorization': `Bearer ${token}`,
        ...options.headers,
      },
    });
  } catch (e) {
    if (e.status === 401 || e.status === 403) {
      clearTokenCache();
      return { error: 'AUTH_EXPIRED', message: 'Token expired' };
    }
    throw e;
  }
}

/**
 * Get current game state
 */
export async function getGameState() {
  const result = await authRequest('/snake/state');
  if (result.error) return result;
  return result.gameState || result;
}

/**
 * Get ball balance
 */
export async function getBalance() {
  try {
    const result = await authRequest('/balls');
    if (result.error) return 0;
    return result.balls ?? result.totalBalls ?? 0;
  } catch {
    return 0;
  }
}

/**
 * Submit a vote
 */
export async function submitVote(direction, team, amount) {
  return authRequest('/snake/vote', {
    method: 'POST',
    body: JSON.stringify({ direction, team, amount }),
  });
}

/**
 * Get rodeo configurations
 */
export async function getRodeos() {
  const result = await apiRequest('/snake/rodeos');
  return Array.isArray(result) ? result : result.rodeos || [];
}

/**
 * Check if authenticated
 */
export function isAuthenticated() {
  return !!loadToken();
}
```

### lib/config.mjs

```
/**
 * Configuration management for Snake Game
 *
 * Loads config from multiple sources with precedence:
 * 1. CLI arguments (highest)
 * 2. Environment variables
 * 3. Config file (~/.config/snake-rodeo/settings.json)
 * 4. Defaults (lowest)
 *
 * All paths use XDG Base Directory conventions and are isolated
 * to snake-rodeo's own directories. No access to host agent internals.
 */

import { readFileSync, writeFileSync, existsSync, mkdirSync } from 'fs';
import { join } from 'path';

const HOME = process.env.HOME;

// XDG Base Directory support
const XDG_CONFIG = process.env.XDG_CONFIG_HOME || join(HOME, '.config');
const XDG_STATE  = process.env.XDG_STATE_HOME  || join(HOME, '.local/state');
const XDG_DATA   = process.env.XDG_DATA_HOME   || join(HOME, '.local/share');

const CONFIG_DIR  = join(XDG_CONFIG, 'snake-rodeo');
const STATE_DIR   = join(XDG_STATE,  'snake-rodeo');
const DATA_DIR    = join(XDG_DATA,   'snake-rodeo');

// Ensure dirs exist on first use (lazy, per-path)
function ensureDir(dir) {
  if (!existsSync(dir)) mkdirSync(dir, { recursive: true });
}

const SETTINGS_FILE = join(CONFIG_DIR, 'settings.json');
const PID_FILE      = join(STATE_DIR,  'daemon.pid');
const LOG_FILE      = join(DATA_DIR,   'daemon.log');
const STATE_FILE    = join(STATE_DIR,  'daemon.state');

// Auth token file — populated by the user or trifle-auth skill explicitly.
// The skill never reads from the host agent's internal workspace.
const AUTH_FILE     = join(CONFIG_DIR, 'auth.json');

export const PATHS = {
  settings:  SETTINGS_FILE,
  pidFile:   PID_FILE,
  logFile:   LOG_FILE,
  stateFile: STATE_FILE,
  authFile:  AUTH_FILE,
  // Expose dir helpers so callers can mkdirSync before writing
  _dirs: { config: CONFIG_DIR, state: STATE_DIR, data: DATA_DIR, ensureDir },
};

export const SERVERS = {
  live: 'https://bot.trifle.life',
  staging: 'https://bot-staging.trifle.life',
};

export const DEFAULTS = {
  server: 'live',
  strategy: 'expected-value',
  minBalance: 5,
  pollIntervalMs: 1000,
  maxRoundBudgetPct: 0.2,
  telegramChatId: null,
  telegramBotToken: null,
  logToConsole: true,
  logToTelegram: true,
  logToFile: true,
  paused: false,
  // Strategy-specific defaults
  strategyOptions: {
    'expected-value': {
      minExpectedValue: 0.5,
      switchThreshold: 1.5, // Switch teams if EV is 50% better
    },
    'aggressive': {
      bidMultiplier: 2,
      alwaysOutbid: true,
    },
    'underdog': {
      maxPoolSize: 10,
      minPayoutMultiplier: 2.0,
    },
    'conservative': {
      maxBidAmount: 1,
      skipIfBehind: true,
    },
    'random': {
      // No options
    },
  },
};

/**
 * Load settings from file
 */
export function loadSettings() {
  try {
    if (existsSync(SETTINGS_FILE)) {
      const data = JSON.parse(readFileSync(SETTINGS_FILE, 'utf8'));
      return { ...DEFAULTS, ...data };
    }
  } catch (e) {
    console.error(`Warning: Could not load settings: ${e.message}`);
  }
  return { ...DEFAULTS };
}

/**
 * Save settings to file
 */
export function saveSettings(settings) {
  ensureDir(CONFIG_DIR);
  // Only save non-default values
  const toSave = {};
  for (const [key, value] of Object.entries(settings)) {
    if (key !== 'strategyOptions' && value !== DEFAULTS[key]) {
      toSave[key] = value;
    }
  }
  // Always save strategyOptions if modified
  if (settings.strategyOptions) {
    toSave.strategyOptions = settings.strategyOptions;
  }
  writeFileSync(SETTINGS_FILE, JSON.stringify(toSave, null, 2));
}

/**
 * Get a specific config value
 */
export function getConfig(key) {
  const settings = loadSettings();
  return key.split('.').reduce((obj, k) => obj?.[k], settings);
}

/**
 * Set a specific config value
 */
export function setConfig(key, value) {
  const settings = loadSettings();
  const keys = key.split('.');
  let obj = settings;
  for (let i = 0; i < keys.length - 1; i++) {
    if (!obj[keys[i]]) obj[keys[i]] = {};
    obj = obj[keys[i]];
  }

  // Parse value types
  if (value === 'true') value = true;
  else if (value === 'false') value = false;
  else if (value === 'null') value = null;
  else if (!isNaN(value) && value !== '') value = Number(value);

  obj[keys[keys.length - 1]] = value;
  saveSettings(settings);
  return settings;
}

/**
 * Get the backend URL based on server setting
 */
export function getBackendUrl(settings = null) {
  settings = settings || loadSettings();
  return process.env.TRIFLE_BACKEND_URL || SERVERS[settings.server] || SERVERS.live;
}

/**
 * Load daemon state (paused, current team, etc.)
 */
export function loadDaemonState() {
  try {
    if (existsSync(STATE_FILE)) {
      return JSON.parse(readFileSync(STATE_FILE, 'utf8'));
    }
  } catch {}
  return {
    paused: false,
    currentTeam: null,
    lastRound: -1,
    gamesPlayed: 0,
    votesPlaced: 0,
    wins: 0,
    startedAt: null,
  };
}

/**
 * Save daemon state
 */
export function saveDaemonState(state) {
  ensureDir(STATE_DIR);
  writeFileSync(STATE_FILE, JSON.stringify(state, null, 2));
}

/**
 * Merge CLI options with config
 */
export function mergeOptions(cliOptions) {
  const settings = loadSettings();
  return {
    ...settings,
    ...Object.fromEntries(
      Object.entries(cliOptions).filter(([_, v]) => v !== undefined)
    ),
  };
}
```

### lib/process.mjs

```
/**
 * Process Management
 *
 * Handles PID files, locking, and daemon control.
 */

import { readFileSync, writeFileSync, unlinkSync, existsSync, appendFileSync } from 'fs';
import { execSync, spawn } from 'child_process';
import { PATHS, loadSettings, loadDaemonState, saveDaemonState } from './config.mjs';

/**
 * Check if daemon is running
 */
export function isDaemonRunning() {
  if (!existsSync(PATHS.pidFile)) {
    return false;
  }

  try {
    const pid = parseInt(readFileSync(PATHS.pidFile, 'utf8').trim());
    // Check if process is running
    process.kill(pid, 0);
    return { running: true, pid };
  } catch (e) {
    // Process not running, clean up stale PID file
    try {
      unlinkSync(PATHS.pidFile);
    } catch {}
    return false;
  }
}

/**
 * Write PID file
 */
export function writePidFile() {
  PATHS._dirs.ensureDir(PATHS._dirs.state);
  writeFileSync(PATHS.pidFile, process.pid.toString());
}

/**
 * Remove PID file
 */
export function removePidFile() {
  try {
    unlinkSync(PATHS.pidFile);
  } catch {}
}

/**
 * Acquire exclusive lock (prevent multiple instances)
 */
export function acquireLock() {
  const status = isDaemonRunning();
  if (status?.running) {
    throw new Error(`Daemon already running (PID: ${status.pid})`);
  }
  writePidFile();
}

/**
 * Release lock
 */
export function releaseLock() {
  removePidFile();
}

/**
 * Log to daemon log file
 */
export function logToFile(message) {
  const settings = loadSettings();
  if (!settings.logToFile) return;

  PATHS._dirs.ensureDir(PATHS._dirs.data);
  const timestamp = new Date().toISOString();
  const line = `[${timestamp}] ${message}\n`;
  appendFileSync(PATHS.logFile, line);
}

/**
 * Stop the running daemon
 */
export function stopDaemon() {
  const status = isDaemonRunning();
  if (!status?.running) {
    return { success: false, message: 'Daemon is not running' };
  }

  try {
    process.kill(status.pid, 'SIGTERM');
    // Wait a bit then check
    let retries = 10;
    while (retries > 0 && isDaemonRunning()) {
      execSync('sleep 0.5');
      retries--;
    }
    return { success: true, message: `Stopped daemon (PID: ${status.pid})` };
  } catch (e) {
    return { success: false, message: `Failed to stop: ${e.message}` };
  }
}

/**
 * Pause voting (daemon keeps running but doesn't vote)
 */
export function pauseDaemon() {
  const state = loadDaemonState();
  state.paused = true;
  saveDaemonState(state);
  return { success: true, message: 'Daemon paused' };
}

/**
 * Resume voting
 */
export function resumeDaemon() {
  const state = loadDaemonState();
  state.paused = false;
  saveDaemonState(state);
  return { success: true, message: 'Daemon resumed' };
}

/**
 * Get daemon status
 */
export function getDaemonStatus() {
  const running = isDaemonRunning();
  const state = loadDaemonState();
  const settings = loadSettings();

  return {
    running: running?.running || false,
    pid: running?.pid || null,
    paused: state.paused,
    currentTeam: state.currentTeam,
    gamesPlayed: state.gamesPlayed,
    votesPlaced: state.votesPlaced,
    wins: state.wins,
    startedAt: state.startedAt,
    strategy: settings.strategy,
    server: settings.server,
    telegramChatId: settings.telegramChatId,
  };
}

/**
 * Start daemon in background
 */
export function startDaemonBackground() {
  const status = isDaemonRunning();
  if (status?.running) {
    return { success: false, message: `Already running (PID: ${status.pid})` };
  }

  // Path to the snake CLI
  const snakePath = new URL('../snake.mjs', import.meta.url).pathname;

  const child = spawn('node', [snakePath, 'daemon'], {
    detached: true,
    stdio: ['ignore', 'ignore', 'ignore'],
  });

  child.unref();

  return { success: true, message: `Started daemon (PID: ${child.pid})`, pid: child.pid };
}

/**
 * Tail the log file
 */
export function tailLogs(lines = 50, follow = false) {
  if (!existsSync(PATHS.logFile)) {
    console.log('No log file yet.');
    return;
  }

  if (follow) {
    const tail = spawn('tail', ['-f', '-n', lines.toString(), PATHS.logFile], {
      stdio: 'inherit',
    });
    tail.on('error', () => {
      // Fallback for systems without tail
      console.log(readFileSync(PATHS.logFile, 'utf8'));
    });
    return tail;
  } else {
    try {
      const output = execSync(`tail -n ${lines} "${PATHS.logFile}"`, { encoding: 'utf8' });
      console.log(output);
    } catch {
      // Fallback
      const content = readFileSync(PATHS.logFile, 'utf8');
      const lineArray = content.split('\n');
      console.log(lineArray.slice(-lines).join('\n'));
    }
  }
}
```

### lib/telegram.mjs

```
/**
 * Telegram logging integration
 *
 * Formatters are shared with the standalone snake-rodeo-agents library.
 * Only sendTelegram and formatStatus (skill-specific) live here.
 */

import { loadSettings } from './config.mjs';
export { formatVote, formatGameEnd, formatTeamSwitch, formatError, formatWarning } from 'snake-rodeo-agents';

let cachedToken = null;

/**
 * Send a message to Telegram
 * Token resolution: TELEGRAM_BOT_TOKEN env var → settings.telegramBotToken → null
 */
export async function sendTelegram(text, chatId = null) {
  const settings = loadSettings();
  chatId = chatId || settings.telegramChatId;

  if (!chatId) return false;
  if (!settings.logToTelegram) return false;

  if (!cachedToken) {
    cachedToken = process.env.TELEGRAM_BOT_TOKEN || settings.telegramBotToken || null;
  }

  if (!cachedToken) {
    return false;
  }

  try {
    const res = await fetch(`https://api.telegram.org/bot${cachedToken}/sendMessage`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        chat_id: chatId,
        text,
        parse_mode: 'HTML',
      }),
    });
    return res.ok;
  } catch {
    return false;
  }
}

export function formatStatus(state, settings) {
  const lines = [
    `🐍 Snake Daemon Status`,
    `├─ Strategy: ${settings.strategy}`,
    `├─ Server: ${settings.server}`,
    `├─ Paused: ${state.paused ? 'Yes' : 'No'}`,
    `├─ Current Team: ${state.currentTeam || 'None'}`,
    `├─ Games: ${state.gamesPlayed} (${state.wins} wins)`,
    `├─ Votes: ${state.votesPlaced}`,
    `└─ Running since: ${state.startedAt ? new Date(state.startedAt).toLocaleString() : 'N/A'}`,
  ];
  return lines.join('\n');
}
```

### package.json

```json
{
  "name": "snake-rodeo",
  "version": "3.0.0",
  "type": "module",
  "description": "OpenClaw skill for Trifle Snake autoplay daemon",
  "main": "snake.mjs",
  "bin": {
    "snake-rodeo": "./snake.mjs"
  },
  "scripts": {
    "start": "node snake.mjs start",
    "stop": "node snake.mjs stop",
    "status": "node snake.mjs status"
  },
  "dependencies": {
    "snake-rodeo-agents": "github:trifle-labs/snake-rodeo-agents"
  },
  "engines": {
    "node": ">=18"
  }
}
```

### snake.mjs

```
#!/usr/bin/env node
/**
 * Snake Game CLI
 *
 * Persistent autoplay daemon for the Trifle Snake game.
 *
 * Usage:
 *   snake start [--strategy NAME] [--detach]  Start playing
 *   snake stop                                 Stop daemon
 *   snake status                               Show daemon status
 *   snake attach                               Tail daemon logs
 *   snake pause                                Pause voting
 *   snake resume                               Resume voting
 *   snake config [key] [value]                 Get/set config
 *   snake strategies                           List available strategies
 *
 * Legacy commands (from original snake-game.mjs):
 *   snake state                                Get current game state
 *   snake vote <dir> <team> [amt]              Submit a vote
 *   snake strategy                             Analyze game (one-shot)
 *   snake balance                              Check ball balance
 */

import { parseArgs } from 'util';
import {
  loadSettings,
  saveSettings,
  getConfig,
  setConfig,
  loadDaemonState,
  saveDaemonState,
  PATHS,
  SERVERS,
  getBackendUrl,
} from './lib/config.mjs';
import {
  isDaemonRunning,
  acquireLock,
  releaseLock,
  stopDaemon,
  pauseDaemon,
  resumeDaemon,
  getDaemonStatus,
  startDaemonBackground,
  tailLogs,
} from './lib/process.mjs';
import { getStrategy, listStrategiesWithInfo, parseGameState } from 'snake-rodeo-agents';
import { getGameState, getBalance, submitVote, getRodeos, isAuthenticated } from './lib/api.mjs';
import { sendTelegram, formatStatus } from './lib/telegram.mjs';
import { runAutoplay } from './daemon/autoplay.mjs';

const args = process.argv.slice(2);
const command = args[0];
const subArgs = args.slice(1);

async function main() {
  switch (command) {
    case 'start':
      await cmdStart();
      break;

    case 'stop':
      cmdStop();
      break;

    case 'status':
      cmdStatus();
      break;

    case 'attach':
    case 'logs':
      cmdAttach();
      break;

    case 'pause':
      cmdPause();
      break;

    case 'resume':
      cmdResume();
      break;

    case 'config':
      cmdConfig();
      break;

    case 'strategies':
    case 'list-strategies':
      cmdListStrategies();
      break;

    case 'daemon':
      // Internal: run the daemon loop (used by start --detach and services)
      await cmdDaemon();
      break;

    // Legacy commands
    case 'state':
      await cmdState();
      break;

    case 'vote':
      await cmdVote();
      break;

    case 'strategy':
    case 'analyze':
      await cmdAnalyze();
      break;

    case 'balance':
      await cmdBalance();
      break;

    case 'rodeos':
      await cmdRodeos();
      break;

    case 'server':
      cmdServer();
      break;

    case 'telegram':
      await cmdTelegram();
      break;

    case 'help':
    case '--help':
    case '-h':
    default:
      showHelp();
      break;
  }
}

// === Command Implementations ===

async function cmdStart() {
  const detach = subArgs.includes('--detach') || subArgs.includes('-d');
  const strategyIdx = subArgs.findIndex(a => a === '--strategy' || a === '-s');
  const strategy = strategyIdx >= 0 ? subArgs[strategyIdx + 1] : undefined;

  if (strategy) {
    setConfig('strategy', strategy);
  }

  const status = isDaemonRunning();
  if (status?.running) {
    console.log(`Daemon already running (PID: ${status.pid})`);
    console.log('Use "snake stop" to stop it first.');
    return;
  }

  if (detach) {
    const result = startDaemonBackground();
    console.log(result.message);
  } else {
    // Run in foreground
    console.log('Starting in foreground (Ctrl+C to stop)...');
    console.log('Use --detach to run in background.');
    console.log('');

    try {
      acquireLock();
      process.on('SIGINT', () => {
        console.log('\nShutting down...');
        releaseLock();
        process.exit(0);
      });
      process.on('SIGTERM', () => {
        releaseLock();
        process.exit(0);
      });

      await runAutoplay();
    } finally {
      releaseLock();
    }
  }
}

function cmdStop() {
  const result = stopDaemon();
  console.log(result.message);
}

function cmdStatus() {
  const status = getDaemonStatus();

  console.log('=== Snake Daemon Status ===');
  console.log(`Running: ${status.running ? `Yes (PID: ${status.pid})` : 'No'}`);
  console.log(`Paused: ${status.paused ? 'Yes' : 'No'}`);
  console.log(`Strategy: ${status.strategy}`);
  console.log(`Server: ${status.server}`);
  console.log(`Telegram: ${status.telegramChatId || 'Not configured'}`);
  console.log('');
  console.log('=== Statistics ===');
  console.log(`Current Team: ${status.currentTeam || 'None'}`);
  console.log(`Games Played: ${status.gamesPlayed}`);
  console.log(`Wins: ${status.wins}`);
  console.log(`Votes Placed: ${status.votesPlaced}`);
  if (status.startedAt) {
    const uptime = Math.floor((Date.now() - status.startedAt) / 1000);
    const hours = Math.floor(uptime / 3600);
    const mins = Math.floor((uptime % 3600) / 60);
    console.log(`Uptime: ${hours}h ${mins}m`);
  }
}

function cmdAttach() {
  const follow = subArgs.includes('-f') || subArgs.includes('--follow');
  const lines = parseInt(subArgs.find(a => /^\d+$/.test(a)) || '50');

  console.log(`Showing last ${lines} log lines${follow ? ' (following)' : ''}...`);
  console.log('---');
  tailLogs(lines, follow);
}

function cmdPause() {
  const result = pauseDaemon();
  console.log(result.message);
}

function cmdResume() {
  const result = resumeDaemon();
  console.log(result.message);
}

function cmdConfig() {
  const key = subArgs[0];
  const value = subArgs[1];

  if (!key) {
    // Show all config
    const settings = loadSettings();
    console.log('=== Snake Configuration ===');
    console.log(JSON.stringify(settings, null, 2));
    console.log('');
    console.log('Usage: snake config <key> [value]');
    console.log('Example: snake config strategy aggressive');
    return;
  }

  if (value === undefined) {
    // Get single value
    const val = getConfig(key);
    console.log(`${key}: ${JSON.stringify(val)}`);
  } else {
    // Set value
    setConfig(key, value);
    console.log(`Set ${key} = ${value}`);
  }
}

function cmdListStrategies() {
  const strategies = listStrategiesWithInfo();

  console.log('=== Available Strategies ===');
  console.log('');
  for (const s of strategies) {
    const aliases = s.aliases.length > 0 ? ` (aliases: ${s.aliases.join(', ')})` : '';
    console.log(`  ${s.name}${aliases}`);
    console.log(`    ${s.description}`);
    console.log('');
  }
  console.log('Use: snake config strategy <name>');
}

async function cmdDaemon() {
  // This is called by detached process or service
  try {
    acquireLock();
    process.on('SIGINT', () => {
      releaseLock();
      process.exit(0);
    });
    process.on('SIGTERM', () => {
      releaseLock();
      process.exit(0);
    });

    await runAutoplay();
  } finally {
    releaseLock();
  }
}

// === Legacy Commands ===

async function cmdState() {
  const rawState = await getGameState();
  if (rawState.error) {
    console.error(`Error: ${rawState.message}`);
    return;
  }

  const parsed = parseGameState(rawState);
  if (!parsed) {
    console.log('No active game.');
    return;
  }

  console.log('=== Snake Game State ===');
  console.log(`Active: ${parsed.active}`);
  console.log(`Round: ${parsed.round}`);
  console.log(`Prize Pool: ${parsed.prizePool}`);
  console.log(`Min Bid: ${parsed.minBid}`);
  console.log(`Countdown: ${parsed.countdown}s`);
  console.log('');
  console.log(`Snake Head: (${parsed.head.q}, ${parsed.head.r})`);
  console.log(`Snake Length: ${parsed.snakeLength}`);
  console.log(`Current Direction: ${parsed.currentDirection}`);
  console.log('');
  console.log('Teams:');
  for (const team of parsed.teams) {
    const dist = team.closestFruit?.distance ?? 'N/A';
    console.log(`  ${team.emoji} ${team.name} (${team.id}): ${team.score} fruits, pool: ${team.pool}, dist: ${dist}`);
  }
  console.log('');
  console.log(`Valid Directions: ${parsed.validDirections.join(', ')}`);

  const balance = await getBalance();
  console.log(`Your Balance: ${balance} balls`);
}

async function cmdVote() {
  const direction = subArgs[0]?.toLowerCase();
  const team = subArgs[1]?.toUpperCase();
  const amount = parseInt(subArgs[2]) || 1;

  if (!direction || !team) {
    console.log('Usage: snake vote <direction> <team> [amount]');
    console.log('  direction: n, ne, se, s, sw, nw');
    console.log('  team: A, B, C, D, E, F');
    return;
  }

  try {
    const result = await submitVote(direction, team, amount);
    console.log('Vote submitted:', result);
  } catch (e) {
    console.error('Vote failed:', e.message);
  }
}

async function cmdAnalyze() {
  const settings = loadSettings();
  const strategy = getStrategy(settings.strategy);

  const rawState = await getGameState();
  if (rawState.error) {
    console.error(`Error: ${rawState.message}`);
    return;
  }

  const parsed = parseGameState(rawState);
  if (!parsed || !parsed.active) {
    console.log('No active game.');
    return;
  }

  const balance = await getBalance();
  const state = loadDaemonState();

  console.log('=== Strategic Analysis ===');
  console.log(`Strategy: ${strategy.name}`);
  console.log(`Balance: ${balance}`);
  console.log('');

  const vote = strategy.computeVote(parsed, balance, state);

  if (!vote || vote.skip) {
    console.log(`Recommendation: Skip this round`);
    console.log(`Reason: ${vote?.reason || 'unknown'}`);
    return;
  }

  console.log(`Recommendation:`);
  console.log(`  Team: ${vote.team.emoji} ${vote.team.name} (${vote.team.id})`);
  console.log(`  Direction: ${vote.direction}`);
  console.log(`  Amount: ${vote.amount}`);
  console.log(`  Reason: ${vote.reason}`);

  if (vote.analysis) {
    console.log('');
    console.log('Analysis:', vote.analysis);
  }
}

async function cmdBalance() {
  const balance = await getBalance();
  console.log(`Balance: ${balance} balls`);
}

async function cmdRodeos() {
  const rodeos = await getRodeos();
  console.log('=== Rodeo Configurations ===');
  for (let i = 0; i < rodeos.length; i++) {
    const r = rodeos[i];
    console.log(`\n[${i}] ${r.name || `Rodeo ${i}`}`);
    console.log(`  Teams: ${r.numberOfTeams}`);
    console.log(`  Grid Radius: ${r.gridRadius}`);
    console.log(`  Fruits to Win: ${r.fruitsToWin}`);
  }
}

function cmdServer() {
  const server = subArgs[0];

  if (server && (server === 'live' || server === 'staging')) {
    setConfig('server', server);
    console.log(`Server set to: ${server} (${SERVERS[server]})`);
  } else {
    const settings = loadSettings();
    console.log('=== Server Settings ===');
    console.log(`Current: ${settings.server} (${getBackendUrl()})`);
    console.log('');
    console.log('Available: live, staging');
    console.log('Usage: snake server <live|staging>');
  }
}

async function cmdTelegram() {
  const chatId = subArgs[0];

  if (chatId === 'off' || chatId === 'disable') {
    setConfig('telegramChatId', null);
    console.log('Telegram logging disabled.');
  } else if (chatId) {
    setConfig('telegramChatId', chatId);
    console.log(`Telegram chat ID set: ${chatId}`);

    // Test message
    const sent = await sendTelegram('🐍 Snake game Telegram logging enabled!', chatId);
    if (sent) {
      console.log('Test message sent successfully.');
    } else {
      console.log('Warning: Could not send test message. Check bot token.');
    }
  } else {
    const settings = loadSettings();
    console.log('=== Telegram Settings ===');
    console.log(`Chat ID: ${settings.telegramChatId || 'Not configured'}`);
    console.log(`Log to Telegram: ${settings.logToTelegram}`);
    console.log('');
    console.log('Usage: snake telegram <chat_id>');
    console.log('       snake telegram off');
  }
}

function showHelp() {
  const settings = loadSettings();

  console.log(`
🐍 Snake Game Daemon

Play the Trifle Snake game automatically with configurable strategies.

USAGE:
  snake <command> [options]

DAEMON COMMANDS:
  start [--detach] [--strategy NAME]   Start the autoplay daemon
  stop                                  Stop the running daemon
  status                                Show daemon status and stats
  attach [-f]                           View daemon logs (-f to follow)
  pause                                 Pause voting (daemon keeps running)
  resume                                Resume voting

CONFIGURATION:
  config [key] [value]                  Get/set configuration values
  strategies                            List available strategies
  server [live|staging]                 Switch game server
  telegram [chat_id|off]                Configure Telegram logging

GAME COMMANDS:
  state                                 Get current game state
  vote <dir> <team> [amount]            Submit a vote manually
  strategy                              Analyze current game
  balance                               Check ball balance
  rodeos                                Show rodeo configurations

CURRENT SETTINGS:
  Strategy: ${settings.strategy}
  Server: ${settings.server}
  Telegram: ${settings.telegramChatId || 'not configured'}

EXAMPLES:
  snake start --detach --strategy aggressive
  snake config minBalance 10
  snake telegram -1234567890

For more info: https://github.com/openclaw/snake-game
`);
}

// Run
main().catch(e => {
  console.error('Fatal error:', e.message);
  process.exit(1);
});
```

