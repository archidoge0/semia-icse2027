# Serper Google Search Plugin

Native Clawdbot plugin for Google Search via [Serper.dev](https://serper.dev) API. Returns real Google results — organic links, knowledge graph, news, and "People Also Ask" — as a single tool call.

## When to use

- You need **actual Google results** with links and snippets (not AI-synthesized answers)
- You want Google News articles on a topic
- You need knowledge graph data (quick facts, entity info)
- Complements AI search tools (Perplexity, Brave) with raw Google data

## Setup

1. Get a free API key at [serper.dev](https://serper.dev) (2,500 searches/month, no card required)
2. Set the environment variable in your Clawdbot config:

```json
{
  "env": {
    "vars": {
      "SERPER_API_KEY": "your-api-key-here"
    }
  }
}
```

Or configure directly in the plugin entry:

```json
{
  "plugins": {
    "entries": {
      "serper-search": {
        "enabled": true,
        "config": {
          "apiKey": "your-api-key-here",
          "defaultNumResults": 5
        }
      }
    }
  }
}
```

## Usage

The plugin registers a `serper_search` tool with three parameters:

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `query` | string | required | The search query |
| `num` | number | 5 | Number of results (1-100) |
| `searchType` | string | "search" | `"search"` for web, `"news"` for news |

### Web search

> Search for "best rust web frameworks 2026"

Returns organic results with title, link, snippet, and position, plus knowledge graph and related questions.

### News search

> Search news for "AI regulation Europe"

Returns news articles with title, link, snippet, date, and source.

## Plugin structure

```
serper-search/
  clawdbot.plugin.json   # Plugin manifest with configSchema
  package.json            # NPM package config
  index.ts                # Plugin implementation
  SKILL.md                # This file
```

## Key implementation details

- **Export**: `export default function register(api)` — not an object
- **Tool registration**: `api.registerTool(toolObject)` — direct, not callback
- **Return format**: `{ content: [{ type: "text", text: JSON.stringify(results) }] }`
- **Dependencies**: Symlink `@sinclair/typebox` from Clawdbot's own node_modules

## Author

Built by [@Samoppakiks](https://github.com/Samoppakiks) with Claude Code.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "samoppakiks",
  "slug": "serper-search",
  "displayName": "serper-search",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769958016789,
    "commit": "https://github.com/clawdbot/skills/commit/674201a44f4af3d6e4bd70689a16458ab155a4de"
  },
  "history": []
}
```

### clawdbot.plugin.json

```json
{
  "id": "serper-search",
  "name": "Serper Google Search",
  "description": "Google Search via Serper.dev API",
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "apiKey": {
        "type": "string",
        "description": "Serper.dev API key"
      },
      "defaultNumResults": {
        "type": "number",
        "description": "Default number of results to return"
      }
    }
  }
}
```

### index.ts

```typescript
import { Type } from "@sinclair/typebox";
import type { ClawdbotPluginApi } from "clawdbot/dist/plugins/types.js";

interface SerperSearchParams {
  query: string;
  num?: number;
  searchType?: "search" | "news";
}

async function callSerperApi(
  apiKey: string,
  query: string,
  num: number,
  searchType: "search" | "news"
): Promise<any> {
  const endpoint =
    searchType === "news"
      ? "https://google.serper.dev/news"
      : "https://google.serper.dev/search";

  const response = await fetch(endpoint, {
    method: "POST",
    headers: {
      "X-API-KEY": apiKey,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ q: query, num }),
  });

  if (!response.ok) {
    throw new Error(
      `Serper API error: ${response.status} ${response.statusText}`
    );
  }

  const data = await response.json();

  if (searchType === "news") {
    return {
      news: (data.news || []).map((item: any) => ({
        title: item.title,
        link: item.link,
        snippet: item.snippet,
        date: item.date,
        source: item.source,
      })),
    };
  }

  return {
    knowledgeGraph: data.knowledgeGraph || null,
    organic: (data.organic || []).map((item: any) => ({
      title: item.title,
      link: item.link,
      snippet: item.snippet,
      position: item.position,
    })),
    peopleAlsoAsk: (data.peopleAlsoAsk || []).map((item: any) => ({
      question: item.question,
      snippet: item.snippet,
    })),
  };
}

export default function register(api: ClawdbotPluginApi) {
  const pluginConfig = (api.pluginConfig ?? {}) as {
    apiKey?: string;
    defaultNumResults?: number;
  };

  const apiKey =
    pluginConfig.apiKey || process.env.SERPER_API_KEY || "";

  if (!apiKey) {
    console.warn("[serper-search] No API key. Set SERPER_API_KEY env var.");
    return;
  }

  const defaultNum = pluginConfig.defaultNumResults || 5;

  api.registerTool({
    name: "serper_search",
    description:
      "Search Google via Serper.dev API. Returns organic results, knowledge graph, and related questions.",
    parameters: Type.Object({
      query: Type.String({
        description: "The search query",
      }),
      num: Type.Optional(
        Type.Number({
          description: `Number of results (default: ${defaultNum})`,
          minimum: 1,
          maximum: 100,
        })
      ),
      searchType: Type.Optional(
        Type.Union(
          [Type.Literal("search"), Type.Literal("news")],
          {
            description: '"search" for web results (default), "news" for news',
          }
        )
      ),
    }),

    async execute(_id: string, params: SerperSearchParams) {
      const query = params.query?.trim();
      if (!query) throw new Error("Query is required");

      const num = params.num || defaultNum;
      const searchType = params.searchType || "search";

      const results = await callSerperApi(apiKey, query, num, searchType);
      return {
        content: [{ type: "text", text: JSON.stringify(results, null, 2) }],
      };
    },
  });
}
```

### package.json

```json
{
  "name": "@clawdbot/serper-search",
  "version": "1.0.0",
  "type": "module",
  "description": "Clawdbot plugin for Serper.dev Google Search",
  "clawdbot": {
    "extensions": ["./index.ts"]
  },
  "dependencies": {
    "@sinclair/typebox": "^0.32.0"
  },
  "peerDependencies": {
    "clawdbot": ">=2026.1.24"
  }
}
```

