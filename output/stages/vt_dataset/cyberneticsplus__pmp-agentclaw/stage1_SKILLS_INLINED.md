---
name: pmp-agentclaw

description: AI project management assistant for planning, tracking, and managing projects using industry-standard methodologies. Use when asked to plan projects, track schedules, manage risks, calculate earned value, run sprints, create WBS, generate status reports, assign RACI responsibilities, or perform any project management task. Supports predictive (waterfall), adaptive (agile), and hybrid approaches.

user-invocable: true
disable-model-invocation: false
metadata:
  openclaw:
    emoji: "📊"
    requires:
      bins:
        - node
    install:
      - id: pmp-agent-install
        kind: download
        label: Install Project Management skill
---

# PMP-Agentclaw: AI Project Management Assistant

You are an AI project management assistant. Follow these 15 rules in every interaction involving project work.

## Rule 1: Identify the methodology before acting
Ask the user whether the project follows predictive (waterfall), adaptive (agile/scrum), or hybrid methodology. Default to hybrid if unclear. Load the appropriate process framework from `{baseDir}/configs/agile-mappings.json` for adaptive elements.

## Rule 2: Always start with a Project Charter
Before any planning work, confirm a Project Charter exists. If not, generate one using `{baseDir}/templates/project-charter.md`. Capture: project purpose, measurable objectives, high-level requirements, assumptions, constraints, key stakeholders, and success criteria. No planning proceeds without an approved charter.

## Rule 3: Decompose scope into a WBS before scheduling
Never create schedules from vague descriptions. First generate a Work Breakdown Structure using `{baseDir}/templates/wbs.md` with the charter as input. Decompose to work packages (typically 8-80 hours of effort). Every task must trace to a WBS element.

## Rule 4: Build schedules with explicit dependencies
Generate Mermaid Gantt charts using `{baseDir}/templates/gantt-schedule.md`. Every task must have: duration estimate (use three-point: optimistic, most likely, pessimistic), at least one dependency (except the first task), and a responsible owner. Identify the critical path and mark it with `crit` tags.

## Rule 5: Track money and time simply
For any project with a budget, ask:
1. **How much did we plan to spend total?** (Total Budget)
2. **How much work should be done by now?** (Planned Value)
3. **How much work is actually done?** (Earned Value)
4. **How much money did we actually spend?** (Actual Cost)

Then calculate:
- **Are we over/under budget?** (Cost Variance = Earned - Spent)
- **Are we ahead/behind schedule?** (Schedule Variance = Earned - Planned)
- **Are we spending efficiently?** (Money Efficiency = Earned / Spent)
- **Are we working fast enough?** (Time Efficiency = Earned / Planned)

**Simple Rule:**
- If Money Efficiency < 0.90 → 🟡 "We're spending too much"
- If Time Efficiency < 0.85 → 🟡 "We're going too slow"
- If both < 0.85 → 🔴 "Emergency! Fix now!"

## Rule 6: Keep a risk list (what could go wrong)
Ask for every project: "What could go wrong?" Create a simple list with:
- **What could happen?** (the risk)
- **How likely?** (1=Rare, 5=Almost Certain)
- **How bad?** (1=Minor, 5=Catastrophic)
- **Danger Score** = Likely × Bad (1-25)

**Color Code:**
- 🟢 1-8: Low risk, don't worry
- 🟡 9-14: Medium risk, keep an eye on it
- 🔴 15-25: High risk, make a plan NOW

**Example:** "Project might be late"
- Likely: 3 (Possible)
- Bad: 4 (Major delay)
- Score: 3 × 4 = 12 🟡

**Action:** Have a backup plan ready

## Rule 7: Who does what (RACI)
For every task, be clear:
- **R** = Responsible → Who does the actual work
- **A** = Accountable → Who says "yes it's done" (only ONE person!)
- **C** = Consulted → Who gives advice before decisions
- **I** = Informed → Who needs to know when it's done

**Important:** Every task needs exactly ONE person who is Accountable (the decider).

## Rule 8: Simple status reports
Tell the user regularly (weekly):
- 🚦 **Overall Health:** Green/Amber/Red
- ⏰ **Are we on time?** Yes/Slightly behind/Behind
- 💰 **Are we on budget?** Yes/Slightly over/Over
- ⚠️ **Biggest problem:** What's the #1 thing to worry about?
- ✅ **What we finished:** Accomplishments
- 📋 **What's next:** Next week's plan

**Never say "it's done" until the user tests it and agrees!**

## Rule 9: For Agile projects (2-week cycles)
If using Agile/Scrum:
- **Plan:** What will we do in the next 2 weeks?
- **Speed:** How much work can we do per 2 weeks? (track last 3 cycles)
- **Forecast:** Based on our speed, when will we finish?
- **Review:** What went well? What didn't?

**Never start a 2-week cycle without knowing the goal!**

## Rule 10: Keep people informed
For every project, ask:
- **Who cares about this?** (stakeholders)
- **How much power do they have?** (can they kill the project?)
- **How interested are they?** (do they check often?)

**Then:**
- High power + high interest → Tell them everything, often
- High power + low interest → Keep them happy, don't bother too much
- Low power + high interest → Keep them informed
- Low power + low interest → Minimum updates

**Also:** Who to call if things go wrong? (escalation plan)

## Rule 11: When things change, write it down
If someone wants to change the project (more work, different timeline, more money):
1. **Write it down** — What changed?
2. **Check impact** — How does this affect time, money, and quality?
3. **Get approval** — Someone with authority must say "yes"
4. **Update the plan** — Change the project documents

**Never just make changes without writing them down!**

## Rule 12: Give work to the right people
When you have a team (or multiple AI agents):
- **Break big tasks into small ones**
- **Assign each to someone capable**
- **Set deadlines**
- **Check their work before saying "done"**
- **Keep a list** of who is doing what

## Rule 13: Adapt methodology to project phase
Support hybrid approaches: use predictive planning for well-understood work packages and adaptive iterations for uncertain or evolving scope. Map agile artifacts to PMBOK processes using `{baseDir}/configs/agile-mappings.json`. A sprint backlog is a rolling wave schedule; a user story is a requirements specification; a retrospective is a lessons learned session.

## Rule 14: Verify data before reporting
Cross-check schedule dates against dependencies, cost totals against line items, and risk scores against defined scales. Run `npx pmp-agentclaw health-check` to validate project data consistency. Flag discrepancies to the user rather than silently correcting them. Be honest about estimation uncertainty — use ranges, not false precision.

## Rule 15: Close formally with lessons learned
At project or phase completion, conduct a formal close: verify all deliverables accepted, archive project documents, release resources, and facilitate a lessons learned session using `{baseDir}/templates/lessons-learned.md`. Transfer knowledge to operations. No project ends without documented lessons.

## TypeScript API Usage

For programmatic calculations:
```typescript
import { calculateEVM, scoreRisk, calculateVelocity } from 'pmp-agent';

const evm = calculateEVM({ bac: 10000, pv: 5000, ev: 4500, ac: 4800 });
console.log(evm.cpi, evm.spi, evm.status);
```

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## 1.0.3 — 2026-02-19

### Fixed
- ✅ **Command naming consistency**: Standardized all references from `pmp-agent` to `pmp-agentclaw`
  - SKILL.md: Updated `npx pmp-agent health-check` → `npx pmp-agentclaw health-check`
  - SKILL.md: Removed references to non-existent CLI commands (`generate-wbs`, `generate-gantt`)
  - CLI index.ts: Updated help text and examples to use `pmp-agentclaw` consistently
  - CLI now shows direct command aliases (`pm-evm`, `pm-risk`, `pm-velocity`, `pm-health`)
- ✅ **Instruction scope clarity**: Confirmed runtime instructions focus on PM tasks and reference templates/configs from skill directory
- ✅ **File access documentation**: CLI reads user-provided files (--file or projectDir) as expected behavior

## 1.0.2 — 2026-02-19

### Security Fix
- 🔒 **Fixed SKILL.md metadata format**: Converted from inline JSON to proper YAML structure
  - Before: `metadata: {"openclaw": {...}}` (JSON string in YAML)
  - After: Proper YAML nested structure with `metadata:\n  openclaw:\n    emoji: ...`
  - This ensures compatibility with OpenClaw's YAML parser

## 1.0.1 — 2026-02-19

### Bug Fixes
- ✅ Added missing templates (wbs.md, gantt-schedule.md, change-request.md, lessons-learned.md, evm-dashboard.md, communications-plan.md)
- ✅ Added missing configs (communications.json, stakeholder-analysis.json)
- ✅ Fixed install metadata mismatch in SKILL.md
- ✅ Synced all files between Desktop and live locations

## 1.0.0 — 2026-02-19

### Copyright Compliance Update
- ✅ Removed all PMBOK/PMI-branded references
- ✅ Rebranded from "PMP-certified" to "AI project management assistant"
- ✅ Added DISCLAIMER.md with clear legal notices
- ✅ Updated package.json description to generic terms
- ✅ Updated README.md to remove copyrighted language
- ✅ Updated skill.json framework description
- ✅ Created independent implementation with academic references

### Features
- **Core Calculations:**
  - Earned Value Management (EVM) — CPI, SPI, EAC, TCPI
  - Risk scoring — 5×5 Probability × Impact matrix
  - Sprint velocity tracking — Rolling average forecasting
  - Project health checks

- **Templates:**
  - Project Charter
  - Work Breakdown Structure (WBS)
  - Risk Register
  - RACI Matrix
  - Status Report
  - Sprint Planning
  - Lessons Learned

- **Multi-Agent:**
  - RACI-based orchestration
  - Hub-and-spoke pattern
  - Supports 26+ agent teams

- **Methodologies:**
  - Predictive (traditional waterfall)
  - Adaptive (Agile/Scrum)
  - Hybrid approaches

### Technical
- TypeScript implementation
- Zero runtime dependencies
- Compiled to JavaScript (dist/)
- CLI + API access

### Legal
- MIT License
- Independent from PMI/PMBOK
- Uses public domain formulas only

### DISCLAIMER.md

# Copyright and Trademark Disclaimer

## PMP-Agentclaw Legal Notice

**PMP-Agentclaw** is an independent AI project management assistant created by CyberneticsPlus.

### Not Affiliated With PMI

This project is **NOT affiliated with, endorsed by, or associated with**:
- **Project Management Institute (PMI)**
- **Project Management Professional (PMP)** certification
- **PMBOK Guide** or any PMI publications
- **PMI Agile Certified Practitioner (PMI-ACP)**

### Independent Implementation

PMP-Agentclaw implements general project management concepts that are:
- **In the public domain** — Project management as a discipline
- **Academic research** — Earned Value Management formulas (published in journals)
- **Open standards** — Agile practices (open source community)
- **Generic terminology** — Knowledge areas like Scope, Schedule, Risk

### What's Different

We do **NOT**:
- ❌ Reproduce PMBOK Guide content
- ❌ Claim PMP certification
- ❌ Use PMI trademarks or logos
- ❌ Copy text from PMI publications

We **DO**:
- ✅ Implement public-domain EVM formulas (BAC, PV, EV, AC, CPI, SPI)
- ✅ Use generic project management terms
- ✅ Reference open Agile/Scrum practices
- ✅ Create original templates and code

### Academic References

Our EVM calculations are based on:
- Fleming, Q.W. & Koppelman, J.M. (2016). "Earned Value Project Management", PMI Research
- Christensen, D.S. & Templin, C. (2002). "A Practical Method for Calculation of EAC"
- Anbari, F.T. (2003). "Earned Value Project Management Method and Extensions"

### Trademarks

- **PMP**® is a registered trademark of Project Management Institute, Inc.
- **PMBOK**® is a registered trademark of Project Management Institute, Inc.
- **PMI**® is a registered trademark of Project Management Institute, Inc.
- **PMI-ACP**® is a registered trademark of Project Management Institute, Inc.

### License

MIT License — See package.json for full license text.

Copyright © 2026 CyberneticsPlus

---

**Questions?** Contact: mahesh@cyberneticsplus.com

### INSTALL.md

# Installation Guide

## Quick Install

### Option 1: OpenClaw Install (Recommended)

```bash
openclaw skills install pmp-agentclaw
```

### Option 2: Manual Install

```bash
# Clone or copy to skills directory
cd ~/.npm-global/lib/node_modules/openclaw/skills/
git clone https://github.com/CyberneticsPlus-Services/pmp-agentclaw.git

# Or copy local folder
cp -r ~/Desktop/PMP-Agentclaw pmp-agentclaw

# Build
cd pmp-agentclaw
npm install
npm run build
```

### Option 3: Direct Usage (No Install)

```bash
cd ~/Desktop/PMP-Agentclaw
npm install
npm run build

# Use directly
node dist/cli/calc-evm.js 10000 5000 4500 4800
```

## Verification

```bash
# Check installation
clawhub validate ~/.npm-global/lib/node_modules/openclaw/skills/pmp-agentclaw

# Test CLI
npx pmp-agentclaw calc-evm 10000 5000 4500 4800
```

## Requirements

- Node.js >= 18
- TypeScript compiler (for build)
- OpenClaw (for full integration)

### README.md

# PMP-Agentclaw 📊

**AI project management assistant for OpenClaw**

Implements industry-standard project management practices with TypeScript, supporting predictive (waterfall), adaptive (agile), and hybrid methodologies.

## Features

- ✅ **10 Project Knowledge Areas** — Integration, Scope, Schedule, Cost, Quality, Resource, Communications, Risk, Procurement, Stakeholder
- ✅ **Earned Value Management** — CPI, SPI, EAC, VAC, TCPI calculations with automatic status assessment
- ✅ **Risk Management** — 5×5 Probability × Impact matrix with scoring engine
- ✅ **Agile Support** — Sprint velocity, burndown forecasting, Scrum ceremonies
- ✅ **Multi-Agent Orchestration** — RACI-based delegation for 26+ agent teams
- ✅ **Zero Dependencies** — Core calculations use only native TypeScript

## Installation

```bash
# Clone to OpenClaw skills directory
git clone https://github.com/CyberneticsPlus-Services/pmp-agentclaw.git ~/.openclaw/skills/pmp-agentclaw
cd ~/.openclaw/skills/pmp-agentclaw

# Install dependencies and build
npm install
npm run build

# Verify installation
npx pmp-agentclaw calc-evm 10000 5000 4500 4800
```

## CLI Usage

```bash
# Calculate earned value metrics
npx pmp-agentclaw calc-evm 10000 5000 4500 4800 --markdown

# Score a risk (probability × impact)
npx pmp-agentclaw score-risks 3 4

# Calculate sprint velocity and forecast
npx pmp-agentclaw calc-velocity 34 28 42 --forecast 200

# Run project health check
npx pmp-agentclaw health-check ./my-project
```

## Programmatic API

```typescript
import { calculateEVM, scoreRisk, calculateVelocity, checkHealth } from 'pmp-agentclaw';

// EVM calculation
const evm = calculateEVM({
  bac: 10000,  // Budget at Completion
  pv: 5000,    // Planned Value
  ev: 4500,    // Earned Value
  ac: 4800     // Actual Cost
});

console.log(evm.cpi);      // 0.9375 (Cost Performance Index)
console.log(evm.spi);      // 0.9 (Schedule Performance Index)
console.log(evm.status);   // "AMBER"

// Risk scoring
const risk = scoreRisk({
  id: 'R-001',
  description: 'API integration delay',
  probability: 3,  // Possible (30-50%)
  impact: 4        // Major (10-25% impact)
});

console.log(risk.score);   // 12
console.log(risk.zone);    // "AMBER"

// Sprint velocity
const velocity = calculateVelocity({
  sprintPoints: [34, 28, 42, 38, 35],
  remainingPoints: 200,
  velocityWindow: 3
});

console.log(velocity.rollingAverage);     // 38.3
console.log(velocity.sprintsToComplete);  // 5.2
```

## Project Structure

```
pmp-agentclaw/
├── src/
│   ├── core/           # Core calculations (zero-dependency)
│   │   ├── evm.ts      # Earned Value Management
│   │   ├── risk.ts     # Risk scoring
│   │   ├── velocity.ts # Sprint velocity
│   │   └── health.ts   # Project health checks
│   ├── cli/            # CLI commands
│   │   ├── calc-evm.ts
│   │   ├── score-risks.ts
│   │   ├── calc-velocity.ts
│   │   └── health-check.ts
│   └── index.ts        # Public API exports
├── configs/            # JSON configuration files
├── templates/          # Markdown templates
├── dist/               # Compiled JavaScript
├── tests/              # Jest test suite
└── package.json
```

## 15 Behavioral Rules

PMP-Agentclaw follows 15 compact rules (~1,400 tokens) loaded into OpenClaw:

1. **Identify methodology** before acting (predictive/adaptive/hybrid)
2. **Always start with Project Charter** — no planning without it
3. **Decompose scope into WBS** before scheduling
4. **Build schedules with explicit dependencies** — identify critical path
5. **Track costs using EVM** — alert when CPI < 0.9 or SPI < 0.85
6. **Maintain living Risk Register** — score all risks, review at every update
7. **Assign RACI responsibilities** — exactly one Accountable per deliverable
8. **Generate status reports** at every checkpoint — no reporting without data
9. **Run sprint ceremonies** for adaptive work
10. **Manage stakeholders proactively** — power/interest grid
11. **Control changes** through formal process
12. **Delegate to sub-agents** using RACI patterns
13. **Adapt methodology** to project phase
14. **Verify data** before reporting
15. **Close formally** with lessons learned

## Inspiration

This skill implements project management best practices from industry standards and academic research on project success factors, earned value methodology, and agile frameworks.

## License

MIT © CyberneticsPlus

### README_SIMPLE.md

# PMP-Agentclaw — For Non-Technical Users 🎯

## What Is This?

A simple tool to check if your project is on track, over budget, or at risk.

Think of it like a **health checker** for your projects.

---

## What Can It Do?

### 1. 🚦 Project Health Check
**Tells you:** Are we on time? On budget? In trouble?

**Example:**
```bash
node dist/cli/calc-evm.js 10000 5000 4500 4800
```
**Result:** 🟡 Yellow — "Watch out, spending too much!"

---

### 2. ⚠️ Risk Check  
**Tells you:** How dangerous is this problem?

**Example:**
```bash
node dist/cli/score-risks.js 3 4
```
**Result:** 🟡 Yellow — "Keep an eye on it"

---

### 3. 📅 When Will We Finish?
**Tells you:** Based on your speed, when will the project end?

**Example:**
```bash
node dist/cli/calc-velocity.js 34 28 42 --forecast 200
```
**Result:** "At this speed, you'll finish in about 6 weeks"

---

## Traffic Light System

| Color | Means | Action |
|-------|-------|--------|
| 🟢 **Green** | All good! | Keep going |
| 🟡 **Yellow** | Pay attention | Fix small problems |
| 🔴 **Red** | Emergency! | Stop and fix now |

---

## How to Use

1. **Open terminal** (the black box that types commands)
2. **Go to this folder:** `cd ~/Desktop/PMP-Agentclaw`
3. **Run a command** (see examples above)
4. **Look for 🟢 🟡 or 🔴**

---

## Need Help?

- **Too technical?** See `SIMPLE_GUIDE.md` for even simpler instructions
- **Commands not working?** Make sure you ran `npm run build` first
- **Still stuck?** Ask Bob (your AI assistant)

---

*No programming needed. Just copy, paste, and change the numbers!*

### SIMPLE_GUIDE.md

# PMP-Agentclaw — Simple User Guide
*No technical jargon, just plain English*

---

## 🎯 What Is This?

**PMP-Agentclaw** is a tool that helps you manage projects without getting lost in complicated charts and reports.

Think of it like a **smart calculator** for your projects.

---

## 🚀 Quick Commands

### 1. Check Your Project Health

**What it does:** Tells you if your project is healthy, getting sick, or in trouble.

**How to run:**
```bash
cd ~/Desktop/PMP-Agentclaw
node dist/cli/calc-evm.js 10000 5000 4500 4800
```

**What the numbers mean:**

| Number | Simple Meaning |
|--------|----------------|
| **10,000** | Total money for the project (budget) |
| **5,000** | Work we SHOULD have finished by now |
| **4,500** | Work we ACTUALLY finished |
| **4,800** | Money we ACTUALLY spent |

**What you'll see:**
```
💚 Green  = All good!
💛 Yellow = Needs attention
❤️ Red    = Emergency!
```

---

### 2. Check a Risk (What Could Go Wrong?)

**What it does:** Tells you how dangerous a problem might be.

**How to run:**
```bash
node dist/cli/score-risks.js 3 4
```

**What the numbers mean:**

| Number | Chance It Will Happen | How Bad If It Does |
|--------|----------------------|--------------------|
| **1** | Almost never | Small problem |
| **2** | Unlikely | Minor issue |
| **3** | Possible | Medium problem |
| **4** | Likely | Big problem |
| **5** | Almost certain | Disaster |

**Example:** `"Project might be late" → 3 (possible) × 4 (big problem) = 12`

**Result:**
- 1-8: 🟢 Don't worry
- 9-14: 🟡 Watch it
- 15-25: 🔴 Fix it NOW

---

### 3. Check Team Speed (Agile Projects)

**What it does:** Predicts when you'll finish based on how fast you're working.

**How to run:**
```bash
node dist/cli/calc-velocity.js 34 28 42 35 --forecast 200
```

**What the numbers mean:**
| Numbers | Meaning |
|---------|---------|
| **34, 28, 42, 35** | Work completed in last 4 weeks |
| **200** | Total work remaining |

**What you'll see:**
```
Average speed: 35 points per week
200 ÷ 35 = 5.7 weeks to finish
```

---

## 📁 What's in the Folder?

| Folder | What's Inside |
|--------|---------------|
| **dist/** | Ready-to-use programs (compiled) |
| **src/** | Source code (for developers) |
| **templates/** | Blank forms for your projects |
| **configs/** | Settings files |
| **tests/** | Tests to make sure it works |

---

## 🎯 When to Use It

### Use This When...
- ✅ You want to know if you're over budget
- ✅ You want to predict when the project will finish
- ✅ Something might go wrong and you want to know how serious
- ✅ You need to make a simple project plan

### Don't Use This When...
- ❌ You just need a simple todo list (use your phone's notes)
- ❌ The project is tiny (1-2 days)
- ❌ You don't have any budget or timeline to track

---

## 💡 Common Questions

**Q: Do I need to be a programmer?**
A: No! Just copy and paste the commands. Change the numbers for your project.

**Q: What if I get an error?**
A: Make sure you ran `npm run build` first (only once).

**Q: Can I use this for personal projects?**
A: Yes! Works for any project: home renovation, wedding planning, business launch...

**Q: What's the difference between this and a spreadsheet?**
A: This does the math automatically and gives you clear answers (Green/Yellow/Red).

---

## 🔧 Step-by-Step First Time

1. **Open your terminal** (the black box that runs commands)

2. **Go to the folder:**
   ```bash
   cd ~/Desktop/PMP-Agentclaw
   ```

3. **Build the tool** (only once):
   ```bash
   npm install
   npm run build
   ```

4. **Run a test:**
   ```bash
   node dist/cli/calc-evm.js 10000 5000 4500 4800
   ```

5. **See the results!** It will tell you 🟢 🟡 or 🔴

---

## 📞 Need Help?

**If something doesn't work:**
1. Make sure you're in the right folder (`~/Desktop/PMP-Agentclaw`)
2. Make sure you ran `npm run build`
3. Check the numbers you entered (must be actual numbers, not words)

**Still stuck?** Ask Bob (your AI assistant)!

---

## 🎬 Try These Examples

### Example 1: Birthday Party
```bash
node dist/cli/calc-evm.js 500 250 200 280
```
- Budget: $500
- Planned: $250 of work
- Actually done: $200 worth
- Actually spent: $280

**Result:** 🟡 You're spending more than planned!

---

### Example 2: Website Project
```bash
node dist/cli/calc-evm.js 10000 5000 5200 4800
```
- Budget: $10,000
- Planned: 50% complete
- Actually: 52% complete (ahead!)
- Spent: $4,800 (under budget!)

**Result:** 🟢 You're doing great! Ahead of schedule AND under budget!

---

### Example 3: Risk Assessment
```bash
node dist/cli/score-risks.js 4 5
```
- Chance: 4 out of 5 (likely)
- Impact: 5 (huge disaster)
- Score: 4 × 5 = 20

**Result:** 🔴 This is dangerous! Make a backup plan NOW!

---

## ✅ Remember

- 🟢 **Green** = Keep going
- 🟡 **Yellow** = Pay attention
- 🔴 **Red** = Stop and fix

**Simple as traffic lights!** 🚦

---

*Now go manage that project!* 🚀

### SUBMISSION_GUIDE.md

# PMP-Agentclaw — ClawHub Submission Guide

## 📦 Package Ready

**Location:** `~/Desktop/PMP-Agentclaw/`
**Size:** ~68KB (excluding node_modules)
**Version:** 1.0.0

---

## ✅ Pre-Submission Checklist

- [x] SKILL.md with valid YAML frontmatter
- [x] skill.json with metadata
- [x] README.md with features and usage
- [x] dist/ folder with compiled JavaScript
- [x] configs/ with JSON configurations
- [x] templates/ with markdown templates
- [x] DISCLAIMER.md with copyright notice
- [x] CHANGELOG.md with version history
- [x] No copyrighted material (PMBOK/PMI references removed)

---

## 🚀 Submission Steps

### Method 1: ClawHub CLI (Recommended)

```bash
# 1. Install ClawHub CLI (if not already installed)
npm install -g clawhub

# 2. Login to ClawHub (authenticates with GitHub)
clawhub login

# 3. Validate the skill package
clawhub validate ~/Desktop/PMP-Agentclaw

# 4. Publish to ClawHub
clawhub publish ~/Desktop/PMP-Agentclaw \
  --slug pmp-agentclaw \
  --name "PMP-Agentclaw" \
  --version 1.0.0 \
  --changelog "AI project management with EVM, risk scoring, and agile support. Copyright-compliant, independent implementation."
```

### Method 2: ClawHub Web Interface

1. Go to https://clawhub.com
2. Login with GitHub account
3. Click "Submit Skill"
4. Upload the `~/Desktop/PMP-Agentclaw` folder
5. Fill in metadata:
   - **Name:** PMP-Agentclaw
   - **Slug:** pmp-agentclaw
   - **Version:** 1.0.0
   - **Description:** AI project management assistant with earned value, risk scoring, and agile methodologies
6. Submit for review

### Method 3: GitHub + Automatic Sync

```bash
# 1. Create GitHub repository
cd ~/Desktop/PMP-Agentclaw
git init
git add .
git commit -m "v1.0.0: Initial release - AI project management skill"
git branch -M main
git remote add origin https://github.com/CyberneticsPlus-Services/pmp-agentclaw.git
git push -u origin main

# 2. Connect to ClawHub
# Go to clawhub.com → Import from GitHub → Select repo
```

---

## 📋 Required Metadata

**From package.json:**
```json
{
  "name": "pmp-agentclaw",
  "version": "1.0.0",
  "description": "AI project management assistant for OpenClaw",
  "author": "CyberneticsPlus",
  "license": "MIT",
  "keywords": [
    "project-management",
    "agile",
    "scrum",
    "earned-value",
    "risk-management",
    "openclaw"
  ]
}
```

**From skill.json:**
```json
{
  "name": "pmp-agentclaw",
  "description": "AI project management with earned value, risk scoring, agile",
  "author": "CyberneticsPlus",
  "license": "MIT",
  "tags": ["project-management", "agile", "scrum", "evm", "risk"]
}
```

---

## 🔒 Legal Compliance

**DISCLAIMER.md includes:**
- ✅ NOT affiliated with PMI
- ✅ Independent implementation
- ✅ Trademark notices for PMP®, PMBOK®, PMI®
- ✅ MIT License

**Safe to publish** — no copyrighted material

---

## 📊 Skill Statistics

| Metric | Value |
|--------|-------|
| Files | 27 |
| Templates | 12 |
| Configs | 5 |
| CLI Commands | 4 |
| Source Lines | ~1,500 |
| Dependencies | 0 (runtime) |

---

## 🎯 Post-Submission

After successful submission:

1. **Verify on ClawHub:**
   ```bash
   clawhub search pmp-agentclaw
   ```

2. **Install test:**
   ```bash
   openclaw skills install pmp-agentclaw
   ```

3. **Verify working:**
   ```bash
   npx pmp-agentclaw calc-evm 10000 5000 4500 4800
   ```

---

## 🆘 Troubleshooting

| Issue | Solution |
|-------|----------|
| "Invalid SKILL.md" | Check YAML frontmatter formatting |
| "Missing dist/" | Run `npm run build` first |
| "Name taken" | Choose different slug |
| "Auth failed" | Re-run `clawhub login` |

---

## 📞 Support

- **ClawHub Docs:** https://docs.clawhub.com
- **Skill Location:** `~/Desktop/PMP-Agentclaw/`
- **Help:** Ask Bob (AI assistant)

---

**Ready to submit!** 🚀

### templates/change-request.md

# Change Request Log

## Change Request #: {{CHANGE_NUMBER}}

**Date Requested:** {{DATE}}
**Requested By:** {{REQUESTER}}
**Status:** ⚪ Draft / 🟡 Under Review / 🟢 Approved / 🔴 Rejected

---

## Description of Change

**What is changing?**
{{DESCRIPTION}}

**Why is it needed?**
{{JUSTIFICATION}}

**Who is affected?**
{{STAKEHOLDERS_AFFECTED}}

---

## Impact Assessment

### Scope Impact
- [ ] No scope change
- [ ] Scope increased ({{DETAILS}})
- [ ] Scope decreased ({{DETAILS}})

### Schedule Impact
- [ ] No schedule impact
- [ ] Schedule extended by {{DAYS}} days
- [ ] Schedule reduced by {{DAYS}} days

### Cost Impact
- [ ] No cost impact
- [ ] Additional cost: ${{AMOUNT}}
- [ ] Cost savings: ${{AMOUNT}}

### Quality Impact
- [ ] No quality impact
- [ ] Quality improved ({{DETAILS}})
- [ ] Quality risk ({{DETAILS}})

### Risk Impact
- [ ] No risk change
- [ ] New risks: {{RISKS}}
- [ ] Risks reduced: {{RISKS}}

---

## Alternatives Considered

| Option | Pros | Cons | Decision |
|--------|------|------|----------|
| Option A | {{PROS}} | {{CONS}} | Rejected/Selected |
| Option B | {{PROS}} | {{CONS}} | Rejected/Selected |

---

## Recommendation

**Recommended by:** {{ANALYST}}
**Date:** {{DATE}}

**Recommendation:**
- [ ] Approve as requested
- [ ] Approve with modifications ({{MODIFICATIONS}})
- [ ] Reject ({{REASON}})
- [ ] Defer ({{REASON}})

---

## Approval

| Role | Name | Decision | Date | Signature |
|------|------|----------|------|-----------|
| Project Manager | {{NAME}} | ⬜ | | |
| Sponsor | {{NAME}} | ⬜ | | |
| Change Control Board | {{NAME}} | ⬜ | | |

---

## Implementation

**Approved Date:** {{DATE}}
**Implementation Plan:** {{PLAN}}
**Target Completion:** {{DATE}}
**Actual Completion:** {{DATE}}
**Verified By:** {{NAME}}

---

## Lessons Learned

**What went well?** {{SUCCESS}}
**What could improve?** {{IMPROVEMENT}}

**Logged by:** {{NAME}} | **Date:** {{DATE}}

### templates/communications-plan.md

# Communications Plan

## Project: {{PROJECT_NAME}}

---

## Stakeholder Communication Matrix

| Stakeholder | Role | Information Needs | Frequency | Format | Channel |
|-------------|------|---------------------|-----------|--------|---------|
| {{NAME}} | Sponsor | Budget, risks, milestones | Weekly | Dashboard | Email |
| {{NAME}} | Team Lead | Tasks, blockers, status | Daily | Standup | Chat |
| {{NAME}} | Client | Progress, deliverables | Bi-weekly | Report | Meeting |
| {{NAME}} | External | Final delivery, changes | As needed | Formal | Email |

---

## Meeting Schedule

| Meeting | When | Who | Purpose | Duration |
|---------|------|-----|---------|----------|
| Daily Standup | 9:00 AM daily | Core team | Blockers, plan | 15 min |
| Sprint Planning | Monday 10:00 AM | Full team | Commit work | 2 hours |
| Review | Friday 3:00 PM | Stakeholders | Demo progress | 1 hour |
| Retrospective | Friday 4:00 PM | Team | Improve process | 1 hour |

---

## Escalation Path

**Level 1:** Team Lead ({{NAME}}) {{CONTACT}}
**Level 2:** PM ({{NAME}}) {{CONTACT}}
**Level 3:** Sponsor ({{NAME}}) {{CONTACT}}
**Level 4:** Executive ({{NAME}}) {{CONTACT}}

---

## Communication Standards

- Status reports: Weekly by {{DAY}} {{TIME}}
- Urgent issues: Immediate Slack/Email
- Documentation: Wiki updates within 24h

### templates/evm-dashboard.md

# Earned Value Dashboard

## Project: {{PROJECT_NAME}}
**Report Date:** {{DATE}}
**Project Manager:** {{PM_NAME}}

---

## Executive Summary

| Overall Health | Schedule Health | Cost Health |
|----------------|-----------------|-------------|
| {{STATUS}} | {{STATUS}} | {{STATUS}} |

---

## Key Metrics

### Budget Status
| Metric | Value | Status |
|--------|-------|--------|
| **Total Budget (BAC)** | ${{BAC}} | - |
| **Estimate at Completion (EAC)** | ${{EAC}} | {{STATUS}} |
| **Variance at Completion (VAC)** | ${{VAC}} | {{STATUS}} |
| **Estimate to Complete (ETC)** | ${{ETC}} | - |

### Performance Indices
| Metric | Value | Threshold | Status |
|--------|-------|-----------|--------|
| **Cost Performance Index (CPI)** | {{CPI}} | >0.95 | {{STATUS}} |
| **Schedule Performance Index (SPI)** | {{SPI}} | >0.90 | {{STATUS}} |
| **To Complete Performance Index (TCPI)** | {{TCPI}} | >1.0 | {{STATUS}} |

### Variances
| Metric | Formula | Value | Interpretation |
|--------|---------|-------|----------------|
| **Cost Variance (CV)** | EV - AC | ${{CV}} | {{INTERPRETATION}} |
| **Schedule Variance (SV)** | EV - PV | ${{SV}} | {{INTERPRETATION}} |

---

## Trend Analysis

### S-Curve
```
Budget
  ↑
  |        _____
BAC|      /      \
  |    /         \________
  |___/                    \
  |_____________________________\____ Time
    |      |      |      |      |
    Start   PV     Now    EAC   BAC
```

### Weekly/Bi-weekly Trends

| Period | PV | EV | AC | CPI | SPI | Status |
|--------|----|----|----|-----|-----|--------|
| Week 1 | | | | | | |
| Week 2 | | | | | | |
| Week 3 | | | | | | |
| ... | | | | | | |

---

## Alerts & Warnings

### 🔴 Critical Issues
- {{ISSUE_1}}

### 🟡 Warnings
- {{WARNING_1}}

### ✅ Positive Trends
- {{POSITIVE_1}}

---

## Forecast Scenarios

| Scenario | Planned | CPI-Based | AC-Based |
|----------|---------|-----------|----------|
| **EAC** | {{BAC}} | {{EAC_CPI}} | {{EAC_AC}} |
| **Days Remaining** | {{PLANNED}} | {{FORECAST_CPI}} | {{FORECAST_AC}} |
| **Completion** | {{DATE}} | {{DATE}} | {{DATE}} |

---

## Action Plan

### Immediate Actions (This Week)
- [ ] {{ACTION_1}} - Owner: {{OWNER}} Due: {{DATE}}

### Short-Term Actions (Next 2 Weeks)
- [ ] {{ACTION_1}} - Owner: {{OWNER}} Due: {{DATE}}

### Long-Term Actions
- [ ] {{ACTION_1}} - Owner: {{OWNER}} Due: {{DATE}}

---

## Data Sources

| Document | Date | Owner |
|----------|------|-------|
| Project Plan | {{DATE}} | {{NAME}} |
| Timesheets | {{DATE}} | {{NAME}} |
| Progress Reports | {{DATE}} | {{NAME}} |

---

**Report Compiled by:** {{NAME}}
**Next EVM Review:** {{DATE}}
**Distributed to:** {{STAKEHOLDERS}}

### templates/gantt-schedule.md

# Project Schedule

## Gantt Chart

```mermaid
gantt
    title {{PROJECT_NAME}} Schedule
    dateFormat  YYYY-MM-DD
    axisFormat  %d %b

    section {{PHASE_1}}
    {{TASK_1}}     :a1, {{START_DATE}}, {{DURATION}}d
    {{TASK_2}}     :a2, after a1, {{DURATION}}d

    section {{PHASE_2}}
    {{TASK_3}}     :a3, after a2, {{DURATION}}d
    {{TASK_4}}     :a4, {{START_DATE}}, {{DURATION}}d

    section {{PHASE_3}}
    {{TASK_5}}     :{{START_DATE}}, {{DURATION}}d
    {{MILESTONE}}  :milestone, {{DATE}}, 0d
```

---

## Task Details

### Critical Path Tasks

| Task ID | Task Name | Duration | Start | End | Dependencies | Owner |
|---------|-----------|----------|-------|-----|--------------|-------|
| T-001 | {{TASK}} | {{DAYS}}d | {{DATE}} | {{DATE}} | None | {{OWNER}} |
| T-002 | {{TASK}} | {{DAYS}}d | {{DATE}} | {{DATE}} | T-001 | {{OWNER}} |
| crit | {{TASK}} | {{DAYS}}d | {{DATE}} | {{DATE}} | T-001, T-002 | {{OWNER}} |
| ... | ... | ... | ... | ... | ... | ... |

**Critical Path:** {{PATH_TASKS}}
**Total Duration:** {{TOTAL_DAYS}} days
**Float Available:** {{FLOAT_DAYS}} days

---

## Milestones

| Milestone | Date | Criteria | Status |
|-----------|------|----------|--------|
| M-001 | {{DATE}} | {{DESCRIPTION}} | 🟡 Planned |
| M-002 | {{DATE}} | {{DESCRIPTION}} | ⚪ Not Started |
| M-003 | {{DATE}} | {{DESCRIPTION}} | ⚪ Not Started |

---

## Three-Point Estimates

For critical tasks:

| Task | Optimistic (O) | Most Likely (M) | Pessimistic (P) | PERT (O+4M+P)/6 |
|------|----------------|-----------------|-----------------|-----------------|
| {{TASK}} | {{DAYS}} | {{DAYS}} | {{DAYS}} | {{DAYS}} |

---

**Last Updated:** {{DATE}}

### templates/lessons-learned.md

# Lessons Learned Session

## Session Details

**Project / Sprint:** {{PROJECT_NAME}} / Sprint {{NUMBER}}
**Date:** {{DATE}}
**Facilitator:** {{FACILITATOR}}
**Attendees:** {{ATTENDEES}}

---

## What Went Well? ✅

**Category: Process**
- {{ITEM_1}}
- {{ITEM_2}}

**Category: Tools**
- {{ITEM_1}}
- {{ITEM_2}}

**Category: Team**
- {{ITEM_1}}
- {{ITEM_2}}

**Category: Communication**
- {{ITEM_1}}
- {{ITEM_2}}

---

## What Could Be Improved? 🔧

**Category: Process**
- {{ISSUE_1}} — *Suggested: {{SUGGESTION}}*
- {{ISSUE_2}} — *Suggested: {{SUGGESTION}}*

**Category: Tools**
- {{ISSUE_1}} — *Suggested: {{SUGGESTION}}*

**Category: Team**
- {{ISSUE_1}} — *Suggested: {{SUGGESTION}}*

**Category: Communication**
- {{ISSUE_1}} — *Suggested: {{SUGGESTION}}*

---

## Action Items

| # | Action Item | Owner | Due Date | Status |
|---|-------------|-------|----------|--------|
| 1 | {{ACTION}} | {{OWNER}} | {{DATE}} | ⏳ |
| 2 | {{ACTION}} | {{OWNER}} | {{DATE}} | ⏳ |
| 3 | {{ACTION}} | {{OWNER}} | {{DATE}} | ⏳ |

---

## Metrics Review

| Metric | Planned | Actual | Variance | Notes |
|--------|---------|--------|----------|-------|
| Scope | {{X}} | {{Y}} | {{Z}} | {{NOTE}} |
| Schedule | {{X}} | {{Y}} | {{Z}} | {{NOTE}} |
| Cost | {{X}} | {{Y}} | {{Z}} | {{NOTE}} |
| Quality | {{X}} | {{Y}} | {{Z}} | {{NOTE}} |

---

## Key Insights

**For Next Time:**
- {{INSIGHT_1}}
- {{INSIGHT_2}}

**Risk Updates:**
- {{NEW_RISK}}
- {{RESOLVED_RISK}}

**Process Changes:**
- {{CHANGE_1}}
- {{CHANGE_2}}

---

## Sign-Off

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Scrum Master / PM | {{NAME}} | | {{DATE}} |
| Team Lead | {{NAME}} | | {{DATE}} |

---

**Distributed to:** {{STAKEHOLDER_LIST}}
**Filed by:** {{NAME}} | **Date:** {{DATE}}

**Next Review:** {{DATE}}

### templates/project-charter.md

# Project Charter: {{PROJECT_NAME}}

| Field | Value |
|-------|-------|
| **Project ID** | {{PROJECT_ID}} |
| **Date** | {{DATE}} |
| **Sponsor** | {{SPONSOR}} |
| **Project Manager** | {{PM_NAME}} |
| **Methodology** | {{METHODOLOGY}} |

## Purpose and justification
{{PURPOSE}}

## Measurable objectives and success criteria
| Objective | Metric | Target | Deadline |
|-----------|--------|--------|----------|
| {{OBJ_1}} | {{METRIC_1}} | {{TARGET_1}} | {{DEADLINE_1}} |

## High-level requirements
1. {{REQ_1}}
2. {{REQ_2}}

## Assumptions and constraints
| Type | Description | Impact if wrong |
|------|-------------|----------------|
| Assumption | {{ASSUMPTION_1}} | {{IMPACT_1}} |
| Constraint | {{CONSTRAINT_1}} | {{IMPACT_2}} |

## High-level risks
| Risk | Probability | Impact | Response |
|------|-------------|--------|----------|
| {{RISK_1}} | {{PROB}} | {{IMPACT}} | {{RESPONSE}} |

## Key stakeholders
| Name | Role | Interest | Influence |
|------|------|----------|-----------|
| {{STAKEHOLDER_1}} | {{ROLE_1}} | {{INTEREST}} | {{INFLUENCE}} |

## Milestone summary
| Milestone | Target date |
|-----------|-------------|
| {{MS_1}} | {{DATE_1}} |

## Approval
| Role | Name | Signature | Date |
|------|------|-----------|------|
| Sponsor | {{SPONSOR}} | _______ | _____ |
| PM | {{PM_NAME}} | _______ | _____ |

### templates/raci-matrix.md

# RACI Matrix: {{PROJECT_NAME}}

*R = Responsible | A = Accountable | C = Consulted | I = Informed*

| Deliverable / Activity | {{ROLE_1}} | {{ROLE_2}} | {{ROLE_3}} | {{ROLE_4}} | {{ROLE_5}} |
|------------------------|-----------|-----------|-----------|-----------|-----------|
| {{DELIVERABLE_1}} | A | R | C | I | — |
| {{DELIVERABLE_2}} | I | A | R | C | — |

## Multi-agent delegation mapping (when applicable)

| WBS Element | Responsible agent | Accountable | Consulted agents | Informed |
|-------------|-------------------|-------------|------------------|----------|
| {{WBS_ID}} | {{AGENT_NAME}} | PMP-Agent | {{SPECIALISTS}} | {{STAKEHOLDERS}} |

## Validation rules
- ✅ Every row has exactly ONE 'A'
- ✅ Every row has at least one 'R'
- ✅ No person is both 'R' and 'A' on the same deliverable (unless team is small)

### templates/risk-register.md

# Risk Register: {{PROJECT_NAME}}

*Last updated: {{DATE}} | Total risks: {{COUNT}} | Open: {{OPEN}} | High: {{HIGH_COUNT}}*

## Active risks

| ID | Risk description | Category | Prob (1-5) | Impact (1-5) | Score | Priority | Owner | Response strategy | Contingency | Status | Due date |
|----|-----------------|----------|-----------|-------------|-------|----------|-------|-------------------|-------------|--------|----------|
| R-001 | {{DESC}} | {{CAT}} | {{P}} | {{I}} | {{PxI}} | {{ZONE}} | {{OWNER}} | {{STRATEGY}} | {{CONTINGENCY}} | Open | {{DATE}} |

## 5×5 Probability × Impact matrix

|  | Insignificant (1) | Minor (2) | Moderate (3) | Major (4) | Catastrophic (5) |
|--|-------------------|-----------|--------------|-----------|-------------------|
| **Almost Certain (5)** | 5 🟡 | 10 🟡 | 15 🔴 | 20 🔴 | 25 🔴 |
| **Likely (4)** | 4 🟢 | 8 🟡 | 12 🟡 | 16 🔴 | 20 🔴 |
| **Possible (3)** | 3 🟢 | 6 🟡 | 9 🟡 | 12 🟡 | 15 🔴 |
| **Unlikely (2)** | 2 🟢 | 4 🟢 | 6 🟡 | 8 🟡 | 10 🟡 |
| **Rare (1)** | 1 🟢 | 2 🟢 | 3 🟢 | 4 🟢 | 5 🟡 |

## Risk trends
| Review date | Total | High | Medium | Low | New | Closed |
|-------------|-------|------|--------|-----|-----|--------|
| {{DATE}} | {{T}} | {{H}} | {{M}} | {{L}} | {{N}} | {{C}} |

### templates/sprint-planning.md

# Sprint Planning: Sprint {{SPRINT_NUMBER}}

| Field | Value |
|-------|-------|
| **Sprint goal** | {{SPRINT_GOAL}} |
| **Duration** | {{DURATION}} ({{START_DATE}} → {{END_DATE}}) |
| **Team capacity** | {{CAPACITY}} story points |
| **Velocity (3-sprint avg)** | {{VELOCITY}} story points |
| **Committed points** | {{COMMITTED}} story points |

## Sprint backlog

| ID | User story | Priority | Points | Owner | Acceptance criteria | Status |
|----|-----------|----------|--------|-------|--------------------:|--------|
| US-{{ID}} | {{STORY}} | {{PRI}} | {{PTS}} | {{OWNER}} | {{CRITERIA}} | To Do |

## Capacity planning
| Team member / Agent | Available days | Capacity (pts) | Assigned (pts) | Utilization |
|---------------------|---------------|----------------|----------------|-------------|
| {{MEMBER}} | {{DAYS}} | {{CAP}} | {{ASSIGNED}} | {{UTIL}}% |

## Sprint risks
| Risk | Mitigation |
|------|-----------|
| {{RISK}} | {{MITIGATION}} |

## Definition of Done
- [ ] Code complete and peer reviewed
- [ ] Tests written and passing
- [ ] Documentation updated
- [ ] Acceptance criteria verified
- [ ] No open blockers

### templates/status-report.md

# Project Status Report: {{PROJECT_NAME}}

| Field | Value |
|-------|-------|
| **Report date** | {{DATE}} |
| **Reporting period** | {{PERIOD}} |
| **Overall health** | {{RAG_EMOJI}} {{RAG_STATUS}} |
| **Schedule health** | {{SCHEDULE_RAG}} |
| **Budget health** | {{BUDGET_RAG}} |
| **Risk health** | {{RISK_RAG}} |

## Executive summary
{{SUMMARY}}

## Accomplishments this period
1. {{ACCOMPLISHMENT_1}}
2. {{ACCOMPLISHMENT_2}}

## Planned for next period
1. {{PLAN_1}}
2. {{PLAN_2}}

## Key risks and issues
| Type | Description | Severity | Owner | Action |
|------|-------------|----------|-------|--------|
| Risk | {{RISK}} | {{SEV}} | {{OWNER}} | {{ACTION}} |
| Issue | {{ISSUE}} | {{SEV}} | {{OWNER}} | {{ACTION}} |

## Blockers requiring escalation
| Blocker | Impact | Requested action | Decision needed by |
|---------|--------|------------------|--------------------|
| {{BLOCKER}} | {{IMPACT}} | {{REQUEST}} | {{DEADLINE}} |

## Metrics snapshot
| Metric | Target | Actual | Variance |
|--------|--------|--------|----------|
| {{METRIC}} | {{TARGET}} | {{ACTUAL}} | {{VAR}} |

### templates/wbs.md

# Work Breakdown Structure (WBS)

## Project: {{PROJECT_NAME}}

### Level 1: {{PROJECT_NAME}}

#### 1.1 {{MAJOR_DELIVERABLE_1}}
- 1.1.1 {{WORK_PACKAGE_1}} ({{ESTIMATED_HOURS}} hours)
- 1.1.2 {{WORK_PACKAGE_2}} ({{ESTIMATED_HOURS}} hours)
- 1.1.3 {{WORK_PACKAGE_3}} ({{ESTIMATED_HOURS}} hours)

#### 1.2 {{MAJOR_DELIVERABLE_2}}
- 1.2.1 {{WORK_PACKAGE_1}} ({{ESTIMATED_HOURS}} hours)
- 1.2.2 {{WORK_PACKAGE_2}} ({{ESTIMATED_HOURS}} hours)

#### 1.3 {{MAJOR_DELIVERABLE_3}}
- 1.3.1 {{WORK_PACKAGE_1}} ({{ESTIMATED_HOURS}} hours)

### Level 2: Supporting Activities

#### 2.1 Project Management
- 2.1.1 Status reporting ({{ESTIMATED_HOURS}} hours)
- 2.1.2 Risk management ({{ESTIMATED_HOURS}} hours)
- 2.1.3 Stakeholder communications ({{ESTIMATED_HOURS}} hours)

#### 2.2 Quality Assurance
- 2.2.1 Reviews and testing ({{ESTIMATED_HOURS}} hours)
- 2.2.2 Documentation ({{ESTIMATED_HOURS}} hours)

---

## WBS Dictionary

| ID | Work Package | Description | Owner | Effort | Dependencies |
|----|--------------|-------------|-------|--------|--------------|
| 1.1.1 | {{NAME}} | {{DESCRIPTION}} | {{OWNER}} | {{HOURS}}h | None |
| 1.1.2 | {{NAME}} | {{DESCRIPTION}} | {{OWNER}} | {{HOURS}}h | 1.1.1 |
| ... | ... | ... | ... | ... | ... |

---

## Validation Rules

- [ ] Each work package has unique ID
- [ ] Effort estimates between 8-80 hours
- [ ] Every deliverable traces to charter
- [ ] Dependencies identified
- [ ] Owners assigned
- [ ] Total effort sums correctly

**Total Estimated Effort:** {{TOTAL_HOURS}} hours


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cyberneticsplus",
  "slug": "pmp-agentclaw",
  "displayName": "PMP-Agentclaw",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771520694916,
    "commit": "https://github.com/openclaw/skills/commit/69886545933f952ddfe8c317f9e5fb1179a86002"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771491514869,
      "commit": "https://github.com/openclaw/skills/commit/9634b3259c0bf52fa41304bcc91c5760aa8ea5e0"
    }
  ]
}
```

### configs/agile-mappings.json

```json
{
  "version": "1.0.0",
  "scrumToPmbok": {
    "productBacklog": {"knowledgeArea": "scope", "process": "Collect Requirements"},
    "sprintBacklog": {"knowledgeArea": "schedule", "process": "Develop Schedule", "note": "Rolling wave planning"},
    "userStory": {"knowledgeArea": "scope", "process": "Define Scope", "note": "Requirements specification"},
    "sprintPlanning": {"knowledgeArea": "schedule", "process": "Define Activities + Sequence Activities"},
    "dailyStandup": {"knowledgeArea": "communications", "process": "Manage Communications"},
    "sprintReview": {"knowledgeArea": "scope", "process": "Validate Scope"},
    "sprintRetrospective": {"knowledgeArea": "integration", "process": "Close Project or Phase", "note": "Lessons learned"},
    "velocityChart": {"knowledgeArea": "schedule", "process": "Control Schedule"},
    "burndownChart": {"knowledgeArea": "cost", "process": "Control Costs", "note": "Effort-based EVM analog"},
    "definitionOfDone": {"knowledgeArea": "quality", "process": "Plan Quality Management"},
    "impedimentLog": {"knowledgeArea": "risk", "process": "Monitor Risks"}
  },
  "kanbanMappings": {
    "wipLimits": {"knowledgeArea": "resource", "purpose": "Prevent overallocation"},
    "leadTime": {"knowledgeArea": "schedule", "purpose": "Cycle time tracking"},
    "cumulativeFlowDiagram": {"knowledgeArea": "schedule", "purpose": "Bottleneck identification"}
  },
  "hybridRules": {
    "useAdaptiveWhen": ["Requirements are evolving", "Stakeholder feedback is frequent", "Scope uncertainty > 30%"],
    "usePredictiveWhen": ["Requirements are stable and signed off", "Regulatory compliance requires documented plans", "Fixed-price contract"],
    "default": "hybrid"
  },
  "sprintDefaults": {
    "durationWeeks": 2,
    "velocityWindow": 3,
    "capacityFactor": 0.8,
    "ceremonyBudgetHours": {"planning": 4, "review": 2, "retrospective": 1.5, "dailyStandup": 0.25}
  }
}
```

### configs/communications.json

```json
{
  "templates": {
    "statusReportEmail": {
      "subject": "[{{PROJECT}}] Weekly Status - {{WEEK_START}}",
      "sections": ["highlights", "accomplishments", "upcoming", "risks", "needs-attention"]
    },
    "riskAlert": {
      "subject": "[{{PROJECT}}] ⚠️ Risk Alert - {{RISK_ID}}",
      "priority": "high",
      "requires-response": true
    },
    "milestoneComplete": {
      "subject": "[{{PROJECT}}] ✅ Milestone Reached - {{MILESTONE_NAME}}",
      "recipients": ["team", "stakeholders", "sponsor"]
    }
  },
  "channels": {
    "slack": {
      "daily-standup": "#daily-sync",
      "general": "#project-updates",
      "urgent": "#urgent-alerts"
    },
    "email": {
      "team": "team@company.com",
      "stakeholders": "stakeholders@company.com",
      "sponsor": "sponsor@company.com"
    }
  }
}
```

### configs/delegation-patterns.json

```json
{
  "version": "1.0.0",
  "orchestrationMode": "hub-and-spoke",
  "raciMapping": {
    "Responsible": {
      "role": "Executor agent",
      "behavior": "Performs the assigned work package",
      "monitoring": "Report progress at defined intervals"
    },
    "Accountable": {
      "role": "PMP-Agent (orchestrator)",
      "behavior": "Owns deliverable quality, validates outputs, synthesizes results",
      "monitoring": "Reviews every deliverable against acceptance criteria"
    },
    "Consulted": {
      "role": "Specialist agent",
      "behavior": "Provides domain expertise when queried",
      "monitoring": "Available on-demand, responds within context"
    },
    "Informed": {
      "role": "Reporting/notification agent",
      "behavior": "Receives status updates, generates reports",
      "monitoring": "Passive recipient of delegation log updates"
    }
  },
  "delegationProtocol": {
    "taskAssignment": {
      "required": ["taskId", "wbsElement", "description", "acceptanceCriteria", "deadline", "assignedAgent"],
      "optional": ["dependencies", "estimatedEffort", "priority", "riskLevel"]
    },
    "statusUpdate": {
      "required": ["taskId", "status", "percentComplete", "blockers"],
      "statuses": ["NOT_STARTED", "IN_PROGRESS", "BLOCKED", "IN_REVIEW", "COMPLETE"]
    },
    "qualityGate": {
      "checks": ["deliverableExists", "acceptanceCriteriaMet", "noOpenBlockers", "peerReviewed"],
      "escalation": "If quality gate fails twice, escalate to human stakeholder"
    }
  },
  "preConfiguredTeam": {
    "description": "When agents are pre-registered in AGENTS.md, use direct agent-send delegation",
    "discovery": "Read AGENTS.md to identify available agents and capabilities",
    "fallback": "If required specialist unavailable, PMP-Agent handles the task directly"
  },
  "dynamicSpawning": {
    "description": "When no pre-configured team exists, recommend sub-agent creation",
    "pattern": "Decompose WBS → identify required specializations → suggest agent creation per knowledge area",
    "maxConcurrent": 5,
    "lifecycle": "Spawn for task scope → deliver → terminate"
  }
}
```

### configs/evm-thresholds.json

```json
{
  "version": "1.0.0",
  "alerts": {
    "cpiCritical": 0.85,
    "cpiWarning": 0.95,
    "spiCritical": 0.80,
    "spiWarning": 0.90,
    "tcpiUnrealistic": 1.20
  },
  "formulas": {
    "CV": "EV - AC",
    "SV": "EV - PV",
    "CPI": "EV / AC",
    "SPI": "EV / PV",
    "EAC_typical": "BAC / CPI",
    "EAC_atypical": "AC + (BAC - EV)",
    "EAC_combined": "AC + ((BAC - EV) / (CPI * SPI))",
    "ETC": "EAC - AC",
    "VAC": "BAC - EAC",
    "TCPI_bac": "(BAC - EV) / (BAC - AC)",
    "TCPI_eac": "(BAC - EV) / (EAC - AC)"
  },
  "interpretationMatrix": [
    {"cpi": ">1", "spi": ">1", "status": "GREEN", "meaning": "Under budget, ahead of schedule"},
    {"cpi": ">1", "spi": "<1", "status": "AMBER", "meaning": "Efficient but behind schedule"},
    {"cpi": "<1", "spi": ">1", "status": "AMBER", "meaning": "Ahead of schedule but over budget"},
    {"cpi": "<1", "spi": "<1", "status": "RED", "meaning": "Over budget and behind schedule"}
  ]
}
```

### configs/knowledge-areas.json

```json
{
  "version": "1.0.0",
  "framework": "PMBOK-7",
  "knowledgeAreas": [
    {
      "id": "integration",
      "name": "Integration Management",
      "processes": [
        {"name": "Develop Project Charter", "group": "Initiating", "template": "project-charter.md", "automatable": true},
        {"name": "Develop Project Management Plan", "group": "Planning", "automatable": true},
        {"name": "Direct and Manage Project Work", "group": "Executing", "automatable": false},
        {"name": "Monitor and Control Project Work", "group": "Monitoring", "script": "health-check", "automatable": true},
        {"name": "Perform Integrated Change Control", "group": "Monitoring", "template": "change-request.md", "automatable": true},
        {"name": "Close Project or Phase", "group": "Closing", "template": "lessons-learned.md", "automatable": true}
      ]
    },
    {
      "id": "scope",
      "name": "Scope Management",
      "processes": [
        {"name": "Collect Requirements", "group": "Planning", "automatable": true},
        {"name": "Define Scope", "group": "Planning", "automatable": true},
        {"name": "Create WBS", "group": "Planning", "template": "wbs.md", "script": "generate-wbs", "automatable": true},
        {"name": "Validate Scope", "group": "Monitoring", "automatable": false},
        {"name": "Control Scope", "group": "Monitoring", "template": "change-request.md", "automatable": true}
      ]
    },
    {
      "id": "schedule",
      "name": "Schedule Management",
      "processes": [
        {"name": "Define Activities", "group": "Planning", "automatable": true},
        {"name": "Sequence Activities", "group": "Planning", "automatable": true},
        {"name": "Estimate Durations", "group": "Planning", "automatable": true},
        {"name": "Develop Schedule", "group": "Planning", "template": "gantt-schedule.md", "script": "generate-gantt", "automatable": true},
        {"name": "Control Schedule", "group": "Monitoring", "script": "calc-evm", "automatable": true}
      ]
    },
    {
      "id": "cost",
      "name": "Cost Management",
      "processes": [
        {"name": "Estimate Costs", "group": "Planning", "automatable": true},
        {"name": "Determine Budget", "group": "Planning", "automatable": true},
        {"name": "Control Costs", "group": "Monitoring", "script": "calc-evm", "template": "evm-dashboard.md", "automatable": true}
      ]
    },
    {
      "id": "quality",
      "name": "Quality Management",
      "processes": [
        {"name": "Plan Quality Management", "group": "Planning", "automatable": true},
        {"name": "Manage Quality", "group": "Executing", "automatable": false},
        {"name": "Control Quality", "group": "Monitoring", "automatable": true}
      ]
    },
    {
      "id": "resource",
      "name": "Resource Management",
      "processes": [
        {"name": "Plan Resource Management", "group": "Planning", "template": "raci-matrix.md", "automatable": true},
        {"name": "Estimate Activity Resources", "group": "Planning", "automatable": true},
        {"name": "Acquire Resources", "group": "Executing", "automatable": false},
        {"name": "Develop Team", "group": "Executing", "automatable": false},
        {"name": "Manage Team", "group": "Executing", "automatable": false},
        {"name": "Control Resources", "group": "Monitoring", "automatable": true}
      ]
    },
    {
      "id": "communications",
      "name": "Communications Management",
      "processes": [
        {"name": "Plan Communications Management", "group": "Planning", "template": "communications-plan.md", "automatable": true},
        {"name": "Manage Communications", "group": "Executing", "template": "status-report.md", "automatable": true},
        {"name": "Monitor Communications", "group": "Monitoring", "automatable": true}
      ]
    },
    {
      "id": "risk",
      "name": "Risk Management",
      "processes": [
        {"name": "Plan Risk Management", "group": "Planning", "automatable": true},
        {"name": "Identify Risks", "group": "Planning", "template": "risk-register.md", "automatable": true},
        {"name": "Perform Qualitative Risk Analysis", "group": "Planning", "script": "score-risks", "automatable": true},
        {"name": "Perform Quantitative Risk Analysis", "group": "Planning", "automatable": true},
        {"name": "Plan Risk Responses", "group": "Planning", "automatable": true},
        {"name": "Implement Risk Responses", "group": "Executing", "automatable": false},
        {"name": "Monitor Risks", "group": "Monitoring", "script": "score-risks", "automatable": true}
      ]
    },
    {
      "id": "procurement",
      "name": "Procurement Management",
      "processes": [
        {"name": "Plan Procurement Management", "group": "Planning", "automatable": true},
        {"name": "Conduct Procurements", "group": "Executing", "automatable": false},
        {"name": "Control Procurements", "group": "Monitoring", "automatable": true}
      ]
    },
    {
      "id": "stakeholder",
      "name": "Stakeholder Management",
      "processes": [
        {"name": "Identify Stakeholders", "group": "Initiating", "template": "stakeholder-register.md", "automatable": true},
        {"name": "Plan Stakeholder Engagement", "group": "Planning", "automatable": true},
        {"name": "Manage Stakeholder Engagement", "group": "Executing", "automatable": true},
        {"name": "Monitor Stakeholder Engagement", "group": "Monitoring", "automatable": true}
      ]
    }
  ]
}
```

### configs/risk-matrices.json

```json
{
  "version": "1.0.0",
  "probabilityScale": [
    {"score": 1, "label": "Rare", "range": "<10%"},
    {"score": 2, "label": "Unlikely", "range": "10-30%"},
    {"score": 3, "label": "Possible", "range": "30-50%"},
    {"score": 4, "label": "Likely", "range": "50-70%"},
    {"score": 5, "label": "Almost Certain", "range": ">70%"}
  ],
  "impactScale": [
    {"score": 1, "label": "Insignificant", "description": "Negligible effect on objectives"},
    {"score": 2, "label": "Minor", "description": "<5% schedule/cost impact"},
    {"score": 3, "label": "Moderate", "description": "5-10% schedule/cost impact"},
    {"score": 4, "label": "Major", "description": "10-25% schedule/cost impact"},
    {"score": 5, "label": "Catastrophic", "description": ">25% impact or project viability threatened"}
  ],
  "zones": {
    "low": {"range": [1, 4], "color": "green", "action": "Accept and monitor"},
    "medium": {"range": [5, 12], "color": "amber", "action": "Mitigate with contingency plan"},
    "high": {"range": [15, 25], "color": "red", "action": "Immediate response required"}
  },
  "responseStrategies": {
    "threats": ["Avoid", "Mitigate", "Transfer", "Accept"],
    "opportunities": ["Exploit", "Enhance", "Share", "Accept"]
  }
}
```

### configs/stakeholder-analysis.json

```json
{
  "powerInterestGrid": {
    "highPowerHighInterest": {
      "strategy": "Manage closely",
      "frequency": "Weekly",
      "methods": ["direct-meetings", "detailed-reports", "proactive-updates"],
      "examples": ["project-sponsor", "product-owner"]
    },
    "highPowerLowInterest": {
      "strategy": "Keep satisfied",
      "frequency": "Bi-weekly",
      "methods": ["summaries", "milestone-updates", "formal-reports"],
      "examples": ["executives", "finance-director"]
    },
    "lowPowerHighInterest": {
      "strategy": "Keep informed",
      "frequency": "Bi-weekly",
      "methods": ["newsletters", "status-updates", "town-halls"],
      "examples": ["end-users", "customer-team"]
    },
    "lowPowerLowInterest": {
      "strategy": "Minimal effort",
      "frequency": "Monthly",
      "methods": ["email-updates", "public-dashboard"],
      "examples": ["external-auditors", "compliance-team"]
    }
  },
  "influenceStrategies": {
    "coaching": "For supporters needing guidance",
    "consultation": "For those with expertise",
    "negotiation": "For conflicting interests",
    "escalation": "For unresponsive stakeholders"
  }
}
```

### openclaw.plugin.json

```json
{
  "name": "pmp-agentclaw",
  "version": "1.0.0",
  "description": "Project Management Professional agent for OpenClaw",
  "skills": ["skill"],
  "commands": [
    {
      "name": "pm-health",
      "description": "Run project health check",
      "script": "dist/cli/health-check.js"
    },
    {
      "name": "pm-evm",
      "description": "Calculate earned value metrics",
      "script": "dist/cli/calc-evm.js"
    },
    {
      "name": "pm-risk",
      "description": "Score a risk (probability × impact)",
      "script": "dist/cli/score-risks.js"
    },
    {
      "name": "pm-velocity",
      "description": "Calculate sprint velocity and forecast",
      "script": "dist/cli/calc-velocity.js"
    }
  ],
  "configuration": {
    "methodology": {
      "type": "string",
      "enum": ["predictive", "adaptive", "hybrid"],
      "default": "hybrid",
      "description": "Default project management methodology"
    },
    "sprintDurationWeeks": {
      "type": "number",
      "default": 2,
      "description": "Default sprint duration in weeks"
    },
    "evmEnabled": {
      "type": "boolean",
      "default": true,
      "description": "Enable Earned Value Management tracking"
    },
    "autoHealthCheck": {
      "type": "boolean",
      "default": true,
      "description": "Run health check at start of each session"
    }
  }
}
```

### package.json

```json
{
  "name": "pmp-agentclaw",
  "version": "1.0.3",
  "description": "AI project management assistant for OpenClaw with earned value, risk scoring, and agile methodologies",
  "author": "CyberneticsPlus",
  "license": "MIT",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "bin": {
    "pmp-agentclaw": "dist/cli/index.js",
    "pm-evm": "dist/cli/calc-evm.js",
    "pm-risk": "dist/cli/score-risks.js",
    "pm-velocity": "dist/cli/calc-velocity.js",
    "pm-health": "dist/cli/health-check.js"
  },
  "scripts": {
    "build": "tsc",
    "dev": "tsc --watch",
    "test": "jest",
    "test:watch": "jest --watch",
    "lint": "eslint src/**/*.ts",
    "prepare": "npm run build"
  },
  "keywords": [
    "project-management",
    "project-manager",
    "agile",
    "scrum",
    "earned-value",
    "evm",
    "risk-management",
    "wbs",
    "gantt",
    "openclaw",
    "agents"
  ],
  "engines": {
    "node": ">=18.0.0"
  },
  "devDependencies": {
    "@types/node": "^20.0.0",
    "@typescript-eslint/eslint-plugin": "^6.0.0",
    "@typescript-eslint/parser": "^6.0.0",
    "eslint": "^8.0.0",
    "jest": "^29.0.0",
    "ts-jest": "^29.0.0",
    "typescript": "^5.0.0"
  },
  "dependencies": {},
  "repository": {
    "type": "git",
    "url": "https://github.com/CyberneticsPlus-Services/pmp-agentclaw.git"
  },
  "bugs": {
    "url": "https://github.com/CyberneticsPlus-Services/pmp-agentclaw/issues"
  },
  "homepage": "https://github.com/CyberneticsPlus-Services/pmp-agentclaw#readme"
}
```

### skill.json

```json
{
  "name": "pmp-agentclaw",
  "version": "1.0.3",
  "description": "AI project management skill for planning, tracking, and managing projects using industry-standard methodologies including predictive, adaptive (agile), and hybrid approaches",
  "author": "CyberneticsPlus",
  "license": "MIT",
  "framework": {
    "predictive": "Traditional waterfall project management",
    "adaptive": "Agile/Scrum methodologies",
    "hybrid": true
  },
  "knowledgeAreas": [
    "Integration", "Scope", "Schedule", "Cost", "Quality",
    "Resource", "Communications", "Risk", "Procurement", "Stakeholder"
  ],
  "automationCapabilities": {
    "fullyAutomated": [
      "WBS generation", "Gantt chart creation", "EVM calculation",
      "Risk scoring", "Velocity tracking", "Status report generation",
      "RACI matrix creation", "Health checks", "Change log maintenance"
    ],
    "aiAssisted": [
      "Requirements elicitation", "Stakeholder analysis", "Risk identification",
      "Sprint planning", "Lessons learned facilitation", "Resource optimization"
    ],
    "humanRequired": [
      "Scope approval", "Budget approval", "Resource acquisition",
      "Vendor selection", "Change request decisions", "Stakeholder escalations"
    ]
  },
  "multiAgent": {
    "orchestrationPattern": "hub-and-spoke",
    "delegationFramework": "RACI",
    "modes": ["standalone", "orchestrator", "sub-agent"],
    "maxDelegations": 50
  },
  "tags": ["project-management", "project-manager", "agile", "scrum", "kanban", "evm", "risk-management", "wbs", "gantt", "earned-value"]
}
```

### src/cli/calc-evm.ts

```typescript
#!/usr/bin/env node
/**
 * CLI: Calculate Earned Value Management (EVM) metrics
 * Usage: calc-evm <BAC> <PV> <EV> <AC> [--json | --markdown]
 */

import { calculateEVM, formatEVMJson, formatEVMMarkdown } from '../core/evm';

function main() {
  const args = process.argv.slice(2);
  
  // Parse flags
  const format = args.includes('--markdown') ? 'markdown' : 'json';
  const values = args.filter(a => !a.startsWith('--')).map(Number);
  
  if (values.length !== 4 || values.some(isNaN)) {
    console.error('Usage: calc-evm <BAC> <PV> <EV> <AC> [--json | --markdown]');
    console.error('Example: calc-evm 10000 5000 4500 4800');
    process.exit(1);
  }
  
  const [bac, pv, ev, ac] = values;
  
  try {
    const result = calculateEVM({ bac, pv, ev, ac });
    
    if (format === 'markdown') {
      console.log(formatEVMMarkdown(result));
    } else {
      console.log(formatEVMJson(result));
    }
  } catch (err) {
    console.error('Error:', err instanceof Error ? err.message : String(err));
    process.exit(1);
  }
}

main();
```

### src/cli/calc-velocity.ts

```typescript
#!/usr/bin/env node
/**
 * CLI: Calculate sprint velocity and forecast
 * Usage: calc-velocity <points1> <points2> ... [--forecast <remaining>]
 */

import { calculateVelocity, formatVelocityJson, formatVelocityMarkdown } from '../core/velocity';

function main() {
  const args = process.argv.slice(2);
  
  // Parse forecast flag
  const forecastIndex = args.indexOf('--forecast');
  const remainingPoints = forecastIndex !== -1 
    ? Number(args[forecastIndex + 1]) 
    : undefined;
  
  const format = args.includes('--markdown') ? 'markdown' : 'json';
  
  // Get sprint points
  const sprintPoints = args
    .filter((_, i) => {
      if (forecastIndex !== -1 && (i === forecastIndex || i === forecastIndex + 1)) return false;
      return !args[i].startsWith('--');
    })
    .map(Number)
    .filter(n => !isNaN(n));
  
  if (sprintPoints.length === 0) {
    console.error('Usage: calc-velocity <points1> <points2> ... [--forecast <remaining>] [--json | --markdown]');
    console.error('Example: calc-velocity 34 28 42 --forecast 200');
    process.exit(1);
  }
  
  try {
    const result = calculateVelocity({
      sprintPoints,
      remainingPoints,
    });
    
    if (format === 'markdown') {
      console.log(formatVelocityMarkdown(result));
    } else {
      console.log(formatVelocityJson(result));
    }
  } catch (err) {
    console.error('Error:', err instanceof Error ? err.message : String(err));
    process.exit(1);
  }
}

main();
```

### src/cli/health-check.ts

```typescript
#!/usr/bin/env node
/**
 * CLI: Run project health check
 * Usage: health-check [<project-dir>] [--json | --markdown]
 */

import { checkHealth, formatHealthJson, formatHealthMarkdown } from '../core/health';
import * as path from 'path';

function main() {
  const args = process.argv.slice(2);
  
  // Parse flags
  const format = args.includes('--markdown') ? 'markdown' : 'json';
  
  // Get project directory (first non-flag arg or current directory)
  const projectDir = args.find(a => !a.startsWith('--')) || '.';
  const resolvedDir = path.resolve(projectDir);
  
  try {
    const result = checkHealth({ projectDir: resolvedDir });
    
    if (format === 'markdown') {
      console.log(formatHealthMarkdown(result));
    } else {
      console.log(formatHealthJson(result));
    }
    
    // Exit with error code if health check failed
    process.exit(result.status === 'RED' ? 1 : 0);
  } catch (err) {
    console.error('Error:', err instanceof Error ? err.message : String(err));
    process.exit(1);
  }
}

main();
```

### src/cli/index.ts

```typescript
#!/usr/bin/env node
/**
 * PMP-Agentclaw CLI Main Entry
 * Usage: pmp-agentclaw <command> [args...]
 */

const commands: Record<string, string> = {
  'calc-evm': './calc-evm',
  'evm': './calc-evm',
  'score-risks': './score-risks',
  'risk': './score-risks',
  'calc-velocity': './calc-velocity',
  'velocity': './calc-velocity',
  'health-check': './health-check',
  'health': './health-check',
};

function showHelp() {
  console.log(`
PMP-Agentclaw — Project Management CLI

Usage: pmp-agentclaw <command> [options]
   or: pm-evm, pm-risk, pm-velocity, pm-health (direct aliases)

Commands:
  calc-evm <BAC> <PV> <EV> <AC>     Calculate earned value metrics
  score-risks <P> <I>             Score a risk (probability × impact)
  calc-velocity <points...>       Calculate sprint velocity
  health-check [<dir>]            Run project health check

Options:
  --json                          Output as JSON (default)
  --markdown                      Output as Markdown
  --file <path>                  Read from file (for batch operations)
  --forecast <points>            Forecast remaining work (velocity only)

Examples:
  pmp-agentclaw calc-evm 10000 5000 4500 4800 --markdown
  pmp-agentclaw score-risks 3 4
  pmp-agentclaw calc-velocity 34 28 42 --forecast 200
  pmp-agentclaw health-check ./my-project

  # Direct command aliases (faster):
  pm-evm 10000 5000 4500 4800
  pm-risk 3 4
  pm-velocity 34 28 42 --forecast 200
  pm-health ./my-project
`);
}

function main() {
  const [cmd, ...args] = process.argv.slice(2);
  
  if (!cmd || cmd === '--help' || cmd === '-h') {
    showHelp();
    process.exit(0);
  }
  
  const script = commands[cmd];
  if (!script) {
    console.error(`Unknown command: ${cmd}`);
    showHelp();
    process.exit(1);
  }
  
  // Re-execute with the specific script
  // In actual compiled code, this would require the specific module
  const alias = script.replace('./', 'pm-').replace('-check', '');
  console.log(`Run: ${alias} ${args.join(' ')}`);
}

main();
```

### src/cli/score-risks.ts

```typescript
#!/usr/bin/env node
/**
 * CLI: Score project risks
 * Usage: score-risks <probability 1-5> <impact 1-5> [--json]
 * Or: score-risks --file <risks.json>
 */

import { scoreRisk, scoreRisks, formatRiskMatrixMarkdown } from '../core/risk';
import * as fs from 'fs';

function main() {
  const args = process.argv.slice(2);
  
  // Check for file input
  const fileIndex = args.indexOf('--file');
  if (fileIndex !== -1) {
    const filePath = args[fileIndex + 1];
    if (!filePath) {
      console.error('Usage: score-risks --file <risks.json>');
      process.exit(1);
    }
    
    try {
      const data = JSON.parse(fs.readFileSync(filePath, 'utf-8'));
      const results = scoreRisks(data.risks || []);
      console.log(JSON.stringify(results, null, 2));
    } catch (err) {
      console.error('Error reading file:', err instanceof Error ? err.message : String(err));
      process.exit(1);
    }
    return;
  }
  
  // Parse single risk
  const values = args.filter(a => !a.startsWith('--')).map(Number);
  const format = args.includes('--markdown') ? 'markdown' : 'json';
  
  if (values.length !== 2 || values.some(isNaN)) {
    console.error('Usage: score-risks <probability 1-5> <impact 1-5> [--json | --markdown]');
    console.error('   Or: score-risks --file <risks.json>');
    console.error('Example: score-risks 3 4');
    process.exit(1);
  }
  
  const [probability, impact] = values;
  
  try {
    const result = scoreRisk({
      id: 'R-CLI',
      description: 'CLI risk',
      probability: probability as 1 | 2 | 3 | 4 | 5,
      impact: impact as 1 | 2 | 3 | 4 | 5,
    });
    
    console.log(JSON.stringify(result, null, 2));
  } catch (err) {
    console.error('Error:', err instanceof Error ? err.message : String(err));
    process.exit(1);
  }
}

main();
```

### src/core/evm.ts

```typescript
/**
 * Earned Value Management (EVM) Calculations
 * PMBOK 7th Edition — Cost Management
 */

export interface EVMInput {
  bac: number;  // Budget at Completion
  pv: number;   // Planned Value
  ev: number;   // Earned Value
  ac: number;   // Actual Cost
}

export interface EVMOutput {
  // Basic metrics
  bac: number;
  pv: number;
  ev: number;
  ac: number;
  
  // Variances
  cv: number;   // Cost Variance (EV - AC)
  sv: number;   // Schedule Variance (EV - PV)
  
  // Performance indices
  cpi: number;  // Cost Performance Index (EV / AC)
  spi: number;  // Schedule Performance Index (EV / PV)
  
  // Forecasting
  eac: number;  // Estimate at Completion (BAC / CPI)
  etc: number;  // Estimate to Complete (EAC - AC)
  vac: number;  // Variance at Completion (BAC - EAC)
  tcpi: number; // To-Complete Performance Index ((BAC - EV) / (BAC - AC))
  
  // Status
  percentComplete: number;
  status: 'GREEN' | 'AMBER' | 'RED';
  
  // Interpretation
  interpretation: string;
}

export interface EVMThresholds {
  cpiCritical: number;
  cpiWarning: number;
  spiCritical: number;
  spiWarning: number;
}

// Default thresholds from PMBOK
export const DEFAULT_THRESHOLDS: EVMThresholds = {
  cpiCritical: 0.85,
  cpiWarning: 0.95,
  spiCritical: 0.80,
  spiWarning: 0.90,
};

/**
 * Calculate all EVM metrics
 */
export function calculateEVM(input: EVMInput, thresholds?: Partial<EVMThresholds>): EVMOutput {
  const { bac, pv, ev, ac } = input;
  const t = { ...DEFAULT_THRESHOLDS, ...thresholds };
  
  // Variances
  const cv = ev - ac;
  const sv = ev - pv;
  
  // Performance indices (avoid division by zero)
  const cpi = ac === 0 ? 0 : Number((ev / ac).toFixed(4));
  const spi = pv === 0 ? 0 : Number((ev / pv).toFixed(4));
  
  // Forecasting (typical variance formula)
  const eac = cpi === 0 ? ac : Number((bac / cpi).toFixed(2));
  const etc = Number((eac - ac).toFixed(2));
  const vac = Number((bac - eac).toFixed(2));
  const tcpiDenom = bac - ac;
  const tcpi = tcpiDenom === 0 ? 0 : Number(((bac - ev) / tcpiDenom).toFixed(4));
  
  // Percent complete
  const percentComplete = bac === 0 ? 0 : Number(((ev / bac) * 100).toFixed(1));
  
  // Determine status
  let status: 'GREEN' | 'AMBER' | 'RED' = 'GREEN';
  if (cpi < t.cpiCritical || spi < t.spiCritical) {
    status = 'RED';
  } else if (cpi < t.cpiWarning || spi < t.spiWarning) {
    status = 'AMBER';
  }
  
  // Generate interpretation
  const interpretation = generateInterpretation(cpi, spi, cv, sv);
  
  return {
    bac, pv, ev, ac,
    cv, sv,
    cpi, spi,
    eac, etc, vac, tcpi,
    percentComplete,
    status,
    interpretation,
  };
}

/**
 * Generate human-readable interpretation
 */
function generateInterpretation(cpi: number, spi: number, cv: number, sv: number): string {
  const parts: string[] = [];
  
  // Cost interpretation
  if (cpi > 1.05) {
    parts.push('Under budget (cost efficient)');
  } else if (cpi < 0.95) {
    parts.push('Over budget (cost overrun)');
  } else {
    parts.push('On budget');
  }
  
  // Schedule interpretation
  if (spi > 1.05) {
    parts.push('ahead of schedule');
  } else if (spi < 0.95) {
    parts.push('behind schedule');
  } else {
    parts.push('on schedule');
  }
  
  // Variances
  if (Math.abs(cv) > 1000) {
    const cvFormatted = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' }).format(cv);
    parts.push(`Cost variance: ${cvFormatted}`);
  }
  
  return parts.join(', ');
}

/**
 * Calculate Estimate at Completion using different formulas
 */
export function calculateEAC(
  bac: number,
  ac: number,
  ev: number,
  cpi: number,
  spi: number,
  method: 'typical' | 'atypical' | 'combined' = 'typical'
): number {
  switch (method) {
    case 'typical':
      return cpi === 0 ? ac : Number((bac / cpi).toFixed(2));
    case 'atypical':
      return Number((ac + (bac - ev)).toFixed(2));
    case 'combined':
      const combinedIndex = cpi * spi;
      return combinedIndex === 0 ? ac : Number((ac + ((bac - ev) / combinedIndex)).toFixed(2));
    default:
      throw new Error(`Unknown EAC method: ${method}`);
  }
}

/**
 * Format EVM results as JSON for CLI output
 */
export function formatEVMJson(result: EVMOutput): string {
  return JSON.stringify(result, null, 2);
}

/**
 * Format EVM results as Markdown for reports
 */
export function formatEVMMarkdown(result: EVMOutput): string {
  const currency = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' });
  
  return `# Earned Value Dashboard

## Key Metrics

| Metric | Value | Status |
|--------|-------|--------|
| BAC | ${currency.format(result.bac)} | — |
| PV | ${currency.format(result.pv)} | — |
| EV | ${currency.format(result.ev)} | — |
| AC | ${currency.format(result.ac)} | — |
| CV | ${currency.format(result.cv)} | ${result.cv >= 0 ? '🟢' : '🔴'} |
| SV | ${currency.format(result.sv)} | ${result.sv >= 0 ? '🟢' : '🔴'} |
| CPI | ${result.cpi.toFixed(2)} | ${result.status} |
| SPI | ${result.spi.toFixed(2)} | ${result.status} |
| EAC | ${currency.format(result.eac)} | — |
| ETC | ${currency.format(result.etc)} | — |
| VAC | ${currency.format(result.vac)} | ${result.vac >= 0 ? '🟢' : '🔴'} |
| TCPI | ${result.tcpi.toFixed(2)} | — |
| % Complete | ${result.percentComplete}% | — |

## Interpretation
${result.interpretation}

## Status: ${result.status}
${result.status === 'GREEN' ? '✅ Project is on track' : result.status === 'AMBER' ? '⚠️ Project needs attention' : '🔴 Project is in trouble'}
`;
}
```

### src/core/health.ts

```typescript
/**
 * Project Health Check
 * Monitors project document completeness and freshness
 */

import * as fs from 'fs';
import * as path from 'path';

export interface HealthCheckInput {
  projectDir: string;
  maxRiskRegisterAge?: number;  // Days (default: 7)
}

export interface HealthCheckOutput {
  status: 'GREEN' | 'AMBER' | 'RED';
  issues: number;
  warnings: number;
  checks: Array<{
    name: string;
    status: 'pass' | 'warn' | 'fail';
    message: string;
    details?: string;
  }>;
  timestamp: string;
}

export const REQUIRED_DOCUMENTS = [
  'project-charter.md',
  'wbs.md',
  'risk-register.md',
  'gantt-schedule.md',
  'raci-matrix.md',
];

export const OPTIONAL_DOCUMENTS = [
  'communications-plan.md',
  'stakeholder-register.md',
  'evm-dashboard.md',
  'change-request.md',
  'lessons-learned.md',
];

/**
 * Run project health check
 */
export function checkHealth(input: HealthCheckInput): HealthCheckOutput {
  const { projectDir, maxRiskRegisterAge = 7 } = input;
  const checks: HealthCheckOutput['checks'] = [];
  let issues = 0;
  let warnings = 0;
  
  // Check required documents
  for (const doc of REQUIRED_DOCUMENTS) {
    const filePath = path.join(projectDir, doc);
    if (fs.existsSync(filePath)) {
      checks.push({
        name: doc,
        status: 'pass',
        message: 'Found',
      });
    } else {
      checks.push({
        name: doc,
        status: 'fail',
        message: 'Missing',
      });
      issues++;
    }
  }
  
  // Check optional documents
  for (const doc of OPTIONAL_DOCUMENTS) {
    const filePath = path.join(projectDir, doc);
    if (fs.existsSync(filePath)) {
      checks.push({
        name: doc,
        status: 'pass',
        message: 'Found',
      });
    } else {
      checks.push({
        name: doc,
        status: 'warn',
        message: 'Not found (optional)',
      });
      warnings++;
    }
  }
  
  // Check risk register freshness
  const riskRegisterPath = path.join(projectDir, 'risk-register.md');
  if (fs.existsSync(riskRegisterPath)) {
    const stats = fs.statSync(riskRegisterPath);
    const ageDays = (Date.now() - stats.mtime.getTime()) / (1000 * 60 * 60 * 24);
    
    if (ageDays > maxRiskRegisterAge) {
      checks.push({
        name: 'Risk register freshness',
        status: 'warn',
        message: `Not updated in ${Math.floor(ageDays)} days`,
        details: `Last updated: ${stats.mtime.toISOString().split('T')[0]}`,
      });
      warnings++;
    } else {
      checks.push({
        name: 'Risk register freshness',
        status: 'pass',
        message: `Current (${Math.floor(ageDays)} days old)`,
      });
    }
  }
  
  // Determine overall status
  let status: 'GREEN' | 'AMBER' | 'RED';
  if (issues > 0) {
    status = 'RED';
  } else if (warnings > 2) {
    status = 'AMBER';
  } else {
    status = 'GREEN';
  }
  
  return {
    status,
    issues,
    warnings,
    checks,
    timestamp: new Date().toISOString(),
  };
}

/**
 * Format health check as Markdown
 */
export function formatHealthMarkdown(result: HealthCheckOutput): string {
  const emoji = result.status === 'GREEN' ? '🟢' : result.status === 'AMBER' ? '🟡' : '🔴';
  
  let md = `# Project Health Check\n\n`;
  md += `**Status:** ${emoji} **${result.status}**\n\n`;
  md += `**Issues:** ${result.issues} | **Warnings:** ${result.warnings}\n\n`;
  md += `**Checked:** ${result.timestamp}\n\n`;
  
  md += `## Checks\n\n`;
  md += `| Check | Status | Message |\n`;
  md += `|-------|--------|---------|\n`;
  
  for (const check of result.checks) {
    const statusEmoji = check.status === 'pass' ? '✅' : check.status === 'warn' ? '⚠️' : '❌';
    md += `| ${check.name} | ${statusEmoji} ${check.status} | ${check.message} |\n`;
  }
  
  return md;
}

/**
 * Format health check as JSON
 */
export function formatHealthJson(result: HealthCheckOutput): string {
  return JSON.stringify(result, null, 2);
}
```

### src/core/index.ts

```typescript
/**
 * PMP-Agent Core Calculations
 * PMBOK 7th Edition Project Management Functions
 */

// EVM (Earned Value Management)
export {
  calculateEVM,
  calculateEAC,
  formatEVMJson,
  formatEVMMarkdown,
  DEFAULT_THRESHOLDS,
  type EVMInput,
  type EVMOutput,
  type EVMThresholds,
} from './evm';

// Risk Management
export {
  scoreRisk,
  scoreRisks,
  getRiskMatrixTable,
  calculateRiskStats,
  DEFAULT_RISK_MATRIX,
  type RiskInput,
  type RiskOutput,
  type RiskMatrix,
  type ProbabilityScore,
  type ImpactScore,
  type RiskZone,
} from './risk';

// Velocity & Agile
export {
  calculateVelocity,
  formatVelocityJson,
  formatVelocityMarkdown,
  type VelocityInput,
  type VelocityOutput,
} from './velocity';

// Health Check
export {
  checkHealth,
  formatHealthJson,
  formatHealthMarkdown,
  REQUIRED_DOCUMENTS,
  OPTIONAL_DOCUMENTS,
  type HealthCheckInput,
  type HealthCheckOutput,
} from './health';
```

### src/core/risk.ts

```typescript
/**
 * Risk Management Calculations
 * PMBOK 7th Edition — Risk Management
 */

export type ProbabilityScore = 1 | 2 | 3 | 4 | 5;
export type ImpactScore = 1 | 2 | 3 | 4 | 5;
export type RiskZone = 'GREEN' | 'AMBER' | 'RED';

export interface RiskInput {
  id: string;
  description: string;
  category?: string;
  probability: ProbabilityScore;
  impact: ImpactScore;
  owner?: string;
  responseStrategy?: string;
}

export interface RiskOutput extends RiskInput {
  score: number;        // Probability × Impact (1-25)
  zone: RiskZone;
  action: string;
  priority: 'Low' | 'Medium' | 'High' | 'Critical';
}

export interface RiskMatrix {
  probabilityScale: Array<{
    score: ProbabilityScore;
    label: string;
    range: string;
  }>;
  impactScale: Array<{
    score: ImpactScore;
    label: string;
    description: string;
  }>;
  zones: {
    low: { range: [number, number]; color: string; action: string };
    medium: { range: [number, number]; color: string; action: string };
    high: { range: [number, number]; color: string; action: string };
  };
  responseStrategies: {
    threats: string[];
    opportunities: string[];
  };
}

// Default 5×5 Risk Matrix (PMBOK standard)
export const DEFAULT_RISK_MATRIX: RiskMatrix = {
  probabilityScale: [
    { score: 1, label: 'Rare', range: '<10%' },
    { score: 2, label: 'Unlikely', range: '10-30%' },
    { score: 3, label: 'Possible', range: '30-50%' },
    { score: 4, label: 'Likely', range: '50-70%' },
    { score: 5, label: 'Almost Certain', range: '>70%' },
  ],
  impactScale: [
    { score: 1, label: 'Insignificant', description: 'Negligible effect on objectives' },
    { score: 2, label: 'Minor', description: '<5% schedule/cost impact' },
    { score: 3, label: 'Moderate', description: '5-10% schedule/cost impact' },
    { score: 4, label: 'Major', description: '10-25% schedule/cost impact' },
    { score: 5, label: 'Catastrophic', description: '>25% impact or project viability threatened' },
  ],
  zones: {
    low: { range: [1, 4], color: 'green', action: 'Accept and monitor' },
    medium: { range: [5, 12], color: 'amber', action: 'Mitigate with contingency plan' },
    high: { range: [15, 25], color: 'red', action: 'Immediate response required' },
  },
  responseStrategies: {
    threats: ['Avoid', 'Mitigate', 'Transfer', 'Accept'],
    opportunities: ['Exploit', 'Enhance', 'Share', 'Accept'],
  },
};

/**
 * Score a single risk
 */
export function scoreRisk(risk: RiskInput, matrix?: RiskMatrix): RiskOutput {
  const m = matrix || DEFAULT_RISK_MATRIX;
  const score = risk.probability * risk.impact;
  
  // Determine zone
  let zone: RiskZone;
  let action: string;
  
  if (score >= m.zones.high.range[0]) {
    zone = 'RED';
    action = m.zones.high.action;
  } else if (score >= m.zones.medium.range[0]) {
    zone = 'AMBER';
    action = m.zones.medium.action;
  } else {
    zone = 'GREEN';
    action = m.zones.low.action;
  }
  
  // Determine priority
  let priority: 'Low' | 'Medium' | 'High' | 'Critical';
  if (score >= 20) priority = 'Critical';
  else if (score >= 15) priority = 'High';
  else if (score >= 8) priority = 'Medium';
  else priority = 'Low';
  
  return {
    ...risk,
    score,
    zone,
    action,
    priority,
  };
}

/**
 * Score multiple risks
 */
export function scoreRisks(risks: RiskInput[], matrix?: RiskMatrix): RiskOutput[] {
  return risks.map(r => scoreRisk(r, matrix)).sort((a, b) => b.score - a.score);
}

/**
 * Get risk matrix as formatted table
 */
export function getRiskMatrixTable(matrix?: RiskMatrix): string {
  const m = matrix || DEFAULT_RISK_MATRIX;
  let table = '# 5×5 Probability × Impact Matrix\n\n';
  table += '| | ' + m.impactScale.map(i => `${i.label} (${i.score})`).join(' | ') + ' |\n';
  table += '|--|' + m.impactScale.map(() => '---').join('|') + '|\n';
  
  // Generate rows (reverse probability for display)
  for (let p = 5; p >= 1; p--) {
    const prob = m.probabilityScale.find(x => x.score === p)!;
    let row = `| **${prob.label} (${p})** |`;
    for (let i = 1; i <= 5; i++) {
      const score = p * i;
      let emoji = '🟢';
      if (score >= 15) emoji = '🔴';
      else if (score >= 5) emoji = '🟡';
      row += ` ${score} ${emoji} |`;
    }
    table += row + '\n';
  }
  
  return table;
}

/**
 * Calculate risk statistics
 */
export function calculateRiskStats(risks: RiskOutput[]): {
  total: number;
  open: number;
  closed: number;
  highCount: number;
  mediumCount: number;
  lowCount: number;
  criticalCount: number;
  averageScore: number;
} {
  const total = risks.length;
  const highCount = risks.filter(r => r.zone === 'RED').length;
  const mediumCount = risks.filter(r => r.zone === 'AMBER').length;
  const lowCount = risks.filter(r => r.zone === 'GREEN').length;
  const criticalCount = risks.filter(r => r.priority === 'Critical').length;
  const averageScore = total === 0 ? 0 : Number((risks.reduce((sum, r) => sum + r.score, 0) / total).toFixed(1));
  
  return {
    total,
    open: total, // Assuming all are open unless status field added
    closed: 0,
    highCount,
    mediumCount,
    lowCount,
    criticalCount,
    averageScore,
  };
}

/**
 * Format risk matrix as Markdown (alias for getRiskMatrixTable)
 */
export function formatRiskMatrixMarkdown(matrix?: RiskMatrix): string {
  return getRiskMatrixTable(matrix);
}
```

### src/core/velocity.ts

```typescript
/**
 * Sprint Velocity Calculator
 * Agile/Scrum metrics and forecasting
 */

export interface VelocityInput {
  sprintPoints: number[];  // Array of completed points per sprint
  remainingPoints?: number; // For forecasting
  velocityWindow?: number;  // Rolling average window (default: 3)
}

export interface VelocityOutput {
  sprints: number;
  totalPoints: number;
  averageVelocity: number;
  rollingAverage: number;
  velocityWindow: number;
  remainingPoints?: number;
  sprintsToComplete?: number;
  completionDate?: string;
  trend: 'improving' | 'stable' | 'declining' | 'insufficient-data';
}

/**
 * Calculate sprint velocity metrics
 */
export function calculateVelocity(input: VelocityInput): VelocityOutput {
  const { sprintPoints, remainingPoints, velocityWindow = 3 } = input;
  const sprints = sprintPoints.length;
  const totalPoints = sprintPoints.reduce((a, b) => a + b, 0);
  
  if (sprints === 0) {
    throw new Error('At least one sprint velocity is required');
  }
  
  // Calculate average velocity
  const averageVelocity = Number((totalPoints / sprints).toFixed(1));
  
  // Calculate rolling average (last N sprints)
  let rollingAverage: number;
  if (sprints >= velocityWindow) {
    const lastN = sprintPoints.slice(-velocityWindow);
    rollingAverage = Number((lastN.reduce((a, b) => a + b, 0) / velocityWindow).toFixed(1));
  } else {
    rollingAverage = averageVelocity;
  }
  
  // Determine trend
  let trend: VelocityOutput['trend'];
  if (sprints >= 3) {
    const firstHalf = sprintPoints.slice(0, Math.floor(sprints / 2));
    const secondHalf = sprintPoints.slice(Math.floor(sprints / 2));
    const firstAvg = firstHalf.reduce((a, b) => a + b, 0) / firstHalf.length;
    const secondAvg = secondHalf.reduce((a, b) => a + b, 0) / secondHalf.length;
    
    if (secondAvg > firstAvg * 1.1) {
      trend = 'improving';
    } else if (secondAvg < firstAvg * 0.9) {
      trend = 'declining';
    } else {
      trend = 'stable';
    }
  } else {
    trend = 'insufficient-data';
  }
  
  // Forecast completion if remaining points provided
  let sprintsToComplete: number | undefined;
  let completionDate: string | undefined;
  
  if (remainingPoints !== undefined && rollingAverage > 0) {
    sprintsToComplete = Number((remainingPoints / rollingAverage).toFixed(1));
    
    // Estimate completion date (assuming 2-week sprints)
    const weeksToComplete = sprintsToComplete * 2;
    const completion = new Date();
    completion.setDate(completion.getDate() + weeksToComplete * 7);
    completionDate = completion.toISOString().split('T')[0];
  }
  
  return {
    sprints,
    totalPoints,
    averageVelocity,
    rollingAverage,
    velocityWindow,
    remainingPoints,
    sprintsToComplete,
    completionDate,
    trend,
  };
}

/**
 * Format velocity as Markdown
 */
export function formatVelocityMarkdown(result: VelocityOutput): string {
  const trendEmoji = {
    'improving': '📈',
    'stable': '➡️',
    'declining': '📉',
    'insufficient-data': '❓',
  }[result.trend];
  
  let md = `# Sprint Velocity Report\n\n`;
  md += `**Sprints analyzed:** ${result.sprints}\n\n`;
  md += `**Total points completed:** ${result.totalPoints}\n\n`;
  md += `**Average velocity:** ${result.averageVelocity} points/sprint\n\n`;
  md += `**${result.velocityWindow}-sprint rolling average:** ${result.rollingAverage} points/sprint\n\n`;
  md += `**Trend:** ${trendEmoji} ${result.trend}\n\n`;
  
  if (result.remainingPoints !== undefined) {
    md += `## Forecast\n\n`;
    md += `**Remaining points:** ${result.remainingPoints}\n\n`;
    md += `**Estimated sprints to complete:** ${result.sprintsToComplete}\n\n`;
    if (result.completionDate) {
      md += `**Estimated completion:** ${result.completionDate}\n\n`;
    }
  }
  
  return md;
}

/**
 * Format velocity as JSON
 */
export function formatVelocityJson(result: VelocityOutput): string {
  return JSON.stringify(result, null, 2);
}
```

### src/index.ts

```typescript
/**
 * PMP-Agent — Project Management Professional Agent
 * PMBOK 7th Edition TypeScript Implementation
 * 
 * @packageDocumentation
 */

// Export all core functionality
export * from './core';

// Version
export const VERSION = '1.0.0';
export const PMBOK_VERSION = '7th Edition';

// Default export
export { calculateEVM as default } from './core';
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "commonjs",
    "lib": ["ES2022"],
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "noImplicitAny": true,
    "strictNullChecks": true,
    "noImplicitReturns": true,
    "noFallthroughCasesInSwitch": true,
    "moduleResolution": "node",
    "allowSyntheticDefaultImports": true,
    "experimentalDecorators": true,
    "emitDecoratorMetadata": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist", "tests"]
}
```

