---
name: tabstack-extractor
description: Extract structured data from websites using Tabstack API. Use when you need to scrape job listings, news articles, product pages, or any structured web content. Provides JSON schema-based extraction and clean markdown conversion. Requires TABSTACK_API_KEY environment variable.
---

# Tabstack Extractor

## Overview

This skill enables structured data extraction from websites using the Tabstack API. It's ideal for web scraping tasks where you need consistent, schema-based data extraction from job boards, news sites, product pages, or any structured content.

## Quick Start

### 1. Install Babashka (if needed)
```bash
# Option A: From GitHub (recommended for sharing)
curl -s https://raw.githubusercontent.com/babashka/babashka/master/install | bash

# Option B: From Nix
nix-shell -p babashka

# Option C: From Homebrew
brew install borkdude/brew/babashka
```

### 2. Set up API Key

**Option A: Environment variable (recommended)**
```bash
export TABSTACK_API_KEY="your_api_key_here"
```

**Option B: Configuration file**
```bash
mkdir -p ~/.config/tabstack
echo '{:api-key "your_api_key_here"}' > ~/.config/tabstack/config.edn
```

**Get an API key:** Sign up at [Tabstack Console](https://console.tabstack.ai/signup)

### 3. Test Connection
```bash
bb scripts/tabstack.clj test
```

### 4. Extract Markdown (Simple)
```bash
bb scripts/tabstack.clj markdown "https://example.com"
```

### 5. Extract JSON (Start Simple)
```bash
# Start with simple schema (fast, reliable)
bb scripts/tabstack.clj json "https://example.com" references/simple_article.json

# Try more complex schemas (may be slower)
bb scripts/tabstack.clj json "https://news.site" references/news_schema.json
```

### 6. Advanced Features
```bash
# Extract with retry logic (3 retries, 1s delay)
bb scripts/tabstack.clj json-retry "https://example.com" references/simple_article.json

# Extract with caching (24-hour cache)
bb scripts/tabstack.clj json-cache "https://example.com" references/simple_article.json

# Batch extract from URLs file
echo "https://example.com" > urls.txt
echo "https://example.org" >> urls.txt
bb scripts/tabstack.clj batch urls.txt references/simple_article.json
```

## Core Capabilities

### 1. Markdown Extraction
Extract clean, readable markdown from any webpage. Useful for content analysis, summarization, or archiving.

**When to use:** When you need the textual content of a page without the HTML clutter.

**Example use cases:**
- Extract article content for summarization
- Archive webpage content
- Analyze blog post content

### 2. JSON Schema Extraction
Extract structured data using JSON schemas. Define exactly what data you want and get it in a consistent format.

**When to use:** When scraping job listings, product pages, news articles, or any structured data.

**Example use cases:**
- Scrape job listings from BuiltIn/LinkedIn
- Extract product details from e-commerce sites
- Gather news articles with consistent metadata

### 3. Schema Templates
Pre-built schemas for common scraping tasks. See `references/` directory for templates.

**Available schemas:**
- Job listing schema (see `references/job_schema.json`)
- News article schema
- Product page schema
- Contact information schema

## Workflow: Job Scraping Example

Follow this workflow to scrape job listings:

1. **Identify target sites** - BuiltIn, LinkedIn, company career pages
2. **Choose or create schema** - Use `references/job_schema.json` or customize
3. **Test extraction** - Run a single page to verify schema works
4. **Scale up** - Process multiple URLs
5. **Store results** - Save to database or file

**Example job schema:**
```json
{
  "type": "object",
  "properties": {
    "title": {"type": "string"},
    "company": {"type": "string"},
    "location": {"type": "string"},
    "description": {"type": "string"},
    "salary": {"type": "string"},
    "apply_url": {"type": "string"},
    "posted_date": {"type": "string"},
    "requirements": {"type": "array", "items": {"type": "string"}}
  }
}
```

## Integration with Other Skills

### Combine with Web Search
1. Use `web_search` to find relevant URLs
2. Use Tabstack to extract structured data from those URLs
3. Store results in Datalevin (future skill)

### Combine with Browser Automation
1. Use `browser` tool to navigate complex sites
2. Extract page URLs
3. Use Tabstack for structured extraction

## Error Handling

Common issues and solutions:

1. **Authentication failed** - Check `TABSTACK_API_KEY` environment variable
2. **Invalid URL** - Ensure URL is accessible and correct
3. **Schema mismatch** - Adjust schema to match page structure
4. **Rate limiting** - Add delays between requests

## Resources

### scripts/
- `tabstack.clj` - **Main API wrapper in Babashka** (recommended, has retry logic, caching, batch processing)
- `tabstack_curl.sh` - Bash/curl fallback (simple, no dependencies)
- `tabstack_api.py` - Python API wrapper (requires requests module)

### references/
- `job_schema.json` - Template schema for job listings
- `api_reference.md` - Tabstack API documentation

## Best Practices

1. **Start small** - Test with single pages before scaling
2. **Respect robots.txt** - Check site scraping policies
3. **Add delays** - Avoid overwhelming target sites
4. **Validate schemas** - Test schemas on sample pages
5. **Handle errors gracefully** - Implement retry logic for failed requests

## Teaching Focus: How to Create Schemas

This skill is designed to teach agents how to use Tabstack API effectively. The key is learning to create appropriate JSON schemas for different websites.

### Learning Path
1. **Start Simple** - Use `references/simple_article.json` (4 basic fields)
2. **Test Extensively** - Try schemas on multiple page types
3. **Iterate** - Add fields based on what the page actually contains
4. **Optimize** - Remove unnecessary fields for speed

See [Schema Creation Guide](references/schema_guide.md) for detailed instructions and examples.

### Common Mistakes to Avoid
- **Over-complex schemas** - Start with 2-3 fields, not 20
- **Missing fields** - Don't require fields that don't exist on the page
- **No testing** - Always test with example.com first, then target sites
- **Ignoring timeouts** - Complex schemas take longer (45s timeout)

## Babashka Advantages

Using Babashka for this skill provides:

1. **Single binary** - Easy to share/install (GitHub releases, brew, nix)
2. **Fast startup** - No JVM warmup, ~50ms startup time
3. **Built-in HTTP client** - No external dependencies
4. **Clojure syntax** - Familiar to you (Wes), expressive
5. **Retry logic & caching** - Built into the skill
6. **Batch processing** - Parallel extraction for multiple URLs

## Example User Requests

**For this skill to trigger:**
- "Scrape job listings from Docker careers page"
- "Extract the main content from this article"
- "Get structured product data from this e-commerce page"
- "Pull all the news articles from this site"
- "Extract contact information from this company page"
- "Batch extract job listings from these 20 URLs"
- "Get cached results for this page (avoid API calls)"

## [Additional Markdown]

### references/api_reference.md

# Tabstack API Reference

## Base URL
```
https://api.tabstack.ai/v1
```

## Authentication
Bearer token authentication required:
```
Authorization: Bearer <your_api_key>
```

## Endpoints

### 1. Extract JSON
```
POST /extract/json
```
Extract structured data according to a provided JSON schema.

**Request body:**
```json
{
  "url": "https://example.com",
  "schema": {
    "type": "object",
    "properties": {
      "title": {"type": "string"},
      "content": {"type": "string"}
    }
  }
}
```

**Response:**
```json
{
  "title": "Example Page",
  "content": "Page content here..."
}
```

### 2. Extract Markdown
```
POST /extract/markdown
```
Fetches a URL and converts its HTML content to clean Markdown format.

**Request body:**
```json
{
  "url": "https://example.com"
}
```

**Response:**
Markdown text of the page content.

### 3. Generate JSON
```
POST /generate/json
```
Generate JSON from queries (research capabilities).

### 4. Automate
```
POST /automate
```
Browser automation capabilities.

### 5. Research
```
POST /research
```
Research capabilities.

## Response Codes

- **200** - OK
- **400** - Bad request - invalid input
- **401** - Unauthorized - Invalid or missing Bearer token
- **422** - Invalid URL or inaccessible resource
- **500** - Server error

## Rate Limits
Check Tabstack documentation for current rate limits. Default is typically 100 requests per minute.

## Best Practices

1. **Schema Design** - Create specific schemas for each site type
2. **Error Handling** - Implement retry logic for 422/500 errors
3. **Caching** - Cache results to avoid repeated requests
4. **Validation** - Validate extracted data matches schema expectations

### references/schema_guide.md

# Creating Custom Schemas for Tabstack

## Schema Basics

Tabstack uses JSON Schema to define what data to extract from web pages. Start simple, then add complexity.

## Simple Schema Template

```json
{
  "type": "object",
  "properties": {
    "title": {"type": "string"},
    "content": {"type": "string"},
    "url": {"type": "string"}
  },
  "required": ["title", "content"]
}
```

## Schema Design Principles

### 1. Start Small
Begin with 2-3 fields. Test. Add more as needed.

### 2. Match Page Structure
Look at the actual HTML/page structure to design your schema.

### 3. Use Descriptive Field Names
```json
"job_title": {"type": "string"},
"company_name": {"type": "string"},
"salary_range": {"type": "string"}
```

### 4. Handle Optional Fields
Don't mark everything as `required` - some pages may not have all data.

## Example: Job Listing Schema

**Version 1 (Simple)**
```json
{
  "type": "object",
  "properties": {
    "title": {"type": "string"},
    "company": {"type": "string"},
    "description": {"type": "string"}
  },
  "required": ["title", "company"]
}
```

**Version 2 (Detailed)**
```json
{
  "type": "object",
  "properties": {
    "title": {"type": "string"},
    "company": {"type": "string"},
    "location": {"type": "string"},
    "salary": {"type": "string"},
    "description": {"type": "string"},
    "requirements": {
      "type": "array",
      "items": {"type": "string"}
    }
  },
  "required": ["title", "company", "description"]
}
```

## Testing Your Schema

1. **Test with example.com first** - Fast, predictable
2. **Test with target site** - See what gets extracted
3. **Adjust schema** - Add/remove fields based on results
4. **Test with multiple pages** - Ensure consistency

## Performance Tips

- **Simple schemas are faster** - Fewer fields = faster extraction
- **Arrays can be slow** - Large arrays of items increase processing time
- **Nested objects add complexity** - Keep structure flat when possible

## Common Patterns

### News Article
```json
{
  "type": "object",
  "properties": {
    "headline": {"type": "string"},
    "author": {"type": "string"},
    "publish_date": {"type": "string"},
    "article_body": {"type": "string"},
    "image_url": {"type": "string"}
  }
}
```

### Product Page
```json
{
  "type": "object",
  "properties": {
    "product_name": {"type": "string"},
    "price": {"type": "string"},
    "description": {"type": "string"},
    "features": {
      "type": "array",
      "items": {"type": "string"}
    }
  }
}
```

### Contact Page
```json
{
  "type": "object",
  "properties": {
    "name": {"type": "string"},
    "email": {"type": "string"},
    "phone": {"type": "string"},
    "address": {"type": "string"}
  }
}
```

## Troubleshooting

**Problem:** Timeout (45+ seconds)
**Solution:** Simplify schema, reduce fields, avoid complex arrays

**Problem:** Missing data
**Solution:** Check if field exists on page, make field optional

**Problem:** Incorrect data
**Solution:** Adjust field descriptions in schema, test with different pages

## Learning Resources

- [JSON Schema Documentation](https://json-schema.org/learn/)
- [Tabstack API Docs](https://docs.tabstack.ai/api/extract-json-v-1)
- [Example Schemas](./) - See `references/` directory


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "noblepayne",
  "slug": "tabstack-extractor",
  "displayName": "Tabstack Extractor",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769834343429,
    "commit": "https://github.com/clawdbot/skills/commit/048b1b11d36a77d7baa64c5eff7f15a84ed221fe"
  },
  "history": []
}
```

### references/job_schema.json

```json
{
  "type": "object",
  "properties": {
    "title": {
      "type": "string",
      "description": "Job title"
    },
    "company": {
      "type": "string",
      "description": "Company name"
    },
    "location": {
      "type": "string",
      "description": "Job location (city, state, remote, etc.)"
    },
    "description": {
      "type": "string",
      "description": "Full job description"
    },
    "salary": {
      "type": "string",
      "description": "Salary range or information"
    },
    "apply_url": {
      "type": "string",
      "description": "URL to apply for the job"
    },
    "posted_date": {
      "type": "string",
      "description": "Date job was posted"
    },
    "requirements": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "List of job requirements/qualifications"
    },
    "responsibilities": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "List of job responsibilities"
    },
    "employment_type": {
      "type": "string",
      "description": "Full-time, part-time, contract, etc."
    },
    "experience_level": {
      "type": "string",
      "description": "Entry-level, Mid-level, Senior, etc."
    }
  },
  "required": ["title", "company", "description"],
  "additionalProperties": true
}
```

### references/news_schema.json

```json
{
  "type": "object",
  "properties": {
    "title": {
      "type": "string",
      "description": "Article title"
    },
    "author": {
      "type": "string",
      "description": "Article author"
    },
    "date": {
      "type": "string",
      "description": "Publication date"
    },
    "category": {
      "type": "string",
      "description": "Article category/topic"
    },
    "summary": {
      "type": "string",
      "description": "Article summary or lead paragraph"
    },
    "content": {
      "type": "string",
      "description": "Main article content"
    },
    "source_url": {
      "type": "string",
      "description": "Original article URL"
    },
    "image_url": {
      "type": "string",
      "description": "Featured image URL"
    },
    "tags": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "Article tags/keywords"
    },
    "comment_count": {
      "type": "string",
      "description": "Number of comments"
    }
  },
  "required": ["title", "content", "source_url"],
  "additionalProperties": true
}
```

### references/simple_article.json

```json
{
  "type": "object",
  "properties": {
    "title": {
      "type": "string",
      "description": "Page title"
    },
    "description": {
      "type": "string",
      "description": "Page description or summary"
    },
    "content": {
      "type": "string",
      "description": "Main page content"
    },
    "url": {
      "type": "string",
      "description": "Page URL"
    }
  },
  "required": ["title", "content"],
  "additionalProperties": true
}
```

### scripts/tabstack_api.py

```python
#!/usr/bin/env python3
"""
Tabstack API wrapper for structured data extraction
Requires: TABSTACK_API_KEY environment variable or api_key parameter

API Documentation: https://docs.tabstack.ai/api/tabs-api
Endpoints:
- /extract/json - Extract structured data with JSON schema
- /extract/markdown - Extract clean markdown content
- /generate/json - Generate JSON from queries (research)
- /automate - Browser automation
- /research - Research capabilities
"""

import os
import json
import sys
import requests
from typing import Dict, Any, Optional, Union

TABSTACK_BASE_URL = "https://api.tabstack.ai/v1"

def extract_json(url: str, schema: Dict[str, Any], api_key: Optional[str] = None) -> Dict[str, Any]:
    """
    Extract structured data from a URL using Tabstack JSON extraction
    
    Args:
        url: URL to extract data from
        schema: JSON schema defining the structure to extract
        api_key: Tabstack API key (defaults to TABSTACK_API_KEY env var)
    
    Returns:
        Extracted data matching the schema
    
    Example schema for job listing:
    {
        "type": "object",
        "properties": {
            "title": {"type": "string"},
            "company": {"type": "string"},
            "location": {"type": "string"},
            "description": {"type": "string"},
            "salary": {"type": "string"},
            "apply_url": {"type": "string"}
        }
    }
    """
    api_key = api_key or os.environ.get("TABSTACK_API_KEY")
    if not api_key:
        raise ValueError("Tabstack API key required. Set TABSTACK_API_KEY environment variable.")
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "url": url,
        "schema": schema
    }
    
    response = requests.post(f"{TABSTACK_BASE_URL}/extract/json", 
                           headers=headers, json=payload, timeout=30)
    response.raise_for_status()
    return response.json()

def extract_markdown(url: str, api_key: Optional[str] = None) -> str:
    """
    Extract readable markdown content from a URL
    
    Args:
        url: URL to extract content from
        api_key: Tabstack API key (defaults to TABSTACK_API_KEY env var)
    
    Returns:
        Markdown content
    """
    api_key = api_key or os.environ.get("TABSTACK_API_KEY")
    if not api_key:
        raise ValueError("Tabstack API key required. Set TABSTACK_API_KEY environment variable.")
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "url": url
    }
    
    response = requests.post(f"{TABSTACK_BASE_URL}/extract/markdown", 
                           headers=headers, json=payload, timeout=30)
    response.raise_for_status()
    return response.text

def test_connection(api_key: Optional[str] = None) -> bool:
    """
    Test Tabstack API connection with a simple request
    
    Args:
        api_key: Tabstack API key (defaults to TABSTACK_API_KEY env var)
    
    Returns:
        True if connection successful, False otherwise
    """
    try:
        api_key = api_key or os.environ.get("TABSTACK_API_KEY")
        if not api_key:
            return False
        
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        
        # Try a simple request to check authentication
        response = requests.get(f"{TABSTACK_BASE_URL}/", headers=headers, timeout=10)
        return response.status_code == 200
    except Exception:
        return False

if __name__ == "__main__":
    # Example usage
    if len(sys.argv) < 2:
        print("Usage: python3 tabstack_api.py <command> [args]")
        print("Commands:")
        print("  test                 - Test API connection")
        print("  markdown <url>       - Extract markdown from URL")
        print("  json <url> <schema>  - Extract JSON using schema file")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "test":
        if test_connection():
            print("✅ Tabstack API connection successful")
        else:
            print("❌ Tabstack API connection failed")
            print("Set TABSTACK_API_KEY environment variable")
    
    elif command == "markdown":
        if len(sys.argv) < 3:
            print("Usage: python3 tabstack_api.py markdown <url>")
            sys.exit(1)
        url = sys.argv[2]
        result = extract_markdown(url)
        print(result)
    
    elif command == "json":
        if len(sys.argv) < 4:
            print("Usage: python3 tabstack_api.py json <url> <schema_file.json>")
            sys.exit(1)
        url = sys.argv[2]
        schema_file = sys.argv[3]
        with open(schema_file, 'r') as f:
            schema = json.load(f)
        result = extract_json(url, schema)
        print(json.dumps(result, indent=2))
    
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
```

### scripts/tabstack_curl.sh

```shell
#!/usr/bin/env bash
# Tabstack API wrapper using curl (no Python dependencies)
# Usage: ./tabstack_curl.sh <command> [args]

set -euo pipefail

TABSTACK_BASE_URL="https://api.tabstack.ai/v1"
API_KEY="${TABSTACK_API_KEY:-}"

if [[ -z "$API_KEY" ]]; then
    echo "Error: TABSTACK_API_KEY environment variable not set"
    echo "Set it with: export TABSTACK_API_KEY=\"your_key_here\""
    exit 1
fi

test_connection() {
    echo "Testing Tabstack API connection..."
    if curl -s -X GET "${TABSTACK_BASE_URL}/" \
        -H "Authorization: Bearer ${API_KEY}" \
        -H "Content-Type: application/json" \
        --max-time 10 > /dev/null 2>&1; then
        echo "✅ Tabstack API connection successful"
        return 0
    else
        echo "❌ Tabstack API connection failed"
        return 1
    fi
}

extract_markdown() {
    local url="$1"
    echo "Extracting markdown from: $url"
    
    curl -s -X POST "${TABSTACK_BASE_URL}/extract/markdown" \
        -H "Authorization: Bearer ${API_KEY}" \
        -H "Content-Type: application/json" \
        -d "{\"url\": \"$url\"}" \
        --max-time 30
}

extract_json() {
    local url="$1"
    local schema_file="$2"
    
    echo "Extracting JSON from: $url"
    echo "Using schema: $schema_file"
    
    # Read schema file
    if [[ ! -f "$schema_file" ]]; then
        echo "Error: Schema file not found: $schema_file"
        exit 1
    fi
    
    local schema
    schema=$(cat "$schema_file")
    
    curl -s -X POST "${TABSTACK_BASE_URL}/extract/json" \
        -H "Authorization: Bearer ${API_KEY}" \
        -H "Content-Type: application/json" \
        -d "{\"url\": \"$url\", \"json_schema\": $schema}" \
        --max-time 30
}

# Main command handling
case "${1:-}" in
    "test")
        test_connection
        ;;
    "markdown")
        if [[ $# -lt 2 ]]; then
            echo "Usage: $0 markdown <url>"
            exit 1
        fi
        extract_markdown "$2"
        ;;
    "json")
        if [[ $# -lt 3 ]]; then
            echo "Usage: $0 json <url> <schema_file.json>"
            exit 1
        fi
        extract_json "$2" "$3"
        ;;
    *)
        echo "Usage: $0 <command> [args]"
        echo "Commands:"
        echo "  test                 - Test API connection"
        echo "  markdown <url>       - Extract markdown from URL"
        echo "  json <url> <schema>  - Extract JSON using schema file"
        exit 1
        ;;
esac
```

