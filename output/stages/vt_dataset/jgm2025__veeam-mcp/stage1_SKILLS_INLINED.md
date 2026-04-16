---
name: veeam-mcp
description: "Query Veeam Backup & Replication and Veeam ONE via MCP server running in Docker. Provides intelligent backup monitoring, job analysis, capacity planning, and infrastructure health checks."
---

# Veeam Intelligence MCP Skill

Interact with Veeam Backup & Replication (VBR) and Veeam ONE through an MCP (Model Context Protocol) server running in Docker.

## Natural Language Commands

When the user asks things like:
- **"What backup jobs failed last night?"**
- **"Show me backup status for all VMs"**
- **"What's my backup repository capacity?"**
- **"Which VMs haven't been backed up recently?"**
- **"Check Veeam ONE alerts"**
- **"Analyze backup performance trends"**

## What This Does

This skill wraps the Veeam Intelligence MCP server (running in Docker) and provides natural language access to:

**Veeam Backup & Replication (VBR):**
- Backup job status and history
- Repository capacity and health
- VM backup status
- Job configuration details
- Failed job analysis

**Veeam ONE:**
- Infrastructure monitoring
- Performance analysis
- Alert management
- Capacity planning
- Trend analysis

## Prerequisites

- Docker installed and running
- Veeam Backup & Replication and/or Veeam ONE with active licenses (not Community Edition)
- **Veeam Intelligence enabled** on your Veeam servers (required for Advanced Mode)
- Admin credentials for Veeam servers

## Installation

### 1. Obtain Veeam Intelligence MCP Server

The Veeam Intelligence MCP server is currently in **beta**. 

**To obtain access:**
- Contact Veeam directly or your Veeam account representative
- Visit the official Veeam community forums
- Check Veeam's official channels for beta program announcements

Once you have the MCP server package, build the Docker image:

```bash
cd /path/to/veeam-mcp-server
docker build -t veeam-intelligence-mcp-server .
```

### 2. Install This Skill

```bash
clawhub install veeam-mcp
```

## Configuration

### Create Credentials File

Create `~/.veeam-mcp-creds.json`:

```json
{
  "vbr": {
    "url": "https://veeam-server.yourdomain.com:443/",
    "username": ".\\administrator",
    "password": "your_secure_password"
  },
  "vone": {
    "url": "https://veeam-one.yourdomain.com:1239/",
    "username": ".\\administrator",
    "password": "your_secure_password"
  }
}
```

**Important:** Lock down the credentials file:
```bash
chmod 600 ~/.veeam-mcp-creds.json
```

### Username Format

- **Local accounts**: Use `".\\username"` format
- **Domain accounts**: Use `"DOMAIN\\username"` or `"username@domain.com"`
- **Escape backslashes**: Single backslash in JSON: `".\\"` not `".\\\\"`

### Enable Veeam Intelligence

For live data queries (Advanced Mode), enable Veeam Intelligence on your Veeam servers:

**Veeam Backup & Replication:**
1. Open Veeam B&R console
2. Go to **Options** → **Veeam Intelligence Settings**
3. Enable the AI assistant

**Veeam ONE:**
1. Open Veeam ONE console
2. Find **Veeam Intelligence** settings
3. Enable the feature

Without this, queries will only return documentation (Basic Mode).

## Usage

### Natural Language (OpenClaw)

Just ask naturally:
```
"What Veeam backup jobs failed yesterday?"
"Show me backup repository capacity"
"Check Veeam ONE alerts"
"Which VMs haven't been backed up this week?"
```

### Command Line Scripts

```bash
# Query VBR
./scripts/query-veeam.sh vbr "What backup jobs ran in the last 24 hours?"

# Query Veeam ONE
./scripts/query-veeam.sh vone "Show current alerts"

# Test connections
./scripts/test-connection.sh vbr
./scripts/test-connection.sh vone

# List available MCP tools
./scripts/list-tools.sh vbr
```

## How It Works

```
User Question → OpenClaw Skill → Docker MCP Server → Veeam API
                                        ↓
                               Veeam Intelligence
                                        ↓
                                 JSON Response
```

1. **Docker Container**: MCP server runs in isolated container
2. **STDIO Transport**: Communicates via standard input/output
3. **Credential Injection**: Env vars passed securely from credentials file
4. **Natural Language**: Veeam Intelligence processes queries with AI

## Troubleshooting

### Connection Test Fails

```bash
# Check credentials file
cat ~/.veeam-mcp-creds.json | jq .

# Test Docker image
docker run -i --rm veeam-intelligence-mcp-server

# Manual connection test
echo '{"jsonrpc":"2.0","method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"test","version":"1.0.0"}},"id":1}' | \
  docker run -i --rm \
    -e PRODUCT_NAME=vbr \
    -e WEB_URL=https://your-server:443/ \
    -e ADMIN_USERNAME='.\administrator' \
    -e ADMIN_PASSWORD='yourpassword' \
    -e ACCEPT_SELF_SIGNED_CERT=true \
    veeam-intelligence-mcp-server
```

### Basic Mode (Documentation Only)

If responses say "Basic mode is active", enable Veeam Intelligence on your servers.

### Username Format Issues

- Try `.\\username` (local account)
- Try `DOMAIN\\username` (domain account)
- Ensure single backslash in JSON

## Security Notes

- Credentials stored locally in `~/.veeam-mcp-creds.json` (chmod 600)
- Docker container runs with non-root user
- HTTPS connections with self-signed cert acceptance
- No credentials exposed in logs or command history
- MCP server communicates via stdin/stdout only

## References

- Veeam Intelligence MCP Server: Contact Veeam for beta access
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [Veeam Intelligence Documentation](https://helpcenter.veeam.com/)

## License

This skill is provided as-is. Veeam Intelligence MCP server is licensed separately.

---

**Need Help?** Open an issue on GitHub or ask in the OpenClaw Discord.

## [Additional Markdown]

### README.md

# Veeam MCP Skill for OpenClaw

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![OpenClaw](https://img.shields.io/badge/OpenClaw-Skill-blue)](https://openclaw.ai)
[![ClawHub](https://img.shields.io/badge/ClawHub-Install-green)](https://clawhub.com/skills/veeam-mcp)

Query Veeam Backup & Replication and Veeam ONE using natural language through the Veeam Intelligence MCP server and OpenClaw.

## Features

- 🔍 **Natural Language Queries** - Ask about backups in plain English
- 📊 **Real-time Data** - Live backup status, repository capacity, job history
- 🚨 **Alert Monitoring** - Check Veeam ONE alerts and infrastructure health
- 🤖 **AI-Powered** - Leverages Veeam Intelligence for smart analysis
- 🐳 **Docker-based** - Isolated, secure MCP server container
- 🔐 **Secure** - Credentials stored locally, never exposed

## Example Queries

```
"What backup jobs failed last night?"
"Show me backup repository capacity"
"Which VMs haven't been backed up this week?"
"Check Veeam ONE alerts"
"What's my backup success rate?"
"Analyze backup performance trends"
```

## Quick Start

### Prerequisites

- [OpenClaw](https://openclaw.ai) installed
- Docker installed and running
- Veeam Backup & Replication or Veeam ONE with active license
- **Veeam Intelligence enabled** on your Veeam servers

### Installation

```bash
# Install skill from ClawHub
clawhub install veeam-mcp

# Or clone manually
git clone https://github.com/JGM2025/veeam-mcp-skill.git ~/.openclaw/workspace/skills/veeam-mcp
```

### Setup Veeam MCP Server

The Veeam Intelligence MCP server is currently in **beta**.

**To obtain access:**
- Contact Veeam directly or your Veeam account representative
- Visit official Veeam community forums
- Check Veeam's official channels for beta program information

Once you have the MCP server package:

```bash
cd /path/to/veeam-mcp-server
docker build -t veeam-intelligence-mcp-server .
```

### Configure Credentials

```bash
# Copy template
cp ~/.openclaw/workspace/skills/veeam-mcp/credentials-template.json ~/.veeam-mcp-creds.json

# Edit with your details
nano ~/.veeam-mcp-creds.json
```

Example `~/.veeam-mcp-creds.json`:
```json
{
  "vbr": {
    "url": "https://veeam-server.local:443/",
    "username": ".\\administrator",
    "password": "your_password"
  },
  "vone": {
    "url": "https://veeam-one.local:1239/",
    "username": ".\\administrator",
    "password": "your_password"
  }
}
```

**Lock it down:**
```bash
chmod 600 ~/.veeam-mcp-creds.json
```

### Test Connection

```bash
cd ~/.openclaw/workspace/skills/veeam-mcp
./scripts/test-connection.sh vbr
./scripts/test-connection.sh vone
```

## Usage

### From OpenClaw

Just ask naturally in any OpenClaw chat:

```
You: What backup jobs failed yesterday?
Clawd: Analyzing backup jobs... [returns detailed status]

You: Show me repository capacity
Clawd: Your repository has 1.2TB free of 2TB total (40% used)
```

### Command Line

```bash
# Query Veeam B&R
./scripts/query-veeam.sh vbr "What backup jobs ran in the last 24 hours?"

# Query Veeam ONE
./scripts/query-veeam.sh vone "Show current infrastructure alerts"

# List available MCP tools
./scripts/list-tools.sh vbr
```

## Enable Advanced Mode

For **live data queries** (not just documentation), enable Veeam Intelligence:

### Veeam Backup & Replication
1. Open Veeam B&R console
2. Go to **Options** → **Veeam Intelligence Settings**
3. Enable the AI assistant

### Veeam ONE
1. Open Veeam ONE console
2. Find **Veeam Intelligence** settings
3. Enable the feature

Without Veeam Intelligence enabled, queries will only return documentation (Basic Mode).

## Architecture

```
┌─────────────┐
│   OpenClaw  │
│   (Claude)  │
└──────┬──────┘
       │ Natural language
       ▼
┌─────────────┐
│ Veeam MCP   │
│   Skill     │
└──────┬──────┘
       │ JSON-RPC over STDIO
       ▼
┌─────────────┐
│   Docker    │
│ MCP Server  │
└──────┬──────┘
       │ REST API
       ▼
┌─────────────┐      ┌─────────────┐
│  Veeam B&R  │      │  Veeam ONE  │
│   + Intel   │      │   + Intel   │
└─────────────┘      └─────────────┘
```

## Configuration

### Username Formats

- **Local accounts**: `".\\username"`
- **Domain accounts**: `"DOMAIN\\username"` or `"username@domain.com"`
- **Important**: Use single backslash in JSON

### Multiple Servers

Add additional Veeam servers to `~/.veeam-mcp-creds.json`:

```json
{
  "vbr": { ... },
  "vone": { ... },
  "vbr-site2": {
    "url": "https://veeam-dr.local:443/",
    "username": ".\\administrator",
    "password": "password"
  }
}
```

## Troubleshooting

### Connection Fails

**Check Docker permissions:**
```bash
sudo usermod -aG docker $USER
newgrp docker
```

**Verify credentials:**
```bash
cat ~/.veeam-mcp-creds.json | jq .
```

**Test Docker image:**
```bash
docker run -i --rm veeam-intelligence-mcp-server
```

### "Basic Mode" Warning

Enable Veeam Intelligence on your Veeam servers. Without it, only documentation queries work.

### Invalid Username Format

The Veeam API requires specific formats:
- Try `".\\username"` (local)
- Try `"DOMAIN\\username"` (domain)
- Ensure **single backslash** in JSON: `".\\"` not `".\\\\"`

## Security

- ✅ Credentials stored locally only (`~/.veeam-mcp-creds.json`)
- ✅ Docker container runs as non-root user
- ✅ MCP communication via stdin/stdout (no network exposure)
- ✅ HTTPS with self-signed cert support
- ✅ No credentials in logs or command history

## Files

```
veeam-mcp/
├── SKILL.md                    # Full documentation
├── README.md                   # Quick setup guide
├── credentials-template.json   # Credentials template
├── .gitignore                  # Excludes credentials
├── scripts/
│   ├── query-veeam.sh         # Main query interface
│   ├── test-connection.sh     # Connection testing
│   ├── start-mcp.sh           # Interactive MCP session
│   └── list-tools.sh          # List MCP tools
└── .clawhub/
    └── metadata.json          # ClawHub metadata
```

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Test thoroughly
4. Submit a pull request

## Support

- **Veeam MCP Server**: Contact Veeam for beta access
- **OpenClaw**: [Discord](https://discord.com/invite/clawd) | [Docs](https://docs.openclaw.ai)
- **Issues**: [GitHub Issues](https://github.com/JGM2025/veeam-mcp-skill/issues)

## License

MIT License - see [LICENSE](LICENSE) file for details.

Veeam Intelligence MCP server is licensed separately by Veeam Software Group.

## Acknowledgments

- [Veeam Software](https://www.veeam.com/) for Veeam Intelligence MCP server
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [OpenClaw](https://openclaw.ai/) community

---

**Made with 🐾 for the OpenClaw community**

### README_QUICK.md

# Veeam MCP Skill - Quick Setup

OpenClaw skill for querying Veeam Backup & Replication and Veeam ONE via the Veeam Intelligence MCP server.

## Quick Start

### 1. Prerequisites

- Docker installed
- Veeam B&R or Veeam ONE with active license (not Community Edition)
- Veeam Intelligence enabled on your Veeam servers

### 2. Obtain Veeam MCP Server

The Veeam Intelligence MCP server is currently in **beta**.

**To obtain access:**
- Contact Veeam or your Veeam account representative
- Visit official Veeam community forums
- Check Veeam's channels for beta program info

Once obtained, build the Docker image:

```bash
cd /path/to/veeam-mcp-server
docker build -t veeam-intelligence-mcp-server .
```

### 3. Install This Skill

```bash
clawhub install veeam-mcp
```

### 4. Configure Credentials

Copy the template and fill in your details:

```bash
cp credentials-template.json ~/.veeam-mcp-creds.json
nano ~/.veeam-mcp-creds.json
```

Example:
```json
{
  "vbr": {
    "url": "https://veeam-server.local:443/",
    "username": ".\\administrator",
    "password": "your_password"
  },
  "vone": {
    "url": "https://veeam-one.local:1239/",
    "username": ".\\administrator",
    "password": "your_password"
  }
}
```

Lock it down:
```bash
chmod 600 ~/.veeam-mcp-creds.json
```

### 5. Test Connection

```bash
cd ~/.openclaw/workspace/skills/veeam-mcp
./scripts/test-connection.sh vbr
./scripts/test-connection.sh vone
```

### 6. Try a Query

```bash
./scripts/query-veeam.sh vbr "What backup jobs ran in the last 24 hours?"
```

## Usage

### From OpenClaw

Just ask naturally:
- "What Veeam backup jobs failed yesterday?"
- "Show me backup repository capacity"
- "Check Veeam ONE alerts"
- "Which VMs haven't been backed up this week?"

### Command Line

```bash
# Query VBR
./scripts/query-veeam.sh vbr "your question here"

# Query Veeam ONE
./scripts/query-veeam.sh vone "your question here"

# List available tools
./scripts/list-tools.sh vbr
./scripts/list-tools.sh vone
```

## Enable Advanced Mode

For live data queries (not just documentation), enable **Veeam Intelligence** on your Veeam servers:

**Veeam B&R:**
1. Open console → Options → Veeam Intelligence Settings
2. Enable AI assistant

**Veeam ONE:**
1. Open console → Find Veeam Intelligence settings
2. Enable feature

Without this, you'll only get documentation-based answers.

## Troubleshooting

### Connection fails

**Username format issues:**
- Local account: `".\\username"`
- Domain account: `"DOMAIN\\username"` or `"username@domain.com"`
- Use single backslash in JSON

**Docker permission denied:**
```bash
sudo usermod -aG docker $USER
newgrp docker
```

**Invalid credentials:**
- Verify in `~/.veeam-mcp-creds.json`
- Check JSON is valid: `cat ~/.veeam-mcp-creds.json | jq .`

### Basic Mode warning

Enable Veeam Intelligence on your servers for live data access.

## Files

```
veeam-mcp/
├── SKILL.md                       # Full documentation
├── README.md                      # This file
├── credentials-template.json      # Template for credentials
├── scripts/
│   ├── query-veeam.sh            # Main query interface
│   ├── test-connection.sh        # Test connectivity
│   ├── start-mcp.sh              # Interactive MCP session
│   └── list-tools.sh             # Show available MCP tools
└── .clawhub/
    └── metadata.json             # Skill metadata
```

## Support

- Veeam MCP Server: Contact Veeam for beta access
- [OpenClaw Discord](https://discord.com/invite/clawd)
- [OpenClaw Docs](https://docs.openclaw.ai)

## License

This skill is provided as-is. Veeam Intelligence MCP server is licensed separately by Veeam.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jgm2025",
  "slug": "veeam-mcp",
  "displayName": "Veeam MCP",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1770305822161,
    "commit": "https://github.com/clawdbot/skills/commit/759911db910fbcd8fd8f64eb5e8bc5f92113a6aa"
  },
  "history": []
}
```

### credentials-template.json

```json
{
  "vbr": {
    "url": "https://veeam-server.yourdomain.com:443/",
    "username": ".\\administrator",
    "password": "YOUR_PASSWORD_HERE",
    "description": "Veeam Backup & Replication"
  },
  "vone": {
    "url": "https://veeam-one.yourdomain.com:1239/",
    "username": ".\\administrator",
    "password": "YOUR_PASSWORD_HERE",
    "description": "Veeam ONE"
  }
}
```

### scripts/list-tools.sh

```shell
#!/bin/bash
# List available MCP tools from Veeam server
# Usage: ./list-tools.sh <vbr|vone>

set -euo pipefail

PRODUCT="${1:-vbr}"

# Load credentials
CREDS_FILE="$HOME/.veeam-mcp-creds.json"
if [[ ! -f "$CREDS_FILE" ]]; then
    echo "Error: Credentials file not found: $CREDS_FILE"
    exit 1
fi

URL=$(jq -r ".${PRODUCT}.url" "$CREDS_FILE")
USERNAME=$(jq -r ".${PRODUCT}.username" "$CREDS_FILE")
PASSWORD=$(jq -r ".${PRODUCT}.password" "$CREDS_FILE")

if [[ "$URL" == "null" ]]; then
    echo "Error: No configuration for: $PRODUCT"
    exit 1
fi

echo "Fetching available tools from $PRODUCT MCP server..."
echo ""

# Send tools/list request
REQUEST='{"jsonrpc":"2.0","method":"tools/list","params":{},"id":1}'

echo "$REQUEST" | docker run -i --rm \
    -e "PRODUCT_NAME=$PRODUCT" \
    -e "WEB_URL=$URL" \
    -e "ADMIN_USERNAME=$USERNAME" \
    -e "ADMIN_PASSWORD=$PASSWORD" \
    -e "ACCEPT_SELF_SIGNED_CERT=true" \
    veeam-intelligence-mcp-server | jq -r '.result.tools[] | "• \(.name)\n  \(.description)\n"'
```

### scripts/query-veeam.sh

```shell
#!/bin/bash
# Query Veeam via MCP server
# Usage: ./query-veeam.sh <vbr|vone> "your query here"

set -euo pipefail

PRODUCT="${1:-}"
QUERY="${2:-}"

if [[ -z "$PRODUCT" ]] || [[ -z "$QUERY" ]]; then
    echo "Usage: $0 <vbr|vone> \"query\""
    echo ""
    echo "Examples:"
    echo "  $0 vbr \"What backup jobs failed yesterday?\""
    echo "  $0 vone \"Show current alerts\""
    exit 1
fi

# Load credentials
CREDS_FILE="$HOME/.veeam-mcp-creds.json"
if [[ ! -f "$CREDS_FILE" ]]; then
    echo "Error: Credentials file not found: $CREDS_FILE"
    echo "Create it with:"
    echo '{"vbr": {"url": "...", "username": "...", "password": "..."}, "vone": {...}}'
    exit 1
fi

# Extract credentials for the specified product
URL=$(jq -r ".${PRODUCT}.url" "$CREDS_FILE")
USERNAME=$(jq -r ".${PRODUCT}.username" "$CREDS_FILE")
PASSWORD=$(jq -r ".${PRODUCT}.password" "$CREDS_FILE")

if [[ "$URL" == "null" ]] || [[ -z "$URL" ]]; then
    echo "Error: No configuration found for product: $PRODUCT"
    exit 1
fi

# Set product name for MCP
if [[ "$PRODUCT" == "vbr" ]]; then
    PRODUCT_NAME="vbr"
elif [[ "$PRODUCT" == "vone" ]]; then
    PRODUCT_NAME="vone"
else
    echo "Error: Unknown product: $PRODUCT (use vbr or vone)"
    exit 1
fi

# Prepare MCP request (tools/call method with the question)
# Note: The parameter is "question" not "query" per the MCP tool schema
REQUEST=$(jq -n \
    --arg question "$QUERY" \
    '{
        "jsonrpc": "2.0",
        "method": "tools/call",
        "params": {
            "name": "veeam-question-answering",
            "arguments": {
                "question": $question
            }
        },
        "id": 1
    }')

# Run Docker container with credentials as env vars
echo "$REQUEST" | docker run -i --rm \
    -e "PRODUCT_NAME=$PRODUCT_NAME" \
    -e "WEB_URL=$URL" \
    -e "ADMIN_USERNAME=$USERNAME" \
    -e "ADMIN_PASSWORD=$PASSWORD" \
    -e "ACCEPT_SELF_SIGNED_CERT=true" \
    veeam-intelligence-mcp-server | jq -r '.result.content[0].text // .error.message // "No response"'
```

### scripts/start-mcp.sh

```shell
#!/bin/bash
# Start interactive MCP server session
# Usage: ./start-mcp.sh <vbr|vone>

set -euo pipefail

PRODUCT="${1:-vbr}"

# Load credentials
CREDS_FILE="$HOME/.veeam-mcp-creds.json"
if [[ ! -f "$CREDS_FILE" ]]; then
    echo "Error: Credentials file not found: $CREDS_FILE"
    exit 1
fi

URL=$(jq -r ".${PRODUCT}.url" "$CREDS_FILE")
USERNAME=$(jq -r ".${PRODUCT}.username" "$CREDS_FILE")
PASSWORD=$(jq -r ".${PRODUCT}.password" "$CREDS_FILE")

if [[ "$URL" == "null" ]]; then
    echo "Error: No configuration for: $PRODUCT"
    exit 1
fi

echo "Starting MCP server for $PRODUCT at $URL..."
echo "Send JSON-RPC requests via stdin. Ctrl+D to exit."
echo ""

docker run -i --rm \
    -e "PRODUCT_NAME=$PRODUCT" \
    -e "WEB_URL=$URL" \
    -e "ADMIN_USERNAME=$USERNAME" \
    -e "ADMIN_PASSWORD=$PASSWORD" \
    -e "ACCEPT_SELF_SIGNED_CERT=true" \
    veeam-intelligence-mcp-server
```

### scripts/test-connection.sh

```shell
#!/bin/bash
# Test connection to Veeam MCP server
# Usage: ./test-connection.sh <vbr|vone>

set -euo pipefail

PRODUCT="${1:-vbr}"

# Load credentials
CREDS_FILE="$HOME/.veeam-mcp-creds.json"
if [[ ! -f "$CREDS_FILE" ]]; then
    echo "❌ Credentials file not found: $CREDS_FILE"
    exit 1
fi

URL=$(jq -r ".${PRODUCT}.url" "$CREDS_FILE")
USERNAME=$(jq -r ".${PRODUCT}.username" "$CREDS_FILE")
PASSWORD=$(jq -r ".${PRODUCT}.password" "$CREDS_FILE")

if [[ "$URL" == "null" ]]; then
    echo "❌ No configuration for product: $PRODUCT"
    exit 1
fi

echo "Testing connection to $PRODUCT at $URL..."

# Send initialize request
INIT_REQUEST='{"jsonrpc":"2.0","method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"test","version":"1.0.0"}},"id":1}'

RESPONSE=$(echo "$INIT_REQUEST" | docker run -i --rm \
    -e "PRODUCT_NAME=$PRODUCT" \
    -e "WEB_URL=$URL" \
    -e "ADMIN_USERNAME=$USERNAME" \
    -e "ADMIN_PASSWORD=$PASSWORD" \
    -e "ACCEPT_SELF_SIGNED_CERT=true" \
    veeam-intelligence-mcp-server 2>&1)

if echo "$RESPONSE" | jq -e '.result.serverInfo' > /dev/null 2>&1; then
    echo "✅ Connection successful!"
    echo ""
    echo "Server Info:"
    echo "$RESPONSE" | jq '.result.serverInfo'
else
    echo "❌ Connection failed"
    echo ""
    echo "Response:"
    echo "$RESPONSE"
    exit 1
fi
```

