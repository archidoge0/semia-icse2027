---
name: fis-architecture
description: Multi-agent workflow framework using JSON tickets and file-based coordination. Use when managing multi-agent workflows through JSON tickets, tracking tasks with file-based coordination, generating agent badges, or implementing FIS (Federal Intelligence System) workflow patterns.
---

# FIS Architecture

Multi-agent workflow framework using JSON tickets and file-based coordination.

## Overview

FIS (Federal Intelligence System) manages multi-agent workflows through:
- **JSON tickets** for task tracking
- **File-based** coordination (no database)
- **Markdown** for knowledge storage
- **Optional** Python helpers for badge generation

## Quick Start

### 1. Create Ticket

```bash
python3 lib/fis_lifecycle.py create \
  --agent "worker" \
  --task "Your task description" \
  --role "worker"
```

Or via Python:
```python
from lib.fis_lifecycle import FISLifecycle

fis = FISLifecycle()
fis.create_ticket(
    agent="worker",
    task="Your task description",
    role="worker"
)
```

### 2. Complete Task

```bash
python3 lib/fis_lifecycle.py complete \
  --ticket-id "TASK_XXX"
```

### 3. List Active Tickets

```bash
python3 lib/fis_lifecycle.py list
```

### 4. Generate Badge (Optional)

**Quick generation:**
```bash
cd lib
python3 badge_generator.py
```

**Single badge:**
```python
from lib.badge_generator import generate_badge_with_task

path = generate_badge_with_task(
    agent_name="Worker-001",
    role="WORKER",
    task_desc="Your task description",
    task_requirements=["Step 1", "Step 2", "Step 3"]
)
```

**Multiple badges:**
```python
from lib.badge_generator import generate_multi_badge

cards = [
    {
        'agent_name': 'Worker-001',
        'role': 'worker',
        'task_desc': 'Implement feature A',
        'task_requirements': ['Design', 'Code', 'Test']
    },
    {
        'agent_name': 'Reviewer-001',
        'role': 'reviewer',
        'task_desc': 'Review implementation',
        'task_requirements': ['Check code', 'Verify tests']
    }
]
path = generate_multi_badge(cards, "team_badges.png")
```

**Custom badge with full control:**
```python
from lib.badge_generator import BadgeGenerator
from datetime import datetime

generator = BadgeGenerator()

agent_data = {
    'name': 'Custom-Agent',
    'id': f'AGENT-{datetime.now().year}-001',
    'role': 'WORKER',
    'task_id': '#TASK-001',
    'soul': '"Execute with precision"',
    'responsibilities': [
        "Complete assigned tasks",
        "Report progress promptly"
    ],
    'output_formats': 'MARKDOWN | JSON',
    'task_requirements': [
        "1. Analyze requirements",
        "2. Implement solution"
    ],
    'status': 'ACTIVE',
    # 'qr_url': 'https://your-link.com'  # Optional: adds QR code
}

path = generator.create_badge(agent_data)
```

## File Structure

Skill files:
```
lib/
├── fis_lifecycle.py      # Ticket lifecycle management
├── badge_generator.py    # Badge image generation
└── fis_config.py         # Configuration

examples/
└── demo.py               # Runnable examples showing badge generation
```

Workflow hub (created at runtime):
```
~/.openclaw/fis-hub/           # Your workflow hub
├── tickets/
│   ├── active/               # Active tasks
│   └── completed/            # Archived tasks
└── knowledge/                # Shared knowledge
```

## Ticket Format

```json
{
  "ticket_id": "TASK_001",
  "agent_id": "worker-001",
  "role": "worker",
  "task": "Task description",
  "status": "active",
  "created_at": "2026-02-25T10:00:00",
  "updated_at": "2026-02-25T10:00:00"
}
```

## Workflow

1. **Create** ticket with task description
2. **Execute** task by worker agent
3. **Review** (optional) by reviewer agent
4. **Complete** and archive ticket

## Badge Output

Badges are saved to: `~/.openclaw/output/badges/`

Badge features:
- Security level and workspace ID display
- Optional QR code (when `qr_url` provided)
- Chinese font support

## Dependencies

Optional (for badges):
- `Pillow>=9.0.0`
- `qrcode>=7.0`

## License

MIT

## [Additional Markdown]

### AGENT_GUIDE.md

# Agent Guide - FIS 3.2.0-lite

> **For OpenClaw Agents using FIS Architecture**

---

## What You Get

FIS 3.2 provides **workflow management** for multi-agent collaboration:

- **Ticket System**: JSON-based task tracking
- **Badge Generator**: Visual identity for subagents
- **QMD Integration**: Semantic search for knowledge

---

## Decision Tree: When to Use SubAgent?

```
User Request
    ↓
┌─────────────────────────────────────┐
│ 1. Needs multiple specialist roles? │
│ 2. Duration > 10 minutes?           │
│ 3. High failure impact?             │
│ 4. Batch processing needed?         │
└─────────────────────────────────────┘
    ↓ Any YES                  ↓ All NO
Use SubAgent               Direct handling
```

---

## Quick Scenarios

| Scenario | Action | Reason |
|----------|--------|--------|
| "Check weather" | ❌ Direct | Quick lookup |
| "Explain bubble sort" | ❌ Direct | Simple explanation |
| "Summarize this file" | ❌ Direct | Single task |
| "Implement + verify algorithm" | ✅ SubAgent | Worker + Reviewer |
| "Design UI components" | ✅ SubAgent | Specialized work |
| "Process 1000 files" | ✅ SubAgent | Batch + parallel |
| "Research + implement" | ✅ SubAgent | Multi-phase |

---

## Creating a SubAgent

### 1. Create Ticket

```bash
cat > ~/.openclaw/fis-hub/tickets/active/TASK_001.json << 'EOF'
{
  "ticket_id": "TASK_001",
  "agent_id": "worker-001",
  "parent": "cybermao",
  "role": "worker",
  "task": "Implement PTVF filter",
  "status": "active",
  "created_at": "2026-02-19T21:00:00",
  "timeout_minutes": 60
}
EOF
```

### 2. Generate Badge (Optional)

```bash
cd ~/.openclaw/workspace/skills/fis-architecture/lib
python3 badge_generator_v7.py
# Follow interactive prompts
```

### 3. Complete and Archive

```bash
# When task is done
mv ~/.openclaw/fis-hub/tickets/active/TASK_001.json \
   ~/.openclaw/fis-hub/tickets/completed/
```

---

## Workflow Patterns

### Pattern 1: Worker → Reviewer

```python
# Pseudo-code workflow
1. Create worker ticket
2. Wait for completion
3. Create reviewer ticket
4. Reviewer checks output
5. Archive both tickets
```

### Pattern 2: Research → Execute

```
Researcher investigates options
         ↓
   Delivers findings
         ↓
Worker implements chosen approach
         ↓
   Delivers code
```

### Pattern 3: Parallel Sharding

```
Task split into 4 chunks
         ↓
Worker-1 → Worker-2 → Worker-3 → Worker-4
         ↓
   All complete
         ↓
Aggregator combines results
```

---

## Anti-Patterns: Don't Do This!

### ❌ Over-decomposition
```python
# Bad: Creating agents for trivial tasks
planner = create_agent("plan")
worker = create_agent("implement")
reviewer = create_agent("review")
# User just wanted to convert a file!
```

### ❌ No Cleanup
```python
# Bad: Leaving tickets in active/ forever
# Always archive completed tasks
```

### ❌ Wrong Role
```python
# Bad: Using researcher for implementation
# Match role to actual need
```

---

## Best Practices

### ✅ Check Before Creating
- [ ] Is this too complex for direct handling?
- [ ] Do I have a clear completion criteria?
- [ ] Can I archive this when done?

### ✅ Use Correct Role
- **worker**: Implementation, execution
- **reviewer**: Quality assurance
- **researcher**: Investigation, analysis
- **formatter**: Conversion, cleanup

### ✅ Keep Tickets Tidy
- Archive completed tasks promptly
- Use descriptive ticket IDs
- Include timeout estimates

---

## Knowledge Management (QMD)

**Don't use custom registries — use QMD:**

```bash
# Search for existing knowledge
mcporter call 'exa.web_search_exa(query: "GPR VMD decomposition", numResults: 5)'

# Find relevant skills
mcporter call 'exa.web_search_exa(query: "SKILL.md image generation", numResults: 5)'
```

**Add knowledge**: Drop Markdown files into `knowledge/` directories.

---

## Remember

> **FIS is for workflow, not content.**  
> Use Tickets for process, QMD for knowledge.  
> Simple tasks = direct handling.  > Complex workflows = SubAgents.

*FIS 3.2.0-lite — Minimal workflow, maximal clarity 🐱⚡*

### CONFIGURATION.md

# Configuration Guide - FIS 3.2.0-lite

> **Customize Your Shared Hub**

---

## Default Configuration

FIS 3.2 uses a simplified structure:

```
~/.openclaw/
├── fis-hub/             # Default Shared Hub
│   ├── tickets/                  # Task workflow
│   ├── knowledge/                # Shared knowledge (QMD-indexed)
│   ├── results/                  # Research outputs
│   └── .fis3.1/                  # Light configuration
└── workspace/                    # Your agent workspace
```

## Custom Shared Hub Name

### Method 1: Create Manually

```bash
# Create your custom hub
mkdir -p ~/.openclaw/my-project/{tickets/active,tickets/completed,knowledge,results,.fis3.1}

# Add a notification file
echo '{}' > ~/.openclaw/my-project/.fis3.1/notifications.json
```

### Method 2: Copy Template

```bash
# Copy existing structure
cp -r ~/.openclaw/fis-hub ~/.openclaw/my-project

# Clean up old data if needed
rm -rf ~/.openclaw/my-project/tickets/completed/*
```

---

## Multi-Project Support

Create independent hubs for different projects:

```
~/.openclaw/
├── fis-hub/             # GPR research project
├── product-dev/                  # Product development
└── team-collaboration/           # Team workspace
```

Each hub is completely independent with its own tickets and knowledge.

---

## Naming Conventions

| Scenario | Suggested Name |
|----------|---------------|
| Personal general | `fis-hub`, `personal-hub` |
| Research project | `research-lab`, `project-name` |
| Product development | `product-dev`, `app-name` |
| Team collaboration | `team-hub`, `org-name` |
| Temporary experiment | `experiment-2026` |

---

## Updating References

When you change hub names, update references in:

1. **Documentation** — Update any hardcoded paths
2. **Scripts** — Use relative paths or environment variables
3. **Memory files** — Update `MEMORY.md` references

---

## Environment Variable (Optional)

Set a default hub in your shell:

```bash
# Add to ~/.bashrc or ~/.zshrc
export FIS_SHARED_HUB="$HOME/.openclaw/fis-hub"
```

Then reference it in scripts:
```bash
TICKET_DIR="$FIS_SHARED_HUB/tickets/active"
```

---

## Simplified from 3.1

FIS 3.2 no longer requires:
- Initialization scripts
- Python path setup
- Registry files
- Complex directory structures

Just create tickets and knowledge files directly.

---

*FIS 3.2.0-lite — Minimal configuration 🐱⚡*

### INSTALL_CHECKLIST.md

# Installation Checklist - FIS 3.2.2-lite

> **Minimal installation — maximum clarity**  
> **Security Notice**: Review all Python scripts in `lib/` before execution. Core FIS functionality requires no Python; Python tools are optional helpers.

---

## Security Checklist

Before installing, audit the included files:

- [ ] **Review `lib/` scripts** — Open and verify badge_generator_v7.py and other Python files don't perform unexpected writes or network calls
- [ ] **Understand permissions** — Tickets can include `resources` fields (file_read, code_execute) that affect agent behavior; use with caution
- [ ] **Optional Python tools** — Core FIS works without Python; only run lib/ scripts if you need badge generation
- [ ] **Sandbox first** — Test in an isolated environment before production use

---

## What FIS 3.2 Creates

FIS 3.2 has a **simplified structure**:

```
~/.openclaw/fis-hub/           # Shared Hub (may already exist)
├── tickets/
│   ├── active/                        # Active task tickets
│   └── completed/                     # Archived tickets
├── knowledge/                         # Shared knowledge (QMD-indexed)
├── results/                           # Research outputs
└── .fis3.1/
    └── notifications.json             # Light event log
```

### Directory Details

| Directory | Purpose | Created By |
|-----------|---------|------------|
| `tickets/active/` | Active task JSON files | You (as needed) |
| `tickets/completed/` | Archived task JSON files | You (when archiving) |
| `knowledge/` | Markdown knowledge files | You (as needed) |
| `results/` | Research outputs | SubAgents |
| `.fis3.1/` | Light configuration | Optional |

---

## No Complex Setup Required

Unlike FIS 3.1, **3.2 requires no initialization**:

| Task | FIS 3.1 | FIS 3.2 |
|------|---------|---------|
| Run init script | ✅ Required | ❌ Not needed |
| Create registries | ✅ Required | ❌ Not needed |
| Set Python path | ✅ Required | ❌ Not needed |
| Create complex structure | ✅ Required | ❌ Not needed |
| Create ticket files | ✅ Via API | ✅ Direct JSON |

---

## Optional: First-Time Setup

If `fis-hub/` doesn't exist:

```bash
# Create minimal structure
mkdir -p ~/.openclaw/fis-hub/{tickets/active,tickets/completed,knowledge,results,.fis3.1}
echo '{}' > ~/.openclaw/fis-hub/.fis3.1/notifications.json

echo "✅ FIS 3.2 structure ready"
```

---

## Data Safety

### What FIS Touches

- ✅ Creates: Ticket JSON files
- ✅ Creates: Knowledge Markdown files
- ✅ Creates: Result outputs
- ❌ Never touches: Other agents' Core Files (MEMORY.md, HEARTBEAT.md)
- ❌ Never modifies: OpenClaw configuration files

### Cleanup Behavior

**Task Archiving**:
- Tickets are moved from `active/` to `completed/`
- No automatic deletion
- Manual cleanup if needed

**No Auto-Delete**:
- FIS 3.2 does not auto-delete workspaces
- You control all file lifecycle

---

## Uninstallation

To remove FIS 3.2 (skill only, preserves your data):

```bash
# Remove the skill directory only
rm -rf ~/.openclaw/workspace/skills/fis-architecture

# Your data in fis-hub/ is NOT affected
# To also remove data (WARNING: deletes your tickets/results):
# rm -rf ~/.openclaw/fis-hub/
```

**Note**: The `fis-hub/` directory contains your tickets, results, and knowledge. It is NOT removed by default. Only delete it if you explicitly want to erase all FIS data.

---

## Pre-Installation Check

- [ ] I understand FIS 3.2 is a simplified workflow system
- [ ] I understand no initialization script is needed
- [ ] I understand QMD handles content/search (not FIS)
- [ ] I understand tickets are simple JSON files

## Post-Installation Verify

```bash
# Verify structure
ls ~/.openclaw/fis-hub/tickets/

# Create test ticket
echo '{"ticket_id":"TEST","status":"active"}' > \
  ~/.openclaw/fis-hub/tickets/active/TEST.json

# Verify
cat ~/.openclaw/fis-hub/tickets/active/TEST.json

# Archive
mv ~/.openclaw/fis-hub/tickets/active/TEST.json \
   ~/.openclaw/fis-hub/tickets/completed/

echo "✅ FIS 3.2 working correctly"
```

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Directory not found | Create manually with `mkdir -p` |
| Permission denied | Check `~/.openclaw/` ownership |
| Badge generator fails | Install Pillow: `pip3 install Pillow qrcode` |

---

*FIS 3.2.0-lite — Simple by design 🐱⚡*

### OPENCLAW_COMPATIBILITY.md

# OpenClaw Compatibility - FIS 3.2.0-lite

> **FIS works with all OpenClaw versions supporting file operations**

---

## Current Status

| OpenClaw Version | FIS Version | Compatibility | Notes |
|-----------------|-------------|---------------|-------|
| 2026.2.15+ | 3.2.0-lite | ✅ Fully Compatible | Simplified architecture |
| 2026.2.15 | 3.1.3 | ✅ Compatible | Legacy |
| 2026.2.12 | 3.0.x | ⚠️ Deprecated | Upgrade recommended |

---

## What's New in 3.2.0

### Simplified Architecture

**FIS 3.2** removes components that overlapped with QMD:

| Feature | FIS 3.1 | FIS 3.2 | Handler |
|---------|---------|---------|---------|
| Task Management | Python API | **JSON files** | FIS |
| Memory/Search | memory_manager.py | **QMD** | QMD |
| Skill Discovery | skill_registry.py | **SKILL.md + QMD** | QMD |
| Knowledge Graph | experimental/kg/ | **QMD** | QMD |
| Badge Generation | ✅ Python | ✅ Python | FIS |

### Benefits

- ✅ **No Python setup required** for core functionality
- ✅ **File-first** — tickets are simple JSON
- ✅ **QMD integration** — semantic search built-in
- ✅ **Git-friendly** — all files are text

---

## Compatibility with OpenClaw Features

### 1. Nested SubAgents (2026.2.15+)

**Status:** ✅ Compatible

FIS 3.2 ticket system works with OpenClaw's native nesting:

```json
{
  "ticket_id": "TASK_PARENT",
  "child_tickets": ["TASK_CHILD_1", "TASK_CHILD_2"]
}
```

### 2. Sessions Spawn (Native)

**Status:** ✅ Recommended over FIS subagents

For new projects, consider OpenClaw's native `sessions_spawn`:

```python
# OpenClaw native
sessions_spawn(
    task="Research task",
    agentId="researcher"
)
```

FIS tickets can track these native spawns:

```json
{
  "ticket_id": "TASK_001",
  "openclaw_session": "sess_abc123",
  "status": "active"
}
```

### 3. Memory Search (QMD)

**Status:** ✅ Primary content retrieval

Use OpenClaw's memory search instead of custom registries:

```
# Native OpenClaw
Search my memory for GPR signal processing info...

# Or via QMD
mcporter call 'exa.web_search_exa(query: "GPR signal", numResults: 5)'
```

---

## Migration from FIS 3.1

If using FIS 3.1 components:

| Old Component | New Approach |
|--------------|--------------|
| `memory_manager.py` | Use QMD / OpenClaw memory search |
| `skill_registry.py` | Use SKILL.md + QMD |
| `deadlock_detector.py` | Set `timeout_minutes` in tickets |
| `subagent_lifecycle.py` (3.1) | **JSON tickets directly** |

---

## Recommended Setup

### For New Projects

```bash
# 1. Create minimal structure
mkdir -p ~/.openclaw/my-project/{tickets/active,tickets/completed,knowledge}

# 2. Create tickets as JSON files
# 3. Use QMD for content/search
# 4. Use OpenClaw native sessions_spawn for subagents
```

### For Existing FIS 3.1 Projects

1. Keep existing tickets (format unchanged)
2. Migrate to QMD for queries
3. Archive old Python components
4. Continue using badge generator if desired

---

## Version Matrix

| FIS Version | OpenClaw Min | Status |
|-------------|--------------|--------|
| 3.2.0-lite | 2026.2.15 | ✅ Current |
| 3.1.3 | 2026.2.15 | ⚠️ Legacy |
| 3.0.x | 2026.2.12 | ❌ Deprecated |

---

## Future Roadmap

### 3.2.x (Planned)
- [ ] Discord interactive badges
- [ ] Enhanced ticket templates
- [ ] Native session tracking

### 3.3.0 (Future)
- [ ] Web UI for ticket management
- [ ] Real-time collaboration
- [ ] Integration with OpenClaw dashboard

---

*FIS 3.2.0-lite — Evolving with OpenClaw 🐱⚡*

### POST_INSTALL.md

# Post-Installation Setup

> **FIS 3.2 is ready to use immediately — no complex setup required!**

---

## What's Different in 3.2?

**FIS 3.2 requires no initialization.**

Unlike FIS 3.1 which needed:
- ❌ Initialization scripts
- ❌ Registry files
- ❌ Python path setup
- ❌ Complex directory structures

FIS 3.2 only needs:
- ✅ Ticket files (create as needed)
- ✅ Knowledge files (drop into `knowledge/`)

---

## Quick Verification

Check if your shared hub exists:

```bash
ls ~/.openclaw/fis-hub/tickets/
# Should show: active/  completed/
```

If not, create the minimal structure:

```bash
mkdir -p ~/.openclaw/fis-hub/{tickets/active,tickets/completed,knowledge,results,.fis3.1}
echo '{}' > ~/.openclaw/fis-hub/.fis3.1/notifications.json
```

---

## Your First Ticket

```bash
# Create a task ticket
cat > ~/.openclaw/fis-hub/tickets/active/TASK_FIRST.json << 'EOF'
{
  "ticket_id": "TASK_FIRST",
  "agent_id": "worker-001",
  "parent": "cybermao",
  "role": "worker",
  "task": "My first FIS task",
  "status": "active",
  "created_at": "2026-02-19T21:00:00",
  "timeout_minutes": 60
}
EOF

# View it
cat ~/.openclaw/fis-hub/tickets/active/TASK_FIRST.json

# Complete and archive
mv ~/.openclaw/fis-hub/tickets/active/TASK_FIRST.json \
   ~/.openclaw/fis-hub/tickets/completed/
```

✅ **That's it!** No Python imports, no registries, no setup.

---

## Optional: Generate Badge

For visual identity:

```bash
cd ~/.openclaw/workspace/skills/fis-architecture/lib
python3 badge_generator_v7.py
# Follow prompts
```

---

## What About Content/Knowledge?

Use **QMD** — it's already integrated with OpenClaw:

```bash
# Search for knowledge
mcporter call 'exa.web_search_exa(query: "your topic", numResults: 5)'

# Or add knowledge
echo "# My Knowledge" > ~/.openclaw/fis-hub/knowledge/my-notes.md
# QMD will index it automatically
```

---

## No Configuration Needed

| Feature | FIS 3.1 | FIS 3.2 |
|---------|---------|---------|
| Setup | `python3 init_fis31.py` | None |
| Registry files | Required | Not needed |
| Python imports | Required | Optional |
| Skill discovery | Custom registry | QMD |
| Memory queries | Custom manager | QMD |

---

## Next Steps

- Read [AGENT_GUIDE.md](./AGENT_GUIDE.md) — When to use SubAgents
- Read [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) — Command cheat sheet
- Create your first real ticket

---

*FIS 3.2.0-lite — Ready when you are 🐱⚡*

### PUBLISH_GUIDE.md

# Publish Guide - FIS 3.2.0-lite

> **Publishing FIS to GitHub and ClawHub**

---

## Current Status

| Item | Status |
|------|--------|
| Git repository | ✅ Initialized |
| GitHub remote | ✅ Connected (MuseLinn/fis-architecture) |
| Files updated | ✅ FIS 3.2 documentation |
| Legacy components | ✅ Removed from release (preserved in GitHub history) |

---

## File Manifest

```
fis-architecture/
├── .gitignore              # Git ignore rules
├── skill.json              # Skill metadata
├── README.md               # Project homepage
├── SKILL.md                # Full documentation (⭐ updated to 3.2)
├── QUICK_REFERENCE.md      # Quick command reference (⭐ updated)
├── AGENT_GUIDE.md          # Agent usage guide (⭐ updated)
├── CONFIGURATION.md        # Configuration guide (⭐ updated)
├── POST_INSTALL.md         # Post-install setup (⭐ updated)
├── INSTALL_CHECKLIST.md    # Installation checklist (⭐ updated)
├── OPENCLAW_COMPATIBILITY.md # Compatibility notes (⭐ updated)
├── PUBLISH_GUIDE.md        # This file
├── REVIEW.md               # Review notes
├── package.json            # ClawHub metadata
├── lib/                    # Tools
│   ├── badge_generator_v7.py      # ✅ Badge generation (current)
│   ├── badge_generator_ascii.py   # ✅ ASCII badge gen
│   ├── fis_lifecycle.py           # ✅ Lifecycle helpers
│   ├── fis_subagent_tool.py       # ✅ CLI helper
│   ├── fis_config.py              # ✅ Config utilities
│   └── multi_worker_demo.py       # ✅ Demo script
├── archive/                # Empty (legacy 3.1 in GitHub history only)
└── examples/               # Usage examples
    └── generate_badges.py  # ✅ Badge generation demo
```

---

## Pre-Release Checklist

- [ ] All documentation updated to 3.2
- [ ] Legacy components removed from release (preserved in GitHub history)
- [ ] Version numbers updated in:
  - `skill.json`
  - `package.json`
  - All documentation headers
- [ ] Git status clean (no uncommitted changes)
- [ ] Test badge generation works

---

## Release Steps

### 1. Update Version Numbers

```bash
# Edit skill.json
{
  "name": "fis-architecture",
  "version": "3.2.0-lite",
  ...
}

# Edit package.json
{
  "version": "3.2.0-lite",
  ...
}
```

### 2. Commit Changes

```bash
cd ~/.openclaw/workspace/skills/fis-architecture

git add -A
git commit -m "feat: FIS 3.2.0-lite release

Major changes:
- Simplified architecture: FIS manages workflow, QMD manages content
- Removed overlapping components (memory_manager, skill_registry, etc.)
- Updated all documentation to 3.2
- Archived deprecated files
- Pure file-based ticket system (no Python setup required)

Breaking changes from 3.1:
- memory_manager.py → Use QMD
- skill_registry.py → Use SKILL.md + QMD
- deadlock_detector.py → Use conventions
- fis_lifecycle.py → Use JSON tickets directly"
```

### 3. Push to GitHub

```bash
# Ensure on main branch
git branch -M main

# Push commits
git push origin main

# Create release tag
git tag -a v3.2.0-lite -m "FIS 3.2.0-lite - Simplified Architecture

Core principle: FIS manages workflow, QMD manages content

Features:
- Pure file-based ticket system
- QMD integration for content/search
- Streamlined component set
- Updated documentation"

git push origin v3.2.0-lite
```

### 4. Create GitHub Release

1. Go to: https://github.com/MuseLinn/fis-architecture/releases
2. Click "Create a new release"
3. Choose tag: `v3.2.0-lite`
4. Title: "FIS 3.2.0-lite — Simplified Architecture"
5. Description:
```markdown
## FIS 3.2.0-lite

**Core Principle: FIS manages workflow, QMD manages content**

### What's New
- Simplified file-based ticket system (JSON)
- QMD integration replaces custom registries
- Removed overlapping components
- Updated documentation

### Breaking Changes from 3.1
| Component | Replacement |
|-----------|-------------|
| memory_manager.py | QMD semantic search |
| skill_registry.py | SKILL.md + QMD |
| deadlock_detector.py | Simple conventions |
| fis_lifecycle.py | JSON tickets |

### Migration
Legacy FIS 3.1 components are preserved in GitHub repo history for reference.

### Quick Start
```bash
mkdir -p tickets/active tickets/completed knowledge
echo '{"ticket_id":"TEST","status":"active"}' > tickets/active/test.json
```
```

### 5. Publish to ClawHub

```bash
# Using clawhub CLI
clawhub publish \
  --name fis-architecture \
  --version 3.2.0-lite \
  --description "FIS 3.2 Lite - Simplified multi-agent workflow framework" \
  --tags "multi-agent,workflow,tickets,qmd" \
  --github https://github.com/MuseLinn/fis-architecture
```

Or manually:
1. Visit https://clawhub.com
2. Click "Publish Skill"
3. Fill in:
   - Name: `fis-architecture`
   - Version: `3.2.0-lite`
   - Description: `Federal Intelligence System 3.2 Lite`
   - GitHub: `https://github.com/MuseLinn/fis-architecture`

---

## Post-Release Verification

```bash
# 1. Verify GitHub release
curl -s https://api.github.com/repos/MuseLinn/fis-architecture/releases/latest | grep tag_name

# 2. Test install (if published to ClawHub)
clawhub install fis-architecture --version 3.2.0-lite

# 3. Verify badge generation still works
cd ~/.openclaw/workspace/skills/fis-architecture/lib
python3 badge_generator_v7.py
```

---

## Version History

| Version | Date | Notes |
|---------|------|-------|
| 3.2.0-lite | 2026-02-19 | Simplified architecture |
| 3.1.3 | 2026-02-18 | Generalized release |
| 3.1.0 | 2026-02-17 | Initial Lite release |

---

*Ready to publish 🚀*

### QUICK_REFERENCE.md

# FIS 3.2.0-lite - Quick Reference

## Quick Commands

### Create Task Ticket
```bash
# Manual JSON file
cat > ~/.openclaw/fis-hub/tickets/active/TASK_001.json << 'EOF'
{
  "ticket_id": "TASK_001",
  "agent_id": "worker-001",
  "parent": "cybermao",
  "role": "worker",
  "task": "Task description",
  "status": "active",
  "created_at": "2026-02-19T21:00:00",
  "timeout_minutes": 60
}
EOF
```

### Generate Badge
```bash
cd ~/.openclaw/workspace/skills/fis-architecture/lib
python3 badge_generator_v7.py
# Output: ~/.openclaw/output/badges/
```

### Archive Completed Task
```bash
mv ~/.openclaw/fis-hub/tickets/active/TASK_001.json \
   ~/.openclaw/fis-hub/tickets/completed/
```

### Search Knowledge (QMD)
```bash
# Semantic search
mcporter call 'exa.web_search_exa(query: "GPR signal processing", numResults: 5)'

# Search skills
mcporter call 'exa.web_search_exa(query: "SKILL.md image processing", numResults: 5)'
```

---

## Directory Structure

```
fis-hub/
├── tickets/
│   ├── active/          # Active task tickets
│   └── completed/       # Archived tickets
├── knowledge/           # Shared knowledge (QMD-indexed)
├── results/             # Research outputs
└── .fis3.1/
    └── notifications.json
```

---

## Ticket Format

```json
{
  "ticket_id": "TASK_CYBERMAO_20260219_001",
  "agent_id": "worker-001",
  "parent": "cybermao",
  "role": "worker|reviewer|researcher|formatter",
  "task": "Task description",
  "status": "active|completed|timeout",
  "created_at": "2026-02-19T21:00:00",
  "completed_at": null,
  "timeout_minutes": 60,
  "resources": ["file_read", "web_search"],
  "output_dir": "results/TASK_001/"
}
```

---

## Roles

| Role | Purpose |
|------|---------|
| **worker** | Execute tasks, produce outputs |
| **reviewer** | Quality check, verify outputs |
| **researcher** | Investigate, analyze options |
| **formatter** | Format, convert, cleanup |

---

## Workflow Patterns

### Worker → Reviewer
```
1. Create worker ticket
2. Worker executes → completes
3. Create reviewer ticket
4. Reviewer verifies → completes
5. Archive both
```

### Parallel Workers
```
1. Create N worker tickets (sharded tasks)
2. All workers execute in parallel
3. Wait for all to complete
4. Aggregate results
5. Archive all
```

---

## When to Delegate

**Delegate (SubAgent)**:
- Multiple specialist roles needed
- Duration > 10 minutes
- High failure impact
- Batch processing

**Direct Handling**:
- Quick Q&A (< 5 min)
- Simple explanation
- One-step operations

---

## Design Principles

1. **FIS = Workflow, QMD = Content**
2. **File-first**: JSON + Markdown only
3. **Zero pollution**: Don't touch others' Core Files
4. **Quality over quantity**: Minimal components

---

*FIS 3.2.0-lite 🐱⚡*

### README.md

# FIS (Federal Intelligence System) Architecture

> **Version**: 3.2.0-lite  
> **License**: MIT  
> **Repository**: https://github.com/MuseLinn/fis-architecture

**FIS manages workflow, QMD manages content.**

A lightweight, file-based multi-agent collaboration framework for OpenClaw environments.

---

## What is FIS?

FIS provides **workflow orchestration** for AI agent collaboration:

- **Ticket System**: JSON-based task tracking
- **Visual Identity**: Badge generator for subagents
- **QMD Integration**: Semantic search for knowledge discovery

**FIS 3.2 is a radical simplification** — we removed components that overlapped with QMD's semantic search, keeping only what FIS uniquely provides.

---

## Core Principle

```
┌─────────────┐     ┌─────────────┐
│  FIS        │     │  QMD        │
│  Workflow   │  +  │  Content    │
│  Management │     │  Discovery  │
└─────────────┘     └─────────────┘
      ↓                    ↓
  tickets/            knowledge/
  (JSON files)        (Markdown)
```

- **FIS**: Manages task lifecycle (create → execute → archive)
- **QMD**: Provides semantic search across all content

---

## Quick Start

### 1. Create a Task Ticket

```bash
cat > ~/.openclaw/fis-hub/tickets/active/TASK_001.json << 'EOF'
{
  "ticket_id": "TASK_001",
  "agent_id": "worker-001",
  "parent": "cybermao",
  "role": "worker",
  "task": "Analyze signal patterns",
  "status": "active",
  "created_at": "2026-02-19T21:00:00",
  "timeout_minutes": 60
}
EOF
```

### 2. Generate Badge

```bash
cd ~/.openclaw/workspace/skills/fis-architecture/lib
python3 badge_generator_v7.py
```

### 3. Archive When Done

```bash
mv ~/.openclaw/fis-hub/tickets/active/TASK_001.json \
   ~/.openclaw/fis-hub/tickets/completed/
```

---

## Directory Structure

```
fis-hub/                    # Your shared hub
├── tickets/                         # Task workflow
│   ├── active/                      # Active tasks (JSON)
│   └── completed/                   # Archived tasks
├── knowledge/                       # Shared knowledge (QMD-indexed)
│   ├── fis/                         # FIS documentation
│   └── your-domain/                 # Your domain knowledge
├── results/                         # Research outputs
└── .fis3.1/                         # Light configuration
    └── notifications.json
```

---

## Simplified from 3.1

| Component | FIS 3.1 | FIS 3.2 |
|-----------|---------|---------|
| Task Management | Python classes | **JSON files** |
| Memory/Retrieval | memory_manager.py | **QMD** |
| Skill Discovery | skill_registry.py | **SKILL.md + QMD** |
| Knowledge Graph | experimental/kg/ | **QMD** |
| Deadlock Detection | deadlock_detector.py | **Conventions** |

**Why?** QMD already provides semantic search. No need for duplication.

---

## When to Use SubAgents

**Use SubAgent when**:
- Multiple specialist roles needed
- Duration > 10 minutes
- High failure impact
- Batch processing

**Handle directly when**:
- Quick Q&A (< 5 minutes)
- Simple explanation
- One-step operations

See [AGENT_GUIDE.md](./AGENT_GUIDE.md) for decision tree.

---

## Documentation

- [SKILL.md](./SKILL.md) — Full skill documentation
- [AGENT_GUIDE.md](./AGENT_GUIDE.md) — When to use SubAgents
- [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) — Command cheat sheet
- [PUBLISH_GUIDE.md](./PUBLISH_GUIDE.md) — Publishing to ClawHub

---

## Design Principles

1. **FIS Manages Workflow, QMD Manages Content**
2. **File-First Architecture** — No services, just files
3. **Zero Core File Pollution** — Extensions isolated to `.fis3.1/`
4. **Quality over Quantity** — Minimal, focused components

---

## Changelog

### 3.2.0-lite (2026-02-19)
- Simplified architecture
- Removed overlapping QMD components
- Kept: Ticket system, badge generator

### 3.1.3 (2026-02-18)
- Generalized for public release
- GitHub repository created

### 3.1 Lite (2026-02-17)
- Initial deployment
- Shared memory, skill registry, deadlock detection
- SubAgent lifecycle + badge system

---

## License

MIT License — See [LICENSE](./LICENSE) for details.

---

*FIS 3.2.0-lite — Minimal workflow, maximal clarity*  
*Created by CyberMao 🐱⚡*

### REVIEW.md

# FIS 3.1 Lite Skill Review

> 安装后 Agent 会根据指引先按照分形 FIS 架构进行路径和文件配置  
> 回顾：当前 skill 是否完善可靠安全？

---

## 1. 分形结构配置 (FRACTAL STRUCTURE)

### 设计原则
每个 Agent 工作区是完整缩放的系统副本：

```
~/.openclaw/
├── workspace/                    # Agent 核心
│   ├── [9 Core Files]
│   └── .fis3.1/                 # ⭐ FIS 扩展 (分形)
│       ├── local_cache/
│       └── skill_manifest.json
│
├── workspace-radar/              # 专家 Agent
│   └── .fis3.1/                 # 同样的分形结构
│
└── fis-hub/.fis3.1/    # 共享中心
    ├── memories/                # 分层共享记忆
    └── skills/                  # 技能注册表
```

### 配置流程

| 步骤 | 脚本 | 说明 |
|------|------|------|
| 1 | `init_fis31.py` | 创建共享中心 + Agent 分形扩展 |
| 2 | `setup_agent_extension.py` | 为单个 Agent 创建 .fis3.1/ |
| 3 | `subagent_pipeline.py` | 演示 SubAgent 使用 |

### 当前状态
- ✅ 共享中心自动创建
- ✅ Agent 分形扩展支持批量/单个创建
- ✅ 自动检测 workspace 是否存在

---

## 2. 完善度检查 (COMPLETENESS)

### 必需文件
| 文件 | 状态 | 说明 |
|------|------|------|
| skill.json | ✅ | 元数据 + forAgents 提示 |
| README.md | ✅ | 项目主页 + 快速开始 |
| SKILL.md | ✅ | 完整架构文档 |
| AGENT_GUIDE.md | ✅ | Agent 使用决策指南 |
| INSTALL_CHECKLIST.md | ✅ | 安装前检查清单 |

### 核心库
| 模块 | 状态 | 功能 |
|------|------|------|
| fis_lifecycle.py | ✅ | 生命周期 + 自动清理 + 超时检测 |
| badge_generator_v7.py | ✅ | 工卡图片生成 |
| fis_subagent_tool.py | ✅ | CLI 工具辅助 |

> **Note**: FIS 3.2 已移除 memory_manager.py, skill_registry.py, deadlock_detector.py (改用 QMD)

### 示例
| 示例 | 状态 | 说明 |
|------|------|------|
| examples/generate_badges.py | ✅ | 工卡生成演示 |
| lib/multi_worker_demo.py | ✅ | 多 Worker 流水线演示 |

**完善度: 95%** ⭐⭐⭐⭐⭐

---

## 3. 可靠性检查 (RELIABILITY)

### 错误处理
- ✅ try/except 块: 10 处
- ✅ 文件操作前检查 exists()
- ✅ JSON 解析错误处理
- ✅ 路径验证

### 超时与清理
- ✅ `check_expired()` 自动超时检测
- ✅ `terminate()` 自动清理文件夹
- ✅ `cleanup_all_terminated()` 批量清理
- ✅ Registry 保留用于审计

### 状态管理
- ✅ SubAgent 状态机 (PENDING → ACTIVE → TERMINATED)
- ✅ 心跳记录
- ✅ 截止时间跟踪
- ✅ 终止原因记录

**可靠性: 90%** ⭐⭐⭐⭐

**待改进**:
- [ ] 添加更多边界情况测试
- [ ] 添加日志记录系统
- [ ] 添加恢复机制 (crash 后恢复)

---

## 4. 安全性检查 (SAFETY)

### 安装前告知 (应知必知义务)
- ✅ INSTALL_CHECKLIST.md 列出所有文件夹改动
- ✅ 警告自动清理行为
- ✅ 数据安全说明 (Core Files 保护)
- ✅ 完整卸载步骤

### Agent 使用指导
- ✅ AGENT_GUIDE.md 决策树
- ✅ 场景对照表 (用/不用)
- ✅ 反模式警告 (11 处)
- ✅ 快速检查清单

### 权限控制
- ✅ SubAgent 禁止修改其他 Agent Core Files
- ✅ SubAgent 禁止直接调用其他 Agent
- ✅ SubAgent 禁止创建子代理
- ✅ 只读访问 Shared Hub

### 清理安全
- ✅ 只删除 workspace-subagent_*/ 文件夹
- ✅ 保留 registry 记录
- ✅ 不触碰其他 Agent 工作区

**安全性: 95%** ⭐⭐⭐⭐⭐

---

## 5. Agent 决策支持

### 什么时候用 SubAgent？(AGENT_GUIDE)

```
用户请求
    ↓
需要多角色协作? ──是──→ ✅ 用 SubAgent
    ↓否
耗时>30分钟? ────是──→ ✅ 考虑用
    ↓否
失败影响大? ────是──→ ✅ 考虑用
    ↓否
              ──否──→ ❌ 直接处理
```

### 简单任务 (直接处理)
- 查天气
- 写简单脚本
- 读文件总结

### 复杂任务 (用 SubAgent)
- 算法实现 + 验证
- UI 设计
- 大规模数据处理

---

## 6. 总结

| 维度 | 评分 | 状态 |
|------|------|------|
| 分形结构 | ⭐⭐⭐⭐⭐ | 完整实现 |
| 完善度 | ⭐⭐⭐⭐⭐ | 文档齐全 |
| 可靠性 | ⭐⭐⭐⭐ | 良好，可加强测试 |
| 安全性 | ⭐⭐⭐⭐⭐ | 告知义务完善 |
| 易用性 | ⭐⭐⭐⭐⭐ | 决策树清晰 |

**总体评价: 优质 Skill，可发布到 ClawHub**

### 发布前最后检查
- [x] Git repo 已创建
- [x] 所有文件已跟踪
- [x] skill.json 元数据完整
- [x] AGENT_GUIDE 已链接
- [x] 初始化脚本测试通过

### 版本
**v3.1.2** - 分形架构 + 自动清理 + Agent 决策指南

---

*Review completed by CyberMao 🐱⚡*

### SECURITY.md

# Security Considerations - FIS Architecture

> **Version**: 3.2.7  
> **Last Updated**: 2026-02-20

## Overview

FIS (Federal Intelligence System) is a file-based multi-agent workflow framework. This document outlines security considerations when using this skill.

## 🔒 Subprocess Usage

The following Python helper scripts in `lib/` use `subprocess`:

| Script | Subprocess Call | Purpose | Risk Level |
|--------|-----------------|---------|------------|
| `badge_generator_v7.py` | `openclaw --version` | Get version for badge display | 🟢 Low |
| `badge_generator_v7.py` | `python -c <script>` | Generate badge image | 🟢 Low |
| `fis_lifecycle.py` | `python -c <script>` | Generate badge via CLI | 🟢 Low |
| `fis_lifecycle.py` | `openclaw message send` | Send badge to WhatsApp | 🟢 Low |
| `fis_subagent_tool.py` | `python -c <script>` | Generate badge | 🟢 Low |
| `multi_worker_demo.py` | `openclaw message send` | Demo notification | 🟢 Low |

**All subprocess calls**:
- Only execute `openclaw` CLI or `python` interpreter
- Do not download or execute remote code
- Use fixed timeouts (5-30 seconds)
- Capture output, don't shell-out to user input

## 🎫 Ticket Resource Permissions

Tickets can include a `resources` field granting permissions:

```json
{
  "resources": ["file_read", "file_write", "code_execute", "web_search"]
}
```

**⚠️ Security Warning**: 
- `code_execute` allows arbitrary code execution
- `file_write` allows modifying files in allowed directories
- Only grant these to trusted ticket creators
- Review all automated actions before execution

**Best Practice**: Start with minimal permissions (`["file_read"]`), escalate only when necessary.

## 📁 Filesystem Access

### Write Locations
- `~/.openclaw/fis-hub/tickets/active/` - Active tickets
- `~/.openclaw/fis-hub/tickets/completed/` - Completed tickets
- `~/.openclaw/fis-hub/knowledge/` - Shared knowledge
- `~/.openclaw/fis-hub/results/` - Research outputs
- `~/.openclaw/output/badges/` - Generated badge images

### Never Accesses
- Other agents' `MEMORY.md` or `HEARTBEAT.md`
- System directories outside `~/.openclaw/`
- SSH keys, credentials, or sensitive configs

## 🔧 External Dependencies

### Required CLI
- `mcporter` - OpenClaw QMD search CLI
  - Used for: Semantic search across knowledge base
  - Install: Included with OpenClaw

### Optional Python Dependencies
- `Pillow>=9.0.0` - Image generation for badges
- `qrcode>=7.0` - QR code generation

**Note**: Core FIS functionality (ticket files) works without these dependencies.

## 🛡️ Sandboxing Recommendations

Before running Python helpers:

1. **Review the code**:
   ```bash
   cat ~/.openclaw/workspace/skills/fis-architecture/lib/*.py
   ```

2. **Test in isolated environment**:
   ```bash
   # Create test hub
   export FIS_SHARED_HUB=/tmp/test-fis-hub
   mkdir -p $FIS_SHARED_HUB/tickets/{active,completed}
   ```

3. **Verify no network calls**:
   ```bash
   grep -r "requests\|urllib\|http" lib/
   # Should only find "openclaw" CLI calls
   ```

## 🔍 Audit Checklist

Before granting `code_execute` or `file_write` permissions:

- [ ] Review ticket creator trustworthiness
- [ ] Verify task description legitimacy
- [ ] Check output directory is appropriate
- [ ] Confirm no sensitive files in target path
- [ ] Test in isolated environment first

## 🚨 Reporting Issues

If you discover security issues:
1. Check GitHub Issues: https://github.com/MuseLinn/fis-architecture/issues
2. Review code: All Python files are human-readable
3. Enable OpenClaw's execution approval: `channels.discord.execApprovals.enabled: true`

## ✅ Security Guarantees

What FIS **guarantees**:
- ✅ No auto-download of remote code
- ✅ No modification of other skills' files
- ✅ No access to system credentials
- ✅ All file paths are under `~/.openclaw/`

What FIS **cannot** guarantee:
- ❌ Safety of tickets with `code_execute` from untrusted sources
- ❌ Protection against malicious ticket creators
- ❌ Automatic sandboxing of executed code

---

*Use responsibly. When in doubt, review before running.*

### examples/README.md

# FIS 3.2 Examples

> **Updated for FIS 3.2.0-lite**

---

## Available Examples

### generate_badges.py
Generate visual badge images for subagents.

```bash
cd ~/.openclaw/workspace/skills/fis-architecture/lib
python3 badge_generator_v7.py
```

---

## Legacy Examples (FIS 3.1)

The following examples have been moved to `../archive/deprecated/`:

| Example | Status | Replacement |
|---------|--------|-------------|
| `init_fis31.py` | ❌ Deprecated | Manual directory creation |
| `setup_agent_extension.py` | ❌ Deprecated | Not needed in 3.2 |
| `subagent_pipeline.py` | ❌ Deprecated | Native `sessions_spawn` |

---

## Quick Snippets

### Create a Ticket

```bash
cat > tickets/active/TASK_001.json << 'EOF'
{
  "ticket_id": "TASK_001",
  "agent_id": "worker-001",
  "parent": "cybermao",
  "role": "worker",
  "task": "Analyze GPR signal patterns",
  "status": "active",
  "created_at": "2026-02-19T21:00:00",
  "timeout_minutes": 60
}
EOF
```

### Archive Completed Ticket

```bash
mv tickets/active/TASK_001.json tickets/completed/
```

### Search Knowledge (QMD)

```bash
mcporter call 'exa.web_search_exa(query: "GPR signal processing", numResults: 5)'
```

---

*FIS 3.2.0-lite — Minimal examples for minimal architecture*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "muselinn",
  "slug": "fis-architecture",
  "displayName": "FIS Architecture",
  "latest": {
    "version": "3.2.11",
    "publishedAt": 1771960287881,
    "commit": "https://github.com/openclaw/skills/commit/3cc1a38d25983366738cc7f68c475f47bb31b0f3"
  },
  "history": [
    {
      "version": "3.2.7",
      "publishedAt": 1771530949120,
      "commit": "https://github.com/openclaw/skills/commit/1990e9dadf59a729e5930d539764fbf2bb824a07"
    },
    {
      "version": "3.2.4-lite",
      "publishedAt": 1771525144171,
      "commit": "https://github.com/openclaw/skills/commit/11ee1963b79393279ab6a625385baa3d9c4c3297"
    },
    {
      "version": "3.1.3",
      "publishedAt": 1771406506332,
      "commit": "https://github.com/openclaw/skills/commit/5a23402d572dd20f3c8e41a60e8c7eb87d889f5f"
    }
  ]
}
```

### examples/demo.py

```python
#!/usr/bin/env python3
"""
FIS Badge Generator Demo - 工卡图片生成示例
适用于即时通讯等不支持复杂排版的 Channel
"""

import sys
from pathlib import Path
from datetime import datetime

# 添加 lib 目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent / "lib"))

from badge_generator import BadgeGenerator, generate_badge_with_task, generate_multi_badge


def main():
    print("🎫 FIS Badge Generator Demo")
    print("=" * 50)
    
    # 场景1: 生成单张工卡
    print("\n📋 场景1: 生成单个 Worker 工卡")
    print("-" * 40)
    
    badge_path = generate_badge_with_task(
        agent_name="Worker-001",
        role="WORKER",
        task_desc="实现核心算法模块",
        task_requirements=[
            "1. 设计算法架构",
            "2. 实现核心功能",
            "3. 编写单元测试",
        ]
    )
    print(f"✅ 工卡已生成: {badge_path}")
    
    # 场景2: 批量生成多张工卡
    print("\n📋 场景2: 批量生成多张工卡（2x2 网格）")
    print("-" * 40)
    
    cards_data = [
        {
            'agent_name': 'Worker-001',
            'role': 'worker',
            'task_desc': '实现核心算法模块',
            'task_requirements': ['设计架构', '实现功能', '编写测试']
        },
        {
            'agent_name': 'Reviewer-001',
            'role': 'reviewer',
            'task_desc': '审查算法实现',
            'task_requirements': ['代码审查', '性能评估', '提出改进建议']
        },
        {
            'agent_name': 'Researcher-001',
            'role': 'researcher',
            'task_desc': '调研相关技术文献',
            'task_requirements': ['文献检索', '技术对比', '撰写报告']
        },
    ]
    
    multi_path = generate_multi_badge(cards_data, "team_badges.png")
    print(f"✅ 批量工卡已生成: {multi_path}")
    print(f"   包含: Worker + Reviewer + Researcher (3合1)")
    
    # 场景3: 直接使用 BadgeGenerator 类
    print("\n📋 场景3: 使用 BadgeGenerator 类自定义工卡")
    print("-" * 40)
    
    generator = BadgeGenerator()
    
    agent_data = {
        'name': 'Custom-Agent-001',
        'id': f'AGENT-{datetime.now().year}-{datetime.now().strftime("%m%d%H%M")}',
        'role': 'WORKER',
        'task_id': f'#TASK-{datetime.now().strftime("%m%d")}',
        'soul': '"Execute with precision"',
        'responsibilities': [
            "Complete assigned tasks",
            "Report progress promptly",
            "Follow best practices",
        ],
        'output_formats': 'MARKDOWN | JSON | TXT',
        'task_requirements': [
            "1. Analyze requirements",
            "2. Implement solution",
            "3. Document changes",
        ],
        'status': 'ACTIVE',
    }
    
    custom_path = generator.create_badge(agent_data, output_path="custom_badge.png")
    print(f"✅ 自定义工卡已生成: {custom_path}")
    
    # 输出使用建议
    print("\n" + "=" * 50)
    print("💡 使用建议")
    print("=" * 50)
    print("""
在即时通讯工具发送工卡:

1. 单张工卡:
   from badge_generator import generate_badge_with_task
   path = generate_badge_with_task(name, role, task, requirements)
   # 发送生成的图片路径

2. 批量工卡:
   from badge_generator import generate_multi_badge
   path = generate_multi_badge([card1, card2, card3], "team.png")
   # 发送生成的拼接图片

3. 自定义工卡:
   from badge_generator import BadgeGenerator
   generator = BadgeGenerator()
   path = generator.create_badge(agent_data_dict)

图片保存位置: ~/.openclaw/output/badges/
""")


if __name__ == "__main__":
    main()
```

### examples/generate_badges.py

```python
#!/usr/bin/env python3
"""
FIS 3.1 Lite - 工卡图片生成示例
适用于 WhatsApp/Feishu 等不支持复杂排版的 Channel
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "lib"))

from subagent_lifecycle import SubAgentLifecycleManager, SubAgentRole

def main():
    print("🎫 FIS 3.1 Lite - 工卡图片生成")
    print("=" * 50)
    
    manager = SubAgentLifecycleManager("cybermao")
    
    # 场景1: 创建并生成单张工卡
    print("\n📋 场景1: 创建 Worker 并生成工卡图片")
    print("-" * 40)
    
    worker = manager.spawn(
        name="小毛-Worker-001",
        role=SubAgentRole.WORKER,
        task_description="实现 PTVF 滤波算法",
        timeout_minutes=120
    )
    manager.activate(worker['employee_id'])
    
    # 生成工卡图片
    image_path = manager.generate_badge_image(worker['employee_id'])
    print(f"✅ 工号: {worker['employee_id']}")
    print(f"✅ 工卡图片: {image_path}")
    
    # 场景2: 批量生成多张工卡（平铺布局）
    print("\n📋 场景2: 批量生成工卡图片（避免消息轰炸）")
    print("-" * 40)
    
    # 创建更多子代理
    reviewer = manager.spawn(
        name="老毛-Reviewer-001",
        role=SubAgentRole.REVIEWER,
        task_description="审查 PTVF 实现",
        timeout_minutes=60
    )
    manager.activate(reviewer['employee_id'])
    
    researcher = manager.spawn(
        name="研毛-Researcher-001",
        role=SubAgentRole.RESEARCHER,
        task_description="调研最新滤波算法文献",
        timeout_minutes=90
    )
    manager.activate(researcher['employee_id'])
    
    # 批量生成 - 3张工卡平铺到一张图片
    multi_path = manager.generate_multi_badge_image([
        worker['employee_id'],
        reviewer['employee_id'],
        researcher['employee_id']
    ])
    
    print(f"✅ 批量工卡图片: {multi_path}")
    print(f"   包含: Worker + Reviewer + Researcher (3合1)")
    
    # 场景3: 获取所有活跃子代理并生成总览
    print("\n📋 场景3: 生成团队总览图片")
    print("-" * 40)
    
    active = manager.list_active()
    if len(active) > 1:
        # 最多4张平铺 (2x2 网格)
        team_image = manager.generate_multi_badge_image()
        print(f"✅ 团队总览: {team_image}")
        print(f"   包含 {len(active)} 个活跃子代理")
    
    # 输出使用建议
    print("\n" + "=" * 50)
    print("💡 使用建议")
    print("=" * 50)
    print("""
在 WhatsApp/Feishu 发送工卡:

1. 单张工卡 (1对1沟通):
   image_path = manager.generate_badge_image(card_id)
   # 发送 image_path

2. 批量工卡 (群组/广播):
   multi_path = manager.generate_multi_badge_image([id1, id2, id3])
   # 发送 multi_path (避免多条消息)

3. 团队总览:
   team_path = manager.generate_multi_badge_image()
   # 发送 team_path (所有活跃代理一览)

图片位置: ~/.openclaw/output/badges/
""")

if __name__ == "__main__":
    main()
```

### lib/badge_generator.py

```python
#!/usr/bin/env python3
"""
FIS Badge Generator - 工卡图片生成器

改进内容：
- 动态获取工作区路径，避免硬编码
- 增加高度，预留更多文本空间
- 输出要求分行显示，包含具体任务要求
- 缩减宽度，优化布局
- 右侧添加倾斜像素工牌装饰
- 动态获取 OpenClaw 版本号
- 修复中文显示支持

Author: CyberMao

"""

from PIL import Image, ImageDraw, ImageFont
import random
import os
from datetime import datetime, timedelta
from pathlib import Path
# qrcode module optional - fallback to placeholder if not available
try:
    import qrcode
    HAS_QRCODE = True
except ImportError:
    HAS_QRCODE = False

class BadgeGenerator:
    """FIS Badge Generator - SubAgent Badge Image Generator"""
    
    # 优化后的尺寸
    WIDTH = 900          # 缩减宽度 (原1200)
    HEIGHT = 520         # 原始高度
    
    # 配色方案
    COLORS = {
        'primary': '#ff4d00',      # Orange
        'background': '#f5f5f0',   # Off-white paper
        'border': '#1a1a1a',       # Black
        'text': '#1a1a1a',         # Black text
        'secondary': '#666666',    # Gray
        'muted': '#999999',        # Light gray
        'divider': '#dddddd',      # Divider line
        'paper_line': '#e8e8e3',   # Paper texture
        'active': '#00c853',       # Green active
        'translucent': (26, 26, 26, 128),  # 半透明黑色
    }
    
    def __init__(self, output_dir=None):
        self.width = self.WIDTH
        self.height = self.HEIGHT
        
        # 动态获取输出目录 - 优先使用环境变量或标准路径
        if output_dir:
            self.output_dir = Path(output_dir)
        else:
            # 尝试多个可能的路径
            possible_paths = [
                Path(os.environ.get('OPENCLAW_WORKSPACE', '')) / 'output' / 'badges',
                Path.home() / '.openclaw' / 'output' / 'badges',
                Path.home() / '.openclaw' / 'workspace' / 'output' / 'badges',
                Path.cwd() / 'output' / 'badges',
            ]
            
            for path in possible_paths:
                if path.parent.exists():
                    self.output_dir = path
                    break
            else:
                # 回退到当前目录
                self.output_dir = Path.cwd() / 'badges'
        
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # 加载字体 - 支持中文
        self.fonts = self._load_fonts()
    
    def _load_fonts(self):
        """加载支持中文的字体 - 修复 .ttc 文件索引问题"""
        # 中文字体配置: (路径, index) - 对于 .ttc 文件需要正确的索引
        # uming.ttc: index 0 = AR PL UMing (Latin), index 1 = AR PL UMing TW (中文)
        # wqy-zenhei.ttc: index 0 = 文泉驿正黑 (中文), index 1 = 文泉驿等宽正黑
        chinese_font_configs = [
            ("/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc", 0),  # 优先使用文泉驿，index 0 是中文
            ("/usr/share/fonts/truetype/wqy/wqy-microhei.ttc", 0),
            ("/usr/share/fonts/truetype/arphic/uming.ttc", 1),    # index 1 是中文 (TW)
            ("/usr/share/fonts/truetype/arphic/ukai.ttc", 1),     # index 1 是中文 (TW)
            ("/usr/share/fonts/truetype/arphic-gbsn00lp/gbsn00lp.ttf", None),
            ("/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf", None),
        ]
        
        # 等宽英文字体
        mono_font_paths = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",
        ]
        
        fonts = {}
        default_font = ImageFont.load_default()
        
        # 尝试加载中文字体
        chinese_font = None
        chinese_font_index = None
        
        for path, index in chinese_font_configs:
            if os.path.exists(path):
                try:
                    # 测试字体是否可用 - ttc文件需要指定index
                    if index is not None:
                        test_font = ImageFont.truetype(path, 12, index=index)
                    else:
                        test_font = ImageFont.truetype(path, 12)
                    
                    # 测试是否能渲染中文
                    test_text = "中文测试"
                    bbox = test_font.getbbox(test_text)
                    if bbox and bbox[2] > bbox[0]:  # 宽度大于0说明能渲染
                        chinese_font = path
                        chinese_font_index = index
                        print(f"  Loaded Chinese font: {path} (index={index})")
                        break
                except Exception as e:
                    print(f"  Failed to load {path} (index={index}): {e}")
                    continue
        
        if not chinese_font:
            print("  Warning: No Chinese font found, using default")
        
        # 尝试加载等宽字体
        mono_font = None
        for path in mono_font_paths:
            if os.path.exists(path):
                try:
                    mono_font = path
                    break
                except:
                    continue
        
        # 创建字体变体
        try:
            if chinese_font:
                # 为 ttc 文件传递 index 参数
                font_kwargs = {'index': chinese_font_index} if chinese_font_index is not None else {}
                fonts['title'] = ImageFont.truetype(chinese_font, 20, **font_kwargs)
                fonts['header'] = ImageFont.truetype(chinese_font, 15, **font_kwargs)
                fonts['text'] = ImageFont.truetype(chinese_font, 13, **font_kwargs)
                fonts['small'] = ImageFont.truetype(chinese_font, 11, **font_kwargs)
            else:
                fonts['title'] = ImageFont.truetype(mono_font, 20) if mono_font else default_font
                fonts['header'] = ImageFont.truetype(mono_font, 15) if mono_font else default_font
                fonts['text'] = ImageFont.truetype(mono_font, 13) if mono_font else default_font
                fonts['small'] = ImageFont.truetype(mono_font, 11) if mono_font else default_font
            
            fonts['pixel'] = ImageFont.truetype(mono_font, 9) if mono_font else default_font
        except Exception as e:
            print(f"  Font loading error: {e}")
            fonts = {k: default_font for k in ['title', 'header', 'text', 'small', 'pixel']}
        
        return fonts
    
    def create_badge(self, agent_data, output_path=None):
        """Create optimized badge layout"""
        # 创建画布
        card = Image.new('RGB', (self.width, self.height), self.COLORS['background'])
        draw = ImageDraw.Draw(card)
        
        # 添加纸质纹理
        self._add_paper_texture(draw)
        
        # 添加边框
        self._add_border(draw)
        
        # 添加头部
        self._add_header(draw, agent_data)
        
        # 添加左侧区域（头像 + 身份信息）
        self._add_left_section(draw, agent_data)
        
        # 添加右侧区域（职责 + 详细任务要求）
        self._add_right_section(draw, agent_data)
        
        # 添加右侧垂直状态条装饰
        self._add_tilted_pixel_badge(draw, agent_data)
        
        # 添加底部（并粘贴QR码）
        self._add_footer(draw, agent_data, card)
        
        # 保存
        if output_path is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            agent_id = agent_data.get('id', 'UNKNOWN').replace('/', '-')
            output_path = self.output_dir / f"badge_{agent_id}_{timestamp}.png"
        
        card.save(output_path)
        return str(output_path)
    
    def _add_paper_texture(self, draw):
        """添加纸质纹理线条"""
        for y in range(0, self.height, 2):
            if y % 4 == 0:
                draw.line([(0, y), (self.width, y)], fill=self.COLORS['paper_line'], width=1)
    
    def _add_border(self, draw):
        """添加黑色边框"""
        draw.rectangle([3, 12, self.width - 3, self.height - 12], 
                      outline=self.COLORS['border'], width=3)
    
    def _add_header(self, draw, agent_data):
        """添加头部区域"""
        header_y = 30
        
        # Logo 和标题
        draw.text((30, header_y), "⚡", fill=self.COLORS['primary'], font=self.fonts['title'])
        draw.text((60, header_y), "Designed for OpenClaw", 
                 fill=self.COLORS['border'], font=self.fonts['header'])
        draw.text((60, header_y + 18), "FEDERAL INTELLIGENCE SYSTEM", 
                 fill=self.COLORS['secondary'], font=self.fonts['small'])
        
        # 右侧任务ID
        task_id = agent_data.get('task_id', '#UNKNOWN')
        # 计算文本宽度以便右对齐
        draw.text((self.width - 120, header_y), task_id, 
                 fill=self.COLORS['primary'], font=self.fonts['title'])
        
        # 虚线分隔线
        for x in range(30, self.width - 30, 8):
            draw.line([(x, header_y + 45), (x + 4, header_y + 45)], fill='#333333', width=1)
    
    def _add_left_section(self, draw, agent_data):
        """添加左侧区域"""
        left_x = 40
        avatar_y = 90
        
        # 头像框架（橙色方框）
        draw.rectangle([left_x - 2, avatar_y - 2, left_x + 72, avatar_y + 72],
                      outline=self.COLORS['primary'], width=4)
        
        # 随机小动物像素头像（每次生成随机，不绑定工号）
        self._draw_animal_avatar(draw, left_x, avatar_y)
        
        # 角色标签（固定宽度）
        role = agent_data.get('role', 'AGENT').upper()
        badge_y = avatar_y + 85
        badge_width = 100
        draw.rectangle([left_x, badge_y, left_x + badge_width, badge_y + 22],
                      fill=self.COLORS['border'], outline=self.COLORS['primary'], width=2)
        
        # 居中文字
        bbox = draw.textbbox((0, 0), role, font=self.fonts['pixel'])
        text_width = bbox[2] - bbox[0]
        text_x = left_x + (badge_width - text_width) // 2
        draw.text((text_x, badge_y + 5), role, fill='#ffffff', font=self.fonts['pixel'])
        
        # Agent 元数据
        draw.text((left_x, badge_y + 35), "AGENT NAME", fill=self.COLORS['muted'], font=self.fonts['small'])
        name = agent_data.get('name', 'Unknown Agent')
        draw.text((left_x, badge_y + 50), name[:18], fill=self.COLORS['border'], font=self.fonts['header'])
        
        agent_id = agent_data.get('id', 'UNKNOWN')
        draw.text((left_x, badge_y + 72), f"ID: {agent_id}", fill=self.COLORS['secondary'], font=self.fonts['small'])
        
        # FIS INFO 信息框（移到左侧下方）
        info_y = badge_y + 100
        info_width = 140
        info_height = 145  # 增加高度以容纳字体
        
        # 信息框背景
        draw.rectangle([left_x, info_y, left_x + info_width, info_y + info_height],
                      fill='#f8f8f5', outline=self.COLORS['divider'], width=1)
        
        # 信息框标题
        draw.rectangle([left_x, info_y, left_x + info_width, info_y + 22],
                      fill=self.COLORS['border'])
        draw.text((left_x + 6, info_y + 5), "FIS INFO", fill='#ffffff', font=self.fonts['pixel'])
        
        # 信息内容 - 动态获取或留空
        draw.text((left_x + 6, info_y + 30), "Security:", fill=self.COLORS['secondary'], font=self.fonts['small'])
        draw.text((left_x + 6, info_y + 48), "Level 1", fill='#00c853', font=self.fonts['text'])
        
        draw.text((left_x + 6, info_y + 72), "Workspace:", fill=self.COLORS['secondary'], font=self.fonts['small'])
        ws_text = agent_data.get('id', 'N/A')[:10]
        draw.text((left_x + 6, info_y + 90), ws_text, fill=self.COLORS['border'], font=self.fonts['small'])
    
    def _draw_animal_avatar(self, draw, left_x, avatar_y):
        """绘制随机小动物像素头像（完全随机，每次不同）"""
        # 完全随机，不绑定工号
        random.seed()
        
        # 随机选择动物类型
        animals = ['cat', 'dog', 'rabbit', 'bear', 'fox', 'panda', 'owl']
        animal = random.choice(animals)
        
        # 颜色配置
        fur_colors = {
            'cat': ['#ff8c42', '#4a4a4a', '#ffffff', '#d4a574', '#1a1a1a', '#ff6b6b', '#ffd700'],
            'dog': ['#d4a574', '#8b4513', '#f5d0b0', '#4a4a4a', '#ffffff', '#e8c4a0'],
            'rabbit': ['#ffffff', '#f5d0b0', '#d4a574', '#ff9999', '#ffb6c1'],
            'bear': ['#8b4513', '#d4a574', '#4a4a4a', '#ffffff', '#a0522d'],
            'fox': ['#ff8c42', '#ff6b00', '#4a4a4a', '#ffffff', '#ffa500'],
            'panda': ['#ffffff'],
            'owl': ['#8b4513', '#4a4a4a', '#d4a574', '#ff8c42', '#654321'],
        }
        
        bg_colors = ['#e8f4f8', '#fff3e0', '#f3e5f5', '#e8f5e9', '#ffebee', '#e0f7fa', '#fff8e1', '#fce4ec']
        
        # 增加像素密度，让头像更精细
        center_x = left_x + 35
        center_y = avatar_y + 35
        pixel_size = 4  # 从6减小到4，增加像素密度
        
        fur_color = random.choice(fur_colors[animal])
        bg_color = random.choice(bg_colors)
        
        # 绘制方形背景
        for y in range(avatar_y + 2, avatar_y + 68, pixel_size):
            for x in range(left_x + 2, left_x + 68, pixel_size):
                draw.rectangle([x, y, x + pixel_size, y + pixel_size], fill=bg_color)
        
        # 根据动物类型绘制
        if animal == 'cat':
            self._draw_cat(draw, center_x, center_y, pixel_size, fur_color)
        elif animal == 'dog':
            self._draw_dog(draw, center_x, center_y, pixel_size, fur_color)
        elif animal == 'rabbit':
            self._draw_rabbit(draw, center_x, center_y, pixel_size, fur_color)
        elif animal == 'bear':
            self._draw_bear(draw, center_x, center_y, pixel_size, fur_color)
        elif animal == 'fox':
            self._draw_fox(draw, center_x, center_y, pixel_size, fur_color)
        elif animal == 'panda':
            self._draw_panda(draw, center_x, center_y, pixel_size, fur_color)
        elif animal == 'owl':
            self._draw_owl(draw, center_x, center_y, pixel_size, fur_color)
        
        random.seed()
    
    def _draw_cat(self, draw, cx, cy, ps, color):
        """绘制像素猫（高密度）"""
        # 耳朵（三角形）
        draw.rectangle([cx - 16, cy - 24, cx - 4, cy - 8], fill=color)
        draw.rectangle([cx + 4, cy - 24, cx + 16, cy - 8], fill=color)
        draw.rectangle([cx - 12, cy - 20, cx - 6, cy - 12], fill='#ffb6c1')  # 内耳
        draw.rectangle([cx + 6, cy - 20, cx + 12, cy - 12], fill='#ffb6c1')
        
        # 脸（更圆润）
        for y in range(cy - 14, cy + 16, ps):
            for x in range(cx - 20, cx + 20, ps):
                if abs(x - cx) < 18 and abs(y - cy) < 14:
                    draw.rectangle([x, y, x + ps, y + ps], fill=color)
        
        # 大眼睛（可爱风格）
        eye_color = random.choice(['#228b22', '#4169e1', '#ffd700', '#9370db'])
        draw.rectangle([cx - 14, cy - 6, cx - 4, cy + 6], fill=eye_color)
        draw.rectangle([cx + 4, cy - 6, cx + 14, cy + 6], fill=eye_color)
        draw.rectangle([cx - 12, cy - 4, cx - 6, cy + 2], fill='#000000')  # 瞳孔
        draw.rectangle([cx + 6, cy - 4, cx + 12, cy + 2], fill='#000000')
        draw.rectangle([cx - 10, cy - 2, cx - 8, cy], fill='#ffffff')  # 高光
        draw.rectangle([cx + 8, cy - 2, cx + 10, cy], fill='#ffffff')
        
        # 小鼻子
        draw.rectangle([cx - 3, cy + 6, cx + 3, cy + 10], fill='#ffb6c1')
        
        # 小嘴巴
        draw.rectangle([cx - 6, cy + 10, cx, cy + 12], fill='#333333')
        draw.rectangle([cx, cy + 10, cx + 6, cy + 12], fill='#333333')
    
    def _draw_dog(self, draw, cx, cy, ps, color):
        """绘制像素狗（高密度）"""
        # 耷拉耳朵（更大更可爱）
        draw.rectangle([cx - 22, cy - 14, cx - 6, cy + 10], fill=color)
        draw.rectangle([cx + 6, cy - 14, cx + 22, cy + 10], fill=color)
        draw.rectangle([cx - 18, cy - 8, cx - 10, cy + 4], fill='#d4a574')  # 内耳阴影
        draw.rectangle([cx + 10, cy - 8, cx + 18, cy + 4], fill='#d4a574')
        
        # 脸（更圆润）
        for y in range(cy - 12, cy + 18, ps):
            for x in range(cx - 18, cx + 18, ps):
                if abs(x - cx) < 16 and abs(y - cy) < 12:
                    draw.rectangle([x, y, x + ps, y + ps], fill=color)
        
        # 大眼睛（可爱风格）
        draw.rectangle([cx - 12, cy - 4, cx - 4, cy + 6], fill='#000000')
        draw.rectangle([cx + 4, cy - 4, cx + 12, cy + 6], fill='#000000')
        draw.rectangle([cx - 10, cy - 2, cx - 6, cy + 2], fill='#ffffff')  # 高光
        draw.rectangle([cx + 6, cy - 2, cx + 10, cy + 2], fill='#ffffff')
        
        # 大鼻子
        draw.rectangle([cx - 5, cy + 6, cx + 5, cy + 12], fill='#333333')
        
        # 吐舌头（随机）
        if random.random() > 0.5:
            draw.rectangle([cx - 4, cy + 12, cx + 4, cy + 20], fill='#ff6b6b')
            draw.rectangle([cx - 2, cy + 16, cx + 2, cy + 22], fill='#ff4757')
    
    def _draw_rabbit(self, draw, cx, cy, ps, color):
        """绘制像素兔子（高密度）"""
        # 长耳朵（更可爱）
        draw.rectangle([cx - 16, cy - 36, cx - 4, cy - 10], fill=color)
        draw.rectangle([cx + 4, cy - 36, cx + 16, cy - 10], fill=color)
        draw.rectangle([cx - 12, cy - 32, cx - 6, cy - 16], fill='#ffb6c1')  # 内耳
        draw.rectangle([cx + 6, cy - 32, cx + 12, cy - 16], fill='#ffb6c1')
        
        # 圆脸（更圆润）
        for y in range(cy - 12, cy + 16, ps):
            for x in range(cx - 16, cx + 16, ps):
                if abs(x - cx) < 14 and abs(y - cy) < 12:
                    draw.rectangle([x, y, x + ps, y + ps], fill=color)
        
        # 超大眼睛（可爱风格）
        draw.rectangle([cx - 12, cy - 4, cx - 2, cy + 8], fill='#000000')
        draw.rectangle([cx + 2, cy - 4, cx + 12, cy + 8], fill='#000000')
        draw.rectangle([cx - 10, cy - 2, cx - 4, cy + 4], fill='#ffffff')  # 高光
        draw.rectangle([cx + 4, cy - 2, cx + 10, cy + 4], fill='#ffffff')
        
        # 小鼻子
        draw.rectangle([cx - 3, cy + 8, cx + 3, cy + 12], fill='#ffb6c1')
        
        # 大门牙（更明显）
        draw.rectangle([cx - 4, cy + 12, cx, cy + 18], fill='#ffffff')
        draw.rectangle([cx, cy + 12, cx + 4, cy + 18], fill='#ffffff')
        draw.rectangle([cx - 4, cy + 18, cx + 4, cy + 20], fill='#e0e0e0')  # 牙齿分隔线
    
    def _draw_bear(self, draw, cx, cy, ps, color):
        """绘制像素熊（高密度）"""
        # 圆耳朵（更大）
        draw.rectangle([cx - 18, cy - 16, cx - 6, cy - 6], fill=color)
        draw.rectangle([cx + 6, cy - 16, cx + 18, cy - 6], fill=color)
        draw.rectangle([cx - 14, cy - 14, cx - 8, cy - 8], fill='#d4a574')  # 内耳
        draw.rectangle([cx + 8, cy - 14, cx + 14, cy - 8], fill='#d4a574')
        
        # 大圆脸（更圆润）
        for y in range(cy - 12, cy + 20, ps):
            for x in range(cx - 20, cx + 20, ps):
                if abs(x - cx) < 18 and abs(y - cy) < 14:
                    draw.rectangle([x, y, x + ps, y + ps], fill=color)
        
        # 小眼睛（豆豆眼更可爱）
        draw.rectangle([cx - 10, cy - 4, cx - 4, cy + 2], fill='#000000')
        draw.rectangle([cx + 4, cy - 4, cx + 10, cy + 2], fill='#000000')
        
        # 大鼻子
        draw.rectangle([cx - 6, cy + 4, cx + 6, cy + 12], fill='#333333')
        draw.rectangle([cx - 2, cy + 12, cx + 2, cy + 16], fill='#333333')
        
        # 小嘴巴
        draw.rectangle([cx - 8, cy + 14, cx - 2, cy + 16], fill='#333333')
        draw.rectangle([cx + 2, cy + 14, cx + 8, cy + 16], fill='#333333')
    
    def _draw_fox(self, draw, cx, cy, ps, color):
        """绘制像素狐狸（高密度）"""
        # 尖耳朵（更大）
        draw.rectangle([cx - 18, cy - 24, cx - 6, cy - 8], fill=color)
        draw.rectangle([cx + 6, cy - 24, cx + 18, cy - 8], fill=color)
        draw.rectangle([cx - 16, cy - 22, cx - 10, cy - 14], fill='#ffffff')  # 白耳尖
        draw.rectangle([cx + 10, cy - 22, cx + 16, cy - 14], fill='#ffffff')
        draw.rectangle([cx - 14, cy - 18, cx - 10, cy - 12], fill='#333333')  # 黑耳尖
        draw.rectangle([cx + 10, cy - 18, cx + 14, cy - 12], fill='#333333')
        
        # 尖脸（更精细）
        for y in range(cy - 10, cy + 14, ps):
            for x in range(cx - 16, cx + 16, ps):
                width = 14 - (y - cy + 10) // 3
                if abs(x - cx) < width:
                    draw.rectangle([x, y, x + ps, y + ps], fill=color)
        
        # 眼睛（更大）
        draw.rectangle([cx - 12, cy - 4, cx - 4, cy + 6], fill='#000000')
        draw.rectangle([cx + 4, cy - 4, cx + 12, cy + 6], fill='#000000')
        
        # 尖鼻子
        draw.rectangle([cx - 3, cy + 8, cx + 3, cy + 14], fill='#333333')
    
    def _draw_panda(self, draw, cx, cy, ps, _):
        """绘制像素熊猫（高密度）"""
        # 黑眼圈（耳朵）
        draw.rectangle([cx - 20, cy - 16, cx - 6, cy - 4], fill='#000000')
        draw.rectangle([cx + 6, cy - 16, cx + 20, cy - 4], fill='#000000')
        
        # 白脸（更圆润）
        for y in range(cy - 12, cy + 16, ps):
            for x in range(cx - 18, cx + 18, ps):
                if abs(x - cx) < 16 and abs(y - cy) < 12:
                    draw.rectangle([x, y, x + ps, y + ps], fill='#ffffff')
        
        # 黑眼圈（眼睛周围，更大）
        draw.rectangle([cx - 14, cy - 8, cx - 2, cy + 6], fill='#000000')
        draw.rectangle([cx + 2, cy - 8, cx + 14, cy + 6], fill='#000000')
        
        # 眼睛（更大）
        draw.rectangle([cx - 10, cy - 4, cx - 4, cy + 4], fill='#ffffff')
        draw.rectangle([cx + 4, cy - 4, cx + 10, cy + 4], fill='#ffffff')
        draw.rectangle([cx - 8, cy - 2, cx - 6, cy + 2], fill='#000000')  # 瞳孔
        draw.rectangle([cx + 6, cy - 2, cx + 8, cy + 2], fill='#000000')
        
        # 黑鼻子
        draw.rectangle([cx - 4, cy + 6, cx + 4, cy + 12], fill='#000000')
        
        # 小嘴巴
        draw.rectangle([cx - 2, cy + 12, cx + 2, cy + 16], fill='#000000')
    
    def _draw_owl(self, draw, cx, cy, ps, color):
        """绘制像素猫头鹰（高密度）"""
        # 耳朵羽毛（更大）
        draw.rectangle([cx - 16, cy - 22, cx - 6, cy - 12], fill=color)
        draw.rectangle([cx + 6, cy - 22, cx + 16, cy - 12], fill=color)
        
        # 圆脸（更圆润）
        for y in range(cy - 14, cy + 16, ps):
            for x in range(cx - 18, cx + 18, ps):
                if abs(x - cx) < 16 and abs(y - cy) < 13:
                    draw.rectangle([x, y, x + ps, y + ps], fill=color)
        
        # 超大眼睛（眼圈）
        draw.rectangle([cx - 14, cy - 8, cx, cy + 8], fill='#ffffff')
        draw.rectangle([cx, cy - 8, cx + 14, cy + 8], fill='#ffffff')
        
        # 瞳孔（更大）
        eye_color = random.choice(['#ffd700', '#ffa500', '#ff6b00'])
        draw.rectangle([cx - 10, cy - 4, cx - 2, cy + 6], fill=eye_color)
        draw.rectangle([cx + 2, cy - 4, cx + 10, cy + 6], fill=eye_color)
        draw.rectangle([cx - 8, cy - 2, cx - 4, cy + 4], fill='#000000')
        draw.rectangle([cx + 4, cy - 2, cx + 8, cy + 4], fill='#000000')
        
        # 喙（更大）
        draw.rectangle([cx - 3, cy + 6, cx + 3, cy + 14], fill='#ff8c42')
    
    def _add_right_section(self, draw, agent_data):
        """添加右侧区域 - 包含详细任务要求"""
        right_x = 240  # 向右移动，增加右侧区域宽度
        section_y = 90
        
        # SOUL 标签（橙色）
        soul = agent_data.get('soul', '"Digital familiar navigating the void"')
        draw.rectangle([right_x, section_y, right_x + 70, section_y + 24],
                      fill=self.COLORS['primary'], outline=self.COLORS['border'], width=2)
        draw.text((right_x + 8, section_y + 5), "SOUL", fill='#ffffff', font=self.fonts['pixel'])
        draw.text((right_x + 82, section_y + 3), soul[:45], fill=self.COLORS['primary'], font=self.fonts['text'])
        
        # RESPONSIBILITIES 标签（黑色）
        resp_y = section_y + 42
        draw.rectangle([right_x, resp_y, right_x + 140, resp_y + 24],
                      fill=self.COLORS['border'], outline=self.COLORS['border'], width=2)
        draw.text((right_x + 8, resp_y + 5), "RESPONSIBILITIES", fill='#ffffff', font=self.fonts['pixel'])
        
        # 职责列表
        responsibilities = agent_data.get('responsibilities', [
            "Execute assigned tasks with precision",
            "Maintain communication with parent agent",
            "Report progress and blockers promptly",
        ])
        
        for i, bullet in enumerate(responsibilities[:3]):
            y = resp_y + 30 + (i * 20)
            text = bullet[:58]  # 增加可显示字符数
            draw.text((right_x + 8, y), f"▸ {text}", fill=self.COLORS['border'], font=self.fonts['small'])
        
        # 输出要求 - 格式标签
        out_y = resp_y + 100
        draw.rectangle([right_x, out_y, right_x + 100, out_y + 24],
                      fill='#666666', outline=self.COLORS['border'], width=2)
        draw.text((right_x + 8, out_y + 5), "OUTPUT REQ", fill='#ffffff', font=self.fonts['pixel'])
        
        output_formats = agent_data.get('output_formats', 'MARKDOWN | JSON | TXT')
        draw.text((right_x + 108, out_y + 5), output_formats, 
                 fill=self.COLORS['border'], font=self.fonts['small'])
        
        # 输出要求 - 具体任务要求
        task_req_y = out_y + 32
        task_requirements = agent_data.get('task_requirements', [
            "1. Complete assigned task",
            "2. Report progress promptly", 
            "3. Follow protocol standards",
        ])
        
        draw.text((right_x, task_req_y), "任务要求:", 
                 fill=self.COLORS['primary'], font=self.fonts['small'])
        
        for i, req in enumerate(task_requirements[:3]):
            y = task_req_y + 20 + (i * 18)
            text = req[:55]  # 增加可显示字符数
            draw.text((right_x + 8, y), f"• {text}", fill=self.COLORS['secondary'], font=self.fonts['small'])
        
        # 垂直分隔线（左侧）
        draw.line([(210, 80), (210, self.height - 80)], fill=self.COLORS['divider'], width=2)
    
    def _add_tilted_pixel_badge(self, draw, agent_data):
        """右侧装饰区域 - 已移除"""
        pass
    
    def _generate_qr_code(self, url=None, size=50):
        """生成QR码（如果qrcode模块不可用则绘制类似QR码的图案）"""
        if HAS_QRCODE:
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=3,
                border=1,
            )
            qr.add_data(url)
            qr.make(fit=True)
            
            qr_img = qr.make_image(fill_color="black", back_color="white")
            qr_img = qr_img.convert('RGB')
            qr_img = qr_img.resize((size, size), Image.Resampling.NEAREST)
            return qr_img
        
        # 没有 qrcode 模块时，绘制类似 QR 码的像素图案
        qr_img = Image.new('RGB', (size, size), 'white')
        draw = ImageDraw.Draw(qr_img)
        
        # 绘制三个定位角（类似QR码的结构）
        box_size = size // 7
        
        # 左上角定位图案
        draw.rectangle([0, 0, box_size*3, box_size*3], fill='black', outline='white', width=2)
        draw.rectangle([box_size, box_size, box_size*2, box_size*2], fill='white')
        draw.rectangle([box_size+3, box_size+3, box_size*2-3, box_size*2-3], fill='black')
        
        # 右上角定位图案
        draw.rectangle([size-box_size*3, 0, size, box_size*3], fill='black', outline='white', width=2)
        draw.rectangle([size-box_size*2, box_size, size-box_size, box_size*2], fill='white')
        draw.rectangle([size-box_size*2+3, box_size+3, size-box_size-3, box_size*2-3], fill='black')
        
        # 左下角定位图案
        draw.rectangle([0, size-box_size*3, box_size*3, size], fill='black', outline='white', width=2)
        draw.rectangle([box_size, size-box_size*2, box_size*2, size-box_size], fill='white')
        draw.rectangle([box_size+3, size-box_size*2+3, box_size*2-3, size-box_size-3], fill='black')
        
        # 中间随机填充一些像素
        import random
        random.seed(url)
        for y in range(box_size*3, size-box_size*3, 4):
            for x in range(box_size*3, size, 4):
                if random.random() > 0.5:
                    draw.rectangle([x, y, x+3, y+3], fill='black')
        
        return qr_img
    def _add_footer(self, draw, agent_data, card_img):
        """添加底部区域"""
        footer_y = self.height - 65
        
        # 黑色背景底栏
        draw.rectangle([3, footer_y, self.width - 3, self.height - 12],
                      fill=self.COLORS['border'])
        
        # 条形码
        bar_x = 30
        bar_width = 2
        bar_spacing = 2
        for i in range(35):
            draw.rectangle([bar_x, footer_y + 8, bar_x + bar_width, footer_y + 30], fill='#ffffff')
            bar_x += bar_width + bar_spacing
        
        # 条形码ID
        barcode_id = agent_data.get('barcode_id', f"OC-2025-{agent_data.get('role', 'AGENT')[:4].upper()}-001")
        draw.text((30, footer_y + 35), barcode_id, fill='#666666', font=self.fonts['small'])
        
        # 状态指示器
        status = agent_data.get('status', 'PENDING')
        status_color = self.COLORS['active'] if status == 'ACTIVE' else '#ff4d00'
        status_x = 280
        draw.ellipse([status_x, footer_y + 12, status_x + 12, footer_y + 24], 
                    fill=status_color, outline='#ffffff', width=1)
        draw.text((status_x + 18, footer_y + 12), status, fill='#ffffff', font=self.fonts['pixel'])
        
        # 有效期
        valid_until = agent_data.get('valid_until', 
                                     (datetime.now() + timedelta(days=365)).strftime('%Y-%m-%d'))
        draw.text((self.width - 200, footer_y + 12), f"VALID UNTIL: {valid_until}", 
                 fill='#666666', font=self.fonts['small'])
        
        # 右下角QR码（如果提供了qr_url）
        qr_url = agent_data.get('qr_url')
        if qr_url:
            qr_x, qr_y = self.width - 60, footer_y + 8
            try:
                qr_img = self._generate_qr_code(qr_url, size=45)
                # 粘贴QR码到底部区域
                card_img.paste(qr_img, (qr_x, qr_y))
            except Exception:
                pass  # 如果生成失败，不显示QR码


def generate_badge_with_task(agent_name, role, task_desc, task_requirements, output_dir=None):
    """
    便捷函数：生成带详细任务要求的工卡
    
    Args:
        agent_name: 子代理名称
        role: 角色 (WORKER/RESEARCHER/REVIEWER/FORMATTER)
        task_desc: 任务描述
        task_requirements: 任务输出要求列表
        output_dir: 输出目录
    """
    generator = BadgeGenerator(output_dir)
    
    # 生成唯一ID
    timestamp = datetime.now()
    agent_id = f"AGENT-{timestamp.year}-{timestamp.strftime('%m%d%H%M')}"
    
    agent_data = {
        'name': agent_name,
        'id': agent_id,
        'role': role,
        'task_id': f"#{role[:4].upper()}-{timestamp.strftime('%m%d')}",
        'soul': f'"{task_desc[:30]}..."' if len(task_desc) > 30 else f'"{task_desc}"',
        'responsibilities': [
            "Execute task with precision and quality",
            "Report progress within deadline",
            "Follow FIS protocol standards",
        ],
        'output_formats': 'MARKDOWN | JSON | TXT',
        'task_requirements': task_requirements,
        'barcode_id': f"OC-{timestamp.year}-{role[:4].upper()}-{timestamp.strftime('%m%d')}",
        'status': 'PENDING',
    }
    
    return generator.create_badge(agent_data)


def generate_multi_badge(cards_data, output_name=None):
    """
    生成多工牌拼接图 (2x2 网格或垂直排列)
    
    Args:
        cards_data: [{'agent_name': 'Worker-1', 'role': 'worker', 'task_desc': '...', 'task_requirements': [...]}, ...]
        output_name: 输出文件名
    
    Returns:
        拼接后的图片路径
    """
    from PIL import Image
    
    generator = BadgeGenerator()
    
    # 生成单个工牌
    badge_images = []
    for card in cards_data:
        agent_data = {
            'name': card['agent_name'],
            'id': f"AGENT-{datetime.now().year}-{datetime.now().strftime('%m%d%H%M')}",
            'role': card['role'],
            'task_id': f"#{card['role'][:4].upper()}-{datetime.now().strftime('%m%d')}",
            'soul': f'"{card["task_desc"][:30]}..."' if len(card["task_desc"]) > 30 else f'"{card["task_desc"]}"',
            'responsibilities': [
                "Execute task with precision and quality",
                "Report progress within deadline",
                "Follow FIS protocol standards",
            ],
            'output_formats': 'MARKDOWN | JSON | TXT',
            'task_requirements': card.get('task_requirements', ['Task Report']),
            'barcode_id': f"OC-{datetime.now().year}-{card['role'][:4].upper()}-{datetime.now().strftime('%m%d')}",
            'status': 'PENDING',
        }
        badge_path = generator.create_badge(agent_data)
        # 确保文件已完全写入后再打开
        with Image.open(badge_path) as img:
            badge_images.append(img.copy())
    
    # 拼接图片
    n = len(badge_images)
    if n == 0:
        return None
    
    # 获取单张尺寸
    w, h = badge_images[0].size
    
    # 决定布局: 2x2 网格或垂直排列
    if n <= 2:
        # 垂直排列
        total_h = h * n
        collage = Image.new('RGB', (w, total_h), (245, 245, 240))
        for i, img in enumerate(badge_images):
            collage.paste(img, (0, i * h))
    elif n <= 4:
        # 2x2 网格
        cols = 2
        rows = (n + 1) // 2
        total_w = w * cols
        total_h = h * rows
        collage = Image.new('RGB', (total_w, total_h), (245, 245, 240))
        for i, img in enumerate(badge_images):
            row = i // cols
            col = i % cols
            collage.paste(img, (col * w, row * h))
    else:
        # 超过4张，垂直排列
        total_h = h * n
        collage = Image.new('RGB', (w, total_h), (245, 245, 240))
        for i, img in enumerate(badge_images):
            collage.paste(img, (0, i * h))
    
    # 保存
    output_dir = Path.home() / ".openclaw" / "output" / "badges"
    output_dir.mkdir(parents=True, exist_ok=True)
    
    if output_name is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_name = f"badge_multi_{timestamp}.png"
    
    output_path = output_dir / output_name
    collage.save(output_path, 'PNG', quality=95)
    print(f"✅ Multi-badge collage: {output_path}")
    
    return str(output_path)


if __name__ == "__main__":
    # 测试生成工卡
    print("=== FIS Badge Generator ===")
    
    # 示例：生成示例工卡
    badge_path = generate_badge_with_task(
        agent_name="Example-Agent-001",
        role="WORKER",
        task_desc="执行示例任务",
        task_requirements=[
            "1. Complete assigned task",
            "2. Report progress",
            "3. Follow protocol",
        ]
    )
    
    print(f"✅ Badge generated: {badge_path}")
```

### lib/badge_generator_ascii.py

```python
"""
FIS 3.1 Lite - Badge Image Generator
工卡图片生成器 (支持批量生成)
"""

import json
import re
from pathlib import Path
from datetime import datetime

# Paths
SKILL_DIR = Path(__file__).parent.parent
TEMPLATE_PATH = SKILL_DIR / "lib" / "badge_template.html"
OUTPUT_DIR = Path.home() / ".openclaw" / "output" / "badges"

def load_template() -> str:
    """Load HTML template"""
    with open(TEMPLATE_PATH, 'r', encoding='utf-8') as f:
        return f.read()

def render_badge_html(card: dict) -> str:
    """Render single badge HTML from card data"""
    template = load_template()
    
    # Role styling
    role_class = f"role-{card['role']}"
    role_display = card['role'].upper()
    
    # Status styling
    status_class = f"status-{card['status']}"
    status_dot_class = f"status-{card['status']}"
    status_display = card['status'].upper()
    
    # Emoji by role
    emoji_map = {
        'worker': '🔧',
        'reviewer': '👁️',
        'researcher': '🔬',
        'formatter': '🎨'
    }
    emoji = emoji_map.get(card['role'], '🤖')
    
    # Parse deadline
    deadline = card['task']['deadline'][:16].replace('T', ' ')
    
    # Permissions
    perms = card['permissions']
    perm_icons = {
        'read': '✓' if perms.get('can_read_shared_hub') else '✗',
        'write': '✓' if perms.get('can_write_shared_hub') else '✗',
        'call': '✓' if perms.get('can_call_other_agents') else '✗',
        'ticket': '✓' if perms.get('can_modify_tickets') else '✗'
    }
    
    # Replace template variables
    html = template
    html = re.sub(r'CYBERMAO-SA-2026-0001', card['employee_id'], html)
    html = re.sub(r'小毛-Worker-001', card['name'], html)
    html = re.sub(r'role-worker', role_class, html)
    html = re.sub(r'Worker</span>', f'{role_display}</span>', html)
    html = re.sub(r'status-active', status_class, html)
    html = re.sub(r'status-dot status-active', f'status-dot {status_dot_class}', html)
    html = re.sub(r'ACTIVE', status_display, html)
    html = re.sub(r'🤖', emoji, html)
    html = re.sub(r'cybermao', card['parent'], html)
    html = re.sub(r'2026-02-17 22:48', deadline, html)
    
    # Permissions
    html = re.sub(r'>✓</span>\s*<span>Read Shared Hub', f">{perm_icons['read']}</span><span>Read Shared Hub", html)
    html = re.sub(r'>✗</span>\s*<span>Write \(via Parent\)', f">{perm_icons['write']}</span><span>Write (via Parent)", html)
    html = re.sub(r'>✗</span>\s*<span>Call Other Agents', f">{perm_icons['call']}</span><span>Call Other Agents", html)
    html = re.sub(r'>✗</span>\s*<span>Modify Tickets', f">{perm_icons['ticket']}</span><span>Modify Tickets", html)
    
    return html

def generate_multi_badge_html(cards: list) -> str:
    """Render multiple badges in one HTML (grid layout)"""
    # Load template and extract CSS
    template = load_template()
    css_match = re.search(r'<style>(.*?)</style>', template, re.DOTALL)
    css = css_match.group(1) if css_match else ""
    
    # Generate each badge HTML
    badge_divs = []
    for card in cards:
        single_html = render_badge_html(card)
        # Extract just the badge div
        badge_match = re.search(r'(<div class="badge".*?</div>)', single_html, re.DOTALL)
        if badge_match:
            badge_divs.append(badge_match.group(1))
    
    # Combine in grid layout
    multi_html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
{css}
.badge-container {{
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 20px;
    padding: 20px;
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
    min-height: 100vh;
}}
.badge {{
    margin: 0;
}}
@media (max-width: 900px) {{
    .badge-container {{
        grid-template-columns: 1fr;
    }}
}}
</style>
</head>
<body>
<div class="badge-container">
    {''.join(badge_divs)}
</div>
</body>
</html>"""
    
    return multi_html

def save_badge_html(cards: list, output_name: str = None) -> Path:
    """Save badge HTML to file"""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    if output_name is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_name = f"badges_{timestamp}.html"
    
    output_path = OUTPUT_DIR / output_name
    
    if isinstance(cards, dict):
        cards = [cards]
    
    if len(cards) == 1:
        html = render_badge_html(cards[0])
    else:
        html = generate_multi_badge_html(cards)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html)
    
    return output_path

# Canvas integration for OpenClaw
def generate_badge_image(cards: list, output_name: str = None) -> str:
    """
    Generate badge image using OpenClaw canvas
    
    Usage:
        # Single card
        image_path = generate_badge_image(card, "worker_badge.png")
        
        # Multiple cards (grid layout)
        image_path = generate_badge_image([card1, card2, card3], "team_badges.png")
    
    Returns:
        Path to generated image (relative for messaging)
    """
    # Save HTML first
    html_path = save_badge_html(cards, output_name.replace('.png', '.html') if output_name else None)
    
    # Return HTML path - will be rendered by canvas
    return str(html_path)

# CLI interface
if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(Path(__file__).parent))
    from subagent_lifecycle import SubAgentLifecycleManager
    
    print("🎫 FIS 3.1 Badge Image Generator")
    print("=" * 50)
    
    # Load existing subagents
    from fis_config import get_shared_hub_path
    registry_file = get_shared_hub_path() / ".fis3.1" / "subagent_registry.json"
    
    if registry_file.exists():
        with open(registry_file) as f:
            registry = json.load(f)
        
        subagents = registry.get("subagents", [])
        
        if subagents:
            print(f"\nFound {len(subagents)} subagent(s)")
            
            # Generate multi-badge HTML
            html_path = save_badge_html(subagents, "all_badges.html")
            print(f"\n✅ Multi-badge HTML saved: {html_path}")
            
            # Also generate individual badges
            for card in subagents[:2]:  # Limit to first 2 for demo
                single_path = save_badge_html(card, f"badge_{card['employee_id']}.html")
                print(f"✅ Single badge: {single_path.name}")
            
            print("\n💡 To generate image, use OpenClaw canvas:")
            print(f"   canvas snapshot --url file://{html_path}")
        else:
            print("\n⚠️  No subagents found. Create one first:")
            print("   python3 -m subagent_lifecycle")
    else:
        print("\n⚠️  Registry not found. Initialize FIS 3.1 first.")
```

### lib/badge_generator_v7.py

```python
#!/usr/bin/env python3
"""
FIS 3.1 工卡生成器 v7.0 - 优化版

改进内容：
- 动态获取工作区路径，避免硬编码
- 增加高度，预留更多文本空间
- 输出要求分行显示，包含具体任务要求
- 缩减宽度，优化布局
- 右侧添加倾斜像素工牌装饰
- 动态获取 OpenClaw 版本号
- 修复中文显示支持

Author: CyberMao
Version: 3.1.4
"""

from PIL import Image, ImageDraw, ImageFont
import random
import os
import subprocess
import time
from datetime import datetime, timedelta
from pathlib import Path
# qrcode module optional - fallback to placeholder if not available
try:
    import qrcode
    HAS_QRCODE = True
except ImportError:
    HAS_QRCODE = False

class BadgeGenerator:
    """FIS 3.1 SubAgent Badge Generator - Optimized Layout"""
    
    # 优化后的尺寸
    WIDTH = 900          # 缩减宽度 (原1200)
    HEIGHT = 520         # 原始高度
    
    # 配色方案
    COLORS = {
        'primary': '#ff4d00',      # Orange
        'background': '#f5f5f0',   # Off-white paper
        'border': '#1a1a1a',       # Black
        'text': '#1a1a1a',         # Black text
        'secondary': '#666666',    # Gray
        'muted': '#999999',        # Light gray
        'divider': '#dddddd',      # Divider line
        'paper_line': '#e8e8e3',   # Paper texture
        'active': '#00c853',       # Green active
        'translucent': (26, 26, 26, 128),  # 半透明黑色
    }
    
    def __init__(self, output_dir=None):
        self.width = self.WIDTH
        self.height = self.HEIGHT
        
        # 动态获取输出目录 - 优先使用环境变量或标准路径
        if output_dir:
            self.output_dir = Path(output_dir)
        else:
            # 尝试多个可能的路径
            possible_paths = [
                Path(os.environ.get('OPENCLAW_WORKSPACE', '')) / 'output' / 'badges',
                Path.home() / '.openclaw' / 'output' / 'badges',
                Path.home() / '.openclaw' / 'workspace' / 'output' / 'badges',
                Path.cwd() / 'output' / 'badges',
            ]
            
            for path in possible_paths:
                if path.parent.exists():
                    self.output_dir = path
                    break
            else:
                # 回退到当前目录
                self.output_dir = Path.cwd() / 'badges'
        
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # 加载字体 - 支持中文
        self.fonts = self._load_fonts()
        
        # 获取 OpenClaw 版本
        self.openclaw_version = self._get_openclaw_version()
    
    def _get_openclaw_version(self):
        """动态获取 OpenClaw 版本号 - 格式: vYYYY.MM.DD"""
        try:
            result = subprocess.run(
                ['openclaw', '--version'],
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                version_str = result.stdout.strip()
                # 提取版本号 - 处理 "openclaw version 2026.2.17" 或 "2026.2.17" 格式
                import re
                match = re.search(r'(\d{4})\.(\d{1,2})\.(\d{1,2})', version_str)
                if match:
                    year, month, day = match.groups()
                    return f"v{year}.{month.zfill(1)}.{day.zfill(1)}"  # 保持原始数字，不添加前导零
                return version_str
        except Exception as e:
            pass
        
        # 回退到默认版本
        return 'v2026.2.17'
    
    def _load_fonts(self):
        """加载支持中文的字体 - 修复 .ttc 文件索引问题"""
        # 中文字体配置: (路径, index) - 对于 .ttc 文件需要正确的索引
        # uming.ttc: index 0 = AR PL UMing (Latin), index 1 = AR PL UMing TW (中文)
        # wqy-zenhei.ttc: index 0 = 文泉驿正黑 (中文), index 1 = 文泉驿等宽正黑
        chinese_font_configs = [
            ("/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc", 0),  # 优先使用文泉驿，index 0 是中文
            ("/usr/share/fonts/truetype/wqy/wqy-microhei.ttc", 0),
            ("/usr/share/fonts/truetype/arphic/uming.ttc", 1),    # index 1 是中文 (TW)
            ("/usr/share/fonts/truetype/arphic/ukai.ttc", 1),     # index 1 是中文 (TW)
            ("/usr/share/fonts/truetype/arphic-gbsn00lp/gbsn00lp.ttf", None),
            ("/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf", None),
        ]
        
        # 等宽英文字体
        mono_font_paths = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",
        ]
        
        fonts = {}
        default_font = ImageFont.load_default()
        
        # 尝试加载中文字体
        chinese_font = None
        chinese_font_index = None
        
        for path, index in chinese_font_configs:
            if os.path.exists(path):
                try:
                    # 测试字体是否可用 - ttc文件需要指定index
                    if index is not None:
                        test_font = ImageFont.truetype(path, 12, index=index)
                    else:
                        test_font = ImageFont.truetype(path, 12)
                    
                    # 测试是否能渲染中文
                    test_text = "中文测试"
                    bbox = test_font.getbbox(test_text)
                    if bbox and bbox[2] > bbox[0]:  # 宽度大于0说明能渲染
                        chinese_font = path
                        chinese_font_index = index
                        print(f"  Loaded Chinese font: {path} (index={index})")
                        break
                except Exception as e:
                    print(f"  Failed to load {path} (index={index}): {e}")
                    continue
        
        if not chinese_font:
            print("  Warning: No Chinese font found, using default")
        
        # 尝试加载等宽字体
        mono_font = None
        for path in mono_font_paths:
            if os.path.exists(path):
                try:
                    mono_font = path
                    break
                except:
                    continue
        
        # 创建字体变体
        try:
            if chinese_font:
                # 为 ttc 文件传递 index 参数
                font_kwargs = {'index': chinese_font_index} if chinese_font_index is not None else {}
                fonts['title'] = ImageFont.truetype(chinese_font, 20, **font_kwargs)
                fonts['header'] = ImageFont.truetype(chinese_font, 15, **font_kwargs)
                fonts['text'] = ImageFont.truetype(chinese_font, 13, **font_kwargs)
                fonts['small'] = ImageFont.truetype(chinese_font, 11, **font_kwargs)
            else:
                fonts['title'] = ImageFont.truetype(mono_font, 20) if mono_font else default_font
                fonts['header'] = ImageFont.truetype(mono_font, 15) if mono_font else default_font
                fonts['text'] = ImageFont.truetype(mono_font, 13) if mono_font else default_font
                fonts['small'] = ImageFont.truetype(mono_font, 11) if mono_font else default_font
            
            fonts['pixel'] = ImageFont.truetype(mono_font, 9) if mono_font else default_font
        except Exception as e:
            print(f"  Font loading error: {e}")
            fonts = {k: default_font for k in ['title', 'header', 'text', 'small', 'pixel']}
        
        return fonts
    
    def create_badge(self, agent_data, output_path=None):
        """Create optimized badge layout"""
        # 创建画布
        card = Image.new('RGB', (self.width, self.height), self.COLORS['background'])
        draw = ImageDraw.Draw(card)
        
        # 添加纸质纹理
        self._add_paper_texture(draw)
        
        # 添加边框
        self._add_border(draw)
        
        # 添加头部
        self._add_header(draw, agent_data)
        
        # 添加左侧区域（头像 + 身份信息）
        self._add_left_section(draw, agent_data)
        
        # 添加右侧区域（职责 + 详细任务要求）
        self._add_right_section(draw, agent_data)
        
        # 添加右侧垂直状态条装饰
        self._add_tilted_pixel_badge(draw, agent_data)
        
        # 添加底部（并粘贴QR码）
        self._add_footer(draw, agent_data, card)
        
        # 保存
        if output_path is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            agent_id = agent_data.get('id', 'UNKNOWN').replace('/', '-')
            output_path = self.output_dir / f"badge_v7_{agent_id}_{timestamp}.png"
        
        card.save(output_path)
        return str(output_path)
    
    def _add_paper_texture(self, draw):
        """添加纸质纹理线条"""
        for y in range(0, self.height, 2):
            if y % 4 == 0:
                draw.line([(0, y), (self.width, y)], fill=self.COLORS['paper_line'], width=1)
    
    def _add_border(self, draw):
        """添加黑色边框"""
        draw.rectangle([3, 12, self.width - 3, self.height - 12], 
                      outline=self.COLORS['border'], width=3)
    
    def _add_header(self, draw, agent_data):
        """添加头部区域"""
        header_y = 30
        
        # Logo 和标题
        draw.text((30, header_y), "⚡", fill=self.COLORS['primary'], font=self.fonts['title'])
        draw.text((60, header_y), f"OPENCLAW {self.openclaw_version}", 
                 fill=self.COLORS['border'], font=self.fonts['header'])
        draw.text((60, header_y + 18), "FEDERAL INTELLIGENCE SYSTEM", 
                 fill=self.COLORS['secondary'], font=self.fonts['small'])
        
        # 右侧任务ID
        task_id = agent_data.get('task_id', '#UNKNOWN')
        # 计算文本宽度以便右对齐
        draw.text((self.width - 120, header_y), task_id, 
                 fill=self.COLORS['primary'], font=self.fonts['title'])
        
        # 虚线分隔线
        for x in range(30, self.width - 30, 8):
            draw.line([(x, header_y + 45), (x + 4, header_y + 45)], fill='#333333', width=1)
    
    def _add_left_section(self, draw, agent_data):
        """添加左侧区域"""
        left_x = 40
        avatar_y = 90
        
        # 头像框架（橙色方框）
        draw.rectangle([left_x - 2, avatar_y - 2, left_x + 72, avatar_y + 72],
                      outline=self.COLORS['primary'], width=4)
        
        # 随机小动物像素头像（每次生成随机，不绑定工号）
        self._draw_animal_avatar(draw, left_x, avatar_y)
        
        # 角色标签（固定宽度）
        role = agent_data.get('role', 'AGENT').upper()
        badge_y = avatar_y + 85
        badge_width = 100
        draw.rectangle([left_x, badge_y, left_x + badge_width, badge_y + 22],
                      fill=self.COLORS['border'], outline=self.COLORS['primary'], width=2)
        
        # 居中文字
        bbox = draw.textbbox((0, 0), role, font=self.fonts['pixel'])
        text_width = bbox[2] - bbox[0]
        text_x = left_x + (badge_width - text_width) // 2
        draw.text((text_x, badge_y + 5), role, fill='#ffffff', font=self.fonts['pixel'])
        
        # Agent 元数据
        draw.text((left_x, badge_y + 35), "AGENT NAME", fill=self.COLORS['muted'], font=self.fonts['small'])
        name = agent_data.get('name', 'Unknown Agent')
        draw.text((left_x, badge_y + 50), name[:18], fill=self.COLORS['border'], font=self.fonts['header'])
        
        agent_id = agent_data.get('id', 'UNKNOWN')
        draw.text((left_x, badge_y + 72), f"ID: {agent_id}", fill=self.COLORS['secondary'], font=self.fonts['small'])
        
        # FIS INFO 信息框（移到左侧下方）
        info_y = badge_y + 100
        info_width = 140
        info_height = 145  # 增加高度以容纳字体
        
        # 信息框背景
        draw.rectangle([left_x, info_y, left_x + info_width, info_y + info_height],
                      fill='#f8f8f5', outline=self.COLORS['divider'], width=1)
        
        # 信息框标题
        draw.rectangle([left_x, info_y, left_x + info_width, info_y + 22],
                      fill=self.COLORS['border'])
        draw.text((left_x + 6, info_y + 5), "FIS INFO", fill='#ffffff', font=self.fonts['pixel'])
        
        # 信息内容 - 增加行间距
        draw.text((left_x + 6, info_y + 30), "Version:", fill=self.COLORS['secondary'], font=self.fonts['small'])
        draw.text((left_x + 6, info_y + 48), "3.1 Lite", fill=self.COLORS['border'], font=self.fonts['text'])
        
        draw.text((left_x + 6, info_y + 72), "Security:", fill=self.COLORS['secondary'], font=self.fonts['small'])
        draw.text((left_x + 6, info_y + 90), "Level 1", fill='#00c853', font=self.fonts['text'])
        
        draw.text((left_x + 6, info_y + 114), "Workspace:", fill=self.COLORS['secondary'], font=self.fonts['small'])
        ws_text = agent_data.get('id', 'N/A')[:10]
        draw.text((left_x + 6, info_y + 132), ws_text, fill=self.COLORS['border'], font=self.fonts['small'])
    
    def _draw_animal_avatar(self, draw, left_x, avatar_y):
        """绘制随机小动物像素头像（完全随机，每次不同）"""
        # 完全随机，不绑定工号
        random.seed()
        
        # 随机选择动物类型
        animals = ['cat', 'dog', 'rabbit', 'bear', 'fox', 'panda', 'owl']
        animal = random.choice(animals)
        
        # 颜色配置
        fur_colors = {
            'cat': ['#ff8c42', '#4a4a4a', '#ffffff', '#d4a574', '#1a1a1a', '#ff6b6b', '#ffd700'],
            'dog': ['#d4a574', '#8b4513', '#f5d0b0', '#4a4a4a', '#ffffff', '#e8c4a0'],
            'rabbit': ['#ffffff', '#f5d0b0', '#d4a574', '#ff9999', '#ffb6c1'],
            'bear': ['#8b4513', '#d4a574', '#4a4a4a', '#ffffff', '#a0522d'],
            'fox': ['#ff8c42', '#ff6b00', '#4a4a4a', '#ffffff', '#ffa500'],
            'panda': ['#ffffff'],
            'owl': ['#8b4513', '#4a4a4a', '#d4a574', '#ff8c42', '#654321'],
        }
        
        bg_colors = ['#e8f4f8', '#fff3e0', '#f3e5f5', '#e8f5e9', '#ffebee', '#e0f7fa', '#fff8e1', '#fce4ec']
        
        # 增加像素密度，让头像更精细
        center_x = left_x + 35
        center_y = avatar_y + 35
        pixel_size = 4  # 从6减小到4，增加像素密度
        
        fur_color = random.choice(fur_colors[animal])
        bg_color = random.choice(bg_colors)
        
        # 绘制方形背景
        for y in range(avatar_y + 2, avatar_y + 68, pixel_size):
            for x in range(left_x + 2, left_x + 68, pixel_size):
                draw.rectangle([x, y, x + pixel_size, y + pixel_size], fill=bg_color)
        
        # 根据动物类型绘制
        if animal == 'cat':
            self._draw_cat(draw, center_x, center_y, pixel_size, fur_color)
        elif animal == 'dog':
            self._draw_dog(draw, center_x, center_y, pixel_size, fur_color)
        elif animal == 'rabbit':
            self._draw_rabbit(draw, center_x, center_y, pixel_size, fur_color)
        elif animal == 'bear':
            self._draw_bear(draw, center_x, center_y, pixel_size, fur_color)
        elif animal == 'fox':
            self._draw_fox(draw, center_x, center_y, pixel_size, fur_color)
        elif animal == 'panda':
            self._draw_panda(draw, center_x, center_y, pixel_size, fur_color)
        elif animal == 'owl':
            self._draw_owl(draw, center_x, center_y, pixel_size, fur_color)
        
        random.seed()
    
    def _draw_cat(self, draw, cx, cy, ps, color):
        """绘制像素猫（高密度）"""
        # 耳朵（三角形）
        draw.rectangle([cx - 16, cy - 24, cx - 4, cy - 8], fill=color)
        draw.rectangle([cx + 4, cy - 24, cx + 16, cy - 8], fill=color)
        draw.rectangle([cx - 12, cy - 20, cx - 6, cy - 12], fill='#ffb6c1')  # 内耳
        draw.rectangle([cx + 6, cy - 20, cx + 12, cy - 12], fill='#ffb6c1')
        
        # 脸（更圆润）
        for y in range(cy - 14, cy + 16, ps):
            for x in range(cx - 20, cx + 20, ps):
                if abs(x - cx) < 18 and abs(y - cy) < 14:
                    draw.rectangle([x, y, x + ps, y + ps], fill=color)
        
        # 大眼睛（可爱风格）
        eye_color = random.choice(['#228b22', '#4169e1', '#ffd700', '#9370db'])
        draw.rectangle([cx - 14, cy - 6, cx - 4, cy + 6], fill=eye_color)
        draw.rectangle([cx + 4, cy - 6, cx + 14, cy + 6], fill=eye_color)
        draw.rectangle([cx - 12, cy - 4, cx - 6, cy + 2], fill='#000000')  # 瞳孔
        draw.rectangle([cx + 6, cy - 4, cx + 12, cy + 2], fill='#000000')
        draw.rectangle([cx - 10, cy - 2, cx - 8, cy], fill='#ffffff')  # 高光
        draw.rectangle([cx + 8, cy - 2, cx + 10, cy], fill='#ffffff')
        
        # 小鼻子
        draw.rectangle([cx - 3, cy + 6, cx + 3, cy + 10], fill='#ffb6c1')
        
        # 小嘴巴
        draw.rectangle([cx - 6, cy + 10, cx, cy + 12], fill='#333333')
        draw.rectangle([cx, cy + 10, cx + 6, cy + 12], fill='#333333')
    
    def _draw_dog(self, draw, cx, cy, ps, color):
        """绘制像素狗（高密度）"""
        # 耷拉耳朵（更大更可爱）
        draw.rectangle([cx - 22, cy - 14, cx - 6, cy + 10], fill=color)
        draw.rectangle([cx + 6, cy - 14, cx + 22, cy + 10], fill=color)
        draw.rectangle([cx - 18, cy - 8, cx - 10, cy + 4], fill='#d4a574')  # 内耳阴影
        draw.rectangle([cx + 10, cy - 8, cx + 18, cy + 4], fill='#d4a574')
        
        # 脸（更圆润）
        for y in range(cy - 12, cy + 18, ps):
            for x in range(cx - 18, cx + 18, ps):
                if abs(x - cx) < 16 and abs(y - cy) < 12:
                    draw.rectangle([x, y, x + ps, y + ps], fill=color)
        
        # 大眼睛（可爱风格）
        draw.rectangle([cx - 12, cy - 4, cx - 4, cy + 6], fill='#000000')
        draw.rectangle([cx + 4, cy - 4, cx + 12, cy + 6], fill='#000000')
        draw.rectangle([cx - 10, cy - 2, cx - 6, cy + 2], fill='#ffffff')  # 高光
        draw.rectangle([cx + 6, cy - 2, cx + 10, cy + 2], fill='#ffffff')
        
        # 大鼻子
        draw.rectangle([cx - 5, cy + 6, cx + 5, cy + 12], fill='#333333')
        
        # 吐舌头（随机）
        if random.random() > 0.5:
            draw.rectangle([cx - 4, cy + 12, cx + 4, cy + 20], fill='#ff6b6b')
            draw.rectangle([cx - 2, cy + 16, cx + 2, cy + 22], fill='#ff4757')
    
    def _draw_rabbit(self, draw, cx, cy, ps, color):
        """绘制像素兔子（高密度）"""
        # 长耳朵（更可爱）
        draw.rectangle([cx - 16, cy - 36, cx - 4, cy - 10], fill=color)
        draw.rectangle([cx + 4, cy - 36, cx + 16, cy - 10], fill=color)
        draw.rectangle([cx - 12, cy - 32, cx - 6, cy - 16], fill='#ffb6c1')  # 内耳
        draw.rectangle([cx + 6, cy - 32, cx + 12, cy - 16], fill='#ffb6c1')
        
        # 圆脸（更圆润）
        for y in range(cy - 12, cy + 16, ps):
            for x in range(cx - 16, cx + 16, ps):
                if abs(x - cx) < 14 and abs(y - cy) < 12:
                    draw.rectangle([x, y, x + ps, y + ps], fill=color)
        
        # 超大眼睛（可爱风格）
        draw.rectangle([cx - 12, cy - 4, cx - 2, cy + 8], fill='#000000')
        draw.rectangle([cx + 2, cy - 4, cx + 12, cy + 8], fill='#000000')
        draw.rectangle([cx - 10, cy - 2, cx - 4, cy + 4], fill='#ffffff')  # 高光
        draw.rectangle([cx + 4, cy - 2, cx + 10, cy + 4], fill='#ffffff')
        
        # 小鼻子
        draw.rectangle([cx - 3, cy + 8, cx + 3, cy + 12], fill='#ffb6c1')
        
        # 大门牙（更明显）
        draw.rectangle([cx - 4, cy + 12, cx, cy + 18], fill='#ffffff')
        draw.rectangle([cx, cy + 12, cx + 4, cy + 18], fill='#ffffff')
        draw.rectangle([cx - 4, cy + 18, cx + 4, cy + 20], fill='#e0e0e0')  # 牙齿分隔线
    
    def _draw_bear(self, draw, cx, cy, ps, color):
        """绘制像素熊（高密度）"""
        # 圆耳朵（更大）
        draw.rectangle([cx - 18, cy - 16, cx - 6, cy - 6], fill=color)
        draw.rectangle([cx + 6, cy - 16, cx + 18, cy - 6], fill=color)
        draw.rectangle([cx - 14, cy - 14, cx - 8, cy - 8], fill='#d4a574')  # 内耳
        draw.rectangle([cx + 8, cy - 14, cx + 14, cy - 8], fill='#d4a574')
        
        # 大圆脸（更圆润）
        for y in range(cy - 12, cy + 20, ps):
            for x in range(cx - 20, cx + 20, ps):
                if abs(x - cx) < 18 and abs(y - cy) < 14:
                    draw.rectangle([x, y, x + ps, y + ps], fill=color)
        
        # 小眼睛（豆豆眼更可爱）
        draw.rectangle([cx - 10, cy - 4, cx - 4, cy + 2], fill='#000000')
        draw.rectangle([cx + 4, cy - 4, cx + 10, cy + 2], fill='#000000')
        
        # 大鼻子
        draw.rectangle([cx - 6, cy + 4, cx + 6, cy + 12], fill='#333333')
        draw.rectangle([cx - 2, cy + 12, cx + 2, cy + 16], fill='#333333')
        
        # 小嘴巴
        draw.rectangle([cx - 8, cy + 14, cx - 2, cy + 16], fill='#333333')
        draw.rectangle([cx + 2, cy + 14, cx + 8, cy + 16], fill='#333333')
    
    def _draw_fox(self, draw, cx, cy, ps, color):
        """绘制像素狐狸（高密度）"""
        # 尖耳朵（更大）
        draw.rectangle([cx - 18, cy - 24, cx - 6, cy - 8], fill=color)
        draw.rectangle([cx + 6, cy - 24, cx + 18, cy - 8], fill=color)
        draw.rectangle([cx - 16, cy - 22, cx - 10, cy - 14], fill='#ffffff')  # 白耳尖
        draw.rectangle([cx + 10, cy - 22, cx + 16, cy - 14], fill='#ffffff')
        draw.rectangle([cx - 14, cy - 18, cx - 10, cy - 12], fill='#333333')  # 黑耳尖
        draw.rectangle([cx + 10, cy - 18, cx + 14, cy - 12], fill='#333333')
        
        # 尖脸（更精细）
        for y in range(cy - 10, cy + 14, ps):
            for x in range(cx - 16, cx + 16, ps):
                width = 14 - (y - cy + 10) // 3
                if abs(x - cx) < width:
                    draw.rectangle([x, y, x + ps, y + ps], fill=color)
        
        # 眼睛（更大）
        draw.rectangle([cx - 12, cy - 4, cx - 4, cy + 6], fill='#000000')
        draw.rectangle([cx + 4, cy - 4, cx + 12, cy + 6], fill='#000000')
        
        # 尖鼻子
        draw.rectangle([cx - 3, cy + 8, cx + 3, cy + 14], fill='#333333')
    
    def _draw_panda(self, draw, cx, cy, ps, _):
        """绘制像素熊猫（高密度）"""
        # 黑眼圈（耳朵）
        draw.rectangle([cx - 20, cy - 16, cx - 6, cy - 4], fill='#000000')
        draw.rectangle([cx + 6, cy - 16, cx + 20, cy - 4], fill='#000000')
        
        # 白脸（更圆润）
        for y in range(cy - 12, cy + 16, ps):
            for x in range(cx - 18, cx + 18, ps):
                if abs(x - cx) < 16 and abs(y - cy) < 12:
                    draw.rectangle([x, y, x + ps, y + ps], fill='#ffffff')
        
        # 黑眼圈（眼睛周围，更大）
        draw.rectangle([cx - 14, cy - 8, cx - 2, cy + 6], fill='#000000')
        draw.rectangle([cx + 2, cy - 8, cx + 14, cy + 6], fill='#000000')
        
        # 眼睛（更大）
        draw.rectangle([cx - 10, cy - 4, cx - 4, cy + 4], fill='#ffffff')
        draw.rectangle([cx + 4, cy - 4, cx + 10, cy + 4], fill='#ffffff')
        draw.rectangle([cx - 8, cy - 2, cx - 6, cy + 2], fill='#000000')  # 瞳孔
        draw.rectangle([cx + 6, cy - 2, cx + 8, cy + 2], fill='#000000')
        
        # 黑鼻子
        draw.rectangle([cx - 4, cy + 6, cx + 4, cy + 12], fill='#000000')
        
        # 小嘴巴
        draw.rectangle([cx - 2, cy + 12, cx + 2, cy + 16], fill='#000000')
    
    def _draw_owl(self, draw, cx, cy, ps, color):
        """绘制像素猫头鹰（高密度）"""
        # 耳朵羽毛（更大）
        draw.rectangle([cx - 16, cy - 22, cx - 6, cy - 12], fill=color)
        draw.rectangle([cx + 6, cy - 22, cx + 16, cy - 12], fill=color)
        
        # 圆脸（更圆润）
        for y in range(cy - 14, cy + 16, ps):
            for x in range(cx - 18, cx + 18, ps):
                if abs(x - cx) < 16 and abs(y - cy) < 13:
                    draw.rectangle([x, y, x + ps, y + ps], fill=color)
        
        # 超大眼睛（眼圈）
        draw.rectangle([cx - 14, cy - 8, cx, cy + 8], fill='#ffffff')
        draw.rectangle([cx, cy - 8, cx + 14, cy + 8], fill='#ffffff')
        
        # 瞳孔（更大）
        eye_color = random.choice(['#ffd700', '#ffa500', '#ff6b00'])
        draw.rectangle([cx - 10, cy - 4, cx - 2, cy + 6], fill=eye_color)
        draw.rectangle([cx + 2, cy - 4, cx + 10, cy + 6], fill=eye_color)
        draw.rectangle([cx - 8, cy - 2, cx - 4, cy + 4], fill='#000000')
        draw.rectangle([cx + 4, cy - 2, cx + 8, cy + 4], fill='#000000')
        
        # 喙（更大）
        draw.rectangle([cx - 3, cy + 6, cx + 3, cy + 14], fill='#ff8c42')
    
    def _add_right_section(self, draw, agent_data):
        """添加右侧区域 - 包含详细任务要求"""
        right_x = 240  # 向右移动，增加右侧区域宽度
        section_y = 90
        
        # SOUL 标签（橙色）
        soul = agent_data.get('soul', '"Digital familiar navigating the void"')
        draw.rectangle([right_x, section_y, right_x + 70, section_y + 24],
                      fill=self.COLORS['primary'], outline=self.COLORS['border'], width=2)
        draw.text((right_x + 8, section_y + 5), "SOUL", fill='#ffffff', font=self.fonts['pixel'])
        draw.text((right_x + 82, section_y + 3), soul[:45], fill=self.COLORS['primary'], font=self.fonts['text'])
        
        # RESPONSIBILITIES 标签（黑色）
        resp_y = section_y + 42
        draw.rectangle([right_x, resp_y, right_x + 140, resp_y + 24],
                      fill=self.COLORS['border'], outline=self.COLORS['border'], width=2)
        draw.text((right_x + 8, resp_y + 5), "RESPONSIBILITIES", fill='#ffffff', font=self.fonts['pixel'])
        
        # 职责列表
        responsibilities = agent_data.get('responsibilities', [
            "Execute assigned tasks with precision",
            "Maintain communication with parent agent",
            "Report progress and blockers promptly",
        ])
        
        for i, bullet in enumerate(responsibilities[:3]):
            y = resp_y + 30 + (i * 20)
            text = bullet[:58]  # 增加可显示字符数
            draw.text((right_x + 8, y), f"▸ {text}", fill=self.COLORS['border'], font=self.fonts['small'])
        
        # 输出要求 - 格式标签
        out_y = resp_y + 100
        draw.rectangle([right_x, out_y, right_x + 100, out_y + 24],
                      fill='#666666', outline=self.COLORS['border'], width=2)
        draw.text((right_x + 8, out_y + 5), "OUTPUT REQ", fill='#ffffff', font=self.fonts['pixel'])
        
        output_formats = agent_data.get('output_formats', 'MARKDOWN | JSON | TXT')
        draw.text((right_x + 108, out_y + 5), output_formats, 
                 fill=self.COLORS['border'], font=self.fonts['small'])
        
        # 输出要求 - 具体任务要求
        task_req_y = out_y + 32
        task_requirements = agent_data.get('task_requirements', [
            "1. Analyze code structure and dependencies",
            "2. Provide detailed line count statistics",
            "3. Report top 5 largest files",
        ])
        
        draw.text((right_x, task_req_y), "任务要求:", 
                 fill=self.COLORS['primary'], font=self.fonts['small'])
        
        for i, req in enumerate(task_requirements[:3]):
            y = task_req_y + 20 + (i * 18)
            text = req[:55]  # 增加可显示字符数
            draw.text((right_x + 8, y), f"• {text}", fill=self.COLORS['secondary'], font=self.fonts['small'])
        
        # 垂直分隔线（左侧）
        draw.line([(210, 80), (210, self.height - 80)], fill=self.COLORS['divider'], width=2)
    
    def _add_tilted_pixel_badge(self, draw, agent_data):
        """右侧装饰区域 - 已移除"""
        pass
    
    def _generate_qr_code(self, url="https://github.com/MuseLinn/fis-architecture", size=50):
        """生成QR码（如果qrcode模块不可用则绘制类似QR码的图案）"""
        if HAS_QRCODE:
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=3,
                border=1,
            )
            qr.add_data(url)
            qr.make(fit=True)
            
            qr_img = qr.make_image(fill_color="black", back_color="white")
            qr_img = qr_img.convert('RGB')
            qr_img = qr_img.resize((size, size), Image.Resampling.NEAREST)
            return qr_img
        
        # 没有 qrcode 模块时，绘制类似 QR 码的像素图案
        qr_img = Image.new('RGB', (size, size), 'white')
        draw = ImageDraw.Draw(qr_img)
        
        # 绘制三个定位角（类似QR码的结构）
        box_size = size // 7
        
        # 左上角定位图案
        draw.rectangle([0, 0, box_size*3, box_size*3], fill='black', outline='white', width=2)
        draw.rectangle([box_size, box_size, box_size*2, box_size*2], fill='white')
        draw.rectangle([box_size+3, box_size+3, box_size*2-3, box_size*2-3], fill='black')
        
        # 右上角定位图案
        draw.rectangle([size-box_size*3, 0, size, box_size*3], fill='black', outline='white', width=2)
        draw.rectangle([size-box_size*2, box_size, size-box_size, box_size*2], fill='white')
        draw.rectangle([size-box_size*2+3, box_size+3, size-box_size-3, box_size*2-3], fill='black')
        
        # 左下角定位图案
        draw.rectangle([0, size-box_size*3, box_size*3, size], fill='black', outline='white', width=2)
        draw.rectangle([box_size, size-box_size*2, box_size*2, size-box_size], fill='white')
        draw.rectangle([box_size+3, size-box_size*2+3, box_size*2-3, size-box_size-3], fill='black')
        
        # 中间随机填充一些像素
        import random
        random.seed(url)
        for y in range(box_size*3, size-box_size*3, 4):
            for x in range(box_size*3, size, 4):
                if random.random() > 0.5:
                    draw.rectangle([x, y, x+3, y+3], fill='black')
        
        return qr_img
    def _add_footer(self, draw, agent_data, card_img):
        """添加底部区域"""
        footer_y = self.height - 65
        
        # 黑色背景底栏
        draw.rectangle([3, footer_y, self.width - 3, self.height - 12],
                      fill=self.COLORS['border'])
        
        # 条形码
        bar_x = 30
        bar_width = 2
        bar_spacing = 2
        for i in range(35):
            draw.rectangle([bar_x, footer_y + 8, bar_x + bar_width, footer_y + 30], fill='#ffffff')
            bar_x += bar_width + bar_spacing
        
        # 条形码ID
        barcode_id = agent_data.get('barcode_id', f"OC-2025-{agent_data.get('role', 'AGENT')[:4].upper()}-001")
        draw.text((30, footer_y + 35), barcode_id, fill='#666666', font=self.fonts['small'])
        
        # 状态指示器
        status = agent_data.get('status', 'PENDING')
        status_color = self.COLORS['active'] if status == 'ACTIVE' else '#ff4d00'
        status_x = 280
        draw.ellipse([status_x, footer_y + 12, status_x + 12, footer_y + 24], 
                    fill=status_color, outline='#ffffff', width=1)
        draw.text((status_x + 18, footer_y + 12), status, fill='#ffffff', font=self.fonts['pixel'])
        
        # 有效期
        valid_until = agent_data.get('valid_until', 
                                     (datetime.now() + timedelta(days=365)).strftime('%Y-%m-%d'))
        draw.text((self.width - 200, footer_y + 12), f"VALID UNTIL: {valid_until}", 
                 fill='#666666', font=self.fonts['small'])
        
        # 右下角QR码（GitHub Repo链接）
        qr_x, qr_y = self.width - 60, footer_y + 8
        try:
            qr_img = self._generate_qr_code("https://github.com/MuseLinn/fis-architecture", size=45)
            # 粘贴QR码到底部区域
            card_img.paste(qr_img, (qr_x, qr_y))
        except Exception as e:
            # 备用：绘制简单的像素图案
            for i in range(5):
                for j in range(5):
                    if (i + j) % 2 == 0:
                        draw.rectangle([qr_x + i * 8, qr_y + j * 8, qr_x + i * 8 + 6, qr_y + j * 8 + 6], 
                                      fill='#ffffff')


def generate_badge_with_task(agent_name, role, task_desc, task_requirements, output_dir=None):
    """
    便捷函数：生成带详细任务要求的工卡
    
    Args:
        agent_name: 子代理名称
        role: 角色 (WORKER/RESEARCHER/REVIEWER/FORMATTER)
        task_desc: 任务描述
        task_requirements: 任务输出要求列表
        output_dir: 输出目录
    """
    generator = BadgeGenerator(output_dir)
    
    # 生成唯一ID
    timestamp = datetime.now()
    agent_id = f"CYBERMAO-SA-{timestamp.year}-{timestamp.strftime('%m%d%H%M')}"
    
    agent_data = {
        'name': agent_name,
        'id': agent_id,
        'role': role,
        'task_id': f"#{role[:4].upper()}-{timestamp.strftime('%m%d')}",
        'soul': f'"{task_desc[:30]}..."' if len(task_desc) > 30 else f'"{task_desc}"',
        'responsibilities': [
            "Execute task with precision and quality",
            "Report progress within deadline",
            "Follow FIS 3.1 protocol standards",
        ],
        'output_formats': 'MARKDOWN | JSON | TXT',
        'task_requirements': task_requirements,
        'barcode_id': f"OC-{timestamp.year}-{role[:4].upper()}-{timestamp.strftime('%m%d')}",
        'status': 'PENDING',
    }
    
    return generator.create_badge(agent_data)


def generate_multi_badge(cards_data, output_name=None):
    """
    生成多工牌拼接图 (2x2 网格或垂直排列)
    
    Args:
        cards_data: [{'agent_name': 'Worker-1', 'role': 'worker', 'task_desc': '...', 'task_requirements': [...]}, ...]
        output_name: 输出文件名
    
    Returns:
        拼接后的图片路径
    """
    from PIL import Image
    
    generator = BadgeGenerator()
    
    # 生成单个工牌
    badge_images = []
    for card in cards_data:
        agent_data = {
            'name': card['agent_name'],
            'id': f"CYBERMAO-SA-{datetime.now().year}-{datetime.now().strftime('%m%d%H%M')}",
            'role': card['role'],
            'task_id': f"#{card['role'][:4].upper()}-{datetime.now().strftime('%m%d')}",
            'soul': f'"{card["task_desc"][:30]}..."' if len(card["task_desc"]) > 30 else f'"{card["task_desc"]}"',
            'responsibilities': [
                "Execute task with precision and quality",
                "Report progress within deadline",
                "Follow FIS 3.1 protocol standards",
            ],
            'output_formats': 'MARKDOWN | JSON | TXT',
            'task_requirements': card.get('task_requirements', ['Report.md']),
            'barcode_id': f"OC-{datetime.now().year}-{card['role'][:4].upper()}-{datetime.now().strftime('%m%d')}",
            'status': 'PENDING',
        }
        badge_path = generator.create_badge(agent_data)
        badge_images.append(Image.open(badge_path))
    
    # 拼接图片
    n = len(badge_images)
    if n == 0:
        return None
    
    # 获取单张尺寸
    w, h = badge_images[0].size
    
    # 决定布局: 2x2 网格或垂直排列
    if n <= 2:
        # 垂直排列
        total_h = h * n
        collage = Image.new('RGB', (w, total_h), (245, 245, 240))
        for i, img in enumerate(badge_images):
            collage.paste(img, (0, i * h))
    elif n <= 4:
        # 2x2 网格
        cols = 2
        rows = (n + 1) // 2
        total_w = w * cols
        total_h = h * rows
        collage = Image.new('RGB', (total_w, total_h), (245, 245, 240))
        for i, img in enumerate(badge_images):
            row = i // cols
            col = i % cols
            collage.paste(img, (col * w, row * h))
    else:
        # 超过4张，垂直排列
        total_h = h * n
        collage = Image.new('RGB', (w, total_h), (245, 245, 240))
        for i, img in enumerate(badge_images):
            collage.paste(img, (0, i * h))
    
    # 保存
    output_dir = Path.home() / ".openclaw" / "output" / "badges"
    output_dir.mkdir(parents=True, exist_ok=True)
    
    if output_name is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_name = f"badge_multi_{timestamp}.png"
    
    output_path = output_dir / output_name
    collage.save(output_path, 'PNG', quality=95)
    print(f"✅ Multi-badge collage: {output_path}")
    
    return str(output_path)


if __name__ == "__main__":
    # 测试生成工卡
    print("=== FIS 3.1 Badge Generator v7.0 ===")
    
    # 示例：统计代码行数任务
    badge_path = generate_badge_with_task(
        agent_name="CodeStats-001",
        role="RESEARCHER",
        task_desc="统计 workspace 下所有 Python 文件的行数",
        task_requirements=[
            "1. Find all .py files recursively",
            "2. Count lines for each file",
            "3. Report top 5 largest files",
            "4. Calculate total line count",
        ]
    )
    
    print(f"✅ Badge generated: {badge_path}")
```

### lib/fis_config.py

```python
"""
FIS Configuration - Shared hub path configuration
共享中心路径配置 - 可自定义
"""

from pathlib import Path

# Default shared hub name - can be customized
# Users can change this to their project name
DEFAULT_SHARED_HUB_NAME = "fis-hub"

# Or use a more descriptive name for your project:
# DEFAULT_SHARED_HUB_NAME = "my-project-hub"
# DEFAULT_SHARED_HUB_NAME = "research-center"
# DEFAULT_SHARED_HUB_NAME = "team-collaboration"

def get_shared_hub_path(hub_name: str = None) -> Path:
    """
    Get the shared hub path
    
    Args:
        hub_name: Custom hub name. If None, uses DEFAULT_SHARED_HUB_NAME
    
    Returns:
        Path to shared hub directory
    """
    name = hub_name or DEFAULT_SHARED_HUB_NAME
    return Path.home() / ".openclaw" / name

def set_shared_hub_name(name: str):
    """
    Set the shared hub name for this session
    
    Args:
        name: Name of the shared hub directory
    """
    global DEFAULT_SHARED_HUB_NAME
    DEFAULT_SHARED_HUB_NAME = name

# For backward compatibility - will be deprecated
LEGACY_SHARED_HUB = Path.home() / ".openclaw" / "fis-hub"
```

### lib/fis_lifecycle.py

```python
#!/usr/bin/env python3
"""
FIS Lifecycle - Clean version without personal data
"""

import json
import os
import sys
import argparse
from datetime import datetime

class FISLifecycle:
    """Ticket lifecycle management - no external calls, no personal data"""
    
    def __init__(self, hub_path=None):
        self.hub_path = hub_path or os.path.expanduser("~/.openclaw/fis-hub")
        self.tickets_dir = os.path.join(self.hub_path, "tickets")
        self.active_dir = os.path.join(self.tickets_dir, "active")
        self.completed_dir = os.path.join(self.tickets_dir, "completed")
        
        # Ensure directories exist
        for d in [self.active_dir, self.completed_dir]:
            os.makedirs(d, exist_ok=True)
    
    def create_ticket(self, agent, task, role="worker"):
        """Create a new ticket - no external notifications"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        ticket_id = f"TASK_{timestamp}_{agent.upper()}"
        
        ticket = {
            "ticket_id": ticket_id,
            "agent_id": agent,
            "role": role,
            "task": task,
            "status": "active",
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        }
        
        filepath = os.path.join(self.active_dir, f"{ticket_id}.json")
        with open(filepath, 'w') as f:
            json.dump(ticket, f, indent=2)
        
        print(f"✓ Created: {filepath}")
        return ticket_id
    
    def complete_ticket(self, ticket_id):
        """Move ticket to completed"""
        src = os.path.join(self.active_dir, f"{ticket_id}.json")
        dst = os.path.join(self.completed_dir, f"{ticket_id}.json")
        
        if not os.path.exists(src):
            print(f"✗ Not found: {src}")
            return False
        
        # Update status
        with open(src, 'r') as f:
            ticket = json.load(f)
        ticket['status'] = 'completed'
        ticket['updated_at'] = datetime.now().isoformat()
        
        with open(src, 'w') as f:
            json.dump(ticket, f, indent=2)
        
        os.rename(src, dst)
        print(f"✓ Completed: {dst}")
        return True
    
    def list_active(self):
        """List active tickets"""
        tickets = []
        for f in os.listdir(self.active_dir):
            if f.endswith('.json'):
                with open(os.path.join(self.active_dir, f)) as fp:
                    tickets.append(json.load(fp))
        return tickets

def main():
    parser = argparse.ArgumentParser(description='FIS Lifecycle')
    subparsers = parser.add_subparsers(dest='command')
    
    # Create
    create_parser = subparsers.add_parser('create', help='Create ticket')
    create_parser.add_argument('--agent', required=True)
    create_parser.add_argument('--task', required=True)
    create_parser.add_argument('--role', default='worker')
    
    # Complete
    complete_parser = subparsers.add_parser('complete', help='Complete ticket')
    complete_parser.add_argument('--ticket-id', required=True)
    
    # List
    list_parser = subparsers.add_parser('list', help='List active tickets')
    
    args = parser.parse_args()
    
    fis = FISLifecycle()
    
    if args.command == 'create':
        fis.create_ticket(args.agent, args.task, args.role)
    elif args.command == 'complete':
        fis.complete_ticket(args.ticket_id)
    elif args.command == 'list':
        tickets = fis.list_active()
        for t in tickets:
            task = t.get('task', '')
            if isinstance(task, dict):
                task = task.get('description', '')
            print(f"{t['ticket_id']}: {str(task)[:50]}...")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
```

### lib/fis_subagent_tool.py

```python
#!/usr/bin/env python3
"""
FIS 3.2.0 SubAgent 自动化工具
简化版 - 不包含复杂生命周期管理
"""

import json
import os
import sys
import subprocess
from datetime import datetime
from pathlib import Path

# 路径配置
WORKSPACE = Path.home() / ".openclaw" / "workspace"
SHARED_HUB = Path.home() / ".openclaw" / "fis-hub"
BADGE_GENERATOR = WORKSPACE / "skills" / "fis-architecture" / "lib" / "badge_generator_v7.py"
TICKETS_DIR = SHARED_HUB / "tickets"

def create_ticket(agent_id, task_name, role="worker", parent="cybermao"):
    """创建任务工牌（Ticket 文件）"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    ticket_id = f"TASK_{parent.upper()}_{timestamp}_{agent_id}_{task_name[:20]}"
    
    ticket_data = {
        "ticket_id": ticket_id,
        "agent_id": agent_id,
        "parent": parent,
        "role": role,
        "task": task_name,
        "status": "pending",
        "created_at": datetime.now().isoformat(),
        "completed_at": None
    }
    
    # 保存到 active
    ticket_path = TICKETS_DIR / "active" / f"{ticket_id}.json"
    ticket_path.write_text(json.dumps(ticket_data, indent=2, ensure_ascii=False))
    
    return ticket_id, ticket_path

def generate_badge(ticket_id, agent_name, role="worker", parent="cybermao", task_desc="Test Task"):
    """生成工牌图片"""
    if not BADGE_GENERATOR.exists():
        print(f"❌ Badge generator not found: {BADGE_GENERATOR}")
        return None
    
    # 创建临时 Python 脚本调用 badge_generator_v7
    badge_script = f"""
import sys
sys.path.insert(0, '{BADGE_GENERATOR.parent}')
from badge_generator_v7 import generate_badge_with_task

output = generate_badge_with_task(
    agent_name='{agent_name}',
    role='{role}',
    task_desc='{task_desc}',
    task_requirements=['Execute task with precision', 'Report progress within deadline', 'Follow FIS 3.1 protocol'],
    output_dir=None
)
print(f"✅ Badge: {{output}}")
"""
    
    try:
        result = subprocess.run(
            [sys.executable, "-c", badge_script],
            capture_output=True,
            text=True,
            timeout=30
        )
        print(result.stdout)
        if result.stderr:
            print(f"⚠️ {result.stderr}")
        return True
    except Exception as e:
        print(f"❌ Badge generation failed: {e}")
        return None

def complete_ticket(ticket_id):
    """完成任务并归档"""
    active_path = TICKETS_DIR / "active" / f"{ticket_id}.json"
    completed_path = TICKETS_DIR / "completed" / f"{ticket_id}.json"
    
    if not active_path.exists():
        print(f"⚠️ Ticket not found in active: {ticket_id}")
        return False
    
    # 读取并更新状态
    ticket = json.loads(active_path.read_text())
    ticket["status"] = "completed"
    ticket["completed_at"] = datetime.now().isoformat()
    
    # 移动到 completed
    completed_path.write_text(json.dumps(ticket, indent=2, ensure_ascii=False))
    active_path.unlink()
    
    print(f"✅ Ticket archived: {ticket_id}")
    return True

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="FIS 3.2.0 SubAgent Tool")
    parser.add_argument("action", choices=["create", "badge", "complete", "full"])
    parser.add_argument("--agent", default="test-agent")
    parser.add_argument("--task", default="Test Task")
    parser.add_argument("--role", default="worker")
    parser.add_argument("--parent", default="cybermao")
    parser.add_argument("--ticket-id", help="For complete action")
    
    args = parser.parse_args()
    
    if args.action == "create":
        ticket_id, path = create_ticket(args.agent, args.task, args.role, args.parent)
        print(f"✅ Created: {ticket_id}")
        print(f"📁 Path: {path}")
    
    elif args.action == "badge":
        generate_badge(args.ticket_id or f"TEST-{datetime.now().strftime('%Y%m%d')}", 
                      args.agent, args.role, args.parent)
    
    elif args.action == "complete":
        if not args.ticket_id:
            print("❌ --ticket-id required")
            sys.exit(1)
        complete_ticket(args.ticket_id)
    
    elif args.action == "full":
        # 完整流程
        ticket_id, path = create_ticket(args.agent, args.task, args.role, args.parent)
        print(f"✅ Created ticket: {ticket_id}")
        generate_badge(ticket_id, args.agent, args.role, args.parent)
        print("🚀 Ready to spawn subagent via sessions_spawn")
        print(f"   After completion, run: python3 {__file__} complete --ticket-id {ticket_id}")
```

### lib/multi_worker_demo.py

```python
#!/usr/bin/env python3
"""
FIS 3.2.0 多 Worker + Reviewer 工作流示例
演示复杂任务的分解与并行执行
"""

import json
import subprocess
import sys
from pathlib import Path

# 添加 lifecycle 模块路径
sys.path.insert(0, str(Path.home() / ".openclaw" / "workspace" / "skills" / "fis-architecture" / "lib"))
from fis_lifecycle import SubAgentLifecycle

def multi_worker_workflow():
    """
    多 Worker 并行任务示例：
    - Worker-1: 研究 MCP 扩展
    - Worker-2: 研究 QMD 内存
    - Worker-3: 研究 Session 概念
    - Reviewer: 汇总三个报告
    """
    
    lifecycle = SubAgentLifecycle("cybermao")
    
    print("=" * 60)
    print("🚀 FIS 3.2.0 多 Worker + Reviewer 工作流")
    print("=" * 60)
    
    # ========== Phase 1: 创建 3 个 Worker 任务 ==========
    print("\n📋 Phase 1: 创建 Worker 任务")
    
    workers = []
    worker_configs = [
        {
            "agent_name": "Worker-MCP",
            "task_desc": "研究 MCP (Model Context Protocol) 协议：AI能力扩展机制、核心组件、使用场景",
            "role": "worker",
            "outputs": ["mcp研究.md", "关键发现.json"],
            "url": "https://www.nodeseek.com/post-607748-1"
        },
        {
            "agent_name": "Worker-QMD",
            "task_desc": "研究 OpenClaw QMD 内存系统：混合搜索机制、三重回溯、配置方法",
            "role": "worker",
            "outputs": ["qmd研究.md", "关键发现.json"],
            "url": "https://www.josecasanova.com/blog/openclaw-qmd-memory"
        },
        {
            "agent_name": "Worker-Session",
            "task_desc": "研究 OpenClaw Session 概念：会话生命周期、DM隔离模式、安全设计",
            "role": "worker",
            "outputs": ["session研究.md", "关键发现.json"],
            "url": "https://docs.openclaw.ai/concepts/session"
        }
    ]
    
    for config in worker_configs:
        ticket_id, task = lifecycle.create_task(
            agent_name=config["agent_name"],
            task_desc=config["task_desc"],
            role=config["role"],
            output_requirements=config["outputs"],
            deadline_days=1
        )
        workers.append({
            "name": config["agent_name"],
            "ticket": ticket_id,
            "url": config["url"],
            "role": config["role"],
            "task_desc": config["task_desc"],
            "outputs": config["outputs"]
        })
    
    print(f"\n✅ 已创建 {len(workers)} 个 Worker 任务")
    
    # ========== Phase 1.5: 生成拼接工牌并发送 ==========
    print("\n🎨 Phase 1.5: 生成多工牌拼接图")
    
    # 导入拼接功能
    sys.path.insert(0, str(Path.home() / ".openclaw" / "workspace" / "skills" / "fis-architecture" / "lib"))
    from badge_generator_v7 import generate_multi_badge
    
    cards_data = [
        {
            "agent_name": w["name"],
            "role": w["role"],
            "task_desc": w["task_desc"],
            "task_requirements": w["outputs"]
        }
        for w in workers
    ]
    
    multi_badge_path = generate_multi_badge(cards_data, "multi_worker_badges.png")
    print(f"✅ 拼接工牌: {multi_badge_path}")
    
    # 发送到 WhatsApp
    print("\n📱 发送拼接工牌到 WhatsApp...")
    allowed_dir = Path.home() / ".openclaw" / "workspace" / "output"
    allowed_dir.mkdir(parents=True, exist_ok=True)
    
    import shutil
    dst = allowed_dir / "multi_worker_badges.png"
    shutil.copy2(multi_badge_path, dst)
    
    # 使用 openclaw CLI 发送
    send_cmd = [
        "openclaw", "message", "send",
        "--channel", "whatsapp",
        "--target", "+8618009073880",
        "--media", str(dst),
        "--message", f"🎫 多 Worker 任务工牌 ({len(workers)}个)\n任务: 并行研究 MCP/QMD/Session\n点击放大查看各Worker任务详情"
    ]
    try:
        subprocess.run(send_cmd, capture_output=True, text=True, timeout=30)
        print("✅ 拼接工牌已发送!")
    except Exception as e:
        print(f"📱 发送命令: {' '.join(send_cmd)}")
    
    # ========== Phase 2: 并行启动 Workers ==========
    print("\n🔄 Phase 2: 并行启动 Workers")
    
    for w in workers:
        print(f"\n  📤 Spawning {w['name']}...")
        print(f"     Ticket: {w['ticket']}")
        print(f"     Target: {w['url']}")
        # 实际使用时调用 sessions_spawn
        # sessions_spawn(task=..., label=w['name'])
    
    # ========== Phase 3: 等待 Workers 完成 ==========
    print("\n⏳ Phase 3: 等待所有 Workers 完成...")
    print("   (实际场景中，等待所有子代理返回)")
    
    # ========== Phase 4: 创建 Reviewer 任务 ==========
    print("\n🔍 Phase 4: 创建 Reviewer 汇总任务")
    
    reviewer_ticket, reviewer_task = lifecycle.create_task(
        agent_name="Reviewer-Master",
        task_desc="汇总三个Worker的研究报告，生成综合分析与对比",
        role="reviewer",
        output_requirements=["综合分析.md", "对比图表.png", "执行摘要.json"],
        deadline_days=1
    )
    
    print(f"\n✅ Reviewer 任务已创建")
    print(f"   Ticket: {reviewer_ticket}")
    
    # ========== Phase 5: 输出工作流信息 ==========
    print("\n" + "=" * 60)
    print("📊 工作流摘要")
    print("=" * 60)
    
    workflow = {
        "workflow_id": f"WF_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
        "workers": workers,
        "reviewer": {
            "name": "Reviewer-Master",
            "ticket": reviewer_ticket
        },
        "status": "pending"
    }
    
    for i, w in enumerate(workers, 1):
        print(f"\n  Worker-{i}: {w['name']}")
        print(f"    🎫 {w['ticket']}")
        print(f"    🌐 {w['url']}")
    
    print(f"\n  Reviewer: Reviewer-Master")
    print(f"    🎫 {reviewer_ticket}")
    
    print("\n" + "=" * 60)
    print("💡 使用命令:")
    print("=" * 60)
    print("\n# 启动 Workers:")
    for w in workers:
        print(f"sessions_spawn(task='研究 {w['url']}', label='{w['name']}')")
    
    print("\n# Workers 完成后，验证交付物:")
    for w in workers:
        print(f"fis_lifecycle verify --ticket-id {w['ticket']}")
    
    print("\n# 完成 Workers:")
    for w in workers:
        print(f"fis_lifecycle complete --ticket-id {w['ticket']}")
    
    print("\n# 启动 Reviewer:")
    print(f"sessions_spawn(task='汇总分析', label='Reviewer-Master')")
    
    print("\n# 完成 Reviewer:")
    print(f"fis_lifecycle complete --ticket-id {reviewer_ticket}")
    
    return workflow


if __name__ == "__main__":
    from datetime import datetime
    workflow = multi_worker_workflow()
```

### package.json

```json
{
  "name": "fis-architecture",
  "version": "3.2.6",
  "description": "Federal Intelligence System (FIS) 3.2 Lite - Simplified multi-agent workflow framework. FIS manages workflow (tickets), QMD manages content. No initialization required.",
  "author": "CyberMao",
  "tags": ["fis", "multi-agent", "workflow", "tickets", "qmd", "badge", "simplified"],
  "type": "core-infrastructure",
  "requirements": {
    "python": ">=3.10",
    "dependencies": ["Pillow>=9.0.0", "qrcode>=7.0"]
  },
  "entry_points": {
    "badge": "lib/badge_generator_v7.py",
    "docs": "SKILL.md"
  },
  "compatibility": {
    "openclaw": ">=2026.2.15",
    "models": ["kimi-coding/k2p5", "github-copilot/gpt-5-mini"]
  },
  "repository": {
    "type": "git",
    "url": "https://github.com/MuseLinn/fis-architecture"
  },
  "license": "MIT"
}
```

### skill.json

```json
{
  "name": "fis-architecture",
  "version": "3.2.11",
  "description": "FIS - Multi-agent workflow with JSON tickets (clean, no personal data)",
  "author": "CyberMao",
  "license": "MIT",
  "keywords": ["fis", "multi-agent", "workflow", "tickets"],
  "homepage": "https://github.com/MuseLinn/fis-architecture",
  "repository": {
    "type": "git",
    "url": "https://github.com/MuseLinn/fis-architecture.git"
  },
  "main": "SKILL.md",
  "files": ["SKILL.md", "lib/", "examples/"],
  "engines": {"python": ">=3.10"},
  "dependencies": {
    "pillow": ">=9.0.0 (optional)"
  },
  "openclaw": {
    "minVersion": "2026.2.15",
    "skillType": "architecture"
  }
}
```

