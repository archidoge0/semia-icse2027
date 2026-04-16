---
name: ua1-validator-agent
description: Validate PDFs against PDF/UA-1 using ua1.dev or api.ua1.dev from AI coding agents (OpenClaw, Claude Code, Codex, OpenCode). Use when an agent needs deterministic accessibility checks, compact machine-readable verdicts, CI gating, or structured remediation loops for PDF files.
---

# UA1 Validator Agent Skill

Use this skill to run deterministic PDF/UA-1 checks from an agent workflow.

## Endpoints

- Health: `GET https://api.ua1.dev/api/health`
- Validate: `POST https://api.ua1.dev/api/validate`
- Compact mode: `POST https://api.ua1.dev/api/validate?format=compact`
- Metrics: `GET https://api.ua1.dev/api/metrics`

## Required contract

Send multipart form-data with field name `file`.

- Accepted: `.pdf`
- Typical outcomes:
  - `200` validation response
  - `415` unsupported type
  - `413` file too large
  - `429` rate-limited

## Minimal workflow for agents

1. Run health check once before batch validation.
2. Validate each PDF using compact mode for deterministic parsing.
3. If verdict is `fail`, capture findings and group by `rule_id`.
4. Produce remediation plan sorted by rule frequency.
5. Re-run validation after fixes and compare counts.

## Use script

Run:

```bash
bash scripts/validate_pdf.sh /absolute/or/relative/path/to/file.pdf
```

Optional env:

- `UA1_API_BASE` (default: `https://api.ua1.dev`)
- `UA1_FORMAT` (`compact` by default; set `full` for full payload)

## CI gate pattern

Treat non-pass verdict as a failed quality gate.

- Exit `0` only when verdict is `pass`
- Exit `2` when verdict is `fail`
- Exit `1` for transport/API errors

Use the script’s exit codes directly in pipelines.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hajekt2",
  "slug": "ua1-validator-agent",
  "displayName": "UA1 Validator Agent",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771334532384,
    "commit": "https://github.com/openclaw/skills/commit/00e55ecd2a23df2ba0f3deca2b420a3f6fd92d14"
  },
  "history": []
}
```

### scripts/validate_pdf.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

FILE_PATH="${1:-}"
if [[ -z "$FILE_PATH" ]]; then
  echo "Usage: $0 <pdf-file>" >&2
  exit 1
fi

if [[ ! -f "$FILE_PATH" ]]; then
  echo "File not found: $FILE_PATH" >&2
  exit 1
fi

UA1_API_BASE="${UA1_API_BASE:-https://api.ua1.dev}"
UA1_FORMAT="${UA1_FORMAT:-compact}"

if [[ "$UA1_FORMAT" == "compact" ]]; then
  URL="$UA1_API_BASE/api/validate?format=compact"
else
  URL="$UA1_API_BASE/api/validate"
fi

TMP_BODY="$(mktemp)"
TMP_HEADERS="$(mktemp)"

HTTP_CODE="$(curl -sS -D "$TMP_HEADERS" -o "$TMP_BODY" -w '%{http_code}' \
  -X POST "$URL" \
  -F "file=@${FILE_PATH}")"

if [[ "$HTTP_CODE" != "200" ]]; then
  echo "UA1 API error: HTTP $HTTP_CODE" >&2
  cat "$TMP_BODY" >&2
  rm -f "$TMP_BODY" "$TMP_HEADERS"
  exit 1
fi

cat "$TMP_BODY"

VERDICT="$(jq -r '.verdict // empty' "$TMP_BODY" 2>/dev/null || true)"
rm -f "$TMP_BODY" "$TMP_HEADERS"

if [[ "$VERDICT" == "pass" ]]; then
  exit 0
fi

if [[ "$VERDICT" == "fail" ]]; then
  exit 2
fi

exit 1
```

