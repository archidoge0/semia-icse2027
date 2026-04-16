---
name: whoopskill
description: WHOOP CLI with health insights, trends analysis, and data fetching (sleep, recovery, HRV, strain).
homepage: https://github.com/koala73/whoopskill
metadata: {"clawdis":{"emoji":"💪","requires":{"bins":["node"],"env":["WHOOP_CLIENT_ID","WHOOP_CLIENT_SECRET","WHOOP_REDIRECT_URI"]},"install":[{"id":"npm","kind":"npm","package":"whoopskill","bins":["whoopskill"],"label":"Install whoopskill (npm)"}]}}
---

# whoopskill

Use `whoopskill` to fetch WHOOP health metrics (sleep, recovery, HRV, strain, workouts).

Install: `npm install -g whoopskill` | [GitHub](https://github.com/koala73/whoopskill)

Quick start
- `whoopskill summary` — one-liner: Recovery: 52% | HRV: 39ms | Sleep: 40% | Strain: 6.7
- `whoopskill summary --color` — color-coded summary with 🟢🟡🔴 status indicators
- `whoopskill trends` — 7-day trends with averages and direction arrows
- `whoopskill trends --days 30 --pretty` — 30-day trend analysis
- `whoopskill insights --pretty` — AI-style health recommendations
- `whoopskill --pretty` — human-readable output with emojis
- `whoopskill recovery` — recovery score, HRV, RHR
- `whoopskill sleep` — sleep performance, stages
- `whoopskill workout` — workouts with strain
- `whoopskill --date 2025-01-03` — specific date

Analysis commands
- `summary` — quick health snapshot (add `--color` for status indicators)
- `trends` — multi-day averages with trend arrows (↑↓→)
- `insights` — personalized recommendations based on your data

Data types
- `profile` — user info (name, email)
- `body` — height, weight, max HR
- `sleep` — sleep stages, efficiency, respiratory rate
- `recovery` — recovery %, HRV, RHR, SpO2, skin temp
- `workout` — strain, HR zones, calories
- `cycle` — daily strain, calories

Combine types
- `whoopskill --sleep --recovery --body`

Auth
- `whoopskill auth login` — OAuth flow (opens browser)
- `whoopskill auth status` — check token status
- `whoopskill auth logout` — clear tokens

Notes
- Output is JSON to stdout (use `--pretty` for human-readable)
- Tokens stored in `~/.whoop-cli/tokens.json` (auto-refresh)
- Uses WHOOP API v2
- Date follows WHOOP day boundary (4am cutoff)
- WHOOP apps with <10 users don't need review (immediate use)

Sample: `whoopskill summary --color`
```
📅 2026-01-25
🟢 Recovery: 85% | HRV: 39ms | RHR: 63bpm
🟡 Sleep: 79% | 6.9h | Efficiency: 97%
🔴 Strain: 0.1 (optimal: ~14) | 579 cal
```

Sample: `whoopskill trends`
```
📊 7-Day Trends

💚 Recovery: 62.1% avg (34-86) →
💓 HRV: 33.8ms avg (26-42) →
❤️ RHR: 63.8bpm avg (60-68) →
😴 Sleep: 75.4% avg (69-79) →
🛏️ Hours: 6.5h avg (5.7-7.8) ↓
🔥 Strain: 5.9 avg (0.1-9.0) ↓
```

Sample: `whoopskill insights`
```
💡 Insights & Recommendations

✅ Green Recovery
   Recovery at 85% — body is primed for high strain.
   → Great day for intense training or competition.

✅ HRV Above Baseline
   Today's HRV (39ms) is 21% above your 7-day average.
   → Excellent recovery. Good day for peak performance.

⚠️ Mild Sleep Debt
   You have 2.0 hours of sleep debt.
   → Consider an earlier bedtime tonight.

✅ Strain Capacity Available
   Current strain: 0.1. Optimal target: ~14.
   → Room for 13.9 more strain today.
```

Sample: `whoopskill --sleep --recovery` (JSON)
```json
{
  "date": "2026-01-05",
  "fetched_at": "2026-01-05T13:49:22.782Z",
  "body": {
    "height_meter": 1.83,
    "weight_kilogram": 82.5,
    "max_heart_rate": 182
  },
  "sleep": [
    {
      "id": "4c311bd4-370f-49ff-b58c-0578d543e9d2",
      "cycle_id": 1236731435,
      "user_id": 245199,
      "created_at": "2026-01-05T00:23:34.264Z",
      "updated_at": "2026-01-05T02:23:54.686Z",
      "start": "2026-01-04T19:51:57.280Z",
      "end": "2026-01-05T01:30:48.660Z",
      "timezone_offset": "+04:00",
      "nap": false,
      "score_state": "SCORED",
      "score": {
        "stage_summary": {
          "total_in_bed_time_milli": 20331380,
          "total_awake_time_milli": 4416000,
          "total_light_sleep_time_milli": 6968320,
          "total_slow_wave_sleep_time_milli": 4953060,
          "total_rem_sleep_time_milli": 3994000,
          "sleep_cycle_count": 4,
          "disturbance_count": 4
        },
        "sleep_needed": {
          "baseline_milli": 26783239,
          "need_from_sleep_debt_milli": 6637715,
          "need_from_recent_strain_milli": 148919
        },
        "respiratory_rate": 14.12,
        "sleep_performance_percentage": 40,
        "sleep_consistency_percentage": 60,
        "sleep_efficiency_percentage": 78.28
      }
    }
  ],
  "workout": [
    {
      "id": "4279883e-3d23-45cd-848c-3afa28dca3f8",
      "user_id": 245199,
      "start": "2026-01-05T03:14:13.417Z",
      "end": "2026-01-05T04:06:45.532Z",
      "sport_name": "hiit",
      "score_state": "SCORED",
      "score": {
        "strain": 6.19,
        "average_heart_rate": 108,
        "max_heart_rate": 144,
        "kilojoule": 819.38,
        "zone_durations": {
          "zone_zero_milli": 167000,
          "zone_one_milli": 1420000,
          "zone_two_milli": 1234980,
          "zone_three_milli": 330000,
          "zone_four_milli": 0,
          "zone_five_milli": 0
        }
      }
    }
  ],
  "profile": {
    "user_id": 245199,
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe"
  },
  "recovery": [
    {
      "cycle_id": 1236731435,
      "sleep_id": "4c311bd4-370f-49ff-b58c-0578d543e9d2",
      "user_id": 245199,
      "score_state": "SCORED",
      "score": {
        "recovery_score": 52,
        "resting_heart_rate": 60,
        "hrv_rmssd_milli": 38.87,
        "spo2_percentage": 96.4,
        "skin_temp_celsius": 33.19
      }
    }
  ],
  "cycle": [
    {
      "id": 1236731435,
      "user_id": 245199,
      "start": "2026-01-04T19:51:57.280Z",
      "end": null,
      "score_state": "SCORED",
      "score": {
        "strain": 6.66,
        "kilojoule": 6172.94,
        "average_heart_rate": 71,
        "max_heart_rate": 144
      }
    }
  ]
}
```

## [Additional Markdown]

### README.md

# WHOOP Skill

[![npm version](https://img.shields.io/npm/v/whoopskill.svg)](https://www.npmjs.com/package/whoopskill)

CLI for fetching WHOOP health data via the WHOOP API v2.

## Install

```bash
npm install -g whoopskill
```

## Quick Start

```bash
# One-liner health snapshot
whoopskill summary
# Output: 2026-01-05 | Recovery: 52% | HRV: 39ms | RHR: 60 | Sleep: 40% | Strain: 6.7

# Human-readable output
whoopskill --pretty

# JSON output (default)
whoopskill
```

## Setup

Before using, you need to configure WHOOP API credentials:

1. Register a WHOOP application at [developer.whoop.com](https://developer.whoop.com)
   - Apps with <10 users don't need WHOOP review (immediate use)

2. Set environment variables:
```bash
export WHOOP_CLIENT_ID=your_client_id
export WHOOP_CLIENT_SECRET=your_client_secret
export WHOOP_REDIRECT_URI=https://your-redirect-uri.com/callback
```

Or create a `.env` file in your working directory.

3. Authenticate:
```bash
whoopskill auth login
```

Tokens are stored in `~/.whoop-cli/tokens.json` and auto-refresh when expired.

## Usage

```bash
# Fetch all today's data
whoopskill

# One-liner health snapshot
whoopskill summary

# Human-readable output
whoopskill --pretty

# Specific data type
whoopskill profile
whoopskill body
whoopskill sleep
whoopskill recovery
whoopskill workout
whoopskill cycle

# Multiple types
whoopskill --sleep --recovery --body

# Specific date (ISO format)
whoopskill --date 2025-01-03

# Pagination
whoopskill workout --limit 50
whoopskill workout --all
```

## Auth Commands

```bash
whoopskill auth login    # OAuth flow (opens browser)
whoopskill auth status   # Check token status
whoopskill auth refresh  # Refresh access token using refresh token
whoopskill auth logout   # Clear tokens
```

## Keeping tokens fresh (recommended for cron/servers)

If you run `whoopskill` from cron/systemd, you may occasionally see authentication failures if a token refresh is missed or the token file becomes stale.

Important:
- `whoopskill auth status` **does not refresh tokens** — it only reports whether they’re expired.
- For automation, you must call `whoopskill auth refresh` periodically.

Recommended pattern:
- Run `whoopskill auth login` once interactively (creates `~/.whoop-cli/tokens.json`).
- Run a small periodic monitor that calls `whoopskill auth refresh` and performs a lightweight fetch.

An example monitor script + systemd timer/cron examples are included here:
- `examples/monitor/whoop-refresh-monitor.sh`
- `examples/monitor/systemd/*`
- `examples/monitor/cron/README-cron.txt`

If refresh fails with an expired refresh token, you must re-authenticate:

```bash
whoopskill auth login
```

## Data Types

| Type | Description |
|------|-------------|
| `profile` | User info (name, email) |
| `body` | Body measurements (height, weight, max HR) |
| `sleep` | Sleep records with stages, efficiency, respiratory rate |
| `recovery` | Recovery score, HRV, RHR, SpO2, skin temp |
| `workout` | Workouts with strain, HR zones, calories |
| `cycle` | Daily physiological cycle (strain, calories) |

## Options

| Flag | Description |
|------|-------------|
| `-d, --date <date>` | Date in ISO format (YYYY-MM-DD) |
| `-l, --limit <n>` | Max results per page (default: 25) |
| `-a, --all` | Fetch all pages |
| `-p, --pretty` | Human-readable output |
| `--profile` | Include profile |
| `--body` | Include body measurements |
| `--sleep` | Include sleep |
| `--recovery` | Include recovery |
| `--workout` | Include workouts |
| `--cycle` | Include cycle |

## Output

JSON to stdout by default. Use `--pretty` for human-readable format.

```json
{
  "date": "2025-01-05",
  "fetched_at": "2025-01-05T12:00:00.000Z",
  "profile": { "user_id": 123, "first_name": "John" },
  "body": { "height_meter": 1.83, "weight_kilogram": 82.5, "max_heart_rate": 182 },
  "recovery": [{ "score": { "recovery_score": 52, "hrv_rmssd_milli": 38.9 }}],
  "sleep": [{ "score": { "sleep_performance_percentage": 40 }}],
  "workout": [{ "sport_name": "hiit", "score": { "strain": 6.2 }}],
  "cycle": [{ "score": { "strain": 6.7 }}]
}
```

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success |
| 1 | General error |
| 2 | Authentication error |
| 3 | Rate limit exceeded |
| 4 | Network error |

## Requirements

- Node.js 22+
- WHOOP membership with API access

## Development

```bash
git clone https://github.com/koala73/whoopskill.git
cd whoopskill
npm install
npm run dev      # Run with tsx
npm run build    # Compile TypeScript
```

## License

MIT


## [Inlined Source Files]

### .env.txt

```text
# Required: Register at developer.whoop.com
WHOOP_CLIENT_ID=
WHOOP_CLIENT_SECRET=
WHOOP_REDIRECT_URI=
```

### _meta.json

```json
{
  "owner": "koala73",
  "slug": "whoopskill",
  "displayName": "Whoop Skill",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1769322407939,
    "commit": "https://github.com/clawdbot/skills/commit/2930cba3ae0574441eeb06bd5f84d413267f17e3"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1767622969745,
      "commit": "https://github.com/clawdbot/skills/commit/6e1650036bd5d369540c8bc6a8ee7051d5e6315a"
    }
  ]
}
```

### package.json

```json
{
  "name": "whoopskill",
  "version": "1.1.0",
  "description": "CLI for fetching WHOOP health data",
  "type": "module",
  "bin": {
    "whoopskill": "./dist/index.js"
  },
  "main": "./dist/index.js",
  "scripts": {
    "dev": "tsx src/index.ts",
    "build": "tsc",
    "start": "node dist/index.js",
    "prepare": "npm run build"
  },
  "engines": {
    "node": ">=22.0.0"
  },
  "keywords": [
    "whoop",
    "health",
    "fitness",
    "cli",
    "api",
    "hrv",
    "recovery",
    "sleep",
    "strain",
    "insights",
    "trends"
  ],
  "author": "",
  "license": "MIT",
  "dependencies": {
    "commander": "^12.1.0",
    "dotenv": "^16.4.0",
    "open": "^10.1.0"
  },
  "devDependencies": {
    "@types/node": "^22.10.0",
    "tsx": "^4.19.0",
    "typescript": "^5.7.0"
  }
}
```

### src/api/client.ts

```typescript
import { getValidTokens } from '../auth/tokens.js';
import { BASE_URL, ENDPOINTS } from './endpoints.js';
import { WhoopError, ExitCode } from '../utils/errors.js';
import type {
  WhoopProfile,
  WhoopBody,
  WhoopSleep,
  WhoopRecovery,
  WhoopWorkout,
  WhoopCycle,
  ApiResponse,
  QueryParams,
  CombinedOutput,
  DataType,
} from '../types/whoop.js';
import { getDateRange, nowISO } from '../utils/date.js';

async function request<T>(endpoint: string, params?: QueryParams): Promise<T> {
  const tokens = await getValidTokens();

  const url = new URL(BASE_URL + endpoint);
  if (params?.start) url.searchParams.set('start', params.start);
  if (params?.end) url.searchParams.set('end', params.end);
  if (params?.limit) url.searchParams.set('limit', String(params.limit));
  if (params?.nextToken) url.searchParams.set('nextToken', params.nextToken);

  const response = await fetch(url.toString(), {
    headers: {
      Authorization: `Bearer ${tokens.access_token}`,
      'Content-Type': 'application/json',
    },
  });

  if (!response.ok) {
    if (response.status === 401) {
      throw new WhoopError('Authentication failed', ExitCode.AUTH_ERROR, 401);
    }
    if (response.status === 429) {
      throw new WhoopError('Rate limit exceeded', ExitCode.RATE_LIMIT, 429);
    }
    throw new WhoopError(`API request failed`, ExitCode.GENERAL_ERROR, response.status);
  }

  return response.json() as Promise<T>;
}

async function fetchAll<T>(
  endpoint: string,
  params: QueryParams,
  fetchAllPages: boolean
): Promise<T[]> {
  const results: T[] = [];
  let nextToken: string | undefined;

  do {
    const response = await request<ApiResponse<T>>(endpoint, { ...params, nextToken });
    results.push(...response.records);
    nextToken = fetchAllPages ? response.next_token : undefined;
  } while (nextToken);

  return results;
}

export async function getProfile(): Promise<WhoopProfile> {
  return request<WhoopProfile>(ENDPOINTS.profile);
}

export async function getBody(): Promise<WhoopBody> {
  return request<WhoopBody>(ENDPOINTS.body);
}

export async function getSleep(params: QueryParams = {}, all = false): Promise<WhoopSleep[]> {
  return fetchAll<WhoopSleep>(ENDPOINTS.sleep, { limit: 25, ...params }, all);
}

export async function getRecovery(params: QueryParams = {}, all = false): Promise<WhoopRecovery[]> {
  return fetchAll<WhoopRecovery>(ENDPOINTS.recovery, { limit: 25, ...params }, all);
}

export async function getWorkout(params: QueryParams = {}, all = false): Promise<WhoopWorkout[]> {
  return fetchAll<WhoopWorkout>(ENDPOINTS.workout, { limit: 25, ...params }, all);
}

export async function getCycle(params: QueryParams = {}, all = false): Promise<WhoopCycle[]> {
  return fetchAll<WhoopCycle>(ENDPOINTS.cycle, { limit: 25, ...params }, all);
}

export async function fetchData(
  types: DataType[],
  date: string,
  options: { limit?: number; all?: boolean } = {}
): Promise<CombinedOutput> {
  const { start, end } = getDateRange(date);
  const params: QueryParams = { start, end, limit: options.limit };

  const output: CombinedOutput = {
    date,
    fetched_at: nowISO(),
  };

  const fetchers: Record<DataType, () => Promise<void>> = {
    profile: async () => {
      output.profile = await getProfile();
    },
    body: async () => {
      output.body = await getBody();
    },
    sleep: async () => {
      output.sleep = await getSleep(params, options.all);
    },
    recovery: async () => {
      output.recovery = await getRecovery(params, options.all);
    },
    workout: async () => {
      output.workout = await getWorkout(params, options.all);
    },
    cycle: async () => {
      output.cycle = await getCycle(params, options.all);
    },
  };

  await Promise.all(types.map((type) => fetchers[type]()));

  return output;
}

export async function fetchAllTypes(
  date: string,
  options: { limit?: number; all?: boolean } = {}
): Promise<CombinedOutput> {
  return fetchData(['profile', 'body', 'sleep', 'recovery', 'workout', 'cycle'], date, options);
}
```

### src/api/endpoints.ts

```typescript
export const BASE_URL = 'https://api.prod.whoop.com/developer/v2';

export const ENDPOINTS = {
  profile: '/user/profile/basic',
  body: '/user/measurement/body',
  workout: '/activity/workout',
  sleep: '/activity/sleep',
  recovery: '/recovery',
  cycle: '/cycle',
} as const;
```

### src/auth/oauth.ts

```typescript
import { randomBytes } from 'node:crypto';
import { createInterface } from 'node:readline';
import open from 'open';
import { saveTokens, clearTokens, getTokenStatus, getValidTokens, isTokenExpired, loadTokens } from './tokens.js';
import { WhoopError, ExitCode } from '../utils/errors.js';
import type { OAuthTokenResponse } from '../types/whoop.js';

const WHOOP_AUTH_URL = 'https://api.prod.whoop.com/oauth/oauth2/auth';
const WHOOP_TOKEN_URL = 'https://api.prod.whoop.com/oauth/oauth2/token';
const SCOPES = 'read:profile read:body_measurement read:workout read:recovery read:sleep read:cycles offline';

function getCredentials(): { clientId: string; clientSecret: string; redirectUri: string } {
  const clientId = process.env.WHOOP_CLIENT_ID;
  const clientSecret = process.env.WHOOP_CLIENT_SECRET;
  const redirectUri = process.env.WHOOP_REDIRECT_URI;

  if (!clientId || !clientSecret || !redirectUri) {
    throw new WhoopError(
      'Missing WHOOP_CLIENT_ID, WHOOP_CLIENT_SECRET, or WHOOP_REDIRECT_URI in environment',
      ExitCode.AUTH_ERROR
    );
  }

  return { clientId, clientSecret, redirectUri };
}

function prompt(question: string): Promise<string> {
  const rl = createInterface({ input: process.stdin, output: process.stdout });
  return new Promise((resolve) => {
    rl.question(question, (answer) => {
      rl.close();
      resolve(answer.trim());
    });
  });
}

export async function login(): Promise<void> {
  const { clientId, clientSecret, redirectUri } = getCredentials();
  const state = randomBytes(16).toString('hex');

  const authUrl = new URL(WHOOP_AUTH_URL);
  authUrl.searchParams.set('client_id', clientId);
  authUrl.searchParams.set('redirect_uri', redirectUri);
  authUrl.searchParams.set('response_type', 'code');
  authUrl.searchParams.set('scope', SCOPES);
  authUrl.searchParams.set('state', state);

  console.log('Opening browser for authorization...');
  console.log('\nIf browser does not open, visit this URL:\n');
  console.log(authUrl.toString());
  console.log('');

  await open(authUrl.toString()).catch(() => {});

  const callbackUrl = await prompt('Paste the callback URL here: ');

  const url = new URL(callbackUrl);
  const code = url.searchParams.get('code');
  const returnedState = url.searchParams.get('state');

  if (!code) {
    throw new WhoopError('No authorization code in callback URL', ExitCode.AUTH_ERROR);
  }

  if (returnedState !== state) {
    throw new WhoopError('OAuth state mismatch', ExitCode.AUTH_ERROR);
  }

  const tokenResponse = await fetch(WHOOP_TOKEN_URL, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/x-www-form-urlencoded',
    },
    body: new URLSearchParams({
      grant_type: 'authorization_code',
      code,
      redirect_uri: redirectUri,
      client_id: clientId,
      client_secret: clientSecret,
    }),
  });

  if (!tokenResponse.ok) {
    const text = await tokenResponse.text();
    throw new WhoopError(`Token exchange failed: ${text}`, ExitCode.AUTH_ERROR, tokenResponse.status);
  }

  const tokens = (await tokenResponse.json()) as OAuthTokenResponse;
  saveTokens(tokens);
  console.log('Authentication successful');
}

export function logout(): void {
  clearTokens();
  console.log('Logged out');
}

export function status(): void {
  const tokenStatus = getTokenStatus();
  const tokens = loadTokens();
  
  if (!tokenStatus.authenticated) {
    console.log(JSON.stringify({ authenticated: false, message: 'Not logged in. Run: whoopskill auth login' }, null, 2));
    return;
  }

  const now = Math.floor(Date.now() / 1000);
  const expiresIn = tokenStatus.expires_at! - now;
  const needsRefresh = isTokenExpired(tokens!);
  
  console.log(JSON.stringify({
    authenticated: true,
    expires_at: tokenStatus.expires_at,
    expires_in_seconds: expiresIn,
    expires_in_human: expiresIn > 0 ? `${Math.floor(expiresIn / 60)} minutes` : 'EXPIRED',
    needs_refresh: needsRefresh,
  }, null, 2));
}

/**
 * Proactively refresh the access token.
 * Use this in cron jobs to keep tokens fresh.
 */
export async function refresh(): Promise<void> {
  const tokens = loadTokens();
  
  if (!tokens) {
    throw new WhoopError('Not authenticated. Run: whoopskill auth login', ExitCode.AUTH_ERROR);
  }

  try {
    const newTokens = await getValidTokens();
    
    const now = Math.floor(Date.now() / 1000);
    const expiresIn = newTokens.expires_at - now;
    
    console.log(JSON.stringify({
      success: true,
      message: 'Token refreshed successfully',
      expires_at: newTokens.expires_at,
      expires_in_seconds: expiresIn,
      expires_in_human: `${Math.floor(expiresIn / 60)} minutes`,
    }, null, 2));
  } catch (error) {
    if (error instanceof WhoopError && error.message.includes('refresh')) {
      throw new WhoopError(
        'Refresh token expired. Please re-authenticate with: whoopskill auth login',
        ExitCode.AUTH_ERROR
      );
    }
    throw error;
  }
}
```

### src/auth/server.ts

```typescript
import { createServer, type Server } from 'node:http';
import { URL } from 'node:url';

export interface CallbackResult {
  code: string;
  state: string;
}

export async function findAvailablePort(startPort: number = 3000): Promise<number> {
  return new Promise((resolve) => {
    const server = createServer();
    server.listen(startPort, () => {
      server.close(() => resolve(startPort));
    });
    server.on('error', () => {
      resolve(findAvailablePort(startPort + 1));
    });
  });
}

export function startCallbackServer(port: number): Promise<CallbackResult> {
  return new Promise((resolve, reject) => {
    let server: Server;

    const timeout = setTimeout(() => {
      server?.close();
      reject(new Error('OAuth callback timeout'));
    }, 120000);

    server = createServer((req, res) => {
      const url = new URL(req.url || '/', `http://localhost:${port}`);

      if (url.pathname === '/callback') {
        const code = url.searchParams.get('code');
        const state = url.searchParams.get('state');
        const error = url.searchParams.get('error');

        if (error) {
          res.writeHead(400, { 'Content-Type': 'text/html' });
          res.end('<h1>Authorization Failed</h1><p>You can close this window.</p>');
          clearTimeout(timeout);
          server.close();
          reject(new Error(`OAuth error: ${error}`));
          return;
        }

        if (code && state) {
          res.writeHead(200, { 'Content-Type': 'text/html' });
          res.end('<h1>Authorization Successful</h1><p>You can close this window.</p>');
          clearTimeout(timeout);
          server.close();
          resolve({ code, state });
          return;
        }

        res.writeHead(400, { 'Content-Type': 'text/html' });
        res.end('<h1>Missing Parameters</h1>');
        return;
      }

      res.writeHead(404);
      res.end('Not Found');
    });

    server.listen(port);
  });
}
```

### src/auth/tokens.ts

```typescript
import { readFileSync, writeFileSync, mkdirSync, existsSync, chmodSync } from 'node:fs';
import { homedir } from 'node:os';
import { join } from 'node:path';
import type { TokenData, OAuthTokenResponse } from '../types/whoop.js';
import { WhoopError, ExitCode } from '../utils/errors.js';

const CONFIG_DIR = join(homedir(), '.whoop-cli');
const TOKEN_FILE = join(CONFIG_DIR, 'tokens.json');

// Refresh tokens 15 minutes before expiry to avoid race conditions
const REFRESH_BUFFER_SECONDS = 900;

function ensureConfigDir(): void {
  if (!existsSync(CONFIG_DIR)) {
    mkdirSync(CONFIG_DIR, { recursive: true, mode: 0o700 });
  }
}

export function saveTokens(response: OAuthTokenResponse): void {
  ensureConfigDir();

  const data: TokenData = {
    access_token: response.access_token,
    refresh_token: response.refresh_token,
    expires_at: Math.floor(Date.now() / 1000) + response.expires_in,
    token_type: response.token_type,
    scope: response.scope,
  };

  writeFileSync(TOKEN_FILE, JSON.stringify(data, null, 2));
  chmodSync(TOKEN_FILE, 0o600);
}

export function loadTokens(): TokenData | null {
  if (!existsSync(TOKEN_FILE)) {
    return null;
  }

  try {
    const content = readFileSync(TOKEN_FILE, 'utf-8');
    return JSON.parse(content) as TokenData;
  } catch {
    return null;
  }
}

export function clearTokens(): void {
  if (existsSync(TOKEN_FILE)) {
    writeFileSync(TOKEN_FILE, '');
  }
}

export function isTokenExpired(tokens: TokenData): boolean {
  const now = Math.floor(Date.now() / 1000);
  return now >= tokens.expires_at - REFRESH_BUFFER_SECONDS;
}

export async function refreshAccessToken(tokens: TokenData): Promise<TokenData> {
  const clientId = process.env.WHOOP_CLIENT_ID;
  const clientSecret = process.env.WHOOP_CLIENT_SECRET;

  if (!clientId || !clientSecret) {
    throw new WhoopError('Missing WHOOP_CLIENT_ID or WHOOP_CLIENT_SECRET', ExitCode.AUTH_ERROR);
  }

  const response = await fetch('https://api.prod.whoop.com/oauth/oauth2/token', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/x-www-form-urlencoded',
    },
    body: new URLSearchParams({
      grant_type: 'refresh_token',
      refresh_token: tokens.refresh_token,
      client_id: clientId,
      client_secret: clientSecret,
      scope: 'offline',
    }),
  });

  if (!response.ok) {
    const errorBody = await response.text();
    let errorMsg = `Token refresh failed (${response.status})`;
    try {
      const errorJson = JSON.parse(errorBody);
      errorMsg = errorJson.error_description || errorJson.error || errorMsg;
    } catch {
      // Use default error message
    }
    throw new WhoopError(errorMsg, ExitCode.AUTH_ERROR, response.status);
  }

  const data = (await response.json()) as OAuthTokenResponse;
  saveTokens(data);
  return loadTokens()!;
}

export async function getValidTokens(): Promise<TokenData> {
  let tokens = loadTokens();

  if (!tokens) {
    throw new WhoopError('Not authenticated. Run: whoopskill auth login', ExitCode.AUTH_ERROR);
  }

  if (isTokenExpired(tokens)) {
    tokens = await refreshAccessToken(tokens);
  }

  return tokens;
}

export function getTokenStatus(): { authenticated: boolean; expires_at?: number } {
  const tokens = loadTokens();
  if (!tokens) {
    return { authenticated: false };
  }
  return {
    authenticated: true,
    expires_at: tokens.expires_at,
  };
}
```

### src/cli.ts

```typescript
import { Command } from 'commander';
import { login, logout, status as authStatus, refresh as authRefresh } from './auth/oauth.js';
import { fetchData, fetchAllTypes } from './api/client.js';
import { getWhoopDay, validateISODate, getDaysAgo } from './utils/date.js';
import { handleError, WhoopError, ExitCode } from './utils/errors.js';
import { formatPretty, formatSummary, formatSummaryColor } from './utils/format.js';
import { analyzeTrends, generateInsights, formatTrends, formatInsights } from './utils/analysis.js';
import type { DataType, WhoopData } from './types/whoop.js';

export const program = new Command();

function output(data: WhoopData, pretty: boolean): void {
  console.log(pretty ? formatPretty(data) : JSON.stringify(data, null, 2));
}

program
  .name('whoopskill')
  .description('CLI for fetching WHOOP health data')
  .version('1.1.0');

program
  .command('auth')
  .description('Manage authentication')
  .argument('<action>', 'login, logout, status, or refresh')
  .action(async (action: string) => {
    try {
      switch (action) {
        case 'login':
          await login();
          break;
        case 'logout':
          logout();
          break;
        case 'status':
          authStatus();
          break;
        case 'refresh':
          await authRefresh();
          break;
        default:
          throw new WhoopError(`Unknown auth action: ${action}. Use: login, logout, status, or refresh`, ExitCode.GENERAL_ERROR);
      }
    } catch (error) {
      handleError(error);
    }
  });

function addDataCommand(name: string, description: string, dataType: DataType): void {
  program
    .command(name)
    .description(description)
    .option('-d, --date <date>', 'Date in ISO format (YYYY-MM-DD)')
    .option('-s, --start <date>', 'Start date for range query')
    .option('-e, --end <date>', 'End date for range query')
    .option('-l, --limit <number>', 'Max results per page', '25')
    .option('-a, --all', 'Fetch all pages')
    .option('-p, --pretty', 'Human-readable output')
    .action(async (options) => {
      try {
        const date = options.date || getWhoopDay();
        if (options.date && !validateISODate(options.date)) {
          throw new WhoopError('Invalid date format. Use YYYY-MM-DD', ExitCode.GENERAL_ERROR);
        }

        const result = await fetchData([dataType], date, {
          limit: parseInt(options.limit, 10),
          all: options.all,
        });

        output(result, options.pretty);
      } catch (error) {
        handleError(error);
      }
    });
}

addDataCommand('sleep', 'Get sleep data', 'sleep');
addDataCommand('recovery', 'Get recovery data', 'recovery');
addDataCommand('workout', 'Get workout data', 'workout');
addDataCommand('cycle', 'Get cycle data', 'cycle');
addDataCommand('profile', 'Get profile data', 'profile');
addDataCommand('body', 'Get body measurements', 'body');

program
  .command('summary')
  .description('One-liner health snapshot')
  .option('-d, --date <date>', 'Date in ISO format (YYYY-MM-DD)')
  .option('-c, --color', 'Color-coded output with status indicators')
  .action(async (options) => {
    try {
      const date = options.date || getWhoopDay();
      if (options.date && !validateISODate(options.date)) {
        throw new WhoopError('Invalid date format. Use YYYY-MM-DD', ExitCode.GENERAL_ERROR);
      }

      const result = await fetchData(['recovery', 'sleep', 'cycle', 'workout'], date, { limit: 25 });
      console.log(options.color ? formatSummaryColor(result) : formatSummary(result));
    } catch (error) {
      handleError(error);
    }
  });

program
  .command('trends')
  .description('Show trends over time (7/14/30 days)')
  .option('-n, --days <number>', 'Number of days to analyze', '7')
  .option('--json', 'Output raw JSON instead of formatted text')
  .action(async (options) => {
    try {
      const days = parseInt(options.days, 10);
      if (![7, 14, 30].includes(days)) {
        throw new WhoopError('Days must be 7, 14, or 30', ExitCode.GENERAL_ERROR);
      }

      const endDate = getWhoopDay();
      const startDate = getDaysAgo(days);
      const params = { start: startDate + 'T00:00:00.000Z', end: endDate + 'T23:59:59.999Z', limit: days + 5 };

      const [recovery, sleep, cycle] = await Promise.all([
        import('./api/client.js').then(m => m.getRecovery(params, true)),
        import('./api/client.js').then(m => m.getSleep(params, true)),
        import('./api/client.js').then(m => m.getCycle(params, true)),
      ]);

      const trends = analyzeTrends(recovery, sleep, cycle, days);
      console.log(formatTrends(trends, !options.json));
    } catch (error) {
      handleError(error);
    }
  });

program
  .command('insights')
  .description('AI-style health insights and recommendations')
  .option('-d, --date <date>', 'Date in ISO format (YYYY-MM-DD)')
  .option('--json', 'Output raw JSON instead of formatted text')
  .action(async (options) => {
    try {
      const date = options.date || getWhoopDay();
      if (options.date && !validateISODate(options.date)) {
        throw new WhoopError('Invalid date format. Use YYYY-MM-DD', ExitCode.GENERAL_ERROR);
      }

      const startDate = getDaysAgo(7);
      const params = { start: startDate + 'T00:00:00.000Z', end: date + 'T23:59:59.999Z' };

      const [recovery, sleep, cycle, workout] = await Promise.all([
        import('./api/client.js').then(m => m.getRecovery(params, true)),
        import('./api/client.js').then(m => m.getSleep(params, true)),
        import('./api/client.js').then(m => m.getCycle(params, true)),
        import('./api/client.js').then(m => m.getWorkout({ start: date + 'T00:00:00.000Z', end: date + 'T23:59:59.999Z' }, true)),
      ]);

      const insights = generateInsights(recovery, sleep, cycle, workout);
      console.log(formatInsights(insights, !options.json));
    } catch (error) {
      handleError(error);
    }
  });

program
  .option('-d, --date <date>', 'Date in ISO format (YYYY-MM-DD)')
  .option('-l, --limit <number>', 'Max results per page', '25')
  .option('-a, --all', 'Fetch all pages')
  .option('-p, --pretty', 'Human-readable output')
  .option('--sleep', 'Include sleep data')
  .option('--recovery', 'Include recovery data')
  .option('--workout', 'Include workout data')
  .option('--cycle', 'Include cycle data')
  .option('--profile', 'Include profile data')
  .option('--body', 'Include body measurements')
  .action(async (options) => {
    try {
      const types: DataType[] = [];
      if (options.sleep) types.push('sleep');
      if (options.recovery) types.push('recovery');
      if (options.workout) types.push('workout');
      if (options.cycle) types.push('cycle');
      if (options.profile) types.push('profile');
      if (options.body) types.push('body');

      if (types.length === 0) {
        program.help();
        return;
      }

      const date = options.date || getWhoopDay();
      if (options.date && !validateISODate(options.date)) {
        throw new WhoopError('Invalid date format. Use YYYY-MM-DD', ExitCode.GENERAL_ERROR);
      }

      const result = await fetchData(types, date, {
        limit: parseInt(options.limit, 10),
        all: options.all,
      });

      output(result, options.pretty);
    } catch (error) {
      handleError(error);
    }
  });
```

### src/index.ts

```typescript
#!/usr/bin/env node

import { config } from 'dotenv';
import { program } from './cli.js';

config();

program.parse();
```

### src/types/whoop.ts

```typescript
export interface WhoopProfile {
  user_id: number;
  email: string;
  first_name: string;
  last_name: string;
}

export interface WhoopBody {
  height_meter: number;
  weight_kilogram: number;
  max_heart_rate: number;
}

export interface SleepStageSummary {
  total_in_bed_time_milli: number;
  total_awake_time_milli: number;
  total_no_data_time_milli: number;
  total_light_sleep_time_milli: number;
  total_slow_wave_sleep_time_milli: number;
  total_rem_sleep_time_milli: number;
  sleep_cycle_count: number;
  disturbance_count: number;
}

export interface SleepNeeded {
  baseline_milli: number;
  need_from_sleep_debt_milli: number;
  need_from_recent_strain_milli: number;
  need_from_recent_nap_milli: number;
}

export interface SleepScore {
  stage_summary: SleepStageSummary;
  sleep_needed: SleepNeeded;
  respiratory_rate: number;
  sleep_performance_percentage: number;
  sleep_consistency_percentage: number;
  sleep_efficiency_percentage: number;
}

export interface WhoopSleep {
  id: number;
  user_id: number;
  created_at: string;
  updated_at: string;
  start: string;
  end: string;
  timezone_offset: string;
  nap: boolean;
  score: SleepScore;
}

export interface RecoveryScore {
  user_calibrating: boolean;
  recovery_score: number;
  resting_heart_rate: number;
  hrv_rmssd_milli: number;
  spo2_percentage?: number;
  skin_temp_celsius?: number;
}

export interface WhoopRecovery {
  cycle_id: number;
  sleep_id: string;
  user_id: number;
  created_at: string;
  updated_at: string;
  score_state: string;
  score: RecoveryScore;
}

export interface WorkoutScore {
  strain: number;
  average_heart_rate: number;
  max_heart_rate: number;
  kilojoule: number;
  percent_recorded?: number;
  distance_meter?: number;
  altitude_gain_meter?: number;
  zone_durations?: {
    zone_zero_milli: number;
    zone_one_milli: number;
    zone_two_milli: number;
    zone_three_milli: number;
    zone_four_milli: number;
    zone_five_milli: number;
  };
}

export interface WhoopWorkout {
  id: string;
  user_id: number;
  created_at: string;
  updated_at: string;
  start: string;
  end: string;
  timezone_offset: string;
  sport_id: number;
  sport_name: string;
  score_state: string;
  score: WorkoutScore;
}

export interface CycleScore {
  strain: number;
  kilojoule: number;
  average_heart_rate: number;
  max_heart_rate: number;
}

export interface CycleRecovery {
  id: number;
  score: number;
  user_calibrating: boolean;
  recovery_score: number;
  resting_heart_rate: number;
  hrv_rmssd_milli: number;
  spo2_percentage: number;
  skin_temp_celsius: number;
}

export interface WhoopCycle {
  id: number;
  user_id: number;
  created_at: string;
  updated_at: string;
  start: string;
  end: string;
  timezone_offset: string;
  score: CycleScore;
  recovery: CycleRecovery;
}

export interface ApiResponse<T> {
  records: T[];
  next_token?: string;
}

export interface TokenData {
  access_token: string;
  refresh_token: string;
  expires_at: number;
  token_type: string;
  scope: string;
}

export interface OAuthTokenResponse {
  access_token: string;
  refresh_token: string;
  expires_in: number;
  token_type: string;
  scope: string;
}

export type DataType = 'profile' | 'body' | 'sleep' | 'recovery' | 'workout' | 'cycle';

export interface DateRange {
  start?: string;
  end?: string;
}

export interface QueryParams extends DateRange {
  limit?: number;
  nextToken?: string;
}

export interface CombinedOutput {
  profile?: WhoopProfile;
  body?: WhoopBody;
  sleep?: WhoopSleep[];
  recovery?: WhoopRecovery[];
  workout?: WhoopWorkout[];
  cycle?: WhoopCycle[];
  date: string;
  fetched_at: string;
}

export type WhoopData = CombinedOutput;
```

### src/utils/analysis.ts

```typescript
import type { WhoopRecovery, WhoopSleep, WhoopCycle, WhoopWorkout } from '../types/whoop.js';

export interface TrendStats {
  avg: number;
  min: number;
  max: number;
  current: number;
  trend: 'up' | 'down' | 'stable';
  values: number[];
}

export interface TrendData {
  period: number;
  recovery: TrendStats | null;
  hrv: TrendStats | null;
  rhr: TrendStats | null;
  sleepPerformance: TrendStats | null;
  sleepHours: TrendStats | null;
  strain: TrendStats | null;
}

export interface Insight {
  category: 'recovery' | 'sleep' | 'strain' | 'hrv';
  level: 'good' | 'warning' | 'critical';
  title: string;
  message: string;
  action?: string;
}

function calcStats(values: number[]): TrendStats | null {
  if (values.length === 0) return null;
  const current = values[0];
  const avg = values.reduce((a, b) => a + b, 0) / values.length;
  const recentAvg = values.slice(0, Math.min(3, values.length)).reduce((a, b) => a + b, 0) / Math.min(3, values.length);
  const olderAvg = values.length > 3
    ? values.slice(3).reduce((a, b) => a + b, 0) / values.slice(3).length
    : recentAvg;

  const diff = recentAvg - olderAvg;
  const threshold = avg * 0.05;

  return {
    avg: Math.round(avg * 10) / 10,
    min: Math.min(...values),
    max: Math.max(...values),
    current,
    trend: diff > threshold ? 'up' : diff < -threshold ? 'down' : 'stable',
    values,
  };
}

export function analyzeTrends(
  recovery: WhoopRecovery[],
  sleep: WhoopSleep[],
  cycle: WhoopCycle[],
  period: number
): TrendData {
  const sortedRecovery = [...recovery].sort((a, b) =>
    new Date(b.created_at || 0).getTime() - new Date(a.created_at || 0).getTime()
  );
  const sortedSleep = [...sleep].sort((a, b) =>
    new Date(b.created_at || 0).getTime() - new Date(a.created_at || 0).getTime()
  );
  const sortedCycle = [...cycle].sort((a, b) =>
    new Date(b.created_at || 0).getTime() - new Date(a.created_at || 0).getTime()
  );

  const recoveryScores = sortedRecovery
    .filter(r => r.score?.recovery_score != null)
    .map(r => r.score.recovery_score);

  const hrvValues = sortedRecovery
    .filter(r => r.score?.hrv_rmssd_milli != null)
    .map(r => r.score.hrv_rmssd_milli);

  const rhrValues = sortedRecovery
    .filter(r => r.score?.resting_heart_rate != null)
    .map(r => r.score.resting_heart_rate);

  const sleepPerf = sortedSleep
    .filter(s => s.score?.sleep_performance_percentage != null && !s.nap)
    .map(s => s.score.sleep_performance_percentage);

  const sleepHours = sortedSleep
    .filter(s => s.score?.stage_summary?.total_in_bed_time_milli != null && !s.nap)
    .map(s => s.score.stage_summary.total_in_bed_time_milli / 3600000);

  const strainValues = sortedCycle
    .filter(c => c.score?.strain != null)
    .map(c => c.score.strain);

  return {
    period,
    recovery: calcStats(recoveryScores),
    hrv: calcStats(hrvValues),
    rhr: calcStats(rhrValues),
    sleepPerformance: calcStats(sleepPerf),
    sleepHours: calcStats(sleepHours),
    strain: calcStats(strainValues),
  };
}

export function generateInsights(
  recovery: WhoopRecovery[],
  sleep: WhoopSleep[],
  cycle: WhoopCycle[],
  workout: WhoopWorkout[]
): Insight[] {
  const insights: Insight[] = [];

  const sortedRecovery = [...recovery].sort((a, b) =>
    new Date(b.created_at || 0).getTime() - new Date(a.created_at || 0).getTime()
  );
  const sortedSleep = [...sleep].sort((a, b) =>
    new Date(b.created_at || 0).getTime() - new Date(a.created_at || 0).getTime()
  );
  const sortedCycle = [...cycle].sort((a, b) =>
    new Date(b.created_at || 0).getTime() - new Date(a.created_at || 0).getTime()
  );

  const today = sortedRecovery[0]?.score;
  const todaySleep = sortedSleep.find(s => !s.nap)?.score;
  const todayCycle = sortedCycle[0]?.score;

  if (today) {
    if (today.recovery_score >= 67) {
      insights.push({
        category: 'recovery',
        level: 'good',
        title: 'Green Recovery',
        message: `Recovery at ${today.recovery_score}% — body is primed for high strain.`,
        action: 'Great day for intense training or competition.',
      });
    } else if (today.recovery_score >= 34) {
      insights.push({
        category: 'recovery',
        level: 'warning',
        title: 'Yellow Recovery',
        message: `Recovery at ${today.recovery_score}% — moderate readiness.`,
        action: 'Consider moderate activity. Avoid max efforts.',
      });
    } else {
      insights.push({
        category: 'recovery',
        level: 'critical',
        title: 'Red Recovery',
        message: `Recovery at ${today.recovery_score}% — body needs rest.`,
        action: 'Prioritize rest, hydration, and sleep tonight.',
      });
    }

    const hrvRecords = sortedRecovery.slice(0, 7).filter(r => r.score?.hrv_rmssd_milli);
    const avgHrv = hrvRecords.length > 0
      ? hrvRecords.reduce((a, r) => a + r.score.hrv_rmssd_milli, 0) / hrvRecords.length
      : 0;

    if (avgHrv > 0 && today.hrv_rmssd_milli < avgHrv * 0.8) {
      insights.push({
        category: 'hrv',
        level: 'warning',
        title: 'HRV Below Baseline',
        message: `Today's HRV (${today.hrv_rmssd_milli.toFixed(0)}ms) is ${((1 - today.hrv_rmssd_milli / avgHrv) * 100).toFixed(0)}% below your 7-day average.`,
        action: 'Possible stress, poor sleep, or overtraining. Monitor closely.',
      });
    } else if (avgHrv > 0 && today.hrv_rmssd_milli > avgHrv * 1.1) {
      insights.push({
        category: 'hrv',
        level: 'good',
        title: 'HRV Above Baseline',
        message: `Today's HRV (${today.hrv_rmssd_milli.toFixed(0)}ms) is ${((today.hrv_rmssd_milli / avgHrv - 1) * 100).toFixed(0)}% above your 7-day average.`,
        action: 'Excellent recovery. Good day for peak performance.',
      });
    }
  }

  if (todaySleep) {
    const sleepDebt = todaySleep.sleep_needed.need_from_sleep_debt_milli / 3600000;
    if (sleepDebt > 2) {
      insights.push({
        category: 'sleep',
        level: 'critical',
        title: 'Significant Sleep Debt',
        message: `You have ${sleepDebt.toFixed(1)} hours of accumulated sleep debt.`,
        action: 'Try to get to bed 30-60 min earlier for the next few days.',
      });
    } else if (sleepDebt > 1) {
      insights.push({
        category: 'sleep',
        level: 'warning',
        title: 'Mild Sleep Debt',
        message: `You have ${sleepDebt.toFixed(1)} hours of sleep debt.`,
        action: 'Consider an earlier bedtime tonight.',
      });
    }

    if (todaySleep.sleep_efficiency_percentage < 85) {
      insights.push({
        category: 'sleep',
        level: 'warning',
        title: 'Low Sleep Efficiency',
        message: `Sleep efficiency at ${todaySleep.sleep_efficiency_percentage.toFixed(0)}% (target: 85%+).`,
        action: 'Limit screen time before bed. Keep room cool and dark.',
      });
    }

    const actualSleepTime = todaySleep.stage_summary.total_in_bed_time_milli - todaySleep.stage_summary.total_awake_time_milli;
    const remPct = actualSleepTime > 0
      ? (todaySleep.stage_summary.total_rem_sleep_time_milli / actualSleepTime) * 100
      : 0;
    if (remPct > 0 && remPct < 15) {
      insights.push({
        category: 'sleep',
        level: 'warning',
        title: 'Low REM Sleep',
        message: `REM was only ${remPct.toFixed(0)}% of sleep (target: 20-25%).`,
        action: 'Avoid alcohol and late meals. Maintain consistent wake time.',
      });
    }
  }

  if (todayCycle && today) {
    const optimalStrain = today.recovery_score >= 67 ? 14
      : today.recovery_score >= 34 ? 10
      : 6;

    const remaining = optimalStrain - todayCycle.strain;
    if (remaining > 2) {
      insights.push({
        category: 'strain',
        level: 'good',
        title: 'Strain Capacity Available',
        message: `Current strain: ${todayCycle.strain.toFixed(1)}. Optimal target: ~${optimalStrain}.`,
        action: `Room for ${remaining.toFixed(1)} more strain today.`,
      });
    } else if (todayCycle.strain > optimalStrain + 2) {
      insights.push({
        category: 'strain',
        level: 'warning',
        title: 'Strain Exceeds Optimal',
        message: `Strain (${todayCycle.strain.toFixed(1)}) is above optimal (${optimalStrain}) for your recovery.`,
        action: 'Wind down. Focus on recovery for the rest of the day.',
      });
    }
  }

  if (workout.length === 0 && today?.recovery_score >= 67) {
    insights.push({
      category: 'strain',
      level: 'good',
      title: 'No Workout Yet',
      message: 'High recovery day with no recorded workout.',
      action: 'Great opportunity for an intense session.',
    });
  }

  return insights;
}

export function formatTrends(data: TrendData, pretty: boolean): string {
  if (!pretty) return JSON.stringify(data, null, 2);

  const arrow = (t: 'up' | 'down' | 'stable') => t === 'up' ? '↑' : t === 'down' ? '↓' : '→';
  const lines: string[] = [`📊 ${data.period}-Day Trends`, ''];

  if (data.recovery) {
    lines.push(`💚 Recovery: ${data.recovery.avg}% avg (${data.recovery.min}-${data.recovery.max}) ${arrow(data.recovery.trend)}`);
  }
  if (data.hrv) {
    lines.push(`💓 HRV: ${data.hrv.avg}ms avg (${data.hrv.min.toFixed(0)}-${data.hrv.max.toFixed(0)}) ${arrow(data.hrv.trend)}`);
  }
  if (data.rhr) {
    lines.push(`❤️ RHR: ${data.rhr.avg}bpm avg (${data.rhr.min}-${data.rhr.max}) ${arrow(data.rhr.trend)}`);
  }
  if (data.sleepPerformance) {
    lines.push(`😴 Sleep: ${data.sleepPerformance.avg}% avg (${data.sleepPerformance.min}-${data.sleepPerformance.max}) ${arrow(data.sleepPerformance.trend)}`);
  }
  if (data.sleepHours) {
    lines.push(`🛏️ Hours: ${data.sleepHours.avg.toFixed(1)}h avg (${data.sleepHours.min.toFixed(1)}-${data.sleepHours.max.toFixed(1)}) ${arrow(data.sleepHours.trend)}`);
  }
  if (data.strain) {
    lines.push(`🔥 Strain: ${data.strain.avg.toFixed(1)} avg (${data.strain.min.toFixed(1)}-${data.strain.max.toFixed(1)}) ${arrow(data.strain.trend)}`);
  }

  return lines.join('\n');
}

export function formatInsights(insights: Insight[], pretty: boolean): string {
  if (!pretty) return JSON.stringify(insights, null, 2);

  if (insights.length === 0) return '✅ No actionable insights — all metrics look healthy!';

  const icon = (level: 'good' | 'warning' | 'critical') =>
    level === 'good' ? '✅' : level === 'warning' ? '⚠️' : '🔴';

  const lines: string[] = ['💡 Insights & Recommendations', ''];

  for (const i of insights) {
    lines.push(`${icon(i.level)} ${i.title}`);
    lines.push(`   ${i.message}`);
    if (i.action) lines.push(`   → ${i.action}`);
    lines.push('');
  }

  return lines.join('\n').trim();
}
```

### src/utils/date.ts

```typescript
const WHOOP_DAY_START_HOUR = 4;

export function getWhoopDay(date?: string): string {
  const d = date ? new Date(date) : new Date();

  if (d.getHours() < WHOOP_DAY_START_HOUR) {
    d.setDate(d.getDate() - 1);
  }

  return formatDate(d);
}

export function formatDate(date: Date): string {
  return date.toISOString().split('T')[0];
}

export function getDateRange(date: string): { start: string; end: string } {
  const d = new Date(date);
  const start = new Date(d);
  start.setHours(WHOOP_DAY_START_HOUR, 0, 0, 0);

  const end = new Date(start);
  end.setDate(end.getDate() + 1);

  return {
    start: start.toISOString(),
    end: end.toISOString(),
  };
}

export function validateISODate(date: string): boolean {
  const regex = /^\d{4}-\d{2}-\d{2}$/;
  if (!regex.test(date)) return false;

  const d = new Date(date);
  return !isNaN(d.getTime());
}

export function nowISO(): string {
  return new Date().toISOString();
}

export function getDaysAgo(days: number): string {
  const d = new Date();
  d.setDate(d.getDate() - days);
  return formatDate(d);
}
```

### src/utils/errors.ts

```typescript
export enum ExitCode {
  SUCCESS = 0,
  GENERAL_ERROR = 1,
  AUTH_ERROR = 2,
  RATE_LIMIT = 3,
  NETWORK_ERROR = 4,
}

export class WhoopError extends Error {
  constructor(
    message: string,
    public code: ExitCode,
    public statusCode?: number
  ) {
    super(message);
    this.name = 'WhoopError';
  }
}

export function handleError(error: unknown): never {
  if (error instanceof WhoopError) {
    const status = error.statusCode ? ` (${error.statusCode})` : '';
    console.error(`Error: ${error.message}${status}`);
    process.exit(error.code);
  }

  if (error instanceof Error) {
    if (error.message.includes('fetch failed') || error.message.includes('ECONNREFUSED')) {
      console.error('Error: Network connection failed');
      process.exit(ExitCode.NETWORK_ERROR);
    }
    console.error(`Error: ${error.message}`);
    process.exit(ExitCode.GENERAL_ERROR);
  }

  console.error('Error: Unknown error occurred');
  process.exit(ExitCode.GENERAL_ERROR);
}
```

### src/utils/format.ts

```typescript
import type { WhoopData } from '../types/whoop.js';

export function formatPretty(data: WhoopData): string {
  const lines: string[] = [];
  lines.push(`📅 ${data.date}`);
  lines.push('');

  if (data.profile) {
    lines.push(`👤 ${data.profile.first_name} ${data.profile.last_name}`);
  }

  if (data.body) {
    const b = data.body;
    lines.push(`📏 ${b.height_meter}m | ${b.weight_kilogram}kg | Max HR: ${b.max_heart_rate}`);
  }

  if (data.recovery?.length) {
    const r = data.recovery[0].score;
    lines.push(`💚 Recovery: ${r.recovery_score}% | HRV: ${r.hrv_rmssd_milli.toFixed(1)}ms | RHR: ${r.resting_heart_rate}bpm`);
    if (r.spo2_percentage) lines.push(`   SpO2: ${r.spo2_percentage}% | Skin temp: ${r.skin_temp_celsius?.toFixed(1)}°C`);
  }

  if (data.sleep?.length) {
    const s = data.sleep[0].score;
    const hours = (s.stage_summary.total_in_bed_time_milli / 3600000).toFixed(1);
    lines.push(`😴 Sleep: ${s.sleep_performance_percentage}% | ${hours}h | Efficiency: ${s.sleep_efficiency_percentage.toFixed(0)}%`);
    lines.push(`   REM: ${(s.stage_summary.total_rem_sleep_time_milli / 60000).toFixed(0)}min | Deep: ${(s.stage_summary.total_slow_wave_sleep_time_milli / 60000).toFixed(0)}min`);
  }

  if (data.workout?.length) {
    lines.push(`🏋️ Workouts:`);
    for (const w of data.workout) {
      const sc = w.score;
      lines.push(`   ${w.sport_name}: Strain ${sc.strain.toFixed(1)} | Avg HR: ${sc.average_heart_rate} | ${(sc.kilojoule / 4.184).toFixed(0)} cal`);
    }
  }

  if (data.cycle?.length) {
    const c = data.cycle[0].score;
    lines.push(`🔄 Day strain: ${c.strain.toFixed(1)} | ${(c.kilojoule / 4.184).toFixed(0)} cal | Avg HR: ${c.average_heart_rate}`);
  }

  return lines.join('\n');
}

export function formatSummary(data: WhoopData): string {
  const parts: string[] = [];

  if (data.recovery?.length) {
    const r = data.recovery[0].score;
    parts.push(`Recovery: ${r.recovery_score}%`);
    parts.push(`HRV: ${r.hrv_rmssd_milli.toFixed(0)}ms`);
    parts.push(`RHR: ${r.resting_heart_rate}`);
  }

  if (data.sleep?.length) {
    const s = data.sleep[0].score;
    parts.push(`Sleep: ${s.sleep_performance_percentage}%`);
  }

  if (data.cycle?.length) {
    parts.push(`Strain: ${data.cycle[0].score.strain.toFixed(1)}`);
  }

  if (data.workout?.length) {
    parts.push(`Workouts: ${data.workout.length}`);
  }

  return parts.length ? `${data.date} | ${parts.join(' | ')}` : `${data.date} | No data`;
}

function statusIcon(value: number, green: number, yellow: number, invert = false): string {
  if (invert) {
    return value <= green ? '🟢' : value <= yellow ? '🟡' : '🔴';
  }
  return value >= green ? '🟢' : value >= yellow ? '🟡' : '🔴';
}

export function formatSummaryColor(data: WhoopData): string {
  const lines: string[] = [`📅 ${data.date}`];

  if (data.recovery?.length) {
    const r = data.recovery[0].score;
    const icon = statusIcon(r.recovery_score, 67, 34);
    lines.push(`${icon} Recovery: ${r.recovery_score}% | HRV: ${r.hrv_rmssd_milli.toFixed(0)}ms | RHR: ${r.resting_heart_rate}bpm`);
  }

  if (data.sleep?.length) {
    const s = data.sleep[0].score;
    const icon = statusIcon(s.sleep_performance_percentage, 85, 70);
    const hours = (s.stage_summary.total_in_bed_time_milli / 3600000).toFixed(1);
    lines.push(`${icon} Sleep: ${s.sleep_performance_percentage}% | ${hours}h | Efficiency: ${s.sleep_efficiency_percentage.toFixed(0)}%`);
  }

  if (data.cycle?.length) {
    const c = data.cycle[0].score;
    const recoveryScore = data.recovery?.[0]?.score?.recovery_score ?? 50;
    const optimal = recoveryScore >= 67 ? 14 : recoveryScore >= 34 ? 10 : 6;
    const diff = Math.abs(c.strain - optimal);
    const icon = diff <= 2 ? '🟢' : diff <= 4 ? '🟡' : '🔴';
    lines.push(`${icon} Strain: ${c.strain.toFixed(1)} (optimal: ~${optimal}) | ${(c.kilojoule / 4.184).toFixed(0)} cal`);
  }

  if (data.workout?.length) {
    lines.push(`🏋️ Workouts: ${data.workout.length} | ${data.workout.map(w => w.sport_name).join(', ')}`);
  }

  return lines.join('\n');
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

