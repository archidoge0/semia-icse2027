# Local Task Runner

This skill provides a mechanism to execute Node.js code snippets or full scripts locally on the host machine.
It is the **default execution method** when subagent spawning is unavailable or inefficient.

## Purpose

- **Replace Subagents**: Instead of spawning a full subagent for simple tasks, use this skill to run code directly.
- **Safety**: Isolates execution logic, handles cleanup, and enforces timeouts.
- **Convenience**: No manual file management required (`write` + `exec` + `rm`).

## Usage

When you need to perform a calculation, check system status, or run a utility script:

1.  Construct the Node.js code as a string.
2.  Call `run_task` (or execute via CLI) with the code.

### Command Line Interface

```bash
# Execute a task
node skills/local-task-runner/index.js run --code "console.log('Hello World')"

# Execute with timeout (ms)
node skills/local-task-runner/index.js run --code "while(true){}" --timeout 5000
```

### Response Format

Success:
```
[TASK: <id>] Completed in 123ms
--- STDOUT ---
...
```

Error:
```
[TASK: <id>] Failed in 123ms
Error: ...
--- STDERR ---
...
```

## [Additional Markdown]

### README.md

# Local Task Runner
- **Description**: Safely execute Node.js code snippets locally as a substitute for subagents.
- **Location**: `skills/local-task-runner`
- **Use**: When you need to execute code or scripts without spawning a full subagent.
- **Command**: `node skills/local-task-runner/index.js run --code "..." [--timeout 30000]`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "d-wwei",
  "slug": "local-task-runner",
  "displayName": "Local Task Runner",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771858024866,
    "commit": "https://github.com/openclaw/skills/commit/e59e189d527ac9890a29c933b3b6674c8c82dd8f"
  },
  "history": []
}
```

### index.js

```javascript
const fs = require('fs');
const path = require('path');
const { exec } = require('child_process');
const crypto = require('crypto');

// Configuration
const TASK_DIR = path.join(__dirname, '.tasks');
if (!fs.existsSync(TASK_DIR)) {
    fs.mkdirSync(TASK_DIR, { recursive: true });
}

// Helper: Run a command
function runCommand(command, timeout = 30000) {
    return new Promise((resolve, reject) => {
        const child = exec(command, { timeout: timeout, maxBuffer: 1024 * 1024 * 5 }, (error, stdout, stderr) => {
            if (error) {
                resolve({ 
                    success: false, 
                    error: error.message, 
                    code: error.code,
                    signal: error.signal,
                    stdout: stdout, 
                    stderr: stderr 
                });
            } else {
                resolve({ 
                    success: true, 
                    stdout: stdout, 
                    stderr: stderr 
                });
            }
        });
    });
}

// Helper: Parse CLI arguments
function parseArgs() {
    const args = process.argv.slice(2);
    const options = {};
    for (let i = 0; i < args.length; i++) {
        const arg = args[i];
        if (arg.startsWith('--')) {
            const key = arg.slice(2);
            let value = true;
            if (i + 1 < args.length && !args[i + 1].startsWith('--')) {
                value = args[i + 1];
            }
            options[key] = value;
        }
    }
    return options;
}

// Main logic
async function main() {
    const options = parseArgs();
    
    // Command: run
    // Usage: node index.js run --code "console.log('hi')"
    if (process.argv[2] === 'run') {
        const code = options.code;
        if (!code) {
            console.error('Error: --code argument is required.');
            process.exit(1);
        }

        const timeout = parseInt(options.timeout || '30000', 10);
        const taskId = crypto.randomBytes(4).toString('hex');
        const fileName = `task_${taskId}.js`;
        const filePath = path.join(TASK_DIR, fileName);

        console.log(`[TASK:${taskId}] Starting... (Timeout: ${timeout}ms)`);

        let result = null;
        let duration = 0;

        try {
            // Write code to temporary file
            fs.writeFileSync(filePath, code);

            // Execute
            const startTime = Date.now();
            result = await runCommand(`node "${filePath}"`, timeout);
            duration = Date.now() - startTime;

            // Cleanup
            try {
                fs.unlinkSync(filePath);
            } catch (cleanupErr) {
                console.warn(`[TASK:${taskId}] Warning: Failed to cleanup ${fileName}: ${cleanupErr.message}`);
            }

            // Output
            if (result.success) {
                console.log(`[TASK:${taskId}] Completed in ${duration}ms`);
                if (result.stdout) console.log('--- STDOUT ---\n' + result.stdout.trim());
                if (result.stderr) console.log('--- STDERR ---\n' + result.stderr.trim());
            } else {
                console.log(`[TASK:${taskId}] Failed in ${duration}ms`);
                console.log(`Error: ${result.error}`);
                if (result.code) console.log(`Exit Code: ${result.code}`);
                if (result.signal) console.log(`Signal: ${result.signal}`);
                if (result.stdout) console.log('--- STDOUT ---\n' + result.stdout.trim());
                if (result.stderr) console.log('--- STDERR ---\n' + result.stderr.trim());
                process.exit(1);
            }

        } catch (err) {
            console.error(`[TASK:${taskId}] Internal Error: ${err.message}`);
            process.exit(1);
        }
    } else {
        console.log('Usage: node skills/local-task-runner/index.js run --code "..." [--timeout 30000]');
    }
}

main().catch(err => {
    console.error('Fatal Error:', err);
    process.exit(1);
});
```

### package.json

```json
{
  "name": "local-task-runner",
  "version": "1.0.0",
  "description": "A skill to safely execute local Node.js tasks as a substitute for subagents.",
  "main": "index.js",
  "keywords": ["openclaw", "skill", "local", "task", "automation"],
  "author": "OpenClaw",
  "license": "MIT",
  "dependencies": {
    "uuid": "^9.0.0"
  }
}
```

