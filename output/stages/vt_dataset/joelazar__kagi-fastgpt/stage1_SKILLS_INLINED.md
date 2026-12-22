---
name: kagi-fastgpt
description: Ask questions and get AI-synthesized answers backed by live web search, via Kagi's FastGPT API. Returns a direct answer with cited references. Use when you need a quick, authoritative answer rather than raw search results.
---

# Kagi FastGPT

Get AI-generated answers with cited web sources using [Kagi's FastGPT API](https://help.kagi.com/kagi/api/fastgpt.html). FastGPT runs a full web search under the hood and synthesizes results into a concise answer — ideal for factual questions, API lookups, and current-events queries.

This skill uses a Go binary for fast startup and no runtime dependencies. The binary can be downloaded pre-built or compiled from source.

## Setup

Requires a Kagi account with API access enabled. Uses the same `KAGI_API_KEY` as the `kagi-search` skill.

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

1.5¢ per query ($15 USD per 1000 queries). Cached responses are free.

## Usage

```bash
{baseDir}/kagi-fastgpt.sh "query"                        # Ask a question (default)
{baseDir}/kagi-fastgpt.sh "query" --json                 # JSON output
{baseDir}/kagi-fastgpt.sh "query" --no-refs              # Answer only, no references
{baseDir}/kagi-fastgpt.sh "query" --no-cache             # Bypass response cache
{baseDir}/kagi-fastgpt.sh "query" --timeout 60           # Custom timeout (default: 30s)
```

### Options

| Flag | Description |
|------|-------------|
| `--json` | Emit JSON output (see below) |
| `--no-refs` | Suppress references in text output |
| `--no-cache` | Bypass cached responses (use for time-sensitive queries) |
| `--timeout <sec>` | HTTP timeout in seconds (default: 30) |

## Output

### Default (text)

Prints the synthesized answer, followed by a numbered reference list:

```
Python 3.11 was released on October 24, 2022 and introduced several improvements...

--- References ---
[1] What's New In Python 3.11 — Python 3.11.3 documentation
    https://docs.python.org/3/whatsnew/3.11.html
    The headline changes in Python 3.11 include significant performance improvements...
[2] ...
```

Token usage and API balance are printed to stderr.

### JSON (`--json`)

Returns a JSON object with:

- `query` — the original query
- `output` — the synthesized answer
- `tokens` — tokens consumed
- `references[]` — array of `{ title, url, snippet }` objects
- `meta` — API metadata (`id`, `node`, `ms`)

## When to Use

- **Use kagi-fastgpt** when you need a direct answer synthesized from web sources (e.g. "What version of X was released last month?", "How do I configure Y?")
- **Use kagi-search** when you need raw search results to scan, compare, or extract data from yourself
- **Use web-browser** when you need to interact with a page or the content is behind JavaScript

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
BINARY="kagi-fastgpt_${TAG}_${OS}_${ARCH}"

mkdir -p {baseDir}/.bin
curl -fsSL "https://github.com/joelazar/kagi-skills/releases/download/${TAG}/${BINARY}" \
  -o {baseDir}/.bin/kagi-fastgpt
chmod +x {baseDir}/.bin/kagi-fastgpt

# Verify checksum (recommended)
curl -fsSL "https://github.com/joelazar/kagi-skills/releases/download/${TAG}/checksums.txt" | \
  grep "${BINARY}" | sha256sum --check
```

Pre-built binaries are available for Linux and macOS (amd64 + arm64) and Windows (amd64).

### Option B — Build from source (requires Go 1.26+)

```bash
cd {baseDir} && go build -o .bin/kagi-fastgpt .
```

Alternatively, just run `{baseDir}/kagi-fastgpt.sh` directly — the wrapper auto-builds on first run if Go is available.

The binary has no external dependencies — only the Go standard library.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "joelazar",
  "slug": "kagi-fastgpt",
  "displayName": "Kagi Fastgpt",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771686178745,
    "commit": "https://github.com/openclaw/skills/commit/2f242611158ff240e582d045092005bcd4e0d862"
  },
  "history": []
}
```

### kagi-fastgpt.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

BASE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BIN_DIR="$BASE_DIR/.bin"
BIN="$BIN_DIR/kagi-fastgpt"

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
        echo "Building kagi-fastgpt from source..." >&2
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

    BINARY="kagi-fastgpt_${TAG}_${OS}_${ARCH}"
    URL="https://github.com/joelazar/kagi-skills/releases/download/${TAG}/${BINARY}"

    echo "kagi-fastgpt binary not found. Download pre-built binary from GitHub releases?" >&2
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
	"bytes"
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"net/http"
	"os"
	"strings"
	"time"
)

var version = "dev" // injected via -ldflags "-X main.version=..."

const fastGPTURL = "https://kagi.com/api/v0/fastgpt"

type fastGPTRequest struct {
	Query     string `json:"query"`
	Cache     bool   `json:"cache"`
	WebSearch bool   `json:"web_search"`
}

type apiMeta struct {
	ID         string   `json:"id,omitempty"`
	Node       string   `json:"node,omitempty"`
	MS         int      `json:"ms,omitempty"`
	APIBalance *float64 `json:"api_balance,omitempty"`
}

type reference struct {
	Title   string `json:"title"`
	Snippet string `json:"snippet"`
	URL     string `json:"url"`
}

type fastGPTData struct {
	Output     string      `json:"output"`
	Tokens     int         `json:"tokens"`
	References []reference `json:"references"`
}

type fastGPTResponse struct {
	Meta apiMeta     `json:"meta"`
	Data fastGPTData `json:"data"`
}

type outputJSON struct {
	Query      string      `json:"query"`
	Output     string      `json:"output"`
	Tokens     int         `json:"tokens"`
	References []reference `json:"references,omitempty"`
	Meta       apiMeta     `json:"meta"`
}

func main() {
	args := os.Args[1:]
	if len(args) == 0 {
		printUsage()
		os.Exit(1)
	}

	if args[0] == "--version" || args[0] == "-v" {
		fmt.Printf("kagi-fastgpt %s\n", version)
		return
	}

	if err := run(args); err != nil {
		fmt.Fprintln(os.Stderr, "Error:", err)
		os.Exit(1)
	}
}

func printUsage() {
	fmt.Println("Usage: fastgpt <query> [options]")
	fmt.Println()
	fmt.Println("Options:")
	fmt.Println("  --json              Emit JSON output")
	fmt.Println("  --no-refs           Suppress references/sources in text output")
	fmt.Println("  --no-cache          Bypass cached responses")
	fmt.Println("  --timeout <sec>     HTTP timeout in seconds (default: 30)")
	fmt.Println()
	fmt.Println("Environment:")
	fmt.Println("  KAGI_API_KEY        Required. Your Kagi API key.")
	fmt.Println()
	fmt.Println("Examples:")
	fmt.Println("  fastgpt \"What is the capital of France?\"")
	fmt.Println("  fastgpt \"How does Go garbage collection work?\" --json")
	fmt.Println("  fastgpt \"Latest Go release\" --no-cache")
}

func run(args []string) error {
	jsonOut := false
	noRefs := false
	noCache := false
	timeoutSec := 30

	queryParts := make([]string, 0, len(args))
	for i := 0; i < len(args); i++ {
		arg := args[i]
		switch arg {
		case "-h", "--help":
			printUsage()
			return nil
		case "--":
			queryParts = append(queryParts, args[i+1:]...)
			i = len(args)
		case "--json":
			jsonOut = true
		case "--no-refs":
			noRefs = true
		case "--no-cache":
			noCache = true
		case "--timeout":
			if i+1 >= len(args) {
				return errors.New("missing value for --timeout")
			}
			i++
			var n int
			if _, err := fmt.Sscanf(args[i], "%d", &n); err != nil {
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
		printUsage()
		return errors.New("query is required")
	}

	apiKey := strings.TrimSpace(os.Getenv("KAGI_API_KEY"))
	if apiKey == "" {
		return errors.New("KAGI_API_KEY environment variable is required (https://kagi.com/settings/api)")
	}

	if timeoutSec < 1 {
		timeoutSec = 1
	}

	client := &http.Client{Timeout: time.Duration(timeoutSec) * time.Second}

	resp, err := callFastGPT(client, apiKey, query, !noCache)
	if err != nil {
		return err
	}

	if jsonOut {
		out := outputJSON{
			Query:      query,
			Output:     resp.Data.Output,
			Tokens:     resp.Data.Tokens,
			References: resp.Data.References,
			Meta:       resp.Meta,
		}
		if noRefs {
			out.References = nil
		}
		enc := json.NewEncoder(os.Stdout)
		enc.SetIndent("", "  ")
		return enc.Encode(out)
	}

	// Text output
	fmt.Println(resp.Data.Output)

	if !noRefs && len(resp.Data.References) > 0 {
		fmt.Println()
		fmt.Println("--- References ---")
		for i, ref := range resp.Data.References {
			fmt.Printf("[%d] %s\n", i+1, ref.Title)
			fmt.Printf("    %s\n", ref.URL)
			if ref.Snippet != "" {
				fmt.Printf("    %s\n", ref.Snippet)
			}
		}
	}

	if resp.Meta.APIBalance != nil {
		fmt.Fprintf(os.Stderr, "[API Balance: $%.2f | tokens: %d]\n", *resp.Meta.APIBalance, resp.Data.Tokens)
	} else {
		fmt.Fprintf(os.Stderr, "[tokens: %d]\n", resp.Data.Tokens)
	}

	return nil
}

func callFastGPT(client *http.Client, apiKey, query string, cache bool) (*fastGPTResponse, error) {
	reqBody := fastGPTRequest{
		Query:     query,
		Cache:     cache,
		WebSearch: true, // web_search must be true per API docs
	}

	bodyBytes, err := json.Marshal(reqBody)
	if err != nil {
		return nil, err
	}

	req, err := http.NewRequestWithContext(context.Background(), http.MethodPost, fastGPTURL, bytes.NewReader(bodyBytes))
	if err != nil {
		return nil, err
	}
	req.Header.Set("Authorization", "Bot "+apiKey)
	req.Header.Set("Content-Type", "application/json")
	req.Header.Set("Accept", "application/json")

	resp, err := client.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	respBody, err := io.ReadAll(io.LimitReader(resp.Body, 4<<20))
	if err != nil {
		return nil, err
	}

	if resp.StatusCode < 200 || resp.StatusCode >= 300 {
		// Try to extract error message from response
		var errResp struct {
			Error []struct {
				Code int    `json:"code"`
				Msg  string `json:"msg"`
			} `json:"error"`
		}
		if json.Unmarshal(respBody, &errResp) == nil && len(errResp.Error) > 0 {
			return nil, fmt.Errorf("HTTP %d: %s", resp.StatusCode, errResp.Error[0].Msg)
		}
		text := strings.TrimSpace(string(respBody))
		if len(text) > 500 {
			text = text[:500] + "..."
		}
		return nil, fmt.Errorf("HTTP %d: %s", resp.StatusCode, text)
	}

	var out fastGPTResponse
	if err := json.Unmarshal(respBody, &out); err != nil {
		return nil, fmt.Errorf("failed to parse response: %w", err)
	}

	if out.Data.Output == "" {
		return nil, errors.New("empty response from FastGPT API")
	}

	return &out, nil
}
```

