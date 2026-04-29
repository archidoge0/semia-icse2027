---
name: skill-publisher-claw-skill
description: Prepare Claw skills for public release. Use when publishing skills to GitHub or ClawdHub - covers security audit, portability, documentation, git hygiene. Triggers: publish skill, release skill, audit skill, skill checklist, prepare skill for release.
---

# Skill Publisher

Prepare a skill for public release. Run through this checklist before publishing any skill to ensure it's reusable, clean, safe, and well-documented.

## When to Use

- Before pushing a skill to a public repo
- Before submitting to ClawdHub
- When reviewing someone else's skill
- Periodic audits of existing published skills

## Quick Checklist

Run through these in order. Each section has detailed guidance below.

```
[ ] 1. STRUCTURE    - Required files present, logical organization
[ ] 2. SECURITY     - No secrets, keys, PII, or sensitive data  
[ ] 3. PORTABILITY  - No hardcoded paths, works on any machine
[ ] 4. QUALITY      - Clean code, no debug artifacts
[ ] 5. DOCS         - README, SKILL.md, examples complete
[ ] 6. TESTING      - Verified it actually works
[ ] 7. GIT          - Clean history, proper .gitignore, good commits
[ ] 8. METADATA     - License, description, keywords
```

---

## 1. Structure Validation

### Required Files
```
skill-name/
├── SKILL.md          # REQUIRED - Entry point, when to use, quick reference
├── README.md         # REQUIRED - For GitHub/humans
└── [content files]   # The actual skill content
```

### SKILL.md Format
Must include:
- **Header**: Name and one-line description
- **When to Use**: Clear triggers for loading this skill
- **Quick Reference**: Most important info at a glance
- **Detailed sections**: As needed

```markdown
# Skill Name

One-line description of what this skill does.

## When to Use
- Trigger condition 1
- Trigger condition 2

## Quick Reference
[Most important info here]

## [Additional Sections]
[Detailed content]
```

### File Organization
- Group related content logically
- Use clear, descriptive filenames
- Keep files focused (single responsibility)
- Consider load order (what gets read first?)

### Anti-patterns
❌ Single massive file with everything  
❌ Cryptic filenames (`data1.md`, `stuff.md`)  
❌ Circular dependencies between files  
❌ Missing SKILL.md entry point  

---

## 2. Security Audit

### Secrets Scan
Search for and REMOVE:
```bash
# Run in skill directory
grep -rniE "(api[_-]?key|secret|password|token|bearer|auth)" . --include="*.md"
grep -rniE "([a-zA-Z0-9]{32,})" . --include="*.md"  # Long strings that might be keys
grep -rniE "(sk-|pk-|xai-|ghp_|gho_)" . --include="*.md"  # Common key prefixes
```

### Personal Data Scan
Search for and REMOVE:
```bash
grep -rniE "(@gmail|@yahoo|@hotmail|@proton)" . --include="*.md"
grep -rniE "\+?[0-9]{10,}" . --include="*.md"  # Phone numbers
grep -rniE "[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}" . --include="*.md"  # IPs
```

### Sensitive Content Check
- [ ] No internal company information
- [ ] No private URLs or endpoints  
- [ ] No employee names (unless public figures)
- [ ] No financial data
- [ ] No credentials of any kind
- [ ] No session tokens or cookies

### Example Data
If examples need realistic data, use:
- `user@example.com` for emails
- `192.0.2.x` for IPs (RFC 5737 documentation range)
- `example.com` for domains
- Clearly fake names ("Alice", "Bob", "Acme Corp")

---

## 3. Portability Check

### Path Hardcoding
Search and fix:
```bash
grep -rniE "(\/home\/|\/Users\/|C:\\\\|~\/)" . --include="*.md"
grep -rniE "\/[a-z]+\/[a-z]+\/" . --include="*.md"  # Absolute paths
```

Replace with:
- Relative paths (`./config.yaml`)
- Environment variables (`$HOME`, `$XDG_CONFIG_HOME`)
- Platform-agnostic descriptions

### Environment Assumptions
- [ ] No hardcoded usernames
- [ ] No machine-specific paths
- [ ] No assumed installed software (or document requirements)
- [ ] No assumed environment variables (or document them)
- [ ] No OS-specific commands without alternatives

### Dependency Documentation
If the skill requires external tools:
```markdown
## Requirements
- `tool-name` - [installation link]
- Environment variable `API_KEY` must be set
```

---

## 4. Code Quality

### Debug Artifacts
Remove:
```bash
grep -rniE "(TODO|FIXME|XXX|HACK|DEBUG)" . --include="*.md"
grep -rniE "(console\.log|print\(|debugger)" . --include="*.md"
```

### Formatting
- [ ] Consistent markdown style
- [ ] Code blocks have language tags (```python, ```bash)
- [ ] Tables render correctly
- [ ] Links work (no broken references)
- [ ] No trailing whitespace
- [ ] Consistent heading hierarchy

### Content Quality
- [ ] No filler text (e.g., Lorem-ipsum, incomplete markers)
- [ ] No commented-out sections
- [ ] No duplicate content
- [ ] No outdated information
- [ ] Examples are complete and runnable

---

## 5. Documentation

### README.md Checklist
```markdown
# Skill Name

Brief description (1-2 sentences).

## What's Inside
[File listing with descriptions]

## Quick Summary  
[The core value proposition]

## Usage
[How to use this skill]

## Requirements (if any)
[Dependencies, API keys, etc.]

## Links (if relevant)
[Official docs, repos, etc.]

## License
[MIT recommended for skills]
```

### SKILL.md Checklist
- [ ] Clear "When to Use" section with specific triggers
- [ ] Quick reference for most common needs
- [ ] Logical organization of detailed content
- [ ] Cross-references to other files if multi-file

### Examples
- [ ] At least one complete, working example
- [ ] Examples use safe/fake data
- [ ] Examples are tested and verified

---

## 6. Testing

### Functional Testing
1. **Fresh load test**: Load skill in new session, verify it makes sense
2. **Trigger test**: Verify "When to Use" conditions actually match use cases
3. **Example test**: Run through all examples manually
4. **Edge case test**: What happens with unusual inputs?

### Integration Testing
If skill involves tools/commands:
```bash
# Test each command mentioned actually works
# Verify outputs match documentation
```

### Cross-Reference Testing
- [ ] All internal links work
- [ ] All external links are valid
- [ ] File references are correct

### Verification Script (optional but recommended)
Create `test.sh` or document manual test steps:
```bash
#!/bin/bash
# Verify skill integrity
echo "Checking for secrets..."
grep -rniE "(api[_-]?key|secret|password)" . --include="*.md" && exit 1
echo "Checking for hardcoded paths..."
grep -rniE "\/home\/" . --include="*.md" && exit 1
echo "✓ All checks passed"
```

---

## 7. Git Hygiene

### Before First Commit
Create `.gitignore`:
```gitignore
# OS files
.DS_Store
Thumbs.db

# Editor files
*.swp
*.swo
*~
.idea/
.vscode/

# Temporary files
*.tmp
*.bak

# Test artifacts
test-output/
```

### Commit History
- [ ] No secrets ever committed (check full history!)
- [ ] Clean, atomic commits
- [ ] Meaningful commit messages

```bash
# Check for secrets in history
git log -p | grep -iE "(api[_-]?key|secret|password|token)" 
```

If secrets were ever committed:
```bash
# Nuclear option - rewrite history (coordinate with collaborators!)
git filter-branch --force --index-filter \
  'git rm --cached --ignore-unmatch path/to/sensitive/file' HEAD
```

### Commit Message Format
```
type: short description

- Detail 1
- Detail 2

Types: feat, fix, docs, refactor, test, chore
```

### Pre-Push Checklist
```bash
# Final verification
git status                    # Nothing unexpected staged
git log --oneline -5          # Commits look right
git diff origin/main          # Changes are what you expect
```

---

## 8. Metadata

### Repository Settings
- [ ] Description filled in
- [ ] Topics/tags added (e.g., `claw`, `skill`, `ai-assistant`)
- [ ] License file present

### Recommended License
For open skills, MIT is simple and permissive:
```
MIT License

Copyright (c) [year] [name]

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

### ClawdHub Metadata (if publishing there)
In SKILL.md frontmatter:
```yaml
---
name: skill-name
description: One-line description
version: 1.0.0
author: username
tags: [tag1, tag2]
---
```

---

## Automated Audit Script

Run this before every publish:

```bash
#!/bin/bash
set -e

SKILL_DIR="${1:-.}"
cd "$SKILL_DIR"

echo "🔍 Auditing skill in: $SKILL_DIR"
echo ""

# 1. Structure
echo "=== STRUCTURE ==="
[ -f "SKILL.md" ] && echo "✓ SKILL.md exists" || echo "✗ SKILL.md MISSING"
[ -f "README.md" ] && echo "✓ README.md exists" || echo "✗ README.md MISSING"
echo ""

# 2. Security
echo "=== SECURITY ==="
if grep -rniE "(api[_-]?key|secret|password|token|bearer)=['\"]?[a-zA-Z0-9]" . --include="*.md" 2>/dev/null; then
    echo "✗ POTENTIAL SECRETS FOUND"
else
    echo "✓ No obvious secrets"
fi

if grep -rniE "(sk-|pk-|xai-|ghp_|gho_)[a-zA-Z0-9]" . --include="*.md" 2>/dev/null; then
    echo "✗ API KEY PATTERNS FOUND"
else
    echo "✓ No API key patterns"
fi
echo ""

# 3. Portability
echo "=== PORTABILITY ==="
if grep -rniE "\/home\/[a-z]+" . --include="*.md" 2>/dev/null; then
    echo "✗ HARDCODED HOME PATHS"
else
    echo "✓ No hardcoded home paths"
fi
echo ""

# 4. Quality
echo "=== QUALITY ==="
if grep -rniE "(TODO|FIXME|XXX)" . --include="*.md" 2>/dev/null; then
    echo "⚠ TODOs found (review these)"
else
    echo "✓ No TODOs"
fi
echo ""

# 5. Git
echo "=== GIT ==="
[ -f ".gitignore" ] && echo "✓ .gitignore exists" || echo "⚠ No .gitignore"
[ -d ".git" ] && echo "✓ Git initialized" || echo "✗ Not a git repo"
echo ""

echo "🏁 Audit complete"
```

---

## Publishing Flow

```
1. Run automated audit script
2. Fix any issues found
3. Manual review of checklist above
4. Final commit with clean message
5. Push to GitHub
6. (Optional) Submit to ClawdHub
```

## README Quality

A good README is discoverable and human-readable. See `docs/readme-quality.md` for detailed guidance.

### Quick Checks
- First line explains what it does (not "Welcome to...")
- No AI buzzwords (comprehensive, seamless, leverage, cutting-edge)
- Specific use cases, not vague claims
- Sounds like a person, not a press release
- No excessive emoji decoration in headers

### SEO Tips
- Use phrases people actually search for
- Put most important info in first paragraph
- Be specific about features (not "powerful validation" but "checks for API keys")


## Post-Publish

- [ ] Verify GitHub renders correctly
- [ ] Test fresh clone works
- [ ] Add to your AGENTS.md skill list if using locally
- [ ] Announce if relevant (Discord, etc.)

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

## [1.0.0] - 2026-01-30

### Added
- Initial release
- `audit.sh` - Comprehensive skill auditing
- `fix.sh` - Auto-fix common issues
- `scaffold.sh` - Create new skills from templates
- `publish.sh` - One-command publish workflow
- `analyze.sh` - Size and token analysis
- `validate-links.sh` - Link checker
- `score.sh` - Quality scoring (0-100)
- `changelog.sh` - Generate changelog from commits
- Templates for SKILL.md, README.md, LICENSE, .gitignore
- Pre-commit hook for security checks
- GitHub Actions workflow template
- Documentation for versioning and deprecation

### README.md

# skill-publisher-claw-skill

A Claw skill and toolkit for preparing skills for public release.

## Tools

| Script | Description |
|--------|-------------|
| `audit.sh` | Check skill for issues (secrets, paths, quality) |
| `fix.sh` | Auto-fix common issues |
| `scaffold.sh` | Create new skill from templates |
| `publish.sh` | One-command audit → commit → push |
| `analyze.sh` | Size/token analysis and recommendations |
| `validate-links.sh` | Check internal and external links |
| `score.sh` | Quality score (0-100) with grade |
| `changelog.sh` | Generate changelog from commits |

## Quick Start

### Check a skill before publishing
```bash
./audit.sh /path/to/skill
```

### Fix common issues automatically
```bash
./fix.sh /path/to/skill        # Interactive
./fix.sh /path/to/skill --auto # Automatic
```

### Create a new skill
```bash
./scaffold.sh my-new-skill
```

### Publish in one command
```bash
./publish.sh /path/to/skill
```

### Get quality score
```bash
./score.sh /path/to/skill
```

## The Checklist

Every skill is checked against:

1. **STRUCTURE** — Required files, logical organization
2. **SECURITY** — No secrets, keys, PII
3. **PORTABILITY** — No hardcoded paths
4. **QUALITY** — No debug code, clean formatting
5. **DOCS** — README, SKILL.md, examples
6. **TESTING** — Verified functionality
7. **GIT** — Clean history, .gitignore
8. **METADATA** — License, description

## Templates

```
templates/
├── SKILL.template.md      # Skill entry point template
├── README.template.md     # GitHub readme template
├── LICENSE.template       # MIT license
├── gitignore.template     # Standard .gitignore
├── pre-commit-hook        # Git hook for security
└── github-actions/
    └── skill-audit.yml    # CI workflow
```

### Install pre-commit hook
```bash
cp templates/pre-commit-hook /path/to/skill/.git/hooks/pre-commit
chmod +x /path/to/skill/.git/hooks/pre-commit
```

### Add CI to your skill
```bash
mkdir -p /path/to/skill/.github/workflows
cp templates/github-actions/skill-audit.yml /path/to/skill/.github/workflows/
```

## Documentation

- `docs/versioning.md` — Semantic versioning guide
- `docs/deprecation.md` — How to sunset a skill

## Quality Grades

| Score | Grade | Meaning |
|-------|-------|---------|
| 90-100 | A | Excellent, ready for publication |
| 80-89 | B | Good quality, minor improvements possible |
| 70-79 | C | Acceptable, consider improvements |
| 60-69 | D | Needs work before publishing |
| 0-59 | F | Not ready, significant issues |

## Example Workflow

```bash
# 1. Create new skill
./scaffold.sh my-awesome-skill
cd my-awesome-skill

# 2. Edit content
vim SKILL.md
vim README.md

# 3. Check quality
../score.sh .

# 4. Fix any issues
../fix.sh .

# 5. Validate links
../validate-links.sh .

# 6. Publish
../publish.sh .
```

## License

MIT

## Resources

- [ClawdHub](https://clawdhub.com) - Skill marketplace
- [Claw Docs](https://docs.clawd.bot) - Main documentation
- [GitHub Issues](https://github.com/acastellana/skill-publisher-claw-skill/issues) - Report bugs

### docs/deprecation.md

# Skill Deprecation Process

How to properly sunset a skill or remove features.

## When to Deprecate

Consider deprecation when:
- Skill is replaced by a better alternative
- Underlying tool/service no longer exists
- Content is outdated and won't be maintained
- Merging into another skill

## Deprecation vs Removal

**Deprecation**: Still works but discouraged
- Give users time to migrate
- Keep skill functional
- Add warnings

**Removal**: No longer available
- Only after deprecation period
- Provide migration guide
- Archive, don't delete

## Process

### 1. Announce Deprecation

Add warning banner to README.md and SKILL.md:

```markdown
> ⚠️ **DEPRECATED**: This skill is deprecated and will be archived on [DATE].
> Please migrate to [alternative-skill](link).
> See [Migration Guide](#migration) below.
```

### 2. Update Metadata

Add deprecation notice to any metadata:

```yaml
---
name: old-skill
status: deprecated
deprecated_date: 2026-01-30
replacement: new-skill
removal_date: 2026-04-30
---
```

### 3. Create Migration Guide

Document how to migrate:

```markdown
## Migration Guide

### Why Migrate?
[Explain why the skill is deprecated]

### Replacement
The recommended replacement is [new-skill](link).

### Key Differences
| Old | New |
|-----|-----|
| `old-command` | `new-command` |

### Step-by-Step Migration
1. Install replacement: `...`
2. Update your config: `...`
3. Test functionality: `...`
```

### 4. Maintain During Deprecation

- Keep skill functional
- Accept critical bug fixes only
- No new features
- Duration: minimum 3 months recommended

### 5. Final Removal

When removal date arrives:

1. **Archive the repository** (don't delete)
   ```bash
   gh repo archive owner/skill-name
   ```

2. **Update README** with final notice:
   ```markdown
   # ⚠️ ARCHIVED
   
   This skill has been archived and is no longer maintained.
   
   **Replacement**: [new-skill](link)
   **Migration Guide**: [link to guide]
   **Last working version**: v1.2.3
   ```

3. **Keep accessible** for reference
   - Users may need to reference old documentation
   - Historical context is valuable

## Template: Deprecation Notice

```markdown
---

## ⚠️ Deprecation Notice

**Status**: Deprecated as of [DATE]
**Removal Date**: [DATE]
**Replacement**: [new-skill](link)

### Why?
[Brief explanation]

### What You Should Do
1. Review the [migration guide](#migration-guide)
2. Switch to [replacement] before [removal date]
3. Report issues if migration is blocked

### Timeline
- [DATE]: Deprecation announced
- [DATE]: Last feature update
- [DATE]: Last bug fixes
- [DATE]: Archived

---
```

## Communicating Deprecation

### Where to Announce

1. **In the skill itself** (README, SKILL.md)
2. **Release notes** (if using GitHub releases)
3. **Community channels** (Discord, forums)
4. **ClawdHub** (if published there)

### What to Include

- Clear deprecation date
- Clear removal date  
- Reason for deprecation
- Migration path
- Where to get help

## For Users of Deprecated Skills

### If You Depend on a Deprecated Skill

1. **Don't panic** - deprecation ≠ immediate removal
2. **Read the migration guide**
3. **Plan your migration** before removal date
4. **Fork if necessary** - if you need to maintain it yourself
5. **Provide feedback** - if migration is difficult, tell the maintainer

### If There's No Replacement

You can:
- Fork and maintain yourself
- Request the maintainer keep it alive
- Build your own alternative
- Accept the loss and adapt workflows

### docs/readme-quality.md

# README Quality Guide

A good README explains what the skill does in a way that's both discoverable (SEO) and human-readable. This guide helps you write READMEs that work for both search engines and real people.

## The Goal

Someone searching for a solution should:
1. Find your skill through search
2. Understand what it does in 5 seconds
3. Know if it solves their problem
4. Get started quickly

## Structure That Works

```markdown
# Skill Name

[One sentence: what it does + who it's for]

## What This Does

[2-3 sentences explaining the core functionality in plain language]

## When You'd Use This

- [Specific scenario 1]
- [Specific scenario 2]
- [Specific scenario 3]

## Quick Example

[Show, don't tell - a real example of the skill in action]

## Getting Started

[Minimal steps to start using it]
```

## SEO Without Being Gross

### Do This

**Use natural phrases people actually search for:**
- "how to publish a skill"
- "check skill for secrets"
- "create new skill from template"

**Put the most important info first:**
> This skill helps you prepare AI assistant skills for public release by checking for secrets, validating structure, and ensuring documentation is complete.

**Be specific about what it does:**
> Scans markdown files for API keys, passwords, and hardcoded paths.

### Don't Do This

**Keyword stuffing:**
> This skill skill-publisher is the best skill for publishing skills to skill repositories and skill marketplaces for skills.

**Vague claims:**
> A comprehensive solution for all your skill management needs.

**Marketing fluff:**
> Revolutionary, game-changing, industry-leading skill publication platform.

## Human-Sounding Writing

Based on common AI writing patterns to avoid:

### Avoid These Phrases

| Don't Write | Write Instead |
|-------------|---------------|
| "serves as a testament to" | just explain what it does |
| "in the ever-evolving landscape of" | skip it entirely |
| "it's not just X, it's Y" | just say what it is |
| "comprehensive solution" | be specific about features |
| "seamless integration" | explain how it actually works |
| "robust and scalable" | describe actual capabilities |
| "leverage the power of" | "use" |
| "cutting-edge" | what specifically is new? |

### Avoid These Patterns

**Rule of three overkill:**
> ❌ Fast, reliable, and secure. Simple, powerful, and intuitive.
> ✓ Runs checks in under 5 seconds. Catches common security issues.

**Em dash overuse:**
> ❌ The tool—which was designed for developers—provides—among other things—validation.
> ✓ The tool validates skill files before publication.

**Vague authority claims:**
> ❌ Industry experts agree this is essential.
> ✓ [Just explain why it's useful]

**Generic positive conclusions:**
> ❌ The future of skill development looks bright!
> ✓ [End with something actionable]

## README Checklist

### Content
- [ ] First sentence explains what it does (no preamble)
- [ ] Clear use cases (when would someone need this?)
- [ ] At least one concrete example
- [ ] Installation/setup steps
- [ ] Links to related resources

### Discoverability
- [ ] Title matches what people search for
- [ ] Description uses natural search phrases
- [ ] Key features mentioned early
- [ ] Specific, not vague

### Tone
- [ ] Reads like a human wrote it
- [ ] No marketing buzzwords
- [ ] No AI-typical phrases (see list above)
- [ ] Varied sentence structure
- [ ] Active voice mostly

## Examples

### Bad README

> # SuperSkillMaster Pro
> 
> Welcome to SuperSkillMaster Pro! 🚀
> 
> SuperSkillMaster Pro serves as a comprehensive, end-to-end solution for all your skill management needs. In today's ever-evolving landscape of AI assistants, it's crucial to have robust, scalable tools that seamlessly integrate with your workflow.
> 
> ## Features
> 
> - **Powerful Validation:** Leverages cutting-edge algorithms
> - **Seamless Integration:** Works with all major platforms
> - **Enterprise-Ready:** Scalable and secure
> 
> The future of skill development is here. Join thousands of satisfied users!

**Problems:** Buzzwords, vague claims, no actual explanation of what it does, marketing tone, emoji decoration, rule-of-three bullet points.

### Good README

> # Skill Publisher
> 
> Check your AI assistant skills for common issues before sharing them publicly.
> 
> ## What it does
> 
> Scans skill files for secrets (API keys, passwords), hardcoded paths, and missing documentation. Generates a quality score and suggests fixes.
> 
> ## When you'd use this
> 
> - Before pushing a skill to GitHub
> - When reviewing someone else's skill
> - To catch accidentally committed credentials
> 
> ## Quick start
> 
> ```bash
> ./audit.sh /path/to/your/skill
> ```
> 
> Shows any issues found and how to fix them.

**Why it works:** Immediately clear what it does, specific features, concrete use cases, shows actual usage, no fluff.

## Quick Self-Test

Read your README out loud. Does it sound like:

1. A person explaining their project to a colleague? ✓
2. A press release or advertisement? ✗
3. ChatGPT describing itself? ✗

If it sounds like a person, you're good.

### docs/versioning.md

# Skill Versioning Guide

Use semantic versioning (SemVer) for your skills: `MAJOR.MINOR.PATCH`

## Version Numbers

### MAJOR (1.0.0 → 2.0.0)
Breaking changes that require users to update their usage:
- Renamed or removed files that were part of the public interface
- Changed SKILL.md structure significantly
- Removed features or content that users may depend on
- Changed "When to Use" triggers substantially

### MINOR (1.0.0 → 1.1.0)
New features or content, backwards compatible:
- Added new sections or files
- Expanded existing documentation
- Added new examples
- Improved but didn't break existing content

### PATCH (1.0.0 → 1.0.1)
Bug fixes and minor improvements:
- Fixed typos or errors
- Updated broken links
- Clarified confusing content
- Fixed formatting issues

## How to Version

### 1. Tag your releases
```bash
git tag -a v1.0.0 -m "Initial release"
git push origin v1.0.0
```

### 2. Update SKILL.md header (optional)
```markdown
# My Skill v1.2.0
```

### 3. Maintain a CHANGELOG.md (recommended)
```markdown
# Changelog

## [1.2.0] - 2026-01-30
### Added
- New section on advanced usage

## [1.1.0] - 2026-01-15
### Added
- Examples for common scenarios
### Fixed
- Typos in quick reference
```

## Pre-release Versions

For work-in-progress or beta versions:
- `1.0.0-alpha.1` - Early development
- `1.0.0-beta.1` - Feature complete, testing
- `1.0.0-rc.1` - Release candidate

## First Release

Start at `1.0.0` when:
- Skill is complete and tested
- Documentation is finished
- Ready for public use

Start at `0.1.0` when:
- Still in development
- API/structure may change
- Not recommended for production use

## Migration Guides

For major version bumps, include a migration guide:

```markdown
## Migrating from v1.x to v2.0

### Breaking Changes

1. **SKILL.md renamed sections**
   - Old: `## Commands`
   - New: `## Quick Reference`

2. **Removed deprecated content**
   - `old-file.md` has been removed
   - Content moved to `new-location.md`

### How to Update

1. Update any references to old section names
2. Check your automation for removed files
```

## Deprecation Process

When removing features:

1. **Announce deprecation** (minor version)
   ```markdown
   > ⚠️ Deprecated: `old-section` will be removed in v2.0
   ```

2. **Keep deprecated content** for at least one minor version

3. **Remove in major version** with migration guide

## Tagging Workflow

```bash
# Check current version
git describe --tags

# Create new version
git tag -a v1.2.0 -m "Add advanced examples"
git push origin v1.2.0

# List all versions
git tag -l "v*"
```

### templates/README.template.md

# Skill Name

Brief description (1-2 sentences) of what this skill enables.

## What's Inside

| File | Description |
|------|-------------|
| `SKILL.md` | [Main entry point, quick reference] |
| `[other files]` | [Description] |

## Quick Summary

[The core value proposition - what can someone do with this skill?]

## Usage

This skill is designed for AI assistants. Load it when:
- [Trigger condition 1]
- [Trigger condition 2]

### Example

```
[Example of the skill in action]
```

## Requirements

- [Any dependencies]
- [Environment variables]
- [API keys needed]

## Installation

### For Claw

```bash
# Clone to your skills directory
git clone https://github.com/user/skill-name.git ~/.claw/skills/skill-name
```

### For other assistants

Copy the skill files to your assistant's skill directory.

## Links

- [Official Documentation](https://example.com)
- [Related Project](https://github.com/example)

## Contributing

Issues and PRs welcome!

## License

MIT License - see [LICENSE](LICENSE) for details.

### templates/SKILL.template.md

# Skill Name

One-line description of what this skill provides.

## When to Use

- Specific trigger condition 1
- Specific trigger condition 2
- Keywords that should activate this skill

## Quick Reference

[Most essential information at a glance - tables, commands, or key concepts]

## [Main Section 1]

[Detailed content]

## [Main Section 2]

[Detailed content]

## Examples

### Example 1: [Description]

```
[Complete, working example]
```

## Requirements

- **Tool X** - [what it does, how to install]
- **Environment variable Y** - [purpose]

## Troubleshooting

| Issue | Solution |
|-------|----------|
| [Common problem] | [How to fix] |

## Links

- [Official Docs](https://example.com)
- [Source Code](https://github.com/example)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "acastellana",
  "slug": "skill-publisher-claw-skill",
  "displayName": "Skill Publisher Claw Skill",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770056355835,
    "commit": "https://github.com/clawdbot/skills/commit/0ccc5defce062845dcbe9107be109cefe9630d3b"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769775637851,
      "commit": "https://github.com/clawdbot/skills/commit/53c83afe7dc6f261f9d576440e2d9bb0a6192587"
    }
  ]
}
```

### analyze.sh

```shell
#!/bin/bash
#
# Skill Analyzer
# Analyze skill size, complexity, and estimate token usage
#
# Usage: ./analyze.sh [skill-directory]
#

SKILL_DIR="${1:-.}"
cd "$SKILL_DIR"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m'

echo ""
echo -e "${BLUE}📊 Analyzing skill:${NC} $(basename "$(pwd)")"
echo "   Path: $(pwd)"
echo ""

# ============================================
# FILE ANALYSIS
# ============================================
echo "━━━ FILES ━━━"

TOTAL_BYTES=0
TOTAL_LINES=0
TOTAL_FILES=0

printf "%-35s %8s %8s %10s\n" "File" "Lines" "Words" "Bytes"
printf "%-35s %8s %8s %10s\n" "---" "---" "---" "---"

for file in $(find . -name "*.md" -type f | sort); do
    if [ -f "$file" ]; then
        LINES=$(wc -l < "$file")
        WORDS=$(wc -w < "$file")
        BYTES=$(wc -c < "$file")
        
        printf "%-35s %8d %8d %10d\n" "$file" "$LINES" "$WORDS" "$BYTES"
        
        TOTAL_BYTES=$((TOTAL_BYTES + BYTES))
        TOTAL_LINES=$((TOTAL_LINES + LINES))
        ((TOTAL_FILES++))
    fi
done

printf "%-35s %8s %8s %10s\n" "---" "---" "---" "---"
printf "%-35s %8d %8s %10d\n" "TOTAL ($TOTAL_FILES files)" "$TOTAL_LINES" "" "$TOTAL_BYTES"

echo ""

# ============================================
# TOKEN ESTIMATION
# ============================================
echo "━━━ TOKEN ESTIMATE ━━━"

# Rough estimation: ~4 characters per token for English text
# Markdown/code tends to be less efficient, ~3 chars per token
CHARS=$TOTAL_BYTES
TOKENS_LOW=$((CHARS / 5))
TOKENS_HIGH=$((CHARS / 3))
TOKENS_MID=$(((TOKENS_LOW + TOKENS_HIGH) / 2))

echo "Estimated tokens: $TOKENS_LOW - $TOKENS_HIGH (avg: ~$TOKENS_MID)"
echo ""

# Context window analysis
echo "Context window usage (if fully loaded):"
printf "  %-20s %s\n" "GPT-4 (8k):" "$(echo "scale=1; $TOKENS_MID * 100 / 8000" | bc)%"
printf "  %-20s %s\n" "GPT-4-32k:" "$(echo "scale=1; $TOKENS_MID * 100 / 32000" | bc)%"
printf "  %-20s %s\n" "Claude (100k):" "$(echo "scale=1; $TOKENS_MID * 100 / 100000" | bc)%"
printf "  %-20s %s\n" "Claude (200k):" "$(echo "scale=1; $TOKENS_MID * 100 / 200000" | bc)%"

echo ""

# ============================================
# SIZE RECOMMENDATIONS
# ============================================
echo "━━━ RECOMMENDATIONS ━━━"

if [ $TOKENS_MID -lt 2000 ]; then
    echo -e "${GREEN}✓${NC} Excellent size - loads quickly, minimal context impact"
elif [ $TOKENS_MID -lt 5000 ]; then
    echo -e "${GREEN}✓${NC} Good size - reasonable for most use cases"
elif [ $TOKENS_MID -lt 10000 ]; then
    echo -e "${YELLOW}⚠${NC} Moderate size - consider splitting into multiple files"
    echo "  Tip: Load only relevant sections instead of entire skill"
elif [ $TOKENS_MID -lt 20000 ]; then
    echo -e "${YELLOW}⚠${NC} Large skill - may impact context significantly"
    echo "  Recommendations:"
    echo "  • Split into focused sub-files"
    echo "  • Create a lightweight SKILL.md with references"
    echo "  • Load sections on-demand"
else
    echo -e "${RED}✗${NC} Very large skill - will consume significant context"
    echo "  Strongly recommend restructuring:"
    echo "  • Split into multiple independent skills"
    echo "  • Create summary + detailed reference structure"
    echo "  • Consider if all content is necessary"
fi

echo ""

# ============================================
# STRUCTURE ANALYSIS
# ============================================
echo "━━━ STRUCTURE ━━━"

# Count sections (## headings)
if [ -f "SKILL.md" ]; then
    SECTIONS=$(grep -c "^## " SKILL.md 2>/dev/null || echo 0)
    echo "SKILL.md sections: $SECTIONS"
    
    if [ $SECTIONS -gt 10 ]; then
        echo -e "${YELLOW}⚠${NC} Many sections - consider restructuring or splitting"
    fi
fi

# Check for large code blocks
LARGE_CODE_BLOCKS=$(grep -c '```' ./*.md 2>/dev/null | awk -F: '{sum += $2} END {print int(sum/2)}')
echo "Code blocks: ~$LARGE_CODE_BLOCKS"

# Links analysis
INTERNAL_LINKS=$(grep -ohE '\[.*\]\([^)]+\.md\)' ./*.md 2>/dev/null | wc -l)
EXTERNAL_LINKS=$(grep -ohE '\[.*\]\(https?://[^)]+\)' ./*.md 2>/dev/null | wc -l)
echo "Internal links: $INTERNAL_LINKS"
echo "External links: $EXTERNAL_LINKS"

echo ""

# ============================================
# PER-FILE BREAKDOWN
# ============================================
echo "━━━ LARGEST FILES ━━━"

find . -name "*.md" -type f -exec wc -c {} \; | sort -rn | head -5 | while read bytes file; do
    tokens=$((bytes / 4))
    printf "%6d tokens  %s\n" "$tokens" "$file"
done

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
```

### audit.sh

```shell
#!/bin/bash
#
# Skill Audit Script
# Run before publishing any skill to verify it's ready for release.
#
# Usage: ./audit.sh [skill-directory]
#

set -e

SKILL_DIR="${1:-.}"
cd "$SKILL_DIR"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

ERRORS=0
WARNINGS=0

pass() { echo -e "${GREEN}✓${NC} $1"; }
fail() { echo -e "${RED}✗${NC} $1"; ((ERRORS++)); }
warn() { echo -e "${YELLOW}⚠${NC} $1"; ((WARNINGS++)); }

echo ""
echo "🔍 Auditing skill: $(basename "$(pwd)")"
echo "   Path: $(pwd)"
echo ""

# ============================================
# 1. STRUCTURE
# ============================================
echo "━━━ STRUCTURE ━━━"

[ -f "SKILL.md" ] && pass "SKILL.md exists" || fail "SKILL.md MISSING (required)"
[ -f "README.md" ] && pass "README.md exists" || warn "README.md missing (recommended)"

# Check SKILL.md has required sections
if [ -f "SKILL.md" ]; then
    grep -qi "when to use" SKILL.md && pass "SKILL.md has 'When to Use' section" || warn "SKILL.md missing 'When to Use' section"
fi

echo ""

# ============================================
# 2. SECURITY
# ============================================
echo "━━━ SECURITY ━━━"

# Check for potential secrets (exclude code patterns like "token = Contract()")
if grep -rniE "(api[_-]?key|secret|password|token|bearer)\s*[=:]\s*['\"]?[a-zA-Z0-9]{8,}" . --include="*.md" --exclude-dir=templates 2>/dev/null | grep -vE "example|sample|your[_-]|Contract\(|Address\(|\.view\(\)|\.emit\(\)" > /dev/null; then
    fail "POTENTIAL SECRETS FOUND - review carefully:"
    grep -rniE "(api[_-]?key|secret|password|token|bearer)\s*[=:]\s*['\"]?[a-zA-Z0-9]{8,}" . --include="*.md" --exclude-dir=templates 2>/dev/null | grep -vE "example|sample|your[_-]|Contract\(|Address\(|\.view\(\)|\.emit\(\)" | head -5
else
    pass "No obvious secret patterns"
fi

# Check for common API key prefixes
if grep -rniE "(sk-[a-zA-Z0-9]{20,}|pk-[a-zA-Z0-9]{20,}|xai-[a-zA-Z0-9]{20,}|ghp_[a-zA-Z0-9]{20,}|gho_[a-zA-Z0-9]{20,})" . --include="*.md" --exclude-dir=templates 2>/dev/null; then
    fail "API KEY PATTERNS FOUND"
else
    pass "No API key patterns (sk-, pk-, xai-, ghp_, gho_)"
fi

# Check for emails
if grep -rniE "[a-zA-Z0-9._%+-]+@(gmail|yahoo|hotmail|proton|outlook)\." . --include="*.md" --exclude-dir=templates 2>/dev/null; then
    warn "Personal email addresses found - consider using example.com"
else
    pass "No personal email addresses"
fi

# Check for phone numbers
if grep -rniE "\+?[0-9]{1,3}[-.\s]?[0-9]{3}[-.\s]?[0-9]{3}[-.\s]?[0-9]{4}" . --include="*.md" --exclude-dir=templates 2>/dev/null; then
    warn "Phone number patterns found - review for PII"
else
    pass "No phone number patterns"
fi

echo ""

# ============================================
# 3. PORTABILITY
# ============================================
echo "━━━ PORTABILITY ━━━"

# Check for hardcoded home paths
if grep -rniE "\/home\/[a-z]+" . --include="*.md" --exclude-dir=templates 2>/dev/null; then
    fail "HARDCODED /home/ PATHS - use relative paths or \$HOME"
else
    pass "No hardcoded /home/ paths"
fi

# Check for macOS paths
if grep -rniE "\/Users\/[a-zA-Z]+" . --include="*.md" --exclude-dir=templates 2>/dev/null; then
    fail "HARDCODED /Users/ PATHS - use relative paths or \$HOME"
else
    pass "No hardcoded /Users/ paths"
fi

# Check for Windows paths
if grep -rniE "C:\\\\Users\\\\" . --include="*.md" --exclude-dir=templates 2>/dev/null; then
    fail "HARDCODED WINDOWS PATHS"
else
    pass "No hardcoded Windows paths"
fi

echo ""

# ============================================
# 4. QUALITY
# ============================================
echo "━━━ QUALITY ━━━"

# Check for TODOs
TODO_COUNT=$(grep -rniE "(TODO|FIXME|XXX|HACK)" . --include="*.md" --exclude-dir=templates 2>/dev/null | wc -l)
if [ "$TODO_COUNT" -gt 0 ]; then
    warn "$TODO_COUNT TODO/FIXME items found - review before publish"
else
    pass "No TODO/FIXME markers"
fi

# Check for placeholder text
if grep -rniE "(lorem ipsum|TBD|placeholder|CHANGEME)" . --include="*.md" --exclude-dir=templates 2>/dev/null; then
    fail "PLACEHOLDER TEXT FOUND"
else
    pass "No placeholder text"
fi

# Check for debug statements in code blocks
if grep -rniE "(console\.log|print\(.*debug|debugger;)" . --include="*.md" --exclude-dir=templates 2>/dev/null; then
    warn "Debug statements in code examples"
else
    pass "No debug statements"
fi

echo ""

# ============================================
# 5. DOCUMENTATION
# ============================================
echo "━━━ DOCUMENTATION ━━━"

# Check README has key sections
if [ -f "README.md" ]; then
    grep -qi "## " README.md && pass "README.md has sections" || warn "README.md has no sections"
    grep -qiE "(license|licence)" README.md && pass "README.md mentions license" || warn "README.md doesn't mention license"
fi

# Check for broken internal links
BROKEN_LINKS=0
for link in $(grep -oE '\[.*\]\([^)]+\.md\)' ./*.md 2>/dev/null | grep -oE '\([^)]+\.md\)' | tr -d '()'); do
    if [ ! -f "$link" ]; then
        warn "Broken link: $link"
        ((BROKEN_LINKS++))
    fi
done
[ "$BROKEN_LINKS" -eq 0 ] && pass "No broken internal links"

echo ""

# ============================================
# 6. GIT
# ============================================
echo "━━━ GIT ━━━"

[ -d ".git" ] && pass "Git repository initialized" || warn "Not a git repository"
[ -f ".gitignore" ] && pass ".gitignore exists" || warn "No .gitignore file"

# Check for secrets in git history (if git repo)
if [ -d ".git" ]; then
    # Look for actual secret assignments, not just mentions of the word "secret"
    HISTORY_SECRETS=$(git log -p 2>/dev/null | grep -E "(sk-|pk-|xai-|ghp_|gho_)[a-zA-Z0-9]{20,}" | head -1)
    if [ -n "$HISTORY_SECRETS" ]; then
        fail "API KEYS MAY EXIST IN GIT HISTORY - review with: git log -p | grep -E 'sk-|ghp_'"
    else
        pass "No obvious secrets in git history"
    fi
fi

echo ""

# ============================================
# 7. METADATA
# ============================================
echo "━━━ METADATA ━━━"

[ -f "LICENSE" ] || [ -f "LICENSE.md" ] || [ -f "LICENSE.txt" ] && pass "License file exists" || warn "No LICENSE file"

echo ""

# ============================================

# ============================================
# README QUALITY
# ============================================
echo "━━━ README QUALITY ━━━"
if [ -f "README.md" ]; then
    AI_WORDS=$(grep -rciE "(comprehensive solution|seamless|robust|scalable|leverage|cutting-edge|revolutionary|game-changing|ever-evolving|serves as a testament)" README.md 2>/dev/null | awk -F: '{sum+=$NF} END{print sum+0}')
    if [ $AI_WORDS -gt 0 ]; then
        warn "README contains AI-typical buzzwords ($AI_WORDS found)"
        grep -niE "(comprehensive solution|seamless|robust|scalable|leverage|cutting-edge|revolutionary|game-changing)" README.md 2>/dev/null | head -3
    else
        pass "README sounds human"
    fi
    
    FIRST_LINE=$(head -1 README.md)
    if echo "$FIRST_LINE" | grep -qiE "^# (welcome|introduction|about)"; then
        warn "README starts with generic opener - lead with what it does"
    else
        pass "README opens with substance"
    fi
else
    warn "No README.md found"
fi
echo ""

# ============================================
# SUMMARY
# ============================================
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
if [ $ERRORS -gt 0 ]; then
    echo -e "${RED}✗ FAILED${NC} - $ERRORS error(s), $WARNINGS warning(s)"
    echo "  Fix errors before publishing!"
    exit 1
elif [ $WARNINGS -gt 0 ]; then
    echo -e "${YELLOW}⚠ PASSED WITH WARNINGS${NC} - $WARNINGS warning(s)"
    echo "  Review warnings before publishing."
    exit 0
else
    echo -e "${GREEN}✓ PASSED${NC} - Ready to publish!"
    exit 0
fi
```

### changelog.sh

```shell
#!/bin/bash
#
# Changelog Generator
# Generate changelog from git commits
#
# Usage: ./changelog.sh [skill-directory] [--since=tag/date]
#

SKILL_DIR="${1:-.}"
SINCE=""

for arg in "$@"; do
    case $arg in
        --since=*)
            SINCE="${arg#*=}"
            ;;
    esac
done

cd "$SKILL_DIR"

if [ ! -d ".git" ]; then
    echo "Error: Not a git repository"
    exit 1
fi

BLUE='\033[0;34m'
NC='\033[0m'

echo ""
echo -e "${BLUE}📝 Generating changelog${NC}"
echo ""

# Get version info
LATEST_TAG=$(git describe --tags --abbrev=0 2>/dev/null || echo "")
CURRENT_DATE=$(date +%Y-%m-%d)

if [ -n "$SINCE" ]; then
    RANGE="$SINCE..HEAD"
    echo "Changes since: $SINCE"
elif [ -n "$LATEST_TAG" ]; then
    RANGE="$LATEST_TAG..HEAD"
    echo "Changes since: $LATEST_TAG"
else
    RANGE=""
    echo "All changes (no tags found)"
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Generate changelog
echo "## [Unreleased] - $CURRENT_DATE"
echo ""

# Group commits by type
echo "### Added"
git log $RANGE --pretty=format:"- %s" --grep="^feat\|^add\|^new" --no-merges 2>/dev/null | head -20 || echo "_No additions_"
echo ""

echo "### Changed"
git log $RANGE --pretty=format:"- %s" --grep="^change\|^update\|^refactor\|^improve" --no-merges 2>/dev/null | head -20 || echo "_No changes_"
echo ""

echo "### Fixed"
git log $RANGE --pretty=format:"- %s" --grep="^fix\|^bug\|^patch" --no-merges 2>/dev/null | head -20 || echo "_No fixes_"
echo ""

echo "### Documentation"
git log $RANGE --pretty=format:"- %s" --grep="^doc\|^readme" --no-merges 2>/dev/null | head -20 || echo "_No doc changes_"
echo ""

# If no categorized commits, show all
CATEGORIZED=$(git log $RANGE --pretty=format:"%s" --grep="^feat\|^add\|^new\|^change\|^update\|^refactor\|^fix\|^bug\|^doc" --no-merges 2>/dev/null | wc -l)
TOTAL=$(git log $RANGE --pretty=format:"%s" --no-merges 2>/dev/null | wc -l)
UNCATEGORIZED=$((TOTAL - CATEGORIZED))

if [ $UNCATEGORIZED -gt 0 ]; then
    echo "### Other"
    git log $RANGE --pretty=format:"- %s" --no-merges 2>/dev/null | grep -v "^- feat\|^- add\|^- new\|^- change\|^- update\|^- refactor\|^- fix\|^- bug\|^- doc" | head -20
    echo ""
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Tip: Use conventional commit messages for better changelogs:"
echo "  feat: Add new feature"
echo "  fix: Fix bug"
echo "  docs: Update documentation"
echo "  refactor: Code cleanup"
echo "  chore: Maintenance task"
```

### fix.sh

```shell
#!/bin/bash
#
# Skill Fix Script
# Auto-fix common issues found by audit.sh
#
# Usage: ./fix.sh [skill-directory] [--auto]
#   --auto: Non-interactive mode, apply all safe fixes
#

set -e

SKILL_DIR="${1:-.}"
AUTO_MODE=false
[[ "$2" == "--auto" ]] && AUTO_MODE=true

cd "$SKILL_DIR"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

FIXES=0

info() { echo -e "${BLUE}→${NC} $1"; }
fixed() { echo -e "${GREEN}✓${NC} Fixed: $1"; ((FIXES++)); }
skip() { echo -e "${YELLOW}⊘${NC} Skipped: $1"; }
warn() { echo -e "${YELLOW}⚠${NC} $1"; }

ask() {
    if $AUTO_MODE; then
        return 0
    fi
    read -p "$1 [Y/n] " -n 1 -r
    echo
    [[ $REPLY =~ ^[Yy]$ ]] || [[ -z $REPLY ]]
}

ask_choice() {
    if $AUTO_MODE; then
        echo "1"
        return
    fi
    local prompt="$1"
    shift
    local i=1
    for opt in "$@"; do
        echo "  [$i] $opt"
        ((i++))
    done
    read -p "$prompt " -n 1 -r
    echo
    echo "$REPLY"
}

echo ""
echo "🔧 Fixing skill: $(basename "$(pwd)")"
echo "   Path: $(pwd)"
echo "   Mode: $($AUTO_MODE && echo "automatic" || echo "interactive")"
echo ""

# ============================================
# 1. MISSING FILES
# ============================================
info "Checking required files..."

# README.md
if [ ! -f "README.md" ]; then
    if ask "Create README.md from template?"; then
        SKILL_NAME=$(basename "$(pwd)")
        sed "s/Skill Name/$SKILL_NAME/g" "$SCRIPT_DIR/templates/README.template.md" > README.md
        fixed "Created README.md"
    else
        skip "README.md"
    fi
fi

# LICENSE
if [ ! -f "LICENSE" ] && [ ! -f "LICENSE.md" ] && [ ! -f "LICENSE.txt" ]; then
    if ask "Create LICENSE (MIT)?"; then
        YEAR=$(date +%Y)
        AUTHOR=$(git config user.name 2>/dev/null || echo "[AUTHOR]")
        sed -e "s/\[YEAR\]/$YEAR/g" -e "s/\[AUTHOR\]/$AUTHOR/g" "$SCRIPT_DIR/templates/LICENSE.template" > LICENSE
        fixed "Created LICENSE"
    else
        skip "LICENSE"
    fi
fi

# .gitignore
if [ ! -f ".gitignore" ]; then
    if ask "Create .gitignore?"; then
        cp "$SCRIPT_DIR/templates/gitignore.template" .gitignore
        fixed "Created .gitignore"
    else
        skip ".gitignore"
    fi
fi

# SKILL.md
if [ ! -f "SKILL.md" ]; then
    if ask "Create SKILL.md from template?"; then
        SKILL_NAME=$(basename "$(pwd)")
        sed "s/Skill Name/$SKILL_NAME/g" "$SCRIPT_DIR/templates/SKILL.template.md" > SKILL.md
        fixed "Created SKILL.md (needs editing)"
        warn "Remember to fill in SKILL.md content!"
    else
        skip "SKILL.md"
    fi
fi

# Git repo
if [ ! -d ".git" ]; then
    if ask "Initialize git repository?"; then
        git init -q
        git branch -m main 2>/dev/null || true
        fixed "Initialized git repo"
    else
        skip "git init"
    fi
fi

echo ""

# ============================================
# 2. HARDCODED PATHS
# ============================================
info "Checking for hardcoded paths..."

fix_paths() {
    local pattern="$1"
    local files=$(grep -rl "$pattern" . --include="*.md" 2>/dev/null || true)
    
    for file in $files; do
        if [ -n "$file" ]; then
            matches=$(grep -n "$pattern" "$file" 2>/dev/null || true)
            while IFS= read -r match; do
                [ -z "$match" ] && continue
                line_num=$(echo "$match" | cut -d: -f1)
                line_content=$(echo "$match" | cut -d: -f2-)
                
                echo ""
                echo "  File: $file:$line_num"
                echo "  Content: $line_content"
                
                if $AUTO_MODE; then
                    # In auto mode, replace with $HOME
                    sed -i "${line_num}s|$pattern[^/]*|\\$HOME|g" "$file"
                    fixed "Replaced hardcoded path with \$HOME"
                else
                    choice=$(ask_choice "Choose fix:" "Replace with \$HOME" "Make relative" "Skip")
                    case $choice in
                        1)
                            sed -i "${line_num}s|$pattern[^/]*|\\$HOME|g" "$file"
                            fixed "Replaced with \$HOME"
                            ;;
                        2)
                            # Extract what comes after the home dir
                            remainder=$(echo "$line_content" | grep -oE "$pattern[^/]*/\K.*" || echo "")
                            if [ -n "$remainder" ]; then
                                sed -i "${line_num}s|$pattern[^/]*/|./|g" "$file"
                                fixed "Made relative"
                            else
                                skip "Couldn't make relative"
                            fi
                            ;;
                        *)
                            skip "Path fix"
                            ;;
                    esac
                fi
            done <<< "$matches"
        fi
    done
}

fix_paths "/home/"
fix_paths "/Users/"

echo ""

# ============================================
# 3. PERSONAL EMAILS
# ============================================
info "Checking for personal emails..."

for file in $(grep -rlE "[a-zA-Z0-9._%+-]+@(gmail|yahoo|hotmail|proton|outlook)\." . --include="*.md" 2>/dev/null || true); do
    if [ -n "$file" ]; then
        matches=$(grep -nE "[a-zA-Z0-9._%+-]+@(gmail|yahoo|hotmail|proton|outlook)\." "$file" 2>/dev/null || true)
        while IFS= read -r match; do
            [ -z "$match" ] && continue
            line_num=$(echo "$match" | cut -d: -f1)
            email=$(echo "$match" | grep -oE "[a-zA-Z0-9._%+-]+@(gmail|yahoo|hotmail|proton|outlook)\.[a-z]+" || true)
            
            if [ -n "$email" ]; then
                echo "  Found: $email in $file:$line_num"
                if ask "Replace with user@example.com?"; then
                    sed -i "s|$email|user@example.com|g" "$file"
                    fixed "Replaced email"
                else
                    skip "Email"
                fi
            fi
        done <<< "$matches"
    fi
done

echo ""

# ============================================
# 4. TRAILING WHITESPACE
# ============================================
info "Fixing trailing whitespace..."

for file in ./*.md; do
    if [ -f "$file" ]; then
        if grep -q '[[:space:]]$' "$file" 2>/dev/null; then
            sed -i 's/[[:space:]]*$//' "$file"
            fixed "Removed trailing whitespace from $(basename "$file")"
        fi
    fi
done

echo ""

# ============================================
# 5. CODE BLOCKS WITHOUT LANGUAGE
# ============================================
info "Checking code blocks..."

for file in ./*.md; do
    if [ -f "$file" ]; then
        # Find ``` not followed by a language identifier
        if grep -qE '^\`\`\`$' "$file" 2>/dev/null; then
            if ask "Add 'text' language to unmarked code blocks in $(basename "$file")?"; then
                sed -i 's/^```$/```text/g' "$file"
                fixed "Added language tags to code blocks"
            else
                skip "Code block language tags"
            fi
        fi
    fi
done

echo ""

# ============================================
# 6. SKILL.md SECTIONS
# ============================================
if [ -f "SKILL.md" ]; then
    info "Checking SKILL.md structure..."
    
    if ! grep -qi "## When to Use" SKILL.md; then
        if ask "Add 'When to Use' section to SKILL.md?"; then
            # Add after first heading
            sed -i '0,/^# /{/^# /a\
\
## When to Use\
\
- [Add trigger conditions here]\
- [When should this skill be loaded?]\
}' SKILL.md
            fixed "Added 'When to Use' section"
            warn "Remember to fill in the trigger conditions!"
        else
            skip "When to Use section"
        fi
    fi
fi

echo ""

# ============================================
# 7. NORMALIZE LINE ENDINGS
# ============================================
info "Normalizing line endings..."

for file in ./*.md; do
    if [ -f "$file" ]; then
        if file "$file" | grep -q "CRLF"; then
            sed -i 's/\r$//' "$file"
            fixed "Converted CRLF to LF in $(basename "$file")"
        fi
    fi
done

echo ""

# ============================================
# SUMMARY
# ============================================
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
if [ $FIXES -gt 0 ]; then
    echo -e "${GREEN}✓ Applied $FIXES fix(es)${NC}"
    echo ""
    echo "Next steps:"
    echo "  1. Review changes: git diff"
    echo "  2. Run audit: ./audit.sh ."
    echo "  3. Commit: git add -A && git commit -m 'Apply skill-publisher fixes'"
else
    echo -e "${GREEN}✓ No fixes needed${NC}"
fi
```

### publish.sh

```shell
#!/bin/bash
#
# Skill Publish Script
# One command to audit, fix, commit, and push a skill
#
# Usage: ./publish.sh [skill-directory] [--force]
#   --force: Skip confirmation prompts
#

set -e

SKILL_DIR="${1:-.}"
FORCE=false
[[ "$*" == *"--force"* ]] && FORCE=true

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

cd "$SKILL_DIR"
SKILL_NAME=$(basename "$(pwd)")

echo ""
echo -e "${BLUE}📦 Publishing skill:${NC} $SKILL_NAME"
echo "   Path: $(pwd)"
echo ""

# ============================================
# STEP 1: Run audit
# ============================================
echo "━━━ STEP 1: Audit ━━━"
if ! "$SCRIPT_DIR/audit.sh" . 2>/dev/null; then
    echo ""
    echo -e "${RED}Audit failed!${NC}"
    
    if $FORCE; then
        echo "Force mode: continuing anyway..."
    else
        read -p "Run fix.sh to attempt auto-fixes? [Y/n] " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]] || [[ -z $REPLY ]]; then
            "$SCRIPT_DIR/fix.sh" . --auto
            echo ""
            echo "Re-running audit..."
            if ! "$SCRIPT_DIR/audit.sh" . 2>/dev/null; then
                echo -e "${RED}Audit still failing after fixes.${NC}"
                echo "Please fix remaining issues manually."
                exit 1
            fi
        else
            echo "Please fix issues before publishing."
            exit 1
        fi
    fi
fi
echo ""

# ============================================
# STEP 2: Check git status
# ============================================
echo "━━━ STEP 2: Git Status ━━━"

if [ ! -d ".git" ]; then
    echo "Initializing git repository..."
    git init -q
    git branch -m main 2>/dev/null || true
fi

# Check for uncommitted changes
if [ -n "$(git status --porcelain)" ]; then
    echo "Uncommitted changes found:"
    git status --short
    echo ""
    
    if $FORCE; then
        COMMIT_MSG="Update skill content"
    else
        read -p "Commit message: " COMMIT_MSG
        [ -z "$COMMIT_MSG" ] && COMMIT_MSG="Update skill content"
    fi
    
    git add -A
    git commit -m "$COMMIT_MSG"
    echo -e "${GREEN}✓${NC} Changes committed"
else
    echo -e "${GREEN}✓${NC} Working tree clean"
fi
echo ""

# ============================================
# STEP 3: Check remote
# ============================================
echo "━━━ STEP 3: Remote Repository ━━━"

REMOTE_URL=$(git remote get-url origin 2>/dev/null || echo "")

if [ -z "$REMOTE_URL" ]; then
    echo "No remote configured."
    
    if $FORCE; then
        echo "Force mode: skipping remote setup (push manually)"
    else
        read -p "Create GitHub repository? [Y/n] " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]] || [[ -z $REPLY ]]; then
            # Check if gh is available
            if ! command -v gh &> /dev/null; then
                echo -e "${RED}GitHub CLI (gh) not installed.${NC}"
                echo "Install it or create repo manually: https://cli.github.com"
                exit 1
            fi
            
            # Check auth
            if ! gh auth status &>/dev/null; then
                echo "Please authenticate: gh auth login"
                exit 1
            fi
            
            read -p "Repository name (default: $SKILL_NAME): " REPO_NAME
            [ -z "$REPO_NAME" ] && REPO_NAME="$SKILL_NAME"
            
            read -p "Description: " REPO_DESC
            [ -z "$REPO_DESC" ] && REPO_DESC="AI assistant skill: $SKILL_NAME"
            
            read -p "Public or private? [public/private] " VISIBILITY
            [[ "$VISIBILITY" != "private" ]] && VISIBILITY="public"
            
            echo "Creating repository..."
            gh repo create "$REPO_NAME" --"$VISIBILITY" --description "$REPO_DESC" --source=. --push
            echo -e "${GREEN}✓${NC} Repository created and pushed"
        else
            echo "Skipping remote setup."
        fi
    fi
else
    echo "Remote: $REMOTE_URL"
    echo -e "${GREEN}✓${NC} Remote configured"
fi
echo ""

# ============================================
# STEP 4: Push
# ============================================
echo "━━━ STEP 4: Push ━━━"

if [ -n "$REMOTE_URL" ]; then
    BRANCH=$(git rev-parse --abbrev-ref HEAD)
    
    # Check if we need to push
    LOCAL=$(git rev-parse "$BRANCH" 2>/dev/null || echo "")
    REMOTE=$(git rev-parse "origin/$BRANCH" 2>/dev/null || echo "")
    
    if [ "$LOCAL" != "$REMOTE" ]; then
        if $FORCE; then
            git push -u origin "$BRANCH"
        else
            read -p "Push to origin/$BRANCH? [Y/n] " -n 1 -r
            echo
            if [[ $REPLY =~ ^[Yy]$ ]] || [[ -z $REPLY ]]; then
                git push -u origin "$BRANCH"
            else
                echo "Skipping push."
            fi
        fi
        echo -e "${GREEN}✓${NC} Pushed to remote"
    else
        echo -e "${GREEN}✓${NC} Already up to date"
    fi
else
    echo "No remote configured, skipping push."
fi
echo ""

# ============================================
# STEP 5: Summary
# ============================================
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo -e "${GREEN}✓ Publish complete!${NC}"
echo ""

if [ -n "$REMOTE_URL" ]; then
    # Extract repo URL for display
    REPO_URL=$(echo "$REMOTE_URL" | sed 's/\.git$//' | sed 's|git@github.com:|https://github.com/|')
    echo "Repository: $REPO_URL"
fi

echo ""
echo "Optional next steps:"
echo "  • Add to ClawdHub: clawdhub publish ."
echo "  • Add to your AGENTS.md skill list"
echo "  • Share on Discord/community"
```

### scaffold.sh

```shell
#!/bin/bash
#
# Skill Scaffold Script
# Create a new skill from templates with proper structure
#
# Usage: ./scaffold.sh <skill-name> [target-directory]
#

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

if [ -z "$1" ]; then
    echo "Usage: $0 <skill-name> [target-directory]"
    echo ""
    echo "Examples:"
    echo "  $0 my-awesome-skill"
    echo "  $0 my-awesome-skill ~/projects/skills/"
    exit 1
fi

SKILL_NAME="$1"
TARGET_DIR="${2:-.}"
SKILL_DIR="$TARGET_DIR/$SKILL_NAME"

# Validate skill name
if [[ ! "$SKILL_NAME" =~ ^[a-z0-9]([a-z0-9-]*[a-z0-9])?$ ]]; then
    echo -e "${RED}Error:${NC} Skill name must be lowercase, alphanumeric with hyphens only"
    echo "  Valid: my-skill, skill123, awesome-tool"
    echo "  Invalid: My_Skill, skill.name, -skill-"
    exit 1
fi

if [ -d "$SKILL_DIR" ]; then
    echo -e "${RED}Error:${NC} Directory already exists: $SKILL_DIR"
    exit 1
fi

echo ""
echo -e "${BLUE}🔨 Scaffolding new skill:${NC} $SKILL_NAME"
echo "   Location: $SKILL_DIR"
echo ""

# Create directory
mkdir -p "$SKILL_DIR"
cd "$SKILL_DIR"

# Get author info
AUTHOR=$(git config user.name 2>/dev/null || echo "")
YEAR=$(date +%Y)

# Create SKILL.md
echo -e "${GREEN}→${NC} Creating SKILL.md"
SKILL_TITLE=$(echo "$SKILL_NAME" | sed 's/-/ /g' | sed 's/\b\(.\)/\u\1/g')
cat > SKILL.md << EOF
# $SKILL_TITLE

[One-line description of what this skill provides]

## When to Use

- [Specific trigger condition 1]
- [Specific trigger condition 2]
- [Keywords that should activate this skill]

## Quick Reference

[Most essential information - the stuff you need 80% of the time]

| Command/Concept | Description |
|-----------------|-------------|
| \`example\` | [What it does] |

## Overview

[2-3 paragraphs explaining the skill in more detail]

## [Main Section]

[Detailed content organized logically]

## Examples

### Example 1: [Description]

\`\`\`bash
# [Complete, working example]
\`\`\`

## Troubleshooting

| Issue | Solution |
|-------|----------|
| [Common problem] | [How to fix] |

## Links

- [Official Docs](https://example.com)
EOF

# Create README.md
echo -e "${GREEN}→${NC} Creating README.md"
cat > README.md << EOF
# $SKILL_TITLE

[Brief description - 1-2 sentences]

## What's Inside

| File | Description |
|------|-------------|
| \`SKILL.md\` | Main skill content and quick reference |

## Quick Summary

[Core value proposition - what can someone do with this skill?]

## Usage

This skill is designed for AI assistants. Load it when:
- [Trigger condition 1]
- [Trigger condition 2]

## Requirements

- [Any dependencies or prerequisites]

## License

MIT License - see [LICENSE](LICENSE) for details.
EOF

# Create LICENSE
echo -e "${GREEN}→${NC} Creating LICENSE"
cat > LICENSE << EOF
MIT License

Copyright (c) $YEAR $AUTHOR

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
EOF

# Create .gitignore
echo -e "${GREEN}→${NC} Creating .gitignore"
cat > .gitignore << 'EOF'
# OS files
.DS_Store
Thumbs.db

# Editor files
*.swp
*.swo
*~
.idea/
.vscode/

# Temporary files
*.tmp
*.bak
*.log

# Test artifacts
test-output/
EOF

# Initialize git
echo -e "${GREEN}→${NC} Initializing git repository"
git init -q
git branch -m main 2>/dev/null || true
git add -A
git commit -q -m "Initial scaffold for $SKILL_NAME"

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo -e "${GREEN}✓ Skill scaffolded successfully!${NC}"
echo ""
echo "Next steps:"
echo "  1. cd $SKILL_DIR"
echo "  2. Edit SKILL.md with your content"
echo "  3. Edit README.md with description"
echo "  4. Run: $SCRIPT_DIR/audit.sh ."
echo "  5. Commit and push!"
echo ""
echo "Structure created:"
echo "  $SKILL_NAME/"
echo "  ├── SKILL.md      ← Main content (edit this)"
echo "  ├── README.md     ← GitHub readme (edit this)"
echo "  ├── LICENSE       ← MIT license"
echo "  └── .gitignore"
```

### score.sh

```shell
#!/bin/bash
#
# Skill Quality Score
# Rate a skill on multiple dimensions (0-100)
#
# Usage: ./score.sh [skill-directory]
#

SKILL_DIR="${1:-.}"
cd "$SKILL_DIR"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m'

echo ""
echo -e "${BLUE}📊 Skill Quality Score${NC}"
echo "   $(basename "$(pwd)")"
echo ""

TOTAL_SCORE=0
MAX_SCORE=0

score_item() {
    local name="$1"
    local points="$2"
    local max="$3"
    local reason="$4"
    
    TOTAL_SCORE=$((TOTAL_SCORE + points))
    MAX_SCORE=$((MAX_SCORE + max))
    
    local pct=$((points * 100 / max))
    
    if [ $pct -ge 80 ]; then
        COLOR=$GREEN
    elif [ $pct -ge 50 ]; then
        COLOR=$YELLOW
    else
        COLOR=$RED
    fi
    
    printf "  %-25s ${COLOR}%2d/%2d${NC}  %s\n" "$name" "$points" "$max" "$reason"
}

# ============================================
# STRUCTURE (20 points)
# ============================================
echo "━━━ STRUCTURE ━━━"

# SKILL.md exists (5)
if [ -f "SKILL.md" ]; then
    score_item "SKILL.md" 5 5 "✓ exists"
else
    score_item "SKILL.md" 0 5 "✗ missing (required)"
fi

# README.md exists (3)
if [ -f "README.md" ]; then
    score_item "README.md" 3 3 "✓ exists"
else
    score_item "README.md" 0 3 "✗ missing"
fi

# LICENSE exists (2)
if [ -f "LICENSE" ] || [ -f "LICENSE.md" ] || [ -f "LICENSE.txt" ]; then
    score_item "LICENSE" 2 2 "✓ exists"
else
    score_item "LICENSE" 0 2 "✗ missing"
fi

# .gitignore exists (2)
if [ -f ".gitignore" ]; then
    score_item ".gitignore" 2 2 "✓ exists"
else
    score_item ".gitignore" 0 2 "✗ missing"
fi

# Git repo (3)
if [ -d ".git" ]; then
    score_item "Git repository" 3 3 "✓ initialized"
else
    score_item "Git repository" 0 3 "✗ not a repo"
fi

# Logical file count (5)
FILE_COUNT=$(find . -name "*.md" -type f | wc -l)
if [ $FILE_COUNT -ge 1 ] && [ $FILE_COUNT -le 10 ]; then
    score_item "File organization" 5 5 "✓ $FILE_COUNT files (good)"
elif [ $FILE_COUNT -le 20 ]; then
    score_item "File organization" 3 5 "○ $FILE_COUNT files (consider splitting)"
else
    score_item "File organization" 1 5 "✗ $FILE_COUNT files (too many)"
fi

echo ""

# ============================================
# DOCUMENTATION (30 points)
# ============================================
echo "━━━ DOCUMENTATION ━━━"

# README quality check (5)
if [ -f "README.md" ]; then
    README_ISSUES=0
    
    # Check for AI buzzwords
    AI_BUZZWORDS=$(grep -ciE "(comprehensive solution|seamless|robust|scalable|leverage|cutting-edge|revolutionary|game-changing|ever-evolving landscape|serves as a testament)" README.md 2>/dev/null || echo 0)
    [ "$AI_BUZZWORDS" -gt 0 ] && README_ISSUES=$((README_ISSUES + AI_BUZZWORDS))
    
    # Check first line isn't generic welcome
    FIRST_LINE=$(head -3 README.md | grep -ciE "^(welcome|introduction|getting started|about)" 2>/dev/null || echo 0)
    [ "$FIRST_LINE" -gt 0 ] && README_ISSUES=$((README_ISSUES + 2))
    
    # Check for emoji-decorated headers
    EMOJI_HEADERS=$(grep -cE "^#+.*[🚀💡✨🎯🔥⭐]" README.md 2>/dev/null || echo 0)
    [ "$EMOJI_HEADERS" -gt 2 ] && README_ISSUES=$((README_ISSUES + 1))
    
    if [ $README_ISSUES -eq 0 ]; then
        score_item "README quality" 5 5 "✓ clear, human-sounding"
    elif [ $README_ISSUES -le 2 ]; then
        score_item "README quality" 3 5 "○ minor issues ($README_ISSUES)"
    else
        score_item "README quality" 1 5 "✗ AI-sounding ($README_ISSUES issues)"
    fi
else
    score_item "README quality" 0 5 "✗ no README"
fi

# When to Use section (8)
if [ -f "SKILL.md" ] && grep -qi "when to use\|## when" SKILL.md; then
    TRIGGERS=$(grep -A 10 -i "when to use\|## when" SKILL.md | grep "^-" | wc -l)
    if [ $TRIGGERS -ge 3 ]; then
        score_item "When to Use" 8 8 "✓ $TRIGGERS triggers defined"
    elif [ $TRIGGERS -ge 1 ]; then
        score_item "When to Use" 5 8 "○ $TRIGGERS triggers (add more)"
    else
        score_item "When to Use" 3 8 "○ section exists but empty"
    fi
else
    score_item "When to Use" 0 8 "✗ missing section"
fi

# Quick Reference (5)
if [ -f "SKILL.md" ] && grep -qiE "quick ref|## ref|## quick" SKILL.md; then
    score_item "Quick Reference" 5 5 "✓ exists"
else
    score_item "Quick Reference" 2 5 "○ consider adding"
fi

# Examples (7)
EXAMPLES=$(grep -c '```' ./*.md 2>/dev/null | awk -F: '{sum += $2} END {print int(sum/2)}')
if [ $EXAMPLES -ge 5 ]; then
    score_item "Examples" 7 7 "✓ $EXAMPLES code examples"
elif [ $EXAMPLES -ge 2 ]; then
    score_item "Examples" 5 7 "○ $EXAMPLES examples (add more)"
elif [ $EXAMPLES -ge 1 ]; then
    score_item "Examples" 3 7 "○ $EXAMPLES example (add more)"
else
    score_item "Examples" 0 7 "✗ no examples"
fi

# Links (5)
EXT_LINKS=$(grep -ohE '\[.*\]\(https?://[^)]+\)' ./*.md 2>/dev/null | wc -l)
if [ $EXT_LINKS -ge 3 ]; then
    score_item "External Links" 5 5 "✓ $EXT_LINKS links"
elif [ $EXT_LINKS -ge 1 ]; then
    score_item "External Links" 3 5 "○ $EXT_LINKS links"
else
    score_item "External Links" 1 5 "○ no external links"
fi

echo ""

# ============================================
# QUALITY (25 points)
# ============================================
echo "━━━ QUALITY ━━━"

# No TODOs (5) - exclude templates dir and grep/code examples
TODO_COUNT=$(grep -rniE "(TODO|FIXME|XXX)" . --include="*.md" --exclude-dir=templates 2>/dev/null | grep -v "grep.*TODO\|echo.*TODO\|\"TODO" | wc -l)
if [ $TODO_COUNT -eq 0 ]; then
    score_item "No TODOs" 5 5 "✓ clean"
elif [ $TODO_COUNT -le 3 ]; then
    score_item "No TODOs" 3 5 "○ $TODO_COUNT items"
else
    score_item "No TODOs" 0 5 "✗ $TODO_COUNT items"
fi

# No placeholder text (5) - exclude templates directory
if ! grep -rniE "(lorem ipsum|TBD|placeholder|CHANGEME)" . --include="*.md" --exclude-dir=templates 2>/dev/null > /dev/null; then
    score_item "No placeholders" 5 5 "✓ clean"
else
    score_item "No placeholders" 0 5 "✗ found"
fi

# Consistent formatting (5)
UNMARKED_BLOCKS=$(grep -c '^```$' ./*.md 2>/dev/null | awk -F: '{sum += $2} END {print sum}')
if [ "$UNMARKED_BLOCKS" -eq 0 ] || [ -z "$UNMARKED_BLOCKS" ]; then
    score_item "Code block langs" 5 5 "✓ all marked"
else
    score_item "Code block langs" 2 5 "○ $UNMARKED_BLOCKS unmarked"
fi

# Size efficiency (10)
TOTAL_BYTES=$(find . -name "*.md" -type f -exec cat {} \; 2>/dev/null | wc -c)
TOKENS_EST=$((TOTAL_BYTES / 4))
if [ $TOKENS_EST -lt 5000 ]; then
    score_item "Size efficiency" 10 10 "✓ ~$TOKENS_EST tokens (excellent)"
elif [ $TOKENS_EST -lt 10000 ]; then
    score_item "Size efficiency" 8 10 "✓ ~$TOKENS_EST tokens (good)"
elif [ $TOKENS_EST -lt 20000 ]; then
    score_item "Size efficiency" 5 10 "○ ~$TOKENS_EST tokens (large)"
else
    score_item "Size efficiency" 2 10 "✗ ~$TOKENS_EST tokens (too large)"
fi

echo ""

# ============================================
# SECURITY (20 points)
# ============================================
echo "━━━ SECURITY ━━━"

# No secrets (10)
if ! grep -rniE "(api[_-]?key|secret|password)\s*[=:]\s*['\"]?[a-zA-Z0-9]{16,}" . --include="*.md" --exclude-dir=templates 2>/dev/null | grep -v "example\|sample" > /dev/null; then
    score_item "No secrets" 10 10 "✓ clean"
else
    score_item "No secrets" 0 10 "✗ potential secrets found"
fi

# No hardcoded paths (5)
if ! grep -rniE "\/home\/[a-z]+|\/Users\/[a-zA-Z]+" . --include="*.md" --exclude-dir=templates 2>/dev/null > /dev/null; then
    score_item "No hardcoded paths" 5 5 "✓ portable"
else
    score_item "No hardcoded paths" 0 5 "✗ hardcoded paths found"
fi

# No personal data (5)
if ! grep -rniE "@(gmail|yahoo|hotmail|proton)\." . --include="*.md" --exclude-dir=templates 2>/dev/null > /dev/null; then
    score_item "No personal emails" 5 5 "✓ clean"
else
    score_item "No personal emails" 2 5 "○ personal emails found"
fi

echo ""

# ============================================
# MAINTENANCE (10 points)
# ============================================
echo "━━━ MAINTENANCE ━━━"

# Git history (5)
if [ -d ".git" ]; then
    COMMITS=$(git rev-list --count HEAD 2>/dev/null || echo 0)
    if [ $COMMITS -ge 5 ]; then
        score_item "Git history" 5 5 "✓ $COMMITS commits"
    elif [ $COMMITS -ge 2 ]; then
        score_item "Git history" 3 5 "○ $COMMITS commits"
    else
        score_item "Git history" 1 5 "○ $COMMITS commits"
    fi
else
    score_item "Git history" 0 5 "✗ no git"
fi

# Has tags/versions (5)
if [ -d ".git" ]; then
    TAGS=$(git tag -l 2>/dev/null | wc -l)
    if [ $TAGS -ge 1 ]; then
        score_item "Versioning" 5 5 "✓ $TAGS version tags"
    else
        score_item "Versioning" 2 5 "○ no version tags"
    fi
else
    score_item "Versioning" 0 5 "✗ no git"
fi

echo ""

# ============================================
# FINAL SCORE
# ============================================
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
FINAL_PCT=$((TOTAL_SCORE * 100 / MAX_SCORE))

if [ $FINAL_PCT -ge 90 ]; then
    GRADE="A"
    GRADE_COLOR=$GREEN
    VERDICT="Excellent! Ready for publication."
elif [ $FINAL_PCT -ge 80 ]; then
    GRADE="B"
    GRADE_COLOR=$GREEN
    VERDICT="Good quality. Minor improvements possible."
elif [ $FINAL_PCT -ge 70 ]; then
    GRADE="C"
    GRADE_COLOR=$YELLOW
    VERDICT="Acceptable. Consider improvements before publishing."
elif [ $FINAL_PCT -ge 60 ]; then
    GRADE="D"
    GRADE_COLOR=$YELLOW
    VERDICT="Needs work. Address issues before publishing."
else
    GRADE="F"
    GRADE_COLOR=$RED
    VERDICT="Not ready. Significant improvements needed."
fi

echo ""
printf "  ${GRADE_COLOR}SCORE: %d/%d (%d%%) - Grade: %s${NC}\n" "$TOTAL_SCORE" "$MAX_SCORE" "$FINAL_PCT" "$GRADE"
echo ""
echo "  $VERDICT"
echo ""
```

### templates/github-actions/skill-audit.yml

```yaml
# GitHub Actions workflow for skill auditing
# Copy to .github/workflows/skill-audit.yml in your skill repo

name: Skill Audit

on:
  push:
    branches: [main, master]
  pull_request:
    branches: [main, master]

jobs:
  audit:
    runs-on: ubuntu-latest
    
    steps:
      - name: Checkout
        uses: actions/checkout@v4
      
      - name: Check required files
        run: |
          echo "Checking required files..."
          [ -f "SKILL.md" ] && echo "✓ SKILL.md exists" || (echo "✗ SKILL.md missing" && exit 1)
          [ -f "README.md" ] && echo "✓ README.md exists" || echo "⚠ README.md missing (recommended)"
          [ -f "LICENSE" ] || [ -f "LICENSE.md" ] && echo "✓ LICENSE exists" || echo "⚠ LICENSE missing"
      
      - name: Check for secrets
        run: |
          echo "Scanning for potential secrets..."
          if grep -rniE "(api[_-]?key|secret|password|token|bearer)\s*[=:]\s*['\"]?[a-zA-Z0-9]{16,}" . --include="*.md" 2>/dev/null | grep -v "example\|sample\|your[_-]"; then
            echo "⚠ Potential secrets found - please review"
            exit 1
          fi
          
          if grep -rniE "(sk-[a-zA-Z0-9]{20,}|ghp_[a-zA-Z0-9]{20,}|gho_[a-zA-Z0-9]{20,})" . --include="*.md" 2>/dev/null; then
            echo "✗ API key patterns found"
            exit 1
          fi
          echo "✓ No obvious secrets found"
      
      - name: Check for hardcoded paths
        run: |
          echo "Checking for hardcoded paths..."
          if grep -rniE "\/home\/[a-z]+" . --include="*.md" 2>/dev/null; then
            echo "✗ Hardcoded /home/ paths found"
            exit 1
          fi
          if grep -rniE "\/Users\/[a-zA-Z]+" . --include="*.md" 2>/dev/null; then
            echo "✗ Hardcoded /Users/ paths found"
            exit 1
          fi
          echo "✓ No hardcoded paths"
      
      - name: Check for TODOs
        run: |
          echo "Checking for TODOs..."
          TODO_COUNT=$(grep -rniE "(TODO|FIXME|XXX)" . --include="*.md" 2>/dev/null | wc -l || echo 0)
          if [ "$TODO_COUNT" -gt 0 ]; then
            echo "⚠ Found $TODO_COUNT TODO/FIXME items:"
            grep -rniE "(TODO|FIXME|XXX)" . --include="*.md" 2>/dev/null | head -5
          else
            echo "✓ No TODOs found"
          fi
      
      - name: Validate internal links
        run: |
          echo "Checking internal links..."
          ERRORS=0
          for file in $(find . -name "*.md" -type f); do
            links=$(grep -oE '\[.*\]\(\.?/?[^)]+\.md\)' "$file" 2>/dev/null | grep -oE '\(\.?/?[^)]+\.md\)' | tr -d '()' || true)
            for link in $links; do
              dir=$(dirname "$file")
              target="$dir/$link"
              if [ ! -f "$target" ]; then
                echo "✗ Broken link: $file → $link"
                ERRORS=$((ERRORS + 1))
              fi
            done
          done
          [ $ERRORS -eq 0 ] && echo "✓ All internal links valid" || exit 1
      
      - name: Check SKILL.md structure
        run: |
          echo "Checking SKILL.md structure..."
          if [ -f "SKILL.md" ]; then
            if grep -qi "when to use\|## when" SKILL.md; then
              echo "✓ SKILL.md has 'When to Use' section"
            else
              echo "⚠ SKILL.md missing 'When to Use' section"
            fi
          fi
      
      - name: Size analysis
        run: |
          echo "Analyzing size..."
          TOTAL_BYTES=$(find . -name "*.md" -type f -exec cat {} \; | wc -c)
          TOKENS_EST=$((TOTAL_BYTES / 4))
          echo "Total size: $TOTAL_BYTES bytes (~$TOKENS_EST tokens)"
          
          if [ $TOKENS_EST -gt 20000 ]; then
            echo "⚠ Large skill - may impact context significantly"
          elif [ $TOKENS_EST -gt 10000 ]; then
            echo "⚠ Moderate size - consider splitting"
          else
            echo "✓ Good size"
          fi
```

### validate-links.sh

```shell
#!/bin/bash
#
# Link Validator
# Check all internal and external links in skill files
#
# Usage: ./validate-links.sh [skill-directory] [--external]
#   --external: Also validate external URLs (slower, requires internet)
#

SKILL_DIR="${1:-.}"
CHECK_EXTERNAL=false
[[ "$*" == *"--external"* ]] && CHECK_EXTERNAL=true

cd "$SKILL_DIR"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

ERRORS=0
WARNINGS=0

echo ""
echo -e "${BLUE}🔗 Validating links:${NC} $(basename "$(pwd)")"
echo "   External checks: $($CHECK_EXTERNAL && echo "enabled" || echo "disabled")"
echo ""

# ============================================
# INTERNAL LINKS
# ============================================
echo "━━━ INTERNAL LINKS ━━━"

for file in $(find . -name "*.md" -type f); do
    # Extract markdown links to local files: [text](path.md) or [text](./path.md)
    links=$(grep -oE '\[.*\]\(\.?/?[^)]+\.md\)' "$file" 2>/dev/null | grep -oE '\(\.?/?[^)]+\.md\)' | tr -d '()')
    
    for link in $links; do
        # Resolve relative path
        dir=$(dirname "$file")
        target="$dir/$link"
        
        # Normalize path
        target=$(realpath -m "$target" 2>/dev/null || echo "$target")
        
        if [ ! -f "$target" ]; then
            echo -e "${RED}✗${NC} Broken: $file → $link"
            ((ERRORS++))
        else
            echo -e "${GREEN}✓${NC} OK: $file → $link"
        fi
    done
done

[ $ERRORS -eq 0 ] && echo -e "${GREEN}✓${NC} All internal links valid"
echo ""

# ============================================
# ANCHOR LINKS
# ============================================
echo "━━━ ANCHOR LINKS ━━━"

for file in $(find . -name "*.md" -type f); do
    # Extract anchor links: [text](#anchor)
    anchors=$(grep -oE '\[.*\]\(#[^)]+\)' "$file" 2>/dev/null | grep -oE '#[^)]+' | tr -d '#')
    
    for anchor in $anchors; do
        # Check if heading exists (simplified: look for ## Anchor or similar)
        # Convert anchor to heading format (kebab-case to words)
        heading_pattern=$(echo "$anchor" | tr '-' ' ')
        
        if ! grep -qi "^#.*$heading_pattern" "$file" 2>/dev/null; then
            echo -e "${YELLOW}⚠${NC} Possibly broken anchor: $file → #$anchor"
            ((WARNINGS++))
        fi
    done
done

[ $WARNINGS -eq 0 ] && echo -e "${GREEN}✓${NC} Anchor links look OK (basic check)"
echo ""

# ============================================
# EXTERNAL LINKS
# ============================================
echo "━━━ EXTERNAL LINKS ━━━"

# Collect all external URLs
URLS=$(grep -ohE 'https?://[^)>\s"]+' ./*.md 2>/dev/null | sort -u)
URL_COUNT=$(echo "$URLS" | grep -c "http" || echo 0)

echo "Found $URL_COUNT unique external URLs"

if $CHECK_EXTERNAL; then
    echo "Checking external URLs (this may take a moment)..."
    echo ""
    
    for url in $URLS; do
        # Clean URL (remove trailing punctuation)
        url=$(echo "$url" | sed 's/[.,;:!?]$//')
        
        # Skip obviously dynamic URLs
        if [[ "$url" == *"example.com"* ]] || [[ "$url" == *"localhost"* ]]; then
            echo -e "${YELLOW}⊘${NC} Skipped (example): $url"
            continue
        fi
        
        # Check URL with timeout
        HTTP_CODE=$(curl -o /dev/null -s -w "%{http_code}" --max-time 10 -L "$url" 2>/dev/null || echo "000")
        
        if [ "$HTTP_CODE" -ge 200 ] && [ "$HTTP_CODE" -lt 400 ]; then
            echo -e "${GREEN}✓${NC} $HTTP_CODE: $url"
        elif [ "$HTTP_CODE" == "000" ]; then
            echo -e "${RED}✗${NC} Timeout/Error: $url"
            ((ERRORS++))
        else
            echo -e "${RED}✗${NC} $HTTP_CODE: $url"
            ((ERRORS++))
        fi
    done
else
    echo "Use --external flag to validate external URLs"
    echo ""
    echo "External URLs found:"
    echo "$URLS" | head -10
    [ $URL_COUNT -gt 10 ] && echo "  ... and $((URL_COUNT - 10)) more"
fi

echo ""

# ============================================
# IMAGE REFERENCES
# ============================================
echo "━━━ IMAGE REFERENCES ━━━"

IMAGES=$(grep -ohE '!\[.*\]\([^)]+\)' ./*.md 2>/dev/null | grep -oE '\([^)]+\)' | tr -d '()')
IMG_COUNT=$(echo "$IMAGES" | grep -c "." 2>/dev/null || echo 0)

if [ $IMG_COUNT -gt 0 ]; then
    echo "Found $IMG_COUNT image references"
    
    for img in $IMAGES; do
        if [[ "$img" == http* ]]; then
            echo -e "${BLUE}↗${NC} External image: $img"
        elif [ -f "$img" ]; then
            echo -e "${GREEN}✓${NC} Local image: $img"
        else
            echo -e "${RED}✗${NC} Missing image: $img"
            ((ERRORS++))
        fi
    done
else
    echo "No image references found"
fi

echo ""

# ============================================
# SUMMARY
# ============================================
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
if [ $ERRORS -gt 0 ]; then
    echo -e "${RED}✗ Found $ERRORS broken link(s)${NC}"
    [ $WARNINGS -gt 0 ] && echo -e "${YELLOW}  Plus $WARNINGS warning(s)${NC}"
    exit 1
elif [ $WARNINGS -gt 0 ]; then
    echo -e "${YELLOW}⚠ $WARNINGS warning(s), no errors${NC}"
    exit 0
else
    echo -e "${GREEN}✓ All links valid!${NC}"
    exit 0
fi
```

