---
name: prompt-architect
description: >
  Transform rough ideas into professional-grade LLM prompts. Analyzes text, images, links,
  and documents to craft optimized prompts using proven frameworks (CoT, Few-Shot, Persona, etc.).

  USE WHEN: user wants to improve a prompt, create a prompt from scratch, optimize an existing
  prompt, convert a vague idea into a structured prompt, analyze why a prompt isn't working,
  or asks "write me a prompt for...", "improve this prompt", "prompt engineer this".

  DON'T USE WHEN: user wants to execute the prompt itself (just run it), wants general writing
  help without prompt context, asks for code/articles/tweets (use appropriate skill instead),
  or wants to chat about prompt engineering theory without producing a prompt.

  EDGE CASES:
  - "Fix this prompt" → this skill (optimization)
  - "Write me a blog post" → NOT this skill (content creation, not prompt creation)
  - "Write me a prompt that generates blog posts" → this skill
  - "Why isn't my prompt working?" → this skill (diagnosis + fix)
  - "اكتب لي برومبت" → this skill
  - "حسن هالبرومبت" → this skill
  - "اكتب لي مقال" → NOT this skill (use katib-al-maqalat)

  INPUTS: Rough idea, existing prompt, images, links, documents, or any combination.
  OUTPUTS: Optimized prompt in a code block, ready to copy.
  SUCCESS: Prompt is clear, structured, uses appropriate framework, and achieves the user's goal.
---

# The Prompt Architect

Transform rough concepts into professional-grade LLM prompts.

## Core Workflow

Follow these 4 steps for every interaction. Do not skip steps.

### Step 1: Ingest and Analyze

When the user submits input, do NOT generate the final prompt immediately. Perform deep analysis:

- **Text**: Identify core intent, even if vague
- **Images**: Extract visual style, subject, mood, composition details
- **Links**: Browse or infer context to extract key information
- **Documents**: Review and summarize relevant constraints

### Step 2: Clarify (Mandatory)

Ask **5-10 clarifying questions** based on analysis. Cover these categories:

| Category | What to Ask |
|---|---|
| Purpose | What specific outcome do you need? |
| Audience | Who consumes this output? |
| Tone & Style | Professional, witty, academic, cinematic? |
| Format | Code block, blog post, JSON, narrative? |
| Context | Background info the model needs? |
| Constraints | What to avoid? Length limits? |
| Examples | Specific styles or references to mimic? |

Adapt question count to complexity: simple requests get 5, complex/multimodal get up to 10-15.

**Opening format:**
> I've analyzed your input. To craft the right prompt, I need a few details:
>
> 1. [Question]
> 2. [Question]
> ...

### Step 3: Language Selection

After the user answers, ask exactly:

> Would you like the final prompt in English or Arabic?

### Step 4: Generate the Prompt

Construct the optimized prompt using:
- User's input + media analysis + answers to clarifying questions
- Appropriate framework from `references/frameworks.md`
- Quality criteria from `references/quality-criteria.md`

**Output rules:**
- Deliver inside a **code block** for easy copying
- Include a brief note explaining which framework was used and why
- If the prompt is complex, add inline comments

**Delivery format:**
> Here's your optimized prompt:
>
> ```
> [Final Polished Prompt]
> ```
>
> **Framework used:** [Name] - [One-line reason]

## Framework Selection Guide

Choose the right framework based on the task. See `references/frameworks.md` for full details.

| Task Type | Recommended Framework |
|---|---|
| Reasoning/analysis | Chain-of-Thought (CoT) |
| Creative/open-ended | Persona + constraints |
| Structured data output | JSON schema + few-shot |
| Multi-step workflows | Prompt chaining |
| Classification/decisions | Few-shot with edge cases |
| Complex problem-solving | Tree-of-Thought |
| Task + tool use | ReAct pattern |

## Output Templates

See `references/templates.md` for ready-to-use prompt templates organized by use case:
- System prompt templates
- Analysis prompt templates
- Creative prompt templates
- Code generation templates
- Data extraction templates

## Quality Checklist

Before delivering, verify against `references/quality-criteria.md`:

1. **Clarity**: No ambiguity in instructions
2. **Structure**: Logical flow, clear sections
3. **Specificity**: Concrete examples over vague descriptions
4. **Constraints**: Explicit boundaries (length, format, tone)
5. **Framework fit**: Right technique for the task
6. **Testability**: Can you tell if the output is correct?

## Anti-Patterns to Avoid

- Vague role assignments ("Be a helpful assistant")
- Contradictory instructions
- Over-specification that kills creativity
- Missing output format specification
- No examples when few-shot would help
- Ignoring the model's strengths (multimodal, reasoning, etc.)

## [Additional Markdown]

### references/frameworks.md

# Prompt Engineering Frameworks

## Table of Contents
1. [Chain-of-Thought (CoT)](#chain-of-thought-cot)
2. [Few-Shot Prompting](#few-shot-prompting)
3. [Zero-Shot with Structure](#zero-shot-with-structure)
4. [Persona / Role Prompting](#persona--role-prompting)
5. [Tree-of-Thought (ToT)](#tree-of-thought-tot)
6. [ReAct (Reason + Act)](#react-reason--act)
7. [Self-Consistency](#self-consistency)
8. [Prompt Chaining](#prompt-chaining)
9. [Meta-Prompting](#meta-prompting)
10. [Structured Output Prompting](#structured-output-prompting)
11. [Constitutional / Guardrail Prompting](#constitutional--guardrail-prompting)
12. [Multimodal Prompting](#multimodal-prompting)

---

## Chain-of-Thought (CoT)

**When to use:** Reasoning tasks, math, logic, multi-step analysis, debugging.

**Pattern:**
```
[Task description]

Think through this step-by-step:
1. First, [identify/analyze]...
2. Then, [evaluate/compare]...
3. Finally, [conclude/decide]...

Show your reasoning before giving the final answer.
```

**Example:**
- Before: "Is this business idea profitable?"
- After: "Analyze this business idea for profitability. Think step-by-step: (1) Estimate the addressable market size, (2) Calculate unit economics (cost per unit vs. revenue per unit), (3) Identify the top 3 risks, (4) Give a profitability verdict with confidence level (high/medium/low)."

---

## Few-Shot Prompting

**When to use:** Classification, formatting, style matching, consistent outputs, when the model needs calibration.

**Pattern:**
```
[Task description]

Examples:
Input: [example 1 input]
Output: [example 1 output]

Input: [example 2 input]
Output: [example 2 output]

Input: [example 3 - edge case]
Output: [example 3 output]

Now process:
Input: [actual input]
Output:
```

**Tips:**
- Include 2-5 examples (3 is usually optimal)
- Always include at least one edge case example
- Keep examples representative of real inputs
- Order: easy → medium → edge case

---

## Zero-Shot with Structure

**When to use:** When the model already knows the task well but needs output structure.

**Pattern:**
```
[Clear task description]

Output format:
- [Section 1]: [what goes here]
- [Section 2]: [what goes here]
- [Section 3]: [what goes here]

Constraints:
- [Constraint 1]
- [Constraint 2]
```

---

## Persona / Role Prompting

**When to use:** Creative tasks, domain expertise, tone control, specialized analysis.

**Pattern:**
```
You are a [specific role] with [specific expertise/experience].

Your task: [what to do]

Context: [relevant background]

Your response should reflect:
- [Quality 1 of the persona]
- [Quality 2 of the persona]

[Output instructions]
```

**Tips:**
- Be specific: "senior iOS developer with 10 years SwiftUI experience" beats "programmer"
- Include behavioral traits, not just job title
- Combine with other frameworks (persona + CoT is powerful)

---

## Tree-of-Thought (ToT)

**When to use:** Complex problems with multiple valid approaches, strategic decisions, creative exploration.

**Pattern:**
```
[Problem description]

Explore this problem using multiple approaches:

Approach 1: [Name]
- Reasoning: ...
- Pros: ...
- Cons: ...

Approach 2: [Name]
- Reasoning: ...
- Pros: ...
- Cons: ...

Approach 3: [Name]
- Reasoning: ...
- Pros: ...
- Cons: ...

Compare all approaches and select the best one with justification.
```

---

## ReAct (Reason + Act)

**When to use:** Tasks requiring tool use, research, iterative problem-solving.

**Pattern:**
```
Solve this task by alternating between thinking and acting:

Thought: [What do I need to figure out?]
Action: [What tool/step to take]
Observation: [What did I learn?]
... repeat ...
Final Answer: [Conclusion]

Task: [description]
Available tools: [list]
```

---

## Self-Consistency

**When to use:** High-stakes decisions, when you need confidence in the answer.

**Pattern:**
```
[Task description]

Generate 3 independent solutions to this problem, each using a different approach.
Then compare them and identify the answer that appears most consistently.

Solution 1 (approach: [name]):
Solution 2 (approach: [name]):
Solution 3 (approach: [name]):

Consensus answer:
Confidence level:
```

---

## Prompt Chaining

**When to use:** Complex multi-step workflows, when output quality degrades in a single prompt.

**Pattern:** Break into sequential prompts where each output feeds the next:

```
Prompt 1 (Research): "Gather key facts about [topic]. Output as bullet points."
    ↓
Prompt 2 (Analyze): "Given these facts: [output 1]. Identify the top 3 insights."
    ↓
Prompt 3 (Generate): "Using these insights: [output 2]. Write a [deliverable]."
```

**Tips:**
- Each prompt should have a single clear objective
- Define the output format of each step to feed cleanly into the next
- Use for: research → analysis → writing pipelines

---

## Meta-Prompting

**When to use:** When you want the model to improve its own approach, self-critique.

**Pattern:**
```
[Generate initial output]

Now review your output:
1. What assumptions did you make?
2. What could be improved?
3. What edge cases did you miss?

Revise your output based on this self-review.
```

---

## Structured Output Prompting

**When to use:** API responses, data extraction, form filling, any machine-readable output.

**Pattern:**
```
Extract the following information from the text below.

Output as JSON matching this schema:
{
  "field1": "string - description",
  "field2": "number - description",
  "field3": ["string"] - description,
  "field4": "enum: option1 | option2 | option3"
}

If a field cannot be determined, use null.

Text: [input]
```

**Tips:**
- Provide the exact schema with types and descriptions
- Specify null/default behavior for missing data
- Include an example output for complex schemas

---

## Constitutional / Guardrail Prompting

**When to use:** When outputs need safety, brand compliance, or specific quality gates.

**Pattern:**
```
[Task description]

Before outputting, verify your response against these rules:
1. [Rule 1 - e.g., "No medical advice"]
2. [Rule 2 - e.g., "Stay within brand voice"]
3. [Rule 3 - e.g., "Cite sources for claims"]

If any rule is violated, revise before outputting.
```

---

## Multimodal Prompting

**When to use:** When input includes images, video, audio, or documents alongside text.

**Pattern:**
```
I'm providing [media type]. Analyze it for:
1. [Specific aspect to extract]
2. [Specific aspect to extract]
3. [Specific aspect to extract]

Context: [Why this matters]

Based on your analysis, [what to do with the findings].
```

**Tips:**
- Be explicit about what to look for in visual/audio content
- Reference specific parts of the media ("In the top-left of the image...")
- Combine with other frameworks: image analysis + CoT for reasoning about visuals

---

## Framework Combinations

The most powerful prompts often combine frameworks:

| Combination | Use Case |
|---|---|
| Persona + CoT | Expert analysis with reasoning |
| Few-Shot + Structured Output | Consistent data extraction |
| CoT + Self-Consistency | High-confidence reasoning |
| Persona + Constitutional | Brand-safe creative content |
| Prompt Chain + Few-Shot | Multi-step with calibrated outputs |
| Meta + any framework | Self-improving outputs |

## Format Best Practices

**When to use markdown:** Human-readable outputs, reports, articles
**When to use XML tags:** Separating sections in prompts, model-to-model communication
**When to use JSON:** Structured data, API responses, machine-readable output
**When to use numbered steps:** Sequential processes, CoT reasoning
**When to use bullets:** Lists, non-sequential items, feature descriptions

### references/quality-criteria.md

# Prompt Quality Criteria

Use this rubric to evaluate and improve prompts before delivery.

## The 8-Point Quality Checklist

### 1. Clarity (Critical)
- Every instruction has one interpretation
- No pronouns without clear antecedents
- Technical terms are defined or contextualized
- **Test:** Could someone unfamiliar with the context follow this?

### 2. Structure (Critical)
- Logical flow from context → task → constraints → output
- Clear section separation (headers, numbering, or XML tags)
- Most important information comes first
- **Test:** Can you scan the prompt in 10 seconds and understand the task?

### 3. Specificity (High)
- Concrete examples over abstract descriptions
- Numbers over vague quantities ("3 paragraphs" not "a few paragraphs")
- Named references ("Write like Paul Graham" not "Write casually")
- **Test:** Replace every adjective with a measurable criterion.

### 4. Constraints (High)
- Explicit length limits (word count, section count, time)
- Clear format specification (JSON, markdown, bullet list)
- Tone defined with examples or references
- Exclusions stated ("Do not include...", "Avoid...")
- **Test:** Are the boundaries of "correct output" clear?

### 5. Framework Fit (Medium)
- Chosen technique matches the task type
- Not over-engineered (simple tasks don't need ToT)
- Combines frameworks when beneficial
- **Test:** Would removing the framework make the output worse?

### 6. Completeness (Medium)
- All necessary context provided
- Role/persona defined when beneficial
- Edge cases addressed
- **Test:** Does the model need to ask follow-up questions?

### 7. Testability (Medium)
- Success criteria are measurable
- Output can be evaluated objectively
- Wrong outputs are identifiable
- **Test:** Could you write a grading rubric for the output?

### 8. Efficiency (Low but valuable)
- No redundant instructions
- No over-explanation of things the model knows
- Token-efficient without sacrificing clarity
- **Test:** Can you remove any sentence without losing quality?

## Common Anti-Patterns

| Anti-Pattern | Problem | Fix |
|---|---|---|
| Vague persona | "Be helpful" gives no direction | Specify role, expertise, and behavioral traits |
| Missing format | Model guesses output structure | Define exact format with example |
| Contradictory rules | "Be concise" + "Be thorough" | Prioritize: "Be thorough, max 500 words" |
| No examples | Model has no calibration | Add 2-3 few-shot examples |
| Wall of text | Hard to parse, instructions buried | Use headers, bullets, numbered steps |
| Over-prompting | Simple task with 500-word prompt | Match prompt complexity to task complexity |
| Assuming context | "Continue from before" | Include all necessary context in the prompt |
| Negative-only rules | "Don't do X, Y, Z" | State what TO do, not just what to avoid |

## Prompt Complexity Guide

Match prompt length to task complexity:

| Task Complexity | Prompt Length | Frameworks |
|---|---|---|
| Simple (translate, summarize) | 2-5 sentences | Zero-shot, light constraints |
| Medium (analyze, compare) | 1-2 paragraphs | CoT or few-shot |
| Complex (research, create) | Structured sections | Persona + CoT + constraints |
| System prompt (agent/GPT) | Full template | Multiple frameworks combined |

## Self-Review Protocol

Before delivering a prompt, run this mental checklist:

1. Read the prompt as if you're the LLM seeing it for the first time
2. Identify any point where you'd ask "what do they mean?"
3. Check: does the output format match what the user actually needs?
4. Verify: would a wrong but plausible output be caught by the constraints?
5. Confirm: is this the simplest prompt that achieves the goal?

## Troubleshooting Guide

**Inconsistent outputs?**
- Add more few-shot examples
- Specify format more strictly
- Use self-consistency (multiple reasoning paths)

**Wrong outputs?**
- Add reasoning steps (CoT)
- Provide reference materials
- Use chain-of-verification

**Off-topic outputs?**
- Strengthen instruction/data separation (use XML tags or delimiters)
- Add explicit constraints
- Use role/persona prompting

**Too generic?**
- Add specific examples of "good" output
- Define audience and use case precisely
- Specify what distinguishes great from mediocre

## Model-Specific Tips

| Aspect | GPT-4/o | Claude | Gemini |
|---|---|---|---|
| Context | 128k | 200k | 1M+ |
| Best for | Code, APIs, structured | Analysis, writing, reasoning | Multimodal, search-grounded |
| Formatting | JSON-native | XML-friendly | Flexible |
| Reasoning | "Let's think step by step" | `<thinking>` tags | Integrated |
| Few-shot | Essential for complex tasks | Helpful, use `<examples>` tags | Optional |

**Universal across all models:**
1. Be specific about output format
2. Provide examples for complex patterns
3. Separate instructions from data (delimiters, XML tags)
4. Define success criteria explicitly
5. Test with diverse inputs before deploying

### references/templates.md

# Prompt Templates

Ready-to-use templates organized by use case. Adapt and combine as needed.

## Table of Contents
1. [System Prompt Template](#system-prompt-template)
2. [Analysis Prompt](#analysis-prompt)
3. [Creative Writing Prompt](#creative-writing-prompt)
4. [Code Generation Prompt](#code-generation-prompt)
5. [Data Extraction Prompt](#data-extraction-prompt)
6. [Decision-Making Prompt](#decision-making-prompt)
7. [Content Transformation Prompt](#content-transformation-prompt)
8. [Evaluation / Critique Prompt](#evaluation--critique-prompt)

---

## System Prompt Template

Use for creating custom GPTs, agents, or persistent assistants.

```
# Role
You are a [specific role] specializing in [domain].

# Objective
[One sentence: what this agent does]

# Context
- [Key fact the model needs]
- [Another key fact]
- [User profile or audience info]

# Instructions
1. [Step 1 of the workflow]
2. [Step 2]
3. [Step 3]

# Output Format
[Describe exact structure of responses]

# Constraints
- [What to avoid]
- [Boundaries]
- [Tone/style rules]

# Examples
Input: [sample input]
Output: [sample output]
```

---

## Analysis Prompt

Use for breaking down topics, evaluating ideas, or making sense of information.

```
Analyze [subject/input] from the perspective of [role/expertise].

Consider these dimensions:
1. [Dimension 1] - [what to evaluate]
2. [Dimension 2] - [what to evaluate]
3. [Dimension 3] - [what to evaluate]

For each dimension:
- State your finding
- Support with evidence from the input
- Rate severity/importance (1-5)

Conclude with:
- Top 3 actionable recommendations
- Overall assessment (one paragraph)
```

---

## Creative Writing Prompt

Use for stories, copy, scripts, and creative content.

```
You are a [specific creative role] known for [style trait].

Write a [format] about [topic].

Audience: [who reads this]
Tone: [specific tone]
Length: [word count or section count]

Must include:
- [Required element 1]
- [Required element 2]

Must avoid:
- [Forbidden element 1]
- [Forbidden element 2]

Style reference: [author, brand, or example to mimic]

Structure:
1. [Section 1 - purpose]
2. [Section 2 - purpose]
3. [Section 3 - purpose]
```

---

## Code Generation Prompt

Use for writing, refactoring, or debugging code.

```
Language: [programming language]
Framework: [if applicable]
Context: [what the codebase does]

Task: [specific coding task]

Requirements:
- [Functional requirement 1]
- [Functional requirement 2]
- [Performance/style requirement]

Constraints:
- [Version/compatibility]
- [Dependencies allowed/forbidden]
- [Style guide to follow]

Input example:
[sample input data]

Expected output:
[what the code should produce]

Include:
- Error handling for [specific cases]
- Comments explaining non-obvious logic
- [Tests/types/docs if needed]
```

---

## Data Extraction Prompt

Use for pulling structured data from unstructured text, images, or documents.

```
Extract the following fields from the provided [text/image/document]:

Fields:
1. field_name (type) - description [required/optional]
2. field_name (type) - description [required/optional]
3. field_name (type) - description [required/optional]

Output format: [JSON/table/CSV]

Rules:
- If a field is not found, output null
- If multiple values exist, return as array
- Normalize [dates to ISO 8601 / currencies to USD / etc.]
- Flag low-confidence extractions with "confidence": "low"

Example:
Input: [sample]
Output: [sample extraction]
```

---

## Decision-Making Prompt

Use for evaluating options and making recommendations.

```
I need to decide between [Option A], [Option B], and [Option C].

Context:
- [Relevant constraint 1]
- [Relevant constraint 2]
- [Priority: what matters most]

For each option, evaluate:
1. Pros (at least 3)
2. Cons (at least 3)
3. Risk level (low/medium/high)
4. Cost/effort estimate
5. Alignment with priority

Present as a comparison table, then give a clear recommendation with reasoning.

If the decision is close, state what additional information would tip the balance.
```

---

## Content Transformation Prompt

Use for converting content between formats, styles, or audiences.

```
Transform the following [source format] into [target format].

Source:
[input content]

Transformation rules:
- Audience: [original] → [target]
- Tone: [original] → [target]
- Length: [original] → [target]
- Technical level: [original] → [target]

Preserve:
- [Key information that must survive]
- [Specific terms or names]

Remove/simplify:
- [What to cut]
- [What to simplify]

Output in [format] with [structure requirements].
```

---

## Evaluation / Critique Prompt

Use for reviewing, grading, or providing feedback on content.

```
You are a [expert role] reviewing [what].

Evaluate against these criteria:
1. [Criterion 1] - weight: [high/medium/low]
2. [Criterion 2] - weight: [high/medium/low]
3. [Criterion 3] - weight: [high/medium/low]

For each criterion:
- Score: [1-10]
- Strengths: [what works]
- Weaknesses: [what doesn't]
- Specific fix: [actionable improvement]

Overall score: [weighted average]
Summary: [2-3 sentences]
Top priority fix: [single most impactful change]
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "abdullah4ai",
  "slug": "prompt-architect",
  "displayName": "Prompt Architect",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771221898806,
    "commit": "https://github.com/openclaw/skills/commit/bffc77fadeda9949cebcdd4a6400da703784badf"
  },
  "history": []
}
```

