---
name: agent-orchestrate
description: |
  Multi-agent orchestration patterns for OpenClaw. Quick reference for spawning sub-agents, parallel work, and basic coordination.
  
  Use when: simple parallel tasks, fan-out/fan-in, basic pipelines.
  
  For advanced dynamic orchestration (agent-built task trees, spawn vs fork, human-in-the-loop), see cord-trees skill instead.
version: 1.0.0
license: MIT
---

# Agent Orchestration — Quick Reference

Simple patterns for multi-agent coordination. For advanced dynamic orchestration, see **cord-trees**.

## Core Primitives

| Tool | Purpose |
|------|---------|
| `sessions_spawn` | Create isolated sub-agent with task |
| `subagents list` | Check status of running agents |
| `subagents steer` | Send guidance to running agent |
| `subagents kill` | Terminate an agent |
| `sessions_send` | Message another session |

## Spawn vs Fork

Two context strategies for sub-agents:

### Spawn (Clean Slate)
Sub-agent gets only its task prompt. No parent context.

```
Use when:
- Task is self-contained
- You want isolation (no context bleed)
- Subtask doesn't need sibling results
- Cheaper/faster (smaller context)
```

Example: "Research competitor X" — doesn't need to know about competitors Y and Z.

### Fork (Context-Inheriting)
Sub-agent receives accumulated results from siblings.

```
Use when:
- Synthesis/analysis across prior work
- Task builds on what others discovered
- Final integration step
```

Implementation: Include sibling results in the task prompt:
```
Task: Synthesize findings into recommendation.

Prior research:
- Competitor A: [result from agent 1]
- Competitor B: [result from agent 2]
- Market trends: [result from agent 3]
```

## Patterns

### 1. Parallel Fan-Out

Spawn N independent agents, wait for all to complete.

```python
# Pseudocode
tasks = ["research A", "research B", "research C"]
for task in tasks:
    sessions_spawn(task=task, label=f"research-{i}")

# Poll until all complete
while not all_complete(subagents list):
    wait(30s)

# Collect results from session histories
```

See: [references/fan-out.md](references/fan-out.md)

### 2. Pipeline (Sequential)

Each agent's output feeds the next.

```
Agent 1: Research → 
  Agent 2: Analyze (using research) → 
    Agent 3: Write (using analysis)
```

Implementation: Spawn agent 1, wait for completion, spawn agent 2 with agent 1's result, etc.

See: [references/pipeline.md](references/pipeline.md)

### 3. Dependency Tree

Tasks with explicit dependencies. Don't start X until Y completes.

```
#1 Research API surface
#2 Research GraphQL tradeoffs  
#3 Analysis (blocked-by: #1, #2)
#4 Recommendation (blocked-by: #3)
```

Implementation: Track state in a JSON file. Poll and spawn when dependencies clear.

See: [references/dependency-tree.md](references/dependency-tree.md)

### 4. Human-in-the-Loop

Pause workflow for human input at checkpoints.

```
Agent 1: Draft proposal →
  [CHECKPOINT: Human approves/rejects] →
    Agent 2: Implement approved proposal
```

Implementation: Agent 1 completes, orchestrator messages human via `sessions_send` or channel message, waits for response before spawning agent 2.

### 5. Supervisor Pattern

Orchestrator monitors agents and intervenes when stuck.

```python
while agents_running:
    status = subagents list
    for agent in status:
        if stuck_too_long(agent):
            subagents steer(target=agent, message="Try alternative approach...")
        if clearly_failed(agent):
            subagents kill(target=agent)
            # Retry or escalate
```

## State Management

For complex orchestrations, track state in a file:

```json
// orchestration-state.json
{
  "tasks": {
    "research-a": {"status": "complete", "result": "...", "sessionKey": "..."},
    "research-b": {"status": "running", "sessionKey": "..."},
    "synthesis": {"status": "blocked", "blockedBy": ["research-a", "research-b"]}
  }
}
```

Update after each spawn, completion check, or state change.

## Best Practices

1. **Label agents clearly** — Use descriptive labels for `subagents list` readability
2. **Set timeouts** — Use `runTimeoutSeconds` to prevent runaways
3. **Don't over-parallelize** — More agents ≠ better. Consider token costs.
4. **Checkpoint expensive work** — Write intermediate results to files
5. **Handle failures** — Decide: retry, skip, or escalate to human
6. **Keep tasks focused** — One clear goal per agent. Easier to debug.

## Anti-Patterns

❌ Polling in tight loops — Use reasonable intervals (30s+)
❌ Spawning agents for trivial tasks — Just do it yourself
❌ Giant context dumps — Summarize, don't copy entire histories
❌ No failure handling — Agents fail. Plan for it.

## Choosing a Pattern

| Situation | Pattern |
|-----------|---------|
| N independent research tasks | Fan-out |
| Step A → Step B → Step C | Pipeline |
| Complex task with prerequisites | Dependency tree |
| Need human approval mid-flow | Human-in-the-loop |
| Long-running with potential issues | Supervisor |
| Simple one-off subtask | Just spawn one agent |

## Quick Reference

```bash
# Spawn a sub-agent
sessions_spawn(task="Do X", label="my-task", runTimeoutSeconds=300)

# Check status
subagents(action="list")

# Send guidance
subagents(action="steer", target="my-task", message="Focus on Y instead")

# Kill runaway
subagents(action="kill", target="my-task")
```

## [Additional Markdown]

### references/dependency-tree.md

# Dependency Tree Pattern

Complex task graphs with explicit prerequisites. Tasks only start when their dependencies complete.

## When to Use

- Tasks have partial ordering (some parallel, some sequential)
- Complex projects with multiple workstreams
- When you need explicit "blocked-by" relationships

## Data Structure

```json
{
  "tasks": {
    "research-api": {
      "task": "Audit current REST API surface",
      "status": "complete",
      "result": "47 endpoints, 12 nested resources...",
      "blockedBy": []
    },
    "research-graphql": {
      "task": "Research GraphQL trade-offs",
      "status": "complete",
      "result": "Key advantages: reduced over-fetching...",
      "blockedBy": []
    },
    "get-scale": {
      "task": "ASK: How many concurrent users?",
      "status": "complete",
      "result": "10K-100K",
      "blockedBy": ["research-api"]
    },
    "analysis": {
      "task": "Comparative analysis",
      "status": "running",
      "blockedBy": ["research-graphql", "get-scale"]
    },
    "recommendation": {
      "task": "Write migration recommendation",
      "status": "pending",
      "blockedBy": ["analysis"]
    }
  }
}
```

## Implementation

```python
import json

STATE_FILE = "orchestration-state.json"

def load_state():
    with open(STATE_FILE) as f:
        return json.load(f)

def save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)

def get_ready_tasks(state):
    """Tasks with all dependencies complete."""
    ready = []
    for name, task in state["tasks"].items():
        if task["status"] != "pending":
            continue
        deps = task["blockedBy"]
        if all(state["tasks"][d]["status"] == "complete" for d in deps):
            ready.append(name)
    return ready

def run_orchestration():
    state = load_state()
    
    while True:
        # Find tasks ready to run
        ready = get_ready_tasks(state)
        
        if not ready:
            # Check if all done or deadlocked
            pending = [t for t, v in state["tasks"].items() if v["status"] == "pending"]
            running = [t for t, v in state["tasks"].items() if v["status"] == "running"]
            
            if not pending and not running:
                print("All tasks complete!")
                break
            elif not running:
                print("Deadlock detected - pending tasks have unmet dependencies")
                break
            else:
                # Wait for running tasks
                time.sleep(30)
                update_running_status(state)
                continue
        
        # Spawn ready tasks
        for task_name in ready:
            task = state["tasks"][task_name]
            
            # Build context from dependencies (fork pattern)
            dep_context = build_dependency_context(state, task["blockedBy"])
            full_task = f"{task['task']}\n\nContext from prior work:\n{dep_context}"
            
            sessions_spawn(task=full_task, label=task_name)
            task["status"] = "running"
        
        save_state(state)
        time.sleep(30)
        update_running_status(state)

def build_dependency_context(state, deps):
    """Collect results from completed dependencies."""
    context = []
    for dep in deps:
        result = state["tasks"][dep].get("result", "")
        context.append(f"[{dep}]: {result}")
    return "\n\n".join(context)
```

## Visualization

```
#1 [complete] Research API surface
#2 [complete] Research GraphQL trade-offs
#3 [complete] ASK: concurrent users? (blocked-by: #1)
#4 [running]  Comparative analysis (blocked-by: #2, #3)
#5 [pending]  Write recommendation (blocked-by: #4)
```

## Human Tasks (ASK nodes)

Some tasks require human input:

```json
{
  "get-scale": {
    "task": "ASK: How many concurrent users?",
    "type": "ask",
    "options": ["<1K", "1K-10K", "10K-100K", ">100K"],
    "status": "waiting",
    "blockedBy": ["research-api"]
  }
}
```

When an ASK task becomes ready:
1. Pause orchestration
2. Message human with question
3. Wait for response
4. Store response as result
5. Mark complete, resume orchestration

## Error Recovery

```python
def handle_failure(state, task_name):
    task = state["tasks"][task_name]
    
    # Option 1: Retry
    task["status"] = "pending"
    task["retries"] = task.get("retries", 0) + 1
    
    # Option 2: Skip (mark as complete with error)
    task["status"] = "complete"
    task["result"] = "SKIPPED: {error}"
    
    # Option 3: Escalate
    notify_human(f"Task {task_name} failed, manual intervention needed")
    task["status"] = "blocked_manual"
```

## Design Tips

1. **Keep the tree shallow** — Deep trees are hard to debug
2. **Make dependencies explicit** — Don't assume ordering
3. **Plan for human checkpoints** — Not everything can be automated
4. **Persist state frequently** — Recovery is easier with checkpoints
5. **Visualize the tree** — Print status regularly for debugging

### references/fan-out.md

# Fan-Out Pattern

Spawn N parallel agents for independent tasks, collect all results.

## When to Use

- Research multiple topics simultaneously
- Process multiple files/items in parallel
- Any task that can be cleanly divided with no dependencies

## Implementation

```python
# 1. Define tasks
tasks = [
    {"label": "research-competitor-a", "task": "Research competitor A's pricing model"},
    {"label": "research-competitor-b", "task": "Research competitor B's features"},
    {"label": "research-competitor-c", "task": "Research competitor C's market position"},
]

# 2. Spawn all agents
for t in tasks:
    sessions_spawn(
        task=t["task"],
        label=t["label"],
        runTimeoutSeconds=600  # 10 min timeout
    )

# 3. Wait for completion (don't poll too aggressively)
import time
max_wait = 900  # 15 minutes
start = time.time()

while time.time() - start < max_wait:
    status = subagents(action="list")
    running = [a for a in status if a["status"] == "running"]
    if not running:
        break
    time.sleep(30)  # Check every 30 seconds

# 4. Collect results
results = {}
for t in tasks:
    history = sessions_history(label=t["label"])
    results[t["label"]] = extract_final_result(history)
```

## Handling Partial Failures

Some agents may fail while others succeed:

```python
completed = []
failed = []

for t in tasks:
    status = get_agent_status(t["label"])
    if status == "complete":
        completed.append(t["label"])
    else:
        failed.append(t["label"])

if failed:
    # Options:
    # 1. Retry failed tasks
    # 2. Proceed with partial results
    # 3. Escalate to human
    pass
```

## Cost Considerations

Each spawned agent:
- Has its own context window (tokens)
- Makes its own API calls
- Incurs separate costs

For 5 agents doing 10-minute tasks, you're paying for 5x the compute. Only parallelize when the time savings justify the cost.

## Example: Parallel Research Synthesis

```
Task: Research 5 competitors and synthesize findings

Phase 1 (Fan-out):
├── Agent 1: Research Competitor A (spawn)
├── Agent 2: Research Competitor B (spawn)
├── Agent 3: Research Competitor C (spawn)
├── Agent 4: Research Competitor D (spawn)
└── Agent 5: Research Competitor E (spawn)

[Wait for all to complete]

Phase 2 (Synthesis):
└── Agent 6: Synthesize all findings (fork - receives all results)
```

The synthesis agent gets all 5 research results injected into its context.

### references/pipeline.md

# Pipeline Pattern

Sequential chain where each agent's output feeds the next.

## When to Use

- Multi-stage processing (research → analyze → write)
- Workflows with natural handoff points
- When each stage transforms or builds on the previous

## Implementation

```python
stages = [
    {"label": "stage-1-research", "task": "Research the topic: {topic}"},
    {"label": "stage-2-analyze", "task": "Analyze this research and identify key themes:\n\n{prev_result}"},
    {"label": "stage-3-write", "task": "Write a report based on this analysis:\n\n{prev_result}"},
]

prev_result = ""

for i, stage in enumerate(stages):
    # Inject previous result into task
    task = stage["task"].format(topic=topic, prev_result=prev_result)
    
    # Spawn and wait
    sessions_spawn(task=task, label=stage["label"])
    wait_for_completion(stage["label"])
    
    # Extract result for next stage
    prev_result = get_agent_result(stage["label"])
```

## Checkpoint Files

For long pipelines, write intermediate results to files:

```
pipeline-state/
├── stage-1-research.md    # Research output
├── stage-2-analysis.md    # Analysis output
└── stage-3-report.md      # Final report
```

Benefits:
- Resume from checkpoint on failure
- Human can review intermediate stages
- Debugging visibility

## Error Handling

```python
for stage in stages:
    try:
        run_stage(stage)
    except StageFailure:
        # Options:
        # 1. Retry this stage
        # 2. Rollback to previous checkpoint
        # 3. Escalate to human with partial progress
        # 4. Skip and continue (if stage is optional)
        pass
```

## Example: Content Pipeline

```
Input: "Write a blog post about AI agents"

Stage 1 - Research Agent:
  Task: "Research current trends in AI agents"
  Output: Research notes (saved to research.md)

Stage 2 - Outline Agent:
  Task: "Create a blog post outline from this research: {research}"
  Output: Outline (saved to outline.md)

Stage 3 - Draft Agent:
  Task: "Write a draft blog post following this outline: {outline}"
  Output: Draft (saved to draft.md)

Stage 4 - Edit Agent:
  Task: "Edit and polish this draft: {draft}"
  Output: Final post (saved to final.md)
```

## vs Fan-Out

| Pipeline | Fan-Out |
|----------|---------|
| Sequential | Parallel |
| Each stage depends on previous | Independent tasks |
| Slower but structured | Faster but no dependencies |
| Natural for transformation workflows | Natural for divide-and-conquer |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "moltonbot000",
  "slug": "agent-orchestrate",
  "displayName": "Agent Orchestrate",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771688601395,
    "commit": "https://github.com/openclaw/skills/commit/f8c58769d2d029c99fca09e61d2169c1149c6aab"
  },
  "history": []
}
```

