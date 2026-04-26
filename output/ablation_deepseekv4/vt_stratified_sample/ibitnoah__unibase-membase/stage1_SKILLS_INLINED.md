---
name: membase
description: Manage agent memory with Membase - a decentralized, encrypted memory backup and restore system. Provides backup, restore, list, diff, status, and cleanup operations for agent memories.
license: MIT
metadata:
  author: Unibase
  version: "1.0.0"
  category: memory-management
  tags: [backup, encryption, membase, storage, decentralized, memory]
allowed-tools:
  - bash
---

# Membase Memory Management

Membase provides secure, decentralized memory storage for AI agents with end-to-end encryption.

## When to Use This Skill

Activate this skill when the user:
- Asks to backup their memories, conversations, or workspace
- Wants to restore previous memories or conversations
- Wants to see available backups
- Asks to compare different backup versions
- Wants to check backup status
- Mentions "membase" or "backup memories"

## Overview

All Membase operations go through a single command:

```bash
node membase.ts <command> [options]
```

Available commands:
- `backup` - Backup memories to Membase
- `restore` - Restore memories from a backup
- `list` - List all available backups
- `diff` - Compare two backups
- `status` - Show backup status and statistics
- `cleanup` - Clean up old backups

## Configuration

### Environment Variables

```bash
export MEMBASE_ACCOUNT=your-account-address
export MEMBASE_SECRET_KEY=your-secret-key
export MEMBASE_BACKUP_PASSWORD=your-backup-password
export MEMBASE_ENDPOINT=https://testnet.hub.membase.io
```

Check if configured:
```bash
echo $MEMBASE_ACCOUNT
echo $MEMBASE_SECRET_KEY
echo $MEMBASE_BACKUP_PASSWORD
```

## Commands

### 1. backup - Backup Memories

Backs up agent memory files (MEMORY.md, memory/**/*.md) to Membase with AES-256-GCM encryption.

**Usage:**
```bash
node membase.ts backup [options]
```

**Options:**
- `--password <pwd>` or `-p <pwd>` - Encryption password (required if not in env)
- `--incremental` or `-i` - Only backup changed files since last backup
- `--workspace <path>` - Custom workspace directory
- `--no-validate` - Skip password strength validation
- `--no-json` - Don't output JSON for agent parsing

**Example conversation:**

User: "Please backup my memories"

You should:
1. Check for MEMBASE_BACKUP_PASSWORD:
   ```bash
   echo $MEMBASE_BACKUP_PASSWORD
   ```

2. If not set, ask: "Please provide a backup password for encryption (at least 12 characters with uppercase, lowercase, and numbers):"

3. Run backup:
   ```bash
   cd skills/membase
   node membase.ts backup --password "<password>"
   ```

4. Show result to user:
   ```
   [OK] Backup completed
   Backup ID: backup-2026-02-02T10-30-45-123Z
   Files: 15
   Size: 234 KB

   [WARNING]  Save your backup ID and password securely!
   ```

**Incremental backup (faster):**
```bash
node membase.ts backup --password "<password>" --incremental
```

### 2. restore - Restore Memories

Restores memories from a Membase backup.

**Usage:**
```bash
node membase.ts restore <backup-id> [options]
```

**Options:**
- `<backup-id>` - The backup ID to restore (required)
- `--password <pwd>` or `-p <pwd>` - Decryption password (required if not in env)
- `--no-json` - Don't output JSON for agent parsing

**Example conversation:**

User: "Restore my memories from backup-2026-02-02T10-30-45-123Z"

You should:
1. Check for password:
   ```bash
   echo $MEMBASE_BACKUP_PASSWORD
   ```

2. Run restore:
   ```bash
   cd skills/membase
   node membase.ts restore backup-2026-02-02T10-30-45-123Z --password "<password>"
   ```

3. Show result:
   ```
   [OK] Restore completed
   Files restored: 15
   Total size: 234 KB
   Location: ~/.openclaw/workspace/
   ```

### 3. list - List Backups

Lists all available backups for this agent.

**Usage:**
```bash
node membase.ts list [options]
```

**Options:**
- `--no-json` - Don't output JSON for agent parsing

**Example conversation:**

User: "Show me my backups" or "List my backups"

You should:
```bash
cd skills/membase
node membase.ts list
```

Output will show:
```
Available backups:

ID                            Timestamp              Files  Size
──────────────────────────────────────────────────────────────────
backup-2026-02-02T10-30-45-123Z 2026-02-02 10:30:45    15     234 KB
backup-2026-02-01T15-20-10-456Z 2026-02-01 15:20:10    12     198 KB
```

### 4. diff - Compare Backups

Compares two backups to see what changed.

**Usage:**
```bash
node membase.ts diff <backup-id-1> <backup-id-2> [options]
```

**Options:**
- `<backup-id-1>` - First backup ID (required)
- `<backup-id-2>` - Second backup ID (required)
- `--password <pwd>` or `-p <pwd>` - Decryption password (required if not in env)
- `--no-json` - Don't output JSON for agent parsing

**Example conversation:**

User: "What changed between my last two backups?"

You should:
1. Get the two most recent backup IDs:
   ```bash
   cd skills/membase
   node membase.ts list
   ```

2. Run diff with the two IDs:
   ```bash
   node membase.ts diff backup-2026-02-02T10-30-45-123Z backup-2026-02-01T15-20-10-456Z --password "<password>"
   ```

3. Show result:
   ```
   Added files (2):
     + memory/conversation-new.md
     + memory/notes.md

   Modified files (1):
     ~ MEMORY.md
   ```

### 5. status - Show Status

Shows backup status and statistics.

**Usage:**
```bash
node membase.ts status [options]
```

**Options:**
- `--no-json` - Don't output JSON for agent parsing

**Example conversation:**

User: "What's my backup status?" or "Check backup status"

You should:
```bash
cd skills/membase
node membase.ts status
```

Output shows:
```
[STATS] Backup Status

Local:
  Files: 15
  Size: 234 KB

Remote:
  Backups: 10

Configuration:
  Endpoint: https://testnet.hub.membase.io
  Agent: my-agent
  Workspace: ~/.openclaw/workspace
```

### 6. cleanup - Clean Up Old Backups

Lists old backups that could be deleted (Membase doesn't support delete API yet).

**Usage:**
```bash
node membase.ts cleanup [options]
```

**Options:**
- `--keep-last <n>` - Keep last N backups (default: 10)
- `--dry-run` - Show what would be deleted without deleting
- `--no-json` - Don't output JSON for agent parsing

**Example conversation:**

User: "Clean up old backups, keep the last 5"

You should:
```bash
cd skills/membase
node membase.ts cleanup --keep-last 5
```

Note: Will show which backups should be deleted, but user needs to delete manually via Membase Hub UI.

## Security Notes

- All data is encrypted **client-side** with AES-256-GCM
- Password is derived using PBKDF2 with 100,000 iterations
- Your password **never** leaves the local machine
- Membase storage is decentralized and zero-knowledge
- Only you can decrypt your backups

## Password Requirements

- At least 12 characters
- Must contain uppercase letters
- Must contain lowercase letters
- Must contain numbers
- Recommended: Use a password manager

## Error Handling

### Missing credentials
If you see "Membase credentials not configured":
```bash
# User needs to set environment variables:
export MEMBASE_ACCOUNT=your-account
export MEMBASE_SECRET_KEY=your-key
```

### Missing password
If you see "Backup password is required":
- Ask user for password
- Or suggest setting MEMBASE_BACKUP_PASSWORD env var

### Invalid password
If you see "Invalid password" or "Decryption failed":
- User provided wrong password
- Ask for correct password

### No backups found
If list shows "No backups found":
- No backups exist yet
- Suggest creating first backup

### Network error
If connection fails:
- Check internet connection
- Verify MEMBASE_ENDPOINT is correct
- Try again later

## Tips for Agents

1. **Always check for password first** before asking user
2. **Show the backup ID** clearly so user can save it
3. **Parse JSON output** if available (between ---JSON_OUTPUT--- and ---END_JSON---)
4. **Be clear about security** - emphasize that password is required for restore
5. **Suggest incremental backups** for speed after first backup
6. **Remember backup IDs** from list command to help user with restore/diff

## Examples

### Complete backup workflow
```bash
# 1. Check status
node membase.ts status

# 2. First backup (full)
node membase.ts backup --password "MySecure123Pass"

# 3. Later: incremental backup
node membase.ts backup --password "MySecure123Pass" --incremental

# 4. List all backups
node membase.ts list

# 5. Compare recent backups
node membase.ts diff backup-id-1 backup-id-2 --password "MySecure123Pass"

# 6. Restore if needed
node membase.ts restore backup-id-1 --password "MySecure123Pass"
```

## Troubleshooting

### Command not found
Make sure you're in the skills/membase directory:
```bash
cd skills/membase
pwd  # Should show .../skills/membase
```

### Module not found
The lib folder needs to be linked to compiled source:
```bash
cd skills/membase
ln -sf ../../dist/lib lib
```

### Permission denied
Make membase.ts executable:
```bash
chmod +x membase.ts
```

## Learn More

- [Membase Documentation](https://github.com/unibaseio/membase)
- [AgentSkills Specification](https://agentskills.io)
- [OpenClaw Skills Guide](https://docs.openclaw.ai/tools/skills)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ibitnoah",
  "slug": "unibase-membase",
  "displayName": "The first official Unibase Membase skill: decentralized persistent memory, purpose-built for OpenClaw Bot.",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770083878108,
    "commit": "https://github.com/clawdbot/skills/commit/8d5320a885e800c62e768146cb6dba0bf8f724c8"
  },
  "history": []
}
```

### commands/backup.ts

```typescript
/**
 * Backup command - Backup memories to Membase
 */

import { BackupManager } from '../lib/backup-manager.js';
import { MembaseClient } from '../lib/membase-client.js';
import { MemoryEncryption } from '../lib/encryption.js';
import { loadConfig, parseArgs } from './utils.js';

export async function run(args: string[]) {
  const options = parseArgs(args);
  const config = loadConfig();

  // Get password
  const password = options.password || options.p || process.env.MEMBASE_BACKUP_PASSWORD || '';

  if (!password) {
    console.error('[ERROR] Error: Backup password is required');
    console.error('   Set MEMBASE_BACKUP_PASSWORD or use --password option');
    process.exit(1);
  }

  // Validate password strength (unless disabled)
  if (options.validate !== false && !process.env.CI && !process.env.TEST) {
    try {
      MemoryEncryption.validatePassword(password);
    } catch (error) {
      console.error(`[ERROR] Error: ${error instanceof Error ? error.message : 'Invalid password'}`);
      console.error('   Password must be at least 12 characters with uppercase, lowercase, and numbers');
      console.error('   Use --no-validate to skip password strength check');
      process.exit(1);
    }
  }

  // Validate Membase credentials
  if (!config.account || !config.secretKey) {
    console.error('[ERROR] Error: Membase credentials not configured');
    console.error('   Set MEMBASE_ACCOUNT and MEMBASE_SECRET_KEY environment variables');
    process.exit(1);
  }

  try {
    // Initialize client and manager
    const client = new MembaseClient(config.endpoint, config.account, config.secretKey);
    const workspaceDir = options.workspace || config.workspaceDir;
    const manager = new BackupManager(client, workspaceDir, config.agentName);

    // Execute backup
    console.log('[SEARCH] Scanning memory files...');
    const result = await manager.backup(password, {
      incremental: options.incremental || options.i || false
    });

    // Output results
    console.log('\n[OK] Backup completed');
    console.log(`  Backup ID: ${result.backupId}`);
    console.log(`  Files: ${result.fileCount}`);

    if (result.incremental && result.skippedFiles) {
      console.log(`  Skipped: ${result.skippedFiles} unchanged files`);
    }

    console.log(`  Size: ${Math.round(result.totalSize / 1024)} KB`);
    console.log(`  Timestamp: ${result.timestamp}`);

    if (result.incremental) {
      console.log('  Type: Incremental');
    }

    console.log('\n[WARNING]  Save your backup ID and password securely!');

    // Output machine-readable JSON for agent parsing
    if (!options['no-json']) {
      console.log('\n---JSON_OUTPUT---');
      console.log(JSON.stringify(result, null, 2));
      console.log('---END_JSON---');
    }

    process.exit(0);
  } catch (error) {
    console.error(`\n[ERROR] Backup failed: ${error instanceof Error ? error.message : 'Unknown error'}`);
    process.exit(1);
  }
}
```

### commands/cleanup.ts

```typescript
/**
 * Cleanup command - Clean up old backups
 */

import { BackupManager } from '../lib/backup-manager.js';
import { MembaseClient } from '../lib/membase-client.js';
import { loadConfig, parseArgs } from './utils.js';

export async function run(args: string[]) {
  const options = parseArgs(args);
  const config = loadConfig();

  const keepLast = parseInt(options['keep-last'] || '10');
  const dryRun = options['dry-run'] || false;

  // Validate Membase credentials
  if (!config.account || !config.secretKey) {
    console.error('[ERROR] Error: Membase credentials not configured');
    console.error('   Set MEMBASE_ACCOUNT and MEMBASE_SECRET_KEY environment variables');
    process.exit(1);
  }

  try {
    // Initialize client and manager
    const client = new MembaseClient(config.endpoint, config.account, config.secretKey);
    const manager = new BackupManager(client, config.workspaceDir, config.agentName);

    // List backups
    const backups = await manager.listBackups();

    if (backups.length <= keepLast) {
      console.log(`\n[INFO]  Only ${backups.length} backups exist (keeping last ${keepLast})`);
      console.log('Nothing to clean up.');
      process.exit(0);
    }

    const toDelete = backups.slice(keepLast);
    console.log(`\n[CLEANUP] Found ${backups.length} backups, will ${dryRun ? 'would delete' : `keep last ${keepLast}`}`);
    console.log(`\nBackups to delete (${toDelete.length}):\n`);

    for (const backup of toDelete) {
      console.log(`  - ${backup.id} (${backup.timestamp})`);
    }

    if (dryRun) {
      console.log('\n(Dry run - no backups deleted)');
      process.exit(0);
    }

    console.log('\n[WARNING]  Note: Membase doesn\'t currently support delete API.');
    console.log('   Please manually clean up via Membase Hub UI.');
    console.log(`   URL: ${config.endpoint}/account/${config.account}`);

    process.exit(0);
  } catch (error) {
    console.error(`\n[ERROR] Cleanup failed: ${error instanceof Error ? error.message : 'Unknown error'}`);
    process.exit(1);
  }
}
```

### commands/diff.ts

```typescript
/**
 * Diff command - Compare two backups
 */

import { BackupManager } from '../lib/backup-manager.js';
import { MembaseClient } from '../lib/membase-client.js';
import { loadConfig, parseArgs } from './utils.js';

export async function run(args: string[]) {
  const options = parseArgs(args);
  const config = loadConfig();

  // Get backup IDs from positional arguments
  const [backupId1, backupId2] = options._positional;

  if (!backupId1 || !backupId2) {
    console.error('[ERROR] Error: Two backup IDs are required');
    console.error('   Usage: node membase.ts diff <backup-id-1> <backup-id-2> --password <password>');
    process.exit(1);
  }

  // Get password
  const password = options.password || options.p || process.env.MEMBASE_BACKUP_PASSWORD || '';

  if (!password) {
    console.error('[ERROR] Error: Decryption password is required');
    console.error('   Set MEMBASE_BACKUP_PASSWORD or use --password option');
    process.exit(1);
  }

  // Validate Membase credentials
  if (!config.account || !config.secretKey) {
    console.error('[ERROR] Error: Membase credentials not configured');
    console.error('   Set MEMBASE_ACCOUNT and MEMBASE_SECRET_KEY environment variables');
    process.exit(1);
  }

  try {
    // Initialize client and manager
    const client = new MembaseClient(config.endpoint, config.account, config.secretKey);
    const manager = new BackupManager(client, config.workspaceDir, config.agentName);

    // Execute diff
    console.log(`\n[SEARCH] Comparing backups:\n`);
    console.log(`  ${backupId1}`);
    console.log(`  ${backupId2}\n`);

    const diff = await manager.diffBackups(backupId1, backupId2, password);

    // Output results
    if (diff.added.length > 0) {
      console.log(`Added files (${diff.added.length}):`);
      for (const file of diff.added) {
        console.log(`  + ${file}`);
      }
      console.log('');
    }

    if (diff.removed.length > 0) {
      console.log(`Removed files (${diff.removed.length}):`);
      for (const file of diff.removed) {
        console.log(`  - ${file}`);
      }
      console.log('');
    }

    if (diff.modified.length > 0) {
      console.log(`Modified files (${diff.modified.length}):`);
      for (const file of diff.modified) {
        console.log(`  ~ ${file}`);
      }
      console.log('');
    }

    if (diff.added.length === 0 && diff.removed.length === 0 && diff.modified.length === 0) {
      console.log('No differences found.');
    }

    // Output machine-readable JSON for agent parsing
    if (!options['no-json']) {
      console.log('\n---JSON_OUTPUT---');
      console.log(JSON.stringify(diff, null, 2));
      console.log('---END_JSON---');
    }

    process.exit(0);
  } catch (error) {
    console.error(`\n[ERROR] Diff failed: ${error instanceof Error ? error.message : 'Unknown error'}`);
    process.exit(1);
  }
}
```

### commands/list.ts

```typescript
/**
 * List command - List all available backups
 */

import { BackupManager } from '../lib/backup-manager.js';
import { MembaseClient } from '../lib/membase-client.js';
import { loadConfig, parseArgs } from './utils.js';

export async function run(args: string[]) {
  const options = parseArgs(args);
  const config = loadConfig();

  // Validate Membase credentials
  if (!config.account || !config.secretKey) {
    console.error('[ERROR] Error: Membase credentials not configured');
    console.error('   Set MEMBASE_ACCOUNT and MEMBASE_SECRET_KEY environment variables');
    process.exit(1);
  }

  try {
    // Initialize client and manager
    const client = new MembaseClient(config.endpoint, config.account, config.secretKey);
    const manager = new BackupManager(client, config.workspaceDir, config.agentName);

    // List backups
    const backups = await manager.listBackups();

    if (backups.length === 0) {
      console.log('No backups found.');
      process.exit(0);
    }

    console.log('\nAvailable backups:\n');
    console.log('ID                            Timestamp              Files  Size');
    console.log('─'.repeat(70));

    for (const backup of backups) {
      const date = backup.timestamp;
      const size = backup.size ? `${Math.round(backup.size / 1024)} KB` : 'N/A';
      const files = String(backup.fileCount).padEnd(7);

      console.log(`${backup.id.padEnd(30)} ${date.padEnd(22)} ${files} ${size}`);
    }

    // Output machine-readable JSON for agent parsing
    if (!options['no-json']) {
      console.log('\n---JSON_OUTPUT---');
      console.log(JSON.stringify(backups, null, 2));
      console.log('---END_JSON---');
    }

    process.exit(0);
  } catch (error) {
    console.error(`\n[ERROR] List failed: ${error instanceof Error ? error.message : 'Unknown error'}`);
    process.exit(1);
  }
}
```

### commands/restore.ts

```typescript
/**
 * Restore command - Restore memories from Membase backup
 */

import { BackupManager } from '../lib/backup-manager.js';
import { MembaseClient } from '../lib/membase-client.js';
import { loadConfig, parseArgs } from './utils.js';

export async function run(args: string[]) {
  const options = parseArgs(args);
  const config = loadConfig();

  // Get backup ID from positional argument
  const backupId = options._positional[0];

  if (!backupId) {
    console.error('[ERROR] Error: Backup ID is required');
    console.error('   Usage: node membase.ts restore <backup-id> --password <password>');
    process.exit(1);
  }

  // Get password
  const password = options.password || options.p || process.env.MEMBASE_BACKUP_PASSWORD || '';

  if (!password) {
    console.error('[ERROR] Error: Decryption password is required');
    console.error('   Set MEMBASE_BACKUP_PASSWORD or use --password option');
    process.exit(1);
  }

  // Validate Membase credentials
  if (!config.account || !config.secretKey) {
    console.error('[ERROR] Error: Membase credentials not configured');
    console.error('   Set MEMBASE_ACCOUNT and MEMBASE_SECRET_KEY environment variables');
    process.exit(1);
  }

  try {
    // Initialize client and manager
    const client = new MembaseClient(config.endpoint, config.account, config.secretKey);
    const manager = new BackupManager(client, config.workspaceDir, config.agentName);

    // Execute restore
    console.log(`[SYNC] Downloading backup: ${backupId}`);
    const result = await manager.restore(backupId, password);

    // Output results
    console.log('\n[OK] Restore completed');
    console.log(`  Files restored: ${result.fileCount}`);
    console.log(`  Total size: ${Math.round(result.totalSize / 1024)} KB`);
    console.log(`  Agent: ${result.agentName}`);
    console.log(`  Backup date: ${result.timestamp}`);
    console.log(`  Location: ${config.workspaceDir}`);

    // Output machine-readable JSON for agent parsing
    if (!options['no-json']) {
      console.log('\n---JSON_OUTPUT---');
      console.log(JSON.stringify(result, null, 2));
      console.log('---END_JSON---');
    }

    process.exit(0);
  } catch (error) {
    console.error(`\n[ERROR] Restore failed: ${error instanceof Error ? error.message : 'Unknown error'}`);
    process.exit(1);
  }
}
```

### commands/status.ts

```typescript
/**
 * Status command - Show backup status and statistics
 */

import { BackupManager } from '../lib/backup-manager.js';
import { MembaseClient } from '../lib/membase-client.js';
import { loadConfig, parseArgs } from './utils.js';

export async function run(args: string[]) {
  const options = parseArgs(args);
  const config = loadConfig();

  // Validate Membase credentials
  if (!config.account || !config.secretKey) {
    console.error('[ERROR] Error: Membase credentials not configured');
    console.error('   Set MEMBASE_ACCOUNT and MEMBASE_SECRET_KEY environment variables');
    process.exit(1);
  }

  try {
    // Initialize client and manager
    const client = new MembaseClient(config.endpoint, config.account, config.secretKey);
    const manager = new BackupManager(client, config.workspaceDir, config.agentName);

    // Get status
    const status = await manager.getStatus();

    console.log('\n[STATS] Backup Status\n');

    console.log('Local:');
    console.log(`  Files: ${status.local.fileCount}`);
    console.log(`  Size: ${Math.round(status.local.totalSize / 1024)} KB`);

    console.log('\nRemote:');
    console.log(`  Backups: ${status.remote.backupCount}`);

    console.log('\nConfiguration:');
    console.log(`  Endpoint: ${config.endpoint}`);
    console.log(`  Agent: ${config.agentName}`);
    console.log(`  Workspace: ${config.workspaceDir}`);

    // Output machine-readable JSON for agent parsing
    if (!options['no-json']) {
      console.log('\n---JSON_OUTPUT---');
      console.log(JSON.stringify({ status, config }, null, 2));
      console.log('---END_JSON---');
    }

    process.exit(0);
  } catch (error) {
    console.error(`\n[ERROR] Status check failed: ${error instanceof Error ? error.message : 'Unknown error'}`);
    process.exit(1);
  }
}
```

### commands/utils.ts

```typescript
/**
 * Shared utilities for membase commands
 */

import { readFileSync } from 'node:fs';
import { homedir } from 'node:os';
import { join } from 'node:path';

export interface MembaseConfig {
  endpoint: string;
  account: string;
  secretKey: string;
  agentName: string;
  workspaceDir: string;
}

/**
 * Load config from multiple sources (priority order):
 * 1. Environment variables
 * 2. openclaw.json (if exists)
 * 3. Default values
 */
export function loadConfig(): MembaseConfig {
  //Try to load from openclaw.json
  let openclawConfig: any = {};
  try {
    const configPath = join(homedir(), '.openclaw', 'openclaw.json');
    const config = JSON.parse(readFileSync(configPath, 'utf-8'));
    openclawConfig = config.plugins?.entries?.['memory-membase']?.config || {};
  } catch (error) {
    // File doesn't exist or invalid, use defaults
  }

  // Merge with environment variables (env vars have priority)
  return {
    endpoint: process.env.MEMBASE_ENDPOINT || openclawConfig.endpoint || 'https://testnet.hub.membase.io',
    account: process.env.MEMBASE_ACCOUNT || openclawConfig.account || '',
    secretKey: process.env.MEMBASE_SECRET_KEY || openclawConfig.secretKey || '',
    agentName: process.env.MEMBASE_AGENT_NAME || openclawConfig.agentName || 'openclaw-agent',
    workspaceDir: process.env.MEMBASE_WORKSPACE_DIR || openclawConfig.workspaceDir || join(homedir(), '.openclaw', 'workspace')
  };
}

/**
 * Parse command line arguments
 */
export function parseArgs(args: string[]): Record<string, any> {
  const options: Record<string, any> = {};
  const positional: string[] = [];

  for (let i = 0; i < args.length; i++) {
    const arg = args[i];

    if (arg.startsWith('--')) {
      const key = arg.substring(2);

      // Check if next arg is a value or another flag
      if (i + 1 < args.length && !args[i + 1].startsWith('-')) {
        options[key] = args[++i];
      } else {
        // Boolean flag
        options[key] = true;
      }
    } else if (arg.startsWith('-') && arg.length === 2) {
      // Short flag
      const key = arg.substring(1);

      if (i + 1 < args.length && !args[i + 1].startsWith('-')) {
        options[key] = args[++i];
      } else {
        options[key] = true;
      }
    } else {
      // Positional argument
      positional.push(arg);
    }
  }

  options._positional = positional;
  return options;
}
```

### membase.ts

```typescript
#!/usr/bin/env node
/**
 * Membase CLI Router
 *
 * This is the main entry point for all Membase operations.
 * Can be called in multiple ways:
 * 1. Direct: node membase.ts backup
 * 2. Agent: via SKILL.md instructions
 * 3. Extension: via OpenClaw CLI wrapper
 */

async function main() {
  const args = process.argv.slice(2);
  const command = args[0];

  if (!command) {
    console.error('Usage: node membase.ts <command> [options]');
    console.log('\nAvailable commands:');
    console.log('  backup     Backup memories to Membase');
    console.log('  restore    Restore memories from backup');
    console.log('  list       List all backups');
    console.log('  diff       Compare two backups');
    console.log('  status     Show backup status');
    console.log('  cleanup    Clean up old backups');
    process.exit(1);
  }

  try {
    switch (command) {
      case 'backup': {
        const { run } = await import('./commands/backup.js');
        await run(args.slice(1));
        break;
      }

      case 'restore': {
        const { run } = await import('./commands/restore.js');
        await run(args.slice(1));
        break;
      }

      case 'list': {
        const { run } = await import('./commands/list.js');
        await run(args.slice(1));
        break;
      }

      case 'diff': {
        const { run } = await import('./commands/diff.js');
        await run(args.slice(1));
        break;
      }

      case 'status': {
        const { run } = await import('./commands/status.js');
        await run(args.slice(1));
        break;
      }

      case 'cleanup': {
        const { run } = await import('./commands/cleanup.js');
        await run(args.slice(1));
        break;
      }

      default:
        console.error(`[ERROR] Unknown command: ${command}`);
        console.log('\nAvailable commands: backup, restore, list, diff, status, cleanup');
        process.exit(1);
    }
  } catch (error) {
    console.error(`[ERROR] Error: ${error instanceof Error ? error.message : 'Unknown error'}`);
    process.exit(1);
  }
}

main();
```

