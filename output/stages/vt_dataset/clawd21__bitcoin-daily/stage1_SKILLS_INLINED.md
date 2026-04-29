---
name: bitcoin-daily
description: Daily digest of the Bitcoin Development mailing list and Bitcoin Core commits. Use when asked about recent bitcoin-dev discussions, mailing list activity, Bitcoin Core code changes, or to set up daily summaries. Fetches threads from groups.google.com/g/bitcoindev and commits from github.com/bitcoin/bitcoin.
metadata: {"clawdbot":{"emoji":"📰"}}
---

# Bitcoin Dev Digest (📰)

![Bitcoin Daily](https://files.catbox.moe/v0zvnj.png)

Daily summary of bitcoindev mailing list + Bitcoin Core commits.

*Made in 🤠 Texas ❤️ [PlebLab](https://pleblab.dev)*

## Commands

Run via: `node ~/workspace/skills/bitcoin-daily/scripts/digest.js <command>`

| Command | Description |
|---------|-------------|
| `digest [YYYY-MM-DD]` | Fetch & summarize (default: yesterday) |
| `archive` | List all archived digests |
| `read <YYYY-MM-DD>` | Read a past summary |

## Output

The digest script fetches raw data. The agent then summarizes it for the user in this format:

**Mailing list:** Numbered list, each item with:
- **Bold title** — 1-2 sentence ELI10 explanation with a touch of dry humor
- Thread link

**Commits:** Bullet list of notable merges with PR links.

Keep summaries accessible — explain like the reader is smart but not a Bitcoin Core contributor. Dry humor welcome, not forced.

## Archive

Raw data archived to `~/workspace/bitcoin-dev-archive/YYYY-MM-DD/`:
- `mailing-list/*.json` — full thread content per topic
- `mailing-list/_index.json` — thread index
- `commits.json` — raw commit data
- `summary.md` — generated summary

## Daily Cron

Set up via Clawdbot cron to run every morning. The digest script fetches, archives, and outputs a summary that the agent then sends to the user.

## Sources

- Mailing list: https://groups.google.com/g/bitcoindev
- Bitcoin Core: https://github.com/bitcoin/bitcoin/commits/master/

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "clawd21",
  "slug": "bitcoin-daily",
  "displayName": "Bitcoin Daily",
  "latest": {
    "version": "1.3.2",
    "publishedAt": 1769729236075,
    "commit": "https://github.com/clawdbot/skills/commit/bf738c8aa203c74fdf2e33170be4cd3a721e01cf"
  },
  "history": [
    {
      "version": "1.5.0",
      "publishedAt": 1769760457589,
      "commit": "https://github.com/clawdbot/skills/commit/5766aa43ebf2b07b25fb11d356d334a66a2360c4"
    },
    {
      "version": "1.4.0",
      "publishedAt": 1769746321939,
      "commit": "https://github.com/clawdbot/skills/commit/4251656fa3820dc9e47f676c3e9fb510a3f008f2"
    },
    {
      "version": "1.3.2",
      "publishedAt": 1769729236075,
      "commit": "https://github.com/clawdbot/skills/commit/62dadde7ea5dbf360aeee88e2dab82980e7bbac8"
    },
    {
      "version": "1.2.1",
      "publishedAt": 1769716953380,
      "commit": "https://github.com/clawdbot/skills/commit/ba124605f33cb1bee281e0a0ca00a66c838b3dfd"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1769716282889,
      "commit": "https://github.com/clawdbot/skills/commit/6809a72f920f7d798c37c79f77e2f5655b80357a"
    }
  ]
}
```

### docs/marketing.html

```html
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');
  * { margin: 0; padding: 0; box-sizing: border-box; }
  html {
    background: transparent;
  }
  body {
    width: 1500px;
    height: 750px;
    background: #0b1929;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    color: #fff;
    display: flex;
    flex-direction: column;
    align-items: center;
    overflow: hidden;
    border-radius: 32px;
  }
  .header {
    display: flex;
    align-items: center;
    gap: 16px;
    margin-top: 24px;
    margin-bottom: 16px;
  }
  .logo-icon {
    width: 68px;
    height: 68px;
    border-radius: 14px;
    overflow: hidden;
    box-shadow: 0 4px 20px rgba(247, 147, 26, 0.3);
  }
  .logo-icon img { width: 100%; height: 100%; object-fit: cover; }
  .product-name { font-size: 46px; font-weight: 800; letter-spacing: -0.5px; }
  .tagline { font-size: 18px; color: #f7931a; font-weight: 500; margin-top: 2px; }
  .phones {
    display: flex;
    align-items: center;
    gap: 0;
    padding: 0 32px;
  }
  .phone-wrapper { display: flex; flex-direction: column; align-items: center; }
  .phone {
    width: 280px;
    height: 440px;
    border-radius: 20px;
    overflow: hidden;
    border: 2px solid #1e3348;
    box-shadow: 0 8px 40px rgba(0,0,0,0.4);
    background: #0e1621;
  }
  .phone img { width: 100%; height: 100%; object-fit: cover; object-position: top; }
  .phone-label { margin-top: 12px; font-size: 13px; font-weight: 700; letter-spacing: 2px; color: #f7931a; }
  .arrow { font-size: 28px; color: #3d6a94; margin: 0 20px; margin-bottom: 28px; }
  .features {
    display: flex;
    gap: 20px;
    padding-top: 12px;
    padding-bottom: 24px;
  }
  .feature {
    display: flex;
    align-items: center;
    gap: 8px;
    background: rgba(247, 147, 26, 0.08);
    border: 1px solid rgba(247, 147, 26, 0.2);
    border-radius: 24px;
    padding: 8px 18px;
    font-size: 14px;
    font-weight: 500;
    color: #f7931a;
  }
  .feature .emoji { font-size: 16px; }
</style>
</head>
<body>
  <div class="header">
    <div class="logo-icon"><img src="logo.png" alt="Bitcoin Daily"></div>
    <div class="header-text">
      <div class="product-name">Bitcoin Daily</div>
      <div class="tagline">Your morning bitcoin dev briefing.</div>
    </div>
  </div>
  <div class="phones">
    <div class="phone-wrapper">
      <div class="phone"><img src="01-commands.png" alt="Commands"></div>
      <div class="phone-label">1 · COMMANDS</div>
    </div>
    <div class="arrow">→</div>
    <div class="phone-wrapper">
      <div class="phone"><img src="02-digest.png" alt="Digest"></div>
      <div class="phone-label">2 · DAILY DIGEST</div>
    </div>
    <div class="arrow">→</div>
    <div class="phone-wrapper">
      <div class="phone"><img src="03-commits-archive.png" alt="Commits & Archive"></div>
      <div class="phone-label">3 · COMMITS + ARCHIVE</div>
    </div>
  </div>
  <div class="features">
    <div class="feature"><span class="emoji">📧</span> Mailing list digest</div>
    <div class="feature"><span class="emoji">💻</span> Bitcoin Core commits</div>
    <div class="feature"><span class="emoji">📁</span> Auto-archived</div>
    <div class="feature"><span class="emoji">⏰</span> Daily cron</div>
  </div>
</body>
</html>
```

### docs/screen1.html

```html
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body {
    width: 390px; height: 844px;
    background: #0e1621;
    font-family: -apple-system, 'SF Pro Text', 'Helvetica Neue', sans-serif;
    color: #fff; overflow: hidden;
  }
  .status-bar { display: flex; justify-content: space-between; align-items: center; padding: 14px 24px 0; font-size: 15px; font-weight: 600; }
  .status-icons { display: flex; gap: 5px; font-size: 13px; }
  .header { display: flex; align-items: center; justify-content: center; padding: 12px 16px; position: relative; }
  .header .back { position: absolute; left: 16px; color: #64b5f6; font-size: 15px; }
  .header .name { font-size: 17px; font-weight: 600; }
  .header .subtitle { font-size: 13px; color: #64b5f6; text-align: center; }
  .header-center { text-align: center; }
  .header .dots { position: absolute; right: 16px; color: #aaa; font-size: 20px; }
  .chat { padding: 12px; display: flex; flex-direction: column; gap: 8px; }
  .msg-out { align-self: flex-end; background: #2b5278; border-radius: 16px 16px 4px 16px; padding: 8px 14px; max-width: 75%; font-size: 15px; line-height: 1.4; }
  .msg-out .time { font-size: 11px; color: #7eb8e0; float: right; margin-left: 8px; margin-top: 4px; }
  .msg-in { align-self: flex-start; background: #182533; border-radius: 16px 16px 16px 4px; padding: 10px 14px; max-width: 85%; font-size: 15px; line-height: 1.5; }
  .msg-in .time { font-size: 11px; color: #6b8a9e; float: right; margin-left: 8px; margin-top: 4px; }
  .card { background: #1e2c3a; border-radius: 12px; padding: 14px; margin-top: 6px; }
  .card-title { font-size: 16px; font-weight: 700; margin-bottom: 10px; }
  .card-title .emoji { margin-right: 6px; }
  .cmd-table { font-family: 'SF Mono', 'Fira Code', monospace; font-size: 13px; line-height: 1.8; color: #b0bec5; }
  .cmd-name { color: #81d4fa; }
  .cmd-desc { color: #78909c; margin-left: 8px; }
  .card-footer { margin-top: 12px; font-size: 13px; color: #78909c; line-height: 1.5; }
  .highlight { color: #ffab40; }
  .input-bar { position: absolute; bottom: 0; left: 0; right: 0; display: flex; align-items: center; padding: 10px 12px 34px; gap: 10px; background: #0e1621; }
  .input-bar .field { flex: 1; background: #182533; border-radius: 20px; padding: 10px 16px; color: #6b8a9e; font-size: 15px; }
</style>
</head>
<body>
  <div class="status-bar"><span>9:41</span><div class="status-icons"><span>📶</span><span>📡</span><span>🔋</span></div></div>
  <div class="header"><span class="back">‹ Chats</span><div class="header-center"><div class="name">Clawd 📰</div><div class="subtitle">bot</div></div><span class="dots">•••</span></div>
  <div class="chat">
    <div class="msg-out">/bitcoin-daily<span class="time">10:15 ✓✓</span></div>
    <div class="msg-in">
      <div class="card">
        <div class="card-title"><span class="emoji">📰</span> Bitcoin Dev Digest</div>
        <div class="cmd-table">
          <div><span class="cmd-name">digest [date]</span><span class="cmd-desc">Today's summary</span></div>
          <div><span class="cmd-name">archive</span><span class="cmd-desc">Past digests</span></div>
          <div><span class="cmd-name">read &lt;date&gt;</span><span class="cmd-desc">Read a past day</span></div>
        </div>
        <div class="card-footer">Daily mailing list threads + Bitcoin Core commits.<br>Sources: <span class="highlight">bitcoindev</span> mailing list,<br><span class="highlight">bitcoin/bitcoin</span> GitHub.</div>
      </div>
      <span class="time">10:15</span>
    </div>
  </div>
  <div class="input-bar"><span>📎</span><div class="field">Message</div><span>🎙</span></div>
</body>
</html>
```

### docs/screen2.html

```html
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body {
    width: 390px; height: 844px;
    background: #0e1621;
    font-family: -apple-system, 'SF Pro Text', 'Helvetica Neue', sans-serif;
    color: #fff; overflow: hidden;
  }
  .status-bar { display: flex; justify-content: space-between; align-items: center; padding: 14px 24px 0; font-size: 15px; font-weight: 600; }
  .status-icons { display: flex; gap: 5px; font-size: 13px; }
  .header { display: flex; align-items: center; justify-content: center; padding: 12px 16px; position: relative; }
  .header .back { position: absolute; left: 16px; color: #64b5f6; font-size: 15px; }
  .header .name { font-size: 17px; font-weight: 600; }
  .header .subtitle { font-size: 13px; color: #64b5f6; }
  .header-center { text-align: center; }
  .header .dots { position: absolute; right: 16px; color: #aaa; font-size: 20px; }
  .chat { padding: 12px; display: flex; flex-direction: column; gap: 8px; }
  .msg-out { align-self: flex-end; background: #2b5278; border-radius: 16px 16px 4px 16px; padding: 8px 14px; max-width: 75%; font-size: 15px; line-height: 1.4; }
  .msg-out .time { font-size: 11px; color: #7eb8e0; float: right; margin-left: 8px; margin-top: 4px; }
  .msg-in { align-self: flex-start; background: #182533; border-radius: 16px 16px 16px 4px; padding: 10px 14px; max-width: 90%; font-size: 14.5px; line-height: 1.55; }
  .msg-in .time { font-size: 11px; color: #6b8a9e; float: right; margin-left: 8px; margin-top: 4px; }
  .section-title { font-size: 15px; font-weight: 700; color: #ffab40; margin-bottom: 10px; margin-top: 4px; }
  .thread-num { color: #ffab40; font-weight: 700; }
  .thread-title { font-weight: 700; color: #e0e0e0; }
  .thread-desc { color: #90a4ae; }
  .thread-link { color: #64b5f6; font-size: 13px; }
  .thread-item { margin-bottom: 12px; }
  .input-bar { position: absolute; bottom: 0; left: 0; right: 0; display: flex; align-items: center; padding: 10px 12px 34px; gap: 10px; background: #0e1621; }
  .input-bar .field { flex: 1; background: #182533; border-radius: 20px; padding: 10px 16px; color: #6b8a9e; font-size: 15px; }
</style>
</head>
<body>
  <div class="status-bar"><span>9:41</span><div class="status-icons"><span>📶</span><span>📡</span><span>🔋</span></div></div>
  <div class="header"><span class="back">‹ Chats</span><div class="header-center"><div class="name">Clawd 📰</div><div class="subtitle">bot</div></div><span class="dots">•••</span></div>
  <div class="chat">
    <div class="msg-out">give me today's bitcoin digest<span class="time">08:02 ✓✓</span></div>
    <div class="msg-in">
      <div class="section-title">📧 Mailing List — Jan 28</div>
      <div class="thread-item"><span class="thread-num">1.</span> <span class="thread-title">BIP-354: Block Withholding Resistance</span> — <span class="thread-desc">New proposal to make pool mining fair by hiding which share is the winning block. Like a sealed envelope for hash submissions.</span><br><span class="thread-link">→ groups.google.com/g/bitcoindev/c/...</span></div>
      <div class="thread-item"><span class="thread-num">2.</span> <span class="thread-title">OP_EXPIRE and Replacement Cycling</span> — <span class="thread-desc">Debate on whether time-locked opcodes could fix Lightning's replacement cycling attacks. Spoiler: it's complicated.</span><br><span class="thread-link">→ groups.google.com/g/bitcoindev/c/...</span></div>
      <div class="thread-item"><span class="thread-num">3.</span> <span class="thread-title">Cluster Mempool Progress Update</span> — <span class="thread-desc">The mempool refactor is chugging along. Better transaction ordering, fewer pinning attacks, happier miners.</span><br><span class="thread-link">→ groups.google.com/g/bitcoindev/c/...</span></div>
      <div class="thread-item"><span class="thread-num">4.</span> <span class="thread-title">Great Consensus Cleanup Revival</span> — <span class="thread-desc">Fixing 15-year-old quirks in Bitcoin's consensus rules. Better late than never?</span><br><span class="thread-link">→ groups.google.com/g/bitcoindev/c/...</span></div>
      <span class="time">08:03</span>
    </div>
  </div>
  <div class="input-bar"><span>📎</span><div class="field">Message</div><span>🎙</span></div>
</body>
</html>
```

### docs/screen3.html

```html
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body {
    width: 390px; height: 844px;
    background: #0e1621;
    font-family: -apple-system, 'SF Pro Text', 'Helvetica Neue', sans-serif;
    color: #fff; overflow: hidden;
  }
  .status-bar { display: flex; justify-content: space-between; align-items: center; padding: 14px 24px 0; font-size: 15px; font-weight: 600; }
  .status-icons { display: flex; gap: 5px; font-size: 13px; }
  .header { display: flex; align-items: center; justify-content: center; padding: 12px 16px; position: relative; }
  .header .back { position: absolute; left: 16px; color: #64b5f6; font-size: 15px; }
  .header .name { font-size: 17px; font-weight: 600; }
  .header .subtitle { font-size: 13px; color: #64b5f6; }
  .header-center { text-align: center; }
  .header .dots { position: absolute; right: 16px; color: #aaa; font-size: 20px; }
  .chat { padding: 12px; display: flex; flex-direction: column; gap: 8px; }
  .msg-in { align-self: flex-start; background: #182533; border-radius: 16px 16px 16px 4px; padding: 10px 14px; max-width: 90%; font-size: 14.5px; line-height: 1.55; }
  .msg-in .time { font-size: 11px; color: #6b8a9e; float: right; margin-left: 8px; margin-top: 4px; }
  .msg-out { align-self: flex-end; background: #2b5278; border-radius: 16px 16px 4px 16px; padding: 8px 14px; max-width: 75%; font-size: 15px; line-height: 1.4; }
  .msg-out .time { font-size: 11px; color: #7eb8e0; float: right; margin-left: 8px; margin-top: 4px; }
  .section-title { font-size: 15px; font-weight: 700; color: #ffab40; margin-bottom: 10px; margin-top: 4px; }
  .commit-item { margin-bottom: 10px; font-size: 14px; line-height: 1.5; }
  .commit-sha { color: #81d4fa; font-family: 'SF Mono', 'Fira Code', monospace; font-size: 12.5px; font-weight: 600; }
  .commit-author { color: #78909c; font-size: 12.5px; }
  .commit-msg { color: #cfd8dc; }
  .commit-pr { color: #ffab40; font-size: 13px; }
  .archive-card { background: #1e2c3a; border-radius: 12px; padding: 14px; margin-top: 8px; }
  .archive-title { font-weight: 700; font-size: 14px; color: #ffab40; margin-bottom: 10px; }
  .archive-row { display: flex; justify-content: space-between; align-items: center; padding: 7px 0; border-bottom: 1px solid #263545; font-size: 13px; gap: 8px; }
  .archive-row:last-child { border-bottom: none; }
  .archive-date { color: #81d4fa; font-family: 'SF Mono', monospace; }
  .archive-meta { color: #78909c; }
  .input-bar { position: absolute; bottom: 0; left: 0; right: 0; display: flex; align-items: center; padding: 10px 12px 34px; gap: 10px; background: #0e1621; }
  .input-bar .field { flex: 1; background: #182533; border-radius: 20px; padding: 10px 16px; color: #6b8a9e; font-size: 15px; }
</style>
</head>
<body>
  <div class="status-bar"><span>9:41</span><div class="status-icons"><span>📶</span><span>📡</span><span>🔋</span></div></div>
  <div class="header"><span class="back">‹ Chats</span><div class="header-center"><div class="name">Clawd 📰</div><div class="subtitle">bot</div></div><span class="dots">•••</span></div>
  <div class="chat">
    <div class="msg-in">
      <div class="section-title">💻 Bitcoin Core Commits</div>
      <div class="commit-item">• <span class="commit-sha">a3b8f21c</span> <span class="commit-author">(glozow)</span>:<br><span class="commit-msg">Merge #29242: cluster mempool linearization</span><br><span class="commit-pr">#29242</span></div>
      <div class="commit-item">• <span class="commit-sha">e71d02f9</span> <span class="commit-author">(fanquake)</span>:<br><span class="commit-msg">Merge #28950: kernel: Remove shutdown from kernel library</span><br><span class="commit-pr">#28950</span></div>
      <div class="commit-item">• <span class="commit-sha">7c4a289b</span> <span class="commit-author">(achow101)</span>:<br><span class="commit-msg">Merge #29277: wallet: fix coin selection for preset inputs</span><br><span class="commit-pr">#29277</span></div>
      <div class="commit-item">• <span class="commit-sha">d9e2a3f4</span> <span class="commit-author">(sipa)</span>:<br><span class="commit-msg">Merge #29301: net: improve eviction logic</span><br><span class="commit-pr">#29301</span></div>
      <span class="time">08:03</span>
    </div>
    <div class="msg-out">show me the archive<span class="time">08:05 ✓✓</span></div>
    <div class="msg-in">
      <div class="archive-card">
        <div class="archive-title">📁 Archive — 12 days</div>
        <div class="archive-row"><span class="archive-date">2026-01-28</span><span class="archive-meta">4 threads + 6 commits</span></div>
        <div class="archive-row"><span class="archive-date">2026-01-27</span><span class="archive-meta">3 threads + 4 commits</span></div>
        <div class="archive-row"><span class="archive-date">2026-01-26</span><span class="archive-meta">5 threads + 8 commits</span></div>
        <div class="archive-row"><span class="archive-date">2026-01-25</span><span class="archive-meta">2 threads + 3 commits</span></div>
        <div class="archive-row"><span class="archive-date">2026-01-24</span><span class="archive-meta">6 threads + 5 commits</span></div>
      </div>
      <span class="time">08:05</span>
    </div>
  </div>
  <div class="input-bar"><span>📎</span><div class="field">Message</div><span>🎙</span></div>
</body>
</html>
```

### scripts/digest.js

```javascript
#!/usr/bin/env node
/**
 * Bitcoin Dev Daily Digest
 * Fetches yesterday's bitcoindev mailing list posts + Bitcoin Core commits,
 * archives raw data, outputs a summary.
 */

const https = require('https');
const fs = require('fs');
const path = require('path');

const ARCHIVE_DIR = path.join(process.env.HOME, 'workspace', 'bitcoin-dev-archive');
const GROUPS_URL = 'https://groups.google.com/g/bitcoindev';
const GITHUB_API = 'https://api.github.com/repos/bitcoin/bitcoin/commits';

// ── Helpers ──

function fetch(url, headers = {}) {
  return new Promise((resolve, reject) => {
    const parsed = new URL(url);
    const options = {
      hostname: parsed.hostname,
      path: parsed.pathname + parsed.search,
      headers: {
        'User-Agent': 'BitcoinDevDigest/1.0',
        'Accept': 'text/html,application/json',
        ...headers
      }
    };
    https.get(options, (res) => {
      // Follow redirects
      if (res.statusCode >= 300 && res.statusCode < 400 && res.headers.location) {
        return fetch(res.headers.location, headers).then(resolve).catch(reject);
      }
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => resolve({ status: res.statusCode, data }));
    }).on('error', reject);
  });
}

function ensureDir(dir) {
  if (!fs.existsSync(dir)) fs.mkdirSync(dir, { recursive: true });
}

function getYesterday() {
  const d = new Date();
  d.setDate(d.getDate() - 1);
  return d;
}

function formatDate(d) {
  return d.toISOString().split('T')[0];
}

// ── Mailing List ──

async function fetchMailingList() {
  // Use clawdbot's web_fetch which handles JS-rendered pages better
  try {
    const { execSync } = require('child_process');
    const raw = execSync(
      `node -e "
        const https = require('https');
        const url = 'https://groups.google.com/g/bitcoindev';
        https.get(url, {headers:{'User-Agent':'Mozilla/5.0'}}, res => {
          let d=''; res.on('data',c=>d+=c); res.on('end',()=>console.log(d));
        });
      "`,
      { encoding: 'utf8', timeout: 15000, maxBuffer: 1024 * 1024 }
    );

    const threads = [];
    const linkRegex = /\/g\/bitcoindev\/c\/([A-Za-z0-9_-]+)/g;
    let match;
    const seen = new Set();

    while ((match = linkRegex.exec(raw)) !== null) {
      const threadId = match[1];
      if (seen.has(threadId)) continue;
      seen.add(threadId);
      threads.push({
        id: threadId,
        url: `https://groups.google.com/g/bitcoindev/c/${threadId}`
      });
    }

    // Also try the gnusha.org public-inbox mirror which is plaintext
    if (threads.length === 0) {
      console.log('  Trying gnusha.org mirror...');
      const mirrorRes = await fetch('https://gnusha.org/pi/bitcoindev/');
      if (mirrorRes.status === 200) {
        const mirrorLinks = /href="([^"]+)"/g;
        while ((match = mirrorLinks.exec(mirrorRes.data)) !== null) {
          const href = match[1];
          if (href.includes('@') && !href.startsWith('http')) {
            threads.push({
              id: href.replace(/\//g, ''),
              url: `https://gnusha.org/pi/bitcoindev/${href}`
            });
          }
        }
      }
    }

    return threads;
  } catch (e) {
    console.error(`⚠️ Mailing list fetch error: ${e.message}`);
    return [];
  }
}

async function fetchThread(thread) {
  try {
    const res = await fetch(thread.url);
    if (res.status !== 200) return null;

    // Extract readable text content — strip HTML + Google Groups chrome
    let text = res.data
      .replace(/<script[^>]*>[\s\S]*?<\/script>/gi, '')
      .replace(/<style[^>]*>[\s\S]*?<\/style>/gi, '')
      .replace(/<br\s*\/?>/gi, '\n')
      .replace(/<\/p>/gi, '\n\n')
      .replace(/<\/div>/gi, '\n')
      .replace(/<[^>]+>/g, ' ')
      .replace(/&nbsp;/g, ' ')
      .replace(/&amp;/g, '&')
      .replace(/&lt;/g, '<')
      .replace(/&gt;/g, '>')
      .replace(/&quot;/g, '"')
      .replace(/&#39;/g, "'")
      .replace(/&#x[0-9A-Fa-f]+;/g, '')
      .replace(/\n{3,}/g, '\n\n')
      .replace(/ {2,}/g, ' ')
      .trim();

    // Strip Google Groups UI boilerplate
    const boilerplate = [
      /Groups\s+Groups\s+Conversations.*?Sign in/gs,
      /Bitcoin Development Mailing List\s+Conversations\s+About/g,
      /Privacy.*?Terms/g,
      /Skip to first unread message/g,
      /Reply to author.*?Sign in to reply to author/g,
      /Forward\s+Sign in to forward/g,
      /Delete\s+You do not have permission.*?this group/g,
      /Copy link\s+Report message\s+Show original message/g,
      /Either email addresses are anonymous.*?original message/g,
      /Sign in to reply.*?to author/g,
      /unread,/g,
    ];
    for (const pat of boilerplate) {
      text = text.replace(pat, '');
    }
    text = text.replace(/\n{3,}/g, '\n\n').replace(/ {2,}/g, ' ').trim();

    // Extract title
    const titleMatch = res.data.match(/<title[^>]*>([^<]+)<\/title>/i);
    const title = titleMatch ? titleMatch[1].replace(' - Google Groups', '').trim() : thread.id;

    // Extract dates mentioned
    const datePatterns = text.match(/(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{1,2}(?:,\s*\d{4})?/gi) || [];

    return {
      ...thread,
      title,
      content: text.substring(0, 50000), // Cap content size
      dates: datePatterns,
      fetchedAt: new Date().toISOString()
    };
  } catch (e) {
    console.error(`⚠️ Failed to fetch thread ${thread.id}: ${e.message}`);
    return null;
  }
}

// ── GitHub Commits ──

async function fetchCommits(since) {
  const sinceISO = new Date(since).toISOString();
  const url = `${GITHUB_API}?sha=master&per_page=30&since=${sinceISO}`;
  const res = await fetch(url, {
    'Accept': 'application/vnd.github+json'
  });

  if (res.status !== 200) {
    console.error(`❌ Failed to fetch commits (${res.status})`);
    return [];
  }

  try {
    const commits = JSON.parse(res.data);
    return commits.map(c => ({
      sha: c.sha.substring(0, 8),
      fullSha: c.sha,
      message: c.commit.message,
      summary: c.commit.message.split('\n')[0],
      author: c.commit.author.name,
      date: c.commit.author.date,
      url: c.html_url
    }));
  } catch (e) {
    console.error(`❌ Failed to parse commits: ${e.message}`);
    return [];
  }
}

// ── Archive ──

function archiveData(date, data) {
  const dateStr = formatDate(date);
  const dir = path.join(ARCHIVE_DIR, dateStr);
  ensureDir(dir);

  // Archive mailing list threads
  if (data.threads && data.threads.length > 0) {
    const mlDir = path.join(dir, 'mailing-list');
    ensureDir(mlDir);

    for (const thread of data.threads) {
      if (!thread) continue;
      const filename = `${thread.id}.json`;
      fs.writeFileSync(path.join(mlDir, filename), JSON.stringify(thread, null, 2));
    }

    // Index file
    fs.writeFileSync(path.join(mlDir, '_index.json'), JSON.stringify(
      data.threads.filter(Boolean).map(t => ({
        id: t.id, title: t.title, url: t.url
      })), null, 2
    ));
  }

  // Archive commits
  if (data.commits && data.commits.length > 0) {
    fs.writeFileSync(path.join(dir, 'commits.json'), JSON.stringify(data.commits, null, 2));
  }

  // Archive the summary itself
  if (data.summary) {
    fs.writeFileSync(path.join(dir, 'summary.md'), data.summary);
  }

  console.log(`📁 Archived to ${dir}`);
  return dir;
}

// ── Summary Generation ──

function generateSummary(date, threads, commits) {
  const dateStr = formatDate(date);
  const lines = [];

  lines.push(`# Bitcoin Dev Digest — ${dateStr}`);
  lines.push('');

  // Mailing list section
  lines.push('## 📧 Mailing List Activity');
  lines.push('');

  const validThreads = threads.filter(Boolean);
  if (validThreads.length === 0) {
    lines.push('No new threads detected.');
  } else {
    for (let i = 0; i < validThreads.length; i++) {
      const t = validThreads[i];
      // Clean preview: strip boilerplate, get first meaningful paragraph
      const preview = t.content
        .replace(/\s+/g, ' ')
        .substring(0, 500)
        .trim();
      lines.push(`${i + 1}. **${t.title}** — ${preview}...`);
      lines.push(`   [Thread](${t.url})`);
      lines.push('');
    }
  }

  // Commits section
  lines.push('## 💻 Bitcoin Core Commits (master)');
  lines.push('');

  if (commits.length === 0) {
    lines.push('No new commits.');
  } else {
    for (const c of commits) {
      // Extract PR number for link
      const prMatch = c.summary.match(/#(\d+)/);
      const prLink = prMatch ? `[#${prMatch[1]}](https://github.com/bitcoin/bitcoin/pull/${prMatch[1]})` : '';
      lines.push(`- **${c.sha}** (${c.author}): ${c.summary}${prLink ? ' — ' + prLink : ''}`);
    }
  }

  lines.push('');
  lines.push(`---`);
  lines.push(`_Generated ${new Date().toISOString()}_`);

  return lines.join('\n');
}

// ── Main ──

async function main() {
  const args = process.argv.slice(2);
  const command = args[0] || 'digest';

  switch (command) {
    case 'digest': {
      // Optional: pass a date like "2026-01-28"
      const targetDate = args[1] ? new Date(args[1] + 'T00:00:00') : getYesterday();
      const dateStr = formatDate(targetDate);

      console.log(`📰 Bitcoin Dev Digest for ${dateStr}`);
      console.log('='.repeat(40));

      // Fetch mailing list threads
      console.log('📧 Fetching mailing list...');
      const threadList = await fetchMailingList();
      console.log(`  Found ${threadList.length} threads on front page`);

      // Fetch each thread's content (limit to top 10 to avoid hammering)
      const threads = [];
      const fetchLimit = Math.min(threadList.length, 10);
      for (let i = 0; i < fetchLimit; i++) {
        process.stdout.write(`  Fetching ${i + 1}/${fetchLimit}...\r`);
        const thread = await fetchThread(threadList[i]);
        if (thread) threads.push(thread);
        // Be polite
        await new Promise(r => setTimeout(r, 500));
      }
      console.log(`  Fetched ${threads.length} threads`);

      // Fetch commits
      console.log('💻 Fetching Bitcoin Core commits...');
      const sinceDate = new Date(targetDate);
      sinceDate.setHours(0, 0, 0, 0);
      const commits = await fetchCommits(sinceDate);
      console.log(`  Found ${commits.length} commits`);

      // Generate summary
      const summary = generateSummary(targetDate, threads, commits);

      // Archive everything
      const archiveDir = archiveData(targetDate, { threads, commits, summary });

      console.log('');
      console.log(summary);

      return { threads, commits, summary, archiveDir };
    }

    case 'archive': {
      // List archived dates
      ensureDir(ARCHIVE_DIR);
      const dates = fs.readdirSync(ARCHIVE_DIR)
        .filter(d => /^\d{4}-\d{2}-\d{2}$/.test(d))
        .sort()
        .reverse();

      console.log(`📁 Archive (${dates.length} days)`);
      console.log('='.repeat(40));
      for (const d of dates) {
        const dir = path.join(ARCHIVE_DIR, d);
        const mlDir = path.join(dir, 'mailing-list');
        const threadCount = fs.existsSync(mlDir)
          ? fs.readdirSync(mlDir).filter(f => f.endsWith('.json') && !f.startsWith('_')).length
          : 0;
        const hasCommits = fs.existsSync(path.join(dir, 'commits.json'));
        console.log(`${d}: ${threadCount} threads${hasCommits ? ' + commits' : ''}`);
      }
      break;
    }

    case 'read': {
      // Read a specific day's summary
      const dateStr = args[1];
      if (!dateStr) {
        console.error('Usage: digest.js read <YYYY-MM-DD>');
        process.exit(1);
      }
      const summaryPath = path.join(ARCHIVE_DIR, dateStr, 'summary.md');
      if (!fs.existsSync(summaryPath)) {
        console.error(`❌ No archive for ${dateStr}`);
        process.exit(1);
      }
      console.log(fs.readFileSync(summaryPath, 'utf8'));
      break;
    }

    default:
      console.log(`
📰 Bitcoin Dev Daily Digest

Commands:
  digest [YYYY-MM-DD]    Fetch & summarize (default: yesterday)
  archive                List archived digests
  read <YYYY-MM-DD>      Read a past summary

Archive: ~/workspace/bitcoin-dev-archive/
`);
  }
}

main().catch(e => {
  console.error(`❌ ${e.message}`);
  process.exit(1);
});
```

