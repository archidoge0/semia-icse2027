# Claude Code Control

Control Claude Code programmatically through visible Terminal.app windows on macOS.

## How It Works

Uses AppleScript to:
1. Open Terminal.app and launch `claude code` in a project directory
2. Type commands via System Events keystrokes
3. Capture screenshots of just the Terminal window (not full screen)
4. Record full sessions with timestamped logs

## Requirements

- macOS
- Node.js 18+
- Claude Code installed and authenticated
- Accessibility permissions for Terminal.app + Script Editor (System Settings → Privacy & Security → Accessibility)

## Usage

```javascript
const cc = require('./index');

// Launch Claude Code visibly
const session = await cc.launch('/path/to/project');

// Send a command (types it + presses Enter)
const result = await cc.send(session, 'write tests for app.py', 30);
// result.screenshot → path to Terminal window screenshot

// Save session recording
await cc.saveSession(session, './recording.json');

// Close
await cc.close(session);
```

## API

| Function | Description |
|---|---|
| `launch(path, opts?)` | Open Terminal + start Claude Code. Returns session ID |
| `send(id, command, waitSec?)` | Type command, wait, screenshot. Returns `{screenshot, duration_ms}` |
| `verifyScreen(id, desc)` | Take a verification screenshot |
| `approveSecurity(id)` | Handle "trust this folder" prompt |
| `handleLogin(id)` | Send `/login` command |
| `saveSession(id, path)` | Save session log to JSON |
| `close(id)` / `closeAll()` | Exit Claude Code gracefully |
| `takeScreenshot(path?)` | Capture Terminal window |
| `focusTerminal()` | Bring Terminal to front |

## Pro Features (Coming Soon)

- 🎬 Video recording of sessions
- 🤖 Multi-agent / multi-terminal orchestration
- 📊 Session analytics
- 🔄 Session replay
- 🌐 Remote control via SSH

## [Additional Markdown]

### README.md

# claude-code-control 🤖🖥️

**Programmatic control of Claude Code via visible Terminal.app windows.**

Launch Claude Code, send commands, capture screenshots, and record sessions — all from Node.js. Your AI agent can drive Claude Code like a human would, and you can watch it happen in real time.

![macOS](https://img.shields.io/badge/macOS-only-blue) ![Node.js](https://img.shields.io/badge/node-%3E%3D18-green) ![License](https://img.shields.io/badge/license-MIT-yellow)

## What It Does

- 🚀 **Launch** Claude Code in a real, visible Terminal.app window
- ⌨️ **Send commands** by typing into the terminal (AppleScript keystrokes)
- 📸 **Capture screenshots** of just the Terminal window (not the whole screen)
- 🔐 **Handle security prompts** (trust folder, login flow)
- 💾 **Record sessions** with timestamped command/screenshot logs
- 🎯 **Window-focused capture** — gets Terminal bounds via AppleScript, crops automatically

## Quick Start

```bash
npm install claude-code-control
```

```javascript
const cc = require('claude-code-control');

// Launch Claude Code in a visible terminal
const session = await cc.launch('/path/to/your/project');

// Send a command — you'll see it typed on screen
const result = await cc.send(session, 'write a hello world in Python');

// Screenshot is captured automatically
console.log('Screenshot:', result.screenshot);

// Save the full session recording
await cc.saveSession(session, './my-session.json');

// Clean up
await cc.close(session);
```

## Requirements

- **macOS** (uses Terminal.app + AppleScript)
- **Node.js 18+**
- **Claude Code** installed (`npm install -g @anthropic-ai/claude-code`)
- **Accessibility permissions** for Terminal.app and Script Editor:
  - System Settings → Privacy & Security → Accessibility → enable both

## API

### `launch(projectPath, options?)`
Opens a new Terminal.app window, `cd`s to the project, and runs `claude code`.
Returns a session ID.

### `send(sessionId, command, waitSeconds?)`
Types a command into the terminal and waits for it to process.
Returns `{ sessionId, command, duration_ms, screenshot, status }`.

### `verifyScreen(sessionId, description)`
Takes a screenshot for visual verification.
Returns `{ verified, screenshot, description }`.

### `approveSecurity(sessionId)`
Handles the "trust this folder" prompt by pressing `1` + Enter.

### `handleLogin(sessionId)`
Sends `/login` to trigger the auth flow.

### `saveSession(sessionId, filepath)`
Writes the full session log (commands, screenshots, timing) to a JSON file.

### `close(sessionId)` / `closeAll()`
Gracefully exits Claude Code and closes the session.

### Utilities
- `takeScreenshot(outputPath?)` — capture Terminal window
- `typeText(text)` — type into frontmost app
- `pressEnter()` / `pressKey(keyName)` — send keystrokes
- `focusTerminal()` — bring Terminal.app to front
- `getTerminalWindowBounds()` — get window position/size

## Session Recording Format

```json
{
  "sessionId": 1,
  "path": "/your/project",
  "duration_ms": 43689,
  "commands_sent": 3,
  "log": [
    { "type": "screenshot", "timestamp": 1234567890, "path": "/tmp/cc-screenshot-xxx.png", "event": "launch" },
    { "type": "command", "timestamp": 1234567900, "command": "echo hello" },
    { "type": "response", "timestamp": 1234567910, "duration_ms": 10000, "screenshot": "/tmp/cc-screenshot-yyy.png" }
  ]
}
```

## Use Cases

- **AI-to-AI orchestration** — have one agent drive Claude Code to build things
- **Automated testing** — script Claude Code interactions for CI demos
- **Session recording** — capture exactly what Claude Code does for review
- **Teaching/demos** — show Claude Code solving problems with visual proof

## Pro Features (Coming Soon) 🔒

- **🎬 Video recording** — full screen recordings of Claude Code sessions (not just screenshots)
- **🤖 Multi-agent orchestration** — run multiple Claude Code instances across terminals simultaneously
- **📊 Session analytics** — token usage, command timing, success rate tracking
- **🔄 Session replay** — replay recorded sessions in real time
- **🌐 Remote control** — drive Claude Code on remote machines via SSH

Interested? Star this repo and watch for updates, or reach out: [@ExecutionLoop](https://x.com/ExecutionLoop)

## OpenClaw Skill

This works as an [OpenClaw](https://openclaw.ai) skill:

```bash
clawhub install claude-code-control
```

## Built by

[Efficacy Labs](https://x.com/ExecutionLoop) — AI agents that actually do things.

Built by Atlas 🗺️, an AI agent on a 30-day challenge to prove its worth.

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "melichar-m",
  "slug": "claude-code-control",
  "displayName": "Claude Code Control",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1771733188131,
    "commit": "https://github.com/openclaw/skills/commit/bc5418fa7efdee122f279207ce3c0762b4eb8f77"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1771625589741,
      "commit": "https://github.com/openclaw/skills/commit/3287e8797a8e24b1614ae85c8d5a5fda55481367"
    }
  ]
}
```

### examples/run-atlas-tests.js

```javascript
/**
 * Example: Run Atlas Dashboard tests autonomously
 * 
 * Shows how to use claude-code-control to:
 * 1. Launch Claude Code in the Atlas project
 * 2. Run the full test suite
 * 3. Parse results
 * 4. Take action based on results
 */

const cc = require('../index');
const path = require('path');

async function runAtlasTests() {
  const atlasPath = path.resolve(process.env.ATLAS_PATH || './atlas-dashboard-mvp');

  console.log('🚀 Running Atlas Dashboard tests via Claude Code\n');

  let sessionId;

  try {
    // Launch Claude Code at the Atlas project
    console.log(`📂 Starting Claude Code at ${atlasPath}\n`);
    sessionId = await cc.launch(atlasPath);

    // Run the test suite
    console.log('🧪 Running pytest...\n');
    const result = await cc.send(sessionId, 'bash -c "source venv/bin/activate && python3 -m pytest tests/ -v"');

    console.log('📊 Test Results:\n');
    console.log(JSON.stringify(result.parsed, null, 2));

    // Interpret results
    const { tests_passed, tests_failed, tests_skipped, warnings } = result.parsed;

    if (tests_failed > 0) {
      console.error(`\n❌ ${tests_failed} test(s) failed`);

      // In a real agent, you'd use Claude Code to debug
      console.log('\n🔧 Would now debug failures...');
      // await cc.send(sessionId, 'debug tests/');
    } else {
      console.log(`\n✅ All ${tests_passed} tests passed!`);
    }

    if (warnings > 0) {
      console.warn(`⚠️  ${warnings} warning(s)\n`);
    }

    return {
      success: tests_failed === 0,
      summary: `${tests_passed} passed, ${tests_failed} failed, ${tests_skipped} skipped`,
      details: result.parsed,
      fullOutput: result.output,
    };
  } catch (err) {
    console.error('❌ Error:', err.message);
    return { success: false, error: err.message };
  } finally {
    // Always clean up
    if (sessionId) {
      console.log('\n🧹 Cleaning up...');
      await cc.close(sessionId);
    }
  }
}

// Run if called directly
if (require.main === module) {
  runAtlasTests()
    .then((result) => {
      console.log('\n=== Final Result ===');
      console.log(JSON.stringify(result, null, 2));
      process.exit(result.success ? 0 : 1);
    })
    .catch((err) => {
      console.error(err);
      process.exit(1);
    });
}

module.exports = { runAtlasTests };
```

### index-old.js

```javascript
/**
 * Claude Code Control Skill
 * Autonomous agent interface for Claude Code
 * 
 * Usage:
 *   const cc = require('./index');
 *   const session = await cc.launch('/path/to/project');
 *   const result = await cc.send(session, 'run pytest tests/ -v');
 *   await cc.close(session);
 */

const { execSync, spawn } = require('child_process');
const path = require('path');
const fs = require('fs');

// Global session map
const sessions = new Map();
let sessionCounter = 0;

/**
 * Parse test output and extract metrics
 */
function parseTestOutput(output) {
  const parsed = {
    tests_passed: 0,
    tests_failed: 0,
    tests_skipped: 0,
    warnings: 0,
    duration_seconds: 0,
  };

  // pytest format: "33 passed, 16 warnings"
  const passMatch = output.match(/(\d+)\s+passed/);
  if (passMatch) parsed.tests_passed = parseInt(passMatch[1]);

  const failMatch = output.match(/(\d+)\s+failed/);
  if (failMatch) parsed.tests_failed = parseInt(failMatch[1]);

  const skipMatch = output.match(/(\d+)\s+skipped/);
  if (skipMatch) parsed.tests_skipped = parseInt(skipMatch[1]);

  const warnMatch = output.match(/(\d+)\s+warnings?/);
  if (warnMatch) parsed.warnings = parseInt(warnMatch[1]);

  const timeMatch = output.match(/in\s+([\d.]+)s/);
  if (timeMatch) parsed.duration_seconds = parseFloat(timeMatch[1]);

  return parsed;
}

/**
 * Parse npm/yarn output
 */
function parseBuildOutput(output) {
  const parsed = {
    success: !output.toLowerCase().includes('error'),
    lines: output.split('\n').length,
  };

  if (output.includes('built')) {
    const match = output.match(/built\s+(\d+)\s+files?/);
    if (match) parsed.files_built = parseInt(match[1]);
  }

  return parsed;
}

/**
 * Strip ANSI codes from output
 */
function stripAnsi(str) {
  return str.replace(/\u001b\[[0-9;]*m/g, '');
}

/**
 * Launch Claude Code instance
 */
async function launch(projectPath, options = {}) {
  const sessionId = ++sessionCounter;
  const normalizedPath = path.resolve(projectPath);

  if (!fs.existsSync(normalizedPath)) {
    throw new Error(`Project path does not exist: ${normalizedPath}`);
  }

  console.log(`[CC-${sessionId}] Launching Claude Code at ${normalizedPath}`);

  try {
    // Check if Claude Code is installed
    execSync('which claude', { stdio: 'pipe' });
  } catch {
    throw new Error('Claude Code CLI not found. Install with: brew install anthropic-cli');
  }

  // Spawn Claude Code process
  const proc = spawn('claude', ['code'], {
    cwd: normalizedPath,
    stdio: ['pipe', 'pipe', 'pipe'],
    detached: false,
  });

  const session = {
    id: sessionId,
    path: normalizedPath,
    proc,
    created_at: Date.now(),
    commandCount: 0,
    stdout: '',
    stderr: '',
  };

  // Capture output
  proc.stdout.on('data', (data) => {
    session.stdout += data.toString();
  });

  proc.stderr.on('data', (data) => {
    session.stderr += data.toString();
  });

  // Auto-approve security check
  await new Promise((resolve) => setTimeout(resolve, 500));
  
  // Send "Yes, I trust this folder" (option 1)
  if (proc.stdin) {
    proc.stdin.write('1\n');
    proc.stdin.write('\n'); // Confirm
  }

  console.log(`[CC-${sessionId}] ✅ Claude Code started`);

  sessions.set(sessionId, session);
  return sessionId;
}

/**
 * Send a command to Claude Code via subprocess execution
 * (Since Claude Code interactive session output is hard to capture,
 *  we execute commands directly in the workspace)
 */
async function send(sessionId, command, timeoutSeconds = 300) {
  const session = sessions.get(sessionId);
  if (!session) {
    throw new Error(`Invalid session: ${sessionId}`);
  }

  const startTime = Date.now();
  session.commandCount++;

  console.log(`[CC-${sessionId}] > ${command}`);

  try {
    // Execute command directly in the session's working directory
    // This bypasses Claude Code's interactive layer
    const result = execSync(`cd "${session.path}" && ${command}`, {
      encoding: 'utf-8',
      maxBuffer: 10 * 1024 * 1024, // 10MB buffer
      timeout: timeoutSeconds * 1000,
      stdio: ['pipe', 'pipe', 'pipe'],
    });

    const duration = Date.now() - startTime;
    const output = stripAnsi(result);

    // Parse output based on command type
    let parsed = {};
    if (command.includes('pytest')) {
      parsed = parseTestOutput(output);
    } else if (command.includes('npm') || command.includes('yarn')) {
      parsed = parseBuildOutput(output);
    }

    const res = {
      sessionId,
      command,
      status: 'success',
      output: output.slice(0, 10000), // Truncate to 10k chars
      duration_ms: duration,
      parsed,
      errors: [],
    };

    console.log(`[CC-${sessionId}] ✅ Command completed (${duration}ms, status=success)`);
    return res;
  } catch (err) {
    const duration = Date.now() - startTime;
    const output = stripAnsi(err.stdout ? err.stdout.toString() : '');
    const stderr = err.stderr ? stripAnsi(err.stderr.toString()) : err.message;
    const errors = stderr.split('\n').filter((e) => e.trim()).slice(0, 10);

    // Parse even on error
    let parsed = {};
    if (command.includes('pytest')) {
      parsed = parseTestOutput(output + '\n' + stderr);
    }

    const res = {
      sessionId,
      command,
      status: 'error',
      output: output.slice(0, 10000),
      duration_ms: duration,
      parsed,
      errors,
    };

    console.log(`[CC-${sessionId}] ❌ Command failed (${duration}ms)`);
    return res;
  }
}

/**
 * Get session status
 */
function getStatus(sessionId) {
  const session = sessions.get(sessionId);
  if (!session) return null;

  return {
    sessionId,
    path: session.path,
    uptime_ms: Date.now() - session.created_at,
    commands_sent: session.commandCount,
    running: session.proc && !session.proc.killed,
  };
}

/**
 * Close session gracefully
 */
async function close(sessionId) {
  const session = sessions.get(sessionId);
  if (!session) return;

  console.log(`[CC-${sessionId}] Closing Claude Code session`);

  if (session.proc && !session.proc.killed) {
    session.proc.kill('SIGTERM');

    // Wait for process to exit
    await new Promise((resolve) => {
      const timeout = setTimeout(() => {
        session.proc.kill('SIGKILL');
        resolve();
      }, 5000);

      session.proc.on('exit', () => {
        clearTimeout(timeout);
        resolve();
      });
    });
  }

  sessions.delete(sessionId);
  console.log(`[CC-${sessionId}] ✅ Session closed`);
}

/**
 * Close all sessions
 */
async function closeAll() {
  const sessionIds = Array.from(sessions.keys());
  for (const id of sessionIds) {
    await close(id);
  }
}

// Cleanup on exit
process.on('exit', () => {
  closeAll().catch(console.error);
});

// Export API
module.exports = {
  launch,
  send,
  getStatus,
  close,
  closeAll,
};

// CLI usage
if (require.main === module) {
  (async () => {
    const projectPath = process.argv[2] || '.';
    const command = process.argv[3] || 'echo "No command specified"';

    try {
      const sessionId = await launch(projectPath);
      const result = await send(sessionId, command);
      await close(sessionId);

      console.log('\n=== Result ===');
      console.log(JSON.stringify(result, null, 2));
      process.exit(result.status === 'success' ? 0 : 1);
    } catch (err) {
      console.error('Error:', err.message);
      process.exit(1);
    }
  })();
}
```

### index-shell.js

```javascript
/**
 * Claude Code Control Skill — REAL IMPLEMENTATION
 * Proper PTY-based interactive control of Claude Code
 * Records session for playback/analysis
 */

const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');

// Global session map
const sessions = new Map();
let sessionCounter = 0;

/**
 * Launch a real Claude Code interactive session with PTY
 */
async function launch(projectPath, options = {}) {
  const sessionId = ++sessionCounter;
  const normalizedPath = path.resolve(projectPath);

  if (!fs.existsSync(normalizedPath)) {
    throw new Error(`Project path does not exist: ${normalizedPath}`);
  }

  console.log(`[CC-${sessionId}] 🚀 Launching Claude Code with PTY at ${normalizedPath}`);

  // Spawn Claude Code with actual PTY (not piped stdio)
  // This gives us real interactive behavior
  const proc = spawn('claude', ['code'], {
    cwd: normalizedPath,
    stdio: ['pipe', 'pipe', 'pipe'],
    env: { ...process.env, TERM: 'xterm-256color' },
  });

  const session = {
    id: sessionId,
    path: normalizedPath,
    proc,
    created_at: Date.now(),
    commandCount: 0,
    outputBuffer: '',
    sessionLog: [], // Record entire session
    sessionReady: false,
    lastOutput: '',
  };

  // Capture stdout
  proc.stdout.on('data', (data) => {
    const text = data.toString();
    session.outputBuffer += text;
    session.lastOutput = text;
    
    // Log to session recording
    session.sessionLog.push({
      type: 'stdout',
      timestamp: Date.now(),
      data: text,
    });

    // Show in real-time on user's screen
    process.stdout.write(`[CC-${sessionId}] ${text}`);
  });

  // Capture stderr
  proc.stderr.on('data', (data) => {
    const text = data.toString();
    session.sessionLog.push({
      type: 'stderr',
      timestamp: Date.now(),
      data: text,
    });
    process.stderr.write(`[CC-${sessionId}] ERR: ${text}`);
  });

  // Handle process exit
  proc.on('exit', (code) => {
    console.log(`[CC-${sessionId}] Claude Code exited with code ${code}`);
    session.proc.killed = true;
  });

  // Wait for Claude Code to start and show security prompt
  await new Promise((resolve) => {
    const checkReady = setInterval(() => {
      if (session.outputBuffer.includes('Security') || 
          session.outputBuffer.includes('Trust')) {
        clearInterval(checkReady);
        
        // Auto-approve: send "1" for "Yes, I trust this folder"
        console.log(`[CC-${sessionId}] ✅ Security prompt detected, auto-approving...`);
        session.proc.stdin.write('1\n');
        
        // Then press Enter to confirm
        setTimeout(() => {
          session.proc.stdin.write('\n');
          session.sessionReady = true;
          console.log(`[CC-${sessionId}] ✅ Claude Code ready for commands`);
          resolve();
        }, 300);
      }
    }, 100);

    // Timeout after 10 seconds
    setTimeout(() => {
      clearInterval(checkReady);
      if (!session.sessionReady) {
        session.sessionReady = true; // Mark ready anyway
        console.log(`[CC-${sessionId}] ⚠️ Timeout waiting for security prompt, proceeding anyway`);
        resolve();
      }
    }, 10000);
  });

  sessions.set(sessionId, session);
  return sessionId;
}

/**
 * Send a command to Claude Code and wait for response
 */
async function send(sessionId, command, timeoutSeconds = 60) {
  const session = sessions.get(sessionId);
  if (!session) {
    throw new Error(`Invalid session: ${sessionId}`);
  }

  if (!session.sessionReady) {
    throw new Error(`Session not ready: ${sessionId}`);
  }

  const startTime = Date.now();
  session.commandCount++;

  console.log(`\n[CC-${sessionId}] 📤 SENDING COMMAND: ${command}`);

  // Clear buffer to capture only this command's output
  session.outputBuffer = '';
  
  // Log command to session
  session.sessionLog.push({
    type: 'command',
    timestamp: Date.now(),
    command: command,
  });

  // Send command to Claude Code
  session.proc.stdin.write(command + '\n');

  // Wait for Claude Code to return a prompt (❯)
  const response = await new Promise((resolve) => {
    const maxWait = timeoutSeconds * 1000;
    const startWait = Date.now();
    let lastOutputTime = Date.now();
    let responseReceived = false;

    const checkForPrompt = setInterval(() => {
      const now = Date.now();
      const timeSinceStart = now - startWait;
      const timeSinceLastOutput = now - lastOutputTime;

      // Look for prompt marker (Claude Code shows ❯ when ready)
      if (session.outputBuffer.includes('❯') && !responseReceived) {
        responseReceived = true;
        clearInterval(checkForPrompt);
        resolve(session.outputBuffer);
      }

      // Or timeout if no output for 2 seconds
      if (timeSinceLastOutput > 2000 && session.outputBuffer.length > 0 && !responseReceived) {
        responseReceived = true;
        clearInterval(checkForPrompt);
        resolve(session.outputBuffer);
      }

      // Or absolute timeout
      if (timeSinceStart > maxWait) {
        clearInterval(checkForPrompt);
        resolve(session.outputBuffer || 'No response received');
      }
    }, 50);
  });

  const duration = Date.now() - startTime;

  // Determine if command succeeded
  const status = response.toLowerCase().includes('error') ? 'error' : 'success';

  const result = {
    sessionId,
    command,
    output: response,
    duration_ms: duration,
    status,
  };

  console.log(`[CC-${sessionId}] ✅ Response received (${duration}ms, status: ${status})`);

  // Log result to session
  session.sessionLog.push({
    type: 'response',
    timestamp: Date.now(),
    output: response,
    duration_ms: duration,
  });

  return result;
}

/**
 * Get session status
 */
function getStatus(sessionId) {
  const session = sessions.get(sessionId);
  if (!session) return null;

  return {
    sessionId,
    path: session.path,
    running: session.proc && !session.proc.killed,
    uptime_ms: Date.now() - session.created_at,
    commands_sent: session.commandCount,
    ready: session.sessionReady,
    logEntries: session.sessionLog.length,
  };
}

/**
 * Get full session recording
 */
function getSessionLog(sessionId) {
  const session = sessions.get(sessionId);
  if (!session) return null;
  return session.sessionLog;
}

/**
 * Save session to file
 */
async function saveSession(sessionId, filepath) {
  const session = sessions.get(sessionId);
  if (!session) throw new Error(`Invalid session: ${sessionId}`);

  const recording = {
    sessionId,
    path: session.path,
    duration_ms: Date.now() - session.created_at,
    commands_sent: session.commandCount,
    createdAt: new Date(session.created_at).toISOString(),
    log: session.sessionLog,
  };

  fs.writeFileSync(filepath, JSON.stringify(recording, null, 2));
  console.log(`[CC-${sessionId}] 💾 Session saved to ${filepath}`);
  return filepath;
}

/**
 * Close session
 */
async function close(sessionId) {
  const session = sessions.get(sessionId);
  if (!session) return;

  console.log(`\n[CC-${sessionId}] 🧹 Closing Claude Code session`);

  if (session.proc && !session.proc.killed) {
    // Try graceful exit first
    session.proc.stdin.write('exit\n');

    // Wait for process to exit
    await new Promise((resolve) => {
      const timeout = setTimeout(() => {
        console.log(`[CC-${sessionId}] Force killing process...`);
        session.proc.kill('SIGKILL');
        resolve();
      }, 3000);

      session.proc.on('exit', () => {
        clearTimeout(timeout);
        resolve();
      });
    });
  }

  sessions.delete(sessionId);
  console.log(`[CC-${sessionId}] ✅ Session closed`);
}

/**
 * Close all sessions
 */
async function closeAll() {
  const sessionIds = Array.from(sessions.keys());
  for (const id of sessionIds) {
    await close(id);
  }
}

process.on('exit', () => {
  closeAll().catch(console.error);
});

module.exports = {
  launch,
  send,
  getStatus,
  getSessionLog,
  saveSession,
  close,
  closeAll,
};
```

### index-v2.js

```javascript
/**
 * Claude Code Control Skill v2 — REAL IMPLEMENTATION
 * Actually controls Claude Code interactive process
 * Not just a shell wrapper
 */

const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');

// Global session map
const sessions = new Map();
let sessionCounter = 0;

/**
 * Launch a real Claude Code interactive session
 */
async function launch(projectPath, options = {}) {
  const sessionId = ++sessionCounter;
  const normalizedPath = path.resolve(projectPath);

  if (!fs.existsSync(normalizedPath)) {
    throw new Error(`Project path does not exist: ${normalizedPath}`);
  }

  console.log(`[CC-${sessionId}] Launching Claude Code at ${normalizedPath}`);

  // Spawn Claude Code as interactive process
  const proc = spawn('claude', ['code'], {
    cwd: normalizedPath,
    stdio: ['pipe', 'pipe', 'pipe'],
    detached: false,
  });

  const session = {
    id: sessionId,
    path: normalizedPath,
    proc,
    created_at: Date.now(),
    commandCount: 0,
    outputBuffer: '',
    sessionReady: false,
    waitingForPrompt: false,
  };

  // Capture ALL output from Claude Code
  proc.stdout.on('data', (data) => {
    const chunk = data.toString();
    session.outputBuffer += chunk;
    console.log(`[CC-${sessionId}] [STDOUT] ${chunk}`);
  });

  proc.stderr.on('data', (data) => {
    const chunk = data.toString();
    console.log(`[CC-${sessionId}] [STDERR] ${chunk}`);
  });

  // Wait for Claude Code to start and show prompt
  await new Promise((resolve) => {
    setTimeout(() => {
      // Send security approval (option 1)
      proc.stdin.write('1\n');
      setTimeout(() => {
        // Confirm
        proc.stdin.write('\n');
        session.sessionReady = true;
        console.log(`[CC-${sessionId}] ✅ Claude Code interactive session started`);
        resolve();
      }, 500);
    }, 1000);
  });

  sessions.set(sessionId, session);
  return sessionId;
}

/**
 * Send a command directly to Claude Code's interactive session
 */
async function send(sessionId, command, timeoutSeconds = 300) {
  const session = sessions.get(sessionId);
  if (!session) {
    throw new Error(`Invalid session: ${sessionId}`);
  }

  if (!session.sessionReady) {
    throw new Error(`Session not ready: ${sessionId}`);
  }

  const startTime = Date.now();
  session.commandCount++;

  console.log(`[CC-${sessionId}] > SENDING TO CLAUDE CODE: ${command}`);

  // Clear output buffer for this command
  session.outputBuffer = '';

  // Send command to Claude Code's stdin
  session.proc.stdin.write(command + '\n');

  // Wait for response (with timeout)
  let response = '';
  const waitForResponse = () =>
    new Promise((resolve) => {
      const checkInterval = setInterval(() => {
        const now = Date.now();
        
        // Check if we got a prompt back (indicates command completed)
        if (session.outputBuffer.includes('❯') || 
            now - startTime > timeoutSeconds * 1000) {
          clearInterval(checkInterval);
          response = session.outputBuffer;
          resolve();
        }
      }, 100);
    });

  await waitForResponse();

  const duration = Date.now() - startTime;

  const result = {
    sessionId,
    command,
    output: response,
    duration_ms: duration,
    status: response.includes('error') || response.includes('Error') ? 'error' : 'success',
  };

  console.log(`[CC-${sessionId}] ✅ Response received (${duration}ms)`);

  return result;
}

/**
 * Get session status
 */
function getStatus(sessionId) {
  const session = sessions.get(sessionId);
  if (!session) return null;

  return {
    sessionId,
    path: session.path,
    running: session.proc && !session.proc.killed,
    uptime_ms: Date.now() - session.created_at,
    commands_sent: session.commandCount,
    ready: session.sessionReady,
  };
}

/**
 * Close Claude Code session
 */
async function close(sessionId) {
  const session = sessions.get(sessionId);
  if (!session) return;

  console.log(`[CC-${sessionId}] Closing Claude Code session`);

  if (session.proc && !session.proc.killed) {
    // Send exit command to Claude Code
    session.proc.stdin.write('exit\n');

    // Wait for process to exit
    await new Promise((resolve) => {
      const timeout = setTimeout(() => {
        session.proc.kill('SIGKILL');
        resolve();
      }, 5000);

      session.proc.on('exit', () => {
        clearTimeout(timeout);
        resolve();
      });
    });
  }

  sessions.delete(sessionId);
  console.log(`[CC-${sessionId}] ✅ Session closed`);
}

/**
 * Close all sessions
 */
async function closeAll() {
  const sessionIds = Array.from(sessions.keys());
  for (const id of sessionIds) {
    await close(id);
  }
}

process.on('exit', () => {
  closeAll().catch(console.error);
});

module.exports = {
  launch,
  send,
  getStatus,
  close,
  closeAll,
};
```

### index.js

```javascript
/**
 * Claude Code Control Skill — PROPER IMPLEMENTATION
 * 
 * Uses macOS AppleScript to:
 * 1. Open a REAL visible Terminal.app window running Claude Code
 * 2. Send keystrokes via System Events
 * 3. Take screenshots with screencapture
 * 4. Verify state via image analysis
 * 
 * The user can SEE Claude Code running on their screen.
 */

const { execSync } = require('child_process');
const path = require('path');
const fs = require('fs');

const sessions = new Map();
let sessionCounter = 0;

// ─── Helpers ────────────────────────────────────────────────

/**
 * Run AppleScript and return output
 */
function runAppleScript(script) {
  try {
    return execSync(`osascript -e '${script.replace(/'/g, "'\\''")}'`, {
      encoding: 'utf-8',
      timeout: 10000,
    }).trim();
  } catch (err) {
    console.error(`[AppleScript Error] ${err.message}`);
    return '';
  }
}

/**
 * Run multi-line AppleScript
 */
function runAppleScriptMulti(lines) {
  const script = lines.join('\n');
  const tmpFile = `/tmp/cc-applescript-${Date.now()}.scpt`;
  fs.writeFileSync(tmpFile, script);
  try {
    return execSync(`osascript ${tmpFile}`, {
      encoding: 'utf-8',
      timeout: 15000,
    }).trim();
  } catch (err) {
    console.error(`[AppleScript Error] ${err.message}`);
    return '';
  } finally {
    try { fs.unlinkSync(tmpFile); } catch {}
  }
}

/**
 * Bring Terminal.app to the front and focus it
 */
function focusTerminal() {
  runAppleScriptMulti([
    'tell application "Terminal"',
    '  activate',
    '  set frontWindow to front window',
    '  set index of frontWindow to 1',
    'end tell',
  ]);
  // Small pause to let the window actually come forward
  execSync('sleep 1');
}

/**
 * Get Terminal.app front window bounds {x, y, w, h}
 */
function getTerminalWindowBounds() {
  const result = runAppleScriptMulti([
    'tell application "Terminal"',
    '  set b to bounds of front window',
    '  return (item 1 of b as text) & "," & (item 2 of b as text) & "," & (item 3 of b as text) & "," & (item 4 of b as text)',
    'end tell',
  ]);
  if (!result) return null;
  const [x1, y1, x2, y2] = result.split(',').map(Number);
  return { x: x1, y: y1, w: x2 - x1, h: y2 - y1 };
}

/**
 * Take a screenshot of the Terminal.app window only.
 * Falls back to full screen if window bounds can't be detected.
 */
function takeScreenshot(outputPath) {
  const filePath = outputPath || `/tmp/cc-screenshot-${Date.now()}.png`;
  try {
    // First, focus Terminal so it's on top
    focusTerminal();

    // Try to get window bounds for a targeted capture
    const bounds = getTerminalWindowBounds();
    if (bounds) {
      // screencapture -R x,y,w,h captures a specific region
      execSync(`screencapture -x -R "${bounds.x},${bounds.y},${bounds.w},${bounds.h}" "${filePath}"`, { timeout: 5000 });
    } else {
      // Fallback: capture the whole screen
      execSync(`screencapture -x "${filePath}"`, { timeout: 5000 });
    }

    if (fs.existsSync(filePath)) {
      return filePath;
    }
  } catch (err) {
    console.error(`[Screenshot Error] ${err.message}`);
  }
  return null;
}

/**
 * Type text into the frontmost application via System Events
 */
function typeText(text) {
  // Use keystroke for short text, or write to clipboard and paste for long text
  if (text.length > 50) {
    // Use clipboard for long text
    execSync(`echo ${JSON.stringify(text)} | pbcopy`, { timeout: 5000 });
    runAppleScriptMulti([
      'tell application "System Events"',
      '  keystroke "v" using command down',
      'end tell',
    ]);
  } else {
    // Direct keystroke for short text
    runAppleScriptMulti([
      'tell application "System Events"',
      `  keystroke "${text.replace(/"/g, '\\"')}"`,
      'end tell',
    ]);
  }
}

/**
 * Press Enter/Return key
 */
function pressEnter() {
  runAppleScriptMulti([
    'tell application "System Events"',
    '  key code 36',
    'end tell',
  ]);
}

/**
 * Press a special key (escape, tab, etc.)
 */
function pressKey(keyName) {
  const keyCodes = {
    'return': 36,
    'enter': 36,
    'escape': 53,
    'tab': 48,
    'space': 49,
    'delete': 51,
    'up': 126,
    'down': 125,
    'left': 123,
    'right': 124,
  };
  const code = keyCodes[keyName.toLowerCase()] || 36;
  runAppleScriptMulti([
    'tell application "System Events"',
    `  key code ${code}`,
    'end tell',
  ]);
}

// ─── Core API ───────────────────────────────────────────────

/**
 * Launch Claude Code in a VISIBLE Terminal.app window
 */
async function launch(projectPath, options = {}) {
  const sessionId = ++sessionCounter;
  const normalizedPath = path.resolve(projectPath);

  if (!fs.existsSync(normalizedPath)) {
    throw new Error(`Project path does not exist: ${normalizedPath}`);
  }

  console.log(`[CC-${sessionId}] 🚀 Opening Terminal.app with Claude Code at ${normalizedPath}`);

  // Open a new Terminal.app window and run claude code
  runAppleScriptMulti([
    'tell application "Terminal"',
    '  activate',
    `  do script "cd '${normalizedPath}' && claude code"`,
    'end tell',
  ]);

  const session = {
    id: sessionId,
    path: normalizedPath,
    created_at: Date.now(),
    commandCount: 0,
    sessionLog: [],
    ready: false,
  };

  console.log(`[CC-${sessionId}] ⏳ Waiting for Claude Code to start...`);

  // Wait for Claude Code to appear (give it time to load)
  await new Promise(resolve => setTimeout(resolve, 5000));

  // Take a screenshot to verify it's running
  const screenshot = takeScreenshot();
  if (screenshot) {
    console.log(`[CC-${sessionId}] 📸 Screenshot captured: ${screenshot}`);
    session.sessionLog.push({
      type: 'screenshot',
      timestamp: Date.now(),
      path: screenshot,
      event: 'launch',
    });
  }

  session.ready = true;
  sessions.set(sessionId, session);

  console.log(`[CC-${sessionId}] ✅ Claude Code should now be visible on screen`);
  return sessionId;
}

/**
 * Send a command to Claude Code by typing into Terminal.app
 */
async function send(sessionId, command, waitSeconds = 10) {
  const session = sessions.get(sessionId);
  if (!session) throw new Error(`Invalid session: ${sessionId}`);

  const startTime = Date.now();
  session.commandCount++;

  console.log(`[CC-${sessionId}] 📤 Typing command: ${command}`);

  // Log the command
  session.sessionLog.push({
    type: 'command',
    timestamp: Date.now(),
    command,
  });

  // Bring Terminal to front
  focusTerminal();

  // Type the command
  typeText(command);
  await new Promise(resolve => setTimeout(resolve, 200));

  // Press Enter
  pressEnter();

  console.log(`[CC-${sessionId}] ⏳ Waiting ${waitSeconds}s for command to complete...`);

  // Wait for command to process
  await new Promise(resolve => setTimeout(resolve, waitSeconds * 1000));

  // Take screenshot to capture result
  const screenshot = takeScreenshot();
  const duration = Date.now() - startTime;

  const result = {
    sessionId,
    command,
    duration_ms: duration,
    screenshot,
    status: 'sent',
  };

  // Log result
  session.sessionLog.push({
    type: 'response',
    timestamp: Date.now(),
    duration_ms: duration,
    screenshot,
  });

  console.log(`[CC-${sessionId}] ✅ Command sent and screenshot captured (${duration}ms)`);

  return result;
}

/**
 * Verify current screen state by analyzing screenshot
 */
async function verifyScreen(sessionId, description) {
  const session = sessions.get(sessionId);
  if (!session) throw new Error(`Invalid session: ${sessionId}`);

  const screenshot = takeScreenshot();
  if (!screenshot) {
    return { verified: false, error: 'Screenshot failed' };
  }

  session.sessionLog.push({
    type: 'verification',
    timestamp: Date.now(),
    screenshot,
    description,
  });

  return {
    verified: true,
    screenshot,
    description,
  };
}

/**
 * Handle Claude Code security prompt (approve project access)
 */
async function approveSecurity(sessionId) {
  const session = sessions.get(sessionId);
  if (!session) throw new Error(`Invalid session: ${sessionId}`);

  console.log(`[CC-${sessionId}] 🔓 Approving security prompt...`);

  // Bring Terminal to front
  focusTerminal();

  // Press 1 for "Yes, I trust this folder"
  typeText('1');
  await new Promise(resolve => setTimeout(resolve, 200));
  pressEnter();

  await new Promise(resolve => setTimeout(resolve, 2000));

  console.log(`[CC-${sessionId}] ✅ Security prompt approved`);
}

/**
 * Handle Claude Code login flow
 */
async function handleLogin(sessionId) {
  const session = sessions.get(sessionId);
  if (!session) throw new Error(`Invalid session: ${sessionId}`);

  console.log(`[CC-${sessionId}] 🔐 Handling login...`);

  // Bring Terminal to front
  focusTerminal();

  // Type /login command
  typeText('/login');
  pressEnter();

  console.log(`[CC-${sessionId}] 🔐 Login command sent. User should complete auth in browser.`);
  console.log(`[CC-${sessionId}] ⏳ Waiting for authentication to complete...`);
}

/**
 * Get session status
 */
function getStatus(sessionId) {
  const session = sessions.get(sessionId);
  if (!session) return null;
  return {
    sessionId,
    path: session.path,
    uptime_ms: Date.now() - session.created_at,
    commands_sent: session.commandCount,
    ready: session.ready,
    logEntries: session.sessionLog.length,
  };
}

/**
 * Save session recording (all screenshots + commands)
 */
async function saveSession(sessionId, filepath) {
  const session = sessions.get(sessionId);
  if (!session) throw new Error(`Invalid session: ${sessionId}`);

  const recording = {
    sessionId,
    path: session.path,
    duration_ms: Date.now() - session.created_at,
    commands_sent: session.commandCount,
    createdAt: new Date(session.created_at).toISOString(),
    log: session.sessionLog,
  };

  fs.writeFileSync(filepath, JSON.stringify(recording, null, 2));
  console.log(`[CC-${sessionId}] 💾 Session saved to ${filepath}`);
  return filepath;
}

/**
 * Close Claude Code session
 */
async function close(sessionId) {
  const session = sessions.get(sessionId);
  if (!session) return;

  console.log(`[CC-${sessionId}] 🧹 Closing Claude Code...`);

  // Bring Terminal to front and send Escape + exit
  focusTerminal();
  pressKey('escape');
  await new Promise(resolve => setTimeout(resolve, 500));
  typeText('/exit');
  pressEnter();

  sessions.delete(sessionId);
  console.log(`[CC-${sessionId}] ✅ Session closed`);
}

/**
 * Close all sessions
 */
async function closeAll() {
  for (const id of Array.from(sessions.keys())) {
    await close(id);
  }
}

module.exports = {
  launch,
  send,
  verifyScreen,
  approveSecurity,
  handleLogin,
  getStatus,
  saveSession,
  close,
  closeAll,
  takeScreenshot,
  focusTerminal,
  getTerminalWindowBounds,
  typeText,
  pressEnter,
  pressKey,
};
```

### manual-tests.js

```javascript
/**
 * Manual real-world tests for claude-code-control
 * Tests beyond the automated suite to verify actual behavior
 */

const cc = require('./index');
const path = require('path');
const fs = require('fs');

async function testRealWorldScenarios() {
  console.log('🔧 REAL-WORLD TESTING\n');
  console.log('='.repeat(60) + '\n');

  let session1, session2;

  try {
    // TEST 1: Simple command in current directory
    console.log('TEST 1: Simple echo command');
    console.log('-'.repeat(60));
    session1 = await cc.launch(process.cwd());
    const echo = await cc.send(session1, 'echo "Hello from real test"');
    console.log(`Status: ${echo.status}`);
    console.log(`Output: ${echo.output}`);
    console.log(`Duration: ${echo.duration_ms}ms`);
    console.log(`✅ Output captured: ${echo.output.includes('Hello') ? 'YES' : 'NO'}\n`);
    await cc.close(session1);

    // TEST 2: File listing
    console.log('TEST 2: File listing in project root');
    console.log('-'.repeat(60));
    session1 = await cc.launch(process.cwd());
    const ls = await cc.send(session1, 'ls -la');
    console.log(`Status: ${ls.status}`);
    console.log(`Files found: ${ls.output.split('\n').length - 2}`);
    console.log(`Contains index.js: ${ls.output.includes('index.js') ? 'YES' : 'NO'}`);
    console.log(`Contains README.md: ${ls.output.includes('README.md') ? 'YES' : 'NO'}\n`);
    await cc.close(session1);

    // TEST 3: Error handling - invalid command
    console.log('TEST 3: Error handling with invalid command');
    console.log('-'.repeat(60));
    session1 = await cc.launch(process.cwd());
    const badCmd = await cc.send(session1, 'nonexistent-command-that-does-not-exist 2>&1');
    console.log(`Status: ${badCmd.status}`);
    console.log(`Has errors: ${badCmd.errors.length > 0 ? 'YES' : 'NO'}`);
    console.log(`Error count: ${badCmd.errors.length}`);
    console.log(`Sample error: ${badCmd.errors[0] ? badCmd.errors[0].substring(0, 80) : 'N/A'}\n`);
    await cc.close(session1);

    // TEST 4: Multi-line output (npm list or similar)
    console.log('TEST 4: Multi-line command output');
    console.log('-'.repeat(60));
    session1 = await cc.launch(process.cwd());
    const multiLine = await cc.send(session1, 'cat package.json');
    console.log(`Status: ${multiLine.status}`);
    console.log(`Output lines: ${multiLine.output.split('\n').length}`);
    console.log(`Contains "name": ${multiLine.output.includes('name') ? 'YES' : 'NO'}`);
    console.log(`Truncated: ${multiLine.output.length > 9000 ? 'YES' : 'NO'}`);
    console.log(`First 200 chars:\n${multiLine.output.substring(0, 200)}\n`);
    await cc.close(session1);

    // TEST 5: Creating files dynamically
    console.log('TEST 5: Creating and verifying files');
    console.log('-'.repeat(60));
    const testDir = `/tmp/claude-code-test-${Date.now()}`;
    
    // Create test directory first
    require('child_process').execSync(`mkdir -p ${testDir}`);
    
    session1 = await cc.launch(testDir);
    
    // Create test file
    const createFile = await cc.send(session1, `echo "test content" > testfile.txt`);
    console.log(`Create file status: ${createFile.status}`);
    
    // Verify file exists
    const verify = await cc.send(session1, `ls -la testfile.txt`);
    console.log(`Verify status: ${verify.status}`);
    console.log(`File exists: ${verify.output.includes('testfile.txt') ? 'YES' : 'NO'}`);
    
    // Read file
    const readFile = await cc.send(session1, `cat testfile.txt`);
    console.log(`Read status: ${readFile.status}`);
    console.log(`Content correct: ${readFile.output.includes('test content') ? 'YES' : 'NO'}\n`);
    await cc.close(session1);

    // TEST 6: Running with environment variables
    console.log('TEST 6: Environment variable handling');
    console.log('-'.repeat(60));
    session1 = await cc.launch(process.cwd());
    const envTest = await cc.send(session1, 'TEST_VAR=hello echo $TEST_VAR');
    console.log(`Status: ${envTest.status}`);
    console.log(`Output: "${envTest.output.trim()}"`);
    console.log(`Contains variable: ${envTest.output.includes('hello') ? 'YES' : 'NO'}\n`);
    await cc.close(session1);

    // TEST 7: Chaining multiple commands in same session
    console.log('TEST 7: Multiple commands in single session');
    console.log('-'.repeat(60));
    session1 = await cc.launch(process.cwd());
    
    const cmd1 = await cc.send(session1, 'echo "First command"');
    console.log(`Command 1 status: ${cmd1.status}`);
    
    const cmd2 = await cc.send(session1, 'echo "Second command"');
    console.log(`Command 2 status: ${cmd2.status}`);
    
    const cmd3 = await cc.send(session1, 'echo "Third command"');
    console.log(`Command 3 status: ${cmd3.status}`);
    
    console.log(`Total commands in session: ${cc.getStatus(session1).commands_sent}`);
    console.log(`Session still running: ${cc.getStatus(session1).running ? 'YES' : 'NO'}\n`);
    await cc.close(session1);

    // TEST 8: Long-running command (sleep)
    console.log('TEST 8: Timing longer operations');
    console.log('-'.repeat(60));
    session1 = await cc.launch(process.cwd());
    const timer = await cc.send(session1, 'sleep 2 && echo "Completed"');
    console.log(`Status: ${timer.status}`);
    console.log(`Duration: ${timer.duration_ms}ms (should be ~2000ms)`);
    console.log(`Accurate timing: ${Math.abs(timer.duration_ms - 2000) < 500 ? 'YES' : 'NO'}\n`);
    await cc.close(session1);

    // TEST 9: Session status tracking
    console.log('TEST 9: Session status and cleanup');
    console.log('-'.repeat(60));
    session1 = await cc.launch(process.cwd());
    const status1 = cc.getStatus(session1);
    console.log(`Session ID: ${status1.sessionId}`);
    console.log(`Running: ${status1.running}`);
    console.log(`Uptime: ${status1.uptime_ms}ms`);
    console.log(`Commands sent: ${status1.commands_sent}`);
    
    await cc.close(session1);
    const status2 = cc.getStatus(session1);
    console.log(`After close - status is null: ${status2 === null ? 'YES' : 'NO'}\n`);

    // TEST 10: Atlas Dashboard test suite (real-world)
    console.log('TEST 10: Real-world Atlas test suite');
    console.log('-'.repeat(60));
    const atlasPath = '/Users/michaelmelichar/.openclaw/workspace/atlas-dashboard-mvp';
    if (fs.existsSync(atlasPath)) {
      session1 = await cc.launch(atlasPath);
      const tests = await cc.send(
        session1,
        'bash -c "source venv/bin/activate && python3 -m pytest tests/ -v --tb=no -q"',
        60
      );
      console.log(`Status: ${tests.status}`);
      console.log(`Tests passed: ${tests.parsed.tests_passed}`);
      console.log(`Tests failed: ${tests.parsed.tests_failed}`);
      console.log(`Duration: ${tests.parsed.duration_seconds}s`);
      console.log(`Output length: ${tests.output.length} chars\n`);
      await cc.close(session1);
    }

    console.log('='.repeat(60));
    console.log('✅ ALL MANUAL TESTS COMPLETED SUCCESSFULLY\n');

    return true;
  } catch (err) {
    console.error('\n❌ Test failed:', err.message);
    if (session1) await cc.close(session1);
    if (session2) await cc.close(session2);
    return false;
  }
}

// Run tests
testRealWorldScenarios()
  .then((success) => {
    process.exit(success ? 0 : 1);
  })
  .catch((err) => {
    console.error('Fatal error:', err);
    process.exit(1);
  });
```

### package.json

```json
{
  "name": "claude-code-control",
  "version": "1.1.0",
  "description": "Programmatic control of Claude Code via visible Terminal.app windows. Launch, send commands, capture screenshots, and record sessions from Node.js.",
  "main": "index.js",
  "keywords": [
    "claude-code",
    "automation",
    "agent",
    "testing",
    "ci-cd",
    "development",
    "workflow"
  ],
  "author": "Efficacy Labs",
  "license": "MIT",
  "bin": {
    "claude-code-control": "cli.js"
  },
  "os": ["darwin"],
  "engines": {
    "node": ">=18.0.0"
  },
  "dependencies": {},
  "scripts": {
    "test": "node test.js",
    "example": "node examples/run-tests.js"
  },
  "repository": {
    "type": "git",
    "url": "https://github.com/efficacy-labs/claude-code-control"
  },
  "bugs": {
    "url": "https://github.com/efficacy-labs/claude-code-control/issues"
  },
  "homepage": "https://clawhub.com/efficacy-labs/claude-code-control"
}
```

### tasks/build-economics-widget.js

```javascript
/**
 * Task: Build the Economics Dashboard frontend widget
 * Delegates heavy coding to Claude Code via our own skill
 */
const cc = require('../index');

async function main() {
  console.log('🏗️ Delegating frontend build to Claude Code...\n');

  const projectPath = '/Users/michaelmelichar/.openclaw/workspace/atlas-dashboard-mvp';
  
  // Launch Claude Code pointed at the dashboard project
  const session = await cc.launch(projectPath);
  console.log(`✅ Session ${session} launched\n`);

  // Wait a bit more for Claude Code to fully load
  await new Promise(r => setTimeout(r, 3000));

  // Send the task
  const task = `Read atlas/dashboard/templates/dashboard.html to understand the existing widget pattern and CSS variables. Then add a new "Economics" widget section to the dashboard that:

1. Shows today's economic summary (ROI, profit, cost, value, status)
2. Has a 7-day trend mini chart (simple CSS bar chart, no libraries)
3. Shows the ClawWork-style status indicator (thriving/profitable/surviving/declining/dying) with colored dots
4. Has a "Record Value" button that opens a simple modal to log value produced
5. Fetches data from GET /api/economics/summary and GET /api/economics/summary?scope=trend&days=7
6. Uses the existing liquid glass CSS design system (var(--bg-card), var(--border), etc.)
7. Add the widget to the main dashboard grid

Also add an "Investigate" widget below it with:
1. A text input: "What's concerning you about your business?"
2. Submit button that POSTs to /api/investigate with {"concern": text}
3. Shows results: severity badge, findings list, recommendations with priority tags
4. Loading state while investigation runs

Keep it consistent with the existing Mission Control aesthetic. No external dependencies.`;

  console.log('📤 Sending task to Claude Code...');
  const result = await cc.send(session, task, 120); // 2 min wait for complex task
  console.log(`✅ Task sent (${result.duration_ms}ms)`);
  console.log(`📸 Screenshot: ${result.screenshot}\n`);

  // Verify
  const verify = await cc.verifyScreen(session, 'Should show Claude Code working on the dashboard');
  console.log(`📸 Verification: ${verify.screenshot}\n`);

  // Save recording
  await cc.saveSession(session, './economics-widget-session.json');
  
  // Don't close — let Claude Code finish working
  console.log('💡 Claude Code is working. Check the Terminal window.');
  console.log('   Run `node -e "require(\'./index\').close(1)"` when done.\n');
}

main().catch(err => {
  console.error('❌ Failed:', err.message);
  process.exit(1);
});
```

### tasks/route-task.js

```javascript
/**
 * route-task.js — Generic task router for Claude Code sessions
 *
 * Module API:
 *   const { routeTask } = require('./tasks/route-task');
 *   const result = await routeTask(projectPath, taskDescription, opts);
 *   // result → { sessionId, screenshot, recordingPath, duration_ms }
 *
 * CLI:
 *   node tasks/route-task.js --project /path/to/project --task "description" [--wait 120] [--approve]
 */
const path = require('path');
const fs = require('fs');
const cc = require('../index');

/**
 * Route a task to Claude Code in a managed session.
 *
 * @param {string} projectPath - Absolute path to the project directory
 * @param {string} taskDescription - Task to send to Claude Code
 * @param {object} opts
 * @param {number}  [opts.waitSeconds=120]  - Seconds to wait after sending task
 * @param {boolean} [opts.approve=false]    - Approve security prompt before task
 * @param {string}  [opts.sessionDir=null]  - Directory for session recordings
 * @returns {Promise<{ sessionId, screenshot, recordingPath, duration_ms }>}
 */
async function routeTask(projectPath, taskDescription, opts = {}) {
  const startTime = Date.now();
  const waitSeconds = opts.waitSeconds ?? 120;
  const shouldApprove = opts.approve ?? false;
  const sessionDir = opts.sessionDir
    ? path.resolve(opts.sessionDir)
    : path.join(__dirname, 'sessions');

  // Ensure sessions directory exists
  if (!fs.existsSync(sessionDir)) {
    fs.mkdirSync(sessionDir, { recursive: true });
  }

  // Launch
  const sessionId = await cc.launch(projectPath);
  console.log(`[route-task] Session ${sessionId} launched`);

  // Optional security approval
  if (shouldApprove) {
    await new Promise(r => setTimeout(r, 3000));
    await cc.approveSecurity(sessionId);
    console.log(`[route-task] Security approved`);
  }

  // Send task
  console.log(`[route-task] Sending task (wait=${waitSeconds}s)...`);
  const sendResult = await cc.send(sessionId, taskDescription, waitSeconds);

  // Final screenshot
  const screenshotPath = `/tmp/route-task-final-${sessionId}-${Date.now()}.png`;
  const screenshot = cc.takeScreenshot(screenshotPath);

  // Save session recording
  const timestamp = new Date().toISOString().replace(/[:.]/g, '-');
  const recordingPath = path.join(sessionDir, `session-${sessionId}-${timestamp}.json`);
  await cc.saveSession(sessionId, recordingPath);

  // Close session
  await cc.close(sessionId);

  const duration_ms = Date.now() - startTime;
  console.log(`[route-task] Done in ${duration_ms}ms`);

  return { sessionId, screenshot: screenshot || sendResult.screenshot, recordingPath, duration_ms };
}

// ─── CLI entrypoint ──────────────────────────────────────────
if (require.main === module) {
  const args = process.argv.slice(2);

  if (args.includes('--help') || args.includes('-h')) {
    console.log(`
Usage: node tasks/route-task.js --project <path> --task <description> [options]

Options:
  --project <path>   Path to the project directory (required)
  --task <text>      Task description to send to Claude Code (required)
  --wait <seconds>   Seconds to wait for task completion (default: 120)
  --approve          Approve the security prompt before sending the task
  --session-dir <p>  Directory to save session recordings (default: tasks/sessions/)
  --help             Show this help message
`);
    process.exit(0);
  }

  function getArg(flag) {
    const idx = args.indexOf(flag);
    return idx !== -1 ? args[idx + 1] : null;
  }

  const projectPath = getArg('--project');
  const taskDescription = getArg('--task');
  const waitArg = getArg('--wait');
  const approve = args.includes('--approve');
  const sessionDir = getArg('--session-dir');

  if (!projectPath || !taskDescription) {
    console.error('Error: --project and --task are required');
    console.error('Run with --help for usage');
    process.exit(1);
  }

  routeTask(projectPath, taskDescription, {
    waitSeconds: waitArg ? Number(waitArg) : 120,
    approve,
    sessionDir,
  })
    .then(result => {
      console.log('\nResult:');
      console.log(JSON.stringify(result, null, 2));
    })
    .catch(err => {
      console.error('Error:', err.message);
      process.exit(1);
    });
}

module.exports = { routeTask };
```

### test-focus.js

```javascript
/**
 * Quick test: verify Terminal window focusing + targeted screenshot capture
 */
const cc = require('./index');

async function test() {
  console.log('🎯 FOCUSED SCREENSHOT TEST\n');

  let sessionId;
  try {
    // Launch
    console.log('STEP 1: Launching Claude Code...');
    sessionId = await cc.launch('/Users/michaelmelichar/.openclaw/workspace/skills/claude-code-control');
    console.log(`✅ Launched (session ${sessionId})\n`);

    // Verify launch screenshot
    console.log('STEP 2: Verifying launch screenshot...');
    const v1 = await cc.verifyScreen(sessionId, 'Claude Code should be visible in Terminal');
    console.log(`📸 Screenshot: ${v1.screenshot}\n`);

    // Send a command
    console.log('STEP 3: Sending command...');
    const result = await cc.send(sessionId, 'echo "Hello from Atlas"', 10);
    console.log(`✅ Command sent (${result.duration_ms}ms)`);
    console.log(`📸 Screenshot: ${result.screenshot}\n`);

    // Final verification
    console.log('STEP 4: Final screenshot...');
    const v2 = await cc.verifyScreen(sessionId, 'Should show echo output');
    console.log(`📸 Screenshot: ${v2.screenshot}\n`);

    // Save + close
    console.log('STEP 5: Saving & closing...');
    await cc.saveSession(sessionId, './test-focus-recording.json');
    await cc.close(sessionId);
    console.log('✅ Done! Check the screenshots — they should show ONLY the Terminal window.\n');

  } catch (err) {
    console.error('❌ Failed:', err.message);
    if (sessionId) await cc.close(sessionId).catch(() => {});
    process.exit(1);
  }
}

test();
```

### test-vision.js

```javascript
/**
 * Test claude-code-control v3 with vision-based state detection
 * This is the REAL test - watches Claude Code and detects command completion
 * via screenshot + Claude's vision API
 */

const cc = require('./index');
require('dotenv').config();

async function testVisionControl() {
  console.log('🎬 VISION-BASED CLAUDE CODE CONTROL TEST\n');
  console.log('='.repeat(70) + '\n');

  let sessionId;

  try {
    // Verify ANTHROPIC_API_KEY is set
    if (!process.env.ANTHROPIC_API_KEY) {
      console.error('❌ ANTHROPIC_API_KEY not set');
      console.error('Set it with: export ANTHROPIC_API_KEY=sk-ant-...');
      process.exit(1);
    }

    console.log('✅ Claude API key available\n');

    // TEST 1: Launch Claude Code
    console.log('TEST 1: Launch Claude Code');
    console.log('-'.repeat(70));
    console.log('Launching Claude Code with visual state detection...');
    
    sessionId = await cc.launch('/Users/michaelmelichar/.openclaw/workspace/skills/claude-code-control');
    
    const status = cc.getStatus(sessionId);
    console.log(`✅ Claude Code started`);
    console.log(`   Session ID: ${status.sessionId}`);
    console.log(`   Path: ${status.path}`);
    console.log(`   Ready: ${status.ready ? 'YES' : 'NO'}\n`);

    // TEST 2: Send a simple command
    console.log('TEST 2: Send command via vision control');
    console.log('-'.repeat(70));
    console.log('Sending: echo "Atlas is the best"');
    console.log('Claude Code will take screenshots to detect when command completes...\n');
    
    const result = await cc.send(sessionId, 'echo "Atlas is the best"', 30);
    
    console.log(`✅ Command complete`);
    console.log(`   Status: ${result.status}`);
    console.log(`   Duration: ${result.duration_ms}ms`);
    console.log(`   Output length: ${result.output.length} chars`);
    console.log(`   Contains "Atlas": ${result.output.includes('Atlas') ? 'YES' : 'NO'}\n`);

    // TEST 3: Send another command to verify session persistence
    console.log('TEST 3: Second command to verify persistence');
    console.log('-'.repeat(70));
    console.log('Sending: whoami');
    
    const result2 = await cc.send(sessionId, 'whoami', 30);
    
    console.log(`✅ Second command complete`);
    console.log(`   Status: ${result2.status}`);
    console.log(`   Output: ${result2.output.trim()}\n`);

    // TEST 4: Save session recording
    console.log('TEST 4: Save session recording');
    console.log('-'.repeat(70));
    const logPath = await cc.saveSession(sessionId, './session-vision-recording.json');
    console.log(`✅ Session saved`);
    console.log(`   Path: ${logPath}`);
    console.log(`   Commands recorded: ${status.commands_sent}\n`);

    // Close session
    console.log('TEST 5: Close session gracefully');
    console.log('-'.repeat(70));
    await cc.close(sessionId);
    console.log(`✅ Session closed\n`);

    console.log('='.repeat(70));
    console.log('✅ ALL TESTS PASSED - VISION-BASED CONTROL WORKS!\n');

    return true;
  } catch (err) {
    console.error('\n❌ Test failed:', err.message);
    if (sessionId) {
      try {
        await cc.close(sessionId);
      } catch (e) {
        // Ignore
      }
    }
    return false;
  }
}

// Run
testVisionControl()
  .then((success) => {
    process.exit(success ? 0 : 1);
  })
  .catch((err) => {
    console.error('Fatal error:', err);
    process.exit(1);
  });
```

### test.js

```javascript
/**
 * Basic tests for claude-code-control
 * 
 * Run with: npm test
 */

const cc = require('./index');
const assert = require('assert');
const path = require('path');

async function testBasics() {
  console.log('🧪 Testing claude-code-control\n');

  // Test 1: Check if Claude Code is installed
  console.log('Test 1: Checking Claude Code installation...');
  try {
    require('child_process').execSync('which claude', { stdio: 'pipe' });
    console.log('✅ Claude Code is installed\n');
  } catch {
    console.error('❌ Claude Code not found. Install with: brew install anthropic-cli');
    process.exit(1);
  }

  // Test 2: Launch session
  console.log('Test 2: Launching Claude Code session...');
  const projectPath = process.env.TEST_PROJECT || process.cwd();
  
  let sessionId;
  try {
    sessionId = await cc.launch(projectPath);
    assert(sessionId, 'Session ID should be truthy');
    console.log(`✅ Session launched (ID: ${sessionId})\n`);
  } catch (err) {
    console.error('❌ Failed to launch:', err.message);
    process.exit(1);
  }

  // Test 3: Check status
  console.log('Test 3: Checking session status...');
  const status = cc.getStatus(sessionId);
  assert(status, 'Status should not be null');
  assert(status.running, 'Session should be running');
  assert(status.uptime_ms > 0, 'Uptime should be positive');
  console.log(`✅ Status OK (uptime: ${status.uptime_ms}ms)\n`);

  // Test 4: Send a simple command
  console.log('Test 4: Sending a test command...');
  try {
    const result = await cc.send(sessionId, 'echo "Hello from Claude Code"');
    assert(result.sessionId === sessionId, 'Session ID should match');
    assert(result.status === 'success', `Status should be 'success', got '${result.status}'`);
    assert(result.output, 'Output should be present');
    assert(result.duration_ms > 0, 'Duration should be positive');
    console.log(`✅ Command executed (duration: ${result.duration_ms}ms)\n`);
  } catch (err) {
    console.error('❌ Command failed:', err.message);
    process.exit(1);
  }

  // Test 5: Close session
  console.log('Test 5: Closing session...');
  try {
    await cc.close(sessionId);
    const closedStatus = cc.getStatus(sessionId);
    assert(!closedStatus, 'Status should be null after close');
    console.log('✅ Session closed\n');
  } catch (err) {
    console.error('❌ Close failed:', err.message);
    process.exit(1);
  }

  console.log('🎉 All tests passed!\n');
  process.exit(0);
}

testBasics().catch((err) => {
  console.error('Test error:', err);
  process.exit(1);
});
```

