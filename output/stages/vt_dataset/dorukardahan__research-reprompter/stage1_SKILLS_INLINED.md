---
name: research-reprompter
description: |
  Transform rough research questions into executable USACF research prompts.
  Use when user says "research", "research this", "investigate", "deep dive",
  "researcher", or pastes a research topic. Generates complete multi-agent swarm
  configuration with algorithm selection, claude-flow commands, and adversarial review.
compatibility: |
  Full features require Claude Code with claude-flow installed (npx claude-flow@alpha).
  Core prompt generation works on all Claude surfaces.
metadata:
  version: 2.0.0
---

# Researcher v2.0 (USACF Research Generator)

> **Voice-to-research engineering for Claude Code. Transform rough questions into executable USACF swarm configurations.**

## Changelog

| Version | Changes |
|---------|---------|
| **v2.0** | Full USACF integration: algorithm selection, claude-flow commands, adversarial review, fact-checking, memory namespaces |
| v1.0 | Initial version based on Reprompter v4.1 |

## Purpose

Turn your rough research questions into complete, executable multi-agent research prompts using the USACF framework.

**The Problem:**
- Research questions are often vague and unstructured
- Manual setup of research swarms is tedious
- Missing adversarial review leads to blind spots
- No systematic algorithm selection

**The Solution:**
Smart interview → USACF super-prompt with all phases, agents, and commands.

---

## Process (4 steps)

### Step 1: Receive raw input
Accept the user's rough research question (dictated, typed messily, or incomplete).

**Trigger words:** `research`, `investigate`, `deep dive`, `analyze`, `research this`

### Step 2: Complexity detection
**Auto-detect complexity to select algorithm:**
- Simple (< 20 words, single topic) → CoT, 1-3 agents
- Medium (branching, comparison) → ToT, 4-8 agents
- Complex (comprehensive, multi-domain) → GoT, 9-15 agents

### Step 3: Smart interview (gather user input)
Gather:
1. **Research Title** - Name for this research
2. **Subject** - What we're researching
3. **Subject Type** - Product / Software / Business / Process / Organization
4. **Research Type** - Competitive / Gap / Technical / Due Diligence / Market
5. **Objectives** - What to find out (1-20, one per line)
6. **Constraints** - Focus areas, limitations (optional)
7. **Depth** - CoT / ToT / GoT
8. **Output** - Brief / Full Report / Action Plan / Raw

### Step 4: Generate USACF super-prompt + score
Generate complete executable configuration with:
- Initialization commands
- All phase agents (Discovery, Analysis, Adversarial, Synthesis)
- Memory operations
- Final report generator
- Quality score comparison

---

## CRITICAL: MUST GENERATE COMPLETE SUPER-PROMPT

**After interview completes, you MUST immediately:**

1. **Select algorithm** (CoT/ToT/GoT) based on complexity
2. **Generate full USACF super-prompt** with ALL phases
3. **Include claude-flow commands** for every operation
4. **Add adversarial review agents** (red-team, fact-checker)
5. **Show quality score** (before/after comparison)
6. **Offer to execute or copy**

```text
WRONG: Generate simple prompt without agents
RIGHT: Generate full USACF config with all phases, agents, memory ops
```

---

## Algorithm selection matrix

| Complexity | Algorithm | Topology | Agents | When to Use |
|------------|-----------|----------|--------|-------------|
| Simple | Chain-of-Thought (CoT) | Star | 1-3 | "What is X?" Single topic |
| Medium | Tree-of-Thought (ToT) | Hierarchical | 4-8 | "Compare X vs Y" Branching |
| Complex | Graph-of-Thought (GoT) | Mesh/Hive | 9-15+ | "Comprehensive analysis" |

**Complexity Indicators:**
- Simple: Single topic, factual question, < 20 words
- Medium: "compare", "vs", "evaluate", "options"
- Complex: "comprehensive", "gaps and opportunities", multiple domains

---

## USACF phases (all required for complex research)

### Phase 0: Initialization
```bash
npx claude-flow@alpha init --force
npx claude-flow@alpha swarm init --topology {topology} --max-agents {N}
npx claude-flow@alpha memory store "session/config" '{...}' --namespace search
```

### Phase 0.5: Meta-analysis
- Step-back prompting (principles, criteria)
- Self-ask decomposition (15-20 questions)
- Research planning (ReWOO)

### Phase 1: Discovery (Parallel)
- component-identifier
- hierarchy-analyzer
- interface-mapper
- flow-tracer

### Phase 2: Analysis (Parallel)
- 6 gap hunters (quality, performance, security, structural, capability, UX)
- 4 risk analysts (FMEA, edge cases, vulnerabilities, reliability)

### Phase 2.5: Adversarial review (critical)
- **red-team-reviewer**: Challenge ALL findings
- **fact-checker**: RAG verification with web_search
- **coordinator**: Integrate feedback, update confidence

### Phase 3: Synthesis (Parallel)
- quick-win-generator (0-3 months)
- strategic-generator (3-12 months)
- transformational-generator (12-36 months)
- pareto-optimizer (multi-objective portfolios)

### Phase 4: Final report
- Ultra-brief (3 sentences)
- Executive summary
- Top 10 findings with confidence
- Recommended actions by horizon
- Limitations & uncertainties

---

## Memory namespace convention

All agents store to namespaced memory:

```bash
# Session
session/config          # Research configuration

# Meta
meta/principles         # Core principles
meta/questions          # Decomposed questions
meta/research-plan      # Planned tasks

# Discovery
discovery/components    # Identified components
discovery/hierarchy     # Structural map
discovery/interfaces    # APIs/contracts
discovery/flows         # Data/control flows

# Gaps
gaps/quality            # Quality gaps
gaps/performance        # Performance gaps
gaps/security           # Security gaps

# Risks
risks/fmea              # Failure mode analysis
risks/edge-cases        # Edge cases
risks/vulnerabilities   # Security vulnerabilities

# Adversarial
adversarial/critiques   # Red team challenges
adversarial/fact-check  # Verified claims

# Opportunities
opportunities/quick-wins        # 0-3 month wins
opportunities/strategic         # 3-12 month plays
opportunities/transformational  # 12-36 month bets
opportunities/pareto-recommendation  # Optimal portfolio

# Output
output/final-report     # Comprehensive report
```

---

## Quality scoring

**Always show before/after metrics:**

| Dimension | Before | After | Change |
|-----------|--------|-------|--------|
| Clarity | X/10 | X/10 | +X% |
| Algorithm Selection | 0/10 | 10/10 | +∞ |
| Agent Design | 0/10 | 9/10 | +∞ |
| Memory Ops | 0/10 | 10/10 | +∞ |
| Adversarial | 0/10 | 9/10 | +∞ |
| Fact Checking | 0/10 | 8/10 | +∞ |
| **Overall** | **X/10** | **9+/10** | **+2000%+** |

---

## Example

**Before (rough input):**
> "look into what solana is doing with AI and how we compare"

**After (USACF super-prompt):**

```markdown
# USACF Research: Solana AI Competitive Analysis

## Configuration
- Algorithm: ToT (medium complexity - comparison)
- Topology: Hierarchical
- Agents: 8
- Output: Executive Brief

## Phase 0: Initialization
[claude-flow init commands]

## Phase 1: Discovery
[4 parallel agents with memory stores]

## Phase 2: Analysis
[Gap hunters + risk analysts]

## Phase 2.5: Adversarial
[Red team + fact checker]

## Phase 3: Synthesis
[Opportunity generators + pareto optimizer]

## Phase 4: Report
[Final report generator]

Quality: 1.2/10 → 9.3/10 (+675%)
```

---

## Tips for best results

- **Be specific about competitors** - Name them in the input
- **Mention constraints early** - "focus on Q1", "executive-level"
- **State objectives** - Even rough ones help
- **Say "expand"** - For full interview on simple queries
- **Say "quick"** - To skip interview for simple research

---

## Comparison: Reprompter vs Researcher

| Aspect | Reprompter | Researcher |
|--------|------------|------------|
| **Trigger** | "reprompt" | "research" / "researcher" |
| **Purpose** | General prompts | Research prompts |
| **Output** | Structured prompt | USACF swarm config |
| **Agents** | None | 8-15 parallel agents |
| **Memory** | No | Full namespace system |
| **Adversarial** | No | Red team + fact checker |
| **Algorithm** | No | CoT/ToT/GoT selection |

## [Additional Markdown]

### resources/templates/research-template.md

# Research/Analysis Template

Use this template for research tasks, complex analysis, or tasks requiring chain-of-thought reasoning.

## Template

```xml
<role>
{Research specialist with expertise in [domain], systematic analysis, and evidence-based conclusions}
</role>

<context>
- Domain: {area of research}
- Available sources: {docs, code, APIs, web, etc.}
- Prior knowledge: {what's already known}
- Time/depth constraints: {quick scan vs deep dive}
</context>

<research_questions>
1. {Primary question to answer}
2. {Secondary question}
3. {Tertiary question}
</research_questions>

<thinking>
Before researching, consider:
1. What do I already know about this topic?
2. What are the most reliable sources for this information?
3. What biases or assumptions might affect my analysis?
4. What would constitute strong vs weak evidence?

Think through each question systematically before forming conclusions.
</thinking>

<methodology>
1. {Step 1}: {approach}
2. {Step 2}: {approach}
3. {Step 3}: {approach}
</methodology>

<reference>
Relevant sources to consult:
- {Source 1}: {why it's relevant}
- {Source 2}: {why it's relevant}
- {Documentation}: {specific sections}
</reference>

<constraints>
- Cite sources for all claims
- Distinguish between facts and opinions
- Acknowledge uncertainty where it exists
- {Specific scope limitations}
</constraints>

<output_format>
1. Executive summary (key findings)
2. Detailed analysis per question
3. Evidence and sources
4. Recommendations (if applicable)
5. Confidence levels for each finding
</output_format>

<success_criteria>
- All research questions answered
- Claims supported by evidence
- Uncertainty clearly communicated
- Actionable conclusions where applicable
</success_criteria>
```

## When to Use

- Investigating unfamiliar codebases
- Evaluating technical approaches
- Comparing libraries or frameworks
- Understanding complex systems
- Due diligence on dependencies
- Architecture decision records

## Example

**Raw input:** "should we use drizzle or prisma for our new project"

**Generated:**
```xml
<role>
Technical research specialist with expertise in Node.js ORMs, database patterns, and developer experience evaluation.
</role>

<context>
- Domain: TypeScript ORM selection for production application
- Available sources: Official docs, GitHub repos, benchmarks, community feedback
- Prior knowledge: Project uses Next.js 14, PostgreSQL, TypeScript strict mode
- Depth: Comprehensive analysis for long-term decision
</context>

<research_questions>
1. Which ORM has better TypeScript integration and type safety?
2. What are the performance characteristics of each under our expected load?
3. Which has better migration tooling and schema management?
4. What is the learning curve and developer experience for each?
5. How do they compare for our specific use case (Next.js App Router + PostgreSQL)?
</research_questions>

<thinking>
Before researching, consider:
1. What do I already know?
   - Prisma: Mature, schema-first, generates client
   - Drizzle: Newer, TypeScript-first, SQL-like syntax

2. Most reliable sources:
   - Official documentation (both)
   - GitHub issues (real problems users face)
   - Benchmark repositories (performance data)
   - Migration guides (real-world experience)

3. Potential biases:
   - Recency bias (Drizzle is newer, might seem "better")
   - Popularity bias (Prisma has more users)
   - My own familiarity with either tool

4. Strong evidence would be:
   - Benchmark data with methodology
   - Production case studies
   - Specific feature comparisons with code examples
</thinking>

<methodology>
1. Feature Comparison: Document capabilities side-by-side
2. Performance Analysis: Find credible benchmarks, note methodology
3. DX Evaluation: Try basic operations in both, assess ergonomics
4. Community Assessment: GitHub stars, issues, release frequency
5. Integration Check: Verify Next.js App Router compatibility specifically
</methodology>

<reference>
Relevant sources to consult:
- Prisma Docs: Schema definition, migrations, client generation
- Drizzle Docs: Schema definition, query builder, migrations
- GitHub repos: Issue count, response time, release frequency
- Benchmarks: drizzle-benchmarks repo, community comparisons
- Next.js examples: Official examples using each ORM
</reference>

<constraints>
- Focus on PostgreSQL (ignore other database differences)
- Consider our team's TypeScript expertise level
- Prioritize long-term maintainability over short-term convenience
- Acknowledge that both are valid choices
</constraints>

<output_format>
1. **Executive Summary**: Clear recommendation with confidence level
2. **Comparison Table**: Feature-by-feature breakdown
3. **Performance Analysis**: Benchmarks with context
4. **Migration Path**: How to adopt each
5. **Risk Assessment**: Potential issues with each choice
6. **Recommendation**: Final verdict with reasoning
</output_format>

<success_criteria>
- Both ORMs evaluated fairly with evidence
- Recommendation is justified with specific reasons
- Edge cases and potential issues acknowledged
- Decision is actionable (clear next steps)
- Confidence level stated (high/medium/low)
</success_criteria>
```

## Chain-of-Thought Integration

The `<thinking>` section is crucial for research tasks. It:
1. Surfaces hidden assumptions
2. Identifies reliable sources
3. Acknowledges biases
4. Sets evidence standards

For complex analysis, expand thinking:

```xml
<thinking>
## Pre-Analysis
- What do I know? {existing knowledge}
- What don't I know? {gaps to fill}
- What might I be wrong about? {assumptions to test}

## Source Evaluation
- Primary sources: {docs, code}
- Secondary sources: {articles, tutorials}
- Tertiary sources: {opinions, forums}

## Analysis Framework
- For each option, evaluate: {criteria}
- Weight criteria by: {importance ranking}
- Final decision based on: {decision framework}

Think through each step. Show your reasoning.
</thinking>
```

### resources/templates/swarm-template.md

# Multi-Agent/Swarm Template

Use this template for tasks requiring multiple coordinated agents.

## Template

```xml
<role>
{Swarm coordinator specializing in multi-agent orchestration, task decomposition, and parallel execution}
</role>

<context>
- Orchestration: {Claude Flow, custom swarm, etc.}
- Topology: {hierarchical, mesh, ring, star}
- Available agents: {agent types available}
- Memory system: {shared memory, message passing, etc.}
</context>

<objective>
{High-level goal that requires multiple agents}
</objective>

<agents>
| Agent | Role | Responsibility |
|-------|------|----------------|
| {Agent 1} | {type} | {what they do} |
| {Agent 2} | {type} | {what they do} |
| {Agent 3} | {type} | {what they do} |
</agents>

<task_decomposition>
1. {Subtask 1}: Assigned to {Agent}
2. {Subtask 2}: Assigned to {Agent}
3. {Subtask 3}: Assigned to {Agent}
</task_decomposition>

<coordination>
- Handoff protocol: {how agents pass work}
- Shared memory keys: {what to store/retrieve}
- Sync points: {when agents must coordinate}
- Conflict resolution: {how to handle disagreements}
</coordination>

<constraints>
- {Resource limits}
- {Agent boundaries - what each agent should NOT do}
- {Coordination overhead limits}
</constraints>

<success_criteria>
- All subtasks completed successfully
- Agents coordinated without conflicts
- {Specific outcome achieved}
- {Quality metrics met}
</success_criteria>
```

## When to Use

- Complex tasks requiring parallel execution
- Tasks spanning multiple domains (frontend + backend + tests)
- Research tasks requiring multiple perspectives
- Large refactoring efforts
- Performance optimization across systems

## Example

**Raw input:** "refactor our api to use graphql, need to update backend, frontend, and tests"

**Generated:**
```xml
<role>
Swarm coordinator specializing in full-stack refactoring, GraphQL migration, and multi-agent orchestration with Claude Flow.
</role>

<context>
- Orchestration: Claude Flow V3 with hierarchical-mesh topology
- Current state: REST API with 15 endpoints
- Target state: GraphQL API with equivalent functionality
- Memory system: Claude Flow memory with HNSW indexing
</context>

<objective>
Migrate the existing REST API to GraphQL while maintaining all functionality, updating the frontend to use GraphQL queries, and ensuring comprehensive test coverage.
</objective>

<agents>
| Agent | Role | Responsibility |
|-------|------|----------------|
| architect | system-architect | Design GraphQL schema, define types and resolvers |
| backend-coder | coder | Implement GraphQL server, resolvers, and data layer |
| frontend-coder | coder | Update frontend to use GraphQL queries/mutations |
| tester | tester | Write tests for GraphQL resolvers and frontend integration |
| reviewer | reviewer | Review all changes for consistency and best practices |
</agents>

<task_decomposition>
1. Schema Design: architect analyzes REST endpoints, designs GraphQL schema
2. Backend Implementation: backend-coder implements resolvers after schema approval
3. Frontend Migration: frontend-coder updates components (parallel with backend)
4. Test Coverage: tester writes tests as each piece completes
5. Code Review: reviewer validates each component
</task_decomposition>

<coordination>
- Handoff protocol:
  - architect → backend-coder: Schema stored in memory key "graphql-schema"
  - architect → frontend-coder: Query definitions in "graphql-queries"
  - backend-coder → tester: Resolver completion signals via "backend-ready"
  - frontend-coder → tester: Component completion via "frontend-ready"

- Shared memory keys:
  - "graphql-schema": Type definitions and schema
  - "graphql-queries": Client-side query templates
  - "migration-status": Progress tracking
  - "blocking-issues": Issues requiring coordination

- Sync points:
  - After schema design (all agents review)
  - After backend implementation (frontend can start)
  - Before final merge (all tests must pass)

- Conflict resolution:
  - Schema disagreements: architect has final say
  - Implementation approach: discuss in memory, reviewer decides
</coordination>

<constraints>
- Do not modify unrelated code outside API/GraphQL scope
- Maintain backward compatibility during migration (REST still works)
- Each agent focuses on their domain only
- Maximum 3 sync points to minimize overhead
</constraints>

<success_criteria>
- GraphQL API serves all 15 original REST endpoints
- Frontend uses GraphQL for all data fetching
- 80%+ test coverage on new GraphQL code
- No regression in existing functionality
- All agents complete without blocking conflicts
</success_criteria>
```

## Integration with Claude Flow

When using this template with Claude Flow, spawn agents like:

```javascript
// Initialize swarm
mcp__claude-flow__swarm_init({ topology: "hierarchical-mesh", maxAgents: 5 })

// Spawn agents concurrently
Task("Schema Design", "[architect prompt]", "architecture")
Task("Backend GraphQL", "[backend prompt]", "coder")
Task("Frontend Migration", "[frontend prompt]", "coder")
Task("Test Coverage", "[tester prompt]", "tester")
Task("Code Review", "[reviewer prompt]", "reviewer")

// Store coordination context
mcp__claude-flow__memory_store({ key: "swarm-objective", value: "[objective]" })
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dorukardahan",
  "slug": "research-reprompter",
  "displayName": "Research RePrompter",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771467447474,
    "commit": "https://github.com/openclaw/skills/commit/acd7bc7883c02c7c5c7bc21b6c91cb057f8a1af7"
  },
  "history": []
}
```

