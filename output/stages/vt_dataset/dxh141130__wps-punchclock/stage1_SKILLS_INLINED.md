---
name: wpstime-punchclock
description: Automate punching time in/out on WPS Time / NetTime (wpstime.com NetTime). Use for phrases like setup punchclock/configure punchclock/set up time clock, clock in/clock out, start break/end break, start lunch/end lunch, check status/status. Runs a Playwright flow, captures a screenshot, and replies with a brief confirmation.
---

# WPS Time / NetTime Punchclock

Run the bundled Playwright script to log into WPS Time NetTime using macOS Keychain credentials, perform the requested punch action (or status check), take a screenshot, and report results.

## Inputs → actions
Map user intent to the script `--action`:

### Setup / credentials
- setup punchclock / configure punchclock / set up time clock → run setup flow

### Punch actions
- clock in → `clock-in`
- clock out → `clock-out`
- start break → `start-break`
- end break → `end-break` (implemented as `Clock In (end break)` in script)
- start lunch → `start-lunch`
- end lunch → `end-lunch` (implemented as `Clock In (end lunch)` in script)
- status / check status → `status`

## First-time setup (per machine / per user)

### Option A (recommended): local terminal setup (password never enters chat logs)
Run the interactive setup script to store credentials in **macOS Keychain**:

```bash
cd {baseDir}/scripts
node ./setup.mjs
```

This stores credentials locally under Keychain services:
- `wpstime-punchclock.company` (secret = company/common id)
- `wpstime-punchclock` (account = username, secret = password)

### Option B: chat wizard setup (includes password; higher risk)
Only use if the user explicitly asks for chat-based setup and accepts that the password will appear in chat history/logs.

Workflow:
1) Warn clearly:
   - the password will be sent via chat and may be stored by the chat platform + gateway logs.
   - recommend Option A instead.
2) If they still confirm, collect 3 fields in separate turns:
   - companyId
   - username
   - password
3) Store into macOS Keychain on the SAME machine running the gateway using `security add-generic-password -U`:

```bash
security add-generic-password -U -s "wpstime-punchclock.company" -a "company" -w "<companyId>"
security add-generic-password -U -s "wpstime-punchclock" -a "<username>" -w "<password>"
```

4) Never echo the password back. After storing, run `status` to verify login works.

## Workflow
1) Run the punch script (headless by default):

```bash
node {baseDir}/scripts/punchclock.mjs --action <action>
```

Optional flags:
- `--headless 0` for debugging
- `--outDir <path>` to control screenshot output

2) Parse stdout JSON.
- On success: read `performed`, `screenshotPath`, and (optionally) pull key fields from `snippet`.
- On failure: report `error` and do not claim the punch succeeded.

3) Reply to the requesting channel with:
- one-line confirmation (what was performed)
- effective status/time if present (best-effort)
- attach the screenshot at `screenshotPath`

4) If the user asks to clock in/out but they may already be in that state, prefer running `status` first or immediately after to confirm and avoid double-punch confusion.

## Credentials (macOS Keychain)
Do not store secrets in files or prompts. Use Keychain.

Preferred services (used by `setup.mjs`):
- Service `wpstime-punchclock.company` → secret = company/common id
- Service `wpstime-punchclock` → account = username, secret = password

Backward-compat (older OpenClaw setups):
- `openclaw.wpstime.company`
- `openclaw.wpstime`

If missing, the punch script throws an error. When that happens, guide the user to run:

```bash
cd {baseDir}/scripts
node ./setup.mjs
```

Then retry the requested action.

## Reference
If you need the longer operational runbook, read:
- `references/PUNCHCLOCK_RUNBOOK.md`

## [Additional Markdown]

### references/PUNCHCLOCK_RUNBOOK.md

# Punchclock (WPS Time / NetTime) — Runbook

## Goal
A user can ask Steward to:
- Clock In
- Clock Out
- Start Break
- End Break
- Start Lunch
- End Lunch
- Check status

Steward should:
1) Open an OpenClaw-managed **isolated browser** (profile `openclaw`).
2) Navigate to WPS Time / NetTime.
3) Login using **macOS Keychain** credentials (do not prompt user).
4) Perform the requested action (select the Action dropdown + click Punch).
5) Read resulting status/time from page.
6) Take screenshot.
7) Reply with screenshot + brief summary.
8) Close the browser/tab.

## Site
- Login URL: http://www.wpstime.com/NetTime/Login.asp

## Known page actions
Action dropdown options observed:
- Clock In
- Clock Out
- Start Break
- Start Lunch
- Transfer

(Punch button submits the selected action.)

## Credentials
Stored in macOS Keychain.

Preferred services:
- `wpstime-punchclock`
- `wpstime-punchclock.company`

Backward-compat services (older OpenClaw setups):
- `openclaw.wpstime`
- `openclaw.wpstime.company`

## Browser popups to avoid
In the isolated browser, disable password prompts/warnings:
- `chrome://settings/security` → disable "Warn you if a password was compromised…"
- `chrome://password-manager/settings` → disable "Offer to save passwords…" and "Sign in automatically"

## Operational requirements
- Mac must be awake and online.
- If the site introduces CAPTCHA/2FA, fully unattended flow will break.

## Suggested phrases
- setup punchclock / configure punchclock
- clock in / clock out
- start break / end break
- start lunch / end lunch
- status / check status


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dxh141130",
  "slug": "wps-punchclock",
  "displayName": "dxh141130",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770354952138,
    "commit": "https://github.com/openclaw/skills/commit/147f38c11cc09bf453d021a0a9a7196de751b30d"
  },
  "history": []
}
```

### scripts/punchclock.mjs

```
#!/usr/bin/env node
import { chromium } from 'playwright';
import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
import fs from 'node:fs/promises';
import path from 'node:path';

const execFileAsync = promisify(execFile);

const LOGIN_URL = 'http://www.wpstime.com/NetTime/Login.asp';

// Preferred keychain service names for this distributable skill.
// Keep backward-compat fallback to the older OpenClaw-specific names.
const KC = {
  company: ['wpstime-punchclock.company', 'openclaw.wpstime.company'],
  account: ['wpstime-punchclock', 'openclaw.wpstime']
};

function arg(name, def = undefined) {
  const idx = process.argv.indexOf(`--${name}`);
  if (idx !== -1 && process.argv[idx + 1]) return process.argv[idx + 1];
  return def;
}

async function keychainGet(service) {
  try {
    const { stdout } = await execFileAsync('security', ['find-generic-password', '-s', service, '-w'], { maxBuffer: 1024 * 1024 });
    return stdout.trim();
  } catch {
    return '';
  }
}

async function keychainGetAccount(service) {
  try {
    const { stdout } = await execFileAsync('security', ['find-generic-password', '-s', service], { maxBuffer: 1024 * 1024 });
    const line = stdout.split('\n').find(l => l.includes('"acct"<blob>='));
    if (!line) return '';
    const m = line.match(/"acct"<blob>="(.*)"/);
    return (m?.[1] ?? '').trim();
  } catch {
    return '';
  }
}

async function ensureDir(p) {
  await fs.mkdir(p, { recursive: true });
}

async function run() {
  const action = arg('action', 'status');
  const outDir = arg('outDir', path.resolve(process.cwd(), 'out/punchclock'));
  const headless = arg('headless', '1') !== '0';

  await ensureDir(outDir);

  // Credentials are stored in macOS Keychain.
  // Preferred service names for this skill:
  // - wpstime-punchclock.company → secret = company/common id
  // - wpstime-punchclock         → account = username, secret = password
  // Backward compatibility: also accept openclaw.wpstime.company / openclaw.wpstime.

  const firstNonEmpty = async (services, getter) => {
    for (const s of services) {
      const v = await getter(s);
      if (v) return v;
    }
    return '';
  };

  const companyId = await firstNonEmpty(KC.company, keychainGet);
  const username = await firstNonEmpty(KC.account, keychainGetAccount);
  const password = await firstNonEmpty(KC.account, keychainGet);

  if (!companyId || !username || !password) {
    throw new Error(
      'Missing Keychain credentials. Run the setup script first:\n' +
      '  node ./setup.mjs\n\n' +
      'Expected Keychain services (preferred):\n' +
      '  - wpstime-punchclock.company (secret=company id)\n' +
      '  - wpstime-punchclock (account=username, secret=password)\n\n' +
      'Backward-compat also accepts:\n' +
      '  - openclaw.wpstime.company\n' +
      '  - openclaw.wpstime'
    );
  }

  const browser = await chromium.launch({ headless });
  const context = await browser.newContext({ viewport: { width: 1100, height: 800 } });
  const page = await context.newPage();

  const ts = new Date().toISOString().replace(/[:.]/g, '-');
  const screenshotPath = path.join(outDir, `punchclock-${action}-${ts}.png`);

  try {
    await page.goto(LOGIN_URL, { waitUntil: 'domcontentloaded', timeout: 60000 });

    // Login page fields
    await page.locator('input[name="txtLoginAlias"]').fill(companyId);
    await page.locator('input[name="txtLoginUserID"]').fill(username);
    await page.locator('input[name="txtLoginPassword"]').fill(password);
    await Promise.all([
      page.waitForNavigation({ waitUntil: 'domcontentloaded', timeout: 60000 }).catch(() => null),
      page.locator('input[name="inpLogin"]').click()
    ]);

    // After login: find action dropdown and punch button.
    // The site historically uses a select for actions and a Punch submit.
    const actionSelect = page.locator('select').first();
    await actionSelect.waitFor({ timeout: 60000 });

    // Try to locate Punch button (NETtime uses an input[type=button] with id/name btnPunch, value often has spaces)
    const punchButton = page.locator('#btnPunch, input[name="btnPunch"], input[id="btnPunch"], input[value*="Punch"], button:has-text("Punch")').first();

    // Extract visible status text for reporting
    const statusText = await page.evaluate(() => {
      const body = document.body;
      const txt = (body?.innerText ?? '').replace(/\s+/g, ' ').trim();
      // Keep it short-ish
      return txt.slice(0, 1200);
    });

    const doPunch = async (label) => {
      // Select option by label (best effort)
      const option = page.locator('select option', { hasText: label }).first();
      if ((await option.count()) === 0) throw new Error(`Action option not found: ${label}`);
      const value = await option.getAttribute('value');
      if (value == null) throw new Error(`Action option has no value: ${label}`);
      await actionSelect.selectOption(value);
      await punchButton.waitFor({ timeout: 10000 });
      await punchButton.click();
      // Some pages submit without navigation; wait a moment for UI to update.
      await page.waitForTimeout(1500);
    };

    let performed = 'status';
    if (action === 'start-break') {
      await doPunch('Start Break');
      performed = 'Start Break';
    } else if (action === 'end-break') {
      // Many setups use Clock In as end break.
      await doPunch('Clock In');
      performed = 'Clock In (end break)';
    } else if (action === 'start-lunch') {
      await doPunch('Start Lunch');
      performed = 'Start Lunch';
    } else if (action === 'end-lunch') {
      await doPunch('Clock In');
      performed = 'Clock In (end lunch)';
    } else if (action === 'clock-in') {
      await doPunch('Clock In');
      performed = 'Clock In';
    } else if (action === 'clock-out') {
      await doPunch('Clock Out');
      performed = 'Clock Out';
    }

    await page.screenshot({ path: screenshotPath, fullPage: true });

    const statusTextAfter = await page.evaluate(() => {
      const body = document.body;
      const txt = (body?.innerText ?? '').replace(/\s+/g, ' ').trim();
      return txt.slice(0, 2000);
    });

    // Output a JSON blob for upstream tooling (no secrets)
    const result = {
      ok: true,
      actionRequested: action,
      performed,
      screenshotPath,
      snippet: statusTextAfter
    };

    process.stdout.write(JSON.stringify(result, null, 2));
  } finally {
    await context.close().catch(() => {});
    await browser.close().catch(() => {});
  }
}

run().catch((err) => {
  const out = { ok: false, error: String(err?.message ?? err) };
  process.stdout.write(JSON.stringify(out, null, 2));
  process.exitCode = 1;
});
```

### scripts/setup.mjs

```
#!/usr/bin/env node
/**
 * Interactive first-time setup.
 * Stores WPS Time / NetTime credentials into macOS Keychain.
 *
 * Services used by this skill (preferred):
 * - wpstime-punchclock.company  (secret = company/common id)
 * - wpstime-punchclock          (account = username, secret = password)
 */
import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
import readline from 'node:readline';

const execFileAsync = promisify(execFile);

const SERVICES = {
  company: 'wpstime-punchclock.company',
  account: 'wpstime-punchclock'
};

function promptLine(question) {
  const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
  return new Promise((resolve) => {
    rl.question(question, (answer) => {
      rl.close();
      resolve((answer ?? '').trim());
    });
  });
}

async function promptHidden(question) {
  // Best-effort hidden input for passwords in a TTY.
  // Falls back to visible input if stdin isn't a TTY.
  if (!process.stdin.isTTY) {
    return await promptLine(question);
  }

  return await new Promise((resolve) => {
    const rl = readline.createInterface({ input: process.stdin, output: process.stdout, terminal: true });
    rl.stdoutMuted = true;

    rl._writeToOutput = function _writeToOutput(stringToWrite) {
      if (rl.stdoutMuted) {
        // Don’t echo typed chars; keep the prompt.
        if (stringToWrite.startsWith(question)) rl.output.write(stringToWrite);
        return;
      }
      rl.output.write(stringToWrite);
    };

    rl.question(question, (answer) => {
      rl.stdoutMuted = false;
      rl.close();
      resolve((answer ?? '').trim());
    });
  });
}

async function keychainUpsertCompany(companyId) {
  // Store as generic password; we keep account empty/constant.
  await execFileAsync('security', [
    'add-generic-password',
    '-U',
    '-s', SERVICES.company,
    '-a', 'company',
    '-w', companyId
  ]);
}

async function keychainUpsertAccount(username, password) {
  await execFileAsync('security', [
    'add-generic-password',
    '-U',
    '-s', SERVICES.account,
    '-a', username,
    '-w', password
  ]);
}

async function main() {
  console.log('WPS Time / NetTime — First-time setup (macOS Keychain)');
  console.log('This will store credentials locally in your Keychain (not in files).');
  console.log('');

  const companyId = await promptLine('Company ID (txtLoginAlias): ');
  const username = await promptLine('Username (txtLoginUserID): ');
  const password = await promptHidden('Password (txtLoginPassword): ');

  if (!companyId || !username || !password) {
    console.error('Error: companyId/username/password cannot be empty.');
    process.exitCode = 1;
    return;
  }

  await keychainUpsertCompany(companyId);
  await keychainUpsertAccount(username, password);

  console.log('');
  console.log('OK. Saved to Keychain services:');
  console.log(`- ${SERVICES.company}`);
  console.log(`- ${SERVICES.account} (account = ${username})`);
  console.log('');
  console.log('Next: run a status check:');
  console.log('  node ./scripts/punchclock.mjs --action status');
}

main().catch((err) => {
  console.error('Setup failed:', err?.message ?? String(err));
  process.exitCode = 1;
});
```

