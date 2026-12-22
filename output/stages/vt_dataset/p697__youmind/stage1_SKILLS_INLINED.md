---
name: youmind
description: Use this skill to operate Youmind via HTTP APIs. Browser is only used for login bootstrap/refresh, while board/material/chat operations are API-only.
---

# Youmind API Skill

API-first Youmind operations for local AI agents.

## Core Rule

- Business operations are **API-only**.
- Browser automation is used **only** for authentication bootstrap/refresh.

## Authentication

```bash
python scripts/run.py auth_manager.py status
python scripts/run.py auth_manager.py validate
python scripts/run.py auth_manager.py setup
```

## Board APIs

```bash
# List boards
python scripts/run.py board_manager.py list

# Find boards by name/id keyword
python scripts/run.py board_manager.py find --query "roadmap"

# Get board detail
python scripts/run.py board_manager.py get --id <board-id>

# Create board
python scripts/run.py board_manager.py create --name "My Board"
python scripts/run.py board_manager.py create --name "My Board" --prompt "Initialize this board for AI coding agent research"
```

## Material APIs

```bash
# Add link to board
python scripts/run.py material_manager.py add-link --board-id <board-id> --url "https://example.com"

# Upload local file to board
python scripts/run.py material_manager.py upload-file --board-id <board-id> --file /path/to/file.pdf

# Get snips by IDs
python scripts/run.py material_manager.py get-snips --ids "<snip-id-1>,<snip-id-2>"

# List picks (if available)
python scripts/run.py material_manager.py list-picks --board-id <board-id>
```

## Chat APIs

```bash
# Create new chat with first message
python scripts/run.py chat_manager.py create --board-id <board-id> --message "Summarize key ideas"

# Send to existing chat
python scripts/run.py chat_manager.py send --board-id <board-id> --chat-id <chat-id> --message "Give next steps"

# Chat history/detail
python scripts/run.py chat_manager.py history --board-id <board-id>
python scripts/run.py chat_manager.py detail --chat-id <chat-id>
python scripts/run.py chat_manager.py detail-by-origin --board-id <board-id>

# Generation via chat
python scripts/run.py chat_manager.py generate-image --board-id <board-id> --prompt "Minimal blue AI poster"
python scripts/run.py chat_manager.py generate-slides --board-id <board-id> --prompt "6-page AI coding agent roadmap"
```

## Compatibility Wrapper

```bash
python scripts/run.py ask_question.py --board-id <board-id> --question "..."
python scripts/run.py ask_question.py --board-id <board-id> --chat-id <chat-id> --question "..."
```

## Data

Local auth state:

```text
data/
├── auth_info.json
└── browser_state/
    └── state.json
```

Do not commit `data/`.

## [Additional Markdown]

### AUTHENTICATION.md

# Authentication Architecture (Youmind Skill)

## Overview

This skill uses a hybrid auth strategy:
1. Persistent browser profile (`user_data_dir`) for stable fingerprint/cache.
2. Explicit `state.json` save/load for robust cookie restoration.

## Why Hybrid

Persistent contexts are reliable for long-lived browser identity, but session-cookie behavior can still vary across browser restarts and product-side session rules. Saving and re-injecting storage state improves recovery consistency for automation.

## Login Flow

1. Launch Chrome persistent context.
2. Open `https://youmind.com/sign-in`.
3. User completes login manually.
4. Wait until URL leaves `sign-in` route.
5. Save `state.json` and `auth_info.json`.

Command:

```bash
python scripts/run.py auth_manager.py setup
```

## Validation Flow

1. Launch persistent context.
2. Navigate to `https://youmind.com/overview`.
3. If redirected to `sign-in`, auth is invalid.

Command:

```bash
python scripts/run.py auth_manager.py validate
```

## Stored Files

```text
data/
├── auth_info.json
└── browser_state/
    ├── state.json
    └── browser_profile/
```

## Clear/Reauth

```bash
python scripts/run.py auth_manager.py clear
python scripts/run.py auth_manager.py reauth
```

`clear` removes local auth state only; it does not delete your Youmind account or cloud data.

### CHANGELOG.md

# Changelog

All notable changes to this project are documented here.

## [2.0.0] - 2026-02-22

### Added
- **Youmind adaptation** of the original NotebookLM skill architecture
- New `board_manager.py` for Youmind board library management
- New `board_manager.py smart-add` workflow with two-pass discovery and fallback parsing

### Changed
- Reworked `ask_question.py` from NotebookLM notebook flow to Youmind board chat flow
- Reworked `auth_manager.py` for Youmind sign-in and validation routes
- Updated `config.py` selectors and URL constants for Youmind
- Updated `SKILL.md`, `README.md`, and `references/*` to Youmind terminology/workflow
- Updated `run.py` command guidance to `board_manager.py`

### Fixed
- Added missing `random_mouse_movement` utility used by `browser_session.py`
- Aligned browser install target to Chrome in `scripts/__init__.py`

## [1.3.0] - 2025-11-21

### Added
- Modular architecture refactor (`config.py`, `browser_utils.py`)

### Changed
- Query timeout increased to 120 seconds

### Fixed
- Thinking-message detection and response stability polling
- NotebookLM selector updates for then-current UI

## [1.2.0] - 2025-10-28

### Added
- Initial public release
- NotebookLM browser automation integration

### README.md

<div align="center">

# Youmind AI Agent Skill

**Let your AI agent chat directly with your Youmind boards**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![AI Agent Skill](https://img.shields.io/badge/AI%20Agent-Skill-purple.svg)](https://github.com/p697/youmind-skill)
[![GitHub](https://img.shields.io/github/stars/p697/youmind-skill?style=social)](https://github.com/p697/youmind-skill)

> Use this skill to query Youmind board chat directly from any AI agent with shell access — Claude Code, Codex, OpenClaw, and more. Browser automation, persistent auth, board library management, and NotebookLM-style Smart Add auto naming.

[Installation](#installation) • [Quick Start](#quick-start) • [Why Youmind](#why-youmind-not-manual-copy-paste) • [How It Works](#how-it-works)

</div>

---

## Important: Local CLI Only

This skill is designed for local AI agents with shell/exec access (Claude Code, Codex, OpenClaw, etc.), not sandboxed web chat environments.

It requires:
- Shell access to run Python scripts
- Local browser automation (Patchright/Chrome)
- Local auth persistence
- Local filesystem state under `data/`

---

## The Problem

When your product docs, research notes, and references live in Youmind boards, coding workflows get fragmented:

- You jump between terminal and browser repeatedly
- You lose context while copy-pasting questions and answers
- Board metadata is inconsistent, so retrieval quality drops
- Login/setup friction interrupts research flow

## The Solution

This skill lets your coding agent ask Youmind directly:

```text
Your task -> Agent asks Youmind board chat -> Youmind answers -> Agent continues implementation
```

No manual copy-paste loop.

---

## Why Youmind, Not Manual Copy-Paste?

| Approach | Context Switching | Setup | Reliability | Velocity |
|----------|-------------------|-------|-------------|----------|
| Browser copy-paste | High | Instant | Human-error prone | Slow |
| Ad-hoc local file search | Medium | Low | Misses board-level context | Medium |
| Youmind Skill | Low | Minutes | Consistent board routing + saved auth | High |

### What this skill adds on top of plain Youmind chat

1. Agent-native workflow in terminal
2. Persistent authentication across runs
3. Reusable board library with active-board selection
4. Smart Add auto metadata discovery and naming
5. Follow-up reminder flow to reduce incomplete answers

---

## Installation

### Claude Code / Codex

```bash
mkdir -p ~/.claude/skills
cd ~/.claude/skills
git clone https://github.com/p697/youmind-skill.git
cd youmind-skill
```

### OpenClaw

```bash
mkdir -p ~/.openclaw/workspace/skills
cd ~/.openclaw/workspace/skills
git clone https://github.com/p697/youmind-skill.git
cd youmind-skill
```

On first real use, the skill auto-creates `.venv`, installs dependencies, and installs Chrome runtime for Patchright.

---

## Quick Start

### 1. Check available skills

Say to your AI agent:

```text
What skills do I have?
```

### 2. Authenticate once

```text
Set up Youmind authentication
```

A browser opens, you complete login, and auth state is stored locally.

### 3. Create your knowledge base

Go to [youmind.com](https://youmind.com/) -> Create board -> Add your sources:

- 📄 PDFs, docs, and notes
- 🔗 Websites and GitHub links
- 🎥 YouTube/video links
- 📚 Multiple sources in one board

Share: `Board settings -> Share -> Anyone with link -> Copy`

### 4. Add your board

Option A: Smart Add (recommended)

```text
Smart add this board: https://youmind.com/boards/...
```

Option B: Manual add

```text
Add this Youmind board to my library: https://youmind.com/boards/...
```

### 5. Start querying

```text
Ask my Youmind board: summarize the key technical decisions
```

---

## Smart Add (NotebookLM-Style Auto Naming)

Smart Add is the Youmind mapping of NotebookLM skill's one-click auto onboarding.

What it does:
1. Queries the board automatically
2. Extracts structured metadata (`name`, `description`, `topics`)
3. Saves the board to local library
4. Activates it by default

Discovery modes:
- Single-pass (default): one structured extraction query
- Two-pass (`--two-pass`): summary then structured extraction

If extraction quality is poor, the workflow falls back to summary-based metadata generation.

---

## How It Works

This is a local skill folder with instructions + Python automation scripts.

```text
SKILL.md
scripts/
  run.py
  auth_manager.py
  board_manager.py
  ask_question.py
  browser_utils.py
  browser_session.py
  cleanup_manager.py
  setup_environment.py
references/
  api_reference.md
  usage_patterns.md
  troubleshooting.md
data/ (generated locally)
```

Runtime model:
1. Agent detects Youmind intent
2. Agent runs the matching script via `scripts/run.py`
3. Browser automation opens Youmind and submits query
4. Answer is returned to the agent
5. Agent decides whether follow-up questions are needed

---

## Core Features

### Source-constrained board querying
Queries are grounded in the selected Youmind board context.

### Board library management
Add/list/search/activate/remove boards with local metadata persistence.

### Persistent authentication
One-time login with reusable local browser state.

### Smart Add auto onboarding
Board metadata discovery with automatic naming and topic generation.

### Local isolation
Dependencies and state stay inside the skill folder.

---

## Common Prompts

| What you say | What happens |
|--------------|--------------|
| "Set up Youmind authentication" | Opens browser login and saves auth state |
| "Smart add this board: [link]" | Auto-discovers metadata and saves board |
| "Show my Youmind boards" | Lists saved board library |
| "Use this board: [name/id]" | Sets active board |
| "Ask my Youmind board about [topic]" | Queries board chat and returns answer |
| "Clean Youmind local state" | Clears generated local runtime data |

---

## Limitations

- Browser automation (not an official Youmind API)
- UI selector drift may occur when Youmind updates frontend
- Stateless ask model (each run is an independent query)
- Smart Add quality depends on board chat response quality

---

## Troubleshooting

Try these prompts first:

```text
Re-authenticate Youmind
Show browser and retry the same question
List my board library
```

Detailed references:
- `references/troubleshooting.md`
- `references/api_reference.md`
- `references/usage_patterns.md`

---

## Security Notes

- `data/` contains auth/browser state and must not be committed
- Use a dedicated automation account if your organization requires strict separation

---

## License

MIT (`LICENSE`)

### references/api_reference.md

# Youmind Skill API Reference (API-Only Runtime)

Browser is only for auth bootstrap/refresh (`auth_manager.py`).
All business operations use HTTP APIs.

## `board_manager.py`

```bash
python scripts/run.py board_manager.py list
python scripts/run.py board_manager.py find --query "keyword"
python scripts/run.py board_manager.py get --id BOARD_ID
python scripts/run.py board_manager.py create --name "Board Name" [--prompt "..."]
```

## `material_manager.py`

```bash
python scripts/run.py material_manager.py add-link --board-id BOARD_ID --url "https://..."
python scripts/run.py material_manager.py upload-file --board-id BOARD_ID --file /path/to/file
python scripts/run.py material_manager.py get-snips --ids "SNIP_ID_1,SNIP_ID_2"
python scripts/run.py material_manager.py list-picks --board-id BOARD_ID
```

## `chat_manager.py`

```bash
python scripts/run.py chat_manager.py create --board-id BOARD_ID --message "..."
python scripts/run.py chat_manager.py send --board-id BOARD_ID --chat-id CHAT_ID --message "..."
python scripts/run.py chat_manager.py history --board-id BOARD_ID
python scripts/run.py chat_manager.py detail --chat-id CHAT_ID
python scripts/run.py chat_manager.py detail-by-origin --board-id BOARD_ID
python scripts/run.py chat_manager.py mark-read --chat-id CHAT_ID
python scripts/run.py chat_manager.py generate-image --board-id BOARD_ID --prompt "..."
python scripts/run.py chat_manager.py generate-slides --board-id BOARD_ID --prompt "..."
```

## `ask_question.py` (compatibility wrapper)

```bash
python scripts/run.py ask_question.py --board-id BOARD_ID --question "..."
python scripts/run.py ask_question.py --board-id BOARD_ID --chat-id CHAT_ID --question "..."
```

## `auth_manager.py`

```bash
python scripts/run.py auth_manager.py setup
python scripts/run.py auth_manager.py status
python scripts/run.py auth_manager.py validate
python scripts/run.py auth_manager.py reauth
python scripts/run.py auth_manager.py clear
```

## Key Endpoints

- Boards: `/api/v1/listBoards`, `/api/v1/board/getBoardDetail`, `/api/v1/createBoard`
- Materials: `/api/v1/tryCreateSnipByUrl`, `/api/v1/genSignedPutUrlIfNotExist`, `/api/v1/createFileRecordFromCdnUrl`, `/api/v1/createTextFile`, `/api/v1/snip/getSnips`
- Chat: `/api/v2/chatAssistant/createChat`, `/api/v2/chatAssistant/sendMessage`, `/api/v2/chatAssistant/listChatHistory`, `/api/v2/chatAssistant/getChatDetail`, `/api/v2/chatAssistant/getChatDetailByOrigin`

### references/integration_api_discovery.md

# Youmind API Integration Notes (Verified by Real Product Runs)

Last verified: 2026-02-25

This document records API-related findings from real in-product operations (not only static docs):
- created new boards
- uploaded files into a board
- added a URL into a board via chat action
- started chat flows for image and slides generation

## Scope

Target capabilities for the skill rewrite:
1. list all boards
2. find/search a board
3. create a board
4. add link/file into a board
5. start conversations (including image/slides generation workflows)

## Verified Flows and Endpoints

### 1) List all boards

Observed endpoint:
- `POST /api/v1/listBoards`

Related endpoints typically loaded together:
- `POST /api/v1/favorite/listFavorites`
- `POST /api/v1/board/getBoardDetail`

Integration note:
- `listBoards` should be the primary source for board library sync.

### 2) Find/search a board

No explicit `searchBoards` endpoint was directly observed in this run.

Practical approach:
- pull board list via `POST /api/v1/listBoards`
- perform client-side fuzzy search/filter by name/id/metadata

Related endpoint:
- `POST /api/v1/board/getBoardDetail`

### 3) Create board

Observed during `/boards/new` submission:
- `POST /api/v1/createBoard`
- `POST /api/v2/chatAssistant/createChat`

Validated payload for `createBoard`:
```json
{
  "name": "新建项目",
  "description": "",
  "icon": {"name": "Game", "color": "--function-red"},
  "prompt": "..."
}
```

Validation note:
- If no `prompt`, `name` + `icon.name` + `icon.color` are required.

Observed result:
- URL redirected to `/boards/{boardId}`
- board title generated from prompt context

Integration note:
- For "create board and start first task", combine `createBoard` + `chatAssistant/createChat` workflow.

### 4) Add link/file into a board

#### 4.1 Upload file (verified)

Observed endpoints:
- `POST /api/v1/genSignedPutUrlIfNotExist`
- `POST /api/v1/createFileRecordFromCdnUrl`
- `POST /api/v1/createTextFile`
- `POST /api/v1/snip/getSnip`

Observed behavior:
- file appeared in board materials with upload success state.

Integration note:
- file upload is a multi-step flow (sign URL -> upload/CDN record -> create material record).

Validated request shapes:

1) `genSignedPutUrlIfNotExist`
```json
{"hash":"<sha256>"}
```

2) upload bytes to returned signed URL via `PUT`

3) `createFileRecordFromCdnUrl`
```json
{"cdnUrl":"https://youmind-user-files-private...","name":"file.ext"}
```

4) attach to board with `createTextFile`
```json
{
  "file":{"name":"file.ext","hash":"<sha256>"},
  "board_id":"<board-id>"
}
```

#### 4.2 Add URL/link (direct API confirmed)

Direct endpoint (confirmed):
- `POST /api/v1/tryCreateSnipByUrl`

Observed payload shape:
```json
{
  "url": "https://example.com/...",
  "board_id": "019c9362-511c-7741-a93e-9955745ea222"
}
```

Important headers seen in real call:
- `x-client-type: web`
- `x-time-zone: Asia/Shanghai` (or local timezone)

Recommended integration:
- use `tryCreateSnipByUrl` as primary URL ingestion API
- then poll/fetch snip detail/list to confirm material readiness

Related material listing API:
- `POST /api/v1/snip/getSnips`

Observed payload example:
```json
{
  "ids": ["019c9375-eff0-7751-9a4b-b99be742ff66"]
}
```

Note:
- `getSnips` is id-based fetch (by snip ids), useful for detail retrieval/verification after creation.

Fallback operation previously verified:
- sent chat instruction to save `https://example.com` into current board
- UI response contained: `资料已保存` and `ADD_OK`

Observed endpoint during this operation:
- `POST /api/v2/chatAssistant/sendMessage`
- `POST /api/v1/snip/getSnips`

Important:
- dedicated add-link endpoint is now known: `tryCreateSnipByUrl`.
- chat-driven save can remain as emergency fallback during migration.

Recommended strategy:
- use `tryCreateSnipByUrl` directly for link ingestion
- use `snip/getSnips` for post-create verification and metadata fetch

### 5) Start chat and generate image/slides

#### 5.1 Normal/command chat

Observed endpoints:
- `POST /api/v2/chatAssistant/createChat`
- `POST /api/v2/chatAssistant/sendMessage`
- `POST /api/v2/chatAssistant/listChatHistory`
- `POST /api/v2/chatAssistant/getChatDetail`
- `POST /api/v2/chatAssistant/getChatDetailByOrigin`
- `POST /api/v2/chatAssistant/markChatAsRead`

Validated payloads:

`createChat`
```json
{
  "origin":{"type":"board","id":"<board-id>"},
  "board_id":"<board-id>",
  "message":"...",
  "message_mode":"agent",
  "max_mode":false
}
```

`sendMessage`
```json
{
  "chat_id":"<chat-id>",
  "message":"...",
  "board_id":"<board-id>",
  "message_mode":"agent",
  "origin":{"type":"board","id":"<board-id>"},
  "max_mode":false
}
```

#### 5.2 Image generation flow (verified)

Action:
- clicked `创建图片` and sent prompt

Observed behavior:
- board responded with `创建图片中` -> `图片已创建`

Observed endpoints in this run:
- `POST /api/v1/createBoard`
- `POST /api/v2/chatAssistant/createChat`
- `POST /api/v2/chatAssistant/getChatDetail`
- plus standard board/chat list endpoints

#### 5.3 Slides generation flow (verified)

Action:
- clicked `创建 Slides` and sent prompt

Observed behavior:
- board responded with `创建 Slides 中(6 张 Slides)` and generated slide outline/pages

Observed endpoints in this run:
- `POST /api/v1/createBoard`
- `POST /api/v2/chatAssistant/createChat`
- plus standard board/chat list endpoints

Note:
- no dedicated slide/image generation endpoint was isolated from fetch/xhr in this pass; generation may be abstracted behind chat service internals.

## API Surface Proposal for Skill v2

Define a stable internal client interface independent from current UI scripts. Runtime calls are API-only.

- `boards.list()` -> uses `POST /api/v1/listBoards`
- `boards.get(boardId)` -> uses `POST /api/v1/board/getBoardDetail`
- `boards.create(payload)` -> uses `POST /api/v1/createBoard`
- `materials.uploadFile(boardId, file)` -> signed upload flow endpoints
- `materials.addLink(boardId, url)` -> `POST /api/v1/tryCreateSnipByUrl`
- `materials.getByIds(ids[])` -> `POST /api/v1/snip/getSnips`
- `chat.create(boardId, firstMessage?)` -> `POST /api/v2/chatAssistant/createChat`
- `chat.send(chatId/origin, message)` -> `POST /api/v2/chatAssistant/sendMessage`
- `chat.history(boardId/origin)` -> `POST /api/v2/chatAssistant/listChatHistory`

## Priority and Migration Plan

P0:
- board list/get/create
- chat create/send/history
- file upload via API

P1:
- expand material read APIs around snips/picks for richer list/filter operations
- image/slides "typed task" wrappers around chat flow

P2:
- favorites/skills/connectors/subscription/credit exposure as optional admin APIs

## Stability Notes

These appear to be web private APIs (not a publicly versioned SDK contract). Keep safeguards:
- centralize endpoint constants
- strict error classification and retries
- use browser only for token bootstrap/refresh, not for business actions
- add contract tests that run against a real authenticated session

### references/integration_plan_from_live_product.md

# Youmind API Integration Plan (Live Product Validation)

Last validated: 2026-02-25

## Scope

This document records endpoints and behavior verified by running real actions in Youmind (not only static code reading), to support replacing browser-selector automation with API-first integration.

## Real Flows Executed

1. Created a new board from `https://youmind.com/boards/new`
2. Uploaded a local file into board materials
3. Added a URL to board materials via chat action command
4. Started chat to generate an image
5. Started chat to generate Slides

Boards created during validation:
- `ym-api-test-140013` (`/boards/019c9362-511c-7741-a93e-9955745ea222`)
- `AI产品策略` (`/boards/019c9368-65d5-7063-a942-38c8d1f0e7e5`)
- `AI Coding Roadmap` (`/boards/019c936a-9d01-719e-8394-412bc375eac4`)

## API Endpoints Observed

### Board discovery and lookup

- `POST /api/v1/listBoards`
- `POST /api/v1/board/getBoardDetail`
- `POST /api/v1/favorite/listFavorites`

### Board creation

- `POST /api/v1/createBoard`

Observed when sending first prompt from `/boards/new`, followed by redirect to `/boards/{boardId}`.

### Chat lifecycle

- `POST /api/v2/chatAssistant/createChat`
- `POST /api/v2/chatAssistant/sendMessage`
- `POST /api/v2/chatAssistant/listChatHistory`
- `POST /api/v2/chatAssistant/getChatDetail`
- `POST /api/v2/chatAssistant/getChatDetailByOrigin`
- `POST /api/v2/chatAssistant/markChatAsRead`

Notes:
- Initial prompt on newly created board can be submitted via `createChat` flow.
- Follow-up message on existing board triggers `sendMessage`.

### Material ingestion (file path confirmed)

- `POST /api/v1/genSignedPutUrlIfNotExist`
- `POST /api/v1/createFileRecordFromCdnUrl`
- `POST /api/v1/createTextFile`
- `POST /api/v1/snip/getSnip`
- `POST /api/v1/pick/listPicks`

Observed after actual file upload (`input[type=file]`) in Materials tab.

### Material ingestion (URL path, via chat command)

URL add command succeeded with response including:
- `资料已保存`
- `1 个资料已添加`
- `ADD_OK`

API during this operation included:
- `POST /api/v2/chatAssistant/sendMessage`
- `POST /api/v1/snip/getSnips`

Inference: link insertion can be achieved through chat tool execution even when dedicated link endpoint is not directly exposed in this capture.

### Image / Slides generation entry points

Generated from `/boards/new` quick actions:
- `创建图片`
- `创建 Slides`

Observed APIs (common orchestration path):
- `POST /api/v1/createBoard`
- `POST /api/v2/chatAssistant/createChat`
- `POST /api/v1/listCraftTemplates`
- `POST /api/v1/pick/listPicks`
- `POST /api/v2/chatAssistant/listChatHistory`

Product evidence:
- Image flow reached `图片已创建`
- Slides flow reached `创建 Slides 中 (6 张 Slides)` and rendered slide titles

## Required Capabilities -> Integration Mapping

User-required capability mapping:

1. List all boards
- Use `POST /api/v1/listBoards`

2. Find a board
- Primary: filter from `listBoards`
- Optional detail fetch: `POST /api/v1/board/getBoardDetail`

3. Create board
- Use `POST /api/v1/createBoard`

4. Add link/file to board
- File: signed upload + record creation
  - `genSignedPutUrlIfNotExist` -> upload to signed URL -> `createFileRecordFromCdnUrl`
- Link:
  - Short-term stable path: `chatAssistant/sendMessage` with strict add-link command
  - Follow-up: keep searching for dedicated link-create endpoint in JS/network traces

5. Start chat and generate image/Slides
- Chat session: `createChat` + `sendMessage`
- Read progress/result: `listChatHistory` + `getChatDetail`/`getChatDetailByOrigin`
- Mode hints (image/slides) likely flow through template/craft selection:
  - `listCraftTemplates`

## Implementation Guidance for Skill v2

1. Build `YoumindApiClient` (requests + auth session), keep UI automation as fallback only.
2. Implement these commands first:
   - `boards list`
   - `boards find`
   - `boards create`
   - `materials upload-file`
   - `materials add-link` (chat-backed fallback)
   - `chat send`
   - `chat wait` (poll history/detail until terminal state)
3. Add structured operation logs:
   - endpoint, request id, board id, chat id, elapsed time, failure reason
4. Add compatibility guard:
   - if API fails with 401/403/404/schema change, fallback to existing browser path.

## Risks / Unknowns

- These are web-app internal APIs (not guaranteed stable public API contracts).
- We captured endpoint names but not full request/response schema yet.
- Link ingestion direct endpoint was not isolated in this run; chat-driven add-link works and can be used as interim production path.


### references/troubleshooting.md

# Youmind Skill Troubleshooting

## Quick Fixes

| Issue | Fix |
|---|---|
| `ModuleNotFoundError` | Use `python scripts/run.py ...` instead of direct script call |
| Redirected to sign-in during query | Run `python scripts/run.py auth_manager.py setup` |
| No chat input found | Retry with `--show-browser` and update selectors in `scripts/config.py` |
| Timeout waiting for answer | Ask a shorter question or increase selector wait logic |
| `ProcessSingleton` / `SingletonLock` error | Close stuck Chrome/skill process and retry (skill now auto-cleans stale lock and retries once) |
| Board not found | `python scripts/run.py board_manager.py list` |

## Authentication Problems

```bash
python scripts/run.py auth_manager.py status
python scripts/run.py auth_manager.py validate
python scripts/run.py auth_manager.py reauth
```

If validation fails repeatedly:

```bash
python scripts/run.py auth_manager.py clear
python scripts/run.py auth_manager.py setup
```

## Browser Issues

If browser hangs:

```bash
pkill -f chrome
python scripts/run.py cleanup_manager.py --confirm --preserve-library
python scripts/run.py auth_manager.py setup
```

If you still see profile lock errors:

```bash
rm -f data/browser_state/browser_profile/SingletonLock
rm -f data/browser_state/browser_profile/SingletonCookie
rm -f data/browser_state/browser_profile/SingletonSocket
```

## Selector Drift (Most Common)

Youmind UI updates can break selectors.

Files to edit:
- `scripts/config.py`: `QUERY_INPUT_SELECTORS`, `RESPONSE_SELECTORS`, `THINKING_SELECTORS`, `SEND_BUTTON_SELECTORS`

Debug command:

```bash
python scripts/run.py ask_question.py --question "test" --board-url "https://youmind.com/boards/..." --show-browser
```

## Full Reset

```bash
python scripts/run.py cleanup_manager.py --confirm --force
rm -rf .venv
python scripts/run.py auth_manager.py setup
```

Then re-add boards:

```bash
python scripts/run.py board_manager.py add --url ... --name ... --description ... --topics ...
```

### references/usage_patterns.md

# Youmind Skill Usage Patterns

## Always Use `run.py`

```bash
python scripts/run.py [script].py [args...]
```

## Pattern 1: Initial Setup

```bash
python scripts/run.py auth_manager.py status
python scripts/run.py auth_manager.py setup
python scripts/run.py board_manager.py add \
  --url "https://youmind.com/boards/..." \
  --name "Board name" \
  --description "What this board contains" \
  --topics "topic1,topic2"
```

## Pattern 1.5: Smart Add

```bash
# One-command Smart Add
python scripts/run.py board_manager.py smart-add \
  --url "https://youmind.com/boards/..."

# If needed, fallback to two-step manual discovery + add
python scripts/run.py ask_question.py \
  --question "请概括这个board的内容和主要主题" \
  --board-url "https://youmind.com/boards/..."
python scripts/run.py board_manager.py add \
  --url "https://youmind.com/boards/..." \
  --name "Meaningful board name" \
  --description "Discovered board description" \
  --topics "topic1,topic2"
```

## Pattern 2: Daily Query

```bash
python scripts/run.py board_manager.py list
python scripts/run.py ask_question.py --question "What changed this week?"
```

## Pattern 3: Explicit Board Selection

```bash
python scripts/run.py ask_question.py --question "Summarize decisions" --board-id product-roadmap
```

## Pattern 4: Follow-Up Loop

1. Ask base question.
2. Check whether answer fully covers user intent.
3. Ask targeted follow-up(s) with explicit context.
4. Synthesize all answers into final response.

## Pattern 5: Multi-Board Comparison

```bash
python scripts/run.py board_manager.py activate --id board-a
python scripts/run.py ask_question.py --question "Answer X"

python scripts/run.py board_manager.py activate --id board-b
python scripts/run.py ask_question.py --question "Answer X"
```

Then compare outputs.

## Pattern 6: Recovery

```bash
python scripts/run.py cleanup_manager.py --confirm --preserve-library
python scripts/run.py auth_manager.py reauth
```

## Pattern 7: Direct URL Query (No Library)

```bash
python scripts/run.py ask_question.py --question "Give me highlights" --board-url "https://youmind.com/boards/..."
```

This is useful for temporary one-off boards.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "p697",
  "slug": "youmind",
  "displayName": "YouMind Board Assistant",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1772027830413,
    "commit": "https://github.com/openclaw/skills/commit/a0dbdddcfed3065baf36228322af1d6ede7b0835"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771931569302,
      "commit": "https://github.com/openclaw/skills/commit/8e2704d7d6ad7568f4175ce57bb78713937b3652"
    }
  ]
}
```

### requirements.txt

```text
# Youmind Skill Dependencies
# These will be installed in the skill's local .venv

# Core browser automation with anti-detection
# Note: After installation, run: patchright install chrome
# (Chrome is required, not Chromium, for cross-platform reliability)
patchright==1.55.2

# Environment management
python-dotenv==1.0.0
```

### scripts/__init__.py

```python
#!/usr/bin/env python3
"""
Youmind Skill Scripts Package
Provides automatic environment management for all scripts
"""

import os
import sys
import subprocess
from pathlib import Path


def ensure_venv_and_run():
    """
    Ensure virtual environment exists and run the requested script.
    This is called when any script is imported or run directly.
    """
    # Only do this if we're not already in the skill's venv
    skill_dir = Path(__file__).parent.parent
    venv_dir = skill_dir / ".venv"

    # Check if we're in a venv
    in_venv = hasattr(sys, 'real_prefix') or (
        hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix
    )

    # Check if it's OUR venv
    if in_venv:
        venv_path = Path(sys.prefix)
        if venv_path == venv_dir:
            # We're already in the correct venv
            return

    # We need to set up or switch to our venv
    if not venv_dir.exists():
        print("🔧 First-time setup detected...")
        print("   Creating isolated environment for Youmind skill...")
        print("   This ensures clean dependency management...")

        # Create venv
        import venv
        venv.create(venv_dir, with_pip=True)

        # Install requirements
        requirements_file = skill_dir / "requirements.txt"
        if requirements_file.exists():
            if os.name == 'nt':  # Windows
                pip_exe = venv_dir / "Scripts" / "pip.exe"
            else:
                pip_exe = venv_dir / "bin" / "pip"

            print("   Installing dependencies in isolated environment...")
            subprocess.run(
                [str(pip_exe), "install", "-q", "-r", str(requirements_file)],
                check=True
            )

            # Install Chrome binary for Patchright
            print("   Setting up browser automation...")
            if os.name == 'nt':
                python_exe = venv_dir / "Scripts" / "python.exe"
            else:
                python_exe = venv_dir / "bin" / "python"

            subprocess.run(
                [str(python_exe), "-m", "patchright", "install", "chrome"],
                check=True,
                capture_output=True
            )

        print("✅ Environment ready! All dependencies isolated in .venv/")

    # If we're here and not in the venv, we should recommend using the venv
    if not in_venv:
        print("\n⚠️  Running outside virtual environment")
        print("   Recommended: Use scripts/run.py to ensure clean execution")
        print("   Or activate: source .venv/bin/activate")


# Check environment when module is imported
ensure_venv_and_run()
```

### scripts/api_client.py

```python
#!/usr/bin/env python3
"""
API-first Youmind client.
Business operations use HTTP APIs only. Browser is only for auth bootstrap/refresh.
"""

from __future__ import annotations

import hashlib
import json
import mimetypes
from pathlib import Path
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, List, Optional

from config import STATE_FILE, YOUMIND_BASE_URL


class ApiError(RuntimeError):
    pass


class AuthError(ApiError):
    pass


def _board_id_from_url(board_url: str) -> str:
    parsed = urllib.parse.urlparse(board_url)
    parts = [p for p in parsed.path.split("/") if p]
    if len(parts) >= 2 and parts[0] == "boards":
        return parts[1]
    raise ValueError(f"Invalid board URL: {board_url}")


class YoumindApiClient:
    def __init__(self, timezone: str = "Asia/Shanghai"):
        self.base_url = YOUMIND_BASE_URL.rstrip("/")
        self.timezone = timezone
        self._cookie_header = self._load_cookie_header()

    @staticmethod
    def board_id_from_url(board_url: str) -> str:
        return _board_id_from_url(board_url)

    def _load_cookie_header(self) -> str:
        if not STATE_FILE.exists():
            raise AuthError(f"Auth state not found: {STATE_FILE}")

        state = json.loads(STATE_FILE.read_text())
        cookies = state.get("cookies", [])
        pairs = []
        for cookie in cookies:
            domain = cookie.get("domain", "")
            if "youmind.com" not in domain:
                continue
            name = cookie.get("name")
            value = cookie.get("value")
            if name and value is not None:
                pairs.append(f"{name}={value}")

        if not pairs:
            raise AuthError("No Youmind cookies found in state.json")

        return "; ".join(pairs)

    def _headers(self, referer: Optional[str] = None, extra: Optional[Dict[str, str]] = None) -> Dict[str, str]:
        headers: Dict[str, str] = {
            "accept": "*/*",
            "accept-language": "zh,en-US;q=0.9,en;q=0.8",
            "cache-control": "no-cache",
            "content-type": "application/json",
            "origin": self.base_url,
            "pragma": "no-cache",
            "referer": referer or f"{self.base_url}/boards",
            "sec-ch-ua": '"Not(A:Brand";v="8", "Chromium";v="144"',
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": '"macOS"',
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "same-origin",
            "user-agent": (
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
            ),
            "x-client-type": "web",
            "x-time-zone": self.timezone,
            "cookie": self._cookie_header,
        }
        if extra:
            headers.update(extra)
        return headers

    def _post(self, path: str, payload: Dict[str, Any], referer: Optional[str] = None, extra_headers: Optional[Dict[str, str]] = None) -> str:
        url = f"{self.base_url}{path}"
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=data,
            method="POST",
            headers=self._headers(referer=referer, extra=extra_headers),
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as response:
                return response.read().decode("utf-8", "ignore")
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", "ignore")
            if exc.code in (401, 403):
                raise AuthError(f"HTTP {exc.code}: {body}") from exc
            raise ApiError(f"HTTP {exc.code}: {body}") from exc

    @staticmethod
    def _try_json(text: str) -> Any:
        try:
            return json.loads(text)
        except Exception:
            return text

    @staticmethod
    def parse_sse_events(text: str) -> List[Dict[str, Any]]:
        events: List[Dict[str, Any]] = []
        for line in text.splitlines():
            line = line.strip()
            if not line.startswith("data:"):
                continue
            payload = line[5:].strip()
            if not payload:
                continue
            try:
                events.append(json.loads(payload))
            except Exception:
                events.append({"raw": payload})
        return events

    def ping_auth(self) -> bool:
        _ = self.list_boards()
        return True

    # Board APIs
    def list_boards(self) -> Any:
        return self._try_json(self._post("/api/v1/listBoards", {}))

    def find_boards(self, query: str) -> List[Dict[str, Any]]:
        query_l = query.lower()
        boards = self.list_boards()
        if not isinstance(boards, list):
            return []
        out = []
        for board in boards:
            name = str(board.get("name", "")).lower()
            bid = str(board.get("id", "")).lower()
            if query_l in name or query_l in bid:
                out.append(board)
        return out

    def get_board_detail(self, board_id: str) -> Any:
        return self._try_json(self._post("/api/v1/board/getBoardDetail", {"id": board_id}))

    def create_board(
        self,
        name: str,
        prompt: Optional[str] = None,
        description: str = "",
        icon_name: str = "Game",
        icon_color: str = "--function-red",
    ) -> Any:
        payload: Dict[str, Any] = {
            "name": name,
            "description": description,
            "icon": {"name": icon_name, "color": icon_color},
        }
        if prompt:
            payload["prompt"] = prompt
        return self._try_json(self._post("/api/v1/createBoard", payload))

    # Material APIs
    def add_link(self, board_id: str, url: str) -> Any:
        payload = {"url": url, "board_id": board_id}
        referer = f"{self.base_url}/boards/{board_id}"
        return self._try_json(self._post("/api/v1/tryCreateSnipByUrl", payload, referer=referer))

    def get_snips(self, ids: List[str]) -> Any:
        payload = {"ids": ids}
        return self._try_json(self._post("/api/v1/snip/getSnips", payload, extra_headers={"x-use-snake-case": "true"}))

    def list_picks(self, board_id: str) -> Any:
        return self._try_json(self._post("/api/v1/pick/listPicks", {"board_id": board_id}))

    def upload_file(self, board_id: str, file_path: str) -> Dict[str, Any]:
        path = Path(file_path).expanduser().resolve()
        if not path.exists():
            raise FileNotFoundError(path)
        raw = path.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()

        signed_url = self._post("/api/v1/genSignedPutUrlIfNotExist", {"hash": digest}).strip()
        if not signed_url.startswith("http"):
            raise ApiError(f"Unexpected signed URL response: {signed_url[:200]}")

        put_headers = {
            "content-type": mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        }
        put_req = urllib.request.Request(signed_url, data=raw, method="PUT", headers=put_headers)
        with urllib.request.urlopen(put_req, timeout=120) as response:
            if response.status // 100 != 2:
                raise ApiError(f"Upload failed with status {response.status}")

        cdn_url = signed_url.split("?", 1)[0]
        # Returns file id string
        file_record_id = self._post(
            "/api/v1/createFileRecordFromCdnUrl",
            {"cdnUrl": cdn_url, "name": path.name},
        ).strip()

        # Attach file to board and create material entry.
        text_file = self._try_json(
            self._post(
                "/api/v1/createTextFile",
                {
                    "file": {"name": path.name, "hash": digest},
                    "board_id": board_id,
                },
                referer=f"{self.base_url}/boards/{board_id}",
            )
        )

        return {
            "file_path": str(path),
            "sha256": digest,
            "signed_url": signed_url,
            "cdn_url": cdn_url,
            "file_record_id": file_record_id,
            "material": text_file,
        }

    # Chat APIs
    def create_chat(
        self,
        board_id: str,
        message: str,
        message_mode: str = "agent",
        max_mode: bool = False,
    ) -> Dict[str, Any]:
        payload = {
            "origin": {"type": "board", "id": board_id},
            "board_id": board_id,
            "message": message,
            "message_mode": message_mode,
            "max_mode": max_mode,
        }
        raw = self._post("/api/v2/chatAssistant/createChat", payload, referer=f"{self.base_url}/boards/{board_id}")
        return {"raw": raw, "events": self.parse_sse_events(raw)}

    def send_message(
        self,
        chat_id: str,
        board_id: str,
        message: str,
        message_mode: str = "agent",
        max_mode: bool = False,
    ) -> Dict[str, Any]:
        payload = {
            "chat_id": chat_id,
            "message": message,
            "board_id": board_id,
            "message_mode": message_mode,
            "origin": {"type": "board", "id": board_id},
            "max_mode": max_mode,
        }
        raw = self._post("/api/v2/chatAssistant/sendMessage", payload, referer=f"{self.base_url}/boards/{board_id}")
        return {"raw": raw, "events": self.parse_sse_events(raw)}

    def list_chat_history(self, board_id: str) -> Any:
        payload = {"origin": {"type": "board", "id": board_id}}
        return self._try_json(self._post("/api/v2/chatAssistant/listChatHistory", payload, referer=f"{self.base_url}/boards/{board_id}"))

    def get_chat_detail_by_origin(self, board_id: str) -> Any:
        payload = {"type": "board", "id": board_id}
        return self._try_json(self._post("/api/v2/chatAssistant/getChatDetailByOrigin", payload, referer=f"{self.base_url}/boards/{board_id}"))

    def get_chat_detail(self, chat_id: str) -> Any:
        return self._try_json(self._post("/api/v2/chatAssistant/getChatDetail", {"chatId": chat_id}))

    def mark_chat_as_read(self, chat_id: str) -> Any:
        return self._try_json(self._post("/api/v2/chatAssistant/markChatAsRead", {"chat_id": chat_id}))
```

### scripts/ask_question.py

```python
#!/usr/bin/env python3
"""Backward-compatible question entrypoint implemented with API-only chat calls."""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from api_client import AuthError, YoumindApiClient


def _print(data):
    print(json.dumps(data, indent=2, ensure_ascii=False))


def _resolve_board_id(client: YoumindApiClient, board_id: str | None, board_url: str | None) -> str:
    if board_id:
        return board_id
    if board_url:
        return client.board_id_from_url(board_url)
    raise ValueError("Provide --board-id or --board-url")


def main() -> int:
    parser = argparse.ArgumentParser(description="Ask Youmind board via API")
    parser.add_argument("--question", required=True)
    parser.add_argument("--board-id")
    parser.add_argument("--board-url")
    parser.add_argument("--chat-id", help="If provided, send to existing chat; otherwise create new chat")
    parser.add_argument("--message-mode", default="agent")
    parser.add_argument("--max-mode", action="store_true")
    args = parser.parse_args()

    try:
        client = YoumindApiClient()
        bid = _resolve_board_id(client, args.board_id, args.board_url)

        if args.chat_id:
            result = client.send_message(
                chat_id=args.chat_id,
                board_id=bid,
                message=args.question,
                message_mode=args.message_mode,
                max_mode=args.max_mode,
            )
        else:
            result = client.create_chat(
                board_id=bid,
                message=args.question,
                message_mode=args.message_mode,
                max_mode=args.max_mode,
            )

        _print(result)
        return 0

    except AuthError as exc:
        print(f"❌ Auth error: {exc}")
        print("Run: python scripts/run.py auth_manager.py setup")
        return 1
    except Exception as exc:
        print(f"❌ Error: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/auth_manager.py

```python
#!/usr/bin/env python3
"""
Authentication manager for Youmind.
Handles login state persistence for browser automation.
"""

import argparse
import json
import re
import shutil
import sys
import time
from pathlib import Path
from typing import Any, Dict

from patchright.sync_api import BrowserContext, sync_playwright

# Add scripts directory to import path
sys.path.insert(0, str(Path(__file__).parent))

from browser_utils import BrowserFactory
from config import (
    AUTH_INFO_FILE,
    BROWSER_STATE_DIR,
    DATA_DIR,
    STATE_FILE,
    YOUMIND_OVERVIEW_URL,
    YOUMIND_SIGN_IN_URL,
)


class AuthManager:
    """Manages Youmind authentication state and validation."""

    def __init__(self):
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        BROWSER_STATE_DIR.mkdir(parents=True, exist_ok=True)

        self.state_file = STATE_FILE
        self.auth_info_file = AUTH_INFO_FILE
        self.browser_state_dir = BROWSER_STATE_DIR

    def is_authenticated(self) -> bool:
        """Return True if local auth state file exists."""
        if not self.state_file.exists():
            return False

        age_days = (time.time() - self.state_file.stat().st_mtime) / 86400
        if age_days > 7:
            print(f"⚠️ Browser state is {age_days:.1f} days old, re-auth may be required")

        return True

    def get_auth_info(self) -> Dict[str, Any]:
        """Return auth metadata and state age."""
        info = {
            "authenticated": self.is_authenticated(),
            "state_file": str(self.state_file),
            "state_exists": self.state_file.exists(),
        }

        if self.auth_info_file.exists():
            try:
                with open(self.auth_info_file, "r") as f:
                    saved_info = json.load(f)
                info.update(saved_info)
            except Exception:
                pass

        if info["state_exists"]:
            info["state_age_hours"] = (time.time() - self.state_file.stat().st_mtime) / 3600

        return info

    def setup_auth(self, headless: bool = False, timeout_minutes: int = 10) -> bool:
        """Interactive sign-in flow for Youmind."""
        print("🔐 Starting Youmind authentication setup...")
        print(f"  Timeout: {timeout_minutes} minutes")
        print("  Browser should stay visible for manual login.")

        playwright = None
        context = None

        try:
            playwright = sync_playwright().start()
            context = BrowserFactory.launch_persistent_context(playwright, headless=headless)

            page = context.new_page()
            page.goto(YOUMIND_SIGN_IN_URL, wait_until="domcontentloaded")

            # Already logged in.
            if "youmind.com" in page.url and "sign-in" not in page.url:
                print("  ✅ Already authenticated")
                self._save_browser_state(context)
                self._save_auth_info()
                return True

            print("\n  ⏳ Please complete login in the opened browser window...")
            timeout_ms = int(timeout_minutes * 60 * 1000)

            # Wait until user leaves sign-in route.
            page.wait_for_url(re.compile(r"^https://youmind\.com/(?!.*sign-in).*"), timeout=timeout_ms)

            print("  ✅ Login successful")
            self._save_browser_state(context)
            self._save_auth_info()
            return True

        except Exception as e:
            print(f"  ❌ Authentication failed or timed out: {e}")
            return False

        finally:
            if context:
                try:
                    context.close()
                except Exception:
                    pass
            if playwright:
                try:
                    playwright.stop()
                except Exception:
                    pass

    def _save_browser_state(self, context: BrowserContext):
        """Persist browser storage state."""
        context.storage_state(path=str(self.state_file))
        print(f"  💾 Saved browser state: {self.state_file}")

    def _save_auth_info(self):
        """Persist auth metadata."""
        try:
            info = {
                "authenticated_at": time.time(),
                "authenticated_at_iso": time.strftime("%Y-%m-%d %H:%M:%S"),
            }
            with open(self.auth_info_file, "w") as f:
                json.dump(info, f, indent=2)
        except Exception:
            pass

    def clear_auth(self) -> bool:
        """Delete local auth state and browser profile cache."""
        print("🗑️ Clearing Youmind authentication data...")

        try:
            if self.state_file.exists():
                self.state_file.unlink()
                print("  ✅ Removed state.json")

            if self.auth_info_file.exists():
                self.auth_info_file.unlink()
                print("  ✅ Removed auth_info.json")

            if self.browser_state_dir.exists():
                shutil.rmtree(self.browser_state_dir)
                self.browser_state_dir.mkdir(parents=True, exist_ok=True)
                print("  ✅ Cleared browser_state/")

            return True

        except Exception as e:
            print(f"  ❌ Failed to clear auth data: {e}")
            return False

    def re_auth(self, headless: bool = False, timeout_minutes: int = 10) -> bool:
        """Clear and run setup again."""
        print("🔄 Starting re-authentication...")
        self.clear_auth()
        return self.setup_auth(headless=headless, timeout_minutes=timeout_minutes)

    def validate_auth(self) -> bool:
        """Validate that saved auth can access Youmind overview."""
        if not self.is_authenticated():
            return False

        print("🔍 Validating Youmind authentication...")

        playwright = None
        context = None

        try:
            playwright = sync_playwright().start()
            context = BrowserFactory.launch_persistent_context(playwright, headless=True)

            page = context.new_page()
            page.goto(YOUMIND_OVERVIEW_URL, wait_until="domcontentloaded", timeout=30000)

            if "youmind.com" in page.url and "sign-in" not in page.url:
                print("  ✅ Authentication is valid")
                return True

            print("  ❌ Authentication is invalid (redirected to sign-in)")
            return False

        except Exception as e:
            print(f"  ❌ Validation failed: {e}")
            return False

        finally:
            if context:
                try:
                    context.close()
                except Exception:
                    pass
            if playwright:
                try:
                    playwright.stop()
                except Exception:
                    pass


def main():
    parser = argparse.ArgumentParser(description="Manage Youmind authentication")

    subparsers = parser.add_subparsers(dest="command", help="Commands")

    setup_parser = subparsers.add_parser("setup", help="Setup authentication")
    setup_parser.add_argument("--headless", action="store_true", help="Run browser headless")
    setup_parser.add_argument("--timeout", type=float, default=10, help="Login timeout minutes")

    subparsers.add_parser("status", help="Check authentication status")
    subparsers.add_parser("validate", help="Validate authentication")
    subparsers.add_parser("clear", help="Clear authentication")

    reauth_parser = subparsers.add_parser("reauth", help="Clear and setup again")
    reauth_parser.add_argument("--timeout", type=float, default=10, help="Login timeout minutes")

    args = parser.parse_args()

    auth = AuthManager()

    if args.command == "setup":
        if auth.setup_auth(headless=args.headless, timeout_minutes=args.timeout):
            print("\n✅ Youmind authentication setup complete")
        else:
            print("\n❌ Authentication setup failed")
            raise SystemExit(1)

    elif args.command == "status":
        info = auth.get_auth_info()
        print("\n🔐 Authentication Status:")
        print(f"  Authenticated: {'Yes' if info['authenticated'] else 'No'}")
        if info.get("state_age_hours") is not None:
            print(f"  State age: {info['state_age_hours']:.1f} hours")
        if info.get("authenticated_at_iso"):
            print(f"  Last auth: {info['authenticated_at_iso']}")
        print(f"  State file: {info['state_file']}")

    elif args.command == "validate":
        if auth.validate_auth():
            print("Authentication is valid")
        else:
            print("Authentication is invalid or expired")
            print("Run: python scripts/run.py auth_manager.py setup")
            raise SystemExit(1)

    elif args.command == "clear":
        if not auth.clear_auth():
            raise SystemExit(1)

    elif args.command == "reauth":
        if auth.re_auth(timeout_minutes=args.timeout):
            print("\n✅ Re-authentication complete")
        else:
            print("\n❌ Re-authentication failed")
            raise SystemExit(1)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
```

### scripts/board_manager.py

```python
#!/usr/bin/env python3
"""Board management via Youmind HTTP APIs (API-only)."""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from api_client import AuthError, YoumindApiClient


def _print(data):
    print(json.dumps(data, indent=2, ensure_ascii=False))


def main() -> int:
    parser = argparse.ArgumentParser(description="Manage Youmind boards via API")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("list", help="List all boards")

    p_find = sub.add_parser("find", help="Find boards by keyword (name/id)")
    p_find.add_argument("--query", required=True)

    p_get = sub.add_parser("get", help="Get board detail by id")
    p_get.add_argument("--id", required=True)

    p_create = sub.add_parser("create", help="Create a new board")
    p_create.add_argument("--name", required=True, help="Board name")
    p_create.add_argument("--prompt", help="Optional first prompt to bootstrap board")
    p_create.add_argument("--description", default="")
    p_create.add_argument("--icon-name", default="Game")
    p_create.add_argument("--icon-color", default="--function-red")

    args = parser.parse_args()

    try:
        client = YoumindApiClient()

        if args.command == "list":
            _print(client.list_boards())
            return 0

        if args.command == "find":
            _print(client.find_boards(args.query))
            return 0

        if args.command == "get":
            _print(client.get_board_detail(args.id))
            return 0

        if args.command == "create":
            _print(
                client.create_board(
                    name=args.name,
                    prompt=args.prompt,
                    description=args.description,
                    icon_name=args.icon_name,
                    icon_color=args.icon_color,
                )
            )
            return 0

        parser.print_help()
        return 1

    except AuthError as exc:
        print(f"❌ Auth error: {exc}")
        print("Run: python scripts/run.py auth_manager.py setup")
        return 1
    except Exception as exc:
        print(f"❌ Error: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/browser_session.py

```python
#!/usr/bin/env python3
"""
Browser session management for Youmind.
Provides a stateful page session abstraction (not used by default CLI flow).
"""

import sys
import time
from pathlib import Path
from typing import Any, Dict, Optional

from patchright.sync_api import BrowserContext

# Add scripts directory to import path
sys.path.insert(0, str(Path(__file__).parent))

from browser_utils import StealthUtils
from config import QUERY_INPUT_SELECTORS, RESPONSE_SELECTORS, THINKING_SELECTORS, YOUMIND_BOARD_URL_PREFIX


class BrowserSession:
    """Represents a single page session connected to one Youmind board."""

    def __init__(self, session_id: str, context: BrowserContext, board_url: str):
        self.id = session_id
        self.created_at = time.time()
        self.last_activity = time.time()
        self.message_count = 0
        self.board_url = board_url
        self.context = context
        self.page = None
        self.stealth = StealthUtils()
        self._initialize()

    def _initialize(self):
        print(f"🚀 Creating session {self.id}...")

        if not self.board_url.startswith(YOUMIND_BOARD_URL_PREFIX):
            raise RuntimeError(f"Invalid Youmind board URL: {self.board_url}")

        self.page = self.context.new_page()
        self.page.goto(self.board_url, wait_until="domcontentloaded", timeout=30000)

        if "sign-in" in self.page.url or "youmind.com" not in self.page.url:
            raise RuntimeError("Authentication required. Run auth_manager.py setup first.")

        self._wait_for_ready()
        self.stealth.random_mouse_movement(self.page)
        self.stealth.random_delay(250, 550)
        print(f"✅ Session {self.id} ready")

    def _wait_for_ready(self):
        for selector in QUERY_INPUT_SELECTORS:
            try:
                self.page.wait_for_selector(selector, timeout=8000, state="visible")
                return
            except Exception:
                continue
        raise RuntimeError("Could not find Youmind chat input")

    def _snapshot_latest_response(self) -> Optional[str]:
        for selector in RESPONSE_SELECTORS:
            try:
                responses = self.page.query_selector_all(selector)
                if responses:
                    text = responses[-1].inner_text().strip()
                    if text:
                        return text
            except Exception:
                continue
        return None

    def _is_thinking(self) -> bool:
        for selector in THINKING_SELECTORS:
            try:
                nodes = self.page.query_selector_all(selector)
                if any(node.is_visible() for node in nodes):
                    return True
            except Exception:
                continue
        return False

    def _first_input_selector(self) -> str:
        for selector in QUERY_INPUT_SELECTORS:
            try:
                self.page.wait_for_selector(selector, timeout=3000, state="visible")
                return selector
            except Exception:
                continue
        raise RuntimeError("Could not locate chat input")

    def ask(self, question: str) -> Dict[str, Any]:
        try:
            self.last_activity = time.time()
            self.message_count += 1

            print(f"💬 [{self.id}] Asking: {question}")
            previous_answer = self._snapshot_latest_response()
            input_selector = self._first_input_selector()

            self.stealth.realistic_click(self.page, input_selector)
            self.stealth.human_type(self.page, input_selector, question)
            self.stealth.random_delay(300, 700)
            self.page.keyboard.press("Enter")

            answer = self._wait_for_latest_answer(previous_answer)
            if not answer:
                raise RuntimeError("Empty response from Youmind")

            return {
                "status": "success",
                "question": question,
                "answer": answer,
                "session_id": self.id,
                "board_url": self.board_url,
            }

        except Exception as e:
            return {
                "status": "error",
                "question": question,
                "error": str(e),
                "session_id": self.id,
            }

    def _wait_for_latest_answer(self, previous_answer: Optional[str], timeout: int = 120) -> str:
        start_time = time.time()
        last_candidate = None
        stable_count = 0

        while time.time() - start_time < timeout:
            if self._is_thinking():
                time.sleep(0.6)
                continue

            candidate = self._snapshot_latest_response()
            if candidate and candidate != previous_answer:
                if candidate == last_candidate:
                    stable_count += 1
                    if stable_count >= 3:
                        return candidate
                else:
                    stable_count = 1
                    last_candidate = candidate

            time.sleep(0.5)

        raise TimeoutError(f"No response received within {timeout} seconds")

    def reset(self):
        self.page.reload(wait_until="domcontentloaded")
        self._wait_for_ready()
        old_count = self.message_count
        self.message_count = 0
        self.last_activity = time.time()
        return old_count

    def close(self):
        if self.page:
            try:
                self.page.close()
            except Exception:
                pass

    def get_info(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "created_at": self.created_at,
            "last_activity": self.last_activity,
            "age_seconds": time.time() - self.created_at,
            "inactive_seconds": time.time() - self.last_activity,
            "message_count": self.message_count,
            "board_url": self.board_url,
        }

    def is_expired(self, timeout_seconds: int = 900) -> bool:
        return (time.time() - self.last_activity) > timeout_seconds


if __name__ == "__main__":
    print("BrowserSession module - use ask_question.py for CLI usage")
```

### scripts/browser_utils.py

```python
"""
Browser utilities for Youmind skill.
Handles browser launch configuration, cookie injection, and human-like actions.
"""

import json
import random
import time
from pathlib import Path
from typing import Optional

from patchright.sync_api import BrowserContext, Page, Playwright

from config import BROWSER_ARGS, BROWSER_PROFILE_DIR, STATE_FILE, USER_AGENT


class BrowserFactory:
    """Factory for creating configured browser contexts."""

    @staticmethod
    def launch_persistent_context(
        playwright: Playwright,
        headless: bool = True,
        user_data_dir: str = str(BROWSER_PROFILE_DIR),
    ) -> BrowserContext:
        """
        Launch a persistent Chrome context with anti-detection defaults.

        We still inject cookies from state.json because session cookies may
        not always persist reliably across launches.
        """
        try:
            context = BrowserFactory._launch(playwright, headless=headless, user_data_dir=user_data_dir)
            BrowserFactory._inject_cookies(context)
            return context
        except Exception as e:
            message = str(e)
            # Auto-recover from stale Chrome profile singleton lock.
            if "ProcessSingleton" in message or "SingletonLock" in message:
                print("  ⚠️ Detected stale Chrome profile lock. Cleaning lock files and retrying once...")
                BrowserFactory._clear_singleton_locks(user_data_dir)
                context = BrowserFactory._launch(playwright, headless=headless, user_data_dir=user_data_dir)
                BrowserFactory._inject_cookies(context)
                return context
            raise

    @staticmethod
    def _launch(playwright: Playwright, headless: bool, user_data_dir: str) -> BrowserContext:
        return playwright.chromium.launch_persistent_context(
            user_data_dir=user_data_dir,
            channel="chrome",
            headless=headless,
            no_viewport=True,
            ignore_default_args=["--enable-automation"],
            user_agent=USER_AGENT,
            args=BROWSER_ARGS,
        )

    @staticmethod
    def _clear_singleton_locks(user_data_dir: str):
        profile_dir = Path(user_data_dir)
        lock_names = ["SingletonLock", "SingletonCookie", "SingletonSocket"]
        for name in lock_names:
            path = profile_dir / name
            try:
                if path.exists():
                    path.unlink()
            except Exception as e:
                print(f"  ⚠️ Could not remove lock file {path}: {e}")

    @staticmethod
    def _inject_cookies(context: BrowserContext):
        """Inject cookies from state.json when available."""
        if not STATE_FILE.exists():
            return

        try:
            with open(STATE_FILE, "r") as f:
                state = json.load(f)
            cookies = state.get("cookies", [])
            if cookies:
                context.add_cookies(cookies)
        except Exception as e:
            print(f"  ⚠️  Could not load state.json: {e}")


class StealthUtils:
    """Small helpers for human-like browser interaction."""

    @staticmethod
    def random_delay(min_ms: int = 100, max_ms: int = 500):
        time.sleep(random.uniform(min_ms / 1000, max_ms / 1000))

    @staticmethod
    def random_mouse_movement(page: Page):
        """Move mouse in short random steps to look less robotic."""
        try:
            start_x = random.randint(100, 500)
            start_y = random.randint(100, 500)
            page.mouse.move(start_x, start_y, steps=6)
            for _ in range(2):
                x = random.randint(80, 1200)
                y = random.randint(80, 700)
                page.mouse.move(x, y, steps=random.randint(4, 10))
                StealthUtils.random_delay(50, 180)
        except Exception:
            # Mouse movement is best-effort only.
            pass

    @staticmethod
    def _resolve_visible_element(page: Page, selector: str) -> Optional[object]:
        element = page.query_selector(selector)
        if element:
            try:
                if element.is_visible():
                    return element
            except Exception:
                return element

        try:
            return page.wait_for_selector(selector, timeout=2000, state="visible")
        except Exception:
            return None

    @staticmethod
    def human_type(page: Page, selector: str, text: str, wpm_min: int = 220, wpm_max: int = 320):
        """Type text with variable per-character delay."""
        element = StealthUtils._resolve_visible_element(page, selector)
        if not element:
            print(f"⚠️ Element not found for typing: {selector}")
            return

        try:
            element.click()
        except Exception:
            pass

        # Convert rough WPM range to per-character delay in ms.
        # Assuming ~5 chars per word.
        min_delay = int((60_000 / (wpm_max * 5)))
        max_delay = int((60_000 / (wpm_min * 5)))

        for char in text:
            element.type(char, delay=random.uniform(min_delay, max_delay))
            if random.random() < 0.04:
                time.sleep(random.uniform(0.08, 0.25))

    @staticmethod
    def realistic_click(page: Page, selector: str) -> bool:
        """Try clicking an element after moving mouse near it."""
        element = StealthUtils._resolve_visible_element(page, selector)
        if not element:
            return False

        try:
            box = element.bounding_box()
            if box:
                x = box["x"] + box["width"] / 2
                y = box["y"] + box["height"] / 2
                page.mouse.move(x, y, steps=5)
        except Exception:
            pass

        StealthUtils.random_delay(80, 220)
        try:
            element.click()
            StealthUtils.random_delay(80, 220)
            return True
        except Exception:
            return False
```

### scripts/chat_manager.py

```python
#!/usr/bin/env python3
"""Chat operations via Youmind HTTP APIs (API-only)."""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from api_client import AuthError, YoumindApiClient


def _print(data):
    print(json.dumps(data, indent=2, ensure_ascii=False))


def _resolve_board_id(client: YoumindApiClient, board_id: str | None, board_url: str | None) -> str:
    if board_id:
        return board_id
    if board_url:
        return client.board_id_from_url(board_url)
    raise ValueError("Provide --board-id or --board-url")


def main() -> int:
    parser = argparse.ArgumentParser(description="Chat with Youmind boards via API")
    sub = parser.add_subparsers(dest="command", required=True)

    p_create = sub.add_parser("create", help="Create a new chat with first message")
    p_create.add_argument("--board-id")
    p_create.add_argument("--board-url")
    p_create.add_argument("--message", required=True)
    p_create.add_argument("--message-mode", default="agent")
    p_create.add_argument("--max-mode", action="store_true")

    p_send = sub.add_parser("send", help="Send message to existing chat")
    p_send.add_argument("--board-id")
    p_send.add_argument("--board-url")
    p_send.add_argument("--chat-id", required=True)
    p_send.add_argument("--message", required=True)
    p_send.add_argument("--message-mode", default="agent")
    p_send.add_argument("--max-mode", action="store_true")

    p_history = sub.add_parser("history", help="List chat history by board")
    p_history.add_argument("--board-id")
    p_history.add_argument("--board-url")

    p_origin = sub.add_parser("detail-by-origin", help="Get chat detail by board origin")
    p_origin.add_argument("--board-id")
    p_origin.add_argument("--board-url")

    p_detail = sub.add_parser("detail", help="Get chat detail by chat id")
    p_detail.add_argument("--chat-id", required=True)

    p_mark = sub.add_parser("mark-read", help="Mark chat as read")
    p_mark.add_argument("--chat-id", required=True)

    p_img = sub.add_parser("generate-image", help="Create image via chat")
    p_img.add_argument("--board-id")
    p_img.add_argument("--board-url")
    p_img.add_argument("--prompt", required=True)

    p_slides = sub.add_parser("generate-slides", help="Create slides via chat")
    p_slides.add_argument("--board-id")
    p_slides.add_argument("--board-url")
    p_slides.add_argument("--prompt", required=True)

    args = parser.parse_args()

    try:
        client = YoumindApiClient()

        if args.command == "create":
            bid = _resolve_board_id(client, args.board_id, args.board_url)
            _print(
                client.create_chat(
                    board_id=bid,
                    message=args.message,
                    message_mode=args.message_mode,
                    max_mode=args.max_mode,
                )
            )
            return 0

        if args.command == "send":
            bid = _resolve_board_id(client, args.board_id, args.board_url)
            _print(
                client.send_message(
                    chat_id=args.chat_id,
                    board_id=bid,
                    message=args.message,
                    message_mode=args.message_mode,
                    max_mode=args.max_mode,
                )
            )
            return 0

        if args.command == "history":
            bid = _resolve_board_id(client, args.board_id, args.board_url)
            _print(client.list_chat_history(bid))
            return 0

        if args.command == "detail-by-origin":
            bid = _resolve_board_id(client, args.board_id, args.board_url)
            _print(client.get_chat_detail_by_origin(bid))
            return 0

        if args.command == "detail":
            _print(client.get_chat_detail(args.chat_id))
            return 0

        if args.command == "mark-read":
            _print(client.mark_chat_as_read(args.chat_id))
            return 0

        if args.command == "generate-image":
            bid = _resolve_board_id(client, args.board_id, args.board_url)
            message = f"生成一张图片：{args.prompt}"
            _print(client.create_chat(board_id=bid, message=message, message_mode="agent", max_mode=False))
            return 0

        if args.command == "generate-slides":
            bid = _resolve_board_id(client, args.board_id, args.board_url)
            message = f"创建 Slides：{args.prompt}"
            _print(client.create_chat(board_id=bid, message=message, message_mode="agent", max_mode=False))
            return 0

        parser.print_help()
        return 1

    except AuthError as exc:
        print(f"❌ Auth error: {exc}")
        print("Run: python scripts/run.py auth_manager.py setup")
        return 1
    except Exception as exc:
        print(f"❌ Error: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/cleanup_manager.py

```python
#!/usr/bin/env python3
"""
Cleanup Manager for Youmind Skill
Manages cleanup of skill data and browser state
"""

import shutil
import argparse
from pathlib import Path
from typing import Dict, List, Any


class CleanupManager:
    """
    Manages cleanup of Youmind skill data

    Features:
    - Preview what will be deleted
    - Selective cleanup options
    - Library preservation
    - Safe deletion with confirmation
    """

    def __init__(self):
        """Initialize the cleanup manager"""
        # Skill directory paths
        self.skill_dir = Path(__file__).parent.parent
        self.data_dir = self.skill_dir / "data"

    def get_cleanup_paths(self, preserve_library: bool = False) -> Dict[str, Any]:
        """
        Get paths that would be cleaned up

        Args:
            preserve_library: Keep library.json if True

        Returns:
            Dict with paths and sizes

        Note: .venv is NEVER deleted - it's part of the skill infrastructure
        """
        paths = {
            'browser_state': [],
            'sessions': [],
            'library': [],
            'auth': [],
            'other': []
        }

        total_size = 0

        if self.data_dir.exists():
            # Browser state
            browser_state_dir = self.data_dir / "browser_state"
            if browser_state_dir.exists():
                for item in browser_state_dir.iterdir():
                    size = self._get_size(item)
                    paths['browser_state'].append({
                        'path': str(item),
                        'size': size,
                        'type': 'dir' if item.is_dir() else 'file'
                    })
                    total_size += size

            # Sessions
            sessions_file = self.data_dir / "sessions.json"
            if sessions_file.exists():
                size = sessions_file.stat().st_size
                paths['sessions'].append({
                    'path': str(sessions_file),
                    'size': size,
                    'type': 'file'
                })
                total_size += size

            # Library (unless preserved)
            if not preserve_library:
                library_file = self.data_dir / "library.json"
                if library_file.exists():
                    size = library_file.stat().st_size
                    paths['library'].append({
                        'path': str(library_file),
                        'size': size,
                        'type': 'file'
                    })
                    total_size += size

            # Auth info
            auth_info = self.data_dir / "auth_info.json"
            if auth_info.exists():
                size = auth_info.stat().st_size
                paths['auth'].append({
                    'path': str(auth_info),
                    'size': size,
                    'type': 'file'
                })
                total_size += size

            # Other files in data dir (but NEVER .venv!)
            for item in self.data_dir.iterdir():
                if item.name not in ['browser_state', 'sessions.json', 'library.json', 'auth_info.json']:
                    size = self._get_size(item)
                    paths['other'].append({
                        'path': str(item),
                        'size': size,
                        'type': 'dir' if item.is_dir() else 'file'
                    })
                    total_size += size

        return {
            'categories': paths,
            'total_size': total_size,
            'total_items': sum(len(items) for items in paths.values())
        }

    def _get_size(self, path: Path) -> int:
        """Get size of file or directory in bytes"""
        if path.is_file():
            return path.stat().st_size
        elif path.is_dir():
            total = 0
            try:
                for item in path.rglob('*'):
                    if item.is_file():
                        total += item.stat().st_size
            except Exception:
                pass
            return total
        return 0

    def _format_size(self, size: int) -> str:
        """Format size in human-readable form"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024:
                return f"{size:.1f} {unit}"
            size /= 1024
        return f"{size:.1f} TB"

    def perform_cleanup(
        self,
        preserve_library: bool = False,
        dry_run: bool = False
    ) -> Dict[str, Any]:
        """
        Perform the actual cleanup

        Args:
            preserve_library: Keep library.json if True
            dry_run: Preview only, don't delete

        Returns:
            Dict with cleanup results
        """
        cleanup_data = self.get_cleanup_paths(preserve_library)
        deleted_items = []
        failed_items = []
        deleted_size = 0

        if dry_run:
            return {
                'dry_run': True,
                'would_delete': cleanup_data['total_items'],
                'would_free': cleanup_data['total_size']
            }

        # Perform deletion
        for category, items in cleanup_data['categories'].items():
            for item_info in items:
                path = Path(item_info['path'])
                try:
                    if path.exists():
                        if path.is_dir():
                            shutil.rmtree(path)
                        else:
                            path.unlink()
                        deleted_items.append(str(path))
                        deleted_size += item_info['size']
                        print(f"  ✅ Deleted: {path.name}")
                except Exception as e:
                    failed_items.append({
                        'path': str(path),
                        'error': str(e)
                    })
                    print(f"  ❌ Failed: {path.name} ({e})")

        # Recreate browser_state dir if everything was deleted
        if not preserve_library and not failed_items:
            browser_state_dir = self.data_dir / "browser_state"
            browser_state_dir.mkdir(parents=True, exist_ok=True)

        return {
            'deleted_items': deleted_items,
            'failed_items': failed_items,
            'deleted_size': deleted_size,
            'deleted_count': len(deleted_items),
            'failed_count': len(failed_items)
        }

    def print_cleanup_preview(self, preserve_library: bool = False):
        """Print a preview of what will be cleaned"""
        data = self.get_cleanup_paths(preserve_library)

        print("\n🔍 Cleanup Preview")
        print("=" * 60)

        for category, items in data['categories'].items():
            if items:
                print(f"\n📁 {category.replace('_', ' ').title()}:")
                for item in items:
                    path = Path(item['path'])
                    size_str = self._format_size(item['size'])
                    type_icon = "📂" if item['type'] == 'dir' else "📄"
                    print(f"  {type_icon} {path.name:<30} {size_str:>10}")

        print("\n" + "=" * 60)
        print(f"Total items: {data['total_items']}")
        print(f"Total size: {self._format_size(data['total_size'])}")

        if preserve_library:
            print("\n📚 Library will be preserved")

        print("\nThis preview shows what would be deleted.")
        print("Use --confirm to actually perform the cleanup.")


def main():
    """Command-line interface for cleanup management"""
    parser = argparse.ArgumentParser(
        description='Clean up Youmind skill data',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Preview what will be deleted
  python cleanup_manager.py

  # Perform cleanup (delete everything)
  python cleanup_manager.py --confirm

  # Cleanup but keep library
  python cleanup_manager.py --confirm --preserve-library

  # Force cleanup without preview
  python cleanup_manager.py --confirm --force
        """
    )

    parser.add_argument(
        '--confirm',
        action='store_true',
        help='Actually perform the cleanup (without this, only preview)'
    )

    parser.add_argument(
        '--preserve-library',
        action='store_true',
        help='Keep the board library (library.json)'
    )

    parser.add_argument(
        '--force',
        action='store_true',
        help='Skip confirmation prompt'
    )

    args = parser.parse_args()

    # Initialize manager
    manager = CleanupManager()

    if args.confirm:
        # Show preview first unless forced
        if not args.force:
            manager.print_cleanup_preview(args.preserve_library)

            print("\n⚠️  WARNING: This will delete the files shown above!")
            print("   Note: .venv is preserved (part of skill infrastructure)")
            response = input("Are you sure? (yes/no): ")

            if response.lower() != 'yes':
                print("Cleanup cancelled.")
                return

        # Perform cleanup
        print("\n🗑️ Performing cleanup...")
        result = manager.perform_cleanup(args.preserve_library, dry_run=False)

        print(f"\n✅ Cleanup complete!")
        print(f"  Deleted: {result['deleted_count']} items")
        print(f"  Freed: {manager._format_size(result['deleted_size'])}")

        if result['failed_count'] > 0:
            print(f"  ⚠️ Failed: {result['failed_count']} items")

    else:
        # Just show preview
        manager.print_cleanup_preview(args.preserve_library)
        print("\n💡 Note: Virtual environment (.venv) is never deleted")
        print("   It's part of the skill infrastructure, not user data")


if __name__ == "__main__":
    main()
```

### scripts/config.py

```python
"""Configuration for Youmind skill (API-first)."""

from pathlib import Path

# Paths
SKILL_DIR = Path(__file__).parent.parent
DATA_DIR = SKILL_DIR / "data"
BROWSER_STATE_DIR = DATA_DIR / "browser_state"
BROWSER_PROFILE_DIR = BROWSER_STATE_DIR / "browser_profile"
STATE_FILE = BROWSER_STATE_DIR / "state.json"
AUTH_INFO_FILE = DATA_DIR / "auth_info.json"
LIBRARY_FILE = DATA_DIR / "library.json"

# Youmind URLs
YOUMIND_BASE_URL = "https://youmind.com"
YOUMIND_SIGN_IN_URL = f"{YOUMIND_BASE_URL}/sign-in"
YOUMIND_OVERVIEW_URL = f"{YOUMIND_BASE_URL}/overview"
YOUMIND_BOARD_URL_PREFIX = f"{YOUMIND_BASE_URL}/boards/"

# Browser configuration
BROWSER_ARGS = [
    "--disable-blink-features=AutomationControlled",
    "--disable-dev-shm-usage",
    "--no-sandbox",
    "--no-first-run",
    "--no-default-browser-check",
]

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"

# Timeouts
LOGIN_TIMEOUT_MINUTES = 10
QUERY_TIMEOUT_SECONDS = 420
PAGE_LOAD_TIMEOUT = 30000
```

### scripts/material_manager.py

```python
#!/usr/bin/env python3
"""Material operations via Youmind HTTP APIs (API-only)."""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from api_client import AuthError, YoumindApiClient


def _print(data):
    print(json.dumps(data, indent=2, ensure_ascii=False))


def _resolve_board_id(client: YoumindApiClient, board_id: str | None, board_url: str | None) -> str:
    if board_id:
        return board_id
    if board_url:
        return client.board_id_from_url(board_url)
    raise ValueError("Provide --board-id or --board-url")


def main() -> int:
    parser = argparse.ArgumentParser(description="Manage board materials via API")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add_link = sub.add_parser("add-link", help="Add a URL to board")
    p_add_link.add_argument("--board-id")
    p_add_link.add_argument("--board-url")
    p_add_link.add_argument("--url", required=True)

    p_upload = sub.add_parser("upload-file", help="Upload a local file to board")
    p_upload.add_argument("--board-id")
    p_upload.add_argument("--board-url")
    p_upload.add_argument("--file", required=True)

    p_snips = sub.add_parser("get-snips", help="Get snips by ids")
    p_snips.add_argument("--ids", required=True, help="Comma-separated snip ids")

    p_picks = sub.add_parser("list-picks", help="List picks by board id")
    p_picks.add_argument("--board-id")
    p_picks.add_argument("--board-url")

    args = parser.parse_args()

    try:
        client = YoumindApiClient()

        if args.command == "add-link":
            bid = _resolve_board_id(client, args.board_id, args.board_url)
            _print(client.add_link(board_id=bid, url=args.url))
            return 0

        if args.command == "upload-file":
            bid = _resolve_board_id(client, args.board_id, args.board_url)
            _print(client.upload_file(board_id=bid, file_path=args.file))
            return 0

        if args.command == "get-snips":
            ids = [x.strip() for x in args.ids.split(",") if x.strip()]
            _print(client.get_snips(ids))
            return 0

        if args.command == "list-picks":
            bid = _resolve_board_id(client, args.board_id, args.board_url)
            _print(client.list_picks(bid))
            return 0

        parser.print_help()
        return 1

    except AuthError as exc:
        print(f"❌ Auth error: {exc}")
        print("Run: python scripts/run.py auth_manager.py setup")
        return 1
    except Exception as exc:
        print(f"❌ Error: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/notebook_manager.py

```python
#!/usr/bin/env python3
"""
Compatibility wrapper.
Deprecated: use board_manager.py instead.
"""

from board_manager import BoardLibrary, main


if __name__ == "__main__":
    print("⚠️ notebook_manager.py is deprecated. Use board_manager.py instead.")
    main()
```

### scripts/run.py

```python
#!/usr/bin/env python3
"""
Universal runner for Youmind skill scripts.
Ensures scripts always run inside the local virtual environment.
"""

import os
import subprocess
import sys
from pathlib import Path


def get_venv_python() -> Path:
    """Return venv python path for current platform."""
    skill_dir = Path(__file__).parent.parent
    venv_dir = skill_dir / ".venv"

    if os.name == "nt":
        return venv_dir / "Scripts" / "python.exe"
    return venv_dir / "bin" / "python"


def ensure_venv() -> Path:
    """Create/setup virtual environment when missing."""
    skill_dir = Path(__file__).parent.parent
    venv_dir = skill_dir / ".venv"
    setup_script = skill_dir / "scripts" / "setup_environment.py"

    if not venv_dir.exists():
        print("🔧 First-time setup: creating virtual environment...")
        result = subprocess.run([sys.executable, str(setup_script)])
        if result.returncode != 0:
            print("❌ Failed to set up environment")
            raise SystemExit(1)
        print("✅ Environment ready")

    return get_venv_python()


def main():
    if len(sys.argv) < 2:
        print("Usage: python scripts/run.py <script_name> [args...]")
        print("\nAvailable scripts:")
        print("  board_manager.py   - Board APIs (list/find/get/create)")
        print("  material_manager.py - Material APIs (add-link/upload-file/get-snips)")
        print("  chat_manager.py    - Chat APIs (create/send/history/detail)")
        print("  ask_question.py    - Compatibility wrapper over chat APIs")
        print("  auth_manager.py    - Browser login bootstrap/validation")
        print("  cleanup_manager.py - Clean local skill data")
        raise SystemExit(1)

    script_name = sys.argv[1]
    script_args = sys.argv[2:]

    if script_name.startswith("scripts/"):
        script_name = script_name[8:]

    if not script_name.endswith(".py"):
        script_name += ".py"

    skill_dir = Path(__file__).parent.parent
    script_path = skill_dir / "scripts" / script_name

    if not script_path.exists():
        print(f"❌ Script not found: {script_name}")
        print(f"   Looked for: {script_path}")
        raise SystemExit(1)

    venv_python = ensure_venv()
    cmd = [str(venv_python), str(script_path)] + script_args

    try:
        result = subprocess.run(cmd)
        raise SystemExit(result.returncode)
    except KeyboardInterrupt:
        print("\n⚠️ Interrupted by user")
        raise SystemExit(130)
    except Exception as e:
        print(f"❌ Error: {e}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
```

### scripts/setup_environment.py

```python
#!/usr/bin/env python3
"""
Environment Setup for Youmind Skill
Manages virtual environment and dependencies automatically
"""

import os
import sys
import subprocess
import venv
from pathlib import Path


class SkillEnvironment:
    """Manages skill-specific virtual environment"""

    def __init__(self):
        # Skill directory paths
        self.skill_dir = Path(__file__).parent.parent
        self.venv_dir = self.skill_dir / ".venv"
        self.requirements_file = self.skill_dir / "requirements.txt"

        # Python executable in venv
        if os.name == 'nt':  # Windows
            self.venv_python = self.venv_dir / "Scripts" / "python.exe"
            self.venv_pip = self.venv_dir / "Scripts" / "pip.exe"
        else:  # Unix/Linux/Mac
            self.venv_python = self.venv_dir / "bin" / "python"
            self.venv_pip = self.venv_dir / "bin" / "pip"

    def ensure_venv(self) -> bool:
        """Ensure virtual environment exists and is set up"""

        # Check if we're already in the correct venv
        if self.is_in_skill_venv():
            print("✅ Already running in skill virtual environment")
            return True

        # Create venv if it doesn't exist
        if not self.venv_dir.exists():
            print(f"🔧 Creating virtual environment in {self.venv_dir.name}/")
            try:
                venv.create(self.venv_dir, with_pip=True)
                print("✅ Virtual environment created")
            except Exception as e:
                print(f"❌ Failed to create venv: {e}")
                return False

        # Install/update dependencies
        if self.requirements_file.exists():
            print("📦 Installing dependencies...")
            try:
                # Upgrade pip first
                subprocess.run(
                    [str(self.venv_pip), "install", "--upgrade", "pip"],
                    check=True,
                    capture_output=True,
                    text=True
                )

                # Install requirements
                result = subprocess.run(
                    [str(self.venv_pip), "install", "-r", str(self.requirements_file)],
                    check=True,
                    capture_output=True,
                    text=True
                )
                print("✅ Dependencies installed")

                # Install Chrome for Patchright (not Chromium!)
                # Using real Chrome ensures cross-platform reliability and consistent browser fingerprinting
                # See: https://github.com/Kaliiiiiiiiii-Vinyzu/patchright-python#anti-detection
                print("🌐 Installing Google Chrome for Patchright...")
                try:
                    subprocess.run(
                        [str(self.venv_python), "-m", "patchright", "install", "chrome"],
                        check=True,
                        capture_output=True,
                        text=True
                    )
                    print("✅ Chrome installed")
                except subprocess.CalledProcessError as e:
                    print(f"⚠️ Warning: Failed to install Chrome: {e}")
                    print("   You may need to run manually: python -m patchright install chrome")
                    print("   Chrome is required (not Chromium) for reliability!")

                return True
            except subprocess.CalledProcessError as e:
                print(f"❌ Failed to install dependencies: {e}")
                print(f"   Output: {e.output if hasattr(e, 'output') else 'No output'}")
                return False
        else:
            print("⚠️ No requirements.txt found, skipping dependency installation")
            return True

    def is_in_skill_venv(self) -> bool:
        """Check if we're already running in the skill's venv"""
        if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
            # We're in a venv, check if it's ours
            venv_path = Path(sys.prefix)
            return venv_path == self.venv_dir
        return False

    def get_python_executable(self) -> str:
        """Get the correct Python executable to use"""
        if self.venv_python.exists():
            return str(self.venv_python)
        return sys.executable

    def run_script(self, script_name: str, args: list = None) -> int:
        """Run a script with the virtual environment"""
        script_path = self.skill_dir / "scripts" / script_name

        if not script_path.exists():
            print(f"❌ Script not found: {script_path}")
            return 1

        # Ensure venv is set up
        if not self.ensure_venv():
            print("❌ Failed to set up environment")
            return 1

        # Build command
        cmd = [str(self.venv_python), str(script_path)]
        if args:
            cmd.extend(args)

        print(f"🚀 Running: {script_name} with venv Python")

        try:
            # Run the script with venv Python
            result = subprocess.run(cmd)
            return result.returncode
        except Exception as e:
            print(f"❌ Failed to run script: {e}")
            return 1

    def activate_instructions(self) -> str:
        """Get instructions for manual activation"""
        if os.name == 'nt':
            activate = self.venv_dir / "Scripts" / "activate.bat"
            return f"Run: {activate}"
        else:
            activate = self.venv_dir / "bin" / "activate"
            return f"Run: source {activate}"


def main():
    """Main entry point for environment setup"""
    import argparse

    parser = argparse.ArgumentParser(
        description='Setup Youmind skill environment'
    )

    parser.add_argument(
        '--check',
        action='store_true',
        help='Check if environment is set up'
    )

    parser.add_argument(
        '--run',
        help='Run a script with the venv (e.g., --run ask_question.py)'
    )

    parser.add_argument(
        'args',
        nargs='*',
        help='Arguments to pass to the script'
    )

    args = parser.parse_args()

    env = SkillEnvironment()

    if args.check:
        if env.venv_dir.exists():
            print(f"✅ Virtual environment exists: {env.venv_dir}")
            print(f"   Python: {env.get_python_executable()}")
            print(f"   To activate manually: {env.activate_instructions()}")
        else:
            print(f"❌ No virtual environment found")
            print(f"   Run setup_environment.py to create it")
        return

    if args.run:
        # Run a script with venv
        return env.run_script(args.run, args.args)

    # Default: ensure environment is set up
    if env.ensure_venv():
        print("\n✅ Environment ready!")
        print(f"   Virtual env: {env.venv_dir}")
        print(f"   Python: {env.get_python_executable()}")
        print(f"\nTo activate manually: {env.activate_instructions()}")
        print(f"Or run scripts directly: python setup_environment.py --run script_name.py")
    else:
        print("\n❌ Environment setup failed")
        return 1


if __name__ == "__main__":
    sys.exit(main() or 0)
```

