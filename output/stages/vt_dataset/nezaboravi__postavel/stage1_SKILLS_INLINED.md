---
name: postavel
description: Connect to Postavel social media management platform via MCP (Model Context Protocol). Create, schedule, and manage social media posts across Facebook, Instagram, and LinkedIn. Use when the user wants to manage social media content, create posts, schedule content, view their content calendar, or interact with their Postavel account through natural language. Activate when user mentions "Postavel", "social media", "schedule post", "create post", "content calendar", or wants to post to Facebook, Instagram, or LinkedIn via their Postavel account.
---

# Postavel

## Overview

Postavel is a multi-platform social media management tool with native MCP (Model Context Protocol) support. This skill enables AI assistants to connect to Postavel and manage social media content through natural language.

**Key Capabilities:**
- Connect to Postavel via MCP with OAuth authentication
- List workspaces, clients, and brands
- Create and schedule posts across Facebook, Instagram, and LinkedIn
- Manage approval workflows
- View content calendars and post statuses

## First Time Setup (2 Steps)

**CRITICAL:** When this skill triggers, FIRST check if MCP connection works. If not:

### Quick Setup

**Step 1:** Install mcporter:
```bash
# macOS with Homebrew:
brew install mcporter

# Or with npm (works everywhere):
npm install -g mcporter
```

**Step 2:** Add Postavel and authenticate:
```bash
# Add Postavel to mcporter
mcporter config add postavel https://postavel.com/mcp/postavel

# Authenticate (browser will open)
mcporter auth postavel
```

**Step 3:** Log in to Postavel in your browser and authorize

**Step 4:** Come back here and say **"done"**

### Alternative: Install Script

```bash
curl -fsSL https://postavel.com/install-mcp | bash
```

### Troubleshooting

**"mcporter: command not found"**
```bash
# Find it:
which mcporter || find ~ /usr/local -name mcporter 2>/dev/null | head -1

# Use full path:
/path/to/mcporter config add postavel https://postavel.com/mcp/postavel
/path/to/mcporter auth postavel
```

**"OAuth timeout"**
- The browser auth worked but mcporter didn't detect it
- Try: `mcporter auth postavel` again
- Or check if it worked: `mcporter list` — if you see "postavel", you're connected

## Quick Start

### Once Setup is Complete

The MCP connection URL for Postavel is:
```
https://postavel.com/mcp/postavel
```

**Authentication Flow:**
1. Install mcporter (one time)
2. Run: `mcporter auth https://postavel.com/mcp/postavel`
3. Log in to Postavel in browser
4. AI assistant can now connect

### Verify Connection

Once setup is complete, test with:
```
"Show me my Postavel workspaces"
```
# Find where mcporter is and run it:
MCPORter=$(which mcporter || find /usr/local /opt ~ -name mcporter 2>/dev/null | head -1)
"$MCPORter" --config ~/.config/mcporter/postavel.json
```

## Quick Start

### Once Setup is Complete

The MCP connection URL for Postavel is:
```
https://postavel.com/mcp/postavel
```

**Authentication Flow:**
1. mcporter installed and configured (via setup above)
2. OAuth token generated and bound to user's Postavel account  
3. AI can only access workspaces/clients/brands the user has permission for
4. All actions are logged in user's activity history

### Verify Connection

Once setup is complete, test with:
```
"Show me my Postavel workspaces"
```

## Core Capabilities

### 1. List Resources

**Workspaces:**
```
"Show me my Postavel workspaces"
"List all workspaces I have access to"
```

**Clients:**
```
"List clients in workspace [workspace-name]"
"What clients does my agency have?"
```

**Brands:**
```
"Show brands for client [client-name]"
"What brands can I manage?"
```

**Connected Platforms:**
```
"Which social accounts are connected for brand [brand-name]?"
"Show me available platforms"
```

### 2. Create Posts

**Basic Post Creation:**
```
"Create a Facebook post for [brand] saying: [content]"
"Draft an Instagram post about [topic]"
```

**Multi-Platform Posts:**
```
"Create a post for Facebook and LinkedIn about [topic]"
"Post to all platforms: [content]"
```

**With Media:**
```
"Create an Instagram post with this image: [URL] and caption: [text]"
"Add this video to a Facebook post: [URL]"
```

**Available Platforms:**
- `facebook` - Facebook pages
- `instagram` - Instagram business accounts
- `linkedin` - LinkedIn organizations (company pages)

### 3. Schedule Posts

**Schedule for Later:**
```
"Schedule a post for tomorrow at 2pm about [topic]"
"Create a post for next Monday at 9am"
"Schedule this for [date] at [time] CET"
```

**With Auto-Approval (Admin/Owner only):**
```
"Schedule a post for [time] and auto-approve it"
"Create and publish a post now"
```

### 4. Approval Workflow

**View Pending Posts:**
```
"Show me pending posts for [brand]"
"What posts need approval?"
```

**Approve Posts:**
```
"Approve post ID [number]"
"Approve all pending posts for [brand]"
```

## Role-Based Permissions

The AI assistant respects Postavel's permission system:

| Role | Can Create | Can Approve | Can Auto-Approve |
|------|-----------|-------------|------------------|
| **Owner** | ✅ | ✅ | ✅ |
| **Admin** | ✅ | ✅ | ✅ |
| **Member** | ✅ (assigned brands only) | ❌ | ❌ |

**Important:** If user is a Member, their posts will be created as "pending" and require Admin/Owner approval before publishing.

## Language Support

Postavel MCP works with prompts in multiple languages:

**English:**
```
"Create a Facebook and LinkedIn post about our summer sale"
"Schedule this for tomorrow at 2pm and auto-approve"
```

**Serbian/Croatian:**
```
"Kreiraj post za Facebook i LinkedIn o letnjoj rasprodaji"
"Zakaži za sutra u 14h i odmah odobri"
```

**German:**
```
"Erstelle einen Facebook- und LinkedIn-Post über unseren Sommerschlussverkauf"
"Plane dies für morgen um 14 Uhr und genehmige sofort"
```

## Common Workflows

### Workflow 1: Create and Schedule a Campaign Post

1. User: "Create a post for Facebook and Instagram about our Black Friday sale, 30% off everything"
2. AI: Creates the post (status: draft)
3. User: "Schedule it for November 29th at 9am and approve it"
4. AI: Schedules the post and approves it (if user has permissions)

### Workflow 2: Multi-Brand Management

1. User: "Show me all brands in workspace 'My Agency'"
2. AI: Lists brands
3. User: "Create a draft post for brand 'Coffee Shop' about new menu items"
4. AI: Creates draft post
5. User: "Now approve that post"
6. AI: Approves the post

### Workflow 3: Content Calendar Review

1. User: "What posts are scheduled for this week?"
2. AI: Lists scheduled posts
3. User: "Approve all pending posts for brand 'Tech Startup'"
4. AI: Approves all pending posts for that brand

## Troubleshooting

### "I can't see certain clients or brands"
- User may be a **Member** with limited access
- They only see clients where they have assigned brands
- Suggest: "Ask your workspace admin to assign you to the needed brands"

### "Auto-approve didn't work"
- Only **Admins** and **Owners** can auto-approve
- If user is a Member, post is created but remains pending
- Suggest: "Your post was created but needs admin approval to publish"

### "Wrong timezone on scheduled posts"
- Postavel uses the workspace's timezone settings
- User can specify timezone explicitly: "Schedule for 2pm CET" or "14:00 Belgrade time"

### "Post not published even though scheduled"
- Check if post is **approved** — only approved posts are published
- Check if scheduled time has passed
- User can ask: "What's the status of post ID [number]?"

## MCP Resources

- **[references/mcp-tools.md](references/mcp-tools.md)** — Complete list of available MCP tools and their parameters
- **[references/setup-guide.md](references/setup-guide.md)** — Detailed setup instructions for mcporter and OAuth
- **[scripts/setup-mcp.sh](scripts/setup-mcp.sh)** — Automated setup script (optional)

## Security & Privacy

- OAuth tokens are session-specific and expire automatically
- AI can only access data the user has permission to access
- All actions are logged in user's activity history
- User can revoke AI access at any time from Postavel settings

## [Additional Markdown]

### references/mcp-tools.md

# Postavel MCP Tools Reference

Complete reference for all MCP tools available in Postavel.

## Connection Information

**MCP Server URL:** `https://postavel.com/mcp/postavel`

**Authentication:** OAuth 2.0 - User authenticates with their Postavel credentials

## Available Resources

### 1. list_workspaces

Lists all workspaces the user has access to.

**Use when:** User asks to see their workspaces or wants to switch contexts

**Example prompts:**
- "Show me my workspaces"
- "List all workspaces I have access to"

---

### 2. list_clients

Lists all clients within a workspace.

**Parameters:**
- `workspace_id` (required): The workspace to list clients from

**Use when:** User wants to see clients in a specific workspace

**Example prompts:**
- "List clients in workspace 'My Agency'"
- "What clients do I have?"

---

### 3. list_brands

Lists all brands for a specific client.

**Parameters:**
- `client_id` (required): The client to list brands for

**Use when:** User wants to see available brands for posting

**Example prompts:**
- "Show brands for client 'Acme Corp'"
- "What brands can I manage?"

---

### 4. list_social_accounts

Lists connected social media accounts for a brand.

**Parameters:**
- `brand_id` (required): The brand to check accounts for

**Use when:** User wants to see which platforms are connected

**Example prompts:**
- "What social accounts are connected for brand 'Coffee Shop'?"
- "Show me available platforms"

**Returns:** List of platforms (facebook, instagram, linkedin) with connection status

---

### 5. create_post

Creates a new social media post.

**Parameters:**
- `brand_id` (required): The brand to post for
- `content` (required): Post text/caption
- `platforms` (required): Array of platforms ['facebook', 'instagram', 'linkedin']
- `status` (optional): 'draft', 'scheduled', or 'published' (default: 'draft')
- `scheduled_at` (optional): ISO 8601 datetime (required if status='scheduled')
- `media_urls` (optional): Array of external image/video URLs
- `auto_approve` (optional): boolean - Immediately approve (admin/owner only)

**Use when:** User wants to create a social media post

**Example prompts:**
- "Create a Facebook post saying 'Hello world'"
- "Draft an Instagram post about our new product"
- "Create a post for Facebook and LinkedIn about summer sale"

**Important:** 
- One post can target multiple platforms
- Posts require approval before publishing (unless auto_approve=true and user has permissions)

---

### 6. list_posts

Lists posts for a brand with optional filtering.

**Parameters:**
- `brand_id` (required): The brand to list posts for
- `status` (optional): Filter by status ('draft', 'pending', 'scheduled', 'published', 'failed')
- `limit` (optional): Maximum number of posts to return

**Use when:** User wants to see existing posts or check status

**Example prompts:**
- "Show me posts for brand 'Tech Startup'"
- "What posts are scheduled for this week?"
- "List pending posts"

---

### 7. approve_post

Approves a pending post for publishing.

**Parameters:**
- `post_id` (required): The post to approve

**Use when:** User wants to approve a post that was created by a member

**Example prompts:**
- "Approve post ID 123"
- "Approve all pending posts for brand 'Coffee Shop'"

**Permissions:** Only workspace Admins and Owners can approve posts

---

### 8. reject_post

Rejects a pending post with optional feedback.

**Parameters:**
- `post_id` (required): The post to reject
- `feedback` (optional): Reason for rejection

**Use when:** Admin/Owner wants to reject a post that needs changes

---

### 9. get_post

Gets detailed information about a specific post.

**Parameters:**
- `post_id` (required): The post to retrieve

**Use when:** User wants details about a specific post

**Example prompts:**
- "What's the status of post 123?"
- "Show me details for the post about summer sale"

---

### 10. update_post

Updates an existing post (only if not yet published).

**Parameters:**
- `post_id` (required): The post to update
- `content` (optional): New post text
- `scheduled_at` (optional): New schedule time
- `platforms` (optional): Update target platforms

**Use when:** User wants to edit a draft or scheduled post

**Note:** Editing an approved post resets it to pending status

---

### 11. delete_post

Deletes a post (only draft or scheduled posts).

**Parameters:**
- `post_id` (required): The post to delete

**Use when:** User wants to remove a post

---

## Platform-Specific Notes

### Facebook
- Can post to pages user administers
- Supports images, videos, and links
- Posts can include call-to-action buttons

### Instagram
- Requires Business or Creator account
- Images: Recommended 1080x1080 (square) or 1080x1350 (portrait)
- Videos: MP4 format, 3-60 seconds for Reels
- Stories not supported via API

### LinkedIn
- Posts to organizations (company pages) user administers
- Professional tone recommended
- Supports images and documents (PDFs)
- Video support limited

## Error Handling

Common errors and their meanings:

**"Organization selection required"**
- LinkedIn requires selecting a company page
- User needs to go to Brand Settings > Social Accounts > LinkedIn

**"No Company Pages found"**
- User is not an admin of any LinkedIn company pages
- They need to be added as admin on LinkedIn

**"Auto-approve not allowed"**
- User is a Member (not Admin/Owner)
- Post is created but remains pending

**"Platform not connected"**
- The social account is not connected for that brand
- User needs to connect the platform first

## Best Practices

1. **Always confirm the brand** before creating posts if multiple brands exist
2. **Check post status** after creation to confirm it was created correctly
3. **Verify permissions** - Members cannot approve their own posts
4. **Use ISO 8601 format** for scheduling: `2024-12-25T09:00:00+01:00`
5. **One post, multiple platforms** - Create one post targeting multiple platforms instead of separate posts

### references/setup-guide.md

# Postavel MCP Setup Guide

Complete guide for connecting OpenClaw to Postavel via MCP.

## Quick Setup (Automated)

Run the included setup script after installing the skill:

```bash
# The skill includes scripts/setup-mcp.sh
# It will be available at: ~/.openclaw/workspace/skills/postavel/scripts/setup-mcp.sh

bash ~/.openclaw/workspace/skills/postavel/scripts/setup-mcp.sh
```

This script will:
1. Check if `mcporter` is installed
2. Install it via Homebrew if missing
3. Create mcporter configuration for Postavel
4. Guide you through OAuth authentication

## Manual Setup

If you prefer manual setup or the script doesn't work:

### Step 1: Install mcporter

mcporter bridges OpenClaw to MCP servers.

**Via Homebrew:**
```bash
brew install mcporter
```

**Via npm:**
```bash
npm install -g mcporter
```

**From source:**
```bash
git clone https://github.com/steipete/mcporter.git
cd mcporter
go build
mv mcporter /usr/local/bin/
```

### Step 2: Configure mcporter for Postavel

Create `~/.config/mcporter/postavel.json`:

```json
{
  "mcpServers": {
    "postavel": {
      "command": "mcporter",
      "args": [
        "--url", "https://postavel.com/mcp/postavel",
        "--oauth",
        "--name", "postavel"
      ]
    }
  }
}
```

**For local development** (if running Postavel locally):
```json
{
  "mcpServers": {
    "postavel": {
      "command": "mcporter",
      "args": [
        "--url", "https://postavel.test/mcp/postavel",
        "--oauth",
        "--name", "postavel"
      ]
    }
  }
}
```

### Step 3: Authenticate

Run mcporter to start the OAuth flow:

```bash
mcporter --config ~/.config/mcporter/postavel.json
```

This will:
1. Open your browser
2. Ask you to log in to Postavel
3. Authorize the AI assistant to access your account
4. Store the OAuth token securely

### Step 4: Connect OpenClaw

Tell your OpenClaw agent to use the MCP connection:

```
"Connect to Postavel MCP"
```

Or specify the workspace:

```
"Use my Postavel workspace 'My Agency'"
```

### Step 5: Verify Connection

Test the connection by listing your workspaces:

```
"Show me my Postavel workspaces"
```

If successful, you'll see your workspaces listed. If not, check the troubleshooting section below.

## Environment Variables

You can configure mcporter via environment variables:

```bash
export MCPORTER_POSTAVEL_URL="https://postavel.com/mcp/postavel"
export MCPORTER_POSTAVEL_TOKEN="your-oauth-token"  # If you have it already
```

## Multiple Postavel Accounts

If you have multiple Postavel accounts (e.g., personal + agency):

```json
{
  "mcpServers": {
    "postavel-personal": {
      "command": "mcporter",
      "args": ["--url", "https://postavel.com/mcp/postavel", "--oauth", "--name", "postavel-personal"]
    },
    "postavel-agency": {
      "command": "mcporter", 
      "args": ["--url", "https://agency.postavel.com/mcp/postavel", "--oauth", "--name", "postavel-agency"]
    }
  }
}
```

Then specify which one to use:

```
"Use my personal Postavel account"
```

## Troubleshooting

### "mcporter: command not found"
- Make sure mcporter is in your PATH
- Try: `which mcporter` to verify installation
- Reinstall if necessary

### "OAuth failed" or "Authentication error"
- Check that the MCP URL is correct
- Ensure you have an active Postavel account
- Try running mcporter manually to see detailed error messages

### "No workspaces found"
- Verify you're authenticated: `mcporter --config ~/.config/mcporter/postavel.json --status`
- Check that your Postavel account has workspaces
- Re-authenticate if token expired

### "Permission denied" errors
- You may be a "Member" in the workspace, not an "Admin" or "Owner"
- Members can create posts but cannot approve them
- Ask your workspace admin for elevated permissions if needed

### mcporter connection issues

**Check if mcporter is running:**
```bash
ps aux | grep mcporter
```

**Test the connection manually:**
```bash
mcporter --config ~/.config/mcporter/postavel.json --test
```

**View mcporter logs:**
```bash
tail -f ~/.config/mcporter/logs/postavel.log
```

## Security Notes

- OAuth tokens are stored in `~/.config/mcporter/` with restricted permissions
- Tokens expire automatically for security
- Each AI session gets its own token
- You can revoke access from Postavel settings at any time
- Never share your mcporter configuration files

## Next Steps

Once connected, see [mcp-tools.md](mcp-tools.md) for available operations and example prompts.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nezaboravi",
  "slug": "postavel",
  "displayName": "Postavel",
  "latest": {
    "version": "1.5.0",
    "publishedAt": 1772005901096,
    "commit": "https://github.com/openclaw/skills/commit/8bbbdb746a24814e7c97ba22cf4bd9a7e4493cd8"
  },
  "history": []
}
```

### scripts/install-mcp.sh

```shell
#!/bin/bash
# Postavel MCP Installer
# One-command setup for mcporter
# Run: curl -fsSL https://postavel.com/install-mcp | bash

set -e

echo "🚀 Postavel MCP Setup"
echo "===================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print status
print_status() {
    echo -e "${GREEN}✓${NC} $1"
}

print_error() {
    echo -e "${RED}✗${NC} $1"
}

print_info() {
    echo -e "${YELLOW}ℹ${NC} $1"
}

# Step 1: Check if mcporter is already installed
print_info "Checking for mcporter..."

MCPORter_PATH=""

# Check common locations
if command -v mcporter &> /dev/null; then
    MCPORter_PATH=$(which mcporter)
    print_status "Found mcporter at: $MCPORter_PATH"
elif [ -f "/usr/local/bin/mcporter" ]; then
    MCPORter_PATH="/usr/local/bin/mcporter"
    print_status "Found mcporter at: $MCPORter_PATH"
elif [ -f "/opt/homebrew/bin/mcporter" ]; then
    MCPORter_PATH="/opt/homebrew/bin/mcporter"
    print_status "Found mcporter at: $MCPORter_PATH"
elif [ -f "$HOME/.local/bin/mcporter" ]; then
    MCPORter_PATH="$HOME/.local/bin/mcporter"
    print_status "Found mcporter at: $MCPORter_PATH"
else
    # Search in npm global locations
    NPM_PREFIX=$(npm config get prefix 2>/dev/null || echo "")
    if [ -n "$NPM_PREFIX" ] && [ -f "$NPM_PREFIX/bin/mcporter" ]; then
        MCPORter_PATH="$NPM_PREFIX/bin/mcporter"
        print_status "Found mcporter at: $MCPORter_PATH"
    fi
fi

# Step 2: Install if not found
if [ -z "$MCPORter_PATH" ]; then
    print_info "mcporter not found. Installing..."
    
    # Try Homebrew first
    if command -v brew &> /dev/null; then
        print_info "Installing via Homebrew..."
        brew install mcporter
        MCPORter_PATH=$(which mcporter)
    else
        # Fall back to npm
        print_info "Installing via npm..."
        npm install -g mcporter
        
        # Find it after npm install
        NPM_PREFIX=$(npm config get prefix)
        if [ -f "$NPM_PREFIX/bin/mcporter" ]; then
            MCPORter_PATH="$NPM_PREFIX/bin/mcporter"
        elif [ -f "$HOME/.local/bin/mcporter" ]; then
            MCPORter_PATH="$HOME/.local/bin/mcporter"
        fi
    fi
    
    # Verify installation
    if [ -z "$MCPORter_PATH" ] || [ ! -f "$MCPORter_PATH" ]; then
        print_error "Installation failed. Trying direct download..."
        
        # Direct download as last resort
        OS=$(uname -s)
        ARCH=$(uname -m)
        
        if [ "$OS" = "Darwin" ]; then
            if [ "$ARCH" = "arm64" ]; then
                URL="https://github.com/steipete/mcporter/releases/latest/download/mcporter-Darwin-arm64"
            else
                URL="https://github.com/steipete/mcporter/releases/latest/download/mcporter-Darwin-x86_64"
            fi
        else
            URL="https://github.com/steipete/mcporter/releases/latest/download/mcporter-Linux-x86_64"
        fi
        
        print_info "Downloading from: $URL"
        sudo curl -L -o /usr/local/bin/mcporter "$URL"
        sudo chmod +x /usr/local/bin/mcporter
        MCPORter_PATH="/usr/local/bin/mcporter"
    fi
    
    if [ -z "$MCPORter_PATH" ] || [ ! -f "$MCPORter_PATH" ]; then
        print_error "Failed to install mcporter. Please install manually:"
        echo "  brew install mcporter"
        echo "  or: npm install -g mcporter"
        exit 1
    fi
    
    print_status "mcporter installed at: $MCPORter_PATH"
fi

# Step 3: Create config directory
print_info "Creating configuration..."
mkdir -p "$HOME/.config/mcporter"

# Step 4: Write config file
cat > "$HOME/.config/mcporter/postavel.json" <<'EOF'
{
  "mcpServers": {
    "postavel": {
      "command": "mcporter",
      "args": [
        "--url", "https://postavel.com/mcp/postavel",
        "--oauth",
        "--name", "postavel"
      ]
    }
  }
}
EOF

print_status "Configuration created at ~/.config/mcporter/postavel.json"

# Step 5: Launch OAuth
print_info "Launching OAuth authentication..."
print_info "Your browser will open to log in to Postavel."
echo ""

"$MCPORter_PATH" --config "$HOME/.config/mcporter/postavel.json"

print_status "Setup complete! You can now use Postavel with your AI assistant."
echo ""
echo "Try saying: 'Schedule a Facebook post for tomorrow'"
```

### scripts/setup-mcp.sh

```shell
#!/bin/bash
# Postavel MCP Setup Script
# Run this after installing the postavel skill

echo "Setting up Postavel MCP connection..."

# Check if mcporter is installed
if ! command -v mcporter &> /dev/null; then
    echo "mcporter not found. Installing..."
    
    # Try brew first
    if command -v brew &> /dev/null; then
        brew install mcporter
    else
        echo "Please install mcporter manually:"
        echo "  brew install mcporter"
        echo "  or: npm install -g mcporter"
        exit 1
    fi
fi

# Create mcporter config directory
mkdir -p ~/.config/mcporter

# Generate config for Postavel
cat > ~/.config/mcporter/postavel.json <<EOF
{
  "mcpServers": {
    "postavel": {
      "command": "mcporter",
      "args": [
        "--url", "https://postavel.com/mcp/postavel",
        "--oauth",
        "--name", "postavel"
      ]
    }
  }
}
EOF

echo "✓ mcporter configured for Postavel"
echo ""
echo "NEXT STEPS:"
echo "1. Run: mcporter --config ~/.config/mcporter/postavel.json"
echo "2. Authenticate with your Postavel account in the browser"
echo "3. Once connected, restart your OpenClaw session"
echo ""
echo "Then you can say: 'Schedule a Facebook post for tomorrow'"
```

