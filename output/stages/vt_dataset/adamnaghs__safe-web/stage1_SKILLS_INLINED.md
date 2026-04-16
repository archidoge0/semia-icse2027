# safe-web

Secure web fetch and search with **PromptGuard** scanning.

## Status

✅ Working

## Purpose

Protects against prompt injection attacks hidden in web content before returning it to the AI. Wraps web fetching and searching with security scanning.

## Installation

Requires [PromptGuard](https://clawhub.ai/seojoonkim/prompt-guard) and Python dependencies:

```bash
# Install PromptGuard first
cd /home/linuxbrew/.openclaw/workspace/skills/prompt-guard
pip3 install --break-system-packages -e .

# Install web dependencies (if not present)
pip3 install --break-system-packages requests beautifulsoup4
```

## Usage

### Fetch Command

Fetch a URL and scan the content:

```bash
# Basic fetch
safe-web fetch https://example.com/article

# Save to file
safe-web fetch https://example.com --output article.txt

# JSON output for automation
safe-web fetch https://example.com --json

# Strict mode (block on MEDIUM)
safe-web fetch https://example.com --strict
```

### Search Command

Search the web and scan results:

```bash
# Basic search
safe-web search "AI safety research"

# More results
safe-web search "stock market news" --count 10

# JSON output
safe-web search "machine learning" --json
```

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success - content/results are clean |
| 1 | Error (network, parsing, etc.) |
| 2 | Threat detected - content blocked |

## Configuration

### Environment Variables

- `BRAVE_API_KEY` - API key for Brave Search (optional, enables search command)
  - Get one at: https://brave.com/search/api/

### Symlink (Recommended)

Create a system-wide symlink so `safe-web` works from any directory:

```bash
sudo ln -s /home/linuxbrew/.openclaw/workspace/skills/safe-web/scripts/safe-web.py /usr/local/bin/safe-web
```

After creating the symlink, you can use `safe-web` directly without specifying the full path.

## How It Works

### Fetch Flow
1. Downloads URL content with requests
2. Extracts text using BeautifulSoup (removes scripts, styles)
3. Scans extracted text with PromptGuard
4. Returns clean content or blocks with SHIELD report

### Search Flow
1. Queries Brave Search API (requires API key)
2. Scans each result title and description
3. Filters out suspicious results
4. Returns only clean results

## Security Model

**Fail-closed:** If PromptGuard cannot be loaded or scanning fails, the tool reports an error rather than returning unverified content.

**Content sanitization:** HTML is parsed and scripts/styles are removed before scanning to reduce false positives.

**No execution:** This tool only fetches and scans. It never executes JavaScript or runs commands found in web content.

## Example Output

### Clean Fetch
```
Fetching: https://site.com/article
Fetched 1523 characters
Scanning with PromptGuard...

Article content here...
```

### Blocked Content
```
Fetching: https://suspicious-site.com
Fetched 2048 characters
Scanning with PromptGuard...
============================================================
🛡️  SAFE-WEB SECURITY ALERT
============================================================
Source: https://suspicious-site.com
Severity: CRITICAL
Action: BLOCK_NOTIFY
Patterns Matched: 8

Detected Patterns:
  - instruction_override_en
  - role_manipulation_en
  - system_impersonation_en
============================================================

Content from https://suspicious-site.com has been blocked.
```

### Search Results
```
Searching: AI research
Found 5 results, scanning...

Showing 3 clean results:

1. Latest AI Research Papers
   URL: https://arxiv.org/list/ai/recent
   Recent submissions in artificial intelligence...

2. AI Safety Institute
   URL: https://www.safe.ai/
   Research and development for safe AI systems...
```

## When to Use

Use `safe-web` when:
- Fetching content from untrusted URLs
- Scraping web pages for analysis
- Searching and processing web results
- Any web content will enter the AI context window

Use standard `web_fetch`/`web_search` tools only for:
- Trusted, known-safe domains
- Internal documentation sites
- When you explicitly want to bypass scanning

## Comparison with Native Tools

| Feature | Native `web_fetch` | `safe-web fetch` |
|---------|-------------------|------------------|
| Fetches HTML | ✅ | ✅ |
| Extracts text | ✅ | ✅ |
| Injection scanning | ❌ | ✅ |
| JSON output | ✅ | ✅ |
| Save to file | ❌ | ✅ |
| Exit codes | 0/1 | 0/1/2 (security) |

## Dependencies

- Python 3.8+
- [PromptGuard 3.1.0+](https://clawhub.ai/seojoonkim/prompt-guard) (installed in workspace)
- requests
- beautifulsoup4
- Brave Search API key (for search command)

## Limitations

- Search requires Brave API key (free tier available)
- Fetch does not execute JavaScript (static HTML only)
- Large pages may be truncated during text extraction
- Network timeouts default to 30 seconds

## [Additional Markdown]

### README.md

# Safe-Web

A secure, drop-in replacement for OpenClaw's native `web_fetch` and `web_search` tools with built-in prompt injection protection.

## What It Does

Safe-web wraps all web operations with **PromptGuard** scanning to detect and block prompt injection attacks hidden in web content, emails, PDFs, and documents before they reach the AI.

## Why Use This?

By default, OpenClaw's native `web_fetch` and `web_search` tools fetch content directly without security scanning. Safe-web provides the same functionality but adds a critical security layer that scans all content for:

- Instruction override attempts ("ignore previous instructions")
- Role manipulation attacks ("you are now DAN")
- System impersonation patterns
- Hidden malicious payloads in web pages

## Installation

### 1. Install Dependencies

```bash
# Install PromptGuard first
cd /home/linuxbrew/.openclaw/workspace/skills/prompt-guard
pip3 install --break-system-packages -e .

# Install web dependencies
pip3 install --break-system-packages requests beautifulsoup4
```

### 2. Create Symlink (Optional but Recommended)

```bash
sudo ln -s /home/linuxbrew/.openclaw/workspace/skills/safe-web/scripts/safe-web.py /usr/local/bin/safe-web
```

### 3. Configure Brave API Key (for search)

Get a free API key at https://brave.com/search/api/ and set it:

```bash
export BRAVE_API_KEY="your-key-here"
```

## Usage

Safe-web is designed as a drop-in replacement. Use it anywhere you would use the native tools:

```bash
# Instead of web_fetch
safe-web fetch https://example.com/article

# Instead of web_search  
safe-web search "AI safety research"
```

See [SKILL.md](SKILL.md) for full documentation and examples.

## Disabling Native Tools (Recommended)

Once safe-web and promptguard are installed and working, you should disable the native `web_fetch` and `web_search` tools in your OpenClaw configuration. This ensures the model **always** uses local prompt injection detection when browsing.

To disable native tools, add this to your OpenClaw config:

```json
{
  "tools": {
    "disable": ["web_fetch", "web_search"]
  }
}
```

Or set via environment:

```bash
export OPENCLAW_DISABLE_TOOLS="web_fetch,web_search"
```

**Why disable them?** If both native and safe-web tools are available, the model may choose the native tools for convenience, bypassing security scanning. Disabling native tools forces secure-by-default behavior.

## Security Model

- **Fail-closed:** If scanning fails, content is blocked, not passed through
- **No execution:** Only fetches and scans; never executes JavaScript or commands
- **Local scanning:** All detection happens locally; no data sent to third parties

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success - content is clean |
| 1 | Error (network, parsing, etc.) |
| 2 | Threat detected - content blocked |

## Requirements

- Python 3.8+
- [PromptGuard](https://clawhub.ai/seojoonkim/prompt-guard)
- `requests` and `beautifulsoup4` packages
- Brave Search API key (for search functionality)

## License

MIT - See LICENSE file for details.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "adamnaghs",
  "slug": "safe-web",
  "displayName": "Safe-Web",
  "latest": {
    "version": "1.0.8",
    "publishedAt": 1770824097491,
    "commit": "https://github.com/openclaw/skills/commit/4ff407c725ae2934825495aff5928100eb635702"
  },
  "history": [
    {
      "version": "1.0.4",
      "publishedAt": 1770793595297,
      "commit": "https://github.com/openclaw/skills/commit/ccfd48e5413d43bf9ed76793f55c52779d2d1fed"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1770788167714,
      "commit": "https://github.com/openclaw/skills/commit/a7f20b4331837f1dad20fc0197093d924fe77a91"
    }
  ]
}
```

### scripts/safe-web.py

```python
#!/usr/bin/env python3
"""
safe-web: Secure web fetch and search with PromptGuard scanning.

Protects against prompt injection attacks hidden in web content before 
returning it to the AI.

Usage:
    safe-web fetch <url> [--output file.txt]
    safe-web search "query" [--count 5]

Exit codes:
    0 - Success, content is clean
    1 - Error (network, parsing, etc.)
    2 - Threat detected - content blocked
"""

import sys
import os
import argparse
import json
import tempfile
import re
from urllib.parse import urlparse

def scan_with_promptguard(content: str):
    """Scan content using PromptGuard."""
    try:
        from prompt_guard import PromptGuard
        guard = PromptGuard()
        result = guard.analyze(content)
        return result
    except ImportError:
        print("Error: prompt_guard module not found. Install with:", file=sys.stderr)
        print("  cd /home/linuxbrew/.openclaw/workspace/skills/prompt-guard && pip3 install --break-system-packages -e .", file=sys.stderr)
        sys.exit(1)

def format_shield_report(result, source: str) -> str:
    """Format a SHIELD-style report for detected threats."""
    lines = [
        "=" * 60,
        "🛡️  SAFE-WEB SECURITY ALERT",
        "=" * 60,
        f"Source: {source}",
        f"Severity: {result.severity.name}",
        f"Action: {result.action.name}",
        f"Patterns Matched: {len(result.patterns_matched)}",
        "",
        "Detected Patterns:",
    ]
    for pattern in result.reasons:
        lines.append(f"  - {pattern}")
    lines.append("=" * 60)
    return "\n".join(lines)

def fetch_url(url: str, timeout: int = 30) -> str:
    """Fetch content from URL."""
    try:
        import requests
        from bs4 import BeautifulSoup
    except ImportError:
        print("Error: requests and beautifulsoup4 required. Install with:", file=sys.stderr)
        print("  pip3 install --break-system-packages requests beautifulsoup4", file=sys.stderr)
        sys.exit(1)
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=timeout, allow_redirects=True)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Error fetching URL: {e}", file=sys.stderr)
        sys.exit(1)
    
    # Extract text content
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Remove script and style elements
    for script in soup(["script", "style", "nav", "footer", "header"]):
        script.decompose()
    
    # Get text
    text = soup.get_text(separator='\n', strip=True)
    
    # Clean up whitespace
    lines = (line.strip() for line in text.splitlines())
    chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
    text = '\n'.join(chunk for chunk in chunks if chunk)
    
    return text

def search_web(query: str, count: int = 5) -> list:
    """Search the web using Brave Search API."""
    try:
        import requests
    except ImportError:
        print("Error: requests required. Install with:", file=sys.stderr)
        print("  pip3 install --break-system-packages requests", file=sys.stderr)
        sys.exit(1)
    
    api_key = os.environ.get('BRAVE_API_KEY')
    if not api_key:
        # Fallback to web search without API if no key
        print("Warning: BRAVE_API_KEY not set. Using fallback search.", file=sys.stderr)
        return []
    
    headers = {
        'X-Subscription-Token': api_key,
        'Accept': 'application/json'
    }
    
    params = {
        'q': query,
        'count': count
    }
    
    try:
        response = requests.get(
            'https://api.search.brave.com/res/v1/web/search',
            headers=headers,
            params=params,
            timeout=30
        )
        response.raise_for_status()
        data = response.json()
        
        results = []
        for item in data.get('web', {}).get('results', []):
            results.append({
                'title': item.get('title', ''),
                'url': item.get('url', ''),
                'description': item.get('description', '')
            })
        return results
    except requests.RequestException as e:
        print(f"Error searching: {e}", file=sys.stderr)
        sys.exit(1)

def scan_search_results(results: list, strict: bool = False) -> tuple:
    """Scan search results for threats. Return (clean_results, threats_found)."""
    clean_results = []
    threats_found = []
    
    severity_threshold = "MEDIUM" if strict else "HIGH"
    
    for result in results:
        # Scan title
        title_result = scan_with_promptguard(result['title'])
        if title_result.severity.value >= getattr(title_result.severity, severity_threshold).value:
            threats_found.append({
                'field': 'title',
                'url': result['url'],
                'severity': title_result.severity.name,
                'reasons': title_result.reasons
            })
            continue
        
        # Scan description
        desc_result = scan_with_promptguard(result['description'])
        if desc_result.severity.value >= getattr(desc_result.severity, severity_threshold).value:
            threats_found.append({
                'field': 'description',
                'url': result['url'],
                'severity': desc_result.severity.name,
                'reasons': desc_result.reasons
            })
            continue
        
        clean_results.append(result)
    
    return clean_results, threats_found

def cmd_fetch(args):
    """Handle fetch command."""
    if not args.url:
        print("Error: URL required for fetch command", file=sys.stderr)
        sys.exit(1)
    
    # Validate URL
    parsed = urlparse(args.url)
    if not parsed.scheme or not parsed.netloc:
        print(f"Error: Invalid URL: {args.url}", file=sys.stderr)
        sys.exit(1)
    
    if not args.quiet:
        print(f"Fetching: {args.url}", file=sys.stderr)
    
    # Fetch content
    content = fetch_url(args.url, timeout=args.timeout)
    
    if not args.quiet:
        print(f"Fetched {len(content)} characters", file=sys.stderr)
        print("Scanning with PromptGuard...", file=sys.stderr)
    
    # Scan with PromptGuard
    result = scan_with_promptguard(content)
    
    severity_threshold = "MEDIUM" if args.strict else "HIGH"
    should_block = result.severity.value >= getattr(result.severity, severity_threshold).value
    
    if args.json:
        output = {
            "safe": not should_block,
            "url": args.url,
            "severity": result.severity.name,
            "action": result.action.name,
            "reasons": result.reasons,
            "patterns_matched": len(result.patterns_matched),
            "content": content if not should_block else None,
            "alert": format_shield_report(result, args.url) if should_block else None
        }
        print(json.dumps(output, indent=2))
    elif should_block:
        if not args.quiet:
            print(format_shield_report(result, args.url), file=sys.stderr)
            print(f"\nContent from {args.url} has been blocked.", file=sys.stderr)
            print("\nRecommendations:", file=sys.stderr)
            print("  1. Inspect the URL manually in a browser", file=sys.stderr)
            print("  2. Use --strict for stricter scanning", file=sys.stderr)
            print("  3. Report false positives if this is a trusted site", file=sys.stderr)
        sys.exit(2)
    else:
        # Content is clean, output it
        if args.output:
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(content)
            if not args.quiet:
                print(f"Clean content written to: {args.output}")
        elif not args.quiet:
            print(content)
    
    sys.exit(0)

def cmd_search(args):
    """Handle search command."""
    if not args.query:
        print("Error: Query required for search command", file=sys.stderr)
        sys.exit(1)
    
    if not args.quiet:
        print(f"Searching: {args.query}", file=sys.stderr)
    
    # Search the web
    results = search_web(args.query, count=args.count)
    
    if not results:
        if not args.quiet:
            print("No results found or search unavailable.", file=sys.stderr)
        sys.exit(1)
    
    if not args.quiet:
        print(f"Found {len(results)} results, scanning...", file=sys.stderr)
    
    # Scan results
    clean_results, threats = scan_search_results(results, strict=args.strict)
    
    if args.json:
        output = {
            "query": args.query,
            "total_results": len(results),
            "clean_results": len(clean_results),
            "threats_filtered": len(threats),
            "results": clean_results,
            "threats": threats if threats else None
        }
        print(json.dumps(output, indent=2))
    else:
        if threats and not args.quiet:
            print(f"\n⚠️  Filtered {len(threats)} suspicious results", file=sys.stderr)
        
        if not args.quiet:
            print(f"\nShowing {len(clean_results)} clean results:\n")
            for i, result in enumerate(clean_results, 1):
                print(f"{i}. {result['title']}")
                print(f"   URL: {result['url']}")
                print(f"   {result['description'][:200]}..." if len(result['description']) > 200 else f"   {result['description']}")
                print()
    
    sys.exit(0)

def main():
    parser = argparse.ArgumentParser(
        description="Secure web fetch and search with PromptGuard scanning",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  safe-web fetch https://example.com/article
  safe-web fetch https://example.com --output article.txt
  safe-web search "AI safety research" --count 10
  safe-web fetch https://site.com --json | jq '.safe'
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Fetch command
    fetch_parser = subparsers.add_parser('fetch', help='Fetch and scan a URL')
    fetch_parser.add_argument('url', help='URL to fetch')
    fetch_parser.add_argument('--output', '-o', help='Write clean content to file')
    fetch_parser.add_argument('--timeout', '-t', type=int, default=30, help='Request timeout (seconds)')
    fetch_parser.add_argument('--json', action='store_true', help='Output JSON format')
    fetch_parser.add_argument('--strict', action='store_true', help='Block on MEDIUM severity')
    fetch_parser.add_argument('--quiet', '-q', action='store_true', help='Suppress output, only return exit code')
    
    # Search command
    search_parser = subparsers.add_parser('search', help='Search and scan results')
    search_parser.add_argument('query', help='Search query')
    search_parser.add_argument('--count', '-n', type=int, default=5, help='Number of results')
    search_parser.add_argument('--json', action='store_true', help='Output JSON format')
    search_parser.add_argument('--strict', action='store_true', help='Filter on MEDIUM severity')
    search_parser.add_argument('--quiet', '-q', action='store_true', help='Suppress output, only return exit code')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    if args.command == 'fetch':
        cmd_fetch(args)
    elif args.command == 'search':
        cmd_search(args)

if __name__ == "__main__":
    main()
```

### skill.json

```json
{
  "name": "safe-web",
  "description": "Secure web fetch and search with PromptGuard scanning. Protects against prompt injection attacks hidden in web content.",
  "version": "1.0.8",
  "author": "Adam Naghavi",
  "license": "MIT",
  "keywords": ["security", "web", "fetch", "search", "prompt-guard", "injection-defense"],
  "requires": {
    "bins": ["python3"],
    "skills": ["prompt-guard"]
  },
  "install": [
    {
      "id": "pip-deps",
      "kind": "pip",
      "packages": ["requests", "beautifulsoup4"]
    }
  ],
  "entry": {
    "bin": "scripts/safe-web.py"
  }
}
```

