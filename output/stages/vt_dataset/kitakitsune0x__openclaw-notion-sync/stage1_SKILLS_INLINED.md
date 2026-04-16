---
name: notion-sync
description: Sync local workspace directories and files to Notion pages using the notion-sync CLI or programmatic API. Use when the user wants to push files to Notion, mirror a directory structure into Notion, initialize notion-sync config, manage ignore patterns, or check sync status.
---

# notion-sync

CLI and library for syncing a local directory tree into Notion. Folders become Notion pages, files become sub-pages with content.

## Quick Reference

### Installation

```bash
npm install -g @kitakitsune/notion-sync
```

Requires Node.js >= 18.

### Initialization

```bash
notion-sync init --token ntn_xxx --page <notion-page-id> [--dir <path>]
```

- Creates `.notion-sync.json` in the target directory
- The Notion integration must be shared with the target root page first

### Sync Commands

```bash
notion-sync sync                   # sync everything
notion-sync sync --dry-run         # preview changes
notion-sync sync --diff            # only sync changed files
notion-sync sync --dir /some/path  # sync a specific directory
notion-sync status                 # show sync state
notion-sync ignore list            # list ignore patterns
notion-sync ignore add "*.env"     # add ignore pattern
```

### Default Ignore Patterns

`node_modules`, `.git`, `dist`, `.notion-sync.json`, `*.lock`, `*.log`

## Programmatic Usage

```typescript
import { syncWorkspace, initConfig, loadConfig, saveConfig } from '@kitakitsune/notion-sync';
import type { NotionSyncConfig } from '@kitakitsune/notion-sync';

const config = loadConfig(process.cwd());
const result = await syncWorkspace(config, { dryRun: false, diffOnly: true });
// result.pushed   - files that were synced
// result.skipped  - files unchanged (when diffOnly)
// result.errors   - files that failed
```

## Architecture

```
src/
  cli.ts     - Commander.js CLI (init, sync, ignore, status)
  sync.ts    - Core sync logic, Notion API calls, checksum diffing
  config.ts  - Load/save/init .notion-sync.json
  types.ts   - NotionSyncConfig interface
  index.ts   - Public API exports
bin/
  notion-sync.js - CLI entry point
```

### Key Implementation Details

- **Checksums**: MD5 hashes stored in `.notion-sync.json` under `checksums` field. Used by `--diff` to skip unchanged files.
- **Content chunking**: File content is split into 1800-character blocks for the Notion API.
- **Page upsert**: Existing pages are updated by deleting all blocks then re-appending. New pages are created with content inline.
- **Folder hierarchy**: Directories are created as Notion pages with folder icon. A `folderCache` avoids redundant API calls.

### Config File Structure

`.notion-sync.json`:

```json
{
  "path": "/absolute/path",
  "notion": {
    "token": "ntn_...",
    "rootPageId": "page-id"
  },
  "ignore": ["node_modules", ".git", "dist", ".notion-sync.json", "*.lock", "*.log"],
  "checksums": { "src/index.ts": "md5hash" }
}
```

## Development

```bash
npm run dev    # watch mode (tsup)
npm run build  # production build
```

Build uses `tsup` to bundle TypeScript to ESM format. Output goes to `dist/`.

## [Additional Markdown]

### README.md

# openclaw-notion-sync

> Sync any workspace or directory to Notion -- folders become pages, files become content.

## Install

```bash
npm install -g @kitakitsune/notion-sync
```

Requires Node.js >= 18.

## Setup

1. Create a Notion integration at [notion.so/my-integrations](https://notion.so/my-integrations)
2. Copy your API token (`ntn_...`)
3. Create a root Notion page and share it with your integration
4. Copy the page ID from the URL

```bash
cd your-project
notion-sync init --token ntn_xxx --page your-page-id
```

This creates a `.notion-sync.json` config file in your project root.

## Usage

```bash
# Sync everything
notion-sync sync

# Preview without making changes
notion-sync sync --dry-run

# Only sync changed files (faster)
notion-sync sync --diff

# Sync a specific directory
notion-sync sync --dir /path/to/folder

# Check sync status
notion-sync status

# Manage ignore patterns
notion-sync ignore list
notion-sync ignore add "*.env"
```

## How it works

notion-sync mirrors your directory structure into Notion:

```
your-project/
  src/           ->  Notion page "src"
    index.ts     ->  Sub-page with file content
  README.md      ->  Notion page with content
  package.json   ->  Notion page with content
```

- **Folders** become Notion pages (folder icon)
- **Files** become Notion sub-pages with their content
- **Checksums** (MD5) track changes so `--diff` only pushes what changed
- **Existing pages** are updated in place (blocks are cleared and re-added)
- Content is chunked into 1800-char blocks to stay within Notion API limits

## Commands

| Command | Description |
|---------|-------------|
| `init --token <token> --page <id> [--dir <path>]` | Initialize config in current (or specified) directory |
| `sync [--dry-run] [--diff] [--dir <path>]` | Sync workspace to Notion |
| `status [--dir <path>]` | Show sync status |
| `ignore list [--dir <path>]` | List ignore patterns |
| `ignore add <pattern> [--dir <path>]` | Add an ignore pattern |

## Config

Config is stored in `.notion-sync.json` in your project root:

```json
{
  "path": "/absolute/path/to/directory",
  "notion": {
    "token": "ntn_...",
    "rootPageId": "your-page-id"
  },
  "ignore": [
    "node_modules",
    ".git",
    "dist",
    ".notion-sync.json",
    "*.lock",
    "*.log"
  ],
  "checksums": {}
}
```

All six ignore patterns above are included by default when you run `init`.

## Programmatic API

You can also use notion-sync as a library:

```typescript
import { syncWorkspace, initConfig, loadConfig, saveConfig } from '@kitakitsune/notion-sync';
import type { NotionSyncConfig } from '@kitakitsune/notion-sync';

const config = loadConfig(process.cwd());
const result = await syncWorkspace(config, { dryRun: false, diffOnly: true });

console.log(result.pushed);  // files synced
console.log(result.skipped); // unchanged files
console.log(result.errors);  // any errors
```

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kitakitsune0x",
  "slug": "openclaw-notion-sync",
  "displayName": "Notion Sync",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771650362250,
    "commit": "https://github.com/openclaw/skills/commit/2c2a21aa8a7fd51c94174941fa0afe174065a6ac"
  },
  "history": []
}
```

### bin/notion-sync.js

```javascript
#!/usr/bin/env node
import('../dist/cli.js');
```

### package.json

```json
{
  "name": "@kitakitsune/notion-sync",
  "version": "0.1.0",
  "description": "Sync any workspace or directory to Notion — folders become pages, files become content",
  "type": "module",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "bin": {
    "notion-sync": "bin/notion-sync.js"
  },
  "files": [
    "dist",
    "bin"
  ],
  "scripts": {
    "build": "tsup src/index.ts src/cli.ts --format esm --dts --clean",
    "dev": "tsup src/index.ts src/cli.ts --format esm --dts --watch",
    "prepublishOnly": "npm run build"
  },
  "keywords": [
    "notion",
    "sync",
    "workspace",
    "files",
    "markdown",
    "ai-agent"
  ],
  "author": "kitakitsune",
  "license": "MIT",
  "engines": {
    "node": ">=18"
  },
  "dependencies": {
    "@notionhq/client": "^2.2.15",
    "chalk": "^5.3.0",
    "commander": "^12.0.0",
    "glob": "^10.3.10",
    "gray-matter": "^4.0.3",
    "ignore": "^5.3.0"
  },
  "devDependencies": {
    "@types/node": "^20.11.0",
    "tsup": "^8.0.1",
    "typescript": "^5.3.3"
  }
}
```

### src/cli.ts

```typescript
#!/usr/bin/env node
import { Command } from 'commander';
import chalk from 'chalk';
import path from 'path';
import { initConfig, loadConfig, saveConfig } from './config.js';
import { syncWorkspace } from './sync.js';

const program = new Command();

program
  .name('notion-sync')
  .description('Sync any workspace or directory to Notion')
  .version('0.1.0');

// ── INIT ─────────────────────────────────────────────────────────────────────
program
  .command('init')
  .description('Initialize notion-sync in the current directory')
  .requiredOption('--token <token>', 'Notion API token (ntn_...)')
  .requiredOption('--page <id>', 'Root Notion page ID to sync into')
  .option('--dir <path>', 'Directory to sync (default: current dir)', process.cwd())
  .action(({ token, page, dir }) => {
    const absDir = path.resolve(dir);
    initConfig(absDir, token, page);
    console.log(chalk.green('✅ notion-sync initialized!'));
    console.log(chalk.dim(`Config saved to: ${absDir}/.notion-sync.json`));
    console.log(chalk.dim('Run: notion-sync sync'));
  });

// ── SYNC ─────────────────────────────────────────────────────────────────────
program
  .command('sync')
  .description('Sync workspace to Notion')
  .option('--dir <path>', 'Directory to sync (default: current dir)', process.cwd())
  .option('--dry-run', 'Preview what would be synced without making changes')
  .option('--diff', 'Only sync files that changed since last sync')
  .action(async ({ dir, dryRun, diff }) => {
    const absDir = path.resolve(dir);
    const config = loadConfig(absDir);

    console.log(chalk.bold(`Syncing ${absDir} to Notion...`));
    if (dryRun) console.log(chalk.yellow('Dry run — no changes will be made'));

    const result = await syncWorkspace(config, { dryRun, diffOnly: diff });

    if (result.pushed.length > 0) {
      console.log(chalk.green(`\n✅ ${dryRun ? 'Would sync' : 'Synced'} ${result.pushed.length} file(s):`));
      for (const f of result.pushed) console.log(chalk.dim(`  ${f}`));
    }
    if (result.skipped.length > 0) {
      console.log(chalk.dim(`\n⏭  Skipped ${result.skipped.length} unchanged file(s)`));
    }
    if (result.errors.length > 0) {
      console.log(chalk.red(`\n❌ ${result.errors.length} error(s):`));
      for (const e of result.errors) console.log(chalk.red(`  ${e}`));
    }

    if (!dryRun) saveConfig(absDir, config);
  });

// ── IGNORE ───────────────────────────────────────────────────────────────────
program
  .command('ignore')
  .description('Manage ignore patterns')
  .argument('<action>', 'add or list')
  .argument('[pattern]', 'Pattern to add')
  .option('--dir <path>', 'Directory (default: current dir)', process.cwd())
  .action((action, pattern, { dir }) => {
    const absDir = path.resolve(dir);
    const config = loadConfig(absDir);

    if (action === 'list') {
      console.log(chalk.bold('Ignored patterns:'));
      for (const p of config.ignore) console.log(chalk.dim(`  ${p}`));
    } else if (action === 'add' && pattern) {
      if (!config.ignore.includes(pattern)) {
        config.ignore.push(pattern);
        saveConfig(absDir, config);
        console.log(chalk.green(`✅ Added: ${pattern}`));
      } else {
        console.log(chalk.yellow('Pattern already exists'));
      }
    } else {
      console.log(chalk.red('Usage: notion-sync ignore add <pattern>'));
    }
  });

// ── STATUS ────────────────────────────────────────────────────────────────────
program
  .command('status')
  .description('Show sync status')
  .option('--dir <path>', 'Directory (default: current dir)', process.cwd())
  .action(({ dir }) => {
    const absDir = path.resolve(dir);
    const config = loadConfig(absDir);
    const synced = Object.keys(config.checksums).length;
    console.log(chalk.bold('notion-sync status'));
    console.log(`  Directory:  ${absDir}`);
    console.log(`  Root page:  ${config.notion.rootPageId}`);
    console.log(`  Synced:     ${synced} file(s)`);
    console.log(`  Ignored:    ${config.ignore.join(', ')}`);
  });

program.parse();
```

### src/config.ts

```typescript
import fs from 'fs';
import path from 'path';
import type { NotionSyncConfig } from './types.js';

const CONFIG_FILE = '.notion-sync.json';

export function findConfig(dir: string): string | null {
  const file = path.join(dir, CONFIG_FILE);
  return fs.existsSync(file) ? file : null;
}

export function loadConfig(dir: string): NotionSyncConfig {
  const file = findConfig(dir);
  if (!file) throw new Error(`No ${CONFIG_FILE} found. Run: notion-sync init`);
  return JSON.parse(fs.readFileSync(file, 'utf8'));
}

export function saveConfig(dir: string, config: NotionSyncConfig): void {
  const file = path.join(dir, CONFIG_FILE);
  fs.writeFileSync(file, JSON.stringify(config, null, 2));
}

export function initConfig(dir: string, token: string, rootPageId: string): NotionSyncConfig {
  const config: NotionSyncConfig = {
    path: dir,
    notion: { token, rootPageId },
    ignore: ['node_modules', '.git', 'dist', '.notion-sync.json', '*.lock', '*.log'],
    checksums: {}
  };
  saveConfig(dir, config);
  return config;
}
```

### src/index.ts

```typescript
export { syncWorkspace } from './sync.js';
export { initConfig, loadConfig, saveConfig } from './config.js';
export type { NotionSyncConfig } from './types.js';
```

### src/sync.ts

```typescript
import fs from 'fs';
import path from 'path';
import crypto from 'crypto';
import { Client } from '@notionhq/client';
import ignore from 'ignore';
import chalk from 'chalk';
import type { NotionSyncConfig } from './types.js';

function md5(content: string): string {
  return crypto.createHash('md5').update(content).digest('hex');
}

function buildIgnore(patterns: string[]) {
  const ig = ignore();
  ig.add(patterns);
  // also respect .gitignore if present
  return ig;
}

function getFiles(dir: string, ig: ReturnType<typeof ignore>, base = dir): string[] {
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  const files: string[] = [];
  for (const entry of entries) {
    const rel = path.relative(base, path.join(dir, entry.name));
    if (ig.ignores(rel)) continue;
    if (entry.isDirectory()) {
      files.push(...getFiles(path.join(dir, entry.name), ig, base));
    } else {
      files.push(rel);
    }
  }
  return files;
}

async function getOrCreatePage(
  client: Client,
  parentId: string,
  title: string,
  existingPages: Map<string, string>
): Promise<string> {
  if (existingPages.has(title)) return existingPages.get(title)!;

  const res = await client.pages.create({
    parent: { page_id: parentId },
    icon: { type: 'emoji', emoji: '📄' },
    properties: {
      title: { title: [{ text: { content: title } }] }
    }
  });
  existingPages.set(title, res.id);
  return res.id;
}

async function getOrCreateFolder(
  client: Client,
  parentId: string,
  name: string,
  existingPages: Map<string, string>
): Promise<string> {
  if (existingPages.has(name)) return existingPages.get(name)!;

  const res = await client.pages.create({
    parent: { page_id: parentId },
    icon: { type: 'emoji', emoji: '📁' },
    properties: {
      title: { title: [{ text: { content: name } }] }
    }
  });
  existingPages.set(name, res.id);
  return res.id;
}

async function listChildPages(client: Client, pageId: string): Promise<Map<string, string>> {
  const map = new Map<string, string>();
  try {
    const res = await client.blocks.children.list({ block_id: pageId });
    for (const block of res.results) {
      if ('type' in block && block.type === 'child_page') {
        map.set((block as any).child_page.title, block.id);
      }
    }
  } catch {}
  return map;
}

async function upsertFilePage(
  client: Client,
  parentId: string,
  filename: string,
  content: string,
  existingPages: Map<string, string>
): Promise<void> {
  const MAX = 1800;
  const chunks = [];
  for (let i = 0; i < content.length; i += MAX) {
    chunks.push(content.slice(i, i + MAX));
  }

  const blocks = chunks.map(chunk => ({
    object: 'block' as const,
    type: 'paragraph' as const,
    paragraph: { rich_text: [{ text: { content: chunk } }] }
  }));

  if (existingPages.has(filename)) {
    const pageId = existingPages.get(filename)!;
    // clear existing blocks
    const existing = await client.blocks.children.list({ block_id: pageId });
    for (const b of existing.results) {
      await client.blocks.delete({ block_id: b.id });
    }
    if (blocks.length > 0) {
      await client.blocks.children.append({ block_id: pageId, children: blocks });
    }
  } else {
    const page = await client.pages.create({
      parent: { page_id: parentId },
      icon: { type: 'emoji', emoji: '📄' },
      properties: {
        title: { title: [{ text: { content: filename } }] }
      },
      children: blocks
    });
    existingPages.set(filename, page.id);
  }
}

export async function syncWorkspace(
  config: NotionSyncConfig,
  options: { dryRun?: boolean; diffOnly?: boolean } = {}
): Promise<{ pushed: string[]; skipped: string[]; errors: string[] }> {
  const client = new Client({ auth: config.notion.token });
  const ig = buildIgnore(config.ignore);
  const files = getFiles(config.path, ig);
  const pushed: string[] = [];
  const skipped: string[] = [];
  const errors: string[] = [];

  // Build folder page cache from root
  const rootChildren = await listChildPages(client, config.notion.rootPageId);
  const folderCache = new Map<string, { id: string; children: Map<string, string> }>();

  for (const relPath of files) {
    const absPath = path.join(config.path, relPath);
    let content: string;
    try {
      content = fs.readFileSync(absPath, 'utf8');
    } catch {
      errors.push(`Cannot read: ${relPath}`);
      continue;
    }

    const checksum = md5(content);
    if (options.diffOnly && config.checksums[relPath] === checksum) {
      skipped.push(relPath);
      continue;
    }

    if (options.dryRun) {
      pushed.push(relPath);
      continue;
    }

    try {
      const parts = relPath.split(path.sep);
      const filename = parts.pop()!;

      let parentId = config.notion.rootPageId;
      let parentChildren = rootChildren;

      // Create folder hierarchy
      for (const folder of parts) {
        if (!folderCache.has(folder)) {
          const folderId = await getOrCreateFolder(client, parentId, folder, parentChildren);
          const children = await listChildPages(client, folderId);
          folderCache.set(folder, { id: folderId, children });
        }
        const cached = folderCache.get(folder)!;
        parentId = cached.id;
        parentChildren = cached.children;
      }

      await upsertFilePage(client, parentId, filename, content, parentChildren);
      config.checksums[relPath] = checksum;
      pushed.push(relPath);
    } catch (e: any) {
      errors.push(`${relPath}: ${e.message}`);
    }
  }

  return { pushed, skipped, errors };
}
```

### src/types.ts

```typescript
export interface NotionSyncConfig {
  path: string;
  notion: {
    token: string;
    rootPageId: string;
  };
  ignore: string[];
  checksums: Record<string, string>; // filepath → md5
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "strict": true,
    "outDir": "dist",
    "declaration": true,
    "esModuleInterop": true,
    "skipLibCheck": true
  },
  "include": ["src"]
}
```

