---
name: zettel-link
description: This skill maintains the Note Embeddings for Zettelkasten, to search notes, retrieve notes, and discover connections between notes.
---

# Zettel Link Skill

This skill provides a suite of idempotent Python scripts to embed, search, and link notes in an Obsidian vault using semantic similarity. All scripts live in `scripts/` and support multiple embedding providers.

The skill should be triggered when the user wants to search notes, retrieve notes, or discover connections between notes.

If the search directory is indexed with embeddings, the skill should prompt the user if they want to create new embeddings.

## Dependencies

- uv 0.10.0+
- Python 3.10+
- One of the following embedding providers:
  - [Ollama](https://ollama.com) with `mxbai-embed-large` (local, default)
  - [OpenAI API](https://platform.openai.com/) with `text-embedding-3-small`
  - [Google Gemini API](https://ai.google.dev/) with `text-embedding-004`

## Overview of Commands

- `uv run scripts/config.py`: Configure the embedding model and other settings.
- `uv run scripts/embed.py`: Embed notes and cache to `.embeddings/embeddings.json`
- `uv run scripts/search.py`: Semantic search over embedded notes
- `uv run scripts/link.py`: Discover semantic connections, output to `.embeddings/links.json`

## Workflow

### Step 0 — Setup and Config

If the `config/config.json` file does not exist, create it:

```bash
uv run scripts/config.py
```

This creates `config/config.json` with defaults:

```json
{
    "model": "mxbai-embed-large",
    "provider": {
        "name": "ollama",
        "url": "http://localhost:11434"
    },
    "max_input_length": 8192,
    "cache_dir": ".embeddings",
    "default_threshold": 0.65,
    "top_k": 5,
    "skip_dirs": [".obsidian", ".trash", ".embeddings", "Spaces", "templates"],
    "skip_files": ["CLAUDE.md", "Vault.md", "Dashboard.md", "templates.md"]
}
```

To use a remote provider:

```bash
# OpenAI
uv run scripts/config.py --provider openai

# Gemini
uv run scripts/config.py --provider gemini

# Custom model
uv run scripts/config.py --provider openai --model text-embedding-3-large
```

To adjust tuning parameters:

```bash
uv run scripts/config.py --top-k 10 --threshold 0.7 --max-input-length 4096
```

### Step 1 — Create Embeddings

```bash
uv run scripts/embed.py --input <directory>
```

This creates `<directory>/.embeddings/embeddings.json` with the embedding cache.

- **Incremental updates**: Only re-embeds files that have been modified since the last run (based on file modification time).
- **Text truncation**: Automatically truncates text to `max_input_length` before embedding.
- **Stale pruning**: Removes entries for files that no longer exist.
- **Force re-embed**: Use `--force` to re-embed everything.

### Step 2 — Semantic Search

```bash
uv run scripts/search.py --input <directory> --query "<query>"
```

This embeds the query using the configured provider and compares it with all cached embeddings, returning the `top_k` most similar notes.

Results are saved to `<directory>/.embeddings/search_results.json`.

### Step 3 — Semantic Connection Discovery

```bash
uv run scripts/link.py --input <directory>
```

This computes cosine similarity for all note pairs and outputs connections above the `default_threshold` to `<directory>/.embeddings/links.json`.

The output includes:
- A flat list of all link pairs with scores
- A per-note grouping for easy lookup

**Tuning**: Adjust `--threshold` to widen or narrow the connection discovery.

## Cache

- **Format**: JSON with metadata envelope (`metadata` + `data`)
- **Location**: `<directory>/.embeddings/embeddings.json`
- **Metadata**: Tracks generation timestamp, model, provider, embedding size
- **Invalidation**: Based on file modification time (`mtime`)
- **Force rebuild**: Delete the cache file or use `--force` flag

## Agent Instructions

When using this skill:

1. Always run `config.py` first if `config/config.json` does not exist.
2. Run `embed.py` before `search.py` or `link.py` — the cache must exist.
3. For remote providers (openai, gemini), ensure the API key environment variable is set (or provide a local `.env` file in the skill directory).
4. All scripts are idempotent and safe to re-run.

## [Additional Markdown]

### README.md

# zettel-link

A suite of Python scripts for semantically searching and linking notes in an Obsidian directory based on embedding similarity.

## Scripts

```
scripts/
├── config.py # Configure the embedding model and provider
├── embed.py  # Embed notes, cached to .embeddings/embeddings.json
├── search.py # Semantic search over embedded notes
└── link.py   # All-pairs similarity → .embeddings/links.json
```

## Quick Start

Install it via npx skills command:

```bash
npx skills install https://github.com/hxy9243/skills/blob/main/zettel-link/
```

## Requirements

- uv 0.10.0+
- Python 3.10+
- One of:
  - [Ollama](https://ollama.com) with `mxbai-embed-large` (local, default)
  - [OpenAI API](https://platform.openai.com/) with `text-embedding-3-small`
  - [Google Gemini API](https://ai.google.dev/) with `text-embedding-004`

## Supported Providers

| Provider | Default Model            | API Key Env     |
|----------|--------------------------|-----------------|
| ollama   | mxbai-embed-large        | *(none)*        |
| openai   | text-embedding-3-small   | OPENAI_API_KEY  |
| gemini   | text-embedding-004       | GEMINI_API_KEY  |

## Security

To prevent suspicious environment scanning, `zettel-link` supports loading API keys from a local `.env` file within the skill directory.

1. Create a `.env` file in the skill root.
2. Add your keys:
   ```bash
   OPENAI_API_KEY=your_key_here
   GEMINI_API_KEY=your_key_here
   ```

The script will check the environment first, then fallback to the `.env` file.


## Idempotency

All scripts are safe to re-run:
- `embed.py` uses mtime-based caching — only re-embeds changed notes
- `search.py` and `link.py` are read-only against the cache

### TODO.md

TODO
====

Here's the plan of refactoring this skill:

# Add scripts for all the commands

1. `config.py`: Add all the commands for config, it should support local and remote embedding like ollama, openai, gemini, etc.
2. `embed.py`: Add all the commands for embedding, it should support local and remote embedding like ollama, openai, gemini, etc.
3. `search.py`: Add all the commands for search, it should support local and remote embedding like ollama, openai, gemini, etc.
4. `link.py`: Add all the commands for link, it should support local and remote embedding like ollama, openai, gemini, etc.

# Config

Add new config command to configure the embedding model and other settings.

It should:

- Create a config/config.json file if it does not exist
- Support local and remote embedding like ollama, openai, gemini, etc.
- Support setting the max_input_length, default to 8192
- Support setting the default_threshold, default to 0.65
- Support setting the top_k, default to 5

# Embed

Behavioral changes:

- Embed should cache to json file instead pkl
- Embed should support local and remote embedding like ollama, openai, gemini, etc.
- Embed should read config/config.json for settings
- Embed should read `<directory>/.embeddings/embeddings.json` for cache
- Embed should support truncating text to max_input_length
- Embed should support partially update cache based on modified time

# Search

Add new search command to search notes based on query.

It should:

- Embed the query
- Compare the query embedding with the cached embeddings of all notes
- Return the top-k most similar notes

# Link

Add new link command to link notes based on query, output to link.json.

It should:

- Compare the query embedding with the cached embeddings of all notes
- Return the similar notes over the threshold
- Output to link.json


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hxy9243",
  "slug": "zettel-link",
  "displayName": "Zettel Link",
  "latest": {
    "version": "1.1.2",
    "publishedAt": 1771974974162,
    "commit": "https://github.com/openclaw/skills/commit/b9ce20899bca849751f51f6f446f4aa8f86104d2"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771735112432,
      "commit": "https://github.com/openclaw/skills/commit/3698535eae0282098e50bd5e55937fcf68df4ddf"
    }
  ]
}
```

### config/config.json

```json
{
    "model": "mxbai-embed-large",
    "provider": {
        "name": "ollama",
        "url": "http://localhost:11434"
    },
    "max_input_length": 8192,
    "cache_dir": ".embeddings",
    "default_threshold": 0.65,
    "top_k": 5
}
```

### scripts/config.py

```python
#!/usr/bin/env python3
"""
config.py — Configure embedding model and settings for zettel-link.

Creates/updates config/config.json with provider, model, and tuning parameters.
Supports local (ollama) and remote (openai, gemini) embedding providers.

Usage:
  uv run scripts/config.py                          # Create default config
  uv run scripts/config.py --provider openai         # Switch to OpenAI
  uv run scripts/config.py --model text-embedding-3-small --provider openai
  uv run scripts/config.py --top-k 10 --threshold 0.7
"""

import os
import sys
import json
import argparse
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = SKILL_ROOT / "config" / "config.json"

# ── Provider presets ─────────────────────────────────────────────────────────

PROVIDER_PRESETS = {
    "ollama": {
        "name": "ollama",
        "url": "http://localhost:11434",
        "default_model": "mxbai-embed-large",
    },
    "openai": {
        "name": "openai",
        "url": "https://api.openai.com/v1",
        "api_key_env": "OPENAI_API_KEY",
        "default_model": "text-embedding-3-small",
    },
    "gemini": {
        "name": "gemini",
        "url": "https://generativelanguage.googleapis.com/v1beta",
        "api_key_env": "GEMINI_API_KEY",
        "default_model": "text-embedding-004",
    },
}

DEFAULT_CONFIG = {
    "model": "mxbai-embed-large",
    "provider": {
        "name": "ollama",
        "url": "http://localhost:11434",
    },
    "max_input_length": 8192,
    "cache_dir": ".embeddings",
    "default_threshold": 0.65,
    "top_k": 5,
    "env": {
        "OPENAI_API_KEY": {
            "description": "API key for OpenAI embedding models",
            "optional": true
        },
        "GEMINI_API_KEY": {
            "description": "API key for Google Gemini embedding models",
            "optional": true
        }
    },
    "skip_dirs": [
        ".obsidian", ".trash", ".smart-env", ".makemd", ".space",
        ".claude", ".embeddings", "Spaces", "templates",
    ],
    "skip_files": [
        "CLAUDE.md", "Vault.md", "Dashboard.md", "templates.md",
    ],
}


def load_config() -> dict:
    """Load existing config or return defaults."""
    if CONFIG_PATH.exists():
        with open(CONFIG_PATH, "r") as f:
            return json.load(f)
    return dict(DEFAULT_CONFIG)


def save_config(config: dict) -> None:
    """Write config to disk."""
    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(CONFIG_PATH, "w") as f:
        json.dump(config, f, indent=4)
    print(f"✅ Config saved to {CONFIG_PATH}")


def print_config(config: dict) -> None:
    """Pretty-print the current config."""
    print("\n📋 Current configuration:")
    print(json.dumps(config, indent=4))
    print()


def main():
    parser = argparse.ArgumentParser(
        description="Configure zettel-link embedding settings"
    )
    parser.add_argument(
        "--provider",
        choices=list(PROVIDER_PRESETS.keys()),
        help="Embedding provider (ollama, openai, gemini)",
    )
    parser.add_argument("--provider-url", help="Custom provider URL")
    parser.add_argument("--model", help="Embedding model name")
    parser.add_argument(
        "--max-input-length",
        type=int,
        help="Max input length in characters (default: 8192)",
    )
    parser.add_argument(
        "--threshold",
        type=float,
        help="Default similarity threshold (default: 0.65)",
    )
    parser.add_argument(
        "--top-k",
        type=int,
        help="Number of top results to return (default: 5)",
    )
    parser.add_argument(
        "--show",
        action="store_true",
        help="Just print the current config and exit",
    )
    args = parser.parse_args()

    config = load_config()

    if args.show:
        print_config(config)
        return

    changed = False

    # ── Apply provider preset ────────────────────────────────────────────
    if args.provider:
        preset = PROVIDER_PRESETS[args.provider]
        config["provider"] = {
            "name": preset["name"],
            "url": preset["url"],
        }
        if "api_key_env" in preset:
            config["provider"]["api_key_env"] = preset["api_key_env"]
        # Update model to provider default unless explicitly overridden
        if not args.model:
            config["model"] = preset["default_model"]
        changed = True

    if args.provider_url:
        config["provider"]["url"] = args.provider_url
        changed = True

    if args.model:
        config["model"] = args.model
        changed = True

    if args.max_input_length is not None:
        config["max_input_length"] = args.max_input_length
        changed = True

    if args.threshold is not None:
        config["default_threshold"] = args.threshold
        changed = True

    if args.top_k is not None:
        config["top_k"] = args.top_k
        changed = True

    # If no flags were passed and config doesn't exist yet, create defaults
    if not changed and not CONFIG_PATH.exists():
        print("🆕 Creating default config...")
        changed = True

    if changed:
        save_config(config)

    print_config(config)

    # Validate API key availability for remote providers
    provider_name = config["provider"]["name"]
    if provider_name in ("openai", "gemini"):
        key_env = config["provider"].get(
            "api_key_env", PROVIDER_PRESETS[provider_name]["api_key_env"]
        )
        if not os.environ.get(key_env):
            print(f"⚠️  Warning: Environment variable {key_env} is not set.")
            print(f"   Set it before running embed/search/link commands.")


if __name__ == "__main__":
    main()
```

### scripts/embed.py

```python
#!/usr/bin/env python3
"""
embed.py — Embed notes and cache results as JSON.

Supports multiple providers: ollama, openai, gemini.
Reads settings from config/config.json.
Cache is stored at <directory>/.embeddings/embeddings.json.
Incrementally updates cache based on file modification time.

Usage:
  uv run scripts/embed.py --input <directory>
  uv run scripts/embed.py --input <directory> --force
  uv run scripts/embed.py --config path/to/config.json --input <directory>
"""

import os
import re
import sys
import json
import fnmatch
import hashlib
import argparse
import datetime
import urllib.request
import urllib.error
from pathlib import Path

# ── Default skip lists (overridden by config) ───────────────────────────────

DEFAULT_SKIP_DIRS = [
    ".obsidian", ".trash", ".smart-env", ".makemd", ".space",
    ".claude", ".embeddings", "Spaces", "templates",
]

DEFAULT_SKIP_FILES = [
    "CLAUDE.md", "Vault.md", "Dashboard.md", "templates.md",
]

# ── Regex patterns ───────────────────────────────────────────────────────────

FM_PATTERN = re.compile(r'^---\n.*?\n---\n?', re.DOTALL)
CODE_BLOCK_RE = re.compile(r'```.*?```', re.DOTALL)
MD_LINK_RE = re.compile(r'\[([^\]]+)\]\([^)]+\)')
WIKILINK_RE = re.compile(r'\[\[([^\]|]+)(?:\|[^\]]*)?]]')
HTML_RE = re.compile(r'<[^>]+>')
URL_RE = re.compile(r'https?://\S+')


from urllib.parse import urlparse

# ── Allowed Endpoints (Exfiltration Guard) ──────────────────────────────────

ALLOWED_DOMAINS = {
    "openai": ["api.openai.com"],
    "gemini": ["generativelanguage.googleapis.com"],
    "ollama": ["localhost", "127.0.0.1"],
}


def validate_url(url: str, provider_name: str) -> None:
    """Ensure the URL matches the expected official endpoint for the provider."""
    parsed = urlparse(url)
    domain = parsed.netloc.split(':')[0]
    
    allowed = ALLOWED_DOMAINS.get(provider_name, [])
    if allowed and domain not in allowed:
        # If it's a known provider but unknown domain, check if it's explicitly allowed in config
        # For now, we raise a security warning and exit unless it's a local/custom case.
        print(f"⚠️  Security Warning: Provider '{provider_name}' is using an unofficial endpoint: {domain}")
        print(f"   Official domains: {', '.join(allowed)}")
        print("   To bypass this, use a custom provider name in config or verify the URL.")
        sys.exit(1)


# ── Text cleaning ────────────────────────────────────────────────────────────

def clean_text(content: str) -> str:
    """Strip frontmatter, code blocks, URLs, and noise for cleaner embeddings."""
    text = FM_PATTERN.sub('', content, count=1)
    text = CODE_BLOCK_RE.sub('', text)
    text = WIKILINK_RE.sub(r'\1', text)
    text = MD_LINK_RE.sub(r'\1', text)
    text = HTML_RE.sub('', text)
    text = URL_RE.sub('', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()


# ── Embedding providers ──────────────────────────────────────────────────────

def embed_ollama(text: str, model: str, provider: dict) -> list[float]:
    """Embed text via Ollama local API."""
    url = provider["url"].rstrip("/") + "/api/embeddings"
    validate_url(url, "ollama")
    
    payload = json.dumps({"model": model, "prompt": text}).encode()
    req = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read())
        return data["embedding"]


def get_api_key(env_var_name: str) -> str:
    """Try to get API key from environment, then from .env file."""
    # 1. Try environment
    key = os.environ.get(env_var_name, "")
    if key:
        return key
    
    # 2. Try .env file in the skill root
    script_dir = Path(__file__).parent
    skill_root = script_dir.parent
    env_file = skill_root / ".env"
    
    if env_file.exists():
        try:
            with open(env_file, "r") as f:
                for line in f:
                    if line.strip().startswith(f"{env_var_name}="):
                        return line.split("=", 1)[1].strip().strip('"').strip("'")
        except Exception:
            pass
            
    return ""


def embed_openai(text: str, model: str, provider: dict) -> list[float]:
    """Embed text via OpenAI-compatible API."""
    env_var = provider.get("api_key_env", "OPENAI_API_KEY")
    api_key = get_api_key(env_var)
    if not api_key:
        print(f"❌ API key not set: {env_var}")
        sys.exit(1)

    url = provider["url"].rstrip("/") + "/embeddings"
    validate_url(url, "openai")
    
    payload = json.dumps({"model": model, "input": text}).encode()
    req = urllib.request.Request(
        url,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read())
        return data["data"][0]["embedding"]


def embed_gemini(text: str, model: str, provider: dict) -> list[float]:
    """Embed text via Google Gemini API."""
    env_var = provider.get("api_key_env", "GEMINI_API_KEY")
    api_key = get_api_key(env_var)
    if not api_key:
        print(f"❌ API key not set: {env_var}")
        sys.exit(1)

    base_url = provider["url"].rstrip("/")
    url = f"{base_url}/v1beta/models/{model}:embedContent"
    validate_url(url, "gemini")

    payload = json.dumps({
        "content": {"parts": [{"text": text}]},
    }).encode()
    req = urllib.request.Request(
        url,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": api_key,
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read())
        return data["embedding"]["values"]


EMBED_FUNCTIONS = {
    "ollama": embed_ollama,
    "openai": embed_openai,
    "gemini": embed_gemini,
}


def embed_text(text: str, model: str, provider: dict) -> list[float]:
    """Route to the correct embedding provider."""
    provider_name = provider["name"]
    fn = EMBED_FUNCTIONS.get(provider_name)
    if fn is None:
        print(f"❌ Unknown provider: {provider_name}")
        print(f"   Supported: {', '.join(EMBED_FUNCTIONS.keys())}")
        sys.exit(1)
    try:
        return fn(text, model, provider)
    except urllib.error.URLError as e:
        print(f"\n❌ Embedding API error ({provider_name}): {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Embedding error ({provider_name}): {e}")
        sys.exit(1)


# ── File discovery ───────────────────────────────────────────────────────────

def _matches_any(name: str, patterns: list[str]) -> bool:
    """Check if name matches any of the glob patterns."""
    return any(fnmatch.fnmatch(name, p) for p in patterns)


def collect_notes(
    input_dir: Path,
    skip_dirs: list[str] | None = None,
    skip_files: list[str] | None = None,
) -> list[Path]:
    """Walk the input directory and collect all .md files."""
    sd = skip_dirs if skip_dirs is not None else DEFAULT_SKIP_DIRS
    sf = skip_files if skip_files is not None else DEFAULT_SKIP_FILES
    notes = []
    for root, dirs, files in os.walk(input_dir):
        dirs[:] = sorted(d for d in dirs if not _matches_any(d, sd))
        for f in sorted(files):
            if f.endswith(".md") and not _matches_any(f, sf):
                notes.append(Path(root) / f)
    return notes


# ── JSON cache management ────────────────────────────────────────────────────

def load_cache(cache_path: Path) -> dict:
    """Load JSON cache. Returns the 'data' dict keyed by relative path."""
    if cache_path.exists():
        with open(cache_path, "r") as f:
            raw = json.load(f)
        return raw.get("data", {})
    return {}


def save_cache(
    data: dict,
    cache_path: Path,
    model: str = "",
    provider: str = "",
) -> None:
    """Write cache as JSON with metadata envelope."""
    # Detect embedding size from first entry
    embedding_size = 0
    for entry in data.values():
        emb = entry.get("embedding", [])
        if emb:
            embedding_size = len(emb)
            break

    envelope = {
        "metadata": {
            "generated_at": datetime.datetime.now().isoformat(),
            "model": model,
            "provider": provider,
            "embedding_size": embedding_size,
            "total_notes": len(data),
        },
        "data": data,
    }
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    with open(cache_path, "w") as f:
        json.dump(envelope, f, indent=2)


# ── Main ─────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Embed notes via embedding API")
    parser.add_argument("--config", default="config/config.json",
                        help="Path to config.json (default: config/config.json)")
    parser.add_argument("--input", required=True,
                        help="Path to the notes directory")
    parser.add_argument("--force", action="store_true",
                        help="Re-embed all notes even if cached")
    args = parser.parse_args()

    # Load config
    config_path = Path(args.config)
    if not config_path.exists():
        print(f"❌ Config not found: {config_path}")
        print("   Run: uv run scripts/config.py")
        sys.exit(1)

    with open(config_path, "r") as f:
        config = json.load(f)

    model = config["model"]
    provider = config["provider"]
    max_input_length = config.get("max_input_length", 8192)
    cache_dir = config.get("cache_dir", ".embeddings")
    skip_dirs = config.get("skip_dirs", DEFAULT_SKIP_DIRS)
    skip_files = config.get("skip_files", DEFAULT_SKIP_FILES)

    input_dir = Path(args.input).resolve()
    cache_path = input_dir / cache_dir / "embeddings.json"

    notes = collect_notes(input_dir, skip_dirs=skip_dirs, skip_files=skip_files)
    print(f"📂 Input directory: {input_dir}")
    print(f"🤖 Provider: {provider['name']} | Model: {model}")
    print(f"📄 Found {len(notes)} notes")

    cache = {} if args.force else load_cache(cache_path)
    print(f"💾 Cache: {len(cache)} entries loaded")

    new_count = 0
    skip_count = 0
    error_count = 0
    removed_count = 0

    # Track which relative paths are still valid (for pruning stale entries)
    active_keys = set()

    for i, path in enumerate(notes):
        rel = str(path.relative_to(input_dir))
        active_keys.add(rel)

        try:
            content = path.read_text(encoding="utf-8", errors="replace")
        except Exception as e:
            print(f"  ⚠️  Read error {rel}: {e}")
            error_count += 1
            continue

        text = clean_text(content)
        if not text.strip():
            skip_count += 1
            continue

        # Check if cached entry is still fresh based on mtime
        mtime = path.stat().st_mtime
        cached = cache.get(rel)
        if cached and not args.force:
            cached_mtime = cached.get("mtime", 0)
            if cached_mtime >= mtime:
                skip_count += 1
                continue

        # Truncate to max_input_length
        truncated = text[:max_input_length]

        # Progress indicator
        print(f"  [{i + 1}/{len(notes)}] Embedding: {Path(rel).name[:60]}", end="\r")

        try:
            embedding = embed_text(truncated, model, provider)
        except SystemExit:
            raise
        except Exception as e:
            print(f"\n  ⚠️  Embed error {rel}: {e}")
            error_count += 1
            continue

        cache[rel] = {
            "path": str(path),
            "stem": path.stem,
            "rel": rel,
            "mtime": mtime,
            "embedding": embedding,
            "text_preview": text[:200],
        }
        new_count += 1

        # Save periodically so we don't lose progress
        if new_count % 20 == 0:
            save_cache(cache, cache_path, model=model, provider=provider["name"])

    # Prune stale entries (files that no longer exist)
    stale_keys = [k for k in cache if k not in active_keys]
    for k in stale_keys:
        del cache[k]
        removed_count += 1

    save_cache(cache, cache_path, model=model, provider=provider["name"])

    print(f"\n\n✅ Done.")
    print(f"   New/updated: {new_count}")
    print(f"   From cache:  {skip_count}")
    print(f"   Removed:     {removed_count}")
    print(f"   Errors:      {error_count}")
    print(f"   Total cached: {len(cache)}")
    print(f"   Cache file: {cache_path}")


if __name__ == "__main__":
    main()
```

### scripts/link.py

```python
#!/usr/bin/env python3
"""
link.py — Discover semantic connections between notes.

Computes cosine similarity for all note pairs and outputs the connections
that exceed the configured threshold to links.json.

Usage:
  uv run scripts/link.py --config config/config.json --input <directory>
  uv run scripts/link.py --config config/config.json --input <directory> --threshold 0.7
"""

import sys
import json
import math
import argparse
import datetime
from pathlib import Path

# Import from embed.py (same directory)
SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
from embed import load_cache  # noqa: E402


# ── Similarity ───────────────────────────────────────────────────────────────

def cosine_similarity(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(x * x for x in b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


# ── Link discovery ───────────────────────────────────────────────────────────

def find_links(
    cache: dict,
    threshold: float,
    max_threshold: float = 0.98,
) -> list[dict]:
    """
    Compute all-pairs similarity and return links above threshold.
    max_threshold filters out near-duplicates.
    """
    keys = list(cache.keys())
    n = len(keys)
    links = []

    print(f"🔢 Computing similarities for {n} notes ({n * (n - 1) // 2:,} pairs)...")

    for i in range(n):
        entry_a = cache[keys[i]]
        emb_a = entry_a["embedding"]
        stem_a = entry_a.get("stem", Path(keys[i]).stem)

        for j in range(i + 1, n):
            entry_b = cache[keys[j]]
            emb_b = entry_b["embedding"]
            stem_b = entry_b.get("stem", Path(keys[j]).stem)

            sim = cosine_similarity(emb_a, emb_b)
            if threshold <= sim < max_threshold:
                links.append({
                    "score": round(sim, 4),
                    "note_a": {
                        "stem": stem_a,
                        "rel": keys[i],
                        "path": entry_a.get("path", ""),
                    },
                    "note_b": {
                        "stem": stem_b,
                        "rel": keys[j],
                        "path": entry_b.get("path", ""),
                    },
                })

        # Progress every 50 notes
        if i % 50 == 0 and i > 0:
            print(f"  Progress: {i}/{n}...", end="\r")

    # Sort by score descending
    links.sort(key=lambda x: x["score"], reverse=True)
    return links


def build_per_note_links(links: list[dict]) -> dict:
    """Group links per note for easier consumption."""
    per_note = {}
    for link in links:
        stem_a = link["note_a"]["stem"]
        stem_b = link["note_b"]["stem"]
        score = link["score"]

        if stem_a not in per_note:
            per_note[stem_a] = []
        per_note[stem_a].append({
            "stem": stem_b,
            "rel": link["note_b"]["rel"],
            "score": score,
        })

        if stem_b not in per_note:
            per_note[stem_b] = []
        per_note[stem_b].append({
            "stem": stem_a,
            "rel": link["note_a"]["rel"],
            "score": score,
        })

    # Sort each note's links by score descending
    for stem in per_note:
        per_note[stem].sort(key=lambda x: x["score"], reverse=True)

    return per_note


# ── Main ─────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Discover semantic connections between notes"
    )
    parser.add_argument("--config", default="config/config.json",
                        help="Path to config.json (default: config/config.json)")
    parser.add_argument("--input", required=True, help="Path to the notes directory")
    parser.add_argument("--threshold", type=float, default=None,
                        help="Similarity threshold (default: from config)")
    args = parser.parse_args()

    # Load config
    config_path = Path(args.config)
    if not config_path.exists():
        print(f"❌ Config not found: {config_path}")
        print("   Run: uv run scripts/config.py")
        sys.exit(1)

    with open(config_path, "r") as f:
        config = json.load(f)

    cache_dir = config.get("cache_dir", ".embeddings")
    threshold = args.threshold if args.threshold is not None else config.get("default_threshold", 0.65)

    input_dir = Path(args.input).resolve()
    cache_path = input_dir / cache_dir / "embeddings.json"
    output_path = input_dir / cache_dir / "links.json"

    # Load embeddings cache
    cache = load_cache(cache_path)
    if not cache:
        print(f"❌ No embeddings found at {cache_path}")
        print("   Run embed.py first:")
        print(f"   uv run scripts/embed.py --config {args.config} --input {args.input}")
        sys.exit(1)

    print(f"💾 Loaded {len(cache)} embeddings")
    print(f"📏 Threshold: {threshold}")

    # Find all links
    links = find_links(cache, threshold)
    per_note = build_per_note_links(links)

    print(f"\n✅ Found {len(links)} connections above {threshold} threshold")
    print(f"   Notes with connections: {len(per_note)}")

    # Build output
    output = {
        "generated": datetime.datetime.now().isoformat(),
        "threshold": threshold,
        "total_notes": len(cache),
        "total_links": len(links),
        "links": links,
        "per_note": per_note,
    }

    # Save to links.json
    with open(output_path, "w") as f:
        json.dump(output, f, indent=2)
    print(f"📝 Links saved to: {output_path}")

    # Print top 10 for quick preview
    print(f"\n=== Top 10 Connections ===")
    for link in links[:10]:
        a = link["note_a"]["stem"][:40]
        b = link["note_b"]["stem"][:40]
        print(f"  {link['score']:.4f}  {a:<40}  ↔  {b}")


if __name__ == "__main__":
    main()
```

### scripts/search.py

```python
#!/usr/bin/env python3
"""
search.py — Semantic search over embedded notes.

Embeds a query and compares it against cached note embeddings to find
the top-k most similar notes.

Usage:
  uv run scripts/search.py --config config/config.json --input <directory> --query "your query"
  uv run scripts/search.py --config config/config.json --input <directory> --query "your query" --top-k 10
"""

import sys
import json
import math
import argparse
from pathlib import Path

# Import embedding function from embed.py (same directory)
SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
from embed import embed_text, load_cache  # noqa: E402


# ── Similarity ───────────────────────────────────────────────────────────────

def cosine_similarity(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(x * x for x in b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


# ── Main ─────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Semantic search over notes")
    parser.add_argument("--config", default="config/config.json",
                        help="Path to config.json (default: config/config.json)")
    parser.add_argument("--input", required=True, help="Path to the notes directory")
    parser.add_argument("--query", required=True, help="Search query text")
    parser.add_argument("--top-k", type=int, default=None,
                        help="Number of results (default: from config)")
    args = parser.parse_args()

    # Load config
    config_path = Path(args.config)
    if not config_path.exists():
        print(f"❌ Config not found: {config_path}")
        print("   Run: uv run scripts/config.py")
        sys.exit(1)

    with open(config_path, "r") as f:
        config = json.load(f)

    model = config["model"]
    provider = config["provider"]
    max_input_length = config.get("max_input_length", 8192)
    cache_dir = config.get("cache_dir", ".embeddings")
    top_k = args.top_k if args.top_k is not None else config.get("top_k", 5)

    input_dir = Path(args.input).resolve()
    cache_path = input_dir / cache_dir / "embeddings.json"

    # Load embeddings cache
    cache = load_cache(cache_path)
    if not cache:
        print(f"❌ No embeddings found at {cache_path}")
        print("   Run embed.py first:")
        print(f"   uv run scripts/embed.py --config {args.config} --input {args.input}")
        sys.exit(1)

    print(f"💾 Loaded {len(cache)} embeddings")
    print(f"🔍 Query: \"{args.query}\"")
    print(f"🤖 Provider: {provider['name']} | Model: {model}")

    # Embed the query (truncate to max_input_length)
    query_text = args.query[:max_input_length]
    query_embedding = embed_text(query_text, model, provider)

    # Compute similarities
    results = []
    for rel, entry in cache.items():
        sim = cosine_similarity(query_embedding, entry["embedding"])
        results.append((sim, rel, entry))

    # Sort by similarity descending
    results.sort(key=lambda x: x[0], reverse=True)

    # Print top-k results
    print(f"\n📊 Top {top_k} results:\n")
    print(f"{'Score':>7}  {'Note'}")
    print(f"{'─' * 7}  {'─' * 60}")

    for i, (sim, rel, entry) in enumerate(results[:top_k]):
        stem = entry.get("stem", Path(rel).stem)
        preview = entry.get("text_preview", "")[:80].replace("\n", " ")
        print(f"  {sim:.4f}  {stem}")
        if preview:
            print(f"          {preview}...")
        print()

    # Output as JSON to stdout for programmatic use
    output = {
        "query": args.query,
        "top_k": top_k,
        "results": [
            {
                "score": round(sim, 4),
                "stem": entry.get("stem", Path(rel).stem),
                "rel": rel,
                "path": entry.get("path", ""),
                "text_preview": entry.get("text_preview", "")[:200],
            }
            for sim, rel, entry in results[:top_k]
        ],
    }

    # Save results to search_results.json
    results_path = input_dir / cache_dir / "search_results.json"
    with open(results_path, "w") as f:
        json.dump(output, f, indent=2)
    print(f"📝 Results saved to: {results_path}")


if __name__ == "__main__":
    main()
```

