---
name: notebooklm-cli
description: Search and answer questions over documents already uploaded to NotebookLM using the nlm CLI. Use when users ask to find information, summarize sources, or query a specific NotebookLM notebook.
metadata: {"openclaw":{"requires":{"bins":["nlm"],"env":["NOTEBOOKLM_MCP_CLI_PATH"]}}}
user-invocable: true
---

# NotebookLM CLI

## Purpose

Use this skill when the user wants to search or ask questions over content that already exists in NotebookLM notebooks.

This skill assumes:
- `nlm` is installed (`notebooklm-mcp-cli` package).
- Auth was pre-injected for headless runtime.
- `NOTEBOOKLM_MCP_CLI_PATH` points to the auth storage directory.

## Hard Rules (avoid wrong tool choices)

When the user mentions any of the following, treat it as a strict request to query NotebookLM:
- "NotebookLM", "notebooklm"
- "notebook alias", "alias"
- a known alias name (for example: `tai_lieu_dien`, `nlm_tai_lieu_dien`)

In these cases:
- Always run `nlm` via Exec to answer. Do not answer from memory.
- Do not switch to web search unless the user explicitly asks for web sources.
- If the answer is not in the notebook, say so (based on the `nlm` output).

Slash command:
- If the user invokes this skill via `/nlm ...` in Telegram, treat the raw text after `/nlm` as the `nlm` arguments.
- Always execute exactly: `nlm <args>` via Exec, and return the relevant stdout.

## Runtime Checks

Before running queries:

1. Verify auth path is configured:
```bash
echo "$NOTEBOOKLM_MCP_CLI_PATH"
```
2. Verify login status:
```bash
nlm login --check
```

If auth check fails, stop and ask for auth refresh workflow (do not run browser login in AWS runtime).

## Query Workflow

1. List notebooks:
```bash
nlm notebook list --json
```
2. Select notebook:
- If user provided notebook id, use it directly.
- If user provided title, resolve it to `notebook_id` from the list output (do not pass raw title into `nlm notebook get/source list/query`).
- If user provided alias, use the alias.
- If ambiguous, ask user to choose one notebook.
3. Query notebook:
```bash
nlm notebook query "<notebook_id_or_alias>" "<user_question>"
```
4. Return answer and include which notebook was queried.

Notes:
- `nlm notebook list` returns titles for display, but many other commands expect a notebook id (UUID) or an alias. Passing a title like `"tài liệu điện"` may return null/empty results.
- If the user will query the same notebook often, create an alias and use it consistently (for example: `tai_lieu_dien`).

## Telegram Prompt Templates (copy/paste)

Prefer one of these formats to reliably trigger this skill:

1) Force CLI query:
```text
Chạy lệnh: nlm notebook query tai_lieu_dien "giá của A9N61500 là bao nhiêu? Nếu notebook không có thông tin giá thì trả lời: không thấy trong NotebookLM."
```

2) Natural language but explicit:
```text
Trong NotebookLM notebook alias tai_lieu_dien: trả lời câu hỏi "giá của A9N61500 là bao nhiêu?". Bắt buộc dùng nlm để truy vấn, không tìm web, không đọc file local.
```

## Output Guidelines

- Be explicit about notebook identity (title + id when available).
- If query result is empty or vague, suggest a refined follow-up query.
- Prefer concise, factual answers grounded in NotebookLM response.

## Common Errors

- `Authentication expired` / `401` / `403`:
  - Check `NOTEBOOKLM_MCP_CLI_PATH`.
  - Ensure `profiles/default/cookies.json` and `profiles/default/metadata.json` exist.
  - Refresh cookies outside AWS (machine with browser), then redeploy secret.
- `nlm: command not found`:
  - Install package: `pipx install notebooklm-mcp-cli` (recommended), or `uv tool install notebooklm-mcp-cli`.

## Command Reference

```bash
# List notebooks
nlm notebook list --json

# Query notebook by id or alias
nlm notebook query "<notebook_id_or_alias>" "<question>"

# Check auth status
nlm login --check
```

## [Additional Markdown]

### docs/GUIDELINE.md

# NotebookLM CLI Skill (OpenClaw) - VPS Installation Guide

This guide explains how to install and run the `notebooklm-cli-cookies` OpenClaw skill on a generic Linux VPS (Ubuntu/Debian), without any browser/UI on the server.

Skill slug on ClawHub (example): `notebooklm-cli-cookies`

Important security note:
- `notebooklm-auth.json`, `cookies.json`, and `metadata.json` are credentials. Never commit them to git. Never share them publicly.

## What you will achieve

- `nlm` works on the VPS (NotebookLM CLI).
- OpenClaw can query your NotebookLM sources from Telegram.
- You can force execution via Telegram slash command: `/nlm ...`

## 1) Prerequisites on the VPS

You need:
- Linux VPS (Ubuntu/Debian)
- `sudo` access

The bootstrap script will install most dependencies automatically.

## 2) Install the skill from ClawHub

Install ClawHub CLI (pick one):

```bash
npm i -g clawhub
```

or:

```bash
pnpm add -g clawhub
```

Login:

```bash
clawhub login
clawhub whoami
```

Choose your OpenClaw workspace directory, for example:

```text
~/.openclaw/workspace
```

Install the skill into the workspace:

```bash
cd ~/.openclaw/workspace
clawhub install notebooklm-cli-cookies
```

Verify files exist:

```bash
ls -la ./skills/notebooklm-cli-cookies/
ls -la ./skills/notebooklm-cli-cookies/scripts/
```

## 3) Run the one-liner bootstrap (systemd-friendly)

After installation, run the bootstrap shipped inside the skill:

```bash
cd ~/.openclaw/workspace
bash ./skills/notebooklm-cli-cookies/scripts/bootstrap_vps_systemd_one_liner.sh \
  --workdir ~/.openclaw/workspace \
  --user ubuntu \
  --service openclaw-telegram.service \
  --skill-name notebooklm-cli-cookies
```

What the bootstrap does:
- installs `jq`, `pipx`, and Python tooling
- installs `nlm` (`notebooklm-mcp-cli`) with `pipx` first, then safe fallback
- ensures `NOTEBOOKLM_MCP_CLI_PATH` is injected into OpenClaw via `~/.openclaw/openclaw.json`
- sets up a systemd drop-in to auto-inject auth on service start (if you pass `--service`)

Compatibility notes:
- The bootstrap avoids `apt install npm` to prevent `nodejs`/`npm` conflict on NodeSource-based systems.
- On PEP 668 systems (`externally-managed-environment`), it uses `pipx` first and only falls back to `pip --break-system-packages` if required.

## 4) Prepare NotebookLM auth (on a machine with a browser)

NotebookLM requires Google cookies. You must prepare auth on a machine with Chrome:

```bash
nlm login
```

The default profile is stored at:

```text
~/.notebooklm-mcp-cli/profiles/default/
  - cookies.json
  - metadata.json
```

Create one JSON file named `notebooklm-auth.json`:

```json
{
  "cookies": <contents of cookies.json>,
  "metadata": <contents of metadata.json>
}
```

## 5) Copy auth to the VPS (required)

On the VPS, store the file at:

```text
/etc/openclaw/notebooklm-auth.json
```

Set permissions (recommended):

```bash
sudo mkdir -p /etc/openclaw
sudo cp ./notebooklm-auth.json /etc/openclaw/notebooklm-auth.json
sudo chown root:openclaw /etc/openclaw/notebooklm-auth.json
sudo chmod 640 /etc/openclaw/notebooklm-auth.json
```

Then restart your OpenClaw service:

```bash
sudo systemctl restart openclaw-telegram.service
```

## 6) Verify on the VPS

Run as the OpenClaw user (example: `ubuntu`):

```bash
export NOTEBOOKLM_MCP_CLI_PATH="~/.notebooklm-mcp-cli"
nlm login --check
nlm notebook list --json
```

If this works, the NotebookLM side is ready.

## 7) Use from Telegram

These commands force execution via the `nlm` CLI:

```text
/nlm login --check
```

```text
/nlm notebook list --json
```

Create an alias for easier queries (recommended):

```text
/nlm alias set tai_lieu_dien <NOTEBOOK_UUID> --type notebook
```

Query:

```text
/nlm notebook query tai_lieu_dien "What are the rated currents for MCB?"
```

## 8) Troubleshooting

- Skill not visible / bot asks for Browser Control:
  - Check Telegram: `echo $NOTEBOOKLM_MCP_CLI_PATH` must not be empty.
  - Ensure `~/.openclaw/openclaw.json` injects `NOTEBOOKLM_MCP_CLI_PATH`.
  - Restart OpenClaw (new session).
- `nlm notebook get "<title>"` returns null:
  - Use UUID or alias, not the notebook title.
- Auth expires:
  - Re-run `nlm login` on a machine with a browser and replace `/etc/openclaw/notebooklm-auth.json`.



## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lhquangit",
  "slug": "notebooklm-cli-cookies",
  "displayName": "NotebookLM CLI Cookies",
  "latest": {
    "version": "0.1.4",
    "publishedAt": 1770987334206,
    "commit": "https://github.com/openclaw/skills/commit/25befda7562d21fd68c5ff48df7f8bd530ed8c62"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1770815310078,
      "commit": "https://github.com/openclaw/skills/commit/1deb2d02b02948d871edde2a932ae12ea1f435d4"
    }
  ]
}
```

### scripts/aws-inject-notebooklm-auth.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Inject NotebookLM auth files for headless environments (AWS).
#
# Supported input methods:
# 1) NOTEBOOKLM_AUTH_SECRET_FILE (path to JSON payload file)
# 2) NOTEBOOKLM_AUTH_SECRET_JSON (raw JSON payload in env)
# 3) NOTEBOOKLM_AUTH_SECRET_ID + aws secretsmanager get-secret-value
#
# Expected secret JSON structure:
# {
#   "cookies": { "SID": "...", "HSID": "..." } OR [ { "name":"SID","value":"..." } ],
#   "metadata": {
#     "csrf_token": "",
#     "session_id": "",
#     "email": "user@example.com",
#     "last_validated": "2026-02-10T12:00:00"
#   }
# }
#
# The script writes:
#   $NOTEBOOKLM_MCP_CLI_PATH/profiles/default/cookies.json
#   $NOTEBOOKLM_MCP_CLI_PATH/profiles/default/metadata.json

if ! command -v jq >/dev/null 2>&1; then
  echo "Error: jq is required but not installed." >&2
  exit 1
fi

NOTEBOOKLM_MCP_CLI_PATH="${NOTEBOOKLM_MCP_CLI_PATH:-/opt/openclaw/notebooklm-auth}"
PROFILE_DIR="${NOTEBOOKLM_MCP_CLI_PATH}/profiles/default"
COOKIES_FILE="${PROFILE_DIR}/cookies.json"
METADATA_FILE="${PROFILE_DIR}/metadata.json"

mkdir -p "${PROFILE_DIR}"

SECRET_JSON=""

if [[ -n "${NOTEBOOKLM_AUTH_SECRET_FILE:-}" ]]; then
  if [[ ! -f "${NOTEBOOKLM_AUTH_SECRET_FILE}" ]]; then
    echo "Error: NOTEBOOKLM_AUTH_SECRET_FILE does not exist: ${NOTEBOOKLM_AUTH_SECRET_FILE}" >&2
    exit 1
  fi
  SECRET_JSON="$(cat "${NOTEBOOKLM_AUTH_SECRET_FILE}")"
elif [[ -n "${NOTEBOOKLM_AUTH_SECRET_JSON:-}" ]]; then
  SECRET_JSON="${NOTEBOOKLM_AUTH_SECRET_JSON}"
elif [[ -n "${NOTEBOOKLM_AUTH_SECRET_ID:-}" ]]; then
  if ! command -v aws >/dev/null 2>&1; then
    echo "Error: aws CLI is required when NOTEBOOKLM_AUTH_SECRET_ID is used." >&2
    exit 1
  fi

  AWS_REGION="${AWS_REGION:-${AWS_DEFAULT_REGION:-}}"
  if [[ -z "${AWS_REGION}" ]]; then
    echo "Error: set AWS_REGION or AWS_DEFAULT_REGION." >&2
    exit 1
  fi

  SECRET_JSON="$(aws secretsmanager get-secret-value \
    --secret-id "${NOTEBOOKLM_AUTH_SECRET_ID}" \
    --region "${AWS_REGION}" \
    --query SecretString \
    --output text)"
else
  echo "Error: set NOTEBOOKLM_AUTH_SECRET_FILE, NOTEBOOKLM_AUTH_SECRET_JSON, or NOTEBOOKLM_AUTH_SECRET_ID." >&2
  exit 1
fi

if [[ -z "${SECRET_JSON}" || "${SECRET_JSON}" == "None" ]]; then
  echo "Error: secret payload is empty." >&2
  exit 1
fi

# Validate minimum required structure.
if ! echo "${SECRET_JSON}" | jq -e '.cookies' >/dev/null 2>&1; then
  echo "Error: secret JSON must include .cookies" >&2
  exit 1
fi

# Write cookies.json exactly as provided under .cookies.
echo "${SECRET_JSON}" | jq '.cookies' > "${COOKIES_FILE}"

# metadata is optional; generate safe default if missing.
if echo "${SECRET_JSON}" | jq -e '.metadata' >/dev/null 2>&1; then
  echo "${SECRET_JSON}" | jq '.metadata' > "${METADATA_FILE}"
else
  jq -n \
    --arg now "$(date -u +"%Y-%m-%dT%H:%M:%S")" \
    '{csrf_token:"", session_id:"", email:null, last_validated:$now}' \
    > "${METADATA_FILE}"
fi

chmod 700 "${NOTEBOOKLM_MCP_CLI_PATH}" "${NOTEBOOKLM_MCP_CLI_PATH}/profiles" "${PROFILE_DIR}" || true
chmod 600 "${COOKIES_FILE}" "${METADATA_FILE}" || true

echo "NotebookLM auth injected to: ${PROFILE_DIR}"
echo "Set NOTEBOOKLM_MCP_CLI_PATH=${NOTEBOOKLM_MCP_CLI_PATH} for OpenClaw runtime."
```

### scripts/bootstrap_vps_systemd_one_liner.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# One-liner bootstrap for OpenClaw + NotebookLM on generic VPS (Ubuntu/Debian).
#
# This script is designed to ship INSIDE the ClawHub skill bundle, so the user can:
# 1) clawhub install notebooklm-cli-cookies
# 2) bash ./skills/notebooklm-cli/scripts/bootstrap_vps_systemd_one_liner.sh --service <unit>
# 3) copy /etc/openclaw/notebooklm-auth.json
#
# What it does:
# - Installs prerequisites: jq, pipx, python3-pip/python3-venv
# - Installs NotebookLM CLI: notebooklm-mcp-cli (provides `nlm`)
# - Installs ClawHub CLI (provides `clawhub`) if missing
# - Ensures the skill exists in the target workspace (skips install if already present)
# - Creates/updates ~/.openclaw/openclaw.json to inject NOTEBOOKLM_MCP_CLI_PATH
# - Creates a helper injector script and (optional) a systemd drop-in for your OpenClaw service
#
# What it does NOT do:
# - It does not obtain Google/NotebookLM cookies. You must provide notebooklm-auth.json.

SLUG_DEFAULT="notebooklm-cli-cookies"
SKILL_NAME_DEFAULT="notebooklm-cli"

WORKDIR=""
TARGET_USER=""
OPENCLOW_SERVICE=""
NLM_STORAGE=""
AUTH_FILE="/etc/openclaw/notebooklm-auth.json"
SKILL_NAME="${SKILL_NAME_DEFAULT}"
SLUG="${SLUG_DEFAULT}"

usage() {
  cat <<'EOF'
Usage: bootstrap_vps_systemd_one_liner.sh [options]

Options:
  --workdir <dir>        OpenClaw workspace directory (default: /home/<user>/.openclaw/workspace)
  --user <name>          Linux user running OpenClaw (default: current user or SUDO_USER)
  --service <unit>       systemd unit name for OpenClaw (optional)
  --nlm-storage <dir>    NOTEBOOKLM_MCP_CLI_PATH (default: /home/<user>/.notebooklm-mcp-cli)
  --auth-file <path>     NotebookLM auth JSON file path (default: /etc/openclaw/notebooklm-auth.json)
  --slug <slug>          ClawHub skill slug (default: notebooklm-cli-cookies)
  --skill-name <name>    OpenClaw skill name/folder (default: notebooklm-cli)
  -h, --help             Show help
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --workdir) WORKDIR="$2"; shift 2;;
    --user) TARGET_USER="$2"; shift 2;;
    --service) OPENCLOW_SERVICE="$2"; shift 2;;
    --nlm-storage) NLM_STORAGE="$2"; shift 2;;
    --auth-file) AUTH_FILE="$2"; shift 2;;
    --slug) SLUG="$2"; shift 2;;
    --skill-name) SKILL_NAME="$2"; shift 2;;
    -h|--help) usage; exit 0;;
    *) echo "Unknown arg: $1" >&2; usage; exit 2;;
  esac
done

if [[ "$(uname -s)" != "Linux" ]]; then
  echo "Error: this bootstrap is intended for Linux VPS." >&2
  exit 1
fi

if [[ -z "${TARGET_USER}" ]]; then
  TARGET_USER="${SUDO_USER:-$(id -un)}"
fi

TARGET_HOME="$(getent passwd "${TARGET_USER}" | cut -d: -f6 || true)"
if [[ -z "${TARGET_HOME}" ]]; then
  echo "Error: could not resolve home directory for user: ${TARGET_USER}" >&2
  exit 1
fi

if [[ -z "${WORKDIR}" ]]; then
  WORKDIR="${TARGET_HOME}/.openclaw/workspace"
fi

if [[ -z "${NLM_STORAGE}" ]]; then
  NLM_STORAGE="${TARGET_HOME}/.notebooklm-mcp-cli"
fi

require_sudo() {
  if [[ "$(id -u)" -ne 0 ]]; then
    if ! command -v sudo >/dev/null 2>&1; then
      echo "Error: sudo is required (run as root or install sudo)." >&2
      exit 1
    fi
  fi
}

as_user() {
  local cmd="$1"
  if [[ "$(id -un)" == "${TARGET_USER}" ]]; then
    bash -lc "${cmd}"
  else
    sudo -u "${TARGET_USER}" -H bash -lc "${cmd}"
  fi
}

require_sudo

echo "[1/7] Installing OS packages (jq, pipx, python tooling)..."
sudo apt-get update -y
sudo apt-get install -y jq python3-pip python3-venv pipx

echo "[2/7] Installing notebooklm-mcp-cli (nlm)..."
if as_user "command -v nlm >/dev/null 2>&1"; then
  echo "nlm already installed; skipping install."
else
  if as_user "command -v pipx >/dev/null 2>&1"; then
    as_user "pipx install notebooklm-mcp-cli >/dev/null 2>&1 || pipx upgrade notebooklm-mcp-cli >/dev/null 2>&1 || true"
    as_user "pipx ensurepath >/dev/null 2>&1 || true"
  fi

  if ! as_user "command -v nlm >/dev/null 2>&1"; then
    # Fallback for environments where pipx is unavailable/misconfigured.
    as_user "python3 -m pip install --user --upgrade --break-system-packages notebooklm-mcp-cli"
  fi

  if ! as_user "command -v nlm >/dev/null 2>&1"; then
    echo "Error: failed to install 'nlm'. Install manually with one of:" >&2
    echo "  pipx install notebooklm-mcp-cli" >&2
    echo "  python3 -m pip install --user --upgrade --break-system-packages notebooklm-mcp-cli" >&2
    exit 1
  fi
fi

echo "[3/7] Installing ClawHub CLI (clawhub) if missing..."
if ! command -v clawhub >/dev/null 2>&1; then
  if command -v npm >/dev/null 2>&1; then
    sudo npm i -g clawhub
  elif command -v pnpm >/dev/null 2>&1; then
    sudo pnpm add -g clawhub
  else
    echo "Error: clawhub is missing and neither npm nor pnpm is available." >&2
    echo "Install one of them, then run: npm i -g clawhub  (or pnpm add -g clawhub)" >&2
    exit 1
  fi
fi

echo "[4/7] Ensuring the skill exists in the workspace..."
as_user "mkdir -p \"${WORKDIR}\""
SKILL_DIR="${WORKDIR}/skills/${SKILL_NAME}"
if as_user "[[ -f \"${SKILL_DIR}/SKILL.md\" ]]"; then
  echo "Skill already present at: ${SKILL_DIR} (skipping clawhub install)"
else
  as_user "cd \"${WORKDIR}\" && clawhub install \"${SLUG}\""
fi

echo "[5/7] Creating helper injector script..."
INJECT_BIN_DIR="${TARGET_HOME}/.openclaw/bin"
INJECT_BIN="${INJECT_BIN_DIR}/notebooklm-auth-inject"
sudo -u "${TARGET_USER}" -H mkdir -p "${INJECT_BIN_DIR}"

cat > /tmp/notebooklm-auth-inject.sh <<'EOF'
#!/usr/bin/env bash
set -euo pipefail

if ! command -v jq >/dev/null 2>&1; then
  echo "Error: jq is required but not installed." >&2
  exit 1
fi

AUTH_FILE="${NOTEBOOKLM_AUTH_FILE:-/etc/openclaw/notebooklm-auth.json}"
NOTEBOOKLM_MCP_CLI_PATH="${NOTEBOOKLM_MCP_CLI_PATH:-}"

if [[ -z "${NOTEBOOKLM_MCP_CLI_PATH}" ]]; then
  echo "Error: NOTEBOOKLM_MCP_CLI_PATH is not set." >&2
  exit 1
fi

if [[ ! -f "${AUTH_FILE}" ]]; then
  echo "Error: auth file not found: ${AUTH_FILE}" >&2
  exit 1
fi

PROFILE_DIR="${NOTEBOOKLM_MCP_CLI_PATH}/profiles/default"
mkdir -p "${PROFILE_DIR}"

SECRET_JSON="$(cat "${AUTH_FILE}")"

if ! echo "${SECRET_JSON}" | jq -e '.cookies' >/dev/null 2>&1; then
  echo "Error: auth JSON must include .cookies" >&2
  exit 1
fi

echo "${SECRET_JSON}" | jq '.cookies' > "${PROFILE_DIR}/cookies.json"

if echo "${SECRET_JSON}" | jq -e '.metadata' >/dev/null 2>&1; then
  echo "${SECRET_JSON}" | jq '.metadata' > "${PROFILE_DIR}/metadata.json"
else
  jq -n --arg now "$(date -u +"%Y-%m-%dT%H:%M:%S")" \
    '{csrf_token:"", session_id:"", email:null, last_validated:$now}' \
    > "${PROFILE_DIR}/metadata.json"
fi

chmod 700 "${NOTEBOOKLM_MCP_CLI_PATH}" "${NOTEBOOKLM_MCP_CLI_PATH}/profiles" "${PROFILE_DIR}" || true
chmod 600 "${PROFILE_DIR}/cookies.json" "${PROFILE_DIR}/metadata.json" || true

echo "OK: injected NotebookLM auth into ${PROFILE_DIR}"
EOF

sudo mv /tmp/notebooklm-auth-inject.sh "${INJECT_BIN}"
sudo chown "${TARGET_USER}":"${TARGET_USER}" "${INJECT_BIN}"
sudo chmod 0755 "${INJECT_BIN}"

echo "[6/7] Ensuring OpenClaw config injects NOTEBOOKLM_MCP_CLI_PATH..."
OPENCLOW_DIR="${TARGET_HOME}/.openclaw"
OPENCLOW_CFG="${OPENCLOW_DIR}/openclaw.json"
sudo -u "${TARGET_USER}" -H mkdir -p "${OPENCLOW_DIR}"

OPENCLOW_CFG_ENV="${OPENCLOW_CFG}" \
SKILL_NAME_ENV="${SKILL_NAME}" \
NLM_STORAGE_ENV="${NLM_STORAGE}" \
TARGET_HOME_ENV="${TARGET_HOME}" \
python3 - <<'PY'
import json
import os
import pathlib
import sys

cfg_path = pathlib.Path(os.environ["OPENCLOW_CFG_ENV"])
skill_name = os.environ["SKILL_NAME_ENV"]
nlm_path = os.environ["NLM_STORAGE_ENV"]
target_home = os.environ["TARGET_HOME_ENV"]

data = {}
if cfg_path.exists():
    try:
        data = json.loads(cfg_path.read_text())
    except Exception:
        print(f"WARNING: {cfg_path} is not strict JSON. Skipping auto-edit.")
        print("Add this snippet manually under skills.entries:")
        print(json.dumps({
            skill_name: {"enabled": True, "env": {"NOTEBOOKLM_MCP_CLI_PATH": nlm_path}}
        }, indent=2))
        sys.exit(0)

data.setdefault("skills", {}).setdefault("entries", {}).setdefault(skill_name, {})
entry = data["skills"]["entries"][skill_name]
entry.setdefault("enabled", True)
entry.setdefault("env", {})
entry["env"].setdefault("NOTEBOOKLM_MCP_CLI_PATH", nlm_path)
entry["env"].setdefault("PATH", f"{target_home}/.local/bin:/usr/local/bin:/usr/bin:/bin")

cfg_path.write_text(json.dumps(data, indent=2) + "\\n")
PY

sudo chown "${TARGET_USER}":"${TARGET_USER}" "${OPENCLOW_CFG}" || true

echo "[7/7] Setting up systemd integration (optional)..."

sudo mkdir -p /etc/openclaw
sudo touch "${AUTH_FILE}"
sudo chown root:root "${AUTH_FILE}"

if ! getent group openclaw >/dev/null 2>&1; then
  sudo groupadd openclaw
fi
sudo usermod -aG openclaw "${TARGET_USER}" || true
sudo chgrp openclaw "${AUTH_FILE}"
sudo chmod 0640 "${AUTH_FILE}"

if [[ -n "${OPENCLOW_SERVICE}" ]]; then
  sudo mkdir -p "/etc/systemd/system/${OPENCLOW_SERVICE}.d"
  cat > "/tmp/notebooklm-dropin.conf" <<EOF
[Service]
Environment=NOTEBOOKLM_MCP_CLI_PATH=${NLM_STORAGE}
Environment=NOTEBOOKLM_AUTH_FILE=${AUTH_FILE}
ExecStartPre=${INJECT_BIN}
EOF
  sudo mv "/tmp/notebooklm-dropin.conf" "/etc/systemd/system/${OPENCLOW_SERVICE}.d/notebooklm.conf"
  sudo systemctl daemon-reload
  echo "Installed systemd drop-in: /etc/systemd/system/${OPENCLOW_SERVICE}.d/notebooklm.conf"
  echo "Restarting service: ${OPENCLOW_SERVICE}"
  sudo systemctl restart "${OPENCLOW_SERVICE}" || true
else
  echo "No --service provided. Skipping systemd drop-in."
fi

cat <<EOF

Bootstrap completed.

Next required step (you must do this once):
1) Put your NotebookLM auth JSON at:
   ${AUTH_FILE}
   (keep permissions 640 root:openclaw)

Then run:
  sudo -u ${TARGET_USER} -H NOTEBOOKLM_MCP_CLI_PATH="${NLM_STORAGE}" NOTEBOOKLM_AUTH_FILE="${AUTH_FILE}" ${INJECT_BIN}
  sudo -u ${TARGET_USER} -H NOTEBOOKLM_MCP_CLI_PATH="${NLM_STORAGE}" nlm login --check

Telegram tests (after OpenClaw restart):
  /nlm login --check
  /nlm notebook list --json

EOF

```

