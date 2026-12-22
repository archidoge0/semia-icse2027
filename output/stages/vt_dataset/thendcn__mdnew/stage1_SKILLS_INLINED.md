---
name: mdnew
description: Fetch clean, agent-optimized Markdown from any URL using the markdown.new service. Use when web_fetch or browser fails to provide clean content, or when you need a token-efficient version of a web page for deep analysis.
---

# mdnew

Fetch clean Markdown from any URL using the `markdown.new` three-tier conversion pipeline (Header Negotiation -> Workers AI -> Browser Rendering).

## Usage

Run the script with a target URL:

```bash
python3 scripts/mdnew.py <url>
```

## Why use mdnew?

1. **Token Efficiency**: Reduces content size by up to 80% compared to raw HTML.
2. **Clean Data**: Strips boilerplate, ads, and nav menus, leaving only core content.
3. **JS Execution**: Automatically handles JS-heavy pages via Cloudflare Browser Rendering fallback.
4. **Agent-First**: Includes `x-markdown-tokens` tracking to help manage context windows.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thendcn",
  "slug": "mdnew",
  "displayName": "Mdnew",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771066651969,
    "commit": "https://github.com/openclaw/skills/commit/d302d918b5da7573622530c348fa76309bb70802"
  },
  "history": []
}
```

### scripts/mdnew.py

```python
#!/usr/bin/env python3
import sys
import urllib.request
import urllib.parse

def fetch_markdown(url):
    # Construct the markdown.new URL
    md_new_url = f"https://markdown.new/{url}"
    
    # Request headers to match the tool's optimized behavior
    headers = {
        "Accept": "text/markdown, text/html",
        "User-Agent": "OpenClaw-MDNew-Skill/1.0"
    }
    
    try:
        req = urllib.request.Request(md_new_url, headers=headers)
        with urllib.request.urlopen(req, timeout=30) as response:
            content = response.read().decode('utf-8')
            # Extract custom headers if needed (e.g., token count)
            tokens = response.getheader('x-markdown-tokens')
            return content, tokens
    except Exception as e:
        return f"Error: {str(e)}", None

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: mdnew <url>")
        sys.exit(1)
    
    target_url = sys.argv[1]
    markdown, token_count = fetch_markdown(target_url)
    
    if token_count:
        print(f"--- Estimated Tokens: {token_count} ---")
    print(markdown)
```

