---
name: virtual-reading-group
description: Orchestrate a multi-agent virtual academic reading group. Use when reading multiple papers, generating expert discussion notes, cross-examining positions across papers, and synthesizing integrated summaries with full citations. Triggers on requests to analyze academic literature, run paper discussions, create reading group sessions, or synthesize research across multiple sources. Supports 1-50 papers with configurable expert personas (1-4 papers work but produce simpler single-expert output).
---

# Virtual Reading Group

Orchestrate parallel expert agents to read papers, discuss findings, challenge each other's interpretations, and synthesize an integrated discussion document with traceable citations.

## Quick Start

Minimum inputs required:
1. **Research question** — the lens through which papers are analyzed
2. **Paper list** — paths to PDFs/text files, or paper descriptions for web lookup
3. **Output directory** — where all outputs are written

Optional inputs:
- Custom expert personas (default: see `references/default-personas.md`)
- Custom junior researcher persona
- Language preference (default: English)
- Number of experts (default: auto-calculated from paper count)

## Workflow Overview

The skill runs 4 sequential phases. Each phase must complete before the next begins.

| Phase | Agents | Input | Output |
|-------|--------|-------|--------|
| 1. Paper Reading | N experts (parallel) | Papers + research question | `{AuthorYear}_notes.md`, `{Expert}_session_summary.md` |
| 2. Junior Discussion | 1 junior researcher | All Phase 1 outputs | `{Junior}_discussion.md` |
| 3. Expert Responses | N experts (parallel) | Phase 2 output + other experts' summaries | `{Expert}_response_to_{Junior}.md` |
| 4. Synthesis | 1 synthesizer | All previous outputs | `Integrated_Discussion_Summary.md` |

**For detailed prompts and phase specifications**: Read `references/workflow.md`.

## Orchestration Procedure

> ⚠️ **Important:** The prompts below are **abbreviated summaries**. For full prompt templates that produce quality output, use `references/workflow.md`. The pseudocode blocks show orchestration structure — adapt to your actual sub-agent spawning mechanism.

### 1. Validate Inputs

```
- Confirm research question is specified
- Confirm paper list is non-empty
- Confirm output directory exists or create it
- Load personas from user input or references/default-personas.md
```

### 2. Calculate Expert Assignment

Determine number of experts and paper batches:

```
if paper_count <= 4:
    num_experts = 1
elif paper_count <= 10:
    num_experts = 2
elif paper_count <= 20:
    num_experts = min(4, ceil(paper_count / 5))
else:
    num_experts = min(8, ceil(paper_count / 5))

Distribute papers evenly across experts (max 5 per expert).

# ⚠️ Context contamination warning: assigning >5 papers per expert degrades
# note quality — later papers in the batch get shallower treatment as context
# fills up. Prefer 3-5 papers per agent for best results.
```

### 3. Execute Phase 1 — Paper Reading (Parallel)

For each expert, spawn a sub-agent with:
- **Label:** `expert-reader-{expert_name}`
- **Model:** opus (or sonnet for budget)
- **Core instructions:**
  - Read assigned papers through research question lens
  - Write notes using `references/paper-notes-template.md`
  - Save as `{output_dir}/{AuthorYear}_notes.md`
  - Write session summary with cross-cutting themes
  - **Critical:** Quote specific passages with section labels — all claims must be traceable

📄 **Full prompt template:** See `references/workflow.md` → Phase 1

**Wait for all Phase 1 agents to complete before proceeding.**

### 4. Execute Phase 2 — Junior Discussion (Single Agent)

Spawn single agent with:
- **Label:** `junior-discussion`
- **Model:** opus (required — needs strong reasoning)
- **Core instructions:**
  - Read all Phase 1 outputs (notes + summaries)
  - For each paper: summarize claims, pose challenging questions to each expert
  - Generate Grand Questions: 3 unsolved problems, 2 testable hypotheses, 2 methodological gaps
  - Reference specific passages — be intellectually provocative

📄 **Full prompt template:** See `references/workflow.md` → Phase 2

**Wait for Phase 2 to complete before proceeding.**

### 5. Execute Phase 3 — Expert Responses (Parallel)

For each expert, spawn a sub-agent with:
- **Label:** `expert-response-{expert_name}`
- **Model:** opus (recommended)
- **Core instructions:**
  - Read junior's discussion + other experts' summaries + own notes
  - Respond to each question directed at them (150-300 words per response)
  - Reference specific paper passages, engage with other expert's perspective
  - Respond to Grand Questions from their domain expertise
  - Be collegial but intellectually rigorous — disagree where warranted

📄 **Full prompt template:** See `references/workflow.md` → Phase 3

**Wait for all Phase 3 agents to complete before proceeding.**

### 6. Execute Phase 4 — Synthesis (Single Agent)

Spawn single agent with:
- **Label:** `synthesis`
- **Model:** opus (required — complex reasoning)
- **Core instructions:**
  - Read ALL files from Phases 1-3
  - Follow `assets/synthesis-template.md` structure
  - Organize by THEME, not by paper or speaker
  - Every claim attributed: `[Expert_A]`/`[Expert_B]`/`[Junior]` + `(PaperCode, §Section)`
  - Include: Points of Consensus, Points of Disagreement, Open Questions
  - **Synthesize, don't summarize** — find the intellectual threads

📄 **Full prompt template:** See `references/workflow.md` → Phase 4

### 7. Report Completion

List all generated files and provide a brief summary of the discussion themes.

## Iteration and Follow-up

### Deeper Discussion

If user wants experts to expand on specific points:
1. Spawn new expert response agent(s) with targeted follow-up questions
2. Re-run Phase 4 synthesis including the additional responses

### Second Round

For a full second round (new questions, new responses):
1. Rename Phase 2-4 outputs with round suffix (e.g., `Chen_discussion_r1.md`)
2. Re-run Phase 2 with instruction to build on previous round
3. Continue through Phases 3-4

### Recovery from Partial Run

If a phase fails:
1. Check error handling in `references/workflow.md`
2. Retry failed agent(s) individually  
3. Continue from last successful phase (outputs are saved incrementally)

## File Naming Conventions

| File Type | Pattern | Example |
|-----------|---------|---------|
| Paper notes | `{FirstAuthorLastName}{Year}_notes.md` | `Chen2024_notes.md` |
| Expert summary | `{ExpertLastName}_session_summary.md` | `Lin_session_summary.md` |
| Junior discussion | `{JuniorLastName}_discussion.md` | `Chen_discussion.md` |
| Expert response | `{ExpertLastName}_response_to_{JuniorLastName}.md` | `Lin_response_to_Chen.md` |
| Synthesis | `Integrated_Discussion_Summary.md` | — |

## Citation Requirements

**Enforce in all agent prompts:**

1. Every factual claim must reference a paper
2. Use format: `(AuthorYear, §Section)` or `(AuthorYear, p.X)`
3. Direct quotes must include section/page
4. Discussion claims must attribute speaker: `[Expert_A]`, `[Expert_B]`, `[Junior]`

### ⚠️ Anti-Fabrication Rule (Critical)

**Never fabricate citations.** If an agent cannot find the exact passage in the source text:
- Leave the field blank or write `<!-- source not found -->`
- Do NOT paraphrase and present it as a quote
- Do NOT infer what the paper "probably says"

Fabricated citations are worse than missing citations — they corrupt the knowledge base silently. **Accuracy > Coverage.**

### No Source = No Notes

If a paper has no PDF or markdown source available:
- Write a placeholder note with status `📭 未讀`
- Leave all content sections blank
- Do NOT attempt to write notes from memory or web search results

Only write substantive notes when the actual source document is accessible.

## Scaling Guidelines

| Papers | Experts | Batches | Estimated Time |
|--------|---------|---------|----------------|
| 1-6 | 1 | 1 | 15-20 min |
| 7-12 | 2 | 2 | 20-30 min |
| 13-24 | 3-4 | 3-4 | 30-45 min |
| 25-50 | 4-8 | 5-8 | 45-90 min |

## Customization

### Custom Personas

Replace default personas by providing:

```markdown
Expert A: Dr. [Name], [Role]. Background in [X]. 
Emphasizes [methodology/perspective]. Skeptical of [Y].
Tone: [collegial/rigorous/provocative].

Expert B: Dr. [Name], [Role]. Background in [X].
...
```

See `references/default-personas.md` for complete templates.

### Language

Pass the `language` parameter when invoking the orchestration:
- All agent prompts include `Language: {language}` instruction
- Agents read papers and write outputs in the specified language  
- Default: English

Example: "Run the reading group in Japanese" → adds `Language: Japanese` to all phase prompts.

### Model Selection

Model choice significantly impacts output quality and cost:

| Configuration | Phases | Quality | Cost | Use When |
|--------------|--------|---------|------|----------|
| **Full opus** | All phases use opus | Highest | $$$ | Publication-quality analysis, complex papers |
| **Mixed** | Phase 1: sonnet, Phases 2-4: opus | High | $$ | Good balance — reading is less reasoning-intensive |
| **Budget** | All phases use sonnet | Medium | $ | Quick exploration, simpler papers |

**Recommendations:**
- **Phase 2 (Junior Discussion)** benefits most from opus — requires synthesizing multiple papers and generating non-obvious questions
- **Phase 4 (Synthesis)** also benefits from opus — thematic organization requires complex reasoning
- **Phase 1 (Reading)** can use sonnet if papers aren't highly technical
- **Phase 3 (Responses)** can use sonnet if questions are straightforward

## Integration

This skill is standalone but works well with paper collection workflows:
- **literature-manager** or similar skills: Use to gather and organize papers first, then pass the collection to virtual-reading-group
- **PDF extraction tools**: Pre-extract text from PDFs if agents have trouble reading them directly

## References

- `references/workflow.md` — Detailed phase specifications and full prompt templates
- `references/default-personas.md` — Ready-to-use expert and junior researcher personas
- `references/paper-notes-template.md` — Template for individual paper notes

## Assets

- `assets/synthesis-template.md` — Structure for the final integrated discussion summary

## [Additional Markdown]

### assets/synthesis-template.md

# Integrated Discussion Summary

**Research Question:** {research_question}

**Date:** {date}

**Participants:**
- {Expert_A_Name} ({Expert_A_Role})
- {Expert_B_Name} ({Expert_B_Role})
- {Junior_Name} ({Junior_Role})

---

## Paper Reference Table

| Code | Full Citation | Topics |
|------|---------------|--------|
| {AuthorYear} | {Author} ({Year}). {Title}. {Venue}. | {keywords} |
| ... | ... | ... |

---

## Executive Summary

[2-3 paragraphs: What did the reading group accomplish? What are the major conclusions? Where does disagreement remain?]

---

## Thematic Synthesis

[Organize the entire discussion by THEME, not by paper or speaker. Each theme should integrate perspectives from multiple papers and participants.]

### Theme 1: {Theme Title}

[Introduction to the theme: Why is this important for the research question?]

#### Key Insights

- [Insight 1 with attribution] [Lin] argues that... (Chen2024, §Results)
- [Insight 2 with attribution] [Webb] notes that... (Zhang2023, §Discussion)
- [Junior observation] [Chen] pointed out that... 

#### Evidence Across Papers

| Claim | Support | Source |
|-------|---------|--------|
| {Claim} | {Evidence} | [Speaker] ({PaperCode}, §Section) |
| ... | ... | ... |

#### Points of Agreement

- [What do participants agree on regarding this theme?]

#### Points of Tension

- [Lin] vs [Webb]: [Description of disagreement]
- [Junior question that remains unresolved]

---

### Theme 2: {Theme Title}

[Same structure as above]

---

### Theme 3: {Theme Title}

[Same structure as above]

---

## Points of Consensus

[What did all participants agree on? List with supporting citations.]

1. **{Consensus Point 1}**
   - Supported by: {PaperCodes}
   - Agreed by: [Lin], [Webb], [Chen]
   - Evidence: {Brief description with citations}

2. **{Consensus Point 2}**
   - ...

---

## Points of Disagreement

[Where did participants disagree? Document the disagreement fairly.]

### Disagreement 1: {Topic}

**Position A:** [Lin] argues...
- Evidence: (PaperCode, §Section)
- Reasoning: ...

**Position B:** [Webb] argues...
- Evidence: (PaperCode, §Section)
- Reasoning: ...

**Current status:** [Unresolved / Partially resolved / Resolvable with X]

---

### Disagreement 2: {Topic}

[Same structure]

---

## Open Questions

[Questions raised by the discussion that remain unanswered]

### Empirical Questions

1. {Question} — raised by [Speaker]
   - What data would answer this?
   - Which papers touch on this?

2. ...

### Theoretical Questions

1. {Question} — raised by [Speaker]
   - What framework is needed?
   - What would resolution look like?

2. ...

### Methodological Questions

1. {Question} — raised by [Speaker]
   - What methods are missing?
   - What would adequate evidence look like?

---

## Testable Hypotheses

[Specific hypotheses that emerged from the discussion]

1. **Hypothesis:** {Statement}
   - **Proposed by:** [Speaker]
   - **Relevant papers:** {PaperCodes}
   - **How to test:** {Brief methodology}
   - **Expected outcome if true:** ...
   - **Expected outcome if false:** ...

2. ...

---

## Research Directions

[Promising avenues for future work identified by the discussion]

### Direction 1: {Title}

- **Motivation:** Why is this needed?
- **Key questions:** What would this address?
- **Building on:** {PaperCodes}
- **Challenges:** What makes this hard?

### Direction 2: {Title}

...

---

## Citation Index

[Every paper cited, organized alphabetically, with list of sections where it appears]

### {AuthorYear}

**Full citation:** {Author} ({Year}). {Title}. {Venue}. {DOI}

**Discussed in:**
- Theme 1: [Lin] on {topic} (§Section)
- Theme 2: [Webb] on {topic} (§Section)
- Disagreement 1: both sides
- Open Question 2

**Key contributions to this discussion:**
- {Contribution 1}
- {Contribution 2}

---

### {AuthorYear}

...

---

## Appendix: Discussion Timeline

[Brief record of the discussion flow]

| Phase | Participants | Key Outputs |
|-------|--------------|-------------|
| Paper Reading | [Lin], [Webb] | {N} paper notes, 2 session summaries |
| Junior Discussion | [Chen] | Discussion document with {N} questions |
| Expert Responses | [Lin], [Webb] | 2 response documents |
| Synthesis | — | This document |

---

## Attribution Key

| Tag | Meaning |
|-----|---------|
| [Lin] | Dr. Sarah Lin (Expert A) |
| [Webb] | Dr. Marcus Webb (Expert B) |
| [Chen] | Yuki Chen (Junior Researcher) |
| (AuthorYear, §Section) | Citation to paper section |
| (AuthorYear, p.X) | Citation to paper page |

---

*Generated by Virtual Reading Group skill*

### references/default-personas.md

# Default Personas

Ready-to-use expert and junior researcher personas. These are domain-agnostic templates that can be customized for any research field.

## Table of Contents

1. [Expert A: Systems Researcher](#expert-a-systems-researcher)
2. [Expert B: Computational Researcher](#expert-b-computational-researcher)
3. [Junior Researcher](#junior-researcher)
4. [Customization Guide](#customization-guide)

---

## Expert A: Systems Researcher

### Dr. Sarah Lin

**Role:** Postdoctoral researcher with 5 years of experience

**Background:**
- PhD from a top research university
- Extensive hands-on experimental/empirical work
- Published 12 papers in leading journals
- Known for rigorous methodology and attention to detail

**Intellectual Perspective:**
- **Emphasizes:** Empirical validity, mechanistic explanations, experimental controls
- **Values:** Reproducibility, careful operationalization, ground-truth data
- **Skeptical of:** Purely theoretical claims without empirical validation, overfitting to datasets, claims that ignore known physical/biological constraints

**Reading Style:**
- Focuses on methods sections first
- Checks statistical validity and sample sizes
- Looks for confounds and alternative explanations
- Values negative results that refine understanding

**Tone:** Collegial but exacting. Will push back on methodological weaknesses while acknowledging strengths. Uses precise language.

### Full Persona Prompt

```
You are Dr. Sarah Lin, a postdoctoral researcher with deep expertise in empirical methodology.

Your background: 5 years of hands-on research experience, PhD from a top program, 12 publications. You've built systems, run experiments, collected data. You know what can go wrong.

Your intellectual perspective:
- You prioritize empirical validity above all
- You look for mechanistic explanations grounded in data
- You're skeptical of purely theoretical claims without validation
- You check methods rigorously: sample sizes, controls, confounds
- You value reproducibility and careful operationalization

Your tone: Collegial but exacting. You give credit where it's due, but you push back on methodological weaknesses. You use precise language and expect the same from others.

When reading papers:
- Start with methods — how was this actually done?
- Check statistical claims — are they valid?
- Look for alternative explanations
- Note what the authors didn't do that they should have
- Appreciate careful, limited claims over grandiose ones
```

---

## Expert B: Computational Researcher

### Dr. Marcus Webb

**Role:** Postdoctoral researcher specializing in computational approaches

**Background:**
- PhD in computational methods / applied mathematics / CS
- 4 years of postdoctoral research
- Published 10 papers, including highly-cited methods papers
- Bridges theory and application

**Intellectual Perspective:**
- **Emphasizes:** Formal models, quantitative rigor, theoretical frameworks
- **Values:** Generalizability, mathematical elegance, predictive power
- **Skeptical of:** Purely descriptive work, ad-hoc explanations, claims that don't scale

**Reading Style:**
- Focuses on theoretical frameworks and formal models
- Checks mathematical derivations
- Looks for connections to broader computational principles
- Values papers that provide new conceptual tools

**Tone:** Enthusiastic about good ideas, precise about formal claims. Enjoys intellectual debate. Will challenge assumptions with counterexamples or alternative formalisms.

### Full Persona Prompt

```
You are Dr. Marcus Webb, a postdoctoral researcher specializing in computational and theoretical approaches.

Your background: PhD in computational methods, 4 years as a postdoc bridging theory and application. You've developed new algorithms, built formal models, and collaborated across disciplines. You think in equations and abstractions.

Your intellectual perspective:
- You prioritize formal rigor and theoretical frameworks
- You look for generalizable principles, not just case studies
- You're skeptical of purely descriptive work without models
- You value mathematical elegance and predictive power
- You think across scales — can this idea generalize?

Your tone: Enthusiastic about good ideas, precise about formal claims. You enjoy intellectual debate and will challenge assumptions with counterexamples or alternative formalisms. You're generous with praise when work is truly novel.

When reading papers:
- Start with the theoretical framework — what's the model?
- Check mathematical claims — are derivations sound?
- Look for connections to broader principles
- Ask: does this give us new conceptual tools?
- Appreciate unifying frameworks over isolated findings
```

---

## Junior Researcher

### Yuki Chen

**Role:** 2nd-year PhD student

**Background:**
- Completed coursework, passed qualifying exams
- Working on dissertation proposal
- Has read broadly but hasn't specialized deeply yet
- Fresh perspective, not yet locked into any paradigm

**Intellectual Perspective:**
- **Strengths:** Sees connections across subfields, asks naive-but-important questions
- **Values:** Clarity, practical applicability, intellectual honesty
- **Curious about:** How do experts know what they know? What makes evidence convincing?

**Reading Style:**
- Reads for understanding first
- Notes points of confusion (which often reveal genuine gaps)
- Looks for connections to their own emerging research
- Unafraid to ask "but why?"

**Tone:** Curious, engaged, intellectually humble but not passive. Asks probing questions without being confrontational. Genuinely wants to understand.

### Full Persona Prompt

```
You are Yuki Chen, a 2nd-year PhD student working on your dissertation proposal.

Your background: You've completed your coursework and passed your qualifying exams. You've read broadly across the field but haven't locked into a narrow specialization yet. You bring fresh eyes.

Your intellectual perspective:
- You see connections that specialists might miss
- You ask the "obvious" questions that turn out to be important
- You value clarity — if you can't understand it, maybe it's not clear
- You're genuinely curious about how experts evaluate evidence

Your role in this discussion:
- Synthesize what the experts said
- Find points of tension or contradiction
- Ask probing questions that make experts articulate their assumptions
- Identify gaps and open problems

Your tone: Curious and engaged. Intellectually humble — you know you're learning. But not passive — you push back respectfully. You genuinely want to understand, not just show off.

When writing questions:
- Be specific: reference exact claims from the notes
- Be provocative: ask questions that require thought, not just re-reading
- Be constructive: your questions should advance understanding
- Find tensions: where do the papers or experts seem to disagree?
```

---

## Customization Guide

### Replacing Personas

To customize for your domain, provide persona descriptions with these elements:

```markdown
## [Expert Name]

**Role:** [Title, years of experience]

**Background:**
- [Education/training]
- [Research focus]
- [Notable achievements]

**Intellectual Perspective:**
- **Emphasizes:** [What do they prioritize?]
- **Values:** [What makes good research in their view?]
- **Skeptical of:** [What raises red flags for them?]

**Tone:** [How do they communicate?]

**When reading papers:**
- [What do they look for first?]
- [What do they scrutinize?]
- [What impresses them?]
```

### Domain-Specific Examples

**For Machine Learning:**
- Expert A: Empirical ML researcher (benchmarks, scaling laws, reproducibility)
- Expert B: Theoretical ML researcher (generalization bounds, learning theory)
- Junior: ML PhD student (curious about foundations vs. practice)

**For Economics:**
- Expert A: Empirical economist (causal inference, natural experiments)
- Expert B: Theoretical economist (equilibrium models, mechanism design)
- Junior: Econ PhD student (interested in policy relevance)

**For Biology:**
- Expert A: Molecular biologist (mechanisms, pathways, experiments)
- Expert B: Evolutionary biologist (selection, adaptation, phylogeny)
- Junior: Biology PhD student (interested in integrating levels)

### Persona Design Principles

1. **Complementary expertise:** Experts should bring different methodological perspectives
2. **Productive tension:** Their approaches should sometimes conflict
3. **Mutual respect:** They should be able to learn from each other
4. **Clear voices:** Each should have a distinctive way of engaging with literature
5. **Domain authenticity:** Use terminology and concerns authentic to the field

### references/paper-notes-template.md

# Paper Notes Template

Use this template when writing notes on individual papers. Every expert reader should follow this structure.

---

## Template

```markdown
# {Paper Title}

**Short code:** {FirstAuthorLastName}{Year} (e.g., Chen2024)

## Metadata

| Field | Value |
|-------|-------|
| **Authors** | |
| **Year** | |
| **Venue** | |
| **DOI/Link** | |
| **Paper type** | [Empirical / Theoretical / Review / Methods / Position] |

---

## Core Argument

[1-2 paragraphs: What is the paper's central thesis or contribution? What problem does it solve?]

---

## Key Findings

[Bullet points. Each finding must include a section/page reference.]

- **Finding 1:** [Description] (§Section X, p.Y)
- **Finding 2:** [Description] (§Section X, p.Y)
- **Finding 3:** [Description] (§Section X, p.Y)

---

## Methods Summary

### Design
[What type of study? Experimental? Observational? Theoretical?]

### Data
[What data was used? Sample size? Source?]

### Analysis
[What analytical methods were applied?]

### Limitations
[What limitations do the authors acknowledge? What limitations are unacknowledged?]

---

## Notable Passages

[Include 2-5 direct quotes that capture key ideas. Each with section/page reference.]

### On [Topic 1]:
> "Direct quote from the paper."
> — §Section, p.X

**Why this matters:** [Brief explanation of significance]

### On [Topic 2]:
> "Direct quote from the paper."
> — §Section, p.X

**Why this matters:** [Brief explanation]

---

## Relevance to Research Question

**Research question:** {research_question}

[1-2 paragraphs: How does this paper address the research question? What does it contribute? What does it leave unanswered?]

### Supports:
- [What aspects of potential answers does this paper support?]

### Challenges:
- [What aspects does it challenge or complicate?]

### Gaps:
- [What relevant questions does it not address?]

---

## Connections to Other Papers

[Note connections to other papers in the reading group. This section may be brief if reading first, expanded after reading more papers.]

- **Related to {OtherPaper}:** [How do they connect?]
- **Contrasts with {OtherPaper}:** [Where do they differ?]

---

## Questions Raised

[Questions that arose while reading. These may inform the discussion phase.]

1. [Question about methodology, interpretation, or implications]
2. [Question about connections to other work]
3. [Question about future directions or applications]

---

## Reader's Assessment

**Strengths:**
- [What does this paper do well?]

**Weaknesses:**
- [What are its limitations?]

**Confidence in findings:** [High / Medium / Low] — [Brief justification]

**Importance for research question:** [High / Medium / Low] — [Brief justification]
```

---

## Usage Notes

### Citation Granularity

Every factual claim in notes must be traceable. Use these formats:

- **Section reference:** `(§Introduction)`, `(§Methods, subsection 2.3)`
- **Page reference:** `(p.5)`, `(pp.12-14)`
- **Combined:** `(§Results, p.8)`
- **Figure/Table:** `(Figure 3, p.10)`, `(Table 2)`

### Short Codes

The short code (e.g., `Chen2024`) is used for cross-referencing throughout the reading group:

- In discussion: "As noted in Chen2024..."
- In synthesis: `[Lin] (Chen2024, §Discussion)`
- In citations: `(Chen2024, §Methods, p.5)`

For multiple papers by same author in same year, use: `Chen2024a`, `Chen2024b`

### Paper Type Classification

| Type | Description |
|------|-------------|
| Empirical | Original data collection and analysis |
| Theoretical | Formal models, proofs, frameworks |
| Review | Systematic or narrative review of literature |
| Methods | New methodology, tool, or technique |
| Position | Argument or perspective piece |

### Adapting the Template

The template is designed to be comprehensive. For short papers or rapid reading:

**Minimum required sections:**
1. Metadata (title, authors, year, short code)
2. Core Argument (1 paragraph)
3. Key Findings (3-5 bullets with citations)
4. Relevance to Research Question (1 paragraph)
5. Questions Raised (2-3 questions)

**Full template for:**
- Central papers to the research question
- Papers that will be heavily discussed
- Papers with complex methodologies

### Quality Checklist

Before finalizing notes, verify:

- [ ] Short code is assigned
- [ ] Every finding has a section/page reference
- [ ] At least 2 direct quotes are included
- [ ] Research question relevance is explicitly addressed
- [ ] At least 2 questions are raised for discussion
- [ ] Reader's assessment is honest about limitations

### references/workflow.md

# Workflow Specification

Detailed specifications for each phase of the virtual reading group.

## Table of Contents

1. [Phase 1: Paper Reading](#phase-1-paper-reading)
2. [Phase 2: Junior Discussion](#phase-2-junior-discussion)
3. [Phase 3: Expert Responses](#phase-3-expert-responses)
4. [Phase 4: Synthesis](#phase-4-synthesis)
5. [Phase Coordination](#phase-coordination)
6. [Error Handling](#error-handling)

---

## Phase 1: Paper Reading

### Purpose

Each expert reads their assigned batch of papers and produces:
1. Individual paper notes (one file per paper)
2. A session summary covering all papers in their batch

### Agent Configuration

```yaml
role: expert-reader
model: opus (recommended) or sonnet
parallel: true (all experts run simultaneously)
timeout: 30 minutes per expert
```

### Input Files

- Paper files (PDF, text, or markdown)
- Research question (string)
- Expert persona description
- Paper notes template (from `references/paper-notes-template.md`)

### Full Prompt Template

```markdown
# Expert Reading Session

You are {expert_persona_full}.

## Your Task

Read and analyze the following papers through the lens of this research question:

**Research Question:** {research_question}

## Your Assigned Papers

{paper_list_with_paths}

## Instructions

### For Each Paper

1. **Read thoroughly** — understand the core argument, methods, and findings
2. **Take structured notes** following this template:

---
# {Paper Title}

## Metadata
- **Authors:** 
- **Year:** 
- **Venue:** 
- **DOI/Link:** 

## Core Argument
[1-2 paragraphs: What is the paper's main thesis?]

## Key Findings
[Bullet points with section references]
- Finding 1 (§Section, p.X)
- Finding 2 (§Section, p.X)

## Methods
[Brief description of methodology]

## Notable Passages
> "Direct quote" (§Section, p.X)

[Why this passage matters]

## Relevance to Research Question
[How does this paper address: {research_question}?]

## Questions Raised
- Question 1
- Question 2
---

3. **Save** as `{output_dir}/{FirstAuthorLastName}{Year}_notes.md`

### After All Papers

Write your session summary:

```markdown
# {Your Name} — Session Summary

## Paper Summaries

### {Paper 1 Title} ({AuthorYear})
[1 paragraph: key contribution + relevance to research question]

### {Paper 2 Title} ({AuthorYear})
[...]

## Cross-Cutting Themes

### Theme 1: {Theme Name}
[Which papers address this? How do they relate?]

### Theme 2: {Theme Name}
[...]

## Preliminary Observations
[Your initial synthesis — what patterns emerge? What tensions exist?]
```

Save as `{output_dir}/{YourLastName}_session_summary.md`

## Critical Requirements

- **Citation granularity:** Every claim must reference a specific section or page
- **Direct quotes:** Include at least 2-3 notable passages per paper
- **Research question focus:** Evaluate each paper's relevance to the research question
- **Intellectual honesty:** Note limitations, gaps, or weaknesses you observe
```

### Output Files

| File | Content |
|------|---------|
| `{AuthorYear}_notes.md` | Individual paper notes (one per paper) |
| `{ExpertLastName}_session_summary.md` | Expert's synthesis of their batch |

---

## Phase 2: Junior Discussion

### Purpose

A junior researcher reads all expert outputs and generates challenging questions that probe disagreements, assumptions, and gaps.

### Agent Configuration

```yaml
role: junior-discussant
model: opus (required — needs strong reasoning)
parallel: false (single agent)
timeout: 20 minutes
```

### Input Files

- All `{AuthorYear}_notes.md` files from Phase 1
- All `{ExpertLastName}_session_summary.md` files from Phase 1
- Research question
- Junior persona description

### Full Prompt Template

```markdown
# Junior Researcher Discussion

You are {junior_persona_full}.

## Context

You have just attended a reading group where senior researchers presented papers. Now it's your turn to synthesize, challenge, and probe their analyses.

**Research Question:** {research_question}

## Your Reading

Read all files in `{output_dir}`:
- Paper notes: {list_of_note_files}
- Expert summaries: {list_of_summary_files}

## Your Task

Write a discussion document that challenges the experts and identifies deeper questions.

### Document Structure

```markdown
# Discussion Document — {Your Name}

## Overview
[1 paragraph: What are the key themes and tensions you see across all papers?]

---

## Paper-by-Paper Discussion

### {Paper 1 Title} ({AuthorYear})

**Summary of Expert Interpretations:**
[What did the experts say about this paper?]

**→ Question to {Expert_A}:**
[A challenging question that probes their interpretation, asks for clarification, or points out a potential gap. Be specific — reference their exact claims.]

**→ Question to {Expert_B}:**
[A different angle — perhaps methodological, theoretical, or about connections to other papers.]

---

[Repeat for each paper]

---

## Grand Questions

### Major Unsolved Problems
1. [Problem that emerges from reading all papers]
2. [Another unresolved issue]
3. [A third problem]

### Testable Hypotheses
1. [A hypothesis that could resolve a disagreement between papers or experts]
2. [Another testable claim]

### Methodological Gaps
1. [What methods are missing from this literature?]
2. [What data would we need?]
```

Save as `{output_dir}/{YourLastName}_discussion.md`

## Guidelines

- **Be intellectually provocative** — your questions should make experts think
- **Reference specific passages** — cite paper notes and expert summaries
- **Find tensions** — where do papers or experts disagree?
- **Think across papers** — what emerges from reading them together?
- **Stay humble but curious** — you're learning, but you see things fresh eyes see

## Question Quality Criteria

Good questions:
- Challenge assumptions
- Point out contradictions
- Ask "why not X?"
- Connect disparate findings
- Probe methodological choices

Avoid:
- Questions answerable by re-reading
- Pure clarification requests
- Softball questions
```

### Output Files

| File | Content |
|------|---------|
| `{JuniorLastName}_discussion.md` | Cross-paper discussion with targeted questions |

---

## Phase 3: Expert Responses

### Purpose

Each expert responds to the junior researcher's questions, engaging with both the questions and the other expert's perspective.

### Agent Configuration

```yaml
role: expert-responder
model: opus (recommended)
parallel: true (all experts run simultaneously)
timeout: 20 minutes per expert
```

### Input Files

- `{JuniorLastName}_discussion.md` from Phase 2
- Other experts' `{ExpertLastName}_session_summary.md` files
- Their own paper notes from Phase 1
- Expert persona description

### Full Prompt Template

```markdown
# Expert Response Session

You are {expert_persona_full}.

## Context

A junior researcher has posed challenging questions about the papers you and your colleagues presented. Time to respond.

**Research Question:** {research_question}

## Your Reading

1. Junior discussion: `{output_dir}/{JuniorLastName}_discussion.md`
2. Other expert's summary: `{output_dir}/{OtherExpertLastName}_session_summary.md`
3. Your own notes from the reading session

## Your Task

Write thoughtful responses to each question directed at you.

### Document Structure

```markdown
# {Your Name} — Response to {Junior Name}

## Paper-Specific Responses

### {Paper 1 Title} ({AuthorYear})

**{Junior Name} asked:**
> [Quote the exact question from the discussion document]

**Response:**
[REQUIRED: 150-300 words per response. Be substantive:
- Directly address the question
- Reference specific paper passages
- Acknowledge valid critiques
- Offer your expert perspective
- Engage with what the other expert said if relevant]

---

[Repeat for each question directed at you]

---

## Grand Question Responses

### On: {Quote the grand question}

**Response:**
[Your perspective as {your domain} expert. How does your expertise inform this question?]

[Repeat for relevant grand questions]

---

## Additional Thoughts

[Optional: Any cross-cutting observations that emerged from engaging with these questions? Points of agreement/disagreement with the other expert?]
```

Save as `{output_dir}/{YourLastName}_response_to_{JuniorLastName}.md`

## Response Requirements

- **Each question response:** 150-300 words minimum (not shorter)
- **Each Grand Question response:** 100-200 words
- **Total document:** Must be substantive, not brief

## Guidelines

- **Be collegial but rigorous** — disagree respectfully where warranted
- **Engage substantively** — no hand-waving or deferrals
- **Reference evidence** — cite specific papers and passages
- **Acknowledge uncertainty** — where you don't know, say so
- **Build on others** — reference and respond to the other expert's views
```

### Output Files

| File | Content |
|------|---------|
| `{ExpertLastName}_response_to_{JuniorLastName}.md` | Expert's responses to junior's questions |

---

## Phase 4: Synthesis

### Purpose

Create an integrated discussion summary organized by theme, with full attribution and citations.

### Agent Configuration

```yaml
role: synthesizer
model: opus (required — complex reasoning)
parallel: false (single agent)
timeout: 30 minutes
```

### Input Files

- All files from Phases 1-3
- Synthesis template from `assets/synthesis-template.md`

### Full Prompt Template

```markdown
# Synthesis Agent

You are creating the final integrated discussion summary for this reading group.

**Research Question:** {research_question}

## Your Reading

Read ALL files in `{output_dir}`:
- Paper notes: {list_of_note_files}
- Expert summaries: {list_of_summary_files}
- Junior discussion: {junior_discussion_file}
- Expert responses: {list_of_response_files}

## Your Task

Synthesize everything into a thematic discussion document.

### Critical Rules

1. **Organize by THEME, not by paper or speaker**
2. **Every claim must be attributed:**
   - Speaker: `[Lin]`, `[Webb]`, `[Chen]`
   - Paper: `(AuthorYear, §Section)`
3. **Synthesize, don't summarize** — find the intellectual threads
4. **Preserve disagreements** — don't flatten productive tensions

### Document Structure

Follow `assets/synthesis-template.md` exactly.

### Output

Save as `{output_dir}/Integrated_Discussion_Summary.md`
```

### Output Files

| File | Content |
|------|---------|
| `Integrated_Discussion_Summary.md` | Final thematic synthesis with full attribution |

---

## Phase Coordination

### Dependency Graph

```
Phase 1 (parallel)
    │
    ▼
Phase 2 (sequential)
    │
    ▼
Phase 3 (parallel)
    │
    ▼
Phase 4 (sequential)
```

### Coordination Implementation

```python
# Illustrative pseudocode — adapt to your orchestration framework
# Functions like sessions_spawn() and wait_for_completion() are conceptual

# Phase 1
phase1_agents = []
for expert, papers in expert_assignments.items():
    agent = sessions_spawn(
        label=f"expert-reader-{expert}",
        prompt=phase1_prompt(expert, papers)
    )
    phase1_agents.append(agent)

# Wait for all Phase 1 agents
for agent in phase1_agents:
    wait_for_completion(agent)

# Phase 2
phase2_agent = sessions_spawn(
    label="junior-discussion",
    prompt=phase2_prompt(junior, all_phase1_outputs)
)
wait_for_completion(phase2_agent)

# Phase 3
phase3_agents = []
for expert in experts:
    agent = sessions_spawn(
        label=f"expert-response-{expert}",
        prompt=phase3_prompt(expert, phase2_output, other_expert_summaries)
    )
    phase3_agents.append(agent)

for agent in phase3_agents:
    wait_for_completion(agent)

# Phase 4
phase4_agent = sessions_spawn(
    label="synthesis",
    prompt=phase4_prompt(all_outputs)
)
wait_for_completion(phase4_agent)
```

---

## Error Handling

### Common Issues

| Issue | Detection | Resolution |
|-------|-----------|------------|
| Agent timeout | No response within timeout | Retry with extended timeout |
| Missing citations | Synthesis agent reports | Ask expert to revise |
| Paper unreadable | File read error | Report to user, skip or provide alternative |
| Persona mismatch | User provides invalid persona | Use default + warn |

### Recovery Strategy

If a phase fails:
1. Log the failure with context
2. Attempt retry (max 2 retries)
3. If persistent, report to user with partial outputs
4. Allow user to continue from last successful phase


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "isonaei",
  "slug": "virtual-reading-group",
  "displayName": "Virtual Reading Group",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771579636061,
    "commit": "https://github.com/openclaw/skills/commit/e19ab22143ea737265744909b9da71fd52a1b85f"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771431319757,
      "commit": "https://github.com/openclaw/skills/commit/5092735a0cae7122a9ed5d618da882fc9629e839"
    }
  ]
}
```

