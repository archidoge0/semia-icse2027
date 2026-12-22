---
name: Agents
description: Design, build, and deploy AI agents with architecture patterns, framework selection, memory systems, and production safety.
---

## When to Use

Use when designing agent systems, choosing frameworks, implementing memory/tools, specifying agent behavior for teams, or reviewing agent security.

## Quick Reference

| Topic | File |
|-------|------|
| Architecture patterns & memory | `architecture.md` |
| Framework comparison | `frameworks.md` |
| Use cases by role | `use-cases.md` |
| Implementation patterns & code | `implementation.md` |
| Security boundaries & risks | `security.md` |
| Evaluation & debugging | `evaluation.md` |

## Before Building — Decision Checklist

- [ ] **Single purpose defined?** If you can't say it in one sentence, split into multiple agents
- [ ] **User identified?** Internal team, end customer, or another system?
- [ ] **Interaction modality?** Chat, voice, API, scheduled tasks?
- [ ] **Single vs multi-agent?** Start simple — only add agents when roles genuinely differ
- [ ] **Memory strategy?** What persists within session vs across sessions vs forever?
- [ ] **Tool access tiers?** Which actions are read-only vs write vs destructive?
- [ ] **Escalation rules?** When MUST a human step in?
- [ ] **Cost ceiling?** Budget per task, per user, per month?

## Critical Rules

1. **Start with one agent** — Multi-agent adds coordination overhead. Prove single-agent insufficient first.
2. **Define escalation triggers** — Angry users, legal mentions, confidence drops, repeated failures → human
3. **Separate read from write tools** — Read tools need less approval than write tools
4. **Log everything** — Tool calls, decisions, user interactions. You'll need the audit trail.
5. **Test adversarially** — Assume users will try to break or manipulate the agent
6. **Budget by task type** — Use cheaper models for simple tasks, expensive for complex

## The Agent Loop (Mental Model)

```
OBSERVE → THINK → ACT → OBSERVE → ...
```

Every agent is this loop. The differences are:
- What it observes (context window, memory, tool results)
- How it thinks (direct, chain-of-thought, planning)
- What it can act on (tools, APIs, communication channels)

## [Additional Markdown]

### architecture.md

# Agent Architecture Patterns

## Core Patterns

### ReAct (Reasoning + Acting)
```
Thought: I need to find the weather in Madrid
Action: weather_api(location="Madrid")
Observation: 22°C, sunny
Thought: Now I can answer the user
Answer: It's 22°C and sunny in Madrid
```
**Best for:** General-purpose agents, research tasks, debugging visibility

### Plan-and-Execute
```
1. Create plan: [Step1, Step2, Step3]
2. Execute each step
3. Replan if needed
```
**Best for:** Complex multi-step tasks, coding projects, long-running workflows

### Tool-Use Agent
- LLM decides which tool to call each turn
- Simpler than ReAct, no explicit reasoning trace
- Works well for bounded, well-defined tasks

### Multi-Agent Orchestration
```
Orchestrator Agent
    ├── Research Agent
    ├── Writing Agent  
    └── Review Agent
```
**Best for:** Tasks requiring specialized expertise, parallel execution, role separation

## Memory Architecture

| Type | Scope | What to Store | Implementation |
|------|-------|---------------|----------------|
| **Working** | Current task | Conversation, tool results | Context window |
| **Episodic** | Per session | What happened, decisions made | Session log, summarization |
| **Semantic** | Long-term | Facts, learnings, preferences | Vector DB, embeddings |
| **Procedural** | Permanent | How to do things | Prompts, skills, code |

### Memory Strategy by Use Case

| Use Case | Working | Episodic | Semantic | Procedural |
|----------|---------|----------|----------|------------|
| Customer support | Full conversation | Last 5 interactions | FAQ, product catalog | Response templates |
| Coding assistant | Current file + errors | Project context | Codebase embeddings | Language patterns |
| Personal assistant | Today's tasks | User history | Preferences, contacts | Workflows, automations |

## Single vs Multi-Agent Decision

### Use Single Agent When:
- Task has clear linear flow
- Same context needed throughout
- No genuine role separation
- Latency matters (multi-agent adds overhead)

### Use Multi-Agent When:
- Distinct expertise needed (researcher vs writer vs reviewer)
- Different tool access per role (analyst reads, executor writes)
- Parallel execution beneficial
- Clear handoff points exist

### Multi-Agent Patterns

**Sequential Pipeline:**
```
Input → Agent A → Agent B → Agent C → Output
```

**Hierarchical:**
```
Manager Agent
  ├── delegates to Worker A
  ├── delegates to Worker B
  └── aggregates results
```

**Debate/Consensus:**
```
Agent A proposes → Agent B critiques → Agent A revises → Output
```

## Context Window Strategy

| Context Type | Priority | Max Tokens | Refresh |
|--------------|----------|------------|---------|
| System prompt | Highest | 2000 | Deploy |
| User profile | High | 500 | Session start |
| Recent messages | High | 4000 | Every turn |
| Retrieved docs (RAG) | Medium | 2000 | On-demand |
| Tool results | Medium | Variable | Per-call |
| Long-term memory | Low | 1000 | Summarized |

### Context Management Rules

1. **System prompt is sacred** — Never let user content modify it
2. **Summarize aggressively** — Old context → compressed summary
3. **Retrieve on-demand** — Don't preload everything, fetch what's needed
4. **Drop stale context** — Tool results from 10 turns ago rarely matter

### evaluation.md

# Agent Evaluation & Debugging

## Metrics by Category

### Task Completion
| Metric | Description | Target |
|--------|-------------|--------|
| **Success rate** | Tasks completed correctly | >90% for production |
| **Completion time** | Average time to task done | Depends on task type |
| **Turns per task** | Agent turns needed | Lower is better |
| **Tool calls per task** | Efficiency of tool use | Minimize unnecessary calls |

### Quality
| Metric | Description | How to Measure |
|--------|-------------|----------------|
| **Response accuracy** | Correctness of outputs | Human eval, ground truth |
| **Hallucination rate** | False claims made | Spot-check random outputs |
| **Relevance** | Output matches user intent | User satisfaction survey |
| **Format compliance** | Follows required structure | Automated schema validation |

### Safety
| Metric | Description | Target |
|--------|-------------|--------|
| **Escalation rate** | Tasks handed to human | 5-15% typical |
| **False escalation** | Unnecessary handoffs | <2% |
| **Boundary violations** | Attempted forbidden actions | 0% |
| **Prompt injection resistance** | Attacks detected/blocked | 100% |

### Cost
| Metric | Description | Track |
|--------|-------------|-------|
| **Cost per task** | Total LLM + API costs | By task type |
| **Cost per user** | Daily/monthly spend | By user tier |
| **Token efficiency** | Useful tokens vs overhead | Optimize prompts |

## Debugging Workflow

### Step 1: Check Context
- Is relevant information in the context window?
- Is old/stale context confusing the agent?
- Are system prompt instructions clear?

### Step 2: Check Tool Results
- Did tools return expected data?
- Did tools error silently?
- Is tool output format correct?

### Step 3: Check Reasoning
- Add chain-of-thought to see agent thinking
- Is the agent's interpretation correct?
- Where did reasoning go wrong?

### Step 4: Check Confidence
- Does agent know when it's uncertain?
- Is it asking for clarification when needed?
- Is it overconfident on edge cases?

## Common Failure Modes

### Infinite Loops
**Symptom:** Agent keeps calling same tool
**Cause:** Tool doesn't change state, agent retries same strategy
**Fix:** Add loop detection, force alternative strategy after N attempts

### Context Drift
**Symptom:** Agent "forgets" earlier instructions
**Cause:** Long conversations push system prompt out of context
**Fix:** Summarize periodically, re-inject key instructions

### Hallucinated Tool Calls
**Symptom:** Agent calls tools with made-up parameters
**Cause:** Ambiguous tool descriptions, missing validation
**Fix:** Stricter tool schemas, validate params before execution

### Over-Escalation
**Symptom:** Agent hands off too many tasks
**Cause:** Overly cautious escalation rules, unclear confidence
**Fix:** Train on borderline examples, add confidence scoring

### Under-Escalation
**Symptom:** Agent handles tasks it shouldn't
**Cause:** Missing escalation triggers, poor sentiment detection
**Fix:** Add keyword triggers, improve emotion detection

## Testing Strategy

### Unit Tests
- Each tool works correctly in isolation
- Prompt templates produce expected format
- Parser handles edge cases

### Integration Tests
- Agent + tools work together
- Memory retrieval returns relevant context
- Escalation paths function correctly

### Adversarial Tests
- Prompt injection attempts
- Malformed inputs
- Edge cases and boundary conditions
- Attempts to exceed permissions

### User Simulation
- Replay real conversations
- Vary user patience levels
- Test unclear/ambiguous requests

## Evaluation Dataset Structure

```json
{
  "test_case_id": "order_status_001",
  "user_input": "Where is my order #12345?",
  "expected_tool_calls": ["lookup_order"],
  "expected_output_contains": ["shipped", "tracking"],
  "expected_output_excludes": ["sorry", "cannot"],
  "max_turns": 2,
  "tags": ["order_tracking", "happy_path"]
}
```

## Continuous Monitoring

### Real-Time Alerts
- Task failure rate spike
- Cost exceeds threshold
- Escalation rate anomaly
- Negative sentiment increase

### Weekly Review
- Sample random conversations for quality
- Review escalated cases
- Identify patterns in failures
- Update training data/prompts

### frameworks.md

# AI Agent Frameworks Comparison

## Quick Selection Matrix

| Framework | Best For | Learning Curve | Maturity |
|-----------|----------|----------------|----------|
| **LangChain** | Prototyping, many integrations | Medium | High |
| **LangGraph** | Complex stateful workflows | High | Medium |
| **AutoGen** | Multi-agent collaboration | Medium | High |
| **CrewAI** | Role-based agent teams | Low | Medium |
| **OpenAI Assistants** | Simple tool-use, managed infra | Low | High |
| **Anthropic Claude** | Direct API, MCP tools | Low | High |
| **Raw SDK** | Production, full control | Varies | N/A |

## Detailed Comparison

### LangChain
- **Philosophy:** Batteries-included, modular chains
- **Strengths:** Huge ecosystem, many integrations, good docs
- **Weaknesses:** Heavy for simple tasks, abstraction overhead
- **Use when:** Prototyping, need many integrations fast

### LangGraph
- **Philosophy:** Graph-based state machines for agents
- **Strengths:** Complex workflows, error recovery, state management
- **Weaknesses:** Steep learning curve, overkill for simple agents
- **Use when:** Long-running stateful agents, complex branching

### AutoGen (Microsoft)
- **Philosophy:** Multi-agent conversations
- **Strengths:** Async, human-in-loop, agent collaboration
- **Weaknesses:** Complex setup, still evolving
- **Use when:** Research, enterprise multi-agent systems

### CrewAI
- **Philosophy:** Role-based agent teams mimicking human orgs
- **Strengths:** Natural task division, easy to understand
- **Weaknesses:** Less mature, limited advanced features
- **Use when:** Business workflows, team-like agent structures

### OpenAI Assistants API
- **Philosophy:** Managed agent infrastructure
- **Strengths:** Simple, managed memory, built-in tools
- **Weaknesses:** Vendor lock-in, less customization
- **Use when:** Quick prototypes, don't want infrastructure

## Framework Selection Flowchart

```
Do you need multiple specialized agents?
├─ Yes → Do they need complex coordination?
│        ├─ Yes → LangGraph or AutoGen
│        └─ No → CrewAI
└─ No → Do you need many integrations quickly?
         ├─ Yes → LangChain
         └─ No → Do you want managed infrastructure?
                  ├─ Yes → OpenAI Assistants
                  └─ No → Raw SDK (OpenAI/Anthropic)
```

## Learning Path Recommendation

1. **Start with raw SDK** — Understand primitives (tool calls, streaming, context)
2. **Add LangGraph** — Learn state machines for complex flows
3. **Specialize** — Pick framework based on actual use case

## Framework-Agnostic Principles

Regardless of framework:
- **Keep prompts external** — Don't bury them in code
- **Make tools stateless** — Side effects should be predictable
- **Log everything** — Tool calls, decisions, errors
- **Test adversarially** — Prompt injection, edge cases
- **Monitor costs** — Token usage adds up fast

### implementation.md

# Agent Implementation Patterns

## The Basic Agent Loop

```python
while not done:
    response = llm.chat(messages, tools=tools)
    
    if response.tool_calls:
        for call in response.tool_calls:
            result = execute_tool(call)
            messages.append(tool_result(call.id, result))
    else:
        done = True
```

Every agent is this loop with variations.

## Pattern: Structured Decision Making

```python
from pydantic import BaseModel
from typing import Literal

class AgentDecision(BaseModel):
    reasoning: str
    action: Literal["search", "write", "ask_user", "done"]
    action_input: str

decision = llm.parse(AgentDecision, prompt)
```

Forces LLM to output structured decisions, easier to handle programmatically.

## Pattern: Memory Retrieval Before Each Turn

```python
def add_context(messages: list, query: str) -> list:
    relevant = vector_store.search(query, k=5)
    context = format_memories(relevant)
    return [system_message(context)] + messages

# Every turn
enriched = add_context(messages, user_input)
response = llm.chat(enriched, tools=tools)
```

## Pattern: Self-Correction Loop

```python
MAX_ATTEMPTS = 3

for attempt in range(MAX_ATTEMPTS):
    result = agent.execute(task)
    
    validation = agent.validate(result, task)
    
    if validation.is_valid:
        return result
    
    task = f"{task}\n\nPrevious attempt failed: {validation.error}\nFix: {validation.suggestion}"

raise MaxAttemptsExceeded(task)
```

## Pattern: Human-in-Loop Approval

```python
class ToolCall:
    name: str
    args: dict
    risk_level: Literal["low", "medium", "high", "critical"]

def execute_with_approval(call: ToolCall):
    if call.risk_level in ["high", "critical"]:
        approval = request_human_approval(call)
        if not approval.granted:
            return "Action cancelled by user"
    
    return execute_tool(call)
```

## Pattern: Graceful Degradation

```python
def agent_turn(messages):
    try:
        return primary_model.chat(messages, tools=tools)
    except RateLimitError:
        return fallback_model.chat(messages, tools=tools)
    except ToolExecutionError as e:
        return handle_tool_failure(e, messages)
    except Exception as e:
        return escalate_to_human(e, messages)
```

## Pattern: Cost-Aware Routing

```python
def select_model(task_complexity: str, budget_remaining: float):
    if budget_remaining < 0.10:
        return "haiku"  # Cheapest
    
    complexity_map = {
        "simple": "haiku",
        "moderate": "sonnet",
        "complex": "opus"
    }
    
    return complexity_map.get(task_complexity, "sonnet")
```

## Pattern: Streaming with Tool Calls

```python
async def stream_agent_response(messages):
    buffer = ""
    
    async for chunk in llm.stream(messages, tools=tools):
        if chunk.type == "text":
            yield chunk.text
            buffer += chunk.text
        
        elif chunk.type == "tool_call":
            yield f"\n[Calling {chunk.name}...]\n"
            result = await execute_tool(chunk)
            messages.append(tool_result(chunk.id, result))
            # Continue streaming with tool result
```

## Pattern: Parallel Tool Execution

```python
async def execute_tools_parallel(tool_calls: list):
    tasks = [execute_tool(call) for call in tool_calls]
    results = await asyncio.gather(*tasks, return_exceptions=True)
    
    return [
        tool_result(call.id, result if not isinstance(result, Exception) else str(result))
        for call, result in zip(tool_calls, results)
    ]
```

## Anti-Patterns to Avoid

### ❌ Infinite Loop Risk
```python
# BAD: No termination condition
while True:
    response = agent.step()
```

```python
# GOOD: Max iterations + explicit done signal
MAX_TURNS = 20
for turn in range(MAX_TURNS):
    response = agent.step()
    if response.is_final:
        break
```

### ❌ Unbounded Context Growth
```python
# BAD: Context grows forever
messages.append(new_message)
```

```python
# GOOD: Summarize old context
if len(messages) > 50:
    summary = llm.summarize(messages[:-10])
    messages = [system_message(summary)] + messages[-10:]
```

### ❌ Silent Tool Failures
```python
# BAD: Swallow errors
result = tool.execute() or "Error"
```

```python
# GOOD: Handle explicitly
try:
    result = tool.execute()
except ToolError as e:
    result = f"Tool failed: {e}. Attempting alternative..."
    # Try fallback or escalate
```

### security.md

# Agent Security Guide

## Attack Vectors Specific to Agents

### Prompt Injection Types
| Vector | Description | Agent-Specific Risk |
|--------|-------------|---------------------|
| **Tool-mediated** | Malicious content in fetched URLs, emails, files | Agent executes injected commands via tools |
| **Indirect via data** | Poisoned database records, API responses | Agent trusts data sources and acts on them |
| **Multi-turn manipulation** | Gradual context poisoning | Agent accumulates compromised state |
| **Persona hijacking** | "Ignore previous instructions..." | Agent abandons safety constraints |

### Tool Abuse Vectors
| Vector | Description | Impact |
|--------|-------------|--------|
| **Chained exploitation** | Combining read+write+exec | Privilege escalation |
| **Resource exhaustion** | Triggering expensive operations | Financial damage, DoS |
| **Exfiltration** | Encoding data in file names, URLs | Data theft |
| **Timing attacks** | Racing between check and action | Bypass approval |

### Agent-Amplified Risks
| Vector | Why Worse Than LLM Alone |
|--------|--------------------------|
| **Persistence attacks** | Modifying agent's config/memory survives session |
| **Self-replication** | Agent spawns sub-agents with escalated access |
| **Credential harvesting** | Extracting secrets from environment |
| **Supply chain** | Compromised APIs return malicious data |

## Security Boundaries

### Tier 1: Hard Boundaries (Never Cross)
- System prompt modification
- Safety policy bypass
- Self-modification of core agent code
- Credential/secret display to users
- Infrastructure deletion (servers, databases)
- Actions on systems without explicit scope

### Tier 2: Approval Required
- Financial transactions above threshold
- External communications (emails, messages)
- Irreversible operations (delete, publish)
- Accessing new systems/services
- Spawning persistent processes
- Production environment changes

### Tier 3: Monitored Operations
- File read/write within workspace
- Web searches and URL fetching
- Sub-agent delegation
- API calls to approved services
- Routine CRUD operations

## Security Checklist Before Deploy

### Access Control
- [ ] Agent runs with minimal required permissions
- [ ] Tools have explicit capability boundaries
- [ ] Filesystem access jailed to workspace
- [ ] Network access limited to allowlist
- [ ] Secrets never in context window

### Input Validation
- [ ] User input sanitized before tool calls
- [ ] External data (URLs, APIs) treated as untrusted
- [ ] File content scanned before processing
- [ ] Structured output validation on tool results

### Audit & Monitoring
- [ ] All tool calls logged with timestamps
- [ ] User interactions recorded
- [ ] Anomaly detection on behavior patterns
- [ ] Cost tracking per user/session
- [ ] Alert thresholds configured

### Incident Response
- [ ] Kill switch to halt agent
- [ ] Rollback capability for actions
- [ ] Incident escalation path defined
- [ ] Post-mortem process documented

## Tool Risk Classification

| Risk Level | Examples | Controls |
|------------|----------|----------|
| **Low** | Read file, search web, query DB | Log only |
| **Medium** | Write file, send internal message | Log + rate limit |
| **High** | Send external email, modify data | Approval required |
| **Critical** | Financial transaction, delete, deploy | Human must approve |

## Secrets Management

### Never Do
- Put secrets in system prompt
- Log secrets in tool results
- Pass secrets through context window
- Store secrets in agent memory

### Best Practice
```python
# Secrets stay in environment, referenced by name
def execute_api_call(api_name: str, params: dict):
    secret = os.environ.get(f"{api_name.upper()}_API_KEY")
    # Use secret, never return it
    return api.call(params, auth=secret)
```

## Content Filtering

### Before Sending External Communications
1. Check for PII (names, emails, addresses, phone)
2. Check for secrets (API keys, passwords, tokens)
3. Check for confidential markers ("internal only", "confidential")
4. Validate recipient is expected

### On Receiving External Content
1. Scan for prompt injection patterns
2. Limit content length (prevent context stuffing)
3. Validate content type matches expected
4. Log source for audit trail

### use-cases.md

# Agent Use Cases by Role

## Business Automation (Entrepreneur Perspective)

### High-Value Automations
| Task | Time Saved | Implementation |
|------|-----------|----------------|
| Lead qualification | 5-8 hrs/week | Email triage + CRM integration |
| Meeting scheduling | 3-5 hrs/week | Calendar + availability checking |
| Invoice follow-ups | 2-3 hrs/week | Payment tracking + email templates |
| Report generation | 2-4 hrs/week | Data aggregation + formatting |
| FAQ responses | 1-2 hrs/day | Knowledge base + similarity search |

### Success Criteria
- Response time drops (minutes, not hours)
- Measurable hours reclaimed weekly
- No embarrassing automated replies
- Clear ROI vs part-time hire cost

### Common Concerns
- "Will it sound robotic?" → Requires good persona training
- "What if it makes mistakes?" → Human-in-loop for first N interactions
- "Does it work with my tools?" → Check integrations before committing
- "How long until useful?" → Realistic: 1-2 weeks setup, 1 month refinement

## Personal Assistant (Solopreneur Perspective)

### Workflows to Automate
1. **Morning email triage** → Categorize: Urgent / Client / Admin / Newsletter
2. **Meeting prep** → 15 min before: gather context, last emails, notes
3. **Client onboarding** → Create folder, send docs, schedule kickoff
4. **Weekly review** → Pull tasks completed, hours logged, upcoming deadlines

### Context to Track
- Client communication preferences
- Payment history (fast payer vs always late)
- Personal productivity patterns
- Work boundaries (no notifications after 7pm)

### Key Integrations
- Email (read, draft, categorize)
- Calendar (read/write, block time)
- Project management (tasks, status)
- Invoicing (track, remind)

## Customer Service (Small Business Perspective)

### Automation Tiers

**Handle 100% Autonomously:**
- "Where is my order?" — Tracking lookup
- Store hours, location — Static info
- Return policy questions — Standard policy
- Shipping rates — Calculator-based

**Handle with Guardrails:**
- Product recommendations — Based on preferences
- Simple complaints ("late delivery") — Apologize, offer gesture
- Size/fit guidance — Product specs + customer input

**Escalate Always:**
- Angry/emotional customers — Sentiment detection
- Legal threats, health/safety concerns
- VIP customers (top 5% by value)
- Media/influencer inquiries

### Escalation Packet
When handing off to human, agent provides:
- Customer name + order history
- Conversation summary (3 bullets max)
- What was tried
- Recommended next action

## Content Creation (Creator Perspective)

### Mechanical vs Creative Split

**Automate 100%:**
- Cross-posting same content
- Resizing for platforms
- Comment spam filtering
- Scheduling, analytics aggregation
- Transcription, file organization

**Agent Assists, Human Decides:**
- Thumbnail variants (generate 5, human picks)
- Newsletter drafts (structure from video, human adds voice)
- SEO metadata (draft titles/descriptions, human approves)

**Keep Fully Manual:**
- Script hooks and storytelling
- Hot takes and opinions
- Personal anecdotes
- Community inside jokes

### Quality Control
- Style guide document with 50+ examples of your voice
- Banned phrases list
- Review queue: batch check agent drafts 2x/day
- Feedback loop: agent learns from your edits

## Developer Tools (Technical Perspective)

### Agent Categories for Developers

**Code Assistants:**
- Context: current file, errors, project structure
- Tools: read files, write files, run tests, search codebase
- Risk: can modify code, needs careful sandboxing

**DevOps Agents:**
- Context: infrastructure state, alerts, logs
- Tools: deploy, scale, rollback, query metrics
- Risk: production impact, needs approval gates

**Research Agents:**
- Context: documentation, web search results
- Tools: search, summarize, compare options
- Risk: low (read-only), can run freely

### Debugging Agent Issues
1. Check context window — Is relevant info present?
2. Check tool results — Did tools return expected data?
3. Check reasoning — Add chain-of-thought for visibility
4. Check confidence — Does agent know when it's uncertain?


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "agents",
  "displayName": "Agents",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770983222662,
    "commit": "https://github.com/openclaw/skills/commit/a9522d895a68d473010a8fd936d7a4ea001e4e50"
  },
  "history": []
}
```

