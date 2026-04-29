---
name: skill-deps
description: Track and manage dependencies between OpenClaw skills. Scan skills for dependencies, visualize skill trees, detect circular dependencies, and manage skill versioning. Use when analyzing skill relationships, checking which skills depend on others, or managing skill installations.
---

# Skill Dependencies

Manage dependencies between OpenClaw skills — like npm for skills.

## Version Constraints

Supports semver-style version constraints:

```yaml
depends:
  - weather@>=1.0.0      # Version 1.0.0 or higher
  - calendar@^2.0.0      # Compatible with 2.x.x
  - browser@~1.2.0       # Approximately 1.2.x
  - coding-agent@*       # Any version
  - github@1.5.0         # Exact version
```

## Conflict Detection

Declare skills that cannot coexist:

```yaml
conflicts:
  - old-weather          # Cannot use with old-weather
  - legacy-calendar
```

## Concepts

### Declaring Dependencies

In a skill's `SKILL.md` frontmatter:
```yaml
---
name: my-skill
description: Does something cool
depends:
  - weather          # Requires weather skill
  - coding-agent     # Requires coding-agent skill
optional:
  - github           # Enhanced if github skill present
---
```

### Dependency Types

- **depends** — Required skills (fail if missing)
- **optional** — Enhanced functionality if present
- **conflicts** — Cannot be used with these skills

## Commands

### Scan Skills
```bash
# Scan all installed skills for dependencies
./scripts/scan-skills.sh

# Scan specific skill
./scripts/scan-skills.sh weather
```

### Dependency Tree
```bash
# Show full dependency tree
./scripts/skill-tree.sh my-skill

# Output:
# my-skill
# ├── weather (required)
# │   └── (no dependencies)
# └── coding-agent (required)
#     └── github (optional)
```

### Check Missing
```bash
# Find skills with unmet dependencies
./scripts/check-deps.sh
```

## Registry Format

Skills can declare their metadata in `skill.json`:
```json
{
  "name": "my-skill",
  "version": "1.0.0",
  "depends": {
    "weather": ">=1.0.0",
    "coding-agent": "*"
  },
  "optional": {
    "github": ">=2.0.0"
  }
}
```

## Skill Locations

Scans these directories:
1. `/usr/lib/node_modules/openclaw/skills/` — Built-in skills
2. `~/.openclaw/workspace/skills/` — User skills
3. `./skills/` — Project-local skills

## ClawHub Registry Integration

Install skills from clawhub.com:

```bash
# Install a skill (auto-resolves dependencies)
./scripts/skill-install.sh weather

# Install with specific version
./scripts/skill-install.sh weather@1.2.0

# Search for skills
./scripts/skill-search.sh "calendar"

# List installed vs available
./scripts/skill-list.sh --outdated
```

## Auto-Resolution

When installing a skill with dependencies:
```
$ ./scripts/skill-install.sh travel-planner

📦 Resolving dependencies for travel-planner@1.0.0...
  ├── weather@>=1.0.0 → weather@1.2.3 ✅
  ├── calendar@^2.0 → calendar@2.1.0 ✅
  └── browser (optional) → browser@3.0.0 ✅

🔍 Checking conflicts...
  └── No conflicts found ✅

📥 Installing 4 skills...
  ✅ weather@1.2.3
  ✅ calendar@2.1.0
  ✅ browser@3.0.0
  ✅ travel-planner@1.0.0

Done! Installed 4 skills.
```

## Commands Summary

| Command | Description |
|---------|-------------|
| `scan-skills.sh` | List all skills with their deps |
| `skill-tree.sh <name>` | Show dependency tree |
| `check-deps.sh` | Find missing dependencies |
| `skill-install.sh <name>` | Install from ClawHub |
| `skill-search.sh <query>` | Search registry |
| `check-conflicts.sh` | Detect conflicts |

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "myrodar",
  "slug": "skill-deps",
  "displayName": "Skill Dependencies",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770410607961,
    "commit": "https://github.com/openclaw/skills/commit/b3bf1b09a6d965dc3cdda12baaa269ca43e7893e"
  },
  "history": []
}
```

### scripts/check-conflicts.sh

```shell
#!/bin/bash
# Check for conflicting skills

set -e

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m'

# Skill locations
BUILTIN_SKILLS="/usr/lib/node_modules/openclaw/skills"
USER_SKILLS="$HOME/.openclaw/workspace/skills"
LOCAL_SKILLS="./skills"

# Collect all installed skills
declare -A ALL_SKILLS
declare -A SKILL_CONFLICTS

echo -e "\n${GREEN}🔍 Checking for Skill Conflicts${NC}\n"

# Find all skills
for skills_dir in "$BUILTIN_SKILLS" "$USER_SKILLS" "$LOCAL_SKILLS"; do
    if [[ -d "$skills_dir" ]]; then
        for skill in "$skills_dir"/*/; do
            if [[ -d "$skill" && -f "$skill/SKILL.md" ]]; then
                name=$(basename "$skill")
                ALL_SKILLS[$name]="$skill"
            fi
        done
    fi
done

echo -e "${CYAN}📊 Scanning ${#ALL_SKILLS[@]} installed skills...${NC}\n"

# Extract conflicts from each skill
get_conflicts() {
    local skill_md="$1"
    sed -n '/^---$/,/^---$/p' "$skill_md" 2>/dev/null | \
        awk '/^conflicts:$/,/^[a-z]/' | grep "^  - " | sed 's/^  - //' | tr -d '"'
}

# Check each skill for conflicts
CONFLICT_COUNT=0

for skill_name in "${!ALL_SKILLS[@]}"; do
    skill_dir="${ALL_SKILLS[$skill_name]}"
    skill_md="$skill_dir/SKILL.md"
    
    conflicts=$(get_conflicts "$skill_md")
    
    while IFS= read -r conflict; do
        if [[ -n "$conflict" && -n "${ALL_SKILLS[$conflict]}" ]]; then
            echo -e "${RED}❌ Conflict detected!${NC}"
            echo -e "   ${YELLOW}$skill_name${NC} conflicts with ${YELLOW}$conflict${NC}"
            echo -e "   Both are installed - this may cause issues.\n"
            CONFLICT_COUNT=$((CONFLICT_COUNT + 1))
        fi
    done <<< "$conflicts"
done

if [[ $CONFLICT_COUNT -eq 0 ]]; then
    echo -e "${GREEN}✅ No conflicts found!${NC}\n"
else
    echo -e "${RED}Found $CONFLICT_COUNT conflict(s).${NC}"
    echo -e "Consider removing one of the conflicting skills.\n"
fi
```

### scripts/check-deps.sh

```shell
#!/bin/bash
# Check for missing skill dependencies

set -e

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m'

# Skill locations
BUILTIN_SKILLS="/usr/lib/node_modules/openclaw/skills"
USER_SKILLS="$HOME/.openclaw/workspace/skills"
LOCAL_SKILLS="./skills"

# Collect all skill names
declare -A ALL_SKILLS
declare -A MISSING_DEPS

# Find all skills
for skills_dir in "$BUILTIN_SKILLS" "$USER_SKILLS" "$LOCAL_SKILLS"; do
    if [[ -d "$skills_dir" ]]; then
        for skill in "$skills_dir"/*/; do
            if [[ -d "$skill" && -f "$skill/SKILL.md" ]]; then
                name=$(basename "$skill")
                ALL_SKILLS[$name]=1
            fi
        done
    fi
done

# Check each skill's dependencies
check_skill() {
    local skill_dir="$1"
    local skill_name=$(basename "$skill_dir")
    local skill_md="$skill_dir/SKILL.md"
    
    if [[ ! -f "$skill_md" ]]; then
        return
    fi
    
    # Extract depends from frontmatter
    local deps=$(sed -n '/^---$/,/^---$/p' "$skill_md" 2>/dev/null | \
        awk '/^depends:$/,/^[a-z]/' | grep "^  - " | sed 's/^  - //' | tr -d '"')
    
    local missing=""
    while IFS= read -r dep; do
        if [[ -n "$dep" && -z "${ALL_SKILLS[$dep]}" ]]; then
            missing="$missing $dep"
        fi
    done <<< "$deps"
    
    if [[ -n "$missing" ]]; then
        MISSING_DEPS[$skill_name]="$missing"
    fi
}

# Main
echo -e "\n${GREEN}🔍 Checking Skill Dependencies${NC}\n"

echo -e "${CYAN}📊 Found ${#ALL_SKILLS[@]} installed skills${NC}\n"

# Check all skills
for skills_dir in "$BUILTIN_SKILLS" "$USER_SKILLS" "$LOCAL_SKILLS"; do
    if [[ -d "$skills_dir" ]]; then
        for skill in "$skills_dir"/*/; do
            if [[ -d "$skill" ]]; then
                check_skill "$skill"
            fi
        done
    fi
done

# Report
if [[ ${#MISSING_DEPS[@]} -eq 0 ]]; then
    echo -e "${GREEN}✅ All dependencies satisfied!${NC}\n"
else
    echo -e "${RED}❌ Skills with missing dependencies:${NC}\n"
    for skill in "${!MISSING_DEPS[@]}"; do
        echo -e "${YELLOW}$skill${NC}"
        echo -e "   Missing:${MISSING_DEPS[$skill]}"
        echo ""
    done
fi
```

### scripts/scan-skills.sh

```shell
#!/bin/bash
# Scan OpenClaw skills and extract dependency information

set -e

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m'

# Skill locations
BUILTIN_SKILLS="/usr/lib/node_modules/openclaw/skills"
USER_SKILLS="$HOME/.openclaw/workspace/skills"
LOCAL_SKILLS="./skills"

FILTER_SKILL="${1:-}"

# Extract frontmatter from SKILL.md
extract_frontmatter() {
    local file="$1"
    sed -n '/^---$/,/^---$/p' "$file" 2>/dev/null | sed '1d;$d'
}

# Get field from YAML frontmatter
get_yaml_field() {
    local yaml="$1"
    local field="$2"
    echo "$yaml" | grep "^$field:" | sed "s/^$field: *//" | tr -d '"'
}

# Get list field from YAML (handles both inline and multi-line)
get_yaml_list() {
    local yaml="$1"
    local field="$2"
    
    # Try inline format: depends: [a, b, c]
    local inline=$(echo "$yaml" | grep "^$field:" | sed "s/^$field: *\[//" | sed "s/\]//" | tr ',' '\n' | tr -d ' "')
    if [[ -n "$inline" ]]; then
        echo "$inline"
        return
    fi
    
    # Try multi-line format
    echo "$yaml" | awk "/^$field:$/,/^[a-z]/" | grep "^  - " | sed 's/^  - //' | tr -d '"'
}

# Scan a skill directory
scan_skill() {
    local skill_dir="$1"
    local skill_name=$(basename "$skill_dir")
    local skill_md="$skill_dir/SKILL.md"
    local skill_json="$skill_dir/skill.json"
    
    if [[ -n "$FILTER_SKILL" && "$skill_name" != "$FILTER_SKILL" ]]; then
        return
    fi
    
    if [[ ! -f "$skill_md" ]]; then
        return
    fi
    
    echo -e "${CYAN}📦 $skill_name${NC}"
    
    # Get frontmatter
    local fm=$(extract_frontmatter "$skill_md")
    local desc=$(get_yaml_field "$fm" "description")
    
    # Truncate description
    if [[ ${#desc} -gt 60 ]]; then
        desc="${desc:0:57}..."
    fi
    echo -e "   ${BLUE}$desc${NC}"
    
    # Check for dependencies in frontmatter
    local depends=$(get_yaml_list "$fm" "depends")
    local optional=$(get_yaml_list "$fm" "optional")
    
    # Also check skill.json if exists
    if [[ -f "$skill_json" ]]; then
        local json_deps=$(jq -r '.depends // {} | keys[]' "$skill_json" 2>/dev/null)
        local json_opt=$(jq -r '.optional // {} | keys[]' "$skill_json" 2>/dev/null)
        depends="$depends"$'\n'"$json_deps"
        optional="$optional"$'\n'"$json_opt"
    fi
    
    # Clean and dedupe
    depends=$(echo "$depends" | sort -u | grep -v '^$' || true)
    optional=$(echo "$optional" | sort -u | grep -v '^$' || true)
    
    if [[ -n "$depends" ]]; then
        echo -e "   ${GREEN}Depends:${NC}"
        echo "$depends" | while read -r dep; do
            [[ -n "$dep" ]] && echo -e "      └── $dep"
        done
    fi
    
    if [[ -n "$optional" ]]; then
        echo -e "   ${YELLOW}Optional:${NC}"
        echo "$optional" | while read -r opt; do
            [[ -n "$opt" ]] && echo -e "      └── $opt"
        done
    fi
    
    if [[ -z "$depends" && -z "$optional" ]]; then
        echo -e "   ${GREEN}No dependencies${NC}"
    fi
    
    echo ""
}

# Main
echo -e "\n${GREEN}🔍 Scanning OpenClaw Skills${NC}\n"

# Scan all skill directories
for skills_dir in "$BUILTIN_SKILLS" "$USER_SKILLS" "$LOCAL_SKILLS"; do
    if [[ -d "$skills_dir" ]]; then
        if [[ -z "$FILTER_SKILL" ]]; then
            echo -e "${YELLOW}📁 $skills_dir${NC}\n"
        fi
        
        for skill in "$skills_dir"/*/; do
            if [[ -d "$skill" ]]; then
                scan_skill "$skill"
            fi
        done
    fi
done

echo -e "${GREEN}✅ Scan complete${NC}\n"
```

### scripts/skill-install.sh

```shell
#!/bin/bash
# Install skill from ClawHub with dependency resolution

set -e

SKILL_SPEC="${1:-}"

if [[ -z "$SKILL_SPEC" ]]; then
    echo "Usage: skill-install.sh <skill-name>[@version]"
    echo "Example: skill-install.sh weather"
    echo "Example: skill-install.sh weather@1.2.0"
    exit 1
fi

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m'

# Parse skill@version
SKILL_NAME="${SKILL_SPEC%%@*}"
SKILL_VERSION="${SKILL_SPEC#*@}"
[[ "$SKILL_VERSION" == "$SKILL_NAME" ]] && SKILL_VERSION="latest"

# Skill locations
USER_SKILLS="$HOME/.openclaw/workspace/skills"
CLAWHUB_API="https://clawhub.com/api"

# Check if clawhub CLI is available
if ! command -v clawhub &> /dev/null; then
    # Try openclaw skill command
    if command -v openclaw &> /dev/null; then
        USE_OPENCLAW=1
    else
        echo -e "${YELLOW}⚠️  ClawHub CLI not found. Using direct download...${NC}"
        USE_DIRECT=1
    fi
fi

echo -e "\n${GREEN}📦 Installing $SKILL_NAME${NC}"
[[ "$SKILL_VERSION" != "latest" ]] && echo -e "   Version: $SKILL_VERSION"
echo ""

# Function to get skill metadata from ClawHub
get_skill_info() {
    local name="$1"
    # Try ClawHub API
    curl -s "$CLAWHUB_API/skills/$name" 2>/dev/null || echo "{}"
}

# Function to extract dependencies from skill info
get_dependencies() {
    local info="$1"
    echo "$info" | jq -r '.depends // {} | to_entries[] | "\(.key)@\(.value)"' 2>/dev/null
}

# Function to check if skill is installed
is_installed() {
    local name="$1"
    [[ -d "$USER_SKILLS/$name" ]] || [[ -d "/usr/lib/node_modules/openclaw/skills/$name" ]]
}

# Resolve dependencies recursively
declare -A TO_INSTALL
declare -A RESOLVED

resolve_deps() {
    local name="$1"
    local version="$2"
    
    [[ -n "${RESOLVED[$name]}" ]] && return
    RESOLVED[$name]=1
    
    echo -e "   ${CYAN}├── Resolving $name...${NC}"
    
    local info=$(get_skill_info "$name")
    local deps=$(get_dependencies "$info")
    
    TO_INSTALL[$name]="$version"
    
    while IFS= read -r dep; do
        if [[ -n "$dep" ]]; then
            local dep_name="${dep%%@*}"
            local dep_version="${dep#*@}"
            
            if ! is_installed "$dep_name"; then
                resolve_deps "$dep_name" "$dep_version"
            else
                echo -e "   ${GREEN}│   └── $dep_name (already installed)${NC}"
            fi
        fi
    done <<< "$deps"
}

echo -e "${BLUE}🔍 Resolving dependencies...${NC}"
resolve_deps "$SKILL_NAME" "$SKILL_VERSION"

# Check for conflicts
echo -e "\n${BLUE}🔍 Checking conflicts...${NC}"
CONFLICTS_FOUND=0

for skill in "${!TO_INSTALL[@]}"; do
    local info=$(get_skill_info "$skill")
    local conflicts=$(echo "$info" | jq -r '.conflicts // [] | .[]' 2>/dev/null)
    
    while IFS= read -r conflict; do
        if [[ -n "$conflict" ]] && is_installed "$conflict"; then
            echo -e "   ${RED}❌ $skill conflicts with $conflict (installed)${NC}"
            CONFLICTS_FOUND=1
        fi
    done <<< "$conflicts"
done

if [[ $CONFLICTS_FOUND -eq 1 ]]; then
    echo -e "\n${RED}Cannot install due to conflicts. Remove conflicting skills first.${NC}\n"
    exit 1
fi
echo -e "   ${GREEN}└── No conflicts found ✅${NC}"

# Install skills
echo -e "\n${BLUE}📥 Installing ${#TO_INSTALL[@]} skill(s)...${NC}"

for skill in "${!TO_INSTALL[@]}"; do
    version="${TO_INSTALL[$skill]}"
    
    if [[ -n "$USE_OPENCLAW" ]]; then
        openclaw skill install "$skill" --yes 2>/dev/null && \
            echo -e "   ${GREEN}✅ $skill${NC}" || \
            echo -e "   ${YELLOW}⚠️  $skill (may need manual install)${NC}"
    elif command -v clawhub &> /dev/null; then
        clawhub install "$skill" 2>/dev/null && \
            echo -e "   ${GREEN}✅ $skill${NC}" || \
            echo -e "   ${YELLOW}⚠️  $skill (may need manual install)${NC}"
    else
        # Direct install attempt
        echo -e "   ${YELLOW}⚠️  $skill (manual install required)${NC}"
        echo -e "      Run: openclaw skill install $skill"
    fi
done

echo -e "\n${GREEN}✅ Done!${NC}\n"
```

### scripts/skill-search.sh

```shell
#!/bin/bash
# Search for skills on ClawHub

set -e

QUERY="${1:-}"

if [[ -z "$QUERY" ]]; then
    echo "Usage: skill-search.sh <query>"
    echo "Example: skill-search.sh weather"
    exit 1
fi

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m'

echo -e "\n${GREEN}🔍 Searching ClawHub for '$QUERY'...${NC}\n"

# Check if clawhub CLI is available
if command -v clawhub &> /dev/null; then
    clawhub search "$QUERY"
elif command -v openclaw &> /dev/null; then
    openclaw skill search "$QUERY" 2>/dev/null || {
        echo -e "${YELLOW}⚠️  Could not search ClawHub.${NC}"
        echo -e "Try: https://clawhub.com/search?q=$QUERY"
    }
else
    echo -e "${YELLOW}⚠️  ClawHub CLI not available.${NC}"
    echo -e "Search online: ${CYAN}https://clawhub.com/search?q=$QUERY${NC}"
    echo ""
    
    # Also search locally installed skills
    echo -e "${BLUE}📁 Searching locally installed skills...${NC}\n"
    
    for skills_dir in "/usr/lib/node_modules/openclaw/skills" "$HOME/.openclaw/workspace/skills"; do
        if [[ -d "$skills_dir" ]]; then
            for skill in "$skills_dir"/*/; do
                if [[ -d "$skill" ]]; then
                    name=$(basename "$skill")
                    if [[ "$name" == *"$QUERY"* ]]; then
                        desc=""
                        if [[ -f "$skill/SKILL.md" ]]; then
                            desc=$(sed -n '/^description:/p' "$skill/SKILL.md" | head -1 | sed 's/description: *//' | cut -c1-60)
                        fi
                        echo -e "${CYAN}📦 $name${NC}"
                        [[ -n "$desc" ]] && echo -e "   $desc"
                        echo ""
                    fi
                fi
            done
        fi
    done
fi
```

### scripts/skill-tree.sh

```shell
#!/bin/bash
# Display dependency tree for a skill

set -e

SKILL_NAME="${1:-}"

if [[ -z "$SKILL_NAME" ]]; then
    echo "Usage: skill-tree.sh <skill-name>"
    echo "Example: skill-tree.sh weather"
    exit 1
fi

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m'

# Skill locations
BUILTIN_SKILLS="/usr/lib/node_modules/openclaw/skills"
USER_SKILLS="$HOME/.openclaw/workspace/skills"
LOCAL_SKILLS="./skills"

# Track visited to prevent infinite loops
declare -A VISITED

# Find skill directory
find_skill() {
    local name="$1"
    for dir in "$BUILTIN_SKILLS" "$USER_SKILLS" "$LOCAL_SKILLS"; do
        if [[ -d "$dir/$name" ]]; then
            echo "$dir/$name"
            return
        fi
    done
}

# Extract dependencies from skill
get_deps() {
    local skill_dir="$1"
    local skill_md="$skill_dir/SKILL.md"
    
    if [[ ! -f "$skill_md" ]]; then
        return
    fi
    
    # Extract frontmatter and get depends field
    sed -n '/^---$/,/^---$/p' "$skill_md" 2>/dev/null | \
        awk '/^depends:$/,/^[a-z]/' | grep "^  - " | sed 's/^  - //' | tr -d '"'
}

# Get optional dependencies
get_optional() {
    local skill_dir="$1"
    local skill_md="$skill_dir/SKILL.md"
    
    if [[ ! -f "$skill_md" ]]; then
        return
    fi
    
    sed -n '/^---$/,/^---$/p' "$skill_md" 2>/dev/null | \
        awk '/^optional:$/,/^[a-z]/' | grep "^  - " | sed 's/^  - //' | tr -d '"'
}

# Print tree recursively
print_tree() {
    local name="$1"
    local prefix="$2"
    local is_last="$3"
    local dep_type="${4:-required}"
    
    # Check for circular dependency
    if [[ -n "${VISITED[$name]}" ]]; then
        echo -e "${prefix}${YELLOW}⚠️  $name (circular!)${NC}"
        return
    fi
    VISITED[$name]=1
    
    local skill_dir=$(find_skill "$name")
    local status=""
    
    if [[ -z "$skill_dir" ]]; then
        status="${YELLOW}(missing!)${NC}"
    fi
    
    local type_indicator=""
    if [[ "$dep_type" == "optional" ]]; then
        type_indicator=" ${CYAN}(optional)${NC}"
    fi
    
    if [[ "$prefix" == "" ]]; then
        echo -e "${GREEN}$name${NC}$type_indicator $status"
    else
        local branch="├──"
        [[ "$is_last" == "true" ]] && branch="└──"
        echo -e "${prefix}${branch} $name$type_indicator $status"
    fi
    
    if [[ -n "$skill_dir" ]]; then
        local deps=$(get_deps "$skill_dir")
        local opts=$(get_optional "$skill_dir")
        
        local all_deps=()
        while IFS= read -r dep; do
            [[ -n "$dep" ]] && all_deps+=("$dep:required")
        done <<< "$deps"
        
        while IFS= read -r opt; do
            [[ -n "$opt" ]] && all_deps+=("$opt:optional")
        done <<< "$opts"
        
        local count=${#all_deps[@]}
        local i=0
        
        for item in "${all_deps[@]}"; do
            local dep_name="${item%%:*}"
            local dep_type="${item##*:}"
            i=$((i + 1))
            
            local new_prefix="$prefix"
            if [[ "$prefix" == "" ]]; then
                new_prefix=""
            elif [[ "$is_last" == "true" ]]; then
                new_prefix="${prefix}    "
            else
                new_prefix="${prefix}│   "
            fi
            
            local last="false"
            [[ $i -eq $count ]] && last="true"
            
            print_tree "$dep_name" "$new_prefix" "$last" "$dep_type"
        done
    fi
}

# Main
echo -e "\n${GREEN}🌳 Skill Dependency Tree: $SKILL_NAME${NC}\n"

print_tree "$SKILL_NAME" "" "true" "required"

echo ""
```

