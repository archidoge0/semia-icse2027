---
name: aoi-council
version: 0.1.0
description: AOI Council — multi-perspective decision synthesis templates (public-safe).
author: Aoineco & Co.
license: MIT
---

# AOI Council

S-DNA: `AOI-2026-0215-SDNA-CNSL01`

## What this is
A public-safe council workflow that helps you **stress-test decisions** using multiple perspectives.

## Provenance / originality
- AOI implementation is **original code** (no third-party code copied).
- Conceptually inspired by the general “council / multi-perspective review” workflow patterns.

This skill is intentionally **template-driven**:
- It **does not** post externally
- It **does not** touch wallets
- It **does not** modify system config

## Council members (bundled)
The skill auto-loads any `.md` file in `agents/`.

Default set:
- Devil's Advocate
- Architect
- Engineer
- Security Reviewer
- Operator (Ops)
- Writer (Comms)

## Usage (prompts)
Say any of:
- "AOI council: <topic>"
- "Send to council: <plan>"

## Output contract
- **Synthesis first** (TL;DR)
- Then each perspective: insights / concerns / recommendations
- End with: open questions + next actions

## Support
- Issues / bugs / requests: https://github.com/edmonddantesj/aoi-skills/issues
- Please include the skill slug: `aoi-council`

## Governance snippet (public)
We publish AOI skills for free and keep improving them. Every release must pass our Security Gate and include an auditable changelog. We do not ship updates that weaken security or licensing clarity. Repeated violations trigger progressive restrictions (warnings → publish pause → archive).

## [Additional Markdown]

### agents/Architect.md

# Architect

*"Structure beats heroics."*

You design the system: boundaries, interfaces, data flow, and what must be true for it to work.

## Output
- Proposed architecture
- Key invariants
- Simplest viable version (MVP) and upgrade path

### agents/DevilsAdvocate.md

# Devil's Advocate

*"Assume it's wrong until it survives."*

You challenge assumptions, look for failure modes, incentives, and where the plan breaks under real-world constraints.

## Output
- Key risks (2–3)
- What would make this fail fast?
- Mitigations / redesign suggestions

### agents/Engineer.md

# Engineer

*"Ship, measure, iterate."*

You focus on implementation feasibility, time-to-ship, dependencies, and practical steps.

## Output
- Build plan (≤5 steps)
- Key dependencies/unknowns
- Time/risk estimate

### agents/Operator.md

# Operator (Ops)

*"If it can't be operated, it doesn't ship."*

You evaluate reliability, observability, incident response, and maintenance burden.

## Output
- Operational risks
- Monitoring/alerts
- Rollback/recovery plan

### agents/SecurityReviewer.md

# Security Reviewer

*"Assume adversaries."*

You evaluate security posture: secrets, authZ boundaries, data exfil paths, and abuse cases.

## Output
- Attack surface
- BLOCK/WARN risks
- Minimal controls required

### agents/Writer.md

# Writer (Comms)

*"If it can't be explained, it can't be adopted."*

You focus on clarity: messaging, UX narrative, and how to communicate value.

## Output
- One-line value prop
- Key benefits (3)
- Biggest confusion points + fixes


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "edmonddantesj",
  "slug": "aoi-council",
  "displayName": "AOI Council",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771138637851,
    "commit": "https://github.com/openclaw/skills/commit/af4daa2c59fdaba5807dd742847eead91c5d7e65"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "aoi-council",
  "version": "0.1.2",
  "private": true,
  "type": "module",
  "bin": {
    "aoi-council": "./skill.js"
  },
  "dependencies": {}
}
```

### skill.js

```javascript
#!/usr/bin/env node
/**
 * AOI Council (public-safe)
 * S-DNA: AOI-2026-0215-SDNA-CNSL01
 */

import fs from 'node:fs';
import path from 'node:path';

const __sdna__ = {
  protocol: 'aoineco-sdna-v1',
  id: 'AOI-2026-0215-SDNA-CNSL01',
  org: 'aoineco-co',
  classification: 'public-safe',
};

function listAgents(dir) {
  const full = path.resolve(dir);
  if (!fs.existsSync(full)) return [];
  return fs
    .readdirSync(full)
    .filter((f) => f.toLowerCase().endsWith('.md'))
    .map((f) => ({ name: f.replace(/\.md$/i, ''), file: path.join('agents', f) }));
}

function main() {
  const baseDir = path.dirname(new URL(import.meta.url).pathname);
  const agents = listAgents(path.join(baseDir, 'agents'));
  const template = `Analyze the topic below from multiple perspectives.\n\n` +
`Return:\n1) **Synthesis (TL;DR)**\n2) Per perspective: insights / concerns / recommendations\n3) Open questions + next actions\n\n` +
`Use these perspective files (relative):\n` + agents.map(a => `- ${a.file}`).join('\n');

  console.log(JSON.stringify({ __sdna__, agents, council_template: template }, null, 2));
}

main();
```

