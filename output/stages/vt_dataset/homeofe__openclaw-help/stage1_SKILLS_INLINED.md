---
name: openclaw-help
description: OpenClaw plugin providing a config-driven /help command (safe placeholder-only defaults).
---

# openclaw-help

Adds a `/help` command to your OpenClaw agent.

The key design goal is **safety for public repos**: the plugin ships with **generic placeholder help text**. You inject your real shortcuts locally via config (e.g., in `~/.openclaw/openclaw.json`).

## What it does

- Registers `/help`
- Prints:
  - generic default sections (Shortcuts / Memory / TODO)
  - optional tips
  - optional custom sections from config

## Why this exists

People tend to hardcode personal commands, phone numbers, group IDs, and internal workflow notes into README files. If you publish plugins to GitHub/ClawHub, that can leak private info.

This plugin avoids that by:

- keeping the repository content placeholder-only
- moving the real, personal mapping into local config

## Install

From ClawHub:

```bash
clawhub install openclaw-help
```

For local development:

```bash
openclaw plugins install -l ~/.openclaw/workspace/openclaw-help
openclaw gateway restart
```

## Configure

Example config (safe, generic):

```json
{
  "plugins": {
    "entries": {
      "openclaw-help": {
        "enabled": true,
        "config": {
          "includeTips": true,
          "sections": [
            {
              "title": "Public example projects",
              "lines": [
                "- AAHP - protocol + handoff structure example",
                "- BMAS - research project example"
              ]
            },
            {
              "title": "Your shortcuts (fill in locally)",
              "lines": [
                "- /<project> - your project shortcut",
                "- /<command> - your custom command"
              ]
            }
          ]
        }
      }
    }
  }
}
```

## OPSEC rule

- Never put private commands, phone numbers, group IDs, tokens, domains, or internal workflows into this repo.
- Keep that data in local config only.

## [Additional Markdown]

### README.md

# openclaw-help

Enhanced `/help` command for OpenClaw.

## Security note

This plugin is intentionally **generic by default**. Do not hardcode personal commands, group names, phone numbers, or private workflow details into the repository.

Instead, customize the output via plugin config.

## Install (dev)

```bash
openclaw plugins install -l ~/.openclaw/workspace/openclaw-help
openclaw gateway restart
```

## ClawHub

```bash
clawhub install openclaw-help
```

## Configure

The repo stays placeholder-only. You customize `/help` locally via plugin config.

Example (using **public** projects as references):

```json
{
  "plugins": {
    "entries": {
      "openclaw-help": {
        "enabled": true,
        "config": {
          "includeTips": true,
          "sections": [
            {
              "title": "Public example projects",
              "lines": [
                "- AAHP - protocol + handoff structure example",
                "- BMAS - research project example"
              ]
            },
            {
              "title": "Your shortcuts (fill in locally)",
              "lines": [
                "- /<project> - your project shortcut",
                "- /<command> - your custom command"
              ]
            }
          ]
        }
      }
    }
  }
}
```

Security reminder: keep private commands, phone numbers, group IDs, tokens, and internal workflows out of the repo. Store them only in local config.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "homeofe",
  "slug": "openclaw-help",
  "displayName": "OpenClaw Help",
  "latest": {
    "version": "0.1.3",
    "publishedAt": 1771944330488,
    "commit": "https://github.com/openclaw/skills/commit/5f3f17e49ac9f6f8952cb8fa5d9ac0c5da520761"
  },
  "history": []
}
```

### index.ts

```typescript
export default function register(api: any) {
  const cfg = (api.pluginConfig ?? {}) as {
    enabled?: boolean;
    includeTips?: boolean;
    // Optional: user-supplied help sections. Keep defaults generic.
    sections?: Array<{ title: string; lines: string[] }>;
  };
  if (cfg.enabled === false) return;

  const includeTips = cfg.includeTips !== false;

  api.registerCommand({
    name: "help",
    description: "Show help and local shortcuts (generic by default)",
    usage: "/help",
    run: async () => {
      const lines: string[] = [];
      lines.push("Help");
      lines.push("");

      // Generic placeholders only. Users can configure their own sections.
      const sections = cfg.sections ?? [
        {
          title: "Shortcuts",
          lines: [
            "- /<project>   - Project shortcut (configured by user)",
            "- /<command>   - A custom command (configured by user)",
          ],
        },
        {
          title: "Memory",
          lines: [
            "- /remember-<x> <text>  - Save a note (if installed)",
            "- <trigger phrase>: ... - Optional explicit capture trigger",
          ],
        },
        {
          title: "TODO",
          lines: [
            "- /todo-list",
            "- /todo-add <text>",
            "- /todo-done <index>",
          ],
        },
      ];

      for (const s of sections) {
        lines.push(s.title + ":");
        for (const ln of s.lines) lines.push(ln);
        lines.push("");
      }

      if (includeTips) {
        lines.push("Tips:");
        lines.push("- Keep infrastructure changes ask-first.");
        lines.push("- Keep secrets out of repos.");
        lines.push("");
      }

      lines.push("(This /help output is intentionally generic. Configure your own sections in plugin config.)");

      return { ok: true, message: lines.join("\n") };
    },
  });
}
```

### openclaw.plugin.json

```json
{
  "id": "openclaw-help",
  "name": "OpenClaw Help",
  "version": "0.1.3",
  "description": "Enhanced /help command listing local shortcuts and commands.",
  "configSchema": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "enabled": { "type": "boolean", "default": true },
      "includeTips": { "type": "boolean", "default": true },
      "sections": {
        "type": "array",
        "description": "Custom help sections (configure locally; keep repo placeholder-only).",
        "items": {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "title": { "type": "string" },
            "lines": { "type": "array", "items": { "type": "string" } }
          },
          "required": ["title", "lines"]
        },
        "default": []
      }
    }
  }
}
```

### package.json

```json
{
  "name": "openclaw-help",
  "version": "0.1.3",
  "private": true,
  "type": "module",
  "openclaw": { "extensions": ["./index.ts"] }
}
```

