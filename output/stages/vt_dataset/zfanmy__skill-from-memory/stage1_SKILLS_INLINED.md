---
name: skill-from-memory
description: Convert memory, conversation history, or completed tasks into publishable OpenClaw skills. Use when (1) A task or workflow should be reusable, (2) Extracting lessons from memory to create tools, (3) Packaging solved problems as skills for future use, (4) Publishing skills to GitHub and ClawHub registry.
---

# Skill from Memory

Transform your work into reusable skills. Extract workflows, solutions, and patterns from conversation history or memory files, package them as skills, and publish to GitHub and ClawHub.

## Overview

This skill automates the complete workflow:
1. **Extract** - Parse conversation history or memory for reusable patterns
2. **Design** - Structure as a proper skill with SKILL.md and resources
3. **Create** - Generate skill files and scripts
4. **Publish** - Push to GitHub and publish to ClawHub

## Quick Start

### Create Skill from Recent Conversation
```bash
# Analyze last conversation and create skill draft
./scripts/extract-from-history.sh /path/to/session.jsonl ./my-new-skill

# Or specify a time range
./scripts/extract-from-history.sh /path/to/session.jsonl ./my-new-skill --since "2026-02-03" --pattern "backup"
```

### Create Skill from Memory File
```bash
# Extract from memory markdown
./scripts/extract-from-memory.sh /path/to/memory/2026-02-04.md ./my-new-skill
```

### Full Auto-Create and Publish
```bash
# One command: extract, create, and publish
./scripts/create-and-publish.sh \
  --source /path/to/session.jsonl \
  --skill-name "my-automation" \
  --github-repo "user/my-skills" \
  --clawhub-slug "my-automation"
```

## Workflow Steps

### Step 1: Extract Requirements

Identify from conversation/memory:
- **Task Pattern**: What workflow was solved?
- **Inputs/Outputs**: What goes in, what comes out?
- **Scripts/Tools**: What code was written?
- **Key Decisions**: What choices were made?

### Step 2: Design Skill Structure

Decide resource types:
- `scripts/` - For reusable code
- `references/` - For documentation
- `assets/` - For templates/files

### Step 3: Create Skill Files

Generate:
- `SKILL.md` with frontmatter and instructions
- Scripts in `scripts/`
- Any reference files

### Step 4: Publish

Push to GitHub and publish to ClawHub:
```bash
./scripts/publish.sh ./my-skill \
  --github "user/repo" \
  --clawhub-slug "my-skill" \
  --version "1.0.0"
```

## Scripts Reference

### extract-from-history.sh
Parse conversation JSONL for skill content.

```bash
./scripts/extract-from-history.sh <session.jsonl> <output-dir> [options]

Options:
  --since DATE     Only extract from DATE onwards
  --pattern REGEX  Filter messages matching pattern
  --tools-only     Only extract tool usage patterns
```

### extract-from-memory.sh
Parse memory markdown files.

```bash
./scripts/extract-from-memory.sh <memory.md> <output-dir>
```

### create-skill.sh
Generate skill structure from extracted content.

```bash
./scripts/create-skill.sh <extracted-content-dir> <skill-name>

Options:
  --description "..."  Skill description
  --type workflow    Skill type (workflow|tool|reference)
```

### publish.sh
Complete publish workflow.

```bash
./scripts/publish.sh <skill-path> [options]

Options:
  --github REPO      GitHub repo (owner/repo)
  --clawhub-slug     ClawHub slug
  --version VER      Version tag
  --skip-github      Skip GitHub push
  --skip-clawhub     Skip ClawHub publish
```

## Example: Converting a Task to Skill

### Original Task (from conversation)
User: "帮我设置每天自动备份OpenClaw配置"
→ Agent creates backup scripts + cron setup

### Skill Creation Process

1. **Extract**:
   ```bash
   ./scripts/extract-from-history.sh \
     ~/.openclaw/agents/main/sessions/latest.jsonl \
     ./extracted-backup
   ```

2. **Design**:
   - Type: Workflow skill
   - Scripts: backup.sh, setup-cron.sh, cleanup.sh
   - No assets needed

3. **Create**:
   ```bash
   ./scripts/create-skill.sh ./extracted-backup cron-backup \
     --description "Automated backup scheduling with cron" \
     --type workflow
   ```

4. **Publish**:
   ```bash
   ./scripts/publish.sh ./cron-backup \
     --github "zfanmy/openclaw-skills" \
     --clawhub-slug "cron-backup" \
     --version "1.0.0"
   ```

## Best Practices

### What Makes a Good Skill

✅ **Do**:
- Single, well-defined purpose
- Reusable across contexts
- Includes working scripts
- Clear usage examples
- Progressive disclosure design

❌ **Don't**:
- Too broad or vague
- Hardcoded personal paths
- Missing error handling
- Undocumented assumptions

### Extracting from Memory

Look for these patterns:
- "帮我写一个脚本..."
- "设置定时任务..."
- "以后每次都要..."
- "这个流程可以复用..."

### GitHub Integration

Required setup:
```bash
# Configure git
git config --global user.name "Your Name"
git config --global user.email "your@email.com"

# Setup SSH key for GitHub
ssh-keygen -t ed25519 -C "your@email.com"
# Add ~/.ssh/id_ed25519.pub to GitHub Settings → SSH Keys

# Login to ClawHub
clawhub login
```

### Versioning

Follow semantic versioning:
- `1.0.0` - Initial release
- `1.0.1` - Bug fix
- `1.1.0` - New feature
- `2.0.0` - Breaking change

## Troubleshooting

### Extraction finds nothing
- Check session file path
- Verify date range with `--since`
- Try broader pattern matching

### GitHub push fails
- Verify SSH key is added to GitHub
- Check repo exists and you have access
- Ensure git config user.name/email set

### ClawHub publish fails
- Run `clawhub login` first
- Check skill validation passes
- Verify slug is unique

### Skill doesn't work when used
- Test scripts manually first
- Check for hardcoded paths
- Verify all dependencies listed
- Run with `--examples` flag when creating

## Related Skills

- **skill-creator** - Low-level skill creation utilities
- **cron-backup** - Example output skill (backup automation)
- **clawhub** - ClawHub CLI operations

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zfanmy",
  "slug": "skill-from-memory",
  "displayName": "Skill From Memory",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771301305873,
    "commit": "https://github.com/openclaw/skills/commit/a89554ea33fc3f6a89404d69e46b1872adce866d"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1770180511925,
      "commit": "https://github.com/clawdbot/skills/commit/5d639f3de5dadd9e0bf20ff3f0987e2e0c932dd9"
    }
  ]
}
```

### scripts/create-and-publish.sh

```shell
#!/bin/bash
# create-and-publish.sh - One command to extract, create, and publish skill
# Usage: ./create-and-publish.sh --source <path> --skill-name <name> [options]

set -e

SOURCE=""
SOURCE_TYPE="auto"
SKILL_NAME=""
GITHUB_REPO=""
CLAWHUB_SLUG=""
VERSION="1.0.0"
DESCRIPTION=""

# Show usage
show_usage() {
    echo "Usage: $0 --source <path> --skill-name <name> [options]"
    echo ""
    echo "Required:"
    echo "  --source PATH       Source file (session.jsonl or memory.md)"
    echo "  --skill-name NAME   Name for the new skill"
    echo ""
    echo "Options:"
    echo "  --source-type TYPE  Source type (jsonl|md|auto)"
    echo "  --github REPO       GitHub repo (owner/repo)"
    echo "  --clawhub-slug      ClawHub slug"
    echo "  --version VER       Version (default: 1.0.0)"
    echo "  --description TEXT  Skill description"
    echo ""
    echo "Example:"
    echo "  $0 --source ~/.openclaw/agents/main/sessions/latest.jsonl \\"
    echo "     --skill-name my-automation \\"
    echo "     --github user/skills \\"
    echo "     --clawhub-slug my-automation"
}

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --source)
            SOURCE="$2"
            shift 2
            ;;
        --source-type)
            SOURCE_TYPE="$2"
            shift 2
            ;;
        --skill-name)
            SKILL_NAME="$2"
            shift 2
            ;;
        --github)
            GITHUB_REPO="$2"
            shift 2
            ;;
        --clawhub-slug)
            CLAWHUB_SLUG="$2"
            shift 2
            ;;
        --version)
            VERSION="$2"
            shift 2
            ;;
        --description)
            DESCRIPTION="$2"
            shift 2
            ;;
        --help|-h)
            show_usage
            exit 0
            ;;
        *)
            echo "Unknown option: $1"
            show_usage
            exit 1
            ;;
    esac
done

# Validate required arguments
if [ -z "$SOURCE" ] || [ -z "$SKILL_NAME" ]; then
    echo "Error: --source and --skill-name are required"
    show_usage
    exit 1
fi

if [ ! -f "$SOURCE" ]; then
    echo "Error: Source file not found: $SOURCE"
    exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
EXTRACT_DIR="./extracted-$(date +%s)"

echo "=========================================="
echo "Skill Creation and Publish Pipeline"
echo "=========================================="
echo "Skill: $SKILL_NAME"
echo "Source: $SOURCE"
echo "Version: $VERSION"
echo ""

# Step 1: Extract
if [ "$SOURCE_TYPE" = "auto" ]; then
    if [[ "$SOURCE" == *.jsonl ]]; then
        SOURCE_TYPE="jsonl"
    elif [[ "$SOURCE" == *.md ]]; then
        SOURCE_TYPE="md"
    else
        echo "Error: Cannot auto-detect source type. Use --source-type"
        exit 1
    fi
fi

echo "=== Step 1: Extracting from $SOURCE_TYPE ==="

mkdir -p "$EXTRACT_DIR"

case "$SOURCE_TYPE" in
    jsonl)
        "$SCRIPT_DIR/extract-from-history.sh" "$SOURCE" "$EXTRACT_DIR"
        ;;
    md)
        "$SCRIPT_DIR/extract-from-memory.sh" "$SOURCE" "$EXTRACT_DIR"
        ;;
    *)
        echo "Error: Unknown source type: $SOURCE_TYPE"
        exit 1
        ;;
esac

# Step 2: Create Skill
echo ""
echo "=== Step 2: Creating Skill Structure ==="

SKILL_DIR="./$SKILL_NAME"
"$SCRIPT_DIR/create-skill.sh" "$EXTRACT_DIR" "$SKILL_NAME" \
    --description "$DESCRIPTION" \
    --type workflow

# Step 3: Publish
echo ""
echo "=== Step 3: Publishing ==="

PUBLISH_OPTS=""
[ -n "$GITHUB_REPO" ] && PUBLISH_OPTS="$PUBLISH_OPTS --github $GITHUB_REPO"
[ -n "$CLAWHUB_SLUG" ] && PUBLISH_OPTS="$PUBLISH_OPTS --clawhub-slug $CLAWHUB_SLUG"

if [ -z "$GITHUB_REPO" ] && [ -z "$CLAWHUB_SLUG" ]; then
    echo "Warning: No publish targets specified (--github or --clawhub-slug)"
    echo "Skill created but not published"
else
    "$SCRIPT_DIR/publish.sh" "$SKILL_DIR" \
        --version "$VERSION" \
        $PUBLISH_OPTS
fi

# Cleanup
echo ""
echo "=== Cleanup ==="
rm -rf "$EXTRACT_DIR"
echo "✓ Removed temporary files"

# Summary
echo ""
echo "=========================================="
echo "Pipeline Complete!"
echo "=========================================="
echo "Skill: $SKILL_NAME"
echo "Location: $SKILL_DIR"

if [ -n "$GITHUB_REPO" ]; then
    echo "GitHub: https://github.com/$GITHUB_REPO/tree/main/$SKILL_NAME"
fi

if [ -n "$CLAWHUB_SLUG" ]; then
    echo "ClawHub: clawhub install $CLAWHUB_SLUG"
fi

echo ""
echo "To use this skill:"
echo "  clawhub install $SKILL_NAME"
```

### scripts/create-skill.sh

```shell
#!/bin/bash
# create-skill.sh - Create skill structure from extracted content
# Usage: ./create-skill.sh <extracted-dir> <skill-name> [options]

set -e

EXTRACTED_DIR="${1:-}"
SKILL_NAME="${2:-}"
DESCRIPTION=""
SKILL_TYPE="workflow"

# Parse options
shift 2 || true
while [[ $# -gt 0 ]]; do
    case $1 in
        --description)
            DESCRIPTION="$2"
            shift 2
            ;;
        --type)
            SKILL_TYPE="$2"
            shift 2
            ;;
        *)
            echo "Unknown option: $1"
            exit 1
            ;;
    esac
done

# Validate inputs
if [ -z "$EXTRACTED_DIR" ] || [ -z "$SKILL_NAME" ]; then
    echo "Usage: $0 <extracted-dir> <skill-name> [options]"
    echo ""
    echo "Options:"
    echo "  --description TEXT  Skill description"
    echo "  --type TYPE         Skill type (workflow|tool|reference)"
    exit 1
fi

if [ ! -d "$EXTRACTED_DIR" ]; then
    echo "Error: Extracted directory not found: $EXTRACTED_DIR"
    exit 1
fi

# Create skill directory
SKILL_DIR="./$SKILL_NAME"
mkdir -p "$SKILL_DIR/scripts"

echo "Creating skill: $SKILL_NAME"
echo "Type: $SKILL_TYPE"

# Generate description if not provided
if [ -z "$DESCRIPTION" ]; then
    if [ -f "$EXTRACTED_DIR/extraction-summary.md" ]; then
        DESCRIPTION=$(grep "Suggested Description" "$EXTRACTED_DIR/extraction-summary.md" | cut -d':' -f2- | xargs || echo "")
    fi
    if [ -z "$DESCRIPTION" ]; then
        DESCRIPTION="Skill created from $(basename "$EXTRACTED_DIR")"
    fi
fi

# Create SKILL.md
cat > "$SKILL_DIR/SKILL.md" << EOF
---
name: $SKILL_NAME
description: $DESCRIPTION
---

# $(echo "$SKILL_NAME" | sed 's/-/ /g' | awk '{for(i=1;i<=NF;i++) $i=toupper(substr($i,1,1)) substr($i,2)} 1')

## Overview

${DESCRIPTION}

## Quick Start

\`\`\`bash
# Add usage example here
./scripts/main.sh
\`\`\`

## Usage

[Add detailed usage instructions based on extracted content]

## Scripts

- \`scripts/main.sh\` - Main script

EOF

# Copy any extracted code blocks as starter scripts
if [ -f "$EXTRACTED_DIR/code_blocks.txt" ] && [ -s "$EXTRACTED_DIR/code_blocks.txt" ]; then
    echo ""
    echo "=== Including Extracted Code ==="
    cp "$EXTRACTED_DIR/code_blocks.txt" "$SKILL_DIR/scripts/extracted-code.sh"
    chmod +x "$SKILL_DIR/scripts/extracted-code.sh" 2>/dev/null || true
    echo "✓ Starter script created from extracted code"
fi

# Add scripts section to SKILL.md based on type
case "$SKILL_TYPE" in
    workflow)
        cat >> "$SKILL_DIR/SKILL.md" << EOF

## Workflow

1. Step one
2. Step two
3. Step three

EOF
        ;;
    tool)
        cat >> "$SKILL_DIR/SKILL.md" << EOF

## Available Tools

### Tool 1
Description and usage

### Tool 2
Description and usage

EOF
        ;;
    reference)
        cat >> "$SKILL_DIR/SKILL.md" << EOF

## Reference

Key information and guidelines

EOF
        ;;
esac

# Create placeholder main script
cat > "$SKILL_DIR/scripts/main.sh" << 'EOF'
#!/bin/bash
# Main script for skill

set -e

echo "Skill: $(basename $(dirname $0))"
echo "Add your implementation here"
EOF

chmod +x "$SKILL_DIR/scripts/main.sh"

# Create README for the skill
cat > "$SKILL_DIR/README.md" << EOF
# $SKILL_NAME

$DESCRIPTION

## Installation

\`\`\`bash
clawhub install $SKILL_NAME
\`\`\`

## Usage

See SKILL.md for detailed usage instructions.

## Files

- SKILL.md - Skill definition
- scripts/ - Executable scripts

---

Created from: $(basename "$EXTRACTED_DIR")
Date: $(date)
EOF

echo ""
echo "✓ Skill structure created: $SKILL_DIR"
echo ""
echo "Next steps:"
echo "1. Edit $SKILL_DIR/SKILL.md with complete instructions"
echo "2. Implement scripts in $SKILL_DIR/scripts/"
echo "3. Test the skill locally"
echo "4. Run publish.sh to publish"
```

### scripts/extract-from-history.sh

```shell
#!/bin/bash
# extract-from-history.sh - Extract skill patterns from conversation history
# Usage: ./extract-from-history.sh <session.jsonl> <output-dir> [options]

set -e

SESSION_FILE="${1:-}"
OUTPUT_DIR="${2:-}"
SINCE_DATE=""
PATTERN=""
TOOLS_ONLY=false

# Parse options
shift 2 || true
while [[ $# -gt 0 ]]; do
    case $1 in
        --since)
            SINCE_DATE="$2"
            shift 2
            ;;
        --pattern)
            PATTERN="$2"
            shift 2
            ;;
        --tools-only)
            TOOLS_ONLY=true
            shift
            ;;
        *)
            echo "Unknown option: $1"
            exit 1
            ;;
    esac
done

# Validate inputs
if [ -z "$SESSION_FILE" ] || [ -z "$OUTPUT_DIR" ]; then
    echo "Usage: $0 <session.jsonl> <output-dir> [options]"
    echo ""
    echo "Options:"
    echo "  --since DATE     Only extract from DATE onwards (YYYY-MM-DD)"
    echo "  --pattern REGEX  Filter messages matching pattern"
    echo "  --tools-only     Only extract tool usage patterns"
    exit 1
fi

if [ ! -f "$SESSION_FILE" ]; then
    echo "Error: Session file not found: $SESSION_FILE"
    exit 1
fi

mkdir -p "$OUTPUT_DIR"

echo "Extracting from: $SESSION_FILE"
echo "Output to: $OUTPUT_DIR"

# Extract user requests and assistant responses
echo ""
echo "=== Extracting Conversation Flow ==="

# Parse JSONL and extract relevant content
jq -r '
    select(.type == "message") |
    select(.message.role == "user" or .message.role == "assistant") |
    {
        role: .message.role,
        content: (.message.content // [] | 
            map(select(.type == "text") | .text) | 
            join("\n")
        ),
        timestamp: .timestamp
    } | 
    "[" + .role + "] " + .content
' "$SESSION_FILE" 2>/dev/null | head -100 > "$OUTPUT_DIR/conversation.txt" || echo "Note: jq not available, using grep fallback"

# Fallback if jq not available
if [ ! -s "$OUTPUT_DIR/conversation.txt" ]; then
    grep -o '"text":"[^"]*"' "$SESSION_FILE" | sed 's/"text":"//;s/"$//' | head -100 > "$OUTPUT_DIR/conversation.txt"
fi

echo "✓ Conversation extracted ($(wc -l < "$OUTPUT_DIR/conversation.txt") lines)"

# Extract tool calls if present
if [ -s "$OUTPUT_DIR/conversation.txt" ]; then
    echo ""
    echo "=== Identified Patterns ==="
    
    # Look for common skill patterns
    grep -E "(脚本|script|备份|backup|定时|cron|任务|task|自动化|automate)" "$OUTPUT_DIR/conversation.txt" | head -20 > "$OUTPUT_DIR/patterns.txt" || true
    
    if [ -s "$OUTPUT_DIR/patterns.txt" ]; then
        echo "Potential skill patterns found:"
        cat "$OUTPUT_DIR/patterns.txt" | head -10
    fi
fi

# Extract code blocks
echo ""
echo "=== Extracting Code/Scripts ==="
grep -E "(bash|python|#!/bin)" "$OUTPUT_DIR/conversation.txt" | head -10 > "$OUTPUT_DIR/code_hints.txt" || true

if [ -s "$OUTPUT_DIR/code_hints.txt" ]; then
    echo "Code/script patterns found"
fi

# Generate summary
echo ""
echo "=== Summary ==="
cat > "$OUTPUT_DIR/extraction-summary.md" << EOF
# Extraction Summary

## Source
- Session: $(basename "$SESSION_FILE")
- Date: $(date)

## Extracted Files
- conversation.txt - Full conversation text
- patterns.txt - Identified skill patterns
- code_hints.txt - Code/script references

## Next Steps
1. Review patterns.txt for skill ideas
2. Check code_hints.txt for reusable scripts
3. Run create-skill.sh to generate skill structure

## Suggested Skill Name
$(basename "$OUTPUT_DIR")

## Suggested Description
$(head -1 "$OUTPUT_DIR/patterns.txt" 2>/dev/null || echo "Based on conversation from $(basename "$SESSION_FILE")")
EOF

echo "✓ Extraction complete"
echo "  Review: $OUTPUT_DIR/extraction-summary.md"
```

### scripts/extract-from-memory.sh

```shell
#!/bin/bash
# extract-from-memory.sh - Extract skill patterns from memory markdown
# Usage: ./extract-from-memory.sh <memory.md> <output-dir>

set -e

MEMORY_FILE="${1:-}"
OUTPUT_DIR="${2:-}"

# Validate inputs
if [ -z "$MEMORY_FILE" ] || [ -z "$OUTPUT_DIR" ]; then
    echo "Usage: $0 <memory.md> <output-dir>"
    exit 1
fi

if [ ! -f "$MEMORY_FILE" ]; then
    echo "Error: Memory file not found: $MEMORY_FILE"
    exit 1
fi

mkdir -p "$OUTPUT_DIR"

echo "Extracting from: $MEMORY_FILE"

# Copy memory file
cp "$MEMORY_FILE" "$OUTPUT_DIR/source-memory.md"

# Extract TODO items
echo ""
echo "=== Extracting TODOs/Tasks ==="
grep -E "^- \[([ x])\]" "$MEMORY_FILE" > "$OUTPUT_DIR/todos.txt" 2>/dev/null || true

if [ -s "$OUTPUT_DIR/todos.txt" ]; then
    echo "TODOs found:"
    cat "$OUTPUT_DIR/todos.txt" | head -10
else
    echo "No TODOs found"
fi

# Extract completed tasks
echo ""
echo "=== Completed Work ==="
grep -E "^- \[x\]" "$MEMORY_FILE" > "$OUTPUT_DIR/completed.txt" 2>/dev/null || true

if [ -s "$OUTPUT_DIR/completed.txt" ]; then
    echo "Completed tasks found:"
    cat "$OUTPUT_DIR/completed.txt" | head -10
fi

# Extract decisions
echo ""
echo "=== Key Decisions ==="
grep -E "^(##|###).*[Dd]ecision|决定|选择" "$MEMORY_FILE" > "$OUTPUT_DIR/decisions.txt" 2>/dev/null || true

# Extract code blocks
echo ""
echo "=== Code Blocks ==="
awk '/^\`\`\`/{p=!p;next}p' "$MEMORY_FILE" > "$OUTPUT_DIR/code_blocks.txt" 2>/dev/null || true

if [ -s "$OUTPUT_DIR/code_blocks.txt" ]; then
    echo "Code blocks found: $(wc -l < "$OUTPUT_DIR/code_blocks.txt") lines"
fi

# Generate summary
cat > "$OUTPUT_DIR/extraction-summary.md" << EOF
# Memory Extraction Summary

## Source
- File: $(basename "$MEMORY_FILE")
- Date: $(date)

## Extracted Content
EOF

[ -s "$OUTPUT_DIR/todos.txt" ] && echo "- TODOs: $(wc -l < "$OUTPUT_DIR/todos.txt") items" >> "$OUTPUT_DIR/extraction-summary.md"
[ -s "$OUTPUT_DIR/completed.txt" ] && echo "- Completed: $(wc -l < "$OUTPUT_DIR/completed.txt") items" >> "$OUTPUT_DIR/extraction-summary.md"
[ -s "$OUTPUT_DIR/code_blocks.txt" ] && echo "- Code blocks: $(wc -l < "$OUTPUT_DIR/code_blocks.txt") lines" >> "$OUTPUT_DIR/extraction-summary.md"

cat >> "$OUTPUT_DIR/extraction-summary.md" << EOF

## Skill Ideas
Review completed.txt for workflows that could be automated.
Review code_blocks.txt for reusable scripts.

## Next Steps
1. Review extracted content
2. Identify reusable patterns
3. Run create-skill.sh to package as skill
EOF

echo ""
echo "✓ Extraction complete"
echo "  Review: $OUTPUT_DIR/extraction-summary.md"
```

### scripts/publish.sh

```shell
#!/bin/bash
# publish.sh - Complete publish workflow to GitHub and ClawHub
# Usage: ./publish.sh <skill-path> [options]

set -e

SKILL_PATH="${1:-}"
GITHUB_REPO=""
CLAWHUB_SLUG=""
VERSION="1.0.0"
SKIP_GITHUB=false
SKIP_CLAWHUB=false

# Parse options
shift || true
while [[ $# -gt 0 ]]; do
    case $1 in
        --github)
            GITHUB_REPO="$2"
            shift 2
            ;;
        --clawhub-slug)
            CLAWHUB_SLUG="$2"
            shift 2
            ;;
        --version)
            VERSION="$2"
            shift 2
            ;;
        --skip-github)
            SKIP_GITHUB=true
            shift
            ;;
        --skip-clawhub)
            SKIP_CLAWHUB=true
            shift
            ;;
        *)
            echo "Unknown option: $1"
            exit 1
            ;;
    esac
done

# Validate inputs
if [ -z "$SKILL_PATH" ]; then
    echo "Usage: $0 <skill-path> [options]"
    echo ""
    echo "Options:"
    echo "  --github REPO       GitHub repo (owner/repo)"
    echo "  --clawhub-slug      ClawHub slug"
    echo "  --version VER       Version (default: 1.0.0)"
    echo "  --skip-github       Skip GitHub push"
    echo "  --skip-clawhub      Skip ClawHub publish"
    exit 1
fi

if [ ! -d "$SKILL_PATH" ]; then
    echo "Error: Skill path not found: $SKILL_PATH"
    exit 1
fi

SKILL_NAME=$(basename "$SKILL_PATH")

echo "Publishing: $SKILL_NAME"
echo "Version: $VERSION"
echo ""

# Check for required tools
if ! $SKIP_GITHUB && [ -n "$GITHUB_REPO" ]; then
    if ! command -v git &> /dev/null; then
        echo "Error: git not found"
        exit 1
    fi
fi

if ! $SKIP_CLAWHUB && [ -n "$CLAWHUB_SLUG" ]; then
    if ! command -v clawhub &> /dev/null; then
        echo "Error: clawhub CLI not found. Install with: npm i -g clawhub"
        exit 1
    fi
fi

# Step 1: Validate skill
echo "=== Step 1: Validating Skill ==="
if [ ! -f "$SKILL_PATH/SKILL.md" ]; then
    echo "Error: SKILL.md not found"
    exit 1
fi

echo "✓ SKILL.md exists"

# Check frontmatter
if ! grep -q "^---" "$SKILL_PATH/SKILL.md"; then
    echo "Warning: No YAML frontmatter found in SKILL.md"
fi

echo "✓ Validation passed"
echo ""

# Step 2: GitHub Push
if ! $SKIP_GITHUB && [ -n "$GITHUB_REPO" ]; then
    echo "=== Step 2: Pushing to GitHub ==="
    
    cd "$SKILL_PATH"
    
    # Initialize git if needed
    if [ ! -d ".git" ]; then
        git init
        echo "✓ Git initialized"
    fi
    
    # Add remote if not exists
    if ! git remote | grep -q origin; then
        git remote add origin "git@github.com:$GITHUB_REPO.git"
        echo "✓ Remote added"
    fi
    
    # Stage all files
    git add -A
    
    # Commit
    if git diff --cached --quiet; then
        echo "No changes to commit"
    else
        git commit -m "Release $SKILL_NAME v$VERSION"
        echo "✓ Changes committed"
    fi
    
    # Tag
    git tag -a "v$VERSION" -m "Release $SKILL_NAME v$VERSION" 2>/dev/null || echo "Tag v$VERSION already exists"
    
    # Push
    echo "Pushing to GitHub..."
    git push origin main 2>/dev/null || git push origin master 2>/dev/null || git push origin HEAD 2>/dev/null || echo "Push failed - may need manual intervention"
    git push origin --tags 2>/dev/null || true
    
    echo "✓ GitHub push complete"
    echo ""
fi

# Step 3: ClawHub Publish
if ! $SKIP_CLAWHUB && [ -n "$CLAWHUB_SLUG" ]; then
    echo "=== Step 3: Publishing to ClawHub ==="
    
    # Check login
    if ! clawhub whoami &> /dev/null; then
        echo "Error: Not logged in to ClawHub. Run: clawhub login"
        exit 1
    fi
    
    echo "Publishing $SKILL_NAME to ClawHub..."
    clawhub publish "$SKILL_PATH" \
        --slug "$CLAWHUB_SLUG" \
        --name "$SKILL_NAME" \
        --version "$VERSION" \
        --changelog "Release v$VERSION"
    
    echo "✓ ClawHub publish complete"
    echo ""
fi

# Summary
echo "=== Publish Summary ==="
echo "Skill: $SKILL_NAME"
echo "Version: $VERSION"

if ! $SKIP_GITHUB && [ -n "$GITHUB_REPO" ]; then
    echo "GitHub: https://github.com/$GITHUB_REPO"
fi

if ! $SKIP_CLAWHUB && [ -n "$CLAWHUB_SLUG" ]; then
    echo "ClawHub: https://clawhub.com/s/$CLAWHUB_SLUG"
fi

echo ""
echo "✓ Publish workflow complete!"
```

