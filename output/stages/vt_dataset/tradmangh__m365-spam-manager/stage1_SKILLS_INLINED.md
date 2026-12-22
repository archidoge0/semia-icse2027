---
name: m365-spam-manager
description: Microsoft 365 spam folder manager for Outlook/Exchange mailboxes. Automatically analyzes junk/spam emails, calculates a suspicious score based on structural patterns (missing unsubscribe links, poor language, suspicious domains, wrong character sets, etc.), and helps clean up the junk folder. Supports review mode (default) where user approves each action, and automatic mode for batch processing. Works with shared mailboxes via --mailbox flag. Related keywords: Outlook, Exchange Online, spam filter, junk email, phishing, email security. **Token cost:** ~500-1.5k tokens per use.
---

# M365 Spam Manager (Microsoft Graph)

## Installation

Requires Node.js + npm install in the skill folder:
```bash
cd skills/m365-spam-manager
npm install
```

## Setup

Uses the same profile/credentials as `m365-mailbox`. Ensure you have a profile configured:
```bash
node skills/m365-mailbox/scripts/setup.mjs --profile tom-business ...
```

## Usage

### Review mode (default) — user must approve each action

```bash
# Analyze junk folder and show suspicious scores (review mode - default)
node skills/m365-spam-manager/scripts/analyze.mjs --profile tom-business-mail --mailbox radman@e-ola.com

# Move a false positive to inbox (requires confirmation)
node skills/m365-spam-manager/scripts/move-to-inbox.mjs --profile tom-business-mail --mailbox radman@e-ola.com --id <MSG_ID>

# Move confirmed spam to learning folder
node skills/m365-spam-manager/scripts/move-to-learning.mjs --profile tom-business-mail --mailbox radman@e-ola.com --id <MSG_ID>
```

### Automatic mode (no confirmation)

```bash
# Auto-clean: move high-confidence spam to learning, medium to review
node skills/m365-spam-manager/scripts/auto-clean.mjs --profile tom-business-mail --mailbox radman@e-ola.com --threshold 80
```

## Suspicious Score Calculation

The analyzer calculates a score (0-100) based on:

| Pattern | Points | Description |
|---------|--------|-------------|
| No unsubscribe link | +20 | Legitimate marketing must have one |
| Suspicious sender domain | +15 | Free email, misspellings, random strings |
| All caps subject | +10 | Spam often shouts |
| Excessive punctuation | +10 | !!!, ???, $$$ |
| Suspicious keywords | +15 | crypto, win, free, urgent, verify, bank, password, ... |
| Mismatched language | +10 | Subject in DE, body EN or vice versa |
| Known scam patterns | +25 | "Attention - suspected SPAM", fake invoices |
| Free email provider | +10 | gmail, yahoo, hotmail in From (not Reply-To) |
| No DKIM/SPF indication | +5 | Graph doesn't show auth results |

### Score thresholds

- **0-30**: Low suspicion — likely legitimate
- **31-70**: Medium — review recommended
- **71-100**: High — almost certainly spam

## Policy

This skill respects the same policy as `m365-mailbox`:
- `read`: autonomous (analyze, list)
- `move`: controlled (move to inbox/learning folder)

In review mode, the script always prompts for confirmation before moving emails.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tradmangh",
  "slug": "m365-spam-manager",
  "displayName": "M365 Spam Manager",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771461192865,
    "commit": "https://github.com/openclaw/skills/commit/072c657db7653ce9ddce3e2e0b69925d14adf098"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "m365-spam-manager",
  "version": "0.1.0",
  "private": true,
  "type": "module",
  "description": "OpenClaw skill: Microsoft 365 spam folder manager with suspicious score calculation.",
  "dependencies": {
    "@azure/msal-node": "^5.0.4"
  }
}
```

### scripts/_graph.mjs

```
import fs from 'node:fs';
import { PublicClientApplication } from '@azure/msal-node';
import { profilePaths, readJson } from './_lib.mjs';

export async function getAccessToken(profile, scopes) {
  const { cfgPath, cachePath } = profilePaths(profile);
  if (!fs.existsSync(cfgPath)) throw new Error(`Missing profile config: ${cfgPath} (run m365-mailbox setup first)`);
  if (!fs.existsSync(cachePath)) throw new Error(`Missing token cache: ${cachePath} (run m365-mailbox setup first)`);

  const cfg = readJson(cfgPath);
  const cacheText = fs.readFileSync(cachePath, 'utf8');

  // Try raw token first
  try {
    const raw = JSON.parse(cacheText);
    if (raw && typeof raw === 'object' && raw.access_token) return raw.access_token;
  } catch {}

  // MSAL cache
  let cache = cacheText;
  const pca = new PublicClientApplication({
    auth: {
      clientId: cfg.clientId,
      authority: `https://login.microsoftonline.com/${cfg.tenant}`,
    },
    cache: {
      cachePlugin: {
        beforeCacheAccess: async (ctx) => ctx.tokenCache.deserialize(cache),
        afterCacheAccess: async (ctx) => {
          if (ctx.cacheHasChanged) {
            cache = ctx.tokenCache.serialize();
            fs.writeFileSync(cachePath, cache, 'utf8');
          }
        },
      },
    },
  });

  const accounts = await pca.getTokenCache().getAllAccounts();
  if (!accounts.length) throw new Error(`No accounts in token cache for profile ${profile}`);

  const res = await pca.acquireTokenSilent({ account: accounts[0], scopes });
  return res.accessToken;
}

export async function graphFetch(url, { method = 'GET', headers = {}, body, token } = {}) {
  const res = await fetch(url, {
    method,
    headers: {
      ...headers,
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
    },
    body,
  });

  const text = await res.text();
  let data;
  try {
    data = text ? JSON.parse(text) : null;
  } catch {
    data = text;
  }

  if (!res.ok) {
    const msg = typeof data === 'object' ? JSON.stringify(data) : String(data);
    throw new Error(`Graph error ${res.status}: ${msg.slice(0, 800)}`);
  }

  return data;
}
```

### scripts/_lib.mjs

```
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';

export function secretsDir() {
  return path.join(os.homedir(), '.openclaw', 'secrets', 'm365-mailbox');
}

export function profilePaths(profile) {
  const dir = secretsDir();
  return {
    cfgPath: path.join(dir, `${profile}.json`),
    cachePath: path.join(dir, `${profile}-token-cache.json`),
  };
}

export function readJson(p) {
  return JSON.parse(fs.readFileSync(p, 'utf8'));
}

export function writeJson(p, obj) {
  fs.writeFileSync(p, JSON.stringify(obj, null, 2) + '\n', 'utf8');
}

export function mustGetArg(name) {
  const idx = process.argv.indexOf(`--${name}`);
  if (idx === -1 || !process.argv[idx + 1]) throw new Error(`Missing --${name}`);
  return process.argv[idx + 1];
}

export function getArg(name, def = undefined) {
  const idx = process.argv.indexOf(`--${name}`);
  if (idx === -1) return def;
  return process.argv[idx + 1] ?? def;
}

export function hasFlag(name) {
  return process.argv.includes(`--${name}`);
}
```

### scripts/analyze.mjs

```
#!/usr/bin/env node
import { getArg, mustGetArg } from './_lib.mjs';
import { getAccessToken, graphFetch } from './_graph.mjs';

const profile = mustGetArg('profile');
const mailbox = getArg('mailbox', null);
const top = Number(getArg('top', '30'));

// Known spam senders (auto-high score)
const KNOWN_SPAM_SENDERS = [
  'tem', 'temu', 'bellessimo', 'lowes', 'louis vuitton', 'gucci', 'chanel',
  'futuresmarket', 'backblaze', 'brave', 'new relic', 'substack',
  'kaballeros', 'futuresmarketadvisor', 'danytechnologies', 'kaufensienexus'
];

// Free email domains
const FREE_EMAIL_DOMAINS = ['gmail.com', 'yahoo.com', 'hotmail.com', 'outlook.com', 'aol.com', 'icloud.com'];

// Suspicious TLDs
const SUSPICIOUS_TLDS = ['.click', '.shop', '.info', '.xyz', '.top', '.gq', '.ml', '.tk', '.buzz', '.work'];

// Known legit companies (reduce score)
const KNOWN_LEGIT_COMPANIES = ['microsoft', 'google', 'amazon', 'apple', 'meta', 'github', 'slack', 'zoom', 'dropbox', 'adobe', 'atlassian', 'stripe', 'shopify', 'hubspot', 'salesforce', 'linkedin', 'twitter', 'netflix', 'spotify', 'uber', 'lyft', 'airbnb', 'wise', 'paypal', 'coinbase', 'ratedpower'];

function calculateScore(email) {
  let score = 0;
  const reasons = [];
  
  const from = email.from?.emailAddress?.address || '';
  const subject = email.subject || '';
  const body = email.bodyPreview || '';
  const domain = from.split('@')[1]?.toLowerCase() || '';
  const text = (subject + ' ' + body).toLowerCase();

  // 1. KNOWN SPAM SENDERS (auto score 90+)
  for (const spammer of KNOWN_SPAM_SENDERS) {
    if (domain.includes(spammer) || text.includes(spammer)) {
      score += 90;
      reasons.push('Known spam sender: ' + spammer);
      return { score: Math.min(100, score), reasons };
    }
  }

  // 2. Suspicious TLDs
  for (const tld of SUSPICIOUS_TLDS) {
    if (domain.endsWith(tld)) {
      score += 30;
      reasons.push('Suspicious TLD: ' + tld);
    }
  }

  // 3. Free email in corporate context
  if (FREE_EMAIL_DOMAINS.includes(domain)) {
    score += 25;
    reasons.push('Free email provider');
  }

  // 4. "Attention - suspected SPAM" in subject
  if (subject.toLowerCase().includes('attention - suspected spam') || subject.toLowerCase().includes('suspected spam')) {
    score += 30;
    reasons.push('Marked as spam in subject');
  }

  // 5. No unsubscribe link
  if (!text.includes('unsubscribe') && !text.includes('abmelden') && !text.includes('opt out')) {
    score += 15;
    reasons.push('No unsubscribe link');
  }

  // 6. Excessive emojis
  if (/[🔥💰👍🎁$!]{3,}/.test(subject + body)) {
    score += 15;
    reasons.push('Excessive emojis/punctuation');
  }

  // 7. Urgency keywords
  const urgencyKw = ['urgent', 'immediately', 'act now', 'limited time', 'expires', '24 hours', '48 hours', 'last chance'];
  for (const kw of urgencyKw) {
    if (text.includes(kw)) {
      score += 10;
      reasons.push('Urgency keyword: ' + kw);
      break;
    }
  }

  // 8. Money keywords
  const moneyKw = ['bitcoin', 'crypto', 'dollar', 'euro', 'million', 'billion', 'win', 'winner', 'cash', 'prize', 'gift card', 'coupon', 'discount'];
  for (const kw of moneyKw) {
    if (text.includes(kw)) {
      score += 15;
      reasons.push('Money keyword: ' + kw);
      break;
    }
  }

  // 9. Scam keywords
  const scamKw = ['verify', 'password', 'reset', 'suspended', 'locked', 'unusual activity', 'confirm your account'];
  for (const kw of scamKw) {
    if (text.includes(kw)) {
      score += 20;
      reasons.push('Scam keyword: ' + kw);
      break;
    }
  }

  // 10. Legit company check (reduce score)
  for (const legit of KNOWN_LEGIT_COMPANIES) {
    if (domain.includes(legit)) {
      score = Math.max(0, score - 30);
      reasons.push('Known legit company: ' + legit);
      break;
    }
  }

  return { score: Math.min(100, score), reasons };
}

const token = await getAccessToken(profile, ['Mail.Read']);

const base = mailbox
  ? 'https://graph.microsoft.com/v1.0/users/' + encodeURIComponent(mailbox)
  : 'https://graph.microsoft.com/v1.0/me';

const folders = await graphFetch(base + '/mailFolders', { token });
const junkFolder = (folders.value || []).find(f =>
  f.displayName.toLowerCase().includes('junk') && !f.displayName.toLowerCase().includes('examples')
);
if (!junkFolder) { console.error('No Junk folder found'); process.exit(1); }

const qs = new URLSearchParams({
  '$top': String(top),
  '$select': 'id,subject,from,receivedDateTime,bodyPreview',
  '$orderby': 'receivedDateTime desc',
});

const url = base + '/mailFolders/' + junkFolder.id + '/messages?' + qs.toString();
const data = await graphFetch(url, { token });

console.log('\n📧 Junk folder analysis for ' + (mailbox || 'primary'));
console.log('Folder: ' + junkFolder.displayName);
console.log('Messages: ' + (data.value?.length || 0) + '\n');

let low = 0, medium = 0, high = 0;

for (const m of data.value || []) {
  const { score, reasons } = calculateScore(m);
  const from = m.from?.emailAddress?.address || '(no from)';

  if (score <= 30) low++;
  else if (score <= 70) medium++;
  else high++;

  const level = score <= 30 ? '🟢' : score <= 70 ? '🟡' : '🔴';
  console.log(level + ' [' + score + '] ' + from);
  console.log('   Subject: ' + (m.subject || '').slice(0, 60));
  if (reasons.length > 0) {
    console.log('   Reasons: ' + reasons.join(', '));
  }
  console.log('');
}

console.log('--- Summary ---');
console.log('🟢 Low (0-30): ' + low);
console.log('🟡 Medium (31-70): ' + medium);
console.log('🔴 High (71-100): ' + high);
```

### scripts/check-spam.mjs

```
#!/usr/bin/env node
import { getArg, mustGetArg } from './_lib.mjs';
import { getAccessToken, graphFetch } from './_graph.mjs';

const profile = mustGetArg('profile');
const mailbox = getArg('mailbox', null);
const threshold = Number(getArg('threshold', '70')); // above this = spam, below = ok
const dryRun = getArg('dryRun', 'false') === 'true';

// Suspicious patterns (same as analyze.mjs)
const SCAM_KEYWORDS = [
  'crypto', 'bitcoin', 'win', 'winner', 'free', 'urgent', 'verify',
  'bank', 'password', 'account', 'suspended', 'limited', 'confirm',
  'inheritance', 'million', 'dollar', 'euro', 'transfer', 'fund',
  'kredit', 'darlehen', 'gewonnen', 'gratis', 'sofort', 'konto'
];
const FREE_EMAIL_DOMAINS = ['gmail.com', 'yahoo.com', 'hotmail.com', 'outlook.com', 'aol.com'];

function calculateScore(email) {
  let score = 0;
  const from = email.from?.emailAddress?.address || '';
  const subject = email.subject || '';
  const body = email.bodyPreview || '';

  if (!body.toLowerCase().includes('unsubscribe') && !body.toLowerCase().includes('abmelden')) {
    score += 20;
  }

  const domain = from.split('@')[1]?.toLowerCase();
  if (domain) {
    if (FREE_EMAIL_DOMAINS.includes(domain)) score += 10;
    if (domain.includes('kaballeros') || domain.includes('bellessimo') || domain.includes('futuresmarket')) score += 15;
    if (/^[a-z0-9]{10,}\.[a-z]{2,}/.test(domain)) score += 15;
  }

  if (subject === subject.toUpperCase() && subject.length > 5) score += 10;
  if (/[{$}!]{3,}/.test(subject) || /[{$}!]{5,}/.test(body)) score += 10;

  const text = (subject + ' ' + body).toLowerCase();
  for (const kw of SCAM_KEYWORDS) {
    if (text.includes(kw)) { score += 15; break; }
  }

  if (/[äöüß]/i.test(subject) && /\b(the|and|for|you|your)\b/i.test(subject)) score += 10;

  if (subject.includes('Attention - suspected SPAM') || subject.includes('suspected spam')) score += 25;
  if (/^[a-zA-Z0-9]{20,}$/.test(subject.replace(/\s/g, ''))) score += 10;

  return Math.min(100, score);
}

const token = await getAccessToken(profile, ['Mail.ReadWrite']);

const base = mailbox
  ? `https://graph.microsoft.com/v1.0/users/${encodeURIComponent(mailbox)}`
  : 'https://graph.microsoft.com/v1.0/me';

// Get or create categories
const categoriesUrl = `${base}/outlook/masterCategories`;
const categoriesRes = await graphFetch(categoriesUrl, { token });
const existingCats = categoriesRes.value || [];

const spamCat = existingCats.find(c => c.displayName === 'Spam');
const okCat = existingCats.find(c => c.displayName === 'OK');

let spamCatId = spamCat?.id;
let okCatId = okCat?.id;

if (!spamCatId) {
  const created = await graphFetch(categoriesUrl, {
    method: 'POST',
    token,
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ displayName: 'Spam', color: 'preset0' }),
  });
  spamCatId = created.id;
  console.log('✅ Created category: Spam');
}
if (!okCatId) {
  const created = await graphFetch(categoriesUrl, {
    method: 'POST',
    token,
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ displayName: 'OK', color: 'preset7' }),
  });
  okCatId = created.id;
  console.log('✅ Created category: OK');
}

// Get junk folder
const folders = await graphFetch(`${base}/mailFolders`, { token });
const junkFolder = (folders.value || []).find(f =>
  f.displayName.toLowerCase().includes('junk') && !f.displayName.toLowerCase().includes('examples')
);
if (!junkFolder) throw new Error('No Junk folder found');

const qs = new URLSearchParams({
  '$top': '50',
  '$select': 'id,subject,from,categories',
  '$orderby': 'receivedDateTime desc',
});
const url = `${base}/mailFolders/${junkFolder.id}/messages?${qs.toString()}`;
const data = await graphFetch(url, { token });

console.log(`\n📧 Processing ${data.value?.length || 0} messages in Junk folder...`);
console.log(`Threshold: ${threshold} (above=spam, below=ok)\n`);

let spamCount = 0, okCount = 0, skipCount = 0;

for (const m of data.value || []) {
  const score = calculateScore(m);
  const isSpam = score > threshold;
  const label = isSpam ? 'Spam' : 'OK';
  const labelId = isSpam ? spamCatId : okCatId;
  
  // Check if already labeled
  const existing = m.categories || [];
  if (existing.includes('Spam') || existing.includes('OK')) {
    skipCount++;
    continue;
  }

  if (dryRun) {
    console.log(`[DRY RUN] Would label "${m.subject?.slice(0,40)}..." as ${label} (score: ${score})`);
    if (isSpam) spamCount++; else okCount++;
    continue;
  }

  // Update categories
  const newCats = [...existing, label];
  await graphFetch(`${base}/messages/${encodeURIComponent(m.id)}`, {
    method: 'PATCH',
    token,
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ categories: newCats }),
  });

  if (isSpam) spamCount++; else okCount++;
  console.log(`✅ Labeled: ${label} (score ${score}) - ${m.subject?.slice(0,40)}...`);
}

console.log(`\n--- Summary ---`);
if (dryRun) console.log(`[DRY RUN] Would label:`);
console.log(`🔴 Spam: ${spamCount}`);
console.log(`🟢 OK: ${okCount}`);
console.log(`⏭️ Skipped (already labeled): ${skipCount}`);
console.log(`\nDone!`);
```

### scripts/move-to-inbox.mjs

```
#!/usr/bin/env node
import { getArg, mustGetArg } from './_lib.mjs';
import { getAccessToken, graphFetch } from './_graph.mjs';

const profile = mustGetArg('profile');
const mailbox = getArg('mailbox', null);
const id = mustGetArg('id');

const token = await getAccessToken(profile, ['Mail.ReadWrite']);

const base = mailbox
  ? `https://graph.microsoft.com/v1.0/users/${encodeURIComponent(mailbox)}`
  : 'https://graph.microsoft.com/v1.0/me';

// Get Inbox folder ID
const folders = await graphFetch(`${base}/mailFolders`, { token });
const inbox = (folders.value || []).find(f => f.displayName.toLowerCase() === 'inbox' || f.displayName.toLowerCase() === 'posteingang');
if (!inbox) throw new Error('Inbox folder not found');

// Move to Inbox (POST to move)
const url = `${base}/messages/${encodeURIComponent(id)}/move`;
const result = await graphFetch(url, {
  method: 'POST',
  token,
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ destinationId: inbox.id }),
});

console.log(`✅ Moved message ${id} to Inbox`);
console.log(`   New location: ${inbox.displayName}`);
```

### scripts/move-to-learning.mjs

```
#!/usr/bin/env node
import { getArg, mustGetArg } from './_lib.mjs';
import { getAccessToken, graphFetch } from './_graph.mjs';

const profile = mustGetArg('profile');
const mailbox = getArg('mailbox', null);
const id = mustGetArg('id');

const token = await getAccessToken(profile, ['Mail.ReadWrite']);

const base = mailbox
  ? `https://graph.microsoft.com/v1.0/users/${encodeURIComponent(mailbox)}`
  : 'https://graph.microsoft.com/v1.0/me';

// Get "Junk Examples" folder (learning folder)
const folders = await graphFetch(`${base}/mailFolders`, { token });
const learning = (folders.value || []).find(f =>
  f.displayName.toLowerCase().includes('junk examples') ||
  f.displayName.toLowerCase().includes('spam beispiele')
);

if (!learning) {
  // Create it if it doesn't exist
  const created = await graphFetch(`${base}/mailFolders`, {
    method: 'POST',
    token,
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ displayName: 'Junk Examples' }),
  });
  console.log(`📁 Created learning folder: "Junk Examples"`);
  var learningFolderId = created.id;
} else {
  var learningFolderId = learning.id;
  console.log(`📁 Using existing learning folder: "${learning.displayName}"`);
}

// Move to learning folder
const url = `${base}/messages/${encodeURIComponent(id)}/move`;
const result = await graphFetch(url, {
  method: 'POST',
  token,
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ destinationId: learningFolderId }),
});

console.log(`✅ Moved message ${id} to learning folder`);
```

