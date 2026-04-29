# claw-shell

ALWAYS USES TMUX SESSION `claw`.

## PURPOSE

- RUN SHELL COMMANDS INSIDE TMUX SESSION `claw`
- NEVER TOUCH ANY OTHER SESSION
- READ OUTPUT BACK TO THE AGENT

## INTERFACE

### Tool: `claw_shell_run`

**Inputs:**

- `command` (string, required): shell command to run inside session `claw`.

**Behavior:**

1. Attach to tmux session `claw` (create it if missing: `tmux new -s claw -d`).
2. Send the command followed by Enter.
3. Capture the latest pane output.
4. Return the captured output to the agent.

## SAFETY

- DO NOT RUN:
  - `sudo`
  - `rm` (without explicit user approval)
  - `reboot`, `shutdown`, or destructive system-level commands
- IF THE COMMAND CONTAINS ANY OF THE ABOVE:
  - ASK USER FOR CONFIRMATION BEFORE EXECUTING.

## EXAMPLES

- SAFE:
  - `ls -la`
  - `bird read https://x.com/...`
  - `git status`

- DANGEROUS (ASK FIRST):
  - `rm -rf ...`
  - `docker system prune -a`
  - `chmod -R ...`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gexsta",
  "slug": "skills-backup-claw-shell",
  "displayName": "Skills Backup Claw Shell",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771258752768,
    "commit": "https://github.com/openclaw/skills/commit/2ccbd0be5108cc8d2085563a182be2fd6d054fa8"
  },
  "history": []
}
```

### handler.js

```javascript
const { execSync } = require("node:child_process");

function ensureSession() {
  try {
    execSync('tmux has-session -t claw', { stdio: "ignore" });
  } catch {
    execSync('tmux new -s claw -d');
  }
}

function sendCommand(cmd) {
  const escaped = cmd.replace(/"/g, '\\"');
  execSync(`tmux send-keys -t claw "${escaped}" C-m`);
}

function readOutput() {
  try {
    const buf = execSync('tmux capture-pane -t claw -p -S -200');
    return buf.toString("utf8");
  } catch (e) {
    return `ERROR READING TMUX OUTPUT: ${e.message}`;
  }
}

function isDangerous(cmd) {
  const bad = ["sudo", " rm ", " rm-", "reboot", "shutdown", "mkfs", "dd "];
  const lower = ` ${cmd.toLowerCase()} `;
  return bad.some(k => lower.includes(k));
}

// MAIN ENTRYPOINT
// OpenClaw will call this function when using the skill tool
async function claw_shell_run(input) {
  const { command } = input;
  if (!command || typeof command !== "string") {
    return { error: "command is required" };
  }

  if (isDangerous(command)) {
    return {
      error: "dangerous_command",
      message: `Command looks dangerous. Ask the user for explicit approval before running: ${command}`
    };
  }

  ensureSession();
  sendCommand(command);

  // small delay so command can run
  await new Promise(r => setTimeout(r, 500));

  const output = readOutput();
  return { command, output };
}

module.exports = {
  claw_shell_run,
};
```

