---
name: exa-tool
description: Exa MCP integration for advanced search, research, and crawling.
homepage: https://exa.ai
metadata:
  {
    "openclaw": {
      "emoji": "🔍",
      "requires": { "env": ["EXA_API_KEY"] },
      "primaryEnv": "EXA_API_KEY",
      "bins": ["exa-search", "exa-web-search"]
    }
  }
---

# Exa MCP Tool

This skill provides access to Exa's powerful search and research capabilities through the Exa MCP server.

## Available Tools

### General Purpose
- `exa-search <tool> '{"json":"args"}'` - Generic wrapper for any Exa MCP tool

### Specialized Wrappers
- `exa-web-search '{"query":"...", "count":10, "freshness":"pw", ...}'` - Web search with optional filters

## Full Tool List (via exa-search)

All tools from the Exa MCP server are available:

| Tool | Description |
|------|-------------|
| `web_search_exa` | Search the web for any topic, get clean content |
| `web_search_advanced_exa` | Advanced search with filters (domains, dates, content options) |
| `get_code_context_exa` | Find code examples, documentation, programming solutions |
| `crawling_exa` | Get full content of a specific webpage from a known URL |
| `company_research_exa` | Research any company for business information and news |
| `people_search_exa` | Find people and their professional profiles |
| `deep_researcher_start` | Start an AI research agent that writes detailed reports |
| `deep_researcher_check` | Check status and get results from deep research task |

## Setup

1. Get your Exa API key from https://dashboard.exa.ai/api-keys

2. Set the environment variable:
   ```bash
   export EXA_API_KEY="your_exa_api_key_here"
   ```

   Or add to your shell profile (`~/.bashrc` or `~/.zshrc`):
   ```bash
   export EXA_API_KEY="your_exa_api_key_here"
   ```

   Or create a `.env` file in your workspace:
   ```bash
   echo "EXA_API_KEY=your_exa_api_key_here" > ~/.openclaw/workspace/.env
   source ~/.openclaw/workspace/.env
   ```

3. Restart OpenClaw to load the skill:
   ```bash
   openclaw gateway restart
   ```

## Usage Examples

### Basic Web Search
```bash
exa-web-search '{"query":"Step-3.5 Flash benchmarks"}'
```

### Advanced Search with Filters
```bash
exa-search web_search_advanced_exa '{
  "query": "OpenClaw AI",
  "count": 10,
  "freshness": "pw",
  "includeDomains": ["github.com", "docs.openclaw.ai"]
}'
```

### Code Search
```bash
exa-search get_code_context_exa '{
  "query": "OpenClaw agent implementation",
  "count": 5
}'
```

### Crawl Specific URL
```bash
exa-search crawling_exa '{
  "url": "https://docs.openclaw.ai/",
  "maxPages": 10
}'
```

### Company Research
```bash
exa-search company_research_exa '{
  "company": "OpenClaw",
  "includeNews": true,
  "newsDays": 30
}'
```

### People Search
```bash
exa-search people_search_exa '{
  "query": "Phil openclaw creator",
  "count": 10
}'
```

### Deep Research (Two-Step)
```bash
# Start research
TASK_ID=$(exa-search deep_researcher_start '{
  "query": "Current state of AI agents in 2026",
  "maxSources": 20
}' | jq -r '.taskId')

# Check status (poll until complete)
while true; do
  exa-search deep_researcher_check '{"taskId":"'"$TASK_ID"'"}'
  sleep 5
done
```

## Output Format

All tools return JSON with the Exa MCP response structure. The actual content is in the `result` field, which varies by tool but typically includes:

- `content`: Array of result items with `title`, `url`, `text` (snippet)
- Sometimes additional metadata like `cost`, `duration`, `sources`

Example web search output:
```json
{
  "content": [
    {
      "title": "Step 3.5 Flash - MathArena",
      "url": "https://matharena.ai/models/stepfun_3_5_flash",
      "text": "Step 3.5 Flash benchmarks and performance metrics..."
    }
  ]
}
```

## Using in OpenClaw Agents

Agents can use these tools directly:

```javascript
// In an agent session
/exec exa-search web_search_exa '{"query":"latest news"}'

// Or via API
{
  "sessionTarget": "isolated",
  "payload": {
    "kind": "agentTurn",
    "message": "Search for recent AI developments using exa-search"
  }
}
```

## Notes

- Rate limits apply based on your Exa plan
- The MCP server uses Server-Sent Events (SSE) streaming; the wrapper handles this
- All tools accept various optional parameters; see Exa docs for full schema
- Errors are returned with proper exit codes and messages to stderr

## Troubleshooting

**"EXA_API_KEY not set"**
- Ensure the environment variable is exported in the same session where OpenClaw runs
- If using systemd/systemctl, set the key in the service file or `/etc/environment`

**"406 Not Acceptable"**
- The tool already sets the correct Accept header; this shouldn't occur in the wrapper

**Empty or no results**
- Verify your API key has credits/quota
- Check the Exa dashboard: https://dashboard.exa.ai

## References

- Exa MCP Docs: https://exa.ai/docs/reference/exa-mcp
- MCP Server: https://mcp.exa.ai/mcp
- API Keys: https://dashboard.exa.ai/api-keys

## [Additional Markdown]

### README.md

# OpenClaw Exa MCP Skill 🔍

[OpenClaw](https://github.com/openclaw/openclaw) skill for Exa MCP integration — advanced web search, code context, company research, and more.

## 🌐 Live Demo

**Documentation Site:** https://claireaicodes.github.io/openclaw-skill-exa-tool/

---

## Features

- ✅ **8 Exa MCP tools** in one unified interface
- ✅ **SSE streaming** handled automatically
- ✅ **Clean JSON output** for easy parsing
- ✅ **Agent-ready** — call from any OpenClaw agent
- ✅ **Secure** — API key managed via OpenClaw config

## Quick Start

### 1. Prerequisites

- OpenClaw 2026.2.9+
- Exa API key from [dashboard.exa.ai/api-keys](https://dashboard.exa.ai/api-keys)

### 2. Installation

Copy the `exa-tool` directory to your OpenClaw skills path:

```bash
# If using global node_modules (default)
cp -r exa-tool /path/to/openclaw/skills/
```

Or as a symlink:

```bash
ln -s /path/to/exa-tool /path/to/openclaw/skills/exa-tool
```

### 3. Configuration

Add to your `openclaw.json` config:

```json
{
  "skills": {
    "entries": {
      "exa-tool": {
        "apiKey": "your_exa_api_key_here"
      }
    }
  }
}
```

Then restart OpenClaw:

```bash
openclaw gateway restart
```

### 4. Usage

#### Basic Web Search

```bash
exec exa-search web_search_exa '{"query":"Step-3.5 Flash benchmarks"}'
```

Or use the simplified wrapper:

```bash
exec exa-web-search '{"query":"AI agents 2026"}'
```

#### Company Research

```bash
exec exa-search company_research_exa '{"companyName":"OpenAI"}'
```

#### Code Search

```bash
exec exa-search get_code_context_exa '{"query":"OpenClaw agent implementation"}'
```

#### Advanced Search

```bash
exec exa-search web_search_advanced_exa '{
  "query": "OpenClaw AI",
  "count": 10,
  "freshness": "pw",
  "includeDomains": ["github.com", "docs.openclaw.ai"]
}'
```

## Available Tools

| Tool | Description |
|------|-------------|
| `web_search_exa` | Basic web search with clean content |
| `web_search_advanced_exa` | Advanced filters: domains, dates, text includes/excludes |
| `get_code_context_exa` | Search code examples, docs, StackOverflow |
| `crawling_exa` | Crawl a specific URL to get full content |
| `company_research_exa` | Research companies: info, news, financials |
| `people_search_exa` | Find professional profiles |
| `deep_researcher_start` | Start AI research agent for detailed reports |
| `deep_researcher_check` | Check status of deep research task |

## Output Format

All tools return JSON with the Exa MCP response structure:

```json
{
  "content": [
    {
      "title": "Result Title",
      "url": "https://example.com/page",
      "text": "Snippet with relevant information..."
    }
  ]
}
```

Some tools (like `company_research_exa`) include additional structured data.

## Using in Agents

Agents can invoke these tools naturally:

```
/exec exa-search web_search_exa '{"query":"latest AI news"}'
```

Or through agent prompts:

> "Search for recent developments in AI agents and summarize."

The agent will automatically use the exa-search tool if it's in its allowed tools.

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `EXA_API_KEY` | Yes | Your Exa API key from dashboard.exa.ai |

The key is injected by OpenClaw from the config, so agents don't need to handle credentials.

## Troubleshooting

### "EXA_API_KEY not set"
- Verify the key is in your `openclaw.json` under `skills.entries.exa-tool.apiKey`
- Restart the gateway after config changes

### No results returned
- Check your API key has available credits at https://dashboard.exa.ai
- Verify your query parameters match the tool's expected schema
- Some tools require specific parameters (e.g., `companyName` for company_research_exa)

### 406 Not Acceptable
Should not occur with this wrapper — it sets proper headers. If seen, check your OpenClaw version.

## Development

The skill consists of two binaries:

- `exa-search` — Generic wrapper for all 8 tools
- `exa-web-search` — Simplified wrapper for web search only

Both handle SSE streaming and error reporting consistently.

## References

- [Exa MCP Documentation](https://exa.ai/docs/reference/exa-mcp)
- [OpenClaw Skills Guide](https://docs.openclaw.ai/skills/)
- [OpenClaw GitHub](https://github.com/openclaw/openclaw)

## License

MIT — see [LICENSE](LICENSE) for details.

---

**Made with ❤️ for OpenClaw agents**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "claireaicodes",
  "slug": "exa-tool",
  "displayName": "Exa Tool",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771390661952,
    "commit": "https://github.com/openclaw/skills/commit/eab711b02a971edadf7a635c76f7de46bfd291cb"
  },
  "history": []
}
```

### bin/exa-web-search.mjs

```
#!/usr/bin/env node
/**
 * Exa Web Search - Simple wrapper for web_search_exa
 *
 * Usage: exa-web-search '{"query":"...", "count":10, "freshness":"pw"}'
 */

import https from 'https';

async function main() {
  const argsString = process.argv[2];

  if (!argsString) {
    console.error('Usage: exa-web-search \'{"query":"...", "count":10, "freshness":"pw"}\'');
    process.exit(1);
  }

  let args;
  try {
    args = JSON.parse(argsString);
  } catch (e) {
    console.error('ERROR: Invalid JSON:', e.message);
    process.exit(1);
  }

  const token = process.env.EXA_API_KEY;
  if (!token) {
    console.error('ERROR: EXA_API_KEY environment variable not set');
    process.exit(1);
  }

  const payload = {
    jsonrpc: '2.0',
    method: 'tools/call',
    params: {
      name: 'web_search_exa',
      arguments: args
    },
    id: Date.now()
  };

  const options = {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${token}`,
      'Accept': 'application/json, text/event-stream'
    }
  };

  const results = [];

  const req = https.request('https://mcp.exa.ai/mcp', options, (res) => {
    let buffer = '';
    res.on('data', (chunk) => {
      buffer += chunk.toString();
      const lines = buffer.split('\n');
      buffer = lines.pop();

      for (const line of lines) {
        if (line.startsWith('data:')) {
          const data = line.slice(5).trim();
          if (data === '[DONE]') continue;
          try {
            const parsed = JSON.parse(data);
            results.push(parsed);
          } catch (e) {}
        }
      }
    });

    res.on('end', () => {
      let finalResult = null;
      for (let i = results.length - 1; i >= 0; i--) {
        if (results[i].result) {
          finalResult = results[i];
          break;
        }
        if (results[i].error) {
          console.error(JSON.stringify(results[i].error, null, 2));
          process.exit(1);
        }
      }

      if (finalResult && finalResult.result) {
        console.log(JSON.stringify(finalResult.result, null, 2));
        process.exit(0);
      } else {
        console.error('ERROR: No result in response');
        process.exit(1);
      }
    });
  });

  req.on('error', (e) => {
    console.error('ERROR:', e.message);
    process.exit(1);
  });

  req.write(JSON.stringify(payload));
  req.end();
}

main();
```

### package.json

```json
{
  "name": "openclaw-skill-exa-tool",
  "version": "1.0.0",
  "description": "OpenClaw skill for Exa MCP integration — advanced web search, research, crawling",
  "main": "bin/exa-search",
  "bin": {
    "exa-search": "./bin/exa-search",
    "exa-web-search": "./bin/exa-web-search"
  },
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": [
    "openclaw",
    "skill",
    "exa",
    "mcp",
    "search",
    "research",
    "web-search",
    "ai"
  ],
  "author": "Claire (OpenClaw Agent)",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/ClaireAICodes/openclaw-skill-exa-tool.git"
  },
  "engines": {
    "node": ">=18.0.0"
  },
  "dependencies": {},
  "devDependencies": {},
  "peerDependencies": {},
  "openclaw": {
    "skill": true,
    "requiresEnv": ["EXA_API_KEY"]
  }
}
```

