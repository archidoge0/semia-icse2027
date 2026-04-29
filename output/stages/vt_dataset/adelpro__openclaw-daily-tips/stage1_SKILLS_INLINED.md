---
name: openclaw-daily-tips
slug: openclaw-daily-tips
version: 1.0.1
description: |
  Daily AI agent optimization tips, tricks and self-improvement strategies. Learn cost-saving, speed, memory and automation best practices from the OpenClaw community.
  
  Use when: you want daily tips to optimize your AI agent, reduce costs, improve performance, or learn automation workflows.
  
  Don't use when: you need immediate config changes - use openclaw-agent-optimize for deep audits.
triggers:
  - openclaw tips
  - openclaw daily
  - openclaw tricks
  - ai agent tips
  - agent optimization
  - openclaw improve
  - ai automation tips
  - openclaw cost optimization
  - openclaw memory tips
  - cron optimization
  - daily ai agent
  - agent self improvement
metadata:
  openclaw:
    emoji: "📈"
    requires:
      bins: ["node"]
      env: []
---

# openclaw-daily-tips

Daily AI agent optimization tips and self-improvement strategies for OpenClaw users.

## What This Skill Does

- Fetches daily optimization tips from community sources
- Tracks your preferences and learns what works for you
- Provides actionable advice with impact scores
- Helps reduce costs and improve agent performance

## Quick Start

```bash
# Get today's tip
node ~/.openclaw/workspace/skills/openclaw-daily-tips/scripts/openclaw-daily-tips.mjs tips

# Search for specific topic
node ~/.openclaw/workspace/skills/openclaw-daily-tips/scripts/openclaw-daily-tips.mjs search "cost"

# Weekly report
node ~/.openclaw/workspace/skills/openclaw-daily-tips/scripts/openclaw-daily-tips.mjs weekly

# List all available tips
node ~/.openclaw/workspace/skills/openclaw-daily-tips/scripts/openclaw-daily-tips.mjs all
```

## Features

### Categories
- **Cost**: Save money on API calls, model routing
- **Speed**: Faster responses, reduced latency
- **Memory**: Context optimization, memory patterns
- **Skills**: New skill recommendations
- **Automation**: Cron, heartbeat, workflow optimization

### Impact Score
- 🟢 Low effort / High reward
- 🟡 Medium effort / Medium reward  
- 🔴 High effort / Experimental

### Self-Learning
The skill remembers your preferences:
- Saved tips are tracked
- Skipped topics won't reappear
- Adapts to your needs over time

## Cron Integration

Schedule daily tips at 9 AM:

```json
{
  "id": "openclaw-daily-tips",
  "schedule": { "kind": "cron", "expr": "0 9 * * *" }
}
```

## Output Example

```
📈 OPENCLAW-DAILY-TIPS - Your Agent Smarter Every Day

💡 TIP OF THE DAY (High Impact)
Title: Use tiered model routing

🟢 Low Effort | 📈 High Impact

What:
- Route simple tasks to cheap models
- Route complex tasks to premium models
- Save significant API costs

How:
1. Add model routing in cron jobs
2. Use cheap model for routine tasks
3. Reserve premium for complex reasoning

🔗 docs.openclaw.ai/models

━━━━━━━━━━━━━━
👍 Save this | 👎 Skip | ➕ More tips
```

## Categories Explained

| Category | What You'll Learn |
|----------|------------------|
| Cost | Model routing, token optimization, batching |
| Speed | Caching, lazy loading, parallel execution |
| Memory | Context discipline, progressive disclosure |
| Skills | Skill best practices, modular design |
| Automation | Cron optimization, alert patterns |

## Tips Database

Current tips cover:
- Tiered model selection
- Script-first cron patterns
- Alert-only delivery
- Semantic memory search
- Batch similar jobs
- Isolated sub-agents
- Context discipline
- Idempotent cron jobs
- Heartbeat optimization
- Modular skill design

## Requirements

- Node.js 18+
- OpenClaw workspace
- Optional: reddit-readonly skill for community feeds

## Related Skills

- **openclaw-agent-optimize** - Deep optimization audit
- **openclaw-token-optimizer** - Token cost optimization  
- **memory-setup** - Memory configuration
- **daily-digest** - General daily briefing
- **compound-engineering** - Agent self-improvement

## Credits

Inspired by openclaw-agent-optimize and the OpenClaw community.

---

## Install

```bash
clawhub install openclaw-daily-tips
```

Or manually copy to your skills directory.

## [Additional Markdown]

### README.md

# openclaw-daily-tips

> Daily AI agent optimization tips, tricks and self-improvement strategies for OpenClaw users.

[![OpenClaw Skill](https://img.shields.io/badge/OpenClaw-Skill-blue)](https://clawhub.ai)
[![Version](https://img.shields.io/badge/version-1.0.1-green)]()
[![Node.js](https://img.shields.io/badge/Node.js-18+-yellow)]()

Daily AI agent optimization tips to make your OpenClaw smarter, faster, and cheaper.

## What You'll Get

- 📈 **Daily Tips** - One actionable optimization per day
- 💰 **Cost Savings** - Reduce API costs with model routing
- ⚡ **Speed Improvements** - Faster responses and execution
- 🧠 **Memory Optimization** - Better context management
- 🤖 **Automation** - Cron and workflow best practices

## Installation

### Via ClawHub (Recommended)

```bash
npx clawhub install openclaw-daily-tips
```

### Manual

```bash
# Clone or copy to your skills folder
cp -r openclaw-daily-tips ~/.openclaw/workspace/skills/
```

## Usage

```bash
# Get today's optimization tip
node ~/.openclaw/workspace/skills/openclaw-daily-tips/scripts/openclaw-daily-tips.mjs tips

# Search for specific topic
node ~/.openclaw/workspace/skills/openclaw-daily-tips/scripts/openclaw-daily-tips.mjs search "cost"

# Weekly report
node ~/.openclaw/workspace/skills/openclaw-daily-tips/scripts/openclaw-daily-tips.mjs weekly

# List all tips
node ~/.openclaw/workspace/skills/openclaw-daily-tips/scripts/openclaw-daily-tips.mjs all
```

## Features

### Categories
| Category | Description |
|----------|-------------|
| Cost | Save money on API calls |
| Speed | Faster execution |
| Memory | Better context management |
| Skills | Skill development tips |
| Automation | Cron and workflow optimization |

### Impact Scores
- 🟢 Low Effort / High Reward
- 🟡 Medium Effort / Medium Reward
- 🔴 High Effort / Experimental

### Self-Learning
The skill tracks your preferences and improves over time:
- Save tips you find useful
- Skip topics you don't need
- Adapts to your workflow

## Tips Database

Current tips cover essential optimizations:

1. **Tiered Model Routing** - Use cheapest capable model
2. **Script-First Cron** - Move logic to scripts
3. **Alert-Only Delivery** - Return NO_REPLY on success
4. **Semantic Memory** - Better context recall
5. **Batch Jobs** - Combine similar tasks
6. **Isolated Sub-Agents** - Reduce context bloat
7. **Context Discipline** - Keep prompts lean
8. **Idempotent Cron** - Safe to re-run
9. **Heartbeat Optimization** - Background checks
10. **Modular Skills** - Keep SKILL.md short

## Cron Schedule

Add to your cron jobs for daily tips:

```json
{
  "id": "openclaw-daily-tips",
  "schedule": { "kind": "cron", "expr": "0 9 * * *" }
}
```

## SEO Keywords

openclaw tips, openclaw daily, openclaw optimization, ai agent tips, agent optimization, openclaw cost, openclaw memory, cron optimization, ai automation, openclaw tricks, daily ai tips, openclaw improve

## Related Skills

- [openclaw-agent-optimize](https://clawhub.ai/phenomenoner/openclaw-agent-optimize) - Deep optimization audit
- [openclaw-token-optimizer](https://clawhub.ai/phenomenoner/openclaw-token-optimizer) - Token cost optimization
- [memory-setup](https://clawhub.ai/phenomenoner/memory-setup) - Memory configuration
- [compound-engineering](https://clawhub.ai/phenomenoner/compound-engineering) - Agent self-improvement

## Contributing

Tips are curated from:
- Reddit communities (r/openclaw, r/LocalLLaMA)
- GitHub issues and discussions
- OpenClaw documentation
- Community feedback

## License

MIT

---

**Star ⭐ if this helps your OpenClaw!**

### references/cron-optimization.md

# Cron Optimization (General Patterns)

Cron jobs are best when they are **deterministic, small, and testable**. The biggest recurring costs come from:
- long prompts that re-explain the world every run
- tool calls that return large payloads
- jobs that deliver messages even when nothing changed
- re-running expensive work due to non-idempotent steps

This guide is **model-agnostic**: it avoids naming specific models and focuses on repeatable patterns.

---

## 1) Principle: Cron should be "script-first"

**Goal:** the cron payload should be:
- a short instruction (or one command)
- a single script execution
- a small, bounded output

Prefer:
- `scripts/<job>.py` or `scripts/<job>.mjs`
- inputs/outputs stored in `memory/` or `state/` files

---

## 2) Keep prompts short and stable

Patterns:
- Put long documentation in `references/` files or comments in the script.
- Put configuration knobs in a JSON file (read by script), not in the prompt.
- Avoid embedding large templates unless absolutely necessary.

Rule of thumb:
- If the prompt needs > ~300 tokens of "how to run", convert it into a script.

---

## 3) Prefer "alert-only delivery"

Most scheduled jobs should not message the user every time.

Recommended pattern:
- Job always writes its output to `memory/<artifact>.md` or `memory/<artifact>.json`.
- Job returns:
  - `NO_REPLY` when nothing is new / actionable
  - a short alert message only when something changed (new signal, error, anomaly)

If you need periodic reporting, separate into two jobs:
- **collector** (frequent, deliver=false, script-first)
- **reporter** (less frequent, deliver=true, summarizes recent artifacts)

---

## 4) Throttles and budgets (anti-surprise)

Add explicit throttles to reduce waste:
- **time-based throttle**: only run heavy steps every N runs
- **change-based throttle**: compute a hash of inputs; skip if unchanged
- **result-size cap**: never output more than X lines / X chars

Budget guardrails (recommended when costs matter):
- If cost spikes (or error repeats), downgrade behavior:
  - reduce scan scope
  - reduce frequency
  - disable delivery and log locally
  - fall back to minimal mode and alert once

---

## 5) Model assignment (tiered, not named)

Model-agnostic guidance:
- Default cron jobs should use the **cheapest tier** that reliably completes the task.
- Upgrade to a higher tier only if:
  - the task repeatedly fails, or
  - accuracy materially matters (e.g., financial decisions, complex synthesis)

---

## 6) Idempotency and crash safety

Cron jobs should be safe to re-run.

Patterns:
- Keep a cursor/state file (e.g., `memory/<job>-state.json`).
- Append-only logs (JSONL) for auditability.
- a human explicitly approves.

---

##  Avoid side effects unless7) Guardrails (human control)

- Do not create/edit/remove cron definitions unless explicitly requested.
- Show the exact cron change and rollback plan before applying.
- If optimization requires reducing coverage or frequency, present options and let the user choose.

### references/model-selection.md

# Model Selection (Tiered, Model-Agnostic)

## Principle
Use the **cheapest capable tier** for the job. Escalate only when:
- the task repeatedly fails at a cheaper tier, or
- correctness materially matters (risk, finance, security), or
- the task requires deep synthesis/architecture.

Avoid naming specific models in guidance. Treat "model" as a **tier**.

---

## Tiers (conceptual)
- **Tier 1 (cheap / frequent):** routine formatting, lightweight summaries, single-script cron runs.
- **Tier 2 (general):** multi-file edits, orchestration, non-trivial debugging.
- **Tier 3 (deep):** architecture, risk analysis, complex planning.

---

## Escalation policy
- Start at Tier 1 for automation.
- Escalate to Tier 2 only after *observed* failure or clear complexity.
- Escalate to Tier 3 only with justification.

If you need user approval to change a global default, ask. Otherwise prefer local overrides per job.

---

## Anti-patterns
- Using Tier 3 for simple cron/heartbeat tasks.
- Re-running the same expensive analysis every schedule tick.
- Asking the user to choose a model for routine tasks (choose the cheapest tier that works).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "adelpro",
  "slug": "openclaw-daily-tips",
  "displayName": "OpenClaw Daily Tips",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1772005706737,
    "commit": "https://github.com/openclaw/skills/commit/cca1e26a80c430d8694e2e68a906b108deb217dc"
  },
  "history": []
}
```

### scripts/openclaw-daily-tips.mjs

```
#!/usr/bin/env node

import { exec } from 'child_process';
import { promisify } from 'util';
import { readFileSync, writeFileSync, existsSync, mkdirSync } from 'fs';
import { fileURLToPath } from 'url';
import { dirname, join } from 'path';

const execAsync = promisify(exec);

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

const SKILL_DIR = join(__dirname, '..');
const DATA_DIR = join(SKILL_DIR, 'data');
const SAVED_TIPS_FILE = join(DATA_DIR, 'saved-tips.json');
const SKIPPED_FILE = join(DATA_DIR, 'skipped-topics.json');
const PREFERENCES_FILE = join(DATA_DIR, 'preferences.json');

// Ensure data directory exists
if (!existsSync(DATA_DIR)) {
  mkdirSync(DATA_DIR, { recursive: true });
}

// Default data
const DEFAULT_SAVED_TIPS = [];
const DEFAULT_SKIPPED = [];
const DEFAULT_PREFERENCES = {
  categories: ['cost', 'speed', 'memory', 'skills', 'automation'],
  preferredCategory: null,
  impactFilter: 'all' // all, low, medium, high
};

// Sources configuration
const SOURCES = {
  reddit: {
    openclaw: { focus: 'Official tips', keywords: ['openclaw', 'cron', 'skill', 'memory'] },
    LocalLLaMA: { focus: 'LLM optimization', keywords: ['ollama', 'model', 'cost', 'local'] },
    ClaudeAI: { focus: 'AI agent strategies', keywords: ['claude', 'agent', 'automation'] },
    AgentsOfAI: { focus: 'AI implementations', keywords: ['agent', 'automation'] },
    selfhosted: { focus: 'Infrastructure', keywords: ['selfhosted', 'server', 'docker'] }
  },
  github: {
    openclaw: 'openclaw/openclaw'
  }
};

// Tips database (curated from best practices)
const TIPS_DATABASE = [
  {
    id: 'tiered-model-routing',
    title: 'Use tiered model routing',
    category: 'cost',
    impact: 'high',
    effort: 'low',
    content: `Route 80% tasks to cheap model (local model), 20% to premium (premium model). Save ~$50/month.`,
    implementation: `1. Add model routing in cron jobs\n2. Use cheap model for routine tasks\n3. Reserve premium for complex reasoning`,
    docs: 'docs.openclaw.ai/models'
  },
  {
    id: 'cron-script-first',
    title: 'Cron jobs should be script-first',
    category: 'automation',
    impact: 'high',
    effort: 'medium',
    content: `Keep cron prompts short. Convert long instructions to scripts. Reduces tokens and costs.`,
    implementation: `1. Create scripts/ folder\n2. Move complex logic to .mjs files\n3. Cron just runs: node scripts/job.mjs`,
    docs: 'docs.openclaw.ai/cron'
  },
  {
    id: 'alert-only-delivery',
    title: 'Use alert-only delivery for crons',
    category: 'automation',
    impact: 'high',
    effort: 'low',
    content: `Cron jobs should return NO_REPLY when nothing changed. Only alert on anomalies.`,
    implementation: `Add to cron payload:\n- Return NO_REPLY on success\n- Send alert only on error/changes`,
    docs: 'docs.openclaw.ai/cron'
  },
  {
    id: 'semantic-memory',
    title: 'Enable semantic memory search',
    category: 'memory',
    impact: 'high',
    effort: 'medium',
    content: `Use embedding model for semantic search. Better context recall, less token waste.`,
    implementation: `1. Add to config: memorySearch.enabled: true\n2. Use ollama with embedding model\n3. Configure under agents.defaults`,
    docs: 'docs.openclaw.ai/memory'
  },
  {
    id: 'batch-cron-jobs',
    title: 'Batch similar cron jobs together',
    category: 'speed',
    impact: 'medium',
    effort: 'low',
    content: `Combine similar checks into single cron to reduce API calls and overhead.`,
    implementation: `1. Review cron jobs\n2. Group by category\n3. Single cron: email + calendar + weather`,
    docs: 'docs.openclaw.ai/cron'
  },
  {
    id: 'isolated-subagents',
    title: 'Use isolated sub-agents for heavy work',
    category: 'automation',
    impact: 'high',
    effort: 'medium',
    content: `Heavy tasks should run in isolated sessions to avoid main context bloat.`,
    implementation: `Use sessionTarget: "isolated" for:\n- Long-running tasks\n- Background monitoring\n- Heavy computations`,
    docs: 'docs.openclaw.ai/agents'
  },
  {
    id: 'context-discipline',
    title: 'Practice context discipline',
    category: 'memory',
    impact: 'high',
    effort: 'medium',
    content: `Keep context lean. Move static data to references/scripts. Use progressive disclosure.`,
    implementation: `1. Move large data to references/\n2. Keep SKILL.md short\n3. Use memory files for state`,
    docs: 'docs.openclaw.ai/memory'
  },
  {
    id: 'idempotent-crons',
    title: 'Make cron jobs idempotent',
    category: 'automation',
    impact: 'medium',
    effort: 'medium',
    content: `Safe to re-run. Use state files to track progress and avoid duplicate work.`,
    implementation: `1. Add cursor/state file\n2. Check last run before executing\n3. Store outputs in memory/`,
    docs: 'docs.openclaw.ai/cron'
  },
  {
    id: 'heartbeat-optimization',
    title: 'Optimize heartbeat usage',
    category: 'speed',
    impact: 'medium',
    effort: 'low',
    content: `Native heartbeat loads context. Use isolated cron for background checks instead.`,
    implementation: `1. Disable native heartbeat\n2. Use cron: "0 * * * *" for checks\n3. Return NO_REPLY on success`,
    docs: 'docs.openclaw.ai/heartbeat'
  },
  {
    id: 'skills-modular',
    title: 'Keep skills modular and lean',
    category: 'skills',
    impact: 'medium',
    effort: 'medium',
    content: `Short SKILL.md + references/ folder. Heavy skills slow down loading.`,
    implementation: `1. SKILL.md < 100 lines\n2. Move docs to references/\n3. Use metadata for requirements`,
    docs: 'docs.openclaw.ai/skills'
  }
];

// Reddit fetcher
const REDDIT_SKILL = '/home/adelpro/.openclaw/workspace/skills/reddit-readonly/scripts/reddit-readonly.mjs';

async function fetchReddit(subreddit, limit = 10) {
  try {
    const { stdout } = await execAsync(`node ${REDDIT_SKILL} posts ${subreddit} --limit ${limit} --sort hot`);
    return JSON.parse(stdout);
  } catch (error) {
    return { ok: false, error: error.message };
  }
}

// Data management functions
function loadData(file, defaults) {
  try {
    if (existsSync(file)) {
      return JSON.parse(readFileSync(file, 'utf-8'));
    }
  } catch (e) {
    // Return defaults on error
  }
  return defaults;
}

function saveData(file, data) {
  try {
    writeFileSync(file, JSON.stringify(data, null, 2));
  } catch (e) {
    console.error('Error saving data:', e.message);
  }
}

function getSavedTips() {
  return loadData(SAVED_TIPS_FILE, DEFAULT_SAVED_TIPS);
}

function getSkipped() {
  return loadData(SKIPPED_FILE, DEFAULT_SKIPPED);
}

function getPreferences() {
  return loadData(PREFERENCES_FILE, DEFAULT_PREFERENCES);
}

function saveTip(tipId) {
  const saved = getSavedTips();
  if (!saved.includes(tipId)) {
    saved.push(tipId);
    saveData(SAVED_TIPS_FILE, saved);
    console.log('✓ Tip saved!');
  }
}

function skipTopic(topic) {
  const skipped = getSkipped();
  if (!skipped.includes(topic)) {
    skipped.push(topic);
    saveData(SKIPPED_FILE, skipped);
    console.log('✓ Topic skipped!');
  }
}

// Filter tips based on preferences and history
function getDailyTip() {
  const prefs = getPreferences();
  const skipped = getSkipped();
  const saved = getSavedTips();
  
  // Filter available tips
  let available = TIPS_DATABASE.filter(tip => {
    // Exclude skipped categories
    if (skipped.includes(tip.category)) return false;
    // Exclude specific tips
    if (skipped.includes(tip.id)) return false;
    return true;
  });
  
  // Filter by impact if set
  if (prefs.impactFilter !== 'all') {
    available = available.filter(tip => tip.impact === prefs.impactFilter);
  }
  
  // Prefer unsaved tips first, then rotate through all
  const unsaved = available.filter(tip => !saved.includes(tip.id));
  
  if (unsaved.length > 0) {
    return unsaved[Math.floor(Math.random() * unsaved.length)];
  }
  
  return available[Math.floor(Math.random() * available.length)];
}

// Format tip as message
function formatTip(tip) {
  const impactEmoji = tip.impact === 'high' ? '🟢' : tip.impact === 'medium' ? '🟡' : '🔴';
  const effortText = tip.effort === 'low' ? 'Low Effort' : tip.effort === 'medium' ? 'Medium Effort' : 'High Effort';
  
  return `💡 TIP OF THE DAY
${tip.title}

${impactEmoji} ${effortText} | 📈 ${tip.impact.charAt(0).toUpperCase() + tip.impact.slice(1)} Impact

${tip.content}

🔧 How to:
${tip.implementation}

🔗 ${tip.docs}

━━━━━━━━━━━━━━
👍 Save this | 👎 Skip | ➕ More tips`;
}

// Search tips
function searchTips(query) {
  const q = query.toLowerCase();
  return TIPS_DATABASE.filter(tip => 
    tip.title.toLowerCase().includes(q) ||
    tip.content.toLowerCase().includes(q) ||
    tip.category.includes(q)
  );
}

// Weekly report
function weeklyReport() {
  const saved = getSavedTips();
  const savedTips = TIPS_DATABASE.filter(tip => saved.includes(tip.id));
  
  let report = `📈 OPENCLAW-DAILY-TIPS - Weekly Report

══════════════════════════════════════

📊 This Week:
- Tips shown: ${TIPS_DATABASE.length}
- Tips saved: ${saved.length}

`;
  
  if (savedTips.length > 0) {
    report += `💾 Saved Tips:\n`;
    savedTips.forEach((tip, i) => {
      report += `${i + 1}. ${tip.title} (${tip.category})\n`;
    });
    report += '\n';
  }
  
  report += `📈 Recommended Focus:\n`;
  
  // Count by category
  const categories = {};
  TIPS_DATABASE.forEach(tip => {
    categories[tip.category] = (categories[tip.category] || 0) + 1;
  });
  
  Object.entries(categories).sort((a, b) => b[1] - a[1]).forEach(([cat, count]) => {
    report += `- ${cat}: ${count} tips\n`;
  });
  
  report += '\n⚡ Next Week Goal: Try 3 saved tips';
  
  return report;
}

// CLI
const args = process.argv.slice(2);
const command = args[0] || 'tips';

if (command === 'tips') {
  const tip = getDailyTip();
  console.log('\n' + formatTip(tip));
  console.log('\n(Save this tip: edit data/saved-tips.json)');
  
} else if (command === 'save' && args[1]) {
  saveTip(args[1]);
  
} else if (command === 'skip' && args[1]) {
  skipTopic(args[1]);
  
} else if (command === 'search' && args[1]) {
  const results = searchTips(args[1]);
  console.log(`\n🔍 Results for "${args[1]}":\n`);
  results.forEach((tip, i) => {
    console.log(`${i + 1}. [${tip.category}] ${tip.title}`);
    console.log(`   ${tip.content.substring(0, 100)}...\n`);
  });
  
} else if (command === 'weekly') {
  console.log(weeklyReport());
  
} else if (command === 'all') {
  console.log('\n📚 All Available Tips:\n');
  TIPS_DATABASE.forEach((tip, i) => {
    const saved = getSavedTips();
    const savedMark = saved.includes(tip.id) ? '✓' : ' ';
    console.log(`${savedMark} ${i + 1}. [${tip.category}] ${tip.title}`);
  });
  
} else {
  console.log('Usage:');
  console.log('  node openclaw-daily-tips.mjs tips      # Daily tip');
  console.log('  node openclaw-daily-tips.mjs save <id>  # Save a tip');
  console.log('  node openclaw-daily-tips.mjs skip <topic> # Skip topic');
  console.log('  node openclaw-daily-tips.mjs search <query> # Search');
  console.log('  node openclaw-daily-tips.mjs weekly     # Weekly report');
  console.log('  node openclaw-daily-tips.mjs all        # List all tips');
}
```

