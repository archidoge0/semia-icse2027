---
name: brave-api-search
description: Real-time web search and AI-powered answers using the official Brave Search API. Use for searching documentation, facts, current events, or any web content. Supports AI grounded answers with citations. Requires BRAVE_SEARCH_API_KEY and BRAVE_ANSWERS_API_KEY.
license: MIT
metadata:
  author: Broedkrummen
  version: 2.1.1
---

# Brave API Search

Real-time web search and AI-powered answers using the official Brave Search API. Two tools:
- `brave_search` — web results with titles, URLs, descriptions, optional AI summary
- `brave_answers` — AI-grounded answers with inline citations powered by live web search

## Setup

Set your Brave API keys in a local `.env` file (recommended):

```bash
# .env (do not commit)
BRAVE_SEARCH_API_KEY=your_key_here
BRAVE_ANSWERS_API_KEY=your_key_here
```

Or export them in your shell session if needed.

Get your keys at: https://api-dashboard.search.brave.com

Both keys can be the same if your plan supports both Search and AI Answers endpoints.

> Note: This skill explicitly requires `BRAVE_SEARCH_API_KEY` and `BRAVE_ANSWERS_API_KEY`. It does **not** use a generic `BRAVE_API_KEY` fallback.

## When to Use This Skill

**Use `brave_search` when:**
- Searching for current information, news, or recent events
- Looking up documentation or technical references
- Need ranked results with URLs to follow up on
- Want an AI summary of search results

**Use `brave_answers` when:**
- Need a synthesized answer with cited sources
- Researching topics that benefit from multiple sources
- Want AI-grounded responses with inline citations
- Deep research mode needed (multi-search)

**Don't use this skill for:**
- Questions already answered from context or memory
- Tasks that don't require external information

## Tools

### brave_search

Web search returning ranked results with titles, URLs, and descriptions.

```
brave_search(query="latest Node.js release", count=5)
brave_search(query="TypeScript generics", extra_snippets=true)
brave_search(query="current weather Copenhagen", freshness="pd")
brave_search(query="React Server Components", summary=true)
```

**Parameters:**
- `query` (required) — Search query, supports operators: `site:`, `"exact phrase"`, `-exclude`
- `count` — Results to return (1-20, default: 10)
- `country` — 2-letter country code (default: `us`)
- `freshness` — Date filter: `pd` (24h), `pw` (7 days), `pm` (31 days), `py` (1 year)
- `extra_snippets` — Include up to 5 extra text excerpts per result (default: false)
- `summary` — Fetch Brave AI summarizer result (default: false)

**Returns:** Formatted list of results with title, URL, description, and optional AI summary.

### brave_answers

AI-powered answers grounded in live web search with inline citations.

```
brave_answers(query="How does React Server Components work?")
brave_answers(query="Compare Postgres vs MySQL for OLAP", enable_research=true)
brave_answers(query="Latest Python release notes", enable_citations=true)
```

**Parameters:**
- `query` (required) — Question or topic to research
- `enable_citations` — Include inline source citations (default: true)
- `enable_research` — Multi-search deep research mode (default: false)
- `country` — Target country for search context (default: `us`)

**Returns:** AI answer with cited sources extracted from the response, plus token usage.

## Pricing & Limits

Brave pricing is credit-based and can change. Do **not** assume a fixed free request count.

Current public guidance (verify in Brave dashboard/docs before production use):
- Monthly trial credits may be offered (e.g. `$5 in monthly credits`)
- Search and Answers consume credits differently
- Answers may also include token-based costs
- QPS limits depend on your plan tier

Always check your live limits and usage in:
- https://api-dashboard.search.brave.com
- https://brave.com/search/api/

## Security & Packaging Notes

- This skill only calls Brave official endpoints under `https://api.search.brave.com/res/v1`.
- It requires exactly two env vars: `BRAVE_SEARCH_API_KEY` and `BRAVE_ANSWERS_API_KEY` (keep them in `.env`, not inline in commands/chats).
- It does not request persistent/system privileges and does not modify system config.
- It is source-file based (two local Node scripts), with no external install/download step.

## API vs Web Scraping

This skill uses the **official Brave Search API** — not web scraping. Benefits:
- Reliable, structured JSON responses
- Rate limit headers and proper error messages
- Access to AI summarizer and AI answers endpoints
- Terms of service compliant

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "broedkrummen",
  "slug": "brave-api-search",
  "displayName": "Brave Api Search",
  "latest": {
    "version": "2.1.2",
    "publishedAt": 1772040844605,
    "commit": "https://github.com/openclaw/skills/commit/b13940c103a6c24ae86f0107aacd1cff7a81ccdc"
  },
  "history": [
    {
      "version": "2.1.1",
      "publishedAt": 1771516007126,
      "commit": "https://github.com/openclaw/skills/commit/aad43f25e3cb75a6b303069b5010209b8a3e68c2"
    },
    {
      "version": "2.0.0",
      "publishedAt": 1771515065697,
      "commit": "https://github.com/openclaw/skills/commit/98e60156da9f236216b1b779bf53611949d8544f"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770974181710,
      "commit": "https://github.com/openclaw/skills/commit/5f598711e92cc6231b14c23a40ab79bf51c98e94"
    }
  ]
}
```

### brave_answers.js

```javascript
#!/usr/bin/env node
// Brave AI Answers - uses Brave AI Grounding (chat/completions) endpoint
// Requires: BRAVE_ANSWERS_API_KEY env var

const BASE_URL = 'https://api.search.brave.com/res/v1';

function parseArgs(argv) {
  const args = {};
  for (let i = 2; i < argv.length; i++) {
    if (argv[i].startsWith('--')) {
      const key = argv[i].slice(2);
      const val = argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[++i] : 'true';
      args[key] = val;
    }
  }
  return args;
}

// Parse <citation>...</citation> tags and extract sources
function parseCitations(text) {
  const sources = [];
  const seen = new Set();

  // Extract citation blocks
  const citationRegex = /<citation>([\s\S]*?)<\/citation>/g;
  let match;
  while ((match = citationRegex.exec(text)) !== null) {
    try {
      const citation = JSON.parse(match[1]);
      if (citation.url && !seen.has(citation.url)) {
        seen.add(citation.url);
        sources.push({ url: citation.url, title: citation.title || citation.url, snippet: citation.snippet || '' });
      }
    } catch {
      // ignore malformed citation
    }
  }

  // Strip all XML-like tags from the answer text
  const cleanText = text
    .replace(/<citation>[\s\S]*?<\/citation>/g, '')
    .replace(/<[^>]+>/g, '')
    .replace(/\n{3,}/g, '\n\n')
    .trim();

  return { cleanText, sources };
}

async function braveAnswers(query, country, enableCitations, enableResearch) {
  const apiKey = process.env.BRAVE_ANSWERS_API_KEY;
  if (!apiKey) {
    console.error('Error: BRAVE_ANSWERS_API_KEY environment variable not set.');
    console.error('Get your key at: https://api-dashboard.search.brave.com');
    process.exit(1);
  }

  const body = {
    model: 'brave',
    messages: [{ role: 'user', content: query }],
    stream: false,
    extra_body: {
      country,
      language: 'en',
      enable_citations: enableCitations,
      enable_research: enableResearch,
    },
  };

  const res = await fetch(`${BASE_URL}/chat/completions`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Accept': 'application/json',
      'X-Subscription-Token': apiKey,
    },
    body: JSON.stringify(body),
  });

  if (!res.ok) {
    const errBody = await res.text();
    console.error(`Brave Answers API error ${res.status}: ${errBody}`);
    process.exit(1);
  }

  return res.json();
}

function formatAnswer(data, query) {
  const content = data.choices?.[0]?.message?.content || '';
  if (!content) return 'No answer returned.';

  const { cleanText, sources } = parseCitations(content);
  const lines = [];

  lines.push(`**Query:** ${query}\n`);
  lines.push(cleanText);

  if (sources.length > 0) {
    lines.push('\n**Sources:**');
    sources.forEach((s, i) => {
      lines.push(`${i + 1}. [${s.title}](${s.url})`);
      if (s.snippet) lines.push(`   > ${s.snippet}`);
    });
  }

  // Usage info
  const usage = data.usage;
  if (usage) {
    lines.push(`\n*Tokens: ${usage.total_tokens} (prompt: ${usage.prompt_tokens}, completion: ${usage.completion_tokens})*`);
  }

  return lines.join('\n');
}

async function main() {
  const args = parseArgs(process.argv);

  const query = args.query;
  if (!query) {
    console.error('Usage: brave_answers.js --query "your question" [--country us] [--enable-citations true] [--enable-research false]');
    process.exit(1);
  }

  const country = args.country || 'us';
  const enableCitations = args['enable-citations'] !== 'false';
  const enableResearch = args['enable-research'] === 'true';

  const data = await braveAnswers(query, country, enableCitations, enableResearch);
  console.log(formatAnswer(data, query));
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

### brave_search.js

```javascript
#!/usr/bin/env node
// Brave Web Search - uses Brave Search API web/search endpoint
// Requires: BRAVE_SEARCH_API_KEY env var

const BASE_URL = 'https://api.search.brave.com/res/v1';
const VALID_FRESHNESS = new Set(['pd', 'pw', 'pm', 'py']);

function parseArgs(argv) {
  const args = {};
  for (let i = 2; i < argv.length; i++) {
    if (argv[i].startsWith('--')) {
      const key = argv[i].slice(2);
      const val = argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[++i] : 'true';
      args[key] = val;
    }
  }
  return args;
}

async function braveGet(path, params) {
  const apiKey = process.env.BRAVE_SEARCH_API_KEY;
  if (!apiKey) {
    console.error('Error: BRAVE_SEARCH_API_KEY environment variable not set.');
    console.error('Get your key at: https://api-dashboard.search.brave.com');
    process.exit(1);
  }

  const url = new URL(`${BASE_URL}${path}`);
  for (const [k, v] of Object.entries(params)) {
    if (v !== '' && v !== undefined && v !== null) url.searchParams.set(k, v);
  }

  const res = await fetch(url.toString(), {
    headers: {
      'Accept': 'application/json',
      'Accept-Encoding': 'gzip',
      'X-Subscription-Token': apiKey,
    },
  });

  if (!res.ok) {
    const body = await res.text();
    console.error(`Brave API error ${res.status}: ${body}`);
    process.exit(1);
  }

  return res.json();
}

function formatResults(data, extraSnippets) {
  const results = data.web?.results || [];
  if (results.length === 0) {
    return 'No results found.';
  }

  const lines = [`Found ${results.length} result(s) for: ${data.query?.original || ''}\n`];

  for (let i = 0; i < results.length; i++) {
    const r = results[i];
    lines.push(`${i + 1}. **${r.title}**`);
    lines.push(`   URL: ${r.url}`);
    if (r.description) lines.push(`   ${r.description}`);
    if (extraSnippets && r.extra_snippets?.length) {
      lines.push('   Additional context:');
      for (const s of r.extra_snippets) {
        lines.push(`   - ${s}`);
      }
    }
    lines.push('');
  }

  return lines.join('\n');
}

function formatSummary(data) {
  if (!data || data.status === 'failed') return null;
  const lines = [];
  if (data.title) lines.push(`## ${data.title}\n`);
  if (data.summary?.length) {
    const text = data.summary.map(s => s.data || '').join('');
    lines.push(text);
  }
  if (data.enrichments?.raw) lines.push(`\n${data.enrichments.raw}`);
  if (data.followups?.length) {
    lines.push('\n**Related questions:**');
    for (const q of data.followups) lines.push(`- ${q}`);
  }
  return lines.join('\n');
}

async function main() {
  const args = parseArgs(process.argv);

  const query = args.query;
  if (!query) {
    console.error('Usage: brave_search.js --query "search terms" [--count 10] [--country us] [--freshness pd] [--extra-snippets true] [--summary true]');
    process.exit(1);
  }

  const count = Math.min(20, Math.max(1, parseInt(args.count) || 10));
  const country = args.country || 'us';
  const freshness = VALID_FRESHNESS.has(args.freshness) ? args.freshness : undefined;
  const extraSnippets = args['extra-snippets'] === 'true';
  const wantSummary = args.summary === 'true';

  const params = {
    q: query,
    count,
    country,
    freshness,
    extra_snippets: extraSnippets ? '1' : undefined,
    summary: wantSummary ? '1' : undefined,
  };

  const data = await braveGet('/web/search', params);
  console.log(formatResults(data, extraSnippets));

  if (wantSummary && data.summarizer?.key) {
    const summaryData = await braveGet('/summarizer/search', {
      key: data.summarizer.key,
      inline_references: 'true',
    });
    const summary = formatSummary(summaryData);
    if (summary) {
      console.log('\n---\n**AI Summary:**\n');
      console.log(summary);
    }
  }
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

### skill.json

```json
{
  "name": "brave-search-skill",
  "version": "2.1.1",
  "description": "Real-time web search and AI-powered answers using the Brave Search API. Requires BRAVE_SEARCH_API_KEY and BRAVE_ANSWERS_API_KEY environment variables.",
  "author": "Broedkrummen",
  "requiredEnv": [
    "BRAVE_SEARCH_API_KEY",
    "BRAVE_ANSWERS_API_KEY"
  ],
  "tools": [
    {
      "name": "brave_search",
      "description": "Search the web using Brave Search API. Returns ranked results with titles, URLs, and descriptions. Optionally fetches an AI summary of results.",
      "command": "node {{workspace}}/brave_search.js --query \"{{query}}\" --count {{count|10}} --country {{country|us}} --freshness {{freshness|}} --extra-snippets {{extra_snippets|false}} --summary {{summary|false}}",
      "args": {
        "query": {
          "type": "string",
          "description": "Search query. Supports operators: site:, \"exact phrase\", -exclude",
          "required": true
        },
        "count": {
          "type": "number",
          "description": "Number of results to return (1-20)",
          "default": 10
        },
        "country": {
          "type": "string",
          "description": "2-letter country code for geographic targeting (e.g. us, gb, de)",
          "default": "us"
        },
        "freshness": {
          "type": "string",
          "description": "Date filter: pd (24h), pw (7 days), pm (31 days), py (1 year)",
          "enum": ["pd", "pw", "pm", "py"]
        },
        "extra_snippets": {
          "type": "boolean",
          "description": "Include up to 5 extra text excerpts per result",
          "default": false
        },
        "summary": {
          "type": "boolean",
          "description": "Fetch AI summarizer result for the search query",
          "default": false
        }
      }
    },
    {
      "name": "brave_answers",
      "description": "Get AI-powered answers grounded in live Brave web search with inline citations. Use for research questions that benefit from multiple sources.",
      "command": "node {{workspace}}/brave_answers.js --query \"{{query}}\" --country {{country|us}} --enable-citations {{enable_citations|true}} --enable-research {{enable_research|false}}",
      "args": {
        "query": {
          "type": "string",
          "description": "Question or research topic to answer",
          "required": true
        },
        "country": {
          "type": "string",
          "description": "2-letter country code for search context",
          "default": "us"
        },
        "enable_citations": {
          "type": "boolean",
          "description": "Include inline source citations in the answer",
          "default": true
        },
        "enable_research": {
          "type": "boolean",
          "description": "Enable deep multi-search research mode (uses more quota)",
          "default": false
        }
      }
    }
  ]
}
```

