---
name: smart-home-energy-saver
description: Analyze home energy usage and propose safe, read-only automation plans for savings. Use when a user wants Home Assistant energy insights, optimization ideas, or draft automation YAML without directly controlling devices.
---

# Smart Home Energy Saver

## Goal
Provide energy-saving recommendations and draft automations without changing device states.

## Best fit
- Use when the user has Home Assistant energy and device data.
- Use when the user wants schedule recommendations and savings estimates.
- Use when the user wants draft automation YAML for review.

## Not fit
- Avoid when the user asks to apply automations automatically.
- Avoid when critical systems are involved without safety review.
- Avoid when data sources are missing or unreliable.

## Quick orientation
- `references/overview.md` for workflow and quality bar.
- `references/auth.md` for access and token handling.
- `references/endpoints.md` for optional integrations and templates.
- `references/webhooks.md` for async event handling.
- `references/ux.md` for intake questions and output formats.
- `references/troubleshooting.md` for common issues.
- `references/safety.md` for safety and privacy guardrails.

## Required inputs
- Home Assistant instance info and read-only token (if used).
- List of controllable devices and comfort constraints.
- Energy tariff schedule and target savings goals.
- Preferred operating hours and exceptions.

## Expected output
- Energy usage summary and top savings opportunities.
- Draft automation YAML snippets with explanations.
- Estimated impact ranges and assumptions.
- Manual checklist for safe rollout.

## Operational notes
- Only propose automations; never apply changes.
- Respect comfort and safety constraints.
- Flag any automation that could affect safety or accessibility.

## Security notes
- Keep tokens in environment variables if provided.
- Avoid exposing home addresses or device identifiers in outputs.

## Safe mode
- Read-only analysis and draft automation files only.
- No live device control or configuration updates.

## Sensitive ops
- Applying automations or controlling devices is out of scope.

## [Additional Markdown]

### references/auth.md

# Auth

- Prefer read-only Home Assistant tokens.
- Do not store tokens in plain text files.
- If no token is provided, work from exported data only.

### references/endpoints.md

# Endpoints

- Optional: Home Assistant REST or WebSocket APIs for read-only data.
- Do not call service endpoints that change device state.
- Keep all actions as drafts only.

### references/overview.md

# Overview

## Data needed

- Energy consumption sensors.
- Device usage history.
- Tariff schedule and peak hours.

## Analysis steps

- Identify top energy consumers.
- Find idle or off-peak shift opportunities.
- Propose schedules with safety constraints.

## Output types

- Savings opportunities list.
- Draft automation YAML.
- Rollout checklist and assumptions.

### references/safety.md

# Safety

- Exclude medical devices, security systems, and critical appliances.
- Provide manual review steps before enabling any automation.
- Never control devices directly.

### references/troubleshooting.md

# Troubleshooting

- If energy sensors are missing, request utility exports.
- If device metadata is unclear, ask for labels or a device list.
- If tariffs vary, request a schedule file.
- If units differ, normalize to a single unit and note conversions.

### references/ux.md

# UX

## Intake questions

- What comfort constraints must never be violated?
- Which devices are allowed for scheduling?
- What savings target do you want?

## Output format

Provide YAML drafts plus explanation:

```
automation:
  alias: "..."
  trigger: ...
  condition: ...
  action: ...
  notes: "manual review required"
```

### references/webhooks.md

# Webhooks

- Optional: sensor updates for periodic analysis.
- Validate device ids and data ranges before using.
- Rate limit processing to avoid spikes.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "codedao12",
  "slug": "smart-home-energy-saver",
  "displayName": "Smart Home Energy Saver",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770630982909,
    "commit": "https://github.com/openclaw/skills/commit/ba782bb99c114ee700eb1a5e38eaf99313c58231"
  },
  "history": []
}
```

