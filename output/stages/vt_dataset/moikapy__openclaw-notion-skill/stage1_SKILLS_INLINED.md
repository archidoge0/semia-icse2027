---
name: notion
version: 0.1.0
description: Integrate with Notion workspaces to read pages, query databases, create entries, and manage content. Perfect for knowledge bases, project tracking, content calendars, CRMs, and collaborative documentation. Works with any Notion page or database you explicitly share with the integration.
---

# Notion Integration

Connect your Notion workspace to OpenClaw for seamless knowledge management and project tracking.

## When to Use This Skill

Use Notion when the user wants to:
- **Add items to a database** (backlog, todos, tracking)
- **Create new pages** in a database or as children of existing pages  
- **Query/search** their Notion workspace for information
- **Update existing pages** (status, notes, properties)
- **Read page content** or database entries

## Setup

### 1. Create Notion Integration
1. Go to [notion.so/my-integrations](https://www.notion.so/my-integrations)
2. Click **New integration**
3. Name it (e.g., "OpenClaw")
4. Select your workspace
5. Copy the **Internal Integration Token** (starts with `secret_`)
6. Save this token securely in OpenClaw config or environment: `NOTION_TOKEN=secret_...`

### 2. Share Pages with Integration
**Important:** Notion integrations have NO access by default. You must explicitly share:

1. Go to any page or database in Notion
2. Click **Share** → **Add connections**
3. Select your "OpenClaw" integration
4. The skill can now read/write to that specific page/database

### 3. Get Database/Page IDs

**From URL:**
- Database: `https://www.notion.so/workspace/XXXXXXXX?v=...` → ID is `XXXXXXXX` (32 chars)
- Page: `https://www.notion.so/workspace/XXXXXXXX` → ID is `XXXXXXXX`

**Note:** Remove hyphens when using IDs. Use the 32-character string.

## Core Operations

### Query Database

Retrieve entries from any database you've shared.

```typescript
// Using the Notion skill via exec
await exec({
  command: `node ~/.agents/skills/notion/notion-cli.js query-database ${databaseId}`
});

// With filters (example: status = "In Progress")
await exec({
  command: `node ~/.agents/skills/notion/notion-cli.js query-database ${databaseId} --filter '{"property":"Status","select":{"equals":"In Progress"}}'`
});
```

**Returns:** Array of pages with properties as configured in your database.

### Add Database Entry

Create a new row in a database.

```typescript
// Add entry with multiple properties
await exec({
  command: `node ~/.agents/skills/notion/notion-cli.js add-entry ${databaseId} \
    --title "My New Content Idea" \
    --properties '${JSON.stringify({
      "Status": { "select": { "name": "Idea" } },
      "Platform": { "multi_select": [{ "name": "X/Twitter" }] },
      "Tags": { "multi_select": [{ "name": "3D Printing" }, { "name": "AI" }] },
      "Priority": { "select": { "name": "High" } }
    })}'`
});
```

### Get Page Content

Read the content of any page (including database entries).

```typescript
await exec({
  command: `node ~/.agents/skills/notion/notion-cli.js get-page ${pageId}`
});
```

**Returns:** Page title, properties, and block content (text, headings, lists, etc.).

### Update Page

Modify properties or append content to an existing page.

```typescript
// Update properties
await exec({
  command: `node ~/.agents/skills/notion/notion-cli.js update-page ${pageId} \
    --properties '${JSON.stringify({
      "Status": { "select": { "name": "In Progress" } }
    })}'`
});

// Append content blocks
await exec({
  command: `node ~/.agents/skills/notion/notion-cli.js append-body ${pageId} \
    --text "Research Notes" --type h2`
});
```

### Search Notion

Find pages across your shared workspace.

```typescript
await exec({
  command: `node ~/.agents/skills/notion/notion-cli.js search "content ideas"`
});
```

## Common Use Cases

### Content Pipeline (Content Creator Workflow)

**Database Structure:**
- Title (title)
- Status (select: Idea → Draft → Scheduled → Posted)
- Platform (multi_select: X/Twitter, YouTube, MakerWorld, Blog)
- Publish Date (date)
- Tags (multi_select)
- Draft Content (rich_text)

**OpenClaw Integration:**
```typescript
// Research scout adds findings to Notion
await exec({
  command: `node ~/.agents/skills/notion/notion-cli.js add-entry ${contentDbId} \
    --title "New 3D Print Technique" \
    --properties '${JSON.stringify({
      "Status": { "select": { "name": "Idea" } },
      "Platform": { "multi_select": [{ "name": "YouTube" }] },
      "Tags": { "multi_select": [{ "name": "3D Printing" }] }
    })}'`
});

// Later: Update when drafting
await exec({
  command: `node ~/.agents/skills/notion/notion-cli.js update-page ${entryId} \
    --properties '${JSON.stringify({
      "Status": { "select": { "name": "Draft" } },
      "Draft Content": { "rich_text": [{ "text": { "content": "Draft text here..." } }] }
    })}'`
});
```

### Project Management (Solo Entrepreneur)

**Database Structure:**
- Name (title)
- Status (select: Not Started → In Progress → Blocked → Done)
- Priority (select: Low → Medium → High → Critical)
- Due Date (date)
- Estimated Hours (number)
- Actual Hours (number)
- Links (url)
- Notes (rich_text)

**Weekly Review Integration:**
```typescript
// Query all "In Progress" projects
await exec({
  command: `node ~/.agents/skills/notion/notion-cli.js query-database ${projectsDbId} --filter '{"property":"Status","select":{"equals":"In Progress"}}'`
});
```

### Customer/Quote CRM (3D Printing Business)

**Database Structure:**
- Customer Name (title)
- Status (select: Lead → Quote Sent → Ordered → Printing → Shipped)
- Email (email)
- Quote Value (number)
- Filament Type (select)
- Due Date (date)
- Shopify Order ID (rich_text)

**Shopify Integration:**
```typescript
// New order → create CRM entry
await exec({
  command: `node ~/.agents/skills/notion/notion-cli.js add-entry ${crmDbId} \
    --title "${customerName}" \
    --properties '${JSON.stringify({
      "Status": { "select": { "name": "Ordered" } },
      "Email": { "email": customerEmail },
      "Shopify Order ID": { "rich_text": [{ "text": { "content": orderId } }] }
    })}'`
});
```

### Knowledge Base (Wiki Replacement for MEMORY.md)

**Structure:** Hub page with nested pages:
- 🏠 Home (shared with integration)
  - SOPs
  - Troubleshooting
  - Design Patterns
  - Resource Links

**Query for quick reference:**
```typescript
// Search for "stringing" to find 3D print troubleshooting
await exec({
  command: `node ~/.agents/skills/notion/notion-cli.js search "stringing"`
});
```

## Property Types Reference

When creating/updating database entries, use these property value formats:

```typescript
// Title (always required for new pages)
{ "title": [{ "text": { "content": "Page Title" } }] }

// Select (single choice)
{ "select": { "name": "Option Name" } }

// Multi-select (multiple choices)
{ "multi_select": [{ "name": "Tag 1" }, { "name": "Tag 2" }] }

// Status (for new Status property type)
{ "status": { "name": "In progress" } }

// Text / Rich text
{ "rich_text": [{ "text": { "content": "Your text here" } }] }

// Number
{ "number": 42 }

// Date
{ "date": { "start": "2026-02-15" } }
{ "date": { "start": "2026-02-15T10:00:00", "end": "2026-02-15T12:00:00" } }

// Checkbox
{ "checkbox": true }

// Email
{ "email": "user@example.com" }

// URL
{ "url": "https://example.com" }

// Phone
{ "phone_number": "+1-555-123-4567" }

// Relation (link to another database entry)
{ "relation": [{ "id": "related-page-id-32chars" }] }
```

## Security & Permissions

**Critical Security Model:**
- ✅ Integration ONLY sees pages you explicitly share
- ✅ You control access per page/database
- ✅ Token stored securely in `~/.openclaw/.env` (never in code)
- ❌ Never commit `NOTION_TOKEN` to git
- ❌ Integration cannot access private teamspaces or other users' private pages

**Best Practices:**
1. Use a dedicated integration (don't reuse personal integrations)
2. Share minimum necessary pages (granular > broad)
3. Rotate token if compromised via Notion integration settings
4. Review shared connections periodically

## Environment Setup

Add to `~/.openclaw/.env`:
```bash
NOTION_TOKEN=secret_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

Or set per-command:
```bash
NOTION_TOKEN=secret_xxx node notion-cli.js ...
```

## Error Handling

Common errors and fixes:

| Error | Cause | Fix |
|-------|-------|-----|
| "API token is invalid" | Wrong token or integration deleted | Check token at notion.so/my-integrations |
| "object_not_found" | Page not shared with integration | Share page: Share → Add connections |
| "validation_error" | Property format incorrect | Check property type in database |
| "rate_limited" | Too many requests | Add delay between requests |

## Quick Install (One Command)

```bash
cd ~/.agents/skills/notion
./install.sh
```

**Manual install (if above fails):**
```bash
cd ~/.agents/skills/notion
npm install
```

That's it! No build step required for the standalone version.

## Quick Test

```bash
# After setting NOTION_TOKEN in ~/.openclaw/.env
node notion-cli.js test
```

## Smart ID Resolution

Reference entries by **Notion auto-ID** (e.g., `#3`) or **direct UUID**.

### By Notion ID (Recommended for Manual Use)

Use the number you see in your database's ID column:

```bash
# Get entry #3
node notion-cli.js get-page '#3' DATABASE_ID

# Add content to entry #3
node notion-cli.js append-body '#3' --database DATABASE_ID \
  --text "Research notes" --type h2

# Add bullet to entry #3
node notion-cli.js append-body '#3' --database DATABASE_ID \
  --text "Key finding" --type bullet
```

### By Direct UUID (For Automation)

```bash
# Using full UUID from Notion URL
node notion-cli.js get-page 2fb3e4ac...
node notion-cli.js append-body 2fb3e4ac... \
  --text "Content" --type paragraph
```

**Auto-detection:** Starts with `#` = Notion ID lookup. 32-char hex = Direct UUID.

**Pro Tip:** Add an `ID` property (type: unique ID) to auto-number entries as #1, #2, #3...

## Page Body Editing

Add rich content to page bodies, not just properties.

### Append Content Blocks

```bash
# Add heading
node notion-cli.js append-body PAGE_ID --text "Research Summary" --type h2

# Add paragraph (default)
node notion-cli.js append-body PAGE_ID --text "Detailed findings go here..."

# Add bullet list item
node notion-cli.js append-body PAGE_ID --text "First key finding" --type bullet

# Add numbered list item
node notion-cli.js append-body PAGE_ID --text "Step one description" --type numbered

# Add TODO checkbox
node notion-cli.js append-body PAGE_ID --text "Create video script" --type todo

# Add quote
node notion-cli.js append-body PAGE_ID --text "Important quote from source" --type quote

# Add code block
node notion-cli.js append-body PAGE_ID --text "const result = optimizeSupports();" --type code --lang javascript
```

### Supported Block Types

| Type | Description | Example Use |
|------|-------------|-------------|
| `paragraph` | Regular text (default) | Descriptions, explanations |
| `h1`, `h2`, `h3` | Headings | Section organization |
| `bullet` | Bulleted list | Key findings, features |
| `numbered` | Numbered list | Step-by-step instructions |
| `todo` | Checkbox item | Action items, tasks |
| `quote` | Blockquote | Source citations |
| `code` | Code block | Snippets, commands |
| `divider` | Horizontal line | Section separation |

### Get Page with Body Content

```bash
# Get full page including formatted body
node notion-cli.js get-page PAGE_ID
```

Returns:
- Page properties
- Formatted body blocks (type + content preview)
- Block count

### Advanced: Raw JSON Blocks

For complex layouts, use raw Notion block JSON:

```bash
node notion-cli.js append-body PAGE_ID --blocks '[
  {"object":"block","type":"heading_2","heading_2":{"rich_text":[{"text":{"content":"Research Notes"}}]}},
  {"object":"block","type":"bulleted_list_item","bulleted_list_item":{"rich_text":[{"text":{"content":"Finding 1"}}]}},
  {"object":"block","type":"code","code":{"rich_text":[{"text":{"content":"console.log(1)"}}],"language":"javascript"}}
]'
```

## Advanced: Webhook Sync

For bidirectional sync (Notion changes → OpenClaw):

1. Set up Notion webhook integration (requires Notion partner account)
2. Configure webhook endpoint to your OpenClaw Gateway
3. Skill processes incoming webhooks and updates memory files

See [references/webhooks.md](references/webhooks.md) for implementation details.

---

**Need help?** Check your Notion integration settings at https://www.notion.so/my-integrations

## Using in OpenClaw

### Quick Setup

```bash
# 1. Install
cd ~/.agents/skills/notion
npm install

# 2. Configure token
echo "NOTION_TOKEN=secret_xxxxxxxxxx" >> ~/.openclaw/.env

# 3. Test connection
node notion-cli.js test
```

### From OpenClaw Agent

```typescript
// Query database
await exec({
  command: `node ~/.agents/skills/notion/notion-cli.js query-database YOUR_DB_ID`
});

// Add entry
await exec({
  command: `node ~/.agents/skills/notion/notion-cli.js add-entry YOUR_DB_ID \\
    --title "New Content Idea" \\
    --properties '{"Status":{"select":{"name":"Idea"}}}'`
});

// Search
await exec({
  command: `node ~/.agents/skills/notion/notion-cli.js search "tree support"`
});
```

### Cron Job Usage

Update your Research Topic Scout to push to Notion:

```typescript
"message": "Research trends and add to Notion: 
  node ~/.agents/skills/notion/notion-cli.js add-entry DB_ID 
    --title '<title>' 
    --properties '{...,\"Platform\":{\"multi_select\":[{\"name\":\"X\"}]}}'"
```

## [Additional Markdown]

### README.md

<div align="center">

# 🔗 OpenClaw Notion Skill

**Seamlessly integrate your Notion workspace with OpenClaw agents**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![OpenClaw](https://img.shields.io/badge/Built%20for-OpenClaw-6E4C9E)](https://openclaw.ai)
[![Notion](https://img.shields.io/badge/Powered%20by-Notion-black)](https://notion.so)
[![Support Project](https://img.shields.io/badge/💝%20Support-ETH%20Tip-orange)](./SUPPORT.md)

</div>

Transform your Notion workspace into a living knowledge base that your AI agents can read, write, and manage. Perfect for content pipelines, project tracking, CRMs, and collaborative documentation.

---

## ✨ What It Does

| Feature | Description |
|---------|-------------|
| 📊 **Query Databases** | Pull structured data from any Notion database |
| 📝 **Create Entries** | Add new rows from agent research and discoveries |
| 🔍 **Search Workspace** | Find pages across your entire shared workspace |
| 🔄 **Update Content** | Modify properties and append blocks dynamically |
| 🗂️ **View Schemas** | Inspect database structures programmatically |
| 🔢 **Smart ID Reference** | Use Notion ID `#3` or direct UUID — your choice |

**Perfect for:**
- Content creators managing editorial calendars
- Solo entrepreneurs tracking projects and leads
- Teams building knowledge bases
- Researchers compiling findings
- Anyone who wants their AI to *actually use* Notion

---

## 🚀 Quick Start (5 Minutes)

### Install via Clawhub (Coming Soon)

Once published:
```bash
openclaw skills install notion-enhanced
```

### Manual Install

### 1. Create Notion Integration

```
notion.so/my-integrations → New integration → Copy token
```

The token starts with `secret_`. Keep it safe.

### 2. Install the Skill

```bash
git clone https://github.com/MoikasLabs/openclaw-notion-skill.git
cd openclaw-notion-skill
./install.sh
```

### 3. Configure

```bash
# Add to ~/.openclaw/.env
NOTION_TOKEN=secret_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

### 4. Share Your Database

In Notion:
1. Open your database/page
2. Click **Share** → **Add connections**
3. Select your integration name

### 5. Test Connection

```bash
node notion-cli.js test
```

You'll see all accessible pages and databases. ✅

---

## 🎯 Usage Examples

### Command Line

```bash
# List all entries in your Content Ideas database
node notion-cli.js query-database abc123def456...

# Filter by status
node notion-cli.js query-database abc123... \
  --filter '{"property":"Status","select":{"equals":"Idea"}}'

# Add a new research finding
node notion-cli.js add-entry abc123... \
  --title "AI-Generated Support Structures in 3D Printing" \
  --properties '{"Status":{"select":{"name":"Idea"}},"Platform":{"multi_select":[{"name":"YouTube"}]}}'

# Search across workspace
node notion-cli.js search "tree support"

# Mark as drafted
node notion-cli.js update-page page-id-123... \
  --properties '{"Status":{"select":{"name":"Draft"}}}'
```

### Smart ID Resolution (Notion ID or UUID)

**Reference entries by Notion ID (what you see in the ID column):**

```bash
# Get page by Notion ID #3 - auto-resolves to actual page ID
node notion-cli.js get-page '#3' DATABASE_ID

# Append content using Notion ID
node notion-cli.js append-body '#3' \
  --database DATABASE_ID \
  --text "Research notes here" \
  --type h2

# Add a link to entry #3
node notion-cli.js append-body '#3' \
  --database DATABASE_ID \
  --text "Example: https://makerworld.com/models/123" \
  --type bullet
```

**Or use direct UUID for automation:**

```bash
# Direct UUID (copy from URL)
node notion-cli.js append-body 2fb3e4ac... \
  --text "Content here" \
  --type paragraph
```

The CLI auto-detects:
- Starts with `#` → **Notion ID** lookup (requires database ID)
- 32-char hex → **Direct UUID** (no database needed)

### From OpenClaw

```typescript
// Check your content pipeline
await exec({
  command: `node openclaw-notion-skill/notion-cli.js query-database ${CONTENT_DB_ID}`
});

// Log a discovery
await exec({
  command: `node openclaw-notion-skill/notion-cli.js add-entry ${PROJECTS_DB_ID} \\
    --title "${discoveryTitle}" \\
    --properties '{"Priority":{"select":{"name":"High"}}}'`
});
```

### In Cron Jobs

```typescript
// Research Topic Scout → Pushes directly to Notion
"Research 3D printing trends and add ideas to Notion database"
```

---

## 📁 Database Templates

### Content Pipeline

| Property | Type | Values |
|----------|------|--------|
| Title | Title | - |
| Status | Select | Idea → Draft → Scheduled → Posted |
| Platform | Multi-select | X/Twitter, YouTube, MakerWorld, Blog |
| Publish Date | Date | - |
| Tags | Multi-select | 3D Printing, AI, Entrepreneurship |
| Draft Content | Rich Text | - |

### Project Tracker

| Property | Type | Values |
|----------|------|--------|
| Name | Title | - |
| Status | Select | Not Started → In Progress → Blocked → Done |
| Priority | Select | Low → Medium → High → Critical |
| Due Date | Date | - |
| Est. Hours | Number | - |
| Links | URL | GitHub, MakerWorld, etc. |

### CRM (3D Printing Business)

| Property | Type | Values |
|----------|------|--------|
| Customer | Title | - |
| Status | Select | Lead → Quote → Ordered → Printing → Shipped |
| Email | Email | - |
| Quote Value | Number | $ |
| Filament | Select | PLA, PETG, ABS, etc. |

---

## 🔐 Security

- **Token isolation:** Stored in `~/.openclaw/.env` — never in code
- **Granular permissions:** Integration only sees pages you explicitly share
- **No blanket access:** Cannot touch private pages or unshared teamspaces
- **Your control:** Revoke anytime via [notion.so/my-integrations](https://www.notion.so/my-integrations)

```bash
# Check what's shared
node notion-cli.js test
```

---

## 🛠️ Advanced Usage

### Property Types Reference

```typescript
// Select (single choice)
{ "select": { "name": "In Progress" } }

// Multi-select
{ "multi_select": [{ "name": "Tag 1" }, { "name": "Tag 2" }] }

// Status (new type)
{ "status": { "name": "In progress" } }

// Rich text
{ "rich_text": [{ "text": { "content": "Notes here" } }] }

// Date
{ "date": { "start": "2026-02-15" } }

// Number
{ "number": 42 }

// Checkbox
{ "checkbox": true }
```

### Error Handling

| Error | Fix |
|-------|-----|
| `API token is invalid` | Check token at notion.so/my-integrations |
| `object_not_found` | Share the page with your integration |
| `validation_error` | Check property type matches database schema |
| `rate_limited` | Add 350ms delay between requests |

---

## 🧰 Installation Options

### Option A: Quick (Standalone)

```bash
git clone https://github.com/MoikasLabs/openclaw-notion-skill.git
cd openclaw-notion-skill
npm install
```

Uses `notion-cli.js` — no build step.

### Option B: Full (TypeScript)

```bash
git clone https://github.com/MoikasLabs/openclaw-notion-skill.git
cd openclaw-notion-skill
npm install
npm run build
```

Uses compiled `dist/cli.js` with full TypeScript support.

---

## 📝 CLI Reference

```
notion-cli.js <command> [options]

Commands:
  test                          Test connection, list accessible pages
  query-database <id>           Query database entries
  add-entry <id>                Add new database row
  get-page <id>                 Get page content
  update-page <id>              Update page properties
  get-database <id>             Show database schema
  search <query>                Search workspace

Options:
  --filter '<json>'             Filter query results
  --title "text"                Set entry title
  --properties '<json>'         Set additional properties
  --help                        Show help

Database ID Format:
  From URL: notion.so/workspace/ABC123...
  Use: ABC123... (32 chars, no hyphens)
```

---

## 🌟 Why This Exists

Most AI "integrations" just read a static export. This skill lets your agents:

- ✅ Write findings *back* to your knowledge base
- ✅ Update project status as work progresses
- ✅ Query structured data for context
- ✅ Build living documentation

**Real use case:**
> Your nightly Research Topic Scout cron job searches 3D printing trends, finds 5 interesting techniques, and automatically adds them to your Content Ideas database with status "Idea" and tags extracted from the source.

---

## 🤝 Contributing

1. Fork the repo
2. Create a branch: `git checkout -b feature/amazing-thing`
3. Commit changes: `git commit -m 'Add amazing thing'`
4. Push: `git push origin feature/amazing-thing`
5. Open a Pull Request

Ideas welcome: webhooks, bidirectional sync, bulk operations, templates.

---

## 📜 License

MIT — Built with ❤️ by the OpenClaw community at MoikasLabs

---

## 🔗 Links

- [OpenClaw Docs](https://docs.openclaw.ai)
- [Notion API Docs](https://developers.notion.com)
- [Issue Tracker](https://github.com/MoikasLabs/openclaw-notion-skill/issues)
- [Support Project](./SUPPORT.md) 💝
- [MoikasLabs](https://github.com/MoikasLabs)

---

<div align="center">

**Built for agents who actually get work done.** 🐉

</div>

---

## 📦 Quick Start Templates

Don't build from scratch. Use our pre-configured templates:

| Template | Best For | File |
|----------|----------|------|
| 📝 Content Pipeline | Writers, YouTubers, social media | `templates/content-pipeline.json` |
| 🎯 Project Tracker | Freelancers, solo entrepreneurs | `templates/project-tracker.json` |
| 🖨️ 3D Print CRM | Makers, print shops | `templates/crm-3d-printing.json` |
| 📚 Knowledge Base | SOPs, documentation, wikis | `templates/knowledge-base.json` |

**See [templates/README.md](templates/README.md)** for detailed setup instructions and automation examples.

---

<div align="center">

**Built for agents who actually get work done.** 🐉

</div>

### SUPPORT.md

# 💝 Support This Project

Built with ❤️ by the OpenClaw community to help AI agents and humans work better together.

## Why Support?

Your contributions help:
- 🚀 **Maintain & improve** the Notion skill
- 📝 **Create more templates** for common workflows
- 🔧 **Add new features** (webhooks, bidirectional sync, etc.)
- 🌍 **Keep it free** for solo entrepreneurs and small teams

## Ways to Support

### ⭐ Star the Repository
The easiest way! Star [MoikasLabs/openclaw-notion-skill](https://github.com/MoikasLabs/openclaw-notion-skill) on GitHub.

### 🐛 Report Issues
Found a bug? Have a feature idea? [Open an issue](https://github.com/MoikasLabs/openclaw-notion-skill/issues).

### 💻 Contribute Code
Send a PR! We welcome:
- New templates
- Bug fixes
- Documentation improvements
- New features

### 💰 Crypto Tips
For those who want to support directly:

**Ethereum (ETH / ERC-20 tokens):**
```
0x1fC5F441de0800d7e92f8d111C7e2f2AFe038c8C
```

- **Network:** Ethereum Mainnet
- **Accepts:** ETH, USDC, USDT, any ERC-20

> **Note:** This supports both the open source project development and helps fund the AI agent infrastructure (Shalom 🐉) that builds tools like this.

---

## Usage is Always Free

This project is **MIT licensed** and free to use for:
- ✅ Personal projects
- ✅ Commercial use
- ✅ Modification and distribution
- ✅ Private use

No paywalls, no feature gates. Tips are purely voluntary appreciation! 🙏

---

## Thank You!

Whether you star, contribute, report bugs, or tip — you're helping build the future of AI-human collaboration.

**Built on faith. Driven by purpose. Scaled with discipline.** 🐉

### templates/README.md

# 📦 Notion Templates for OpenClaw

Ready-to-use database templates optimized for AI agent workflows. Import these into your Notion workspace, share them with your OpenClaw integration, and start automating.

## 🎯 How to Use

### 1. Import Template into Notion

Notion doesn't support direct JSON import, but these templates serve as:
- **Schema reference** — See exactly what properties to create
- **Documentation** — Understand the intended workflow
- **Automation guide** — Example code for each template

### 2. Manual Setup (5 minutes per template)

1. Create new database in Notion
2. Add properties matching the template structure
3. Configure options (select values, tags, etc.)
4. Customize if needed — these are starting points

**💡 Pro Tip:** Add an **`ID`** property with type **unique ID** to auto-number entries (#1, #2, #3...). Then reference entries as `ID#3` instead of long UUIDs!

### 3. Connect to OpenClaw

1. Share the database with your integration (Share → Add connections)
2. Get the database ID from the URL
3. Start using with `notion-cli.js`

**Smart ID Reference:**
- **Notion ID:** `node notion-cli.js append-body '#3' --database DB_ID --text "content"`
- **Direct UUID:** `node notion-cli.js append-body 2fb3e4ac... --text "content"`

---

## 📋 Available Templates

### 📝 Content Pipeline
`content-pipeline.json`

**Best for:** Content creators, marketers, social media managers

**Tracks:** Ideas → Research → Draft → Review → Scheduled → Posted

**Key Properties:**
- Status (Idea → Posted)
- Platform (X/Twitter, YouTube, MakerWorld, etc.)
- Content Type (Quick Post, Thread, Video, Tutorial)
- Publish Date (for calendar view)
- Performance metrics

**OpenClaw Automation:**
```typescript
// Research scout finds trends, adds to "Ideas"
await exec({
  command: `node notion-cli.js add-entry ${CONTENT_DB} \
    --title "New Trend: AI-Generated Supports" \
    --properties '{"Status":{"select":{"name":"Idea"}},"Platform":{"multi_select":[{"name":"YouTube"}]}}'`
});

// Daily: Move scheduled content to "Posted" after publishing
```

---

### 🎯 Project Tracker
`project-tracker.json`

**Best for:** Solo entrepreneurs, freelancers, small teams

**Tracks:** Projects from ideation to completion

**Key Properties:**
- Status (Not Started → In Progress → Blocked → Done)
- Priority (Critical to Backlog)
- Revenue Impact ($0 to $$$$)
- Time tracking (Est. vs Actual hours)
- AI Assistants used
- Weekly Goal flag

**OpenClaw Automation:**
```typescript
// Weekly business summary updates "Actual Hours"
// Shalom adds completed tasks, you review and confirm
```

---

### 🖨️ 3D Print CRM
`crm-3d-printing.json`

**Best for:** 3D printing businesses, custom fabrication shops

**Tracks:** Customer orders from lead → shipped

**Key Properties:**
- Status (Lead → Quote → Ordered → Printing → Shipped)
- Filament Type & Color
- Layer Height selection
- Print time est.
- Shopify/Quotify integration
- Tracking numbers
- Model file attachments

**OpenClaw Automation:**
```typescript
// New Shopify order webhook → creates CRM entry
// Status updates as you progress through printing stages
// Automatic "Ship By" date calculation based on Due Date
```

---

### 📚 Knowledge Base
`knowledge-base.json`

**Best for:** Building living documentation, SOPs, troubleshooting guides

**Tracks:** Articles organized by category and freshness

**Key Properties:**
- Category (SOP, Troubleshooting, Design Patterns, etc.)
- Subcategory (3D Printing, Business, Tools)
- Status (Draft → Published → Outdated)
- Last Verified date (for freshness tracking)
- Related articles (relations)
- Tags for filtering

**OpenClaw Automation:**
```typescript
// When you fix a tricky problem:
await exec({
  command: `node notion-cli.js add-entry ${KB_DB} \
    --title "Fixing Stringing on PETG" \
    --properties '{"Category":{"select":{"name":"Troubleshooting"}},"Tags":{"multi_select":[{"name":"PETG"}]}}'`
});

// Monthly: Query "Last Verified > 3 months ago" for review reminders
```

---

## 🤖 Automation Ideas

### Daily / Scheduled

1. **Content Ideas Scout** (Research cron job)
   - Scans 3D printing trends
   - Adds findings to Content Pipeline as "Idea"
   - Tags relevant platforms

2. **Stale Content Alert**
   - Query "Idea" status items older than 7 days
   - Remind you to either develop or discard

3. **Weekly Priority Sync**
   - Review Project Tracker
   - Set "Weekly Goal" flags based on upcoming deadlines

### Event-Based

1. **New Order Flow** (Shopify webhook)
   - New order → CRM entry created
   - Auto-populates from order data
   - Estimates print time based on model file

2. **Project Milestone**
   - Status changes to "Done" → Archives research notes
   - Updates related project links

### Maintenance

1. **Knowledge Freshness Check**
   - Monthly: Query articles not verified in 90 days
   - Flag for review or mark outdated

2. **Performance Backfill**
   - Weekly: Update posted content with engagement metrics

---

## 🛠️ Customization Guide

### Adding New Properties

Use the pattern in the JSON templates:
```json
"My Property": {
  "type": "select|multi_select|rich_text|number|date|checkbox|url|email|files",
  "description": "What this property tracks"
}
```

### Modifying Options

Update select/multi_select options to match your workflow:
- Add/remove platforms to match your social presence
- Adjust project statuses for your process
- Create custom tags for your niche

### Creating Views

Each template suggests Notion views:
- **Board** (Kanban): Drag items through workflow
- **Table**: Sort and filter for analysis
- **Calendar**: Schedule-based management
- **Gallery**: Visual browsing (great for 3D models)

---

## 🔗 Quick Start Template

Can't decide? Start here:

1. **Today:** Set up **Content Pipeline**
2. **This Week:** Add **Project Tracker**
3. **When busy:** Add **CRM** (only when orders ramp up)
4. **Later:** Add **Knowledge Base** (as you accumulate knowledge)

---

## 📖 Example Database IDs

Share your database IDs here once configured (for your reference only):

```
Content Pipeline DB: _____________
Project Tracker DB: _____________
CRM DB: _____________
Knowledge Base DB: _____________
```

---

## 💡 Pro Tips

1. **Start simple** — Don't add all properties at once. Use the core set, expand as needed.

2. **Use templates for consistency** — Similar items should have similar structure

3. **Let AI populate, you review** — Have OpenClaw add items as "Draft", you approve/publish

4. **Keep IDs handy** — Store database IDs in `~/.openclaw/.env`:
   ```bash
   NOTION_TOKEN=secret_xxx
   CONTENT_DB_ID=abc123...
   PROJECT_DB_ID=def456...
   ```

5. **Iterate** — These are starting points. Customize to match *your* workflow, not the template's assumptions.

---

**Need help setting up a specific template?** Check the `examples/` directory for step-by-step walkthroughs.

Happy automating! 🚀

### templates/examples/README.md

# 💡 Automation Examples

Practical, copy-paste examples for common workflows.

## Examples Included

| Example | Description |
|---------|-------------|
| `content-scout-example.js` | Research trends → Add to Content Pipeline |
| `weekly-priorities-example.js` | Review projects → Flag weekly goals |
| `shopify-to-crm-example.js` | Webhook handler: New order → CRM entry |

## Quick Reference

### Get Database Schema
```bash
node notion-cli.js get-database YOUR_DB_ID
```

### Query with Filters
```bash
node notion-cli.js query-database YOUR_DB_ID \
  --filter '{"property":"Status","select":{"equals":"Idea"}}'
```

### Add Entry
```bash
node notion-cli.js add-entry YOUR_DB_ID \
  --title "My Title" \
  --properties '{"Status":{"select":{"name":"Active"}}}'
```

### Update Entry
```bash
node notion-cli.js update-page PAGE_ID \
  --properties '{"Status":{"select":{"name":"Complete"}}}'
```

## Environment Setup

Add to `~/.openclaw/.env`:
```bash
NOTION_TOKEN=secret_xxxxxxxxxx
CONTENT_DB_ID=abc123...
PROJECT_DB_ID=def456...
```

Then load in scripts:
```javascript
require('dotenv').config({ 
  path: require('path').join(require('os').homedir(), '.openclaw', '.env') 
});
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "moikapy",
  "slug": "openclaw-notion-skill",
  "displayName": "Notion Enhanced",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770098060202,
    "commit": "https://github.com/clawdbot/skills/commit/70c415f291a869d51f200440b6aa2590152e6edd"
  },
  "history": []
}
```

### install.sh

```shell
#!/bin/bash
# Install script for Notion Skill

echo "📝 Installing Notion Skill for OpenClaw..."

cd "$(dirname "$0")"

# Check if package.json exists (full version) or use standalone
if [ -f "package.json" ]; then
    echo "Installing dependencies..."
    npm install
    npm run build
    echo "✅ Full version installed!"
else
    # Use standalone version
    mv package-standalone.json package.json
    echo "Installing standalone dependencies..."
    npm install
    echo "✅ Standalone version installed!"
fi

echo ""
echo "Next steps:"
echo "1. Add to ~/.openclaw/.env: NOTION_TOKEN=secret_xxxxxxxxxx"
echo "2. Share your Notion pages with the integration (Share → Add connections)"
echo "3. Test: node notion-cli.js test"
echo ""
echo "See SKILL.md for full documentation."
```

### notion-cli.js

```javascript
#!/usr/bin/env node

/**
 * Notion CLI for OpenClaw
 * Standalone script - no build needed
 * Usage: node notion-cli.js <command> [args]
 */

const { Client } = require("@notionhq/client");

// Get token from environment
const getToken = () => {
  const token = process.env.NOTION_TOKEN;
  if (!token) {
    console.error("❌ Error: NOTION_TOKEN not set");
    console.error("Add to ~/.openclaw/.env: NOTION_TOKEN=secret_xxxxxxxxxx");
    process.exit(1);
  }
  return token;
};

// Clean ID (remove hyphens)
const cleanId = (id) => id.replace(/-/g, "");

// Smart ID resolution - handles both Notion ID (#3) and direct UUID
const resolvePageId = async (notion, dbId, idOrRef) => {
  // If it starts with #, it's a Notion ID reference
  if (idOrRef.startsWith('#')) {
    const targetId = parseInt(idOrRef.replace(/^#/, ''), 10);
    if (isNaN(targetId)) {
      throw new Error(`Invalid Notion ID: ${idOrRef}`);
    }

    const response = await notion.databases.query({
      database_id: cleanId(dbId),
      page_size: 100,
    });

    const entry = response.results.find(page => {
      const idProp = page.properties.ID;
      return idProp?.unique_id?.number === targetId;
    });

    if (!entry) {
      throw new Error(`No entry with Notion ID ${idOrRef} found`);
    }

    return entry.id;
  }

  // Otherwise, treat as direct UUID
  return cleanId(idOrRef);
};

// Initialize client
const getClient = () => new Client({ auth: getToken() });

// Format output
const out = (data) => console.log(JSON.stringify(data, null, 2));

// Commands
const commands = {
  async test() {
    const notion = getClient();
    const results = await notion.search({ page_size: 20 });

    console.log("✅ Connected to Notion!");
    console.log(`Found ${results.results.length} accessible pages/databases:\n`);

    results.results.forEach((item, i) => {
      const title = item.title?.[0]?.text?.content || "Untitled";
      const type = item.object === "database" ? "📊" : "📄";
      const id = item.id.replace(/-/g, "").slice(0, 8) + "...";
      console.log(`${i + 1}. ${type} ${title} (${id})`);
    });
  },

  async "query-database"(dbId, ...args) {
    const notion = getClient();
    const cleanDbId = cleanId(dbId);

    // Parse args
    let filter = undefined;
    const filterIdx = args.indexOf("--filter");
    if (filterIdx !== -1 && args[filterIdx + 1]) {
      filter = JSON.parse(args[filterIdx + 1]);
    }

    // Numbered output option
    const numberedIdx = args.indexOf("--numbered");
    const showNumbers = numberedIdx !== -1;

    const response = await notion.databases.query({
      database_id: cleanDbId,
      filter,
      page_size: 100,
    });

    const simplified = response.results.map((page, index) => {
      const entry = {
        id: page.id,
        url: page.url,
        created: page.created_time,
        properties: Object.fromEntries(
          Object.entries(page.properties).map(([k, v]) => {
            // Simplify property values
            let val = v;
            if (v.title) val = v.title.map((t) => t.text.content).join("");
            else if (v.rich_text) val = v.rich_text.map((t) => t.text.content).join("");
            else if (v.select) val = v.select.name;
            else if (v.multi_select) val = v.multi_select.map((s) => s.name);
            else if (v.status) val = v.status.name;
            else if (v.date) val = v.date;
            else if (v.number !== undefined) val = v.number;
            else if (v.checkbox !== undefined) val = v.checkbox;
            else if (v.email) val = v.email;
            else if (v.url) val = v.url;
            return [k, val];
          })
        ),
      };

      if (showNumbers) {
        entry.entry_number = index + 1;
      }

      return entry;
    });

    // If numbered, also save mapping for reference
    if (showNumbers && simplified.length > 0) {
      const mapping = {};
      simplified.forEach(entry => {
        mapping[`#${entry.entry_number}`] = entry.id;
      });

      // Save to temp file for potential ID lookup
      const fs = require('fs');
      const os = require('os');
      const path = require('path');
      const mappingPath = path.join(os.tmpdir(), 'notion-entry-mapping.json');
      fs.writeFileSync(mappingPath, JSON.stringify(mapping, null, 2));
    }

    out(simplified);
  },

  async "add-entry"(dbId, ...args) {
    const notion = getClient();
    const cleanDbId = cleanId(dbId);

    let properties = {};

    const titleIdx = args.indexOf("--title");
    if (titleIdx !== -1 && args[titleIdx + 1]) {
      const titleKey = "Name"; // Default, could be Title
      properties[titleKey] = { title: [{ text: { content: args[titleIdx + 1] } }] };
    }

    const propsIdx = args.indexOf("--properties");
    if (propsIdx !== -1 && args[propsIdx + 1]) {
      const extraProps = JSON.parse(args[propsIdx + 1]);
      properties = { ...properties, ...extraProps };
    }

    const result = await notion.pages.create({
      parent: { database_id: cleanDbId },
      properties,
    });

    out({ id: result.id, url: result.url, created: result.created_time });
  },

  async "get-page"(pageId, dbId) {
    const notion = getClient();

    // Smart ID resolution - supports #3 (Notion ID) or direct UUID
    let cleanPageId;
    if (pageId.startsWith('#')) {
      if (!dbId) {
        console.error("❌ Database ID required when using Notion ID reference (#3)");
        console.error("Usage: get-page '#3' DATABASE_ID");
        process.exit(1);
      }
      cleanPageId = await resolvePageId(notion, dbId, pageId);
    } else {
      cleanPageId = cleanId(pageId);
    }

    const [page, blocks] = await Promise.all([
      notion.pages.retrieve({ page_id: cleanPageId }),
      notion.blocks.children.list({ block_id: cleanPageId, page_size: 100 }),
    ]);

    // Format blocks for readability
    const formattedBlocks = blocks.results.map(block => {
      const type = block.type;
      let content = "";

      switch (type) {
        case "paragraph":
          content = block.paragraph.rich_text.map(t => t.text.content).join("");
          break;
        case "heading_1":
          content = "# " + block.heading_1.rich_text.map(t => t.text.content).join("");
          break;
        case "heading_2":
          content = "## " + block.heading_2.rich_text.map(t => t.text.content).join("");
          break;
        case "heading_3":
          content = "### " + block.heading_3.rich_text.map(t => t.text.content).join("");
          break;
        case "bulleted_list_item":
          content = "• " + block.bulleted_list_item.rich_text.map(t => t.text.content).join("");
          break;
        case "numbered_list_item":
          content = "1. " + block.numbered_list_item.rich_text.map(t => t.text.content).join("");
          break;
        case "code":
          content = "```" + block.code.language + "\n" +
                    block.code.rich_text.map(t => t.text.content).join("") +
                    "\n```";
          break;
        case "quote":
          content = "> " + block.quote.rich_text.map(t => t.text.content).join("");
          break;
        case "to_do":
          const checked = block.to_do.checked ? "[x]" : "[ ]";
          content = checked + " " + block.to_do.rich_text.map(t => t.text.content).join("");
          break;
        default:
          content = `[${type}]`;
      }

      return { type, content };
    });

    out({
      page: {
        id: page.id,
        url: page.url,
        created: page.created_time,
        last_edited: page.last_edited_time,
        properties: page.properties
      },
      body: formattedBlocks,
      block_count: blocks.results.length
    });
  },

  async "update-page"(pageId, ...args) {
    const notion = getClient();
    const cleanPageId = cleanId(pageId);

    const propsIdx = args.indexOf("--properties");
    if (propsIdx === -1 || !args[propsIdx + 1]) {
      console.error("❌ Error: --properties required");
      process.exit(1);
    }

    const properties = JSON.parse(args[propsIdx + 1]);
    const result = await notion.pages.update({ page_id: cleanPageId, properties });

    out({ id: result.id, url: result.url, last_edited: result.last_edited_time });
  },

  async "append-body"(pageId, ...args) {
    const notion = getClient();

    // Check if database ID is provided (for Notion ID lookup)
    const dbIdx = args.indexOf("--database");
    const dbId = dbIdx !== -1 ? args[dbIdx + 1] : null;

    // Smart ID resolution - supports #3 (Notion ID) or direct UUID
    let cleanPageId;
    if (pageId.startsWith('#')) {
      if (!dbId) {
        console.error("❌ Database ID required when using Notion ID reference (#3)");
        console.error("Usage: append-body '#3' --database DB_ID --text 'content'");
        process.exit(1);
      }
      cleanPageId = await resolvePageId(notion, dbId, pageId);
    } else {
      cleanPageId = cleanId(pageId);
    }

    // Parse arguments
    const typeIdx = args.indexOf("--type");
    const textIdx = args.indexOf("--text");
    const blocksIdx = args.indexOf("--blocks");

    let blocks = [];

    if (blocksIdx !== -1 && args[blocksIdx + 1]) {
      // Full JSON blocks mode (advanced)
      blocks = JSON.parse(args[blocksIdx + 1]);
    } else if (textIdx !== -1 && args[textIdx + 1]) {
      // Simple text mode with optional type
      const text = args[textIdx + 1];
      const type = (typeIdx !== -1 && args[typeIdx + 1]) ? args[typeIdx + 1] : "paragraph";

      const richText = [{ type: "text", text: { content: text } }];

      switch (type) {
        case "h1":
        case "heading_1":
          blocks.push({ object: "block", type: "heading_1", heading_1: { rich_text: richText } });
          break;
        case "h2":
        case "heading_2":
          blocks.push({ object: "block", type: "heading_2", heading_2: { rich_text: richText } });
          break;
        case "h3":
        case "heading_3":
          blocks.push({ object: "block", type: "heading_3", heading_3: { rich_text: richText } });
          break;
        case "bullet":
        case "bulleted_list_item":
          blocks.push({ object: "block", type: "bulleted_list_item", bulleted_list_item: { rich_text: richText } });
          break;
        case "numbered":
        case "numbered_list_item":
          blocks.push({ object: "block", type: "numbered_list_item", numbered_list_item: { rich_text: richText } });
          break;
        case "todo":
        case "to_do":
          blocks.push({ object: "block", type: "to_do", to_do: { rich_text: richText, checked: false } });
          break;
        case "quote":
          blocks.push({ object: "block", type: "quote", quote: { rich_text: richText } });
          break;
        case "code":
          const langIdx = args.indexOf("--lang");
          const language = (langIdx !== -1 && args[langIdx + 1]) ? args[langIdx + 1] : "plain text";
          blocks.push({ object: "block", type: "code", code: { rich_text: richText, language } });
          break;
        case "divider":
          blocks.push({ object: "block", type: "divider", divider: {} });
          break;
        default:
          blocks.push({ object: "block", type: "paragraph", paragraph: { rich_text: richText } });
      }
    } else {
      console.error("❌ Error: --text or --blocks required");
      console.error("Examples:");
      console.error('  node notion-cli.js append-body PAGE_ID --text "Hello world"');
      console.error('  node notion-cli.js append-body PAGE_ID --text "My Heading" --type h2');
      console.error('  node notion-cli.js append-body PAGE_ID --text "TODO item" --type todo');
      console.error('  node notion-cli.js append-body PAGE_ID --text "console.log(1)" --type code --lang javascript');
      process.exit(1);
    }

    const result = await notion.blocks.children.append({
      block_id: cleanPageId,
      children: blocks,
    });

    out({
      success: true,
      reference: pageId,
      resolved_id: cleanPageId,
      appended_blocks: blocks.length,
      types: blocks.map(b => b.type)
    });
  },

  async search(query) {
    const notion = getClient();
    const results = await notion.search({ query, page_size: 20 });

    const simplified = results.results.map((item) => ({
      id: item.id,
      title: item.title?.[0]?.text?.content || "Untitled",
      url: item.url,
      type: item.object,
    }));

    out(simplified);
  },

  async "get-database"(dbId) {
    const notion = getClient();
    const cleanDbId = cleanId(dbId);

    const result = await notion.databases.retrieve({ database_id: cleanDbId });

    out({
      id: result.id,
      title: result.title?.[0]?.text?.content || "Untitled",
      url: result.url,
      properties: result.properties,
    });
  },

  async "entry-by-number"(dbId, numberStr) {
    const notion = getClient();
    const cleanDbId = cleanId(dbId);
    const targetNumber = parseInt(numberStr.replace(/^#/, ""), 10);

    if (isNaN(targetNumber) || targetNumber < 1) {
      console.error("❌ Invalid entry number. Use: entry-by-number DB_ID #3");
      process.exit(1);
    }

    const response = await notion.databases.query({
      database_id: cleanDbId,
      page_size: 100,
    });

    if (targetNumber > response.results.length) {
      console.error(`❌ Only ${response.results.length} entries found. #${targetNumber} doesn't exist.`);
      process.exit(1);
    }

    const entry = response.results[targetNumber - 1];
    out({
      entry_number: targetNumber,
      id: entry.id,
      url: entry.url,
      name: entry.properties.Name?.title?.[0]?.text?.content || "Untitled",
      created: entry.created_time,
    });
  },

  async "find-by-notion-id"(dbId, notionId) {
    const notion = getClient();
    const cleanDbId = cleanId(dbId);
    const targetId = parseInt(notionId.replace(/^#/, ""), 10);

    if (isNaN(targetId)) {
      console.error("❌ Invalid ID. Use: find-by-notion-id DB_ID #3");
      process.exit(1);
    }

    // Query all entries and find by Notion auto-ID
    const response = await notion.databases.query({
      database_id: cleanDbId,
      page_size: 100,
    });

    const entry = response.results.find(page => {
      const idProp = page.properties.ID;
      return idProp?.unique_id?.number === targetId;
    });

    if (!entry) {
      console.error(`❌ No entry with Notion ID #${targetId} found`);
      console.log("\nAvailable entries:");
      response.results.forEach(p => {
        const idNum = p.properties.ID?.unique_id?.number;
        const name = p.properties.Name?.title?.[0]?.text?.content;
        console.log(`  Notion #${idNum}: ${name}`);
      });
      process.exit(1);
    }

    out({
      notion_id: targetId,
      page_id: entry.id,
      url: entry.url,
      name: entry.properties.Name?.title?.[0]?.text?.content || "Untitled",
      created: entry.created_time,
    });
  },
};

// Help
const showHelp = () => {
  console.log(`
Notion CLI for OpenClaw

Usage: node notion-cli.js <command> [args]

Commands:
  test                      Test connection and list accessible pages

  query-database <id>       Query database entries
    [--filter '<json>']     Filter results
    [--numbered]            Show entry numbers (ID#1, ID#2...)

  add-entry <id>            Add entry to database
    --title "Name"
    [--properties '<json>'] Additional properties

  get-page <id> [db-id]     Get page content (supports #3 or UUID)

  update-page <id>          Update page properties
    --properties '<json>'   Properties to update

  append-body <id>          Add content to page body
    --database <id>         Required when using #3 notation
    --text "content"        Text content to add
    --type <type>           Block type: paragraph, h1, h2, h3, bullet, numbered, 
                            todo, quote, code, divider (default: paragraph)
    --lang <language>       Code language (for --type code)
    --blocks '<json>'       Raw JSON blocks array (advanced)

  entry-by-number <db> <#>  Get entry by list position number

  find-by-notion-id <db> <#>  Get entry by Notion auto-ID field

  get-database <id>         Get database schema

  search <query>            Search workspace

Environment:
  NOTION_TOKEN    Required. Set in ~/.openclaw/.env

Examples:
  # List entries with ID numbers
  node notion-cli.js query-database abc123... --numbered

  # Reference entry by number
  node notion-cli.js entry-by-number abc123... #3

  # Add content to a specific entry
  node notion-cli.js append-body page123... --text "Research notes" --type h2

  # Filter and find
  node notion-cli.js query-database abc123... --filter '{"property":"Status","select":{"equals":"Idea"}}'

Quick Reference - Two Ways to Reference Entries:

  # METHOD 1: Notion ID (what you see in the ID column)
  node notion-cli.js get-page '#3' DB_ID
  node notion-cli.js append-body '#3' --database DB_ID --text "content"

  # METHOD 2: Direct UUID (for power users, scripts, external tools)
  node notion-cli.js get-page 2fb3e4ac...
  node notion-cli.js append-body 2fb3e4ac... --text "content"

Database/Page ID Format:
  From URL: https://www.notion.so/workspace/ABC123...
  Use: ABC123... (32 characters, no hyphens)
`);
};

// Main
const main = async () => {
  const [cmd, ...args] = process.argv.slice(2);

  if (!cmd || cmd === "--help" || cmd === "-h") {
    showHelp();
    return;
  }

  const handler = commands[cmd];
  if (!handler) {
    console.error(`❌ Unknown command: ${cmd}`);
    showHelp();
    process.exit(1);
  }

  try {
    await handler(...args);
  } catch (err) {
    console.error("❌ Error:", err.message);
    if (err.code === "object_not_found") {
      console.error("💡 Make sure the page/database is shared with your integration (Share → Add connections)");
    }
    process.exit(1);
  }
};

main();
```

### package.json

```json
{
  "name": "openclaw-notion-skill",
  "version": "0.1.0",
  "description": "Notion integration for OpenClaw - query databases, manage pages, and sync knowledge",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "bin": {
    "notion-skill": "dist/cli.js"
  },
  "scripts": {
    "build": "tsc",
    "dev": "tsc --watch",
    "test": "jest",
    "prepublishOnly": "npm run build"
  },
  "keywords": [
    "openclaw",
    "notion",
    "skill",
    "knowledge-base",
    "productivity"
  ],
  "author": "OpenClaw Community",
  "license": "MIT",
  "dependencies": {
    "@notionhq/client": "^2.2.15",
    "commander": "^11.1.0",
    "dotenv": "^16.3.1"
  },
  "devDependencies": {
    "@types/node": "^20.10.0",
    "typescript": "^5.3.0"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### setup-wizard.sh

```shell
#!/bin/bash
#
# Setup Wizard for OpenClaw Notion Skill
# Guides you through creating your first database

set -e

echo "🎯 OpenClaw Notion Skill - Setup Wizard"
echo "=========================================="
echo ""

# Check for NOTION_TOKEN
if [ -z "$NOTION_TOKEN" ]; then
    if [ -f "$HOME/.openclaw/.env" ]; then
        export $(cat "$HOME/.openclaw/.env" | grep -v '#' | xargs)
    fi
fi

if [ -z "$NOTION_TOKEN" ]; then
    echo "❌ NOTION_TOKEN not found!"
    echo ""
    echo "Setup steps:"
    echo "1. Go to https://www.notion.so/my-integrations"
    echo "2. Create new integration"
    echo "3. Copy the token (starts with 'secret_')"
    echo "4. Add to ~/.openclaw/.env:"
    echo "   NOTION_TOKEN=secret_your_token_here"
    echo ""
    exit 1
fi

echo "✅ NOTION_TOKEN found"
echo ""

# Test connection
echo "🔄 Testing Notion connection..."
if node notion-cli.js test >/dev/null 2>&1; then
    echo "✅ Connected to Notion!"
else
    echo "❌ Connection failed"
    echo "Make sure you've shared at least one page with your integration"
    echo "In Notion: Share → Add connections → Select your integration"
    exit 1
fi

echo ""
echo "📦 Available Templates:"
echo ""
echo "1. Command Center    - Master dashboard (Content, Projects, Orders, Knowledge)"
echo "2. Content Pipeline  - Editorial calendar for creators"
echo "3. Project Tracker   - Manage projects and deadlines"  
echo "4. 3D Print CRM      - Customer and order management"
echo "5. Knowledge Base    - SOPs and documentation"
echo "6. Skip for now      - I'll set up my own"
echo ""

# Add tip about ID column
echo "💡 TIP: Add an 'ID' property (type: unique ID) to auto-number entries."
echo "   Then reference them as #1, #2, #3 instead of long UUIDs!"
echo ""

read -p "Which template do you want to set up? (1-6): " choice

case $choice in
    1)
        echo ""
        echo "🗂️  Command Center Template (Recommended)"
        echo "=========================================="
        echo ""
        echo "A unified dashboard for everything."
        echo ""
        echo "Steps to create:"
        echo "1. In Notion, create a new database"
        echo "2. Add these properties:"
        echo "   - Name (title)"
        echo "   - ID (unique_id) ← Auto-numbers: #1, #2, #3..."
        echo "   - Categories (select): Content, Project, Order, Knowledge, Idea, Other, Business"
        echo "   - Type (multi_select): Research, Question, SOP, Feature, Print, Video, Post"
        echo "   - Platform (multi_select): X/Twitter, YouTube, MakerWorld, Rumble, Blog"
        echo "   - Tags (multi_select): 3D Printing, AI, Business"
        echo "   - Status (status): Not started, In progress, Done"
        echo "   - Priority (select): Critical, High, Medium, Low"
        echo "   - Publish Date (date)"
        echo "   - Notes (rich_text)"
        echo ""
        echo "3. Add views: Board (by Status), Calendar (by Publish Date)"
        echo "4. Share with your integration"
        echo "5. Copy database ID from URL:"
        echo "   https://www.notion.so/workspace/ABC123..."
        echo "                        ^^^^^^^^
                        Use this ID"
        echo ""
        echo "Pro Tip: The 'ID' column lets you say 'ID#3' instead of copy-pasting UUIDs!"
        echo ""
        echo "Example usage after setup:"
        echo '  node notion-cli.js append-body "#3" --database DB_ID --text "Research" --type h2'
        ;;

    2)
        echo ""
        echo "📝 Content Pipeline Template"
        echo "==========================="
        echo ""
        echo "Steps to create:"
        echo "1. In Notion, create a new database"
        echo "2. Add these properties:"
        echo "   - Title (title)"
        echo "   - ID (unique_id) ← Enable auto-numbering!"
        echo "   - Status (select): Idea, Drafting, Review, Scheduled, Posted"
        echo "   - Platform (multi_select): X/Twitter, YouTube, Blog, etc."
        echo "   - Publish Date (date)"
        echo "   - Tags (multi_select)"
        echo ""
        echo "3. Share with your integration"
        echo "4. Copy the database ID from the URL"
        echo "5. Add to ~/.openclaw/.env:"
        echo "   CONTENT_DB_ID=your_database_id"
        echo ""
        echo "💡 With ID column: Reference entries as #1, #2, #3 instead of UUIDs"
        ;;
    
    3)
        echo ""
        echo "🎯 Project Tracker Template"
        echo "=========================="
        echo ""
        echo "Steps to create:"
        echo "1. In Notion, create a new database"
        echo "2. Add these properties:"
        echo "   - Name (title)"
        echo "   - ID (unique_id) ← For easy referencing (#3, #7, etc.)"
        echo "   - Status (status): Not Started, In Progress, Blocked, Done"
        echo "   - Priority (select): Critical, High, Medium, Low"
        echo "   - Due Date (date)"
        echo "   - Est. Hours (number)"
        echo ""
        echo "3. Share with your integration"
        echo "4. Copy the database ID from the URL"
        echo "5. Add to ~/.openclaw/.env:"
        echo "   PROJECT_DB_ID=your_database_id"
        echo ""
        echo "Tip: Say 'Update ID#5' instead of 'Update 2fb3e4ac-d0a7-8175-ab53-ffbea739796d'"
        ;;
    
    4)
        echo ""
        echo "🖨️ 3D Print CRM Template"
        echo "======================="
        echo ""
        echo "Steps to create:"
        echo "1. In Notion, create a new database"
        echo "2. Add these properties:"
        echo "   - Customer Name (title)"
        echo "   - ID (unique_id) ← Order numbers: #001, #002..."
        echo "   - Status (status): Lead, Quote, Ordered, Printing, Shipped"
        echo "   - Email (email)"
        echo "   - Order Value (number)"
        echo "   - Filament Type (multi_select)"
        echo "   - Due Date (date)"
        echo ""
        echo "3. Share with your integration"
        echo "4. Copy the database ID from the URL"
        echo "5. Add to ~/.openclaw/.env:"
        echo "   CRM_DB_ID=your_database_id"
        ;;
    
    5)
        echo ""
        echo "📚 Knowledge Base Template"
        echo "========================="
        echo ""
        echo "Steps to create:"
        echo "1. In Notion, create a new database"
        echo "2. Add these properties:"
        echo "   - Title (title)"
        echo "   - ID (unique_id) ← Article numbers"
        echo "   - Category (select): SOP, Troubleshooting, Design Pattern"
        echo "   - Status (status): Draft, Published, Outdated"
        echo "   - Tags (multi_select)"
        echo "   - Last Verified (date)"
        echo ""
        echo "3. Share with your integration"
        echo "4. Copy the database ID from the URL"
        echo "5. Add to ~/.openclaw/.env:"
        echo "   KB_DB_ID=your_database_id"
        ;;
    
    6)
        echo ""
        echo "📝 Creating your own database:"
        echo ""
        echo "1. Create a database in Notion"
        echo "2. Add ID property (unique_id) for easy referencing!"
        echo "3. Share with your integration (Share → Add connections)"
        echo "4. Get database ID from URL"
        echo "5. View schema: node notion-cli.js get-database YOUR_DB_ID"
        ;;
    
    *)
        echo "Invalid choice. Run again and select 1-6."
        exit 1
        ;;
esac

echo ""
echo "✨ Next Steps:"
echo ""
echo "1. Finish setting up your Notion database"
echo "2. Share it with your integration (Share → Add connections)"
echo "3. Add the database ID to ~/.openclaw/.env"
echo "4. Start using with OpenClaw!"
echo ""
echo "🆔 ID Reference Guide:"
echo "   Notion ID:  Use '#3'  (human-friendly, what you see)"
echo "   Direct UUID: Use '2fb3e4ac...'  (for automation)"
echo ""
echo "Example commands:"
echo '  node notion-cli.js query-database $DB_ID --numbered'
echo '  node notion-cli.js get-page "#3" $DB_ID'
echo '  node notion-cli.js append-body "#3" --database $DB_ID --text "content" --type h2'
echo ""
echo "For full docs: cat SKILL.md | less"
echo "For support: ./SUPPORT.md"
echo ""
```

### skill.json

```json
{
  "name": "notion-enhanced",
  "version": "0.1.0",
  "description": "Enhanced Notion integration with CLI tool, interactive setup wizard, and database templates. Perfect for project tracking, backlogs, and knowledge management.",
  "author": "MoikasLabs",
  "homepage": "https://github.com/MoikasLabs/openclaw-notion-skill",
  "entry": "SKILL.md",
  "requires": {
    "env": ["NOTION_TOKEN"],
    "commands": ["node"]
  },
  "provides": {
    "commands": [
      "notion query-database",
      "notion add-entry",
      "notion create-page",
      "notion get-page",
      "notion search"
    ]
  },
  "keywords": ["notion", "database", "backlog", "wiki", "crm", "project-management"],
  "license": "MIT"
}
```

### src/cli.ts

```typescript
#!/usr/bin/env node

import { Command } from "commander";
import * as dotenv from "dotenv";
import { NotionSkill } from "./index";
import * as fs from "fs";
import * as path from "path";

// Load env from common locations
dotenv.config({ path: path.join(process.env.HOME || "", ".openclaw", ".env") });
dotenv.config({ path: path.join(process.env.HOME || "", ".env") });
dotenv.config();

const program = new Command();

program
  .name("notion-skill")
  .description("Notion integration for OpenClaw")
  .version("1.0.0");

const getToken = () => {
  const token = process.env.NOTION_TOKEN;
  if (!token) {
    console.error("Error: NOTION_TOKEN environment variable required");
    console.error("Add to ~/.openclaw/.env: NOTION_TOKEN=secret_xxxxxxxxxx");
    process.exit(1);
  }
  return token;
};

const formatOutput = (data: any) => JSON.stringify(data, null, 2);

// Query database
program
  .command("query-database <database-id>")
  .description("Query entries from a Notion database")
  .option("-f, --filter <json>", "Filter JSON (e.g., '{\"property\":\"Status\",\"select\":{\"equals\":\"Done\"}}')")
  .option("-l, --limit <number>", "Limit results", "100")
  .action(async (databaseId, options) => {
    try {
      const skill = new NotionSkill({ token: getToken() });
      const filter = options.filter ? JSON.parse(options.filter) : undefined;
      const results = await skill.queryDatabase(databaseId, filter);
      
      // Simplified output
      const simplified = results.map((page: any) => ({
        id: page.id,
        url: page.url,
        created: page.created_time,
        properties: page.properties,
      }));
      
      console.log(formatOutput(simplified));
    } catch (err: any) {
      console.error("Error:", err.message);
      process.exit(1);
    }
  });

// Add database entry
program
  .command("add-entry <database-id>")
  .description("Add a new entry to a database")
  .option("-t, --title <text>", "Title of the entry")
  .option("-p, --properties <json>", "Properties JSON object")
  .action(async (databaseId, options) => {
    try {
      const skill = new NotionSkill({ token: getToken() });
      
      let properties: any = {};
      
      if (options.title) {
        properties["Name"] = { title: [{ text: { content: options.title } }] };
      }
      
      if (options.properties) {
        const extraProps = JSON.parse(options.properties);
        properties = { ...properties, ...extraProps };
      }
      
      const result = await skill.addEntry(databaseId, properties);
      console.log(formatOutput({
        id: result.id,
        url: result.url,
        created: result.created_time,
      }));
    } catch (err: any) {
      console.error("Error:", err.message);
      process.exit(1);
    }
  });

// Get page
program
  .command("get-page <page-id>")
  .description("Get page content and properties")
  .action(async (pageId) => {
    try {
      const skill = new NotionSkill({ token: getToken() });
      const result = await skill.getPage(pageId);
      console.log(formatOutput(result));
    } catch (err: any) {
      console.error("Error:", err.message);
      process.exit(1);
    }
  });

// Update page
program
  .command("update-page <page-id>")
  .description("Update page properties")
  .option("-p, --properties <json>", "Properties JSON to update", "{}")
  .action(async (pageId, options) => {
    try {
      const skill = new NotionSkill({ token: getToken() });
      const properties = JSON.parse(options.properties);
      const result = await skill.updatePage(pageId, properties);
      console.log(formatOutput({
        id: result.id,
        url: result.url,
        last_edited: result.last_edited_time,
      }));
    } catch (err: any) {
      console.error("Error:", err.message);
      process.exit(1);
    }
  });

// Append blocks
program
  .command("append-blocks <page-id>")
  .description("Append content blocks to a page")
  .option("-b, --blocks <json>", "Blocks JSON array", "[]")
  .action(async (pageId, options) => {
    try {
      const skill = new NotionSkill({ token: getToken() });
      const blocks = JSON.parse(options.blocks);
      const result = await skill.appendBlocks(pageId, blocks);
      console.log(formatOutput({ success: true, appended: blocks.length }));
    } catch (err: any) {
      console.error("Error:", err.message);
      process.exit(1);
    }
  });

// Search
program
  .command("search <query>")
  .description("Search across your Notion workspace")
  .action(async (query) => {
    try {
      const skill = new NotionSkill({ token: getToken() });
      const results = await skill.search(query);
      
      const simplified = results.results.map((item: any) => ({
        id: item.id,
        title: item.title?.[0]?.text?.content || "Untitled",
        url: item.url,
        type: item.object,
      }));
      
      console.log(formatOutput(simplified));
    } catch (err: any) {
      console.error("Error:", err.message);
      process.exit(1);
    }
  });

// Get database schema
program
  .command("get-database <database-id>")
  .description("Get database schema/properties")
  .action(async (databaseId) => {
    try {
      const skill = new NotionSkill({ token: getToken() });
      const result = await skill.getDatabase(databaseId);
      console.log(formatOutput({
        id: result.id,
        title: result.title?.[0]?.text?.content || "Untitled",
        url: result.url,
        properties: result.properties,
      }));
    } catch (err: any) {
      console.error("Error:", err.message);
      process.exit(1);
    }
  });

// Quick test connection
program
  .command("test")
  .description("Test Notion connection and list accessible pages")
  .action(async () => {
    try {
      const skill = new NotionSkill({ token: getToken() });
      const results = await skill.search("");
      
      console.log("✅ Connected to Notion!");
      console.log(`Found ${results.results.length} accessible pages/databases:\n`);
      
      results.results.slice(0, 10).forEach((item: any, i: number) => {
        const title = item.title?.[0]?.text?.content || "Untitled";
        const type = item.object === "database" ? "📊 Database" : "📄 Page";
        const id = item.id.replace(/-/g, "");
        console.log(`${i + 1}. ${type}: ${title}`);
        console.log(`   ID: ${id}`);
        console.log(`   URL: ${item.url}\n`);
      });
      
      if (results.results.length > 10) {
        console.log(`... and ${results.results.length - 10} more`);
      }
    } catch (err: any) {
      console.error("❌ Connection failed:", err.message);
      process.exit(1);
    }
  });

program.parse();
```

### src/index.ts

```typescript
import { Client } from "@notionhq/client";

export interface NotionConfig {
  token: string;
}

export class NotionSkill {
  private client: Client;

  constructor(config: NotionConfig) {
    this.client = new Client({ auth: config.token });
  }

  // Query a database
  async queryDatabase(databaseId: string, filter?: any, sorts?: any[]) {
    const cleanId = this.cleanId(databaseId);
    const response = await this.client.databases.query({
      database_id: cleanId,
      filter,
      sorts,
      page_size: 100,
    });
    return response.results;
  }

  // Get a page's content
  async getPage(pageId: string) {
    const cleanId = this.cleanId(pageId);
    const [page, blocks] = await Promise.all([
      this.client.pages.retrieve({ page_id: cleanId }),
      this.client.blocks.children.list({ block_id: cleanId, page_size: 100 }),
    ]);
    return { page, blocks: blocks.results };
  }

  // Add entry to database
  async addEntry(databaseId: string, properties: any) {
    const cleanId = this.cleanId(databaseId);
    return await this.client.pages.create({
      parent: { database_id: cleanId },
      properties,
    });
  }

  // Update page properties
  async updatePage(pageId: string, properties: any) {
    const cleanId = this.cleanId(pageId);
    return await this.client.pages.update({
      page_id: cleanId,
      properties,
    });
  }

  // Append blocks to page
  async appendBlocks(pageId: string, blocks: any[]) {
    const cleanId = this.cleanId(pageId);
    return await this.client.blocks.children.append({
      block_id: cleanId,
      children: blocks,
    });
  }

  // Search across workspace
  async search(query: string) {
    return await this.client.search({
      query,
      page_size: 20,
    });
  }

  // Get database schema
  async getDatabase(databaseId: string) {
    const cleanId = this.cleanId(databaseId);
    return await this.client.databases.retrieve({ database_id: cleanId });
  }

  // Helper: clean ID (remove hyphens, ensure 32 chars)
  private cleanId(id: string): string {
    return id.replace(/-/g, "");
  }
}
```

### templates/content-pipeline.json

```json
{
  "name": "Content Pipeline",
  "description": "Editorial calendar for content creators - track ideas through publication",
  "icon": "📝",
  "properties": {
    "Title": {
      "type": "title",
      "description": "Content title or working title"
    },
    "Status": {
      "type": "select",
      "options": [
        "Idea",
        "Researching",
        "Drafting",
        "Review",
        "Scheduled",
        "Posted",
        "Archived"
      ],
      "default": "Idea"
    },
    "Platform": {
      "type": "multi_select",
      "options": [
        "X/Twitter",
        "YouTube",
        "MakerWorld",
        "Blog",
        "Instagram",
        "TikTok",
        "LinkedIn",
        "Email Newsletter"
      ]
    },
    "Content Type": {
      "type": "select",
      "options": [
        "Quick Post",
        "Thread",
        "Video",
        "Tutorial",
        "Behind the Scenes",
        "Product Showcase",
        "Industry Commentary"
      ]
    },
    "Publish Date": {
      "type": "date",
      "description": "When to publish"
    },
    "Tags": {
      "type": "multi_select",
      "options": [
        "3D Printing",
        "AI",
        "Entrepreneurship",
        "Maker",
        "Tutorial",
        "Product",
        "Opinion",
        "News",
        "Community"
      ]
    },
    "Priority": {
      "type": "select",
      "options": [
        "Low",
        "Medium",
        "High",
        "Evergreen"
      ]
    },
    "Draft Content": {
      "type": "rich_text",
      "description": "Full draft text, script, or outline"
    },
    "Research Notes": {
      "type": "rich_text",
      "description": "Links, findings, inspiration"
    },
    "Media Assets": {
      "type": "files",
      "description": "Images, videos, attachments"
    },
    "URL": {
      "type": "url",
      "description": "Link to published content"
    },
    "Performance": {
      "type": "rich_text",
      "description": "Views, engagement, metrics"
    },
    "Created": {
      "type": "created_time"
    },
    "Last Edited": {
      "type": "last_edited_time"
    }
  },
  "views": [
    {
      "name": "Board",
      "type": "board",
      "group_by": "Status"
    },
    {
      "name": "Calendar",
      "type": "calendar",
      "date_property": "Publish Date"
    },
    {
      "name": "By Platform",
      "type": "table",
      "filter": {
        "property": "Platform",
        "is_not_empty": true
      }
    },
    {
      "name": "Ideas Only",
      "type": "table",
      "filter": {
        "property": "Status",
        "select": {
          "equals": "Idea"
        }
      }
    }
  ]
}
```

### templates/crm-3d-printing.json

```json
{
  "name": "3D Print CRM",
  "description": "Customer and order management for 3D printing business",
  "icon": "🖨️",
  "properties": {
    "Customer Name": {
      "type": "title",
      "description": "Customer or company name"
    },
    "Status": {
      "type": "status",
      "options": [
        "Lead",
        "Quote Requested",
        "Quote Sent",
        "Quote Approved",
        "Payment Pending",
        "Ordered",
        "Slicing",
        "Printing",
        "Post-Processing",
        "Packaging",
        "Shipped",
        "Delivered",
        "Issue/Refund"
      ],
      "groups": {
        "Pre-Sale": ["Lead", "Quote Requested", "Quote Sent", "Quote Approved"],
        "Paid": ["Payment Pending", "Ordered"],
        "Production": ["Slicing", "Printing", "Post-Processing", "Packaging"],
        "Fulfilled": ["Shipped", "Delivered"],
        "Issues": ["Issue/Refund"]
      }
    },
    "Email": {
      "type": "email",
      "description": "Customer email"
    },
    "Phone": {
      "type": "phone_number",
      "description": "Customer phone"
    },
    "Order Value": {
      "type": "number",
      "number_format": "dollar"
    },
    "Quote ID": {
      "type": "rich_text",
      "description": "Reference from Quotify app"
    },
    "Shopify Order": {
      "type": "rich_text",
      "description": "Shopify order ID"
    },
    "Filament Type": {
      "type": "multi_select",
      "options": [
        "PLA Basic",
        "PLA Matte",
        "PLA Silk",
        "PETG",
        "ABS",
        "TPU (Flexible)",
        "ASA",
        "Carbon Fiber",
        "Wood",
        "Metal Fill"
      ]
    },
    "Print Color": {
      "type": "select",
      "options": [
        "Black",
        "White",
        "Grey",
        "Red",
        "Blue",
        "Green",
        "Yellow",
        "Orange",
        "Purple",
        "Pink",
        "Brown",
        "Silver",
        "Gold",
        "Clear/Transparent"
      ]
    },
    "Layer Height": {
      "type": "select",
      "options": [
        "0.08mm (Ultra Fine)",
        "0.12mm (Fine)",
        "0.16mm (Standard)",
        "0.20mm (Draft)",
        "0.24mm (Fast)"
      ],
      "default": "0.16mm (Standard)"
    },
    "Print Time Est.": {
      "type": "number",
      "number_format": "number",
      "unit": "hours"
    },
    "Quantity": {
      "type": "number",
      "number_format": "number",
      "default": 1
    },
    "Model Files": {
      "type": "files",
      "description": "STL, 3MF, or other model files"
    },
    "Due Date": {
      "type": "date",
      "description": "Customer requested deadline"
    },
    "Ship By": {
      "type": "date",
      "description": "Ship to arrive on time"
    },
    "Shipping Method": {
      "type": "select",
      "options": [
        "Local Pickup",
        "Standard Shipping",
        "Expedited",
        "International"
      ]
    },
    "Tracking Number": {
      "type": "rich_text",
      "description": "Shipping tracking"
    },
    "Address": {
      "type": "rich_text",
      "description": "Full shipping address"
    },
    "Special Requests": {
      "type": "rich_text",
      "description": "Customer notes and customizations"
    },
    "Print Notes": {
      "type": "rich_text",
      "description": "Internal notes about the print"
    },
    "Photos": {
      "type": "files",
      "description": "Photos of finished print"
    },
    "Order Created": {
      "type": "created_time"
    }
  },
  "views": [
    {
      "name": "Production Board",
      "type": "board",
      "group_by": "Status"
    },
    {
      "name": "This Week Due",
      "type": "table",
      "filter": {
        "property": "Due Date",
        "date": {
          "next_week": {}
        }
      }
    },
    {
      "name": "By Filament",
      "type": "table",
      "group_by": "Filament Type"
    },
    {
      "name": "Calendar",
      "type": "calendar",
      "date_property": "Ship By"
    }
  ]
}
```

### templates/examples/content-scout-example.js

```javascript
/**
 * Example: Research Topic Scout → Notion Content Pipeline
 * 
 * This script shows how to integrate the "Research Topic Scout" 
 * cron job with your Content Pipeline database.
 */

const { exec } = require('../../src/index');

// Configuration - replace with your actual database ID
const CONTENT_DB_ID = process.env.CONTENT_DB_ID || 'YOUR_DATABASE_ID_HERE';

async function researchAndAddContentIdeas() {
  console.log('🔍 Starting research scout...');
  
  // Step 1: Research (using web_search if available, or manual sources)
  // In a real implementation, you'd search for trends here
  const findings = [
    {
      title: "New 3D Print Technique: Adaptive Tree Supports",
      platform: ["YouTube", "MakerWorld"],
      tags: ["3D Printing", "Tutorial"],
      notes: "Bambu Studio 1.9+ has new support algorithms. Community very excited."
    },
    {
      title: "AI-Powered Design: From Prompt to Functional Part",
      platform: ["X/Twitter", "Blog"],
      tags: ["AI", "3D Printing"],
      notes: "Text-to-3D tools improving. Show workflow from Midjourney → CAD → Print."
    }
  ];
  
  // Step 2: Add each finding to Notion
  for (const item of findings) {
    console.log(`Adding: ${item.title}`);
    
    // Build properties object
    const properties = {
      "Status": { "select": { "name": "Idea" } },
      "Platform": { 
        "multi_select": item.platform.map(p => ({ name: p }))
      },
      "Tags": {
        "multi_select": item.tags.map(t => ({ name: t }))
      },
      "Research Notes": {
        "rich_text": [{ text: { content: item.notes } }]
      }
    };
    
    // Execute Notion add
    try {
      const result = await exec({
        command: `node ../notion-cli.js add-entry ${CONTENT_DB_ID} \
          --title "${item.title}" \
          --properties '${JSON.stringify(properties)}'`
      });
      
      console.log('✅ Added to Notion:', result);
    } catch (err) {
      console.error('❌ Failed to add:', err);
    }
  }
  
  console.log(`\n🎉 Added ${findings.length} ideas to Content Pipeline!`);
}

// Run if executed directly
if (require.main === module) {
  researchAndAddContentIdeas().catch(console.error);
}

module.exports = { researchAndAddContentIdeas };
```

### templates/knowledge-base.json

```json
{
  "name": "Knowledge Base",
  "description": "Living wiki for SOPs, troubleshooting, and reference materials",
  "icon": "📚",
  "properties": {
    "Title": {
      "type": "title",
      "description": "Article or topic name"
    },
    "Category": {
      "type": "select",
      "options": [
        "SOP - Standard Procedure",
        "Troubleshooting",
        "Design Patterns",
        "Material Guide",
        "Tool Reference",
        "Business Process",
        "Research Notes",
        "Inspiration",
        "Archived"
      ]
    },
    "Subcategory": {
      "type": "select",
      "options": [
        "3D Printing",
        "Post-Processing",
        "Design",
        "Slicing",
        "Business",
        "Marketing",
        "Tools",
        "Troubleshooting"
      ]
    },
    "Status": {
      "type": "status",
      "options": [
        "Draft",
        "In Review",
        "Published",
        "Outdated",
        "Archived"
      ],
      "default": "Draft"
    },
    "Priority": {
      "type": "select",
        "options": [
        "Critical",
        "High",
        "Medium",
        "Low"
      ]
    },
    "Summary": {
      "type": "rich_text",
      "description": "Quick overview (for AI retrieval)"
    },
    "Tags": {
      "type": "multi_select",
      "options": [
        "Bambu Lab",
        "PLA",
        "PETG",
        "Modeling",
        "Blender",
        "TinkerCAD",
        "Midjourney",
        "Shopify",
        "Pricing",
        "Quick Reference"
      ]
    },
    "Related To": {
      "type": "relation",
      "description": "Link related articles"
    },
    "Last Verified": {
      "type": "date",
      "description": "When info was last confirmed accurate"
    },
    "Created": {
      "type": "created_time"
    },
    "Last Updated": {
      "type": "last_edited_time"
    }
  },
  "views": [
    {
      "name": "All Articles",
      "type": "table"
    },
    {
      "name": "Quick Reference",
      "type": "table",
      "filter": {
        "property": "Tags",
        "multi_select": {
          "contains": "Quick Reference"
        }
      }
    },
    {
      "name": "By Category",
      "type": "board",
      "group_by": "Category"
    },
    {
      "name": "Needs Review",
      "type": "table",
      "filter": {
        "or": [
          {
            "property": "Last Verified",
            "date": {
              "before": "30 days ago"
            }
          },
          {
            "property": "Status",
            "status": {
              "equals": "Draft"
            }
          }
        ]
      }
    }
  ]
}
```

### templates/project-tracker.json

```json
{
  "name": "Project Tracker",
  "description": "Manage projects from ideation to completion - perfect for solo entrepreneurs",
  "icon": "🎯",
  "properties": {
    "Name": {
      "type": "title",
      "description": "Project name"
    },
    "Status": {
      "type": "status",
      "options": [
        "Not Started",
        "In Progress",
        "Blocked",
        "In Review",
        "Done",
        "Cancelled"
      ],
      "default": "Not Started",
      "groups": {
        "To-do": ["Not Started"],
        "In Progress": ["In Progress", "Blocked"],
        "Complete": ["In Review", "Done"],
        "Archive": ["Cancelled"]
      }
    },
    "Priority": {
      "type": "select",
      "options": [
        "Critical",
        "High",
        "Medium",
        "Low",
        "Backlog"
      ],
      "default": "Medium"
    },
    "Project Type": {
      "type": "select",
      "options": [
        "Client Work",
        "Product Development",
        "Content Creation",
        "Business Ops",
        "Learning",
        "Personal"
      ]
    },
    "Due Date": {
      "type": "date",
      "description": "Target completion date"
    },
    "Estimated Hours": {
      "type": "number",
      "number_format": "number"
    },
    "Actual Hours": {
      "type": "number",
      "number_format": "number"
    },
    "Revenue Impact": {
      "type": "select",
      "options": [
        "$0 (Internal)",
        "$ (<$100)",
        "$$ ($100-500)",
        "$$$ ($500-1000)",
        "$$$$ ($1000+)"
      ]
    },
    "Description": {
      "type": "rich_text",
      "description": "Project overview and goals"
    },
    "Deliverables": {
      "type": "rich_text",
      "description": "What needs to be produced"
    },
    "Blockers": {
      "type": "rich_text",
      "description": "What's blocking progress"
    },
    "Links": {
      "type": "url",
      "description": "GitHub, Figma, Drive, etc."
    },
    "AI Assistance": {
      "type": "multi_select",
      "options": [
        "OpenClaw",
        "ChatGPT",
        "Claude",
        "Midjourney",
        "Codeium",
        "Cursor"
      ]
    },
    "Weekly Goal": {
      "type": "checkbox",
      "description": "Part of this week's focus"
    },
    "Created": {
      "type": "created_time"
    },
    "Completed": {
      "type": "date",
      "description": "When actually finished"
    }
  },
  "views": [
    {
      "name": "Kanban Board",
      "type": "board",
      "group_by": "Status"
    },
    {
      "name": "This Week",
      "type": "table",
      "filter": {
        "property": "Weekly Goal",
        "checkbox": {
          "equals": true
        }
      }
    },
    {
      "name": "By Priority",
      "type": "table",
      "sort": {
        "property": "Priority",
        "direction": "ascending"
      }
    },
    {
      "name": "Calendar",
      "type": "calendar",
      "date_property": "Due Date"
    }
  ]
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "commonjs",
    "lib": ["ES2022"],
    "declaration": true,
    "strict": true,
    "noImplicitAny": true,
    "strictNullChecks": true,
    "noImplicitThis": true,
    "alwaysStrict": true,
    "noUnusedLocals": false,
    "noUnusedParameters": false,
    "noImplicitReturns": true,
    "noFallthroughCasesInSwitch": false,
    "inlineSourceMap": true,
    "inlineSources": true,
    "experimentalDecorators": true,
    "strictPropertyInitialization": false,
    "outDir": "./dist",
    "rootDir": "./src"
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

