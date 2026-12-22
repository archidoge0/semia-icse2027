---
name: kagi-enrich
description: Search Kagi's unique non-commercial web (Teclis) and non-mainstream news (TinyGem) indexes for independent, ad-free content you won't find in regular search results. Use when you want to discover small-web sites, independent blogs, niche discussions, or non-mainstream news on a topic.
---

# Kagi Enrichment

Search Kagi's proprietary enrichment indexes using the [Kagi Enrichment API](https://help.kagi.com/kagi/api/enrich.html). These are Kagi's "secret sauce" — curated indexes of non-commercial and independent content that complement mainstream search results.

Two indexes are available:

| Index | Backend | Best for |
|-------|---------|----------|
| `web` | **Teclis** | Independent websites, personal blogs, open-source projects, non-commercial content |
| `news` | **TinyGem** | Non-mainstream news sources, interesting discussions, off-the-beaten-path journalism |

This skill uses a Go binary for fast startup and zero runtime dependencies. The binary can be downloaded pre-built or compiled from source.

## Setup

Requires a Kagi account with API access enabled. Uses the same `KAGI_API_KEY` as all other kagi-* skills.

1. Create an account at https://kagi.com/signup
2. Navigate to Settings → Advanced → API portal: https://kagi.com/settings/api
3. Generate an API Token
4. Add funds at: https://kagi.com/settings/billing_api
5. Add to your shell profile (`~/.profile` or `~/.zprofile`):
   ```bash
   export KAGI_API_KEY="your-api-key-here"
   ```
6. Install the binary — see [Installation](#installation) below

## Pricing

**$2 per 1,000 searches** ($0.002 per query). Billed only when non-zero results are returned.

## Usage

```bash
# Search the independent web (Teclis index) — default
{baseDir}/kagi-enrich.sh web "rust async programming"
{baseDir}/kagi-enrich.sh "rust async programming"        # web is the default

# Search non-mainstream news (TinyGem index)
{baseDir}/kagi-enrich.sh news "open source AI"

# Limit number of results
{baseDir}/kagi-enrich.sh web "sqlite internals" -n 5

# JSON output
{baseDir}/kagi-enrich.sh web "zig programming language" --json
{baseDir}/kagi-enrich.sh news "climate change solutions" --json

# Custom timeout
{baseDir}/kagi-enrich.sh web "query" --timeout 30
```

### Options

| Flag | Description |
|------|-------------|
| `-n <num>` | Max results to display (default: all returned) |
| `--json` | Emit JSON output |
| `--timeout <sec>` | HTTP timeout in seconds (default: 15) |

## Output

### Default (text)

```
--- Result 1 ---
Title: SQLite Internals: How The World's Most Used Database Works
URL:   https://www.compileralchemy.com/books/sqlite-internals/
Date:  2023-04-01T00:00:00Z
       A deep-dive into how SQLite's B-tree storage engine, WAL journal...

--- Result 2 ---
...

[API Balance: $9.9980 | results: 15]
```

### JSON (`--json`)

```json
{
  "query": "sqlite internals",
  "index": "web",
  "meta": {
    "id": "abc123",
    "node": "us-east4",
    "ms": 386,
    "api_balance": 9.998
  },
  "results": [
    {
      "rank": 1,
      "title": "SQLite Internals: How The World's Most Used Database Works",
      "url": "https://www.compileralchemy.com/books/sqlite-internals/",
      "snippet": "A deep-dive into SQLite's B-tree...",
      "published": "2023-04-01T00:00:00Z"
    }
  ]
}
```

## When to Use

- **Use `web`** when you want independent, non-commercial perspectives on a topic — personal blogs, indie projects, academic pages, niche communities — results that mainstream search drowns out with SEO-optimized commercial sites
- **Use `news`** when you want news and discussions from sources outside the mainstream media cycle — niche outlets, Hacker News threads, Reddit discussions, independent journalists
- **Combine with `kagi-search`** for the most complete picture: `kagi-search` for high-quality general results, `kagi-enrich web` for independent voices, `kagi-enrich news` for alternative news angles
- **Use `kagi-fastgpt`** instead when you need a synthesized answer rather than a list of sources

### Note on result counts

The enrichment indexes are intentionally niche — they may return fewer results than general search. No results for a query means no relevant content was found in that index (and you won't be billed).

## Installation

### Option A — Download pre-built binary (no Go required)

```bash
OS=$(uname -s | tr '[:upper:]' '[:lower:]')
ARCH=$(uname -m)
case "$ARCH" in
  x86_64)        ARCH="amd64" ;;
  aarch64|arm64) ARCH="arm64" ;;
esac

TAG=$(curl -fsSL "https://api.github.com/repos/joelazar/kagi-skills/releases/latest" | grep '"tag_name"' | cut -d'"' -f4)
BINARY="kagi-enrich_${TAG}_${OS}_${ARCH}"

mkdir -p {baseDir}/.bin
curl -fsSL "https://github.com/joelazar/kagi-skills/releases/download/${TAG}/${BINARY}" \
  -o {baseDir}/.bin/kagi-enrich
chmod +x {baseDir}/.bin/kagi-enrich

# Verify checksum (recommended)
curl -fsSL "https://github.com/joelazar/kagi-skills/releases/download/${TAG}/checksums.txt" | \
  grep "${BINARY}" | sha256sum --check
```

Pre-built binaries are available for Linux and macOS (amd64 + arm64) and Windows (amd64).

### Option B — Build from source (requires Go 1.26+)

```bash
cd {baseDir} && go build -o .bin/kagi-enrich .
```

Alternatively, just run `{baseDir}/kagi-enrich.sh` directly — the wrapper auto-builds on first run if Go is available.

The binary has no external dependencies — only the Go standard library.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "joelazar",
  "slug": "kagi-enrich",
  "displayName": "Kagi Enrich",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771686254460,
    "commit": "https://github.com/openclaw/skills/commit/5c08fdc9e40fd18ea41efcdde3919ba5a5f8a309"
  },
  "history": []
}
```

### kagi-enrich.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

BASE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BIN_DIR="$BASE_DIR/.bin"
BIN="$BIN_DIR/kagi-enrich"

needs_build=0
if [[ ! -x "$BIN" ]]; then
  needs_build=1
else
  for src in "$BASE_DIR"/*.go "$BASE_DIR"/go.mod; do
    if [[ -e "$src" && "$src" -nt "$BIN" ]]; then
      needs_build=1
      break
    fi
  done
fi

if [[ "$needs_build" -eq 1 ]]; then
  mkdir -p "$BIN_DIR"

  if command -v go >/dev/null 2>&1; then
    GO_VERSION="$(go env GOVERSION 2>/dev/null || true)"
    if [[ -n "$GO_VERSION" ]]; then
      GO_VERSION="${GO_VERSION#go}"
      GO_MAJOR="${GO_VERSION%%.*}"
      GO_REST="${GO_VERSION#*.}"
      GO_MINOR="${GO_REST%%.*}"
      if [[ "$GO_MAJOR" -lt 1 || ( "$GO_MAJOR" -eq 1 && "$GO_MINOR" -lt 26 ) ]]; then
        echo "Warning: Go 1.26+ required to build, found go${GO_VERSION}. Falling back to pre-built binary." >&2
      else
        echo "Building kagi-enrich from source..." >&2
        (cd "$BASE_DIR" && go build -o "$BIN" .)
      fi
    fi
  fi

  if [[ ! -x "$BIN" ]]; then
    OS="$(uname -s | tr '[:upper:]' '[:lower:]')"
    ARCH="$(uname -m)"
    case "$ARCH" in
      x86_64)        ARCH="amd64" ;;
      aarch64|arm64) ARCH="arm64" ;;
    esac

    if command -v curl >/dev/null 2>&1; then
      RELEASE_META="$(curl -fsSL "https://api.github.com/repos/joelazar/kagi-skills/releases/latest")"
    elif command -v wget >/dev/null 2>&1; then
      RELEASE_META="$(wget -qO- "https://api.github.com/repos/joelazar/kagi-skills/releases/latest")"
    else
      echo "Error: Neither curl nor wget found. Please download the binary manually from:" >&2
      echo "  https://github.com/joelazar/kagi-skills/releases/latest" >&2
      exit 1
    fi

    TAG="$(printf '%s\n' "$RELEASE_META" | grep -m1 '"tag_name"' | cut -d'"' -f4 || true)"
    if [[ -z "$TAG" ]]; then
      echo "Error: Could not resolve latest release tag from GitHub API." >&2
      echo "Please download manually from: https://github.com/joelazar/kagi-skills/releases/latest" >&2
      exit 1
    fi

    BINARY="kagi-enrich_${TAG}_${OS}_${ARCH}"
    URL="https://github.com/joelazar/kagi-skills/releases/download/${TAG}/${BINARY}"

    echo "kagi-enrich binary not found. Download pre-built binary from GitHub releases?" >&2
    echo "  $URL" >&2
    read -r -p "Download? [Y/n] " reply >&2 </dev/tty
    case "${reply:-Y}" in
      [Yy]*|"") ;;
      *) echo "Aborted. Install Go 1.26+ to build from source, or download manually:" >&2
         echo "  $URL" >&2
         exit 1 ;;
    esac

    if command -v curl >/dev/null 2>&1; then
      curl -fsSL "$URL" -o "$BIN"
    else
      wget -qO "$BIN" "$URL"
    fi

    chmod +x "$BIN"
  fi
fi

exec "$BIN" "$@"
```

### main.go

```go
package main

import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"html"
	"io"
	"net/http"
	"net/url"
	"os"
	"sort"
	"strconv"
	"strings"
	"time"
)

var version = "dev" // injected via -ldflags "-X main.version=..."

const (
	enrichWebURL  = "https://kagi.com/api/v0/enrich/web"
	enrichNewsURL = "https://kagi.com/api/v0/enrich/news"
)

type apiMeta struct {
	ID         string   `json:"id,omitempty"`
	Node       string   `json:"node,omitempty"`
	MS         int      `json:"ms,omitempty"`
	APIBalance *float64 `json:"api_balance,omitempty"`
}

type apiItem struct {
	T         int     `json:"t"`
	Rank      int     `json:"rank,omitempty"`
	URL       string  `json:"url,omitempty"`
	Title     string  `json:"title,omitempty"`
	Snippet   *string `json:"snippet"`
	Published string  `json:"published,omitempty"`
}

type enrichResponse struct {
	Meta apiMeta   `json:"meta"`
	Data []apiItem `json:"data"`
}

type enrichResult struct {
	Rank      int    `json:"rank"`
	Title     string `json:"title"`
	URL       string `json:"url"`
	Snippet   string `json:"snippet,omitempty"`
	Published string `json:"published,omitempty"`
}

type enrichOutput struct {
	Query   string         `json:"query"`
	Index   string         `json:"index"`
	Meta    apiMeta        `json:"meta"`
	Results []enrichResult `json:"results"`
}

func main() {
	args := os.Args[1:]
	if len(args) == 0 {
		printGeneralUsage()
		os.Exit(1)
	}

	var err error
	switch args[0] {
	case "--version", "-v":
		fmt.Printf("kagi-enrich %s\n", version)
	case "web":
		err = runEnrich("web", args[1:])
	case "news":
		err = runEnrich("news", args[1:])
	case "-h", "--help":
		printGeneralUsage()
	default:
		// Convenience: no subcommand defaults to web
		err = runEnrich("web", args)
	}

	if err != nil {
		fmt.Fprintln(os.Stderr, "Error:", err)
		os.Exit(1)
	}
}

func printGeneralUsage() {
	fmt.Println("Usage:")
	fmt.Println("  kagi-enrich web  <query> [-n <num>] [--json]")
	fmt.Println("  kagi-enrich news <query> [-n <num>] [--json]")
	fmt.Println()
	fmt.Println("Indexes:")
	fmt.Println("  web   Teclis — non-commercial, independent web content (default)")
	fmt.Println("  news  TinyGem — non-mainstream news & discussions worth reading")
	fmt.Println()
	fmt.Println("Environment:")
	fmt.Println("  KAGI_API_KEY   Required. Your Kagi API key.")
}

func printIndexUsage(index string) {
	fmt.Printf("Usage: kagi-enrich %s <query> [-n <num>] [--json]\n", index)
	fmt.Println()
	fmt.Println("Options:")
	fmt.Println("  -n <num>         Max number of results to display (default: all)")
	fmt.Println("  --json           Emit JSON output")
	fmt.Println("  --timeout <sec>  HTTP timeout in seconds (default: 15)")
	fmt.Println()
	fmt.Println("Environment:")
	fmt.Println("  KAGI_API_KEY     Required. Your Kagi API key.")
}

func runEnrich(index string, args []string) error {
	limit := 0 // 0 = no limit (show all returned results)
	jsonOut := false
	timeoutSec := 15

	queryParts := make([]string, 0, len(args))
	for i := 0; i < len(args); i++ {
		arg := args[i]
		switch arg {
		case "-h", "--help":
			printIndexUsage(index)
			return nil
		case "--":
			queryParts = append(queryParts, args[i+1:]...)
			i = len(args)
		case "-n":
			if i+1 >= len(args) {
				return errors.New("missing value for -n")
			}
			i++
			n, err := strconv.Atoi(args[i])
			if err != nil || n < 1 {
				return fmt.Errorf("invalid value for -n: %s", args[i])
			}
			limit = n
		case "--json":
			jsonOut = true
		case "--timeout":
			if i+1 >= len(args) {
				return errors.New("missing value for --timeout")
			}
			i++
			n, err := strconv.Atoi(args[i])
			if err != nil || n < 1 {
				return fmt.Errorf("invalid value for --timeout: %s", args[i])
			}
			timeoutSec = n
		default:
			if strings.HasPrefix(arg, "-") {
				return fmt.Errorf("unknown option: %s", arg)
			}
			queryParts = append(queryParts, arg)
		}
	}

	query := strings.TrimSpace(strings.Join(queryParts, " "))
	if query == "" {
		printIndexUsage(index)
		return errors.New("query is required")
	}

	apiKey := strings.TrimSpace(os.Getenv("KAGI_API_KEY"))
	if apiKey == "" {
		return errors.New("KAGI_API_KEY environment variable is required (https://kagi.com/settings/api)")
	}

	endpoint := enrichWebURL
	if index == "news" {
		endpoint = enrichNewsURL
	}

	client := &http.Client{Timeout: time.Duration(timeoutSec) * time.Second}
	resp, err := fetchEnrich(client, apiKey, endpoint, query)
	if err != nil {
		return err
	}

	// Build result list, filtering to type-0 items only
	results := make([]enrichResult, 0, len(resp.Data))
	for _, item := range resp.Data {
		if item.T != 0 {
			continue
		}
		r := enrichResult{
			Rank:      item.Rank,
			Title:     html.UnescapeString(item.Title),
			URL:       item.URL,
			Published: item.Published,
		}
		if item.Snippet != nil {
			r.Snippet = html.UnescapeString(*item.Snippet)
		}
		results = append(results, r)
	}

	// Sort by rank
	sort.Slice(results, func(i, j int) bool {
		return results[i].Rank < results[j].Rank
	})

	// Apply -n limit
	if limit > 0 && len(results) > limit {
		results = results[:limit]
	}

	out := enrichOutput{
		Query:   query,
		Index:   index,
		Meta:    resp.Meta,
		Results: results,
	}

	if jsonOut {
		enc := json.NewEncoder(os.Stdout)
		enc.SetIndent("", "  ")
		return enc.Encode(out)
	}

	if len(results) == 0 {
		fmt.Fprintln(os.Stderr, "No results found.")
		if resp.Meta.APIBalance != nil {
			fmt.Fprintf(os.Stderr, "[API Balance: $%.4f]\n", *resp.Meta.APIBalance)
		}
		return nil
	}

	for i, r := range results {
		fmt.Printf("--- Result %d ---\n", i+1)
		fmt.Printf("Title: %s\n", r.Title)
		fmt.Printf("URL:   %s\n", r.URL)
		if r.Published != "" {
			fmt.Printf("Date:  %s\n", r.Published)
		}
		if r.Snippet != "" {
			fmt.Printf("       %s\n", r.Snippet)
		}
		fmt.Println()
	}

	if resp.Meta.APIBalance != nil {
		fmt.Fprintf(os.Stderr, "[API Balance: $%.4f | results: %d]\n", *resp.Meta.APIBalance, len(results))
	} else {
		fmt.Fprintf(os.Stderr, "[results: %d]\n", len(results))
	}

	return nil
}

func fetchEnrich(client *http.Client, apiKey, endpoint, query string) (*enrichResponse, error) {
	params := url.Values{}
	params.Set("q", query)

	req, err := http.NewRequestWithContext(context.Background(), http.MethodGet, endpoint+"?"+params.Encode(), nil)
	if err != nil {
		return nil, err
	}
	req.Header.Set("Authorization", "Bot "+apiKey)
	req.Header.Set("Accept", "application/json")

	resp, err := client.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(io.LimitReader(resp.Body, 4<<20))
	if err != nil {
		return nil, err
	}

	if resp.StatusCode < 200 || resp.StatusCode >= 300 {
		var errResp struct {
			Error []struct {
				Code int    `json:"code"`
				Msg  string `json:"msg"`
			} `json:"error"`
		}
		if json.Unmarshal(body, &errResp) == nil && len(errResp.Error) > 0 {
			return nil, fmt.Errorf("HTTP %d: %s", resp.StatusCode, errResp.Error[0].Msg)
		}
		text := strings.TrimSpace(string(body))
		if len(text) > 500 {
			text = text[:500] + "..."
		}
		return nil, fmt.Errorf("HTTP %d: %s", resp.StatusCode, text)
	}

	var out enrichResponse
	if err := json.Unmarshal(body, &out); err != nil {
		return nil, fmt.Errorf("failed to parse response: %w", err)
	}

	return &out, nil
}
```

