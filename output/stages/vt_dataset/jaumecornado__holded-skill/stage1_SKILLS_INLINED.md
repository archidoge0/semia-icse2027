---
name: holded-skill
description: Operate Holded ERP through holdedcli to read and update data safely. Use when the user asks to read, search, create, update, or delete Holded entities (contacts, invoices, products, CRM, projects, team, accounting) or run Holded API endpoints from the terminal.
metadata: {"openclaw":{"homepage":"https://github.com/jaumecornado/holded-skill","requires":{"bins":["holded"]},"primaryEnv":"HOLDED_API_KEY","install":[{"id":"brew","kind":"brew","formula":"jaumecornado/tap/holded","bins":["holded"],"label":"Install holdedcli (brew)"}]}}
---

# holded-skill

Use `holdedcli` to read and modify Holded data with a safe, repeatable workflow.

## Operational Flow

1. Confirm technical prerequisites.
2. Discover available actions with `holded actions list`.
3. Inspect the selected action with `holded actions describe <action> --json`.
4. Classify the action as read or write.
5. If it is a write operation, ask for explicit confirmation before execution.
6. Run with `--json` and summarize IDs, HTTP status, and applied changes.

## Prerequisites

- Verify that the binary exists: `holded help`
- Verify credentials: `holded auth status` or `HOLDED_API_KEY`
- Prefer structured output whenever possible: `--json`

## Safety Rules

- **ALWAYS check deductibility rules BEFORE creating any document.** See "Accounting Rules for Spain" section below.
- Treat any `POST`, `PUT`, `PATCH`, or `DELETE` action as **write**.
- Treat any `GET` action (or `HEAD` when present) as **read**.
- Before any operation, always run `holded actions describe <action> --json` (after `holded actions list`) to validate accepted parameters.
- For purchase receipts, always enforce `docType=purchase` and include `"isReceipt": true` in the JSON body. Since holdedcli validates against Holded's schema (which doesn't include `isReceipt`), you **must** use `--skip-validation` flag.
- Ask for explicit user confirmation **every time** before any write action.
- Do not execute writes on ambiguous replies (`ok`, `go ahead`, `continue`) without clarification.
- Repeat the exact command before confirmation to avoid unintended changes.
- If the user does not confirm, stop and offer payload adjustments.

## Mandatory Confirmation Protocol

Before any write action, show:

1. Holded action (`action_id` or `operation_id`).
2. Method and endpoint.
3. `--path`, `--query`, and body parameters (`--body` or `--body-file`).
4. The exact command to run.

Use this format:

```text
This operation will modify data in Holded.
Action: <action_id> (<METHOD> <endpoint>)
Changes: <short summary>
Command: holded actions run ... --json
Do you confirm that I should run exactly this command? (reply with "yes" or "confirm")
```

Execute only after an explicit affirmative response.

## Execution Pattern

### Read Operations

1. Locate the action with `holded actions list --json` (use `--filter`).
2. Verify accepted path/query/body parameters with `holded actions describe <action> --json`.
3. Run `holded actions run <action> ... --json`.
4. Return a clear summary and relevant IDs for follow-up steps.

### Write Operations

1. Locate and validate the action.
2. Run `holded actions describe <action> --json` to verify required/optional parameters.
3. Prepare the final payload.
4. If creating a purchase receipt/ticket, verify `docType=purchase` and `"isReceipt": true`, and use `--skip-validation` flag.
5. Request mandatory confirmation.
6. Run the command after confirmation.
7. Report result (`status_code`, affected ID, API response).

## Base Commands

```bash
holded auth set --api-key "$HOLDED_API_KEY"
holded auth status
holded ping --json
holded actions list --json
holded actions list --filter contacts --json
holded actions describe invoice.get-contact --json
holded actions run invoice.get-contact --path contactId=<id> --json
```

For long payloads, prefer `--body-file`:

```bash
holded actions run invoice.update-contact \
  --path contactId=<id> \
  --body-file payload.json \
  --json
```

Purchase receipt rule (mandatory for purchase tickets):

```bash
holded actions describe invoice.create-document --json
holded actions run invoice.create-document \
  --path docType=purchase \
  --body '{"isReceipt": true, "date": 1770764400, "contactId": "<contactId>", "items": [{"name": "Description", "units": 1, "subtotal": 29.4, "tax": 0}]}' \
  --skip-validation \
  --json
```

**Important notes:**
- Use `--skip-validation` flag because holdedcli validates against Holded's schema which doesn't include `isReceipt`.
- Use `subtotal` in items (not `price`) - this is the field name Holded's API expects.
- Timestamps must be in seconds (Unix epoch) and in **Europe/Madrid timezone**.

**Timestamp calculation (Python):**
```python
from datetime import datetime, timezone, timedelta
# For 11/02/2026 00:00 in Madrid:
dt = datetime(2026, 2, 11, 0, 0, 0, tzinfo=timezone(timedelta(hours=1)))
print(int(dt.timestamp()))  # 1770764400
```

## Accounting Rules for Spain

**⚠️ ALWAYS check these rules BEFORE creating any expense document:**

| Expense Type | IVA Deductible | Expense Deductible | Account |
|--------------|----------------|---------------------|---------|
| Restaurants/Meals | ❌ No | ✅ Yes (with justification) | 629 |
| Displacement | ❌ No | ✅ Yes | 629 |
| Fuel | ⚠️ Mixed | ✅ Yes | 625/622 |
| Office supplies | ✅ Yes | ✅ Yes | 600/602 |
| Insurance | ⚠️ Mixed | ✅ Yes | 625 |

**Before creating any document, ALWAYS verify:**
1. Is the expense tax deductible?
2. Is the IVA deductible? (usually NO for restaurants, displacement)
3. If in doubt, ASK before creating the document.

**Common mistake to avoid:** Never set `tax: 10` or `tax: 21` for restaurant expenses - IVA is NOT deductible for meals unless it's a business event with proper justification.

## Error Handling

- If `MISSING_API_KEY` appears, configure API key through `--api-key`, `HOLDED_API_KEY`, or `holded auth set`.
- If `ACTION_NOT_FOUND` appears, list the catalog and search with `--filter`.
- If `INVALID_BODY` appears, validate JSON before execution.
- If `API_ERROR` appears, report `status_code` and the API snippet.

## References

- Read `{baseDir}/references/holdedcli-reference.md` for quick commands and criteria.
- Use dynamic action discovery and parameter inspection via:
  - `holded actions list --json`
  - `holded actions describe <action> --json`

## [Additional Markdown]

### README.md

# holded-skill

`holded-skill` is an AI skill that operates Holded ERP through [`holdedcli`](https://github.com/jaumecornado/holdedcli).

It supports:

- Reading ERP data (contacts, invoices, products, CRM, projects, team, accounting)
- Updating ERP data through Holded API actions
- Safe execution with structured command output (`--json`)
- Action discovery and parameter inspection before execution (`actions list` + `actions describe`)
- Purchase receipt handling: enforce `docType=purchase` and `"isReceipt": true`

## Safety Policy

This skill always asks for explicit user confirmation before any write operation (`POST`, `PUT`, `PATCH`, `DELETE`).

No write command should run without a clear affirmative confirmation from the user.

This skill also verifies action availability and accepted parameters before execution using:

- `holded actions list`
- `holded actions describe <action> --json`

## Repository Structure

- `SKILL.md`: Core behavior, workflow, and mandatory confirmation protocol
- `agents/openai.yaml`: Skill UI metadata and default prompt
- `references/holdedcli-reference.md`: Quick command reference and OpenClaw config example

## OpenClaw

This repository is designed to be used directly as an OpenClaw skill repository with `SKILL.md` at the root.

The skill metadata includes:

- Skill name: `holded-skill`
- Homepage: `https://github.com/jaumecornado/holded-skill`
- Required binary: `holded`
- Primary environment variable: `HOLDED_API_KEY`

### references/holdedcli-reference.md

# Holded CLI Reference

Short reference for operating Holded ERP through `holdedcli`.

## Installation and Status

```bash
brew tap jaumecornado/tap
brew install holded
holded help
holded auth status
```

## Credentials (priority)

1. `--api-key`
2. `HOLDED_API_KEY`
3. `~/.config/holdedcli/config.yaml`

## Action Discovery

List all:

```bash
holded actions list --json
```

Filter:

```bash
holded actions list --filter contacts --json
holded actions list --filter invoice --json
```

Describe one action and its parameters:

```bash
holded actions describe invoice.get-contact --json
holded actions describe "Get Contact" --json
```

## Run an Action

Always run this preflight first:

1. `holded actions list --json` (or `--filter`).
2. `holded actions describe <action> --json`.

```bash
holded actions run <action-id|operation-id> \
  --path key=value \
  --query key=value \
  --body '{"field":"value"}' \
  --json
```

Payload options:

- `--body '<json>'`
- `--body-file payload.json`

Do not use both at the same time.

## Risk Classification

- Read: `GET`, `HEAD`
- Write: `POST`, `PUT`, `PATCH`, `DELETE`

If the action is a write operation, request explicit confirmation before execution.

## Purchase Receipt Rule

When creating a purchase receipt (purchase ticket), always set:

- `docType=purchase`
- `"isReceipt": true` in the JSON body

Validate this with `holded actions describe` before execution.

## Examples

Read a contact:

```bash
holded actions describe invoice.get-contact --json
holded actions run invoice.get-contact --path contactId=abc123 --json
```

Update a contact (requires prior confirmation):

```bash
holded actions describe invoice.update-contact --json
holded actions run invoice.update-contact \
  --path contactId=abc123 \
  --body-file payload.json \
  --json
```

Create a purchase receipt (requires prior confirmation):

```bash
holded actions describe invoice.create-document --json
holded actions run invoice.create-document \
  --path docType=purchase \
  --body '{"isReceipt": true}' \
  --json
```

## Common Errors

- `MISSING_API_KEY`: missing API key.
- `ACTION_NOT_FOUND`: unknown action; review `actions list`.
- `INVALID_BODY`: invalid JSON or incompatible flags.
- `USAGE_ERROR` with missing/invalid flags: inspect parameters with `actions describe`.
- `API_ERROR`: HTTP error returned by Holded.

## Sources

- Holded CLI: <https://github.com/jaumecornado/holdedcli>
- Holded web: <https://www.holded.com>
- Holded API docs: <https://developers.holded.com/reference/api-key>

## OpenClaw Config Example

Use this minimal snippet in your OpenClaw config to explicitly enable the skill and inject the API key value to `HOLDED_API_KEY` via `primaryEnv`:

```json
{
    "skills": {
      "entries": {
      "holded-skill": {
        "enabled": true,
        "apiKey": "YOUR_HOLDED_API_KEY"
      }
    }
  }
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jaumecornado",
  "slug": "holded-skill",
  "displayName": "Holded Skill",
  "latest": {
    "version": "0.2.3",
    "publishedAt": 1771236186289,
    "commit": "https://github.com/openclaw/skills/commit/382d131cf2da1ca8a474ff19c3825e57bbc6c224"
  },
  "history": [
    {
      "version": "0.2.2",
      "publishedAt": 1771231027728,
      "commit": "https://github.com/openclaw/skills/commit/0835780d7c2c5ac1e0f5b19fedff6d231fa5b4cd"
    },
    {
      "version": "0.1.1",
      "publishedAt": 1771093517154,
      "commit": "https://github.com/openclaw/skills/commit/850a147321873319ab7257a8facb30580ed8cdbb"
    }
  ]
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "holded-skill"
  short_description: "Read and update Holded ERP safely"
  default_prompt: "Use $holded-skill to discover actions with list/describe, then read or update Holded ERP data with holdedcli and request confirmation before any write action."
```

