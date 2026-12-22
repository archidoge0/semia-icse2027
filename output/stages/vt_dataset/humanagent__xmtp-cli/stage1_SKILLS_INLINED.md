---
name: xmtp-cli
description: >
  Run and script the XMTP CLI for testing, debugging, and interacting with XMTP conversations, groups, and messages.
  Use when the user needs init, send, list, groups, debug, sync, permissions, or content commands from the CLI.
license: MIT
metadata:
  author: xmtp
  version: "1.0.0"
---

# XMTP CLI

Use the `xmtp` command to test, debug, and interact with XMTP conversations, groups, and messages from the command line. This skill is the entry point; use the sub-skills below for specific CLI tasks.

## When to apply

- Testing or debugging XMTP from the command line
- Sending messages or creating and managing groups
- Listing or finding conversations, members, and messages
- Syncing conversations and messages
- Managing group permissions
- Demonstrating content types (text, markdown, attachment, transaction, deeplink, miniapp)

## Sub-skills

| Sub-skill | Use when |
|-----------|----------|
| **setup** | Initialize CLI and configure env (init, env variables) |
| **groups** | Create DM or group, update group metadata |
| **send** | Send messages to address or group |
| **list** | List conversations, members, messages; find by address or inbox |
| **debug** | Get info, resolve address, inspect inbox |
| **sync** | Sync conversations or sync all |
| **permissions** | List/info group permissions, update permissions |
| **content** | Demo text, markdown, attachment, transaction, deeplink, miniapp |
| **debugging** | Enable CLI debug logging (XMTP_FORCE_DEBUG env) |

## How to use

1. Pick the sub-skill that matches the task (e.g. send message → **send**).
2. Read that sub-skill’s `SKILL.md` and its `rules/` for step-by-step guidance.

## Install

```bash
npm install -g @xmtp/cli
# or
pnpm add -g @xmtp/cli
# or
yarn global add @xmtp/cli
```

## Run without install

```bash
npx @xmtp/cli <command> <arguments>
# or pnpx / yarn dlx
```

## Help

```bash
xmtp --help
xmtp <command> --help
```

Full documentation: [docs.xmtp.org](https://docs.xmtp.org)

## [Additional Markdown]

### content/SKILL.md

---
name: xmtp-cli-content
description: Demonstrate XMTP content types from the CLI. Use when sending text, markdown, attachment, transaction, deeplink, or miniapp content.
license: MIT
metadata:
  author: xmtp
  version: "1.0.0"
---

# CLI content

Demonstrate various XMTP content types: text (with reply/reaction), markdown, attachment, transaction, deeplink, miniapp.

## When to apply

- Sending or testing text, markdown, or attachment content
- Sending or testing transaction, deeplink, or miniapp content

## Rules

- `content-types` – `content text` / `markdown` / `attachment` / `transaction` / `deeplink` / `miniapp` and options

## Quick start

```bash
xmtp content text --target 0x1234...
xmtp content markdown --target 0x1234...
xmtp content attachment --target 0x1234...
xmtp content transaction --target 0x1234... --amount 0.1
```

Read `rules/content-types.md` for details.

### content/rules/content-types.md

---
title: Content types (text, markdown, attachment, transaction, deeplink, miniapp)
impact: MEDIUM
tags: content, text, markdown, attachment, transaction, deeplink, miniapp
---

## Content types

Demonstrate XMTP content types by sending sample content to a target or group.

**Text (with reply and reaction):**

```bash
xmtp content text --target 0x1234...
```

**Markdown:**

```bash
xmtp content markdown --target 0x1234...
```

**Attachment:**

```bash
xmtp content attachment --target 0x1234...
```

**Transaction:**

```bash
xmtp content transaction --target 0x1234...
xmtp content transaction --target 0x1234... --amount 0.1
```

**Deeplink and miniapp:**

```bash
xmtp content deeplink --target 0x1234...
xmtp content miniapp --target 0x1234...
```

**Options:**

- `--target <address>` – Target wallet address
- `--group-id <id>` – Group ID (use instead of target for group)
- `--amount <amount>` – Amount for transaction content (default: 0.1)

**Operations:** `text` (default), `markdown`, `attachment`, `transaction`, `deeplink`, `miniapp`

### debug/SKILL.md

---
name: xmtp-cli-debug
description: Get debug and diagnostic information from the XMTP CLI. Use when resolving address, inspecting inbox, or getting general info.
license: MIT
metadata:
  author: xmtp
  version: "1.0.0"
---

# CLI debug

Get debug and diagnostic information: general info, resolve address to inbox ID, inspect address or inbox.

## When to apply

- Getting general CLI/client info
- Resolving an Ethereum address to an inbox ID
- Inspecting address or inbox details
- Checking installations or key package

## Rules

- `info-resolve-address-inbox` – `debug info` / `address` / `inbox` / `resolve` / `installations` / `key-package` and options

## Quick start

```bash
xmtp debug info
xmtp debug resolve --address 0x1234...
xmtp debug address --address 0x1234...
xmtp debug inbox --inbox-id abc...
```

Read `rules/info-resolve-address-inbox.md` for details.

### debug/rules/info-resolve-address-inbox.md

---
title: Debug info, resolve, address, and inbox
impact: HIGH
tags: debug, info, resolve, address, inbox
---

## Debug info, resolve, address, and inbox

**General info:**

```bash
xmtp debug info
```

**Resolve address to inbox ID:**

```bash
xmtp debug resolve --address 0x1234...
```

**Get address information:**

```bash
xmtp debug address --address 0x1234...
```

**Get inbox information:**

```bash
xmtp debug inbox --inbox-id <inbox-id>
```

**Other operations:**

- `debug installations` – Installation details (use with `--address` if applicable)
- `debug key-package` – Key package details (use with `--inbox-id` if applicable)

**Options:**

- `--address <address>` – Ethereum address (for resolve, address, installations)
- `--inbox-id <id>` – Inbox ID (for inbox, key-package)

**Operations:** `info` (default), `address`, `inbox`, `resolve`, `installations`, `key-package`

### debugging/SKILL.md

---
name: xmtp-cli-debugging
description: Enable CLI debug logging with environment variables. Use when troubleshooting or inspecting CLI behavior.
license: MIT
metadata:
  author: xmtp
  version: "1.0.0"
---

# CLI debugging

Enable debug logging for the XMTP CLI via environment variables.

## When to apply

- Troubleshooting CLI behavior or connection issues
- Inspecting verbose logs (debug level)

## Rules

- `force-debug-env` – `XMTP_FORCE_DEBUG` and `XMTP_FORCE_DEBUG_LEVEL`

## Quick start

Set in `.env` or export:

```bash
XMTP_FORCE_DEBUG=true
XMTP_FORCE_DEBUG_LEVEL=debug
```

Read `rules/force-debug-env.md` for details.

### debugging/rules/force-debug-env.md

---
title: Force debug environment variables
impact: LOW
tags: debugging, env, logs
---

## Force debug environment variables

The CLI recognizes these environment variables for debugging.

**Enable debug logs:**

```bash
XMTP_FORCE_DEBUG=true
```

**Set log level (default: "info"):**

```bash
XMTP_FORCE_DEBUG_LEVEL=debug
```

Valid levels: `debug`, `info`, `warn`, `error`.

**Example in `.env`:**

```bash
XMTP_FORCE_DEBUG=true
XMTP_FORCE_DEBUG_LEVEL=debug
```

For more on debugging agents and CLI, see [docs.xmtp.org – debug agents](https://docs.xmtp.org/agents/debug-agents).

### groups/SKILL.md

---
name: xmtp-cli-groups
description: Create and manage XMTP groups and DMs from the CLI. Use when creating a DM or group, or updating group metadata.
license: MIT
metadata:
  author: xmtp
  version: "1.0.0"
---

# CLI groups

Create DMs and groups, and update group metadata with the XMTP CLI.

## When to apply

- Creating a DM with a target address
- Creating a group with member addresses or inbox IDs
- Updating group name or image URL

## Rules

- `create-dm-group` – `groups create` (DM vs group, member-addresses, member-inbox-ids)
- `metadata` – `groups metadata` (group-id, name, image-url)

## Quick start

```bash
# Create DM
xmtp groups create --target 0x123...

# Create group
xmtp groups create --type group --name "Team" --member-addresses "0x123...,0x456..."
```

Read `rules/create-dm-group.md` and `rules/metadata.md` for details.

### groups/rules/create-dm-group.md

---
title: Create DM or group
impact: HIGH
tags: groups, create, dm, group, members
---

## Create DM or group

**Create a DM:**

```bash
xmtp groups create --target <address>
```

`--target` is required for a DM.

**Create a group:**

```bash
xmtp groups create --type group --name "Team" --member-addresses "0x123...,0x456..."
xmtp groups create --type group --name "Team" --member-inbox-ids "inbox1...,inbox2..."
xmtp groups create --type group --name "Team" --member-addresses "0x123..." --member-inbox-ids "inbox1..."
```

**Options:**

- `--target <address>` – Target address (required for DM)
- `--type <type>` – `dm` or `group` (default: `dm`)
- `--name <name>` – Group name
- `--member-addresses <addresses>` – Comma-separated Ethereum addresses
- `--member-inbox-ids <inboxIds>` – Comma-separated inbox IDs

You can use both `--member-addresses` and `--member-inbox-ids` in the same command.

### groups/rules/metadata.md

---
title: Update group metadata
impact: MEDIUM
tags: groups, metadata, name, image
---

## Update group metadata

Update a group’s name or image URL.

```bash
xmtp groups metadata --group-id <id> --name "New Name"
xmtp groups metadata --group-id <id> --image-url https://...
```

**Options:**

- `--group-id <id>` – Group ID (required)
- `--name <name>` – New group name
- `--image-url <url>` – New image URL for the group

### list/SKILL.md

---
name: xmtp-cli-list
description: List conversations, members, and messages from the XMTP CLI. Use when listing or finding conversations.
license: MIT
metadata:
  author: xmtp
  version: "1.0.0"
---

# CLI list

List conversations, members, and messages, or find a conversation by address or inbox ID.

## When to apply

- Listing conversations, members of a conversation, or messages
- Finding a conversation by address or inbox ID

## Rules

- `conversations-members-messages` – `list conversations` / `members` / `messages` and options
- `find` – `list find` by address or inbox-id

## Quick start

```bash
xmtp list conversations
xmtp list members --conversation-id <id>
xmtp list messages --conversation-id <id>
xmtp list find --address 0x1234...
```

Read `rules/conversations-members-messages.md` and `rules/find.md` for details.

### list/rules/conversations-members-messages.md

---
title: List conversations, members, and messages
impact: HIGH
tags: list, conversations, members, messages
---

## List conversations, members, and messages

**List conversations (default):**

```bash
xmtp list conversations
xmtp list conversations --limit 20 --offset 0
```

**List members of a conversation:**

```bash
xmtp list members --conversation-id <id>
```

**List messages in a conversation:**

```bash
xmtp list messages --conversation-id <id>
xmtp list messages --conversation-id <id> --limit 50 --offset 0
```

**Options:**

- `--conversation-id <id>` – Conversation ID (required for `members` and `messages`)
- `--limit <count>` – Maximum results (default: 50)
- `--offset <count>` – Pagination offset (default: 0)

**Operations:** `conversations` (default), `members`, `messages`, `find`

### list/rules/find.md

---
title: Find conversation
impact: MEDIUM
tags: list, find, address, inbox
---

## Find conversation

Find a conversation by Ethereum address or inbox ID.

```bash
xmtp list find --address 0x1234...
xmtp list find --inbox-id <inbox-id>
```

**Options:**

- `--address <address>` – Ethereum address
- `--inbox-id <id>` – Inbox ID

Use one of `--address` or `--inbox-id` to look up the corresponding conversation.

### permissions/SKILL.md

---
name: xmtp-cli-permissions
description: Manage group permissions from the XMTP CLI. Use when listing, inspecting, or updating group permissions.
license: MIT
metadata:
  author: xmtp
  version: "1.0.0"
---

# CLI permissions

List members and permissions, get group info, or update group permissions.

## When to apply

- Listing members and permissions for a group
- Getting detailed group info
- Updating permission rules (e.g. update-metadata, admin-only)

## Rules

- `list-info` – `permissions list` and `permissions info` with group-id
- `update-permissions` – `permissions update-permissions` with features and permissions

## Quick start

```bash
xmtp permissions list --group-id <id>
xmtp permissions info --group-id <id>
xmtp permissions update-permissions --group-id <id> --features update-metadata --permissions admin-only
```

Read `rules/list-info.md` and `rules/update-permissions.md` for details.

### permissions/rules/list-info.md

---
title: List permissions and group info
impact: MEDIUM
tags: permissions, list, info, group
---

## List permissions and group info

**List members and permissions:**

```bash
xmtp permissions list --group-id <id>
```

**Get detailed group info:**

```bash
xmtp permissions info --group-id <id>
```

**Options:**

- `--group-id <id>` – Group ID (required)

**Operations:** `list` (default), `info`, `update-permissions`

### permissions/rules/update-permissions.md

---
title: Update group permissions
impact: MEDIUM
tags: permissions, update, features, admin
---

## Update group permissions

Update which features are allowed and who can use them.

```bash
xmtp permissions update-permissions --group-id <id> --features update-metadata --permissions admin-only
```

**Options:**

- `--group-id <id>` – Group ID (required)
- `--features <features>` – Comma-separated features to update (e.g. `update-metadata`)
- `--permissions <type>` – Permission type: `everyone`, `disabled`, `admin-only`, `super-admin-only`

**Examples:**

```bash
xmtp permissions update-permissions --group-id <id> --features update-metadata --permissions admin-only
xmtp permissions update-permissions --group-id <id> --features add-members,remove-members --permissions admin-only
```

### send/SKILL.md

---
name: xmtp-cli-send
description: Send messages to an address or group from the XMTP CLI. Use when sending a message or waiting for a response.
license: MIT
metadata:
  author: xmtp
  version: "1.0.0"
---

# CLI send

Send messages to a wallet address or group from the command line.

## When to apply

- Sending a message to an address or group
- Sending and waiting for a reply (interactive or scripted)

## Rules

- `send-messages` – `send` with target/group-id, message, wait, timeout

## Quick start

```bash
# Send to address
xmtp send --target 0x1234... --message "Hello!"

# Send to group
xmtp send --group-id <group-id> --message "Welcome!"

# Send and wait for response
xmtp send --target 0x1234... --wait --timeout 60000
```

Read `rules/send-messages.md` for details.

### send/rules/send-messages.md

---
title: Send messages
impact: HIGH
tags: send, message, target, group, wait
---

## Send messages

Send a message to a wallet address or to a group.

**Send to address:**

```bash
xmtp send --target 0x1234... --message "Hello!"
xmtp send -t 0x1234... -m "Hello!"
```

**Send to group:**

```bash
xmtp send --group-id <group-id> --message "Welcome!"
```

**Send and wait for response:**

```bash
xmtp send --target 0x1234... --message "Hello!" --wait
xmtp send --target 0x1234... --message "Hello!" --wait --timeout 60000
```

**Options:**

- `--target <address>` / `-t` – Target wallet address
- `--group-id <id>` – Group ID (use instead of target for group)
- `--message <text>` / `-m` – Message text (default: "hello world")
- `--wait` – Wait for a response after sending (default: false)
- `--timeout <ms>` – Timeout in ms when waiting for response (default: 30000)

### setup/SKILL.md

---
name: xmtp-cli-setup
description: Initialize the XMTP CLI and configure environment variables. Use when setting up or changing CLI config (init, .env, gateway, env).
license: MIT
metadata:
  author: xmtp
  version: "1.0.0"
---

# CLI setup

Initialize your XMTP CLI configuration and set required environment variables.

## When to apply

- First-time CLI setup or generating a new ephemeral wallet
- Using an existing private key or custom gateway
- Configuring env for dev, production, or local

## Rules

- `init` – Run `xmtp init`, options, and generated `.env`
- `env-variables` – Required and optional env vars, `.env` example

## Quick start

```bash
# Ephemeral wallet, dev env (default)
xmtp init

# Existing key, production
xmtp init --private-key 0x1234... --env production
```

Read `rules/init.md` and `rules/env-variables.md` for details.

### setup/rules/env-variables.md

---
title: CLI environment variables
impact: CRITICAL
tags: env, configuration, .env
---

## CLI environment variables

Set these in your `.env` file (or export in shell). `xmtp init` generates a `.env` with required values.

**Required:**

- `XMTP_ENV` – `dev`, `production`, or `local`
- `XMTP_WALLET_KEY` – Private key for Ethereum wallet (hex with `0x`)
- `XMTP_DB_ENCRYPTION_KEY` – Database encryption key

**Optional:**

- `XMTP_DB_DIRECTORY` – Database directory (default: current working directory)
- `XMTP_GATEWAY_HOST` – XMTP Gateway URL (overrides env-based default)

**Example `.env`:**

```bash
XMTP_ENV=dev
XMTP_WALLET_KEY=0x...
XMTP_DB_ENCRYPTION_KEY=...
XMTP_DB_DIRECTORY=my/database/dir
XMTP_GATEWAY_HOST=https://...
```

### setup/rules/init.md

---
title: Initialize CLI configuration
impact: CRITICAL
tags: init, setup, env, gateway
---

## Initialize CLI configuration

Creates a `.env` file with the necessary XMTP CLI configuration.

**Quick start (ephemeral wallet, dev):**

```bash
xmtp init
```

**Options:**

- `--ephemeral` – Generate a new random wallet key (default; conflicts with `--private-key`)
- `--private-key <key>` – Use existing private key in hex with `0x` prefix (conflicts with `--ephemeral`)
- `--gateway <url>` – XMTP Gateway URL (sets `XMTP_GATEWAY_HOST`)
- `--env <environment>` – `dev`, `production`, or `local` (sets `XMTP_ENV`; defaults to `dev` unless `--gateway` is set)

**Examples:**

```bash
xmtp init --ephemeral
xmtp init --private-key 0x1234...
xmtp init --gateway https://my-gateway.example.com
xmtp init --env production
xmtp init --private-key 0x1234... --gateway https://... --env production
```

**Generated `.env` contents:**

- `XMTP_WALLET_KEY`
- `XMTP_DB_ENCRYPTION_KEY`
- `XMTP_GATEWAY_HOST` (if `--gateway` specified)
- `XMTP_ENV`
- Comment with wallet address

### sync/SKILL.md

---
name: xmtp-cli-sync
description: Sync conversations and messages with the XMTP CLI. Use when syncing conversations or syncing all.
license: MIT
metadata:
  author: xmtp
  version: "1.0.0"
---

# CLI sync

Sync conversations and groups, or sync all conversations and messages.

## When to apply

- Syncing conversations (incremental)
- Syncing all conversations and messages (full sync)

## Rules

- `sync-syncall` – `sync` and `syncall` commands

## Quick start

```bash
# Sync conversations
xmtp sync

# Sync all conversations and messages
xmtp syncall
```

Read `rules/sync-syncall.md` for details.

### sync/rules/sync-syncall.md

---
title: Sync and syncall
impact: MEDIUM
tags: sync, syncall, conversations, messages
---

## Sync and syncall

**Sync conversations:**

```bash
xmtp sync
```

Syncs conversations and groups (incremental).

**Sync all conversations and messages:**

```bash
xmtp syncall
```

Syncs all conversations and their messages. Use when you need a full sync or after onboarding or reconnecting.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "humanagent",
  "slug": "xmtp-cli",
  "displayName": "XMTP CLI",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769993827831,
    "commit": "https://github.com/clawdbot/skills/commit/22a2692a7f60d4f09bb2a60baf7b0f5d87d20dfa"
  },
  "history": []
}
```

