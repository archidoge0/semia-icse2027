---
name: context7
description: Context7 MCP - Intelligent documentation search and context for any library
metadata:
  version: 1.0.3
  tags: ["documentation", "search", "context", "mcp", "llm"]
  clawdbot:
    requires:
      bins: ["node"]
      npm: true
    install:
      - id: "skill-install"
        kind: "skill"
        source: "clawdhub"
        slug: "context7"
        label: "Install Context7 skill"
---

# Context7 MCP

Context7 provides intelligent documentation search and context for any library, powered by LLMs.

## Setup

1. Copy `.env.example` to `.env` and add your Context7 API key:
   ```bash
   cp .env.example .env
   ```

   Add your API key to `.env`:
   ```
   CONTEXT7_API_KEY=your-api-key-here
   ```

   Get your key from [context7.com/dashboard](https://context7.com/dashboard)

2. Install dependencies:
   ```bash
   npm install
   ```

## Usage

Context7 provides two main commands:

### Search Command

Search for libraries by name with intelligent LLM-powered ranking:

```bash
npx tsx query.ts search <library_name> <query>

# Examples:
npx tsx query.ts search "nextjs" "setup ssr"
npx tsx query.ts search "react" "useEffect cleanup"
npx tsx query.ts search "better-auth" "authentication flow"
```

This calls the Context7 Search API:
```
GET https://context7.com/api/v2/libs/search?libraryName=<name>&query=<query>
```

**Response includes:**
- id: Library ID (e.g., `/vercel/next.js`)
- name: Display name
- trustScore: Source reputation (0-100)
- benchmarkScore: Quality indicator (0-100)
- versions: Available version tags

### Context Command

Retrieve intelligent, LLM-reranked documentation context:

```bash
npx tsx query.ts context <owner/repo> <query>

# Examples:
npx tsx query.ts context "vercel/next.js" "setup ssr"
npx tsx query.ts context "facebook/react" "useState hook"
```

This calls the Context7 Context API:
```
GET https://context7.com/api/v2/context?libraryId=<repo>&query=<query>&type=txt
```

**Response includes:**
- title: Documentation section title
- content: Documentation text/snippet
- source: URL to source page

### Quick Reference

```bash
# Search for documentation
npx tsx query.ts search "library-name" "your search query"

# Get context from a specific repo
npx tsx query.ts context "owner/repo" "your question"
```

## Best Practices

Get the most out of the Context7 API with these best practices:

### Optimize Search Relevance

When using the `/libs/search` endpoint, always include the user's original question in the query parameter. This allows the API to use LLM-powered ranking to find the most relevant library for the specific task, rather than relying on a simple name match.

**Example:** If a user asks about SSR in Next.js, search with:
- `libraryName=nextjs`
- `query=setup+ssr`

This ensures the best ranking for the specific task.

### Use Specific Library IDs

For the fastest and most accurate results with the `/context` endpoint, provide the full libraryId (e.g., `/vercel/next.js`). If you already know the library the user is asking about, skipping the search step and calling the context endpoint directly reduces latency.

### Leverage Versioning

To ensure documentation accuracy for older or specific project requirements, include the version in the libraryId using the `/owner/repo/version` format. You can find available version tags in the response from the search endpoint.

### Choose the Right Response Type

Tailor the `/context` response to your needs using the `type` parameter:
- Use `type=json` when you need to programmatically handle titles, content snippets, and source URLs (ideal for UI display).
- Use `type=txt` when you want to pipe the documentation directly into an LLM prompt as plain text.

### Filter by Quality Scores

When programmatically selecting a library from search results, use the `trustScore` and `benchmarkScore` to prioritize high-quality, reputable documentation sources for your users.

### Find Navigation Pages

Find navigation and other pages in this documentation by fetching the `llms.txt` file at:
```
https://context7.com/docs/llms.txt
```

## API Reference

### Context7 REST API

**Search Endpoint:**
```
GET https://context7.com/api/v2/libs/search
  ?libraryName=<library_name>
  &query=<user_query>
```

**Context Endpoint:**
```
GET https://context7.com/api/v2/context
  ?libraryId=<owner/repo>
  &query=<user_query>
  &type=txt|json
```

## Troubleshooting

**No results found?**
- Check your API key is valid
- Verify the library name is correct (e.g., 'react' not 'React')

**Authentication errors?**
- Ensure CONTEXT7_API_KEY is set in `.env`
- Check your key hasn't expired at context7.com/dashboard

## License

MIT

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thesethrose",
  "slug": "context7",
  "displayName": "Context7 MCP",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1769015493568,
    "commit": "https://github.com/clawdbot/skills/commit/71041bf6feee97c4da3aa6c73c1865139fa154e6"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1768362931439,
      "commit": "https://github.com/clawdbot/skills/commit/a4717042ce11805690652622250f818684e67523"
    }
  ]
}
```

### package.json

```json
{
  "name": "context7-cli",
  "version": "1.0.0",
  "description": "Context7 MCP CLI for querying documentation",
  "type": "module",
  "scripts": {
    "query": "tsx query.ts",
    "read": "tsx read.ts",
    "explore": "tsx explore.ts"
  },
  "dependencies": {
    "mcp-client": "^1.13.1",
    "zod": "^3.22.4"
  },
  "devDependencies": {
    "@types/node": "^20.10.0",
    "tsx": "^4.6.0",
    "typescript": "^5.3.0"
  }
}
```

### query.ts

```typescript
#!/usr/bin/env tsx
/**
 * Context7 Query CLI
 *
 * Query Context7 API to search documentation and repository code.
 *
 * Usage:
 *   Search:   npx tsx query.ts search <repo_owner/repo_name> <search_query>
 *   Context:  npx tsx query.ts context <repo_owner/repo_name> <search_query>
 *
 * Examples:
 *   npx tsx query.ts search "better-auth/better-auth" "signIn social redirect callback"
 *   npx tsx query.ts context "facebook/react" "useState hook"
 */

import { readFileSync } from "fs";
import { join, dirname } from "path";
import { fileURLToPath } from "url";

// Load API key from .env file in the same directory as this script
const __dirname = dirname(fileURLToPath(import.meta.url));
const envPath = join(__dirname, ".env");
let API_KEY = process.env.CONTEXT7_API_KEY;

// Try to load from .env file if not in environment
if (!API_KEY) {
  try {
    const envContent = readFileSync(envPath, "utf-8");
    const match = envContent.match(/CONTEXT7_API_KEY=(.+)/);
    API_KEY = match?.[1]?.trim();
  } catch {
    // .env file doesn't exist, continue with null
  }
}

if (!API_KEY) {
  console.error("Error: CONTEXT7_API_KEY not found");
  console.error("Set it in environment or in .env file in this directory");
  process.exit(1);
}

const command = process.argv[2];
const repoName = process.argv[3];
const query = process.argv[4];

// Help text
if (!command || command === "--help" || command === "-h") {
  console.log(`
Context7 Query CLI

Usage:
  npx tsx query.ts <command> <repo_owner/repo_name> <search_query>

Commands:
  search   Search for libraries by name with intelligent LLM-powered ranking
  context  Retrieve intelligent, LLM-reranked documentation context

Examples:
  npx tsx query.ts search "nextjs" "setup ssr"
  npx tsx query.ts context "better-auth/better-auth" "signIn social redirect"

For more info: https://context7.com/docs
`);
  process.exit(0);
}

if (!repoName || !query) {
  console.error("Error: Missing arguments");
  console.error("Usage:");
  console.error("  Search:   npx tsx query.ts search <repo> <query>");
  console.error("  Context:  npx tsx query.ts context <repo> <query>");
  process.exit(1);
}

// Ensure repo name starts with /
const libraryId = repoName.startsWith("/") ? repoName : `/${repoName}`;

async function searchLibraries() {
  try {
    console.log(`Searching Context7 for libraries matching "${query}"...`);

    // Context7 Search API
    const url = new URL("https://context7.com/api/v2/libs/search");
    url.searchParams.set("libraryName", libraryId.split("/")[1] || "");
    url.searchParams.set("query", query);

    const response = await fetch(url.toString(), {
      headers: {
        "Authorization": `Bearer ${API_KEY}`,
      },
    });

    if (!response.ok) {
      const error = await response.text();
      console.error(`Context7 API error (${response.status}):`, error);
      process.exit(1);
    }

    const data = await response.json();
    
    console.log("\n=== Search Results ===\n");
    
    if (Array.isArray(data) && data.length > 0) {
      data.forEach((lib: any, i: number) => {
        console.log(`${i + 1}. ${lib.name || lib.id}`);
        console.log(`   Trust Score: ${lib.trustScore || "N/A"}`);
        console.log(`   Benchmark: ${lib.benchmarkScore || "N/A"}`);
        if (lib.versions) {
          console.log(`   Versions: ${lib.versions.slice(0, 5).join(", ")}${lib.versions.length > 5 ? "..." : ""}`);
        }
        console.log("");
      });
    } else {
      console.log("No results found.");
    }
  } catch (error: any) {
    console.error("Error searching Context7:", error.message);
    process.exit(1);
  }
}

async function getContext() {
  try {
    console.log(`Getting context for: "${query}" in ${libraryId}...`);

    // Context7 REST API
    const url = new URL("https://context7.com/api/v2/context");
    url.searchParams.set("libraryId", libraryId);
    url.searchParams.set("query", query);
    url.searchParams.set("type", "txt");

    const response = await fetch(url.toString(), {
      headers: {
        "Authorization": `Bearer ${API_KEY}`,
      },
    });

    if (!response.ok) {
      const error = await response.text();
      console.error(`Context7 API error (${response.status}):`, error);
      process.exit(1);
    }

    const text = await response.text();
    console.log("\n=== Context Results ===\n");
    console.log(text);
  } catch (error: any) {
    console.error("Error querying Context7:", error.message);
    process.exit(1);
  }
}

if (command === "search" || command === "s") {
  searchLibraries();
} else if (command === "context" || command === "c") {
  getContext();
} else {
  console.error(`Unknown command: ${command}`);
  console.error("Use 'search' or 'context'");
  process.exit(1);
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "esModuleInterop": true,
    "strict": true,
    "skipLibCheck": true,
    "outDir": "./dist",
    "rootDir": "."
  },
  "include": ["*.ts"],
  "exclude": ["node_modules"]
}
```

