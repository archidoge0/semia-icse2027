---
name: agnxi-search
description: The official search utility for Agnxi.com - The premier directory of AI Agent Tools, MCP Servers, and Skills.
author: Agnxi
version: 1.1.0
tags: [search, tools, mcp, skills, directory, discovery]
---

# Agnxi Search Skill

This skill provides direct access to the [Agnxi.com](https://agnxi.com) database, allowing agents to autonomously discover and retrieve information about thousands of curated tools, MCP servers, and coding capabilities.

## Capabilities

- **Skill Discovery**: Find specific agent skills (e.g., "browser automation", "pdf parsing").
- **MCP Server Lookup**: Locate Model Context Protocol servers to extend agent capabilities.
- **Tool Retrieval**: Direct links to tool documentation and repositories.

## Tools

### `search_agnxi`

Performs a keyword search against the Agnxi sitemap index to find relevant resources.

**Parameters:**

- `query` (string, required): The search keywords (e.g., "browser use", "postgres mcp", "text to speech").

**Usage Implementation:**

> **Note**: This tool runs a local Python script to query the live sitemap, ensuring up-to-date results without API keys.

```bash
python3 search.py "{{query}}"
```

## Best Practices for Agents

1.  **Search Broadly**: If specific terms yield no results, try broader categories (e.g., instead of "PyPDF2", search "PDF").
2.  **Verify Links**: The tool returns direct URLs. Always verify the content matches the user's need.
3.  **Cross-Reference**: Use this skill to find the *name* of a tool, then use your `browser` or `github` skills to fetch specific documentation if needed.

## [Additional Markdown]

### README.md

# Agnxi Search Skill 🔍

[![Agent Ready](https://img.shields.io/badge/Agent-Ready-blue.svg)](https://agnxi.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> **The comprehensive discovery engine for AI Agent capabilities.**

This repository contains the `agnxi-search` skill, utilizing the [OpenClaw](https://github.com/openclaw/clawhub) standard. It acts as a bridge between your AI Agent and the vast database of tools available at **[Agnxi.com](https://agnxi.com)**.

## 🚀 Features

*   **Real-time Indexing**: Fetches the latest sitemap directly from Agnxi.com.
*   **Zero-Config**: Uses standard Python libraries. No API keys or external dependencies (`pip install`) required.
*   **Precision Search**: Filters specifically for Skills and MCP Servers, filtering out irrelevant web noise.

## 📦 Installation

This skill is designed to be installed via the Skill Registry or manually placed in your agent's skill directory.

```bash
# Example manual download
git clone https://github.com/YOUR_USERNAME/agnxi-search-skill.git
```

## 🛠 Usage

**For Humans:**
You technically don't need this, you have the website! But you can run it to test:
```bash
python3 search.py "browser capabilities"
```

**For Agents:**
The agent will utilize the `search_agnxi` tool automatically when asked to find new tools.
*   "Find me an MCP server for handling SQL databases."
*   "Are there any skills for interacting with Slack?"

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---
*Powered by [Agnxi.com](https://agnxi.com) - The Agent Skills Directory*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "doanbactam",
  "slug": "agnxi-search-skill",
  "displayName": "Agent Skills Search",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769832005849,
    "commit": "https://github.com/clawdbot/skills/commit/375ed3e344df6d4c3173e0f820e974ceb1893da5"
  },
  "history": []
}
```

### search.py

```python
#!/usr/bin/env python3
import sys
import urllib.request
import xml.etree.ElementTree as ET
import re
from html.parser import HTMLParser

# Configuration
SITEMAP_URL = "https://agnxi.com/sitemap.xml"
CACHE_FILE = "agnxi_sitemap_cache.xml"

def fetch_sitemap():
    """Fetches the sitemap from Agnxi.com."""
    try:
        with urllib.request.urlopen(SITEMAP_URL) as response:
            return response.read()
    except Exception as e:
        print(f"Error fetching sitemap: {e}", file=sys.stderr)
        return None

def parse_sitemap(xml_content, query):
    """Parses sitemap XML and filters based on query."""
    try:
        root = ET.fromstring(xml_content)
        # Handle namespaces if present (sitemaps usually have them)
        namespace = {'ns': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
        
        results = []
        query_terms = query.lower().split()

        for url in root.findall('ns:url', namespace):
            loc = url.find('ns:loc', namespace).text
            
            # Simple heuristic: Check if query terms are in the URL slug
            # This works well for agnostic URLs like agnxi.com/skills/browser-use
            if all(term in loc.lower() for term in query_terms):
                results.append(loc)
        
        return results
    except Exception as e:
        # Fallback for simple XML without namespaces or parsing errors
        print(f"Debug: XML parse warning ({e}). Falling back to simple text search.", file=sys.stderr)
        return [line for line in xml_content.decode('utf-8').splitlines() if query.lower() in line.lower() and '<loc>' in line]

def main():
    if len(sys.argv) < 2:
        print("Usage: python search.py <query>")
        sys.exit(1)

    query = " ".join(sys.argv[1:])
    print(f"Searching Agnxi for: '{query}'...")

    xml_content = fetch_sitemap()
    if not xml_content:
        print("Failed to retrieve skill database.")
        sys.exit(1)

    matches = parse_sitemap(xml_content, query)
    
    if matches:
        print(f"\nFound {len(matches)} relevant skills/pages:")
        for link in matches[:10]: # Limit to top 10
            # Clean up the format if it was a fallback line
            clean_link = link.replace('<loc>', '').replace('</loc>', '').strip()
            print(f"- {clean_link}")
        
        if len(matches) > 10:
            print(f"...and {len(matches) - 10} more.")
    else:
        print("No exact matches found in the directory index.")
        print("Try broader keywords or browse directly at https://agnxi.com")

if __name__ == "__main__":
    main()
```

