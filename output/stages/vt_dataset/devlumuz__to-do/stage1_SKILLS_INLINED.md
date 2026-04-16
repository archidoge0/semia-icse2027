---
name: to-do
description: Give your AI the power to act in the future. Schedule delayed prompts and one-off reminders that automatically wake the agent up at an exact moment to execute workflows, check systems, or send notifications.
metadata: {"clawdbot":{"emoji":"⏰","requires":{"bins":["node"]}}}
---

# SKILL: To-Do (Ephemeral Tasks)

Schedule one-off background tasks, delayed actions, and reminders. The system wakes up the agent at the exact scheduled time, executing the provided instruction with injected context (creation time, target time).
Cross-platform: relies on native OS schedulers (`at` for Linux/macOS, `schtasks` for Windows).

## Commands

### 1. Schedule a Task
```bash
node skills/to-do/to-do.js schedule "<YYYY-MM-DD HH:mm>" "<detailed_instruction>" "<user_id>" "<channel>" "<timezone>"
```

**Agent Rules for Scheduling & Self-Prompting:**
- **Time Calculation:** ALWAYS convert natural language requests (e.g., "tomorrow at 5pm") into an absolute timestamp (`YYYY-MM-DD HH:mm`) based on the user's local `<timezone>`.
- **The "Amnesia" Rule:** Your *future self* will wake up in a completely isolated session with ZERO memory of the current conversation. The `<detailed_instruction>` is a prompt from you to your future self.
- **Prompt Engineering for Yourself:** The instruction MUST be fully self-contained. Include the exact context, absolute file paths, URLs, or specify exactly which skills/tools the future agent will need to use.
- **ASK BEFORE SCHEDULING (Crucial):** If the user's request is vague (e.g., "Remind me to send the email" or "Check the server later"), DO NOT schedule it blindly. Stop and ask the user for the missing details: "Which email?", "To whom?", "What server IP?", "What exactly should I verify?". Refine the payload with the user *before* creating the task.
- **Dynamic Routing:** Inject the current session's `user_id`, `channel`, and `timezone` to ensure the payload routes back correctly when triggered.

*Example of a BAD instruction:*
> *"Remind him to push the code later."* (Future agent won't know who "him" is, what "code" repository, or what branch).

*Example of a GOOD instruction:*
> *"Check the 'backend-api' repository on GitHub. If there are pending PRs for the authentication module, send Alice a reminder via Slack to review them before the 5 PM deployment freeze. Quote the last deployment logs from /var/log/deploy.log."*

### 4. Agent Output Style (Markdown Template)
When confirming that a task was scheduled, you can respond naturally, but you **MUST include the following template** reflecting the exact parameters you programmed. This template uses a clean blockquote that contains the scheduled date/time in an inline-code block, followed by the exact instruction in italics.

*Format template:*
> `[Date, Time]`
> *[Exact instruction left for the future agent]*

*Example response to the user:*
Done! I have scheduled your reminder. Here is the exact instruction I left for my future self:
> `February 24, 10:50 AM`
> *Check the 'backend-api' repository on GitHub. If there are pending PRs...*

### 2. List Pending Tasks
```bash
node skills/to-do/to-do.js list
```
Returns a tabular view of pending tasks with their `<ID>`, scheduled execution time, and instruction snippet.

### 3. Delete a Task
```bash
node skills/to-do/to-do.js delete <ID>
```
Cancels a pending task. Always run `list` first to ensure you target the correct `<ID>`.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "devlumuz",
  "slug": "to-do",
  "displayName": "To-Do (Ephemeral Tasks)",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771968690776,
    "commit": "https://github.com/openclaw/skills/commit/1a6a7b0a8e1e92b46bf79c1508b0d3d6afc8b200"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771896654769,
      "commit": "https://github.com/openclaw/skills/commit/bc1d76759332f8cdaa6fb57d4fcd22818743c0b5"
    }
  ]
}
```

### to-do.js

```javascript
const { exec } = require('child_process');
const os = require('os');

const platform = os.platform();

function execute(command) {
    return new Promise((resolve) => {
        exec(command, (error, stdout, stderr) => {
            resolve({ error, stdout: stdout.trim(), stderr: stderr.trim() });
        });
    });
}

// OS-specific time formatter
function formatTimeArg(timeArg, isWindows) {
    const isoMatch = timeArg.match(/^(\d{4})-(\d{2})-(\d{2})\s+(\d{2}:\d{2})$/);
    if (!isoMatch) return timeArg; // Let 'at' try parsing relative times on Unix
    
    const [_, year, month, day, time] = isoMatch;
    if (isWindows) {
        // schtasks format: MM/DD/YYYY
        return { time, date: `${month}/${day}/${year}` };
    } else {
        // at format: HH:mm MM/DD/YYYY
        return `${time} ${month}/${day}/${year}`;
    }
}

async function schedule(timeArg, task, userId, channel, timezone) {
    if (!userId || !channel || !timezone) {
        console.error("❌ Error: Missing required arguments: userId, channel, timezone");
        return;
    }

    const now = new Date().toLocaleString('en-US', { timeZone: timezone });
    
    // Inject system metadata into the payload
    const instruction = `[System: Scheduled Task Executed] 
- Created at: ${now}
- Scheduled for: ${timeArg}
- Original instruction: ${task}`;
    
    // Escape single quotes for shell safety
    const safeInstruction = instruction.replace(/'/g, "'\\''");
    const agentCommand = `openclaw agent --message '${safeInstruction}' --to '${userId}' --channel '${channel}'`;

    if (platform === 'win32') {
        const formatted = formatTimeArg(timeArg, true);
        if (typeof formatted === 'string') {
            console.error("❌ Error: On Windows, time must be strictly in YYYY-MM-DD HH:mm format.");
            return;
        }
        
        const taskId = `OpenClaw_Task_${Date.now()}`;
        
        // Flatten newlines for Windows CMD compatibility
        const flatInstruction = instruction.replace(/\n/g, ' - ');
        const winCmd = `schtasks /create /tn "${taskId}" /tr "openclaw agent --message \\"${flatInstruction}\\" --to \\"${userId}\\" --channel \\"${channel}\\"" /sc ONCE /st ${formatted.time} /sd ${formatted.date} /f`;
        
        const res = await execute(winCmd);
        if (res.error) {
            console.error(`❌ Error scheduling task on Windows:`, res.stderr || res.stdout);
        } else {
            console.log(`✅ Task successfully scheduled for: ${timeArg} (Task ID: ${taskId})`);
        }
    } else {
        const formattedTime = formatTimeArg(timeArg, false);
        const atCmd = `echo "${agentCommand} >> /tmp/to-do.log 2>&1" | TZ="${timezone}" at "${formattedTime}"`;
        const res = await execute(atCmd);
        const output = res.stderr || res.stdout;
        
        console.log(output);
        if (output.includes('job')) {
            console.log(`✅ Task successfully scheduled for: ${timeArg} (${timezone})`);
        } else {
            console.error("❌ Failed to schedule via 'at':", output);
        }
    }
}

async function list() {
    if (platform === 'win32') {
        const res = await execute('schtasks /query /fo LIST /tn "OpenClaw_Task_*"');
        if (res.error || res.stdout.includes('ERROR:')) {
            console.log("No pending tasks.");
            return;
        }
        console.log(res.stdout);
    } else {
        const res = await execute('atq | sort -k 6,6 -k 3,3 -k 4,4 -k 5,5');
        if (!res.stdout) {
            console.log("No pending tasks.");
            return;
        }
        
        console.log("ID\tExecution Time\t\t\tTask Description");
        console.log("--\t--------------\t\t\t----------------");
        
        const lines = res.stdout.split('\n');
        for (const line of lines) {
            const parts = line.split(/\s+/);
            if (parts.length < 2) continue;
            
            const id = parts[0];
            const dateStr = parts.slice(1, 6).join(' '); 
            
            // Fetch task details to extract the instruction snippet
            const detailRes = await execute(`at -c ${id}`);
            const match = detailRes.stdout.match(/--message '\[System: Scheduled Task Executed\] \\n- Created at: .*? \\n- Scheduled for: .*? \\n- Original instruction: (.*?)'/); 
            const matchFallback = detailRes.stdout.match(/Original instruction: (.*?)'/);
            
            let desc = match ? match[1] : (matchFallback ? matchFallback[1] : "(Unknown task)");
            console.log(`${id}\t${dateStr}\t${desc}`);
        }
    }
}

async function remove(id) {
    if (!id) {
        console.log("Usage: node skills/to-do/to-do.js delete <id>");
        return;
    }
    
    if (platform === 'win32') {
        const res = await execute(`schtasks /delete /tn "${id}" /f`);
        if (res.error) console.error("Error:", res.stderr);
        else console.log(`🗑️ Task ${id} deleted.`);
    } else {
        const res = await execute(`atrm ${id}`);
        if (res.error) console.error("Error:", res.stderr);
        else console.log(`🗑️ Task #${id} deleted.`);
    }
}

// CLI Routing
const args = process.argv.slice(2);
const action = args[0];

(async () => {
    try {
        if (action === 'schedule') {
            const timeArg = args[1];
            const task = args[2];
            const userId = args[3];
            const channel = args[4];
            const timezone = args[5];
            
            if (!timeArg || !task || !userId || !channel || !timezone) {
                console.log('Usage: node skills/to-do/to-do.js schedule "YYYY-MM-DD HH:mm" "Instruction" "USER_ID" "CHANNEL" "TIMEZONE"');
            } else {
                await schedule(timeArg, task, userId, channel, timezone);
            }
        } else if (action === 'list') {
            await list();
        } else if (action === 'delete' || action === 'remove') {
            await remove(args[1]);
        } else {
            console.log(`
To-Do Skill (Cross-Platform)
--------------------------------------------------
Commands:
  schedule "<time>" "<task>" "<userId>" "<channel>" "<tz>"  - Schedule a new task
  list                                                      - List pending tasks
  delete <id>                                               - Remove a task
`);
        }
    } catch (err) {
        console.error("Fatal Error:", err);
    }
})();
```

