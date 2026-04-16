---
name: transcript-to-content
description: This skill transforms training and onboarding meeting transcripts into structured learning materials, documentation, and actionable review content. Use this skill when processing meeting transcripts from onboarding sessions, training meetings, or knowledge transfer conversations to extract key information and generate study guides, quick reference sheets, checklists, FAQ documents, action item lists, and training effectiveness assessments.
---

# Transcript to Content

Transform raw meeting transcripts and training session recordings into structured learning materials, documentation, and actionable insights.

## When to Use This Skill

Use this skill when:
- User provides meeting transcripts, training session recordings, or onboarding notes
- User requests structured learning materials from verbal/conversational data
- User asks to extract key information, procedures, or action items from meetings
- User needs to create training documentation, SOPs, or reference materials from transcripts
- User wants to generate study guides, checklists, or FAQ documents from training sessions

## Core Workflow

### Step 1: Understand the Request

Identify what type of content the user needs:

| Output Type | When to Use |
|------------|-------------|
| **Master Knowledge Source** | Comprehensive structured learning module with metadata, terminology, SOPs, nuances, and assessments |
| **Presentation/Slide Deck** | Visual training presentation for delivery or reference |
| **SOP Document** | Step-by-step procedural documentation |
| **Quick Reference Sheet** | Concise one-page summary of key points and procedures |
| **Study Guide** | Organized review material for learners |
| **Checklist** | Actionable task list extracted from procedures |
| **FAQ Document** | Common questions and answers from training content |
| **Action Items List** | Tasks, owners, and deadlines from meeting discussions |

### Step 2: Locate and Analyze Source Material

**If transcripts are in project directory:**
```bash
ls -lah /home/ubuntu/projects/[project-name]/
```

**Search for relevant content by keyword:**
```bash
grep -ri "keyword" /home/ubuntu/projects/[project-name]/*.md
```

**Read and identify:**
- Main topics and concepts
- Step-by-step procedures
- Critical warnings or nuances
- Terminology and definitions
- Real examples or scenarios
- Action items and decisions
- Questions and answers

### Step 3: Extract Structured Content

Apply **Chain of Thought processing:**

1. **Read entire transcript(s)** for macro-context and overall themes
2. **Isolate distinct topics** and group related information
3. **Extract facts, steps, and definitions** with precision
4. **Remove conversational filler** ("um," "uh," "I think," "maybe," "let's try")
5. **Convert to imperative, authoritative language** (use action verbs)
6. **Flag unknowns** with `[MISSING INFO]` rather than fabricating

**For Master Knowledge Source format:**

Read `/home/ubuntu/skills/transcript-to-content/references/master-knowledge-source-format.md` for complete schema and examples.

Extract these sections:
- **Module Metadata:** Topic and learning objective (1 sentence)
- **Key Terminology:** Definitions of jargon, acronyms, tools
- **Standard Operating Procedures:** Numbered steps in "Action > Result" format
- **Critical Nuances:** Warnings, consequences, best practices, context
- **Assessment Data:** 3-5 multiple-choice questions based strictly on content

**For other document types:**

- **Checklists:** Extract sequential action items with checkboxes
- **FAQs:** Identify questions asked and answers provided
- **Study Guides:** Organize by topic with key concepts and examples
- **Action Items:** Extract tasks with owners and deadlines

### Step 4: Apply Branding (if applicable)

**If user provides brand assets:**
- Ask for logo file, brand colors, and font preferences
- Store logo in working directory
- Apply brand colors consistently (primary color for accents, highlights, charts)
- Use specified fonts or professional web fonts (Inter, Roboto, Open Sans)

**If no branding provided:**
- Use clean, professional neutral palette
- Focus on clarity and readability
- Apply consistent styling throughout

### Step 5: Create Deliverables

#### For Presentations

Read `/home/ubuntu/skills/transcript-to-content/references/presentation-guidelines.md` for detailed guidelines.

**Workflow:**
1. Initialize presentation using `slide_initialize` tool
2. Create outline (max 12 slides by default unless user specifies)
3. Copy logo to project directory if provided:
   ```bash
   cp [logo-path] [project-dir]/logo.png
   ```
4. Edit slides one by one using `slide_edit` tool
5. Present using `slide_present` tool
6. Export to PDF if requested:
   ```bash
   manus-export-slides manus-slides://[version-id] pdf
   ```

**Standard presentation structure:**
1. Title slide
2. Definition/overview
3. Step-by-step content (4-6 steps)
4. Critical success factors
5. Common pitfalls
6. Key takeaways
7. Closing slide

**Design requirements:**
- Use brand color (if provided) or professional neutral palette
- Include logo on every slide (if provided)
- Maintain 720px height limit
- Use clean, grid-based layouts
- No excessive shadows, rounded corners, or animations

#### For SOP Documents

Create Markdown documents with:
- Clear hierarchical structure (H1, H2, H3)
- Numbered procedures with imperative language
- Warning/caution callouts in blockquotes
- Tables for reference data
- Inline citations where applicable

**Example structure:**
```markdown
# [Procedure Name]

## Overview
[Brief description]

## Prerequisites
- [Required items or conditions]

## Procedure
1. [Action step]
2. [Action step]
3. **CRITICAL:** [Important step with warning]

## Troubleshooting
- **Issue:** [Problem]
  **Solution:** [Resolution]
```

#### For Quick Reference Sheets

Create concise one-page documents with:
- Key terminology in definition list format
- Essential steps in numbered lists
- Critical warnings in highlighted boxes
- Common scenarios with solutions

#### For Study Guides

Organize by topic with:
- Learning objectives
- Key concepts with explanations
- Examples and scenarios
- Practice questions
- Additional resources

#### For Checklists

Extract action items with:
- Checkbox format (`- [ ]`)
- Clear, actionable language
- Logical sequence
- Optional: Priority indicators or time estimates

#### For FAQ Documents

Structure as:
- Question in bold
- Answer in clear, concise language
- Optional: Related questions or resources

#### For Master Knowledge Source

Follow the schema in `references/master-knowledge-source-format.md` exactly:
- Output ONLY the structured content (no preamble or postscript)
- Use strict Markdown formatting
- Convert all conversational language to authoritative instructions
- Flag unknowns with `[MISSING INFO]`

## Quality Standards

**Content Accuracy:**
- Base all content strictly on source material
- Never fabricate steps, data, or information
- Flag incomplete procedures clearly with `[MISSING INFO]`
- Verify terminology definitions against source

**Clarity and Readability:**
- Use imperative voice for instructions ("Click", "Navigate", "Set")
- Maintain clear visual hierarchy
- Ensure scannability with headings and lists
- Remove all conversational filler

**Consistency:**
- Apply formatting standards throughout
- Use consistent terminology
- Maintain uniform structure across similar sections

**Branding (if applicable):**
- Use brand colors consistently
- Include logo on all branded materials
- Apply specified fonts
- Follow brand style guidelines

## Common Patterns

### Pattern 1: Single Topic Training Presentation
User provides transcript(s) on one topic → Extract key content → Create 8-12 slide presentation

### Pattern 2: Multiple Topics to Learning Modules
User provides multiple transcripts → Extract each as separate module → Deliver as structured documents

### Pattern 3: Quick Reference SOP
User needs specific procedure → Extract relevant steps → Create concise SOP document

### Pattern 4: Training Overview Summary
User requests summary of topic → Search transcripts → Extract and synthesize key points → Deliver as Markdown

### Pattern 5: Onboarding Checklist
User provides onboarding transcript → Extract sequential tasks → Create checklist with checkboxes

### Pattern 6: Meeting Action Items
User provides meeting notes → Extract decisions and tasks → Create action items list with owners

## Troubleshooting

**Issue:** Slide appears empty in PDF
**Solution:** Check padding values. Reduce padding, adjust spacing, ensure content fits within 720px height.

**Issue:** Logo not displaying
**Solution:** Verify logo was copied to project directory. Use absolute path in HTML.

**Issue:** Content seems incomplete
**Solution:** Flag with `[MISSING INFO]` rather than guessing. Ask user for clarification if critical.

**Issue:** Presentation exceeds height limit
**Solution:** Reduce font sizes, decrease spacing, condense content, or split into additional slides.

**Issue:** Too much conversational filler in output
**Solution:** Apply stricter filtering. Remove phrases like "I think," "maybe," "um," "uh," "let's try."

**Issue:** Procedures lack clarity
**Solution:** Convert to imperative voice. Use action verbs. Add "CRITICAL" prefix to important steps.

## Resources

- **Master Knowledge Source Format:** `references/master-knowledge-source-format.md` - Complete schema for structured learning modules
- **Presentation Guidelines:** `references/presentation-guidelines.md` - Detailed presentation design and creation guidelines

## [Additional Markdown]

### master-knowledge-source-format.md

# Master Knowledge Source Format

This format is used for extracting structured learning content from raw transcripts, meeting notes, and training sessions.

## Purpose

Transform unstructured, raw verbal data (transcripts, meeting notes, shadowing sessions, training recordings) into structured, pedagogical learning assets that can be used to generate interactive websites, slide decks, training manuals, and documentation.

## Core Principles

1. **No Preamble/Postscript:** Output ONLY the structured content. No introduction, summary of what was done, or conclusion.
2. **Objectivity:** Remove all subjective conversational filler ("I think," "Maybe," "Let's try," "um," "uh"). Convert into imperative, authoritative instructions.
3. **Format:** Use strict Markdown.
4. **Unknowns:** If a process seems incomplete in the transcript, flag it with `[MISSING INFO]` rather than hallucinating the rest of the step.

## Processing Method

Apply **Chain of Thought processing**:
1. Read the entire transcript to understand the macro-context
2. Isolate specific distinct topics
3. Extract facts, steps, and definitions
4. Format into the schema below

## Output Schema

Each transcript should produce a structured **Learning Module** containing:

### 1. Module Metadata
A concise title and a 1-sentence learning objective.

**Format:**
```markdown
# Module Metadata
**Topic:** [Concise topic name]
**Objective:** [Single sentence describing what learner will be able to do]
```

### 2. Key Terminology
A definition list of any acronyms, proprietary software names, or industry jargon mentioned.

**Format:**
```markdown
## Key Terminology
* **[Term]:** [Clear, concise definition]
* **[Acronym]:** [Full expansion and meaning]
```

### 3. Standard Operating Procedures (SOPs)
Convert narrative explanations into numbered, step-by-step instructions. Use "Action > Result" format.

**Format:**
```markdown
## Standard Operating Procedures (SOPs)
**Procedure: [Procedure Name]**
1. [Action step with clear imperative verb]
2. [Next action step]
3. **CRITICAL:** [Highlight critical steps with bold prefix]
4. [Continue with remaining steps]
```

### 4. Critical Nuances
Extract specific advice given during shadowing (e.g., "Don't click X until Y happens," or "Clients usually ask about Z here").

**Format:**
```markdown
## Critical Nuances
* **Warning:** [Specific warning or caution]
* **Consequence:** [What happens if warning is ignored]
* **Best Practice:** [Recommended approach or tip]
* **Context:** [When/why this matters]
```

### 5. Assessment Data
Create 3-5 multiple-choice questions based *strictly* on the transcript content to be used for interactive quizzes later.

**Format:**
```markdown
## Assessment Data
**Q1: [Question text]**
A) [Option A]
B) [Option B]
C) [Option C]
D) [Option D]
**Correct Answer:** [Letter]

**Q2: [Next question]**
[Continue format...]
```

## Example

**Input:** "Okay, so when you're in the CRM, um, specifically Salesforce, you don't want to just hit save immediately. You gotta check the 'Active' box first. If you don't, the account goes into a dormant state and IT has to fix it, which takes days. So, click 'Edit', find the 'Active' checkbox, tick it, and then hit 'Save'. Oh, and BDR stands for Business Development Rep, they usually own these leads."

**Output:**
```markdown
# Module Metadata
**Topic:** Salesforce Account Activation
**Objective:** Learn the correct procedure for saving active accounts to prevent data dormancy.

## Key Terminology
* **CRM:** Salesforce (Customer Relationship Management system).
* **Dormant State:** A locked account status requiring IT intervention to resolve.
* **BDR:** Business Development Representative (Owner of leads).

## Standard Operating Procedures (SOPs)
**Procedure: Saving an Account**
1. Navigate to the specific Account page.
2. Click the **Edit** button.
3. Locate the **Active** checkbox.
4. **CRITICAL:** Ensure the **Active** checkbox is ticked *before* saving.
5. Click **Save**.

## Critical Nuances
* **Warning:** Failing to check "Active" before saving triggers a "Dormant State."
* **Consequence:** Dormant states require IT intervention and have a multi-day resolution time.

## Assessment Data
**Q1: What happens if you save an account without checking the 'Active' box?**
A) The BDR is notified.
B) The account becomes Dormant and requires IT fix.
C) The page refreshes automatically.
D) Nothing, it saves as a draft.
**Correct Answer:** B
```

### presentation-guidelines.md

# Professional Presentation Guidelines

## Overview

Create professional, clean presentations that communicate training content clearly and effectively. These guidelines support creating presentations for any organization with customizable branding.

## Presentation Structure

### Standard Slide Deck Structure (12 slides max by default)

1. **Title Slide** - Topic introduction with metadata
2. **Definition/Overview** - What is the concept?
3. **Step-by-Step Content** - Core instructional slides (typically 4-6 steps)
4. **Critical Success Factors** - Key principles for effectiveness
5. **Common Pitfalls** - Mistakes to avoid
6. **Key Takeaways** - Summary checklist
7. **Closing Slide** - Final thought and branding

## Design Standards

### Visual Style

**Clean, Professional Design:**
- Clear grid systems
- Strong typography hierarchy
- Minimal decoration
- Ample white space
- Geometric accents (lines, simple shapes) used sparingly

**Prohibited Elements:**
- Excessive rounded corners
- Heavy shadows or 3D effects
- CSS animations or transitions (for HTML slides)
- Inline SVG code (use image files instead)
- Cluttered or busy layouts

### Branding Integration

**Logo Placement:**
- Content slides: Top-right corner (120-140px width)
- Title/Closing slides: Top-left or top-right (180-200px width)
- Always use absolute paths in HTML

**Brand Colors:**
- Ask user for primary brand color if not provided
- Use brand color for: header accents, key metrics, highlights, chart elements
- Maintain 60-30-10 rule: 60% neutral, 30% secondary, 10% brand accent

**Typography:**
- Use professional web fonts (Inter, Roboto, Open Sans, Montserrat)
- Maintain clear hierarchy with size and weight
- Ensure readability with sufficient contrast

### Color Application

**Recommended Neutral Palette:**
- Background: `#F2F2F2` or `#FFFFFF` (light grey or white)
- Text: `#1A1A1A` or `#2C2C2C` (near black)
- Secondary text: `#333333`, `#555555`, `#666666`
- Dark panels: `#1A1A1A` or `#2C2C2C` (for contrast sections)

**Color Usage Rules:**
- Use at most 2-3 colors per slide
- Ensure sufficient contrast for readability (WCAG AA minimum)
- Apply colors consistently throughout presentation
- Reserve brand color for emphasis and key information

### Typography Hierarchy

**Recommended Sizes:**
- Title slide main heading: 72-96px, weight 900
- Slide headers: 42-48px, weight 700-900
- Body text: 18-24px, weight 400-500
- Labels/captions: 14-18px, weight 600-700
- Large decorative numbers: 180-240px, weight 900

## Layout Patterns

### Title Slide Layout
- Large title (72-96px)
- Subtitle or description
- Metadata (module info, date, presenter)
- Optional accent bar or geometric element
- Logo placement
- Clean, uncluttered design

### Content Slide Layouts

**Three-Column Grid:**
- Column 1: Large step number or icon
- Column 2: Main content (instructions, metrics)
- Column 3: Insight/example panel (optional contrast background)

**Two-Column Split:**
- Left: Logic/formulas/steps
- Right: Examples/calculations or visual element

**Full-Width with Sections:**
- Header with accent underline
- Multiple content sections with clear hierarchy
- Visual dividers between sections

### Data Visualization

**Chart Guidelines:**
- Use Chart.js or similar libraries for standard charts
- Apply brand color for primary data
- Use neutral colors for secondary data
- Include clear labels and legends
- Ensure charts are readable at presentation size

**Example HTML structure:**
```html
<div style="height: 200px; max-width: 600px;">
    <canvas id="myChart"></canvas>
</div>
```

## Content Guidelines

### Writing Style

- **Imperative voice:** "Navigate to...", "Click...", "Set..."
- **Concise bullets:** Maximum 3-4 main points per slide
- **Clear hierarchy:** Use bold for emphasis, not decoration
- **Action-oriented:** Focus on what to do, not just what to know

### Information Density

- **Title slide:** Minimal text, strong visual presence
- **Content slides:** Balanced text and white space (aim for 40% white space)
- **Summary slides:** Checklist format with check marks (✓) or bullets

### Critical Elements to Include

1. **Step Numbers:** Large, prominent, consistent styling
2. **Action Items:** Clear, numbered lists with arrows (→) or bullets
3. **Warnings/Alerts:** Highlighted boxes with distinct styling
4. **Examples:** Real scenarios in contrasting panels
5. **Takeaways:** Summarized as actionable checklist items

## Technical Requirements (for HTML Slides)

### HTML Structure

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>[Slide Title]</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;900&display=swap" rel="stylesheet">
    <style>
        /* Styles here */
    </style>
</head>
<body>
    <div class="slide-container">
        <!-- Content here -->
    </div>
</body>
</html>
```

### Critical CSS Rules

**Slide Container:**
```css
.slide-container {
    width: 1280px;
    min-height: 720px;
    background-color: #F2F2F2;
    position: relative;
    overflow: hidden;
    padding: 80px 100px 60px;
    display: flex;
    flex-direction: column;
}
```

**Key Constraints:**
- Use `min-height` not `height` to prevent overflow
- Avoid excessive `padding-bottom` (can cause rendering issues)
- Use `padding-top` for vertical spacing
- Minimize CSS on body tag
- Avoid `position: absolute` for main content containers

## Workflow

1. **Gather brand assets** - Logo, colors, fonts (if provided by user)
2. **Initialize presentation** using `slide_initialize` tool
3. **Create outline** with all slide IDs and summaries
4. **Copy assets** to project directory (logo, images)
5. **Edit slides one by one** using `slide_edit` tool
6. **Present** using `slide_present` tool when complete
7. **Export to PDF** using `manus-export-slides` utility if requested

## Quality Checklist

Before presenting, verify:
- [ ] Logo appears on all slides (if provided)
- [ ] Brand colors used consistently
- [ ] All slides fit within 720px height
- [ ] Typography hierarchy is clear
- [ ] No prohibited design elements used
- [ ] Content is factual and based on source material
- [ ] Charts and visualizations are properly labeled
- [ ] Sufficient white space and readability
- [ ] Consistent styling across all slides


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tomstools11",
  "slug": "transcript-to-content",
  "displayName": "Transcript to Content",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769457795412,
    "commit": "https://github.com/clawdbot/skills/commit/f891b729011576c49270ae60ed0ce3d1bbc1c0c6"
  },
  "history": []
}
```

