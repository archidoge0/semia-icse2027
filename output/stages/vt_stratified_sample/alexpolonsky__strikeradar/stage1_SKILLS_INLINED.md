---
name: strikeradar
version: 1.0.0
description: Monitor US-Iran strike probability using open-source indicators - news alerts, Iran internet connectivity, oil prices, flight traffic, military tanker detection, weather, Polymarket odds, and Pentagon activity. Use when user asks about "Iran strike probability", "strike radar", "Iran situation", "US attack Iran", "flights over Iran", "oil prices Iran", "Pentagon activity", "Polymarket Iran", "הסתברות תקיפה באיראן", "מצב איראן", "סטרייק ראדאר".
author: Alex Polonsky (https://github.com/alexpolonsky)
homepage: https://github.com/alexpolonsky/agent-skill-strikeradar
metadata: {"openclaw": {"emoji": "🚀", "os": ["darwin", "linux"], "requires": {"bins": ["node", "npx"]}}}
---

# StrikeRadar - US-Iran strike probability monitor

Real-time risk scores across 8 signal categories, aggregated into a composite strike probability.

Risk scores are algorithmic estimates from publicly available data, not intelligence assessments. Do not use for personal, financial, or safety decisions. Wraps [StrikeRadar](https://usstrikeradar.com/) by Yonatan Back.

## Quick Start

No dependencies needed. Run directly:
```bash
npx tsx {baseDir}/scripts/strikeradar.ts status
```

## Commands

| Command | Description |
|---------|-------------|
| `status` | All 8 signals with risk scores and total risk |
| `signal <name>` | Deep dive into one signal with raw data |
| `pulse` | Live viewer count and activity by country |

### Status
```bash
npx tsx {baseDir}/scripts/strikeradar.ts status
```
Returns: total_risk (0-100%), per-signal risk + detail, last_updated.

### Signal deep-dive
```bash
npx tsx {baseDir}/scripts/strikeradar.ts signal <name>
```
Valid signals: `news`, `connectivity`, `energy`, `flight`, `tanker`, `weather`, `polymarket`, `pentagon`

**What each signal tracks:**
- **news** - article alerts from BBC/Al Jazeera, alert_count, total_count
- **connectivity** - Iran internet status via Cloudflare Radar
- **energy** - Brent crude price, volatility, market status
- **flight** - aircraft count near Iran, key airline presence
- **tanker** - military refueling tanker detection, callsigns
- **weather** - conditions over Iran (visibility matters for strikes)
- **polymarket** - betting market odds for US strike
- **pentagon** - building activity level and patterns

### Pulse
```bash
npx tsx {baseDir}/scripts/strikeradar.ts pulse
```
Returns: watching_now, activity_level, surge multiplier, country breakdown.

## Agent Usage

All commands return JSON with `next_actions` when output is piped:
```bash
npx tsx {baseDir}/scripts/strikeradar.ts status | cat
```

## [Additional Markdown]

### README.md

# StrikeRadar - monitor US-Iran strike probability in real time

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-purple)

> **[Agent Skills](https://agentskills.io) format** - works with OpenClaw, Claude Code, Cursor, Codex, and other compatible clients

[StrikeRadar](https://usstrikeradar.com/) by [Yonatan Back](https://buymeacoffee.com/back.yonatan) tracks US-Iran tension across 8 data sources and aggregates them into a single risk score. This skill wraps that data so you can check it from the terminal or let your AI agent query it directly.

## Installation

```bash
npx skills add alexpolonsky/agent-skill-strikeradar
```

Or clone manually:

```bash
# OpenClaw
git clone https://github.com/alexpolonsky/agent-skill-strikeradar ~/.openclaw/skills/strikeradar

# Claude Code
git clone https://github.com/alexpolonsky/agent-skill-strikeradar ~/.claude/skills/strikeradar

# Cursor
git clone https://github.com/alexpolonsky/agent-skill-strikeradar ~/.cursor/skills/strikeradar
```

## Requirements

- Node.js 18+
- No dependencies

## Quick start

Ask your AI agent:
> "What's the current Iran strike risk?"

Or run it as a standalone CLI:
```bash
npx tsx scripts/strikeradar.ts status
```

For quick access, add an alias to your shell profile (adjust the path to where you cloned it):
```bash
alias strikeradar='npx tsx ~/path/to/strikeradar/scripts/strikeradar.ts'
```

Then just:
```bash
strikeradar status
strikeradar signal news
strikeradar pulse
```

Timestamps are in UTC.

## Commands

| Command | Description |
|---------|-------------|
| `status` | All 8 signals with risk scores and total risk |
| `signal <name>` | Deep dive into one signal with history and raw data |
| `pulse` | Live viewer count and activity by country |

Valid signal names: `news`, `connectivity`, `energy`, `flight`, `tanker`, `weather`, `polymarket`, `pentagon`

<details>
<summary>Signal details</summary>

| Signal | Source | What it tracks |
|--------|--------|---------------|
| news | BBC, Al Jazeera | Article alerts, critical count |
| connectivity | Cloudflare Radar | Iran internet status and trend |
| energy | Financial APIs | Brent crude price, volatility |
| flight | OpenSky Network | Aircraft count near Iran, key airlines |
| tanker | OpenSky Network | Military refueling tanker detection |
| weather | OpenWeatherMap | Visibility and conditions over Iran |
| polymarket | Polymarket | Betting odds for US strike |
| pentagon | Location data | Pentagon building activity patterns |
</details>

<details>
<summary>Example output</summary>

```
  US Strike Radar  2026-02-20T07:35:47Z

  Total Risk: 32%
  ██████░░░░░░░░░░░░░░

  news            48%  23 articles, 11 critical
  connectivity    76%  CRITICAL (-61.6%)
  energy           0%  STABLE - $69.77 (+0.0%)
  flight           4%  87 aircraft, 8/8 key airlines
  tanker          10%  1 detected in region
  weather        100%  clear sky
  polymarket       4%  4% odds
  pentagon        10%  Low Activity
```
</details>

## What you can ask

The API returns enough data for questions beyond "what's the overall risk score?":

- "Is something happening with Iran right now? Should I be worried?"
- "How many airlines are still flying over Iran?"
- "Is Iran's internet being shut down? Is it recovering or getting worse?"
- "How many people are watching the strike radar right now?" (a surge usually means something is developing)
- "What are the latest headlines about a US strike on Iran?"
- "Is the situation escalating or calming down?"
- "Are there military refueling tankers near Iran right now?"
- "What do Polymarket bettors think about a US strike on Iran?"
- "Is there unusual late-night activity near the Pentagon?" (the famous Pizza Index)
- "Is the oil price spiking right now?"

## Automation examples

With agents that support scheduled tasks (e.g., OpenClaw cron), you can set up ongoing monitoring:

- "Alert me if the Iran strike risk crosses 50%"
- "Send me a morning briefing every day with all signals and what changed overnight"
- "Warn me at 50%, 65%, and 80% risk levels"
- "Let me know when the situation calms down after a spike"
- "Notify me if Iran's internet starts going down" (often a precursor to escalation)
- "Tell me if there's unusual late-night Pentagon activity"

## How it works

Calls the public API at `api.usstrikeradar.com` and formats the response. No scraping, no auth, no API key needed. Outputs human-readable text in the terminal and JSON with `next_actions` when piped.

## Limitations

- Data refreshes roughly every 30 minutes on the server side
- Risk scores are algorithmic estimates, not intelligence assessments
- No historical data beyond the rolling history array per signal
- Viewer pulse data is approximate

## License

MIT - see [LICENSE](LICENSE).

## Author

[Alex Polonsky](https://alexpolonsky.com) - [GitHub](https://github.com/alexpolonsky) - [Twitter/X](https://x.com/alexpo) - [LinkedIn](https://www.linkedin.com/in/alexpolonsky/)

## References

- [StrikeRadar](https://usstrikeradar.com/) by Yonatan Back - [support his work](https://buymeacoffee.com/back.yonatan)
- [Agent Skills specification](https://agentskills.io/specification)
- [Agent Skills catalog](https://github.com/alexpolonsky/agent-skills)

---

Probability scores are algorithmic estimates from publicly available data, not intelligence assessments. Do not use for personal, financial, or safety decisions.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "alexpolonsky",
  "slug": "strikeradar",
  "displayName": "strikeradar",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771625725362,
    "commit": "https://github.com/openclaw/skills/commit/d998b333f08fdef58fcbeaee677c163ba6b07410"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "agent-skill-strikeradar",
  "version": "1.0.0",
  "description": "Monitor US-Iran strike probability across 8 real-time signals. Agent Skills format.",
  "type": "module",
  "license": "MIT"
}
```

### scripts/strikeradar.ts

```typescript
#!/usr/bin/env npx tsx

// StrikeRadar CLI - US-Iran strike probability monitor
// Wraps https://api.usstrikeradar.com (by Yonatan Back)

const BASE_URL = "https://api.usstrikeradar.com";
const TIMEOUT = 10_000;
const SIGNAL_NAMES = ["news", "connectivity", "energy", "flight", "tanker", "weather", "polymarket", "pentagon"] as const;

const isAgent = !process.stdout.isTTY;
const BOLD = "\x1b[1m";
const DIM = "\x1b[2m";
const RESET = "\x1b[0m";

// --- Types ---

interface Signal {
  risk: number;
  detail: string;
  history: number[];
  raw_data: Record<string, any>;
}

interface StrikeData {
  news: Signal;
  connectivity: Signal;
  energy: Signal;
  flight: Signal;
  tanker: Signal;
  weather: Signal;
  polymarket: Signal;
  pentagon: Signal;
  total_risk: { risk: number; detail: string };
  last_updated: string;
}

interface PulseData {
  watching_now: number;
  activity_multiplier: number;
  activity_level: string;
  israel: { count: number; surge: number };
  countries: Array<{ cc: string; flag: string; count: number; surge: number }>;
  total_countries: number;
}

// --- API ---

async function getData(): Promise<StrikeData> {
  const res = await fetch(`${BASE_URL}/api/data`, { signal: AbortSignal.timeout(TIMEOUT) });
  if (!res.ok) throw new Error(`API error: ${res.status}`);
  return res.json();
}

async function getPulse(): Promise<PulseData> {
  const res = await fetch(`${BASE_URL}/api/pulse`, { method: "POST", signal: AbortSignal.timeout(TIMEOUT) });
  if (!res.ok) throw new Error(`API error: ${res.status}`);
  return res.json();
}

// --- Output helpers ---

function emitJson(command: string, result: any, nextActions: Array<{ command: string; description: string }> = []) {
  console.log(JSON.stringify({ ok: true, command, result, next_actions: nextActions }));
}

function emitError(command: string, message: string, fix: string) {
  if (isAgent) {
    console.log(JSON.stringify({ ok: false, command, error: { message }, fix }));
  } else {
    console.error(`Error: ${message}\nFix: ${fix}`);
  }
  process.exit(1);
}

function riskColor(risk: number): string {
  if (risk >= 70) return "\x1b[31m";
  if (risk >= 40) return "\x1b[33m";
  return "\x1b[32m";
}

// --- Commands ---

async function statusCommand() {
  try {
    const data = await getData();
    const result = {
      total_risk: data.total_risk.risk,
      last_updated: data.last_updated,
      signals: Object.fromEntries(
        SIGNAL_NAMES.map((name) => [name, { risk: data[name].risk, detail: data[name].detail }])
      ),
    };

    if (isAgent) {
      emitJson("strikeradar status", result, [
        { command: "strikeradar signal news", description: "View news signal details" },
        { command: "strikeradar signal flight", description: "View flight tracking details" },
        { command: "strikeradar pulse", description: "See live viewer count" },
      ]);
      return;
    }

    const total = data.total_risk.risk;
    const filled = Math.round(total / 5);
    console.log();
    console.log(`${BOLD}  US Strike Radar${RESET}  ${DIM}${data.last_updated}${RESET}`);
    console.log();
    console.log(`  ${BOLD}Total Risk: ${riskColor(total)}${total}%${RESET}`);
    console.log(`  ${DIM}${"█".repeat(filled)}${"░".repeat(20 - filled)}${RESET}`);
    console.log();
    for (const name of SIGNAL_NAMES) {
      const sig = data[name];
      console.log(`  ${name.padEnd(14)} ${riskColor(sig.risk)}${String(sig.risk).padStart(3)}%${RESET}  ${DIM}${sig.detail}${RESET}`);
    }
    console.log();
  } catch (err: any) {
    emitError("strikeradar status", err.message, "Check your internet connection or try again later");
  }
}

async function signalCommand(name: string) {
  if (!SIGNAL_NAMES.includes(name as any)) {
    emitError(`strikeradar signal ${name}`, `Unknown signal: ${name}`, `Valid signals: ${SIGNAL_NAMES.join(", ")}`);
    return;
  }

  try {
    const data = await getData();
    const signal = data[name as keyof StrikeData] as Signal;

    if (isAgent) {
      emitJson(`strikeradar signal ${name}`, { name, ...signal }, [
        { command: "strikeradar status", description: "View all signals overview" },
        { command: "strikeradar pulse", description: "See live viewer count" },
      ]);
      return;
    }

    console.log();
    console.log(`${BOLD}  ${name.toUpperCase()}${RESET}  Risk: ${signal.risk}%`);
    console.log(`  ${DIM}${signal.detail}${RESET}`);
    console.log();

    const raw = signal.raw_data;
    if (!raw) return;

    if (name === "news" && raw.articles) {
      console.log(`  ${BOLD}Articles${RESET} (${raw.total_count} total, ${raw.alert_count} critical)`);
      for (const art of raw.articles.slice(0, 10)) {
        const marker = art.is_alert ? "\x1b[31m!\x1b[0m" : " ";
        console.log(`  ${marker} ${art.title}`);
      }
    } else if (name === "flight") {
      console.log(`  ${BOLD}Aircraft${RESET}: ${raw.aircraft_count} in region`);
      console.log(`  ${BOLD}Airlines${RESET}: ${raw.key_airlines_present}/${raw.key_airlines_expected} key airlines present`);
      if (raw.airlines?.length) console.log(`  ${DIM}Active: ${raw.airlines.join(", ")}${RESET}`);
    } else if (name === "energy") {
      console.log(`  ${BOLD}Oil Price${RESET}: $${raw.price} (${raw.change_pct > 0 ? "+" : ""}${raw.change_pct}%)`);
      console.log(`  ${BOLD}Status${RESET}: ${raw.status}  ${BOLD}Volatility${RESET}: ${raw.volatility_index}`);
      if (raw.market_closed) console.log(`  ${DIM}Market closed${RESET}`);
    } else if (name === "pentagon") {
      console.log(`  ${BOLD}Status${RESET}: ${raw.status}  ${BOLD}Score${RESET}: ${raw.score}`);
      if (raw.places?.length) for (const p of raw.places) if (p.score > 0) console.log(`    ${p.name}: ${p.status} (${p.score})`);
    } else if (name === "connectivity") {
      console.log(`  ${BOLD}Status${RESET}: ${raw.status}  ${BOLD}Trend${RESET}: ${raw.trend}`);
    } else if (name === "polymarket") {
      console.log(`  ${BOLD}Market${RESET}: ${raw.market}  ${BOLD}Odds${RESET}: ${raw.odds}%`);
    } else if (name === "tanker") {
      console.log(`  ${BOLD}Tankers${RESET}: ${raw.tanker_count} detected`);
      if (raw.callsigns?.length) console.log(`  ${BOLD}Callsigns${RESET}: ${raw.callsigns.join(", ")}`);
    } else if (name === "weather") {
      console.log(`  ${BOLD}Condition${RESET}: ${raw.description}  ${BOLD}Temp${RESET}: ${raw.temp}  ${BOLD}Visibility${RESET}: ${raw.visibility}`);
    } else {
      console.log(JSON.stringify(raw, null, 2));
    }
    console.log();
  } catch (err: any) {
    emitError(`strikeradar signal ${name}`, err.message, "Check your internet connection or try again later");
  }
}

async function pulseCommand() {
  try {
    const pulse = await getPulse();

    if (isAgent) {
      emitJson("strikeradar pulse", pulse, [
        { command: "strikeradar status", description: "View risk status" },
        { command: "strikeradar signal news", description: "View news details" },
      ]);
      return;
    }

    console.log();
    console.log(`${BOLD}  Live Pulse${RESET}`);
    console.log();
    console.log(`  ${BOLD}Watching now${RESET}: ${pulse.watching_now.toLocaleString()}`);
    console.log(`  ${BOLD}Activity${RESET}: ${pulse.activity_level} (${pulse.activity_multiplier}x)`);
    console.log(`  ${BOLD}Countries${RESET}: ${pulse.total_countries}`);
    if (pulse.israel) console.log(`  ${BOLD}Israel${RESET}: ${pulse.israel.count.toLocaleString()} viewers (surge: ${pulse.israel.surge}x)`);
    if (pulse.countries?.length) {
      console.log();
      for (const c of pulse.countries.slice(0, 10)) {
        console.log(`  ${c.flag} ${c.cc.padEnd(4)} ${String(c.count).padStart(6)} viewers  ${DIM}surge: ${c.surge}x${RESET}`);
      }
    }
    console.log();
  } catch (err: any) {
    emitError("strikeradar pulse", err.message, "Check your internet connection or try again later");
  }
}

// --- Main ---

const [cmd, ...args] = process.argv.slice(2);

switch (cmd) {
  case "signal":
    if (!args[0]) emitError("strikeradar signal", "Missing signal name", `Usage: strikeradar signal <${SIGNAL_NAMES.join("|")}>`);
    else signalCommand(args[0]);
    break;
  case "pulse":
    pulseCommand();
    break;
  case "status":
  default:
    if (!cmd && isAgent) {
      emitJson("strikeradar", {
        description: "US-Iran strike probability monitor",
        commands: [
          { command: "strikeradar status", description: "All signals with risk scores" },
          { command: "strikeradar signal <name>", description: "Deep dive into one signal" },
          { command: "strikeradar pulse", description: "Live viewer count by country" },
        ],
      }, [
        { command: "strikeradar status", description: "All signals with risk scores" },
        { command: "strikeradar signal <name>", description: "Deep dive into one signal" },
        { command: "strikeradar pulse", description: "Live viewer count by country" },
      ]);
    } else {
      statusCommand();
    }
    break;
}
```

