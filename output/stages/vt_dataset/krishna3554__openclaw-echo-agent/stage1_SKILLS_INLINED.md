# EchoAgent

EchoAgent is a minimal OpenClaw-compatible skill.

## What it does
- Accepts text input
- Uses a tool to process it
- Returns deterministic output

## Use case
This skill is intended as a reference example for building
and publishing OpenClaw agents.

## Entry point
agent.py

## Interoperability

This skill is designed to be used by other OpenClaw agents.

### Input
- text (string)

### Output
- result (string)

This agent can be safely chained inside multi-agent workflows.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "krishna3554",
  "slug": "openclaw-echo-agent",
  "displayName": "Openclaw Echo Agent",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769861211575,
    "commit": "https://github.com/clawdbot/skills/commit/6edf9cd446269f020fb6db143afc0c0914e6bfc8"
  },
  "history": []
}
```

