---
name: treelisty
description: Hierarchical project decomposition and planning. Use when breaking down complex projects, structuring information, planning multi-step workflows, or organizing any nested hierarchy. Supports 21 specialized patterns (WBS, GTD, Philosophy, Sales, Film, etc.) and exports to JSON, Markdown, and Mermaid diagrams.
license: Apache-2.0
metadata:
  author: prairie2cloud
  version: "1.0.0"
  openclaw:
    requires:
      bins: ["node"]
---

# TreeListy Skill

TreeListy is your hierarchical decomposition engine. When you need to break down a complex topic, plan a project, or structure information in a tree format, use TreeListy.

## When to Use This Skill

Use TreeListy when:
- **Decomposing complex tasks** — Break a large goal into phases, items, and actionable tasks
- **Project planning** — Create WBS, roadmaps, or strategic plans with proper hierarchy
- **Structuring analysis** — Organize arguments (philosophy), dialogues, or knowledge bases
- **Content organization** — Plan books, courses, theses, or event schedules
- **Visual documentation** — Generate Mermaid diagrams for any hierarchical structure

## Quick Start

```bash
# List available patterns
node scripts/treelisty-cli.js patterns

# Create a structured decomposition
node scripts/treelisty-cli.js decompose --pattern wbs --input "Build a mobile app"

# Export to Mermaid diagram
node scripts/treelisty-cli.js export --input tree.json --format mermaid
```

## The 21 Patterns

| Pattern | Icon | Best For |
|---------|------|----------|
| `generic` | 📋 | General projects, default structure |
| `sales` | 💼 | Sales pipelines, quarterly deals |
| `thesis` | 🎓 | Academic papers, dissertations |
| `roadmap` | 🚀 | Product roadmaps, feature planning |
| `book` | 📚 | Books, novels, screenplay structure |
| `event` | 🎉 | Event planning, conferences |
| `fitness` | 💪 | Training programs, workout plans |
| `strategy` | 📊 | Business strategy, OKRs |
| `course` | 📖 | Curricula, lesson plans |
| `film` | 🎬 | AI video production (Sora, Veo) |
| `veo3` | 🎥 | Google Veo 3 workflows |
| `sora2` | 🎬 | OpenAI Sora 2 workflows |
| `philosophy` | 🤔 | Philosophical arguments, dialogues |
| `prompting` | 🧠 | Prompt engineering libraries |
| `familytree` | 👨‍👩‍👧‍👦 | Genealogy, family history |
| `dialogue` | 💬 | Debate analysis, rhetoric |
| `filesystem` | 💾 | File/folder organization |
| `gmail` | 📧 | Email workflows |
| `knowledge-base` | 📚 | Document corpora, RAG prep |
| `capex` | 💰 | Capital expenditure, investor pitches |
| `freespeech` | 🎙️ | Voice capture pattern analysis |
| `lifetree` | 🌳 | Biographical timelines |
| `custom` | ✏️ | Define your own level names |

## Commands

### `patterns` — Discover available patterns

```bash
# List all patterns
node scripts/treelisty-cli.js patterns

# Get details for a specific pattern
node scripts/treelisty-cli.js patterns --name philosophy

# Get full JSON schema
node scripts/treelisty-cli.js patterns --name philosophy --detail
```

### `decompose` — Create structured trees

Takes text input (topic, outline, or structured text) and applies a pattern template.

```bash
# Simple topic
node scripts/treelisty-cli.js decompose \
  --pattern roadmap \
  --input "Q1 Product Roadmap for AI Assistant" \
  --format json

# From structured input (markdown headers, indented lists)
echo "# Marketing Campaign
## Research Phase
- Market analysis
- Competitor review
## Execution Phase
- Content creation
- Launch ads" | node scripts/treelisty-cli.js decompose --pattern strategy --format json

# Output as Mermaid
node scripts/treelisty-cli.js decompose \
  --pattern wbs \
  --input "Website Redesign Project" \
  --format mermaid
```

**Options:**
- `--pattern <key>` — Pattern to apply (default: generic)
- `--input <text|file>` — Topic text, file path, or stdin
- `--name <name>` — Override root node name
- `--depth <1-4>` — Maximum tree depth
- `--format <fmt>` — Output: json, markdown, mermaid

### `export` — Convert trees to other formats

```bash
# To Markdown
node scripts/treelisty-cli.js export --input tree.json --format markdown

# To Mermaid diagram
node scripts/treelisty-cli.js export --input tree.json --format mermaid

# To CSV
node scripts/treelisty-cli.js export --input tree.json --format csv

# To checklist
node scripts/treelisty-cli.js export --input tree.json --format checklist
```

**Formats:** json, markdown, mermaid, csv, checklist, html

### `validate` — Check tree quality

```bash
# Human-readable report
node scripts/treelisty-cli.js validate --input tree.json

# JSON report
node scripts/treelisty-cli.js validate --input tree.json --format json
```

Returns:
- Quality score (0-100)
- Structure analysis (node counts, depth, balance)
- Issues (errors, warnings, suggestions)
- Pattern compliance check

### `push` — Send to live TreeListy (optional)

If the user has TreeListy open in their browser with MCP bridge enabled:

```bash
node scripts/treelisty-cli.js push \
  --input tree.json \
  --port 3456
```

This displays the tree in TreeListy's visual canvas for interactive exploration.

## Tree Data Model

Trees follow this structure:

```json
{
  "id": "n_abc12345",
  "treeId": "tree_xyz78901",
  "name": "Project Name",
  "type": "root",
  "pattern": "roadmap",
  "icon": "🚀",
  "description": "Optional description",
  "expanded": true,
  "children": [
    {
      "name": "Phase 1",
      "type": "phase",
      "items": [
        {
          "name": "Feature A",
          "type": "item",
          "patternType": "Core Feature",
          "subtasks": [
            {
              "name": "Implement login",
              "type": "subtask"
            }
          ]
        }
      ]
    }
  ]
}
```

**Hierarchy:** Root → Phases (children) → Items (items) → Subtasks (subtasks)

Each pattern adds custom fields. For example, `roadmap` adds `storyPoints`, `userImpact`, `technicalRisk`.

## Workflow Example

1. **Agent receives complex task** from user

2. **Decompose with appropriate pattern:**
   ```bash
   node scripts/treelisty-cli.js decompose \
     --pattern wbs \
     --input "Build an e-commerce platform with user auth, product catalog, shopping cart, and checkout" \
     --format json > project.json
   ```

3. **Validate the structure:**
   ```bash
   node scripts/treelisty-cli.js validate --input project.json
   ```

4. **Export for user consumption:**
   ```bash
   node scripts/treelisty-cli.js export --input project.json --format mermaid
   ```

5. **Share the Mermaid diagram** in response to user.

## No AI Tokens Used

All TreeListy operations are local pattern transformations. Zero API calls, zero token cost. The skill structures your content using 21 battle-tested hierarchical templates.

## Learn More

- Full pattern reference: `references/PATTERNS.md`
- TreeListy visual app: https://treelisty.com
- Source: https://github.com/prairie2cloud/treelisty

## [Additional Markdown]

### README.md

# TreeListy Skill for OpenClaw

Hierarchical decomposition and project planning for OpenClaw agents. Zero token cost — all operations are local pattern transforms.

## Installation

```bash
# Clone or download to your OpenClaw skills directory
git clone https://github.com/prairie2cloud/treelisty-openclaw-skill.git ~/.openclaw/skills/treelisty

# Install dependencies
cd ~/.openclaw/skills/treelisty && npm install
```

## Quick Start

```bash
# List all 21 patterns
node scripts/treelisty-cli.js patterns

# Decompose a topic
node scripts/treelisty-cli.js decompose --pattern roadmap --input "Build a SaaS product" --format json

# Export to Mermaid diagram
node scripts/treelisty-cli.js export --input tree.json --format mermaid
```

## Commands

| Command | Description |
|---------|-------------|
| `patterns` | List all 21 hierarchical patterns |
| `decompose` | Convert text/outline to structured tree JSON |
| `export` | Convert tree to Markdown/Mermaid/CSV/HTML |
| `validate` | Quality scoring and pattern compliance |
| `push` | Send to live TreeListy instance (optional) |

## Patterns

21 specialized patterns for different domains:

- **📋 generic** — Universal project structure
- **🚀 roadmap** — Product feature planning
- **💼 sales** — Sales pipeline tracking
- **🎓 thesis** — Academic writing
- **📚 book** — Novel/screenplay structure
- **🎉 event** — Event planning
- **📊 strategy** — Business strategy
- **📖 course** — Educational curricula
- **🎬 film** — AI video production
- **🤔 philosophy** — Philosophical arguments
- **🧠 prompting** — Prompt engineering
- **💰 capex** — Capital expenditure / investor pitch
- And 11 more...

See `references/PATTERNS.md` for full documentation.

## Example Output

```mermaid
flowchart TB
    N0([🚀 Q1 Product Launch])
    N1[Research]
    N0 --> N1
    N2(Market analysis)
    N1 --> N2
    N3(Competitor review)
    N1 --> N3
    N4[Development]
    N0 --> N4
    N5(Core features)
    N4 --> N5
```

## Security

- No API keys required
- No external network calls (except optional `push` to localhost)
- No data collection or telemetry
- Apache-2.0 licensed

## Requirements

- Node.js 18+
- No other dependencies (ws only for optional push)

## Links

- [TreeListy Web App](https://treelisty.com)
- [Full Pattern Reference](references/PATTERNS.md)
- [SKILL.md](SKILL.md) — OpenClaw skill manifest

## License

Apache-2.0 — Prairie2Cloud LLC

### references/PATTERNS.md

# TreeListy Pattern Reference

Complete reference for all 21 TreeListy patterns. Each pattern provides:
- **4-level hierarchy** with domain-specific naming
- **Custom fields** relevant to the domain
- **Type classifications** for categorizing nodes
- **Phase templates** for common breakdowns

---

## 📋 generic — Generic Project

**Use for:** General projects, default structure, anything that doesn't fit another pattern.

**Levels:** Project → Phase → Item → Task

**Phase Templates:** Pre-Seed, Seed, Build

**Types:** Land, Engineering, Equipment, Infrastructure, Corporate, Professional, Contingency

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| cost | number | Budget allocated for this item |
| alternateSource | text | Backup vendor or alternative solution |
| leadTime | text | Procurement/delivery timeline |

---

## 💼 sales — Sales Pipeline

**Use for:** Sales tracking, deal management, quarterly pipelines.

**Levels:** Pipeline → Quarter → Deal → Action

**Phase Templates:** Q1, Q2, Q3, Q4

**Types:** Inbound Lead, Outbound Prospect, Partnership, Account Expansion, Renewal, Upsell, Cross-sell, Enterprise Deal

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| dealValue | number | Potential revenue |
| expectedCloseDate | date | Target close date |
| leadSource | text | Lead origin |
| contactPerson | text | Main decision maker |
| stageProbability | number | Likelihood of closing (0-100) |
| competitorInfo | textarea | Other vendors |

---

## 🎓 thesis — Academic Writing

**Use for:** Dissertations, academic papers, research documents.

**Levels:** Thesis → Chapter → Section → Point

**Phase Templates:** Introduction, Body, Conclusion

**Types:** Literature Review, Methodology, Analysis, Discussion, Theory, Evidence, Argument, Conclusion

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| wordCount | number | Current word count |
| targetWordCount | number | Goal word count |
| draftStatus | select | Outline / First Draft / Revision / Final |
| citations | textarea | Key sources |
| keyArgument | textarea | Central claim |
| evidenceType | select | Empirical / Theoretical / Mixed / N/A |

---

## 🚀 roadmap — Product Roadmap

**Use for:** Product planning, feature roadmaps, sprint organization.

**Levels:** Product → Quarter → Feature → Story

**Phase Templates:** Q1, Q2, Q3, Q4

**Types:** Core Feature, Enhancement, Bug Fix, Technical Debt, Research/Spike, Platform, Integration, UX Improvement

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| storyPoints | number | Effort estimate (Fibonacci) |
| engineeringEstimate | text | Time estimate |
| userImpact | select | High / Medium / Low |
| technicalRisk | select | Low / Medium / High / Unknown |
| featureFlag | text | Flag for gradual rollout |

---

## 📚 book — Book Writing

**Use for:** Novels, non-fiction books, screenplays.

**Levels:** Book → Part → Chapter → Scene

**Phase Templates:** Act I, Act II, Act III

**Types:** Narrative, Dialogue, Description, Action, Reflection, Transition, Climax, Exposition

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| wordCount | number | Current word count |
| targetWordCount | number | Goal word count |
| draftStatus | select | Outline / First Draft / Revision / Final |
| povCharacter | text | Point-of-view character |
| sceneSetting | textarea | Location, time, mood |
| plotFunction | select | Setup / Conflict / Resolution / Transition |

---

## 🎉 event — Event Planning

**Use for:** Conferences, parties, corporate events, weddings.

**Levels:** Event → Stage → Activity → Task

**Phase Templates:** Pre-Event, Event Day, Post-Event

**Types:** Logistics, Catering, Entertainment, Venue, Marketing, Registration, Follow-up, AV/Tech

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| budget | number | Budget for activity |
| vendor | text | External vendor |
| bookingDeadline | date | Last date to book |
| guestCount | number | Expected attendees |
| location | text | Venue location |
| responsiblePerson | text | Team member |

---

## 💪 fitness — Fitness Program

**Use for:** Training programs, workout plans, athletic periodization.

**Levels:** Program → Phase → Workout → Exercise

**Phase Templates:** Foundation, Build, Peak

**Types:** Strength Training, Cardio, Flexibility, Recovery, Nutrition, Assessment, Conditioning, Mobility

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| sets | number | Number of sets |
| reps | text | Repetitions per set |
| duration | text | Time for exercise |
| intensity | select | Light / Moderate / High / Max |
| equipment | text | Required equipment |
| formCues | textarea | Technique reminders |
| restPeriod | text | Rest between sets |

---

## 📊 strategy — Strategic Plan

**Use for:** Business strategy, OKRs, strategic initiatives.

**Levels:** Strategy → Pillar → Initiative → Action

**Phase Templates:** Planning, Execution, Review

**Types:** Market Expansion, Operational Excellence, Financial, HR, Technology, Risk Management, Innovation, Customer Experience

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| investment | number | Capital investment |
| keyMetric | text | Success measurement |
| targetValue | text | Goal to achieve |
| responsibleExecutive | text | Executive sponsor |
| strategicTheme | select | Growth / Efficiency / Innovation / Transformation / Risk Mitigation |
| riskLevel | select | Low / Medium / High |

---

## 📖 course — Course Design

**Use for:** Educational curricula, training programs, lesson planning.

**Levels:** Course → Unit → Lesson → Exercise

**Phase Templates:** Beginning, Middle, Advanced

**Types:** Lecture, Lab/Practical, Discussion, Assessment, Reading, Project, Workshop, Field Work

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| learningObjectives | textarea | Expected outcomes |
| duration | text | Class time needed |
| difficultyLevel | select | Beginner / Intermediate / Advanced |
| prerequisites | textarea | Prior knowledge |
| assessmentType | select | Quiz / Assignment / Project / Discussion / Exam / None |
| resourcesNeeded | textarea | Required materials |
| homework | textarea | Out-of-class work |

---

## 🎬 film — AI Video Production

**Use for:** AI video projects using Sora, Veo, Runway, Pika, etc.

**Levels:** Film → Act → Scene → Shot

**Phase Templates:** Act I - Setup, Act II - Conflict, Act III - Resolution

**Types:** Establishing Shot, Character Introduction, Dialogue Scene, Action Sequence, Montage, Transition, Climax, Resolution

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| aiPlatform | select | Sora / Veo 3 / Runway Gen-3 / Pika 2.0 / Kling AI / Luma / Haiper |
| videoPrompt | textarea | Text-to-video prompt |
| visualStyle | select | Photorealistic / Cinematic / Documentary / Anime / Pixar 3D / Noir |
| duration | select | 2s / 4s / 6s / 10s / 20s / Extended |
| aspectRatio | select | 16:9 / 9:16 / 1:1 / 2.39:1 / 4:3 |
| cameraMovement | select | Static / Pan / Dolly / Tracking / Crane / Handheld / Orbiting |
| motionIntensity | select | Minimal / Subtle / Moderate / Dynamic / Intense |
| lightingMood | select | Golden Hour / Overcast / Night / Neon / Dramatic / Studio |
| iterationNotes | textarea | Generation insights |

---

## 🤔 philosophy — Philosophy

**Use for:** Philosophical arguments, Socratic dialogues, treatises.

**Levels:** Dialogue → Movement → Claim → Support

**Phase Templates:** Opening Question, First Definition, Refutation, Second Attempt, Deeper Inquiry, Resolution

**Types:** Question, Definition, Refutation/Elenchus, Premise, Conclusion, Objection, Response, Example, Analogy, Distinction, Paradox, Thought Experiment, Aporia

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| speaker | text | Who makes this claim |
| argumentType | select | Deductive / Inductive / Abductive / Dialectical / Reductio / Socratic Elenchus |
| validity | select | Valid / Invalid / Sound / Unsound / Uncertain |
| keyTerms | text | Central concepts |
| premise1 | textarea | First premise |
| premise2 | textarea | Second premise |
| conclusion | textarea | Logical conclusion |
| objection | textarea | Main counterargument |
| response | textarea | Defense/reply |
| textualReference | text | Stephanus number or citation |
| philosophicalSchool | select | Pre-Socratic / Platonic / Aristotelian / Stoic / Epicurean / Skeptic / Neoplatonic / Medieval / Modern / Contemporary |

---

## 🧠 prompting — Prompt Engineering

**Use for:** Prompt libraries, AI instruction design, prompt testing.

**Levels:** Prompt Library → Category → Prompt → Test Case

**Phase Templates:** Customer Support, Content Generation, Data Analysis, Code Assistance, Research, Creative Writing

**Types:** Task Instruction, Few-Shot Examples, Chain-of-Thought, Structured Output, XML-Guided, Prefill-Guided, Production-Ready, Experimental

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| systemPrompt | textarea | AI role and behavior (required) |
| userPromptTemplate | textarea | Main instruction (required) |
| fewShotExamples | textarea | 2-3 examples |
| outputFormat | textarea | Expected structure |
| chainOfThought | textarea | Step-by-step reasoning |
| modelTarget | select | Claude 3.5 Sonnet / Claude 3 Opus / GPT-4o / GPT-4 Turbo / Gemini Pro |
| temperature | number | Creativity level (0-1) |
| testResults | textarea | Performance metrics |
| testStatus | select | Draft / Testing / Validated / Production / Deprecated |

---

## 👨‍👩‍👧‍👦 familytree — Family Tree

**Use for:** Genealogy, family history documentation.

**Levels:** Family → Generation → Person → Event

**Phase Templates:** Self/Siblings, Parents, Grandparents, Great-Grandparents

**Types:** Paternal Line, Maternal Line, Spouse, Biological, Adopted, Step-Family, Foster, Half-Sibling

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| fullName | text | Complete name |
| maidenName | text | Birth surname |
| gender | select | Male / Female / Other / Unknown |
| birthDate | date | Date of birth |
| birthPlace | text | City, state, country |
| livingStatus | select | Living / Deceased / Unknown |
| deathDate | date | Date of death |
| deathPlace | text | Place of death |
| marriageDate | date | Marriage date |
| spouseName | text | Spouse name |
| occupation | text | Career |
| photoURL | text | Photo link |
| dnaInfo | textarea | DNA test results |
| sources | textarea | Documents, certificates |

---

## 💬 dialogue — Dialogue & Rhetoric

**Use for:** Debate analysis, conversation mapping, rhetoric study.

**Levels:** Conversation → Speaker → Statement → Point

**Phase Templates:** Speaker A, Speaker B, Speaker C, Moderator

**Types:** Logical Argument, Emotional Appeal (Pathos), Ethical Appeal (Ethos), Statistical Evidence, Anecdotal Evidence, Rhetorical Question, Counterargument, Deflection/Dodge, Concession/Agreement

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| speaker | text | Who is making this statement |
| verbatimQuote | textarea | Exact words |
| rhetoricalDevice | select | Logos / Pathos / Ethos / Kairos / Metaphor / Anaphora / Rhetorical Question |
| logicalStructure | textarea | Premises and conclusion |
| fallaciesPresent | textarea | Logical fallacies |
| hiddenMotivation | textarea | Unstated goals |
| emotionalTone | select | Calm / Passionate / Angry / Defensive / Confident / Hesitant / Sarcastic |
| counterargument | textarea | Strongest rebuttal |
| evidenceQuality | select | Strong / Moderate / Weak / None / Misleading |
| effectivenessRating | number | Persuasiveness (1-10) |

---

## 💾 filesystem — File System

**Use for:** File organization, folder structure planning, drive mapping.

**Levels:** Drive → Folder → File/Folder → File

**Phase Templates:** Documents, Downloads, Desktop, Pictures, Videos, Projects

**Types:** Folder, PDF, Word Doc, Spreadsheet, Presentation, Text File, Image, Video, Audio, Code, Archive, Executable

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| fileSize | number | Size in bytes |
| fileExtension | text | File type |
| filePath | text | Complete path |
| dateModified | datetime | Last modification |
| fileOwner | text | Owner email |
| permissions | select | Read Only / Read/Write / Owner / Admin |
| driveType | select | Local / Google Drive / OneDrive / Dropbox / iCloud / S3 |
| isFolder | checkbox | Is this a folder |

*Note: This pattern supports flexible depth (unlimited nesting).*

---

## 📧 gmail — Email Workflow

**Use for:** Email campaign planning, inbox organization, email analysis.

**Levels:** Inbox/Campaign → Label/Stage → Thread → Message

**Phase Templates:** Inbox, Sent, Important, Archive

**Types:** Cold Outreach, Newsletter, Response, Follow-up, Internal Update, Transactional

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| recipientEmail | text | Primary recipient |
| subjectLine | text | Email subject |
| emailBody | textarea | Main content |
| sendDate | date | When sent/received |
| status | select | Draft / Ready / Sent / Replied / Archived |
| threadId | text | Gmail thread ID |
| messageCount | number | Messages in thread |

---

## 📚 knowledge-base — Knowledge Base

**Use for:** Document corpora, RAG preparation, knowledge management.

**Levels:** Knowledge Base → Source → Section → Chunk

**Phase Templates:** Documents, Web Pages, Notes, Research

**Types:** PDF Document, Web Page, Plain Text, Markdown, Personal Note, Research Paper, Article, Transcript

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| sourceUrl | text | Original source |
| sourceType | select | PDF / Web Page / Plain Text / Markdown / Note / Paper |
| importDate | date | When imported |
| author | text | Content author |
| wordCount | number | Total words |
| chunkIndex | number | Position in document |
| relevanceScore | number | How relevant (0-100) |
| tags | text | Keywords |

---

## 💰 capex — CAPEX / Angel Pitch

**Use for:** Capital expenditure planning, investor pitch decks, fundraising structures.

**Levels:** Project → Funding Phase → Investment → Deliverable

**Phase Templates:** Seed, Series A, Series B

**Types:** Equipment, Infrastructure, Validation, Development, Milestone, Risk Mitigation, Working Capital, Personnel

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| cost | number | Capital expenditure |
| risk | text | Primary risk |
| mitigation | text | Risk mitigation strategy |
| valuationImpact | text | How this affects valuation |
| leadTime | text | Time to complete |

---

## 🎙️ freespeech — Free Speech

**Use for:** Voice transcription analysis, stream-of-consciousness capture, psychological pattern detection.

**Levels:** Session → Theme → Pattern → Evidence

**Phase Templates:** Surface Themes, Hidden Patterns, Contradictions, Silences, Recurring Structures

**Types:** Repetition, Emotional Weight, Contradiction, Avoidance, Implicit Belief, Named Entity, Sentence Structure

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| frequency | number | Times pattern appeared |
| emotionalIntensity | select | Low / Medium / High / Peak |
| quotedText | textarea | Verbatim speech |
| insight | textarea | Psychological interpretation |

---

## 🌳 lifetree — LifeTree

**Use for:** Biographical timelines, life stories, memoir planning.

**Levels:** Life → Decade → Event → Detail

**Phase Templates:** Auto-generated from birth year

**Types:** Birth, Family, Education, Career, Relationship, Residence/Move, Health, Milestone, Loss, Travel, Achievement, Memory/Story

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| eventDate | text | Natural language date |
| age | number | Auto-calculated |
| location | text | Event location |
| people | text | People involved |
| emotion | select | Joyful / Proud / Bittersweet / Difficult / Routine / Milestone |
| source | text | Who contributed memory |
| confidence | select | Exact / Approximate / Family legend |
| mediaUrl | text | Photo/document link |

*Special: Requires birth year, supports death year, auto-generates decade phases.*

---

## ✏️ custom — Custom Names

**Use for:** When none of the above fit. Define your own level names.

**Levels:** Level 0 → Level 1 → Level 2 → Level 3 (customizable)

**Phase Templates:** None (user-defined)

**Types:** None (user-defined)

**Fields:** None (user-defined)

---

## Pattern Selection Guide

| If you're doing... | Use this pattern |
|-------------------|------------------|
| General project planning | `generic` |
| Product feature planning | `roadmap` |
| Sales tracking | `sales` |
| Writing a book or screenplay | `book` |
| Academic paper | `thesis` |
| Event/conference planning | `event` |
| Business strategy | `strategy` |
| Training/lesson planning | `course` |
| AI video production | `film`, `veo3`, `sora2` |
| Philosophical analysis | `philosophy` |
| Prompt library management | `prompting` |
| Family history | `familytree` |
| Debate/rhetoric analysis | `dialogue` |
| File organization | `filesystem` |
| Email workflows | `gmail` |
| Knowledge base / RAG | `knowledge-base` |
| Fundraising / CapEx | `capex` |
| Voice pattern analysis | `freespeech` |
| Life story / biography | `lifetree` |
| Something unique | `custom` |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "prairie2cloud",
  "slug": "treelisty-openclaw-skill",
  "displayName": "TreeListy",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770128658704,
    "commit": "https://github.com/clawdbot/skills/commit/677bc41e790a30e93a92f784daaa696adb825b32"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "treelisty-openclaw-skill",
  "version": "1.0.0",
  "description": "TreeListy hierarchical decomposition skill for OpenClaw agents",
  "license": "Apache-2.0",
  "author": "Prairie2Cloud LLC",
  "main": "scripts/treelisty-cli.js",
  "bin": {
    "treelisty": "scripts/treelisty-cli.js"
  },
  "dependencies": {
    "ws": "^8.16.0"
  }
}
```

### scripts/decompose.js

```javascript
/**
 * TreeListy Decomposition Engine
 * Applies hierarchical patterns to structure content
 *
 * Copyright (c) 2024-2026 Prairie2Cloud LLC
 * Licensed under Apache-2.0
 */

const { getPattern } = require('./patterns');

/**
 * Generate a short unique ID
 */
function generateId() {
  return 'n_' + Math.random().toString(16).substr(2, 8);
}

/**
 * Generate tree-level ID
 */
function generateTreeId() {
  return 'tree_' + Math.random().toString(16).substr(2, 8);
}

/**
 * Create a node with standard structure
 */
function createNode(name, level, type = null, patternKey = 'generic') {
  const pattern = getPattern(patternKey);
  const levelNames = ['root', 'phase', 'item', 'subtask'];

  return {
    id: generateId(),
    nodeGuid: generateId(),
    name,
    type: levelNames[level] || 'item',
    patternType: type,
    description: '',
    expanded: true,
    children: level === 0 ? [] : undefined,
    items: level === 1 ? [] : undefined,
    subtasks: level === 2 ? [] : undefined
  };
}

/**
 * Parse input text into hierarchical structure
 * Supports multiple formats:
 * - Plain text (one item per line)
 * - Indented lists (spaces/tabs indicate depth)
 * - Numbered lists (1. 1.1 1.1.1 format)
 * - Markdown headers (# ## ### ####)
 *
 * Hierarchy mapping:
 * - # = root (depth 0)
 * - ## = phase (depth 1)
 * - - bullet under ## = item (depth 2)
 * - ### or indented bullet = subtask (depth 3)
 */
function parseInput(input) {
  const lines = input.split('\n').filter(line => line.trim());
  const items = [];

  // Track current context for relative depth
  let lastHeaderDepth = 0;

  for (const line of lines) {
    // Check for markdown headers
    const headerMatch = line.match(/^(#{1,4})\s*(.+)$/);
    if (headerMatch) {
      const headerLevel = headerMatch[1].length;
      lastHeaderDepth = headerLevel;
      items.push({
        depth: Math.min(headerLevel - 1, 3),
        text: headerMatch[2].trim()
      });
      continue;
    }

    // Check for numbered format (1.1.1)
    const numberedMatch = line.match(/^(\d+(?:\.\d+)*)\s*[.):]\s*(.+)$/);
    if (numberedMatch) {
      const depth = numberedMatch[1].split('.').length;
      items.push({
        depth: Math.min(depth, 3),
        text: numberedMatch[2].trim()
      });
      continue;
    }

    // Check for bullet points (with or without indentation)
    const bulletMatch = line.match(/^(\s*)[-*+]\s*(.+)$/);
    if (bulletMatch) {
      const indent = bulletMatch[1].length;
      // Bullets after a ## header are items (depth 2)
      // Indented bullets are subtasks (depth 3)
      let depth;
      if (indent === 0) {
        // Non-indented bullet: one level below last header
        depth = Math.min(lastHeaderDepth, 2);
      } else {
        // Indented bullet: subtask level
        depth = Math.min(lastHeaderDepth + Math.floor(indent / 2), 3);
      }
      items.push({
        depth,
        text: bulletMatch[2].trim()
      });
      continue;
    }

    // Check for indentation only (no bullet, no header)
    const indentMatch = line.match(/^(\s+)(.+)$/);
    if (indentMatch) {
      const indent = indentMatch[1].length;
      const depth = Math.min(Math.floor(indent / 2) + 1, 3);
      items.push({
        depth,
        text: indentMatch[2].trim()
      });
      continue;
    }

    // Plain text line (no indent, no bullet, no header)
    // Treat as phase level
    items.push({
      depth: 1,
      text: line.trim()
    });
  }

  return items;
}

/**
 * Build tree from parsed items
 */
function buildTree(items, patternKey) {
  const pattern = getPattern(patternKey);
  if (!pattern) {
    throw new Error(`Unknown pattern: ${patternKey}`);
  }

  // Create root
  const rootName = items.length > 0 && items[0].depth === 0
    ? items[0].text
    : `New ${pattern.levels[0]}`;

  const root = {
    id: generateId(),
    nodeGuid: generateId(),
    treeId: generateTreeId(),
    schemaVersion: 2,
    name: rootName,
    type: 'root',
    pattern: patternKey,
    icon: pattern.icon,
    description: '',
    expanded: true,
    children: []
  };

  // Track current position in hierarchy
  let currentPhase = null;
  let currentItem = null;

  // Start from 1 if first item was used as root name
  const startIdx = items.length > 0 && items[0].depth === 0 ? 1 : 0;

  for (let i = startIdx; i < items.length; i++) {
    const item = items[i];

    switch (item.depth) {
      case 0:
      case 1:
        // Phase level
        currentPhase = createNode(item.text, 1, null, patternKey);
        currentPhase.items = [];
        root.children.push(currentPhase);
        currentItem = null;
        break;

      case 2:
        // Item level
        if (!currentPhase) {
          // Create default phase
          currentPhase = createNode(pattern.phaseSubtitles[0] || 'Phase 1', 1, null, patternKey);
          currentPhase.items = [];
          root.children.push(currentPhase);
        }
        currentItem = createNode(item.text, 2, null, patternKey);
        currentItem.subtasks = [];
        currentPhase.items.push(currentItem);
        break;

      case 3:
        // Subtask level
        if (!currentPhase) {
          currentPhase = createNode(pattern.phaseSubtitles[0] || 'Phase 1', 1, null, patternKey);
          currentPhase.items = [];
          root.children.push(currentPhase);
        }
        if (!currentItem) {
          currentItem = createNode('Tasks', 2, null, patternKey);
          currentItem.subtasks = [];
          currentPhase.items.push(currentItem);
        }
        const subtask = createNode(item.text, 3, null, patternKey);
        currentItem.subtasks.push(subtask);
        break;
    }
  }

  return root;
}

/**
 * Apply pattern template to generate starter structure
 */
function applyPatternTemplate(patternKey, projectName = null) {
  const pattern = getPattern(patternKey);
  if (!pattern) {
    throw new Error(`Unknown pattern: ${patternKey}`);
  }

  const root = {
    id: generateId(),
    nodeGuid: generateId(),
    treeId: generateTreeId(),
    schemaVersion: 2,
    name: projectName || `New ${pattern.levels[0]}`,
    type: 'root',
    pattern: patternKey,
    icon: pattern.icon,
    description: `${pattern.name} created with TreeListy`,
    expanded: true,
    children: []
  };

  // Create phases from phaseSubtitles
  const phases = pattern.phaseSubtitles.slice(0, 3); // Max 3 starter phases

  for (const phaseName of phases) {
    const phase = {
      id: generateId(),
      nodeGuid: generateId(),
      name: phaseName,
      type: 'phase',
      description: '',
      expanded: true,
      items: []
    };

    // Add placeholder item
    phase.items.push({
      id: generateId(),
      nodeGuid: generateId(),
      name: `${phaseName} Tasks`,
      type: 'item',
      patternType: pattern.types[0] || null,
      description: '',
      expanded: true,
      subtasks: []
    });

    root.children.push(phase);
  }

  return root;
}

/**
 * Main decompose function
 * Takes text input and structures it according to the pattern
 */
function decompose(input, patternKey = 'generic', options = {}) {
  const { depth = 3, projectName = null } = options;

  // If no input, generate template
  if (!input || input.trim() === '') {
    return applyPatternTemplate(patternKey, projectName);
  }

  // Parse and structure the input
  const items = parseInput(input);

  if (items.length === 0) {
    return applyPatternTemplate(patternKey, projectName);
  }

  // Build tree from parsed items
  const tree = buildTree(items, patternKey);

  // Override name if provided
  if (projectName) {
    tree.name = projectName;
  }

  return tree;
}

/**
 * Decompose with suggested structure
 * Provides pattern-appropriate phase breakdown
 */
function decomposeWithSuggestions(topic, patternKey = 'generic') {
  const pattern = getPattern(patternKey);
  if (!pattern) {
    throw new Error(`Unknown pattern: ${patternKey}`);
  }

  const root = {
    id: generateId(),
    nodeGuid: generateId(),
    treeId: generateTreeId(),
    schemaVersion: 2,
    name: topic,
    type: 'root',
    pattern: patternKey,
    icon: pattern.icon,
    description: `Decomposition of: ${topic}`,
    expanded: true,
    children: [],
    _suggestions: {
      pattern: patternKey,
      patternName: pattern.name,
      suggestedPhases: pattern.phaseSubtitles,
      availableTypes: pattern.types,
      fields: Object.keys(pattern.fields || {}),
      instructions: `Use "${pattern.levels[1]}" nodes for major divisions, "${pattern.levels[2]}" for components, and "${pattern.levels[3]}" for atomic tasks.`
    }
  };

  return root;
}

module.exports = {
  decompose,
  decomposeWithSuggestions,
  applyPatternTemplate,
  parseInput,
  createNode,
  generateId,
  generateTreeId
};
```

### scripts/export.js

```javascript
/**
 * TreeListy Export Module
 * Converts tree JSON to multiple formats
 *
 * Copyright (c) 2024-2026 Prairie2Cloud LLC
 * Licensed under Apache-2.0
 */

const { getPattern } = require('./patterns');

/**
 * Export tree to JSON (passthrough with optional pretty print)
 */
function toJSON(tree, pretty = true) {
  return pretty ? JSON.stringify(tree, null, 2) : JSON.stringify(tree);
}

/**
 * Export tree to Markdown
 */
function toMarkdown(tree, options = {}) {
  const { includeMetadata = false, includeFields = false } = options;
  const lines = [];

  // Title
  lines.push(`# ${tree.icon || ''} ${tree.name}`.trim());
  lines.push('');

  if (includeMetadata) {
    lines.push(`**Pattern:** ${tree.pattern || 'generic'}`);
    if (tree.description) {
      lines.push(`**Description:** ${tree.description}`);
    }
    lines.push('');
  }

  // Phases (children)
  if (tree.children) {
    for (const phase of tree.children) {
      lines.push(`## ${phase.name}`);
      if (phase.description) {
        lines.push(phase.description);
      }
      lines.push('');

      // Items
      if (phase.items) {
        for (const item of phase.items) {
          lines.push(`### ${item.name}`);
          if (item.description) {
            lines.push(item.description);
          }

          // Subtasks
          if (item.subtasks && item.subtasks.length > 0) {
            lines.push('');
            for (const subtask of item.subtasks) {
              const checkbox = subtask.tracking?.status === 'completed' ? '[x]' : '[ ]';
              lines.push(`- ${checkbox} ${subtask.name}`);
              if (includeFields && subtask.description) {
                lines.push(`  - ${subtask.description}`);
              }
            }
          }
          lines.push('');
        }
      }
    }
  }

  return lines.join('\n');
}

/**
 * Export tree to Mermaid diagram
 */
function toMermaid(tree, options = {}) {
  const { direction = 'TB', showTypes = false } = options;
  const lines = [];
  const nodeIds = new Map();
  let nodeCounter = 0;

  // Get unique ID for a node
  function getNodeId(node) {
    if (!nodeIds.has(node.id || node.nodeGuid)) {
      nodeIds.set(node.id || node.nodeGuid, `N${nodeCounter++}`);
    }
    return nodeIds.get(node.id || node.nodeGuid);
  }

  // Escape special characters for Mermaid
  function escape(text) {
    return text.replace(/["\[\]()]/g, ' ').replace(/\s+/g, ' ').trim();
  }

  // Start flowchart
  lines.push(`flowchart ${direction}`);

  // Root node (rounded box)
  const rootId = getNodeId(tree);
  const rootLabel = tree.icon ? `${tree.icon} ${escape(tree.name)}` : escape(tree.name);
  lines.push(`    ${rootId}([${rootLabel}])`);

  // Process phases
  if (tree.children) {
    for (const phase of tree.children) {
      const phaseId = getNodeId(phase);
      const phaseLabel = escape(phase.name);

      // Phase node (box)
      lines.push(`    ${phaseId}[${phaseLabel}]`);
      lines.push(`    ${rootId} --> ${phaseId}`);

      // Process items
      if (phase.items) {
        for (const item of phase.items) {
          const itemId = getNodeId(item);
          let itemLabel = escape(item.name);
          if (showTypes && item.patternType) {
            itemLabel = `${itemLabel}<br/><small>${item.patternType}</small>`;
          }

          // Item node (rounded rectangle)
          lines.push(`    ${itemId}(${itemLabel})`);
          lines.push(`    ${phaseId} --> ${itemId}`);

          // Process subtasks
          if (item.subtasks) {
            for (const subtask of item.subtasks) {
              const subtaskId = getNodeId(subtask);
              const subtaskLabel = escape(subtask.name);
              const isComplete = subtask.tracking?.status === 'completed';

              // Subtask node (smaller rounded)
              if (isComplete) {
                lines.push(`    ${subtaskId}((${subtaskLabel}))`);
                lines.push(`    style ${subtaskId} fill:#90EE90`);
              } else {
                lines.push(`    ${subtaskId}((${subtaskLabel}))`);
              }
              lines.push(`    ${itemId} --> ${subtaskId}`);
            }
          }
        }
      }
    }
  }

  return lines.join('\n');
}

/**
 * Export tree to CSV
 */
function toCSV(tree, options = {}) {
  const { includeFields = true } = options;
  const pattern = getPattern(tree.pattern || 'generic');
  const rows = [];

  // Header row
  const headers = ['Level', 'Name', 'Type', 'Description'];
  if (includeFields && pattern && pattern.fields) {
    headers.push(...Object.keys(pattern.fields));
  }
  rows.push(headers.join(','));

  // Escape CSV value
  function csvEscape(val) {
    if (val === null || val === undefined) return '';
    const str = String(val);
    if (str.includes(',') || str.includes('"') || str.includes('\n')) {
      return `"${str.replace(/"/g, '""')}"`;
    }
    return str;
  }

  // Add a node row
  function addRow(node, level) {
    const row = [
      pattern?.levels[level] || `Level ${level}`,
      csvEscape(node.name),
      csvEscape(node.patternType || ''),
      csvEscape(node.description || '')
    ];

    if (includeFields && pattern && pattern.fields) {
      for (const field of Object.keys(pattern.fields)) {
        row.push(csvEscape(node[field]));
      }
    }

    rows.push(row.join(','));
  }

  // Process tree
  addRow(tree, 0);

  if (tree.children) {
    for (const phase of tree.children) {
      addRow(phase, 1);
      if (phase.items) {
        for (const item of phase.items) {
          addRow(item, 2);
          if (item.subtasks) {
            for (const subtask of item.subtasks) {
              addRow(subtask, 3);
            }
          }
        }
      }
    }
  }

  return rows.join('\n');
}

/**
 * Export tree to checklist (plain text)
 */
function toChecklist(tree) {
  const lines = [];

  lines.push(tree.name);
  lines.push('='.repeat(tree.name.length));
  lines.push('');

  if (tree.children) {
    for (const phase of tree.children) {
      lines.push(`## ${phase.name}`);

      if (phase.items) {
        for (const item of phase.items) {
          lines.push(`  ${item.name}`);

          if (item.subtasks) {
            for (const subtask of item.subtasks) {
              const done = subtask.tracking?.status === 'completed' ? 'x' : ' ';
              lines.push(`    [${done}] ${subtask.name}`);
            }
          }
        }
      }
      lines.push('');
    }
  }

  return lines.join('\n');
}

/**
 * Export tree to HTML snippet (for embedding)
 */
function toHTML(tree, options = {}) {
  const { theme = 'light' } = options;

  const bgColor = theme === 'dark' ? '#1a1a2e' : '#ffffff';
  const textColor = theme === 'dark' ? '#eee' : '#333';
  const borderColor = theme === 'dark' ? '#444' : '#ddd';

  let html = `<div style="font-family: system-ui, sans-serif; background: ${bgColor}; color: ${textColor}; padding: 20px; border-radius: 8px;">`;
  html += `<h1 style="margin-top: 0;">${tree.icon || ''} ${escapeHtml(tree.name)}</h1>`;

  if (tree.children) {
    html += '<div style="margin-left: 20px;">';
    for (const phase of tree.children) {
      html += `<h2 style="border-bottom: 1px solid ${borderColor}; padding-bottom: 8px;">${escapeHtml(phase.name)}</h2>`;

      if (phase.items) {
        html += '<ul style="list-style: none; padding-left: 10px;">';
        for (const item of phase.items) {
          html += `<li style="margin: 10px 0;"><strong>${escapeHtml(item.name)}</strong>`;

          if (item.subtasks && item.subtasks.length > 0) {
            html += '<ul style="list-style: none; padding-left: 20px;">';
            for (const subtask of item.subtasks) {
              const done = subtask.tracking?.status === 'completed';
              const icon = done ? '✅' : '⬜';
              html += `<li>${icon} ${escapeHtml(subtask.name)}</li>`;
            }
            html += '</ul>';
          }
          html += '</li>';
        }
        html += '</ul>';
      }
    }
    html += '</div>';
  }

  html += '</div>';
  return html;
}

function escapeHtml(text) {
  return text
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

/**
 * Export to specified format
 */
function exportTree(tree, format, options = {}) {
  switch (format.toLowerCase()) {
    case 'json':
      return toJSON(tree, options.pretty !== false);
    case 'markdown':
    case 'md':
      return toMarkdown(tree, options);
    case 'mermaid':
      return toMermaid(tree, options);
    case 'csv':
      return toCSV(tree, options);
    case 'checklist':
    case 'txt':
      return toChecklist(tree);
    case 'html':
      return toHTML(tree, options);
    default:
      throw new Error(`Unknown export format: ${format}. Supported: json, markdown, mermaid, csv, checklist, html`);
  }
}

module.exports = {
  exportTree,
  toJSON,
  toMarkdown,
  toMermaid,
  toCSV,
  toChecklist,
  toHTML
};
```

### scripts/patterns.js

```javascript
/**
 * TreeListy Pattern Definitions
 * Extracted from treeplexity.html - the 21 hierarchical patterns
 *
 * Copyright (c) 2024-2026 Prairie2Cloud LLC
 * Licensed under Apache-2.0
 */

const PATTERNS = {
  generic: {
    name: 'Generic Project',
    icon: '📋',
    description: 'Universal structure for any project',
    levels: ['Project', 'Phase', 'Item', 'Task'],
    phaseSubtitles: ['Pre-Seed', 'Seed', 'Build'],
    types: ['Land', 'Engineering', 'Equipment', 'Infrastructure', 'Corporate', 'Professional', 'Contingency'],
    fields: {
      cost: { type: 'number', label: 'Budget', description: 'Budget allocated for this item' },
      alternateSource: { type: 'text', label: 'Alternate Source', description: 'Backup vendor or alternative solution' },
      leadTime: { type: 'text', label: 'Lead Time', description: 'Procurement/delivery timeline' }
    },
    includeTracking: true,
    includeDependencies: true
  },

  sales: {
    name: 'Sales Pipeline',
    icon: '💼',
    description: 'Track sales opportunities through quarters',
    levels: ['Pipeline', 'Quarter', 'Deal', 'Action'],
    phaseSubtitles: ['Q1', 'Q2', 'Q3', 'Q4'],
    types: ['Inbound Lead', 'Outbound Prospect', 'Partnership', 'Account Expansion', 'Renewal', 'Upsell', 'Cross-sell', 'Enterprise Deal'],
    fields: {
      dealValue: { type: 'number', label: 'Deal Value', description: 'Potential revenue' },
      expectedCloseDate: { type: 'date', label: 'Expected Close', description: 'Target close date' },
      leadSource: { type: 'text', label: 'Lead Source', description: 'Lead origin' },
      contactPerson: { type: 'text', label: 'Contact', description: 'Main decision maker' },
      stageProbability: { type: 'number', label: 'Probability %', description: 'Likelihood of closing (0-100)', min: 0, max: 100 },
      competitorInfo: { type: 'textarea', label: 'Competitors', description: 'Other vendors' }
    },
    includeTracking: true,
    includeDependencies: false
  },

  thesis: {
    name: 'Academic Writing',
    icon: '🎓',
    description: 'Structure academic papers and dissertations',
    levels: ['Thesis', 'Chapter', 'Section', 'Point'],
    phaseSubtitles: ['Introduction', 'Body', 'Conclusion'],
    types: ['Literature Review', 'Methodology', 'Analysis', 'Discussion', 'Theory', 'Evidence', 'Argument', 'Conclusion'],
    fields: {
      wordCount: { type: 'number', label: 'Word Count', description: 'Current word count' },
      targetWordCount: { type: 'number', label: 'Target Words', description: 'Goal word count' },
      draftStatus: { type: 'select', label: 'Draft Status', options: ['Outline', 'First Draft', 'Revision', 'Final'] },
      citations: { type: 'textarea', label: 'Citations', description: 'Key sources' },
      keyArgument: { type: 'textarea', label: 'Key Argument', description: 'Central claim' },
      evidenceType: { type: 'select', label: 'Evidence Type', options: ['Empirical', 'Theoretical', 'Mixed', 'N/A'] }
    },
    includeTracking: false,
    includeDependencies: true
  },

  roadmap: {
    name: 'Product Roadmap',
    icon: '🚀',
    description: 'Plan product features across quarters',
    levels: ['Product', 'Quarter', 'Feature', 'Story'],
    phaseSubtitles: ['Q1', 'Q2', 'Q3', 'Q4'],
    types: ['Core Feature', 'Enhancement', 'Bug Fix', 'Technical Debt', 'Research/Spike', 'Platform', 'Integration', 'UX Improvement'],
    fields: {
      storyPoints: { type: 'number', label: 'Story Points', description: 'Effort estimate (Fibonacci)' },
      engineeringEstimate: { type: 'text', label: 'Estimate', description: 'Time estimate' },
      userImpact: { type: 'select', label: 'User Impact', options: ['High', 'Medium', 'Low'] },
      technicalRisk: { type: 'select', label: 'Technical Risk', options: ['Low', 'Medium', 'High', 'Unknown'] },
      featureFlag: { type: 'text', label: 'Feature Flag', description: 'Flag for gradual rollout' }
    },
    includeTracking: true,
    includeDependencies: true
  },

  book: {
    name: 'Book Writing',
    icon: '📚',
    description: 'Organize books into parts, chapters, and scenes',
    levels: ['Book', 'Part', 'Chapter', 'Scene'],
    phaseSubtitles: ['Act I', 'Act II', 'Act III'],
    types: ['Narrative', 'Dialogue', 'Description', 'Action', 'Reflection', 'Transition', 'Climax', 'Exposition'],
    fields: {
      wordCount: { type: 'number', label: 'Word Count', description: 'Current word count' },
      targetWordCount: { type: 'number', label: 'Target Words', description: 'Goal word count' },
      draftStatus: { type: 'select', label: 'Draft Status', options: ['Outline', 'First Draft', 'Revision', 'Final'] },
      povCharacter: { type: 'text', label: 'POV Character', description: 'Point-of-view character' },
      sceneSetting: { type: 'textarea', label: 'Setting', description: 'Location, time, mood' },
      plotFunction: { type: 'select', label: 'Plot Function', options: ['Setup', 'Conflict', 'Resolution', 'Transition'] }
    },
    includeTracking: false,
    includeDependencies: true
  },

  event: {
    name: 'Event Planning',
    icon: '🎉',
    description: 'Plan events from prep to execution to follow-up',
    levels: ['Event', 'Stage', 'Activity', 'Task'],
    phaseSubtitles: ['Pre-Event', 'Event Day', 'Post-Event'],
    types: ['Logistics', 'Catering', 'Entertainment', 'Venue', 'Marketing', 'Registration', 'Follow-up', 'AV/Tech'],
    fields: {
      budget: { type: 'number', label: 'Budget', description: 'Budget for activity' },
      vendor: { type: 'text', label: 'Vendor', description: 'External vendor' },
      bookingDeadline: { type: 'date', label: 'Booking Deadline', description: 'Last date to book' },
      guestCount: { type: 'number', label: 'Guest Count', description: 'Expected attendees' },
      location: { type: 'text', label: 'Location', description: 'Venue location' },
      responsiblePerson: { type: 'text', label: 'Responsible', description: 'Team member' }
    },
    includeTracking: true,
    includeDependencies: true
  },

  fitness: {
    name: 'Fitness Program',
    icon: '💪',
    description: 'Structure training programs with periodization',
    levels: ['Program', 'Phase', 'Workout', 'Exercise'],
    phaseSubtitles: ['Foundation', 'Build', 'Peak'],
    types: ['Strength Training', 'Cardio', 'Flexibility', 'Recovery', 'Nutrition', 'Assessment', 'Conditioning', 'Mobility'],
    fields: {
      sets: { type: 'number', label: 'Sets', description: 'Number of sets' },
      reps: { type: 'text', label: 'Reps', description: 'Repetitions per set' },
      duration: { type: 'text', label: 'Duration', description: 'Time for exercise' },
      intensity: { type: 'select', label: 'Intensity', options: ['Light', 'Moderate', 'High', 'Max'] },
      equipment: { type: 'text', label: 'Equipment', description: 'Required equipment' },
      formCues: { type: 'textarea', label: 'Form Cues', description: 'Technique reminders' },
      restPeriod: { type: 'text', label: 'Rest Period', description: 'Rest between sets' }
    },
    includeTracking: false,
    includeDependencies: true
  },

  strategy: {
    name: 'Strategic Plan',
    icon: '📊',
    description: 'Organize business strategy into pillars and initiatives',
    levels: ['Strategy', 'Pillar', 'Initiative', 'Action'],
    phaseSubtitles: ['Planning', 'Execution', 'Review'],
    types: ['Market Expansion', 'Operational Excellence', 'Financial', 'HR', 'Technology', 'Risk Management', 'Innovation', 'Customer Experience'],
    fields: {
      investment: { type: 'number', label: 'Investment', description: 'Capital investment' },
      keyMetric: { type: 'text', label: 'Key Metric', description: 'Success measurement' },
      targetValue: { type: 'text', label: 'Target Value', description: 'Goal to achieve' },
      responsibleExecutive: { type: 'text', label: 'Executive', description: 'Executive sponsor' },
      strategicTheme: { type: 'select', label: 'Theme', options: ['Growth', 'Efficiency', 'Innovation', 'Transformation', 'Risk Mitigation'] },
      riskLevel: { type: 'select', label: 'Risk Level', options: ['Low', 'Medium', 'High'] }
    },
    includeTracking: true,
    includeDependencies: true
  },

  course: {
    name: 'Course Design',
    icon: '📖',
    description: 'Build educational curricula with units and lessons',
    levels: ['Course', 'Unit', 'Lesson', 'Exercise'],
    phaseSubtitles: ['Beginning', 'Middle', 'Advanced'],
    types: ['Lecture', 'Lab/Practical', 'Discussion', 'Assessment', 'Reading', 'Project', 'Workshop', 'Field Work'],
    fields: {
      learningObjectives: { type: 'textarea', label: 'Learning Objectives', description: 'Expected outcomes' },
      duration: { type: 'text', label: 'Duration', description: 'Class time needed' },
      difficultyLevel: { type: 'select', label: 'Difficulty', options: ['Beginner', 'Intermediate', 'Advanced'] },
      prerequisites: { type: 'textarea', label: 'Prerequisites', description: 'Prior knowledge' },
      assessmentType: { type: 'select', label: 'Assessment', options: ['Quiz', 'Assignment', 'Project', 'Discussion', 'Exam', 'None'] },
      resourcesNeeded: { type: 'textarea', label: 'Resources', description: 'Required materials' },
      homework: { type: 'textarea', label: 'Homework', description: 'Out-of-class work' }
    },
    includeTracking: true,
    includeDependencies: true
  },

  film: {
    name: 'AI Video Production',
    icon: '🎬',
    description: 'Create films using AI video generation (Sora, Veo, Runway, Pika)',
    levels: ['Film', 'Act', 'Scene', 'Shot'],
    phaseSubtitles: ['Act I - Setup', 'Act II - Conflict', 'Act III - Resolution'],
    types: ['Establishing Shot', 'Character Introduction', 'Dialogue Scene', 'Action Sequence', 'Montage', 'Transition', 'Climax', 'Resolution'],
    fields: {
      aiPlatform: { type: 'select', label: 'AI Platform', options: ['Sora', 'Veo 3', 'Runway Gen-3', 'Pika 2.0', 'Kling AI', 'Luma', 'Haiper', 'Testing Multiple'] },
      videoPrompt: { type: 'textarea', label: 'Video Prompt', description: 'Text-to-video prompt' },
      visualStyle: { type: 'select', label: 'Visual Style', options: ['Photorealistic', 'Cinematic', 'Documentary', 'Anime', 'Pixar 3D', 'Noir', 'Vintage Film'] },
      duration: { type: 'select', label: 'Duration', options: ['2s', '4s', '6s', '10s', '20s', 'Extended'] },
      aspectRatio: { type: 'select', label: 'Aspect Ratio', options: ['16:9', '9:16', '1:1', '2.39:1', '4:3'] },
      cameraMovement: { type: 'select', label: 'Camera Movement', options: ['Static', 'Pan', 'Dolly', 'Tracking', 'Crane', 'Handheld', 'Orbiting'] },
      motionIntensity: { type: 'select', label: 'Motion', options: ['Minimal', 'Subtle', 'Moderate', 'Dynamic', 'Intense'] },
      lightingMood: { type: 'select', label: 'Lighting', options: ['Golden Hour', 'Overcast', 'Night', 'Neon', 'Dramatic', 'Studio', 'Natural'] },
      iterationNotes: { type: 'textarea', label: 'Notes', description: 'Generation insights' }
    },
    includeTracking: true,
    includeDependencies: true
  },

  veo3: {
    name: 'Veo3 (Google)',
    icon: '🎥',
    description: 'Google Veo 3.1 AI video generation with Flow workflow',
    levels: ['Project', 'Sequence', 'Scene', 'Shot'],
    phaseSubtitles: ['Opening Sequence', 'Development', 'Climax Sequence'],
    types: ['Ingredients to Video', 'Frames to Video', 'Extend Video', 'Standard Generation'],
    fields: {
      flowMode: { type: 'select', label: 'Flow Mode', options: ['Ingredients', 'Frames', 'Extend', 'Standard'] },
      videoPrompt: { type: 'textarea', label: 'Veo Prompt', description: 'Veo 3 prompt' },
      ingredientImages: { type: 'textarea', label: 'Ingredient Images', description: 'Reference image URLs' },
      startFrame: { type: 'text', label: 'Start Frame', description: 'Starting frame' },
      endFrame: { type: 'text', label: 'End Frame', description: 'Ending frame' },
      extendDuration: { type: 'select', label: 'Extend Duration', options: ['10s', '20s', '30s', '60+ seconds'] },
      duration: { type: 'select', label: 'Duration', options: ['4s', '6s', '8s @ 24 FPS'] },
      resolution: { type: 'select', label: 'Resolution', options: ['720p', '1080p'] },
      audioType: { type: 'select', label: 'Audio', options: ['Dialogue', 'Sound Effects', 'Ambience', 'Mixed', 'Silent'] },
      cinematicStyle: { type: 'select', label: 'Style', options: ['Realistic', 'Dramatic', 'Documentary', 'Commercial', 'Artistic', 'Music Video'] }
    },
    includeTracking: true,
    includeDependencies: true
  },

  sora2: {
    name: 'Sora2 (OpenAI)',
    icon: '🎬',
    description: 'OpenAI Sora 2 AI video generation with cameo and remix',
    levels: ['Project', 'Sequence', 'Beat', 'Shot'],
    phaseSubtitles: ['Setup', 'Conflict', 'Resolution'],
    types: ['Cameo Shot', 'Remix Variant', 'Standard Generation', 'Complex Physics'],
    fields: {
      videoPrompt: { type: 'textarea', label: 'Sora Prompt', description: 'Sora 2 prompt' },
      beatType: { type: 'select', label: 'Beat Type', options: ['Setup', 'Conflict', 'Transition', 'Resolution', 'Character Moment'] },
      cameoUsed: { type: 'select', label: 'Cameo', options: ['None', 'Cameo ID 1', 'Cameo ID 2', 'Cameo ID 3'] },
      remixSource: { type: 'text', label: 'Remix Source', description: 'Source shot ID' },
      physicsComplexity: { type: 'select', label: 'Physics', options: ['Simple', 'Medium', 'Complex'] },
      duration: { type: 'select', label: 'Duration', options: ['4s', '8s', '12s'] },
      resolution: { type: 'select', label: 'Resolution', options: ['720p', '1080p'] },
      nleExportFormat: { type: 'select', label: 'NLE Export', options: ['Premiere', 'Final Cut', 'DaVinci', 'After Effects', 'Raw'] },
      audioSync: { type: 'select', label: 'Audio Sync', options: ['Synchronized Dialogue', 'Sound Effects', 'Background Score', 'Silent'] }
    },
    includeTracking: true,
    includeDependencies: true
  },

  philosophy: {
    name: 'Philosophy',
    icon: '🤔',
    description: 'Structure philosophical dialogues, treatises, and arguments',
    levels: ['Dialogue', 'Movement', 'Claim', 'Support'],
    phaseSubtitles: ['Opening Question', 'First Definition', 'Refutation', 'Second Attempt', 'Deeper Inquiry', 'Resolution'],
    types: ['Question', 'Definition', 'Refutation/Elenchus', 'Premise', 'Conclusion', 'Objection', 'Response', 'Example', 'Analogy', 'Distinction', 'Paradox', 'Thought Experiment', 'Aporia'],
    fields: {
      speaker: { type: 'text', label: 'Speaker', description: 'Who makes this claim' },
      argumentType: { type: 'select', label: 'Argument Type', options: ['Deductive', 'Inductive', 'Abductive', 'Dialectical', 'Reductio', 'Socratic Elenchus'] },
      validity: { type: 'select', label: 'Validity', options: ['Valid', 'Invalid', 'Sound', 'Unsound', 'Uncertain'] },
      keyTerms: { type: 'text', label: 'Key Terms', description: 'Central concepts' },
      premise1: { type: 'textarea', label: 'Premise 1', description: 'First premise' },
      premise2: { type: 'textarea', label: 'Premise 2', description: 'Second premise' },
      conclusion: { type: 'textarea', label: 'Conclusion', description: 'Logical conclusion' },
      objection: { type: 'textarea', label: 'Objection', description: 'Main counterargument' },
      response: { type: 'textarea', label: 'Response', description: 'Defense/reply' },
      textualReference: { type: 'text', label: 'Reference', description: 'Stephanus number or citation' },
      philosophicalSchool: { type: 'select', label: 'School', options: ['Pre-Socratic', 'Platonic', 'Aristotelian', 'Stoic', 'Epicurean', 'Skeptic', 'Neoplatonic', 'Medieval', 'Modern', 'Contemporary'] }
    },
    includeTracking: false,
    includeDependencies: true,
    dialecticMode: true
  },

  prompting: {
    name: 'Prompt Engineering',
    icon: '🧠',
    description: 'Design and test AI prompts with best practices',
    levels: ['Prompt Library', 'Category', 'Prompt', 'Test Case'],
    phaseSubtitles: ['Customer Support', 'Content Generation', 'Data Analysis', 'Code Assistance', 'Research', 'Creative Writing'],
    types: ['Task Instruction', 'Few-Shot Examples', 'Chain-of-Thought', 'Structured Output', 'XML-Guided', 'Prefill-Guided', 'Production-Ready', 'Experimental'],
    fields: {
      systemPrompt: { type: 'textarea', label: 'System Prompt', description: 'AI role and behavior', required: true },
      userPromptTemplate: { type: 'textarea', label: 'User Prompt', description: 'Main instruction', required: true },
      fewShotExamples: { type: 'textarea', label: 'Few-Shot Examples', description: '2-3 examples' },
      outputFormat: { type: 'textarea', label: 'Output Format', description: 'Expected structure' },
      chainOfThought: { type: 'textarea', label: 'Chain of Thought', description: 'Step-by-step reasoning' },
      modelTarget: { type: 'select', label: 'Model', options: ['Claude 3.5 Sonnet', 'Claude 3 Opus', 'GPT-4o', 'GPT-4 Turbo', 'Gemini Pro', 'Other'] },
      temperature: { type: 'number', label: 'Temperature', description: 'Creativity level (0-1)', min: 0, max: 1, step: 0.1 },
      testResults: { type: 'textarea', label: 'Test Results', description: 'Performance metrics' },
      testStatus: { type: 'select', label: 'Status', options: ['Draft', 'Testing', 'Validated', 'Production', 'Deprecated'] }
    },
    includeTracking: true,
    includeDependencies: true
  },

  familytree: {
    name: 'Family Tree',
    icon: '👨‍👩‍👧‍👦',
    description: 'Build and document your family genealogy',
    levels: ['Family', 'Generation', 'Person', 'Event'],
    phaseSubtitles: ['Self/Siblings', 'Parents', 'Grandparents', 'Great-Grandparents', 'Great-Great-Grandparents'],
    types: ['Paternal Line', 'Maternal Line', 'Spouse', 'Biological', 'Adopted', 'Step-Family', 'Foster', 'Half-Sibling'],
    fields: {
      fullName: { type: 'text', label: 'Full Name', description: 'Complete name' },
      maidenName: { type: 'text', label: 'Maiden Name', description: 'Birth surname' },
      gender: { type: 'select', label: 'Gender', options: ['Male', 'Female', 'Other', 'Unknown'] },
      birthDate: { type: 'date', label: 'Birth Date', description: 'Date of birth' },
      birthPlace: { type: 'text', label: 'Birth Place', description: 'City, state, country' },
      livingStatus: { type: 'select', label: 'Status', options: ['Living', 'Deceased', 'Unknown'] },
      deathDate: { type: 'date', label: 'Death Date', description: 'Date of death' },
      deathPlace: { type: 'text', label: 'Death Place', description: 'Place of death' },
      marriageDate: { type: 'date', label: 'Marriage Date', description: 'Marriage date' },
      marriagePlace: { type: 'text', label: 'Marriage Place', description: 'Marriage location' },
      spouseName: { type: 'text', label: 'Spouse', description: 'Spouse name' },
      occupation: { type: 'text', label: 'Occupation', description: 'Career' },
      photoURL: { type: 'text', label: 'Photo URL', description: 'Photo link' },
      dnaInfo: { type: 'textarea', label: 'DNA Info', description: 'DNA test results' },
      sources: { type: 'textarea', label: 'Sources', description: 'Documents, certificates' },
      relationshipType: { type: 'select', label: 'Relationship', options: ['Biological', 'Adopted', 'Step', 'Foster', 'In-Law', 'Unknown'] }
    },
    includeTracking: false,
    includeDependencies: true
  },

  dialogue: {
    name: 'Dialogue & Rhetoric',
    icon: '💬',
    description: 'Analyze conversations, debates, and rhetoric',
    levels: ['Conversation', 'Speaker', 'Statement', 'Point'],
    phaseSubtitles: ['Speaker A', 'Speaker B', 'Speaker C', 'Moderator'],
    types: ['Logical Argument', 'Emotional Appeal (Pathos)', 'Ethical Appeal (Ethos)', 'Statistical Evidence', 'Anecdotal Evidence', 'Rhetorical Question', 'Counterargument', 'Deflection/Dodge', 'Concession/Agreement'],
    fields: {
      speaker: { type: 'text', label: 'Speaker', description: 'Who is making this statement' },
      verbatimQuote: { type: 'textarea', label: 'Quote', description: 'Exact words' },
      rhetoricalDevice: { type: 'select', label: 'Device', options: ['Logos', 'Pathos', 'Ethos', 'Kairos', 'Metaphor', 'Anaphora', 'Rhetorical Question', 'Appeal to Authority', 'None'] },
      logicalStructure: { type: 'textarea', label: 'Logic', description: 'Premises and conclusion' },
      fallaciesPresent: { type: 'textarea', label: 'Fallacies', description: 'Logical fallacies' },
      hiddenMotivation: { type: 'textarea', label: 'Hidden Motivation', description: 'Unstated goals' },
      emotionalTone: { type: 'select', label: 'Tone', options: ['Calm', 'Passionate', 'Angry', 'Defensive', 'Confident', 'Hesitant', 'Sarcastic', 'Neutral'] },
      counterargument: { type: 'textarea', label: 'Counter', description: 'Strongest rebuttal' },
      evidenceQuality: { type: 'select', label: 'Evidence Quality', options: ['Strong', 'Moderate', 'Weak', 'None', 'Misleading'] },
      effectivenessRating: { type: 'number', label: 'Effectiveness', description: 'Persuasiveness (1-10)', min: 1, max: 10 }
    },
    includeTracking: false,
    includeDependencies: true,
    dialecticMode: true
  },

  filesystem: {
    name: 'File System',
    icon: '💾',
    description: 'Organize files and folders from local/cloud drives',
    levels: ['Drive', 'Folder', 'File/Folder', 'File'],
    phaseSubtitles: ['Documents', 'Downloads', 'Desktop', 'Pictures', 'Videos', 'Projects'],
    types: ['Folder', 'Shared Folder', 'Cloud Folder', 'PDF', 'Word Doc', 'Spreadsheet', 'Presentation', 'Text File', 'Image', 'Video', 'Audio', 'Code', 'HTML', 'CSS', 'JavaScript', 'Python', 'Archive', 'ZIP', 'Executable', 'Database', 'Unknown'],
    fields: {
      fileSize: { type: 'number', label: 'Size (bytes)', description: 'Size in bytes' },
      fileExtension: { type: 'text', label: 'Extension', description: 'File type' },
      filePath: { type: 'text', label: 'Path', description: 'Complete path' },
      dateModified: { type: 'datetime-local', label: 'Modified', description: 'Last modification' },
      dateCreated: { type: 'datetime-local', label: 'Created', description: 'Creation date' },
      fileOwner: { type: 'text', label: 'Owner', description: 'Owner email' },
      sharedWith: { type: 'textarea', label: 'Shared With', description: 'Users with access' },
      permissions: { type: 'select', label: 'Permissions', options: ['Read Only', 'Read/Write', 'Owner', 'Admin', 'None'] },
      driveType: { type: 'select', label: 'Drive', options: ['Local', 'Google Drive', 'OneDrive', 'Dropbox', 'iCloud', 'S3', 'Other'] },
      mimeType: { type: 'text', label: 'MIME Type', description: 'MIME type' },
      tags: { type: 'text', label: 'Tags', description: 'Custom tags' },
      fileUrl: { type: 'text', label: 'URL', description: 'Cloud URL' },
      isFolder: { type: 'checkbox', label: 'Is Folder', description: 'Is this a folder' }
    },
    includeTracking: false,
    includeDependencies: false,
    isFlexibleDepth: true
  },

  gmail: {
    name: 'Email Workflow',
    icon: '📧',
    description: 'Import and analyze Gmail threads',
    levels: ['Inbox/Campaign', 'Label/Stage', 'Thread', 'Message'],
    phaseSubtitles: ['Inbox', 'Sent', 'Important', 'Archive'],
    types: ['Cold Outreach', 'Newsletter', 'Response', 'Follow-up', 'Internal Update', 'Transactional'],
    fields: {
      recipientEmail: { type: 'text', label: 'To', description: 'Primary recipient' },
      ccEmail: { type: 'text', label: 'CC', description: 'CC recipients' },
      subjectLine: { type: 'text', label: 'Subject', description: 'Email subject' },
      emailBody: { type: 'textarea', label: 'Body', description: 'Main content' },
      sendDate: { type: 'date', label: 'Date', description: 'When sent/received' },
      status: { type: 'select', label: 'Status', options: ['Draft', 'Ready', 'Sent', 'Replied', 'Archived'] },
      threadId: { type: 'text', label: 'Thread ID', description: 'Gmail thread ID' },
      messageCount: { type: 'number', label: 'Messages', description: 'Messages in thread' },
      sender: { type: 'text', label: 'From', description: 'Email sender' },
      labels: { type: 'text', label: 'Labels', description: 'Gmail labels' }
    },
    includeTracking: true,
    includeDependencies: true
  },

  'knowledge-base': {
    name: 'Knowledge Base',
    icon: '📚',
    description: 'Document corpus for knowledge retrieval and AI context',
    levels: ['Knowledge Base', 'Source', 'Section', 'Chunk'],
    phaseSubtitles: ['Documents', 'Web Pages', 'Notes', 'Research'],
    types: ['PDF Document', 'Web Page', 'Plain Text', 'Markdown', 'Personal Note', 'Research Paper', 'Article', 'Transcript'],
    fields: {
      sourceUrl: { type: 'text', label: 'Source URL', description: 'Original source' },
      sourceType: { type: 'select', label: 'Type', options: ['PDF', 'Web Page', 'Plain Text', 'Markdown', 'Note', 'Paper', 'Article', 'Transcript'] },
      importDate: { type: 'date', label: 'Imported', description: 'When imported' },
      author: { type: 'text', label: 'Author', description: 'Content author' },
      wordCount: { type: 'number', label: 'Words', description: 'Total words' },
      chunkIndex: { type: 'number', label: 'Chunk #', description: 'Position in document' },
      relevanceScore: { type: 'number', label: 'Relevance', description: 'How relevant (0-100)', min: 0, max: 100 },
      tags: { type: 'text', label: 'Tags', description: 'Keywords' }
    },
    includeTracking: false,
    includeDependencies: false
  },

  capex: {
    name: 'CAPEX / Angel Pitch',
    icon: '💰',
    description: 'Investor-ready capital expenditure structure for fundraising',
    levels: ['Project', 'Funding Phase', 'Investment', 'Deliverable'],
    phaseSubtitles: ['Seed', 'Series A', 'Series B'],
    types: ['Equipment', 'Infrastructure', 'Validation', 'Development', 'Milestone', 'Risk Mitigation', 'Working Capital', 'Personnel'],
    fields: {
      cost: { type: 'number', label: 'Cost', description: 'Capital expenditure' },
      risk: { type: 'text', label: 'Risk', description: 'Primary risk' },
      mitigation: { type: 'text', label: 'Mitigation', description: 'Risk mitigation strategy' },
      valuationImpact: { type: 'text', label: 'Valuation Impact', description: 'How this affects valuation' },
      leadTime: { type: 'text', label: 'Lead Time', description: 'Time to complete' }
    },
    includeTracking: true,
    includeDependencies: true
  },

  freespeech: {
    name: 'Free Speech',
    icon: '🎙️',
    description: 'Stream-of-consciousness voice capture with psychological pattern analysis',
    levels: ['Session', 'Theme', 'Pattern', 'Evidence'],
    phaseSubtitles: ['Surface Themes', 'Hidden Patterns', 'Contradictions', 'Silences', 'Recurring Structures'],
    types: ['Repetition', 'Emotional Weight', 'Contradiction', 'Avoidance', 'Implicit Belief', 'Named Entity', 'Sentence Structure'],
    fields: {
      frequency: { type: 'number', label: 'Frequency', description: 'Times pattern appeared' },
      emotionalIntensity: { type: 'select', label: 'Intensity', options: ['Low', 'Medium', 'High', 'Peak'] },
      quotedText: { type: 'textarea', label: 'Quote', description: 'Verbatim speech' },
      insight: { type: 'textarea', label: 'Insight', description: 'Psychological interpretation' }
    },
    includeTracking: false,
    includeDependencies: false
  },

  lifetree: {
    name: 'LifeTree',
    icon: '🌳',
    description: 'Biographical timeline for a life story',
    levels: ['Life', 'Decade', 'Event', 'Detail'],
    phaseSubtitles: [], // Auto-generated from birth year
    types: ['Birth', 'Family', 'Education', 'Career', 'Relationship', 'Residence/Move', 'Health', 'Milestone', 'Loss', 'Travel', 'Achievement', 'Memory/Story'],
    fields: {
      eventDate: { type: 'text', label: 'Date', description: 'Natural language date' },
      age: { type: 'number', label: 'Age', description: 'Auto-calculated', computed: true },
      location: { type: 'text', label: 'Location', description: 'Event location' },
      people: { type: 'text', label: 'People', description: 'People involved' },
      emotion: { type: 'select', label: 'Emotion', options: ['Joyful', 'Proud', 'Bittersweet', 'Difficult', 'Routine', 'Milestone'] },
      source: { type: 'text', label: 'Source', description: 'Who contributed memory' },
      confidence: { type: 'select', label: 'Confidence', options: ['Exact', 'Approximate', 'Family legend'] },
      historicalContext: { type: 'textarea', label: 'Historical Context', description: 'World events', computed: true },
      locationContext: { type: 'textarea', label: 'Location Context', description: 'Place description', computed: true },
      mediaUrl: { type: 'text', label: 'Media URL', description: 'Photo/document link' }
    },
    includeTracking: false,
    includeDependencies: false,
    requiresBirthYear: true,
    supportsDeathYear: true,
    autoGenerateDecades: true
  },

  custom: {
    name: 'Custom Names',
    icon: '✏️',
    description: 'Define your own names for all four levels',
    levels: ['Level 0', 'Level 1', 'Level 2', 'Level 3'],
    phaseSubtitles: [],
    types: [],
    fields: {},
    includeTracking: true,
    includeDependencies: true,
    customizable: true
  }
};

/**
 * Get all pattern keys
 */
function getPatternKeys() {
  return Object.keys(PATTERNS);
}

/**
 * Get pattern by key
 */
function getPattern(key) {
  return PATTERNS[key] || null;
}

/**
 * Get pattern summary (for listing)
 */
function getPatternSummaries() {
  return Object.entries(PATTERNS).map(([key, p]) => ({
    key,
    name: p.name,
    icon: p.icon,
    description: p.description,
    levels: p.levels
  }));
}

/**
 * Get pattern with full detail
 */
function getPatternDetail(key) {
  const pattern = PATTERNS[key];
  if (!pattern) return null;

  return {
    key,
    ...pattern,
    fieldCount: Object.keys(pattern.fields || {}).length,
    typeCount: (pattern.types || []).length
  };
}

module.exports = {
  PATTERNS,
  getPatternKeys,
  getPattern,
  getPatternSummaries,
  getPatternDetail
};
```

### scripts/push.js

```javascript
/**
 * TreeListy Push Module
 * Sends trees to a live TreeListy instance via WebSocket
 *
 * Copyright (c) 2024-2026 Prairie2Cloud LLC
 * Licensed under Apache-2.0
 */

const WebSocket = require('ws');

const DEFAULT_PORT = 3456;
const CONNECT_TIMEOUT = 5000;
const RESPONSE_TIMEOUT = 10000;

/**
 * Push a tree to a running TreeListy instance
 *
 * @param {Object} tree - The tree JSON to push
 * @param {Object} options - Connection options
 * @param {number} options.port - WebSocket port (default: 3456)
 * @param {string} options.token - Session token for authentication
 * @param {string} options.host - Host address (default: localhost)
 * @returns {Promise<Object>} Result of the push operation
 */
async function push(tree, options = {}) {
  const {
    port = DEFAULT_PORT,
    token = null,
    host = 'localhost'
  } = options;

  return new Promise((resolve, reject) => {
    const wsUrl = `ws://${host}:${port}`;

    // Connection timeout
    const connectTimer = setTimeout(() => {
      ws.close();
      reject(new Error(`Connection timeout - is TreeListy running with MCP bridge on port ${port}?`));
    }, CONNECT_TIMEOUT);

    const ws = new WebSocket(wsUrl);

    ws.on('open', () => {
      clearTimeout(connectTimer);

      // Send handshake with token if provided
      const handshake = {
        type: 'handshake',
        source: 'openclaw-skill',
        version: '1.0.0',
        token: token
      };
      ws.send(JSON.stringify(handshake));
    });

    ws.on('message', (data) => {
      try {
        const msg = JSON.parse(data.toString());

        if (msg.type === 'handshake_ack') {
          // Handshake successful, send the tree
          const pushMessage = {
            type: 'mcp_request',
            id: `push_${Date.now()}`,
            method: 'tools/call',
            params: {
              name: 'load_tree',
              arguments: {
                tree: tree,
                source: 'openclaw-skill'
              }
            }
          };
          ws.send(JSON.stringify(pushMessage));

          // Set response timeout
          setTimeout(() => {
            ws.close();
            reject(new Error('Response timeout - tree may have been sent but no confirmation received'));
          }, RESPONSE_TIMEOUT);

        } else if (msg.type === 'mcp_response') {
          ws.close();
          if (msg.error) {
            reject(new Error(msg.error.message || 'Push failed'));
          } else {
            resolve({
              success: true,
              message: 'Tree pushed to TreeListy successfully',
              treeId: tree.treeId || tree.id,
              nodeCount: countNodesQuick(tree)
            });
          }

        } else if (msg.type === 'error') {
          ws.close();
          reject(new Error(msg.message || 'Server error'));

        } else if (msg.type === 'handshake_reject') {
          ws.close();
          reject(new Error(msg.reason || 'Handshake rejected - check token'));
        }
      } catch (e) {
        // Non-JSON message, ignore
      }
    });

    ws.on('error', (err) => {
      clearTimeout(connectTimer);
      if (err.code === 'ECONNREFUSED') {
        reject(new Error(`Cannot connect to TreeListy at ${wsUrl}. Make sure TreeListy is open with MCP bridge enabled.`));
      } else {
        reject(new Error(`WebSocket error: ${err.message}`));
      }
    });

    ws.on('close', () => {
      clearTimeout(connectTimer);
    });
  });
}

/**
 * Quick node count without full traversal
 */
function countNodesQuick(tree) {
  let count = 1;
  if (tree.children) {
    for (const child of tree.children) {
      count += countNodesQuick(child);
    }
  }
  if (tree.items) {
    for (const item of tree.items) {
      count += countNodesQuick(item);
    }
  }
  if (tree.subtasks) {
    for (const subtask of tree.subtasks) {
      count += countNodesQuick(subtask);
    }
  }
  return count;
}

/**
 * Check if TreeListy bridge is available
 */
async function checkConnection(options = {}) {
  const {
    port = DEFAULT_PORT,
    host = 'localhost'
  } = options;

  return new Promise((resolve) => {
    const wsUrl = `ws://${host}:${port}`;
    const ws = new WebSocket(wsUrl);

    const timer = setTimeout(() => {
      ws.close();
      resolve({ available: false, reason: 'timeout' });
    }, 2000);

    ws.on('open', () => {
      clearTimeout(timer);
      ws.close();
      resolve({ available: true });
    });

    ws.on('error', (err) => {
      clearTimeout(timer);
      resolve({
        available: false,
        reason: err.code === 'ECONNREFUSED' ? 'not_running' : err.message
      });
    });
  });
}

module.exports = {
  push,
  checkConnection
};
```

### scripts/treelisty-cli.js

```javascript
#!/usr/bin/env node
/**
 * TreeListy CLI for OpenClaw
 * Hierarchical decomposition and project planning
 *
 * Copyright (c) 2024-2026 Prairie2Cloud LLC
 * Licensed under Apache-2.0
 */

const fs = require('fs');
const path = require('path');
const { getPatternSummaries, getPatternDetail, getPatternKeys } = require('./patterns');
const { decompose, decomposeWithSuggestions } = require('./decompose');
const { exportTree } = require('./export');
const { validate } = require('./validate');
const { push, checkConnection } = require('./push');

const VERSION = '1.0.0';

/**
 * Parse command line arguments
 */
function parseArgs(args) {
  const parsed = {
    command: null,
    options: {},
    positional: []
  };

  let i = 0;
  while (i < args.length) {
    const arg = args[i];

    if (arg.startsWith('--')) {
      const key = arg.slice(2);
      const nextArg = args[i + 1];

      if (nextArg && !nextArg.startsWith('-')) {
        parsed.options[key] = nextArg;
        i += 2;
      } else {
        parsed.options[key] = true;
        i++;
      }
    } else if (arg.startsWith('-') && arg.length === 2) {
      const key = arg.slice(1);
      const nextArg = args[i + 1];

      if (nextArg && !nextArg.startsWith('-')) {
        parsed.options[key] = nextArg;
        i += 2;
      } else {
        parsed.options[key] = true;
        i++;
      }
    } else if (!parsed.command) {
      parsed.command = arg;
      i++;
    } else {
      parsed.positional.push(arg);
      i++;
    }
  }

  return parsed;
}

/**
 * Read input from file or stdin
 */
function readInput(inputPath) {
  if (!inputPath || inputPath === '-') {
    // Read from stdin if available
    if (!process.stdin.isTTY) {
      return fs.readFileSync(0, 'utf8');
    }
    return null;
  }

  const resolved = path.resolve(inputPath);
  if (!fs.existsSync(resolved)) {
    throw new Error(`File not found: ${resolved}`);
  }
  return fs.readFileSync(resolved, 'utf8');
}

/**
 * Parse JSON input
 */
function parseJSON(content) {
  try {
    return JSON.parse(content);
  } catch (e) {
    throw new Error(`Invalid JSON: ${e.message}`);
  }
}

/**
 * Commands
 */

async function cmdPatterns(options) {
  const { name, detail } = options;

  if (name) {
    const pattern = getPatternDetail(name);
    if (!pattern) {
      console.error(`Unknown pattern: ${name}`);
      console.log(`Available patterns: ${getPatternKeys().join(', ')}`);
      process.exit(1);
    }

    if (detail) {
      console.log(JSON.stringify(pattern, null, 2));
    } else {
      console.log(`${pattern.icon} ${pattern.name}`);
      console.log(`  ${pattern.description}`);
      console.log(`  Levels: ${pattern.levels.join(' → ')}`);
      console.log(`  Types: ${pattern.types.slice(0, 5).join(', ')}${pattern.types.length > 5 ? '...' : ''}`);
      console.log(`  Fields: ${pattern.fieldCount}`);
    }
  } else {
    const summaries = getPatternSummaries();
    console.log('Available TreeListy Patterns:');
    console.log('');
    for (const p of summaries) {
      console.log(`  ${p.icon} ${p.key.padEnd(16)} ${p.name}`);
      console.log(`     ${p.description}`);
    }
    console.log('');
    console.log(`Use --name <pattern> to see details, --detail for full JSON.`);
  }
}

async function cmdDecompose(options) {
  const { pattern = 'generic', input, format = 'json', depth = 3, name } = options;

  // Read input
  let inputText = null;
  if (input) {
    try {
      inputText = readInput(input);
    } catch (e) {
      // If it's not a file, treat it as the topic text
      inputText = input;
    }
  }

  // Generate tree
  const tree = decompose(inputText, pattern, { depth: parseInt(depth), projectName: name });

  // Output in requested format
  const output = exportTree(tree, format);
  console.log(output);
}

async function cmdExport(options) {
  const { input, format = 'markdown', output: outputPath, pretty = true } = options;

  if (!input) {
    console.error('Error: --input is required (path to tree JSON file)');
    process.exit(1);
  }

  // Read and parse tree
  const content = readInput(input);
  const tree = parseJSON(content);

  // Export
  const exported = exportTree(tree, format, { pretty: pretty !== 'false' });

  if (outputPath) {
    fs.writeFileSync(path.resolve(outputPath), exported);
    console.log(`Exported to ${outputPath}`);
  } else {
    console.log(exported);
  }
}

async function cmdValidate(options) {
  const { input, format = 'text' } = options;

  if (!input) {
    console.error('Error: --input is required (path to tree JSON file)');
    process.exit(1);
  }

  // Read and parse tree
  const content = readInput(input);
  const tree = parseJSON(content);

  // Validate
  const result = validate(tree);

  if (format === 'json') {
    console.log(JSON.stringify(result, null, 2));
  } else {
    console.log(`Validation Report for: ${tree.name}`);
    console.log('='.repeat(40));
    console.log(`Pattern: ${result.pattern}`);
    console.log(`Score: ${result.score}/100 (${result.scoreLabel})`);
    console.log(`Valid: ${result.valid ? 'Yes' : 'No'}`);
    console.log('');
    console.log('Structure:');
    console.log(`  Total nodes: ${result.structure.total}`);
    console.log(`  Phases: ${result.structure.phase}`);
    console.log(`  Items: ${result.structure.item}`);
    console.log(`  Subtasks: ${result.structure.subtask}`);
    console.log(`  Max depth: ${result.structure.maxDepth}`);
    console.log(`  Balanced: ${result.structure.isBalanced ? 'Yes' : 'No'}`);
    console.log('');

    if (result.issues.total > 0) {
      console.log(`Issues (${result.issues.total}):`);
      for (const issue of result.details) {
        const icon = issue.severity === 'error' ? '❌' : issue.severity === 'warning' ? '⚠️' : 'ℹ️';
        console.log(`  ${icon} ${issue.message}`);
        console.log(`     at: ${issue.path}`);
      }
      console.log('');
    }

    if (result.suggestions.length > 0) {
      console.log('Suggestions:');
      for (const suggestion of result.suggestions) {
        console.log(`  → ${suggestion}`);
      }
    }
  }
}

async function cmdPush(options) {
  const { input, port = 3456, token, host = 'localhost' } = options;

  if (!input) {
    console.error('Error: --input is required (path to tree JSON file)');
    process.exit(1);
  }

  // Check connection first
  console.log(`Checking TreeListy connection at ${host}:${port}...`);
  const status = await checkConnection({ port: parseInt(port), host });

  if (!status.available) {
    console.error(`Cannot connect to TreeListy.`);
    console.error('Make sure TreeListy is open in your browser with MCP bridge enabled.');
    console.error(`Reason: ${status.reason}`);
    process.exit(1);
  }

  console.log('Connected. Pushing tree...');

  // Read and parse tree
  const content = readInput(input);
  const tree = parseJSON(content);

  try {
    const result = await push(tree, { port: parseInt(port), token, host });
    console.log(`✅ ${result.message}`);
    console.log(`   Tree ID: ${result.treeId}`);
    console.log(`   Nodes: ${result.nodeCount}`);
  } catch (e) {
    console.error(`❌ Push failed: ${e.message}`);
    process.exit(1);
  }
}

function cmdHelp() {
  console.log(`
TreeListy CLI v${VERSION}
Hierarchical decomposition and project planning for OpenClaw agents

COMMANDS:
  patterns              List all 21 available patterns
    --name <key>        Show details for a specific pattern
    --detail            Output full JSON schema

  decompose             Create structured tree from text input
    --pattern <key>     Pattern to apply (default: generic)
    --input <text|file> Topic text or file path (or stdin)
    --name <name>       Override the root node name
    --depth <1-4>       Maximum depth (default: 3)
    --format <fmt>      Output format: json, markdown, mermaid

  export                Convert tree JSON to other formats
    --input <file>      Path to tree JSON file (required)
    --format <fmt>      Output format: json, markdown, mermaid, csv, checklist, html
    --output <file>     Write to file instead of stdout

  validate              Check tree structure and quality
    --input <file>      Path to tree JSON file (required)
    --format <fmt>      Output format: text, json

  push                  Send tree to running TreeListy instance
    --input <file>      Path to tree JSON file (required)
    --port <port>       WebSocket port (default: 3456)
    --token <token>     Session token for authentication
    --host <host>       Host address (default: localhost)

  help                  Show this help message
  version               Show version

EXAMPLES:
  # List all patterns
  node treelisty-cli.js patterns

  # Create a WBS for a project
  node treelisty-cli.js decompose --pattern wbs --input "Build a SaaS product"

  # Create tree from structured input
  echo "# My Project
  ## Phase 1
  - Task A
  - Task B" | node treelisty-cli.js decompose --format json

  # Export tree to Mermaid diagram
  node treelisty-cli.js export --input tree.json --format mermaid

  # Validate tree structure
  node treelisty-cli.js validate --input tree.json

  # Push tree to live TreeListy
  node treelisty-cli.js push --input tree.json --port 3456
`);
}

function cmdVersion() {
  console.log(`TreeListy CLI v${VERSION}`);
}

/**
 * Main entry point
 */
async function main() {
  const args = process.argv.slice(2);
  const { command, options } = parseArgs(args);

  try {
    switch (command) {
      case 'patterns':
        await cmdPatterns(options);
        break;
      case 'decompose':
        await cmdDecompose(options);
        break;
      case 'export':
        await cmdExport(options);
        break;
      case 'validate':
        await cmdValidate(options);
        break;
      case 'push':
        await cmdPush(options);
        break;
      case 'help':
      case '--help':
      case '-h':
        cmdHelp();
        break;
      case 'version':
      case '--version':
      case '-v':
        cmdVersion();
        break;
      default:
        if (!command) {
          cmdHelp();
        } else {
          console.error(`Unknown command: ${command}`);
          console.log('Run "treelisty-cli help" for usage.');
          process.exit(1);
        }
    }
  } catch (e) {
    console.error(`Error: ${e.message}`);
    process.exit(1);
  }
}

main();
```

### scripts/validate.js

```javascript
/**
 * TreeListy Validation Module
 * Quality checks and pattern compliance
 *
 * Copyright (c) 2024-2026 Prairie2Cloud LLC
 * Licensed under Apache-2.0
 */

const { getPattern } = require('./patterns');

/**
 * Count nodes at each level
 */
function countNodes(tree) {
  const counts = { root: 0, phase: 0, item: 0, subtask: 0, total: 0 };

  function traverse(node, level = 0) {
    const levelNames = ['root', 'phase', 'item', 'subtask'];
    const levelName = levelNames[Math.min(level, 3)];
    counts[levelName]++;
    counts.total++;

    if (node.children) {
      for (const child of node.children) {
        traverse(child, level + 1);
      }
    }
    if (node.items) {
      for (const item of node.items) {
        traverse(item, level + 1);
      }
    }
    if (node.subtasks) {
      for (const subtask of node.subtasks) {
        traverse(subtask, level + 1);
      }
    }
  }

  traverse(tree, 0);
  return counts;
}

/**
 * Calculate tree depth and balance
 */
function analyzeDepth(tree) {
  const depths = [];

  function traverse(node, depth = 0) {
    let isLeaf = true;

    if (node.children && node.children.length > 0) {
      isLeaf = false;
      for (const child of node.children) {
        traverse(child, depth + 1);
      }
    }
    if (node.items && node.items.length > 0) {
      isLeaf = false;
      for (const item of node.items) {
        traverse(item, depth + 1);
      }
    }
    if (node.subtasks && node.subtasks.length > 0) {
      isLeaf = false;
      for (const subtask of node.subtasks) {
        traverse(subtask, depth + 1);
      }
    }

    if (isLeaf) {
      depths.push(depth);
    }
  }

  traverse(tree, 0);

  const maxDepth = Math.max(...depths);
  const minDepth = Math.min(...depths);
  const avgDepth = depths.reduce((a, b) => a + b, 0) / depths.length;
  const variance = depths.reduce((sum, d) => sum + Math.pow(d - avgDepth, 2), 0) / depths.length;

  return {
    maxDepth,
    minDepth,
    avgDepth: Math.round(avgDepth * 100) / 100,
    depthVariance: Math.round(variance * 100) / 100,
    isBalanced: maxDepth - minDepth <= 1
  };
}

/**
 * Check for missing required fields
 */
function checkRequiredFields(tree) {
  const issues = [];
  const pattern = getPattern(tree.pattern || 'generic');

  function traverse(node, path = '') {
    const nodePath = path ? `${path} > ${node.name}` : node.name;

    // Check name
    if (!node.name || node.name.trim() === '') {
      issues.push({
        severity: 'error',
        path: nodePath,
        message: 'Node has empty or missing name'
      });
    }

    // Check pattern-specific required fields
    if (pattern && pattern.fields) {
      for (const [fieldName, fieldDef] of Object.entries(pattern.fields)) {
        if (fieldDef.required && (node[fieldName] === undefined || node[fieldName] === '')) {
          issues.push({
            severity: 'warning',
            path: nodePath,
            message: `Missing required field: ${fieldDef.label || fieldName}`
          });
        }
      }
    }

    // Recurse
    if (node.children) {
      for (const child of node.children) traverse(child, nodePath);
    }
    if (node.items) {
      for (const item of node.items) traverse(item, nodePath);
    }
    if (node.subtasks) {
      for (const subtask of node.subtasks) traverse(subtask, nodePath);
    }
  }

  traverse(tree);
  return issues;
}

/**
 * Check for orphan nodes (nodes without proper parent linkage)
 */
function checkOrphanNodes(tree) {
  const issues = [];

  function traverse(node, level = 0, path = '') {
    const nodePath = path ? `${path} > ${node.name}` : node.name;

    // Check for misplaced arrays
    if (level === 0 && node.items) {
      issues.push({
        severity: 'warning',
        path: nodePath,
        message: 'Root node should use "children" not "items"'
      });
    }
    if (level === 1 && node.subtasks) {
      issues.push({
        severity: 'warning',
        path: nodePath,
        message: 'Phase node should use "items" not "subtasks"'
      });
    }
    if (level === 2 && node.children) {
      issues.push({
        severity: 'warning',
        path: nodePath,
        message: 'Item node should use "subtasks" not "children"'
      });
    }

    // Recurse
    if (node.children) {
      for (const child of node.children) traverse(child, level + 1, nodePath);
    }
    if (node.items) {
      for (const item of node.items) traverse(item, level + 1, nodePath);
    }
    if (node.subtasks) {
      for (const subtask of node.subtasks) traverse(subtask, level + 1, nodePath);
    }
  }

  traverse(tree);
  return issues;
}

/**
 * Check pattern compliance
 */
function checkPatternCompliance(tree) {
  const issues = [];
  const patternKey = tree.pattern || 'generic';
  const pattern = getPattern(patternKey);

  if (!pattern) {
    issues.push({
      severity: 'error',
      path: tree.name,
      message: `Unknown pattern: ${patternKey}`
    });
    return issues;
  }

  function traverse(node, level = 0, path = '') {
    const nodePath = path ? `${path} > ${node.name}` : node.name;

    // Check type values
    if (node.patternType && pattern.types && pattern.types.length > 0) {
      if (!pattern.types.includes(node.patternType)) {
        issues.push({
          severity: 'info',
          path: nodePath,
          message: `Type "${node.patternType}" not in pattern types: [${pattern.types.join(', ')}]`
        });
      }
    }

    // Recurse
    if (node.children) {
      for (const child of node.children) traverse(child, level + 1, nodePath);
    }
    if (node.items) {
      for (const item of node.items) traverse(item, level + 1, nodePath);
    }
    if (node.subtasks) {
      for (const subtask of node.subtasks) traverse(subtask, level + 1, nodePath);
    }
  }

  traverse(tree);
  return issues;
}

/**
 * Check for empty branches
 */
function checkEmptyBranches(tree) {
  const issues = [];

  function traverse(node, level = 0, path = '') {
    const nodePath = path ? `${path} > ${node.name}` : node.name;

    // Phase without items
    if (level === 1 && (!node.items || node.items.length === 0)) {
      issues.push({
        severity: 'info',
        path: nodePath,
        message: 'Phase has no items'
      });
    }

    // Item without subtasks (only warning if pattern expects tracking)
    if (level === 2 && (!node.subtasks || node.subtasks.length === 0)) {
      const pattern = getPattern(tree.pattern || 'generic');
      if (pattern && pattern.includeTracking) {
        issues.push({
          severity: 'info',
          path: nodePath,
          message: 'Item has no subtasks'
        });
      }
    }

    // Recurse
    if (node.children) {
      for (const child of node.children) traverse(child, level + 1, nodePath);
    }
    if (node.items) {
      for (const item of node.items) traverse(item, level + 1, nodePath);
    }
    if (node.subtasks) {
      for (const subtask of node.subtasks) traverse(subtask, level + 1, nodePath);
    }
  }

  traverse(tree);
  return issues;
}

/**
 * Calculate quality score (0-100)
 */
function calculateScore(tree, allIssues) {
  let score = 100;

  // Deduct for issues
  for (const issue of allIssues) {
    switch (issue.severity) {
      case 'error': score -= 15; break;
      case 'warning': score -= 5; break;
      case 'info': score -= 1; break;
    }
  }

  // Bonus for completeness
  const counts = countNodes(tree);
  if (counts.total >= 10) score += 5;
  if (counts.subtask >= 5) score += 5;

  // Bonus for balance
  const depth = analyzeDepth(tree);
  if (depth.isBalanced) score += 5;

  return Math.max(0, Math.min(100, score));
}

/**
 * Main validation function
 */
function validate(tree) {
  // Collect all issues
  const requiredFieldIssues = checkRequiredFields(tree);
  const orphanIssues = checkOrphanNodes(tree);
  const complianceIssues = checkPatternCompliance(tree);
  const emptyBranchIssues = checkEmptyBranches(tree);

  const allIssues = [
    ...requiredFieldIssues,
    ...orphanIssues,
    ...complianceIssues,
    ...emptyBranchIssues
  ];

  // Analyze structure
  const counts = countNodes(tree);
  const depth = analyzeDepth(tree);
  const score = calculateScore(tree, allIssues);

  // Categorize issues
  const errors = allIssues.filter(i => i.severity === 'error');
  const warnings = allIssues.filter(i => i.severity === 'warning');
  const infos = allIssues.filter(i => i.severity === 'info');

  return {
    valid: errors.length === 0,
    score,
    scoreLabel: score >= 90 ? 'Excellent' : score >= 75 ? 'Good' : score >= 50 ? 'Fair' : 'Needs Work',
    pattern: tree.pattern || 'generic',
    structure: {
      ...counts,
      ...depth
    },
    issues: {
      total: allIssues.length,
      errors: errors.length,
      warnings: warnings.length,
      info: infos.length
    },
    details: allIssues,
    suggestions: generateSuggestions(tree, allIssues, counts, depth)
  };
}

/**
 * Generate improvement suggestions
 */
function generateSuggestions(tree, issues, counts, depth) {
  const suggestions = [];
  const pattern = getPattern(tree.pattern || 'generic');

  if (counts.phase === 0) {
    suggestions.push(`Add ${pattern?.levels[1] || 'phases'} to organize your ${pattern?.levels[0] || 'project'}`);
  }

  if (counts.item === 0 && counts.phase > 0) {
    suggestions.push(`Add ${pattern?.levels[2] || 'items'} under each ${pattern?.levels[1] || 'phase'}`);
  }

  if (!depth.isBalanced) {
    suggestions.push('Consider balancing the tree depth - some branches are much deeper than others');
  }

  if (counts.total < 5) {
    suggestions.push('Consider breaking down your project into more detailed components');
  }

  if (issues.some(i => i.severity === 'error' && i.message.includes('empty'))) {
    suggestions.push('Fill in names for all nodes');
  }

  return suggestions;
}

module.exports = {
  validate,
  countNodes,
  analyzeDepth,
  checkRequiredFields,
  checkOrphanNodes,
  checkPatternCompliance,
  checkEmptyBranches,
  calculateScore
};
```

