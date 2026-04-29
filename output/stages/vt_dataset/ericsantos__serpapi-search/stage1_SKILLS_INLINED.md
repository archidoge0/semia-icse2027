---
name: serpapi
description: Search Google via SerpAPI (Google Search, Google News, Google Local). Use when you need to search the web, find news articles, or look up local businesses. Supports country/language targeting for region-specific results.
metadata: {"clawdbot":{"emoji":"🔍","requires":{"bins":["curl","python3"],"env":["SERPAPI_API_KEY"]},"primaryEnv":"SERPAPI_API_KEY"}}
---

# SerpAPI Search

Search Google via SerpAPI with country/language targeting.

## Quick start

```bash
# Google Search
{baseDir}/scripts/search.sh "artificial intelligence B2B" --country br --lang pt

# Google News
{baseDir}/scripts/search.sh "inteligência artificial" --engine google_news --country br --lang pt

# Google Local
{baseDir}/scripts/search.sh "AI companies" --engine google_local --country us --location "San Francisco, California"
```

## Engines

| Engine | Use case | Key results field |
|--------|----------|-------------------|
| `google` | Web search (default) | `organic_results` |
| `google_news` | News articles | `news_results` |
| `google_local` | Local businesses/places | `local_results` |

## Options

| Flag | Description | Default |
|------|-------------|---------|
| `--engine` | `google`, `google_news`, `google_local` | `google` |
| `--country` | 2-letter country code (`br`, `us`, `de`, etc.) | `us` |
| `--lang` | Language code (`pt`, `en`, `es`, etc.) | `en` |
| `--location` | Location string (e.g. `"São Paulo, Brazil"`) | — |
| `--num` | Number of results | `10` |
| `--json` | Raw JSON output | off |

## API key

Set `SERPAPI_API_KEY` env var, or store it:
```bash
mkdir -p ~/.config/serpapi
echo "your_key_here" > ~/.config/serpapi/api_key
chmod 600 ~/.config/serpapi/api_key
```

## Common country codes

`br` (Brazil), `us` (USA), `pt` (Portugal), `de` (Germany), `fr` (France), `es` (Spain), `gb` (UK), `jp` (Japan), `in` (India).

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ericsantos",
  "slug": "serpapi-search",
  "displayName": "SerpAPI Search",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769551263414,
    "commit": "https://github.com/clawdbot/skills/commit/1b297ef3d08a4617a42ed08ebad53f84a66e01b5"
  },
  "history": []
}
```

### scripts/format.py

```python
#!/usr/bin/env python3
"""Format SerpAPI JSON results into readable text."""
import json, sys

if len(sys.argv) < 3:
    print("Usage: format.py <json_file> <engine>", file=sys.stderr)
    sys.exit(1)

with open(sys.argv[1]) as f:
    data = json.load(f)

engine = sys.argv[2]

if engine == "google":
    results = data.get("organic_results", [])
    if not results:
        print("No results found.")
        sys.exit(0)
    for i, r in enumerate(results):
        print(f"{i+1}. {r.get('title', 'No title')}")
        print(f"   {r.get('link', '')}")
        snippet = r.get("snippet", "")
        if snippet:
            print(f"   {snippet}")
        print()

elif engine == "google_news":
    results = data.get("news_results", [])
    if not results:
        print("No news results found.")
        sys.exit(0)
    for i, r in enumerate(results):
        print(f"{i+1}. {r.get('title', 'No title')}")
        source = r.get("source", {})
        src_name = source.get("name", "") if isinstance(source, dict) else str(source)
        date = r.get("date", "")
        if src_name or date:
            print(f"   {src_name} · {date}")
        link = r.get("link", "")
        if link:
            print(f"   {link}")
        print()

elif engine == "google_local":
    results = data.get("local_results", [])
    if not results:
        print("No local results found.")
        sys.exit(0)
    for i, r in enumerate(results):
        print(f"{i+1}. {r.get('title', 'No title')}")
        rating = r.get("rating", "")
        reviews = r.get("reviews", "")
        if rating:
            print(f"   ★ {rating} ({reviews} reviews)")
        address = r.get("address", "")
        if address:
            print(f"   {address}")
        phone = r.get("phone", "")
        if phone:
            print(f"   {phone}")
        print()
else:
    print(json.dumps(data, indent=2, ensure_ascii=False))
```

### scripts/search.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# SerpAPI Search Script
# Usage: search.sh <query> [options]
#
# Engines: google (default), google_news, google_local
# Options: --engine, --country, --lang, --location, --num, --json, --api-key

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
ENGINE="google"
COUNTRY="us"
LANG="en"
LOCATION=""
NUM=10
RAW_JSON=false
API_KEY="${SERPAPI_API_KEY:-}"
QUERY=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --engine)   ENGINE="$2"; shift 2 ;;
    --country)  COUNTRY="$2"; shift 2 ;;
    --lang)     LANG="$2"; shift 2 ;;
    --location) LOCATION="$2"; shift 2 ;;
    --num)      NUM="$2"; shift 2 ;;
    --json)     RAW_JSON=true; shift ;;
    --api-key)  API_KEY="$2"; shift 2 ;;
    -h|--help)
      echo "Usage: search.sh <query> [--engine google|google_news|google_local] [--country br] [--lang pt] [--location 'São Paulo'] [--num 10] [--json]"
      exit 0
      ;;
    *) QUERY="${QUERY:+$QUERY }$1"; shift ;;
  esac
done

if [[ -z "$QUERY" ]]; then
  echo "Error: query is required" >&2
  exit 1
fi

# Resolve API key
if [[ -z "$API_KEY" ]]; then
  SKILL_ENV="$(dirname "$SCRIPT_DIR")/.env"
  [[ -f "$SKILL_ENV" ]] && API_KEY=$(grep -E "^SERPAPI_API_KEY=" "$SKILL_ENV" 2>/dev/null | cut -d= -f2- || true)
  [[ -z "$API_KEY" && -f "$HOME/.config/serpapi/api_key" ]] && API_KEY=$(cat "$HOME/.config/serpapi/api_key")
fi

if [[ -z "$API_KEY" ]]; then
  echo "Error: No API key. Set SERPAPI_API_KEY or create ~/.config/serpapi/api_key" >&2
  exit 1
fi

# URL-encode
urlencode() { python3 -c "import urllib.parse,sys; print(urllib.parse.quote(sys.argv[1]))" "$1"; }

Q=$(urlencode "$QUERY")

# Build params
case "$ENGINE" in
  google)       PARAMS="engine=google&q=${Q}&api_key=${API_KEY}&gl=${COUNTRY}&hl=${LANG}&num=${NUM}" ;;
  google_news)  PARAMS="engine=google_news&q=${Q}&api_key=${API_KEY}&gl=${COUNTRY}&hl=${LANG}" ;;
  google_local) PARAMS="engine=google_local&q=${Q}&api_key=${API_KEY}&gl=${COUNTRY}&hl=${LANG}" ;;
  *) echo "Error: unknown engine '$ENGINE'" >&2; exit 1 ;;
esac

[[ -n "$LOCATION" ]] && PARAMS="${PARAMS}&location=$(urlencode "$LOCATION")"

# Fetch
TMPFILE=$(mktemp)
trap "rm -f $TMPFILE" EXIT
curl -s "https://serpapi.com/search.json?${PARAMS}" > "$TMPFILE"

# Check error
ERROR=$(python3 -c "import json;d=json.load(open('$TMPFILE'));print(d.get('error',''))" 2>/dev/null || echo "")
if [[ -n "$ERROR" ]]; then
  echo "SerpAPI Error: $ERROR" >&2
  exit 1
fi

if [[ "$RAW_JSON" == true ]]; then
  cat "$TMPFILE"
  exit 0
fi

# Format
python3 "$SCRIPT_DIR/format.py" "$TMPFILE" "$ENGINE"
```

