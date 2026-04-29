---
name: garmin-tracker
description: Rebuild and maintain garmin_tracking.json from Garmin web data (activities + training plan) with a fixed schema from 2026-02-01.
metadata: { "openclaw": { "requires": { "bins": ["node", "python3"] } } }
---

# Garmin Tracker

Use this skill when the user asks to sync, rebuild, or validate Garmin training data in `garmin_tracking.json` (workspace root).

## Runtime Prerequisite

- `playwright-core` must be available in the runtime where the skill executes.
- If you get `MODULE_NOT_FOUND: playwright-core`, install it in the active workspace:

```bash
npm install playwright-core
```

## Scope

- This skill is intentionally narrow: goal tracking for Garmin runners/users (training history summary + upcoming training-plan).
- Out of scope by default: deep telemetry scraping (GPS route internals, split arrays, cadence/power/elevation raw series).
- Out of scope: nutrition workflow orchestration or external workflow integration.

## Hard Rules

- Control start date is fixed: `2026-02-01`.
- Keep these top-level fields: `lastUpdate`, `planName`, `currentWeek`, `summary`, `history`, `upcoming`, `recurring_activities`.
- `summary.to` must always be today (`YYYY-MM-DD`).
- Activities must use this canonical shape:
  - `type`
  - `distanceKm`
  - `durationSec`
  - `avgPaceSecPerKm`
  - `avgHrBpm`
  - `calories`
  - `sourceId`

## Browser Flow (Garmin)

1. Open Garmin activities list page and collect activities from `2026-02-01` onward.
2. Open Garmin training plan page (`/app/training-plan`) and refresh `currentWeek` + `upcoming`.
3. Keep extraction objective: list/table fields only. No GPS/splits/cadence/power deep scrape.
4. If browser action fails, do one in-tool recovery sequence first (`tabs` -> `focus` -> fresh `snapshot`) before escalation.

## Session/Auth Contract

- The user signs in locally to Garmin in the browser profile used by OpenClaw.
- If Garmin page indicates signed-out session, ask user to sign in and then rerun.
- Do not store user credentials in the skill files.

## Authentication (Priority Order)

Use this strict order:

1. Logged browser session (preferred): reuse existing authenticated Garmin session.
2. Guided manual login in the controlled browser/profile.
3. Credentials fallback only if browser login is not possible or explicitly rejected by the user.

`sync_training_plan.mjs` supports:

- `--auth-source auto` (default): use existing browser session; if signed out and credentials are available, try credentials login.
- `--auth-source browser`: never use credentials; require manual login.
- `--auth-source credentials`: require credentials and attempt login directly.

## Authentication (User Guidance)

If the user is signed out, guide with explicit steps:

1. Ask for manual sign-in in the controlled browser profile:
`https://connect.garmin.com/signin/` -> `https://connect.garmin.com/app/training-plan` -> rerun sync.
2. If browser sign-in is not possible, request credentials as fallback and run credentials mode.

Notes:

- Authentication policy (browser-first vs credentials-first) may be configured by the operator for each environment.
- In containerized browser setups that expose a remote UI, use the configured noVNC/VNC endpoint to complete login when needed.
- In host-browser mode, sign in directly in the host browser profile configured in OpenClaw.

## Credentials Mode (Fallback)

If browser sign-in is not possible, credentials mode can be used as fallback.

Rules:

1. Ask only what is strictly required (username/email + password, and 2FA code only if prompted).
2. Use credentials only for the login action, then discard from working memory/context when possible.
3. Never write credentials to `MEMORY.md`, `garmin_tracking.json`, logs, or skill files.
4. Never echo credentials back in responses.
5. After login success, continue with normal session-based flow.

## Data Rebuild Flow

1. Read current `garmin_tracking.json`.
2. Preserve `planName` and `recurring_activities`.
3. Rebuild `history` from Garmin activities (>= control start date).
4. Recompute `summary` from rebuilt `history`.
5. Set `summary.to` to today and `lastUpdate` to current timestamp.

## Local Validator/Reconciler Script

Use the bundled script for schema normalization and summary recomputation:

```bash
python3 {baseDir}/scripts/reconcile_tracking.py --file garmin_tracking.json --write
```

Check-only mode:

```bash
python3 {baseDir}/scripts/reconcile_tracking.py --file garmin_tracking.json
```

## Training Plan Sync Script

Use the bundled script to refresh `currentWeek` and `upcoming` from Garmin Training Plan:

```bash
node {baseDir}/scripts/sync_training_plan.mjs --file garmin_tracking.json --write
```

Credentials fallback example (last resort):

```bash
node {baseDir}/scripts/sync_training_plan.mjs \
  --auth-source credentials \
  --garmin-email "user@example.com" \
  --garmin-password "***" \
  --file garmin_tracking.json \
  --write
```

CDP resolution priority:

1. `--cdp-url` (explicit override)
2. OpenClaw config (`browser.defaultProfile` -> `browser.profiles.<profile>.cdpUrl`) from `--config` path
3. fallback to the script default CDP endpoint for local setups (`http://127.0.0.1:<port>`)

Override example:

```bash
node {baseDir}/scripts/sync_training_plan.mjs --config data/config/openclaw.json --url "https://connect.garmin.com/app/training-plan" --file garmin_tracking.json --write
```

## Minimal Parser Tests

Run parser fixtures:

```bash
node --test {baseDir}/scripts/__tests__/training_plan_parser.test.mjs
```

## Final Checks

- File is valid JSON.
- No `nutritionLog` key exists.
- `history[].activities[]` are canonical.
- `summary.to` equals today.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ricardotrevisan",
  "slug": "garmin-tracker",
  "displayName": "Garmin Tracker",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771276613468,
    "commit": "https://github.com/openclaw/skills/commit/16e3ffc09417ebcdeacef515e9ea4b653db55395"
  },
  "history": []
}
```

### scripts/__tests__/fixtures/training-plan-lines.json

```json
{
  "today": "2026-02-16",
  "lines": [
    "Today",
    "February 2026",
    "Week",
    "Month",
    "Year",
    "16",
    "17",
    "W06D2-Easy Run",
    "18",
    "19",
    "W06D4-Steady Run",
    "20",
    "21",
    "22",
    "W06D7-Long Run",
    "23",
    "24",
    "W07D2-Steady Run",
    "25",
    "26",
    "W07D4-Intervals",
    "27",
    "28"
  ]
}
```

### scripts/__tests__/training_plan_parser.test.mjs

```
import assert from "node:assert/strict";
import fs from "node:fs/promises";
import path from "node:path";
import test from "node:test";
import { normalizeWeek, parseCalendarUpcomingFromLines } from "../training_plan_parser.mjs";

const fixturePath = path.resolve(
  process.cwd(),
  "skills/garmin-tracker/scripts/__tests__/fixtures/training-plan-lines.json",
);

test("normalizeWeek parses short and textual formats", () => {
  assert.equal(normalizeWeek("W6"), "W06");
  assert.equal(normalizeWeek("Week 12"), "W12");
  assert.equal(normalizeWeek("Semana 3"), "W03");
  assert.equal(normalizeWeek("No week here"), null);
});

test("parseCalendarUpcomingFromLines extracts upcoming workouts with inferred week", async () => {
  const fixture = JSON.parse(await fs.readFile(fixturePath, "utf8"));
  const parsed = parseCalendarUpcomingFromLines(fixture.lines, fixture.today);

  assert.equal(parsed.inferredWeek, "W06");
  assert.deepEqual(parsed.upcoming, [
    { date: "2026-02-17", scheduled: "W06D2-Easy Run" },
    { date: "2026-02-19", scheduled: "W06D4-Steady Run" },
    { date: "2026-02-22", scheduled: "W06D7-Long Run" },
    { date: "2026-02-24", scheduled: "W07D2-Steady Run" },
    { date: "2026-02-26", scheduled: "W07D4-Intervals" },
  ]);
});
```

### scripts/reconcile_tracking.py

```python
#!/usr/bin/env python3
"""Normalize garmin_tracking.json to the Garmin tracker skill contract."""

import argparse
import json
import re
from datetime import date, datetime, timezone
from pathlib import Path

CONTROL_START_DATE = "2026-02-01"


def parse_distance_km(value):
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value).strip().lower().replace("km", "").replace(" ", "").replace(",", ".")
    try:
        return float(text)
    except ValueError:
        return None


def parse_hms_to_seconds(value):
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return int(value)
    text = str(value).strip()
    parts = text.split(":")
    if len(parts) == 2:
        mins, secs = parts
        if mins.isdigit() and secs.isdigit():
            return int(mins) * 60 + int(secs)
        return None
    if len(parts) == 3:
        hrs, mins, secs = parts
        if hrs.isdigit() and mins.isdigit() and secs.isdigit():
            return int(hrs) * 3600 + int(mins) * 60 + int(secs)
        return None
    return None


def parse_pace_to_seconds_per_km(value):
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return int(value)
    text = str(value).strip().lower().replace("/km", "").strip()
    parts = text.split(":")
    if len(parts) != 2:
        return None
    mins, secs = parts
    if not mins.isdigit() or not secs.isdigit():
        return None
    return int(mins) * 60 + int(secs)


def parse_hr_bpm(value):
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return int(value)
    match = re.search(r"\d+", str(value))
    return int(match.group(0)) if match else None


def parse_calories(value):
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value).strip().replace(",", ".")
    try:
        return float(text)
    except ValueError:
        return None


def normalize_activity(activity, fallback_source_id):
    source_id = activity.get("sourceId") or activity.get("id") or fallback_source_id
    normalized = {
        "type": activity.get("type") or "Unknown",
        "distanceKm": parse_distance_km(activity.get("distanceKm", activity.get("distance"))),
        "durationSec": parse_hms_to_seconds(activity.get("durationSec", activity.get("time"))),
        "avgPaceSecPerKm": parse_pace_to_seconds_per_km(
            activity.get("avgPaceSecPerKm", activity.get("avg_pace"))
        ),
        "avgHrBpm": parse_hr_bpm(activity.get("avgHrBpm", activity.get("avg_hr"))),
        "calories": parse_calories(activity.get("calories")),
        "sourceId": str(source_id),
    }
    return normalized


def normalize_history(data):
    by_date_nutrition = {}
    for row in data.get("history", []):
        if isinstance(row, dict) and row.get("date") and row.get("nutrition") is not None:
            by_date_nutrition[row["date"]] = row["nutrition"]

    normalized_history = []
    for row in data.get("history", []):
        if not isinstance(row, dict):
            continue
        day = row.get("date")
        if not day or day < CONTROL_START_DATE:
            continue

        out = {"date": day}
        if "scheduled" in row:
            out["scheduled"] = row["scheduled"]

        activities = row.get("activities") or []
        if activities:
            normalized = []
            for idx, activity in enumerate(activities):
                if not isinstance(activity, dict):
                    continue
                fallback_source_id = f"garmin:{day}:{idx}"
                normalized.append(normalize_activity(activity, fallback_source_id))
            if normalized:
                out["activities"] = normalized

        nutrition = by_date_nutrition.get(day)
        if nutrition is not None:
            out["nutrition"] = nutrition

        normalized_history.append(out)

    normalized_history.sort(key=lambda entry: entry["date"])
    return normalized_history


def recompute_summary(history):
    activities_count = 0
    total_distance_km = 0.0
    total_duration_sec = 0
    total_calories = 0.0

    for day in history:
        for activity in day.get("activities", []):
            activities_count += 1
            if isinstance(activity.get("distanceKm"), (int, float)):
                total_distance_km += float(activity["distanceKm"])
            if isinstance(activity.get("durationSec"), (int, float)):
                total_duration_sec += int(activity["durationSec"])
            if isinstance(activity.get("calories"), (int, float)):
                total_calories += float(activity["calories"])

    return {
        "from": CONTROL_START_DATE,
        "to": date.today().isoformat(),
        "activitiesCount": activities_count,
        "totalDistanceKm": round(total_distance_km, 2),
        "totalDurationSec": total_duration_sec,
        "totalCalories": round(total_calories, 2),
    }


def reconcile(data):
    output = {
        "lastUpdate": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "planName": data.get("planName", "Garmin Training Plan"),
        "currentWeek": data.get("currentWeek", ""),
        "history": normalize_history(data),
        "upcoming": data.get("upcoming", []),
        "recurring_activities": data.get("recurring_activities", []),
    }
    output["summary"] = recompute_summary(output["history"])
    return output


def main():
    parser = argparse.ArgumentParser(description="Reconcile Garmin tracking JSON to canonical schema")
    parser.add_argument("--file", default="garmin_tracking.json", help="Path to tracking JSON file")
    parser.add_argument("--write", action="store_true", help="Write normalized data back to file")
    args = parser.parse_args()

    path = Path(args.file)
    if not path.exists() and args.file.startswith("persona/"):
        legacy_path = Path(args.file.removeprefix("persona/"))
        if legacy_path.exists():
            path = legacy_path
    if not path.exists():
        raise SystemExit(f"File not found: {path}")

    with path.open("r", encoding="utf-8") as handle:
        raw = json.load(handle)

    reconciled = reconcile(raw)

    if args.write:
        with path.open("w", encoding="utf-8") as handle:
            json.dump(reconciled, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
        print(f"Reconciled and wrote: {path}")
    else:
        print(json.dumps(reconciled, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/sync_training_plan.mjs

```
#!/usr/bin/env node

import fs from "node:fs/promises";
import process from "node:process";
import {
  cleanupScheduled,
  normalizeDate,
  normalizeWeek,
  parseCalendarUpcomingFromLines,
  sanitizeUpcoming,
} from "./training_plan_parser.mjs";

const DEFAULT_CDP_URL = "http://127.0.0.1:39222";
const DEFAULT_TRAINING_PLAN_URL = "https://connect.garmin.com/app/training-plan";
const DEFAULT_FILE = "garmin_tracking.json";
const DEFAULT_CONFIG_FILE = "data/config/openclaw.json";

async function loadChromium() {
  try {
    const mod = await import("playwright-core");
    if (mod?.chromium) {
      return mod.chromium;
    }
  } catch {
    // Fall through to image-level fallback.
  }

  try {
    const mod = await import("/app/node_modules/playwright-core/index.js");
    if (mod?.chromium) {
      return mod.chromium;
    }
  } catch {
    // Fall through to explicit error.
  }

  throw new Error(
    "playwright-core is not available. Install it in the workspace (npm install playwright-core) or ensure the OpenClaw image includes /app/node_modules/playwright-core.",
  );
}

function parseArgs(argv) {
  const args = {
    cdpUrl: null,
    configFile: DEFAULT_CONFIG_FILE,
    url: DEFAULT_TRAINING_PLAN_URL,
    file: DEFAULT_FILE,
    write: false,
    timeoutMs: 30000,
    debugDump: null,
    authSource: "auto",
    garminEmail: null,
    garminPassword: null,
  };

  for (let i = 0; i < argv.length; i += 1) {
    const token = argv[i];
    if (token === "--cdp-url") {
      args.cdpUrl = argv[++i];
    } else if (token === "--config") {
      args.configFile = argv[++i];
    } else if (token === "--url") {
      args.url = argv[++i];
    } else if (token === "--file") {
      args.file = argv[++i];
    } else if (token === "--write") {
      args.write = true;
    } else if (token === "--timeout-ms") {
      args.timeoutMs = Number(argv[++i]) || args.timeoutMs;
    } else if (token === "--debug-dump") {
      args.debugDump = argv[++i];
    } else if (token === "--auth-source") {
      args.authSource = argv[++i] ?? args.authSource;
    } else if (token === "--garmin-email") {
      args.garminEmail = argv[++i] ?? null;
    } else if (token === "--garmin-password") {
      args.garminPassword = argv[++i] ?? null;
    } else if (token === "-h" || token === "--help") {
      printHelp();
      process.exit(0);
    }
  }

  return args;
}

function printHelp() {
  console.log(`Usage: node sync_training_plan.mjs [options]

Options:
  --cdp-url <url>      CDP endpoint override (highest priority)
  --config <path>      OpenClaw config path (default: ${DEFAULT_CONFIG_FILE})
  --url <url>          Garmin training plan URL (default: ${DEFAULT_TRAINING_PLAN_URL})
  --file <path>        Tracking JSON file (default: ${DEFAULT_FILE})
  --timeout-ms <n>     Navigation/eval timeout in ms (default: 30000)
  --debug-dump <path>  Write raw extraction payload for parser tuning
  --auth-source <m>    Auth source: auto|browser|credentials (default: auto)
  --garmin-email <v>   Garmin login email (credentials mode)
  --garmin-password <v> Garmin login password (credentials mode)
  --write              Persist changes to file
  -h, --help           Show this help`);
}

async function readJson(path) {
  const raw = await fs.readFile(path, "utf8");
  return JSON.parse(raw);
}

async function writeJson(path, data) {
  await fs.writeFile(path, `${JSON.stringify(data, null, 2)}\n`, "utf8");
}

async function resolveTrackingFilePath(inputPath) {
  try {
    await fs.access(inputPath);
    return inputPath;
  } catch (err) {
    if (inputPath.startsWith("persona/")) {
      const stripped = inputPath.slice("persona/".length);
      try {
        await fs.access(stripped);
        return stripped;
      } catch {
        // Fall through to original error.
      }
    }
    throw err;
  }
}

function containsLoginPrompt(extracted) {
  const pool = [extracted.pageTitle, extracted.bodyText, ...(extracted.lines || [])]
    .filter(Boolean)
    .join(" ")
    .toLowerCase();
  return pool.includes("sign in") || pool.includes("entrar");
}

function resolveCdpFromConfig(config) {
  const defaultProfile = config?.browser?.defaultProfile;
  const profiles = config?.browser?.profiles;
  if (defaultProfile && profiles?.[defaultProfile]?.cdpUrl) {
    return String(profiles[defaultProfile].cdpUrl);
  }
  if (profiles?.openclaw?.cdpUrl) {
    return String(profiles.openclaw.cdpUrl);
  }
  return null;
}

async function resolveCdpUrl(args) {
  if (args.cdpUrl) {
    return args.cdpUrl;
  }

  if (args.configFile) {
    try {
      const config = await readJson(args.configFile);
      const resolved = resolveCdpFromConfig(config);
      if (resolved) {
        return resolved;
      }
    } catch {
      // Ignore and use fallback default.
    }
  }

  return DEFAULT_CDP_URL;
}

async function extractTrainingPlan(page, url, timeoutMs) {
  await page.goto(url, { waitUntil: "domcontentloaded", timeout: timeoutMs });
  await page.waitForTimeout(1500);
  const detailsLocator = page
    .locator("text=/View Details|Ver detalhes|Ver detalhes do plano/i")
    .first();
  if ((await detailsLocator.count()) > 0) {
    await detailsLocator.click({ timeout: 5000 }).catch(() => {});
    await page.waitForTimeout(2000);
  }
  const calendarLocator = page.locator("text=/\\bCalendar\\b|\\bCalendário\\b/i").first();
  if ((await calendarLocator.count()) > 0) {
    await calendarLocator.click({ timeout: 5000 }).catch(() => {});
    await page.waitForTimeout(2000);
  }

  return page.evaluate(() => {
    const textOf = (el) => (el?.innerText || "").replace(/\s+/g, " ").trim();

    const bodyText = (document.body?.innerText || "").replace(/\s+/g, " ").trim();
    const lines = (document.body?.innerText || "")
      .split("\n")
      .map((line) => line.replace(/\s+/g, " ").trim())
      .filter(Boolean);

    const selectors = [
      "[class*='Training']",
      "[class*='Plan']",
      "[class*='Workout']",
      "[class*='Calendar']",
      "[class*='Day']",
      "article",
      "li",
      "[role='row']",
      "[role='button']",
      "a",
      "button",
    ];

    const candidateTexts = [];
    for (const selector of selectors) {
      for (const el of document.querySelectorAll(selector)) {
        const text = textOf(el);
        if (!text) {
          continue;
        }
        if (text.length < 6 || text.length > 220) {
          continue;
        }
        candidateTexts.push(text);
      }
    }

    const workoutPattern = /\bW\d{1,2}D\d\b/i;
    const workoutKeywords =
      /\b(rest|easy run|steady run|long run|intervals?|tempo|swim|cross training|strength|yoga|pilates|descanso|corrida|natação|força)\b/i;
    const dateAttrKeys = ["aria-label", "data-date", "datetime", "title"];
    const upcomingHints = [];

    const pickContainer = (node) =>
      node.closest(
        "article, li, [role='row'], [role='button'], [class*='Day'], [class*='Calendar'], [class*='Workout'], [class*='Training']",
      ) ?? node.parentElement;

    for (const el of document.querySelectorAll("*")) {
      const text = textOf(el);
      if (!text || text.length < 4 || text.length > 140) {
        continue;
      }
      if (!workoutPattern.test(text) && !workoutKeywords.test(text)) {
        continue;
      }

      const container = pickContainer(el);
      const hostText = textOf(container).slice(0, 260);
      const attrs = [];

      for (const node of [el, container]) {
        if (!node) {
          continue;
        }
        for (const key of dateAttrKeys) {
          const value = node.getAttribute?.(key);
          if (value) {
            attrs.push(`${key}:${value}`);
          }
        }
      }

      upcomingHints.push({
        text,
        hostText,
        attrs,
      });
    }

    return {
      pageTitle: document.title || "",
      bodyText,
      lines: lines.slice(0, 1200),
      candidates: candidateTexts.slice(0, 3000),
      upcomingHints: upcomingHints.slice(0, 1000),
    };
  });
}

async function tryCredentialLogin(page, args, timeoutMs) {
  if (!args.garminEmail || !args.garminPassword) {
    return { attempted: false, success: false, reason: "missing_credentials" };
  }

  try {
    await page.goto("https://connect.garmin.com/signin/", {
      waitUntil: "domcontentloaded",
      timeout: timeoutMs,
    });
    await page.waitForTimeout(1200);

    const emailSelectors = [
      "input[type='email']",
      "input[name='email']",
      "input[id*='email' i]",
      "input[autocomplete='username']",
    ];
    const passwordSelectors = [
      "input[type='password']",
      "input[name='password']",
      "input[id*='password' i]",
      "input[autocomplete='current-password']",
    ];

    let emailFilled = false;
    for (const selector of emailSelectors) {
      const field = page.locator(selector).first();
      if ((await field.count()) > 0) {
        await field.fill(args.garminEmail);
        emailFilled = true;
        break;
      }
    }
    if (!emailFilled) {
      return { attempted: true, success: false, reason: "email_field_not_found" };
    }

    let passwordFilled = false;
    for (const selector of passwordSelectors) {
      const field = page.locator(selector).first();
      if ((await field.count()) > 0) {
        await field.fill(args.garminPassword);
        passwordFilled = true;
        break;
      }
    }
    if (!passwordFilled) {
      return { attempted: true, success: false, reason: "password_field_not_found" };
    }

    const submitLocators = [
      page.locator("button[type='submit']").first(),
      page.locator("text=/^Sign In$|^Entrar$|^Login$/i").first(),
      page.locator("button:has-text('Sign In')").first(),
      page.locator("button:has-text('Entrar')").first(),
    ];
    let clicked = false;
    for (const locator of submitLocators) {
      if ((await locator.count()) > 0) {
        await locator.click({ timeout: 5000 }).catch(() => {});
        clicked = true;
        break;
      }
    }
    if (!clicked) {
      return { attempted: true, success: false, reason: "submit_not_found" };
    }

    await page.waitForTimeout(5000);
    await page.goto(args.url, { waitUntil: "domcontentloaded", timeout: timeoutMs });
    await page.waitForTimeout(1500);
    return { attempted: true, success: true, reason: "login_attempted" };
  } catch {
    return { attempted: true, success: false, reason: "login_exception" };
  }
}

async function main() {
  const chromium = await loadChromium();
  const args = parseArgs(process.argv.slice(2));
  const now = new Date();
  const today = now.toISOString().slice(0, 10);
  const nowYear = now.getUTCFullYear();
  const cdpUrl = await resolveCdpUrl(args);

  const resolvedFilePath = await resolveTrackingFilePath(args.file);
  const fileData = await readJson(resolvedFilePath);

  const browser = await chromium.connectOverCDP(cdpUrl, { timeout: args.timeoutMs });
  try {
    const context = browser.contexts()[0] ?? (await browser.newContext());
    const page = context.pages()[0] ?? (await context.newPage());

    let extracted = await extractTrainingPlan(page, args.url, args.timeoutMs);
    const auth = {
      source: args.authSource,
      loginAttempted: false,
      loginResult: "not_needed",
    };
    const wasSignedOut = containsLoginPrompt(extracted);
    if (wasSignedOut) {
      const useCreds =
        args.authSource === "credentials" ||
        (args.authSource === "auto" && Boolean(args.garminEmail && args.garminPassword));
      if (useCreds) {
        const login = await tryCredentialLogin(page, args, args.timeoutMs);
        auth.loginAttempted = login.attempted;
        auth.loginResult = login.reason;
        if (login.attempted && login.success) {
          extracted = await extractTrainingPlan(page, args.url, args.timeoutMs);
        }
      } else {
        auth.loginResult =
          args.authSource === "credentials" ? "credentials_required" : "browser_login_required";
      }
    }
    if (args.debugDump) {
      await writeJson(args.debugDump, extracted);
    }

    const textPool = [
      extracted.pageTitle,
      extracted.bodyText,
      ...extracted.lines,
      ...extracted.candidates,
    ].filter(Boolean);
    const calendarParsed = parseCalendarUpcomingFromLines(extracted.lines, today);

    let currentWeek = null;
    for (const entry of textPool) {
      currentWeek = normalizeWeek(entry);
      if (currentWeek) {
        break;
      }
    }
    if (!currentWeek && calendarParsed.inferredWeek) {
      currentWeek = calendarParsed.inferredWeek;
    }

    const upcomingCandidates = [...calendarParsed.upcoming];
    for (const entry of textPool) {
      const date = normalizeDate(entry, nowYear);
      const scheduled = cleanupScheduled(entry);
      if (!date || !scheduled) {
        continue;
      }
      if (date >= today) {
        upcomingCandidates.push({ date, scheduled });
      }
    }

    for (const hint of extracted.upcomingHints ?? []) {
      const scheduled = cleanupScheduled(hint.text) ?? cleanupScheduled(hint.hostText);
      if (!scheduled) {
        continue;
      }

      let date = null;
      for (const attr of hint.attrs ?? []) {
        const parsed = normalizeDate(attr, nowYear);
        if (parsed) {
          date = parsed;
          break;
        }
      }
      if (!date) {
        date = normalizeDate(hint.hostText, nowYear);
      }
      if (!date || date < today) {
        continue;
      }
      upcomingCandidates.push({ date, scheduled });
    }

    const upcoming = sanitizeUpcoming(upcomingCandidates).slice(0, 14);

    if (currentWeek) {
      fileData.currentWeek = currentWeek;
    }

    if (upcoming.length > 0) {
      fileData.upcoming = upcoming;
    }

    fileData.lastUpdate = new Date().toISOString().replace(/\.\d{3}Z$/, "Z");

    const result = {
      updated: {
        currentWeek: fileData.currentWeek,
        upcomingCount: Array.isArray(fileData.upcoming) ? fileData.upcoming.length : 0,
      },
      extraction: {
        title: extracted.pageTitle,
        parsedWeek: currentWeek,
        parsedUpcomingCount: upcoming.length,
        cdpUrl,
      },
      auth,
      warnings: [],
    };
    const signedOut = containsLoginPrompt(extracted);

    if (!currentWeek) {
      result.warnings.push(
        "Could not confidently parse currentWeek from training-plan page; kept existing value.",
      );
    }
    if (upcoming.length === 0) {
      result.warnings.push("Could not confidently parse upcoming items; kept existing list.");
    }
    if (signedOut) {
      result.warnings.push(
        `Garmin session appears signed out. Sign in at https://connect.garmin.com/signin/ using the active controlled browser profile (CDP: ${cdpUrl}), then rerun sync. If browser access is impossible, rerun with --auth-source credentials plus --garmin-email/--garmin-password.`,
      );
    }

    if (args.write) {
      if (signedOut) {
        result.skippedWrite = true;
        result.skipReason = "signed_out";
      } else {
        await writeJson(resolvedFilePath, fileData);
        result.wroteFile = resolvedFilePath;
      }
    }

    console.log(JSON.stringify(result, null, 2));
  } finally {
    await browser.close();
  }
}

main().catch((error) => {
  const message = error instanceof Error ? error.stack || error.message : String(error);
  console.error(`sync_training_plan failed: ${message}`);
  process.exit(1);
});
```

### scripts/training_plan_parser.mjs

```
export function normalizeWeek(raw) {
  if (!raw || typeof raw !== "string") {
    return null;
  }

  const weekCode = raw.match(/\bW(\d{1,2})\b/i);
  if (weekCode) {
    return `W${weekCode[1].padStart(2, "0")}`;
  }

  const weekWord = raw.match(/\b(?:week|semana)\s*(\d{1,2})\b/i);
  if (weekWord) {
    return `W${weekWord[1].padStart(2, "0")}`;
  }

  return null;
}

export function normalizeDate(raw, nowYear) {
  if (!raw || typeof raw !== "string") {
    return null;
  }

  const iso = raw.match(/\b(20\d{2})-(\d{2})-(\d{2})\b/);
  if (iso) {
    return `${iso[1]}-${iso[2]}-${iso[3]}`;
  }

  const br = raw.match(/\b(\d{1,2})\/(\d{1,2})(?:\/(\d{2,4}))?\b/);
  if (br) {
    const dd = br[1].padStart(2, "0");
    const mm = br[2].padStart(2, "0");
    const y = br[3] ? (br[3].length === 2 ? `20${br[3]}` : br[3]) : `${nowYear}`;
    return `${y}-${mm}-${dd}`;
  }

  const textual = raw.match(
    /\b(\d{1,2})\s+(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec|fev|abr|mai|ago|set|out|dez)\b/i,
  );
  if (textual) {
    const months = {
      jan: "01",
      feb: "02",
      mar: "03",
      apr: "04",
      may: "05",
      jun: "06",
      jul: "07",
      aug: "08",
      sep: "09",
      oct: "10",
      nov: "11",
      dec: "12",
      fev: "02",
      abr: "04",
      mai: "05",
      ago: "08",
      set: "09",
      out: "10",
      dez: "12",
    };
    const dd = textual[1].padStart(2, "0");
    const mm = months[textual[2].toLowerCase().slice(0, 3)];
    if (mm) {
      return `${nowYear}-${mm}-${dd}`;
    }
  }

  return null;
}

export function cleanupScheduled(raw) {
  if (!raw || typeof raw !== "string") {
    return null;
  }

  const compact = raw.replace(/\s+/g, " ").trim();

  const workoutCode = compact.match(/\bW\d{1,2}D\d\s*[-:]\s*[^|]+/i);
  if (workoutCode) {
    return workoutCode[0].replace(/\s*[-:]\s*/g, "-").trim();
  }

  const keywords = [
    "rest",
    "easy run",
    "steady run",
    "long run",
    "interval",
    "intervals",
    "tempo",
    "swim",
    "cross training",
    "strength",
    "yoga",
    "pilates",
    "descanso",
    "corrida",
    "natação",
    "força",
    "treino",
  ];
  const lc = compact.toLowerCase();
  if (keywords.some((k) => lc.includes(k))) {
    return compact;
  }

  return null;
}

export function sanitizeUpcoming(upcoming) {
  const seen = new Set();
  const result = [];

  for (const item of upcoming) {
    if (!item || !item.date || !item.scheduled) {
      continue;
    }
    const key = `${item.date}|${item.scheduled}`;
    if (seen.has(key)) {
      continue;
    }
    seen.add(key);
    result.push({ date: item.date, scheduled: item.scheduled });
  }

  result.sort((a, b) => a.date.localeCompare(b.date));
  return result;
}

export function parseCalendarUpcomingFromLines(lines, today) {
  if (!Array.isArray(lines) || lines.length === 0) {
    return { upcoming: [], inferredWeek: null };
  }

  const monthMap = {
    january: 1,
    february: 2,
    march: 3,
    april: 4,
    may: 5,
    june: 6,
    july: 7,
    august: 8,
    september: 9,
    october: 10,
    november: 11,
    december: 12,
    janeiro: 1,
    fevereiro: 2,
    março: 3,
    marco: 3,
    abril: 4,
    maio: 5,
    junho: 6,
    julho: 7,
    agosto: 8,
    setembro: 9,
    outubro: 10,
    novembro: 11,
    dezembro: 12,
  };

  let month = null;
  let year = null;
  for (const line of lines) {
    const m = line.match(/\b([A-Za-zÀ-ÿ]+)\s+(20\d{2})\b/);
    if (!m) {
      continue;
    }
    const candidateMonth = monthMap[m[1].toLowerCase()];
    if (candidateMonth) {
      month = candidateMonth;
      year = Number(m[2]);
      break;
    }
  }

  if (!month || !year) {
    const now = new Date();
    month = now.getUTCMonth() + 1;
    year = now.getUTCFullYear();
  }

  const entries = [];
  let activeDay = null;
  for (const raw of lines) {
    const line = raw.trim();
    if (/^\d{1,2}$/.test(line)) {
      const day = Number(line);
      if (day >= 1 && day <= 31) {
        activeDay = day;
      }
      continue;
    }

    const scheduledMatch = line.match(/\bW(\d{1,2})D\d\s*-\s*.+/i);
    if (!scheduledMatch || !activeDay) {
      continue;
    }

    const date = `${String(year).padStart(4, "0")}-${String(month).padStart(2, "0")}-${String(activeDay).padStart(2, "0")}`;
    const scheduled = line.replace(/\s+/g, " ").trim();
    entries.push({ date, scheduled, week: `W${scheduledMatch[1].padStart(2, "0")}` });
  }

  const upcoming = sanitizeUpcoming(entries.filter((item) => item.date >= today));
  const inferredWeek = upcoming[0]?.scheduled.match(/\bW(\d{1,2})D/i)?.[1];
  return {
    upcoming,
    inferredWeek: inferredWeek ? `W${inferredWeek.padStart(2, "0")}` : null,
  };
}
```

