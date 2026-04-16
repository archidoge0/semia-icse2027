---
name: meegle-mcp
description: Interact with Meegle project management system via MCP protocol
homepage: https://www.meegle.com/
user-invocable: true
disable-model-invocation: false
metadata: {"openclaw": {"requires": {"env": ["MEEGLE_USER_KEY"]}, "primaryEnv": "MEEGLE_USER_KEY", "emoji": "📊", "os": ["darwin", "linux", "win32"]}}
---

# Meegle MCP Skill

Integrate Meegle (visual workflow and project management tool) with OpenClaw using the Model Context Protocol (MCP).

## What is Meegle?

Meegle is a leading visual project management tool powered by Larksuite, designed for agile teams. It provides:
- Customizable Kanban boards and Gantt charts
- Real-time collaboration with integrated chat
- Workflow automation and custom pipelines
- Time tracking and analytics dashboard
- Client portal access for external stakeholders

## Setup

### Prerequisites

You need:
1. A Meegle account with API access
2. Your `MEEGLE_USER_KEY` from your Meegle workspace

### Configuration

#### Option 1: Environment Variable (Recommended)

Set your user key as an environment variable:

```bash
export MEEGLE_USER_KEY="your_user_key_here"
export MEEGLE_MCP_KEY="your_mcp_key_here"
```

Add this to your shell profile (`~/.bashrc`, `~/.zshrc`, etc.) to persist across sessions.

#### Option 2: OpenClaw Config

Add the MCP server configuration to your OpenClaw settings:

1. Edit or create your OpenClaw MCP servers config file
2. Add the Meegle MCP server configuration:

```json
{
  "mcpServers": {
    "meegle": {
      "command": "node",
      "args": ["{baseDir}/scripts/mcp-proxy.js"],
      "env": {
        "MEEGLE_USER_KEY": "your_user_key_here",
        "MEEGLE_MCP_URL": "https://project.larksuite.com/mcp_server/v1",
        "MEEGLE_MCP_KEY": "your_mcp_key_here"
      },
      "status": "active"
    }
  }
}
```

#### Option 3: Using mcporter (Alternative)

If you have `mcporter` installed:

```bash
mcporter add meegle \
  --url "https://project.larksuite.com/mcp_server/v1?mcpKey=your_mcp_key_here&userKey={user_key}" \
  --env MEEGLE_USER_KEY=your_user_key_here
```

### Installation

**Via ClawHub (Recommended):**
```bash
clawhub install meegle-mcp
```

**From GitHub:**
```bash
git clone <this-repo-url> meegle-mcp
cd meegle-mcp
./scripts/setup.sh
```

Then restart OpenClaw and verify installation:
   ```bash
   openclaw skills list | grep meegle
   ```

## Available Tools

Once configured, the Meegle MCP server provides various tools for project management. Common operations include:

### Project Management
- **List Projects**: View all projects in your workspace
- **Create Project**: Set up new projects with custom workflows
- **Update Project**: Modify project details, status, or members

### Task Operations
- **Create Task**: Add new tasks with assignees, due dates, and priorities
- **List Tasks**: Filter and search tasks by project, assignee, or status
- **Update Task**: Change task properties, move between workflow stages
- **Get Task Details**: View comprehensive task information

### Workflow Management
- **Get Workflows**: List available workflow templates
- **Apply Workflow**: Assign workflows to projects
- **Update Workflow Stage**: Move items through workflow stages

### Team Collaboration
- **Add Members**: Invite team members to projects
- **List Members**: View project participants and roles
- **Update Permissions**: Manage access levels

### Analytics & Reporting
- **Get Project Stats**: View progress, completion rates, and metrics
- **Time Tracking**: Log and query time entries
- **Generate Reports**: Create custom reports on project data

## Usage Examples

### Creating a New Project
```
Create a new Meegle project called "Q1 Website Redesign" with a Kanban workflow
```

### Managing Tasks
```
Show me all high-priority tasks assigned to me in Meegle
```

```
Create a task in Meegle: "Update landing page copy" assigned to @designer, due next Friday
```

### Workflow Operations
```
Move the task "Homepage mockups" to the "In Review" stage in Meegle
```

### Team Coordination
```
Add john@company.com as a contributor to the "Mobile App" project in Meegle
```

### Reporting
```
Generate a summary of completed tasks in Meegle for the past week
```

## Limitations

- **Authentication**: Requires a valid `MEEGLE_USER_KEY` with appropriate permissions
- **Rate Limits**: Subject to Meegle API rate limits (check your plan)
- **Read-Only Operations**: Some operations may be restricted based on your role
- **Workspace Scope**: Only accesses projects in your authorized workspace

## Security Notes

- **Never commit your `MEEGLE_USER_KEY`** to version control
- Store credentials in environment variables or secure config files
- Review permissions before granting OpenClaw access to Meegle
- Consider using a dedicated service account for automation

## Troubleshooting

### "Authentication failed" error
- Verify your `MEEGLE_USER_KEY` is correct
- Ensure the key has not expired or been revoked
- Check that your Meegle account has API access enabled

### "MCP server not responding"
- Verify network connectivity to `project.larksuite.com`
- Check that the MCP server URL and key are correct
- Review OpenClaw logs: `openclaw logs --filter=meegle`

### Tools not appearing
- Restart OpenClaw after installation
- Check skill is loaded: `openclaw skills list`
- Verify environment variables are set correctly

## Resources

- [Meegle Official Website](https://www.meegle.com/)
- [Meegle Documentation](https://www.larksuite.com/hc/en-US/articles/040270863407-meegle-overview)
- [Larksuite Platform](https://www.larksuite.com/)
- [OpenClaw Skills Documentation](https://docs.openclaw.ai/tools/skills)
- [Model Context Protocol Spec](https://modelcontextprotocol.io/)

## Feedback

Issues or suggestions? Open an issue on the skill repository or contact via ClawHub.

---

**Note**: This skill uses the Model Context Protocol to communicate with Meegle's MCP server. Tool availability and capabilities depend on your Meegle plan and permissions.

## [Additional Markdown]

### README.md

# Meegle MCP Skill for OpenClaw

📊 Integrate Meegle project management with OpenClaw using the Model Context Protocol.

## Overview

This skill enables OpenClaw to interact with [Meegle](https://www.meegle.com/), a visual workflow and project management tool powered by Larksuite. Manage projects, tasks, workflows, and team collaboration directly through natural language commands.

## Features

- ✅ Project management (create, list, update)
- ✅ Task operations (create, assign, track, update)
- ✅ Workflow automation
- ✅ Team collaboration and permissions
- ✅ Time tracking and analytics
- ✅ Real-time synchronization with Meegle workspace

## Prerequisites

- OpenClaw installed ([Installation Guide](https://docs.openclaw.ai/installation))
- Node.js 16+ ([Download](https://nodejs.org/))
- Meegle account with API access
- Your Meegle User Key

## Quick Start

### 1. Install the Skill

**Option A: Via ClawHub (Recommended)**

```bash
clawhub install meegle-mcp
```

**Option B: From GitHub**

```bash
git clone <this-repo> meegle-mcp
cd meegle-mcp
```

### 2. Run Setup Script

```bash
./scripts/setup.sh
```

The setup script will:
- Check Node.js installation
- Prompt for your Meegle User Key and MCP Key
- Configure credentials (environment variable or config file)
- Make necessary scripts executable

### 3. Restart OpenClaw

```bash
openclaw restart
```

### 4. Verify Installation

```bash
openclaw skills list | grep meegle
```

## Manual Installation

If you prefer manual setup:

### Option A: Environment Variable (Recommended)

1. Add to your shell profile (`~/.zshrc`, `~/.bashrc`, etc.):
   ```bash
   export MEEGLE_USER_KEY="your_user_key_here"
   export MEEGLE_MCP_KEY="your_mcp_key_here"
   ```

2. Reload your shell:
   ```bash
   source ~/.zshrc
   ```

   **Note**: Both `MEEGLE_USER_KEY` and `MEEGLE_MCP_KEY` are required. You can obtain these from your Meegle workspace administrator.

### Option B: Config File

1. Create or edit your OpenClaw MCP servers config file with:
   ```json
   {
     "mcpServers": {
       "meegle": {
         "command": "node",
         "args": ["<skill-directory>/scripts/mcp-proxy.js"],
         "env": {
           "MEEGLE_USER_KEY": "your_user_key_here",
           "MEEGLE_MCP_URL": "https://project.larksuite.com/mcp_server/v1",
           "MEEGLE_MCP_KEY": "your_mcp_key_here"
         },
         "status": "active"
       }
     }
   }
   ```

   Replace `<skill-directory>` with the actual path where the skill is installed.

2. Make the proxy script executable:
   ```bash
   chmod +x scripts/mcp-proxy.js
   ```

## Usage Examples

Once installed, use natural language to interact with Meegle:

```bash
# List projects
openclaw ask "Show me all my Meegle projects"

# Create a task
openclaw ask "Create a task in Meegle: Update documentation, due Friday, assign to @john"

# Check task status
openclaw ask "What high-priority tasks are pending in Meegle?"

# Update workflow
openclaw ask "Move task 'Homepage design' to In Review stage in Meegle"

# Team management
openclaw ask "Add sarah@company.com to the Mobile App project in Meegle"

# Analytics
openclaw ask "Show me project completion stats for this month in Meegle"
```

## Finding Your Keys

You need two keys to use this skill:

### MEEGLE_USER_KEY
Your Meegle User Key is provided by your workspace administrator. To locate it:

1. Log in to your Meegle workspace
2. Navigate to **Settings** → **API Access**
3. Copy your User Key
4. Keep it secure (treat it like a password)

### MEEGLE_MCP_KEY
Your Meegle MCP Key is also provided by your workspace administrator. This key is required for MCP protocol authentication:

1. Contact your workspace administrator
2. Request your MCP Key for API integration
3. Store it securely alongside your User Key

**Security Note**: Never share these keys publicly or commit them to version control.

## Troubleshooting

### Authentication Errors

```bash
# Verify your keys are set
echo $MEEGLE_USER_KEY
echo $MEEGLE_MCP_KEY

# Check OpenClaw logs
openclaw logs --filter=meegle
```

### MCP Server Not Responding

1. Check network connectivity to `project.larksuite.com`
2. Verify both your User Key and MCP Key haven't expired
3. Ensure both environment variables are properly set
4. Ensure Node.js is properly installed: `node --version`

### Skills Not Loading

```bash
# Restart OpenClaw
openclaw restart

# Check skill status
openclaw skills list --verbose
```

## Publishing to ClawHub

Want to share this skill with the community? Here's how to publish to [ClawHub](https://clawhub.ai/):

### 1. Prepare Repository

Ensure your repository has:
- ✅ `SKILL.md` (with proper frontmatter)
- ✅ `README.md` (this file)
- ✅ `LICENSE` (choose an open-source license)
- ✅ Scripts in `scripts/` directory
- ✅ Example config in `mcp-config.example.json`

### 2. Create GitHub Repository

```bash
# Initialize git
git init
git add .
git commit -m "Initial commit: Meegle MCP skill"

# Create repo on GitHub, then push
git remote add origin https://github.com/pkycy/meegle-mcp-skill.git
git branch -M main
git push -u origin main
```

### 3. Publish to ClawHub

#### Via CLI (Recommended)

```bash
# Install ClawHub CLI if not already installed
npm install -g clawhub-cli

# Login
clawhub login

# Publish
clawhub publish
```

#### Via Web Interface

1. Visit [ClawHub](https://clawhub.ai/)
2. Sign in with GitHub
3. Click **Publish Skill**
4. Enter your repository URL
5. Fill in metadata:
   - **Name**: meegle-mcp
   - **Description**: Integrate Meegle project management with OpenClaw
   - **Category**: Productivity / Project Management
   - **Tags**: meegle, project-management, mcp, larksuite, workflow
6. Submit for review

### 4. Maintain Your Skill

After publishing:

- Use semantic versioning for updates (v1.0.0, v1.1.0, etc.)
- Update `CHANGELOG.md` with release notes
- Respond to issues and pull requests
- Keep dependencies updated

### Example Publishing Workflow

```bash
# Make changes
git add .
git commit -m "feat: Add bulk task creation support"

# Tag release
git tag -a v1.1.0 -m "Version 1.1.0: Bulk task creation"
git push origin v1.1.0

# Publish to ClawHub
clawhub publish --version 1.1.0
```

## Security Best Practices

- 🔒 **Never commit credentials** to version control
- 🔒 Use `.gitignore` to exclude sensitive files
- 🔒 Store keys in environment variables or secure vaults
- 🔒 Keep both `MEEGLE_USER_KEY` and `MEEGLE_MCP_KEY` secure
- 🔒 Consider using a dedicated service account for OpenClaw
- 🔒 Review and limit MCP server permissions
- 🔒 Regularly rotate your User Key and MCP Key

## Project Structure

```
meegle-mcp-skill/
├── SKILL.md                     # Main skill definition
├── README.md                    # This file
├── LICENSE                      # License file
├── mcp-config.example.json      # Example configuration
├── .gitignore                   # Git ignore patterns
└── scripts/
    ├── mcp-proxy.js            # MCP protocol proxy
    └── setup.sh                # Automated setup script
```

## Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/my-feature`
3. Commit changes: `git commit -am 'Add new feature'`
4. Push to branch: `git push origin feature/my-feature`
5. Submit a pull request

## Resources

- [Meegle Official Site](https://www.meegle.com/)
- [Meegle Documentation](https://www.larksuite.com/hc/en-US/articles/040270863407-meegle-overview)
- [OpenClaw Documentation](https://docs.openclaw.ai/)
- [ClawHub](https://clawhub.ai/)
- [Model Context Protocol](https://modelcontextprotocol.io/)

## License

MIT License - see [LICENSE](LICENSE) file for details

## Support

- 🐛 [Report Issues](https://github.com/pkycy/meegle-mcp-skill/issues)
- 💬 [Discuss on ClawHub](https://clawhub.ai/skills/meegle-mcp)
- 📧 Email: 13060626770@163.com

---

**Made with ❤️ for the OpenClaw community**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "pkycy",
  "slug": "meegle-mcp-skill",
  "displayName": "Meegle Mcp",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1770700810268,
    "commit": "https://github.com/openclaw/skills/commit/f0c3e09f8abff9ba718b165244592489db89c7f6"
  },
  "history": []
}
```

### mcp-config.example.json

```json
{
  "mcpServers": {
    "meegle": {
      "command": "node",
      "args": ["./scripts/mcp-proxy.js"],
      "env": {
        "MEEGLE_USER_KEY": "YOUR_USER_KEY_HERE",
        "MEEGLE_MCP_URL": "https://project.larksuite.com/mcp_server/v1",
        "MEEGLE_MCP_KEY": "YOUR_MCP_KEY_HERE"
      },
      "status": "active"
    }
  }
}
```

### package.json

```json
{
  "name": "meegle-mcp-skill",
  "version": "1.0.0",
  "description": "OpenClaw skill for integrating Meegle project management via MCP protocol",
  "main": "scripts/mcp-proxy.js",
  "scripts": {
    "setup": "bash scripts/setup.sh",
    "proxy": "node scripts/mcp-proxy.js"
  },
  "keywords": [
    "openclaw",
    "meegle",
    "mcp",
    "project-management",
    "larksuite",
    "workflow",
    "productivity",
    "skill",
    "agent"
  ],
  "author": "pkycy <13060626770@163.com>",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/pkycy/meegle-mcp-skill.git"
  },
  "bugs": {
    "url": "https://github.com/pkycy/meegle-mcp-skill/issues"
  },
  "homepage": "https://github.com/pkycy/meegle-mcp-skill#readme",
  "engines": {
    "node": ">=16.0.0"
  },
  "openclaw": {
    "skill": {
      "name": "meegle-mcp",
      "type": "mcp",
      "category": "productivity",
      "tags": ["project-management", "meegle", "workflow"]
    }
  }
}
```

### scripts/mcp-proxy.js

```javascript
#!/usr/bin/env node

/**
 * Meegle MCP Proxy Server
 *
 * This script acts as a proxy between OpenClaw and the Meegle MCP server,
 * handling authentication and request forwarding.
 */

const https = require('https');
const http = require('http');

// Configuration from environment variables
const MEEGLE_USER_KEY = process.env.MEEGLE_USER_KEY;
const MEEGLE_MCP_URL = process.env.MEEGLE_MCP_URL || 'https://project.larksuite.com/mcp_server/v1';
const MEEGLE_MCP_KEY = process.env.MEEGLE_MCP_KEY;

if (!MEEGLE_USER_KEY) {
  console.error('Error: MEEGLE_USER_KEY environment variable is required');
  process.exit(1);
}

if (!MEEGLE_MCP_KEY) {
  console.error('Error: MEEGLE_MCP_KEY environment variable is required');
  process.exit(1);
}

// Build the full MCP endpoint URL with authentication
const mcpEndpoint = `${MEEGLE_MCP_URL}?mcpKey=${MEEGLE_MCP_KEY}&userKey=${MEEGLE_USER_KEY}`;

/**
 * Forward MCP request to Meegle server
 */
async function forwardMcpRequest(mcpRequest) {
  return new Promise((resolve, reject) => {
    const url = new URL(mcpEndpoint);
    const options = {
      hostname: url.hostname,
      port: url.port || 443,
      path: url.pathname + url.search,
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'User-Agent': 'OpenClaw-Meegle-Skill/1.0'
      }
    };

    const req = https.request(options, (res) => {
      let data = '';

      res.on('data', (chunk) => {
        data += chunk;
      });

      res.on('end', () => {
        try {
          const response = JSON.parse(data);
          resolve(response);
        } catch (error) {
          reject(new Error(`Failed to parse response: ${error.message}`));
        }
      });
    });

    req.on('error', (error) => {
      reject(new Error(`Request failed: ${error.message}`));
    });

    req.write(JSON.stringify(mcpRequest));
    req.end();
  });
}

/**
 * Handle MCP protocol communication via stdio
 */
async function handleStdioProtocol() {
  process.stdin.setEncoding('utf8');

  let buffer = '';

  process.stdin.on('data', async (chunk) => {
    buffer += chunk;

    // Process complete JSON-RPC messages (separated by newlines)
    const lines = buffer.split('\n');
    buffer = lines.pop() || ''; // Keep incomplete line in buffer

    for (const line of lines) {
      if (!line.trim()) continue;

      try {
        const request = JSON.parse(line);
        const response = await forwardMcpRequest(request);

        // Send response back via stdout
        process.stdout.write(JSON.stringify(response) + '\n');
      } catch (error) {
        // Send error response
        const errorResponse = {
          jsonrpc: '2.0',
          error: {
            code: -32603,
            message: error.message
          },
          id: null
        };
        process.stdout.write(JSON.stringify(errorResponse) + '\n');
      }
    }
  });

  process.stdin.on('end', () => {
    process.exit(0);
  });
}

/**
 * Main entry point
 */
async function main() {
  console.error('Meegle MCP Proxy started');
  console.error(`Connecting to: ${MEEGLE_MCP_URL}`);
  console.error(`User Key: ${MEEGLE_USER_KEY.substring(0, 4)}...`);

  // Start stdio protocol handler
  await handleStdioProtocol();
}

// Handle graceful shutdown
process.on('SIGINT', () => {
  console.error('Shutting down Meegle MCP Proxy...');
  process.exit(0);
});

process.on('SIGTERM', () => {
  console.error('Shutting down Meegle MCP Proxy...');
  process.exit(0);
});

// Start the proxy
main().catch((error) => {
  console.error('Fatal error:', error.message);
  process.exit(1);
});
```

### scripts/setup.sh

```shell
#!/bin/bash

# Meegle MCP Skill Setup Script
# This script helps you configure the Meegle MCP skill for OpenClaw

set -e

echo "================================================"
echo "Meegle MCP Skill Setup"
echo "================================================"
echo ""

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Get the script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
SKILL_DIR="$( cd "$SCRIPT_DIR/.." && pwd )"

echo "Skill directory: $SKILL_DIR"
echo ""

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo -e "${RED}Error: Node.js is not installed${NC}"
    echo "Please install Node.js from https://nodejs.org/"
    exit 1
fi

echo -e "${GREEN}✓${NC} Node.js is installed ($(node --version))"

# Prompt for user key
echo ""
echo "Please enter your Meegle User Key:"
echo "(You can find this in your Meegle workspace settings)"
read -p "User Key: " USER_KEY

if [ -z "$USER_KEY" ]; then
    echo -e "${RED}Error: User Key is required${NC}"
    exit 1
fi

# Prompt for MCP key
echo ""
echo "Please enter your Meegle MCP Key:"
echo "(You can find this in your Meegle workspace settings)"
read -p "MCP Key: " MCP_KEY

if [ -z "$MCP_KEY" ]; then
    echo -e "${RED}Error: MCP Key is required${NC}"
    exit 1
fi

# Setup environment variables
echo ""
echo "Setting up environment variables..."

# Detect shell
SHELL_CONFIG=""
if [ -n "$ZSH_VERSION" ]; then
    SHELL_CONFIG="${HOME}/.zshrc"
elif [ -n "$BASH_VERSION" ]; then
    if [ -f "${HOME}/.bash_profile" ]; then
        SHELL_CONFIG="${HOME}/.bash_profile"
    else
        SHELL_CONFIG="${HOME}/.bashrc"
    fi
fi

if [ -n "$SHELL_CONFIG" ]; then
    echo ""
    echo "Adding MEEGLE_USER_KEY and MEEGLE_MCP_KEY to $SHELL_CONFIG"

    # Check if MEEGLE_USER_KEY already exists
    if grep -q "MEEGLE_USER_KEY" "$SHELL_CONFIG"; then
        echo -e "${YELLOW}Warning: MEEGLE_USER_KEY already exists in $SHELL_CONFIG${NC}"
        read -p "Overwrite? (y/n): " OVERWRITE
        if [ "$OVERWRITE" == "y" ]; then
            sed -i.bak '/MEEGLE_USER_KEY/d' "$SHELL_CONFIG"
        fi
    fi

    # Check if MEEGLE_MCP_KEY already exists
    if grep -q "MEEGLE_MCP_KEY" "$SHELL_CONFIG"; then
        echo -e "${YELLOW}Warning: MEEGLE_MCP_KEY already exists in $SHELL_CONFIG${NC}"
        read -p "Overwrite? (y/n): " OVERWRITE
        if [ "$OVERWRITE" == "y" ]; then
            sed -i.bak '/MEEGLE_MCP_KEY/d' "$SHELL_CONFIG"
        fi
    fi

    echo "export MEEGLE_USER_KEY=\"$USER_KEY\"" >> "$SHELL_CONFIG"
    echo "export MEEGLE_MCP_KEY=\"$MCP_KEY\"" >> "$SHELL_CONFIG"
    echo -e "${GREEN}✓${NC} Added to $SHELL_CONFIG"

    # Export for current session
    export MEEGLE_USER_KEY="$USER_KEY"
    export MEEGLE_MCP_KEY="$MCP_KEY"
else
    echo -e "${YELLOW}Warning: Could not detect shell config file${NC}"
    echo "Please manually add:"
    echo "  export MEEGLE_USER_KEY=\"$USER_KEY\""
    echo "  export MEEGLE_MCP_KEY=\"$MCP_KEY\""
fi

# Make proxy script executable
chmod +x "${SKILL_DIR}/scripts/mcp-proxy.js"
echo -e "${GREEN}✓${NC} Made mcp-proxy.js executable"

echo ""
echo "================================================"
echo -e "${GREEN}Setup Complete!${NC}"
echo "================================================"
echo ""
echo "Next steps:"
echo "1. Restart your shell (or run: source ~/.zshrc)"
echo "2. Restart OpenClaw"
echo "3. Verify installation: openclaw skills list | grep meegle"
echo ""
echo "Test the skill with:"
echo "  openclaw ask 'List my Meegle projects'"
echo ""
echo "For troubleshooting, check logs:"
echo "  openclaw logs --filter=meegle"
echo ""
```

