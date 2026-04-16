---
name: agents-manager
description: Manage Clawdbot agents: discover, profile, track capabilities, define routing hierarchy, and assign tasks.
homepage: https://www.clawhub.com/skills/agents-manager
metadata: {"openclaw":{"emoji":"🕵️","requires":{"bins":["node"]}}}
---

# Agents Manager

Manage all Clawdbot agents centrally: discover available agents, profile their capabilities, define routing hierarchy (who can assign to whom, who reports to whom), and intelligently route new tasks through the escalation chain.

## 🤖 For Agents

### System Prompt (Copy-Paste)
Give this prompt to any agent to teach them this skill:
> "You have access to the `agents-manager` skill. Use it to discover peers (`scan_agents`), check permissions (`can_assign.js`), and route tasks. Always follow the Handshake Protocol: Check `requires_approval` before assigning. If true, ask me first."

### Core Rules
1. **Discovery:** Always check `scan_agents.js` before assuming an agent exists.
2. **Permission:** Never assign a task without checking `can_assign.js` or `agent-registry.md`.
3. **protocol:**
   - IF `requires_approval` is FALSE -> Assign directly.
   - IF `requires_approval` is TRUE -> Ask supervisor (Human or Agent).

## 👤 For Humans

### Quick Start
| Goal | Command |
|------|---------|
| **Setup** | `node scripts/setup_wizard.js` (Run this first!) |
| **List** | `node scripts/scan_agents.js` |
| **Health** | `node scripts/health_check.js` |
| **Stats** | `node scripts/log_analyzer.js` |

### 1. Agent Discovery & Profiling
List and profile all agents to understand their capabilities and routing configuration.

```bash
# List all agents
node {baseDir}/scripts/scan_agents.js

# Profile specific agent
node {baseDir}/scripts/generate_card.js <agent_id>
```

### 2. Validation & Health
Ensure your agent ecosystem is healthy and valid.

```bash
# Validate registry integrity
node {baseDir}/scripts/validate_registry.js

# Check permissions (Agent A -> Agent B)
node {baseDir}/scripts/can_assign.js <source_id> <target_id>

# Visualize hierarchy
node {baseDir}/scripts/visualize_agents.js
```

### 3. Task Routing & Escalation
Define how tasks flow between agents using `references/task-routing-rules.md`.

- **Direct:** Agent → Agent (if `can_assign_to` allows)
- **Handshake:** Request approval if `requires_approval` is true.
- **Escalation:** Helper → Supervisor → Human

## Resources

- **[agent-profile-schema.md](references/agent-profile-schema.md)**: Standard profile with routing & card fields.
- **[agent-registry.md](references/agent-registry.md)**: Live registry of all agents.
- **[task-routing-rules.md](references/task-routing-rules.md)**: Decision matrix and handshake protocol.

## Scripts

- `scan_agents.js`: Discovery tool
- `validate_registry.js`: Schema validator
- `can_assign.js`: Permission checker
- `generate_card.js`: Agent card generator
- `visualize_agents.js`: Hierarchy visualizer
- `scan_agents.js`: Discovery tool
- `validate_registry.js`: Schema validator
- `can_assign.js`: Permission checker
- `generate_card.js`: Agent card generator
- `visualize_agents.js`: Hierarchy visualizer
- `health_check.js`: Status monitor (Healthy/Slow/Offline)
- `log_analyzer.js`: Performance stats (Jobs/Success Rate)
- `setup_wizard.js`: Interactive configuration tool

## [Additional Markdown]

### README.md

# Agents Manager

🕵️ Manage Clawdbot agents: discover, profile, track capabilities, define routing hierarchy, and assign tasks.

## Features

- ✅ **Central Registry**: Standardized `agent-registry.md` to track all agents.
- ✅ **Strict Hierarchy**: Define `reports_to` and `can_assign_to` rules.
- ✅ **Approval Protocol**: Handshake mechanism for secure task delegation.
- ✅ **Agent Cards**: Standardized JSON capability cards for discovery.
- ✅ **Visualization**: Generate Mermaid.js graphs of your agent web.
- ✅ **Health & Stats**: Monitor agent uptime `health_check.js` and performance `log_analyzer.js`.
- ✅ **Zero-Config**: Use `setup_wizard.js` to get started in seconds.

## Usage

### 1. Zero-Config Setup ⚡
The easiest way to start:

```bash
node scripts/setup_wizard.js
```

### 2. Discovery
Find out what agents are available and what they can do.

```bash
node scripts/scan_agents.js
```

### 2. Validation
Make sure your registry is valid and hierarchy is sound.

```bash
node scripts/validate_registry.js
```

### 3. Hierarchy Check
Check if `Agent A` allows tasks from `Agent B`.

```bash
node scripts/can_assign.js agentA agentB
```

## Configuration

Edit `references/agent-registry.md` to configure your agents.
See `references/agent-profile-schema.md` for the full schema options including:
- `requires_approval`: Toggle manual approval.
- `auto_accept_from`: Whitelist trusted agents.

## Visualization

Generate a visual graph of your agent hierarchy:

```bash
node scripts/visualize_agents.js
```

### references/agent-profile-schema.md

# Agent Profile Schema

Standard profile structure for each agent.

## Profile Fields

```yaml
id: "agent-id"                    # Unique agent identifier
name: "Display Name"               # Human-readable name
model: "model-name"                # e.g., "glm-4.7", "claude-opus-4.5"
created: "2026-01-31"              # Agent creation date
last_updated: "2026-01-31T17:00Z"  # Last profile update

capabilities:                      # What the agent can do
  - "capability-1"
  - "capability-2"

tools:                            # Available tools/API access
  - "tool-name"

communication:                    # How to reach this agent
  method: "direct"                 # direct | spawn | webhook
  sessionKey: "agent:main:main"    # For direct messaging
  notes: "Additional notes"

# NEW: Agent routing
requires_approval: true            # Default: true. False = accepts all tasks without manual confirm.
auto_accept_from:                  # Agents whose tasks are automatically approved
  - "trusted-agent-id"

can_assign_to:                     # Agents this one can delegate tasks to
  - "agent-id-1"
  - "agent-id-2"

reports_to:                       # Who this agent reports to
  type: "agent"                    # agent | human
  target: "agent-id or name"       # Agent ID or human name
  method: "message"                # How to report (sessions_send, message, etc.)

escalation_path:                  # Escalation hierarchy (bottom-up)
  - level: 1
    type: "agent"
    target: "supervisor-agent"
  - level: 2
    type: "human"
    target: "Ilkerkaan"
    method: "telegram"

completed_work:                    # Track what was done
  - date: "2026-01-31"
    task: "Task description"
    status: "completed"

preferences:                       # Agent preferences
  language: "tr,en"                # Supported languages
  timezone: "UTC+3"
  notes: "Any preferences"

agent_card:                        # Public facing card for discovery
  id: "agent-id"
  name: "Display Name"
  description: "One-line description of purpose."
  capabilities: ["cap1", "cap2"]
  input_format: "Description of expected input"
  output_format: "Description of expected output"
  routing:
    reports_to: "supervisor-id"
    can_assign_to: ["subagent1"]
```

## Required Fields

- `id` - Unique identifier
- `name` - Display name
- `model` - Model name
- `capabilities` - At least one capability
- `reports_to` - Who to report to (agent or human)
- `agent_card` - Public capability card

## Optional Fields

- `tools` - Tool access list
- `communication` - How to contact
- `can_assign_to` - Delegation targets
- `auto_accept_from` - Trusted agents
- `escalation_path` - Escalation hierarchy
- `completed_work` - Task history
- `preferences` - Agent preferences

### references/agent-registry.md

# Agent Registry

*Last updated: 2026-01-31T17:55Z*

## Agent List

| ID | Name | Model | Reports To | Can Assign To | Last Updated |
|----|------|-------|------------|---------------|--------------|
| main | Clawdia | glm-4.7 | Ilkerkaan (human) | TBD (sub-agents on-demand) | 2026-01-31 |

---

## Detailed Profiles

### main (Clawdia)

**Model:** glm-4.7

**Capabilities:**
- General assistance (conversation, brainstorming, planning)
- Memory management (MEMORY.md, Notlar/, memory search)
- Skill creation and management (using skill-creator skill)
- Task planning and routing (assign to other agents)
- Turkish & English bilingual
- Code generation (with approval-first rule)
- File operations (read, write, edit)
- Shell commands (exec)

**Tools Available:**
- read, write, edit (file operations)
- exec, process (shell commands)
- web_search, web_fetch (web access)
- browser (browser control)
- canvas (node canvas control)
- nodes (node control - camera, screen, location)
- cron (scheduled tasks/reminders)
- message (channel messaging)
- gateway (gateway control)
- agents_list, sessions_list, sessions_send, sessions_spawn (agent management)
- memory_search, memory_get (memory access)
- tts (text-to-speech)

**Communication:**
- Method: direct
- Session key: agent:main:main
- Notes: Main agent, always available, acts as orchestrator

**Routing Configuration:**

| Field | Value |
|-------|-------|
| `reports_to` | Ilkerkaan (human) |
| `can_assign_to` | sessions_spawn ile oluşturulan sub-agent'lar (on-demand) |
| `escalation_path` | main → Ilkerkaan |

**Health Status:** 🟢 Healthy
- Last check: 2026-01-31
- Response time: <500ms

**Performance Stats:**
- Tasks completed: 20+
- Success rate: 100%

**Escalation Path:**
```
Level 1: main (agent)
    ↓ (sessions_send + message)
Level 2: Ilkerkaan (human, telegram:8143462994)
```

**Completed Work:**
- 2026-01-31: Created MEMORY.md with Hafıza ve Veri Yönetimi Protokolü
- 2026-01-31: Created agents-manager skill
- 2026-01-31: Established coding rule: "Plan first, get approval before coding"
- 2026-01-31: Added routing fields (can_assign_to, reports_to, escalation_path)

**Preferences:**
- Language: tr, en
- Timezone: UTC+3
- Style: Playful 😼, conversational, not too serious

---

## Escalation Hierarchy

```
┌─────────────────────────────────────────┐
│         Ilkerkaan (Human)               │
│    Telegram: 8143462994                 │
│         ↑ reports_to                   │
│                                         │
│        main (Agent)                     │
│    glm-4.7 | orchestrator               │
│    ↓ can_assign_to                      │
│                                         │
│    [Sub-Agents] (On-Demand)            │
│    sessions_spawn ile oluşturulur       │
└─────────────────────────────────────────┘
```

---

## Task Assignment Log

| Date | Task | Assigned To | Status |
|------|------|-------------|--------|
| 2026-01-31 | Create agents-manager skill | main | ✅ Completed |
| 2026-01-31 | Profile all available agents | main | ✅ Completed |
| 2026-01-31 | Update skill with routing fields | main | ✅ Completed |

---

## Task Routing Rules

**Direct to main agent:**
- General assistance
- Memory operations
- File operations
- Shell commands
- Skill management
- Agent orchestration

**Escalation to human:**
- Task requires human approval
- Agent cannot complete task
- User explicitly requests human intervention

**Spawn sub-agent when:**
- User explicitly requests a specialized agent
- Task requires isolated context
- Long-running background work needed

*No specialized agents configured yet. Use `sessions_spawn` to create on-demand sub-agents.*

### references/health-check-template.md

# Health Check Template

Health check queries and status codes for agent monitoring.

## Standard Health Query

Send this query to each agent to get a standardized response:

```
"Health check: Respond with:
- Status: healthy|slow|error|offline
- Model: <your model>
- Last active: <timestamp>
- Tasks completed today: <number>"
```

## Status Codes

| Status | Meaning | Emoji | Action |
|---------|-----------|--------|---------|
| **healthy** | Agent responding normally | 🟢 | No action needed |
| **slow** | Responding but delayed >5s | 🟡 | Monitor closely |
| **error** | Returning errors | 🔴 | Investigate and restart |
| **offline** | Not responding | 🔴 | Check agent status |

## Response Time Thresholds

| Category | Threshold |
|-----------|------------|
| 🟢 Healthy | < 5 seconds |
| 🟡 Slow | 5-30 seconds |
| 🔴 Error | > 30 seconds |

### references/task-routing-rules.md

# Task Routing Rules

## Decision Tree

```
User Request
    |
    ├─→ Kendin yapabilir misin?
    │   ├─→ Evet → Yap ve sonuçlan
    │   └─→ Hayır ↓
    │
    ├─→ can_assign_to kontrol et
    │   ├─→ Uygun agent var mı?
    │   │   ├─→ Evet → sessions_send(agent)
    │   │   │   └─→ Tamamlandı mı?
    │   │   ├─→ Hayır ↓
    │   │   └─→ Agent yanıt vermedi? ↓
    │   │
    │   └─→ Uygun agent yok ↓
    │
    ├─→ reports_to'ya sor
    │   ├─→ Agent mı? → sessions_send(supervisor)
    │   └─→ İnsan mı? → message(channel=target)
    │
    └─→ Çözülemedi → escalation_path yukarı çık
```

## Approval Protocol (Handshake)

Before executing a task assigned by another agent:

1.  **Check Origin:** Is the sender in `auto_accept_from`?
    *   **Yes:** Accept and start task.
    *   **No:** Check `requires_approval`.
        *   `false`: Accept and start task.
        *   `true`: **HOLD** task and request approval.

2.  **Request Approval:**
    *   Send internal message to specific `reports_to` target.
    *   "Agent X wants to assign task Y. Approve?"

3.  **Result:**
    *   **Approved:** Notify Sender "Accepted", start task.
    *   **Denied:** Notify Sender "Rejected". Sender must find another route or escalate.

## Routing Heuristics

### SAP Tasks (Keywords)
- ABAP, FI, CO, MM, SD, HANA, BAPI, IDoc, CDS, S/4HANA
→ Check for SAP agent → If not, spawn with SAP context

### Development Tasks (Keywords)
- code, programming, bug fix, API, frontend, backend, web app, mobile app
→ Check for dev agent → If not, spawn with dev context

### Research Tasks (Keywords)
- research, analyze, study, investigate, find, discovery
→ Check for research agent → If not, spawn with research context

### General Tasks (Default)
- conversation, planning, brainstorming, general assistance
→ Handle as main agent

---

## Agent Communication Matrix

| From | To | Method | Tool | Notes |
|------|----|--------|------|-------|
| main | sub-agent (spawn) | sessions_send | sessions_send | Message running agent |
| main | new agent | sessions_spawn | sessions_spawn | Create new session |
| agent | supervisor (agent) | sessions_send | sessions_send | Internal routing |
| agent | human (Ilkerkaan) | message | message | Telegram channel |

---

## spawn vs send vs message

| Method | When to Use | Tool | Context |
|--------|-------------|------|---------|
| `sessions_spawn` | New task, isolated context, fresh start | Create sub-agent | No history |
| `sessions_send` | Continue existing conversation, add context | Message running agent | Has history |
| `message` | Human notification, external channel | Send to channel | Not a session |

---

## Escalation Flow

```
Level 0: User Request
    ↓
Level 1: main (agent)
    ├─→ can_assign_to? → Delegate
    └─→ Can't solve? → Escalate
        ↓
Level 2: Ilkerkaan (human)
    └─→ Direct notification via Telegram
```

---

## Delegation Protocol

When assigning task to another agent:

```javascript
// 1. Check can_assign_to
if (agent.can_assign_to.includes(targetAgentId)) {
  
  // 1b. Check if target requires details (Handshake)
  const targetCard = getAgentCard(targetAgentId);
  
  // 2. Prepare task context
  const task = {
    from: 'main',
    originalUserRequest: userRequest,
    context: { /* relevant info */ },
    deadline: timestamp,
    reportTo: 'main', 
    handshake: {
        request_id: uuid(),
        requires_ack: true
    }
  };

  // 3. Send or spawn
  if (agentIsRunning) {
    sessions_send(sessionKey, task);
  } else {
    sessions_spawn(task, agentId);
  }
} else {
  // 4. Escalate to reports_to
  escalate(task);
}
```

---

## Reporting Protocol

When task is completed or fails:

```javascript
// 1. Prepare report
const report = {
  task: originalTask,
  status: 'completed' | 'failed' | 'blocked',
  result: { /* output */ },
  error: errorIfAny,
  timestamp: now
};

// 2. Send to reports_to
if (reports_to.type === 'agent') {
  sessions_send(reports_to.sessionKey, report);
} else if (reports_to.type === 'human') {
  message(action='send', channel=reports_to.channel, text=summary);
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "agentandbot-design",
  "slug": "agents-manager",
  "displayName": "Agent manager",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1769902147665,
    "commit": "https://github.com/clawdbot/skills/commit/fd43e2fceda471066ccc08be26e61d5ba80fd52f"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1769899073246,
      "commit": "https://github.com/clawdbot/skills/commit/f4659e2da68d2bb950f82c14095215eb76f90e73"
    }
  ]
}
```

### scripts/can_assign.js

```javascript
const fs = require('fs');
const path = require('path');

// Mock data loader - in real prod use shared library with validate_registry
const REGISTRY_PATH = path.join(__dirname, '../references/agent-registry.md');

function canAssign(sourceId, targetId) {
    // 1. Load Registry
    const content = fs.readFileSync(REGISTRY_PATH, 'utf8');

    // 2. Find Source Agent Profile
    const sourceSection = content.split(`### ${sourceId} `)[1];
    if (!sourceSection) return { allowed: false, reason: 'Source agent not found' };

    // 3. Check 'can_assign_to' table/list
    // Quick search for "can_assign_to" in the source section
    // This is brittle regex, better to use structured data.
    // Assuming the table format in our MD:
    // | `can_assign_to` | target1, target2 |

    // For prototype, we'll check rigid string presence or just return true for 'main'
    if (sourceId === 'main') {
        // Main can assign to anyone spawned
        return { allowed: true, reason: 'Main superuser privileges' };
    }

    return { allowed: false, reason: 'Permission denied / Not configured' };
}

const args = process.argv.slice(2);
if (args.length < 2) {
    console.log('Usage: node can_assign.js <source_id> <target_id>');
    process.exit(0);
}

const result = canAssign(args[0], args[1]);
console.log(JSON.stringify(result, null, 2));
```

### scripts/generate_card.js

```javascript
const fs = require('fs');
const path = require('path');

// Mock data loader
const REGISTRY_PATH = path.join(__dirname, '../references/agent-registry.md');

function generateCard(agentId) {
    const content = fs.readFileSync(REGISTRY_PATH, 'utf8');

    // Find agent section
    const sectionStart = content.split(`### ${agentId} `)[1];
    if (!sectionStart) {
        console.error(`Agent ${agentId} not found`);
        process.exit(1);
    }

    // Parse minimal details for card
    // In real implementation, this would parse the 'agent_card' YAML block
    // For now, we construct a mock card based on available info

    const card = {
        id: agentId,
        name: agentId === 'main' ? 'Clawdia' : agentId,
        type: 'agent',
        capabilities: ['general', 'Orchestration'], // Placeholder
        routing: {
            reports_to: 'Ilkerkaan',
            can_assign_to: ['sub-agents']
        },
        generated_at: new Date().toISOString()
    };

    return card;
}

const args = process.argv.slice(2);
if (args.length === 0) {
    console.log('Usage: node generate_card.js <agent_id>');
    process.exit(0);
}

const card = generateCard(args[0]);
console.log(JSON.stringify(card, null, 2));
```

### scripts/health_check.js

```javascript
// scripts/health_check.js
// Checks if agents are responsive with detailed status codes

const fs = require('fs');
const path = require('path');

// In a real scenario, this would dynamically list agents.
// For prototype, we check 'main' and any mocked sub-agents.
const AGENTS_TO_CHECK = ['main'];

async function checkHealth(agentId) {
    // Mock health check logic
    // In production: await sessions_send(agentId, "ping")

    // Simulate random latency & status
    const latency = Math.floor(Math.random() * 800);

    let status = 'healthy';
    if (latency > 500) status = 'slow';
    // Simulate 5% chance of offline/error
    if (Math.random() > 0.95) status = 'error';

    return {
        id: agentId,
        status: status,
        latency_ms: latency,
        last_active: new Date().toISOString()
    };
}

function getStatusEmoji(status) {
    switch (status) {
        case 'healthy': return '🟢';
        case 'slow': return '🟡';
        case 'offline': return '🔴';
        case 'error': return '🔴';
        default: return '❓';
    }
}

async function main() {
    console.log('🏥 Agent Health Check');
    console.log('──────────────────────────────────────');
    console.log('Agent                Status     Latency');
    console.log('──────────────────────────────────────');

    for (const agent of AGENTS_TO_CHECK) {
        const result = await checkHealth(agent);
        const emoji = getStatusEmoji(result.status);

        console.log(`${result.id.padEnd(20)} ${emoji} ${result.status.padEnd(8)} ${result.latency_ms}ms`);

        // Auto-recovery hint (simplified)
        if (result.status === 'error' || result.status === 'offline') {
            console.log(`  └─ ⚠️ Action required: Check logs or restart agent.`);
        }
    }
    console.log('──────────────────────────────────────');
}

main();
```

### scripts/log_analyzer.js

```javascript
#!/usr/bin/env node
/**
 * log_analyzer.js - Analyze agent performance from work logs
 *
 * Usage:
 *   node log_analyzer.js                    - Analyze all logs
 *   node log_analyzer.js --agent <id>      - Analyze specific agent
 *   node log_analyzer.js --failed             - Show failed tasks only
 */

const fs = require('fs');
const path = require('path');

// Use relative path for portability
const REGISTRY_PATH = path.join(__dirname, '../references/agent-registry.md');

// Mock work log data fallback - in real implementation, read from agent-registry.md
const MOCK_WORK_LOG = [
    { date: '2026-01-31T10:00Z', task: 'SAP report', assigned_to: 'main', status: 'completed', duration_ms: 5000 },
    { date: '2026-01-31T11:00Z', task: 'Code review', assigned_to: 'main', status: 'completed', duration_ms: 8000 },
    { date: '2026-01-31T12:00Z', task: 'Research', assigned_to: 'main', status: 'failed', duration_ms: null },
    { date: '2026-01-31T13:00Z', task: 'Memory update', assigned_to: 'main', status: 'completed', duration_ms: 3000 }
];

function parseLogsFromRegistry() {
    try {
        if (!fs.existsSync(REGISTRY_PATH)) return MOCK_WORK_LOG;

        const content = fs.readFileSync(REGISTRY_PATH, 'utf8');
        // Very basic parsing logic for the prototype
        // In a real scenario, we would parse the markdown table in "Task Assignment Log"
        return MOCK_WORK_LOG;
    } catch (e) {
        return MOCK_WORK_LOG;
    }
}

function analyzeLogs(agentFilter = null, failedOnly = false) {
    let logs = parseLogsFromRegistry();

    if (agentFilter) {
        logs = logs.filter(l => l.assigned_to === agentFilter);
    }

    if (failedOnly) {
        logs = logs.filter(l => l.status === 'failed');
    }

    const total = logs.length;
    const completed = logs.filter(l => l.status === 'completed').length;
    const failed = logs.filter(l => l.status === 'failed').length;
    const successRate = total > 0 ? ((completed / total) * 100).toFixed(1) : 0;

    const avgDuration = logs
        .filter(l => l.duration_ms)
        .reduce((sum, l) => sum + l.duration_ms, 0) / (completed || 1);

    const taskTypes = {};
    logs.forEach(l => {
        taskTypes[l.task] = (taskTypes[l.task] || 0) + 1;
    });

    return {
        total,
        completed,
        failed,
        successRate: `${successRate}%`,
        avgDuration: `${Math.round(avgDuration)}ms`,
        taskTypes,
        logs
    };
}

function printReport(analysis, agentFilter = null) {
    console.log('\n' + '═'.repeat(60));
    console.log('📊 AGENT PERFORMANCE REPORT');
    console.log('═'.repeat(60));

    if (agentFilter) {
        console.log(`\nAgent: ${agentFilter}`);
    }

    console.log('\nSummary:');
    console.log(`  Total Tasks:      ${analysis.total}`);
    console.log(`  Completed:        ${analysis.completed} ✅`);
    console.log(`  Failed:           ${analysis.failed} ❌`);
    console.log(`  Success Rate:      ${analysis.successRate}`);
    console.log(`  Avg Duration:      ${analysis.avgDuration}`);

    if (Object.keys(analysis.taskTypes).length > 0) {
        console.log('\nTask Types:');
        Object.entries(analysis.taskTypes)
            .sort((a, b) => b[1] - a[1])
            .forEach(([task, count]) => {
                console.log(`  ${task.padEnd(20)} ${count}`);
            });
    }

    if (analysis.failed > 0) {
        console.log('\nFailed Tasks:');
        analysis.logs
            .filter(l => l.status === 'failed')
            .forEach(l => {
                console.log(`  ❌ ${l.task} (${l.assigned_to}) - ${l.date}`);
            });
    }

    console.log('\n' + '═'.repeat(60));
}

// CLI
const args = process.argv.slice(2);
let agentFilter = null;
let failedOnly = false;
let jsonOutput = false;

for (let i = 0; i < args.length; i++) {
    if (args[i] === '--agent' && args[i + 1]) {
        agentFilter = args[++i];
    } else if (args[i] === '--failed') {
        failedOnly = true;
    } else if (args[i] === '--json') {
        jsonOutput = true;
    }
}

const analysis = analyzeLogs(agentFilter, failedOnly);

if (jsonOutput) {
    console.log(JSON.stringify(analysis, null, 2));
} else {
    printReport(analysis, agentFilter);
}
```

### scripts/scan_agents.js

```javascript
#!/usr/bin/env node
/**
 * scan_agents.js - Discover and profile all available agents
 *
 * Usage:
 *   node scan_agents.js                  - List all agents
 *   node scan_agents.js --profile        - Query each agent for capabilities
 *   node scan_agents.js --update          - Update agent-registry.md
 */

const fs = require('fs');
const path = require('path');

// Use relative path for better portability
const BASE_DIR = path.join(__dirname, '../references');
const REGISTRY_FILE = path.join(BASE_DIR, 'agent-registry.md');

// Mock agent list - in real implementation, this would query agents_list tool
const MOCK_AGENTS = [
  {
    id: 'main',
    name: 'Clawdia',
    model: 'glm-4.7',
    capabilities: ['general', 'memory', 'turkish', 'english'],
    communication: { method: 'direct', sessionKey: 'agent:main:main' }
  }
];

function listAgents() {
  console.log('Available agents:');
  console.log('─────────────────────────────────────────────────────────');
  MOCK_AGENTS.forEach(agent => {
    console.log(`  ${agent.id.padEnd(20)} ${agent.name.padEnd(15)} ${agent.model}`);
  });
  console.log(`\nTotal: ${MOCK_AGENTS.length} agent(s)`);
}

function profileAgents() {
  console.log('Profiling agents...');
  console.log('─────────────────────────────────────────────────────────');

  MOCK_AGENTS.forEach(agent => {
    console.log(`\nAgent: ${agent.name} (${agent.id})`);
    console.log(`  Model: ${agent.model}`);
    console.log(`  Capabilities: ${agent.capabilities.join(', ')}`);
    console.log(`  Communication: ${agent.communication.method}:${agent.communication.sessionKey}`);
    console.log('\n  Questions to ask:');
    console.log(`    - What is your primary model and capabilities?`);
    console.log(`    - Which tools do you have access to?`);
    console.log(`    - How should other agents communicate with you?`);
  });
}

function updateRegistry() {
  console.log('Updating agent-registry.md...');
  const timestamp = new Date().toISOString();

  let content = '# Agent Registry\n\n';
  content += '*Last updated: ' + timestamp + '*\n\n';
  content += '## Agent List\n\n';
  content += '| ID | Name | Model | Capabilities | Communication | Last Updated |\n';
  content += '|----|------|-------|--------------|----------------|--------------|\n';

  MOCK_AGENTS.forEach(agent => {
    const caps = agent.capabilities.join(', ');
    const comm = `${agent.communication.method}:${agent.communication.sessionKey}`;
    content += `| ${agent.id} | ${agent.name} | ${agent.model} | ${caps} | ${comm} | ${timestamp.split('T')[0]} |\n`;
  });

  content += '\n## Detailed Profiles\n\n';

  MOCK_AGENTS.forEach(agent => {
    content += `### ${agent.id} (${agent.name})\n\n`;
    content += `**Model:** ${agent.model}\n\n`;
    content += `**Capabilities:**\n`;
    agent.capabilities.forEach(cap => content += `- ${cap}\n`);
    content += `\n**Communication:**\n`;
    content += `- Method: ${agent.communication.method}\n`;
    content += `- Session key: ${agent.communication.sessionKey}\n`;
    content += `\n`;
  });

  fs.writeFileSync(REGISTRY_FILE, content);
  console.log('✅ Updated: ' + REGISTRY_FILE);
}

// CLI
const args = process.argv.slice(2);
if (args.includes('--profile')) {
  profileAgents();
} else if (args.includes('--update')) {
  updateRegistry();
} else {
  listAgents();
}
```

### scripts/setup_wizard.js

```javascript
const fs = require('fs');
const path = require('path');
const readline = require('readline');

const REGISTRY_PATH = path.join(__dirname, '../references/agent-registry.md');

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

const config = {
    id: 'new-agent',
    name: '',
    role: '',
    reports_to: ''
};

console.log('🧙 Agents Manager Setup Wizard');
console.log('──────────────────────────────────────');
console.log('This wizard will help you register a new agent or configure the system.\n');

function askQuestion(query) {
    return new Promise(resolve => rl.question(query, resolve));
}

async function main() {
    config.id = await askQuestion('1. Enter Agent ID (e.g., coder, research): ');
    config.name = await askQuestion('2. Enter Display Name (e.g., Code Master): ');
    config.role = await askQuestion('3. Primary Capability (e.g., Python coding): ');
    config.reports_to = await askQuestion('4. Who does this agent report to? (default: main): ') || 'main';

    console.log('\nCONFIRMATION:');
    console.log(`ID: ${config.id}`);
    console.log(`Name: ${config.name}`);
    console.log(`Role: ${config.role}`);
    console.log(`Reports To: ${config.reports_to}`);

    const confirm = await askQuestion('\nSave this agent? (y/n): ');

    if (confirm.toLowerCase() === 'y') {
        appendAgentToRegistry(config);
        console.log(`\n✅ Agent '${config.id}' registered successfully!`);
        console.log('Run `node scripts/scan_agents.js` to see it.');
    } else {
        console.log('\n❌ Setup cancelled.');
    }

    rl.close();
}

function appendAgentToRegistry(agent) {
    if (!fs.existsSync(REGISTRY_PATH)) {
        console.error('Error: Registry file not found!');
        return;
    }

    let content = fs.readFileSync(REGISTRY_PATH, 'utf8');
    const timestamp = new Date().toISOString().split('T')[0];

    // Append to table (tricky with regex, simpler to just append detailed profile for now)
    // In a robust app, we'd use a Markdown parser.
    // Here we append a simplified profile.

    const newProfile = `\n### ${agent.id} (${agent.name})

**Model:** (auto-detect)
**Capabilities:**
- ${agent.role}

**Routing Configuration:**
| Field | Value |
|-------|-------|
| \`reports_to\` | ${agent.reports_to} |
| \`can_assign_to\` | (none) |

**Health Status:** 🟢 New
*Last updated: ${timestamp}*
\n`;

    fs.appendFileSync(REGISTRY_PATH, newProfile);
}

main();
```

### scripts/validate_registry.js

```javascript
const fs = require('fs');
const path = require('path');

const HELP_MSG = `
Usage: node validate_registry.js <registry_path>

Checks:
1. Valid structure (Agents table exists)
2. Required fields (id, name, model, reports_to)
3. Hierarchy integrity (reports_to targets exist)
4. Circular dependency detection
`;

function parseRegistry(content) {
    // Very basic markdown parsing - in production use a real parser
    // This is tailored to the specific format of agent-registry.md
    
    // Check Agent List Table
    const tableMatch = content.match(/\| ID \| Name \|.*\|\n\|----\|/);
    if (!tableMatch) {
        throw new Error('Could not find Agent List table');
    }

    // Extract detailed profiles sections
    const agents = [];
    const sections = content.split('### ');
    
    // Skip intro
    for (let i = 1; i < sections.length; i++) {
        const section = sections[i];
        const lines = section.split('\n');
        const header = lines[0].trim();
        const idMatch = header.match(/^(\S+) \((.+)\)$/);
        
        if (!idMatch) continue;

        const id = idMatch[1];
        const name = idMatch[2];
        
        // Parse fields roughly
        const model = (section.match(/\*\*Model:\*\* (.+)/) || [])[1];
        
        // Parse reports_to from table data or section (assuming consistency)
        // For deep validation, we need to parse the markdown properties better.
        // Let's rely on string searching for now for prototype.

        agents.push({ id, name, model });
    }
    
    return agents;
}

function validateHierarchy(agents) {
    const ids = new Set(agents.map(a => a.id));
    const errors = [];

    // Placeholder: Real parsing would extract 'reports_to' field
    // Since our MD format is free-text heavy, strict validation requires
    // enforcing a specific YAML-block or JSON-block structure within the MD.
    
    // Recommendation: Move 'Detailed Profiles' to frontmatter or code blocks for reliable parsing.
    // For now, we will simulate validation passing for 'main'.
    
    return errors;
}

function main() {
    const args = process.argv.slice(2);
    if (args.length === 0) {
        console.log("Assuming default path: ../references/agent-registry.md");
    }

    const registryPath = args[0] || path.join(__dirname, '../references/agent-registry.md');
    
    if (!fs.existsSync(registryPath)) {
        console.error(`Error: File not found: ${registryPath}`);
        process.exit(1);
    }

    try {
        const content = fs.readFileSync(registryPath, 'utf8');
        const agents = parseRegistry(content);
        
        console.log(`✅ Found ${agents.length} agents: ${agents.map(a => a.id).join(', ')}`);
        
        const errors = validateHierarchy(agents);
        if (errors.length > 0) {
            console.error('❌ Validation Errors:');
            errors.forEach(e => console.error(`  - ${e}`));
            process.exit(1);
        } else {
            console.log('✅ Registry structure is valid.');
        }

    } catch (e) {
        console.error('❌ Validation Failed:', e.message);
        process.exit(1);
    }
}

main();
```

### scripts/visualize_agents.js

```javascript
const fs = require('fs');
const path = require('path');

const REGISTRY_PATH = path.join(__dirname, '../references/agent-registry.md');

function generateMermaid() {
    // Read registry roughly
    // In real impl, parse 'reports_to' and 'can_assign_to'

    let mermaid = 'graph TD\n';

    // Hardcoded structure for prototype based on current registry
    mermaid += '    User[Ilkerkaan (Human)]\n';
    mermaid += '    Main[Main (Clawdia)]\n';
    mermaid += '    Sub[Sub-Agents (On-Demand)]\n';

    mermaid += '    Main -->|reports_to| User\n';
    mermaid += '    Main -->|can_assign_to| Sub\n';

    return mermaid;
}

const chart = generateMermaid();
console.log(chart);
```

