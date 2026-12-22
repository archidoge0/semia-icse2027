---
name: cost-governor
version: 1.0.0
description: Pre-flight cost estimation for subagent spawns and approval gates. Prevents API overspend and surprise billing. Budget control for sessions_spawn calls. Daily spend tracking. Essential for multi-agent OpenClaw deployments.
homepage: https://clawhub.com
changelog: Initial release - Pre-flight gates, historical multipliers, spend tracking
metadata:
  openclaw:
    emoji: "💰"
    requires:
      bins: []
    os:
      - linux
      - darwin
      - win32
---

# Cost Governor - Subagent Cost Control

Pre-flight cost checks before spawning subagents. Tracks spend. Gates expensive operations. **Prevents surprise $300+ bills.**

## Files Included

- `SKILL.md` — This file (agent instructions)
- `README.md` — Human-readable setup guide  
- `cost-tracking-template.md` — Copy this to `notes/cost-tracking.md` to get started
- `lib/cost-tracker.js` — Core estimation and logging library
- `bin/cost-summary.js` — CLI: daily/monthly spend summary

## Problem Solved

You spawn a subagent for "research passive income ideas" on Opus. 30 minutes later: $12 gone. This skill estimates cost **before** execution, requires approval for expensive tasks (>$0.50), and tracks all spend.

## When to Use

- **Before spawning any subagent** — estimate cost, log it
- **Daily spend review** — summarize costs vs budget
- **Post-task reconciliation** — compare estimated vs actual

## Core Rules

1. **Every subagent spawn >$0.50 estimated requires explicit user approval**
2. **All spawns get logged** to `$WORKSPACE/notes/cost-tracking.md`
3. **Estimates use multipliers** from historical data (see Cost Model)
4. **No silent expensive operations** — always surface cost before execution

## Cost Model

Based on historical data from `cost-tracking.md`:

| Task Type | Base Estimate | Multiplier | Effective Estimate |
|-----------|--------------|------------|-------------------|
| Creative (open-ended) | Token estimate | **7.5x** | Apply to all creative tasks |
| Research (bounded) | Token estimate | **3x** | Web search + synthesis |
| Technical (structured) | Token estimate | **2x** | Code, config, structured output |
| Simple (template) | Token estimate | **1.5x** | Fill-in, short responses |

**Model cost rates (approximate per 1K tokens):**
- Claude Opus: ~$0.075 input / $0.375 output
- Claude Sonnet: ~$0.003 input / $0.015 output
- GPT-4: ~$0.03 input / $0.06 output
- Grok 4.1 Fast Reasoning: ~$0.003 input / $0.015 output
- Claude Haiku 4.5: ~$0.0008 input / $0.004 output

### Estimation Formula

```
estimated_cost = (estimated_output_tokens / 1000) * output_rate * task_multiplier
```

**Example:**
- Task: Creative writing (5000 tokens estimated on Opus)
- Calculation: (5000 / 1000) * $0.375 * 7.5 = **$14.06**
- Action: **Require approval** (>$0.50 threshold)

## Setup

1. Create cost tracking file:
```bash
mkdir -p ~/.openclaw/workspace/notes
touch ~/.openclaw/workspace/notes/cost-tracking.md
```

2. Add header to `cost-tracking.md`:
```markdown
# Cost Tracking Log

| Date | Task | Model | Est. | Actual | Ratio | Notes |
|------|------|-------|------|--------|-------|-------|
```

3. Set your daily budget (optional):
```bash
echo "DAILY_BUDGET=20.00" >> ~/.openclaw/workspace/.env
```

## Usage

### Pre-Flight Check (Before Spawning)

```
User: "Research passive income methods"
Agent: Checking cost... Estimated $3.50 (Research task, Opus, ~3K tokens * 3x multiplier). Approve?
User: Yes
Agent: [spawns, logs to cost-tracking.md]
```

### Daily Spend Dashboard

Run manually or via cron:

```markdown
## Daily Spend — 2026-02-21
| Task | Model | Est. | Actual | Ratio |
|------|-------|------|--------|-------|
| PassiveIncomeResearch | Opus | $3.50 | $4.20 | 1.2x |
| AIHardwareResearch | Sonnet | $0.80 | $0.65 | 0.8x |
**Total:** $4.30 est / $4.85 actual
**Budget remaining:** $15.15 / $20.00 daily
```

### Post-Task Reconciliation

After each subagent completes:
1. Check actual cost (if available via `/status`)
2. Log to `cost-tracking.md`
3. Update multipliers if ratio is consistently off

## Triggers

- **Pre-spawn gate**: Before `sessions_spawn`, estimate and log. If >$0.50, ask user.
- **Cron (daily, optional)**: Summarize daily spend, flag overruns.
- **Post-task**: Log actual cost, update multipliers if data available.

## Approval Gate Flow

1. Estimate cost using model + task type + multiplier
2. If estimate ≤ $0.50 → proceed, log silently
3. If estimate > $0.50 → present estimate to user, wait for "approve" / "yes"
4. Log decision (approved/rejected/modified) to tracking file

## Budget Alerts

Set a daily budget cap. When spend exceeds it, the agent stops spawning and notifies you.

**Setup:**
Add to your workspace config or mention it in system prompt:
> "Daily API budget: $XX. Stop spawning subagents if estimated total exceeds this."

**Cron-based daily summary (optional):**
Add to your cron:
```bash
# Daily cost summary at 11 PM
0 23 * * * node ~/.openclaw/workspace/skills/cost-governor/bin/cost-summary.js --daily
```

## Anti-Patterns (What NOT to Do)

- ❌ Spawning Opus for simple lookups (use Sonnet or Haiku)
- ❌ Open-ended creative tasks without cost ceiling ("write a novel")
- ❌ Multiple subagents when one suffices
- ❌ Skipping post-task reconciliation
- ❌ Ignoring consistent ratio mismatches (update multipliers!)

## Advanced: Custom Multipliers

Edit multipliers in your cost-tracking.md header:

```markdown
## Multipliers (Updated 2026-02-21)
- Creative: 10x (our tasks run long)
- Research: 2.5x (bounded queries)
```

Agent reads these on each check.

## Integration with Other Skills

- **sessions_spawn**: Always run cost check before spawning
- **AGENTS.md**: Log cost in agent entry ("Last used: $X.XX")
- **Cron jobs**: Wrap expensive recurring tasks with cost gates

## Troubleshooting

**Q: Estimates are consistently off**
A: Update multipliers in cost-tracking.md based on actual ratios.

**Q: How do I get actual costs?**
A: Use `/status` after subagent completes, or check provider dashboard.

## Why This Matters

Real story from r/LocalLLM (Jan 2026):
> "Left my OpenClaw agent running overnight. Spawned 8 research subagents on Opus. Woke up to $340 API bill. This skill would've saved me."

Don't be that person.

---

**Author:** OpenClaw Community  
**License:** MIT  
**Requires:** OpenClaw with subagent support, `notes/` directory

## [Additional Markdown]

### README.md

# Cost Governor - Installation & Setup

Pre-flight cost control for OpenClaw subagent spawns. Prevents surprise API bills.

## Quick Install

```bash
# Via ClawHub (when published)
clawhub install cost-governor

# Or manual install
cd ~/.openclaw/workspace/skills
# Download from ClawHub or extract package
```

## First-Time Setup

1. **Create tracking file:**
```bash
mkdir -p ~/.openclaw/workspace/notes
cat > ~/.openclaw/workspace/notes/cost-tracking.md << 'EOF'
# Cost Tracking Log

## Multipliers
- Creative: 7.5x
- Research: 3x
- Technical: 2x
- Simple: 1.5x

| Date | Task | Model | Est. | Actual | Ratio | Notes |
|------|------|-------|------|--------|-------|-------|
EOF
```

2. **Set daily budget (optional):**
```bash
echo "DAILY_BUDGET=20.00" >> ~/.openclaw/workspace/.env
```

3. **Test it:**
Ask your agent: "Estimate cost for researching passive income on Opus"

## Usage

The skill activates automatically when:
- You ask to spawn a subagent
- You request a cost estimate
- Daily cron runs (if configured)

### Manual Cost Check

```
You: "How much would it cost to spawn a research agent on Opus?"
Agent: [reads SKILL.md, estimates using multipliers]
Agent: "Research task on Opus, ~3K tokens: $3.50 estimated (3x multiplier)"
```

### Pre-Flight Gate

```
You: "Research the best passive income methods"
Agent: "Estimated cost: $3.50 (Opus, research, 3x multiplier). Approve?"
You: "Yes"
Agent: [spawns, logs to cost-tracking.md]
```

## Configuration

### Adjust Multipliers

Edit `~/.openclaw/workspace/notes/cost-tracking.md`:

```markdown
## Multipliers
- Creative: 10x    # Your creative tasks run long
- Research: 2.5x   # You scope research tightly
```

Agent reads this file on each cost check.

### Set Budget Alert

Add to workspace `.env`:
```bash
DAILY_BUDGET=50.00
WEEKLY_BUDGET=300.00
```

Agent will warn when approaching limits.

## Integration with Cron (Optional)

Daily spend summary at 6 PM:

```bash
openclaw cron add \
  --name "Daily Cost Report" \
  --schedule "0 18 * * *" \
  --task "Read notes/cost-tracking.md, summarize today's spend, compare to budget"
```

## Troubleshooting

**Estimates are way off?**
- Check your multipliers in cost-tracking.md
- Log actual costs for 5-10 tasks, calculate average ratio
- Update multipliers accordingly

**Agent ignores the skill?**
- Ensure SKILL.md is in `skills/cost-governor/`
- Check skill is enabled: `ls ~/.openclaw/workspace/skills/`

**Need to bypass gate?**
- Say "proceed without cost check" (still logs)
- Or reduce approval threshold in SKILL.md (not recommended)

## Examples

### Example 1: Cheap Task (Auto-Approved)

```
You: "Quick lookup: What's the capital of France?"
Agent: [estimates $0.05, auto-approves, spawns on Haiku]
```

### Example 2: Expensive Task (Gated)

```
You: "Write a 10-chapter novel outline with character arcs"
Agent: "Estimated $15.00 (Creative task, Opus, 10K tokens, 7.5x multiplier). This is expensive. Approve, or switch to Sonnet ($2.00)?"
You: "Switch to Sonnet"
Agent: [spawns on Sonnet, logs both estimates]
```

### Example 3: Daily Summary

```markdown
## Daily Spend — 2026-02-21
| Task | Model | Est. | Actual | Ratio |
|------|-------|------|--------|-------|
| PassiveIncomeResearch | Opus | $3.50 | $4.20 | 1.2x |
| AIHardwareResearch | Sonnet | $0.80 | $0.65 | 0.8x |
| QuickLookup | Haiku | $0.05 | $0.03 | 0.6x |

**Total:** $4.35 est / $4.88 actual  
**Budget:** $15.12 remaining / $20.00 daily
```

## Contributing

Found a better multiplier? Submit a PR with your cost-tracking.md data.

## License

MIT - Free to use, modify, distribute.

## Credits

Created by the OpenClaw community. Inspired by Reddit post: "I woke up to a $340 API bill."

Don't let it happen to you.

### cost-tracking-template.md

# Cost Tracking Log

This file tracks all subagent spawns and their costs. The Cost Governor skill reads multipliers from here.

**Note:** Replace references to `$WORKSPACE` with your actual workspace path, e.g. `~/.openclaw/workspace`

## Multipliers

These are applied to base token estimates. Adjust based on your actual ratios.

- **Creative:** 7.5x (open-ended writing, brainstorming, complex generation)
- **Research:** 3x (web search + synthesis, fact-finding)
- **Technical:** 2x (code, config, structured output)
- **Simple:** 1.5x (lookups, templates, short responses)

## Daily Budget (Optional)

Set your comfortable daily spend limit:
- **Daily:** $20.00
- **Weekly:** $100.00
- **Monthly:** $400.00

## Cost Log

| Date | Task | Model | Est. | Actual | Ratio | Notes |
|------|------|-------|------|--------|-------|-------|
| 2026-02-20 | PassiveIncomeResearcher | Opus | $3.50 | $4.20 | 1.2x | Research took longer than expected |
| 2026-02-20 | AIHardwareResearcher | Sonnet | $0.80 | $0.65 | 0.8x | Well-scoped query |

## How to Use

1. **Before spawning:** Cost Governor estimates cost, logs here
2. **After completion:** Update "Actual" column with real cost (from `/status` or provider dashboard)
3. **Weekly review:** Check "Ratio" column. If consistently off, update multipliers above.

## Tips

- **High ratios (>2x)?** Your tasks are running longer than estimated. Increase multipliers or scope tasks tighter.
- **Low ratios (<0.8x)?** You're overestimating. Decrease multipliers.
- **Wildly variable?** Task descriptions are too vague. Be more specific when spawning.

## Example Entry

```markdown
| 2026-02-21 | BookMoneyResearcher | Sonnet | $1.20 | $1.35 | 1.13x | Added market analysis mid-task |
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "donovanpankratz-del",
  "slug": "openclaw-cost-governor",
  "displayName": "Cost Governor - Subagent Budget Control",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771996744202,
    "commit": "https://github.com/openclaw/skills/commit/ceebd3e5a97bf507cef3b77fd3dadf0194a1c30f"
  },
  "history": []
}
```

### bin/cost-summary.js

```javascript
#!/usr/bin/env node
// Cost Governor v1.1.0 — OpenClaw Community — MIT License

const fs = require('fs');
const path = require('path');

// Auto-detect workspace
const WORKSPACE = process.env.OPENCLAW_WORKSPACE || path.join(process.env.HOME || '~', '.openclaw', 'workspace');
const COST_TRACKING_FILE = path.join(WORKSPACE, 'notes', 'cost-tracking.md');

/**
 * Parse cost tracking file
 * @returns {Array} Array of parsed entries
 */
function parseEntries() {
  if (!fs.existsSync(COST_TRACKING_FILE)) {
    return [];
  }
  
  const content = fs.readFileSync(COST_TRACKING_FILE, 'utf8');
  const entries = [];
  
  // Match entries: ### [YYYY-MM-DD HH:MM] Label
  const entryPattern = /### \[(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2})\] (.+?)\n([\s\S]*?)(?=\n###|\n---\n|$)/g;
  
  let match;
  while ((match = entryPattern.exec(content)) !== null) {
    const [, date, time, label, body] = match;
    
    const estimatedMatch = body.match(/\*\*Estimated:\*\* \$([0-9.]+)/);
    const actualMatch = body.match(/\*\*Actual:\*\* \$([0-9.]+)/);
    const approvedMatch = body.match(/\*\*Approved:\*\* (yes|no|auto)/);
    const taskTypeMatch = body.match(/\*\*Task Type:\*\* (\w+)/);
    
    entries.push({
      date,
      time,
      label: label.trim(),
      estimated: estimatedMatch ? parseFloat(estimatedMatch[1]) : 0,
      actual: actualMatch ? parseFloat(actualMatch[1]) : 0,
      approved: approvedMatch ? approvedMatch[1] : 'unknown',
      taskType: taskTypeMatch ? taskTypeMatch[1] : 'unknown',
      pending: body.includes('(pending)')
    });
  }
  
  return entries;
}

/**
 * Generate daily summary
 * @param {string} date - Date in YYYY-MM-DD format (optional, defaults to today)
 */
function dailySummary(date = null) {
  const entries = parseEntries();
  
  if (entries.length === 0) {
    console.log('No spend data yet');
    return;
  }
  
  const targetDate = date || new Date().toISOString().substring(0, 10);
  const dailyEntries = entries.filter(e => e.date === targetDate);
  
  if (dailyEntries.length === 0) {
    console.log(`No spend data for ${targetDate}`);
    return;
  }
  
  let totalEstimated = 0;
  let totalActual = 0;
  
  console.log(`\n## Daily Spend — ${targetDate}\n`);
  console.log('### Subagent Spawns');
  console.log('| Task | Model | Est. | Actual | Ratio |');
  console.log('|------|-------|------|--------|-------|');
  
  dailyEntries.forEach(entry => {
    const ratio = entry.actual > 0 ? (entry.actual / entry.estimated).toFixed(2) : 'pending';
    console.log(`| ${entry.label} | ${entry.taskType} | $${entry.estimated.toFixed(2)} | $${entry.actual.toFixed(2)} | ${ratio} |`);
    totalEstimated += entry.estimated;
    totalActual += entry.actual;
  });
  
  console.log(`\n**Subagent Total:** $${totalEstimated.toFixed(2)} est / $${totalActual.toFixed(2)} actual`);
  console.log('\n### Automation (Prorated Daily)');
  console.log('Dream Cycle: $0.03');
  console.log('Daily Review: $0.05');
  console.log('Daily Index: $0.03');
  console.log('Weekly Health (prorated): $0.01');
  console.log('**Automation Total:** $0.12/day');
  console.log(`\n**Combined Daily Total:** $${(totalActual + 0.12).toFixed(2)}`);
}

/**
 * Generate monthly summary
 * @param {string} month - Month in YYYY-MM format (optional, defaults to current month)
 */
function monthlySummary(month = null) {
  const entries = parseEntries();
  
  if (entries.length === 0) {
    console.log('No spend data yet');
    return;
  }
  
  const targetMonth = month || new Date().toISOString().substring(0, 7);
  const monthlyEntries = entries.filter(e => e.date.startsWith(targetMonth));
  
  if (monthlyEntries.length === 0) {
    console.log(`No spend data for ${targetMonth}`);
    return;
  }
  
  let totalEstimated = 0;
  let totalActual = 0;
  const taskCounts = {};
  
  monthlyEntries.forEach(entry => {
    totalEstimated += entry.estimated;
    totalActual += entry.actual;
    taskCounts[entry.label] = (taskCounts[entry.label] || 0) + entry.actual;
  });
  
  const automationMonthly = 1.21; // Typical automation costs
  
  console.log(`\n## Monthly Spend — ${targetMonth}\n`);
  console.log(`**Subagent spawns:** $${totalActual.toFixed(2)} (${monthlyEntries.length} tasks)`);
  console.log(`**Automation (recurring):** $${automationMonthly.toFixed(2)} (cron jobs)`);
  console.log(`**Total:** $${(totalActual + automationMonthly).toFixed(2)}\n`);
  
  console.log('**Top cost drivers:**');
  const sorted = Object.entries(taskCounts)
    .sort((a, b) => b[1] - a[1])
    .slice(0, 5);
  
  sorted.forEach(([label, cost], i) => {
    console.log(`${i + 1}. ${label}: $${cost.toFixed(2)}`);
  });
}

// CLI
const args = process.argv.slice(2);
const mode = args[0];

if (mode === '--daily') {
  const date = args[1]; // Optional date arg
  dailySummary(date);
} else if (mode === '--monthly') {
  const month = args[1]; // Optional month arg
  monthlySummary(month);
} else {
  console.log('Usage: node cost-summary.js [--daily|--monthly] [date/month]');
  console.log('Examples:');
  console.log('  node cost-summary.js --daily');
  console.log('  node cost-summary.js --daily 2026-02-24');
  console.log('  node cost-summary.js --monthly');
  console.log('  node cost-summary.js --monthly 2026-02');
  process.exit(1);
}
```

### lib/cost-tracker.js

```javascript
#!/usr/bin/env node
// Cost Governor v1.1.0 — OpenClaw Community — MIT License

const fs = require('fs');
const path = require('path');

// Auto-detect workspace
const WORKSPACE = process.env.OPENCLAW_WORKSPACE || path.join(process.env.HOME || '~', '.openclaw', 'workspace');
const COST_TRACKING_FILE = path.join(WORKSPACE, 'notes', 'cost-tracking.md');

// Model cost rates (per 1K tokens)
const MODEL_COSTS = {
  opus: { input: 0.075, output: 0.375 },
  sonnet: { input: 0.003, output: 0.015 },
  haiku: { input: 0.0008, output: 0.004 },
  grok: { input: 0.003, output: 0.015 },
  'gpt-4': { input: 0.03, output: 0.06 }
};

// Task type multipliers
const TASK_MULTIPLIERS = {
  creative: 7.5,
  research: 3,
  technical: 2,
  simple: 1.5
};

// Approval threshold
const APPROVAL_THRESHOLD = 0.50;

/**
 * Estimate cost for a task
 * @param {string} taskType - creative|research|technical|simple
 * @param {number} estimatedOutputTokens - Expected output tokens
 * @param {string} model - opus|sonnet|haiku|grok|gpt-4
 * @returns {number} Estimated cost in USD
 */
function estimateCost(taskType, estimatedOutputTokens, model = 'sonnet') {
  const normalizedModel = model.toLowerCase();
  const costs = MODEL_COSTS[normalizedModel] || MODEL_COSTS.sonnet;
  const multiplier = TASK_MULTIPLIERS[taskType] || TASK_MULTIPLIERS.technical;
  
  // Formula: (estimated_output_tokens / 1000) * output_rate * task_multiplier
  const baseCost = (estimatedOutputTokens / 1000) * costs.output;
  const adjustedCost = baseCost * multiplier;
  
  return adjustedCost;
}

/**
 * Check if approval is required
 * @param {number} estimatedCost - Estimated cost in USD
 * @returns {boolean} True if approval required
 */
function checkApprovalRequired(estimatedCost) {
  return estimatedCost > APPROVAL_THRESHOLD;
}

/**
 * Initialize cost tracking file if it doesn't exist
 */
function initializeCostTracking() {
  if (!fs.existsSync(COST_TRACKING_FILE)) {
    const header = `# Cost Tracking

## Format
Each entry follows this structure:
\`\`\`
### [YYYY-MM-DD HH:MM] [Label]
- **Model:** [model name]
- **Task Type:** [creative|research|technical|simple]
- **Estimated:** $X.XX
- **Actual:** $X.XX (pending)
- **Approved:** [yes|no|auto]
- **Notes:** [optional context]
\`\`\`

---

`;
    fs.mkdirSync(path.dirname(COST_TRACKING_FILE), { recursive: true });
    fs.writeFileSync(COST_TRACKING_FILE, header);
  }
}

/**
 * Log a subagent spawn with cost estimate
 * @param {string} label - Subagent label
 * @param {string} model - Model name
 * @param {number} estimatedCost - Estimated cost in USD
 * @param {boolean} approved - Whether approved (true|false|'auto')
 * @param {object} options - Optional metadata
 */
function logSpawn(label, model, estimatedCost, approved, options = {}) {
  initializeCostTracking();
  
  const timestamp = new Date().toISOString().replace('T', ' ').substring(0, 16);
  const approvedStr = approved === 'auto' ? 'auto' : (approved ? 'yes' : 'no');
  
  const entry = `### [${timestamp}] ${label}
- **Model:** ${model}
- **Task Type:** ${options.taskType || 'unknown'}
- **Estimated:** $${estimatedCost.toFixed(2)}
- **Actual:** $0.00 (pending)
- **Approved:** ${approvedStr}
${options.notes ? `- **Notes:** ${options.notes}\n` : ''}
---

`;
  
  fs.appendFileSync(COST_TRACKING_FILE, entry);
}

/**
 * Update an entry with actual cost
 * @param {string} label - Subagent label to find
 * @param {number} actualCost - Actual cost in USD
 */
function logActual(label, actualCost) {
  if (!fs.existsSync(COST_TRACKING_FILE)) {
    throw new Error('Cost tracking file not found. No spawn to update.');
  }
  
  let content = fs.readFileSync(COST_TRACKING_FILE, 'utf8');
  
  // Find the most recent entry for this label
  const labelPattern = new RegExp(`(### \\[\\d{4}-\\d{2}-\\d{2} \\d{2}:\\d{2}\\] ${label.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}[\\s\\S]*?)- \\*\\*Actual:\\*\\* \\$[0-9.]+( \\(pending\\))?`, 'g');
  
  const matches = [...content.matchAll(labelPattern)];
  if (matches.length === 0) {
    throw new Error(`No pending entry found for label: ${label}`);
  }
  
  // Update the last match
  const lastMatch = matches[matches.length - 1];
  const replacement = lastMatch[1] + `- **Actual:** $${actualCost.toFixed(2)}`;
  content = content.substring(0, lastMatch.index) + replacement + content.substring(lastMatch.index + lastMatch[0].length);
  
  fs.writeFileSync(COST_TRACKING_FILE, content);
}

module.exports = {
  estimateCost,
  checkApprovalRequired,
  logSpawn,
  logActual,
  APPROVAL_THRESHOLD
};
```

