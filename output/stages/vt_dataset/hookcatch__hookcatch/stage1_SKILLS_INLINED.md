---
name: hookcatch
description: Test webhooks and expose local services using HookCatch - a developer-friendly webhook testing tool
user-invocable: true
metadata: {"openclaw":{"emoji":"🪝","requires":{"bins":["hookcatch"],"env":["HOOKCATCH_API_KEY"]},"primaryEnv":"HOOKCATCH_API_KEY","homepage":"https://hookcatch.dev","install":[{"id":"npm","kind":"node","packages":["hookcatch"],"bins":["hookcatch"],"label":"Install HookCatch CLI (npm)"}]}}
---

# HookCatch - Webhook Testing & Tunneling for OpenClaw

HookCatch is a webhook testing and localhost tunneling tool that lets you:
- Create webhook bins to capture and inspect HTTP requests
- Tunnel your localhost to test webhooks locally
- Manage bins and view captured requests programmatically

Perfect for testing webhook integrations (Stripe, Twilio, GitHub, etc.) from your OpenClaw skills.

## Quick Start

1. **Authenticate with HookCatch:**
   ```bash
   hookcatch login
   # Or use API token (recommended for automation):
   hookcatch token generate
   export HOOKCATCH_API_KEY="hc_live_..."
   ```

2. **Create a webhook bin:**
   ```bash
   hookcatch bin create --name "Test Stripe Webhooks"
   # Returns: https://hookcatch.dev/b/abc123xyz
   ```


3. **View created bins:**
   ```bash
   hookcatch bin list
   ```


4. **View captured requests:**
   ```bash
   hookcatch bin requests abc123xyz --format json
   ```
   OR

   ```bash
   hookcatch bin requests --binId abc123xyz --format json
   ```


## Available Commands

### Bin Management

**Create a new webhook bin:**
```bash
hookcatch bin create [--name "My Bin"] [--private] [--password "secret"] [--format json]
```
Options:
- `--name`: Optional bin name for organization
- `--private`: Create private bin (PLUS+ tier required)
- `--password`: Set password for private bin (min 4 chars)
- `--format`: Output format (`json` recommended for automation)

Returns: Bin ID, webhook URL, and view URL

**List your bins:**
```bash
hookcatch bin list [--format json]
```
Shows all your bins with request counts and status.

**Get requests for a bin:**
```bash
hookcatch bin requests <binId> [--limit 50] [--format json|table] [--method GET] [--password "secret"]
```
Options:
- `--limit`: Number of requests to fetch (default: 50)
- `--format`: Output format - `json` for scripts, `table` for viewing
- `--method`: Filter by HTTP method (GET, POST, etc.)
- `--password`: Password for private bins (if required; owners can use their auth token)

**Show a single request:**
```bash
hookcatch request <requestId> <binId> [--format json|pretty] [--password "secret"]
```

**Delete a bin:**
```bash
hookcatch bin delete <binId> --yes
```

**Update a bin:**
```bash
hookcatch bin update <binId> --name "New Name"
hookcatch bin update <binId> --private --password "secret123"
hookcatch bin update <binId> --public
```

**Show a single request:**
```bash
hookcatch request <requestId> <binId> [--format json|pretty]
```

**Replay a request to a new URL:**
```bash
hookcatch replay <binId> <requestId> <url>
hookcatch replay --binId <binId> --requestId <requestId> --url <url>
```

### Localhost Tunneling

**Expose your localhost:**
```bash
hookcatch tunnel 3000
# Creates: https://hookcatch.dev/tunnel/xyz789
```

**List active tunnels:**
```bash
hookcatch tunnel list
```

**Stop a tunnel:**
```bash
hookcatch stop <tunnelId>
```

Forward incoming requests from the public URL to your local port 3000.

**Tunnel limits:**
- FREE: 5 min/session, 3 sessions/day
- PLUS: 1h/session, unlimited
- PRO/ENTERPRISE: Unlimited

### API Token Management

**Generate long-lived API token:**
```bash
hookcatch token generate
# Store the token for automation
export HOOKCATCH_API_KEY="hc_live_..."
```

**Check token status:**
```bash
hookcatch token status
```

**Revoke token:**
```bash
hookcatch token revoke --yes
```

**Account status:**
```bash
hookcatch status
hookcatch whoami
```

## Usage Examples for OpenClaw Skills

### Example 1: Test Stripe Webhooks

```bash
# Create a bin for Stripe
BIN_URL=$(hookcatch bin create --name "Stripe Test" --format json | jq -r '.url')

# Use this URL in Stripe dashboard as webhook endpoint
echo "Configure Stripe webhooks to: $BIN_URL"

# Wait for webhooks...
sleep 10

# Fetch and analyze captured webhooks
hookcatch bin requests abc123xyz --format json | jq '.[] | {event: .body.type, amount: .body.data.object.amount}'
```

### Example 2: Test Local API

```bash
# Start your local API on port 8000
# python -m http.server 8000 &

# Expose it via tunnel
hookcatch tunnel 8000 --password <password>

# Now external services can reach your local API via:
# https://hookcatch.dev/tunnel/xyz789
```

### Example 3: Debug GitHub Webhooks

```bash
# Create bin
hookcatch bin create --name "GitHub Webhooks"

# In GitHub repo settings, add webhook URL
# Trigger events (push, PR, etc.)

# View requests
hookcatch bin requests abc123xyz --method POST --limit 10
```

## Integration with OpenClaw Skills

When building OpenClaw skills that need to test webhooks:

```javascript
// In your skill script
import { exec } from 'child_process';
import { promisify } from 'util';

const execAsync = promisify(exec);

// Create a bin
const { stdout } = await execAsync('hookcatch bin create --format json');
const { binId, url } = JSON.parse(stdout);

// Use the webhook URL in your integration
console.log(`Webhook URL: ${url}`);

// Later, fetch requests
const { stdout: requests } = await execAsync(
  `hookcatch bin requests ${binId} --format json`
);
const captured = JSON.parse(requests);

// Process captured webhooks
for (const req of captured) {
  console.log(`${req.method} ${req.path}: ${JSON.stringify(req.body)}`);
}
```

## Environment Variables

- `HOOKCATCH_API_KEY` - API token for authentication (recommended for automation)
- `HOOKCATCH_API_URL` - Override API URL (default: https://api.hookcatch.dev)


## Benefits for OpenClaw Users

- **No more ngrok setup**: Use HookCatch tunnels for quick local testing
- **Webhook inspection**: See exactly what Stripe/Twilio/etc. is sending
- **Automation-friendly**: JSON output for easy parsing in skills
- **Private bins**: Keep your test data secure with password protection
- **Fast & simple**: One command to create bins or tunnels

## Getting Help

- Documentation: https://docs.hookcatch.dev
- Discord: Join #hookcatch in OpenClaw Discord
- GitHub: https://github.com/hookcatch/cli
- Email: support@hookcatch.dev

## Tips

1. **Use API tokens for skills**: Generate a token once and use it in `HOOKCATCH_API_KEY`
2. **JSON format for automation**: Always use `--format json` when parsing in scripts
3. **Private bins for sensitive data**: Use `--private` for production webhook testing
4. **Clean up after testing**: Delete bins with `hookcatch bin delete` to stay within limits

---

**Built for OpenClaw by the HookCatch team** 🪝

## [Additional Markdown]

### README.md

# HookCatch Skill for OpenClaw

This OpenClaw skill enables your AI assistant to test webhooks and expose local services using [HookCatch](https://hookcatch.dev).

## Installation

### Via ClawHub (Recommended)

```bash
clawhub install hookcatch
```

### Manual Installation

1. Install the HookCatch CLI globally:
   ```bash
   npm install -g hookcatch
   ```

2. Install the OpenClaw skill wrapper (optional, provides better AI formatting):
   ```bash
   npm install -g @hookcatch/openclaw-skill
   ```

3. Copy this skill directory to your OpenClaw workspace:
   ```bash
   cp -r skills/hookcatch ~/.openclaw/skills/
   ```

4. Set up authentication:
   ```bash
   hookcatch login
   # Or generate an API token:
   hookcatch token generate
   export HOOKCATCH_API_KEY="hc_live_..."
   ```

5. Add the API key to your OpenClaw config (`~/.openclaw/openclaw.json`):
   ```json
   {
     "skills": {
       "entries": {
         "hookcatch": {
           "enabled": true,
           "apiKey": "hc_live_..."
         }
       }
     }
   }
   ```

## Usage

The skill provides two ways to interact with HookCatch:

1. **Direct CLI** (use `hookcatch` command directly)
2. **Skill Wrapper** (use `hookcatch-skill` for AI-optimized output)

The wrapper automatically:
- Formats output as JSON for better AI parsing
- Maps `HOOKCATCH_API_KEY` → `HOOKCATCH_TOKEN`
- Provides structured error messages
- Validates authentication before commands

## What is HookCatch?

HookCatch is a webhook testing and localhost tunneling tool that lets you:
- **Create webhook bins** to capture and inspect HTTP requests
- **Tunnel localhost** to test webhooks locally without deploying
- **Manage bins programmatically** via CLI

Perfect for testing integrations with Stripe, Twilio, GitHub, SendGrid, and any other webhook-based services.

## Usage Examples

### Create a Webhook Bin

Ask OpenClaw:
> "Create a HookCatch bin for testing Stripe webhooks"

OpenClaw will:
1. Run `hookcatch bin create --name "Stripe Test"`
2. Return the webhook URL: `https://hookcatch.dev/b/abc123xyz`
3. You can use this URL in your Stripe dashboard

### View Captured Requests

Ask OpenClaw:
> "Show me the last 10 requests to bin abc123xyz"

OpenClaw will:
1. Run `hookcatch bin requests abc123xyz --limit 10 --format json`
2. Parse and display the captured webhooks
3. Show method, path, headers, body for each request

If the bin is private:
```bash
hookcatch bin requests abc123xyz --password "secret123" --format json
```

To inspect a single request in detail:
```bash
hookcatch request <requestId> <binId> --format json
```

To inspect a single request in detail:
```bash
hookcatch request <requestId> <binId> --format json
```

### Expose Localhost

Ask OpenClaw:
> "Expose my local server on port 3000"

OpenClaw will:
1. Run `hookcatch tunnel 3000`
2. Return the public URL: `https://hookcatch.dev/tunnel/xyz789`
3. Forward requests to your local port 3000

## Configuration

### Environment Variables

- `HOOKCATCH_API_KEY` - Your API token (get with `hookcatch token generate`)
- `HOOKCATCH_API_URL` - Override API URL (default: https://api.hookcatch.dev)

### OpenClaw Config

In `~/.openclaw/openclaw.json`:

```json
{
  "skills": {
    "entries": {
      "hookcatch": {
        "enabled": true,
        "apiKey": "hc_live_...",
        "env": {
          "HOOKCATCH_API_KEY": "hc_live_..."
        }
      }
    }
  }
}
```

## Why HookCatch for OpenClaw?

1. **Better than ngrok**: No complex setup, works instantly
2. **Webhook inspection**: See exactly what services are sending
3. **Automation-friendly**: JSON output for easy parsing
4. **OpenClaw-optimized**: Designed for AI assistant workflows
5. **Free tier**: Generous limits for personal projects

## Commands Available to OpenClaw

- `hookcatch bin create` - Create webhook bin
- `hookcatch bin list` - List your bins
- `hookcatch bin requests <binId>` - Get captured requests
- `hookcatch bin update <binId>` - Update bin settings (name/private/password)
- `hookcatch bin delete <binId>` - Delete a bin
- `hookcatch request <requestId> <binId>` - Show a single request
- `hookcatch replay <binId> <requestId> <url>` - Replay a request to a target URL
- `hookcatch tunnel <port>` - Expose localhost
- `hookcatch tunnel list` - List active tunnels
- `hookcatch stop <tunnelId>` - Stop an active tunnel
- `hookcatch token generate` - Generate API token
- `hookcatch token status` - Check token status
- `hookcatch token revoke` - Revoke API token
- `hookcatch status` / `hookcatch whoami` - Show account details

## Troubleshooting

### "Not authenticated" error

Generate an API token:
```bash
hookcatch token generate
export HOOKCATCH_API_KEY="hc_live_..."
```

### CLI not found

Install globally:
```bash
npm install -g hookcatch
```

### Tunnel expires too quickly (FREE tier)

FREE tier tunnels last 5 minutes per session (3 sessions/day). Upgrade to PLUS for 1-hour sessions or PRO for unlimited.

## Support

- **Documentation**: https://docs.hookcatch.dev
- **GitHub**: https://github.com/hookcatch/cli
- **Discord**: Join #hookcatch in the OpenClaw Discord
- **Email**: support@hookcatch.dev

## Contributing

This skill is open source! Contributions welcome:
- Report issues: https://github.com/hookcatch/openclaw-skill/issues
- Submit PRs: https://github.com/hookcatch/openclaw-skill/pulls

## License

MIT License - See LICENSE file

---

**Built with ❤️ for the OpenClaw community** 🪝

### STRUCTURE.md

# OpenClaw Skill Structure Explanation

## Directory Structure

```
skills/hookcatch/
├── bin/
│   └── hookcatch-skill          # AI-optimized wrapper (optional)
├── SKILL.md                     # OpenClaw skill definition (REQUIRED)
├── README.md                    # Installation & usage guide (REQUIRED)
├── package.json                 # NPM package config (for wrapper)
├── test.sh                      # Test script
└── .gitignore                   # Git ignore file
```

## Two Ways to Use the Skill

### 1. Direct CLI Usage (Simple)
OpenClaw agents call the `hookcatch` CLI directly:
```bash
hookcatch bin create --name "Test"
hookcatch bin list --format json
hookcatch tunnel 3000
```

**Pros:**
- No additional wrapper needed
- Direct access to all CLI features
- Simpler installation

**Cons:**
- Output might not be optimally formatted for AI parsing
- Environment variable mismatch (`HOOKCATCH_API_KEY` vs `HOOKCATCH_TOKEN`)
- Less structured error messages

### 2. Skill Wrapper (Enhanced)
OpenClaw agents use `hookcatch-skill` wrapper:
```bash
hookcatch-skill bin create --name "Test"
hookcatch-skill bin list
hookcatch-skill tunnel 3000
```

**Pros:**
- Automatically formats output as JSON
- Maps `HOOKCATCH_API_KEY` → `HOOKCATCH_TOKEN`
- Structured error messages for AI
- Better authentication validation
- Provides help text in JSON format

**Cons:**
- Requires additional NPM package
- Extra layer of indirection

## What Each File Does

### `SKILL.md` (REQUIRED)
The official skill definition that OpenClaw reads. Contains:
- Frontmatter with metadata (name, description, requirements)
- AgentSkills-compatible format
- Installation instructions
- Command documentation
- Usage examples

**AgentSkills Metadata:**
```yaml
metadata: {
  "openclaw": {
    "emoji": "🪝",
    "requires": {
      "bins": ["hookcatch"],
      "env": ["HOOKCATCH_API_KEY"]
    },
    "primaryEnv": "HOOKCATCH_API_KEY",
    "homepage": "https://hookcatch.dev",
    "install": [{
      "id": "npm",
      "kind": "node",
      "packages": ["hookcatch"],
      "bins": ["hookcatch"],
      "label": "Install HookCatch CLI (npm)"
    }]
  }
}
```

### `README.md` (REQUIRED)
Human-readable documentation:
- Installation instructions
- Setup steps
- Usage examples
- Troubleshooting
- Links to main docs

### `bin/hookcatch-skill` (OPTIONAL)
Node.js wrapper script that:
1. Checks for `HOOKCATCH_API_KEY` environment variable
2. Maps it to `HOOKCATCH_TOKEN` for the CLI
3. Forces `--format json` for bin commands
4. Provides structured error messages
5. Shows help as JSON when no args provided

### `package.json` (OPTIONAL)
NPM package definition for the wrapper:
- Defines `@hookcatch/openclaw-skill` package
- Declares `hookcatch-skill` bin
- Sets peer dependency on `hookcatch` CLI
- Enables separate installation

### `test.sh` (OPTIONAL)
Bash script to test the skill:
- Checks CLI installation
- Checks wrapper installation
- Validates authentication
- Tests basic commands
- Provides helpful error messages

## Installation Flow

### Via ClawHub (Recommended)
```bash
clawhub install hookcatch
```
This installs:
1. The skill definition (SKILL.md)
2. The hookcatch CLI (via npm)
3. Sets up environment variables

### Manual Installation
```bash
# Install CLI
npm install -g hookcatch

# Optional: Install wrapper
npm install -g @hookcatch/openclaw-skill

# Copy skill to OpenClaw
cp -r skills/hookcatch ~/.openclaw/skills/

# Authenticate
hookcatch token generate
export HOOKCATCH_API_KEY="hc_live_..."
```

## Why the Wrapper is Optional

The wrapper (`bin/hookcatch-skill`) is **optional** because:

1. **The CLI is already AI-friendly**: It supports `--format json` and provides structured output
2. **OpenClaw can call binaries directly**: No wrapper needed for basic usage
3. **Flexibility**: Users can choose direct CLI or enhanced wrapper
4. **Separation of concerns**: CLI can be used independently of OpenClaw

## Best Practice

**For OpenClaw Submission:**
- Include `bin/hookcatch-skill` wrapper ✅
- It provides better AI agent experience
- Helps with authentication mapping
- Provides consistent JSON output

**For Users:**
- Let them choose: direct CLI or wrapper
- Document both approaches
- Wrapper is recommended for automation

## Comparison with Other Skills

### Minimal Skill (Direct CLI)
```
skills/mytool/
├── SKILL.md
└── README.md
```
Relies entirely on existing CLI

### Enhanced Skill (With Wrapper)
```
skills/mytool/
├── bin/
│   └── mytool-skill
├── SKILL.md
├── README.md
└── package.json
```
Adds AI-optimized wrapper for better experience

### Full Skill (With Code)
```
skills/mytool/
├── src/
│   └── index.js
├── bin/
│   └── mytool-skill
├── SKILL.md
├── README.md
└── package.json
```
Implements full logic in skill (rare)

## Recommendation

**Current Structure (Enhanced Skill) ✅**

Your HookCatch skill follows the **enhanced skill** pattern:
- Core functionality in separate CLI (`hookcatch`)
- Optional wrapper for better AI experience (`hookcatch-skill`)
- Well documented (SKILL.md + README.md)
- Testable (test.sh)

This is the **best practice** for skills that wrap existing tools!

## Summary

**Do you need bin/hookcatch-skill?**
- **No, not required** - OpenClaw can use `hookcatch` CLI directly
- **Yes, recommended** - Provides better AI agent experience
- **Your choice** - Document both approaches

**Current status:** ✅ Complete with optional wrapper for enhanced experience


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hookcatch",
  "slug": "hookcatch",
  "displayName": "HookCatch",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771349934194,
    "commit": "https://github.com/openclaw/skills/commit/60ed01876b9afe8b1aa27584caaa0f80d87d8fe2"
  },
  "history": []
}
```

### bin/hookcatch-skill.js

```javascript
#!/usr/bin/env node

/**
 * HookCatch Skill Wrapper for OpenClaw
 * 
 * This wrapper provides AI-friendly output formatting and error handling
 * for the HookCatch CLI when used by OpenClaw agents.
 */

const { spawn } = require('child_process');
const path = require('path');

// Check if HOOKCATCH_API_KEY is set
if (!process.env.HOOKCATCH_API_KEY && !process.env.HOOKCATCH_TOKEN) {
  console.error(JSON.stringify({
    error: 'Authentication required',
    message: 'Set HOOKCATCH_API_KEY environment variable. Generate one with: hookcatch token generate',
    action: 'run_command',
    command: 'hookcatch token generate'
  }));
  process.exit(1);
}

// Get command arguments
const args = process.argv.slice(2);

if (args.length === 0) {
  console.log(JSON.stringify({
    name: 'HookCatch',
    version: '1.0.0',
    description: 'Webhook testing and localhost tunneling',
    commands: [
      { name: 'bin create', description: 'Create a new webhook bin' },
      { name: 'bin list', description: 'List your webhook bins' },
      { name: 'bin requests <binId>', description: 'Get captured requests' },
      { name: 'bin update <binId>', description: 'Update bin settings' },
      { name: 'bin delete <binId>', description: 'Delete a bin' },
      { name: 'request <requestId> <binId>', description: 'Show a single request' },
      { name: 'replay <binId> <requestId> <url>', description: 'Replay a request to a target URL' },
      { name: 'tunnel <port>', description: 'Create localhost tunnel' },
      { name: 'tunnel list', description: 'List active tunnels' },
      { name: 'stop <tunnelId>', description: 'Stop an active tunnel' },
      { name: 'token generate', description: 'Generate API token' },
      { name: 'token status', description: 'Check token status' },
      { name: 'token revoke', description: 'Revoke API token' },
      { name: 'status', description: 'Show account details' }
    ],
    usage: 'hookcatch-skill <command> [options]'
  }, null, 2));
  process.exit(0);
}

// Force JSON output where supported (better for AI parsing)
if (args[0] === 'bin' && ['create', 'list', 'requests'].includes(args[1]) && !args.includes('--format')) {
  args.push('--format', 'json');
}

if (args[0] === 'request' && !args.includes('--format')) {
  args.push('--format', 'json');
}

// Execute the actual hookcatch CLI
const hookcatch = spawn('hookcatch', args, {
  stdio: 'inherit',
  env: {
    ...process.env,
    // Map HOOKCATCH_API_KEY to HOOKCATCH_TOKEN for the CLI
    HOOKCATCH_TOKEN: process.env.HOOKCATCH_API_KEY || process.env.HOOKCATCH_TOKEN
  }
});

hookcatch.on('error', (err) => {
  console.error(JSON.stringify({
    error: 'Failed to execute HookCatch CLI',
    message: err.message,
    hint: 'Make sure HookCatch CLI is installed: npm install -g hookcatch'
  }));
  process.exit(1);
});

hookcatch.on('exit', (code) => {
  process.exit(code || 0);
});
```

### package.json

```json
{
  "name": "@hookcatch/openclaw-skill",
  "version": "0.2.0",
  "description": "OpenClaw skill for HookCatch webhook testing and tunneling",
  "main": "bin/hookcatch-skill",
  "bin": {
    "hookcatch-skill": "./bin/hookcatch-skill"
  },
  "scripts": {
    "postinstall": "chmod +x bin/hookcatch-skill"
  },
  "keywords": [
    "openclaw",
    "openclaw-skill",
    "webhook",
    "testing",
    "tunnel",
    "hookcatch"
  ],
  "author": "HookCatch",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/hookcatch/hookcatch.git",
    "directory": "skills/hookcatch"
  },
  "homepage": "https://hookcatch.dev",
  "peerDependencies": {
    "hookcatch": ">=0.2.0"
  },
  "engines": {
    "node": ">=16.0.0"
  }
}
```

### test.sh

```shell
#!/bin/bash

# HookCatch Skill Test Script
# Tests the basic functionality of the OpenClaw skill

echo "🧪 Testing HookCatch OpenClaw Skill"
echo "=================================="
echo ""

# Check if hookcatch CLI is installed
echo "1. Checking HookCatch CLI installation..."
if ! command -v hookcatch &> /dev/null; then
    echo "❌ HookCatch CLI not found. Install with: npm install -g hookcatch"
    exit 1
fi
echo "✅ HookCatch CLI found: $(which hookcatch)"
echo ""

# Check if wrapper is installed
echo "2. Checking skill wrapper..."
if command -v hookcatch-skill &> /dev/null; then
    echo "✅ Skill wrapper found: $(which hookcatch-skill)"
else
    echo "⚠️  Skill wrapper not installed (optional)"
    echo "   Install with: npm install -g @hookcatch/openclaw-skill"
fi
echo ""

# Check authentication
echo "3. Checking authentication..."
if [ -z "$HOOKCATCH_API_KEY" ] && [ -z "$HOOKCATCH_TOKEN" ]; then
    echo "❌ No API key found in environment"
    echo "   Set HOOKCATCH_API_KEY or run: hookcatch login"
    exit 1
fi
echo "✅ API key found in environment"
echo ""

# Test bin list command
echo "4. Testing bin list command..."
if hookcatch bin list --format json > /dev/null 2>&1; then
    echo "✅ Bin list command works"
else
    echo "❌ Bin list command failed"
    exit 1
fi
echo ""

# Test token status
echo "5. Testing token status..."
if hookcatch token status > /dev/null 2>&1; then
    echo "✅ Token status command works"
else
    echo "⚠️  Token status command failed (may not have token)"
fi
echo ""

echo "=================================="
echo "✅ All tests passed! Skill is ready."
echo ""
echo "Try these commands:"
echo "  hookcatch bin create --name 'Test'"
echo "  hookcatch bin list"
echo "  hookcatch tunnel 3000"
```

