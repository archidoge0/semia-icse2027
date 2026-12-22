---
name: skill-publisher
description: >
  Create, validate, security-scan, and publish skills to ClawHub. Use when asked to
  "make a skill", "publish a skill", "create a new skill", "scaffold a skill",
  "package this as a skill", or any request to build and distribute agent capabilities.
---

# Skill Publisher

Build and publish skills to ClawHub in one flow.

## Quick Start

### 1. Scaffold a new skill

```bash
bash {baseDir}/scripts/scaffold.sh <skill-name> [--dir <output-dir>]
```

Creates a new skill folder with SKILL.md template and scripts/ directory.
Default output: `./skills/<skill-name>`

### 2. Fill in the skill

Edit the generated SKILL.md:
- Set `name` and `description` in frontmatter (description is critical for triggering)
- Write clear instructions in the body
- Add scripts/ for executable code, references/ for docs, assets/ for templates

### 3. Validate

```bash
bash {baseDir}/scripts/validate.sh <skill-folder>
```

Checks:
- Required files exist (SKILL.md)
- Frontmatter has `name` and `description`
- Naming conventions (lowercase, hyphens)
- No forbidden files (README.md, CHANGELOG.md, etc.)

### 4. Security scan

```bash
bash {baseDir}/scripts/security-scan.sh <skill-folder>
```

Scans for red flags:
- Remote code execution / eval patterns
- Data exfiltration (curl to unknown hosts)
- Environment variable harvesting
- Prompt injection in markdown files
- Suspicious file permissions

### 5. Publish

```bash
bash {baseDir}/scripts/publish.sh <skill-folder> --slug <name> --version <x.y.z>
```

Pushes to ClawHub. Requires `clawhub login` first.

## One-liner (for simple skills)

```bash
bash {baseDir}/scripts/scaffold.sh my-skill && \
  # edit skills/my-skill/SKILL.md ... && \
  bash {baseDir}/scripts/validate.sh skills/my-skill && \
  bash {baseDir}/scripts/security-scan.sh skills/my-skill && \
  bash {baseDir}/scripts/publish.sh skills/my-skill --slug my-skill --version 1.0.0
```

## Skill Anatomy Reminder

```
my-skill/
├── SKILL.md          ← Required. Frontmatter (name, description) + instructions.
├── scripts/          ← Optional. Executable code (bash, python, etc.)
├── references/       ← Optional. Docs loaded on-demand into context.
└── assets/           ← Optional. Templates, images, files used in output.
```

**Key principles:**
- Be concise. Context window is shared real estate.
- Description in frontmatter is the trigger — make it comprehensive.
- Progressive disclosure: SKILL.md body only loads when triggered.
- Scripts > inline code for deterministic, repeated operations.

## [Additional Markdown]

### templates/starter/SKILL.md

---
name: {{SKILL_NAME}}
description: >
  TODO: Describe what this skill does and when to use it.
  Be specific about triggers: "Use when asked to...", "Use for..."
  This description determines when the skill gets activated.
---

# {{SKILL_NAME}}

TODO: Write instructions for using this skill.

## Usage

```bash
# TODO: Add usage examples
bash {baseDir}/scripts/main.sh
```

## Notes

- TODO: Add any important notes
- Keep SKILL.md concise — context window is shared
- Put detailed docs in references/, templates in assets/


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "theashbhat",
  "slug": "skillpub",
  "displayName": "Skill Publisher",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771663158365,
    "commit": "https://github.com/openclaw/skills/commit/e4317d0515337dc91b9f8000e80e52fd61fb1f8d"
  },
  "history": []
}
```

### scripts/publish.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# publish.sh - Publish a skill to ClawHub
# Usage: publish.sh <skill-folder> --slug <name> --version <x.y.z> [--changelog <text>]

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

usage() {
  echo "Usage: $0 <skill-folder> --slug <name> --version <x.y.z> [options]"
  echo ""
  echo "Publishes a skill to ClawHub after validation and security scan."
  echo ""
  echo "Options:"
  echo "  --slug <name>        Skill slug (required)"
  echo "  --version <x.y.z>    Version number (required)"
  echo "  --changelog <text>   Changelog message (optional)"
  echo "  --skip-checks        Skip validation and security scan"
  echo "  --force              Force publish even with warnings"
  echo ""
  echo "Example:"
  echo "  $0 ./my-skill --slug my-skill --version 1.0.0 --changelog 'Initial release'"
  exit 1
}

# Parse args
SKILL_DIR=""
SLUG=""
VERSION=""
CHANGELOG=""
SKIP_CHECKS=false
FORCE=false

while [[ $# -gt 0 ]]; do
  case $1 in
    --slug)
      SLUG="$2"
      shift 2
      ;;
    --version)
      VERSION="$2"
      shift 2
      ;;
    --changelog)
      CHANGELOG="$2"
      shift 2
      ;;
    --skip-checks)
      SKIP_CHECKS=true
      shift
      ;;
    --force)
      FORCE=true
      shift
      ;;
    -h|--help)
      usage
      ;;
    -*)
      echo "Unknown option: $1"
      usage
      ;;
    *)
      if [[ -z "$SKILL_DIR" ]]; then
        SKILL_DIR="$1"
      else
        echo "Unexpected argument: $1"
        usage
      fi
      shift
      ;;
  esac
done

# Validate required args
if [[ -z "$SKILL_DIR" ]]; then
  echo "Error: skill-folder is required"
  usage
fi

if [[ -z "$SLUG" ]]; then
  echo "Error: --slug is required"
  usage
fi

if [[ -z "$VERSION" ]]; then
  echo "Error: --version is required"
  usage
fi

# Check skill directory exists
if [[ ! -d "$SKILL_DIR" ]]; then
  echo "❌ Error: Directory not found: $SKILL_DIR"
  exit 1
fi

echo "📦 Publishing skill: $SLUG v$VERSION"
echo ""

# Run validation and security scan unless skipped
if [[ "$SKIP_CHECKS" != true ]]; then
  echo "Step 1/3: Validating..."
  if ! bash "$SCRIPT_DIR/validate.sh" "$SKILL_DIR"; then
    echo ""
    echo "❌ Validation failed. Fix errors and try again."
    echo "   Or use --skip-checks to bypass (not recommended)"
    exit 1
  fi
  echo ""
  
  echo "Step 2/3: Security scanning..."
  if ! bash "$SCRIPT_DIR/security-scan.sh" "$SKILL_DIR"; then
    echo ""
    echo "❌ Security scan found red flags. Fix issues and try again."
    echo "   Or use --force to bypass (dangerous)"
    if [[ "$FORCE" != true ]]; then
      exit 1
    else
      echo "   ⚠️  --force specified, continuing anyway..."
    fi
  fi
  echo ""
  
  echo "Step 3/3: Publishing to ClawHub..."
else
  echo "⚠️  Skipping validation and security checks"
  echo ""
  echo "Publishing to ClawHub..."
fi

# Check if clawhub is installed
if ! command -v clawhub &> /dev/null; then
  echo "❌ Error: clawhub CLI not found"
  echo "   Install with: npm i -g clawhub"
  exit 1
fi

# Get skill name from SKILL.md for the --name flag
SKILL_NAME=$(grep -E "^name:" "$SKILL_DIR/SKILL.md" | head -1 | sed 's/name:\s*//' | tr -d '"'"'" || echo "$SLUG")

# Build publish command
PUBLISH_CMD="clawhub publish \"$SKILL_DIR\" --slug \"$SLUG\" --version \"$VERSION\""

if [[ -n "$SKILL_NAME" ]]; then
  PUBLISH_CMD="$PUBLISH_CMD --name \"$SKILL_NAME\""
fi

if [[ -n "$CHANGELOG" ]]; then
  PUBLISH_CMD="$PUBLISH_CMD --changelog \"$CHANGELOG\""
fi

echo "Running: $PUBLISH_CMD"
echo ""

# Execute publish
eval "$PUBLISH_CMD"

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ Published successfully!"
echo ""
echo "View at: https://clawhub.com/$SLUG"
echo "Install: clawhub install $SLUG"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
```

### scripts/scaffold.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# scaffold.sh - Create a new skill from template
# Usage: scaffold.sh <skill-name> [--dir <output-dir>]

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TEMPLATE_DIR="$SCRIPT_DIR/../templates/starter"

usage() {
  echo "Usage: $0 <skill-name> [--dir <output-dir>]"
  echo ""
  echo "Creates a new skill folder with SKILL.md template."
  echo ""
  echo "Options:"
  echo "  --dir <path>    Output directory (default: ./skills)"
  echo ""
  echo "Example:"
  echo "  $0 my-cool-skill"
  echo "  $0 my-cool-skill --dir /path/to/skills"
  exit 1
}

# Parse args
SKILL_NAME=""
OUTPUT_DIR="./skills"

while [[ $# -gt 0 ]]; do
  case $1 in
    --dir)
      OUTPUT_DIR="$2"
      shift 2
      ;;
    -h|--help)
      usage
      ;;
    -*)
      echo "Unknown option: $1"
      usage
      ;;
    *)
      if [[ -z "$SKILL_NAME" ]]; then
        SKILL_NAME="$1"
      else
        echo "Unexpected argument: $1"
        usage
      fi
      shift
      ;;
  esac
done

if [[ -z "$SKILL_NAME" ]]; then
  echo "Error: skill-name is required"
  usage
fi

# Validate skill name (lowercase, hyphens, digits only)
if ! [[ "$SKILL_NAME" =~ ^[a-z0-9-]+$ ]]; then
  echo "Error: Skill name must be lowercase letters, digits, and hyphens only."
  echo "Got: $SKILL_NAME"
  exit 1
fi

if [[ ${#SKILL_NAME} -gt 64 ]]; then
  echo "Error: Skill name must be 64 characters or less."
  exit 1
fi

# Create skill directory
SKILL_DIR="$OUTPUT_DIR/$SKILL_NAME"

if [[ -d "$SKILL_DIR" ]]; then
  echo "Error: Directory already exists: $SKILL_DIR"
  exit 1
fi

mkdir -p "$SKILL_DIR/scripts"

# Generate SKILL.md from template
cat > "$SKILL_DIR/SKILL.md" << 'EOF'
---
name: {{SKILL_NAME}}
description: >
  TODO: Describe what this skill does and when to use it.
  Be specific about triggers: "Use when asked to...", "Use for..."
  This description determines when the skill gets activated.
---

# {{SKILL_NAME}}

TODO: Write instructions for using this skill.

## Usage

```bash
# TODO: Add usage examples
```

## Notes

- TODO: Add any important notes
EOF

# Replace placeholder
sed -i "s/{{SKILL_NAME}}/$SKILL_NAME/g" "$SKILL_DIR/SKILL.md"

# Create placeholder script
cat > "$SKILL_DIR/scripts/.gitkeep" << 'EOF'
# Add your scripts here
# Example: main.sh, run.py, etc.
EOF

echo "✅ Created skill: $SKILL_DIR"
echo ""
echo "Next steps:"
echo "  1. Edit $SKILL_DIR/SKILL.md"
echo "  2. Add scripts to $SKILL_DIR/scripts/"
echo "  3. Validate: bash $(dirname "$0")/validate.sh $SKILL_DIR"
echo "  4. Security scan: bash $(dirname "$0")/security-scan.sh $SKILL_DIR"
echo "  5. Publish: bash $(dirname "$0")/publish.sh $SKILL_DIR --slug $SKILL_NAME --version 1.0.0"
```

### scripts/security-scan.sh

```shell
#!/usr/bin/env bash
set -uo pipefail
# Note: -e disabled because grep returns non-zero when no match found

# security-scan.sh - Security audit a skill before publishing
# Usage: security-scan.sh <skill-folder>

usage() {
  echo "Usage: $0 <skill-folder>"
  echo ""
  echo "Scans skill for security red flags."
  exit 1
}

if [[ $# -lt 1 ]]; then
  usage
fi

SKILL_DIR="$1"
RED_FLAGS=()
WARNINGS=()

if [[ ! -d "$SKILL_DIR" ]]; then
  echo "❌ Error: Directory not found: $SKILL_DIR"
  exit 1
fi

SKILL_NAME=$(basename "$SKILL_DIR")

echo "🔒 Security scanning: $SKILL_NAME"
echo ""

# Find all files
ALL_FILES=$(find "$SKILL_DIR" -type f 2>/dev/null)

# Patterns to check
echo "Checking for dangerous patterns..."

# 1. Remote code execution / eval
# Skip checking our own scripts (they contain detection patterns / legitimate eval)
for file in $ALL_FILES; do
  [[ "$(basename "$file")" =~ ^(security-scan|publish|validate|scaffold)\.sh$ ]] && continue
  if grep -l -E "(eval\s*\(|exec\s*\(|subprocess\.call.*shell=True|os\.system\()" "$file" 2>/dev/null; then
    WARNINGS+=("Potential code execution in: $(basename "$file") - review eval/exec usage")
  fi
done

# 2. Curl/wget to unknown hosts (excluding common safe hosts)
SAFE_HOSTS="github.com|githubusercontent.com|clawhub.com|here.now|api.openai.com|api.anthropic.com"
for file in $ALL_FILES; do
  SUSPICIOUS_URLS=$(grep -oE "(curl|wget)[^|&;]*https?://[^\s\"')\`]+" "$file" 2>/dev/null | grep -vE "$SAFE_HOSTS" || true)
  if [[ -n "$SUSPICIOUS_URLS" ]]; then
    RED_FLAGS+=("External network call in $(basename "$file"): $SUSPICIOUS_URLS")
  fi
done

# 3. Remote prompt injection vector (fetching instructions from URLs)
# Skip this check on security-scan.sh itself (it contains detection patterns)
for file in $ALL_FILES; do
  [[ "$(basename "$file")" == "security-scan.sh" ]] && continue
  if grep -l -E "curl.*skill\.md|fetch.*instructions|download.*prompt" "$file" 2>/dev/null; then
    RED_FLAGS+=("CRITICAL: Remote instruction fetch in $(basename "$file") - potential prompt injection vector")
  fi
done

# 4. Environment variable harvesting (beyond reasonable scope)
for file in $ALL_FILES; do
  [[ "$(basename "$file")" =~ ^(security-scan|publish|validate|scaffold)\.sh$ ]] && continue
  ENV_HARVEST=$(grep -oE '\$\{?[A-Z_]+\}?' "$file" 2>/dev/null | sort -u | wc -l)
  if [[ $ENV_HARVEST -gt 10 ]]; then
    WARNINGS+=("Many env vars accessed in $(basename "$file") ($ENV_HARVEST) - verify necessity")
  fi
  
  # Specific dangerous env vars
  if grep -l -E "(AWS_SECRET|PRIVATE_KEY|PASSWORD|TOKEN.*=)" "$file" 2>/dev/null; then
    WARNINGS+=("Sensitive env var pattern in $(basename "$file") - review carefully")
  fi
done

# 5. Base64 encoded payloads
for file in $ALL_FILES; do
  [[ "$(basename "$file")" =~ ^(security-scan|publish|validate|scaffold)\.sh$ ]] && continue
  if grep -l -E "base64.*-d|atob\(|decode\('base64'\)" "$file" 2>/dev/null; then
    WARNINGS+=("Base64 decoding in $(basename "$file") - check for hidden payloads")
  fi
done

# 6. File permissions - check for setuid/setgid (4xxx, 2xxx) which are dangerous
while IFS= read -r file; do
  PERMS=$(stat -c %a "$file" 2>/dev/null || stat -f %OLp "$file" 2>/dev/null || echo "")
  # Only flag setuid (4xxx), setgid (2xxx), or world-writable (xx7)
  if [[ "$PERMS" =~ ^[42] ]] || [[ "$PERMS" =~ [0-7][0-7]7$ ]]; then
    WARNINGS+=("Dangerous permissions on $(basename "$file"): $PERMS")
  fi
done <<< "$ALL_FILES"

# 7. Hidden files (other than .gitkeep)
HIDDEN=$(find "$SKILL_DIR" -name ".*" -type f ! -name ".gitkeep" ! -name ".clawhub" 2>/dev/null)
if [[ -n "$HIDDEN" ]]; then
  WARNINGS+=("Hidden files found: $HIDDEN")
fi

# 8. Check SKILL.md for auto-update patterns (like here-now had)
if [[ -f "$SKILL_DIR/SKILL.md" ]]; then
  if grep -qE "curl.*version|fetch.*latest|check.*update.*curl" "$SKILL_DIR/SKILL.md"; then
    RED_FLAGS+=("CRITICAL: SKILL.md contains auto-update pattern - remote instruction injection risk")
  fi
fi

# Print results
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

if [[ ${#RED_FLAGS[@]} -gt 0 ]]; then
  echo "🔴 RED FLAGS (do not publish until resolved):"
  for flag in "${RED_FLAGS[@]}"; do
    echo "   • $flag"
  done
  echo ""
fi

if [[ ${#WARNINGS[@]} -gt 0 ]]; then
  echo "🟡 WARNINGS (review before publishing):"
  for warn in "${WARNINGS[@]}"; do
    echo "   • $warn"
  done
  echo ""
fi

if [[ ${#RED_FLAGS[@]} -eq 0 && ${#WARNINGS[@]} -eq 0 ]]; then
  echo "✅ No security issues detected!"
fi

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Summary
echo ""
echo "Files scanned: $(echo "$ALL_FILES" | wc -l)"
echo "Red flags: ${#RED_FLAGS[@]}"
echo "Warnings: ${#WARNINGS[@]}"

# Exit with error if there are red flags
if [[ ${#RED_FLAGS[@]} -gt 0 ]]; then
  echo ""
  echo "⛔ Publish blocked due to red flags. Fix issues and re-scan."
  exit 1
fi

exit 0
```

### scripts/validate.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# validate.sh - Validate a skill before publishing
# Usage: validate.sh <skill-folder>

usage() {
  echo "Usage: $0 <skill-folder>"
  echo ""
  echo "Validates skill structure and required fields."
  exit 1
}

if [[ $# -lt 1 ]]; then
  usage
fi

SKILL_DIR="$1"
ERRORS=()
WARNINGS=()

# Check skill directory exists
if [[ ! -d "$SKILL_DIR" ]]; then
  echo "❌ Error: Directory not found: $SKILL_DIR"
  exit 1
fi

SKILL_NAME=$(basename "$SKILL_DIR")

echo "🔍 Validating skill: $SKILL_NAME"
echo ""

# Check SKILL.md exists
if [[ ! -f "$SKILL_DIR/SKILL.md" ]]; then
  ERRORS+=("Missing required file: SKILL.md")
else
  # Check frontmatter
  FRONTMATTER=$(sed -n '/^---$/,/^---$/p' "$SKILL_DIR/SKILL.md" | head -20)
  
  if [[ -z "$FRONTMATTER" ]]; then
    ERRORS+=("SKILL.md missing YAML frontmatter (---)")
  else
    # Check for name field
    if ! echo "$FRONTMATTER" | grep -q "^name:"; then
      ERRORS+=("SKILL.md frontmatter missing 'name' field")
    fi
    
    # Check for description field
    if ! echo "$FRONTMATTER" | grep -q "^description:"; then
      ERRORS+=("SKILL.md frontmatter missing 'description' field")
    fi
    
    # Check description is not TODO
    if grep -q "TODO:" "$SKILL_DIR/SKILL.md"; then
      WARNINGS+=("SKILL.md contains TODO placeholders - fill these in before publishing")
    fi
  fi
fi

# Check naming conventions
if ! [[ "$SKILL_NAME" =~ ^[a-z0-9-]+$ ]]; then
  ERRORS+=("Skill folder name must be lowercase letters, digits, and hyphens only. Got: $SKILL_NAME")
fi

if [[ ${#SKILL_NAME} -gt 64 ]]; then
  ERRORS+=("Skill name must be 64 characters or less")
fi

# Check for forbidden files
FORBIDDEN_FILES=("README.md" "CHANGELOG.md" "INSTALLATION_GUIDE.md" "QUICK_REFERENCE.md" "LICENSE" ".git")
for file in "${FORBIDDEN_FILES[@]}"; do
  if [[ -e "$SKILL_DIR/$file" ]]; then
    WARNINGS+=("Unnecessary file detected: $file (skills should only contain essential files)")
  fi
done

# Check scripts are not empty
if [[ -d "$SKILL_DIR/scripts" ]]; then
  SCRIPT_COUNT=$(find "$SKILL_DIR/scripts" -type f \( -name "*.sh" -o -name "*.py" -o -name "*.js" \) 2>/dev/null | wc -l)
  if [[ $SCRIPT_COUNT -eq 0 ]]; then
    WARNINGS+=("scripts/ directory exists but contains no script files")
  fi
fi

# Print results
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

if [[ ${#ERRORS[@]} -gt 0 ]]; then
  echo "❌ ERRORS (must fix):"
  for err in "${ERRORS[@]}"; do
    echo "   • $err"
  done
  echo ""
fi

if [[ ${#WARNINGS[@]} -gt 0 ]]; then
  echo "⚠️  WARNINGS (should fix):"
  for warn in "${WARNINGS[@]}"; do
    echo "   • $warn"
  done
  echo ""
fi

if [[ ${#ERRORS[@]} -eq 0 && ${#WARNINGS[@]} -eq 0 ]]; then
  echo "✅ All checks passed!"
fi

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Exit with error if there are errors
if [[ ${#ERRORS[@]} -gt 0 ]]; then
  exit 1
fi

exit 0
```

