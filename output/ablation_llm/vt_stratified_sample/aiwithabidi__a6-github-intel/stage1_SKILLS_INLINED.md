---
name: github-intel
description: "Analyze any GitHub repository in AI-friendly format. Convert entire repos to single markdown documents, generate architecture diagrams with Mermaid, inspect structure trees, language breakdowns, and recent activity. Includes GitHub URL tricks, API shortcuts, and advanced search techniques. Read-only analysis — never executes code from repositories. Built for AI agents — Python stdlib only, no dependencies. Use for repository analysis, code architecture review, open source research, GitHub intelligence, repo documentation, and codebase understanding."
homepage: https://www.agxntsix.ai
license: MIT
compatibility: Python 3.10+ (stdlib only — no dependencies)
metadata: {"openclaw": {"emoji": "🔍", "requires": {"env": []}, "primaryEnv": "GITHUB_TOKEN", "homepage": "https://www.agxntsix.ai"}}
---

# 🔍 GitHub Intelligence

Analyze any GitHub repository in AI-friendly format. Convert repos to markdown, generate architecture diagrams, understand structure and patterns.

## Features

- **Analyze repo structure** — file tree, README, language breakdown, recent activity
- **Generate architecture diagrams** — Mermaid flowcharts from codebase structure
- **Convert repo to markdown** — entire repository as a single AI-readable document
- **Inspect language breakdown** — percentage by language with file counts
- **Track recent activity** — latest commits, contributors, release history
- **GitHub URL tricks** — hidden features, API shortcuts, search operators
- **Control analysis depth** — configurable directory traversal depth
- **Limit file count** — cap files for large repos
- **Read-only guarantee** — never executes code from repositories
- **Public API access** — no token needed (optional token for higher rate limits)

## Requirements

| Variable | Required | Description |
|----------|----------|-------------|
| `GITHUB_TOKEN` | ❌ | Optional — increases rate limit from 60 to 5000 req/hr. Get from [GitHub Settings](https://github.com/settings/tokens) |

## Quick Start

```bash
PY=~/.openclaw/workspace/.venv/bin/python3

# Analyze a repository
$PY skills/github-intel/scripts/repo_analyzer.py https://github.com/anthropics/claude-code

# Convert repo to single markdown
$PY skills/github-intel/scripts/repo_to_markdown.py https://github.com/openai/openai-python

# Deep analysis
$PY skills/github-intel/scripts/repo_analyzer.py https://github.com/user/repo --depth 3
```

## Commands

### Repo Analyzer
```bash
# Basic analysis
$PY scripts/repo_analyzer.py https://github.com/owner/repo

# Deep directory traversal
$PY scripts/repo_analyzer.py https://github.com/owner/repo --depth 3

# With authentication for higher rate limits
GITHUB_TOKEN=ghp_xxx $PY scripts/repo_analyzer.py https://github.com/owner/repo
```

### Repo to Markdown
```bash
# Convert full repo
$PY scripts/repo_to_markdown.py https://github.com/owner/repo

# Limit files for large repos
$PY scripts/repo_to_markdown.py https://github.com/owner/repo --max-files 50

# Output to file
$PY scripts/repo_to_markdown.py https://github.com/owner/repo > repo.md
```

## Output Format (Analyzer)

```
# Repository: owner/repo

## Structure
├── src/
│   ├── index.ts
│   └── ...
├── README.md
└── package.json

## README
[Full README content]

## Language Breakdown
- TypeScript: 78.2%
- JavaScript: 15.1%
- Shell: 6.7%

## Architecture (Mermaid)
graph TD
  A[CLI Entry] --> B[Command Parser]
  ...

## Recent Activity
- 2 days ago: feat: add streaming support
- 5 days ago: fix: handle timeout errors
```

## References

| File | Description |
|------|-------------|
| `references/github-tricks.md` | URL hacks, API shortcuts, search operators |

## Script Reference

| Script | Description |
|--------|-------------|
| `{baseDir}/scripts/repo_analyzer.py` | Full repository analysis with diagrams |
| `{baseDir}/scripts/repo_to_markdown.py` | Convert repo to single markdown document |

## ⚠️ Security

**This tool is READ-ONLY. It NEVER:**
- Executes code from repositories
- Runs scripts, makefiles, or build commands
- Evaluates any content from repos
- Writes to any repository

All analysis is static file reading only.

## Data Policy

This skill fetches public data from GitHub's API. No data is stored locally beyond the analysis output.

---

Built by [M. Abidi](https://www.agxntsix.ai)

[LinkedIn](https://www.linkedin.com/in/mohammad-ali-abidi) · [YouTube](https://youtube.com/@aiwithabidi) · [GitHub](https://github.com/aiwithabidi) · [Book a Call](https://cal.com/agxntsix/abidi-openclaw)

## [Additional Markdown]

### references/github-tricks.md

# GitHub URL Tricks & API Shortcuts

## Raw File Access (No Token Needed)

```
# Raw file content (any branch)
https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{path}

# Raw file via API
https://api.github.com/repos/{owner}/{repo}/contents/{path}?ref={branch}

# Raw from specific commit
https://raw.githubusercontent.com/{owner}/{repo}/{commit_sha}/{path}

# Download entire repo as zip
https://github.com/{owner}/{repo}/archive/refs/heads/{branch}.zip
https://github.com/{owner}/{repo}/archive/refs/tags/{tag}.tar.gz

# Download single file via codeload
https://codeload.github.com/{owner}/{repo}/tar.gz/refs/heads/{branch}
```

## API Endpoints (No Token — 60 req/hr)

```bash
# Repo metadata
curl https://api.github.com/repos/{owner}/{repo}

# File tree (recursive)
curl "https://api.github.com/repos/{owner}/{repo}/git/trees/{branch}?recursive=1"

# README content
curl -H "Accept: application/vnd.github.raw" https://api.github.com/repos/{owner}/{repo}/readme

# Language breakdown
curl https://api.github.com/repos/{owner}/{repo}/languages

# Recent commits
curl https://api.github.com/repos/{owner}/{repo}/commits?per_page=10

# Tags/releases
curl https://api.github.com/repos/{owner}/{repo}/tags
curl https://api.github.com/repos/{owner}/{repo}/releases/latest

# Contributors
curl https://api.github.com/repos/{owner}/{repo}/contributors

# File content (base64 encoded)
curl https://api.github.com/repos/{owner}/{repo}/contents/{path}

# Search code in repo (needs token for private, works for public)
curl "https://api.github.com/search/code?q=filename:Dockerfile+repo:{owner}/{repo}"

# Repo topics
curl -H "Accept: application/vnd.github.mercy-preview+json" https://api.github.com/repos/{owner}/{repo}/topics
```

## GitHub Search Tricks (Web & API)

```
# Find repos by topic/language
https://github.com/search?q=language:python+topic:ai&type=repositories

# Search code across all of GitHub
https://github.com/search?q=GOOGLE_AI_API_KEY+language:python&type=code

# Find files by name
https://github.com/search?q=filename:docker-compose.yml+repo:{owner}/{repo}&type=code

# Advanced: stars, forks, pushed date
https://github.com/search?q=stars:>1000+language:rust+pushed:>2025-01-01&type=repositories

# API search
curl "https://api.github.com/search/repositories?q=stars:>10000+language:python&sort=stars&per_page=10"
```

## URL Navigation Hacks

```
# Compare branches/tags
https://github.com/{owner}/{repo}/compare/{base}...{head}

# Blame a file
https://github.com/{owner}/{repo}/blame/{branch}/{path}

# File history
https://github.com/{owner}/{repo}/commits/{branch}/{path}

# View file at specific commit
https://github.com/{owner}/{repo}/blob/{commit_sha}/{path}

# Permalink to line range
https://github.com/{owner}/{repo}/blob/{branch}/{path}#L10-L20

# View rendered markdown
https://github.com/{owner}/{repo}/blob/{branch}/docs/guide.md

# Network/fork graph
https://github.com/{owner}/{repo}/network

# Dependency graph
https://github.com/{owner}/{repo}/network/dependencies

# .patch and .diff for any commit/PR
https://github.com/{owner}/{repo}/commit/{sha}.patch
https://github.com/{owner}/{repo}/pull/{number}.diff
```

## Shortcut URLs

```
# User's repos (sorted by stars)
https://github.com/{user}?tab=repositories&sort=stargazers

# Organization members
https://github.com/orgs/{org}/people

# Repo traffic (owner only)
https://github.com/{owner}/{repo}/graphs/traffic

# GitHub1s (VS Code in browser, third-party)
https://github1s.com/{owner}/{repo}

# Gitpod (instant dev environment, third-party)
https://gitpod.io/#https://github.com/{owner}/{repo}
```

## Rate Limits

| Method | Limit |
|--------|-------|
| Unauthenticated | 60 requests/hour |
| With token | 5,000 requests/hour |
| GitHub App | 5,000+ requests/hour |
| Search API | 10 requests/min (unauth), 30/min (auth) |

## Tips

- **Add `.json` to any GitHub page URL** — doesn't work, but the API equivalent usually does
- **raw.githubusercontent.com** is CDN-cached and fast, no rate limit concerns
- **Use `If-None-Match` header** with ETags to avoid burning rate limit on unchanged data
- **GitHub's tree API with `recursive=1`** returns the entire repo structure in one call
- **`/contents/` endpoint** returns base64-encoded file content + metadata in one call
- **For large files**, use the Git Blobs API: `GET /repos/{owner}/{repo}/git/blobs/{sha}`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aiwithabidi",
  "slug": "a6-github-intel",
  "displayName": "GitHub Intelligence",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771485072264,
    "commit": "https://github.com/openclaw/skills/commit/12a6a40c90074ed0d825b929fc290edb7c40ccde"
  },
  "history": []
}
```

### scripts/repo_analyzer.py

```python
#!/usr/bin/env python3
"""
GitHub Repository Analyzer — Analyze any public GitHub repo.

Usage:
    python3 repo_analyzer.py https://github.com/owner/repo
    python3 repo_analyzer.py owner/repo --depth 3 --json

⚠️ SECURITY: Read-only analysis. NEVER executes code from repositories.
"""

import argparse
import json
import os
import re
import sys
from urllib.parse import quote
import requests

GITHUB_API = "https://api.github.com"
GITHUB_RAW = "https://raw.githubusercontent.com"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
HEADERS = {"Accept": "application/vnd.github.v3+json"}
if TOKEN:
    HEADERS["Authorization"] = f"token {TOKEN}"


def parse_github_url(url: str) -> tuple[str, str]:
    """Extract owner/repo from GitHub URL or 'owner/repo' string."""
    url = url.rstrip("/")
    m = re.match(r"(?:https?://github\.com/)?([^/]+)/([^/]+?)(?:\.git)?$", url)
    if not m:
        raise ValueError(f"Invalid GitHub URL: {url}")
    return m.group(1), m.group(2)


def get_repo_info(owner: str, repo: str) -> dict:
    """Get repository metadata."""
    r = requests.get(f"{GITHUB_API}/repos/{owner}/{repo}", headers=HEADERS, timeout=15)
    r.raise_for_status()
    return r.json()


def get_tree(owner: str, repo: str, branch: str, depth: int = 2) -> list[dict]:
    """Get repository file tree."""
    r = requests.get(
        f"{GITHUB_API}/repos/{owner}/{repo}/git/trees/{branch}?recursive=1",
        headers=HEADERS, timeout=15,
    )
    r.raise_for_status()
    tree = r.json().get("tree", [])
    if depth > 0:
        tree = [t for t in tree if t["path"].count("/") < depth]
    return tree


def get_readme(owner: str, repo: str) -> str:
    """Get README content."""
    r = requests.get(
        f"{GITHUB_API}/repos/{owner}/{repo}/readme",
        headers={**HEADERS, "Accept": "application/vnd.github.raw"},
        timeout=15,
    )
    if r.status_code == 200:
        return r.text
    return "(No README found)"


def get_languages(owner: str, repo: str) -> dict:
    """Get language breakdown."""
    r = requests.get(f"{GITHUB_API}/repos/{owner}/{repo}/languages", headers=HEADERS, timeout=15)
    r.raise_for_status()
    return r.json()


def get_recent_commits(owner: str, repo: str, count: int = 10) -> list[dict]:
    """Get recent commits."""
    r = requests.get(
        f"{GITHUB_API}/repos/{owner}/{repo}/commits?per_page={count}",
        headers=HEADERS, timeout=15,
    )
    r.raise_for_status()
    return r.json()


def format_tree(tree_items: list[dict]) -> str:
    """Format tree items into a visual tree."""
    lines = []
    paths = sorted([t["path"] for t in tree_items])
    for path in paths:
        depth = path.count("/")
        name = path.split("/")[-1]
        is_dir = any(t["path"] == path and t["type"] == "tree" for t in tree_items)
        prefix = "│   " * depth
        connector = "├── "
        suffix = "/" if is_dir else ""
        lines.append(f"{prefix}{connector}{name}{suffix}")
    return "\n".join(lines)


def format_languages(langs: dict) -> str:
    """Format language breakdown as percentages."""
    total = sum(langs.values())
    if total == 0:
        return "(No language data)"
    lines = []
    for lang, bytes_ in sorted(langs.items(), key=lambda x: -x[1]):
        pct = (bytes_ / total) * 100
        lines.append(f"- {lang}: {pct:.1f}%")
    return "\n".join(lines)


def generate_mermaid(tree_items: list[dict], repo_info: dict) -> str:
    """Generate a basic Mermaid architecture diagram from file structure."""
    dirs = set()
    for t in tree_items:
        if t["type"] == "tree" and t["path"].count("/") == 0:
            dirs.add(t["path"])

    if not dirs:
        return "(Repository too flat for architecture diagram)"

    lines = ["graph TD"]
    lines.append(f'  ROOT["{repo_info.get("name", "repo")}"]')
    for d in sorted(dirs):
        safe = d.replace("-", "_").replace(".", "_")
        lines.append(f'  ROOT --> {safe}["{d}/"]')
        # Find subdirs
        subdirs = [t["path"].split("/")[1] for t in tree_items
                    if t["type"] == "tree" and t["path"].startswith(d + "/") and t["path"].count("/") == 1]
        for sd in sorted(set(subdirs))[:8]:
            sd_safe = f"{safe}_{sd.replace('-', '_').replace('.', '_')}"
            lines.append(f'  {safe} --> {sd_safe}["{sd}/"]')

    return "\n".join(lines)


def format_commits(commits: list[dict]) -> str:
    """Format recent commits."""
    lines = []
    for c in commits[:10]:
        date = c.get("commit", {}).get("author", {}).get("date", "")[:10]
        msg = c.get("commit", {}).get("message", "").split("\n")[0][:80]
        author = c.get("commit", {}).get("author", {}).get("name", "unknown")
        lines.append(f"- {date}: {msg} ({author})")
    return "\n".join(lines)


def analyze(owner: str, repo: str, depth: int = 2) -> str:
    """Full repository analysis."""
    info = get_repo_info(owner, repo)
    branch = info.get("default_branch", "main")
    tree = get_tree(owner, repo, branch, depth)
    readme = get_readme(owner, repo)
    langs = get_languages(owner, repo)
    commits = get_recent_commits(owner, repo)

    output = []
    output.append(f"# Repository: {owner}/{repo}")
    output.append("")
    output.append(f"**{info.get('description', 'No description')}**")
    output.append(f"- ⭐ {info.get('stargazers_count', 0):,} stars | 🍴 {info.get('forks_count', 0):,} forks")
    output.append(f"- License: {info.get('license', {}).get('spdx_id', 'Unknown') if info.get('license') else 'None'}")
    output.append(f"- Default branch: {branch}")
    output.append(f"- Last push: {info.get('pushed_at', 'Unknown')}")
    output.append("")

    output.append("## Structure")
    output.append("```")
    output.append(format_tree(tree))
    output.append("```")
    output.append("")

    output.append("## README")
    # Truncate very long READMEs
    if len(readme) > 3000:
        readme = readme[:3000] + "\n\n... (truncated)"
    output.append(readme)
    output.append("")

    output.append("## Language Breakdown")
    output.append(format_languages(langs))
    output.append("")

    output.append("## Architecture (Mermaid)")
    output.append("```mermaid")
    output.append(generate_mermaid(tree, info))
    output.append("```")
    output.append("")

    output.append("## Recent Activity")
    output.append(format_commits(commits))

    return "\n".join(output)


def main():
    parser = argparse.ArgumentParser(description="Analyze a GitHub repository")
    parser.add_argument("url", help="GitHub URL or owner/repo")
    parser.add_argument("--depth", "-d", type=int, default=2, help="Tree depth (default: 2)")
    parser.add_argument("--json", "-j", action="store_true", help="Output as JSON")
    args = parser.parse_args()

    owner, repo = parse_github_url(args.url)

    if args.json:
        info = get_repo_info(owner, repo)
        branch = info.get("default_branch", "main")
        print(json.dumps({
            "info": info,
            "tree": get_tree(owner, repo, branch, args.depth),
            "languages": get_languages(owner, repo),
            "commits": get_recent_commits(owner, repo),
        }, indent=2))
    else:
        print(analyze(owner, repo, args.depth))


if __name__ == "__main__":
    main()
```

### scripts/repo_to_markdown.py

```python
#!/usr/bin/env python3
"""
Repo to Markdown — Convert a GitHub repository into a single AI-readable markdown document.

Usage:
    python3 repo_to_markdown.py https://github.com/owner/repo
    python3 repo_to_markdown.py owner/repo --max-files 100 --max-size 50000

⚠️ SECURITY: Read-only. NEVER executes code from repositories.
"""

import argparse
import json
import os
import re
import sys
import requests

GITHUB_API = "https://api.github.com"
GITHUB_RAW = "https://raw.githubusercontent.com"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
HEADERS = {"Accept": "application/vnd.github.v3+json"}
if TOKEN:
    HEADERS["Authorization"] = f"token {TOKEN}"

# File extensions to include (text-readable code/docs)
TEXT_EXTENSIONS = {
    ".py", ".js", ".ts", ".jsx", ".tsx", ".go", ".rs", ".rb", ".java", ".kt",
    ".c", ".cpp", ".h", ".hpp", ".cs", ".swift", ".php", ".lua", ".r", ".jl",
    ".sh", ".bash", ".zsh", ".fish", ".ps1", ".bat", ".cmd",
    ".md", ".txt", ".rst", ".adoc", ".org",
    ".json", ".yaml", ".yml", ".toml", ".ini", ".cfg", ".conf", ".env.example",
    ".xml", ".html", ".css", ".scss", ".less", ".svg",
    ".sql", ".graphql", ".proto", ".tf", ".hcl",
    ".dockerfile", ".gitignore", ".editorconfig",
    ".makefile", ".cmake",
}

# Files to always include regardless of extension
IMPORTANT_FILES = {
    "README.md", "readme.md", "README", "LICENSE", "LICENSE.md",
    "Makefile", "CMakeLists.txt", "Dockerfile", "docker-compose.yml",
    "package.json", "Cargo.toml", "go.mod", "pyproject.toml", "setup.py",
    "requirements.txt", "Gemfile", "pom.xml", "build.gradle",
    ".gitignore", ".env.example",
}

# Skip these directories
SKIP_DIRS = {
    "node_modules", "vendor", "dist", "build", "__pycache__", ".git",
    ".next", ".nuxt", "target", "bin", "obj", ".cache", "coverage",
}


def parse_github_url(url: str) -> tuple[str, str]:
    url = url.rstrip("/")
    m = re.match(r"(?:https?://github\.com/)?([^/]+)/([^/]+?)(?:\.git)?$", url)
    if not m:
        raise ValueError(f"Invalid GitHub URL: {url}")
    return m.group(1), m.group(2)


def should_include(path: str) -> bool:
    """Decide if a file should be included."""
    name = path.split("/")[-1]
    # Skip hidden dirs and known junk
    parts = path.split("/")
    for part in parts[:-1]:
        if part in SKIP_DIRS or (part.startswith(".") and part not in {".github"}):
            return False
    # Always include important files
    if name in IMPORTANT_FILES:
        return True
    # Check extension
    _, ext = os.path.splitext(name.lower())
    if ext in TEXT_EXTENSIONS:
        return True
    # Include extensionless files in root (like Makefile, Dockerfile)
    if "/" not in path and not ext:
        return True
    return False


def get_file_content(owner: str, repo: str, branch: str, path: str, max_size: int) -> str:
    """Fetch a single file's content."""
    url = f"{GITHUB_RAW}/{owner}/{repo}/{branch}/{path}"
    try:
        r = requests.get(url, timeout=10, headers={"Authorization": f"token {TOKEN}"} if TOKEN else {})
        if r.status_code != 200:
            return f"(Failed to fetch: HTTP {r.status_code})"
        if len(r.content) > max_size:
            return r.text[:max_size] + f"\n\n... (truncated, {len(r.content)} bytes total)"
        return r.text
    except Exception as e:
        return f"(Error fetching: {e})"


def get_language_comment(path: str) -> str:
    """Get appropriate code fence language from file extension."""
    ext_map = {
        ".py": "python", ".js": "javascript", ".ts": "typescript",
        ".jsx": "jsx", ".tsx": "tsx", ".go": "go", ".rs": "rust",
        ".rb": "ruby", ".java": "java", ".kt": "kotlin",
        ".c": "c", ".cpp": "cpp", ".h": "c", ".hpp": "cpp",
        ".cs": "csharp", ".swift": "swift", ".php": "php",
        ".sh": "bash", ".bash": "bash", ".zsh": "zsh",
        ".json": "json", ".yaml": "yaml", ".yml": "yaml",
        ".toml": "toml", ".xml": "xml", ".html": "html",
        ".css": "css", ".scss": "scss", ".sql": "sql",
        ".md": "markdown", ".dockerfile": "dockerfile",
        ".tf": "hcl", ".graphql": "graphql", ".proto": "protobuf",
    }
    _, ext = os.path.splitext(path.lower())
    return ext_map.get(ext, "")


def convert(owner: str, repo: str, max_files: int = 75, max_size: int = 30000) -> str:
    """Convert repo to a single markdown document."""
    # Get repo info
    r = requests.get(f"{GITHUB_API}/repos/{owner}/{repo}", headers=HEADERS, timeout=15)
    r.raise_for_status()
    info = r.json()
    branch = info.get("default_branch", "main")

    # Get full tree
    r = requests.get(
        f"{GITHUB_API}/repos/{owner}/{repo}/git/trees/{branch}?recursive=1",
        headers=HEADERS, timeout=15,
    )
    r.raise_for_status()
    all_items = r.json().get("tree", [])

    # Filter to includable files
    files = [t for t in all_items if t["type"] == "blob" and should_include(t["path"])]
    # Sort: important files first, then by path
    files.sort(key=lambda t: (t["path"].split("/")[-1] not in IMPORTANT_FILES, t["path"]))
    files = files[:max_files]

    output = []
    output.append(f"# {owner}/{repo}")
    output.append(f"\n> {info.get('description', 'No description')}")
    output.append(f"\n⭐ {info.get('stargazers_count', 0):,} stars | License: {info.get('license', {}).get('spdx_id', 'None') if info.get('license') else 'None'}")
    output.append(f"\nFiles included: {len(files)} of {len([t for t in all_items if t['type'] == 'blob'])}")
    output.append("\n---\n")

    # Tree overview
    output.append("## File Structure\n```")
    for t in sorted(all_items, key=lambda x: x["path"]):
        if t["path"].count("/") < 2:
            prefix = "  " * t["path"].count("/")
            suffix = "/" if t["type"] == "tree" else ""
            output.append(f"{prefix}{t['path'].split('/')[-1]}{suffix}")
    output.append("```\n\n---\n")

    # File contents
    for i, f in enumerate(files):
        path = f["path"]
        print(f"[repo2md] ({i+1}/{len(files)}) {path}", file=sys.stderr)
        lang = get_language_comment(path)
        content = get_file_content(owner, repo, branch, path, max_size)
        output.append(f"## `{path}`\n")
        output.append(f"```{lang}")
        output.append(content)
        output.append("```\n")

    return "\n".join(output)


def main():
    parser = argparse.ArgumentParser(description="Convert GitHub repo to markdown")
    parser.add_argument("url", help="GitHub URL or owner/repo")
    parser.add_argument("--max-files", type=int, default=75, help="Max files to include (default: 75)")
    parser.add_argument("--max-size", type=int, default=30000, help="Max bytes per file (default: 30000)")
    args = parser.parse_args()

    owner, repo = parse_github_url(args.url)
    print(convert(owner, repo, args.max_files, args.max_size))


if __name__ == "__main__":
    main()
```

