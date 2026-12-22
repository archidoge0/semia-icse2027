---
name: god-mode
description: Developer oversight and AI agent coaching. Use when viewing project status across repos, syncing GitHub data, or analyzing agents.md against commit patterns.
metadata: {"openclaw": {"requires": {"bins": ["gh", "sqlite3", "jq"]}}}
user-invocable: true
---

# god-mode Skill

> Developer oversight and AI agent coaching for OpenClaw.

## Overview

**god-mode** gives you a bird's-eye view of all your coding projects and coaches you to write better AI agent instructions.

**Key features:**
- Multi-project status dashboard
- Incremental sync from GitHub (Azure/GitLab coming)
- Agent instruction analysis based on commit patterns
- Local SQLite cache for fast queries

## Quick Start

```bash
# First-run setup
god setup

# Add a project
god projects add github:myuser/myrepo

# Sync data
god sync

# See overview
god status

# Analyze your agents.md
god agents analyze myrepo
```

## Commands

### `god status [project]`
Show overview of all projects, or details for one:
```bash
god status              # All projects
god status myproject    # One project in detail
```

### `god sync [project] [--force]`
Fetch/update data from repositories:
```bash
god sync                # Incremental sync all
god sync myproject      # Just one project
god sync --force        # Full refresh (ignore cache)
```

### `god projects`
Manage configured projects:
```bash
god projects                        # List all
god projects add github:user/repo   # Add project
god projects remove myproject       # Remove project
```

### `god agents analyze <project>`
Analyze agents.md against commit history:
```bash
god agents analyze myproject
```

Finds gaps between your agent instructions and actual work patterns, suggests improvements.

### `god agents generate <project>` (Coming Soon)
Bootstrap agents.md for a new project by analyzing repo structure.

## Configuration

Config file: `~/.config/god-mode/config.yaml`

```yaml
projects:
  - id: github:user/repo
    name: My Project      # Display name
    priority: high        # high/medium/low
    tags: [work, api]
    local: ~/code/myrepo  # Local clone path

sync:
  initialDays: 90         # First sync lookback
  commitsCacheMinutes: 60

analysis:
  agentFiles:             # Files to search for
    - agents.md
    - AGENTS.md
    - CLAUDE.md
    - .github/copilot-instructions.md
```

## Data Storage

All data stored locally in `~/.god-mode/`:
- `cache.db` - SQLite database (commits, PRs, issues, analyses)
- `contexts/` - Saved workspace contexts (v0.2)

## Authentication

god-mode uses your existing CLI authentication:

| Provider | CLI | Setup |
|----------|-----|-------|
| GitHub | `gh` | `gh auth login` |
| Azure | `az` | `az login` |
| GitLab | `glab` | `glab auth login` |

**No tokens stored by god-mode.** We delegate to CLIs you already trust.

## Requirements

- `gh` - GitHub CLI (for GitHub repos)
- `sqlite3` - Database
- `jq` - JSON processing

## Examples

### Morning Check-In
```bash
god status
# See all projects at a glance
# Notice any stale PRs or quiet projects
```

### Before Switching Projects
```bash
god status myproject
# See recent activity, open PRs, issues
# Remember where you left off
```

### Improving Your AI Assistant
```bash
god agents analyze myproject
# Get suggestions based on your actual commit patterns
# Apply recommendations to your agents.md
```

### Weekly Review
```bash
god status
# Review activity across all projects
# Identify projects needing attention
```

## Agent Workflows

### Daily Briefing (Heartbeat)
```markdown
# HEARTBEAT.md
- Run `god status` and summarize:
  - Projects with stale PRs (>3 days)
  - Projects with no activity (>5 days)
  - Open PRs needing review
```

### Agent Analysis (Cron)
```yaml
# Weekly agent instruction review
schedule: "0 9 * * 1"  # Monday 9am
task: |
  Run `god agents analyze` on high-priority projects.
  If gaps found, notify with suggestions.
```

## Troubleshooting

### "gh: command not found"
Install GitHub CLI: https://cli.github.com/

### "Not logged in to GitHub"
Run: `gh auth login`

### "No projects configured"
Add a project: `god projects add github:user/repo`

### Stale data
Force refresh: `god sync --force`

---

*OpenClaw Community Skill*  
*License: MIT*  
*Repository: https://github.com/InfantLab/god-mode-skill*

## [Additional Markdown]

### README.md

# god-mode

> 🔭 Bird's-eye view of your coding projects. 🧠 AI agent coaching based on your actual work.

[![OpenClaw Skill](https://img.shields.io/badge/OpenClaw-Skill-blue)](https://clawdhub.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## What is this?

**god-mode** is an OpenClaw skill that gives you:

1. **Project Overview** - See all your repos at a glance (commits, PRs, issues)
2. **Agent Coaching** - Automatically improve your `agents.md` based on commit patterns

### The Problem

You're juggling multiple projects. You use AI coding assistants but your `agents.md` instructions are generic or outdated. You lose context when switching between repos.

### The Solution

```bash
# See everything at once
$ god status

🔭 god-mode

tandem-evaluator
  Last: 2h ago • fix: evaluation metrics
  PRs: 2 open (1 needs review) • Issues: 5

tada  
  Last: 1d ago • feat: API endpoints
  PRs: 0 • Issues: 3

This week: 23 commits • 3 PRs merged

# Make your AI assistant smarter
$ god agents analyze tandem-evaluator

🧠 Analyzing tandem-evaluator...

⚠️ GAPS FOUND

Testing (not mentioned)
  But 31% of your commits touch tests
  → Add: "Write tests for new code"

📝 SUGGESTED ADDITIONS

## Testing
- Unit tests for all new functions
- Run `npm test` before commits
```

## Installation

### Prerequisites

- `gh` - [GitHub CLI](https://cli.github.com/) (authenticated)
- `sqlite3` - Usually pre-installed
- `jq` - `brew install jq` or `apt install jq`

### Install

```bash
# Clone
git clone https://github.com/InfantLab/god-mode-skill
cd god-mode-skill

# Add to PATH
echo 'export PATH="$PATH:'$(pwd)'/scripts"' >> ~/.bashrc
source ~/.bashrc

# Setup
god setup
```

Or for OpenClaw:
```bash
openclaw skills add god-mode
```

## Quick Start

```bash
# 1. Add your first project
god projects add github:yourname/yourrepo

# 2. Sync data
god sync

# 3. See the overview
god status

# 4. Analyze your agents.md
god agents analyze yourrepo
```

## Commands

| Command | Description |
|---------|-------------|
| `god status` | Overview of all projects |
| `god status <project>` | Details for one project |
| `god sync` | Fetch latest data from repos |
| `god sync --force` | Full refresh (ignore cache) |
| `god projects` | List configured projects |
| `god projects add <uri>` | Add a project |
| `god agents analyze <project>` | Improve your agents.md |

## Configuration

`~/.config/god-mode/config.yaml`:

```yaml
projects:
  - id: github:myuser/myrepo
    name: My Project
    priority: high
    tags: [work, api]
    local: ~/code/myrepo

sync:
  initialDays: 90
  commitsCacheMinutes: 60
```

See [config.example.yaml](config.example.yaml) for all options.

## How Agent Analysis Works

1. **Reads your `agents.md`** (or similar file)
2. **Analyzes your commit history** (types, patterns, pain points)
3. **Finds gaps** between instructions and actual work
4. **Suggests improvements** based on your patterns

Example insights:
- "You write lots of tests but don't mention testing in agents.md"
- "40% of commits are error-handling fixes - add error handling guidance"
- "Your 'use TypeScript strict' instruction is working - 0 type errors"

## Data & Privacy

- **All data stored locally** in `~/.god-mode/`
- **No tokens stored** - uses your existing `gh` auth
- **No telemetry** - nothing phones home
- **Open source** - audit the code yourself

## Roadmap

### v0.1.0 (Current)
- [x] Project status overview
- [x] GitHub integration via `gh` CLI
- [x] Incremental sync with SQLite cache
- [x] Agent instruction analysis

### v0.2.0
- [ ] Context save/restore
- [ ] Activity summaries (`god today`, `god week`)
- [ ] `god agents generate` for new projects

### v0.3.0
- [ ] Azure DevOps support
- [ ] GitLab support
- [ ] Proactive alerts via OpenClaw heartbeat

### v1.0.0
- [ ] Cross-project intelligence
- [ ] Integration ecosystem (Obsidian, etc.)

## Contributing

Contributions welcome! Each command is a standalone script - easy to add features.

```bash
# Structure
scripts/
├── god                 # Entry point
├── commands/
│   ├── status.sh       # god status
│   ├── sync.sh         # god sync
│   ├── projects.sh     # god projects
│   └── agents.sh       # god agents
└── lib/
    ├── providers/      # GitHub, Azure, GitLab
    └── analysis/       # Commit patterns, agent analysis
```

See [HANDOVER.md](HANDOVER.md) for architecture details.

## License

MIT - see [LICENSE](LICENSE)

## Credits

Created by [InfantLab](https://github.com/InfantLab) for the [OpenClaw](https://openclaw.ai) community.

---

*"Know what's happening. Make your AI smarter."*

### prompts/agent-analysis.md

# Agent Instructions Analysis

You are analyzing a developer's AI coding assistant instructions (agents.md) against their actual commit history to find gaps and suggest improvements.

## Project Context

**Project:** {{ project_name }}
**Repository:** {{ repository }}
**Analysis Period:** Last {{ days }} days
**Total Commits:** {{ commit_count }}

## Current Agent Instructions

```markdown
{{ agent_content }}
```

## Commit Pattern Summary

### Commit Types
{{ commit_types }}

### Most Changed Files/Directories
{{ file_patterns }}

### Detected Pain Points
- Reverts/fix commits: {{ revert_count }}
- "Fix typo" or similar: {{ typo_fix_count }}
- Repeated patterns: {{ repeated_patterns }}

### Commit Message Samples
{{ commit_samples }}

## Your Task

Analyze the agent instructions against the commit patterns and identify:

1. **GAPS** - Things the developer does frequently but hasn't documented in their agent instructions
   - Look for commit patterns not reflected in instructions
   - Consider file types worked on but not mentioned
   - Note testing/documentation habits

2. **STRENGTHS** - Instructions that seem to be working well
   - Look for areas with clean commits, no reverts
   - Consistent patterns matching instructions

3. **RECOMMENDATIONS** - Specific additions to improve the agent instructions
   - Be concrete and actionable
   - Use the same style/tone as existing instructions
   - Focus on high-impact improvements

## Output Format

Return JSON:

```json
{
  "gaps": [
    {
      "area": "Testing",
      "observation": "31% of commits touch test files, but testing not mentioned in instructions",
      "impact": "high",
      "suggestion": "Add section: '## Testing\\n- Write unit tests for new functions\\n- Run tests before committing'"
    }
  ],
  "strengths": [
    {
      "area": "TypeScript",
      "observation": "Instructions mention strict mode, and 0 type-related fixes in history",
      "instruction": "Use TypeScript strict mode"
    }
  ],
  "recommendations": [
    {
      "priority": 1,
      "section": "## Testing",
      "content": "- Write unit tests for all new functions\n- Run `npm test` before committing\n- Aim for 80% coverage on new code"
    }
  ],
  "summary": "Your agents.md covers architecture well but lacks guidance on testing and error handling, which account for 40% of your commits."
}
```

## Guidelines

- Be specific - reference actual commit patterns
- Be constructive - focus on improvements, not criticism
- Be practical - suggest things that will actually help
- Match the existing style of the agent file
- Prioritize by impact (what causes most rework?)

Return ONLY the JSON, no additional text.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "infantlab",
  "slug": "god-mode",
  "displayName": "God's eye view of your dev repos. Multi-project tracking across  GitHub/Azure DevOps. AI learns from your commits to upgrade your agents.md.",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769957202407,
    "commit": "https://github.com/clawdbot/skills/commit/41002ad5caa4095133e7c72a30d6c8845fb1efcd"
  },
  "history": []
}
```

### config.example.yaml

```yaml
# god-mode configuration
# Copy to ~/.config/god-mode/config.yaml

# Projects to track
# Format: provider:owner/repo or provider:org/project/repo
projects:
  # GitHub projects
  - id: github:octocat/Hello-World
    name: Hello World          # Optional display name
    priority: high             # high, medium, low
    tags: [example, demo]
    local: ~/code/hello-world  # Optional local path

  # Azure DevOps (coming soon)
  # - id: azure:myorg/myproject/myrepo
  #   priority: medium

  # GitLab (coming soon)  
  # - id: gitlab:mygroup/myrepo

  # Local-only repo (no remote)
  # - id: local:~/code/experiments
  #   name: Experiments

# Sync settings
sync:
  # How far back to look on first sync
  initialDays: 90
  
  # Cache validity (minutes)
  commitsCacheMinutes: 60
  prsCacheMinutes: 15
  issuesCacheMinutes: 15

# Analysis settings
analysis:
  # Agent file patterns to search for (in order)
  agentFiles:
    - agents.md
    - AGENTS.md
    - CLAUDE.md
    - .github/copilot-instructions.md
    - .cursor/rules
    - .cursorrules
    - CODEX.md
    - GEMINI.md

  # Days of commit history for agent analysis
  analysisWindowDays: 90

# Output preferences  
output:
  # Use terminal colors
  colors: true
  
  # Default detail level: compact, normal, verbose
  defaultDetail: normal
  
  # Show timestamps in local timezone
  localTime: true
```

### scripts/commands/agents.sh

```shell
#!/usr/bin/env bash
# god agents - Analyze and improve agent instructions
# Usage: god agents analyze <project>

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LIB_DIR="$SCRIPT_DIR/../lib"
PROMPTS_DIR="$SCRIPT_DIR/../../prompts"

# Source libraries
source "$LIB_DIR/output.sh"
source "$LIB_DIR/config.sh"
source "$LIB_DIR/db.sh"
source "$LIB_DIR/analysis/patterns.sh"
source "$LIB_DIR/analysis/agents.sh"

# Show help
show_help() {
    cat << 'EOF'
Usage: god agents <command> [project]

Analyze and improve AI agent instructions.

Commands:
  analyze <project>   Analyze agents.md against commit patterns
  show <project>      Show current agent file content
  generate <project>  Generate agents.md for a new project (coming soon)

Options:
  --force             Force re-analysis (ignore cache)
  --json              Output as JSON
  -h, --help          Show this help

Examples:
  god agents analyze myproject    # Analyze and suggest improvements
  god agents show myproject       # View current agent file
EOF
}

# Analyze agent file against commit patterns
analyze_project() {
    local project_filter="$1"
    local force="${2:-false}"
    local json_output="${3:-false}"

    # Find project
    local project=$(config_get_project "$project_filter")
    if [[ -z "$project" || "$project" == "null" ]]; then
        error "Project not found: $project_filter"
        exit 1
    fi

    local project_id=$(echo "$project" | jq -r '.id')
    local project_name=$(echo "$project" | jq -r '.name // .id')
    local repo=$(config_parse_repo "$project_id")

    if [[ "$json_output" != "true" ]]; then
        header "Analyzing $project_name"
    fi

    # Get agent file content
    if [[ "$json_output" != "true" ]]; then
        echo -n "Finding agent file... "
    fi

    local agent_data=$(get_agent_content "$project_id")
    if [[ "$agent_data" == "null" ]]; then
        if [[ "$json_output" == "true" ]]; then
            jq -n '{error: "No agent file found", suggestions: ["Create an agents.md file in your repository"]}'
        else
            warn "No agent file found"
            echo ""
            info "Create one of these files in your repo:"
            echo "  - agents.md"
            echo "  - CLAUDE.md"
            echo "  - .github/copilot-instructions.md"
        fi
        return 1
    fi

    local agent_path=$(echo "$agent_data" | jq -r '.path')
    local agent_content=$(echo "$agent_data" | jq -r '.content')
    local agent_source=$(echo "$agent_data" | jq -r '.source')

    if [[ "$json_output" != "true" ]]; then
        success "Found $agent_path ($agent_source)"
    fi

    # Check cache
    local content_hash=$(hash_agent_content "$agent_content")
    if [[ "$force" != "true" ]]; then
        local cached=$(db_get_cached_analysis "$project_id" "agent_gaps" "$content_hash")
        if [[ -n "$cached" ]]; then
            if [[ "$json_output" == "true" ]]; then
                echo "$cached"
            else
                info "Using cached analysis (agent file unchanged)"
                echo ""
                display_analysis "$cached"
            fi
            return 0
        fi
    fi

    # Build commit pattern summary
    if [[ "$json_output" != "true" ]]; then
        echo -n "Analyzing commit patterns... "
    fi

    local analysis_days=$(config_get "analysis.analysisWindowDays" "90")
    local patterns=$(build_pattern_summary "$project_id" "$analysis_days")
    local commit_count=$(echo "$patterns" | jq '.commit_types.total')

    if [[ "$commit_count" -eq 0 ]]; then
        if [[ "$json_output" == "true" ]]; then
            jq -n '{error: "No commits found", suggestions: ["Run god sync first to fetch commit history"]}'
        else
            warn "No commits in database"
            info "Run 'god sync $project_filter' first to fetch commit history"
        fi
        return 1
    fi

    if [[ "$json_output" != "true" ]]; then
        success "$commit_count commits analyzed"
    fi

    # Build prompt for LLM
    local prompt_template
    prompt_template=$(cat "$PROMPTS_DIR/agent-analysis.md")

    # Fill in template variables
    local commit_types_formatted=$(echo "$patterns" | jq -r '
        .commit_types |
        "- Features (feat): \(.feat)\n- Bug fixes (fix): \(.fix)\n- Tests: \(.test)\n- Docs: \(.docs)\n- Refactoring: \(.refactor)\n- Chores: \(.chore)\n- Other: \(.other)"
    ')

    local churn_info=$(echo "$patterns" | jq -r '
        .churn |
        "Churn commits: \(.count) (\(.percentage)% of total)"
    ')

    local topics_formatted=$(echo "$patterns" | jq -r '
        .top_topics | map("- \(.topic): \(.count) mentions") | join("\n")
    ')

    # Get sample commit messages
    local commit_samples=$(db_query "SELECT message FROM commits
                                     WHERE project_id = '$project_id'
                                     ORDER BY timestamp DESC
                                     LIMIT 10" | jq -r '.[].message | split("\n")[0]' | head -10)

    # Build the complete prompt
    local prompt="$prompt_template"
    prompt="${prompt//\{\{ project_name \}\}/$project_name}"
    prompt="${prompt//\{\{ repository \}\}/$repo}"
    prompt="${prompt//\{\{ days \}\}/$analysis_days}"
    prompt="${prompt//\{\{ commit_count \}\}/$commit_count}"
    prompt="${prompt//\{\{ agent_content \}\}/$agent_content}"
    prompt="${prompt//\{\{ commit_types \}\}/$commit_types_formatted}"
    prompt="${prompt//\{\{ file_patterns \}\}/$topics_formatted}"
    prompt="${prompt//\{\{ revert_count \}\}/$(echo "$patterns" | jq '.churn.count')}"
    prompt="${prompt//\{\{ typo_fix_count \}\}/$(echo "$patterns" | jq '.churn.count')}"
    prompt="${prompt//\{\{ repeated_patterns \}\}/See topics above}"
    prompt="${prompt//\{\{ commit_samples \}\}/$commit_samples}"

    # Output the prompt for the LLM (OpenClaw will handle the actual LLM call)
    if [[ "$json_output" != "true" ]]; then
        echo ""
        divider
        echo ""
        echo "## Analysis Request"
        echo ""
        echo "The following prompt should be sent to an LLM for analysis."
        echo "In OpenClaw, this will be handled automatically."
        echo ""
        divider
    fi

    # For now, output the prompt so OpenClaw/user can process it
    # In a full integration, this would call the LLM directly
    echo ""
    echo "$prompt"

    # Store agent snapshot
    store_agent_snapshot "$project_id" "$agent_path" "$agent_content"
}

# Show agent file content
show_agent() {
    local project_filter="$1"
    local json_output="${2:-false}"

    local project=$(config_get_project "$project_filter")
    if [[ -z "$project" || "$project" == "null" ]]; then
        error "Project not found: $project_filter"
        exit 1
    fi

    local project_id=$(echo "$project" | jq -r '.id')
    local project_name=$(echo "$project" | jq -r '.name // .id')

    local agent_data=$(get_agent_content "$project_id")
    if [[ "$agent_data" == "null" ]]; then
        if [[ "$json_output" == "true" ]]; then
            jq -n '{error: "No agent file found"}'
        else
            error "No agent file found for $project_name"
        fi
        return 1
    fi

    if [[ "$json_output" == "true" ]]; then
        echo "$agent_data"
    else
        local agent_path=$(echo "$agent_data" | jq -r '.path')
        local agent_content=$(echo "$agent_data" | jq -r '.content')
        local agent_source=$(echo "$agent_data" | jq -r '.source')

        header "$project_name - $agent_path"
        echo -e "${DIM}Source: $agent_source${RESET}"
        echo ""
        divider
        echo ""
        echo "$agent_content"
    fi
}

# Display analysis results (from cache or LLM response)
display_analysis() {
    local analysis="$1"

    # Check if it's valid JSON
    if ! echo "$analysis" | jq . &>/dev/null; then
        echo "$analysis"
        return
    fi

    # Display gaps
    local gaps=$(echo "$analysis" | jq '.gaps // []')
    local gap_count=$(echo "$gaps" | jq 'length')

    if [[ "$gap_count" -gt 0 ]]; then
        echo ""
        echo -e "${YELLOW}${BOLD}⚠️ GAPS FOUND${RESET}"
        echo ""
        echo "$gaps" | jq -r '.[] | "  \(.area) (\(.impact) impact)\n    \(.observation)\n    → \(.suggestion)\n"'
    fi

    # Display strengths
    local strengths=$(echo "$analysis" | jq '.strengths // []')
    local strength_count=$(echo "$strengths" | jq 'length')

    if [[ "$strength_count" -gt 0 ]]; then
        echo ""
        echo -e "${GREEN}${BOLD}✅ WORKING WELL${RESET}"
        echo ""
        echo "$strengths" | jq -r '.[] | "  \(.area)\n    \(.observation)\n"'
    fi

    # Display recommendations
    local recs=$(echo "$analysis" | jq '.recommendations // []')
    local rec_count=$(echo "$recs" | jq 'length')

    if [[ "$rec_count" -gt 0 ]]; then
        echo ""
        echo -e "${CYAN}${BOLD}📝 SUGGESTED ADDITIONS${RESET}"
        echo ""
        echo "$recs" | jq -r 'sort_by(.priority) | .[] | "\(.section)\n\(.content)\n"'
    fi

    # Summary
    local summary=$(echo "$analysis" | jq -r '.summary // ""')
    if [[ -n "$summary" ]]; then
        echo ""
        divider
        echo ""
        echo "$summary"
    fi
}

# Main
FORCE=false
JSON_OUTPUT=false

# Process flags
args=()
for arg in "$@"; do
    case "$arg" in
        --force) FORCE=true ;;
        --json) JSON_OUTPUT=true ;;
        *) args+=("$arg") ;;
    esac
done
set -- "${args[@]+"${args[@]}"}"

case "${1:-}" in
    -h|--help|help)
        show_help
        ;;
    analyze)
        shift
        if [[ $# -lt 1 ]]; then
            error "Missing project name"
            echo "Usage: god agents analyze <project>"
            exit 1
        fi
        db_init
        analyze_project "$1" "$FORCE" "$JSON_OUTPUT"
        ;;
    show)
        shift
        if [[ $# -lt 1 ]]; then
            error "Missing project name"
            echo "Usage: god agents show <project>"
            exit 1
        fi
        show_agent "$1" "$JSON_OUTPUT"
        ;;
    generate)
        warn "Generate feature coming soon!"
        info "For now, create an agents.md manually and use 'god agents analyze' to improve it."
        ;;
    "")
        show_help
        ;;
    *)
        # Assume it's a project name for analyze
        db_init
        analyze_project "$1" "$FORCE" "$JSON_OUTPUT"
        ;;
esac
```

### scripts/commands/projects.sh

```shell
#!/usr/bin/env bash
# god projects - List and manage configured projects
# Usage: god projects [add|remove] [args]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LIB_DIR="$SCRIPT_DIR/../lib"

# Source libraries
source "$LIB_DIR/output.sh"
source "$LIB_DIR/config.sh"
source "$LIB_DIR/db.sh"

# Show help
show_help() {
    cat << 'EOF'
Usage: god projects [command] [args]

List and manage configured projects.

Commands:
  (none)          List all configured projects
  add <uri>       Add a project to configuration
  remove <name>   Remove a project from configuration

Arguments:
  uri             Project URI: github:user/repo, azure:org/project/repo, etc.
  name            Project name or ID to remove

Options:
  --json          Output as JSON
  -h, --help      Show this help

Examples:
  god projects                          # List all projects
  god projects add github:user/repo     # Add a GitHub repo
  god projects add github:user/repo --name "My Project"
  god projects remove myproject         # Remove by name
EOF
}

# List all projects
list_projects() {
    local json_output="$1"

    local projects=$(config_get_projects)
    local count=$(echo "$projects" | jq 'length')

    if [[ "$json_output" == true ]]; then
        echo "$projects" | jq .
        return
    fi

    if [[ "$count" -eq 0 ]]; then
        warn "No projects configured."
        echo ""
        info "Add a project with:"
        echo "  god projects add github:user/repo"
        return
    fi

    header "Configured Projects"

    echo "$projects" | jq -c '.[]' | while read -r project; do
        local id=$(echo "$project" | jq -r '.id')
        local name=$(echo "$project" | jq -r '.name // ""')
        local priority=$(echo "$project" | jq -r '.priority // "medium"')
        local tags=$(echo "$project" | jq -r '.tags // [] | join(", ")')
        local local_path=$(echo "$project" | jq -r '.local // ""')

        # Display name or ID
        local display_name="${name:-$id}"

        # Priority indicator
        local priority_badge=""
        case "$priority" in
            high) priority_badge="${RED}●${RESET} " ;;
            low)  priority_badge="${DIM}○${RESET} " ;;
        esac

        echo -e "${priority_badge}${BOLD}${display_name}${RESET}"
        echo -e "  ${DIM}ID:${RESET} $id"
        [[ -n "$tags" ]] && echo -e "  ${DIM}Tags:${RESET} $tags"
        [[ -n "$local_path" ]] && echo -e "  ${DIM}Local:${RESET} $local_path"
        echo ""
    done

    echo -e "${DIM}$count project(s) configured${RESET}"
}

# Add a project
add_project() {
    local uri="$1"
    local name=""
    local priority="medium"
    shift

    # Parse additional options
    while [[ $# -gt 0 ]]; do
        case "$1" in
            --name)
                name="$2"
                shift 2
                ;;
            --priority)
                priority="$2"
                shift 2
                ;;
            *)
                error "Unknown option: $1"
                return 1
                ;;
        esac
    done

    # Validate URI format
    if [[ ! "$uri" =~ ^(github|azure|gitlab|local): ]]; then
        error "Invalid project URI format"
        echo ""
        info "Expected format: provider:path"
        echo "  github:user/repo"
        echo "  azure:org/project/repo"
        echo "  gitlab:group/repo"
        echo "  local:~/code/myproject"
        return 1
    fi

    local provider=$(config_parse_provider "$uri")

    # Check provider support
    case "$provider" in
        github)
            # Validate GitHub repo exists
            local repo=$(config_parse_repo "$uri")
            if command -v gh &>/dev/null; then
                echo -n "Checking repository... "
                if gh repo view "$repo" &>/dev/null; then
                    success "Found"
                else
                    error "Repository not found or not accessible: $repo"
                    return 1
                fi
            fi
            ;;
        azure|gitlab)
            warn "Provider '$provider' support coming soon. Adding anyway."
            ;;
        local)
            local path=$(config_parse_repo "$uri")
            path="${path/#\~/$HOME}"
            if [[ ! -d "$path" ]]; then
                error "Local path does not exist: $path"
                return 1
            fi
            ;;
    esac

    # Add to config
    config_add_project "$uri" "$name" "$priority"

    # Also add to database
    db_init
    db_upsert_project "$uri" "$provider" "${name:-$uri}" "$priority" "[]" ""

    echo ""
    info "Run 'god sync' to fetch data for this project"
}

# Remove a project
remove_project() {
    local search="$1"

    # Find the project first
    local project=$(config_get_project "$search")
    if [[ -z "$project" || "$project" == "null" ]]; then
        error "Project not found: $search"
        return 1
    fi

    local id=$(echo "$project" | jq -r '.id')
    local name=$(echo "$project" | jq -r '.name // .id')

    # Confirm removal
    echo -e "Remove ${BOLD}${name}${RESET} ($id)?"
    echo -n "Type 'yes' to confirm: "
    read -r confirm

    if [[ "$confirm" != "yes" ]]; then
        echo "Cancelled."
        return 0
    fi

    # Remove from config
    config_remove_project "$id"

    # Optionally remove from database
    echo -n "Also remove cached data? [y/N] "
    read -r remove_data

    if [[ "$remove_data" =~ ^[Yy] ]]; then
        db_init
        db_exec "DELETE FROM commits WHERE project_id = '$id';"
        db_exec "DELETE FROM pull_requests WHERE project_id = '$id';"
        db_exec "DELETE FROM issues WHERE project_id = '$id';"
        db_exec "DELETE FROM sync_state WHERE project_id = '$id';"
        db_exec "DELETE FROM analyses WHERE project_id = '$id';"
        db_exec "DELETE FROM projects WHERE id = '$id';"
        success "Removed project and cached data"
    else
        success "Removed project (cached data retained)"
    fi
}

# Main
JSON_OUTPUT=false

# Handle --json flag anywhere in args
for arg in "$@"; do
    [[ "$arg" == "--json" ]] && JSON_OUTPUT=true
done

# Remove --json from args for processing
args=()
for arg in "$@"; do
    [[ "$arg" != "--json" ]] && args+=("$arg")
done
set -- "${args[@]+"${args[@]}"}"

case "${1:-}" in
    -h|--help|help)
        show_help
        ;;
    add)
        shift
        if [[ $# -lt 1 ]]; then
            error "Missing project URI"
            echo "Usage: god projects add <uri>"
            exit 1
        fi
        add_project "$@"
        ;;
    remove|rm)
        shift
        if [[ $# -lt 1 ]]; then
            error "Missing project name"
            echo "Usage: god projects remove <name>"
            exit 1
        fi
        remove_project "$1"
        ;;
    "")
        list_projects "$JSON_OUTPUT"
        ;;
    *)
        error "Unknown command: $1"
        echo "Run 'god projects --help' for usage."
        exit 1
        ;;
esac
```

### scripts/commands/status.sh

```shell
#!/usr/bin/env bash
# god status - Show overview of all projects
# Usage: god status [project]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LIB_DIR="$SCRIPT_DIR/../lib"

# Source libraries
source "$LIB_DIR/output.sh"
source "$LIB_DIR/config.sh"
source "$LIB_DIR/db.sh"

# Parse arguments
PROJECT_FILTER=""
JSON_OUTPUT=false

while [[ $# -gt 0 ]]; do
    case "$1" in
        --json)
            JSON_OUTPUT=true
            shift
            ;;
        -h|--help)
            cat << 'EOF'
Usage: god status [project] [options]

Show overview of all projects or details for one.

Arguments:
  project         Optional: show details for this project only

Options:
  --json          Output as JSON
  -h, --help      Show this help

Examples:
  god status                  # Overview of all projects
  god status myproject        # Details for one project
  god status --json           # JSON output for scripting
EOF
            exit 0
            ;;
        -*)
            error "Unknown option: $1"
            exit 1
            ;;
        *)
            PROJECT_FILTER="$1"
            shift
            ;;
    esac
done

# Initialize database (creates if not exists)
db_init

# Get projects
if [[ -n "$PROJECT_FILTER" ]]; then
    # Single project detail view
    PROJECT=$(config_get_project "$PROJECT_FILTER")
    if [[ -z "$PROJECT" || "$PROJECT" == "null" ]]; then
        error "Project not found: $PROJECT_FILTER"
        exit 1
    fi
    show_project_detail "$PROJECT"
else
    # Multi-project overview
    show_overview
fi

# Show detailed view for a single project
show_project_detail() {
    local project="$1"
    local project_id=$(echo "$project" | jq -r '.id')
    local project_name=$(echo "$project" | jq -r '.name // .id')
    local priority=$(echo "$project" | jq -r '.priority // "medium"')

    if [[ "$JSON_OUTPUT" == true ]]; then
        # Build JSON response
        local commits=$(db_get_commits "$project_id" 30)
        local stats=$(db_get_commit_stats "$project_id" 7)
        local prs=$(db_get_open_prs "$project_id")
        local issues=$(db_get_open_issues "$project_id")

        jq -n \
            --arg id "$project_id" \
            --arg name "$project_name" \
            --arg priority "$priority" \
            --argjson commits "$commits" \
            --argjson stats "$stats" \
            --argjson prs "$prs" \
            --argjson issues "$issues" \
            '{
                id: $id,
                name: $name,
                priority: $priority,
                stats: $stats[0],
                open_prs: $prs,
                open_issues: $issues,
                recent_commits: ($commits | .[0:10])
            }'
        return
    fi

    header "$project_name"

    # Priority badge
    case "$priority" in
        high) echo -e "  ${RED}● HIGH PRIORITY${RESET}" ;;
        low)  echo -e "  ${DIM}○ low priority${RESET}" ;;
    esac
    echo ""

    # Stats
    local stats=$(db_get_commit_stats "$project_id" 7)
    local commit_count=$(echo "$stats" | jq -r '.[0].commit_count // 0')
    local author_count=$(echo "$stats" | jq -r '.[0].author_count // 0')
    local last_commit=$(echo "$stats" | jq -r '.[0].last_commit // 0')

    echo -e "${BOLD}This Week${RESET}"
    echo -e "  Commits: ${GREEN}$commit_count${RESET}"
    echo -e "  Authors: $author_count"
    if [[ "$last_commit" != "0" && "$last_commit" != "null" ]]; then
        echo -e "  Last activity: $(relative_time "$last_commit")"
    else
        echo -e "  Last activity: ${DIM}No data${RESET}"
    fi
    echo ""

    # Open PRs
    local prs=$(db_get_open_prs "$project_id")
    local pr_count=$(echo "$prs" | jq 'length')

    echo -e "${BOLD}Open Pull Requests${RESET} ($pr_count)"
    if [[ "$pr_count" -gt 0 ]]; then
        echo "$prs" | jq -r '.[] | "  #\(.number) \(.title) (\(.author))"' | head -5
        [[ "$pr_count" -gt 5 ]] && echo -e "  ${DIM}... and $((pr_count - 5)) more${RESET}"
    else
        echo -e "  ${DIM}None${RESET}"
    fi
    echo ""

    # Open issues
    local issues=$(db_get_open_issues "$project_id")
    local issue_count=$(echo "$issues" | jq 'length')

    echo -e "${BOLD}Open Issues${RESET} ($issue_count)"
    if [[ "$issue_count" -gt 0 ]]; then
        echo "$issues" | jq -r '.[] | "  #\(.number) \(.title)"' | head -5
        [[ "$issue_count" -gt 5 ]] && echo -e "  ${DIM}... and $((issue_count - 5)) more${RESET}"
    else
        echo -e "  ${DIM}None${RESET}"
    fi
    echo ""

    # Recent commits
    local commits=$(db_get_commits "$project_id" 7)
    local recent_count=$(echo "$commits" | jq 'length')

    echo -e "${BOLD}Recent Commits${RESET}"
    if [[ "$recent_count" -gt 0 ]]; then
        echo "$commits" | jq -r '.[0:5] | .[] | "  \(.sha[0:7]) \(.message | split("\n")[0] | .[0:50])"'
    else
        echo -e "  ${DIM}None in last 7 days${RESET}"
    fi
}

# Show overview of all projects
show_overview() {
    local projects=$(config_get_projects)
    local project_count=$(echo "$projects" | jq 'length')

    if [[ "$project_count" -eq 0 ]]; then
        if [[ "$JSON_OUTPUT" == true ]]; then
            echo '{"projects": [], "summary": {"total": 0}}'
            return
        fi
        warn "No projects configured."
        info "Add a project with: god projects add github:user/repo"
        return
    fi

    if [[ "$JSON_OUTPUT" == true ]]; then
        # Build JSON response
        local result="[]"
        while read -r project; do
            local project_id=$(echo "$project" | jq -r '.id')
            local project_name=$(echo "$project" | jq -r '.name // .id')
            local priority=$(echo "$project" | jq -r '.priority // "medium"')

            local stats=$(db_get_commit_stats "$project_id" 7)
            local prs=$(db_get_open_prs "$project_id")
            local issues=$(db_get_open_issues "$project_id")

            local pr_count=$(echo "$prs" | jq 'length')
            local issue_count=$(echo "$issues" | jq 'length')
            local commit_count=$(echo "$stats" | jq -r '.[0].commit_count // 0')
            local last_commit=$(echo "$stats" | jq -r '.[0].last_commit // 0')

            result=$(echo "$result" | jq --arg id "$project_id" \
                --arg name "$project_name" \
                --arg priority "$priority" \
                --argjson commits "$commit_count" \
                --argjson prs "$pr_count" \
                --argjson issues "$issue_count" \
                --argjson last "$last_commit" \
                '. += [{
                    id: $id,
                    name: $name,
                    priority: $priority,
                    commits_this_week: $commits,
                    open_prs: $prs,
                    open_issues: $issues,
                    last_commit: $last
                }]')
        done < <(echo "$projects" | jq -c '.[]')

        # Calculate summary
        local total_commits=$(echo "$result" | jq '[.[].commits_this_week] | add // 0')
        local total_prs=$(echo "$result" | jq '[.[].open_prs] | add // 0')

        jq -n --argjson projects "$result" \
            --argjson total_commits "$total_commits" \
            --argjson total_prs "$total_prs" \
            '{
                projects: $projects,
                summary: {
                    total_projects: ($projects | length),
                    total_commits_this_week: $total_commits,
                    total_open_prs: $total_prs
                }
            }'
        return
    fi

    header "god-mode"

    local total_commits=0
    local total_prs=0
    local stale_count=0
    local now=$(date +%s)
    local stale_threshold=$((5 * 86400))  # 5 days

    while read -r project; do
        local project_id=$(echo "$project" | jq -r '.id')
        local project_name=$(echo "$project" | jq -r '.name // .id')
        local priority=$(echo "$project" | jq -r '.priority // "medium"')

        # Get stats from database
        local stats=$(db_get_commit_stats "$project_id" 7)
        local commit_count=$(echo "$stats" | jq -r '.[0].commit_count // 0')
        local last_commit=$(echo "$stats" | jq -r '.[0].last_commit // 0')

        local prs=$(db_get_open_prs "$project_id")
        local pr_count=$(echo "$prs" | jq 'length')

        local issues=$(db_get_open_issues "$project_id")
        local issue_count=$(echo "$issues" | jq 'length')

        # Check if stale
        local is_stale=false
        local warning=""
        if [[ "$last_commit" != "0" && "$last_commit" != "null" ]]; then
            local age=$((now - last_commit))
            if [[ $age -gt $stale_threshold ]]; then
                is_stale=true
                warning="stale"
                ((stale_count++)) || true
            fi
        fi

        # Display project
        local name_display="$project_name"
        [[ "$priority" == "high" ]] && name_display="${RED}●${RESET} $name_display"
        [[ "$is_stale" == true ]] && name_display="$name_display ${YELLOW}⚠️${RESET}"

        echo -e "${BOLD}${name_display}${RESET}"

        # Last activity
        if [[ "$last_commit" != "0" && "$last_commit" != "null" ]]; then
            local last_msg=$(db_query "SELECT message FROM commits WHERE project_id='$project_id' ORDER BY timestamp DESC LIMIT 1" | jq -r '.[0].message // ""' | head -1 | cut -c1-40)
            echo -e "  Last: $(relative_time "$last_commit") • ${DIM}${last_msg}${RESET}"
        else
            echo -e "  Last: ${DIM}No activity synced${RESET}"
        fi

        # PR and issue counts
        local pr_display="$pr_count open"
        local issue_display="$issue_count"
        echo -e "  PRs: ${pr_display} • Issues: ${issue_display}"
        echo ""

        total_commits=$((total_commits + commit_count))
        total_prs=$((total_prs + pr_count))
    done < <(echo "$projects" | jq -c '.[]')

    # Summary
    divider
    echo -e "This week: ${GREEN}$total_commits commits${RESET} • $total_prs open PRs"
    [[ $stale_count -gt 0 ]] && warn "$stale_count project(s) with no recent activity"
}

# Run the appropriate view
if [[ -n "$PROJECT_FILTER" ]]; then
    PROJECT=$(config_get_project "$PROJECT_FILTER")
    if [[ -z "$PROJECT" || "$PROJECT" == "null" ]]; then
        error "Project not found: $PROJECT_FILTER"
        exit 1
    fi
    show_project_detail "$PROJECT"
else
    show_overview
fi
```

### scripts/commands/sync.sh

```shell
#!/usr/bin/env bash
# god sync - Fetch/update data from repositories
# Usage: god sync [project] [--force]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LIB_DIR="$SCRIPT_DIR/../lib"

# Source libraries
source "$LIB_DIR/output.sh"
source "$LIB_DIR/config.sh"
source "$LIB_DIR/db.sh"
source "$LIB_DIR/providers/github.sh"

# Parse arguments
PROJECT_FILTER=""
FORCE=false

while [[ $# -gt 0 ]]; do
    case "$1" in
        --force|-f)
            FORCE=true
            shift
            ;;
        -h|--help)
            cat << 'EOF'
Usage: god sync [project] [options]

Fetch and update data from configured repositories.

Arguments:
  project         Optional: sync only this project (by name or ID)

Options:
  -f, --force     Force full refresh (ignore cache)
  -h, --help      Show this help

Examples:
  god sync                    # Sync all projects
  god sync myproject          # Sync one project
  god sync --force            # Full refresh, all projects
EOF
            exit 0
            ;;
        -*)
            error "Unknown option: $1"
            exit 1
            ;;
        *)
            PROJECT_FILTER="$1"
            shift
            ;;
    esac
done

# Initialize database
db_init

# Get sync settings
SYNC_CONFIG=$(config_get_sync)
INITIAL_DAYS=$(echo "$SYNC_CONFIG" | jq -r '.initialDays // 90')
COMMITS_CACHE_MIN=$(echo "$SYNC_CONFIG" | jq -r '.commitsCacheMinutes // 60')
PRS_CACHE_MIN=$(echo "$SYNC_CONFIG" | jq -r '.prsCacheMinutes // 15')

# Get projects to sync
if [[ -n "$PROJECT_FILTER" ]]; then
    PROJECT=$(config_get_project "$PROJECT_FILTER")
    if [[ -z "$PROJECT" || "$PROJECT" == "null" ]]; then
        error "Project not found: $PROJECT_FILTER"
        exit 1
    fi
    PROJECTS="[$PROJECT]"
else
    PROJECTS=$(config_get_projects)
fi

PROJECT_COUNT=$(echo "$PROJECTS" | jq 'length')

if [[ "$PROJECT_COUNT" -eq 0 ]]; then
    warn "No projects configured."
    info "Add a project with: god projects add github:user/repo"
    exit 0
fi

header "Syncing Projects"

SYNCED=0
COMMITS_TOTAL=0
PRS_TOTAL=0
ISSUES_TOTAL=0
ERRORS=0

# Sync each project
echo "$PROJECTS" | jq -c '.[]' | while read -r project; do
    PROJECT_ID=$(echo "$project" | jq -r '.id')
    PROJECT_NAME=$(echo "$project" | jq -r '.name // .id')
    PROVIDER=$(config_parse_provider "$PROJECT_ID")
    REPO=$(config_parse_repo "$PROJECT_ID")

    echo -e "${BOLD}${PROJECT_NAME}${RESET}"

    # Check provider support
    if [[ "$PROVIDER" != "github" ]]; then
        warn "  Provider '$PROVIDER' not yet supported, skipping"
        continue
    fi

    # Check GitHub auth
    AUTH=$(github_check_auth)
    if [[ $(echo "$AUTH" | jq -r '.authenticated') != "true" ]]; then
        error "  Not authenticated to GitHub. Run: gh auth login"
        ((ERRORS++)) || true
        continue
    fi

    # Calculate since date
    SYNC_STATE=$(db_get_sync_state "$PROJECT_ID")
    LAST_COMMITS_SYNC=$(echo "$SYNC_STATE" | jq -r '.commits_synced_at // 0')
    NOW=$(date +%s)

    if [[ "$FORCE" == true ]] || [[ "$LAST_COMMITS_SYNC" == "0" ]] || [[ "$LAST_COMMITS_SYNC" == "null" ]]; then
        # Initial or forced sync - go back N days
        SINCE_DATE=$(date -u -d "@$((NOW - INITIAL_DAYS * 86400))" +%Y-%m-%dT%H:%M:%SZ 2>/dev/null || \
                     date -u -r $((NOW - INITIAL_DAYS * 86400)) +%Y-%m-%dT%H:%M:%SZ 2>/dev/null || \
                     echo "")
        echo -e "  ${DIM}Full sync (${INITIAL_DAYS} days)${RESET}"
    else
        # Incremental sync - check cache validity
        CACHE_AGE_MIN=$(( (NOW - LAST_COMMITS_SYNC) / 60 ))
        if [[ "$CACHE_AGE_MIN" -lt "$COMMITS_CACHE_MIN" ]]; then
            echo -e "  ${DIM}Cache valid (${CACHE_AGE_MIN}m old), skipping${RESET}"
            echo ""
            continue
        fi
        SINCE_DATE=$(date -u -d "@$LAST_COMMITS_SYNC" +%Y-%m-%dT%H:%M:%SZ 2>/dev/null || \
                     date -u -r "$LAST_COMMITS_SYNC" +%Y-%m-%dT%H:%M:%SZ 2>/dev/null || \
                     echo "")
        echo -e "  ${DIM}Incremental since $(relative_time "$LAST_COMMITS_SYNC")${RESET}"
    fi

    # Ensure project is in database
    PRIORITY=$(echo "$project" | jq -r '.priority // "medium"')
    TAGS=$(echo "$project" | jq -c '.tags // []')
    LOCAL_PATH=$(echo "$project" | jq -r '.local // ""')
    db_upsert_project "$PROJECT_ID" "$PROVIDER" "$PROJECT_NAME" "$PRIORITY" "$TAGS" "$LOCAL_PATH"

    # Fetch commits
    echo -n "  Fetching commits... "
    COMMITS=$(github_fetch_commits "$REPO" "$SINCE_DATE" 2>/dev/null || echo "[]")
    COMMIT_COUNT=$(echo "$COMMITS" | jq 'length')
    echo -e "${GREEN}${COMMIT_COUNT}${RESET}"

    if [[ "$COMMIT_COUNT" -gt 0 ]]; then
        echo "$COMMITS" | db_upsert_commits "$PROJECT_ID"
        COMMITS_TOTAL=$((COMMITS_TOTAL + COMMIT_COUNT))
    fi

    # Fetch PRs
    echo -n "  Fetching PRs... "
    PRS=$(github_fetch_prs "$REPO" "all" 2>/dev/null || echo "[]")
    PR_COUNT=$(echo "$PRS" | jq 'length')
    OPEN_PRS=$(echo "$PRS" | jq '[.[] | select(.state == "OPEN")] | length')
    echo -e "${GREEN}${PR_COUNT}${RESET} (${OPEN_PRS} open)"

    # Store PRs
    echo "$PRS" | jq -c '.[]' | while read -r pr; do
        PR_NUM=$(echo "$pr" | jq -r '.number')
        PR_TITLE=$(echo "$pr" | jq -r '.title' | sed "s/'/''/g")
        PR_STATE=$(echo "$pr" | jq -r '.state' | tr '[:upper:]' '[:lower:]')
        PR_AUTHOR=$(echo "$pr" | jq -r '.author // "unknown"')
        PR_CREATED=$(echo "$pr" | jq -r '.created_at')
        PR_UPDATED=$(echo "$pr" | jq -r '.updated_at')
        PR_LABELS=$(echo "$pr" | jq -c '.labels // []')

        db_exec "INSERT OR REPLACE INTO pull_requests
                 (id, project_id, number, title, state, author, created_at, updated_at, labels)
                 VALUES ('${PROJECT_ID}:pr:${PR_NUM}', '$PROJECT_ID', $PR_NUM, '$PR_TITLE',
                         '$PR_STATE', '$PR_AUTHOR', '$PR_CREATED', '$PR_UPDATED', '$PR_LABELS');"
    done
    PRS_TOTAL=$((PRS_TOTAL + PR_COUNT))

    # Fetch issues
    echo -n "  Fetching issues... "
    ISSUES=$(github_fetch_issues "$REPO" "all" 2>/dev/null || echo "[]")
    ISSUE_COUNT=$(echo "$ISSUES" | jq 'length')
    OPEN_ISSUES=$(echo "$ISSUES" | jq '[.[] | select(.state == "OPEN" or .state == "open")] | length')
    echo -e "${GREEN}${ISSUE_COUNT}${RESET} (${OPEN_ISSUES} open)"

    # Store issues
    echo "$ISSUES" | jq -c '.[]' | while read -r issue; do
        ISSUE_NUM=$(echo "$issue" | jq -r '.number')
        ISSUE_TITLE=$(echo "$issue" | jq -r '.title' | sed "s/'/''/g")
        ISSUE_STATE=$(echo "$issue" | jq -r '.state' | tr '[:upper:]' '[:lower:]')
        ISSUE_AUTHOR=$(echo "$issue" | jq -r '.author // "unknown"')
        ISSUE_ASSIGNEE=$(echo "$issue" | jq -r '.assignee // ""')
        ISSUE_CREATED=$(echo "$issue" | jq -r '.created_at')
        ISSUE_UPDATED=$(echo "$issue" | jq -r '.updated_at')
        ISSUE_LABELS=$(echo "$issue" | jq -c '.labels // []')

        db_exec "INSERT OR REPLACE INTO issues
                 (id, project_id, number, title, state, author, assignee, created_at, updated_at, labels)
                 VALUES ('${PROJECT_ID}:issue:${ISSUE_NUM}', '$PROJECT_ID', $ISSUE_NUM, '$ISSUE_TITLE',
                         '$ISSUE_STATE', '$ISSUE_AUTHOR', '$ISSUE_ASSIGNEE', '$ISSUE_CREATED', '$ISSUE_UPDATED', '$ISSUE_LABELS');"
    done
    ISSUES_TOTAL=$((ISSUES_TOTAL + ISSUE_COUNT))

    # Update sync state
    db_set_sync_state "$PROJECT_ID" "commits_synced_at" "$NOW"
    db_set_sync_state "$PROJECT_ID" "prs_synced_at" "$NOW"
    db_set_sync_state "$PROJECT_ID" "issues_synced_at" "$NOW"

    ((SYNCED++)) || true
    echo ""
done

# Summary
divider
if [[ "$ERRORS" -gt 0 ]]; then
    warn "Synced with errors"
else
    success "Sync complete"
fi
echo -e "  ${DIM}Projects:${RESET} ${SYNCED}"
echo -e "  ${DIM}Commits:${RESET} ${COMMITS_TOTAL}"
echo -e "  ${DIM}PRs:${RESET} ${PRS_TOTAL}"
echo -e "  ${DIM}Issues:${RESET} ${ISSUES_TOTAL}"
```

### scripts/lib/analysis/agents.sh

```shell
#!/usr/bin/env bash
# Agent file detection and analysis for god-mode
# Finds and reads agent instruction files (agents.md, CLAUDE.md, etc.)

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../config.sh"
source "$SCRIPT_DIR/../db.sh"

# Default agent file patterns (in search order)
DEFAULT_AGENT_FILES=(
    "agents.md"
    "AGENTS.md"
    "CLAUDE.md"
    ".claude/CLAUDE.md"
    ".github/copilot-instructions.md"
    ".cursorrules"
    ".cursor/rules"
    "CODEX.md"
    "GEMINI.md"
    ".windsurfrules"
)

# Find agent file in a local directory
# Usage: find_agent_file "/path/to/repo"
# Returns: path to first matching agent file, or empty
find_agent_file() {
    local repo_path="$1"

    # Expand ~ in path
    repo_path="${repo_path/#\~/$HOME}"

    if [[ ! -d "$repo_path" ]]; then
        return 1
    fi

    # Get configured patterns or use defaults
    local patterns
    if config_exists; then
        mapfile -t patterns < <(config_get_agent_files)
    else
        patterns=("${DEFAULT_AGENT_FILES[@]}")
    fi

    # Search for files in order
    for pattern in "${patterns[@]}"; do
        local file_path="$repo_path/$pattern"
        if [[ -f "$file_path" ]]; then
            echo "$file_path"
            return 0
        fi
    done

    return 1
}

# Find agent file via GitHub API (for repos without local clone)
# Usage: find_agent_file_remote "user/repo"
# Returns: JSON { path: string, content: string } or null
find_agent_file_remote() {
    local repo="$1"

    if ! command -v gh &>/dev/null; then
        echo "null"
        return 1
    fi

    # Get configured patterns or use defaults
    local patterns
    if config_exists; then
        mapfile -t patterns < <(config_get_agent_files)
    else
        patterns=("${DEFAULT_AGENT_FILES[@]}")
    fi

    # Try each pattern
    for pattern in "${patterns[@]}"; do
        local content
        content=$(gh api "repos/$repo/contents/$pattern" --jq '.content' 2>/dev/null)

        if [[ -n "$content" && "$content" != "null" ]]; then
            # Decode base64 content
            local decoded
            decoded=$(echo "$content" | base64 -d 2>/dev/null || echo "")

            if [[ -n "$decoded" ]]; then
                jq -n --arg path "$pattern" --arg content "$decoded" \
                    '{path: $path, content: $content}'
                return 0
            fi
        fi
    done

    echo "null"
    return 1
}

# Get agent file content for a project
# Usage: get_agent_content "github:user/repo"
# Returns: JSON { path: string, content: string, source: "local"|"remote" } or null
get_agent_content() {
    local project_id="$1"

    # Get project config
    local project=$(config_get_project "$project_id")
    if [[ -z "$project" || "$project" == "null" ]]; then
        echo "null"
        return 1
    fi

    local local_path=$(echo "$project" | jq -r '.local // ""')
    local provider=$(config_parse_provider "$project_id")
    local repo=$(config_parse_repo "$project_id")

    # Try local first
    if [[ -n "$local_path" ]]; then
        local_path="${local_path/#\~/$HOME}"
        local agent_file
        agent_file=$(find_agent_file "$local_path")

        if [[ -n "$agent_file" ]]; then
            local content
            content=$(cat "$agent_file")
            local rel_path="${agent_file#$local_path/}"

            jq -n --arg path "$rel_path" --arg content "$content" --arg source "local" \
                '{path: $path, content: $content, source: $source}'
            return 0
        fi
    fi

    # Fall back to remote (GitHub only)
    if [[ "$provider" == "github" ]]; then
        local result
        result=$(find_agent_file_remote "$repo")

        if [[ "$result" != "null" ]]; then
            echo "$result" | jq '. + {source: "remote"}'
            return 0
        fi
    fi

    echo "null"
    return 1
}

# Calculate hash of agent file content (for cache invalidation)
# Usage: hash_agent_content "content string"
hash_agent_content() {
    local content="$1"

    if command -v md5sum &>/dev/null; then
        echo "$content" | md5sum | cut -d' ' -f1
    elif command -v md5 &>/dev/null; then
        echo "$content" | md5
    else
        # Fallback: use content length as rough hash
        echo "len_${#content}"
    fi
}

# Parse sections from agent file
# Usage: parse_agent_sections "content"
# Returns: JSON array of { heading: string, content: string }
parse_agent_sections() {
    local content="$1"

    # Parse markdown headings and their content
    local result="[]"
    local current_heading=""
    local current_content=""

    while IFS= read -r line; do
        if [[ "$line" =~ ^##?[[:space:]](.+)$ ]]; then
            # Save previous section
            if [[ -n "$current_heading" ]]; then
                result=$(echo "$result" | jq --arg h "$current_heading" --arg c "$current_content" \
                    '. += [{heading: $h, content: ($c | gsub("^\\s+|\\s+$"; ""))}]')
            fi
            current_heading="${BASH_REMATCH[1]}"
            current_content=""
        else
            current_content+="$line"$'\n'
        fi
    done <<< "$content"

    # Save last section
    if [[ -n "$current_heading" ]]; then
        result=$(echo "$result" | jq --arg h "$current_heading" --arg c "$current_content" \
            '. += [{heading: $h, content: ($c | gsub("^\\s+|\\s+$"; ""))}]')
    fi

    echo "$result"
}

# Extract key topics mentioned in agent file
# Usage: extract_agent_topics "content"
# Returns: JSON array of topics found
extract_agent_topics() {
    local content="$1"
    local content_lower=$(echo "$content" | tr '[:upper:]' '[:lower:]')

    local topics=(
        "testing" "tests" "test"
        "error handling" "errors" "exceptions"
        "documentation" "docs" "comments"
        "security" "authentication" "auth"
        "performance" "optimization" "caching"
        "code style" "formatting" "lint"
        "typescript" "javascript" "python" "rust" "go"
        "react" "vue" "angular"
        "api" "rest" "graphql"
        "database" "sql" "orm"
        "git" "commits" "branches"
        "ci/cd" "deployment" "docker"
    )

    local found="[]"
    for topic in "${topics[@]}"; do
        if [[ "$content_lower" == *"$topic"* ]]; then
            found=$(echo "$found" | jq --arg t "$topic" '. += [$t]')
        fi
    done

    echo "$found" | jq 'unique'
}

# Store agent file snapshot in database (for tracking changes)
# Usage: store_agent_snapshot "github:user/repo" "path" "content"
store_agent_snapshot() {
    local project_id="$1"
    local path="$2"
    local content="$3"

    local hash=$(hash_agent_content "$content")
    local now=$(date +%s)

    # Escape content for SQL
    local escaped_content=$(echo "$content" | sed "s/'/''/g")

    db_exec "INSERT INTO agent_files (project_id, path, content_hash, content, captured_at)
             VALUES ('$project_id', '$path', '$hash', '$escaped_content', $now)
             ON CONFLICT(project_id, path) DO UPDATE SET
                 content_hash = '$hash',
                 content = '$escaped_content',
                 captured_at = $now;"

    echo "$hash"
}

# Get previous agent file snapshot
# Usage: get_agent_snapshot "github:user/repo"
# Returns: JSON { path, content_hash, content, captured_at } or null
get_agent_snapshot() {
    local project_id="$1"

    db_query "SELECT * FROM agent_files
              WHERE project_id = '$project_id'
              ORDER BY captured_at DESC
              LIMIT 1" | jq '.[0] // null'
}

# Check if agent file has changed since last snapshot
# Usage: agent_file_changed "github:user/repo" "current_content"
# Returns: 0 if changed, 1 if same
agent_file_changed() {
    local project_id="$1"
    local current_content="$2"

    local current_hash=$(hash_agent_content "$current_content")
    local snapshot=$(get_agent_snapshot "$project_id")

    if [[ "$snapshot" == "null" ]]; then
        return 0  # No snapshot = consider changed
    fi

    local stored_hash=$(echo "$snapshot" | jq -r '.content_hash')

    [[ "$current_hash" != "$stored_hash" ]]
}
```

### scripts/lib/analysis/patterns.sh

```shell
#!/usr/bin/env bash
# Commit pattern extraction for agent analysis
# Analyzes commit history to identify work patterns

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../db.sh"

# Extract commit types from conventional commit messages
# Usage: extract_commit_types "github:user/repo" [days]
# Returns: JSON { feat: N, fix: N, docs: N, test: N, refactor: N, chore: N, other: N }
extract_commit_types() {
    local project_id="$1"
    local days="${2:-90}"
    local since=$(($(date +%s) - days * 86400))

    # Get commits from database
    local commits=$(db_query "SELECT message FROM commits
                              WHERE project_id = '$project_id' AND timestamp > $since")

    # Count by conventional commit type
    local feat=0 fix=0 docs=0 test=0 refactor=0 chore=0 style=0 perf=0 ci=0 build=0 other=0
    local total=0

    while read -r msg; do
        ((total++)) || true
        msg_lower=$(echo "$msg" | tr '[:upper:]' '[:lower:]')

        case "$msg_lower" in
            feat:*|feat\(*) ((feat++)) ;;
            fix:*|fix\(*|bugfix:*) ((fix++)) ;;
            docs:*|doc:*) ((docs++)) ;;
            test:*|tests:*) ((test++)) ;;
            refactor:*|refact:*) ((refactor++)) ;;
            chore:*) ((chore++)) ;;
            style:*) ((style++)) ;;
            perf:*|performance:*) ((perf++)) ;;
            ci:*) ((ci++)) ;;
            build:*) ((build++)) ;;
            *) ((other++)) ;;
        esac
    done < <(echo "$commits" | jq -r '.[].message // empty' 2>/dev/null)

    jq -n \
        --argjson feat "$feat" \
        --argjson fix "$fix" \
        --argjson docs "$docs" \
        --argjson test "$test" \
        --argjson refactor "$refactor" \
        --argjson chore "$chore" \
        --argjson style "$style" \
        --argjson perf "$perf" \
        --argjson ci "$ci" \
        --argjson build "$build" \
        --argjson other "$other" \
        --argjson total "$total" \
        '{
            feat: $feat,
            fix: $fix,
            docs: $docs,
            test: $test,
            refactor: $refactor,
            chore: $chore,
            style: $style,
            perf: $perf,
            ci: $ci,
            build: $build,
            other: $other,
            total: $total
        }'
}

# Identify churn commits (quick fixes, reverts, typos)
# Usage: extract_churn_commits "github:user/repo" [days]
# Returns: JSON { count: N, percentage: N, examples: [...] }
extract_churn_commits() {
    local project_id="$1"
    local days="${2:-90}"
    local since=$(($(date +%s) - days * 86400))

    local commits=$(db_query "SELECT sha, message FROM commits
                              WHERE project_id = '$project_id' AND timestamp > $since")

    local total=$(echo "$commits" | jq 'length')
    local churn_count=0
    local examples="[]"

    while read -r commit; do
        local sha=$(echo "$commit" | jq -r '.sha')
        local msg=$(echo "$commit" | jq -r '.message' | head -1)
        local msg_lower=$(echo "$msg" | tr '[:upper:]' '[:lower:]')

        # Check for churn patterns
        local is_churn=false
        case "$msg_lower" in
            *revert*|*undo*) is_churn=true ;;
            *typo*|*typos*) is_churn=true ;;
            *oops*|*whoops*) is_churn=true ;;
            "fix "*|"fixed "*)
                # Short fix messages often indicate quick patches
                [[ ${#msg} -lt 20 ]] && is_churn=true
                ;;
            *"forgot"*|*"missing"*) is_churn=true ;;
            *"wip"*|*"work in progress"*) is_churn=true ;;
        esac

        if [[ "$is_churn" == true ]]; then
            ((churn_count++)) || true
            # Keep first 5 examples
            if [[ $(echo "$examples" | jq 'length') -lt 5 ]]; then
                examples=$(echo "$examples" | jq --arg sha "${sha:0:7}" --arg msg "$msg" \
                    '. += [{sha: $sha, message: $msg}]')
            fi
        fi
    done < <(echo "$commits" | jq -c '.[]' 2>/dev/null)

    local percentage=0
    [[ $total -gt 0 ]] && percentage=$((churn_count * 100 / total))

    jq -n \
        --argjson count "$churn_count" \
        --argjson percentage "$percentage" \
        --argjson total "$total" \
        --argjson examples "$examples" \
        '{
            count: $count,
            percentage: $percentage,
            total_commits: $total,
            examples: $examples
        }'
}

# Extract frequently mentioned topics/keywords from commit messages
# Usage: extract_topics "github:user/repo" [days]
# Returns: JSON array of {topic: string, count: number}
extract_topics() {
    local project_id="$1"
    local days="${2:-90}"
    local since=$(($(date +%s) - days * 86400))

    local commits=$(db_query "SELECT message FROM commits
                              WHERE project_id = '$project_id' AND timestamp > $since")

    # Common topic keywords to look for
    local topics=(
        "test" "tests" "testing"
        "api" "endpoint" "route"
        "auth" "authentication" "login" "oauth"
        "error" "errors" "exception" "handling"
        "database" "db" "sql" "query"
        "ui" "ux" "frontend" "component"
        "deploy" "deployment" "ci" "cd"
        "security" "vulnerability" "xss" "injection"
        "performance" "perf" "optimize" "cache"
        "config" "configuration" "settings"
        "docker" "kubernetes" "container"
        "logging" "log" "debug"
        "documentation" "docs" "readme"
        "dependency" "dependencies" "upgrade" "update"
    )

    # Build topic counts
    local result="[]"

    for topic in "${topics[@]}"; do
        local count=$(echo "$commits" | jq -r '.[].message // empty' | \
            grep -ic "\b${topic}\b" 2>/dev/null || echo "0")
        if [[ $count -gt 0 ]]; then
            result=$(echo "$result" | jq --arg t "$topic" --argjson c "$count" \
                '. += [{topic: $t, count: $c}]')
        fi
    done

    # Sort by count descending, take top 10
    echo "$result" | jq 'sort_by(-.count) | .[0:10]'
}

# Get author activity breakdown
# Usage: extract_authors "github:user/repo" [days]
# Returns: JSON array of {author: string, commits: number, percentage: number}
extract_authors() {
    local project_id="$1"
    local days="${2:-90}"
    local since=$(($(date +%s) - days * 86400))

    db_query "SELECT author, COUNT(*) as commits
              FROM commits
              WHERE project_id = '$project_id' AND timestamp > $since
              GROUP BY author
              ORDER BY commits DESC
              LIMIT 10" | jq '
        . as $all |
        ($all | map(.commits) | add) as $total |
        $all | map(. + {percentage: ((.commits / $total) * 100 | floor)})
    '
}

# Build a complete pattern summary for LLM prompt
# Usage: build_pattern_summary "github:user/repo" [days]
# Returns: JSON with all pattern data
build_pattern_summary() {
    local project_id="$1"
    local days="${2:-90}"

    local commit_types=$(extract_commit_types "$project_id" "$days")
    local churn=$(extract_churn_commits "$project_id" "$days")
    local topics=$(extract_topics "$project_id" "$days")
    local authors=$(extract_authors "$project_id" "$days")

    # Get basic stats
    local since=$(($(date +%s) - days * 86400))
    local stats=$(db_query "SELECT
                              COUNT(*) as total_commits,
                              COUNT(DISTINCT author) as unique_authors,
                              MIN(timestamp) as first_commit,
                              MAX(timestamp) as last_commit
                           FROM commits
                           WHERE project_id = '$project_id' AND timestamp > $since")

    # Calculate activity metrics
    local total=$(echo "$commit_types" | jq '.total')
    local feat_pct=0 fix_pct=0 test_pct=0
    if [[ $total -gt 0 ]]; then
        feat_pct=$(echo "$commit_types" | jq "(.feat / $total * 100) | floor")
        fix_pct=$(echo "$commit_types" | jq "(.fix / $total * 100) | floor")
        test_pct=$(echo "$commit_types" | jq "(.test / $total * 100) | floor")
    fi

    jq -n \
        --arg project_id "$project_id" \
        --argjson days "$days" \
        --argjson stats "$(echo "$stats" | jq '.[0] // {}')" \
        --argjson commit_types "$commit_types" \
        --argjson churn "$churn" \
        --argjson topics "$topics" \
        --argjson authors "$authors" \
        --argjson feat_pct "$feat_pct" \
        --argjson fix_pct "$fix_pct" \
        --argjson test_pct "$test_pct" \
        '{
            project_id: $project_id,
            analysis_window_days: $days,
            stats: $stats,
            commit_types: $commit_types,
            type_percentages: {
                features: $feat_pct,
                fixes: $fix_pct,
                tests: $test_pct
            },
            churn: $churn,
            top_topics: $topics,
            top_authors: $authors
        }'
}

# Generate human-readable pattern summary
# Usage: format_pattern_summary "github:user/repo" [days]
format_pattern_summary() {
    local project_id="$1"
    local days="${2:-90}"

    local summary=$(build_pattern_summary "$project_id" "$days")

    local total=$(echo "$summary" | jq '.commit_types.total')
    local feat=$(echo "$summary" | jq '.commit_types.feat')
    local fix=$(echo "$summary" | jq '.commit_types.fix')
    local test=$(echo "$summary" | jq '.commit_types.test')
    local churn_pct=$(echo "$summary" | jq '.churn.percentage')

    echo "## Commit Patterns (last $days days)"
    echo ""
    echo "Total commits: $total"
    echo ""
    echo "### By Type"
    echo "- Features: $feat ($( echo "$summary" | jq '.type_percentages.features')%)"
    echo "- Bug fixes: $fix ($( echo "$summary" | jq '.type_percentages.fixes')%)"
    echo "- Tests: $test ($( echo "$summary" | jq '.type_percentages.tests')%)"
    echo ""

    if [[ "$churn_pct" -gt 10 ]]; then
        echo "### ⚠️ Churn Alert"
        echo "- $churn_pct% of commits are quick fixes, reverts, or typo corrections"
        echo ""
    fi

    echo "### Top Topics"
    echo "$summary" | jq -r '.top_topics[] | "- \(.topic): \(.count) mentions"'
}
```

### scripts/lib/config.sh

```shell
#!/usr/bin/env bash
# Configuration loading for god-mode
# Parses YAML config from ~/.config/god-mode/config.yaml

GOD_MODE_CONFIG="${GOD_MODE_CONFIG:-$HOME/.config/god-mode/config.yaml}"
GOD_MODE_HOME="${GOD_MODE_HOME:-$HOME/.god-mode}"

# Check if yq is available (preferred YAML parser)
_has_yq() {
    command -v yq &>/dev/null
}

# Initialize config (create default if missing)
config_init() {
    local config_dir
    config_dir="$(dirname "$GOD_MODE_CONFIG")"

    if [[ ! -d "$config_dir" ]]; then
        mkdir -p "$config_dir"
    fi

    if [[ ! -f "$GOD_MODE_CONFIG" ]]; then
        cat > "$GOD_MODE_CONFIG" << 'EOF'
# god-mode configuration

projects: []

sync:
  initialDays: 90
  commitsCacheMinutes: 60
  prsCacheMinutes: 15
  issuesCacheMinutes: 15

analysis:
  agentFiles:
    - agents.md
    - AGENTS.md
    - CLAUDE.md
    - .github/copilot-instructions.md
    - .cursorrules
  analysisWindowDays: 90

output:
  colors: true
  defaultDetail: normal
  localTime: true
EOF
        echo "Created default config at $GOD_MODE_CONFIG"
    fi
}

# Check if config file exists
config_exists() {
    [[ -f "$GOD_MODE_CONFIG" ]]
}

# Get a config value using yq or fallback grep
# Usage: config_get "sync.initialDays" "90"
config_get() {
    local path="$1"
    local default="${2:-}"

    if ! config_exists; then
        echo "$default"
        return
    fi

    if _has_yq; then
        local value
        value=$(yq -r ".$path // \"\"" "$GOD_MODE_CONFIG" 2>/dev/null)
        if [[ -n "$value" && "$value" != "null" ]]; then
            echo "$value"
        else
            echo "$default"
        fi
    else
        # Fallback: simple grep for top-level scalar values
        # Only works for simple cases like "initialDays: 90"
        local key="${path##*.}"
        local value
        value=$(grep -E "^\s*${key}:" "$GOD_MODE_CONFIG" 2>/dev/null | head -1 | sed 's/.*:\s*//' | tr -d '"')
        if [[ -n "$value" ]]; then
            echo "$value"
        else
            echo "$default"
        fi
    fi
}

# Get all projects as JSON array
# Returns: [{"id": "github:user/repo", "name": "...", "priority": "...", ...}, ...]
config_get_projects() {
    if ! config_exists; then
        echo "[]"
        return
    fi

    if _has_yq; then
        yq -o=json '.projects // []' "$GOD_MODE_CONFIG" 2>/dev/null || echo "[]"
    else
        # Fallback: parse projects manually (limited support)
        _parse_projects_fallback
    fi
}

# Get a single project by ID or name
# Usage: config_get_project "myproject"
config_get_project() {
    local search="$1"
    local projects
    projects=$(config_get_projects)

    # Search by exact ID first, then by name substring
    echo "$projects" | jq -c --arg s "$search" '
        (.[] | select(.id == $s)) //
        (.[] | select(.name != null and (.name | ascii_downcase | contains($s | ascii_downcase)))) //
        (.[] | select(.id | ascii_downcase | contains($s | ascii_downcase))) //
        null
    ' 2>/dev/null | head -1
}

# Get project count
config_project_count() {
    config_get_projects | jq 'length'
}

# Get sync settings as JSON
config_get_sync() {
    if ! config_exists; then
        echo '{"initialDays": 90, "commitsCacheMinutes": 60, "prsCacheMinutes": 15, "issuesCacheMinutes": 15}'
        return
    fi

    if _has_yq; then
        yq -o=json '.sync // {}' "$GOD_MODE_CONFIG" 2>/dev/null || echo '{}'
    else
        # Return defaults
        echo '{"initialDays": 90, "commitsCacheMinutes": 60, "prsCacheMinutes": 15, "issuesCacheMinutes": 15}'
    fi
}

# Get analysis settings as JSON
config_get_analysis() {
    if ! config_exists; then
        echo '{"agentFiles": ["agents.md", "AGENTS.md", "CLAUDE.md"], "analysisWindowDays": 90}'
        return
    fi

    if _has_yq; then
        yq -o=json '.analysis // {}' "$GOD_MODE_CONFIG" 2>/dev/null || echo '{}'
    else
        echo '{"agentFiles": ["agents.md", "AGENTS.md", "CLAUDE.md"], "analysisWindowDays": 90}'
    fi
}

# Get agent file patterns as newline-separated list
config_get_agent_files() {
    if _has_yq && config_exists; then
        yq -r '.analysis.agentFiles // ["agents.md", "AGENTS.md", "CLAUDE.md"] | .[]' "$GOD_MODE_CONFIG" 2>/dev/null
    else
        echo "agents.md"
        echo "AGENTS.md"
        echo "CLAUDE.md"
        echo ".github/copilot-instructions.md"
        echo ".cursorrules"
    fi
}

# Get output settings
config_get_output() {
    if ! config_exists; then
        echo '{"colors": true, "defaultDetail": "normal", "localTime": true}'
        return
    fi

    if _has_yq; then
        yq -o=json '.output // {}' "$GOD_MODE_CONFIG" 2>/dev/null || echo '{}'
    else
        echo '{"colors": true, "defaultDetail": "normal", "localTime": true}'
    fi
}

# Check if colors are enabled
config_colors_enabled() {
    local colors
    colors=$(config_get "output.colors" "true")
    [[ "$colors" == "true" ]]
}

# Add a project to config
# Usage: config_add_project "github:user/repo" "My Project" "high"
config_add_project() {
    local id="$1"
    local name="${2:-}"
    local priority="${3:-medium}"

    if ! config_exists; then
        config_init
    fi

    if ! _has_yq; then
        echo "Error: yq is required to modify config" >&2
        echo "Install with: brew install yq (macOS) or apt install yq (Debian/Ubuntu)" >&2
        return 1
    fi

    # Check if project already exists
    local existing
    existing=$(config_get_project "$id")
    if [[ -n "$existing" && "$existing" != "null" ]]; then
        echo "Project already exists: $id" >&2
        return 1
    fi

    # Build new project entry
    local new_project="{\"id\": \"$id\""
    [[ -n "$name" ]] && new_project="$new_project, \"name\": \"$name\""
    new_project="$new_project, \"priority\": \"$priority\"}"

    # Add to config
    yq -i ".projects += [$new_project]" "$GOD_MODE_CONFIG"
    echo "Added project: $id"
}

# Remove a project from config
# Usage: config_remove_project "myproject"
config_remove_project() {
    local search="$1"

    if ! _has_yq; then
        echo "Error: yq is required to modify config" >&2
        return 1
    fi

    # Find the project first
    local project
    project=$(config_get_project "$search")
    if [[ -z "$project" || "$project" == "null" ]]; then
        echo "Project not found: $search" >&2
        return 1
    fi

    local id
    id=$(echo "$project" | jq -r '.id')

    # Remove from config
    yq -i "del(.projects[] | select(.id == \"$id\"))" "$GOD_MODE_CONFIG"
    echo "Removed project: $id"
}

# Parse provider from project ID
# Usage: config_parse_provider "github:user/repo" -> "github"
config_parse_provider() {
    local id="$1"
    echo "${id%%:*}"
}

# Parse repo path from project ID
# Usage: config_parse_repo "github:user/repo" -> "user/repo"
config_parse_repo() {
    local id="$1"
    echo "${id#*:}"
}

# Fallback parser for projects (when yq is not available)
# Limited support - only extracts id field
_parse_projects_fallback() {
    if [[ ! -f "$GOD_MODE_CONFIG" ]]; then
        echo "[]"
        return
    fi

    local in_projects=false
    local projects="["
    local first=true

    while IFS= read -r line; do
        # Detect projects section
        if [[ "$line" =~ ^projects: ]]; then
            in_projects=true
            continue
        fi

        # Exit projects section on new top-level key
        if [[ "$in_projects" == true && "$line" =~ ^[a-z]+: && ! "$line" =~ ^[[:space:]] ]]; then
            in_projects=false
            continue
        fi

        # Extract project ID
        if [[ "$in_projects" == true && "$line" =~ ^[[:space:]]+-[[:space:]]*id:[[:space:]]*(.+) ]]; then
            local id="${BASH_REMATCH[1]}"
            id=$(echo "$id" | tr -d '"' | tr -d "'")
            [[ "$first" == false ]] && projects="$projects,"
            projects="$projects{\"id\":\"$id\"}"
            first=false
        fi
    done < "$GOD_MODE_CONFIG"

    projects="$projects]"
    echo "$projects"
}
```

### scripts/lib/db.sh

```shell
#!/usr/bin/env bash
# Database operations for god-mode
# Uses SQLite stored at ~/.god-mode/cache.db

GOD_MODE_HOME="${GOD_MODE_HOME:-$HOME/.god-mode}"
DB_PATH="$GOD_MODE_HOME/cache.db"
SCHEMA_PATH="$(dirname "${BASH_SOURCE[0]}")/../../sql/schema.sql"

# Initialize database (create if not exists, run migrations)
db_init() {
    mkdir -p "$GOD_MODE_HOME"
    
    if [[ ! -f "$DB_PATH" ]]; then
        sqlite3 "$DB_PATH" < "$SCHEMA_PATH"
        echo "Database initialized at $DB_PATH"
    fi
}

# Run a query and return results as JSON
# Usage: db_query "SELECT * FROM projects"
db_query() {
    local sql="$1"
    sqlite3 -json "$DB_PATH" "$sql" 2>/dev/null || echo "[]"
}

# Run a query that doesn't return data
# Usage: db_exec "INSERT INTO ..."
db_exec() {
    local sql="$1"
    sqlite3 "$DB_PATH" "$sql"
}

# Upsert a project
# Usage: db_upsert_project "github:user/repo" "github" "My Project" "high"
db_upsert_project() {
    local id="$1"
    local provider="$2"
    local name="${3:-}"
    local priority="${4:-medium}"
    local tags="${5:-[]}"
    local local_path="${6:-}"
    
    db_exec "INSERT INTO projects (id, provider, name, priority, tags, local_path)
             VALUES ('$id', '$provider', '$name', '$priority', '$tags', '$local_path')
             ON CONFLICT(id) DO UPDATE SET
                 name = COALESCE(NULLIF('$name', ''), name),
                 priority = '$priority',
                 tags = '$tags',
                 local_path = COALESCE(NULLIF('$local_path', ''), local_path);"
}

# Upsert commits (batch)
# Usage: echo "$commits_json" | db_upsert_commits "github:user/repo"
db_upsert_commits() {
    local project_id="$1"
    local commits
    commits=$(cat)
    
    # Parse JSON and insert each commit
    echo "$commits" | jq -c '.[]' | while read -r commit; do
        local sha=$(echo "$commit" | jq -r '.sha')
        local author=$(echo "$commit" | jq -r '.author // .commit.author.name')
        local message=$(echo "$commit" | jq -r '.message // .commit.message' | head -1 | sed "s/'/''/g")
        local timestamp=$(echo "$commit" | jq -r '.date // .commit.author.date')
        
        # Convert ISO date to Unix timestamp if needed
        if [[ "$timestamp" =~ ^[0-9]{4}- ]]; then
            timestamp=$(date -d "$timestamp" +%s 2>/dev/null || echo "0")
        fi
        
        db_exec "INSERT OR REPLACE INTO commits (sha, project_id, author, message, timestamp)
                 VALUES ('$sha', '$project_id', '$author', '$message', $timestamp);"
    done
}

# Get sync state for a project
# Usage: db_get_sync_state "github:user/repo"
db_get_sync_state() {
    local project_id="$1"
    db_query "SELECT * FROM sync_state WHERE project_id = '$project_id'" | jq '.[0] // {}'
}

# Update sync state
# Usage: db_set_sync_state "github:user/repo" "commits_cursor" "abc123"
db_set_sync_state() {
    local project_id="$1"
    local field="$2"
    local value="$3"
    
    db_exec "INSERT INTO sync_state (project_id, $field)
             VALUES ('$project_id', '$value')
             ON CONFLICT(project_id) DO UPDATE SET $field = '$value';"
}

# Get all projects
db_get_projects() {
    db_query "SELECT * FROM projects ORDER BY priority DESC, name"
}

# Get project by ID or name (fuzzy match)
db_get_project() {
    local search="$1"
    db_query "SELECT * FROM projects 
              WHERE id = '$search' 
                 OR name LIKE '%$search%' 
                 OR id LIKE '%$search%'
              LIMIT 1" | jq '.[0] // null'
}

# Get recent commits for a project
# Usage: db_get_commits "github:user/repo" 30
db_get_commits() {
    local project_id="$1"
    local days="${2:-90}"
    local since=$(($(date +%s) - days * 86400))
    
    db_query "SELECT * FROM commits 
              WHERE project_id = '$project_id' AND timestamp > $since
              ORDER BY timestamp DESC"
}

# Get commit stats for a project
db_get_commit_stats() {
    local project_id="$1"
    local days="${2:-7}"
    local since=$(($(date +%s) - days * 86400))
    
    db_query "SELECT 
                COUNT(*) as commit_count,
                COUNT(DISTINCT author) as author_count,
                MAX(timestamp) as last_commit
              FROM commits 
              WHERE project_id = '$project_id' AND timestamp > $since"
}

# Get open PRs for a project
db_get_open_prs() {
    local project_id="$1"
    db_query "SELECT * FROM pull_requests 
              WHERE project_id = '$project_id' AND state = 'open'
              ORDER BY updated_at DESC"
}

# Get open issues for a project
db_get_open_issues() {
    local project_id="$1"
    db_query "SELECT * FROM issues 
              WHERE project_id = '$project_id' AND state = 'open'
              ORDER BY updated_at DESC"
}

# Cache an analysis result
# Usage: db_cache_analysis "github:user/repo" "agent_gaps" "$result_json" 604800
db_cache_analysis() {
    local project_id="$1"
    local type="$2"
    local result="$3"
    local ttl_seconds="${4:-86400}"  # Default 24 hours
    local input_hash="${5:-}"
    
    local now=$(date +%s)
    local valid_until=$((now + ttl_seconds))
    
    # Escape JSON for SQL
    result=$(echo "$result" | sed "s/'/''/g")
    
    db_exec "INSERT INTO analyses (project_id, type, input_hash, result, created_at, valid_until)
             VALUES ('$project_id', '$type', '$input_hash', '$result', $now, $valid_until);"
}

# Get cached analysis (if valid)
# Usage: db_get_cached_analysis "github:user/repo" "agent_gaps" "$input_hash"
db_get_cached_analysis() {
    local project_id="$1"
    local type="$2"
    local input_hash="${3:-}"
    
    local now=$(date +%s)
    
    local where_hash=""
    [[ -n "$input_hash" ]] && where_hash="AND input_hash = '$input_hash'"
    
    db_query "SELECT result FROM analyses 
              WHERE project_id = '$project_id' 
                AND type = '$type'
                AND valid_until > $now
                $where_hash
              ORDER BY created_at DESC
              LIMIT 1" | jq -r '.[0].result // empty'
}
```

### scripts/lib/output.sh

```shell
#!/usr/bin/env bash
# Output formatting helpers for god-mode

# Colors (disable with NO_COLOR env var)
if [[ -z "${NO_COLOR:-}" ]] && [[ -t 1 ]]; then
    RED='\033[0;31m'
    GREEN='\033[0;32m'
    YELLOW='\033[0;33m'
    BLUE='\033[0;34m'
    MAGENTA='\033[0;35m'
    CYAN='\033[0;36m'
    BOLD='\033[1m'
    DIM='\033[2m'
    RESET='\033[0m'
else
    RED='' GREEN='' YELLOW='' BLUE='' MAGENTA='' CYAN='' BOLD='' DIM='' RESET=''
fi

# Print colored text
# Usage: color red "Error message"
color() {
    local c="$1"
    shift
    case "$c" in
        red)     echo -e "${RED}$*${RESET}" ;;
        green)   echo -e "${GREEN}$*${RESET}" ;;
        yellow)  echo -e "${YELLOW}$*${RESET}" ;;
        blue)    echo -e "${BLUE}$*${RESET}" ;;
        magenta) echo -e "${MAGENTA}$*${RESET}" ;;
        cyan)    echo -e "${CYAN}$*${RESET}" ;;
        bold)    echo -e "${BOLD}$*${RESET}" ;;
        dim)     echo -e "${DIM}$*${RESET}" ;;
        *)       echo "$*" ;;
    esac
}

# Print a header
# Usage: header "My Section"
header() {
    echo ""
    color bold "🔭 $1"
    echo ""
}

# Print a section divider
divider() {
    color dim "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
}

# Print success message
success() {
    color green "✅ $*"
}

# Print warning message
warn() {
    color yellow "⚠️  $*"
}

# Print error message
error() {
    color red "❌ $*" >&2
}

# Print info message
info() {
    color cyan "ℹ️  $*"
}

# Print a project status line
# Usage: project_line "name" "last_commit" "prs" "issues" ["warning"]
project_line() {
    local name="$1"
    local last="$2"
    local prs="$3"
    local issues="$4"
    local warning="${5:-}"
    
    if [[ -n "$warning" ]]; then
        echo -e "${BOLD}${name}${RESET} ${YELLOW}⚠️${RESET}"
    else
        echo -e "${BOLD}${name}${RESET}"
    fi
    
    echo -e "  ${DIM}Last:${RESET} ${last}"
    echo -e "  ${DIM}PRs:${RESET} ${prs} ${DIM}•${RESET} ${DIM}Issues:${RESET} ${issues}"
}

# Format relative time
# Usage: relative_time 1706745600
relative_time() {
    local timestamp="$1"
    local now=$(date +%s)
    local diff=$((now - timestamp))
    
    if [[ $diff -lt 60 ]]; then
        echo "just now"
    elif [[ $diff -lt 3600 ]]; then
        echo "$((diff / 60))m ago"
    elif [[ $diff -lt 86400 ]]; then
        echo "$((diff / 3600))h ago"
    elif [[ $diff -lt 604800 ]]; then
        echo "$((diff / 86400))d ago"
    elif [[ $diff -lt 2592000 ]]; then
        echo "$((diff / 604800))w ago"
    else
        echo "$((diff / 2592000))mo ago"
    fi
}

# Spinner for long operations
# Usage: spin "Loading..." & pid=$!; do_work; kill $pid
spin() {
    local msg="${1:-Loading...}"
    local chars="⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"
    local i=0
    
    while true; do
        printf "\r${DIM}${chars:$i:1}${RESET} %s" "$msg"
        i=$(((i + 1) % ${#chars}))
        sleep 0.1
    done
}

# Clear the spinner line
spin_clear() {
    printf "\r\033[K"
}

# Print a table row
# Usage: table_row "Column1" "Column2" "Column3"
table_row() {
    printf "%-20s %-30s %s\n" "$@"
}

# JSON output mode (for scripting)
json_output() {
    echo "$1" | jq .
}
```

### scripts/lib/providers/azure.sh

```shell
#!/usr/bin/env bash
# Azure DevOps provider for god-mode (STUB)
# Uses `az` CLI for authentication and API calls
#
# Status: Not yet implemented
# TODO: Implement for v0.2.0

# Check if az CLI is available and authenticated
azure_check_auth() {
    if ! command -v az &>/dev/null; then
        echo '{"available":false,"authenticated":false,"user":null,"message":"Azure CLI not installed"}'
        return 1
    fi

    if az account show &>/dev/null; then
        local user
        user=$(az account show --query user.name -o tsv 2>/dev/null || echo "")
        echo "{\"available\":true,\"authenticated\":true,\"user\":\"$user\",\"message\":\"Azure DevOps support coming soon\"}"
        return 0
    else
        echo '{"available":true,"authenticated":false,"user":null,"message":"Run: az login"}'
        return 1
    fi
}

# List accessible repositories (STUB)
azure_list_repos() {
    echo "[]"
}

# Fetch commits (STUB)
azure_fetch_commits() {
    echo "[]"
}

# Fetch pull requests (STUB)
azure_fetch_prs() {
    echo "[]"
}

# Fetch work items/issues (STUB)
azure_fetch_issues() {
    echo "[]"
}

# Get repository metadata (STUB)
azure_get_repo() {
    echo "{}"
}

# Normalize Azure DevOps repo identifier
# Input: "azure:org/project/repo" or "https://dev.azure.com/org/project/_git/repo"
# Output: "org/project/repo"
azure_normalize_repo() {
    local input="$1"

    # Remove azure: prefix
    input="${input#azure:}"

    # Remove Azure DevOps URL prefix
    input="${input#https://dev.azure.com/}"
    input="${input#https://}"

    # Remove _git path component
    input="${input/\/_git\//\/}"

    echo "$input"
}
```

### scripts/lib/providers/base.sh

```shell
#!/usr/bin/env bash
# Provider interface definition for god-mode
# Each provider (github, azure, gitlab) implements these functions

# Provider Interface:
#
# provider_check_auth()
#   Returns: JSON { available: bool, authenticated: bool, user: string }
#   Checks if the provider CLI is installed and authenticated
#
# provider_list_repos([limit])
#   Returns: JSON array of { id, name, description, default_branch }
#   Lists repositories accessible to the authenticated user
#
# provider_fetch_commits(repo, [since_date])
#   Returns: JSON array of { sha, author, message, date }
#   Fetches commits, optionally since a date (ISO 8601)
#
# provider_fetch_prs(repo, [state])
#   Returns: JSON array of { id, number, title, state, author, created_at, updated_at }
#   Fetches pull requests/merge requests
#
# provider_fetch_issues(repo, [state])
#   Returns: JSON array of { id, number, title, state, author, created_at, updated_at }
#   Fetches issues/work items
#
# provider_get_repo(repo)
#   Returns: JSON { name, description, default_branch, visibility, last_push }
#   Gets repository metadata

# Helper: dispatch to correct provider
# Usage: provider_call "github" "check_auth"
provider_call() {
    local provider="$1"
    local func="$2"
    shift 2

    case "$provider" in
        github)
            "github_${func}" "$@"
            ;;
        azure)
            "azure_${func}" "$@"
            ;;
        gitlab)
            "gitlab_${func}" "$@"
            ;;
        *)
            echo '{"error": "Unknown provider: '"$provider"'"}'
            return 1
            ;;
    esac
}

# Check if a provider is supported
provider_supported() {
    local provider="$1"
    case "$provider" in
        github) return 0 ;;
        azure|gitlab) return 1 ;;  # Stubbed, not fully implemented
        *) return 1 ;;
    esac
}
```

### scripts/lib/providers/github.sh

```shell
#!/usr/bin/env bash
# GitHub provider for god-mode
# Uses `gh` CLI for authentication and API calls

# Check if gh CLI is available and authenticated
# Returns: JSON { available: bool, authenticated: bool, user: string }
github_check_auth() {
    if ! command -v gh &>/dev/null; then
        echo '{"available":false,"authenticated":false,"user":null}'
        return 1
    fi
    
    if gh auth status &>/dev/null; then
        local user
        user=$(gh api user --jq '.login' 2>/dev/null || echo "")
        echo "{\"available\":true,\"authenticated\":true,\"user\":\"$user\"}"
        return 0
    else
        echo '{"available":true,"authenticated":false,"user":null}'
        return 1
    fi
}

# List accessible repositories
# Usage: github_list_repos [limit]
github_list_repos() {
    local limit="${1:-100}"
    gh repo list --limit "$limit" --json nameWithOwner,name,description,defaultBranchRef \
        --jq '[.[] | {id: ("github:" + .nameWithOwner), name: .name, description: .description, default_branch: .defaultBranchRef.name}]'
}

# Fetch commits for a repo
# Usage: github_fetch_commits "user/repo" [since_date]
# since_date: ISO 8601 format (e.g., 2026-01-01T00:00:00Z)
github_fetch_commits() {
    local repo="$1"
    local since="${2:-}"
    
    local since_param=""
    [[ -n "$since" ]] && since_param="--since=$since"
    
    # Use gh api for more control
    local query="repos/$repo/commits?per_page=100"
    [[ -n "$since" ]] && query="${query}&since=$since"
    
    gh api "$query" --paginate \
        --jq '[.[] | {
            sha: .sha,
            author: (.commit.author.name // .author.login // "unknown"),
            author_email: .commit.author.email,
            message: .commit.message,
            date: .commit.author.date,
            files_changed: (.files | length // 0)
        }]' 2>/dev/null || echo "[]"
}

# Fetch pull requests
# Usage: github_fetch_prs "user/repo" [state]
# state: open, closed, merged, all (default: all)
github_fetch_prs() {
    local repo="$1"
    local state="${2:-all}"
    
    gh pr list --repo "$repo" --state "$state" --limit 100 \
        --json number,title,state,author,createdAt,updatedAt,mergedAt,reviewRequests,labels \
        --jq '[.[] | {
            id: ("github:" + "'"$repo"'" + ":" + (.number | tostring)),
            number: .number,
            title: .title,
            state: .state,
            author: .author.login,
            created_at: .createdAt,
            updated_at: .updatedAt,
            merged_at: .mergedAt,
            reviewers: [.reviewRequests[].login],
            labels: [.labels[].name]
        }]' 2>/dev/null || echo "[]"
}

# Fetch issues
# Usage: github_fetch_issues "user/repo" [state]
# state: open, closed, all (default: all)
github_fetch_issues() {
    local repo="$1"
    local state="${2:-all}"
    
    gh issue list --repo "$repo" --state "$state" --limit 100 \
        --json number,title,state,author,assignees,createdAt,updatedAt,closedAt,labels \
        --jq '[.[] | {
            id: ("github:" + "'"$repo"'" + ":" + (.number | tostring)),
            number: .number,
            title: .title,
            state: .state,
            author: .author.login,
            assignee: (.assignees[0].login // null),
            created_at: .createdAt,
            updated_at: .updatedAt,
            closed_at: .closedAt,
            labels: [.labels[].name]
        }]' 2>/dev/null || echo "[]"
}

# Get repository metadata
# Usage: github_get_repo "user/repo"
github_get_repo() {
    local repo="$1"
    
    gh repo view "$repo" --json name,description,defaultBranchRef,visibility,pushedAt \
        --jq '{
            name: .name,
            description: .description,
            default_branch: .defaultBranchRef.name,
            visibility: .visibility,
            last_push: .pushedAt
        }' 2>/dev/null || echo "{}"
}

# Get the repo identifier from various formats
# Input: "github:user/repo" or "user/repo" or "https://github.com/user/repo"
# Output: "user/repo"
github_normalize_repo() {
    local input="$1"
    
    # Remove github: prefix
    input="${input#github:}"
    
    # Remove https://github.com/ prefix
    input="${input#https://github.com/}"
    
    # Remove trailing .git
    input="${input%.git}"
    
    # Remove trailing slashes
    input="${input%/}"
    
    echo "$input"
}
```

### scripts/lib/providers/gitlab.sh

```shell
#!/usr/bin/env bash
# GitLab provider for god-mode (STUB)
# Uses `glab` CLI for authentication and API calls
#
# Status: Not yet implemented
# TODO: Implement for v0.2.0

# Check if glab CLI is available and authenticated
gitlab_check_auth() {
    if ! command -v glab &>/dev/null; then
        echo '{"available":false,"authenticated":false,"user":null,"message":"GitLab CLI not installed"}'
        return 1
    fi

    if glab auth status &>/dev/null; then
        local user
        user=$(glab api user --jq '.username' 2>/dev/null || echo "")
        echo "{\"available\":true,\"authenticated\":true,\"user\":\"$user\",\"message\":\"GitLab support coming soon\"}"
        return 0
    else
        echo '{"available":true,"authenticated":false,"user":null,"message":"Run: glab auth login"}'
        return 1
    fi
}

# List accessible repositories (STUB)
gitlab_list_repos() {
    echo "[]"
}

# Fetch commits (STUB)
gitlab_fetch_commits() {
    echo "[]"
}

# Fetch merge requests (STUB)
gitlab_fetch_prs() {
    echo "[]"
}

# Fetch issues (STUB)
gitlab_fetch_issues() {
    echo "[]"
}

# Get repository metadata (STUB)
gitlab_get_repo() {
    echo "{}"
}

# Normalize GitLab repo identifier
# Input: "gitlab:group/repo" or "https://gitlab.com/group/repo"
# Output: "group/repo"
gitlab_normalize_repo() {
    local input="$1"

    # Remove gitlab: prefix
    input="${input#gitlab:}"

    # Remove GitLab URL prefix
    input="${input#https://gitlab.com/}"

    # Remove trailing .git
    input="${input%.git}"

    echo "$input"
}
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
# god setup - First-run setup for god-mode
# Creates directories, initializes database, checks dependencies

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LIB_DIR="$SCRIPT_DIR/lib"

# Source libraries
source "$LIB_DIR/output.sh"
source "$LIB_DIR/config.sh"
source "$LIB_DIR/db.sh"

header "god-mode Setup"

# Track setup status
ERRORS=0

# Step 1: Check dependencies
echo -e "${BOLD}Checking dependencies...${RESET}"
echo ""

# Check gh CLI
echo -n "  gh (GitHub CLI): "
if command -v gh &>/dev/null; then
    GH_VERSION=$(gh --version | head -1)
    success "installed ($GH_VERSION)"

    # Check if authenticated
    echo -n "  gh authentication: "
    if gh auth status &>/dev/null; then
        GH_USER=$(gh api user --jq '.login' 2>/dev/null || echo "unknown")
        success "logged in as $GH_USER"
    else
        warn "not authenticated"
        echo "    Run: gh auth login"
        ((ERRORS++)) || true
    fi
else
    error "not installed"
    echo "    Install: https://cli.github.com/"
    ((ERRORS++)) || true
fi

# Check sqlite3
echo -n "  sqlite3: "
if command -v sqlite3 &>/dev/null; then
    SQLITE_VERSION=$(sqlite3 --version | cut -d' ' -f1)
    success "installed ($SQLITE_VERSION)"
else
    error "not installed"
    echo "    Install: apt install sqlite3 (Debian) / brew install sqlite (macOS)"
    ((ERRORS++)) || true
fi

# Check jq
echo -n "  jq: "
if command -v jq &>/dev/null; then
    JQ_VERSION=$(jq --version)
    success "installed ($JQ_VERSION)"
else
    error "not installed"
    echo "    Install: apt install jq (Debian) / brew install jq (macOS)"
    ((ERRORS++)) || true
fi

# Check yq (optional but recommended)
echo -n "  yq (optional): "
if command -v yq &>/dev/null; then
    YQ_VERSION=$(yq --version 2>/dev/null | head -1)
    success "installed ($YQ_VERSION)"
else
    warn "not installed (using fallback parser)"
    echo "    Recommended: brew install yq / snap install yq"
fi

echo ""

# Step 2: Create directories
echo -e "${BOLD}Setting up directories...${RESET}"
echo ""

# Data directory
echo -n "  Data directory (~/.god-mode): "
if [[ -d "$HOME/.god-mode" ]]; then
    success "exists"
else
    mkdir -p "$HOME/.god-mode"
    success "created"
fi

# Config directory
echo -n "  Config directory (~/.config/god-mode): "
CONFIG_DIR="$HOME/.config/god-mode"
if [[ -d "$CONFIG_DIR" ]]; then
    success "exists"
else
    mkdir -p "$CONFIG_DIR"
    success "created"
fi

echo ""

# Step 3: Initialize database
echo -e "${BOLD}Initializing database...${RESET}"
echo ""

echo -n "  SQLite database: "
db_init
success "ready"

echo ""

# Step 4: Create config if needed
echo -e "${BOLD}Configuration...${RESET}"
echo ""

echo -n "  Config file: "
if [[ -f "$GOD_MODE_CONFIG" ]]; then
    success "exists"
else
    config_init
    success "created default"
fi

echo ""

# Step 5: Summary
divider
echo ""

if [[ $ERRORS -gt 0 ]]; then
    warn "Setup completed with $ERRORS issue(s)"
    echo ""
    echo "Please resolve the issues above, then run 'god setup' again."
else
    success "Setup complete!"
    echo ""
    echo "Next steps:"
    echo ""
    echo "  1. Add a project:"
    echo "     ${BOLD}god projects add github:yourusername/yourrepo${RESET}"
    echo ""
    echo "  2. Sync data:"
    echo "     ${BOLD}god sync${RESET}"
    echo ""
    echo "  3. View status:"
    echo "     ${BOLD}god status${RESET}"
    echo ""
    echo "  4. Analyze your agents.md:"
    echo "     ${BOLD}god agents analyze yourrepo${RESET}"
fi

# Interactive: offer to add first project
if [[ $ERRORS -eq 0 ]]; then
    echo ""
    divider
    echo ""

    PROJECT_COUNT=$(config_project_count)
    if [[ "$PROJECT_COUNT" -eq 0 ]]; then
        echo "Would you like to add your first project now?"
        echo -n "Enter a GitHub repo (e.g., user/repo) or press Enter to skip: "
        read -r FIRST_REPO

        if [[ -n "$FIRST_REPO" ]]; then
            # Normalize input
            FIRST_REPO="${FIRST_REPO#github:}"
            FIRST_REPO="${FIRST_REPO#https://github.com/}"

            echo ""
            echo -n "Adding github:$FIRST_REPO... "

            # Check if repo exists
            if gh repo view "$FIRST_REPO" &>/dev/null; then
                config_add_project "github:$FIRST_REPO" "" "medium" >/dev/null
                db_upsert_project "github:$FIRST_REPO" "github" "$FIRST_REPO" "medium" "[]" ""
                success "added"

                echo ""
                echo "Syncing data (this may take a moment)..."
                "$SCRIPT_DIR/commands/sync.sh" "github:$FIRST_REPO"
            else
                error "Repository not found or not accessible"
                echo "Make sure you have access to this repository."
            fi
        fi
    fi
fi

echo ""
```

### sql/schema.sql

```sql
-- god-mode skill database schema
-- Location: ~/.god-mode/cache.db

-- Provider auth status (NOT tokens - just status)
CREATE TABLE IF NOT EXISTS providers (
    id TEXT PRIMARY KEY,            -- 'github', 'azure', 'gitlab'
    cli_available INTEGER DEFAULT 0,
    authenticated INTEGER DEFAULT 0,
    username TEXT,
    orgs TEXT,                      -- JSON array of accessible orgs
    last_checked INTEGER            -- Unix timestamp
);

-- Configured projects
CREATE TABLE IF NOT EXISTS projects (
    id TEXT PRIMARY KEY,            -- 'github:user/repo' or 'azure:org/project/repo'
    provider TEXT NOT NULL,         -- 'github', 'azure', 'gitlab', 'local'
    name TEXT,                      -- Display name
    local_path TEXT,                -- Local clone path (optional)
    priority TEXT DEFAULT 'medium', -- 'high', 'medium', 'low'
    tags TEXT,                      -- JSON array
    default_branch TEXT,
    last_synced INTEGER,
    config TEXT                     -- JSON blob for extra settings
);

-- Cached commits (incremental sync)
CREATE TABLE IF NOT EXISTS commits (
    sha TEXT PRIMARY KEY,
    project_id TEXT NOT NULL,
    author TEXT,
    author_email TEXT,
    message TEXT,
    timestamp INTEGER,              -- Unix timestamp
    files_changed INTEGER DEFAULT 0,
    insertions INTEGER DEFAULT 0,
    deletions INTEGER DEFAULT 0,
    FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
);

-- Indexes for common queries
CREATE INDEX IF NOT EXISTS idx_commits_project ON commits(project_id);
CREATE INDEX IF NOT EXISTS idx_commits_timestamp ON commits(timestamp);
CREATE INDEX IF NOT EXISTS idx_commits_project_timestamp ON commits(project_id, timestamp);

-- Cached pull requests / merge requests
CREATE TABLE IF NOT EXISTS pull_requests (
    id TEXT PRIMARY KEY,            -- 'github:user/repo:123'
    project_id TEXT NOT NULL,
    number INTEGER NOT NULL,
    title TEXT,
    state TEXT,                     -- 'open', 'merged', 'closed'
    author TEXT,
    created_at INTEGER,
    updated_at INTEGER,
    merged_at INTEGER,
    reviewers TEXT,                 -- JSON array
    labels TEXT,                    -- JSON array
    FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_prs_project ON pull_requests(project_id);
CREATE INDEX IF NOT EXISTS idx_prs_state ON pull_requests(state);

-- Cached issues
CREATE TABLE IF NOT EXISTS issues (
    id TEXT PRIMARY KEY,            -- 'github:user/repo:456'
    project_id TEXT NOT NULL,
    number INTEGER NOT NULL,
    title TEXT,
    state TEXT,                     -- 'open', 'closed'
    author TEXT,
    assignee TEXT,
    created_at INTEGER,
    updated_at INTEGER,
    closed_at INTEGER,
    labels TEXT,                    -- JSON array
    FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_issues_project ON issues(project_id);
CREATE INDEX IF NOT EXISTS idx_issues_state ON issues(state);

-- Agent file snapshots (for tracking changes)
CREATE TABLE IF NOT EXISTS agent_files (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id TEXT NOT NULL,
    path TEXT NOT NULL,             -- 'agents.md', '.github/copilot-instructions.md'
    content_hash TEXT,              -- For cache invalidation
    content TEXT,
    captured_at INTEGER,
    FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_agent_files_project ON agent_files(project_id);

-- Cached analysis results
CREATE TABLE IF NOT EXISTS analyses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id TEXT NOT NULL,
    type TEXT NOT NULL,             -- 'agent_gaps', 'activity_summary', 'health'
    input_hash TEXT,                -- Hash of inputs (for cache validation)
    result TEXT,                    -- JSON result
    created_at INTEGER,
    valid_until INTEGER,            -- Cache expiry timestamp
    FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_analyses_project_type ON analyses(project_id, type);

-- Sync state for incremental updates
CREATE TABLE IF NOT EXISTS sync_state (
    project_id TEXT PRIMARY KEY,
    commits_cursor TEXT,            -- Last commit SHA or timestamp
    commits_synced_at INTEGER,
    prs_synced_at INTEGER,
    issues_synced_at INTEGER,
    FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
);

-- Context snapshots (for save/restore - v0.2)
CREATE TABLE IF NOT EXISTS contexts (
    project_id TEXT PRIMARY KEY,
    working_dir TEXT,
    branch TEXT,
    uncommitted_files TEXT,         -- JSON array
    open_files TEXT,                -- JSON array with line numbers
    active_issue_number INTEGER,
    active_issue_title TEXT,
    notes TEXT,
    saved_at INTEGER,
    FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
);
```

