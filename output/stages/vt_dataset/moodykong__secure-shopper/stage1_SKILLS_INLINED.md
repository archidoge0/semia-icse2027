---
name: secure-shopper
description: Asynchronous shopping research + checkout using secure-autofill (1Password-backed browser filling) with results recorded to workspace artifacts.
metadata:
  openclaw:
    emoji: "🛒"
---

# secure-shopper 🛒

Find items across one or more shopping sites, summarize candidates, and (optionally) place the order using **secure-autofill**.

This skill is **asynchronous**: spawn a sub-agent for browsing so the main chat stays responsive.

## Prerequisites

### Required skills / plugin

- The **secure-autofill** skill exists at: `~/.openclaw/skills/secure-autofill/`
- The secure-autofill plugin tools are available:
  - `vault_suggest`
  - `vault_fill`

### Inherit secure-autofill prerequisites

- A working non-headless Chrome (many shops block headless)
- Gateway environment has required env vars (per secure-autofill)

Concrete check:

```bash
command -v google-chrome || command -v google-chrome-stable
```

## Configuration (portable)

Skill-local config files:

- Example (shareable, do not edit): `~/.openclaw/skills/secure-shopper/config.json.example`
- Real (machine-specific, written by onboarding): `~/.openclaw/skills/secure-shopper/config.json`

Config keys:

- `goToSites[]`: list of default shopping sites (e.g. Amazon, Walmart)
- `location.zip` or `location.address`: used for shipping/availability context
- `preferences.priority`: one of:
  - `relevancy`
  - `cheaper`
  - `faster`
  - `reviews`
- `preferences.maxCandidatesPerSite`: cap per site (default 5)
- `preferences.safeBrowsing`: guardrails to avoid oversized pages / context overflow (applies to all sites)
  - `startFromSearch`: `true|false` (default true) — prefer a site’s search results page over the homepage/product pages
  - `maxCandidatesPerPass`: number (default 3) — extract a few items at a time (then paginate/scroll)
  - `snapshot`: limits for `browser.snapshot`
    - `compact`: boolean (default true)
    - `depth`: number (default 6)
    - `maxChars`: number (default 12000)
  - `fallback`: what to do on `context_length_exceeded`
    - `retryWithTighterSnapshot`: boolean (default true)
    - `switchToSearchUrl`: boolean (default true)

## Initialization / installation / onboarding

### Preferred (chat-first)

Ask Boss and then write `config.json`:

1) Go-to shopping website(s)
   - Examples: Amazon, Walmart, Target
   - Store into `goToSites[]`

2) Zip code OR proximity address
   - Store into `location.zip` and/or `location.address`

3) Preferences
   - Ask for priority: relevancy vs cheaper vs faster delivery vs higher review scores
   - Store into `preferences.priority` (+ optional notes)

After collecting answers, update the real config file.

Optional helper (terminal):

```bash
node ~/.openclaw/skills/secure-shopper/scripts/onboard.mjs \
  --sites 'Amazon=https://www.amazon.com|Walmart=https://www.walmart.com' \
  --zip 46202 \
  --priority cheaper
```

## How it works (agent behavior contract)

### 0) Require a shopping description

The user must provide a description of their shopping task.

- If they didn’t: **stop and ask for it**.

### 1) Honor runtime user prompts

Runtime user instructions (the user’s message for this run) override stored config.

Examples of runtime overrides:

- “Use Target instead of Amazon.”
- “Only show Prime-eligible.”
- “Budget under $50.”

### 2) Login via secure-autofill (skip if already logged in)

- Use the configured go-to sites, unless the runtime prompt specifies a site.
- If the site session appears already authenticated: skip login.
- Otherwise, use secure-autofill login flow:
  - `browser.snapshot` to get refs
  - `vault_suggest`/`vault_fill` to fill credentials

### 3) Make the browsing asynchronous

Immediately after accepting the task, respond with something like:

> I’m en route to the stores. I’ll notify you when I find the best matches.

Then spawn a sub-agent so the main session is not interrupted.

Implementation note:

- Use `sessions_spawn` with a task that includes the shopping description and any runtime overrides.

### 4) Browse + identify candidates

The sub-agent browses each chosen site, searches, filters, and identifies candidates that fit the user description.

#### Context-safe browsing (ALL shopping sites)

Many shopping sites can produce extremely large pages/snapshots. To avoid `context_length_exceeded` failures:

- Prefer starting from a **search results URL** (or the site’s search box) rather than the homepage.
- Use **small snapshots**:
  - `browser.snapshot(..., compact=true)`
  - keep `depth` modest (e.g., 4–8)
  - set `maxChars` and/or target a **specific container** when possible
- Extract **incrementally**:
  - grab top ~3 candidates, record them, then paginate/scroll and repeat until `maxCandidatesPerSite` is met
- If a snapshot still overflows:
  - retry with a tighter snapshot (smaller depth / smaller region)
  - switch to a search URL (`/search?q=...`) and re-extract
- Do not “reason through” massive dumps. If the page is huge, **reduce the page slice** first.

Record results to:

`/home/miles/.openclaw/workspace/artifacts/secure_shopping/{timestamp}_shopping_task.json`

JSON requirements:

- Record:
  - `userPrompt` (shopping description)
  - `startTime`
  - `endTime`
  - `phase` (required):
    - `candidates_found` | `awaiting_accept_deny` | `awaiting_checkout_confirm` | `ordered`
  - `candidates[]`
- Candidates for the same request must live under the same parent task.
- Each candidate must include:
  - `price` (string)
  - `reviewScore` (string/number)
  - `url`
  - `verdict` (short)
  - `status`: `pending` | `accepted` | `denied` | `shopped`

Suggested candidate shape:

```json
{
  "site": "Amazon",
  "title": "...",
  "price": "$39.99",
  "reviewScore": "4.6 (12,345)",
  "url": "https://...",
  "verdict": "Best value under $50; good reviews; ships tomorrow",
  "status": "pending"
}
```

Helper module (optional): `scripts/task_io.mjs`.

### 5) Notify user + REQUIRE accept/deny (hard gate)

When browsing is done, you must:

1) Set JSON `phase = "awaiting_accept_deny"`.
2) Translate the JSON into a human-friendly summary.
3) **In the same message, require an ACCEPT/DENY decision. Do not end the turn without the prompt.**

Mandatory message template (copy this structure):

- **Recommended pick:** <title> — <price> — <reviewScore> — <1-line why>
- **Other options:** (optional, 1–5 bullets)
- **Choose:** Reply with `A=accept/deny, B=accept/deny, ...` (or “Accept A” / “Deny B”).
- **Next step:** “If you accept one: do you want me to checkout, or stop at ready-to-buy?”

Hard rule:
- If you listed candidates/links but did not include an explicit **Choose (ACCEPT/DENY)** line, the output is invalid and must be rewritten before sending.

### 6) Apply accept/deny updates

Once the user replies:

- Update each candidate `status` to `accepted` or `denied`.
- Confirm the accepted candidate(s).
- Set JSON `phase`:
  - `awaiting_checkout_confirm` if at least one is accepted and checkout is not yet confirmed
  - keep `awaiting_accept_deny` if the user’s response is ambiguous / incomplete

### 7) Checkout (only after explicit confirmation)

Before you click any “Place order” / “Submit” equivalent:

- Ask for a clear confirmation like: **“Confirm checkout for A? (yes/no)”**
- Set JSON `phase = "awaiting_checkout_confirm"` until confirmed.

If the user confirms checkout:

- Navigate to the accepted candidate’s URL
- Add to cart / proceed to checkout
- Use **secure-autofill** to input payment/shipping info and submit

If secure-autofill reports an error:

- Do not guess.
- Pass the error back to the user.

### 8) Mark as shopped

If the order is successfully placed:

- update that candidate’s `status` to `shopped`
- set JSON `phase = "ordered"`

## Notes / guardrails

- Never paste secrets.
- Checkout flows often require MFA / SMS verification; ask the user when needed.
- Prefer fewer high-quality candidates over a long list.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "moodykong",
  "slug": "secure-shopper",
  "displayName": "Secure Shopper",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771740205148,
    "commit": "https://github.com/openclaw/skills/commit/d031881ce57851dc43bc0474d8c5cd7c8cfc6a97"
  },
  "history": []
}
```

### config.json

```json
{
  "goToSites": [
    {
      "name": "Amazon",
      "baseUrl": "https://www.amazon.com",
      "loginUrl": "",
      "enabled": true,
      "notes": ""
    }
  ],
  "location": {
    "zip": "46202",
    "address": ""
  },
  "preferences": {
    "priority": "relevancy",
    "maxCandidatesPerSite": 5,
    "safeBrowsing": {
      "startFromSearch": true,
      "maxCandidatesPerPass": 3,
      "snapshot": {
        "compact": true,
        "depth": 6,
        "maxChars": 12000
      },
      "fallback": {
        "retryWithTighterSnapshot": true,
        "switchToSearchUrl": true
      }
    },
    "notes": ""
  }
}
```

### scripts/onboard.mjs

```
#!/usr/bin/env node
import fs from 'node:fs/promises';
import path from 'node:path';

const SKILL_DIR = path.resolve(new URL('.', import.meta.url).pathname, '..');
const CONFIG_PATH = path.join(SKILL_DIR, 'config.json');

function usage(msg) {
  if (msg) console.error(msg);
  console.error(`\nUsage:
  node scripts/onboard.mjs \
    --sites 'Amazon=https://www.amazon.com|Walmart=https://www.walmart.com' \
    --zip 46202 \
    --address "optional" \
    --priority relevancy|cheaper|faster|reviews \
    --notes "optional"\n`);
  process.exit(2);
}

function parseArgs(argv) {
  const out = {};
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (!a.startsWith('--')) continue;
    const k = a.slice(2);
    const v = argv[i + 1];
    if (v == null || v.startsWith('--')) usage(`Missing value for --${k}`);
    out[k] = v;
    i++;
  }
  return out;
}

function parseSites(sitesStr) {
  if (!sitesStr) return [];
  // Format: Name=url|Name=url
  return sitesStr.split('|').map(pair => {
    const [name, baseUrl] = pair.split('=');
    if (!name || !baseUrl) throw new Error(`Bad --sites entry: ${pair}`);
    return {
      name: name.trim(),
      baseUrl: baseUrl.trim(),
      loginUrl: '',
      enabled: true,
      notes: ''
    };
  });
}

const args = parseArgs(process.argv.slice(2));

try {
  const existing = JSON.parse(await fs.readFile(CONFIG_PATH, 'utf8'));

  const goToSites = args.sites ? parseSites(args.sites) : existing.goToSites;
  const zip = args.zip ?? existing.location?.zip ?? '';
  const address = args.address ?? existing.location?.address ?? '';
  const priority = args.priority ?? existing.preferences?.priority ?? 'relevancy';
  const notes = args.notes ?? existing.preferences?.notes ?? '';

  const next = {
    goToSites,
    location: { zip, address },
    preferences: {
      priority,
      maxCandidatesPerSite: existing.preferences?.maxCandidatesPerSite ?? 5,
      notes
    }
  };

  await fs.writeFile(CONFIG_PATH, JSON.stringify(next, null, 2) + '\n', 'utf8');
  console.log(`Wrote ${CONFIG_PATH}`);
} catch (err) {
  console.error(err?.stack || String(err));
  process.exit(1);
}
```

### scripts/task_io.mjs

```
#!/usr/bin/env node
import fs from 'node:fs/promises';
import path from 'node:path';

const WORKSPACE = '/home/miles/.openclaw/workspace';
const ART_DIR = path.join(WORKSPACE, 'artifacts', 'secure_shopping');

export function timestampId(d = new Date()) {
  const pad = (n) => String(n).padStart(2, '0');
  return `${d.getFullYear()}${pad(d.getMonth()+1)}${pad(d.getDate())}_${pad(d.getHours())}${pad(d.getMinutes())}${pad(d.getSeconds())}`;
}

export async function writeNewTask({ userPrompt, sites = [], preferences = {} }) {
  if (!userPrompt || !String(userPrompt).trim()) throw new Error('userPrompt is required');
  await fs.mkdir(ART_DIR, { recursive: true });
  const id = timestampId();
  const file = path.join(ART_DIR, `${id}_shopping_task.json`);

  const payload = {
    schema: 'secure-shopper/v1',
    task: {
      id,
      userPrompt: String(userPrompt),
      startTime: new Date().toISOString(),
      endTime: null,
      preferences,
      sites,
      candidates: []
    }
  };

  await fs.writeFile(file, JSON.stringify(payload, null, 2) + '\n', 'utf8');
  return { file, payload };
}

export async function finalizeTask(file, candidates) {
  const raw = JSON.parse(await fs.readFile(file, 'utf8'));
  raw.task.endTime = new Date().toISOString();
  raw.task.candidates = candidates;
  await fs.writeFile(file, JSON.stringify(raw, null, 2) + '\n', 'utf8');
  return raw;
}

export async function updateCandidateStatus(file, url, status) {
  const raw = JSON.parse(await fs.readFile(file, 'utf8'));
  const cand = raw.task.candidates?.find(c => c.url === url);
  if (!cand) throw new Error(`Candidate not found for url: ${url}`);
  cand.status = status;
  await fs.writeFile(file, JSON.stringify(raw, null, 2) + '\n', 'utf8');
  return raw;
}

// CLI
if (import.meta.url === `file://${process.argv[1]}`) {
  const cmd = process.argv[2];
  const arg = (name) => {
    const i = process.argv.indexOf(`--${name}`);
    return i === -1 ? null : process.argv[i + 1];
  };

  try {
    if (cmd === 'new') {
      const userPrompt = arg('prompt');
      const { file } = await writeNewTask({ userPrompt });
      console.log(file);
    } else if (cmd === 'status') {
      const file = arg('file');
      const url = arg('url');
      const status = arg('status');
      if (!file || !url || !status) throw new Error('Need --file --url --status');
      await updateCandidateStatus(file, url, status);
      console.log('OK');
    } else {
      console.error('Commands: new, status');
      process.exit(2);
    }
  } catch (e) {
    console.error(e?.stack || String(e));
    process.exit(1);
  }
}
```

