---
name: querit-search
description: >-
  Web search via Querit.ai API. Use when you need to search the web for
  documentation, current events, facts, or any web content. Returns
  structured results with titles, URLs, and snippets.
metadata: {"openclaw":{"emoji":"🔎","requires":{"env":["QUERIT_API_KEY"]},"primaryEnv":"QUERIT_API_KEY","install":[{"id":"node","kind":"node","label":"Install npm dependencies"}]}}
---

# Querit Search

Web search and content extraction via the Querit.ai API. No browser required.

## Setup

Needs env: `QUERIT_API_KEY` — get a free key at https://querit.ai (1,000 queries/month).

## Search

```bash
node {baseDir}/search.js "query"                          # 5 results (default)
node {baseDir}/search.js "query" -n 10                    # more results (max 100)
node {baseDir}/search.js "query" --lang english            # language filter
node {baseDir}/search.js "query" --country "united states" # country filter
node {baseDir}/search.js "query" --date w1                 # past week (d1/w1/m1/y1)
node {baseDir}/search.js "query" --site-include github.com # only this domain
node {baseDir}/search.js "query" --site-exclude reddit.com # exclude domain
node {baseDir}/search.js "query" --content                 # also extract page content
node {baseDir}/search.js "query" --json                    # raw JSON output
```

Flags can be combined:

```bash
node {baseDir}/search.js "react hooks" -n 3 --lang english --site-include reactjs.org --content
```

## Extract Page Content

```bash
node {baseDir}/content.js https://example.com/article
```

Fetches a URL and extracts the main readable content as markdown.

## Output Format

### Search results (default)

```
1. Page Title
   https://example.com/page
   Site: example.com
   Age: 3 days ago
   Description snippet from search results

2. Another Page
   ...
```

### With --content

After the result listing, each page's extracted markdown content is appended:

```
### 1. Page Title
URL: https://example.com/page

# Extracted heading
Extracted body content in markdown...

---
```

### With --json

Raw JSON array of result objects with fields: `url`, `title`, `snippet`, `page_age`, `page_time`.

## When to Use

- Searching for documentation, API references, or tutorials
- Looking up facts, current events, or recent information
- Finding content from specific websites (use `--site-include`)
- Fetching and reading a web page's content (use `--content` or `content.js`)
- Any task requiring web search without interactive browsing

## Limitations

- Query limited to 72 characters (auto-truncated with warning)
- Max 100 results per query
- Max 20 domains per site filter
- Free tier: 1,000 queries/month, 1 QPS
- Supported languages: english, japanese, korean, german, french, spanish, portuguese

## [Additional Markdown]

### README.md

# Querit Search

Web search skill for [OpenClaw](https://github.com/openclaw/openclaw) powered by [Querit.ai](https://querit.ai).

Search the web, get structured results, and extract page content as markdown — all from your OpenClaw agent.

## Quick Start

1. **Install the skill** (pick one method below)
2. **Set your API key**: `export QUERIT_API_KEY="your-key-here"`
3. **Use it**: Ask OpenClaw to "search the web for..." and it handles the rest

## Installation

### One-line installer

```bash
curl -fsSL https://raw.githubusercontent.com/interskh/querit-search/main/install.sh | bash
```

### Manual (git clone)

```bash
git clone https://github.com/interskh/querit-search.git ~/.openclaw/skills/querit-search
cd ~/.openclaw/skills/querit-search && npm ci
```

### Manual (copy)

Copy the skill files to `~/.openclaw/skills/querit-search/` and run `npm ci` in that directory.

## Configuration

Get a free API key at [querit.ai](https://querit.ai) (1,000 queries/month, no credit card required).

### Option A: Environment variable

```bash
export QUERIT_API_KEY="your-key-here"
```

Add to your `~/.bashrc`, `~/.zshrc`, or `~/.profile` to persist.

### Option B: OpenClaw config

In `~/.openclaw/openclaw.json`:

```json
{
  "skills": {
    "entries": {
      "querit-search": {
        "apiKey": "your-key-here"
      }
    }
  }
}
```

### Option C: .env file

Create `~/.openclaw/.env`:

```
QUERIT_API_KEY=your-key-here
```

## Usage Examples

Just ask OpenClaw naturally:

- *"Search for React server components best practices"*
- *"Find the latest Node.js release notes"*
- *"Look up how to use CSS container queries"*
- *"Search for TypeScript 5.4 new features and read the first result"*

OpenClaw will use the skill automatically when it needs to search the web.

## CLI Reference

### search.js

```
search.js <query> [options]

Options:
  -n <count>                Number of results (default: 5, max: 100)
  --lang <language>         Language filter
  --country <country>       Country filter
  --date <range>            Date filter: d1 (day), w1 (week), m1 (month), y1 (year)
  --site-include <domain>   Only include results from this domain (repeatable)
  --site-exclude <domain>   Exclude results from this domain (repeatable)
  --content                 Also fetch and extract page content as markdown
  --json                    Output raw JSON
```

**Supported languages:** english, japanese, korean, german, french, spanish, portuguese

**Supported countries:** argentina, australia, brazil, canada, colombia, france, germany, india, indonesia, japan, mexico, nigeria, philippines, south korea, spain, united kingdom, united states

### content.js

```
content.js <url>
```

Fetches a URL and extracts the main readable content as markdown using Readability + Turndown.

## API Limits

| Plan | Price | Queries | Rate limit |
|------|-------|---------|------------|
| Free | $0 | 1,000/month | 1 QPS |
| Pro | $4/1,000 requests | Unlimited | 10 QPS |
| Enterprise | $6/1,000 requests | Unlimited | Unlimited |

Additional constraints:
- Query: max 72 characters (auto-truncated with warning)
- Results: max 100 per query
- Site filters: max 20 domains each

## Troubleshooting

### "QUERIT_API_KEY environment variable is not set"

Make sure your API key is exported in the shell where OpenClaw runs. If using OpenClaw config, check the path is `skills.entries.querit-search.apiKey`.

### "npm ci failed" during install

Try `npm install` instead. Make sure you have Node.js 18+ (`node -v`).

### "API returned error 401"

Your API key is invalid or expired. Generate a new one at [querit.ai](https://querit.ai).

### "API returned error 429"

Rate limit exceeded. Free tier allows 1 query per second and 1,000 queries per month.

### "Could not extract readable content from page"

Some pages (SPAs, paywalled content, PDFs) can't be extracted by Readability. This is expected — the search results themselves are still useful.

## Contributing

1. Clone the repo
2. Make changes
3. Test locally:
   ```bash
   ./search.js "test query"
   ./search.js "test" --json
   ./content.js https://example.com
   ```
4. Submit a PR

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "interskh",
  "slug": "querit-search",
  "displayName": "Querit Search",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770126707822,
    "commit": "https://github.com/clawdbot/skills/commit/04cb47523813c44f9aae3ce274a7f735b69ef7d6"
  },
  "history": []
}
```

### content.js

```javascript
#!/usr/bin/env node

// Content extractor — fetches a URL and converts it to readable markdown
// Uses jsdom + @mozilla/readability + turndown

import { JSDOM } from "jsdom";
import { Readability } from "@mozilla/readability";
import TurndownService from "turndown";
import { gfm } from "turndown-plugin-gfm";

const FETCH_TIMEOUT = 15_000;
const MAX_HTML_SIZE = 5 * 1024 * 1024; // 5 MB

function usage() {
  console.error(`Usage: content.js <url>

Fetches a URL and extracts the main content as readable markdown.

Environment:
  No API key needed — fetches pages directly.`);
}

function createTurndown() {
  const td = new TurndownService({
    headingStyle: "atx",
    codeBlockStyle: "fenced",
    bulletListMarker: "-",
  });
  td.use(gfm);

  // Remove script/style/nav elements
  td.remove(["script", "style", "nav", "footer", "header"]);

  return td;
}

async function extractContent(url) {
  const res = await fetch(url, {
    headers: {
      "User-Agent":
        "Mozilla/5.0 (compatible; OpenClaw/1.0; +https://github.com/openclaw)",
      Accept: "text/html,application/xhtml+xml",
    },
    signal: AbortSignal.timeout(FETCH_TIMEOUT),
    redirect: "follow",
  });

  if (!res.ok) {
    throw new Error(`HTTP ${res.status} ${res.statusText}`);
  }

  const contentType = res.headers.get("content-type") || "";
  if (!contentType.includes("text/html") && !contentType.includes("xhtml")) {
    throw new Error(`Not an HTML page (content-type: ${contentType})`);
  }

  const html = await res.text();

  if (html.length > MAX_HTML_SIZE) {
    throw new Error(
      `Page too large (${(html.length / 1024 / 1024).toFixed(1)} MB, max ${MAX_HTML_SIZE / 1024 / 1024} MB)`
    );
  }

  const dom = new JSDOM(html, { url });
  const reader = new Readability(dom.window.document);
  const article = reader.parse();

  if (!article || !article.content) {
    throw new Error("Could not extract readable content from page");
  }

  const turndown = createTurndown();
  const markdown = turndown.turndown(article.content);

  const lines = [`# ${article.title || "Untitled"}`, `> Source: ${url}`, ""];

  if (article.byline) {
    lines.push(`*By ${article.byline}*`, "");
  }

  lines.push(markdown);

  return lines.join("\n");
}

async function main() {
  const url = process.argv[2];

  if (!url) {
    usage();
    process.exit(1);
  }

  // Basic URL validation
  try {
    new URL(url);
  } catch {
    console.error(`Error: Invalid URL: ${url}`);
    process.exit(1);
  }

  try {
    const markdown = await extractContent(url);
    console.log(markdown);
  } catch (err) {
    console.error(`Error extracting content from ${url}: ${err.message}`);
    process.exit(1);
  }
}

main();
```

### install.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Querit Search — OpenClaw Skill Installer
# Usage: curl -fsSL https://raw.githubusercontent.com/interskh/querit-search/main/install.sh | bash

SKILL_DIR="${HOME}/.openclaw/skills/querit-search"
REPO_BASE="https://raw.githubusercontent.com/interskh/querit-search/main"
FILES="SKILL.md search.js content.js package.json _meta.json"

info() { printf '\033[1;34m%s\033[0m\n' "$1"; }
success() { printf '\033[1;32m%s\033[0m\n' "$1"; }
error() { printf '\033[1;31mError: %s\033[0m\n' "$1" >&2; exit 1; }

# Check prerequisites
command -v node >/dev/null 2>&1 || error "Node.js is required but not installed"
command -v npm >/dev/null 2>&1 || error "npm is required but not installed"

NODE_VERSION=$(node -v | sed 's/v//' | cut -d. -f1)
if [ "$NODE_VERSION" -lt 18 ]; then
  error "Node.js 18+ required (found v${NODE_VERSION})"
fi

info "Installing Querit Search skill to ${SKILL_DIR}..."

# Create skill directory
mkdir -p "$SKILL_DIR"

# Download skill files
for file in $FILES; do
  info "  Downloading ${file}..."
  curl -fsSL "${REPO_BASE}/${file}" -o "${SKILL_DIR}/${file}" || error "Failed to download ${file}"
done

# Make scripts executable
chmod +x "${SKILL_DIR}/search.js" "${SKILL_DIR}/content.js"

# Install npm dependencies
info "  Installing npm dependencies..."
cd "$SKILL_DIR"
npm ci --production --silent 2>/dev/null || npm install --production --silent || error "npm install failed"

# Verify installation
if [ ! -d "${SKILL_DIR}/node_modules" ]; then
  error "node_modules not created — npm install may have failed"
fi

echo ""
success "Querit Search skill installed successfully!"
echo ""
echo "Next steps:"
echo "  1. Get a free API key at https://querit.ai"
echo "  2. Set it in your environment:"
echo "       export QUERIT_API_KEY=\"your-key-here\""
echo ""
echo "  Or add to your OpenClaw config (~/.openclaw/openclaw.json):"
echo '       "skills": { "entries": { "querit-search": { "apiKey": "your-key-here" } } }'
echo ""
echo "  3. Start OpenClaw and ask it to search the web!"
```

### package.json

```json
{
  "name": "querit-search",
  "version": "1.0.0",
  "type": "module",
  "description": "Web search via Querit.ai API for OpenClaw",
  "license": "MIT",
  "dependencies": {
    "@mozilla/readability": "^0.6.0",
    "jsdom": "^27.0.1",
    "turndown": "^7.2.2",
    "turndown-plugin-gfm": "^1.0.2"
  }
}
```

### search.js

```javascript
#!/usr/bin/env node

// Querit Search CLI — queries the Querit.ai search API
// No external dependencies; uses Node.js built-in fetch (18+)

const API_URL = "https://api.querit.ai/v1/search";
const MAX_QUERY_LENGTH = 72;
const DEFAULT_COUNT = 5;

function usage() {
  console.error(`Usage: search.js <query> [options]

Options:
  -n <count>                Number of results (default: ${DEFAULT_COUNT}, max: 100)
  --lang <language>         Language filter (english, japanese, korean, german, french, spanish, portuguese)
  --country <country>       Country filter (e.g. "united states", japan, germany)
  --date <range>            Date filter (d1=past day, w1=past week, m1=past month, y1=past year)
  --site-include <domain>   Only include results from this domain (repeatable)
  --site-exclude <domain>   Exclude results from this domain (repeatable)
  --content                 Also fetch and extract page content as markdown
  --json                    Output raw JSON

Environment:
  QUERIT_API_KEY            Required. Your Querit API key.`);
}

function parseArgs(argv) {
  const args = {
    query: null,
    count: DEFAULT_COUNT,
    lang: null,
    country: null,
    date: null,
    siteInclude: [],
    siteExclude: [],
    content: false,
    json: false,
  };

  let i = 0;
  while (i < argv.length) {
    const arg = argv[i];

    if (arg === "-n" || arg === "--count") {
      args.count = parseInt(argv[++i], 10);
      if (isNaN(args.count) || args.count < 1) {
        console.error("Error: -n must be a positive integer");
        process.exit(1);
      }
      if (args.count > 100) {
        console.error("Error: -n cannot exceed 100");
        process.exit(1);
      }
    } else if (arg === "--lang") {
      args.lang = argv[++i];
    } else if (arg === "--country") {
      args.country = argv[++i];
    } else if (arg === "--date") {
      args.date = argv[++i];
    } else if (arg === "--site-include") {
      args.siteInclude.push(argv[++i]);
    } else if (arg === "--site-exclude") {
      args.siteExclude.push(argv[++i]);
    } else if (arg === "--content") {
      args.content = true;
    } else if (arg === "--json") {
      args.json = true;
    } else if (arg === "--help" || arg === "-h") {
      usage();
      process.exit(0);
    } else if (!arg.startsWith("-")) {
      args.query = arg;
    } else {
      console.error(`Unknown option: ${arg}`);
      usage();
      process.exit(1);
    }
    i++;
  }

  return args;
}

function buildPayload(args) {
  let query = args.query;

  if (query.length > MAX_QUERY_LENGTH) {
    console.error(
      `Warning: Query truncated from ${query.length} to ${MAX_QUERY_LENGTH} characters`
    );
    query = query.slice(0, MAX_QUERY_LENGTH);
  }

  const payload = {
    query,
    count: args.count,
  };

  const filters = {};

  if (args.lang) {
    filters.languages = { include: [args.lang.toLowerCase()] };
  }

  if (args.country) {
    filters.geo = { countries: { include: [args.country.toLowerCase()] } };
  }

  if (args.date) {
    filters.timeRange = { date: args.date };
  }

  if (args.siteInclude.length > 0) {
    filters.sites = filters.sites || {};
    filters.sites.include = args.siteInclude;
  }

  if (args.siteExclude.length > 0) {
    filters.sites = filters.sites || {};
    filters.sites.exclude = args.siteExclude;
  }

  if (Object.keys(filters).length > 0) {
    payload.filters = filters;
  }

  return payload;
}

function extractDomain(url) {
  try {
    return new URL(url).hostname;
  } catch {
    return null;
  }
}

function formatResults(items) {
  const lines = [];

  for (let i = 0; i < items.length; i++) {
    const item = items[i];
    const num = i + 1;
    const domain = extractDomain(item.url);

    lines.push(`${num}. ${item.title || "(no title)"}`);
    lines.push(`   ${item.url}`);
    if (domain) {
      lines.push(`   Site: ${domain}`);
    }
    if (item.page_age) {
      lines.push(`   Age: ${item.page_age}`);
    }
    if (item.snippet) {
      lines.push(`   ${item.snippet}`);
    }
    lines.push("");
  }

  return lines.join("\n");
}

async function fetchContent(url) {
  const { execFile } = await import("node:child_process");
  const { promisify } = await import("node:util");
  const execFileAsync = promisify(execFile);
  const scriptDir = new URL(".", import.meta.url).pathname;

  try {
    const { stdout } = await execFileAsync(
      process.execPath,
      [`${scriptDir}content.js`, url],
      { timeout: 30_000 }
    );
    return stdout.trim();
  } catch (err) {
    return `(Failed to extract content: ${err.message})`;
  }
}

async function main() {
  const argv = process.argv.slice(2);

  if (argv.length === 0) {
    usage();
    process.exit(1);
  }

  const args = parseArgs(argv);

  if (!args.query) {
    console.error("Error: No search query provided");
    usage();
    process.exit(1);
  }

  const apiKey = process.env.QUERIT_API_KEY;
  if (!apiKey) {
    console.error(
      "Error: QUERIT_API_KEY environment variable is not set.\n" +
        "Get a free API key at https://querit.ai and set it:\n" +
        '  export QUERIT_API_KEY="your-key-here"'
    );
    process.exit(1);
  }

  const payload = buildPayload(args);

  let data;
  try {
    const res = await fetch(API_URL, {
      method: "POST",
      headers: {
        Authorization: `Bearer ${apiKey}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify(payload),
    });

    data = await res.json();
  } catch (err) {
    console.error(`Error: API request failed — ${err.message}`);
    process.exit(1);
  }

  if (data.error_code && data.error_code !== 200) {
    console.error(
      `Error: API returned error ${data.error_code}: ${data.error_msg || "Unknown error"}`
    );
    process.exit(1);
  }

  const items = data.results?.result || [];

  if (items.length === 0) {
    console.log("No results found.");
    process.exit(0);
  }

  if (args.json) {
    console.log(JSON.stringify(items, null, 2));
    process.exit(0);
  }

  console.log(formatResults(items));

  if (args.content) {
    console.log("--- Fetching page content ---\n");
    for (let i = 0; i < items.length; i++) {
      const item = items[i];
      console.log(`### ${i + 1}. ${item.title || "(no title)"}`);
      console.log(`URL: ${item.url}\n`);
      const md = await fetchContent(item.url);
      console.log(md);
      console.log("\n---\n");
    }
  }
}

main();
```

