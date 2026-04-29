---
name: oh-my-opencode
description: Multi-agent orchestration plugin for OpenCode. Use when the user wants to install, configure, or operate oh-my-opencode — including agent delegation, ultrawork mode, Prometheus planning, background tasks, category-based task routing, model resolution, tmux integration, or any oh-my-opencode feature. Covers installation, configuration, all agents (Sisyphus, Oracle, Librarian, Explore, Atlas, Prometheus, Metis, Momus), all categories, slash commands, hooks, skills, MCPs, and troubleshooting.
metadata:
  clawdbot:
    emoji: "🏔️"
    homepage: "https://github.com/code-yeongyu/oh-my-opencode"
    requires:
      bins: ["opencode"]
---

# Oh My OpenCode

Multi-agent orchestration plugin that transforms OpenCode into a full agent harness with specialized agents, background task execution, category-based model routing, and autonomous work modes.

**Package**: `oh-my-opencode` (install via `bunx oh-my-opencode install`)
**Repository**: https://github.com/code-yeongyu/oh-my-opencode
**Schema**: https://raw.githubusercontent.com/code-yeongyu/oh-my-opencode/master/assets/oh-my-opencode.schema.json

---

## Prerequisites

1. **OpenCode** installed and configured (`opencode --version` should be 1.0.150+)
   ```bash
   curl -fsSL https://opencode.ai/install | bash
   # or: npm install -g opencode-ai
   # or: bun install -g opencode-ai
   ```
2. At least one LLM provider authenticated (`opencode auth login`)
3. **Strongly recommended**: Anthropic Claude Pro/Max subscription (Sisyphus uses Claude Opus 4.5)

---

## Installation

Run the interactive installer:

```bash
bunx oh-my-opencode install
```

Non-interactive mode with provider flags:

```bash
bunx oh-my-opencode install --no-tui \
  --claude=<yes|no|max20> \
  --openai=<yes|no> \
  --gemini=<yes|no> \
  --copilot=<yes|no> \
  --opencode-zen=<yes|no> \
  --zai-coding-plan=<yes|no>
```

Verify:

```bash
opencode --version
cat ~/.config/opencode/opencode.json  # should contain "oh-my-opencode" in plugin array
```

---

## Two Workflow Modes

### Mode 1: Ultrawork (Quick Autonomous Work)

Include `ultrawork` or `ulw` in your prompt. That's it.

```
ulw add authentication to my Next.js app
```

The agent will automatically:
1. Explore your codebase to understand existing patterns
2. Research best practices via specialized background agents
3. Implement the feature following your conventions
4. Verify with diagnostics and tests
5. Keep working until 100% complete

### Mode 2: Prometheus (Precise Planned Work)

For complex or critical tasks:

1. **Press Tab** → switches to Prometheus (Planner) mode
2. **Describe your work** → Prometheus interviews you, asking clarifying questions while researching your codebase
3. **Confirm the plan** → review generated plan in `.sisyphus/plans/*.md`
4. **Run `/start-work`** → Atlas orchestrator takes over:
   - Distributes tasks to specialized sub-agents
   - Verifies each task completion independently
   - Accumulates learnings across tasks
   - Tracks progress across sessions (resume anytime)

**Critical rule**: Do NOT use Atlas without `/start-work`. Prometheus and Atlas are a pair — always use them together.

---

## Agents

All agents are enabled by default. Each has a default model and provider priority fallback chain.

| Agent | Role | Default Model | Provider Priority Chain |
|-------|------|---------------|------------------------|
| **Sisyphus** | Primary orchestrator | `claude-opus-4-5` | anthropic → kimi-for-coding → zai-coding-plan → openai → google |
| **Sisyphus-Junior** | Focused task executor (used by `delegate_task` with categories) | Determined by category | Per-category chain |
| **Hephaestus** | Autonomous deep worker — goal-oriented, explores before acting | `gpt-5.2-codex` (medium) | openai → github-copilot → opencode (requires gpt-5.2-codex) |
| **Oracle** | Architecture, debugging, high-IQ reasoning (read-only) | `gpt-5.2` | openai → google → anthropic |
| **Librarian** | Official docs, OSS search, remote codebase analysis | `glm-4.7` | zai-coding-plan → opencode → anthropic |
| **Explore** | Fast codebase grep (contextual search) | `claude-haiku-4-5` | anthropic → github-copilot → opencode |
| **Multimodal Looker** | Image/PDF/diagram analysis | `gemini-3-flash` | google → openai → zai-coding-plan → kimi-for-coding → anthropic → opencode |
| **Prometheus** | Work planner (interview-based plan generation) | `claude-opus-4-5` | anthropic → kimi-for-coding → openai → google |
| **Metis** | Pre-planning consultant (ambiguity/failure-point analysis) | `claude-opus-4-5` | anthropic → kimi-for-coding → openai → google |
| **Momus** | Plan reviewer (clarity, verifiability, completeness) | `gpt-5.2` | openai → anthropic → google |
| **Atlas** | Plan orchestrator (executes Prometheus plans via `/start-work`) | `k2p5` / `claude-sonnet-4-5` | kimi-for-coding → opencode → anthropic → openai → google |
| **OpenCode-Builder** | Default build agent (disabled by default when Sisyphus is active) | System default | System default |

### Agent Invocation

Agents are invoked via `delegate_task()` or the `--agent` CLI flag — NOT with `@` prefix.

```javascript
// Invoke a specific agent
delegate_task(subagent_type="oracle", prompt="Review this architecture...")

// Invoke via category (routes to Sisyphus-Junior with category model)
delegate_task(category="visual-engineering", load_skills=["frontend-ui-ux"], prompt="...")

// Background execution (non-blocking)
delegate_task(subagent_type="explore", run_in_background=true, prompt="Find auth patterns...")
```

CLI:

```bash
opencode --agent oracle
opencode run --agent librarian "Explain how auth works in this codebase"
```

### When to Use Which Agent

| Situation | Agent |
|-----------|-------|
| General coding tasks | Sisyphus (default) |
| Autonomous goal-oriented deep work | Hephaestus (requires gpt-5.2-codex) |
| Architecture decisions, debugging after 2+ failures | Oracle |
| Looking up library docs, finding OSS examples | Librarian |
| Finding code patterns in your codebase | Explore |
| Analyzing images, PDFs, diagrams | Multimodal Looker |
| Complex multi-day projects needing a plan | Prometheus + Atlas (via Tab → `/start-work`) |
| Pre-planning scope analysis | Metis |
| Reviewing a generated plan for gaps | Momus |
| Quick single-file changes | delegate_task with `quick` category |

---

## Categories

Categories route tasks to Sisyphus-Junior with domain-optimized models via `delegate_task()`.

| Category | Default Model | Variant | Provider Priority Chain | Best For |
|----------|---------------|---------|------------------------|----------|
| `visual-engineering` | `gemini-3-pro` | — | google → anthropic → zai-coding-plan | Frontend, UI/UX, design, styling, animation |
| `ultrabrain` | `gpt-5.2-codex` | `xhigh` | openai → google → anthropic | Deep logical reasoning, complex architecture |
| `deep` | `gpt-5.2-codex` | `medium` | openai → anthropic → google | Goal-oriented autonomous problem-solving (Hephaestus-style) |
| `artistry` | `gemini-3-pro` | `max` | google → anthropic → openai | Creative/novel approaches, unconventional solutions |
| `quick` | `claude-haiku-4-5` | — | anthropic → google → opencode | Trivial tasks, single file changes, typo fixes |
| `unspecified-low` | `claude-sonnet-4-5` | — | anthropic → openai → google | General tasks, low effort |
| `unspecified-high` | `claude-opus-4-5` | `max` | anthropic → openai → google | General tasks, high effort |
| `writing` | `gemini-3-flash` | — | google → anthropic → zai-coding-plan → openai | Documentation, prose, technical writing |

### Category Usage

```javascript
delegate_task(category="visual-engineering", load_skills=["frontend-ui-ux"], prompt="Create a dashboard component")
delegate_task(category="ultrabrain", load_skills=[], prompt="Design the payment processing flow")
delegate_task(category="quick", load_skills=["git-master"], prompt="Fix the typo in README.md")
delegate_task(category="deep", load_skills=[], prompt="Investigate and fix the memory leak in the worker pool")
```

### Critical: Model Resolution Priority

Categories do NOT use their built-in defaults unless configured. Resolution order:

1. **User-configured model** (in `oh-my-opencode.json`) — highest priority
2. **Category's built-in default** (if category is in config)
3. **System default model** (from `opencode.json`) — fallback

To use optimal models, add categories to your config. See [references/configuration.md](references/configuration.md).

---

## Built-in Skills

| Skill | Purpose | Usage |
|-------|---------|-------|
| `playwright` | Browser automation via Playwright MCP (default browser engine) | `load_skills=["playwright"]` |
| `agent-browser` | Vercel's agent-browser CLI with session management | Switch via `browser_automation_engine` config |
| `git-master` | Git expert: atomic commits, rebase/squash, history search | `load_skills=["git-master"]` |
| `frontend-ui-ux` | Designer-turned-developer for stunning UI/UX | `load_skills=["frontend-ui-ux"]` |

Skills are injected into subagents via `delegate_task(load_skills=[...])`.

---

## Slash Commands

| Command | Description |
|---------|-------------|
| `/init-deep` | Initialize hierarchical AGENTS.md knowledge base |
| `/start-work` | Execute a Prometheus plan with Atlas orchestrator |
| `/ralph-loop` | Start self-referential development loop until completion |
| `/ulw-loop` | Start ultrawork loop — continues until completion |
| `/cancel-ralph` | Cancel active Ralph Loop |
| `/refactor` | Intelligent refactoring with LSP, AST-grep, architecture analysis, TDD |
| `/stop-continuation` | Stop all continuation mechanisms (ralph loop, todo continuation, boulder) |

---

## Process Management

### Background Agents

Fire multiple agents in parallel for exploration and research:

```javascript
// Launch background agents (non-blocking)
delegate_task(subagent_type="explore", run_in_background=true, prompt="Find auth patterns in codebase")
delegate_task(subagent_type="librarian", run_in_background=true, prompt="Find JWT best practices")

// Collect results when needed
background_output(task_id="bg_abc123")

// Cancel all background tasks before final answer
background_cancel(all=true)
```

### Concurrency Configuration

```json
{
  "background_task": {
    "defaultConcurrency": 5,
    "staleTimeoutMs": 180000,
    "providerConcurrency": { "anthropic": 3, "google": 10 },
    "modelConcurrency": { "anthropic/claude-opus-4-5": 2 }
  }
}
```

Priority: `modelConcurrency` > `providerConcurrency` > `defaultConcurrency`

### Tmux Integration

Run background agents in separate tmux panes for visual multi-agent execution:

```json
{
  "tmux": {
    "enabled": true,
    "layout": "main-vertical",
    "main_pane_size": 60
  }
}
```

Requires running OpenCode in server mode inside a tmux session:

```bash
tmux new -s dev
opencode --port 4096
```

Layout options: `main-vertical` (default), `main-horizontal`, `tiled`, `even-horizontal`, `even-vertical`

---

## Parallel Execution Patterns

### Pattern 1: Explore + Librarian (Research Phase)

```javascript
// Internal codebase search
delegate_task(subagent_type="explore", run_in_background=true, prompt="Find how auth middleware is implemented")
delegate_task(subagent_type="explore", run_in_background=true, prompt="Find error handling patterns in the API layer")

// External documentation search
delegate_task(subagent_type="librarian", run_in_background=true, prompt="Find official JWT documentation and security recommendations")

// Continue working immediately — collect results when needed
```

### Pattern 2: Category-Based Delegation (Implementation Phase)

```javascript
// Frontend work → visual-engineering category
delegate_task(category="visual-engineering", load_skills=["frontend-ui-ux"], prompt="Build the settings page")

// Quick fix → quick category
delegate_task(category="quick", load_skills=["git-master"], prompt="Create atomic commit for auth changes")

// Hard problem → ultrabrain category
delegate_task(category="ultrabrain", load_skills=[], prompt="Design the caching invalidation strategy")
```

### Pattern 3: Session Continuity

```javascript
// First delegation returns a session_id
result = delegate_task(category="quick", load_skills=["git-master"], prompt="Fix the type error")
// session_id: "ses_abc123"

// Follow-up uses session_id to preserve full context
delegate_task(session_id="ses_abc123", prompt="Also fix the related test file")
```

---

## CLI Reference

### Core Commands

```bash
opencode                           # Start TUI
opencode --port 4096               # Start TUI with server mode (for tmux integration)
opencode -c                        # Continue last session
opencode -s <session-id>           # Continue specific session
opencode --agent <agent-name>      # Start with specific agent
opencode -m provider/model         # Start with specific model
```

### Non-Interactive Mode

```bash
opencode run "Explain closures in JavaScript"
opencode run --agent oracle "Review this architecture"
opencode run -m openai/gpt-5.2 "Complex reasoning task"
opencode run --format json "Query"    # Raw JSON output
```

### Auth & Provider Management

```bash
opencode auth login                # Add/configure a provider
opencode auth list                 # List authenticated providers
opencode auth logout               # Remove a provider
opencode models                    # List all available models
opencode models anthropic          # List models for specific provider
opencode models --refresh          # Refresh models cache
```

### Session Management

```bash
opencode session list              # List all sessions
opencode session list -n 10        # Last 10 sessions
opencode export <session-id>       # Export session as JSON
opencode import session.json       # Import session
opencode stats                     # Token usage and cost statistics
opencode stats --days 7            # Stats for last 7 days
```

### Plugin & MCP Management

```bash
bunx oh-my-opencode install        # Install/configure oh-my-opencode
bunx oh-my-opencode doctor         # Diagnose configuration issues
opencode mcp list                  # List configured MCP servers
opencode mcp add                   # Add an MCP server
```

### Server Mode

```bash
opencode serve --port 4096         # Headless server
opencode web --port 4096           # Server with web UI
opencode attach http://localhost:4096  # Attach TUI to running server
```

---

## Built-in MCPs

Oh My OpenCode includes these MCP servers out of the box:

| MCP | Tool | Purpose |
|-----|------|---------|
| **Exa** | `web_search_exa` | Web search with clean LLM-ready content |
| **Context7** | `resolve-library-id`, `query-docs` | Official library/framework documentation lookup |
| **Grep.app** | `searchGitHub` | Search real-world code examples from public GitHub repos |

---

## Hooks

All hooks are enabled by default. Disable specific hooks via `disabled_hooks` config:

| Hook | Purpose |
|------|---------|
| `todo-continuation-enforcer` | Forces agent to continue if it quits halfway |
| `context-window-monitor` | Monitors and manages context window usage |
| `session-recovery` | Recovers sessions after crashes |
| `session-notification` | Notifies on session events |
| `comment-checker` | Prevents AI from adding excessive code comments |
| `grep-output-truncator` | Truncates large grep outputs |
| `tool-output-truncator` | Truncates large tool outputs |
| `directory-agents-injector` | Injects AGENTS.md from subdirectories (auto-disabled on OpenCode 1.1.37+) |
| `directory-readme-injector` | Injects README.md context |
| `empty-task-response-detector` | Detects and handles empty task responses |
| `think-mode` | Extended thinking mode control |
| `anthropic-context-window-limit-recovery` | Recovers from Anthropic context limits |
| `rules-injector` | Injects project rules |
| `background-notification` | Notifies when background tasks complete |
| `auto-update-checker` | Checks for oh-my-opencode updates |
| `startup-toast` | Shows startup notification (sub-feature of auto-update-checker) |
| `keyword-detector` | Detects keywords like `ultrawork`/`ulw` to trigger modes |
| `agent-usage-reminder` | Reminds to use specialized agents |
| `non-interactive-env` | Handles non-interactive environments |
| `interactive-bash-session` | Manages interactive bash/tmux sessions |
| `compaction-context-injector` | Injects context during compaction |
| `thinking-block-validator` | Validates thinking blocks |
| `claude-code-hooks` | Claude Code compatibility hooks |
| `ralph-loop` | Ralph Loop continuation mechanism |
| `preemptive-compaction` | Triggers compaction before context overflow |
| `auto-slash-command` | Auto-triggers slash commands |
| `sisyphus-junior-notepad` | Notepad for Sisyphus-Junior subagents |
| `edit-error-recovery` | Recovers from edit errors |
| `delegate-task-retry` | Retries failed task delegations |
| `prometheus-md-only` | Enforces Prometheus markdown-only output |
| `start-work` | Handles /start-work command |
| `atlas` | Atlas orchestrator hook |

---

## Best Practices

### Do

- **Use `ulw` for quick autonomous tasks** — just include the keyword in your prompt
- **Use Prometheus + `/start-work` for complex projects** — interview-based planning leads to better outcomes
- **Configure categories for your providers** — ensures optimal model selection instead of falling back to system default
- **Fire explore/librarian agents in parallel** — always use `run_in_background=true`
- **Use session continuity** — pass `session_id` for follow-up interactions with the same subagent
- **Let the agent delegate** — Sisyphus is an orchestrator, not a solo implementer
- **Run `bunx oh-my-opencode doctor`** to diagnose issues

### Don't

- **Don't use Atlas without `/start-work`** — Atlas requires a Prometheus plan
- **Don't manually specify models for every agent** — the fallback chain handles this
- **Don't disable `todo-continuation-enforcer`** — it's what keeps the agent completing work
- **Don't use Claude Haiku for Sisyphus** — Opus 4.5 is strongly recommended
- **Don't run explore/librarian synchronously** — always background them

### When to Use This Skill

- Installing or configuring oh-my-opencode
- Understanding agent roles and delegation patterns
- Troubleshooting model resolution or provider issues
- Setting up tmux integration for visual multi-agent execution
- Configuring categories for cost optimization
- Understanding the ultrawork vs Prometheus workflow choice

### When NOT to Use This Skill

- General OpenCode usage unrelated to oh-my-opencode plugin features
- Provider authentication issues (use `opencode auth` directly)
- OpenCode core configuration (use OpenCode docs at https://opencode.ai/docs/)

---

## Rules for the Agent

1. **Package name is `oh-my-opencode`** — NOT `@anthropics/opencode` or any other name
2. **Use `bunx` (officially recommended)** — not `npx` for oh-my-opencode CLI commands
3. **Agent invocation uses `--agent` flag or `delegate_task()`** — NOT `@agent` prefix
4. **Never change model settings or disable features** unless the user explicitly requests it
5. **Sisyphus strongly recommends Opus 4.5** — using other models degrades the experience significantly
6. **Categories do NOT use built-in defaults unless configured** — always verify with `bunx oh-my-opencode doctor --verbose`
7. **Prometheus and Atlas are always paired** — never use Atlas without a Prometheus plan
8. **Background agents should always use `run_in_background=true`** — never block on exploration
9. **Session IDs should be preserved and reused** — saves 70%+ tokens on follow-ups
10. **When using Ollama, set `stream: false`** — required to avoid JSON parse errors

---

## Auto-Notify on Completion

Background tasks automatically notify when complete via the `background-notification` hook. No polling needed — the system pushes completion events. Use `background_output(task_id="...")` only when you need to read the result.

---

## Reference Documents

- [Configuration Reference](references/configuration.md) — Complete config with all agents, categories, provider chains, hooks, and options
- [Troubleshooting Guide](references/troubleshooting.md) — Common issues and solutions

## [Additional Markdown]

### references/configuration.md

# Oh My OpenCode — Configuration Reference

Complete configuration reference for oh-my-opencode. All settings go in `oh-my-opencode.json` (or `.jsonc`).

## Config File Locations

Priority order (higher overrides lower):

1. `.opencode/oh-my-opencode.json` (project-level)
2. `~/.config/opencode/oh-my-opencode.json` (user-level)

When both `.jsonc` and `.json` exist, `.jsonc` takes priority.

### JSONC Support

The config file supports JSONC (JSON with Comments):
- Line comments: `// comment`
- Block comments: `/* comment */`
- Trailing commas: `{ "key": "value", }`

### Schema Autocomplete

```json
{
  "$schema": "https://raw.githubusercontent.com/code-yeongyu/oh-my-opencode/master/assets/oh-my-opencode.schema.json"
}
```

---

## Agents

Override built-in agent settings. Each agent supports:

`model`, `variant`, `temperature`, `top_p`, `prompt`, `prompt_append`, `tools`, `disable`, `description`, `mode`, `color`, `permission`, `category`, `skills`, `maxTokens`, `thinking`, `reasoningEffort`, `textVerbosity`, `providerOptions`

### Agent Defaults and Provider Chains

| Agent | Default Model (no prefix) | Provider Priority Chain | Purpose |
|-------|---------------------------|------------------------|---------|
| **Sisyphus** | `claude-opus-4-5` | anthropic → kimi-for-coding → zai-coding-plan → openai → google | Primary orchestrator |
| **Sisyphus-Junior** | Per category | Per category | Focused task executor |
| **Hephaestus** | `gpt-5.2-codex` (medium) | openai → github-copilot → opencode | Autonomous deep worker (requires gpt-5.2-codex) |
| **Oracle** | `gpt-5.2` | openai → google → anthropic | Architecture, debugging |
| **Librarian** | `glm-4.7` | zai-coding-plan → opencode → anthropic | Docs/OSS search |
| **Explore** | `claude-haiku-4-5` | anthropic → github-copilot → opencode | Codebase grep |
| **Multimodal Looker** | `gemini-3-flash` | google → openai → zai-coding-plan → kimi-for-coding → anthropic → opencode | Media analysis |
| **Prometheus (Planner)** | `claude-opus-4-5` | anthropic → kimi-for-coding → openai → google | Work planning |
| **Metis (Plan Consultant)** | `claude-opus-4-5` | anthropic → kimi-for-coding → openai → google | Pre-planning analysis |
| **Momus (Plan Reviewer)** | `gpt-5.2` | openai → anthropic → google | Plan review |
| **Atlas** | `k2p5` / `claude-sonnet-4-5` | kimi-for-coding → opencode → anthropic → openai → google | Plan orchestration |
| **OpenCode-Builder** | System default | System default | Default build agent (disabled by default) |

### Agent Configuration Example

```jsonc
{
  "agents": {
    "oracle": {
      "model": "openai/gpt-5.2",
      "temperature": 0.3
    },
    "explore": {
      "model": "anthropic/claude-haiku-4-5"
    },
    "librarian": {
      "model": "zai-coding-plan/glm-4.7",
      "prompt_append": "Always use the elisp-dev-mcp for Emacs Lisp documentation lookups."
    },
    "multimodal-looker": {
      "disable": true  // Disable an agent entirely
    }
  }
}
```

### Configuring Sisyphus and Builder Names

Use the exact names as config keys:

```jsonc
{
  "agents": {
    "Sisyphus": { "model": "anthropic/claude-opus-4-5" },
    "OpenCode-Builder": { "model": "anthropic/claude-opus-4" },
    "Prometheus (Planner)": { "model": "openai/gpt-5.2" },
    "Metis (Plan Consultant)": { "model": "anthropic/claude-sonnet-4-5" }
  }
}
```

### Thinking Options (Anthropic Models)

```json
{
  "agents": {
    "oracle": {
      "thinking": {
        "type": "enabled",
        "budgetTokens": 200000
      }
    }
  }
}
```

| Option | Type | Description |
|--------|------|-------------|
| `type` | string | `enabled` or `disabled` |
| `budgetTokens` | number | Maximum budget tokens for extended thinking |

### Additional Agent Options

| Option | Type | Description |
|--------|------|-------------|
| `category` | string | Inherit model/settings from a category |
| `variant` | string | Model variant: `max`, `high`, `medium`, `low`, `xhigh` |
| `maxTokens` | number | Maximum tokens for response |
| `reasoningEffort` | string | OpenAI reasoning effort: `low`, `medium`, `high`, `xhigh` |
| `textVerbosity` | string | Text verbosity: `low`, `medium`, `high` |
| `providerOptions` | object | Provider-specific options passed to SDK |
| `prompt_append` | string | Extra instructions added to (not replacing) the default system prompt |

### Permission Options

Fine-grained control over what agents can do:

```json
{
  "agents": {
    "explore": {
      "permission": {
        "edit": "deny",
        "bash": "ask",
        "webfetch": "allow"
      }
    }
  }
}
```

| Permission | Description | Values |
|------------|-------------|--------|
| `edit` | File editing | `ask` / `allow` / `deny` |
| `bash` | Bash execution | `ask` / `allow` / `deny` or per-command: `{ "git": "allow", "rm": "deny" }` |
| `webfetch` | Web requests | `ask` / `allow` / `deny` |
| `doom_loop` | Infinite loop detection override | `ask` / `allow` / `deny` |
| `external_directory` | Access files outside project root | `ask` / `allow` / `deny` |

### Disabling Agents

```json
{
  "disabled_agents": ["oracle", "multimodal-looker"]
}
```

Available agents for disabling: `sisyphus`, `prometheus`, `oracle`, `librarian`, `explore`, `multimodal-looker`, `metis`, `momus`, `atlas`

---

## Categories

Categories enable domain-specific task delegation via `delegate_task`. Each category applies runtime presets to Sisyphus-Junior.

### Category Defaults and Provider Chains

| Category | Default Model (no prefix) | Variant | Provider Priority Chain |
|----------|---------------------------|---------|------------------------|
| `visual-engineering` | `gemini-3-pro` | — | google → anthropic → zai-coding-plan |
| `ultrabrain` | `gpt-5.2-codex` | `xhigh` | openai → google → anthropic |
| `deep` | `gpt-5.2-codex` | `medium` | openai → anthropic → google |
| `artistry` | `gemini-3-pro` | `max` | google → anthropic → openai |
| `quick` | `claude-haiku-4-5` | — | anthropic → google → opencode |
| `unspecified-low` | `claude-sonnet-4-5` | — | anthropic → openai → google |
| `unspecified-high` | `claude-opus-4-5` | `max` | anthropic → openai → google |
| `writing` | `gemini-3-flash` | — | google → anthropic → zai-coding-plan → openai |

### Recommended Category Configuration

To use optimal models per category, explicitly add them to your config:

```jsonc
{
  "categories": {
    "visual-engineering": { "model": "google/gemini-3-pro-preview" },
    "ultrabrain": { "model": "openai/gpt-5.2-codex", "variant": "xhigh" },
    "deep": { "model": "openai/gpt-5.2-codex" },
    "artistry": { "model": "google/gemini-3-pro-preview", "variant": "max" },
    "quick": { "model": "anthropic/claude-haiku-4-5" },
    "unspecified-low": { "model": "anthropic/claude-sonnet-4-5" },
    "unspecified-high": { "model": "anthropic/claude-opus-4-5", "variant": "max" },
    "writing": { "model": "google/gemini-3-flash-preview" }
  }
}
```

**Only configure categories for providers you have access to.** Unconfigured categories fall back to your system default model.

### Category Options

Each category supports:

| Option | Type | Description |
|--------|------|-------------|
| `model` | string | Override model for this category |
| `temperature` | number | Temperature (0-2) |
| `top_p` | number | Top-p sampling (0-1) |
| `maxTokens` | number | Maximum response tokens |
| `thinking` | object | Extended thinking config (Anthropic) |
| `reasoningEffort` | string | Reasoning effort (OpenAI) |
| `textVerbosity` | string | Text verbosity level |
| `tools` | object | Tool whitelist |
| `prompt_append` | string | Additional prompt instructions |
| `variant` | string | Model variant |
| `description` | string | Human-readable description |
| `is_unstable_agent` | boolean | Force background mode for monitoring (auto-enabled for Gemini) |

### Custom Categories

```json
{
  "categories": {
    "data-science": {
      "model": "anthropic/claude-sonnet-4-5",
      "temperature": 0.2,
      "prompt_append": "Focus on data analysis, ML pipelines, and statistical methods."
    }
  }
}
```

---

## Model Resolution System

3-step resolution to determine which model to use at runtime:

```
Step 1: USER OVERRIDE
  → User specified model in oh-my-opencode.json? Use exactly as specified.
  → No? Continue to Step 2.

Step 2: PROVIDER PRIORITY FALLBACK
  → For each provider in the agent/category's priority chain:
    Try: provider/default-model
    Found in available models? → Use it.
    Not found? → Try next provider.

Step 3: SYSTEM DEFAULT
  → Return systemDefaultModel (from opencode.json)
```

### Checking Resolution

```bash
bunx oh-my-opencode doctor --verbose
```

Shows each agent/category's model requirement, provider fallback chain, user overrides, and effective resolution path.

---

## Sisyphus Agent Configuration

```json
{
  "sisyphus_agent": {
    "disabled": false,
    "default_builder_enabled": false,
    "planner_enabled": true,
    "replace_plan": true
  }
}
```

| Option | Default | Description |
|--------|---------|-------------|
| `disabled` | `false` | Disable all Sisyphus orchestration, restore original build/plan |
| `default_builder_enabled` | `false` | Enable OpenCode-Builder alongside Sisyphus |
| `planner_enabled` | `true` | Enable Prometheus (Planner) with work-planner methodology |
| `replace_plan` | `true` | Demote default plan agent to subagent mode |

---

## Background Tasks

```json
{
  "background_task": {
    "defaultConcurrency": 5,
    "staleTimeoutMs": 180000,
    "providerConcurrency": {
      "anthropic": 3,
      "openai": 5,
      "google": 10
    },
    "modelConcurrency": {
      "anthropic/claude-opus-4-5": 2,
      "google/gemini-3-flash": 10
    }
  }
}
```

| Option | Default | Description |
|--------|---------|-------------|
| `defaultConcurrency` | — | Default max concurrent background tasks |
| `staleTimeoutMs` | `180000` | Interrupt tasks with no activity for this duration (min: 60000ms) |
| `providerConcurrency` | — | Per-provider concurrency limits |
| `modelConcurrency` | — | Per-model concurrency limits (overrides provider limits) |

---

## Browser Automation

```json
{
  "browser_automation_engine": {
    "provider": "playwright"
  }
}
```

| Provider | Interface | Installation |
|----------|-----------|-------------|
| `playwright` (default) | MCP tools | Auto-installed via npx |
| `agent-browser` | Bash CLI | Requires `bun add -g agent-browser && agent-browser install` |

---

## Skills Configuration

```jsonc
{
  "skills": {
    "sources": [
      { "path": "./custom-skills", "recursive": true },
      "https://example.com/skill.yaml"
    ],
    "enable": ["my-custom-skill"],
    "disable": ["other-skill"],
    "my-skill": {
      "description": "Custom skill description",
      "template": "Custom prompt template",
      "from": "source-file.ts",
      "model": "custom/model",
      "agent": "custom-agent",
      "subtask": true,
      "argument-hint": "usage hint",
      "license": "MIT",
      "compatibility": ">= 3.0.0",
      "metadata": { "author": "Your Name" },
      "allowed-tools": ["tool1", "tool2"]
    }
  }
}
```

### Disabling Built-in Skills

```json
{
  "disabled_skills": ["playwright"]
}
```

Available built-in skills: `playwright`, `frontend-ui-ux`, `git-master`

---

## Tmux Integration

```json
{
  "tmux": {
    "enabled": true,
    "layout": "main-vertical",
    "main_pane_size": 60,
    "main_pane_min_width": 120,
    "agent_pane_min_width": 40
  }
}
```

| Option | Default | Description |
|--------|---------|-------------|
| `enabled` | `false` | Enable tmux subagent pane spawning |
| `layout` | `main-vertical` | Layout for agent panes |
| `main_pane_size` | `60` | Main pane size as percentage (20-80) |
| `main_pane_min_width` | `120` | Minimum width for main pane in columns |
| `agent_pane_min_width` | `40` | Minimum width for each agent pane |

### Layout Options

| Layout | Description |
|--------|-------------|
| `main-vertical` | Main pane left, agent panes stacked right (default) |
| `main-horizontal` | Main pane top, agent panes stacked bottom |
| `tiled` | All panes in equal-sized grid |
| `even-horizontal` | All panes in horizontal row |
| `even-vertical` | All panes in vertical stack |

### Requirements

1. Must run inside an existing tmux session
2. Tmux installed and in PATH
3. OpenCode running with `--port` flag (server mode)

### Running with Tmux

```bash
tmux new -s dev
opencode --port 4096
# Background agents now appear in separate panes
```

### Shell Function (Bash/Zsh)

```bash
oc() {
    local base_name=$(basename "$PWD")
    local path_hash=$(echo "$PWD" | md5sum | cut -c1-4)
    local session_name="${base_name}-${path_hash}"
    local port=4096
    while [ $port -lt 5096 ]; do
        if ! lsof -i :$port >/dev/null 2>&1; then break; fi
        port=$((port + 1))
    done
    export OPENCODE_PORT=$port
    if [ -n "$TMUX" ]; then
        opencode --port $port "$@"
    else
        local oc_cmd="OPENCODE_PORT=$port opencode --port $port $*; exec $SHELL"
        if tmux has-session -t "$session_name" 2>/dev/null; then
            tmux new-window -t "$session_name" -c "$PWD" "$oc_cmd"
            tmux attach-session -t "$session_name"
        else
            tmux new-session -s "$session_name" -c "$PWD" "$oc_cmd"
        fi
    fi
}
```

---

## Git Master

```json
{
  "git_master": {
    "commit_footer": true,
    "include_co_authored_by": true
  }
}
```

| Option | Default | Description |
|--------|---------|-------------|
| `commit_footer` | `true` | Adds "Ultraworked with Sisyphus" footer to commits |
| `include_co_authored_by` | `true` | Adds `Co-authored-by: Sisyphus <clio-agent@sisyphuslabs.ai>` trailer |

---

## Google Auth (Antigravity OAuth)

For Gemini models, install the `opencode-antigravity-auth` plugin:

```json
{
  "plugin": [
    "oh-my-opencode",
    "opencode-antigravity-auth@latest"
  ]
}
```

Features: multi-account load balancing (up to 10 accounts), variant-based thinking levels, dual quota system (Antigravity + Gemini CLI).

### Available Antigravity Models

**Antigravity quota:**
- `google/antigravity-gemini-3-pro` — variants: `low`, `high`
- `google/antigravity-gemini-3-flash` — variants: `minimal`, `low`, `medium`, `high`
- `google/antigravity-claude-sonnet-4-5` — no variants
- `google/antigravity-claude-sonnet-4-5-thinking` — variants: `low`, `max`
- `google/antigravity-claude-opus-4-5-thinking` — variants: `low`, `max`

**Gemini CLI quota:**
- `google/gemini-2.5-flash`, `google/gemini-2.5-pro`, `google/gemini-3-flash-preview`, `google/gemini-3-pro-preview`

### Agent Model Override for Antigravity

```json
{
  "agents": {
    "multimodal-looker": { "model": "google/antigravity-gemini-3-flash" }
  }
}
```

Authenticate:
```bash
opencode auth login
# Provider: Google → Login method: OAuth with Google (Antigravity)
```

---

## Ollama Provider

**IMPORTANT**: Set `stream: false` when using Ollama to avoid JSON parse errors.

```json
{
  "agents": {
    "explore": {
      "model": "ollama/qwen3-coder",
      "stream": false
    }
  }
}
```

Ollama returns NDJSON when streaming, but the SDK expects a single JSON object. `stream: false` is the required workaround.

Supported models: `ollama/qwen3-coder`, `ollama/ministral-3:14b`, `ollama/lfm2.5-thinking`

---

## Hooks

All hooks are enabled by default. Disable via `disabled_hooks`:

```json
{
  "disabled_hooks": ["comment-checker", "agent-usage-reminder"]
}
```

### All Available Hooks

`todo-continuation-enforcer`, `context-window-monitor`, `session-recovery`, `session-notification`, `comment-checker`, `grep-output-truncator`, `tool-output-truncator`, `directory-agents-injector`, `directory-readme-injector`, `empty-task-response-detector`, `think-mode`, `anthropic-context-window-limit-recovery`, `rules-injector`, `background-notification`, `auto-update-checker`, `startup-toast`, `keyword-detector`, `agent-usage-reminder`, `non-interactive-env`, `interactive-bash-session`, `compaction-context-injector`, `thinking-block-validator`, `claude-code-hooks`, `ralph-loop`, `preemptive-compaction`, `auto-slash-command`, `sisyphus-junior-notepad`, `edit-error-recovery`, `delegate-task-retry`, `prometheus-md-only`, `start-work`, `atlas`

**Notes:**
- `directory-agents-injector` is auto-disabled on OpenCode 1.1.37+ (native support via PR #10678)
- `startup-toast` is a sub-feature of `auto-update-checker` — disable independently if needed

---

## Disabled Commands

```json
{
  "disabled_commands": ["init-deep"]
}
```

Available commands for disabling: `init-deep`, `start-work`

---

## Disabled MCPs

Disable built-in MCP servers:

```json
{
  "disabled_mcps": ["websearch", "context7"]
}
```

---

## Experimental Features

```json
{
  "experimental": {
    "aggressive_truncation": true
  }
}
```

---

## Environment Variables

| Variable | Description |
|----------|-------------|
| `OPENCODE_PORT` | Default port for HTTP server (used if `--port` not specified) |
| `OPENCODE_ENABLE_EXA` | Enable Exa web search tools |
| `OPENCODE_SERVER_PASSWORD` | Enable basic auth for `serve`/`web` |

See the [OpenCode CLI docs](https://opencode.ai/docs/cli/) for the full list of OpenCode environment variables.

---

## Full Example Configuration

```jsonc
{
  "$schema": "https://raw.githubusercontent.com/code-yeongyu/oh-my-opencode/master/assets/oh-my-opencode.schema.json",

  // Agent overrides
  "agents": {
    "oracle": { "model": "openai/gpt-5.2" },
    "librarian": { "model": "zai-coding-plan/glm-4.7" },
    "explore": { "model": "opencode/gpt-5-nano" },
    "multimodal-looker": { "model": "google/antigravity-gemini-3-flash" }
  },

  // Category overrides for optimal model routing
  "categories": {
    "visual-engineering": { "model": "google/gemini-3-pro-preview" },
    "ultrabrain": { "model": "openai/gpt-5.2-codex", "variant": "xhigh" },
    "deep": { "model": "openai/gpt-5.2-codex" },
    "quick": { "model": "anthropic/claude-haiku-4-5" },
    "writing": { "model": "google/gemini-3-flash-preview" }
  },

  // Background task concurrency
  "background_task": {
    "defaultConcurrency": 5,
    "providerConcurrency": { "anthropic": 3, "google": 10 }
  },

  // Tmux multi-pane agents
  "tmux": {
    "enabled": true,
    "layout": "main-vertical",
    "main_pane_size": 60
  },

  // Git commit styling
  "git_master": {
    "commit_footer": true,
    "include_co_authored_by": true
  },

  // Experimental features
  "experimental": {
    "aggressive_truncation": true
  }
}
```

### references/troubleshooting.md

# Oh My OpenCode — Troubleshooting Guide

Common issues and solutions when using oh-my-opencode.

---

## PTY Requirement

**Symptom**: OpenCode fails to start or agents can't execute bash commands.

**Cause**: OpenCode requires a pseudo-terminal (PTY) environment.

**Fix**:
- Use a proper terminal emulator (WezTerm, Alacritty, Ghostty, Kitty)
- On Windows, use WSL (Windows Subsystem for Linux)
- Don't run OpenCode inside environments that don't provide a PTY (some CI runners, Docker without `-it`)

```bash
# Docker: always use -it flags
docker run -it --rm ghcr.io/anomalyco/opencode
```

---

## Category Model Fallback

**Symptom**: All categories use the same model (e.g., your system default Sonnet for everything, even `quick` tasks).

**Cause**: Categories do NOT use their built-in defaults unless explicitly configured in `oh-my-opencode.json`.

**Fix**: Add categories to your config with the desired models:

```jsonc
{
  "categories": {
    "quick": { "model": "anthropic/claude-haiku-4-5" },
    "ultrabrain": { "model": "openai/gpt-5.2-codex", "variant": "xhigh" },
    "visual-engineering": { "model": "google/gemini-3-pro-preview" },
    "writing": { "model": "google/gemini-3-flash-preview" }
  }
}
```

**Diagnosis**:

```bash
bunx oh-my-opencode doctor --verbose
# Check the "Model Resolution" section
```

Only configure categories for providers you have access to. Unconfigured categories fall back to the system default model.

---

## Ollama Streaming Fix

**Symptom**: `JSON Parse error: Unexpected EOF` when using Ollama models.

**Cause**: Ollama returns NDJSON (newline-delimited JSON) when streaming. The SDK expects a single JSON object.

**Fix**: Set `stream: false` for all Ollama agent configurations:

```json
{
  "agents": {
    "explore": {
      "model": "ollama/qwen3-coder",
      "stream": false
    }
  }
}
```

**Verify Ollama is running**:

```bash
curl http://localhost:11434/api/tags
```

**Test with curl**:

```bash
curl -s http://localhost:11434/api/chat \
  -d '{"model": "qwen3-coder", "messages": [{"role": "user", "content": "Hello"}], "stream": false}'
```

**Tracking**: https://github.com/code-yeongyu/oh-my-opencode/issues/1124

---

## Context Window Management

**Symptom**: Agent runs out of context, becomes confused, or starts losing earlier instructions.

**Causes**:
- Large codebase files being read entirely
- Too many sequential tool calls accumulating in context
- Long conversations without compaction

**Fixes**:

1. **Enable aggressive truncation** (experimental):
   ```json
   { "experimental": { "aggressive_truncation": true } }
   ```

2. **Use background agents** for exploration — they run in separate context windows:
   ```javascript
   delegate_task(subagent_type="explore", run_in_background=true, prompt="...")
   ```

3. **Use `preemptive-compaction` hook** (enabled by default) — triggers compaction before overflow

4. **Start a new session** for unrelated tasks instead of continuing one long session

5. **Don't disable** `context-window-monitor` or `anthropic-context-window-limit-recovery` hooks

---

## Token Refresh / OAuth Issues

**Symptom**: Authentication fails mid-session, 401 errors from providers.

**Fixes**:

1. **Re-authenticate the provider**:
   ```bash
   opencode auth login
   # Select the provider and re-authenticate
   ```

2. **For Anthropic (Claude Pro/Max)**:
   ```bash
   opencode auth login
   # Provider: Anthropic → Login method: Claude Pro/Max
   # Complete OAuth flow in browser
   ```

3. **For Google Antigravity**:
   - Ensure `opencode-antigravity-auth@latest` is in your plugins
   - Re-authenticate: `opencode auth login` → Google → OAuth with Google (Antigravity)
   - For multi-account: add additional Google accounts for load balancing

4. **Check auth status**:
   ```bash
   opencode auth list
   ```

---

## Permission Configuration Issues

**Symptom**: Agent can't edit files, run bash commands, or access web resources.

**Cause**: Agent permissions are too restrictive.

**Fix**: Check and adjust agent permissions:

```json
{
  "agents": {
    "explore": {
      "permission": {
        "edit": "deny",
        "bash": "allow",
        "webfetch": "allow"
      }
    }
  }
}
```

Valid values: `ask` (prompt user), `allow` (always permit), `deny` (always block).

For bash, you can set per-command permissions:

```json
{
  "permission": {
    "bash": {
      "git": "allow",
      "rm": "deny",
      "npm": "ask"
    }
  }
}
```

---

## Agent Stuck in Loop

**Symptom**: Agent keeps repeating the same actions, doesn't make progress.

**Causes**:
- Edit errors causing repeated retries
- Task delegation failing and retrying
- Agent not finding what it's looking for

**Fixes**:

1. **Check if `doom_loop` permission is set**:
   ```json
   { "permission": { "doom_loop": "ask" } }
   ```
   This triggers user confirmation when infinite loop is detected.

2. **The `todo-continuation-enforcer` hook** forces the agent to continue from where it left off — ensure it's not disabled.

3. **The `edit-error-recovery` hook** handles edit failures — ensure it's enabled.

4. **The `delegate-task-retry` hook** retries failed delegations — if retries cause loops, consider disabling:
   ```json
   { "disabled_hooks": ["delegate-task-retry"] }
   ```

5. **Cancel and restart**: Use `/stop-continuation` to stop all continuation mechanisms, then start fresh.

---

## Session Not Resuming

**Symptom**: Can't continue a previous session, session state is lost.

**Fixes**:

1. **Continue last session**:
   ```bash
   opencode -c
   ```

2. **Continue specific session**:
   ```bash
   opencode -s <session-id>
   ```

3. **List available sessions**:
   ```bash
   opencode session list
   ```

4. **Check if `session-recovery` hook is enabled** (it should be by default):
   ```json
   // Make sure this is NOT in your disabled_hooks
   { "disabled_hooks": ["session-recovery"] }  // BAD - don't disable this
   ```

5. **For Prometheus plans**: Plans are stored in `.sisyphus/plans/*.md`. Run `/start-work` to resume execution.

---

## Background Agents Not Spawning

**Symptom**: `delegate_task(run_in_background=true)` doesn't create background tasks, or tasks stall.

**Causes**:
- Concurrency limits reached
- Provider rate limiting
- Stale timeout killing tasks too early

**Fixes**:

1. **Increase concurrency limits**:
   ```json
   {
     "background_task": {
       "defaultConcurrency": 10,
       "providerConcurrency": { "anthropic": 5, "google": 15 }
     }
   }
   ```

2. **Increase stale timeout** (default is 180000ms = 3 minutes):
   ```json
   {
     "background_task": {
       "staleTimeoutMs": 300000
     }
   }
   ```

3. **Check provider rate limits**: If using expensive models (e.g., Opus), you may be hitting API rate limits. Reduce `modelConcurrency`:
   ```json
   {
     "background_task": {
       "modelConcurrency": { "anthropic/claude-opus-4-5": 2 }
     }
   }
   ```

4. **Ensure `background-notification` hook is enabled** for completion notifications.

---

## Tmux Integration Not Working

**Symptom**: Background agents don't appear in tmux panes.

**Requirements** (all must be met):

1. Running inside an existing tmux session
2. Tmux installed and in PATH
3. OpenCode started with `--port` flag
4. `tmux.enabled` set to `true` in config

**Fix**:

```bash
# 1. Start tmux session
tmux new -s dev

# 2. Run OpenCode with server mode
opencode --port 4096

# 3. Ensure config has tmux enabled
```

```json
{
  "tmux": {
    "enabled": true,
    "layout": "main-vertical"
  }
}
```

---

## Plugin Not Loading

**Symptom**: Oh-my-opencode features not available, agents not recognized.

**Fixes**:

1. **Verify plugin is registered** in `~/.config/opencode/opencode.json`:
   ```json
   {
     "plugin": ["oh-my-opencode"]
   }
   ```

2. **Check OpenCode version**:
   ```bash
   opencode --version
   # Must be 1.0.150 or higher
   ```

3. **Re-run installer**:
   ```bash
   bunx oh-my-opencode install
   ```

4. **Run doctor**:
   ```bash
   bunx oh-my-opencode doctor
   ```

---

## OpenCode Version Compatibility

**Symptom**: Config breaks or features don't work after OpenCode update.

**Known issues**:
- OpenCode 1.0.132 or older has a config bug that may break oh-my-opencode
- `directory-agents-injector` hook is auto-disabled on OpenCode 1.1.37+ (native support)

**Fix**: Always use the latest OpenCode version:

```bash
opencode upgrade
```

---

## General Diagnostic Steps

Run the doctor command for a full diagnosis:

```bash
bunx oh-my-opencode doctor --verbose
```

This checks:
- OpenCode installation and version
- Plugin registration
- Config file validity
- Model resolution for all agents and categories
- Provider authentication status
- Hook status

If doctor doesn't resolve the issue:

1. Check OpenCode logs: `opencode --print-logs --log-level DEBUG`
2. Verify config syntax: Ensure valid JSON/JSONC (no extra commas, matching brackets)
3. Test with minimal config: Remove all overrides and test with defaults
4. Check the GitHub issues: https://github.com/code-yeongyu/oh-my-opencode/issues
5. Join the Discord: https://discord.gg/PUwSMR9XNk


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mcoso",
  "slug": "oh-my-opencode",
  "displayName": "Oh My OpenCode",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770138419499,
    "commit": "https://github.com/clawdbot/skills/commit/754133eeb5615413c2fb65362f5095ca7fab8357"
  },
  "history": []
}
```

### scripts/doctor.sh

```shell
#!/usr/bin/env bash
# oh-my-opencode doctor — diagnose configuration issues
# Usage: ./scripts/doctor.sh [--verbose]

set -euo pipefail

VERBOSE="${1:-}"
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

pass() { echo -e "  ${GREEN}✓${NC} $1"; }
fail() { echo -e "  ${RED}✗${NC} $1"; }
warn() { echo -e "  ${YELLOW}⚠${NC} $1"; }

echo "=== Oh My OpenCode Doctor ==="
echo ""

# Check 1: OpenCode installation
echo "Checking OpenCode installation..."
if command -v opencode &>/dev/null; then
    OC_VERSION=$(opencode --version 2>/dev/null || echo "unknown")
    pass "OpenCode installed: $OC_VERSION"
else
    fail "OpenCode is not installed"
    echo "  Install: curl -fsSL https://opencode.ai/install | bash"
    echo "  Or: npm install -g opencode-ai"
    exit 1
fi

# Check 2: bunx available
echo "Checking bunx availability..."
if command -v bunx &>/dev/null; then
    pass "bunx is available"
elif command -v npx &>/dev/null; then
    warn "bunx not found, npx available (bunx is recommended)"
else
    fail "Neither bunx nor npx found"
    echo "  Install Bun: curl -fsSL https://bun.sh/install | bash"
fi

# Check 3: Plugin registration
echo "Checking plugin registration..."
OC_CONFIG="${HOME}/.config/opencode/opencode.json"
if [ -f "$OC_CONFIG" ]; then
    if grep -q "oh-my-opencode" "$OC_CONFIG" 2>/dev/null; then
        pass "oh-my-opencode registered in opencode.json"
    else
        fail "oh-my-opencode NOT found in opencode.json plugin array"
        echo "  Run: bunx oh-my-opencode install"
    fi
else
    fail "opencode.json not found at $OC_CONFIG"
    echo "  Run: opencode auth login (to create config)"
fi

# Check 4: oh-my-opencode config
echo "Checking oh-my-opencode config..."
OMO_USER_CONFIG="${HOME}/.config/opencode/oh-my-opencode.json"
OMO_USER_CONFIGC="${HOME}/.config/opencode/oh-my-opencode.jsonc"
OMO_PROJECT_CONFIG=".opencode/oh-my-opencode.json"
OMO_PROJECT_CONFIGC=".opencode/oh-my-opencode.jsonc"

FOUND_CONFIG=""
for cfg in "$OMO_PROJECT_CONFIGC" "$OMO_PROJECT_CONFIG" "$OMO_USER_CONFIGC" "$OMO_USER_CONFIG"; do
    if [ -f "$cfg" ]; then
        FOUND_CONFIG="$cfg"
        pass "Config found: $cfg"
        break
    fi
done

if [ -z "$FOUND_CONFIG" ]; then
    warn "No oh-my-opencode config found (using defaults)"
    echo "  This is fine — defaults work. Customize at: $OMO_USER_CONFIG"
fi

# Check 5: Provider authentication
echo "Checking provider authentication..."
if command -v opencode &>/dev/null; then
    AUTH_LIST=$(opencode auth list 2>/dev/null || echo "")
    if [ -n "$AUTH_LIST" ]; then
        pass "Providers configured"
        if [ "$VERBOSE" = "--verbose" ]; then
            echo "$AUTH_LIST" | sed 's/^/    /'
        fi
    else
        warn "No providers detected via 'opencode auth list'"
        echo "  Run: opencode auth login"
    fi
fi

# Check 6: tmux (optional)
echo "Checking optional dependencies..."
if command -v tmux &>/dev/null; then
    pass "tmux installed (for multi-pane agent view)"
else
    warn "tmux not installed (optional — needed for visual multi-agent panes)"
fi

# Check 7: Try running oh-my-opencode doctor
echo ""
echo "Running oh-my-opencode built-in doctor..."
echo ""

if command -v bunx &>/dev/null; then
    if [ "$VERBOSE" = "--verbose" ]; then
        bunx oh-my-opencode doctor --verbose 2>/dev/null || {
            warn "bunx oh-my-opencode doctor failed — falling back to manual checks above"
        }
    else
        bunx oh-my-opencode doctor 2>/dev/null || {
            warn "bunx oh-my-opencode doctor failed — falling back to manual checks above"
        }
    fi
elif command -v npx &>/dev/null; then
    if [ "$VERBOSE" = "--verbose" ]; then
        npx oh-my-opencode doctor --verbose 2>/dev/null || {
            warn "npx oh-my-opencode doctor failed — falling back to manual checks above"
        }
    else
        npx oh-my-opencode doctor 2>/dev/null || {
            warn "npx oh-my-opencode doctor failed — falling back to manual checks above"
        }
    fi
else
    warn "Cannot run oh-my-opencode doctor (no bunx or npx)"
fi

echo ""
echo "=== Doctor complete ==="
```

### scripts/run-ulw.sh

```shell
#!/usr/bin/env bash
# Quick ultrawork launcher for oh-my-opencode
# Usage: ./scripts/run-ulw.sh [workdir] "your prompt here"
#
# Examples:
#   ./scripts/run-ulw.sh "add authentication to the API"
#   ./scripts/run-ulw.sh /path/to/project "refactor the database layer"
#   ./scripts/run-ulw.sh . "fix all lint errors"

set -euo pipefail

usage() {
    echo "Usage: $0 [workdir] \"prompt\""
    echo ""
    echo "Arguments:"
    echo "  workdir   Optional. Directory to run in (defaults to current directory)"
    echo "  prompt    Required. Your task description (ulw keyword is auto-prepended)"
    echo ""
    echo "Examples:"
    echo "  $0 \"add dark mode to the settings page\""
    echo "  $0 /path/to/project \"fix the broken tests\""
    echo "  $0 . \"refactor auth module\""
    exit 1
}

if [ $# -eq 0 ]; then
    usage
fi

WORKDIR="."
PROMPT=""

if [ $# -eq 1 ]; then
    PROMPT="$1"
elif [ $# -ge 2 ]; then
    WORKDIR="$1"
    shift
    PROMPT="$*"
fi

if [ -z "$PROMPT" ]; then
    echo "Error: prompt is required"
    usage
fi

# Verify opencode is installed
if ! command -v opencode &>/dev/null; then
    echo "Error: opencode is not installed"
    echo "Install: curl -fsSL https://opencode.ai/install | bash"
    exit 1
fi

# Resolve workdir
WORKDIR=$(cd "$WORKDIR" && pwd)

echo "=== Ultrawork Mode ==="
echo "Directory: $WORKDIR"
echo "Prompt: ulw $PROMPT"
echo ""

# Run opencode in non-interactive mode with ulw prefix
cd "$WORKDIR"
exec opencode run "ulw $PROMPT"
```

