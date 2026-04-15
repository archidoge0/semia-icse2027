---
name: ddg
description: Use ddgr (DuckDuckGo from the terminal) to perform privacy-focused web searches from the command line. Use when the user wants to (1) Search the web from the terminal, (2) Perform DuckDuckGo searches without opening a browser, (3) Get quick search results in text format, (4) Search privately without tracking, (5) Use DuckDuckGo bangs (!) from terminal.
---

# ddgr - DuckDuckGo from the Terminal

**ddgr** is a command-line utility to search DuckDuckGo from the terminal. It provides fast, privacy-focused web searches without opening a browser.

## Installation

### Via Snap (recommended for Ubuntu):
```bash
sudo snap install ddgr
```

### Via PPA:
```bash
sudo add-apt-repository ppa:twodopeshaggy/jarun
sudo apt-get update
sudo apt-get install ddgr
```

### From source:
```bash
git clone https://github.com/jarun/ddgr.git
cd ddgr
sudo make install
```

**Dependencies:** Python 3.8 or later

## Basic Usage

### Simple search (non-interactive):
```bash
snap run ddgr "search query" --np
```

### Search with specific number of results:
```bash
snap run ddgr "search query" --num 5 --np
```

### Search with time limit:
```bash
snap run ddgr "query" --time w --np    # past week
snap run ddgr "query" --time m --np    # past month
snap run ddgr "query" --time y --np    # past year
```

### Site-specific search:
```bash
snap run ddgr "query" --site github.com --np
```

### JSON output:
```bash
snap run ddgr "query" --json --np
```

### Open first result in browser:
```bash
snap run ddgr "query" --ducky
```

## Interactive Mode

Run without `--np` to enter interactive mode:
```bash
snap run ddgr "search query"
```

**Interactive commands:**
- `1`, `2`, `3`... → open result in browser
- `n` → next page of results
- `p` → previous page of results
- `q` or `Ctrl+D` → quit
- `?` → show help

## Advanced Options

| Option | Description |
|--------|-------------|
| `-n N`, `--num N` | Show N results per page (0-25, default 10) |
| `-r REG`, `--reg REG` | Region-specific search (e.g., 'us-en', 'uk-en') |
| `-t SPAN`, `--time SPAN` | Time limit: d (day), w (week), m (month), y (year) |
| `-w SITE`, `--site SITE` | Search specific site |
| `-x`, `--expand` | Show complete URLs |
| `--json` | Output in JSON format |
| `--ducky` | Open first result in browser |
| `--np`, `--noprompt` | Non-interactive mode |
| `--unsafe` | Disable safe search |

## DuckDuckGo Bangs

Use DuckDuckGo bangs to search specific sites:
```bash
snap run ddgr "!w Linux" --np        # Wikipedia search
snap run ddgr "!yt music" --np       # YouTube search
snap run ddgr "!gh python" --np      # GitHub search
snap run ddgr "!a books" --np        # Amazon search
```

## Make it Easier with an Alias

Add to `~/.bashrc` or `~/.zshrc`:
```bash
alias ddg='snap run ddgr'
```

Then use:
```bash
ddg "search query" --np
```

## Privacy Features

- No user tracking or profiling
- Do Not Track enabled by default
- Works over Tor network (with proxy)
- HTTPS proxy support
- No stored search history

## Examples

### Search for tech news:
```bash
snap run ddgr "latest AI news 2025" --num 5 --np
```

### Find Ubuntu tutorials:
```bash
snap run ddgr "Ubuntu tutorial" --site askubuntu.com --np
```

### Search recent Python documentation:
```bash
snap run ddgr "Python 3.12 features" --time m --np
```

### Use bang to search Wikipedia:
```bash
snap run ddgr "!w OpenClaw" --np
```

## Troubleshooting

**Command not found:**
- Ensure ddgr is installed via snap: `sudo snap install ddgr`
- Use full command: `snap run ddgr` instead of just `ddgr`

**No results:**
- Check internet connection
- Try without `--np` to see if interactive mode works
- Verify DuckDuckGo is accessible in your region

**Slow response:**
- DuckDuckGo HTML interface can be slower than main site
- Use `--time` to limit results by time for faster queries

## More Information

- GitHub: https://github.com/jarun/ddgr
- DuckDuckGo: https://duckduckgo.com
- Bangs: https://duckduckgo.com/bang

## [Additional Markdown]

### references/usage-patterns.md

# ddgr - Common Usage Patterns

## Quick Reference

### Basic Search Patterns

```bash
# Simple search
ddgr "python tutorial" --np

# More results
ddgr "python tutorial" --num 20 --np

# JSON output for scripting
ddgr "python tutorial" --json --np
```

### Time-Based Searches

```bash
# Last 24 hours
ddgr "breaking news" --time d --np

# Past week
ddgr "tech updates" --time w --np

# Past month
ddgr "product reviews" --time m --np

# Past year
ddgr "best of 2024" --time y --np
```

### Site-Specific Searches

```bash
# Search GitHub
ddgr "machine learning" --site github.com --np

# Search Stack Overflow
ddgr "python error" --site stackoverflow.com --np

# Search Reddit
ddgr "linux tips" --site reddit.com --np

# Search documentation
ddgr "API reference" --site docs.python.org --np
```

### Popular DuckDuckGo Bangs

```bash
# Wikipedia
!w Linux

# YouTube
!yt tutorial

# GitHub
!gh repository

# Amazon
!a product

# Google Maps
!maps location

# Weather
!weather city

# Dictionary
!define word

# Translate
!translate text

# Currency converter
!convert 100 USD to EUR

# Calculator
!calc 2+2
```

### Region-Specific Searches

```bash
# US results
ddgr "news" --reg us-en --np

# UK results
ddgr "news" --reg uk-en --np

# German results
ddgr "news" --reg de-de --np

# French results
ddgr "news" --reg fr-fr --np
```

### Integration with Other Tools

```bash
# Pipe to less
ddgr "long query" --np | less

# Save to file
ddgr "research topic" --np > results.txt

# Extract URLs only
ddgr "query" --np | grep -oP 'https?://[^\s]+'

# JSON processing
ddgr "query" --json --np | jq '.[] | .title'

# Count results
ddgr "query" --np | wc -l
```

### Advanced Filtering

```bash
# Exact phrase
ddgr '"exact phrase"' --np

# Exclude terms
ddgr "python -snake" --np

# File type search
ddgr "filetype:pdf tutorial" --np

# Unsafe search (disable safe search)
ddgr "query" --unsafe --np
```

## Use Cases

### 1. Development Research
```bash
# Find code examples
ddgr "python requests example" --site github.com --np

# Check documentation
ddgr "function reference" --site docs.python.org --np

# Find solutions to errors
ddgr "error message" --site stackoverflow.com --time m --np
```

### 2. News and Updates
```bash
# Latest tech news
ddgr "tech news" --time d --num 10 --np

# Product announcements
ddgr "product launch" --time w --np

# Security updates
ddgr "security vulnerability" --time d --np
```

### 3. Learning Resources
```bash
# Find tutorials
ddgr "beginner tutorial" --site youtube.com --np

# Documentation
ddgr "getting started guide" --site docs.readthedocs.io --np

# Courses
ddgr "online course" --time y --np
```

### 4. Quick Facts
```bash
# Wikipedia lookup
!w topic

# Weather
!weather London

# Definitions
!define serendipity

# Conversions
!convert 5 feet to meters
```

## Tips and Tricks

1. **Use --np for scripting**: The `--np` (no prompt) flag is essential when using ddgr in scripts or piping output.

2. **Combine with other tools**: ddgr works great with grep, awk, sed, and other text processing tools.

3. **Save common searches**: Create shell functions for frequently used searches:
   ```bash
   ddg-code() { ddgr "$1" --site github.com --np; }
   ddg-so() { ddgr "$1" --site stackoverflow.com --np; }
   ```

4. **Use JSON for structured data**: When you need to process search results programmatically, use `--json`.

5. **Bang shortcuts**: Learn common DuckDuckGo bangs for faster searches to specific sites.

## Limitations

- Maximum 25 results per page
- HTML version of DuckDuckGo (not all features available)
- No image or video search
- No autocomplete suggestions

## Comparison with Web Search

| Feature | ddgr | Browser |
|---------|------|---------|
| Speed | Fast | Depends on connection |
| Privacy | High | Lower |
| Images | No | Yes |
| JavaScript | No | Yes |
| Scriptable | Yes | Limited |
| Bangs | Yes | Yes |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "shelehovnick1-spec",
  "slug": "ddg-1-0-0",
  "displayName": "Ddg 1.0.0",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771352085197,
    "commit": "https://github.com/openclaw/skills/commit/dea38f9113cccef7bd11b8eb5ae421db018ca799"
  },
  "history": []
}
```

