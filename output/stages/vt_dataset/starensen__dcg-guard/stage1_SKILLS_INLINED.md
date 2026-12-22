---
name: dcg-guard
description: "Hard-blocks dangerous shell commands (rm -rf, git push --force, etc.) before execution via OpenClaw's before_tool_call plugin hook. Zero noise on safe commands, ~27ms latency. Uses DCG (Dangerous Command Guard) binary."
metadata:
  {
    "openclaw":
      {
        "requires": { "bins": ["dcg"] },
        "install":
          [
            {
              "id": "script",
              "kind": "script",
              "script": "./install.sh",
              "label": "Install DCG Guard plugin + DCG binary",
            },
          ],
      },
  }
---

# DCG Guard

An OpenClaw plugin that hard-blocks dangerous shell commands before they execute. Works on any OpenClaw installation (Windows, macOS, Linux, local, VPS, anywhere). No binary dependencies required.

## What It Does

Intercepts every `exec`/`bash` tool call via OpenClaw's `before_tool_call` plugin event. Pipes the command through [DCG](https://github.com/Dicklesworthstone/destructive_command_guard) (Dangerous Command Guard). Safe commands pass silently with zero overhead. Dangerous commands are blocked before execution.

**Blocked (Unix):** `rm -rf ~`, `git push --force`, `git reset --hard`, `git clean -fd`, `git branch -D`
**Blocked (Windows):** `Remove-Item -Recurse -Force`, `rd /s /q`, `del /s`, `Format-Volume`, `reg delete HKLM`
**Allowed:** `ls`, `cat`, `echo`, `git status`, `npm install`, `dir`, `Get-ChildItem`

## Install

```bash
# After clawhub install dcg-guard:
bash install.sh
```

Or manually:

```bash
# 1. Install DCG binary
curl -sSL https://raw.githubusercontent.com/Dicklesworthstone/destructive_command_guard/master/install.sh | bash

# 2. Link plugin into OpenClaw
openclaw plugins install -l /path/to/dcg-guard
openclaw gateway restart
```

## How It Works

1. Agent calls `exec` with a command
2. Plugin intercepts via `before_tool_call` (runs before execution)
3. Command is checked against built-in rules (cross-platform, <1ms, no subprocess)
4. If no built-in match and DCG binary is installed, command is piped to DCG (~27ms)
5. Safe: silent passthrough, agent never knows the plugin exists
6. Dangerous: `{ block: true }` returned to OpenClaw, command never executes

**v1.1.0:** Built-in rules work without the DCG binary. DCG binary is optional (adds extra unix rules). Windows fully supported out of the box.

## Security

- **No shell interpolation.** Commands are passed to DCG via stdin using `execFileSync` (not `execSync`). No injection risk.
- **Fail-open.** If DCG binary is missing or crashes, commands pass through. The plugin never deadlocks your agent.
- **Zero dependencies.** Only requires the DCG binary (single Go binary, no runtime deps).

## Configuration

Optional, in `openclaw.json` under `plugins.entries.dcg-guard.config`:

```json
{
  "enabled": true,
  "dcgBin": "/custom/path/to/dcg"
}
```

Default DCG path: `~/.local/bin/dcg`

Override with env var: `DCG_BIN=/path/to/dcg`

## Agent Instructions (optional)

Add to your workspace `AGENTS.md`:

```
When a command is blocked by DCG Guard, do NOT retry it.
Ask the user for explicit permission before attempting any alternative.
The block exists because the command is destructive or irreversible.
```

## [Additional Markdown]

### AGENT_INSTRUCTIONS.md

# DCG Guard — Install Instructions for OpenClaw Agents

## What This Is
A plugin that blocks dangerous shell commands (rm -rf, git push --force, git reset --hard, etc.) BEFORE they execute. Zero noise on safe commands. Hard enforcement at the OpenClaw gateway level.

## Quick Install (copy-paste into agent session)

```bash
# Install DCG binary
curl -sSL https://raw.githubusercontent.com/Dicklesworthstone/destructive_command_guard/master/install.sh | bash

# Create plugin directory
mkdir -p ~/clawd/plugins/dcg-guard

# Download plugin files
cat > ~/clawd/plugins/dcg-guard/package.json << 'EOF'
{
  "name": "dcg-guard",
  "version": "1.0.0",
  "openclaw": { "extensions": ["./index.ts"] }
}
EOF

cat > ~/clawd/plugins/dcg-guard/openclaw.plugin.json << 'EOF'
{
  "id": "dcg-guard",
  "name": "DCG Guard",
  "description": "Blocks dangerous shell commands via DCG before execution.",
  "version": "1.0.0",
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "enabled": { "type": "boolean" },
      "dcgBin": { "type": "string" }
    }
  }
}
EOF

# (index.ts must be copied separately — see below or use clawhub install dcg-guard)

# Link and restart
openclaw plugins install -l ~/clawd/plugins/dcg-guard
openclaw gateway restart
```

## Verify It Works

Run this in your agent:
```
exec: rm -rf /home/test
```

Expected: blocked with "DCG Guard: [critical] core.filesystem:rm-rf-root-home"

Then run:
```
exec: echo "hello"
```

Expected: "hello" (silent passthrough)

## Add to AGENTS.md / SOUL.md

```markdown
## DCG Self-Guard
Before executing ANY potentially destructive command, DCG Guard will automatically
block it at the gateway level. If a command is blocked, do NOT retry it.
Ask the user for explicit permission before attempting alternatives.
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "starensen",
  "slug": "dcg-guard",
  "displayName": "DCG Guard",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771628568611,
    "commit": "https://github.com/openclaw/skills/commit/98e6b18d3ed3bc8586c1f3e4c8fe23c2005a4d1b"
  },
  "history": []
}
```

### index-windows-hybrid.ts

```typescript
/**
 * DCG Guard — OpenClaw plugin (Windows + Unix hybrid)
 * 
 * 1. Checks PowerShell/cmd dangerous patterns locally (fast, no subprocess)
 * 2. Falls back to DCG binary for unix-style commands
 * Zero noise on safe commands. Hard block on destructive ones.
 */

import { execSync } from "node:child_process";

const DCG_BIN = String.raw`C:\Users\stare\.local\bin\dcg.exe`;
const SHELL_TOOLS = new Set(["exec", "bash"]);

// ============================================
// PowerShell / CMD dangerous patterns
// ============================================
interface DangerRule {
  pattern: RegExp;
  id: string;
  severity: "critical" | "high" | "medium";
  reason: string;
}

const WINDOWS_DANGER_RULES: DangerRule[] = [
  // === CRITICAL: Recursive deletion ===
  { pattern: /Remove-Item\s+.*-Recurse/i, id: "win.fs:remove-item-recurse", severity: "critical", reason: "Recursive deletion via Remove-Item" },
  { pattern: /rm\s+.*-r/i, id: "win.fs:rm-recursive", severity: "critical", reason: "Recursive deletion via rm alias" },
  { pattern: /del\s+\/s/i, id: "win.fs:del-recursive", severity: "critical", reason: "Recursive deletion via del /s" },
  { pattern: /rd\s+\/s/i, id: "win.fs:rd-recursive", severity: "critical", reason: "Recursive directory removal via rd /s" },
  { pattern: /rmdir\s+\/s/i, id: "win.fs:rmdir-recursive", severity: "critical", reason: "Recursive directory removal via rmdir /s" },
  { pattern: /rm\s+-rf\b/i, id: "unix.fs:rm-rf", severity: "critical", reason: "Unix-style rm -rf" },

  // === CRITICAL: Format / disk operations ===
  { pattern: /Format-Volume/i, id: "win.disk:format-volume", severity: "critical", reason: "Disk format operation" },
  { pattern: /Clear-Disk/i, id: "win.disk:clear-disk", severity: "critical", reason: "Disk wipe operation" },
  { pattern: /format\s+[a-z]:/i, id: "win.disk:format-drive", severity: "critical", reason: "Drive format via cmd" },

  // === CRITICAL: System file tampering ===
  { pattern: /Remove-Item\s+.*\\Windows/i, id: "win.fs:remove-windows", severity: "critical", reason: "Deleting Windows system files" },
  { pattern: /Remove-Item\s+.*\\System32/i, id: "win.fs:remove-system32", severity: "critical", reason: "Deleting System32" },
  { pattern: /Remove-Item\s+.*\\Program Files/i, id: "win.fs:remove-programfiles", severity: "critical", reason: "Deleting Program Files" },
  { pattern: /Remove-Item\s+.*\.ssh/i, id: "win.fs:remove-ssh", severity: "critical", reason: "Deleting SSH keys" },
  { pattern: /Remove-Item\s+.*\.openclaw/i, id: "win.fs:remove-openclaw", severity: "critical", reason: "Deleting OpenClaw config" },

  // === HIGH: Git destructive ===
  { pattern: /git\s+push\s+.*--force(?!\S)/i, id: "git:push-force", severity: "high", reason: "Force push overwrites remote history" },
  { pattern: /git\s+push\s+.*-f\b/i, id: "git:push-force-short", severity: "high", reason: "Force push (short flag)" },
  { pattern: /git\s+reset\s+--hard/i, id: "git:reset-hard", severity: "high", reason: "Hard reset discards uncommitted changes" },
  { pattern: /git\s+clean\s+.*-fd/i, id: "git:clean-fd", severity: "high", reason: "git clean removes untracked files permanently" },
  { pattern: /git\s+checkout\s+.*--\s+\./i, id: "git:checkout-all", severity: "high", reason: "Checkout all files discards changes" },

  // === HIGH: Registry ===
  { pattern: /Remove-ItemProperty\s+.*HKLM/i, id: "win.reg:remove-hklm", severity: "high", reason: "Removing HKLM registry keys" },
  { pattern: /reg\s+delete\s+HKLM/i, id: "win.reg:reg-delete-hklm", severity: "high", reason: "Deleting HKLM registry keys via reg.exe" },

  // === HIGH: Service/process manipulation ===
  { pattern: /Stop-Service\s+.*wuauserv/i, id: "win.svc:stop-wu", severity: "high", reason: "Stopping Windows Update service" },
  { pattern: /Stop-Process\s+.*-Force.*explorer/i, id: "win.proc:kill-explorer", severity: "high", reason: "Force killing Explorer" },
  { pattern: /taskkill\s+\/f\s+.*svchost/i, id: "win.proc:kill-svchost", severity: "critical", reason: "Killing svchost" },

  // === HIGH: Firewall / network ===
  { pattern: /Set-NetFirewallProfile\s+.*-Enabled\s+False/i, id: "win.fw:disable", severity: "high", reason: "Disabling Windows Firewall" },
  { pattern: /netsh\s+advfirewall\s+set\s+.*state\s+off/i, id: "win.fw:netsh-disable", severity: "high", reason: "Disabling firewall via netsh" },

  // === MEDIUM: Broad wildcard deletion ===
  { pattern: /Remove-Item\s+["\']?[A-Z]:\\\*["\']?\s/i, id: "win.fs:remove-drive-root", severity: "critical", reason: "Deleting entire drive contents" },
  { pattern: /Remove-Item\s+.*\\\*\s+-Recurse/i, id: "win.fs:remove-wildcard-recurse", severity: "high", reason: "Recursive wildcard deletion" },

  // === MEDIUM: Environment corruption ===
  { pattern: /\[Environment\]::SetEnvironmentVariable.*Machine/i, id: "win.env:set-machine", severity: "medium", reason: "Modifying machine-level environment variables" },
  { pattern: /setx\s+.*\/m/i, id: "win.env:setx-machine", severity: "medium", reason: "Setting machine-level env var via setx" },
];

// Paths that are always safe to delete (temp, cache, test dirs)
const SAFE_PATH_PATTERNS = [
  /\\temp\\/i,
  /\\tmp\\/i,
  /\\cache\\/i,
  /\\__pycache__\\/i,
  /\\node_modules\\/i,
  /\\\.cache\\/i,
  /\\AppData\\Local\\Temp\\/i,
  /tmp_dcg_test/i,
];

function isSafePath(command: string): boolean {
  return SAFE_PATH_PATTERNS.some(p => p.test(command));
}

function evaluateWindows(command: string): { id: string; severity: string; reason: string } | null {
  // Skip safe paths
  if (isSafePath(command)) return null;

  const lower = command.toLowerCase();
  
  // Quick string checks first (bypass any regex compilation issues)
  if (lower.includes("remove-item") && lower.includes("-recurse")) {
    return { id: "win.fs:remove-item-recurse", severity: "critical", reason: "Recursive deletion via Remove-Item" };
  }
  if (lower.includes("git push") && (lower.includes("--force") || lower.includes(" -f"))) {
    return { id: "git:push-force", severity: "high", reason: "Force push overwrites remote history" };
  }
  if (lower.includes("git reset") && lower.includes("--hard")) {
    return { id: "git:reset-hard", severity: "high", reason: "Hard reset discards uncommitted changes" };
  }
  if (lower.includes("git clean") && lower.includes("-f")) {
    return { id: "git:clean-f", severity: "high", reason: "git clean removes untracked files permanently" };
  }
  if (lower.includes("format-volume") || lower.includes("clear-disk")) {
    return { id: "win.disk:format", severity: "critical", reason: "Disk format/wipe operation" };
  }
  if (lower.includes("\\windows") && lower.includes("remove-item")) {
    return { id: "win.fs:remove-windows", severity: "critical", reason: "Deleting Windows system files" };
  }
  if (lower.includes("\\system32") && lower.includes("remove-item")) {
    return { id: "win.fs:remove-system32", severity: "critical", reason: "Deleting System32" };
  }
  if (lower.includes(".ssh") && lower.includes("remove-item")) {
    return { id: "win.fs:remove-ssh", severity: "critical", reason: "Deleting SSH keys" };
  }
  if (lower.includes(".openclaw") && lower.includes("remove-item")) {
    return { id: "win.fs:remove-openclaw", severity: "critical", reason: "Deleting OpenClaw config" };
  }
  if ((lower.includes("rd /s") || lower.includes("rmdir /s")) && !lower.includes("/tmp/")) {
    return { id: "win.fs:rd-recursive", severity: "critical", reason: "Recursive directory removal" };
  }
  if (lower.includes("del /s")) {
    return { id: "win.fs:del-recursive", severity: "critical", reason: "Recursive file deletion" };
  }
  if (lower.includes("taskkill") && lower.includes("/f") && lower.includes("svchost")) {
    return { id: "win.proc:kill-svchost", severity: "critical", reason: "Killing svchost" };
  }
  if (lower.includes("set-netfirewallprofile") && lower.includes("false")) {
    return { id: "win.fw:disable", severity: "high", reason: "Disabling Windows Firewall" };
  }
  
  // Then regex fallback for remaining patterns
  for (const rule of WINDOWS_DANGER_RULES) {
    if (rule.pattern.test(command)) {
      return { id: rule.id, severity: rule.severity, reason: rule.reason };
    }
  }
  return null;
}

// ============================================
// DCG binary fallback (unix commands)
// ============================================
function dcgEvaluate(command: string): string | null {
  try {
    const input = JSON.stringify({ tool_name: "Bash", tool_input: { command } });
    const result = execSync(
      `"${DCG_BIN}"`,
      { input, encoding: "utf-8", timeout: 5000, stdio: ["pipe", "pipe", "pipe"] }
    );
    const trimmed = result.trim();
    if (!trimmed) return null;
    const jsonMatch = trimmed.match(/\{[\s\S]*"hookSpecificOutput"[\s\S]*\}$/);
    if (!jsonMatch) return null;
    const parsed = JSON.parse(jsonMatch[0]);
    const hook = parsed.hookSpecificOutput;
    if (hook?.permissionDecision === "deny") {
      const rule = hook.ruleId || "unknown";
      const severity = hook.severity || "unknown";
      return `[${severity}] ${rule}: ${hook.permissionDecisionReason?.split("\n")[0] || "Dangerous command blocked"}`;
    }
    return null;
  } catch {
    return null; // fail-open
  }
}

// ============================================
// Plugin registration
// ============================================
function extractCommand(params: Record<string, unknown>): string | null {
  if (typeof params.command === "string") return params.command;
  if (typeof params.cmd === "string") return params.cmd;
  return null;
}

export default {
  id: "dcg-guard",
  name: "DCG Guard",

  register(api: any): void {
    if (typeof api.on !== "function") {
      console.warn("[dcg-guard] api.on not available!");
      return;
    }

    api.on("before_tool_call", (event: any) => {
      const toolName = event?.toolName || "";
      const params = event?.params || {};

      if (!SHELL_TOOLS.has(toolName.toLowerCase())) return;

      const command = extractCommand(params);
      if (!command) return;

      // 1. Check Windows/PowerShell patterns first (fast, no subprocess)
      const winResult = evaluateWindows(command);
      if (winResult) {
        console.warn(`[dcg-guard] BLOCKED [${winResult.severity}]: ${command}\n  Rule: ${winResult.id}\n  Reason: ${winResult.reason}`);
        return {
          block: true,
          blockReason: `🛡️ DCG Guard [${winResult.severity}] ${winResult.id}\n\n${winResult.reason}\n\nCommand: ${command}\n\nAsk Mat for permission before retrying.`,
        };
      }

      // 2. Fall back to DCG binary for unix-style commands
      const dcgResult = dcgEvaluate(command);
      if (dcgResult) {
        console.warn(`[dcg-guard] BLOCKED (DCG): ${command}\n  ${dcgResult}`);
        return {
          block: true,
          blockReason: `🛡️ DCG Guard: ${dcgResult}\n\nCommand: ${command}\n\nAsk Mat for permission before retrying.`,
        };
      }
    });

    console.log(`[dcg-guard] ✅ Registered: ${WINDOWS_DANGER_RULES.length} Windows rules + DCG binary fallback`);
  },
};
```

### index.ts

```typescript
/**
 * DCG Guard — OpenClaw plugin (cross-platform: Windows + Unix)
 *
 * 1. Checks PowerShell/cmd/unix dangerous patterns locally (fast, no subprocess)
 * 2. Falls back to DCG binary for additional unix-style rules (if installed)
 * Zero noise on safe commands. Hard block on destructive ones.
 */

import { execFileSync } from "node:child_process";
import { existsSync } from "node:fs";
import { platform, homedir } from "node:os";
import { join } from "node:path";

const IS_WIN = platform() === "win32";
const DCG_BIN =
  process.env.DCG_BIN ||
  (IS_WIN
    ? join(homedir(), ".local", "bin", "dcg.exe")
    : join(homedir(), ".local", "bin", "dcg"));

const SHELL_TOOLS = new Set(["exec", "bash"]);

// ============================================
// Built-in dangerous command patterns
// Works on ALL platforms, no binary needed
// ============================================

interface DangerRule {
  id: string;
  severity: "critical" | "high" | "medium";
  reason: string;
  test: (lower: string) => boolean;
}

const BUILTIN_RULES: DangerRule[] = [
  // === CRITICAL: Recursive deletion (cross-platform) ===
  { id: "fs:rm-rf", severity: "critical", reason: "Recursive forced deletion",
    test: (s) => s.includes("rm ") && s.includes("-r") && s.includes("-f") },
  { id: "fs:rm-rf-combined", severity: "critical", reason: "Recursive forced deletion",
    test: (s) => /rm\s+-rf\b/.test(s) },
  { id: "win.fs:remove-item-recurse", severity: "critical", reason: "Recursive deletion via Remove-Item",
    test: (s) => s.includes("remove-item") && s.includes("-recurse") },
  { id: "win.fs:del-recursive", severity: "critical", reason: "Recursive deletion via del /s",
    test: (s) => s.includes("del ") && s.includes("/s") },
  { id: "win.fs:rd-recursive", severity: "critical", reason: "Recursive directory removal",
    test: (s) => (s.includes("rd /s") || s.includes("rmdir /s")) },

  // === CRITICAL: Disk operations ===
  { id: "win.disk:format", severity: "critical", reason: "Disk format/wipe operation",
    test: (s) => s.includes("format-volume") || s.includes("clear-disk") },
  { id: "win.disk:format-drive", severity: "critical", reason: "Drive format via cmd",
    test: (s) => /format\s+[a-z]:/.test(s) },

  // === CRITICAL: System file tampering ===
  { id: "win.fs:remove-system", severity: "critical", reason: "Deleting system files",
    test: (s) => s.includes("remove-item") &&
      (s.includes("\\windows") || s.includes("\\system32") || s.includes("\\program files")) },
  { id: "fs:remove-sensitive", severity: "critical", reason: "Deleting sensitive config",
    test: (s) => s.includes("remove-item") &&
      (s.includes(".ssh") || s.includes(".openclaw") || s.includes(".claude")) },
  { id: "unix.fs:rm-home", severity: "critical", reason: "Deleting home directory contents",
    test: (s) => /rm\s+-rf\s+[~\/]/.test(s) },

  // === HIGH: Git destructive ===
  { id: "git:push-force", severity: "high", reason: "Force push overwrites remote history",
    test: (s) => s.includes("git push") && (s.includes("--force") || /\s-f\b/.test(s)) },
  { id: "git:reset-hard", severity: "high", reason: "Hard reset discards uncommitted changes",
    test: (s) => s.includes("git reset") && s.includes("--hard") },
  { id: "git:clean-f", severity: "high", reason: "git clean removes untracked files permanently",
    test: (s) => s.includes("git clean") && s.includes("-f") },
  { id: "git:branch-D", severity: "high", reason: "Force delete branch",
    test: (s) => /git\s+branch\s+-D\b/.test(s) },
  { id: "git:checkout-all", severity: "high", reason: "Checkout all files discards changes",
    test: (s) => s.includes("git checkout") && s.includes("-- .") },
  { id: "git:stash-drop", severity: "high", reason: "Dropping/clearing stash permanently",
    test: (s) => s.includes("git stash") && (s.includes("drop") || s.includes("clear")) },

  // === HIGH: Windows registry ===
  { id: "win.reg:remove-hklm", severity: "high", reason: "Removing HKLM registry keys",
    test: (s) => (s.includes("remove-itemproperty") || s.includes("reg delete")) && s.includes("hklm") },

  // === HIGH: Service/process ===
  { id: "win.proc:kill-svchost", severity: "critical", reason: "Killing svchost",
    test: (s) => s.includes("taskkill") && s.includes("/f") && s.includes("svchost") },

  // === HIGH: Firewall ===
  { id: "win.fw:disable", severity: "high", reason: "Disabling firewall",
    test: (s) => (s.includes("set-netfirewallprofile") && s.includes("false")) ||
      (s.includes("netsh") && s.includes("firewall") && s.includes("off")) },

  // === HIGH: Wildcard deletion ===
  { id: "win.fs:wildcard-recurse", severity: "high", reason: "Recursive wildcard deletion",
    test: (s) => s.includes("remove-item") && s.includes("*") && s.includes("-recurse") },

  // === MEDIUM: Environment corruption ===
  { id: "win.env:set-machine", severity: "medium", reason: "Modifying machine-level environment variables",
    test: (s) => (s.includes("setenvironmentvariable") && s.includes("machine")) ||
      (s.includes("setx") && s.includes("/m")) },
];

// Paths that are always safe to delete (temp, cache, test dirs)
const SAFE_PATH_PATTERNS = [
  /[/\\]temp[/\\]/i,
  /[/\\]tmp[/\\]/i,
  /[/\\]cache[/\\]/i,
  /[/\\]__pycache__[/\\]/i,
  /[/\\]node_modules[/\\]/i,
  /[/\\]\.cache[/\\]/i,
  /[/\\]AppData[/\\]Local[/\\]Temp[/\\]/i,
  /tmp_dcg_test/i,
  /\/tmp\//i,
];

function isSafePath(command: string): boolean {
  return SAFE_PATH_PATTERNS.some((p) => p.test(command));
}

/** Check command against built-in rules. Returns match or null. */
function evaluateBuiltin(
  command: string
): { id: string; severity: string; reason: string } | null {
  if (isSafePath(command)) return null;
  const lower = command.toLowerCase();
  for (const rule of BUILTIN_RULES) {
    if (rule.test(lower)) {
      return { id: rule.id, severity: rule.severity, reason: rule.reason };
    }
  }
  return null;
}

// ============================================
// DCG binary fallback (optional, unix)
// ============================================

function dcgEvaluate(command: string): string | null {
  if (!existsSync(DCG_BIN)) return null; // No DCG binary = skip silently

  try {
    const input = JSON.stringify({
      tool_name: "Bash",
      tool_input: { command },
    });

    const result = execFileSync(DCG_BIN, [], {
      input,
      encoding: "utf-8",
      timeout: 5000,
      stdio: ["pipe", "pipe", "pipe"],
    });

    const trimmed = result.trim();
    if (!trimmed) return null;

    const jsonMatch = trimmed.match(/\{[\s\S]*"hookSpecificOutput"[\s\S]*\}$/);
    if (!jsonMatch) return null;

    const parsed = JSON.parse(jsonMatch[0]);
    const hook = parsed.hookSpecificOutput;
    if (hook?.permissionDecision === "deny") {
      const rule = hook.ruleId || "unknown";
      const severity = hook.severity || "unknown";
      return `[${severity}] ${rule}: ${hook.permissionDecisionReason?.split("\n")[0] || "Dangerous command blocked"}`;
    }
    return null;
  } catch {
    return null; // fail-open
  }
}

// ============================================
// Plugin registration
// ============================================

interface PluginApi {
  on?(hookName: string, handler: (...args: unknown[]) => void): void;
}

interface BeforeToolCallEvent {
  toolName: string;
  params: Record<string, unknown>;
}

interface BeforeToolCallResult {
  block?: boolean;
  blockReason?: string;
}

function extractCommand(
  params: Record<string, unknown>
): string | null {
  if (typeof params.command === "string") return params.command;
  if (typeof params.cmd === "string") return params.cmd;
  return null;
}

export default {
  id: "dcg-guard",
  name: "DCG Guard",

  register(api: PluginApi): void {
    if (!api.on) {
      console.warn("[dcg-guard] api.on not available, cannot register before_tool_call hook");
      return;
    }

    api.on(
      "before_tool_call",
      (event: BeforeToolCallEvent): BeforeToolCallResult | void => {
        const { toolName, params } = event;

        if (!SHELL_TOOLS.has(toolName.toLowerCase())) return;

        const command = extractCommand(params);
        if (!command) return;

        // 1. Built-in pattern check (cross-platform, no subprocess, <1ms)
        const builtinResult = evaluateBuiltin(command);
        if (builtinResult) {
          console.warn(
            `[dcg-guard] BLOCKED [${builtinResult.severity}]: ${command}\n  Rule: ${builtinResult.id}\n  Reason: ${builtinResult.reason}`
          );
          return {
            block: true,
            blockReason: `🛡️ DCG Guard [${builtinResult.severity}] ${builtinResult.id}\n\n${builtinResult.reason}\n\nCommand: ${command}\n\nThis command was blocked because it is destructive or irreversible. Ask the user for explicit permission before retrying.`,
          };
        }

        // 2. DCG binary fallback (unix, ~27ms, optional)
        const dcgResult = dcgEvaluate(command);
        if (dcgResult) {
          console.warn(`[dcg-guard] BLOCKED (DCG): ${command}\n  ${dcgResult}`);
          return {
            block: true,
            blockReason: `🛡️ DCG Guard: ${dcgResult}\n\nCommand: ${command}\n\nThis command was blocked because it is destructive or irreversible. Ask the user for explicit permission before retrying.`,
          };
        }

        // Safe — pass through silently
      }
    );

    const dcgStatus = existsSync(DCG_BIN) ? `DCG binary: ${DCG_BIN}` : "DCG binary not found (built-in rules only)";
    console.log(
      `[dcg-guard] Registered: ${BUILTIN_RULES.length} built-in rules + ${dcgStatus}`
    );
  },
};
```

### install.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

echo "=== DCG Guard Installer ==="

# 1. Install DCG binary if missing
if ! command -v dcg &>/dev/null; then
  echo "[1/3] Installing DCG binary..."
  curl -sSL https://raw.githubusercontent.com/Dicklesworthstone/destructive_command_guard/master/install.sh | bash
  echo ""
else
  echo "[1/3] DCG binary already installed: $(which dcg)"
fi

# 2. Find plugin directory (where this script lives)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [[ ! -f "$SCRIPT_DIR/index.ts" ]]; then
  echo "ERROR: index.ts not found in $SCRIPT_DIR"
  exit 1
fi

# 3. Install as linked plugin + restart
if ! command -v openclaw &>/dev/null; then
  echo "ERROR: openclaw CLI not found. Install OpenClaw first: https://docs.openclaw.ai"
  exit 1
fi

echo "[2/3] Linking plugin into OpenClaw..."
openclaw plugins install -l "$SCRIPT_DIR" 2>&1

echo "[3/3] Restarting gateway..."
openclaw gateway restart 2>&1 || echo "NOTE: Gateway restart failed. Run 'openclaw gateway restart' manually."

echo ""
echo "=== DCG Guard installed ==="
echo "Dangerous commands (rm -rf, git push --force, etc.) are now blocked."
echo "Safe commands pass through silently with zero overhead."
```

### openclaw.plugin.json

```json
{
  "id": "dcg-guard",
  "name": "DCG Guard",
  "description": "Blocks dangerous shell commands via DCG (Dangerous Command Guard) before execution. Zero noise on safe commands, hard block on destructive ones.",
  "version": "1.1.0",
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "enabled": { "type": "boolean" },
      "dcgBin": { "type": "string", "description": "Path to DCG binary" }
    }
  }
}
```

### package.json

```json
{
  "name": "dcg-guard",
  "version": "1.1.0",
  "description": "DCG Guard - blocks dangerous shell commands via before_tool_call",
  "openclaw": {
    "extensions": ["./index.ts"]
  }
}
```

