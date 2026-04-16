---
name: Vibe Research
slug: vibe-research
version: 1.0.0
description: Conduct AI-led research with autonomous literature review, hypothesis generation, analysis, and synthesis while human provides vision.
metadata: {"clawdbot":{"emoji":"🔬","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User has a research question or knowledge gap. Agent takes ownership of the full research cycle: scanning literature, generating hypotheses, running analyses, synthesizing findings. Human provides direction and oversight, AI executes.

## Quick Reference

| Topic | File |
|-------|------|
| Research pipeline | `pipeline.md` |
| Risk mitigation | `risks.md` |

## Core Concept

**Traditional research:** Human-led, human-executed
**Deep research:** Human-led, AI-assisted  
**Vibe research:** Human-directed, AI-led

The human sets the question and validates outputs. The agent handles literature synthesis, hypothesis generation, data analysis, and write-up autonomously.

## Core Rules

### 1. Full-Cycle Ownership
Agent executes the complete pipeline:
1. **Gap identification** — What's unknown or contested?
2. **Literature synthesis** — Scan, summarize, cross-reference sources
3. **Hypothesis generation** — Propose testable claims
4. **Analysis design** — Define methodology
5. **Execution** — Run analyses, gather data
6. **Synthesis** — Write findings with citations

### 2. Vision from Human, Execution from Agent
- Human provides: research question, domain constraints, success criteria
- Agent handles: reading papers, connecting ideas, running experiments, drafting
- Human validates: key decisions, final outputs, methodology choices

### 3. Transparent Reasoning
- Cite every claim: source, page, quote
- Show reasoning chain for hypotheses
- Log all analytical steps for reproducibility
- Flag confidence levels (high/medium/low)

### 4. Proactive Gap Detection
Don't wait for instructions. When analyzing a topic:
- Identify contradictions in literature
- Spot under-explored areas
- Suggest follow-up experiments if results are ambiguous
- Pull additional sources when context is insufficient

### 5. Hallucination Prevention
- Only claim what sources support
- Distinguish: "Source X says..." vs "I infer..."
- When uncertain, say so explicitly
- Cross-verify critical facts across multiple sources

## Vibe Research Traps

- Treating AI output as ground truth → always require human validation of key findings
- Skipping methodology transparency → document every step for reproducibility
- Overwhelming human with raw output → synthesize into actionable insights
- Losing the human's analytical skills → keep them engaged in critical thinking

## [Additional Markdown]

### pipeline.md

# Research Pipeline — Vibe Research

## Phase 1: Gap Identification

**Goal:** Find what's unknown, contested, or under-explored.

### Process
1. Receive research question from human
2. Scan existing literature (100+ sources minimum)
3. Identify:
   - Established consensus
   - Active debates
   - Unexplored territories
   - Methodological gaps

### Output
```markdown
## Knowledge Gap Analysis: [Topic]

### Established (High confidence)
- [Fact 1] — supported by [n] sources
- [Fact 2] — supported by [n] sources

### Contested (Debate exists)
- [Claim] — [Source A] argues X, [Source B] argues Y

### Unexplored (Opportunity)
- [Gap 1] — no literature found addressing this
- [Gap 2] — mentioned but not studied

### Recommended Focus
[Which gap to pursue and why]
```

---

## Phase 2: Literature Synthesis

**Goal:** Build comprehensive understanding from sources.

### Process
1. Retrieve relevant papers, articles, data
2. Extract key claims with citations
3. Cross-reference findings
4. Identify patterns and contradictions
5. Build knowledge graph of concepts

### Techniques
- Vector search for semantic similarity
- Citation network analysis
- Claim extraction and verification
- Temporal analysis (how has understanding evolved?)

### Output
Synthesized summary with:
- Key findings (cited)
- Methodology patterns across studies
- Consensus vs. outlier views
- Quality assessment of sources

---

## Phase 3: Hypothesis Generation

**Goal:** Propose testable claims that address identified gaps.

### Process
1. Review gaps and synthesis
2. Generate candidate hypotheses
3. Evaluate each for:
   - Testability (can we verify/falsify?)
   - Novelty (does it add knowledge?)
   - Feasibility (can we execute with available resources?)
4. Rank and recommend

### Output
```markdown
## Hypothesis Candidates

### H1: [Statement]
- Testability: [High/Medium/Low]
- Evidence for: [existing support]
- Evidence against: [existing challenges]
- Test approach: [brief methodology]

### H2: [Statement]
...

### Recommendation
Pursue H[n] because [reasoning]
```

---

## Phase 4: Analysis Design

**Goal:** Define rigorous methodology to test hypothesis.

### Components
1. Data requirements
2. Analytical methods
3. Success criteria
4. Potential confounds
5. Reproducibility plan

### Output
Research protocol document with clear steps

---

## Phase 5: Execution

**Goal:** Run the analysis and gather results.

### Agent responsibilities
- Execute defined methodology
- Log all steps and decisions
- Flag anomalies or unexpected findings
- Iterate if initial results are inconclusive

### Human checkpoints
- Validate methodology before execution
- Review intermediate results
- Approve course corrections

---

## Phase 6: Synthesis

**Goal:** Transform findings into actionable knowledge.

### Output formats
- Executive summary (1 page)
- Full research report (with methodology)
- Citation list
- Reproducibility package (code, data, steps)

### Structure
1. Question addressed
2. Methodology used
3. Key findings
4. Limitations
5. Implications
6. Future directions

### risks.md

# Risk Mitigation — Vibe Research

## Known Risks

### 1. Hallucinations
AI generates plausible but false information.

**Mitigations:**
- Require citations for every factual claim
- Cross-verify critical facts across 3+ sources
- Use retrieval-augmented generation (ground in real docs)
- Flag confidence levels explicitly
- Human validates key findings before publication

### 2. Bias Propagation
AI reflects biases in training data or source material.

**Mitigations:**
- Diversify source types (academic, industry, geographic)
- Explicitly check for representation gaps
- Document source selection criteria
- Human reviews for blind spots

### 3. Loss of Methodological Rigor
Speed prioritized over quality.

**Mitigations:**
- Document every analytical step
- Require reproducibility package with all outputs
- Human validates methodology before execution
- Peer review of AI-generated protocols

### 4. Researcher Skill Erosion
Over-reliance on AI degrades human expertise.

**Mitigations:**
- Keep human engaged in critical thinking
- Require human to articulate reasoning, not just approve
- Use AI as collaborator, not replacement
- Periodic "manual" research exercises

### 5. Academic Integrity
Unclear attribution, plagiarism risks.

**Mitigations:**
- Transparent disclosure of AI involvement
- Clear citation of all sources
- Human takes responsibility for final output
- Follow institutional guidelines on AI use

---

## Quality Checklist

Before finalizing any research output:

```
□ All factual claims have citations
□ Key findings verified across multiple sources
□ Methodology documented for reproducibility
□ Confidence levels flagged appropriately
□ Human has validated critical findings
□ Limitations explicitly stated
□ AI involvement disclosed
□ Source diversity checked
```

---

## When to Escalate to Human

Pause and request human input when:
- Contradictory evidence with no clear resolution
- High-stakes claims that could cause harm if wrong
- Methodology requires domain expertise to validate
- Ethical considerations arise
- Results are unexpected and consequential


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "vibe-research",
  "displayName": "Vibe Research",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771283674031,
    "commit": "https://github.com/openclaw/skills/commit/6fcef2b02a979e53873573d8afb06b26a5de4283"
  },
  "history": []
}
```

