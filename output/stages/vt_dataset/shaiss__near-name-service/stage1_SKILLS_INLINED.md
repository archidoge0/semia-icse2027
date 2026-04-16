---
name: near-name-service
description: Manage NEAR Name Service (.near domains) - check availability, register, resolve, and manage names.
---

# NEAR Name Service Skill

Manage .near domain names with ease.

## Description

This skill provides a CLI interface to interact with NEAR Name Service (.near domains). Check availability, register names, resolve names to accounts, and manage your owned .near domains.

## Features

- Check .near name availability
- Register a .near domain
- Resolve .near domain to account ID
- List owned .near domains
- Simple command-line interface

## Commands

### `near-name check <name>`
Check if a .near domain is available.

**Parameters:**
- `name` - The domain name (without .near suffix)

**Example:**
```bash
near-name check mydomain
```

### `near-name register <name> [account_id]`
Register a .near domain.

**Parameters:**
- `name` - The domain name (without .near suffix)
- `account_id` - Account to register to (optional, uses default)

**Example:**
```bash
near-name register mydomain myaccount.near
```

### `near-name resolve <name>`
Resolve a .near domain to its account ID.

**Parameters:**
- `name` - The domain name to resolve

**Example:**
```bash
near-name resolve mydomain.near
```

### `near-name list [account_id]`
List all .near domains owned by an account.

**Parameters:**
- `account_id` - Account to list domains for (optional, uses default)

## Configuration

Set your default account:
```bash
export NEAR_ACCOUNT="myaccount.near"
```

## Pricing

- Registration: ~5-10 NEAR (varies by name length)
- Annual renewal: ~0.1 NEAR
- Shorter names (<4 chars) cost more

## References

- NEAR Name Service: https://near.org/names/
- Naming Registry Contract: naming.near
- NEAR CLI: https://docs.near.org/tools/near-cli

## [Additional Markdown]

### README.md

# NEAR Name Service Skill

Manage .near domain names from the command line.

## Installation

The skill is installed in `~/.openclaw/skills/near-name-service/`

## Usage

### Check Availability

```bash
node scripts/nameservice.js check mydomain
```

### Register a Domain

```bash
export NEAR_ACCOUNT="myaccount.near"
node scripts/nameservice.js register mydomain
```

Or specify account directly:
```bash
node scripts/nameservice.js register mydomain myaccount.near
```

### Resolve a Domain

```bash
node scripts/nameservice.js resolve mydomain.near
```

## Requirements

- NEAR CLI installed and configured
- Account with sufficient balance for registration (~5-10 NEAR)

## Pricing

- Registration: ~5-10 NEAR (varies by name length)
- Annual renewal: ~0.1 NEAR

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "shaiss",
  "slug": "near-name-service",
  "displayName": "Near Name Service",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770554390743,
    "commit": "https://github.com/openclaw/skills/commit/3f2dfcf3abd2673bc00d4d0ecc1e480e40fd8d41"
  },
  "history": []
}
```

### package.json

```json
{"name":"near-name-service","version":"1.0.0","description":"OpenClaw skill for NEAR Name Service (.near domains)","keywords":["near","names","naming","openclaw"],"license":"MIT"}
```

### scripts/nameservice.js

```javascript
#!/usr/bin/env node

const https = require('https');
const { exec } = require('child_process');
const { promisify } = require('util');
const execAsync = promisify(exec);

const NAMING_CONTRACT = 'naming.near';
const TESTNET_RPC = 'https://rpc.testnet.near.org';
const MAINNET_RPC = 'https://rpc.mainnet.near.org';

let isTestnet = true;

/**
 * Query NEAR RPC
 */
async function queryRPC(method, params = {}) {
  return new Promise((resolve, reject) => {
    const data = JSON.stringify({
      jsonrpc: '2.0',
      id: 'dontcare',
      method,
      params,
    });

    const rpc = isTestnet ? TESTNET_RPC : MAINNET_RPC;
    const url = new URL(rpc);

    const options = {
      hostname: url.hostname,
      port: 443,
      path: '/',
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Content-Length': data.length,
      },
    };

    const req = https.request(options, (res) => {
      let body = '';
      res.on('data', (chunk) => body += chunk);
      res.on('end', () => {
        try {
          resolve(JSON.parse(body));
        } catch (e) {
          reject(new Error(`Failed to parse response: ${e.message}`));
        }
      });
    });

    req.on('error', reject);
    req.write(data);
    req.end();
  });
}

/**
 * Check if a name is available
 */
async function checkAvailability(name) {
  const fullName = `${name}.near`;
  const result = await queryRPC('query', {
    request_type: 'view_account',
    finality: 'final',
    account_id: fullName,
  });

  if (result.result) {
    return false; // Account exists
  }
  if (result.error?.message?.includes('does not exist')) {
    return true; // Available
  }
  throw new Error(result.error?.message || 'Unknown error');
}

/**
 * Resolve a name to account ID
 */
async function resolveName(name) {
  const fullName = name.endsWith('.near') ? name : `${name}.near`;
  const result = await queryRPC('query', {
    request_type: 'view_account',
    finality: 'final',
    account_id: fullName,
  });

  if (result.result) {
    return fullName;
  }
  throw new Error(`Name ${fullName} does not exist`);
}

/**
 * Register a name using NEAR CLI
 */
async function registerName(name, accountId) {
  const fullName = `${name}.near`;
  const cmd = isTestnet
    ? `near call ${NAMING_CONTRACT} register '{"account_id":"${fullName}"}' --accountId ${accountId} --networkId testnet`
    : `near call ${NAMING_CONTRACT} register '{"account_id":"${fullName}"}' --accountId ${accountId}`;

  try {
    await execAsync(cmd);
    return true;
  } catch (error) {
    throw new Error(`Registration failed: ${error.message}`);
  }
}

/**
 * Call contract view method
 */
async function viewCall(contractId, method, args = {}) {
  const result = await queryRPC('query', {
    request_type: 'call_function',
    finality: 'final',
    account_id: contractId,
    method_name: method,
    args_base64: Buffer.from(JSON.stringify(args)).toString('base64'),
  });

  if (result.result && result.result.result) {
    return JSON.parse(Buffer.from(result.result.result, 'base64').toString());
  }
  throw new Error('View call failed');
}

// CLI interface
const command = process.argv[2];
const name = process.argv[3];
const accountId = process.argv[4] || process.env.NEAR_ACCOUNT;

async function main() {
  try {
    switch (command) {
      case 'check':
        if (!name) {
          console.error('Error: Name required');
          console.error('Usage: near-name check <name>');
          process.exit(1);
        }
        const available = await checkAvailability(name);
        if (available) {
          console.log(`✅ ${name}.near is available!`);
        } else {
          console.log(`❌ ${name}.near is already taken.`);
        }
        break;

      case 'resolve':
        if (!name) {
          console.error('Error: Name required');
          console.error('Usage: near-name resolve <name>');
          process.exit(1);
        }
        const resolved = await resolveName(name);
        console.log(`Resolved: ${resolved}`);
        break;

      case 'register':
        if (!name) {
          console.error('Error: Name required');
          console.error('Usage: near-name register <name> [account_id]');
          process.exit(1);
        }
        if (!accountId) {
          console.error('Error: Account ID required (set NEAR_ACCOUNT env var or pass as argument)');
          process.exit(1);
        }
        console.log(`Registering ${name}.near for ${accountId}...`);
        await registerName(name, accountId);
        console.log('✅ Registration successful!');
        break;

      default:
        console.log('NEAR Name Service');
        console.log('');
        console.log('Commands:');
        console.log('  check <name>          Check if a name is available');
        console.log('  resolve <name>        Resolve a name to account');
        console.log('  register <name> [acc] Register a name');
    }
  } catch (error) {
    console.error(`Error: ${error.message}`);
    process.exit(1);
  }
}

main();
```

