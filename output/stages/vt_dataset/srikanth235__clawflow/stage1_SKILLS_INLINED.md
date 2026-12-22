---
name: clawflow
description: >
  Protocol for multi-agent collaboration via OpenClaw's message-passing and recursive
  task DAGs. Use this skill whenever the user wants to coordinate work across multiple
  OpenClaw agents, decompose complex tasks into subtasks with dependencies, or build
  any kind of multi-agent pipeline. Also trigger when the user mentions "agent
  orchestration", "task DAG", "multi-agent", "dispatch", "agent pipeline", "delegate
  tasks", "agent collaboration", or wants to break a project into parallelisable steps
  handled by different agents. Use it even if the user just says "I need multiple
  agents to work together."
---

# Clawflow

A protocol for OpenClaw agents collaborating through messages and recursive task DAGs.

**Mental model**: Think of a consulting firm. Anyone can receive a project. If they can
do it alone, they do. If it's too big, they break it into pieces, hand each piece to a
colleague, collect the results, and synthesise. Those colleagues might do the same.
There are no fixed "managers" and "workers." Every agent speaks the same protocol.

## When to Read References

- Message formats, task file structure, status codes → `references/schemas.md`
- The decision loop every agent runs → `references/agent-loop.md`
- DAG decomposition, context passing, synthesis → `references/coordinating.md`

---

## Core Principles

1. **One protocol, fluid roles** — every agent is structurally identical. Any agent can
   execute work directly *or* decompose and delegate. The role emerges from the task.
2. **OpenClaw is the backbone** — agent identity comes from `openclaw.json` config,
   peer discovery from `openclaw agents list`, and message transport from
   `openclaw agent --agent <id> --message "..."`. No custom identity or peer files.
3. **Recursive DAGs** — an agent that delegates becomes a coordinator for that sub-DAG.
   Its parent doesn't know or care. DAGs nest naturally.
4. **Workspace = working memory** — each agent's OpenClaw workspace is its private
   scratchpad. Task state lives in workspace files. No agent reads another's workspace.

---

## How It Works

```
Agent A receives a task
  → Can I do this alone?
     YES → Execute, reply with results
     NO  → Decompose into sub-DAG
           → Dispatch subtasks to Agents B, C via openclaw agent
           → Agent B receives its subtask
              → Can I do this alone?
                 YES → Execute, reply to A
                 NO  → Decompose further, dispatch to D, E...
           → Agent C executes, replies to A
           → A collects all replies, synthesises, replies to *its* parent
```

Every level looks the same. An agent at any depth follows the same loop.

---

## Integration with OpenClaw

### Agent Identity

Comes from the OpenClaw configuration. Do NOT create custom identity files.

- **Config source**: `openclaw.json` → `agents.list[].id`, `agents.list[].identity`
- **Workspace source**: `IDENTITY.md` in the agent's workspace root
- **Read with**: `openclaw agents list` or from injected bootstrap context

Each agent already knows who it is — its `id`, `name`, `emoji`, and `theme` are
injected into the session context on every turn via the workspace bootstrap files
(`IDENTITY.md`, `SOUL.md`, `AGENTS.md`).

### Peer Discovery

Discover available agents from OpenClaw configuration. Do NOT maintain a separate
peers file.

```bash
# List all configured agents
openclaw agents list

# The config defines them:
# agents.list[].id        → agent identifier (used in --agent flag)
# agents.list[].workspace → their workspace path
# agents.list[].model     → their model
```

An agent's `subagents.allowAgents` config controls which agents it can delegate to.
`["*"]` means it can reach any agent.

### Sending Tasks to Peers

Use the OpenClaw CLI to send a task message to another agent:

```bash
# Send a task to a specific agent
openclaw agent --agent data-extractor --message "Extract Q3 sales from sales.csv"

# The receiving agent gets this in its session, processes it,
# and the response comes back through the same mechanism
```

For structured task dispatch with metadata, write the task message to a file and
reference it:

```bash
openclaw agent --agent data-extractor \
  --message "$(cat workspace/tasks/task-abc/dispatch-st-extract.md)"
```

### Workspace Layout for Clawflow

Each agent uses its existing OpenClaw workspace. Clawflow adds a `tasks/` directory:

```
<agent-workspace>/                   ← OpenClaw workspace root
  IDENTITY.md                        ← Agent identity (OpenClaw-managed)
  AGENTS.md                          ← Operating instructions (OpenClaw-managed)
  SOUL.md                            ← Persona (OpenClaw-managed)
  mailbox/                           ← Agent-level message log (all tasks)
    inbox/                           ← Incoming messages before processing
    outbox/                          ← Outgoing messages (dispatches + replies sent)
    archive/                         ← Processed messages (durable audit trail)
  tasks/                             ← Clawflow working directory
    {task-id}/
      task.md                        ← DAG definition + progress + results
  skills/
    clawflow/                        ← This skill
      SKILL.md
      ...
```

Clawflow adds two top-level directories to the workspace:

- **`mailbox/`** — agent-level message log, independent of any task. Every message
  the agent sends or receives is logged here. `inbox/` holds unprocessed arrivals,
  `outbox/` logs what was sent, `archive/` holds processed messages. This is the
  durable audit trail — OpenClaw session history compacts over time, the mailbox doesn't.
- **`tasks/`** — one subdirectory per task with a `task.md` tracking DAG state, subtask
  results, and the final synthesised output.

---

## The Agent Loop

When an agent receives a task (via `openclaw agent --message`):

```
1. Parse the message
2. Is it a TASK from a parent?
   → Create task.md in workspace/tasks/{task-id}/
   → DECIDE: execute directly or decompose?
     → Direct: do the work, reply with results
     → Decompose: build sub-DAG in task.md, dispatch subtasks via openclaw agent
3. Is it a REPLY from a peer I delegated to?
   → Update sub-DAG in task.md (mark subtask done, store results)
   → Dispatch any newly unblocked subtasks
   → If all subtasks done → synthesise results, reply to parent
```

Read `references/agent-loop.md` for the full decision logic and edge cases.

---

## Delegation Decision

When an agent receives a task, it decides: do it myself or delegate?

**Execute directly when:**
- The task is within the agent's own capabilities
- It's simple enough that decomposition adds overhead
- No relevant peer agents are configured

**Decompose and delegate when:**
- The task requires capabilities the agent doesn't have
- The task has naturally parallel parts
- The task is large enough that breaking it up reduces complexity

This is a judgment call. The protocol doesn't force it — the agent decides.

---

## DAG Dependency Resolution

When coordinating a sub-DAG, the agent tracks subtask status in `task.md`:

```python
def get_ready_subtasks(dag):
    """Subtasks whose dependencies are all done and haven't been dispatched yet."""
    return [
        sid for sid, st in dag.subtasks.items()
        if st.status == 'pending'
        and all(dag.subtasks[dep].status == 'done' for dep in st.depends_on)
    ]
```

Called after every reply. Newly unblocked subtasks get dispatched immediately.

---

## Error Handling (V1)

Fail-fast. No retries, no partial recovery.

| Scenario | Behaviour |
|---|---|
| Peer fails a subtask | Agent marks its own task failed, replies with error to parent |
| Duplicate message | Idempotency check — skip if task already in-progress or done |
| Agent crashes | Task file in workspace preserves state; restart resumes from task.md |

Errors propagate upward. Future versions will add retry and partial recovery.

---

## Implementation Checklist

1. **Verify agent configuration** — `openclaw agents list` to see available agents.
2. **Check subagent permissions** — ensure `subagents.allowAgents` includes target agents.
3. **Implement the agent loop** — follow `references/agent-loop.md`.
4. **Use message templates** — `scripts/message.py` generates structured task/reply messages.
5. **Test a 2-level chain** — agent A delegates to B, B executes and replies.
6. **Test fan-out** — agent A delegates to B and C in parallel.
7. **Test recursion** — agent A → B → C.

---

## Out of Scope (V1)

- Large result attachments (Google Drive layer)
- Task retry / partial DAG recovery
- Agent health checks
- Progress streaming
- Cross-agent workspace access (by design, forever)

## [Additional Markdown]

### agent-loop.md

# The Agent Loop

Every agent runs the same loop regardless of specialty. The loop handles two kinds
of incoming messages: **tasks** (from a parent) and **replies** (from peers it
delegated to).

---

## Main Loop

When a message arrives in the agent's session:

```
1. Parse frontmatter → check `type` field
2. if type == "task":   handle_task(msg)
3. if type == "reply":  handle_reply(msg)
```

---

## handle_task(msg)

Called when the agent receives a new task from a parent.

```
1. LOG MESSAGE
   - Write the raw message to <workspace>/mailbox/inbox/{task-id}-{subtask-id}.md

2. IDEMPOTENCY CHECK
   - Check <workspace>/tasks/{task-id}/task.md
   - If exists and status is done  → re-send stored results, move to mailbox/archive/, return
   - If exists and status is in-progress/executing → move to mailbox/archive/, return
   - Otherwise, proceed

3. CREATE TASK FILE
   - mkdir <workspace>/tasks/{task-id}/
   - Write task.md from message contents

4. DISCOVER PEERS
   - Run: openclaw agents list
   - Read own subagents.allowAgents config to know who is reachable

5. DECIDE: direct execution or delegate?
   - Evaluate the task against own capabilities and available peers
   - See "Delegation Decision" below

6a. DIRECT EXECUTION
    - Set task.md mode=direct, status=in-progress
    - Execute the work (agent-specific logic)
    - Write results to task.md
    - Set status=done
    - Send completion reply to parent:
      openclaw agent --agent {msg.from} --message "$(cat reply.md)"
    - Log reply to mailbox/outbox/

6b. DELEGATE (become coordinator for this task)
    - Set task.md mode=coordinating, status=planning
    - Decompose task into sub-DAG, write to task.md
    - Set status=executing
    - For each subtask with no unmet dependencies:
      openclaw agent --agent {subtask.agent} --message "$(cat dispatch.md)"
      Log dispatch to mailbox/outbox/
    - Mark those subtasks as dispatched

7. ARCHIVE
   - Move message from mailbox/inbox/ to mailbox/archive/
```

---

## handle_reply(msg)

Called when a peer the agent delegated to sends back results.

```
1. LOG MESSAGE
   - Write the raw reply to <workspace>/mailbox/inbox/{task-id}-{subtask-id}-reply.md

2. LOCATE TASK
   - Find task.md matching msg.task_id in <workspace>/tasks/
   - If not found → move to mailbox/archive/ (orphan reply), return
   - If task.md mode != coordinating → move to mailbox/archive/, return

3. PROCESS REPLY
   - If msg.status == failed:
     - Mark subtask as failed in task.md
     - Mark entire task as failed
     - Send failure reply to own parent, log to mailbox/outbox/
     - Archive message, return

   - If msg.status == done:
     - Store results in "Subtask Results" section of task.md
     - Mark subtask as done
     - Write result_summary

4. CHECK DAG
   - ready = get_ready_subtasks(dag)
   - For each ready subtask:
     - Build dispatch message with upstream results in Context
     - openclaw agent --agent {subtask.agent} --message "$(cat dispatch.md)"
     - Log dispatch to mailbox/outbox/
     - Mark subtask as dispatched

5. CHECK COMPLETION
   - If all subtasks are done:
     - Set status=aggregating
     - Synthesise results from all subtasks
     - Write synthesised output to task.md
     - Set status=done
     - Send completion reply to own parent, log to mailbox/outbox/

6. ARCHIVE
   - Move message from mailbox/inbox/ to mailbox/archive/
```

---

## Delegation Decision

The agent asks itself:

### Execute directly when:
- The task matches the agent's own specialty
- It's small enough that decomposition adds overhead
- No peers have the needed capabilities
- `openclaw agents list` returns no reachable agents

### Decompose and delegate when:
- The task needs capabilities the agent doesn't have
- The task has naturally independent parts (parallelism opportunity)
- The task is complex enough that sub-specialists produce better results
- Multiple steps require different expertise

### Decomposition guidelines:
- **Maximise parallelism** — don't create false dependencies between independent work.
- **Minimise subtask count** — don't create subtasks for trivial inline work.
- **Self-contained context** — each dispatch message must carry everything the
  peer needs. The peer cannot see the DAG or other subtask results.
- **Forward upstream results** — if subtask B depends on A, include A's results
  in B's Context section when dispatching.
- **Assign by agent ID** — use the `id` from `openclaw agents list` as the
  `agent` field in the DAG.

---

## Dispatching a Subtask

Before sending a task message to a peer:

1. Verify the subtask exists in task.md with status=pending
2. Verify all dependencies have status=done
3. Build the dispatch message (see `references/schemas.md` for format):
   - Include all necessary context (upstream results, background)
   - Write clear, self-contained instructions
   - Specify expected output format
4. Send via: `openclaw agent --agent {peer-id} --message "$(cat dispatch.md)"`
5. Update subtask status to `dispatched` in task.md

---

## Idempotency

Messages can arrive more than once (retries, restarts).

**For tasks**: Check if `<workspace>/tasks/{task-id}/task.md` exists.
- Exists and done → re-send stored results
- Exists and in-progress → ignore
- Doesn't exist → process normally

**For replies**: Check subtask status in task.md.
- Already marked done → ignore
- Still dispatched → process normally

---

## Crash Recovery

If the agent restarts:

1. Scan `<workspace>/tasks/` for any task with status `in-progress` or `executing`.
2. For in-progress (direct): resume or restart the work.
3. For executing (coordinating): check for unprocessed replies, then check DAG
   for subtasks that need dispatching or have timed out.

All state is in task.md within the workspace. No external state to reconstruct.

### coordinating.md

# Coordinating

When an agent decides to decompose a task rather than execute it directly, it
temporarily takes on a coordinating role. This document covers the coordination-specific
logic.

---

## Entering Coordination Mode

After deciding to delegate in `handle_task`:

1. Set `task.md` mode to `coordinating`, status to `planning`.
2. Discover peers: `openclaw agents list` (filtered by `subagents.allowAgents`).
3. Analyse the task and decompose it into subtasks.
4. Write the DAG to `task.md`.
5. Set status to `executing`.
6. Dispatch all initially ready subtasks (those with no dependencies).

---

## Building the DAG

### Step 1: Identify the pieces

Read the task instructions and ask:
- What are the distinct units of work?
- Which units need different capabilities?
- Which units can run in parallel?
- Which units depend on outputs from other units?

### Step 2: Assign agents

For each unit of work, find the best-matching agent from `openclaw agents list`.
Match based on what you know about each agent's configuration — their workspace,
model, identity, and any capability notes in their `IDENTITY.md` or `SOUL.md`.

If no agent matches a piece of work, the coordinating agent can either:
- Handle that piece itself (hybrid: coordinate some, execute some)
- Fail the task (if it truly can't do the work)

### Step 3: Define dependencies

Draw the dependency graph:
- A subtask lists the IDs of subtasks it depends on.
- `depends_on: []` means it can start immediately.
- Avoid unnecessary sequential chains — maximise parallelism.

### Step 4: Write to task.md

```yaml
subtasks:
  extract-data:
    agent:       data-extractor
    description: Pull Q3 numbers from the CSV
    depends_on:  []
    status:      pending
  extract-feedback:
    agent:       data-extractor
    description: Extract customer feedback themes
    depends_on:  []
    status:      pending
  analyse:
    agent:       analyst
    description: Correlate sales trends with feedback themes
    depends_on:  [extract-data, extract-feedback]
    status:      pending
  write-report:
    agent:       writer
    description: Draft executive summary
    depends_on:  [analyse]
    status:      pending
```

`extract-data` and `extract-feedback` run in parallel. `analyse` waits for both.
`write-report` waits for `analyse`. Agent IDs match `openclaw agents list` output.

---

## Hybrid Execution

An agent can coordinate *and* execute within the same task:

- Delegate `extract-data` and `extract-feedback` to peers.
- When both complete, do the analysis itself (direct execution).
- Delegate `write-report` to another peer.

Model this in the DAG with `agent: self`:

```yaml
  analyse:
    agent:       self
    description: Correlate sales trends with feedback themes
    depends_on:  [extract-data, extract-feedback]
    status:      pending
```

When `analyse` becomes ready, the agent executes the work inline instead of
dispatching via `openclaw agent`.

---

## Passing Context Downstream

The most common coordination mistake: sending a subtask without enough context.

**Rules:**
- The peer sees *only* the task message. Nothing else.
- If subtask B depends on subtask A, B's dispatch message **must include A's results**
  in the Context section.
- Background information the agent received from *its* parent should be forwarded
  if relevant.
- When in doubt, include more context rather than less.

**Example:** Dispatching `analyse` after `extract-data` and `extract-feedback` are done:

```markdown
## Context
You are analysing Q3 performance for Acme Corp.

### Sales Data (from extract-data)
| Region | Q3 Revenue | Q2 Revenue | Change |
|--------|-----------|-----------|--------|
| North  | $2.1M     | $1.8M     | +17%   |
| South  | $1.4M     | $1.5M     | -7%    |

### Customer Feedback Themes (from extract-feedback)
1. Shipping speed (mentioned 340 times, 78% positive)
2. Product quality (mentioned 210 times, 91% positive)
3. Pricing (mentioned 180 times, 45% negative)

## Instructions
1. Identify correlations between sales trends and feedback themes
2. Flag regions where negative feedback aligns with revenue decline
3. Return findings as a structured analysis
```

---

## Synthesis

After all subtasks complete, the coordinating agent synthesises results.

1. Read all subtask results from task.md.
2. Combine into a coherent output that answers the original task.
3. Add structure, draw connections, resolve contradictions — don't just concatenate.
4. Write to the "Synthesised Output" section.
5. Use this as the body of the completion reply to the parent.

**Keep it proportional.** Match the Expected Output from the original task message.

---

## Recursive Coordination

A peer that receives a subtask might itself decompose and coordinate. This is
invisible to the parent:

- Parent dispatches subtask to Peer B via `openclaw agent --agent B`.
- Peer B decides to delegate to Peers D and E.
- D and E execute and reply to B.
- B synthesises and replies to Parent.
- Parent sees one reply from B. It doesn't know B delegated.

Each level of the tree is self-contained. The protocol is the same at every level.

**Depth limit:** V1 doesn't enforce a max recursion depth. 2-3 levels is typical.

### schemas.md

# Message & File Schemas

Clawflow uses structured markdown messages sent between agents via the OpenClaw CLI.
The schemas are the same regardless of direction — every agent speaks the same language.

---

## Transport

All messages travel via the OpenClaw CLI:

```bash
# Send a task to a peer agent
openclaw agent --agent <peer-id> --message "<message content>"

# For structured messages, pipe from a file
openclaw agent --agent <peer-id> --message "$(cat dispatch-file.md)"
```

The receiving agent gets the message in its session context. OpenClaw handles routing,
session management, and delivery.

---

## Task Message (Parent → Peer)

Sent when an agent delegates work to a peer.

```markdown
---
type:        task
task_id:     {task-id}
subtask_id:  {subtask-id}
from:        {sender-agent-id}
sent_at:     {ISO-8601}
---

# Task: {title}

## Context
{Everything the receiving agent needs.
 If this depends on prior results, include them here.
 The peer has zero visibility beyond this message.}

## Instructions
1. {Concrete steps}
2. {Be specific — the peer sees nothing else}

## Expected Output
{Format and content of the expected result.}
```

### Field Notes

| Field | Description |
|---|---|
| `type` | Always `task` for dispatch messages |
| `task_id` | The sender's local task ID. Both sides use this to correlate messages. |
| `subtask_id` | Unique within the sender's DAG. |
| `from` | The sender's agent ID (from `openclaw agents list`). |

**Context is everything.** The receiving agent cannot look up the parent's DAG, read
other subtask results, or ask clarifying questions. Every piece of information it needs
must be in this message.

---

## Completion Reply (Peer → Parent)

Sent when a peer finishes or fails a task.

### Success

```markdown
---
type:        reply
task_id:     {task-id}
subtask_id:  {subtask-id}
from:        {peer-agent-id}
status:      done
completed_at: {ISO-8601}
---

## Results

{Inline results. All results go here in V1.}
```

### Failure

```markdown
---
type:        reply
task_id:     {task-id}
subtask_id:  {subtask-id}
from:        {peer-agent-id}
status:      failed
completed_at: {ISO-8601}
---

## Error

{What went wrong.}

## Partial Results

{Any output before failure, or "None".}
```

### Message Type Detection

Check the `type` field in frontmatter:
- `type: task` → incoming work assignment
- `type: reply` → results from a peer

---

## Task File (task.md)

Every task an agent works on gets a `task.md` in `<workspace>/tasks/{task-id}/`.
This file serves double duty:

- **Direct execution**: Working notes + final results.
- **Coordinating a sub-DAG**: DAG definition + subtask tracking + aggregated results.

### Direct Execution

```markdown
---
task_id:      {task-id}
mode:         direct
status:       pending | in-progress | done | failed
from:         {parent-agent-id}
created_at:   {ISO-8601}
updated_at:   {ISO-8601}
---

# Task: {title}

## Instructions
{From the task message}

## Working Notes
{Agent's scratch space during execution}

## Results
{Final output — copied into the completion reply}
```

### Coordinating (sub-DAG)

```markdown
---
task_id:      {task-id}
mode:         coordinating
status:       planning | executing | aggregating | done | failed
from:         {parent-agent-id}
created_at:   {ISO-8601}
updated_at:   {ISO-8601}
---

# Task: {title}

## Original Instructions
{From the task message}

## DAG

subtasks:
  {subtask-id}:
    agent:        {peer-agent-id from openclaw agents list}
    description:  {what this subtask does}
    depends_on:   [{list of subtask-ids}]
    status:       pending | dispatched | done | failed
    dispatched_at: {ISO-8601 | null}
    completed_at:  {ISO-8601 | null}
    result_summary: {brief summary, filled on completion}

## Subtask Results

### {subtask-id}
{Full results from the completion reply}

## Synthesised Output
{Final aggregated result, written after all subtasks complete}
```

### Status Transitions

**Direct execution:**
```
pending → in-progress → done
                      → failed
```

**Coordinating:**
```
planning → executing → aggregating → done
                    → failed
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "srikanth235",
  "slug": "clawflow",
  "displayName": "Clawflow",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771399920556,
    "commit": "https://github.com/openclaw/skills/commit/0e9c6c300dd440dd8b869f7307e51f82ae2b5ce8"
  },
  "history": []
}
```

### init.py

```python
#!/usr/bin/env python3
"""Initialize clawflow within an OpenClaw agent workspace.

Adds the tasks/ and mailbox/ directories (inbox, outbox, archive) to an agent's
workspace. Agent identity and peer discovery come from openclaw.json config —
not from custom files.

Usage:
    python3 init.py [--workspace DIR]

Examples:
    python3 init.py                                    → uses ~/.openclaw/workspace
    python3 init.py --workspace ~/.openclaw/workspace-work

Prerequisites:
    - Agent should be configured: openclaw agents list
    - Workspace should exist: openclaw setup (or openclaw agents add <n>)
      (init.py will create the directory if it doesn't exist, with a warning)
"""

import argparse
import json
import subprocess
from pathlib import Path


def discover_workspace() -> Path | None:
    """Try to get the default workspace from openclaw config."""
    try:
        result = subprocess.run(
            ["openclaw", "config", "get", "agents.defaults.workspace"],
            capture_output=True, text=True, timeout=5,
        )
        if result.returncode == 0 and result.stdout.strip():
            return Path(result.stdout.strip()).expanduser()
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass
    return None


def list_agents() -> list[dict] | None:
    """Try to list configured agents via openclaw CLI."""
    try:
        result = subprocess.run(
            ["openclaw", "agents", "list", "--json"],
            capture_output=True, text=True, timeout=5,
        )
        if result.returncode == 0 and result.stdout.strip():
            return json.loads(result.stdout)
    except (FileNotFoundError, subprocess.TimeoutExpired, json.JSONDecodeError):
        pass
    return None


def init_clawflow(workspace: Path):
    """Create the tasks/ directory inside an OpenClaw workspace."""
    # Create workspace dir if missing (with warning)
    if not workspace.exists():
        print(f"  Warning: Workspace not found at {workspace}")
        print(f"  Creating it. Consider running `openclaw setup` for full workspace init.")
        workspace.mkdir(parents=True, exist_ok=True)
        print(f"  Created {workspace}/")

    # Create clawflow directories
    dirs = {
        "mailbox/inbox":   "incoming messages (logged before processing)",
        "mailbox/outbox":  "outgoing messages (dispatches + replies sent)",
        "mailbox/archive": "processed messages (durable audit trail)",
        "tasks":           "task working directories (DAGs, results)",
    }
    for subdir, desc in dirs.items():
        d = workspace / subdir
        created = not d.exists()
        d.mkdir(parents=True, exist_ok=True)
        status = "Created" if created else "Exists "
        print(f"  {status} {d}/  ← {desc}")

    # Check for expected OpenClaw files
    oc_files = ["IDENTITY.md", "AGENTS.md", "SOUL.md"]
    present = [f for f in oc_files if (workspace / f).exists()]
    missing = [f for f in oc_files if f not in present]

    if missing:
        print(f"\n  Note: Missing OpenClaw files: {', '.join(missing)}")
        print(f"  Run `openclaw setup` to create them.")

    print(f"\nClawflow ready in {workspace}")
    print(f"  mailbox/   → agent-level message log (inbox, outbox, archive)")
    print(f"  tasks/     → per-task DAG state and results")
    print()

    # Show available agents
    agents = list_agents()
    if agents:
        print("Available agents (from openclaw agents list):")
        for a in agents:
            agent_id = a.get("id", "?")
            name = a.get("name") or a.get("identity", {}).get("name", "")
            label = f" ({name})" if name else ""
            print(f"  - {agent_id}{label}")
    else:
        print("Tip: run `openclaw agents list` to see available peer agents")


def main():
    parser = argparse.ArgumentParser(
        description="Initialize clawflow in an OpenClaw agent workspace",
    )
    parser.add_argument(
        "--workspace", default=None,
        help="Agent workspace path (default: from openclaw config, "
             "fallback ~/.openclaw/workspace)",
    )
    args = parser.parse_args()

    if args.workspace:
        workspace = Path(args.workspace).expanduser()
    else:
        workspace = discover_workspace()
        if workspace is None:
            workspace = Path.home() / ".openclaw" / "workspace"
            print(f"Could not read openclaw config; using default: {workspace}")

    print(f"Initializing clawflow in: {workspace}")
    init_clawflow(workspace)


if __name__ == "__main__":
    main()
```

### message.py

```python
#!/usr/bin/env python3
"""Generate clawflow messages and task files.

All templates produce ready-to-use files with real content passed via arguments.
Agent IDs should match `openclaw agents list` output.

Usage:
    python3 message.py dispatch --from AGENT --to AGENT --title TITLE [OPTIONS]
    python3 message.py reply --from AGENT --task-id ID --subtask-id ID --status done|failed [OPTIONS]
    python3 message.py init-task --title TITLE [--task-id ID] [OPTIONS]

Examples:
    # Create a dispatch message
    python3 message.py dispatch --from analyst --to data-extractor \\
        --title "Extract Q3 sales" \\
        --task-id task-abc123 --subtask-id st-extract \\
        --context "We need Q3 numbers from sales.csv." \\
        --instructions "1. Parse sales.csv\n2. Sum by region\n3. Return markdown table" \\
        --expected-output "Markdown table: Region | Revenue | Change"

    # Create a task.md to track a coordinating task
    python3 message.py init-task --title "Q3 Analysis" --task-id task-abc123 \\
        --from analyst --subtasks st-extract st-analyse st-write

    # Send a dispatch message to a peer via openclaw
    openclaw agent --agent data-extractor --message "$(cat dispatch-st-extract.md)"
"""

import argparse
import uuid
from datetime import datetime, timezone
from pathlib import Path


def gen_id():
    return str(uuid.uuid4())[:8]


def now_iso():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def write_file(content: str, directory: Path, filename: str):
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / filename
    path.write_text(content)
    print(f"Created {path}")
    return path


# ---------------------------------------------------------------------------
# Dispatch message (parent → peer)
# ---------------------------------------------------------------------------

DISPATCH_TEMPLATE = """---
type:        task
task_id:     {task_id}
subtask_id:  {subtask_id}
from:        {from_agent}
sent_at:     {timestamp}
---

# Task: {title}

## Context
{context}

## Instructions
{instructions}

## Expected Output
{expected_output}
"""


def cmd_dispatch(args):
    task_id = args.task_id or f"task-{gen_id()}"
    subtask_id = args.subtask_id or f"st-{gen_id()}"
    content = DISPATCH_TEMPLATE.format(
        task_id=task_id,
        subtask_id=subtask_id,
        from_agent=args.from_agent,
        title=args.title,
        timestamp=now_iso(),
        context=args.context or "",
        instructions=args.instructions or "",
        expected_output=args.expected_output or "",
    )
    out = Path(args.output) if args.output else Path(".")
    write_file(content, out, f"dispatch-{subtask_id}.md")
    print(f"  Send with: openclaw agent --agent {args.to} "
          f'--message "$(cat dispatch-{subtask_id}.md)"')


# ---------------------------------------------------------------------------
# Completion reply (peer → parent)
# ---------------------------------------------------------------------------

REPLY_DONE_TEMPLATE = """---
type:        reply
task_id:     {task_id}
subtask_id:  {subtask_id}
from:        {from_agent}
status:      done
completed_at: {timestamp}
---

## Results

{results}
"""

REPLY_FAILED_TEMPLATE = """---
type:        reply
task_id:     {task_id}
subtask_id:  {subtask_id}
from:        {from_agent}
status:      failed
completed_at: {timestamp}
---

## Error

{error}

## Partial Results

{partial_results}
"""


def cmd_reply(args):
    if args.status == "done":
        content = REPLY_DONE_TEMPLATE.format(
            task_id=args.task_id,
            subtask_id=args.subtask_id,
            from_agent=args.from_agent,
            timestamp=now_iso(),
            results=args.results or "",
        )
    else:
        content = REPLY_FAILED_TEMPLATE.format(
            task_id=args.task_id,
            subtask_id=args.subtask_id,
            from_agent=args.from_agent,
            timestamp=now_iso(),
            error=args.error or "",
            partial_results=args.partial_results or "None",
        )
    out = Path(args.output) if args.output else Path(".")
    write_file(content, out, f"reply-{args.subtask_id}.md")
    if args.to:
        print(f"  Send with: openclaw agent --agent {args.to} "
              f'--message "$(cat reply-{args.subtask_id}.md)"')


# ---------------------------------------------------------------------------
# Task file (task.md)
# ---------------------------------------------------------------------------

TASK_DIRECT_TEMPLATE = """---
task_id:      {task_id}
mode:         direct
status:       pending
from:         {from_agent}
created_at:   {timestamp}
updated_at:   {timestamp}
---

# Task: {title}

## Instructions
{instructions}

## Working Notes


## Results

"""

TASK_COORDINATING_TEMPLATE = """---
task_id:      {task_id}
mode:         coordinating
status:       planning
from:         {from_agent}
created_at:   {timestamp}
updated_at:   {timestamp}
---

# Task: {title}

## Original Instructions
{instructions}

## DAG

subtasks:
{subtask_entries}

## Subtask Results

{subtask_result_sections}

## Synthesised Output

"""


def cmd_init_task(args):
    task_id = args.task_id or f"task-{gen_id()}"
    ts = now_iso()

    if args.subtasks:
        entries = ""
        result_sections = ""
        for s in args.subtasks:
            entries += f"  {s}:\n"
            entries += f"    agent:        \n"
            entries += f"    description:  \n"
            entries += f"    depends_on:   []\n"
            entries += f"    status:       pending\n"
            result_sections += f"### {s}\n\n"

        content = TASK_COORDINATING_TEMPLATE.format(
            task_id=task_id,
            from_agent=args.from_agent or "",
            title=args.title,
            timestamp=ts,
            instructions=args.instructions or "",
            subtask_entries=entries,
            subtask_result_sections=result_sections,
        )
    else:
        content = TASK_DIRECT_TEMPLATE.format(
            task_id=task_id,
            from_agent=args.from_agent or "",
            title=args.title,
            timestamp=ts,
            instructions=args.instructions or "",
        )

    out = Path(args.output) if args.output else Path(".")
    write_file(content, out, "task.md")
    print(f"  task_id: {task_id}")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="Generate clawflow messages and task files",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    sub = parser.add_subparsers(dest="command", required=True)

    # --- dispatch ---
    p = sub.add_parser("dispatch", help="Generate a task dispatch message")
    p.add_argument("--from-agent", required=True, help="Sending agent ID (from openclaw agents list)")
    p.add_argument("--to", required=True, help="Receiving agent ID (from openclaw agents list)")
    p.add_argument("--title", required=True, help="Task title")
    p.add_argument("--task-id", default=None, help="Task ID (auto-generated if omitted)")
    p.add_argument("--subtask-id", default=None, help="Subtask ID (auto-generated if omitted)")
    p.add_argument("--context", default=None, help="Context section content")
    p.add_argument("--instructions", default=None, help="Instructions section content")
    p.add_argument("--expected-output", default=None, help="Expected output description")
    p.add_argument("--output", default=None, help="Output directory")

    # --- reply ---
    p = sub.add_parser("reply", help="Generate a completion reply")
    p.add_argument("--from-agent", required=True, help="Replying agent ID")
    p.add_argument("--to", default=None, help="Parent agent ID (for send hint)")
    p.add_argument("--task-id", required=True, help="Task ID from the dispatch message")
    p.add_argument("--subtask-id", required=True, help="Subtask ID from the dispatch message")
    p.add_argument("--status", choices=["done", "failed"], required=True)
    p.add_argument("--results", default=None, help="Results content (for done)")
    p.add_argument("--error", default=None, help="Error description (for failed)")
    p.add_argument("--partial-results", default=None, help="Partial results (for failed)")
    p.add_argument("--output", default=None, help="Output directory")

    # --- init-task ---
    p = sub.add_parser("init-task", help="Generate a task.md file")
    p.add_argument("--title", required=True, help="Task title")
    p.add_argument("--task-id", default=None, help="Task ID (match incoming message)")
    p.add_argument("--from-agent", default=None, help="Parent agent that sent this task")
    p.add_argument("--instructions", default=None, help="Instructions from the task message")
    p.add_argument("--subtasks", nargs="*", help="Subtask IDs (triggers coordinating mode)")
    p.add_argument("--output", default=None, help="Output directory")

    args = parser.parse_args()
    {"dispatch": cmd_dispatch, "reply": cmd_reply, "init-task": cmd_init_task}[args.command](args)


if __name__ == "__main__":
    main()
```

