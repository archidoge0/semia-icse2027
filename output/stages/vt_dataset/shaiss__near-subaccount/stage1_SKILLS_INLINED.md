---
name: near-subaccount
description: Create, list, delete, and manage NEAR subaccounts with bulk distribution operations.
---

# NEAR Subaccount Manager Skill

Create and manage NEAR subaccounts easily.

## Description

This skill provides tools to create, list, and delete NEAR subaccounts. Also includes bulk operations for distributing NEAR tokens to multiple subaccounts.

## Features

- Create subaccounts
- List all subaccounts under an account
- Delete subaccounts
- Bulk distribute NEAR to multiple subaccounts
- Clean command-line interface

## Commands

### `near-subaccount create <subaccount_name> [master_account]`
Create a new subaccount.

**Parameters:**
- `subaccount_name` - Name of the subaccount (without .master.account)
- `master_account` - Master account (optional, uses default)

**Example:**
```bash
near-subaccount create wallet myaccount.near
# Creates: wallet.myaccount.near
```

### `near-subaccount list [account_id]`
List all subaccounts under an account.

**Parameters:**
- `account_id` - Account to list subaccounts for (optional, uses default)

**Example:**
```bash
near-subaccount list myaccount.near
```

### `near-subaccount delete <subaccount_id> [master_account]`
Delete a subaccount.

**Parameters:**
- `subaccount_id` - Full subaccount ID to delete
- `master_account` - Master account (optional, uses default)

### `near-subaccount distribute <file.json> [amount]`
Bulk distribute NEAR from master account to subaccounts listed in a JSON file.

**Parameters:**
- `file.json` - JSON file with subaccount list
- `amount` - NEAR amount to send each (default: 0.1)

**JSON format:**
```json
{
  "subaccounts": [
    "wallet1.myaccount.near",
    "wallet2.myaccount.near",
    "wallet3.myaccount.near"
  ]
}
```

## Configuration

Set your default account:
```bash
export NEAR_ACCOUNT="myaccount.near"
```

## Requirements

- NEAR CLI installed and configured
- Master account with sufficient balance for creating subaccounts (~0.1 NEAR each)

## References

- NEAR CLI: https://docs.near.org/tools/near-cli
- Subaccount docs: https://docs.near.org/concepts/account/subaccounts

## [Additional Markdown]

### README.md

# NEAR Subaccount Manager Skill

Create and manage NEAR subaccounts from the command line.

## Installation

The skill is installed in `~/.openclaw/skills/near-subaccount/`

## Usage

### Create a Subaccount

```bash
export NEAR_ACCOUNT="myaccount.near"
node scripts/subaccount.js create wallet
```

Creates: `wallet.myaccount.near`

### List Subaccounts

```bash
node scripts/subaccount.js list myaccount.near
```

### Delete a Subaccount

```bash
node scripts/subaccount.js delete wallet.myaccount.near myaccount.near
```

### Bulk Distribute NEAR

Create a `subaccounts.json` file:
```json
{
  "subaccounts": [
    "wallet1.myaccount.near",
    "wallet2.myaccount.near",
    "wallet3.myaccount.near"
  ]
}
```

Then distribute:
```bash
export NEAR_ACCOUNT="myaccount.near"
node scripts/subaccount.js distribute subaccounts.json 0.1
```

## Requirements

- NEAR CLI installed and configured
- Account with sufficient balance (~0.1 NEAR per subaccount)

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "shaiss",
  "slug": "near-subaccount",
  "displayName": "Near Subaccount",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770568923751,
    "commit": "https://github.com/openclaw/skills/commit/a74b3eb111df7c4c83f6b2680b57d6dc61caed01"
  },
  "history": []
}
```

### package.json

```json
{"name":"near-subaccount","version":"1.0.0","description":"OpenClaw skill for NEAR subaccount management","keywords":["near","subaccount","openclaw"],"license":"MIT"}
```

### scripts/subaccount.js

```javascript
#!/usr/bin/env node

const { exec } = require('child_process');
const { promisify } = require('util');
const fs = require('fs').promises;
const execAsync = promisify(exec);

let isTestnet = true;
const networkFlag = isTestnet ? '--networkId testnet' : '';

/**
 * Create a subaccount
 */
async function createSubaccount(subaccountName, masterAccount) {
  const subaccountId = `${subaccountName}.${masterAccount}`;
  const cmd = `near create-account ${subaccountId} --masterAccount ${masterAccount} --initialBalance 0.1 ${networkFlag}`;

  try {
    await execAsync(cmd);
    return subaccountId;
  } catch (error) {
    throw new Error(`Failed to create subaccount: ${error.message}`);
  }
}

/**
 * List subaccounts using contract call
 */
async function listSubaccounts(accountId) {
  const cmd = `near view ${accountId} list_subaccounts ${networkFlag}`;

  try {
    const { stdout } = await execAsync(cmd);
    const result = JSON.parse(stdout);
    return result || [];
  } catch (error) {
    // If contract doesn't support list_subaccounts, return empty
    return [];
  }
}

/**
 * Delete a subaccount
 */
async function deleteSubaccount(subaccountId, masterAccount) {
  const cmd = `near delete-account ${subaccountId} --beneficiaryId ${masterAccount} ${networkFlag}`;

  try {
    await execAsync(cmd);
    return true;
  } catch (error) {
    throw new Error(`Failed to delete subaccount: ${error.message}`);
  }
}

/**
 * Bulk distribute NEAR to subaccounts
 */
async function bulkDistribute(filePath, amount = '0.1', masterAccount) {
  try {
    const data = await fs.readFile(filePath, 'utf8');
    const { subaccounts } = JSON.parse(data);

    if (!Array.isArray(subaccounts)) {
      throw new Error('Invalid JSON: subaccounts must be an array');
    }

    const results = [];
    for (const subaccountId of subaccounts) {
      try {
        const cmd = `near send ${masterAccount} ${subaccountId} ${amount} ${networkFlag}`;
        await execAsync(cmd);
        results.push({ account: subaccountId, status: 'success' });
        console.log(`✅ Sent ${amount} NEAR to ${subaccountId}`);
      } catch (error) {
        results.push({ account: subaccountId, status: 'failed', error: error.message });
        console.error(`❌ Failed to send to ${subaccountId}: ${error.message}`);
      }
    }

    return results;
  } catch (error) {
    throw new Error(`Bulk distribute failed: ${error.message}`);
  }
}

// CLI interface
const command = process.argv[2];
const arg1 = process.argv[3];
const arg2 = process.argv[4] || process.env.NEAR_ACCOUNT;

async function main() {
  try {
    switch (command) {
      case 'create':
        if (!arg1) {
          console.error('Error: Subaccount name required');
          console.error('Usage: near-subaccount create <name> [master_account]');
          process.exit(1);
        }
        if (!arg2) {
          console.error('Error: Master account required');
          console.error('Set NEAR_ACCOUNT env var or pass as argument');
          process.exit(1);
        }
        console.log(`Creating subaccount ${arg1}.${arg2}...`);
        const created = await createSubaccount(arg1, arg2);
        console.log(`✅ Created: ${created}`);
        break;

      case 'list':
        const accountToList = arg1 || process.env.NEAR_ACCOUNT;
        if (!accountToList) {
          console.error('Error: Account ID required');
          console.error('Set NEAR_ACCOUNT env var or pass as argument');
          process.exit(1);
        }
        console.log(`Listing subaccounts for ${accountToList}...`);
        const subaccounts = await listSubaccounts(accountToList);
        if (subaccounts.length === 0) {
          console.log('No subaccounts found');
        } else {
          console.log('Subaccounts:');
          subaccounts.forEach(sub => console.log(`  - ${sub}`));
        }
        break;

      case 'delete':
        if (!arg1) {
          console.error('Error: Subaccount ID required');
          console.error('Usage: near-subaccount delete <subaccount_id> [master_account]');
          process.exit(1);
        }
        if (!arg2) {
          console.error('Error: Master account required (for beneficiary)');
          process.exit(1);
        }
        console.log(`Deleting ${arg1}...`);
        await deleteSubaccount(arg1, arg2);
        console.log(`✅ Deleted: ${arg1}`);
        break;

      case 'distribute':
        if (!arg1) {
          console.error('Error: JSON file path required');
          console.error('Usage: near-subaccount distribute <file.json> [amount]');
          process.exit(1);
        }
        const amount = arg2 || '0.1';
        const masterAccount = process.env.NEAR_ACCOUNT;
        if (!masterAccount) {
          console.error('Error: Master account required (set NEAR_ACCOUNT)');
          process.exit(1);
        }
        await bulkDistribute(arg1, amount, masterAccount);
        break;

      default:
        console.log('NEAR Subaccount Manager');
        console.log('');
        console.log('Commands:');
        console.log('  create <name> [acc]   Create a subaccount');
        console.log('  list [account]         List subaccounts');
        console.log('  delete <id> [acc]      Delete a subaccount');
        console.log('  distribute <file> [amt] Bulk distribute NEAR');
    }
  } catch (error) {
    console.error(`Error: ${error.message}`);
    process.exit(1);
  }
}

main();
```

