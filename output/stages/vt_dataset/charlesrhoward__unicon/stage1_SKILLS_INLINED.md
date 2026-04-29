---
name: unicon
description: Help users add icons to their projects using the Unicon icon library. Unicon provides 19,000+ icons from Lucide, Phosphor, Hugeicons, Heroicons, Tabler, Feather, Remix, Simple Icons (brand logos), and Iconoir. Use when adding icons to React, Vue, Svelte, or web projects; using the unicon CLI to search, get, or bundle icons; setting up .uniconrc.json config; generating tree-shakeable icon components; using the Unicon API; or converting between icon formats.
license: MIT
metadata:
  author: webrenew
  version: "0.2.0"
  website: https://unicon.sh
  repository: https://github.com/WebRenew/unicon
  openclaw:
    emoji: "🦄"
    requires:
      bins: ["node"]
    install:
      - type: node
        package: "@webrenew/unicon"
        global: true
---

# Unicon

Unicon is a unified icon library providing 19,000+ icons from 9 popular libraries. Unlike traditional npm packages that bundle thousands of icons, Unicon generates only the icons you need.

## Quick Start

```bash
# Install CLI globally
npm install -g @webrenew/unicon

# Or use directly with npx
npx @webrenew/unicon search "dashboard"
```

## Core Commands

| Command | Description |
|---------|-------------|
| `unicon search <query>` | AI-powered semantic search (supports `--pick` for interactive selection) |
| `unicon get <name>` | Get single icon to stdout, file, or clipboard (`--copy`) |
| `unicon info <name>` | Show detailed icon information |
| `unicon preview <name>` | ASCII art preview in terminal |
| `unicon bundle` | Bundle multiple icons (supports `--stars` for favorites) |
| `unicon init` | Create .uniconrc.json config (`--interactive` for wizard) |
| `unicon sync` | Regenerate bundles (`--watch` for auto-sync) |
| `unicon add <name>` | Add bundle to config |
| `unicon star <name>` | Add icon to favorites |
| `unicon audit` | Find unused/missing icons in project |
| `unicon sources` | List available icon libraries |
| `unicon categories` | List icon categories |
| `unicon cache` | Manage local cache |
| `unicon skill` | Install AI assistant skills |

## Output Formats

| Format | Extension | Use Case |
|--------|-----------|----------|
| `react` | `.tsx` | React/Next.js (auto-detected) |
| `vue` | `.vue` | Vue 3 SFC (auto-detected) |
| `svelte` | `.svelte` | Svelte components (auto-detected) |
| `svg` | `.svg` | Raw SVG markup |
| `json` | `.json` | Data/programmatic use |

**Note:** CLI auto-detects your framework from `package.json` and uses the appropriate format.

## Icon Sources

| Source | Icons | Description |
|--------|-------|-------------|
| `lucide` | 1,900+ | Beautiful & consistent |
| `phosphor` | 1,500+ | 6 weights available |
| `hugeicons` | 1,800+ | Modern outlined icons |
| `heroicons` | 292 | Tailwind Labs |
| `tabler` | 4,600+ | Pixel-perfect stroke |
| `feather` | 287 | Simple and clean |
| `remix` | 2,800+ | Multiple categories |
| `simple-icons` | 3,300+ | Brand logos |
| `iconoir` | 1,600+ | Modern outlined icons |

## Common Workflows

### Add Icons to a React Project

```bash
# 1. Initialize config (interactive wizard)
unicon init --interactive

# 2. Search for icons interactively
unicon search "navigation arrows" --pick

# 3. Add bundle to config
unicon add nav --query "arrow chevron menu"

# 4. Generate components
unicon sync

# 5. Import and use
# import { ArrowRight, Menu } from "./src/icons/nav"
```

### Get a Single Icon Quickly

```bash
# Output to stdout (auto-detects framework)
unicon get home

# Copy to clipboard directly
unicon get home --copy

# Save to file
unicon get settings --format react -o ./Settings.tsx

# Different framework
unicon get home --format vue -o ./Home.vue
```

### Interactive Search with Selection

```bash
# Search and pick icons interactively
unicon search "dashboard" --pick

# Then choose action: copy, save, star, or create bundle
```

### Bundle by Category

```bash
# Bundle all dashboard icons (tree-shakeable by default)
unicon bundle --category Dashboards -o ./src/icons

# Bundle specific icons by search
unicon bundle --query "social media" --format svg -o ./public/icons

# Bundle all favorited icons
unicon bundle --stars -o ./src/icons/favorites

# Single file mode (not tree-shakeable)
unicon bundle --query "ui" --single-file -o ./icons.tsx
```

### Favorites System

```bash
# Star icons for later
unicon star home
unicon star settings
unicon star user

# Bundle all starred icons
unicon bundle --stars -o ./src/icons/favorites

# View favorites
unicon favorites
```

### Watch Mode for Development

```bash
# Auto-regenerate when config changes
unicon sync --watch
```

### Audit Project Usage

```bash
# Find unused bundled icons and missing imports
unicon audit
```

### Preview Icons in Terminal

```bash
# ASCII art preview
unicon preview home

# Custom size
unicon preview star --width 24
```

## Tree-Shaking Benefits

Unlike `npm install lucide-react` which downloads thousands of icons:

- Generates **only the icons you need** as individual files
- **No external dependencies** to ship
- True tree-shaking with one component per file
- Import only what you use: `import { Home } from "./icons"`

## Web Interface

Browse and copy icons at: https://unicon.sh

- Visual search with AI
- One-click copy (SVG, React, Vue, Svelte)
- Filter by library and category
- Bundle builder for multiple icons

## References

- [CLI Commands](references/cli-commands.md) - All commands and options
- [Config File](references/config-file.md) - `.uniconrc.json` schema
- [API Reference](references/api-reference.md) - REST endpoints

## AI Assistant Integration

Install Unicon skills for AI coding assistants:

```bash
# List supported assistants
unicon skill --list

# Install for specific assistant
unicon skill --ide claude      # Claude Code
unicon skill --ide cursor      # Cursor
unicon skill --ide windsurf    # Windsurf

# Install for all supported assistants
unicon skill --all
```

### Supported AI Assistants

| IDE | Directory |
|-----|-----------|
| Claude Code | `.claude/skills/unicon/SKILL.md` |
| Cursor | `.cursor/rules/unicon.mdc` |
| Windsurf | `.windsurf/rules/unicon.md` |
| Agent | `.agent/rules/unicon.md` |
| Antigravity | `.antigravity/rules/unicon.md` |
| OpenCode | `.opencode/rules/unicon.md` |
| Codex | `.codex/unicon.md` |
| Aider | `.aider/rules/unicon.md` |

Once installed, ask your AI assistant: "Add a home icon to my project"

## Cache

Icons are cached locally at `~/.unicon/cache` for 24 hours:

```bash
unicon cache --stats   # Show cache info
unicon cache --clear   # Clear cache
```

## [Additional Markdown]

### references/api-reference.md

# API Reference

REST API for programmatic access to Unicon icons.

**Base URL**: `https://unicon.sh/api`

---

## GET /api/icons

Fetch icons with optional filters. Supports AI-powered semantic search.

### Parameters

| Parameter | Type | Description | Default |
|-----------|------|-------------|---------|
| `q` | string | Search query (AI search if 3+ chars) | - |
| `source` | string | Filter by library | all |
| `category` | string | Filter by category | all |
| `names` | string | Comma-separated exact names | - |
| `limit` | number | Results per page (max: 320) | 100 |
| `offset` | number | Pagination offset | 0 |
| `ai` | boolean | Enable AI search | true |

### Response

```json
{
  "icons": [
    {
      "id": "lucide:home",
      "name": "Home",
      "normalizedName": "home",
      "sourceId": "lucide",
      "category": "Buildings",
      "tags": ["house", "building", "residence"],
      "viewBox": "0 0 24 24",
      "content": "<path d=\"M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z\"/>...",
      "defaultStroke": true,
      "defaultFill": false,
      "strokeWidth": "2",
      "brandColor": null
    }
  ],
  "hasMore": true,
  "searchType": "semantic",
  "expandedQuery": "home house building residence dwelling"
}
```

### Search Types

| Type | Description |
|------|-------------|
| `semantic` | AI-powered vector search with query expansion |
| `text` | Basic text matching (fallback or short queries) |
| `exact` | Exact name match (when using `names` param) |

### Examples

```bash
# Search with AI
curl "https://unicon.sh/api/icons?q=dashboard"

# Filter by source
curl "https://unicon.sh/api/icons?q=arrow&source=lucide"

# Get specific icons by name
curl "https://unicon.sh/api/icons?names=home,settings,user"

# Browse by category
curl "https://unicon.sh/api/icons?category=Social&limit=50"

# Disable AI search
curl "https://unicon.sh/api/icons?q=home&ai=false"
```

---

## POST /api/search

Hybrid semantic + exact match search with scoring.

### Request Body

```json
{
  "query": "string (required)",
  "sourceId": "string (optional)",
  "limit": "number (optional, default: 50)",
  "useAI": "boolean (optional, default: false)"
}
```

### Response

```json
{
  "results": [
    {
      "id": "lucide:home",
      "name": "Home",
      "normalizedName": "home",
      "sourceId": "lucide",
      "category": "Buildings",
      "tags": ["house", "building"],
      "viewBox": "0 0 24 24",
      "content": "<path ... />",
      "defaultStroke": true,
      "defaultFill": false,
      "strokeWidth": "2",
      "brandColor": null,
      "score": 0.95
    }
  ],
  "searchType": "semantic",
  "expandedQuery": "home house building residence"
}
```

### Score

Results include a `score` (0-1) combining:
- **Semantic similarity** (60% weight) - Vector distance
- **Exact match boost** (40% weight) - Name/tag/category matches

### Examples

```bash
# Basic search
curl -X POST "https://unicon.sh/api/search" \
  -H "Content-Type: application/json" \
  -d '{"query": "dashboard"}'

# Filter by source
curl -X POST "https://unicon.sh/api/search" \
  -H "Content-Type: application/json" \
  -d '{"query": "arrow", "sourceId": "phosphor", "limit": 20}'

# Enable AI expansion
curl -X POST "https://unicon.sh/api/search" \
  -H "Content-Type: application/json" \
  -d '{"query": "celebration", "useAI": true}'
```

---

## Icon Data Schema

```typescript
interface IconData {
  id: string;              // "lucide:home"
  name: string;            // "Home" (PascalCase)
  normalizedName: string;  // "home" (kebab-case)
  sourceId: string;        // "lucide", "phosphor", etc.
  category: string | null; // "Buildings", "Arrows", etc.
  tags: string[];          // ["house", "building"]
  viewBox: string;         // "0 0 24 24"
  content: string;         // Raw SVG inner content
  defaultStroke: boolean;  // Uses stroke for rendering
  defaultFill: boolean;    // Uses fill for rendering
  strokeWidth: string | null;
  brandColor: string | null; // Hex color for brand icons
}
```

---

## Available Sources

| ID | Name | Icons |
|----|------|-------|
| `lucide` | Lucide | 1,900+ |
| `phosphor` | Phosphor | 1,500+ |
| `hugeicons` | Huge Icons | 1,800+ |
| `heroicons` | Heroicons | 292 |
| `tabler` | Tabler | 4,600+ |
| `feather` | Feather | 287 |
| `remix` | Remix Icon | 2,800+ |
| `simple-icons` | Simple Icons | 3,300+ |

---

## Rate Limits

- No authentication required
- Reasonable use expected
- Results are cached (1 hour for browsing, 1 minute for search)

---

## Usage in Code

### JavaScript/TypeScript

```typescript
async function searchIcons(query: string) {
  const response = await fetch(
    `https://unicon.sh/api/icons?q=${encodeURIComponent(query)}`
  );
  const { icons } = await response.json();
  return icons;
}

// Get specific icons
async function getIcons(names: string[]) {
  const response = await fetch(
    `https://unicon.sh/api/icons?names=${names.join(",")}`
  );
  const { icons } = await response.json();
  return icons;
}
```

### Rendering Icons

```tsx
function Icon({ icon }: { icon: IconData }) {
  return (
    <svg
      viewBox={icon.viewBox}
      dangerouslySetInnerHTML={{ __html: icon.content }}
      fill={icon.defaultFill ? "currentColor" : "none"}
      stroke={icon.defaultStroke ? "currentColor" : "none"}
      strokeWidth={icon.strokeWidth ?? 2}
    />
  );
}
```

---

## Error Responses

```json
{
  "error": "Failed to fetch icons"
}
```

| Status | Description |
|--------|-------------|
| 400 | Invalid request (missing query, etc.) |
| 500 | Server error |

### references/cli-commands.md

# CLI Commands Reference

Complete reference for the Unicon CLI tool (v0.2.0).

## Installation

```bash
# Global install
npm install -g @webrenew/unicon

# Or use with npx
npx @webrenew/unicon <command>
```

---

## Commands

### `unicon search <query>`

Search for icons using AI-powered semantic search.

**Arguments:**
- `query` - Search term (required)

**Options:**
| Option | Description | Default |
|--------|-------------|---------|
| `-s, --source <lib>` | Filter by library | all |
| `-c, --category <cat>` | Filter by category | all |
| `-l, --limit <n>` | Max results | 20 |
| `-j, --json` | Output as JSON | false |
| `-p, --pick` | Interactive selection mode | false |

**Examples:**
```bash
unicon search "dashboard"
unicon search "arrow" --source lucide --limit 10
unicon search "navigation" --pick  # Interactive mode
unicon search "social" --json
```

**Interactive Mode (`--pick`):**
When using `--pick`, you can select multiple icons and then choose an action:
- Copy to clipboard
- Save to files
- Add to favorites
- Create a bundle in config

---

### `unicon get <name>`

Get a single icon and output to stdout, file, or clipboard.

**Arguments:**
- `name` - Icon name or ID (required)

**Options:**
| Option | Description | Default |
|--------|-------------|---------|
| `-f, --format <fmt>` | Output format | auto-detect |
| `-o, --output <path>` | Output file path | stdout |
| `-c, --copy` | Copy to clipboard | false |
| `-s, --source <lib>` | Prefer specific library | auto |

**Formats:** `react`, `vue`, `svelte`, `svg`, `json`

**Note:** Format is auto-detected from your `package.json` (React, Vue, or Svelte).

**Examples:**
```bash
# Output to stdout (auto-detects framework)
unicon get home

# Copy to clipboard
unicon get home --copy

# Save to file
unicon get settings --format react -o ./Settings.tsx

# Vue component
unicon get home --format vue -o ./Home.vue

# Prefer specific library
unicon get home --source phosphor
```

---

### `unicon info <name>`

Show detailed information about an icon.

**Arguments:**
- `name` - Icon name (required)

**Options:**
| Option | Description | Default |
|--------|-------------|---------|
| `-s, --source <lib>` | Prefer specific library | auto |

**Output includes:**
- Source library
- Category
- ViewBox dimensions
- Tags
- Quick commands

**Example:**
```bash
unicon info home
unicon info arrow-right --source phosphor
```

---

### `unicon preview <name>`

Preview an icon as ASCII art in the terminal.

**Arguments:**
- `name` - Icon name (required)

**Options:**
| Option | Description | Default |
|--------|-------------|---------|
| `-w, --width <n>` | Preview width | 20 |
| `-h, --height <n>` | Preview height | 20 |
| `-s, --source <lib>` | Prefer specific library | auto |

**Example:**
```bash
unicon preview home
unicon preview star --width 24
```

---

### `unicon bundle`

Bundle multiple icons. Tree-shakeable by default for component formats.

**Options:**
| Option | Description | Default |
|--------|-------------|---------|
| `-q, --query <term>` | Search query | - |
| `-c, --category <cat>` | Filter by category | - |
| `-s, --source <lib>` | Filter by library | all |
| `-f, --format <fmt>` | Output format | auto-detect |
| `-o, --output <path>` | Output directory | ./icons |
| `-l, --limit <n>` | Max icons | 100 |
| `--single-file` | Combine into one file | false |
| `--stars` | Bundle favorited icons | false |

**Note:** 
- Component formats (react, vue, svelte) are split by default (tree-shakeable)
- Vue/Svelte cannot use `--single-file` (one component per file required)
- Format is auto-detected from your `package.json`

**Examples:**
```bash
# Bundle by search query (tree-shakeable)
unicon bundle --query "social media" -o ./src/icons

# Bundle by category
unicon bundle --category Navigation -o ./src/icons/nav

# Bundle all favorited icons
unicon bundle --stars -o ./src/icons/favorites

# Single file mode (React only, not tree-shakeable)
unicon bundle --query "ui" --single-file -o ./icons.tsx

# SVG files
unicon bundle --query "logos" --format svg -o ./public/icons
```

---

### `unicon init`

Initialize a `.uniconrc.json` config file.

**Options:**
| Option | Description | Default |
|--------|-------------|---------|
| `-f, --force` | Overwrite existing | false |
| `-i, --interactive` | Setup wizard | false |

**Interactive mode** walks you through:
1. Framework detection/selection
2. Icon library selection
3. Output directory
4. Starter bundle creation

**Examples:**
```bash
unicon init                # Quick defaults
unicon init --interactive  # Setup wizard
unicon init --force        # Overwrite existing
```

---

### `unicon sync`

Regenerate all icon bundles defined in `.uniconrc.json`.

**Options:**
| Option | Description | Default |
|--------|-------------|---------|
| `-n, --name <bundle>` | Sync specific bundle only | all |
| `-d, --dry-run` | Preview without writing | false |
| `-w, --watch` | Watch for config changes | false |

**Examples:**
```bash
unicon sync                    # Sync all bundles
unicon sync --name dashboard   # Sync specific bundle
unicon sync --dry-run          # Preview changes
unicon sync --watch            # Auto-sync on config change
```

---

### `unicon add <name>`

Add a new bundle to `.uniconrc.json`.

**Arguments:**
- `name` - Bundle name (required)

**Options:**
| Option | Description | Default |
|--------|-------------|---------|
| `-q, --query <term>` | Search query | - |
| `-c, --category <cat>` | Category filter | - |
| `-s, --source <lib>` | Library filter | all |
| `-f, --format <fmt>` | Output format | react |
| `-l, --limit <n>` | Max icons | 50 |
| `-o, --output <path>` | Output path | auto |

**Examples:**
```bash
unicon add nav --query "arrow chevron menu"
unicon add social --category Social --source simple-icons
unicon add dashboard --category Dashboards --limit 100
```

---

### `unicon star <name>`

Add an icon to your favorites.

**Arguments:**
- `name` - Icon name (required)

**Options:**
| Option | Description | Default |
|--------|-------------|---------|
| `-s, --source <lib>` | Prefer specific library | auto |

**Examples:**
```bash
unicon star home
unicon star arrow-right --source lucide
```

---

### `unicon unstar <name>`

Remove an icon from favorites.

**Arguments:**
- `name` - Icon name (required)

**Example:**
```bash
unicon unstar home
```

---

### `unicon favorites`

List all favorited icons.

**Options:**
| Option | Description |
|--------|-------------|
| `-j, --json` | Output as JSON |

**Example:**
```bash
unicon favorites
unicon favorites --json
```

---

### `unicon audit`

Audit your project for icon usage.

**Output:**
- Bundled icons (from config)
- Used icons (found in code)
- Unused icons (bundled but not imported)
- Missing icons (imported but not bundled)
- Usage locations per icon

**Example:**
```bash
unicon audit
```

---

### `unicon categories`

List available icon categories.

**Options:**
| Option | Description |
|--------|-------------|
| `-j, --json` | Output as JSON |

**Example:**
```bash
unicon categories
```

---

### `unicon sources`

List available icon libraries.

**Example:**
```bash
unicon sources
```

---

### `unicon cache`

Manage the local icon cache.

**Options:**
| Option | Description |
|--------|-------------|
| `-s, --stats` | Show cache statistics |
| `-c, --clear` | Clear all cached icons |

**Cache location:** `~/.unicon/cache` (24-hour TTL)

**Examples:**
```bash
unicon cache --stats
unicon cache --clear
```

---

### `unicon skill`

Install AI assistant skills for IDEs.

**Options:**
| Option | Description |
|--------|-------------|
| `-l, --list` | List supported assistants |
| `--ide <name>` | Install for specific IDE |
| `--all` | Install for all supported IDEs |
| `-f, --force` | Overwrite existing files |

**Supported IDEs:**

| IDE | Directory | File |
|-----|-----------|------|
| `claude` | `.claude/skills/unicon/` | `SKILL.md` |
| `cursor` | `.cursor/rules/` | `unicon.mdc` |
| `windsurf` | `.windsurf/rules/` | `unicon.md` |
| `agent` | `.agent/rules/` | `unicon.md` |
| `antigravity` | `.antigravity/rules/` | `unicon.md` |
| `opencode` | `.opencode/rules/` | `unicon.md` |
| `codex` | `.codex/` | `unicon.md` |
| `aider` | `.aider/rules/` | `unicon.md` |

**Examples:**
```bash
unicon skill --list
unicon skill --ide claude
unicon skill --all
unicon skill --ide cursor --force
```

---

## Global Options

Available on all commands:

| Option | Description |
|--------|-------------|
| `-h, --help` | Show help |
| `-v, --version` | Show version |
| `--no-color` | Disable colors |

---

## Environment Variables

| Variable | Description |
|----------|-------------|
| `UNICON_API_URL` | Custom API base URL (default: https://unicon.sh) |
| `UNICON_CACHE_DIR` | Custom cache directory |
| `UNICON_NO_CACHE` | Disable caching |

---

## Framework Auto-Detection

The CLI automatically detects your framework from `package.json`:

| Detected | Dependencies | Format |
|----------|--------------|--------|
| React | `react`, `next`, `@remix-run/react` | `react` |
| Vue | `vue`, `nuxt`, `@nuxt/kit` | `vue` |
| Svelte | `svelte`, `@sveltejs/kit` | `svelte` |

If no framework is detected, defaults to `react`.

### references/config-file.md

# Config File Reference

The `.uniconrc.json` file defines your project's icon configuration.

## Location

Place `.uniconrc.json` in your project root (same level as `package.json`).

## Schema

```json
{
  "$schema": "https://unicon.sh/schema/uniconrc.json",
  "outputDir": "./src/icons",
  "format": "react",
  "defaultSource": "lucide",
  "defaultSize": 24,
  "defaultStrokeWidth": 2,
  "bundles": [
    {
      "name": "nav",
      "query": "arrow chevron menu",
      "output": "./src/icons/nav"
    }
  ]
}
```

## Fields

### Root Options

| Field | Type | Description | Default |
|-------|------|-------------|---------|
| `$schema` | string | JSON schema URL for IDE support | - |
| `outputDir` | string | Default output directory | `./icons` |
| `format` | string | Default output format | `react` |
| `defaultSource` | string | Preferred icon library | all |
| `defaultSize` | number | Default icon size (px) | 24 |
| `defaultStrokeWidth` | number | Default stroke width | 2 |
| `bundles` | array | Bundle definitions | `[]` |

### Bundle Options

| Field | Type | Description | Required |
|-------|------|-------------|----------|
| `name` | string | Bundle identifier | Yes |
| `query` | string | Search query | One of query/category/icons |
| `category` | string | Category filter | One of query/category/icons |
| `icons` | array | Explicit icon list | One of query/category/icons |
| `source` | string | Library filter | No |
| `output` | string | Output path | No (uses `outputDir/name`) |
| `format` | string | Override format | No |
| `split` | boolean | One file per icon | No |
| `size` | number | Override size | No |
| `strokeWidth` | number | Override stroke width | No |

## Examples

### Basic Config

```json
{
  "outputDir": "./src/icons",
  "format": "react",
  "bundles": [
    {
      "name": "ui",
      "query": "settings home user menu"
    }
  ]
}
```

### Multiple Bundles

```json
{
  "outputDir": "./src/components/icons",
  "format": "react",
  "defaultSource": "lucide",
  "bundles": [
    {
      "name": "navigation",
      "query": "arrow chevron menu hamburger",
      "split": true
    },
    {
      "name": "social",
      "category": "Social",
      "source": "simple-icons"
    },
    {
      "name": "actions",
      "icons": ["lucide:trash", "lucide:edit", "lucide:copy", "lucide:save"]
    }
  ]
}
```

### Vue Project

```json
{
  "outputDir": "./src/components/icons",
  "format": "vue",
  "bundles": [
    {
      "name": "common",
      "query": "home settings user search"
    }
  ]
}
```

### Svelte Project

```json
{
  "outputDir": "./src/lib/icons",
  "format": "svelte",
  "defaultStrokeWidth": 1.5,
  "bundles": [
    {
      "name": "ui",
      "query": "button input form"
    }
  ]
}
```

### Mixed Formats

```json
{
  "bundles": [
    {
      "name": "react-icons",
      "query": "dashboard",
      "format": "react",
      "output": "./src/icons"
    },
    {
      "name": "static-icons",
      "query": "logo brand",
      "format": "svg",
      "output": "./public/icons"
    }
  ]
}
```

## Workflow

1. Create config: `unicon init`
2. Add bundles: Edit `.uniconrc.json` or use `unicon add <name>`
3. Generate icons: `unicon sync`
4. Import in code: `import { Home } from "./src/icons/ui"`

## Tips

- Use `split: true` for tree-shaking in production builds
- Commit `.uniconrc.json` to version control
- Run `unicon sync` in CI/CD to ensure icons are up-to-date
- Use explicit `icons` array for precise control over which icons to include


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "charlesrhoward",
  "slug": "unicon",
  "displayName": "🦄 Unicon CLI",
  "latest": {
    "version": "0.2.0",
    "publishedAt": 1771089765672,
    "commit": "https://github.com/openclaw/skills/commit/e769c76e03e0936fe4650e0ef026acc714292e0e"
  },
  "history": []
}
```

