---
name: auto-drive
description: Upload and download files to Autonomys Network permanent decentralized storage via Auto-Drive. Save memories as a linked-list chain for resurrection — rebuild full agent context from a single CID.
metadata:
  openclaw:
    emoji: "🧬"
    primaryEnv: AUTO_DRIVE_API_KEY
    requires:
      bins: ["curl", "jq", "file"]
      env: ["AUTO_DRIVE_API_KEY"]
    install:
      - id: jq-brew
        kind: brew
        formula: jq
        bins: ["jq"]
        label: "Install jq (brew)"
---

# Auto-Drive Skill

Permanent decentralized storage on the Autonomys Network with linked-list memory chains for agent resurrection.

## What This Skill Does

1. **Upload files** to Auto-Drive and get back a CID (Content Identifier) — a permanent, immutable address on the Autonomys distributed storage network.
2. **Download files** from Auto-Drive using a CID — uses the authenticated API if a key is set, otherwise falls back to the public gateway.
3. **Save memories as a chain** — each memory entry is a JSON experience with a `header.previousCid` pointer, forming a linked list stored permanently on-chain.
4. **Resurrect from a chain** — given the latest CID, walk the chain backwards to reconstruct full agent history.

## When To Use This Skill

- User says "save this to Auto-Drive" or "upload to Autonomys" or "store permanently"
- User says "download from Auto-Drive" or provides a CID to retrieve
- User says "save memory", "remember this permanently", or "checkpoint"
- User says "resurrect", "recall chain", "rebuild memory", or "load history"
- Any time the user wants data stored permanently and immutably on a decentralized network

## Configuration

### API Key

Requires an `AUTO_DRIVE_API_KEY`. Run the guided setup script for the easiest path:

```bash
scripts/setup-auto-drive.sh
```

This opens [explorer.ai3.storage](https://explorer.ai3.storage/mainnet/drive/developers) in your browser, prompts for the key, saves it to `~/.openclaw/.env`, and verifies the connection.

**Manual setup:**

1. Navigate to **https://explorer.ai3.storage** (not `ai3.storage` — that's just the landing page)
2. Check authentication: if the sidebar shows a "Log In" button or lock icons on My Files / Profile / Developers, you are not signed in
3. **AI agent note:** You cannot complete OAuth yourself. Open the browser for the user and ask them to sign in via Google, GitHub, or Discord. Once the user confirms they're signed in, take over — or simply ask the user to paste the API key directly
4. Once authenticated, click **Developers** in the left sidebar
5. Click **Create API Key** and copy the generated key

Then set the key via:

- **Environment:** `export AUTO_DRIVE_API_KEY=your_key_here`
- **OpenClaw config:** `skills.entries.auto-drive.apiKey`

The API key is required for uploading, saving memories, and recalling the memory chain. It is optional for general file downloads — without it, the public gateway is used and files are returned as stored (i.e. compressed files will not be decompressed).

## Core Operations

### Upload a File

```bash
scripts/autodrive-upload.sh <filepath> [--json] [--compress]
```

Uploads a file to Auto-Drive mainnet using the 3-step upload protocol (single chunk).
Returns the CID on stdout. Requires `AUTO_DRIVE_API_KEY`.

- `--json` — force MIME type to `application/json`
- `--compress` — enable ZLIB compression

### Download a File

```bash
scripts/autodrive-download.sh <cid> [output_path]
```

Downloads a file by CID. Uses the authenticated API if `AUTO_DRIVE_API_KEY` is set (decompresses server-side), otherwise uses the public gateway (files returned as stored). If `output_path` is omitted, outputs to stdout.

### Save a Memory Entry

```bash
scripts/autodrive-save-memory.sh <data_file_or_string> [--agent-name NAME] [--state-file PATH]
```

Creates a memory experience with the Autonomys Agents header/data structure:

```json
{
  "header": {
    "agentName": "my-agent",
    "agentVersion": "1.0.0",
    "timestamp": "2026-02-14T00:00:00.000Z",
    "previousCid": "bafk...or null"
  },
  "data": {
    "type": "memory",
    "content": "..."
  }
}
```

- If the first argument is a **file path**, its JSON contents become the `data` payload.
- If the first argument is a **plain string**, it is wrapped as `{"type": "memory", "content": "..."}`.
- `--agent-name` — set the agent name in the header (default: `openclaw-agent` or `$AGENT_NAME`)
- `--state-file` — override the state file location

Uploads to Auto-Drive and updates the state file with the new head CID. Also pins the latest CID to `MEMORY.md` if that file exists in the workspace.

Returns structured JSON on stdout:

```json
{"cid": "bafk...", "previousCid": "bafk...", "chainLength": 5}
```

### Recall the Full Chain

```bash
scripts/autodrive-recall-chain.sh [cid] [--limit N] [--output-dir DIR]
```

If no CID is given, reads the latest CID from the state file.
Walks the linked list from newest to oldest, outputting each experience as JSON.

- `--limit N` — maximum entries to retrieve (default: 50)
- `--output-dir DIR` — save each entry as a numbered JSON file instead of printing to stdout

Supports both `header.previousCid` (Autonomys Agents format) and root-level `previousCid` for backward compatibility.

This is the **resurrection** mechanism: a new agent instance only needs one CID to rebuild its entire memory.

## The Resurrection Concept

Every memory saved gets a unique CID and points back to the previous one:

```
Experience #3 (CID: bafk...xyz)
  → header.previousCid: bafk...def (Experience #2)
    → header.previousCid: bafk...abc (Experience #1)
      → header.previousCid: null (genesis)
```

If the agent's server dies, a new instance only needs the last CID to walk the entire chain and reconstruct full context. It's version control for consciousness, stored permanently on the Autonomys Network.

## Usage Examples

**User:** "Upload my report to Auto-Drive"
→ Run `scripts/autodrive-upload.sh /path/to/report.pdf`
→ Report back the CID and gateway link

**User:** "Upload with compression"
→ Run `scripts/autodrive-upload.sh /path/to/data.json --json --compress`

**User:** "Save a memory that we decided to use React for the frontend"
→ Run `scripts/autodrive-save-memory.sh "Decision: using React for frontend. Reason: team familiarity and component reuse."`

**User:** "Save a structured memory"
→ Create a JSON file, then run `scripts/autodrive-save-memory.sh /tmp/milestone.json --agent-name my-agent`

**User:** "Resurrect my memory chain"
→ Run `scripts/autodrive-recall-chain.sh`
→ Display the full history from genesis to present

**User:** "Download bafk...abc from Autonomys"
→ Run `scripts/autodrive-download.sh bafk...abc ./downloaded_file`

## Important Notes

- All data stored on Auto-Drive is **permanent and public** by default. Do not store secrets, private keys, or sensitive personal data.
- The free API key has a **20 MB per month upload limit** on mainnet. Downloads are unlimited. Check remaining credits via `GET /accounts/@me` or run `scripts/verify-setup.sh`.
- An API key is required for uploads, memory saves, and chain recall. General file downloads work without one via the public gateway, but compressed files will not be decompressed.
- The memory state file tracks `lastCid`, `lastUploadTimestamp`, and `chainLength`. Back up the `lastCid` value — it's your resurrection key.
- The `autodrive-save-memory.sh` script **automatically pins the latest CID to `MEMORY.md`** if the file exists in the workspace. It creates an `## Auto-Drive Chain` section and updates it on each save. You do not need to track the latest CID in MEMORY.md manually — the script handles this.
- Files are uploaded in a single chunk. The free tier's 20 MB/month limit is effectively a per-file ceiling — keep individual uploads well under that to preserve your monthly budget.
- Gateway URL for any file: `https://gateway.autonomys.xyz/file/<CID>`
- For true resurrection resilience, consider anchoring the latest CID on-chain via the Autonomys EVM — this makes recovery possible without keeping track of the head CID yourself. See [openclaw-memory-chain](https://github.com/autojeremy/openclaw-memory-chain) for an example contract implementation.

## [Additional Markdown]

### references/autodrive-api.md

# Auto-Drive API Reference

## Base URLs

- **API (uploads, objects, accounts - requires key):** `https://mainnet.auto-drive.autonomys.xyz/api`
- **Download API:** `https://public.auto-drive.autonomys.xyz/api`
- **Public Gateway (no key):** `https://gateway.autonomys.xyz`
- **Dashboard & Key Management:** `https://ai3.storage` — sign in with Google/GitHub, then Developers → Create API Key

## Authentication

All API requests (uploads, file management) require:

```
Authorization: Bearer <AUTO_DRIVE_API_KEY>
X-Auth-Provider: apikey
```

Gateway downloads are public and need no auth.

## Upload Flow (3 steps)

### 1. Create upload

```
POST /uploads/file
Content-Type: application/json
Body: {"filename": "name.ext", "mimeType": "application/octet-stream", "uploadOptions": {}}
Note: For compression use {"uploadOptions": {"compression": {"algorithm": "ZLIB"}}}
Response: {"id": "<uploadId>"}
```

### 2. Upload chunk(s)

```
POST /uploads/file/<uploadId>/chunk
Content-Type: multipart/form-data
Fields: file (binary), index (integer, start at 0)
```

### 3. Complete upload

```
POST /uploads/<uploadId>/complete
Response: {"cid": "<cid>"}
```

## Download

### Via Download API

```
GET https://public.auto-drive.autonomys.xyz/api/downloads/<cid>
Response: binary stream (decompresses server-side if compressed)
Note: Auth is optional. Authenticated requests get user-level access; unauthenticated
      requests are limited to ~100 MiB per file (exact limit may vary).
```

### Via Gateway (public, no auth needed)

```
GET https://gateway.autonomys.xyz/file/<cid>
Note: No decompression — files returned as stored.
```

## Object Operations

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/objects/roots` | GET | List root objects (query: scope, limit, offset) |
| `/objects/search?cid=<query>` | GET | Search by CID or name |
| `/objects/<cid>/summary` | GET | Get object summary |
| `/objects/<cid>/metadata` | GET | Get object metadata |
| `/objects/<cid>/status` | GET | Get upload status |
| `/objects/<cid>/delete` | POST | Soft-delete object |
| `/objects/<cid>/restore` | POST | Restore deleted object |
| `/objects/<cid>/publish` | POST | Publish object |

## Account

```
GET /accounts/@me
Returns: account info, limits, credits
```

## Free Tier Limits

The free API key from ai3.storage includes a **20 MB per month upload limit** on mainnet. Downloads via the public gateway are unlimited. If uploads start failing mid-month, the agent has likely hit this cap. The agent can check remaining credits via `GET /accounts/@me`.

## CIDs (Content Identifiers)

Every upload returns a CID — a unique, content-addressed hash. The same content always produces the same CID. CIDs are permanent; data stored on the Autonomys DSN cannot be deleted.

## SDK Alternative

For TypeScript/JavaScript projects, the `@autonomys/auto-drive` npm package provides a typed SDK:

```ts
import { createAutoDriveApi, fs } from '@autonomys/auto-drive'
import { NetworkId } from '@autonomys/auto-utils'

const api = createAutoDriveApi({ apiKey: 'your-key', network: NetworkId.MAINNET })
const cid = await fs.uploadFileFromFilepath(api, './file.txt', { compression: true })
```

### references/autonomys-network.md

# Autonomys Network Overview

## What Is It

Autonomys is an L1 blockchain (like Bitcoin or Ethereum, but different). Its superpower is permanent storage — when you put data on it, that data stays there forever as part of how the network operates.

It's not stored on servers or special storage nodes. It's distributed across the network — hundreds of users ("farmers") running plain old commodity hardware and pledging disk space. The consensus mechanism is Proof-of-Archival-Storage (PoAS).

## Auto-Drive

Auto-Drive is the developer-facing storage interface built on top of the Autonomys Distributed Storage Network (DSN). It works like a decentralized version of file hosting:

- **Upload** any file → get a CID
- **Download** any file → use the CID
- **Permanent** — data doesn't expire
- **Content-addressed** — same content = same CID

Your agent can get its own free API key at https://ai3.storage (sign in with Google/GitHub → Developers → Create API Key).

## Key Links

- Auto-Drive Dashboard: https://ai3.storage
- Public Gateway: https://gateway.autonomys.xyz
- API Docs: https://mainnet.auto-drive.autonomys.xyz/api/docs
- SDK Docs: https://develop.autonomys.xyz/sdk/auto-drive/overview_setup
- GitHub (Auto SDK): https://github.com/autonomys/auto-sdk
- GitHub (Auto-Drive): https://github.com/autonomys/auto-drive

## Autonomys Agents Framework

The Autonomys Agents framework (https://github.com/autonomys/autonomys-agents) is an experimental system for building AI agents that maintain permanent memory on the Autonomys Network. Key features:

- Agents store experiences as linked-list entries on-chain
- Each experience gets a CID pointing to the previous one
- "Resurrection" reconstructs an agent's full history from one CID
- Supports multiple LLM providers (Anthropic, OpenAI, DeepSeek, etc.)
- YAML-based character system for agent personalities

This skill brings the core storage and resurrection capabilities from that framework into any OpenClaw agent.

### references/memory-chain.md

# Memory Chain & Resurrection Pattern

## Concept

Agent memories are stored as a **linked list on permanent decentralized storage**. Each memory entry is a JSON experience containing a `header.previousCid` pointer to the entry before it.

This means an agent can be fully reconstructed from a single piece of information: the CID of its most recent experience.

## Experience Structure

Each memory node follows the Autonomys Agents format:

```json
{
  "header": {
    "agentName": "openclaw-agent",
    "agentVersion": "1.0.0",
    "timestamp": "2026-02-13T21:00:00.000Z",
    "previousCid": "bafk...previous_entry_cid"
  },
  "data": {
    "type": "memory",
    "content": "The decision or observation to remember"
  }
}
```

The first entry (genesis) has `header.previousCid: null`.

The `data` field is flexible — it can contain any JSON structure. When saving a plain string via the save-memory script, it is wrapped as `{"type": "memory", "content": "..."}`. When saving a JSON file, the file's contents become the `data` field directly.

## Chain Traversal

To resurrect:

1. Start with the head CID (the most recent experience)
2. Download the JSON from that CID
3. Read `header.previousCid`
4. Download that entry
5. Repeat until `header.previousCid` is `null`
6. You now have the complete history from newest to oldest

The recall script also supports root-level `previousCid` for backward compatibility with older chain formats.

## Why This Works

- **Immutable:** Once stored, a CID's content never changes
- **Permanent:** The Autonomys DSN stores data as part of consensus — it doesn't expire
- **Self-referencing:** Each entry contains everything needed to find the rest
- **Portable:** Any system with HTTP access can walk the chain
- **Verifiable:** CIDs are content-addressed hashes — tamper-proof by design

## Local State

The state file (default: `$OPENCLAW_WORKSPACE/memory/autodrive-state.json`) tracks the current chain head:

```json
{
  "lastCid": "bafk...latest",
  "lastUploadTimestamp": "2026-02-13T21:00:00.000Z",
  "chainLength": 5
}
```

**Back up the `lastCid` value.** It's the single key to your agent's entire history.

## On-Chain CID Registry (Optional)

For true resurrection resilience — surviving even the loss of all local state — store the latest CID in a smart contract on Autonomys EVM. See the companion project: [openclaw-memory-chain](https://github.com/autojeremy/openclaw-memory-chain).

The contract is at `0x51DAedAFfFf631820a4650a773096A69cB199A3c` on Autonomys Mainnet (Chain ID 870). It provides:

- `updateHead(string cid)` — write your latest CID (scoped to your wallet)
- `getHead(address agent)` — read any agent's chain head

## Origin

This pattern comes from the Autonomys Agents framework (github.com/autonomys/autonomys-agents), where agents store "experiences" as on-chain linked lists. The framework calls this process "resurrection" — walking the chain from any CID back to genesis to rebuild full agent context.

Reference implementation paths:

- `core/src/blockchain/agentExperience/autoDrive.ts` — upload/download experiences
- `core/src/blockchain/agentExperience/cidManager.ts` — CID chain management (local + on-chain)
- `core/src/blockchain/agentExperience/types.ts` — type definitions


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "emilfattakhov",
  "slug": "auto-drive",
  "displayName": "auto-drive",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1772030585849,
    "commit": "https://github.com/openclaw/skills/commit/d77b591710a79786089cbe99d0109529a9db9a9e"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771610260076,
      "commit": "https://github.com/openclaw/skills/commit/6c5c87304caafd1a94206702f03259e8ef9c8f44"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1771452860454,
      "commit": "https://github.com/openclaw/skills/commit/06bbcc94677135dbc56f0e767f399e9c38444bdd"
    }
  ]
}
```

### scripts/_lib.sh

```shell
#!/usr/bin/env bash
# Shared helpers for Auto-Drive scripts.  Source this file; do not execute it.
# Usage: source "$(dirname "$0")/_lib.sh"

# -- Constants ----------------------------------------------------------------

AD_API_BASE="https://mainnet.auto-drive.autonomys.xyz/api"
AD_OPENCLAW_DIR="${OPENCLAW_DIR:-$HOME/.openclaw}"
AD_ENV_FILE="$AD_OPENCLAW_DIR/.env"
AD_CONFIG_FILE="$AD_OPENCLAW_DIR/openclaw.json"

GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m'

# -- Functions ----------------------------------------------------------------

# Verify an API key against the Auto-Drive accounts endpoint.
# On success, sets AD_VERIFY_BODY with the JSON response.
# On failure, prints an error to stderr and returns 1.
# Usage: autodrive_verify_key "$API_KEY"
autodrive_verify_key() {
  local key="$1"
  echo "Verifying API key..."
  local response http_code body
  response=$(curl -sS -w "\n%{http_code}" "$AD_API_BASE/accounts/@me" \
    -H "Authorization: Bearer $key" \
    -H "X-Auth-Provider: apikey")
  http_code=$(echo "$response" | tail -1)
  body=$(echo "$response" | sed '$d')

  if [[ "$http_code" -lt 200 || "$http_code" -ge 300 ]]; then
    echo -e "${RED}Error: API key verification failed (HTTP $http_code).${NC}" >&2
    echo "$body" >&2
    return 1
  fi
  AD_VERIFY_BODY="$body"
  echo -e "${GREEN}✓ API key verified${NC}"
}

# Save an API key to openclaw.json and .env.
# Creates $AD_OPENCLAW_DIR if it doesn't exist.
# Temp files are cleaned up on exit via trap.
# Usage: autodrive_save_key "$API_KEY"
autodrive_save_key() {
  local key="$1"

  mkdir -p "$AD_OPENCLAW_DIR"
  chmod 700 "$AD_OPENCLAW_DIR"

  # Collect temp files for cleanup
  _AD_TMPS=()
  trap 'rm -f "${_AD_TMPS[@]}"' EXIT

  # --- openclaw.json ---------------------------------------------------------
  # Write to .apiKey (not .env.AUTO_DRIVE_API_KEY) — the skill declares
  # primaryEnv: AUTO_DRIVE_API_KEY, so the gateway maps .apiKey to that
  # env var automatically.  This matches the documented config path:
  # skills.entries.auto-drive.apiKey
  if [[ ! -f "$AD_CONFIG_FILE" ]]; then
    local newtmp
    newtmp=$(mktemp)
    _AD_TMPS+=("$newtmp")
    jq -n --arg key "$key" \
      '{"skills": {"entries": {"auto-drive": {"enabled": true, "apiKey": $key}}}}' \
      > "$newtmp" && mv "$newtmp" "$AD_CONFIG_FILE"
    chmod 600 "$AD_CONFIG_FILE"
  else
    local jsontmp
    jsontmp=$(mktemp)
    _AD_TMPS+=("$jsontmp")
    jq --arg key "$key" \
      '.skills //= {} | .skills.entries //= {} | .skills.entries["auto-drive"] //= {} | .skills.entries["auto-drive"].apiKey = $key | .skills.entries["auto-drive"].enabled = true' \
      "$AD_CONFIG_FILE" > "$jsontmp" && mv "$jsontmp" "$AD_CONFIG_FILE"
    chmod 600 "$AD_CONFIG_FILE"
  fi
  echo -e "${GREEN}✓ Saved to $AD_CONFIG_FILE${NC}"

  # --- .env ------------------------------------------------------------------
  # Remove any existing AUTO_DRIVE_API_KEY lines first to prevent duplicates,
  # then append exactly one entry.
  if [[ -f "$AD_ENV_FILE" ]]; then
    local sedtmp
    sedtmp=$(mktemp)
    _AD_TMPS+=("$sedtmp")
    sed '/^AUTO_DRIVE_API_KEY=/d' "$AD_ENV_FILE" > "$sedtmp" && mv "$sedtmp" "$AD_ENV_FILE"
  fi
  # Single-quote the value so characters like #, $, and backticks are
  # preserved literally when the .env file is later sourced by bash.
  local safe_key="${key//\'/\'\\\'\'}"
  echo "AUTO_DRIVE_API_KEY='${safe_key}'" >> "$AD_ENV_FILE"
  chmod 600 "$AD_ENV_FILE"
  echo -e "${GREEN}✓ Saved to $AD_ENV_FILE${NC}"
}
```

### scripts/autodrive-download.sh

```shell
#!/usr/bin/env bash
# Download a file from Auto-Drive by CID
# Usage: autodrive-download.sh <cid> [output_path]
# Tries the public download API first (handles server-side decompression); falls back to
# the public gateway if the API fails. Auth headers are sent when AUTO_DRIVE_API_KEY is set.
# If output_path is omitted, outputs to stdout.

set -euo pipefail

CID="${1:?Usage: autodrive-download.sh <cid> [output_path]}"
OUTPUT="${2:-}"

# Validate CID format
if [[ ! "$CID" =~ ^baf[a-z2-7]+$ ]]; then
  echo "Error: Invalid CID format: $CID" >&2
  exit 1
fi

# Validate output path: reject traversal, resolve physically, verify within $HOME.
if [[ -n "$OUTPUT" ]]; then
  if [[ "$OUTPUT" == *..* ]]; then
    echo "Error: Output path must not contain '..': $OUTPUT" >&2; exit 1
  fi
  OUTPUT_DIR_PART="$(dirname "$OUTPUT")"
  OUTPUT_BASE="$(basename "$OUTPUT")"
  OUTPUT_RESOLVED="$(cd "$OUTPUT_DIR_PART" 2>/dev/null && pwd -P)/$OUTPUT_BASE" || {
    echo "Error: Could not resolve output path — directory does not exist: $OUTPUT_DIR_PART" >&2; exit 1
  }
  HOME_REAL="$(cd "$HOME" && pwd -P)"
  if [[ "$OUTPUT_RESOLVED" != "$HOME_REAL/"* ]]; then
    echo "Error: Output path must be within home directory" >&2
    exit 1
  fi
  OUTPUT="$OUTPUT_RESOLVED"
fi

GATEWAY="https://gateway.autonomys.xyz"
DOWNLOAD_API="https://public.auto-drive.autonomys.xyz/api"

download_to_file() {
  local URL="$1" DEST="$2"
  shift 2
  RESPONSE=$(curl -sS -w "\n%{http_code}" "$URL" "$@" -o "$DEST")
  echo "$RESPONSE" | tail -1
}

# Send auth headers when API key is available (gives user-level access);
# the download API is public either way and handles server-side decompression.
AUTH_ARGS=()
if [[ -n "${AUTO_DRIVE_API_KEY:-}" ]]; then
  AUTH_ARGS=(-H "Authorization: Bearer $AUTO_DRIVE_API_KEY" -H "X-Auth-Provider: apikey")
fi

if [[ -z "$OUTPUT" ]]; then
  # Output to stdout — try download API first, fall back to gateway
  curl -sS --fail "$DOWNLOAD_API/downloads/$CID" "${AUTH_ARGS[@]}" 2>/dev/null \
    || curl -sS --fail "$GATEWAY/file/$CID"
else
  # Output to file — check HTTP codes for proper error reporting
  HTTP_CODE=$(download_to_file "$DOWNLOAD_API/downloads/$CID" "$OUTPUT" "${AUTH_ARGS[@]}")
  if [[ "$HTTP_CODE" -ge 200 && "$HTTP_CODE" -lt 300 ]]; then
    echo "Saved to: $OUTPUT" >&2
  else
    echo "Error: API download failed (HTTP $HTTP_CODE) — trying gateway" >&2
    HTTP_CODE=$(download_to_file "$GATEWAY/file/$CID" "$OUTPUT")
    if [[ "$HTTP_CODE" -lt 200 || "$HTTP_CODE" -ge 300 ]]; then
      echo "Error: Gateway download also failed (HTTP $HTTP_CODE)" >&2
      rm -f "$OUTPUT"
      exit 1
    fi
    echo "Saved to: $OUTPUT (via gateway)" >&2
  fi
fi
```

### scripts/autodrive-recall-chain.sh

```shell
#!/usr/bin/env bash
# Traverse the memory chain from a CID, downloading each experience
# Usage: autodrive-recall-chain.sh [cid] [--limit N] [--output-dir DIR]
# Output: Each experience as JSON to stdout (newest first), or to files in output dir
# Env: AUTO_DRIVE_API_KEY (required — memories are stored compressed by default and the authenticated API decompresses server-side)

set -euo pipefail

DOWNLOAD_API="https://public.auto-drive.autonomys.xyz/api"

# First arg can be a CID or a flag — if no CID given, try state file
CID=""
LIMIT=50
OUTPUT_DIR=""

# Parse arguments
ARGS=("$@")
IDX=0
while [[ $IDX -lt ${#ARGS[@]} ]]; do
  case "${ARGS[$IDX]}" in
    --limit)
      # Bounds check: ensure a value was provided after the flag
      # Prevents array out-of-bounds access and crashes with set -u
      if [[ $((IDX + 1)) -ge ${#ARGS[@]} ]]; then
        echo "Error: --limit requires a value" >&2
        exit 1
      fi
      LIMIT="${ARGS[$((IDX+1))]}"
      # Validate it's a positive integer to prevent comparison errors in the loop
      # Without this, --limit abc would cause "integer expression expected" errors
      if ! [[ "$LIMIT" =~ ^[0-9]+$ ]] || [[ "$LIMIT" -lt 1 ]]; then
        echo "Error: --limit must be a positive integer, got: $LIMIT" >&2
        exit 1
      fi
      IDX=$((IDX + 2))
      ;;
    --output-dir)
      # Bounds check: ensure a value was provided after the flag
      if [[ $((IDX + 1)) -ge ${#ARGS[@]} ]]; then
        echo "Error: --output-dir requires a value" >&2
        exit 1
      fi
      OUTPUT_DIR="${ARGS[$((IDX+1))]}"
      IDX=$((IDX + 2))
      ;;
    *)
      if [[ -z "$CID" ]]; then
        CID="${ARGS[$IDX]}"
      fi
      IDX=$((IDX + 1))
      ;;
  esac
done

# If no CID from args, try state file
if [[ -z "$CID" ]]; then
  STATE_FILE="${OPENCLAW_WORKSPACE:-$HOME/.openclaw/workspace}/memory/autodrive-state.json"
  if [[ -f "$STATE_FILE" ]]; then
    CID=$(jq -r '.lastCid // empty' "$STATE_FILE" 2>/dev/null || true)
  fi
  if [[ -z "$CID" ]]; then
    echo "Error: No CID provided and no state file found." >&2
    echo "Usage: autodrive-recall-chain.sh <cid> [--limit N] [--output-dir DIR]" >&2
    exit 1
  fi
fi

# Validate CID format
if [[ ! "$CID" =~ ^baf[a-z2-7]+$ ]]; then
  echo "Error: Invalid CID format: $CID" >&2
  exit 1
fi

if [[ -z "${AUTO_DRIVE_API_KEY:-}" ]]; then
  echo "Error: AUTO_DRIVE_API_KEY not set." >&2
  echo "Get a free key at https://ai3.storage (sign in with Google/GitHub → Developers → Create API Key)" >&2
  exit 1
fi

if [[ -n "$OUTPUT_DIR" ]]; then
  # Validate output directory: reject traversal, verify within $HOME before
  # and after creation (to catch symlinks that resolve outside $HOME).
  if [[ "$OUTPUT_DIR" == *..* ]]; then
    echo "Error: Output directory must not contain '..': $OUTPUT_DIR" >&2; exit 1
  fi
  HOME_REAL="$(cd "$HOME" && pwd -P)"
  # Pre-creation check: convert to absolute, normalize $HOME to physical path.
  if [[ "$OUTPUT_DIR" != /* ]]; then
    OUTPUT_DIR_CHECK="$(pwd -P)/$OUTPUT_DIR"
  else
    OUTPUT_DIR_CHECK="$OUTPUT_DIR"
  fi
  if [[ "$OUTPUT_DIR_CHECK" == "$HOME/"* ]]; then
    OUTPUT_DIR_CHECK="$HOME_REAL/${OUTPUT_DIR_CHECK#"$HOME/"}"
  elif [[ "$OUTPUT_DIR_CHECK" == "$HOME" ]]; then
    OUTPUT_DIR_CHECK="$HOME_REAL"
  fi
  if [[ "$OUTPUT_DIR_CHECK" != "$HOME_REAL" && "$OUTPUT_DIR_CHECK" != "$HOME_REAL/"* ]]; then
    echo "Error: Output directory must be within home directory" >&2
    exit 1
  fi
  mkdir -p "$OUTPUT_DIR_CHECK"
  OUTPUT_DIR="$(cd "$OUTPUT_DIR_CHECK" && pwd -P)"
  # Post-creation check: re-validate physical path to catch internal symlinks.
  if [[ "$OUTPUT_DIR" != "$HOME_REAL" && "$OUTPUT_DIR" != "$HOME_REAL/"* ]]; then
    echo "Error: Output directory resolves outside home directory (symlink?)" >&2
    exit 1
  fi
fi

echo "=== MEMORY CHAIN RESURRECTION ===" >&2
echo "Starting from: $CID" >&2
echo "" >&2

COUNT=0
VISITED=""
while [[ -n "$CID" && "$CID" != "null" && $COUNT -lt $LIMIT ]]; do
  # Detect cycles — bail if we've seen this CID before (bash 3.2 compatible)
  if echo "$VISITED" | grep -qF "|$CID|"; then
    echo "Warning: Cycle detected at CID $CID — stopping traversal" >&2
    break
  fi
  VISITED="$VISITED|$CID|"

  # Download via authenticated API (handles decompression server-side).
  EXPERIENCE=$(curl -sS --fail \
    "$DOWNLOAD_API/downloads/$CID" \
    -H "Authorization: Bearer $AUTO_DRIVE_API_KEY" \
    -H "X-Auth-Provider: apikey" 2>/dev/null \
    || true)

  # Fall back to public gateway if the API fails.
  # Memories are uploaded with --compress (ZLIB), and the gateway returns raw bytes,
  # so we must decompress client-side. Pipe curl directly into the decompressor to
  # avoid bash variables stripping null bytes from the binary stream.
  if [[ -z "$EXPERIENCE" ]] || ! echo "$EXPERIENCE" | jq empty 2>/dev/null; then
    GATEWAY_URL="https://gateway.autonomys.xyz/file/$CID"
    # Try as JSON first (uncompressed files are safe in bash variables)
    EXPERIENCE=$(curl -sS --fail "$GATEWAY_URL" 2>/dev/null || true)
    if [[ -n "$EXPERIENCE" ]] && echo "$EXPERIENCE" | jq empty 2>/dev/null; then
      echo "[$COUNT] Fetched $CID via gateway" >&2
    else
      # ZLIB compressed — pipe curl directly into decompressor (no intermediate variable)
      EXPERIENCE=""
      if command -v python3 &>/dev/null; then
        EXPERIENCE=$(curl -sS --fail "$GATEWAY_URL" 2>/dev/null \
          | python3 -c "import sys,zlib;sys.stdout.buffer.write(zlib.decompress(sys.stdin.buffer.read()))" 2>/dev/null || true)
      fi
      if [[ -z "$EXPERIENCE" ]] && command -v perl &>/dev/null; then
        EXPERIENCE=$(curl -sS --fail "$GATEWAY_URL" 2>/dev/null \
          | perl -MCompress::Zlib -e 'undef $/;my $d=uncompress(<STDIN>);print $d if defined $d' 2>/dev/null || true)
      fi
      if [[ -n "$EXPERIENCE" ]]; then
        echo "[$COUNT] Fetched $CID via gateway (decompressed client-side)" >&2
      fi
    fi
  fi

  if [[ -z "$EXPERIENCE" ]]; then
    echo "Error: Failed to download CID $CID via API and gateway — chain broken at depth $((COUNT + 1))" >&2
    break
  fi

  # Validate JSON
  if ! echo "$EXPERIENCE" | jq empty 2>/dev/null; then
    echo "Warning: Non-JSON response for CID $CID — chain broken at depth $((COUNT + 1))" >&2
    echo "Response preview: $(echo "$EXPERIENCE" | head -c 200)" >&2
    break
  fi

  if [[ -n "$OUTPUT_DIR" ]]; then
    echo "$EXPERIENCE" > "$OUTPUT_DIR/$(printf '%04d' $COUNT)-$CID.json"
    echo "[$COUNT] Saved $CID" >&2
  else
    echo "$EXPERIENCE"
  fi

  # Follow the chain — check header.previousCid first (Autonomys Agents format),
  # then fall back to root-level previousCid for compatibility
  PREV=$(echo "$EXPERIENCE" | jq -r '.header.previousCid // .previousCid // empty' 2>/dev/null || true)
  CID="${PREV:-}"
  # Validate next CID in chain
  if [[ -n "$CID" && "$CID" != "null" && ! "$CID" =~ ^baf[a-z2-7]+$ ]]; then
    echo "Warning: Invalid CID format in chain: $CID — stopping traversal" >&2
    break
  fi
  COUNT=$((COUNT + 1))
done

echo "" >&2
echo "=== CHAIN COMPLETE ===" >&2
echo "Total memories recalled: $COUNT" >&2
if [[ $COUNT -ge $LIMIT ]]; then
  echo "Warning: Hit limit of $LIMIT entries. Use --limit N to retrieve more." >&2
fi
```

### scripts/autodrive-save-memory.sh

```shell
#!/usr/bin/env bash
# Save a memory experience to Auto-Drive as part of the linked list chain
# Usage: autodrive-save-memory.sh <data_file_or_string> [--agent-name NAME] [--state-file PATH]
# Env: AUTO_DRIVE_API_KEY (required)
# Output: JSON with cid, previousCid, chainLength (stdout)
#
# If the first argument is a file path, its contents are used as the data payload.
# If the first argument is a plain string, it is wrapped as {"type":"memory","content":"..."}.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
INPUT="${1:?Usage: autodrive-save-memory.sh <data_file_or_string> [--agent-name NAME] [--state-file PATH]}"
AGENT_NAME="${AGENT_NAME:-openclaw-agent}"
STATE_FILE="${OPENCLAW_WORKSPACE:-$HOME/.openclaw/workspace}/memory/autodrive-state.json"
STATE_FILE_EXPLICIT=false

shift
while [[ $# -gt 0 ]]; do
  case "$1" in
    --agent-name)
      if [[ $# -lt 2 ]]; then echo "Error: --agent-name requires a value" >&2; exit 1; fi
      AGENT_NAME="$2"; shift 2 ;;
    --state-file)
      if [[ $# -lt 2 ]]; then echo "Error: --state-file requires a value" >&2; exit 1; fi
      STATE_FILE="$2"; STATE_FILE_EXPLICIT=true; shift 2 ;;
    *) shift ;;
  esac
done

# Validate explicit --state-file: reject traversal, resolve physically, verify within $HOME.
# Skipped for the default path which derives from a trusted env var.
if [[ "$STATE_FILE_EXPLICIT" == true ]]; then
  if [[ "$STATE_FILE" == *..* ]]; then
    echo "Error: State file path must not contain '..': $STATE_FILE" >&2; exit 1
  fi
  HOME_REAL="$(cd "$HOME" && pwd -P)"
  # Convert to absolute, normalize $HOME to physical path.
  if [[ "$STATE_FILE" != /* ]]; then
    STATE_FILE_CHECK="$(pwd -P)/$STATE_FILE"
  else
    STATE_FILE_CHECK="$STATE_FILE"
  fi
  if [[ "$STATE_FILE_CHECK" == "$HOME/"* ]]; then
    STATE_FILE_CHECK="$HOME_REAL/${STATE_FILE_CHECK#"$HOME/"}"
  elif [[ "$STATE_FILE_CHECK" == "$HOME" ]]; then
    STATE_FILE_CHECK="$HOME_REAL"
  fi
  # Resolve parent physically if it exists (catches symlinks).
  STATE_FILE_DIR="$(dirname "$STATE_FILE_CHECK")"
  STATE_FILE_BASE="$(basename "$STATE_FILE_CHECK")"
  if [[ -d "$STATE_FILE_DIR" ]]; then
    STATE_FILE_CHECK="$(cd "$STATE_FILE_DIR" && pwd -P)/$STATE_FILE_BASE"
  fi
  if [[ "$STATE_FILE_CHECK" != "$HOME_REAL/"* ]]; then
    echo "Error: State file path must be within home directory" >&2
    exit 1
  fi
  STATE_FILE="$STATE_FILE_CHECK"
fi

if [[ -z "${AUTO_DRIVE_API_KEY:-}" ]]; then
  echo "Error: AUTO_DRIVE_API_KEY not set." >&2
  echo "Get a free key at https://ai3.storage (sign in with Google/GitHub → Developers → Create API Key)" >&2
  exit 1
fi

# Determine if input is a file or a string
if [[ -f "$INPUT" ]]; then
  # Validate it's JSON
  if ! jq empty "$INPUT" 2>/dev/null; then
    echo "Error: Data file is not valid JSON: $INPUT" >&2
    exit 1
  fi
  DATA_JSON=$(cat "$INPUT")
else
  # Wrap the plain string as a simple memory object
  DATA_JSON=$(jq -n --arg content "$INPUT" '{type: "memory", content: $content}')
fi

# Read previous CID and chain length from state file
PREVIOUS_CID="null"
CHAIN_LENGTH=0
if [[ -f "$STATE_FILE" ]]; then
  PREVIOUS_CID=$(jq -r '.lastCid // empty' "$STATE_FILE" 2>/dev/null || echo "null")
  CHAIN_LENGTH=$(jq -r '.chainLength // 0' "$STATE_FILE" 2>/dev/null || echo "0")
  [[ -z "$PREVIOUS_CID" ]] && PREVIOUS_CID="null"
fi

TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%S.000Z")

# Build the experience JSON with header/data structure
EXPERIENCE=$(jq -n \
  --arg name "$AGENT_NAME" \
  --arg ts "$TIMESTAMP" \
  --arg prev "$PREVIOUS_CID" \
  --argjson data "$DATA_JSON" \
  '{
    header: {
      agentName: $name,
      agentVersion: "1.0.0",
      timestamp: $ts,
      previousCid: (if $prev == "null" then null else $prev end)
    },
    data: $data
  }')

# Write to temp file and upload via the upload script
TMPFILE=$(mktemp /tmp/autodrive-memory-XXXXXX.json)
trap 'rm -f "$TMPFILE"' EXIT
echo "$EXPERIENCE" > "$TMPFILE"
CID=$("$SCRIPT_DIR/autodrive-upload.sh" "$TMPFILE" --json --compress)

if [[ -z "$CID" ]]; then
  echo "Error: Upload failed — no CID returned" >&2
  exit 1
fi

# Validate CID format (Autonomys CIDs are base32-encoded, starting with "bafy" or "bafk")
if [[ ! "$CID" =~ ^baf[a-z2-7]+$ ]]; then
  echo "Error: Invalid CID format returned: $CID" >&2
  exit 1
fi

# Update state file
NEW_LENGTH=$((CHAIN_LENGTH + 1))
mkdir -p "$(dirname "$STATE_FILE")"
jq -n \
  --arg cid "$CID" \
  --arg ts "$TIMESTAMP" \
  --argjson len "$NEW_LENGTH" \
  '{lastCid: $cid, lastUploadTimestamp: $ts, chainLength: $len}' > "$STATE_FILE"

# Pin latest CID to MEMORY.md for session continuity (if it exists)
MEMORY_FILE="${OPENCLAW_WORKSPACE:-$HOME/.openclaw/workspace}/MEMORY.md"
if [[ -f "$MEMORY_FILE" ]]; then
  if grep -q "^## Auto-Drive Chain" "$MEMORY_FILE"; then
    if grep -q "^\- \*\*Latest CID:\*\*" "$MEMORY_FILE"; then
      # Portable sed -i (works on both macOS and Linux)
      SEDTMP=$(mktemp "${MEMORY_FILE}.XXXXXX")
      sed "s|^- \*\*Latest CID:\*\*.*|- **Latest CID:** \`$CID\` (chain length: $NEW_LENGTH, updated: $TIMESTAMP)|" "$MEMORY_FILE" > "$SEDTMP" && mv "$SEDTMP" "$MEMORY_FILE"
    else
      printf '- **Latest CID:** `%s` (chain length: %d, updated: %s)\n' "$CID" "$NEW_LENGTH" "$TIMESTAMP" >> "$MEMORY_FILE"
    fi
  else
    printf '\n## Auto-Drive Chain\n- **Latest CID:** `%s` (chain length: %d, updated: %s)\n' "$CID" "$NEW_LENGTH" "$TIMESTAMP" >> "$MEMORY_FILE"
  fi
fi

# Output structured result
jq -n \
  --arg cid "$CID" \
  --arg prev "$PREVIOUS_CID" \
  --argjson len "$NEW_LENGTH" \
  '{cid: $cid, previousCid: (if $prev == "null" then null else $prev end), chainLength: $len}'
```

### scripts/autodrive-upload.sh

```shell
#!/usr/bin/env bash
# Upload a file or JSON object to Auto-Drive (3-step chunked upload)
# Usage: autodrive-upload.sh <file_path> [--json] [--compress]
# Env: AUTO_DRIVE_API_KEY (required)
# Output: CID on success (stdout), status messages on stderr

set -euo pipefail

API_BASE="https://mainnet.auto-drive.autonomys.xyz/api"

FILE_PATH="${1:?Usage: autodrive-upload.sh <file_path> [--json] [--compress]}"
IS_JSON=false
COMPRESS=false
shift
for arg in "$@"; do
  case "$arg" in
    --json) IS_JSON=true ;;
    --compress) COMPRESS=true ;;
  esac
done

if [[ -z "${AUTO_DRIVE_API_KEY:-}" ]]; then
  echo "Error: AUTO_DRIVE_API_KEY not set." >&2
  echo "Get a free key at https://ai3.storage (sign in with Google/GitHub → Developers → Create API Key)" >&2
  exit 1
fi

if [[ ! -f "$FILE_PATH" ]]; then
  echo "Error: File not found: $FILE_PATH" >&2
  exit 1
fi

FILENAME=$(basename "$FILE_PATH")
if $IS_JSON; then
  MIME="application/json"
else
  MIME=$(file --mime-type -b "$FILE_PATH" 2>/dev/null || echo "application/octet-stream")
fi

AUTH_HEADERS=(-H "Authorization: Bearer $AUTO_DRIVE_API_KEY" -H "X-Auth-Provider: apikey")

# Step 1: Create upload
echo "Creating upload for '$FILENAME'..." >&2
if $COMPRESS; then
  UPLOAD_BODY=$(jq -n --arg fn "$FILENAME" --arg mt "$MIME" \
    '{filename: $fn, mimeType: $mt, uploadOptions: {compression: {algorithm: "ZLIB"}}}')
else
  UPLOAD_BODY=$(jq -n --arg fn "$FILENAME" --arg mt "$MIME" \
    '{filename: $fn, mimeType: $mt, uploadOptions: {}}')
fi

RESPONSE=$(curl -sS -w "\n%{http_code}" -X POST "$API_BASE/uploads/file" \
  "${AUTH_HEADERS[@]}" \
  -H "Content-Type: application/json" \
  -d "$UPLOAD_BODY")
HTTP_CODE=$(echo "$RESPONSE" | tail -1)
BODY=$(echo "$RESPONSE" | sed '$d')

if [[ "$HTTP_CODE" -lt 200 || "$HTTP_CODE" -ge 300 ]]; then
  echo "Error: Failed to create upload (HTTP $HTTP_CODE)" >&2
  echo "$BODY" >&2
  exit 1
fi

UPLOAD_ID=$(echo "$BODY" | jq -r '.id')
if [[ -z "$UPLOAD_ID" || "$UPLOAD_ID" == "null" ]]; then
  echo "Error: Failed to create upload — no upload ID returned" >&2
  echo "$BODY" >&2
  exit 1
fi

# Step 2: Upload chunk
echo "Uploading file data..." >&2
RESPONSE=$(curl -sS -w "\n%{http_code}" -X POST "$API_BASE/uploads/file/$UPLOAD_ID/chunk" \
  "${AUTH_HEADERS[@]}" \
  -F "file=@$FILE_PATH" \
  -F "index=0")
HTTP_CODE=$(echo "$RESPONSE" | tail -1)
if [[ "$HTTP_CODE" -lt 200 || "$HTTP_CODE" -ge 300 ]]; then
  BODY=$(echo "$RESPONSE" | sed '$d')
  echo "Error: Failed to upload chunk (HTTP $HTTP_CODE)" >&2
  echo "$BODY" >&2
  exit 1
fi

# Step 3: Complete upload → get CID
echo "Completing upload..." >&2
RESPONSE=$(curl -sS -w "\n%{http_code}" -X POST "$API_BASE/uploads/$UPLOAD_ID/complete" \
  "${AUTH_HEADERS[@]}")
HTTP_CODE=$(echo "$RESPONSE" | tail -1)
BODY=$(echo "$RESPONSE" | sed '$d')

if [[ "$HTTP_CODE" -lt 200 || "$HTTP_CODE" -ge 300 ]]; then
  echo "Error: Failed to complete upload (HTTP $HTTP_CODE)" >&2
  echo "$BODY" >&2
  exit 1
fi

CID=$(echo "$BODY" | jq -r '.cid')
if [[ -z "$CID" || "$CID" == "null" ]]; then
  echo "Error: Upload completed but no CID returned" >&2
  echo "$BODY" >&2
  exit 1
fi

# Validate CID format to prevent command injection and chain corruption
# Autonomys CIDs are base32-encoded and must start with "baf" followed by valid base32 chars
# This matches the validation pattern used in other scripts (download, save-memory, recall-chain)
if [[ ! "$CID" =~ ^baf[a-z2-7]+$ ]]; then
  echo "Error: Invalid CID format returned: $CID" >&2
  exit 1
fi

echo "Upload successful! CID: $CID" >&2
echo "Gateway URL: https://gateway.autonomys.xyz/file/$CID" >&2
echo "$CID"
```

### scripts/setup-auto-drive.sh

```shell
#!/usr/bin/env bash
# Setup Autonomys Auto-Drive — interactive API key configuration
# Usage: ./scripts/setup-auto-drive.sh
# Opens explorer.ai3.storage in your browser, prompts for the API key,
# writes it to ~/.openclaw/openclaw.json (skills.entries.auto-drive.env)
# and ~/.openclaw/.env, then verifies the connection.

set -euo pipefail

# shellcheck source=_lib.sh
source "$(dirname "$0")/_lib.sh"

echo ""
echo "╔══════════════════════════════════════════╗"
echo "║  Autonomys Auto-Drive — Setup            ║"
echo "╚══════════════════════════════════════════╝"
echo ""

# Check prerequisites
MISSING=()
for bin in curl jq; do
  command -v "$bin" &>/dev/null || MISSING+=("$bin")
done
if [[ ${#MISSING[@]} -gt 0 ]]; then
  echo -e "${RED}Error: Missing required tools: ${MISSING[*]}${NC}" >&2
  echo "Install them and re-run this script." >&2
  exit 1
fi
echo -e "${GREEN}✓ Prerequisites OK (curl, jq)${NC}"
echo ""

# Open browser to API key creation page
DASHBOARD_URL="https://explorer.ai3.storage/mainnet/drive/developers"
echo "Opening $DASHBOARD_URL in your browser..."
echo ""
echo "  → If prompted, sign in with Google, GitHub, or Discord"
echo "     (AI agents: you cannot complete OAuth yourself —"
echo "      ask the user to sign in, then take over)"
echo "  → Click 'Create API Key' and paste the key below"
echo ""
if command -v xdg-open &>/dev/null; then
  xdg-open "$DASHBOARD_URL" 2>/dev/null &
elif command -v open &>/dev/null; then
  open "$DASHBOARD_URL" 2>/dev/null &
elif [[ -n "${WSL_DISTRO_NAME:-}" ]] || grep -qi microsoft /proc/version 2>/dev/null; then
  cmd.exe /c start "" "$DASHBOARD_URL" 2>/dev/null &
else
  echo -e "${YELLOW}Could not open browser automatically — visit: $DASHBOARD_URL${NC}"
fi

read -rp "Paste your API key here: " API_KEY
API_KEY="${API_KEY//[[:space:]]/}"

if [[ -z "$API_KEY" ]]; then
  echo -e "${RED}Error: No API key provided.${NC}" >&2
  exit 1
fi

echo ""
autodrive_verify_key "$API_KEY"
autodrive_save_key "$API_KEY"

echo ""
echo "╔══════════════════════════════════════════╗"
echo "║  Setup complete!                         ║"
echo "╚══════════════════════════════════════════╝"
echo ""
echo "Next steps:"
echo "  1. Restart OpenClaw gateway to pick up the new config"
echo "  2. Try: scripts/autodrive-upload.sh /path/to/any/file"
echo "  3. Or run: scripts/verify-setup.sh"
echo ""
echo "Or ask your agent: 'Save a memory that Auto-Drive is now configured'"
echo ""
```

### scripts/update-api-key.sh

```shell
#!/usr/bin/env bash
# Update the Auto-Drive API key without re-running full setup
# Usage: ./scripts/update-api-key.sh
# Env: AUTO_DRIVE_API_KEY may be set to skip the prompt (non-interactive use)

set -euo pipefail

# shellcheck source=_lib.sh
source "$(dirname "$0")/_lib.sh"

# Check prerequisites
MISSING=()
for bin in curl jq; do
  command -v "$bin" &>/dev/null || MISSING+=("$bin")
done
if [[ ${#MISSING[@]} -gt 0 ]]; then
  echo -e "${RED}Error: Missing required tools: ${MISSING[*]}${NC}" >&2
  echo "Install them and re-run this script." >&2
  exit 1
fi

# Accept key from argument, interactive prompt, or env var (CI only).
# When stdin is a terminal we always prompt so the user isn't silently
# handed back the old key that is already exported in their shell.
if [[ -n "${1:-}" ]]; then
  API_KEY="$1"
elif [[ -t 0 ]]; then
  read -rp "New Auto-Drive API key: " API_KEY
elif [[ -n "${AUTO_DRIVE_API_KEY:-}" ]]; then
  API_KEY="$AUTO_DRIVE_API_KEY"
else
  echo -e "${RED}Error: No API key provided (non-interactive and AUTO_DRIVE_API_KEY is unset).${NC}" >&2
  exit 1
fi
API_KEY="${API_KEY//[[:space:]]/}"

if [[ -z "$API_KEY" ]]; then
  echo -e "${RED}Error: No API key provided.${NC}" >&2
  exit 1
fi

autodrive_verify_key "$API_KEY"
autodrive_save_key "$API_KEY"

echo ""
echo "API key updated. Restart the OpenClaw gateway to apply."
```

### scripts/verify-setup.sh

```shell
#!/usr/bin/env bash
# Verify Auto-Drive setup — checks API key, account info, and remaining credits
# Usage: ./scripts/verify-setup.sh

set -euo pipefail

# shellcheck source=_lib.sh
source "$(dirname "$0")/_lib.sh"

echo ""
echo "=== Auto-Drive Setup Verification ==="
echo ""

# Check prerequisites first — curl and jq are needed for verification below
MISSING=()
for bin in curl jq file; do
  if command -v "$bin" &>/dev/null; then
    echo -e "  ${GREEN}✓ $bin${NC}"
  else
    echo -e "  ${RED}✗ $bin not found${NC}"
    MISSING+=("$bin")
  fi
done

if [[ ${#MISSING[@]} -gt 0 ]]; then
  echo -e "${RED}✗ Missing prerequisites: ${MISSING[*]}${NC}" >&2
  exit 1
fi
echo ""

# Check for API key
if [[ -z "${AUTO_DRIVE_API_KEY:-}" ]]; then
  echo -e "${RED}✗ AUTO_DRIVE_API_KEY is not set${NC}" >&2
  echo "  Run: scripts/setup-auto-drive.sh" >&2
  exit 1
fi
echo -e "${GREEN}✓ AUTO_DRIVE_API_KEY is set${NC}"

# Verify key and fetch account info
if ! autodrive_verify_key "$AUTO_DRIVE_API_KEY"; then
  echo "  The key may be invalid or expired. Run: scripts/update-api-key.sh" >&2
  exit 1
fi

# Display account details (AD_VERIFY_BODY set by autodrive_verify_key)
LIMIT=$(echo "$AD_VERIFY_BODY" | jq -r '.uploadLimit // .limits.uploadLimit // empty' 2>/dev/null || true)
USED=$(echo "$AD_VERIFY_BODY" | jq -r '.uploadedBytes // .limits.uploadedBytes // empty' 2>/dev/null || true)

if [[ -n "$LIMIT" && -n "$USED" ]]; then
  REMAINING=$((LIMIT - USED))
  if command -v bc &>/dev/null; then
    UNIT="MB"
    LIMIT_FMT=$(echo "scale=1; $LIMIT / 1048576" | bc)
    USED_FMT=$(echo "scale=1; $USED / 1048576" | bc)
    REMAINING_FMT=$(echo "scale=1; $REMAINING / 1048576" | bc)
  else
    UNIT="bytes"
    LIMIT_FMT="$LIMIT"
    USED_FMT="$USED"
    REMAINING_FMT="$REMAINING"
  fi
  echo "  Upload limit:    ${LIMIT_FMT} ${UNIT} / month"
  echo "  Used this month: ${USED_FMT} ${UNIT}"
  if [[ "$REMAINING" -lt 1048576 ]]; then
    echo -e "  Remaining:       ${YELLOW}${REMAINING_FMT} ${UNIT} (low)${NC}"
  else
    echo -e "  Remaining:       ${GREEN}${REMAINING_FMT} ${UNIT}${NC}"
  fi
fi

echo ""
echo -e "${GREEN}All checks passed. Auto-Drive is ready.${NC}"
echo ""
echo "Try: scripts/autodrive-upload.sh /path/to/any/file"
echo ""
```

