---
name: code-share
description: Share code via GitHub Gist instead of inline chat blocks. Use when code output exceeds 10 lines, when the user asks for copy-friendly code sharing in Discord/chat, or when preserving formatting is important.
---

# Gist Code Share

When returning code:

1. If code is 10 lines or fewer, inline code block is allowed.
2. If code is over 10 lines, prefer GitHub Gist.
3. Default to **secret gist** unless user asks for public.
4. Return a short summary + gist URL; avoid pasting long duplicate code in chat.
5. Never publish secrets in shared code. If sensitive values are needed, use placeholders and tell user to fill them locally.

## Required checks

- Verify GitHub CLI auth: `gh auth status`
- If not authenticated (or missing gist scope), ask user to run: `gh auth login`
- Keep behavior simple: do not auto-fallback to alternate sharing backends by default; prefer guiding user to configure GitHub properly.

## Sensitive data policy (mandatory)

Before sharing code, scan for sensitive data and remove it.

- Never include API keys, tokens, passwords, private keys, cookies, session IDs, webhook secrets, phone/email PII, or absolute local secret paths.
- If code requires secrets, replace with placeholders, for example:
  - `API_KEY="<FILL_ME>"`
  - `TOKEN="<YOUR_TOKEN_HERE>"`
  - `.env` entry with empty value
- Add a short note telling the user to fill placeholders locally after copying.

## Update mode (same URL)

When user asks to modify previously shared code, prefer updating the same gist link (new revision) instead of creating a new gist.

Use:

```bash
./scripts/update_gist.sh <gist_url_or_id> <file> "<short description>" [public|secret] [lang]
```

Behavior:
- Keep the same gist URL.
- Save changes as a new revision.
- Return the same fixed 3-line response format.

Create a new gist only when:
- user explicitly asks for a new link, or
- existing gist is not editable by current GitHub account.

## Create gist

Use:

```bash
gh gist create <file> --desc "<short description>"
```

If code is generated in-session, write it to a temp file in workspace first. Use language-appropriate extension (`.py`, `.js`, `.ts`, etc.) so Gist syntax highlighting works well.

With bundled script:

```bash
./scripts/create_gist.sh <file> "<short description>" [public|secret] [lang]
```

If `<file>` has no extension, pass `[lang]` (for example `python`, `typescript`) so the script can upload with a proper extension.

Default behavior: do **not** use `--web` (automation-friendly).
Optional: use `--web` only when the user explicitly asks to open the gist in browser immediately.

## Response format (fixed)

Always use exactly this 3-line format:

1. One sentence on what was shared.
2. Gist URL (separate line).
3. `File: <filename> · Lines: <line_count>`

Example:

Shared the full script as a secret Gist for clean copy/paste.
https://gist.github.com/...
File: lc761_solution.py · Lines: 42

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jeromestein",
  "slug": "code-share",
  "displayName": "Code Share",
  "latest": {
    "version": "0.2.0",
    "publishedAt": 1771625163885,
    "commit": "https://github.com/openclaw/skills/commit/368b8d69352df8d413f9cdcb569bc60cd0ad88e6"
  },
  "history": []
}
```

### scripts/create_gist.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 2 ]]; then
  echo "Usage: $0 <file> <description> [public|secret] [lang]" >&2
  exit 1
fi

FILE="$1"
DESC="$2"
VIS="${3:-secret}"
LANG="${4:-}"

if ! command -v gh >/dev/null 2>&1; then
  echo "gh CLI not found. Install GitHub CLI first." >&2
  exit 1
fi

if [[ ! -f "$FILE" ]]; then
  echo "File not found: $FILE" >&2
  exit 1
fi

EXT_FROM_LANG=""
LANG_LC="$(printf '%s' "$LANG" | tr '[:upper:]' '[:lower:]')"
case "$LANG_LC" in
  py|python) EXT_FROM_LANG=".py" ;;
  js|javascript) EXT_FROM_LANG=".js" ;;
  ts|typescript) EXT_FROM_LANG=".ts" ;;
  jsx) EXT_FROM_LANG=".jsx" ;;
  tsx) EXT_FROM_LANG=".tsx" ;;
  sh|bash|zsh) EXT_FROM_LANG=".sh" ;;
  json) EXT_FROM_LANG=".json" ;;
  yaml|yml) EXT_FROM_LANG=".yml" ;;
  md|markdown) EXT_FROM_LANG=".md" ;;
  html) EXT_FROM_LANG=".html" ;;
  css) EXT_FROM_LANG=".css" ;;
  go) EXT_FROM_LANG=".go" ;;
  java) EXT_FROM_LANG=".java" ;;
  rs|rust) EXT_FROM_LANG=".rs" ;;
  c) EXT_FROM_LANG=".c" ;;
  cpp|cxx|cc) EXT_FROM_LANG=".cpp" ;;
  *) EXT_FROM_LANG="" ;;
esac

UPLOAD_FILE="$FILE"
TMP_FILE=""

if [[ -n "$EXT_FROM_LANG" && "$FILE" != *.* ]]; then
  TMP_FILE="$(mktemp "/tmp/code-share-XXXXXX$EXT_FROM_LANG")"
  cp "$FILE" "$TMP_FILE"
  UPLOAD_FILE="$TMP_FILE"
fi

if [[ "$VIS" == "public" ]]; then
  gh gist create "$UPLOAD_FILE" --public --desc "$DESC"
else
  gh gist create "$UPLOAD_FILE" --desc "$DESC"
fi

if [[ -n "$TMP_FILE" && -f "$TMP_FILE" ]]; then
  rm -f "$TMP_FILE"
fi
```

### scripts/update_gist.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 3 ]]; then
  echo "Usage: $0 <gist_url_or_id> <file> <description> [public|secret] [lang]" >&2
  exit 1
fi

GIST_INPUT="$1"
FILE="$2"
DESC="$3"
VIS="${4:-secret}"
LANG="${5:-}"

if ! command -v gh >/dev/null 2>&1; then
  echo "gh CLI not found. Install GitHub CLI first." >&2
  exit 1
fi

if [[ ! -f "$FILE" ]]; then
  echo "File not found: $FILE" >&2
  exit 1
fi

# Extract gist ID from URL if needed
GIST_ID="$GIST_INPUT"
if [[ "$GIST_INPUT" == *"gist.github.com"* ]]; then
  GIST_ID="$(printf '%s' "$GIST_INPUT" | sed -E 's#^.*/([a-f0-9]+)(/.*)?$#\1#')"
fi

LANG_LC="$(printf '%s' "$LANG" | tr '[:upper:]' '[:lower:]')"
EXT_FROM_LANG=""
case "$LANG_LC" in
  py|python) EXT_FROM_LANG=".py" ;;
  js|javascript) EXT_FROM_LANG=".js" ;;
  ts|typescript) EXT_FROM_LANG=".ts" ;;
  jsx) EXT_FROM_LANG=".jsx" ;;
  tsx) EXT_FROM_LANG=".tsx" ;;
  sh|bash|zsh) EXT_FROM_LANG=".sh" ;;
  json) EXT_FROM_LANG=".json" ;;
  yaml|yml) EXT_FROM_LANG=".yml" ;;
  md|markdown) EXT_FROM_LANG=".md" ;;
  html) EXT_FROM_LANG=".html" ;;
  css) EXT_FROM_LANG=".css" ;;
  go) EXT_FROM_LANG=".go" ;;
  java) EXT_FROM_LANG=".java" ;;
  rs|rust) EXT_FROM_LANG=".rs" ;;
  c) EXT_FROM_LANG=".c" ;;
  cpp|cxx|cc) EXT_FROM_LANG=".cpp" ;;
  *) EXT_FROM_LANG="" ;;
esac

UPLOAD_FILE="$FILE"
TMP_FILE=""
if [[ -n "$EXT_FROM_LANG" && "$FILE" != *.* ]]; then
  TMP_FILE="$(mktemp "/tmp/code-share-update-XXXXXX$EXT_FROM_LANG")"
  cp "$FILE" "$TMP_FILE"
  UPLOAD_FILE="$TMP_FILE"
fi

# Update existing gist with same URL (creates a new revision)
gh gist edit "$GIST_ID" "$UPLOAD_FILE" --desc "$DESC" >/dev/null

echo "https://gist.github.com/$(gh api /gists/$GIST_ID --jq '.owner.login')/$GIST_ID"
if [[ -n "$TMP_FILE" && -f "$TMP_FILE" ]]; then
  rm -f "$TMP_FILE"
fi
```

