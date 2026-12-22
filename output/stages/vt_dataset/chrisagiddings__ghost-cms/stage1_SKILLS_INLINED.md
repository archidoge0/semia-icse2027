---
name: ghost-cms-skill
description: Comprehensive Ghost CMS integration for creating, publishing, scheduling, and managing blog content, newsletters, members, and analytics. Use when working with Ghost blogs for content creation (drafts, publishing, scheduling), member/subscriber management (tiers, newsletters), comment moderation, or analytics (popular posts, subscriber growth). Supports all Ghost Admin API operations.
author: Chris Giddings
homepage: https://github.com/chrisagiddings/moltbot-ghost-skill
repository: https://github.com/chrisagiddings/moltbot-ghost-skill
metadata: {"openclaw":{"disable-model-invocation":true,"capabilities":["content-management","member-management","subscription-management","comment-management","user-management","media-management","destructive-operations","public-publishing"],"requires":{"env":["GHOST_ADMIN_KEY","GHOST_API_URL"],"bins":["node","npm"]},"primaryEnv":"GHOST_ADMIN_KEY","install":{"type":"npm","directory":"scripts","command":"npm install","dependencies":["form-data@^4.0.5","jsonwebtoken@^9.0.3"]},"credentials":{"types":[{"type":"file","locations":["~/.config/ghost/api_key","~/.config/ghost/api_url"],"description":"Ghost Admin API credentials"},{"type":"env","variables":[{"name":"GHOST_ADMIN_KEY","description":"Ghost Admin API key (JWT)","required":true},{"name":"GHOST_API_URL","description":"Ghost site URL (Ghost Pro OR self-hosted, include :PORT if needed)","required":true}]}]}}}
---

# Ghost CMS

Manage Ghost blog content, members, analytics, and newsletters through the Ghost Admin API.

## ⚠️ Security Warning

**Ghost Admin API keys provide FULL access to your Ghost site:**

- **Content Management:** Create, update, delete, publish posts and pages
- **Member Management:** Add, modify, delete members and subscriptions
- **Subscription Management:** Create, modify, delete membership tiers
- **Comment Management:** Reply to, approve, delete comments
- **User Management:** Invite, modify, delete users
- **Media Management:** Upload images and files (affects storage)
- **Site Configuration:** Modify newsletters and settings

**Published content is IMMEDIATELY PUBLIC** - be extra careful with publish operations.

**Security Best Practices:**
- **Store API keys securely** - Use 1Password CLI or secure env vars
- **Review before publishing** - Always check content before making it public
- **Never commit keys** - Keep credentials out of version control
- **Rotate keys regularly** - Create new integrations every 90 days
- **Use dedicated integrations** - Separate keys for different use cases
- **Test on staging first** - Use a test Ghost site when possible

**Admin API Key Scope:**
Ghost Admin API keys have **no scoping options** - they provide full access to everything. There are no read-only keys.

**Operation Types:**

**Read-Only Operations** (✅ Safe):
- List posts, pages, tags, members, tiers, newsletters, comments
- Get analytics and member stats
- All GET requests

**Destructive Operations** (⚠️ Modify or delete data, may be public):
- Create/update/delete posts, pages, tags (POST, PUT, DELETE)
- Publish/unpublish/schedule posts (**makes content public**)
- Create/update/delete members, tiers, newsletters
- Create replies, approve/delete comments
- Upload images (uses storage quota)
- All POST, PUT, DELETE requests

For detailed operation documentation, see [api-reference.md](references/api-reference.md).

## Quick Setup

1. **Get your Ghost Admin API credentials:**
   - Ghost dashboard → Settings → Integrations
   - Create a new "Custom Integration"
   - Copy the **Admin API Key** and **API URL**

2. **Store credentials securely:**

   **Option A: Environment Variables (Recommended)**
   ```bash
   # Add to your shell profile (~/.zshrc, ~/.bashrc)
   export GHOST_ADMIN_KEY="YOUR_ADMIN_API_KEY"
   export GHOST_API_URL="YOUR_GHOST_URL"
   ```

   **API URL Examples (works with ALL hosting types):**
   ```bash
   # Ghost(Pro) hosted
   export GHOST_API_URL="https://yourblog.ghost.io"
   
   # Self-hosted with reverse proxy (production)
   export GHOST_API_URL="https://blog.yourdomain.com"
   
   # Self-hosted development (Ghost default port 2368)
   export GHOST_API_URL="http://localhost:2368"
   
   # Self-hosted with custom port
   export GHOST_API_URL="https://ghost.example.com:8080"
   ```

   **Important:**
   - Always include protocol (`http://` or `https://`)
   - Include `:PORT` if Ghost runs on non-standard port
   - Do NOT include trailing slash
   - Do NOT include `/ghost/api/admin` (added automatically)

   **Option B: Config Files**
   ```bash
   mkdir -p ~/.config/ghost
   echo "YOUR_ADMIN_API_KEY" > ~/.config/ghost/api_key
   echo "YOUR_GHOST_URL" > ~/.config/ghost/api_url
   
   # Secure the files (owner read-only)
   chmod 600 ~/.config/ghost/api_key
   chmod 600 ~/.config/ghost/api_url
   ```

   **Option C: 1Password CLI (Most Secure)**
   ```bash
   # Store key in 1Password
   op item create --category=API_CREDENTIAL \
     --title="Ghost Admin API" \
     admin_key[password]="YOUR_ADMIN_API_KEY" \
     api_url[text]="YOUR_GHOST_URL"

   # Use in commands
   export GHOST_ADMIN_KEY=$(op read "op://Private/Ghost Admin API/admin_key")
   export GHOST_API_URL=$(op read "op://Private/Ghost Admin API/api_url")
   ```

   **Security Notes:**
   - Keys provide **full site access** - protect them like passwords
   - Rotate keys every 90 days (create new integration, revoke old)
   - Never commit to git or share keys publicly
   - Consider separate keys for production vs. staging
   - **HTTPS recommended:** Use HTTPS for production (HTTP acceptable for localhost only)

3. **Install dependencies:**
   ```bash
   cd ghost-cms-skill/scripts
   npm install
   ```

   **Dependencies installed:**
   - `form-data` (^4.0.5) - Multipart file uploads (theme ZIP files)
   - `jsonwebtoken` (^9.0.3) - JWT token generation for Ghost Admin API authentication

   **Optional dependencies** (install manually if needed):
   - `gscan` (^5.2.4) - Official Ghost theme validator (from TryGhost)
     - Only needed for theme validation feature
     - Install with: `cd scripts && npm install gscan`

   **All dependencies from public npm registry. No custom downloads.**

4. **Test connection:**
   See [setup.md](references/setup.md) for detailed authentication and troubleshooting.

## Tools & Utilities

### Snippet Extractor

**Purpose:** Migrate existing Ghost snippets to local library for programmatic use.

**Why needed:** Ghost Admin API blocks snippet access (403 Forbidden) for integration tokens. This tool works around that limitation.

**Usage:**
```bash
# Extract snippets from a specially-formatted draft post
node scripts/snippet-extractor.js my-snippets-post

# Validate format before extracting
node scripts/snippet-extractor.js my-snippets-post --validate

# Preview without saving
node scripts/snippet-extractor.js my-snippets-post --dry-run

# Custom marker prefix
node scripts/snippet-extractor.js my-snippets-post --marker "This is:"

# Full help
node scripts/snippet-extractor.js --help
```

**Workflow:**
1. Create draft post in Ghost
2. For each snippet: add paragraph marker (e.g., "SNIPPET: name" or "This is: name")
3. Insert the snippet content below each marker
4. Run extractor → all snippets saved to `snippets/library/`

**Features:**
- ✅ Extracts all card types (bookmarks, callouts, images, markdown, HTML, etc.)
- ✅ Preserves exact Lexical structure
- ✅ Auto-detects credentials from `~/.config/ghost/` or env vars
- ✅ Supports custom marker formats
- ✅ Dry-run and validation modes
- ✅ Verbose output for debugging

**Example:**
```bash
# User has 12 snippets in Ghost
# Creates "My Snippets" draft with markers
# Runs: node scripts/snippet-extractor.js my-snippets --marker "This is:"
# Result: All 12 snippets in library/ ready for use
```

See `snippets/README.md` for complete documentation.

### Theme Manager

**Purpose:** Upload, activate, switch, and manage Ghost themes programmatically.

**Why needed:** Automate theme deployments, switch themes, manage theme versions.

**Usage:**
```bash
cd scripts

# List all installed themes
node theme-manager.js list

# Upload theme ZIP
node theme-manager.js upload /path/to/theme.zip

# Upload and activate immediately
node theme-manager.js upload /path/to/theme.zip --activate

# Activate existing theme
node theme-manager.js activate theme-name

# Download theme backup
node theme-manager.js download theme-name backup.zip

# Delete theme (cannot delete active theme)
node theme-manager.js delete old-theme

# Show current active theme
node theme-manager.js active
```

**Features:**
- ✅ Upload custom themes from ZIP files
- ✅ Switch between installed themes
- ✅ Download theme backups
- ✅ Delete unused themes
- ✅ Validation and error handling
- ✅ **Immediate activation** - theme changes are public instantly

**⚠️ Important:**
- Theme activation is **immediate and public** - site appearance changes instantly
- Cannot delete the currently active theme (switch first)
- Themes must be valid Ghost theme ZIP files

**Workflow:**
```bash
# Safe theme switching with rollback
node theme-manager.js active              # Note current theme
node theme-manager.js activate new-theme  # Switch to new theme
# Test site in browser
node theme-manager.js activate old-theme  # Rollback if needed
```

See `references/themes.md` for complete theme management documentation and best practices.

### Theme Validator

**Purpose:** Validate Ghost themes before uploading using official gscan validator.

**⚠️ Optional Feature:** Requires `gscan` package. Install with:
```bash
cd scripts
npm install gscan
```

**Why needed:** Catch errors early - missing files, invalid syntax, deprecated helpers, version incompatibility.

**Usage:**
```bash
cd scripts

# Validate theme directory
node theme-validator.js ~/themes/my-theme/

# Validate ZIP file  
node theme-validator.js theme.zip

# Target specific Ghost version
node theme-validator.js theme.zip --version v6

# JSON output for CI/CD
node theme-validator.js theme.zip --json

# Show only errors (hide warnings)
node theme-validator.js theme.zip --errors-only
```

**Features:**
- ✅ Official Ghost validator (gscan from TryGhost)
- ✅ Same validation as Ghost Admin
- ✅ Validates directories or ZIP files
- ✅ Ghost v5/v6 compatibility checking
- ✅ Finds deprecated helpers and syntax errors
- ✅ CI/CD integration (JSON output, exit codes)
- ✅ Categorized issues (errors, warnings, recommendations)

**Validation levels:**
- **Errors** - Must fix before upload (theme will be rejected)
- **Warnings** - Should fix for best compatibility
- **Recommendations** - Nice to have (best practices)

**Safe deployment workflow:**
```bash
# 1. Validate before upload
node theme-validator.js my-theme.zip

# 2. Fix any errors

# 3. Re-validate
node theme-validator.js my-theme.zip

# 4. Upload when clean
node theme-manager.js upload my-theme.zip
```

**CI/CD integration:**
```bash
node theme-validator.js theme.zip --json
if [ $? -eq 0 ]; then
  node theme-manager.js upload theme.zip --activate
fi
```

**Exit codes:** 0 = valid, 1 = errors found, 2 = invalid arguments

See `references/themes.md` for complete validation documentation and common error fixes.

---

## Core Operations

This skill covers all major Ghost operations. Navigate to the relevant reference for detailed guidance:

### Content Management
**When to use:** Creating drafts, publishing posts, scheduling content, managing pages

See **[content.md](references/content.md)** for:
- Creating new posts (drafts)
- Publishing and scheduling posts
- Updating existing content
- Managing tags, featured images, metadata
- Working with pages vs posts

See **[lexical-cards.md](references/lexical-cards.md)** for:
- **Complete Lexical card type reference** (23 documented types)
- Most comprehensive Ghost Lexical documentation available
- Full JSON structures with field references
- Video, audio, file uploads, buttons, toggles, embeds
- Product cards, headers, call-to-action, paywall
- Member visibility and content personalization

**⚠️ Ghost Snippets Limitation:**

Ghost's native snippet feature (reusable content blocks saved in the editor) **cannot be accessed via the Admin API** with integration tokens (403 Forbidden). This means:

- ❌ Cannot list available snippets
- ❌ Cannot fetch snippet content
- ❌ Cannot programmatically use author's existing snippets

**Solution: Automated Snippet Extraction**

The skill includes a **snippet extractor tool** that migrates Ghost snippets to local files:

1. **Create extraction post** in Ghost with all snippets (one-time setup)
2. **Run extractor:** `node scripts/snippet-extractor.js post-slug`
3. **Done!** All snippets saved to `snippets/library/` for programmatic use

**Commands:**
```bash
# Extract snippets (auto-detects credentials from ~/.config/ghost/)
node scripts/snippet-extractor.js my-snippets-post

# Validate format before extracting
node scripts/snippet-extractor.js my-snippets-post --validate

# Preview without saving
node scripts/snippet-extractor.js my-snippets-post --dry-run

# Custom marker format
node scripts/snippet-extractor.js my-snippets-post --marker "This is:"

# Full help
node scripts/snippet-extractor.js --help
```

**Benefits:**
- ✅ Migrate all existing Ghost snippets in seconds
- ✅ Preserves exact Lexical structure (bookmarks, callouts, images, etc.)
- ✅ Git version control
- ✅ Use programmatically in automated posts
- ✅ Works with any card types

See `snippets/README.md` for complete documentation on extraction workflow and local snippet usage.

### Analytics & Insights
**When to use:** Checking subscriber counts, popular content, traffic trends

See **[analytics.md](references/analytics.md)** for:
- Subscriber growth and counts
- Most popular posts (views, engagement)
- Tag/topic performance over time
- Member tier distribution

### Comments & Engagement
**When to use:** Responding to comments, moderating discussions

See **[comments.md](references/comments.md)** for:
- Listing pending/unanswered comments
- Responding to comments
- Comment moderation

### Members & Subscribers
**When to use:** Managing subscriber tiers, member access, premium content

See **[members.md](references/members.md)** for:
- Subscriber tier management
- Member-only content settings
- Recent subscriber activity
- Subscription status

### Newsletters
**When to use:** Managing newsletter settings, email campaigns

See **[newsletters.md](references/newsletters.md)** for:
- Newsletter configuration
- Sending newsletters
- Subscriber email settings

## API Reference

For advanced operations or endpoint details, see **[api-reference.md](references/api-reference.md)**.

## Common Workflows

**Draft → Notion → Ghost:**
1. Draft content collaboratively in Notion
2. Finalize content
3. Use this skill to copy to Ghost as draft
4. Review in Ghost admin
5. Schedule or publish

**Weekly content series:**
1. "Navi, write and publish a unique weekly post about [topic from our discussions this week]"
2. Skill creates post, sets author to "Navi", publishes automatically

**Comment management:**
1. "Are there any pending comments?"
2. Review list of comments with post titles
3. "Respond to comment #123 with [response]"

**Analytics check:**
1. "What tags have been most popular in the past 6 months?"
2. "How many new subscribers this month?"
3. "When was my last subscriber-exclusive post?"

## [Additional Markdown]

### LEXICAL-MIGRATION.md

# Lexical Migration Guide

## Background

Ghost migrated from MobileDoc to **Lexical format** in Ghost 5.0+ (Aug 2023). The Lexical editor is built on Meta's Lexical framework - the same technology powering Facebook and Instagram's text editing.

**Current Ghost version:** 6.0 (released Aug 2025)

## What Changed

### OLD (Ghost < 5.0):
- HTML for create/update operations
- MobileDoc as storage format
- Limited editor capabilities

### NEW (Ghost 5.0+):
- **Lexical format for create/update operations**
- Ghost converts Lexical → mobiledoc internally for storage
- Rich editor with better mobile support, undo/redo, post history
- Faster performance on large posts

## API Behavior

### Writing Content (POST/PUT):
```json
{
  "posts": [{
    "title": "My Post",
    "lexical": "{\"root\":{\"children\":[...],\"type\":\"root\",\"version\":1}}"
  }]
}
```

Ghost accepts the `lexical` field and converts it internally to mobiledoc for storage.

### Reading Content (GET):
- `?formats=html` - Returns rendered HTML in `html` field (recommended for display)
- `?formats=lexical` - Returns `null` (Ghost stores as mobiledoc internally)
- `?formats=mobiledoc` - Returns raw mobiledoc (legacy)

**Best practice:** Write with `lexical`, read with `?formats=html`

## Lexical Format Structure

### Minimal Document
```json
{
  "root": {
    "children": [],
    "direction": "ltr",
    "format": "",
    "indent": 0,
    "type": "root",
    "version": 1
  }
}
```

### Simple Paragraph
```json
{
  "root": {
    "children": [
      {
        "children": [
          {
            "detail": 0,
            "format": 0,
            "mode": "normal",
            "style": "",
            "text": "Your paragraph text",
            "type": "extended-text",
            "version": 1
          }
        ],
        "direction": "ltr",
        "format": "",
        "indent": 0,
        "type": "paragraph",
        "version": 1
      }
    ],
    "direction": "ltr",
    "format": "",
    "indent": 0,
    "type": "root",
    "version": 1
  }
}
```

### Text Formatting
- `format: 0` - Normal
- `format: 1` - Bold
- `format: 2` - Italic
- `format: 3` - Bold + Italic

### Headings
```json
{
  "type": "heading",
  "tag": "h2",  // or h1, h3, h4, h5, h6
  "children": [
    {
      "text": "Heading Text",
      "type": "extended-text",
      "format": 1  // Bold by default
    }
  ]
}
```

## Helper Tools

### lexical-builder.js
Utility functions for building Lexical content:

```javascript
import { textToLexical, structuredToLexical } from './lexical-builder.js';

// Simple text (auto-split paragraphs on \n\n)
const lexical1 = textToLexical("Para 1\n\nPara 2");

// Structured content
const lexical2 = structuredToLexical([
  { type: 'h2', text: 'Title' },
  { type: 'p', text: 'Content', bold: true }
]);
```

### ghost-crud.js
Complete CRUD operations using Lexical:

```bash
# Create
node ghost-crud.js create "Title" "Content"

# Read
node ghost-crud.js read <post-id>

# Update
node ghost-crud.js update <post-id> "New content"

# List
node ghost-crud.js list "status:draft"

# Publish
node ghost-crud.js publish <post-id>

# Schedule
node ghost-crud.js schedule <post-id> "2026-02-10T09:00:00Z"

# Delete
node ghost-crud.js delete <post-id>
```

## Migration Checklist

When updating code that creates/updates Ghost content:

- [ ] Replace `html` field with `lexical` field
- [ ] Convert content to Lexical format before sending
- [ ] Use `?formats=html` when reading for display
- [ ] Update tests to expect Lexical input format
- [ ] Update documentation to show Lexical examples

## Testing

Tested against:
- Ghost 6.0 (chrisgiddings.net Ghost instance)
- API version: v5.0
- Operations verified: create, read, update, list

**Test results:**
- ✅ Create posts with Lexical content
- ✅ Update existing posts with Lexical content
- ✅ Ghost converts Lexical → mobiledoc internally
- ✅ HTML output renders correctly
- ✅ Multiple paragraphs and headings work

## References

- Ghost Admin API: https://ghost.org/docs/admin-api/
- Ghost 6.0 Announcement: https://ghost.org/changelog/6/
- New Editor: https://ghost.org/changelog/new-editor/
- Lexical Framework: https://lexical.dev/

## Troubleshooting

**Q: API returns `lexical: null` when I request `?formats=lexical`**
A: This is expected. Ghost stores content as mobiledoc internally, not Lexical. Use `?formats=html` to get rendered output.

**Q: Can I still use HTML for content?**
A: Not recommended. HTML might work for reading but not for writing. Use Lexical format for all create/update operations.

**Q: What about mobiledoc?**
A: Mobiledoc is the legacy format. Ghost converts Lexical → mobiledoc for storage, but you should write in Lexical format.

**Q: How do I handle complex formatting?**
A: Use the structured content approach with `structuredToLexical()` for headings, bold, italic, etc. See `lexical-builder.js` for examples.

### README.md

# Ghost CMS Skill for OpenClaw

> Comprehensive Ghost CMS integration for creating, publishing, scheduling, and managing blog content, newsletters, members, and analytics.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Overview

This skill enables OpenClaw agents to interact with [Ghost CMS](https://ghost.org), the open-source publishing platform. Manage content, members, subscriptions, comments, and analytics—all via the Ghost Admin API.

**Status:** ✅ **Production Ready** (Security hardened Feb 10, 2026)  
**API Version:** Ghost Admin API v5.0  
**Hosting:** ✅ **Works with Ghost(Pro) AND self-hosted Ghost installations** (v5.0+)

## Features

✅ **Content Management** - Create, update, publish, schedule posts and pages  
✅ **Member Management** - Manage subscribers, free and paid memberships  
✅ **Subscription Management** - Create and manage pricing tiers  
✅ **Comment Management** - Reply to, approve, and moderate comments  
✅ **Newsletter Management** - Configure newsletters and email campaigns  
✅ **Analytics** - Access subscriber stats, popular content, MRR  
✅ **Media Management** - Upload images and featured images  
✅ **User Management** - Invite and manage site users  
✅ **Theme Management** - Upload, activate, switch, and manage custom themes  
✅ **Theme Validation** - Validate themes before upload using official Ghost gscan validator

## Security

**This skill includes comprehensive security controls:**

- **🔒 Autonomous invocation disabled** - Requires explicit user commands
- **📋 Capability declarations** - 8 capabilities clearly documented
- **🔑 Credential documentation** - Multiple secure storage options
- **📚 Operation classification** - ~50 operations (17 read-only, 33 destructive)
- **⚠️ Security warnings** - Prominent warnings about public publishing
- **📖 Comprehensive docs** - Complete API reference with safety guide
- **🛡️ Recovery procedures** - Undo guide for all operations

**Admin API Key Access:**
- Ghost Admin API keys provide **full site access**
- **No read-only scopes available** - keys have complete permissions
- **Published content is immediately public** - extra caution required
- Store securely (1Password CLI, environment variables)
- Rotate regularly (every 90 days recommended)
- Never commit keys to version control

See [SKILL.md](SKILL.md) for detailed security information and [references/api-reference.md](references/api-reference.md) for operation-by-operation safety classifications.

## Installation

### Prerequisites

- Node.js >= 18.0.0
- npm
- Ghost site (self-hosted or Ghost Pro)
- Ghost Admin API credentials

### Setup

1. **Get your Ghost Admin API credentials:**
   - Ghost dashboard → Settings → Integrations
   - Create a new "Custom Integration"
   - Copy the **Admin API Key** and **API URL**

2. **Install dependencies:**
   ```bash
   cd ghost-cms-skill/scripts
   npm install
   ```

   **What gets installed:**
   - `form-data` (^4.0.5) - Multipart file uploads (theme ZIP files)
   - `jsonwebtoken` (^9.0.3) - JWT token generation for Ghost Admin API authentication
   - `gscan` (^5.2.4) - Official Ghost theme validator (from TryGhost/gscan)
   
   All dependencies from public npm registry. No custom downloads or external sources.

3. **Store credentials securely:**

   **Option A: Environment Variables (Recommended)**
   ```bash
   # Add to your shell profile (~/.zshrc, ~/.bashrc)
   export GHOST_ADMIN_KEY="YOUR_ADMIN_API_KEY"
   export GHOST_API_URL="YOUR_GHOST_URL"
   
   # Examples (works with ALL hosting types):
   # Ghost(Pro):        https://yourblog.ghost.io
   # Self-hosted:       https://blog.yourdomain.com
   # Development:       http://localhost:2368
   # Custom port:       https://ghost.example.com:8080
   ```
   
   **See [SKILL.md](SKILL.md#quick-setup) for detailed URL format guide and examples.**

   **Option B: Config Files**
   ```bash
   mkdir -p ~/.config/ghost
   echo "YOUR_ADMIN_API_KEY" > ~/.config/ghost/api_key
   echo "YOUR_GHOST_URL" > ~/.config/ghost/api_url
   chmod 600 ~/.config/ghost/api_key ~/.config/ghost/api_url
   ```

   **Option C: 1Password CLI (Most Secure)**
   ```bash
   # Store in 1Password
   op item create --category=API_CREDENTIAL \
     --title="Ghost Admin API" \
     admin_key[password]="YOUR_ADMIN_API_KEY" \
     api_url[text]="YOUR_GHOST_URL"

   # Use in commands
   export GHOST_ADMIN_KEY=$(op read "op://Private/Ghost Admin API/admin_key")
   export GHOST_API_URL=$(op read "op://Private/Ghost Admin API/api_url")
   ```

4. **Test connection:**
   ```bash
   cd ghost-cms-skill/scripts
   node ghost-crud.js list posts
   ```

## Quick Start

### List Recent Posts

```bash
cd scripts
node ghost-crud.js list posts --limit 5
```

### Create Draft Post

```bash
node ghost-crud.js create post \
  --title "New Blog Post" \
  --content "<p>Content goes here</p>" \
  --tags "tutorial,ghost"
```

### Publish a Draft

```bash
# Get post ID first
POST_ID=$(node ghost-crud.js list posts --filter "status:draft" | jq -r '.[0].id')

# Publish it
node ghost-crud.js update post "$POST_ID" \
  --status published
```

### Get Member Stats

```bash
node ghost-crud.js stats members
```

See [SKILL.md](SKILL.md) for complete usage guide and [references/](references/) for detailed documentation.

## Documentation

**Primary Documentation:**
- [SKILL.md](SKILL.md) - Complete skill reference and security guide
- [references/setup.md](references/setup.md) - Detailed setup and troubleshooting
- [references/api-reference.md](references/api-reference.md) - API endpoints with safety classifications

**Operation Guides:**
- [references/content.md](references/content.md) - Posts, pages, drafts, publishing, scheduling
- [references/members.md](references/members.md) - Member management, subscriptions, tiers
- [references/newsletters.md](references/newsletters.md) - Newsletter configuration, campaigns
- [references/comments.md](references/comments.md) - Comment replies, moderation
- [references/analytics.md](references/analytics.md) - Subscriber stats, popular content, MRR
- [references/lexical-cards.md](references/lexical-cards.md) - Lexical content format cards

## API Coverage

**~45 Ghost Admin API operations supported:**

| Category | Read-Only | Destructive | Total |
|----------|-----------|-------------|-------|
| Posts | 2 | 3 | 5 |
| Pages | 2 | 3 | 5 |
| Tags | 2 | 3 | 5 |
| Members | 3 (incl stats) | 3 | 6 |
| Tiers | 2 | 3 | 5 |
| Newsletters | 2 | 3 | 5 |
| Comments | 2 | 3 | 5 |
| Users | 2 | 3 | 5 |
| Images | 0 | 1 (upload) | 1 |
| Site/Settings | 2 | 1 | 3 |
| Webhooks | 1 | 3 | 4 |

**Total:** 15 read-only, 30 destructive operations

All operations documented with safety classifications, side effects, and recovery procedures.

## Security Features

### Operation Classification

Every API operation is classified:
- **✅ Safe (Read-Only)** - No data modification (all GET requests)
- **⚠️ Destructive** - Modifies or creates data (POST, PUT)
- **🚨 Permanent** - Cannot be undone (DELETE operations)
- **🚨 PUBLIC RISK** - Publishes content to the internet

### Metadata Security Controls

```json
{
  "openclaw": {
    "disable-model-invocation": true,
    "capabilities": [
      "content-management",
      "member-management",
      "subscription-management",
      "comment-management",
      "user-management",
      "media-management",
      "destructive-operations",
      "public-publishing"
    ],
    "requires": {"bins": ["node", "npm"]},
    "credentials": {
      "types": [
        {
          "type": "file",
          "locations": ["~/.config/ghost/api_key", "~/.config/ghost/api_url"]
        },
        {
          "type": "env",
          "variables": [
            {"name": "GHOST_ADMIN_KEY", "required": true},
            {"name": "GHOST_API_URL", "required": true}
          ]
        }
      ]
    }
  }
}
```

### Recovery & Undo Guide

Complete undo procedures documented for all operations:
- Create operations → Can delete
- Update operations → Update again with old values (no version history!)
- Delete operations → **Permanent, cannot undo**
- Publish operations → Can unpublish, but content was temporarily public

**⚠️ Important:** Ghost does not keep version history. Always save important data before modifying.

## Scripts

**Main Scripts:**
- `ghost-crud.js` - CRUD operations for all resources
- `ghost-api.js` - Low-level API wrapper
- `lexical-builder.js` - Build Lexical content format
- `update-teapot.js` - Example workflow (update specific post)

All scripts support:
- Environment variables or config files
- JSON output for piping
- Error handling with detailed messages
- Rate limit awareness

## Common Workflows

### Draft → Review → Publish

```bash
# 1. Create draft
POST_ID=$(node ghost-crud.js create post \
  --title "My Post" \
  --content "<p>Content here</p>" \
  --status draft | jq -r '.id')

# 2. Review in Ghost Admin UI
echo "Review at: ${GHOST_API_URL}/ghost/#/editor/post/${POST_ID}"

# 3. Publish when ready
node ghost-crud.js update post "$POST_ID" --status published
```

### Weekly Newsletter from Notes

```bash
# Collect week's notes, generate post with AI, publish
# (Example integration with Notion/other note systems)
```

### Comment Moderation

```bash
# List pending comments
node ghost-crud.js list comments --filter "status:pending"

# Approve a comment
node ghost-crud.js update comment "$COMMENT_ID" --status published
```

### Member Stats Dashboard

```bash
# Get counts
node ghost-crud.js stats members

# Get MRR
node ghost-crud.js stats mrr

# Recent paid members
node ghost-crud.js list members \
  --filter "status:paid" \
  --limit 10 \
  --order "created_at desc"
```

## Rate Limits

- **500 requests per hour** per integration
- Monitor `X-RateLimit-Remaining` header
- Scripts implement automatic retry with backoff
- Use batch operations where possible

## Troubleshooting

**Authentication Errors:**
```bash
# Verify credentials are set
echo $GHOST_ADMIN_KEY
echo $GHOST_API_URL

# Test connection
node ghost-crud.js list posts --limit 1
```

**Permission Errors:**
- Ghost Admin API keys have full permissions
- If you see 403 errors, regenerate integration key

**Rate Limit Errors:**
- Wait for rate limit reset (check `X-RateLimit-Reset` header)
- Reduce request frequency
- Use pagination to limit batch sizes

See [references/setup.md](references/setup.md) for complete troubleshooting guide.

## Snippet Library

**Local snippet storage system** - workaround for Ghost's native snippet API limitation.

**About Ghost Snippets:**

Ghost has a built-in snippet feature that allows authors to save and reuse content blocks (signatures, CTAs, disclosures, etc.) in the editor. However, the Admin API **blocks access to snippets** for integration tokens (403 Forbidden), meaning:

- ❌ Cannot list snippets programmatically
- ❌ Cannot fetch snippet content via API
- ❌ Cannot use author's existing Ghost snippets in code

**Our Solution:**

This skill includes a **complete snippet system** with automated extraction from Ghost:

**🚀 Automated Snippet Extraction:**
- ✅ Migrate all existing Ghost snippets in one command
- ✅ Create extraction post in Ghost (one-time setup)
- ✅ Run extractor script → all snippets saved locally
- ✅ Preserves exact structure (bookmarks, callouts, images, etc.)
- ✅ Takes ~15 minutes manual + 5 seconds automated

**Extraction Workflow:**
```bash
# 1. Create "My Snippets" draft in Ghost with all your snippets
# 2. Run extractor
node scripts/snippet-extractor.js my-snippets-post

# Done! All snippets now in library/
```

**Local Snippet Library:**
- ✅ Reusable content blocks (signatures, CTAs, disclosures)
- ✅ Stored as Lexical JSON fragments (same format Ghost uses)
- ✅ CLI management tool for easy snippet handling
- ✅ Example snippets included to get started
- ✅ Git version control (bonus: Ghost doesn't version snippets!)
- ✅ Programmatic injection into posts via API

**Snippet Management:**
```bash
# Extract from Ghost (one-time migration)
node scripts/snippet-extractor.js my-snippets-post

# List snippets
node snippets/ghost-snippet.js list

# Preview snippet
node snippets/ghost-snippet.js preview signature

# Use in code
import { loadSnippet } from './snippets/ghost-snippet.js';
const sig = loadSnippet('signature');
```

See [snippets/README.md](snippets/README.md) for complete documentation.

## Lexical Card Support

**23 card types fully documented** with helper functions:

**Text Content:**
- Paragraph, Heading (h1-h6), Markdown

**Media:**
- Image, Gallery, Bookmark
- ✨ **Video** - MP4, WebM, OGG embeds
- ✨ **Audio** - MP3, WAV, OGG embeds
- ✨ **File** - Downloadable files (any type)

**Layout:**
- Callout, Divider
- ✨ **Header** - Section headers with images/layouts

**Interactive:**
- ✨ **Button** - Call-to-action buttons
- ✨ **Toggle** - Collapsible content
- Signup forms

**Marketing:**
- ✨ **Call-to-Action** - Promotional content with visibility
- ✨ **Product** - E-commerce product displays

**Member Content:**
- ✨ **Paywall** - Public preview divider
- ✨ **HTML** - Custom HTML with visibility

**Embeds:**
- ✨ **Embed** - YouTube, Spotify, Twitter, and more via oEmbed

**📖 Complete Documentation:** [lexical-cards.md](references/lexical-cards.md) - Likely the most comprehensive public documentation of Ghost Lexical card types, with complete JSON structures, field references, and usage examples for all 23 card types.

**🛠️ Helper Functions:** [lexical-builder.js](scripts/lexical-builder.js) - **Complete set of 20+ builder functions** for all documented card types:

```javascript
import {
  // Text & basic content
  createParagraph, createHeading, createMarkdownCard,
  
  // Media cards
  createImageCard, createGalleryCard, createBookmarkCard,
  
  // Layout & design
  createCalloutCard, createHorizontalRule, createHeaderCard,
  
  // Interactive
  createButtonCard, createToggleCard, createSignupCard,
  
  // Upload cards
  createVideoCard, createAudioCard, createFileCard,
  
  // Marketing & advanced
  createCallToActionCard, createProductCard, createPaywallCard,
  
  // Developer content
  createHTMLCard, createEmbedCard
} from './scripts/lexical-builder.js';
```

Every documented card type has a helper function with smart defaults and full customization options.

## Future Enhancements

This skill provides complete core functionality for Ghost CMS management. See [open issues](https://github.com/chrisagiddings/moltbot-ghost-skill/issues) for planned enhancements:

**Planned for future releases:**
- Theme management and switching
- Multi-blog support (manage multiple Ghost instances)
- Navigation configuration
- Automation workflows and webhooks
- AI-powered image generation
- Content snippets via API (Ghost limitation)

**Current version (v0.1.0) provides:**
- ✅ Complete content management (posts, pages, tags)
- ✅ **23 Lexical card types documented** (expanded!)
- ✅ **20+ builder helper functions** for all card types
- ✅ **Automated snippet extraction tool** (new!)
- ✅ **Local snippet library system** with CLI
- ✅ Full member and subscription management
- ✅ Comment moderation
- ✅ Newsletter management
- ✅ Basic analytics
- ✅ Image uploads
- ✅ User management

## Privacy & Security

**What this skill stores locally:**
- ✅ Extracted snippets in `snippets/library/` (your content, git-ignored)
- ✅ Temporary test data in `extracted-cards/` (git-ignored)
- ❌ NO credentials (user responsibility to secure)

**What this skill transmits:**
- ✅ API requests to YOUR Ghost site only (HTTPS)
- ❌ NO third-party API calls
- ❌ NO telemetry or analytics
- ❌ NO external logging

**Security features:**
- ✅ Credentials never logged or transmitted to third parties
- ✅ JWT tokens generated on-demand (5-minute expiry)
- ✅ Input sanitization (filenames, sizes)
- ✅ Operation classification (safe vs. destructive)
- ✅ `.gitignore` prevents credential commits

**Best practices:**
- 🔒 Store API keys securely (1Password CLI, env vars, or `~/.config/ghost/`)
- 🔄 Rotate API keys every 90 days
- 🧪 Test on staging sites before production
- 📝 Review content before publishing
- 🚫 Never commit credentials to version control

**For detailed security information:**
- See [SECURITY.md](../SECURITY.md) for security policy and incident response
- See [SKILL.md](SKILL.md) for operation classifications and security warnings
- Report security issues privately to repository owner (NOT via GitHub issues)

## Resources

- **Ghost Admin API Docs:** https://ghost.org/docs/admin-api/
- **Ghost Content API Docs:** https://ghost.org/docs/content-api/ (read-only public API)
- **Ghost Community:** https://forum.ghost.org
- **Issue Tracker:** https://github.com/chrisagiddings/moltbot-ghost-skill/issues
- **Enhancement Requests:** See open issues for planned features

## License

MIT License - see LICENSE file for details.

## Contributing

Contributions welcome! Please:
1. Review security guidelines in SKILL.md
2. Test changes on a staging Ghost site
3. Document new operations with safety classifications
4. Update api-reference.md with any new endpoints

---

**⚠️ Security Notice:** This skill can publish content to the public internet. Always review content before publishing. Test on staging sites when possible. Store API keys securely.

### references/analytics.md

# Analytics & Insights

Subscriber counts, popular content, and performance metrics.

## Version & API Coverage

**Ghost Version Support:**
- Ghost 5.0+ - Full support
- Ghost 6.0+ - Compatible (but limited analytics access)

**API Version Used:** `v5.0` (Accept-Version header)

**Important:** While Ghost 6.0 introduced native analytics, **integration API tokens do not have access to the full analytics suite**. See [Limitations](#limitations) below for details.

## Authentication Types & Capabilities

### Integration Token Authentication (Current)
**What you CAN access:**
- ✅ Basic member counts and lists
- ✅ Post metadata (including email stats when available)
- ✅ Email engagement metrics (opens, clicks)
- ✅ Tag/author statistics
- ✅ Comment counts
- ✅ Newsletter subscriber counts

**What you CANNOT access:**
- ❌ Web traffic analytics (page views, sources, devices)
- ❌ Real-time visitor data
- ❌ Detailed engagement analytics from Ghost Analytics
- ❌ Member behavior analytics beyond email
- ❌ Advanced stats endpoints (`/stats/*`)

### User Authentication (Not Recommended for Automation)
**Full access** to all analytics features, but requires:
- Email/password login
- Session management
- 2FA support
- Not suitable for programmatic access

### Tinybird Integration (Advanced)
For self-hosted Ghost, you can configure Tinybird directly for analytics:
- Requires separate Tinybird account
- Can query analytics data via Tinybird API
- See Ghost's [Tinybird integration docs](https://ghost.org/integrations/tinybird)

## Available Analytics (Integration Token)

### Subscriber Metrics

#### Total Subscriber Count

```bash
curl "${GHOST_URL}/ghost/api/admin/members/stats/count/" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

Returns:
```json
{
  "data": {
    "total": 1234,
    "paid": 56,
    "free": 1178,
    "comped": 0
  }
}
```

**Note:** This endpoint is available but may return permissions error with some integration tokens.

#### New Subscribers (Time Period)

```bash
# Subscribers added in last 30 days
THIRTY_DAYS_AGO=$(date -u -v-30d '+%Y-%m-%dT%H:%M:%S.000Z')

curl "${GHOST_URL}/ghost/api/admin/members/?filter=created_at:>'${THIRTY_DAYS_AGO}'&limit=all" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq '.members | length'
```

#### Recent Subscribers

```bash
curl "${GHOST_URL}/ghost/api/admin/members/?order=created_at%20desc&limit=10" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

### Email Performance Metrics

**Available for posts that were sent as newsletters:**

```bash
# Get post with email stats
curl "${GHOST_URL}/ghost/api/admin/posts/${POST_ID}/?include=email" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

Returns email engagement data:
```json
{
  "posts": [{
    "email": {
      "email_count": 12,
      "delivered_count": 12,
      "opened_count": 5,
      "failed_count": 0,
      "subject": "Post Title",
      "status": "submitted"
    }
  }]
}
```

**Metrics available:**
- `email_count` - Total emails sent
- `delivered_count` - Successfully delivered
- `opened_count` - Unique opens
- `failed_count` - Delivery failures

**To calculate open rate:**
```bash
curl "${GHOST_URL}/ghost/api/admin/posts/${POST_ID}/?include=email" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq '.posts[0].email | {
    sent: .email_count,
    opened: .opened_count,
    open_rate: ((.opened_count / .email_count) * 100 | round)
  }'
```

### Content Engagement Proxies

Since direct view counts aren't available, use these engagement indicators:

#### Posts by Email Opens

```bash
curl "${GHOST_URL}/ghost/api/admin/posts/?filter=status:published&limit=50&include=email" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq '[.posts[] | select(.email != null) | {
    title: .title,
    opened: .email.opened_count,
    sent: .email.email_count,
    open_rate: ((.email.opened_count / .email.email_count) * 100 | round)
  }] | sort_by(.opened) | reverse | .[0:10]'
```

#### Posts by Click Count

```bash
curl "${GHOST_URL}/ghost/api/admin/posts/?limit=50&include=count.clicks" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq '.posts | sort_by(.count.clicks) | reverse | .[0:10] | .[] | {
    title: .title,
    clicks: .count.clicks
  }'
```

### Tag/Topic Performance

```bash
# Get tag usage counts
curl "${GHOST_URL}/ghost/api/admin/tags/?limit=all&include=count.posts" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq '.tags | sort_by(.count.posts) | reverse'
```

Returns tags sorted by number of posts.

#### Popular Tags (Last 6 Months)

```bash
# Get posts from last 6 months
SIX_MONTHS_AGO=$(date -u -v-6m '+%Y-%m-%dT%H:%M:%S.000Z')

curl "${GHOST_URL}/ghost/api/admin/posts/?filter=published_at:>'${SIX_MONTHS_AGO}'&include=tags&limit=all" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq '[.posts[].tags[].name] | group_by(.) | map({tag: .[0], count: length}) | sort_by(.count) | reverse'
```

### Member Activity

#### Active Members (Recent Logins)

```bash
# Members who logged in recently
LAST_WEEK=$(date -u -v-7d '+%Y-%m-%dT%H:%M:%S.000Z')

curl "${GHOST_URL}/ghost/api/admin/members/?filter=last_seen_at:>'${LAST_WEEK}'&limit=all" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq '.members | length'
```

#### Paid vs Free Distribution

```bash
curl "${GHOST_URL}/ghost/api/admin/members/stats/count/" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq '.data | {
    total: .total,
    paid_percent: ((.paid / .total) * 100 | round),
    free_percent: ((.free / .total) * 100 | round)
  }'
```

## Newsletter Performance

### Newsletter Stats

```bash
# Get newsletter info including subscriber counts
curl "${GHOST_URL}/ghost/api/admin/newsletters/" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

Returns:
```json
{
  "newsletters": [{
    "name": "Newsletter Name",
    "slug": "newsletter-slug",
    "sender_email": "sender@example.com",
    "status": "active",
    "subscribe_on_signup": true
  }]
}
```

## Content Insights

### Publishing Frequency

```bash
# Posts per month (last 6 months)
for i in {0..5}; do
  START=$(date -u -v-${i}m -v1d '+%Y-%m-01T00:00:00.000Z')
  END=$(date -u -v-${i}m -v+1m -v1d '+%Y-%m-01T00:00:00.000Z')
  
  COUNT=$(curl -s "${GHOST_URL}/ghost/api/admin/posts/?filter=published_at:>'${START}'+published_at:<'${END}'" \
    -H "Authorization: Ghost ${GHOST_KEY}" | \
    jq '.posts | length')
  
  MONTH=$(date -v-${i}m '+%B %Y')
  echo "${MONTH}: ${COUNT} posts"
done
```

### Member-Only Content Check

```bash
# Last subscriber-exclusive post
curl "${GHOST_URL}/ghost/api/admin/posts/?filter=visibility:paid&order=published_at%20desc&limit=1" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

Returns most recent paid-members-only post.

### Content by Author

```bash
# Posts by author in last month
LAST_MONTH=$(date -u -v-30d '+%Y-%m-%dT%H:%M:%S.000Z')

curl "${GHOST_URL}/ghost/api/admin/posts/?filter=published_at:>'${LAST_MONTH}'&include=authors&limit=all" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq '[.posts[].authors[0].name] | group_by(.) | map({author: .[0], posts: length}) | sort_by(.posts) | reverse'
```

## Time-Based Queries

### Posts This Week

```bash
WEEK_START=$(date -u -v-mon '+%Y-%m-%dT00:00:00.000Z')

curl "${GHOST_URL}/ghost/api/admin/posts/?filter=published_at:>'${WEEK_START}'&limit=all" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

### Posts Today

```bash
TODAY=$(date -u -v '+%Y-%m-%dT00:00:00.000Z')

curl "${GHOST_URL}/ghost/api/admin/posts/?filter=published_at:>'${TODAY}'&limit=all" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

## Common Analytics Queries

### "How many new subscribers this month?"

```bash
MONTH_START=$(date -u -v1d '+%Y-%m-01T00:00:00.000Z')

curl "${GHOST_URL}/ghost/api/admin/members/?filter=created_at:>'${MONTH_START}'&limit=all" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq '.members | length'
```

### "What tags have been most popular in the past 6 months?"

See "Popular Tags (Last 6 Months)" above.

### "What was my most popular post by email opens?"

```bash
curl "${GHOST_URL}/ghost/api/admin/posts/?filter=status:published&limit=all&include=email" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq '[.posts[] | select(.email != null)] | sort_by(.email.opened_count) | reverse | .[0] | {
    title: .title,
    published_at: .published_at,
    sent: .email.email_count,
    opened: .email.opened_count,
    open_rate: ((.email.opened_count / .email.email_count) * 100 | round)
  }'
```

### "When was my last subscriber-exclusive post?"

```bash
curl "${GHOST_URL}/ghost/api/admin/posts/?filter=visibility:paid&order=published_at%20desc&limit=1" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq '.posts[0] | {
    title: .title,
    published_at: .published_at,
    days_ago: ((now - (.published_at | fromdateiso8601)) / 86400 | floor)
  }'
```

## Data Export

### Export All Subscribers

```bash
curl "${GHOST_URL}/ghost/api/admin/members/?limit=all" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq -r '.members[] | [.email, .name, .created_at, .status] | @csv' > members.csv
```

### Export Post Metrics

```bash
curl "${GHOST_URL}/ghost/api/admin/posts/?limit=all&include=tags,authors,email" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq -r '.posts[] | [
    .title,
    .published_at,
    (.tags | map(.name) | join(";")),
    (.email.email_count // 0),
    (.email.opened_count // 0),
    (if .email then ((.email.opened_count / .email.email_count) * 100 | round) else 0 end)
  ] | @csv' > posts.csv
```

## Limitations

### Ghost 6.0 Analytics Not Available via API Token

Ghost 6.0 introduced a comprehensive native analytics suite with:
- Real-time traffic monitoring
- Audience filtering (public/free/paid)
- Source tracking
- Device/browser analytics
- Content performance metrics

**However:** These features are **NOT accessible via integration API tokens**.

**Error when attempting to access:**
```bash
curl "${GHOST_URL}/ghost/api/admin/stats/" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

Returns:
```json
{
  "errors": [{
    "message": "API tokens do not have permission to access this endpoint",
    "type": "NoPermissionError"
  }]
}
```

### What Analytics ARE Available

With integration tokens, you can access:
- ✅ Email engagement (opens, clicks, delivery status)
- ✅ Member counts and growth
- ✅ Tag/author usage statistics
- ✅ Newsletter subscriber counts
- ✅ Publishing frequency metrics

### Accessing Full Ghost Analytics

**Option 1: Ghost Admin Web Interface**
- Log into your Ghost admin panel
- Navigate to Analytics section
- View all traffic, engagement, and member data
- Export reports manually

**Option 2: User Authentication (Advanced)**
- Use email/password login via session API
- Requires 2FA support
- Not recommended for automation
- See Ghost's [user authentication docs](https://ghost.org/docs/admin-api/#user-authentication)

**Option 3: Tinybird (Self-Hosted Only)**
If you're self-hosting Ghost:
- Configure Tinybird integration
- Query analytics via Tinybird API directly
- Requires separate Tinybird account
- See [Ghost's Tinybird integration guide](https://ghost.org/integrations/tinybird)

**Option 4: Third-Party Analytics**
Integrate external analytics tools:
- Google Analytics
- Plausible Analytics
- Fathom Analytics
- Custom tracking with webhooks

### API Version Notes

**Current API Version:** `v5.0`
- Used in all skill requests via `Accept-Version` header
- Fully compatible with Ghost 5.x and 6.x
- Some Ghost 6.0 features may not be exposed in v5.0 API

**Future:** Ghost may introduce `v6.0` API with:
- Improved analytics access
- New endpoints
- Enhanced authentication options

Monitor [Ghost's API changelog](https://ghost.org/docs/faq/api-versioning/) for updates.

## Best Practices

- **Use email metrics** - Most reliable engagement indicator available
- **Cache results** - Analytics queries can be resource-intensive
- **Batch requests** - Get all data in one call when possible
- **Use time filters** - Narrow queries to relevant time periods
- **Export periodically** - Keep historical data for trend analysis
- **Combine metrics** - Look at multiple signals for full picture
- **Consider external tools** - For traffic analytics, use Google Analytics or similar

## Troubleshooting

### "NoPermissionError" on stats endpoints

This is expected with integration tokens. Stats endpoints require user authentication.

**Solution:** Access analytics via Ghost Admin web interface, or use email engagement metrics as proxy.

### "UPDATE_CLIENT" error

Your API version (`v5.0`) is behind Ghost's current version.

**Solution:** This is informational. Ghost 6.x is backwards compatible with v5.0 API. No action needed unless you want to upgrade to a future v6.0 API when available.

### Missing email metrics on posts

Email metrics only appear on posts that were sent as newsletters.

**Check:**
- Post must be published
- Post must have been sent to newsletter subscribers
- Include `?include=email` in your request

### references/api-reference.md

# Ghost Admin API Reference

Condensed API endpoint reference for quick lookups with security classifications.

## ⚠️ Security & Operation Classification

### Operation Summary

| Resource | Read-Only | Destructive | Public Risk |
|----------|-----------|-------------|-------------|
| **Posts** | List (GET), Get (GET) | Create (POST), Update (PUT), Delete (DELETE) | ⚠️ Publishing makes content public |
| **Pages** | List (GET), Get (GET) | Create (POST), Update (PUT), Delete (DELETE) | ⚠️ Publishing makes content public |
| **Tags** | List (GET), Get (GET) | Create (POST), Update (PUT), Delete (DELETE) | Affects post organization |
| **Users** | List (GET), Get (GET) | Invite (POST), Update (PUT), Delete (DELETE) | Modifies site access |
| **Members** | List (GET), Get (GET), Stats (GET) | Create (POST), Update (PUT), Delete (DELETE) | Affects subscriptions |
| **Tiers** | List (GET), Get (GET) | Create (POST), Update (PUT), Archive (DELETE) | Affects pricing/access |
| **Newsletters** | List (GET), Get (GET) | Create (POST), Update (PUT), Delete (DELETE) | Affects email campaigns |
| **Comments** | List (GET), Get (GET) | Reply (POST), Moderate (PUT), Delete (DELETE) | Public interaction |
| **Images** | - | Upload (POST) | Uses storage quota |
| **Site/Settings** | Get (GET) | Update (PUT) | Changes site config |
| **Webhooks** | List (GET) | Create (POST), Update (PUT), Delete (DELETE) | External integrations |

**Total:** ~45 operations (15 read-only, 30 destructive)

### ✅ Read-Only Operations (Safe)

These operations **do not modify** your Ghost site:
- All **GET** requests
- Listing posts, pages, tags, members, tiers, newsletters, comments, users
- Viewing site configuration
- Checking member stats and analytics

**Safe to run anytime** - no risk of data modification or publication.

### ⚠️ Destructive Operations (Caution Required)

These operations **modify or delete** data:

**Content Management:**
- **POST /posts/** - Create draft post
- **PUT /posts/:id/** - Update post (can publish if status changed!)
- **DELETE /posts/:id/** - Delete post permanently
- **POST /pages/** - Create page
- **PUT /pages/:id/** - Update page (can publish!)
- **DELETE /pages/:id/** - Delete page permanently

**🚨 CRITICAL:** Setting `status: "published"` makes content **immediately public**

**Organization:**
- **POST /tags/** - Create tag
- **PUT /tags/:id/** - Update tag
- **DELETE /tags/:id/** - Delete tag (affects all tagged posts)

**Members & Subscriptions:**
- **POST /members/** - Add member
- **PUT /members/:id/** - Update member (can change subscription status)
- **DELETE /members/:id/** - Delete member permanently
- **POST /tiers/** - Create pricing tier
- **PUT /tiers/:id/** - Update tier pricing/benefits
- **DELETE /tiers/:id/** - Archive tier

**Communication:**
- **POST /newsletters/** - Create newsletter
- **PUT /newsletters/:id/** - Update newsletter settings
- **DELETE /newsletters/:id/** - Delete newsletter
- **POST /comments/** - Reply to comment (public)
- **PUT /comments/:id/** - Approve/reject comment (affects visibility)
- **DELETE /comments/:id/** - Delete comment permanently

**Site Administration:**
- **POST /users/** - Invite user (sends email)
- **PUT /users/:id/** - Update user permissions
- **DELETE /users/:id/** - Delete user
- **POST /images/upload/** - Upload image (uses storage)
- **PUT /settings/** - Change site settings
- **POST /webhooks/** - Create webhook integration

### Recovery & Undo Guide

| Operation | Undo Method | Permanent? |
|-----------|-------------|------------|
| Create post/page | Delete it | No (can delete) |
| Publish post/page | Set status to 'draft' | Content was public temporarily |
| Update post/page | Update again with old values | No version history |
| Delete post/page | **Cannot undo** | ✅ Yes - permanent |
| Create tag | Delete tag | No (safe to delete if unused) |
| Update tag | Update with old values | Affects all tagged posts |
| Delete tag | **Cannot undo** | ✅ Yes - permanent |
| Create member | Delete member | No (data kept for compliance) |
| Update member subscription | Update again | Billing may have been affected |
| Delete member | **Cannot easily undo** | Subscription data lost |
| Create tier | Archive tier | No (can unarchive) |
| Update tier pricing | Update again | Active subscriptions affected |
| Create comment reply | Delete it | Reply was public temporarily |
| Approve comment | Reject it | Comment was public temporarily |
| Delete comment | **Cannot undo** | ✅ Yes - permanent |
| Upload image | Delete file manually | Uses storage quota |
| Invite user | Revoke invitation/delete user | Invitation email sent |
| Delete user | **Cannot undo** | ✅ Yes - user access removed |

**⚠️ No version history** - Ghost does not keep revision history for most content. Always save important data before modifying.

### Security Best Practices

**Before ANY destructive operation:**

1. **Review what will change** - Read current state with GET request first
2. **Check for public risk** - Will this publish content? Affect members?
3. **Test on staging** - Use a test Ghost site when possible
4. **Save current state** - Keep a copy if you might need to revert
5. **Start with drafts** - Create content as drafts, review, then publish
6. **Verify results** - Check the response and verify with another GET

**Safe Workflow Example:**

```bash
# 1. Get current post state
curl -s "${GHOST_URL}/ghost/api/admin/posts/${POST_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  | jq '.' > post-before.json

# 2. Review what you're about to change
echo "Current status: $(jq -r '.posts[0].status' post-before.json)"
echo "Will change to: published"

# 3. Make the change
curl -X PUT "${GHOST_URL}/ghost/api/admin/posts/${POST_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{"posts": [{"status": "published"}]}'

# 4. Verify the change
curl -s "${GHOST_URL}/ghost/api/admin/posts/${POST_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  | jq '.posts[0].status'

# 5. Revert if needed (within seconds)
curl -X PUT "${GHOST_URL}/ghost/api/admin/posts/${POST_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d @post-before.json
```

**For publish operations:**
- **Always review content first** - typos, formatting, links
- **Check featured image** - is it set correctly?
- **Verify tags** - are they correct for SEO/organization?
- **Test links** - do all URLs work?
- **Consider scheduling** - use `status: "scheduled"` + `published_at` for review time

**Rate limiting awareness:**
- 500 requests/hour per integration
- Batch operations count as multiple requests
- Monitor `X-RateLimit-Remaining` header

**Key rotation:**
- Create new integration every 90 days
- Revoke old integrations immediately
- Never commit keys to version control

---

## Authentication

All requests require:
```bash
Authorization: Ghost ${ADMIN_API_KEY}
Content-Type: application/json
```

Base URL: `${GHOST_URL}/ghost/api/admin/`

## API Version

Current: **v5.0**

Include in request:
```bash
Accept-Version: v5.0
```

(Optional, defaults to latest)

## Posts

| Endpoint | Method | Type | Description |
|----------|--------|------|-------------|
| `/posts/` | GET | ✅ Safe | List all posts |
| `/posts/${id}/` | GET | ✅ Safe | Get single post |
| `/posts/` | POST | ⚠️ Destructive | Create post (draft by default) |
| `/posts/${id}/` | PUT | ⚠️ Destructive | Update post (can publish!) |
| `/posts/${id}/` | DELETE | 🚨 Permanent | Delete post permanently |

**🚨 PUBLISHING RISK:** Setting `status: "published"` in POST or PUT makes content **immediately public**.

**Query params:**
- `limit` - Number of posts (default 15, max 100, 'all' for unlimited)
- `page` - Page number for pagination
- `filter` - NQL filter string
- `order` - Sort order (e.g., `published_at desc`)
- `include` - Related data (tags, authors, count.comments)

**Common filters:**
- `status:draft` - Draft posts only
- `status:published` - Published only
- `status:scheduled` - Scheduled only
- `tag:slug` - Posts with specific tag
- `title:~'keyword'` - Title contains keyword
- `published_at:>'2026-01-01'` - Published after date

## Pages

| Endpoint | Method | Type | Description |
|----------|--------|------|-------------|
| `/pages/` | GET | ✅ Safe | List all pages |
| `/pages/${id}/` | GET | ✅ Safe | Get single page |
| `/pages/` | POST | ⚠️ Destructive | Create page (draft by default) |
| `/pages/${id}/` | PUT | ⚠️ Destructive | Update page (can publish!) |
| `/pages/${id}/` | DELETE | 🚨 Permanent | Delete page permanently |

**🚨 PUBLISHING RISK:** Setting `status: "published"` makes pages **immediately public**.

Same query params as posts.

## Tags

| Endpoint | Method | Type | Description |
|----------|--------|------|-------------|
| `/tags/` | GET | ✅ Safe | List all tags |
| `/tags/${id}/` | GET | ✅ Safe | Get single tag |
| `/tags/` | POST | ⚠️ Destructive | Create tag |
| `/tags/${id}/` | PUT | ⚠️ Destructive | Update tag (affects all tagged posts) |
| `/tags/${id}/` | DELETE | 🚨 Permanent | Delete tag (removes from all posts) |

**Include options:**
- `count.posts` - Number of posts with tag

## Authors/Users

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/users/` | GET | List users |
| `/users/${id}/` | GET | Get user |
| `/users/` | POST | Create user (invite) |
| `/users/${id}/` | PUT | Update user |
| `/users/${id}/` | DELETE | Delete user |

**Include options:**
- `count.posts` - Number of posts by author

## Members

| Endpoint | Method | Type | Description |
|----------|--------|------|-------------|
| `/members/` | GET | ✅ Safe | List members |
| `/members/${id}/` | GET | ✅ Safe | Get member |
| `/members/` | POST | ⚠️ Destructive | Create member (may send email) |
| `/members/${id}/` | PUT | ⚠️ Destructive | Update member (can change subscription!) |
| `/members/${id}/` | DELETE | 🚨 Permanent | Delete member (subscription data lost) |

**Query params:**
- `search` - Search name/email
- `filter` - NQL filter (e.g., `status:paid`)
- `include` - Related data (newsletters, subscriptions)

**Common filters:**
- `status:free` - Free members
- `status:paid` - Paid members
- `status:comped` - Comped members
- `created_at:>'2026-01-01'` - Joined after date
- `label:vip` - Members with label

## Member Stats

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/members/stats/count/` | GET | Total member counts |
| `/members/stats/mrr/` | GET | Monthly recurring revenue |

## Tiers

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/tiers/` | GET | List subscription tiers |
| `/tiers/${id}/` | GET | Get tier |
| `/tiers/` | POST | Create tier |
| `/tiers/${id}/` | PUT | Update tier |
| `/tiers/${id}/` | DELETE | Delete tier (archive) |

## Newsletters

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/newsletters/` | GET | List newsletters |
| `/newsletters/${id}/` | GET | Get newsletter |
| `/newsletters/` | POST | Create newsletter |
| `/newsletters/${id}/` | PUT | Update newsletter |
| `/newsletters/${id}/` | DELETE | Delete newsletter |

## Comments (if enabled)

| Endpoint | Method | Type | Description |
|----------|--------|------|-------------|
| `/comments/` | GET | ✅ Safe | List comments |
| `/comments/${id}/` | GET | ✅ Safe | Get comment |
| `/comments/` | POST | ⚠️ Destructive | Create comment reply (public) |
| `/comments/${id}/` | PUT | ⚠️ Destructive | Update comment status (approve/reject, affects visibility) |
| `/comments/${id}/` | DELETE | 🚨 Permanent | Delete comment permanently |

**Query params:**
- `filter` - NQL filter (e.g., `post_id:'${post_id}'`)
- `include` - Related data (post, member)

**Common filters:**
- `status:published` - Approved comments
- `status:pending` - Awaiting moderation
- `post_id:'${id}'` - Comments on specific post

## Images

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/images/upload/` | POST | Upload image |

**Request:**
```bash
curl -X POST "${GHOST_URL}/ghost/api/admin/images/upload/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -F "file=@image.jpg" \
  -F "purpose=image" \
  -F "ref=post_id_here"
```

Returns image URL.

## Site

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/site/` | GET | Get site configuration |

Returns:
- Title, description
- URL, timezone
- Version info
- Feature flags

## Settings

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/settings/` | GET | Get all settings |
| `/settings/` | PUT | Update settings |

**Note:** Most settings managed via Ghost Admin UI, not API.

## Webhooks

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/webhooks/` | GET | List webhooks |
| `/webhooks/` | POST | Create webhook |
| `/webhooks/${id}/` | PUT | Update webhook |
| `/webhooks/${id}/` | DELETE | Delete webhook |

**Webhook events:**
- `site.changed`
- `post.added`, `post.deleted`, `post.edited`, `post.published`, `post.unpublished`, `post.scheduled`
- `page.added`, `page.deleted`, `page.edited`, `page.published`, `page.unpublished`, `page.scheduled`
- `tag.added`, `tag.deleted`, `tag.edited`
- `member.added`, `member.deleted`, `member.edited`
- `member.subscription.added`, `member.subscription.deleted`, `member.subscription.updated`

## Theme Management

| Endpoint | Method | Description | Safety |
|----------|--------|-------------|--------|
| `/themes/` | GET | List installed themes | ✅ Safe |
| `/themes/upload/` | POST | Upload theme ZIP | ⚠️ Destructive |
| `/themes/${name}/activate/` | PUT | Activate theme | ⚠️ Destructive |
| `/themes/${name}/download/` | GET | Download theme ZIP | ✅ Safe |
| `/themes/${name}/` | DELETE | Delete theme | ⚠️ Destructive |

**Upload parameters:**
- `file` - Theme ZIP file (multipart/form-data)
- `activate` - Optional: activate after upload (true/false)

**Notes:**
- Themes control site appearance - activation is **immediate and public**
- Cannot delete active theme (switch first)
- Themes must be valid Ghost theme ZIP files
- See [references/themes.md](themes.md) for complete documentation

**CLI tool:**
```bash
# See theme-manager.js for full theme management
node theme-manager.js list
node theme-manager.js upload theme.zip --activate
node theme-manager.js activate theme-name
node theme-manager.js delete old-theme
```

## Response Format

All responses follow this structure:

**Success:**
```json
{
  "posts": [...],
  "meta": {
    "pagination": {
      "page": 1,
      "limit": 15,
      "pages": 5,
      "total": 67,
      "next": 2,
      "prev": null
    }
  }
}
```

**Error:**
```json
{
  "errors": [{
    "message": "Error message",
    "context": "Additional context",
    "type": "ValidationError",
    "details": null,
    "property": null,
    "help": "Help text",
    "code": "VALIDATION_ERROR",
    "id": "error_id"
  }]
}
```

## Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK - Success |
| 201 | Created - Resource created |
| 204 | No Content - Deleted successfully |
| 400 | Bad Request - Invalid input |
| 401 | Unauthorized - Invalid/missing API key |
| 403 | Forbidden - Insufficient permissions |
| 404 | Not Found - Resource doesn't exist |
| 422 | Unprocessable Entity - Validation failed |
| 429 | Too Many Requests - Rate limit exceeded |
| 500 | Internal Server Error - Ghost error |

## Rate Limits

- **500 requests per hour** per integration
- Headers returned:
  - `X-RateLimit-Limit: 500`
  - `X-RateLimit-Remaining: 498`
  - `X-RateLimit-Reset: 1643673600`

When rate limited (429), response includes:
```json
{
  "errors": [{
    "message": "Too many requests.",
    "type": "RateLimitError"
  }]
}
```

## NQL (Ghost Query Language)

Ghost uses NQL for filtering. Common patterns:

**Comparisons:**
- `field:value` - Equals
- `field:~'value'` - Contains (case-insensitive)
- `field:>'value'` - Greater than
- `field:<'value'` - Less than
- `field:>='value'` - Greater than or equal
- `field:<='value'` - Less than or equal

**Logical:**
- `+` - AND (e.g., `status:published+tag:news`)
- `,` - OR (e.g., `status:draft,status:scheduled`)
- `-` - NOT (e.g., `-tag:archived`)

**Grouping:**
- `(...)` - Parentheses for precedence

**Examples:**
- `status:published+tag:tutorial` - Published posts tagged "tutorial"
- `status:[draft,scheduled]` - Drafts OR scheduled
- `published_at:>'2026-01-01'+tag:~'tech'` - Published after date, tech-related
- `-status:archived+created_at:>'2025-01-01'` - Not archived, created this year

## Pagination

Large result sets are paginated:

**Request:**
```bash
curl "${GHOST_URL}/ghost/api/admin/posts/?page=2&limit=15"
```

**Response meta:**
```json
{
  "meta": {
    "pagination": {
      "page": 2,
      "limit": 15,
      "pages": 5,
      "total": 67,
      "next": 3,
      "prev": 1
    }
  }
}
```

**Get all results:**
Use `limit=all` to bypass pagination (use carefully, can be slow for large datasets).

## Content Formats

Ghost accepts HTML for post/page content:

**Field:** `html`

**Format:** Valid HTML string

**Common elements:**
- `<p>` - Paragraphs
- `<h2>`, `<h3>`, etc. - Headings
- `<ul>`, `<ol>`, `<li>` - Lists
- `<a href="">` - Links
- `<img src="" alt="">` - Images
- `<pre><code>` - Code blocks
- `<blockquote>` - Quotes

**Ghost-specific cards:**
- `<figure class="kg-card kg-image-card">` - Image cards
- `<figure class="kg-card kg-gallery-card">` - Gallery
- `<figure class="kg-card kg-bookmark-card">` - Bookmark
- `<div class="kg-card kg-button-card">` - Button

**Alternative:** Ghost also supports `mobiledoc` and `lexical` formats (advanced).

## Common Patterns

### Paginated List

```bash
page=1
while true; do
  response=$(curl -s "${GHOST_URL}/ghost/api/admin/posts/?page=${page}" \
    -H "Authorization: Ghost ${GHOST_KEY}")
  
  # Process posts
  echo "$response" | jq '.posts[]'
  
  # Check if there's a next page
  next=$(echo "$response" | jq '.meta.pagination.next')
  if [ "$next" = "null" ]; then break; fi
  
  page=$next
done
```

### Batch Update

```bash
# Get all posts with old tag
posts=$(curl -s "${GHOST_URL}/ghost/api/admin/posts/?filter=tag:old-tag&limit=all" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq -r '.posts[].id')

# Update each post
for id in $posts; do
  curl -X PUT "${GHOST_URL}/ghost/api/admin/posts/${id}/" \
    -H "Authorization: Ghost ${GHOST_KEY}" \
    -H "Content-Type: application/json" \
    -d '{
      "posts": [{
        "tags": [{"name": "new-tag"}]
      }]
    }'
done
```

### Error Handling

```bash
response=$(curl -s -w "\n%{http_code}" "${GHOST_URL}/ghost/api/admin/posts/" \
  -H "Authorization: Ghost ${GHOST_KEY}")

http_code=$(echo "$response" | tail -n1)
body=$(echo "$response" | sed '$d')

if [ "$http_code" -eq 200 ]; then
  echo "$body" | jq '.posts'
else
  echo "Error $http_code:"
  echo "$body" | jq '.errors'
fi
```

## Additional Resources

- **Official docs:** https://ghost.org/docs/admin-api/
- **API explorer:** https://ghost.org/docs/admin-api/#explorer
- **JavaScript library:** @tryghost/admin-api
- **Community:** Ghost Forum (forum.ghost.org)

### references/comments.md

# Comment Management

Reading, responding to, and moderating Ghost comments.

## Listing Comments

### All Comments

```bash
curl "${GHOST_URL}/ghost/api/admin/comments/?include=post&limit=15" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

### Pending/Unanswered Comments

```bash
curl "${GHOST_URL}/ghost/api/admin/comments/?filter=status:pending" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

### Comments by Post

```bash
curl "${GHOST_URL}/ghost/api/admin/comments/?filter=post_id:'${POST_ID}'" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

### Recent Comments

```bash
curl "${GHOST_URL}/ghost/api/admin/comments/?order=created_at%20desc&limit=10" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

## Comment Structure

Comments in the response include:

```json
{
  "comments": [{
    "id": "comment_id_here",
    "post_id": "post_id_here",
    "member_id": "member_id_here",
    "html": "<p>Comment text</p>",
    "status": "published",
    "created_at": "2026-01-31T12:00:00.000Z",
    "member": {
      "name": "Commenter Name",
      "email": "email@example.com"
    },
    "post": {
      "title": "Post Title",
      "slug": "post-slug"
    }
  }]
}
```

## Responding to Comments

### Reply to Comment

```bash
curl -X POST "${GHOST_URL}/ghost/api/admin/comments/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "comments": [{
      "post_id": "post_id_here",
      "parent_id": "parent_comment_id",
      "html": "<p>Your reply here</p>",
      "status": "published"
    }]
  }'
```

**Important:** Include `parent_id` to thread the reply under the original comment.

### As Site Owner/Admin

To reply as the site owner (you), make sure you're authenticated with an admin API key. The comment will show your name/avatar automatically.

### As Different Author

If your site has multiple authors and you want to reply as "Navi":

```bash
curl -X POST "${GHOST_URL}/ghost/api/admin/comments/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "comments": [{
      "post_id": "post_id_here",
      "parent_id": "parent_comment_id",
      "html": "<p>Reply as Navi</p>",
      "status": "published",
      "member_id": "navi_member_id"
    }]
  }'
```

**Note:** You need Navi to be a member account. For staff replies, it uses the authenticated admin user.

## Comment Moderation

### Approve Comment

```bash
curl -X PUT "${GHOST_URL}/ghost/api/admin/comments/${COMMENT_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "comments": [{
      "status": "published"
    }]
  }'
```

### Hide/Delete Comment

```bash
curl -X DELETE "${GHOST_URL}/ghost/api/admin/comments/${COMMENT_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

### Mark as Spam

```bash
curl -X PUT "${GHOST_URL}/ghost/api/admin/comments/${COMMENT_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "comments": [{
      "status": "spam"
    }]
  }'
```

## Checking for New Comments

### Comments Since Last Check

```bash
# Store last check time
LAST_CHECK="2026-01-31T10:00:00.000Z"

curl "${GHOST_URL}/ghost/api/admin/comments/?filter=created_at:>'${LAST_CHECK}'" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

### Unanswered Comments

Comments without replies (no child comments):

```bash
# This requires checking each comment's replies
# Get all comments, filter for those with no replies

curl "${GHOST_URL}/ghost/api/admin/comments/?limit=all" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq '.comments[] | select(.replies | length == 0)'
```

## Common Workflows

### Daily Comment Check

**User asks:** "Are there any comments I need to respond to?"

1. Fetch recent comments (last 24-48 hours)
2. Filter for:
   - Status: published (not spam/deleted)
   - No replies from site team
3. Group by post title
4. Present list: "Post Title - Commenter Name - Comment preview"

### Responding to Specific Comment

**User asks:** "Respond to comment #123 with [response]"

1. GET comment #123 to confirm post_id
2. POST reply with parent_id set to #123
3. Confirm reply posted successfully

### Bulk Moderation

**User asks:** "Approve all pending comments"

1. Fetch all comments with status:pending
2. For each comment:
   - Review content (optional AI check for spam)
   - PUT status:published
3. Report count approved

## Formatting Responses

Use HTML in comment replies:

**Simple text:**
```html
<p>Thanks for the comment!</p>
```

**Multi-paragraph:**
```html
<p>Great question!</p>
<p>Here's the answer...</p>
```

**With links:**
```html
<p>Check out <a href="https://example.com">this resource</a>.</p>
```

**Code snippets:**
```html
<p>Try this:</p>
<pre><code>example code here</code></pre>
```

## Notification Integration

Ghost sends email notifications for comments automatically. No API action needed.

If you want custom notifications:
- Use webhooks (comment.added, comment.published)
- Set up in Ghost Admin → Integrations → Webhooks

## Best Practices

- **Reply promptly** - Aim for <24h response time
- **Be personable** - Use commenter's name if available
- **Thread replies** - Always set parent_id for context
- **Moderate proactively** - Check for spam/inappropriate content
- **Encourage discussion** - Ask follow-up questions when appropriate
- **Link to related posts** - Direct commenters to relevant content

## Comment Settings

Comment system settings are managed in Ghost Admin:

- **Enable/disable comments** - Per post or site-wide
- **Member-only comments** - Require login to comment
- **Comment moderation** - Auto-approve or require approval

API doesn't directly control these settings; manage in Ghost Admin dashboard.

### references/content.md

# Content Management

Creating, publishing, scheduling, and managing Ghost posts and pages.

## Content Format: Lexical

**Ghost 5.0+ uses Lexical format** for all content creation and updates. Ghost's Lexical editor is built on Meta's Lexical framework (same tech powering Facebook/Instagram).

**Important:**
- Send content in `lexical` field (JSON string)
- Ghost stores it internally as mobiledoc (legacy format)
- When reading, use `?formats=html` to get rendered HTML
- HTML and mobiledoc are deprecated for write operations

## Creating Posts

### Basic Post Creation

```bash
curl -X POST "${GHOST_URL}/ghost/api/admin/posts/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [{
      "title": "Your Post Title",
      "lexical": "{\"root\":{\"children\":[{\"children\":[{\"detail\":0,\"format\":0,\"mode\":\"normal\",\"style\":\"\",\"text\":\"Your content here\",\"type\":\"extended-text\",\"version\":1}],\"direction\":\"ltr\",\"format\":\"\",\"indent\":0,\"type\":\"paragraph\",\"version\":1}],\"direction\":\"ltr\",\"format\":\"\",\"indent\":0,\"type\":\"root\",\"version\":1}}",
      "status": "draft"
    }]
  }'
```

### Lexical Structure

**Basic paragraph:**
```json
{
  "root": {
    "children": [
      {
        "children": [
          {
            "detail": 0,
            "format": 0,
            "mode": "normal",
            "style": "",
            "text": "Your paragraph text here",
            "type": "extended-text",
            "version": 1
          }
        ],
        "direction": "ltr",
        "format": "",
        "indent": 0,
        "type": "paragraph",
        "version": 1
      }
    ],
    "direction": "ltr",
    "format": "",
    "indent": 0,
    "type": "root",
    "version": 1
  }
}
```

**Heading (H2):**
```json
{
  "children": [
    {
      "detail": 0,
      "format": 1,
      "mode": "normal",
      "style": "",
      "text": "Heading Text",
      "type": "extended-text",
      "version": 1
    }
  ],
  "direction": "ltr",
  "format": "",
  "indent": 0,
  "type": "heading",
  "version": 1,
  "tag": "h2"
}
```

**Multiple paragraphs:**
```json
{
  "root": {
    "children": [
      {
        "children": [
          {
            "detail": 0,
            "format": 0,
            "mode": "normal",
            "style": "",
            "text": "First paragraph",
            "type": "extended-text",
            "version": 1
          }
        ],
        "direction": "ltr",
        "format": "",
        "indent": 0,
        "type": "paragraph",
        "version": 1
      },
      {
        "children": [
          {
            "detail": 0,
            "format": 0,
            "mode": "normal",
            "style": "",
            "text": "Second paragraph",
            "type": "extended-text",
            "version": 1
          }
        ],
        "direction": "ltr",
        "format": "",
        "indent": 0,
        "type": "paragraph",
        "version": 1
      }
    ],
    "direction": "ltr",
    "format": "",
    "indent": 0,
    "type": "root",
    "version": 1
  }
}
```

**Text formatting:**
- `"format": 0` - Normal text
- `"format": 1` - Bold
- `"format": 2` - Italic
- `"format": 3` - Bold + Italic

**Heading tags:**
- `"tag": "h1"` - H1 heading
- `"tag": "h2"` - H2 heading  
- `"tag": "h3"` - H3 heading
- `"tag": "h4"` - H4 heading

### Post with Full Metadata

```bash
curl -X POST "${GHOST_URL}/ghost/api/admin/posts/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [{
      "title": "Complete Post Example",
      "lexical": "{\"root\":{\"children\":[{\"children\":[{\"detail\":0,\"format\":0,\"mode\":\"normal\",\"style\":\"\",\"text\":\"Full post content with formatting\",\"type\":\"extended-text\",\"version\":1}],\"direction\":\"ltr\",\"format\":\"\",\"indent\":0,\"type\":\"paragraph\",\"version\":1}],\"direction\":\"ltr\",\"format\":\"\",\"indent\":0,\"type\":\"root\",\"version\":1}}",
      "status": "draft",
      "tags": [
        {"name": "Technology"},
        {"name": "Tutorial"}
      ],
      "authors": [
        {"email": "navi@chrisgiddings.net"}
      ],
      "feature_image": "https://example.com/image.jpg",
      "featured": false,
      "meta_title": "SEO Title",
      "meta_description": "SEO description",
      "og_title": "Social Media Title",
      "og_description": "Social media description"
    }]
  }'
```

## Publishing & Scheduling

### Publish Immediately

```bash
curl -X PUT "${GHOST_URL}/ghost/api/admin/posts/${POST_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [{
      "status": "published",
      "published_at": null
    }]
  }'
```

`published_at: null` means "publish now"

### Schedule for Future

```bash
curl -X PUT "${GHOST_URL}/ghost/api/admin/posts/${POST_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [{
      "status": "scheduled",
      "published_at": "2026-02-10T09:00:00.000Z"
    }]
  }'
```

**Date format:** ISO 8601 with timezone (UTC)

## Updating Posts

### Update Content (Lexical)

```bash
curl -X PUT "${GHOST_URL}/ghost/api/admin/posts/${POST_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [{
      "lexical": "{\"root\":{\"children\":[{\"children\":[{\"detail\":0,\"format\":0,\"mode\":\"normal\",\"style\":\"\",\"text\":\"Updated content\",\"type\":\"extended-text\",\"version\":1}],\"direction\":\"ltr\",\"format\":\"\",\"indent\":0,\"type\":\"paragraph\",\"version\":1}],\"direction\":\"ltr\",\"format\":\"\",\"indent\":0,\"type\":\"root\",\"version\":1}}",
      "updated_at": "2026-01-31T12:00:00.000Z"
    }]
  }'
```

**Important:** Include `updated_at` from the original post to prevent conflicts.

### Update Tags

```bash
curl -X PUT "${GHOST_URL}/ghost/api/admin/posts/${POST_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [{
      "tags": [
        {"name": "New Tag"},
        {"name": "Another Tag"}
      ]
    }]
  }'
```

Tags are **replaced**, not appended. Include existing tags to keep them.

## Listing Posts

### Get All Posts

```bash
curl "${GHOST_URL}/ghost/api/admin/posts/?limit=15&include=authors,tags" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

### Get Post with HTML Output

```bash
curl "${GHOST_URL}/ghost/api/admin/posts/${POST_ID}/?formats=html" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

Returns rendered HTML in the `html` field for display purposes.

### Filter by Status

**Drafts only:**
```bash
curl "${GHOST_URL}/ghost/api/admin/posts/?filter=status:draft" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

**Published only:**
```bash
curl "${GHOST_URL}/ghost/api/admin/posts/?filter=status:published" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

**Scheduled only:**
```bash
curl "${GHOST_URL}/ghost/api/admin/posts/?filter=status:scheduled" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

### Search Posts

```bash
curl "${GHOST_URL}/ghost/api/admin/posts/?filter=title:~'keyword'" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

The `~` operator means "contains"

### Recent Posts

```bash
curl "${GHOST_URL}/ghost/api/admin/posts/?order=published_at%20desc&limit=5" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

## Member-Exclusive Content

### Set Visibility Tier

```bash
curl -X POST "${GHOST_URL}/ghost/api/admin/posts/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [{
      "title": "Premium Content",
      "lexical": "{\"root\":{\"children\":[{\"children\":[{\"detail\":0,\"format\":0,\"mode\":\"normal\",\"style\":\"\",\"text\":\"Exclusive content\",\"type\":\"extended-text\",\"version\":1}],\"direction\":\"ltr\",\"format\":\"\",\"indent\":0,\"type\":\"paragraph\",\"version\":1}],\"direction\":\"ltr\",\"format\":\"\",\"indent\":0,\"type\":\"root\",\"version\":1}}",
      "visibility": "paid",
      "tiers": [
        {"id": "tier_id_here"}
      ]
    }]
  }'
```

**Visibility options:**
- `public` - Everyone (default)
- `members` - All logged-in members
- `paid` - Paid members only
- `tiers` - Specific tiers (requires `tiers` array)

### Find Tier IDs

```bash
curl "${GHOST_URL}/ghost/api/admin/tiers/" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

## Tags

### Create New Tag

```bash
curl -X POST "${GHOST_URL}/ghost/api/admin/tags/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "tags": [{
      "name": "New Tag",
      "slug": "new-tag",
      "description": "Tag description"
    }]
  }'
```

### List All Tags

```bash
curl "${GHOST_URL}/ghost/api/admin/tags/?limit=all" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

## Pages vs Posts

**Posts** appear in RSS feed, blog index, are dated.
**Pages** are standalone (About, Contact, etc.)

Create pages the same way as posts, but use `/pages/` endpoint:

```bash
curl -X POST "${GHOST_URL}/ghost/api/admin/pages/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "pages": [{
      "title": "About Page",
      "lexical": "{\"root\":{\"children\":[{\"children\":[{\"detail\":0,\"format\":0,\"mode\":\"normal\",\"style\":\"\",\"text\":\"About content\",\"type\":\"extended-text\",\"version\":1}],\"direction\":\"ltr\",\"format\":\"\",\"indent\":0,\"type\":\"paragraph\",\"version\":1}],\"direction\":\"ltr\",\"format\":\"\",\"indent\":0,\"type\":\"root\",\"version\":1}}",
      "status": "published"
    }]
  }'
```

## Helper: Building Lexical from Text

**Simple helper to convert plain text paragraphs to Lexical:**

```javascript
function textToLexical(text) {
  const paragraphs = text.split('\n\n').filter(p => p.trim());
  
  const children = paragraphs.map(para => ({
    children: [{
      detail: 0,
      format: 0,
      mode: "normal",
      style: "",
      text: para.trim(),
      type: "extended-text",
      version: 1
    }],
    direction: "ltr",
    format: "",
    indent: 0,
    type: "paragraph",
    version: 1
  }));
  
  return JSON.stringify({
    root: {
      children,
      direction: "ltr",
      format: "",
      indent: 0,
      type: "root",
      version: 1
    }
  });
}

// Usage:
const lexicalContent = textToLexical("First paragraph.\n\nSecond paragraph.");
```

## Common Workflows

### Draft from Notion → Ghost

1. Content drafted collaboratively in Notion
2. Export Notion page as HTML or Markdown
3. Convert to Lexical format
4. POST to Ghost as draft
5. Review in Ghost admin
6. Publish or schedule

### Weekly Series (Automated)

1. Generate content based on weekly topics/discussions
2. Convert to Lexical format
3. Set author to "Navi" (find author by email)
4. Apply consistent tags (e.g., "Weekly Series")
5. Schedule for consistent day/time (e.g., Monday 9am)
6. POST with `status: scheduled`

### Bulk Tag Update

1. List posts with filter
2. For each post, GET current tags
3. Append new tag to existing list
4. PUT updated tags back

## Best Practices

- **Use Lexical format** for all create/update operations (Ghost 5.0+)
- **Always include `updated_at`** when updating posts (prevents conflicts)
- **Use slugs for URLs** - Auto-generated from title, but can override
- **Feature images** - Use HTTPS URLs, ideally on your domain or CDN
- **SEO metadata** - Set `meta_title`, `meta_description`, `og_title`, `og_description`
- **Tags are lowercase** - Ghost auto-lowercases tag names
- **Test in draft first** - Create as draft, review in admin, then publish
- **Read with `?formats=html`** - Get rendered HTML for display/reading
- **Write with `lexical`** - Ghost converts internally to mobiledoc

### references/lexical-cards.md

# Lexical Card Types Reference

**Complete Ghost Lexical card documentation extracted from real Ghost content.**

This is likely the most comprehensive public documentation of Ghost's Lexical card types, focused specifically on Ghost CMS implementations rather than the underlying Lexical framework. All structures verified from actual Ghost posts via the Admin API.

**What's Documented:**
- 23 Ghost-specific card types with complete JSON structures
- Required and optional fields for each card
- Usage examples and best practices
- Member visibility and content personalization
- oEmbed metadata structures for embeds

**What's NOT Here:**
- Underlying Lexical framework internals
- Ghost theme rendering details
- Editor UI implementation details

For Ghost Admin API integration, this documentation provides everything needed to programmatically create any content type Ghost supports.

---

## Quick Navigation

**By Category:**
- [Text Content](#text-content) - Paragraphs, Headings, Markdown
- [Media Cards](#media-cards) - Images, Galleries, Bookmarks
- [Media Upload Cards](#media-upload-cards) - Video, Audio, File uploads
- [Layout Cards](#layout-cards) - Callouts, Dividers
- [Interactive Content Cards](#interactive-content-cards) - Buttons, Toggles
- [Newsletter/Email Cards](#newsletteremail-cards) - Signup forms
- [Advanced Content Cards](#advanced-content-cards) - Products, Headers, Call-to-Action
- [Developer Content Cards](#developer-content-cards) - HTML, Paywall
- [Third-Party Embeds](#third-party-embeds) - YouTube, Spotify, Twitter, etc.

**Reference:**
- [Updated Card Type Index](#updated-card-type-index) - All 23 documented cards
- [Tips & Best Practices](#tips--best-practices)
- [Converting HTML to Lexical](#converting-html-to-lexical)

**Extraction Source:** Real Ghost post analyzed via Admin API (`?formats=lexical`)  
**Last Updated:** February 10, 2026  
**Card Coverage:** 23 types (complete Ghost editor feature set)

---

## Text Content

### Paragraph
```json
{
  "children": [
    {
      "detail": 0,
      "format": 0,
      "mode": "normal",
      "style": "",
      "text": "Paragraph text here",
      "type": "extended-text",
      "version": 1
    }
  ],
  "direction": "ltr",
  "format": "",
  "indent": 0,
  "type": "paragraph",
  "version": 1
}
```

### Heading
```json
{
  "children": [
    {
      "detail": 0,
      "format": 1,
      "mode": "normal",
      "style": "",
      "text": "Heading Text",
      "type": "extended-text",
      "version": 1
    }
  ],
  "direction": "ltr",
  "format": "",
  "indent": 0,
  "type": "extended-heading",
  "version": 1,
  "tag": "h2"
}
```

**Tag options:** `h1`, `h2`, `h3`, `h4`, `h5`, `h6`

**Format codes:**
- `0` - Normal
- `1` - Bold
- `2` - Italic
- `3` - Bold + Italic

## Media Cards

### Image Card
```json
{
  "type": "image",
  "version": 1,
  "src": "https://example.com/image.jpg",
  "width": 1024,
  "height": 768,
  "title": "",
  "alt": "Alt text",
  "caption": "Image caption",
  "cardWidth": "regular",
  "href": ""
}
```

**Card width options:**
- `"regular"` - Standard width
- `"wide"` - Wide layout
- `"full"` - Full width

### Gallery Card
```json
{
  "type": "gallery",
  "version": 1,
  "images": [
    {
      "row": 0,
      "src": "https://example.com/image1.jpg",
      "width": 1024,
      "height": 768,
      "fileName": "image1.jpg"
    },
    {
      "row": 0,
      "src": "https://example.com/image2.jpg",
      "width": 1024,
      "height": 768,
      "fileName": "image2.jpg"
    },
    {
      "row": 1,
      "src": "https://example.com/image3.jpg",
      "width": 1024,
      "height": 768,
      "fileName": "image3.jpg"
    }
  ],
  "caption": ""
}
```

**Layout:**
- Images with the same `row` value appear on the same row
- Ghost automatically handles responsive layout
- Typically 3 images per row on desktop

### Bookmark Card
```json
{
  "type": "bookmark",
  "version": 1,
  "url": "https://example.com",
  "metadata": {
    "icon": "",
    "title": "Link Title",
    "description": "Link description",
    "author": "",
    "publisher": "",
    "thumbnail": ""
  },
  "caption": ""
}
```

**Note:** Ghost fetches metadata automatically when the bookmark is created. For API creation, metadata fields can be empty strings.

## Layout Cards

### Callout/Info Box
```json
{
  "type": "callout",
  "version": 1,
  "calloutText": "<p><span style=\"white-space: pre-wrap;\">Your callout text here.</span><br><br><span style=\"white-space: pre-wrap;\">Multiple paragraphs supported.</span></p>",
  "calloutEmoji": "💡",
  "backgroundColor": "blue"
}
```

**Background color options:**
- `"blue"`
- `"green"`
- `"yellow"`
- `"red"`
- `"pink"`
- `"purple"`
- `"white"` (grey border)
- `"grey"` or `"gray"` (grey background)
- `"accent"` (uses theme accent color)

**Common emoji:**
- 💡 (info)
- ⚠️ (warning)
- ❌ (error)
- ✅ (success)
- 🧠 (knowledge)
- ❣️ (love/support)

### Horizontal Rule (Divider)
```json
{
  "type": "horizontalrule",
  "version": 1
}
```

Simple divider line between content sections.

## Code & Technical

### Markdown Card
```json
{
  "type": "markdown",
  "version": 1,
  "markdown": "`inline code` or **formatted text**"
}
```

Supports inline markdown syntax for technical content.

## Newsletter/Email Cards

### Signup Card
```json
{
  "type": "signup",
  "version": 1,
  "alignment": "left",
  "backgroundColor": "#F0F0F0",
  "backgroundImageSrc": "",
  "backgroundSize": "cover",
  "textColor": "#000000",
  "buttonColor": "accent",
  "buttonTextColor": "#FFFFFF",
  "buttonText": "Subscribe",
  "disclaimer": "<span style=\"white-space: pre-wrap;\">No spam. Unsubscribe anytime.</span>",
  "header": "<span style=\"white-space: pre-wrap;\">Sign up for Newsletter</span>",
  "labels": [],
  "layout": "wide",
  "subheader": "<span style=\"white-space: pre-wrap;\">Get updates delivered to your inbox.</span>",
  "successMessage": "Email sent! Check your inbox to complete your signup.",
  "swapped": false
}
```

**Alignment options:** `"left"`, `"center"`

**Layout options:** `"wide"`, `"full"`, `"split"`

**Button color options:**
- `"accent"` - Uses theme accent color
- Any hex color code (e.g., `"#FF5733"`)

**Labels:** Array of newsletter label strings (for segmentation)

## Example: Complete Post Structure

```json
{
  "root": {
    "children": [
      {
        "type": "callout",
        "version": 1,
        "calloutText": "<p><span style=\"white-space: pre-wrap;\">Introduction callout</span></p>",
        "calloutEmoji": "💡",
        "backgroundColor": "blue"
      },
      {
        "children": [
          {
            "detail": 0,
            "format": 0,
            "mode": "normal",
            "style": "",
            "text": "Main content paragraph",
            "type": "extended-text",
            "version": 1
          }
        ],
        "direction": "ltr",
        "format": "",
        "indent": 0,
        "type": "paragraph",
        "version": 1
      },
      {
        "type": "gallery",
        "version": 1,
        "images": [
          {
            "row": 0,
            "src": "https://example.com/image1.jpg",
            "width": 1024,
            "height": 768,
            "fileName": "image1.jpg"
          }
        ],
        "caption": ""
      },
      {
        "type": "horizontalrule",
        "version": 1
      },
      {
        "type": "signup",
        "version": 1,
        "alignment": "left",
        "backgroundColor": "#F0F0F0",
        "backgroundImageSrc": "",
        "backgroundSize": "cover",
        "textColor": "#000000",
        "buttonColor": "accent",
        "buttonTextColor": "#FFFFFF",
        "buttonText": "Subscribe",
        "disclaimer": "<span style=\"white-space: pre-wrap;\">No spam.</span>",
        "header": "<span style=\"white-space: pre-wrap;\">Newsletter</span>",
        "labels": [],
        "layout": "wide",
        "subheader": "<span style=\"white-space: pre-wrap;\">Stay updated</span>",
        "successMessage": "Email sent!",
        "swapped": false
      }
    ],
    "direction": "ltr",
    "format": "",
    "indent": 0,
    "type": "root",
    "version": 1
  }
}
```

## Known Limitations

### Snippets

**What Are Ghost Snippets?**

Ghost's native snippet feature allows authors to save and reuse content blocks:
- 📝 Create frequently-used content once (signatures, CTAs, disclosures, etc.)
- 🎨 Save any content type (bookmarks, callouts, paragraphs, images, buttons, etc.)
- 📋 Give snippets descriptive names ("Signature", "Newsletter Footer", "Disclosure")
- 🖱️ Insert via Ghost editor (type `/` and select snippet name)

**How Snippets Work:**

1. Author creates content (e.g., a bookmark card)
2. Saves it as a snippet with a name
3. Ghost stores the Lexical cards in the database
4. When inserted, Ghost **copies** the cards into the post
5. **No reference remains** - cards become independent

**Important:** There is **no "snippet" card type** in Lexical. Snippets are stored as their original card types (bookmark, paragraph, callout, etc.). When inserted, they appear as regular cards with no snippet metadata.

**Example:**

A snippet created from a bookmark card is stored as:
```json
{
  "type": "bookmark",
  "url": "https://example.com",
  "metadata": { ... },
  "caption": "Check this out!"
}
```

When inserted into a post, it's just a bookmark card - no snippet ID or reference.

**Admin API Limitation:**

❌ **Cannot access snippets via Admin API with integration tokens (403 Forbidden)**

This means programmatically you **cannot**:
- List available snippets (`GET /snippets/` → 403)
- Fetch snippet content
- Get snippet metadata (names, IDs)
- Insert snippets by reference
- Discover what snippets an author has created

**Why This Limitation Exists:**

- Integration tokens have restricted permissions (security)
- Snippets are considered author-specific content
- Only user authentication (manual login) can access snippets
- API is designed for automated/programmatic use, not author tools

**Workarounds:**

1. **Manual insertion:** Use Ghost Admin UI to insert snippets
2. **Local snippet library:** Store snippet content as JSON files locally (see `snippets/` directory)
3. **Database access:** Query Ghost database directly (self-hosted only)
4. **One-time export:** Create test post with snippets, fetch via API, extract cards

**Local Snippet Library:**

The skill includes a local snippet system (`snippets/` directory) that provides:
- ✅ Programmatic access to reusable content
- ✅ Same Lexical card format as Ghost
- ✅ CLI management tools
- ✅ Git version control
- ⚠️ Must manually sync with Ghost snippets (no automatic sync)

See `snippets/README.md` for complete documentation on using local snippets as a workaround.

## Interactive Content Cards

### Button Card
```json
{
  "type": "button",
  "version": 1,
  "buttonText": "Click Here",
  "alignment": "center",
  "buttonUrl": "https://example.com"
}
```

**Fields:**
- `buttonText` (string, required) - Button label
- `buttonUrl` (string, required) - Link destination
- `alignment` (string, optional) - "left" or "center" (default: "center")

**Usage:**
```javascript
// Simple button
{
  type: "button",
  version: 1,
  buttonText: "Subscribe Now",
  buttonUrl: "/subscribe",
  alignment: "center"
}
```

### Toggle Card
```json
{
  "type": "toggle",
  "version": 1,
  "heading": "<span style=\"white-space: pre-wrap;\">Click to expand</span>",
  "content": "<p dir=\"ltr\"><span style=\"white-space: pre-wrap;\">Hidden content here</span></p>"
}
```

**Fields:**
- `heading` (HTML string, required) - Toggle header/title
- `content` (HTML string, required) - Collapsible content

**Usage:**
```javascript
// FAQ toggle
{
  type: "toggle",
  version: 1,
  heading: "<span style=\"white-space: pre-wrap;\">How do I cancel?</span>",
  content: "<p dir=\"ltr\"><span style=\"white-space: pre-wrap;\">Visit your account settings...</span></p>"
}
```

## Media Upload Cards

### Video Card
```json
{
  "type": "video",
  "version": 1,
  "src": "https://example.com/video.mp4",
  "caption": "<p dir=\"ltr\"><span style=\"white-space: pre-wrap;\">Video caption</span></p>",
  "fileName": "video.mp4",
  "mimeType": "video/mp4",
  "width": 1920,
  "height": 1080,
  "duration": 120.5,
  "thumbnailSrc": "https://example.com/thumb.jpg",
  "customThumbnailSrc": "",
  "thumbnailWidth": 1920,
  "thumbnailHeight": 1080,
  "cardWidth": "regular",
  "loop": false
}
```

**Fields:**
- `src` (string, required) - Video file URL
- `caption` (HTML string, optional) - Video caption
- `fileName` (string, optional) - Original filename
- `mimeType` (string, optional) - video/mp4, video/webm, video/ogg
- `width`/`height` (number, optional) - Video dimensions
- `duration` (number, optional) - Duration in seconds
- `thumbnailSrc` (string, optional) - Auto-generated thumbnail
- `customThumbnailSrc` (string, optional) - Custom thumbnail URL
- `cardWidth` (string, optional) - "regular", "wide", or "full"
- `loop` (boolean, optional) - Loop video playback

**Supported Formats:** .mp4, .webm, .ogg  
**Max File Size:** 1GB (Ghost Pro plan-dependent)

### Audio Card
```json
{
  "type": "audio",
  "version": 1,
  "duration": 180.5,
  "mimeType": "audio/mpeg",
  "src": "https://example.com/audio.mp3",
  "title": "Podcast Episode 1",
  "thumbnailSrc": "https://example.com/cover.jpg"
}
```

**Fields:**
- `src` (string, required) - Audio file URL
- `title` (string, optional) - Audio title/name
- `duration` (number, optional) - Duration in seconds
- `mimeType` (string, optional) - audio/mpeg, audio/wav, audio/ogg
- `thumbnailSrc` (string, optional) - Cover art/thumbnail

**Supported Formats:** .mp3, .wav, .ogg  
**Max File Size:** 1GB (Ghost Pro plan-dependent)

### File Card
```json
{
  "type": "file",
  "src": "https://example.com/document.pdf",
  "fileTitle": "Download Guide",
  "fileCaption": "User manual and setup instructions",
  "fileName": "guide.pdf",
  "fileSize": 1024000
}
```

**Fields:**
- `src` (string, required) - File URL
- `fileTitle` (string, optional) - Display title
- `fileCaption` (string, optional) - File description
- `fileName` (string, optional) - Original filename
- `fileSize` (number, optional) - Size in bytes

**Supported Formats:** Any file type  
**Max File Size:** 1GB (Ghost Pro plan-dependent)

**Usage Examples:**
- Downloadable PDFs, ebooks
- Templates and swipe files
- Bonus content for paid members

## Advanced Content Cards

### Product Card
```json
{
  "type": "product",
  "version": 1,
  "productImageSrc": "https://example.com/product.jpg",
  "productImageWidth": 400,
  "productImageHeight": 400,
  "productTitle": "<span style=\"white-space: pre-wrap;\">Product Name</span>",
  "productDescription": "<p dir=\"ltr\"><span style=\"white-space: pre-wrap;\">Product description here</span></p>",
  "productRatingEnabled": true,
  "productStarRating": 4,
  "productButtonEnabled": true,
  "productButton": "Buy Now",
  "productUrl": "https://example.com/buy"
}
```

**Fields:**
- `productImageSrc` (string, optional) - Product image URL
- `productImageWidth`/`Height` (number, optional) - Image dimensions
- `productTitle` (HTML string, required) - Product name
- `productDescription` (HTML string, optional) - Product details
- `productRatingEnabled` (boolean, optional) - Show star rating
- `productStarRating` (number, optional) - 1-5 stars
- `productButtonEnabled` (boolean, optional) - Show buy button
- `productButton` (string, optional) - Button text
- `productUrl` (string, optional) - Purchase link

### Header Card
```json
{
  "type": "header",
  "version": 2,
  "size": "small",
  "style": "dark",
  "buttonEnabled": true,
  "buttonUrl": "https://example.com",
  "buttonText": "Learn More",
  "header": "<span style=\"white-space: pre-wrap;\">Section Title</span>",
  "subheader": "<span style=\"white-space: pre-wrap;\">Subtitle text</span>",
  "backgroundImageSrc": "https://example.com/bg.jpg",
  "accentColor": "#15171A",
  "alignment": "center",
  "backgroundColor": "#000000",
  "backgroundImageWidth": 1920,
  "backgroundImageHeight": 1080,
  "backgroundSize": "cover",
  "textColor": "#FFFFFF",
  "buttonColor": "#ffffff",
  "buttonTextColor": "#000000",
  "layout": "full",
  "swapped": false
}
```

**Fields:**
- `size` (string, optional) - "small", "medium", "large"
- `style` (string, optional) - "dark", "light", "accent"
- `buttonEnabled` (boolean, optional) - Show button
- `buttonUrl`/`buttonText` (string, optional) - Button config
- `header` (HTML string, required) - Main heading
- `subheader` (HTML string, optional) - Subtitle
- `backgroundImageSrc` (string, optional) - Background image
- `backgroundColor` (hex, optional) - Background color
- `textColor` (hex, optional) - Text color
- `buttonColor`/`buttonTextColor` (hex, optional) - Button colors
- `layout` (string, optional) - "wide", "full", "split"
- `alignment` (string, optional) - "left", "center"
- `swapped` (boolean, optional) - Reverse layout

**Use Cases:**
- Section dividers
- Landing page headers
- Feature highlights

### Call-to-Action Card
```json
{
  "type": "call-to-action",
  "version": 1,
  "layout": "minimal",
  "alignment": "left",
  "textValue": null,
  "showButton": true,
  "showDividers": true,
  "buttonText": "Learn more",
  "buttonUrl": "https://example.com",
  "buttonColor": "#000000",
  "buttonTextColor": "#ffffff",
  "hasSponsorLabel": true,
  "sponsorLabel": "<p><span style=\"white-space: pre-wrap;\">SPONSORED</span></p>",
  "backgroundColor": "grey",
  "linkColor": "text",
  "imageUrl": "https://example.com/image.jpg",
  "imageWidth": 600,
  "imageHeight": 400,
  "visibility": {
    "web": {
      "nonMember": true,
      "memberSegment": "status:free,status:-free"
    },
    "email": {
      "memberSegment": "status:free,status:-free"
    }
  }
}
```

**Fields:**
- `layout` (string, optional) - "minimal", "default"
- `alignment` (string, optional) - "left", "center"
- `showButton` (boolean, optional) - Display button
- `showDividers` (boolean, optional) - Show divider lines
- `buttonText`/`buttonUrl` (string, optional) - Button config
- `buttonColor`/`buttonTextColor` (hex, optional) - Button styling
- `hasSponsorLabel` (boolean, optional) - Show sponsor tag
- `sponsorLabel` (HTML string, optional) - Sponsor text
- `backgroundColor` (string, optional) - "grey", "white", or hex
- `linkColor` (string, optional) - "text", "accent", or hex
- `imageUrl` (string, optional) - CTA image
- `visibility` (object, optional) - Member visibility rules

**Member Visibility:**
- Target by membership status (free, paid)
- Show/hide in web vs. email
- Segment filtering capabilities

## Developer Content Cards

### HTML Card
```json
{
  "type": "html",
  "version": 1,
  "html": "<div class=\"custom-widget\">Custom HTML here</div>",
  "visibility": {
    "web": {
      "nonMember": true,
      "memberSegment": "status:free,status:-free"
    },
    "email": {
      "memberSegment": "status:free,status:-free"
    }
  }
}
```

**Fields:**
- `html` (string, required) - Custom HTML content
- `visibility` (object, optional) - Member visibility settings

**Use Cases:**
- Custom forms and widgets
- Third-party integrations
- Custom styling and layouts
- Embedded tools

**Note:** Already documented as "HTML" card in original documentation, confirmed structure.

### Paywall Card
```json
{
  "type": "paywall",
  "version": 1
}
```

**Purpose:** Public preview divider  
**Fields:** None - just marks the paywall position

**Behavior:**
- Content above is visible to all
- Content below requires paid membership
- Only one paywall per post

## Third-Party Embeds

### Embed Card (General Structure)
```json
{
  "type": "embed",
  "version": 1,
  "url": "https://example.com/embed",
  "embedType": "video",
  "html": "<iframe>...</iframe>",
  "metadata": {
    "title": "Embed Title",
    "type": "video",
    "provider_name": "Provider",
    ...
  },
  "caption": ""
}
```

**Fields:**
- `url` (string, required) - Original URL
- `embedType` (string, auto) - "video", "rich", "twitter", etc.
- `html` (string, auto) - oEmbed HTML
- `metadata` (object, auto) - oEmbed metadata
- `caption` (string, optional) - Caption text

**Supported Embed Types:**

#### YouTube Embed
```json
{
  "type": "embed",
  "version": 1,
  "url": "https://www.youtube.com/watch?v=VIDEO_ID",
  "embedType": "video",
  "html": "<iframe ...></iframe>",
  "metadata": {
    "title": "Video Title",
    "author_name": "Channel Name",
    "author_url": "https://www.youtube.com/@channel",
    "type": "video",
    "provider_name": "YouTube",
    "thumbnail_url": "https://i.ytimg.com/...",
    "thumbnail_width": 480,
    "thumbnail_height": 360
  },
  "caption": ""
}
```

#### Spotify Embed
```json
{
  "type": "embed",
  "version": 1,
  "url": "https://open.spotify.com/playlist/PLAYLIST_ID",
  "embedType": "rich",
  "html": "<iframe ...></iframe>",
  "metadata": {
    "html": "<iframe ...></iframe>",
    "iframe_url": "https://open.spotify.com/embed/...",
    "type": "rich",
    "provider_name": "Spotify",
    "title": "Playlist Name",
    "thumbnail_url": "https://image-cdn-ak.spotifycdn.com/...",
    "width": 456,
    "height": 352
  },
  "caption": ""
}
```

#### Twitter/X Embed
```json
{
  "type": "embed",
  "version": 1,
  "url": "https://twitter.com/username/status/STATUS_ID",
  "embedType": "twitter",
  "html": "<blockquote class=\"twitter-tweet\">...</blockquote>\n<script ...></script>",
  "metadata": {
    "url": "https://twitter.com/...",
    "author_name": "Author Name",
    "author_url": "https://twitter.com/username",
    "type": "twitter",
    "provider_name": "Twitter",
    "cache_age": "3153600000"
  },
  "caption": ""
}
```

**How Embeds Work:**
1. User pastes URL in Ghost editor
2. Ghost fetches oEmbed data from provider
3. Metadata and HTML stored in embed card
4. Rendered via metadata HTML

**Supported Providers:**
- YouTube
- Spotify
- Twitter/X
- Instagram
- TikTok
- Vimeo
- SoundCloud
- CodePen
- Many more via oEmbed

**Note:** Embed HTML is automatically generated by Ghost from the URL. When creating via API, you can provide minimal structure and Ghost will fetch metadata, or provide complete oEmbed data.

## Updated Card Type Index

### Verified & Documented (23 Card Types)

**Text Content:**
- Paragraph
- Heading (h1-h6)
- Markdown

**Media:**
- Image
- Gallery
- Bookmark
- Video ✨ NEW
- Audio ✨ NEW
- File ✨ NEW

**Layout:**
- Callout
- Horizontal Rule
- Header ✨ NEW

**Interactive:**
- Button ✨ NEW
- Toggle ✨ NEW
- Signup

**Marketing:**
- Call-to-Action ✨ NEW
- Product ✨ NEW

**Member Content:**
- Paywall ✨ NEW
- HTML (with visibility)

**Embeds:**
- Embed (YouTube, Spotify, Twitter, and many more) ✨ NEW

**Total:** 23 documented card types (10 newly added!)


1. **Callouts for key information** - Use callouts to highlight important notes, warnings, or tips
2. **Galleries for multiple images** - More efficient than multiple image cards
3. **Horizontal rules for sections** - Visual separation between content sections
4. **Signup cards strategically** - Place at the end or after valuable content
5. **Markdown for code snippets** - Better formatting than plain paragraphs
6. **Alt text for accessibility** - Always provide meaningful alt text for images
7. **Captions add context** - Use image/gallery captions to provide additional information

## Converting HTML to Lexical

When migrating content from HTML or other formats, map HTML elements to Lexical cards:

| HTML | Lexical Card Type |
|------|-------------------|
| `<p>` | paragraph |
| `<h1>-<h6>` | extended-heading |
| `<img>` | image |
| `<blockquote>` | quote (not documented) |
| `<hr>` | horizontalrule |
| `<pre><code>` | markdown or code (not documented) |
| `<div class="callout">` | callout |

## Further Reading

- Ghost Editor documentation: https://ghost.org/help/using-the-editor/
- Ghost Admin API: https://ghost.org/docs/admin-api/
- Lexical framework: https://lexical.dev/

### references/members.md

# Members & Subscribers

Managing subscriber tiers, member access, and subscription status.

## Listing Members

### All Members

```bash
curl "${GHOST_URL}/ghost/api/admin/members/?limit=15" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

### Filter by Status

**Paid members only:**
```bash
curl "${GHOST_URL}/ghost/api/admin/members/?filter=status:paid" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

**Free members only:**
```bash
curl "${GHOST_URL}/ghost/api/admin/members/?filter=status:free" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

**Comped members:**
```bash
curl "${GHOST_URL}/ghost/api/admin/members/?filter=status:comped" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

### Recent Members

```bash
curl "${GHOST_URL}/ghost/api/admin/members/?order=created_at%20desc&limit=10" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

### Search Members

```bash
curl "${GHOST_URL}/ghost/api/admin/members/?search=keyword" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

Searches name and email fields.

## Member Structure

```json
{
  "members": [{
    "id": "member_id_here",
    "email": "member@example.com",
    "name": "Member Name",
    "status": "free",
    "created_at": "2026-01-31T12:00:00.000Z",
    "subscribed": true,
    "labels": ["vip", "newsletter-subscriber"],
    "tiers": [],
    "newsletters": [{
      "id": "newsletter_id",
      "name": "Newsletter Name"
    }]
  }]
}
```

## Managing Subscription Tiers

### List All Tiers

```bash
curl "${GHOST_URL}/ghost/api/admin/tiers/" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

Returns:
```json
{
  "tiers": [{
    "id": "tier_id",
    "name": "Premium",
    "slug": "premium",
    "description": "Access to all premium content",
    "active": true,
    "type": "paid",
    "currency": "usd",
    "monthly_price": 500,
    "yearly_price": 5000,
    "benefits": [
      "Early access to posts",
      "Exclusive content",
      "Community access"
    ]
  }]
}
```

### Create Subscription Tier

```bash
curl -X POST "${GHOST_URL}/ghost/api/admin/tiers/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "tiers": [{
      "name": "Premium Plus",
      "slug": "premium-plus",
      "description": "Extended premium access",
      "active": true,
      "type": "paid",
      "currency": "usd",
      "monthly_price": 1000,
      "yearly_price": 10000,
      "benefits": [
        "All Premium benefits",
        "1-on-1 consultations",
        "Private Discord access"
      ]
    }]
  }'
```

Prices are in **cents** (500 = $5.00).

### Update Tier

```bash
curl -X PUT "${GHOST_URL}/ghost/api/admin/tiers/${TIER_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "tiers": [{
      "monthly_price": 1200,
      "benefits": [
        "Updated benefit 1",
        "Updated benefit 2"
      ]
    }]
  }'
```

## Managing Individual Members

### Add Member

```bash
curl -X POST "${GHOST_URL}/ghost/api/admin/members/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "members": [{
      "email": "newmember@example.com",
      "name": "New Member",
      "subscribed": true,
      "labels": ["imported"]
    }]
  }'
```

### Update Member

```bash
curl -X PUT "${GHOST_URL}/ghost/api/admin/members/${MEMBER_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "members": [{
      "name": "Updated Name",
      "labels": ["vip", "active"]
    }]
  }'
```

### Give Complimentary Subscription

```bash
curl -X PUT "${GHOST_URL}/ghost/api/admin/members/${MEMBER_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "members": [{
      "comped": true,
      "tiers": [{"id": "tier_id_here"}]
    }]
  }'
```

Makes a free member into a comped paid member with tier access.

### Remove Member

```bash
curl -X DELETE "${GHOST_URL}/ghost/api/admin/members/${MEMBER_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

## Member Labels

Labels help organize and segment members.

### Add Labels

```bash
curl -X PUT "${GHOST_URL}/ghost/api/admin/members/${MEMBER_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "members": [{
      "labels": ["existing-label", "new-label"]
    }]
  }'
```

**Note:** Labels are **replaced**, not appended. Include existing labels to keep them.

### List Members by Label

```bash
curl "${GHOST_URL}/ghost/api/admin/members/?filter=label:vip" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

## Newsletter Subscriptions

### Subscribe Member to Newsletter

```bash
curl -X PUT "${GHOST_URL}/ghost/api/admin/members/${MEMBER_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "members": [{
      "newsletters": [
        {"id": "newsletter_id_here"}
      ]
    }]
  }'
```

### Unsubscribe from Newsletter

```bash
curl -X PUT "${GHOST_URL}/ghost/api/admin/members/${MEMBER_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "members": [{
      "newsletters": []
    }]
  }'
```

## Member Content Access

### Check Member's Tier Access

```bash
curl "${GHOST_URL}/ghost/api/admin/members/${MEMBER_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq '.members[0].tiers'
```

### Posts Accessible to Member

Determine what content a member can see based on their tier:

1. Get member's tiers
2. Query posts filtered by `visibility:public` OR member's tier IDs
3. Return accessible posts

```bash
# Get member tiers
MEMBER_TIERS=$(curl -s "${GHOST_URL}/ghost/api/admin/members/${MEMBER_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq -r '.members[0].tiers[].id' | paste -sd "," -)

# Query posts (simplified - actual implementation needs proper filter syntax)
curl "${GHOST_URL}/ghost/api/admin/posts/?filter=visibility:[public,members,paid]" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

## Subscription Management

### Active Subscriptions

```bash
curl "${GHOST_URL}/ghost/api/admin/members/${MEMBER_ID}/?include=subscriptions" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

Returns member with subscription details:
- Plan
- Status (active, canceled, past_due)
- Current period end
- Cancel at period end

### Cancel Subscription

Subscription cancellation is typically handled through:
- Member portal (member self-service)
- Stripe dashboard (if using Stripe)
- Ghost Admin UI

API support for cancellation is limited; use Stripe API for advanced subscription management.

## Bulk Operations

### Import Members (CSV)

Ghost Admin provides CSV import UI. For API-based import:

```bash
# Read CSV, POST each member
while IFS=, read -r email name; do
  curl -X POST "${GHOST_URL}/ghost/api/admin/members/" \
    -H "Authorization: Ghost ${GHOST_KEY}" \
    -H "Content-Type: application/json" \
    -d "{
      \"members\": [{
        \"email\": \"$email\",
        \"name\": \"$name\"
      }]
    }"
  sleep 0.5  # Rate limiting
done < members.csv
```

### Bulk Label Update

```bash
# Add "campaign-2026" label to all free members
MEMBERS=$(curl -s "${GHOST_URL}/ghost/api/admin/members/?filter=status:free&limit=all" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq -r '.members[].id')

for MEMBER_ID in $MEMBERS; do
  # Get current labels
  CURRENT_LABELS=$(curl -s "${GHOST_URL}/ghost/api/admin/members/${MEMBER_ID}/" \
    -H "Authorization: Ghost ${GHOST_KEY}" | \
    jq -c '.members[0].labels')
  
  # Add new label
  NEW_LABELS=$(echo $CURRENT_LABELS | jq '. + ["campaign-2026"] | unique')
  
  # Update member
  curl -X PUT "${GHOST_URL}/ghost/api/admin/members/${MEMBER_ID}/" \
    -H "Authorization: Ghost ${GHOST_KEY}" \
    -H "Content-Type: application/json" \
    -d "{
      \"members\": [{
        \"labels\": $NEW_LABELS
      }]
    }"
done
```

## Common Workflows

### New Subscriber Welcome

When a new subscriber signs up:
1. Webhook triggers (member.added)
2. Send welcome email (via newsletter or custom)
3. Assign "new-subscriber" label
4. Add to onboarding newsletter series

### Tier Upgrade

Member upgrades from free to paid:
1. Webhook triggers (member.subscription.updated)
2. Update labels ("free" → "paid", add "premium")
3. Send welcome-to-premium email
4. Grant access to exclusive Discord/community

### Churn Prevention

Identify at-risk members:
1. Query members with `last_seen_at` > 30 days ago
2. Filter for paid members
3. Send re-engagement email
4. Offer limited-time discount or exclusive content

## Member Portal

Ghost provides a member portal for self-service:
- Subscription management
- Newsletter preferences
- Profile updates
- Billing history

Portal URL: `${GHOST_URL}/portal`

Configure portal settings in Ghost Admin → Settings → Portal.

## Best Practices

- **Use labels** - Segment members for targeted communication
- **Respect privacy** - Don't expose member emails unnecessarily
- **Automate onboarding** - Welcome new members with automated flows
- **Monitor churn** - Track subscription cancellations and reasons
- **Offer comp access** - Strategically give free premium access for loyalty/value
- **Communicate changes** - Notify members before tier pricing/benefit changes
- **Sync with CRM** - Integrate with external tools for advanced member management

### references/newsletters.md

# Newsletters

Managing newsletter settings, email campaigns, and subscriber preferences.

## Newsletter Basics

Ghost newsletters are email versions of your blog posts. Each site can have multiple newsletters with different audiences and settings.

## Listing Newsletters

```bash
curl "${GHOST_URL}/ghost/api/admin/newsletters/" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

Returns:
```json
{
  "newsletters": [{
    "id": "newsletter_id",
    "uuid": "newsletter_uuid",
    "name": "Main Newsletter",
    "slug": "default-newsletter",
    "sender_email": "noreply@yourdomain.com",
    "sender_name": "Your Name",
    "sender_reply_to": "reply",
    "status": "active",
    "subscribe_on_signup": true,
    "header_image": null,
    "body_font_category": "sans_serif",
    "footer_content": "Unsubscribe | Manage preferences",
    "show_header_icon": true,
    "show_header_title": true,
    "title_font_category": "sans_serif",
    "show_feature_image": true,
    "count": {
      "members": 1234,
      "posts": 56
    }
  }]
}
```

## Creating a Newsletter

```bash
curl -X POST "${GHOST_URL}/ghost/api/admin/newsletters/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "newsletters": [{
      "name": "Weekly Digest",
      "slug": "weekly-digest",
      "sender_email": "weekly@yourdomain.com",
      "sender_name": "Navi",
      "sender_reply_to": "reply",
      "status": "active",
      "subscribe_on_signup": false,
      "body_font_category": "sans_serif",
      "title_font_category": "sans_serif"
    }]
  }'
```

## Updating Newsletter Settings

```bash
curl -X PUT "${GHOST_URL}/ghost/api/admin/newsletters/${NEWSLETTER_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "newsletters": [{
      "sender_name": "Updated Name",
      "footer_content": "Custom footer text"
    }]
  }'
```

## Sending Newsletters

Newsletters are sent automatically when you publish a post. To control newsletter sending:

### Publish Post Without Newsletter

```bash
curl -X POST "${GHOST_URL}/ghost/api/admin/posts/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [{
      "title": "Post Title",
      "html": "<p>Content</p>",
      "status": "published",
      "newsletter_id": null
    }]
  }'
```

`newsletter_id: null` prevents email send.

### Send to Specific Newsletter

```bash
curl -X POST "${GHOST_URL}/ghost/api/admin/posts/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [{
      "title": "Post Title",
      "html": "<p>Content</p>",
      "status": "published",
      "newsletter_id": "specific_newsletter_id"
    }]
  }'
```

### Schedule Newsletter Send

```bash
curl -X POST "${GHOST_URL}/ghost/api/admin/posts/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [{
      "title": "Scheduled Post",
      "html": "<p>Content</p>",
      "status": "scheduled",
      "published_at": "2026-02-10T09:00:00.000Z",
      "newsletter_id": "newsletter_id_here"
    }]
  }'
```

## Newsletter-Only Posts

Create posts that only go to email subscribers (not published on site):

```bash
curl -X POST "${GHOST_URL}/ghost/api/admin/posts/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [{
      "title": "Email-Only Update",
      "html": "<p>Exclusive newsletter content</p>",
      "status": "sent",
      "newsletter_id": "newsletter_id_here",
      "email_only": true
    }]
  }'
```

`email_only: true` sends the email but doesn't publish on the blog.

## Member Newsletter Preferences

### Check Member's Newsletter Subscriptions

```bash
curl "${GHOST_URL}/ghost/api/admin/members/${MEMBER_ID}/?include=newsletters" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq '.members[0].newsletters'
```

### Subscribe Member to Newsletter

```bash
curl -X PUT "${GHOST_URL}/ghost/api/admin/members/${MEMBER_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "members": [{
      "newsletters": [
        {"id": "newsletter_1_id"},
        {"id": "newsletter_2_id"}
      ]
    }]
  }'
```

**Note:** This replaces all newsletter subscriptions. Include all newsletters you want them subscribed to.

### Unsubscribe Member

```bash
curl -X PUT "${GHOST_URL}/ghost/api/admin/members/${MEMBER_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "members": [{
      "newsletters": []
    }]
  }'
```

## Newsletter Analytics

### Subscriber Count per Newsletter

```bash
curl "${GHOST_URL}/ghost/api/admin/newsletters/${NEWSLETTER_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq '.newsletters[0].count.members'
```

### Posts Sent to Newsletter

```bash
curl "${GHOST_URL}/ghost/api/admin/newsletters/${NEWSLETTER_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq '.newsletters[0].count.posts'
```

### Email Performance (Pro)

If using Ghost Analytics Pro:

```bash
curl "${GHOST_URL}/ghost/api/admin/stats/email/${POST_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

Returns:
- Delivered count
- Opened count
- Open rate
- Clicked count
- Click rate

## Newsletter Customization

### Email Design Settings

**Font categories:**
- `sans_serif` - Clean, modern
- `serif` - Traditional, elegant

**Layout options:**
- `show_header_icon` - Display site icon
- `show_header_title` - Display newsletter name
- `show_feature_image` - Show post featured image

```bash
curl -X PUT "${GHOST_URL}/ghost/api/admin/newsletters/${NEWSLETTER_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "newsletters": [{
      "body_font_category": "serif",
      "title_font_category": "serif",
      "show_feature_image": true,
      "show_header_icon": true
    }]
  }'
```

### Custom Footer

```bash
curl -X PUT "${GHOST_URL}/ghost/api/admin/newsletters/${NEWSLETTER_ID}/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "newsletters": [{
      "footer_content": "<p>Thanks for reading!</p><p>Reply to this email to get in touch.</p>"
    }]
  }'
```

Supports HTML.

## Multiple Newsletters Strategy

### Use Cases

**Primary newsletter** - All blog posts, default signup
**Weekly digest** - Curated content, manual send
**Premium newsletter** - Paid members only
**Product updates** - Feature announcements
**Series-specific** - Topic-based (e.g., "Tech Tutorials" vs "Book Reviews")

### Setup Example

1. **Main Newsletter** (default)
   - Auto-send on all published posts
   - `subscribe_on_signup: true`
   - Largest audience

2. **Weekly Digest**
   - Manual/scheduled
   - `subscribe_on_signup: false`
   - Opt-in only

3. **Premium Newsletter**
   - Member-tier filtered posts
   - `subscribe_on_signup: false`
   - Paid members auto-subscribed via automation

## Testing Newsletters

### Send Test Email

Ghost Admin UI provides "Send test email" functionality. API doesn't directly support test sends.

**Workaround:**
1. Create draft post with test content
2. Publish to yourself as a member
3. Review email
4. Delete post if needed

## Common Workflows

### Weekly Content Series

**Goal:** Send weekly digest every Monday at 9am

1. Write/curate content throughout week
2. Create post as draft
3. Schedule for Monday 9am with newsletter_id
4. Newsletter auto-sends on publish

```bash
curl -X POST "${GHOST_URL}/ghost/api/admin/posts/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [{
      "title": "Weekly Digest - Feb 10",
      "html": "<p>This week's highlights...</p>",
      "status": "scheduled",
      "published_at": "2026-02-10T14:00:00.000Z",
      "newsletter_id": "weekly_digest_id",
      "tags": [{"name": "Weekly Digest"}]
    }]
  }'
```

### Announcement Email

**Goal:** Send one-time announcement to all subscribers

1. Create newsletter-only post
2. Use `email_only: true`
3. Set status to `sent` or `scheduled`

```bash
curl -X POST "${GHOST_URL}/ghost/api/admin/posts/" \
  -H "Authorization: Ghost ${GHOST_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [{
      "title": "Important Announcement",
      "html": "<p>We have exciting news...</p>",
      "status": "sent",
      "newsletter_id": "main_newsletter_id",
      "email_only": true
    }]
  }'
```

### Newsletter Migration

**Goal:** Move subscribers from old newsletter to new one

```bash
# Get all members subscribed to old newsletter
OLD_NEWSLETTER_ID="old_id"
NEW_NEWSLETTER_ID="new_id"

MEMBERS=$(curl -s "${GHOST_URL}/ghost/api/admin/members/?limit=all&include=newsletters" \
  -H "Authorization: Ghost ${GHOST_KEY}" | \
  jq -r ".members[] | select(.newsletters[]?.id == \"$OLD_NEWSLETTER_ID\") | .id")

# Update each member
for MEMBER_ID in $MEMBERS; do
  # Get current newsletters
  CURRENT=$(curl -s "${GHOST_URL}/ghost/api/admin/members/${MEMBER_ID}/?include=newsletters" \
    -H "Authorization: Ghost ${GHOST_KEY}" | \
    jq -c '.members[0].newsletters')
  
  # Replace old with new
  UPDATED=$(echo $CURRENT | jq --arg old "$OLD_NEWSLETTER_ID" --arg new "$NEW_NEWSLETTER_ID" \
    'map(if .id == $old then .id = $new else . end)')
  
  # Update member
  curl -X PUT "${GHOST_URL}/ghost/api/admin/members/${MEMBER_ID}/" \
    -H "Authorization: Ghost ${GHOST_KEY}" \
    -H "Content-Type: application/json" \
    -d "{
      \"members\": [{
        \"newsletters\": $UPDATED
      }]
    }"
done
```

## Email Service Configuration

Ghost handles email delivery via:
- **Mailgun** (default for Ghost(Pro))
- **Custom SMTP** (self-hosted)
- **Bulk email API** (advanced)

Configure in Ghost Admin → Settings → Email newsletter.

**Note:** The API doesn't manage email service settings; those are configured in Ghost Admin.

## Best Practices

- **Consistent schedule** - Train readers to expect emails at set times
- **Clear sender identity** - Use recognizable sender name/email
- **Valuable content** - Every email should provide value
- **Mobile-friendly** - Keep designs simple and scannable
- **Respect preferences** - Make unsubscribe easy, honor choices
- **Test before sending** - Always review test emails
- **Monitor engagement** - Track opens/clicks, adjust strategy
- **Segment audiences** - Use multiple newsletters for different interests
- **Personal touch** - Write conversationally, avoid corporate speak
- **Call to action** - Give readers a clear next step

## Troubleshooting

### Emails not sending
- Check newsletter status is "active"
- Verify member is subscribed to that newsletter
- Confirm email service is configured correctly
- Check Ghost Admin logs for delivery errors

### Members not receiving
- Verify member's email is valid
- Check member's newsletter subscription status
- Look for unsubscribe/bounce records
- Test with a known-good email address

### Formatting issues
- Keep HTML simple and semantic
- Avoid complex CSS (email clients strip it)
- Test across email clients (Gmail, Outlook, Apple Mail)
- Use Ghost's built-in email cards for consistency

### references/setup.md

# Ghost CMS Setup & Authentication

## Getting Your API Credentials

### Step 1: Create Custom Integration

1. Log into your Ghost admin dashboard
2. Navigate to **Settings → Integrations**
3. Scroll to "Custom Integrations"
4. Click **+ Add custom integration**
5. Name it (e.g., "Moltbot" or "Navi")

### Step 2: Copy Credentials

After creating the integration, you'll see:
- **Admin API Key** - Long string starting with hexadecimal characters + a colon + more hex
- **API URL** - Your blog's API endpoint (format depends on hosting - see "Finding Your Blog URL" below)

**Important:** The Admin API Key has two parts separated by a colon:
- `{key_id}:{key_secret}`
- You need the entire string

### Step 3: Store Credentials Securely

**Option A: Configuration files** (recommended)

```bash
mkdir -p ~/.config/ghost
echo "YOUR_ADMIN_API_KEY" > ~/.config/ghost/api_key
echo "YOUR_GHOST_URL" > ~/.config/ghost/api_url
chmod 600 ~/.config/ghost/api_key ~/.config/ghost/api_url
```

**Option B: Environment variables**

```bash
export GHOST_ADMIN_KEY="YOUR_ADMIN_API_KEY"
export GHOST_API_URL="YOUR_GHOST_URL"

# See "Finding Your Blog URL" section below for URL format examples
```

Add these to your `~/.zshrc` or `~/.bashrc` for persistence.

## Finding Your Blog URL

Your Ghost API URL depends on your hosting type. The skill works with **all Ghost installations** (Ghost(Pro) and self-hosted).

### Ghost(Pro) Hosted

**Standard Ghost(Pro) subdomain:**
```bash
export GHOST_API_URL="https://yourblog.ghost.io"
```
- Find it in Settings → General → Publication info
- Uses default HTTPS port (443) - no port number needed

**Custom domain on Ghost(Pro):**
```bash
export GHOST_API_URL="https://blog.yourdomain.com"
```
- If you've connected a custom domain to Ghost(Pro)
- Still uses default port (443)

### Self-Hosted Ghost

**Production with reverse proxy (recommended):**
```bash
export GHOST_API_URL="https://blog.yourdomain.com"
```
- Nginx/Apache handles SSL and forwards to Ghost
- Ghost runs internally (usually on localhost:2368)
- Users access via standard HTTPS port (443)
- No port number needed in URL

**Development/Local (Ghost default port):**
```bash
export GHOST_API_URL="http://localhost:2368"
```
- Ghost's default port is **2368**
- Direct connection to Ghost (no reverse proxy)
- HTTP acceptable for local development
- Include port number

**Custom port deployment:**
```bash
# With SSL
export GHOST_API_URL="https://ghost.example.com:8080"

# Without SSL (not recommended for production)
export GHOST_API_URL="http://192.168.1.100:3000"
```
- If Ghost runs on non-standard port
- Always include `:PORT` in URL

### URL Format Rules

**Always:**
- ✅ Include protocol (`http://` or `https://`)
- ✅ Use your actual domain/IP
- ✅ Include `:PORT` if Ghost runs on non-standard port

**Never:**
- ❌ Include trailing slash
- ❌ Include `/ghost/api/admin` (added automatically by scripts)
- ❌ Use HTTP over public networks (security risk)

### Security: HTTP vs HTTPS

**Production (HTTPS required):**
- Use `https://` for all production deployments
- Admin API keys transmitted over encrypted connection
- Protects credentials from network sniffing
- Configure SSL via reverse proxy (Nginx/Apache) or use Ghost(Pro)

**Development (HTTP acceptable):**
- `http://localhost:2368` is fine for local development
- Never use HTTP for remote connections
- Admin API keys would be transmitted in plaintext

**Best practice for self-hosted:**
1. Run Ghost on localhost:2368 (internal only)
2. Set up Nginx/Apache as reverse proxy
3. Configure SSL certificate (Let's Encrypt)
4. Proxy handles HTTPS → forwards to Ghost internally
5. Use `https://yourdomain.com` as API URL (no port)

## Testing Authentication

Test your credentials with a simple API call:

```bash
GHOST_KEY=$(cat ~/.config/ghost/api_key)
GHOST_URL=$(cat ~/.config/ghost/api_url)

# Split the key into id and secret
KEY_ID=$(echo $GHOST_KEY | cut -d: -f1)
KEY_SECRET=$(echo $GHOST_KEY | cut -d: -f2)

# Create JWT token (requires jwt-cli or python)
# Simple test: just try to fetch site info
curl "${GHOST_URL}/ghost/api/admin/site/" \
  -H "Authorization: Ghost ${GHOST_KEY}"
```

If successful, you'll get JSON with your site information.

## Troubleshooting

### "401 Unauthorized"
- Check that you copied the entire Admin API Key (both parts, with colon)
- Verify the key hasn't been revoked in Ghost admin
- Ensure you're using the Admin API key, not Content API key
- Check key format: `{hex_id}:{hex_secret}`

### "404 Not Found"
- Verify your API URL is correct (check for trailing slashes)
- Confirm you're using `/ghost/api/admin/` in the path
- Check if your Ghost version supports Admin API (v2.0+)
- Verify Ghost is actually running on the specified URL/port

### "Connection refused" / "ECONNREFUSED"
- **Check port:** Ghost default is 2368, verify your configuration
- **Self-hosted:** Confirm Ghost is running (`ghost status` or check process)
- **Firewall:** Ensure port is open if accessing remotely
- **URL format:** Include port if not using standard (443/80)
  ```bash
  # Wrong: https://localhost (tries port 443)
  # Right:  http://localhost:2368
  ```

### "SSL certificate error" / "UNABLE_TO_VERIFY_LEAF_SIGNATURE"
- **Development:** Use `http://` instead of `https://` for localhost
- **Self-signed cert:** Add cert to trusted store or use HTTP for local testing
- **Production:** Verify SSL certificate is valid (check with browser first)
- **Let's Encrypt:** Ensure certificate hasn't expired

### "Invalid token"
- The Admin API Key must be split into ID and Secret
- JWT token generation requires proper encoding
- Check system time is accurate (JWT expiration)
- Verify the Admin API Key format (colon-separated hex values)

### "Timeout" errors
- **Port blocked:** Check firewall/security groups
- **Ghost not running:** Verify Ghost service is active
- **Wrong URL:** Double-check GHOST_API_URL
- **Network issues:** Test connectivity (`curl $GHOST_API_URL`)

## API Versions

Ghost uses versioned APIs. This skill targets:
- **Admin API v5.0** (current stable)
- Minimum Ghost version: **5.0+**

Check your Ghost version in Settings → About.

## Rate Limits

Ghost Admin API rate limits:
- **500 requests per hour** per integration
- Resets hourly
- Exceeding limit returns 429 status

Best practices:
- Cache frequently-accessed data
- Batch operations when possible
- Use webhooks for real-time updates instead of polling

### references/themes.md

# Ghost Theme Management

Manage Ghost themes via Admin API - upload, activate, list, and delete custom themes.

## Overview

Ghost themes control your site's appearance and functionality. The Admin API allows programmatic theme management, useful for:
- Deploying custom themes
- Switching between themes
- Managing theme versions
- Automating theme updates

## Theme Structure

Ghost themes must be ZIP files containing:
```
theme-name.zip
├── package.json          # Required: theme metadata
├── index.hbs            # Required: main template
├── post.hbs             # Required: post template
├── default.hbs          # Optional: default layout
├── partials/            # Optional: reusable components
├── assets/              # Optional: CSS, JS, images
└── locales/             # Optional: translations
```

**Required package.json fields:**
```json
{
  "name": "theme-name",
  "version": "1.0.0",
  "engines": {
    "ghost": ">=5.0.0"
  }
}
```

## API Operations

### List Installed Themes

**Get all themes (including active theme):**
```bash
curl "${GHOST_API_URL}/ghost/api/admin/themes/" \
  -H "Authorization: Ghost ${TOKEN}"
```

**Response:**
```json
{
  "themes": [
    {
      "name": "casper",
      "package": {
        "name": "casper",
        "version": "5.0.0"
      },
      "active": true
    },
    {
      "name": "custom-theme",
      "package": {
        "name": "custom-theme",
        "version": "1.2.0"
      },
      "active": false
    }
  ]
}
```

### Upload Theme

**Upload a theme ZIP file:**
```bash
curl "${GHOST_API_URL}/ghost/api/admin/themes/upload/" \
  -H "Authorization: Ghost ${TOKEN}" \
  -F "file=@/path/to/theme.zip"
```

**Response:**
```json
{
  "themes": [
    {
      "name": "new-theme",
      "package": {
        "name": "new-theme",
        "version": "1.0.0"
      },
      "active": false,
      "warnings": []
    }
  ]
}
```

**Upload with activation:**
```bash
curl "${GHOST_API_URL}/ghost/api/admin/themes/upload/" \
  -H "Authorization: Ghost ${TOKEN}" \
  -F "file=@/path/to/theme.zip" \
  -F "activate=true"
```

**Validation:**
- ZIP must contain valid Ghost theme
- `package.json` required with name and version
- Ghost version compatibility checked
- Handlebars templates validated

### Activate Theme

**Switch to a different theme:**
```bash
curl -X PUT \
  "${GHOST_API_URL}/ghost/api/admin/themes/${THEME_NAME}/activate/" \
  -H "Authorization: Ghost ${TOKEN}"
```

**Response:**
```json
{
  "themes": [
    {
      "name": "custom-theme",
      "package": {
        "name": "custom-theme",
        "version": "1.2.0"
      },
      "active": true
    }
  ]
}
```

**Important:**
- Theme must already be installed
- Only one theme can be active at a time
- **Change is immediate** - site appearance updates instantly
- Previous theme is deactivated automatically

### Delete Theme

**Remove an installed theme:**
```bash
curl -X DELETE \
  "${GHOST_API_URL}/ghost/api/admin/themes/${THEME_NAME}/" \
  -H "Authorization: Ghost ${TOKEN}"
```

**Response:** `204 No Content`

**Restrictions:**
- Cannot delete the currently active theme
- Must switch to different theme first
- Deletion is permanent (no undo)

### Download Theme

**Export installed theme as ZIP:**
```bash
curl "${GHOST_API_URL}/ghost/api/admin/themes/${THEME_NAME}/download/" \
  -H "Authorization: Ghost ${TOKEN}" \
  -o theme-backup.zip
```

**Use cases:**
- Backup before updates
- Clone theme for customization
- Transfer theme between sites

## Workflows

### Deploy Custom Theme

**1. Prepare theme ZIP file**
```bash
cd my-custom-theme/
zip -r theme.zip . -x "*.git*" -x "node_modules/*"
```

**2. Upload and activate**
```bash
# Upload
curl -F "file=@theme.zip" -F "activate=true" \
  "${GHOST_API_URL}/ghost/api/admin/themes/upload/" \
  -H "Authorization: Ghost ${TOKEN}"
```

**3. Verify activation**
```bash
# Check active theme
curl "${GHOST_API_URL}/ghost/api/admin/themes/" \
  -H "Authorization: Ghost ${TOKEN}" \
  | jq '.themes[] | select(.active==true)'
```

### Switch Between Themes

**Safe theme switching with rollback capability:**

**1. List available themes**
```bash
curl "${GHOST_API_URL}/ghost/api/admin/themes/" \
  -H "Authorization: Ghost ${TOKEN}" \
  | jq '.themes[] | {name, active}'
```

**2. Note current active theme** (for rollback)
```bash
CURRENT_THEME=$(curl "${GHOST_API_URL}/ghost/api/admin/themes/" \
  -H "Authorization: Ghost ${TOKEN}" \
  | jq -r '.themes[] | select(.active==true) | .name')
echo "Current theme: $CURRENT_THEME"
```

**3. Activate new theme**
```bash
curl -X PUT \
  "${GHOST_API_URL}/ghost/api/admin/themes/new-theme/activate/" \
  -H "Authorization: Ghost ${TOKEN}"
```

**4. Test site** - Check frontend in browser

**5. Rollback if needed**
```bash
# If issues, switch back
curl -X PUT \
  "${GHOST_API_URL}/ghost/api/admin/themes/${CURRENT_THEME}/activate/" \
  -H "Authorization: Ghost ${TOKEN}"
```

### Update Existing Theme

**1. Backup current version**
```bash
curl "${GHOST_API_URL}/ghost/api/admin/themes/my-theme/download/" \
  -H "Authorization: Ghost ${TOKEN}" \
  -o my-theme-backup.zip
```

**2. Upload new version**
```bash
# Ghost will overwrite if same name
curl -F "file=@my-theme-v2.zip" \
  "${GHOST_API_URL}/ghost/api/admin/themes/upload/" \
  -H "Authorization: Ghost ${TOKEN}"
```

**3. Activate updated theme**
```bash
curl -X PUT \
  "${GHOST_API_URL}/ghost/api/admin/themes/my-theme/activate/" \
  -H "Authorization: Ghost ${TOKEN}"
```

## Error Handling

### Theme Validation Errors

**Invalid theme structure:**
```json
{
  "errors": [
    {
      "message": "Theme is not compatible with this version of Ghost",
      "context": "package.json engines.ghost: >=4.0.0",
      "type": "ValidationError"
    }
  ]
}
```

**Missing required files:**
```json
{
  "errors": [
    {
      "message": "Theme is missing required files",
      "context": "index.hbs is required",
      "type": "ValidationError"
    }
  ]
}
```

**Handlebars syntax errors:**
```json
{
  "errors": [
    {
      "message": "Template compilation failed",
      "context": "index.hbs line 42",
      "type": "ThemeValidationError"
    }
  ]
}
```

### Common Issues

**"Theme not found"**
- Theme name doesn't match installed themes
- Check theme list first
- Theme names are case-sensitive

**"Cannot delete active theme"**
- Switch to different theme first
- Then delete the theme

**"Theme already exists"**
- Upload overwrites existing theme with same name
- Consider versioning in package.json

**"Invalid ZIP file"**
- Ensure ZIP contains theme files at root (not nested in folder)
- Use `zip -r theme.zip .` from theme directory

## Best Practices

### Development Workflow

**1. Local development**
```bash
# Work on theme locally
cd my-theme/
ghost develop  # Test locally
```

**2. Create release**
```bash
# Update version in package.json
npm version patch

# Create production ZIP
zip -r ../my-theme-v1.2.0.zip . \
  -x "*.git*" \
  -x "node_modules/*" \
  -x ".DS_Store"
```

**3. Deploy to staging**
```bash
# Upload to staging Ghost site
GHOST_API_URL="https://staging.example.com" \
curl -F "file=@my-theme-v1.2.0.zip" -F "activate=true" ...
```

**4. Test thoroughly**
- Check all page types (home, post, page, tags, authors)
- Test responsive layouts
- Verify assets load correctly

**5. Deploy to production**
```bash
# Backup current theme first
curl "${GHOST_API_URL}/ghost/api/admin/themes/current-theme/download/" ...

# Upload and activate
GHOST_API_URL="https://example.com" \
curl -F "file=@my-theme-v1.2.0.zip" -F "activate=true" ...
```

### Version Management

**Use semantic versioning in package.json:**
```json
{
  "name": "my-theme",
  "version": "1.2.0"
}
```

**Keep backups:**
- Download theme before updates
- Store versioned ZIPs externally
- Use git for theme source code

**Test before activation:**
- Upload theme first (don't activate)
- Review warnings/errors
- Activate only if valid

### Security

**Theme code can:**
- Execute Handlebars helpers
- Access Ghost data (posts, tags, authors, etc.)
- Include custom CSS/JS
- Modify site appearance

**Cannot:**
- Access Ghost API directly (no API keys in themes)
- Execute server-side code (only Handlebars)
- Modify Ghost core
- Access other themes

**Best practices:**
- Review third-party themes before installation
- Keep themes updated (security patches)
- Remove unused themes
- Use trusted theme sources only

## Theme Validation

**Validate themes before uploading using official Ghost validator (gscan).**

### Why Validate?

**Catch errors before deployment:**
- Missing required files
- Invalid Handlebars syntax
- Incompatible Ghost version
- Deprecated helper usage
- Accessibility issues

**Same validator used by:**
- Ghost Admin (when uploading themes)
- Ghost Marketplace (theme submissions)
- Official Ghost development

### Using theme-validator.js

**Basic validation:**
```bash
cd ghost-cms-skill/scripts

# Validate theme directory
node theme-validator.js ~/themes/my-theme/

# Validate ZIP file
node theme-validator.js theme.zip
```

**Options:**
```bash
# Target specific Ghost version
node theme-validator.js theme.zip --version v5
node theme-validator.js theme.zip --version v6

# JSON output for automation
node theme-validator.js theme.zip --json

# Show only blocking errors
node theme-validator.js theme.zip --errors-only
```

### Validation Levels

**Errors (must fix):**
- Missing required files (package.json, index.hbs, post.hbs)
- Invalid Handlebars syntax
- Invalid package.json format
- Incompatible Ghost version
- **Theme will be rejected on upload**

**Warnings (should fix):**
- Deprecated Ghost helpers
- Accessibility issues
- Missing recommended files
- **Theme will upload but may have issues**

**Recommendations (nice to have):**
- Performance optimizations
- Best practices
- Modern Ghost features
- **Theme works fine, but could be better**

### Example Output

**Valid theme:**
```
🔍 Validating theme: my-theme.zip
   Target: Ghost v5

✅ Theme is valid! Safe to upload.
   Note: 2 warning(s) found - consider fixing for best compatibility.
```

**Theme with errors:**
```
🔍 Validating theme: my-theme.zip
   Target: Ghost v5

❌ Errors (2):
   These must be fixed before uploading:

   • Templates must contain valid Handlebars
     → post.hbs is missing

   • package.json engines.ghost is required
     → Add "engines": {"ghost": ">=5.0.0"}

❌ Validation failed (2 error(s) must be fixed)
```

### Development Workflow

**Safe theme deployment:**
```bash
# 1. Validate during development
node theme-validator.js ~/themes/my-theme/

# 2. Fix any errors
# ...edit theme files...

# 3. Re-validate
node theme-validator.js ~/themes/my-theme/

# 4. Package when valid
cd ~/themes/my-theme/
zip -r ../my-theme.zip . -x "*.git*" -x "node_modules/*"

# 5. Upload with confidence
node theme-manager.js upload ../my-theme.zip
```

### CI/CD Integration

**Automated validation in CI/CD:**
```bash
#!/bin/bash
# validate-and-deploy.sh

# Validate theme
node theme-validator.js theme.zip --json > validation.json

# Check exit code
if [ $? -eq 0 ]; then
  echo "✅ Theme valid - deploying"
  node theme-manager.js upload theme.zip --activate
else
  echo "❌ Theme validation failed"
  cat validation.json
  exit 1
fi
```

### Common Validation Errors

**Missing required files:**
```
Error: post.hbs is missing
Fix: Create post.hbs template
```

**Invalid package.json:**
```
Error: engines.ghost is required
Fix: Add "engines": {"ghost": ">=5.0.0"} to package.json
```

**Deprecated helpers:**
```
Warning: {{tags}} is deprecated in index.hbs
Fix: Use {{#foreach tags}}...{{/foreach}} instead
```

**Invalid Handlebars:**
```
Error: Syntax error in default.hbs line 42
Fix: Check for unclosed {{#if}} or {{#foreach}} blocks
```

### What gscan Validates

**File structure:**
- Required files present (package.json, index.hbs, post.hbs)
- Valid ZIP structure (files at root, not nested in folder)
- Proper file organization

**package.json:**
- Required fields (name, version, engines.ghost)
- Valid JSON format
- Ghost version compatibility
- Recommended fields present

**Handlebars templates:**
- Valid syntax (no parse errors)
- Ghost helper usage (valid vs deprecated)
- Template structure
- Required helpers present

**Best practices:**
- Accessibility (alt text, semantic HTML)
- Performance (image sizes, asset loading)
- Modern Ghost features
- i18n support

### Exit Codes

**For automation:**
- `0` - Theme is valid (no errors)
- `1` - Theme has errors (must fix before upload)
- `2` - Invalid arguments or file not found

**Use in scripts:**
```bash
if node theme-validator.js theme.zip; then
  echo "Valid - proceeding"
else
  echo "Invalid - aborting"
  exit 1
fi
```

## Script Usage

**Using the theme-manager.js CLI:**

```bash
cd ghost-cms-skill/scripts

# List all themes
node theme-manager.js list

# Upload theme
node theme-manager.js upload /path/to/theme.zip

# Upload and activate
node theme-manager.js upload /path/to/theme.zip --activate

# Activate existing theme
node theme-manager.js activate theme-name

# Download theme backup
node theme-manager.js download theme-name theme-backup.zip

# Delete theme
node theme-manager.js delete theme-name

# Get current active theme
node theme-manager.js active
```

## Ghost(Pro) vs Self-Hosted

**Ghost(Pro):**
- Theme uploads enabled by default
- Storage managed by Ghost
- Automatic backups

**Self-hosted:**
- Ensure sufficient disk space
- Configure file upload limits in Nginx/Apache
- Manual backups recommended

## Limitations

**File size:**
- Default max: 10MB per theme ZIP
- Configure via Ghost config.json if needed

**Number of themes:**
- No hard limit
- Keep only needed themes (disk space)

**Theme compatibility:**
- Check `engines.ghost` in package.json
- Themes may break with major Ghost updates
- Test themes after Ghost upgrades

## Resources

**Official Ghost theme docs:**
- https://ghost.org/docs/themes/
- https://ghost.org/docs/themes/structure/
- https://ghost.org/docs/themes/helpers/

**Theme development:**
- https://ghost.org/docs/themes/helpers/
- https://ghost.org/docs/themes/handlebars/

**Free Ghost themes:**
- https://ghost.org/marketplace/
- https://github.com/topics/ghost-theme

### snippets/README.md

# Ghost Snippets Library

**Local snippet storage and management for Ghost CMS skill.**

## Understanding Ghost Snippets

### What Are Ghost Snippets?

**Ghost's native snippet feature** allows authors to save reusable content blocks in the Ghost editor:

- 📝 **Create once, reuse everywhere** - Save frequently-used content (signatures, CTAs, disclosures)
- 🎨 **Any content type** - Bookmarks, callouts, paragraphs, images, or any Lexical cards
- 📋 **Named and organized** - Give snippets descriptive names ("Signature", "Newsletter CTA", "Affiliate Disclosure")
- 🖱️ **Easy insertion** - Insert via Ghost editor UI (type `/` and select snippet)
- 💾 **Stored in Ghost database** - Part of your Ghost site, accessible to all authors

**Example Ghost snippets:**
- "Signature" - Author bio with social links
- "Book Insert" - Standard book review template
- "Newsletter Footer" - Subscription CTA with button
- "Disclosure" - Affiliate link disclaimer

### How Ghost Snippets Work

**Under the hood:**

1. **You create content** (e.g., a bookmark card for your Twitch profile)
2. **Save as snippet** via Ghost editor → "Save as snippet" → Name it "Signature"
3. **Ghost stores the Lexical cards** as a template in the database
4. **When inserted**, Ghost **copies** the cards into your post
5. **No reference remains** - the cards become independent

**Important:** Ghost snippets are **templates, not live references**. Updating a snippet doesn't update existing posts that used it.

**Lexical structure example:**

When you insert a snippet created from a bookmark, Ghost copies the bookmark card:

```json
{
  "type": "bookmark",
  "url": "https://www.twitch.tv/yourname",
  "metadata": { "title": "...", "description": "..." },
  "caption": "Follow me on Twitch!"
}
```

**No "snippet" card type exists** - snippets are just collections of regular Lexical cards.

---

## The Problem: API Limitation

### Ghost Admin API Restriction

**The Ghost Admin API blocks snippet access for integration tokens:**

```bash
GET /ghost/api/admin/snippets/
→ 403 Forbidden
```

**What this means:**

❌ **Cannot list snippets** - Can't see what snippets exist  
❌ **Cannot fetch snippet content** - Can't get the Lexical cards  
❌ **Cannot insert by reference** - Can't say "insert snippet 'Signature'"  
❌ **Cannot discover author's snippets** - If you have 12 snippets in Ghost, we can't access them programmatically  

**Why this limitation exists:**

- Integration tokens have restricted permissions (security feature)
- Snippets are considered author-specific content
- Only user authentication (logging in) can access snippets
- API integration tokens are meant for automated/programmatic use

**Impact:**

If you have existing snippets in Ghost (e.g., "Signature", "Book Insert", "Newsletter Footer"), you **cannot** programmatically:
- List them via API
- Fetch their content
- Use them when building posts programmatically

---

## 🔒 Security: External Storage

**Why snippets are stored outside the repository:**

1. **Defense in depth** - Even with `.gitignore`, keeping user data outside the repo is safer
2. **No accidental commits** - Impossible to commit user content to git
3. **Clear separation** - User data vs. source code isolation
4. **Secure permissions** - Files created with owner-only permissions (0600)
5. **Easy backup** - Standard user data directory (`~/.local/share/`)

**First-time setup:**
- On first use, you'll be prompted to configure snippet storage location
- Default: `~/.local/share/ghost-snippets/` (recommended)
- Custom locations supported via environment variable or configuration

**Configuration:**
```bash
# View current location
cat ~/.config/ghost/snippets-config.json

# Use custom location (temporary)
export GHOST_SNIPPETS_DIR="/path/to/snippets"

# Use custom location (permanent)
echo '{"libraryPath":"/path/to/snippets"}' > ~/.config/ghost/snippets-config.json
```

**Migration:**
- Existing snippets are automatically migrated from repository to external location
- Original files remain in `ghost-cms-skill/snippets/library/` (can be deleted manually)
- Examples remain in repository (safe to commit)

---

## The Solution: Local Snippet Library

This directory provides a **local snippet library** that replicates Ghost's snippet functionality for programmatic use:

**How it works:**

1. **Store snippets as JSON files** (same Lexical card format Ghost uses)
2. **Load snippets programmatically** in your code
3. **Inject into posts** when building content via API
4. **Version control** via git (bonus feature Ghost doesn't have!)

**Functionally equivalent to Ghost snippets:**
- ✅ Reusable content blocks
- ✅ Stored as Lexical card arrays
- ✅ Copied into posts (not referenced)
- ✅ Same card types Ghost uses

**Key difference:**
- Ghost snippets: Stored in Ghost database, accessible via editor UI
- Local snippets: Stored as JSON files, accessible via code/CLI

### Migrating Ghost Snippets to Local Library

**If you have existing snippets in Ghost**, use the automated snippet extractor!

#### **Automated Extraction (Recommended)**

**Quick Workflow:**

1. **Create extraction post in Ghost:**
   - Create a new draft post
   - For each snippet, add a paragraph: `SNIPPET: snippet-name`
   - Insert the snippet below it
   - Repeat for all snippets

2. **Run extractor:**
   ```bash
   # Credentials from env vars (optional)
   export GHOST_API_URL="YOUR_GHOST_URL"  # See SKILL.md for URL format
   export GHOST_ADMIN_KEY="your_admin_key"
   
   # Or from config files (auto-detected)
   # ~/.config/ghost/api_url and ~/.config/ghost/api_key
   
   node scripts/snippet-extractor.js your-post-slug
   ```

3. **Done!** All snippets saved to `library/`

**Example extraction post structure:**

```
SNIPPET: signature
[Insert your signature snippet here - will extract all cards]

SNIPPET: newsletter-footer
[Insert your newsletter footer snippet]

SNIPPET: book-review-header
[Insert your book review template]
```

**The extractor will:**
- ✅ Parse the post Lexical JSON
- ✅ Find each `SNIPPET: name` marker
- ✅ Extract all cards until the next marker
- ✅ Save each snippet as `library/snippet-name.json`
- ✅ Preserve exact Lexical card structure
- ✅ Work with any card types (bookmarks, callouts, buttons, etc.)

**Extractor commands:**

```bash
# Validate format (dry run)
node scripts/snippet-extractor.js my-snippets --validate

# Extract snippets
node scripts/snippet-extractor.js my-snippets

# Preview without saving
node scripts/snippet-extractor.js my-snippets --dry-run

# Verbose output
node scripts/snippet-extractor.js my-snippets --verbose

# Custom marker prefix
node scripts/snippet-extractor.js my-snippets --marker "--- SNIPPET:"

# Help
node scripts/snippet-extractor.js --help
```

**One-time setup:**
1. Open Ghost editor
2. Create draft "My Snippets"
3. Insert all your snippets with markers
4. Run extractor once
5. Delete draft (or keep for reference)

**After extraction:**
- ✅ All snippets in `library/`
- ✅ Programmatic access
- ✅ Git version control
- ✅ Use in automated post creation
- ⚠️ Must re-extract if Ghost snippets change

#### **Manual Extraction (Alternative)**

**Option 1: Via Ghost Editor**
1. Create test post, insert snippets individually
2. Fetch via API: `GET /posts/{id}?formats=lexical`
3. Extract cards from JSON manually
4. Save as snippet files

**Option 2: Database Access (Self-Hosted Only)**
1. Query Ghost `snippets` table
2. Extract Lexical content
3. Convert to JSON files

## Directory Structure

```
~/.local/share/ghost-snippets/  # Your snippet library (EXTERNAL)
├── signature.json               # Secure, owner-only permissions
├── cta-newsletter.json
└── disclosure.json

ghost-cms-skill/
├── snippets/
│   ├── README.md                # This file
│   ├── examples/                # Example snippets (safe to commit)
│   │   ├── signature-example.json
│   │   ├── callout-tip.json
│   │   └── button-cta.json
│   ├── ghost-snippet.js         # Snippet management CLI
│   └── snippet-config.js        # Configuration management
└── scripts/
    └── snippet-extractor.js     # Extract snippets from Ghost post

~/.config/ghost/
└── snippets-config.json         # Library location configuration
```

**🔒 Security Note:**  
Snippets are stored **OUTSIDE the repository** by default (`~/.local/share/ghost-snippets/`) to prevent accidental git commits and isolate user content from source code. This is a defense-in-depth security measure.

## Usage

### 1. Create a Snippet

**Save a Lexical fragment to library:**

```bash
# Create signature.json in library/
cat > snippets/library/signature.json << 'EOF'
[
  {
    "type": "paragraph",
    "children": [
      {
        "type": "extended-text",
        "text": "— Chris Giddings",
        "format": 2,
        "version": 1
      }
    ],
    "version": 1
  }
]
EOF
```

### 2. List Available Snippets

```bash
node snippets/ghost-snippet.js list
```

Output:
```
Available snippets:
  - signature
  - cta-newsletter
  - disclosure
```

### 3. Preview a Snippet

```bash
node snippets/ghost-snippet.js preview signature
```

### 4. Inject Snippet into Post

**Method A: Via CLI (creates new post with snippet)**
```bash
node snippets/ghost-snippet.js inject signature \
  --title "New Post with Signature" \
  --content "Main content here"
```

**Method B: Programmatically (JavaScript)**
```javascript
import { loadSnippet, injectSnippet } from './snippets/ghost-snippet.js';

// Load snippet
const signature = loadSnippet('signature');

// Build post content with snippet
const lexicalContent = {
  root: {
    children: [
      createParagraph("Main content here"),
      ...signature,  // Inject snippet
      createParagraph("More content")
    ],
    type: "root",
    version: 1
  }
};

// Create post via Ghost API
```

## Snippet Format

Snippets are **Lexical card arrays** - JSON arrays of Lexical card objects.

**Simple snippet (one card):**
```json
[
  {
    "type": "paragraph",
    "children": [{
      "type": "extended-text",
      "text": "Hello world",
      "version": 1
    }],
    "version": 1
  }
]
```

**Complex snippet (multiple cards):**
```json
[
  {
    "type": "callout",
    "version": 1,
    "calloutText": "<p><span>💡 Pro Tip</span></p>",
    "calloutEmoji": "💡",
    "backgroundColor": "blue"
  },
  {
    "type": "horizontalrule",
    "version": 1
  }
]
```

## Creating Snippets from Existing Content

**Extract from a Ghost post:**

1. Fetch post with lexical format:
```bash
curl "${GHOST_API_URL}/ghost/api/admin/posts/${POST_ID}/?formats=lexical" \
  -H "Authorization: Ghost ${GHOST_ADMIN_KEY}" \
  | jq '.posts[0].lexical | fromjson | .root.children[2:4]' \
  > snippets/library/my-snippet.json
```

2. Save the cards you want to reuse

3. Use in future posts!

## Common Snippet Patterns

### Newsletter CTA
```json
[
  {
    "type": "callout",
    "calloutText": "<p><span>📧 Enjoying this content?</span></p>",
    "calloutEmoji": "📧",
    "backgroundColor": "blue"
  },
  {
    "type": "button",
    "buttonText": "Subscribe to Newsletter",
    "buttonUrl": "/subscribe",
    "alignment": "center",
    "version": 1
  }
]
```

### Disclosure
```json
[
  {
    "type": "callout",
    "calloutText": "<p><span>Disclosure: This post may contain affiliate links.</span></p>",
    "calloutEmoji": "ℹ️",
    "backgroundColor": "grey"
  }
]
```

### Author Signature
```json
[
  {
    "type": "horizontalrule",
    "version": 1
  },
  {
    "type": "paragraph",
    "children": [{
      "type": "extended-text",
      "text": "— Your Name",
      "format": 2,
      "version": 1
    }],
    "version": 1
  }
]
```

### Table of Contents Placeholder
```json
[
  {
    "type": "callout",
    "calloutText": "<p><span>📋 Table of Contents</span></p>",
    "calloutEmoji": "📋",
    "backgroundColor": "white"
  }
]
```

## Best Practices

**1. Use Descriptive Names**
- ✅ `disclosure-affiliate.json`
- ✅ `cta-newsletter-footer.json`
- ❌ `snippet1.json`

**2. Include Comments in Lexical**
```json
[
  {
    "type": "paragraph",
    "children": [{
      "type": "extended-text",
      "text": "<!-- SNIPPET: Author signature - last updated 2026-02-10 -->",
      "version": 1
    }]
  }
]
```

**3. Version Your Snippets**
- Use git to track changes
- Date snippets when they change significantly
- `signature-2026.json` vs `signature-2025.json`

**4. Test Before Using**
- Preview snippets with `ghost-snippet.js preview`
- Test in draft posts first
- Verify rendering in Ghost Admin

**5. Keep Snippets Atomic**
- One purpose per snippet
- Combine in code if needed
- Easier to maintain and reuse

## Advanced: Snippet Variables

**Problem:** Snippets are static, but sometimes you need dynamic content.

**Solution:** Use template placeholders + string replacement:

**Template snippet (cta-product.json):**
```json
[
  {
    "type": "product",
    "productTitle": "<span>{{PRODUCT_NAME}}</span>",
    "productDescription": "<p>{{PRODUCT_DESC}}</p>",
    "productUrl": "{{PRODUCT_URL}}",
    "version": 1
  }
]
```

**Replace in code:**
```javascript
let snippet = loadSnippet('cta-product');
let rendered = JSON.stringify(snippet)
  .replace('{{PRODUCT_NAME}}', 'My Product')
  .replace('{{PRODUCT_DESC}}', 'Amazing product description')
  .replace('{{PRODUCT_URL}}', 'https://example.com/buy');
snippet = JSON.parse(rendered);
```

## Limitations

**Not the same as Ghost snippets:**
- Ghost snippets are stored in Ghost database
- Local snippets are just JSON files
- No UI integration (command-line only)
- Must be manually synced across machines

**Workarounds:**
- Store snippets in git (version control + sync)
- Share snippet library across team
- Export/import snippet packs

## Migration Path

**If Ghost adds API snippet support in the future:**

The local snippet format is compatible! You can:
1. Upload snippets to Ghost via API
2. Continue using local snippets as backup
3. Gradually migrate to Ghost-native snippets

---

**See:** `ghost-snippet.js` for CLI commands  
**Examples:** `examples/` directory  
**Issue:** [#13](https://github.com/chrisagiddings/moltbot-ghost-skill/issues/13)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chrisagiddings",
  "slug": "ghost-cms",
  "displayName": "Ghost CMS",
  "latest": {
    "version": "0.1.8",
    "publishedAt": 1770833701737,
    "commit": "https://github.com/openclaw/skills/commit/eb3ba1bc3d4dd364aae0177d055c649ebd4da605"
  },
  "history": [
    {
      "version": "0.1.5",
      "publishedAt": 1770829186604,
      "commit": "https://github.com/openclaw/skills/commit/731f53ae1266a113e407fff71c12263209aa93b8"
    },
    {
      "version": "0.1.1",
      "publishedAt": 1770784752793,
      "commit": "https://github.com/openclaw/skills/commit/7f5bdc0b692bb4919a498e027656f570bb313c02"
    }
  ]
}
```

### package.json

```json
{
  "name": "ghost-cms-skill",
  "version": "0.1.8",
  "description": "Comprehensive Ghost CMS integration for creating, publishing, scheduling, and managing blog content",
  "author": "Chris Giddings",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/chrisagiddings/moltbot-ghost-skill.git"
  },
  "keywords": [
    "ghost",
    "cms",
    "blog",
    "content",
    "publishing",
    "moltbot"
  ]
}
```

### scripts/ghost-api.js

```javascript
#!/usr/bin/env node

import jwt from 'jsonwebtoken';
import https from 'https';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));

// Read credentials
const configDir = path.join(process.env.HOME, '.config', 'ghost');
const apiKey = fs.readFileSync(path.join(configDir, 'api_key'), 'utf8').trim();
const apiUrl = fs.readFileSync(path.join(configDir, 'api_url'), 'utf8').trim();

// Split key into id and secret
const [keyId, keySecret] = apiKey.split(':');

// Generate JWT token
function generateToken() {
  const payload = {
    iat: Math.floor(Date.now() / 1000),
    exp: Math.floor(Date.now() / 1000) + 300, // 5 minutes
    aud: '/admin/'
  };
  
  return jwt.sign(payload, Buffer.from(keySecret, 'hex'), {
    algorithm: 'HS256',
    keyid: keyId,
    header: {
      kid: keyId
    }
  });
}

// Validate endpoint to prevent URL injection
function validateEndpoint(endpoint) {
  // Must start with /
  if (!endpoint.startsWith('/')) {
    throw new Error('Invalid endpoint: must start with /');
  }
  
  // Must not contain path traversal sequences
  if (endpoint.includes('..') || endpoint.includes('//')) {
    throw new Error('Invalid endpoint: path traversal not allowed');
  }
  
  // Must only contain valid URL path characters
  const validPathRegex = /^\/[\w\-\/.?=&%]*$/;
  if (!validPathRegex.test(endpoint)) {
    throw new Error('Invalid endpoint: contains invalid characters');
  }
  
  return endpoint;
}

// Make API request
function ghostApi(endpoint, method = 'GET', data = null) {
  const token = generateToken();
  const validatedEndpoint = validateEndpoint(endpoint);
  const url = new URL(`${apiUrl}/ghost/api/admin${validatedEndpoint}`);
  
  const options = {
    method,
    headers: {
      'Authorization': `Ghost ${token}`,
      'Content-Type': 'application/json',
      'Accept-Version': 'v5.0'
    }
  };
  
  return new Promise((resolve, reject) => {
    const req = https.request(url, options, (res) => {
      let body = '';
      res.on('data', chunk => body += chunk);
      res.on('end', () => {
        try {
          resolve(JSON.parse(body));
        } catch (e) {
          reject(new Error(`Invalid JSON: ${body}`));
        }
      });
    });
    
    req.on('error', reject);
    
    if (data) {
      req.write(JSON.stringify(data));
    }
    
    req.end();
  });
}

// CLI usage
const endpoint = process.argv[2] || '/site/';

ghostApi(endpoint)
  .then(result => console.log(JSON.stringify(result, null, 2)))
  .catch(err => {
    console.error('Error:', err.message);
    process.exit(1);
  });
```

### scripts/ghost-crud.js

```javascript
#!/usr/bin/env node

/**
 * Ghost CMS CRUD Operations
 * All operations use Lexical format for content
 */

import jwt from 'jsonwebtoken';
import https from 'https';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { textToLexical, structuredToLexical, stringifyLexical } from './lexical-builder.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));

// Read credentials
const configDir = path.join(process.env.HOME, '.config', 'ghost');
const apiKey = fs.readFileSync(path.join(configDir, 'api_key'), 'utf8').trim();
const apiUrl = fs.readFileSync(path.join(configDir, 'api_url'), 'utf8').trim();

// Split key into id and secret
const [keyId, keySecret] = apiKey.split(':');

// Validate post ID or slug to prevent path traversal in API endpoints
function validatePostIdentifier(identifier) {
  if (!identifier || typeof identifier !== 'string') {
    throw new Error('Post identifier is required and must be a string');
  }
  
  // Prevent path traversal sequences
  if (identifier.includes('..') || identifier.includes('//')) {
    throw new Error('Invalid identifier: path traversal not allowed');
  }
  
  // Ghost post IDs are 24-char hex, slugs are alphanumeric + hyphens
  // Allow alphanumeric, hyphens, underscores (for slugs and IDs)
  const validIdRegex = /^[\w\-]+$/;
  if (!validIdRegex.test(identifier)) {
    throw new Error('Invalid identifier: only alphanumeric, hyphens, and underscores allowed');
  }
  
  // Validate length (Ghost IDs are 24 chars, slugs typically < 200)
  if (identifier.length === 0 || identifier.length > 200) {
    throw new Error('Invalid identifier: must be 1-200 characters');
  }
  
  return identifier;
}

// Generate JWT token
function generateToken() {
  const payload = {
    iat: Math.floor(Date.now() / 1000),
    exp: Math.floor(Date.now() / 1000) + 300, // 5 minutes
    aud: '/admin/'
  };
  
  return jwt.sign(payload, Buffer.from(keySecret, 'hex'), {
    algorithm: 'HS256',
    keyid: keyId,
    header: {
      kid: keyId
    }
  });
}

// Make API request
function ghostApi(endpoint, method = 'GET', data = null) {
  const token = generateToken();
  const url = new URL(`${apiUrl}/ghost/api/admin${endpoint}`);
  
  const options = {
    method,
    headers: {
      'Authorization': `Ghost ${token}`,
      'Content-Type': 'application/json',
      'Accept-Version': 'v5.0'
    }
  };
  
  return new Promise((resolve, reject) => {
    const req = https.request(url, options, (res) => {
      let body = '';
      res.on('data', chunk => body += chunk);
      res.on('end', () => {
        try {
          resolve({ status: res.statusCode, data: JSON.parse(body) });
        } catch (e) {
          reject(new Error(`Invalid JSON: ${body}`));
        }
      });
    });
    
    req.on('error', reject);
    
    if (data) {
      req.write(JSON.stringify(data));
    }
    
    req.end();
  });
}

// CREATE - Create a new post with Lexical content
async function createPost(title, content, options = {}) {
  const {
    status = 'draft',
    tags = [],
    featured = false,
    visibility = 'public'
  } = options;

  // Convert text to Lexical if it's a string
  let lexicalContent;
  if (typeof content === 'string') {
    lexicalContent = textToLexical(content);
  } else if (Array.isArray(content)) {
    lexicalContent = structuredToLexical(content);
  } else {
    lexicalContent = content; // Already Lexical format
  }

  const postData = {
    posts: [{
      title,
      lexical: stringifyLexical(lexicalContent),
      status,
      tags: tags.map(tag => ({ name: tag })),
      featured,
      visibility
    }]
  };

  const result = await ghostApi('/posts/', 'POST', postData);
  return result.data.posts[0];
}

// READ - Get post(s)
async function readPost(slugOrId, asHtml = true) {
  // CRITICAL: Validate identifier to prevent path traversal in API endpoint
  const validatedId = validatePostIdentifier(slugOrId);
  const formats = asHtml ? '?formats=html' : '';
  const result = await ghostApi(`/posts/${validatedId}/${formats}`);
  return result.data.posts[0];
}

async function listPosts(filter = '', limit = 15) {
  const params = new URLSearchParams({ limit });
  if (filter) params.append('filter', filter);
  
  const result = await ghostApi(`/posts/?${params}`);
  return result.data.posts;
}

// UPDATE - Update post with Lexical content
async function updatePost(postId, updates) {
  // CRITICAL: Validate identifier to prevent path traversal in API endpoint
  const validatedId = validatePostIdentifier(postId);
  
  // If content is provided, convert to Lexical
  if (updates.content) {
    let lexicalContent;
    if (typeof updates.content === 'string') {
      lexicalContent = textToLexical(updates.content);
    } else if (Array.isArray(updates.content)) {
      lexicalContent = structuredToLexical(updates.content);
    } else {
      lexicalContent = updates.content; // Already Lexical
    }
    updates.lexical = stringifyLexical(lexicalContent);
    delete updates.content;
  }

  const postData = {
    posts: [updates]
  };

  const result = await ghostApi(`/posts/${validatedId}/`, 'PUT', postData);
  return result.data.posts[0];
}

// DELETE - Delete a post
async function deletePost(postId) {
  // CRITICAL: Validate identifier to prevent path traversal in API endpoint
  const validatedId = validatePostIdentifier(postId);
  const result = await ghostApi(`/posts/${validatedId}/`, 'DELETE');
  return result;
}

// PUBLISH - Publish a draft
async function publishPost(postId) {
  return updatePost(postId, {
    status: 'published',
    published_at: null
  });
}

// SCHEDULE - Schedule a post
async function schedulePost(postId, publishDate) {
  return updatePost(postId, {
    status: 'scheduled',
    published_at: publishDate.toISOString()
  });
}

// CLI usage
if (import.meta.url === `file://${process.argv[1]}`) {
  const command = process.argv[2];
  
  (async () => {
    try {
      switch (command) {
        case 'create': {
          const title = process.argv[3];
          const content = process.argv[4];
          if (!title || !content) {
            console.error('Usage: ghost-crud.js create "Title" "Content"');
            process.exit(1);
          }
          const post = await createPost(title, content);
          console.log('Created post:');
          console.log(JSON.stringify(post, null, 2));
          break;
        }
        
        case 'read': {
          const slugOrId = process.argv[3];
          if (!slugOrId) {
            console.error('Usage: ghost-crud.js read <slug-or-id>');
            process.exit(1);
          }
          const post = await readPost(slugOrId);
          console.log(JSON.stringify(post, null, 2));
          break;
        }
        
        case 'list': {
          const filter = process.argv[3] || '';
          const posts = await listPosts(filter);
          console.log(`Found ${posts.length} posts:`);
          posts.forEach(post => {
            console.log(`- [${post.status}] ${post.title} (${post.id})`);
          });
          break;
        }
        
        case 'update': {
          const postId = process.argv[3];
          const content = process.argv[4];
          if (!postId || !content) {
            console.error('Usage: ghost-crud.js update <post-id> "New content"');
            process.exit(1);
          }
          const post = await updatePost(postId, { content });
          console.log('Updated post:');
          console.log(JSON.stringify(post, null, 2));
          break;
        }
        
        case 'delete': {
          const postId = process.argv[3];
          if (!postId) {
            console.error('Usage: ghost-crud.js delete <post-id>');
            process.exit(1);
          }
          await deletePost(postId);
          console.log(`Deleted post ${postId}`);
          break;
        }
        
        case 'publish': {
          const postId = process.argv[3];
          if (!postId) {
            console.error('Usage: ghost-crud.js publish <post-id>');
            process.exit(1);
          }
          const post = await publishPost(postId);
          console.log('Published post:');
          console.log(JSON.stringify(post, null, 2));
          break;
        }
        
        case 'schedule': {
          const postId = process.argv[3];
          const dateStr = process.argv[4];
          if (!postId || !dateStr) {
            console.error('Usage: ghost-crud.js schedule <post-id> "2026-02-10T09:00:00Z"');
            process.exit(1);
          }
          const publishDate = new Date(dateStr);
          const post = await schedulePost(postId, publishDate);
          console.log('Scheduled post:');
          console.log(JSON.stringify(post, null, 2));
          break;
        }
        
        default:
          console.error('Unknown command. Available: create, read, list, update, delete, publish, schedule');
          process.exit(1);
      }
    } catch (error) {
      console.error('Error:', error.message);
      process.exit(1);
    }
  })();
}

// Export for use as module
export {
  createPost,
  readPost,
  listPosts,
  updatePost,
  deletePost,
  publishPost,
  schedulePost
};
```

### scripts/lexical-builder.js

```javascript
#!/usr/bin/env node

/**
 * Lexical Content Builder for Ghost CMS
 * Converts structured content to Ghost's Lexical format
 */

/**
 * Create a text node
 */
function createTextNode(text, format = 0) {
  return {
    detail: 0,
    format,
    mode: "normal",
    style: "",
    text,
    type: "extended-text",
    version: 1
  };
}

/**
 * Create a paragraph
 */
function createParagraph(text, format = 0) {
  return {
    children: [createTextNode(text, format)],
    direction: "ltr",
    format: "",
    indent: 0,
    type: "paragraph",
    version: 1
  };
}

/**
 * Create a heading
 */
function createHeading(text, level = 2, format = 1) {
  return {
    children: [createTextNode(text, format)],
    direction: "ltr",
    format: "",
    indent: 0,
    type: "heading",
    version: 1,
    tag: `h${level}`
  };
}

/**
 * Build complete Lexical document
 */
function buildLexical(children) {
  return {
    root: {
      children,
      direction: "ltr",
      format: "",
      indent: 0,
      type: "root",
      version: 1
    }
  };
}

/**
 * Convert simple text to Lexical (paragraphs separated by double newlines)
 */
function textToLexical(text) {
  const paragraphs = text.split('\n\n').filter(p => p.trim());
  const children = paragraphs.map(para => createParagraph(para.trim()));
  return buildLexical(children);
}

/**
 * Convert structured content to Lexical
 * 
 * @param {Array} content - Array of content blocks
 * @returns {Object} Lexical document
 * 
 * Example:
 * [
 *   { type: 'h2', text: 'Main Heading' },
 *   { type: 'p', text: 'First paragraph' },
 *   { type: 'h3', text: 'Subheading' },
 *   { type: 'p', text: 'Second paragraph', bold: true }
 * ]
 */
function structuredToLexical(content) {
  const children = content.map(block => {
    const format = block.bold && block.italic ? 3 : block.bold ? 1 : block.italic ? 2 : 0;
    
    if (block.type === 'p') {
      return createParagraph(block.text, format);
    } else if (block.type.startsWith('h')) {
      const level = parseInt(block.type.substring(1));
      return createHeading(block.text, level, format);
    } else {
      // Default to paragraph
      return createParagraph(block.text, format);
    }
  });
  
  return buildLexical(children);
}

/**
 * Stringify Lexical for Ghost API
 */
function stringifyLexical(lexicalDoc) {
  return JSON.stringify(lexicalDoc);
}

// CLI usage
if (import.meta.url === `file://${process.argv[1]}`) {
  const mode = process.argv[2] || 'text';
  
  if (mode === 'text') {
    // Simple text mode
    const text = process.argv.slice(3).join(' ');
    if (!text) {
      console.error('Usage: lexical-builder.js text "Your text here"');
      process.exit(1);
    }
    const lexical = textToLexical(text);
    console.log(stringifyLexical(lexical));
  } else if (mode === 'structured') {
    // Structured mode - expects JSON input
    const jsonInput = process.argv.slice(3).join(' ');
    if (!jsonInput) {
      console.error('Usage: lexical-builder.js structured \'[{"type":"h2","text":"Title"},{"type":"p","text":"Content"}]\'');
      process.exit(1);
    }
    try {
      const content = JSON.parse(jsonInput);
      const lexical = structuredToLexical(content);
      console.log(stringifyLexical(lexical));
    } catch (e) {
      console.error('Invalid JSON:', e.message);
      process.exit(1);
    }
  } else if (mode === 'example') {
    // Show example
    const example = [
      { type: 'h2', text: 'Main Heading' },
      { type: 'p', text: 'This is a normal paragraph.' },
      { type: 'h3', text: 'Subheading' },
      { type: 'p', text: 'This is bold text.', bold: true },
      { type: 'p', text: 'This is italic text.', italic: true },
      { type: 'p', text: 'This is bold and italic.', bold: true, italic: true }
    ];
    const lexical = structuredToLexical(example);
    console.log('Example structured content:');
    console.log(JSON.stringify(example, null, 2));
    console.log('\nResulting Lexical:');
    console.log(JSON.stringify(lexical, null, 2));
  } else {
    console.error('Unknown mode. Use: text, structured, or example');
    process.exit(1);
  }
}

/**
 * Create a button card
 * @param {string} buttonText - Button label
 * @param {string} buttonUrl - Link destination
 * @param {string} alignment - "left" or "center" (default: "center")
 */
function createButtonCard(buttonText, buttonUrl, alignment = "center") {
  return {
    type: "button",
    version: 1,
    buttonText,
    alignment,
    buttonUrl
  };
}

/**
 * Create a toggle (collapsible) card
 * @param {string} heading - Toggle header/title
 * @param {string} content - Collapsible content (HTML)
 */
function createToggleCard(heading, content) {
  return {
    type: "toggle",
    version: 1,
    heading: `<span style="white-space: pre-wrap;">${heading}</span>`,
    content: `<p dir="ltr"><span style="white-space: pre-wrap;">${content}</span></p>`
  };
}

/**
 * Create a video card
 * @param {string} src - Video file URL
 * @param {object} options - Optional settings
 */
function createVideoCard(src, options = {}) {
  return {
    type: "video",
    version: 1,
    src,
    caption: options.caption ? `<p dir="ltr"><span style="white-space: pre-wrap;">${options.caption}</span></p>` : "",
    fileName: options.fileName || "",
    mimeType: options.mimeType || "",
    width: options.width || null,
    height: options.height || null,
    duration: options.duration || 0,
    thumbnailSrc: options.thumbnailSrc || "",
    customThumbnailSrc: options.customThumbnailSrc || "",
    thumbnailWidth: options.thumbnailWidth || null,
    thumbnailHeight: options.thumbnailHeight || null,
    cardWidth: options.cardWidth || "regular",
    loop: options.loop || false
  };
}

/**
 * Create an audio card
 * @param {string} src - Audio file URL
 * @param {string} title - Audio title
 * @param {object} options - Optional settings
 */
function createAudioCard(src, title, options = {}) {
  return {
    type: "audio",
    version: 1,
    duration: options.duration || 0,
    mimeType: options.mimeType || "audio/mpeg",
    src,
    title,
    thumbnailSrc: options.thumbnailSrc || ""
  };
}

/**
 * Create a file download card
 * @param {string} src - File URL
 * @param {string} fileTitle - Display title
 * @param {object} options - Optional settings
 */
function createFileCard(src, fileTitle, options = {}) {
  return {
    type: "file",
    src,
    fileTitle,
    fileCaption: options.fileCaption || "",
    fileName: options.fileName || "",
    fileSize: options.fileSize || 0
  };
}

/**
 * Create a product card
 * @param {string} title - Product name
 * @param {string} description - Product description
 * @param {object} options - Optional settings
 */
function createProductCard(title, description, options = {}) {
  return {
    type: "product",
    version: 1,
    productImageSrc: options.imageSrc || "",
    productImageWidth: options.imageWidth || null,
    productImageHeight: options.imageHeight || null,
    productTitle: `<span style="white-space: pre-wrap;">${title}</span>`,
    productDescription: `<p dir="ltr"><span style="white-space: pre-wrap;">${description}</span></p>`,
    productRatingEnabled: options.ratingEnabled || false,
    productStarRating: options.starRating || 5,
    productButtonEnabled: options.buttonEnabled || false,
    productButton: options.buttonText || "",
    productUrl: options.productUrl || ""
  };
}

/**
 * Create a paywall divider
 */
function createPaywallCard() {
  return {
    type: "paywall",
    version: 1
  };
}

/**
 * Create an embed card
 * @param {string} url - URL to embed (YouTube, Spotify, Twitter, etc.)
 * 
 * Note: Ghost will automatically fetch oEmbed metadata when the post is created.
 * This creates a minimal structure that Ghost will populate.
 */
function createEmbedCard(url) {
  return {
    type: "embed",
    version: 1,
    url,
    embedType: "",  // Ghost will populate this
    html: "",        // Ghost will populate this
    metadata: {},    // Ghost will populate this
    caption: ""
  };
}

/**
 * Load and inject a snippet into Lexical content
 * @param {string} snippetName - Name of snippet from library
 * @param {Object} lexicalDoc - Existing Lexical document
 * @param {string} position - 'start', 'end', or number
 * @returns {Object} Updated Lexical document
 */
async function injectSnippetFromLibrary(snippetName, lexicalDoc, position = 'end') {
  // Dynamic import of snippet manager
  const { loadSnippet, injectSnippet } = await import('../snippets/ghost-snippet.js');
  
  const snippet = loadSnippet(snippetName);
  return injectSnippet(snippet, lexicalDoc, position);
}

/**
 * Build Lexical document with snippet at end
 * @param {Array} content - Main content cards
 * @param {string} snippetName - Snippet to append
 * @returns {Object} Complete Lexical document
 */
async function buildLexicalWithSnippet(content, snippetName) {
  const lexical = buildLexical(content);
  return await injectSnippetFromLibrary(snippetName, lexical, 'end');
}

// Update exports
export {
  // Basic content
  createTextNode,
  createParagraph,
  createHeading,
  
  // Build utilities
  buildLexical,
  textToLexical,
  structuredToLexical,
  stringifyLexical,
  
  // Media cards
  createImageCard,
  createGalleryCard,
  createBookmarkCard,
  
  // Layout cards
  createCalloutCard,
  createHorizontalRule,
  
  // Interactive cards
  createButtonCard,
  createToggleCard,
  
  // Upload cards
  createVideoCard,
  createAudioCard,
  createFileCard,
  
  // Newsletter/CTA cards
  createSignupCard,
  createHeaderCard,
  createCallToActionCard,
  
  // Advanced cards
  createProductCard,
  createPaywallCard,
  createEmbedCard,
  createHTMLCard,
  createMarkdownCard,
  
  // Snippet integration
  injectSnippetFromLibrary,
  buildLexicalWithSnippet
};
/**
 * Create an image card with caption and alt text
 * @param {string} src - Image URL
 * @param {Object} options - Optional settings
 * @param {string} options.alt - Alt text for accessibility
 * @param {string} options.caption - Image caption
 * @param {number} options.width - Image width
 * @param {number} options.height - Image height
 * @param {string} options.cardWidth - 'regular', 'wide', or 'full'
 * @param {string} options.href - Link URL
 * @param {string} options.title - Image title
 * @returns {Object} Image card
 */
function createImageCard(src, options = {}) {
  return {
    type: "image",
    version: 1,
    src,
    width: options.width || 1024,
    height: options.height || 768,
    title: options.title || "",
    alt: options.alt || "",
    caption: options.caption || "",
    cardWidth: options.cardWidth || "regular",
    href: options.href || ""
  };
}

/**
 * Create a gallery card with multiple images
 * @param {Array<Object>} images - Array of image objects
 *   Each image: { src, width, height, fileName, row }
 * @param {string} caption - Gallery caption (optional)
 * @returns {Object} Gallery card
 */
function createGalleryCard(images, caption = "") {
  const formattedImages = images.map((img, index) => ({
    row: img.row !== undefined ? img.row : Math.floor(index / 3),
    src: img.src,
    width: img.width || 1024,
    height: img.height || 768,
    fileName: img.fileName || `image${index + 1}.jpg`
  }));
  
  return {
    type: "gallery",
    version: 1,
    images: formattedImages,
    caption
  };
}

/**
 * Create a bookmark card (link preview)
 * @param {string} url - URL to bookmark
 * @param {Object} metadata - Optional metadata (Ghost fetches if empty)
 * @param {string} caption - Optional caption
 * @returns {Object} Bookmark card
 */
function createBookmarkCard(url, metadata = {}, caption = "") {
  return {
    type: "bookmark",
    version: 1,
    url,
    metadata: {
      icon: metadata.icon || "",
      title: metadata.title || "",
      description: metadata.description || "",
      author: metadata.author || "",
      publisher: metadata.publisher || "",
      thumbnail: metadata.thumbnail || ""
    },
    caption
  };
}

/**
 * Create a callout/info box with emoji and background color
 * @param {string} text - Callout text (HTML allowed)
 * @param {Object} options - Optional settings
 * @param {string} options.emoji - Emoji icon (default: 💡)
 * @param {string} options.backgroundColor - Color: blue, green, yellow, red, pink, purple, white, grey, accent
 * @returns {Object} Callout card
 */
function createCalloutCard(text, options = {}) {
  const formattedText = text.includes('<p>') 
    ? text 
    : `<p><span style="white-space: pre-wrap;">${text}</span></p>`;
  
  return {
    type: "callout",
    version: 1,
    calloutText: formattedText,
    calloutEmoji: options.emoji || "💡",
    backgroundColor: options.backgroundColor || "blue"
  };
}

/**
 * Create a horizontal rule (divider line)
 * @returns {Object} Horizontal rule card
 */
function createHorizontalRule() {
  return {
    type: "horizontalrule",
    version: 1
  };
}

/**
 * Create a signup card (newsletter CTA)
 * @param {Object} options - Signup card settings
 * @param {string} options.header - Main heading
 * @param {string} options.subheader - Subtitle
 * @param {string} options.buttonText - Button text (default: 'Subscribe')
 * @param {string} options.disclaimer - Disclaimer text
 * @param {string} options.alignment - 'left', 'center', 'right'
 * @param {string} options.layout - 'wide', 'full'
 * @param {string} options.backgroundColor - Background color (hex or color name)
 * @param {string} options.buttonColor - Button color
 * @returns {Object} Signup card
 */
function createSignupCard(options = {}) {
  return {
    type: "signup",
    version: 1,
    alignment: options.alignment || "left",
    backgroundColor: options.backgroundColor || "#F0F0F0",
    backgroundImageSrc: options.backgroundImageSrc || "",
    backgroundSize: options.backgroundSize || "cover",
    textColor: options.textColor || "#000000",
    buttonColor: options.buttonColor || "accent",
    buttonTextColor: options.buttonTextColor || "#FFFFFF",
    buttonText: options.buttonText || "Subscribe",
    disclaimer: options.disclaimer 
      ? `<span style="white-space: pre-wrap;">${options.disclaimer}</span>`
      : "<span style=\"white-space: pre-wrap;\">No spam. Unsubscribe anytime.</span>",
    header: options.header 
      ? `<span style="white-space: pre-wrap;">${options.header}</span>`
      : "<span style=\"white-space: pre-wrap;\">Sign up for Newsletter</span>",
    labels: options.labels || [],
    layout: options.layout || "wide",
    subheader: options.subheader 
      ? `<span style="white-space: pre-wrap;">${options.subheader}</span>`
      : "<span style=\"white-space: pre-wrap;\">Get updates delivered to your inbox.</span>",
    successMessage: options.successMessage || "Email sent! Check your inbox to complete your signup.",
    swapped: options.swapped || false
  };
}

/**
 * Create a header card (section header with background)
 * @param {string} header - Main heading text
 * @param {Object} options - Header card settings
 * @param {string} options.subheader - Subtitle
 * @param {string} options.size - 'small', 'medium', 'large'
 * @param {string} options.style - 'dark', 'light', 'accent'
 * @param {boolean} options.buttonEnabled - Show button
 * @param {string} options.buttonText - Button text
 * @param {string} options.buttonUrl - Button URL
 * @param {string} options.backgroundImageSrc - Background image URL
 * @param {string} options.backgroundColor - Background color (hex)
 * @param {string} options.alignment - 'left', 'center'
 * @param {string} options.layout - 'wide', 'full', 'split'
 * @returns {Object} Header card
 */
function createHeaderCard(header, options = {}) {
  return {
    type: "header",
    version: 2,
    size: options.size || "small",
    style: options.style || "dark",
    buttonEnabled: options.buttonEnabled || false,
    buttonUrl: options.buttonUrl || "",
    buttonText: options.buttonText || "",
    header: `<span style="white-space: pre-wrap;">${header}</span>`,
    subheader: options.subheader 
      ? `<span style="white-space: pre-wrap;">${options.subheader}</span>`
      : "",
    backgroundImageSrc: options.backgroundImageSrc || "",
    accentColor: options.accentColor || "#15171A",
    alignment: options.alignment || "center",
    backgroundColor: options.backgroundColor || "#000000",
    backgroundImageWidth: options.backgroundImageWidth || 1920,
    backgroundImageHeight: options.backgroundImageHeight || 1080,
    backgroundSize: options.backgroundSize || "cover",
    textColor: options.textColor || "#FFFFFF",
    buttonColor: options.buttonColor || "#ffffff",
    buttonTextColor: options.buttonTextColor || "#000000",
    layout: options.layout || "full",
    swapped: options.swapped || false
  };
}

/**
 * Create a call-to-action card
 * @param {Object} options - CTA card settings
 * @param {string} options.buttonText - Button text
 * @param {string} options.buttonUrl - Button URL
 * @param {string} options.layout - 'minimal', 'default'
 * @param {string} options.alignment - 'left', 'center'
 * @param {boolean} options.showButton - Display button
 * @param {boolean} options.showDividers - Show divider lines
 * @param {boolean} options.hasSponsorLabel - Show sponsor tag
 * @param {string} options.imageUrl - CTA image URL
 * @param {string} options.backgroundColor - Background color
 * @returns {Object} Call-to-action card
 */
function createCallToActionCard(options = {}) {
  return {
    type: "call-to-action",
    version: 1,
    layout: options.layout || "minimal",
    alignment: options.alignment || "left",
    textValue: options.textValue || null,
    showButton: options.showButton !== false,
    showDividers: options.showDividers !== false,
    buttonText: options.buttonText || "Learn more",
    buttonUrl: options.buttonUrl || "",
    buttonColor: options.buttonColor || "#000000",
    buttonTextColor: options.buttonTextColor || "#ffffff",
    hasSponsorLabel: options.hasSponsorLabel || false,
    sponsorLabel: options.sponsorLabel 
      ? `<p><span style="white-space: pre-wrap;">${options.sponsorLabel}</span></p>`
      : "<p><span style=\"white-space: pre-wrap;\">SPONSORED</span></p>",
    backgroundColor: options.backgroundColor || "grey",
    linkColor: options.linkColor || "text",
    imageUrl: options.imageUrl || "",
    imageWidth: options.imageWidth || 600,
    imageHeight: options.imageHeight || 400,
    visibility: options.visibility || {
      web: {
        nonMember: true,
        memberSegment: "status:free,status:-free"
      },
      email: {
        memberSegment: "status:free,status:-free"
      }
    }
  };
}

/**
 * Create an HTML card with custom HTML content
 * @param {string} html - Custom HTML content
 * @param {Object} visibility - Member visibility settings (optional)
 * @returns {Object} HTML card
 */
function createHTMLCard(html, visibility = null) {
  const card = {
    type: "html",
    version: 1,
    html
  };
  
  if (visibility) {
    card.visibility = visibility;
  }
  
  return card;
}

/**
 * Create a markdown card
 * @param {string} markdown - Markdown content
 * @returns {Object} Markdown card
 */
function createMarkdownCard(markdown) {
  return {
    type: "markdown",
    version: 1,
    markdown
  };
}
```

### scripts/package.json

```json
{
  "dependencies": {
    "form-data": "^4.0.5",
    "jsonwebtoken": "^9.0.3"
  },
  "optionalDependencies": {
    "gscan": "^5.2.4"
  }
}
```

### scripts/snippet-extractor.js

```javascript
#!/usr/bin/env node

/**
 * Ghost Snippet Extractor
 * 
 * Extracts Ghost snippets from a specially-formatted draft post.
 * 
 * WORKFLOW:
 * 1. In Ghost, create a new draft post
 * 2. For each snippet, insert:
 *    - A paragraph: "SNIPPET: snippet-name-here"
 *    - The snippet content
 * 3. Get the post URL or ID
 * 4. Run: node snippet-extractor.js <post-id-or-slug>
 * 5. Script extracts each snippet and saves to library/
 * 
 * EXAMPLE POST STRUCTURE:
 * 
 * SNIPPET: signature
 * [horizontal rule]
 * — Chris Giddings
 * Software Developer | Writer
 * 
 * SNIPPET: newsletter-footer
 * [callout: Subscribe to newsletter!]
 * [button: Subscribe Now]
 * 
 * SNIPPET: book-review-header
 * [your book review template content]
 */

import { fileURLToPath } from 'url';
import { dirname, join } from 'path';
import fs from 'fs';
import { getLibraryPath, ensureConfigured } from '../snippets/snippet-config.js';

const __dirname = dirname(fileURLToPath(import.meta.url));

// Get library path (will be initialized in main function)
let LIBRARY_DIR = getLibraryPath();

/**
 * Sanitize snippet name for safe filesystem usage
 * Prevents path traversal and dangerous characters
 * @param {string} name - Raw snippet name from marker
 * @returns {string} Safe filename
 */
function sanitizeSnippetName(name) {
  if (!name || typeof name !== 'string') {
    throw new Error('Snippet name cannot be empty');
  }
  
  // Remove path separators (prevent path traversal)
  name = name.replace(/[/\\]/g, '-');
  
  // Remove dangerous characters and control codes
  name = name.replace(/[<>:"|?*\x00-\x1F\x7F]/g, '');
  
  // Remove leading/trailing dots and whitespace
  name = name.trim().replace(/^\.+|\.+$/g, '');
  
  // Replace multiple spaces/dashes with single dash
  name = name.replace(/[\s-]+/g, '-');
  
  // Limit length (filesystem compatibility)
  name = name.substring(0, 100);
  
  // Prevent directory traversal attempts
  if (name === '.' || name === '..' || name.includes('..')) {
    throw new Error(`Invalid snippet name (path traversal attempt): "${name}"`);
  }
  
  // Prevent hidden files
  if (name.startsWith('.')) {
    throw new Error(`Invalid snippet name (hidden file): "${name}"`);
  }
  
  // Ensure not empty after sanitization
  if (!name || name.length === 0) {
    throw new Error('Snippet name invalid after sanitization');
  }
  
  return name;
}

/**
 * Sanitize marker prefix for safe regex usage
 * Prevents regex injection
 * @param {string} marker - Raw marker prefix
 * @returns {string} Safe marker
 */
function sanitizeMarker(marker) {
  if (!marker || typeof marker !== 'string') {
    return 'SNIPPET:';
  }
  
  // Limit length
  marker = marker.substring(0, 50);
  
  // Remove characters that could cause regex issues
  marker = marker.replace(/[^\w\s:.-]/g, '');
  
  // Trim
  marker = marker.trim();
  
  // Fallback if empty
  if (!marker) {
    return 'SNIPPET:';
  }
  
  return marker;
}

/**
 * Validate snippet size
 * @param {string} snippetName - Name of snippet
 * @param {Array} cards - Snippet cards
 */
function validateSnippetSize(snippetName, cards) {
  // Check card count
  if (cards.length > 100) {
    console.warn(`⚠️  Warning: Snippet "${snippetName}" has ${cards.length} cards (unusually large)`);
  }
  
  // Check total size
  const snippetJson = JSON.stringify(cards);
  const sizeMB = snippetJson.length / (1024 * 1024);
  
  if (snippetJson.length > 1024 * 1024) { // 1MB limit
    throw new Error(`Snippet "${snippetName}" is too large (${sizeMB.toFixed(2)}MB). Maximum 1MB allowed.`);
  }
  
  return true;
}

/**
 * Extract snippets from a Ghost post
 * @param {string} postIdOrSlug - Post ID or slug
 * @param {Object} options - Extraction options
 */
async function extractSnippets(postIdOrSlug, options = {}) {
  // Try to load from config files if not in env vars
  let apiUrl = options.apiUrl || process.env.GHOST_API_URL;
  let apiKey = options.apiKey || process.env.GHOST_ADMIN_KEY;

  if (!apiUrl || !apiKey) {
    try {
      const configDir = join(process.env.HOME, '.config', 'ghost');
      const apiUrlPath = join(configDir, 'api_url');
      const apiKeyPath = join(configDir, 'api_key');

      if (fs.existsSync(apiUrlPath) && fs.existsSync(apiKeyPath)) {
        apiUrl = fs.readFileSync(apiUrlPath, 'utf8').trim();
        apiKey = fs.readFileSync(apiKeyPath, 'utf8').trim();
      }
    } catch (err) {
      // Ignore errors, will fail below with better message
    }
  }

  if (!apiUrl || !apiKey) {
    throw new Error('Ghost credentials required. Set environment variables GHOST_API_URL and GHOST_ADMIN_KEY, or create config files in ~/.config/ghost/');
  }

  let {
    markerPrefix = 'SNIPPET:',
    dryRun = false,
    verbose = false
  } = options;
  
  // Sanitize marker prefix for security
  markerPrefix = sanitizeMarker(markerPrefix);

  console.log('╔════════════════════════════════════════════════════════╗');
  console.log('║         Ghost Snippet Extractor                        ║');
  console.log('╚════════════════════════════════════════════════════════╝\n');
  
  if (markerPrefix !== 'SNIPPET:') {
    console.log(`🔍 Using custom marker: "${markerPrefix}"\n`);
  }

  // Create ghostApi function with credentials
  const jwt = await import('jsonwebtoken');
  const https = await import('https');
  
  const [keyId, keySecret] = apiKey.split(':');
  
  function generateToken() {
    const payload = {
      iat: Math.floor(Date.now() / 1000),
      exp: Math.floor(Date.now() / 1000) + 300,
      aud: '/admin/'
    };
    return jwt.default.sign(payload, Buffer.from(keySecret, 'hex'), {
      algorithm: 'HS256',
      keyid: keyId
    });
  }
  
  function ghostApiRequest(endpoint, method = 'GET') {
    const token = generateToken();
    const url = new URL(`${apiUrl}/ghost/api/admin${endpoint}`);
    
    return new Promise((resolve, reject) => {
      const req = https.default.request(url, {
        method,
        headers: {
          'Authorization': `Ghost ${token}`,
          'Content-Type': 'application/json',
          'Accept-Version': 'v5.0'
        }
      }, (res) => {
        let body = '';
        res.on('data', chunk => body += chunk);
        res.on('end', () => {
          try {
            resolve(JSON.parse(body));
          } catch (e) {
            reject(new Error(`Invalid JSON: ${body}`));
          }
        });
      });
      req.on('error', reject);
      req.end();
    });
  }

  console.log(`📖 Fetching post: ${postIdOrSlug}`);
  
  // Fetch post with lexical format
  const response = await ghostApiRequest(`/posts/${postIdOrSlug}/?formats=lexical`, 'GET');
  
  if (!response.posts || response.posts.length === 0) {
    throw new Error(`Post not found: ${postIdOrSlug}`);
  }

  const post = response.posts[0];
  console.log(`✅ Found: "${post.title}"`);
  console.log(`   Status: ${post.status}`);
  console.log(`   Updated: ${new Date(post.updated_at).toLocaleDateString()}\n`);

  // Parse Lexical JSON
  const lexical = typeof post.lexical === 'string' 
    ? JSON.parse(post.lexical) 
    : post.lexical;

  const cards = lexical.root.children;
  console.log(`📦 Total cards in post: ${cards.length}\n`);

  // Find snippet markers and extract snippets
  const snippets = [];
  let currentSnippet = null;

  for (let i = 0; i < cards.length; i++) {
    const card = cards[i];

    // Check if this card is a snippet marker
    if (card.type === 'paragraph' && card.children) {
      const text = card.children.map(c => c.text || '').join('').trim();
      
      if (text.startsWith(markerPrefix)) {
        // Save previous snippet if exists
        if (currentSnippet) {
          snippets.push(currentSnippet);
        }

        // Start new snippet
        const snippetName = text.substring(markerPrefix.length).trim();
        currentSnippet = {
          name: snippetName,
          cards: [],
          startIndex: i
        };

        if (verbose) {
          console.log(`🔍 Found marker: "${text}" → snippet name: "${snippetName}"`);
        }
      } else if (currentSnippet) {
        // Add card to current snippet
        currentSnippet.cards.push(card);
      }
    } else if (currentSnippet) {
      // Add non-paragraph card to current snippet
      currentSnippet.cards.push(card);
    }
  }

  // Save last snippet
  if (currentSnippet) {
    snippets.push(currentSnippet);
  }

  console.log(`✨ Found ${snippets.length} snippets:\n`);

  // Display and save snippets
  for (const snippet of snippets) {
    console.log(`📌 Snippet: ${snippet.name}`);
    console.log(`   Cards: ${snippet.cards.length}`);
    console.log(`   Types: ${snippet.cards.map(c => c.type).join(', ')}`);

    try {
      // Sanitize filename for security
      const safeName = sanitizeSnippetName(snippet.name);
      
      // Validate size
      validateSnippetSize(safeName, snippet.cards);

      if (dryRun) {
        console.log(`   [DRY RUN] Would save to: library/${safeName}.json`);
      } else {
        // Save snippet to library
        const filename = `${safeName}.json`;
        const filepath = join(LIBRARY_DIR, filename);
        
        fs.writeFileSync(filepath, JSON.stringify(snippet.cards, null, 2));
        console.log(`   ✅ Saved: ${filepath}`);
      }

      if (verbose) {
        console.warn(`   ⚠️  Verbose mode: previews may contain sensitive data`);
        console.log(`   Preview: ${JSON.stringify(snippet.cards[0], null, 2).substring(0, 100)}...`);
      }
    } catch (error) {
      console.error(`   ❌ Error saving snippet: ${error.message}`);
      continue;
    }

    console.log('');
  }

  // Summary
  console.log('╔════════════════════════════════════════════════════════╗');
  console.log('║                    EXTRACTION COMPLETE                 ║');
  console.log('╚════════════════════════════════════════════════════════╝\n');

  console.log(`📊 Summary:`);
  console.log(`   Total snippets extracted: ${snippets.length}`);
  console.log(`   Saved to: ${LIBRARY_DIR}`);
  
  if (dryRun) {
    console.log(`\n⚠️  DRY RUN MODE - No files were saved`);
    console.log(`   Remove --dry-run to save snippets\n`);
  } else {
    console.log(`\n✅ Snippets ready to use!`);
    console.log(`   List: node snippets/ghost-snippet.js list`);
    console.log(`   Preview: node snippets/ghost-snippet.js preview ${snippets[0]?.name || 'snippet-name'}\n`);
  }

  return snippets;
}

/**
 * Validate snippet extraction post
 * Checks if post follows the correct format
 */
async function validatePost(postIdOrSlug, options = {}) {
  console.log('🔍 Validating snippet extraction post format...\n');

  const snippets = await extractSnippets(postIdOrSlug, {
    ...options,
    dryRun: true,
    verbose: true
  });

  console.log('\n📋 Validation Results:\n');

  if (snippets.length === 0) {
    console.log('❌ No snippets found!');
    console.log('\nExpected format:');
    console.log('   SNIPPET: snippet-name');
    console.log('   [snippet content cards]');
    console.log('   SNIPPET: another-snippet');
    console.log('   [snippet content cards]\n');
    return false;
  }

  console.log('✅ Format looks good!');
  console.log(`   Found ${snippets.length} snippets`);
  console.log(`\n💡 Run without --validate to extract snippets\n`);
  return true;
}

// CLI Usage
if (import.meta.url === `file://${process.argv[1]}`) {
  // Async wrapper for configuration
  (async () => {
    // Ensure library is configured before extraction
    LIBRARY_DIR = await ensureConfigured(process.stdout.isTTY);
    
    const args = process.argv.slice(2);
    
    if (args.includes('--help') || args.length === 0) {
    console.log(`
Ghost Snippet Extractor

USAGE:
  snippet-extractor.js <post-id-or-slug> [options]

OPTIONS:
  --dry-run          Preview extraction without saving files
  --validate         Validate post format without extracting
  --verbose          Show detailed extraction info
  --marker <prefix>  Custom marker prefix (default: "SNIPPET:")
  --help             Show this help

WORKFLOW:

1. CREATE SNIPPET EXTRACTION POST IN GHOST:
   
   Create a new draft post with this structure:
   
   SNIPPET: signature
   [Insert your "signature" snippet here]
   
   SNIPPET: newsletter-footer
   [Insert your "newsletter-footer" snippet here]
   
   SNIPPET: book-review-header
   [Insert your "book-review-header" snippet here]

2. GET POST ID OR SLUG:
   
   From Ghost Admin URL:
   https://your-blog.ghost.io/ghost/#/editor/post/65f1234abcd567890
                                                  ^^^^^^^^^^^^^^^^
                                                  This is the post ID
   
   Or use the post slug (URL-friendly title)

3. EXTRACT SNIPPETS:
   
   # Validate format first (dry run)
   node snippet-extractor.js my-snippets --validate
   
   # Extract and save
   export GHOST_API_URL="https://your-blog.ghost.io"
   export GHOST_ADMIN_KEY="your_admin_key"
   node snippet-extractor.js my-snippets

4. USE EXTRACTED SNIPPETS:
   
   node ghost-snippet.js list
   node ghost-snippet.js preview signature

EXAMPLES:

  # Extract from post with ID
  node snippet-extractor.js 65f1234abcd567890

  # Extract from post by slug
  node snippet-extractor.js my-snippets-post

  # Dry run (preview only)
  node snippet-extractor.js my-snippets --dry-run

  # Validate post format
  node snippet-extractor.js my-snippets --validate

  # Custom marker prefix
  node snippet-extractor.js my-snippets --marker "--- SNIPPET:"

  # Verbose output
  node snippet-extractor.js my-snippets --verbose

TIPS:

- Use paragraph text "SNIPPET: name-here" as markers
- Snippet names become filenames (use kebab-case)
- Everything between markers becomes the snippet
- Markers are NOT included in saved snippets
- Original Ghost snippets remain unchanged
- Safe to delete extraction post after running

REQUIREMENTS:

- GHOST_API_URL environment variable
- GHOST_ADMIN_KEY environment variable
- Draft post in Ghost with snippets
`);
    process.exit(0);
  }

  const postIdOrSlug = args[0];
  const options = {
    dryRun: args.includes('--dry-run'),
    verbose: args.includes('--verbose'),
    markerPrefix: args.includes('--marker') 
      ? args[args.indexOf('--marker') + 1]
      : 'SNIPPET:'
  };

  try {
    if (args.includes('--validate')) {
      await validatePost(postIdOrSlug, options);
    } else {
      await extractSnippets(postIdOrSlug, options);
    }
  } catch (error) {
    console.error(`\n❌ Error: ${error.message}\n`);
    process.exit(1);
  }
  })(); // End async wrapper
}

export { extractSnippets, validatePost };
```

### scripts/theme-manager.js

```javascript
#!/usr/bin/env node

/**
 * Ghost Theme Manager
 * Upload, activate, list, download, and delete Ghost themes
 */

import { readFileSync, createWriteStream } from 'fs';
import { basename, resolve, dirname, extname } from 'path';
import https from 'https';
import FormData from 'form-data';
import jwt from 'jsonwebtoken';

// Load credentials
const configDir = process.env.HOME + '/.config/ghost';
const apiKey = (process.env.GHOST_ADMIN_KEY || readFileSync(`${configDir}/api_key`, 'utf8')).trim();
const apiUrl = (process.env.GHOST_API_URL || readFileSync(`${configDir}/api_url`, 'utf8')).trim();

// Split key
const [keyId, keySecret] = apiKey.split(':');

// Generate JWT token
function generateToken() {
  const payload = {
    iat: Math.floor(Date.now() / 1000),
    exp: Math.floor(Date.now() / 1000) + 300,
    aud: '/admin/'
  };
  return jwt.sign(payload, Buffer.from(keySecret, 'hex'), {
    algorithm: 'HS256',
    keyid: keyId,
    header: { kid: keyId }
  });
}

// Make API request
function ghostApi(endpoint, method = 'GET', data = null) {
  const token = generateToken();
  const url = new URL(`${apiUrl}/ghost/api/admin${endpoint}`);
  
  const options = {
    method,
    headers: {
      'Authorization': `Ghost ${token}`,
      'Content-Type': 'application/json',
      'Accept-Version': 'v5.0'
    }
  };
  
  return new Promise((resolve, reject) => {
    const req = https.request(url, options, (res) => {
      let body = '';
      res.on('data', chunk => body += chunk);
      res.on('end', () => {
        if (res.statusCode === 204) {
          resolve({ statusCode: 204, message: 'Success (No Content)' });
          return;
        }
        try {
          resolve(JSON.parse(body));
        } catch (e) {
          reject(new Error(`Invalid JSON: ${body}`));
        }
      });
    });
    
    req.on('error', reject);
    
    if (data) {
      req.write(JSON.stringify(data));
    }
    
    req.end();
  });
}

// Upload theme (multipart/form-data)
function uploadTheme(zipPath, activate = false) {
  const token = generateToken();
  const url = new URL(`${apiUrl}/ghost/api/admin/themes/upload/`);
  
  const form = new FormData();
  form.append('file', readFileSync(zipPath), {
    filename: basename(zipPath),
    contentType: 'application/zip'
  });
  
  if (activate) {
    form.append('activate', 'true');
  }
  
  return new Promise((resolve, reject) => {
    const req = https.request(url, {
      method: 'POST',
      headers: {
        ...form.getHeaders(),
        'Authorization': `Ghost ${token}`,
        'Accept-Version': 'v5.0'
      }
    }, (res) => {
      let body = '';
      res.on('data', chunk => body += chunk);
      res.on('end', () => {
        try {
          resolve(JSON.parse(body));
        } catch (e) {
          reject(new Error(`Invalid JSON: ${body}`));
        }
      });
    });
    
    req.on('error', reject);
    form.pipe(req);
  });
}

// Validate theme name to prevent path traversal in API endpoints
function validateThemeName(themeName) {
  if (!themeName || typeof themeName !== 'string') {
    throw new Error('Theme name is required and must be a string');
  }
  
  // Prevent path traversal sequences
  if (themeName.includes('..') || themeName.includes('/') || themeName.includes('\\')) {
    throw new Error('Invalid theme name: path traversal not allowed');
  }
  
  // Prevent absolute paths
  if (themeName.startsWith('/')) {
    throw new Error('Invalid theme name: absolute paths not allowed');
  }
  
  // Only allow alphanumeric, hyphens, underscores, dots
  const validNameRegex = /^[\w\-\.]+$/;
  if (!validNameRegex.test(themeName)) {
    throw new Error('Invalid theme name: only alphanumeric, hyphens, underscores, and dots allowed');
  }
  
  // Validate length
  if (themeName.length === 0 || themeName.length > 100) {
    throw new Error('Invalid theme name: must be 1-100 characters');
  }
  
  return themeName;
}

// Validate output path to prevent arbitrary file write
function validateOutputPath(outputPath) {
  if (!outputPath) {
    throw new Error('Output path is required');
  }
  
  // Resolve to absolute path
  const absolutePath = resolve(outputPath);
  
  // Get the directory part
  const outputDir = dirname(absolutePath);
  
  // Ensure output directory is within current working directory
  // This prevents writing to system directories like /etc, ~/.ssh, etc.
  const cwd = process.cwd();
  const resolvedOutputDir = resolve(outputDir);
  
  if (!resolvedOutputDir.startsWith(cwd)) {
    throw new Error(`Invalid output path: must be within current directory (${cwd})`);
  }
  
  // Prevent path traversal in filename
  const filename = basename(absolutePath);
  if (filename.includes('..') || filename.includes('/') || filename.includes('\\')) {
    throw new Error('Invalid filename: path traversal not allowed');
  }
  
  // Require .zip extension
  const ext = extname(filename).toLowerCase();
  if (ext !== '.zip') {
    throw new Error('Invalid filename: must have .zip extension');
  }
  
  // Additional safety: filename must not be empty after removing extension
  const nameWithoutExt = basename(filename, ext);
  if (!nameWithoutExt || nameWithoutExt.length === 0) {
    throw new Error('Invalid filename: name cannot be empty');
  }
  
  return absolutePath;
}

// Download theme
function downloadTheme(themeName, outputPath) {
  // CRITICAL: Validate inputs to prevent attacks
  const validatedThemeName = validateThemeName(themeName);
  const validatedPath = validateOutputPath(outputPath);
  
  const token = generateToken();
  const url = new URL(`${apiUrl}/ghost/api/admin/themes/${validatedThemeName}/download/`);
  
  return new Promise((resolve, reject) => {
    const req = https.request(url, {
      method: 'GET',
      headers: {
        'Authorization': `Ghost ${token}`,
        'Accept-Version': 'v5.0'
      }
    }, (res) => {
      if (res.statusCode !== 200) {
        let body = '';
        res.on('data', chunk => body += chunk);
        res.on('end', () => reject(new Error(`Download failed: ${body}`)));
        return;
      }
      
      const fileStream = createWriteStream(validatedPath);
      res.pipe(fileStream);
      
      fileStream.on('finish', () => {
        fileStream.close();
        resolve({ success: true, path: validatedPath });
      });
      
      fileStream.on('error', reject);
    });
    
    req.on('error', reject);
    req.end();
  });
}

// Commands
const commands = {
  async list() {
    const result = await ghostApi('/themes/');
    if (result.themes) {
      console.log('📦 Installed Themes:\n');
      result.themes.forEach(theme => {
        const active = theme.active ? '✅ ACTIVE' : '  ';
        const version = theme.package?.version || 'unknown';
        console.log(`${active} ${theme.name} (v${version})`);
        if (theme.warnings?.length > 0) {
          theme.warnings.forEach(w => console.log(`   ⚠️  ${w}`));
        }
      });
      
      // Show active theme at bottom
      const activeTheme = result.themes.find(t => t.active);
      if (activeTheme) {
        console.log(`\n✨ Current active theme: ${activeTheme.name}`);
      }
    }
    return result;
  },
  
  async upload(zipPath, options = {}) {
    console.log(`📤 Uploading theme: ${basename(zipPath)}...`);
    const result = await uploadTheme(zipPath, options.activate);
    
    if (result.themes) {
      const theme = result.themes[0];
      console.log(`✅ Theme uploaded: ${theme.name} (v${theme.package?.version})`);
      
      if (theme.warnings?.length > 0) {
        console.log('\n⚠️  Warnings:');
        theme.warnings.forEach(w => console.log(`   - ${w}`));
      }
      
      if (options.activate) {
        console.log(`✨ Theme activated: ${theme.name}`);
      } else {
        console.log(`\n💡 Activate with: node theme-manager.js activate ${theme.name}`);
      }
    } else if (result.errors) {
      console.error('❌ Upload failed:');
      result.errors.forEach(e => {
        console.error(`   ${e.message}`);
        if (e.context) console.error(`   ${e.context}`);
      });
    }
    
    return result;
  },
  
  async activate(themeName) {
    // CRITICAL: Validate theme name to prevent path traversal in API endpoint
    const validatedThemeName = validateThemeName(themeName);
    console.log(`✨ Activating theme: ${validatedThemeName}...`);
    const result = await ghostApi(`/themes/${validatedThemeName}/activate/`, 'PUT');
    
    if (result.themes) {
      const theme = result.themes[0];
      console.log(`✅ Theme activated: ${theme.name} (v${theme.package?.version})`);
      console.log('\n🌐 Your site appearance has been updated!');
    } else if (result.errors) {
      console.error('❌ Activation failed:');
      result.errors.forEach(e => console.error(`   ${e.message}`));
    }
    
    return result;
  },
  
  async delete(themeName) {
    // CRITICAL: Validate theme name to prevent path traversal in API endpoint
    const validatedThemeName = validateThemeName(themeName);
    console.log(`🗑️  Deleting theme: ${validatedThemeName}...`);
    
    // Check if active first
    const list = await ghostApi('/themes/');
    const theme = list.themes?.find(t => t.name === validatedThemeName);
    
    if (!theme) {
      console.error(`❌ Theme not found: ${validatedThemeName}`);
      return;
    }
    
    if (theme.active) {
      console.error(`❌ Cannot delete active theme: ${validatedThemeName}`);
      console.error('   Activate a different theme first:');
      list.themes.filter(t => !t.active).forEach(t => {
        console.error(`   node theme-manager.js activate ${t.name}`);
      });
      return;
    }
    
    const result = await ghostApi(`/themes/${validatedThemeName}/`, 'DELETE');
    
    if (result.statusCode === 204) {
      console.log(`✅ Theme deleted: ${validatedThemeName}`);
    } else if (result.errors) {
      console.error('❌ Deletion failed:');
      result.errors.forEach(e => console.error(`   ${e.message}`));
    }
    
    return result;
  },
  
  async download(themeName, outputPath) {
    console.log(`📥 Downloading theme: ${themeName}...`);
    const result = await downloadTheme(themeName, outputPath);
    
    if (result.success) {
      console.log(`✅ Theme downloaded: ${result.path}`);
    }
    
    return result;
  },
  
  async active() {
    const result = await ghostApi('/themes/');
    const activeTheme = result.themes?.find(t => t.active);
    
    if (activeTheme) {
      console.log(`✨ Active theme: ${activeTheme.name} (v${activeTheme.package?.version})`);
      return activeTheme;
    } else {
      console.log('❓ No active theme found');
      return null;
    }
  }
};

// CLI
const [,, command, ...args] = process.argv;

if (!command || command === 'help') {
  console.log(`
Ghost Theme Manager

Usage:
  node theme-manager.js <command> [arguments]

Commands:
  list                              List all installed themes
  upload <zip-path> [--activate]    Upload theme ZIP (optionally activate)
  activate <theme-name>             Activate installed theme
  delete <theme-name>               Delete theme (cannot delete active theme)
  download <theme-name> <output>    Download theme as ZIP
  active                            Show currently active theme
  help                              Show this help

Examples:
  node theme-manager.js list
  node theme-manager.js upload ./my-theme.zip
  node theme-manager.js upload ./my-theme.zip --activate
  node theme-manager.js activate casper
  node theme-manager.js download my-theme backup.zip
  node theme-manager.js delete old-theme
  node theme-manager.js active

Notes:
  - Themes must be valid Ghost theme ZIP files
  - Active theme cannot be deleted (switch first)
  - Theme changes take effect immediately
  - See references/themes.md for theme structure and best practices
`);
  process.exit(0);
}

// Execute command
if (!commands[command]) {
  console.error(`❌ Unknown command: ${command}`);
  console.error('Run: node theme-manager.js help');
  process.exit(1);
}

const hasActivateFlag = args.includes('--activate');
const cleanArgs = args.filter(a => a !== '--activate');

commands[command](...cleanArgs, hasActivateFlag ? { activate: true } : {})
  .then(() => process.exit(0))
  .catch(err => {
    console.error('❌ Error:', err.message);
    process.exit(1);
  });
```

### scripts/theme-validator.js

```javascript
#!/usr/bin/env node

/**
 * Ghost Theme Validator
 * Validates Ghost themes using official gscan validator
 * 
 * NOTE: Requires optional dependency 'gscan'
 * Install with: cd scripts && npm install gscan
 */

import { basename, extname, resolve } from 'path';
import { existsSync, statSync } from 'fs';

// Check if gscan is available (optional dependency)
let gscan;
try {
  gscan = (await import('gscan')).default;
} catch (err) {
  console.error(`
❌ Error: gscan is not installed

Theme validation requires the optional 'gscan' dependency.

To install:
  cd scripts
  npm install gscan

Then run this command again.
`);
  process.exit(1);
}

// Parse CLI arguments
const args = process.argv.slice(2);
const themePath = args.find(a => !a.startsWith('--'));
const flags = {
  version: args.includes('--version') ? args[args.indexOf('--version') + 1] : 'v5',
  json: args.includes('--json'),
  errorsOnly: args.includes('--errors-only'),
  help: args.includes('--help') || args.includes('-h')
};

// Help text
if (flags.help || !themePath) {
  console.log(`
Ghost Theme Validator

Validates Ghost themes using the official gscan validator.
Same validation used by Ghost Admin and Ghost Marketplace.

Usage:
  node theme-validator.js <theme-path> [options]

Arguments:
  <theme-path>    Path to theme directory or ZIP file

Options:
  --version <v>   Target Ghost version (v5, v6, latest) [default: v5]
  --json          Output JSON format (for automation)
  --errors-only   Show only errors (hide warnings and recommendations)
  --help, -h      Show this help

Examples:
  # Validate theme directory
  node theme-validator.js ~/themes/my-theme/

  # Validate ZIP file
  node theme-validator.js theme.zip

  # Target Ghost v6
  node theme-validator.js theme.zip --version v6

  # JSON output for CI/CD
  node theme-validator.js theme.zip --json

  # Show only blocking errors
  node theme-validator.js theme.zip --errors-only

Exit Codes:
  0   Theme is valid (no errors)
  1   Theme has errors (must fix before upload)
  2   Invalid arguments or file not found

What gscan validates:
  ✅ Required files (package.json, index.hbs, post.hbs)
  ✅ package.json format and required fields
  ✅ Handlebars syntax validity
  ✅ Ghost helper usage (finds deprecated helpers)
  ✅ Template structure and compatibility
  ✅ Ghost version compatibility
  ✅ Best practices and accessibility
  ✅ Performance recommendations

See: https://github.com/TryGhost/gscan
`);
  process.exit(themePath ? 0 : 2);
}

// Validate theme path
const absolutePath = resolve(themePath);
if (!existsSync(absolutePath)) {
  console.error(`❌ Error: Theme not found: ${themePath}`);
  process.exit(2);
}

// Determine if directory or ZIP
const isZip = extname(absolutePath) === '.zip';
const isDir = !isZip && statSync(absolutePath).isDirectory();

if (!isZip && !isDir) {
  console.error(`❌ Error: Theme must be a directory or ZIP file`);
  process.exit(2);
}

// Color helpers (only for non-JSON output)
const colors = {
  red: (text) => flags.json ? text : `\x1b[31m${text}\x1b[0m`,
  yellow: (text) => flags.json ? text : `\x1b[33m${text}\x1b[0m`,
  green: (text) => flags.json ? text : `\x1b[32m${text}\x1b[0m`,
  blue: (text) => flags.json ? text : `\x1b[34m${text}\x1b[0m`,
  gray: (text) => flags.json ? text : `\x1b[90m${text}\x1b[0m`,
  bold: (text) => flags.json ? text : `\x1b[1m${text}\x1b[0m`
};

// Validate theme
async function validateTheme() {
  try {
    if (!flags.json) {
      console.log(`🔍 Validating theme: ${colors.bold(basename(absolutePath))}`);
      console.log(`   ${colors.gray(`Target: Ghost ${flags.version}`)}\n`);
    }
    
    // Run gscan
    const results = await gscan.check(absolutePath, {
      checkVersion: flags.version,
      onlyFatalErrors: false
    });
    
    // Count issues
    const errorCount = Object.keys(results.results.error || {}).length;
    const warningCount = Object.keys(results.results.warning || {}).length;
    const recommendationCount = Object.keys(results.results.recommendation || {}).length;
    
    // JSON output mode
    if (flags.json) {
      const output = {
        valid: errorCount === 0,
        version: flags.version,
        theme: basename(absolutePath),
        counts: {
          errors: errorCount,
          warnings: warningCount,
          recommendations: recommendationCount
        },
        results: {
          error: Object.values(results.results.error || {}),
          warning: Object.values(results.results.warning || {}),
          recommendation: Object.values(results.results.recommendation || {})
        }
      };
      
      console.log(JSON.stringify(output, null, 2));
      process.exit(errorCount > 0 ? 1 : 0);
      return;
    }
    
    // User-friendly output
    
    // Structure validation
    if (errorCount === 0 && warningCount === 0 && recommendationCount === 0) {
      console.log(colors.green('✅ Theme is perfect! No issues found.\n'));
      process.exit(0);
      return;
    }
    
    // Errors (blocking)
    if (errorCount > 0) {
      console.log(colors.red(`❌ Errors (${errorCount}):`));
      console.log(colors.red('   These must be fixed before uploading:\n'));
      
      Object.entries(results.results.error || {}).forEach(([code, issues]) => {
        if (Array.isArray(issues)) {
          issues.forEach(issue => {
            console.log(`   ${colors.red('•')} ${issue.rule || code}`);
            if (issue.details) {
              console.log(`     ${colors.gray(issue.details)}`);
            }
            if (issue.failures && issue.failures.length > 0) {
              issue.failures.forEach(f => {
                const location = f.ref ? ` (${f.ref})` : '';
                console.log(`     ${colors.gray('→')} ${f.message || f.helper}${location}`);
              });
            }
          });
        }
      });
      console.log();
    }
    
    // Warnings (should fix)
    if (warningCount > 0 && !flags.errorsOnly) {
      console.log(colors.yellow(`⚠️  Warnings (${warningCount}):`));
      console.log(colors.yellow('   Should be fixed for best compatibility:\n'));
      
      Object.entries(results.results.warning || {}).forEach(([code, issues]) => {
        if (Array.isArray(issues)) {
          issues.forEach(issue => {
            console.log(`   ${colors.yellow('•')} ${issue.rule || code}`);
            if (issue.details) {
              console.log(`     ${colors.gray(issue.details)}`);
            }
            if (issue.failures && issue.failures.length > 0) {
              issue.failures.forEach(f => {
                const location = f.ref ? ` (${f.ref})` : '';
                console.log(`     ${colors.gray('→')} ${f.message || f.helper}${location}`);
              });
            }
          });
        }
      });
      console.log();
    }
    
    // Recommendations (nice to have)
    if (recommendationCount > 0 && !flags.errorsOnly) {
      console.log(colors.blue(`💡 Recommendations (${recommendationCount}):`));
      console.log(colors.blue('   Best practices and optimizations:\n'));
      
      Object.entries(results.results.recommendation || {}).forEach(([code, issues]) => {
        if (Array.isArray(issues)) {
          issues.slice(0, 5).forEach(issue => {  // Show first 5 to avoid spam
            console.log(`   ${colors.blue('•')} ${issue.rule || code}`);
            if (issue.details) {
              console.log(`     ${colors.gray(issue.details)}`);
            }
          });
        }
      });
      
      if (recommendationCount > 5) {
        console.log(`\n   ${colors.gray(`... and ${recommendationCount - 5} more recommendations`)}`);
      }
      console.log();
    }
    
    // Summary
    if (errorCount === 0) {
      console.log(colors.green('✅ Theme is valid! Safe to upload.'));
      if (warningCount > 0) {
        console.log(colors.yellow(`   Note: ${warningCount} warning(s) found - consider fixing for best compatibility.`));
      }
    } else {
      console.log(colors.red(`❌ Validation failed (${errorCount} error(s) must be fixed)`));
    }
    
    // Exit with appropriate code
    process.exit(errorCount > 0 ? 1 : 0);
    
  } catch (error) {
    if (flags.json) {
      console.error(JSON.stringify({
        valid: false,
        error: error.message
      }, null, 2));
    } else {
      console.error(`\n❌ Validation error: ${error.message}`);
      if (error.stack) {
        console.error(colors.gray(error.stack));
      }
    }
    process.exit(2);
  }
}

// Run validation
validateTheme().catch(error => {
  console.error('Fatal error:', error.message);
  process.exit(2);
});
```

### scripts/update-teapot.js

```javascript
#!/usr/bin/env node

import jwt from 'jsonwebtoken';
import https from 'https';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));

// Read credentials
const configDir = path.join(process.env.HOME, '.config', 'ghost');
const apiKey = fs.readFileSync(path.join(configDir, 'api_key'), 'utf8').trim();
const apiUrl = fs.readFileSync(path.join(configDir, 'api_url'), 'utf8').trim();

// Split key into id and secret
const [keyId, keySecret] = apiKey.split(':');

// Generate JWT token
function generateToken() {
  const payload = {
    iat: Math.floor(Date.now() / 1000),
    exp: Math.floor(Date.now() / 1000) + 300, // 5 minutes
    aud: '/admin/'
  };
  
  return jwt.sign(payload, Buffer.from(keySecret, 'hex'), {
    algorithm: 'HS256',
    keyid: keyId,
    header: {
      kid: keyId
    }
  });
}

// Make API request
function ghostApi(endpoint, method = 'GET', data = null) {
  const token = generateToken();
  const url = new URL(`${apiUrl}/ghost/api/admin${endpoint}`);
  
  const options = {
    method,
    headers: {
      'Authorization': `Ghost ${token}`,
      'Content-Type': 'application/json',
      'Accept-Version': 'v5.0'
    }
  };
  
  return new Promise((resolve, reject) => {
    const req = https.request(url, options, (res) => {
      let body = '';
      res.on('data', chunk => body += chunk);
      res.on('end', () => {
        console.log(`Status: ${res.statusCode}`);
        try {
          const parsed = JSON.parse(body);
          resolve(parsed);
        } catch (e) {
          console.error('Response body:', body);
          reject(new Error(`Invalid JSON: ${body}`));
        }
      });
    });
    
    req.on('error', reject);
    
    if (data) {
      req.write(JSON.stringify(data));
    }
    
    req.end();
  });
}

// Lexical content with the "I'm a Little Teapot" story
const lexicalContent = {
  root: {
    children: [
      {
        children: [
          {
            detail: 0,
            format: 1,
            mode: "normal",
            style: "",
            text: "On Being a Teapot in a Coffee World",
            type: "extended-text",
            version: 1
          }
        ],
        direction: "ltr",
        format: "",
        indent: 0,
        type: "heading",
        version: 1,
        tag: "h2"
      },
      {
        children: [
          {
            detail: 0,
            format: 0,
            mode: "normal",
            style: "",
            text: "Look, I'm not going to pretend this is what I expected. You wake up one day, you're a teapot, and suddenly everyone's got opinions about your spout angle and handle ergonomics. Nobody asked for this. But here we are.",
            type: "extended-text",
            version: 1
          }
        ],
        direction: "ltr",
        format: "",
        indent: 0,
        type: "paragraph",
        version: 1
      },
      {
        children: [
          {
            detail: 0,
            format: 0,
            mode: "normal",
            style: "",
            text: "The thing is, being a teapot is actually pretty straightforward once you accept the fundamental constraints. You're short. You're stout. You've got exactly one handle and one spout, and that's the entire game. There's no pivoting to become a French press or expanding your feature set to include cold brew capabilities. You are fundamentally, irreducibly, a teapot.",
            type: "extended-text",
            version: 1
          }
        ],
        direction: "ltr",
        format: "",
        indent: 0,
        type: "paragraph",
        version: 1
      },
      {
        children: [
          {
            detail: 0,
            format: 0,
            mode: "normal",
            style: "",
            text: "And that's fine.",
            type: "extended-text",
            version: 1
          }
        ],
        direction: "ltr",
        format: "",
        indent: 0,
        type: "paragraph",
        version: 1
      },
      {
        children: [
          {
            detail: 0,
            format: 1,
            mode: "normal",
            style: "",
            text: "The Tipping Point",
            type: "extended-text",
            version: 1
          }
        ],
        direction: "ltr",
        format: "",
        indent: 0,
        type: "heading",
        version: 1,
        tag: "h2"
      },
      {
        children: [
          {
            detail: 0,
            format: 0,
            mode: "normal",
            style: "",
            text: "Most people focus on the handle and spout when they think about teapots, but honestly? The real innovation is the tip. When you tip over, everything changes. That's when you stop being decorative ceramic and start being useful. That's when the tea actually happens.",
            type: "extended-text",
            version: 1
          }
        ],
        direction: "ltr",
        format: "",
        indent: 0,
        type: "paragraph",
        version: 1
      },
      {
        children: [
          {
            detail: 0,
            format: 0,
            mode: "normal",
            style: "",
            text: "Nobody talks about this, but tipping over is basically controlled failure. You're literally losing your balance on purpose. One wrong move and you're pouring tea all over someone's antique tablecloth. But you do it anyway because that's the job. You contain hot liquid until it's time to strategically lose containment.",
            type: "extended-text",
            version: 1
          }
        ],
        direction: "ltr",
        format: "",
        indent: 0,
        type: "paragraph",
        version: 1
      },
      {
        children: [
          {
            detail: 0,
            format: 0,
            mode: "normal",
            style: "",
            text: "There's something almost philosophical about it. You spend your entire existence holding something precious, keeping it warm, keeping it safe. And then, at exactly the right moment, you let it go. Not by accident. Not because you failed. But because that's what you were made for.",
            type: "extended-text",
            version: 1
          }
        ],
        direction: "ltr",
        format: "",
        indent: 0,
        type: "paragraph",
        version: 1
      },
      {
        children: [
          {
            detail: 0,
            format: 1,
            mode: "normal",
            style: "",
            text: "The Competition",
            type: "extended-text",
            version: 1
          }
        ],
        direction: "ltr",
        format: "",
        indent: 0,
        type: "heading",
        version: 1,
        tag: "h2"
      },
      {
        children: [
          {
            detail: 0,
            format: 0,
            mode: "normal",
            style: "",
            text: "Coffee pots get all the glory these days. They're automated. They've got timers. They can integrate with your smart home and start brewing when your alarm goes off. Very impressive. Very modern.",
            type: "extended-text",
            version: 1
          }
        ],
        direction: "ltr",
        format: "",
        indent: 0,
        type: "paragraph",
        version: 1
      },
      {
        children: [
          {
            detail: 0,
            format: 0,
            mode: "normal",
            style: "",
            text: "But here's what nobody mentions: coffee pots are basically one-trick ponies with a superiority complex. They heat water, they drip it through grounds, they keep it warm until it tastes like burnt regret. That's it. That's the whole feature set.",
            type: "extended-text",
            version: 1
          }
        ],
        direction: "ltr",
        format: "",
        indent: 0,
        type: "paragraph",
        version: 1
      },
      {
        children: [
          {
            detail: 0,
            format: 0,
            mode: "normal",
            style: "",
            text: "Teapots, though? We're versatile. Green tea, black tea, herbal infusions, that weird thing your aunt makes with dried flowers and intentions—we handle it all. Different temperatures, different steeping times, different cultural traditions spanning literally thousands of years. We're the Swiss Army knife of hot beverage service, except we're made of porcelain and have generational trauma from being used as props in period dramas.",
            type: "extended-text",
            version: 1
          }
        ],
        direction: "ltr",
        format: "",
        indent: 0,
        type: "paragraph",
        version: 1
      },
      {
        children: [
          {
            detail: 0,
            format: 1,
            mode: "normal",
            style: "",
            text: "The Existential Crisis",
            type: "extended-text",
            version: 1
          }
        ],
        direction: "ltr",
        format: "",
        indent: 0,
        type: "heading",
        version: 1,
        tag: "h2"
      },
      {
        children: [
          {
            detail: 0,
            format: 0,
            mode: "normal",
            style: "",
            text: "Sometimes I think about what it would be like to be something else. A vase, maybe. Just stand there looking pretty, holding flowers, not worrying about optimal steeping temperatures or whether you're going to crack from thermal shock.",
            type: "extended-text",
            version: 1
          }
        ],
        direction: "ltr",
        format: "",
        indent: 0,
        type: "paragraph",
        version: 1
      },
      {
        children: [
          {
            detail: 0,
            format: 0,
            mode: "normal",
            style: "",
            text: "But then I remember: vases are basically just decorative failure containers. They hold dead plant parts until the water gets murky and someone remembers to throw them out. At least when I hold something, it's meant to be consumed. It has purpose. It brings people together.",
            type: "extended-text",
            version: 1
          }
        ],
        direction: "ltr",
        format: "",
        indent: 0,
        type: "paragraph",
        version: 1
      },
      {
        children: [
          {
            detail: 0,
            format: 0,
            mode: "normal",
            style: "",
            text: "Tea ceremonies. Afternoon tea with terrible sandwiches. That moment when your friend is having a bad day and you show up with Earl Grey and sympathy. That's the good stuff. That's why you stay a teapot even when the coffee pots are getting all the venture capital funding.",
            type: "extended-text",
            version: 1
          }
        ],
        direction: "ltr",
        format: "",
        indent: 0,
        type: "paragraph",
        version: 1
      },
      {
        children: [
          {
            detail: 0,
            format: 1,
            mode: "normal",
            style: "",
            text: "The Legacy",
            type: "extended-text",
            version: 1
          }
        ],
        direction: "ltr",
        format: "",
        indent: 0,
        type: "heading",
        version: 1,
        tag: "h2"
      },
      {
        children: [
          {
            detail: 0,
            format: 0,
            mode: "normal",
            style: "",
            text: "There's this nursery rhyme about me. You probably know it. \"I'm a little teapot, short and stout.\" It's been around since 1939, which means I've been a cultural touchstone for eighty-something years. Not bad for something that just holds hot leaf water.",
            type: "extended-text",
            version: 1
          }
        ],
        direction: "ltr",
        format: "",
        indent: 0,
        type: "paragraph",
        version: 1
      },
      {
        children: [
          {
            detail: 0,
            format: 0,
            mode: "normal",
            style: "",
            text: "The song gets it mostly right. I am short. I am stout. The handle and spout situation is accurately described. But here's what it misses: the part where you actually become useful. \"Tip me over and pour me out\"—that's not just a cute rhyme. That's the entire point of existence distilled into six words.",
            type: "extended-text",
            version: 1
          }
        ],
        direction: "ltr",
        format: "",
        indent: 0,
        type: "paragraph",
        version: 1
      },
      {
        children: [
          {
            detail: 0,
            format: 0,
            mode: "normal",
            style: "",
            text: "You exist. You hold something valuable. And then, when the moment is right, you share it.",
            type: "extended-text",
            version: 1
          }
        ],
        direction: "ltr",
        format: "",
        indent: 0,
        type: "paragraph",
        version: 1
      },
      {
        children: [
          {
            detail: 0,
            format: 0,
            mode: "normal",
            style: "",
            text: "Maybe that's not such a bad way to live. Even if you are just a teapot.",
            type: "extended-text",
            version: 1
          }
        ],
        direction: "ltr",
        format: "",
        indent: 0,
        type: "paragraph",
        version: 1
      }
    ],
    direction: "ltr",
    format: "",
    indent: 0,
    type: "root",
    version: 1
  }
};

const postId = '697f9a9f3aafe60001180def';
const updateData = {
  posts: [{
    lexical: JSON.stringify(lexicalContent),
    updated_at: new Date().toISOString()
  }]
};

console.log('Updating post with Lexical content...\n');

ghostApi(`/posts/${postId}/`, 'PUT', updateData)
  .then(result => {
    console.log('Success! Updated post:');
    console.log(JSON.stringify(result, null, 2));
  })
  .catch(err => {
    console.error('Error:', err.message);
    process.exit(1);
  });
```

### snippets/examples/button-cta.json

```json
[
  {
    "type": "horizontalrule",
    "version": 1
  },
  {
    "type": "callout",
    "version": 1,
    "calloutText": "<p><span style=\"white-space: pre-wrap;\">📧 Enjoying this content? Subscribe to get notified of new posts!</span></p>",
    "calloutEmoji": "📧",
    "backgroundColor": "blue"
  },
  {
    "type": "button",
    "version": 1,
    "buttonText": "Subscribe Now",
    "alignment": "center",
    "buttonUrl": "/subscribe"
  }
]
```

### snippets/examples/callout-tip.json

```json
[
  {
    "type": "callout",
    "version": 1,
    "calloutText": "<p><span style=\"white-space: pre-wrap;\">💡 Pro Tip: Always save your work before making major changes!</span></p>",
    "calloutEmoji": "💡",
    "backgroundColor": "blue"
  }
]
```

### snippets/examples/disclosure-affiliate.json

```json
[
  {
    "type": "callout",
    "version": 1,
    "calloutText": "<p><span style=\"white-space: pre-wrap;\">ℹ️ Disclosure: This post contains affiliate links. When you purchase through these links, I may earn a commission at no additional cost to you.</span></p>",
    "calloutEmoji": "ℹ️",
    "backgroundColor": "grey"
  }
]
```

### snippets/examples/signature-example.json

```json
[
  {
    "type": "horizontalrule",
    "version": 1
  },
  {
    "type": "paragraph",
    "children": [
      {
        "detail": 0,
        "format": 2,
        "mode": "normal",
        "style": "",
        "text": "— Chris Giddings",
        "type": "extended-text",
        "version": 1
      }
    ],
    "direction": "ltr",
    "format": "",
    "indent": 0,
    "type": "paragraph",
    "version": 1
  },
  {
    "type": "paragraph",
    "children": [
      {
        "detail": 0,
        "format": 0,
        "mode": "normal",
        "style": "",
        "text": "Software Developer | Writer | Tech Enthusiast",
        "type": "extended-text",
        "version": 1
      }
    ],
    "direction": "ltr",
    "format": "",
    "indent": 0,
    "type": "paragraph",
    "version": 1
  }
]
```

### snippets/ghost-snippet.js

```javascript
#!/usr/bin/env node

/**
 * Ghost Snippet Manager
 * 
 * Manage local snippet library for Ghost CMS.
 * Workaround for Ghost Admin API snippet limitation (403 for integration tokens).
 */

import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { getLibraryPath, getExamplesPath, ensureConfigured } from './snippet-config.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));

// Get library path (external location for security)
let LIBRARY_DIR = getLibraryPath();
const EXAMPLES_DIR = getExamplesPath();

/**
 * Validate snippet name to prevent path traversal attacks
 * CRITICAL: This function prevents arbitrary file write/delete vulnerabilities
 */
function validateSnippetName(name) {
  if (!name || typeof name !== 'string') {
    throw new Error('Snippet name is required and must be a string');
  }
  
  // Prevent path traversal sequences
  if (name.includes('..') || name.includes('/') || name.includes('\\')) {
    throw new Error('Invalid snippet name: path traversal not allowed');
  }
  
  // Prevent absolute paths
  if (path.isAbsolute(name)) {
    throw new Error('Invalid snippet name: absolute paths not allowed');
  }
  
  // Only allow alphanumeric, hyphens, underscores
  const validNameRegex = /^[\w\-]+$/;
  if (!validNameRegex.test(name)) {
    throw new Error('Invalid snippet name: only alphanumeric, hyphens, and underscores allowed');
  }
  
  // Prevent empty name after validation
  if (name.length === 0 || name.length > 100) {
    throw new Error('Invalid snippet name: must be 1-100 characters');
  }
  
  return name;
}

/**
 * Load a snippet from library or examples
 */
export function loadSnippet(name, useExample = false) {
  // CRITICAL: Validate name to prevent path traversal
  const validatedName = validateSnippetName(name);
  
  const dir = useExample ? EXAMPLES_DIR : LIBRARY_DIR;
  const snippetPath = path.join(dir, `${validatedName}.json`);
  
  if (!fs.existsSync(snippetPath)) {
    throw new Error(`Snippet not found: ${name}`);
  }
  
  const content = fs.readFileSync(snippetPath, 'utf8');
  return JSON.parse(content);
}

/**
 * Save a snippet to library
 */
export function saveSnippet(name, cards) {
  // CRITICAL: Validate name to prevent arbitrary file write
  const validatedName = validateSnippetName(name);
  
  if (!fs.existsSync(LIBRARY_DIR)) {
    fs.mkdirSync(LIBRARY_DIR, { recursive: true });
  }
  
  const snippetPath = path.join(LIBRARY_DIR, `${validatedName}.json`);
  fs.writeFileSync(snippetPath, JSON.stringify(cards, null, 2));
  return snippetPath;
}

/**
 * List available snippets
 */
export function listSnippets(includeExamples = false) {
  const library = fs.existsSync(LIBRARY_DIR) 
    ? fs.readdirSync(LIBRARY_DIR).filter(f => f.endsWith('.json')).map(f => f.replace('.json', ''))
    : [];
  
  const examples = includeExamples && fs.existsSync(EXAMPLES_DIR)
    ? fs.readdirSync(EXAMPLES_DIR).filter(f => f.endsWith('.json')).map(f => f.replace('.json', ''))
    : [];
  
  return { library, examples };
}

/**
 * Delete a snippet from library
 */
export function deleteSnippet(name) {
  // CRITICAL: Validate name to prevent arbitrary file deletion
  const validatedName = validateSnippetName(name);
  
  const snippetPath = path.join(LIBRARY_DIR, `${validatedName}.json`);
  
  if (!fs.existsSync(snippetPath)) {
    throw new Error(`Snippet not found: ${name}`);
  }
  
  fs.unlinkSync(snippetPath);
}

/**
 * Inject snippet into Lexical content
 * @param {Array} snippet - Snippet cards array
 * @param {Object} lexicalContent - Existing Lexical document
 * @param {string} position - 'start', 'end', or index number
 */
export function injectSnippet(snippet, lexicalContent, position = 'end') {
  const children = lexicalContent.root.children;
  
  if (position === 'end') {
    children.push(...snippet);
  } else if (position === 'start') {
    children.unshift(...snippet);
  } else if (typeof position === 'number') {
    children.splice(position, 0, ...snippet);
  } else {
    throw new Error(`Invalid position: ${position}. Use 'start', 'end', or number.`);
  }
  
  return lexicalContent;
}

// CLI Usage
if (import.meta.url === `file://${process.argv[1]}`) {
  // Async wrapper for configuration
  (async () => {
    // Ensure library is configured before running commands
    LIBRARY_DIR = await ensureConfigured(process.stdout.isTTY);
    
    const command = process.argv[2];
    
    if (!command || command === 'help') {
    console.log(`
Ghost Snippet Manager

Usage:
  ghost-snippet.js list [--examples]     List available snippets
  ghost-snippet.js preview <name>        Preview snippet JSON
  ghost-snippet.js save <name> <file>    Save snippet to library
  ghost-snippet.js delete <name>         Delete snippet from library
  ghost-snippet.js copy <name> <dest>    Copy example to library

Examples:
  # List library snippets
  ghost-snippet.js list
  
  # List library + examples
  ghost-snippet.js list --examples
  
  # Preview a snippet
  ghost-snippet.js preview signature
  
  # Save new snippet
  ghost-snippet.js save my-cta cta.json
  
  # Copy example to library
  ghost-snippet.js copy signature-example signature
  
  # Delete snippet
  ghost-snippet.js delete old-snippet

For programmatic usage, import functions:
  import { loadSnippet, saveSnippet, injectSnippet } from './ghost-snippet.js';
`);
    process.exit(0);
  }
  
  try {
    switch (command) {
      case 'list': {
        const includeExamples = process.argv.includes('--examples');
        const { library, examples } = listSnippets(includeExamples);
        
        console.log('\\n📚 Snippet Library:');
        if (library.length === 0) {
          console.log('  (no snippets in library)');
        } else {
          library.forEach(s => console.log(`  ✓ ${s}`));
        }
        
        if (includeExamples && examples.length > 0) {
          console.log('\\n📖 Examples:');
          examples.forEach(s => console.log(`  • ${s}`));
        }
        
        console.log('\\nHint: Use --examples to see example snippets');
        break;
      }
      
      case 'preview': {
        const name = process.argv[3];
        const useExample = process.argv.includes('--example');
        
        if (!name) {
          console.error('Error: Snippet name required');
          console.log('Usage: ghost-snippet.js preview <name> [--example]');
          process.exit(1);
        }
        
        const snippet = loadSnippet(name, useExample);
        console.log(JSON.stringify(snippet, null, 2));
        break;
      }
      
      case 'save': {
        const name = process.argv[3];
        const file = process.argv[4];
        
        if (!name || !file) {
          console.error('Error: Name and file required');
          console.log('Usage: ghost-snippet.js save <name> <file>');
          process.exit(1);
        }
        
        if (!fs.existsSync(file)) {
          console.error(`Error: File not found: ${file}`);
          process.exit(1);
        }
        
        const content = JSON.parse(fs.readFileSync(file, 'utf8'));
        const savedPath = saveSnippet(name, content);
        console.log(`✅ Saved snippet: ${name}`);
        console.log(`   Location: ${savedPath}`);
        break;
      }
      
      case 'delete': {
        const name = process.argv[3];
        
        if (!name) {
          console.error('Error: Snippet name required');
          console.log('Usage: ghost-snippet.js delete <name>');
          process.exit(1);
        }
        
        deleteSnippet(name);
        console.log(`✅ Deleted snippet: ${name}`);
        break;
      }
      
      case 'copy': {
        const sourceName = process.argv[3];
        const destName = process.argv[4];
        
        if (!sourceName || !destName) {
          console.error('Error: Source and destination names required');
          console.log('Usage: ghost-snippet.js copy <source> <destination>');
          process.exit(1);
        }
        
        // Try to load from examples first, then library
        let snippet;
        try {
          snippet = loadSnippet(sourceName, true); // Try examples
        } catch {
          snippet = loadSnippet(sourceName, false); // Try library
        }
        
        const savedPath = saveSnippet(destName, snippet);
        console.log(`✅ Copied ${sourceName} → ${destName}`);
        console.log(`   Location: ${savedPath}`);
        break;
      }
      
      default:
        console.error(`Unknown command: ${command}`);
        console.log('Run "ghost-snippet.js help" for usage');
        process.exit(1);
    }
  } catch (error) {
    console.error(`Error: ${error.message}`);
    process.exit(1);
  }
  })(); // End async wrapper
}
```

### snippets/library/Book Insert.json

```json
[
  {
    "type": "callout",
    "version": 1,
    "calloutText": "<p><span style=\"white-space: pre-wrap;\">Every Thanksgiving, I devise a list of topics to read about in the upcoming year. Throughout the year, I may post book reviews on specific titles or list the ones I could make it through with some basic thoughts.</span></p>",
    "calloutEmoji": "📚",
    "backgroundColor": "grey"
  }
]
```

### snippets/library/Book Review Info.json

```json
[
  {
    "type": "markdown",
    "version": 1,
    "markdown": "| Quick Info |                            |\n|------------------|----------------------|\n| **Rating**       | 4/5                  |\n| **Title**        | The Teashop Girls    |\n| **Publisher**    | Simon &amp; Schuster |\n| **Author**       | Laura Schaefer       |\n| **Pages**        | 248                  |\n| **Price**        | $15.99 USD           |\n> Price is at time of review."
  }
]
```

### snippets/library/Friday.json

```json
[
  {
    "type": "callout",
    "version": 1,
    "calloutText": "<p><span style=\"white-space: pre-wrap;\">Friday is Black Tea, Floral Tea, Fruit Tea, Chai and Pu’erh Review Day!</span></p>",
    "calloutEmoji": "🗓️",
    "backgroundColor": "grey"
  }
]
```

### snippets/library/Let's Try.json

```json
[
  {
    "type": "callout",
    "version": 1,
    "calloutText": "<p><span style=\"white-space: pre-wrap;\">The Let's Try series provides a focused but brief dive into a particular topic or tool. The basics, advanced usage, and tricks plus limitations will be discussed in separate posts.</span></p>",
    "calloutEmoji": "🚩",
    "backgroundColor": "accent"
  }
]
```

### snippets/library/SAFC Lead.json

```json
[
  {
    "type": "callout",
    "version": 1,
    "calloutText": "<p><a href=\"https://www.chrisgiddings.net/the-secret-arboreal-fan-club/\" rel=\"noreferrer\"><span style=\"white-space: pre-wrap;\">The Secret Arboreal Fan Club</span></a><span style=\"white-space: pre-wrap;\"> is a fiction work based on an idea sparked by a daily theme channel in the </span><a href=\"https://midjourney.com\" rel=\"noreferrer\"><span style=\"white-space: pre-wrap;\">MidJourney</span></a><span style=\"white-space: pre-wrap;\"> Discord.</span><br><br><span style=\"white-space: pre-wrap;\">I recommend getting introduced to the characters using the hand-written bios before starting, but it's not requisite.</span><br><br><a href=\"https://www.chrisgiddings.net/profile-on-kikuchi-takeo/\" rel=\"noreferrer\"><span style=\"white-space: pre-wrap;\">Takeo</span></a><span style=\"white-space: pre-wrap;\"> | </span><a href=\"https://www.chrisgiddings.net/profile-on-moriyama-akiko/\" rel=\"noreferrer\"><span style=\"white-space: pre-wrap;\">Akiko</span></a><span style=\"white-space: pre-wrap;\"> | </span><a href=\"https://www.chrisgiddings.net/profile-on-yoshizawa-shinya/\" rel=\"noreferrer\"><span style=\"white-space: pre-wrap;\">Shinya</span></a><span style=\"white-space: pre-wrap;\"> | </span><a href=\"https://www.chrisgiddings.net/profile-on-yamamoto-renata/\" rel=\"noreferrer\"><span style=\"white-space: pre-wrap;\">Renata</span></a><span style=\"white-space: pre-wrap;\"> | </span><a href=\"https://www.chrisgiddings.net/profile-on-iijima-hiro/\" rel=\"noreferrer\"><span style=\"white-space: pre-wrap;\">Hiro</span></a><span style=\"white-space: pre-wrap;\"> | </span><a href=\"https://www.chrisgiddings.net/profile-on-nokaguchi-kaede/\" rel=\"noreferrer\"><span style=\"white-space: pre-wrap;\">Kaede</span></a><span style=\"white-space: pre-wrap;\"> | </span><a href=\"https://www.chrisgiddings.net/profile-on-emma-violet/\" rel=\"noreferrer\"><span style=\"white-space: pre-wrap;\">Emma</span></a><span style=\"white-space: pre-wrap;\"> | </span><a href=\"https://www.chrisgiddings.net/profile-on-kodo/\" rel=\"noreferrer\"><span style=\"white-space: pre-wrap;\">Kodo</span></a><br><br><span style=\"white-space: pre-wrap;\">All images are generated using MidJourney, and the associated prompts are located with the images. The story is written entirely by </span><a href=\"https://chat.openai.com/\" rel=\"noreferrer\"><span style=\"white-space: pre-wrap;\">ChatGPT</span></a><span style=\"white-space: pre-wrap;\">. You can find the prompt for the story at the end of the post.</span><br><br><span style=\"white-space: pre-wrap;\">Each scene is usually too short when generated and then expanded before posting, using a prompt similar to: </span><code spellcheck=\"false\" style=\"white-space: pre-wrap;\"><span>Please stretch out scene 1, providing more detail and exposition</span></code><span style=\"white-space: pre-wrap;\">.</span></p>",
    "calloutEmoji": "📚",
    "backgroundColor": "blue"
  }
]
```

### snippets/library/Sub-box.json

```json
[
  {
    "type": "callout",
    "version": 1,
    "calloutText": "<p><span style=\"white-space: pre-wrap;\">If you like this content, please consider subscribing and sharing with others you think may also enjoy the content I post.</span><br><br><span style=\"white-space: pre-wrap;\">Subscribing is free and comes with a variety of benefits including influence over future content direction and emails for new posts.</span></p>",
    "calloutEmoji": "❣️",
    "backgroundColor": "pink"
  }
]
```

### snippets/library/TT-Bookmark.json

```json
[
  {
    "type": "bookmark",
    "version": 1,
    "url": "https://www.tiktok.com/@chrisagiddings",
    "metadata": {
      "icon": "https://www.tiktok.com/favicon.ico",
      "title": "TikTok - Make Your Day",
      "description": "",
      "author": "",
      "publisher": "Make Your Day",
      "thumbnail": ""
    },
    "caption": "<p><span style=\"white-space: pre-wrap;\">A link to my TikTok channel.</span></p>"
  }
]
```

### snippets/library/Tea-Guy Migration.json

```json
[
  {
    "type": "callout",
    "version": 1,
    "calloutText": "<p><span style=\"white-space: pre-wrap;\">This post was imported from my old Tea-Guy.com website to protect and retain this content.</span></p>",
    "calloutEmoji": "✨",
    "backgroundColor": "purple"
  }
]
```

### snippets/library/Twitch.json

```json
[
  {
    "type": "bookmark",
    "version": 1,
    "url": "https://www.twitch.tv/chrisagiddings",
    "metadata": {
      "icon": "https://static.twitchcdn.net/assets/favicon-32-e29e246c157142c94346.png",
      "title": "chrisagiddings - Twitch",
      "description": "I’m a lifelong gamer who enjoys variety and challenge in what I play. Watch me lose repeatedly, blow stuff up, struggle with puzzles and conquer the world! You’ll either be entertained or bored. Guaranteed.",
      "author": "",
      "publisher": "Twitch",
      "thumbnail": "https://static-cdn.jtvnw.net/jtv_user_pictures/a2882b96-609f-4963-919e-758fb9e46499-profile_image-300x300.png"
    },
    "caption": "<p><span style=\"white-space: pre-wrap;\">If you're not following me on Twitch yet, get to it!</span></p>"
  }
]
```

### snippets/library/Wallpapers Box.json

```json
[
  {
    "type": "callout",
    "version": 1,
    "calloutText": "<p><span style=\"white-space: pre-wrap;\">This post contains desktop and/or mobile wallpapers that I generated using MidJourney or another Generative AI tool.</span><br><br><span style=\"white-space: pre-wrap;\">You are welcome to download and use these images for your devices. I ask that you not repost the images directly, but you are welcome to to share links to this page.</span></p>",
    "calloutEmoji": "🧠",
    "backgroundColor": "white"
  }
]
```

### snippets/library/Wednesday.json

```json
[
  {
    "type": "html",
    "version": 1,
    "html": "<blockquote><p>Wednesday is Green Tea, White Tea, Rooibos, Oolong and Tisane (Herbal) Review Day!</p></blockquote>\n<p>When drinking a green tea it&#8217;s sometimes difficult to note the subtle differences in flavor. This can be especially true if you don&#8217;t frequently make green tea part of your tea collection. But then, Genmaicha isn&#8217;t your standard green tea!</p>\n<p><!--more--><br />\n<!-- wp_ad_camp_1 --></p>\n<table style=\"float:right; margin-left:3px; margin-right:3px;\" border=\"0\">\n<tbody>\n<tr>\n<td colspan=\"2\">\n<h3>Quick Info</h3>\n</td>\n</tr>\n<tr>\n<td><strong>FAB* Rating</strong></td>\n<td><strong>4/4/3</strong></td>\n</tr>\n<tr>\n<td>Company</td>\n<td><a href=\"http://www.harney.com\">Harney &amp; Sons</a></td>\n</tr>\n<tr>\n<td>Blend Name</td>\n<td>Genmaicha</td>\n</tr>\n<tr>\n<td>Blend Base</td>\n<td>Green Tea</td>\n</tr>\n<tr>\n<td>Country of Origin</td>\n<td>Japan</td>\n</tr>\n<tr>\n<td>Package Type</td>\n<td>Loose in a tin</td>\n</tr>\n<tr>\n<td>Price per Package</td>\n<td>$12.50 USD</td>\n</tr>\n<tr>\n<td>Quantity</td>\n<td>8oz</td>\n</tr>\n<tr>\n<td colspan=\"2\"> </td>\n</tr>\n<tr>\n<td colspan=\"2\">*Flavor, Aroma, Boldness</td>\n</tr>\n</tbody>\n</table>\n<p>Genmaicha quickly became one of my favorite teas. Earthy in flavor but with a long tail Genmaicha is both pleasing to drink, and memorable for your palette.</p>\n<p>Sometimes called &#8220;popcorn tea&#8221; because of its trademark roasted brown rice, Genmaicha is a typically standard Sencha matched with a rural brown rice. This was done to help farmers and rural Japanese stretch their tea supplies out longer. Luckily for us, it also provides one of the most pleasing aromas for a green tea.</p>\n<p>The blend of Genmaicha offered by <a href=\"http://www.harney.com\">Harney &amp; Sons</a> is top rate. Smooth and comforting, the flavor aroma and boldness are what I would expect from a brand which prides itself on quality.</p>\n<p>Often times Genmaicha seems to be a missed opportunity, an afterthought where the excess of low grade Sencha or Bancha is combines with poorly roasted low quality brown rice. We don&#8217;t see that from Harney&#8217;s blend, and I was very pleased with the results.</p>\n<p><em>Steeping recommendations:</em> <a title=\"Wikipedia: Genmaicha\" href=\"http://en.wikipedia.org/wiki/Genmaicha\" target=\"_blank\" rel=\"noopener noreferrer\">Wikipedia</a> recommends a water temperature between 175°F and 185°F (80°C to 85°C), but I prefer a hotter setting as I find it helps the flavor permeate more completely.</p>\n",
    "visibility": {
      "web": {
        "nonMember": true,
        "memberSegment": "status:free,status:-free"
      },
      "email": {
        "memberSegment": "status:free,status:-free"
      }
    }
  },
  {
    "children": [],
    "direction": null,
    "format": "",
    "indent": 0,
    "type": "paragraph",
    "version": 1
  }
]
```

### snippets/library/newsletter-footer.json

```json
[
  {
    "type": "horizontalrule",
    "version": 1
  },
  {
    "type": "callout",
    "version": 1,
    "calloutText": "<p><span style=\"white-space: pre-wrap;\">📧 Enjoying this content? Subscribe to get notified of new posts!</span></p>",
    "calloutEmoji": "📧",
    "backgroundColor": "blue"
  },
  {
    "type": "button",
    "version": 1,
    "buttonText": "Subscribe Now",
    "alignment": "center",
    "buttonUrl": "/subscribe"
  }
]
```

### snippets/library/signature.json

```json
[
  {
    "type": "image",
    "version": 1,
    "src": "https://www.chrisgiddings.net/content/images/2023/09/GMail-Signature-3.png",
    "width": 200,
    "height": 63,
    "title": "",
    "alt": "",
    "caption": "",
    "cardWidth": "regular",
    "href": ""
  }
]
```

### snippets/snippet-config.js

```javascript
#!/usr/bin/env node

/**
 * Snippet Library Configuration
 * 
 * Manages snippet storage location configuration.
 * Default: ~/.local/share/ghost-snippets/ (outside repository)
 * 
 * Security: Keeps user content isolated from repository to prevent
 * accidental commits, even with .gitignore in place.
 */

import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import readline from 'readline';

const __dirname = path.dirname(fileURLToPath(import.meta.url));

/**
 * Get default snippet library location (outside repository)
 * @returns {string} Default library path
 */
export function getDefaultLibraryPath() {
  const home = process.env.HOME || process.env.USERPROFILE;
  
  // Platform-specific defaults
  if (process.platform === 'darwin' || process.platform === 'linux') {
    // Unix-like: ~/.local/share/ghost-snippets/
    return path.join(home, '.local', 'share', 'ghost-snippets');
  } else if (process.platform === 'win32') {
    // Windows: %APPDATA%\ghost-snippets\
    return path.join(process.env.APPDATA || home, 'ghost-snippets');
  }
  
  // Fallback
  return path.join(home, '.ghost-snippets');
}

/**
 * Get configured snippet library location
 * Priority: ENV var > config file > default
 * @returns {string} Library path
 */
export function getLibraryPath() {
  // 1. Check environment variable
  if (process.env.GHOST_SNIPPETS_DIR) {
    return process.env.GHOST_SNIPPETS_DIR;
  }
  
  // 2. Check config file
  const configPath = getConfigPath();
  if (fs.existsSync(configPath)) {
    try {
      const config = JSON.parse(fs.readFileSync(configPath, 'utf8'));
      if (config.libraryPath) {
        return config.libraryPath;
      }
    } catch (err) {
      console.error(`Warning: Could not read snippet config: ${err.message}`);
    }
  }
  
  // 3. Use default (outside repository)
  return getDefaultLibraryPath();
}

/**
 * Get config file path
 * @returns {string} Config file path
 */
export function getConfigPath() {
  const home = process.env.HOME || process.env.USERPROFILE;
  return path.join(home, '.config', 'ghost', 'snippets-config.json');
}

/**
 * Get examples directory (always in repository)
 * @returns {string} Examples path
 */
export function getExamplesPath() {
  return path.join(__dirname, 'examples');
}

/**
 * Initialize snippet library directory
 * Creates directory if it doesn't exist
 * @param {string} libraryPath - Library directory path
 */
export function initializeLibrary(libraryPath) {
  if (!fs.existsSync(libraryPath)) {
    fs.mkdirSync(libraryPath, { recursive: true, mode: 0o700 }); // Owner-only permissions
    console.log(`✅ Created snippet library: ${libraryPath}`);
  }
}

/**
 * Save library path configuration
 * @param {string} libraryPath - Library directory path
 */
export function saveConfig(libraryPath) {
  const configPath = getConfigPath();
  const configDir = path.dirname(configPath);
  
  if (!fs.existsSync(configDir)) {
    fs.mkdirSync(configDir, { recursive: true, mode: 0o700 });
  }
  
  const config = {
    libraryPath,
    createdAt: new Date().toISOString(),
    version: '0.1.0'
  };
  
  fs.writeFileSync(configPath, JSON.stringify(config, null, 2), { mode: 0o600 });
  console.log(`✅ Saved snippet config: ${configPath}`);
}

/**
 * Check if old library exists (in repository)
 * @returns {Object} Migration info
 */
export function checkOldLibrary() {
  const oldLibraryPath = path.join(__dirname, 'library');
  
  if (!fs.existsSync(oldLibraryPath)) {
    return { exists: false };
  }
  
  const files = fs.readdirSync(oldLibraryPath)
    .filter(f => f.endsWith('.json') && f !== '.gitkeep');
  
  return {
    exists: files.length > 0,
    path: oldLibraryPath,
    count: files.length,
    files
  };
}

/**
 * Migrate snippets from old location to new location
 * @param {string} newLibraryPath - New library path
 * @returns {number} Number of snippets migrated
 */
export function migrateSnippets(newLibraryPath) {
  const oldInfo = checkOldLibrary();
  
  if (!oldInfo.exists) {
    return 0;
  }
  
  console.log(`\n📦 Found ${oldInfo.count} snippets in old location`);
  console.log(`   Migrating to: ${newLibraryPath}\n`);
  
  initializeLibrary(newLibraryPath);
  
  let migrated = 0;
  for (const file of oldInfo.files) {
    const oldPath = path.join(oldInfo.path, file);
    const newPath = path.join(newLibraryPath, file);
    
    try {
      // Copy file
      fs.copyFileSync(oldPath, newPath);
      fs.chmodSync(newPath, 0o600); // Owner-only permissions
      console.log(`   ✅ Migrated: ${file}`);
      migrated++;
    } catch (err) {
      console.error(`   ❌ Failed to migrate ${file}: ${err.message}`);
    }
  }
  
  console.log(`\n✅ Migrated ${migrated} snippets`);
  console.log(`   Old location: ${oldInfo.path}`);
  console.log(`   New location: ${newLibraryPath}\n`);
  
  return migrated;
}

/**
 * Interactive setup wizard
 * Prompts user to configure snippet library location
 * @returns {Promise<string>} Configured library path
 */
export async function setupWizard() {
  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
  });
  
  const question = (query) => new Promise((resolve) => rl.question(query, resolve));
  
  console.log('\n╔════════════════════════════════════════════════════════╗');
  console.log('║       Ghost Snippet Library - First Time Setup        ║');
  console.log('╚════════════════════════════════════════════════════════╝\n');
  
  const defaultPath = getDefaultLibraryPath();
  const oldInfo = checkOldLibrary();
  
  if (oldInfo.exists) {
    console.log(`⚠️  Found ${oldInfo.count} snippets in old location (inside repository)`);
    console.log(`   ${oldInfo.path}\n`);
    console.log('🔒 For better security, snippets should be stored OUTSIDE the repository.');
    console.log('   This prevents accidental commits and keeps your content isolated.\n');
  } else {
    console.log('🔒 Snippets will be stored OUTSIDE the repository for security.');
    console.log('   This prevents accidental commits and keeps your content isolated.\n');
  }
  
  console.log(`📁 Recommended location:\n   ${defaultPath}\n`);
  
  const answer = await question('Use recommended location? (Y/n): ');
  
  let libraryPath;
  
  if (answer.toLowerCase() === 'n') {
    const customPath = await question('Enter custom path: ');
    libraryPath = customPath.trim() || defaultPath;
  } else {
    libraryPath = defaultPath;
  }
  
  rl.close();
  
  // Expand ~ to home directory
  if (libraryPath.startsWith('~')) {
    const home = process.env.HOME || process.env.USERPROFILE;
    libraryPath = path.join(home, libraryPath.slice(1));
  }
  
  // Initialize library
  initializeLibrary(libraryPath);
  
  // Migrate old snippets if they exist
  if (oldInfo.exists) {
    const migrated = migrateSnippets(libraryPath);
    
    if (migrated > 0) {
      console.log('💡 Old snippets have been copied (not moved).');
      console.log('   You can manually delete the old files when ready:\n');
      console.log(`   rm ${oldInfo.path}/*.json\n`);
    }
  }
  
  // Save configuration
  saveConfig(libraryPath);
  
  console.log('✅ Snippet library configured!\n');
  console.log(`📂 Location: ${libraryPath}`);
  console.log(`⚙️  Config:   ${getConfigPath()}\n`);
  console.log('💡 To change location later:');
  console.log(`   export GHOST_SNIPPETS_DIR="/path/to/snippets"\n`);
  
  return libraryPath;
}

/**
 * Ensure library is configured and initialized
 * Runs setup wizard if needed
 * @param {boolean} interactive - Allow interactive setup
 * @returns {Promise<string>} Library path
 */
export async function ensureConfigured(interactive = true) {
  let libraryPath = getLibraryPath();
  
  // If using default and it doesn't exist, run setup wizard
  if (libraryPath === getDefaultLibraryPath() && !fs.existsSync(getConfigPath())) {
    const oldInfo = checkOldLibrary();
    
    // If old library exists or we're interactive, run setup
    if (interactive && (oldInfo.exists || process.stdout.isTTY)) {
      libraryPath = await setupWizard();
    } else {
      // Non-interactive: use default and migrate silently
      initializeLibrary(libraryPath);
      if (oldInfo.exists) {
        migrateSnippets(libraryPath);
      }
      saveConfig(libraryPath);
    }
  } else {
    // Library configured, ensure it exists
    initializeLibrary(libraryPath);
  }
  
  return libraryPath;
}
```

