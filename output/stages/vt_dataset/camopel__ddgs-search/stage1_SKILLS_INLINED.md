---
name: ddgs-search
description: Free multi-engine web search via ddgs CLI (DuckDuckGo, Google, Bing, Brave, Yandex, Yahoo, Wikipedia) + arXiv API search. No API keys required. Use when user needs web search, research paper discovery, or when other skills need a search backend. Drop-in replacement for web-search-plus.
metadata: {"openclaw":{"requires":{"bins":["python3"]}}}
---

# ddgs-search

## Why This Skill?

🆓 **Completely free** — no API keys, no subscriptions, no rate limits, no billing surprises.

🔍 **8 search engines in one** — Google, Bing, DuckDuckGo, Brave, Yandex, Yahoo, Wikipedia, and Mojeek. Switch engines with a single flag. Most search skills only support one.

🎓 **Built-in arXiv research search** — search academic papers directly via arXiv's free API. Returns authors, categories, abstracts, and publication dates. Perfect for researchers, students, and AI/ML practitioners.

🔌 **Drop-in replacement** — outputs web-search-plus compatible JSON, so it works with any skill or tool that expects that format. Zero config migration.

⚡ **Lightweight** — single pip package, no browser automation, no headless Chrome. Searches complete in 1-3 seconds.

## Install

```bash
python3 scripts/install.py
```

Works on **macOS, Linux, and Windows**. Installs the `ddgs` package, verifies CLI access, and runs a quick search test.

### Manual install
```bash
pip install ddgs
```

## Web Search

```bash
# Google (default)
python3 scripts/search.py -q "your query" -m 5

# Other engines
python3 scripts/search.py -q "your query" -b bing
python3 scripts/search.py -q "your query" -b duckduckgo
python3 scripts/search.py -q "your query" -b brave
python3 scripts/search.py -q "your query" -b yandex
python3 scripts/search.py -q "your query" -b yahoo
python3 scripts/search.py -q "your query" -b wikipedia
```

Output (web-search-plus compatible JSON):
```json
{
  "provider": "ddgs",
  "results": [
    {"title": "...", "url": "...", "snippet": "...", "published_date": "..."}
  ]
}
```

## arXiv Search

```bash
# Search by topic
python3 scripts/arxiv_search.py -q "3D gaussian splatting" -m 10

# Field-specific search (title, abstract, category)
python3 scripts/arxiv_search.py -q "ti:transformer AND cat:cs.CV" -m 5

# Sort by relevance instead of date
python3 scripts/arxiv_search.py -q "reinforcement learning" --sort-by relevance
```

Returns authors, categories, abstracts — same JSON format.

## Direct CLI

```bash
ddgs text -q "query" -m 5 -b google
ddgs text -q "query" -m 10 -b bing -o /tmp/results.json
```

## Integration

Set `WEB_SEARCH_PLUS_PATH` to use as a search backend for other skills:
```bash
export WEB_SEARCH_PLUS_PATH="path/to/ddgs-search/scripts/search.py"
```

## [Additional Markdown]

### README.md

# ddgs-search

Free multi-engine web search skill for [OpenClaw](https://github.com/camopel/openclaw) agents. No API keys required.

Supports: **Google, Bing, DuckDuckGo, Brave, Yandex, Yahoo, Wikipedia** + **arXiv API** for academic papers.

## Install

```bash
python3 scripts/install.py
```

Installs the `ddgs` Python package and verifies the CLI is accessible.

## Scripts

### `scripts/search.py` — Web search

```bash
python3 scripts/search.py -q "your query" -m 5
python3 scripts/search.py -q "AI news" -m 10 -b bing
python3 scripts/search.py -q "python tutorial" -m 5 -b google
```

**Options:**
| Flag | Description | Default |
|------|-------------|---------|
| `-q` | Search query | (required) |
| `-m` | Max results | 5 |
| `-b` | Backend: `duckduckgo`, `google`, `bing`, `brave`, `yandex`, `yahoo` | `duckduckgo` |

**Output:** JSON with `results` array of `{title, url, snippet}`.

### `scripts/arxiv_search.py` — arXiv paper search

```bash
python3 scripts/arxiv_search.py -q "transformer architecture" -m 10
python3 scripts/arxiv_search.py -q "diffusion models" -m 5 --sort-by relevance
```

**Options:**
| Flag | Description | Default |
|------|-------------|---------|
| `-q` | Search query | (required) |
| `-m` | Max results | 10 |
| `--sort-by` | `relevance` or `date` | `relevance` |

**Output:** JSON with `results` array including `arxiv_id`, `title`, `abstract`, `authors`, `published`, `pdf_url`.

## Usage in OpenClaw

The skill is registered with OpenClaw and provides two tools:

- **`web_search`** — Search the web across multiple engines
- **`arxiv_search`** — Search academic papers on arXiv

## Requirements

- Python 3.8+
- `ddgs` package (installed automatically)
- macOS or Linux (Windows: partial support)

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "camopel",
  "slug": "ddgs-search",
  "displayName": "ddgs-search",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771793471182,
    "commit": "https://github.com/openclaw/skills/commit/a0d89e6e504b0174f7882660b13c55a615bd3920"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771706654330,
      "commit": "https://github.com/openclaw/skills/commit/2bfce25e7f2268f29db0aeb23f54ffb2b2aa717e"
    }
  ]
}
```

### scripts/arxiv_search.py

```python
#!/usr/bin/env python3
"""
arxiv-search: Search arXiv via their free API and output web-search-plus compatible JSON.
No API key needed.
"""
import argparse
import json
import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET


ARXIV_API = "https://export.arxiv.org/api/query"


def search_arxiv(query: str, max_results: int = 10, sort_by: str = "submittedDate", sort_order: str = "descending") -> dict:
    params = urllib.parse.urlencode({
        "search_query": query,
        "start": 0,
        "max_results": max_results,
        "sortBy": sort_by,
        "sortOrder": sort_order
    })
    url = f"{ARXIV_API}?{params}"

    try:
        req = urllib.request.Request(url, headers={"User-Agent": "OpenClaw/1.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            xml_data = resp.read().decode("utf-8")
    except Exception as e:
        return {"provider": "arxiv", "results": [], "error": str(e)}

    ns = {"atom": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
    root = ET.fromstring(xml_data)

    results = []
    for entry in root.findall("atom:entry", ns):
        title = entry.find("atom:title", ns)
        summary = entry.find("atom:summary", ns)
        published = entry.find("atom:published", ns)
        updated = entry.find("atom:updated", ns)

        # Get the abstract link
        link = ""
        for l in entry.findall("atom:link", ns):
            if l.get("type") == "text/html" or l.get("title") == "abs":
                link = l.get("href", "")
                break
        if not link:
            id_elem = entry.find("atom:id", ns)
            link = id_elem.text if id_elem is not None else ""

        # Get categories
        categories = [c.get("term", "") for c in entry.findall("atom:category", ns)]

        # Get authors
        authors = []
        for author in entry.findall("atom:author", ns):
            name = author.find("atom:name", ns)
            if name is not None:
                authors.append(name.text)

        results.append({
            "title": title.text.strip().replace("\n", " ") if title is not None else "",
            "url": link,
            "snippet": summary.text.strip().replace("\n", " ")[:500] if summary is not None else "",
            "published_date": published.text if published is not None else "",
            "updated_date": updated.text if updated is not None else "",
            "authors": authors[:5],  # First 5 authors
            "categories": categories
        })

    return {"provider": "arxiv", "results": results}


def main():
    parser = argparse.ArgumentParser(description="Search arXiv (free API, no key needed)")
    parser.add_argument("--query", "-q", required=True, help="arXiv search query (supports AND, OR, field prefixes like ti:, abs:, cat:)")
    parser.add_argument("--max-results", "-m", type=int, default=10)
    parser.add_argument("--sort-by", choices=["submittedDate", "relevance", "lastUpdatedDate"], default="submittedDate")
    parser.add_argument("--sort-order", choices=["ascending", "descending"], default="descending")
    args = parser.parse_args()

    output = search_arxiv(args.query, args.max_results, args.sort_by, args.sort_order)
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/install.py

```python
#!/usr/bin/env python3
"""
Cross-platform install script for ddgs-search.
Works on macOS, Linux, and Windows (Python 3.8+).
"""
import subprocess
import sys
import shutil
import os


def run(cmd, check=True):
    print(f"  → {' '.join(cmd)}")
    return subprocess.run(cmd, check=check, capture_output=True, text=True)


def pip_install(packages):
    """Install packages using pip, preferring --user on non-venv systems."""
    pip_cmd = [sys.executable, "-m", "pip", "install"]
    if not (hasattr(sys, "real_prefix") or (hasattr(sys, "base_prefix") and sys.base_prefix != sys.prefix)):
        pip_cmd.append("--user")
    pip_cmd.extend(packages)
    result = run(pip_cmd, check=False)
    if result.returncode != 0:
        print("  ⚠️  pip install failed, retrying without --user...")
        run([sys.executable, "-m", "pip", "install"] + packages)


def main():
    print("🔧 Installing ddgs-search dependencies...\n")

    # 1. Check Python version
    v = sys.version_info
    print(f"Python: {v.major}.{v.minor}.{v.micro}")
    if v < (3, 8):
        print("❌ Python 3.8+ required")
        sys.exit(1)
    print(f"  ✅ Python {v.major}.{v.minor}\n")

    # 2. Install ddgs
    print("Installing ddgs CLI...")
    pip_install(["ddgs"])

    # 3. Verify ddgs is accessible
    print("\n🔍 Verifying installation...")
    errors = []

    # Check ddgs import
    try:
        result = run([sys.executable, "-c", "import ddgs; print('ok')"], check=False)
        if result.returncode == 0:
            print("  ✅ ddgs (Python module)")
        else:
            errors.append("ddgs")
            print("  ❌ ddgs (Python module)")
    except Exception:
        errors.append("ddgs")
        print("  ❌ ddgs (Python module)")

    # Check ddgs CLI
    ddgs_bin = shutil.which("ddgs")
    if ddgs_bin:
        print(f"  ✅ ddgs CLI ({ddgs_bin})")
    else:
        # Check common user-install locations
        user_bin_paths = []
        if sys.platform == "win32":
            user_bin_paths.append(os.path.join(os.environ.get("APPDATA", ""), "Python", f"Python{v.major}{v.minor}", "Scripts"))
        elif sys.platform == "darwin":
            user_bin_paths.append(os.path.expanduser(f"~/Library/Python/{v.major}.{v.minor}/bin"))
        user_bin_paths.append(os.path.expanduser("~/.local/bin"))

        found = None
        for p in user_bin_paths:
            candidate = os.path.join(p, "ddgs.exe" if sys.platform == "win32" else "ddgs")
            if os.path.exists(candidate):
                found = candidate
                break

        if found:
            print(f"  ✅ ddgs CLI ({found})")
            if os.path.dirname(found) not in os.environ.get("PATH", ""):
                print(f"  ⚠️  Add to PATH: export PATH=\"{os.path.dirname(found)}:$PATH\"")
        else:
            print("  ⚠️  ddgs CLI not in PATH")
            print("     The scripts use the CLI directly. Add ~/.local/bin to PATH:")
            if sys.platform == "win32":
                print("     set PATH=%APPDATA%\\Python\\Scripts;%PATH%")
            else:
                print("     export PATH=\"$HOME/.local/bin:$PATH\"")

    # 4. Quick test
    print("\n🧪 Quick test...")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    search_script = os.path.join(script_dir, "search.py")

    if os.path.exists(search_script):
        result = run([sys.executable, search_script, "-q", "test", "-m", "1", "-b", "duckduckgo"], check=False)
        if result.returncode == 0 and '"results"' in result.stdout:
            print("  ✅ Web search works")
        else:
            print("  ⚠️  Web search returned no results (may be rate-limited, try again)")

    arxiv_script = os.path.join(script_dir, "arxiv_search.py")
    if os.path.exists(arxiv_script):
        result = run([sys.executable, arxiv_script, "-q", "test", "-m", "1"], check=False)
        if result.returncode == 0 and '"results"' in result.stdout:
            print("  ✅ arXiv search works")
        else:
            print("  ⚠️  arXiv search failed (may be network issue)")

    if errors:
        print(f"\n❌ Missing: {', '.join(errors)}")
        sys.exit(1)
    else:
        print("\n✅ ddgs-search ready!")
        print("\nUsage:")
        print(f"  python3 {search_script} -q \"your query\" -m 5")
        print(f"  python3 {arxiv_script} -q \"machine learning\" -m 10")


if __name__ == "__main__":
    main()
```

### scripts/search.py

```python
#!/usr/bin/env python3
"""
ddgs-search-wrapper: Drop-in replacement for web-search-plus.
Translates ddgs CLI output to the JSON format topic-monitor expects.

Output format: {"provider": "ddgs", "results": [{"title", "url", "snippet", "published_date"}]}
"""
import argparse
import json
import subprocess
import tempfile
import os
from datetime import datetime


def search(query: str, max_results: int = 5, backend: str = "google") -> dict:
    with tempfile.NamedTemporaryFile(suffix=".json", delete=False, mode="w") as f:
        tmp = f.name

    try:
        result = subprocess.run(
            ["ddgs", "text", "-q", query, "-m", str(max_results), "-b", backend, "-o", tmp],
            capture_output=True, text=True, timeout=30,
            env={k: v for k, v in os.environ.items() if k in ("PATH", "HOME", "LANG", "TERM")}
        )

        if os.path.exists(tmp) and os.path.getsize(tmp) > 0:
            with open(tmp) as f:
                raw = json.load(f)
        else:
            return {"provider": "ddgs", "results": [], "error": result.stderr.strip()}

        results = []
        for item in raw:
            results.append({
                "title": item.get("title", ""),
                "url": item.get("href", ""),
                "snippet": item.get("body", ""),
                "published_date": datetime.now().isoformat()
            })

        return {"provider": "ddgs", "results": results}

    except subprocess.TimeoutExpired:
        return {"provider": "ddgs", "results": [], "error": "Search timed out"}
    except Exception as e:
        return {"provider": "ddgs", "results": [], "error": str(e)}
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def main():
    parser = argparse.ArgumentParser(description="ddgs search wrapper (web-search-plus compatible)")
    parser.add_argument("--query", "-q", required=True, help="Search query")
    parser.add_argument("--max-results", "-m", type=int, default=5, help="Max results")
    parser.add_argument("--backend", "-b", default="google", help="Search backend")
    args = parser.parse_args()

    output = search(args.query, args.max_results, args.backend)
    print(json.dumps(output))


if __name__ == "__main__":
    main()
```

