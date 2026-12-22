---
name: backstage
description: "Anti-drift protocol script. Ensures parity between docs and system. Triggers: 'bom dia PROJECT' / 'good morning PROJECT' (load project context with health checks)"
type: public
version: 1.0.2
status: production
author: nonlinear
license: MIT
requires:
  - https://github.com/nonlinear/backstage
dependencies:
  - bash
  - awk
  - sed
  - git
---

# Backstage Skill

**Nickname:** `backstage:`

**Objective:** Universal project status management for AI-assisted development. Ensures documentation matches reality before every commit.

---

## ⚠️ Security Notice

**This is an admin tool with elevated privileges:**

- **Executes checks from global path** (`$HOME/Documents/backstage/backstage/checks/global/`)
- **Pulls remote code** from GitHub (https://github.com/nonlinear/backstage)
- **Modifies project files** (README, ROADMAP, CHANGELOG with mermaid diagrams)
- **Rsyncs updates** when using `update backstage` trigger

**Intended for:**
- Personal use (you control the upstream repo)
- Trusted teams (shared backstage protocol repo)

**Not recommended for:**
- Untrusted third-party projects
- Public/open-source projects with unknown contributors

**Mitigations in place:**
- User confirmation before applying updates
- Git history (all changes committed, revertable)
- Symlink detection (admin mode auto-updates)

**Use at your own risk.** Review `update-backstage.sh` and `checks.sh` before running.

---

## 🔴 Why This Skill Exists (Anti-Drift)

**Backstage-skill = ANTI-DRIFT:**
- ✅ Force context awareness (project/epic)
- ✅ Health checks prevent chaos
- ✅ Architecture-first workflow
- ✅ Roadmap visibility = no surprises

**WITHOUT IT:**  
Work happens outside backstage → drift → broken trust → triple metabolic cost

**WITH IT:**  
"good morning X" → automatic context load → work inside boundaries → paridade maintained

---

**The Metabolic Cost Problem:**

Without backstage, delegation costs **triple**:
1. The work itself
2. Explicating methodology (ethics, preferences, protocols)
3. Defining WHERE that learning gets stored (VISION? SOUL? SKILL? memory?)

This is **exhausting** for the human.

**Investment is worth it ONLY IF plateau is reached:**
- Human teaches ONCE → AI internalizes
- Each session: READ context files → act according to ethics
- Each session: LESS explanation needed
- Plateau = Human delegates, AI executes without supervision

**This skill enforces stabilization.**  
Force context awareness (project/epic/design architecture) to prevent drift.  
**3x work becomes 1x work.**

---

## Policies & Checks Enforcement

**Backstage-skill enforces ALL rules in checks/ (deterministic + interpretive, global + local).**

### Enforcement Model

```mermaid
flowchart TD
    READ_CHK["Read checks/<br/>global + local<br/>[Deterministic .sh + Interpretive .md]"]
    
    CONFLICT{Conflict?}
    MERGE[Merge compatible rules]
    LOCAL[Local wins]
    
    AI["AI interprets .md checks<br/>[Contextual enforcement]"]
    SH["Bash executes .sh checks<br/>[Deterministic validation]"]
    
    AI_ACT[✅ Enforce or discuss]
    AI_AMBIG[⚠️ Ask user]
    
    SH_OK[✅ All checks pass]
    SH_FAIL[❌ Checks failed]
    
    REPORT["Report:<br/>📋 Interpretive (always ✅)<br/>🔍 Deterministic (✅/❌)"]
    
    READ_CHK --> CONFLICT
    CONFLICT -->|No| MERGE
    CONFLICT -->|Yes| LOCAL
    MERGE --> AI
    MERGE --> SH
    LOCAL --> AI
    LOCAL --> SH
    
    AI -->|Clear| AI_ACT
    AI -->|Ambiguous| AI_AMBIG
    
    SH -->|Pass| SH_OK
    SH -->|Fail| SH_FAIL
    
    AI_ACT --> REPORT
    AI_AMBIG --> REPORT
    SH_OK --> REPORT
    SH_FAIL --> REPORT
```

**Two enforcement domains:**

1. **Checks (Interpretive)**
   - `checks/global/*.md` = Universal workflow rules
   - `checks/local/*.md` = Project-specific overrides
   - **Enforced by:** AI (reads markdown, interprets context, acts)
   - **Always pass:** AI reads, understands, will act accordingly

2. **Checks (Deterministic)**
   - `checks/global/*.sh` = Universal validation tests
   - `checks/local/*.sh` = Project-specific tests
   - **Enforced by:** Bash (executes shell scripts, exit codes)
   - **Pass or fail:** ✅ (exit 0) or ❌ (exit non-zero)

**Polycentric governance:**
- Global + local rules coexist
- Local wins on conflict
- AI merges when compatible

**Report format:**

```
📋 Interpretive checks:
  ✅ checks/global/branch-workflow.md (read)
  ✅ checks/global/commit-style.md (read)
  ✅ checks/local/dogfooding.md (read)

🔍 Checks (deterministic):
  ✅ checks/global/navigation-block-readme.sh
  ✅ checks/global/semver-changelog.sh
  ❌ checks/local/pre-merge-tasks.sh (incomplete tasks)
```

**Self-contained:** All prompts in SKILL.md (no external prompt files needed).

---

## Mermaid Diagram Generation (Interpretive)

**Purpose:** Automatically generate + propagate ROADMAP diagram to all backstage files.

**Workflow:**

1. **Parse ROADMAP.md** (deterministic - SH):
   ```bash
   parse-roadmap.sh backstage/ROADMAP.md
   # Output: version|status_emoji|name
   ```

2. **Read checks/ diagram rules** (interpretive - AI):
   - `checks/global/navigation-block.md` defines default format (linear graph, all epics, sequential)
   - `checks/local/*.md` can override (gantt, flowchart, or `diagram: none`)
   - Local wins on conflict

3. **Generate mermaid** (interpretive - AI):
   - Apply checks/ rules to parsed data
   - Create mermaid syntax matching specification
   - Example (default):
     ```mermaid
     graph LR
         A[🏗️ v0.1.0 Active Epic] --> B[📋 v0.2.0 Backlog Epic]
     ```

4. **Propagate to all files** (deterministic - SH):
   - Insert after `> 🤖` marker
   - README.md, ROADMAP.md, CHANGELOG.md
   - Remove old diagrams (anti-drift)

**AI Prompt (when running backstage-start/end):**

> Read checks/global/navigation-block.md and checks/local/*.md for diagram rules.
> Run `parse-roadmap.sh` to extract epics.
> Generate mermaid diagram following checks/ rules (prefer local over global).
> Insert diagram after navigation block (`> 🤖`) in all backstage files.
> If local checks say `diagram: none`, skip generation.

**Tools:**
- `parse-roadmap.sh` - Extract version|status|name from ROADMAP.md
- `checks/` - Diagram format rules (type, include/exclude logic, status mapping)

---

## Polycentric Governance (How It Works)

```mermaid
flowchart TD
    GLOBAL_POL[checks/global/*.md<br/>Universal rules]
    LOCAL_POL[checks/local/*.md<br/>Project-specific overrides]
    
    GLOBAL_CHK[checks/global/*.sh<br/>Universal tests]
    LOCAL_CHK[checks/local/*.sh<br/>Project-specific tests]
    
    AI[AI reads checks/]
    BASH[Bash executes checks/]
    CONFLICT{Conflict?}
    
    GLOBAL_POL --> AI
    LOCAL_POL --> AI
    GLOBAL_CHK --> BASH
    LOCAL_CHK --> BASH
    
    AI --> CONFLICT
    CONFLICT -->|Yes| LOCAL_POL
    CONFLICT -->|No| MERGE[Merge rules]
    
    MERGE --> ACTION[Execute workflow]
    LOCAL_POL --> ACTION
    BASH --> ACTION
```

**This skill enforces polycentric governance:**
- Reads ALL `checks/**/*.md` files (global + local)
- Executes ALL `checks/**/*.sh` files (global + local)
- Merges checks when compatible
- Prefers local checks on conflict
- Reports deterministic check results (pass/fail)

**Triggered by:** "good morning", "good night", "backstage start/end", "update backstage"

---

## Workflow Diagram

```mermaid
flowchart TD
    START["Trigger 1️⃣<br/>[SH]"]
    MODE{"Session mode?"}
    
    %% Common enforcement module
    READ_POL["Read checks/<br/>global + local<br/>[AI interprets MD]"]
    EXEC_CHK["Execute checks/<br/>global + local<br/>[Bash runs SH]"]
    
    REPORT["Report 6️⃣<br/>📋 Interpretive (✅)<br/>🔍 Checks (✅/❌)"]
    CHECKS_GATE{"All checks<br/>passed?"}
    
    %% Start Branch
    START_BRANCH["Read README 🤖 block 2️⃣<br/>[MD → AI]"]
    START_FILES["Locate status files 3️⃣<br/>[SH]"]
    START_GIT["Check git branch 4️⃣<br/>[SH]"]
    START_WORK["Analyze changes 5️⃣<br/>[SH]"]
    START_FIX["🛑 STOP: Fix issues<br/>[AI + SH]"]
    START_UPDATE["Update docs 7️⃣<br/>[SH writes MD]"]
    START_REPORT["Developer context 8️⃣<br/>[AI reads MD]"]
    START_PUSH["Push / Groom 9️⃣<br/>[SH]"]
    
    %% End Branch
    END_FIXES["Add fixes to roadmap<br/>[AI writes MD]"]
    END_PUSH["Commit + push<br/>[SH]"]
    END_VICTORY["Victory lap 🏆<br/>[AI reads MD]"]
    END_BODY["Body check ⏸️<br/>[AI prompt]"]
    END_CLOSE["Close VS Code 🌙<br/>[SH]"]
    END_SILENT["[STAY SILENT]"]
    
    %% Update Backstage Branch
    UPDATE_DETECT["Find backstage/ folder<br/>[SH]"]
    UPDATE_CHECK_SYM{"Symlinked?"}
    UPDATE_SKIP["✅ Already auto-updates<br/>[Report]"]
    UPDATE_FETCH["Fetch upstream<br/>[SH: git clone]"]
    UPDATE_DIFF["Compare local vs upstream<br/>[SH: diff]"]
    UPDATE_UPTODATE{"Changes<br/>found?"}
    UPDATE_UPTODATE_SKIP["✅ Already up to date<br/>[Report]"]
    UPDATE_CHANGELOG["Generate mini changelog<br/>[AI reads diffs]"]
    UPDATE_PROMPT{"User<br/>approves?"}
    UPDATE_ABORT["Aborted<br/>[Report]"]
    UPDATE_APPLY["rsync upstream → local<br/>[SH]"]
    UPDATE_REPORT["🎉 Updated!<br/>[Report changes]"]
    
    %% Flow
    START --> MODE
    
    MODE -->|Start| START_BRANCH
    START_BRANCH --> START_FILES
    START_FILES --> START_GIT
    START_GIT --> START_WORK
    START_WORK --> READ_POL
    START_WORK --> EXEC_CHK
    
    READ_POL --> REPORT
    EXEC_CHK --> REPORT
    REPORT --> CHECKS_GATE
    
    CHECKS_GATE -->|No, start mode| START_FIX
    START_FIX --> READ_POL
    CHECKS_GATE -->|Yes| START_UPDATE
    START_UPDATE --> START_REPORT
    START_REPORT --> START_PUSH
    
    MODE -->|End| READ_POL
    MODE -->|End| EXEC_CHK
    CHECKS_GATE -->|No, end mode| END_FIXES
    CHECKS_GATE -->|Yes| END_PUSH
    END_FIXES --> END_VICTORY
    END_PUSH --> END_VICTORY
    END_VICTORY --> END_BODY
    END_BODY --> END_CLOSE
    END_CLOSE --> END_SILENT
    
    MODE -->|Update| UPDATE_DETECT
    UPDATE_DETECT --> UPDATE_CHECK_SYM
    UPDATE_CHECK_SYM -->|Yes| UPDATE_SKIP
    UPDATE_CHECK_SYM -->|No| UPDATE_FETCH
    UPDATE_FETCH --> UPDATE_DIFF
    UPDATE_DIFF --> UPDATE_UPTODATE
    UPDATE_UPTODATE -->|No| UPDATE_UPTODATE_SKIP
    UPDATE_UPTODATE -->|Yes| UPDATE_CHANGELOG
    UPDATE_CHANGELOG --> UPDATE_PROMPT
    UPDATE_PROMPT -->|No| UPDATE_ABORT
    UPDATE_PROMPT -->|Yes| UPDATE_APPLY
    UPDATE_APPLY --> UPDATE_REPORT
```

**Domain labels:**
- **[MD]** - Markdown file (checks/*.md, ROADMAP.md) = Human/AI prompts
- **[SH]** - Shell script (checks/*.sh, backstage-start.sh) = Machine executables
- **[AI reads MD]** - AI parses markdown, understands rules/prompts
- **[AI writes MD]** - AI generates markdown content
- **[SH writes MD]** - Script modifies markdown files (checkboxes, navigation blocks)
- **[Bash runs SH]** - Bash executes shell scripts (deterministic validation)
- **[AI interprets MD]** - AI reads checks/, acts contextually

**Critical separation:**
- **checks/ = prompts** - AI reads, interprets, acts
- **checks/ = executors** - Bash runs commands, returns exit codes
- **AI intermediates** - Reads checks/, executes checks/, integrates report

**Notes:**

**1️⃣ Trigger:** "backstage start", "vamos trabalhar no X", "whatsup" (start mode) OR "backstage end", "boa noite", "wrap up" (end mode)
- **Code:** `backstage-start.sh` OR `backstage-end.sh`

**2️⃣ Read README 🤖 block:** Find navigation block between `> 🤖` markers. Extract all status file paths (ROADMAP, CHANGELOG, checks/, checks/). This is ONLY source of truth for file locations.
- **Code:** `backstage-start.sh::read_navigation_block()`

**3️⃣ Locate status files:** Use paths from 🤖 block. If missing, STOP and ask user where to create them. Check BOTH global (`backstage/checks/global/`, `backstage/checks/global/`) and local (`backstage/checks/local/`, `backstage/checks/local/`) for polycentric governance.
- **Code:** `backstage-start.sh::locate_status_files()`

**4️⃣ Check git branch:** Run `git branch --show-current`. Determine work context.
- **Code:** `backstage-start.sh::check_branch()`

**5️⃣ Analyze changes:** 
```bash
git diff --name-status
git diff --stat
LAST_VERSION=$(grep -m1 "^## v" CHANGELOG.md | cut -d' ' -f2)
git log --oneline "${LAST_VERSION}..HEAD"
```
Categorize: patch/minor/major. Compare with ROADMAP. Match reality to plans.
- **Code:** `backstage-start.sh::analyze_changes()`

**6️⃣ Report - Policies + Checks:**

**Report format:**
```
📋 Interpretive checks:
  ✅ checks/global/branch-workflow.md (read)
  ✅ checks/global/commit-style.md (read)
  ✅ checks/local/dogfooding.md (read)

🔍 Checks (deterministic):
  ✅ checks/global/navigation-block-readme.sh
  ✅ checks/global/semver-changelog.sh
  ❌ checks/local/pre-merge-tasks.sh (incomplete tasks)
```

**Policies always ✅:** AI reads, interprets, will act accordingly

**Checks can fail ❌:** Exit code determines status

**Mode behavior:**
- **Start mode:** Hard fail (block commit if checks fail)
- **End mode:** Soft fail (warn, add to ROADMAP)

- **Code:** `backstage-start.sh::report_enforcement()`

**7️⃣ Update docs:** If checks pass, auto-update ROADMAP (mark checkboxes) and CHANGELOG (add new entries at TOP, append-only). Bump version. Add navigation menu to all status files.
- **Code:** `backstage-start.sh::update_docs()`

**8️⃣ Developer context:** Generate outcome-based summary (5 possible states: 🛑 Failed, ⚠️ Mismatch, 🧑 Grooming, ✅ Progress, 🎉 Complete). Show: When, What, Why, Status, Next.
- **Code:** `backstage-start.sh::show_developer_context()`

**9️⃣ Push / Groom:** If checks passed, commit with appropriate message (progress/release). If grooming mode, just update ROADMAP priorities.
- **Code:** `backstage-start.sh::prompt_push()`

**Victory lap 🏆:** Brief reminder of achievements (3 main items max + stats). Keep it short.
- **Code:** `backstage-end.sh::victory_lap()`

**Body check ⏸️:** Ask: Hungry? Thirsty? Tired? Need to stretch? What does body NEED right now?
- **Code:** `backstage-end.sh::body_check()`

**Close VS Code 🌙:** Run countdown + `osascript -e 'quit app "Visual Studio Code"'`. CRITICAL: Agent must NOT send ANY message after this or VS Code will prompt "unsaved changes".
- **Code:** `backstage-end.sh::close_vscode()`

**[STAY SILENT]:** No reply after closing VS Code (prevents unsaved prompt).

**🔄 Update Backstage:** "update backstage" trigger
- **Find backstage folder:** Search CWD for `*/backstage/` directory
- **Check if symlinked:** If `checks/global/` is symlink → already auto-updates (skip)
- **Fetch upstream:** Clone https://github.com/nonlinear/backstage (temp dir)
- **Compare:** Diff local `checks/global/` vs upstream
- **Generate changelog:** Show NEW, CHANGED, REMOVED files (with descriptions)
- **Prompt user:** "Apply updates? (y/n)"
- **Apply if yes:** `rsync --delete upstream → local`
- **Report:** What changed, how many files
- **Code:** `update-backstage.sh`

---

## When to Use

**Trigger patterns:**

**"Bom dia" / "Good morning" + PROJECT:**
- `bom dia personal` / `good morning personal`
- `bom dia librarian` / `good morning librarian`
- **Action:** Load project context + run health checks
- **Output:** Current epic, roadmap status, branch info, gaps

**"Update backstage":**
- **Action:** Compare local `*/backstage/checks/global/` against official repo
- **Detect changes:** What's NEW or CHANGED in upstream
- **Show delta:** Mini changelog (1 paragraph: what you GAIN if updated)
- **Confirm:** User approves update
- **Execute:** Pull latest `checks/global/` files from upstream
- **Output:** Updated files list, what changed

**Start mode:**
- "backstage start"
- "whatsup"
- "vamos trabalhar no X"
- "what's the status"
- Before every commit (especially after long breaks)

**End mode:**
- "backstage end"
- "boa noite"
- "wrap up"
- "pause work"
- End of work session, when tired, or context-switch

---

## "Update Backstage" Workflow

**Trigger:** `update backstage` (from any project using backstage protocol)

**Purpose:** Sync local `checks/global/` with latest from upstream repo, show what's new.

### How It Works

1. **Detect project backstage folder:**
   ```bash
   # Search up from CWD for backstage/ folder
   find . -type d -name "backstage" | grep -E "backstage$"
   # Or read README 🤖 block for backstage location
   ```

2. **Confirm upstream source:**
   ```bash
   # Check if checks/global/ is symlink (admin mode)
   if [ -L "backstage/checks/global" ]; then
     echo "✅ Symlinked to upstream (auto-updates)"
     exit 0
   fi
   
   # Otherwise, assume official repo
   UPSTREAM="https://github.com/nonlinear/backstage"
   echo "Upstream: $UPSTREAM"
   echo "Confirm this is correct? (y/n)"
   ```

3. **Fetch latest from upstream:**
   ```bash
   # Clone or pull latest
   TMP_DIR=$(mktemp -d)
   git clone --depth 1 "$UPSTREAM" "$TMP_DIR/backstage"
   ```

4. **Compare local vs upstream:**
   ```bash
   # Diff local checks/global/ vs upstream
   diff -qr backstage/checks/global/ "$TMP_DIR/backstage/backstage/checks/global/"
   ```

5. **Generate mini changelog:**
   ```
   📦 Backstage Updates Available:
   
   NEW files (3):
   - skill-publish-warning.sh (warns before merging unpublished skills)
   - rebase-cadence.md (suggests rebase if branch >7 days old)
   - epic-notes-orphan-detection.md (detects orphan epic notes)
   
   CHANGED files (2):
   - merge-to-main.md (added Step 0: skill publish check)
   - epic-branch.sh (improved detection logic)
   
   WHAT YOU GAIN:
   Better skill publishing workflow, orphan detection, rebase reminders.
   ```

6. **Prompt user:**
   ```
   Apply these updates? (y/n)
   ```

7. **Update if confirmed:**
   ```bash
   # Copy upstream checks/global/ to local
   rsync -av --delete "$TMP_DIR/backstage/backstage/checks/global/" backstage/checks/global/
   
   # Cleanup
   rm -rf "$TMP_DIR"
   
   echo "✅ Updated checks/global/ from upstream"
   ```

8. **Report:**
   ```
   🎉 Backstage updated!
   
   Files changed: 5
   - Added: skill-publish-warning.sh, rebase-cadence.md, epic-notes-orphan-detection.md
   - Modified: merge-to-main.md, epic-branch.sh
   
   Next: Run 'backstage start' to test new checks.
   ```

### Edge Cases

**Symlinked (admin mode):**
- If `checks/global/` is symlink → already auto-updates
- Just report: "✅ Already symlinked to upstream (no action needed)"

**No changes:**
- If local == upstream → report: "✅ Already up to date"

**Conflicts:**
- If user modified global checks locally → warn, ask to resolve
- Suggest: copy to `checks/local/` (overrides) before updating

**No internet:**
- If git clone fails → report: "❌ Can't reach upstream (offline?)"

---

## Key Principles

1. **README's 🤖 block = Single source of truth** for file locations
2. **Status files = AI prompts** (checks/ = tests, checks/ = rules, ROADMAP = backlog, CHANGELOG = history)
3. **Polycentric governance** (global + local rules, local wins on conflict)
4. **Checks must pass** before commit (non-negotiable for start mode, soft fail for end mode)
5. **CHANGELOG is append-only** (never edit old entries, add NEW entry for corrections)
6. **5 possible outcomes** (Failed, Mismatch, Grooming, Progress, Complete)
7. **Documentation auto-syncs** with reality (mark checkboxes, bump versions, move epics)
8. **Body check at end** (mental health + momentum preservation)
9. **Silent after VS Code close** (prevent unsaved prompt)
10. **Works on ANY project** (no hardcoded paths, reads README first)

---

## The 5 States (Start Mode)

| State               | When         | Action            | Can Push? |
|---------------------|--------------|-------------------|-----------|
| 🛑 Failed Checks    | Tests fail   | Fix issues        | ❌ NO     |
| ⚠️ Docs Mismatch    | Code ≠ docs  | Auto-update docs  | ✅ YES    |
| 🧑 Grooming         | No changes   | Plan next work    | N/A       |
| ✅ In Progress      | Partial work | Update checkboxes | ✅ YES    |
| 🎉 Version Complete | All done!    | Move to CHANGELOG | ✅ YES 🎉 |

---

## Check Policy

**From checks/:**

- **Epic branches:** Soft fail (warn but allow)
- **Main branch:** Hard fail (block merge)
- **Wrap-up (end mode):** Soft fail (list fixes, don't push)

---

## The 3-Level System

**Level 1: Personal** (not tracked)
- Your books, notes, local config
- Not part of any project

**Level 2: Project-Specific** (e.g., Librarian MCP)
- Generic tool others can use
- Has status files (ROADMAP, CHANGELOG, checks/, checks/)
- Example flagship project for Level 3

**Level 3: Meta-Workflow** (this skill)
- Works for ANY project
- No hardcoded paths
- Reads README to find everything
- Can be copied anywhere

---

## Reference Prompts

**Original prompts (for future refinement):**
- `backstage-start.prompt.md` - Full start workflow specification
- `backstage-close.prompt.md` - Full end workflow specification

**Location:** `/Users/nfrota/Documents/nonlinear/.github/prompts/`

**Note:** This SKILL.md is a DRAFT distillation of those prompts. Future refinements will improve diagram, add emoji notes, clarify steps. The original prompts contain ALL details.

---

## TODO / Future Refinements

- [ ] **Update .sh scripts** to read checks/ and checks/ folders
- [ ] **Add emoji notes** (like design-discrepancy 1️⃣-8️⃣ format)
- [ ] **Simplify diagram** (consolidated enforcement, removed "separate" step)
- [ ] **Add code execution points** (where scripts run, if any)
- [ ] **Create templates** (for new projects without status files)
- [ ] **Document edge cases** (no git, no README, corrupted files)
- [ ] **Add examples** (successful runs, failed runs, grooming sessions)
- [ ] **Test on multiple projects** (validate universal workflow)
- [ ] **Consider splitting** (start vs end as separate skills?)

---

**Created:** 2026-02-12
**Updated:** 2026-02-18 (v1.0.0 - modular checks/checks)
**Status:** Documentation updated, scripts pending
**Location:** `~/Documents/backstage/skills/backstage/SKILL.md`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nonlinear",
  "slug": "backstage",
  "displayName": "backstage companion",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1772033295001,
    "commit": "https://github.com/openclaw/skills/commit/06c515bade6a5ad7b53bf9d1683ae5b996abf56e"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1771814787688,
      "commit": "https://github.com/openclaw/skills/commit/9d2ffc4b282841d8b48e1b38b9c03d3124c47d70"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1771614283798,
      "commit": "https://github.com/openclaw/skills/commit/2ca436bd4c8481c5a68e73f2852b3a34857c4b3b"
    },
    {
      "version": "0.3.5",
      "publishedAt": 1771111530796,
      "commit": "https://github.com/openclaw/skills/commit/aa9fde86f423682b0de1a09a75236125db654f67"
    }
  ]
}
```

### backstage.sh

```shell
#!/bin/bash
# backstage.sh - Minimal orchestrator for backstage protocol
# All intelligence lives in checks/

set -euo pipefail

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# Run all checks
run_enforcement() {
    local script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
    
    if bash "$script_dir/checks.sh" "." "start"; then
        return 0
    else
        return 1
    fi
}

# Prompt user
prompt_push() {
    echo -e "\n${BLUE}🚦 Pre-Push Validation:${NC}"
    echo -e "${GREEN}✅ All checks passed${NC}"
    echo -e "\n${GREEN}🚦 Status: SAFE TO PUSH${NC}"
    
    read -p "Ready to commit and push? (y/n): " -n 1 -r
    echo
    
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo -e "${GREEN}✅ Proceeding with commit${NC}"
        return 0
    else
        echo -e "${YELLOW}⏸️  Paused - no commit${NC}"
        return 1
    fi
}

# Main
main() {
    echo -e "${BLUE}╔════════════════════════════════════╗${NC}"
    echo -e "${BLUE}║  Backstage - Pre-commit Check     ║${NC}"
    echo -e "${BLUE}╚════════════════════════════════════╝${NC}\n"
    
    # Run all checks (checks.sh handles everything)
    if ! run_enforcement; then
        echo -e "\n${RED}❌ Checks failed - fix issues above${NC}"
        exit 1
    fi
    
    # Prompt user
    if prompt_push; then
        echo -e "${GREEN}✅ Ready for git commit${NC}"
    fi
    
    echo -e "\n${GREEN}✅ Backstage complete${NC}"
}

main "$@"
```

### checks.sh

```shell
#!/bin/bash
# checks.sh - Unified policies/ + checks/ enforcement
# Executes checks FIRST, then reads policies

set -e

PROJECT_ROOT="${1:-.}"
MODE="${2:-start}" # start or end

cd "$PROJECT_ROOT"

echo "🔍 Running backstage enforcement (mode: $MODE)..."
echo ""

# ============================================================================
# STEP 1: Execute ALL checks (deterministic - bash domain)
# ============================================================================

echo "🔍 Executing checks/ (deterministic)..."
echo ""

GLOBAL_CHECKS_DIR="$HOME/Documents/backstage/backstage/checks/global"
LOCAL_CHECKS_DIR="backstage/checks/local"

CHECKS_PASS=true
CHECKS_RUN=0
ROADMAP_STATUS="" # Capture roadmap-tasks output

# Collect local check basenames (for override detection)
LOCAL_CHECKS=""
if [ -d "$LOCAL_CHECKS_DIR" ]; then
    for check in "$LOCAL_CHECKS_DIR"/*.sh; do
        if [ -f "$check" ]; then
            basename_check=$(basename "$check")
            LOCAL_CHECKS="$LOCAL_CHECKS $basename_check "
        fi
    done
fi

# Run global checks (skip if local has same name)
if [ -d "$GLOBAL_CHECKS_DIR" ]; then
    echo "  📋 Global checks:"
    for check in "$GLOBAL_CHECKS_DIR"/*.sh; do
        if [ -f "$check" ]; then
            basename_check=$(basename "$check")
            
            # Skip if local overrides (check if basename is in LOCAL_CHECKS string)
            if echo "$LOCAL_CHECKS" | grep -q " $basename_check "; then
                echo "    ⏭️  $basename_check (local override)"
                continue
            fi
            
            # Run check
            CHECK_OUTPUT=$(bash "$check" 2>&1)
            if [ $? -eq 0 ]; then
                echo "    ✅ $basename_check"
                # Capture roadmap-tasks output if all tasks done
                if [ "$basename_check" = "roadmap-tasks.sh" ] && echo "$CHECK_OUTPUT" | grep -q "🚦 Ready for merge-to-main"; then
                    ROADMAP_STATUS="$CHECK_OUTPUT"
                fi
            else
                echo "    ❌ $basename_check (failed)"
                CHECKS_PASS=false
            fi
            CHECKS_RUN=$((CHECKS_RUN + 1))
        fi
    done
else
    echo "  ⚠️  No global checks found ($GLOBAL_CHECKS_DIR)"
fi

echo ""

# Run local checks (always run, overrides global if same name)
if [ -d "$LOCAL_CHECKS_DIR" ]; then
    echo "  📋 Local checks:"
    for check in "$LOCAL_CHECKS_DIR"/*.sh; do
        if [ -f "$check" ]; then
            basename_check=$(basename "$check")
            
            # Run check
            if bash "$check" >/dev/null 2>&1; then
                echo "    ✅ $basename_check"
            else
                echo "    ❌ $basename_check (failed)"
                CHECKS_PASS=false
            fi
            CHECKS_RUN=$((CHECKS_RUN + 1))
        fi
    done
else
    echo "  ℹ️  No local checks found ($LOCAL_CHECKS_DIR)"
fi

echo ""
echo "  📊 Checks executed: $CHECKS_RUN"

# ============================================================================
# STEP 2: Read interpretive checks (.md files in checks/)
# ============================================================================

echo ""
echo "📋 Reading interpretive checks/ (.md files - AI enforces)..."
echo ""

INTERPRETIVE_READ=0

# Collect local interpretive basenames (for override detection)
LOCAL_INTERPRETIVE=""
if [ -d "$LOCAL_CHECKS_DIR" ]; then
    for check in "$LOCAL_CHECKS_DIR"/*.md; do
        if [ -f "$check" ]; then
            basename_check=$(basename "$check")
            LOCAL_INTERPRETIVE="$LOCAL_INTERPRETIVE $basename_check "
        fi
    done
fi

# Read global interpretive checks (skip if local has same name)
if [ -d "$GLOBAL_CHECKS_DIR" ]; then
    echo "  📋 Global interpretive:"
    for check in "$GLOBAL_CHECKS_DIR"/*.md; do
        if [ -f "$check" ]; then
            basename_check=$(basename "$check")
            
            # Skip README.md
            if [ "$basename_check" = "README.md" ]; then
                continue
            fi
            
            # Skip if local overrides
            if echo "$LOCAL_INTERPRETIVE" | grep -q " $basename_check "; then
                echo "    ⏭️  $basename_check (local override)"
                continue
            fi
            
            echo "    ✅ $basename_check (read)"
            INTERPRETIVE_READ=$((INTERPRETIVE_READ + 1))
        fi
    done
fi

echo ""

# Read local interpretive checks (always read, overrides global if same name)
if [ -d "$LOCAL_CHECKS_DIR" ]; then
    echo "  📋 Local interpretive:"
    HAS_LOCAL_INTERPRETIVE=false
    for check in "$LOCAL_CHECKS_DIR"/*.md; do
        if [ -f "$check" ] && [ "$(basename "$check")" != "README.md" ]; then
            basename_check=$(basename "$check")
            echo "    ✅ $basename_check (read)"
            INTERPRETIVE_READ=$((INTERPRETIVE_READ + 1))
            HAS_LOCAL_INTERPRETIVE=true
        fi
    done
    if [ "$HAS_LOCAL_INTERPRETIVE" = false ]; then
        echo "  ℹ️  No local interpretive checks found"
    fi
else
    echo "  ℹ️  No local interpretive checks found"
fi

echo ""
echo "  📊 Interpretive checks read: $INTERPRETIVE_READ"

# ============================================================================
# STEP 3: Integrated report
# ============================================================================

echo ""
echo "📊 Integrated Enforcement Report:"
echo ""

# Show current branch + epic info
CURRENT_BRANCH=$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo "unknown")

if [[ "$CURRENT_BRANCH" == "main" ]]; then
    echo "🌿 Branch: main (read-only)"
elif [[ "$CURRENT_BRANCH" =~ ^v([0-9]+\.[0-9]+\.[0-9]+) ]]; then
    VERSION="${BASH_REMATCH[1]}"
    # Extract epic title from ROADMAP
    if [[ -f backstage/ROADMAP.md ]]; then
        EPIC_TITLE=$(awk "/^## v$VERSION\$/,/^###/" backstage/ROADMAP.md | grep "^###" | head -1 | sed 's/^### //')
        if [[ -n "$EPIC_TITLE" ]]; then
            echo "🌿 Epic: v$VERSION - $EPIC_TITLE"
        else
            echo "🌿 Branch: $CURRENT_BRANCH"
        fi
    else
        echo "🌿 Branch: $CURRENT_BRANCH"
    fi
else
    echo "🌿 Branch: $CURRENT_BRANCH"
fi

echo ""

echo "🔍 Checks (deterministic):"
if [ "$CHECKS_PASS" = true ]; then
    echo "  ✅ All checks passed ($CHECKS_RUN executed)"
else
    echo "  ❌ Some checks failed (see above)"
fi

echo ""
echo "📋 Interpretive checks:"
echo "  ✅ All interpretive checks read ($INTERPRETIVE_READ total)"
echo "  🤖 AI will enforce contextual rules"

# Show roadmap status if epic complete
if [ -n "$ROADMAP_STATUS" ]; then
    echo ""
    echo "$ROADMAP_STATUS"
fi

echo ""

# ============================================================================
# STEP 4: Exit code (mode-aware)
# ============================================================================

if [ "$CHECKS_PASS" = true ]; then
    echo "✅ Enforcement complete (all deterministic checks passed)"
    exit 0
else
    if [ "$MODE" = "start" ]; then
        echo "🛑 Enforcement failed (blocking commit - fix issues above)"
        exit 1
    else
        echo "⚠️  Enforcement soft fail (add issues to ROADMAP)"
        exit 0
    fi
fi
```

### contract.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Architecture Contract</title>
  
  <!-- Mermaid -->
  <script type="module">
    import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs';
    mermaid.initialize({ startOnLoad: false });
    window.mermaid = mermaid;
    window.mermaidReady = true;
  </script>
  
  <!-- Marked.js for Markdown -->
  <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
  
  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }
    
    body {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, sans-serif;
      line-height: 1.6;
      color: #333;
      background: #fff;
      padding: 2rem;
      max-width: 1200px;
      margin: 0 auto;
    }
    
    h1, h2, h3, h4 { margin-top: 1.5em; margin-bottom: 0.5em; }
    h1 { font-size: 2em; border-bottom: 2px solid #eee; padding-bottom: 0.3em; }
    h2 { font-size: 1.5em; }
    h3 { font-size: 1.25em; }
    
    p { margin-bottom: 1em; }
    
    code {
      background: #f5f5f5;
      padding: 0.2em 0.4em;
      border-radius: 3px;
      font-family: 'SF Mono', Monaco, monospace;
      font-size: 0.9em;
    }
    
    pre {
      background: #f5f5f5;
      padding: 1em;
      border-radius: 5px;
      overflow-x: auto;
      margin-bottom: 1em;
    }
    
    pre code {
      background: none;
      padding: 0;
    }
    
    table {
      border-collapse: collapse;
      width: 100%;
      margin-bottom: 1em;
    }
    
    th, td {
      border: 1px solid #ddd;
      padding: 8px 12px;
      text-align: left;
    }
    
    th {
      background: #f5f5f5;
      font-weight: 600;
    }
    
    /* Mermaid variables */
    :root {
      /* Default (neutral, not discussed) */
      --default-bg: #f5f5f5;
      --default-border: #999;
      
      /* Approved (agreed, ready for dev) */
      --approved-bg: #C8E6C9;
      --approved-border: #388E3C;
      
      /* Blocker (needs discussion or failed) */
      --blocker-bg: #FFCDD2;
      --blocker-border: #D32F2F;
      
      /* Developed (implemented, ready for testing) */
      --developed-bg: #BBDEFB;
      --developed-border: #1976D2;
      
      /* Developed+ (implemented but needs discussion) */
      --developed+-bg: #FFE082;
      --developed+-border: #F57C00;
      
      /* Partial (node works, some paths fail) */
      --partial-bg: #E1BEE7;
      --partial-border: #7B1FA2;
    }
    
    /* Node defaults (all shapes) */
    .node rect,
    .node circle,
    .node polygon,
    .node path {
      fill: var(--default-bg);
      stroke: var(--default-border);
      stroke-width: 2px;
    }
    
    /* Status classes */
    .node.default rect,
    .node.default circle,
    .node.default polygon,
    .node.default path {
      fill: var(--default-bg);
      stroke: var(--default-border);
    }
    
    .node.approved rect,
    .node.approved circle,
    .node.approved polygon,
    .node.approved path {
      fill: var(--approved-bg);
      stroke: var(--approved-border);
    }
    
    .node.blocker rect,
    .node.blocker circle,
    .node.blocker polygon,
    .node.blocker path {
      fill: var(--blocker-bg);
      stroke: var(--blocker-border);
    }
    
    .node.developed rect,
    .node.developed circle,
    .node.developed polygon,
    .node.developed path {
      fill: var(--developed-bg);
      stroke: var(--developed-border);
    }
    
    .node.developed\\+ rect,
    .node.developed\\+ circle,
    .node.developed\\+ polygon,
    .node.developed\\+ path {
      fill: var(--developed+-bg);
      stroke: var(--developed+-border);
    }
    
    .node.partial rect,
    .node.partial circle,
    .node.partial polygon,
    .node.partial path {
      fill: var(--partial-bg);
      stroke: var(--partial-border);
    }
    
    /* Edge labels */
    .edgeLabel {
      background: #CECECE !important;
      color: #000 !important;
      border: 2px solid #9E9E9E !important;
      border-radius: 10px !important;
      padding: 5px 10px !important;
      font-weight: 500 !important;
      box-shadow: 0 2px 4px rgba(0,0,0,0.1) !important;
    }
    
    .mermaid {
      margin: 2em 0;
      text-align: center;
    }
  </style>
</head>
<body>
  <div id="content">Loading...</div>
  
  <script>
    const urlParams = new URLSearchParams(window.location.search);
    const mdFile = urlParams.get('md') || 'contract.md';
    
    console.log('Loading MD file:', mdFile);
    
    fetch(mdFile + '?t=' + Date.now())
      .then(response => {
        console.log('Response status:', response.status);
        if (!response.ok) {
          throw new Error(`HTTP ${response.status}: ${response.statusText}`);
        }
        return response.text();
      })
      .then(markdown => {
        console.log('Markdown loaded, length:', markdown.length);
        
        // Render markdown FIRST
        const htmlContent = marked.parse(markdown);
        document.getElementById('content').innerHTML = htmlContent;
        
        console.log('Markdown rendered');
        
        // THEN convert code blocks to mermaid
        document.querySelectorAll('code.language-mermaid').forEach(codeBlock => {
          const pre = codeBlock.parentElement;
          const mermaidCode = codeBlock.textContent;
          
          // Replace <pre><code class="language-mermaid"> with <pre class="mermaid">
          const newPre = document.createElement('pre');
          newPre.className = 'mermaid';
          newPre.textContent = mermaidCode;
          pre.replaceWith(newPre);
        });
        
        console.log('Mermaid blocks converted');
        
        // Wait for Mermaid to be ready, then initialize
        function initMermaid() {
          if (window.mermaidReady && window.mermaid) {
            window.mermaid.run();
            console.log('Mermaid initialized!');
          } else {
            setTimeout(initMermaid, 50);
          }
        }
        initMermaid();
      })
      .catch(error => {
        console.error('Error:', error);
        document.getElementById('content').innerHTML = `
          <h1>Error Loading Contract</h1>
          <p>Could not load <code>${mdFile}</code></p>
          <p><strong>Error:</strong> ${error.message}</p>
          <p>Make sure the file exists and the localhost server is running.</p>
          <pre>cd ~/Documents/librarian/backstage/epic-notes
python3 -m http.server 8765</pre>
          <p><strong>Debug:</strong> Check browser console (F12) for details.</p>
        `;
      });
    
    // Hot reload (connects to watch-reload.py WebSocket server)
    function connectHotReload() {
      const ws = new WebSocket('ws://localhost:8767');
      
      ws.onopen = () => {
        console.log('🔥 Hot reload connected');
      };
      
      ws.onmessage = (event) => {
        if (event.data === 'reload') {
          console.log('📝 File changed, reloading...');
          location.reload();
        }
      };
      
      ws.onclose = () => {
        console.log('❌ Hot reload disconnected, retrying in 2s...');
        setTimeout(connectHotReload, 2000);
      };
      
      ws.onerror = (error) => {
        console.log('⚠️ Hot reload not available (run watch-reload.py to enable)');
      };
    }
    
    connectHotReload();
  </script>
</body>
</html>
```

### parse-roadmap.sh

```shell
#!/bin/bash
# parse-roadmap.sh - Extract epic metadata from ROADMAP.md
# Output: version|status_emoji|name (one per line)

ROADMAP="${1:-backstage/ROADMAP.md}"

if [ ! -f "$ROADMAP" ]; then
  echo "Error: ROADMAP not found at $ROADMAP" >&2
  exit 1
fi

# Process ROADMAP line by line
# New format: ## vX.Y.Z (separate line) + ### Epic Title (next line)
awk '
/^## v[0-9]+\.[0-9]+\.[0-9]+$/ {
  # Extract version
  match($0, /v[0-9]+\.[0-9]+\.[0-9]+/)
  version = substr($0, RSTART, RLENGTH)
  in_epic = 1
  next
}

in_epic && /^### / {
  # Extract epic title (everything after "### ")
  name = substr($0, 5)
  # Default status (backlog)
  status = "📋"
  print version "|" status "|" name
  in_epic = 0
  next
}
' "$ROADMAP"
```

### update-backstage.sh

```shell
#!/bin/bash
# update-backstage.sh - Sync local checks/global with upstream repo
#
# Usage: update-backstage.sh [project-path]
# Triggers: "update backstage" (from AI)

set -e

# Config
UPSTREAM="https://github.com/nonlinear/backstage"
PROJECT_PATH="${1:-.}"

# Find backstage folder
BACKSTAGE_DIR=$(find "$PROJECT_PATH" -type d -name "backstage" -path "*/backstage" | head -1)

if [ -z "$BACKSTAGE_DIR" ]; then
  echo "❌ No backstage/ folder found in $PROJECT_PATH"
  echo "   Are you in a project using backstage protocol?"
  exit 1
fi

echo "📂 Backstage folder: $BACKSTAGE_DIR"
echo ""

# Check if symlinked (admin mode)
if [ -L "$BACKSTAGE_DIR/checks/global" ]; then
  echo "✅ checks/global/ is symlinked to upstream"
  echo "   Auto-updates enabled (no action needed)"
  exit 0
fi

# Confirm upstream
echo "Upstream: $UPSTREAM"
read -p "Is this correct? (y/n) " -n 1 -r
echo ""
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
  echo "Aborted."
  exit 0
fi

# Fetch latest from upstream
echo ""
echo "🔄 Fetching latest from upstream..."
TMP_DIR=$(mktemp -d)
git clone --quiet --depth 1 "$UPSTREAM" "$TMP_DIR/backstage" 2>/dev/null || {
  echo "❌ Failed to clone upstream (offline or repo moved?)"
  rm -rf "$TMP_DIR"
  exit 1
}

# Compare local vs upstream
echo "📊 Comparing local vs upstream..."
echo ""

NEW_FILES=()
CHANGED_FILES=()
REMOVED_FILES=()

# Find new/changed files
for file in "$TMP_DIR/backstage/backstage/checks/global"/*; do
  filename=$(basename "$file")
  local_file="$BACKSTAGE_DIR/checks/global/$filename"
  
  if [ ! -f "$local_file" ]; then
    NEW_FILES+=("$filename")
  elif ! diff -q "$local_file" "$file" >/dev/null 2>&1; then
    CHANGED_FILES+=("$filename")
  fi
done

# Find removed files (upstream deleted)
for file in "$BACKSTAGE_DIR/checks/global"/*; do
  filename=$(basename "$file")
  upstream_file="$TMP_DIR/backstage/backstage/checks/global/$filename"
  
  if [ ! -f "$upstream_file" ]; then
    REMOVED_FILES+=("$filename")
  fi
done

# Check if up to date
if [ ${#NEW_FILES[@]} -eq 0 ] && [ ${#CHANGED_FILES[@]} -eq 0 ] && [ ${#REMOVED_FILES[@]} -eq 0 ]; then
  echo "✅ Already up to date (no changes)"
  rm -rf "$TMP_DIR"
  exit 0
fi

# Generate mini changelog
echo "📦 Backstage Updates Available:"
echo ""

if [ ${#NEW_FILES[@]} -gt 0 ]; then
  echo "NEW files (${#NEW_FILES[@]}):"
  for file in "${NEW_FILES[@]}"; do
    # Extract DESCRIPTION from file (if exists)
    desc=$(grep -m1 "^# DESCRIPTION:" "$TMP_DIR/backstage/backstage/checks/global/$file" 2>/dev/null | cut -d':' -f2- | xargs || echo "")
    if [ -n "$desc" ]; then
      echo "  - $file ($desc)"
    else
      echo "  - $file"
    fi
  done
  echo ""
fi

if [ ${#CHANGED_FILES[@]} -gt 0 ]; then
  echo "CHANGED files (${#CHANGED_FILES[@]}):"
  for file in "${CHANGED_FILES[@]}"; do
    echo "  - $file"
  done
  echo ""
fi

if [ ${#REMOVED_FILES[@]} -gt 0 ]; then
  echo "REMOVED from upstream (${#REMOVED_FILES[@]}):"
  for file in "${REMOVED_FILES[@]}"; do
    echo "  - $file (will be kept locally unless you delete)"
  done
  echo ""
fi

# Summarize what you gain
echo "WHAT YOU GAIN:"
echo "  Latest checks, bug fixes, new workflows from backstage protocol."
echo ""

# Prompt user
read -p "Apply these updates? (y/n) " -n 1 -r
echo ""
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
  echo "Aborted."
  rm -rf "$TMP_DIR"
  exit 0
fi

# Update
echo ""
echo "🔄 Updating checks/global/..."
rsync -av --delete "$TMP_DIR/backstage/backstage/checks/global/" "$BACKSTAGE_DIR/checks/global/" >/dev/null

# Cleanup
rm -rf "$TMP_DIR"

# Report
echo ""
echo "🎉 Backstage updated!"
echo ""
echo "Files changed: $((${#NEW_FILES[@]} + ${#CHANGED_FILES[@]}))"
if [ ${#NEW_FILES[@]} -gt 0 ]; then
  echo "  - Added: ${NEW_FILES[*]}"
fi
if [ ${#CHANGED_FILES[@]} -gt 0 ]; then
  echo "  - Modified: ${CHANGED_FILES[*]}"
fi
echo ""
echo "Next: Run 'backstage start' to test new checks."
```

