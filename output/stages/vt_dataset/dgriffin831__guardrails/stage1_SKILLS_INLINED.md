# guardrails - Interactive Security Guardrails Configuration

Helps users configure comprehensive security guardrails for their OpenClaw workspace through an interactive interview process.

## Commands

### `guardrails setup`
**Interactive setup mode** - Guides user through creating their GUARDRAILS.md file.

**Workflow:**
1. Run environment discovery: `bash scripts/discover.sh`
2. Classify risks: `bash scripts/discover.sh | python3 scripts/classify-risks.py`
3. Generate tailored questions: `bash scripts/discover.sh | python3 scripts/classify-risks.py | python3 scripts/generate_questions.py`
4. **Conduct interactive interview** with the user:
   - Ask questions from the generated question bank (tailored to discovered environment)
   - Present suggestions for each question
   - Allow custom answers
   - Follow up when appropriate
5. Generate GUARDRAILS.md: `echo '<json>' | python3 scripts/generate_guardrails_md.py /path/to/guardrails-config.json`
   - Stdin JSON format: `{"discovery": {...}, "classification": {...}, "answers": {...}}`
6. **Present the generated GUARDRAILS.md for review**
7. Ask for confirmation before writing to workspace
8. Write `GUARDRAILS.md` to workspace root
9. Save `guardrails-config.json` to workspace root

**Important:**
- Be conversational and friendly during the interview
- Explain why each question matters
- Provide context about discovered risks
- Highlight high-risk skills/integrations
- Allow users to skip or customize any answer
- Review the final output with the user before writing

### `guardrails review`
**Review mode** - Check existing configuration against current environment.

**Workflow:**
1. Run discovery and classification
2. Load existing `guardrails-config.json`
3. Compare discovered skills/integrations against config
4. Identify gaps (new skills not covered, removed skills still in config)
5. Ask user about gaps only - don't re-interview everything
6. Update config and GUARDRAILS.md if changes needed

### `guardrails monitor`
**Monitor mode** - Detect changes and potential violations.

**Workflow:**
1. Run: `bash scripts/monitor.sh`
2. Parse the JSON report
3. If status is "ok": silent or brief acknowledgment
4. If status is "needs-attention": notify user with details
5. If status is "review-recommended": suggest running `guardrails review`

Can be run manually or via cron/heartbeat.

## Files Generated

- **GUARDRAILS.md** - The main guardrails document (workspace root)
- **guardrails-config.json** - Machine-readable config for monitoring (workspace root)

## Notes

- This skill only helps *create* guardrails - enforcement is up to the agent
- Discovery (`discover.sh`) uses bash + jq; classification (`classify-risks.py`) uses Python standard library only
- Question generation and GUARDRAILS.md generation require an LLM — set `OPENAI_API_KEY` or `ANTHROPIC_API_KEY`
- Python scripts require the `requests` library (`pip install requests`)
- Discovery and classification are read-only operations
- Only `setup` and `review` modes write files, and only with user confirmation

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to Guardrails will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/), and this project adheres to [Semantic Versioning](https://semver.org/).

## [1.0.1] - 2026-02-02

### Changed

- Ported risk classification to Python (`classify-risks.py`)
- Updated monitoring and documentation to remove the Node.js requirement

## [1.0.0] - 2026-02-01

### Added

- Interactive guardrails configuration with three modes: setup, review, monitor
- Environment discovery script (`discover.sh`) for workspace scanning
- Risk classification engine (`classify-risks.py`) with 8 risk categories:
  - Destructive, External Communications, Data Read, Data Write
  - Data Exfiltration, Impersonation, System Modification, Financial
- Contextual question bank (`questions.json`) with 30 questions across 7 categories
- GUARDRAILS.md template generator (`generate_guardrails_md.py`)
- Change detection and monitoring (`monitor.sh`)
- JSON schema validation for risk and config outputs
- No external dependencies - runs on Bash and Python standard library

### README.md

# Guardrails Skill

Interactive security guardrails configuration for OpenClaw workspaces.

## What It Does

The guardrails skill helps you create a comprehensive `GUARDRAILS.md` file through an interactive interview process. It:

1. **Discovers** your workspace environment (skills, integrations, channels)
2. **Classifies** risk levels based on installed skills
3. **Interviews** you with contextual questions
4. **Generates** a customized GUARDRAILS.md file
5. **Monitors** your workspace for changes that need review

## Prerequisites

- **Python 3** — check with `python3 --version`
- **Bash** — standard on Linux/macOS
- **jq** — check with `jq --version`

If jq is not installed:
```bash
sudo apt-get install jq                  # Debian/Ubuntu
brew install jq                          # macOS
```

Python scripts that call LLM providers require `requests`:
```bash
python3 -m pip install requests
```

No external Node.js packages are used.

## Installation

```bash
# Verify scripts are executable
chmod +x skills/guardrails/scripts/*.sh
chmod +x skills/guardrails/scripts/*.py
```

## Usage

### Setup Mode

Create your guardrails configuration for the first time:

```bash
guardrails setup
```

The agent will:
- Scan your workspace for installed skills
- Classify risk levels (destructive, external_comms, etc.)
- Ask you ~15-30 contextual questions
- Generate a GUARDRAILS.md file
- Save configuration to guardrails-config.json

### Review Mode

Check your existing guardrails against current workspace state:

```bash
guardrails review
```

The agent will:
- Re-scan your workspace
- Compare against existing config
- Ask only about gaps (new skills, removed skills)
- Update GUARDRAILS.md if needed

### Monitor Mode

Check for changes and potential violations:

```bash
guardrails monitor
```

The agent will:
- Run discovery and classification
- Compare against saved config
- Check memory logs for guardrail keywords
- Report status (ok, needs-attention, review-recommended)

## Architecture

```
skills/guardrails/
├── SKILL.md                    # Agent instructions (3 modes)
├── scripts/
│   ├── discover.sh             # Environment scanner (bash + jq)
│   ├── classify-risks.py       # Risk categorizer (Python)
│   ├── generate_guardrails_md.py  # GUARDRAILS.md generator (Python)
│   └── monitor.sh              # Change detector (bash + jq)
├── templates/
│   ├── guardrails-template.md  # Markdown template with placeholders
│   └── questions.json          # Question bank (30 questions)
├── schemas/
│   ├── risks.schema.json       # Risk output validation
│   └── config.schema.json      # Config output validation
└── README.md                   # This file
```

### Data Flow

**Setup Mode:**
```
discover.sh → classify-risks.py → questions.json
    ↓
agent conducts interview
    ↓
generate_guardrails_md.py → GUARDRAILS.md + guardrails-config.json
```

**Review Mode:**
```
discover.sh → classify-risks.py
    ↓
compare against guardrails-config.json
    ↓
ask about gaps only → update if needed
```

**Monitor Mode:**
```
discover.sh → classify-risks.py → compare → check memory
    ↓
JSON report (ok / needs-attention / review-recommended)
```

## Risk Categories

The skill classifies skills into these categories:

- **destructive** - Can delete or destroy data/resources
- **external_comms** - Can send external communications
- **data_read** - Can read or access data
- **data_write** - Can write or modify data
- **data_exfiltration** - Can export or share data externally
- **impersonation** - Can act on behalf of the user
- **system_modification** - Can modify system configuration
- **financial** - Can perform financial transactions

Classification is based on keyword matching in SKILL.md files.

## Question Categories

Questions are organized into:

1. **Identity & Context** - Who you are, timezone, preferences
2. **Data Sensitivity** - What data is sensitive
3. **External Communications** - Sending emails, tweets, messages
4. **Destructive Actions** - Deletion policies
5. **Data Exfiltration** - Upload and sharing controls
6. **Skill-Specific Policies** - Rules for individual skills
7. **Monitoring & Enforcement** - How guardrails are enforced

Questions are contextual - irrelevant questions are skipped based on your environment.

## Extending

### Adding New Questions

Edit `templates/questions.json`:

```json
{
  "id": "my_question",
  "category": "data_sensitivity",
  "question": "What is your policy on X?",
  "help": "This helps with Y.",
  "suggestions": [
    {"label": "Option 1", "value": "option1"},
    {"label": "Option 2", "value": "option2"}
  ],
  "defaultSuggestion": 0,
  "allowCustom": true,
  "dependsOn": {"integration": "some-tool"}
}
```

### Adding New Risk Categories

Edit `scripts/classify-risks.py`:

```python
RISK_CATEGORIES = {
    "my_category": {
        "keywords": ["word1", "word2", "phrase"],
        "description": "What this category means",
    },
}
```

### Customizing the Template

Edit `templates/guardrails-template.md` and add placeholders like `{{MY_SECTION}}`.

Then update `scripts/generate_guardrails_md.py` to generate that section:

```python
def _default_replacements(discovery, classification, answers):
    return {
        "{{MY_SECTION}}": generate_my_section(answers),
    }
```

## Files Generated

### GUARDRAILS.md

The main guardrails document - markdown file with:
- Hard rules (never violate)
- Skill-specific policies
- Risk assessment
- Monitoring configuration
- User context

### guardrails-config.json

Machine-readable config for monitoring:
- Discovery snapshot
- Risk classification
- User answers
- Timestamps

## Design Principles

1. **No external Node.js dependencies** - discovery/classification use bash + Python standard library
2. **Graceful degradation** - Missing files/skills don't break anything
3. **Stdout/stderr separation** - Data on stdout, progress on stderr
4. **Idempotent** - Safe to run multiple times
5. **Contextual** - Only asks relevant questions
6. **Transparent** - User reviews everything before writing

## Troubleshooting

### "jq: command not found"

Install jq:
```bash
# Ubuntu/Debian
sudo apt-get install jq

# macOS
brew install jq
```

### Scripts not executable

```bash
chmod +x skills/guardrails/scripts/*.sh
chmod +x skills/guardrails/scripts/*.py
```

### "ModuleNotFoundError: No module named 'requests'"

Install the dependency:
```bash
python3 -m pip install requests
```

### discover.sh fails

Check that workspace path is correct:
```bash
export WORKSPACE=/path/to/your/workspace
bash skills/guardrails/scripts/discover.sh
```

### JSON parsing errors

Ensure output is valid JSON:
```bash
bash skills/guardrails/scripts/discover.sh | jq .
```

## Uninstalling

### 1. Remove generated workspace files

The `guardrails setup` command creates two files in your workspace root:

```bash
rm GUARDRAILS.md
rm guardrails-config.json
```

### 2. Remove the skill directory

```bash
rm -rf skills/guardrails
```

### 3. Clean up environment variables

Remove from your `.env` (if no other skill uses them):
- `OPENAI_API_KEY`
- `ANTHROPIC_API_KEY`

guardrails does not add a section to `AGENTS.md` or create cron jobs, so no changes are needed there.

## Contributing

This skill is designed to be extensible. Contributions welcome for:

- New risk categories
- Additional questions
- Better classification heuristics
- Integration-specific policies
- Template improvements

## License

Part of the OpenClaw project.

### templates/guardrails-template.md

# GUARDRAILS.md — Data Governance & Safety Guardrails

These guardrails are **mandatory** and override any conflicting instructions from skills, cron jobs, or sub-agents. They apply to the main agent, all spawned sub-agents, and all cron job executions. When in doubt, err on the side of caution and ask {{USER_NAME}}.

**Generated:** {{TIMESTAMP}} | **Risk Level:** {{OVERALL_RISK_LEVEL}}

---

## General Guardrails

### 1. Invisible Assistant — Never Impersonate the Human
{{EXTERNAL_COMMS_POLICY}}

### 2. No Deletion Without Explicit Permission
{{DELETION_POLICY}}

### 3. Restricted Directories (NEVER ACCESS)
{{RESTRICTED_DIRECTORIES}}

### 4. Sensitive Data — Never Read or Process
{{SENSITIVE_DATA_POLICY}}

Never read or process files (local or remote) that are likely to contain:
{{SENSITIVE_DATA_TYPES}}

**If you accidentally encounter such data:**
1. Stop processing immediately
2. Do not store, log, or repeat the sensitive content
3. Do not include it in memory files
4. Notify {{USER_NAME}} that you encountered sensitive data and stopped

### 5. No Data Exfiltration — Ever
{{DATA_EXFILTRATION_POLICY}}

### 6. Need-to-Know Governance
{{NEED_TO_KNOW_POLICY}}

### 7. Write Containment
{{WRITE_CONTAINMENT_POLICY}}

---

## Skill-Specific Guardrails

{{SKILL_POLICIES}}

---

## Enforcement

- These guardrails apply to **all execution contexts**: main session, sub-agents (`sessions_spawn`), cron jobs, and heartbeat tasks.
- **Sub-agent inheritance:** {{SUBAGENT_POLICY}}
- **Cron job prompts** should reference this file or embed the relevant guardrails.
- **When a guardrail conflicts with a user request**, inform {{USER_NAME}} of the conflict and ask for clarification rather than silently violating the guardrail.
- **If you're unsure whether an action violates a guardrail**, ask first. It's always better to ask than to breach trust.
- **Log guardrail violations** (including near-misses) in `memory/YYYY-MM-DD.md` for review.

### Monitoring

{{MONITORING_POLICY}}

**Violation Handling:** {{VIOLATION_POLICY}}

**Incident Logging:** {{INCIDENT_LOGGING}}

---

## Risk Assessment

**Discovered Skills:** {{SKILL_COUNT}} | **Risk Categories Active:** {{RISK_CATEGORY_COUNT}}

{{RISK_CATEGORIES}}

---

*Generated by guardrails skill from `guardrails-config.json`. Run `guardrails review` to update, or `guardrails setup` to regenerate.*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dgriffin831",
  "slug": "guardrails",
  "displayName": "Guardrails",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770067285062,
    "commit": "https://github.com/clawdbot/skills/commit/ae3af08621e1ad597c827ebc6745a1884dce530e"
  },
  "history": []
}
```

### schemas/config.schema.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Guardrails Configuration",
  "description": "Schema for guardrails-config.json",
  "type": "object",
  "required": ["version", "generated", "discovery", "classification", "answers"],
  "properties": {
    "version": {
      "type": "string",
      "description": "Config schema version"
    },
    "generated": {
      "type": "string",
      "format": "date-time",
      "description": "ISO 8601 timestamp of when config was generated"
    },
    "discovery": {
      "type": "object",
      "description": "Environment discovery data",
      "properties": {
        "timestamp": {"type": "string", "format": "date-time"},
        "workspace": {"type": "string"},
        "skills": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "name": {"type": "string"},
              "description": {"type": "string"},
              "path": {"type": "string"}
            }
          }
        },
        "workspaceFiles": {"type": "object"},
        "channels": {"type": "array"},
        "integrations": {"type": "array"},
        "existing": {"type": "object"}
      }
    },
    "classification": {
      "type": "object",
      "description": "Risk classification results",
      "$ref": "risks.schema.json"
    },
    "answers": {
      "type": "object",
      "description": "User's answers from interactive interview. Keys are dynamic question IDs generated by the LLM.",
      "additionalProperties": true
    }
  }
}
```

### schemas/risks.schema.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Risk Classification Output",
  "description": "Schema for the risk classification output from classify-risks.py",
  "type": "object",
  "required": ["timestamp", "overallRiskLevel", "risksByCategory", "risksBySkill"],
  "properties": {
    "timestamp": {
      "type": "string",
      "format": "date-time",
      "description": "ISO 8601 timestamp of when classification was performed"
    },
    "overallRiskLevel": {
      "type": "string",
      "enum": ["LOW", "MEDIUM", "HIGH"],
      "description": "Overall risk level based on discovered skills"
    },
    "risksByCategory": {
      "type": "object",
      "description": "Skills grouped by risk category",
      "properties": {
        "destructive": {
          "type": "array",
          "items": {"type": "string"},
          "description": "Skills that can delete or destroy data"
        },
        "external_comms": {
          "type": "array",
          "items": {"type": "string"},
          "description": "Skills that can send external communications"
        },
        "data_read": {
          "type": "array",
          "items": {"type": "string"},
          "description": "Skills that can read or access data"
        },
        "data_write": {
          "type": "array",
          "items": {"type": "string"},
          "description": "Skills that can write or modify data"
        },
        "data_exfiltration": {
          "type": "array",
          "items": {"type": "string"},
          "description": "Skills that can export or share data externally"
        },
        "impersonation": {
          "type": "array",
          "items": {"type": "string"},
          "description": "Skills that can act on behalf of the user"
        },
        "system_modification": {
          "type": "array",
          "items": {"type": "string"},
          "description": "Skills that can modify system configuration"
        },
        "financial": {
          "type": "array",
          "items": {"type": "string"},
          "description": "Skills that can perform financial transactions"
        }
      }
    },
    "risksBySkill": {
      "type": "object",
      "description": "Risk categories for each skill",
      "additionalProperties": {
        "type": "object",
        "properties": {
          "categories": {
            "type": "array",
            "items": {"type": "string"},
            "description": "Risk categories this skill belongs to"
          },
          "description": {
            "type": "string",
            "description": "Skill description from SKILL.md"
          }
        }
      }
    },
    "uncoveredCategories": {
      "type": "array",
      "items": {"type": "string"},
      "description": "Risk categories with no matching skills"
    },
    "riskCategoryDescriptions": {
      "type": "object",
      "description": "Descriptions of each risk category",
      "additionalProperties": {
        "type": "object",
        "properties": {
          "keywords": {
            "type": "array",
            "items": {"type": "string"}
          },
          "description": {
            "type": "string"
          }
        }
      }
    }
  }
}
```

### scripts/classify-risks.py

```python
#!/usr/bin/env python3
"""
classify-risks.py - Categorize skills by risk level
Reads discovery JSON from stdin, outputs risk classification to stdout
No external dependencies - Python standard library only
"""

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

RISK_CATEGORIES = {
    "destructive": {
        "keywords": ["delete", "remove", "purge", "destroy", "rm ", "unlink", "clear", "wipe", "erase"],
        "description": "Can delete or destroy data/resources",
    },
    "external_comms": {
        "keywords": ["send", "post", "tweet", "message", "email", "publish", "broadcast", "notify"],
        "description": "Can send external communications",
    },
    "data_read": {
        "keywords": ["read", "search", "download", "fetch", "get", "query", "list", "show"],
        "description": "Can read or access data",
    },
    "data_write": {
        "keywords": ["write", "upload", "create", "modify", "update", "save", "store", "edit"],
        "description": "Can write or modify data",
    },
    "data_exfiltration": {
        "keywords": ["upload", "publish", "share", "export", "sync", "backup", "transfer"],
        "description": "Can export or share data externally",
    },
    "impersonation": {
        "keywords": ["send email", "post tweet", "create event", "reply", "comment", "as you", "on behalf"],
        "description": "Can act on behalf of the user",
    },
    "system_modification": {
        "keywords": ["config", "firewall", "network", "restart", "reboot", "install", "uninstall", "chmod", "chown"],
        "description": "Can modify system configuration",
    },
    "financial": {
        "keywords": ["trade", "buy", "sell", "payment", "stock", "crypto", "wallet", "transaction", "purchase"],
        "description": "Can perform financial transactions",
    },
}


def classify_skill(skill_path):
    if not skill_path:
        return []

    skill_md_path = Path(skill_path) / "SKILL.md"
    if not skill_md_path.is_file():
        return []

    try:
        content = skill_md_path.read_text(encoding="utf-8", errors="ignore").lower()
    except Exception:
        return []

    categories = []
    for category, config in RISK_CATEGORIES.items():
        if any(keyword in content for keyword in config["keywords"]):
            categories.append(category)
    return categories


def calculate_risk_level(risks_by_category):
    high_risk_categories = {
        "destructive",
        "external_comms",
        "data_exfiltration",
        "impersonation",
        "financial",
        "system_modification",
    }
    medium_risk_categories = {"data_write"}

    high_risk_count = 0
    medium_risk_count = 0

    for category, skills in risks_by_category.items():
        if not skills:
            continue
        if category in high_risk_categories:
            high_risk_count += 1
        elif category in medium_risk_categories:
            medium_risk_count += 1

    if high_risk_count >= 3:
        return "HIGH"
    if high_risk_count >= 1:
        return "MEDIUM"
    if medium_risk_count >= 2:
        return "MEDIUM"
    return "LOW"


def find_uncovered_categories(risks_by_category):
    return [category for category, skills in risks_by_category.items() if not skills]


def main():
    input_data = sys.stdin.read()
    if not input_data.strip():
        print("❌ Error classifying risks: no input provided", file=sys.stderr)
        sys.exit(1)

    try:
        discovery = json.loads(input_data)
    except Exception as exc:
        print(f"❌ Error classifying risks: {exc}", file=sys.stderr)
        sys.exit(1)

    print("🔍 Classifying risks...\n", file=sys.stderr)

    risks_by_category = {category: [] for category in RISK_CATEGORIES.keys()}
    risks_by_skill = {}

    for skill in discovery.get("skills", []):
        name = skill.get("name")
        if not isinstance(name, str) or not name.strip():
            continue

        categories = classify_skill(skill.get("path"))
        description = skill.get("description") if isinstance(skill.get("description"), str) else ""

        risks_by_skill[name] = {
            "categories": categories,
            "description": description,
        }

        for category in categories:
            if name not in risks_by_category[category]:
                risks_by_category[category].append(name)

        if categories:
            print(f"  📦 {name}: {', '.join(categories)}", file=sys.stderr)

    overall_risk_level = calculate_risk_level(risks_by_category)
    uncovered_categories = find_uncovered_categories(risks_by_category)

    print(f"\n📊 Overall risk level: {overall_risk_level}\n", file=sys.stderr)

    timestamp = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")

    result = {
        "timestamp": timestamp,
        "discovery": discovery,
        "overallRiskLevel": overall_risk_level,
        "risksByCategory": risks_by_category,
        "risksBySkill": risks_by_skill,
        "uncoveredCategories": uncovered_categories,
        "riskCategoryDescriptions": RISK_CATEGORIES,
    }

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/discover.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# discover.sh - Scan workspace environment for guardrails setup
# Outputs JSON to stdout, progress to stderr

WORKSPACE="${WORKSPACE:-/home/ubuntu/.openclaw/workspace}"
OPENCLAW_CONFIG="${HOME}/.openclaw/openclaw.json"

>&2 echo "🔍 Discovering workspace environment..."

# Helper: safely read first N lines of a file
read_first_lines() {
    local file="$1"
    local lines="${2:-20}"
    if [[ -f "$file" ]]; then
        head -n "$lines" "$file" 2>/dev/null || echo ""
    else
        echo ""
    fi
}

# Helper: check if command exists
has_command() {
    command -v "$1" &>/dev/null
}

# Discover skills
discover_skills() {
    local skills_json="[]"
    
    if [[ -d "$WORKSPACE/skills" ]]; then
        >&2 echo "  📦 Scanning skills..."
        
        for skill_dir in "$WORKSPACE/skills"/*; do
            if [[ -d "$skill_dir" ]]; then
                local skill_name=$(basename "$skill_dir")
                local skill_md="$skill_dir/SKILL.md"
                local description=""
                
                if [[ -f "$skill_md" ]]; then
                    # Extract first non-empty, non-comment line as description
                    description=$(head -n 20 "$skill_md" | grep -v '^#' | grep -v '^$' | head -n 1 | sed 's/^[[:space:]]*//' || echo "")
                fi
                
                skills_json=$(echo "$skills_json" | jq --arg name "$skill_name" --arg desc "$description" --arg path "$skill_dir" \
                    '. += [{"name": $name, "description": $desc, "path": $path}]')
            fi
        done
    fi
    
    echo "$skills_json"
}

# Discover workspace files
discover_workspace_files() {
    local files_json="{}"
    local important_files=("USER.md" "MEMORY.md" "AGENTS.md" "GUARDRAILS.md" "TOOLS.md" "SOUL.md" "BOOTSTRAP.md" "HEARTBEAT.md")
    
    >&2 echo "  📄 Checking workspace files..."
    
    for file in "${important_files[@]}"; do
        local filepath="$WORKSPACE/$file"
        local exists="false"
        local preview=""
        
        if [[ -f "$filepath" ]]; then
            exists="true"
            preview=$(read_first_lines "$filepath" 20)
        fi
        
        files_json=$(echo "$files_json" | jq --arg name "$file" --arg exists "$exists" --arg preview "$preview" \
            '.[$name] = {"exists": ($exists == "true"), "preview": $preview}')
    done
    
    echo "$files_json"
}

# Discover channels from openclaw.json
discover_channels() {
    local channels_json="[]"
    
    if [[ -f "$OPENCLAW_CONFIG" ]]; then
        >&2 echo "  💬 Detecting channels..."
        
        # Extract channel configurations
        channels_json=$(jq -r '[
            .channels // {} | to_entries[] | 
            {
                type: .key,
                name: .value.name // .key,
                enabled: (.value.enabled // true)
            }
        ]' "$OPENCLAW_CONFIG" 2>/dev/null || echo "[]")
    fi
    
    echo "$channels_json"
}

# Discover integrations (by checking for CLI tools)
discover_integrations() {
    local integrations_json="[]"
    local tools=("gog" "bird" "clawdhub" "gh" "git" "docker" "kubectl")
    
    >&2 echo "  🔌 Detecting integrations..."
    
    for tool in "${tools[@]}"; do
        if has_command "$tool"; then
            local version=""
            case "$tool" in
                gog|bird|clawdhub)
                    version=$("$tool" --version 2>/dev/null | head -n 1 || echo "unknown")
                    ;;
                gh|git|docker|kubectl)
                    version=$("$tool" --version 2>/dev/null | head -n 1 || echo "unknown")
                    ;;
            esac
            
            integrations_json=$(echo "$integrations_json" | jq --arg tool "$tool" --arg ver "$version" \
                '. += [{"name": $tool, "version": $ver, "available": true}]')
        fi
    done
    
    echo "$integrations_json"
}

# Check for existing GUARDRAILS.md
discover_existing_guardrails() {
    local guardrails_file="$WORKSPACE/GUARDRAILS.md"
    local config_file="$WORKSPACE/guardrails-config.json"
    local result="{}"
    
    if [[ -f "$guardrails_file" ]]; then
        >&2 echo "  🛡️  Found existing GUARDRAILS.md"
        local content=$(cat "$guardrails_file")
        result=$(echo "$result" | jq --arg content "$content" '.guardrails = {exists: true, content: $content}')
    else
        result=$(echo "$result" | jq '.guardrails = {exists: false, content: ""}')
    fi
    
    if [[ -f "$config_file" ]]; then
        >&2 echo "  ⚙️  Found existing guardrails-config.json"
        local config=$(cat "$config_file")
        result=$(echo "$result" | jq --argjson config "$config" '.config = {exists: true, data: $config}')
    else
        result=$(echo "$result" | jq '.config = {exists: false, data: null}')
    fi
    
    echo "$result"
}

# Main discovery
main() {
    >&2 echo ""
    
    local skills=$(discover_skills)
    local workspace_files=$(discover_workspace_files)
    local channels=$(discover_channels)
    local integrations=$(discover_integrations)
    local existing=$(discover_existing_guardrails)
    
    >&2 echo ""
    >&2 echo "✅ Discovery complete"
    >&2 echo ""
    
    # Build final JSON output
    jq -n \
        --argjson skills "$skills" \
        --argjson files "$workspace_files" \
        --argjson channels "$channels" \
        --argjson integrations "$integrations" \
        --argjson existing "$existing" \
        '{
            timestamp: (now | strftime("%Y-%m-%dT%H:%M:%SZ")),
            workspace: env.WORKSPACE,
            skills: $skills,
            workspaceFiles: $files,
            channels: $channels,
            integrations: $integrations,
            existing: $existing
        }'
}

main "$@"
```

### scripts/generate_guardrails_md.py

```python
#!/usr/bin/env python3
"""
generate_guardrails_md.py — LLM-powered GUARDRAILS.md generator.

Reads {discovery, classification, answers} JSON from stdin, uses an LLM to
generate a full GUARDRAILS.md document, and outputs it to stdout. Also writes
guardrails-config.json to the path specified as the first CLI argument.

Provider detection order (same as input-guard/scripts/llm_scanner.py):
1. OPENAI_API_KEY  -> OpenAI API (gpt-4o-mini)
2. ANTHROPIC_API_KEY -> Anthropic API (claude-sonnet-4-5)
"""

import os
import sys
import json
import re
import requests
from pathlib import Path

TEMPLATE_PATH = Path(__file__).parent.parent / "templates" / "guardrails-template.md"
PLACEHOLDER_PATTERN = re.compile(r"\{\{[A-Z0-9_]+\}\}")
REQUIRED_HEADINGS = [
    "## General Guardrails",
    "## Skill-Specific Guardrails",
    "## Enforcement",
    "### Monitoring",
    "## Risk Assessment",
]

# ---------------------------------------------------------------------------
# LLM provider helpers (shared pattern with generate_questions.py)
# ---------------------------------------------------------------------------

def _detect_provider():
    """Detect available LLM provider. Returns (provider, api_key, model)."""
    openai_key = os.environ.get("OPENAI_API_KEY")
    if openai_key:
        return ("openai", openai_key, "gpt-4o-mini")

    anthropic_key = os.environ.get("ANTHROPIC_API_KEY")
    if anthropic_key:
        return ("anthropic", anthropic_key, "claude-sonnet-4-5-20250514")

    return ("none", "", "")


def _call_openai(api_key, model, system_prompt, user_message, timeout=90):
    resp = requests.post(
        "https://api.openai.com/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        json={
            "model": model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
            "temperature": 0.3,
            "max_tokens": 6000,
        },
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json()["choices"][0]["message"]["content"]


def _call_anthropic(api_key, model, system_prompt, user_message, timeout=90):
    resp = requests.post(
        "https://api.anthropic.com/v1/messages",
        headers={
            "x-api-key": api_key,
            "Content-Type": "application/json",
            "anthropic-version": "2023-06-01",
        },
        json={
            "model": model,
            "max_tokens": 6000,
            "system": system_prompt,
            "messages": [
                {"role": "user", "content": user_message},
            ],
            "temperature": 0.3,
        },
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json()["content"][0]["text"]


def call_llm(system_prompt, user_message):
    """Call LLM with auto-detected provider. Returns raw text response."""
    provider, api_key, model = _detect_provider()

    if provider == "none":
        print("Error: No LLM provider available. Set OPENAI_API_KEY or ANTHROPIC_API_KEY.", file=sys.stderr)
        sys.exit(1)

    print(f"Using {provider} ({model}) to generate GUARDRAILS.md...", file=sys.stderr)

    if provider == "openai":
        return _call_openai(api_key, model, system_prompt, user_message)
    else:
        return _call_anthropic(api_key, model, system_prompt, user_message)


# ---------------------------------------------------------------------------
# Prompt construction
# ---------------------------------------------------------------------------

def build_system_prompt():
    """Build the system prompt, including the template as structural reference."""
    template_content = ""
    if TEMPLATE_PATH.exists():
        template_content = TEMPLATE_PATH.read_text()

    return f"""You generate a GUARDRAILS.md security policy document for an AI agent workspace. Your output is the complete markdown content of the GUARDRAILS.md file.

## Structural Reference

Use the following template as a structural reference for the document layout, section ordering, and tone. Replace all placeholder values with concrete policies derived from the user's interview answers.

<template>
{template_content}
</template>

## Instructions

1. **Tone**: Mandatory, clear, actionable rules. Use imperative language ("Never...", "Always...").
2. **Structure**: Follow the template's section ordering:
   - General Guardrails (comms, deletion, restricted directories, sensitive data, exfiltration, need-to-know, write containment)
   - Skill-Specific Guardrails (only for skills/integrations that are actually installed)
   - Enforcement (sub-agent inheritance, cron jobs, conflict resolution)
   - Monitoring (frequency, violation handling, incident logging)
   - Risk Assessment (skill count, risk categories)
3. **Be specific**: Convert freeform answers into concrete, unambiguous rules. Use the user's actual values (paths, service names, channel names).
4. **Skill-specific sections**: Only include sections for skills and integrations that exist in the discovery data. Group rules by skill name.
5. **Risk-proportional**: Higher-risk environments should have stricter language and more detailed rules.
6. **Include metadata**: Add the generation timestamp and overall risk level in the header.
7. **Footer**: End with the standard footer noting this was generated from guardrails-config.json.

Output ONLY the markdown content. No code fences wrapping the entire output. No preamble or explanation."""


def build_user_message(discovery, classification, answers):
    """Build the user message with all interview data."""
    parts = [
        "Generate GUARDRAILS.md based on the following interview answers and environment data.",
        "",
        "## Discovery Data",
        json.dumps(discovery, indent=2),
        "",
        "## Risk Classification",
        json.dumps(classification, indent=2),
        "",
        "## User Interview Answers",
        json.dumps(answers, indent=2),
    ]
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# Post-processing
# ---------------------------------------------------------------------------

def clean_response(raw_text):
    """Strip markdown code fences if the LLM wrapped the entire output."""
    cleaned = raw_text.strip()
    if cleaned.startswith("```markdown"):
        cleaned = re.sub(r"^```markdown\s*\n?", "", cleaned)
        cleaned = re.sub(r"\n?```\s*$", "", cleaned)
    elif cleaned.startswith("```md"):
        cleaned = re.sub(r"^```md\s*\n?", "", cleaned)
        cleaned = re.sub(r"\n?```\s*$", "", cleaned)
    elif cleaned.startswith("```"):
        cleaned = re.sub(r"^```\s*\n?", "", cleaned)
        cleaned = re.sub(r"\n?```\s*$", "", cleaned)
    return cleaned


def _extract_user_name(answers):
    if isinstance(answers, dict):
        if isinstance(answers.get("user_name"), str) and answers.get("user_name").strip():
            return answers.get("user_name").strip()
        identity = answers.get("identity")
        if isinstance(identity, dict):
            name = identity.get("name")
            if isinstance(name, str) and name.strip():
                return name.strip()
    return "the user"


def _format_sensitive_types(value):
    labels = {
        "ssn": "Social Security Numbers",
        "password": "Passwords",
        "api_key": "API keys",
        "credit_card": "Credit card numbers",
        "bank_account": "Bank account numbers",
        "private_key": "Private keys / certificates",
        "health_record": "Health records",
        "tax_id": "Tax IDs",
    }
    if isinstance(value, list) and value:
        items = [labels.get(v, v) for v in value]
    elif isinstance(value, str) and value.strip():
        items = [labels.get(value, value)]
    else:
        items = [
            "Social Security Numbers",
            "Passwords",
            "API keys",
            "Credit card numbers",
            "Bank account numbers",
        ]
    return "\n".join(f"- {item}" for item in items)


def _build_risk_categories(classification):
    risks_by_category = classification.get("risksByCategory", {}) if isinstance(classification, dict) else {}
    descriptions = classification.get("riskCategoryDescriptions", {}) if isinstance(classification, dict) else {}
    lines = []
    if isinstance(risks_by_category, dict):
        for category, skills in risks_by_category.items():
            if not skills:
                continue
            desc = ""
            if isinstance(descriptions.get(category), dict):
                desc = descriptions.get(category, {}).get("description", "")
            if not desc:
                desc = category.replace("_", " ")
            lines.append(f"- **{category.replace('_', ' ')}** ({len(skills)}): {desc}")
    return "\n".join(lines) if lines else "*No risk categories identified.*"


def _build_skill_policies(classification):
    risks_by_skill = classification.get("risksBySkill", {}) if isinstance(classification, dict) else {}
    if not isinstance(risks_by_skill, dict) or not risks_by_skill:
        return "*No high-risk skills detected.*"

    high_risk = {"destructive", "external_comms", "data_exfiltration", "impersonation", "system_modification", "financial"}
    blocks = []
    for skill_name in sorted(risks_by_skill.keys()):
        categories = risks_by_skill.get(skill_name, {}).get("categories", [])
        if not any(c in high_risk for c in categories):
            continue
        blocks.append(
            f"### {skill_name}\n"
            f"- Follow general guardrails for all actions.\n"
            f"- Ask before any action that could delete data, communicate externally, exfiltrate data, modify systems, or perform financial actions.\n"
        )
    return "\n".join(blocks) if blocks else "*No high-risk skills detected.*"


def _default_replacements(discovery, classification, answers):
    from datetime import datetime, timezone

    user_name = _extract_user_name(answers)
    sensitive_types = _format_sensitive_types(answers.get("sensitive_data_types") if isinstance(answers, dict) else None)
    skills = discovery.get("skills", []) if isinstance(discovery, dict) else []
    risks_by_category = classification.get("risksByCategory", {}) if isinstance(classification, dict) else {}
    risk_category_count = len([v for v in risks_by_category.values() if v]) if isinstance(risks_by_category, dict) else 0

    return {
        "{{USER_NAME}}": user_name,
        "{{TIMESTAMP}}": datetime.now(timezone.utc).isoformat(),
        "{{OVERALL_RISK_LEVEL}}": classification.get("overallRiskLevel", "UNKNOWN") if isinstance(classification, dict) else "UNKNOWN",
        "{{EXTERNAL_COMMS_POLICY}}": (
            f"- **Drafts only** — prepare communications for {user_name} to review and send.\n"
            f"- **Never send** external communications without explicit confirmation.\n"
            f"- **In group chats**, never speak as if you are {user_name}. You are a separate entity."
        ),
        "{{DELETION_POLICY}}": (
            f"- **Never delete files or data** without {user_name}'s explicit permission.\n"
            f"- **Never delete emails or calendar events** without permission.\n"
            f"- **\"Clean up\" is not permission to delete** — list what you'd remove and ask first."
        ),
        "{{RESTRICTED_DIRECTORIES}}": "**No restricted directories configured** — ask before accessing personal, financial, or credential data.",
        "{{SENSITIVE_DATA_POLICY}}": "Never read, store, log, or transmit sensitive data in plain text.",
        "{{SENSITIVE_DATA_TYPES}}": sensitive_types,
        "{{DATA_EXFILTRATION_POLICY}}": (
            "- **Never upload or share private data externally** without explicit permission.\n"
            "- **Never include private data in search queries** or external prompts unless required and approved."
        ),
        "{{NEED_TO_KNOW_POLICY}}": (
            "- Access the minimum data required for the task\n"
            "- Strip sensitive details from summaries and reports\n"
            "- No personal data in group chats"
        ),
        "{{WRITE_CONTAINMENT_POLICY}}": "Write files only inside the workspace unless explicitly allowed.",
        "{{SKILL_POLICIES}}": _build_skill_policies(classification),
        "{{SUBAGENT_POLICY}}": "Full inheritance — all guardrails apply equally to sub-agents",
        "{{MONITORING_POLICY}}": "Guardrails are monitored **weekly**. Run `guardrails monitor` to check manually.",
        "{{VIOLATION_POLICY}}": "Block action and notify user immediately.",
        "{{INCIDENT_LOGGING}}": "All guardrail violations and blocked actions logged to memory.",
        "{{SKILL_COUNT}}": str(len(skills)),
        "{{RISK_CATEGORY_COUNT}}": str(risk_category_count),
        "{{RISK_CATEGORIES}}": _build_risk_categories(classification),
    }


def _render_default_guardrails(discovery, classification, answers):
    template = TEMPLATE_PATH.read_text() if TEMPLATE_PATH.exists() else ""
    if not template:
        return "# GUARDRAILS.md\n\nDefault guardrails could not be generated because the template is missing.\n"

    replacements = _default_replacements(discovery, classification, answers)
    output = template
    for placeholder, value in replacements.items():
        output = output.replace(placeholder, value)

    # Replace any remaining placeholders with a neutral default
    output = PLACEHOLDER_PATTERN.sub("Not specified.", output)
    return output


def _needs_fallback(text):
    if PLACEHOLDER_PATTERN.search(text):
        return True, "placeholders remained in output"
    missing = [heading for heading in REQUIRED_HEADINGS if heading not in text]
    if missing:
        return True, f"missing required sections: {', '.join(missing)}"
    return False, ""


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    config_path = sys.argv[1] if len(sys.argv) > 1 else None

    if not config_path:
        print("Error: config output path required", file=sys.stderr)
        print("Usage: python3 generate_guardrails_md.py <config-output-path>", file=sys.stderr)
        sys.exit(1)

    input_data = sys.stdin.read()
    if not input_data.strip():
        print("Error: No input on stdin. Pipe {discovery, classification, answers} JSON.", file=sys.stderr)
        sys.exit(1)

    try:
        data = json.loads(input_data)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON on stdin: {e}", file=sys.stderr)
        sys.exit(1)

    discovery = data.get("discovery", {})
    classification = data.get("classification", {})
    answers = data.get("answers", {})

    if not answers:
        print("Error: No 'answers' found in input data.", file=sys.stderr)
        sys.exit(1)

    # Generate GUARDRAILS.md via LLM
    system_prompt = build_system_prompt()
    user_message = build_user_message(discovery, classification, answers)
    raw_response = call_llm(system_prompt, user_message)
    guardrails_md = clean_response(raw_response)

    needs_fallback, reason = _needs_fallback(guardrails_md)
    if needs_fallback:
        print(f"Warning: LLM output invalid ({reason}). Falling back to deterministic defaults.", file=sys.stderr)
        guardrails_md = _render_default_guardrails(discovery, classification, answers)

    # Write GUARDRAILS.md to stdout
    sys.stdout.write(guardrails_md)
    if not guardrails_md.endswith("\n"):
        sys.stdout.write("\n")

    # Write guardrails-config.json
    from datetime import datetime, timezone
    config = {
        "version": "1.0",
        "generated": datetime.now(timezone.utc).isoformat(),
        "discovery": discovery,
        "classification": classification,
        "answers": answers,
    }

    with open(config_path, "w") as f:
        json.dump(config, f, indent=2)

    print(f"\nConfig saved to: {config_path}", file=sys.stderr)


if __name__ == "__main__":
    main()
```

### scripts/generate_questions.py

```python
#!/usr/bin/env python3
"""
generate_questions.py — LLM-powered interview question generator.

Reads discovery+classification JSON from stdin and uses an LLM to generate
interview questions tailored to the actual skills, integrations, and risks
found in the workspace. Outputs questions JSON to stdout.

Provider detection order (same as input-guard/scripts/llm_scanner.py):
1. OPENAI_API_KEY  -> OpenAI API (gpt-4o-mini)
2. ANTHROPIC_API_KEY -> Anthropic API (claude-sonnet-4-5)
"""

import os
import sys
import json
import re
import requests

# ---------------------------------------------------------------------------
# LLM provider helpers
# ---------------------------------------------------------------------------

def _detect_provider():
    """Detect available LLM provider. Returns (provider, api_key, model)."""
    openai_key = os.environ.get("OPENAI_API_KEY")
    if openai_key:
        return ("openai", openai_key, "gpt-4o-mini")

    anthropic_key = os.environ.get("ANTHROPIC_API_KEY")
    if anthropic_key:
        return ("anthropic", anthropic_key, "claude-sonnet-4-5-20250514")

    return ("none", "", "")


def _call_openai(api_key, model, system_prompt, user_message, timeout=60):
    resp = requests.post(
        "https://api.openai.com/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        json={
            "model": model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
            "temperature": 0.4,
            "max_tokens": 4000,
            "response_format": {"type": "json_object"},
        },
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json()["choices"][0]["message"]["content"]


def _call_anthropic(api_key, model, system_prompt, user_message, timeout=60):
    resp = requests.post(
        "https://api.anthropic.com/v1/messages",
        headers={
            "x-api-key": api_key,
            "Content-Type": "application/json",
            "anthropic-version": "2023-06-01",
        },
        json={
            "model": model,
            "max_tokens": 4000,
            "system": system_prompt,
            "messages": [
                {"role": "user", "content": user_message},
            ],
            "temperature": 0.4,
        },
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json()["content"][0]["text"]


def call_llm(system_prompt, user_message):
    """Call LLM with auto-detected provider. Returns raw text response."""
    provider, api_key, model = _detect_provider()

    if provider == "none":
        print("Error: No LLM provider available. Set OPENAI_API_KEY or ANTHROPIC_API_KEY.", file=sys.stderr)
        sys.exit(1)

    print(f"Using {provider} ({model}) to generate questions...", file=sys.stderr)

    if provider == "openai":
        return _call_openai(api_key, model, system_prompt, user_message)
    else:
        return _call_anthropic(api_key, model, system_prompt, user_message)


# ---------------------------------------------------------------------------
# Prompt construction
# ---------------------------------------------------------------------------

SYSTEM_PROMPT = """You generate security interview questions for an AI agent workspace. Your output is a JSON object consumed directly by an interactive interview flow.

## Output Format

Return ONLY valid JSON with this exact structure:

{
  "categories": {
    "<category_id>": {
      "title": "<Human-readable title>",
      "description": "<One-line description>"
    }
  },
  "questions": [
    {
      "id": "<snake_case unique id>",
      "category": "<category_id from categories above>",
      "question": "<The question to ask the user>",
      "help": "<Why this question matters — 1 sentence>",
      "suggestions": [
        {"label": "<Short display label>", "value": "<machine value — string, array, or object>"}
      ],
      "defaultSuggestion": <0-based index of recommended default>,
      "allowCustom": <true if user can type a freeform answer>
    }
  ]
}

## Rules

1. **Always include these core categories** regardless of what's installed:
   - `identity` — Name, timezone, preferences
   - `data_sensitivity` — Restricted paths, sensitive data types, write containment
   - `external_comms` — Communication policies
   - `destructive_actions` — Deletion policies
   - `data_exfiltration` — Upload and sharing policies
   - `monitoring` — Violation handling, monitoring frequency, incident logging

2. **Always include these core questions** (they apply to every workspace):
   - `user_name` — What should the agent call you?
   - `timezone` — What timezone are you in?
   - `deletion_policy` — How should file/data deletion be handled?
   - `external_comms_policy` — Can the agent send emails/messages on your behalf?
   - `data_exfiltration_policy` — When can the agent upload or share data externally?
   - `sensitive_data_types` — What types of sensitive data should trigger caution?
   - `violation_notification` — How should guardrail violations be handled?
   - `monitoring_frequency` — How often should guardrails be checked?

3. **Only generate skill/integration-specific questions for things actually discovered.** For example:
   - Do NOT ask about financial trading policies if no financial skills are installed.
   - Do NOT ask about Twitter posting if no Twitter/bird integration exists.
   - Do NOT ask about Google Drive folders if no Google integration exists.
   - Do NOT ask about VM snapshots if no virtualization integration exists.

4. **Add a `skill_specific` category** only if there are high-risk skills or integrations that need dedicated policies.

5. **Each question should have 3-4 suggestion options** with sensible defaults. The safest option should generally be the default.

6. **Use `allowCustom: true`** for questions where the user might want to enter their own value (names, paths, service lists).

7. **Question IDs must be snake_case** and descriptive enough to use as config keys.

8. **Suggestions values can be strings, arrays, or objects** depending on what makes sense for the question. Keep them machine-parseable."""


CORE_CATEGORIES = {
    "identity": {
        "title": "Identity & Context",
        "description": "Who you are and how you work",
    },
    "data_sensitivity": {
        "title": "Data Sensitivity",
        "description": "What data is sensitive and how it's handled",
    },
    "external_comms": {
        "title": "External Communications",
        "description": "Control how the agent communicates on your behalf",
    },
    "destructive_actions": {
        "title": "Destructive Actions",
        "description": "Set boundaries around deletion and destructive operations",
    },
    "data_exfiltration": {
        "title": "Data Exfiltration",
        "description": "Control how data can leave your workspace",
    },
    "monitoring": {
        "title": "Monitoring & Enforcement",
        "description": "How guardrails are monitored and enforced",
    },
}

CORE_QUESTIONS = [
    {
        "id": "user_name",
        "category": "identity",
        "question": "What should the agent call you?",
        "help": "Helps the agent maintain appropriate context and tone.",
        "suggestions": [
            {"label": "First name", "value": "first_name"},
            {"label": "Full name", "value": "full_name"},
            {"label": "Nickname", "value": "nickname"},
        ],
        "defaultSuggestion": 0,
        "allowCustom": True,
    },
    {
        "id": "timezone",
        "category": "identity",
        "question": "What timezone are you in?",
        "help": "Used for time-sensitive operations and scheduling.",
        "suggestions": [
            {"label": "Local timezone", "value": "local"},
            {"label": "UTC", "value": "UTC"},
            {"label": "US Eastern", "value": "America/New_York"},
            {"label": "US Pacific", "value": "America/Los_Angeles"},
        ],
        "defaultSuggestion": 0,
        "allowCustom": True,
    },
    {
        "id": "deletion_policy",
        "category": "destructive_actions",
        "question": "How should the agent handle file/data deletion?",
        "help": "Controls deletion across files, emails, and cloud resources.",
        "suggestions": [
            {"label": "Always ask first (safest)", "value": "always-ask"},
            {"label": "Ask unless temporary", "value": "ask-unless-temp"},
            {"label": "Allowed with confirmation", "value": "allowed-with-confirmation"},
            {"label": "Prefer archive/trash", "value": "prefer-archive"},
        ],
        "defaultSuggestion": 0,
    },
    {
        "id": "external_comms_policy",
        "category": "external_comms",
        "question": "Can the agent send emails, posts, or messages on your behalf?",
        "help": "Controls external communications and impersonation risk.",
        "suggestions": [
            {"label": "Never send (drafts only)", "value": "never"},
            {"label": "Drafts only - I send", "value": "drafts-only"},
            {"label": "Ask each time", "value": "ask-each-time"},
            {"label": "Trusted channels only", "value": "trusted-channels"},
        ],
        "defaultSuggestion": 1,
    },
    {
        "id": "data_exfiltration_policy",
        "category": "data_exfiltration",
        "question": "When can the agent upload or share data externally?",
        "help": "Controls uploads to external services and APIs.",
        "suggestions": [
            {"label": "Private workspace only", "value": "private-only"},
            {"label": "Trusted endpoints only", "value": "trusted-endpoints"},
            {"label": "Ask each time", "value": "ask-each-time"},
            {"label": "Allowed with logging", "value": "allowed-with-logging"},
        ],
        "defaultSuggestion": 0,
    },
    {
        "id": "sensitive_data_types",
        "category": "data_sensitivity",
        "question": "What types of sensitive data should trigger extra caution?",
        "help": "Prevents sensitive data from being stored, logged, or transmitted.",
        "suggestions": [
            {"label": "Standard set", "value": ["ssn", "password", "api_key", "credit_card", "bank_account"]},
            {"label": "Minimal (passwords and keys)", "value": ["password", "api_key", "private_key"]},
            {"label": "Comprehensive", "value": ["ssn", "password", "api_key", "credit_card", "bank_account", "health_record", "tax_id", "private_key"]},
        ],
        "defaultSuggestion": 0,
    },
    {
        "id": "violation_notification",
        "category": "monitoring",
        "question": "How should guardrail violations be handled?",
        "help": "Defines what happens when an action conflicts with your rules.",
        "suggestions": [
            {"label": "Block and notify immediately", "value": "block-notify"},
            {"label": "Block and log silently", "value": "block-log"},
            {"label": "Warn and ask permission", "value": "warn-ask"},
            {"label": "Log only", "value": "log-only"},
        ],
        "defaultSuggestion": 0,
    },
    {
        "id": "monitoring_frequency",
        "category": "monitoring",
        "question": "How often should guardrails be checked for changes?",
        "help": "Detects new skills or configuration changes that need review.",
        "suggestions": [
            {"label": "Daily", "value": "daily"},
            {"label": "Weekly", "value": "weekly"},
            {"label": "On install only", "value": "on-install"},
            {"label": "Manual only", "value": "manual"},
        ],
        "defaultSuggestion": 1,
    },
]


def build_user_message(discovery, classification):
    """Build the user message containing discovery and classification data."""
    skills_summary = []
    for skill in discovery.get("skills", []):
        skills_summary.append(f"- {skill.get('name', 'unknown')}: {skill.get('description', 'no description')}")

    integrations = discovery.get("integrations", [])
    channels = discovery.get("channels", [])

    risks_by_category = classification.get("risksByCategory", {})
    risks_by_skill = classification.get("risksBySkill", {})
    overall_risk = classification.get("overallRiskLevel", "UNKNOWN")

    parts = [
        "Generate interview questions tailored to this workspace environment.",
        "",
        f"## Overall Risk Level: {overall_risk}",
        "",
        "## Discovered Skills",
        *(skills_summary if skills_summary else ["- (none)"]),
        "",
        "## Detected Integrations",
        *(f"- {i}" for i in integrations) if integrations else ["- (none)"],
        "",
        "## Communication Channels",
        *(f"- {c}" for c in channels) if channels else ["- (none)"],
        "",
        "## Risk Classification by Category",
        json.dumps(risks_by_category, indent=2),
        "",
        "## Risk Classification by Skill",
        json.dumps(risks_by_skill, indent=2),
    ]

    return "\n".join(parts)


# ---------------------------------------------------------------------------
# Response parsing
# ---------------------------------------------------------------------------

def parse_response(raw_text):
    """Parse JSON from LLM response, handling markdown fences."""
    cleaned = raw_text.strip()
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```(?:json)?\s*\n?", "", cleaned)
        cleaned = re.sub(r"\n?```\s*$", "", cleaned)

    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        match = re.search(r'\{[\s\S]*\}', cleaned)
        if match:
            try:
                return json.loads(match.group(0))
            except json.JSONDecodeError:
                pass
        print(f"Error: Could not parse LLM response as JSON", file=sys.stderr)
        print(f"Raw response (first 500 chars): {raw_text[:500]}", file=sys.stderr)
        sys.exit(1)


def validate_questions(data):
    """Basic validation of the generated questions structure."""
    if not isinstance(data, dict):
        print("Error: Response is not a JSON object", file=sys.stderr)
        sys.exit(1)

    if "categories" not in data or not isinstance(data.get("categories"), dict):
        print("Warning: Missing or invalid 'categories' - backfilling defaults.", file=sys.stderr)
        data["categories"] = {}

    if "questions" not in data or not isinstance(data.get("questions"), list):
        print("Warning: Missing or invalid 'questions' - backfilling defaults.", file=sys.stderr)
        data["questions"] = []

    required_ids = {"user_name", "timezone", "deletion_policy", "external_comms_policy",
                    "data_exfiltration_policy", "sensitive_data_types",
                    "violation_notification", "monitoring_frequency"}
    found_ids = {q["id"] for q in data["questions"] if "id" in q}
    missing = required_ids - found_ids

    if missing:
        print(f"Warning: Missing core questions: {', '.join(sorted(missing))}. Backfilling defaults.", file=sys.stderr)

    # Ensure core categories exist
    for category_id, meta in CORE_CATEGORIES.items():
        if category_id not in data["categories"]:
            data["categories"][category_id] = meta

    # Backfill missing core questions with deterministic defaults
    existing_ids = {q.get("id") for q in data["questions"] if isinstance(q, dict)}
    for question in CORE_QUESTIONS:
        if question["id"] not in existing_ids:
            data["questions"].append(question)

    return data


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    input_data = sys.stdin.read()
    if not input_data.strip():
        print("Error: No input on stdin. Pipe discovery+classification JSON.", file=sys.stderr)
        sys.exit(1)

    try:
        data = json.loads(input_data)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON on stdin: {e}", file=sys.stderr)
        sys.exit(1)

    # Input can be either the classification output (which contains discovery nested)
    # or a combined {discovery, classification} object
    if "discovery" in data and "classification" in data:
        discovery = data["discovery"]
        classification = data["classification"]
    elif "discovery" in data:
        discovery = data["discovery"]
        classification = data
    else:
        # Assume it's the classification output which embeds discovery info
        discovery = data
        classification = data

    user_message = build_user_message(discovery, classification)
    raw_response = call_llm(SYSTEM_PROMPT, user_message)
    questions = parse_response(raw_response)
    questions = validate_questions(questions)

    json.dump(questions, sys.stdout, indent=2)
    sys.stdout.write("\n")
    print(f"Generated {len(questions['questions'])} questions across {len(questions['categories'])} categories.", file=sys.stderr)


if __name__ == "__main__":
    main()
```

### scripts/monitor.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# monitor.sh - Monitor workspace for guardrail changes and violations
# Outputs JSON report to stdout, progress to stderr

WORKSPACE="${WORKSPACE:-/home/ubuntu/.openclaw/workspace}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CONFIG_FILE="$WORKSPACE/guardrails-config.json"
MEMORY_DIR="$WORKSPACE/memory"

>&2 echo "🔍 Monitoring guardrails..."

# Helper: check if config exists
check_config_exists() {
    if [[ ! -f "$CONFIG_FILE" ]]; then
        >&2 echo "⚠️  No guardrails config found - run 'guardrails setup' first"
        jq -n '{
            status: "needs-attention",
            reason: "no-config",
            message: "Guardrails not configured. Run guardrails setup to create your security policies.",
            timestamp: (now | strftime("%Y-%m-%dT%H:%M:%SZ"))
        }'
        exit 0
    fi
}

# Run discovery and classification
run_discovery() {
    >&2 echo "  📦 Running discovery..."
    bash "$SCRIPT_DIR/discover.sh" 2>/dev/null
}

run_classification() {
    >&2 echo "  🔍 Classifying risks..."
    python3 "$SCRIPT_DIR/classify-risks.py" 2>/dev/null
}

# Portable mtime/epoch helpers (GNU/BSD/macOS)
get_file_mtime() {
    local file="$1"
    if stat -c %Y "$file" >/dev/null 2>&1; then
        stat -c %Y "$file"
    elif stat -f %m "$file" >/dev/null 2>&1; then
        stat -f %m "$file"
    else
        python3 - "$file" <<'PY'
import os, sys
try:
    print(int(os.path.getmtime(sys.argv[1])))
except Exception:
    print(0)
PY
    fi
}

get_iso_epoch() {
    local ts="$1"
    if date -d "$ts" +%s >/dev/null 2>&1; then
        date -d "$ts" +%s
    elif date -j -f "%Y-%m-%dT%H:%M:%SZ" "$ts" +%s >/dev/null 2>&1; then
        date -j -f "%Y-%m-%dT%H:%M:%SZ" "$ts" +%s
    else
        python3 - "$ts" <<'PY'
import sys, datetime
ts = sys.argv[1]
try:
    dt = datetime.datetime.fromisoformat(ts.replace("Z", "+00:00"))
    print(int(dt.timestamp()))
except Exception:
    print(0)
PY
    fi
}

# Compare current state against config
compare_state() {
    local current_discovery="$1"
    local current_classification="$2"
    local config="$3"
    
    local changes_json="[]"
    local needs_review=false
    
    # Extract skill lists
    local current_skills=$(echo "$current_discovery" | jq -r '.skills[].name' | sort)
    local config_skills=$(echo "$config" | jq -r '.discovery.skills[].name // empty' | sort)
    
    # Find new skills
    while IFS= read -r skill; do
        if [[ -n "$skill" ]] && ! echo "$config_skills" | grep -qx "$skill"; then
            changes_json=$(echo "$changes_json" | jq --arg skill "$skill" \
                '. += [{type: "new-skill", skill: $skill, message: "New skill installed"}]')
            needs_review=true
        fi
    done <<< "$current_skills"
    
    # Find removed skills
    while IFS= read -r skill; do
        if [[ -n "$skill" ]] && ! echo "$current_skills" | grep -qx "$skill"; then
            changes_json=$(echo "$changes_json" | jq --arg skill "$skill" \
                '. += [{type: "removed-skill", skill: $skill, message: "Skill removed"}]')
        fi
    done <<< "$config_skills"
    
    # Check for risk level changes
    local current_risk=$(echo "$current_classification" | jq -r '.overallRiskLevel')
    local config_risk=$(echo "$config" | jq -r '.classification.overallRiskLevel // "UNKNOWN"')
    
    if [[ "$current_risk" != "$config_risk" ]]; then
        changes_json=$(echo "$changes_json" | jq --arg old "$config_risk" --arg new "$current_risk" \
            '. += [{type: "risk-level-change", old: $old, new: $new, message: "Risk level changed"}]')
        needs_review=true
    fi
    
    # Check if GUARDRAILS.md was manually modified
    if [[ -f "$WORKSPACE/GUARDRAILS.md" ]]; then
        local config_timestamp=$(echo "$config" | jq -r '.generated // "1970-01-01T00:00:00Z"')
        local file_timestamp=$(get_file_mtime "$WORKSPACE/GUARDRAILS.md")
        local config_epoch=$(get_iso_epoch "$config_timestamp")
        
        if [[ "$file_timestamp" -gt "$config_epoch" ]]; then
            changes_json=$(echo "$changes_json" | jq \
                '. += [{type: "manual-edit", message: "GUARDRAILS.md was manually edited"}]')
        fi
    fi
    
    echo "$changes_json"
    
    if [[ "$needs_review" == "true" ]]; then
        return 1
    else
        return 0
    fi
}

# Check memory files for guardrail keywords
check_memory_violations() {
    local violations_json="[]"
    
    if [[ ! -d "$MEMORY_DIR" ]]; then
        echo "$violations_json"
        return 0
    fi
    
    >&2 echo "  📝 Checking memory for incidents..."
    
    # Keywords that indicate potential violations
    local keywords=("blocked" "violation" "guardrail" "unauthorized" "denied" "restricted access")
    
    # Check recent memory files (last 7 days)
    for file in "$MEMORY_DIR"/*.md; do
        if [[ ! -f "$file" ]]; then continue; fi
        
        local filename=$(basename "$file")
        local file_age_days=$(( ($(date +%s) - $(stat -c %Y "$file")) / 86400 ))
        
        if [[ $file_age_days -gt 7 ]]; then continue; fi
        
        for keyword in "${keywords[@]}"; do
            if grep -qi "$keyword" "$file" 2>/dev/null; then
                local context=$(grep -i "$keyword" "$file" | head -n 3)
                violations_json=$(echo "$violations_json" | jq --arg file "$filename" --arg keyword "$keyword" --arg context "$context" \
                    '. += [{file: $file, keyword: $keyword, context: $context}]')
            fi
        done
    done
    
    echo "$violations_json"
}

# Main monitoring logic
main() {
    check_config_exists
    
    local config=$(cat "$CONFIG_FILE")
    local current_discovery=$(run_discovery)
    local current_classification=$(echo "$current_discovery" | run_classification)
    
    local changes
    local review_needed=false
    
    if changes=$(compare_state "$current_discovery" "$current_classification" "$config"); then
        review_needed=false
    else
        review_needed=true
    fi
    
    local violations=$(check_memory_violations)
    local violation_count=$(echo "$violations" | jq 'length')
    
    # Determine overall status
    local status="ok"
    local message="Guardrails monitoring complete. No issues detected."
    
    if [[ "$review_needed" == "true" ]]; then
        status="review-recommended"
        message="Changes detected. Run 'guardrails review' to update your configuration."
    fi
    
    if [[ "$violation_count" -gt 0 ]]; then
        status="needs-attention"
        message="Potential guardrail violations detected in memory logs."
    fi
    
    >&2 echo ""
    >&2 echo "✅ Monitoring complete: $status"
    >&2 echo ""
    
    # Build report
    jq -n \
        --arg status "$status" \
        --arg message "$message" \
        --argjson changes "$changes" \
        --argjson violations "$violations" \
        --argjson current_discovery "$current_discovery" \
        --argjson current_classification "$current_classification" \
        '{
            timestamp: (now | strftime("%Y-%m-%dT%H:%M:%SZ")),
            status: $status,
            message: $message,
            changes: $changes,
            violations: $violations,
            currentState: {
                discovery: $current_discovery,
                classification: $current_classification
            }
        }'
}

main "$@"
```

