---
name: clawhub-skill-creator
description: Create effective skills for clawhub registry. Use when: (1) Creating new skill for publication, (2) Updating existing skill metadata, (3) Optimizing skill structure for AI agents, (4) Validating skill before publish, (5) Understanding clawhub-specific requirements.
---

# Clawhub Skill Creator

Complete guide for creating skills compatible with clawhub registry and optimized for AI agent usage.

## Language Rule

**Skill description must be in English**, unless context requires otherwise (examples, comments, etc. may use other languages when appropriate).

- `description` in frontmatter: English only
- SKILL.md body: English preferred
- Examples, code comments: Any language as needed
- References: Any language as appropriate for domain

## Quick Start

### Create New Skill

```bash
# Run initializer
./scripts/init-skill.sh my-skill

# Or manually create structure
mkdir -p my-skill/{references,scripts,assets}
touch my-skill/SKILL.md my-skill/_meta.json my-skill/LICENSE.txt
```

## Skill Creation Workflow

### Phase 1: Understand Requirements

**Before writing any code, clarify:**

1. **What problem does this skill solve?**
   - Concrete use cases (2-3 examples)
   - Target queries that should trigger skill

2. **Who will use this skill?**
   - AI agents (primary audience for clawhub)
   - Expected context (tools available, environment)

3. **What resources are needed?**
   - References for detailed docs?
   - Assets for templates?
   - Scripts for automation?

**Output:** Clear understanding of skill scope and triggers.

### Phase 2: Plan Structure

**Choose pattern based on complexity:**

| Complexity | Structure | When to Use |
|------------|-----------|-------------|
| Simple | SKILL.md only | <100 lines, single purpose |
| Medium | + references/ | 100-300 lines, some details |
| Complex | + references/ + assets/ | >300 lines, multi-domain |

**Decide on resources:**
- Which references needed? (docs, examples, patterns)
- Which assets needed? (templates, configs)
- Which scripts needed? (validation, packaging)

**Output:** Directory structure and resource list.

### Phase 3: Initialize Structure

```bash
# Create directory
mkdir -p my-skill/{references,scripts,assets}

# Create required files
touch my-skill/SKILL.md
touch my-skill/_meta.json
touch my-skill/LICENSE.txt
```

**Required files for clawhub:**
```
my-skill/
├── SKILL.md              # Instructions and metadata (required)
├── _meta.json            # Registry metadata (required)
├── LICENSE.txt           # License file (required)
├── references/           # Optional: detailed documentation
├── scripts/              # Optional: automation scripts
└── assets/               # Optional: templates, resources
```

### Phase 4: Write SKILL.md

#### Frontmatter (YAML)

```yaml
---
name: skill-name
description: What it does. Use when: (1) trigger-1, (2) trigger-2, (3) trigger-3.
---
```

**Critical rules:**
- `name` must match directory name
- `description` is ONLY trigger mechanism — include all "when to use" here
- `description` must be in **English**
- Only `name` and `description` are required in frontmatter

#### Body Structure

```markdown
# Skill Title

Brief purpose (1-2 sentences).

## Quick Start

**Linux/Mac:**
```bash
command --option
```

**Windows CMD:**
```cmd
command --option
```

**PowerShell:**
```powershell
command --option
```

## When to Use

- Situation 1: What to do
- Situation 2: What to do
- Situation 3: What to do

## Workflow

1. **Step one**: Description
2. **Step two**: Description
3. **Step three**: Description

## Resources

- `references/advanced.md` - For complex cases
- `references/examples.md` - Usage examples
- `assets/template.txt` - Starting template
```

**Writing guidelines:**
- Imperative voice ("Open file", not "You should open file")
- Concrete examples over abstract explanations
- Platform-aware commands
- Navigation to references
- English preferred for body text

### Phase 5: Create _meta.json

```json
{
  "name": "skill-name",
  "version": "1.0.0",
  "description": "Short description for registry listing",
  "requires": {
    "env": ["ENV_VAR_1", "ENV_VAR_2"],
    "credentials": ["credential_name"]
  },
  "tags": ["tag1", "tag2", "latest"]
}
```

**Fields explained:**
- `name`: Must match directory and SKILL.md frontmatter
- `version`: Semver (X.Y.Z), check registry before setting
- `description`: For registry listing, must be in **English**
- `requires.env`: Environment variables needed
- `requires.credentials`: Credentials needed
- `tags`: Include "latest" for discoverability

### Phase 6: Add LICENSE.txt

Choose license (MIT recommended):

```
MIT License

Copyright (c) 2025 [Author]

Permission is hereby granted...
```

### Phase 7: Write References (if needed)

Create files in `references/`:

```markdown
# Reference Title

Detailed documentation here.

## Section

Content...
```

**Guidelines:**
- One topic per file
- <5K words per file
- Link from SKILL.md with clear context
- No deeply nested references
- Language: English preferred, domain-specific allowed

### Phase 8: Validate Locally

```bash
# Check structure
./scripts/validate.sh my-skill

# Or manual checks:
# - SKILL.md exists and has frontmatter
# - _meta.json is valid JSON
# - LICENSE.txt exists
# - No README.md, CHANGELOG.md
# - Line count < 300
# - References linked correctly
```

**Validation checklist:**
- [ ] Directory name matches `name` in frontmatter and _meta.json
- [ ] `description` in English, includes "Use when:" triggers
- [ ] SKILL.md < 300 lines
- [ ] _meta.json valid JSON
- [ ] No extraneous files (README, CHANGELOG)
- [ ] References exist and linked
- [ ] Token estimate < 10K

### Phase 9: Test with Agent

**Trigger test:**
- Does skill activate for intended queries?
- Does description correctly trigger skill?

**Workflow test:**
- Can agent follow steps without clarification?
- Are commands clear and executable?

**Resource test:**
- Are references loaded at appropriate time?
- Is navigation clear?

**Edge case test:**
- How does skill handle errors?
- Are platform differences handled?

### Phase 10: Iterate (if needed)

If tests reveal issues:

1. **Identify problem**
   - Trigger not working? → Fix description
   - Workflow unclear? → Rewrite steps
   - Missing info? → Add reference

2. **Update files**
   - SKILL.md, _meta.json, or references

3. **Re-validate and re-test**
   - Go back to Phase 8

4. **Repeat until satisfied**

**Iterate cycle:** Phase 8 → Phase 9 → Phase 10 (loop) → Phase 11

### Phase 11: Check Version

**Before publishing, verify current registry version:**

```bash
# Check current registry version
clawhub inspect skill-name --json | grep version

# Ensure new version follows semver:
# 1.0.0 → 1.0.1 (patch: bug fixes)
# 1.0.0 → 1.1.0 (minor: new features)
# 1.0.0 → 2.0.0 (major: breaking changes)

# Never downgrade! (1.1.0 → 1.0.2 is wrong)
```

**Update _meta.json with correct version:**

```json
{
  "version": "1.0.1"
}
```

### Phase 12: Package

```bash
# Create .skill package for distribution
./scripts/package-skill.sh my-skill ./dist

# Output: dist/my-skill.skill
# Validates structure before packaging
```

**Package contains:**
- All skill files
- Validated structure
- Ready for distribution

### Phase 13: Publish

```bash
cd my-skill

# Publish to clawhub
clawhub publish . --version 1.0.1 --changelog "Description of changes"

# Verify publication
clawhub inspect skill-name
```

**After publish:**
- Skill available in registry
- Others can install via `clawhub install skill-name`

## Required Files for Clawhub

### SKILL.md

Instructions and metadata:
- YAML frontmatter (name, description in English)
- Markdown body (workflow, examples)
- Navigation to references

### _meta.json

Registry metadata:
```json
{
  "name": "skill-name",
  "version": "1.0.0",
  "description": "Registry listing description in English",
  "requires": {
    "env": [],
    "credentials": []
  },
  "tags": ["latest"]
}
```

### LICENSE.txt

License file (MIT, Apache-2.0, etc.)

## Resources

- `references/skill-structure.md` - Directory structure patterns
- `references/agent-first-design.md` - Designing for AI vs humans
- `references/token-optimization.md` - Minimizing context usage
- `references/cross-platform.md` - Platform-aware scripts
- `references/validation-checklist.md` - Pre-publish checks
- `references/versioning.md` - Semver best practices

## Key Principles

### 1. Agent-First Design

Skills used by AI agents, not humans:
- ❌ No interactive prompts
- ❌ No platform-specific scripts (use knowledge instead)
- ✅ Command templates for all platforms
- ✅ Clear navigation to references

### 2. Progressive Disclosure

```
Level 1: Metadata (name + description)     → Always loaded
Level 2: SKILL.md body                      → On trigger
Level 3: Resources (references/, assets/)   → On demand
```

### 3. Token Budget

| Component | Target | Max |
|-----------|--------|-----|
| Metadata | 50 words | 100 words |
| SKILL.md | 200 lines | 300 lines |
| References | 3K words | 5K words |
| Total | 5K tokens | 10K tokens |

### 4. Cross-Platform Awareness

**Instead of script:**
```markdown
## Commands

**Linux/Mac:**
```bash
command --option
```

**Windows CMD:**
```cmd
command --option
```

**PowerShell:**
```powershell
command --option
```
```

**Agent chooses** appropriate variant based on detected platform.

### 5. English Language for Descriptions

**Required in English:**
- `description` in SKILL.md frontmatter
- `description` in _meta.json
- Main workflow instructions

**May use other languages:**
- Code examples
- Comments
- Domain-specific references
- User-facing examples

## Scripts

- `scripts/init-skill.sh` - Initialize new skill structure
- `scripts/package-skill.sh` - Package skill for distribution
- `scripts/validate.sh` - Validate skill structure

## Anti-Patterns

❌ **Don't:**
- Put "When to use" only in body (must be in description)
- Use non-English description in frontmatter
- Duplicate info between SKILL.md and references
- Create README.md, CHANGELOG.md (clutter)
- Use platform-specific scripts (sh/bat)
- Write passive voice ("You should")
- Include generic background theory
- Skip validation before publish
- Forget to bump version
- Publish without testing

✅ **Do:**
- Write description in English
- Start with concrete examples
- Move details to references/
- Use imperative voice ("Do X")
- Challenge every sentence's value
- Test with real agent queries
- Validate before publish
- Follow semver strictly
- Iterate based on test results

## [Additional Markdown]

### references/agent-first-design.md

# Agent-First Design

**Key insight:** Skills are used by AI agents, not humans.

## Human vs Agent Usage

| Aspect | Human Skill | Agent Skill |
|--------|-------------|-------------|
| Navigation | Click, scroll | Read, parse, decide |
| Input | Interactive prompts | Command templates |
| Context | Can skim, skip | Must read linearly |
| Platform | One at a time | Must detect and adapt |
| Attention | Can be long | Limited by token budget |

## Design Implications

### 1. No Interactive Scripts

❌ **Bad for agent:**
```bash
#!/bin/bash
read -p "Enter filename: " filename
read -p "Enter option [y/n]: " option
```

✅ **Good for agent:**
```markdown
## Usage

```bash
# Template: process.sh <input> <option>
process.sh data.txt y
```
```

Agent fills template based on context, no interaction needed.

### 2. Platform Detection, Not Assumption

❌ **Bad:**
```bash
#!/bin/bash  # Linux only
```

✅ **Good:**
```markdown
## Commands

**Linux/Mac:**
```bash
protoc --cpp_out=. message.proto
```

**Windows CMD:**
```cmd
protoc --cpp_out=. message.proto
```

**PowerShell:**
```powershell
protoc --cpp_out=. (Get-ChildItem *.proto)
```
```

Agent detects platform and chooses appropriate command.

### 3. Explicit Navigation

❌ **Bad:**
```markdown
See advanced guide for details.
```

✅ **Good:**
```markdown
## Advanced Topics

- Batch processing → [BATCH.md](references/BATCH.md)
- Error handling → [ERRORS.md](references/ERRORS.md)
- Performance tuning → [PERFORMANCE.md](references/PERFORMANCE.md)
```

Agent knows exactly what to load and when.

### 4. Token-Efficient Structure

Agent reads linearly. Structure for scanability:

```markdown
## Quick Command
```bash
easy-to-copy command
```

## When to Use
- Case 1: trigger
- Case 2: trigger

## Resources
- [DETAILS.md](references/DETAILS.md)
```

Frontload what agent needs most.

### 5. Imperative Voice

❌ **Passive (verbose):**
> "The file should be opened by using the OpenFile tool before any operations can be performed."

✅ **Imperative (concise):**
> "Open the file with OpenFile tool."

Saves tokens, clearer for agent parsing.

### 6. Examples Over Explanations

❌ **Theory-heavy:**
> "PDF rotation is a complex operation that involves transforming the coordinate system..."

✅ **Example-driven:**
> ```bash
> # Rotate PDF 90 degrees
> scripts/rotate.py input.pdf 90 output.pdf
> ```

Agent learns from patterns, not descriptions.

## Testing with Agents

Before publishing:

1. **Trigger test:** Does skill activate for intended queries?
2. **Workflow test:** Can agent follow steps without clarification?
3. **Resource test:** Are references loaded at right time?
4. **Edge case test:** How does agent handle errors?

## Red Flags

Watch for these anti-patterns:

- [ ] "See documentation for details" (without link)
- [ ] "Run setup script first" (interactive)
- [ ] "For advanced users..." (vague condition)
- [ ] "It depends on your environment..." (not actionable)

Fix: Make explicit, conditional, with clear navigation.

### references/skill-structure.md

# Skill Structure Patterns

## Minimal Skill

For simple, focused tasks:

```
minimal-skill/
├── SKILL.md          # Everything inline
├── _meta.json        # Registry metadata
└── LICENSE.txt       # Apache-2.0 or MIT
```

**When to use:** Single-purpose skills, <100 lines of instructions.

## Standard Skill

For most use cases:

```
standard-skill/
├── SKILL.md
├── _meta.json
├── LICENSE.txt
└── references/
    └── advanced.md   # Detailed docs
```

**When to use:** Multi-step workflows, need examples or edge cases.

## Complex Skill

For domain-heavy or multi-variant skills:

```
complex-skill/
├── SKILL.md              # Overview + navigation
├── _meta.json
├── LICENSE.txt
├── references/
│   ├── quickstart.md     # Fast path
│   ├── domain-a.md       # Variant A details
│   ├── domain-b.md       # Variant B details
│   └── examples.md       # Use cases
└── assets/
    └── template.txt      # Reusable template
```

**When to use:** Multiple domains, frameworks, or complex configurations.

## Directory Purposes

### references/

Documentation loaded on demand:
- Detailed guides
- API documentation
- Configuration schemas
- Examples and patterns

### scripts/

**Avoid if possible.** If needed:
- Must be cross-platform (Python preferred)
- No external dependencies
- Clear input/output contract
- Document in SKILL.md, not inline

### assets/

Files used in output:
- Templates
- Boilerplate code
- Configuration files
- Static resources

## File Naming

| File | Convention |
|------|------------|
| SKILL.md | Exactly this name |
| _meta.json | Exactly this name |
| references/ | snake_case.md |
| scripts/ | snake_case.py (or .sh if unavoidable) |
| assets/ | descriptive-name.ext |

## What NOT to Include

❌ **Never:**
- README.md
- CHANGELOG.md
- INSTALL.md
- .gitignore (clawhub handles this)
- Test files
- Build artifacts

**Why:** Clutter increases token usage without value.

### references/token-optimization.md

# Token Optimization

## The 100-300-5000 Rule

| Component | Soft Limit | Hard Limit |
|-----------|------------|------------|
| Metadata (name+description) | 50 words | 100 words |
| SKILL.md body | 200 lines | 300 lines |
| Single reference | 3K words | 5K words |
| Total footprint | 5K tokens | 10K tokens |

## Core Principle

**Context window is a public good.**

Every token in your skill competes with:
- System prompt (~2K tokens)
- Conversation history
- Other skills' metadata
- User's actual request

**Challenge every sentence:** "Does Claude really need this?"

## Technique 1: Ruthless Editing

### Before (verbose, ~500 tokens)
```markdown
## PDF Rotation

PDF rotation is the process of changing the orientation of pages in a PDF document. This is useful when pages are scanned in the wrong orientation or when you need to adjust the layout for presentation purposes. The rotation can be 90, 180, or 270 degrees.

To rotate a PDF, you need to use a PDF manipulation library. There are several libraries available including PyPDF2, pdfplumber, and pikepdf. Each has its own advantages and disadvantages.

### Using pdfplumber

pdfplumber is a Python library that provides a high-level interface for working with PDF files. It is built on top of pdfminer.six and provides additional functionality for extracting text and tables.

To install pdfplumber:
```bash
pip install pdfplumber
```

To rotate a PDF using pdfplumber:
```python
import pdfplumber
# ... 20 lines of code
```
```

### After (concise, ~50 tokens)
```markdown
## Rotate PDF

```bash
python scripts/rotate.py input.pdf 90  # 90, 180, or 270
```

See [ROTATION.md](references/ROTATION.md) for batch processing.
```

**10x reduction.** Same functionality.

## Technique 2: Command Templates

Replace explanations with copy-paste commands:

```markdown
## Common Operations

```bash
# Extract text from single PDF
python scripts/extract.py document.pdf

# Extract from multiple PDFs
python scripts/extract.py *.pdf --output ./texts/

# Extract specific pages
python scripts/extract.py doc.pdf --pages 1,5-10
```
```

No need to explain what extraction is — examples show it.

## Technique 3: Progressive Detail

Start minimal, link to details:

```markdown
## Quick Start

```bash
python scripts/process.py input.pdf
```

## Options

| Task | Command | Details |
|------|---------|---------|
| Extract text | `--extract` | [EXTRACT.md](references/EXTRACT.md) |
| Rotate | `--rotate 90` | [ROTATE.md](references/ROTATE.md) |
```

## Technique 4: Table Over List

Tables compress information:

### List (verbose)
```markdown
## Supported Formats

- PDF: Portable Document Format, good for documents
- PNG: Portable Network Graphics, good for images with transparency
- JPEG: Joint Photographic Experts Group, good for photos
```

### Table (concise)
```markdown
## Supported Formats

| Format | Use For |
|--------|---------|
| PDF | Documents |
| PNG | Transparent images |
| JPEG | Photos |
```

## Technique 5: Remove Boilerplate

❌ **Don't include:**
- "Introduction" sections
- "Overview" that restates description
- "Prerequisites" that are obvious
- "Conclusion" or "Summary"

✅ **Start immediately:**
```markdown
---
description: "X processing. Use when..."
---

# X Processing

## Quick Command
...
```

## Technique 6: Imperative Voice

Active voice saves tokens:

| Passive | Imperative | Savings |
|---------|------------|---------|
| "You should open the file" | "Open the file" | 2 words |
| "The script can be executed" | "Run the script" | 3 words |
| "It is important to note" | (delete) | 5 words |

## Measuring Token Count

Approximate formulas:
```
Words to tokens: ~1.5 tokens/word
Lines to tokens: ~5-10 tokens/line
```

Quick check:
```bash
# Count words in SKILL.md
wc -w .qwen/skills/my-skill/SKILL.md

# Target: <500 words for metadata + body
```

## Red Flags (Token Bloat)

Watch for these patterns:

1. **"In order to"** → "To" (3→1 words)
2. **"It is important to note that"** → Delete
3. **"As mentioned previously"** → Delete
4. **Long code comments** → Remove or shorten
5. **Multiple examples for same concept** → Keep best one

## Checklist

Before publishing:

- [ ] Every paragraph justifies its tokens
- [ ] Examples replace explanations
- [ ] Tables used for structured data
- [ ] No boilerplate sections
- [ ] Imperative voice throughout
- [ ] SKILL.md < 300 lines
- [ ] References < 5K words each

### references/validation-checklist.md

# Validation Checklist

Before publishing skill to clawhub:

## Structure

- [ ] `SKILL.md` exists in root
- [ ] `_meta.json` exists in root
- [ ] `LICENSE.txt` exists in root
- [ ] Directory name matches `name` in frontmatter
- [ ] No extraneous files (README.md, CHANGELOG.md, etc.)

## Metadata

- [ ] `_meta.json` has valid JSON
- [ ] `name` matches directory name
- [ ] `version` follows semver (X.Y.Z)
- [ ] `description` is concise (<100 words)
- [ ] `requires.env` lists all needed env vars
- [ ] `requires.credentials` lists all needed credentials
- [ ] `tags` includes "latest"

## SKILL.md

- [ ] Valid YAML frontmatter
- [ ] `name` field present
- [ ] `description` field present with "Use when:" triggers
- [ ] Body < 300 lines
- [ ] Imperative voice throughout
- [ ] No duplicate content with references
- [ ] Every resource file referenced
- [ ] Platform-aware commands (if applicable)

## References

- [ ] Files referenced from SKILL.md actually exist
- [ ] No deeply nested references (max 1 level)
- [ ] Each reference < 5K words
- [ ] No duplicate content between files

## Scripts (if any)

- [ ] Cross-platform or platform-aware
- [ ] No interactive prompts
- [ ] No external dependencies (or documented)
- [ ] Tested and working

## Token Budget

- [ ] Metadata: <100 words
- [ ] SKILL.md: <300 lines
- [ ] References: <5K words each
- [ ] Total: <10K tokens

## Agent Testing

- [ ] Skill triggers for intended queries
- [ ] Agent can follow workflow without clarification
- [ ] References loaded at appropriate time
- [ ] Edge cases handled

## Version Check

- [ ] Checked current version: `clawhub inspect skill-name`
- [ ] New version follows semver
- [ ] Not downgrading (1.1.0 → 1.0.2 is wrong)
- [ ] Changelog describes changes

## Pre-Publish Commands

```bash
# Validate JSON
jq . _meta.json

# Check line count
wc -l SKILL.md

# Check word counts
wc -w references/*.md

# Test with agent (manual)
# ...

# Publish
clawhub publish . --version X.Y.Z --changelog "Description"
```

### references/versioning.md

# Versioning Best Practices

## Semantic Versioning

Format: `MAJOR.MINOR.PATCH`

| Version | Change Type | Example |
|---------|-------------|---------|
| 1.0.0 → 1.0.1 | Patch: bug fixes | Fix typo, correct command |
| 1.0.0 → 1.1.0 | Minor: new features | Add reference, new pattern |
| 1.0.0 → 2.0.0 | Major: breaking changes | Rename skill, remove features |

## Critical Rule

**Never downgrade version.**

❌ **Wrong:**
```
1.1.0 → 1.0.2  (downgrade!)
```

✅ **Correct:**
```
1.1.0 → 1.1.1  (patch)
1.1.0 → 1.2.0  (minor)
```

## Before Publishing

Always check current version:

```bash
clawhub inspect skill-name --json | grep version
```

Or check registry:
```bash
clawhub list | grep skill-name
```

## Changelog Guidelines

Good changelog entries:

```
"Add cross-platform command examples"
"Fix: correct CMake integration syntax"
"Update: optimize token usage in SKILL.md"
"Breaking: rename env var ZVUKOGRAM_TOKEN → ZVUK_API_TOKEN"
```

## Common Mistakes

### 1. Version Confusion

Problem: Local `_meta.json` says 1.0.0, registry has 1.1.0.

Solution: Always check registry before publishing.

### 2. Skip Versions

Problem: Jump from 1.0.0 to 1.2.0 without 1.1.0.

Solution: Use sequential versions unless intentional.

### 3. Patch as Minor

Problem: Bug fix published as minor (1.0.0 → 1.1.0).

Solution: Bug fixes = patch, features = minor.

## Version Check Script

```bash
#!/bin/bash
SKILL=$1
CURRENT=$(clawhub inspect $SKILL --json 2>/dev/null | jq -r '.latestVersion.version')
LOCAL=$(jq -r '.version' _meta.json)

echo "Registry: $CURRENT"
echo "Local:    $LOCAL"

if [ "$LOCAL" = "$CURRENT" ]; then
    echo "ERROR: Version not bumped!"
    exit 1
fi

echo "OK: Version updated"
```

## Post-Publish Verification

After publishing:

```bash
# Verify published
clawhub inspect skill-name

# Check version correct
clawhub list | grep skill-name

# Test install (optional)
clawhub install skill-name --dry-run
```


## [Inlined Source Files]

### LICENSE.txt

```text
MIT License

Copyright (c) 2025

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### _meta.json

```json
{
  "owner": "erview",
  "slug": "clawhub-skill-creator",
  "displayName": "Clawhub Skill Creator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771779323761,
    "commit": "https://github.com/openclaw/skills/commit/94da799cf14e87c4caa686621341e3c2efbad760"
  },
  "history": []
}
```

### scripts/init-skill.sh

```shell
#!/bin/bash
#
# Initialize new skill for clawhub
# Usage: ./init-skill.sh <skill-name>
#

set -e

SKILL_NAME="${1:-}"

if [[ -z "$SKILL_NAME" ]]; then
    echo "Error: Skill name required"
    echo "Usage: $0 <skill-name>"
    exit 1
fi

if [[ ! "$SKILL_NAME" =~ ^[a-z0-9-]+$ ]]; then
    echo "Error: Skill name must be lowercase alphanumeric with hyphens"
    exit 1
fi

if [[ -d "$SKILL_NAME" ]]; then
    echo "Error: Directory already exists: $SKILL_NAME"
    exit 1
fi

mkdir -p "$SKILL_NAME"

cat > "$SKILL_NAME/SKILL.md" << EOF
---
name: $SKILL_NAME
description: What this skill does. Use when: (1) trigger-1, (2) trigger-2, (3) trigger-3.
---

# Skill Title

Brief purpose (1-2 sentences).

## Quick Start

\`\`\`bash
# Example command
\`\`\`

## Workflow

1. Step one
2. Step two
3. Step three

## Resources

- \`references/advanced.md\` - For complex cases
EOF

cat > "$SKILL_NAME/_meta.json" << EOF
{
  "name": "$SKILL_NAME",
  "version": "1.0.0",
  "description": "Short description for registry",
  "requires": {
    "env": [],
    "credentials": []
  },
  "tags": ["latest"]
}
EOF

cat > "$SKILL_NAME/LICENSE.txt" << EOF
MIT License

Copyright (c) $(date +%Y)

Permission is hereby granted...
EOF

echo "✅ Created: $SKILL_NAME/"
echo ""
echo "Next steps:"
echo "1. Edit $SKILL_NAME/SKILL.md"
echo "2. Update $SKILL_NAME/_meta.json"
echo "3. Add references/ if needed"
echo "4. Run: clawhub publish $SKILL_NAME --version 1.0.0"
```

### scripts/package-skill.sh

```shell
#!/bin/bash
#
# Package skill for clawhub distribution
# Usage: ./package-skill.sh [skill-path] [output-dir]
#

set -e

SKILL_PATH="${1:-.}"
OUTPUT_DIR="${2:-./dist}"

# Validate skill exists
if [[ ! -d "$SKILL_PATH" ]]; then
    echo "Error: Skill directory not found: $SKILL_PATH"
    exit 1
fi

# Get skill name from directory
SKILL_NAME=$(basename "$SKILL_PATH")

echo "Packaging skill: $SKILL_NAME"
echo "Source: $SKILL_PATH"
echo "Output: $OUTPUT_DIR"

# Validate structure
echo ""
echo "Validating structure..."

if [[ ! -f "$SKILL_PATH/SKILL.md" ]]; then
    echo "❌ SKILL.md not found"
    exit 1
fi
echo "✅ SKILL.md exists"

if [[ ! -f "$SKILL_PATH/_meta.json" ]]; then
    echo "❌ _meta.json not found"
    exit 1
fi
echo "✅ _meta.json exists"

if [[ ! -f "$SKILL_PATH/LICENSE.txt" ]]; then
    echo "❌ LICENSE.txt not found"
    exit 1
fi
echo "✅ LICENSE.txt exists"

# Validate JSON
if ! jq . "$SKILL_PATH/_meta.json" > /dev/null 2>&1; then
    echo "❌ _meta.json is invalid JSON"
    exit 1
fi
echo "✅ _meta.json is valid JSON"

# Check name matches
FRONTMATTER_NAME=$(grep "^name:" "$SKILL_PATH/SKILL.md" | head -1 | sed 's/name:[[:space:]]*//')
META_NAME=$(jq -r '.name' "$SKILL_PATH/_meta.json")

if [[ "$FRONTMATTER_NAME" != "$META_NAME" ]]; then
    echo "❌ Name mismatch: SKILL.md='$FRONTMATTER_NAME', _meta.json='$META_NAME'"
    exit 1
fi
echo "✅ Names match: $META_NAME"

# Check line count
LINE_COUNT=$(wc -l < "$SKILL_PATH/SKILL.md")
if [[ $LINE_COUNT -gt 300 ]]; then
    echo "⚠️  WARNING: SKILL.md has $LINE_COUNT lines (recommended: <300)"
else
    echo "✅ SKILL.md line count: $LINE_COUNT"
fi

# Check for extraneous files
if [[ -f "$SKILL_PATH/README.md" ]]; then
    echo "⚠️  WARNING: README.md found (consider removing)"
fi

if [[ -f "$SKILL_PATH/CHANGELOG.md" ]]; then
    echo "⚠️  WARNING: CHANGELOG.md found (consider removing)"
fi

# Create output directory
mkdir -p "$OUTPUT_DIR"

# Create package (zip with .skill extension)
PACKAGE_FILE="$OUTPUT_DIR/$SKILL_NAME.skill"

echo ""
echo "Creating package: $PACKAGE_FILE"

# Exclude .git and other unnecessary files
cd "$SKILL_PATH" && zip -r "$OLDPWD/$PACKAGE_FILE" . \
    -x "*.git*" \
    -x "*.DS_Store" \
    -x "*__pycache__*" \
    -x "*.pyc" \
    -x "*.pyo" \
    -x "*.egg-info*" \
    -x "node_modules/*"

echo ""
echo "✅ Package created: $PACKAGE_FILE"
echo ""
echo "To publish:"
echo "  clawhub publish $SKILL_PATH --version X.Y.Z"
echo ""
echo "Or install locally:"
echo "  clawhub install $PACKAGE_FILE"
```

