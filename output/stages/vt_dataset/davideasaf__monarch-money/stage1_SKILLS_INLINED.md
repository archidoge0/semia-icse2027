---
name: monarch-money
description: TypeScript library and CLI for Monarch Money budget management. Search transactions by date/merchant/amount, update categories, list accounts and budgets, manage authentication. Use when user asks about Monarch Money transactions, wants to categorize spending, needs to find specific transactions, or wants to automate budget tasks.
metadata:
  clawdbot:
    requires:
      env: ["MONARCH_EMAIL", "MONARCH_PASSWORD", "MONARCH_MFA_SECRET"]
    install:
      - id: node
        kind: node
        package: "."
        bins: ["monarch-money"]
        label: "Install Monarch Money CLI"
---

# Monarch Money

CLI and TypeScript library for Monarch Money budget automation.

## Prerequisites

### Environment Variables (Required)

| Variable | Required | Description |
|----------|----------|-------------|
| `MONARCH_EMAIL` | **Yes** | Monarch Money account email |
| `MONARCH_PASSWORD` | **Yes** | Monarch Money account password |
| `MONARCH_MFA_SECRET` | **Yes** | TOTP secret for MFA (see below) |

### Getting Your MFA Secret

Monarch Money requires MFA. Generate the TOTP secret:

1. Login to https://app.monarchmoney.com
2. Go to Settings > Security > Two-Factor Authentication
3. If MFA is already enabled: disable and re-enable to get a new secret
4. When shown the QR code: click "Can't scan? View setup key"
5. Copy the secret key (base32 string like `JBSWY3DPEHPK3PXP`)
6. Complete MFA setup in Monarch Money with an authenticator app
7. Set the secret: `export MONARCH_MFA_SECRET="YOUR_SECRET"`

## Quick Start

```bash
# Check setup
monarch-money doctor

# Login (uses env vars by default)
monarch-money auth login

# List transactions
monarch-money tx list --limit 10

# List categories
monarch-money cat list
```

## CLI Commands

### Authentication

```bash
# Login with environment variables
monarch-money auth login

# Login with explicit credentials
monarch-money auth login -e email@example.com -p password --mfa-secret SECRET

# Check auth status
monarch-money auth status

# Logout
monarch-money auth logout
```

### Transactions

```bash
# List recent transactions
monarch-money tx list --limit 20

# Search by date
monarch-money tx list --start-date 2026-01-01 --end-date 2026-01-31

# Search by merchant
monarch-money tx list --merchant "Walmart"

# Get transaction by ID
monarch-money tx get <transaction_id>

# Update category
monarch-money tx update <id> --category <category_id>

# Update merchant name
monarch-money tx update <id> --merchant "New Name"

# Add notes
monarch-money tx update <id> --notes "My notes here"
```

### Categories

```bash
# List all categories
monarch-money cat list

# List with IDs (for updates)
monarch-money cat list --show-ids
```

### Accounts

```bash
# List accounts
monarch-money acc list

# Show account details
monarch-money acc get <account_id>
```

### Doctor (Diagnostics)

```bash
# Run diagnostic checks
monarch-money doctor
```

Checks:
- Environment variables set
- API connectivity
- Session validity
- Node.js version

## Library Usage

Import and use the TypeScript library directly:

```typescript
import { MonarchClient } from 'monarch-money';

const client = new MonarchClient({ baseURL: 'https://api.monarch.com' });

// Login
await client.login({
  email: process.env.MONARCH_EMAIL,
  password: process.env.MONARCH_PASSWORD,
  mfaSecretKey: process.env.MONARCH_MFA_SECRET
});

// Get transactions
const transactions = await client.transactions.getTransactions({ limit: 10 });

// Get categories
const categories = await client.categories.getCategories();

// Get accounts
const accounts = await client.accounts.getAll();
```

## Common Workflows

### Find and Update a Transaction

```bash
# 1. Find the transaction
monarch-money tx list --date 2026-01-15 --merchant "Target"

# 2. Get category ID
monarch-money cat list --show-ids

# 3. Update the transaction
monarch-money tx update <transaction_id> --category <category_id>
```

### Search Transactions by Date Range

```bash
monarch-money tx list --start-date 2026-01-01 --end-date 2026-01-31 --limit 100
```

### Check Budget Status

```bash
monarch-money acc list
```

## Error Handling

| Error | Solution |
|-------|----------|
| "Not logged in" | Run `monarch-money auth login` |
| "MFA code required" | Set `MONARCH_MFA_SECRET` environment variable |
| "Invalid credentials" | Verify email/password work at app.monarchmoney.com |
| "Session expired" | Run `monarch-money auth login` again |

## Session Management

Sessions are cached locally at `~/.mm/session.json`. After initial login, subsequent commands reuse the saved session for faster execution.

To clear the session: `monarch-money auth logout`

## References

- [API.md](references/API.md) - GraphQL API details and advanced usage
- [TROUBLESHOOTING.md](references/TROUBLESHOOTING.md) - Common issues and solutions

## [Additional Markdown]

### references/API.md

# Monarch Money API Reference

## Table of Contents

- [Authentication](#authentication)
- [Transactions API](#transactions-api)
- [Categories API](#categories-api)
- [Accounts API](#accounts-api)
- [GraphQL Direct Access](#graphql-direct-access)

## Authentication

The MonarchClient handles authentication automatically:

```typescript
import { MonarchClient } from 'monarch-money';

const client = new MonarchClient({
  baseURL: 'https://api.monarch.com',
  enablePersistentCache: false
});

await client.login({
  email: process.env.MONARCH_EMAIL,
  password: process.env.MONARCH_PASSWORD,
  mfaSecretKey: process.env.MONARCH_MFA_SECRET,
  useSavedSession: true,
  saveSession: true
});
```

### Session Management

Sessions are encrypted and stored at `~/.mm/session.json`. The `useSavedSession` option loads existing sessions, and `saveSession` persists new ones.

```typescript
// Load saved session
const loaded = client.loadSession();

// Delete session
client.deleteSession();

// Close client
await client.close();
```

## Transactions API

### Get Transactions

```typescript
const result = await client.transactions.getTransactions({
  limit: 50,
  startDate: '2026-01-01',
  endDate: '2026-01-31',
  verbosity: 'light'  // 'ultra-light' | 'light' | 'standard'
});

// result.transactions contains array of Transaction objects
```

### Transaction Object

```typescript
interface Transaction {
  id: string;
  amount: number;
  date: string;
  merchant: {
    id: string;
    name: string;
  };
  category: {
    id: string;
    name: string;
  };
  account: {
    id: string;
    displayName: string;
  };
  notes?: string;
  reviewStatus: 'needs_review' | 'reviewed';
  isPending: boolean;
}
```

### Update Transaction

```typescript
await client.transactions.updateTransaction(transactionId, {
  categoryId: 'new_category_id',
  notes: 'Updated notes',
  merchantName: 'New Merchant Name'
});
```

### Split Transaction

```typescript
const splits = [
  { amount: -20.00, categoryId: 'cat1', merchantName: 'Store', notes: 'Item 1' },
  { amount: -15.00, categoryId: 'cat2', merchantName: 'Store', notes: 'Item 2' }
];

await client.transactions.splitTransaction(transactionId, splits);
```

## Categories API

### Get All Categories

```typescript
const categories = await client.categories.getCategories();

// categories is array of Category objects
```

### Category Object

```typescript
interface Category {
  id: string;
  name: string;
  group: {
    id: string;
    name: string;
    type: 'income' | 'expense' | 'transfer';
  };
  icon?: string;
}
```

### Common Category IDs

Categories vary by user account. Use the CLI to get your specific IDs:

```bash
monarch-money cat list --show-ids
```

## Accounts API

### Get All Accounts

```typescript
const accounts = await client.accounts.getAll({
  includeHidden: false,
  verbosity: 'light'
});
```

### Account Object

```typescript
interface Account {
  id: string;
  displayName: string;
  currentBalance: number;
  type: string;
  subtype: string;
  institution: {
    id: string;
    name: string;
  };
  isHidden: boolean;
}
```

## GraphQL Direct Access

For advanced use cases, access the GraphQL client directly:

```typescript
// Query
const result = await client['graphql'].query(queryString, variables);

// Mutation
const result = await client['graphql'].mutation(mutationString, variables);
```

### Example: Custom Query

```typescript
const query = `
  query GetTransactionDetails($id: UUID!) {
    getTransaction(id: $id) {
      id
      amount
      date
      merchant { name }
      category { name }
      notes
    }
  }
`;

const result = await client['graphql'].query(query, { id: transactionId });
```

### Working Mutations

**Update Transaction:**
```graphql
mutation UpdateTransaction($input: UpdateTransactionInput!) {
  updateTransaction(input: $input) {
    transaction { id }
    errors { message }
  }
}
```

**Split Transaction:**
```graphql
mutation SplitTransaction($input: UpdateTransactionSplitInput!) {
  updateTransactionSplit(input: $input) {
    transaction { id }
    errors { message }
  }
}
```

## Verbosity Levels

Control response detail with verbosity:

| Level | Use Case | Data Included |
|-------|----------|---------------|
| `ultra-light` | Quick overviews | IDs, amounts, names only |
| `light` | Standard display | Core fields + dates + categories |
| `standard` | Full analysis | All fields including metadata |

```typescript
const accounts = await client.accounts.getAll({ verbosity: 'ultra-light' });
// Returns minimal data for fast processing
```

## Rate Limiting

The client includes built-in rate limiting. Default settings:

- 10 requests per second
- 20 burst size

Configure in client options:

```typescript
const client = new MonarchClient({
  baseURL: 'https://api.monarch.com',
  rateLimit: {
    requestsPerSecond: 5,
    burstSize: 10
  }
});
```

## Caching

Two levels of caching available:

**Memory Cache:** In-session caching (default enabled)
**Persistent Cache:** Cross-session caching (optional)

```typescript
const client = new MonarchClient({
  baseURL: 'https://api.monarch.com',
  cache: {
    enabled: true,
    ttl: 300000  // 5 minutes
  },
  enablePersistentCache: true
});
```

### references/TROUBLESHOOTING.md

# Troubleshooting Guide

## Table of Contents

- [Authentication Issues](#authentication-issues)
- [MFA Problems](#mfa-problems)
- [API Errors](#api-errors)
- [Session Issues](#session-issues)
- [CLI Problems](#cli-problems)

## Authentication Issues

### "Not logged in" Error

**Cause:** No valid session exists.

**Solution:**
```bash
monarch-money auth login
```

### "Invalid credentials" Error

**Cause:** Email or password is incorrect.

**Solutions:**
1. Verify credentials work at https://app.monarchmoney.com
2. Check for typos in environment variables
3. Ensure password doesn't contain shell special characters (use quotes)

```bash
export MONARCH_PASSWORD='pa$$word!with@special#chars'
```

### "Authentication failed" After Working Previously

**Cause:** Session expired or Monarch Money invalidated it.

**Solution:**
```bash
monarch-money auth logout
monarch-money auth login
```

## MFA Problems

### "MFA code required" Error

**Cause:** `MONARCH_MFA_SECRET` not set or invalid.

**Solutions:**

1. **Get your MFA secret:**
   - Login to https://app.monarchmoney.com
   - Settings > Security > Two-Factor Authentication
   - Disable and re-enable MFA
   - Click "Can't scan? View setup key"
   - Copy the base32 string (like `JBSWY3DPEHPK3PXP`)

2. **Set the variable:**
   ```bash
   export MONARCH_MFA_SECRET="YOUR_SECRET_HERE"
   ```

### "MFA code expired" or "Invalid MFA code"

**Cause:** System clock is out of sync. TOTP codes are time-sensitive (30-second windows).

**Solutions:**

1. **Sync system clock:**
   ```bash
   # macOS/Linux
   sudo ntpdate -s time.apple.com

   # Check current time
   date
   ```

2. **Verify the secret is correct:**
   - The secret should be a base32 string (letters A-Z and numbers 2-7)
   - It should NOT be the 6-digit code from your authenticator app
   - Example valid secret: `JBSWY3DPEHPK3PXP`

### MFA Secret vs MFA Code

| Item | Format | Example | Use |
|------|--------|---------|-----|
| MFA Secret | Base32 string | `JBSWY3DPEHPK3PXP` | Set as `MONARCH_MFA_SECRET` |
| MFA Code | 6 digits | `123456` | Entered manually in apps |

The CLI needs the **secret** to generate codes automatically. If you only have the 6-digit code, you need to regenerate MFA in Monarch Money settings.

## API Errors

### 400 Bad Request

**Cause:** Invalid query or mutation.

**Solutions:**
1. Check transaction/category IDs are valid UUIDs
2. Verify required fields are provided
3. Check amount formats (negative for expenses)

### 401 Unauthorized

**Cause:** Session token invalid or expired.

**Solution:**
```bash
monarch-money auth logout
monarch-money auth login
```

### 429 Too Many Requests

**Cause:** Rate limit exceeded.

**Solution:** Wait and retry. The client has built-in rate limiting, but rapid scripted calls may still hit limits.

### 500 Internal Server Error

**Cause:** Monarch Money API issue.

**Solutions:**
1. Wait and retry
2. Check https://status.monarchmoney.com for outages
3. Try with a smaller request (fewer transactions)

### 525 SSL Handshake Failed

**Cause:** Cloudflare protection or network issue.

**Solutions:**
1. Wait 1-2 minutes and retry
2. Check your network connection
3. Try from a different network

## Session Issues

### Session File Location

Sessions are stored at: `~/.mm/session.json`

### Corrupt Session File

**Symptoms:** Unexpected errors, partial logins

**Solution:**
```bash
# Remove session file
rm ~/.mm/session.json

# Re-authenticate
monarch-money auth login
```

### Permission Errors

**Cause:** Session directory has wrong permissions.

**Solution:**
```bash
chmod 700 ~/.mm
chmod 600 ~/.mm/session.json
```

## CLI Problems

### "command not found: monarch-money"

**Cause:** CLI not installed or not in PATH.

**Solutions:**

1. **Install globally:**
   ```bash
   npm install -g monarch-money
   ```

2. **Or use npx:**
   ```bash
   npx monarch-money doctor
   ```

3. **Check npm bin directory is in PATH:**
   ```bash
   npm bin -g
   # Add this path to your shell profile
   ```

### Node.js Version Error

**Cause:** Node.js < 18

**Solution:**
```bash
# Check version
node --version

# Install Node 18+ using nvm
nvm install 18
nvm use 18
```

### JSON Output Not Parsing

**Cause:** Error messages mixing with JSON output.

**Solution:** Errors go to stderr, JSON to stdout. Capture separately:

```bash
monarch-money tx list --limit 5 2>/dev/null | jq .
```

## Diagnostic Commands

### Full System Check

```bash
monarch-money doctor
```

### Check Environment Variables

```bash
echo "Email: ${MONARCH_EMAIL:-(not set)}"
echo "Password: ${MONARCH_PASSWORD:+set}"
echo "MFA: ${MONARCH_MFA_SECRET:+set}"
```

### Test API Connectivity

```bash
curl -s -o /dev/null -w "%{http_code}" https://api.monarch.com/graphql
# Should return 401 (requires auth) not 5xx (server error)
```

### Verbose Logging

Set debug environment variable for more output:

```bash
DEBUG=monarch* monarch-money tx list --limit 1
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "davideasaf",
  "slug": "monarch-money",
  "displayName": "Monarch Money",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769381505198,
    "commit": "https://github.com/clawdbot/skills/commit/522f08a33e48c61a6a843833454d52dabbd23aa6"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769380269796,
      "commit": "https://github.com/clawdbot/skills/commit/95229e91334196c958e2d6398767e1f911cee842"
    }
  ]
}
```

### cli/client.ts

```typescript
import { MonarchClient } from '../lib';
import { existsSync, readFileSync, writeFileSync, mkdirSync } from 'fs';
import { homedir } from 'os';
import { join } from 'path';

// Use the same session directory as monarchmoney library
const SESSION_DIR = join(homedir(), '.mm');
const CLI_CONFIG_FILE = join(SESSION_DIR, 'cli-config.json');

// The correct API base URL (not the default api.monarchmoney.com)
const MONARCH_API_URL = 'https://api.monarch.com';

export interface CliConfig {
  email?: string;
}

function ensureSessionDir(): void {
  if (!existsSync(SESSION_DIR)) {
    mkdirSync(SESSION_DIR, { recursive: true, mode: 0o700 });
  }
}

export function saveCliConfig(config: CliConfig): void {
  ensureSessionDir();
  writeFileSync(CLI_CONFIG_FILE, JSON.stringify(config, null, 2), { mode: 0o600 });
}

export function loadCliConfig(): CliConfig | null {
  if (!existsSync(CLI_CONFIG_FILE)) {
    return null;
  }
  try {
    return JSON.parse(readFileSync(CLI_CONFIG_FILE, 'utf-8'));
  } catch {
    return null;
  }
}

export function clearCliConfig(): void {
  if (existsSync(CLI_CONFIG_FILE)) {
    writeFileSync(CLI_CONFIG_FILE, '{}');
  }
}

export async function getClient(): Promise<MonarchClient> {
  const client = new MonarchClient({ baseURL: MONARCH_API_URL, enablePersistentCache: false });

  // Load saved session from ~/.mm/session.json
  const loaded = client.loadSession();
  if (!loaded) {
    throw new Error('Not logged in. Run: monarch auth login');
  }
  
  return client;
}

export async function loginWithCredentials(email: string, password: string, mfaSecret?: string): Promise<MonarchClient> {
  const client = new MonarchClient({ baseURL: MONARCH_API_URL, enablePersistentCache: false });

  await client.login({ email, password, mfaSecretKey: mfaSecret, useSavedSession: true, saveSession: true });
  
  // Save the email for status display
  saveCliConfig({ email });

  return client;
}
```

### cli/commands/accounts.ts

```typescript
import { Command } from 'commander';
import ora from 'ora';
import chalk from 'chalk';
import { getClient } from '../client';
import { printTable, printJSON, printError, formatCurrency, truncate } from '../utils/output';

export const accountsCommand = new Command('accounts')
  .alias('acc')
  .description('Account management');

accountsCommand
  .command('list')
  .description('List all accounts')
  .option('--type <type>', 'Filter by account type')
  .option('--hidden', 'Include hidden accounts')
  .option('--json', 'Output as JSON')
  .action(async (options) => {
    const spinner = ora('Fetching accounts...').start();
    
    try {
      const client = await getClient();
      let accounts = await client.accounts.getAll({ includeHidden: options.hidden });
      
      spinner.stop();

      // Filter by type if specified
      if (options.type) {
        const typeLower = options.type.toLowerCase();
        accounts = accounts.filter((a: any) => 
          a.type?.display?.toLowerCase().includes(typeLower) ||
          a.subtype?.display?.toLowerCase().includes(typeLower)
        );
      }

      if (options.json) {
        printJSON(accounts);
        return;
      }

      if (accounts.length === 0) {
        console.log(chalk.yellow('No accounts found'));
        return;
      }

      console.log(chalk.bold(`\n${accounts.length} account(s):\n`));

      // Calculate total balance
      const totalBalance = accounts.reduce((sum: number, a: any) => 
        sum + (a.currentBalance || 0), 0
      );

      printTable(
        ['ID', 'Name', 'Type', 'Balance', 'Institution'],
        accounts.map((a: any) => [
          a.id,
          truncate(a.displayName || 'Unknown', 30),
          a.type?.display || a.subtype?.display || '-',
          formatCurrency(a.currentBalance || 0),
          truncate(a.institution?.name || '-', 20),
        ])
      );

      console.log(chalk.bold(`\nTotal Balance: ${formatCurrency(totalBalance)}`));
    } catch (error) {
      spinner.fail('Failed to fetch accounts');
      printError(error instanceof Error ? error.message : String(error));
      process.exit(1);
    }
  });

accountsCommand
  .command('get <id>')
  .description('Get account details')
  .option('--json', 'Output as JSON')
  .action(async (id, options) => {
    const spinner = ora('Fetching account...').start();
    
    try {
      const client = await getClient();
      const account = await client.accounts.getById(id);
      
      spinner.stop();

      if (!account) {
        printError(`Account ${id} not found`);
        process.exit(1);
      }

      if (options.json) {
        printJSON(account);
        return;
      }

      console.log(chalk.bold('\nAccount Details:\n'));
      console.log(`  ${chalk.cyan('ID:')}           ${account.id}`);
      console.log(`  ${chalk.cyan('Name:')}         ${account.displayName}`);
      console.log(`  ${chalk.cyan('Type:')}         ${(account as any).type?.display || '-'}`);
      console.log(`  ${chalk.cyan('Subtype:')}      ${(account as any).subtype?.display || '-'}`);
      console.log(`  ${chalk.cyan('Balance:')}      ${formatCurrency(account.currentBalance || 0)}`);
      console.log(`  ${chalk.cyan('Institution:')} ${(account as any).institution?.name || '-'}`);
      if ((account as any).lastSyncedAt) {
        console.log(`  ${chalk.cyan('Last Synced:')} ${new Date((account as any).lastSyncedAt).toLocaleString()}`);
      }
    } catch (error) {
      spinner.fail('Fetch failed');
      printError(error instanceof Error ? error.message : String(error));
      process.exit(1);
    }
  });
```

### cli/commands/auth.ts

```typescript
import { Command } from 'commander';
import ora from 'ora';
import chalk from 'chalk';
import { MonarchClient } from '../../lib';
import { saveCliConfig, clearCliConfig, loadCliConfig } from '../client';
import { printSuccess, printError, printInfo } from '../utils/output';

const MONARCH_API_URL = 'https://api.monarch.com';

export const authCommand = new Command('auth')
  .description('Authentication commands');

authCommand
  .command('login')
  .description('Login to Monarch Money')
  .option('-e, --email <email>', 'Email address')
  .option('-p, --password <password>', 'Password')
  .option('--mfa-secret <secret>', 'MFA secret (optional)')
  .action(async (options) => {
    const spinner = ora('Logging in...').start();
    
    try {
      const email = options.email || process.env.MONARCH_EMAIL;
      const password = options.password || process.env.MONARCH_PASSWORD;
      const mfaSecret = options.mfaSecret || process.env.MONARCH_MFA_SECRET;
      
      if (!email || !password) {
        spinner.fail('Email and password required');
        console.log('\nUsage:');
        console.log('  monarch auth login -e <email> -p <password>');
        console.log('\nOr set environment variables:');
        console.log('  MONARCH_EMAIL=your@email.com');
        console.log('  MONARCH_PASSWORD=yourpassword');
        process.exit(1);
      }

      const client = new MonarchClient({ baseURL: MONARCH_API_URL, enablePersistentCache: false });

      await client.login({ email, password, mfaSecretKey: mfaSecret, useSavedSession: true, saveSession: true });
      
      // Save email for status display
      saveCliConfig({ email });

      spinner.succeed(`Logged in as ${chalk.cyan(email)}`);
    } catch (error) {
      spinner.fail('Login failed');
      printError(error instanceof Error ? error.message : String(error));
      process.exit(1);
    }
  });

authCommand
  .command('logout')
  .description('Logout and clear session')
  .action(() => {
    const client = new MonarchClient({ baseURL: MONARCH_API_URL, enablePersistentCache: false });
    client.deleteSession();
    clearCliConfig();
    printSuccess('Logged out successfully');
  });

authCommand
  .command('status')
  .description('Check authentication status')
  .action(async () => {
    const spinner = ora('Checking session...').start();
    
    try {
      const client = new MonarchClient({ baseURL: MONARCH_API_URL, enablePersistentCache: false });
      const loaded = client.loadSession();
      
      if (!loaded) {
        spinner.fail('Not logged in');
        printInfo('Run: monarch auth login');
        return;
      }
      
      // Try a simple API call to verify session
      await client.accounts.getAll();
      
      const config = loadCliConfig();
      const email = config?.email || 'unknown';
      
      spinner.succeed(`Logged in as ${chalk.cyan(email)}`);
    } catch {
      spinner.fail('Session expired or invalid');
      printInfo('Run: monarch auth login');
    }
  });
```

### cli/commands/categories.ts

```typescript
import { Command } from 'commander';
import ora from 'ora';
import chalk from 'chalk';
import { getClient } from '../client';
import { printTable, printJSON, printError } from '../utils/output';

export const categoriesCommand = new Command('categories')
  .alias('cat')
  .description('Category management');

categoriesCommand
  .command('list')
  .description('List all categories')
  .option('-g, --group <name>', 'Filter by group name')
  .option('--json', 'Output as JSON')
  .action(async (options) => {
    const spinner = ora('Fetching categories...').start();
    
    try {
      const client = await getClient();
      let categories = await client.categories.getCategories();
      
      spinner.stop();

      // Filter by group if specified
      if (options.group) {
        const groupLower = options.group.toLowerCase();
        categories = categories.filter((c: any) => 
          c.group?.name?.toLowerCase().includes(groupLower)
        );
      }

      if (options.json) {
        printJSON(categories);
        return;
      }

      if (categories.length === 0) {
        console.log(chalk.yellow('No categories found'));
        return;
      }

      console.log(chalk.bold(`\n${categories.length} categories:\n`));

      // Group categories by their group
      const grouped: Record<string, any[]> = {};
      categories.forEach((cat: any) => {
        const groupName = cat.group?.name || 'Ungrouped';
        if (!grouped[groupName]) grouped[groupName] = [];
        grouped[groupName].push(cat);
      });

      for (const [groupName, cats] of Object.entries(grouped)) {
        console.log(chalk.cyan.bold(`\n${groupName}:`));
        printTable(
          ['ID', 'Name', 'Icon'],
          cats.map((c: any) => [
            c.id,
            c.name,
            c.icon || '-',
          ])
        );
      }
    } catch (error) {
      spinner.fail('Failed to fetch categories');
      printError(error instanceof Error ? error.message : String(error));
      process.exit(1);
    }
  });

categoriesCommand
  .command('search <query>')
  .description('Search categories by name')
  .option('--json', 'Output as JSON')
  .action(async (query, options) => {
    const spinner = ora('Searching categories...').start();
    
    try {
      const client = await getClient();
      const allCategories = await client.categories.getCategories();
      
      spinner.stop();

      const queryLower = query.toLowerCase();
      const categories = allCategories.filter((c: any) =>
        c.name?.toLowerCase().includes(queryLower) ||
        c.group?.name?.toLowerCase().includes(queryLower)
      );

      if (options.json) {
        printJSON(categories);
        return;
      }

      if (categories.length === 0) {
        console.log(chalk.yellow(`No categories matching "${query}"`));
        return;
      }

      console.log(chalk.bold(`\nFound ${categories.length} category(ies):\n`));

      printTable(
        ['ID', 'Name', 'Group'],
        categories.map((c: any) => [
          c.id,
          c.name,
          c.group?.name || '-',
        ])
      );
    } catch (error) {
      spinner.fail('Search failed');
      printError(error instanceof Error ? error.message : String(error));
      process.exit(1);
    }
  });
```

### cli/commands/doctor.ts

```typescript
import { Command } from 'commander';
import ora from 'ora';
import chalk from 'chalk';
import { existsSync, readFileSync } from 'fs';
import { homedir } from 'os';
import { join } from 'path';
import https from 'https';
import { MonarchClient } from '../../lib';
import { printSuccess, printWarning, printError, printInfo } from '../utils/output';

const BASE_URL = 'https://api.monarch.com';
const SESSION_FILE = join(homedir(), '.mm', 'session.json');

export const doctorCommand = new Command('doctor')
  .description('Check CLI setup, environment, and API connectivity')
  .action(async () => {
    const issues: string[] = [];
    const warnings: string[] = [];

    // Node version
    const nodeMajor = parseInt(process.versions.node.split('.')[0] || '0', 10);
    if (nodeMajor < 18) {
      issues.push(`Node.js ${process.versions.node} detected (requires >= 18)`);
    }

    // Env vars
    const email = process.env.MONARCH_EMAIL;
    const password = process.env.MONARCH_PASSWORD;
    const mfaSecret = process.env.MONARCH_MFA_SECRET;

    if (!email) warnings.push('MONARCH_EMAIL not set (needed for login)');
    if (!password) warnings.push('MONARCH_PASSWORD not set (needed for login)');
    if (!mfaSecret) warnings.push('MONARCH_MFA_SECRET not set (only required if MFA enabled)');

    // Session file check
    if (!existsSync(SESSION_FILE)) {
      warnings.push('No session found (~/.mm/session.json). Run: monarch auth login');
    } else {
      try {
        const session = JSON.parse(readFileSync(SESSION_FILE, 'utf-8'));
        if (session?.email) {
          printInfo(`Session file found for ${session.email}`);
        } else {
          printInfo('Session file found');
        }
      } catch {
        warnings.push('Session file exists but could not be parsed');
      }
    }

    // API connectivity
    const apiSpinner = ora('Checking API connectivity...').start();
    try {
      const url = new URL(`${BASE_URL}/graphql`);
      const body = JSON.stringify({ query: '{ __typename }' });
      const status = await new Promise<number>((resolve, reject) => {
        const req = https.request(
          {
            hostname: url.hostname,
            path: url.pathname,
            method: 'POST',
            headers: {
              'Content-Type': 'application/json',
              'Content-Length': Buffer.byteLength(body),
            },
            agent: new https.Agent({ keepAlive: false }),
          },
          (res) => {
            res.resume();
            res.on('end', () => resolve(res.statusCode || 0));
          }
        );
        req.on('error', reject);
        req.write(body);
        req.end();
      });

      apiSpinner.stop();
      if (status === 525) {
        issues.push('API endpoint returned 525 (Cloudflare)');
      } else if (status >= 500) {
        issues.push(`API endpoint returned ${status}`);
      } else {
        printInfo(`API reachable (${status})`);
      }
    } catch (err) {
      apiSpinner.fail('API connectivity check failed');
      issues.push(err instanceof Error ? err.message : String(err));
    }

    // Session validation (if present)
    const sessionSpinner = ora('Validating saved session...').start();
    try {
      const client = new MonarchClient({ baseURL: BASE_URL, enablePersistentCache: false });
      const loaded = client.loadSession();
      if (!loaded) {
        sessionSpinner.fail('No valid session loaded');
      } else {
        await client.accounts.getAll();
        sessionSpinner.succeed('Session is valid');
      }
      await client.close();
    } catch {
      sessionSpinner.fail('Session invalid or expired');
    }

    // Summary
    if (issues.length === 0 && warnings.length === 0) {
      printSuccess('Doctor check passed');
      return;
    }

    if (warnings.length > 0) {
      console.log(chalk.yellow('\nWarnings:'));
      warnings.forEach(w => console.log(`  - ${w}`));
    }

    if (issues.length > 0) {
      console.log(chalk.red('\nIssues:'));
      issues.forEach(i => console.log(`  - ${i}`));
      process.exitCode = 1;
    }
  });
```

### cli/commands/receipts.ts

```typescript
import { Command } from 'commander';
import ora from 'ora';
import chalk from 'chalk';
import { readFileSync, existsSync } from 'fs';
import { getClient } from '../client';
import { 
  printTable, 
  printJSON, 
  printSuccess, 
  printError, 
  printWarning,
  formatCurrency 
} from '../utils/output';

interface SplitItem {
  description: string;
  amount: number;
  category: string;  // Category name or ID
  notes?: string;
}

export const receiptsCommand = new Command('receipts')
  .description('Receipt splitting and management');

receiptsCommand
  .command('split <transactionId>')
  .description('Split a transaction by receipt items')
  .option('-f, --file <path>', 'JSON file with split items')
  .option('-i, --items <json>', 'Inline JSON array of split items')
  .option('--dry-run', 'Preview without making changes')
  .option('--json', 'Output as JSON')
  .action(async (transactionId, options) => {
    try {
      // Parse split items
      let items: SplitItem[];
      
      if (options.file) {
        if (!existsSync(options.file)) {
          printError(`File not found: ${options.file}`);
          process.exit(1);
        }
        items = JSON.parse(readFileSync(options.file, 'utf-8'));
      } else if (options.items) {
        items = JSON.parse(options.items);
      } else {
        printError('Provide --file or --items with split data');
        console.log('\nExample JSON format:');
        console.log(JSON.stringify([
          { description: 'Groceries', amount: 25.99, category: 'Groceries' },
          { description: 'Cleaning supplies', amount: 12.50, category: 'Home' },
        ], null, 2));
        process.exit(1);
      }

      if (!Array.isArray(items) || items.length === 0) {
        printError('Items must be a non-empty array');
        process.exit(1);
      }

      const totalSplit = items.reduce((sum, item) => sum + item.amount, 0);

      console.log(chalk.bold('\nSplit Preview:\n'));
      printTable(
        ['Item', 'Amount', 'Category', 'Notes'],
        items.map(item => [
          item.description,
          formatCurrency(-item.amount),
          item.category,
          item.notes || '-',
        ])
      );
      console.log(chalk.bold(`\nTotal: ${formatCurrency(-totalSplit)}`));

      if (options.dryRun) {
        printWarning('Dry run - no changes made');
        return;
      }

      const spinner = ora('Applying split...').start();

      const client = await getClient();

      // First, get the original transaction
      const originalTx = await client.transactions.getTransactionDetails(transactionId);

      if (!originalTx) {
        spinner.fail('Transaction not found');
        process.exit(1);
      }

      // Verify amounts match (with small tolerance for rounding)
      const originalAmount = Math.abs(originalTx.amount);
      if (Math.abs(totalSplit - originalAmount) > 0.02) {
        spinner.warn(
          `Split total (${formatCurrency(-totalSplit)}) differs from original (${formatCurrency(originalTx.amount)})`
        );
      }

      // Get categories to resolve names to IDs
      const categories = await client.categories.getCategories();
      
      const categoryMap = new Map<string, string>();
      categories.forEach((c: any) => {
        categoryMap.set(c.name.toLowerCase(), c.id);
        categoryMap.set(c.id, c.id);
      });

      // Build splits array for the API
      const splits = items.map(item => {
        const categoryId = categoryMap.get(item.category.toLowerCase()) || 
                          categoryMap.get(item.category);
        
        if (!categoryId) {
          throw new Error(`Category "${item.category}" not found`);
        }

        return {
          merchantName: item.description,
          amount: item.amount,
          categoryId,
          notes: item.notes,
          hideFromReports: false,
        };
      });

      // Use the transaction splits API
      await client.transactions.updateTransactionSplits(transactionId, splits);

      spinner.stop();

      if (options.json) {
        printJSON({ success: true, transactionId, splits: items });
        return;
      }

      printSuccess(`Split transaction ${transactionId} into ${items.length} parts`);
    } catch (error) {
      printError(error instanceof Error ? error.message : String(error));
      process.exit(1);
    }
  });

receiptsCommand
  .command('template')
  .description('Print a template for split items')
  .action(() => {
    const template = [
      {
        description: 'Item 1 description',
        amount: 10.99,
        category: 'Groceries',
        notes: 'Optional notes',
      },
      {
        description: 'Item 2 description',
        amount: 5.50,
        category: 'Home',
      },
    ];
    
    console.log(chalk.bold('\nSplit items template:\n'));
    console.log(JSON.stringify(template, null, 2));
    console.log(chalk.dim('\nSave as JSON file and use with: monarch receipts split <txId> -f items.json'));
  });
```

### cli/commands/test.ts

```typescript
import { Command } from 'commander';
import { spawn } from 'child_process';
import { join } from 'path';

export const testCommand = new Command('test')
  .description('Run E2E tests')
  .option('--auth', 'Run only auth tests')
  .option('--read', 'Run only read tests')
  .option('--write', 'Run only write tests (requires --allow-writes)')
  .option('--allow-writes', 'Enable write tests (modifies real data!)')
  .option('--all', 'Run all tests including write tests')
  .action(async (options) => {
    const env = { ...process.env };

    if (options.allowWrites || options.all) {
      env.ALLOW_WRITE_TESTS = '1';
      console.log('WARNING: Write tests enabled - will modify real data!\n');
    }

    // Determine which tests to run
    let testPattern = 'tests/e2e';

    if (options.auth) {
      testPattern = 'tests/e2e/auth.test.ts';
    } else if (options.read) {
      testPattern = 'tests/e2e/read.test.ts';
    } else if (options.write) {
      testPattern = 'tests/e2e/write.test.ts';
      if (!options.allowWrites) {
        console.log(
          'Note: Write tests will be skipped without --allow-writes\n'
        );
      }
    }

    // Run jest
    const jestArgs = [
      '--runInBand',
      '--testPathPattern',
      testPattern,
      '--passWithNoTests'
    ];

    console.log(`Running tests: ${testPattern}\n`);

    const jest = spawn('npx', ['jest', ...jestArgs], {
      cwd: join(__dirname, '../..'),
      env,
      stdio: 'inherit'
    });

    jest.on('close', (code) => {
      process.exit(code || 0);
    });
  });
```

### cli/commands/transactions.ts

```typescript
import { Command } from 'commander';
import ora from 'ora';
import chalk from 'chalk';
import { getClient } from '../client';
import { 
  printTable, 
  printJSON, 
  printSuccess, 
  printError,
  formatCurrency, 
  formatDate, 
  truncate 
} from '../utils/output';

export const transactionsCommand = new Command('transactions')
  .alias('tx')
  .description('Transaction management');

transactionsCommand
  .command('search')
  .description('Search transactions')
  .option('-m, --merchant <name>', 'Filter by merchant name')
  .option('-c, --category <name>', 'Filter by category name')
  .option('-a, --account <name>', 'Filter by account name')
  .option('--start <date>', 'Start date (YYYY-MM-DD)')
  .option('--end <date>', 'End date (YYYY-MM-DD)')
  .option('--min <amount>', 'Minimum amount')
  .option('--max <amount>', 'Maximum amount')
  .option('-l, --limit <n>', 'Limit results', '20')
  .option('--json', 'Output as JSON')
  .action(async (options) => {
    const spinner = ora('Searching transactions...').start();
    
    try {
      const client = await getClient();
      
      const searchOptions: any = {
        limit: parseInt(options.limit),
      };
      
      if (options.merchant) {
        searchOptions.search = options.merchant;
      }
      if (options.start) {
        searchOptions.startDate = options.start;
      }
      if (options.end) {
        searchOptions.endDate = options.end;
      }
      if (options.min) {
        searchOptions.absAmountRange = [parseFloat(options.min), undefined];
      }
      if (options.max) {
        const range = searchOptions.absAmountRange || [undefined, undefined];
        searchOptions.absAmountRange = [range[0], parseFloat(options.max)];
      }

      const result = await client.transactions.getTransactions(searchOptions);

      spinner.stop();

      // Filter by category/account if specified (client-side filtering)
      let transactions = result.transactions || [];
      
      if (options.category) {
        const categoryLower = options.category.toLowerCase();
        transactions = transactions.filter((t: any) => 
          t.category?.name?.toLowerCase().includes(categoryLower)
        );
      }
      
      if (options.account) {
        const accountLower = options.account.toLowerCase();
        transactions = transactions.filter((t: any) => 
          t.account?.displayName?.toLowerCase().includes(accountLower)
        );
      }

      if (options.json) {
        printJSON(transactions);
        return;
      }

      if (transactions.length === 0) {
        console.log(chalk.yellow('No transactions found'));
        return;
      }

      console.log(chalk.bold(`\nFound ${transactions.length} transaction(s):\n`));
      
      printTable(
        ['ID', 'Date', 'Merchant', 'Amount', 'Category', 'Account'],
        transactions.map((t: any) => [
          t.id,
          formatDate(t.date),
          truncate(t.merchant?.name || 'Unknown', 25),
          formatCurrency(t.amount),
          truncate(t.category?.name || 'Uncategorized', 20),
          truncate(t.account?.displayName || 'Unknown', 15),
        ])
      );
    } catch (error) {
      spinner.fail('Search failed');
      printError(error instanceof Error ? error.message : String(error));
      process.exit(1);
    }
  });

transactionsCommand
  .command('get <id>')
  .description('Get transaction details')
  .option('--json', 'Output as JSON')
  .action(async (id, options) => {
    const spinner = ora('Fetching transaction...').start();
    
    try {
      const client = await getClient();
      let transaction: any = null;

      try {
        // Primary: get full transaction details
        transaction = await client.transactions.getTransactionDetails(id);
      } catch {
        // Fallback: page through recent transactions and match by ID
        const pageSize = 100;
        const maxPages = 10; // 1000 transactions
        for (let page = 0; page < maxPages; page++) {
          const result = await client.transactions.getTransactions({
            limit: pageSize,
            offset: page * pageSize,
          });
          transaction = (result.transactions || []).find((t: any) => t.id === id);
          if (transaction || !result.hasMore) break;
        }
      }

      spinner.stop();

      if (!transaction) {
        printError(`Transaction ${id} not found`);
        process.exit(1);
      }

      if (options.json) {
        printJSON(transaction);
        return;
      }

      console.log(chalk.bold('\nTransaction Details:\n'));
      console.log(`  ${chalk.cyan('ID:')}        ${transaction.id}`);
      console.log(`  ${chalk.cyan('Date:')}      ${formatDate(transaction.date)}`);
      console.log(`  ${chalk.cyan('Merchant:')}  ${transaction.merchant?.name || 'Unknown'}`);
      console.log(`  ${chalk.cyan('Amount:')}    ${formatCurrency(transaction.amount)}`);
      console.log(`  ${chalk.cyan('Category:')} ${transaction.category?.name || 'Uncategorized'}`);
      console.log(`  ${chalk.cyan('Account:')}  ${transaction.account?.displayName || 'Unknown'}`);
      if (transaction.notes) {
        console.log(`  ${chalk.cyan('Notes:')}    ${transaction.notes}`);
      }
    } catch (error) {
      spinner.fail('Fetch failed');
      printError(error instanceof Error ? error.message : String(error));
      process.exit(1);
    }
  });

transactionsCommand
  .command('update <id>')
  .description('Update a transaction')
  .option('-c, --category <id>', 'Set category by ID')
  .option('-n, --notes <text>', 'Set notes')
  .option('--json', 'Output as JSON')
  .action(async (id, options) => {
    const spinner = ora('Updating transaction...').start();
    
    try {
      const client = await getClient();
      
      const updates: any = {};
      
      if (options.category) {
        updates.categoryId = options.category;
      }
      if (options.notes !== undefined) {
        updates.notes = options.notes;
      }

      await client.transactions.updateTransaction(id, updates);

      spinner.succeed(`Transaction ${id} updated`);
      
      if (options.json) {
        printJSON({ success: true, id, updates });
      }
    } catch (error) {
      spinner.fail('Update failed');
      printError(error instanceof Error ? error.message : String(error));
      process.exit(1);
    }
  });

transactionsCommand
  .command('categorize <transactionId> <categoryId>')
  .description('Set transaction category')
  .action(async (transactionId, categoryId) => {
    const spinner = ora('Setting category...').start();
    
    try {
      const client = await getClient();
      await client.transactions.updateTransaction(transactionId, { categoryId });
      spinner.succeed(`Category set for transaction ${transactionId}`);
    } catch (error) {
      spinner.fail('Failed to set category');
      printError(error instanceof Error ? error.message : String(error));
      process.exit(1);
    }
  });

transactionsCommand
  .command('create')
  .description('Create a manual transaction')
  .requiredOption('-a, --account <id>', 'Account ID')
  .requiredOption('-m, --merchant <name>', 'Merchant name')
  .requiredOption('-A, --amount <number>', 'Amount (e.g., 12.34)')
  .requiredOption('-d, --date <YYYY-MM-DD>', 'Transaction date')
  .option('-c, --category <id>', 'Category ID')
  .option('-n, --notes <text>', 'Notes')
  .option('--json', 'Output as JSON')
  .action(async (options) => {
    const spinner = ora('Creating transaction...').start();

    try {
      const client = await getClient();
      const amount = parseFloat(options.amount);
      if (Number.isNaN(amount)) {
        spinner.fail('Amount must be a number');
        process.exit(1);
      }

      const tx = await client.transactions.createTransaction({
        accountId: options.account,
        merchantName: options.merchant,
        amount,
        date: options.date,
        categoryId: options.category,
        notes: options.notes,
      });

      spinner.succeed(`Transaction created (${tx.id})`);

      if (options.json) {
        printJSON(tx);
      }
    } catch (error) {
      spinner.fail('Create failed');
      printError(error instanceof Error ? error.message : String(error));
      process.exit(1);
    }
  });

transactionsCommand
  .command('delete <id>')
  .description('Delete a transaction')
  .option('--yes', 'Confirm deletion')
  .option('--json', 'Output as JSON')
  .action(async (id, options) => {
    if (!options.yes) {
      printError('Deletion requires --yes');
      process.exit(1);
    }

    const spinner = ora('Deleting transaction...').start();

    try {
      const client = await getClient();
      const deleted = await client.transactions.deleteTransaction(id);
      if (deleted) {
        spinner.succeed(`Transaction deleted (${id})`);
      } else {
        spinner.fail('Delete failed');
        process.exit(1);
      }

      if (options.json) {
        printJSON({ success: true, id });
      }
    } catch (error) {
      spinner.fail('Delete failed');
      printError(error instanceof Error ? error.message : String(error));
      process.exit(1);
    }
  });
```

### cli/index.ts

```typescript
#!/usr/bin/env node

import { Command } from 'commander';
import { transactionsCommand } from './commands/transactions';
import { categoriesCommand } from './commands/categories';
import { accountsCommand } from './commands/accounts';
import { authCommand } from './commands/auth';
import { receiptsCommand } from './commands/receipts';
import { doctorCommand } from './commands/doctor';
import { testCommand } from './commands/test';

const program = new Command();

program
  .name('monarch-money')
  .description('CLI for Monarch Money budget management')
  .version('1.0.0');

// Add subcommands
program.addCommand(authCommand);
program.addCommand(transactionsCommand);
program.addCommand(categoriesCommand);
program.addCommand(accountsCommand);
program.addCommand(receiptsCommand);
program.addCommand(doctorCommand);
program.addCommand(testCommand);

program.parse();
```

### cli/utils/output.ts

```typescript
import chalk from 'chalk';
import Table from 'cli-table3';

export interface OutputOptions {
  json?: boolean;
  verbose?: boolean;
}

export function formatCurrency(amount: number): string {
  const formatted = Math.abs(amount).toFixed(2);
  if (amount < 0) {
    return chalk.red(`-$${formatted}`);
  }
  return chalk.green(`$${formatted}`);
}

export function formatDate(dateStr: string): string {
  const date = new Date(dateStr);
  return date.toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
  });
}

export function printTable(
  headers: string[],
  rows: (string | number)[][],
  options?: { head?: string[] }
): void {
  const table = new Table({
    head: options?.head || headers.map(h => chalk.cyan(h)),
    style: { head: [], border: [] },
  });
  
  rows.forEach(row => table.push(row.map(String)));
  console.log(table.toString());
}

export function printJSON(data: unknown): void {
  console.log(JSON.stringify(data, null, 2));
}

export function printSuccess(message: string): void {
  console.log(chalk.green('✓'), message);
}

export function printError(message: string): void {
  console.error(chalk.red('✗'), message);
}

export function printWarning(message: string): void {
  console.log(chalk.yellow('⚠'), message);
}

export function printInfo(message: string): void {
  console.log(chalk.blue('ℹ'), message);
}

export function truncate(str: string, length: number): string {
  if (str.length <= length) return str;
  return str.substring(0, length - 3) + '...';
}
```

### jest.config.js

```javascript
/** @type {import('jest').Config} */
module.exports = {
  preset: 'ts-jest',
  testEnvironment: 'node',
  roots: ['<rootDir>/lib', '<rootDir>/tests'],
  testMatch: ['**/*.test.ts'],
  moduleFileExtensions: ['ts', 'tsx', 'js', 'jsx', 'json', 'node'],
  collectCoverageFrom: ['lib/**/*.ts', '!lib/**/*.d.ts', '!lib/**/__tests__/**'],
  coverageDirectory: 'coverage',
  verbose: true,
  testTimeout: 30000,
  // E2E tests need longer timeout and run in band
  projects: [
    {
      displayName: 'unit',
      testMatch: ['<rootDir>/lib/**/*.test.ts'],
      testTimeout: 10000
    },
    {
      displayName: 'e2e',
      testMatch: ['<rootDir>/tests/e2e/**/*.test.ts'],
      testTimeout: 60000,
      // Run E2E tests serially to avoid rate limits
      maxWorkers: 1
    }
  ]
};
```

### lib/__tests__/ResponseFormatter.test.ts

```typescript
/**
 * Unit tests for ResponseFormatter utility
 */

import { ResponseFormatter } from '../client/ResponseFormatter';

describe('ResponseFormatter', () => {
  const mockAccounts = [
    {
      id: '1',
      displayName: 'Chase Checking',
      currentBalance: 5234.56,
      type: { name: 'checking', display: 'Checking' },
      institution: { name: 'Chase' },
      isHidden: false,
      includeInNetWorth: true,
      updatedAt: '2024-01-01T12:00:00Z'
    },
    {
      id: '2',
      displayName: 'Savings Account',
      currentBalance: 15678.90,
      type: { name: 'savings', display: 'Savings' },
      institution: { name: 'Wells Fargo' },
      isHidden: false,
      includeInNetWorth: true,
      updatedAt: '2024-01-01T12:00:00Z'
    },
    {
      id: '3',
      displayName: 'Hidden Account',
      currentBalance: 1000.00,
      type: { name: 'checking', display: 'Checking' },
      institution: { name: 'Bank' },
      isHidden: true,
      includeInNetWorth: false,
      updatedAt: '2024-01-01T12:00:00Z'
    }
  ];

  const mockTransactions = [
    {
      id: '1',
      amount: -45.67,
      date: '2024-01-15',
      merchant: { name: 'Amazon' },
      category: { name: 'Shopping' },
      account: { displayName: 'Chase Checking', mask: '1234' }
    },
    {
      id: '2',
      amount: -12.34,
      date: '2024-01-14',
      merchant: { name: 'Starbucks' },
      category: { name: 'Dining' },
      account: { displayName: 'Chase Checking', mask: '1234' }
    },
    {
      id: '3',
      amount: 1000.00,
      date: '2024-01-13',
      merchant: { name: 'Employer' },
      category: { name: 'Income' },
      account: { displayName: 'Chase Checking', mask: '1234' }
    }
  ];

  describe('Account Formatting', () => {
    test('ultra-light format is very compact', () => {
      const result = ResponseFormatter.formatAccounts(mockAccounts, 'ultra-light');

      expect(result).toContain('💰');
      expect(result).toContain('3 accounts');
      expect(result).toContain('$21,913'); // Total balance
      expect(result.length).toBeLessThan(100); // Very compact
    });

    test('light format shows account details', () => {
      const result = ResponseFormatter.formatAccounts(mockAccounts, 'light');

      expect(result).toContain('Chase Checking');
      expect(result).toContain('Savings Account');
      expect(result).toContain('$5,234');
      expect(result).toContain('$15,678');
      expect(result).toContain('Total: $21,913');
      expect(result.length).toBeLessThan(500);
    });

    test('standard format returns JSON string', () => {
      const result = ResponseFormatter.formatAccounts(mockAccounts, 'standard');

      expect(typeof result).toBe('string');
      expect(() => JSON.parse(result)).not.toThrow();

      const parsed = JSON.parse(result);
      expect(Array.isArray(parsed)).toBe(true);
      expect(parsed).toHaveLength(3);
      expect(parsed[0]).toHaveProperty('displayName', 'Chase Checking');
    });

    test('handles empty accounts array', () => {
      const result = ResponseFormatter.formatAccounts([], 'ultra-light');
      expect(result).toContain('0 accounts');
      expect(result).toContain('$0');
    });

    test('handles accounts with missing data', () => {
      const incompleteAccounts = [
        { id: '1', displayName: 'Test Account' } // Missing balance, type, etc.
      ];

      const result = ResponseFormatter.formatAccounts(incompleteAccounts, 'ultra-light');
      expect(result).toContain('1 accounts');
      expect(result).toContain('$0'); // Should handle missing balance
    });

    test('handles hidden accounts in light format', () => {
      const accountsWithHidden = [
        ...mockAccounts,
        { ...mockAccounts[0], isHidden: true, displayName: 'Hidden Account' }
      ];

      const result = ResponseFormatter.formatAccounts(accountsWithHidden, 'light');
      expect(result).toContain('(hidden)');
    });
  });

  describe('Transaction Formatting', () => {
    test('ultra-light format is very compact', () => {
      const result = ResponseFormatter.formatTransactions(mockTransactions, 'ultra-light');

      expect(result).toContain('💳');
      expect(result).toContain('3 transactions');
      expect(result).toContain('Volume: $1,058'); // Total absolute amounts
      expect(result.length).toBeLessThan(100);
    });

    test('light format shows transaction details', () => {
      const result = ResponseFormatter.formatTransactions(mockTransactions, 'light');

      expect(result).toMatch(/1\/1[3-5]\/2024 - Amazon/);
      expect(result).toMatch(/1\/1[3-5]\/2024 - Starbucks/);
      expect(result).toContain('$45');
      expect(result).toContain('$12');
      expect(result).toContain('Shopping');
      expect(result).toContain('Dining');
    });

    test('standard format returns JSON string', () => {
      const result = ResponseFormatter.formatTransactions(mockTransactions, 'standard');

      expect(typeof result).toBe('string');
      expect(() => JSON.parse(result)).not.toThrow();

      const parsed = JSON.parse(result);
      expect(Array.isArray(parsed)).toBe(true);
      expect(parsed).toHaveLength(3);
    });

    test('includes smart query context when provided', () => {
      const query = 'last 3 Amazon charges';
      const result = ResponseFormatter.formatTransactions(mockTransactions, 'light', query);

      expect(result).toContain('🧠 **Smart Query**');
      expect(result).toContain(query);
    });

    test('handles empty transactions array', () => {
      const result = ResponseFormatter.formatTransactions([], 'ultra-light');
      expect(result).toBe('');
    });

    test('handles transactions with missing data', () => {
      const incompleteTransactions = [
        { id: '1', amount: -50 } // Missing merchant, category, etc.
      ];

      const result = ResponseFormatter.formatTransactions(incompleteTransactions, 'light');
      expect(result).toContain('Unknown merchant');
      expect(result).toContain('Uncategorized');
    });
  });

  describe('Quick Stats Formatting', () => {
    test('formats quick stats correctly', () => {
      const accountsForStats = [
        { currentBalance: 1000, includeInNetWorth: true },
        { currentBalance: 500, includeInNetWorth: true },
        { currentBalance: 200, includeInNetWorth: false } // Excluded from net worth
      ];

      const recentTransactions = [
        { amount: -100, date: '2024-01-15' },
        { amount: -50, date: '2024-01-14' },
        { amount: 200, date: '2024-01-13' } // Income
      ];

      const result = ResponseFormatter.formatQuickStats(accountsForStats, recentTransactions);

      expect(result).toContain('💰 $1,500'); // Only accounts included in net worth
      expect(result).toContain('3 accounts'); // Total accounts shown
      expect(result).toMatch(/⬆️|⬇️/); // Should have trend indicator
      expect(result.length).toBeLessThan(150); // Ultra-compact
    });

    test('handles accounts without recent transactions', () => {
      const accountsForStats = [
        { currentBalance: 1000, includeInNetWorth: true },
        { currentBalance: 500, includeInNetWorth: true }
      ];

      const result = ResponseFormatter.formatQuickStats(accountsForStats);

      expect(result).toContain('💰 $1,500');
      expect(result).toContain('2 accounts');
    });
  });

  describe('Spending Summary Formatting', () => {
    const transactionsForSpending = [
      { amount: -150, category: { name: 'Dining' } },
      { amount: -100, category: { name: 'Dining' } },
      { amount: -80, category: { name: 'Gas' } },
      { amount: -70, category: { name: 'Shopping' } },
      { amount: 500, category: { name: 'Income' } } // Should be excluded (income)
    ];

    test('aggregates spending by category correctly', () => {
      const result = ResponseFormatter.formatSpendingSummary(transactionsForSpending, 3);

      expect(result).toContain('🍽️ $250'); // Dining total
      expect(result).toContain('⛽ $80'); // Gas
      expect(result).toContain('🛍️ $70'); // Shopping
      expect(result).toContain('(top 3 this month)');
      expect(result.length).toBeLessThan(100);
    });

    test('handles no expenses', () => {
      const incomeOnly = [
        { amount: 1000, category: { name: 'Salary' } }
      ];

      const result = ResponseFormatter.formatSpendingSummary(incomeOnly, 5);
      expect(result).toBe('💸 No expenses found');
    });

    test('handles uncategorized transactions', () => {
      const uncategorized = [
        { amount: -50, category: null },
        { amount: -30 } // No category property
      ];

      const result = ResponseFormatter.formatSpendingSummary(uncategorized, 5);
      expect(result).toContain('💸 $80'); // Should sum uncategorized
      expect(result).toMatch(/💸 \$80.*\(top \d+ this month\)/);
    });
  });

  describe('Category Icon Mapping', () => {
    test('maps common categories to appropriate icons', () => {
      const testCategories = [
        { category: 'Dining', expected: '🍽️' },
        { category: 'Gas', expected: '⛽' },
        { category: 'Shopping', expected: '🛍️' },
        { category: 'Travel', expected: '✈️' },
        { category: 'Unknown Category', expected: '💸' }
      ];

      testCategories.forEach(({ category, expected }) => {
        const transactions = [{ amount: -100, category: { name: category } }];
        const result = ResponseFormatter.formatSpendingSummary(transactions, 1);
        expect(result).toContain(expected);
      });
    });
  });

  describe('Performance Characteristics', () => {
    test('different verbosity levels produce different response sizes', () => {
      const manyAccounts = Array(10).fill(null).map((_, i) => ({
        id: String(i),
        displayName: `Account ${i}`,
        currentBalance: 1000 + i * 100,
        type: { name: 'checking', display: 'Checking' },
        institution: { name: 'Bank' },
        isHidden: false,
        includeInNetWorth: true,
        updatedAt: '2024-01-01T12:00:00Z'
      }));

      const ultraLight = ResponseFormatter.formatAccounts(manyAccounts, 'ultra-light');
      const light = ResponseFormatter.formatAccounts(manyAccounts, 'light');
      const standard = ResponseFormatter.formatAccounts(manyAccounts, 'standard');

      expect(ultraLight.length).toBeLessThan(light.length);
      expect(light.length).toBeLessThan(standard.length);

      // Ultra-light should be under 100 chars even with many accounts
      expect(ultraLight.length).toBeLessThan(100);
    });

    test('formatters should be fast with large datasets', () => {
      const largeAccountSet = Array(1000).fill(null).map((_, i) => ({
        id: String(i),
        displayName: `Account ${i}`,
        currentBalance: Math.random() * 10000,
        type: { name: 'checking' },
        includeInNetWorth: true
      }));

      const start = Date.now();
      const result = ResponseFormatter.formatAccounts(largeAccountSet, 'ultra-light');
      const duration = Date.now() - start;

      expect(duration).toBeLessThan(100); // Should complete in under 100ms
      expect(result.length).toBeLessThan(200); // Should remain compact even with large dataset
    });
  });
});
```

### lib/__tests__/operations.test.ts

```typescript
/**
 * Unit tests for optimized GraphQL operations
 */

import {
  GET_ACCOUNTS_ULTRA_LIGHT,
  GET_ACCOUNTS_LIGHT,
  GET_ACCOUNTS,
  GET_TRANSACTIONS_ULTRA_LIGHT,
  GET_TRANSACTIONS_LIGHT,
  GET_TRANSACTIONS,
  GET_QUICK_FINANCIAL_OVERVIEW,
  SMART_TRANSACTION_SEARCH,
  getQueryForVerbosity,
  type VerbosityLevel
} from '../client/graphql/operations';

describe('GraphQL Operations', () => {
  describe('Query Structure Validation', () => {
    test('ultra-light accounts query has minimal fields', () => {
      expect(GET_ACCOUNTS_ULTRA_LIGHT).toContain('id');
      expect(GET_ACCOUNTS_ULTRA_LIGHT).toContain('displayName');
      expect(GET_ACCOUNTS_ULTRA_LIGHT).toContain('currentBalance');
      expect(GET_ACCOUNTS_ULTRA_LIGHT).toContain('type');

      // Should NOT contain verbose fields
      expect(GET_ACCOUNTS_ULTRA_LIGHT).not.toContain('credential');
      expect(GET_ACCOUNTS_ULTRA_LIGHT).not.toContain('syncDisabled');
      expect(GET_ACCOUNTS_ULTRA_LIGHT).not.toContain('institution');
    });

    test('light accounts query has moderate fields', () => {
      expect(GET_ACCOUNTS_LIGHT).toContain('id');
      expect(GET_ACCOUNTS_LIGHT).toContain('displayName');
      expect(GET_ACCOUNTS_LIGHT).toContain('currentBalance');
      expect(GET_ACCOUNTS_LIGHT).toContain('institution');
      expect(GET_ACCOUNTS_LIGHT).toContain('updatedAt');

      // Should NOT contain the most verbose fields
      expect(GET_ACCOUNTS_LIGHT).not.toContain('credential');
      expect(GET_ACCOUNTS_LIGHT).not.toContain('syncDisabled');
      expect(GET_ACCOUNTS_LIGHT).not.toContain('transactionsCount');
    });

    test('standard accounts query has all fields', () => {
      expect(GET_ACCOUNTS).toContain('id');
      expect(GET_ACCOUNTS).toContain('displayName');
      expect(GET_ACCOUNTS).toContain('currentBalance');
      expect(GET_ACCOUNTS).toContain('credential');
      expect(GET_ACCOUNTS).toContain('syncDisabled');
      expect(GET_ACCOUNTS).toContain('institution');
      expect(GET_ACCOUNTS).toContain('transactionsCount');
    });

    test('ultra-light transactions query has minimal fields', () => {
      expect(GET_TRANSACTIONS_ULTRA_LIGHT).toContain('id');
      expect(GET_TRANSACTIONS_ULTRA_LIGHT).toContain('amount');
      expect(GET_TRANSACTIONS_ULTRA_LIGHT).toContain('date');
      expect(GET_TRANSACTIONS_ULTRA_LIGHT).toContain('merchant');
      expect(GET_TRANSACTIONS_ULTRA_LIGHT).toContain('account');

      // Should NOT contain verbose fields
      expect(GET_TRANSACTIONS_ULTRA_LIGHT).not.toContain('attachments');
      expect(GET_TRANSACTIONS_ULTRA_LIGHT).not.toContain('tags');
      expect(GET_TRANSACTIONS_ULTRA_LIGHT).not.toContain('reviewStatus');
    });

    test('smart transaction search has proper variables', () => {
      expect(SMART_TRANSACTION_SEARCH).toContain('$search: String');
      expect(SMART_TRANSACTION_SEARCH).toContain('$limit: Int');
      expect(SMART_TRANSACTION_SEARCH).toContain('$minAmount: Float');
      expect(SMART_TRANSACTION_SEARCH).toContain('$maxAmount: Float');
      expect(SMART_TRANSACTION_SEARCH).toContain('$accountIds: [ID!]');
      expect(SMART_TRANSACTION_SEARCH).toContain('$categoryIds: [ID!]');
    });
  });

  describe('Query Selector Utility', () => {
    test('getQueryForVerbosity returns correct queries for accounts', () => {
      expect(getQueryForVerbosity('accounts', 'ultra-light')).toBe(GET_ACCOUNTS_ULTRA_LIGHT);
      expect(getQueryForVerbosity('accounts', 'light')).toBe(GET_ACCOUNTS_LIGHT);
      expect(getQueryForVerbosity('accounts', 'standard')).toBe(GET_ACCOUNTS);
    });

    test('getQueryForVerbosity returns correct queries for transactions', () => {
      expect(getQueryForVerbosity('transactions', 'ultra-light')).toBe(GET_TRANSACTIONS_ULTRA_LIGHT);
      expect(getQueryForVerbosity('transactions', 'light')).toBe(GET_TRANSACTIONS_LIGHT);
      expect(getQueryForVerbosity('transactions', 'standard')).toBe(GET_TRANSACTIONS);
    });

    test('getQueryForVerbosity throws for unknown query type', () => {
      expect(() => getQueryForVerbosity('unknown' as any, 'standard')).toThrow('Unknown query type: unknown');
    });
  });

  describe('Query Syntax Validation', () => {
    const queries = [
      GET_ACCOUNTS_ULTRA_LIGHT,
      GET_ACCOUNTS_LIGHT,
      GET_ACCOUNTS,
      GET_TRANSACTIONS_ULTRA_LIGHT,
      GET_TRANSACTIONS_LIGHT,
      GET_TRANSACTIONS,
      GET_QUICK_FINANCIAL_OVERVIEW,
      SMART_TRANSACTION_SEARCH
    ];

    test('all queries have valid GraphQL syntax', () => {
      queries.forEach(query => {
        // Basic GraphQL syntax validation
        expect(query).toContain('query ');
        expect(query).toContain('{');
        expect(query).toContain('}');

        // Should not have syntax errors
        expect(query).not.toContain('{{');
        expect(query).not.toContain('}}');

        // Should have balanced braces
        const openBraces = (query.match(/\{/g) || []).length;
        const closeBraces = (query.match(/\}/g) || []).length;
        expect(openBraces).toBe(closeBraces);
      });
    });
  });

  describe('Performance Characteristics', () => {
    test('ultra-light queries are significantly shorter than standard', () => {
      expect(GET_ACCOUNTS_ULTRA_LIGHT.length).toBeLessThan(GET_ACCOUNTS.length * 0.5);
      expect(GET_TRANSACTIONS_ULTRA_LIGHT.length).toBeLessThan(GET_TRANSACTIONS.length * 0.5);
    });

    test('light queries are shorter than standard but longer than ultra-light', () => {
      expect(GET_ACCOUNTS_LIGHT.length).toBeLessThan(GET_ACCOUNTS.length);
      expect(GET_ACCOUNTS_LIGHT.length).toBeGreaterThan(GET_ACCOUNTS_ULTRA_LIGHT.length);

      expect(GET_TRANSACTIONS_LIGHT.length).toBeLessThan(GET_TRANSACTIONS.length);
      expect(GET_TRANSACTIONS_LIGHT.length).toBeGreaterThan(GET_TRANSACTIONS_ULTRA_LIGHT.length);
    });
  });
});

describe('VerbosityLevel Type', () => {
  test('accepts valid verbosity levels', () => {
    const validLevels: VerbosityLevel[] = ['ultra-light', 'light', 'standard'];

    validLevels.forEach(level => {
      expect(typeof level).toBe('string');
      expect(['ultra-light', 'light', 'standard']).toContain(level);
    });
  });
});
```

### lib/__tests__/simple-operations.test.ts

```typescript
/**
 * Simple unit tests for operations and ResponseFormatter
 */

import {
  GET_ACCOUNTS_ULTRA_LIGHT,
  GET_ACCOUNTS_LIGHT,
  GET_ACCOUNTS,
  getQueryForVerbosity
} from '../client/graphql/operations';
import { ResponseFormatter } from '../client/ResponseFormatter';

describe('Operations and ResponseFormatter', () => {
  describe('Query Selection', () => {
    test('getQueryForVerbosity works for accounts', () => {
      expect(getQueryForVerbosity('accounts', 'ultra-light')).toBe(GET_ACCOUNTS_ULTRA_LIGHT);
      expect(getQueryForVerbosity('accounts', 'light')).toBe(GET_ACCOUNTS_LIGHT);
      expect(getQueryForVerbosity('accounts', 'standard')).toBe(GET_ACCOUNTS);
    });

    test('queries have expected content', () => {
      expect(GET_ACCOUNTS_ULTRA_LIGHT).toContain('displayName');
      expect(GET_ACCOUNTS_LIGHT).toContain('institution');
      expect(GET_ACCOUNTS).toContain('credential');
    });
  });

  describe('ResponseFormatter', () => {
    const mockAccounts = [
      {
        id: '1',
        displayName: 'Test Account',
        currentBalance: 1000,
        type: { name: 'checking' },
        includeInNetWorth: true
      }
    ];

    test('formatAccounts ultra-light is compact', () => {
      const result = ResponseFormatter.formatAccounts(mockAccounts, 'ultra-light');
      expect(result).toContain('💰');
      expect(result).toContain('1 accounts');
      expect(result.length).toBeLessThan(100);
    });

    test('formatAccounts light shows details', () => {
      const result = ResponseFormatter.formatAccounts(mockAccounts, 'light');
      expect(result).toContain('Test Account');
      expect(result).toContain('$1,000');
    });

    test('formatAccounts standard returns JSON', () => {
      const result = ResponseFormatter.formatAccounts(mockAccounts, 'standard');
      expect(() => JSON.parse(result)).not.toThrow();
    });
  });
});
```

### lib/api/accounts/AccountsAPI.ts

```typescript
import { GraphQLClient } from '../../client/graphql'
import {
  Account,
  AccountBalance,
  CreateAccountInput,
  UpdateAccountInput
} from '../../types'
import {
  GET_ACCOUNT_DETAILS,
  GET_ACCOUNT_TYPE_OPTIONS,
  GET_NET_WORTH_HISTORY
} from '../../client/graphql/operations'
import { getQueryForVerbosity, VerbosityLevel } from '../../client/graphql/operations'
import {
  validateAccountId,
  // validateDate,
  validateDateRange,
  logger
} from '../../utils'

export interface AccountsAPI {
  getAll(options?: { includeHidden?: boolean; verbosity?: VerbosityLevel }): Promise<Account[]>
  getById(id: string): Promise<Account>
  getBalances(startDate?: string, endDate?: string): Promise<AccountBalance[]>
  getTypeOptions(): Promise<{ types: Array<{ id: number; name: string; display: string }>, subtypes: Array<{ id: number; name: string; display: string; typeId: number }> }>
  getHistory(accountId: string, startDate?: string, endDate?: string): Promise<AccountBalance[]>
  getNetWorthHistory(startDate?: string, endDate?: string): Promise<Array<{ date: string; netWorth: number; assets: number; liabilities: number }>>
  createManualAccount(input: CreateAccountInput): Promise<Account>
  updateAccount(id: string, updates: UpdateAccountInput): Promise<Account>
  deleteAccount(id: string): Promise<boolean>
  requestRefresh(accountIds?: string[]): Promise<boolean>
  isRefreshComplete(refreshId?: string): Promise<boolean>
}

export class AccountsAPIImpl implements AccountsAPI {
  constructor(private graphql: GraphQLClient) {}

  async getAll(options: { includeHidden?: boolean; verbosity?: VerbosityLevel } = {}): Promise<Account[]> {
    const { includeHidden = false, verbosity = 'standard' } = options;
    logger.debug('Fetching all accounts', options)

    try {
      // Select appropriate query based on verbosity
      const query = getQueryForVerbosity('accounts', verbosity);

      const response = await this.graphql.query<{
        accounts: Account[]
      }>(query, {}, { cache: true, cacheTTL: 300000 }) // 5 minutes

      let accounts = response.accounts;

      // Filter out hidden accounts if requested
      if (!includeHidden) {
        accounts = accounts.filter((account: Account) => !account.isHidden);
      }

      return accounts;
    } catch (error) {
      logger.error('Failed to fetch accounts', error)
      throw error
    }
  }

  async getById(id: string): Promise<Account> {
    validateAccountId(id)
    logger.debug(`Fetching account: ${id}`)

    try {
      const response = await this.graphql.query<{
        account: Account
      }>(GET_ACCOUNT_DETAILS, { id }, { cache: true, cacheTTL: 300000 })

      return response.account
    } catch (error) {
      logger.error(`Failed to fetch account ${id}`, error)
      throw error
    }
  }

  async getBalances(startDate?: string, endDate?: string): Promise<AccountBalance[]> {
    validateDateRange(startDate, endDate)
    logger.debug('Fetching account balances', { startDate, endDate })

    try {
      const accounts = await this.getAll({ includeHidden: true, verbosity: 'standard' }) as Account[]

      // For now, return current balances
      // TODO: Implement actual balance history query
      return accounts.map((account: Account) => ({
        accountId: account.id,
        date: new Date().toISOString().split('T')[0],
        balance: account.currentBalance
      }))
    } catch (error) {
      logger.error('Failed to fetch account balances', error)
      throw error
    }
  }

  async getTypeOptions(): Promise<{
    types: Array<{ id: number; name: string; display: string }>
    subtypes: Array<{ id: number; name: string; display: string; typeId: number }>
  }> {
    logger.debug('Fetching account type options')

    try {
      const response = await this.graphql.query<{
        accountTypeOptions: {
          types: Array<{ id: number; name: string; display: string }>
          subtypes: Array<{ id: number; name: string; display: string; typeId: number }>
        }
      }>(GET_ACCOUNT_TYPE_OPTIONS, {}, { cache: true, cacheTTL: 1800000 }) // 30 minutes

      return response.accountTypeOptions
    } catch (error) {
      logger.error('Failed to fetch account type options', error)
      throw error
    }
  }

  async getHistory(accountId: string, startDate?: string, endDate?: string): Promise<AccountBalance[]> {
    validateAccountId(accountId)
    validateDateRange(startDate, endDate)
    logger.debug(`Fetching account history: ${accountId}`, { startDate, endDate })

    try {
      // Use the recent balances query pattern from HAR
      const ACCOUNT_RECENT_BALANCES = `
        query Web_GetAccountsPageRecentBalance($startDate: Date) {
          accounts {
            id
            recentBalances(startDate: $startDate)
            __typename
          }
        }
      `

      const response = await this.graphql.query<{
        accounts: Array<{
          id: string
          recentBalances: number[]
        }>
      }>(ACCOUNT_RECENT_BALANCES, { startDate }, { cache: true, cacheTTL: 300000 })

      // Find the specific account and format the response
      const accountData = response.accounts.find(acc => acc.id === accountId)
      if (!accountData) {
        throw new Error(`Account ${accountId} not found`)
      }

      // For now, return current balance as a single point since recentBalances format isn't clear
      // TODO: Parse recentBalances array properly when we understand the format
      const account = await this.getById(accountId)

      return [{
        accountId: account.id,
        date: new Date().toISOString().split('T')[0],
        balance: account.currentBalance
      }]
    } catch (error) {
      logger.error(`Failed to fetch account history for ${accountId}`, error)
      throw error
    }
  }

  async getNetWorthHistory(startDate?: string, endDate?: string): Promise<Array<{
    date: string
    netWorth: number
    assets: number
    liabilities: number
  }>> {
    validateDateRange(startDate, endDate)
    logger.debug('Fetching net worth history', { startDate, endDate })

    try {
      // Build filters object according to HAR pattern
      const filters: Record<string, any> = {}
      if (startDate !== undefined) filters.startDate = startDate
      if (endDate !== undefined) filters.endDate = endDate
      filters.useAdaptiveGranularity = true

      const response = await this.graphql.query<{
        aggregateSnapshots: Array<{
          date: string
          balance: number
          assetsBalance: number
          liabilitiesBalance: number
        }>
      }>(GET_NET_WORTH_HISTORY, { filters }, { cache: true, cacheTTL: 600000 }) // 10 minutes

      // Map the response to the expected format
      return response.aggregateSnapshots.map(item => ({
        date: item.date,
        netWorth: item.balance,
        assets: item.assetsBalance,
        liabilities: item.liabilitiesBalance
      }))
    } catch (error) {
      logger.error('Failed to fetch net worth history', error)
      throw error
    }
  }

  async createManualAccount(input: CreateAccountInput): Promise<Account> {
    logger.debug('Creating manual account', input)

    try {
      const CREATE_MANUAL_ACCOUNT = `
        mutation CreateManualAccount(
          $name: String!,
          $typeName: String!,
          $subtypeName: String!,
          $balance: Float!,
          $includeInNetWorth: Boolean,
          $isAsset: Boolean
        ) {
          createManualAccount(
            name: $name,
            typeName: $typeName,
            subtypeName: $subtypeName,
            balance: $balance,
            includeInNetWorth: $includeInNetWorth,
            isAsset: $isAsset
          ) {
            account {
              id
              displayName
              currentBalance
              includeInNetWorth
              isAsset
              type {
                id
                name
                display
              }
              subtype {
                id
                name
                display
              }
            }
            errors {
              message
              field
            }
          }
        }
      `

      const response = await this.graphql.mutation<{
        createManualAccount: {
          account: Account
          errors?: Array<{ message: string; field?: string }>
        }
      }>(CREATE_MANUAL_ACCOUNT, {
        name: input.name,
        typeName: input.typeName,
        subtypeName: input.subtypeName,
        balance: input.balance,
        includeInNetWorth: input.includeInNetWorth ?? true,
        isAsset: input.isAsset ?? true
      })

      if (response.createManualAccount.errors && response.createManualAccount.errors.length > 0) {
        const error = response.createManualAccount.errors[0]
        throw new Error(`Failed to create account: ${error.message}`)
      }

      return response.createManualAccount.account
    } catch (error) {
      logger.error('Failed to create manual account', error)
      throw error
    }
  }

  async updateAccount(id: string, updates: UpdateAccountInput): Promise<Account> {
    validateAccountId(id)
    logger.debug(`Updating account: ${id}`, updates)

    try {
      const UPDATE_ACCOUNT = `
        mutation UpdateAccount(
          $id: ID!,
          $displayName: String,
          $isHidden: Boolean,
          $includeInNetWorth: Boolean,
          $currentBalance: Float
        ) {
          updateAccount(
            id: $id,
            displayName: $displayName,
            isHidden: $isHidden,
            includeInNetWorth: $includeInNetWorth,
            currentBalance: $currentBalance
          ) {
            account {
              id
              displayName
              currentBalance
              includeInNetWorth
              isHidden
              updatedAt
            }
            errors {
              message
              field
            }
          }
        }
      `

      const response = await this.graphql.mutation<{
        updateAccount: {
          account: Account
          errors?: Array<{ message: string; field?: string }>
        }
      }>(UPDATE_ACCOUNT, {
        id,
        displayName: updates.displayName,
        isHidden: updates.isHidden,
        includeInNetWorth: updates.includeInNetWorth,
        currentBalance: updates.currentBalance
      })

      if (response.updateAccount.errors && response.updateAccount.errors.length > 0) {
        const error = response.updateAccount.errors[0]
        throw new Error(`Failed to update account: ${error.message}`)
      }

      return response.updateAccount.account
    } catch (error) {
      logger.error(`Failed to update account ${id}`, error)
      throw error
    }
  }

  async deleteAccount(id: string): Promise<boolean> {
    validateAccountId(id)
    logger.debug(`Deleting account: ${id}`)

    try {
      const DELETE_ACCOUNT = `
        mutation DeleteAccount($id: ID!) {
          deleteAccount(id: $id) {
            success
            errors {
              message
            }
          }
        }
      `

      const response = await this.graphql.mutation<{
        deleteAccount: {
          success: boolean
          errors?: Array<{ message: string }>
        }
      }>(DELETE_ACCOUNT, { id })

      if (response.deleteAccount.errors && response.deleteAccount.errors.length > 0) {
        const error = response.deleteAccount.errors[0]
        throw new Error(`Failed to delete account: ${error.message}`)
      }

      return response.deleteAccount.success
    } catch (error) {
      logger.error(`Failed to delete account ${id}`, error)
      throw error
    }
  }

  async requestRefresh(accountIds?: string[]): Promise<boolean> {
    logger.debug('Requesting account refresh', { accountIds })

    try {
      const REQUEST_REFRESH = `
        mutation RequestAccountsRefresh($accountIds: [ID!]) {
          requestAccountsRefresh(accountIds: $accountIds) {
            success
            refreshId
            errors {
              message
            }
          }
        }
      `

      const response = await this.graphql.mutation<{
        requestAccountsRefresh: {
          success: boolean
          refreshId?: string
          errors?: Array<{ message: string }>
        }
      }>(REQUEST_REFRESH, { accountIds })

      if (response.requestAccountsRefresh.errors && response.requestAccountsRefresh.errors.length > 0) {
        const error = response.requestAccountsRefresh.errors[0]
        throw new Error(`Failed to request refresh: ${error.message}`)
      }

      return response.requestAccountsRefresh.success
    } catch (error) {
      logger.error('Failed to request account refresh', error)
      throw error
    }
  }

  async isRefreshComplete(refreshId?: string): Promise<boolean> {
    logger.debug('Checking refresh status', { refreshId })

    try {
      const CHECK_REFRESH = `
        query CheckAccountsRefresh($refreshId: String) {
          accountsRefreshStatus(refreshId: $refreshId) {
            isComplete
            progress
            errors {
              message
            }
          }
        }
      `

      const response = await this.graphql.query<{
        accountsRefreshStatus: {
          isComplete: boolean
          progress?: number
          errors?: Array<{ message: string }>
        }
      }>(CHECK_REFRESH, { refreshId }, { cache: false })

      return response.accountsRefreshStatus.isComplete
    } catch (error) {
      logger.error('Failed to check refresh status', error)
      return false
    }
  }
}
```

### lib/api/accounts/index.ts

```typescript
export { AccountsAPIImpl } from './AccountsAPI'
export type { AccountsAPI } from './AccountsAPI'
```

### lib/api/budgets/BudgetsAPI.ts

```typescript
import { GraphQLClient } from '../../client/graphql'
import { 
  BudgetItem,
  Goal,
  CashFlowData,
  CashFlowSummary,
  BillsData
} from '../../types'
import {
  validateDate,
  validateDateRange,
  logger
} from '../../utils'

export interface BudgetsAPI {
  // Budget management
  getBudgets(options?: BudgetOptions): Promise<BudgetData>
  setBudgetAmount(params: BudgetAmountParams): Promise<BudgetItem>

  // Goals management  
  getGoals(): Promise<Goal[]>
  createGoal(params: CreateGoalParams): Promise<CreateGoalResponse>
  updateGoal(goalId: string, updates: UpdateGoalParams): Promise<UpdateGoalResponse>
  deleteGoal(goalId: string): Promise<boolean>

  // Cash flow analysis
  getCashFlow(options?: CashFlowOptions): Promise<CashFlowData>
  getCashFlowSummary(options?: CashFlowSummaryOptions): Promise<CashFlowSummary>

  // Bills tracking
  getBills(options?: BillsOptions): Promise<BillsData>
}

// Input/Options interfaces
export interface BudgetOptions {
  startDate?: string
  endDate?: string
  categoryIds?: string[]
}

export interface BudgetData {
  budgetSystem: string
  budgetData: {
    monthlyAmountsByCategory: Array<{
      category: { id: string }
      monthlyAmounts: Array<{
        month: string
        plannedCashFlowAmount: number
        plannedSetAsideAmount: number
        actualAmount: number
        remainingAmount: number
        previousMonthRolloverAmount: number
        rolloverType: string
        cumulativeActualAmount: number
        rolloverTargetAmount: number
      }>
    }>
    monthlyAmountsByCategoryGroup: Array<{
      categoryGroup: { id: string }
      monthlyAmounts: Array<{
        month: string
        plannedCashFlowAmount: number
        plannedSetAsideAmount: number
        actualAmount: number
        remainingAmount: number
        previousMonthRolloverAmount: number
        rolloverType: string
        cumulativeActualAmount: number
        rolloverTargetAmount: number
      }>
    }>
    monthlyAmountsForFlexExpense: {
      budgetVariability: string
      monthlyAmounts: Array<{
        month: string
        plannedCashFlowAmount: number
        plannedSetAsideAmount: number
        actualAmount: number
        remainingAmount: number
        previousMonthRolloverAmount: number
        rolloverType: string
        cumulativeActualAmount: number
        rolloverTargetAmount: number
      }>
    }
    totalsByMonth: Array<{
      month: string
      totalIncome: {
        actualAmount: number
        plannedAmount: number
        previousMonthRolloverAmount: number
        remainingAmount: number
      }
      totalExpenses: {
        actualAmount: number
        plannedAmount: number
        previousMonthRolloverAmount: number
        remainingAmount: number
      }
      totalFixedExpenses: {
        actualAmount: number
        plannedAmount: number
        previousMonthRolloverAmount: number
        remainingAmount: number
      }
      totalNonMonthlyExpenses: {
        actualAmount: number
        plannedAmount: number
        previousMonthRolloverAmount: number
        remainingAmount: number
      }
      totalFlexibleExpenses: {
        actualAmount: number
        plannedAmount: number
        previousMonthRolloverAmount: number
        remainingAmount: number
      }
    }>
  }
  categoryGroups: Array<{
    id: string
    name: string
    order: number
    type: string
    budgetVariability: string
    updatedAt: string
    groupLevelBudgetingEnabled: boolean
    categories: Array<{
      id: string
      name: string
      icon: string
      order: number
      budgetVariability: string
      excludeFromBudget: boolean
      isSystemCategory: boolean
      updatedAt: string
      group: {
        id: string
        type: string
        budgetVariability: string
        groupLevelBudgetingEnabled: boolean
      }
    }>
  }>
  goalsV2: Array<{
    id: string
    name: string
    archivedAt?: string
    completedAt?: string
    priority: string
    imageStorageProvider?: string
    imageStorageProviderId?: string
    plannedContributions: Array<{
      id: string
      month: string
      amount: number
    }>
    monthlyContributionSummaries: Array<{
      month: string
      sum: number
    }>
  }>
}

export interface BudgetCategory {
  categoryId: string
  categoryName: string
  plannedAmount: number
  actualAmount: number
  remainingAmount: number
  percentSpent: number
}

export interface BudgetCategoryGroup {
  id: string
  name: string
  categories: BudgetCategory[]
}

export interface BudgetAmountParams {
  amount: number
  categoryId?: string
  categoryGroupId?: string
  timeframe?: string
  startDate?: string
  applyToFuture?: boolean
}

export interface CreateGoalParams {
  name: string
  targetAmount: number
  targetDate?: string
  description?: string
  categoryId?: string
  accountIds?: string[]
}

export interface CreateGoalResponse {
  goal: Goal
  errors?: any[]
}

export interface UpdateGoalParams {
  name?: string
  targetAmount?: number
  targetDate?: string
  description?: string
  isCompleted?: boolean
}

export interface UpdateGoalResponse {
  goal: Goal
  errors?: any[]
}

export interface CashFlowOptions {
  startDate?: string
  endDate?: string
  groupBy?: string
  limit?: number
}

export interface CashFlowSummaryOptions {
  startDate?: string
  endDate?: string
}

export interface BillsOptions {
  startDate?: string
  endDate?: string
  includeCompleted?: boolean
  limit?: number
}

export class BudgetsAPIImpl implements BudgetsAPI {
  constructor(private graphql: GraphQLClient) {}

  async getBudgets(options: BudgetOptions = {}): Promise<BudgetData> {
    const { startDate, endDate } = options

    // Use current month if no dates provided
    const now = new Date()
    const defaultStartDate = startDate || `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}-01`
    const defaultEndDate = endDate || `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}-01`

    if (startDate && endDate) {
      validateDateRange(startDate, endDate)
    }

    // FIXED: Use exact Python library query structure
    const query = `
      query Common_GetJointPlanningData($startDate: Date!, $endDate: Date!) {
        budgetSystem
        budgetData(startMonth: $startDate, endMonth: $endDate) {
          monthlyAmountsByCategory {
            category {
              id
              __typename
            }
            monthlyAmounts {
              month
              plannedCashFlowAmount
              plannedSetAsideAmount
              actualAmount
              remainingAmount
              previousMonthRolloverAmount
              rolloverType
              cumulativeActualAmount
              rolloverTargetAmount
              __typename
            }
            __typename
          }
          monthlyAmountsByCategoryGroup {
            categoryGroup {
              id
              __typename
            }
            monthlyAmounts {
              month
              plannedCashFlowAmount
              plannedSetAsideAmount
              actualAmount
              remainingAmount
              previousMonthRolloverAmount
              rolloverType
              cumulativeActualAmount
              rolloverTargetAmount
              __typename
            }
            __typename
          }
          monthlyAmountsForFlexExpense {
            budgetVariability
            monthlyAmounts {
              month
              plannedCashFlowAmount
              plannedSetAsideAmount
              actualAmount
              remainingAmount
              previousMonthRolloverAmount
              rolloverType
              cumulativeActualAmount
              rolloverTargetAmount
              __typename
            }
            __typename
          }
          totalsByMonth {
            month
            totalIncome {
              actualAmount
              plannedAmount
              previousMonthRolloverAmount
              remainingAmount
              __typename
            }
            totalExpenses {
              actualAmount
              plannedAmount
              previousMonthRolloverAmount
              remainingAmount
              __typename
            }
            totalFixedExpenses {
              actualAmount
              plannedAmount
              previousMonthRolloverAmount
              remainingAmount
              __typename
            }
            totalNonMonthlyExpenses {
              actualAmount
              plannedAmount
              previousMonthRolloverAmount
              remainingAmount
              __typename
            }
            totalFlexibleExpenses {
              actualAmount
              plannedAmount
              previousMonthRolloverAmount
              remainingAmount
              __typename
            }
            __typename
          }
          __typename
        }
        categoryGroups {
          id
          name
          order
          type
          budgetVariability
          updatedAt
          groupLevelBudgetingEnabled
          categories {
            id
            name
            icon
            order
            budgetVariability
            excludeFromBudget
            isSystemCategory
            updatedAt
            group {
              id
              type
              budgetVariability
              groupLevelBudgetingEnabled
              __typename
            }
            __typename
          }
          __typename
        }
        goalsV2 {
          id
          name
          archivedAt
          completedAt
          priority
          imageStorageProvider
          imageStorageProviderId
          plannedContributions(startMonth: $startDate, endMonth: $endDate) {
            id
            month
            amount
            __typename
          }
          monthlyContributionSummaries(startMonth: $startDate, endMonth: $endDate) {
            month
            sum
            __typename
          }
          __typename
        }
      }
    `

    const data = await this.graphql.query<BudgetData>(query, { 
      startDate: defaultStartDate, 
      endDate: defaultEndDate 
    })

    logger.debug('Retrieved budget data using Python library schema')
    return data
  }

  async setBudgetAmount(params: BudgetAmountParams): Promise<BudgetItem> {
    const {
      amount,
      categoryId,
      categoryGroupId,
      timeframe = 'month',
      startDate,
      applyToFuture = false
    } = params

    if (categoryId && categoryGroupId) {
      throw new Error('Cannot specify both categoryId and categoryGroupId')
    }

    if (!categoryId && !categoryGroupId) {
      throw new Error('Must specify either categoryId or categoryGroupId')
    }

    if (startDate) {
      validateDate(startDate)
    }

    const mutation = `
      mutation UpdateBudgetItem(
        $amount: Float!
        $categoryId: String
        $categoryGroupId: String
        $timeframe: String!
        $startDate: String
        $applyToFuture: Boolean!
      ) {
        updateBudgetItem(
          amount: $amount
          categoryId: $categoryId
          categoryGroupId: $categoryGroupId
          timeframe: $timeframe
          startDate: $startDate
          applyToFuture: $applyToFuture
        ) {
          budgetItem {
            id
            amount
            categoryId
            categoryGroupId
            timeframe
            startDate
            endDate
          }
          errors {
            field
            messages
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      updateBudgetItem: {
        budgetItem: BudgetItem
        errors: any[]
      }
    }>(mutation, { amount, categoryId, categoryGroupId, timeframe, startDate, applyToFuture })

    if (result.updateBudgetItem.errors?.length > 0) {
      throw new Error(`Budget update failed: ${result.updateBudgetItem.errors[0].messages.join(', ')}`)
    }

    logger.info('Budget amount updated successfully')
    return result.updateBudgetItem.budgetItem
  }

  async getGoals(): Promise<Goal[]> {
    const query = `
      query GetGoals {
        goals {
          id
          name
          description
          targetAmount
          currentAmount
          targetDate
          createdAt
          updatedAt
          completedAt
          progress
          category {
            id
            name
          }
          accounts {
            id
            displayName
          }
        }
      }
    `

    const data = await this.graphql.query<{
      goals: Goal[]
    }>(query)

    return data.goals
  }

  async createGoal(params: CreateGoalParams): Promise<CreateGoalResponse> {
    const { name, targetAmount, targetDate, description, categoryId, accountIds } = params

    if (name.length < 1 || name.length > 100) {
      throw new Error('Goal name must be between 1 and 100 characters')
    }

    if (description && description.length > 500) {
      throw new Error('Goal description must be 500 characters or less')
    }

    if (targetDate) {
      validateDate(targetDate)
    }

    const mutation = `
      mutation CreateGoal(
        $name: String!
        $targetAmount: Float!
        $targetDate: String
        $description: String
        $categoryId: String
        $accountIds: [String!]
      ) {
        createGoal(
          name: $name
          targetAmount: $targetAmount
          targetDate: $targetDate
          description: $description
          categoryId: $categoryId
          accountIds: $accountIds
        ) {
          goal {
            id
            name
            description
            targetAmount
            currentAmount
            targetDate
            progress
            createdAt
            category {
              id
              name
            }
            accounts {
              id
              displayName
            }
          }
          errors {
            field
            messages
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      createGoal: CreateGoalResponse
    }>(mutation, { name, targetAmount, targetDate, description, categoryId, accountIds })

    if (result.createGoal.errors && result.createGoal.errors.length > 0) {
      throw new Error(`Goal creation failed: ${result.createGoal.errors[0].messages.join(', ')}`)
    }

    logger.info('Goal created successfully:', result.createGoal.goal.id)
    return result.createGoal
  }

  async updateGoal(goalId: string, updates: UpdateGoalParams): Promise<UpdateGoalResponse> {
    if (updates.name && (updates.name.length < 1 || updates.name.length > 100)) {
      throw new Error('Goal name must be between 1 and 100 characters')
    }

    if (updates.description && updates.description.length > 500) {
      throw new Error('Goal description must be 500 characters or less')
    }

    if (updates.targetDate) {
      validateDate(updates.targetDate)
    }

    const mutation = `
      mutation UpdateGoal(
        $goalId: String!
        $name: String
        $targetAmount: Float
        $targetDate: String
        $description: String
        $isCompleted: Boolean
      ) {
        updateGoal(
          goalId: $goalId
          name: $name
          targetAmount: $targetAmount
          targetDate: $targetDate
          description: $description
          isCompleted: $isCompleted
        ) {
          goal {
            id
            name
            description
            targetAmount
            currentAmount
            targetDate
            progress
            completedAt
            updatedAt
          }
          errors {
            field
            messages
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      updateGoal: UpdateGoalResponse
    }>(mutation, { goalId, ...updates })

    if (result.updateGoal.errors && result.updateGoal.errors.length > 0) {
      throw new Error(`Goal update failed: ${result.updateGoal.errors[0].messages.join(', ')}`)
    }

    logger.info('Goal updated successfully:', goalId)
    return result.updateGoal
  }

  async deleteGoal(goalId: string): Promise<boolean> {
    const mutation = `
      mutation DeleteGoal($goalId: String!) {
        deleteGoal(goalId: $goalId) {
          deleted
          errors {
            field
            messages
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      deleteGoal: {
        deleted: boolean
        errors: any[]
      }
    }>(mutation, { goalId })

    if (result.deleteGoal.errors?.length > 0) {
      throw new Error(`Goal deletion failed: ${result.deleteGoal.errors[0].messages.join(', ')}`)
    }

    logger.info('Goal deleted successfully:', goalId)
    return result.deleteGoal.deleted
  }

  async getCashFlow(options: CashFlowOptions = {}): Promise<CashFlowData> {
    const { startDate, endDate, groupBy = 'month', limit = 100 } = options

    if (startDate && endDate) {
      validateDateRange(startDate, endDate)
    }

    const query = `
      query GetCashFlow(
        $startDate: String
        $endDate: String
        $groupBy: String!
        $limit: Int
      ) {
        cashFlow(
          startDate: $startDate
          endDate: $endDate
          groupBy: $groupBy
          limit: $limit
        ) {
          totalIncome
          totalExpenses
          netCashFlow
          periods {
            period
            income
            expenses
            netCashFlow
          }
          categories {
            categoryId
            categoryName
            totalAmount
            transactionCount
          }
        }
      }
    `

    const data = await this.graphql.query<{
      cashFlow: CashFlowData
    }>(query, { startDate, endDate, groupBy, limit })

    logger.debug('Retrieved cash flow data')
    return data.cashFlow
  }

  async getCashFlowSummary(options: CashFlowSummaryOptions = {}): Promise<CashFlowSummary> {
    const { startDate, endDate } = options

    if (startDate && endDate) {
      validateDateRange(startDate, endDate)
    }

    const query = `
      query GetCashFlowSummary($startDate: String, $endDate: String) {
        cashFlowSummary(startDate: $startDate, endDate: $endDate) {
          totalIncome
          totalExpenses
          netCashFlow
          averageMonthlyIncome
          averageMonthlyExpenses
          averageMonthlyNetCashFlow
          periodCount
        }
      }
    `

    const data = await this.graphql.query<{
      cashFlowSummary: CashFlowSummary
    }>(query, { startDate, endDate })

    return data.cashFlowSummary
  }

  async getBills(options: BillsOptions = {}): Promise<BillsData> {
    const { startDate, endDate, includeCompleted = false, limit = 100 } = options

    if (startDate && endDate) {
      validateDateRange(startDate, endDate)
    }

    const query = `
      query GetBills(
        $startDate: String
        $endDate: String
        $includeCompleted: Boolean!
        $limit: Int
      ) {
        bills(
          startDate: $startDate
          endDate: $endDate
          includeCompleted: $includeCompleted
          limit: $limit
        ) {
          totalAmount
          totalCount
          overdueBills
          upcomingBills
          bills {
            id
            merchant {
              name
            }
            amount
            dueDate
            isPaid
            isOverdue
            category {
              id
              name
            }
            account {
              id
              displayName
            }
            recurringRule {
              frequency
              nextDate
            }
          }
        }
      }
    `

    const data = await this.graphql.query<{
      bills: BillsData
    }>(query, { startDate, endDate, includeCompleted, limit })

    logger.debug('Retrieved bills data')
    return data.bills
  }
}
```

### lib/api/budgets/index.ts

```typescript
export { BudgetsAPIImpl, type BudgetsAPI } from './BudgetsAPI'
export type {
  BudgetOptions,
  BudgetData,
  BudgetCategory,
  BudgetCategoryGroup,
  BudgetAmountParams,
  CreateGoalParams,
  CreateGoalResponse,
  UpdateGoalParams,
  UpdateGoalResponse,
  CashFlowOptions,
  CashFlowSummaryOptions,
  BillsOptions
} from './BudgetsAPI'
```

### lib/api/cashflow/CashflowAPI.ts

```typescript
import { GraphQLClient } from '../../client/graphql'

export interface CashflowSummary {
  sumIncome: number
  sumExpense: number
  savings: number
  savingsRate: number
}

export interface CategoryAggregate {
  groupBy: {
    category: {
      id: string
      name: string
      group: {
        id: string
        type: string
      }
    }
  }
  summary: {
    sum: number
  }
}

export interface CategoryGroupAggregate {
  groupBy: {
    categoryGroup: {
      id: string
      name: string
      type: string
    }
  }
  summary: {
    sum: number
  }
}

export interface CashflowData {
  byCategory: CategoryAggregate[]
  byCategoryGroup: CategoryGroupAggregate[]
  summary?: {
    summary: CashflowSummary
  }
}

export interface TransactionFilter {
  search?: string
  categories?: string[]
  accounts?: string[]
  tags?: string[]
  startDate?: string
  endDate?: string
  minAmount?: number
  maxAmount?: number
}

export interface CashflowAPI {
  /**
   * Get cashflow analysis with category and category group breakdowns
   */
  getCashflow(options?: {
    startDate?: string
    endDate?: string
    filters?: TransactionFilter
  }): Promise<CashflowData>

  /**
   * Get cashflow summary with income, expenses, savings
   */
  getCashflowSummary(options?: {
    startDate?: string
    endDate?: string
    filters?: TransactionFilter
  }): Promise<CashflowSummary>
}

export class CashflowAPIImpl implements CashflowAPI {
  constructor(private graphql: GraphQLClient) {}

  private getCurrentMonthDates(): { startDate: string; endDate: string } {
    const now = new Date()
    const year = now.getFullYear()
    const month = now.getMonth() + 1
    const startDate = `${year}-${String(month).padStart(2, '0')}-01`
    const lastDay = new Date(year, month, 0).getDate()
    const endDate = `${year}-${String(month).padStart(2, '0')}-${String(lastDay).padStart(2, '0')}`
    return { startDate, endDate }
  }

  async getCashflow(options?: {
    startDate?: string
    endDate?: string
    filters?: TransactionFilter
  }): Promise<CashflowData> {
    const { startDate, endDate } = options?.startDate && options?.endDate 
      ? { startDate: options.startDate, endDate: options.endDate }
      : this.getCurrentMonthDates()

    const filters = {
      search: "",
      categories: [],
      accounts: [],
      tags: [],
      startDate,
      endDate,
      ...options?.filters
    }

    const query = `
      query Web_GetCashFlowPage($filters: TransactionFilterInput) {
        byCategory: aggregates(filters: $filters, groupBy: ["category"]) {
          groupBy {
            category {
              id
              name
              group {
                id
                type
                __typename
              }
              __typename
            }
            __typename
          }
          summary {
            sum
            __typename
          }
          __typename
        }
        byCategoryGroup: aggregates(filters: $filters, groupBy: ["categoryGroup"]) {
          groupBy {
            categoryGroup {
              id
              name
              type
              __typename
            }
            __typename
          }
          summary {
            sum
            __typename
          }
          __typename
        }
        byAccount: aggregates(filters: $filters, groupBy: ["account"]) {
          groupBy {
            account {
              id
              displayName
              __typename
            }
            __typename
          }
          summary {
            sum
            __typename
          }
          __typename
        }
        byMerchant: aggregates(filters: $filters, groupBy: ["merchant"], limit: 50) {
          groupBy {
            merchant {
              id
              name
              __typename
            }
            __typename
          }
          summary {
            sum
            __typename
          }
          __typename
        }
        byMonth: aggregates(filters: $filters, groupBy: ["month"]) {
          groupBy {
            month {
              date
              __typename
            }
            __typename
          }
          summary {
            sum
            count
            __typename
          }
          __typename
        }
      }
    `

    return await this.graphql.query<CashflowData>(query, { filters })
  }

  async getCashflowSummary(options?: {
    startDate?: string
    endDate?: string
    filters?: TransactionFilter
  }): Promise<CashflowSummary> {
    const { startDate, endDate } = options?.startDate && options?.endDate 
      ? { startDate: options.startDate, endDate: options.endDate }
      : this.getCurrentMonthDates()

    const filters = {
      search: "",
      categories: [],
      accounts: [],
      tags: [],
      startDate,
      endDate,
      ...options?.filters
    }

    const query = `
      query Web_GetCashFlowPage($filters: TransactionFilterInput) {
        summary: aggregates(filters: $filters, fillEmptyValues: true) {
          summary {
            sumIncome
            sumExpense
            savings
            savingsRate
            __typename
          }
          __typename
        }
      }
    `

    const result = await this.graphql.query<{
      summary: Array<{
        summary: CashflowSummary
      }>
    }>(query, { filters })

    // FIXED: Handle array response structure from actual API
    return result.summary[0].summary
  }
}
```

### lib/api/cashflow/index.ts

```typescript
export * from './CashflowAPI'
```

### lib/api/categories/CategoriesAPI.ts

```typescript
import { GraphQLClient } from '../../client/graphql'
import {
  TransactionCategory,
  CategoryGroup,
  TransactionTag,
  CreateCategoryInput,
  UpdateCategoryInput,
  CreateTagInput,
  BulkDeleteResult
} from '../../types'
import { validateRequired, logger } from '../../utils'

export interface CategoriesAPI {
  // Category management
  getCategories(): Promise<TransactionCategory[]>
  getCategoryById(categoryId: string): Promise<TransactionCategory>
  createCategory(data: CreateCategoryInput): Promise<TransactionCategory>
  updateCategory(categoryId: string, data: UpdateCategoryInput): Promise<TransactionCategory>
  deleteCategory(categoryId: string): Promise<boolean>
  deleteCategories(categoryIds: string[]): Promise<BulkDeleteResult>

  // Category groups
  getCategoryGroups(): Promise<CategoryGroup[]>
  getCategoryGroupById(groupId: string): Promise<CategoryGroup>

  // Tags management
  getTags(): Promise<TransactionTag[]>
  getTagById(tagId: string): Promise<TransactionTag>
  createTag(data: CreateTagInput): Promise<TransactionTag>
  updateTag(tagId: string, data: Partial<CreateTagInput>): Promise<TransactionTag>
  deleteTag(tagId: string): Promise<boolean>

  // Transaction tagging
  setTransactionTags(transactionId: string, tagIds: string[]): Promise<boolean>
  addTagToTransaction(transactionId: string, tagId: string): Promise<boolean>
  removeTagFromTransaction(transactionId: string, tagId: string): Promise<boolean>
}

export class CategoriesAPIImpl implements CategoriesAPI {
  constructor(private graphql: GraphQLClient) {}

  // Category management methods
  async getCategories(): Promise<TransactionCategory[]> {
    logger.debug('Fetching all transaction categories')
    
    // FIXED: Use exact working query from MonarchMoney web app
    const query = `
      query GetCategories {
        categories {
          ...CategoryFields
          __typename
        }
      }

      fragment CategoryFields on Category {
        id
        order
        name
        icon
        systemCategory
        isSystemCategory
        isDisabled
        group {
          id
          name
          type
          __typename
        }
        __typename
      }
    `

    const result = await this.graphql.query<{
      categories: TransactionCategory[]
    }>(query)

    logger.debug(`Retrieved ${result.categories.length} categories using web app schema`)
    return result.categories || []
  }

  async getCategoryById(categoryId: string): Promise<TransactionCategory> {
    validateRequired({ categoryId })
    logger.debug(`Fetching category by ID: ${categoryId}`)

    const query = `
      query GetTransactionCategory($categoryId: ID!) {
        transactionCategory(id: $categoryId) {
          id
          name
          displayName
          shortName
          color
          icon
          order
          isDefault
          isDisabled
          isSystemCategory
          groupId
          group {
            id
            name
            displayName
            color
            icon
            order
          }
          parentCategoryId
          parentCategory {
            id
            name
            displayName
          }
          childCategories {
            id
            name
            displayName
            color
            icon
          }
          createdAt
          updatedAt
        }
      }
    `

    const result = await this.graphql.query<{
      transactionCategory: TransactionCategory
    }>(query, { categoryId })

    if (!result.transactionCategory) {
      throw new Error(`Category not found: ${categoryId}`)
    }

    return result.transactionCategory
  }

  async createCategory(data: CreateCategoryInput): Promise<TransactionCategory> {
    validateRequired({ name: data.name })
    logger.debug(`Creating transaction category: ${data.name}`)

    const mutation = `
      mutation CreateTransactionCategory($input: CreateTransactionCategoryInput!) {
        createTransactionCategory(input: $input) {
          category {
            id
            name
            displayName
            shortName
            color
            icon
            order
            isDefault
            isDisabled
            isSystemCategory
            groupId
            parentCategoryId
            createdAt
            updatedAt
          }
          errors {
            field
            message
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      createTransactionCategory: {
        category: TransactionCategory
        errors: Array<{ field: string; message: string }>
      }
    }>(mutation, { input: data })

    if (result.createTransactionCategory.errors?.length > 0) {
      const errorMessages = result.createTransactionCategory.errors.map(e => e.message).join(', ')
      throw new Error(`Failed to create category: ${errorMessages}`)
    }

    return result.createTransactionCategory.category
  }

  async updateCategory(categoryId: string, data: UpdateCategoryInput): Promise<TransactionCategory> {
    validateRequired({ categoryId })
    logger.debug(`Updating category: ${categoryId}`)

    const mutation = `
      mutation UpdateTransactionCategory($categoryId: ID!, $input: UpdateTransactionCategoryInput!) {
        updateTransactionCategory(id: $categoryId, input: $input) {
          category {
            id
            name
            displayName
            shortName
            color
            icon
            order
            isDefault
            isDisabled
            isSystemCategory
            groupId
            parentCategoryId
            createdAt
            updatedAt
          }
          errors {
            field
            message
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      updateTransactionCategory: {
        category: TransactionCategory
        errors: Array<{ field: string; message: string }>
      }
    }>(mutation, { categoryId, input: data })

    if (result.updateTransactionCategory.errors?.length > 0) {
      const errorMessages = result.updateTransactionCategory.errors.map(e => e.message).join(', ')
      throw new Error(`Failed to update category: ${errorMessages}`)
    }

    return result.updateTransactionCategory.category
  }

  async deleteCategory(categoryId: string): Promise<boolean> {
    validateRequired({ categoryId })
    logger.debug(`Deleting category: ${categoryId}`)

    const mutation = `
      mutation DeleteTransactionCategory($categoryId: ID!) {
        deleteTransactionCategory(id: $categoryId) {
          success
          errors {
            field
            message
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      deleteTransactionCategory: {
        success: boolean
        errors: Array<{ field: string; message: string }>
      }
    }>(mutation, { categoryId })

    if (result.deleteTransactionCategory.errors?.length > 0) {
      const errorMessages = result.deleteTransactionCategory.errors.map(e => e.message).join(', ')
      throw new Error(`Failed to delete category: ${errorMessages}`)
    }

    return result.deleteTransactionCategory.success
  }

  async deleteCategories(categoryIds: string[]): Promise<BulkDeleteResult> {
    validateRequired({ categoryIds })
    logger.debug(`Bulk deleting ${categoryIds.length} categories`)

    const mutation = `
      mutation DeleteTransactionCategories($categoryIds: [ID!]!) {
        deleteTransactionCategories(ids: $categoryIds) {
          deletedCount
          failedCount
          errors {
            id
            message
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      deleteTransactionCategories: BulkDeleteResult
    }>(mutation, { categoryIds })

    return result.deleteTransactionCategories
  }

  // Category groups methods
  async getCategoryGroups(): Promise<CategoryGroup[]> {
    logger.debug('Fetching all category groups')
    
    const query = `
      query GetTransactionCategoryGroups {
        transactionCategoryGroups {
          id
          name
          displayName
          color
          icon
          order
          isDefault
          categories {
            id
            name
            displayName
            color
            icon
          }
          createdAt
          updatedAt
        }
      }
    `

    const result = await this.graphql.query<{
      transactionCategoryGroups: CategoryGroup[]
    }>(query)

    return result.transactionCategoryGroups || []
  }

  async getCategoryGroupById(groupId: string): Promise<CategoryGroup> {
    validateRequired({ groupId })
    logger.debug(`Fetching category group by ID: ${groupId}`)

    const query = `
      query GetTransactionCategoryGroup($groupId: ID!) {
        transactionCategoryGroup(id: $groupId) {
          id
          name
          displayName
          color
          icon
          order
          isDefault
          categories {
            id
            name
            displayName
            color
            icon
            order
          }
          createdAt
          updatedAt
        }
      }
    `

    const result = await this.graphql.query<{
      transactionCategoryGroup: CategoryGroup
    }>(query, { groupId })

    if (!result.transactionCategoryGroup) {
      throw new Error(`Category group not found: ${groupId}`)
    }

    return result.transactionCategoryGroup
  }

  // Tags management methods
  async getTags(): Promise<TransactionTag[]> {
    logger.debug('Fetching all transaction tags')
    
    const query = `
      query GetTransactionTags {
        transactionTags {
          id
          name
          color
          order
          isDefault
          createdAt
          updatedAt
        }
      }
    `

    const result = await this.graphql.query<{
      transactionTags: TransactionTag[]
    }>(query)

    return result.transactionTags || []
  }

  async getTagById(tagId: string): Promise<TransactionTag> {
    validateRequired({ tagId })
    logger.debug(`Fetching tag by ID: ${tagId}`)

    const query = `
      query GetTransactionTag($tagId: ID!) {
        transactionTag(id: $tagId) {
          id
          name
          color
          order
          isDefault
          createdAt
          updatedAt
        }
      }
    `

    const result = await this.graphql.query<{
      transactionTag: TransactionTag
    }>(query, { tagId })

    if (!result.transactionTag) {
      throw new Error(`Tag not found: ${tagId}`)
    }

    return result.transactionTag
  }

  async createTag(data: CreateTagInput): Promise<TransactionTag> {
    validateRequired({ name: data.name })
    logger.debug(`Creating transaction tag: ${data.name}`)

    const mutation = `
      mutation CreateTransactionTag($input: CreateTransactionTagInput!) {
        createTransactionTag(input: $input) {
          tag {
            id
            name
            color
            order
            isDefault
            createdAt
            updatedAt
          }
          errors {
            field
            message
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      createTransactionTag: {
        tag: TransactionTag
        errors: Array<{ field: string; message: string }>
      }
    }>(mutation, { input: data })

    if (result.createTransactionTag.errors?.length > 0) {
      const errorMessages = result.createTransactionTag.errors.map(e => e.message).join(', ')
      throw new Error(`Failed to create tag: ${errorMessages}`)
    }

    return result.createTransactionTag.tag
  }

  async updateTag(tagId: string, data: Partial<CreateTagInput>): Promise<TransactionTag> {
    validateRequired({ tagId })
    logger.debug(`Updating tag: ${tagId}`)

    const mutation = `
      mutation UpdateTransactionTag($tagId: ID!, $input: UpdateTransactionTagInput!) {
        updateTransactionTag(id: $tagId, input: $input) {
          tag {
            id
            name
            color
            order
            isDefault
            createdAt
            updatedAt
          }
          errors {
            field
            message
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      updateTransactionTag: {
        tag: TransactionTag
        errors: Array<{ field: string; message: string }>
      }
    }>(mutation, { tagId, input: data })

    if (result.updateTransactionTag.errors?.length > 0) {
      const errorMessages = result.updateTransactionTag.errors.map(e => e.message).join(', ')
      throw new Error(`Failed to update tag: ${errorMessages}`)
    }

    return result.updateTransactionTag.tag
  }

  async deleteTag(tagId: string): Promise<boolean> {
    validateRequired({ tagId })
    logger.debug(`Deleting tag: ${tagId}`)

    const mutation = `
      mutation DeleteTransactionTag($tagId: ID!) {
        deleteTransactionTag(id: $tagId) {
          success
          errors {
            field
            message
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      deleteTransactionTag: {
        success: boolean
        errors: Array<{ field: string; message: string }>
      }
    }>(mutation, { tagId })

    if (result.deleteTransactionTag.errors?.length > 0) {
      const errorMessages = result.deleteTransactionTag.errors.map(e => e.message).join(', ')
      throw new Error(`Failed to delete tag: ${errorMessages}`)
    }

    return result.deleteTransactionTag.success
  }

  // Transaction tagging methods
  async setTransactionTags(transactionId: string, tagIds: string[]): Promise<boolean> {
    validateRequired({ transactionId, tagIds })
    logger.debug(`Setting tags for transaction ${transactionId}: ${tagIds.join(', ')}`)

    const mutation = `
      mutation SetTransactionTags($transactionId: ID!, $tagIds: [ID!]!) {
        setTransactionTags(transactionId: $transactionId, tagIds: $tagIds) {
          success
          errors {
            field
            message
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      setTransactionTags: {
        success: boolean
        errors: Array<{ field: string; message: string }>
      }
    }>(mutation, { transactionId, tagIds })

    if (result.setTransactionTags.errors?.length > 0) {
      const errorMessages = result.setTransactionTags.errors.map(e => e.message).join(', ')
      throw new Error(`Failed to set transaction tags: ${errorMessages}`)
    }

    return result.setTransactionTags.success
  }

  async addTagToTransaction(transactionId: string, tagId: string): Promise<boolean> {
    validateRequired({ transactionId, tagId })
    logger.debug(`Adding tag ${tagId} to transaction ${transactionId}`)

    const mutation = `
      mutation AddTagToTransaction($transactionId: ID!, $tagId: ID!) {
        addTagToTransaction(transactionId: $transactionId, tagId: $tagId) {
          success
          errors {
            field
            message
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      addTagToTransaction: {
        success: boolean
        errors: Array<{ field: string; message: string }>
      }
    }>(mutation, { transactionId, tagId })

    if (result.addTagToTransaction.errors?.length > 0) {
      const errorMessages = result.addTagToTransaction.errors.map(e => e.message).join(', ')
      throw new Error(`Failed to add tag to transaction: ${errorMessages}`)
    }

    return result.addTagToTransaction.success
  }

  async removeTagFromTransaction(transactionId: string, tagId: string): Promise<boolean> {
    validateRequired({ transactionId, tagId })
    logger.debug(`Removing tag ${tagId} from transaction ${transactionId}`)

    const mutation = `
      mutation RemoveTagFromTransaction($transactionId: ID!, $tagId: ID!) {
        removeTagFromTransaction(transactionId: $transactionId, tagId: $tagId) {
          success
          errors {
            field
            message
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      removeTagFromTransaction: {
        success: boolean
        errors: Array<{ field: string; message: string }>
      }
    }>(mutation, { transactionId, tagId })

    if (result.removeTagFromTransaction.errors?.length > 0) {
      const errorMessages = result.removeTagFromTransaction.errors.map(e => e.message).join(', ')
      throw new Error(`Failed to remove tag from transaction: ${errorMessages}`)
    }

    return result.removeTagFromTransaction.success
  }
}
```

### lib/api/categories/index.ts

```typescript
// Categories API Module
export * from './CategoriesAPI'
```

### lib/api/index.ts

```typescript
// API Module Exports
export * from './accounts'
export * from './transactions'
export * from './budgets'
export * from './categories'
export * from './cashflow'
export * from './recurring'
export * from './institutions'
export * from './insights'
```

### lib/api/insights/InsightsAPI.ts

```typescript
import { GraphQLClient } from '../../client/graphql'

export interface Insight {
  id: string
  type: string
  title: string
  description: string
  category: string
  priority: number
  actionRequired: boolean
  createdAt: string
  dismissedAt?: string
  metadata?: Record<string, any>
}

export interface NetWorthHistoryPoint {
  date: string
  netWorth: number
  assets: number
  liabilities: number
}

export interface CreditScore {
  score?: number
  provider?: string
  lastUpdated?: string
  history?: Array<{
    date: string
    score: number
  }>
  factors?: Array<{
    category: string
    impact: string
    description: string
  }>
}

export interface Notification {
  id: string
  type: string
  title: string
  message: string
  priority: string
  isRead: boolean
  createdAt: string
  actionUrl?: string
}

export interface SubscriptionDetails {
  planType: string
  status: string
  billingCycle: string
  nextBillingDate?: string
  price: number
  features: string[]
}

export interface InsightsAPI {
  /**
   * Get financial insights and recommendations
   */
  getInsights(options?: {
    startDate?: string
    endDate?: string
    insightTypes?: string[]
  }): Promise<Insight[]>

  /**
   * Get net worth history over time
   */
  getNetWorthHistory(options?: {
    startDate?: string
    endDate?: string
  }): Promise<NetWorthHistoryPoint[]>

  /**
   * Get credit score monitoring data
   */
  getCreditScore(options?: {
    includeHistory?: boolean
  }): Promise<CreditScore>

  /**
   * Get account notifications and alerts
   */
  getNotifications(): Promise<Notification[]>

  /**
   * Get subscription details and plan information
   */
  getSubscriptionDetails(): Promise<SubscriptionDetails>

  /**
   * Dismiss an insight
   */
  dismissInsight(insightId: string): Promise<boolean>
}

export class InsightsAPIImpl implements InsightsAPI {
  constructor(private graphql: GraphQLClient) {}

  async getInsights(options?: {
    startDate?: string
    endDate?: string
    insightTypes?: string[]
  }): Promise<Insight[]> {
    const variables: Record<string, any> = {}
    
    if (options?.startDate) variables.startDate = options.startDate
    if (options?.endDate) variables.endDate = options.endDate
    if (options?.insightTypes) variables.insightTypes = options.insightTypes

    const query = `
      query GetInsights(
        $startDate: String,
        $endDate: String,
        $insightTypes: [String]
      ) {
        insights(
          startDate: $startDate,
          endDate: $endDate,
          insightTypes: $insightTypes
        ) {
          id
          type
          title
          description
          priority
          category
          actionRequired
          createdAt
          dismissedAt
          metadata
          __typename
        }
      }
    `

    const result = await this.graphql.query<{ insights: Insight[] }>(query, variables)
    return result.insights
  }

  async getNetWorthHistory(options?: {
    startDate?: string
    endDate?: string
  }): Promise<NetWorthHistoryPoint[]> {
    // Default to last 12 months if no dates provided
    const endDate = options?.endDate || new Date().toISOString().split('T')[0]
    const startDate = options?.startDate || new Date(Date.now() - 365 * 24 * 60 * 60 * 1000).toISOString().split('T')[0]

    const variables = { startDate, endDate }

    const query = `
      query GetNetWorthHistory($startDate: Date!, $endDate: Date!) {
        netWorthHistory(startDate: $startDate, endDate: $endDate) {
          date
          netWorth
          assets
          liabilities
          __typename
        }
      }
    `

    const result = await this.graphql.query<{
      netWorthHistory: NetWorthHistoryPoint[]
    }>(query, variables)

    return result.netWorthHistory
  }

  async getCreditScore(options?: {
    includeHistory?: boolean
  }): Promise<CreditScore> {
    const variables = {
      includeHistory: options?.includeHistory ?? true
    }

    const query = `
      query Common_GetSpinwheelCreditScoreSnapshots($includeHistory: Boolean!) {
        spinwheelCreditScoreSnapshots(includeHistory: $includeHistory) {
          score
          provider
          lastUpdated
          history {
            date
            score
            __typename
          }
          factors {
            category
            impact
            description
            __typename
          }
          __typename
        }
      }
    `

    try {
      const result = await this.graphql.query<{
        spinwheelCreditScoreSnapshots: CreditScore
      }>(query, variables)

      return result.spinwheelCreditScoreSnapshots
    } catch (error) {
      // Return empty credit score data if the service is not available
      return {
        score: undefined,
        provider: undefined,
        lastUpdated: undefined,
        history: [],
        factors: []
      }
    }
  }

  async getNotifications(): Promise<Notification[]> {
    const query = `
      query GetNotifications {
        notifications {
          id
          type
          title
          message
          priority
          isRead
          createdAt
          actionUrl
          __typename
        }
      }
    `

    const result = await this.graphql.query<{ notifications: Notification[] }>(query)
    return result.notifications
  }

  async getSubscriptionDetails(): Promise<SubscriptionDetails> {
    const query = `
      query Common_GetSubscriptionDetails {
        subscriptionDetails {
          planType
          status
          billingCycle
          nextBillingDate
          price
          features
          __typename
        }
      }
    `

    const result = await this.graphql.query<{
      subscriptionDetails: SubscriptionDetails
    }>(query)

    return result.subscriptionDetails
  }

  async dismissInsight(insightId: string): Promise<boolean> {
    const variables = { insightId }

    const mutation = `
      mutation DismissInsight($insightId: ID!) {
        dismissInsight(insightId: $insightId) {
          success
          errors {
            message
            field
            __typename
          }
          __typename
        }
      }
    `

    try {
      const result = await this.graphql.mutation<{
        dismissInsight: {
          success: boolean
          errors?: Array<{ message: string; field?: string }>
        }
      }>(mutation, variables)

      return result.dismissInsight.success
    } catch (error) {
      console.error('Failed to dismiss insight:', error)
      return false
    }
  }
}
```

### lib/api/insights/index.ts

```typescript
export * from './InsightsAPI'
```

### lib/api/institutions/InstitutionsAPI.ts

```typescript
import { GraphQLClient } from '../../client/graphql'

export interface Institution {
  id: string
  name: string
  url?: string
  logoUrl?: string
  primaryColor?: string
}

export interface Credential {
  id: string
  updateRequired: boolean
  disconnectedFromDataProviderAt?: string
  displayLastUpdatedAt?: string
  dataProvider: string
  institution: {
    id: string
    name: string
    url: string
  } | null
}

export interface InstitutionSettings {
  credentials: Credential[]
  accounts: Array<{
    id: string
    displayName: string
    subtype?: {
      display: string
    }
    mask?: string
    credential: {
      id: string
    }
    deletedAt?: string
  }>
  subscription: {
    isOnFreeTrial: boolean
    hasPremiumEntitlement: boolean
  }
}

export interface InstitutionsAPI {
  /**
   * Get all available financial institutions
   */
  getInstitutions(): Promise<Institution[]>

  /**
   * Get detailed institution settings including credentials and linked accounts
   */
  getInstitutionSettings(): Promise<InstitutionSettings>
}

export class InstitutionsAPIImpl implements InstitutionsAPI {
  constructor(private graphql: GraphQLClient) {}

  async getInstitutions(): Promise<Institution[]> {
    // FIXED: Since 'institutions' field doesn't exist, extract from credentials
    // Handle case where user has no institution data gracefully
    const query = `
      query {
        credentials {
          id
          institution {
            id
            name
            url
            __typename
          }
          __typename
        }
      }
    `

    const result = await this.graphql.query<{ 
      credentials: Array<{ 
        institution: Institution | null
      }> 
    }>(query)
    
    // Extract unique institutions from credentials (handle null institutions)
    const institutionsMap = new Map<string, Institution>()
    result.credentials.forEach(cred => {
      if (cred.institution && cred.institution.id) {
        institutionsMap.set(cred.institution.id, cred.institution)
      }
    })
    
    return Array.from(institutionsMap.values())
  }

  async getInstitutionSettings(): Promise<InstitutionSettings> {
    // FIXED: Use exact Python fragment structure
    const query = `
      query Web_GetInstitutionSettings {
        credentials {
          id
          updateRequired
          disconnectedFromDataProviderAt
          displayLastUpdatedAt
          dataProvider
          institution {
            id
            name
            url
            __typename
          }
          __typename
        }
        accounts(filters: {includeDeleted: true}) {
          id
          displayName
          subtype {
            display
            __typename
          }
          mask
          credential {
            id
            __typename
          }
          deletedAt
          __typename
        }
        subscription {
          isOnFreeTrial
          hasPremiumEntitlement
          __typename
        }
      }
    `

    const result = await this.graphql.query<InstitutionSettings>(query)
    return result
  }
}
```

### lib/api/institutions/index.ts

```typescript
export * from './InstitutionsAPI'
```

### lib/api/recurring/RecurringAPI.ts

```typescript
import { GraphQLClient } from '../../client/graphql'

export interface RecurringTransactionStream {
  id: string
  reviewStatus: string
  frequency: string
  amount: number
  baseDate?: string
  dayOfTheMonth?: number
  isApproximate: boolean
  name: string
  logoUrl?: string
  recurringType: string
  isActive: boolean
  merchant: {
    id: string
    name: string
    logoUrl?: string
  }
  creditReportLiabilityAccount?: {
    id: string
    account: {
      id: string
      displayName: string
    }
  }
  category: {
    id: string
    name: string
  }
  account: {
    id: string
    displayName: string
  }
}

export interface RecurringTransactionItem {
  stream: RecurringTransactionStream
  date: string
  isPast: boolean
  transactionId?: string
  amount: number
  amountDiff?: number
  category: {
    id: string
    name: string
  }
  account: {
    id: string
    displayName: string
  }
}

export interface RecurringTransactionFilter {
  accounts?: string[]
  categories?: string[]
  merchants?: string[]
}

export interface RecurringAPI {
  /**
   * Get all recurring transaction streams
   */
  getRecurringStreams(options?: {
    includeLiabilities?: boolean
    includePending?: boolean
    filters?: RecurringTransactionFilter
  }): Promise<{ stream: RecurringTransactionStream }[]>

  /**
   * Get upcoming recurring transaction items for a date range
   */
  getUpcomingRecurringItems(options: {
    startDate: string
    endDate: string
    filters?: RecurringTransactionFilter
  }): Promise<RecurringTransactionItem[]>

  /**
   * Mark a recurring stream as not recurring (disable it)
   */
  markStreamAsNotRecurring(streamId: string): Promise<boolean>
}

export class RecurringAPIImpl implements RecurringAPI {
  constructor(private graphql: GraphQLClient) {}

  async getRecurringStreams(options?: {
    includeLiabilities?: boolean
    includePending?: boolean
    filters?: RecurringTransactionFilter
  }): Promise<{ stream: RecurringTransactionStream }[]> {
    const variables = {
      includeLiabilities: options?.includeLiabilities ?? true
    }

    // FIXED: Use exact working query from MonarchMoney web app
    const query = `
      query Common_GetRecurringStreams($includeLiabilities: Boolean) {
        recurringTransactionStreams(
          includePending: true
          includeLiabilities: $includeLiabilities
        ) {
          stream {
            id
            reviewStatus
            frequency
            amount
            baseDate
            dayOfTheMonth
            isApproximate
            name
            logoUrl
            recurringType
            merchant {
              id
              __typename
            }
            creditReportLiabilityAccount {
              id
              account {
                id
                __typename
              }
              lastStatement {
                id
                dueDate
                __typename
              }
              __typename
            }
            __typename
          }
          __typename
        }
      }
    `

    const result = await this.graphql.query<{
      recurringTransactionStreams: { stream: RecurringTransactionStream }[]
    }>(query, variables)

    return result.recurringTransactionStreams
  }

  async getUpcomingRecurringItems(options: {
    startDate: string
    endDate: string
    filters?: RecurringTransactionFilter
  }): Promise<RecurringTransactionItem[]> {
    const variables = {
      startDate: options.startDate,
      endDate: options.endDate,
      filters: options.filters || {}
    }

    const query = `
      query Web_GetUpcomingRecurringTransactionItems(
        $startDate: Date!, 
        $endDate: Date!, 
        $filters: RecurringTransactionFilter
      ) {
        recurringTransactionItems(
          startDate: $startDate
          endDate: $endDate
          filters: $filters
        ) {
          stream {
            id
            frequency
            amount
            isApproximate
            merchant {
              id
              name
              logoUrl
              __typename
            }
            __typename
          }
          date
          isPast
          transactionId
          amount
          amountDiff
          category {
            id
            name
            __typename
          }
          account {
            id
            displayName
            __typename
          }
          __typename
        }
      }
    `

    const result = await this.graphql.query<{
      recurringTransactionItems: RecurringTransactionItem[]
    }>(query, variables)

    return result.recurringTransactionItems
  }

  async markStreamAsNotRecurring(streamId: string): Promise<boolean> {
    const variables = { streamId }

    const mutation = `
      mutation Common_MarkAsNotRecurring($streamId: ID!) {
        markStreamAsNotRecurring(streamId: $streamId) {
          success
          errors {
            message
            field
            __typename
          }
          __typename
        }
      }
    `

    try {
      const result = await this.graphql.mutation<{
        markStreamAsNotRecurring: {
          success: boolean
          errors?: Array<{ message: string; field?: string }>
        }
      }>(mutation, variables)

      return result.markStreamAsNotRecurring.success
    } catch (error) {
      console.error('Failed to mark stream as not recurring:', error)
      return false
    }
  }
}
```

### lib/api/recurring/index.ts

```typescript
export * from './RecurringAPI'
```

### lib/api/transactions/TransactionsAPI.ts

```typescript
import { GraphQLClient } from '../../client/graphql'
import {
  Transaction,
  TransactionDetails,
  TransactionSummary,
  TransactionRule,
  TransactionTag,
  TransactionCategory,
  CategoryGroup,
  Merchant,
  RecurringTransaction,
  BulkUpdateResult,
  PaginatedTransactions
} from '../../types'
import {
  validateTransactionId,
  validateDateRange,
  logger
} from '../../utils'

export interface TransactionsAPI {
  // Core CRUD operations
  getTransactions(options?: GetTransactionsOptions): Promise<PaginatedTransactions>
  getTransactionDetails(transactionId: string): Promise<TransactionDetails>
  createTransaction(data: CreateTransactionInput): Promise<Transaction>
  updateTransaction(transactionId: string, data: UpdateTransactionInput): Promise<Transaction>
  deleteTransaction(transactionId: string): Promise<boolean>

  // Summary and aggregation
  getTransactionsSummary(): Promise<TransactionSummary>
  getTransactionsSummaryCard(): Promise<any>

  // Transaction splits
  getTransactionSplits(transactionId: string): Promise<any>
  updateTransactionSplits(transactionId: string, splits: TransactionSplit[]): Promise<Transaction>

  // Bulk operations
  bulkUpdateNotes(updates: NoteUpdate[]): Promise<BulkNoteUpdateResult>

  // Transaction rules
  getTransactionRules(): Promise<TransactionRule[]>
  createTransactionRule(data: CreateTransactionRuleInput): Promise<TransactionRule>
  updateTransactionRule(ruleId: string, data: UpdateTransactionRuleInput): Promise<TransactionRule>
  deleteTransactionRule(ruleId: string): Promise<boolean>
  deleteAllTransactionRules(): Promise<boolean>
  previewTransactionRule(conditions: RuleCondition[], actions: RuleAction[]): Promise<any>

  // Categories
  getTransactionCategories(): Promise<TransactionCategory[]>
  createTransactionCategory(data: CreateTransactionCategoryInput): Promise<TransactionCategory>
  updateTransactionCategory(categoryId: string, data: UpdateTransactionCategoryInput): Promise<TransactionCategory>
  deleteTransactionCategory(categoryId: string): Promise<boolean>
  getTransactionCategoryGroups(): Promise<CategoryGroup[]>
  getCategoryDetails(categoryId: string): Promise<any>

  // Tags
  getTransactionTags(): Promise<TransactionTag[]>
  createTransactionTag(data: CreateTransactionTagInput): Promise<TransactionTag>
  setTransactionTags(transactionId: string, tagIds: string[]): Promise<Transaction>

  // Merchants
  getMerchants(options?: GetMerchantsOptions): Promise<Merchant[]>
  getMerchantDetails(merchantId: string): Promise<any>
  getEditMerchant(merchantId: string): Promise<any>

  // Recurring transactions
  getRecurringTransactions(options?: GetRecurringTransactionsOptions): Promise<RecurringTransaction[]>
  getRecurringStreams(options?: GetRecurringStreamsOptions): Promise<any[]>
  getAggregatedRecurringItems(options: GetAggregatedRecurringItemsOptions): Promise<any>
  getAllRecurringTransactionItems(options?: GetAllRecurringTransactionItemsOptions): Promise<any[]>
  reviewRecurringStream(streamId: string, reviewStatus: string): Promise<any>
  markStreamAsNotRecurring(streamId: string): Promise<boolean>
  getRecurringMerchantSearchStatus(): Promise<any>

  // Bulk operations
  bulkUpdateTransactions(data: BulkUpdateTransactionsInput): Promise<BulkUpdateResult>
  bulkHideTransactions(transactionIds: string[], filters?: any): Promise<BulkUpdateResult>
  bulkUnhideTransactions(transactionIds: string[], filters?: any): Promise<BulkUpdateResult>
  getHiddenTransactions(options?: GetHiddenTransactionsOptions): Promise<PaginatedTransactions>
}

// Input/Options interfaces
export interface GetTransactionsOptions {
  limit?: number
  offset?: number
  startDate?: string
  endDate?: string
  categoryIds?: string[]
  accountIds?: string[]
  tagIds?: string[]
  merchantIds?: string[]
  search?: string
  isCredit?: boolean
  absAmountRange?: [number?, number?]
}

export interface CreateTransactionInput {
  accountId: string
  /** Preferred field name (matches Monarch API) */
  merchantName?: string
  /** Deprecated: use merchantName */
  merchant?: string
  amount: number
  date: string
  categoryId?: string
  notes?: string
  /** Maps to shouldUpdateBalance in the API (default: true) */
  updateBalance?: boolean
  /** Optional owner user id (null = default owner) */
  ownerUserId?: string | null
}

export interface UpdateTransactionInput {
  /** Preferred field name (matches Monarch API) */
  merchantName?: string
  /** Deprecated: use merchantName */
  merchant?: string
  amount?: number
  date?: string
  categoryId?: string
  notes?: string
  hideFromReports?: boolean
  isHidden?: boolean
  tagIds?: string[]
}

/**
 * Transaction split configuration
 * Used when splitting transactions into multiple categories
 */
export interface TransactionSplit {
  merchantName: string
  amount: number
  categoryId: string
  notes?: string
  hideFromReports?: boolean
}

/**
 * Note update for bulk operations
 */
export interface NoteUpdate {
  transactionId: string
  notes: string
}

/**
 * Result from bulk note updates
 */
export interface BulkNoteUpdateResult {
  successful: number
  failed: number
  errors: Array<{ transactionId: string; error: string }>
}

export interface CreateTransactionRuleInput {
  name: string
  conditions: RuleCondition[]
  actions: RuleAction[]
  priority?: number
}

export interface UpdateTransactionRuleInput {
  name?: string
  conditions?: RuleCondition[]
  actions?: RuleAction[]
  priority?: number
  isEnabled?: boolean
}

export interface RuleCondition {
  field: string
  operator: string
  value: any
}

export interface RuleAction {
  type: string
  value: any
}

export interface CreateTransactionCategoryInput {
  name: string
  groupId: string
  icon?: string
  color?: string
}

export interface UpdateTransactionCategoryInput {
  name?: string
  icon?: string
  color?: string
}

export interface CreateTransactionTagInput {
  name: string
  color: string
}

export interface GetMerchantsOptions {
  search?: string
  limit?: number
}

export interface GetRecurringTransactionsOptions {
  startDate?: string
  endDate?: string
}

export interface GetRecurringStreamsOptions {
  includeLiabilities?: boolean
  includePending?: boolean
  filters?: any
}

export interface GetAggregatedRecurringItemsOptions {
  startDate: string
  endDate: string
  groupBy?: string
  filters?: any
}

export interface GetAllRecurringTransactionItemsOptions {
  filters?: any
  includeLiabilities?: boolean
}

export interface BulkUpdateTransactionsInput {
  transactionIds: string[]
  updates: Record<string, any>
  excludedTransactionIds?: string[]
  allSelected?: boolean
  filters?: any
}

export interface GetHiddenTransactionsOptions {
  limit?: number
  offset?: number
  orderBy?: string
}

export class TransactionsAPIImpl implements TransactionsAPI {
  constructor(private graphql: GraphQLClient) {}

  async getTransactions(options: GetTransactionsOptions = {}): Promise<PaginatedTransactions> {
    const {
      limit = 100,
      offset = 0,
      startDate,
      endDate,
      categoryIds,
      accountIds,
      tagIds,
      merchantIds,
      search,
      isCredit,
      absAmountRange
    } = options

    if (startDate && endDate) {
      validateDateRange(startDate, endDate)
    }

    // Build filters object for web app compatibility
    const filters: any = {
      transactionVisibility: 'non_hidden_transactions_only'
    }

    if (startDate) filters.startDate = startDate
    if (endDate) filters.endDate = endDate
    if (categoryIds && categoryIds.length > 0) filters.categoryIds = categoryIds
    if (accountIds && accountIds.length > 0) filters.accountIds = accountIds
    if (tagIds && tagIds.length > 0) filters.tagIds = tagIds
    if (merchantIds && merchantIds.length > 0) filters.merchantIds = merchantIds
    if (search) filters.search = search
    if (isCredit !== undefined) filters.isCredit = isCredit
    if (absAmountRange) {
      if (absAmountRange[0] !== undefined) filters.minAmount = absAmountRange[0]
      if (absAmountRange[1] !== undefined) filters.maxAmount = absAmountRange[1]
    }

    const variables = {
      limit,
      offset,
      filters,
      orderBy: 'date'
    }

    logger.debug('Getting transactions with options:', variables)

    // Minified query for reduced payload size
    const query = `query Web_GetTransactionsList($offset:Int,$limit:Int,$filters:TransactionFilterInput,$orderBy:TransactionOrdering){allTransactions(filters:$filters){totalCount totalSelectableCount results(offset:$offset,limit:$limit,orderBy:$orderBy){id amount pending date hideFromReports hiddenByAccount plaidName notes isRecurring reviewStatus needsReview isSplitTransaction dataProviderDescription attachments{id}goal{id name}category{id name icon group{id type}}merchant{name id transactionsCount logoUrl recurringTransactionStream{frequency isActive}}tags{id name color order}account{id displayName icon logoUrl}}}transactionRules{id}}`

    const data = await this.graphql.query<{
      allTransactions: {
        totalCount: number
        totalSelectableCount: number
        results: Transaction[]
      }
      transactionRules: Array<{ id: string }>
    }>(query, variables)

    logger.debug(`Retrieved ${data.allTransactions.results.length} transactions using web app schema`)

    return {
      transactions: data.allTransactions.results,
      totalCount: data.allTransactions.totalCount,
      hasMore: offset + limit < data.allTransactions.totalCount,
      limit,
      offset
    }
  }

  async getTransactionDetails(transactionId: string): Promise<TransactionDetails> {
    validateTransactionId(transactionId)

    const query = `
      query GetTransactionDrawer($transactionId: String!) {
        getTransaction(id: $transactionId) {
          id
          amount
          date
          merchant {
            name
          }
          category {
            id
            name
            icon
            color
          }
          account {
            id
            displayName
            type {
              name
            }
            institution {
              name
              plaidInstitutionId
            }
          }
          tags {
            id
            name
            color
          }
          splits {
            id
            amount
            category {
              id
              name
            }
          }
          isRecurring
          reviewStatus
          notes
          originalDescription
          needsReview
          dataProvider
          dataProviderDescription
          isHide
          importIdentifier
          plaidTransactionId
        }
      }
    `

    const data = await this.graphql.query<{
      getTransaction: TransactionDetails
    }>(query, { transactionId })

    return data.getTransaction
  }

  async createTransaction(data: CreateTransactionInput): Promise<Transaction> {
    const {
      accountId,
      merchantName,
      merchant,
      amount,
      date,
      categoryId,
      notes,
      updateBalance,
      ownerUserId
    } = data

    const resolvedMerchant = merchantName ?? merchant
    if (!resolvedMerchant) {
      throw new Error('merchantName is required to create a transaction')
    }

    const mutation = `
      mutation Common_CreateTransactionMutation($input: CreateTransactionMutationInput!) {
        createTransaction(input: $input) {
          transaction {
            id
            amount
            date
            notes
            merchant {
              id
              name
            }
            category {
              id
              name
              icon
              color
            }
            account {
              id
              displayName
            }
          }
          errors {
            message
            code
            fieldErrors {
              field
              messages
            }
          }
        }
      }
    `

    const input: Record<string, any> = {
      date,
      shouldUpdateBalance: updateBalance ?? true,
      amount,
      merchantName: resolvedMerchant,
      accountId,
      ownerUserId: ownerUserId ?? null,
    }

    if (categoryId) input.categoryId = categoryId
    if (notes !== undefined) input.notes = notes

    const result = await this.graphql.mutation<{
      createTransaction: {
        transaction: Transaction
        errors?: any
      }
    }>(mutation, { input })

    const errors = result.createTransaction?.errors
    if (errors) {
      const errorList = Array.isArray(errors) ? errors : [errors]
      if (errorList.length > 0) {
        const first = errorList[0]
        const message = first?.message || first?.fieldErrors?.[0]?.messages?.join(', ')
        throw new Error(`Transaction creation failed: ${message || 'Unknown error'}`)
      }
    }

    logger.info('Transaction created successfully:', result.createTransaction.transaction.id)
    return result.createTransaction.transaction
  }

  async updateTransaction(transactionId: string, data: UpdateTransactionInput): Promise<Transaction> {
    validateTransactionId(transactionId)

    const updates: Record<string, any> = {}
    const resolvedMerchant = data.merchantName ?? data.merchant

    if (resolvedMerchant) updates.merchantName = resolvedMerchant
    if (data.amount !== undefined) updates.amount = data.amount
    if (data.date) updates.date = data.date
    if (data.categoryId) updates.categoryId = data.categoryId
    if (data.notes !== undefined) updates.notes = data.notes

    const hide = data.hideFromReports ?? data.isHidden
    if (hide !== undefined) updates.hide = hide

    if (data.tagIds && data.tagIds.length > 0) updates.tagIds = data.tagIds

    if (Object.keys(updates).length === 0) {
      // Nothing to update, return current details
      return (await this.getTransactionDetails(transactionId)) as unknown as Transaction
    }

    const mutation = `mutation Common_BulkUpdateTransactionsMutation($selectedTransactionIds:[ID!]$excludedTransactionIds:[ID!]$allSelected:Boolean!$expectedAffectedTransactionCount:Int!$updates:TransactionUpdateParams!$filters:TransactionFilterInput){bulkUpdateTransactions(selectedTransactionIds:$selectedTransactionIds excludedTransactionIds:$excludedTransactionIds updates:$updates allSelected:$allSelected expectedAffectedTransactionCount:$expectedAffectedTransactionCount filters:$filters){success affectedCount errors{message}}}`

    const result = await this.graphql.mutation<{
      bulkUpdateTransactions: {
        success: boolean
        affectedCount: number
        errors?: Array<{ message: string }>
      }
    }>(mutation, {
      selectedTransactionIds: [transactionId],
      excludedTransactionIds: [],
      allSelected: false,
      expectedAffectedTransactionCount: 1,
      updates,
      filters: { transactionVisibility: 'non_hidden_transactions_only' },
    })

    if (!result.bulkUpdateTransactions?.success) {
      const message = result.bulkUpdateTransactions?.errors?.[0]?.message || 'Unknown error'
      throw new Error(`Transaction update failed: ${message}`)
    }

    logger.info('Transaction updated successfully:', transactionId)
    return (await this.getTransactionDetails(transactionId)) as unknown as Transaction
  }

  async deleteTransaction(transactionId: string): Promise<boolean> {
    validateTransactionId(transactionId)

    const mutation = `mutation Common_BulkDeleteTransactionsMutation($selectedTransactionIds:[ID!]$excludedTransactionIds:[ID!]$allSelected:Boolean!$expectedAffectedTransactionCount:Int!$filters:TransactionFilterInput){bulkDeleteTransactions(input:{selectedTransactionIds:$selectedTransactionIds excludedTransactionIds:$excludedTransactionIds isAllSelected:$allSelected expectedAffectedTransactionCount:$expectedAffectedTransactionCount filters:$filters}){success affectedCount errors{message}}}`

    const result = await this.graphql.mutation<{
      bulkDeleteTransactions: {
        success: boolean
        affectedCount: number
        errors?: Array<{ message: string }>
      }
    }>(mutation, {
      selectedTransactionIds: [transactionId],
      excludedTransactionIds: [],
      allSelected: false,
      expectedAffectedTransactionCount: 1,
      filters: { transactionVisibility: 'non_hidden_transactions_only' },
    })

    if (!result.bulkDeleteTransactions?.success) {
      const message = result.bulkDeleteTransactions?.errors?.[0]?.message || 'Unknown error'
      logger.warn(`Transaction delete failed: ${message}`)
      return false
    }

    logger.info('Transaction deleted successfully:', transactionId)
    return true
  }

  async getTransactionsSummary(): Promise<TransactionSummary> {
    const query = `
      query GetTransactionsPage {
        transactionsSummary {
          totalIncome
          totalExpenses
          netTotal
          transactionCount
          categorySummary {
            categoryId
            categoryName
            totalAmount
            transactionCount
          }
          monthlyTrend {
            month
            income
            expenses
            net
          }
        }
      }
    `

    const data = await this.graphql.query<{
      transactionsSummary: TransactionSummary
    }>(query)

    return data.transactionsSummary
  }

  async getTransactionsSummaryCard(): Promise<any> {
    const query = `
      query GetTransactionsSummaryCard {
        transactionsSummaryCard {
          totalTransactions
          totalAmount
          averageTransaction
          topCategories {
            categoryId
            categoryName
            amount
            count
          }
          recentTransactions {
            id
            merchant {
              name
            }
            amount
            date
          }
        }
      }
    `

    const data = await this.graphql.query<{
      transactionsSummaryCard: any
    }>(query)

    return data.transactionsSummaryCard
  }

  async getTransactionSplits(transactionId: string): Promise<any> {
    validateTransactionId(transactionId)

    const query = `
      query TransactionSplitQuery($transactionId: String!) {
        getTransaction(id: $transactionId) {
          splits {
            id
            amount
            category {
              id
              name
              icon
              color
            }
          }
        }
      }
    `

    const data = await this.graphql.query<{
      getTransaction: {
        splits: any[]
      }
    }>(query, { transactionId })

    return data.getTransaction.splits
  }

  async updateTransactionSplits(transactionId: string, splits: TransactionSplit[]): Promise<Transaction> {
    validateTransactionId(transactionId)

    // Split transaction using browser mutation
    const splitMutation = `mutation Common_SplitTransactionMutation($input:UpdateTransactionSplitMutationInput!){updateTransactionSplit(input:$input){errors{message code}transaction{id amount hasSplitTransactions splitTransactions{id amount notes merchant{name}category{id name}}}}}`

    const splitData = splits.map(split => ({
      merchantName: split.merchantName,
      hideFromReports: split.hideFromReports || false,
      amount: split.amount,
      categoryId: split.categoryId,
      ownerUserId: null,
    }))

    const splitResult = await this.graphql.mutation<{
      updateTransactionSplit: {
        errors?: Array<{ message: string; code: string }>
        transaction: Transaction & {
          splitTransactions: Array<{
            id: string
            amount: number
            notes?: string
            merchant: { name: string }
            category: { id: string; name: string }
          }>
        }
      }
    }>(splitMutation, {
      input: { transactionId, splitData },
    })

    if (splitResult.updateTransactionSplit.errors) {
      throw new Error(
        `Split failed: ${JSON.stringify(splitResult.updateTransactionSplit.errors)}`
      )
    }

    const transaction = splitResult.updateTransactionSplit.transaction

    // Update notes in parallel for splits that have notes
    if (transaction.splitTransactions && splits.some(s => s.notes)) {
      const bulkUpdateMutation = `mutation Common_BulkUpdateTransactionsMutation($selectedTransactionIds:[ID!]$excludedTransactionIds:[ID!]$allSelected:Boolean!$expectedAffectedTransactionCount:Int!$updates:TransactionUpdateParams!$filters:TransactionFilterInput){bulkUpdateTransactions(selectedTransactionIds:$selectedTransactionIds excludedTransactionIds:$excludedTransactionIds updates:$updates allSelected:$allSelected expectedAffectedTransactionCount:$expectedAffectedTransactionCount filters:$filters){success affectedCount errors{message}}}`

      // Build array of note update promises
      const noteUpdatePromises = splits
        .map((split, i) => {
          if (!split.notes || !transaction.splitTransactions[i]) {
            return null
          }

          const splitId = transaction.splitTransactions[i].id

          // Return promise for parallel execution
          return this.graphql.mutation<{
            bulkUpdateTransactions: {
              success: boolean
              affectedCount: number
              errors?: Array<{ message: string }>
            }
          }>(bulkUpdateMutation, {
            selectedTransactionIds: [splitId],
            excludedTransactionIds: [],
            allSelected: false,
            expectedAffectedTransactionCount: 1,
            updates: { notes: split.notes },
            filters: { transactionVisibility: 'non_hidden_transactions_only' },
          }).then(result => {
            if (!result.bulkUpdateTransactions.success) {
              logger.warn(`Failed to add notes to split ${i + 1}`)
            }
            return result
          })
        })
        .filter(Boolean) // Remove nulls

      // Execute all note updates in parallel
      await Promise.all(noteUpdatePromises)

      logger.info(
        `Split transaction completed with ${noteUpdatePromises.length} note updates (parallel)`
      )
    }

    return transaction
  }


  /**
   * Bulk update notes in parallel
   *
   * Updates multiple transaction notes simultaneously.
   *
   * @param updates - Array of transaction ID + notes pairs
   * @returns Result with success/failure counts
   */
  async bulkUpdateNotes(updates: NoteUpdate[]): Promise<BulkNoteUpdateResult> {
    const bulkUpdateMutation = `mutation Common_BulkUpdateTransactionsMutation($selectedTransactionIds:[ID!]$excludedTransactionIds:[ID!]$allSelected:Boolean!$expectedAffectedTransactionCount:Int!$updates:TransactionUpdateParams!$filters:TransactionFilterInput){bulkUpdateTransactions(selectedTransactionIds:$selectedTransactionIds excludedTransactionIds:$excludedTransactionIds updates:$updates allSelected:$allSelected expectedAffectedTransactionCount:$expectedAffectedTransactionCount filters:$filters){success affectedCount errors{message}}}`

    const promises = updates.map(({ transactionId, notes }) =>
      this.graphql.mutation<{
        bulkUpdateTransactions: {
          success: boolean
          affectedCount: number
          errors?: Array<{ message: string }>
        }
      }>(bulkUpdateMutation, {
        selectedTransactionIds: [transactionId],
        excludedTransactionIds: [],
        allSelected: false,
        expectedAffectedTransactionCount: 1,
        updates: { notes },
        filters: { transactionVisibility: 'non_hidden_transactions_only' },
      })
        .then(result => ({
          transactionId,
          success: result.bulkUpdateTransactions.success,
          error: result.bulkUpdateTransactions.errors?.[0]?.message,
        }))
        .catch(error => ({
          transactionId,
          success: false,
          error: error.message,
        }))
    )

    const results = await Promise.all(promises)

    const successful = results.filter(r => r.success).length
    const failed = results.filter(r => !r.success).length
    const errors = results
      .filter(r => !r.success)
      .map(r => ({ transactionId: r.transactionId, error: r.error || 'Unknown error' }))

    logger.info(`Bulk note update completed: ${successful} successful, ${failed} failed`)

    return { successful, failed, errors }
  }

  async getTransactionRules(): Promise<TransactionRule[]> {
    const query = `
      query GetTransactionRules {
        transactionRules {
          id
          name
          isEnabled
          priority
          conditions {
            field
            operator
            value
          }
          actions {
            type
            value
          }
          createdAt
          updatedAt
        }
      }
    `

    const data = await this.graphql.query<{
      transactionRules: TransactionRule[]
    }>(query)

    return data.transactionRules
  }

  async createTransactionRule(data: CreateTransactionRuleInput): Promise<TransactionRule> {
    const { name, conditions, actions, priority } = data

    const mutation = `
      mutation CreateTransactionRule(
        $name: String!
        $conditions: [RuleConditionInput!]!
        $actions: [RuleActionInput!]!
        $priority: Int
      ) {
        createTransactionRule(
          name: $name
          conditions: $conditions
          actions: $actions
          priority: $priority
        ) {
          transactionRule {
            id
            name
            isEnabled
            priority
            conditions {
              field
              operator
              value
            }
            actions {
              type
              value
            }
            createdAt
          }
          errors {
            field
            messages
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      createTransactionRule: {
        transactionRule: TransactionRule
        errors: any[]
      }
    }>(mutation, { name, conditions, actions, priority })

    if (result.createTransactionRule.errors?.length > 0) {
      throw new Error(`Transaction rule creation failed: ${result.createTransactionRule.errors[0].messages.join(', ')}`)
    }

    logger.info('Transaction rule created successfully:', result.createTransactionRule.transactionRule.id)
    return result.createTransactionRule.transactionRule
  }

  async updateTransactionRule(ruleId: string, data: UpdateTransactionRuleInput): Promise<TransactionRule> {
    const mutation = `
      mutation UpdateTransactionRule(
        $ruleId: String!
        $name: String
        $conditions: [RuleConditionInput!]
        $actions: [RuleActionInput!]
        $priority: Int
        $isEnabled: Boolean
      ) {
        updateTransactionRule(
          ruleId: $ruleId
          name: $name
          conditions: $conditions
          actions: $actions
          priority: $priority
          isEnabled: $isEnabled
        ) {
          transactionRule {
            id
            name
            isEnabled
            priority
            conditions {
              field
              operator
              value
            }
            actions {
              type
              value
            }
            updatedAt
          }
          errors {
            field
            messages
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      updateTransactionRule: {
        transactionRule: TransactionRule
        errors: any[]
      }
    }>(mutation, { ruleId, ...data })

    if (result.updateTransactionRule.errors?.length > 0) {
      throw new Error(`Transaction rule update failed: ${result.updateTransactionRule.errors[0].messages.join(', ')}`)
    }

    logger.info('Transaction rule updated successfully:', ruleId)
    return result.updateTransactionRule.transactionRule
  }

  async deleteTransactionRule(ruleId: string): Promise<boolean> {
    const mutation = `
      mutation DeleteTransactionRule($ruleId: String!) {
        deleteTransactionRule(ruleId: $ruleId) {
          deleted
          errors {
            field
            messages
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      deleteTransactionRule: {
        deleted: boolean
        errors: any[]
      }
    }>(mutation, { ruleId })

    if (result.deleteTransactionRule.errors?.length > 0) {
      throw new Error(`Transaction rule deletion failed: ${result.deleteTransactionRule.errors[0].messages.join(', ')}`)
    }

    logger.info('Transaction rule deleted successfully:', ruleId)
    return result.deleteTransactionRule.deleted
  }

  async deleteAllTransactionRules(): Promise<boolean> {
    const mutation = `
      mutation DeleteAllTransactionRules {
        deleteAllTransactionRules {
          deletedCount
          errors {
            field
            messages
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      deleteAllTransactionRules: {
        deletedCount: number
        errors: any[]
      }
    }>(mutation)

    if (result.deleteAllTransactionRules.errors?.length > 0) {
      throw new Error(`Delete all transaction rules failed: ${result.deleteAllTransactionRules.errors[0].messages.join(', ')}`)
    }

    logger.info('All transaction rules deleted successfully:', result.deleteAllTransactionRules.deletedCount)
    return result.deleteAllTransactionRules.deletedCount > 0
  }

  async previewTransactionRule(conditions: RuleCondition[], actions: RuleAction[]): Promise<any> {
    const mutation = `
      mutation PreviewTransactionRule(
        $conditions: [RuleConditionInput!]!
        $actions: [RuleActionInput!]!
      ) {
        previewTransactionRule(conditions: $conditions, actions: $actions) {
          affectedTransactions {
            id
            merchant {
              name
            }
            amount
            date
            category {
              id
              name
            }
          }
          previewChanges {
            field
            currentValue
            newValue
          }
        }
      }
    `

    const data = await this.graphql.mutation<{
      previewTransactionRule: any
    }>(mutation, { conditions, actions })

    return data.previewTransactionRule
  }

  async getTransactionCategories(): Promise<TransactionCategory[]> {
    const query = `
      query GetCategories {
        categories {
          id
          name
          icon
          color
          group {
            id
            name
            type
          }
          systemCategory
          isHidden
        }
      }
    `

    const data = await this.graphql.query<{
      categories: TransactionCategory[]
    }>(query)

    return data.categories
  }

  async createTransactionCategory(data: CreateTransactionCategoryInput): Promise<TransactionCategory> {
    const { name, groupId, icon, color } = data

    const mutation = `
      mutation CreateCategory(
        $name: String!
        $groupId: String!
        $icon: String
        $color: String
      ) {
        createCategory(
          name: $name
          groupId: $groupId
          icon: $icon
          color: $color
        ) {
          category {
            id
            name
            icon
            color
            group {
              id
              name
              type
            }
          }
          errors {
            field
            messages
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      createCategory: {
        category: TransactionCategory
        errors: any[]
      }
    }>(mutation, { name, groupId, icon, color })

    if (result.createCategory.errors?.length > 0) {
      throw new Error(`Category creation failed: ${result.createCategory.errors[0].messages.join(', ')}`)
    }

    logger.info('Category created successfully:', result.createCategory.category.id)
    return result.createCategory.category
  }

  async updateTransactionCategory(categoryId: string, data: UpdateTransactionCategoryInput): Promise<TransactionCategory> {
    const mutation = `
      mutation UpdateCategory(
        $categoryId: String!
        $name: String
        $icon: String
        $color: String
      ) {
        updateCategory(
          categoryId: $categoryId
          name: $name
          icon: $icon
          color: $color
        ) {
          category {
            id
            name
            icon
            color
            group {
              id
              name
              type
            }
          }
          errors {
            field
            messages
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      updateCategory: {
        category: TransactionCategory
        errors: any[]
      }
    }>(mutation, { categoryId, ...data })

    if (result.updateCategory.errors?.length > 0) {
      throw new Error(`Category update failed: ${result.updateCategory.errors[0].messages.join(', ')}`)
    }

    logger.info('Category updated successfully:', categoryId)
    return result.updateCategory.category
  }

  async deleteTransactionCategory(categoryId: string): Promise<boolean> {
    const mutation = `
      mutation DeleteCategory($categoryId: String!) {
        deleteCategory(categoryId: $categoryId) {
          deleted
          errors {
            field
            messages
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      deleteCategory: {
        deleted: boolean
        errors: any[]
      }
    }>(mutation, { categoryId })

    if (result.deleteCategory.errors?.length > 0) {
      throw new Error(`Category deletion failed: ${result.deleteCategory.errors[0].messages.join(', ')}`)
    }

    logger.info('Category deleted successfully:', categoryId)
    return result.deleteCategory.deleted
  }

  async getTransactionCategoryGroups(): Promise<CategoryGroup[]> {
    const query = `
      query GetCategoryGroups {
        categoryGroups {
          id
          name
          type
          categories {
            id
            name
            icon
            color
          }
        }
      }
    `

    const data = await this.graphql.query<{
      categoryGroups: CategoryGroup[]
    }>(query)

    return data.categoryGroups
  }

  async getCategoryDetails(categoryId: string): Promise<any> {
    const query = `
      query GetCategoryDetails($categoryId: String!) {
        getCategoryDetails(categoryId: $categoryId) {
          id
          name
          icon
          color
          group {
            id
            name
            type
          }
          transactionCount
          totalAmount
          averageAmount
          monthlyBreakdown {
            month
            amount
            count
          }
          recentTransactions {
            id
            merchant {
              name
            }
            amount
            date
          }
        }
      }
    `

    const data = await this.graphql.query<{
      getCategoryDetails: any
    }>(query, { categoryId })

    return data.getCategoryDetails
  }

  async getTransactionTags(): Promise<TransactionTag[]> {
    const query = `
      query GetTransactionTags {
        transactionTags {
          id
          name
          color
          transactionCount
        }
      }
    `

    const data = await this.graphql.query<{
      transactionTags: TransactionTag[]
    }>(query)

    return data.transactionTags
  }

  async createTransactionTag(data: CreateTransactionTagInput): Promise<TransactionTag> {
    const { name, color } = data

    const mutation = `
      mutation CreateTransactionTag($name: String!, $color: String!) {
        createTransactionTag(name: $name, color: $color) {
          tag {
            id
            name
            color
            transactionCount
          }
          errors {
            field
            messages
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      createTransactionTag: {
        tag: TransactionTag
        errors: any[]
      }
    }>(mutation, { name, color })

    if (result.createTransactionTag.errors?.length > 0) {
      throw new Error(`Tag creation failed: ${result.createTransactionTag.errors[0].messages.join(', ')}`)
    }

    logger.info('Transaction tag created successfully:', result.createTransactionTag.tag.id)
    return result.createTransactionTag.tag
  }

  async setTransactionTags(transactionId: string, tagIds: string[]): Promise<Transaction> {
    validateTransactionId(transactionId)

    const mutation = `
      mutation SetTransactionTags($transactionId: String!, $tagIds: [String!]!) {
        setTransactionTags(transactionId: $transactionId, tagIds: $tagIds) {
          transaction {
            id
            tags {
              id
              name
              color
            }
          }
          errors {
            field
            messages
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      setTransactionTags: {
        transaction: Transaction
        errors: any[]
      }
    }>(mutation, { transactionId, tagIds })

    if (result.setTransactionTags.errors?.length > 0) {
      throw new Error(`Set transaction tags failed: ${result.setTransactionTags.errors[0].messages.join(', ')}`)
    }

    logger.info('Transaction tags updated successfully:', transactionId)
    return result.setTransactionTags.transaction
  }

  async getMerchants(options: GetMerchantsOptions = {}): Promise<Merchant[]> {
    const { search, limit = 100 } = options

    const query = `
      query GetMerchants($search: String, $limit: Int) {
        merchants(search: $search, limit: $limit) {
          id
          name
          transactionCount
          totalAmount
          logoUrl
        }
      }
    `

    const data = await this.graphql.query<{
      merchants: Merchant[]
    }>(query, { search, limit })

    return data.merchants
  }

  async getMerchantDetails(merchantId: string): Promise<any> {
    const query = `
      query GetMerchantDetails($merchantId: String!) {
        getMerchantDetails(merchantId: $merchantId) {
          id
          name
          transactionCount
          totalAmount
          logoUrl
          categoryBreakdown {
            categoryId
            categoryName
            amount
            count
          }
          recentTransactions {
            id
            amount
            date
            account {
              displayName
            }
          }
        }
      }
    `

    const data = await this.graphql.query<{
      getMerchantDetails: any
    }>(query, { merchantId })

    return data.getMerchantDetails
  }

  async getEditMerchant(merchantId: string): Promise<any> {
    const query = `
      query GetEditMerchant($merchantId: String!) {
        getEditMerchant(merchantId: $merchantId) {
          id
          name
          logoUrl
          suggestedCategories {
            id
            name
            confidence
          }
          recurringTransactionSettings {
            isRecurring
            frequency
            nextDate
          }
        }
      }
    `

    const data = await this.graphql.query<{
      getEditMerchant: any
    }>(query, { merchantId })

    return data.getEditMerchant
  }

  async getRecurringTransactions(options: GetRecurringTransactionsOptions = {}): Promise<RecurringTransaction[]> {
    const { startDate, endDate } = options

    const query = `
      query GetRecurringTransactions($startDate: String, $endDate: String) {
        recurringTransactions(startDate: $startDate, endDate: $endDate) {
          id
          merchant {
            name
          }
          amount
          frequency
          nextDate
          category {
            id
            name
          }
          account {
            id
            displayName
          }
          isActive
          reviewStatus
        }
      }
    `

    const data = await this.graphql.query<{
      recurringTransactions: RecurringTransaction[]
    }>(query, { startDate, endDate })

    return data.recurringTransactions
  }

  async getRecurringStreams(options: GetRecurringStreamsOptions = {}): Promise<any[]> {
    const {
      includeLiabilities = true,
      includePending = true,
      filters
    } = options

    const query = `
      query GetRecurringStreams(
        $includeLiabilities: Boolean
        $includePending: Boolean
        $filters: JSON
      ) {
        recurringStreams(
          includeLiabilities: $includeLiabilities
          includePending: $includePending
          filters: $filters
        ) {
          id
          merchant {
            name
          }
          amount
          frequency
          nextOccurrence
          reviewStatus
          confidence
          transactionCount
        }
      }
    `

    const data = await this.graphql.query<{
      recurringStreams: any[]
    }>(query, { includeLiabilities, includePending, filters })

    return data.recurringStreams
  }

  async getAggregatedRecurringItems(options: GetAggregatedRecurringItemsOptions): Promise<any> {
    const { startDate, endDate, groupBy = 'status', filters } = options

    const query = `
      query GetAggregatedRecurringItems(
        $startDate: String!
        $endDate: String!
        $groupBy: String
        $filters: JSON
      ) {
        aggregatedRecurringItems(
          startDate: $startDate
          endDate: $endDate
          groupBy: $groupBy
          filters: $filters
        ) {
          totalAmount
          totalCount
          groupedData {
            groupKey
            amount
            count
            items {
              id
              merchant {
                name
              }
              amount
              date
            }
          }
        }
      }
    `

    const data = await this.graphql.query<{
      aggregatedRecurringItems: any
    }>(query, { startDate, endDate, groupBy, filters })

    return data.aggregatedRecurringItems
  }

  async getAllRecurringTransactionItems(options: GetAllRecurringTransactionItemsOptions = {}): Promise<any[]> {
    const { filters, includeLiabilities = true } = options

    const query = `
      query GetAllRecurringTransactionItems(
        $filters: JSON
        $includeLiabilities: Boolean
      ) {
        allRecurringTransactionItems(
          filters: $filters
          includeLiabilities: $includeLiabilities
        ) {
          id
          merchant {
            name
          }
          amount
          predictedDate
          category {
            id
            name
          }
          account {
            id
            displayName
          }
          confidence
          status
        }
      }
    `

    const data = await this.graphql.query<{
      allRecurringTransactionItems: any[]
    }>(query, { filters, includeLiabilities })

    return data.allRecurringTransactionItems
  }

  async reviewRecurringStream(streamId: string, reviewStatus: string): Promise<any> {
    const mutation = `
      mutation ReviewStream($streamId: String!, $reviewStatus: String!) {
        reviewStream(streamId: $streamId, reviewStatus: $reviewStatus) {
          stream {
            id
            reviewStatus
            updatedAt
          }
          errors {
            field
            messages
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      reviewStream: {
        stream: any
        errors: any[]
      }
    }>(mutation, { streamId, reviewStatus })

    if (result.reviewStream.errors?.length > 0) {
      throw new Error(`Stream review failed: ${result.reviewStream.errors[0].messages.join(', ')}`)
    }

    logger.info('Recurring stream reviewed successfully:', streamId)
    return result.reviewStream.stream
  }

  async markStreamAsNotRecurring(streamId: string): Promise<boolean> {
    const mutation = `
      mutation MarkAsNotRecurring($streamId: String!) {
        markAsNotRecurring(streamId: $streamId) {
          success
          errors {
            field
            messages
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      markAsNotRecurring: {
        success: boolean
        errors: any[]
      }
    }>(mutation, { streamId })

    if (result.markAsNotRecurring.errors?.length > 0) {
      throw new Error(`Mark as not recurring failed: ${result.markAsNotRecurring.errors[0].messages.join(', ')}`)
    }

    logger.info('Stream marked as not recurring successfully:', streamId)
    return result.markAsNotRecurring.success
  }

  async getRecurringMerchantSearchStatus(): Promise<any> {
    const query = `
      query RecurringMerchantSearch {
        recurringMerchantSearchStatus {
          isRunning
          lastRunAt
          completedCount
          totalCount
          estimatedTimeRemaining
        }
      }
    `

    const data = await this.graphql.query<{
      recurringMerchantSearchStatus: any
    }>(query)

    return data.recurringMerchantSearchStatus
  }

  async bulkUpdateTransactions(data: BulkUpdateTransactionsInput): Promise<BulkUpdateResult> {
    const {
      transactionIds,
      updates,
      excludedTransactionIds,
      allSelected = false,
      filters
    } = data

    const mutation = `
      mutation BulkUpdateTransactions(
        $transactionIds: [String!]!
        $updates: JSON!
        $excludedTransactionIds: [String!]
        $allSelected: Boolean
        $filters: JSON
      ) {
        bulkUpdateTransactions(
          transactionIds: $transactionIds
          updates: $updates
          excludedTransactionIds: $excludedTransactionIds
          allSelected: $allSelected
          filters: $filters
        ) {
          affectedCount
          successful
          errors {
            field
            messages
          }
        }
      }
    `

    const result = await this.graphql.mutation<{
      bulkUpdateTransactions: BulkUpdateResult
    }>(mutation, { transactionIds, updates, excludedTransactionIds, allSelected, filters })

    if (result.bulkUpdateTransactions.errors && result.bulkUpdateTransactions.errors.length > 0) {
      throw new Error(`Bulk update failed: ${result.bulkUpdateTransactions.errors[0].messages.join(', ')}`)
    }

    logger.info('Bulk transaction update completed:', result.bulkUpdateTransactions.affectedCount)
    return result.bulkUpdateTransactions
  }

  async bulkHideTransactions(transactionIds: string[], filters?: any): Promise<BulkUpdateResult> {
    return this.bulkUpdateTransactions({
      transactionIds,
      updates: { hide: true },
      filters
    })
  }

  async bulkUnhideTransactions(transactionIds: string[], filters?: any): Promise<BulkUpdateResult> {
    return this.bulkUpdateTransactions({
      transactionIds,
      updates: { hide: false },
      filters
    })
  }

  async getHiddenTransactions(options: GetHiddenTransactionsOptions = {}): Promise<PaginatedTransactions> {
    const { limit = 100, offset = 0, orderBy = 'date' } = options

    const query = `
      query GetHiddenTransactions($limit: Int, $offset: Int, $orderBy: String) {
        hiddenTransactions(limit: $limit, offset: $offset, orderBy: $orderBy) {
          totalCount
          results {
            id
            amount
            date
            merchant {
              name
            }
            category {
              id
              name
            }
            account {
              id
              displayName
            }
            isHide
          }
        }
      }
    `

    const data = await this.graphql.query<{
      hiddenTransactions: {
        totalCount: number
        results: Transaction[]
      }
    }>(query, { limit, offset, orderBy })

    return {
      transactions: data.hiddenTransactions.results,
      totalCount: data.hiddenTransactions.totalCount,
      hasMore: offset + limit < data.hiddenTransactions.totalCount,
      limit,
      offset
    }
  }
}
```

### lib/api/transactions/index.ts

```typescript
export { TransactionsAPIImpl, type TransactionsAPI } from './TransactionsAPI'
export type {
  GetTransactionsOptions,
  CreateTransactionInput,
  UpdateTransactionInput,
  TransactionSplit,
  NoteUpdate,
  BulkNoteUpdateResult,
  CreateTransactionRuleInput,
  UpdateTransactionRuleInput,
  RuleCondition,
  RuleAction,
  CreateTransactionCategoryInput,
  UpdateTransactionCategoryInput,
  CreateTransactionTagInput,
  GetMerchantsOptions,
  GetRecurringTransactionsOptions,
  GetRecurringStreamsOptions,
  GetAggregatedRecurringItemsOptions,
  GetAllRecurringTransactionItemsOptions,
  BulkUpdateTransactionsInput,
  GetHiddenTransactionsOptions
} from './TransactionsAPI'  
```

### lib/cache/MemoryCache.ts

```typescript
import { logger } from '../utils'

interface CacheEntry<T> {
  data: T
  expiresAt: number
  createdAt: number
}

export class MemoryCache {
  private cache = new Map<string, CacheEntry<unknown>>()
  private maxSize: number
  private defaultTTL: number

  constructor(maxSize: number = 100, defaultTTL: number = 300000) { // 5 minutes default
    this.maxSize = maxSize
    this.defaultTTL = defaultTTL
  }

  set<T>(key: string, value: T, ttlMs?: number): void {
    const ttl = ttlMs || this.defaultTTL
    const now = Date.now()
    
    // If cache is full, remove oldest entry
    if (this.cache.size >= this.maxSize) {
      this.evictOldest()
    }

    const entry: CacheEntry<T> = {
      data: value,
      expiresAt: now + ttl,
      createdAt: now
    }

    this.cache.set(key, entry)
    logger.debug(`Cache SET: ${key} (TTL: ${ttl}ms)`)
  }

  get<T>(key: string): T | undefined {
    const entry = this.cache.get(key) as CacheEntry<T> | undefined
    
    if (!entry) {
      logger.debug(`Cache MISS: ${key}`)
      return undefined
    }

    const now = Date.now()
    if (now > entry.expiresAt) {
      this.cache.delete(key)
      logger.debug(`Cache EXPIRED: ${key}`)
      return undefined
    }

    logger.debug(`Cache HIT: ${key}`)
    return entry.data
  }

  has(key: string): boolean {
    const entry = this.cache.get(key)
    if (!entry) {
      return false
    }

    const now = Date.now()
    if (now > entry.expiresAt) {
      this.cache.delete(key)
      return false
    }

    return true
  }

  delete(key: string): boolean {
    const deleted = this.cache.delete(key)
    if (deleted) {
      logger.debug(`Cache DELETE: ${key}`)
    }
    return deleted
  }

  clear(): void {
    const size = this.cache.size
    this.cache.clear()
    logger.debug(`Cache CLEAR: Removed ${size} entries`)
  }

  size(): number {
    return this.cache.size
  }

  keys(): string[] {
    return Array.from(this.cache.keys())
  }

  private evictOldest(): void {
    let oldestKey: string | undefined
    let oldestTime = Date.now()

    for (const [key, entry] of this.cache.entries()) {
      if (entry.createdAt < oldestTime) {
        oldestTime = entry.createdAt
        oldestKey = key
      }
    }

    if (oldestKey) {
      this.cache.delete(oldestKey)
      logger.debug(`Cache EVICT: ${oldestKey}`)
    }
  }

  // Clean up expired entries
  cleanup(): number {
    const now = Date.now()
    let cleaned = 0

    for (const [key, entry] of this.cache.entries()) {
      if (now > entry.expiresAt) {
        this.cache.delete(key)
        cleaned++
      }
    }

    if (cleaned > 0) {
      logger.debug(`Cache CLEANUP: Removed ${cleaned} expired entries`)
    }

    return cleaned
  }

  // Get cache statistics
  getStats(): {
    size: number
    maxSize: number
    hitRate?: number
    memoryUsage?: number
  } {
    return {
      size: this.cache.size,
      maxSize: this.maxSize,
      // Note: Hit rate tracking would require additional counters
      // Memory usage is estimated (not precise in Node.js)
    }
  }

  // Invalidate entries matching a pattern
  invalidatePattern(pattern: string | RegExp): number {
    let invalidated = 0
    const regex = typeof pattern === 'string' ? new RegExp(pattern) : pattern

    for (const key of this.cache.keys()) {
      if (regex.test(key)) {
        this.cache.delete(key)
        invalidated++
      }
    }

    if (invalidated > 0) {
      logger.debug(`Cache INVALIDATE_PATTERN: Removed ${invalidated} entries matching ${pattern}`)
    }

    return invalidated
  }

  // Get or set pattern - if key doesn't exist, call factory function
  async getOrSet<T>(
    key: string, 
    factory: () => Promise<T>, 
    ttlMs?: number
  ): Promise<T> {
    const existing = this.get<T>(key)
    if (existing !== undefined) {
      return existing
    }

    const value = await factory()
    this.set(key, value, ttlMs)
    return value
  }
}
```

### lib/cache/PersistentCache.ts

```typescript
import * as path from 'path'
import * as fs from 'fs'
import * as os from 'os'
import { EncryptionService } from '../utils/encryption'
import { logger } from '../utils'
import { MonarchConfigError } from '../utils/errors'

interface CacheRecord {
  key: string
  value: string // JSON string
  expires_at: number
  created_at: number
}

interface CacheIndex {
  [key: string]: CacheRecord
}

export class PersistentCache {
  private cacheIndex: CacheIndex = {}
  private encryptionKey: string
  private cacheDir: string
  private cacheFile: string
  private saveScheduled = false

  constructor(encryptionKey?: string, cacheDir?: string) {
    this.encryptionKey = encryptionKey || this.generateOrGetKey()
    this.cacheDir = cacheDir || path.join(os.homedir(), '.mm')
    this.cacheFile = path.join(this.cacheDir, 'cache.json')
    this.initializeCache()
  }

  private generateOrGetKey(): string {
    const keyFile = path.join(os.homedir(), '.mm', 'cache.key')
    
    try {
      if (fs.existsSync(keyFile)) {
        return fs.readFileSync(keyFile, 'utf8').trim()
      }
    } catch (error) {
      logger.warn('Failed to read existing cache key, generating new one')
    }

    // Generate new key
    const newKey = EncryptionService.generateKey()
    
    try {
      fs.mkdirSync(path.dirname(keyFile), { recursive: true })
      fs.writeFileSync(keyFile, newKey, { mode: 0o600 })
      logger.info('Generated new cache encryption key')
    } catch (error) {
      logger.warn('Failed to save cache key to file')
    }

    return newKey
  }

  private initializeCache(): void {
    try {
      fs.mkdirSync(this.cacheDir, { recursive: true })

      if (fs.existsSync(this.cacheFile)) {
        try {
          const data = fs.readFileSync(this.cacheFile, 'utf8')
          const decryptedData = EncryptionService.decrypt(data, this.encryptionKey)
          this.cacheIndex = JSON.parse(decryptedData)
        } catch (error) {
          logger.warn('Failed to load existing cache, starting fresh')
          this.cacheIndex = {}
        }
      }

      logger.debug('Persistent cache initialized')
    } catch (error) {
      throw new MonarchConfigError(
        `Failed to initialize persistent cache: ${error instanceof Error ? error.message : 'Unknown error'}`
      )
    }
  }

  private scheduleSave(): void {
    if (this.saveScheduled) return
    
    this.saveScheduled = true
    setTimeout(() => {
      try {
        const data = JSON.stringify(this.cacheIndex)
        const encryptedData = EncryptionService.encrypt(data, this.encryptionKey)
        fs.writeFileSync(this.cacheFile, encryptedData, { mode: 0o600 })
      } catch (error) {
        logger.error('Failed to save cache to file', error)
      }
      this.saveScheduled = false
    }, 1000) // Debounce saves by 1 second
  }

  set<T>(key: string, value: T, ttlMs: number = 3600000): void {
    const now = Date.now()
    const record: CacheRecord = {
      key,
      value: EncryptionService.encrypt(JSON.stringify(value), this.encryptionKey),
      expires_at: now + ttlMs,
      created_at: now
    }

    this.cacheIndex[key] = record
    this.scheduleSave()
    logger.debug(`Persistent cache SET: ${key}`)
  }

  get<T>(key: string): T | undefined {
    const record = this.cacheIndex[key]
    if (!record) {
      return undefined
    }

    const now = Date.now()
    if (now > record.expires_at) {
      delete this.cacheIndex[key]
      this.scheduleSave()
      return undefined
    }

    try {
      const decryptedValue = EncryptionService.decrypt(record.value, this.encryptionKey)
      return JSON.parse(decryptedValue) as T
    } catch (error) {
      logger.error(`Failed to decrypt cache entry: ${key}`, error)
      delete this.cacheIndex[key]
      this.scheduleSave()
      return undefined
    }
  }

  has(key: string): boolean {
    const record = this.cacheIndex[key]
    if (!record) return false

    const now = Date.now()
    if (now > record.expires_at) {
      delete this.cacheIndex[key]
      this.scheduleSave()
      return false
    }

    return true
  }

  delete(key: string): boolean {
    const existed = key in this.cacheIndex
    delete this.cacheIndex[key]
    
    if (existed) {
      this.scheduleSave()
      logger.debug(`Persistent cache DELETE: ${key}`)
    }
    
    return existed
  }

  clear(): void {
    const count = Object.keys(this.cacheIndex).length
    this.cacheIndex = {}
    this.scheduleSave()
    logger.debug(`Persistent cache CLEAR: Removed ${count} entries`)
  }

  size(): number {
    const now = Date.now()
    let validCount = 0

    for (const [key, record] of Object.entries(this.cacheIndex)) {
      if (now > record.expires_at) {
        delete this.cacheIndex[key]
      } else {
        validCount++
      }
    }

    if (Object.keys(this.cacheIndex).length !== validCount) {
      this.scheduleSave()
    }

    return validCount
  }

  keys(): string[] {
    const now = Date.now()
    const validKeys: string[] = []

    for (const [key, record] of Object.entries(this.cacheIndex)) {
      if (now > record.expires_at) {
        delete this.cacheIndex[key]
      } else {
        validKeys.push(key)
      }
    }

    return validKeys
  }

  cleanup(): number {
    const now = Date.now()
    let cleaned = 0

    for (const [key, record] of Object.entries(this.cacheIndex)) {
      if (now > record.expires_at) {
        delete this.cacheIndex[key]
        cleaned++
      }
    }

    if (cleaned > 0) {
      this.scheduleSave()
      logger.debug(`Persistent cache CLEANUP: Removed ${cleaned} expired entries`)
    }

    return cleaned
  }

  getStats(): {
    size: number
    totalEntries: number
    expiredEntries: number
  } {
    const now = Date.now()
    let validCount = 0
    let expiredCount = 0

    for (const record of Object.values(this.cacheIndex)) {
      if (now > record.expires_at) {
        expiredCount++
      } else {
        validCount++
      }
    }

    return {
      size: validCount,
      totalEntries: validCount + expiredCount,
      expiredEntries: expiredCount
    }
  }

  invalidatePattern(pattern: string | RegExp): number {
    const regex = typeof pattern === 'string' ? new RegExp(pattern) : pattern
    let invalidated = 0

    for (const key of Object.keys(this.cacheIndex)) {
      if (regex.test(key)) {
        delete this.cacheIndex[key]
        invalidated++
      }
    }

    if (invalidated > 0) {
      this.scheduleSave()
      logger.debug(`Persistent cache INVALIDATE_PATTERN: Removed ${invalidated} entries`)
    }

    return invalidated
  }

  async getOrSet<T>(
    key: string,
    factory: () => Promise<T>,
    ttlMs?: number
  ): Promise<T> {
    const existing = this.get<T>(key)
    if (existing !== undefined) {
      return existing
    }

    const value = await factory()
    this.set(key, value, ttlMs)
    return value
  }

  close(): void {
    // Force save any pending changes
    if (this.saveScheduled) {
      try {
        const data = JSON.stringify(this.cacheIndex)
        const encryptedData = EncryptionService.encrypt(data, this.encryptionKey)
        fs.writeFileSync(this.cacheFile, encryptedData, { mode: 0o600 })
      } catch (error) {
        logger.error('Failed to save cache on close', error)
      }
    }
    logger.debug('Persistent cache closed')
  }
}
```

### lib/cache/index.ts

```typescript
import { MemoryCache } from './MemoryCache'
import { PersistentCache } from './PersistentCache'
import { CacheConfig } from '../types'
import { logger } from '../utils'

export { MemoryCache } from './MemoryCache'
export { PersistentCache } from './PersistentCache'

export interface CacheInterface<T = unknown> {
  set(key: string, value: T, ttlMs?: number): void | Promise<void>
  get<U extends T>(key: string): U | undefined | Promise<U | undefined>
  has(key: string): boolean | Promise<boolean>
  delete(key: string): boolean | Promise<boolean>
  clear(): void | Promise<void>
  size(): number | Promise<number>
  keys(): string[] | Promise<string[]>
  cleanup(): number | Promise<number>
  invalidatePattern(pattern: string | RegExp): number | Promise<number>
  getOrSet<U extends T>(
    key: string,
    factory: () => Promise<U>,
    ttlMs?: number
  ): Promise<U>
}

export class MultiLevelCache implements CacheInterface {
  private memoryCache: MemoryCache
  private persistentCache?: PersistentCache
  private config: CacheConfig

  constructor(config: CacheConfig, encryptionKey?: string) {
    this.config = config
    
    // Initialize memory cache
    this.memoryCache = new MemoryCache(
      Math.floor(config.maxMemorySize * 0.7), // Use 70% of max size for entries count estimate
      Math.min(...Object.values(config.memoryTTL)) // Use shortest TTL as default
    )

    // Initialize persistent cache if enabled
    if (config.autoInvalidate) {
      this.persistentCache = new PersistentCache(encryptionKey)
    }

    // Start cleanup interval
    this.startCleanupInterval()
  }

  private startCleanupInterval(): void {
    const interval = Math.min(...Object.values(this.config.memoryTTL)) / 2
    
    setInterval(() => {
      this.memoryCache.cleanup()
      this.persistentCache?.cleanup()
    }, interval)
  }

  private getCacheKey(operation: string, params?: Record<string, unknown>): string {
    if (!params) return operation
    
    const sortedParams = Object.keys(params)
      .sort()
      .reduce((sorted, key) => {
        sorted[key] = params[key]
        return sorted
      }, {} as Record<string, unknown>)
    
    return `${operation}:${JSON.stringify(sortedParams)}`
  }

  private getTTL(operation: string): number {
    // Map operation types to TTL configuration
    if (operation.includes('account')) {
      return this.config.memoryTTL.accounts
    }
    if (operation.includes('category')) {
      return this.config.memoryTTL.categories
    }
    if (operation.includes('transaction')) {
      return this.config.memoryTTL.transactions
    }
    if (operation.includes('budget')) {
      return this.config.memoryTTL.budgets
    }
    
    return this.config.memoryTTL.transactions // Default to shortest TTL
  }

  set<T>(key: string, value: T, ttlMs?: number): void {
    const ttl = ttlMs || this.getTTL(key)
    
    // Store in memory cache
    this.memoryCache.set(key, value, ttl)
    
    // Store in persistent cache with longer TTL
    if (this.persistentCache) {
      const persistentTTL = ttl * 2 // Persistent cache lives longer
      this.persistentCache.set(key, value, persistentTTL)
    }
  }

  get<T>(key: string): T | undefined {
    // Try memory cache first
    let value = this.memoryCache.get<T>(key)
    if (value !== undefined) {
      logger.debug(`Multi-level cache HIT (memory): ${key}`)
      return value
    }

    // Try persistent cache
    if (this.persistentCache) {
      value = this.persistentCache.get<T>(key)
      if (value !== undefined) {
        // Promote to memory cache
        const ttl = this.getTTL(key)
        this.memoryCache.set(key, value, ttl)
        logger.debug(`Multi-level cache HIT (persistent): ${key}`)
        return value
      }
    }

    logger.debug(`Multi-level cache MISS: ${key}`)
    return undefined
  }

  has(key: string): boolean {
    return this.memoryCache.has(key) || (this.persistentCache?.has(key) ?? false)
  }

  delete(key: string): boolean {
    const memoryDeleted = this.memoryCache.delete(key)
    const persistentDeleted = this.persistentCache?.delete(key) ?? false
    
    return memoryDeleted || persistentDeleted
  }

  clear(): void {
    this.memoryCache.clear()
    this.persistentCache?.clear()
  }

  size(): number {
    return this.memoryCache.size() + (this.persistentCache?.size() ?? 0)
  }

  keys(): string[] {
    const memoryKeys = this.memoryCache.keys()
    const persistentKeys = this.persistentCache?.keys() ?? []
    
    // Return unique keys
    return [...new Set([...memoryKeys, ...persistentKeys])]
  }

  cleanup(): number {
    const memoryCleaned = this.memoryCache.cleanup()
    const persistentCleaned = this.persistentCache?.cleanup() ?? 0
    
    return memoryCleaned + persistentCleaned
  }

  invalidatePattern(pattern: string | RegExp): number {
    const memoryInvalidated = this.memoryCache.invalidatePattern(pattern)
    const persistentInvalidated = this.persistentCache?.invalidatePattern(pattern) ?? 0
    
    return memoryInvalidated + persistentInvalidated
  }

  async getOrSet<T>(
    key: string,
    factory: () => Promise<T>,
    ttlMs?: number
  ): Promise<T> {
    // Check memory cache first
    const existing = this.get<T>(key)
    if (existing !== undefined) {
      return existing
    }

    // Call factory and cache result
    const value = await factory()
    this.set(key, value, ttlMs)
    return value
  }

  // Cache operations by operation type
  cacheOperation<T>(
    operation: string,
    params: Record<string, unknown> | undefined,
    factory: () => Promise<T>
  ): Promise<T> {
    const key = this.getCacheKey(operation, params)
    const ttl = this.getTTL(operation)
    
    return this.getOrSet(key, factory, ttl)
  }

  // Invalidate cache for specific operations
  invalidateOperation(operation: string, params?: Record<string, unknown>): void {
    if (params) {
      const key = this.getCacheKey(operation, params)
      this.delete(key)
    } else {
      // Invalidate all keys starting with operation
      this.invalidatePattern(`^${operation}`)
    }
  }

  // Smart invalidation based on data changes
  invalidateRelated(operation: string, data?: Record<string, unknown>): void {
    const patterns: string[] = []
    
    if (operation.includes('transaction') && data?.accountId) {
      patterns.push(`get_transactions.*accountIds.*${data.accountId}`)
      patterns.push(`get_account_.*${data.accountId}`)
      patterns.push('get_cashflow')
    }
    
    if (operation.includes('account')) {
      patterns.push('get_accounts')
      patterns.push('get_net_worth')
    }
    
    if (operation.includes('budget')) {
      patterns.push('get_budgets')
      patterns.push('get_cashflow')
    }

    for (const pattern of patterns) {
      this.invalidatePattern(pattern)
    }
  }

  // Get comprehensive cache statistics
  getStats(): {
    memory: ReturnType<MemoryCache['getStats']>
    persistent?: ReturnType<PersistentCache['getStats']>
    total: {
      size: number
      hitRate?: number
    }
  } {
    const memoryStats = this.memoryCache.getStats()
    const persistentStats = this.persistentCache?.getStats()
    
    return {
      memory: memoryStats,
      persistent: persistentStats,
      total: {
        size: memoryStats.size + (persistentStats?.size ?? 0),
      }
    }
  }

  // Preload common data into cache
  async preloadCache(operations: Array<{ operation: string; params?: Record<string, unknown>; factory: () => Promise<unknown> }>): Promise<void> {
    logger.info(`Preloading cache with ${operations.length} operations`)
    
    const promises = operations.map(async ({ operation, params, factory }) => {
      try {
        await this.cacheOperation(operation, params, factory)
      } catch (error) {
        logger.warn(`Failed to preload cache for ${operation}`, error)
      }
    })
    
    await Promise.allSettled(promises)
    logger.info('Cache preloading completed')
  }

  close(): void {
    this.persistentCache?.close()
  }
}
```

### lib/client/MonarchClient.ts

```typescript
import { AuthenticationService, LoginOptions, MFAOptions } from './auth'
import { DirectAuthenticationService, DirectLoginOptions } from './auth/DirectAuthenticationService'
import { GraphQLClient } from './graphql'
import { MultiLevelCache } from '../cache'
import { AccountsAPIImpl } from '../api/accounts'
import { TransactionsAPIImpl } from '../api/transactions'
import { BudgetsAPIImpl } from '../api/budgets'
import { CategoriesAPIImpl } from '../api/categories'
import { CashflowAPIImpl } from '../api/cashflow'
import { RecurringAPIImpl } from '../api/recurring'
import { InstitutionsAPIImpl } from '../api/institutions'
import { InsightsAPIImpl } from '../api/insights'
import { 
  getEnvironmentVariable,
  logger,
  deepMerge
} from '../utils'
import { MonarchConfig, /* CacheConfig, */ SessionInfo } from '../types'

// Default configuration
const DEFAULT_CONFIG: Required<MonarchConfig> = {
  email: '',
  password: '',
  sessionToken: '',
  baseURL: 'https://api.monarchmoney.com',
  timeout: 30000,
  retries: 3,
  retryDelay: 1000,
  cache: {
    memoryTTL: {
      accounts: 300000,     // 5 minutes
      categories: 1800000,  // 30 minutes
      transactions: 120000, // 2 minutes
      budgets: 600000,      // 10 minutes
    },
    persistentTTL: {
      session: 86400000,    // 24 hours
      userProfile: 3600000, // 1 hour
    },
    autoInvalidate: true,
    maxMemorySize: 100,     // MB
  },
  enablePersistentCache: true,
  cacheEncryptionKey: '',
  logLevel: 'info',
  logger: logger,
  rateLimit: {
    requestsPerMinute: 60,
    burstLimit: 10,
  },
}

export class MonarchClient {
  private config: Required<MonarchConfig>
  private auth: AuthenticationService
  private directAuth: DirectAuthenticationService
  private graphql: GraphQLClient
  private cache?: MultiLevelCache

  // API modules
  public accounts: AccountsAPIImpl
  public transactions: TransactionsAPIImpl
  public budgets: BudgetsAPIImpl
  public categories: CategoriesAPIImpl
  public cashflow: CashflowAPIImpl
  public recurring: RecurringAPIImpl
  public institutions: InstitutionsAPIImpl
  public insights: InsightsAPIImpl

  constructor(config: MonarchConfig = {}) {
    // Merge with defaults and environment variables
    this.config = this.buildConfig(config)
    
    // Initialize cache if enabled
    if (this.config.enablePersistentCache) {
      this.cache = new MultiLevelCache(this.config.cache, this.config.cacheEncryptionKey)
    }

    // Initialize authentication service
    this.auth = new AuthenticationService(
      this.config.baseURL,
      undefined
    )

    // Initialize direct authentication service with shared session storage
    // We need to access the private sessionStorage, so we'll use a workaround
    this.directAuth = new DirectAuthenticationService(
      this.config.baseURL,
      (this.auth as any).sessionStorage  // Access private property for shared storage
    )

    // Initialize GraphQL client
    this.graphql = new GraphQLClient(
      this.config.baseURL,
      this.auth,
      this.cache,
      this.config.timeout
    )

    // Initialize API modules
    this.accounts = new AccountsAPIImpl(this.graphql)
    this.transactions = new TransactionsAPIImpl(this.graphql)
    this.budgets = new BudgetsAPIImpl(this.graphql)
    this.categories = new CategoriesAPIImpl(this.graphql)
    this.cashflow = new CashflowAPIImpl(this.graphql)
    this.recurring = new RecurringAPIImpl(this.graphql)
    this.institutions = new InstitutionsAPIImpl(this.graphql)
    this.insights = new InsightsAPIImpl(this.graphql)

    logger.info('MonarchClient initialized', {
      baseURL: this.config.baseURL,
      cacheEnabled: !!this.cache,
      timeout: this.config.timeout
    })
  }

  private buildConfig(userConfig: MonarchConfig): Required<MonarchConfig> {
    // Start with defaults
    let config = { ...DEFAULT_CONFIG }

    // Merge environment variables
    const envConfig: MonarchConfig = {
      email: getEnvironmentVariable('MONARCH_EMAIL'),
      password: getEnvironmentVariable('MONARCH_PASSWORD'),
      sessionToken: getEnvironmentVariable('MONARCH_SESSION_TOKEN'),
      baseURL: getEnvironmentVariable('MONARCH_BASE_URL'),
      cacheEncryptionKey: getEnvironmentVariable('MONARCH_CACHE_ENCRYPTION_KEY'),
      logLevel: getEnvironmentVariable('MONARCH_LOG_LEVEL') as 'debug' | 'info' | 'warn' | 'error',
    }

    // Remove undefined values from env config
    const cleanedEnvConfig = Object.fromEntries(
      Object.entries(envConfig).filter(([_, value]) => value !== undefined)
    )

    // Merge configs: defaults -> env -> user
    config = deepMerge(config, cleanedEnvConfig)
    config = deepMerge(config, userConfig)

    return config as Required<MonarchConfig>
  }

  // Authentication methods
  async login(options?: LoginOptions): Promise<void> {
    const loginOptions: LoginOptions = {
      email: options?.email || this.config.email,
      password: options?.password || this.config.password,
      useSavedSession: options?.useSavedSession ?? true,
      saveSession: options?.saveSession ?? true,
      mfaSecretKey: options?.mfaSecretKey,
    }

    await this.auth.login(loginOptions)
  }

  async interactiveLogin(options?: Omit<LoginOptions, 'email' | 'password'>): Promise<void> {
    await this.auth.interactiveLogin(options)
  }

  async multiFactorAuthenticate(options: MFAOptions): Promise<void> {
    await this.auth.multiFactorAuthenticate(options)
  }

  /**
   * Direct login using the proven working authentication approach
   * This bypasses the complex retry logic and directly replicates the working raw authentication
   */
  async directLogin(options: DirectLoginOptions): Promise<void> {
    await this.directAuth.login(options)
  }

  // Session management
  async validateSession(): Promise<boolean> {
    return await this.auth.validateSession()
  }

  isSessionStale(): boolean {
    return this.auth.isSessionStale()
  }

  async ensureValidSession(): Promise<void> {
    // Check if direct auth has a valid session first
    const directSession = this.directAuth.getSessionInfo()
    if (directSession.isValid) {
      return // Direct auth session is valid
    }
    
    // Fall back to regular auth
    return await this.auth.ensureValidSession()
  }

  getSessionInfo(): SessionInfo {
    // Try direct auth first, then fall back to main auth
    const directSession = this.directAuth.getSessionInfo()
    if (directSession.isValid) {
      return directSession
    }
    return this.auth.getSessionInfo()
  }

  saveSession(): void {
    this.auth.saveSession()
  }

  loadSession(): boolean {
    return this.auth.loadSession()
  }

  deleteSession(): void {
    this.auth.deleteSession()
    this.directAuth.deleteSession()
  }

  // GraphQL methods
  async gqlCall<T = unknown>(
    _operation: string,
    query: string,
    variables?: Record<string, unknown>
  ): Promise<T> {
    return await this.graphql.query<T>(query, variables)
  }

  async gqlMutation<T = unknown>(
    _operation: string,
    mutation: string,
    variables?: Record<string, unknown>
  ): Promise<T> {
    return await this.graphql.mutation<T>(mutation, variables)
  }

  // GraphQL client access (for advanced usage like schema discovery)
  getGraphQLClient(): GraphQLClient {
    return this.graphql
  }

  // Cache management
  clearCache(): void {
    this.cache?.clear()
    this.graphql.clearCache()
  }

  getCacheStats(): ReturnType<MultiLevelCache['getStats']> | null {
    return this.cache?.getStats() || null
  }

  async preloadCache(operations: Array<{
    operation: string
    params?: Record<string, unknown>
    factory: () => Promise<unknown>
  }>): Promise<void> {
    if (this.cache) {
      await this.cache.preloadCache(operations)
    }
  }

  // Utility methods
  getVersion(): { version: string; sessionInfo: SessionInfo } {
    return {
      version: '1.0.0',
      sessionInfo: this.getSessionInfo()
    }
  }

  setTimeout(timeoutMs: number): void {
    this.config.timeout = timeoutMs
    // Note: We'd need to recreate the GraphQL client to apply the new timeout
    logger.info(`Timeout updated to ${timeoutMs}ms`)
  }

  setToken(token: string): void {
    this.config.sessionToken = token
    // Note: This would need to be passed to the auth service
    logger.info('Token updated')
  }

  // Cleanup
  async close(): Promise<void> {
    this.cache?.close()
    logger.info('MonarchClient closed')
  }

  // Legacy method aliases for backward compatibility
  async get_accounts(includeHidden?: boolean): Promise<ReturnType<AccountsAPIImpl['getAll']>> {
    return this.accounts.getAll({ includeHidden })
  }

  async get_me(): Promise<unknown> {
    const GET_ME_QUERY = `
      query Common_GetMe {
        me {
          id
          birthday
          email
          isSuperuser
          name
          timezone
          hasPassword
          hasMfaOn
          externalAuthProviderNames
          pendingEmailUpdateVerification {
            email
            __typename
          }
          profilePicture {
            id
            cloudinaryPublicId
            thumbnailUrl
            __typename
          }
          profilePictureUrl
          activeSupportAccountAccessGrant {
            id
            createdAt
            expiresAt
            __typename
          }
          profile {
            id
            hasSeenCategoriesManagementTour
            dismissedTransactionsListUpdatesTourAt
            viewedMarkAsReviewedUpdatesCalloutAt
            hasDismissedWhatsNewAt
            __typename
          }
          __typename
        }
      }
    `

    return await this.graphql.query<{
      me: {
        id: string
        birthday?: string
        email: string
        isSuperuser?: boolean
        name?: string
        timezone: string
        hasPassword?: boolean
        hasMfaOn?: boolean
        externalAuthProviderNames?: string[]
        pendingEmailUpdateVerification?: {
          email: string
          __typename: string
        }
        profilePicture?: {
          id: string
          cloudinaryPublicId: string
          thumbnailUrl: string
          __typename: string
        }
        profilePictureUrl?: string
        activeSupportAccountAccessGrant?: {
          id: string
          createdAt: string
          expiresAt: string
          __typename: string
        }
        profile?: {
          id: string
          hasSeenCategoriesManagementTour?: boolean
          dismissedTransactionsListUpdatesTourAt?: string
          viewedMarkAsReviewedUpdatesCalloutAt?: string
          hasDismissedWhatsNewAt?: string
          __typename: string
        }
        __typename: string
      }
    }>(GET_ME_QUERY).then(response => response.me)
  }

  // Environment detection
  static isNode(): boolean {
    return typeof process !== 'undefined' && process.versions?.node !== undefined
  }

  static isBrowser(): boolean {
    return typeof globalThis !== 'undefined' && 
           typeof (globalThis as any).window !== 'undefined' && 
           typeof (globalThis as any).window.document !== 'undefined'
  }

  // Static factory methods
  static create(config?: MonarchConfig): MonarchClient {
    return new MonarchClient(config)
  }

  static async createAndLogin(config: MonarchConfig & { 
    email: string
    password: string 
  }): Promise<MonarchClient> {
    const client = new MonarchClient(config)
    await client.login({
      email: config.email,
      password: config.password
    })
    return client
  }
}
```

### lib/client/ResponseFormatter.ts

```typescript
/**
 * Response formatters for different verbosity levels
 * Optimizes context usage for MCP and other integrations
 */

export type VerbosityLevel = 'ultra-light' | 'light' | 'standard';

export class ResponseFormatter {
  /**
   * Format accounts based on verbosity level
   */
  static formatAccounts(accounts: any[], verbosity: VerbosityLevel): string {
    switch (verbosity) {
      case 'ultra-light': {
        const total = accounts.reduce((sum, acc) => sum + (acc.currentBalance || 0), 0);
        return `💰 ${accounts.length} accounts, Total: $${total.toLocaleString()}`;
      }

      case 'light':
        return accounts.map(acc => {
          const balance = acc.currentBalance || 0;
          const hiddenFlag = acc.isHidden ? ' (hidden)' : '';
          return `• ${acc.displayName}: $${balance.toLocaleString()}${hiddenFlag}`;
        }).join('\n') +
        `\n\nTotal: $${accounts.reduce((s, a) => s + (a.currentBalance || 0), 0).toLocaleString()}`;

      default: // standard - return raw data as JSON string
        return JSON.stringify(accounts, null, 2);
    }
  }

  /**
   * Format transactions based on verbosity level
   */
  static formatTransactions(transactions: any[], verbosity: VerbosityLevel, originalQuery?: string): string {
    if (!transactions.length) return '';

    const header = originalQuery ? `🧠 **Smart Query**: "${originalQuery}"\n\n` : '';

    switch (verbosity) {
      case 'ultra-light': {
        const total = transactions.reduce((sum, txn) => sum + Math.abs(txn.amount), 0);
        return `${header}💳 ${transactions.length} transactions, Volume: $${total.toLocaleString()}`;
      }

      case 'light':
        return header + transactions.map(txn => {
          const date = new Date(txn.date).toLocaleDateString();
          const amount = Math.abs(txn.amount).toLocaleString();
          const merchant = txn.merchant?.name || 'Unknown merchant';
          const category = txn.category?.name || 'Uncategorized';

          return `• ${date} - ${merchant}\n  ${txn.amount < 0 ? '-' : ''}$${amount} • ${category}`;
        }).join('\n');

      default: // standard - return raw data as JSON string
        return JSON.stringify(transactions, null, 2);
    }
  }

  /**
   * Format quick financial overview (ultra-compact)
   */
  static formatQuickStats(accounts: any[], recentTransactions?: any[]): string {
    const totalBalance = accounts
      .filter(acc => acc.includeInNetWorth)
      .reduce((sum, acc) => sum + (acc.currentBalance || 0), 0);

    const accountCount = accounts.length;

    // Calculate month-over-month change (simplified)
    const thisMonth = recentTransactions?.filter(t => {
      const txnDate = new Date(t.date);
      const now = new Date();
      return txnDate.getMonth() === now.getMonth() && txnDate.getFullYear() === now.getFullYear();
    }) || [];

    const monthlyChange = thisMonth.reduce((sum, t) => sum + t.amount, 0);
    const changeSymbol = monthlyChange >= 0 ? '⬆️' : '⬇️';

    return `💰 $${totalBalance.toLocaleString()} • ${changeSymbol} ${monthlyChange >= 0 ? '+' : ''}$${Math.abs(monthlyChange).toLocaleString()} • 📊 ${accountCount} accounts`;
  }

  /**
   * Format spending by category summary (ultra-compact)
   */
  static formatSpendingSummary(transactions: any[], topN: number = 5): string {
    // Group by category and sum amounts
    const categoryTotals = new Map<string, number>();

    transactions.forEach(txn => {
      if (txn.amount < 0) { // Only expenses
        const category = txn.category?.name || 'Uncategorized';
        categoryTotals.set(category, (categoryTotals.get(category) || 0) + Math.abs(txn.amount));
      }
    });

    // Sort and take top N
    const sortedCategories = Array.from(categoryTotals.entries())
      .sort((a, b) => b[1] - a[1])
      .slice(0, topN);

    if (sortedCategories.length === 0) {
      return '💸 No expenses found';
    }

    // Create ultra-compact summary
    const topCategoriesStr = sortedCategories
      .slice(0, 3)
      .map(([category, amount]) => {
        const icon = this.getCategoryIcon(category);
        return `${icon} $${Math.round(amount).toLocaleString()}`;
      })
      .join(' • ');

    return topCategoriesStr + ` (top ${Math.min(3, sortedCategories.length)} this month)`;
  }

  /**
   * Get emoji icon for category
   */
  private static getCategoryIcon(category: string): string {
    const categoryIcons: Record<string, string> = {
      'dining': '🍽️',
      'restaurants': '🍽️',
      'food': '🍽️',
      'groceries': '🛒',
      'gas': '⛽',
      'fuel': '⛽',
      'transportation': '🚗',
      'shopping': '🛍️',
      'entertainment': '🎬',
      'utilities': '⚡',
      'rent': '🏠',
      'mortgage': '🏠',
      'insurance': '🛡️',
      'healthcare': '🏥',
      'medical': '🏥',
      'travel': '✈️',
      'education': '📚',
      'fitness': '💪',
      'subscriptions': '📱',
      'income': '💰',
      'salary': '💰'
    };

    const lowerCategory = category.toLowerCase();
    for (const [key, icon] of Object.entries(categoryIcons)) {
      if (lowerCategory.includes(key)) {
        return icon;
      }
    }

    return '💸'; // Default expense icon
  }
}
```

### lib/client/auth/AuthenticationService.ts

```typescript
import * as readline from 'readline'
import * as totp from 'otplib'
import fetch from 'node-fetch'
import { SessionStorage } from './SessionStorage'
import { CaptchaHandler } from './CaptchaHandler'
import { 
  validateLoginCredentials, 
  validateMFACredentials, 
  logger,
  MonarchAuthError,
  MonarchMFARequiredError,
  MonarchCaptchaRequiredError,
  MonarchIPBlockedError,
  MonarchSessionExpiredError,
  handleHTTPResponse,
  retryWithBackoff,
  EncryptionService
} from '../../utils'
import { SessionInfo } from '../../types'

export interface LoginOptions {
  email?: string
  password?: string
  useSavedSession?: boolean
  saveSession?: boolean
  mfaSecretKey?: string
  interactive?: boolean  // Whether to prompt user for CAPTCHA resolution
  maxCaptchaRetries?: number  // Maximum retries after CAPTCHA
}

export interface MFAOptions {
  email: string
  password: string
  code: string
}

export class AuthenticationService {
  private baseUrl: string
  private sessionStorage: SessionStorage
  private lastRequestTime = 0
  private readonly minRequestInterval = 300 // 300ms for more human-like auth requests
  private loginInProgress = false
  constructor(
    baseUrl: string = 'https://api.monarchmoney.com',
    sessionStorage?: SessionStorage
  ) {
    this.baseUrl = baseUrl
    this.sessionStorage = sessionStorage || new SessionStorage()
  }

  async login(options: LoginOptions = {}): Promise<void> {
    // Prevent concurrent login attempts
    if (this.loginInProgress) {
      logger.debug('Login already in progress, waiting...')
      // Wait for any existing login to complete
      while (this.loginInProgress) {
        await new Promise(resolve => setTimeout(resolve, 50))
      }
      return
    }

    const {
      email,
      password,
      useSavedSession = true,
      saveSession = true,
      mfaSecretKey,
      interactive = true,
      maxCaptchaRetries = 3
    } = options

    // Try to use saved session first
    if (useSavedSession && this.sessionStorage.hasValidSession()) {
      logger.info('Using saved session')
      return
    }

    // Validate credentials
    if (!email || !password) {
      throw new MonarchAuthError('Email and password are required for login')
    }

    validateLoginCredentials(email, password)
    
    // Mark login as in progress
    this.loginInProgress = true

    try {
      // Attempt login with CAPTCHA handling
      let captchaRetryCount = 0
      let lastError: Error | null = null

      while (captchaRetryCount <= maxCaptchaRetries) {
        try {
          // Attempt login with immediate MFA handling (like Python library)
          const result = await retryWithBackoff(async () => {
            return this.performLoginWithMFA(email, password, mfaSecretKey)
          })

          if (result.token) {
            // Login successful, save session
            if (saveSession) {
              this.sessionStorage.saveSession(result.token, {
                email,
                userId: result.userId,
                expiresAt: result.expiresAt,
                deviceUuid: result.deviceUuid
              })
            }
            logger.info('Login successful')
            return
          } else {
            throw new MonarchMFARequiredError('Multi-factor authentication required but no MFA secret provided')
          }

        } catch (error) {
          if (error instanceof MonarchCaptchaRequiredError) {
            captchaRetryCount++
            lastError = error
            
            if (captchaRetryCount > maxCaptchaRetries) {
              logger.error(`CAPTCHA retries exhausted after ${maxCaptchaRetries} attempts`)
              throw error
            }

            logger.warn(`CAPTCHA required (attempt ${captchaRetryCount}/${maxCaptchaRetries})`)
            
            try {
              await CaptchaHandler.handleCaptchaRequired(interactive)
              
              // Wait before retrying
              const delay = CaptchaHandler.getCaptchaRetryDelay(captchaRetryCount)
              logger.info(`Waiting ${delay}ms before retry...`)
              await new Promise(resolve => setTimeout(resolve, delay))
              
              // Continue to next attempt
              continue
              
            } catch (captchaError) {
              // User declined to handle CAPTCHA or non-interactive mode
              throw captchaError
            }
          } else {
            // Non-CAPTCHA error, throw immediately
            logger.error('Login failed', error)
            throw error
          }
        }
      }

      // If we get here, all retries failed
      throw lastError || new MonarchAuthError('Login failed after retries')

    } catch (error) {
      if (!(error instanceof MonarchCaptchaRequiredError)) {
        logger.error('Login failed', error)
      }
      throw error
    } finally {
      // Always clear the login progress flag
      this.loginInProgress = false
    }
  }

  async interactiveLogin(options: Omit<LoginOptions, 'email' | 'password'> = {}): Promise<void> {
    const {
      useSavedSession = true,
      saveSession = true,
      mfaSecretKey
    } = options

    // Try saved session first
    if (useSavedSession && this.sessionStorage.hasValidSession()) {
      logger.info('Using saved session')
      return
    }

    const rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout
    })

    try {
      const email = await this.prompt(rl, 'Email: ')
      const password = await this.promptPassword(rl, 'Password: ')

      try {
        await this.login({ email, password, useSavedSession: false, saveSession, mfaSecretKey })
      } catch (error) {
        if (error instanceof MonarchMFARequiredError) {
          const mfaCode = await this.prompt(rl, 'MFA Code: ')
          await this.multiFactorAuthenticate({ email, password, code: mfaCode })
          
          if (saveSession) {
            // Session should already be saved by multiFactorAuthenticate
            logger.info('Interactive login successful with MFA')
          }
        } else {
          throw error
        }
      }
    } finally {
      rl.close()
    }
  }

  async multiFactorAuthenticate(options: MFAOptions): Promise<void> {
    const { email, password, code } = options

    validateMFACredentials(email, password, code)

    try {
      const result = await retryWithBackoff(async () => {
        return this.performMFAAuth(email, password, code)
      })

      if (result.token) {
        this.sessionStorage.saveSession(result.token, {
          email,
          userId: result.userId,
          expiresAt: result.expiresAt,
          deviceUuid: result.deviceUuid
        })
        logger.info('MFA authentication successful')
      }
    } catch (error) {
      logger.error('MFA authentication failed', error)
      throw error
    }
  }

  async validateSession(): Promise<boolean> {
    const token = this.sessionStorage.getToken()
    if (!token) {
      logger.debug('No session token found')
      return false
    }

    try {
      // Apply rate limiting before request
      await this.rateLimit()
      
      // Make a lightweight API call to validate session
      const response = await fetch(`${this.baseUrl}/graphql`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Token ${token}`,
          'User-Agent': this.getUserAgent(),
          'Origin': 'https://app.monarchmoney.com'
        },
        body: JSON.stringify({
          query: 'query { me { id email } }'
        })
      })

      if (response.status === 401 || response.status === 403) {
        logger.debug('Session validation failed - unauthorized')
        this.sessionStorage.deleteSession()
        return false
      }

      handleHTTPResponse(response)
      
      const data = await response.json() as any
      
      if (data.errors) {
        logger.debug('Session validation failed - GraphQL errors')
        return false
      }

      // Update last validated timestamp
      this.sessionStorage.updateLastValidated()
      logger.debug('Session validation successful')
      return true

    } catch (error) {
      logger.warn('Session validation failed', error)
      return false
    }
  }

  isSessionStale(): boolean {
    const sessionInfo = this.sessionStorage.getSessionInfo()
    return sessionInfo.isStale
  }

  async ensureValidSession(): Promise<void> {
    if (!this.sessionStorage.hasValidSession()) {
      throw new MonarchSessionExpiredError('No valid session available')
    }

    if (this.isSessionStale()) {
      const isValid = await this.validateSession()
      if (!isValid) {
        throw new MonarchSessionExpiredError('Session validation failed')
      }
    }
  }

  getSessionInfo(): SessionInfo {
    return this.sessionStorage.getSessionInfo()
  }

  getToken(): string | null {
    return this.sessionStorage.getToken()
  }

  getDeviceUuid(): string | null {
    return this.sessionStorage.getDeviceUuid()
  }

  saveSession(): void {
    const token = this.sessionStorage.getToken()
    if (!token) {
      throw new MonarchAuthError('No active session to save')
    }
    logger.info('Session already saved')
  }

  loadSession(): boolean {
    return this.sessionStorage.hasValidSession()
  }

  deleteSession(): void {
    this.sessionStorage.deleteSession()
    logger.info('Session deleted')
  }

  // Rate limiting helper method
  private async rateLimit(): Promise<void> {
    const now = Date.now()
    const timeSinceLastRequest = now - this.lastRequestTime
    
    if (timeSinceLastRequest < this.minRequestInterval) {
      const sleepTime = this.minRequestInterval - timeSinceLastRequest
      await new Promise(resolve => setTimeout(resolve, sleepTime))
    }
    
    this.lastRequestTime = Date.now()
  }

  // New method that sends MFA code in FIRST request like Python library
  private async performLoginWithMFA(email: string, password: string, mfaSecretKey?: string): Promise<{
    token?: string
    userId?: string
    expiresAt?: number
    deviceUuid?: string
  }> {
    // Generate fresh UUID for each request like Python library
    const deviceUuid = EncryptionService.generateDeviceUUID()

    // Prepare login data
    const loginData: Record<string, any> = {
      username: email,
      password,
      trusted_device: true,
      supports_mfa: true,
      supports_email_otp: true,
      supports_recaptcha: true
    }

    // CRITICAL: Add MFA code to FIRST request like Python library
    if (mfaSecretKey) {
      const code = totp.authenticator.generate(mfaSecretKey)
      logger.debug('Adding MFA code to initial login request like Python')

      // Use totp field for TOTP codes (like DirectAuthenticationService)
      loginData.totp = code
    }

    // Apply rate limiting before request
    await this.rateLimit()

    // Single request with MFA code (like Python library)
    const response = await fetch(`${this.baseUrl}/auth/login/`, {
      method: 'POST',
      headers: {
        'Accept': 'application/json',
        'Client-Platform': 'web',
        'Content-Type': 'application/json',
        'User-Agent': this.getUserAgent(),
        'device-uuid': deviceUuid,
        'Origin': 'https://app.monarchmoney.com',
        'x-cio-client-platform': 'web',
        'x-cio-site-id': '2598be4aa410159198b2',
        'x-gist-user-anonymous': 'false'
      },
      body: JSON.stringify(loginData)
    })

    // Debug: Log full request details
    logger.debug('Request details:', {
      url: `${this.baseUrl}/auth/login/`,
      headers: Object.fromEntries(Object.entries({
        'Accept': 'application/json',
        'Client-Platform': 'web',
        'Content-Type': 'application/json',
        'User-Agent': this.getUserAgent(),
        'device-uuid': deviceUuid,
        'Origin': 'https://app.monarchmoney.com',
        'x-cio-client-platform': 'web',
        'x-cio-site-id': '2598be4aa410159198b2',
        'x-gist-user-anonymous': 'false'
      })),
      body: loginData
    })
    logger.debug(`Authentication response status: ${response.status} ${response.statusText}`)
    
    // Get response text once to avoid consuming the stream multiple times
    const responseText = await response.text()
    let data: any
    
    try {
      data = JSON.parse(responseText)
    } catch (e) {
      // If we can't parse the response as JSON, handle as generic HTTP error
      logger.error('Failed to parse login response as JSON:', responseText)
      handleHTTPResponse(response)
      return { token: undefined }
    }

    // Check for specific error responses first
    if (response.status >= 400) {
      // Handle specific error responses
      if (data.error_code === 'CAPTCHA_REQUIRED' || data.detail?.includes('CAPTCHA')) {
        throw new MonarchCaptchaRequiredError(
          'CAPTCHA verification required. Please log in through the web interface first to clear this requirement.'
        )
      }

      // Handle "Shall Not Pass" IP blocking
      if (data.You === 'Shall Not Pass' || data.detail?.includes('Shall Not Pass') || 
          response.headers.get('you') === 'Shall Not Pass') {
        throw new MonarchIPBlockedError(
          'Your IP address has been temporarily blocked. Please wait some time before trying again, or try from a different network/IP address.'
        )
      }

      // Handle 403 MFA requirement (only if no MFA secret was provided)
      if (response.status === 403 && !mfaSecretKey) {
        throw new MonarchMFARequiredError('Multi-factor authentication required')
      }

      // Fall back to generic HTTP error handling
      handleHTTPResponse(response)
    }
    
    // Success case - parse the data as login response
    const loginResponse = data as {
      token?: string
      id?: string
      user?: { id: string }
      expires_at?: string
    }

    if (!loginResponse.token) {
      throw new MonarchAuthError('Login failed - no token received')
    }

    return {
      token: loginResponse.token,
      userId: loginResponse.id || loginResponse.user?.id,
      expiresAt: loginResponse.expires_at ? new Date(loginResponse.expires_at).getTime() : undefined,
      deviceUuid
    }
  }



  private async performMFAAuth(email: string, password: string, code: string): Promise<{
    token: string
    userId?: string
    expiresAt?: number
    deviceUuid?: string
  }> {
    const deviceUuid = this.sessionStorage.getDeviceUuid() || EncryptionService.generateDeviceUUID()
    
    // Apply rate limiting before request
    await this.rateLimit()

    const response = await fetch(`${this.baseUrl}/auth/login/`, {
      method: 'POST',
      headers: {
        'Accept': 'application/json',
        'Client-Platform': 'web', // Fixed: match Python case exactly
        'Content-Type': 'application/json',
        'User-Agent': this.getUserAgent(),
        'device-uuid': deviceUuid,
        'Origin': 'https://app.monarchmoney.com',
        'x-cio-client-platform': 'web',
        'x-cio-site-id': '2598be4aa410159198b2',
        'x-gist-user-anonymous': 'false'
      },
      body: JSON.stringify({
        username: email,
        password,
        trusted_device: true,
        supports_mfa: true,
        supports_email_otp: true,
        supports_recaptcha: true,
        totp: code
      })
    })

    // Get response text once to avoid consuming the stream multiple times
    const responseText = await response.text()
    let data: any
    
    try {
      data = JSON.parse(responseText)
    } catch (e) {
      // If we can't parse the response as JSON, handle as generic HTTP error
      logger.error('Failed to parse MFA response as JSON:', responseText)
      handleHTTPResponse(response)
      throw new MonarchAuthError('MFA authentication failed')
    }

    // Check for specific error responses first
    if (response.status >= 400) {
      // Handle CAPTCHA requirement specifically
      if (data.error_code === 'CAPTCHA_REQUIRED' || data.detail?.includes('CAPTCHA')) {
        throw new MonarchCaptchaRequiredError(
          'CAPTCHA verification required. Please log in through the web interface first to clear this requirement.'
        )
      }

      // Handle "Shall Not Pass" IP blocking
      if (data.You === 'Shall Not Pass' || data.detail?.includes('Shall Not Pass') || 
          response.headers.get('you') === 'Shall Not Pass') {
        throw new MonarchIPBlockedError(
          'Your IP address has been temporarily blocked. Please wait some time before trying again, or try from a different network/IP address.'
        )
      }

      // Handle 403 MFA requirement
      if (response.status === 403) {
        throw new MonarchMFARequiredError('Multi-factor authentication required or invalid MFA code')
      }

      // Fall back to generic HTTP error handling
      handleHTTPResponse(response)
    }
    
    // Success case - parse the data as MFA response
    const mfaResponse = data as {
      token?: string
      id?: string
      user?: { id: string }
      expires_at?: string
    }

    if (!mfaResponse.token) {
      throw new MonarchAuthError('MFA authentication failed - no token received')
    }

    return {
      token: mfaResponse.token,
      userId: mfaResponse.id || mfaResponse.user?.id,
      expiresAt: mfaResponse.expires_at ? new Date(mfaResponse.expires_at).getTime() : undefined,
      deviceUuid
    }
  }

  private getUserAgent(): string {
    return 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36'
  }

  private prompt(rl: readline.Interface, question: string): Promise<string> {
    return new Promise(resolve => {
      rl.question(question, resolve)
    })
  }

  private promptPassword(_rl: readline.Interface, question: string): Promise<string> {
    return new Promise(resolve => {
      process.stdout.write(question)
      
      // Hide input
      const stdin = process.stdin
      stdin.setRawMode(true)
      stdin.resume()
      stdin.setEncoding('utf8')
      
      let password = ''
      
      const onData = (char: string) => {
        if (char === '\n' || char === '\r' || char === '\u0004') {
          // Enter or Ctrl+D
          stdin.setRawMode(false)
          stdin.pause()
          stdin.removeListener('data', onData)
          console.log()
          resolve(password)
        } else if (char === '\u0003') {
          // Ctrl+C
          stdin.setRawMode(false)
          stdin.pause()
          process.exit(1)
        } else if (char === '\u007f' || char === '\b') {
          // Backspace
          if (password.length > 0) {
            password = password.slice(0, -1)
            process.stdout.write('\b \b')
          }
        } else {
          password += char
          process.stdout.write('*')
        }
      }
      
      stdin.on('data', onData)
    })
  }
}
```

### lib/client/auth/CaptchaAvoidanceService.ts

```typescript
/**
 * CAPTCHA Avoidance Service
 * 
 * Implements aggressive rate limiting and session management to prevent CAPTCHA triggers
 */

export class CaptchaAvoidanceService {
  private static instance: CaptchaAvoidanceService | null = null
  private lastAuthTime: number = 0
  private authAttempts: number = 0
  private backoffMultiplier: number = 1
  // private readonly sessionCacheTime: number = 30 * 60 * 1000 // 30 minutes
  private maxAuthAttemptsPerHour: number = 3
  private authTimeWindow: number = 60 * 60 * 1000 // 1 hour

  // Track authentication attempts in the last hour
  private recentAuthAttempts: number[] = []

  private constructor() {}

  static getInstance(): CaptchaAvoidanceService {
    if (!CaptchaAvoidanceService.instance) {
      CaptchaAvoidanceService.instance = new CaptchaAvoidanceService()
    }
    return CaptchaAvoidanceService.instance
  }

  /**
   * Check if we should allow an authentication attempt
   */
  canAuthenticate(): boolean {
    const now = Date.now()
    
    // Clean old attempts (older than 1 hour)
    this.recentAuthAttempts = this.recentAuthAttempts.filter(
      time => now - time < this.authTimeWindow
    )

    // Check if we've exceeded max attempts per hour
    if (this.recentAuthAttempts.length >= this.maxAuthAttemptsPerHour) {
      const oldestAttempt = Math.min(...this.recentAuthAttempts)
      const timeUntilAllowed = this.authTimeWindow - (now - oldestAttempt)
      throw new Error(
        `Too many authentication attempts. Please wait ${Math.ceil(timeUntilAllowed / 1000 / 60)} minutes before trying again.`
      )
    }

    // Check minimum time between attempts
    const minTimeBetweenAuth = this.getMinTimeBetweenAuth()
    const timeSinceLastAuth = now - this.lastAuthTime
    
    if (timeSinceLastAuth < minTimeBetweenAuth) {
      const waitTime = minTimeBetweenAuth - timeSinceLastAuth
      throw new Error(
        `Rate limit protection: Please wait ${Math.ceil(waitTime / 1000)} seconds before authentication.`
      )
    }

    return true
  }

  /**
   * Record an authentication attempt
   */
  recordAuthAttempt(): void {
    const now = Date.now()
    this.lastAuthTime = now
    this.recentAuthAttempts.push(now)
    this.authAttempts++
  }

  /**
   * Record a CAPTCHA encounter - increase backoff significantly
   */
  recordCaptchaEncounter(): void {
    this.backoffMultiplier = Math.min(this.backoffMultiplier * 3, 10) // Max 10x multiplier
    console.warn(`🚫 CAPTCHA encountered. Increasing rate limit backoff to ${this.backoffMultiplier}x`)
  }

  /**
   * Record successful authentication - reduce backoff
   */
  recordSuccessfulAuth(): void {
    this.backoffMultiplier = Math.max(this.backoffMultiplier * 0.8, 1) // Slowly reduce
    console.log(`✅ Successful auth. Backoff multiplier now ${this.backoffMultiplier.toFixed(1)}x`)
  }

  /**
   * Get minimum time between authentication attempts (with backoff)
   */
  private getMinTimeBetweenAuth(): number {
    const baseDelay = 5 * 60 * 1000 // 5 minutes base
    return baseDelay * this.backoffMultiplier
  }

  /**
   * Get current status for debugging
   */
  getStatus(): {
    lastAuthTime: number
    timeSinceLastAuth: number
    minTimeBetweenAuth: number
    recentAttempts: number
    backoffMultiplier: number
    canAuthenticate: boolean
  } {
    const now = Date.now()
    const timeSinceLastAuth = now - this.lastAuthTime
    const minTimeBetweenAuth = this.getMinTimeBetweenAuth()
    
    return {
      lastAuthTime: this.lastAuthTime,
      timeSinceLastAuth,
      minTimeBetweenAuth,
      recentAttempts: this.recentAuthAttempts.length,
      backoffMultiplier: this.backoffMultiplier,
      canAuthenticate: timeSinceLastAuth >= minTimeBetweenAuth && this.recentAuthAttempts.length < this.maxAuthAttemptsPerHour
    }
  }

  /**
   * Reset the service (for testing purposes)
   */
  reset(): void {
    this.lastAuthTime = 0
    this.authAttempts = 0
    this.backoffMultiplier = 1
    this.recentAuthAttempts = []
  }
}
```

### lib/client/auth/CaptchaHandler.ts

```typescript
import * as readline from 'readline'

export class CaptchaHandler {
  /**
   * Handle CAPTCHA requirement by guiding user to web login
   */
  static async handleCaptchaRequired(isInteractive: boolean = true): Promise<void> {
    const message = `
🚫 CAPTCHA verification is required to proceed.

MonarchMoney has temporarily blocked API access and requires web browser verification.

To resolve this:
1. Open your web browser
2. Go to: https://app.monarchmoney.com/login
3. Log in with your credentials
4. Complete any CAPTCHA challenges shown
5. Once logged in successfully, you can return to use this library

This security measure will automatically clear after successful web login.
`

    console.log(message)

    if (isInteractive) {
      return this.waitForUserConfirmation()
    } else {
      throw new Error('CAPTCHA verification required - please login via web browser first')
    }
  }

  /**
   * Wait for user to confirm they've completed web login
   */
  private static async waitForUserConfirmation(): Promise<void> {
    const rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout
    })

    return new Promise((resolve) => {
      const ask = () => {
        rl.question('\nHave you completed the web login? (y/n/skip): ', (answer) => {
          const response = answer.toLowerCase().trim()
          
          if (response === 'y' || response === 'yes') {
            console.log('✅ Great! Attempting to continue with API login...')
            rl.close()
            resolve()
          } else if (response === 'skip' || response === 's') {
            console.log('⏭️ Skipping CAPTCHA resolution - this may fail')
            rl.close()
            resolve()
          } else if (response === 'n' || response === 'no') {
            console.log('⏳ Waiting for web login completion...')
            setTimeout(ask, 2000)
          } else {
            console.log('Please answer with y/yes, n/no, or skip')
            ask()
          }
        })
      }
      ask()
    })
  }

  /**
   * Check if we should retry after CAPTCHA
   */
  static shouldRetryAfterCaptcha(retryCount: number, maxRetries: number = 3): boolean {
    return retryCount < maxRetries
  }

  /**
   * Get retry delay after CAPTCHA (exponential backoff)
   */
  static getCaptchaRetryDelay(retryCount: number): number {
    return Math.min(1000 * Math.pow(2, retryCount), 10000) // Max 10 seconds
  }
}
```

### lib/client/auth/DirectAuthenticationService.ts

```typescript
import * as totp from 'otplib'
import fetch from 'node-fetch'
import { SessionStorage } from './SessionStorage'
// import { CaptchaAvoidanceService } from './CaptchaAvoidanceService'
import { logger, MonarchAuthError, EncryptionService } from '../../utils'
import { SessionInfo } from '../../types'

export interface DirectLoginOptions {
  email: string
  password: string
  mfaSecretKey: string
  saveSession?: boolean
}

/**
 * Direct authentication service that exactly replicates the working raw approach
 * This bypasses all the complex retry/error handling to ensure authentication works
 */
export class DirectAuthenticationService {
  private baseUrl: string
  private sessionStorage: SessionStorage

  constructor(
    baseUrl: string = 'https://api.monarchmoney.com',
    sessionStorage?: SessionStorage
  ) {
    this.baseUrl = baseUrl
    this.sessionStorage = sessionStorage || new SessionStorage()
  }

  /**
   * Direct login that exactly matches our working test
   */
  async login(options: DirectLoginOptions): Promise<void> {
    const { email, password, mfaSecretKey, saveSession = true } = options

    // Generate device UUID
    const deviceUuid = EncryptionService.generateDeviceUUID()
    
    // Generate TOTP code
    const mfaCode = totp.authenticator.generate(mfaSecretKey)
    logger.debug('Generated TOTP code for direct login')

    // Prepare login data (exactly as working test)
    const loginData = {
      username: email,
      password,
      trusted_device: true,
      supports_mfa: true,
      supports_email_otp: true,
      supports_recaptcha: true,
      totp: mfaCode
    }

    // Prepare headers (exactly as working test)
    const headers = {
      'Accept': 'application/json',
      'Client-Platform': 'web',
      'Content-Type': 'application/json',
      'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
      'device-uuid': deviceUuid,
      'Origin': 'https://app.monarchmoney.com',
      'x-cio-client-platform': 'web',
      'x-cio-site-id': '2598be4aa410159198b2',
      'x-gist-user-anonymous': 'false'
    }

    logger.debug('Making direct authentication request...')

    try {
      const response = await fetch(`${this.baseUrl}/auth/login/`, {
        method: 'POST',
        headers,
        body: JSON.stringify(loginData)
      })

      logger.debug(`Direct auth response: ${response.status} ${response.statusText}`)

      if (response.status === 200) {
        const data = await response.json() as any
        logger.debug('Direct authentication successful')

        if (!data.token) {
          throw new MonarchAuthError('Login successful but no token received')
        }

        // Save session
        if (saveSession) {
          this.sessionStorage.saveSession(data.token, {
            email,
            userId: data.id,
            expiresAt: data.expires_at ? new Date(data.expires_at).getTime() : undefined,
            deviceUuid
          })
        }

        logger.info('Direct login successful')
        return

      } else {
        // Handle error response
        const errorText = await response.text()
        logger.error(`Direct auth failed: ${response.status} ${response.statusText}`)
        logger.error('Error response:', errorText)

        let errorData: any
        try {
          errorData = JSON.parse(errorText)
        } catch (e) {
          throw new MonarchAuthError(`Authentication failed: ${response.status} ${response.statusText}`)
        }

        // Handle specific errors
        if (errorData.You === 'Shall Not Pass') {
          throw new MonarchAuthError('IP address temporarily blocked. Please wait or try from different network.')
        }

        if (errorData.error_code === 'CAPTCHA_REQUIRED') {
          throw new MonarchAuthError('CAPTCHA required. Please login via web browser first.')
        }

        throw new MonarchAuthError(`Authentication failed: ${errorData.detail || response.statusText}`)
      }

    } catch (error) {
      if (error instanceof MonarchAuthError) {
        throw error
      }
      logger.error('Direct authentication network error:', error)
      throw new MonarchAuthError(`Network error during authentication: ${(error as Error).message}`)
    }
  }

  getSessionInfo(): SessionInfo {
    return this.sessionStorage.getSessionInfo()
  }

  getToken(): string | null {
    return this.sessionStorage.getToken()
  }

  hasValidSession(): boolean {
    return this.sessionStorage.hasValidSession()
  }

  deleteSession(): void {
    this.sessionStorage.deleteSession()
  }
}
```

### lib/client/auth/SessionStorage.ts

```typescript
import * as fs from 'fs'
import * as path from 'path'
import * as os from 'os'
import { EncryptionService } from '../../utils/encryption'
import { logger } from '../../utils'
import { MonarchConfigError } from '../../utils/errors'
import { SessionInfo } from '../../types'

interface SessionData {
  token: string
  userId?: string
  email?: string
  createdAt: number
  lastValidated?: number
  expiresAt?: number
  deviceUuid?: string
}

export class SessionStorage {
  private sessionDir: string
  private sessionFile: string
  private encryptionKey?: string
  private currentSession?: SessionData

  constructor(encryptionKey?: string, sessionDir?: string) {
    this.encryptionKey = encryptionKey
    this.sessionDir = sessionDir || path.join(os.homedir(), '.mm')
    this.sessionFile = path.join(this.sessionDir, 'session.json')
    
    this.ensureSessionDir()
  }

  private ensureSessionDir(): void {
    try {
      if (!fs.existsSync(this.sessionDir)) {
        fs.mkdirSync(this.sessionDir, { recursive: true, mode: 0o700 })
      }
    } catch (error) {
      logger.warn('Failed to create session directory', error)
    }
  }

  saveSession(
    token: string,
    options: {
      userId?: string
      email?: string
      expiresAt?: number
      deviceUuid?: string
    } = {}
  ): void {
    const sessionData: SessionData = {
      token,
      userId: options.userId,
      email: options.email,
      createdAt: Date.now(),
      expiresAt: options.expiresAt,
      deviceUuid: options.deviceUuid || EncryptionService.generateDeviceUUID()
    }

    try {
      let data: string

      if (this.encryptionKey) {
        // Encrypt session data
        data = EncryptionService.encrypt(JSON.stringify(sessionData), this.encryptionKey)
      } else {
        data = JSON.stringify(sessionData)
      }

      fs.writeFileSync(this.sessionFile, data, { mode: 0o600 })
      this.currentSession = sessionData
      
      logger.debug('Session saved successfully')
    } catch (error) {
      logger.error('Failed to save session', error)
      throw new MonarchConfigError(
        `Failed to save session: ${error instanceof Error ? error.message : 'Unknown error'}`
      )
    }
  }

  loadSession(): SessionData | null {
    if (this.currentSession && !this.isSessionExpired(this.currentSession)) {
      return this.currentSession
    }

    try {
      if (!fs.existsSync(this.sessionFile)) {
        logger.debug('No session file found')
        return null
      }

      const data = fs.readFileSync(this.sessionFile, 'utf8')
      let sessionData: SessionData

      if (this.encryptionKey) {
        // Decrypt session data
        const decryptedData = EncryptionService.decrypt(data, this.encryptionKey)
        sessionData = JSON.parse(decryptedData)
      } else {
        sessionData = JSON.parse(data)
      }

      // Validate session structure
      if (!sessionData.token || !sessionData.createdAt) {
        logger.warn('Invalid session data structure')
        this.deleteSession()
        return null
      }

      // Check if session is expired
      if (this.isSessionExpired(sessionData)) {
        logger.debug('Session expired, removing')
        this.deleteSession()
        return null
      }

      this.currentSession = sessionData
      logger.debug('Session loaded successfully')
      return sessionData

    } catch (error) {
      logger.error('Failed to load session', error)
      // Remove corrupted session file
      this.deleteSession()
      return null
    }
  }

  deleteSession(): void {
    try {
      if (fs.existsSync(this.sessionFile)) {
        fs.unlinkSync(this.sessionFile)
      }
      this.currentSession = undefined
      logger.debug('Session deleted')
    } catch (error) {
      logger.error('Failed to delete session file', error)
    }
  }

  hasValidSession(): boolean {
    const session = this.loadSession()
    return session !== null && !this.isSessionExpired(session)
  }

  getSessionInfo(): SessionInfo {
    const session = this.loadSession()
    
    if (!session) {
      return {
        isValid: false,
        isStale: true
      }
    }

    const isExpired = this.isSessionExpired(session)
    const isStale = this.isSessionStale(session)

    return {
      isValid: !isExpired,
      createdAt: new Date(session.createdAt).toISOString(),
      lastValidated: session.lastValidated ? new Date(session.lastValidated).toISOString() : undefined,
      isStale,
      expiresAt: session.expiresAt ? new Date(session.expiresAt).toISOString() : undefined,
      token: session.token,
      userId: session.userId,
      email: session.email,
      deviceUuid: session.deviceUuid
    }
  }

  updateLastValidated(): void {
    if (this.currentSession) {
      this.currentSession.lastValidated = Date.now()
      this.saveSession(this.currentSession.token, {
        userId: this.currentSession.userId,
        email: this.currentSession.email,
        expiresAt: this.currentSession.expiresAt,
        deviceUuid: this.currentSession.deviceUuid
      })
    }
  }

  getToken(): string | null {
    const session = this.loadSession()
    return session?.token || null
  }

  getDeviceUuid(): string | null {
    const session = this.loadSession()
    return session?.deviceUuid || null
  }

  getUserId(): string | null {
    const session = this.loadSession()
    return session?.userId || null
  }

  getEmail(): string | null {
    const session = this.loadSession()
    return session?.email || null
  }

  private isSessionExpired(session: SessionData): boolean {
    if (!session.expiresAt) {
      // If no expiration date, consider session valid for 7 days
      const maxAge = 7 * 24 * 60 * 60 * 1000 // 7 days
      return Date.now() - session.createdAt > maxAge
    }
    
    return Date.now() > session.expiresAt
  }

  private isSessionStale(session: SessionData): boolean {
    // Consider session stale if not validated in last hour
    const staleThreshold = 60 * 60 * 1000 // 1 hour
    const lastCheck = session.lastValidated || session.createdAt
    return Date.now() - lastCheck > staleThreshold
  }

  // Legacy support for pickle-like sessions (from Python library)
  loadLegacySession(): SessionData | null {
    const legacyFile = path.join(this.sessionDir, 'mm_session.pickle')
    
    try {
      if (!fs.existsSync(legacyFile)) {
        return null
      }

      // For now, we can't directly read pickle files
      // This would need a Python interop or manual conversion
      logger.warn('Legacy pickle session found but cannot be read directly')
      return null
    } catch (error) {
      logger.error('Failed to load legacy session', error)
      return null
    }
  }

  // Migration utility
  migrateFromLegacy(): boolean {
    // This would be used to migrate from the Python library's pickle format
    // For now, just return false to indicate no migration was performed
    return false
  }
}
```

### lib/client/auth/index.ts

```typescript
export { AuthenticationService } from './AuthenticationService'
export { SessionStorage } from './SessionStorage'
export type { LoginOptions, MFAOptions } from './AuthenticationService'
```

### lib/client/graphql/GraphQLClient.ts

```typescript
import fetch from 'node-fetch'
import { 
  logger, 
  MonarchGraphQLError, 
  MonarchAPIError,
  handleHTTPResponse, 
  retryWithBackoff 
} from '../../utils'
import { GraphQLResponse, GraphQLError } from '../../types'
import { AuthenticationService } from '../auth'
import { MultiLevelCache } from '../../cache'

export interface GraphQLRequestOptions {
  cache?: boolean
  cacheTTL?: number
  timeout?: number
  retries?: number
}

export class GraphQLClient {
  private baseUrl: string
  private auth: AuthenticationService
  private cache?: MultiLevelCache
  private timeout: number
  private lastRequestTime = 0
  private readonly minRequestInterval = 250 // 250ms for more human-like behavior
  private readonly burstLimit = 5 // Max requests in burst
  private requestTimes: number[] = []
  
  // Enhanced performance features
  private requestDeduplication = new Map<string, Promise<unknown>>()
  private requestQueue: Array<{ resolve: Function; reject: Function; execute: Function }> = []
  private isProcessingQueue = false
  private readonly maxConcurrentRequests = 3
  private activeRequestCount = 0

  constructor(
    baseUrl: string,
    auth: AuthenticationService,
    cache?: MultiLevelCache,
    timeout: number = 30000
  ) {
    this.baseUrl = `${baseUrl}/graphql`
    this.auth = auth
    this.cache = cache
    this.timeout = timeout
  }

  async query<T = unknown>(
    query: string,
    variables?: Record<string, unknown>,
    options: GraphQLRequestOptions = {}
  ): Promise<T> {
    const {
      cache = true,
      cacheTTL,
      timeout = this.timeout,
      retries = 3
    } = options

    // Generate cache key
    const cacheKey = cache && this.cache ? 
      this.generateCacheKey('query', query, variables) : null

    // Try cache first
    if (cacheKey && this.cache) {
      const cached = this.cache.get<T>(cacheKey)
      if (cached !== undefined) {
        logger.debug(`GraphQL cache HIT: ${cacheKey}`)
        return cached
      }
    }

    // Request deduplication - check if identical request is in progress
    const deduplicationKey = this.generateCacheKey('query', query, variables)
    if (this.requestDeduplication.has(deduplicationKey)) {
      logger.debug(`Request deduplication HIT: ${deduplicationKey}`)
      return this.requestDeduplication.get(deduplicationKey) as Promise<T>
    }

    // Create and store deduplication promise
    const requestPromise = this.executeWithQueue<T>(async () => {
      return retryWithBackoff(async () => {
        return this.executeQuery<T>(query, variables, timeout)
      }, retries)
    })

    this.requestDeduplication.set(deduplicationKey, requestPromise)

    try {
      const result = await requestPromise

      // Cache result
      if (cacheKey && this.cache && result) {
        this.cache.set(cacheKey, result, cacheTTL)
        logger.debug(`GraphQL cache SET: ${cacheKey}`)
      }

      return result
    } finally {
      // Clean up deduplication entry
      this.requestDeduplication.delete(deduplicationKey)
    }
  }

  async mutation<T = unknown>(
    mutation: string,
    variables?: Record<string, unknown>,
    options: GraphQLRequestOptions = {}
  ): Promise<T> {
    const { timeout = this.timeout, retries = 3 } = options

    // Execute mutation with queue management
    const result = await this.executeWithQueue<T>(async () => {
      return retryWithBackoff(async () => {
        return this.executeQuery<T>(mutation, variables, timeout)
      }, retries)
    })

    // Invalidate related cache entries for mutations
    if (this.cache) {
      this.invalidateMutationCache(mutation, variables)
    }

    return result
  }

  private async rateLimit(): Promise<void> {
    const now = Date.now()
    
    // Clean old request times (older than 1 minute)
    this.requestTimes = this.requestTimes.filter(time => now - time < 60000)
    
    // Check burst limit - if we've made too many requests recently, wait longer
    if (this.requestTimes.length >= this.burstLimit) {
      const oldestRecentRequest = Math.min(...this.requestTimes)
      const waitTime = 60000 - (now - oldestRecentRequest) + 100 // Wait until burst window resets
      if (waitTime > 0) {
        logger.debug(`Rate limit burst protection: waiting ${waitTime}ms`)
        await new Promise(resolve => setTimeout(resolve, waitTime))
      }
    }
    
    // Standard rate limiting
    const timeSinceLastRequest = now - this.lastRequestTime
    if (timeSinceLastRequest < this.minRequestInterval) {
      const sleepTime = this.minRequestInterval - timeSinceLastRequest
      logger.debug(`Rate limit: waiting ${sleepTime}ms`)
      await new Promise(resolve => setTimeout(resolve, sleepTime))
    }
    
    // Add some randomness to make it more human-like (±50ms)
    const jitter = Math.random() * 100 - 50
    if (jitter > 0) {
      await new Promise(resolve => setTimeout(resolve, jitter))
    }
    
    this.lastRequestTime = Date.now()
    this.requestTimes.push(this.lastRequestTime)
  }

  private async executeQuery<T>(
    query: string,
    variables?: Record<string, unknown>,
    _timeout?: number
  ): Promise<T> {
    // Add rate limiting BEFORE the request like Python library
    await this.rateLimit()
    
    // Ensure we have a valid session
    await this.auth.ensureValidSession()
    
    const token = this.auth.getToken()
    const deviceUuid = this.auth.getDeviceUuid()
    
    if (!token) {
      throw new MonarchAPIError('No authentication token available')
    }

    const requestBody = {
      query: query.trim(),
      variables: variables || {},
      operationName: null // The web UI sends null for operationName when not specified
    }

    const requestHeaders = {
      'Content-Type': 'application/json',
      'Authorization': `Token ${token}`,
      'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36',
      'Accept': 'application/json',
      'Client-Platform': 'web', // Fixed: match Python case exactly
      'Origin': 'https://app.monarchmoney.com',
      'device-uuid': deviceUuid || this.auth.getDeviceUuid() || 'unknown',
      'x-cio-client-platform': 'web',
      'x-cio-site-id': '2598be4aa410159198b2',
      'x-gist-user-anonymous': 'false'
    }

    // Debug: Log GraphQL request details
    const safeHeaders = { ...requestHeaders }
    if (safeHeaders.Authorization) {
      safeHeaders.Authorization = 'Token ***'
    }
    logger.debug('GraphQL Request Details:', {
      url: this.baseUrl,
      headers: safeHeaders,
      body: requestBody
    })

    const response = await fetch(this.baseUrl, {
      method: 'POST',
      headers: requestHeaders,
      body: JSON.stringify(requestBody)
    })

    // Debug: Log response details
    logger.debug(`GraphQL Response: ${response.status} ${response.statusText}`)

    // Get response text first to log it, then handle errors
    const responseText = await response.text()
    logger.debug('GraphQL Response Body:', responseText)

    if (response.status >= 400) {
      handleHTTPResponse(response)
    }

    let data: GraphQLResponse<T>
    try {
      data = JSON.parse(responseText) as GraphQLResponse<T>
    } catch (parseError) {
      logger.error('Failed to parse GraphQL response as JSON:', parseError)
      throw new MonarchAPIError(`Invalid JSON response: ${responseText}`)
    }

    if (data.errors && data.errors.length > 0) {
      this.handleGraphQLErrors(data.errors)
    }

    if (!data.data) {
      throw new MonarchGraphQLError('No data returned from GraphQL query')
    }

    return data.data
  }

  private handleGraphQLErrors(errors: GraphQLError[]): never {
    const firstError = errors[0]
    const message = firstError.message || 'GraphQL error occurred'

    // Check for authentication errors
    if (message.toLowerCase().includes('unauthorized') || 
        message.toLowerCase().includes('authentication') ||
        message.toLowerCase().includes('token')) {
      // Clear session and throw auth error
      this.auth.deleteSession()
      throw new MonarchAPIError('Authentication failed - session expired', 401)
    }

    // Log all errors for debugging
    logger.error('GraphQL errors:', errors)

    throw new MonarchGraphQLError(message, errors)
  }

  private generateCacheKey(
    type: 'query' | 'mutation',
    operation: string,
    variables?: Record<string, unknown>
  ): string {
    const operationName = this.extractOperationName(operation) || type
    
    if (!variables || Object.keys(variables).length === 0) {
      return operationName
    }

    // Sort variables for consistent caching
    const sortedVars = Object.keys(variables)
      .sort()
      .reduce((sorted, key) => {
        sorted[key] = variables[key]
        return sorted
      }, {} as Record<string, unknown>)

    return `${operationName}:${JSON.stringify(sortedVars)}`
  }

  private extractOperationName(operation: string): string | null {
    // Extract operation name from GraphQL query/mutation
    const match = operation.match(/(?:query|mutation)\s+(\w+)/)
    return match ? match[1] : null
  }

  private invalidateMutationCache(mutation: string, variables?: Record<string, unknown>): void {
    if (!this.cache) return

    const operationName = this.extractOperationName(mutation)
    if (!operationName) return

    // Invalidation patterns based on mutation type
    const invalidationPatterns: string[] = []

    if (operationName.toLowerCase().includes('transaction')) {
      invalidationPatterns.push(
        '^GetTransactions',
        '^GetTransactionsSummary',
        '^GetCashflow'
      )

      // If account-specific, invalidate account-related cache
      if (variables?.accountId) {
        invalidationPatterns.push(`GetAccount.*${variables.accountId}`)
      }
    }

    if (operationName.toLowerCase().includes('account')) {
      invalidationPatterns.push(
        '^GetAccounts',
        '^GetNetWorth',
        '^GetAccountHistory'
      )
    }

    if (operationName.toLowerCase().includes('budget')) {
      invalidationPatterns.push(
        '^GetBudgets',
        '^GetCashflow'
      )
    }

    if (operationName.toLowerCase().includes('category')) {
      invalidationPatterns.push(
        '^GetTransactionCategories',
        '^GetCategoryGroups'
      )
    }

    // Execute invalidations
    for (const pattern of invalidationPatterns) {
      const invalidated = this.cache.invalidatePattern(new RegExp(pattern))
      if (invalidated > 0) {
        logger.debug(`Invalidated ${invalidated} cache entries matching ${pattern}`)
      }
    }
  }

  // Batch multiple queries
  async batchQuery<T = unknown>(
    queries: Array<{
      query: string
      variables?: Record<string, unknown>
      operationName?: string
    }>,
    options: GraphQLRequestOptions = {}
  ): Promise<T[]> {
    const { timeout: _timeout = this.timeout, retries: _retries = 3 } = options

    // Execute queries in parallel
    const promises = queries.map(({ query, variables, operationName: _operationName }) => 
      this.query<T>(query, variables, { ...options, cache: false })
    )

    const results = await Promise.allSettled(promises)

    // Check for failures
    const failures = results
      .map((result, index) => ({ result, index }))
      .filter(({ result }) => result.status === 'rejected')

    if (failures.length > 0) {
      logger.warn(`${failures.length} out of ${queries.length} batch queries failed`)
      
      // If more than half failed, throw the first error
      if (failures.length > queries.length / 2) {
        const firstFailure = failures[0]
        if (firstFailure.result.status === 'rejected') {
          throw (firstFailure.result as PromiseRejectedResult).reason
        }
      }
    }

    // Return successful results (with undefined for failures)
    return results.map(result => 
      result.status === 'fulfilled' ? result.value : undefined
    ) as T[]
  }

  // Execute raw GraphQL with minimal processing
  async raw<T = unknown>(
    query: string,
    variables?: Record<string, unknown>
  ): Promise<GraphQLResponse<T>> {
    // Add rate limiting BEFORE the request like Python library
    await this.rateLimit()
    
    await this.auth.ensureValidSession()
    
    const token = this.auth.getToken()
    const deviceUuid = this.auth.getDeviceUuid()
    
    if (!token) {
      throw new MonarchAPIError('No authentication token available')
    }

    const response = await fetch(this.baseUrl, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Token ${token}`,
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36',
        'Accept': 'application/json',
        'Client-Platform': 'web', // Fixed: match Python case exactly
        'Origin': 'https://app.monarchmoney.com',
        'device-uuid': deviceUuid || this.auth.getDeviceUuid() || 'unknown',
        'x-cio-client-platform': 'web',
        'x-cio-site-id': '2598be4aa410159198b2',
        'x-gist-user-anonymous': 'false'
      },
      body: JSON.stringify({
        query: query.trim(),
        variables: variables || {}
      })
    })

    handleHTTPResponse(response)

    return await response.json() as GraphQLResponse<T>
  }

  // Clear all cached GraphQL responses
  clearCache(): void {
    this.cache?.clear()
    logger.debug('GraphQL cache cleared')
  }

  // Execute request with concurrency control and queue management
  private async executeWithQueue<T>(execute: () => Promise<T>): Promise<T> {
    // If under concurrency limit, execute immediately
    if (this.activeRequestCount < this.maxConcurrentRequests) {
      this.activeRequestCount++
      try {
        const result = await execute()
        return result
      } finally {
        this.activeRequestCount--
        // Process queued requests
        this.processQueue()
      }
    }

    // Otherwise queue the request
    return new Promise<T>((resolve, reject) => {
      this.requestQueue.push({
        resolve,
        reject,
        execute: async () => {
          try {
            const result = await execute()
            resolve(result)
          } catch (error) {
            reject(error)
          }
        }
      })
    })
  }

  private processQueue(): void {
    if (this.isProcessingQueue || this.requestQueue.length === 0) {
      return
    }

    this.isProcessingQueue = true

    // Process requests while under concurrency limit
    while (this.requestQueue.length > 0 && this.activeRequestCount < this.maxConcurrentRequests) {
      const request = this.requestQueue.shift()
      if (request) {
        this.activeRequestCount++
        
        // Execute request asynchronously
        request.execute().finally(() => {
          this.activeRequestCount--
          // Continue processing queue
          setImmediate(() => this.processQueue())
        })
      }
    }

    this.isProcessingQueue = false
  }

  // Advanced analytics for performance monitoring
  getPerformanceStats(): {
    cacheStats: ReturnType<MultiLevelCache['getStats']> | null
    requestStats: {
      activeRequests: number
      queuedRequests: number
      deduplicatedRequests: number
      averageRequestInterval: number
      burstProtectionEngagements: number
    }
  } {
    // Calculate average request interval from recent requests
    const recentRequests = this.requestTimes.slice(-10)
    let averageInterval = 0
    if (recentRequests.length > 1) {
      const intervals = []
      for (let i = 1; i < recentRequests.length; i++) {
        intervals.push(recentRequests[i] - recentRequests[i - 1])
      }
      averageInterval = intervals.reduce((sum, interval) => sum + interval, 0) / intervals.length
    }

    return {
      cacheStats: this.cache?.getStats() || null,
      requestStats: {
        activeRequests: this.activeRequestCount,
        queuedRequests: this.requestQueue.length,
        deduplicatedRequests: this.requestDeduplication.size,
        averageRequestInterval: Math.round(averageInterval),
        burstProtectionEngagements: 0 // Could add counter for this
      }
    }
  }

  // Get cache statistics (backward compatibility)
  getCacheStats(): ReturnType<MultiLevelCache['getStats']> | null {
    return this.cache?.getStats() || null
  }

  // Preload common queries for better performance
  async preloadCommonQueries(): Promise<void> {
    const commonQueries = [
      { query: 'query GetMe { me { id email displayName } }' },
      { query: 'query GetCategories { categories { id name icon } }' },
      { query: 'query GetAccounts { accounts { id displayName displayType } }' }
    ]

    logger.debug('Preloading common queries for better performance...')
    
    const preloadPromises = commonQueries.map(({ query }) => 
      this.query(query, {}, { cache: true, cacheTTL: 300000 }) // 5 min cache
        .catch(error => {
          logger.debug(`Preload failed for query: ${error.message}`)
          return null
        })
    )

    await Promise.allSettled(preloadPromises)
    logger.debug('Common queries preloaded')
  }
}
```

### lib/client/graphql/index.ts

```typescript
export { GraphQLClient } from './GraphQLClient'
export type { GraphQLRequestOptions } from './GraphQLClient'
export * from './operations'
```

### lib/client/graphql/operations.ts

```typescript
/**
 * GraphQL Operations with Context Optimization
 *
 * All queries now support verbosity levels for optimal context usage:
 * - ultra-light: Essential fields only (~60-80 chars per item)
 * - light: Moderate detail (~180-220 chars per item)
 * - standard: Full detail (original query complexity)
 */

// =============================================================================
// ACCOUNT OPERATIONS
// =============================================================================

// Ultra-light accounts (essential fields only)
export const GET_ACCOUNTS_ULTRA_LIGHT = `
  query GetAccountsUltraLight {
    accounts {
      id
      displayName
      currentBalance
      type {
        name
      }
    }
  }
`;

// Light accounts (moderate detail)
export const GET_ACCOUNTS_LIGHT = `
  query GetAccountsLight {
    accounts {
      id
      displayName
      currentBalance
      mask
      isHidden
      includeInNetWorth
      updatedAt
      type {
        name
        display
      }
      institution {
        name
      }
    }
  }
`;

// Standard accounts (full detail - original complexity)
export const GET_ACCOUNT_DETAILS = `
  query Common_AccountDetails_getAccount($id: UUID!) {
    account(id: $id) {
      id
      displayName
      syncDisabled
      deactivatedAt
      isHidden
      isAsset
      mask
      createdAt
      updatedAt
      displayLastUpdatedAt
      currentBalance
      displayBalance
      includeInNetWorth
      hideFromList
      hideTransactionsFromReports
      includeBalanceInNetWorth
      includeInGoalBalance
      dataProvider
      dataProviderAccountId
      isManual
      transactionsCount
      holdingsCount
      manualInvestmentsTrackingMethod
      order
      logoUrl
      type {
        name
        display
        __typename
      }
      subtype {
        name
        display
        __typename
      }
      credential {
        id
        updateRequired
        disconnectedFromDataProviderAt
        dataProvider
        __typename
      }
      institution {
        id
        name
        __typename
      }
      __typename
    }
  }
`;

export const GET_ACCOUNTS = `
  query GetAccounts {
    accounts {
      id
      displayName
      syncDisabled
      deactivatedAt
      isHidden
      isAsset
      mask
      createdAt
      updatedAt
      displayLastUpdatedAt
      currentBalance
      displayBalance
      includeInNetWorth
      hideFromList
      hideTransactionsFromReports
      includeBalanceInNetWorth
      includeInGoalBalance
      dataProvider
      dataProviderAccountId
      isManual
      transactionsCount
      holdingsCount
      manualInvestmentsTrackingMethod
      order
      logoUrl
      type {
        name
        display
        __typename
      }
      subtype {
        name
        display
        __typename
      }
      credential {
        id
        updateRequired
        disconnectedFromDataProviderAt
        dataProvider
        __typename
      }
      institution {
        id
        name
        __typename
      }
      __typename
    }
  }
`;

// =============================================================================
// TRANSACTION OPERATIONS
// =============================================================================

// Ultra-light transactions (minimal fields)
export const GET_TRANSACTIONS_ULTRA_LIGHT = `
  query GetTransactionsUltraLight(
    $offset: Int,
    $limit: Int,
    $filters: TransactionFilterInput,
    $orderBy: TransactionOrdering
  ) {
    allTransactions(filters: $filters) {
      results(offset: $offset, limit: $limit, orderBy: $orderBy) {
        id
        amount
        date
        merchant {
          name
        }
        account {
          displayName
        }
      }
    }
  }
`;

// Light transactions (moderate detail)
export const GET_TRANSACTIONS_LIGHT = `
  query GetTransactionsLight(
    $offset: Int,
    $limit: Int,
    $filters: TransactionFilterInput,
    $orderBy: TransactionOrdering
  ) {
    allTransactions(filters: $filters) {
      results(offset: $offset, limit: $limit, orderBy: $orderBy) {
        id
        amount
        date
        pending
        needsReview
        category {
          id
          name
        }
        merchant {
          name
        }
        account {
          id
          displayName
          mask
        }
      }
    }
  }
`;

// Standard transactions (full detail - original complexity)
export const GET_TRANSACTIONS = `
  query GetTransactions(
    $offset: Int,
    $limit: Int,
    $filters: TransactionFilterInput,
    $orderBy: TransactionOrdering
  ) {
    allTransactions(filters: $filters) {
      totalCount
      results(offset: $offset, limit: $limit, orderBy: $orderBy) {
        id
        amount
        date
        hideFromReports
        plaidName
        pending
        reviewStatus
        needsReview
        dataProvider
        dataProviderDescription
        isRecurring
        notes
        isReviewed
        attachments {
          id
          extension
          filename
          publicId
          sizeBytes
          type
          __typename
        }
        category {
          id
          name
          group {
            id
            type
            __typename
          }
          __typename
        }
        merchant {
          id
          name
          transactionsCount
          __typename
        }
        account {
          id
          displayName
          mask
          institution {
            name
            __typename
          }
          __typename
        }
        tags {
          id
          name
          color
          order
          __typename
        }
        __typename
      }
      __typename
    }
  }
`;

// =============================================================================
// SMART SEARCH OPERATIONS
// =============================================================================

export const SMART_TRANSACTION_SEARCH = `
  query SmartTransactionSearch(
    $search: String,
    $limit: Int = 10,
    $startDate: String,
    $endDate: String,
    $minAmount: Float,
    $maxAmount: Float,
    $accountIds: [ID!],
    $categoryIds: [ID!]
  ) {
    allTransactions(filters: {
      search: $search,
      startDate: $startDate,
      endDate: $endDate,
      minAmount: $minAmount,
      maxAmount: $maxAmount,
      accountIds: $accountIds,
      categoryIds: $categoryIds,
      transactionVisibility: non_hidden_transactions_only
    }) {
      totalCount
      results(limit: $limit, orderBy: DATE_DESC) {
        id
        amount
        date
        merchant {
          name
        }
        category {
          name
        }
        account {
          displayName
          mask
        }
      }
    }
  }
`;

// =============================================================================
// CATEGORY OPERATIONS
// =============================================================================

export const GET_TRANSACTION_CATEGORIES = `
  query GetTransactionCategories {
    categories {
      id
      name
      icon
      group {
        id
        name
        type
        __typename
      }
      __typename
    }
  }
`;

export const GET_CATEGORIES_LIGHT = `
  query GetCategoriesLight {
    categories {
      id
      name
      icon
      group {
        name
      }
    }
  }
`;

// =============================================================================
// BUDGET OPERATIONS
// =============================================================================

export const GET_BUDGETS = `
  query GetBudgets(
    $startDate: String,
    $endDate: String
  ) {
    budgets(
      startDate: $startDate,
      endDate: $endDate
    ) {
      categories {
        id
        name
        budgetAmount
        spentAmount
        percentSpent
        rolloverEnabled
        rolloverAmount
        isIncome
        isTransfer
        __typename
      }
      __typename
    }
  }
`;

export const GET_BUDGETS_LIGHT = `
  query GetBudgetsLight(
    $startDate: String,
    $endDate: String
  ) {
    budgets(
      startDate: $startDate,
      endDate: $endDate
    ) {
      categories {
        id
        name
        budgetAmount
        spentAmount
        percentSpent
      }
    }
  }
`;

// =============================================================================
// SUMMARY OPERATIONS (Ultra-compact responses)
// =============================================================================

export const GET_QUICK_FINANCIAL_OVERVIEW = `
  query GetQuickFinancialOverview {
    accounts {
      currentBalance
      includeInNetWorth
    }
  }
`;

export const GET_SPENDING_BY_CATEGORY_SUMMARY = `
  query GetSpendingByCategorySummary(
    $startDate: String,
    $endDate: String,
    $limit: Int = 5
  ) {
    allTransactions(filters: {
      startDate: $startDate,
      endDate: $endDate,
      transactionVisibility: non_hidden_transactions_only
    }) {
      results(limit: 1000, orderBy: DATE_DESC) {
        amount
        category {
          name
        }
      }
    }
  }
`;

export const GET_ACCOUNT_BALANCE_TRENDS = `
  query GetAccountBalanceTrends {
    accounts {
      displayName
      currentBalance
      type {
        name
      }
      updatedAt
    }
  }
`;

// =============================================================================
// OTHER OPERATIONS (kept from original)
// =============================================================================

export const GET_ACCOUNT_TYPE_OPTIONS = `
  query GetAccountTypeOptions {
    accountTypeOptions {
      accountTypes {
        id
        name
        display
        group
        __typename
      }
      accountSubtypes {
        id
        name
        display
        accountTypeId
        __typename
      }
      __typename
    }
  }
`;

export const GET_NET_WORTH_HISTORY = `
  query Common_GetAggregateSnapshots($filters: AggregateSnapshotFilters) {
    aggregateSnapshots(filters: $filters) {
      date
      balance
      assetsBalance
      liabilitiesBalance
      __typename
    }
  }
`;

// =============================================================================
// VERBOSITY UTILITIES
// =============================================================================

export type VerbosityLevel = 'ultra-light' | 'light' | 'standard';

/**
 * Select appropriate queries based on verbosity level
 */
export function getQueryForVerbosity(queryType: 'accounts' | 'transactions' | 'categories' | 'budgets', verbosity: VerbosityLevel): string {
  switch (queryType) {
    case 'accounts':
      if (verbosity === 'ultra-light') return GET_ACCOUNTS_ULTRA_LIGHT;
      if (verbosity === 'light') return GET_ACCOUNTS_LIGHT;
      return GET_ACCOUNTS;

    case 'transactions':
      if (verbosity === 'ultra-light') return GET_TRANSACTIONS_ULTRA_LIGHT;
      if (verbosity === 'light') return GET_TRANSACTIONS_LIGHT;
      return GET_TRANSACTIONS;

    case 'categories':
      if (verbosity === 'ultra-light' || verbosity === 'light') return GET_CATEGORIES_LIGHT;
      return GET_TRANSACTION_CATEGORIES;

    case 'budgets':
      if (verbosity === 'ultra-light' || verbosity === 'light') return GET_BUDGETS_LIGHT;
      return GET_BUDGETS;

    default:
      throw new Error(`Unknown query type: ${queryType}`);
  }
}
```

### lib/index.ts

```typescript
// Main exports
export { MonarchClient } from './client/MonarchClient'

// Types
export * from './types'

// Authentication
export { AuthenticationService, SessionStorage } from './client/auth'
export type { LoginOptions, MFAOptions } from './client/auth'

// GraphQL
export { GraphQLClient } from './client/graphql'
export type { GraphQLRequestOptions } from './client/graphql'

// Optimization utilities for MCP and other integrations
export { ResponseFormatter, type VerbosityLevel } from './client/ResponseFormatter'
export { getQueryForVerbosity } from './client/graphql/operations'

// Cache
export { MemoryCache, PersistentCache, MultiLevelCache } from './cache'

// API modules
export type { AccountsAPI } from './api/accounts'
export type { TransactionsAPI } from './api/transactions'
export type { BudgetsAPI } from './api/budgets'

// Utilities
export {
  MonarchError,
  MonarchAuthError,
  MonarchAPIError,
  MonarchRateLimitError,
  MonarchValidationError,
  MonarchNetworkError,
  MonarchGraphQLError,
  MonarchSessionExpiredError,
  MonarchMFARequiredError,
  MonarchConfigError,
  handleHTTPResponse,
  handleGraphQLErrors,
  isRetryableError,
  retryWithBackoff
} from './utils/errors'
export { logger, createLogger } from './utils/logger'
export { EncryptionService } from './utils/encryption'

// Default export
import { MonarchClient as Client } from './client/MonarchClient'
export default Client
```

### lib/types/generated.ts

```typescript
// Auto-generated GraphQL types and interfaces
// This file is automatically generated from GraphQL schema

export interface GraphQLVariables {
  [key: string]: unknown
}

export interface GetAccountsResponse {
  accounts: {
    edges: Array<{
      node: {
        id: string
        displayName: string
        syncDisabled: boolean
        deactivatedAt?: string
        isHidden: boolean
        isAsset: boolean
        includeInNetWorth: boolean
        currentBalance: number
        availableBalance?: number
        dataProvider: string
        dataProviderAccountId?: string
        institutionName: string
        mask?: string
        createdAt: string
        updatedAt: string
        importedFromMint: boolean
        accountTypeId: number
        accountSubtypeId: number
        type: {
          id: number
          name: string
          display: string
        }
        subtype: {
          id: number
          name: string
          display: string
        }
        credential?: {
          id: string
          institutionId: string
          institutionName: string
        }
      }
    }>
  }
}

export interface GetTransactionsResponse {
  transactions: {
    edges: Array<{
      node: {
        id: string
        amount: number
        date: string
        merchantName: string
        categoryId?: string
        category?: {
          id: string
          name: string
          icon?: string
          order: number
          group?: {
            id: string
            name: string
            type: string
          }
        }
        accountId: string
        account: {
          id: string
          displayName: string
          institutionName: string
          mask?: string
        }
        notes?: string
        isRecurring: boolean
        needsReview: boolean
        reviewedAt?: string
        createdAt: string
        updatedAt: string
        importedFromMint: boolean
        plaidTransactionId?: string
        dataProvider: string
        dataProviderTransactionId?: string
        hasTags: boolean
        tags?: Array<{
          id: string
          name: string
          color: string
          order: number
        }>
        isHidden: boolean
        hiddenAt?: string
        isSplit: boolean
        splits?: Array<{
          id: string
          amount: number
          categoryId?: string
          category?: {
            id: string
            name: string
          }
          notes?: string
        }>
        originalDescription?: string
        isCashIn: boolean
        isCashOut: boolean
      }
    }>
    totalCount: number
    pageInfo: {
      hasNextPage: boolean
      hasPreviousPage: boolean
      startCursor?: string
      endCursor?: string
    }
  }
}

export interface GetBudgetsResponse {
  budgets: {
    id: string
    startDate: string
    endDate: string
    categories: Array<{
      id: string
      name: string
      budgetAmount: number
      spentAmount: number
      remainingAmount: number
      percentSpent: number
      isFlexible: boolean
      flexibleAmounts?: Array<{
        month: string
        amount: number
      }>
    }>
  }[]
}

export interface GetHoldingsResponse {
  holdings: {
    edges: Array<{
      node: {
        id: string
        accountId: string
        securityId: string
        security: {
          id: string
          symbol: string
          name: string
          type: string
          price: number
          priceDate: string
        }
        quantity: number
        price: number
        value: number
        costBasis?: number
        unrealizedGainLoss?: number
        percentOfPortfolio: number
      }
    }>
  }
}

export interface CreateTransactionResponse {
  createTransaction: {
    transaction: {
      id: string
      amount: number
      date: string
      merchantName: string
      categoryId?: string
      accountId: string
      notes?: string
    }
    errors?: Array<{
      message: string
      field?: string
    }>
  }
}

export interface UpdateTransactionResponse {
  updateTransaction: {
    transaction: {
      id: string
      amount: number
      date: string
      merchantName: string
      categoryId?: string
      accountId: string
      notes?: string
    }
    errors?: Array<{
      message: string
      field?: string
    }>
  }
}

export interface DeleteTransactionResponse {
  deleteTransaction: {
    success: boolean
    errors?: Array<{
      message: string
    }>
  }
}

export interface LoginResponse {
  login: {
    token: string
    user: {
      id: string
      email: string
      firstName?: string
      lastName?: string
    }
    errors?: Array<{
      message: string
      field?: string
    }>
  }
}

export interface MfaResponse {
  multiFactorAuth: {
    token: string
    errors?: Array<{
      message: string
      field?: string
    }>
  }
}

// GraphQL Operation Types
export type GraphQLOperation = 
  | 'GetAccounts'
  | 'GetTransactions'
  | 'GetBudgets'
  | 'GetHoldings'
  | 'CreateTransaction'
  | 'UpdateTransaction'
  | 'DeleteTransaction'
  | 'Login'
  | 'MultiFactorAuth'
```

### lib/types/index.ts

```typescript
// Core MonarchMoney TypeScript Types and Interfaces

export interface MonarchConfig {
  // Authentication
  email?: string
  password?: string
  sessionToken?: string
  
  // API Settings
  baseURL?: string
  timeout?: number
  retries?: number
  retryDelay?: number
  
  // Caching
  cache?: CacheConfig
  enablePersistentCache?: boolean
  cacheEncryptionKey?: string
  
  // Logging
  logLevel?: 'debug' | 'info' | 'warn' | 'error'
  logger?: Logger
  
  // Rate Limiting
  rateLimit?: {
    requestsPerMinute: number
    burstLimit: number
  }
}

export interface CacheConfig {
  // In-memory cache settings
  memoryTTL: {
    accounts: number      // 5 minutes (rarely change)
    categories: number    // 30 minutes (static data)
    transactions: number  // 2 minutes (frequently updated)
    budgets: number      // 10 minutes
  }
  
  // Persistent cache settings
  persistentTTL: {
    session: number      // 24 hours
    userProfile: number  // 1 hour
  }
  
  // Cache invalidation
  autoInvalidate: boolean  // Smart invalidation on writes
  maxMemorySize: number   // Max in-memory cache size (MB)
}

export interface Logger {
  debug(message: string, ...args: unknown[]): void
  info(message: string, ...args: unknown[]): void
  warn(message: string, ...args: unknown[]): void
  error(message: string, ...args: unknown[]): void
}

// Account Types
export interface Account {
  id: string
  displayName: string
  syncDisabled: boolean
  deactivatedAt?: string
  isHidden: boolean
  isAsset: boolean
  includeInNetWorth: boolean
  currentBalance: number
  availableBalance?: number
  dataProvider: string
  dataProviderAccountId?: string
  institutionName: string
  mask?: string
  createdAt: string
  updatedAt: string
  importedFromMint: boolean
  accountTypeId: number
  accountSubtypeId: number
  type: {
    id: number
    name: string
    display: string
  }
  subtype: {
    id: number
    name: string
    display: string
  }
  credential?: {
    id: string
    institutionId: string
    institutionName: string
  }
}

export interface AccountBalance {
  accountId: string
  date: string
  balance: number
}

// Transaction Types
export interface Transaction {
  id: string
  amount: number
  date: string
  merchantName: string
  categoryId?: string
  category?: TransactionCategory
  accountId: string
  account: Account
  notes?: string
  isRecurring: boolean
  needsReview: boolean
  reviewedAt?: string
  createdAt: string
  updatedAt: string
  importedFromMint: boolean
  plaidTransactionId?: string
  dataProvider: string
  dataProviderTransactionId?: string
  hasTags: boolean
  tags?: TransactionTag[]
  isHidden: boolean
  hiddenAt?: string
  isSplit: boolean
  splits?: TransactionSplit[]
  originalDescription?: string
  isCashIn: boolean
  isCashOut: boolean
}

export interface TransactionCategory {
  id: string
  name: string
  displayName?: string
  shortName?: string
  icon?: string
  color?: string
  order: number
  isDefault?: boolean
  isDisabled?: boolean
  isSystemCategory?: boolean
  groupId?: string
  group?: CategoryGroup
  parentCategoryId?: string
  parentCategory?: TransactionCategory
  childCategories?: TransactionCategory[]
  createdAt?: string
  updatedAt?: string
}

export interface TransactionCategoryGroup {
  id: string
  name: string
  type: string
}

export interface TransactionTag {
  id: string
  name: string
  color?: string
  order?: number
  isDefault?: boolean
  createdAt?: string
  updatedAt?: string
}

export interface TransactionSplit {
  id: string
  amount: number
  categoryId?: string
  category?: TransactionCategory
  notes?: string
}

export interface TransactionRule {
  id: string
  conditions: TransactionRuleCondition[]
  actions: TransactionRuleAction[]
  applyToExistingTransactions: boolean
  createdAt: string
  updatedAt: string
}

export interface TransactionRuleCondition {
  field: string
  operation: string
  value: string | number | string[]
}

export interface TransactionRuleAction {
  field: string
  value: string | number | string[]
}

// Budget Types
export interface Budget {
  id: string
  startDate: string
  endDate: string
  categories: BudgetCategory[]
}

export interface BudgetCategory {
  id: string
  name: string
  budgetAmount: number
  spentAmount: number
  remainingAmount: number
  percentSpent: number
  isFlexible: boolean
  flexibleAmounts?: BudgetFlexMonthlyAmounts[]
}

export interface BudgetFlexMonthlyAmounts {
  month: string
  amount: number
}

// Goal Types
export interface Goal {
  id: string
  name: string
  targetAmount: number
  currentAmount: number
  targetDate?: string
  createdAt: string
  updatedAt: string
  completedAt?: string
}

// Investment Types
export interface Holding {
  id: string
  accountId: string
  securityId: string
  security: Security
  quantity: number
  price: number
  value: number
  costBasis?: number
  unrealizedGainLoss?: number
  percentOfPortfolio: number
}

export interface Security {
  id: string
  symbol: string
  name: string
  type: string
  price: number
  priceDate: string
}

// Cashflow Types
export interface CashflowSummary {
  income: number
  expenses: number
  netCashflow: number
  period: string
  categories: CategoryCashflow[]
}

export interface CategoryCashflow {
  categoryId: string
  categoryName: string
  amount: number
  transactionCount: number
}

export interface MonthlyCashflow {
  month: string
  income: number
  expenses: number
  netCashflow: number
}

// Recurring Transaction Types
export interface RecurringTransaction {
  id: string
  merchantName: string
  amount: number
  categoryId?: string
  category?: TransactionCategory
  frequency: string
  nextDate: string
  isActive: boolean
}

// User Profile Types
export interface UserProfile {
  id: string
  email: string
  firstName?: string
  lastName?: string
  timezone: string
  subscriptionType: string
  isMfaEnabled: boolean
  createdAt: string
}

// Bill Types
export interface Bill {
  id: string
  merchantName: string
  amount?: number
  dueDate: string
  categoryId?: string
  category?: TransactionCategory
  isPaid: boolean
}

// Institution Types
export interface Institution {
  id: string
  name: string
  logo?: string
  url?: string
}

// Merchant Types
export interface Merchant {
  id: string
  name: string
  transactionCount: number
  logoUrl?: string
}

// Session Types
export interface SessionInfo {
  isValid: boolean
  createdAt?: string
  lastValidated?: string
  isStale: boolean
  expiresAt?: string
  token?: string
  userId?: string
  email?: string
  deviceUuid?: string
}

// API Method Parameter Types
export interface TransactionListOptions {
  limit?: number
  offset?: number
  startDate?: string
  endDate?: string
  search?: string
  categoryIds?: string[]
  accountIds?: string[]
  tagIds?: string[]
  hasAttachments?: boolean
  hasNotes?: boolean
  hiddenFromReports?: boolean
  isSplit?: boolean
  isRecurring?: boolean
  importedFromMint?: boolean
  syncedFromInstitution?: boolean
  isCredit?: boolean
  absAmountRange?: [number, number]
}

export interface CreateTransactionInput {
  date: string
  accountId: string
  amount: number
  /** Preferred field name (matches Monarch API) */
  merchantName?: string
  /** Deprecated: use merchantName */
  merchant?: string
  categoryId?: string
  notes?: string
  /** Maps to shouldUpdateBalance in the API (default: true) */
  updateBalance?: boolean
  /** Optional owner user id (null = default owner) */
  ownerUserId?: string | null
}

export interface UpdateTransactionInput {
  amount?: number
  date?: string
  /** Preferred field name (matches Monarch API) */
  merchantName?: string
  /** Deprecated: use merchantName */
  merchant?: string
  categoryId?: string
  notes?: string
  hideFromReports?: boolean
  isHidden?: boolean
  tagIds?: string[]
}

export interface CreateAccountInput {
  name: string
  typeName: string
  subtypeName: string
  balance: number
  includeInNetWorth?: boolean
  isAsset?: boolean
}

export interface UpdateAccountInput {
  displayName?: string
  isHidden?: boolean
  includeInNetWorth?: boolean
  currentBalance?: number
}

export interface CreateCategoryInput {
  name: string
  displayName?: string
  shortName?: string
  icon?: string
  color?: string
  groupId?: string
  parentCategoryId?: string
  order?: number
}

export interface UpdateCategoryInput {
  name?: string
  displayName?: string
  shortName?: string
  icon?: string
  color?: string
  groupId?: string
  parentCategoryId?: string
  order?: number
  isDisabled?: boolean
}

export interface CreateTagInput {
  name: string
  color?: string
  order?: number
}

export interface BulkDeleteResult {
  deletedCount: number
  failedCount: number
  errors?: Array<{
    id: string
    message: string
  }>
}

export interface CreateGoalInput {
  name: string
  targetAmount: number
  targetDate?: string
}

export interface UpdateGoalInput {
  name?: string
  targetAmount?: number
  targetDate?: string
  currentAmount?: number
}

export interface CreateHoldingInput {
  accountId: string
  securityId?: string
  ticker?: string
  quantity: number
}

export interface UpdateHoldingInput {
  quantity: number
}

// MCP Types
export interface MCPTool {
  name: string
  description: string
  inputSchema: Record<string, unknown>
}

export interface MCPResource {
  uri: string
  name: string
  description?: string
  mimeType?: string
}

export interface MCPResourceSchema {
  name: string
  description: string
  uriTemplate: string
}

// Error Types
export interface MonarchErrorDetails {
  code?: string
  statusCode?: number
  response?: unknown
  retryAfter?: number
}

// GraphQL Types
export interface GraphQLResponse<T = unknown> {
  data?: T
  errors?: GraphQLError[]
}

export interface GraphQLError {
  message: string
  locations?: Array<{
    line: number
    column: number
  }>
  path?: (string | number)[]
  extensions?: Record<string, unknown>
}

// Utility Types
export type DeepPartial<T> = {
  [P in keyof T]?: T[P] extends object ? DeepPartial<T[P]> : T[P]
}

export type Nullable<T> = T | null

export type Optional<T, K extends keyof T> = Omit<T, K> & Partial<Pick<T, K>>

// Additional Transaction API Types
export interface TransactionDetails extends Transaction {
  merchant?: {
    name: string
    id?: string
  }
  isHide?: boolean
  importIdentifier?: string
}

export interface TransactionSummary {
  totalIncome: number
  totalExpenses: number
  netTotal: number
  transactionCount: number
  categorySummary?: {
    categoryId: string
    categoryName: string
    totalAmount: number
    transactionCount: number
  }[]
  monthlyTrend?: {
    month: string
    income: number
    expenses: number
    net: number
  }[]
}

export interface RuleCondition {
  field: string
  operator: string
  value: any
}

export interface RuleAction {
  type: string
  value: any
}

export interface CategoryGroup {
  id: string
  name: string
  displayName?: string
  type?: string
  color?: string
  icon?: string
  order?: number
  isDefault?: boolean
  categories?: TransactionCategory[]
  createdAt?: string
  updatedAt?: string
}

export interface BulkUpdateResult {
  affectedCount: number
  successful: boolean
  errors?: any[]
}

export interface PaginatedTransactions {
  transactions: Transaction[]
  totalCount: number
  hasMore: boolean
  limit: number
  offset: number
}

// Budget API Types
export interface BudgetItem {
  id: string
  amount: number
  categoryId?: string
  categoryGroupId?: string
  timeframe: string
  startDate: string
  endDate?: string
}

export interface CashFlowData {
  totalIncome: number
  totalExpenses: number
  netCashFlow: number
  periods: {
    period: string
    income: number
    expenses: number
    netCashFlow: number
  }[]
  categories: {
    categoryId: string
    categoryName: string
    totalAmount: number
    transactionCount: number
  }[]
}

export interface CashFlowSummary {
  totalIncome: number
  totalExpenses: number
  netCashFlow: number
  averageMonthlyIncome: number
  averageMonthlyExpenses: number
  averageMonthlyNetCashFlow: number
  periodCount: number
}

export interface BillsData {
  totalAmount: number
  totalCount: number
  overdueBills: number
  upcomingBills: number
  bills: {
    id: string
    merchant: { name: string }
    amount: number
    dueDate: string
    isPaid: boolean
    isOverdue: boolean
    category?: { id: string; name: string }
    account?: { id: string; displayName: string }
    recurringRule?: {
      frequency: string
      nextDate: string
    }
  }[]
}

// Export all types
export * from './generated'
```

### lib/utils/encryption.ts

```typescript
import * as CryptoJS from 'crypto-js'
import * as crypto from 'crypto'
import { MonarchConfigError } from './errors'

export class EncryptionService {
  static generateKey(): string {
    return crypto.randomBytes(32).toString('hex')
  }

  static encrypt(data: string, key: string): string {
    try {
      if (!key) {
        throw new MonarchConfigError('Encryption key is required')
      }

      // Use crypto-js for simpler encryption
      const encrypted = CryptoJS.AES.encrypt(data, key).toString()
      return encrypted
    } catch (error) {
      throw new MonarchConfigError(
        `Encryption failed: ${error instanceof Error ? error.message : 'Unknown error'}`
      )
    }
  }

  static decrypt(encryptedData: string, key: string): string {
    try {
      if (!key || !encryptedData) {
        throw new MonarchConfigError('Both encrypted data and key are required')
      }

      const decrypted = CryptoJS.AES.decrypt(encryptedData, key)
      const plaintext = decrypted.toString(CryptoJS.enc.Utf8)
      
      if (!plaintext) {
        throw new MonarchConfigError('Decryption failed - invalid key or corrupted data')
      }
      
      return plaintext
    } catch (error) {
      throw new MonarchConfigError(
        `Decryption failed: ${error instanceof Error ? error.message : 'Unknown error'}`
      )
    }
  }

  static generateDeviceUUID(): string {
    return crypto.randomUUID()
  }

  static hashPassword(password: string, salt?: string): string {
    const saltToUse = salt || crypto.randomBytes(16).toString('hex')
    const hash = crypto.pbkdf2Sync(password, saltToUse, 100000, 64, 'sha512')
    return saltToUse + ':' + hash.toString('hex')
  }

  static verifyPassword(password: string, hashedPassword: string): boolean {
    const [salt, hash] = hashedPassword.split(':')
    const hashedInput = crypto.pbkdf2Sync(password, salt, 100000, 64, 'sha512').toString('hex')
    return hash === hashedInput
  }

  static generateSecureToken(length: number = 32): string {
    return crypto.randomBytes(length).toString('hex')
  }
}
```

### lib/utils/errors.ts

```typescript
// import { MonarchErrorDetails } from '../types'

export class MonarchError extends Error {
  public code?: string
  public details?: unknown

  constructor(message: string, code?: string, details?: unknown) {
    super(message)
    this.name = 'MonarchError'
    this.code = code
    this.details = details
  }
}

export class MonarchAuthError extends MonarchError {
  constructor(message: string, details?: unknown) {
    super(message, 'AUTH_ERROR', details)
    this.name = 'MonarchAuthError'
  }
}

export class MonarchAPIError extends MonarchError {
  public statusCode?: number
  public response?: unknown

  constructor(message: string, statusCode?: number, response?: unknown) {
    super(message, 'API_ERROR', { statusCode, response })
    this.name = 'MonarchAPIError'
    this.statusCode = statusCode
    this.response = response
  }
}

export class MonarchRateLimitError extends MonarchError {
  public retryAfter?: number

  constructor(message: string, retryAfter?: number) {
    super(message, 'RATE_LIMIT', { retryAfter })
    this.name = 'MonarchRateLimitError'
    this.retryAfter = retryAfter
  }
}

export class MonarchValidationError extends MonarchError {
  public field?: string

  constructor(message: string, field?: string) {
    super(message, 'VALIDATION_ERROR', { field })
    this.name = 'MonarchValidationError'
    this.field = field
  }
}

export class MonarchNetworkError extends MonarchError {
  constructor(message: string, details?: unknown) {
    super(message, 'NETWORK_ERROR', details)
    this.name = 'MonarchNetworkError'
  }
}

export class MonarchGraphQLError extends MonarchError {
  public graphQLErrors?: Array<{
    message: string
    locations?: Array<{ line: number; column: number }>
    path?: (string | number)[]
    extensions?: Record<string, unknown>
  }>

  constructor(
    message: string,
    graphQLErrors?: MonarchGraphQLError['graphQLErrors']
  ) {
    super(message, 'GRAPHQL_ERROR', { graphQLErrors })
    this.name = 'MonarchGraphQLError'
    this.graphQLErrors = graphQLErrors
  }
}

export class MonarchSessionExpiredError extends MonarchAuthError {
  constructor(message: string = 'Session has expired') {
    super(message)
    this.name = 'MonarchSessionExpiredError'
    this.code = 'SESSION_EXPIRED'
  }
}

export class MonarchMFARequiredError extends MonarchAuthError {
  constructor(message: string = 'Multi-factor authentication required') {
    super(message)
    this.name = 'MonarchMFARequiredError'
    this.code = 'MFA_REQUIRED'
  }
}

export class MonarchCaptchaRequiredError extends MonarchAuthError {
  constructor(message: string = 'CAPTCHA verification required') {
    super(message)
    this.name = 'MonarchCaptchaRequiredError'
    this.code = 'CAPTCHA_REQUIRED'
  }
}

export class MonarchIPBlockedError extends MonarchAuthError {
  constructor(message: string = 'IP address has been temporarily blocked') {
    super(message)
    this.name = 'MonarchIPBlockedError'
    this.code = 'IP_BLOCKED'
  }
}

export class MonarchConfigError extends MonarchError {
  constructor(message: string, details?: unknown) {
    super(message, 'CONFIG_ERROR', details)
    this.name = 'MonarchConfigError'
  }
}

// Error handler utilities  
export function handleHTTPResponse(response: any): void {
  if (response.status === 401) {
    throw new MonarchAuthError('Unauthorized - check your credentials')
  }
  
  if (response.status === 403) {
    throw new MonarchAuthError('Forbidden - access denied')
  }
  
  if (response.status === 429) {
    const retryAfter = response.headers.get('Retry-After')
    throw new MonarchRateLimitError(
      'Rate limit exceeded',
      retryAfter ? parseInt(retryAfter, 10) : undefined
    )
  }
  
  if (response.status >= 400 && response.status < 500) {
    throw new MonarchAPIError(
      `Client error: ${response.status} ${response.statusText}`,
      response.status
    )
  }
  
  if (response.status >= 500) {
    throw new MonarchAPIError(
      `Server error: ${response.status} ${response.statusText}`,
      response.status
    )
  }
}

export function handleGraphQLErrors(errors: unknown): never {
  if (Array.isArray(errors) && errors.length > 0) {
    const firstError = errors[0]
    const message = typeof firstError === 'object' && firstError !== null && 
      'message' in firstError ? String(firstError.message) : 'GraphQL error occurred'
    
    // Check for authentication errors in GraphQL errors
    if (message.toLowerCase().includes('unauthorized') || 
        message.toLowerCase().includes('authentication')) {
      throw new MonarchAuthError(message)
    }
    
    // Check for MFA errors
    if (message.toLowerCase().includes('mfa') || 
        message.toLowerCase().includes('multi-factor')) {
      throw new MonarchMFARequiredError(message)
    }
    
    throw new MonarchGraphQLError(message, errors)
  }
  
  throw new MonarchGraphQLError('Unknown GraphQL error occurred')
}

export function isRetryableError(error: Error): boolean {
  if (error instanceof MonarchRateLimitError) {
    return true
  }
  
  if (error instanceof MonarchNetworkError) {
    return true
  }
  
  if (error instanceof MonarchAPIError) {
    // Retry on server errors but not client errors
    return (error.statusCode && error.statusCode >= 500) || false
  }
  
  // Don't retry authentication, validation, or configuration errors
  if (error instanceof MonarchAuthError || 
      error instanceof MonarchValidationError || 
      error instanceof MonarchConfigError) {
    return false
  }
  
  return false
}

export async function retryWithBackoff<T>(
  fn: () => Promise<T>,
  maxRetries: number = 3,
  baseDelay: number = 1000,
  maxDelay: number = 60000
): Promise<T> {
  for (let attempt = 0; attempt <= maxRetries; attempt++) {
    try {
      return await fn()
    } catch (error) {
      if (attempt === maxRetries || !isRetryableError(error as Error)) {
        throw error
      }
      
      let delay = baseDelay * Math.pow(2, attempt)
      
      // Use retry-after header for rate limit errors
      if (error instanceof MonarchRateLimitError && error.retryAfter) {
        delay = error.retryAfter * 1000
      }
      
      // Add jitter and respect max delay
      delay = Math.min(delay + Math.random() * 1000, maxDelay)
      
      await new Promise(resolve => setTimeout(resolve, delay))
    }
  }
  
  throw new MonarchError('Retry attempts exhausted')
}

// Legacy error aliases for backward compatibility
export const AuthenticationError = MonarchAuthError
export const ClientError = MonarchAPIError
export const ConfigurationError = MonarchConfigError
export const DataError = MonarchError
export const GraphQLError = MonarchGraphQLError
export const InvalidMFAError = MonarchMFARequiredError
export const LoginFailedException = MonarchAuthError
export const MFARequiredError = MonarchMFARequiredError
export const MonarchMoneyError = MonarchError
export const NetworkError = MonarchNetworkError
export const RateLimitError = MonarchRateLimitError
export const RequestFailedException = MonarchAPIError
export const RequireMFAException = MonarchMFARequiredError
export const ServerError = MonarchAPIError
export const SessionExpiredError = MonarchSessionExpiredError
export const ValidationError = MonarchValidationError

export const handle_graphql_errors = handleGraphQLErrors
export const handle_http_response = handleHTTPResponse
```

### lib/utils/index.ts

```typescript
// Utility exports
export * from './errors'
export * from './validation'
export * from './logger'
export * from './encryption'

// Helper utilities
export function sleep(ms: number): Promise<void> {
  return new Promise(resolve => setTimeout(resolve, ms))
}

export function isNode(): boolean {
  return typeof process !== 'undefined' && process.versions?.node !== undefined
}

export function isBrowser(): boolean {
  return typeof globalThis !== 'undefined' && 
         typeof (globalThis as any).window !== 'undefined' && 
         typeof (globalThis as any).window.document !== 'undefined'
}

export function getEnvironmentVariable(name: string, defaultValue?: string): string | undefined {
  if (isNode()) {
    return process.env[name] || defaultValue
  }
  return defaultValue
}

export function formatCurrency(amount: number, currency: string = 'USD'): string {
  return new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency,
  }).format(amount)
}

export function formatPercentage(value: number, decimals: number = 2): string {
  return new Intl.NumberFormat('en-US', {
    style: 'percent',
    minimumFractionDigits: decimals,
    maximumFractionDigits: decimals,
  }).format(value)
}

export function debounce<T extends (...args: unknown[]) => unknown>(
  func: T,
  wait: number
): (...args: Parameters<T>) => void {
  let timeout: NodeJS.Timeout | undefined

  return (...args: Parameters<T>) => {
    clearTimeout(timeout)
    timeout = setTimeout(() => func(...args), wait)
  }
}

export function throttle<T extends (...args: unknown[]) => unknown>(
  func: T,
  limit: number
): (...args: Parameters<T>) => void {
  let inThrottle: boolean

  return (...args: Parameters<T>) => {
    if (!inThrottle) {
      func(...args)
      inThrottle = true
      setTimeout(() => (inThrottle = false), limit)
    }
  }
}

export function deepMerge<T extends Record<string, unknown>>(target: T, source: Partial<T>): T {
  const result = { ...target }

  for (const key in source) {
    if (source[key] && typeof source[key] === 'object' && !Array.isArray(source[key])) {
      result[key] = deepMerge(
        target[key] as Record<string, unknown>,
        source[key] as Record<string, unknown>
      ) as T[Extract<keyof T, string>]
    } else if (source[key] !== undefined) {
      result[key] = source[key] as T[Extract<keyof T, string>]
    }
  }

  return result
}

export function pickFields<T extends Record<string, unknown>, K extends keyof T>(
  obj: T,
  fields: K[]
): Pick<T, K> {
  const result = {} as Pick<T, K>
  
  for (const field of fields) {
    if (field in obj) {
      result[field] = obj[field]
    }
  }
  
  return result
}

export function omitFields<T extends Record<string, unknown>, K extends keyof T>(
  obj: T,
  fields: K[]
): Omit<T, K> {
  const result = { ...obj }
  
  for (const field of fields) {
    delete result[field]
  }
  
  return result
}

export function groupBy<T, K extends string | number | symbol>(
  array: T[],
  keyFn: (item: T) => K
): Record<K, T[]> {
  return array.reduce((groups, item) => {
    const key = keyFn(item)
    if (!groups[key]) {
      groups[key] = []
    }
    groups[key].push(item)
    return groups
  }, {} as Record<K, T[]>)
}

export function chunk<T>(array: T[], size: number): T[][] {
  const chunks: T[][] = []
  for (let i = 0; i < array.length; i += size) {
    chunks.push(array.slice(i, i + size))
  }
  return chunks
}

export function unique<T>(array: T[], keyFn?: (item: T) => unknown): T[] {
  if (!keyFn) {
    return [...new Set(array)]
  }
  
  const seen = new Set()
  return array.filter(item => {
    const key = keyFn(item)
    if (seen.has(key)) {
      return false
    }
    seen.add(key)
    return true
  })
}

export function sortBy<T>(
  array: T[],
  keyFn: (item: T) => string | number,
  direction: 'asc' | 'desc' = 'asc'
): T[] {
  return [...array].sort((a, b) => {
    const aKey = keyFn(a)
    const bKey = keyFn(b)
    
    if (aKey < bKey) {
      return direction === 'asc' ? -1 : 1
    }
    if (aKey > bKey) {
      return direction === 'asc' ? 1 : -1
    }
    return 0
  })
}

export function createQueryString(params: Record<string, unknown>): string {
  const searchParams = new URLSearchParams()
  
  for (const [key, value] of Object.entries(params)) {
    if (value !== undefined && value !== null) {
      if (Array.isArray(value)) {
        value.forEach(item => searchParams.append(key, String(item)))
      } else {
        searchParams.set(key, String(value))
      }
    }
  }
  
  return searchParams.toString()
}
```

### lib/utils/logger.ts

```typescript
import { Logger } from '../types'

export class ConsoleLogger implements Logger {
  constructor(private level: 'debug' | 'info' | 'warn' | 'error' = 'info') {}

  private shouldLog(level: string): boolean {
    const levels = ['debug', 'info', 'warn', 'error']
    const currentIndex = levels.indexOf(this.level)
    const messageIndex = levels.indexOf(level)
    return messageIndex >= currentIndex
  }

  debug(message: string, ...args: unknown[]): void {
    if (this.shouldLog('debug')) {
      console.error(`[MonarchMoney DEBUG] ${message}`, ...args)
    }
  }

  info(message: string, ...args: unknown[]): void {
    if (this.shouldLog('info')) {
      console.error(`[MonarchMoney INFO] ${message}`, ...args)
    }
  }

  warn(message: string, ...args: unknown[]): void {
    if (this.shouldLog('warn')) {
      console.error(`[MonarchMoney WARN] ${message}`, ...args)
    }
  }

  error(message: string, ...args: unknown[]): void {
    if (this.shouldLog('error')) {
      console.error(`[MonarchMoney ERROR] ${message}`, ...args)
    }
  }
}

export class SilentLogger implements Logger {
  debug(): void {}
  info(): void {}
  warn(): void {}
  error(): void {}
}

export function createLogger(level?: 'debug' | 'info' | 'warn' | 'error' | 'silent'): Logger {
  if (level === 'silent') {
    return new SilentLogger()
  }
  
  return new ConsoleLogger(level)
}

// Default logger instance
export const logger = createLogger(
  (process.env.MONARCH_LOG_LEVEL as 'debug' | 'info' | 'warn' | 'error' | 'silent') || 'info'
)
```

### lib/utils/validation.ts

```typescript
import { MonarchValidationError } from './errors'

export function validateRequired(params: Record<string, unknown>): void {
  for (const [key, value] of Object.entries(params)) {
    if (value === undefined || value === null || value === '') {
      throw new MonarchValidationError(`${key} is required`, key)
    }
  }
}

export function validateEmail(email: string): void {
  if (!email) {
    throw new MonarchValidationError('Email is required', 'email')
  }
  
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  if (!emailRegex.test(email)) {
    throw new MonarchValidationError('Invalid email format', 'email')
  }
}

export function validatePassword(password: string): void {
  if (!password) {
    throw new MonarchValidationError('Password is required', 'password')
  }
  
  if (password.length < 6) {
    throw new MonarchValidationError('Password must be at least 6 characters', 'password')
  }
}

export function validateMFA(code: string): void {
  if (!code) {
    throw new MonarchValidationError('MFA code is required', 'mfa_code')
  }
  
  // Remove spaces and validate format
  const cleanCode = code.replace(/\s/g, '')
  
  // Email OTP: 6 digits
  // TOTP: 6 digits
  // Backup codes: variable length
  if (!/^\d{6,8}$/.test(cleanCode) && cleanCode.length < 6) {
    throw new MonarchValidationError('Invalid MFA code format', 'mfa_code')
  }
}

export function validateLoginCredentials(email: string, password: string): void {
  validateEmail(email)
  validatePassword(password)
}

export function validateMFACredentials(email: string, password: string, code: string): void {
  validateLoginCredentials(email, password)
  validateMFA(code)
}

export function validateAccountId(accountId: string): void {
  if (!accountId || typeof accountId !== 'string') {
    throw new MonarchValidationError('Valid account ID is required', 'accountId')
  }
}

export function validateTransactionId(transactionId: string): void {
  if (!transactionId || typeof transactionId !== 'string') {
    throw new MonarchValidationError('Valid transaction ID is required', 'transactionId')
  }
}

export function validateAmount(amount: number): void {
  if (typeof amount !== 'number' || isNaN(amount)) {
    throw new MonarchValidationError('Valid amount is required', 'amount')
  }
}

export function validateDate(date: string): void {
  if (!date) {
    throw new MonarchValidationError('Date is required', 'date')
  }
  
  // Validate ISO date format (YYYY-MM-DD)
  const dateRegex = /^\d{4}-\d{2}-\d{2}$/
  if (!dateRegex.test(date)) {
    throw new MonarchValidationError('Date must be in YYYY-MM-DD format', 'date')
  }
  
  const parsedDate = new Date(date)
  if (isNaN(parsedDate.getTime())) {
    throw new MonarchValidationError('Invalid date', 'date')
  }
}

export function validateDateRange(startDate?: string, endDate?: string): void {
  if (startDate) {
    validateDate(startDate)
  }
  
  if (endDate) {
    validateDate(endDate)
  }
  
  if (startDate && endDate) {
    const start = new Date(startDate)
    const end = new Date(endDate)
    
    if (start > end) {
      throw new MonarchValidationError('Start date must be before end date', 'dateRange')
    }
  }
}

export function validateLimit(limit?: number): void {
  if (limit !== undefined) {
    if (typeof limit !== 'number' || limit < 1 || limit > 1000) {
      throw new MonarchValidationError('Limit must be between 1 and 1000', 'limit')
    }
  }
}

export function validateOffset(offset?: number): void {
  if (offset !== undefined) {
    if (typeof offset !== 'number' || offset < 0) {
      throw new MonarchValidationError('Offset must be non-negative', 'offset')
    }
  }
}

export function validatePagination(limit?: number, offset?: number): void {
  validateLimit(limit)
  validateOffset(offset)
}

export function validateArrayIds(ids?: string[], fieldName: string = 'ids'): void {
  if (ids !== undefined) {
    if (!Array.isArray(ids)) {
      throw new MonarchValidationError(`${fieldName} must be an array`, fieldName)
    }
    
    if (ids.some(id => typeof id !== 'string' || !id)) {
      throw new MonarchValidationError(`All ${fieldName} must be non-empty strings`, fieldName)
    }
  }
}

export function validateTicker(ticker: string): void {
  if (!ticker || typeof ticker !== 'string') {
    throw new MonarchValidationError('Valid ticker symbol is required', 'ticker')
  }
  
  // Basic ticker validation (1-5 uppercase letters)
  const tickerRegex = /^[A-Z]{1,5}$/
  if (!tickerRegex.test(ticker.toUpperCase())) {
    throw new MonarchValidationError('Invalid ticker symbol format', 'ticker')
  }
}

export function validateQuantity(quantity: number): void {
  if (typeof quantity !== 'number' || isNaN(quantity) || quantity <= 0) {
    throw new MonarchValidationError('Quantity must be a positive number', 'quantity')
  }
}

export function validateMerchantName(merchantName: string): void {
  if (!merchantName || typeof merchantName !== 'string') {
    throw new MonarchValidationError('Merchant name is required', 'merchantName')
  }
  
  if (merchantName.length > 255) {
    throw new MonarchValidationError('Merchant name must be less than 255 characters', 'merchantName')
  }
}

export function validateCategoryName(name: string): void {
  if (!name || typeof name !== 'string') {
    throw new MonarchValidationError('Category name is required', 'name')
  }
  
  if (name.length > 100) {
    throw new MonarchValidationError('Category name must be less than 100 characters', 'name')
  }
}

export function validateGoalName(name: string): void {
  if (!name || typeof name !== 'string') {
    throw new MonarchValidationError('Goal name is required', 'name')
  }
  
  if (name.length > 100) {
    throw new MonarchValidationError('Goal name must be less than 100 characters', 'name')
  }
}

export function validateTargetAmount(amount: number): void {
  if (typeof amount !== 'number' || isNaN(amount) || amount <= 0) {
    throw new MonarchValidationError('Target amount must be a positive number', 'targetAmount')
  }
}

export function isValidUUID(uuid: string): boolean {
  const uuidRegex = /^[0-9a-f]{8}-[0-9a-f]{4}-[1-5][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i
  return uuidRegex.test(uuid)
}

export function sanitizeString(input: string): string {
  // eslint-disable-next-line no-control-regex
  return input.trim().replace(/[\x00-\x1f\x7f-\x9f]/g, '')
}

export function parseAmount(amount: string | number): number {
  if (typeof amount === 'number') {
    return amount
  }
  
  // Remove currency symbols, commas, and spaces
  const cleaned = amount.replace(/[$,\s]/g, '')
  const parsed = parseFloat(cleaned)
  
  if (isNaN(parsed)) {
    throw new MonarchValidationError('Invalid amount format', 'amount')
  }
  
  return parsed
}

export function formatDate(date: Date): string {
  return date.toISOString().split('T')[0]
}

export function parseDate(date: string | Date): Date {
  if (date instanceof Date) {
    return date
  }
  
  const parsed = new Date(date)
  if (isNaN(parsed.getTime())) {
    throw new MonarchValidationError('Invalid date format', 'date')
  }
  
  return parsed
}
```

### package.json

```json
{
  "name": "monarch-money",
  "version": "1.0.0",
  "description": "TypeScript library and CLI for Monarch Money budget management",
  "main": "dist/lib/index.js",
  "types": "dist/lib/index.d.ts",
  "bin": {
    "monarch-money": "./dist/cli/index.js"
  },
  "engines": {
    "node": ">=18.0.0"
  },
  "scripts": {
    "build": "tsc",
    "dev": "tsc -w",
    "start": "node dist/cli/index.js",
    "test": "jest --testPathIgnorePatterns=integration",
    "test:e2e": "jest tests/e2e --runInBand",
    "test:e2e:readonly": "ALLOW_WRITE_TESTS=0 jest tests/e2e --runInBand",
    "lint": "eslint 'lib/**/*.ts' 'cli/**/*.ts'",
    "lint:fix": "eslint 'lib/**/*.ts' 'cli/**/*.ts' --fix",
    "type-check": "tsc --noEmit",
    "clean": "rm -rf dist",
    "prepublishOnly": "npm run clean && npm run build"
  },
  "keywords": [
    "monarch-money",
    "personal-finance",
    "banking",
    "transactions",
    "budgets",
    "cli",
    "graphql",
    "typescript"
  ],
  "author": "David Asaf",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "git+https://github.com/davideasaf/monarch-money.git"
  },
  "bugs": {
    "url": "https://github.com/davideasaf/monarch-money/issues"
  },
  "homepage": "https://github.com/davideasaf/monarch-money#readme",
  "dependencies": {
    "chalk": "^4.1.2",
    "cli-table3": "^0.6.3",
    "commander": "^12.0.0",
    "crypto-js": "^4.2.0",
    "dotenv": "^17.2.2",
    "graphql": "^16.8.1",
    "graphql-request": "^6.1.0",
    "node-fetch": "^3.3.2",
    "ora": "^5.4.1",
    "otplib": "^12.0.1"
  },
  "devDependencies": {
    "@types/crypto-js": "^4.2.1",
    "@types/jest": "^29.5.8",
    "@types/node": "^20.10.0",
    "@typescript-eslint/eslint-plugin": "^6.13.1",
    "@typescript-eslint/parser": "^6.13.1",
    "eslint": "^8.54.0",
    "eslint-config-prettier": "^9.0.0",
    "eslint-plugin-prettier": "^5.0.1",
    "jest": "^29.7.0",
    "prettier": "^3.1.0",
    "ts-jest": "^29.1.1",
    "tsx": "^4.0.0",
    "typescript": "^5.3.2"
  },
  "files": [
    "dist",
    "SKILL.md",
    "references",
    "LICENSE"
  ]
}
```

### tests/e2e/auth.test.ts

```typescript
/**
 * Authentication E2E Tests
 *
 * Tests authentication flow with Monarch Money API.
 * These tests are READ-ONLY and safe for automated execution.
 */

import { MonarchClient } from '../../lib';

const MONARCH_API_URL = 'https://api.monarch.com';

describe('Authentication', () => {
  let client: MonarchClient;

  beforeEach(() => {
    client = new MonarchClient({
      baseURL: MONARCH_API_URL,
      enablePersistentCache: false
    });
  });

  afterEach(async () => {
    try {
      await client.close();
    } catch {
      // Ignore close errors
    }
  });

  it('should have required environment variables', () => {
    expect(process.env.MONARCH_EMAIL).toBeDefined();
    expect(process.env.MONARCH_PASSWORD).toBeDefined();
    expect(process.env.MONARCH_MFA_SECRET).toBeDefined();
  });

  it('should login with valid credentials', async () => {
    const email = process.env.MONARCH_EMAIL!;
    const password = process.env.MONARCH_PASSWORD!;
    const mfaSecret = process.env.MONARCH_MFA_SECRET;

    await client.login({
      email,
      password,
      mfaSecretKey: mfaSecret,
      useSavedSession: false,
      saveSession: false
    });

    // Verify we can make an API call
    const accounts = await client.accounts.getAll();
    expect(accounts).toBeDefined();
    expect(Array.isArray(accounts)).toBe(true);
  }, 30000);

  it('should load saved session if available', async () => {
    const loaded = client.loadSession();

    if (loaded) {
      // Session exists - verify it works
      const accounts = await client.accounts.getAll();
      expect(accounts).toBeDefined();
    } else {
      // No saved session - this is fine for CI
      console.log('No saved session found (expected in CI)');
    }
  }, 30000);

  it('should handle MFA automatically with secret', async () => {
    const mfaSecret = process.env.MONARCH_MFA_SECRET;

    if (!mfaSecret) {
      console.log('Skipping MFA test - no MFA_SECRET set');
      return;
    }

    const email = process.env.MONARCH_EMAIL!;
    const password = process.env.MONARCH_PASSWORD!;

    // Login should handle MFA automatically
    await client.login({
      email,
      password,
      mfaSecretKey: mfaSecret,
      useSavedSession: false,
      saveSession: false
    });

    // Verify successful auth
    const accounts = await client.accounts.getAll();
    expect(accounts.length).toBeGreaterThan(0);
  }, 30000);
});
```

### tests/e2e/read.test.ts

```typescript
/**
 * Read Operations E2E Tests
 *
 * Tests read-only operations against Monarch Money API.
 * These tests are READ-ONLY and safe for automated execution.
 */

import { MonarchClient } from '../../lib';

const MONARCH_API_URL = 'https://api.monarch.com';

describe('Read Operations', () => {
  let client: MonarchClient;

  beforeAll(async () => {
    client = new MonarchClient({
      baseURL: MONARCH_API_URL,
      enablePersistentCache: false
    });

    await client.login({
      email: process.env.MONARCH_EMAIL!,
      password: process.env.MONARCH_PASSWORD!,
      mfaSecretKey: process.env.MONARCH_MFA_SECRET,
      useSavedSession: true,
      saveSession: true
    });
  }, 30000);

  afterAll(async () => {
    try {
      await client.close();
    } catch {
      // Ignore close errors
    }
  });

  describe('Transactions', () => {
    it('should list transactions', async () => {
      const result = await client.transactions.getTransactions({
        limit: 5
      });

      expect(result).toBeDefined();
      expect(result.transactions).toBeDefined();
      expect(Array.isArray(result.transactions)).toBe(true);
    }, 30000);

    it('should list transactions with date filter', async () => {
      const endDate = new Date().toISOString().split('T')[0];
      const startDate = new Date(Date.now() - 30 * 24 * 60 * 60 * 1000)
        .toISOString()
        .split('T')[0];

      const result = await client.transactions.getTransactions({
        limit: 10,
        startDate,
        endDate
      });

      expect(result.transactions).toBeDefined();
      // All transactions should be within date range
      for (const tx of result.transactions) {
        expect(new Date(tx.date).getTime()).toBeGreaterThanOrEqual(
          new Date(startDate).getTime()
        );
        expect(new Date(tx.date).getTime()).toBeLessThanOrEqual(
          new Date(endDate).getTime() + 24 * 60 * 60 * 1000
        );
      }
    }, 30000);

    it('should handle transaction with verbosity levels', async () => {
      const ultraLight = await client.transactions.getTransactions({
        limit: 3,
        verbosity: 'ultra-light'
      });

      const light = await client.transactions.getTransactions({
        limit: 3,
        verbosity: 'light'
      });

      expect(ultraLight.transactions).toBeDefined();
      expect(light.transactions).toBeDefined();
    }, 30000);
  });

  describe('Categories', () => {
    it('should list categories', async () => {
      const categories = await client.categories.getCategories();

      expect(categories).toBeDefined();
      expect(Array.isArray(categories)).toBe(true);
      expect(categories.length).toBeGreaterThan(0);
    }, 30000);

    it('should have expected category properties', async () => {
      const categories = await client.categories.getCategories();

      const category = categories[0];
      expect(category).toHaveProperty('id');
      expect(category).toHaveProperty('name');
    }, 30000);
  });

  describe('Accounts', () => {
    it('should list accounts', async () => {
      const accounts = await client.accounts.getAll();

      expect(accounts).toBeDefined();
      expect(Array.isArray(accounts)).toBe(true);
      expect(accounts.length).toBeGreaterThan(0);
    }, 30000);

    it('should have expected account properties', async () => {
      const accounts = await client.accounts.getAll();

      const account = accounts[0];
      expect(account).toHaveProperty('id');
      expect(account).toHaveProperty('displayName');
    }, 30000);

    it('should support verbosity levels', async () => {
      const ultraLight = await client.accounts.getAll({
        verbosity: 'ultra-light'
      });

      const light = await client.accounts.getAll({
        verbosity: 'light'
      });

      expect(ultraLight).toBeDefined();
      expect(light).toBeDefined();
    }, 30000);
  });
});
```

### tests/e2e/write.test.ts

```typescript
/**
 * Write Operations E2E Tests
 *
 * Tests write operations against Monarch Money API.
 * These tests REQUIRE --allow-writes flag and are MANUAL ONLY.
 *
 * WARNING: These tests create/modify real data in the Monarch Money account.
 * Only run manually with explicit confirmation.
 */

import { MonarchClient } from '../../lib';

const MONARCH_API_URL = 'https://api.monarch.com';
const ALLOW_WRITES = process.env.ALLOW_WRITE_TESTS === '1';

describe('Write Operations (Manual Only)', () => {
  let client: MonarchClient;

  beforeAll(async () => {
    if (!ALLOW_WRITES) {
      console.log('='.repeat(60));
      console.log('SKIPPING WRITE TESTS');
      console.log('Set ALLOW_WRITE_TESTS=1 to enable');
      console.log('WARNING: These tests modify real data!');
      console.log('='.repeat(60));
      return;
    }

    client = new MonarchClient({
      baseURL: MONARCH_API_URL,
      enablePersistentCache: false
    });

    await client.login({
      email: process.env.MONARCH_EMAIL!,
      password: process.env.MONARCH_PASSWORD!,
      mfaSecretKey: process.env.MONARCH_MFA_SECRET,
      useSavedSession: true,
      saveSession: true
    });
  }, 30000);

  afterAll(async () => {
    if (client) {
      try {
        await client.close();
      } catch {
        // Ignore close errors
      }
    }
  });

  describe('Transaction Updates', () => {
    it('should update transaction notes', async () => {
      if (!ALLOW_WRITES) {
        console.log('Skipping write test - ALLOW_WRITE_TESTS not set');
        return;
      }

      // Get a recent transaction to update
      const result = await client.transactions.getTransactions({
        limit: 1
      });

      if (result.transactions.length === 0) {
        console.log('No transactions to test with');
        return;
      }

      const tx = result.transactions[0];
      const originalNotes = tx.notes || '';
      const testNotes = `E2E Test - ${new Date().toISOString()}`;

      // Update notes
      await client.transactions.updateTransaction(tx.id, {
        notes: testNotes
      });

      // Restore original notes
      await client.transactions.updateTransaction(tx.id, {
        notes: originalNotes
      });

      console.log(`Successfully updated and restored transaction ${tx.id}`);
    }, 60000);
  });

  describe('Category Updates', () => {
    it('should update transaction category', async () => {
      if (!ALLOW_WRITES) {
        console.log('Skipping write test - ALLOW_WRITE_TESTS not set');
        return;
      }

      // Get a transaction and categories
      const [txResult, categories] = await Promise.all([
        client.transactions.getTransactions({ limit: 1 }),
        client.categories.getCategories()
      ]);

      if (txResult.transactions.length === 0) {
        console.log('No transactions to test with');
        return;
      }

      if (categories.length < 2) {
        console.log('Not enough categories to test with');
        return;
      }

      const tx = txResult.transactions[0];
      const originalCategoryId = tx.category?.id;

      // Find a different category
      const newCategory = categories.find((c) => c.id !== originalCategoryId);

      if (!newCategory) {
        console.log('Could not find alternate category');
        return;
      }

      // Update category
      await client.transactions.updateTransaction(tx.id, {
        categoryId: newCategory.id
      });

      // Restore original category
      if (originalCategoryId) {
        await client.transactions.updateTransaction(tx.id, {
          categoryId: originalCategoryId
        });
      }

      console.log(`Successfully updated and restored category for ${tx.id}`);
    }, 60000);
  });
});
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "commonjs",
    "lib": ["ES2022"],
    "outDir": "./dist",
    "rootDir": ".",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "resolveJsonModule": true,
    "moduleResolution": "node"
  },
  "include": ["lib/**/*", "cli/**/*"],
  "exclude": ["node_modules", "dist", "**/*.test.ts", "**/__tests__/**"]
}
```

