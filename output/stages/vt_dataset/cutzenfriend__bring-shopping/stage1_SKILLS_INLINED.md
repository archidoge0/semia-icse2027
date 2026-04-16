---
name: bring-shopping
description: Manage Bring! shopping lists via the unofficial bring-shopping Node.js library using email/password login. Use for listing lists, reading items, adding/removing items, and checking/unchecking items when API-style access is acceptable.
---

# Bring Shopping

## Overview

Use the `bring-shopping` npm package to access Bring! lists with email/password credentials. Default list is "Willig" unless the user specifies otherwise.

## Quick Start

1. Install dependency in the skill folder:
   - `npm install bring-shopping`
2. Set environment variables in the Clawdbot config (preferred) or shell:
   - `BRING_EMAIL` and `BRING_PASSWORD`
3. Run the CLI script:
   - `node scripts/bring_cli.mjs items --list "Willig"`

## Tasks

### Show lists

- `node scripts/bring_cli.mjs lists`

### Show items

- `node scripts/bring_cli.mjs items --list "Willig"`

### Add items

- `node scripts/bring_cli.mjs add --item "Milch" --spec "2L" --list "Willig"`

### Remove items

- `node scripts/bring_cli.mjs remove --item "Milch" --list "Willig"`

### Check items

- `node scripts/bring_cli.mjs check --item "Milch" --list "Willig"`

### Uncheck items

- `node scripts/bring_cli.mjs uncheck --item "Milch" --spec "2L" --list "Willig"`

## Notes

- Store credentials in Clawdbot config env so they are not bundled with the skill.
- If the list name is ambiguous, run `lists` and ask which list to use.
- If an item is already checked, `uncheck` re-adds it to the purchase list.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cutzenfriend",
  "slug": "bring-shopping",
  "displayName": "Bring! Shopping List App (Unofficial)",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1768405688116,
    "commit": "https://github.com/clawdbot/skills/commit/ffa765b75619482b3324dedd00b8755bb3e4f6c6"
  },
  "history": []
}
```

### scripts/bring_cli.mjs

```
#!/usr/bin/env node
import Bring from 'bring-shopping';

const args = process.argv.slice(2);
const command = args[0];

function getFlag(name, fallback) {
  const idx = args.indexOf(name);
  if (idx === -1) return fallback;
  const value = args[idx + 1];
  return value ?? fallback;
}

function hasFlag(name) {
  return args.includes(name);
}

function usage() {
  console.log(`Usage:
  bring_cli.mjs lists
  bring_cli.mjs items [--list "Willig"]
  bring_cli.mjs add --item "Milch" [--spec "2L"] [--list "Willig"]
  bring_cli.mjs remove --item "Milch" [--list "Willig"]
  bring_cli.mjs check --item "Milch" [--list "Willig"]
  bring_cli.mjs uncheck --item "Milch" [--spec "2L"] [--list "Willig"]

Env:
  BRING_EMAIL, BRING_PASSWORD
`);
}

async function main() {
  if (!command || hasFlag('--help')) {
    usage();
    process.exit(0);
  }

  const mail = process.env.BRING_EMAIL;
  const password = process.env.BRING_PASSWORD;
  if (!mail || !password) {
    console.error('Missing BRING_EMAIL or BRING_PASSWORD environment variables.');
    process.exit(1);
  }

  const bring = new Bring({ mail, password });
  await bring.login();

  if (command === 'lists') {
    const lists = await bring.loadLists();
    console.log(JSON.stringify(lists.lists, null, 2));
    return;
  }

  const listNameOrId = getFlag('--list', 'Willig');
  const lists = await bring.loadLists();
  const list = lists.lists.find((entry) => entry.listUuid === listNameOrId || entry.name === listNameOrId);
  if (!list) {
    console.error(`List not found: ${listNameOrId}`);
    process.exit(1);
  }

  if (command === 'items') {
    const items = await bring.getItems(list.listUuid);
    console.log(JSON.stringify(items, null, 2));
    return;
  }

  const item = getFlag('--item', null);
  if (!item) {
    console.error('Missing --item argument.');
    process.exit(1);
  }

  if (command === 'add') {
    const spec = getFlag('--spec', '');
    await bring.saveItem(list.listUuid, item, spec);
    console.log(`Added: ${item}`);
    return;
  }

  if (command === 'remove') {
    await bring.removeItem(list.listUuid, item);
    console.log(`Removed: ${item}`);
    return;
  }

  if (command === 'check') {
    await bring.moveToRecentList(list.listUuid, item);
    console.log(`Checked: ${item}`);
    return;
  }

  if (command === 'uncheck') {
    const spec = getFlag('--spec', '');
    await bring.saveItem(list.listUuid, item, spec);
    console.log(`Unchecked: ${item}`);
    return;
  }

  console.error(`Unknown command: ${command}`);
  usage();
  process.exit(1);
}

main().catch((error) => {
  console.error(error?.message ?? String(error));
  process.exit(1);
});
```

