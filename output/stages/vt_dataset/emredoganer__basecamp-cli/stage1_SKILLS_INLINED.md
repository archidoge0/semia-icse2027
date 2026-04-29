---
name: basecamp-cli
description: Manage Basecamp (via bc3 API / 37signals Launchpad) projects, to-dos, messages, and campfires via a TypeScript CLI. Use when you want to list/create/update Basecamp projects and todos from the terminal, or when integrating Basecamp automation into Clawdbot workflows.
---

# Basecamp CLI

This repo contains a standalone CLI.

## Install

```bash
npm i -g @emredoganer/basecamp-cli
```

## Auth

Create an integration (OAuth app) in 37signals Launchpad:
- https://launchpad.37signals.com/integrations

Then:
```bash
basecamp auth configure --client-id <id> --redirect-uri http://localhost:9292/callback
export BASECAMP_CLIENT_SECRET="<secret>"
basecamp auth login
```

## Notes

- This uses the Basecamp API docs published under bc3-api: https://github.com/basecamp/bc3-api
- `BASECAMP_CLIENT_SECRET` is intentionally NOT stored on disk by the CLI.

## [Additional Markdown]

### README.md

# Basecamp CLI

A command-line interface for managing Basecamp (via the official bc3 API / 37signals Launchpad) projects, to-dos, messages, and campfires.

## Installation

```bash
npm install -g @emredoganer/basecamp-cli
```

## Setup

### 1. Create a Basecamp Integration

1. Go to [Basecamp Integrations](https://launchpad.37signals.com/integrations)
2. Click "Register another application"
3. Fill in the details:
   - Name: Your app name
   - Company: Your company
   - Website: Your website
   - Redirect URI: `http://localhost:9292/callback`
4. Note your Client ID and Client Secret

### 2. Configure Credentials

Set environment variables:

```bash
export BASECAMP_CLIENT_ID="your-client-id"
export BASECAMP_CLIENT_SECRET="your-client-secret"
```

Or configure via CLI:

```bash
basecamp auth configure --client-id "your-client-id" --client-secret "your-client-secret"
```

### 3. Login

```bash
basecamp auth login
```

This will open your browser for OAuth authentication.

## Usage

### Authentication

```bash
# Login via OAuth
basecamp auth login

# Check auth status
basecamp auth status

# Logout
basecamp auth logout
```

### Accounts

```bash
# List available accounts
basecamp accounts

# Set current account
basecamp account set <id>

# Show current account
basecamp account current
```

### Projects

```bash
# List all projects
basecamp projects list

# Get project details
basecamp projects get <id>

# Create a project
basecamp projects create --name "My Project" --description "Description"

# Archive a project
basecamp projects archive <id>
```

### To-do Lists

```bash
# List to-do lists in a project
basecamp todolists list --project <id>

# Create a to-do list
basecamp todolists create --project <id> --name "Tasks"
```

### To-dos

```bash
# List to-dos
basecamp todos list --project <id> --list <list-id>

# Show completed to-dos
basecamp todos list --project <id> --list <list-id> --completed

# Get to-do details
basecamp todos get <id> --project <project-id>

# Create a to-do
basecamp todos create --project <id> --list <list-id> --content "Task description"

# Create with options
basecamp todos create --project <id> --list <list-id> --content "Task" \
  --due "2024-12-31" --assignees "123,456"

# Update a to-do
basecamp todos update <id> --project <project-id> --content "Updated content"

# Complete a to-do
basecamp todos complete <id> --project <project-id>

# Uncomplete a to-do
basecamp todos uncomplete <id> --project <project-id>
```

### Messages

```bash
# List messages
basecamp messages list --project <id>

# Get message details
basecamp messages get <id> --project <project-id>

# Create a message
basecamp messages create --project <id> --subject "Subject" --content "<p>HTML content</p>"
```

### Campfires (Chat)

```bash
# List campfires
basecamp campfires list --project <id>

# Get recent messages
basecamp campfires lines --project <id> --campfire <campfire-id>

# Send a message
basecamp campfires send --project <id> --campfire <campfire-id> --message "Hello!"
```

### People

```bash
# List all people
basecamp people list

# List people in a project
basecamp people list --project <id>

# Get person details
basecamp people get <id>

# Get your profile
basecamp me
```

## Output Formats

All list and get commands support `--json` flag for JSON output:

```bash
basecamp projects list --json
basecamp todos get <id> --project <project-id> --json
```

## Environment Variables

| Variable | Description |
|----------|-------------|
| `BASECAMP_CLIENT_ID` | OAuth Client ID |
| `BASECAMP_CLIENT_SECRET` | OAuth Client Secret |
| `BASECAMP_REDIRECT_URI` | OAuth Redirect URI (default: `http://localhost:9292/callback`) |
| `BASECAMP_ACCESS_TOKEN` | Access token (alternative to OAuth flow) |

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "emredoganer",
  "slug": "basecamp-cli",
  "displayName": "Basecamp CLI",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769288855864,
    "commit": "https://github.com/clawdbot/skills/commit/985cced30f612b10d005900f5307a113dc5af12a"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "@emredoganer/basecamp-cli",
  "version": "1.0.0",
  "description": "CLI tool for managing Basecamp 4 projects, to-dos, messages, and campfires",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "files": [
    "dist"
  ],
  "publishConfig": {
    "access": "public"
  },
  "bin": {
    "basecamp": "./dist/index.js"
  },
  "type": "module",
  "scripts": {
    "build": "tsup src/index.ts --format esm --dts --clean",
    "dev": "tsup src/index.ts --format esm --watch",
    "prepublishOnly": "npm run build"
  },
  "keywords": [
    "basecamp",
    "cli",
    "project-management",
    "todos",
    "37signals"
  ],
  "author": "emredoganer",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "git+https://github.com/emredoganer/basecamp-cli.git"
  },
  "dependencies": {
    "chalk": "^5.3.0",
    "cli-table3": "^0.6.5",
    "commander": "^12.1.0",
    "conf": "^13.0.1",
    "got": "^14.4.5",
    "open": "^10.1.0"
  },
  "devDependencies": {
    "@types/node": "^22.10.5",
    "tsup": "^8.3.5",
    "typescript": "^5.7.2"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### src/commands/auth.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import { startOAuthFlow, logout, getAuthorization } from '../lib/auth.js';
import {
  isAuthenticated,
  setClientConfig,
  setCurrentAccountId,
  getCurrentAccountId,
  getTokens
} from '../lib/config.js';

export function createAuthCommands(): Command {
  const auth = new Command('auth')
    .description('Manage authentication');

  auth
    .command('login')
    .description('Login to Basecamp via OAuth')
    .action(async () => {
      try {
        if (isAuthenticated()) {
          console.log(chalk.yellow('Already authenticated. Use "basecamp auth logout" to logout first.'));
          return;
        }

        console.log(chalk.blue('Starting OAuth flow...'));
        await startOAuthFlow();
        console.log(chalk.green('✓ Successfully authenticated!'));

        // Fetch and display accounts
        const authorization = await getAuthorization();
        console.log(chalk.dim(`\nLogged in as: ${authorization.identity.first_name} ${authorization.identity.last_name}`));

        if (authorization.accounts.length > 0) {
          console.log(chalk.dim('\nAvailable accounts:'));
          authorization.accounts
            .filter(a => a.product === 'bc3')
            .forEach(a => {
              console.log(chalk.dim(`  ${a.id}: ${a.name}`));
            });

          // Auto-select first Basecamp 3 account
          const bc3Account = authorization.accounts.find(a => a.product === 'bc3');
          if (bc3Account) {
            setCurrentAccountId(bc3Account.id);
            console.log(chalk.green(`\n✓ Auto-selected account: ${bc3Account.name} (${bc3Account.id})`));
          }
        }
      } catch (error) {
        console.error(chalk.red('Login failed:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  auth
    .command('logout')
    .description('Logout from Basecamp')
    .action(() => {
      logout();
      console.log(chalk.green('✓ Successfully logged out'));
    });

  auth
    .command('status')
    .description('Show authentication status')
    .action(async () => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const authorization = await getAuthorization();
        const tokens = getTokens();
        const currentAccountId = getCurrentAccountId();

        console.log(chalk.green('✓ Authenticated'));
        console.log(chalk.dim(`User: ${authorization.identity.first_name} ${authorization.identity.last_name}`));
        console.log(chalk.dim(`Email: ${authorization.identity.email_address}`));
        console.log(chalk.dim(`Current Account ID: ${currentAccountId || 'Not set'}`));

        if (tokens?.expires_at) {
          const expiresIn = Math.round((tokens.expires_at - Date.now()) / 1000 / 60);
          console.log(chalk.dim(`Token expires in: ${expiresIn} minutes`));
        }
      } catch (error) {
        console.error(chalk.red('Failed to get status:'), error instanceof Error ? error.message : error);
      }
    });

  auth
    .command('configure')
    .description('Configure OAuth client settings (client ID and redirect URI only)')
    .requiredOption('--client-id <id>', 'OAuth Client ID')
    .option('--redirect-uri <uri>', 'OAuth Redirect URI', 'http://localhost:9292/callback')
    .action((options) => {
      setClientConfig(options.clientId, options.redirectUri);
      console.log(chalk.green('✓ OAuth client configuration saved'));
      console.log(chalk.yellow('\nIMPORTANT: For security, the client secret is NOT stored in the config file.'));
      console.log(chalk.yellow('You must set it via environment variable before running "basecamp auth login":'));
      console.log(chalk.cyan('\n  export BASECAMP_CLIENT_SECRET="your-client-secret"\n'));
      console.log(chalk.dim('Add this to your shell profile (~/.bashrc, ~/.zshrc, etc.) for persistence.'));
    });

  return auth;
}

export function createAccountsCommand(): Command {
  const accounts = new Command('accounts')
    .description('List available Basecamp accounts')
    .action(async () => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const authorization = await getAuthorization();
        const currentAccountId = getCurrentAccountId();
        const bc3Accounts = authorization.accounts.filter(a => a.product === 'bc3');

        if (bc3Accounts.length === 0) {
          console.log(chalk.yellow('No Basecamp 3 accounts found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Name', 'Current'],
          colWidths: [15, 40, 10]
        });

        bc3Accounts.forEach(account => {
          table.push([
            account.id,
            account.name,
            account.id === currentAccountId ? chalk.green('✓') : ''
          ]);
        });

        console.log(table.toString());
      } catch (error) {
        console.error(chalk.red('Failed to list accounts:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return accounts;
}

export function createAccountCommand(): Command {
  const account = new Command('account')
    .description('Manage current account');

  account
    .command('set <id>')
    .description('Set current Basecamp account')
    .action(async (id: string) => {
      try {
        const accountId = parseInt(id, 10);
        if (isNaN(accountId)) {
          console.error(chalk.red('Invalid account ID'));
          process.exit(1);
        }

        const authorization = await getAuthorization();
        const account = authorization.accounts.find(a => a.id === accountId);

        if (!account) {
          console.error(chalk.red(`Account ${accountId} not found`));
          process.exit(1);
        }

        if (account.product !== 'bc3') {
          console.error(chalk.red('This account is not a Basecamp 3 account'));
          process.exit(1);
        }

        setCurrentAccountId(accountId);
        console.log(chalk.green(`✓ Switched to account: ${account.name} (${accountId})`));
      } catch (error) {
        console.error(chalk.red('Failed to set account:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  account
    .command('current')
    .description('Show current account')
    .action(async () => {
      const currentAccountId = getCurrentAccountId();
      if (!currentAccountId) {
        console.log(chalk.yellow('No account selected. Run "basecamp account set <id>" to select one.'));
        return;
      }

      try {
        const authorization = await getAuthorization();
        const account = authorization.accounts.find(a => a.id === currentAccountId);

        if (account) {
          console.log(`Current account: ${account.name} (${account.id})`);
        } else {
          console.log(`Current account ID: ${currentAccountId}`);
        }
      } catch (error) {
        console.log(`Current account ID: ${currentAccountId}`);
      }
    });

  return account;
}
```

### src/commands/campfires.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import { listCampfires, getCampfireLines, sendCampfireLine } from '../lib/api.js';
import { isAuthenticated } from '../lib/config.js';

export function createCampfiresCommands(): Command {
  const campfires = new Command('campfires')
    .description('Manage campfires (chat)');

  campfires
    .command('list')
    .description('List campfires in a project')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('--json', 'Output as JSON')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const campfireList = await listCampfires(projectId);

        if (options.json) {
          console.log(JSON.stringify(campfireList, null, 2));
          return;
        }

        if (campfireList.length === 0) {
          console.log(chalk.yellow('No campfires found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Title', 'Topic'],
          colWidths: [12, 30, 40],
          wordWrap: true
        });

        campfireList.forEach(campfire => {
          table.push([
            campfire.id,
            campfire.title || 'Campfire',
            campfire.topic || '-'
          ]);
        });

        console.log(table.toString());
      } catch (error) {
        console.error(chalk.red('Failed to list campfires:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  campfires
    .command('lines')
    .description('Get recent campfire messages')
    .requiredOption('-p, --project <id>', 'Project ID')
    .requiredOption('-c, --campfire <id>', 'Campfire ID')
    .option('-n, --limit <number>', 'Number of lines to show', '20')
    .option('--json', 'Output as JSON')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const campfireId = parseInt(options.campfire, 10);
        if (isNaN(campfireId)) {
          console.error(chalk.red('Invalid campfire ID: must be a number'));
          process.exit(1);
        }
        const limit = parseInt(options.limit, 10);
        if (isNaN(limit)) {
          console.error(chalk.red('Invalid limit: must be a number'));
          process.exit(1);
        }
        const lines = await getCampfireLines(projectId, campfireId);

        if (options.json) {
          console.log(JSON.stringify(lines, null, 2));
          return;
        }

        if (lines.length === 0) {
          console.log(chalk.yellow('No messages found.'));
          return;
        }

        const displayLines = lines.slice(-limit);

        displayLines.forEach(line => {
          const time = new Date(line.created_at).toLocaleTimeString();
          const author = line.creator?.name || 'Unknown';
          console.log(chalk.dim(`[${time}]`) + ` ${chalk.blue(author)}: ${line.content}`);
        });

        console.log(chalk.dim(`\nShowing ${displayLines.length} of ${lines.length} messages`));
      } catch (error) {
        console.error(chalk.red('Failed to get campfire lines:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  campfires
    .command('send')
    .description('Send a message to a campfire')
    .requiredOption('-p, --project <id>', 'Project ID')
    .requiredOption('-c, --campfire <id>', 'Campfire ID')
    .requiredOption('-m, --message <message>', 'Message content')
    .option('--json', 'Output as JSON')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const campfireId = parseInt(options.campfire, 10);
        if (isNaN(campfireId)) {
          console.error(chalk.red('Invalid campfire ID: must be a number'));
          process.exit(1);
        }
        const line = await sendCampfireLine(projectId, campfireId, options.message);

        if (options.json) {
          console.log(JSON.stringify(line, null, 2));
          return;
        }

        console.log(chalk.green('✓ Message sent'));
      } catch (error) {
        console.error(chalk.red('Failed to send message:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return campfires;
}
```

### src/commands/messages.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import { listMessages, getMessage, createMessage } from '../lib/api.js';
import { isAuthenticated } from '../lib/config.js';

export function createMessagesCommands(): Command {
  const messages = new Command('messages')
    .description('Manage messages');

  messages
    .command('list')
    .description('List messages in a project')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('--json', 'Output as JSON')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const messageList = await listMessages(projectId);

        if (options.json) {
          console.log(JSON.stringify(messageList, null, 2));
          return;
        }

        if (messageList.length === 0) {
          console.log(chalk.yellow('No messages found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Subject', 'Author', 'Date', 'Comments'],
          colWidths: [12, 35, 20, 12, 10],
          wordWrap: true
        });

        messageList.forEach(msg => {
          table.push([
            msg.id,
            msg.subject.substring(0, 32) + (msg.subject.length > 32 ? '...' : ''),
            msg.creator?.name || '-',
            new Date(msg.created_at).toLocaleDateString(),
            msg.comments_count
          ]);
        });

        console.log(table.toString());
        console.log(chalk.dim(`\nTotal: ${messageList.length} messages`));
      } catch (error) {
        console.error(chalk.red('Failed to list messages:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  messages
    .command('get <id>')
    .description('Get message details')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('--json', 'Output as JSON')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const messageId = parseInt(id, 10);
        if (isNaN(messageId)) {
          console.error(chalk.red('Invalid message ID: must be a number'));
          process.exit(1);
        }
        const message = await getMessage(projectId, messageId);

        if (options.json) {
          console.log(JSON.stringify(message, null, 2));
          return;
        }

        console.log(chalk.bold(message.subject));
        console.log(chalk.dim(`ID: ${message.id}`));
        console.log(chalk.dim(`Author: ${message.creator?.name || '-'}`));
        console.log(chalk.dim(`Created: ${new Date(message.created_at).toLocaleString()}`));
        console.log(chalk.dim(`Comments: ${message.comments_count}`));
        console.log(chalk.dim(`URL: ${message.app_url}`));
        console.log(chalk.dim('\nContent:'));
        console.log(message.content || '-');
      } catch (error) {
        console.error(chalk.red('Failed to get message:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  messages
    .command('create')
    .description('Create a message')
    .requiredOption('-p, --project <id>', 'Project ID')
    .requiredOption('-s, --subject <subject>', 'Message subject')
    .option('-c, --content <content>', 'Message content (HTML)')
    .option('--json', 'Output as JSON')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const message = await createMessage(projectId, options.subject, options.content);

        if (options.json) {
          console.log(JSON.stringify(message, null, 2));
          return;
        }

        console.log(chalk.green('✓ Message created'));
        console.log(chalk.dim(`ID: ${message.id}`));
        console.log(chalk.dim(`Subject: ${message.subject}`));
        console.log(chalk.dim(`URL: ${message.app_url}`));
      } catch (error) {
        console.error(chalk.red('Failed to create message:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return messages;
}
```

### src/commands/people.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import { listPeople, getPerson, getMe } from '../lib/api.js';
import { isAuthenticated } from '../lib/config.js';

export function createPeopleCommands(): Command {
  const people = new Command('people')
    .description('Manage people');

  people
    .command('list')
    .description('List people')
    .option('-p, --project <id>', 'Project ID (optional, lists all if omitted)')
    .option('--json', 'Output as JSON')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        let projectId: number | undefined = undefined;
        if (options.project) {
          projectId = parseInt(options.project, 10);
          if (isNaN(projectId)) {
            console.error(chalk.red('Invalid project ID: must be a number'));
            process.exit(1);
          }
        }
        const peopleList = await listPeople(projectId);

        if (options.json) {
          console.log(JSON.stringify(peopleList, null, 2));
          return;
        }

        if (peopleList.length === 0) {
          console.log(chalk.yellow('No people found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Name', 'Email', 'Title', 'Role'],
          colWidths: [12, 25, 30, 20, 12],
          wordWrap: true
        });

        peopleList.forEach(person => {
          let role = '';
          if (person.owner) role = 'Owner';
          else if (person.admin) role = 'Admin';
          else if (person.client) role = 'Client';
          else role = 'Member';

          table.push([
            person.id,
            person.name,
            person.email_address,
            person.title || '-',
            role
          ]);
        });

        console.log(table.toString());
        console.log(chalk.dim(`\nTotal: ${peopleList.length} people`));
      } catch (error) {
        console.error(chalk.red('Failed to list people:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  people
    .command('get <id>')
    .description('Get person details')
    .option('--json', 'Output as JSON')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const personId = parseInt(id, 10);
        if (isNaN(personId)) {
          console.error(chalk.red('Invalid ID: must be a number'));
          process.exit(1);
        }
        const person = await getPerson(personId);

        if (options.json) {
          console.log(JSON.stringify(person, null, 2));
          return;
        }

        console.log(chalk.bold(person.name));
        console.log(chalk.dim(`ID: ${person.id}`));
        console.log(chalk.dim(`Email: ${person.email_address}`));
        console.log(chalk.dim(`Title: ${person.title || '-'}`));
        console.log(chalk.dim(`Bio: ${person.bio || '-'}`));
        console.log(chalk.dim(`Location: ${person.location || '-'}`));
        console.log(chalk.dim(`Time Zone: ${person.time_zone}`));
        console.log(chalk.dim(`Company: ${person.company?.name || '-'}`));

        let role = '';
        if (person.owner) role = 'Owner';
        else if (person.admin) role = 'Admin';
        else if (person.client) role = 'Client';
        else role = 'Member';
        console.log(chalk.dim(`Role: ${role}`));
      } catch (error) {
        console.error(chalk.red('Failed to get person:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return people;
}

export function createMeCommand(): Command {
  const me = new Command('me')
    .description('Get your profile')
    .option('--json', 'Output as JSON')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const person = await getMe();

        if (options.json) {
          console.log(JSON.stringify(person, null, 2));
          return;
        }

        console.log(chalk.bold(person.name));
        console.log(chalk.dim(`ID: ${person.id}`));
        console.log(chalk.dim(`Email: ${person.email_address}`));
        console.log(chalk.dim(`Title: ${person.title || '-'}`));
        console.log(chalk.dim(`Bio: ${person.bio || '-'}`));
        console.log(chalk.dim(`Location: ${person.location || '-'}`));
        console.log(chalk.dim(`Time Zone: ${person.time_zone}`));
        console.log(chalk.dim(`Company: ${person.company?.name || '-'}`));
      } catch (error) {
        console.error(chalk.red('Failed to get profile:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return me;
}
```

### src/commands/projects.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import { listProjects, getProject, createProject, archiveProject } from '../lib/api.js';
import { isAuthenticated } from '../lib/config.js';

export function createProjectsCommands(): Command {
  const projects = new Command('projects')
    .description('Manage Basecamp projects');

  projects
    .command('list')
    .description('List all projects')
    .option('--json', 'Output as JSON')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectList = await listProjects();

        if (options.json) {
          console.log(JSON.stringify(projectList, null, 2));
          return;
        }

        if (projectList.length === 0) {
          console.log(chalk.yellow('No projects found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Name', 'Status', 'Description'],
          colWidths: [12, 30, 12, 40],
          wordWrap: true
        });

        projectList.forEach(project => {
          table.push([
            project.id,
            project.name,
            project.status,
            project.description?.substring(0, 37) + (project.description?.length > 37 ? '...' : '') || '-'
          ]);
        });

        console.log(table.toString());
        console.log(chalk.dim(`\nTotal: ${projectList.length} projects`));
      } catch (error) {
        console.error(chalk.red('Failed to list projects:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  projects
    .command('get <id>')
    .description('Get project details')
    .option('--json', 'Output as JSON')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(id, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid ID: must be a number'));
          process.exit(1);
        }
        const project = await getProject(projectId);

        if (options.json) {
          console.log(JSON.stringify(project, null, 2));
          return;
        }

        console.log(chalk.bold(project.name));
        console.log(chalk.dim(`ID: ${project.id}`));
        console.log(chalk.dim(`Status: ${project.status}`));
        console.log(chalk.dim(`Purpose: ${project.purpose || '-'}`));
        console.log(chalk.dim(`Description: ${project.description || '-'}`));
        console.log(chalk.dim(`Created: ${new Date(project.created_at).toLocaleDateString()}`));
        console.log(chalk.dim(`URL: ${project.app_url}`));

        console.log(chalk.dim('\nEnabled tools:'));
        project.dock
          .filter(d => d.enabled)
          .forEach(d => {
            console.log(chalk.dim(`  - ${d.title} (${d.name})`));
          });
      } catch (error) {
        console.error(chalk.red('Failed to get project:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  projects
    .command('create')
    .description('Create a new project')
    .requiredOption('-n, --name <name>', 'Project name')
    .option('-d, --description <description>', 'Project description')
    .option('--json', 'Output as JSON')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const project = await createProject(options.name, options.description);

        if (options.json) {
          console.log(JSON.stringify(project, null, 2));
          return;
        }

        console.log(chalk.green('✓ Project created'));
        console.log(chalk.dim(`ID: ${project.id}`));
        console.log(chalk.dim(`Name: ${project.name}`));
        console.log(chalk.dim(`URL: ${project.app_url}`));
      } catch (error) {
        console.error(chalk.red('Failed to create project:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  projects
    .command('archive <id>')
    .description('Archive a project')
    .action(async (id: string) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(id, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid ID: must be a number'));
          process.exit(1);
        }
        await archiveProject(projectId);
        console.log(chalk.green(`✓ Project ${projectId} archived`));
      } catch (error) {
        console.error(chalk.red('Failed to archive project:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return projects;
}
```

### src/commands/todos.ts

```typescript
import { Command } from 'commander';
import chalk from 'chalk';
import Table from 'cli-table3';
import {
  listTodoLists,
  getTodoList,
  createTodoList,
  listTodos,
  getTodo,
  createTodo,
  updateTodo,
  completeTodo,
  uncompleteTodo
} from '../lib/api.js';
import { isAuthenticated } from '../lib/config.js';

export function createTodoListsCommands(): Command {
  const todolists = new Command('todolists')
    .description('Manage to-do lists');

  todolists
    .command('list')
    .description('List to-do lists in a project')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('--json', 'Output as JSON')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const lists = await listTodoLists(projectId);

        if (options.json) {
          console.log(JSON.stringify(lists, null, 2));
          return;
        }

        if (lists.length === 0) {
          console.log(chalk.yellow('No to-do lists found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Name', 'Progress', 'Description'],
          colWidths: [12, 25, 15, 35],
          wordWrap: true
        });

        lists.forEach(list => {
          table.push([
            list.id,
            list.name,
            list.completed_ratio || '0/0',
            list.description?.substring(0, 32) + (list.description?.length > 32 ? '...' : '') || '-'
          ]);
        });

        console.log(table.toString());
        console.log(chalk.dim(`\nTotal: ${lists.length} lists`));
      } catch (error) {
        console.error(chalk.red('Failed to list to-do lists:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  todolists
    .command('create')
    .description('Create a to-do list')
    .requiredOption('-p, --project <id>', 'Project ID')
    .requiredOption('-n, --name <name>', 'List name')
    .option('-d, --description <description>', 'List description')
    .option('--json', 'Output as JSON')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const list = await createTodoList(projectId, options.name, options.description);

        if (options.json) {
          console.log(JSON.stringify(list, null, 2));
          return;
        }

        console.log(chalk.green('✓ To-do list created'));
        console.log(chalk.dim(`ID: ${list.id}`));
        console.log(chalk.dim(`Name: ${list.name}`));
      } catch (error) {
        console.error(chalk.red('Failed to create to-do list:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return todolists;
}

export function createTodosCommands(): Command {
  const todos = new Command('todos')
    .description('Manage to-dos');

  todos
    .command('list')
    .description('List to-dos in a to-do list')
    .requiredOption('-p, --project <id>', 'Project ID')
    .requiredOption('-l, --list <id>', 'To-do list ID')
    .option('--completed', 'Show completed to-dos')
    .option('--json', 'Output as JSON')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const listId = parseInt(options.list, 10);
        if (isNaN(listId)) {
          console.error(chalk.red('Invalid list ID: must be a number'));
          process.exit(1);
        }
        const todoList = await listTodos(projectId, listId, options.completed);

        if (options.json) {
          console.log(JSON.stringify(todoList, null, 2));
          return;
        }

        if (todoList.length === 0) {
          console.log(chalk.yellow('No to-dos found.'));
          return;
        }

        const table = new Table({
          head: ['ID', 'Status', 'Content', 'Due', 'Assignees'],
          colWidths: [12, 10, 35, 12, 20],
          wordWrap: true
        });

        todoList.forEach(todo => {
          table.push([
            todo.id,
            todo.completed ? chalk.green('✓') : chalk.dim('○'),
            todo.content.substring(0, 32) + (todo.content.length > 32 ? '...' : ''),
            todo.due_on || '-',
            todo.assignees?.map(a => a.name).join(', ') || '-'
          ]);
        });

        console.log(table.toString());
        console.log(chalk.dim(`\nTotal: ${todoList.length} to-dos`));
      } catch (error) {
        console.error(chalk.red('Failed to list to-dos:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  todos
    .command('get <id>')
    .description('Get to-do details')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('--json', 'Output as JSON')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const todoId = parseInt(id, 10);
        if (isNaN(todoId)) {
          console.error(chalk.red('Invalid todo ID: must be a number'));
          process.exit(1);
        }
        const todo = await getTodo(projectId, todoId);

        if (options.json) {
          console.log(JSON.stringify(todo, null, 2));
          return;
        }

        console.log(chalk.bold(todo.content));
        console.log(chalk.dim(`ID: ${todo.id}`));
        console.log(chalk.dim(`Status: ${todo.completed ? 'Completed' : 'Pending'}`));
        console.log(chalk.dim(`Description: ${todo.description || '-'}`));
        console.log(chalk.dim(`Due: ${todo.due_on || '-'}`));
        console.log(chalk.dim(`Starts: ${todo.starts_on || '-'}`));
        console.log(chalk.dim(`Assignees: ${todo.assignees?.map(a => a.name).join(', ') || '-'}`));
        console.log(chalk.dim(`Comments: ${todo.comments_count}`));
        console.log(chalk.dim(`URL: ${todo.app_url}`));
      } catch (error) {
        console.error(chalk.red('Failed to get to-do:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  todos
    .command('create')
    .description('Create a to-do')
    .requiredOption('-p, --project <id>', 'Project ID')
    .requiredOption('-l, --list <id>', 'To-do list ID')
    .requiredOption('-c, --content <content>', 'To-do content')
    .option('-d, --description <description>', 'To-do description')
    .option('--due <date>', 'Due date (YYYY-MM-DD)')
    .option('--starts <date>', 'Start date (YYYY-MM-DD)')
    .option('--assignees <ids>', 'Comma-separated assignee IDs')
    .option('--json', 'Output as JSON')
    .action(async (options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const listId = parseInt(options.list, 10);
        if (isNaN(listId)) {
          console.error(chalk.red('Invalid list ID: must be a number'));
          process.exit(1);
        }

        const todoOptions: {
          description?: string;
          due_on?: string;
          starts_on?: string;
          assignee_ids?: number[];
        } = {};

        if (options.description) todoOptions.description = options.description;
        if (options.due) todoOptions.due_on = options.due;
        if (options.starts) todoOptions.starts_on = options.starts;
        if (options.assignees) {
          todoOptions.assignee_ids = options.assignees.split(',').map((id: string) => parseInt(id.trim(), 10));
        }

        const todo = await createTodo(projectId, listId, options.content, todoOptions);

        if (options.json) {
          console.log(JSON.stringify(todo, null, 2));
          return;
        }

        console.log(chalk.green('✓ To-do created'));
        console.log(chalk.dim(`ID: ${todo.id}`));
        console.log(chalk.dim(`Content: ${todo.content}`));
      } catch (error) {
        console.error(chalk.red('Failed to create to-do:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  todos
    .command('update <id>')
    .description('Update a to-do')
    .requiredOption('-p, --project <id>', 'Project ID')
    .option('-c, --content <content>', 'New content')
    .option('-d, --description <description>', 'New description')
    .option('--due <date>', 'Due date (YYYY-MM-DD)')
    .option('--starts <date>', 'Start date (YYYY-MM-DD)')
    .option('--assignees <ids>', 'Comma-separated assignee IDs')
    .option('--json', 'Output as JSON')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const todoId = parseInt(id, 10);
        if (isNaN(todoId)) {
          console.error(chalk.red('Invalid todo ID: must be a number'));
          process.exit(1);
        }

        const updates: {
          content?: string;
          description?: string;
          due_on?: string | null;
          starts_on?: string | null;
          assignee_ids?: number[];
        } = {};

        if (options.content) updates.content = options.content;
        if (options.description) updates.description = options.description;
        if (options.due) updates.due_on = options.due;
        if (options.starts) updates.starts_on = options.starts;
        if (options.assignees) {
          updates.assignee_ids = options.assignees.split(',').map((id: string) => parseInt(id.trim(), 10));
        }

        const todo = await updateTodo(projectId, todoId, updates);

        if (options.json) {
          console.log(JSON.stringify(todo, null, 2));
          return;
        }

        console.log(chalk.green('✓ To-do updated'));
        console.log(chalk.dim(`ID: ${todo.id}`));
        console.log(chalk.dim(`Content: ${todo.content}`));
      } catch (error) {
        console.error(chalk.red('Failed to update to-do:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  todos
    .command('complete <id>')
    .description('Mark a to-do as complete')
    .requiredOption('-p, --project <id>', 'Project ID')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const todoId = parseInt(id, 10);
        if (isNaN(todoId)) {
          console.error(chalk.red('Invalid todo ID: must be a number'));
          process.exit(1);
        }
        await completeTodo(projectId, todoId);
        console.log(chalk.green(`✓ To-do ${todoId} completed`));
      } catch (error) {
        console.error(chalk.red('Failed to complete to-do:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  todos
    .command('uncomplete <id>')
    .description('Mark a to-do as incomplete')
    .requiredOption('-p, --project <id>', 'Project ID')
    .action(async (id: string, options) => {
      if (!isAuthenticated()) {
        console.log(chalk.yellow('Not authenticated. Run "basecamp auth login" to login.'));
        return;
      }

      try {
        const projectId = parseInt(options.project, 10);
        if (isNaN(projectId)) {
          console.error(chalk.red('Invalid project ID: must be a number'));
          process.exit(1);
        }
        const todoId = parseInt(id, 10);
        if (isNaN(todoId)) {
          console.error(chalk.red('Invalid todo ID: must be a number'));
          process.exit(1);
        }
        await uncompleteTodo(projectId, todoId);
        console.log(chalk.green(`✓ To-do ${todoId} marked as incomplete`));
      } catch (error) {
        console.error(chalk.red('Failed to uncomplete to-do:'), error instanceof Error ? error.message : error);
        process.exit(1);
      }
    });

  return todos;
}
```

### src/index.ts

```typescript
#!/usr/bin/env node

import { Command } from 'commander';
import { createAuthCommands, createAccountsCommand, createAccountCommand } from './commands/auth.js';
import { createProjectsCommands } from './commands/projects.js';
import { createTodoListsCommands, createTodosCommands } from './commands/todos.js';
import { createMessagesCommands } from './commands/messages.js';
import { createCampfiresCommands } from './commands/campfires.js';
import { createPeopleCommands, createMeCommand } from './commands/people.js';

const program = new Command();

program
  .name('basecamp')
  .description('CLI for managing Basecamp 4 projects, to-dos, messages, and campfires')
  .version('1.0.0');

// Auth commands
program.addCommand(createAuthCommands());
program.addCommand(createAccountsCommand());
program.addCommand(createAccountCommand());

// Resource commands
program.addCommand(createProjectsCommands());
program.addCommand(createTodoListsCommands());
program.addCommand(createTodosCommands());
program.addCommand(createMessagesCommands());
program.addCommand(createCampfiresCommands());
program.addCommand(createPeopleCommands());
program.addCommand(createMeCommand());

program.parse();
```

### src/lib/api.ts

```typescript
import got, { Got, Options, HTTPError } from 'got';
import chalk from 'chalk';
import { getValidAccessToken } from './auth.js';
import { getCurrentAccountId } from './config.js';
import type {
  BasecampProject,
  BasecampTodoList,
  BasecampTodo,
  BasecampMessage,
  BasecampCampfire,
  BasecampCampfireLine,
  BasecampPerson,
  BasecampDock
} from '../types/index.js';

const USER_AGENT = 'Basecamp CLI (emredoganer@github.com)';

async function createClient(): Promise<Got> {
  const accessToken = await getValidAccessToken();
  const accountId = getCurrentAccountId();

  if (!accountId) {
    throw new Error('No account selected. Please run: basecamp account set <id>');
  }

  return got.extend({
    prefixUrl: `https://3.basecampapi.com/${accountId}/`,
    headers: {
      'Authorization': `Bearer ${accessToken}`,
      'User-Agent': USER_AGENT,
      'Content-Type': 'application/json'
    },
    responseType: 'json',
    hooks: {
      beforeError: [
        (error) => {
          if (error instanceof HTTPError) {
            const { response } = error;
            if (response.statusCode === 429) {
              console.error(chalk.yellow('Rate limited. Please wait and try again.'));
            } else if (response.statusCode === 401) {
              console.error(chalk.red('Authentication failed. Please run: basecamp auth login'));
            } else if (response.statusCode === 404) {
              console.error(chalk.red('Resource not found.'));
            }
          }
          return error;
        }
      ]
    }
  });
}

// Projects
export async function listProjects(): Promise<BasecampProject[]> {
  const client = await createClient();
  const response = await client.get('projects.json').json<BasecampProject[]>();
  return response;
}

export async function getProject(projectId: number): Promise<BasecampProject> {
  const client = await createClient();
  const response = await client.get(`projects/${projectId}.json`).json<BasecampProject>();
  return response;
}

export async function createProject(name: string, description?: string): Promise<BasecampProject> {
  const client = await createClient();
  const response = await client.post('projects.json', {
    json: { name, description }
  }).json<BasecampProject>();
  return response;
}

export async function archiveProject(projectId: number): Promise<void> {
  const client = await createClient();
  await client.put(`projects/${projectId}.json`, {
    json: { status: 'archived' }
  });
}

// Todo Lists
export async function listTodoLists(projectId: number): Promise<BasecampTodoList[]> {
  const client = await createClient();
  const project = await getProject(projectId);
  const todosetDock = project.dock.find((d: BasecampDock) => d.name === 'todoset');

  if (!todosetDock) {
    throw new Error('To-do lists not enabled for this project');
  }

  const todosetId = todosetDock.id;
  const response = await client.get(`buckets/${projectId}/todosets/${todosetId}/todolists.json`).json<BasecampTodoList[]>();
  return response;
}

export async function getTodoList(projectId: number, todolistId: number): Promise<BasecampTodoList> {
  const client = await createClient();
  const response = await client.get(`buckets/${projectId}/todolists/${todolistId}.json`).json<BasecampTodoList>();
  return response;
}

export async function createTodoList(projectId: number, name: string, description?: string): Promise<BasecampTodoList> {
  const client = await createClient();
  const project = await getProject(projectId);
  const todosetDock = project.dock.find((d: BasecampDock) => d.name === 'todoset');

  if (!todosetDock) {
    throw new Error('To-do lists not enabled for this project');
  }

  const todosetId = todosetDock.id;
  const response = await client.post(`buckets/${projectId}/todosets/${todosetId}/todolists.json`, {
    json: { name, description }
  }).json<BasecampTodoList>();
  return response;
}

// Todos
export async function listTodos(projectId: number, todolistId: number, completed?: boolean): Promise<BasecampTodo[]> {
  const client = await createClient();
  const params = completed !== undefined ? `?completed=${completed}` : '';
  const response = await client.get(`buckets/${projectId}/todolists/${todolistId}/todos.json${params}`).json<BasecampTodo[]>();
  return response;
}

export async function getTodo(projectId: number, todoId: number): Promise<BasecampTodo> {
  const client = await createClient();
  const response = await client.get(`buckets/${projectId}/todos/${todoId}.json`).json<BasecampTodo>();
  return response;
}

export async function createTodo(
  projectId: number,
  todolistId: number,
  content: string,
  options?: {
    description?: string;
    assignee_ids?: number[];
    due_on?: string;
    starts_on?: string;
  }
): Promise<BasecampTodo> {
  const client = await createClient();
  const response = await client.post(`buckets/${projectId}/todolists/${todolistId}/todos.json`, {
    json: { content, ...options }
  }).json<BasecampTodo>();
  return response;
}

export async function updateTodo(
  projectId: number,
  todoId: number,
  updates: {
    content?: string;
    description?: string;
    assignee_ids?: number[];
    due_on?: string | null;
    starts_on?: string | null;
  }
): Promise<BasecampTodo> {
  const client = await createClient();
  const response = await client.put(`buckets/${projectId}/todos/${todoId}.json`, {
    json: updates
  }).json<BasecampTodo>();
  return response;
}

export async function completeTodo(projectId: number, todoId: number): Promise<void> {
  const client = await createClient();
  await client.post(`buckets/${projectId}/todos/${todoId}/completion.json`);
}

export async function uncompleteTodo(projectId: number, todoId: number): Promise<void> {
  const client = await createClient();
  await client.delete(`buckets/${projectId}/todos/${todoId}/completion.json`);
}

// Messages
export async function listMessages(projectId: number): Promise<BasecampMessage[]> {
  const client = await createClient();
  const project = await getProject(projectId);
  const messageboardDock = project.dock.find((d: BasecampDock) => d.name === 'message_board');

  if (!messageboardDock) {
    throw new Error('Message board not enabled for this project');
  }

  const messageboardId = messageboardDock.id;
  const response = await client.get(`buckets/${projectId}/message_boards/${messageboardId}/messages.json`).json<BasecampMessage[]>();
  return response;
}

export async function getMessage(projectId: number, messageId: number): Promise<BasecampMessage> {
  const client = await createClient();
  const response = await client.get(`buckets/${projectId}/messages/${messageId}.json`).json<BasecampMessage>();
  return response;
}

export async function createMessage(
  projectId: number,
  subject: string,
  content?: string
): Promise<BasecampMessage> {
  const client = await createClient();
  const project = await getProject(projectId);
  const messageboardDock = project.dock.find((d: BasecampDock) => d.name === 'message_board');

  if (!messageboardDock) {
    throw new Error('Message board not enabled for this project');
  }

  const messageboardId = messageboardDock.id;
  const response = await client.post(`buckets/${projectId}/message_boards/${messageboardId}/messages.json`, {
    json: { subject, content }
  }).json<BasecampMessage>();
  return response;
}

// Campfires
export async function listCampfires(projectId: number): Promise<BasecampCampfire[]> {
  const client = await createClient();
  const project = await getProject(projectId);
  const campfireDock = project.dock.find((d: BasecampDock) => d.name === 'chat');

  if (!campfireDock) {
    throw new Error('Campfire not enabled for this project');
  }

  // Return the campfire as an array
  const response = await client.get(`buckets/${projectId}/chats/${campfireDock.id}.json`).json<BasecampCampfire>();
  return [response];
}

export async function getCampfireLines(projectId: number, campfireId: number): Promise<BasecampCampfireLine[]> {
  const client = await createClient();
  const response = await client.get(`buckets/${projectId}/chats/${campfireId}/lines.json`).json<BasecampCampfireLine[]>();
  return response;
}

export async function sendCampfireLine(projectId: number, campfireId: number, content: string): Promise<BasecampCampfireLine> {
  const client = await createClient();
  const response = await client.post(`buckets/${projectId}/chats/${campfireId}/lines.json`, {
    json: { content }
  }).json<BasecampCampfireLine>();
  return response;
}

// People
export async function listPeople(projectId?: number): Promise<BasecampPerson[]> {
  const client = await createClient();
  const url = projectId ? `projects/${projectId}/people.json` : 'people.json';
  const response = await client.get(url).json<BasecampPerson[]>();
  return response;
}

export async function getPerson(personId: number): Promise<BasecampPerson> {
  const client = await createClient();
  const response = await client.get(`people/${personId}.json`).json<BasecampPerson>();
  return response;
}

export async function getMe(): Promise<BasecampPerson> {
  const client = await createClient();
  const response = await client.get('my/profile.json').json<BasecampPerson>();
  return response;
}
```

### src/lib/auth.ts

```typescript
import crypto from 'crypto';
import http from 'http';
import { URL } from 'url';
import open from 'open';
import got from 'got';
import chalk from 'chalk';
import type { BasecampTokens, BasecampAuthorization } from '../types/index.js';
import { getClientCredentials, setTokens, getTokens, clearTokens, isTokenExpired } from './config.js';

const OAUTH_BASE = 'https://launchpad.37signals.com';

// In-memory storage for OAuth flow state (only needed during the flow)
let pendingOAuthState: {
  state: string;
  codeVerifier: string;
} | null = null;

/**
 * Generate a cryptographically random string using base64url encoding
 * @param length - Number of random bytes (output will be longer due to base64 encoding)
 */
function generateRandomString(length: number): string {
  return crypto.randomBytes(length)
    .toString('base64url');
}

/**
 * Generate PKCE code verifier (43-128 characters as per RFC 7636)
 */
function generateCodeVerifier(): string {
  // 32 bytes = 43 characters in base64url encoding
  return generateRandomString(32);
}

/**
 * Generate PKCE code challenge from verifier using SHA256 (S256 method)
 * @param verifier - The code verifier to hash
 */
function generateCodeChallenge(verifier: string): string {
  return crypto
    .createHash('sha256')
    .update(verifier)
    .digest('base64url');
}

/**
 * Generate cryptographically random state for CSRF protection
 */
function generateState(): string {
  return generateRandomString(32);
}

export async function startOAuthFlow(): Promise<BasecampTokens> {
  const { clientId, clientSecret, redirectUri } = getClientCredentials();

  if (!clientId || !clientSecret) {
    throw new Error(
      'Missing OAuth credentials. Please set BASECAMP_CLIENT_ID and BASECAMP_CLIENT_SECRET environment variables,\n' +
      'or run: basecamp auth configure --client-id <id> --client-secret <secret>'
    );
  }

  // Generate PKCE values
  const codeVerifier = generateCodeVerifier();
  const codeChallenge = generateCodeChallenge(codeVerifier);

  // Generate state for CSRF protection
  const state = generateState();

  // Store state and code verifier for validation in callback
  pendingOAuthState = {
    state,
    codeVerifier
  };

  const parsedUri = new URL(redirectUri!);
  const port = parseInt(parsedUri.port) || 9292;

  return new Promise((resolve, reject) => {
    const server = http.createServer(async (req, res) => {
      const url = new URL(req.url!, `http://localhost:${port}`);

      if (url.pathname === '/callback') {
        const code = url.searchParams.get('code');
        const returnedState = url.searchParams.get('state');
        const error = url.searchParams.get('error');

        if (error) {
          res.writeHead(400, { 'Content-Type': 'text/html' });
          res.end('<html><body><h1>Authentication Failed</h1><p>You can close this window.</p></body></html>');
          server.close();
          pendingOAuthState = null;
          reject(new Error(`OAuth error: ${error}`));
          return;
        }

        // Validate state parameter for CSRF protection
        if (!returnedState || !pendingOAuthState || returnedState !== pendingOAuthState.state) {
          res.writeHead(400, { 'Content-Type': 'text/html' });
          res.end('<html><body><h1>Authentication Failed</h1><p>Invalid state parameter. Possible CSRF attack.</p></body></html>');
          server.close();
          pendingOAuthState = null;
          reject(new Error('OAuth error: State mismatch - possible CSRF attack'));
          return;
        }

        if (code) {
          try {
            const tokens = await exchangeCodeForTokens(
              code,
              clientId,
              clientSecret,
              redirectUri!,
              pendingOAuthState.codeVerifier
            );
            res.writeHead(200, { 'Content-Type': 'text/html' });
            res.end('<html><body><h1>Authentication Successful!</h1><p>You can close this window and return to the CLI.</p></body></html>');
            server.close();
            pendingOAuthState = null;
            resolve(tokens);
          } catch (err) {
            res.writeHead(500, { 'Content-Type': 'text/html' });
            res.end('<html><body><h1>Token Exchange Failed</h1><p>Please try again.</p></body></html>');
            server.close();
            pendingOAuthState = null;
            reject(err);
          }
        }
      }
    });

    server.listen(port, () => {
      // Build authorization URL with PKCE and state parameters
      const authParams = new URLSearchParams({
        type: 'web_server',
        client_id: clientId,
        redirect_uri: redirectUri!,
        state: state,
        code_challenge: codeChallenge,
        code_challenge_method: 'S256'
      });
      const authUrl = `${OAUTH_BASE}/authorization/new?${authParams.toString()}`;
      console.log(chalk.blue('Opening browser for authentication...'));
      console.log(chalk.dim(`If browser doesn't open, visit: ${authUrl}`));
      open(authUrl);
    });

    server.on('error', (err) => {
      pendingOAuthState = null;
      reject(new Error(`Failed to start OAuth callback server: ${err.message}`));
    });

    // Timeout after 5 minutes
    setTimeout(() => {
      server.close();
      pendingOAuthState = null;
      reject(new Error('Authentication timed out'));
    }, 5 * 60 * 1000);
  });
}

async function exchangeCodeForTokens(
  code: string,
  clientId: string,
  clientSecret: string,
  redirectUri: string,
  codeVerifier: string
): Promise<BasecampTokens> {
  const response = await got.post(`${OAUTH_BASE}/authorization/token`, {
    searchParams: {
      type: 'web_server',
      client_id: clientId,
      client_secret: clientSecret,
      redirect_uri: redirectUri,
      code,
      code_verifier: codeVerifier
    }
  }).json<{ access_token: string; refresh_token: string; expires_in: number }>();

  const tokens: BasecampTokens = {
    access_token: response.access_token,
    refresh_token: response.refresh_token,
    expires_at: Date.now() + (response.expires_in * 1000)
  };

  setTokens(tokens);
  return tokens;
}

export async function refreshTokens(): Promise<BasecampTokens> {
  const { clientId, clientSecret, redirectUri } = getClientCredentials();
  const currentTokens = getTokens();

  if (!currentTokens?.refresh_token) {
    throw new Error('No refresh token available. Please login again.');
  }

  if (!clientId || !clientSecret) {
    throw new Error('Missing OAuth credentials');
  }

  const response = await got.post(`${OAUTH_BASE}/authorization/token`, {
    searchParams: {
      type: 'refresh',
      client_id: clientId,
      client_secret: clientSecret,
      refresh_token: currentTokens.refresh_token
    }
  }).json<{ access_token: string; expires_in: number }>();

  const tokens: BasecampTokens = {
    access_token: response.access_token,
    refresh_token: currentTokens.refresh_token,
    expires_at: Date.now() + (response.expires_in * 1000)
  };

  setTokens(tokens);
  return tokens;
}

export async function getValidAccessToken(): Promise<string> {
  const tokens = getTokens();

  if (!tokens?.access_token) {
    throw new Error('Not authenticated. Please run: basecamp auth login');
  }

  if (isTokenExpired()) {
    console.log(chalk.dim('Token expired, refreshing...'));
    const newTokens = await refreshTokens();
    return newTokens.access_token;
  }

  return tokens.access_token;
}

export async function getAuthorization(): Promise<BasecampAuthorization> {
  const accessToken = await getValidAccessToken();

  const response = await got.get(`${OAUTH_BASE}/authorization.json`, {
    headers: {
      'Authorization': `Bearer ${accessToken}`,
      'User-Agent': 'Basecamp CLI (emredoganer@github.com)'
    }
  }).json<BasecampAuthorization>();

  return response;
}

export function logout(): void {
  clearTokens();
}
```

### src/lib/config.ts

```typescript
import Conf from 'conf';
import crypto from 'crypto';
import os from 'os';
import type { BasecampConfig, BasecampTokens } from '../types/index.js';

// =============================================================================
// Encryption utilities for secure token storage
// =============================================================================

/**
 * Generate a machine-specific encryption key
 * This provides better security than plain text while not requiring external dependencies
 * Note: For maximum security, consider using system keychain (macOS Keychain, Windows Credential Manager)
 */
function getEncryptionKey(): Buffer {
  const machineId = `${os.hostname()}-${os.userInfo().username}-basecamp-cli-tokens`;
  return crypto.createHash('sha256').update(machineId).digest();
}

/**
 * Encrypt a string using AES-256-CBC
 * @param text Plain text to encrypt
 * @returns Encrypted string in format "iv:encryptedData"
 */
function encrypt(text: string): string {
  const iv = crypto.randomBytes(16);
  const cipher = crypto.createCipheriv('aes-256-cbc', getEncryptionKey(), iv);
  let encrypted = cipher.update(text, 'utf8', 'hex');
  encrypted += cipher.final('hex');
  return iv.toString('hex') + ':' + encrypted;
}

/**
 * Decrypt a string that was encrypted with encrypt()
 * @param text Encrypted string in format "iv:encryptedData"
 * @returns Decrypted plain text
 */
function decrypt(text: string): string {
  try {
    const [ivHex, encrypted] = text.split(':');
    if (!ivHex || !encrypted) {
      throw new Error('Invalid encrypted format');
    }
    const iv = Buffer.from(ivHex, 'hex');
    const decipher = crypto.createDecipheriv('aes-256-cbc', getEncryptionKey(), iv);
    let decrypted = decipher.update(encrypted, 'hex', 'utf8');
    decrypted += decipher.final('utf8');
    return decrypted;
  } catch {
    // If decryption fails, the data might be in plain text (legacy)
    // Return as-is to allow migration
    return text;
  }
}

/**
 * Check if a string appears to be encrypted (has iv:data format)
 */
function isEncrypted(text: string): boolean {
  if (!text) return false;
  const parts = text.split(':');
  // Encrypted format: 32 char hex IV + ':' + encrypted data
  return parts.length === 2 && parts[0].length === 32 && /^[0-9a-f]+$/i.test(parts[0]);
}

// =============================================================================
// Configuration store
// =============================================================================

const config = new Conf<BasecampConfig>({
  projectName: 'basecamp-cli',
  schema: {
    tokens: {
      type: 'object',
      properties: {
        access_token: { type: 'string' },
        refresh_token: { type: 'string' },
        expires_at: { type: 'number' }
      }
    },
    currentAccountId: { type: 'number' },
    clientId: { type: 'string' },
    redirectUri: { type: 'string' }
    // Note: clientSecret is intentionally NOT stored in config for security.
    // It must be provided via BASECAMP_CLIENT_SECRET environment variable.
  }
});

// =============================================================================
// Token management with encryption
// =============================================================================

export function getTokens(): BasecampTokens | undefined {
  const storedTokens = config.get('tokens');
  if (!storedTokens) return undefined;

  // Ensure required fields exist
  if (!storedTokens.access_token || !storedTokens.refresh_token) {
    return undefined;
  }

  // Decrypt tokens if they are encrypted
  const access_token = isEncrypted(storedTokens.access_token)
    ? decrypt(storedTokens.access_token)
    : storedTokens.access_token; // Legacy plain text support

  const refresh_token = isEncrypted(storedTokens.refresh_token)
    ? decrypt(storedTokens.refresh_token)
    : storedTokens.refresh_token; // Legacy plain text support

  return {
    access_token,
    refresh_token,
    expires_at: storedTokens.expires_at
  };
}

export function setTokens(tokens: BasecampTokens): void {
  // Encrypt sensitive token values before storing
  const encryptedTokens = {
    access_token: tokens.access_token ? encrypt(tokens.access_token) : undefined,
    refresh_token: tokens.refresh_token ? encrypt(tokens.refresh_token) : undefined,
    expires_at: tokens.expires_at
  };
  config.set('tokens', encryptedTokens);
}

export function clearTokens(): void {
  config.delete('tokens');
}

// =============================================================================
// Account management
// =============================================================================

export function getCurrentAccountId(): number | undefined {
  return config.get('currentAccountId');
}

export function setCurrentAccountId(accountId: number): void {
  config.set('currentAccountId', accountId);
}

// =============================================================================
// Client credentials
// =============================================================================

/**
 * Get OAuth client credentials.
 *
 * SECURITY NOTE: Client secret is ONLY read from the BASECAMP_CLIENT_SECRET
 * environment variable and is never stored in the config file.
 *
 * Client ID and redirect URI can be stored in config as they are not sensitive.
 */
export function getClientCredentials(): { clientId?: string; clientSecret?: string; redirectUri?: string } {
  const clientSecret = process.env.BASECAMP_CLIENT_SECRET;

  if (!clientSecret) {
    throw new Error(
      'BASECAMP_CLIENT_SECRET environment variable is not set.\n\n' +
      'For security, the client secret must be provided via environment variable.\n' +
      'Set it using:\n' +
      '  export BASECAMP_CLIENT_SECRET="your-client-secret"\n\n' +
      'Or add it to your shell profile (~/.bashrc, ~/.zshrc, etc.)'
    );
  }

  return {
    clientId: config.get('clientId') || process.env.BASECAMP_CLIENT_ID,
    clientSecret,
    redirectUri: config.get('redirectUri') || process.env.BASECAMP_REDIRECT_URI || 'http://localhost:9292/callback'
  };
}

/**
 * Store non-sensitive client configuration.
 *
 * SECURITY NOTE: This function intentionally does NOT accept or store
 * the client secret. The client secret must be provided via the
 * BASECAMP_CLIENT_SECRET environment variable.
 */
export function setClientConfig(clientId: string, redirectUri?: string): void {
  config.set('clientId', clientId);
  if (redirectUri) {
    config.set('redirectUri', redirectUri);
  }
}

// =============================================================================
// Utility functions
// =============================================================================

export function clearAll(): void {
  config.clear();
}

export function isAuthenticated(): boolean {
  const tokens = getTokens();
  return !!tokens?.access_token;
}

export function isTokenExpired(): boolean {
  const tokens = getTokens();
  if (!tokens?.expires_at) return true;
  return Date.now() >= tokens.expires_at - 60000; // 1 minute buffer
}

export { config };
```

### src/types/index.ts

```typescript
export interface BasecampTokens {
  access_token: string;
  refresh_token: string;
  expires_at: number;
}

export interface BasecampAccount {
  id: number;
  name: string;
  product: string;
  href: string;
  app_href: string;
}

export interface BasecampIdentity {
  id: number;
  first_name: string;
  last_name: string;
  email_address: string;
}

export interface BasecampAuthorization {
  expires_at: string;
  identity: BasecampIdentity;
  accounts: BasecampAccount[];
}

export interface BasecampProject {
  id: number;
  status: string;
  created_at: string;
  updated_at: string;
  name: string;
  description: string;
  purpose: string;
  clients_enabled: boolean;
  bookmark_url: string;
  url: string;
  app_url: string;
  dock: BasecampDock[];
  bookmarked: boolean;
}

export interface BasecampDock {
  id: number;
  title: string;
  name: string;
  enabled: boolean;
  position: number;
  url: string;
  app_url: string;
}

export interface BasecampTodoList {
  id: number;
  status: string;
  visible_to_clients: boolean;
  created_at: string;
  updated_at: string;
  title: string;
  inherits_status: boolean;
  type: string;
  url: string;
  app_url: string;
  bookmark_url: string;
  subscription_url: string;
  comments_count: number;
  comments_url: string;
  parent: BasecampParent;
  bucket: BasecampBucket;
  creator: BasecampPerson;
  description: string;
  completed: boolean;
  completed_ratio: string;
  name: string;
  todos_url: string;
  groups_url: string;
  app_todos_url: string;
}

export interface BasecampTodo {
  id: number;
  status: string;
  visible_to_clients: boolean;
  created_at: string;
  updated_at: string;
  title: string;
  inherits_status: boolean;
  type: string;
  url: string;
  app_url: string;
  bookmark_url: string;
  subscription_url: string;
  comments_count: number;
  comments_url: string;
  parent: BasecampParent;
  bucket: BasecampBucket;
  creator: BasecampPerson;
  description: string;
  completed: boolean;
  content: string;
  starts_on: string | null;
  due_on: string | null;
  assignees: BasecampPerson[];
  completion_subscribers: BasecampPerson[];
  completion_url: string;
  completion?: {
    created_at: string;
    creator: BasecampPerson;
  };
}

export interface BasecampParent {
  id: number;
  title: string;
  type: string;
  url: string;
  app_url: string;
}

export interface BasecampBucket {
  id: number;
  name: string;
  type: string;
}

export interface BasecampPerson {
  id: number;
  attachable_sgid: string;
  name: string;
  email_address: string;
  personable_type: string;
  title: string;
  bio: string | null;
  location: string | null;
  created_at: string;
  updated_at: string;
  admin: boolean;
  owner: boolean;
  client: boolean;
  employee: boolean;
  time_zone: string;
  avatar_url: string;
  company?: BasecampCompany;
  can_manage_projects: boolean;
  can_manage_people: boolean;
}

export interface BasecampCompany {
  id: number;
  name: string;
}

export interface BasecampMessage {
  id: number;
  status: string;
  visible_to_clients: boolean;
  created_at: string;
  updated_at: string;
  title: string;
  inherits_status: boolean;
  type: string;
  url: string;
  app_url: string;
  bookmark_url: string;
  subscription_url: string;
  comments_count: number;
  comments_url: string;
  parent: BasecampParent;
  bucket: BasecampBucket;
  creator: BasecampPerson;
  content: string;
  subject: string;
}

export interface BasecampCampfire {
  id: number;
  status: string;
  visible_to_clients: boolean;
  created_at: string;
  updated_at: string;
  title: string;
  inherits_status: boolean;
  type: string;
  url: string;
  app_url: string;
  bookmark_url: string;
  subscription_url: string;
  lines_url: string;
  bucket: BasecampBucket;
  topic: string;
}

export interface BasecampCampfireLine {
  id: number;
  status: string;
  visible_to_clients: boolean;
  created_at: string;
  updated_at: string;
  title: string;
  inherits_status: boolean;
  type: string;
  url: string;
  app_url: string;
  parent: BasecampParent;
  bucket: BasecampBucket;
  creator: BasecampPerson;
  content: string;
}

export interface BasecampConfig {
  tokens?: BasecampTokens;
  currentAccountId?: number;
  clientId?: string;
  redirectUri?: string;
  // Note: clientSecret is intentionally NOT stored in config for security.
  // It must be provided via BASECAMP_CLIENT_SECRET environment variable.
}

export interface PaginatedResponse<T> {
  data: T[];
  nextPage?: string;
  totalCount?: number;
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
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "outDir": "./dist",
    "rootDir": "./src",
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "resolveJsonModule": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

