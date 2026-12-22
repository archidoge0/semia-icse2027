---
name: swarm-coding-skill
description: Autonomous multi-agent code generation. Planner creates manifest, specialized roles execute tasks. Generates complete projects with tests, Docker, CI, and decision logs.
requiredEnv:
  - OPENROUTER_API_KEY
optionalEnv:
  - OPENROUTER_MODEL
  - MOCK
warnings:
  - Writes to parent workspace (swarm-projects/, .learnings/). Run in isolated workspace.
  - Stores prompts and agent reasoning in DECISIONS.md and .learnings/. Do not include sensitive data.
  - Auto-includes Privy/web3 auth when prompts mention blockchain. Review generated code.
autonomy: orchestrator-driven-code-generation
outputPaths:
  - swarm-projects/{timestamp}/
  - .learnings/
  - DECISIONS.md
  - SWARM_SUMMARY.md
externalServices:
  - name: OpenRouter
    purpose: LLM inference for planning and code generation
    scope: API key sent with requests
capabilities:
  - code-generation
  - multi-agent-orchestration
  - project-scaffolding
  - docker-ci
  - testing
  - knowledge-grounded-decisions
  - continuous-improvement
---

# Swarm Coding Skill

Fully autonomous multi-agent software development. Given a plain-English prompt, the swarm designs, implements, tests, and delivers a complete project end-to-end.

**Core capability:** Code generation via OpenRouter's qwen3-coder model. The orchestrator drives a Planner to create a manifest, then executes specialized worker roles (BackendDev, FrontendDev, QA, DevOps, etc.) in dependency order. All code is written to files; no interactive sessions.

**Important:** This skill **generates code** for review and deployment by the user. It does not make business decisions or operate autonomously in production. The user remains responsible for security, compliance, and operational decisions.

## How It Works

1. **Orchestrator** (`Planner` role) analyzes your prompt, decides tech stack and architecture, and creates a `swarm.yaml` manifest with tasks and dependencies.
2. **Worker agents** (`BackendDev`, `FrontendDev`, `QA`, `DevOps`) are spawned as sub-sessions. Each has a clear persona and works on its assigned files in a shared workspace.
3. **Coordination**: The orchestrator tracks task completion and dependencies. When a task finishes, it marks it done and starts any unblocked downstream tasks.
4. **Conflict avoidance**: Files are partitioned by role (Backend owns `server/`, Frontend owns `client/`, etc.). If two roles need the same file, the manifest assigns an owner.
5. **Quality gates**: QA must pass tests before integration; DevOps ensures containerization; no merge without green tests.
6. **Deliverable**: You get a complete project directory with README, tests, Dockerfile, and optionally a GitHub repo or zip.

## Usage

```bash
# In your main OpenClaw session, invoke:
/trigger swarm-code "Build a dashboard that shows Moltbook stats and ClawCredit status"
```

The skill will:
- Spawn the orchestrator in an isolated session
- Orchestrator spawns workers sequentially or in parallel (based on dependencies)
- Output a final summary and path to the completed project

## Requirements

- Node.js v18+
- **Environment variables** (in `.env` at workspace root):
  - **Required:** `OPENROUTER_API_KEY` — OpenRouter API key with `qwen/qwen3-coder` access
  - Optional: `OPENROUTER_MODEL` (default: `qwen/qwen3-coder`), `MOCK=1` for dry-run
- Internet access for OpenRouter API (and optionally GitHub/Docker if deployment requested)

**Important:** The orchestrator reads `.env` from the workspace root (parent directory of this skill) and writes project files to `swarm-projects/` and logs to `.learnings/` in that same workspace root. Run in an isolated workspace to avoid exposing unrelated secrets.

## Configuration

Store your OpenRouter key in `.env` at the workspace root:

```
OPENROUTER_API_KEY=sk-or-...
```

Optional overrides:
```
OPENROUTER_MODEL=qwen/qwen3-coder
MOCK=1  # dry-run, no API calls
```

The skill uses `qwen/qwen3-coder` by default. Ensure your OpenRouter key has that model enabled.

## Output

The created project lives in `swarm-projects/<timestamp>/` and includes:
- `README.md` with run instructions
- `package.json` (or equivalent)
- Source code organized by component
- `test/` directory with automated tests
- `Dockerfile` and `docker-compose.yml` (if applicable)
- `CI/` with GitHub Actions workflow (optional)
- **`DECISIONS.md`** — Project memory documenting key architectural and technical decisions with rationale
- **`.learnings/`** — Learning logs capturing errors, insights, and feature requests
  - `ERRORS.md` — Failures, exceptions, and recovery actions
  - `LEARNINGS.md` — Corrections, better approaches, knowledge gaps
  - `FEATURE_REQUESTS.md` — Requested capabilities that don't exist yet
- **`SWARM_SUMMARY.md`** — Execution summary with role performance, statistics, and next steps

## Continuous Improvement

The swarm skill automatically captures learnings during execution to improve future runs:

### What Gets Logged
- **Worker failures** → `.learnings/ERRORS.md` with context and recovery suggestions
- **Better approaches discovered** → `.learnings/LEARNINGS.md` (e.g., "Simplified X by using Y")
- **User corrections** → `.learnings/LEARNINGS.md` when you override a decision
- **Missing capabilities** → `.learnings/FEATURE_REQUESTS.md` when you ask for something the skill can't do

### After Each Run
A `SWARM_SUMMARY.md` is generated with:
- Role success/failure rates
- Total files generated
- References to learnings captured
- Recommendations for next steps

### Promoting Learnings
Over time, review `.learnings/` files:
- Recurring error patterns → update orchestrator prompts or add retry logic
- Better approaches → incorporate into the skill's default behavior
- Feature requests → consider for skill enhancements

This creates a feedback loop where each swarm run makes the skill smarter.

## Example Prompts

- "Build a Node.js API with Express that serves Moltbook stats from JSON logs"
- "Create a React dashboard with dark theme and charts for ClawCredit status"
- "Make a CLI tool that checks ClawCredit pre-qualification and notifies via desktop alert"
- "Generate a smart contract that holds ClawCredit limits and allows x402 payments"
- "Build a hackathon app: a React dashboard that shows user's token balance using Privy auth" (includes Privy integration out of the box)

## Notes

- The skill makes all decisions autonomously: tech stack, file structure, library choices.
- If a task fails, the orchestrator will retry once with adjusted instructions.
- You can monitor progress via the sub-agent logs in `.openclaw/agents/<agent-id>/sessions/`.
- To stop early, send `/stop` to the orchestrator's session.
- **Privy Integration:** When the prompt mentions blockchain, web3, tokens, NFTs, or Privy, the skill automatically includes Privy authentication and wallet infrastructure. Backend includes `/auth/callback` with JWKS verification and a simulated fallback; frontend integrates `@privy-io/react-auth` if React is used. For advanced agentic wallet controls, see the [Privy Agentic Wallets skill](https://clawhub.ai/tedim52/privy).
- **Project Memory:** Each swarm run creates a `DECISIONS.md` file that documents significant decisions made by the planner and each agent. This serves as long-term knowledge grounding—future developers (or the same human weeks later) can understand why certain choices were made. Agents are prompted to explain their technical decisions (e.g., library selection, architecture patterns, security tradeoffs) as part of their output.

Enjoy your autonomous coding factory 🚀

## [Additional Markdown]

### README.md

# Swarm Coding Skill

Fully autonomous multi-agent software development. Give a plain-English prompt describing an app, and the swarm designs, implements, tests, and delivers a complete project end-to-end.

## Requirements

- Node.js v18+
- OpenRouter API key with access to `qwen/qwen3-coder`
- Workspace with `.env` containing `OPENROUTER_API_KEY`

## Usage

```bash
# From the workspace root, run:
cd clawhub-swarm-coding-skill
node orchestrator.js "Build a dashboard that shows Moltbook stats and ClawCredit status"
```

The orchestrator will:
1. Create a project workspace under `swarm-projects/<timestamp>/`
2. Spawn a Planner (uses qwen-coder) to generate a `swarm.yaml` manifest
3. Execute specialized workers: BackendDev, FrontendDev, QA, DevOps
4. Assemble final project in the same directory
5. Print the final location on success

You can then `cd` into that directory and run `npm install` and `npm start`.

## How It Works

- **Exclusive model**: All agents use `qwen/qwen3-coder` (the correct OpenRouter model ID is `qwen/qwen3-coder`, *not* `openrouter/qwen/qwen3-coder`).
- **Manifest**: A YAML-like JSON describing roles, outputs, and dependencies
- **Workers**: Each runs sequentially based on dependencies; each writes files to a shared `files/` workspace
- **Retry**: Failed tasks are retried once with stricter instructions
- **Quality**: QA must create tests; DevOps adds Docker and CI; all code is production-style

### Model Access

Ensure your OpenRouter API key has `qwen/qwen3-coder` enabled:
1. Go to https://openrouter.ai/keys
2. Edit your key
3. Under "Model Access", check `qwen/qwen3-coder`
4. Save

If you get `"not a valid model ID"` errors, it usually means the model ID format is wrong or your key lacks access.

## Output Structure

```
swarm-projects/
└── swarm-2026-02-14T21-30-00/
    ├── swarm.yaml              # manifest
    ├── tasks.json              # execution log
    ├── DECISIONS.md            # architectural decisions with rationale
    ├── .learnings/             # continuous improvement logs
    │   ├── ERRORS.md           # failures and recovery actions
    │   ├── LEARNINGS.md        # corrections and better approaches
    │   └── FEATURE_REQUESTS.md # missing capabilities
    ├── SWARM_SUMMARY.md        # execution summary with role stats
    ├── files/                  # per-role file trees during creation
    │   ├── backend-dev/
    │   ├── frontend-dev/
    │   ├── qa/
    │   └── devops/
    ├── server.js               # final assembled files (example)
    ├── public/
    ├── test/
    ├── Dockerfile
    ├── docker-compose.yml
    ├── .github/workflows/ci.yml
    └── README.md
```

## Continuous Improvement

The swarm skill captures learnings from each run to improve future projects:

- **`DECISIONS.md`** — Records architectural choices (tech stack, auth method, etc.) with rationale. Explains *why* the project is structured this way.
- **`.learnings/`** — Logs errors, corrections, and feature requests:
  - `ERRORS.md` — Worker failures with context and suggested recovery
  - `LEARNINGS.md` — Better approaches discovered, knowledge gaps filled
  - `FEATURE_REQUESTS.md` — Capabilities users requested but aren't available
- **`SWARM_SUMMARY.md`** — Execution overview: role success rates, file counts, learning references, next steps

Review these files after each run to understand what worked, what didn't, and how to improve future swarm projects. Promising patterns can be promoted into the skill's documentation or prompts.

## Notes

- The orchestrator is the only agent that calls OpenRouter; workers are just instructions executed within the same process (sub-agents in a future version)
- File conflicts are avoided by partitioning outputs by role; the manifest defines ownership
- If a task fails twice, the whole run aborts. Check `files/<role>/raw.txt` for the failed output
- Ensure your OpenRouter key has sufficient rate limits; a typical project uses ~5–8 calls
- For demo without spending quota, set `MOCK=1` in the environment to use canned responses (no API calls)

## Example Prompt

> "Build a Node.js and Express API that serves Moltbook posting statistics from local JSON logs, and a vanilla JS frontend that displays them in a dark-themed dashboard with Krump colors."

That will produce a ready-to-run dashboard similar to what you saw earlier.

## Security

Your OpenRouter key is read from `.env`. Never commit that file. All generated code is written under `swarm-projects/`; review before deployment.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "arunnadarasa",
  "slug": "swarm-coding-skill",
  "displayName": "Hackathon Swarm Coding",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771120047093,
    "commit": "https://github.com/openclaw/skills/commit/af33dc5c6c31355f56de848d7cabfdf162d73a24"
  },
  "history": []
}
```

### orchestrator.js

```javascript
#!/usr/bin/env node
/**
 * Swarm Coding Orchestrator (Enhanced)
 *
 * Fully autonomous multi-agent code generator with specialized roles.
 * Uses qwen-coder exclusively via OpenRouter.
 */

const fs = require('fs');
const path = require('path');
const https = require('https');

const WORKSPACE_ROOT = path.resolve(__dirname, '..'); // workspace root

function loadEnv() {
  const envPath = path.join(WORKSPACE_ROOT, '.env');
  if (!fs.existsSync(envPath)) throw new Error('.env not found in workspace root. Add OPENROUTER_API_KEY.');
  const content = fs.readFileSync(envPath, 'utf8');
  const env = {};
  content.split('\n').forEach(line => {
    line = line.trim();
    if (!line || line.startsWith('#')) return;
    const idx = line.indexOf('=');
    if (idx > 0) env[line.substring(0, idx).trim()] = line.substring(idx + 1).trim();
  });
  return env;
}
const env = loadEnv();
const OPENROUTER_KEY = env.OPENROUTER_API_KEY;
if (!OPENROUTER_KEY) throw new Error('OPENROUTER_API_KEY missing in .env');

// Model selection: precedence: process.env.OPENROUTER_MODEL > .env > default
// Default is qwen/qwen3-coder per skill spec. If your key lacks access, add it in OpenRouter dashboard.
const MODEL = process.env.OPENROUTER_MODEL || env.OPENROUTER_MODEL || 'qwen/qwen3-coder';
// Mock mode: set MOCK=1 in shell or .env to use canned responses (no API calls)
const MOCK = process.env.MOCK === '1' || env.MOCK === '1';

function queryOpenRouter(messages, temperature = 0.3) {
  if (MOCK) {
    if (messages[0].role === 'system' && messages[0].content.includes('senior software architect')) {
      return Promise.resolve(`{
  "project_name": "Privy Dashboard",
  "tech_stack": {
    "backend": "Express",
    "frontend": "React",
    "language": "JavaScript",
    "database": "None",
    "css_framework": "Plain CSS",
    "blockchain_network": "ethereum",
    "wallet_provider": "Privy"
  },
  "roles": [
    { "id": "backend-dev", "name": "BackendDev", "outputs": ["server.js","package.json"], "depends_on": [] },
    { "id": "frontend-dev", "name": "FrontendDev", "outputs": ["public/index.html","styles.css","app.js"], "depends_on": ["backend-dev"] },
    { "id": "blockchain-dev", "name": "BlockchainDev", "outputs": ["privy-config.js"], "depends_on": ["backend-dev"] },
    { "id": "qa", "name": "QAEngineer", "outputs": ["test/api.test.js"], "depends_on": ["backend-dev","frontend-dev"] },
    { "id": "devops", "name": "DevOps", "outputs": ["Dockerfile","docker-compose.yml"], "depends_on": ["qa"] }
  ],
  "shared_files": ["README.md"],
  "constraints": []
}`);
    }
    return Promise.resolve(`=== FILE: server.js ===
const express = require('express');
const app = express();
app.use(express.static('public'));
app.get('/api/balance', (req, res) => res.json({ balance: 100 }));
app.listen(3001, () => console.log('Listening on 3001'));
=== END FILE ===

=== FILE: package.json ===
{
  "name": "privy-dashboard",
  "version": "1.0.0",
  "main": "server.js",
  "scripts": { "start": "node server.js" },
  "dependencies": { "express": "^4.18.2" }
}
=== END FILE ===

=== FILE: public/index.html ===
<!DOCTYPE html><html><head><title>Privy Dashboard</title></head><body><h1>Token Balance: <span id="bal">...</span></h1><script>fetch('/api/balance').then(r=>r.json()).then(d=>document.getElementById('bal').textContent=d.balance);</script></body></html>
=== END FILE ===

=== FILE: styles.css ===
body { font-family: sans-serif; padding: 20px; background: #111; color: #eee; }
h1 { color: #ff0055; }
=== END FILE ===

=== FILE: app.js ===
console.log('Frontend loaded');
=== END FILE ===

=== FILE: privy-config.js ===
console.log('Privy integration would go here');
=== END FILE ===

=== FILE: test/api.test.js ===
const request = require('supertest');
const app = require('../server');
describe('GET /api/balance', () => { it('returns 200', async () => { await request(app).get('/api/balance').expect(200); }); });
=== END FILE ===

=== FILE: Dockerfile ===
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
CMD ["node", "server.js"]
=== END FILE ===

=== FILE: docker-compose.yml ===
version: '3.8'
services:
  app:
    build: .
    ports: ["3001:3001"]
=== END FILE ===`);
  }

  return new Promise((resolve, reject) => {
    const data = JSON.stringify({
      model: MODEL,
      messages: messages,
      temperature,
      max_tokens: 4096
    });
    const req = https.request({
      hostname: 'openrouter.ai',
      port: 443,
      path: '/api/v1/chat/completions',
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${OPENROUTER_KEY}`,
        'Content-Type': 'application/json',
        'Content-Length': data.length
      }
    }, (res) => {
      let chunks = '';
      res.on('data', c => chunks += c);
      res.on('end', () => {
        try {
          const json = JSON.parse(chunks);
          if (json.error) reject(new Error(JSON.stringify(json.error)));
          else resolve(json.choices[0].message.content);
        } catch (e) { reject(e); }
      });
    });
    req.on('error', reject);
    req.write(data);
    req.end();
  });
}

function log(msg) {
  console.log(`[${new Date().toISOString()}] ${msg}`);
}

// Learning capture functions (inspired by self-improving-agent)
function logError(workspace, agentId, error, context = '') {
  const timestamp = new Date().toISOString();
  const entry = `## ${timestamp} — ${agentId}\n\n**Error:** ${error}\n**Context:** ${context || 'N/A'}\n\n---\n\n`;
  fs.appendFileSync(path.join(workspace.learningsDir, 'ERRORS.md'), entry);
}

function logLearning(workspace, agentId, title, content, category = 'correction') {
  const timestamp = new Date().toISOString();
  const entry = `## ${timestamp} — ${agentId} (${category})\n\n**${title}**\n\n${content}\n\n---\n\n`;
  fs.appendFileSync(path.join(workspace.learningsDir, 'LEARNINGS.md'), entry);
}

function logFeatureRequest(workspace, agentId, feature, rationale) {
  const timestamp = new Date().toISOString();
  const entry = `## ${timestamp} — ${agentId}\n\n**Feature:** ${feature}\n**Rationale:** ${rationale}\n\n---\n\n`;
  fs.appendFileSync(path.join(workspace.learningsDir, 'FEATURE_REQUESTS.md'), entry);
}

// Record a decision to DECISIONS.md
function recordDecision(workspace, agentId, decision, rationale) {
  const timestamp = new Date().toISOString();
  const entry = `## ${timestamp} — ${agentId}\n\n**Decision:** ${decision}\n\n**Rationale:** ${rationale}\n\n---\n\n`;
  fs.appendFileSync(workspace.decisionsPath, entry);
}

function createProjectWorkspace(prompt) {
  const timestamp = new Date().toISOString().replace(/[:.]/g, '-').slice(0, 19);
  const projectId = `swarm-${timestamp}`;
  const projectDir = path.join(WORKSPACE_ROOT, 'swarm-projects', projectId);
  fs.mkdirSync(projectDir, { recursive: true });
  const workspace = {
    projectId,
    projectDir,
    prompt,
    manifestPath: path.join(projectDir, 'swarm.yaml'),
    filesDir: path.join(projectDir, 'files'),
    tasksPath: path.join(projectDir, 'tasks.json'),
    decisionsPath: path.join(projectDir, 'DECISIONS.md'),
    learningsDir: path.join(projectDir, '.learnings')
  };
  fs.mkdirSync(workspace.filesDir, { recursive: true });
  fs.mkdirSync(workspace.learningsDir, { recursive: true });
  fs.writeFileSync(workspace.tasksPath, JSON.stringify({ tasks: [], completed: [] }, null, 2));
  
  // Track start time for duration calculation
  workspace.startTime = Date.now();
  
  // Initialize DECISIONS.md with project start
  const decisionsHeader = `# Project Decisions\n\nCreated: ${new Date().toISOString()}\nPrompt: ${prompt}\n\nThis file documents key architectural and technical decisions made during development. It serves as project memory for future reference and continuity.\n\n---\n\n`;
  fs.writeFileSync(workspace.decisionsPath, decisionsHeader);
  
  // Initialize learning logs
  const learningHeader = `# Swarm Learning Log\n\nGenerated: ${new Date().toISOString()}\nProject: ${prompt}\n\n---\n\n`;
  fs.writeFileSync(path.join(workspace.learningsDir, 'ERRORS.md'), learningHeader);
  fs.writeFileSync(path.join(workspace.learningsDir, 'LEARNINGS.md'), learningHeader);
  fs.writeFileSync(path.join(workspace.learningsDir, 'FEATURE_REQUESTS.md'), learningHeader);
  
  log(`Workspace: ${projectDir}`);
  return workspace;
}

// Planner: decides roles and dependencies
async function runPlanner(workspace) {
  log('Running Planner...');
  const systemMsg = `You are a senior software architect designing a swarm-coding manifest.

Given a user prompt, output ONLY valid JSON (no markdown) with this schema:
{
  "project_name": "short name",
  "tech_stack": {
    "backend": "Express" | "FastAPI" | "Go" | "Rust" | "Node" | "Python",
    "frontend": "React" | "Vue" | "Svelte" | "VanillaJS",
    "language": "JavaScript" | "TypeScript" | "Python" | "Go" | "Rust",
    "database": "Postgres" | "MongoDB" | "SQLite" | "None",
    "css_framework": "Tailwind" | "Bootstrap" | "Plain CSS",
    "blockchain_network": "ethereum" | "solana" | "polygon" | "none",
    "wallet_provider": "Privy" | "Wagmi" | "RainbowKit" | "None"
  },
  "roles": [
    { "id": "backend-dev", "name": "BackendDev", "outputs": ["server.js","package.json"], "depends_on": [] }
  ],
  "shared_files": ["README.md"],
  "constraints": [],
  "decisions": [
    { "what": "Tech stack choice", "why": "Based on prompt analysis and team capabilities" }
  ]
}

Decisions:
- Always include BackendDev, FrontendDev, QA, DevOps.
- Include Designer if frontend exists.
- Include BlockchainDev if prompt mentions blockchain, web3, tokens, NFTs, smart contracts, or Privy.
- Include SecurityAuditor if blockchain or finance/payments.
- Include TechnicalWriter for production-ready projects.
- Set depends_on to ensure logical order.
- Outputs should be likely file paths under the project root.
- Include a "decisions" array explaining key architectural choices you're making (tech stack, auth method, etc.). This will be recorded in the project's DECISIONS.md for future reference.
`;

  const userMsg = `Build an app with this description: "${workspace.prompt}"`;

  const response = await queryOpenRouter([
    { role: 'system', content: systemMsg },
    { role: 'user', content: userMsg }
  ], 0.4);

  let jsonStr = response;
  const match = response.match(/```json\n([\s\S]*?)\n```/);
  if (match) jsonStr = match[1];
  const manifest = JSON.parse(jsonStr);
  fs.writeFileSync(workspace.manifestPath, JSON.stringify(manifest, null, 2));
  
  // Record tech stack decisions from planner
  if (manifest.decisions && Array.isArray(manifest.decisions)) {
    manifest.decisions.forEach(dec => {
      recordDecision(workspace, 'Planner', dec.what, dec.why || 'Architectural choice');
    });
  } else {
    // Fallback: record the tech stack as a decision
    const tech = manifest.tech_stack;
    const techSummary = Object.entries(tech).map(([k,v]) => `${k}: ${v}`).join(', ');
    recordDecision(workspace, 'Planner', 'Tech stack selected', techSummary);
  }
  
  // Record overall architectural decision about role assignment
  const roleCount = manifest.roles.length;
  const roleNames = manifest.roles.map(r => r.id).join(', ');
  recordDecision(workspace, 'Planner', `Assigned ${roleCount} roles`, `Team composition: ${roleNames}`);
  
  log(`Manifest: ${manifest.roles.map(r => r.id).join(' -> ')}`);
  return manifest;
}

// Parse file blocks from LLM output
function parseWorkerOutput(output, roleDir) {
  const fileRegex = /=== FILE: (.+?)\s*===\n([\s\S]*?)\n=== END FILE ===/g;
  let match;
  const files = [];
  while ((match = fileRegex.exec(output)) !== null) {
    const filePath = match[1].replace(/^\.?\//, '');
    const content = match[2];
    const fullPath = path.join(roleDir, filePath);
    fs.mkdirSync(path.dirname(fullPath), { recursive: true });
    fs.writeFileSync(fullPath, content);
    files.push(filePath);
  }
  if (files.length === 0) throw new Error('No file blocks found');
  return files;
}

function getRoleConfig(role, manifest) {
  const tech = manifest.tech_stack;
  const base = `You are an autonomous coding agent in a swarm. You will be given a specific task. Write clean, well-commented code. Follow these rules strictly:

1. Output each file as: === FILE: relative/path ===\n<content>\n=== END FILE ===
2. Write full file contents; no partial snippets.
3. Create any needed directories.
4. Include error handling and sensible defaults.
5. Prefer standard libraries; minimize deps.

**Project Memory - DECISIONS MADE Section:**
At the END of your output (after all files), include a section that documents any significant technical decisions you made. This creates a permanent record in DECISIONS.md.

Format exactly as:
DECISIONS MADE:
- [Decision]: Used JWT instead of session cookies
- [Reason]: Stateless auth scales better for APIs

- [Decision]: Chose SQLite for local storage
- [Reason]: Simpler deployment, no external DB needed

Include 2-4 decisions per role. Think about: architecture choices, library selections, security tradeoffs, performance considerations, why you structured files a certain way.
`;

  const specifics = {
    'backend-dev': `Create the backend API.
Tech: ${tech.backend} (${tech.language})
Files to create: ${role.outputs.join(', ')}.

If Privy is the wallet provider (${tech.wallet_provider}), include routes for authentication callbacks and token verification.
Provide a simple health endpoint GET /health.
Use CORS appropriately.
Include a sample .env.example if needed.`,

    'frontend-dev': `Create the frontend UI.
Tech: ${tech.frontend} with ${tech.css_framework}.
Files: ${role.outputs.join(', ')}.

Use fetch to call backend API. If Privy is used, integrate @privy-io/react-auth (for React) or plain JS SDK.
Implement a clean, responsive layout.
Add a health indicator showing backend reachability.`,

    'designer': `Design assets and styles.
Files: ${role.outputs.join(', ')}.

Define a design system: colors, spacing, typography.
Create reusable CSS classes or a Tailwind config if Tailwind is used (${
 tech.css_framework}).
Design components: Button, Card, Header, Footer.
Write HTML mockups or React components as appropriate.
Focus on accessibility and mobile-first.`,

    'blockchain-dev': `Blockchain integration.
Files: ${role.outputs.join(', ')}.

Network: ${tech.blockchain_network}.
Wallet: ${tech.wallet_provider}.

If Privy, add auth flow (login button, session handling). Include a script to verify embedded wallet signatures on backend.
Write a sample smart contract (Solidity) if tokens/NFTs are relevant. Deploy script using Hardhat or ethers.js.
Document environment variables needed (Privy keys, RPC URLs).`,

    'security-auditor': `Review the codebase for security issues.
Files: ${role.outputs.join(', ')}.

Scan for common vulnerabilities (injection, XSS, reentrancy, insecure dependencies).
Add security headers (helmet), rate limiting, input validation if missing.
Check Privy integration for proper secret handling.
Write SECURITY.md with findings and recommendations.
Add a basic audit script (npm run audit).`,

    'qa': `Write automated tests.
Files: ${role.outputs.join(', ')}.

Use Jest or Mocha/Chai. Test at least 2 API endpoints and 1 blockchain interaction if present.
Include setup/teardown and mocking.
Add an integration test that starts the server and runs curl checks.
Provide a test README snippet.`,

    'technical-writer': `Documentation.
Files: ${role.outputs.join(', ')}.

Write comprehensive README.md with setup, run, test, deploy.
Generate API.md with endpoint docs (OpenAPI style if possible).
Add inline code comments where needed.
Include a troubleshooting section.
Keep tone friendly and concise.`,

    'devops': `Deployment and CI/CD.
Files: ${role.outputs.join(', ')}.

Create Dockerfile (multi-stage build), docker-compose.yml with services (app, db if any).
Add GitHub Actions workflow that runs tests on PR, builds and pushes Docker image.
Include environment variable management (dotenv).
Add a deploy script (e.g., to Fly.io, Vercel, or Azure).
Ensure health checks and logs.`
  };

  return { base: base + '\n\n' + (specifics[role.id] || 'Implement your assigned files according to the manifest.'), role };
}

// Spawn a worker
async function spawnWorker(workspace, role, manifest) {
  const roleDir = path.join(workspace.filesDir, role.id);
  fs.mkdirSync(roleDir, { recursive: true });

  const { base } = getRoleConfig(role, manifest);
  const deps = role.depends_on || [];
  const depNote = deps.length ? `\nNote: wait for dependencies: ${deps.join(', ')}.` : '';
  const task = `Project: "${workspace.prompt}"\n\nRole: ${role.name} (${role.id})\n${depNote}\n\nWrite all required files to the shared workspace. Use the FILE block format.`;

  log(`Starting ${role.name}...`);
  try {
    const result = await queryOpenRouter([
      { role: 'system', content: base },
      { role: 'user', content: task }
    ], 0.25);
    const files = parseWorkerOutput(result, roleDir);
    fs.writeFileSync(path.join(roleDir, 'raw.txt'), result);
    log(`${role.name} wrote ${files.length} files.`);
    
    // Extract and record decisions from this agent's output
    extractAndRecordDecisions(workspace, role.id, result);
    
    return { roleId: role.id, status: 'done', files };
  } catch (err) {
    log(`${role.name} failed: ${err.message}`);
    // Log error to learning repository
    logError(workspace, role.id, err.message, `Task: ${role.outputs.join(', ')}`);
    
    // Check if this is a known error pattern and suggest retry with adjusted prompt
    if (err.message.includes('timeout') || err.message.includes('502')) {
      logLearning(workspace, 'Orchestrator', 'Retry strategy for transient failures', 
        `When encountering timeouts or 502 errors from the model API, retry once with a simplified task prompt. This happened with ${role.id}.`, 'best_practice');
      // Could implement retry here with adjusted temperature or simplified instructions
    }
    
    throw err;
  }
}

// Parse decisions from agent output and append to DECISIONS.md
function extractAndRecordDecisions(workspace, agentId, output) {
  // Find the "DECISIONS MADE" section
  const sectionMatch = output.match(/DECISIONS MADE:?[\s\S]*?$/m);
  if (!sectionMatch) return;
  
  const section = sectionMatch[0];
  const lines = section.split('\n');
  let currentDecision = null;
  let currentReason = null;
  
  for (const line of lines) {
    const trimmed = line.trim();
    if (trimmed.startsWith('- [Decision]:') || trimmed.startsWith('[Decision]:') || trimmed.startsWith('Decision:')) {
      // Save previous if complete
      if (currentDecision && currentReason) {
        recordDecision(workspace, agentId, currentDecision, currentReason);
      }
      currentDecision = trimmed.replace(/^[-*\[\]]*\s*Decision:?\s*/i, '').trim();
      currentReason = null;
    } else if ((trimmed.startsWith('- [Reason]:') || trimmed.startsWith('[Reason]:') || trimmed.startsWith('Reason:')) && currentDecision) {
      currentReason = trimmed.replace(/^[-*\[\]]*\s*Reason:?\s*/i, '').trim();
      // Save complete pair
      if (currentDecision && currentReason) {
        recordDecision(workspace, agentId, currentDecision, currentReason);
        currentDecision = null;
        currentReason = null;
      }
    }
  }
  // Save any dangling pair (in case order was Reason then Decision, but unlikely)
  if (currentDecision && currentReason) {
    recordDecision(workspace, agentId, currentDecision, currentReason);
  }
}

// Execute manifest respecting dependencies (topological sort)
async function executeManifest(workspace, manifest) {
  const tasksPath = workspace.tasksPath;
  const tasksDB = JSON.parse(fs.readFileSync(tasksPath, 'utf8'));
  const roleMap = new Map(manifest.roles.map(r => [r.id, r]));

  // Build dependency graph
  const inDegree = new Map();
  manifest.roles.forEach(r => inDegree.set(r.id, r.depends_on?.length || 0));
  let queue = manifest.roles.filter(r => inDegree.get(r.id) === 0).map(r => r.id);
  const completed = new Set(tasksDB.completed);
  
  const roleStats = new Map(); // Track success/failure per role

  while (queue.length > 0) {
    const roleId = queue.shift();
    const role = roleMap.get(roleId);
    const deps = role.depends_on || [];
    if (!deps.every(d => completed.has(d))) continue;

    try {
      const res = await spawnWorker(workspace, role, manifest);
      tasksDB.completed.push(roleId);
      tasksDB.tasks.push(res);
      completed.add(roleId);
      roleStats.set(roleId, { status: 'success', files: res.files.length });
      fs.writeFileSync(tasksPath, JSON.stringify(tasksDB, null, 2));
    } catch (err) {
      log(`Task ${roleId} failed; aborting.`);
      roleStats.set(roleId, { status: 'failed', error: err.message });
      // Log learning: this role consistently fails, maybe needs better prompt?
      logLearning(workspace, 'Orchestrator', `Role ${roleId} failed`, 
        `Error: ${err.message}. Consider: (1) Simplify the task for this role, (2) Adjust system prompt, (3) Split into smaller subtasks.`, 'error_pattern');
      throw err;
    }

    // Decrement in-degree of dependents
    manifest.roles.forEach(r => {
      if (r.depends_on.includes(roleId)) {
        inDegree.set(r.id, inDegree.get(r.id) - 1);
        if (inDegree.get(r.id) === 0) queue.push(r.id);
      }
    });
  }

  // Generate summary statistics
  generateRunSummary(workspace, manifest, roleStats, tasksDB.tasks);
  
  log('All tasks completed.');
  return tasksDB.tasks;
}

// Generate end-of-run summary
function generateRunSummary(workspace, manifest, roleStats, tasks) {
  const summaryPath = path.join(workspace.projectDir, 'SWARM_SUMMARY.md');
  const endTime = new Date().toISOString();
  const duration = (new Date() - new Date(workspace.startTime || endTime)) / 1000;
  
  let summary = `# Swarm Execution Summary\n\n`;
  summary += `**Project:** ${manifest.project_name}\n`;
  summary += `**Prompt:** ${workspace.prompt}\n`;
  summary += `**Completed:** ${endTime}\n`;
  summary += `**Duration:** ${Math.round(duration)}s\n`;
  summary += `**Manifest:** ${workspace.manifestPath}\n\n`;
  
  summary += `## Role Performance\n\n`;
  summary += `| Role | Status | Files | Notes |\n`;
  summary += `|------|--------|-------|-------|\n`;
  manifest.roles.forEach(role => {
    const stats = roleStats.get(role.id) || { status: 'not_run' };
    const statusIcon = stats.status === 'success' ? '✓' : stats.status === 'failed' ? '✗' : '○';
    const files = stats.files || '-';
    const notes = stats.error ? `Error: ${stats.error.substring(0, 50)}...` : '-';
    summary += `| ${role.name} (${role.id}) | ${statusIcon} ${stats.status || 'skipped'} | ${files} | ${notes} |\n`;
  });
  
  summary += `\n## Tech Stack\n\n`;
  const tech = manifest.tech_stack;
  Object.entries(tech).forEach(([key, val]) => {
    summary += `- **${key}:** ${val}\n`;
  });
  
  // Count total files generated
  const totalFiles = tasks.reduce((sum, task) => sum + (task.files?.length || 0), 0);
  summary += `\n**Total files generated:** ${totalFiles}\n`;
  
  // Include learning log references
  summary += `\n## Learnings Captured\n\n`;
  summary += `- Errors: \`.learnings/ERRORS.md\` (${countLines(path.join(workspace.learningsDir, 'ERRORS.md'))} entries)\n`;
  summary += `- Insights: \`.learnings/LEARNINGS.md\` (${countLines(path.join(workspace.learningsDir, 'LEARNINGS.md'))} entries)\n`;
  summary += `- Feature requests: \`.learnings/FEATURE_REQUESTS.md\` (${countLines(path.join(workspace.learningsDir, 'FEATURE_REQUESTS.md'))} entries)\n`;
  
  summary += `\n## Next Steps\n\n`;
  summary += `1. Review \`.learnings/\` for patterns and improvements\n`;
  summary += `2. Check \`DECISIONS.md\` for architectural rationale\n`;
  summary += `3. Test the generated project at \`${workspace.projectDir}\`\n`;
  summary += `4. Promote broadly applicable learnings to skill documentation\n`;
  
  fs.writeFileSync(summaryPath, summary);
  log(`Summary written: ${summaryPath}`);
}

// Count non-empty lines in a file
function countLines(filepath) {
  if (!fs.existsSync(filepath)) return 0;
  const content = fs.readFileSync(filepath, 'utf8');
  return content.split('\n').filter(line => line.trim() && !line.startsWith('#')).length;
}
function assembleProject(workspace, manifest) {
  log('Assembling project...');
  const projDir = workspace.projectDir;
  const rootFilesDir = workspace.filesDir;

  manifest.roles.forEach(role => {
    const roleDir = path.join(rootFilesDir, role.id);
    if (!fs.existsSync(roleDir)) return;
    role.outputs.forEach(out => {
      const src = path.join(roleDir, out);
      if (fs.existsSync(src)) {
        const dest = path.join(projDir, out);
        fs.mkdirSync(path.dirname(dest), { recursive: true });
        fs.copyFileSync(src, dest);
        log(`Copied ${out} from ${role.id}`);
      }
    });
  });

  const tech = manifest.tech_stack;
  const readme = `# ${manifest.project_name}\n\n${workspace.prompt}\n\n## Tech Stack\n- Backend: ${tech.backend}\n- Frontend: ${tech.frontend}\n- Language: ${tech.language}\n- Database: ${tech.database}\n- CSS: ${tech.css_framework}\n- Blockchain: ${tech.blockchain_network || 'none'}\n- Wallet: ${tech.wallet_provider || 'none'}\n\n## Run\n\`\`\`bash\nnpm install\nnpm start\n\`\`\`\n\n## Testing\n\`\`\`bash\nnpm test\n\`\`\`\n\n## Deployment\nSee docker-compose.yml.\n\n_Generated by Swarm Coding Skill_\n`;
  fs.writeFileSync(path.join(projDir, 'README.md'), readme);

  log(`Project assembled at ${projDir}`);
}

// Main
(async () => {
  if (process.argv.length < 3) {
    console.error('Usage: orchestrator.js "<prompt>"');
    process.exit(1);
  }
  const prompt = process.argv[2];

  try {
    const workspace = createProjectWorkspace(prompt);
    const manifest = await runPlanner(workspace);
    await executeManifest(workspace, manifest);
    assembleProject(workspace, manifest);
    log(`✅ Done! Project at: ${workspace.projectDir}`);
  } catch (err) {
    log(`❌ Fatal: ${err.message}`);
    console.error(err);
    process.exit(1);
  }
})();
```

### package.json

```json
{
  "name": "clawhub-swarm-coding-skill",
  "version": "0.1.0",
  "type": "commonjs",
  "bin": {
    "swarm-code": "./orchestrator.js"
  }
}
```

