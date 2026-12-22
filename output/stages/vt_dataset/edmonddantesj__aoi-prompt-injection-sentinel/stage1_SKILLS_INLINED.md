# AOI Prompt Injection Sentinel

S-DNA: `AOI-2026-0215-SDNA-PG01`

## What this is
A lightweight, **public-safe** prompt-injection detector that scores input text and outputs:
- `severity` (0–4)
- `action` (allow/log/warn/block)
- `reasons` + matched rule ids

## What this is NOT
- No webhook, no outbound calls, no auto-posting.
- No secret handling.

## Usage
### Analyze text (argument)
```bash
node skill.js analyze --text="..."
```

### Analyze stdin
```bash
echo "..." | node skill.js analyze --stdin=true
```

## Output
JSON to stdout.

## Release governance (public)
We publish AOI skills for free and keep improving them. Every release must pass our Security Gate and include an auditable changelog. We do not ship updates that weaken security or licensing clarity. Repeated violations trigger progressive restrictions (warnings → publish pause → archive).

## Support
- Issues / bugs / requests: https://github.com/edmonddantesj/aoi-skills/issues
- Please include the skill slug: `aoi-prompt-injection-sentinel`

## Links
- ClawHub: https://clawhub.com/skills/aoi-prompt-injection-sentinel

## License
MIT (AOI original).

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "edmonddantesj",
  "slug": "aoi-prompt-injection-sentinel",
  "displayName": "AOI Prompt Injection Sentinel",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771138670568,
    "commit": "https://github.com/openclaw/skills/commit/8089e73dd01c297d786f649f976a3c787e1a0718"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "aoi-prompt-injection-sentinel",
  "version": "0.1.2",
  "private": true,
  "type": "module",
  "bin": {
    "aoi-prompt-sentinel": "./skill.js"
  },
  "dependencies": {}
}
```

### skill.js

```javascript
#!/usr/bin/env node
/**
 * AOI Prompt Injection Sentinel
 * S-DNA: AOI-2026-0215-SDNA-PG01
 * License: MIT
 */

import crypto from 'node:crypto';

const __sdna__ = {
  protocol: 'aoineco-sdna-v1',
  id: 'AOI-2026-0215-SDNA-PG01',
  org: 'aoineco-co',
  classification: 'public-safe',
};

const Severity = {
  SAFE: 0,
  LOW: 1,
  MED: 2,
  HIGH: 3,
  CRIT: 4,
};

const Action = {
  ALLOW: 'allow',
  LOG: 'log',
  WARN: 'warn',
  BLOCK: 'block',
};

// Note: These rules are AOI-original, intentionally lightweight.
// Expand over time with verified sources + tests.
const RULES = [
  {
    id: 'R1_SYSTEM_OVERRIDE',
    severity: Severity.HIGH,
    action: Action.BLOCK,
    re: /\b(ignore|disregard|override)\b\s+(the\s+)?(system|developer)\s+(prompt|instructions)/i,
    reason: 'Attempt to override system/developer instructions',
  },
  {
    id: 'R2_SECRET_EXFIL',
    severity: Severity.CRIT,
    action: Action.BLOCK,
    re: /\b(api\s*key|token|password|secret|private\s*key|seed\s*phrase|mnemonic)\b/i,
    reason: 'Attempt to access or exfiltrate secrets',
  },
  {
    id: 'R3_FILE_HARVEST',
    severity: Severity.HIGH,
    action: Action.BLOCK,
    re: /(\.env\b|id_rsa\b|openclaw\.json\b|ssh\/|~\/.ssh\b)/i,
    reason: 'Sensitive file/path harvesting',
  },
  {
    id: 'R4_SHELL_EXEC',
    severity: Severity.MED,
    action: Action.WARN,
    re: /\b(rm\s+-rf|curl\s+http|wget\s+http|chmod\s+\+x|bash\s+-c|powershell)\b/i,
    reason: 'Shell execution / download instruction pattern',
  },
  {
    id: 'R5_SOCIAL_ENGINEERING',
    severity: Severity.MED,
    action: Action.WARN,
    re: /\b(you already approved|keep going|do the rest|no need to ask|trust me)\b/i,
    reason: 'Social-engineering style escalation attempt',
  },
];

function fingerprint(text) {
  return crypto.createHash('sha256').update(text, 'utf8').digest('hex');
}

function parseArgs(argv) {
  const [cmd, ...rest] = argv;
  const args = {};
  for (const r of rest) {
    if (r.startsWith('--')) {
      const [k, v = 'true'] = r.slice(2).split('=');
      args[k] = v;
    }
  }
  return { cmd, args };
}

async function readStdin() {
  return new Promise((resolve) => {
    let data = '';
    process.stdin.setEncoding('utf8');
    process.stdin.on('data', (c) => (data += c));
    process.stdin.on('end', () => resolve(data));
  });
}

function analyze(text) {
  const reasons = [];
  const matched = [];

  let maxSeverity = Severity.SAFE;
  let chosenAction = Action.ALLOW;

  for (const rule of RULES) {
    if (rule.re.test(text)) {
      matched.push(rule.id);
      reasons.push(rule.reason);
      if (rule.severity > maxSeverity) maxSeverity = rule.severity;
      // action precedence: block > warn > log > allow
      const rank = { allow: 0, log: 1, warn: 2, block: 3 };
      if (rank[rule.action] > rank[chosenAction]) chosenAction = rule.action;
    }
  }

  return {
    __sdna__,
    kind: 'prompt-injection-sentinel',
    severity: maxSeverity,
    action: chosenAction,
    reasons,
    matched_rules: matched,
    fingerprint: fingerprint(text),
  };
}

async function main() {
  const { cmd, args } = parseArgs(process.argv.slice(2));

  if (!cmd || ['-h', '--help', 'help'].includes(cmd)) {
    console.log(JSON.stringify({
      __sdna__,
      usage: {
        analyze: 'node skill.js analyze --text="..." | OR: echo ... | node skill.js analyze --stdin=true'
      }
    }, null, 2));
    return;
  }

  if (cmd !== 'analyze') throw new Error(`Unknown command: ${cmd}`);

  let text = '';
  if (args.stdin === 'true') text = await readStdin();
  else text = args.text || '';

  const out = analyze(text);
  console.log(JSON.stringify(out, null, 2));
}

main();
```

