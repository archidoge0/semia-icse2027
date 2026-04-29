---
name: git-changelog
description: Generate changelogs from git commits. Supports markdown, plain text, and JSON output with date ranges and tag-based filtering.
---

# Git Changelog

## When to use

Generate a human-readable changelog from git commit history. Works with any git repository.

## Setup

No dependencies required. Uses only git and bash.

## How to

### Basic changelog (last 30 days or since last tag)

```bash
bash scripts/changelog.sh --repo /path/to/repo
```

### Since a specific date

```bash
bash scripts/changelog.sh --repo /path/to/repo --since "2026-01-01"
```

### Date range

```bash
bash scripts/changelog.sh --repo /path/to/repo --since "2026-01-01" --until "2026-02-01"
```

### JSON output (for programmatic use)

```bash
bash scripts/changelog.sh --repo /path/to/repo --format json
```

### Plain text output

```bash
bash scripts/changelog.sh --repo /path/to/repo --format plain
```

## Output Formats

| Format | Description |
|--------|-------------|
| `markdown` | Default. Headers, commit hashes, authors, dates |
| `plain` | Simple bullet list |
| `json` | Array of commit objects with hash, subject, author, date, type |

## Options

| Flag | Description | Default |
|------|-------------|---------|
| `--repo <path>` | Repository path | Current directory |
| `--since <date>` | Start date | Last tag or 30 days ago |
| `--until <date>` | End date | Now |
| `--format <fmt>` | Output format | markdown |
| `--group` | Group by conventional commit type | Off (needs bash 4+) |

## Notes

- Automatically detects the last git tag and uses it as the start point
- Excludes merge commits for cleaner output
- Conventional commit types (feat/fix/docs/etc) are extracted for JSON output
- `--group` mode requires bash 4+ (macOS ships with 3.2; install via `brew install bash`)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rogue-agent1",
  "slug": "git-changelog-gen",
  "displayName": "Git Changelog Generator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771286673760,
    "commit": "https://github.com/openclaw/skills/commit/7e2b2c3397017d63e98e6a95ea1c8ba6b3ad8c14"
  },
  "history": []
}
```

### scripts/changelog.sh

```shell
#!/opt/homebrew/bin/bash
# git-changelog — Generate a changelog from git commits
# Usage: changelog.sh [options]
#   --since <date>     Start date (default: last tag or 30 days ago)
#   --until <date>     End date (default: now)
#   --format <fmt>     Output format: markdown (default), plain, json
#   --group            Group by conventional commit type (feat/fix/chore/etc)
#   --repo <path>      Repository path (default: current directory)
#   -h, --help         Show help

set -euo pipefail

FORMAT="markdown"
GROUP=false
REPO="."
SINCE=""
UNTIL=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --since) SINCE="$2"; shift 2 ;;
    --until) UNTIL="$2"; shift 2 ;;
    --format) FORMAT="$2"; shift 2 ;;
    --group) GROUP=true; shift ;;
    --repo) REPO="$2"; shift 2 ;;
    -h|--help)
      head -8 "$0" | tail -7 | sed 's/^# //'
      exit 0 ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
done

cd "$REPO"

if ! git rev-parse --git-dir &>/dev/null; then
  echo "Error: not a git repository" >&2
  exit 1
fi

# Determine --since
if [[ -z "$SINCE" ]]; then
  LAST_TAG=$(git describe --tags --abbrev=0 2>/dev/null || echo "")
  if [[ -n "$LAST_TAG" ]]; then
    SINCE="$LAST_TAG"
    RANGE="${LAST_TAG}..HEAD"
  else
    SINCE="$(date -v-30d '+%Y-%m-%d' 2>/dev/null || date -d '30 days ago' '+%Y-%m-%d')"
    RANGE=""
  fi
else
  RANGE=""
fi

# Build git log command
GIT_ARGS=(log --pretty=format:"%H|%h|%s|%an|%ai" --no-merges)
if [[ -n "$RANGE" ]]; then
  GIT_ARGS+=("$RANGE")
else
  GIT_ARGS+=(--since="$SINCE")
fi
[[ -n "$UNTIL" ]] && GIT_ARGS+=(--until="$UNTIL")

COMMITS=$(git "${GIT_ARGS[@]}" 2>/dev/null || echo "")

if [[ -z "$COMMITS" ]]; then
  echo "No commits found."
  exit 0
fi

REPO_NAME=$(basename "$(git rev-parse --show-toplevel)")

# Output based on format
case "$FORMAT" in
  json)
    echo "["
    FIRST=true
    while IFS='|' read -r hash short subject author date; do
      [[ "$FIRST" == "true" ]] && FIRST=false || echo ","
      # Extract type from conventional commit
      TYPE=""
      if [[ "$subject" =~ ^([a-z]+)\(?.*\)?:\ (.+) ]]; then
        TYPE="${BASH_REMATCH[1]}"
      fi
      printf '  {"hash":"%s","short":"%s","subject":"%s","author":"%s","date":"%s","type":"%s"}' \
        "$hash" "$short" "$(echo "$subject" | sed 's/"/\\"/g')" "$author" "${date%% *}" "$TYPE"
    done <<< "$COMMITS"
    echo ""
    echo "]"
    ;;
  plain)
    while IFS='|' read -r hash short subject author date; do
      echo "* ${short} ${subject} (${author}, ${date%% *})"
    done <<< "$COMMITS"
    ;;
  markdown)
    echo "# Changelog — ${REPO_NAME}"
    echo ""
    if [[ -n "${RANGE:-}" ]]; then
      echo "Changes since \`${LAST_TAG}\`:"
    else
      echo "Changes since ${SINCE}:"
    fi
    echo ""

    if [[ "$GROUP" == "true" ]]; then
      # Group by conventional commit type
      declare -A GROUPS
      declare -a ORDER
      while IFS='|' read -r hash short subject author date; do
        TYPE="other"
        if [[ "$subject" =~ ^([a-z]+)(\(.*\))?:\ (.+) ]]; then
          TYPE="${BASH_REMATCH[1]}"
        fi
        GROUPS["$TYPE"]+="- \`${short}\` ${subject} — *${author}* (${date%% *})\n"
        if [[ ! " ${ORDER[*]:-} " =~ " ${TYPE} " ]]; then
          ORDER+=("$TYPE")
        fi
      done <<< "$COMMITS"

      # Nice headers for known types
      declare -A HEADERS=(
        [feat]="✨ Features"
        [fix]="🐛 Bug Fixes"
        [docs]="📝 Documentation"
        [refactor]="♻️ Refactoring"
        [test]="✅ Tests"
        [chore]="🔧 Chores"
        [perf]="⚡ Performance"
        [ci]="🔄 CI/CD"
        [style]="💄 Style"
        [build]="📦 Build"
        [other]="📋 Other"
      )

      for TYPE in "${ORDER[@]}"; do
        HEADER="${HEADERS[$TYPE]:-📋 ${TYPE^}}"
        echo "## ${HEADER}"
        echo ""
        echo -e "${GROUPS[$TYPE]}"
      done
    else
      while IFS='|' read -r hash short subject author date; do
        echo "- \`${short}\` ${subject} — *${author}* (${date%% *})"
      done <<< "$COMMITS"
      echo ""
    fi
    ;;
esac
```

### skill.json

```json
{
  "name": "git-changelog",
  "version": "1.0.0",
  "description": "Generate changelogs from git commits in markdown, plain text, or JSON format",
  "author": "rogue-agent1",
  "license": "MIT",
  "tags": ["git", "changelog", "developer-tools", "productivity"],
  "platforms": ["macos", "linux"],
  "dependencies": {
    "cli": ["git", "bash"]
  }
}
```

