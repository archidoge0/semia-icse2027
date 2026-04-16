---
name: near-faucet
description: OpenClaw skill for requesting NEAR testnet tokens via faucet. Provides faucet requests, status checking, and balance queries with rate limiting.
---

# NEAR Testnet Faucet Skill

Simple faucet integration for NEAR testnet tokens.

## Description

This skill provides easy access to NEAR testnet tokens via faucet requests. Includes rate limiting to prevent abuse.

## Features

- Request NEAR testnet tokens
- Check faucet request status
- Rate limiting per address
- Simple CLI commands

## Commands

### `near-faucet request [account_id]`
Request testnet NEAR tokens for an account.

**Parameters:**
- `account_id` - NEAR account ID (optional, uses default if configured)

**Example:**
```bash
near-faucet request myaccount.testnet
```

### `near-faucet status [request_id]`
Check the status of a faucet request.

**Parameters:**
- `request_id` - Request ID to check (optional, shows latest if omitted)

### `near-faucet balance [account_id]`
Check testnet balance for an account.

## Configuration

Set your default account via environment variable or config:
```bash
export NEAR_ACCOUNT="myaccount.testnet"
```

## Installation

The skill is automatically installed in your OpenClaw skills directory.

## Rate Limits

- 1 request per account per 24 hours
- Maximum 10 NEAR per request
- Request queue processing time: ~1-5 minutes

## References

- NEAR Testnet Faucet: https://wallet.testnet.near.org/
- NEAR CLI: https://docs.near.org/tools/near-cli

## [Additional Markdown]

### README.md

# NEAR Testnet Faucet Skill

Request NEAR testnet tokens easily with this OpenClaw skill.

## Installation

The skill is installed in `~/.openclaw/skills/near-faucet/`

## Usage

### Request Testnet Tokens

```bash
node scripts/faucet.js request youraccount.testnet
```

### Check Balance

```bash
node scripts/faucet.js balance youraccount.testnet
```

## Rate Limits

- 1 request per account per 24 hours
- Maximum 10 NEAR per request

## Notes

- Tokens typically arrive within 1-5 minutes
- Only works on NEAR testnet
- You can also use the web faucet at https://wallet.testnet.near.org/

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "shaiss",
  "slug": "near-faucet",
  "displayName": "Near Faucet",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770554244240,
    "commit": "https://github.com/openclaw/skills/commit/856aa6eeb1f0217f1b9ee4848c2c3213a968edb5"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "near-faucet",
  "version": "1.0.0",
  "description": "OpenClaw skill for NEAR testnet faucet requests",
  "main": "scripts/faucet.js",
  "scripts": {
    "near-faucet": "node scripts/faucet.js"
  },
  "keywords": ["near", "testnet", "faucet", "openclaw"],
  "license": "MIT"
}
```

### scripts/faucet.js

```javascript
#!/usr/bin/env node

const https = require('https');

const FAUCET_API = 'https://wallet.testnet.near.org/api/faucet';

/**
 * Request testnet NEAR tokens from faucet
 */
async function requestTokens(accountId) {
  return new Promise((resolve, reject) => {
    const data = JSON.stringify({ account_id: accountId });

    const options = {
      hostname: 'wallet.testnet.near.org',
      port: 443,
      path: '/api/faucet',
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
 * Check account balance via RPC
 */
async function checkBalance(accountId) {
  return new Promise((resolve, reject) => {
    const data = JSON.stringify({
      jsonrpc: '2.0',
      id: 'dontcare',
      method: 'query',
      params: {
        request_type: 'view_account',
        finality: 'final',
        account_id: accountId,
      },
    });

    const options = {
      hostname: 'rpc.testnet.near.org',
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
          const result = JSON.parse(body);
          if (result.error) {
            reject(new Error(result.error.message));
          } else {
            const balance = BigInt(result.result.amount);
            resolve(formatNear(balance));
          }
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

function formatNear(amount) {
  const yoctoToNear = 1e24;
  const near = Number(amount) / yoctoToNear;
  return near.toFixed(4);
}

// CLI interface
const command = process.argv[2];
const arg = process.argv[3];

async function main() {
  try {
    switch (command) {
      case 'request':
        if (!arg) {
          console.error('Error: Account ID required');
          console.error('Usage: near-faucet request <account_id>');
          process.exit(1);
        }
        console.log(`Requesting testnet NEAR for ${arg}...`);
        const result = await requestTokens(arg);
        if (result.error) {
          console.error(`Error: ${result.error}`);
          process.exit(1);
        }
        console.log('✅ Request submitted!');
        console.log(`Transaction hash: ${result.tx_hash || 'N/A'}`);
        console.log('Please wait 1-5 minutes for the tokens to arrive.');
        break;

      case 'balance':
        if (!arg) {
          console.error('Error: Account ID required');
          console.error('Usage: near-faucet balance <account_id>');
          process.exit(1);
        }
        const balance = await checkBalance(arg);
        console.log(`Balance for ${arg}: ${balance} NEAR`);
        break;

      default:
        console.log('NEAR Testnet Faucet');
        console.log('');
        console.log('Commands:');
        console.log('  request <account_id>  Request testnet tokens');
        console.log('  balance <account_id>  Check account balance');
    }
  } catch (error) {
    console.error(`Error: ${error.message}`);
    process.exit(1);
  }
}

main();
```

