---
name: cli-worker
description: Delegates coding tasks to Kimi CLI agents in isolated git worktrees. Use when the user wants to delegate work to Kimi, run a headless task, or run an isolated coding task in parallel. Requires Kimi CLI installed and authenticated (kimi /login).
---

# CLI Worker Skill (Kimi CLI)

## When to use

- User asks to **delegate** a coding task to Kimi or a CLI worker
- Isolated coding task that should run in its own worktree (no git conflicts)
- Parallel work: run multiple tasks without blocking the main agent
- Headless task: run Kimi CLI non-interactively from OpenClaw

## Delegation: prefer CLI over sessions_spawn

**For a single coding task**, use the CLI so the task actually runs:

- **Do:** `cli-worker execute "Your task prompt"` (and optionally `--constraint` / `--success`). This runs Kimi CLI in a worktree and returns output.
- **Avoid:** Using `sessions_spawn` to delegate to a "sub-agent" for the same kind of task. Spawn is known to sometimes create a session that never processes (0 messages). Use `sessions_spawn` only when you need an ongoing sub-agent conversation with multiple back-and-forth or `sessions_send`.

After any spawn, verify within ~30s: `sessions_list` with `kinds: ["subagent"]` and/or `sessions_history` on the child session; if messages stay 0, treat as failed and retry with `cli-worker execute` instead.

## Prerequisites

> **You must install and authenticate the CLI yourself before using this skill. This skill does not store or use any credentials.**

- **Kimi CLI** installed (`uv tool install kimi-cli` or install script from code.kimi.com)
- **Authenticated**: run `kimi` then `/login` in the REPL (user must complete OAuth; cannot be automated)

Verify with: `cli-worker verify`

## How to invoke

```bash
# Run a single task (creates worktree if in a git repo)
cli-worker execute "Your task prompt"

# With context
cli-worker execute "Create hello.py" --constraint "Python 3.11" --success "Tests pass"

# To get full plain-text output for the agent (not only the final answer)
cli-worker execute "Your task" --output-format text

# Check task status (after Kimi writes report)
cli-worker status <taskId>

# List / remove worktrees
cli-worker worktree list
cli-worker worktree remove <taskId>

# Cleanup old worktrees
cli-worker cleanup --older-than 24
```

## Merge and cleanup

After a task completes, decide whether to keep or discard the work:

- **To keep the work:** From the **main repo** (e.g., on `main`), run:
  ```bash
  git merge openclaw/<taskId>
  cli-worker worktree remove <taskId>
  ```
- **To discard:** Run `cli-worker worktree remove <taskId>` directly, or rely on `cli-worker cleanup --older-than N`.

## Install

- **CLI (required for execute/verify):** Must be on PATH where the agent runs. From the repo: `npm install && npm run build && npm link`. (From npm: `npm install -g @sqncr/openclaw-cli-agent-skill`.) If the agent gets "command not found", run `npm link` from the repo and restart the gateway.
- **Skill discovery:** From the repo run `npm run install-skill` to symlink into `~/.openclaw/skills/cli-worker`. Restart gateway or new session after that.

## OpenClaw integration

- Symlink or copy `skills/cli-worker/` to `~/.openclaw/skills/cli-worker/` so agents can discover it
- Optional config: `~/.openclaw/openclaw.json` with `worktree.basePath` for worktree location

## [Additional Markdown]

### AGENTS.md

# CLI Worker Skill - Agent Quick Reference

## What this skill does

Delegates coding tasks to Kimi CLI agents in isolated git worktrees.

## Quick commands

```bash
# Run a task (creates worktree if in a git repo)
cli-worker execute "Your task prompt"

# With constraints and success criteria
cli-worker execute "Create hello.py" --constraint "Python 3.11" --success "Tests pass"

# Get full plain-text output (not just final answer)
cli-worker execute "Your task" --output-format text

# Check task status
cli-worker status <taskId>

# Worktree management
cli-worker worktree list
cli-worker worktree remove <taskId>
cli-worker cleanup --older-than 24
```

## Merge or cleanup after task

- **Keep the work:** From main repo: `git merge openclaw/<taskId>` then `cli-worker worktree remove <taskId>`
- **Discard:** `cli-worker worktree remove <taskId>`

## Important notes

- **Auth is a human-only step:** Users must install Kimi CLI and run `/login` themselves. This skill does not store or use credentials.
- **Prefer CLI over sessions_spawn:** For single coding tasks, use `cli-worker execute` directly rather than spawning a sub-agent session.
- Use `--output-format text` when you need to consume the full output as readable text.

See SKILL.md for full details.

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

## [0.2.3] - 2026-02-19

### Security

- **Credentials / KIMI_CLI_PATH:** Verify no longer uses `execSync` with a string command. It uses `spawnSync` with an argument array and `shell: false`, so `KIMI_CLI_PATH` cannot be abused for shell injection. `KIMI_CLI_PATH` is validated (no spaces, no shell metacharacters); invalid values fall back to `kimi`. Same helper used in spawn/run.
- **Env vars documented:** No required env vars; optional vars (`KIMI_CLI_PATH`, `KIMI_HOME`, `OPENCLAW_CONFIG`, `OPENCLAW_LOG_DIR`, `KIMI_NO_BROWSER`) listed in README and SECURITY.md.

### Added

- `src/safe-cli-path.ts`: `getSafeKimiCliPath()` for validated CLI path.
- Unit tests in `tests/unit/safe-cli-path.test.js`.

## [0.2.2] - 2026-02-19

### Security

- **Path traversal:** `taskId` for `cli-worker status` and `cli-worker worktree remove` is validated: only alphanumeric and hyphens allowed; resolved path must stay under worktree base. Prevents arbitrary file read and worktree remove in arbitrary directories (ClawHub path traversal finding).
- **SECURITY.md** updated with path traversal section.

### Added

- `src/safe-task-id.ts`: `isSafeTaskId()`, `resolveTaskIdPath()` for safe taskId handling.
- Unit tests in `tests/unit/safe-task-id.test.js`.

## [0.2.1] - 2026-02-19

### Security

- **Prompt sanitization:** User prompt is sanitized before being passed to the Kimi CLI: null bytes are stripped and C0 control characters (except tab, newline, CR) are replaced with spaces. This is defense-in-depth; the skill already uses `child_process.spawn()` with an argument array (no shell), so the prompt is a single argv.
- **SECURITY.md** added: documents no-shell invocation and sanitization for ClawHub/audit.

### Added

- Unit tests for `sanitizePrompt` in `tests/unit/spawn-run.test.js`.

## [0.1.0] - 2026-02-16

### Added

- Initial release: Kimi CLI Worker Skill for OpenClaw
- `cli-worker verify` – check Kimi CLI install and auth
- `cli-worker execute "<prompt>"` – run task in worktree (or cwd), with `--constraint`, `--success`, `--files`, `--timeout`, `--output-format text|json`
- `cli-worker status <taskId>` – show parsed report status
- `cli-worker worktree list | remove <taskId>`
- `cli-worker cleanup [--older-than N]` – remove stale worktrees
- AGENTS.md template and task manifest (`.openclaw/task.manifest.json`)
- Report parser for `.openclaw/kimi-reports/{taskId}.json`
- Config: `~/.openclaw/openclaw.json` with `worktree.basePath`
- Logging to `~/.openclaw/logs/cli-worker.log` with 10MB rotation
- `skills/cli-worker/SKILL.md` for OpenClaw agent discovery

### README.md

# CLI Worker Skill (Kimi CLI)

> Delegates coding tasks to Kimi CLI agents in isolated git worktrees

## Provenance

- **Repository**: https://github.com/quratus/openclaw_cli_agent_skill
- **NPM Package**: @sqncr/openclaw-cli-agent-skill
- **License**: MIT
- **Version**: 0.1.0

## Security

This skill is open source. You can audit the code at:
https://github.com/quratus/openclaw_cli_agent_skill

The skill delegates to Kimi CLI (`kimi-cli`), which is an official product from Kimi (Moonshot AI).

## Installation

For the CLI tool (required):
```bash
# Install from npm:
npm install -g @sqncr/openclaw-cli-agent-skill

# Or build from source:
git clone https://github.com/quratus/openclaw_cli_agent_skill.git
cd openclaw_cli_agent_skill
npm install && npm run build && npm link
```

For the OpenClaw skill:
```bash
# Install from ClawHub:
clawhub install cli-worker
```

### SECURITY.md

# Security

## How the skill invokes CLI agents

The skill runs CLI agents via Node.js `child_process.spawn()`, **not** a shell, for all supported providers (Kimi, Claude Code, OpenCode):

- **No shell:** The prompt is passed as a single element in the `args` array to `spawn(cmd, args, options)`. The operating system passes it as one argument to the CLI process. There is no `execSync('cli -p "' + prompt + '"')` or similar; therefore there is no shell command injection at this layer.
- **Input sanitization:** Before calling any CLI, the prompt is sanitized by a shared `sanitizePrompt()` function:
  - Null bytes (`\0`) are removed (they could truncate arguments in C-style parsers).
  - Other C0 control characters (except tab, newline, carriage return) are replaced with spaces to avoid control sequences that could confuse downstream parsers.
- **Trust boundary:** The skill does not store or log credentials. It only verifies that the user has already authenticated the CLI; the CLI runs with the user's privileges in the configured worktree.

### Provider-specific security notes

All providers follow the same security model:

| Provider | CLI Path Validation | Auth Method | No-shell Execution |
|----------|-------------------|-------------|-------------------|
| **Kimi** | `KIMI_CLI_PATH` validated | `~/.kimi/` credentials | ✓ |
| **Claude** | `CLAUDE_CLI_PATH` validated | `ANTHROPIC_API_KEY` env | ✓ |
| **OpenCode** | `OPENCODE_CLI_PATH` validated | `~/.local/share/opencode/` | ✓ |

CLI paths are validated (no spaces, no shell metacharacters, length limit). Verify and spawn use `spawnSync` / `spawn` with an argument array and `shell: false`, so the path is never passed to a shell. Invalid values fall back to the default command name.

## Git worktree commands

- **`git worktree add`** (in `createWorktree`): Uses `spawnSync("git", ["worktree", "add", "-b", branchName, worktreeBase, baseBranch], { cwd: repoPath })` with an **argument array** (no shell). This prevents command injection if `worktree.basePath` in config or a future caller passed untrusted values. `taskId` is validated with `isSafeTaskId()` before use.
- **`git worktree list`** / **`git worktree remove --force .`**: Fixed command strings with `cwd` only; no user input in the command.

## Path traversal (taskId)

The `taskId` argument for `cli-worker status <taskId>` and `cli-worker worktree remove <taskId>` is validated before use:

- **Allowed:** Single segment only: alphanumeric and hyphens (e.g. UUIDs like `550e8400-e29b-41d4-a716-446655440000`). No path separators (`/`, `\`), no `..`, no leading hyphen.
- **Resolution:** Paths are resolved with `path.resolve(basePath, taskId)` and checked to remain under `basePath` before reading files or running `git worktree remove`. Invalid `taskId` is rejected with an error.

This prevents arbitrary file read (e.g. `status ../../../../etc/passwd`) and destructive worktree remove in arbitrary directories.

## Credentials and environment variables

- **No required env vars.** The skill works with defaults (CLI on PATH, config in standard locations, `~/.openclaw` for config/logs/worktrees). All env vars are optional overrides.
- **Optional env vars:**
  - `OPENCLAW_CLI_PROVIDER` - Default provider selection
  - `KIMI_CLI_PATH`, `CLAUDE_CLI_PATH`, `OPENCODE_CLI_PATH` - CLI executable paths
  - `ANTHROPIC_API_KEY` - Claude Code authentication
  - `KIMI_HOME`, `OPENCODE_CONFIG` - Config directories
  - `OPENCLAW_CONFIG`, `OPENCLAW_LOG_DIR`, `KIMI_NO_BROWSER`
- **CLI paths:** Validated (no spaces, no shell metacharacters, length limit). Verify and spawn use `spawnSync` / `spawn` with an argument array and `shell: false`, so values are never passed to a shell. Invalid values fall back to defaults.
- **Paths:** The skill reads config/credentials under `~/.kimi`, `~/.local/share/opencode` (for verification) and writes logs and task manifests under `~/.openclaw`. No credentials are stored by the skill.

## RCE / argument injection

The ClawHub finding concerns possible RCE if a CLI were susceptible to argument or command injection. On the skill side:

1. We never invoke a shell; we use `spawn` with an argument array for all providers.
2. We sanitize the prompt (null bytes and control characters) via the shared `sanitizePrompt()` before passing it as an argument.
3. CLI paths are validated before use.
4. The CLIs are dependencies run by the user; we recommend keeping them updated. Any vulnerability inside the CLIs themselves would need to be addressed by their maintainers.

## Dependencies and npm audit

- **Runtime:** The published package (`npm pack` / `files: ["bin", "skills", "scripts", "SECURITY.md"]`) has **no runtime npm dependencies**. Only devDependencies (eslint, typescript, etc.) are used for build and lint.
- **npm audit:** Reported vulnerabilities are in **devDependencies only** (e.g. eslint’s transitive minimatch/ajv). They do not affect production installs or the CLI at runtime. Upgrading to eslint@10 to fix them would be a breaking change; we monitor and will upgrade when practical.

## Reporting a vulnerability

If you believe you've found a security issue, please open an issue on the [repository](https://github.com/quratus/openclaw_cli_agent_skill) or contact the maintainers privately.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "quratus",
  "slug": "cli-worker",
  "displayName": "CLI Worker Skill (Kimi CLI)",
  "latest": {
    "version": "0.3.0",
    "publishedAt": 1771520798905,
    "commit": "https://github.com/openclaw/skills/commit/0521468142eb703d2630dc21fc0f52016bddd44c"
  },
  "history": [
    {
      "version": "0.2.4",
      "publishedAt": 1771504944623,
      "commit": "https://github.com/openclaw/skills/commit/70ff7868d1dd4b0772780d37107f6282347da5d9"
    },
    {
      "version": "0.2.3",
      "publishedAt": 1771504074273,
      "commit": "https://github.com/openclaw/skills/commit/5bd1f73139f86e9888f25638274f57c93fc4ff30"
    },
    {
      "version": "0.1.2",
      "publishedAt": 1771494089936,
      "commit": "https://github.com/openclaw/skills/commit/c6f43ec4563fbddf3cc2fd40088ef8a20afbd0a1"
    }
  ]
}
```

### bin/auth/verify.js

```javascript
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import { spawnSync } from "node:child_process";
import { getSafeKimiCliPath } from "../safe-cli-path.js";
function getKimiHome() {
    return process.env.KIMI_HOME ?? path.join(os.homedir(), ".kimi");
}
function getConfigPath() {
    return path.join(getKimiHome(), "config.toml");
}
function getCredentialsDir() {
    return path.join(getKimiHome(), "credentials");
}
/**
 * Check that ~/.kimi/config.toml exists.
 */
export function verifyConfigExists() {
    const configPath = getConfigPath();
    if (!fs.existsSync(configPath)) {
        return {
            ok: false,
            reason: "config_missing",
            detail: `Kimi config not found at ${configPath}. Run 'kimi' then '/login' to authenticate.`,
        };
    }
    return { ok: true };
}
/**
 * Check that credentials exist: ~/.kimi/credentials/ (or OAuth key path from config).
 * For simplicity we check credentials dir exists; config may point to a different path later.
 */
export function verifyCredentials() {
    const configOk = verifyConfigExists();
    if (!configOk.ok)
        return configOk;
    const credentialsDir = getCredentialsDir();
    if (fs.existsSync(credentialsDir)) {
        const entries = fs.readdirSync(credentialsDir, { withFileTypes: true });
        const hasFile = entries.some((e) => e.isFile());
        if (hasFile)
            return { ok: true };
    }
    const kimiHome = getKimiHome();
    const keyPaths = [
        path.join(kimiHome, "credentials", "kimi-code.json"),
        path.join(kimiHome, "token"),
    ];
    for (const p of keyPaths) {
        if (fs.existsSync(p))
            return { ok: true };
    }
    return {
        ok: false,
        reason: "credentials_missing",
        detail: `No credentials found in ${credentialsDir}. Run 'kimi' then '/login' to authenticate.`,
    };
}
/**
 * Run `kimi --print -p "Reply OK"` and check exit code 0.
 * Uses spawnSync with an argument array (no shell) so KIMI_CLI_PATH cannot be abused.
 */
export function verifyKimiRun() {
    const credsOk = verifyCredentials();
    if (!credsOk.ok)
        return credsOk;
    const kimiCmd = getSafeKimiCliPath();
    const result = spawnSync(kimiCmd, ["--print", "-p", "Reply OK"], {
        encoding: "utf-8",
        timeout: 30_000,
        stdio: ["pipe", "pipe", "pipe"],
        shell: false,
    });
    if (result.status === 0)
        return { ok: true };
    const msg = result.error?.message ?? result.stderr?.trim() ?? `exit ${result.status}`;
    return {
        ok: false,
        reason: "run_failed",
        detail: `Kimi CLI run failed: ${msg}. Ensure 'kimi' is on PATH and authenticated.`,
    };
}
export function verifyAll() {
    const config = verifyConfigExists();
    if (!config.ok)
        return config;
    const creds = verifyCredentials();
    if (!creds.ok)
        return creds;
    return verifyKimiRun();
}
//# sourceMappingURL=verify.js.map
```

### bin/cleanup/run.js

```javascript
import fs from "node:fs";
import { listWorktrees } from "../worktree/list.js";
import { removeWorktree } from "../worktree/remove.js";
/**
 * List worktrees under basePath, remove those older than olderThanHours (by dir mtime).
 * Returns number of worktrees removed and any failure messages.
 */
export async function cleanupWorktrees(repoPath, basePath, olderThanHours) {
    const worktrees = await listWorktrees(repoPath, basePath);
    const cutoff = Date.now() - olderThanHours * 60 * 60 * 1000;
    let removed = 0;
    const failures = [];
    for (const wt of worktrees) {
        try {
            const stat = fs.statSync(wt.path);
            if (stat.mtimeMs < cutoff) {
                await removeWorktree(wt.path);
                removed++;
            }
        }
        catch (err) {
            const msg = err instanceof Error ? err.message : String(err);
            failures.push(`Failed to remove ${wt.path}: ${msg}`);
        }
    }
    return { removed, failures };
}
//# sourceMappingURL=run.js.map
```

### bin/cli/cleanup.js

```javascript
import { getRepoPath, getWorktreeBasePath } from "../worktree/repo.js";
import { cleanupWorktrees } from "../cleanup/run.js";
import { logInfo } from "../logging.js";
const DEFAULT_OLDER_THAN_HOURS = 24;
export async function runCleanup(args) {
    let olderThanHours = DEFAULT_OLDER_THAN_HOURS;
    const cwd = process.cwd();
    let repoPath = cwd;
    let repoFlag;
    for (let i = 0; i < args.length; i++) {
        if (args[i] === "--older-than" && args[i + 1]) {
            const n = parseInt(args[i + 1], 10);
            if (Number.isFinite(n) && n > 0)
                olderThanHours = n;
            i++;
        }
        if (args[i] === "--repo" && args[i + 1]) {
            repoFlag = args[i + 1];
            i++;
        }
    }
    repoPath = getRepoPath(cwd, repoFlag);
    const basePath = getWorktreeBasePath();
    try {
        const { removed, failures } = await cleanupWorktrees(repoPath, basePath, olderThanHours);
        logInfo(`cleanup: removed ${removed} worktree(s) older than ${olderThanHours}h`);
        if (removed > 0)
            console.log(`Removed ${removed} worktree(s).`);
        for (const failure of failures) {
            console.error(failure);
        }
        return failures.length > 0 ? 1 : 0;
    }
    catch (err) {
        console.error("Cleanup failed:", err instanceof Error ? err.message : err);
        return 1;
    }
}
//# sourceMappingURL=cleanup.js.map
```

### bin/cli/execute.js

```javascript
import fs from "node:fs";
import path from "node:path";
import { randomUUID } from "node:crypto";
import { getConfig } from "../config.js";
import { getProviderFromConfig, isValidProviderId, VALID_PROVIDER_IDS, } from "../providers/index.js";
import { generateAgentsMd } from "../templates/agents-md.js";
import { writeManifest } from "../manifest/write.js";
import { getRepoPath } from "../worktree/repo.js";
import { createWorktree } from "../worktree/create.js";
function isGitRepo(dir) {
    const gitDir = path.join(dir, ".git");
    return fs.existsSync(gitDir) && fs.statSync(gitDir).isDirectory();
}
function parseArgs(args) {
    let prompt = "";
    let outputFormat = "json";
    const cwd = process.cwd();
    let repoFlag;
    let timeoutMinutes;
    const constraints = [];
    const successCriteria = [];
    let relevantFiles = [];
    let providerFlag;
    for (let i = 0; i < args.length; i++) {
        if (args[i] === "--repo" && args[i + 1]) {
            repoFlag = args[i + 1];
            i++;
            continue;
        }
        if (args[i] === "--timeout" && args[i + 1]) {
            timeoutMinutes = parseInt(args[i + 1], 10);
            if (!Number.isFinite(timeoutMinutes) || timeoutMinutes < 1)
                timeoutMinutes = undefined;
            i++;
            continue;
        }
        if (args[i] === "--output-format" && args[i + 1]) {
            const fmt = args[i + 1];
            outputFormat = fmt === "text" ? "text" : "json";
            i++;
            continue;
        }
        if (args[i] === "--constraint" && args[i + 1]) {
            constraints.push(args[i + 1]);
            i++;
            continue;
        }
        if (args[i] === "--success" && args[i + 1]) {
            successCriteria.push(args[i + 1]);
            i++;
            continue;
        }
        if (args[i] === "--files" && args[i + 1]) {
            relevantFiles = args[i + 1]
                .split(",")
                .map((s) => s.trim())
                .filter(Boolean);
            i++;
            continue;
        }
        if (args[i] === "--provider" && args[i + 1]) {
            providerFlag = args[i + 1];
            i++;
            continue;
        }
        if (!args[i].startsWith("--")) {
            prompt = args[i];
            break;
        }
    }
    return {
        prompt,
        outputFormat,
        cwd,
        repoFlag,
        timeoutMinutes,
        constraints,
        successCriteria,
        relevantFiles,
        providerFlag,
    };
}
const AGENTS_MD = "AGENTS.md";
export async function runExecute(args) {
    const parsed = parseArgs(args);
    const { prompt, outputFormat, cwd, providerFlag } = parsed;
    if (!prompt) {
        console.error('Usage: cli-worker execute "<prompt>" [--output-format text|json] [--constraint "X"] [--success "Y"] [--files "path1,path2"] [--provider kimi|claude|opencode]');
        return 1;
    }
    // Validate provider flag if provided
    if (providerFlag && !isValidProviderId(providerFlag)) {
        console.error(`✗ Unknown provider: ${providerFlag}`);
        console.error(`\nValid providers: ${VALID_PROVIDER_IDS.join(", ")}`);
        return 1;
    }
    // Get config and resolve provider
    const config = getConfig();
    const provider = getProviderFromConfig(config, providerFlag);
    // Verify provider is authenticated
    const auth = await Promise.resolve(provider.verify());
    if (!auth.ok) {
        console.error("✗", auth.detail ?? auth.reason);
        return 1;
    }
    const taskId = randomUUID();
    const repoPath = getRepoPath(cwd, parsed.repoFlag);
    let worktreePath;
    if (isGitRepo(repoPath)) {
        try {
            worktreePath = await createWorktree(repoPath, taskId);
        }
        catch (err) {
            console.error("Failed to create worktree:", err instanceof Error ? err.message : err);
            return 1;
        }
    }
    else {
        worktreePath = cwd;
    }
    // Use provider-specific report subdir
    const reportPath = path.join(worktreePath, ".openclaw", provider.reportSubdir(), `${taskId}.json`);
    const task = {
        prompt,
        worktreePath,
        taskId,
        reportPath,
        relevantFiles: parsed.relevantFiles.length > 0 ? parsed.relevantFiles : undefined,
        constraints: parsed.constraints.length > 0 ? parsed.constraints : undefined,
        successCriteria: parsed.successCriteria.length > 0 ? parsed.successCriteria : undefined,
    };
    try {
        writeManifest(taskId, task, worktreePath, reportPath);
        // Use provider-specific AGENTS.md title
        const agentsMd = generateAgentsMd(task, provider.agentsMdTitle());
        fs.writeFileSync(path.join(worktreePath, AGENTS_MD), agentsMd, "utf-8");
    }
    catch (err) {
        console.error("Could not write task files:", err instanceof Error ? err.message : err);
        return 1;
    }
    const timeoutMs = parsed.timeoutMinutes != null
        ? parsed.timeoutMinutes * 60 * 1000
        : undefined;
    // Run using the provider
    const result = await provider.run(prompt, worktreePath, { timeoutMs });
    if (result.exitCode !== 0) {
        const exitCode = result.exitCode ?? 1;
        const stderrMsg = result.stderr ? `: ${result.stderr.trim()}` : "";
        console.error(`${provider.displayName} failed (exit ${exitCode})${stderrMsg}`);
        return exitCode;
    }
    if (outputFormat === "text") {
        result.stdoutLines.forEach((line) => console.log(line));
        return 0;
    }
    // Parse using the provider's parser
    const { finalText } = provider.parseStdout(result.stdoutLines);
    if (finalText)
        console.log(finalText);
    return 0;
}
//# sourceMappingURL=execute.js.map
```

### bin/cli/main.js

```javascript
#!/usr/bin/env node
const args = process.argv.slice(2);
function printHelp() {
    console.log(`
cli-worker - OpenClaw skill for CLI agents in isolated worktrees

Usage:
  cli-worker <command> [options]

Commands:
  execute <prompt>   Run a task with CLI agent
  status <taskId>    Show task status from report (use --provider if task used claude/opencode)
  verify             Verify CLI agent is installed and authenticated
  worktree list      List active worktrees
  worktree remove <taskId>  Remove a worktree
  cleanup [--older-than N]  Remove worktrees older than N hours (default 24)
  --help, -h         Show this help

Providers:
  The skill supports multiple CLI providers:
  - kimi (default)    Kimi CLI
  - claude            Claude Code (Anthropic)
  - opencode          OpenCode CLI

  Use --provider <id> with execute and verify commands.
  Provider resolution order:
  1. --provider flag
  2. OPENCLAW_CLI_PROVIDER environment variable
  3. openclaw.json config (cliWorker.provider or skills["cli-worker"].provider)
  4. Default: kimi

Examples:
  cli-worker verify
  cli-worker verify --provider claude
  cli-worker execute "Reply OK"
  cli-worker execute "Create hello.py" --constraint "Python 3.11"
  cli-worker execute "Create API" --provider claude --timeout 30
  cli-worker status <taskId>
  cli-worker worktree list
  cli-worker cleanup --older-than 24
`);
}
async function main() {
    if (args.length === 0 || args[0] === "--help" || args[0] === "-h") {
        printHelp();
        return 0;
    }
    const cmd = args[0];
    const rest = args.slice(1);
    switch (cmd) {
        case "execute": {
            const { runExecute } = await import("../cli/execute.js");
            return runExecute(rest);
        }
        case "status": {
            const { runStatus } = await import("../cli/status.js");
            return runStatus(rest);
        }
        case "verify": {
            // Check if --provider is in the rest args
            let providerFlag;
            const providerIdx = rest.indexOf("--provider");
            if (providerIdx !== -1 && rest[providerIdx + 1]) {
                providerFlag = rest[providerIdx + 1];
            }
            const { runVerify } = await import("../cli/verify.js");
            return runVerify(providerFlag);
        }
        case "worktree": {
            const { runWorktree } = await import("../cli/worktree.js");
            return runWorktree(rest);
        }
        case "cleanup": {
            const { runCleanup } = await import("../cli/cleanup.js");
            return runCleanup(rest);
        }
        default:
            console.error(`Unknown command: ${cmd}`);
            printHelp();
            return 1;
    }
}
main()
    .then((code) => process.exit(code))
    .catch((err) => {
    console.error(err);
    process.exit(1);
});
export {};
//# sourceMappingURL=main.js.map
```

### bin/cli/status.js

```javascript
import path from "node:path";
import { getConfig } from "../config.js";
import { getProviderFromConfig, isValidProviderId, VALID_PROVIDER_IDS, } from "../providers/index.js";
import { getWorktreeBasePath } from "../worktree/repo.js";
import { parseReport } from "../parser/report.js";
import { resolveTaskIdPath } from "../safe-task-id.js";
function parseStatusArgs(args) {
    let taskId;
    let providerFlag;
    for (let i = 0; i < args.length; i++) {
        if (args[i] === "--provider" && args[i + 1]) {
            providerFlag = args[i + 1];
            i++;
        }
        else if (!args[i].startsWith("--")) {
            taskId = args[i];
        }
    }
    return { taskId, providerFlag };
}
export async function runStatus(args) {
    const { taskId, providerFlag } = parseStatusArgs(args);
    if (!taskId) {
        console.error("Usage: cli-worker status <taskId> [--provider kimi|claude|opencode]");
        return 1;
    }
    if (providerFlag && !isValidProviderId(providerFlag)) {
        console.error(`✗ Unknown provider: ${providerFlag}`);
        console.error(`\nValid providers: ${VALID_PROVIDER_IDS.join(", ")}`);
        return 1;
    }
    const config = getConfig();
    const provider = getProviderFromConfig(config, providerFlag);
    const basePath = getWorktreeBasePath();
    const worktreeDir = resolveTaskIdPath(basePath, taskId);
    if (!worktreeDir) {
        console.error("Invalid taskId: must be alphanumeric and hyphens only (no path traversal).");
        return 1;
    }
    const reportPath = path.join(worktreeDir, ".openclaw", provider.reportSubdir(), `${taskId}.json`);
    try {
        const report = parseReport(reportPath);
        console.log("Task ID:", report.task_id ?? taskId);
        console.log("Status:", report.execution?.status ?? "unknown");
        if (report.execution?.duration_seconds != null) {
            console.log("Duration (s):", report.execution.duration_seconds);
        }
        if (report.artifacts?.test_status) {
            console.log("Tests:", report.artifacts.test_status);
        }
        if (report.artifacts?.files_modified?.length) {
            console.log("Files modified:", report.artifacts.files_modified.join(", "));
        }
        if (report.cognitive_state?.blockers?.length) {
            console.log("Blockers:", report.cognitive_state.blockers.join("; "));
        }
        return 0;
    }
    catch (err) {
        console.error("Status failed:", err instanceof Error ? err.message : err);
        return 1;
    }
}
//# sourceMappingURL=status.js.map
```

### bin/cli/verify.js

```javascript
import { getConfig } from "../config.js";
import { getProviderFromConfig, isValidProviderId, VALID_PROVIDER_IDS, } from "../providers/index.js";
export async function runVerify(cliFlag) {
    // Validate provider flag if provided
    if (cliFlag && !isValidProviderId(cliFlag)) {
        console.error(`✗ Unknown provider: ${cliFlag}`);
        console.error(`\nValid providers: ${VALID_PROVIDER_IDS.join(", ")}`);
        return 1;
    }
    const config = getConfig();
    const provider = getProviderFromConfig(config, cliFlag);
    const result = await Promise.resolve(provider.verify());
    if (result.ok) {
        console.log(`✓ ${provider.displayName} is installed and authenticated.`);
        return 0;
    }
    console.error("✗ Verification failed:", result.reason);
    if (result.detail)
        console.error("\n", result.detail);
    // Provider-specific help messages
    if (provider.id === "kimi") {
        console.error("\nTo fix:\n  1. Run: kimi\n  2. Type: /login\n  3. Complete browser OAuth\n  4. Verify with: cli-worker verify");
    }
    else if (provider.id === "claude") {
        console.error("\nTo fix:\n  1. Install Claude CLI: npm install -g @anthropic-ai/claude-code\n  2. Set API key: export ANTHROPIC_API_KEY=your_key\n  3. Verify with: cli-worker verify --provider claude");
    }
    else if (provider.id === "opencode") {
        console.error("\nTo fix:\n  1. Install OpenCode CLI\n  2. Authenticate: opencode auth login\n  3. Verify with: cli-worker verify --provider opencode");
    }
    return 1;
}
//# sourceMappingURL=verify.js.map
```

### bin/cli/worktree.js

```javascript
import { getRepoPath, getWorktreeBasePath } from "../worktree/repo.js";
import { listWorktrees } from "../worktree/list.js";
import { removeWorktree } from "../worktree/remove.js";
import { resolveTaskIdPath } from "../safe-task-id.js";
export async function runWorktree(args) {
    const sub = args[0];
    if (sub === "list") {
        const cwd = process.cwd();
        const rest = args.slice(1);
        let repoFlag;
        for (let i = 0; i < rest.length; i++) {
            if (rest[i] === "--repo" && rest[i + 1]) {
                repoFlag = rest[i + 1];
                break;
            }
        }
        const repoPath = getRepoPath(cwd, repoFlag);
        const basePath = getWorktreeBasePath();
        try {
            const worktrees = await listWorktrees(repoPath, basePath);
            if (worktrees.length === 0) {
                console.log("No worktrees found.");
                return 0;
            }
            for (const wt of worktrees) {
                console.log(`${wt.taskId ?? "?"}\t${wt.path}`);
            }
            return 0;
        }
        catch (err) {
            const msg = err instanceof Error ? err.message : String(err);
            if (msg.includes("not a git repository") || msg.includes("git")) {
                console.error("Not a git repository. Run from repo root or use --repo <path>.");
            }
            else {
                console.error("Failed to list worktrees:", msg);
            }
            return 1;
        }
    }
    if (sub === "remove") {
        const taskId = args[1];
        if (!taskId) {
            console.error("Usage: cli-worker worktree remove <taskId>");
            return 1;
        }
        const basePath = getWorktreeBasePath();
        const worktreePath = resolveTaskIdPath(basePath, taskId);
        if (!worktreePath) {
            console.error("Invalid taskId: must be alphanumeric and hyphens only (no path traversal).");
            return 1;
        }
        try {
            await removeWorktree(worktreePath);
            console.log(`Removed worktree: ${worktreePath}`);
            return 0;
        }
        catch (err) {
            console.error("Remove failed:", err instanceof Error ? err.message : err);
            return 1;
        }
    }
    console.error("Usage: cli-worker worktree list | remove <taskId>");
    return 1;
}
//# sourceMappingURL=worktree.js.map
```

### bin/config.js

```javascript
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
const DEFAULT_OPENCLAW_JSON = path.join(os.homedir(), ".openclaw", "openclaw.json");
export function getConfigPath() {
    return process.env.OPENCLAW_CONFIG ?? DEFAULT_OPENCLAW_JSON;
}
export function getConfig() {
    const configPath = getConfigPath();
    try {
        if (!fs.existsSync(configPath)) {
            return {};
        }
        const raw = fs.readFileSync(configPath, "utf-8");
        return JSON.parse(raw);
    }
    catch {
        console.error("Config unreadable, using defaults.");
        return {};
    }
}
//# sourceMappingURL=config.js.map
```

### bin/logging.js

```javascript
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
function getLogDir() {
    return (process.env.OPENCLAW_LOG_DIR ?? path.join(os.homedir(), ".openclaw", "logs"));
}
const LOG_FILE = () => path.join(getLogDir(), "cli-worker.log");
const ROTATE_THRESHOLD = 10 * 1024 * 1024; // 10MB
function ensureLogDir() {
    const dir = getLogDir();
    if (!fs.existsSync(dir)) {
        fs.mkdirSync(dir, { recursive: true });
    }
}
function maybeRotate() {
    const file = LOG_FILE();
    if (!fs.existsSync(file))
        return;
    const stat = fs.statSync(file);
    if (stat.size >= ROTATE_THRESHOLD) {
        const rotated = `${file}.${Date.now()}.bak`;
        fs.renameSync(file, rotated);
    }
}
export function log(level, message) {
    ensureLogDir();
    maybeRotate();
    const line = `${new Date().toISOString()} [${level}] ${message}\n`;
    fs.appendFileSync(LOG_FILE(), line, "utf-8");
}
export function logInfo(message) {
    log("INFO", message);
}
export function logError(message) {
    log("ERROR", message);
}
//# sourceMappingURL=logging.js.map
```

### bin/manifest/schema.js

```javascript
export const MANIFEST_PROTOCOL_VERSION = "1.0";
export function validateManifest(obj) {
    if (!obj || typeof obj !== "object")
        return false;
    const m = obj;
    if (m.protocol_version !== MANIFEST_PROTOCOL_VERSION)
        return false;
    if (typeof m.task_id !== "string")
        return false;
    if (!m.context || typeof m.context !== "object")
        return false;
    if (!m.execution_context || typeof m.execution_context !== "object")
        return false;
    const ec = m.execution_context;
    return typeof ec.worktree_path === "string";
}
//# sourceMappingURL=schema.js.map
```

### bin/manifest/write.js

```javascript
import fs from "node:fs";
import path from "node:path";
import { MANIFEST_PROTOCOL_VERSION } from "./schema.js";
const MANIFEST_FILENAME = "task.manifest.json";
const OPENCLAW_DIR = ".openclaw";
export function writeManifest(taskId, task, worktreePath, reportPath) {
    const openclawPath = path.join(worktreePath, OPENCLAW_DIR);
    if (!fs.existsSync(openclawPath)) {
        fs.mkdirSync(openclawPath, { recursive: true });
    }
    const manifest = {
        protocol_version: MANIFEST_PROTOCOL_VERSION,
        task_id: taskId,
        context: {
            relevant_files: task.relevantFiles,
            constraints: task.constraints,
            success_criteria: task.successCriteria,
        },
        execution_context: {
            worktree_path: worktreePath,
            report_path: reportPath ??
                path.join(worktreePath, OPENCLAW_DIR, "kimi-reports", `${taskId}.json`),
        },
    };
    const manifestPath = path.join(openclawPath, MANIFEST_FILENAME);
    fs.writeFileSync(manifestPath, JSON.stringify(manifest, null, 2), "utf-8");
    return manifestPath;
}
//# sourceMappingURL=write.js.map
```

### bin/parser/report.js

```javascript
import fs from "node:fs";
import path from "node:path";
export function parseReport(reportPath) {
    const fullPath = path.resolve(reportPath);
    if (!fs.existsSync(fullPath)) {
        throw new Error(`Report not found: ${fullPath}`);
    }
    const raw = fs.readFileSync(fullPath, "utf-8");
    const data = JSON.parse(raw);
    if (!data || typeof data !== "object") {
        throw new Error("Invalid report: not an object");
    }
    const r = data;
    return {
        protocol_version: typeof r.protocol_version === "string" ? r.protocol_version : undefined,
        task_id: typeof r.task_id === "string" ? r.task_id : undefined,
        execution: r.execution && typeof r.execution === "object"
            ? {
                status: r.execution.status,
                duration_seconds: r.execution
                    .duration_seconds,
                session_id: r.execution
                    .session_id,
            }
            : undefined,
        cognitive_state: r.cognitive_state && typeof r.cognitive_state === "object"
            ? {
                confidence: r.cognitive_state
                    .confidence,
                certainty_level: r.cognitive_state
                    .certainty_level,
                blockers: r.cognitive_state
                    .blockers,
                assumptions: r.cognitive_state
                    .assumptions,
            }
            : undefined,
        artifacts: r.artifacts && typeof r.artifacts === "object"
            ? {
                files_modified: r.artifacts
                    .files_modified,
                files_created: r.artifacts
                    .files_created,
                files_deleted: r.artifacts
                    .files_deleted,
                test_status: r.artifacts
                    .test_status,
                git_sha: r.artifacts.git_sha,
            }
            : undefined,
    };
}
//# sourceMappingURL=report.js.map
```

### bin/parser/stream-json.js

```javascript
/**
 * Parse Kimi stream-json output: one JSON object per line.
 * Find last assistant message and extract last content part with type "text".
 */
function extractTextFromContent(content) {
    if (typeof content === "string")
        return content;
    if (!Array.isArray(content))
        return "";
    let text = "";
    for (const part of content) {
        if (part &&
            typeof part === "object" &&
            part.type === "text" &&
            typeof part.text === "string") {
            text = part.text;
        }
    }
    return text;
}
export function parseStreamJson(lines) {
    const raw = [];
    let lastAssistantText = "";
    for (const line of lines) {
        const trimmed = line.trim();
        if (!trimmed)
            continue;
        try {
            const obj = JSON.parse(trimmed);
            raw.push(obj);
            const msg = obj;
            if (msg.role === "assistant" && msg.content !== undefined) {
                lastAssistantText = extractTextFromContent(msg.content);
            }
        }
        catch {
            // skip non-JSON lines
        }
    }
    return { finalText: lastAssistantText, raw };
}
//# sourceMappingURL=stream-json.js.map
```

### bin/providers/claude.js

```javascript
/**
 * Claude Code CLI Provider implementation.
 *
 * Claude CLI docs: https://docs.anthropic.com/en/docs/claude-code/headless
 * - Command: `claude` (or CLAUDE_CLI_PATH env)
 * - Headless: `claude -p "<prompt>" --output-format stream-json`
 * - Auth: ANTHROPIC_API_KEY environment variable
 * - Output: NDJSON with stream_event/text_delta events
 */
import { spawn, spawnSync } from "node:child_process";
import { createInterface } from "node:readline";
import { sanitizePrompt } from "../sanitize.js";
/**
 * Safe CLI executable path for Claude subprocess calls.
 * Same validation as KIMI_CLI_PATH.
 */
// eslint-disable-next-line no-control-regex
const SAFE_CLI_PATH_REGEX = /^[^\s;|&$`"'<>\x00-\x1f]+$/;
const MAX_LEN = 512;
function getSafeClaudeCliPath() {
    const raw = process.env.CLAUDE_CLI_PATH;
    if (raw == null || raw === "")
        return "claude";
    if (raw.length > MAX_LEN)
        return "claude";
    if (!SAFE_CLI_PATH_REGEX.test(raw))
        return "claude";
    return raw;
}
/**
 * Parse Claude stream-json output.
 * Accumulates text_delta events to form finalText.
 */
export function parseClaudeStreamJson(lines) {
    const raw = [];
    let finalTextBuffer = "";
    for (const line of lines) {
        const trimmed = line.trim();
        if (!trimmed)
            continue;
        try {
            const obj = JSON.parse(trimmed);
            raw.push(obj);
            // Handle stream_event with text_delta
            if (obj.type === "stream_event" &&
                obj.event?.delta?.type === "text_delta") {
                if (typeof obj.event.delta.text === "string") {
                    finalTextBuffer += obj.event.delta.text;
                }
            }
        }
        catch {
            // skip non-JSON lines
        }
    }
    return { finalText: finalTextBuffer, raw };
}
export class ClaudeProvider {
    id = "claude";
    displayName = "Claude Code";
    /**
     * Verify Claude CLI is installed and authenticated.
     * Runs `claude -p "Reply OK"` and checks exit code 0.
     */
    verify() {
        const claudeCmd = getSafeClaudeCliPath();
        // Check for API key in environment for better error messages
        if (!process.env.ANTHROPIC_API_KEY) {
            // Still try to run, but Claude might fail - we let the run result speak
        }
        const result = spawnSync(claudeCmd, ["-p", "Reply OK", "--output-format", "stream-json"], {
            encoding: "utf-8",
            timeout: 30_000,
            stdio: ["pipe", "pipe", "pipe"],
            shell: false,
        });
        if (result.status === 0) {
            return { ok: true };
        }
        const msg = result.error?.message ?? result.stderr?.trim() ?? `exit ${result.status}`;
        // Provide helpful error for missing API key
        if (!process.env.ANTHROPIC_API_KEY && msg.toLowerCase().includes("auth")) {
            return {
                ok: false,
                reason: "auth_failed",
                detail: `Claude CLI authentication failed. Set ANTHROPIC_API_KEY environment variable. Error: ${msg}`,
            };
        }
        return {
            ok: false,
            reason: "run_failed",
            detail: `Claude CLI run failed: ${msg}. Ensure 'claude' is on PATH and ANTHROPIC_API_KEY is set.`,
        };
    }
    /**
     * Run Claude CLI with a prompt.
     * Uses spawn() with an argument array (no shell).
     * Prompt is sanitized before passing.
     */
    run(prompt, cwd, options = {}) {
        const safePrompt = sanitizePrompt(prompt);
        return new Promise((resolve, reject) => {
            const claudeCmd = getSafeClaudeCliPath();
            const args = ["-p", safePrompt, "--output-format", "stream-json"];
            const child = spawn(claudeCmd, args, {
                cwd,
                env: process.env, // Uses ANTHROPIC_API_KEY from environment
                stdio: ["pipe", "pipe", "pipe"],
            });
            const stdoutLines = [];
            const rl = createInterface({ input: child.stdout, crlfDelay: Infinity });
            rl.on("line", (line) => stdoutLines.push(line));
            let stderr = "";
            child.stderr?.on("data", (chunk) => {
                stderr += chunk.toString();
            });
            let timeoutId;
            if (options.timeoutMs && options.timeoutMs > 0) {
                timeoutId = setTimeout(() => {
                    child.kill("SIGTERM");
                    timeoutId = setTimeout(() => child.kill("SIGKILL"), 2000);
                }, options.timeoutMs);
            }
            child.on("error", (err) => {
                if (timeoutId)
                    clearTimeout(timeoutId);
                reject(err);
            });
            child.on("close", (code, signal) => {
                if (timeoutId)
                    clearTimeout(timeoutId);
                resolve({
                    exitCode: code,
                    signal: signal,
                    stdoutLines,
                    stderr,
                });
            });
        });
    }
    /**
     * Parse Claude stream-json output.
     * Accumulates text_delta events.
     */
    parseStdout(lines) {
        return parseClaudeStreamJson(lines);
    }
    /**
     * Get the report subdirectory name.
     */
    reportSubdir() {
        return "claude-reports";
    }
    /**
     * Get the AGENTS.md title.
     */
    agentsMdTitle() {
        return "OpenClaw Claude Worker - Task Instructions";
    }
}
/** Singleton instance */
export const claudeProvider = new ClaudeProvider();
//# sourceMappingURL=claude.js.map
```

### bin/providers/index.js

```javascript
/**
 * Provider registry and resolver.
 * Supports Kimi, Claude Code, and OpenCode CLIs.
 */
import { kimiProvider } from "./kimi.js";
import { claudeProvider } from "./claude.js";
import { opencodeProvider } from "./opencode.js";
/** All valid provider IDs */
export const VALID_PROVIDER_IDS = ["kimi", "claude", "opencode"];
/** Map of provider ID to provider instance */
const providerMap = new Map([
    ["kimi", kimiProvider],
    ["claude", claudeProvider],
    ["opencode", opencodeProvider],
]);
/**
 * Get a provider by ID.
 * @param id - Provider ID (kimi, claude, opencode)
 * @returns The provider instance
 * @throws Error if provider ID is unknown
 */
export function getProvider(id) {
    const provider = providerMap.get(id);
    if (!provider) {
        throw new Error(`Unknown provider: ${id}. Valid providers: ${VALID_PROVIDER_IDS.join(", ")}`);
    }
    return provider;
}
/**
 * Check if a string is a valid provider ID.
 * @param id - String to check
 * @returns True if valid provider ID
 */
export function isValidProviderId(id) {
    return VALID_PROVIDER_IDS.includes(id);
}
/**
 * Resolve provider ID from various sources (in order of precedence):
 * 1. CLI flag (--provider)
 * 2. Environment variable (OPENCLAW_CLI_PROVIDER)
 * 3. Config file (cliWorker.provider or skills['cli-worker'].provider)
 * 4. Default (kimi)
 *
 * @param config - OpenClaw configuration object
 * @param cliFlag - Optional --provider value from CLI args
 * @returns Resolved ProviderId
 */
export function resolveProviderId(config, cliFlag) {
    // 1. CLI flag takes highest precedence
    if (cliFlag && isValidProviderId(cliFlag)) {
        return cliFlag;
    }
    // 2. Environment variable
    const envProvider = process.env.OPENCLAW_CLI_PROVIDER;
    if (envProvider && isValidProviderId(envProvider)) {
        return envProvider;
    }
    // 3. Config file - check both possible locations
    // eslint-disable-next-line @typescript-eslint/no-explicit-any
    const cliWorkerConfig = config.cliWorker;
    if (cliWorkerConfig?.provider &&
        isValidProviderId(cliWorkerConfig.provider)) {
        return cliWorkerConfig.provider;
    }
    // Check skills['cli-worker'] path
    // eslint-disable-next-line @typescript-eslint/no-explicit-any
    const skillsConfig = config.skills;
    const skillConfig = skillsConfig?.["cli-worker"];
    if (skillConfig?.provider && isValidProviderId(skillConfig.provider)) {
        return skillConfig.provider;
    }
    // 4. Default to kimi
    return "kimi";
}
/**
 * Get a provider resolved from configuration.
 * Convenience function that combines resolveProviderId and getProvider.
 *
 * @param config - OpenClaw configuration object
 * @param cliFlag - Optional --provider value from CLI args
 * @returns The resolved provider instance
 */
export function getProviderFromConfig(config, cliFlag) {
    const id = resolveProviderId(config, cliFlag);
    return getProvider(id);
}
export { kimiProvider, claudeProvider, opencodeProvider };
export * from "./types.js";
//# sourceMappingURL=index.js.map
```

### bin/providers/kimi.js

```javascript
/**
 * Kimi CLI Provider implementation.
 * Delegates to existing auth, spawn, and parser modules.
 */
import { verifyAll } from "../auth/verify.js";
import { runKimi } from "../spawn/run.js";
import { parseStreamJson } from "../parser/stream-json.js";
export class KimiProvider {
    id = "kimi";
    displayName = "Kimi CLI";
    /**
     * Verify Kimi CLI is installed and authenticated.
     * Delegates to verifyAll() from auth/verify module.
     */
    verify() {
        return verifyAll();
    }
    /**
     * Run Kimi CLI with a prompt.
     * Delegates to runKimi() from spawn/run module.
     * Sanitization is handled internally by runKimi.
     */
    run(prompt, cwd, options) {
        return runKimi(prompt, cwd, options);
    }
    /**
     * Parse Kimi stream-json output.
     * Delegates to parseStreamJson() from parser/stream-json module.
     */
    parseStdout(lines) {
        return parseStreamJson(lines);
    }
    /**
     * Get the report subdirectory name.
     */
    reportSubdir() {
        return "kimi-reports";
    }
    /**
     * Get the AGENTS.md title.
     */
    agentsMdTitle() {
        return "OpenClaw Kimi Worker - Task Instructions";
    }
}
/** Singleton instance */
export const kimiProvider = new KimiProvider();
//# sourceMappingURL=kimi.js.map
```

### bin/providers/opencode.js

```javascript
/**
 * OpenCode CLI Provider implementation.
 *
 * OpenCode CLI docs: https://open-code.ai/en/docs/cli
 * - Command: `opencode run "<prompt>"`
 * - Headless: `opencode run "message" --format json`
 * - Auth: Credentials in ~/.local/share/opencode/auth.json or via `opencode auth list`
 * - Output: JSON format (schema TBD). For v1, we treat full stdout as finalText if JSON parsing fails.
 */
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import { spawn, spawnSync } from "node:child_process";
import { createInterface } from "node:readline";
import { sanitizePrompt } from "../sanitize.js";
/**
 * Safe CLI executable path for OpenCode subprocess calls.
 * Same validation as KIMI_CLI_PATH.
 */
// eslint-disable-next-line no-control-regex
const SAFE_CLI_PATH_REGEX = /^[^\s;|&$`"'<>\x00-\x1f]+$/;
const MAX_LEN = 512;
function getSafeOpenCodeCliPath() {
    const raw = process.env.OPENCODE_CLI_PATH;
    if (raw == null || raw === "")
        return "opencode";
    if (raw.length > MAX_LEN)
        return "opencode";
    if (!SAFE_CLI_PATH_REGEX.test(raw))
        return "opencode";
    return raw;
}
/**
 * Get OpenCode config directory.
 * Uses ~/.local/share/opencode by default (XDG compliant).
 */
function getOpenCodeConfigDir() {
    const xdgDataHome = process.env.XDG_DATA_HOME;
    if (xdgDataHome) {
        return path.join(xdgDataHome, "opencode");
    }
    return path.join(os.homedir(), ".local", "share", "opencode");
}
/**
 * Parse OpenCode output.
 * Tries to parse JSON events first; if that fails, treats full stdout as finalText.
 *
 * OpenCode's --format json output format is not fully documented.
 * Strategy:
 * 1. Try to parse as NDJSON with text deltas (similar to Claude)
 * 2. Try to extract a final "result" or "message" field
 * 3. Fallback: join all lines as finalText
 */
export function parseOpenCodeOutput(lines) {
    const raw = [];
    const textParts = [];
    for (const line of lines) {
        const trimmed = line.trim();
        if (!trimmed)
            continue;
        try {
            const obj = JSON.parse(trimmed);
            raw.push(obj);
            // Try to extract text from common JSON response patterns
            if (typeof obj === "object" && obj !== null) {
                // Pattern 1: delta.text (event stream like Claude)
                if (obj.delta?.text) {
                    textParts.push(String(obj.delta.text));
                }
                // Pattern 2: content field
                else if (typeof obj.content === "string") {
                    textParts.push(obj.content);
                }
                // Pattern 3: message.content
                else if (obj.message?.content) {
                    textParts.push(String(obj.message.content));
                }
                // Pattern 4: result field
                else if (typeof obj.result === "string") {
                    textParts.push(obj.result);
                }
                // Pattern 5: text field
                else if (typeof obj.text === "string") {
                    textParts.push(obj.text);
                }
            }
        }
        catch {
            // Not JSON - treat as plain text line
            textParts.push(line);
        }
    }
    // If we couldn't extract structured text, join all lines
    const finalText = textParts.length > 0 ? textParts.join("") : lines.join("\n");
    return { finalText, raw };
}
export class OpenCodeProvider {
    id = "opencode";
    displayName = "OpenCode";
    /**
     * Verify OpenCode CLI is installed and authenticated.
     * Checks for auth.json file and optionally runs `opencode auth list`.
     */
    verify() {
        // Check if auth.json exists
        const configDir = getOpenCodeConfigDir();
        const authFile = path.join(configDir, "auth.json");
        const hasAuthFile = fs.existsSync(authFile);
        // Try to run opencode auth list to verify CLI works
        const opencodeCmd = getSafeOpenCodeCliPath();
        const result = spawnSync(opencodeCmd, ["auth", "list"], {
            encoding: "utf-8",
            timeout: 10_000,
            stdio: ["pipe", "pipe", "pipe"],
            shell: false,
        });
        if (result.status === 0) {
            return { ok: true };
        }
        // If auth list failed, provide helpful error
        const msg = result.error?.message ?? result.stderr?.trim() ?? `exit ${result.status}`;
        if (!hasAuthFile) {
            return {
                ok: false,
                reason: "auth_missing",
                detail: `OpenCode auth file not found at ${authFile}. Run 'opencode auth login' to authenticate.`,
            };
        }
        return {
            ok: false,
            reason: "run_failed",
            detail: `OpenCode CLI verification failed: ${msg}. Ensure 'opencode' is on PATH and authenticated.`,
        };
    }
    /**
     * Run OpenCode CLI with a prompt.
     * Uses spawn() with an argument array (no shell).
     * Prompt is sanitized before passing.
     *
     * Command: opencode run "<prompt>" --format json
     */
    run(prompt, cwd, options = {}) {
        const safePrompt = sanitizePrompt(prompt);
        return new Promise((resolve, reject) => {
            const opencodeCmd = getSafeOpenCodeCliPath();
            // opencode uses 'run' subcommand, not '-p' flag
            const args = ["run", safePrompt, "--format", "json"];
            const child = spawn(opencodeCmd, args, {
                cwd,
                env: process.env,
                stdio: ["pipe", "pipe", "pipe"],
            });
            const stdoutLines = [];
            const rl = createInterface({ input: child.stdout, crlfDelay: Infinity });
            rl.on("line", (line) => stdoutLines.push(line));
            let stderr = "";
            child.stderr?.on("data", (chunk) => {
                stderr += chunk.toString();
            });
            let timeoutId;
            if (options.timeoutMs && options.timeoutMs > 0) {
                timeoutId = setTimeout(() => {
                    child.kill("SIGTERM");
                    timeoutId = setTimeout(() => child.kill("SIGKILL"), 2000);
                }, options.timeoutMs);
            }
            child.on("error", (err) => {
                if (timeoutId)
                    clearTimeout(timeoutId);
                reject(err);
            });
            child.on("close", (code, signal) => {
                if (timeoutId)
                    clearTimeout(timeoutId);
                resolve({
                    exitCode: code,
                    signal: signal,
                    stdoutLines,
                    stderr,
                });
            });
        });
    }
    /**
     * Parse OpenCode output.
     * Handles JSON format if available, otherwise treats as plain text.
     */
    parseStdout(lines) {
        return parseOpenCodeOutput(lines);
    }
    /**
     * Get the report subdirectory name.
     */
    reportSubdir() {
        return "opencode-reports";
    }
    /**
     * Get the AGENTS.md title.
     */
    agentsMdTitle() {
        return "OpenClaw OpenCode Worker - Task Instructions";
    }
}
/** Singleton instance */
export const opencodeProvider = new OpenCodeProvider();
//# sourceMappingURL=opencode.js.map
```

### bin/providers/types.js

```javascript
/**
 * Provider abstraction for CLI worker.
 * Supports Kimi, Claude Code, and OpenCode CLIs.
 */
export {};
//# sourceMappingURL=types.js.map
```

### bin/safe-cli-path.js

```javascript
/**
 * Safe CLI executable path for subprocess calls. Prevents abuse when
 * KIMI_CLI_PATH (or similar) is set by an untrusted environment.
 * Must not contain shell metacharacters or spaces; used with spawn(..., { shell: false }).
 */
// eslint-disable-next-line no-control-regex
const SAFE_CLI_PATH_REGEX = /^[^\s;|&$`"'<>\x00-\x1f]+$/;
const MAX_LEN = 512;
export function getSafeKimiCliPath() {
    const raw = process.env.KIMI_CLI_PATH;
    if (raw == null || raw === "")
        return "kimi";
    if (raw.length > MAX_LEN)
        return "kimi";
    if (!SAFE_CLI_PATH_REGEX.test(raw))
        return "kimi";
    return raw;
}
//# sourceMappingURL=safe-cli-path.js.map
```

### bin/safe-task-id.js

```javascript
import path from "node:path";
/**
 * TaskIds are generated as UUIDs (execute.ts) or single path segments from
 * git worktree list. Reject anything that could be path traversal.
 * Allowed: alphanumeric and hyphens only, 1–200 chars (UUID is 36).
 */
const SAFE_TASK_ID_REGEX = /^[a-zA-Z0-9][a-zA-Z0-9-]{0,199}$/;
export function isSafeTaskId(taskId) {
    if (typeof taskId !== "string" || taskId.length === 0)
        return false;
    return SAFE_TASK_ID_REGEX.test(taskId);
}
/**
 * Resolve basePath + taskId and ensure the result is under basePath (no path
 * traversal). Returns the resolved path or null if invalid.
 */
export function resolveTaskIdPath(basePath, taskId) {
    if (!isSafeTaskId(taskId))
        return null;
    const base = path.resolve(basePath);
    const resolved = path.resolve(base, taskId);
    const baseWithSep = base.endsWith(path.sep) ? base : base + path.sep;
    if (resolved !== base && !resolved.startsWith(baseWithSep))
        return null;
    return resolved;
}
//# sourceMappingURL=safe-task-id.js.map
```

### bin/sanitize.js

```javascript
/**
 * Shared prompt sanitization for all CLI providers.
 * Prevents argument injection and control sequence attacks.
 *
 * Security:
 * - Strips null bytes (can truncate argv in C-style parsers).
 * - Replaces other C0 control chars (except tab, newline, CR) with space
 *   so downstream cannot be confused by control sequences.
 *
 * All providers must use this before passing prompts to spawn().
 */
/**
 * Sanitize prompt before passing to subprocess.
 * - Strips null bytes (\0).
 * - Replaces other C0 control characters (except tab \t, newline \n, carriage return \r) with space.
 *
 * Used with spawn() with an array of args (no shell), so the prompt is a single
 * argument; this is defense-in-depth.
 */
export function sanitizePrompt(prompt) {
    return (prompt
        .replace(/\0/g, "")
        // eslint-disable-next-line no-control-regex
        .replace(/[\x01-\x08\x0b\x0c\x0e-\x1f]/g, " "));
}
//# sourceMappingURL=sanitize.js.map
```

### bin/spawn/run.js

```javascript
import { spawn } from "node:child_process";
import { createInterface } from "node:readline";
import { getSafeKimiCliPath } from "../safe-cli-path.js";
import { sanitizePrompt } from "../sanitize.js";
// Re-export sanitizePrompt for backward compatibility with existing tests
export { sanitizePrompt };
/**
 * Run Kimi CLI with prompt, capture stdout line-by-line.
 * Uses spawn() with an argument array (no shell) so the prompt is passed as
 * a single argv; prompt is sanitized to remove null bytes and control chars.
 */
export function runKimi(prompt, cwd, options = {}) {
    const safePrompt = sanitizePrompt(prompt);
    return new Promise((resolve, reject) => {
        const kimiCmd = getSafeKimiCliPath();
        const args = ["--print", "-p", safePrompt, "--output-format=stream-json"];
        const child = spawn(kimiCmd, args, {
            cwd,
            env: { ...process.env, KIMI_NO_BROWSER: "1" },
            stdio: ["pipe", "pipe", "pipe"],
        });
        const stdoutLines = [];
        const rl = createInterface({ input: child.stdout, crlfDelay: Infinity });
        rl.on("line", (line) => stdoutLines.push(line));
        let stderr = "";
        child.stderr?.on("data", (chunk) => {
            stderr += chunk.toString();
        });
        let timeoutId;
        if (options.timeoutMs && options.timeoutMs > 0) {
            timeoutId = setTimeout(() => {
                child.kill("SIGTERM");
                timeoutId = setTimeout(() => child.kill("SIGKILL"), 2000);
            }, options.timeoutMs);
        }
        child.on("error", (err) => {
            if (timeoutId)
                clearTimeout(timeoutId);
            reject(err);
        });
        child.on("close", (code, signal) => {
            if (timeoutId)
                clearTimeout(timeoutId);
            resolve({
                exitCode: code,
                signal: signal,
                stdoutLines,
                stderr,
            });
        });
    });
}
//# sourceMappingURL=run.js.map
```

### bin/templates/agents-md.js

```javascript
const DEFAULT_TITLE = "OpenClaw Kimi Worker - Task Instructions";
export function generateAgentsMd(task, title = DEFAULT_TITLE) {
    const lines = [
        `# ${title}`,
        "",
        "Execute the assigned task in this worktree. Report when done.",
        "",
        "## Task",
        task.prompt,
        "",
    ];
    if (task.relevantFiles?.length) {
        lines.push("## Relevant Files", "");
        for (const f of task.relevantFiles) {
            lines.push(`- ${f}`);
        }
        lines.push("");
    }
    if (task.constraints?.length) {
        lines.push("## Constraints", "");
        for (const c of task.constraints) {
            lines.push(`- ${c}`);
        }
        lines.push("");
    }
    if (task.successCriteria?.length) {
        lines.push("## Success Criteria (verify before completing)", "");
        for (const s of task.successCriteria) {
            lines.push(`- [ ] ${s}`);
        }
        lines.push("");
    }
    lines.push("## Working Directory", "", task.worktreePath, "");
    if (task.reportPath) {
        lines.push("## Report (required)", "", `When complete, write a JSON report to: \`${task.reportPath}\``, "", "Report must include:", "- execution.status: completed | failed | blocked", "- artifacts.files_modified, files_created, files_deleted", "- artifacts.test_status: passed | failed | skipped", "- cognitive_state.blockers: array of blocking issues (if any)", "");
    }
    return lines.join("\n");
}
//# sourceMappingURL=agents-md.js.map
```

### bin/types.js

```javascript
export {};
//# sourceMappingURL=types.js.map
```

### bin/worktree/create.js

```javascript
import { spawnSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { isSafeTaskId } from "../safe-task-id.js";
import { getWorktreeBasePath } from "./repo.js";
export async function createWorktree(repoPath, taskId, baseBranch = "HEAD") {
    if (!isSafeTaskId(taskId)) {
        throw new Error("Invalid taskId: alphanumeric and hyphens only");
    }
    const basePath = getWorktreeBasePath();
    const worktreeBase = path.join(basePath, taskId);
    if (fs.existsSync(worktreeBase)) {
        throw new Error(`Worktree already exists: ${worktreeBase}`);
    }
    // Use spawnSync with array (no shell) to prevent injection from config-derived basePath or branch names
    const branchName = `openclaw/${taskId}`;
    const result = spawnSync("git", ["worktree", "add", "-b", branchName, worktreeBase, baseBranch], { cwd: repoPath, encoding: "utf-8" });
    if (result.status !== 0) {
        const msg = result.stderr?.trim() || result.error?.message || `exit ${result.status}`;
        throw new Error(`git worktree add failed: ${msg}`);
    }
    return worktreeBase;
}
//# sourceMappingURL=create.js.map
```

### bin/worktree/list.js

```javascript
import { execSync } from "node:child_process";
import path from "node:path";
/**
 * Parse output of `git worktree list` and return worktrees under basePath.
 */
export function parseWorktreeListOutput(output, basePath, repoPath) {
    const lines = output.trim().split("\n");
    const result = [];
    const normalizedBase = path.resolve(basePath) + path.sep;
    for (const line of lines) {
        const worktreePath = line.split(/\s+/)[0];
        if (!worktreePath)
            continue;
        const resolved = path.isAbsolute(worktreePath)
            ? path.resolve(worktreePath)
            : path.resolve(repoPath, worktreePath);
        if (!resolved.startsWith(normalizedBase))
            continue;
        const relative = path.relative(basePath, resolved);
        const taskId = relative.split(path.sep)[0] || null;
        result.push({ path: resolved, taskId });
    }
    return result;
}
export async function listWorktrees(repoPath, basePath) {
    const out = execSync("git worktree list", {
        cwd: repoPath,
        encoding: "utf-8",
    });
    return parseWorktreeListOutput(out, basePath, repoPath);
}
//# sourceMappingURL=list.js.map
```

### bin/worktree/remove.js

```javascript
import fs from "node:fs";
import { execSync } from "node:child_process";
/**
 * Remove a worktree. Run from inside the worktree: git worktree remove --force .
 */
export async function removeWorktree(worktreePath) {
    if (!fs.existsSync(worktreePath)) {
        throw new Error("Worktree path does not exist or already removed");
    }
    try {
        execSync("git worktree remove --force .", {
            cwd: worktreePath,
            encoding: "utf-8",
        });
    }
    catch (err) {
        const msg = err instanceof Error ? err.message : String(err);
        throw new Error(`Could not remove worktree: ${msg}`);
    }
}
//# sourceMappingURL=remove.js.map
```

### bin/worktree/repo.js

```javascript
import path from "node:path";
import os from "node:os";
import { getConfig } from "../config.js";
/**
 * Detect repo path from cwd or --repo flag. Default: process.cwd().
 */
export function getRepoPath(cwd, repoFlag) {
    if (repoFlag)
        return path.resolve(cwd, repoFlag);
    return cwd;
}
const DEFAULT_WORKTREE_BASE = "~/.openclaw/worktrees/kimi";
export function getWorktreeBasePath() {
    const config = getConfig();
    const base = config.worktree?.basePath ?? DEFAULT_WORKTREE_BASE;
    if (typeof base !== "string")
        return DEFAULT_WORKTREE_BASE;
    if (base.startsWith("~/")) {
        return path.join(os.homedir(), base.slice(2));
    }
    return base;
}
//# sourceMappingURL=repo.js.map
```

### package.json

```json
{
  "name": "@sqncr/openclaw-cli-agent-skill",
  "version": "0.3.0",
  "description": "OpenClaw skill that delegates coding tasks to Kimi CLI agents in isolated git worktrees",
  "type": "module",
  "main": "bin/cli/main.js",
  "bin": {
    "cli-worker": "bin/cli/main.js"
  },
  "files": ["bin", "skills", "scripts", "SECURITY.md"],
  "scripts": {
    "build": "tsc",
    "prepare": "npm run build",
    "install-skill": "node scripts/install-skill.js",
    "test": "npm run build && node --test 'tests/unit/**/*.test.js'",
    "test:unit": "npm run build && node --test 'tests/unit/**/*.test.js'",
    "test:integration": "npm run build && node --test 'tests/integration/**/*.test.js'",
    "lint": "eslint src --ext .ts && prettier -c src"
  },
  "engines": {
    "node": ">=18"
  },
  "keywords": ["openclaw", "kimi", "cli", "skill"],
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "git+https://github.com/quratus/openclaw_cli_agent_skill.git"
  },
  "homepage": "https://github.com/quratus/openclaw_cli_agent_skill#readme",
  "bugs": { "url": "https://github.com/quratus/openclaw_cli_agent_skill/issues" },
  "publishConfig": { "access": "public" },
  "devDependencies": {
    "@types/node": "^20.10.0",
    "@typescript-eslint/eslint-plugin": "^6.19.0",
    "@typescript-eslint/parser": "^6.19.0",
    "eslint": "^8.56.0",
    "prettier": "^3.2.0",
    "typescript": "^5.3.0"
  }
}
```

### src/auth/verify.ts

```typescript
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import { spawnSync } from "node:child_process";
import { getSafeKimiCliPath } from "../safe-cli-path.js";

function getKimiHome(): string {
  return process.env.KIMI_HOME ?? path.join(os.homedir(), ".kimi");
}

function getConfigPath(): string {
  return path.join(getKimiHome(), "config.toml");
}

function getCredentialsDir(): string {
  return path.join(getKimiHome(), "credentials");
}

export interface VerifyResult {
  ok: boolean;
  reason?: string;
  detail?: string;
}

/**
 * Check that ~/.kimi/config.toml exists.
 */
export function verifyConfigExists(): VerifyResult {
  const configPath = getConfigPath();
  if (!fs.existsSync(configPath)) {
    return {
      ok: false,
      reason: "config_missing",
      detail: `Kimi config not found at ${configPath}. Run 'kimi' then '/login' to authenticate.`,
    };
  }
  return { ok: true };
}

/**
 * Check that credentials exist: ~/.kimi/credentials/ (or OAuth key path from config).
 * For simplicity we check credentials dir exists; config may point to a different path later.
 */
export function verifyCredentials(): VerifyResult {
  const configOk = verifyConfigExists();
  if (!configOk.ok) return configOk;

  const credentialsDir = getCredentialsDir();
  if (fs.existsSync(credentialsDir)) {
    const entries = fs.readdirSync(credentialsDir, { withFileTypes: true });
    const hasFile = entries.some((e) => e.isFile());
    if (hasFile) return { ok: true };
  }

  const kimiHome = getKimiHome();
  const keyPaths = [
    path.join(kimiHome, "credentials", "kimi-code.json"),
    path.join(kimiHome, "token"),
  ];
  for (const p of keyPaths) {
    if (fs.existsSync(p)) return { ok: true };
  }

  return {
    ok: false,
    reason: "credentials_missing",
    detail: `No credentials found in ${credentialsDir}. Run 'kimi' then '/login' to authenticate.`,
  };
}

/**
 * Run `kimi --print -p "Reply OK"` and check exit code 0.
 * Uses spawnSync with an argument array (no shell) so KIMI_CLI_PATH cannot be abused.
 */
export function verifyKimiRun(): VerifyResult {
  const credsOk = verifyCredentials();
  if (!credsOk.ok) return credsOk;

  const kimiCmd = getSafeKimiCliPath();
  const result = spawnSync(kimiCmd, ["--print", "-p", "Reply OK"], {
    encoding: "utf-8",
    timeout: 30_000,
    stdio: ["pipe", "pipe", "pipe"],
    shell: false,
  });
  if (result.status === 0) return { ok: true };
  const msg =
    result.error?.message ?? result.stderr?.trim() ?? `exit ${result.status}`;
  return {
    ok: false,
    reason: "run_failed",
    detail: `Kimi CLI run failed: ${msg}. Ensure 'kimi' is on PATH and authenticated.`,
  };
}

export function verifyAll(): VerifyResult {
  const config = verifyConfigExists();
  if (!config.ok) return config;
  const creds = verifyCredentials();
  if (!creds.ok) return creds;
  return verifyKimiRun();
}
```

### src/cleanup/run.ts

```typescript
import fs from "node:fs";
import { listWorktrees } from "../worktree/list.js";
import { removeWorktree } from "../worktree/remove.js";

export interface CleanupResult {
  removed: number;
  failures: string[];
}

/**
 * List worktrees under basePath, remove those older than olderThanHours (by dir mtime).
 * Returns number of worktrees removed and any failure messages.
 */
export async function cleanupWorktrees(
  repoPath: string,
  basePath: string,
  olderThanHours: number
): Promise<CleanupResult> {
  const worktrees = await listWorktrees(repoPath, basePath);
  const cutoff = Date.now() - olderThanHours * 60 * 60 * 1000;
  let removed = 0;
  const failures: string[] = [];

  for (const wt of worktrees) {
    try {
      const stat = fs.statSync(wt.path);
      if (stat.mtimeMs < cutoff) {
        await removeWorktree(wt.path);
        removed++;
      }
    } catch (err) {
      const msg = err instanceof Error ? err.message : String(err);
      failures.push(`Failed to remove ${wt.path}: ${msg}`);
    }
  }

  return { removed, failures };
}
```

### src/cli/cleanup.ts

```typescript
import { getRepoPath, getWorktreeBasePath } from "../worktree/repo.js";
import { cleanupWorktrees } from "../cleanup/run.js";
import { logInfo } from "../logging.js";

const DEFAULT_OLDER_THAN_HOURS = 24;

export async function runCleanup(args: string[]): Promise<number> {
  let olderThanHours = DEFAULT_OLDER_THAN_HOURS;
  const cwd = process.cwd();
  let repoPath = cwd;
  let repoFlag: string | undefined;

  for (let i = 0; i < args.length; i++) {
    if (args[i] === "--older-than" && args[i + 1]) {
      const n = parseInt(args[i + 1], 10);
      if (Number.isFinite(n) && n > 0) olderThanHours = n;
      i++;
    }
    if (args[i] === "--repo" && args[i + 1]) {
      repoFlag = args[i + 1];
      i++;
    }
  }
  repoPath = getRepoPath(cwd, repoFlag);

  const basePath = getWorktreeBasePath();
  try {
    const { removed, failures } = await cleanupWorktrees(
      repoPath,
      basePath,
      olderThanHours
    );
    logInfo(
      `cleanup: removed ${removed} worktree(s) older than ${olderThanHours}h`
    );
    if (removed > 0) console.log(`Removed ${removed} worktree(s).`);
    for (const failure of failures) {
      console.error(failure);
    }
    return failures.length > 0 ? 1 : 0;
  } catch (err) {
    console.error("Cleanup failed:", err instanceof Error ? err.message : err);
    return 1;
  }
}
```

### src/cli/execute.ts

```typescript
import fs from "node:fs";
import path from "node:path";
import { randomUUID } from "node:crypto";
import { getConfig } from "../config.js";
import {
  getProviderFromConfig,
  isValidProviderId,
  VALID_PROVIDER_IDS,
} from "../providers/index.js";
import type { CLIProvider } from "../providers/types.js";
import { generateAgentsMd } from "../templates/agents-md.js";
import { writeManifest } from "../manifest/write.js";
import { getRepoPath } from "../worktree/repo.js";
import { createWorktree } from "../worktree/create.js";
import type { TaskInput } from "../types.js";

function isGitRepo(dir: string): boolean {
  const gitDir = path.join(dir, ".git");
  return fs.existsSync(gitDir) && fs.statSync(gitDir).isDirectory();
}

interface ParsedArgs {
  prompt: string;
  outputFormat: "text" | "json";
  cwd: string;
  repoFlag?: string;
  timeoutMinutes?: number;
  constraints: string[];
  successCriteria: string[];
  relevantFiles: string[];
  providerFlag?: string;
}

function parseArgs(args: string[]): ParsedArgs {
  let prompt = "";
  let outputFormat: "text" | "json" = "json";
  const cwd = process.cwd();
  let repoFlag: string | undefined;
  let timeoutMinutes: number | undefined;
  const constraints: string[] = [];
  const successCriteria: string[] = [];
  let relevantFiles: string[] = [];
  let providerFlag: string | undefined;

  for (let i = 0; i < args.length; i++) {
    if (args[i] === "--repo" && args[i + 1]) {
      repoFlag = args[i + 1];
      i++;
      continue;
    }
    if (args[i] === "--timeout" && args[i + 1]) {
      timeoutMinutes = parseInt(args[i + 1], 10);
      if (!Number.isFinite(timeoutMinutes) || timeoutMinutes < 1)
        timeoutMinutes = undefined;
      i++;
      continue;
    }
    if (args[i] === "--output-format" && args[i + 1]) {
      const fmt = args[i + 1];
      outputFormat = fmt === "text" ? "text" : "json";
      i++;
      continue;
    }
    if (args[i] === "--constraint" && args[i + 1]) {
      constraints.push(args[i + 1]);
      i++;
      continue;
    }
    if (args[i] === "--success" && args[i + 1]) {
      successCriteria.push(args[i + 1]);
      i++;
      continue;
    }
    if (args[i] === "--files" && args[i + 1]) {
      relevantFiles = args[i + 1]
        .split(",")
        .map((s) => s.trim())
        .filter(Boolean);
      i++;
      continue;
    }
    if (args[i] === "--provider" && args[i + 1]) {
      providerFlag = args[i + 1];
      i++;
      continue;
    }
    if (!args[i].startsWith("--")) {
      prompt = args[i];
      break;
    }
  }

  return {
    prompt,
    outputFormat,
    cwd,
    repoFlag,
    timeoutMinutes,
    constraints,
    successCriteria,
    relevantFiles,
    providerFlag,
  };
}

const AGENTS_MD = "AGENTS.md";

export async function runExecute(args: string[]): Promise<number> {
  const parsed = parseArgs(args);
  const { prompt, outputFormat, cwd, providerFlag } = parsed;

  if (!prompt) {
    console.error(
      'Usage: cli-worker execute "<prompt>" [--output-format text|json] [--constraint "X"] [--success "Y"] [--files "path1,path2"] [--provider kimi|claude|opencode]'
    );
    return 1;
  }

  // Validate provider flag if provided
  if (providerFlag && !isValidProviderId(providerFlag)) {
    console.error(`✗ Unknown provider: ${providerFlag}`);
    console.error(`\nValid providers: ${VALID_PROVIDER_IDS.join(", ")}`);
    return 1;
  }

  // Get config and resolve provider
  const config = getConfig();
  const provider: CLIProvider = getProviderFromConfig(config, providerFlag);

  // Verify provider is authenticated
  const auth = await Promise.resolve(provider.verify());
  if (!auth.ok) {
    console.error("✗", auth.detail ?? auth.reason);
    return 1;
  }

  const taskId = randomUUID();
  const repoPath = getRepoPath(cwd, parsed.repoFlag);
  let worktreePath: string;
  if (isGitRepo(repoPath)) {
    try {
      worktreePath = await createWorktree(repoPath, taskId);
    } catch (err) {
      console.error(
        "Failed to create worktree:",
        err instanceof Error ? err.message : err
      );
      return 1;
    }
  } else {
    worktreePath = cwd;
  }

  // Use provider-specific report subdir
  const reportPath = path.join(
    worktreePath,
    ".openclaw",
    provider.reportSubdir(),
    `${taskId}.json`
  );

  const task: TaskInput = {
    prompt,
    worktreePath,
    taskId,
    reportPath,
    relevantFiles:
      parsed.relevantFiles.length > 0 ? parsed.relevantFiles : undefined,
    constraints: parsed.constraints.length > 0 ? parsed.constraints : undefined,
    successCriteria:
      parsed.successCriteria.length > 0 ? parsed.successCriteria : undefined,
  };

  try {
    writeManifest(taskId, task, worktreePath, reportPath);
    // Use provider-specific AGENTS.md title
    const agentsMd = generateAgentsMd(task, provider.agentsMdTitle());
    fs.writeFileSync(path.join(worktreePath, AGENTS_MD), agentsMd, "utf-8");
  } catch (err) {
    console.error(
      "Could not write task files:",
      err instanceof Error ? err.message : err
    );
    return 1;
  }

  const timeoutMs =
    parsed.timeoutMinutes != null
      ? parsed.timeoutMinutes * 60 * 1000
      : undefined;

  // Run using the provider
  const result = await provider.run(prompt, worktreePath, { timeoutMs });

  if (result.exitCode !== 0) {
    const exitCode = result.exitCode ?? 1;
    const stderrMsg = result.stderr ? `: ${result.stderr.trim()}` : "";
    console.error(
      `${provider.displayName} failed (exit ${exitCode})${stderrMsg}`
    );
    return exitCode;
  }

  if (outputFormat === "text") {
    result.stdoutLines.forEach((line) => console.log(line));
    return 0;
  }

  // Parse using the provider's parser
  const { finalText } = provider.parseStdout(result.stdoutLines);
  if (finalText) console.log(finalText);
  return 0;
}
```

### src/cli/main.ts

```typescript
#!/usr/bin/env node

const args = process.argv.slice(2);

function printHelp(): void {
  console.log(`
cli-worker - OpenClaw skill for CLI agents in isolated worktrees

Usage:
  cli-worker <command> [options]

Commands:
  execute <prompt>   Run a task with CLI agent
  status <taskId>    Show task status from report (use --provider if task used claude/opencode)
  verify             Verify CLI agent is installed and authenticated
  worktree list      List active worktrees
  worktree remove <taskId>  Remove a worktree
  cleanup [--older-than N]  Remove worktrees older than N hours (default 24)
  --help, -h         Show this help

Providers:
  The skill supports multiple CLI providers:
  - kimi (default)    Kimi CLI
  - claude            Claude Code (Anthropic)
  - opencode          OpenCode CLI

  Use --provider <id> with execute and verify commands.
  Provider resolution order:
  1. --provider flag
  2. OPENCLAW_CLI_PROVIDER environment variable
  3. openclaw.json config (cliWorker.provider or skills["cli-worker"].provider)
  4. Default: kimi

Examples:
  cli-worker verify
  cli-worker verify --provider claude
  cli-worker execute "Reply OK"
  cli-worker execute "Create hello.py" --constraint "Python 3.11"
  cli-worker execute "Create API" --provider claude --timeout 30
  cli-worker status <taskId>
  cli-worker worktree list
  cli-worker cleanup --older-than 24
`);
}

async function main(): Promise<number> {
  if (args.length === 0 || args[0] === "--help" || args[0] === "-h") {
    printHelp();
    return 0;
  }

  const cmd = args[0];
  const rest = args.slice(1);

  switch (cmd) {
    case "execute": {
      const { runExecute } = await import("../cli/execute.js");
      return runExecute(rest);
    }
    case "status": {
      const { runStatus } = await import("../cli/status.js");
      return runStatus(rest);
    }
    case "verify": {
      // Check if --provider is in the rest args
      let providerFlag: string | undefined;
      const providerIdx = rest.indexOf("--provider");
      if (providerIdx !== -1 && rest[providerIdx + 1]) {
        providerFlag = rest[providerIdx + 1];
      }
      const { runVerify } = await import("../cli/verify.js");
      return runVerify(providerFlag);
    }
    case "worktree": {
      const { runWorktree } = await import("../cli/worktree.js");
      return runWorktree(rest);
    }
    case "cleanup": {
      const { runCleanup } = await import("../cli/cleanup.js");
      return runCleanup(rest);
    }
    default:
      console.error(`Unknown command: ${cmd}`);
      printHelp();
      return 1;
  }
}

main()
  .then((code) => process.exit(code))
  .catch((err) => {
    console.error(err);
    process.exit(1);
  });
```

### src/cli/status.ts

```typescript
import path from "node:path";
import { getConfig } from "../config.js";
import {
  getProviderFromConfig,
  isValidProviderId,
  VALID_PROVIDER_IDS,
} from "../providers/index.js";
import { getWorktreeBasePath } from "../worktree/repo.js";
import { parseReport } from "../parser/report.js";
import { resolveTaskIdPath } from "../safe-task-id.js";

function parseStatusArgs(args: string[]): {
  taskId?: string;
  providerFlag?: string;
} {
  let taskId: string | undefined;
  let providerFlag: string | undefined;
  for (let i = 0; i < args.length; i++) {
    if (args[i] === "--provider" && args[i + 1]) {
      providerFlag = args[i + 1];
      i++;
    } else if (!args[i].startsWith("--")) {
      taskId = args[i];
    }
  }
  return { taskId, providerFlag };
}

export async function runStatus(args: string[]): Promise<number> {
  const { taskId, providerFlag } = parseStatusArgs(args);
  if (!taskId) {
    console.error(
      "Usage: cli-worker status <taskId> [--provider kimi|claude|opencode]"
    );
    return 1;
  }

  if (providerFlag && !isValidProviderId(providerFlag)) {
    console.error(`✗ Unknown provider: ${providerFlag}`);
    console.error(`\nValid providers: ${VALID_PROVIDER_IDS.join(", ")}`);
    return 1;
  }

  const config = getConfig();
  const provider = getProviderFromConfig(config, providerFlag);

  const basePath = getWorktreeBasePath();
  const worktreeDir = resolveTaskIdPath(basePath, taskId);
  if (!worktreeDir) {
    console.error(
      "Invalid taskId: must be alphanumeric and hyphens only (no path traversal)."
    );
    return 1;
  }
  const reportPath = path.join(
    worktreeDir,
    ".openclaw",
    provider.reportSubdir(),
    `${taskId}.json`
  );

  try {
    const report = parseReport(reportPath);
    console.log("Task ID:", report.task_id ?? taskId);
    console.log("Status:", report.execution?.status ?? "unknown");
    if (report.execution?.duration_seconds != null) {
      console.log("Duration (s):", report.execution.duration_seconds);
    }
    if (report.artifacts?.test_status) {
      console.log("Tests:", report.artifacts.test_status);
    }
    if (report.artifacts?.files_modified?.length) {
      console.log(
        "Files modified:",
        report.artifacts.files_modified.join(", ")
      );
    }
    if (report.cognitive_state?.blockers?.length) {
      console.log("Blockers:", report.cognitive_state.blockers.join("; "));
    }
    return 0;
  } catch (err) {
    console.error("Status failed:", err instanceof Error ? err.message : err);
    return 1;
  }
}
```

### src/cli/verify.ts

```typescript
import { getConfig } from "../config.js";
import {
  getProviderFromConfig,
  isValidProviderId,
  VALID_PROVIDER_IDS,
} from "../providers/index.js";

export async function runVerify(cliFlag?: string): Promise<number> {
  // Validate provider flag if provided
  if (cliFlag && !isValidProviderId(cliFlag)) {
    console.error(`✗ Unknown provider: ${cliFlag}`);
    console.error(`\nValid providers: ${VALID_PROVIDER_IDS.join(", ")}`);
    return 1;
  }

  const config = getConfig();
  const provider = getProviderFromConfig(config, cliFlag);

  const result = await Promise.resolve(provider.verify());

  if (result.ok) {
    console.log(`✓ ${provider.displayName} is installed and authenticated.`);
    return 0;
  }

  console.error("✗ Verification failed:", result.reason);
  if (result.detail) console.error("\n", result.detail);

  // Provider-specific help messages
  if (provider.id === "kimi") {
    console.error(
      "\nTo fix:\n  1. Run: kimi\n  2. Type: /login\n  3. Complete browser OAuth\n  4. Verify with: cli-worker verify"
    );
  } else if (provider.id === "claude") {
    console.error(
      "\nTo fix:\n  1. Install Claude CLI: npm install -g @anthropic-ai/claude-code\n  2. Set API key: export ANTHROPIC_API_KEY=your_key\n  3. Verify with: cli-worker verify --provider claude"
    );
  } else if (provider.id === "opencode") {
    console.error(
      "\nTo fix:\n  1. Install OpenCode CLI\n  2. Authenticate: opencode auth login\n  3. Verify with: cli-worker verify --provider opencode"
    );
  }

  return 1;
}
```

### src/cli/worktree.ts

```typescript
import { getRepoPath, getWorktreeBasePath } from "../worktree/repo.js";
import { listWorktrees } from "../worktree/list.js";
import { removeWorktree } from "../worktree/remove.js";
import { resolveTaskIdPath } from "../safe-task-id.js";

export async function runWorktree(args: string[]): Promise<number> {
  const sub = args[0];
  if (sub === "list") {
    const cwd = process.cwd();
    const rest = args.slice(1);
    let repoFlag: string | undefined;
    for (let i = 0; i < rest.length; i++) {
      if (rest[i] === "--repo" && rest[i + 1]) {
        repoFlag = rest[i + 1];
        break;
      }
    }
    const repoPath = getRepoPath(cwd, repoFlag);
    const basePath = getWorktreeBasePath();
    try {
      const worktrees = await listWorktrees(repoPath, basePath);
      if (worktrees.length === 0) {
        console.log("No worktrees found.");
        return 0;
      }
      for (const wt of worktrees) {
        console.log(`${wt.taskId ?? "?"}\t${wt.path}`);
      }
      return 0;
    } catch (err) {
      const msg = err instanceof Error ? err.message : String(err);
      if (msg.includes("not a git repository") || msg.includes("git")) {
        console.error(
          "Not a git repository. Run from repo root or use --repo <path>."
        );
      } else {
        console.error("Failed to list worktrees:", msg);
      }
      return 1;
    }
  }

  if (sub === "remove") {
    const taskId = args[1];
    if (!taskId) {
      console.error("Usage: cli-worker worktree remove <taskId>");
      return 1;
    }
    const basePath = getWorktreeBasePath();
    const worktreePath = resolveTaskIdPath(basePath, taskId);
    if (!worktreePath) {
      console.error(
        "Invalid taskId: must be alphanumeric and hyphens only (no path traversal)."
      );
      return 1;
    }
    try {
      await removeWorktree(worktreePath);
      console.log(`Removed worktree: ${worktreePath}`);
      return 0;
    } catch (err) {
      console.error("Remove failed:", err instanceof Error ? err.message : err);
      return 1;
    }
  }

  console.error("Usage: cli-worker worktree list | remove <taskId>");
  return 1;
}
```

### src/config.ts

```typescript
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import type { ProviderId } from "./providers/types.js";

export interface CliWorkerConfig {
  /** CLI provider to use: kimi, claude, or opencode */
  provider?: ProviderId;
}

export interface SkillsConfig {
  ["cli-worker"]?: CliWorkerConfig;
}

export interface OpenClawConfig {
  worktree?: { basePath?: string };
  /** CLI worker specific configuration */
  cliWorker?: CliWorkerConfig;
  /** Skills configuration (alternative to cliWorker) */
  skills?: SkillsConfig;
  [key: string]: unknown;
}

const DEFAULT_OPENCLAW_JSON = path.join(
  os.homedir(),
  ".openclaw",
  "openclaw.json"
);

export function getConfigPath(): string {
  return process.env.OPENCLAW_CONFIG ?? DEFAULT_OPENCLAW_JSON;
}

export function getConfig(): OpenClawConfig {
  const configPath = getConfigPath();
  try {
    if (!fs.existsSync(configPath)) {
      return {};
    }
    const raw = fs.readFileSync(configPath, "utf-8");
    return JSON.parse(raw) as OpenClawConfig;
  } catch {
    console.error("Config unreadable, using defaults.");
    return {};
  }
}
```

### src/logging.ts

```typescript
import fs from "node:fs";
import path from "node:path";
import os from "node:os";

function getLogDir(): string {
  return (
    process.env.OPENCLAW_LOG_DIR ?? path.join(os.homedir(), ".openclaw", "logs")
  );
}
const LOG_FILE = () => path.join(getLogDir(), "cli-worker.log");
const ROTATE_THRESHOLD = 10 * 1024 * 1024; // 10MB

function ensureLogDir(): void {
  const dir = getLogDir();
  if (!fs.existsSync(dir)) {
    fs.mkdirSync(dir, { recursive: true });
  }
}

function maybeRotate(): void {
  const file = LOG_FILE();
  if (!fs.existsSync(file)) return;
  const stat = fs.statSync(file);
  if (stat.size >= ROTATE_THRESHOLD) {
    const rotated = `${file}.${Date.now()}.bak`;
    fs.renameSync(file, rotated);
  }
}

export function log(level: string, message: string): void {
  ensureLogDir();
  maybeRotate();
  const line = `${new Date().toISOString()} [${level}] ${message}\n`;
  fs.appendFileSync(LOG_FILE(), line, "utf-8");
}

export function logInfo(message: string): void {
  log("INFO", message);
}

export function logError(message: string): void {
  log("ERROR", message);
}
```

### src/manifest/schema.ts

```typescript
export const MANIFEST_PROTOCOL_VERSION = "1.0";

export interface TaskManifest {
  protocol_version: string;
  task_id: string;
  context: {
    relevant_files?: string[];
    constraints?: string[];
    success_criteria?: string[];
  };
  execution_context: {
    worktree_path: string;
    git_base?: string;
    report_path?: string;
  };
}

export function validateManifest(obj: unknown): obj is TaskManifest {
  if (!obj || typeof obj !== "object") return false;
  const m = obj as Record<string, unknown>;
  if (m.protocol_version !== MANIFEST_PROTOCOL_VERSION) return false;
  if (typeof m.task_id !== "string") return false;
  if (!m.context || typeof m.context !== "object") return false;
  if (!m.execution_context || typeof m.execution_context !== "object")
    return false;
  const ec = m.execution_context as Record<string, unknown>;
  return typeof ec.worktree_path === "string";
}
```

### src/manifest/write.ts

```typescript
import fs from "node:fs";
import path from "node:path";
import type { TaskInput } from "../types.js";
import type { TaskManifest } from "./schema.js";
import { MANIFEST_PROTOCOL_VERSION } from "./schema.js";

const MANIFEST_FILENAME = "task.manifest.json";
const OPENCLAW_DIR = ".openclaw";

export function writeManifest(
  taskId: string,
  task: TaskInput,
  worktreePath: string,
  reportPath?: string
): string {
  const openclawPath = path.join(worktreePath, OPENCLAW_DIR);
  if (!fs.existsSync(openclawPath)) {
    fs.mkdirSync(openclawPath, { recursive: true });
  }

  const manifest: TaskManifest = {
    protocol_version: MANIFEST_PROTOCOL_VERSION,
    task_id: taskId,
    context: {
      relevant_files: task.relevantFiles,
      constraints: task.constraints,
      success_criteria: task.successCriteria,
    },
    execution_context: {
      worktree_path: worktreePath,
      report_path:
        reportPath ??
        path.join(worktreePath, OPENCLAW_DIR, "kimi-reports", `${taskId}.json`),
    },
  };

  const manifestPath = path.join(openclawPath, MANIFEST_FILENAME);
  fs.writeFileSync(manifestPath, JSON.stringify(manifest, null, 2), "utf-8");
  return manifestPath;
}
```

### src/parser/report.ts

```typescript
import fs from "node:fs";
import path from "node:path";

export interface WorkerReport {
  protocol_version?: string;
  task_id?: string;
  execution?: {
    status?: string;
    duration_seconds?: number;
    session_id?: string;
  };
  cognitive_state?: {
    confidence?: number;
    certainty_level?: string;
    blockers?: string[];
    assumptions?: string[];
  };
  artifacts?: {
    files_modified?: string[];
    files_created?: string[];
    files_deleted?: string[];
    test_status?: string;
    git_sha?: string;
  };
}

export function parseReport(reportPath: string): WorkerReport {
  const fullPath = path.resolve(reportPath);
  if (!fs.existsSync(fullPath)) {
    throw new Error(`Report not found: ${fullPath}`);
  }
  const raw = fs.readFileSync(fullPath, "utf-8");
  const data = JSON.parse(raw) as unknown;
  if (!data || typeof data !== "object") {
    throw new Error("Invalid report: not an object");
  }
  const r = data as Record<string, unknown>;
  return {
    protocol_version:
      typeof r.protocol_version === "string" ? r.protocol_version : undefined,
    task_id: typeof r.task_id === "string" ? r.task_id : undefined,
    execution:
      r.execution && typeof r.execution === "object"
        ? {
            status: (r.execution as Record<string, unknown>).status as string,
            duration_seconds: (r.execution as Record<string, unknown>)
              .duration_seconds as number,
            session_id: (r.execution as Record<string, unknown>)
              .session_id as string,
          }
        : undefined,
    cognitive_state:
      r.cognitive_state && typeof r.cognitive_state === "object"
        ? {
            confidence: (r.cognitive_state as Record<string, unknown>)
              .confidence as number,
            certainty_level: (r.cognitive_state as Record<string, unknown>)
              .certainty_level as string,
            blockers: (r.cognitive_state as Record<string, unknown>)
              .blockers as string[],
            assumptions: (r.cognitive_state as Record<string, unknown>)
              .assumptions as string[],
          }
        : undefined,
    artifacts:
      r.artifacts && typeof r.artifacts === "object"
        ? {
            files_modified: (r.artifacts as Record<string, unknown>)
              .files_modified as string[],
            files_created: (r.artifacts as Record<string, unknown>)
              .files_created as string[],
            files_deleted: (r.artifacts as Record<string, unknown>)
              .files_deleted as string[],
            test_status: (r.artifacts as Record<string, unknown>)
              .test_status as string,
            git_sha: (r.artifacts as Record<string, unknown>).git_sha as string,
          }
        : undefined,
  };
}
```

### src/parser/stream-json.ts

```typescript
/**
 * Parse Kimi stream-json output: one JSON object per line.
 * Find last assistant message and extract last content part with type "text".
 */

// eslint-disable-next-line @typescript-eslint/no-explicit-any
type JsonValue = any;

export interface ParseResult {
  finalText: string;
  raw: JsonValue[];
}

interface StreamMessage {
  role?: string;
  content?: string | JsonValue[];
  [key: string]: JsonValue;
}

function extractTextFromContent(content: JsonValue): string {
  if (typeof content === "string") return content;
  if (!Array.isArray(content)) return "";
  let text = "";
  for (const part of content) {
    if (
      part &&
      typeof part === "object" &&
      part.type === "text" &&
      typeof part.text === "string"
    ) {
      text = part.text;
    }
  }
  return text;
}

export function parseStreamJson(lines: string[]): ParseResult {
  const raw: JsonValue[] = [];
  let lastAssistantText = "";

  for (const line of lines) {
    const trimmed = line.trim();
    if (!trimmed) continue;
    try {
      const obj = JSON.parse(trimmed) as JsonValue;
      raw.push(obj);
      const msg = obj as StreamMessage;
      if (msg.role === "assistant" && msg.content !== undefined) {
        lastAssistantText = extractTextFromContent(msg.content);
      }
    } catch {
      // skip non-JSON lines
    }
  }

  return { finalText: lastAssistantText, raw };
}
```

### src/providers/claude.ts

```typescript
/**
 * Claude Code CLI Provider implementation.
 *
 * Claude CLI docs: https://docs.anthropic.com/en/docs/claude-code/headless
 * - Command: `claude` (or CLAUDE_CLI_PATH env)
 * - Headless: `claude -p "<prompt>" --output-format stream-json`
 * - Auth: ANTHROPIC_API_KEY environment variable
 * - Output: NDJSON with stream_event/text_delta events
 */

import { spawn, spawnSync } from "node:child_process";
import { createInterface } from "node:readline";
import type {
  CLIProvider,
  ProviderId,
  VerifyResult,
  RunResult,
  RunOptions,
  ParseResult,
  JsonValue,
} from "./types.js";
import { sanitizePrompt } from "../sanitize.js";

/**
 * Safe CLI executable path for Claude subprocess calls.
 * Same validation as KIMI_CLI_PATH.
 */
// eslint-disable-next-line no-control-regex
const SAFE_CLI_PATH_REGEX = /^[^\s;|&$`"'<>\x00-\x1f]+$/;
const MAX_LEN = 512;

function getSafeClaudeCliPath(): string {
  const raw = process.env.CLAUDE_CLI_PATH;
  if (raw == null || raw === "") return "claude";
  if (raw.length > MAX_LEN) return "claude";
  if (!SAFE_CLI_PATH_REGEX.test(raw)) return "claude";
  return raw;
}

/**
 * Parse Claude stream-json output.
 * Accumulates text_delta events to form finalText.
 */
export function parseClaudeStreamJson(lines: string[]): ParseResult {
  const raw: JsonValue[] = [];
  let finalTextBuffer = "";

  for (const line of lines) {
    const trimmed = line.trim();
    if (!trimmed) continue;
    try {
      const obj = JSON.parse(trimmed) as JsonValue;
      raw.push(obj);

      // Handle stream_event with text_delta
      if (
        obj.type === "stream_event" &&
        obj.event?.delta?.type === "text_delta"
      ) {
        if (typeof obj.event.delta.text === "string") {
          finalTextBuffer += obj.event.delta.text;
        }
      }
    } catch {
      // skip non-JSON lines
    }
  }

  return { finalText: finalTextBuffer, raw };
}

export class ClaudeProvider implements CLIProvider {
  readonly id: ProviderId = "claude";
  readonly displayName = "Claude Code";

  /**
   * Verify Claude CLI is installed and authenticated.
   * Runs `claude -p "Reply OK"` and checks exit code 0.
   */
  verify(): VerifyResult {
    const claudeCmd = getSafeClaudeCliPath();

    // Check for API key in environment for better error messages
    if (!process.env.ANTHROPIC_API_KEY) {
      // Still try to run, but Claude might fail - we let the run result speak
    }

    const result = spawnSync(
      claudeCmd,
      ["-p", "Reply OK", "--output-format", "stream-json"],
      {
        encoding: "utf-8",
        timeout: 30_000,
        stdio: ["pipe", "pipe", "pipe"],
        shell: false,
      }
    );

    if (result.status === 0) {
      return { ok: true };
    }

    const msg =
      result.error?.message ?? result.stderr?.trim() ?? `exit ${result.status}`;

    // Provide helpful error for missing API key
    if (!process.env.ANTHROPIC_API_KEY && msg.toLowerCase().includes("auth")) {
      return {
        ok: false,
        reason: "auth_failed",
        detail: `Claude CLI authentication failed. Set ANTHROPIC_API_KEY environment variable. Error: ${msg}`,
      };
    }

    return {
      ok: false,
      reason: "run_failed",
      detail: `Claude CLI run failed: ${msg}. Ensure 'claude' is on PATH and ANTHROPIC_API_KEY is set.`,
    };
  }

  /**
   * Run Claude CLI with a prompt.
   * Uses spawn() with an argument array (no shell).
   * Prompt is sanitized before passing.
   */
  run(
    prompt: string,
    cwd: string,
    options: RunOptions = {}
  ): Promise<RunResult> {
    const safePrompt = sanitizePrompt(prompt);
    return new Promise((resolve, reject) => {
      const claudeCmd = getSafeClaudeCliPath();
      const args = ["-p", safePrompt, "--output-format", "stream-json"];

      const child = spawn(claudeCmd, args, {
        cwd,
        env: process.env, // Uses ANTHROPIC_API_KEY from environment
        stdio: ["pipe", "pipe", "pipe"],
      });

      const stdoutLines: string[] = [];
      const rl = createInterface({ input: child.stdout, crlfDelay: Infinity });
      rl.on("line", (line) => stdoutLines.push(line));

      let stderr = "";
      child.stderr?.on("data", (chunk: Buffer) => {
        stderr += chunk.toString();
      });

      let timeoutId: ReturnType<typeof setTimeout> | undefined;
      if (options.timeoutMs && options.timeoutMs > 0) {
        timeoutId = setTimeout(() => {
          child.kill("SIGTERM");
          timeoutId = setTimeout(() => child.kill("SIGKILL"), 2000);
        }, options.timeoutMs);
      }

      child.on("error", (err) => {
        if (timeoutId) clearTimeout(timeoutId);
        reject(err);
      });

      child.on("close", (code, signal) => {
        if (timeoutId) clearTimeout(timeoutId);
        resolve({
          exitCode: code,
          signal: signal,
          stdoutLines,
          stderr,
        });
      });
    });
  }

  /**
   * Parse Claude stream-json output.
   * Accumulates text_delta events.
   */
  parseStdout(lines: string[]): ParseResult {
    return parseClaudeStreamJson(lines);
  }

  /**
   * Get the report subdirectory name.
   */
  reportSubdir(): string {
    return "claude-reports";
  }

  /**
   * Get the AGENTS.md title.
   */
  agentsMdTitle(): string {
    return "OpenClaw Claude Worker - Task Instructions";
  }
}

/** Singleton instance */
export const claudeProvider = new ClaudeProvider();
```

### src/providers/index.ts

```typescript
/**
 * Provider registry and resolver.
 * Supports Kimi, Claude Code, and OpenCode CLIs.
 */

import type { CLIProvider, ProviderId } from "./types.js";
import { kimiProvider } from "./kimi.js";
import { claudeProvider } from "./claude.js";
import { opencodeProvider } from "./opencode.js";
import type { OpenClawConfig } from "../config.js";

/** All valid provider IDs */
export const VALID_PROVIDER_IDS: ProviderId[] = ["kimi", "claude", "opencode"];

/** Map of provider ID to provider instance */
const providerMap: Map<ProviderId, CLIProvider> = new Map([
  ["kimi", kimiProvider as CLIProvider],
  ["claude", claudeProvider as CLIProvider],
  ["opencode", opencodeProvider as CLIProvider],
]);

/**
 * Get a provider by ID.
 * @param id - Provider ID (kimi, claude, opencode)
 * @returns The provider instance
 * @throws Error if provider ID is unknown
 */
export function getProvider(id: ProviderId): CLIProvider {
  const provider = providerMap.get(id);
  if (!provider) {
    throw new Error(
      `Unknown provider: ${id}. Valid providers: ${VALID_PROVIDER_IDS.join(", ")}`
    );
  }
  return provider;
}

/**
 * Check if a string is a valid provider ID.
 * @param id - String to check
 * @returns True if valid provider ID
 */
export function isValidProviderId(id: string): id is ProviderId {
  return VALID_PROVIDER_IDS.includes(id as ProviderId);
}

/**
 * Resolve provider ID from various sources (in order of precedence):
 * 1. CLI flag (--provider)
 * 2. Environment variable (OPENCLAW_CLI_PROVIDER)
 * 3. Config file (cliWorker.provider or skills['cli-worker'].provider)
 * 4. Default (kimi)
 *
 * @param config - OpenClaw configuration object
 * @param cliFlag - Optional --provider value from CLI args
 * @returns Resolved ProviderId
 */
export function resolveProviderId(
  config: OpenClawConfig,
  cliFlag?: string
): ProviderId {
  // 1. CLI flag takes highest precedence
  if (cliFlag && isValidProviderId(cliFlag)) {
    return cliFlag;
  }

  // 2. Environment variable
  const envProvider = process.env.OPENCLAW_CLI_PROVIDER;
  if (envProvider && isValidProviderId(envProvider)) {
    return envProvider;
  }

  // 3. Config file - check both possible locations
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const cliWorkerConfig = (config as any).cliWorker;
  if (
    cliWorkerConfig?.provider &&
    isValidProviderId(cliWorkerConfig.provider)
  ) {
    return cliWorkerConfig.provider;
  }

  // Check skills['cli-worker'] path
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const skillsConfig = (config as any).skills;
  const skillConfig = skillsConfig?.["cli-worker"];
  if (skillConfig?.provider && isValidProviderId(skillConfig.provider)) {
    return skillConfig.provider;
  }

  // 4. Default to kimi
  return "kimi";
}

/**
 * Get a provider resolved from configuration.
 * Convenience function that combines resolveProviderId and getProvider.
 *
 * @param config - OpenClaw configuration object
 * @param cliFlag - Optional --provider value from CLI args
 * @returns The resolved provider instance
 */
export function getProviderFromConfig(
  config: OpenClawConfig,
  cliFlag?: string
): CLIProvider {
  const id = resolveProviderId(config, cliFlag);
  return getProvider(id);
}

export { kimiProvider, claudeProvider, opencodeProvider };
export * from "./types.js";
```

### src/providers/kimi.ts

```typescript
/**
 * Kimi CLI Provider implementation.
 * Delegates to existing auth, spawn, and parser modules.
 */

import type {
  CLIProvider,
  ProviderId,
  VerifyResult,
  RunResult,
  RunOptions,
  ParseResult,
} from "./types.js";
import { verifyAll } from "../auth/verify.js";
import { runKimi } from "../spawn/run.js";
import { parseStreamJson } from "../parser/stream-json.js";

export class KimiProvider implements CLIProvider {
  readonly id: ProviderId = "kimi";
  readonly displayName = "Kimi CLI";

  /**
   * Verify Kimi CLI is installed and authenticated.
   * Delegates to verifyAll() from auth/verify module.
   */
  verify(): VerifyResult {
    return verifyAll();
  }

  /**
   * Run Kimi CLI with a prompt.
   * Delegates to runKimi() from spawn/run module.
   * Sanitization is handled internally by runKimi.
   */
  run(prompt: string, cwd: string, options?: RunOptions): Promise<RunResult> {
    return runKimi(prompt, cwd, options);
  }

  /**
   * Parse Kimi stream-json output.
   * Delegates to parseStreamJson() from parser/stream-json module.
   */
  parseStdout(lines: string[]): ParseResult {
    return parseStreamJson(lines);
  }

  /**
   * Get the report subdirectory name.
   */
  reportSubdir(): string {
    return "kimi-reports";
  }

  /**
   * Get the AGENTS.md title.
   */
  agentsMdTitle(): string {
    return "OpenClaw Kimi Worker - Task Instructions";
  }
}

/** Singleton instance */
export const kimiProvider = new KimiProvider();
```

### src/providers/opencode.ts

```typescript
/**
 * OpenCode CLI Provider implementation.
 *
 * OpenCode CLI docs: https://open-code.ai/en/docs/cli
 * - Command: `opencode run "<prompt>"`
 * - Headless: `opencode run "message" --format json`
 * - Auth: Credentials in ~/.local/share/opencode/auth.json or via `opencode auth list`
 * - Output: JSON format (schema TBD). For v1, we treat full stdout as finalText if JSON parsing fails.
 */

import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import { spawn, spawnSync } from "node:child_process";
import { createInterface } from "node:readline";
import type {
  CLIProvider,
  ProviderId,
  VerifyResult,
  RunResult,
  RunOptions,
  ParseResult,
  JsonValue,
} from "./types.js";
import { sanitizePrompt } from "../sanitize.js";

/**
 * Safe CLI executable path for OpenCode subprocess calls.
 * Same validation as KIMI_CLI_PATH.
 */
// eslint-disable-next-line no-control-regex
const SAFE_CLI_PATH_REGEX = /^[^\s;|&$`"'<>\x00-\x1f]+$/;
const MAX_LEN = 512;

function getSafeOpenCodeCliPath(): string {
  const raw = process.env.OPENCODE_CLI_PATH;
  if (raw == null || raw === "") return "opencode";
  if (raw.length > MAX_LEN) return "opencode";
  if (!SAFE_CLI_PATH_REGEX.test(raw)) return "opencode";
  return raw;
}

/**
 * Get OpenCode config directory.
 * Uses ~/.local/share/opencode by default (XDG compliant).
 */
function getOpenCodeConfigDir(): string {
  const xdgDataHome = process.env.XDG_DATA_HOME;
  if (xdgDataHome) {
    return path.join(xdgDataHome, "opencode");
  }
  return path.join(os.homedir(), ".local", "share", "opencode");
}

/**
 * Parse OpenCode output.
 * Tries to parse JSON events first; if that fails, treats full stdout as finalText.
 *
 * OpenCode's --format json output format is not fully documented.
 * Strategy:
 * 1. Try to parse as NDJSON with text deltas (similar to Claude)
 * 2. Try to extract a final "result" or "message" field
 * 3. Fallback: join all lines as finalText
 */
export function parseOpenCodeOutput(lines: string[]): ParseResult {
  const raw: JsonValue[] = [];
  const textParts: string[] = [];

  for (const line of lines) {
    const trimmed = line.trim();
    if (!trimmed) continue;

    try {
      const obj = JSON.parse(trimmed) as JsonValue;
      raw.push(obj);

      // Try to extract text from common JSON response patterns
      if (typeof obj === "object" && obj !== null) {
        // Pattern 1: delta.text (event stream like Claude)
        if (obj.delta?.text) {
          textParts.push(String(obj.delta.text));
        }
        // Pattern 2: content field
        else if (typeof obj.content === "string") {
          textParts.push(obj.content);
        }
        // Pattern 3: message.content
        else if (obj.message?.content) {
          textParts.push(String(obj.message.content));
        }
        // Pattern 4: result field
        else if (typeof obj.result === "string") {
          textParts.push(obj.result);
        }
        // Pattern 5: text field
        else if (typeof obj.text === "string") {
          textParts.push(obj.text);
        }
      }
    } catch {
      // Not JSON - treat as plain text line
      textParts.push(line);
    }
  }

  // If we couldn't extract structured text, join all lines
  const finalText =
    textParts.length > 0 ? textParts.join("") : lines.join("\n");

  return { finalText, raw };
}

export class OpenCodeProvider implements CLIProvider {
  readonly id: ProviderId = "opencode";
  readonly displayName = "OpenCode";

  /**
   * Verify OpenCode CLI is installed and authenticated.
   * Checks for auth.json file and optionally runs `opencode auth list`.
   */
  verify(): VerifyResult {
    // Check if auth.json exists
    const configDir = getOpenCodeConfigDir();
    const authFile = path.join(configDir, "auth.json");

    const hasAuthFile = fs.existsSync(authFile);

    // Try to run opencode auth list to verify CLI works
    const opencodeCmd = getSafeOpenCodeCliPath();
    const result = spawnSync(opencodeCmd, ["auth", "list"], {
      encoding: "utf-8",
      timeout: 10_000,
      stdio: ["pipe", "pipe", "pipe"],
      shell: false,
    });

    if (result.status === 0) {
      return { ok: true };
    }

    // If auth list failed, provide helpful error
    const msg =
      result.error?.message ?? result.stderr?.trim() ?? `exit ${result.status}`;

    if (!hasAuthFile) {
      return {
        ok: false,
        reason: "auth_missing",
        detail: `OpenCode auth file not found at ${authFile}. Run 'opencode auth login' to authenticate.`,
      };
    }

    return {
      ok: false,
      reason: "run_failed",
      detail: `OpenCode CLI verification failed: ${msg}. Ensure 'opencode' is on PATH and authenticated.`,
    };
  }

  /**
   * Run OpenCode CLI with a prompt.
   * Uses spawn() with an argument array (no shell).
   * Prompt is sanitized before passing.
   *
   * Command: opencode run "<prompt>" --format json
   */
  run(
    prompt: string,
    cwd: string,
    options: RunOptions = {}
  ): Promise<RunResult> {
    const safePrompt = sanitizePrompt(prompt);
    return new Promise((resolve, reject) => {
      const opencodeCmd = getSafeOpenCodeCliPath();
      // opencode uses 'run' subcommand, not '-p' flag
      const args = ["run", safePrompt, "--format", "json"];

      const child = spawn(opencodeCmd, args, {
        cwd,
        env: process.env,
        stdio: ["pipe", "pipe", "pipe"],
      });

      const stdoutLines: string[] = [];
      const rl = createInterface({ input: child.stdout, crlfDelay: Infinity });
      rl.on("line", (line) => stdoutLines.push(line));

      let stderr = "";
      child.stderr?.on("data", (chunk: Buffer) => {
        stderr += chunk.toString();
      });

      let timeoutId: ReturnType<typeof setTimeout> | undefined;
      if (options.timeoutMs && options.timeoutMs > 0) {
        timeoutId = setTimeout(() => {
          child.kill("SIGTERM");
          timeoutId = setTimeout(() => child.kill("SIGKILL"), 2000);
        }, options.timeoutMs);
      }

      child.on("error", (err) => {
        if (timeoutId) clearTimeout(timeoutId);
        reject(err);
      });

      child.on("close", (code, signal) => {
        if (timeoutId) clearTimeout(timeoutId);
        resolve({
          exitCode: code,
          signal: signal,
          stdoutLines,
          stderr,
        });
      });
    });
  }

  /**
   * Parse OpenCode output.
   * Handles JSON format if available, otherwise treats as plain text.
   */
  parseStdout(lines: string[]): ParseResult {
    return parseOpenCodeOutput(lines);
  }

  /**
   * Get the report subdirectory name.
   */
  reportSubdir(): string {
    return "opencode-reports";
  }

  /**
   * Get the AGENTS.md title.
   */
  agentsMdTitle(): string {
    return "OpenClaw OpenCode Worker - Task Instructions";
  }
}

/** Singleton instance */
export const opencodeProvider = new OpenCodeProvider();
```

### src/providers/types.ts

```typescript
/**
 * Provider abstraction for CLI worker.
 * Supports Kimi, Claude Code, and OpenCode CLIs.
 */

export type ProviderId = "kimi" | "claude" | "opencode";

export interface VerifyResult {
  ok: boolean;
  reason?: string;
  detail?: string;
}

export interface RunResult {
  exitCode: number | null;
  signal: string | null;
  stdoutLines: string[];
  stderr: string;
}

export interface RunOptions {
  timeoutMs?: number;
}

// eslint-disable-next-line @typescript-eslint/no-explicit-any
export type JsonValue = any;

export interface ParseResult {
  finalText: string;
  raw: JsonValue[];
}

/**
 * Interface that all CLI providers must implement.
 */
export interface CLIProvider {
  /** Provider identifier */
  readonly id: ProviderId;

  /** Display name for the provider */
  readonly displayName: string;

  /**
   * Verify that the CLI is installed and authenticated.
   * @returns VerifyResult with ok=true if ready to use
   */
  verify(): VerifyResult | Promise<VerifyResult>;

  /**
   * Run the CLI with a prompt.
   * Must call sanitizePrompt() on the prompt before passing to spawn.
   * Must use spawn(cmd, args, options) with an argument array (no shell).
   *
   * @param prompt - The task prompt to send to the CLI
   * @param cwd - Working directory for the subprocess
   * @param options - Optional timeout and other settings
   * @returns RunResult with exit code, signal, stdout lines, and stderr
   */
  run(prompt: string, cwd: string, options?: RunOptions): Promise<RunResult>;

  /**
   * Parse the stdout lines from the CLI run.
   * @param lines - Array of lines from stdout
   * @returns ParseResult with finalText and raw parsed data
   */
  parseStdout(lines: string[]): ParseResult;

  /**
   * Get the report subdirectory name for this provider.
   * @returns Subdirectory name under .openclaw/ (e.g., "kimi-reports")
   */
  reportSubdir(): string;

  /**
   * Get the AGENTS.md title for this provider.
   * @returns Title string (e.g., "OpenClaw Kimi Worker - Task Instructions")
   */
  agentsMdTitle(): string;
}
```

### src/safe-cli-path.ts

```typescript
/**
 * Safe CLI executable path for subprocess calls. Prevents abuse when
 * KIMI_CLI_PATH (or similar) is set by an untrusted environment.
 * Must not contain shell metacharacters or spaces; used with spawn(..., { shell: false }).
 */
// eslint-disable-next-line no-control-regex
const SAFE_CLI_PATH_REGEX = /^[^\s;|&$`"'<>\x00-\x1f]+$/;
const MAX_LEN = 512;

export function getSafeKimiCliPath(): string {
  const raw = process.env.KIMI_CLI_PATH;
  if (raw == null || raw === "") return "kimi";
  if (raw.length > MAX_LEN) return "kimi";
  if (!SAFE_CLI_PATH_REGEX.test(raw)) return "kimi";
  return raw;
}
```

### src/safe-task-id.ts

```typescript
import path from "node:path";

/**
 * TaskIds are generated as UUIDs (execute.ts) or single path segments from
 * git worktree list. Reject anything that could be path traversal.
 * Allowed: alphanumeric and hyphens only, 1–200 chars (UUID is 36).
 */
const SAFE_TASK_ID_REGEX = /^[a-zA-Z0-9][a-zA-Z0-9-]{0,199}$/;

export function isSafeTaskId(taskId: string): boolean {
  if (typeof taskId !== "string" || taskId.length === 0) return false;
  return SAFE_TASK_ID_REGEX.test(taskId);
}

/**
 * Resolve basePath + taskId and ensure the result is under basePath (no path
 * traversal). Returns the resolved path or null if invalid.
 */
export function resolveTaskIdPath(
  basePath: string,
  taskId: string
): string | null {
  if (!isSafeTaskId(taskId)) return null;
  const base = path.resolve(basePath);
  const resolved = path.resolve(base, taskId);
  const baseWithSep = base.endsWith(path.sep) ? base : base + path.sep;
  if (resolved !== base && !resolved.startsWith(baseWithSep)) return null;
  return resolved;
}
```

### src/sanitize.ts

```typescript
/**
 * Shared prompt sanitization for all CLI providers.
 * Prevents argument injection and control sequence attacks.
 *
 * Security:
 * - Strips null bytes (can truncate argv in C-style parsers).
 * - Replaces other C0 control chars (except tab, newline, CR) with space
 *   so downstream cannot be confused by control sequences.
 *
 * All providers must use this before passing prompts to spawn().
 */

/**
 * Sanitize prompt before passing to subprocess.
 * - Strips null bytes (\0).
 * - Replaces other C0 control characters (except tab \t, newline \n, carriage return \r) with space.
 *
 * Used with spawn() with an array of args (no shell), so the prompt is a single
 * argument; this is defense-in-depth.
 */
export function sanitizePrompt(prompt: string): string {
  return (
    prompt
      .replace(/\0/g, "")
      // eslint-disable-next-line no-control-regex
      .replace(/[\x01-\x08\x0b\x0c\x0e-\x1f]/g, " ")
  );
}
```

### src/spawn/run.ts

```typescript
import { spawn } from "node:child_process";
import { createInterface } from "node:readline";
import { getSafeKimiCliPath } from "../safe-cli-path.js";
import { sanitizePrompt } from "../sanitize.js";

export interface RunResult {
  exitCode: number | null;
  signal: string | null;
  stdoutLines: string[];
  stderr: string;
}

export interface RunOptions {
  timeoutMs?: number;
}

// Re-export sanitizePrompt for backward compatibility with existing tests
export { sanitizePrompt };

/**
 * Run Kimi CLI with prompt, capture stdout line-by-line.
 * Uses spawn() with an argument array (no shell) so the prompt is passed as
 * a single argv; prompt is sanitized to remove null bytes and control chars.
 */
export function runKimi(
  prompt: string,
  cwd: string,
  options: RunOptions = {}
): Promise<RunResult> {
  const safePrompt = sanitizePrompt(prompt);
  return new Promise((resolve, reject) => {
    const kimiCmd = getSafeKimiCliPath();
    const args = ["--print", "-p", safePrompt, "--output-format=stream-json"];
    const child = spawn(kimiCmd, args, {
      cwd,
      env: { ...process.env, KIMI_NO_BROWSER: "1" },
      stdio: ["pipe", "pipe", "pipe"],
    });

    const stdoutLines: string[] = [];
    const rl = createInterface({ input: child.stdout, crlfDelay: Infinity });
    rl.on("line", (line) => stdoutLines.push(line));

    let stderr = "";
    child.stderr?.on("data", (chunk: Buffer) => {
      stderr += chunk.toString();
    });

    let timeoutId: ReturnType<typeof setTimeout> | undefined;
    if (options.timeoutMs && options.timeoutMs > 0) {
      timeoutId = setTimeout(() => {
        child.kill("SIGTERM");
        timeoutId = setTimeout(() => child.kill("SIGKILL"), 2000);
      }, options.timeoutMs);
    }

    child.on("error", (err) => {
      if (timeoutId) clearTimeout(timeoutId);
      reject(err);
    });

    child.on("close", (code, signal) => {
      if (timeoutId) clearTimeout(timeoutId);
      resolve({
        exitCode: code,
        signal: signal,
        stdoutLines,
        stderr,
      });
    });
  });
}
```

### src/templates/agents-md.ts

```typescript
import type { TaskInput } from "../types.js";

const DEFAULT_TITLE = "OpenClaw Kimi Worker - Task Instructions";

export function generateAgentsMd(
  task: TaskInput,
  title: string = DEFAULT_TITLE
): string {
  const lines: string[] = [
    `# ${title}`,
    "",
    "Execute the assigned task in this worktree. Report when done.",
    "",
    "## Task",
    task.prompt,
    "",
  ];

  if (task.relevantFiles?.length) {
    lines.push("## Relevant Files", "");
    for (const f of task.relevantFiles) {
      lines.push(`- ${f}`);
    }
    lines.push("");
  }

  if (task.constraints?.length) {
    lines.push("## Constraints", "");
    for (const c of task.constraints) {
      lines.push(`- ${c}`);
    }
    lines.push("");
  }

  if (task.successCriteria?.length) {
    lines.push("## Success Criteria (verify before completing)", "");
    for (const s of task.successCriteria) {
      lines.push(`- [ ] ${s}`);
    }
    lines.push("");
  }

  lines.push("## Working Directory", "", task.worktreePath, "");

  if (task.reportPath) {
    lines.push(
      "## Report (required)",
      "",
      `When complete, write a JSON report to: \`${task.reportPath}\``,
      "",
      "Report must include:",
      "- execution.status: completed | failed | blocked",
      "- artifacts.files_modified, files_created, files_deleted",
      "- artifacts.test_status: passed | failed | skipped",
      "- cognitive_state.blockers: array of blocking issues (if any)",
      ""
    );
  }

  return lines.join("\n");
}
```

### src/types.ts

```typescript
export interface TaskInput {
  prompt: string;
  relevantFiles?: string[];
  constraints?: string[];
  successCriteria?: string[];
  worktreePath: string;
  taskId?: string;
  reportPath?: string;
}
```

### src/worktree/create.ts

```typescript
import { spawnSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { isSafeTaskId } from "../safe-task-id.js";
import { getWorktreeBasePath } from "./repo.js";

export async function createWorktree(
  repoPath: string,
  taskId: string,
  baseBranch: string = "HEAD"
): Promise<string> {
  if (!isSafeTaskId(taskId)) {
    throw new Error("Invalid taskId: alphanumeric and hyphens only");
  }
  const basePath = getWorktreeBasePath();
  const worktreeBase = path.join(basePath, taskId);

  if (fs.existsSync(worktreeBase)) {
    throw new Error(`Worktree already exists: ${worktreeBase}`);
  }

  // Use spawnSync with array (no shell) to prevent injection from config-derived basePath or branch names
  const branchName = `openclaw/${taskId}`;
  const result = spawnSync(
    "git",
    ["worktree", "add", "-b", branchName, worktreeBase, baseBranch],
    { cwd: repoPath, encoding: "utf-8" }
  );
  if (result.status !== 0) {
    const msg =
      result.stderr?.trim() || result.error?.message || `exit ${result.status}`;
    throw new Error(`git worktree add failed: ${msg}`);
  }

  return worktreeBase;
}
```

### src/worktree/list.ts

```typescript
import { execSync } from "node:child_process";
import path from "node:path";

export interface WorktreeInfo {
  path: string;
  taskId: string | null;
}

/**
 * Parse output of `git worktree list` and return worktrees under basePath.
 */
export function parseWorktreeListOutput(
  output: string,
  basePath: string,
  repoPath: string
): WorktreeInfo[] {
  const lines = output.trim().split("\n");
  const result: WorktreeInfo[] = [];
  const normalizedBase = path.resolve(basePath) + path.sep;

  for (const line of lines) {
    const worktreePath = line.split(/\s+/)[0];
    if (!worktreePath) continue;
    const resolved = path.isAbsolute(worktreePath)
      ? path.resolve(worktreePath)
      : path.resolve(repoPath, worktreePath);
    if (!resolved.startsWith(normalizedBase)) continue;
    const relative = path.relative(basePath, resolved);
    const taskId = relative.split(path.sep)[0] || null;
    result.push({ path: resolved, taskId });
  }

  return result;
}

export async function listWorktrees(
  repoPath: string,
  basePath: string
): Promise<WorktreeInfo[]> {
  const out = execSync("git worktree list", {
    cwd: repoPath,
    encoding: "utf-8",
  });
  return parseWorktreeListOutput(out, basePath, repoPath);
}
```

### src/worktree/remove.ts

```typescript
import fs from "node:fs";
import { execSync } from "node:child_process";

/**
 * Remove a worktree. Run from inside the worktree: git worktree remove --force .
 */
export async function removeWorktree(worktreePath: string): Promise<void> {
  if (!fs.existsSync(worktreePath)) {
    throw new Error("Worktree path does not exist or already removed");
  }
  try {
    execSync("git worktree remove --force .", {
      cwd: worktreePath,
      encoding: "utf-8",
    });
  } catch (err) {
    const msg = err instanceof Error ? err.message : String(err);
    throw new Error(`Could not remove worktree: ${msg}`);
  }
}
```

### src/worktree/repo.ts

```typescript
import path from "node:path";
import os from "node:os";
import { getConfig } from "../config.js";

/**
 * Detect repo path from cwd or --repo flag. Default: process.cwd().
 */
export function getRepoPath(cwd: string, repoFlag?: string): string {
  if (repoFlag) return path.resolve(cwd, repoFlag);
  return cwd;
}

const DEFAULT_WORKTREE_BASE = "~/.openclaw/worktrees/kimi";

export function getWorktreeBasePath(): string {
  const config = getConfig();
  const base = config.worktree?.basePath ?? DEFAULT_WORKTREE_BASE;
  if (typeof base !== "string") return DEFAULT_WORKTREE_BASE;
  if (base.startsWith("~/")) {
    return path.join(os.homedir(), base.slice(2));
  }
  return base;
}
```

