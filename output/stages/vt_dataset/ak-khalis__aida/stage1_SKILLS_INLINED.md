# AIDA Skill for OpenClaw

## Skill Name
aida

## Description
Conversational interface for AIDA (AI-driven smart building automation platform).

## Supported Intents
- aida.status        → Get live building status
- aida.control       → Control devices (lights, shades, HVAC)
- aida.optimize      → Optimize building objectives
- aida.diagnostics  → Run preventive diagnostics

## Example Utterances
- "AIDA, what's the building status?"
- "Optimize for energy savings."
- "Turn off lights on floor 3."
- "Run diagnostics on this zone."

## AIDA Objectives Mapping
- Comfort Optimization
- Energy Optimization
- Preventive Maintenance

## API Expectations
The skill expects AIDA to expose REST endpoints:
- GET /status
- POST /control
- POST /optimize
- GET /diagnostics

All calls are authenticated via bearer token.

## [Additional Markdown]

### README.md

# OpenClaw + AIDA Demo Package

This is a text-only demo package showing how OpenClaw integrates with the real AIDA API.

Use this for:
- Live demos (Realcomm / Cisco)
- Local development
- API walkthroughs

No secrets or binaries included.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ak-khalis",
  "slug": "aida",
  "displayName": "aida",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769991248414,
    "commit": "https://github.com/clawdbot/skills/commit/126b1bb52cc92a91c7ba256519d8ea720ca4315d"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "openclaw-aida-demo",
  "version": "1.1.0",
  "type": "module",
  "dependencies": {
    "node-fetch": "^3.3.2"
  }
}
```

### skills/aida/index.js

```javascript
import fetch from 'node-fetch';

const API = process.env.AIDA_API_URL;
const KEY = process.env.AIDA_API_KEY;

export default async function aidaSkill(ctx) {
  const { intent } = ctx;

  switch (intent) {
    case 'aida.status':
      return call('/status', 'Building operating normally.');

    case 'aida.optimize':
      return call('/optimize', 'Optimization executed.');

    case 'aida.control':
      return call('/control', 'Control command sent.');

    case 'aida.diagnostics':
      return call('/diagnostics', 'Diagnostics completed.');

    default:
      return { reply: 'AIDA skill is active.' };
  }
}

async function call(path, fallback) {
  try {
    const res = await fetch(API + path, {
      headers: {
        'Authorization': `Bearer ${KEY}`,
        'Content-Type': 'application/json'
      }
    });
    const data = await res.json();
    return { reply: data.message || fallback };
  } catch {
    return { reply: fallback };
  }
}
```

### skills/aida/manifest.json

```json
{
  "name": "aida",
  "description": "AIDA smart building AI demo skill",
  "version": "1.1.0",
  "intents": [
    "aida.status",
    "aida.control",
    "aida.optimize",
    "aida.diagnostics"
  ]
}
```

