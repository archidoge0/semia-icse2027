---
name: leak-check
description: Scan session logs for leaked credentials. Checks JSONL session files against known credential patterns and reports which AI provider received the data.
metadata: {"openclaw":{"emoji":"🔐","requires":{"bins":["node"]}}}
---

# Leak Check

Scan OpenClaw session JSONL files for leaked credentials. Reports which real AI provider (anthropic, openai, google, etc.) received the data, skipping internal delivery echoes.

## Quick Start

```bash
# Check for leaked credentials (default: discord format)
node scripts/leak-check.js

# JSON output
node scripts/leak-check.js --format json
```

## Configuration

Credentials to check are defined in `leak-check.json`. The script searches for this file in order:

1. **Skill directory** (`./leak-check.json`) — for backward compatibility
2. **`~/clawd/leak-check.json`** — recommended persistent location (survives skill updates via clawhub)

Since clawhub clears the skill directory on updates, place your config in `~/clawd/` to avoid losing it:

```bash
mkdir -p ~/clawd
cp leak-check.json ~/clawd/leak-check.json
```

You can also specify an explicit path with `--config`.

```json
[
  { "name": "Discord", "search": "abc*xyz" },
  { "name": "Postmark", "search": "k7Qm9x" }
]
```

**Important:** Do not store full credentials in this file. Use only a partial fragment — enough to uniquely identify the credential via a contains, begins-with, or ends-with match.

**Wildcard patterns:**
- `abc*` — starts with "abc"
- `*xyz` — ends with "xyz"
- `abc*xyz` — starts with "abc" AND ends with "xyz"
- `abc` (no asterisk) — contains "abc"
- `""` (empty) — skip this credential

## Options

- `--format <type>` — Output format: `discord` (default) or `json`
- `--config <path>` — Path to credential config file (default: `./leak-check.json`, then `~/clawd/leak-check.json`)
- `--help`, `-h` — Show help message

## Output

### Discord (Default)

```
🔐 **Credential Leak Check**

⚠️ **2 leaked credentials found**

**Discord Token**
• Session: `abc12345` | 2026-02-14 18:30 UTC | Provider: anthropic

**Postmark**
• Session: `def67890` | 2026-02-10 09:15 UTC | Provider: anthropic
```

Or if clean:

```
🔐 **Credential Leak Check**
✅ No leaked credentials found (checked 370 files, 7 credentials)
```

### Config Echoes

If the `leak-check.json` config file is read or discussed during an OpenClaw session, the credential patterns will appear in that session's JSONL log. The scanner detects this and reports these matches separately as **config echoes** rather than real leaks:

```
📋 **3 possible config echoes** (session contains leak-check config)

• **Discord**: 1 session
...

✅ No credential leaks beyond config echoes
```

Config echoes will continue to appear on every run until the session file is removed. To clear them, delete the session file from `~/.openclaw/agents/main/sessions/`:

```bash
rm ~/.openclaw/agents/main/sessions/<session-uuid>.jsonl
```

**Tip:** Avoid reading or referencing `leak-check.json` during an OpenClaw session. If it happens, note the session ID from the report and delete it.

### JSON

```json
{
  "leaks": [
    {
      "credential": "Discord Token",
      "session": "abc12345",
      "timestamp": "2026-02-14T18:30:00.000Z",
      "provider": "anthropic"
    }
  ],
  "configEchoes": [
    {
      "credential": "Gateway",
      "session": "b175e53c",
      "timestamp": "2026-02-19T18:00:30.067Z",
      "provider": "minimax-portal",
      "configEcho": true
    }
  ],
  "summary": {
    "filesScanned": 370,
    "credentialsChecked": 7,
    "leaksFound": 2,
    "configEchoesFound": 1
  }
}
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "khaney64",
  "slug": "leak-check",
  "displayName": "Leak Check",
  "latest": {
    "version": "0.1.4",
    "publishedAt": 1771605452163,
    "commit": "https://github.com/openclaw/skills/commit/0bd81b835b7e615a2be9c2cf78026fe86fb31534"
  },
  "history": [
    {
      "version": "0.1.3",
      "publishedAt": 1771554049272,
      "commit": "https://github.com/openclaw/skills/commit/f36e58598a47a3f23450fe44681408769414f115"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1771300823349,
      "commit": "https://github.com/openclaw/skills/commit/96d06eb1cd456e64862a58722fb9e42d95d98501"
    }
  ]
}
```

### scripts/leak-check.js

```javascript
#!/usr/bin/env node

const fs = require('fs');
const path = require('path');
const os = require('os');

const DEFAULT_SESSION_PATH = path.join(os.homedir(), '.openclaw', 'agents', 'main', 'sessions');
const CONFIG_FILENAME = 'leak-check.json';
const SKILL_ROOT_CONFIG = path.join(__dirname, '..', CONFIG_FILENAME);
const CLAWD_CONFIG = path.join(os.homedir(), 'clawd', CONFIG_FILENAME);

function resolveConfigPath() {
  // 1. Skill root (backward compat — may be wiped by clawhub updates)
  if (fs.existsSync(SKILL_ROOT_CONFIG)) return SKILL_ROOT_CONFIG;
  // 2. ~/clawd/ (persistent location)
  if (fs.existsSync(CLAWD_CONFIG)) return CLAWD_CONFIG;
  return null;
}

function parseArgs(argv) {
  const args = {
    format: 'discord',
    config: null,
    help: false
  };
  let i = 0;

  while (i < argv.length) {
    if (argv[i] === '--help' || argv[i] === '-h') {
      args.help = true;
    } else if (argv[i] === '--format' && i + 1 < argv.length) {
      args.format = argv[++i];
    } else if (argv[i] === '--config' && i + 1 < argv.length) {
      const val = argv[++i];
      args.config = val.startsWith('~/') ? path.join(os.homedir(), val.slice(2)) : val;
    }
    i++;
  }

  // If no --config given, resolve from default locations
  if (!args.config) {
    args.config = resolveConfigPath();
  }

  return args;
}

function printHelp() {
  console.log('Usage: node leak-check.js [options]');
  console.log('');
  console.log('Scan OpenClaw session logs for leaked credentials.');
  console.log('');
  console.log('Options:');
  console.log('  --format <type>    Output format: discord (default) or json');
  console.log('  --config <path>    Path to credential config file');
  console.log('                     Default: ./leak-check.json, then ~/clawd/leak-check.json');
  console.log('  --help, -h         Show this help message');
  console.log('');
  console.log('Examples:');
  console.log('  node leak-check.js                        # Discord format');
  console.log('  node leak-check.js --format json           # JSON output');
  console.log('  node leak-check.js --config /path/to.json  # Custom config');
}

function loadCredentials(configPath) {
  if (!configPath) {
    console.error(`Error: Config file not found. Place leak-check.json in the skill directory or ~/clawd/, or use --config.`);
    process.exit(1);
  }
  if (!fs.existsSync(configPath)) {
    console.error(`Error: Config file not found: ${configPath}`);
    process.exit(1);
  }

  const raw = JSON.parse(fs.readFileSync(configPath, 'utf-8'));
  // Filter out entries with empty search values
  return raw.filter(entry => entry.search && entry.search.trim() !== '');
}

function escapeRegex(str) {
  return str.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

function buildMatcher(search) {
  const hasAsterisk = search.includes('*');

  if (!hasAsterisk) {
    // Plain substring match
    return (text) => text.includes(search);
  }

  // Convert wildcard to regex where * matches non-whitespace/non-quote chars
  // Capped at 200 chars to avoid matching inside large base64 blobs
  const TOKEN_CHAR = '[^\\s"]{0,200}';
  const parts = search.split('*');
  const regexStr = parts.map(escapeRegex).join(TOKEN_CHAR);
  const regex = new RegExp(regexStr);
  return (text) => regex.test(text);
}

function findSessionFiles(dirPath) {
  const files = [];

  function walk(dir) {
    let entries;
    try {
      entries = fs.readdirSync(dir, { withFileTypes: true });
    } catch {
      return;
    }

    for (const entry of entries) {
      const fullPath = path.join(dir, entry.name);

      if (entry.isDirectory()) {
        walk(fullPath);
      } else if (entry.isFile() && entry.name.includes('.jsonl')) {
        // Catches .jsonl, .jsonl.deleted.*, .jsonl.reset.*
        files.push(fullPath);
      }
    }
  }

  walk(dirPath);
  return files;
}

function extractSessionGuid(filePath) {
  const basename = path.basename(filePath);
  // UUID is the part before .jsonl
  const match = basename.match(/^([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})/i);
  return match ? match[1] : basename.split('.')[0];
}

function isRealProvider(provider) {
  return provider && provider !== 'openclaw';
}

function buildConfigEchoPattern(searchValue) {
  // Build a regex that detects the config JSON definition of a credential
  // at any level of JSON escaping: "search": "VALUE", \"search\": \"VALUE\", etc.
  const escaped = escapeRegex(searchValue);
  return new RegExp(`\\\\*"search\\\\*"\\s*:\\s*\\\\*"${escaped}\\\\*"`);
}

function scanFile(filePath, credentials, matchers) {
  const content = fs.readFileSync(filePath, 'utf-8');
  const lines = content.split('\n');
  const sessionGuid = extractSessionGuid(filePath);

  // Determine which credentials have their config definition echoed in this file.
  // If the config JSON for a credential appears anywhere in the file, matches
  // are likely from the AI reading/discussing the config, not actual credential leaks.
  const configEchoPatterns = credentials.map(c => buildConfigEchoPattern(c.search));
  const isConfigEcho = credentials.map((_, i) => configEchoPatterns[i].test(content));

  // Track the last real provider/model seen in this file
  let lastRealProvider = 'unknown';
  let lastRealModel = 'unknown';

  // Track matches: Map<credName, { session, timestamp, provider }>
  const matches = new Map();

  for (const line of lines) {
    if (!line.trim()) continue;

    // Update provider tracking by parsing JSON for relevant lines
    // We check for provider-related keywords first to avoid parsing every line
    if (line.includes('"model_change"') || line.includes('"provider"')) {
      try {
        const record = JSON.parse(line);

        // model_change events
        if (record.type === 'model_change' && isRealProvider(record.provider)) {
          lastRealProvider = record.provider;
          if (record.model) lastRealModel = record.model;
        }

        // Cost-bearing message entries
        if (record.type === 'message' && record.message) {
          const msg = record.message;
          if (isRealProvider(msg.provider) && msg.usage?.cost?.total > 0) {
            lastRealProvider = msg.provider;
            if (msg.model) lastRealModel = msg.model;
          }
        }
      } catch {
        // Skip malformed lines
      }
    }

    // Check each credential pattern against raw line text
    for (let i = 0; i < credentials.length; i++) {
      const cred = credentials[i];
      if (matches.has(cred.name)) continue; // Already found in this file, skip

      if (matchers[i](line)) {
        // Match found — parse JSON to get details
        let timestamp = null;
        let provider = lastRealProvider;
        let model = lastRealModel;

        try {
          const record = JSON.parse(line);
          timestamp = record.timestamp || null;

          // If this line itself has a real provider, use it
          if (record.message && isRealProvider(record.message.provider) && record.message.provider !== 'openclaw') {
            provider = record.message.provider;
            if (record.message.model) model = record.message.model;
          }
        } catch {
          // If we can't parse, use tracked provider
        }

        matches.set(cred.name, {
          credential: cred.name,
          session: sessionGuid,
          timestamp: timestamp,
          provider: provider,
          model: model,
          configEcho: isConfigEcho[i]
        });
      }
    }
  }

  return Array.from(matches.values());
}

function formatLeakSection(lines, leaks, heading) {
  // Group by credential name
  const grouped = {};
  for (const leak of leaks) {
    if (!grouped[leak.credential]) grouped[leak.credential] = [];
    grouped[leak.credential].push(leak);
  }

  // Summary counts by credential name
  lines.push('');
  for (const [credName, entries] of Object.entries(grouped)) {
    lines.push(`• **${credName}**: ${entries.length} session${entries.length === 1 ? '' : 's'}`);
  }

  // Detail per credential
  for (const [credName, entries] of Object.entries(grouped)) {
    lines.push('');
    lines.push(`**${credName}**`);
    for (const entry of entries) {
      const shortSession = entry.session.slice(0, 8);
      const ts = entry.timestamp ? formatTimestamp(entry.timestamp) : 'unknown time';
      const modelInfo = entry.model && entry.model !== 'unknown' ? `${entry.provider}/${entry.model}` : entry.provider;
      lines.push(`• \`${shortSession}\` | ${ts} | ${modelInfo}`);
    }
  }
}

function formatDiscordOutput(leaks, filesScanned, credsChecked) {
  const lines = ['🔐 **Credential Leak Check**'];

  const realLeaks = leaks.filter(l => !l.configEcho);
  const configLeaks = leaks.filter(l => l.configEcho);

  if (realLeaks.length === 0 && configLeaks.length === 0) {
    lines.push(`✅ No leaked credentials found (checked ${filesScanned} files, ${credsChecked} credentials)`);
    return lines.join('\n');
  }

  if (realLeaks.length > 0) {
    lines.push('');
    lines.push(`⚠️ **${realLeaks.length} leaked credential${realLeaks.length === 1 ? '' : 's'} found**`);
    formatLeakSection(lines, realLeaks);
  }

  if (configLeaks.length > 0) {
    lines.push('');
    lines.push(`📋 **${configLeaks.length} possible config echo${configLeaks.length === 1 ? '' : 'es'}** (session contains leak-check config)`);
    formatLeakSection(lines, configLeaks);
  }

  if (realLeaks.length === 0) {
    lines.push('');
    lines.push(`✅ No credential leaks beyond config echoes`);
  }

  return lines.join('\n');
}

function formatTimestamp(ts) {
  try {
    const d = new Date(ts);
    const year = d.getUTCFullYear();
    const month = String(d.getUTCMonth() + 1).padStart(2, '0');
    const day = String(d.getUTCDate()).padStart(2, '0');
    const hours = String(d.getUTCHours()).padStart(2, '0');
    const minutes = String(d.getUTCMinutes()).padStart(2, '0');
    return `${year}-${month}-${day} ${hours}:${minutes} UTC`;
  } catch {
    return 'unknown time';
  }
}

function formatJsonOutput(leaks, filesScanned, credsChecked) {
  const realLeaks = leaks.filter(l => !l.configEcho);
  const configEchoes = leaks.filter(l => l.configEcho);
  return JSON.stringify({
    leaks: realLeaks,
    configEchoes: configEchoes,
    summary: {
      filesScanned: filesScanned,
      credentialsChecked: credsChecked,
      leaksFound: realLeaks.length,
      configEchoesFound: configEchoes.length
    }
  }, null, 2);
}

function main() {
  const args = parseArgs(process.argv.slice(2));

  if (args.help) {
    printHelp();
    process.exit(0);
  }

  const credentials = loadCredentials(args.config);

  if (credentials.length === 0) {
    if (args.format === 'json') {
      console.log(JSON.stringify({
        leaks: [],
        summary: { filesScanned: 0, credentialsChecked: 0, leaksFound: 0 },
        message: 'No credentials configured'
      }, null, 2));
    } else {
      console.log('🔐 **Credential Leak Check**');
      console.log('No credentials configured in leak-check.json');
    }
    return;
  }

  // Build matchers once
  const matchers = credentials.map(c => buildMatcher(c.search));

  if (!fs.existsSync(DEFAULT_SESSION_PATH)) {
    console.error(`Error: Session directory not found: ${DEFAULT_SESSION_PATH}`);
    process.exit(1);
  }

  const files = findSessionFiles(DEFAULT_SESSION_PATH);

  // Deduplicate: keep earliest occurrence per credential+session
  const leakMap = new Map(); // key: "credName|session"

  for (const file of files) {
    try {
      const fileLeaks = scanFile(file, credentials, matchers);
      for (const leak of fileLeaks) {
        const key = `${leak.credential}|${leak.session}`;
        if (!leakMap.has(key)) {
          leakMap.set(key, leak);
        } else {
          // Keep earliest timestamp
          const existing = leakMap.get(key);
          if (leak.timestamp && (!existing.timestamp || leak.timestamp < existing.timestamp)) {
            leakMap.set(key, leak);
          }
        }
      }
    } catch {
      // Skip files that can't be read
    }
  }

  const leaks = Array.from(leakMap.values());

  if (args.format === 'json') {
    console.log(formatJsonOutput(leaks, files.length, credentials.length));
  } else {
    console.log(formatDiscordOutput(leaks, files.length, credentials.length));
  }
}

main();
```

