---
name: diataxis-writing
description: Diataxis documentation framework practice guide. Provides diagnosis, classification, templates, and quality assessment for four documentation types (Tutorial/How-to/Reference/Explanation).
---

# Diátaxis Documentation Framework Practice

## Quick Start

When creating or refactoring documentation:

### Pre-Writing Questions (Must Ask)

**Before starting, ask the user:**

1. **Language Preference**: "What language should this document be written in?"
   - English / 中文 / Other

2. **Output Method**: "After completion, how would you like to output this document?"
   - Chat message (default)
   - Feishu document (via MCP/mcporter)
   - Local Markdown file
   - GitHub repository
   - Other platforms

### Tool Availability Check (After User Selection)

**After user selects output method, automatically check tool availability:**

```bash
# Run auto-detection (script is in ./scripts/ relative to this skill)
python3 scripts/output-handler.py --detect
```

**Check results:**
- ✅ Tool available → Proceed with selected output method
- ⚠️ Tool not available → Inform user and suggest alternatives

**For Feishu output via MCP:**
- Check if mcporter is installed
- Check if MCP feishu server is configured (typically in `/root/config/mcporter.json` or `~/.mcporter/mcporter.json`)
- Test connection to Feishu MCP server

**If tool not available:**
1. Inform user: "Selected output method [X] is not available"
2. Suggest alternatives: "Available options: [list]"
3. Ask user to confirm alternative or configure tool

### Writing Workflow

After confirming language, output preference, and tool availability:

1. **Identify User Needs** - Use the [Diataxis Compass](references/compass.md) to determine document type
2. **Select Template** - Choose the corresponding template from [templates/](templates/)
3. **Apply Checklist** - Use the corresponding [checklist](references/) during writing
4. **Quality Assessment** - Use the [quality framework](references/quality-framework.md) to evaluate the final draft
5. **Execute Output** - Output using the user's chosen method and language

## Four Documentation Types

Diataxis identifies four fundamentally different documentation types, corresponding to four user needs:

| Type | User Need | Document Purpose | Key Characteristics |
|------|-----------|------------------|---------------------|
| **Tutorial** | Acquire skills (study) | Provide learning experience | Practice-oriented, minimize explanation, concrete steps |
| **How-to Guide** | Apply skills (work) | Help complete tasks | Goal-oriented, assume competence, handle real scenarios |
| **Reference** | Apply skills (work) | Describe technical facts | Neutral description, accurate and complete, structured |
| **Explanation** | Acquire skills (study) | Provide understanding context | Discursive, allows opinions, provides context |

### Type Details

- **Tutorial**: [references/four-types.md#Tutorial](references/four-types.md)
- **How-to Guide**: [references/four-types.md#How-to Guide](references/four-types.md)
- **Reference**: [references/four-types.md#Reference](references/four-types.md)
- **Explanation**: [references/four-types.md#Explanation](references/four-types.md)

## Using the Diataxis Compass

When unsure about document type, use the compass tool: [references/compass.md](references/compass.md)

Ask two questions:
1. **Content Type**: Is it action guidance (action) or cognitive knowledge (cognition)?
2. **User State**: Is the user acquiring skills (acquisition/study) or applying skills (application/work)?

## Common Use Cases

### Use Case 1: Troubleshooting Records → How-to Guide or Explanation

Troubleshooting records typically belong to:
- **How-to Guide**: If it's step-by-step guidance on "how to solve X problem"
- **Explanation**: If it's principle analysis on "why X problem occurred"

Template: [templates/template-troubleshooting.md](templates/template-troubleshooting.md)

### Use Case 2: Experience Summary → How-to Guide or Explanation

- **Best Practices**: How-to Guide (guidance on how to do things correctly)
- **Lessons Learned**: Explanation (explaining why certain approaches are wrong)

Template: [templates/template-best-practices.md](templates/template-best-practices.md)

### Use Case 3: Learning Notes → Tutorial or Explanation

- **Learning Notes**: Tutorial (if containing practical steps)
- **Theory Summary**: Explanation (if conceptual understanding)

Template: [templates/template-learning-notes.md](templates/template-learning-notes.md)

### Use Case 4: Exploratory Sharing → Explanation

Technical exploration, experiment records, and comparative analysis typically belong to Explanation.

Template: [templates/template-exploration.md](templates/template-exploration.md)

## Checklists

Use checklists during and after writing:

- Tutorial: [checklist/checklist-tutorial.md](checklist/checklist-tutorial.md)
- How-to: [checklist/checklist-how-to.md](checklist/checklist-how-to.md)
- Reference: [checklist/checklist-reference.md](checklist/checklist-reference.md)
- Explanation: [checklist/checklist-explanation.md](checklist/checklist-explanation.md)

## Quality Assessment

Use the Functional Quality and Deep Quality framework: [references/quality-framework.md](references/quality-framework.md)

### Functional Quality
- Accuracy, completeness, consistency, usability, precision

### Deep Quality
- Flow, fitting human needs, beauty, anticipating user needs

## Common Mistakes

Avoid the following error patterns: [references/common-mistakes.md](references/common-mistakes.md)

1. **Type Conflation** - Mixing Reference content into Tutorial
2. **Misplacement** - Writing Explanation as Tutorial
3. **Boundary Blur** - Mixing too much explanation into How-to
4. **Structural Misalignment** - Reference not reflecting product architecture

## Language Style

Four types use different language styles: [references/writing-language.md](references/writing-language.md)

- **Tutorial**: "We will...", "Notice...", "Now do X..."
- **How-to**: "If you want X, do Y", "Refer to X documentation for complete options"
- **Reference**: "X inherits Y", "Subcommands: a, b, c", "Must use X"
- **Explanation**: "The reason for X is...", "W is better than Z because..."

## Output Methods

After completing the document, output using the user's chosen method:

### Available Output Methods

1. **Chat Message** - Display directly in conversation (default)
2. **Feishu Document** - Create/update Feishu document via **MCP/mcporter** (requires MCP feishu server)
3. **Local Markdown** - Save as .md file (built-in support)
4. **GitHub Repo** - Commit to code repository (requires MCP github or git)
5. **Other Platforms** - User provides platform and MCP capabilities

**Important:** For Feishu output, always use MCP/mcporter method, NOT channel tools.

### Detect Available Tools

Use [scripts/output-handler.py](scripts/output-handler.py) to auto-detect (script is in `./scripts/` relative to this skill file):

```bash
python3 scripts/output-handler.py --detect
```

### Tool Availability Check

**After user selects output method, check if tool is available:**

1. Run `output-handler.py --detect`
2. Check if selected tool is configured and available
3. If not available:
   - Inform user: "Selected output method [X] is not available"
   - Suggest alternatives from available tools list
   - Ask user to confirm alternative

### Choose Output Method

**Must ask user:** "Document completed, how would you like to output?"

Based on user selection:
- **Chat** → Reply directly
- **Feishu (MCP)** → Use mcporter to call Feishu MCP server
  ```bash
  node /path/to/mcporter/dist/cli.js call feishu doc.create '{"title":"...", "content":"..."}'
  # Note: mcporter path varies by installation, common paths:
  # - ~/.npm/_npx/*/node_modules/mcporter/dist/cli.js
  # - Or use: npx mcporter call feishu doc.create ...
  ```
- **Local** → Call `write` tool or `output-handler.py --output local`
- **GitHub** → Call `output-handler.py --output github`
- **Other** → Ask user to provide MCP server information

### Language Considerations

Output in the user's chosen language:
- If English → Output in English
- If Chinese (中文) → Output in Chinese
- If other → Confirm translation capabilities

### Output Platform Details

Complete platform list and configuration methods: [references/output-platforms.md](references/output-platforms.md)

| Platform | Required Tools | Configuration Difficulty | Use Case |
|----------|---------------|-------------------------|----------|
| Chat | None | - | Quick reply |
| Feishu (MCP) | MCP feishu server | Medium | Team collaboration |
| Local MD | write | Low | Personal knowledge |
| GitHub | MCP github/git | Medium | Tech blog |
| Notion | MCP notion | Medium | Knowledge base |
| Google Docs | MCP google | High | Google ecosystem |

## Theoretical Framework

Complete Diataxis theory:

- **Map Model**: [references/map.md](references/map.md)
- **Theoretical Foundations**: [references/four-types.md](references/four-types.md)
- **Quality Theory**: [references/quality-framework.md](references/quality-framework.md)

## Using Scripts (Optional)

Use the diagnosis script to automatically identify document types (script is in `./scripts/` relative to this skill):

```bash
python3 scripts/diagnose.py <document content or file path>
```

---

**Skill Version**: 1.0  
**Theory Source**: https://diataxis.fr  
**Author**: Zhua Zhua (Created for Master)

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.2.1] - 2026-02-25

### Changed
- Restructured directory: moved checklist files from `references/` to dedicated `checklist/` directory
- Updated checklist reference paths in SKILL.md

### Added
- Created CHANGELOG.md (following Keep a Changelog specification)

## [1.2.0] - 2026-02-25

### Added
- Added output platform reference document (`references/output-platforms.md`)
- Added output handler script (`scripts/output-handler.py`) with auto-detection of available tools
- Added mandatory tool availability check step (before writing workflow)
- Added support for multiple output methods (Chat, Feishu MCP, Local Markdown, GitHub)

### Changed
- Improved output method documentation in SKILL.md, clarified MCP/mcporter usage for Feishu
- Updated script paths to use relative paths (avoid hardcoded absolute paths)
- Extended trigger words list to 40+ items (Chinese and English)

### Fixed
- Fixed script path dependency issues (changed to relative paths)
- Fixed MCP configuration path documentation (supports multiple locations)

---

## [1.1.0] - 2026-02-25

### Added
- Added 4 documentation type checklists:
  - `checklist-tutorial.md` - Tutorial checklist
  - `checklist-how-to.md` - How-to Guide checklist
  - `checklist-reference.md` - Reference checklist
  - `checklist-explanation.md` - Explanation checklist
- Added error logging mechanism and error logs directory (`error-logs/`)
- Added mandatory pre-task checklist (executed when receiving tasks)

### Changed
- Rewrote all files in English (maintain theoretical purity)
- Improved SKILL.md pre-writing questions (clarified language preference and output method)
- Extended trigger words list (includes Chinese and English trigger words)

### Fixed
- Fixed insufficient skill trigger words (expanded from 10+ to 40+)
- Fixed inaccurate document type diagnosis (improved compass tool documentation)

---

## [1.0.0] - 2026-02-25

### Added
- Initial release
- Complete Diataxis theoretical framework (based on https://diataxis.fr)
- Four documentation types detailed (Tutorial, How-to Guide, Reference, Explanation)
- Diataxis Compass decision tool
- Diataxis Map theoretical model
- Quality assessment framework (Functional Quality + Deep Quality)
- Common mistakes documentation
- Four type language style guide
- 8 scenario-based templates:
  - `template-tutorial.md`
  - `template-how-to.md`
  - `template-reference.md`
  - `template-explanation.md`
  - `template-troubleshooting.md`
  - `template-best-practices.md`
  - `template-learning-notes.md`
  - `template-exploration.md`
- Document type diagnosis script (`scripts/diagnose.py`)

---

## Version Notes

### Semantic Versioning (SemVer)

This project follows semantic versioning `Major.Minor.Patch`:

- **Major**: Incompatible API changes or major feature adjustments
- **Minor**: Backward-compatible feature additions
- **Patch**: Backward-compatible bug fixes

### Change Categories

- **Added**: New features
- **Changed**: Changes to existing functionality
- **Deprecated**: Features to be removed in future (deprecation notices)
- **Removed**: Removed features
- **Fixed**: Bug fixes
- **Security**: Security improvements or vulnerability fixes

---

## Version History Summary

| Version | Release Date | Key Changes |
|---------|-------------|-------------|
| 1.2.1 | 2026-02-25 | Checklist directory restructuring + CHANGELOG creation |
| 1.2.0 | 2026-02-25 | Output management capabilities enhanced |
| 1.1.0 | 2026-02-25 | Checklists and error logging mechanism |
| 1.0.0 | 2026-02-25 | Initial release |

---

**Last Updated**: 2026-02-25  
**Maintainer**: Zhua Zhua  
**Theory Source**: https://diataxis.fr

### README.md

# Diataxis Writing Skill

A comprehensive skill for creating high-quality documentation using the Diataxis framework.

## Overview

This skill provides complete guidance for creating documentation based on the [Diataxis framework](https://diataxis.fr), including:

- **Four documentation types**: Tutorial, How-to Guide, Reference, Explanation
- **Decision tools**: Diataxis Compass for type selection
- **Templates**: 8 scenario-based templates
- **Checklists**: Quality checklists for each type
- **Diagnosis tools**: Automatic document type detection

## Installation

### For OpenClaw Users

Copy this skill to your workspace:

```bash
cp -r diataxis-writing /root/.openclaw/workspace/skills/
```

### Requirements

- Python 3.8+
- Node.js 18+ (for MCPorter integration)

## Usage

The skill automatically triggers when you mention:

- Documentation creation or writing tasks
- Diataxis framework
- Document type selection
- Troubleshooting records
- Experience summaries
- Learning notes
- Best practices
- Technical sharing

### Example Triggers

- "Help me write a tutorial"
- "What type of documentation should this be?"
- "Create a how-to guide for..."
- "Check my documentation structure"

## Project Structure

```
diataxis-writing/
├── SKILL.md              # Core skill guide
├── CHANGELOG.md          # Version history
├── .gitignore           # Git ignore rules
│
├── checklist/           # Quality checklists (4 files)
├── references/          # Theoretical references (7 files)
├── templates/           # Documentation templates (8 files)
└── scripts/             # Helper scripts (2 files)
```

## Features

### 1. Type Diagnosis

Automatically identifies the appropriate documentation type using the Diataxis Compass.

### 2. Templates

8 scenario-based templates:
- Tutorial
- How-to Guide
- Reference
- Explanation
- Troubleshooting
- Best Practices
- Learning Notes
- Exploratory Sharing

### 3. Checklists

Quality checklists for each documentation type to ensure consistency and completeness.

### 4. Output Management

Support for multiple output methods:
- Chat response
- Feishu documents (via MCP)
- Local Markdown files
- GitHub repositories

## Development

### Version History

See [CHANGELOG.md](CHANGELOG.md) for detailed version history.

### Contributing

This skill follows the [Diataxis framework](https://diataxis.fr) strictly. Any contributions should:

1. Respect the official Diataxis terminology
2. Maintain the four-type structure
3. Include proper citations to diataxis.fr

## License

This skill is based on the official Diataxis framework from https://diataxis.fr.

## Acknowledgments

- **Diataxis Framework**: [Daniele Procida](https://vurt.eu) and contributors
- **Official Documentation**: https://diataxis.fr
- **Skill Creator Pattern**: Based on Anthropic's skill-creator guidelines

## Resources

- [Diataxis Official Documentation](https://diataxis.fr)
- [Diataxis GitHub Repository](https://github.com/evildmp/diataxis-documentation-framework)
- [OpenClaw Documentation](https://docs.openclaw.ai)

---

**Version**: 1.2.1  
**Last Updated**: 2026-02-25  
**Maintainer**: Zhua Zhua

### checklist/checklist-explanation.md

# Explanation Checklist

Theory Source: https://diataxis.fr/explanation/

---

## Core Checklist Items

### Understanding-Oriented

- [ ] Is understanding the goal?
- [ ] Is context and background provided?
- [ ] Does it answer "why"?

### Connectivity

- [ ] Are connections to other concepts established?
- [ ] Is a web of understanding woven?
- [ ] Are analogies used to aid understanding?

### Context

- [ ] Is historical background provided?
- [ ] Are design decisions explained?
- [ ] Are technical constraints discussed?
- [ ] Are specific examples mentioned?

### Multiple Perspectives

- [ ] Is the topic discussed from multiple angles?
- [ ] Are different viewpoints acknowledged?
- [ ] Are alternatives weighed?
- [ ] Are differing opinions allowed?

### Boundary Control

- [ ] Are topic boundaries clear?
- [ ] Is instructional content avoided?
- [ ] Is technical description avoided?
- [ ] Is it discursive rather than instructional?

### Language Style

- [ ] Is explanatory language used?
- [ ] Are judgments and opinions appropriately expressed?
- [ ] Is context provided to help readers?
- [ ] Are different approaches weighed?

### Readability

- [ ] Is it suitable for reading away from the product?
- [ ] Can it be "read in the bath"?
- [ ] Does it have discursive flow?

---

## Common Mistakes Checklist

### ❌ Mistake: Mixing in Instruction

**Problem**: "To do X, you should..."

**Fix**: 
- Remove instructional content
- Change to discussing "why X is good"
- Link to How-to

### ❌ Mistake: Mixing in Reference

**Problem**: Pure fact lists, parameter descriptions

**Fix**:
- Add explanation and context
- Discuss "why designed this way"
- Link to Reference

### ❌ Mistake: Unclear Boundaries

**Problem**: Topic scope too large or small

**Fix**:
- Clearly define topic boundaries
- Focus on one "topic"
- Can implicitly have "About..." prefix

### ❌ Mistake: Single Perspective

**Problem**: Only presenting one viewpoint

**Fix**:
- Add multi-angle analysis
- Discuss alternatives
- Acknowledge different opinions

### ❌ Mistake: Lacking Connections

**Problem**: Discussing topic in isolation

**Fix**:
- Establish connections to other concepts
- Use analogies
- Place in larger context

---

## Quality Assessment

### Functional Quality

- [ ] **Accuracy**: Is information accurate?
- [ ] **Completeness**: Are key aspects of the topic covered?
- [ ] **Consistency**: Is the argumentation self-consistent?
- [ ] **Clarity**: Is it easy to understand?

### Deep Quality

- [ ] **Enlightening**: Does it bring new understanding?
- [ ] **Coherence**: Is the argumentation coherent?
- [ ] **Depth**: Is it deep rather than superficial?
- [ ] **Breadth**: Does it cover multiple perspectives?

---

## Quick Diagnosis

### If Explanation Feels Wrong, Check:

1. **Readers ask "how to"?** → Link to How-to
2. **Readers ask "what is"?** → Link to Reference
3. **Discussion boring?** → Add analogies and examples
4. **Difficult to understand?** → Establish more connections
5. **Scope unclear?** → Redefine boundaries

---

## Explanation Writing Patterns

### Historical Background Pattern

```
Topic
├── Origins
├── Development History
├── Key Turning Points
└── Current State
```

### Design Decision Pattern

```
Decision Topic
├── Problem Background
├── Considered Options
├── Final Choice
├── Reasons for Choice
└── Tradeoffs and Compromises
```

### Concept Comparison Pattern

```
Comparison Topic
├── Concept A
├── Concept B
├── Similarities
├── Differences
└── Use Cases
```

### Principle Analysis Pattern

```
Principle Topic
├── Problem Definition
├── Core Mechanism
├── How It Works
├── Influencing Factors
└── Practical Applications
```

---

## Usage Recommendations

### During Writing

Ask: "Can this help readers understand?"

### After Writing

Ask: "Does this explanation allow reflection?"

### When Refactoring

Identify mixed instruction and description, separate to corresponding documents.

---

**Version**: 1.0  
**Source**: https://diataxis.fr/explanation/  
**Compiled by**: Zhua Zhua

### checklist/checklist-how-to.md

# How-to Guide Checklist

Theory Source: https://diataxis.fr/how-to-guides/

---

## Core Checklist Items

### Problem Definition

- [ ] Is the specific problem or goal clearly stated?
- [ ] Is the problem defined from user perspective rather than machine perspective?
- [ ] Does the title accurately describe what the guide shows?

### User Assumptions

- [ ] Is user assumed to have basic competence?
- [ ] Is teaching basic knowledge avoided?
- [ ] Is focus on guiding action rather than teaching?

### Step Design

- [ ] Are steps arranged in logical order?
- [ ] Is real-world complexity considered?
- [ ] Are branches and alternative paths provided (where applicable)?
- [ ] Are different approaches for different scenarios explained?

### Practicality

- [ ] Is the solution executable?
- [ ] Are unnecessary details omitted?
- [ ] Is focus on helping users complete tasks?

### Flow

- [ ] Do steps transition smoothly?
- [ ] Does it match user's thinking and working patterns?
- [ ] Is context switching avoided?
- [ ] Does user need to hold unresolved thoughts for long periods?

### Naming

- [ ] Do titles clearly describe guide content?
- [ ] Is "How to..." format used?
- [ ] Are titles search-engine friendly?

### Language Style

- [ ] Are conditional imperatives used ("if you want X, do Y")?
- [ ] Is lengthy explanation avoided?
- [ ] Are links to Reference provided for complete information?

### Real-World Adaptation

- [ ] Are different environments and scenarios considered?
- [ ] Are prerequisites and dependencies explained?
- [ ] Are possible risks and warnings provided?
- [ ] Is troubleshooting guidance included?

---

## Common Mistakes Checklist

### ❌ Mistake: Writing from Machine Perspective

**Problem**: "To shut off the flow of water, turn the tap clockwise"

**Fix**: 
- Start from user needs
- "To stop the leak, turn the valve clockwise until water flow stops completely"

### ❌ Mistake: Mixing in Tutorial Content

**Problem**: Teaching basic concepts or skills

**Fix**:
- Assume users have basic competence
- Focus on solving specific problems
- Move teaching content to Tutorial

### ❌ Mistake: Mixing in Explanation Content

**Problem**: Explaining why, historical background, principles

**Fix**:
- Remove explanation or move to Explanation
- Keep focus on "how to"
- Link to related explanation documents

### ❌ Mistake: Linear Thinking

**Problem**: Only providing single path, not considering branches

**Fix**:
- Identify different scenarios
- Provide "if X, then Y" branches
- Explain alternatives

### ❌ Mistake: Lacking Context

**Problem**: Assuming users know when to use this

**Fix**:
- Explain applicable scenarios
- Explain inapplicable scenarios
- Provide related guide links

### ❌ Mistake: Vague Titles

**Problem**: "Integrating Application Performance Monitoring"

**Fix**:
- "How to Integrate Application Performance Monitoring"
- "How to Choose the Right Database Configuration"

---

## Quality Assessment

### Functional Quality

- [ ] **Accuracy**: Are steps correct?
- [ ] **Completeness**: Are key scenarios covered?
- [ ] **Consistency**: Is terminology and format consistent?
- [ ] **Usability**: Can users successfully complete tasks?

### Deep Quality

- [ ] **Flow**: Does the guide feel natural like a helper handing you tools?
- [ ] **Anticipation**: Does it anticipate user questions?
- [ ] **Adaptability**: Does it adapt to different use cases?
- [ ] **Trust**: Do users trust this guide?

---

## Quick Diagnosis

### If How-to Feels Wrong, Check:

1. **Users can't complete task?** → Verify step accuracy and completeness
2. **Users ask "when do I use this"?** → Add applicable scenario descriptions
3. **Users encounter unexpected situations?** → Add branches and troubleshooting
4. **Users feel steps are jumpy?** → Add intermediate steps or prerequisite explanations
5. **Users overwhelmed by details?** → Omit non-essential information, link to Reference

---

## Tutorial vs How-to Quick Comparison

| Checkpoint | Tutorial | How-to |
|------------|----------|--------|
| **Goal** | Learning | Complete task |
| **User** | Beginner | Competent user |
| **Explanation** | Minimize | Link to Reference |
| **Path** | Single | Can branch |
| **Responsibility** | Teacher responsible | User responsible |
| **Environment** | Controlled | Real world |

---

## Usage Recommendations

### During Writing

After each section, ask: "Can this help users complete tasks?"

### After Writing

Have target users test and observe if they can complete tasks smoothly.

### When Refactoring

Identify mixed content from other types and separate to corresponding documents.

---

**Version**: 1.0  
**Source**: https://diataxis.fr/how-to-guides/  
**Compiled by**: Zhua Zhua

### checklist/checklist-reference.md

# Reference Checklist

Theory Source: https://diataxis.fr/reference/

---

## Core Checklist Items

### Content Nature

- [ ] Is it purely descriptive?
- [ ] Is instruction and explanation avoided?
- [ ] Does it only state facts?

### Accuracy

- [ ] Is all information accurate?
- [ ] Are there any ambiguous or uncertain statements?
- [ ] Has it been verified?

### Completeness

- [ ] Are all necessary information covered?
- [ ] Are any parameters, options, or features missing?
- [ ] Are edge cases explained?

### Structure

- [ ] Does structure reflect product architecture?
- [ ] Are standard patterns used?
- [ ] Is it easy to look up?

### Consistency

- [ ] Is terminology consistent?
- [ ] Is format uniform?
- [ ] Is naming standardized?

### Conciseness

- [ ] Is it as concise as possible?
- [ ] Is redundancy avoided?
- [ ] Is decorative language removed?

### Examples

- [ ] Are usage examples provided?
- [ ] Are examples concise and non-distracting?
- [ ] Do examples illustrate typical usage?

### Warnings and Limitations

- [ ] Are usage limitations explained?
- [ ] Are necessary warnings provided?
- [ ] Are error conditions described?

---

## Language Style Checklist

### ✅ Correct Statements

- "Django's default logging configuration inherits Python's defaults"
- "Subcommands: a, b, c, d, e, f"
- "Must use X"
- "Must not apply Y unless Z"
- "Parameter X type is string"

### ❌ Avoid Statements

- "We recommend using debug=False because it's more secure" (advice - delete or move to How-to)
- "The history of this feature dates back to..." (explanation - link to Explanation)
- "To use run(), first create app..." (instruction - link to How-to)

---

## Common Mistakes Checklist

### ❌ Mistake: Mixing in Instruction

**Problem**: "To use this feature, you need to first..."

**Fix**: 
- Remove instruction parts
- Link to How-to Guide
- Keep purely descriptive

### ❌ Mistake: Mixing in Explanation

**Problem**: "This design is because of historical reasons..."

**Fix**:
- Remove explanation
- Link to Explanation
- Only describe "what it is"

### ❌ Mistake: Lacking Structure

**Problem**: Information organized chaotically

**Fix**:
- Organize by product architecture
- Use standard patterns
- Add clear hierarchy

### ❌ Mistake: Inconsistency

**Problem**: Inconsistent terminology or format

**Fix**:
- Unify terminology
- Unify format
- Establish naming conventions

### ❌ Mistake: Too Verbose

**Problem**: Contains unnecessary descriptions

**Fix**:
- Remove redundant information
- Keep concise
- Only retain necessary facts

---

## Quality Assessment

### Functional Quality

- [ ] **Accuracy**: Is information 100% accurate?
- [ ] **Completeness**: Is all necessary information covered?
- [ ] **Consistency**: Is terminology and format completely consistent?
- [ ] **Usability**: Can users quickly find needed information?

### Deep Quality

- [ ] **Lookup Flow**: Is it intuitive like consulting a map?
- [ ] **Structure Clarity**: Does structure reflect product architecture?
- [ ] **Trust**: Is information authoritative and reliable?
- [ ] **Aesthetics**: Is layout clear and readable?

---

## Quick Diagnosis

### If Reference Feels Wrong, Check:

1. **Users can't find information?** → Improve structure and index
2. **Information inaccurate?** → Verify and update
3. **Users ask "how to use"?** → Link to How-to
4. **Users ask "why"?** → Link to Explanation
5. **Content verbose?** → Remove non-essential information

---

## Reference Organization Patterns

### API Reference

```
Module/Class Name
├── Overview (one-sentence description)
├── Parameters/Attributes
│   ├── Name
│   ├── Type
│   ├── Description
│   └── Default Value
├── Methods
│   ├── Method Name
│   ├── Parameters
│   ├── Return Value
│   └── Example
└── Related Links
```

### Command Reference

```
Command Name
├── Syntax
├── Description (one sentence)
├── Subcommands/Options
│   ├── Name
│   ├── Description
│   └── Example
├── Return Value/Output
├── Error Conditions
└── Related Commands
```

### Configuration Reference

```
Configuration Item
├── Name
├── Type
├── Default Value
├── Valid Range
├── Description
└── Example
```

---

## Usage Recommendations

### During Writing

Always ask: "Is this purely descriptive?"

### After Writing

Verify accuracy of all information.

### When Refactoring

Identify and remove mixed instruction and explanation.

---

**Version**: 1.0  
**Source**: https://diataxis.fr/reference/  
**Compiled by**: Zhua Zhua

### checklist/checklist-tutorial.md

# Tutorial Checklist

Theory Source: https://diataxis.fr/tutorials/

---

## Core Checklist Items

### Learning Objectives

- [ ] Is it clear what learners will accomplish?
- [ ] Is the final outcome shown at the beginning?
- [ ] Are learning objectives specific and achievable?

### Step Design

- [ ] Does each step produce visible results?
- [ ] Are there clear causal relationships between steps?
- [ ] Are expected output examples provided?
- [ ] Is it pointed out what learners should notice?

### Narrative Coherence

- [ ] Is there a "narrative of the expected" (telling learners what they'll see)?
- [ ] Are there clues helping learners confirm they're on the right track?
- [ ] Are possible surprising outputs warned in advance?

### Explanation Control

- [ ] Is explanation minimized?
- [ ] Is necessary explanation concise enough?
- [ ] Is in-depth explanation provided via links rather than written directly?

### Concreteness

- [ ] Is focus on concrete problems, actions, results?
- [ ] Are abstract concepts and general principles avoided?
- [ ] Can learners generalize patterns from concrete examples themselves?

### Option Handling

- [ ] Are unnecessary options and alternatives ignored?
- [ ] Is only a single path provided for completing the learning objective?
- [ ] Are "you can do this, or you can do that" statements avoided?

### Reliability

- [ ] Is every step verified to succeed?
- [ ] Are uncertainty factors that could cause failure eliminated?
- [ ] Are prerequisites clearly listed?
- [ ] Are environment requirements clearly explained?

### Language Style

- [ ] Is first-person plural "we will..." used?
- [ ] Are clear imperatives used ("do X", "now do Y")?
- [ ] Are expected output descriptions provided ("output should look like...")?
- [ ] Are orientation clues included ("notice...", "remember...", "let's check...")?

### Repetition Support

- [ ] Can learners repeat steps?
- [ ] Are operations reversible or resettable?
- [ ] Are learners encouraged to build confidence through repetition?

### Sense of Achievement

- [ ] Can learners gain a sense of achievement?
- [ ] Is the final outcome meaningful?
- [ ] Is learner achievement appropriately acknowledged?

---

## Common Mistakes Checklist

### ❌ Mistake: Mixing Too Much Explanation

**Problem**: Explaining principles, background, why in Tutorial

**Fix**: 
- Remove explanation or move to Explanation
- Keep minimal explanation ("We use HTTPS because it's more secure")
- Add links to detailed explanations

### ❌ Mistake: Providing Multiple Options

**Problem**: "You can use method A, or you can use method B"

**Fix**:
- Choose one method
- Ignore alternatives
- Maintain single path

### ❌ Mistake: Lacking Visible Results

**Problem**: Results only after multiple steps, or results are invisible

**Fix**:
- Break down steps, each with results
- Ensure results are observable
- Provide expected output examples

### ❌ Mistake: Lacking Expected Narrative

**Problem**: Learners don't know what will happen

**Fix**:
- Add "you will see..."
- Describe expected outputs
- Provide normal/abnormal output examples

### ❌ Mistake: Assuming Prior Knowledge

**Problem**: Not stating prerequisites

**Fix**:
- Clearly list prerequisites
- Explain required environment
- Provide environment setup guidance

---

## Quality Assessment

### Functional Quality

- [ ] **Accuracy**: Are all steps correct?
- [ ] **Completeness**: Are any necessary steps missing?
- [ ] **Consistency**: Is terminology and format consistent?
- [ ] **Usability**: Can learners complete it independently?

### Deep Quality

- [ ] **Flow**: Do steps flow naturally?
- [ ] **Confidence Building**: Does it help learners build confidence?
- [ ] **Enjoyment**: Is the learning process enjoyable?
- [ ] **Anticipation**: Does it anticipate learner confusion points?

---

## Quick Diagnosis

### If Tutorial Feels Wrong, Check:

1. **Learners are lost?** → Add expected narrative and clues
2. **High step failure rate?** → Verify reliability and prerequisites
3. **Learners ask "why"?** → Add minimal explanation or links
4. **Learners feel frustrated?** → Break down steps, increase visible results
5. **Learners feel confused?** → Point out what to notice

---

## Usage Recommendations

### During Writing

Check against checklist after each section.

### After Writing

Complete a full check after finishing the draft.

### When Refactoring

Identify problem types and fix targetedly.

---

**Version**: 1.0  
**Source**: https://diataxis.fr/tutorials/  
**Compiled by**: Zhua Zhua

### references/common-mistakes.md

# Diataxis Common Mistake Patterns

Theory Source: https://diataxis.fr/

---

## Mistake 1: Type Conflation

### Problem Description

Mixing content from different types together, causing boundary blur.

### Common Manifestations

- Mixing大量 explanation into Tutorial
- Mixing Reference content into How-to
- Mixing instructional language into Reference
- Mixing operational steps into Explanation

### Why It's Harmful

1. **Destroys flow** - Readers forced to switch thinking modes
2. **Reduces usability** - Hard to find needed content
3. **Confuses purpose** - Unclear what document is trying to do

### Fix Methods

1. Identify confused content
2. Separate to corresponding type documents
3. Use links to connect related documents
4. Maintain purity of each type

### Example

**❌ Wrong (Explanation mixed into Tutorial)**:
```markdown
## Creating Django Project

First, we need to understand Django is an MTV framework,
its design philosophy is... (500 words of explanation)

Now run: django-admin startproject mysite
```

**✅ Correct**:
```markdown
## Creating Django Project

Run the following command:

```
django-admin startproject mysite
```

This will create a project structure containing...

> Want to understand Django's design philosophy? Read [Django Architecture Explanation](...)
```

---

## Mistake 2: Tutorial vs How-to Confusion

### Problem Description

Unable to distinguish Tutorial (learning-oriented) from How-to (task-oriented).

### Common Manifestations

**Tutorial written as How-to**:
- Assumes reader has competence
- Lacks learning guidance
- No expected narrative
- Lacks checkpoints

**How-to written as Tutorial**:
- Teaches basic knowledge
- Over-explains
- Single path
- Eliminates all surprises

### Fix Methods

Ask: **Is the user learning or working?**

- Learning → Tutorial
- Working → How-to

### Example

**❌ Tutorial written as How-to**:
```markdown
## Installing Python

Download Python installer, run, done.
```

**✅ Tutorial correct**:
```markdown
## Installing Python

In this tutorial, we will install Python and verify installation success.

### Step 1: Download Installer

Visit python.org, click download button...
You will see an installer file.

### Step 2: Run Installer

Double-click the installer. Note to check "Add Python to PATH" option.
...
```

---

## Mistake 3: Reference vs Explanation Confusion

### Problem Description

Unable to distinguish Reference (factual description) from Explanation (understanding discussion).

### Common Manifestations

**Reference written as Explanation**:
- Contains "why" explanations
- Discusses design decisions
- Adds opinions and judgments

**Explanation written as Reference**:
- Pure fact lists
- Lacks context and connections
- No multi-angle discussion

### Fix Methods

Ask: **Is user looking up while working or understanding while learning?**

- Looking up while working → Reference
- Understanding while learning → Explanation

### Example

**❌ Reference written as Explanation**:
```markdown
## API Parameters

`timeout` parameter set to 30 seconds, this is because we found through testing that
most requests complete within 30 seconds, and this value achieves good balance
between performance and reliability...
```

**✅ Reference correct**:
```markdown
## API Parameters

`timeout` (integer, default: 30)
Request timeout time (seconds). Requests not completed within this time will be terminated.
Valid range: 1-300
```

---

## Mistake 4: Structural Misalignment

### Problem Description

Document structure doesn't reflect content type or product architecture.

### Common Manifestations

**Reference structure doesn't reflect product architecture**:
- Organizing API reference by functionality
- Rather than by module/class

**Documentation set lacks four types**:
- Only Tutorial and Reference
- Missing How-to and Explanation

### Fix Methods

1. Reference organized by product architecture
2. Ensure all four types are covered
3. Use Diataxis map to check completeness

---

## Mistake 5: Boundary Blur

### Problem Description

Allowing boundaries between adjacent types to blur.

### Natural Affinity Relationships

```
Tutorial ←→ How-to (both guide action)
     ↓           ↓
Serve study   Serve work
     ↑           ↑
Explanation ←→ Reference (both provide knowledge)
```

### Common Manifestations

- Tutorial and How-to completely merged
- Explanation seeps into Reference
- How-to becomes Tutorial

### Fix Methods

1. Use compass tool to clearly classify
2. Keep type boundaries clear
3. Handle cross-needs through links rather than mixing

---

## Mistake 6: Misplacement

### Problem Description

Placing content in wrong type.

### Common Manifestations

**Explanation as Tutorial**:
- Reader wants to learn, but gets theoretical explanation
- Lacks practical steps

**Reference as Guide**:
- Reader wants to complete task, but sees parameter lists
- Lacks operational guidance

### Fix Methods

Use compass to reclassify:
1. Determine content type (action/cognition)
2. Determine user state (acquisition/application)
3. Move to correct type

---

## Mistake 7: Lacking Type Awareness

### Problem Description

Creator unaware of the four type distinctions.

### Common Manifestations

- Writing randomly, not considering type
- One document tries to meet all needs
- Chaotic structure

### Fix Methods

1. Learn Diataxis basic theory
2. Determine document type before writing
3. Apply corresponding type specifications

---

## Error Diagnosis Flow

```
Discover document problem
    ↓
Ask: What type of problem?
    ├─ Content mixed? → Type conflation
    ├─ Tutorial/How-to confused? → Mistake 2
    ├─ Reference/Explanation confused? → Mistake 3
    ├─ Structure chaotic? → Structural misalignment
    ├─ Boundaries unclear? → Boundary blur
    └─ Placement wrong? → Mistake 6
    ↓
Use compass to reclassify
    ↓
Separate confused content
    ↓
Move to correct type
```

---

## Prevention Strategies

### Before Writing

1. Use compass to determine type
2. Check corresponding checklist
3. Clarify document goal

### During Writing

1. Always pay attention to type boundaries
2. Avoid temptations (explanation, options, etc.)
3. Use links rather than mixing

### After Writing

1. Verify with checklist
2. Identify type conflation
3. Separate and reorganize

---

## Usage Recommendations

### When Diagnosing

Identify problems against mistake patterns.

### When Refactoring

Prioritize fixing type conflation and misplacement.

### When Preventing

Clarify type before writing, stay alert during writing.

---

**Version**: 1.0  
**Source**: https://diataxis.fr/  
**Compiled by**: Zhua Zhua

### references/compass.md

# The Diataxis Compass - Documentation Type Decision Tool

Theory Source: https://diataxis.fr/compass/

---

## Why the Compass is Needed

The Diataxis map is an effective reminder of the different kinds of documentation and their relationship, and it accords well with intuitions about documentation.

However, intuition is not always to be relied upon. Often when working with documentation, an author is faced with the question: 
- "What form of documentation is this?"
- "What form of documentation is needed here?"

Worse, sometimes intuition provides an immediate answer that is also **wrong**.

A map is most powerful in unfamiliar territory when we also have a **compass** to guide us.

---

## The Compass Table

The Diataxis compass is something like a truth-table or decision-tree of documentation. It reduces a more complex, two-dimensional problem to its simpler parts, and provides the author with a course-correction tool.

| If the content… | …serves the user's… | …then it must belong to… |
|----------------|-------------------|------------------------|
| informs action | acquisition of skill | **Tutorial** |
| informs action | application of skill | **How-to Guide** |
| informs cognition | application of skill | **Reference** |
| informs cognition | acquisition of skill | **Explanation** |

---

## How to Use the Compass

Ask only **two questions**:

### Question 1: Action or Cognition?

**Action**
- Practical steps, doing
- Guiding what the user does
- Contains serialized actions

**Cognition**
- Theoretical or propositional knowledge, thinking
- Providing facts, descriptions, context
- User consults rather than executes

### Question 2: Acquisition or Application?

**Acquisition = Study**
- User is learning new skills
- Needs learning experience
- Building competence and understanding

**Application = Work**
- User already has competence
- Needs to complete specific tasks
- Applying existing skills

---

## Usage Scenarios

### Scenario 1: Creating New Document

```
User question: "I want to write documentation about X technology"

Q1: Content type?
→ Guiding users to operate X technology → Action

Q2: User state?
→ User is learning X for the first time → Acquisition

Answer: Tutorial
```

### Scenario 2: Troubleshooting Record

```
User question: "I encountered X problem, solved it, want to record it"

Q1: Content type?
→ Guiding how to avoid/solve X problem → Action

Q2: User state?
→ Reader has basic competence, needs to solve specific problem → Application

Answer: How-to Guide
```

### Scenario 3: Technical Principle Analysis

```
User question: "I want to explain why we chose X architecture"

Q1: Content type?
→ Providing context, reasons, tradeoffs → Cognition

Q2: User state?
→ Reader wants to understand design decisions → Acquisition

Answer: Explanation
```

### Scenario 4: API Documentation

```
User question: "I need to write API endpoint documentation"

Q1: Content type?
→ Describing facts, parameters, return values → Cognition

Q2: User state?
→ Developer looks up while working → Application

Answer: Reference
```

---

## Use Terms Flexibly

When making preliminary judgments, use compass terms flexibly:

- **Action**: Practical steps, doing, guidance
- **Cognition**: Theoretical knowledge, thinking, facts, description
- **Acquisition**: Learning, study, building competence
- **Application**: Work, applying skills

---

## Application Levels

The compass can be applied at different levels:

### Sentence and Vocabulary Level

Check individual paragraphs or sentences:
- "Is this paragraph guiding action or providing knowledge?"
- "Is this sentence assuming the user is learning or working?"

### Document Level

Overall document assessment:
- "What is the main purpose of the entire document?"
- "What state is the target reader in?"

### Documentation Set Level

Planning documentation structure:
- "Does our documentation set cover all four types?"
- "Which types are missing or over-represented?"

---

## Common Confusion Scenarios

### Confusion 1: "Tutorial and How-to are similar, how to distinguish?"

**Key Difference**: Is the user learning or working?

| Tutorial | How-to |
|----------|--------|
| Learning experience | Task-oriented |
| Building basic competence | Assumes existing competence |
| Eliminates the unexpected | Prepares for the unexpected |
| Single path | Multiple branching paths |
| Teacher responsible | User responsible |

### Confusion 2: "Reference and Explanation both have theoretical knowledge"

**Key Difference**: Is the user looking up while working or understanding while learning?

| Reference | Explanation |
|-----------|-------------|
| Look up during work | Read while learning |
| Factual description | Contextual discussion |
| Neutral and authoritative | Allows opinions |
| Structured | Discursive |
| Like a map | Like an article |

### Confusion 3: "Can a document mix multiple types?"

**Answer**: Should avoid, but can handle through links.

**Best Practice**:
- Keep document types pure
- When other type content is needed, link to corresponding document
- Example: When Tutorial needs explanation, write "We use HTTPS because it's safer (see 'Secure Communication Principles' for details)"

---

## Compass Limitations

The compass is a decision tool, not an automatic classifier. It forces you to stop and reconsider, but judgment still requires human wisdom.

### When the Compass is Not Enough

1. **Complex documentation sets** - When multi-level structure is needed
2. **Multiple user types** - When same product targets different user groups
3. **Edge cases** - When some content is truly hard to classify

### Solutions

Refer to: [references/complex-hierarchies.md](references/complex-hierarchies.md) (to be created)

---

## Quick Decision Flow

```
Start
  ↓
Q: Does content inform action or cognition?
  ├─ Action → Q: Is user acquiring or applying skills?
  │           ├─ Acquiring → Tutorial
  │           └─ Applying → How-to
  └─ Cognition → Q: Is user acquiring or applying skills?
              ├─ Acquiring → Explanation
              └─ Applying → Reference
  ↓
Confirm: Does it match the type characteristics?
  ├─ Yes → Done
  └─ No → Re-evaluate or check common mistakes
```

---

**Version**: 1.0  
**Source**: https://diataxis.fr/compass/  
**Compiled by**: Zhua Zhua

### references/four-types.md

# Diataxis Four Documentation Types - Detailed Guide

Theory Source: https://diataxis.fr

---

## Core Framework

Diataxis identifies four documentation types based on two dimensions:

1. **Action vs Cognition** - Is the document guiding action or providing knowledge?
2. **Acquisition vs Application** - Is the user learning or working?

```
                    ACTION                 COGNITION
                    ───────                ─────────
        ACQUISITION │                      │              │
        (Study)     │   Tutorial           │  Explanation │
                    │                      │              │
                    ─────────────────────────────────────
        APPLICATION │                      │              │
        (Work)      │   How-to Guide       │  Reference   │
                    │                      │              │
```

---

## Tutorial

**User Need**: Acquire skills (study)  
**Document Purpose**: Provide learning experience  
**Core Characteristic**: Learning-oriented

### Definition

A tutorial is a lesson that takes a student by the hand through a learning experience. A tutorial is always practical: the user does something under the guidance of an instructor.

### Key Principles

1. **Show where you're going** - Tell learners what they'll accomplish upfront
2. **Deliver visible results early and often** - Each step produces comprehensible results
3. **Maintain a narrative of the expected** - Continuous feedback that learners are on the right track
4. **Point out what to notice** - Learning requires reflection
5. **Encourage repetition** - Repetition builds skill
6. **Ruthlessly minimize explanation** - Tutorials are not the place for explanation
7. **Focus on the concrete** - Focus on this problem, this action, this result
8. **Ignore options and alternatives** - Guide learners to successful completion
9. **Aspire to perfect reliability** - Tutorials must inspire confidence

### Language Style

- "We will..." - First-person plural affirms tutor-learner relationship
- "In this tutorial, we will..." - Describe what learners will accomplish
- "First, do x. Now, do y." - No room for ambiguity
- "The output should look like..." - Give learners clear expectations
- "Notice...", "Remember...", "Let's check..." - Give learners plenty of clues

### Common Mistakes

- Mixing in too much explanation
- Providing options and alternatives
- No visible results between steps
- Lacking expected narrative

### Example Scenarios

- Getting started guides for new technologies
- Step-by-step guidance for first-time tool use
- Practice projects for skill development

---

## How-to Guide

**User Need**: Apply skills (work)  
**Document Purpose**: Help complete tasks  
**Core Characteristic**: Goal-oriented

### Definition

A how-to guide is directions that guide the reader through a problem or towards a result. A how-to guide helps the user get something done, correctly and safely; it guides the user's action.

### Key Principles

1. **Address real-world complexity** - Adapt to real use cases
2. **Omit the unnecessary** - Practical usability over completeness
3. **Provide a set of instructions** - Describe executable solutions
4. **Describe a logical sequence** - Implies logical ordering in time
5. **Seek flow** - Ground sequences in user's activities and thinking
6. **Pay attention to naming** - Titles say exactly what the guide shows

### Language Style

- "This guide shows you how to..." - Clearly describe the problem or task
- "If you want x, do y" - Use conditional imperatives
- "Refer to the x reference guide for a full list of options" - Don't pollute your practical guide

### Common Mistakes

- Writing from machine perspective rather than user
- Mixing in explanatory content
- Lacking branches and alternative paths
- Inaccurate titles

### Example Scenarios

- Troubleshooting records (how to solve X problem)
- Best practices (how to do Y)
- Configuration guides
- Troubleshooting

---

## Reference

**User Need**: Apply skills (work)  
**Document Purpose**: Describe technical facts  
**Core Characteristic**: Information-oriented

### Definition

Reference guides are technical descriptions of the machinery and how to operate it. Reference material contains propositional or theoretical knowledge that a user looks to in their work.

### Key Principles

1. **Describe and only describe** - Neutral description is the key imperative
2. **Adopt standard patterns** - Consistency makes reference useful
3. **Respect the structure of the machinery** - Documentation structure should mirror product structure
4. **Provide examples** - Examples help understanding without distraction

### Language Style

- "Django's default logging configuration inherits Python's defaults" - State facts
- "Subcommands: a, b, c, d, e, f" - List commands, options, operations
- "You must use a. You must not apply b unless c" - Provide warnings

### Common Mistakes

- Mixing in instruction or explanation
- Lacking consistency
- Structure doesn't reflect product architecture
- Too verbose

### Example Scenarios

- API documentation
- Configuration option lists
- Command reference
- Parameter descriptions

---

## Explanation

**User Need**: Acquire skills (study)  
**Document Purpose**: Provide understanding context  
**Core Characteristic**: Understanding-oriented

### Definition

Explanation is a discursive treatment of a subject that permits reflection. Explanation is understanding-oriented.

### Key Principles

1. **Make connections** - Help weave a web of understanding
2. **Provide context** - Explain why things are so
3. **Talk about the subject** - Explanation guides are about a topic
4. **Admit opinion and perspective** - Can contain opinions
5. **Keep explanation closely bounded** - Avoid absorbing other content types

### Language Style

- "The reason for x is because historically, y..." - Explain
- "W is better than z, because..." - Offer judgements and opinions
- "An x in system y is analogous to a w in system z. However..." - Provide context
- "Some users prefer w (because z). This can be a good approach, but..." - Weigh alternatives

### Common Mistakes

- Mixing in instruction or technical description
- Lacking clear boundaries
- Too abstract
- No multiple perspective discussion

### Example Scenarios

- Technical principle analysis
- Design decision explanations
- Historical background introductions
- Concept comparison analysis
- Exploratory sharing

---

## Type Comparison Table

| Dimension | Tutorial | How-to | Reference | Explanation |
|-----------|----------|--------|-----------|-------------|
| **User Need** | Study | Work | Work | Study |
| **Content Type** | Action | Action | Cognition | Cognition |
| **Purpose** | Learning experience | Complete task | Look up facts | Understand context |
| **Form** | Lesson | Step sequence | Dry description | Discursive explanation |
| **Language** | "We will..." | "If X, do Y" | "X is..." | "X because..." |
| **Explanation** | Minimize | Link to Reference | None | Core content |
| **Options** | Ignore | Provide alternatives | Complete list | Discuss tradeoffs |
| **Analogy** | Teaching child to cook | Recipe | Food packet info | Culinary history article |

---

## Usage Recommendations

### When Creating Documents

1. Ask: What does the user need right now?
   - Learning new skills? → Tutorial or Explanation
   - Completing specific tasks? → How-to or Reference

2. Ask: What type is the content?
   - Guiding action? → Tutorial or How-to
   - Providing knowledge? → Reference or Explanation

3. Use the compass tool to confirm: [references/compass.md](references/compass.md)

### When Refactoring Documents

1. Identify current document type
2. Check if mixing other type content
3. Separate confused content to correct types
4. Apply corresponding checklist

---

**Version**: 1.0  
**Source**: https://diataxis.fr  
**Compiled by**: Zhua Zhua

### references/map.md

# The Diataxis Map Model

Theory Source: https://diataxis.fr/map/

---

## Core Idea of the Map

Diataxis describes a **two-dimensional structure**, not a list. This is the key reason it's effective as a documentation organization guide.

```
                    ACTION                 COGNITION
                    ───────                ─────────
        ACQUISITION │                      │              │
        (Study)     │   Tutorial           │  Explanation │
                    │                      │              │
                    ─────────────────────────────────────
        APPLICATION │                      │              │
        (Work)      │   How-to Guide       │  Reference   │
                    │                      │              │
```

---

## Why Two-Dimensional Structure is Effective

### Problem: Limitations of One-Dimensional Lists

When documentation lacks clear structure, creators often try to organize content around product features. This leads to:

1. **Inconsistency** - Different documents use different organization methods
2. **Arbitrariness** - Why this list rather than another?
3. **Hard to maintain** - Structure broken when new features appear

### Diataxis Solution

Two-dimensional structure provides:
- **Clear expectations** (for readers) - Know the purpose of each documentation part
- **Clear guidance** (for authors) - Know how to write and organize

---

## Four Type Comparison

| Dimension | Tutorial | How-to | Reference | Explanation |
|-----------|----------|--------|-----------|-------------|
| **What they do** | Introduce, educate, lead | Guide | State, describe, inform | Explain, clarify, discuss |
| **Answers the question** | "Can you teach me to...?" | "How do I...?" | "What is...?" | "Why...?" |
| **Oriented to** | Learning | Goals | Information | Understanding |
| **Purpose** | To provide a learning experience | To help achieve a particular goal | To describe the machinery | To illuminate a topic |
| **Form** | A lesson | A series of steps | Dry description | Discursive explanation |
| **Analogy** | Teaching a child how to cook | A recipe in a cookery book | Information on the back of a food packet | An article on culinary social history |

---

## Boundary Blur Problem

### Natural Affinity Relationships

```
Tutorial ←→ How-to (both guide action)
     ↓           ↓
Serve study   Serve work
     ↑           ↑
Explanation ←→ Reference (both provide knowledge)
```

### Common Confusions

1. **Tutorial and How-to confusion** - Most common confusion
2. **How-to and Reference confusion** - Mixing facts into guidance
3. **Reference and Explanation confusion** - Mixing explanation into description
4. **Explanation and Tutorial confusion** - Mixing steps into discussion

### Consequences of Confusion

- Writing style and content make their way into inappropriate places
- Structural problems - hard to maintain documentation discipline
- Worst case: Tutorial and How-to completely collapse, unable to meet either need

---

## Documentation Need Cycle

Users experience different phases in their interaction with a product:

```
        ┌─────────────────┐
        │   Learning      │
        │  (Tutorial)     │
        │  Learning-oriented│
        └────────┬────────┘
                 │
                 ↓
        ┌─────────────────┐
        │   Working       │
        │  (How-to)       │
        │  Goal-oriented  │
        └────────┬────────┘
                 │
                 ↓
        ┌─────────────────┐
        │   Looking up    │
        │  (Reference)    │
        │  Information-oriented│
        └────────┬────────┘
                 │
                 ↓
        ┌─────────────────┐
        │   Reflecting    │
        │  (Explanation)  │
        │  Understanding-oriented│
        └────────┬────────┘
                 │
                 └──────→ Back to learning (new topic or deeper)
```

### Important Note

This cycle is **not literal sequence**:
- Users can enter documentation from any point
- Needs change from moment to moment
- But cycle concept corresponds to how people actually become expert in a craft

---

## Map Applications

### As an Author

Use the map to:
1. **Locate content** - Determine which type document should belong to
2. **Maintain purity** - Avoid type conflation
3. **Organize structure** - Build documentation set around four types

### As a Reader

Use the map to:
1. **Navigate quickly** - Find corresponding type based on needs
2. **Adjust expectations** - Understand purpose of each type
3. **Identify problems** - Discover type-confused documents

---

## Map Limitations

Map is a simplified model, real documentation may:
- Need complex hierarchical structure
- Target multiple user types
- Span multiple topic areas

Solution: Refer to [complex-hierarchies](complex-hierarchies.md)

---

## Usage Recommendations

### Planning Documentation Sets

1. Ensure all four types are covered
2. Check if any types are missing
3. Use map to discover structural problems

### Locating Single Document

1. Ask: Content type (action/cognition)?
2. Ask: User state (acquisition/application)?
3. Locate on map

### Refactoring Existing Documents

1. Identify current type
2. Identify target type
3. Move and reorganize content

---

**Version**: 1.0  
**Source**: https://diataxis.fr/map/  
**Compiled by**: Zhua Zhua

### references/output-platforms.md

# Output Platform Reference

This document lists supported output platforms, required tools, and configuration methods.

---

## Platform Classification

### Type 1: Chat Response

**Use Case**: Quick replies, temporary content

**Required Tools**: No additional tools

**Usage**:
```
Reply directly
```

**Pros**: Immediate, simple  
**Cons**: Hard to maintain, difficult to collaborate

---

### Type 2: Feishu Document

**Use Case**: Team collaboration, enterprise knowledge management

**Required Tools**:
- MCP feishu (recommended)
- Or built-in feishu.doc tools

**Configuration**:

1. **MCP Configuration** (`/root/config/mcporter.json`):
```json
{
  "mcpServers": {
    "feishu": {
      "command": "npx",
      "args": ["-y", "mcp-server-feishu"],
      "env": {
        "FEISHU_APP_ID": "your_app_id",
        "FEISHU_APP_SECRET": "your_app_secret"
      }
    }
  }
}
```

2. **Permission Configuration**:
   - Document read/write permissions
   - Wiki permissions (if using wiki)

**Usage**:
```bash
# Create document
mcporter call feishu.doc.create --title "Document Title" --content "Content"

# Update document
mcporter call feishu.doc.update --doc_id "xxx" --content "Content"
```

**API Reference**:
- `feishu.doc.create` - Create document
- `feishu.doc.update` - Update document
- `feishu.wiki.create` - Create wiki page

---

### Type 3: Local Markdown File

**Use Case**: Local document management, version control

**Required Tools**:
- `write` tool (built-in)

**Usage**:
```python
# Save to workspace
write --path /root/.openclaw/workspace/docs/filename.md --content "Content"
```

**Default Path**:
```
/root/.openclaw/workspace/docs/
├── tutorials/
├── how-to-guides/
├── reference/
└── explanation/
```

**Pros**: 
- No additional configuration needed
- Supports version control
- Easy to backup

---

### Type 4: GitHub Repo

**Use Case**: Tech blog, open source documentation

**Required Tools**:
- MCP github (recommended)
- Or built-in git + exec tools

**Configuration**:

1. **MCP Configuration**:
```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "mcp-server-github"],
      "env": {
        "GITHUB_TOKEN": "your_token"
      }
    }
  }
}
```

2. **Or use git commands**:
```bash
# Configure git
git config --global user.name "Your Name"
git config --global user.email "your@email.com"
```

**Usage**:
```bash
# Method 1: MCP github
mcporter call github.repos.createFile --repo "owner/repo" --path "docs/file.md" --content "Content"

# Method 2: git commands
cd /root/.openclaw/workspace
git add docs/file.md
git commit -m "Add new document"
git push
```

---

### Type 5: Notion

**Use Case**: Personal knowledge base, structured notes

**Required Tools**:
- MCP notion

**Configuration**:
```json
{
  "mcpServers": {
    "notion": {
      "command": "npx",
      "args": ["-y", "mcp-server-notion"],
      "env": {
        "NOTION_TOKEN": "your_token"
      }
    }
  }
}
```

**Usage**:
```bash
mcporter call notion.pages.create --parent "database_id" --title "Title" --content "Content"
```

---

### Type 6: Google Docs

**Use Case**: Google Workspace users

**Required Tools**:
- MCP google-docs

**Configuration**:
```json
{
  "mcpServers": {
    "google-docs": {
      "command": "npx",
      "args": ["-y", "mcp-server-google"],
      "env": {
        "GOOGLE_APPLICATION_CREDENTIALS": "/path/to/credentials.json"
      }
    }
  }
}
```

---

### Type 7: Other Platforms

**User-Provided Platforms**:

If users need to output to other platforms, need to provide:

1. **Platform Name**: e.g., "Confluence", "Medium", etc.
2. **Available Tools**: 
   - MCP server name
   - Or API endpoint and authentication method
3. **Output Format**: Markdown, HTML, rich text, etc.

**Configuration Template**:
```json
{
  "platform": "Platform Name",
  "tool": "MCP server or tool name",
  "config": {
    "endpoint": "API endpoint",
    "auth": "Authentication method",
    "format": "Output format"
  }
}
```

---

## Tool Detection Methods

### Auto-Detection Script

Use `scripts/output-handler.py` to automatically detect available tools:

```python
# Detect MCP servers
def check_mcp_servers():
    # Read mcporter.json
    # Return available server list
    pass

# Detect built-in tools
def check_builtin_tools():
    # Check write, exec, etc. tools
    pass

# Generate recommendations
def generate_recommendations():
    # Recommend best output method based on available tools
    pass
```

### Detection Result Example

```
Detected available tools:

✅ Feishu Document
   Tool: MCP feishu
   Status: Configured
   Capabilities: Create, edit, share

✅ Local Files
   Tool: write
   Status: Built-in
   Capabilities: Create, update

⚠️  GitHub
   Tool: MCP github
   Status: Not configured
   Requires: GITHUB_TOKEN

❌ Notion
   Tool: MCP notion
   Status: Not installed

Recommended: Feishu Document (configured and suitable for collaborative documents)
```

---

## Selection Guide

### Choose by Scenario

| Scenario | Recommended Platform | Reason |
|----------|---------------------|--------|
| Quick reply | Chat | Immediate, no configuration |
| Team collaborative document | Feishu | Enterprise integration, permission management |
| Personal knowledge management | Local MD | Simple, easy version control |
| Tech blog | GitHub | Version control, public sharing |
| Structured notes | Notion | Database, strong connectivity |
| Google ecosystem | Google Docs | Integration with Workspace |

### Choose by Tool Availability

**Priority**:
1. Configured tools
2. Built-in tools
3. Tools requiring simple configuration
4. Tools requiring complex configuration

---

## Configuration Checklist

Check before output:

- [ ] Target platform confirmed
- [ ] Required tools installed
- [ ] Authentication information configured
- [ ] Permissions granted
- [ ] Output format correct
- [ ] Backup plan prepared

---

**Version**: 1.0  
**Last Updated**: 2026-02-25  
**Maintenance**: Update this document when adding new tools

### references/quality-framework.md

# Diataxis Quality Assessment Framework

Theory Source: https://diataxis.fr/quality/

---

## Two Types of Quality

Diataxis distinguishes two types of documentation quality:

1. **Functional Quality** - Objectively measurable standards
2. **Deep Quality** - Subjective experiential qualities

---

## Functional Quality

Standards documentation must meet:

### Accuracy
- Is information correct?
- Are code examples runnable?
- Is data up to date?

### Completeness
- Is all necessary content covered?
- Is any key information missing?
- Are edge cases explained?

### Consistency
- Is terminology unified?
- Is format standardized?
- Is style coherent?

### Usefulness
- Does it meet user needs?
- Does it solve practical problems?
- Is it easy to use?

### Precision
- Is expression precise?
- Is there any ambiguity?
- Are parameters and limitations clear?

### Characteristics

- **Independent**: Aspects are independent of each other (can be accurate but incomplete)
- **Objective**: Can be measured and verified
- **Constraining**: Burdens and constraints for creators
- **Necessary**: Prerequisite for Deep Quality

---

## Deep Quality

Excellence qualities of documentation:

### Flow
- Is the usage process smooth?
- Is there natural rhythm?
- Does it match user thinking flow?

### Fitting to Human Needs
- Does it fit actual user needs?
- Is user emotion considered?
- Is it humanized?

### Anticipating the User
- Does it anticipate user questions?
- Does it answer doubts in advance?
- Does it feel like a helper handing you tools?

### Beauty
- Is layout aesthetically pleasing?
- Is structure elegant?
- Is reading enjoyable?

### Feeling Good to Use
- Is the overall experience good?
- Are users satisfied?
- Do they want to use it again?

### Characteristics

- **Interdependent**: Aspects are interconnected (flow relates to anticipation)
- **Subjective**: Assessed based on human experience
- **Creative**: Requires invention rather than following constraints
- **Conditional**: Depends on Functional Quality

---

## Relationship Between Two Qualities

```
Functional Quality          Deep Quality
─────────────────          ────────────
Independent characteristics   Interdependent characteristics
Objective                     Subjective
Measured against the world    Assessed against the human
Condition for Deep Quality    Conditional on Functional Quality
Aspects of constraint         Aspects of liberation
```

### Key Insights

1. **Functional Quality deficiencies destroy Deep Quality**
   - Inaccurate documentation, no matter how beautiful, is useless
   - Incomplete information breaks the sense of flow

2. **Functional Quality sufficiency doesn't guarantee Deep Quality**
   - Can be accurate, complete, consistent, but still hard to use
   - Deep Quality requires additional creative work

3. **Diataxis mainly contributes to Deep Quality**
   - Helps documentation fit user needs through classification
   - Preserves flow by preventing type conflation

---

## Quality Assessment Methods

### Functional Quality Assessment

**Can be measured**:
- Accuracy: Verify information correctness
- Completeness: Check against requirement list
- Consistency: Check terminology and format
- Usability: User testing

**Assessment questions**:
- "Is this information correct?"
- "Is anything missing?"
- "Is terminology unified?"
- "Can users complete tasks?"

### Deep Quality Assessment

**Requires judgment**:
- Flow: Experience assessment
- Aesthetics: Aesthetic judgment
- Anticipation: Empathy judgment

**Assessment questions**:
- "Does this documentation feel good?"
- "Is the usage process smooth?"
- "Does it anticipate my needs?"
- "Do I want to read it again?"

---

## How Diataxis Improves Quality

### Exposing Functional Quality Problems

Diataxis helps discover problems:

1. **Structural problems**
   - Reference documentation structure doesn't reflect product architecture → Clearly visible
   - Type conflation → Problems stand out

2. **Content problems**
   - Explanation mixed into Tutorial → Breaks learning flow
   - Missing branches in How-to → Unrealistic

### Creating Deep Quality

Diataxis helps create excellence:

1. **Fitting user needs**
   - Categories based on user needs
   - Each type corresponds to specific needs

2. **Preserving flow**
   - Prevents type conflation
   - Avoids rhythm-disrupting digressions

3. **Organizational beauty**
   - Clear four-quadrant structure
   - Logically coherent framework

---

## Quality Improvement Process

### Step 1: Ensure Functional Quality

1. Verify accuracy
2. Check completeness
3. Ensure consistency
4. Test usability

### Step 2: Pursue Deep Quality

1. Assess flow
2. Check if it fits user needs
3. Add anticipatory elements
4. Optimize aesthetics

### Step 3: Continuous Iteration

1. Collect user feedback
2. Identify quality issues
3. Prioritize fixing Functional problems
4. Gradually improve Deep Quality

---

## Quick Diagnosis

### Functional Quality Problem Signals

- ❌ "This information is outdated"
- ❌ "This is unclear"
- ❌ "Terminology is inconsistent"
- ❌ "Following steps failed"

### Deep Quality Problem Signals

- ❌ "Reading is tiring"
- ❌ "Feels awkward"
- ❌ "Always can't find what's needed"
- ❌ "Don't know why it's like this"

---

## Usage Recommendations

### During Writing

Prioritize ensuring Functional Quality while paying attention to Deep Quality.

### After Writing

Check with Functional Quality first, then assess with Deep Quality.

### When Refactoring

Fix Functional problems first, then optimize Deep Quality.

---

**Version**: 1.0  
**Source**: https://diataxis.fr/quality/  
**Compiled by**: Zhua Zhua

### references/writing-language.md

# Language Style for Four Documentation Types

Theory Source: https://diataxis.fr/

---

## Overview

Four documentation types need to use different language styles because:
- They serve different user needs
- They have different purposes
- They have different relationships with readers

Using correct language style is key to maintaining type purity.

---

## Tutorial Language Style

### Core Characteristics

- **First-person plural** - "We" affirms tutor-learner relationship
- **Clear imperatives** - No ambiguity
- **Expectation descriptions** - Tell what will be seen
- **Orientation clues** - Help confirm on right track

### Standard Statements

```
"In this tutorial, we will..."
"First, do X"
"Now, do Y"
"Now that you have done Y, do Z"
"The output should look like..."
"Notice..."
"Remember..."
"Let's check..."
"You have built..."
```

### Example

```markdown
In this tutorial, we will create a simple Python Web application.

First, install Flask:

```
pip install flask
```

You will see output like:

```
Successfully installed flask-2.0.0
```

Note version number may differ.

Now, create file app.py...
```

### Avoid Statements

```
❌ "Flask is a lightweight WSGI framework, its design philosophy is..."
   (Explanation - link to Explanation)

❌ "You can use Flask or Django, depending on..."
   (Options - ignore alternatives)

❌ "This command will..."
   (Third person - use "we will")
```

---

## How-to Guide Language Style

### Core Characteristics

- **Conditional imperatives** - "If you want X, do Y"
- **Concise and direct** - Focus on action
- **Reference citations** - Avoid polluting practical guidance

### Standard Statements

```
"This guide shows you how to..."
"If you want X, do Y"
"To achieve W, do Z"
"Refer to the X reference guide for a full list of options"
"In ... scenarios, use..."
"An alternative approach is..."
```

### Example

```markdown
This guide shows how to configure Nginx reverse proxy.

If you want to proxy HTTP traffic, add the following configuration:

```
location / {
    proxy_pass http://localhost:8000;
}
```

For HTTPS, refer to [SSL Configuration Reference](...) for complete options.

In load balancing scenarios, use:

```
upstream backend {
    server localhost:8000;
    server localhost:8001;
}
```
```

### Avoid Statements

```
❌ "Nginx is a high-performance web server, it was created by..."
   (Explanation - link to Explanation)

❌ "To understand reverse proxy, first need to know..."
   (Teaching - link to Tutorial)

❌ "The syntax of proxy_pass directive is..."
   (Reference - link to Reference)
```

---

## Reference Language Style

### Core Characteristics

- **State facts** - Neutral description
- **List style** - List commands, options, parameters
- **Authoritative** - No ambiguity
- **Warnings** - Provide when necessary

### Standard Statements

```
"X inherits Y's defaults"
"Subcommands: a, b, c, d, e, f"
"Parameters: name (string), age (integer)"
"Must use X"
"Must not apply Y unless Z"
"Valid range: 1-100"
"Default value: 30"
```

### Example

```markdown
## Flask.run()

Start the development server.

### Parameters

**host** (string, default: '127.0.0.1')
    Host address the server binds to.

**port** (integer, default: 5000)
    Port to listen on. Valid range: 1-65535.

**debug** (boolean, default: False)
    Enable debug mode. Must be True or False.

### Return Value

No return value. Server runs until interrupted.

### Warning

Must not use this method in production environments.
```

### Avoid Statements

```
❌ "We recommend using debug=False because it's more secure"
   (Advice - delete or move to How-to)

❌ "The history of this feature dates back to..."
   (Explanation - link to Explanation)

❌ "To use run(), first create app..."
   (Instruction - link to How-to)
```

---

## Explanation Language Style

### Core Characteristics

- **Explanatory** - "The reason for X is..."
- **Judgments and opinions** - "W is better than Z because..."
- **Context** - Provide background
- **Tradeoffs** - Discuss alternatives

### Standard Statements

```
"The reason for X is historically Y..."
"W is better than Z, because..."
"An X in system Y is analogous to a W in system Z. However..."
"Some users prefer W (because Z). This can be a good approach, but..."
"An X interacts with a Y as follows..."
"From the perspective of..."
"In contrast..."
```

### Example

```markdown
## Why Choose Microservices Architecture

The reason microservices architecture became popular is it solves problems
monolithic applications encounter when scaling.

From a historical perspective, early web applications were all monolithic.
As team size grew, monolithic shortcomings began to appear...

In contrast, microservices provide better...

Some teams prefer keeping monolithic architecture (because it's simple).
This might be a good approach, but when teams exceed 10 people,
coordination costs increase significantly...

Inter-service communication in microservices is analogous to function
calls in monoliths, however network latency and failure handling
require additional consideration...
```

### Avoid Statements

```
❌ "To do X, run the following command..."
   (Instruction - link to How-to)

❌ "Parameters: name (string)"
   (Reference - link to Reference)

❌ "First, install X. Then, configure Y..."
   (Tutorial - link to Tutorial)
```

---

## Language Style Comparison Table

| Type | Person | Tone | Typical Sentence | Explanation Level |
|------|--------|------|------------------|-------------------|
| **Tutorial** | First-person plural (we) | Instructional, supportive | "We will...", "Notice..." | Minimize |
| **How-to** | Second person (you/implied) | Directive, practical | "If you want X, do Y" | Link to Reference |
| **Reference** | Third person | Neutral, authoritative | "X is...", "Parameters:" | None |
| **Explanation** | Flexible | Discursive, discussion | "X because...", "In contrast..." | Core content |

---

## Quick Switch Guide

### Switching from Tutorial to Explanation

```markdown
...we use HTTPS because it's more secure.

> Want to understand how HTTPS works? Read [HTTPS Encryption Principles](...)
```

### Switching from How-to to Reference

```markdown
...configure the timeout parameter.

> Need complete parameter list? Check [API Reference](...)
```

### Switching from Reference to Explanation

```markdown
timeout (integer, default: 30)
    Request timeout time.

> Why is default value 30? Read [Timeout Strategy Design](...)
```

---

## Usage Recommendations

### During Writing

Always pay attention to whether language style matches document type.

### When Checking

Read document aloud, listen if tone matches type.

### When Refactoring

Identify style-mismatched paragraphs, move or rewrite.

---

**Version**: 1.0  
**Source**: https://diataxis.fr/  
**Compiled by**: Zhua Zhua

### templates/template-best-practices.md

# Best Practices Template

Use Case: Experience summary, specification setting, recommended approaches

---

## [Practice Name]

[One-sentence description of what this best practice is]

---

## Why It Matters

### Problem Background

[Explain why this best practice is being summarized]

### Consequences of Not Following

[Describe risks of not following]

### Benefits

[Benefits of following best practice]

---

## Practice Content

### Principles

1. **Principle 1**: [Description]
2. **Principle 2**: [Description]
3. **Principle 3**: [Description]

### Specific Practices

#### Should Do ✅

- [Practice 1]
- [Practice 2]
- [Practice 3]

#### Should Not Do ❌

- [Avoid Practice 1]
- [Avoid Practice 2]

---

## Implementation Guide

### Step 1: [First Step]

[Detailed description]

### Step 2: [Second Step]

[Detailed description]

---

## Examples

### Good Example ✅

```
[Correct practice example]
```

### Bad Example ❌

```
[Incorrect practice example]
```

---

## Applicable Scenarios

### Suitable For

- [Scenario 1]
- [Scenario 2]

### Not Suitable For

- [Scenario 1]
- [Scenario 2]

---

## Checklist

- [ ] [Check item 1]
- [ ] [Check item 2]
- [ ] [Check item 3]

---

## Related Resources

- [Related documents]
- [Further reading]

---

**Document Type**: How-to Guide  
**Template Version**: 1.0

### templates/template-explanation.md

# Explanation Template

Use Case: Technical principles, design decisions, concept comparison, exploratory sharing

---

## [Topic]

[Introduce topic, describe what will be discussed]

---

## Background

### Problem Definition

[Describe the problem or topic to discuss]

### Historical Background

[Historical development, evolution]

### Why It Matters

[Explain importance and relevance]

---

## Core Concepts

### Concept 1

[Detailed explanation]

**Analogy:** [Analogy to aid understanding]

### Concept 2

[Continue...]

---

## Multi-Angle Analysis

### Angle 1: [Perspective Name]

[Analysis from this angle]

### Angle 2: [Perspective Name]

[Analysis from this angle]

### Comparison

| Dimension | Option A | Option B |
|-----------|----------|----------|
| Pros | ... | ... |
| Cons | ... | ... |
| Use Cases | ... | ... |

---

## Design Decisions

### Considered Options

1. **Option A**
   - Pros: ...
   - Cons: ...

2. **Option B**
   - Pros: ...
   - Cons: ...

### Final Choice

[Chosen option]

### Reasons for Choice

[Why this choice was made]

### Tradeoffs and Compromises

[Acknowledge shortcomings and compromises]

---

## Practical Applications

### Use Cases

- [Use case 1]
- [Use case 2]

### Best Practices

[Recommendations based on understanding]

### Common Pitfalls

[Mistakes to avoid]

---

## Related Topics

- [Related explanation 1](link)
- [Related explanation 2](link)
- [Further reading](link)

---

## Template Usage Instructions

### ✅ Should Include

- Background and context
- Multi-angle analysis
- Design decision explanations
- Tradeoff discussions
- Analogies and examples

### ❌ Should Avoid

- Instructional language ("To do X...")
- Pure fact lists
- Single perspective
- Lacking boundaries

---

**Template Version**: 1.0  
**Applicable Type**: Explanation

### templates/template-exploration.md

# Exploratory Sharing Template

Use Case: Technical exploration, experiment records, comparative analysis, new technology research

---

## Exploration Topic

[Topic name]

### Exploration Motivation

[Why explore this]

### Exploration Objectives

- [Objective 1]
- [Objective 2]

---

## Background Research

### Current State

[Current technology/solution status]

### Related Solutions

1. **Solution A**: [Brief description]
2. **Solution B**: [Brief description]
3. **Solution C**: [Brief description]

---

## Experiment Process

### Experiment 1: [Experiment Name]

**Objective:** [Experiment goal]

**Environment:** [Experiment environment]

**Process:**

```
[Steps/Code]
```

**Results:**

```
[Experiment results]
```

**Analysis:** [Result analysis]

### Experiment 2

[Continue...]

---

## Comparative Analysis

### Dimension Comparison

| Dimension | Solution A | Solution B | Solution C |
|-----------|------------|------------|------------|
| Performance | ... | ... | ... |
| Usability | ... | ... | ... |
| Maturity | ... | ... | ... |
| Community Support | ... | ... | ... |

### Pros and Cons

#### Solution A

**Pros:**
- ...

**Cons:**
- ...

#### Solution B

[Continue...]

---

## Conclusions

### Findings

- [Finding 1]
- [Finding 2]

### Recommendation

**Recommended Solution:** [Solution name]

**Reasons:**

1. [Reason 1]
2. [Reason 2]

### Applicable Scenarios

- [Scenario 1]: Recommend Solution X
- [Scenario 2]: Recommend Solution Y

---

## Areas for Further Exploration

- [Question 1]
- [Question 2]

---

## References

- [Documentation links]
- [Article links]
- [Code repository]

---

**Document Type**: Explanation  
**Template Version**: 1.0

### templates/template-how-to.md

# How-to Guide Template

Use Case: Troubleshooting records, best practices, problem solving, configuration guides

---

## How to [Complete Specific Task]

This guide shows how to [solve problem or achieve goal].

### Applicable Scenarios

- [Scenario 1: When to use this guide]
- [Scenario 2]
- [Scenario 3]

### Prerequisites

- [Assumed competence 1]
- [Assumed competence 2]
- [Required tools/environment]

### You Will Need

- [Tool/Dependency 1]
- [Tool/Dependency 2]

---

## Step 1: [First Step]

[Describe what to do]

```
[Command/Code/Configuration]
```

**Explanation:** [Briefly explain why doing this]

### Possible Variations

**If Scenario A:**

```
[Alternative A]
```

**If Scenario B:**

```
[Alternative B]
```

---

## Step 2: [Second Step]

[Describe what to do]

```
[Command/Code/Configuration]
```

> **Note:** [Warnings or notes]

---

## Step 3: [Continue...]

[Add steps as needed]

---

## Verify Results

Confirm task completion:

```
[Verification command]
```

Expected result: [Describe success indicators]

---

## Troubleshooting

### Problem 1: [Common Problem]

**Cause:** [Possible cause]

**Solution:**

```
[Solution method]
```

### Problem 2: [Common Problem]

[Continue...]

---

## Related Resources

- [Reference document link]
- [Related How-to link]
- [Background explanation link]

---

## Template Usage Instructions

### ✅ Should Include

- Clear problem/goal definition
- Logically clear step sequence
- Branch handling for different scenarios
- Troubleshooting guidance
- Verification methods

### ❌ Should Avoid

- Teaching basic concepts
- Excessive principle explanations
- Single rigid path
- Assuming users don't know what to ask

---

**Template Version**: 1.0  
**Applicable Type**: How-to Guide

### templates/template-learning-notes.md

# Learning Notes Template

Use Case: Learning notes, technical learning, knowledge summary

---

## Learning Topic

[Topic name]

### Learning Time

[Date/Time period]

### Learning Objectives

- [Objective 1]
- [Objective 2]

---

## Core Concepts

### Concept 1

**Definition:** [Explain in your own words]

**Understanding:** [Personal understanding]

**Example:**

```
[Code/Example]
```

### Concept 2

[Continue...]

---

## Practice Process

### Attempt 1

**What was done:** [Description]

**Result:** [Success/Failure]

**Learned:** [Takeaways]

### Attempt 2

[Continue...]

---

## Key Takeaways

### Important Understandings

- [Takeaway 1]
- [Takeaway 2]

### Changed Understanding

[Previously thought...now understand...]

### Skill Improvement

[What skills were learned]

---

## Questions and Areas to Explore

### Unanswered Questions

- [Question 1]
- [Question 2]

### Next Learning Steps

- [Plan 1]
- [Plan 2]

---

## References

- [Tutorial links]
- [Documentation links]
- [Video links]

---

**Document Type**: Tutorial or Explanation  
**Template Version**: 1.0

### templates/template-reference.md

# Reference Template

Use Case: API documentation, configuration reference, command reference, parameter descriptions

---

## [Name]

[One-sentence description: What X is/does]

### Syntax

```
[Syntax format]
```

---

## Parameters/Attributes

| Name | Type | Default | Required | Description |
|------|------|---------|----------|-------------|
| [Parameter] | [Type] | [Default] | [Yes/No] | [Description] |

### Parameter Details

#### [Parameter Name]

[Detailed description]

**Valid Values:** [Range/Options]

**Example:**

```
[Usage example]
```

---

## Methods/Functions

### [Method Name]()

[One-sentence description]

#### Parameters

| Name | Type | Description |
|------|------|-------------|
| [Parameter] | [Type] | [Description] |

#### Return Value

[Type and description]

#### Example

```
[Code example]
```

#### Error Conditions

- [Error 1]: [Condition]
- [Error 2]: [Condition]

---

## Configuration Options

### [Option Name]

**Type:** [Type]

**Default:** [Value]

**Valid Range:** [Range]

**Description:** [Detailed description]

---

## Related Items

- [Related API/Command 1]
- [Related API/Command 2]

---

## Template Usage Instructions

### ✅ Should Include

- Accurate factual descriptions
- Complete parameter/option lists
- Types and default values
- Usage examples
- Error conditions

### ❌ Should Avoid

- Explaining "why"
- Instructional language
- Opinions and evaluations
- Lengthy background

---

**Template Version**: 1.0  
**Applicable Type**: Reference

### templates/template-troubleshooting.md

# Troubleshooting Record Template

Use Case: Problem solving, troubleshooting, lessons learned

---

## Problem Description

### Symptoms

[Describe the problem symptoms]

### Environment

- System: [OS/Version]
- Tools: [Tools/Framework/Version]
- Other: [Related environment information]

### Impact

[Impact caused by the problem]

---

## Root Cause

### Root Cause

[In-depth analysis of root cause]

### Trigger Conditions

- [Condition 1]
- [Condition 2]

### Why This Happened

[Explain why this problem occurred]

---

## Solution

### Solution 1: [Recommended Solution]

**Steps:**

1. [Step 1]
2. [Step 2]
3. [Step 3]

**Verification:**

```
[Verification command]
```

### Solution 2: [Alternative Solution]

[Describe applicable scenarios and steps]

---

## Lessons Learned

### What We Learned

- [Lesson 1]
- [Lesson 2]

### How to Avoid

[Methods to prevent similar problems]

### Best Practices

[Summarized best practices]

---

## Related Resources

- [Related document links]
- [Similar problem links]

---

**Document Type**: How-to Guide or Explanation  
**Template Version**: 1.0

### templates/template-tutorial.md

# Tutorial Template

Use Case: Learning new technologies, getting started guides, skill development

---

## [Tutorial Title]

**In this tutorial, we will...** [Describe what learners will accomplish]

### Prerequisites

- [ ] [Prerequisite 1]
- [ ] [Prerequisite 2]
- [ ] [Required environment]

### What You Will Learn

- [Specific skill 1]
- [Specific skill 2]
- [Specific skill 3]

---

## Step 1: [Step Name]

[Describe what to do]

```
[Command/Code]
```

**You will see:**

```
[Expected output]
```

> **Notice:** [Point out what to notice]

---

## Step 2: [Step Name]

[Describe what to do]

```
[Command/Code]
```

**You will see:**

```
[Expected output]
```

> **Remember:** [Remind key points]

---

## Step 3: [Continue...]

[Continue...]

---

## Check Your Work

Let's confirm everything works:

```
[Verification command]
```

You should see:

```
[Expected result]
```

---

## Summary

You have [accomplished what]!

You learned:
- [Skill 1]
- [Skill 2]
- [Skill 3]

### Next Steps

- [Advanced tutorial link]
- [Related How-to link]
- [In-depth explanation link]

---

## Template Usage Instructions

### ✅ Should Include

- Clear learning objectives
- Visible results for each step
- Expected output examples
- Orientation clues ("Notice", "Remember")
- Final verification step

### ❌ Should Avoid

- Principle explanations (link to Explanation)
- Options and alternatives
- Lengthy background introductions
- Assuming prior knowledge

---

**Template Version**: 1.0  
**Applicable Type**: Tutorial


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "amumulam",
  "slug": "diataxis-writing",
  "displayName": "Diataxis Writing",
  "latest": {
    "version": "1.2.1",
    "publishedAt": 1772033831851,
    "commit": "https://github.com/openclaw/skills/commit/e2a84cef980ae2f1462ea3f83e778613cf5b38ff"
  },
  "history": []
}
```

### scripts/diagnose.py

```python
#!/usr/bin/env python3
"""
Diataxis 文档类型诊断工具

分析文档内容，识别主导类型并给出建议。

使用方法:
    python3 diagnose.py <文档内容或文件路径>
    python3 diagnose.py --text "文档内容..."
    python3 diagnose.py --file path/to/doc.md
"""

import argparse
import re
import sys
from typing import Dict, List, Tuple


class DiataxisDiagnoser:
    """Diataxis 文档类型诊断器"""
    
    # 类型特征关键词
    TUTORIAL_PATTERNS = [
        r'在这个教程中',
        r'我们将',
        r'首先.*然后',
        r'现在.*做',
        r'你将看到',
        r'注意.*',
        r'记住.*',
        r'让我们检查',
        r'先决条件',
        r'你将学到',
    ]
    
    HOW_TO_PATTERNS = [
        r'如何.*',
        r'如果要.*做',
        r'步骤.*',
        r'配置.*',
        r'安装.*',
        r'部署.*',
        r'解决.*问题',
        r'故障排除',
        r'验证.*',
        r'适用场景',
    ]
    
    REFERENCE_PATTERNS = [
        r'参数.*',
        r'返回值.*',
        r'类型.*',
        r'默认值.*',
        r'语法.*',
        r'子命令.*',
        r'选项.*',
        r'API.*',
        r'配置项.*',
        r'有效范围.*',
    ]
    
    EXPLANATION_PATTERNS = [
        r'为什么.*',
        r'原因是.*',
        r'相比之下.*',
        r'从.*角度来看',
        r'设计决策.*',
        r'权衡.*',
        r'背景.*',
        r'历史.*',
        r'原理.*',
        r'概念.*',
    ]
    
    def __init__(self):
        self.scores = {
            'Tutorial': 0,
            'How-to': 0,
            'Reference': 0,
            'Explanation': 0,
        }
    
    def analyze_text(self, text: str) -> Dict[str, float]:
        """分析文本，返回各类型得分"""
        
        # 统计各类型特征匹配
        self.scores['Tutorial'] = self._count_patterns(text, self.TUTORIAL_PATTERNS)
        self.scores['How-to'] = self._count_patterns(text, self.HOW_TO_PATTERNS)
        self.scores['Reference'] = self._count_patterns(text, self.REFERENCE_PATTERNS)
        self.scores['Explanation'] = self._count_patterns(text, self.EXPLANATION_PATTERNS)
        
        # 归一化
        total = sum(self.scores.values())
        if total > 0:
            for key in self.scores:
                self.scores[key] = (self.scores[key] / total) * 100
        
        return self.scores
    
    def _count_patterns(self, text: str, patterns: List[str]) -> int:
        """统计匹配的模式数量"""
        count = 0
        for pattern in patterns:
            if re.search(pattern, text, re.IGNORECASE):
                count += 1
        return count
    
    def get_primary_type(self) -> Tuple[str, float]:
        """获取主导类型"""
        primary = max(self.scores, key=self.scores.get)
        return primary, self.scores[primary]
    
    def get_suggestions(self) -> List[str]:
        """根据分析结果给出建议"""
        suggestions = []
        primary_type, score = self.get_primary_type()
        
        if score < 50:
            suggestions.append("⚠️  文档类型不够明确，可能需要重新定位")
        
        # 检查类型混淆
        high_scores = [k for k, v in self.scores.items() if v > 30]
        if len(high_scores) > 1:
            suggestions.append(f"⚠️  可能混合了类型：{', '.join(high_scores)}")
            suggestions.append("   建议：分离不同类型的内容到独立文档")
        
        # 针对主导类型的建议
        if primary_type == 'Tutorial' and self.scores['Explanation'] > 30:
            suggestions.append("💡 Tutorial 中 Explanation 内容过多，考虑删除或链接到解释文档")
        
        if primary_type == 'How-to' and self.scores['Tutorial'] > 30:
            suggestions.append("💡 How-to 中 Tutorial 内容过多，假设读者已有基础能力")
        
        if primary_type == 'Reference' and self.scores['Explanation'] > 20:
            suggestions.append("💡 Reference 应保持纯描述，移除解释性内容")
        
        if primary_type == 'Explanation' and self.scores['How-to'] > 30:
            suggestions.append("💡 Explanation 中混入指导内容，考虑分离到 How-to")
        
        return suggestions
    
    def print_report(self):
        """打印诊断报告"""
        print("\n" + "="*60)
        print("Diataxis 文档类型诊断报告")
        print("="*60 + "\n")
        
        print("类型分布:")
        for doc_type, score in sorted(self.scores.items(), key=lambda x: x[1], reverse=True):
            bar = "█" * int(score / 5)
            print(f"  {doc_type:12} {score:5.1f}% {bar}")
        
        primary, score = self.get_primary_type()
        print(f"\n📌 主导类型：{primary} ({score:.1f}%)")
        
        suggestions = self.get_suggestions()
        if suggestions:
            print("\n建议:")
            for suggestion in suggestions:
                print(f"  {suggestion}")
        
        print("\n" + "="*60 + "\n")


def main():
    parser = argparse.ArgumentParser(description='Diataxis 文档类型诊断工具')
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--text', '-t', help='直接输入文档内容')
    group.add_argument('--file', '-f', help='文档文件路径')
    
    args = parser.parse_args()
    
    # 获取文档内容
    if args.text:
        content = args.text
    elif args.file:
        try:
            with open(args.file, 'r', encoding='utf-8') as f:
                content = f.read()
        except FileNotFoundError:
            print(f"错误：文件不存在 - {args.file}")
            sys.exit(1)
        except Exception as e:
            print(f"错误：读取文件失败 - {e}")
            sys.exit(1)
    else:
        print("错误：请提供 --text 或 --file 参数")
        sys.exit(1)
    
    # 诊断
    diagnoser = DiataxisDiagnoser()
    diagnoser.analyze_text(content)
    diagnoser.print_report()


if __name__ == '__main__':
    main()
```

### scripts/output-handler.py

```python
#!/usr/bin/env python3
"""
输出方式处理工具

检测可用工具，推荐输出平台，执行输出操作。

使用方法:
    python3 output-handler.py --detect              # 检测可用工具
    python3 output-handler.py --recommend           # 生成推荐
    python3 output-handler.py --output feishu       # 输出到飞书
    python3 output-handler.py --output local        # 输出到本地
"""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional


class OutputHandler:
    """输出方式处理器"""
    
    def __init__(self):
        self.available_tools = {}
        self.mcp_config_path = "/root/config/mcporter.json"
    
    def detect_tools(self) -> Dict[str, dict]:
        """检测可用的输出工具"""
        tools = {}
        
        # 检测内置工具
        tools['chat'] = {
            'name': 'Chat Response',
            'type': 'builtin',
            'status': 'available',
            'configured': True,
        }
        
        tools['local'] = {
            'name': '本地 Markdown 文件',
            'type': 'builtin',
            'status': 'available',
            'configured': True,
            'default_path': '/root/.openclaw/workspace/docs/',
        }
        
        # 检测 MCP 服务器
        mcp_servers = self._detect_mcp_servers()
        
        # 检查飞书 MCP（优先使用 MCP 方式）
        if 'feishu' in mcp_servers:
            feishu_configured = self._check_feishu_mcp()
            tools['feishu'] = {
                'name': '飞书文档 (MCP)',
                'type': 'mcp',
                'status': 'available' if feishu_configured else 'unavailable',
                'configured': feishu_configured,
                'server': 'feishu',
                'method': 'mcporter',
                'capabilities': ['doc.create', 'doc.update', 'wiki.create'],
            }
        
        if 'github' in mcp_servers:
            tools['github'] = {
                'name': 'GitHub Repo',
                'type': 'mcp',
                'status': 'available',
                'configured': True,
                'server': 'github',
                'capabilities': ['repos.createFile', 'repos.updateFile'],
            }
        
        if 'notion' in mcp_servers:
            tools['notion'] = {
                'name': 'Notion',
                'type': 'mcp',
                'status': 'available',
                'configured': True,
                'server': 'notion',
            }
        
        # 检测 git 是否可用
        if self._check_git():
            if 'github' not in tools:
                tools['github_git'] = {
                    'name': 'GitHub (git 命令)',
                    'type': 'git',
                    'status': 'available',
                    'configured': True,
                }
        
        self.available_tools = tools
        return tools
    
    def _check_feishu_mcp(self) -> bool:
        """检查飞书 MCP 是否可用"""
        try:
            # 检查 mcporter.json 配置
            if os.path.exists(self.mcp_config_path):
                with open(self.mcp_config_path, 'r') as f:
                    config = json.load(f)
                    mcp_servers = config.get('mcpServers', {})
                    if 'feishu' in mcp_servers:
                        feishu_config = mcp_servers['feishu']
                        # 检查是否有 baseUrl 或 command
                        if 'baseUrl' in feishu_config or 'command' in feishu_config:
                            return True
            return False
        except Exception as e:
            print(f"检查飞书 MCP 配置失败：{e}")
            return False
    
    def _detect_mcp_servers(self) -> List[str]:
        """检测已配置的 MCP 服务器"""
        servers = []
        
        try:
            if os.path.exists(self.mcp_config_path):
                with open(self.mcp_config_path, 'r') as f:
                    config = json.load(f)
                    mcp_servers = config.get('mcpServers', {})
                    servers = list(mcp_servers.keys())
        except Exception as e:
            print(f"读取 MCP 配置失败：{e}")
        
        return servers
    
    def _check_git(self) -> bool:
        """检查 git 是否可用"""
        try:
            result = subprocess.run(['git', '--version'], 
                                  capture_output=True, 
                                  timeout=5)
            return result.returncode == 0
        except:
            return False
    
    def generate_recommendations(self, context: str = '') -> List[str]:
        """基于场景生成推荐"""
        recommendations = []
        
        # 按优先级排序
        priority_order = ['feishu', 'local', 'github', 'notion', 'chat']
        
        for tool_id in priority_order:
            if tool_id in self.available_tools:
                tool = self.available_tools[tool_id]
                if tool['configured']:
                    recommendations.append(tool_id)
        
        return recommendations
    
    def print_status(self):
        """打印工具状态"""
        print("\n" + "="*60)
        print("可用输出工具检测")
        print("="*60 + "\n")
        
        if not self.available_tools:
            self.detect_tools()
        
        for tool_id, tool in self.available_tools.items():
            status_icon = '✅' if tool['configured'] else '❌'
            print(f"{status_icon} {tool['name']}")
            print(f"   类型：{tool['type']}")
            print(f"   状态：{'已配置' if tool['configured'] else '未配置'}")
            
            if 'capabilities' in tool:
                print(f"   能力：{', '.join(tool['capabilities'])}")
            
            if 'default_path' in tool:
                print(f"   默认路径：{tool['default_path']}")
            
            print()
        
        # 推荐
        recommendations = self.generate_recommendations()
        if recommendations:
            print("推荐使用:")
            for rec in recommendations[:3]:
                tool = self.available_tools[rec]
                print(f"  - {tool['name']}")
        
        print("\n" + "="*60 + "\n")
    
    def execute_output(self, output_type: str, content: str, 
                      title: str = '', path: str = '') -> bool:
        """执行输出操作"""
        
        if output_type == 'chat':
            # Chat 输出由调用方处理
            print(content)
            return True
        
        elif output_type == 'local':
            return self._output_local(content, path or title)
        
        elif output_type == 'feishu':
            return self._output_feishu(content, title)
        
        elif output_type == 'github':
            return self._output_github(content, title, path)
        
        else:
            print(f"不支持的输出类型：{output_type}")
            return False
    
    def _output_local(self, content: str, filename: str) -> bool:
        """输出到本地文件"""
        try:
            # 确保目录存在
            base_dir = Path('/root/.openclaw/workspace/docs')
            base_dir.mkdir(parents=True, exist_ok=True)
            
            # 生成文件名
            if not filename.endswith('.md'):
                filename += '.md'
            
            file_path = base_dir / filename
            
            # 写入文件
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            print(f"✅ 已保存到：{file_path}")
            return True
            
        except Exception as e:
            print(f"❌ 保存失败：{e}")
            return False
    
    def _output_feishu(self, content: str, title: str) -> bool:
        """输出到飞书文档（需要调用 mcporter）"""
        try:
            # 调用 mcporter
            cmd = [
                'mcporter', 'call', 'feishu.doc.create',
                '--title', title,
                '--content', content
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            
            if result.returncode == 0:
                print(f"✅ 已创建飞书文档：{title}")
                # 解析返回的文档链接
                # TODO: 解析并显示链接
                return True
            else:
                print(f"❌ 创建失败：{result.stderr}")
                return False
                
        except Exception as e:
            print(f"❌ 执行失败：{e}")
            return False
    
    def _output_github(self, content: str, title: str, path: str) -> bool:
        """输出到 GitHub"""
        print("⚠️  GitHub 输出需要额外配置，请联系管理员")
        return False


def main():
    parser = argparse.ArgumentParser(description='输出方式处理工具')
    parser.add_argument('--detect', action='store_true', 
                       help='检测可用工具')
    parser.add_argument('--recommend', action='store_true',
                       help='生成推荐')
    parser.add_argument('--output', type=str,
                       choices=['chat', 'local', 'feishu', 'github', 'notion'],
                       help='输出类型')
    parser.add_argument('--content', type=str,
                       help='输出内容')
    parser.add_argument('--title', type=str, default='',
                       help='文档标题')
    parser.add_argument('--path', type=str, default='',
                       help='输出路径')
    
    args = parser.parse_args()
    
    handler = OutputHandler()
    
    if args.detect:
        handler.detect_tools()
        handler.print_status()
    
    elif args.recommend:
        handler.detect_tools()
        recs = handler.generate_recommendations()
        print("推荐的输出方式:")
        for rec in recs:
            tool = handler.available_tools[rec]
            print(f"  - {tool['name']}")
    
    elif args.output:
        if not args.content:
            print("错误：需要指定 --content")
            sys.exit(1)
        
        handler.detect_tools()
        success = handler.execute_output(
            args.output, 
            args.content, 
            args.title,
            args.path
        )
        sys.exit(0 if success else 1)
    
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
```

