---
name: agentskills-io
description: Create, validate, and publish Agent Skills following the official open standard from agentskills.io. Use when (1) creating new skills for AI agents, (2) validating skill structure and metadata, (3) understanding the Agent Skills specification, (4) converting existing documentation into portable skills, or (5) ensuring cross-platform compatibility with Claude Code, Cursor, GitHub Copilot, and other tools.
license: Apache-2.0
metadata:
  author: agentic-insights
  version: "1.0"
  spec-url: https://agentskills.io/specification
  reference-repo: https://github.com/agentskills/agentskills
---

# Agent Skills (agentskills.io)

Create portable skills for AI agents. Works with Claude Code, Cursor, GitHub Copilot, OpenAI integrations, VS Code (symlinks enable sharing across tools).

## Resources
- Specification: https://agentskills.io/specification | Validator: https://github.com/agentskills/agentskills

## Structure
```
skill-name/
├── SKILL.md          # Required (frontmatter + instructions, <5000 tokens activation)
├── scripts/          # Optional: executable code
├── references/       # Optional: detailed docs
└── assets/           # Optional: templates, static files
```

**Rules**: Dir name = frontmatter `name:`. Only 3 subdirs. SKILL.md <500 lines. ~100 tokens for discovery (name+desc).

## Frontmatter

### Required
- `name`: 1-64 chars, lowercase alphanumeric-hyphens (`^[a-z0-9]+(-[a-z0-9]+)*$`)
- `description`: 1-1024 chars, include "Use when..." (discovery budget: ~100 tokens)

### Optional
- `license`: SPDX identifier (Apache-2.0, MIT) | `compatibility`: Environment reqs (<500 chars)
- `metadata`: Key-value pairs (author, version, tags) | `allowed-tools`: Space-delimited tool list

## Validation
```bash
# Install permanently (vs ephemeral uvx)
uv tool install git+https://github.com/agentskills/agentskills#subdirectory=skills-ref
# Or use uvx for one-shot validation
uvx --from git+https://github.com/agentskills/agentskills#subdirectory=skills-ref skills-ref validate ./skill
```

| Command | Description |
|---------|-------------|
| `skills-ref validate <path>` | Check structure, frontmatter, token budgets |
| `skills-ref read-properties <path>` | Extract metadata |
| `skills-ref to-prompt <path>` | Generate prompt format |

## Writing Rules
- Imperative language: "Check: `command`" not "You might want to..."
- Concrete examples with expected output; handle common errors with solutions
- Progressive disclosure: core in SKILL.md (<5000 tokens), details in references/

## Common Errors

| Error | Fix |
|-------|-----|
| Invalid name | Lowercase alphanumeric-hyphens only |
| Missing description | Add `description:` field with "Use when..." |
| Description too long | <1024 chars, move details to body |
| Invalid YAML | Check indentation, quote special chars |
| Missing SKILL.md | Filename must be exactly `SKILL.md` |
| Dir name mismatch | Directory name must match `name:` field |

## Quick Workflow
1. Create: `mkdir skill-name && touch skill-name/SKILL.md`
2. Add frontmatter (name, description with "Use when...")
3. Write instructions (bullets, not prose); validate: `skills-ref validate ./skill-name`
4. Test with AI agent, iterate; add LICENSE, push to repository

## Plugin Structure (Claude Code)
```
plugin-name/
├── .claude-plugin/plugin.json
├── README.md, LICENSE, CHANGELOG.md  # CHANGELOG.md tracks versions
├── skills/skill-name/SKILL.md
├── agents/     # Optional: subagents (.md files)
└── examples/   # Optional: full demo projects
```

**Distinctions**: Plugin `examples/` = runnable projects. Skill `assets/` = static resources only.

## Batch Validation & Versioning
```bash
bash scripts/validate-skills-repo.sh     # Validate all skills in repo
bash scripts/bump-changed-plugins.sh     # Auto-bump only changed plugins (semver)
```

## Minimal Example
```yaml
---
name: example-skill
description: Brief description. Use when doing X.
---
# Example Skill
## Prerequisites
- Required tools
## Instructions
1. First step: `command`
2. Second step with example
## Troubleshooting
**Error**: Message → **Fix**: Solution
```

## Symlink Sharing
Share skills across Claude Code, Cursor, VS Code: `ln -s /path/to/skills ~/.cursor/skills`

## References
- [specification.md](references/specification.md) - Full YAML schema, token budgets
- [examples.md](references/examples.md) - Complete examples across platforms
- [validation.md](references/validation.md) - Error troubleshooting
- [best-practices.md](references/best-practices.md) - Advanced patterns, symlink setup

## [Additional Markdown]

### assets/skill-template.md

---
name: your-skill-name
description: Brief description of what this skill does and when to use it. Include keywords for agent discovery.
license: Apache-2.0
metadata:
  author: your-org
  version: "1.0.0"
---

# Your Skill Name

Brief overview of what this skill accomplishes (2-3 sentences).

## Prerequisites

List everything required before using this skill:
- Software dependencies (with versions)
- Environment requirements
- Credentials or access requirements
- Configuration files

Example:
- Python 3.10+
- AWS CLI 2.x configured
- Valid AWS credentials with Lambda permissions
- Docker installed and running

## Quick Start

Minimal example to get started quickly:

```bash
# Example command
python scripts/deploy.py --config config.yaml
```

**Expected Output**:
```
Deployment successful!
Function ARN: arn:aws:lambda:us-east-1:123456789012:function:my-function
```

## Complete Workflow

### Step 1: Preparation

Detailed first step with context:

```bash
# Command with explanation
python scripts/prepare.py --input data.json
```

What this does: [explanation]

### Step 2: Execution

Detailed second step:

```bash
# Main command
python scripts/execute.py --verbose
```

**Expected Output**:
```
[Show what success looks like]
```

### Step 3: Verification

How to confirm the operation succeeded:

```bash
# Verification command
python scripts/verify.py --status
```

## Examples

### Example 1: Basic Usage

**Scenario**: [Describe the use case]

**Steps**:
1. First action: `command-1`
2. Second action: `command-2`
3. Verify result: `command-3`

**Expected Outcome**: [What should happen]

### Example 2: Advanced Usage

**Scenario**: [Describe more complex use case]

**Steps**:
[Detailed steps]

**Expected Outcome**: [What should happen]

## Configuration

Key configuration options:

- **`option_name`**: Description of what this controls
  - Type: string
  - Default: `default-value`
  - Example: `example-value`

For complete configuration reference, see [references/configuration.md](references/configuration.md).

## Troubleshooting

### Common Issues

**Issue**: "Error message here"

**Cause**: Why this error occurs

**Solution**:
1. Step to diagnose: `diagnostic-command`
2. Step to fix: `fix-command`
3. Verify fix: `verify-command`

---

**Issue**: "Another error message"

**Cause**: [Explanation]

**Solution**:
[Steps to resolve]

## Advanced Topics

For advanced usage patterns, see:
- [Advanced configuration](references/advanced-config.md)
- [Performance tuning](references/performance.md)
- [Integration patterns](references/integration.md)

## Related Skills

This skill works well with:
- [related-skill-1](../related-skill-1/SKILL.md) - Brief description
- [related-skill-2](../related-skill-2/SKILL.md) - Brief description

## Resources

- Official documentation: [link]
- API reference: [link]
- Community examples: [link]

### references/best-practices.md

# Agent Skills Best Practices

## Writing Instructions

| Principle | Bad | Good |
|-----------|-----|------|
| Be imperative | "You might want to check..." | "Check if file exists: `test -f config.json`" |
| Be concrete | "Deploy with appropriate config" | `python deploy.py --env prod --region us-east-1` |
| Show outputs | "Run the command" | Show expected success/error output |
| Handle errors | Skip error cases | Include troubleshooting section |

## Document Structure

```markdown
# Skill Name (2-3 sentence overview)
## Prerequisites (list requirements)
## Quick Start (minimal example)
## Complete Workflow (step-by-step)
## Troubleshooting (common issues)
## Advanced Usage (optional)
```

## Progressive Disclosure

| Location | Content | Size |
|----------|---------|------|
| SKILL.md | Overview, quick start, common issues | <500 lines |
| references/ | API docs, extended examples, architecture | On-demand |
| assets/ | Templates, configs, diagrams | Static files |

**Refactor when**: >500 lines, >3 examples, detailed API docs, advanced config

## Cross-Platform Compatibility

- **Avoid**: "Ask Claude to...", "Use Cursor's search...", "Use the Bash tool..."
- **Prefer**: "Run this command: `...`", "Search codebase for...", "Execute: `...`"
- **Test**: Claude Code, Cursor, GitHub Copilot (pick 2+)

## Security

- **No hardcoded secrets** - Use env vars or secrets managers
- **Validate inputs** - Include validation step before destructive ops
- **Least privilege** - Document minimal required permissions
- **Audit trails** - Log deployments and changes

## Versioning

```yaml
metadata:
  version: "2.1.3"  # MAJOR.MINOR.PATCH
```

- **MAJOR**: Breaking changes
- **MINOR**: New features (backward compatible)
- **PATCH**: Bug fixes

## Quality Checklist

- [ ] `skills-ref validate` passes
- [ ] Prerequisites explicit
- [ ] At least one runnable example
- [ ] Error handling documented
- [ ] Expected outputs shown
- [ ] Tested with 2+ AI agents
- [ ] LICENSE file included
- [ ] Platform-agnostic language

## Antipatterns

| Antipattern | Problem |
|-------------|---------|
| Vague instructions | Agent can't execute |
| Assuming context | Missing prerequisites |
| No error handling | Agent stuck on failure |
| Complex first example | Overwhelms users |

## Resources

- Spec: https://agentskills.io/specification
- Examples: https://github.com/agentskills/agentskills/tree/main/skills
- Validator: https://github.com/agentskills/agentskills/tree/main/skills-ref

### references/examples.md

# Agent Skills Examples

## Style Comparison

### Terse Style (Reference Skills)

Use for: API docs, color palettes, command references, configuration guides.

```yaml
---
name: brand-guidelines
description: Apply brand colors and typography. Use when styling outputs with company identity.
---
# Brand Styling

## Colors
- Dark: `#141413`
- Light: `#faf9f5`
- Accent: `#d97757`

## Typography
- Headings: Poppins (24pt+)
- Body: Lora

## Usage
Apply dark background with light text, or light background with dark text.
```

**Characteristics**:
- <100 lines
- Bullet lists, not prose
- Values inline, no explanation needed
- No examples section (self-evident)

### Methodology Style (Process Skills)

Use for: Debugging workflows, development practices, deployment processes.

```yaml
---
name: systematic-debugging
description: Use when encountering bugs, test failures, or unexpected behavior.
---
# Systematic Debugging

## Overview
Find root cause before attempting fixes. Symptom fixes are failure.

## The Iron Law
NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST

## When to Use
- Test failures
- Bugs in production
- Unexpected behavior

## Four Phases
1. **Root Cause** - Read errors, reproduce, trace data flow
2. **Pattern Analysis** - Find working examples, compare
3. **Hypothesis** - Form theory, test minimally
4. **Implementation** - Create test, fix, verify

## Common Rationalizations
| Excuse | Reality |
|--------|---------|
| "Too simple" | Simple bugs have root causes |
| "No time" | Systematic is faster than thrashing |

## Red Flags - STOP
- "Quick fix for now"
- "Just try changing X"
- Proposing fixes without investigation
```

**Characteristics**:
- 200-400 lines acceptable
- Tables for quick reference
- Good/Bad examples
- Rationalizations section
- Red Flags checklist

## CSO: Claude Search Optimization

### Critical Rule

**Description = When to Use, NOT What the Skill Does**

When description summarizes workflow, agents may follow description instead of reading full skill.

### Bad Descriptions

```yaml
# ❌ Summarizes workflow - agent follows this shortcut
description: Use when executing plans - dispatches subagent per task with code review

# ❌ Too much process detail
description: Use for TDD - write test first, watch it fail, write minimal code, refactor

# ❌ Vague
description: Helps with PDFs
```

### Good Descriptions

```yaml
# ✅ Triggering conditions only
description: Use when executing implementation plans with independent tasks

# ✅ Symptoms, not process
description: Use when tests have race conditions or pass/fail inconsistently

# ✅ Concrete triggers
description: Extract text and tables from PDF files. Use when processing documents.
```

## Minimal Skill (PDF Text Extraction)

```yaml
---
name: extract-pdf-text
description: Extract text from PDF documents. Use when processing uploads or preparing for RAG.
---
# PDF Text Extraction

## When to Use
- Processing uploaded documents
- Ingesting invoices or reports
- Preparing PDFs for RAG pipelines

## Quick Start
```bash
python scripts/extract.py input.pdf > output.txt
```

## Troubleshooting
- **Scanned PDF**: Use OCR first
- **Encrypted**: Decrypt before extraction
```

## Standard Skill (AWS Lambda)

```yaml
---
name: deploy-lambda
description: Deploy Python functions to AWS Lambda. Use for serverless APIs or event processors.
license: Apache-2.0
compatibility: AWS CLI 2.x, Python 3.9+
metadata:
  author: agentic-insights
  version: "1.0.0"
allowed-tools: bash aws zip python
---
# AWS Lambda Deployment

## Prerequisites
- AWS CLI configured
- IAM role ARN for Lambda

## Quick Deploy
```bash
python scripts/deploy.py --function-name my-fn --handler handler.main
```

## Troubleshooting
| Issue | Fix |
|-------|-----|
| Size limit | Use Lambda Layers |
| Timeout | Increase (max 900s) |
| AccessDenied | Add `lambda:CreateFunction` permission |
```

## Progressive Disclosure Skill (K8s)

```yaml
---
name: k8s-deploy
description: Deploy apps to Kubernetes with health checks. Use for microservices on K8s.
license: Apache-2.0
compatibility: kubectl, helm 3.x
---
# Kubernetes Deployment

## Quick Deploy
```bash
python scripts/deploy.py --app my-api --image registry/api:v1
```

## References
- [Deployment patterns](references/patterns.md)
- [Configuration](references/config.md)
- [Troubleshooting](references/troubleshooting.md)
```

Main SKILL.md stays under 50 lines; details in references/.

## Token Efficiency

| Skill Type | Target | Location |
|------------|--------|----------|
| Getting-started | <150 words | Always loaded |
| Frequently-used | <200 words | Often loaded |
| Standard | <500 words | On-demand |
| Complex | <200 words main | + references/ |

## Key Patterns

| Pattern | Lines | When |
|---------|-------|------|
| Terse | <100 | Reference data, configs |
| Standard | 100-300 | Most skills |
| Methodology | 200-400 | Processes, workflows |
| Progressive | <200 main | Complex domains |

### references/specification.md

# Agent Skills Specification

**Official Spec**: https://agentskills.io/specification

## Required Fields

| Field | Type | Constraints | Format |
|-------|------|-------------|--------|
| `name` | string | 1-64 chars | `^[a-z0-9]+(-[a-z0-9]+)*$` |
| `description` | string | 1-1024 chars | Include "Use when..." |

## Optional Fields

| Field | Type | Constraints | Purpose |
|-------|------|-------------|---------|
| `license` | string | SPDX ID | `Apache-2.0`, `MIT`, `Proprietary` |
| `compatibility` | string | ≤500 chars | Environment requirements |
| `metadata` | object | key-value | `author`, `version`, `category`, `tags`, `dependencies` |
| `allowed-tools` | string | space-delimited | Pre-authorized CLI tools (experimental) |

## File Structure

```
skill-name/
├── SKILL.md          # Required: frontmatter + instructions
├── scripts/          # Optional: executable scripts  
├── references/       # Optional: extended docs (loaded on-demand)
└── assets/           # Optional: templates, diagrams
```

## Validation Rules

**Frontmatter**: Valid YAML, `---` delimiters, required fields present, correct types/lengths
**Content**: Valid Markdown after frontmatter, UTF-8 encoded, not empty
**Files**: `SKILL.md` exists (exact case), readable permissions

## Common Errors

| Error | Fix |
|-------|-----|
| Invalid name chars | Use only `a-z`, `0-9`, `-` (no leading/trailing/consecutive hyphens) |
| Description too long | Keep under 1024 chars, move details to body |
| Invalid YAML | Quote special chars, consistent indentation, quote versions (`"1.0"`) |

## Progressive Disclosure

| Stage | Content | Tokens | Loading |
|-------|---------|--------|---------|
| Discovery | name + description | ~100 | Startup |
| Activation | Full SKILL.md | <5000 | On invoke |
| Deep dive | references/ | Variable | On-demand |

**Refactoring**: If >500 lines, extract to `references/` and `assets/`, link from main skill.

## Minimal Valid Skill

```yaml
---
name: example-skill
description: Brief description. Use when doing X.
---
# Example Skill
Instructions here.
```

### references/validation.md

# Skills Validation Guide

## Installation

```bash
# Using uvx (recommended, no install needed)
uvx --from git+https://github.com/agentskills/agentskills#subdirectory=skills-ref skills-ref validate path/to/skill

```

## Commands

| Command | Purpose | Output |
|---------|---------|--------|
| `skills-ref validate ./skill` | Check structure/frontmatter | Pass/fail with errors |
| `skills-ref read-properties ./skill` | Extract metadata as JSON | Frontmatter fields |
| `skills-ref to-prompt ./skill` | Generate agent prompt XML | `<available_skills>` block |

## Common Errors

| Error | Cause | Fix |
|-------|-------|-----|
| Invalid name chars | Uppercase, underscores, special chars | Use `a-z`, `0-9`, `-` only |
| Missing required field | No `name` or `description` | Add to frontmatter |
| Description >1024 chars | Too long | Shorten, move detail to body |
| Invalid YAML | Bad indent, unquoted specials | Quote strings with `@#:`, use `"1.0"` for versions |
| SKILL.md not found | Wrong case or missing | Create `SKILL.md` (all caps) |

## Warnings

| Warning | Impact | Resolution |
|---------|--------|------------|
| No license field | Still valid | Add `license: Apache-2.0` |
| SKILL.md >500 lines | Context efficiency | Refactor to references/ |

## File Reference Validation

**Note**: `skills-ref` does NOT validate file references. Use the `skill-reviewer` subagent or check manually.

### What to Validate

| Pattern | Example | Check |
|---------|---------|-------|
| Markdown links | `[guide](references/api.md)` | File exists |
| Script refs | `scripts/deploy.py` | File exists, executable |
| Code blocks | `` `python scripts/helper.py` `` | File exists |

### Directory Purpose

| Directory | Contains | Not For |
|-----------|----------|---------|
| `scripts/` | Runnable code agents execute | Static examples |
| `references/` | Extended docs (.md) loaded on-demand | Templates, configs |
| `assets/` | Templates, configs, diagrams | Runnable scripts |

### One-Level-Deep Rule

Per spec: Keep file references one level deep.

```markdown
✅ Good: [API](references/api.md)
❌ Bad:  [API](references/v2/api.md)
```

### Manual Check

```bash
# Find all file references in SKILL.md
grep -oE '(references|scripts|assets)/[^)"\s]+' path/to/SKILL.md

# Verify each exists
for ref in $(grep -oE '(references|scripts|assets)/[^)"\s]+' SKILL.md); do
  test -f "$ref" || echo "Missing: $ref"
done
```

## CI/CD Integration

```yaml
# GitHub Actions
- name: Validate skills
  run: |
    for skill in plugins/*/skills/*/; do
      uvx --from git+https://github.com/agentskills/agentskills#subdirectory=skills-ref \
        skills-ref validate "$skill" || exit 1
    done
```

## Troubleshooting

| Issue | Check |
|-------|-------|
| Validates but won't load | File location, permissions, encoding (UTF-8) |
| Platform differences | Line endings (use LF), run `dos2unix` |
| Hangs on validate | File too large (>10MB), refactor |

## Resources

- Specification: https://agentskills.io/specification
- Examples: https://github.com/agentskills/agentskills/tree/main/skills
- Issues: https://github.com/agentskills/agentskills/issues


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "killerapp",
  "slug": "agentskills-io",
  "displayName": "agentskills-io",
  "latest": {
    "version": "2.5.0",
    "publishedAt": 1770349630322,
    "commit": "https://github.com/openclaw/skills/commit/72248864e862b9deb7217c8d3953764346a5f2fc"
  },
  "history": []
}
```

### scripts/bump-changed-plugins.sh

```shell
#!/bin/bash

# bump-changed-plugins.sh
# Intelligently bump versions for only the plugins with changes
# Detects changed plugins via git diff and version history
# Usage: ./bump-changed-plugins.sh [major|minor|patch]
# Default: patch

set -euo pipefail

BUMP_LEVEL="${1:-patch}"
MARKETPLACE=".claude-plugin/marketplace.json"
REPO_ROOT=$(git rev-parse --show-toplevel)

# Validate bump level
case "$BUMP_LEVEL" in
    major|minor|patch) ;;
    *) echo "Error: Invalid bump level '$BUMP_LEVEL' (use: major, minor, or patch)"; exit 1 ;;
esac

echo "🔍 Detecting changed plugins..."
echo ""

# Find plugins with changes since last commit
changed_plugins=()

while IFS= read -r plugin_dir; do
    [ -z "$plugin_dir" ] && continue
    plugin_name=$(basename "$plugin_dir")

    # Check if plugin has uncommitted changes or unpushed commits
    if git diff --quiet "$plugin_dir" 2>/dev/null; then
        if git diff --cached --quiet "$plugin_dir" 2>/dev/null; then
            # No changes, skip
            continue
        fi
    fi

    changed_plugins+=("$plugin_name")
done < <(find "$REPO_ROOT/plugins" -maxdepth 1 -type d ! -name plugins)

# If no uncommitted changes, check for commits since main branch
if [ ${#changed_plugins[@]} -eq 0 ]; then
    echo "No uncommitted changes detected. Checking for commits since main..."

    # Compare against main or origin/main
    compare_branch="main"
    if ! git rev-parse --verify "$compare_branch" &>/dev/null; then
        compare_branch="origin/main"
    fi

    while IFS= read -r plugin_dir; do
        [ -z "$plugin_dir" ] && continue
        plugin_name=$(basename "$plugin_dir")

        if git diff "$compare_branch..." --name-only -- "$plugin_dir" 2>/dev/null | grep -q .; then
            changed_plugins+=("$plugin_name")
        fi
    done < <(find "$REPO_ROOT/plugins" -maxdepth 1 -type d ! -name plugins)
fi

if [ ${#changed_plugins[@]} -eq 0 ]; then
    echo "ℹ️  No changed plugins detected."
    echo "Hint: Stage or commit changes in plugin directories to auto-detect them."
    exit 0
fi

echo "Found ${#changed_plugins[@]} changed plugin(s):"
for plugin in "${changed_plugins[@]}"; do
    echo "  • $plugin"
done
echo ""

# Bump each changed plugin
bumped_count=0

for plugin in "${changed_plugins[@]}"; do
    plugin_json="$REPO_ROOT/plugins/${plugin}/.claude-plugin/plugin.json"

    if [ ! -f "$plugin_json" ]; then
        echo "⚠️  Skipping $plugin (plugin.json not found)"
        continue
    fi

    # Get current version
    current=$(jq -r '.version // "0.0.0"' "$plugin_json")

    # Parse version parts
    IFS='.' read -r major minor patch <<< "$current"
    patch=${patch:-0}

    # Calculate new version
    case "$BUMP_LEVEL" in
        major) new="$((major + 1)).0.0" ;;
        minor) new="${major}.$((minor + 1)).0" ;;
        patch) new="${major}.${minor}.$((patch + 1))" ;;
    esac

    echo "📦 $plugin: $current → $new"

    # Update plugin's plugin.json
    if ! jq --arg version "$new" '.version = $version' "$plugin_json" > "${plugin_json}.tmp"; then
        echo "❌ Failed to update $plugin_json"
        rm -f "${plugin_json}.tmp"
        continue
    fi
    mv "${plugin_json}.tmp" "$plugin_json"

    # Update marketplace.json if it exists and has this plugin
    if [ -f "$MARKETPLACE" ]; then
        if jq -e --arg name "$plugin" '.plugins[] | select(.name == $name)' "$MARKETPLACE" > /dev/null 2>&1; then
            if ! jq --arg name "$plugin" --arg version "$new" \
                '(.plugins[] | select(.name == $name) | .version) = $version' \
                "$MARKETPLACE" > "${MARKETPLACE}.tmp"; then
                echo "❌ Failed to update $MARKETPLACE"
                rm -f "${MARKETPLACE}.tmp"
                continue
            fi
            mv "${MARKETPLACE}.tmp" "$MARKETPLACE"
        fi
    fi

    bumped_count=$((bumped_count + 1))
done

echo ""
echo "✅ Bumped $bumped_count plugin(s) to $BUMP_LEVEL"
echo ""
echo "Next: git add -A && git commit -m 'chore: bump versions for changed plugins'"
```

### scripts/validate-skills-repo.sh

```shell
#!/bin/bash

# validate-skills-repo.sh
# Wrapper around skills-ref to validate all Agent Skills in a repository
# Usage: ./validate-skills-repo.sh [repository_path]
# Default: validates current directory

set -e

REPO_PATH="${1:-.}"

if [ ! -d "$REPO_PATH" ]; then
    echo "Error: Repository path does not exist: $REPO_PATH"
    exit 1
fi

echo "Validating Agent Skills in: $REPO_PATH"
echo ""

# Find all skills and validate with skills-ref
found=0
failed=0

while IFS= read -r skill_dir; do
    [ -z "$skill_dir" ] && continue
    found=$((found + 1))

    skill_name=$(basename "$skill_dir")
    if uvx --from git+https://github.com/agentskills/agentskills#subdirectory=skills-ref \
        skills-ref validate "$skill_dir" 2>&1 | grep -q "Valid skill"; then
        echo "✓ $skill_name"
    else
        echo "✗ $skill_name"
        failed=$((failed + 1))
    fi
done < <(find "$REPO_PATH" -name "SKILL.md" -type f -exec dirname {} \; | sort)

echo ""
echo "Results: $found skills, $failed failed"

exit $failed
```

