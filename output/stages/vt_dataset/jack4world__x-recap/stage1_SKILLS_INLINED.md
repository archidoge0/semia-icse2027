---
name: x-recap
description: Monitor and recap official X (Twitter) updates using actionbook-rs screenshots. Use when the user asks to track/recap X posts (especially official accounts like @AnthropicAI/@claudeai), set up or fix cron-based X monitoring, troubleshoot X login/spinner blank timelines, or standardize the “fetch → screenshot → recap” workflow.
---

# X Recap (actionbook-rs)

Use **actionbook-rs** (`/Users/daboluo/.openclaw/workspace/bin/actionbook`) with `--profile x` to open X pages and save screenshots, then read screenshots to produce a recap.

## Canonical workflow (keep cron + scripts consistent)

### 0) Ensure X login (profile=x)
If timeline screenshots are blank/spinner-only, re-login:

```bash
cd /Users/daboluo/.openclaw/workspace
./bin/actionbook --profile x browser open https://x.com/home
```

### 1) Fetch (single source of truth)
- **Breaking (full-page)**: run `skills/x-recap/scripts/fetch_official_breaking.sh`
- **Daily (lightweight)**: run `skills/x-recap/scripts/fetch_official_daily.sh`

Do not re-implement fetch logic inside cron payloads; cron should only call these scripts.

### 2) Recap from screenshots
Output rules (suggested):
- If “major update”: emit 【快报】 + <=5 bullets + impacted **software stock categories** (no tickers) + 1–2 trading-framework ideas.
- If not major: either one-liner “无重大官方更新” or stay silent (depending on user preference).

## Resources
- Runbook (login + common failure modes): `references/runbook.md`

## [Additional Markdown]

### references/runbook.md

# X Recap runbook (actionbook-rs + profile=x)

## One-time / whenever X breaks: login

```bash
cd /Users/daboluo/.openclaw/workspace
./bin/actionbook --profile x browser open https://x.com/home
```

If screenshots are blank / spinner-only / no timeline:
- assume login expired → re-run login above.

## Fetch scripts (single source of truth)

- Breaking (full-page): `skills/x-recap/scripts/fetch_official_breaking.sh`
  - Output: `output/x-claude-breaking/`
- Daily (viewport): `skills/x-recap/scripts/fetch_official_daily.sh`
  - Output: `output/x-claude/`

## Common failure / easy-to-forget pain points

### 1) Blank / spinner-only timeline screenshots
Symptoms:
- Screenshot is empty, only a loading spinner, or no timeline content.

Cause:
- X login/session expired for actionbook `--profile x`.

Fix:
```bash
cd /Users/daboluo/.openclaw/workspace
./bin/actionbook --profile x browser open https://x.com/home
```

### 2) Gateway timeout when triggering cron runs
Symptoms:
- cron run errors like: gateway timeout / ws://127.0.0.1:18789 not responding.

Fix:
```bash
openclaw gateway restart
```

### 3) Rate limits / bot detection / consent walls (intermittent)
Symptoms:
- Timeline loads partially, then stops; or content differs run-to-run.

Mitigation:
- Prefer official profile pages (no search).
- Reduce fetch frequency if it becomes flaky.
- Re-login (often clears the state).

### 4) Consistency drift (scripts vs cron text)
Rule:
- Fetch logic MUST live in `skills/x-recap/scripts/*.sh` only.
- Cron payloads should only call those scripts + recap from screenshots.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jack4world",
  "slug": "x-recap",
  "displayName": "x-recap",
  "latest": {
    "version": "2026.2.25",
    "publishedAt": 1771984390517,
    "commit": "https://github.com/openclaw/skills/commit/c75e2d93d073980d7a3b1809c9f1ccdc55ce4eb2"
  },
  "history": []
}
```

### scripts/fetch_official_breaking.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Fetch official X timelines (AnthropicAI + claudeai) and save full-page screenshots.
# Uses actionbook-rs (workspace/bin/actionbook) with profile=x.

ROOT="$(cd "$(dirname "$0")/.." && pwd)"        # .../skills/x-recap
WS="$(cd "$ROOT/../.." && pwd)"                   # .../workspace (absolute)
AB="$WS/bin/actionbook"
OUT="$WS/output/x-claude-breaking"
mkdir -p "$OUT"
TS="$(date +%Y%m%d_%H%M%S)"

open_and_shot() {
  local url="$1"
  local out="$2"

  echo "[x-recap] open: $url"
  "$AB" --profile x browser open "$url"

  # X is often slow / spinner-y; take a few attempts and require a non-trivial file size.
  local attempt=1
  local max_attempts=4
  while (( attempt <= max_attempts )); do
    echo "[x-recap] screenshot attempt ${attempt}/${max_attempts}: $out"
    rm -f "$out" || true
    "$AB" --profile x browser screenshot --full-page "$out" || true

    if [[ -s "$out" ]]; then
      # Require at least 50KB so we don't accept tiny error/blank artifacts.
      local bytes
      bytes=$(wc -c <"$out" | tr -d ' ')
      if (( bytes >= 51200 )); then
        echo "[x-recap] ok: wrote $(numfmt --to=iec "$bytes" 2>/dev/null || echo "${bytes}B") -> $out"
        return 0
      fi
      echo "[x-recap] warning: screenshot too small (${bytes}B), retrying…"
    else
      echo "[x-recap] warning: screenshot missing/empty, retrying…"
    fi

    attempt=$((attempt+1))
    sleep 5
  done

  echo "[x-recap] ERROR: failed to write a valid screenshot for $url -> $out" >&2
  return 1
}

open_and_shot "https://x.com/AnthropicAI" "$OUT/${TS}_anthropicai.png"
open_and_shot "https://x.com/claudeai"    "$OUT/${TS}_claudeai.png"

echo "Wrote screenshots to: $OUT (prefix $TS)"
```

### scripts/fetch_official_daily.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Daily fetch of official X timelines (AnthropicAI + claudeai).
# Saves viewport screenshots for later summarization.

ROOT="$(cd "$(dirname "$0")/.." && pwd)"      # .../skills/x-recap
WS="$(cd "$ROOT/../.." && pwd)"                   # .../workspace (absolute)
AB="$WS/bin/actionbook"
OUT="$WS/output/x-claude"
mkdir -p "$OUT"
TS="$(date +%Y%m%d_%H%M%S)"

open_and_shot() {
  local url="$1"
  local out="$2"

  echo "[x-recap] open: $url"
  "$AB" --profile x browser open "$url"

  local attempt=1
  local max_attempts=4
  while (( attempt <= max_attempts )); do
    echo "[x-recap] screenshot attempt ${attempt}/${max_attempts}: $out"
    rm -f "$out" || true
    # For daily, viewport screenshots are usually enough (cheaper/faster than full-page).
    "$AB" --profile x browser screenshot "$out" || true

    if [[ -s "$out" ]]; then
      local bytes
      bytes=$(wc -c <"$out" | tr -d ' ')
      if (( bytes >= 51200 )); then
        echo "[x-recap] ok: wrote $(numfmt --to=iec "$bytes" 2>/dev/null || echo "${bytes}B") -> $out"
        return 0
      fi
      echo "[x-recap] warning: screenshot too small (${bytes}B), retrying…"
    else
      echo "[x-recap] warning: screenshot missing/empty, retrying…"
    fi

    attempt=$((attempt+1))
    sleep 5
  done

  echo "[x-recap] ERROR: failed to write a valid screenshot for $url -> $out" >&2
  return 1
}

open_and_shot "https://x.com/AnthropicAI" "$OUT/${TS}_anthropicai_profile.png"
open_and_shot "https://x.com/claudeai"    "$OUT/${TS}_claudeai_profile.png"

echo "Wrote screenshots to: $OUT (prefix $TS)"
```

