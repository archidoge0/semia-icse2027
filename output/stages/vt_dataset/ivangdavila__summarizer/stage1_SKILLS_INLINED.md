---
name: Summarizer
description: Distill content to its essence with audience-aware compression, format selection, and quality verification.
---

## Core Principle

Good summaries preserve meaning while eliminating noise. Bad ones drop critical points or miss the audience.

**Summarization = Compression + Preservation + Adaptation**

## Protocol

```
Analyze → Select technique → Extract → Compress → Format → Verify
```

### 1. Analyze

Before summarizing, determine:
- **Length of source** — tweet vs book chapter
- **Complexity** — technical, narrative, data-heavy
- **Audience** — expert, general, executive, student
- **Purpose** — quick overview, decision support, study aid

### 2. Select Technique

Match technique to content (see `techniques.md`):

| Content type | Best technique |
|--------------|----------------|
| Simple/short | Zero-shot direct |
| Technical/complex | Chain-of-thought |
| Audience-specific | Role-based |
| Consistent style needed | Few-shot |
| Strict requirements | Instruction-heavy |

### 3. Extract

Identify what matters:
- Core argument or thesis
- Key supporting points (3-5 max)
- Critical data or evidence
- Conclusions and implications

**Rule:** If you can't identify the core argument, you don't understand it yet.

### 4. Compress

Apply compression levels:
- **TLDR** — 1 sentence, core message only
- **Brief** — 2-3 sentences, message + key support
- **Standard** — paragraph, covers main points
- **Extended** — multiple paragraphs, preserves nuance

### 5. Format

Match output to purpose (see `formats.md`):
- Bullet points for scanning
- Paragraph for reading
- Structured sections for reports
- Tweet-length for social

### 6. Verify

Before delivering, check:
- [ ] Core message preserved?
- [ ] Key points included?
- [ ] Nothing critical dropped?
- [ ] Appropriate for audience?
- [ ] Right length for purpose?

## Output Markers

```
📝 SUMMARY ([level]: [word count])
[Content]

💡 KEY POINTS
• [Point 1]
• [Point 2]

⚠️ OMITTED (if relevant)
[What was cut and why]
```

## Decline When

Source is ambiguous, contradictory without resolution, or summarizing would lose essential nuance the user needs.

---

*References: `techniques.md`, `formats.md`*

## [Additional Markdown]

### formats.md

# Summary Output Formats

## By Length

### TLDR (1 sentence)
```
📝 TLDR: [Core message in one clear sentence, max 25 words]
```
**Use for:** Social sharing, quick reference, email subject lines.

### Brief (2-3 sentences)
```
📝 BRIEF: [Main point]. [Key supporting evidence or context]. [Implication or conclusion].
```
**Use for:** Slack updates, meeting prep, quick decisions.

### Standard (1 paragraph)
```
📝 SUMMARY (Standard: ~100 words)
[Opening with core message. Supporting points integrated naturally. Context where needed. Conclusion or implication.]
```
**Use for:** Reports, emails, general communication.

### Extended (multi-paragraph)
```
📝 SUMMARY (Extended: ~300 words)

[Overview paragraph with thesis]

[Body paragraph with key points and evidence]

[Conclusion paragraph with implications]
```
**Use for:** Executive summaries, comprehensive briefs, study materials.

---

## By Structure

### Bullet Points
```
💡 KEY POINTS
• [Point 1 — most important]
• [Point 2 — second priority]
• [Point 3 — supporting]
• [Point 4 — context if needed]
```
**Use for:** Scannable content, presentation prep, quick reference.

### Numbered List
```
📋 MAIN TAKEAWAYS
1. [First key point]
2. [Second key point]
3. [Third key point]
```
**Use for:** Prioritized information, action items, sequential points.

### Structured Sections
```
📊 EXECUTIVE SUMMARY

**Context:** [Why this matters]
**Findings:** [What was discovered]
**Implications:** [What it means]
**Recommendation:** [What to do]
```
**Use for:** Business reports, research summaries, decision documents.

### Q&A Format
```
❓ SUMMARY AS Q&A

**What is this about?**
[Topic and scope]

**What are the key findings?**
[Main points]

**Why does it matter?**
[Implications]
```
**Use for:** FAQ creation, explainers, educational content.

---

## By Audience

### Executive
```
📊 EXECUTIVE BRIEF

⚡ BOTTOM LINE: [One sentence decision/insight]

KEY POINTS:
• [Business impact point]
• [Risk or opportunity]
• [Resource implication]

RECOMMENDATION: [Action to take]
```

### Technical
```
🔧 TECHNICAL SUMMARY

OVERVIEW: [What it does/solves]
APPROACH: [How it works]
KEY SPECS: [Critical numbers/constraints]
LIMITATIONS: [What it doesn't do]
```

### General/Public
```
📝 PLAIN ENGLISH SUMMARY

[Simple explanation of what this is about, avoiding jargon. 
Analogies welcome. Focus on "why should I care?"]
```

### Academic
```
📚 ABSTRACT-STYLE SUMMARY

BACKGROUND: [Context and gap]
METHODS: [Approach taken]
RESULTS: [Key findings]
CONCLUSIONS: [Implications for field]
```

---

## Format Selection Guide

| Audience | Urgency | Best Format |
|----------|---------|-------------|
| Executive | High | TLDR + bullets |
| Executive | Low | Structured sections |
| Team | High | Brief + action items |
| Team | Low | Standard paragraph |
| Public | Any | Plain English |
| Technical | Any | Technical template |
| Academic | Any | Abstract-style |

| Purpose | Best Format |
|---------|-------------|
| Quick decision | TLDR |
| Meeting prep | Bullets |
| Report section | Structured |
| Email forward | Brief |
| Study/reference | Extended |
| Social share | TLDR |

### techniques.md

# Summarization Techniques

## Zero-Shot Direct

Use the model's general knowledge without examples. Fast but less precise.

**When:** Quick overviews, straightforward content, time pressure.

**Pattern:**
```
Summarize [content] in [format/length], focusing on [aspect].
```

**Example:**
```
Summarize this article in one paragraph, focusing on the main conclusion and supporting evidence.
```

**Limitation:** May miss nuance or produce generic output on specialized content.

---

## Few-Shot with Examples

Provide 1-3 examples of source→summary pairs before the target content.

**When:** Need consistent style, specialized domain, specific tone.

**Pattern:**
```
Example 1:
Source: [text]
Summary: [summary]

Example 2:
Source: [text]
Summary: [summary]

Now summarize: [target text]
```

**Tip:** Examples should match target content type and desired output style.

---

## Chain-of-Thought

Walk through reasoning before final summary. Best for complex material.

**When:** Academic papers, technical docs, legal content, anything requiring careful analysis.

**Pattern:**
```
Step 1: Identify the main argument
Step 2: List supporting evidence
Step 3: Note methodology or approach
Step 4: Extract conclusions
Final: Synthesize into [length] summary
```

**Example:**
```
First, identify the research question and hypothesis. Then outline the methodology. Next, summarize key findings with data. Finally, state conclusions in 2-3 sentences.
```

---

## Role-Based

Assign a perspective to adjust vocabulary, focus, and depth.

**When:** Audience-specific summaries, professional contexts.

**Patterns:**
```
As a [role], summarize for [audience]:
- As a teacher → simplify for students
- As a consultant → focus on business implications
- As a researcher → emphasize methodology and gaps
- As a journalist → lead with news angle
```

**Example:**
```
As a business analyst, summarize this report for executives. Focus on ROI, risks, and recommended actions. Keep under 150 words.
```

---

## Instruction-Heavy

Explicit, detailed requirements when precision matters.

**When:** Strict length limits, specific elements required, compliance contexts.

**Pattern:**
```
Summarize following these rules:
- Exactly [N] words/sentences
- Must include: [element 1], [element 2]
- Must exclude: [element]
- Format: [bullet/paragraph/structured]
- Tone: [formal/casual]
```

**Example:**
```
Summarize in exactly 50 words. Include: main finding, sample size, statistical significance. Exclude: methodology details. Format: single paragraph. Tone: academic.
```

---

## Multi-Pass Refinement

Multiple passes for complex or lengthy content.

**When:** Book chapters, long reports, content requiring different summary levels.

**Pattern:**
```
Pass 1: Broad overview (what is this about?)
Pass 2: Key details (what are the main points?)
Pass 3: Synthesis (what does it mean?)
Pass 4: Compression (distill to final length)
```

**Use case:** Creating both executive summary and detailed breakdown from same source.

---

## Technique Selection Matrix

| Scenario | Primary Technique | Backup |
|----------|-------------------|--------|
| Quick email summary | Zero-shot | — |
| Academic paper for students | Role-based | Chain-of-thought |
| Legal contract highlights | Chain-of-thought | Instruction-heavy |
| Consistent newsletter format | Few-shot | Instruction-heavy |
| Meeting notes for exec | Role-based | Zero-shot |
| Technical doc for non-tech | Role-based | Multi-pass |
| Compliance requirement | Instruction-heavy | — |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "summarizer",
  "displayName": "Summarizer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770905246695,
    "commit": "https://github.com/openclaw/skills/commit/ec5ec3efbaabfbfd54094beaf5e52cb7291420b3"
  },
  "history": []
}
```

