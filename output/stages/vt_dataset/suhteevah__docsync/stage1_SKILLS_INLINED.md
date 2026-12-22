---
name: docsync
description: Auto-generate docs from code and detect documentation drift via git hooks. Free README gen + paid living docs.
homepage: https://docsync.pages.dev
metadata:
  {
    "openclaw": {
      "emoji": "📖",
      "primaryEnv": "DOCSYNC_LICENSE_KEY",
      "requires": {
        "bins": ["git", "bash"]
      },
      "install": [
        {
          "id": "lefthook",
          "kind": "brew",
          "formula": "lefthook",
          "bins": ["lefthook"],
          "label": "Install lefthook (git hooks manager)"
        },
        {
          "id": "tree-sitter",
          "kind": "brew",
          "formula": "tree-sitter",
          "bins": ["tree-sitter"],
          "label": "Install tree-sitter (code parser)"
        },
        {
          "id": "difftastic",
          "kind": "brew",
          "formula": "difftastic",
          "bins": ["difft"],
          "label": "Install difftastic (semantic diff)"
        }
      ],
      "os": ["darwin", "linux", "win32"]
    }
  }
user-invocable: true
disable-model-invocation: false
---

# DocSync — Living Documentation for Your Codebase

DocSync generates documentation from your code and keeps it in sync automatically. It uses tree-sitter for multi-language AST parsing, lefthook for git hook integration, and difftastic for semantic change detection.

## Commands

### Free Tier (No license required)

#### `docsync generate <file-or-directory>`
Generate a one-shot README or API doc for a single file or directory.

**How to execute:**
```bash
bash "<SKILL_DIR>/scripts/docsync.sh" generate <target>
```

**What it does:**
1. Parses the target file(s) with tree-sitter to extract symbols (functions, classes, exports, types, interfaces)
2. Applies the appropriate template from `<SKILL_DIR>/templates/`
3. Generates a markdown documentation file alongside the source

**Example usage scenarios:**
- "Generate docs for src/utils/auth.ts" → runs `docsync generate src/utils/auth.ts`
- "Document this whole directory" → runs `docsync generate src/api/`
- "Create a README for this project" → runs `docsync generate .`

### Pro Tier ($29/user/month — requires DOCSYNC_LICENSE_KEY)

#### `docsync drift [directory]`
Scan for documentation drift — find where code has changed but docs haven't been updated.

**How to execute:**
```bash
bash "<SKILL_DIR>/scripts/docsync.sh" drift [directory]
```

**What it does:**
1. Validates license key from config
2. Parses all source files with tree-sitter
3. Compares extracted symbols against existing documentation
4. Reports: new undocumented symbols, changed signatures with stale docs, deleted symbols still in docs
5. Outputs a drift report with severity levels (critical/warning/info)

#### `docsync hooks install`
Install git hooks that automatically check for doc drift on every commit.

**How to execute:**
```bash
bash "<SKILL_DIR>/scripts/docsync.sh" hooks install
```

**What it does:**
1. Validates Pro+ license
2. Copies lefthook config to project root
3. Installs lefthook pre-commit hook
4. On every commit: analyzes staged files, blocks commit if critical drift detected, offers auto-regen

#### `docsync hooks uninstall`
Remove DocSync git hooks.

```bash
bash "<SKILL_DIR>/scripts/docsync.sh" hooks uninstall
```

#### `docsync auto-fix [directory]`
Auto-regenerate stale documentation for files with detected drift.

```bash
bash "<SKILL_DIR>/scripts/docsync.sh" auto-fix [directory]
```

### Team Tier ($49/user/month — requires DOCSYNC_LICENSE_KEY with team tier)

#### `docsync onboarding [directory]`
Generate a comprehensive onboarding guide for new developers.

```bash
bash "<SKILL_DIR>/scripts/docsync.sh" onboarding [directory]
```

#### `docsync architecture [directory]`
Generate architecture documentation showing module relationships and data flow.

```bash
bash "<SKILL_DIR>/scripts/docsync.sh" architecture [directory]
```

## Supported Languages

DocSync uses tree-sitter grammars and supports:
- JavaScript / TypeScript (including JSX/TSX)
- Python
- Rust
- Go
- Java
- C / C++
- Ruby
- PHP
- C#
- Swift
- Kotlin

## Configuration

Users can configure DocSync in `~/.openclaw/openclaw.json`:

```json
{
  "skills": {
    "entries": {
      "docsync": {
        "enabled": true,
        "apiKey": "YOUR_LICENSE_KEY_HERE",
        "config": {
          "outputDir": "docs",
          "templateOverrides": {},
          "excludePatterns": ["**/node_modules/**", "**/dist/**", "**/.git/**"],
          "languages": ["typescript", "python", "go"],
          "driftThreshold": "warning",
          "autoFix": false
        }
      }
    }
  }
}
```

## Important Notes

- **Free tier** works immediately with no configuration
- **Pro/Team tiers** require a license key from https://docsync.pages.dev
- All processing happens **locally** — no code is sent to external servers
- License validation is **offline** — no network calls needed
- Git hooks use **lefthook** which must be installed (see install metadata above)
- tree-sitter and difftastic are optional but recommended for best results; the skill falls back to regex-based parsing if unavailable

## Error Handling

- If tree-sitter is not installed, fall back to regex-based symbol extraction (less accurate but functional)
- If lefthook is not installed and user tries `hooks install`, prompt to install it
- If license key is invalid or expired, show clear message with link to https://docsync.pages.dev/renew
- If a language grammar is not available, skip that file with a warning

## When to Use DocSync

The user might say things like:
- "Generate docs for this file/project"
- "Are my docs up to date?"
- "Check for documentation drift"
- "Set up auto-docs on my commits"
- "Create an onboarding guide"
- "Document the architecture"
- "What's undocumented in this codebase?"

## [Additional Markdown]

### README.md

# DocSync

**Auto-generate docs from code. Detect drift. Keep docs alive.**

DocSync is an [OpenClaw](https://openclaw.sh) skill that generates documentation from your codebase and keeps it in sync with code changes — enforced via git hooks.

## Why DocSync?

Documentation rots. Every team knows it. DocSync fixes this by:

1. **Analyzing your code** with tree-sitter (40+ languages)
2. **Generating structured docs** from functions, classes, types, and exports
3. **Detecting drift** when code changes but docs don't
4. **Blocking commits** with stale docs (via git pre-commit hooks)
5. **Auto-regenerating** stale documentation on demand

## Quick Start

### Install via ClawHub

```bash
clawhub install docsync
```

### Generate docs (Free — no license needed)

```
> Generate docs for src/api/
```

OpenClaw will run `docsync generate src/api/` and produce markdown documentation for every source file.

### Set up drift detection (Pro — $29/user/month)

```
> Install DocSync git hooks
```

Now every commit is checked for documentation drift. If you add a new function without documenting it, the commit is blocked with a helpful message.

### Auto-fix stale docs (Pro)

```
> Fix my stale documentation
```

DocSync regenerates docs for any files with detected drift.

## Pricing

| Tier | Price | Features |
|------|-------|----------|
| **Free** | $0 | One-shot doc generation for files and directories |
| **Pro** | $29/user/mo | Git hooks, drift detection, auto-fix, multi-language |
| **Team** | $49/user/mo | + Onboarding guides, architecture docs, custom templates |
| **Enterprise** | $79/user/mo | + SSO, audit logs, compliance reports, SLA |

**Get your license:** [docsync.pages.dev/pricing](https://docsync.pages.dev/pricing)

## Supported Languages

TypeScript, JavaScript, Python, Rust, Go, Java, C, C++, Ruby, PHP, C#, Swift, Kotlin

## How It Works

### Code Analysis

DocSync uses **tree-sitter** for accurate, incremental AST parsing. When tree-sitter isn't available, it falls back to regex-based extraction (less accurate but functional).

Extracted symbols include:
- Functions and methods (with signatures)
- Classes, structs, and interfaces
- Type aliases and enums
- Module exports

### Drift Detection

On each commit, DocSync:
1. Parses staged source files
2. Extracts all symbols
3. Checks if each symbol appears in corresponding documentation
4. Compares file modification times (source vs. docs)
5. Reports: undocumented symbols (critical), stale docs (warning), up-to-date (info)

### Git Hooks

Uses **lefthook** for fast, parallel git hook execution. The pre-commit hook:
- Only analyzes files being committed (not the whole repo)
- Runs in parallel with other hooks
- Can be skipped with `git commit --no-verify`

## Configuration

Add to `~/.openclaw/openclaw.json`:

```json
{
  "skills": {
    "entries": {
      "docsync": {
        "enabled": true,
        "apiKey": "YOUR_LICENSE_KEY",
        "config": {
          "outputDir": "docs",
          "excludePatterns": ["**/test/**", "**/node_modules/**"],
          "driftThreshold": "warning",
          "autoFix": false
        }
      }
    }
  }
}
```

## FOSS Stack

DocSync is built entirely on open-source tools:

- **[tree-sitter](https://tree-sitter.github.io/)** — Multi-language AST parsing (MIT)
- **[lefthook](https://github.com/evilmartians/lefthook)** — Git hooks manager (MIT)
- **[difftastic](https://difftastic.wilfred.me.uk/)** — Structural diff tool (MIT)

## Privacy

- **All processing happens locally** — your code never leaves your machine
- **License validation is offline** — no phone-home, no telemetry
- **No external API calls** — works in air-gapped environments

## Support

- Docs: [docsync.pages.dev/docs](https://docsync.pages.dev/docs)
- Issues: [github.com/docsync/docsync/issues](https://github.com/docsync/docsync/issues)
- Email: support@docsync.pages.dev

## License

DocSync skill code is MIT licensed. Premium features require a commercial license key.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "suhteevah",
  "slug": "docsync",
  "displayName": "DocSync",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771098120914,
    "commit": "https://github.com/openclaw/skills/commit/0cc2710f4afba7fcdd2906d5ad000bfd17d77e65"
  },
  "history": []
}
```

### config/lefthook.yml

```yaml
# DocSync — lefthook configuration
# Installed by: docsync hooks install
# Documentation: https://docsync.pages.dev/docs/hooks

pre-commit:
  parallel: true
  commands:
    docsync-drift-check:
      glob: "*.{ts,tsx,js,jsx,mjs,py,rs,go,java,c,h,cpp,cc,cxx,hpp,rb,php,cs,swift,kt,kts}"
      run: |
        DOCSYNC_SKILL_DIR="${DOCSYNC_SKILL_DIR:-$HOME/.openclaw/skills/docsync}"
        if [[ -f "$DOCSYNC_SKILL_DIR/scripts/drift.sh" ]]; then
          source "$DOCSYNC_SKILL_DIR/scripts/drift.sh"
          hook_drift_check
        else
          echo "[DocSync] Skill not found at $DOCSYNC_SKILL_DIR — skipping drift check"
        fi
      fail_text: |
        Documentation drift detected!
        Run 'docsync auto-fix' to regenerate stale docs,
        or use 'git commit --no-verify' to skip this check.
```

### scripts/analyze.sh

```shell
#!/usr/bin/env bash
# DocSync — Code Analysis Module
# Extracts symbols (functions, classes, types, exports) from source files
# Uses tree-sitter when available, falls back to regex patterns

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# ─── Language detection ─────────────────────────────────────────────────────

detect_language() {
  local file="$1"
  local ext="${file##*.}"
  case "$ext" in
    ts|tsx)     echo "typescript" ;;
    js|jsx|mjs) echo "javascript" ;;
    py)         echo "python" ;;
    rs)         echo "rust" ;;
    go)         echo "go" ;;
    java)       echo "java" ;;
    c|h)        echo "c" ;;
    cpp|cc|cxx|hpp) echo "cpp" ;;
    rb)         echo "ruby" ;;
    php)        echo "php" ;;
    cs)         echo "c_sharp" ;;
    swift)      echo "swift" ;;
    kt|kts)     echo "kotlin" ;;
    *)          echo "unknown" ;;
  esac
}

is_source_file() {
  local lang
  lang=$(detect_language "$1")
  [[ "$lang" != "unknown" ]]
}

# ─── tree-sitter based extraction ──────────────────────────────────────────

has_tree_sitter() {
  command -v tree-sitter &>/dev/null
}

# Extract symbols using tree-sitter query patterns
ts_extract_symbols() {
  local file="$1"
  local lang
  lang=$(detect_language "$file")

  if ! has_tree_sitter; then
    return 1
  fi

  # tree-sitter parse outputs S-expressions — we extract key node types
  local ast
  ast=$(tree-sitter parse "$file" 2>/dev/null) || return 1

  local symbols=()

  # Extract function/method declarations
  while IFS= read -r line; do
    symbols+=("$line")
  done < <(echo "$ast" | grep -oP '(function_declaration|method_definition|function_definition|fn_item|func_declaration|method_declaration)\s+name:\s*\(identifier\)\s*\[.*?\]' 2>/dev/null || true)

  # Extract class/struct/interface declarations
  while IFS= read -r line; do
    symbols+=("$line")
  done < <(echo "$ast" | grep -oP '(class_declaration|struct_item|interface_declaration|type_declaration|class_definition)\s+name:\s*\(identifier\)\s*\[.*?\]' 2>/dev/null || true)

  printf '%s\n' "${symbols[@]}" 2>/dev/null || true
}

# ─── Regex-based fallback extraction ───────────────────────────────────────

regex_extract_symbols() {
  local file="$1"
  local lang
  lang=$(detect_language "$file")

  local symbols_file
  symbols_file=$(mktemp)

  case "$lang" in
    typescript|javascript)
      # Functions: export function name(, const name = (, function name(
      grep -nP '^\s*(export\s+)?(async\s+)?function\s+\w+' "$file" >> "$symbols_file" 2>/dev/null || true
      grep -nP '^\s*(export\s+)?(const|let|var)\s+\w+\s*=\s*(async\s+)?\(' "$file" >> "$symbols_file" 2>/dev/null || true
      # Classes: export class Name
      grep -nP '^\s*(export\s+)?(abstract\s+)?class\s+\w+' "$file" >> "$symbols_file" 2>/dev/null || true
      # Interfaces: export interface Name
      grep -nP '^\s*(export\s+)?interface\s+\w+' "$file" >> "$symbols_file" 2>/dev/null || true
      # Type aliases: export type Name
      grep -nP '^\s*(export\s+)?type\s+\w+\s*=' "$file" >> "$symbols_file" 2>/dev/null || true
      # Enums
      grep -nP '^\s*(export\s+)?enum\s+\w+' "$file" >> "$symbols_file" 2>/dev/null || true
      ;;

    python)
      # Functions: def name(
      grep -nP '^\s*(async\s+)?def\s+\w+' "$file" >> "$symbols_file" 2>/dev/null || true
      # Classes: class Name
      grep -nP '^\s*class\s+\w+' "$file" >> "$symbols_file" 2>/dev/null || true
      ;;

    rust)
      # Functions: pub fn name, fn name
      grep -nP '^\s*(pub(\(.*?\))?\s+)?(async\s+)?fn\s+\w+' "$file" >> "$symbols_file" 2>/dev/null || true
      # Structs: pub struct Name
      grep -nP '^\s*(pub(\(.*?\))?\s+)?struct\s+\w+' "$file" >> "$symbols_file" 2>/dev/null || true
      # Enums: pub enum Name
      grep -nP '^\s*(pub(\(.*?\))?\s+)?enum\s+\w+' "$file" >> "$symbols_file" 2>/dev/null || true
      # Traits: pub trait Name
      grep -nP '^\s*(pub(\(.*?\))?\s+)?trait\s+\w+' "$file" >> "$symbols_file" 2>/dev/null || true
      # Impl blocks
      grep -nP '^\s*impl(<.*?>)?\s+\w+' "$file" >> "$symbols_file" 2>/dev/null || true
      ;;

    go)
      # Functions: func Name(, func (r Receiver) Name(
      grep -nP '^\s*func\s+(\(.*?\)\s+)?\w+' "$file" >> "$symbols_file" 2>/dev/null || true
      # Types: type Name struct/interface
      grep -nP '^\s*type\s+\w+\s+(struct|interface)' "$file" >> "$symbols_file" 2>/dev/null || true
      ;;

    java|kotlin)
      # Classes
      grep -nP '^\s*(public|private|protected)?\s*(static\s+)?(abstract\s+)?(class|interface|enum)\s+\w+' "$file" >> "$symbols_file" 2>/dev/null || true
      # Methods
      grep -nP '^\s*(public|private|protected)?\s*(static\s+)?(abstract\s+)?\w+\s+\w+\s*\(' "$file" >> "$symbols_file" 2>/dev/null || true
      ;;

    c|cpp)
      # Functions (heuristic: type name( at start of line)
      grep -nP '^\w[\w\s\*]+\s+\w+\s*\(' "$file" >> "$symbols_file" 2>/dev/null || true
      # Structs/classes
      grep -nP '^\s*(typedef\s+)?struct\s+\w+' "$file" >> "$symbols_file" 2>/dev/null || true
      grep -nP '^\s*class\s+\w+' "$file" >> "$symbols_file" 2>/dev/null || true
      ;;

    ruby)
      # Methods: def name
      grep -nP '^\s*def\s+\w+' "$file" >> "$symbols_file" 2>/dev/null || true
      # Classes/modules
      grep -nP '^\s*(class|module)\s+\w+' "$file" >> "$symbols_file" 2>/dev/null || true
      ;;

    php)
      # Functions/methods
      grep -nP '^\s*(public|private|protected)?\s*(static\s+)?function\s+\w+' "$file" >> "$symbols_file" 2>/dev/null || true
      # Classes
      grep -nP '^\s*(abstract\s+)?class\s+\w+' "$file" >> "$symbols_file" 2>/dev/null || true
      grep -nP '^\s*interface\s+\w+' "$file" >> "$symbols_file" 2>/dev/null || true
      ;;

    swift)
      grep -nP '^\s*(public|private|internal|open)?\s*(static\s+)?(func|class|struct|protocol|enum)\s+\w+' "$file" >> "$symbols_file" 2>/dev/null || true
      ;;

    c_sharp)
      grep -nP '^\s*(public|private|protected|internal)?\s*(static\s+)?(abstract\s+)?(class|interface|struct|enum)\s+\w+' "$file" >> "$symbols_file" 2>/dev/null || true
      grep -nP '^\s*(public|private|protected|internal)?\s*(static\s+)?(async\s+)?\w+\s+\w+\s*\(' "$file" >> "$symbols_file" 2>/dev/null || true
      ;;
  esac

  cat "$symbols_file"
  rm -f "$symbols_file"
}

# ─── Unified extraction ────────────────────────────────────────────────────

extract_symbols() {
  local file="$1"

  if ! is_source_file "$file"; then
    return 0
  fi

  # Try tree-sitter first, fall back to regex
  if has_tree_sitter; then
    ts_extract_symbols "$file" 2>/dev/null || regex_extract_symbols "$file"
  else
    regex_extract_symbols "$file"
  fi
}

# Parse extracted symbols into a structured format (tab-separated)
# Output: TYPE\tNAME\tLINE\tFILE
parse_symbols() {
  local file="$1"
  local lang
  lang=$(detect_language "$file")

  extract_symbols "$file" | while IFS= read -r line; do
    local lineno name type
    lineno=$(echo "$line" | grep -oP '^\d+' || echo "0")

    case "$lang" in
      typescript|javascript)
        if echo "$line" | grep -qP 'function\s+'; then
          name=$(echo "$line" | grep -oP 'function\s+\K\w+')
          type="function"
        elif echo "$line" | grep -qP 'class\s+'; then
          name=$(echo "$line" | grep -oP 'class\s+\K\w+')
          type="class"
        elif echo "$line" | grep -qP 'interface\s+'; then
          name=$(echo "$line" | grep -oP 'interface\s+\K\w+')
          type="interface"
        elif echo "$line" | grep -qP 'type\s+\w+\s*='; then
          name=$(echo "$line" | grep -oP 'type\s+\K\w+')
          type="type"
        elif echo "$line" | grep -qP 'enum\s+'; then
          name=$(echo "$line" | grep -oP 'enum\s+\K\w+')
          type="enum"
        elif echo "$line" | grep -qP '(const|let|var)\s+\w+\s*='; then
          name=$(echo "$line" | grep -oP '(const|let|var)\s+\K\w+')
          type="function"
        else
          continue
        fi
        ;;
      python)
        if echo "$line" | grep -qP 'def\s+'; then
          name=$(echo "$line" | grep -oP 'def\s+\K\w+')
          type="function"
        elif echo "$line" | grep -qP 'class\s+'; then
          name=$(echo "$line" | grep -oP 'class\s+\K\w+')
          type="class"
        else
          continue
        fi
        ;;
      *)
        # Generic extraction
        if echo "$line" | grep -qiP '(function|func|fn|def|method)\s+'; then
          name=$(echo "$line" | grep -oP '(function|func|fn|def|method)\s+\K\w+')
          type="function"
        elif echo "$line" | grep -qiP '(class|struct|interface|trait|protocol|module)\s+'; then
          name=$(echo "$line" | grep -oP '(class|struct|interface|trait|protocol|module)\s+\K\w+')
          type="class"
        elif echo "$line" | grep -qiP '(enum)\s+'; then
          name=$(echo "$line" | grep -oP '(enum)\s+\K\w+')
          type="enum"
        elif echo "$line" | grep -qiP 'type\s+\w+'; then
          name=$(echo "$line" | grep -oP 'type\s+\K\w+')
          type="type"
        else
          continue
        fi
        ;;
    esac

    if [[ -n "${name:-}" ]]; then
      echo -e "${type}\t${name}\t${lineno}\t${file}"
    fi
  done
}

# Analyze a directory recursively
analyze_directory() {
  local dir="$1"
  local exclude_patterns=("node_modules" "dist" "build" ".git" "__pycache__" "vendor" ".venv" "target")

  local find_excludes=""
  for pat in "${exclude_patterns[@]}"; do
    find_excludes="$find_excludes -not -path '*/$pat/*'"
  done

  eval "find '$dir' -type f $find_excludes" 2>/dev/null | while IFS= read -r file; do
    if is_source_file "$file"; then
      parse_symbols "$file"
    fi
  done
}

# Get a summary of symbols in a file
summarize_file() {
  local file="$1"
  local functions=0
  local classes=0
  local types=0
  local enums=0

  while IFS=$'\t' read -r type name lineno filepath; do
    case "$type" in
      function) ((functions++)) || true ;;
      class)    ((classes++)) || true ;;
      type|interface) ((types++)) || true ;;
      enum)     ((enums++)) || true ;;
    esac
  done < <(parse_symbols "$file")

  echo "functions=$functions classes=$classes types=$types enums=$enums"
}
```

### scripts/docsync.sh

```shell
#!/usr/bin/env bash
# DocSync — Main CLI entry point
# Usage: docsync.sh <command> [args...]
#
# Commands:
#   generate <target>       Generate docs for a file or directory (FREE)
#   drift [directory]       Detect documentation drift (PRO+)
#   hooks install           Install git pre-commit hooks (PRO+)
#   hooks uninstall         Remove DocSync git hooks (PRO+)
#   auto-fix [directory]    Auto-regenerate stale docs (PRO+)
#   onboarding [directory]  Generate onboarding guide (TEAM+)
#   architecture [directory] Generate architecture docs (TEAM+)
#   status                  Show DocSync status and license info

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
VERSION="1.0.0"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
BOLD='\033[1m'
NC='\033[0m'

# ─── Helpers ────────────────────────────────────────────────────────────────

log_info()    { echo -e "${BLUE}[DocSync]${NC} $*"; }
log_success() { echo -e "${GREEN}[DocSync]${NC} $*"; }
log_warn()    { echo -e "${YELLOW}[DocSync]${NC} $*"; }
log_error()   { echo -e "${RED}[DocSync]${NC} $*" >&2; }

show_version() {
  echo -e "${BOLD}DocSync${NC} v${VERSION}"
  echo "  Living documentation for your codebase"
  echo "  https://docsync.pages.dev"
}

show_help() {
  show_version
  echo ""
  echo -e "${BOLD}USAGE${NC}"
  echo "  docsync <command> [options]"
  echo ""
  echo -e "${BOLD}FREE COMMANDS${NC}"
  echo "  generate <target>         Generate docs for a file or directory"
  echo ""
  echo -e "${BOLD}PRO COMMANDS${NC} (\$29/user/month)"
  echo "  drift [directory]         Detect documentation drift"
  echo "  hooks install             Install pre-commit hooks"
  echo "  hooks uninstall           Remove DocSync git hooks"
  echo "  auto-fix [directory]      Auto-regenerate stale docs"
  echo ""
  echo -e "${BOLD}TEAM COMMANDS${NC} (\$49/user/month)"
  echo "  onboarding [directory]    Generate onboarding guide"
  echo "  architecture [directory]  Generate architecture docs"
  echo ""
  echo -e "${BOLD}OTHER${NC}"
  echo "  status                    Show license and config info"
  echo "  --help, -h                Show this help"
  echo "  --version, -v             Show version"
  echo ""
  echo "Get a license at ${CYAN}https://docsync.pages.dev${NC}"
}

# ─── License check ──────────────────────────────────────────────────────────

require_license() {
  local required_tier="${1:-pro}"
  source "$SCRIPT_DIR/license.sh"
  check_license "$required_tier"
}

# ─── Command dispatch ───────────────────────────────────────────────────────

main() {
  local cmd="${1:-}"
  shift || true

  case "$cmd" in
    generate)
      local target="${1:-.}"
      log_info "Generating documentation for ${BOLD}$target${NC}"
      source "$SCRIPT_DIR/generate.sh"
      do_generate "$target"
      ;;

    drift)
      require_license "pro"
      local target="${1:-.}"
      log_info "Scanning for documentation drift in ${BOLD}$target${NC}"
      source "$SCRIPT_DIR/drift.sh"
      do_drift "$target"
      ;;

    hooks)
      require_license "pro"
      local subcmd="${1:-}"
      case "$subcmd" in
        install)
          source "$SCRIPT_DIR/hooks-install.sh"
          do_hooks_install
          ;;
        uninstall)
          source "$SCRIPT_DIR/hooks-install.sh"
          do_hooks_uninstall
          ;;
        *)
          log_error "Unknown hooks subcommand: $subcmd"
          echo "  Usage: docsync hooks [install|uninstall]"
          exit 1
          ;;
      esac
      ;;

    auto-fix)
      require_license "pro"
      local target="${1:-.}"
      log_info "Auto-fixing stale documentation in ${BOLD}$target${NC}"
      source "$SCRIPT_DIR/drift.sh"
      source "$SCRIPT_DIR/generate.sh"
      do_auto_fix "$target"
      ;;

    onboarding)
      require_license "team"
      local target="${1:-.}"
      log_info "Generating onboarding guide for ${BOLD}$target${NC}"
      source "$SCRIPT_DIR/generate.sh"
      do_onboarding "$target"
      ;;

    architecture)
      require_license "team"
      local target="${1:-.}"
      log_info "Generating architecture documentation for ${BOLD}$target${NC}"
      source "$SCRIPT_DIR/generate.sh"
      do_architecture "$target"
      ;;

    status)
      show_version
      echo ""
      source "$SCRIPT_DIR/license.sh"
      show_license_status
      ;;

    --help|-h|help)
      show_help
      ;;

    --version|-v)
      show_version
      ;;

    "")
      show_help
      exit 1
      ;;

    *)
      log_error "Unknown command: $cmd"
      echo ""
      show_help
      exit 1
      ;;
  esac
}

main "$@"
```

### scripts/drift.sh

```shell
#!/usr/bin/env bash
# DocSync — Drift Detection Module
# Compares code symbols against existing documentation to find staleness

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/analyze.sh"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
BOLD='\033[1m'
DIM='\033[2m'
NC='\033[0m'

# ─── Doc file discovery ────────────────────────────────────────────────────

find_doc_for_source() {
  local source_file="$1"
  local dir basename name

  dir=$(dirname "$source_file")
  basename=$(basename "$source_file")
  name="${basename%.*}"

  # Check common doc locations
  local candidates=(
    "$dir/$name.md"
    "$dir/README.md"
    "$dir/docs/$name.md"
    "docs/$dir/$name.md"
    "docs/api/$name.md"
    "docs/${name}.md"
  )

  for candidate in "${candidates[@]}"; do
    if [[ -f "$candidate" ]]; then
      echo "$candidate"
      return 0
    fi
  done

  return 1
}

# Check if a symbol name is mentioned in a doc file
symbol_documented() {
  local symbol_name="$1"
  local doc_file="$2"

  grep -qiP "(^#+.*\b${symbol_name}\b|\`${symbol_name}\`|\b${symbol_name}\s*\(|### ${symbol_name}|## ${symbol_name})" "$doc_file" 2>/dev/null
}

# ─── Drift detection ───────────────────────────────────────────────────────

# Returns drift entries: SEVERITY\tSYMBOL\tTYPE\tFILE\tDOC_FILE\tREASON
detect_drift_for_file() {
  local source_file="$1"
  local doc_file

  if ! doc_file=$(find_doc_for_source "$source_file"); then
    # No doc file at all — everything is undocumented
    while IFS=$'\t' read -r type name lineno filepath; do
      echo -e "warning\t$name\t$type\t$source_file\t(none)\tNo documentation file found"
    done < <(parse_symbols "$source_file")
    return
  fi

  local doc_mtime source_mtime
  doc_mtime=$(stat -c %Y "$doc_file" 2>/dev/null || stat -f %m "$doc_file" 2>/dev/null || echo "0")
  source_mtime=$(stat -c %Y "$source_file" 2>/dev/null || stat -f %m "$source_file" 2>/dev/null || echo "0")

  while IFS=$'\t' read -r type name lineno filepath; do
    if ! symbol_documented "$name" "$doc_file"; then
      echo -e "critical\t$name\t$type\t$source_file\t$doc_file\tSymbol not documented"
    elif [[ "$source_mtime" -gt "$doc_mtime" ]]; then
      echo -e "warning\t$name\t$type\t$source_file\t$doc_file\tSource newer than docs (possible drift)"
    else
      echo -e "info\t$name\t$type\t$source_file\t$doc_file\tDocumented and up-to-date"
    fi
  done < <(parse_symbols "$source_file")
}

# ─── Drift report ──────────────────────────────────────────────────────────

generate_drift_report() {
  local target="$1"
  local critical=0 warnings=0 ok=0 total=0
  local report_file
  report_file=$(mktemp)

  echo -e "${BOLD}━━━ DocSync Drift Report ━━━${NC}"
  echo ""

  if [[ -f "$target" ]]; then
    detect_drift_for_file "$target" > "$report_file"
  elif [[ -d "$target" ]]; then
    analyze_directory "$target" | cut -f4 | sort -u | while IFS= read -r file; do
      detect_drift_for_file "$file"
    done > "$report_file"
  fi

  # Count severities
  critical=$(grep -c "^critical" "$report_file" 2>/dev/null || echo "0")
  warnings=$(grep -c "^warning" "$report_file" 2>/dev/null || echo "0")
  ok=$(grep -c "^info" "$report_file" 2>/dev/null || echo "0")
  total=$((critical + warnings + ok))

  # Print critical issues
  if [[ "$critical" -gt 0 ]]; then
    echo -e "${RED}${BOLD}CRITICAL ($critical)${NC} — Undocumented symbols"
    grep "^critical" "$report_file" | while IFS=$'\t' read -r sev name type file doc reason; do
      echo -e "  ${RED}✗${NC} ${BOLD}$name${NC} ${DIM}($type in $file)${NC}"
    done
    echo ""
  fi

  # Print warnings
  if [[ "$warnings" -gt 0 ]]; then
    echo -e "${YELLOW}${BOLD}WARNING ($warnings)${NC} — Possibly stale docs"
    grep "^warning" "$report_file" | while IFS=$'\t' read -r sev name type file doc reason; do
      echo -e "  ${YELLOW}⚠${NC} ${BOLD}$name${NC} ${DIM}($type in $file → $doc)${NC}"
    done
    echo ""
  fi

  # Print summary
  if [[ "$ok" -gt 0 ]]; then
    echo -e "${GREEN}${BOLD}UP TO DATE ($ok)${NC} — Documented symbols"
    echo ""
  fi

  # Summary bar
  echo -e "${BOLD}Summary:${NC} $total symbols analyzed"
  echo -e "  ${GREEN}✓ $ok documented${NC}  ${YELLOW}⚠ $warnings possibly stale${NC}  ${RED}✗ $critical undocumented${NC}"

  if [[ "$critical" -gt 0 ]]; then
    echo ""
    echo -e "${CYAN}Run ${BOLD}docsync auto-fix${NC}${CYAN} to regenerate stale docs automatically.${NC}"
  fi

  rm -f "$report_file"

  # Return exit code based on severity
  if [[ "$critical" -gt 0 ]]; then
    return 2
  elif [[ "$warnings" -gt 0 ]]; then
    return 1
  fi
  return 0
}

# ─── Commands ───────────────────────────────────────────────────────────────

do_drift() {
  local target="${1:-.}"
  generate_drift_report "$target"
}

do_auto_fix() {
  local target="${1:-.}"
  local stale_files

  echo -e "${BLUE}[DocSync]${NC} Scanning for files needing doc updates..."

  stale_files=$(mktemp)

  if [[ -f "$target" ]]; then
    detect_drift_for_file "$target" | grep -P "^(critical|warning)" | cut -f4 | sort -u > "$stale_files"
  elif [[ -d "$target" ]]; then
    analyze_directory "$target" | cut -f4 | sort -u | while IFS= read -r file; do
      detect_drift_for_file "$file"
    done | grep -P "^(critical|warning)" | cut -f4 | sort -u > "$stale_files"
  fi

  local count
  count=$(wc -l < "$stale_files" | tr -d ' ')

  if [[ "$count" -eq 0 ]]; then
    echo -e "${GREEN}[DocSync]${NC} All documentation is up to date!"
    rm -f "$stale_files"
    return 0
  fi

  echo -e "${BLUE}[DocSync]${NC} Found ${BOLD}$count${NC} files with stale or missing docs"
  echo ""

  while IFS= read -r file; do
    echo -e "${BLUE}[DocSync]${NC} Regenerating docs for ${BOLD}$file${NC}"
    do_generate "$file"
  done < "$stale_files"

  rm -f "$stale_files"
  echo ""
  echo -e "${GREEN}[DocSync]${NC} Auto-fix complete. Run ${BOLD}docsync drift${NC} to verify."
}

# ─── Git hook drift check ──────────────────────────────────────────────────

# Called by lefthook pre-commit hook
hook_drift_check() {
  local staged_files
  staged_files=$(git diff --cached --name-only --diff-filter=ACMR 2>/dev/null || true)

  if [[ -z "$staged_files" ]]; then
    return 0
  fi

  local has_drift=false
  local drift_output
  drift_output=$(mktemp)

  while IFS= read -r file; do
    if is_source_file "$file" && [[ -f "$file" ]]; then
      local file_drift
      file_drift=$(detect_drift_for_file "$file" | grep "^critical" || true)
      if [[ -n "$file_drift" ]]; then
        echo "$file_drift" >> "$drift_output"
        has_drift=true
      fi
    fi
  done <<< "$staged_files"

  if [[ "$has_drift" == "true" ]]; then
    echo ""
    echo -e "${RED}${BOLD}━━━ DocSync: Documentation Drift Detected ━━━${NC}"
    echo ""
    echo -e "${RED}The following symbols are undocumented:${NC}"
    while IFS=$'\t' read -r sev name type file doc reason; do
      echo -e "  ${RED}✗${NC} ${BOLD}$name${NC} ${DIM}($type in $file)${NC}"
    done < "$drift_output"
    echo ""
    echo -e "Run ${CYAN}${BOLD}docsync auto-fix${NC} to generate missing docs,"
    echo -e "or commit with ${CYAN}--no-verify${NC} to skip this check."
    echo ""
    rm -f "$drift_output"
    return 1
  fi

  rm -f "$drift_output"
  echo -e "${GREEN}[DocSync]${NC} Documentation is in sync with staged changes."
  return 0
}
```

### scripts/generate.sh

```shell
#!/usr/bin/env bash
# DocSync — Documentation Generation Module
# Generates markdown documentation from code analysis

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
source "$SCRIPT_DIR/analyze.sh"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
BOLD='\033[1m'
DIM='\033[2m'
NC='\033[0m'

# ─── Config ─────────────────────────────────────────────────────────────────

get_output_dir() {
  echo "${DOCSYNC_OUTPUT_DIR:-docs}"
}

# ─── Single file doc generation ─────────────────────────────────────────────

generate_file_doc() {
  local source_file="$1"
  local output_dir
  output_dir=$(get_output_dir)
  local lang
  lang=$(detect_language "$source_file")
  local basename
  basename=$(basename "$source_file")
  local name="${basename%.*}"
  local dir
  dir=$(dirname "$source_file")

  # Collect symbols
  local functions=() classes=() types=() enums=()

  while IFS=$'\t' read -r type sname lineno filepath; do
    case "$type" in
      function)  functions+=("$sname") ;;
      class)     classes+=("$sname") ;;
      type|interface) types+=("$sname") ;;
      enum)      enums+=("$sname") ;;
    esac
  done < <(parse_symbols "$source_file")

  local total=$(( ${#functions[@]} + ${#classes[@]} + ${#types[@]} + ${#enums[@]} ))

  if [[ "$total" -eq 0 ]]; then
    echo -e "${DIM}  Skipping $source_file (no symbols found)${NC}"
    return 0
  fi

  # Determine output path
  local out_file="$dir/$name.md"
  if [[ -n "${DOCSYNC_OUTPUT_DIR:-}" ]]; then
    mkdir -p "$output_dir/$(dirname "$source_file")"
    out_file="$output_dir/${source_file%.*}.md"
  fi

  # Generate markdown
  {
    echo "# \`$basename\`"
    echo ""
    echo "> Auto-generated by [DocSync](https://docsync.pages.dev) — $(date +%Y-%m-%d)"
    echo ""
    echo "**Language:** $lang  "
    echo "**Path:** \`$source_file\`  "
    echo "**Symbols:** $total ($( [[ ${#functions[@]} -gt 0 ]] && echo "${#functions[@]} functions, " )$( [[ ${#classes[@]} -gt 0 ]] && echo "${#classes[@]} classes, " )$( [[ ${#types[@]} -gt 0 ]] && echo "${#types[@]} types, " )$( [[ ${#enums[@]} -gt 0 ]] && echo "${#enums[@]} enums" ))"
    echo ""
    echo "---"
    echo ""

    # Table of contents
    echo "## Table of Contents"
    echo ""
    if [[ ${#classes[@]} -gt 0 ]]; then
      echo "### Classes"
      for c in "${classes[@]}"; do
        echo "- [\`$c\`](#${c,,})"
      done
      echo ""
    fi
    if [[ ${#functions[@]} -gt 0 ]]; then
      echo "### Functions"
      for f in "${functions[@]}"; do
        echo "- [\`$f\`](#${f,,})"
      done
      echo ""
    fi
    if [[ ${#types[@]} -gt 0 ]]; then
      echo "### Types"
      for t in "${types[@]}"; do
        echo "- [\`$t\`](#${t,,})"
      done
      echo ""
    fi
    if [[ ${#enums[@]} -gt 0 ]]; then
      echo "### Enums"
      for e in "${enums[@]}"; do
        echo "- [\`$e\`](#${e,,})"
      done
      echo ""
    fi

    echo "---"
    echo ""

    # Detail sections
    if [[ ${#classes[@]} -gt 0 ]]; then
      echo "## Classes"
      echo ""
      for c in "${classes[@]}"; do
        echo "### \`$c\`"
        echo ""
        echo "<!-- TODO: Add description for $c -->"
        echo ""
        # Try to extract the class signature from source
        local sig
        sig=$(grep -nP "(class|struct|interface|trait)\s+${c}" "$source_file" | head -1 || true)
        if [[ -n "$sig" ]]; then
          echo "\`\`\`$lang"
          echo "$sig" | sed 's/^[0-9]*://'
          echo "\`\`\`"
          echo ""
        fi
      done
    fi

    if [[ ${#functions[@]} -gt 0 ]]; then
      echo "## Functions"
      echo ""
      for f in "${functions[@]}"; do
        echo "### \`$f\`"
        echo ""
        echo "<!-- TODO: Add description for $f -->"
        echo ""
        local sig
        sig=$(grep -nP "(function|func|fn|def|const|let|var)\s+${f}" "$source_file" | head -1 || true)
        if [[ -n "$sig" ]]; then
          echo "\`\`\`$lang"
          echo "$sig" | sed 's/^[0-9]*://'
          echo "\`\`\`"
          echo ""
        fi
        echo "**Parameters:**"
        echo ""
        echo "| Name | Type | Description |"
        echo "|------|------|-------------|"
        echo "| <!-- TODO --> | <!-- TODO --> | <!-- TODO --> |"
        echo ""
        echo "**Returns:** <!-- TODO -->"
        echo ""
      done
    fi

    if [[ ${#types[@]} -gt 0 ]]; then
      echo "## Types"
      echo ""
      for t in "${types[@]}"; do
        echo "### \`$t\`"
        echo ""
        echo "<!-- TODO: Add description for $t -->"
        echo ""
        local sig
        sig=$(grep -nP "(type|interface)\s+${t}" "$source_file" | head -1 || true)
        if [[ -n "$sig" ]]; then
          echo "\`\`\`$lang"
          echo "$sig" | sed 's/^[0-9]*://'
          echo "\`\`\`"
          echo ""
        fi
      done
    fi

    if [[ ${#enums[@]} -gt 0 ]]; then
      echo "## Enums"
      echo ""
      for e in "${enums[@]}"; do
        echo "### \`$e\`"
        echo ""
        echo "<!-- TODO: Add description for $e -->"
        echo ""
      done
    fi

  } > "$out_file"

  echo -e "  ${GREEN}✓${NC} Generated ${BOLD}$out_file${NC} (${total} symbols)"
}

# ─── Directory doc generation ───────────────────────────────────────────────

generate_directory_readme() {
  local dir="$1"
  local readme="$dir/README.md"
  local project_name
  project_name=$(basename "$(cd "$dir" && pwd)")

  # Collect all source files and their symbols
  local total_files=0
  local total_symbols=0
  local file_list
  file_list=$(mktemp)

  while IFS= read -r file; do
    if is_source_file "$file"; then
      local summary
      summary=$(summarize_file "$file")
      echo "$file|$summary" >> "$file_list"
      ((total_files++)) || true
    fi
  done < <(find "$dir" -maxdepth 3 -type f \
    -not -path '*/node_modules/*' \
    -not -path '*/.git/*' \
    -not -path '*/dist/*' \
    -not -path '*/build/*' \
    -not -path '*/__pycache__/*' \
    -not -path '*/vendor/*' \
    -not -path '*/.venv/*' \
    -not -path '*/target/*' 2>/dev/null | sort)

  {
    echo "# $project_name"
    echo ""
    echo "> Auto-generated by [DocSync](https://docsync.pages.dev) — $(date +%Y-%m-%d)"
    echo ""
    echo "## Overview"
    echo ""
    echo "<!-- TODO: Add project description -->"
    echo ""
    echo "## Project Structure"
    echo ""
    echo "| File | Functions | Classes | Types | Enums |"
    echo "|------|-----------|---------|-------|-------|"

    while IFS='|' read -r file summary; do
      local funcs classes types enums
      funcs=$(echo "$summary" | grep -oP 'functions=\K\d+')
      classes=$(echo "$summary" | grep -oP 'classes=\K\d+')
      types=$(echo "$summary" | grep -oP 'types=\K\d+')
      enums=$(echo "$summary" | grep -oP 'enums=\K\d+')
      local rel_file="${file#$dir/}"
      echo "| \`$rel_file\` | $funcs | $classes | $types | $enums |"
    done < "$file_list"

    echo ""
    echo "**Total:** $total_files source files"
    echo ""
    echo "## Getting Started"
    echo ""
    echo "<!-- TODO: Add setup instructions -->"
    echo ""
    echo "## API Reference"
    echo ""
    echo "See individual file documentation for detailed API reference."
    echo ""

  } > "$readme"

  rm -f "$file_list"
  echo -e "  ${GREEN}✓${NC} Generated ${BOLD}$readme${NC} ($total_files files analyzed)"
}

# ─── Onboarding guide (TEAM tier) ──────────────────────────────────────────

do_onboarding() {
  local target="${1:-.}"
  local output="$target/docs/ONBOARDING.md"
  mkdir -p "$(dirname "$output")"

  local project_name
  project_name=$(basename "$(cd "$target" && pwd)")

  # Analyze project structure
  local lang_counts
  lang_counts=$(mktemp)

  find "$target" -type f \
    -not -path '*/node_modules/*' \
    -not -path '*/.git/*' \
    -not -path '*/dist/*' \
    -not -path '*/build/*' 2>/dev/null | while IFS= read -r f; do
    detect_language "$f"
  done | grep -v "unknown" | sort | uniq -c | sort -rn > "$lang_counts"

  local primary_lang
  primary_lang=$(head -1 "$lang_counts" | awk '{print $2}')

  {
    echo "# Onboarding Guide: $project_name"
    echo ""
    echo "> Auto-generated by [DocSync](https://docsync.pages.dev) — $(date +%Y-%m-%d)"
    echo ""
    echo "## Welcome"
    echo ""
    echo "This guide will help you get up to speed with the **$project_name** codebase."
    echo ""
    echo "## Tech Stack"
    echo ""
    echo "| Language | Files |"
    echo "|----------|-------|"
    while read -r count lang; do
      [[ -z "$lang" ]] && continue
      echo "| $lang | $count |"
    done < "$lang_counts"
    echo ""
    echo "**Primary language:** $primary_lang"
    echo ""
    echo "## Prerequisites"
    echo ""
    echo "<!-- TODO: List required tools, SDKs, and accounts -->"
    echo ""
    echo "## Setup"
    echo ""
    echo "\`\`\`bash"
    echo "# Clone the repository"
    echo "git clone <repo-url>"
    echo "cd $project_name"
    echo ""
    # Detect package manager
    if [[ -f "$target/package.json" ]]; then
      echo "# Install dependencies"
      if [[ -f "$target/pnpm-lock.yaml" ]]; then
        echo "pnpm install"
      elif [[ -f "$target/yarn.lock" ]]; then
        echo "yarn install"
      else
        echo "npm install"
      fi
    elif [[ -f "$target/requirements.txt" ]]; then
      echo "# Install dependencies"
      echo "pip install -r requirements.txt"
    elif [[ -f "$target/Cargo.toml" ]]; then
      echo "# Build the project"
      echo "cargo build"
    elif [[ -f "$target/go.mod" ]]; then
      echo "# Download dependencies"
      echo "go mod download"
    fi
    echo "\`\`\`"
    echo ""
    echo "## Key Directories"
    echo ""
    echo "| Directory | Purpose |"
    echo "|-----------|---------|"
    for d in src lib app api config test tests spec docs scripts; do
      if [[ -d "$target/$d" ]]; then
        echo "| \`$d/\` | <!-- TODO: Describe purpose --> |"
      fi
    done
    echo ""
    echo "## Key Concepts"
    echo ""
    echo "<!-- TODO: List 3-5 key architectural concepts new developers should understand -->"
    echo ""
    echo "## Common Tasks"
    echo ""
    echo "<!-- TODO: Add common development tasks and commands -->"
    echo ""
    echo "## Architecture"
    echo ""
    echo "See [ARCHITECTURE.md](ARCHITECTURE.md) for detailed architecture documentation."
    echo ""
    echo "---"
    echo ""
    echo "*Generated by DocSync. Fill in the TODO sections to complete this guide.*"

  } > "$output"

  rm -f "$lang_counts"
  echo -e "  ${GREEN}✓${NC} Generated ${BOLD}$output${NC}"
}

# ─── Architecture doc (TEAM tier) ──────────────────────────────────────────

do_architecture() {
  local target="${1:-.}"
  local output="$target/docs/ARCHITECTURE.md"
  mkdir -p "$(dirname "$output")"

  local project_name
  project_name=$(basename "$(cd "$target" && pwd)")

  # Find top-level directories
  local top_dirs
  top_dirs=$(find "$target" -maxdepth 1 -type d \
    -not -name '.*' \
    -not -name 'node_modules' \
    -not -name 'dist' \
    -not -name 'build' \
    -not -name '__pycache__' \
    -not -path "$target" 2>/dev/null | sort)

  {
    echo "# Architecture: $project_name"
    echo ""
    echo "> Auto-generated by [DocSync](https://docsync.pages.dev) — $(date +%Y-%m-%d)"
    echo ""
    echo "## High-Level Overview"
    echo ""
    echo "<!-- TODO: Describe the system at a high level -->"
    echo ""
    echo "## Module Map"
    echo ""
    echo "\`\`\`"
    echo "$project_name/"
    while IFS= read -r d; do
      local dirname
      dirname=$(basename "$d")
      local file_count
      file_count=$(find "$d" -type f 2>/dev/null | wc -l | tr -d ' ')
      echo "├── $dirname/    ($file_count files)"
    done <<< "$top_dirs"
    echo "\`\`\`"
    echo ""
    echo "## Components"
    echo ""

    while IFS= read -r d; do
      local dirname
      dirname=$(basename "$d")
      local symbol_count
      symbol_count=$(analyze_directory "$d" 2>/dev/null | wc -l | tr -d ' ')
      echo "### \`$dirname/\`"
      echo ""
      echo "**Symbols:** $symbol_count  "
      echo "**Purpose:** <!-- TODO: Describe this module's responsibility -->"
      echo ""
      echo "**Key files:**"
      echo ""
      find "$d" -maxdepth 1 -type f -name '*.ts' -o -name '*.js' -o -name '*.py' -o -name '*.go' -o -name '*.rs' 2>/dev/null | head -10 | while IFS= read -r f; do
        echo "- \`$(basename "$f")\`"
      done
      echo ""
    done <<< "$top_dirs"

    echo "## Data Flow"
    echo ""
    echo "<!-- TODO: Describe how data flows through the system -->"
    echo ""
    echo "## Dependencies"
    echo ""
    echo "<!-- TODO: List key external dependencies and their purpose -->"
    echo ""
    echo "## Decision Log"
    echo ""
    echo "| Date | Decision | Rationale |"
    echo "|------|----------|-----------|"
    echo "| $(date +%Y-%m-%d) | Initial architecture doc | Auto-generated by DocSync |"
    echo ""
    echo "---"
    echo ""
    echo "*Generated by DocSync. Fill in the TODO sections to complete this document.*"

  } > "$output"

  echo -e "  ${GREEN}✓${NC} Generated ${BOLD}$output${NC}"
}

# ─── Main generation entry point ───────────────────────────────────────────

do_generate() {
  local target="$1"

  if [[ -f "$target" ]]; then
    generate_file_doc "$target"
  elif [[ -d "$target" ]]; then
    echo -e "${BLUE}[DocSync]${NC} Generating docs for directory: ${BOLD}$target${NC}"
    echo ""

    # Generate README for the directory
    generate_directory_readme "$target"

    # Generate individual file docs
    find "$target" -maxdepth 3 -type f \
      -not -path '*/node_modules/*' \
      -not -path '*/.git/*' \
      -not -path '*/dist/*' \
      -not -path '*/build/*' \
      -not -path '*/__pycache__/*' \
      -not -path '*/vendor/*' \
      -not -path '*/.venv/*' \
      -not -path '*/target/*' 2>/dev/null | sort | while IFS= read -r file; do
      if is_source_file "$file"; then
        generate_file_doc "$file"
      fi
    done

    echo ""
    echo -e "${GREEN}[DocSync]${NC} Documentation generation complete."
  else
    echo -e "${RED}[DocSync]${NC} Target not found: $target" >&2
    return 1
  fi
}
```

### scripts/hooks-install.sh

```shell
#!/usr/bin/env bash
# DocSync — Git Hooks Installation Module
# Installs/uninstalls lefthook-based pre-commit hooks for drift detection

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
BOLD='\033[1m'
NC='\033[0m'

# ─── Helpers ────────────────────────────────────────────────────────────────

check_lefthook() {
  if ! command -v lefthook &>/dev/null; then
    echo -e "${RED}[DocSync]${NC} lefthook is not installed."
    echo ""
    echo "Install it with one of:"
    echo "  brew install lefthook"
    echo "  npm install -g @evilmartians/lefthook"
    echo "  go install github.com/evilmartians/lefthook@latest"
    echo ""
    echo "Then run ${CYAN}docsync hooks install${NC} again."
    return 1
  fi
}

check_git_repo() {
  if ! git rev-parse --git-dir &>/dev/null 2>&1; then
    echo -e "${RED}[DocSync]${NC} Not inside a git repository."
    return 1
  fi
}

get_repo_root() {
  git rev-parse --show-toplevel 2>/dev/null
}

# ─── Install hooks ─────────────────────────────────────────────────────────

do_hooks_install() {
  check_lefthook || return 1
  check_git_repo || return 1

  local repo_root
  repo_root=$(get_repo_root)

  echo -e "${BLUE}[DocSync]${NC} Installing git hooks in ${BOLD}$repo_root${NC}"
  echo ""

  # Copy lefthook config
  local lefthook_config="$repo_root/lefthook.yml"
  local docsync_config="$SKILL_DIR/config/lefthook.yml"

  if [[ -f "$lefthook_config" ]]; then
    # Merge with existing config
    echo -e "${YELLOW}[DocSync]${NC} Existing lefthook.yml found — merging DocSync hooks"

    # Check if DocSync hooks already present
    if grep -q "docsync" "$lefthook_config" 2>/dev/null; then
      echo -e "${GREEN}[DocSync]${NC} DocSync hooks already configured in lefthook.yml"
    else
      # Append DocSync hooks section
      echo "" >> "$lefthook_config"
      echo "# ─── DocSync hooks ───────────────────────────" >> "$lefthook_config"
      cat "$docsync_config" | grep -A 100 "pre-commit:" >> "$lefthook_config"
      echo -e "${GREEN}✓${NC} Appended DocSync hooks to existing lefthook.yml"
    fi
  else
    # Create fresh config
    cp "$docsync_config" "$lefthook_config"
    echo -e "${GREEN}✓${NC} Created ${BOLD}lefthook.yml${NC}"
  fi

  # Install lefthook into git hooks
  (cd "$repo_root" && lefthook install)
  echo ""
  echo -e "${GREEN}[DocSync]${NC} Git hooks installed successfully!"
  echo ""
  echo "DocSync will now check for documentation drift on every commit."
  echo ""
  echo "  ${BOLD}How it works:${NC}"
  echo "  1. On each commit, DocSync analyzes staged source files"
  echo "  2. Compares code symbols against existing documentation"
  echo "  3. Blocks the commit if critical drift is detected"
  echo "  4. Suggests running ${CYAN}docsync auto-fix${NC} to regenerate stale docs"
  echo ""
  echo "  To skip the check once: ${CYAN}git commit --no-verify${NC}"
  echo "  To remove hooks: ${CYAN}docsync hooks uninstall${NC}"
}

# ─── Uninstall hooks ───────────────────────────────────────────────────────

do_hooks_uninstall() {
  check_git_repo || return 1

  local repo_root
  repo_root=$(get_repo_root)

  echo -e "${BLUE}[DocSync]${NC} Removing DocSync hooks from ${BOLD}$repo_root${NC}"

  local lefthook_config="$repo_root/lefthook.yml"

  if [[ -f "$lefthook_config" ]]; then
    # Check if there are non-DocSync hooks
    local non_docsync_lines
    non_docsync_lines=$(grep -v -i "docsync" "$lefthook_config" | grep -v "^#" | grep -v "^$" | wc -l | tr -d ' ')

    if [[ "$non_docsync_lines" -gt 2 ]]; then
      # Other hooks exist — just remove DocSync section
      # Remove lines between DocSync markers
      local tmp
      tmp=$(mktemp)
      sed '/# ─── DocSync hooks/,/^$/d' "$lefthook_config" > "$tmp"
      # Also remove any docsync-specific entries
      grep -v "docsync" "$tmp" > "$lefthook_config" 2>/dev/null || mv "$tmp" "$lefthook_config"
      rm -f "$tmp"
      echo -e "${GREEN}✓${NC} Removed DocSync section from lefthook.yml (other hooks preserved)"
    else
      # Only DocSync hooks — remove the whole file
      rm -f "$lefthook_config"
      echo -e "${GREEN}✓${NC} Removed lefthook.yml"

      # Uninstall lefthook from git
      if command -v lefthook &>/dev/null; then
        (cd "$repo_root" && lefthook uninstall 2>/dev/null || true)
      fi
    fi
  else
    echo -e "${YELLOW}[DocSync]${NC} No lefthook.yml found — nothing to uninstall"
  fi

  echo -e "${GREEN}[DocSync]${NC} Hooks uninstalled."
}
```

### scripts/license.sh

```shell
#!/usr/bin/env bash
# DocSync — License Validation Module
# Validates JWT license keys offline (no network calls)
# License keys encode: tier (free/pro/team/enterprise), seats, expiry

set -euo pipefail

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
BOLD='\033[1m'
DIM='\033[2m'
NC='\033[0m'

# ─── Config paths ──────────────────────────────────────────────────────────

OPENCLAW_CONFIG="${HOME}/.openclaw/openclaw.json"
DOCSYNC_LICENSE_KEY="${DOCSYNC_LICENSE_KEY:-}"

# Tier hierarchy
declare -A TIER_LEVELS=(
  [free]=0
  [pro]=1
  [team]=2
  [enterprise]=3
)

# ─── License key extraction ────────────────────────────────────────────────

get_license_key() {
  # Priority: env var > openclaw config
  if [[ -n "$DOCSYNC_LICENSE_KEY" ]]; then
    echo "$DOCSYNC_LICENSE_KEY"
    return 0
  fi

  # Try openclaw config
  if [[ -f "$OPENCLAW_CONFIG" ]]; then
    local key
    # Extract apiKey from skills.entries.docsync.apiKey
    # Using python for JSON parsing (widely available)
    if command -v python3 &>/dev/null; then
      key=$(python3 -c "
import json, sys
try:
    with open('$OPENCLAW_CONFIG') as f:
        cfg = json.load(f)
    print(cfg.get('skills', {}).get('entries', {}).get('docsync', {}).get('apiKey', ''))
except:
    pass
" 2>/dev/null)
    elif command -v python &>/dev/null; then
      key=$(python -c "
import json, sys
try:
    with open('$OPENCLAW_CONFIG') as f:
        cfg = json.load(f)
    print(cfg.get('skills', {}).get('entries', {}).get('docsync', {}).get('apiKey', ''))
except:
    pass
" 2>/dev/null)
    elif command -v node &>/dev/null; then
      key=$(node -e "
try {
  const cfg = require('$OPENCLAW_CONFIG');
  console.log(cfg?.skills?.entries?.docsync?.apiKey || '');
} catch(e) {}
" 2>/dev/null)
    elif command -v jq &>/dev/null; then
      key=$(jq -r '.skills.entries.docsync.apiKey // ""' "$OPENCLAW_CONFIG" 2>/dev/null)
    fi

    if [[ -n "${key:-}" ]]; then
      echo "$key"
      return 0
    fi
  fi

  return 1
}

# ─── JWT decoding (base64 only — no crypto verification for offline use) ─

decode_jwt_payload() {
  local token="$1"
  # JWT format: header.payload.signature
  local payload
  payload=$(echo "$token" | cut -d. -f2)

  # Add padding if needed
  local padded="$payload"
  local mod=$((${#payload} % 4))
  if [[ $mod -eq 2 ]]; then
    padded="${payload}=="
  elif [[ $mod -eq 3 ]]; then
    padded="${payload}="
  fi

  # Decode base64url (replace - with + and _ with /)
  echo "$padded" | tr '_-' '/+' | base64 -d 2>/dev/null || \
  echo "$padded" | tr '_-' '/+' | base64 -D 2>/dev/null || \
  echo "$padded" | tr '_-' '/+' | openssl base64 -d 2>/dev/null || \
  return 1
}

extract_field() {
  local json="$1"
  local field="$2"

  if command -v python3 &>/dev/null; then
    python3 -c "import json; print(json.loads('$json').get('$field', ''))" 2>/dev/null
  elif command -v node &>/dev/null; then
    node -e "console.log(JSON.parse('$json')['$field'] || '')" 2>/dev/null
  elif command -v jq &>/dev/null; then
    echo "$json" | jq -r ".$field // \"\"" 2>/dev/null
  else
    # Crude regex fallback
    echo "$json" | grep -oP "\"$field\"\s*:\s*\"?\K[^\",$}]+" 2>/dev/null || echo ""
  fi
}

# ─── License validation ────────────────────────────────────────────────────

check_license() {
  local required_tier="${1:-pro}"
  local required_level="${TIER_LEVELS[$required_tier]:-1}"

  # Get the license key
  local key
  if ! key=$(get_license_key) || [[ -z "$key" ]]; then
    echo -e "${RED}${BOLD}━━━ DocSync License Required ━━━${NC}"
    echo ""
    echo -e "This feature requires a ${BOLD}${required_tier}${NC} license."
    echo ""
    echo -e "Get your license at: ${CYAN}${BOLD}https://docsync.pages.dev/pricing${NC}"
    echo ""
    echo "Then add it to your config:"
    echo ""
    echo -e "  ${DIM}# In ~/.openclaw/openclaw.json:${NC}"
    echo -e "  ${CYAN}\"skills\": { \"entries\": { \"docsync\": { \"apiKey\": \"YOUR_KEY\" } } }${NC}"
    echo ""
    echo -e "  ${DIM}# Or set the environment variable:${NC}"
    echo -e "  ${CYAN}export DOCSYNC_LICENSE_KEY=\"YOUR_KEY\"${NC}"
    echo ""
    return 1
  fi

  # Decode the JWT payload
  local payload
  if ! payload=$(decode_jwt_payload "$key"); then
    echo -e "${RED}[DocSync]${NC} Invalid license key format."
    echo -e "Get a valid license at: ${CYAN}https://docsync.pages.dev/pricing${NC}"
    return 1
  fi

  # Extract fields
  local tier expiry seats
  tier=$(extract_field "$payload" "tier")
  expiry=$(extract_field "$payload" "exp")
  seats=$(extract_field "$payload" "seats")

  # Validate tier
  local actual_level="${TIER_LEVELS[$tier]:-0}"
  if [[ "$actual_level" -lt "$required_level" ]]; then
    echo -e "${RED}[DocSync]${NC} This feature requires ${BOLD}$required_tier${NC} tier."
    echo -e "Your current tier: ${BOLD}$tier${NC}"
    echo ""
    echo -e "Upgrade at: ${CYAN}https://docsync.pages.dev/upgrade${NC}"
    return 1
  fi

  # Validate expiry
  if [[ -n "$expiry" ]]; then
    local now
    now=$(date +%s)
    if [[ "$now" -gt "$expiry" ]]; then
      local expiry_date
      expiry_date=$(date -d "@$expiry" +%Y-%m-%d 2>/dev/null || date -r "$expiry" +%Y-%m-%d 2>/dev/null || echo "unknown")
      echo -e "${RED}[DocSync]${NC} License expired on ${BOLD}$expiry_date${NC}."
      echo -e "Renew at: ${CYAN}https://docsync.pages.dev/renew${NC}"
      return 1
    fi
  fi

  # License valid
  return 0
}

# ─── Status display ────────────────────────────────────────────────────────

show_license_status() {
  local key
  if ! key=$(get_license_key) || [[ -z "$key" ]]; then
    echo -e "License: ${YELLOW}Free tier${NC}"
    echo -e "  Available commands: generate"
    echo -e "  Upgrade at: ${CYAN}https://docsync.pages.dev/pricing${NC}"
    return
  fi

  local payload
  if ! payload=$(decode_jwt_payload "$key"); then
    echo -e "License: ${RED}Invalid key${NC}"
    return
  fi

  local tier expiry seats
  tier=$(extract_field "$payload" "tier")
  expiry=$(extract_field "$payload" "exp")
  seats=$(extract_field "$payload" "seats")

  # Check if expired
  local now
  now=$(date +%s)
  local status_color="$GREEN"
  local status_text="Active"
  if [[ -n "$expiry" && "$now" -gt "$expiry" ]]; then
    status_color="$RED"
    status_text="Expired"
  fi

  local expiry_date="Never"
  if [[ -n "$expiry" ]]; then
    expiry_date=$(date -d "@$expiry" +%Y-%m-%d 2>/dev/null || date -r "$expiry" +%Y-%m-%d 2>/dev/null || echo "unknown")
  fi

  echo -e "License: ${status_color}${BOLD}${tier^^}${NC} (${status_color}${status_text}${NC})"
  echo -e "  Seats: ${seats:-unlimited}"
  echo -e "  Expires: $expiry_date"
  echo ""

  case "$tier" in
    pro)
      echo -e "  Available: generate, drift, hooks, auto-fix"
      echo -e "  Upgrade to Team for: onboarding, architecture"
      ;;
    team)
      echo -e "  Available: generate, drift, hooks, auto-fix, onboarding, architecture"
      ;;
    enterprise)
      echo -e "  Available: All features + priority support"
      ;;
  esac
}
```

