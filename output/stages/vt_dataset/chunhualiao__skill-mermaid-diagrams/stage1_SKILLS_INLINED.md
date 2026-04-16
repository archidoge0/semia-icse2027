---
name: skill-mermaid-diagrams
description: Generate consistent, template-based Mermaid diagrams for technical content. Supports 12 diagram types (architecture, flowchart, sequence, concept-map, radial-concept, timeline, comparison, comparison-table, gantt, mindmap, class-diagram, state-diagram) with automatic template selection, LLM-powered content generation, syntax validation, and error handling. Use when creating technical illustrations, system architecture visuals, project timelines, class diagrams, state machines, or documentation requiring uniform styling. Triggers on "mermaid diagram", "generate diagram", "create flowchart", "architecture diagram", "sequence diagram", "concept map", "gantt chart", "mind map", "class diagram", "UML diagram", "project timeline", "state diagram", "technical illustration".
---

# Mermaid Diagrams

Generate professional, consistently-styled Mermaid diagrams for technical content with automatic template selection, content generation, and quality validation.

## Quick Start

**Subagent Pattern (Recommended):**

When user requests diagram generation, spawn a subagent:

```
Generate 3 Mermaid diagrams for /path/to/chapter-01.md and save to diagrams/chapter-01/
```

The subagent will:
1. Read chapter content
2. Select appropriate templates
3. Generate placeholder content
4. Create content.json
5. Run generation script
6. Validate output

**Manual Pattern:**

```bash
# 1. Create content.json (see assets/example-content.json)
# 2. Render diagrams
node scripts/generate.mjs --content content.json --out diagrams/chapter-01

# 3. Validate
node scripts/validate.mjs --dir diagrams/chapter-01
```

## Prerequisites

### Automated Installation (Recommended)

Run the installation script to automatically install and verify mermaid-cli:

```bash
cd $SKILL_DIR  # Path to skill-mermaid-diagrams directory
./scripts/install-deps.sh
```

The script will:
- Check Node.js version (>= 18.0.0 required)
- Install or upgrade mermaid-cli to latest version
- Verify installation and version compatibility
- Provide troubleshooting guidance if needed

### Manual Installation

Alternatively, install Mermaid CLI globally:

```bash
npm install -g @mermaid-js/mermaid-cli
```

Verify installation:

```bash
mmdc --version  # Should be >= 11.0.0
```

## Usage Patterns

### Subagent Workflow (Primary Pattern)

When a user requests diagram generation, spawn a subagent to handle the complete workflow:

```
Task: Generate 3 Mermaid diagrams for chapter 5

Steps:
1. Read $CONTENT_DIR/chapters/chapter-05.md
2. Analyze content and select 3 appropriate diagram templates from: architecture, flowchart, sequence, concept-map, timeline, comparison
3. For each selected template:
   - Read template from $SKILL_DIR/assets/
   - Extract placeholders ({{PLACEHOLDER_NAME}} format)
   - Generate concise labels (max 8 words each) based on chapter content
4. Create content.json with structure:
   {
     "chapter": "chapter-05.md",
     "diagrams": [
       {
         "template": "architecture",
         "placeholders": { "SYSTEM_NAME": "...", ... }
       },
       ...
     ]
   }
5. Save to $CONTENT_DIR/diagrams/chapter-05/content.json
6. Run: node $SKILL_DIR/scripts/generate.mjs --content content.json --out $CONTENT_DIR/diagrams/chapter-05
7. Validate: node $SKILL_DIR/scripts/validate.mjs --dir $CONTENT_DIR/diagrams/chapter-05
8. Report success with file count

Note: Replace $SKILL_DIR and $CONTENT_DIR with actual paths:
- SKILL_DIR: Path to skill-mermaid-diagrams directory
- CONTENT_DIR: Path to your content/project directory
```

### Manual Content Generation

If generating content.json manually:

```bash
# 1. Create content.json (see assets/example-content.json)
# 2. Render
cd $SKILL_DIR  # Path to skill-mermaid-diagrams directory
node scripts/generate.mjs \
  --content /path/to/content.json \
  --out /path/to/output

# 3. Validate
node scripts/validate.mjs --dir /path/to/output
```

**Parameters:**
- `--content` / `-c`: Content JSON file (required)
- `--out` / `-o`: Output directory (default: `./diagrams`)

### Validate All Generated Diagrams

```bash
for dir in diagrams/chapter-*/; do
  node scripts/validate.mjs --dir "$dir"
done
```

## Available Templates

The skill includes 12 professionally-themed templates with consistent color schemes:

1. **architecture.mmd** - System architecture, component diagrams, tool integration
   - Use for: System components, tool pipelines, agent interactions
   - **Fixed node IDs** (space-safe): Uses C1, C2, C3 internally, only labels are customizable
   
2. **flowchart.mmd** - Decision flows, processes, workflows, debugging steps
   - Use for: Decision trees, process flows, validation workflows
   
3. **sequence.mmd** - Actor interactions, message passing, session patterns
   - Use for: API call sequences, actor communication, message flows
   
4. **concept-map.mmd** - Key concepts, mental models, paradigms, relationships
   - Use for: Hierarchical concepts, mental models, knowledge graphs
   - **Improved version** (graph-based, not mindmap): Full color control, readable text
   
5. **radial-concept.mmd** - Layered concepts radiating from center   - Use for: Progressive summarization, abstraction layers, hierarchical models
   - 4 color-coded levels: green → orange → blue → purple
   
6. **timeline.mmd** - Temporal progression, optimization stages, evolution
   - Use for: Project phases, evolution timelines, staged processes
   
7. **comparison.mmd** - Trade-offs, quadrant analysis (2D plotting)
   - Use for: Cost vs performance, effort vs impact (X/Y coordinate plotting)
   - **Requires X/Y coordinates** for items
   
8. **comparison-table.mmd** - Side-by-side feature comparison
   - Use for: AI vs Script decisions, option comparisons, feature matrices
   - **Alternative to quadrant** when you need simple side-by-side, not 2D plotting

9. **gantt.mmd** - Project timelines, task scheduling   - Use for: Project planning, milestone tracking, task dependencies
   - Supports: Multiple sections, task status (done/active/crit), date ranges

10. **mindmap.mmd** - Organic radial mind maps    - Use for: Brainstorming, organic thought structures, free-form concept mapping
    - **Limitation:** Auto-assigns colors/text (limited theme control)
    - **Alternative:** Use radial-concept.mmd for better color control

11. **class-diagram.mmd** - UML class diagrams
    - Use for: Object models, database schemas, system architecture (OOP)
    - Supports: Attributes, methods, relationships (inheritance, composition, association)

12. **state-diagram.mmd** - State machines, lifecycle diagrams
    - Use for: Process states, object lifecycles, workflow stages
    - Supports: Transitions with labels, notes on states, start/end markers

### Template Placeholder Reference

Each template requires specific placeholders. **All placeholders must be provided** to avoid rendering errors.

| Template | Placeholders | Complexity | Required Fields |
|----------|--------------|------------|-----------------|
| architecture | 10 | Medium | SYSTEM_NAME, COMPONENT_1-3_LABEL, EXTERNAL_1-2_LABEL, FLOW_1-4 |
| flowchart | 11 | Medium | START_LABEL, DECISION_1-2, ACTION_1-4, CHOICE_1-2_YES/NO, END_LABEL |
| sequence | 8 | Medium | ACTOR_1-3, MESSAGE_1-5 |
| concept-map | 15 | High | CENTRAL_CONCEPT, BRANCH_1-4, BRANCH_X_SUB_1-3 |
| radial-concept | 13 | Medium | CENTRAL_CONCEPT, LEVEL_1-4_LABEL, LEVEL_X_NODE_1-3 |
| timeline | 6 | Low | EVENT_1-6, DATE_1-6 |
| comparison | 18 | High | COMPARISON_TITLE, X/Y_AXIS_LOW/HIGH, QUADRANT_1-4_LABEL, ITEM_1-5 + X/Y coords |
| comparison-table | 10 | Low | OPTION_1-2_TITLE, OPTION_X_CRITERION_1-4 |
| gantt | 14 | High | CHART_TITLE, SECTION_1-3_TITLE, TASK_X_Y (name/id/start/duration) |
| mindmap | 13 | Medium | ROOT_CONCEPT, BRANCH_1-4, BRANCH_X_CHILD_1-3 |
| class-diagram | 21 | High | CLASS_1-3_NAME, CLASS_X_ATTR_1-3, CLASS_X_METHOD_1-3, REL_1-3_TYPE/LABEL |
| state-diagram | 18 | Medium | STATE_1-8, TRANSITION_1-7_LABEL, STATE_1/4/7_NOTE |

**Important Notes:**

- **architecture.mmd**: Uses fixed node IDs (C1, C2, C3, E1, E2) internally. Only *_LABEL placeholders are customizable. **Labels can contain spaces** (space-safe).
- **concept-map.mmd**: Improved graph-based version (replaced mindmap). Better color control and readability.
- **comparison.mmd**: QuadrantChart requires X/Y coordinates. Use **comparison-table.mmd** for simple side-by-side comparisons.
- **gantt.mmd**: Task status options: `done`, `active`, `crit`, or blank. Date format: YYYY-MM-DD. Duration: Nd (days) or YYYY-MM-DD.
- **mindmap.mmd**: Limited theme control (auto-colors, auto-text). For controlled colors/text, use **radial-concept.mmd** instead.
- **class-diagram.mmd**: Relationship types: `<|--` (inheritance), `*--` (composition), `o--` (aggregation), `-->` (association), `..>` (dependency).
- **state-diagram.mmd**: Uses `stateDiagram-v2` syntax. States are simple identifiers (no spaces). Notes attach to states 1, 4, and 7.
- **Text length limits**: Generator warns if labels exceed recommended length (25-50 chars depending on template).

**Placeholder Naming Convention:**
- Component labels: `COMPONENT_1_LABEL`, `COMPONENT_2_LABEL`
- Branch hierarchy: `BRANCH_1`, `BRANCH_1_SUB_1`, `BRANCH_1_SUB_2`
- Level-based: `LEVEL_1_LABEL`, `LEVEL_1_NODE_1`

---

## Changelog & Migration Notes

### v2.0 (2026-02-15) - Root Cause Fixes

**Breaking Changes:**

1. **architecture.mmd** - Fixed node ID handling (space-safe)
   - **Before:** Used placeholder values as node IDs → failed when labels contained spaces
   - **After:** Uses fixed node IDs (C1, C2, C3) → labels can contain any characters
   - **Migration:** Remove COMPONENT_1, COMPONENT_2, COMPONENT_3 from content.json (only *_LABEL variants needed)

2. **concept-map.mmd** - Replaced mindmap with graph-based version
   - **Before:** Mindmap syntax with auto-colors, black-on-purple text (unreadable)
   - **After:** Graph LR syntax with explicit styling, white text on dark backgrounds
   - **Result:** +100% contrast improvement (2.6:1 → 5.2:1 on purple nodes)
**New Features:**

- **radial-concept.mmd** - Progressive summarization diagrams with 4 color-coded levels
- **comparison-table.mmd** - Side-by-side feature comparison (alternative to quadrant chart)
- **Validation** - Generator now warns about text length, unresolved placeholders, special characters

**All changes target root causes** (template design flaws, missing validation) rather than surface symptoms.

---

## Color Scheme (Consistent Across All Templates)

- **Primary Blue:** `#4A90E2` - Main components, actions
- **Secondary Purple:** `#7B68EE` - Supporting elements
- **Tertiary Green:** `#90EE90` - External actors, success states
- **Warning Yellow:** `#FFD700` - Decisions, cautions
- **Error Red:** `#FF6B6B` - Failures, critical paths

## Output Structure

After generation, each chapter directory contains:

```
diagrams/chapter-01/
├── diagram-01-architecture.mmd   # Mermaid source
├── diagram-01-architecture.svg   # Vector output
├── diagram-01-architecture.png   # Raster output (1200px wide)
├── diagram-02-flowchart.mmd
├── diagram-02-flowchart.svg
├── diagram-02-flowchart.png
├── diagram-03-concept-map.mmd
├── diagram-03-concept-map.svg
├── diagram-03-concept-map.png
└── summary.json                   # Generation metadata
```

## Error Handling

The generator includes robust error handling:

- **Template Selection Failure:** Falls back to first N templates in order
- **Content Generation Failure:** Skips diagram, continues with next
- **Rendering Failure:** Reports error, saves .mmd source for manual debugging
- **Missing mmdc CLI:** Exits early with installation instructions

## Quality Validation

The validator checks each diagram for:

1. ✅ File readable and valid UTF-8
2. ✅ Theme configuration present
3. ✅ No unresolved placeholders ({{PLACEHOLDER}})
4. ✅ SVG file rendered
5. ✅ PNG file rendered
6. ✅ Syntax valid (can re-render without errors)

**Validation workflow:**

```bash
# Generate diagrams
node scripts/generate.mjs --content content.json --out diagrams/chapter-01

# Validate output
node scripts/validate.mjs --dir diagrams/chapter-01

# Fix any failures and re-run
```

## Cost Analysis

**Per Chapter (3 diagrams):**
- Subagent LLM usage:
  - Chapter reading: ~3000 tokens input
  - Template selection: ~500 tokens output
  - Content generation (3 diagrams): ~1500 tokens output
  - Total: ~5000 tokens (~$0.002)
- Rendering: Free (local mmdc)

**At scale (e.g. 14 chapters × 3 diagrams = 42 diagrams):**
- 14 × $0.002 = **~$0.03 total**

**Comparison to AI image generation (42 images):**
- Mermaid diagrams: ~$0.03
- GLM images: ~$0.63
- DALL-E images: ~$2.52
- **Savings: 95-99% vs AI image generation**

## Customization

### Modify Color Scheme

Edit theme variables in any template file (`assets/*.mmd`):

```mermaid
%%{init: {'theme':'base', 'themeVariables': {
  'primaryColor':'#NEW_COLOR',
  'secondaryColor':'#NEW_COLOR',
  ...
}}}%%
```

### Add New Template

1. Create `assets/new-template.mmd` with theme and placeholders
2. Add entry to `TEMPLATES` object in `scripts/generate.mjs`:

```javascript
const TEMPLATES = {
  ...
  "new-template": "Description of when to use this template",
};
```

3. Test with content:

```bash
node scripts/generate.mjs --content test-content.json --out test-output
```

## Troubleshooting

**"mmdc not found"**
- Install: `npm install -g @mermaid-js/mermaid-cli`
- Verify: `which mmdc`

**"Template not found"**
- Check template name in content.json matches file in assets/ (case-sensitive)
- Available templates: architecture, flowchart, sequence, concept-map, radial-concept, timeline, comparison, comparison-table, gantt, mindmap, class-diagram, state-diagram

**"Rendering failed"**
- Check .mmd file for syntax errors
- Manually test: `mmdc -i diagram.mmd -o test.svg`
- Validate with: `node scripts/validate.mjs --dir output_dir`

**Unresolved placeholders in output ({{PLACEHOLDER}})**
- Subagent didn't generate all required placeholder values
- Check template file to see required placeholders
- Manually add missing values to content.json and re-run generate.mjs

**Subagent failed**
- Check chapter file path is correct
- Verify skill path is accessible from subagent
- Ensure mmdc is installed globally (subagent needs it too)

## Examples

### Generated Architecture Diagram

```mermaid
%%{init: {'theme':'base', ...}}%%
graph TB
    subgraph "Agent System"
        Gateway[Gateway Process]
        Session[Session Manager]
        Tools[Tool Registry]
    end

    User((User))
    Provider((LLM Provider))

    User -->|Request| Gateway
    Gateway -->|Route| Session
    Session -->|Select Tool| Tools
    Tools -->|Execute| Provider
```

**Output:** Clean, consistent, professional diagram with uniform styling across all chapters.

## Best Practices

1. **Consistent counts:** Use same `--max` value for all chapters (e.g., 3)
2. **Review before commit:** Run validator on all outputs before pushing
3. **Version control:** Commit both .mmd source and .svg/.png renders
4. **Iterate templates:** If diagrams look wrong, adjust template then regenerate
5. **Manual touch-ups:** Edit .mmd files directly for fine-tuning, then re-render with `mmdc`

## Testing

### Installation Test
```bash
./scripts/install-deps.sh
```

Verifies that mermaid-cli is installed and meets version requirements.

### Functional Test

1. Create test content: `assets/example-content.json` (already included)
2. Generate diagrams: `node scripts/generate.mjs --content assets/example-content.json --out test-output`
3. Validate output: `node scripts/validate.mjs --dir test-output`
4. Verify all checks pass

## References

### Local Documentation

- **Mermaid Syntax Guide:** `references/mermaid-syntax.md` - Quick reference for diagram syntax, theming, and common patterns
- **Example Content:** `assets/example-content.json` - Real-world content structure example

### External Resources

- **Mermaid Docs:** https://mermaid.js.org/
- **Syntax Reference:** https://mermaid.js.org/intro/syntax-reference.html
- **Theming Guide:** https://mermaid.js.org/config/theming.html
- **CLI Documentation:** https://github.com/mermaid-js/mermaid-cli
- **Live Editor:** https://mermaid.live/ (interactive testing)

## [Additional Markdown]

### README.md

# skill-mermaid-diagrams

Generate professional, consistently-styled Mermaid diagrams for technical content. 12 template types with automatic validation and rendering.

## Templates

| Template | Best For |
|----------|----------|
| **architecture** | System components, tool pipelines, agent interactions |
| **flowchart** | Decision trees, process flows, validation workflows |
| **sequence** | API call sequences, actor communication, message flows |
| **concept-map** | Hierarchical concepts, mental models, knowledge graphs |
| **radial-concept** | Progressive summarization, abstraction layers |
| **timeline** | Project phases, evolution timelines, staged processes |
| **comparison** | Quadrant analysis, cost vs performance (X/Y plotting) |
| **comparison-table** | Side-by-side feature comparison |
| **gantt** | Project planning, milestone tracking, task dependencies |
| **mindmap** | Brainstorming, organic thought structures |
| **class-diagram** | Object models, database schemas, UML |
| **state-diagram** | State machines, lifecycles, workflow stages |

All templates share a consistent color scheme and professional styling.

## Quick Start

**1. Install dependencies**

```bash
npm install -g @mermaid-js/mermaid-cli
```

**2. Create a content file** (see `assets/example-content.json`)

```json
{
  "chapter": "chapter-01.md",
  "diagrams": [
    {
      "template": "architecture",
      "placeholders": {
        "SYSTEM_NAME": "My System",
        "COMPONENT_1_LABEL": "Frontend",
        "COMPONENT_2_LABEL": "Backend",
        "COMPONENT_3_LABEL": "Database",
        "EXTERNAL_1_LABEL": "User",
        "EXTERNAL_2_LABEL": "API Client",
        "FLOW_1": "Request",
        "FLOW_2": "Process",
        "FLOW_3": "Query",
        "FLOW_4": "Response"
      }
    }
  ]
}
```

**3. Generate and validate**

```bash
node scripts/generate.mjs --content content.json --out diagrams/
node scripts/validate.mjs --dir diagrams/
```

Output: `.mmd` source + `.svg` vector + `.png` raster for each diagram.

## Subagent Pattern

When used as a skill, spawn a subagent:

```
Generate 3 Mermaid diagrams for /path/to/chapter.md and save to diagrams/chapter-01/
```

The subagent reads the chapter, selects templates, generates placeholder values, runs the scripts, and validates output.

## Project Structure

```
assets/          # 12 Mermaid templates (.mmd) + example content
scripts/         # generate, validate, semantic-validate, auto-correct
references/      # Mermaid syntax quick reference
tests/           # Semantic validation test suite
SKILL.md         # Full skill documentation
```

## Documentation

See [SKILL.md](SKILL.md) for complete documentation including:
- Template placeholder reference
- Validation workflow
- Customization guide
- Troubleshooting

## License

MIT

### references/mermaid-syntax.md

# Mermaid Syntax Reference

Quick reference guide for Mermaid diagram syntax used in the skill-mermaid-diagrams.

## Official Documentation

- **Mermaid Docs:** https://mermaid.js.org/
- **Syntax Reference:** https://mermaid.js.org/intro/syntax-reference.html
- **Theming Guide:** https://mermaid.js.org/config/theming.html
- **CLI Documentation:** https://github.com/mermaid-js/mermaid-cli

## Graph/Architecture Diagrams

### Basic Syntax

```mermaid
graph TB
    A[Rectangle] --> B{Decision}
    B -->|Yes| C[Result 1]
    B -->|No| D[Result 2]
```

### Direction Options

- `TB` or `TD` - Top to Bottom
- `BT` - Bottom to Top
- `LR` - Left to Right
- `RL` - Right to Left

### Node Shapes

```mermaid
graph LR
    A[Rectangle]
    B(Rounded)
    C([Stadium])
    D[[Subroutine]]
    E[(Database)]
    F((Circle))
    G{Diamond}
    H{{Hexagon}}
```

### Edge Types

```mermaid
graph LR
    A --> B    %% Solid arrow
    C -.-> D   %% Dotted arrow
    E ==> F    %% Thick arrow
    G --- H    %% Solid line
    I -.- J    %% Dotted line
    K === L    %% Thick line
```

### Edge Labels

```mermaid
graph LR
    A -->|Label| B
    C -.->|Dotted| D
    E ==>|Thick| F
```

### Subgraphs

```mermaid
graph TB
    subgraph "Container Name"
        A[Component 1]
        B[Component 2]
    end
    
    C[External] --> A
```

## Flowcharts

### Basic Syntax

```mermaid
flowchart TD
    Start([Start]) --> Decision{Check?}
    Decision -->|Yes| Action1[Process]
    Decision -->|No| Action2[Skip]
    Action1 --> End([End])
    Action2 --> End
```

### Extended Node Types (Flowchart-Specific)

```mermaid
flowchart LR
    A[/Parallelogram/]
    B[\Inverted Parallelogram\]
    C[/Trapezoid\]
    D[\Inverted Trapezoid/]
```

## Sequence Diagrams

### Basic Syntax

```mermaid
sequenceDiagram
    participant A as Alice
    participant B as Bob
    
    A->>B: Request
    B->>A: Response
    A->>B: Acknowledge
```

### Message Types

```mermaid
sequenceDiagram
    A->>B: Solid arrow
    A-->>B: Dotted arrow
    A-)B: Open arrow
    A--)B: Dotted open arrow
    A-xB: Cross (async)
    A--xB: Dotted cross
```

### Activation

```mermaid
sequenceDiagram
    participant A
    participant B
    
    A->>+B: Activate B
    B->>-A: Deactivate B
```

### Notes

```mermaid
sequenceDiagram
    participant A
    participant B
    
    Note right of A: Note on right
    Note left of B: Note on left
    Note over A,B: Note spanning both
```

## Styling and Theming

### Theme Configuration

```mermaid
%%{init: {'theme':'base', 'themeVariables': {
  'primaryColor':'#4A90E2',
  'primaryTextColor':'#fff',
  'primaryBorderColor':'#2E5C8A',
  'lineColor':'#333',
  'secondaryColor':'#7B68EE',
  'tertiaryColor':'#90EE90'
}}}%%
graph TB
    A[Node]
```

### Available Themes

- `default` - Mermaid default theme
- `base` - Customizable base theme (used in this skill)
- `dark` - Dark mode theme
- `forest` - Forest green theme
- `neutral` - Neutral gray theme

### Class Definitions

```mermaid
graph TB
    A[Node 1]
    B[Node 2]
    C[Node 3]
    
    classDef primary fill:#4A90E2,stroke:#2E5C8A,color:#fff
    classDef secondary fill:#7B68EE,stroke:#5A4FCF,color:#fff
    
    class A,B primary
    class C secondary
```

## Common Patterns Used in This Skill

### Architecture Pattern (System Components)

```mermaid
%%{init: {'theme':'base', 'themeVariables': {...}}}%%
graph TB
    subgraph "System Name"
        Component1[Main Component]
        Component2[Secondary Component]
    end
    
    External((User))
    
    External -->|Request| Component1
    Component1 -->|Process| Component2
    Component2 -->|Response| External
    
    classDef primary fill:#4A90E2,stroke:#2E5C8A,color:#fff
    class Component1,Component2 primary
```

### Flowchart Pattern (Decision Trees)

```mermaid
%%{init: {'theme':'base', 'themeVariables': {...}}}%%
flowchart TD
    Start([Begin]) --> Decision{Condition?}
    Decision -->|Yes| Action1[Do This]
    Decision -->|No| Action2[Do That]
    Action1 --> End([Finish])
    Action2 --> End
    
    classDef startEnd fill:#90EE90,stroke:#6DBE6D,color:#333
    classDef decision fill:#FFD700,stroke:#DAA520,color:#333
    classDef action fill:#4A90E2,stroke:#2E5C8A,color:#fff
    
    class Start,End startEnd
    class Decision decision
    class Action1,Action2 action
```

### Sequence Pattern (Actor Interactions)

```mermaid
%%{init: {'theme':'base', 'themeVariables': {...}}}%%
sequenceDiagram
    participant User
    participant System
    participant Database
    
    User->>System: Request
    activate System
    System->>Database: Query
    activate Database
    Database-->>System: Data
    deactivate Database
    System-->>User: Response
    deactivate System
```

## Best Practices for This Skill

1. **Always include theme initialization block** at the top of each .mmd file
2. **Use consistent color scheme** across all diagrams:
   - Primary Blue: `#4A90E2` (main components)
   - Secondary Purple: `#7B68EE` (supporting elements)
   - Tertiary Green: `#90EE90` (external actors, success)
   - Warning Yellow: `#FFD700` (decisions, cautions)
   - Error Red: `#FF6B6B` (failures, critical paths)

3. **Keep labels concise** - max 8 words per label
4. **Use semantic naming** for placeholders (SYSTEM_NAME, COMPONENT_1, FLOW_1)
5. **Validate syntax** before rendering with `mmdc`
6. **Test rendering** with transparent background (`-b transparent`)

## Troubleshooting Common Syntax Errors

### Error: "Syntax error in graph"
**Cause:** Malformed node or edge definition  
**Fix:** Check for missing brackets, quotes, or arrows

### Error: "Unexpected token"
**Cause:** Special characters not escaped  
**Fix:** Wrap labels in quotes: `A["Label with special chars!"]`

### Error: "Cannot read property"
**Cause:** Invalid theme variable  
**Fix:** Check variable names against Mermaid theme schema

### Error: "Duplicate ID"
**Cause:** Node ID used twice  
**Fix:** Use unique IDs for each node (A, B, C, etc.)

## Advanced Features

### Links in Nodes

```mermaid
graph LR
    A["Node with link"]
    click A "https://example.com" "Tooltip text"
```

### Comments

```mermaid
graph TB
    %% This is a comment
    A[Node] --> B[Another Node]
    %% Comments are ignored during rendering
```

### Direction-Specific Styling

```mermaid
graph LR
    A --> B
    B --> C
    C --> D
    
    linkStyle 0 stroke:#ff3,stroke-width:4px
    linkStyle 1 stroke:#f33,stroke-width:2px
```

## Rendering Configuration (CLI)

### Basic Rendering

```bash
mmdc -i input.mmd -o output.svg
```

### With Options

```bash
mmdc -i input.mmd -o output.svg \
  -t base \                    # Theme
  -b transparent \             # Background
  -w 1200 \                    # Width (PNG only)
  -H 800                       # Height (PNG only)
```

### Multiple Outputs

```bash
mmdc -i input.mmd -o output.svg  # Vector
mmdc -i input.mmd -o output.png -w 1200  # Raster
```

## Additional Resources

- **Live Editor:** https://mermaid.live/ (test syntax interactively)
- **VS Code Extension:** Markdown Preview Mermaid Support
- **GitHub Support:** Mermaid diagrams render in GitHub Markdown
- **Examples Gallery:** https://mermaid.js.org/ecosystem/integrations.html

---

**Note:** This reference covers the subset of Mermaid syntax used in the skill-mermaid-diagrams. For comprehensive documentation, see https://mermaid.js.org/


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chunhualiao",
  "slug": "skill-mermaid-diagrams",
  "displayName": "generate mermaid diagrams",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771222680762,
    "commit": "https://github.com/openclaw/skills/commit/71019537aba069c4bf087469fa6abe1039f8aab3"
  },
  "history": []
}
```

### assets/architecture.mmd.txt

```text
%%{init: {'theme':'base', 'themeVariables': { 'primaryColor':'#4A90E2','primaryTextColor':'#fff','primaryBorderColor':'#2E5C8A','lineColor':'#333','secondaryColor':'#7B68EE','tertiaryColor':'#90EE90','background':'#f9f9f9','mainBkg':'#4A90E2','secondBkg':'#7B68EE','tertiaryBkg':'#90EE90'}}}%%
graph TB
    subgraph "{{SYSTEM_NAME}}"
        C1[{{COMPONENT_1_LABEL}}]
        C2[{{COMPONENT_2_LABEL}}]
        C3[{{COMPONENT_3_LABEL}}]
    end
    
    E1(({{EXTERNAL_1_LABEL}}))
    E2(({{EXTERNAL_2_LABEL}}))
    
    E1 -->|{{FLOW_1}}| C1
    C1 -->|{{FLOW_2}}| C2
    C2 -->|{{FLOW_3}}| C3
    C3 -->|{{FLOW_4}}| E2
    
    classDef primary fill:#4A90E2,stroke:#2E5C8A,stroke-width:2px,color:#fff
    classDef secondary fill:#7B68EE,stroke:#5A4FCF,stroke-width:2px,color:#fff
    classDef external fill:#90EE90,stroke:#6DBE6D,stroke-width:2px,color:#333
    
    class C1,C2 primary
    class C3 secondary
    class E1,E2 external
```

### assets/class-diagram.mmd.txt

```text
%%{init: {'theme':'base', 'themeVariables': { 'primaryColor':'#4A90E2','primaryTextColor':'#fff','primaryBorderColor':'#2E5C8A','lineColor':'#333','secondaryColor':'#7B68EE','tertiaryColor':'#90EE90'}}}%%
classDiagram
    class {{CLASS_1_NAME}} {
        {{CLASS_1_ATTR_1}}
        {{CLASS_1_ATTR_2}}
        {{CLASS_1_ATTR_3}}
        {{CLASS_1_METHOD_1}}
        {{CLASS_1_METHOD_2}}
    }
    
    class {{CLASS_2_NAME}} {
        {{CLASS_2_ATTR_1}}
        {{CLASS_2_ATTR_2}}
        {{CLASS_2_METHOD_1}}
    }
    
    class {{CLASS_3_NAME}} {
        {{CLASS_3_ATTR_1}}
        {{CLASS_3_ATTR_2}}
        {{CLASS_3_ATTR_3}}
        {{CLASS_3_METHOD_1}}
        {{CLASS_3_METHOD_2}}
        {{CLASS_3_METHOD_3}}
    }
    
    {{CLASS_1_NAME}} {{REL_1_TYPE}} {{CLASS_2_NAME}} : {{REL_1_LABEL}}
    {{CLASS_2_NAME}} {{REL_2_TYPE}} {{CLASS_3_NAME}} : {{REL_2_LABEL}}
    {{CLASS_1_NAME}} {{REL_3_TYPE}} {{CLASS_3_NAME}} : {{REL_3_LABEL}}
```

### assets/comparison-table.mmd.txt

```text
%%{init: {'theme':'base', 'themeVariables': { 'primaryColor':'#4A90E2','primaryTextColor':'#fff','primaryBorderColor':'#2E5C8A','lineColor':'#333','secondaryColor':'#7B68EE','tertiaryColor':'#90EE90'}}}%%
graph LR
    subgraph "{{OPTION_1_TITLE}}"
        direction TB
        O1C1["{{OPTION_1_CRITERION_1}}"]
        O1C2["{{OPTION_1_CRITERION_2}}"]
        O1C3["{{OPTION_1_CRITERION_3}}"]
        O1C4["{{OPTION_1_CRITERION_4}}"]
    end
    
    subgraph "{{OPTION_2_TITLE}}"
        direction TB
        O2C1["{{OPTION_2_CRITERION_1}}"]
        O2C2["{{OPTION_2_CRITERION_2}}"]
        O2C3["{{OPTION_2_CRITERION_3}}"]
        O2C4["{{OPTION_2_CRITERION_4}}"]
    end
    
    classDef option1 fill:#4A90E2,stroke:#2E5C8A,stroke-width:2px,color:#fff
    classDef option2 fill:#7B68EE,stroke:#5A4FCF,stroke-width:2px,color:#fff
    
    class O1C1,O1C2,O1C3,O1C4 option1
    class O2C1,O2C2,O2C3,O2C4 option2
```

### assets/comparison.mmd.txt

```text
%%{init: {'theme':'base', 'quadrantChart': {'chartWidth':600, 'chartHeight':600}, 'themeVariables': { 'quadrant1Fill':'#4A90E2','quadrant2Fill':'#7B68EE','quadrant3Fill':'#90EE90','quadrant4Fill':'#FFD700'}}}%%
quadrantChart
    title {{COMPARISON_TITLE}}
    x-axis {{X_AXIS_LOW}} --> {{X_AXIS_HIGH}}
    y-axis {{Y_AXIS_LOW}} --> {{Y_AXIS_HIGH}}
    quadrant-1 {{QUADRANT_1_LABEL}}
    quadrant-2 {{QUADRANT_2_LABEL}}
    quadrant-3 {{QUADRANT_3_LABEL}}
    quadrant-4 {{QUADRANT_4_LABEL}}
    {{ITEM_1}}: [{{X_1}}, {{Y_1}}]
    {{ITEM_2}}: [{{X_2}}, {{Y_2}}]
    {{ITEM_3}}: [{{X_3}}, {{Y_3}}]
    {{ITEM_4}}: [{{X_4}}, {{Y_4}}]
    {{ITEM_5}}: [{{X_5}}, {{Y_5}}]
```

### assets/concept-map.mmd.txt

```text
%%{init: {'theme':'base', 'themeVariables': { 'primaryColor':'#4A90E2','primaryTextColor':'#fff','primaryBorderColor':'#2E5C8A','lineColor':'#333','secondaryColor':'#7B68EE','tertiaryColor':'#90EE90'}}}%%
graph LR
    Central["{{CENTRAL_CONCEPT}}"]
    
    B1["{{BRANCH_1}}"]
    B1S1["{{BRANCH_1_SUB_1}}"]
    B1S2["{{BRANCH_1_SUB_2}}"]
    B1S3["{{BRANCH_1_SUB_3}}"]
    
    B2["{{BRANCH_2}}"]
    B2S1["{{BRANCH_2_SUB_1}}"]
    B2S2["{{BRANCH_2_SUB_2}}"]
    
    B3["{{BRANCH_3}}"]
    B3S1["{{BRANCH_3_SUB_1}}"]
    B3S2["{{BRANCH_3_SUB_2}}"]
    B3S3["{{BRANCH_3_SUB_3}}"]
    
    B4["{{BRANCH_4}}"]
    B4S1["{{BRANCH_4_SUB_1}}"]
    B4S2["{{BRANCH_4_SUB_2}}"]
    
    Central --- B1
    Central --- B2
    Central --- B3
    Central --- B4
    
    B1 --- B1S1
    B1 --- B1S2
    B1 --- B1S3
    
    B2 --- B2S1
    B2 --- B2S2
    
    B3 --- B3S1
    B3 --- B3S2
    B3 --- B3S3
    
    B4 --- B4S1
    B4 --- B4S2
    
    classDef central fill:#4A90E2,stroke:#2E5C8A,stroke-width:4px,color:#fff,font-size:16px,font-weight:bold
    classDef branch fill:#7B68EE,stroke:#5A4FCF,stroke-width:3px,color:#fff,font-size:14px
    classDef leaf fill:#90EE90,stroke:#6DBE6D,stroke-width:2px,color:#333,font-size:12px
    
    class Central central
    class B1,B2,B3,B4 branch
    class B1S1,B1S2,B1S3,B2S1,B2S2,B3S1,B3S2,B3S3,B4S1,B4S2 leaf
```

### assets/example-content.json

```json
{
  "chapter": "chapter-01.md",
  "diagrams": [
    {
      "template": "concept-map",
      "placeholders": {
        "CENTRAL_CONCEPT": "AI-Native Development",
        "BRANCH_1": "Conversational Interface",
        "BRANCH_1_SUB_1": "Natural language requests",
        "BRANCH_1_SUB_2": "Context awareness",
        "BRANCH_1_SUB_3": "Iterative refinement",
        "BRANCH_2": "Agent Autonomy",
        "BRANCH_2_SUB_1": "Tool selection",
        "BRANCH_2_SUB_2": "Decision making",
        "BRANCH_3": "Infrastructure",
        "BRANCH_3_SUB_1": "Gateway process",
        "BRANCH_3_SUB_2": "Session management",
        "BRANCH_3_SUB_3": "Provider integration",
        "BRANCH_4": "Patterns",
        "BRANCH_4_SUB_1": "Declarative specification",
        "BRANCH_4_SUB_2": "Progressive disclosure"
      }
    },
    {
      "template": "architecture",
      "placeholders": {
        "SYSTEM_NAME": "Web Application",
        "COMPONENT_1_LABEL": "User Requests",
        "COMPONENT_2_LABEL": "Gateway Process",
        "COMPONENT_3_LABEL": "AI Agent",
        "EXTERNAL_1_LABEL": "User Input",
        "EXTERNAL_2_LABEL": "Response",
        "FLOW_1": "Submit request",
        "FLOW_2": "Route to agent",
        "FLOW_3": "Process with LLM",
        "FLOW_4": "Return result"
      }
    },
    {
      "template": "flowchart",
      "placeholders": {
        "START_LABEL": "User Request",
        "DECISION_1": "Complex task?",
        "CHOICE_1_YES": "Yes",
        "CHOICE_1_NO": "No",
        "ACTION_1": "Spawn subagent",
        "ACTION_2": "Handle directly",
        "DECISION_2": "Need tools?",
        "CHOICE_2_YES": "Yes",
        "CHOICE_2_NO": "No",
        "ACTION_3": "Execute tools",
        "ACTION_4": "Generate response",
        "END_LABEL": "Deliver result"
      }
    }
  ]
}
```

### assets/flowchart.mmd.txt

```text
%%{init: {'theme':'base', 'themeVariables': { 'primaryColor':'#4A90E2','primaryTextColor':'#fff','primaryBorderColor':'#2E5C8A','lineColor':'#333','secondaryColor':'#7B68EE','tertiaryColor':'#90EE90'}}}%%
flowchart TD
    Start([{{START_LABEL}}]) --> Decision1{{{DECISION_1}}}
    Decision1 -->|{{CHOICE_1_YES}}| Action1[{{ACTION_1}}]
    Decision1 -->|{{CHOICE_1_NO}}| Action2[{{ACTION_2}}]
    Action1 --> Decision2{{{DECISION_2}}}
    Action2 --> Decision2
    Decision2 -->|{{CHOICE_2_YES}}| Action3[{{ACTION_3}}]
    Decision2 -->|{{CHOICE_2_NO}}| Action4[{{ACTION_4}}]
    Action3 --> End([{{END_LABEL}}])
    Action4 --> End
    
    classDef startEnd fill:#90EE90,stroke:#6DBE6D,stroke-width:3px,color:#333
    classDef decision fill:#FFD700,stroke:#DAA520,stroke-width:2px,color:#333
    classDef action fill:#4A90E2,stroke:#2E5C8A,stroke-width:2px,color:#fff
    
    class Start,End startEnd
    class Decision1,Decision2 decision
    class Action1,Action2,Action3,Action4 action
```

### assets/gantt.mmd.txt

```text
%%{init: {'theme':'base', 'themeVariables': { 'primaryColor':'#4A90E2','primaryTextColor':'#fff','primaryBorderColor':'#2E5C8A','lineColor':'#333','secondaryColor':'#7B68EE','tertiaryColor':'#90EE90'}}}%%
gantt
    title {{CHART_TITLE}}
    dateFormat YYYY-MM-DD
    
    section {{SECTION_1_TITLE}}
    {{TASK_1_1}}           :{{TASK_1_1_ID}}, {{TASK_1_1_START}}, {{TASK_1_1_DURATION}}
    {{TASK_1_2}}           :{{TASK_1_2_ID}}, {{TASK_1_2_START}}, {{TASK_1_2_DURATION}}
    {{TASK_1_3}}           :{{TASK_1_3_ID}}, {{TASK_1_3_START}}, {{TASK_1_3_DURATION}}
    
    section {{SECTION_2_TITLE}}
    {{TASK_2_1}}           :{{TASK_2_1_ID}}, {{TASK_2_1_START}}, {{TASK_2_1_DURATION}}
    {{TASK_2_2}}           :{{TASK_2_2_ID}}, {{TASK_2_2_START}}, {{TASK_2_2_DURATION}}
    
    section {{SECTION_3_TITLE}}
    {{TASK_3_1}}           :{{TASK_3_1_ID}}, {{TASK_3_1_START}}, {{TASK_3_1_DURATION}}
    {{TASK_3_2}}           :{{TASK_3_2_ID}}, {{TASK_3_2_START}}, {{TASK_3_2_DURATION}}
```

### assets/mindmap.mmd.txt

```text
%%{init: {'theme':'base', 'themeVariables': { 'primaryColor':'#4A90E2','primaryTextColor':'#fff','primaryBorderColor':'#2E5C8A','lineColor':'#333'}}}%%
mindmap
  root(({{ROOT_CONCEPT}}))
    {{BRANCH_1}}
      {{BRANCH_1_CHILD_1}}
      {{BRANCH_1_CHILD_2}}
      {{BRANCH_1_CHILD_3}}
    {{BRANCH_2}}
      {{BRANCH_2_CHILD_1}}
      {{BRANCH_2_CHILD_2}}
    {{BRANCH_3}}
      {{BRANCH_3_CHILD_1}}
      {{BRANCH_3_CHILD_2}}
      {{BRANCH_3_CHILD_3}}
    {{BRANCH_4}}
      {{BRANCH_4_CHILD_1}}
      {{BRANCH_4_CHILD_2}}
```

### assets/radial-concept.mmd.txt

```text
%%{init: {'theme':'base', 'themeVariables': { 'primaryColor':'#4A90E2','primaryTextColor':'#fff','primaryBorderColor':'#2E5C8A','lineColor':'#333','secondaryColor':'#7B68EE','tertiaryColor':'#90EE90'}}}%%
graph TD
    Central(("{{CENTRAL_CONCEPT}}"))
    
    subgraph "{{LEVEL_1_LABEL}}"
        L1N1["{{LEVEL_1_NODE_1}}"]
        L1N2["{{LEVEL_1_NODE_2}}"]
        L1N3["{{LEVEL_1_NODE_3}}"]
    end
    
    subgraph "{{LEVEL_2_LABEL}}"
        L2N1["{{LEVEL_2_NODE_1}}"]
        L2N2["{{LEVEL_2_NODE_2}}"]
    end
    
    subgraph "{{LEVEL_3_LABEL}}"
        L3N1["{{LEVEL_3_NODE_1}}"]
        L3N2["{{LEVEL_3_NODE_2}}"]
        L3N3["{{LEVEL_3_NODE_3}}"]
    end
    
    subgraph "{{LEVEL_4_LABEL}}"
        L4N1["{{LEVEL_4_NODE_1}}"]
        L4N2["{{LEVEL_4_NODE_2}}"]
    end
    
    Central ---|Level 1| L1N1
    Central ---|Level 1| L1N2
    Central ---|Level 1| L1N3
    
    Central ---|Level 2| L2N1
    Central ---|Level 2| L2N2
    
    Central ---|Level 3| L3N1
    Central ---|Level 3| L3N2
    Central ---|Level 3| L3N3
    
    Central ---|Level 4| L4N1
    Central ---|Level 4| L4N2
    
    classDef central fill:#2C5AA0,stroke:#1E3A70,stroke-width:5px,color:#fff,font-size:18px,font-weight:bold
    classDef level1 fill:#90EE90,stroke:#6DBE6D,stroke-width:3px,color:#333,font-size:14px
    classDef level2 fill:#FFB347,stroke:#DAA520,stroke-width:3px,color:#333,font-size:14px
    classDef level3 fill:#7B68EE,stroke:#5A4FCF,stroke-width:3px,color:#fff,font-size:14px
    classDef level4 fill:#9B59B6,stroke:#7D3C98,stroke-width:3px,color:#fff,font-size:14px
    
    class Central central
    class L1N1,L1N2,L1N3 level1
    class L2N1,L2N2 level2
    class L3N1,L3N2,L3N3 level3
    class L4N1,L4N2 level4
```

### assets/sequence.mmd.txt

```text
%%{init: {'theme':'base', 'themeVariables': { 'actorBkg':'#4A90E2','actorBorder':'#2E5C8A','actorTextColor':'#fff','signalColor':'#333','signalTextColor':'#333','labelBoxBkgColor':'#7B68EE','labelBoxBorderColor':'#5A4FCF','labelTextColor':'#fff','loopTextColor':'#333','noteBorderColor':'#FFD700','noteBkgColor':'#FFFACD','noteTextColor':'#333'}}}%%
sequenceDiagram
    participant {{ACTOR_1}} as {{ACTOR_1_LABEL}}
    participant {{ACTOR_2}} as {{ACTOR_2_LABEL}}
    participant {{ACTOR_3}} as {{ACTOR_3_LABEL}}
    
    {{ACTOR_1}}->>{{ACTOR_2}}: {{MESSAGE_1}}
    activate {{ACTOR_2}}
    Note over {{ACTOR_2}}: {{NOTE_1}}
    {{ACTOR_2}}->>{{ACTOR_3}}: {{MESSAGE_2}}
    activate {{ACTOR_3}}
    {{ACTOR_3}}-->>{{ACTOR_2}}: {{RESPONSE_1}}
    deactivate {{ACTOR_3}}
    {{ACTOR_2}}-->>{{ACTOR_1}}: {{RESPONSE_2}}
    deactivate {{ACTOR_2}}
    
    opt {{OPTIONAL_CONDITION}}
        {{ACTOR_1}}->>{{ACTOR_3}}: {{MESSAGE_3}}
        {{ACTOR_3}}-->>{{ACTOR_1}}: {{RESPONSE_3}}
    end
```

### assets/state-diagram.mmd.txt

```text
%%{init: {'theme':'base', 'themeVariables': { 'primaryColor':'#4A90E2','primaryTextColor':'#fff','primaryBorderColor':'#2E5C8A','lineColor':'#333','secondaryColor':'#7B68EE','tertiaryColor':'#90EE90'}}}%%
stateDiagram-v2
    direction LR
    [*] --> {{STATE_1}}
    {{STATE_1}} --> {{STATE_2}} : {{TRANSITION_1_LABEL}}
    {{STATE_2}} --> {{STATE_3}} : {{TRANSITION_2_LABEL}}
    {{STATE_3}} --> {{STATE_4}} : {{TRANSITION_3_LABEL}}
    {{STATE_4}} --> {{STATE_5}} : {{TRANSITION_4_LABEL}}
    {{STATE_5}} --> {{STATE_6}} : {{TRANSITION_5_LABEL}}
    {{STATE_6}} --> {{STATE_7}} : {{TRANSITION_6_LABEL}}
    {{STATE_7}} --> {{STATE_8}} : {{TRANSITION_7_LABEL}}
    {{STATE_8}} --> [*]

    note right of {{STATE_1}}
        {{STATE_1_NOTE}}
    end note

    note right of {{STATE_4}}
        {{STATE_4_NOTE}}
    end note

    note right of {{STATE_7}}
        {{STATE_7_NOTE}}
    end note
```

### assets/timeline.mmd.txt

```text
%%{init: {'theme':'base', 'themeVariables': { 'primaryColor':'#4A90E2','cScale0':'#4A90E2','cScale1':'#7B68EE','cScale2':'#90EE90','cScale3':'#FFD700','cScale4':'#FF6B6B'}}}%%
timeline
    title {{TIMELINE_TITLE}}
    section {{PHASE_1}}
        {{EVENT_1_1}} : {{EVENT_1_1_DESC}}
        {{EVENT_1_2}} : {{EVENT_1_2_DESC}}
    section {{PHASE_2}}
        {{EVENT_2_1}} : {{EVENT_2_1_DESC}}
        {{EVENT_2_2}} : {{EVENT_2_2_DESC}}
    section {{PHASE_3}}
        {{EVENT_3_1}} : {{EVENT_3_1_DESC}}
        {{EVENT_3_2}} : {{EVENT_3_2_DESC}}
```

### package.json

```json
{
  "name": "skill-mermaid-diagrams",
  "version": "1.0.0",
  "description": "Generate consistent, template-based Mermaid diagrams for technical content",
  "type": "module",
  "keywords": [
    "mermaid",
    "diagrams",
    "technical",
    "documentation",
    "templates",
    "skill"
  ],
  "license": "MIT",
  "scripts": {
    "generate": "node scripts/generate.mjs",
    "validate": "node scripts/validate.mjs",
    "test": "node scripts/run-semantic-tests.mjs && npm run test:render",
    "test:semantic": "node scripts/run-semantic-tests.mjs",
    "test:render": "node scripts/generate.mjs --content tests/all-templates-content.json --out test-output && node scripts/validate.mjs --dir test-output && rm -rf test-output",
    "install-deps": "./scripts/install-deps.sh"
  },
  "dependencies": {},
  "peerDependencies": {
    "@mermaid-js/mermaid-cli": "^11.0.0"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### scripts/auto-correct.mjs

```
#!/usr/bin/env node
/**
 * Automatic Correction with Iterative Validation
 * 
 * Implements iterative feedback cycle:
 * 1. Validate content semantically
 * 2. Detect template/content mismatches
 * 3. Generate corrected versions with suggested templates
 * 4. Re-validate corrections
 * 5. Repeat until all diagrams pass or max iterations reached
 * 
 * This is the "right and hard things" implementation - proper engineering feedback loop.
 */

import fs from "fs";
import path from "path";
import { parseArgs } from "util";
import { validateSemantics, generateCorrections } from "./semantic-validate.mjs";

/**
 * Template placeholder mappings for auto-conversion
 */
const TEMPLATE_CONVERSIONS = {
  // Flowchart (sequential) → State-diagram
  'flowchart->state-diagram': (placeholders) => {
    const converted = {};
    let stateIndex = 1;
    let transitionIndex = 1;
    
    // Extract sequential actions
    const actions = Object.entries(placeholders)
      .filter(([k, v]) => k.includes('ACTION') || k.includes('LABEL'))
      .sort((a, b) => a[0].localeCompare(b[0]));
    
    for (const [key, value] of actions) {
      converted[`STATE_${stateIndex}`] = value;
      if (stateIndex > 1) {
        converted[`TRANSITION_${transitionIndex}_LABEL`] = 'Next';
        transitionIndex++;
      }
      stateIndex++;
    }
    
    return converted;
  },
  
  // Flowchart (sequential) → Timeline
  'flowchart->timeline': (placeholders) => {
    const converted = {};
    let eventIndex = 1;
    
    const actions = Object.entries(placeholders)
      .filter(([k, v]) => k.includes('ACTION') || k.includes('LABEL'))
      .sort((a, b) => a[0].localeCompare(b[0]));
    
    for (const [key, value] of actions) {
      converted[`EVENT_${eventIndex}`] = value;
      converted[`DATE_${eventIndex}`] = `Phase ${eventIndex}`;
      eventIndex++;
    }
    
    return converted;
  },
  
  // Architecture → Flowchart
  'architecture->flowchart': (placeholders) => {
    const converted = {};
    let actionIndex = 1;
    
    const components = Object.entries(placeholders)
      .filter(([k, v]) => k.includes('COMPONENT') && k.includes('LABEL'))
      .sort((a, b) => a[0].localeCompare(b[0]));
    
    if (components.length > 0) {
      converted.START_LABEL = components[0][1];
    }
    
    for (let i = 1; i < components.length; i++) {
      converted[`ACTION_${actionIndex}`] = components[i][1];
      actionIndex++;
    }
    
    if (components.length > 0) {
      converted.END_LABEL = 'Complete';
    }
    
    return converted;
  },
  
  // Sequence (single-actor) → Flowchart
  'sequence->flowchart': (placeholders) => {
    const converted = {};
    let actionIndex = 1;
    
    const messages = Object.entries(placeholders)
      .filter(([k, v]) => k.includes('MESSAGE'))
      .sort((a, b) => a[0].localeCompare(b[0]));
    
    if (messages.length > 0) {
      converted.START_LABEL = messages[0][1];
    }
    
    for (let i = 1; i < messages.length - 1; i++) {
      converted[`ACTION_${actionIndex}`] = messages[i][1];
      actionIndex++;
    }
    
    if (messages.length > 1) {
      converted.END_LABEL = messages[messages.length - 1][1];
    }
    
    return converted;
  },
  
  // Comparison (no coords) → Comparison-table
  'comparison->comparison-table': (placeholders) => {
    const converted = {};
    
    // Extract options
    const options = Object.entries(placeholders)
      .filter(([k, v]) => k.includes('OPTION') && !k.includes('_'));
    
    if (options.length >= 2) {
      converted.OPTION_1_TITLE = options[0][1];
      converted.OPTION_2_TITLE = options[1][1];
    }
    
    // Extract criteria
    const criteria = Object.entries(placeholders)
      .filter(([k, v]) => k.includes('CRITERION') || k.includes('LABEL'))
      .sort((a, b) => a[0].localeCompare(b[0]));
    
    for (let i = 0; i < Math.min(criteria.length, 4); i++) {
      const criterionIndex = i + 1;
      converted[`OPTION_1_CRITERION_${criterionIndex}`] = criteria[i][1];
      converted[`OPTION_2_CRITERION_${criterionIndex}`] = criteria[i][1];
    }
    
    return converted;
  },
  
  // Gantt (no temporal) → Timeline
  'gantt->timeline': (placeholders) => {
    const converted = {};
    let eventIndex = 1;
    
    const tasks = Object.entries(placeholders)
      .filter(([k, v]) => k.includes('TASK') && !k.includes('_'))
      .sort((a, b) => a[0].localeCompare(b[0]));
    
    for (const [key, value] of tasks) {
      converted[`EVENT_${eventIndex}`] = value;
      converted[`DATE_${eventIndex}`] = `Phase ${eventIndex}`;
      eventIndex++;
    }
    
    return converted;
  }
};

/**
 * Attempt to auto-convert placeholders to suggested template
 */
function convertPlaceholders(fromTemplate, toTemplate, originalPlaceholders) {
  const conversionKey = `${fromTemplate}->${toTemplate}`;
  
  if (TEMPLATE_CONVERSIONS[conversionKey]) {
    return TEMPLATE_CONVERSIONS[conversionKey](originalPlaceholders);
  }
  
  // No conversion available - return original
  return null;
}

/**
 * Iterative validation and correction cycle
 */
async function iterativeCorrection(content, maxIterations = 3) {
  const history = [];
  let iteration = 0;
  let currentContent = JSON.parse(JSON.stringify(content)); // Deep copy
  
  console.log(`\n🔄 Starting iterative correction cycle (max ${maxIterations} iterations)\n`);
  
  while (iteration < maxIterations) {
    iteration++;
    console.log(`\n${'─'.repeat(80)}`);
    console.log(`Iteration ${iteration}/${maxIterations}`);
    console.log(`${'─'.repeat(80)}\n`);
    
    let allPassed = true;
    const corrections = [];
    
    // Validate all diagrams
    for (const [index, diagram] of currentContent.diagrams.entries()) {
      const validation = validateSemantics(diagram.template, diagram.placeholders);
      
      console.log(`📊 Diagram ${index + 1}: ${diagram.template}`);
      
      if (validation.passed && validation.warnings.length === 0) {
        console.log(`   ✅ PASS\n`);
        continue;
      }
      
      allPassed = false;
      
      // Print issues
      if (validation.errors.length > 0) {
        console.log(`   ❌ Errors: ${validation.errors.length}`);
        for (const error of validation.errors) {
          console.log(`      - ${error.message}`);
        }
      }
      
      if (validation.warnings.length > 0) {
        console.log(`   ⚠️  Warnings: ${validation.warnings.length}`);
        for (const warning of validation.warnings) {
          console.log(`      - ${warning.message}`);
        }
      }
      
      // Generate corrections
      const suggestedCorrections = generateCorrections(validation, diagram);
      
      if (suggestedCorrections.length > 0) {
        const best = suggestedCorrections[0];
        console.log(`\n   💡 Auto-correction available:`);
        console.log(`      ${diagram.template} → ${best.suggestedTemplate} (${(best.confidence * 100).toFixed(0)}% confidence)`);
        console.log(`      Reason: ${best.reason}`);
        
        // Attempt conversion
        const convertedPlaceholders = convertPlaceholders(
          diagram.template,
          best.suggestedTemplate,
          diagram.placeholders
        );
        
        if (convertedPlaceholders) {
          console.log(`      ✅ Placeholder conversion available\n`);
          corrections.push({
            index,
            from: diagram.template,
            to: best.suggestedTemplate,
            placeholders: convertedPlaceholders,
            confidence: best.confidence,
            reason: best.reason
          });
        } else {
          console.log(`      ⚠️  Manual placeholder mapping required\n`);
        }
      } else {
        console.log(`\n   ℹ️  No auto-corrections available\n`);
      }
    }
    
    // Apply corrections
    if (corrections.length > 0) {
      console.log(`\n🔧 Applying ${corrections.length} corrections...\n`);
      
      for (const correction of corrections) {
        console.log(`   ${correction.index + 1}. ${correction.from} → ${correction.to}`);
        currentContent.diagrams[correction.index].template = correction.to;
        currentContent.diagrams[correction.index].placeholders = correction.placeholders;
        currentContent.diagrams[correction.index]._correctionHistory = currentContent.diagrams[correction.index]._correctionHistory || [];
        currentContent.diagrams[correction.index]._correctionHistory.push({
          iteration,
          from: correction.from,
          to: correction.to,
          reason: correction.reason,
          confidence: correction.confidence
        });
      }
      
      history.push({
        iteration,
        corrections: corrections.length,
        details: corrections
      });
    } else if (!allPassed) {
      console.log(`\n⚠️  Issues detected but no auto-corrections available. Stopping.\n`);
      break;
    }
    
    // Check if all passed
    if (allPassed) {
      console.log(`\n✅ All diagrams passed validation!\n`);
      break;
    }
  }
  
  // Final summary
  console.log(`\n${'═'.repeat(80)}`);
  console.log(`Final Results`);
  console.log(`${'═'.repeat(80)}\n`);
  
  console.log(`Iterations: ${iteration}/${maxIterations}`);
  console.log(`Total corrections applied: ${history.reduce((sum, h) => sum + h.corrections, 0)}\n`);
  
  if (history.length > 0) {
    console.log(`Correction history:`);
    for (const record of history) {
      console.log(`  Iteration ${record.iteration}: ${record.corrections} corrections`);
      for (const detail of record.details) {
        console.log(`    - Diagram ${detail.index + 1}: ${detail.from} → ${detail.to} (${detail.reason})`);
      }
    }
    console.log();
  }
  
  return {
    iterations: iteration,
    originalContent: content,
    correctedContent: currentContent,
    history
  };
}

/**
 * CLI entry point
 */
if (import.meta.url === `file://${process.argv[1]}`) {
  const { values: args } = parseArgs({
    options: {
      content: { type: "string", short: "c" },
      out: { type: "string", short: "o" },
      maxIterations: { type: "string", default: "3" }
    },
    strict: true
  });
  
  if (!args.content) {
    console.error('Usage: node auto-correct.mjs --content content.json [--out corrected.json] [--maxIterations 3]');
    process.exit(1);
  }
  
  const content = JSON.parse(fs.readFileSync(args.content, 'utf-8'));
  const maxIterations = parseInt(args.maxIterations);
  
  const result = await iterativeCorrection(content, maxIterations);
  
  if (args.out) {
    fs.writeFileSync(args.out, JSON.stringify(result.correctedContent, null, 2));
    console.log(`\n💾 Corrected content saved to: ${args.out}\n`);
    
    // Also save correction report
    const reportPath = args.out.replace('.json', '-report.json');
    fs.writeFileSync(reportPath, JSON.stringify({
      iterations: result.iterations,
      history: result.history,
      summary: {
        totalCorrections: result.history.reduce((sum, h) => sum + h.corrections, 0),
        converged: result.iterations < maxIterations
      }
    }, null, 2));
    console.log(`📊 Correction report saved to: ${reportPath}\n`);
  }
}

export { iterativeCorrection, convertPlaceholders };
```

### scripts/generate.mjs

```
#!/usr/bin/env node
/**
 * Mermaid Diagrams Generator
 * 
 * Renders Mermaid diagrams from pre-generated content JSON files.
 * Designed to work with AI subagent patterns.
 * 
 * Usage:
 *   node generate.mjs --content diagrams/chapter-01/content.json --out diagrams/chapter-01
 */

import fs from "fs";
import path from "path";
import { parseArgs } from "util";
import { fileURLToPath } from "url";
import { execSync } from "child_process";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const TEMPLATES_DIR = path.join(__dirname, "../assets");

// Parse arguments
const { values: args } = parseArgs({
  options: {
    content: { type: "string", short: "c" },
    out: { type: "string", short: "o", default: "./diagrams" },
  },
  strict: true,
});

if (!args.content) {
  console.error("Error: --content required.");
  console.error("Usage: node generate.mjs --content content.json --out output-dir");
  process.exit(1);
}

const outDir = args.out;

// Ensure output directory exists
fs.mkdirSync(outDir, { recursive: true });

// Load content JSON
let content;
try {
  content = JSON.parse(fs.readFileSync(args.content, "utf-8"));
} catch (error) {
  console.error(`❌ Failed to load content file: ${error.message}`);
  process.exit(1);
}

console.log(`\n📖 Rendering diagrams from: ${args.content}`);
console.log(`📊 Found ${content.diagrams.length} diagrams to render\n`);

/**
 * Validate content before rendering
 */
function validateContent(templateContent, template, placeholders) {
  const warnings = [];
  
  // Check 1: Unresolved placeholders
  const unresolvedMatches = templateContent.match(/\{\{[A-Z_0-9]+\}\}/g);
  if (unresolvedMatches) {
    warnings.push(`⚠️  Unresolved placeholders: ${unresolvedMatches.join(", ")}`);
  }
  
  // Check 2: Text length (readability)
  const maxLengths = {
    'architecture': 50,
    'flowchart': 40,
    'sequence': 30,
    'concept-map': 35,
    'radial-concept': 40,
    'timeline': 25,
    'comparison': 35,
    'comparison-table': 40,
    'gantt': 40,
    'mindmap': 30,
    'class-diagram': 35,
    'state-diagram': 30
  };
  
  const maxLength = maxLengths[template] || 50;
  for (const [key, value] of Object.entries(placeholders)) {
    if (typeof value === 'string' && value.length > maxLength) {
      warnings.push(`⚠️  ${key}: "${value}" (${value.length} chars, recommend <${maxLength})`);
    }
  }
  
  // Check 3: Special characters that might break Mermaid
  const problematicChars = /[<>{}[\]]/;
  for (const [key, value] of Object.entries(placeholders)) {
    if (typeof value === 'string' && problematicChars.test(value)) {
      warnings.push(`⚠️  ${key}: contains special characters (<>{}[]) that may break rendering`);
    }
  }
  
  return warnings;
}

/**
 * Render a single diagram from content
 */
async function renderDiagramFromContent(diagramData, index) {
  const { template, placeholders } = diagramData;
  const templatePath = path.join(TEMPLATES_DIR, `${template}.mmd`);
  
  if (!fs.existsSync(templatePath)) {
    console.error(`   ❌ Template not found: ${template}`);
    return null;
  }
  
  let templateContent = fs.readFileSync(templatePath, "utf-8");
  
  // Fill template with placeholders
  for (const [key, value] of Object.entries(placeholders)) {
    templateContent = templateContent.replaceAll(`{{${key}}}`, value);
  }
  
  // Validate before saving
  const warnings = validateContent(templateContent, template, placeholders);
  if (warnings.length > 0) {
    console.log(`\n⚠️  Validation warnings for ${template}:`);
    warnings.forEach(w => console.log(`   ${w}`));
    console.log();
  }
  
  // Save .mmd file
  const mmdPath = path.join(outDir, `diagram-${String(index + 1).padStart(2, "0")}-${template}.mmd`);
  fs.writeFileSync(mmdPath, templateContent);
  console.log(`   💾 Saved: ${path.basename(mmdPath)}`);
  
  return { template, mmdPath, index };
}

/**
 * Step 3: Validate and render diagrams
 */
async function renderDiagram({ mmdPath, templateName, index }) {
  const svgPath = mmdPath.replace(".mmd", ".svg");
  const pngPath = mmdPath.replace(".mmd", ".png");
  
  try {
    // Validate syntax by attempting to render
    execSync(`mmdc -i ${mmdPath} -o ${svgPath} -t default -b transparent`, {
      stdio: "ignore",
    });
    
    // Also render PNG for compatibility
    execSync(`mmdc -i ${mmdPath} -o ${pngPath} -t default -b transparent -w 1200`, {
      stdio: "ignore",
    });
    
    console.log(`   ✅ Rendered: ${svgPath} + ${pngPath}`);
    return true;
  } catch (error) {
    console.error(`   ❌ Rendering failed for ${templateName}:`, error.message);
    return false;
  }
}

/**
 * Main execution
 */
async function main() {
  try {
    // Check if mmdc is installed
    try {
      execSync("which mmdc", { stdio: "ignore" });
    } catch {
      console.error("❌ Error: mermaid-cli (mmdc) not found.");
      console.error("   Install with: npm install -g @mermaid-js/mermaid-cli");
      process.exit(1);
    }
    
    // Render all diagrams from content
    const results = [];
    for (let i = 0; i < content.diagrams.length; i++) {
      const result = await renderDiagramFromContent(content.diagrams[i], i);
      if (result) results.push(result);
    }
    
    if (results.length === 0) {
      console.error("\n❌ No diagrams rendered successfully.");
      process.exit(1);
    }
    
    console.log(`\n🎨 Rendering to SVG/PNG...\n`);
    
    // Render to SVG/PNG
    let successCount = 0;
    for (const result of results) {
      const success = await renderDiagram(result);
      if (success) successCount++;
    }
    
    console.log(`\n✅ Successfully rendered ${successCount}/${results.length} diagrams in ${outDir}\n`);
    
    // Save summary
    const summary = {
      source: args.content,
      generated: new Date().toISOString(),
      diagrams: results.map((r, i) => ({
        index: i + 1,
        template: r.template,
        files: {
          source: path.basename(r.mmdPath),
          svg: path.basename(r.mmdPath).replace(".mmd", ".svg"),
          png: path.basename(r.mmdPath).replace(".mmd", ".png"),
        },
      })),
    };
    
    fs.writeFileSync(
      path.join(outDir, "summary.json"),
      JSON.stringify(summary, null, 2)
    );
    
  } catch (error) {
    console.error("\n❌ Fatal error:", error.message);
    process.exit(1);
  }
}

main();
```

### scripts/install-deps.sh

```shell
#!/bin/bash
###############################################################################
# Mermaid Diagrams - Dependency Installer
#
# Installs and validates the mermaid-cli dependency required for diagram
# rendering. This script checks for existing installation, installs if needed,
# verifies version compatibility, and provides troubleshooting guidance.
#
# Usage:
#   ./scripts/install-deps.sh
#
# Requirements:
#   - Node.js >= 18.0.0
#   - npm (included with Node.js)
#   - Sufficient disk space (~200MB for dependencies)
###############################################################################

set -e  # Exit on error

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Minimum required version
MIN_MMDC_VERSION=11

###############################################################################
# Helper Functions
###############################################################################

print_info() {
  echo -e "${BLUE}ℹ${NC} $1"
}

print_success() {
  echo -e "${GREEN}✅${NC} $1"
}

print_warning() {
  echo -e "${YELLOW}⚠${NC} $1"
}

print_error() {
  echo -e "${RED}❌${NC} $1"
}

###############################################################################
# Pre-flight Checks
###############################################################################

print_info "Checking system requirements..."

# Check Node.js
if ! command -v node &> /dev/null; then
  print_error "Node.js not found"
  echo ""
  echo "Please install Node.js >= 18.0.0:"
  echo "  - macOS: brew install node"
  echo "  - Ubuntu/Debian: sudo apt install nodejs npm"
  echo "  - Other: https://nodejs.org/"
  exit 1
fi

NODE_VERSION=$(node --version | cut -d'v' -f2 | cut -d'.' -f1)
if [ "$NODE_VERSION" -lt 18 ]; then
  print_error "Node.js version too old: $(node --version)"
  echo "  Required: >= v18.0.0"
  echo "  Upgrade: brew upgrade node (macOS) or download from nodejs.org"
  exit 1
fi

print_success "Node.js $(node --version) found"

# Check npm
if ! command -v npm &> /dev/null; then
  print_error "npm not found (should be included with Node.js)"
  exit 1
fi

print_success "npm $(npm --version) found"

# Check disk space
AVAILABLE_MB=$(df -m . | tail -1 | awk '{print $4}')
if [ "$AVAILABLE_MB" -lt 500 ]; then
  print_warning "Low disk space: ${AVAILABLE_MB}MB available"
  echo "  Recommended: 500MB+ free for dependencies"
fi

###############################################################################
# Check Existing Installation
###############################################################################

print_info "Checking for existing mermaid-cli installation..."

if command -v mmdc &> /dev/null; then
  MMDC_VERSION=$(mmdc --version 2>/dev/null | head -1 || echo "unknown")
  MMDC_MAJOR=$(echo "$MMDC_VERSION" | cut -d'.' -f1)
  
  print_success "mmdc found: version $MMDC_VERSION"
  
  # Validate version
  if [ "$MMDC_MAJOR" -ge "$MIN_MMDC_VERSION" ]; then
    print_success "Version check passed (>= $MIN_MMDC_VERSION.0.0)"
    echo ""
    print_info "Installation complete. mermaid-cli is ready to use."
    echo ""
    echo "Test rendering:"
    echo "  cd \$SKILL_DIR"
    echo "  mmdc -i assets/architecture.mmd -o test-output.svg"
    exit 0
  else
    print_warning "Version $MMDC_VERSION is too old (need >= $MIN_MMDC_VERSION.0.0)"
    print_info "Upgrading to latest version..."
    npm install -g @mermaid-js/mermaid-cli@latest
    
    # Re-check version
    NEW_VERSION=$(mmdc --version 2>/dev/null | head -1 || echo "unknown")
    print_success "Upgraded to version $NEW_VERSION"
    exit 0
  fi
else
  print_info "mmdc not found. Installing..."
fi

###############################################################################
# Install mermaid-cli
###############################################################################

print_info "Installing @mermaid-js/mermaid-cli globally..."
echo ""

if npm install -g @mermaid-js/mermaid-cli; then
  echo ""
  print_success "Installation successful"
else
  echo ""
  print_error "Installation failed"
  echo ""
  echo "Troubleshooting:"
  echo "  1. Check npm permissions:"
  echo "     npm config get prefix"
  echo "     (Should be a writable directory)"
  echo ""
  echo "  2. Try with sudo (not recommended):"
  echo "     sudo npm install -g @mermaid-js/mermaid-cli"
  echo ""
  echo "  3. Fix npm permissions (recommended):"
  echo "     mkdir -p ~/.npm-global"
  echo "     npm config set prefix ~/.npm-global"
  echo "     echo 'export PATH=~/.npm-global/bin:\$PATH' >> ~/.bashrc"
  echo "     source ~/.bashrc"
  echo "     npm install -g @mermaid-js/mermaid-cli"
  echo ""
  exit 1
fi

###############################################################################
# Verify Installation
###############################################################################

print_info "Verifying installation..."

if ! command -v mmdc &> /dev/null; then
  print_error "mmdc not found after installation"
  echo ""
  echo "Possible causes:"
  echo "  - npm global bin directory not in PATH"
  echo "  - Installation completed but shell needs refresh"
  echo ""
  echo "Try:"
  echo "  1. Restart your terminal"
  echo "  2. Check PATH: echo \$PATH | grep npm"
  echo "  3. Find mmdc: npm list -g @mermaid-js/mermaid-cli"
  exit 1
fi

INSTALLED_VERSION=$(mmdc --version 2>/dev/null | head -1 || echo "unknown")
print_success "mmdc installed: version $INSTALLED_VERSION"

# Validate version
INSTALLED_MAJOR=$(echo "$INSTALLED_VERSION" | cut -d'.' -f1)
if [ "$INSTALLED_MAJOR" -ge "$MIN_MMDC_VERSION" ]; then
  print_success "Version check passed (>= $MIN_MMDC_VERSION.0.0)"
else
  print_error "Version $INSTALLED_VERSION is too old (need >= $MIN_MMDC_VERSION.0.0)"
  echo "  Try: npm install -g @mermaid-js/mermaid-cli@latest"
  exit 1
fi

###############################################################################
# Success
###############################################################################

echo ""
print_success "✨ All dependencies installed and verified ✨"
echo ""
echo "Next steps:"
echo "  1. Test rendering:"
echo "     cd \$SKILL_DIR"
echo "     mmdc -i assets/architecture.mmd -o test-output.svg"
echo ""
echo "  2. Generate diagrams:"
echo "     node scripts/generate.mjs --content content.json --out output-dir"
echo ""
echo "  3. Validate output:"
echo "     node scripts/validate.mjs --dir output-dir"
echo ""
```

### scripts/run-semantic-tests.mjs

```
#!/usr/bin/env node
/**
 * Semantic Validation Test Runner
 * 
 * Runs comprehensive test suite for semantic validation rules.
 * Tests both positive cases (should pass) and negative cases (should fail with specific suggestions).
 */

import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";
import { validateSemantics, generateCorrections } from "./semantic-validate.mjs";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const TESTS_FILE = path.join(__dirname, "../tests/semantic-validation-tests.json");

/**
 * Run all tests
 */
function runTests() {
  const testData = JSON.parse(fs.readFileSync(TESTS_FILE, 'utf-8'));
  
  console.log(`\n🧪 Running ${testData.testSuite} Test Suite\n`);
  console.log(`   Version: ${testData.version}`);
  console.log(`   Tests: ${testData.tests.length}\n`);
  console.log(`${'='.repeat(80)}\n`);
  
  let passed = 0;
  let failed = 0;
  const failures = [];
  
  for (const [index, test] of testData.tests.entries()) {
    const testNum = index + 1;
    const result = runTest(test, testNum);
    
    if (result.passed) {
      passed++;
      console.log(`✅ Test ${testNum}: ${test.name}`);
    } else {
      failed++;
      console.log(`❌ Test ${testNum}: ${test.name}`);
      failures.push({ testNum, test, result });
    }
  }
  
  console.log(`\n${'='.repeat(80)}\n`);
  console.log(`📊 Results: ${passed}/${testData.tests.length} passed\n`);
  
  if (failures.length > 0) {
    console.log(`❌ Failed Tests:\n`);
    for (const failure of failures) {
      console.log(`   Test ${failure.testNum}: ${failure.test.name}`);
      console.log(`   Expected: ${JSON.stringify(failure.test.expected)}`);
      console.log(`   Got: ${JSON.stringify(failure.result.actual)}`);
      console.log();
    }
  }
  
  return failed === 0;
}

/**
 * Run single test
 */
function runTest(test, testNum) {
  const validation = validateSemantics(test.template, test.placeholders);
  
  const actual = {
    pass: validation.passed && validation.warnings.length === 0,
    errors: validation.errors.length,
    warnings: validation.warnings.length
  };
  
  if (test.expected.suggestedTemplates) {
    const corrections = generateCorrections(validation, { placeholders: test.placeholders });
    actual.suggestedTemplates = corrections.map(c => c.suggestedTemplate);
  }
  
  // Check if actual matches expected
  let passed = true;
  
  if (test.expected.pass !== undefined && actual.pass !== test.expected.pass) {
    passed = false;
  }
  
  if (test.expected.errors !== undefined && actual.errors !== test.expected.errors) {
    passed = false;
  }
  
  if (test.expected.warnings !== undefined && actual.warnings !== test.expected.warnings) {
    passed = false;
  }
  
  if (test.expected.suggestedTemplates) {
    const suggestedMatch = test.expected.suggestedTemplates.some(expected =>
      actual.suggestedTemplates?.includes(expected)
    );
    if (!suggestedMatch) {
      passed = false;
    }
  }
  
  return { passed, actual };
}

/**
 * Run tests
 */
if (import.meta.url === `file://${process.argv[1]}`) {
  const allPassed = runTests();
  process.exit(allPassed ? 0 : 1);
}

export { runTests };
```

### scripts/semantic-validate.mjs

```
#!/usr/bin/env node
/**
 * Semantic Validation Framework
 * 
 * Validates logical consistency between template choice and content structure.
 */

/**
 * Semantic validation rules
 */
const VALIDATION_RULES = {
  flowchart_requires_decisions: {
    template: 'flowchart',
    check: (placeholders) => {
      const hasDecisions = Object.keys(placeholders).some(k => 
        k.includes('DECISION') || k.includes('CHOICE')
      );
      return {
        pass: hasDecisions,
        level: 'WARNING',
        message: hasDecisions ? null : 'Flowchart without DECISION placeholders suggests sequential flow. Consider state-diagram or timeline.',
        suggestion: hasDecisions ? null : {
          templates: ['state-diagram', 'timeline'],
          reason: 'Sequential progression without branching logic'
        }
      };
    }
  },
  
  timeline_requires_events: {
    template: 'timeline',
    check: (placeholders) => {
      const events = Object.keys(placeholders).filter(k => k.startsWith('EVENT'));
      const dates = Object.keys(placeholders).filter(k => k.startsWith('DATE'));
      const match = events.length === dates.length && events.length > 0;
      return {
        pass: match,
        level: 'ERROR',
        message: match ? null : `Timeline has ${events.length} events but ${dates.length} dates.`,
        suggestion: null
      };
    }
  },
  
  architecture_requires_components: {
    template: 'architecture',
    check: (placeholders) => {
      const hasComponents = Object.keys(placeholders).some(k =>
        k.includes('COMPONENT') || k.includes('SYSTEM') || k.includes('EXTERNAL')
      );
      return {
        pass: hasComponents,
        level: 'WARNING',
        message: hasComponents ? null : 'Architecture without COMPONENT/SYSTEM placeholders.',
        suggestion: hasComponents ? null : {
          templates: ['flowchart', 'sequence'],
          reason: 'Process flow, not component structure'
        }
      };
    }
  },
  
  sequence_requires_actors: {
    template: 'sequence',
    check: (placeholders) => {
      const actors = Object.keys(placeholders).filter(k => k.startsWith('ACTOR'));
      const messages = Object.keys(placeholders).filter(k => k.startsWith('MESSAGE'));
      const hasInteractions = actors.length >= 2 && messages.length > 0;
      return {
        pass: hasInteractions,
        level: 'WARNING',
        message: hasInteractions ? null : `Sequence needs multiple actors and messages.`,
        suggestion: hasInteractions ? null : {
          templates: ['flowchart', 'state-diagram'],
          reason: 'Single-actor process flow'
        }
      };
    }
  },
  
  state_diagram_requires_states: {
    template: 'state-diagram',
    check: (placeholders) => {
      const states = Object.keys(placeholders).filter(k => k.startsWith('STATE'));
      const transitions = Object.keys(placeholders).filter(k => k.includes('TRANSITION'));
      const hasProgression = states.length >= 3 && transitions.length >= 2;
      return {
        pass: hasProgression,
        level: 'WARNING',
        message: hasProgression ? null : `State diagram needs multiple states and transitions.`,
        suggestion: hasProgression ? null : {
          templates: ['flowchart'],
          reason: 'Simple decision flow'
        }
      };
    }
  },
  
  comparison_table_vs_quadrant: {
    template: 'comparison',
    check: (placeholders) => {
      const hasCoordinates = Object.keys(placeholders).some(k => k.includes('X_') || k.includes('Y_'));
      return {
        pass: hasCoordinates,
        level: 'ERROR',
        message: hasCoordinates ? null : 'Comparison (quadrant) requires X/Y coordinates. Use comparison-table for side-by-side.',
        suggestion: hasCoordinates ? null : {
          templates: ['comparison-table'],
          reason: 'Feature comparison without 2D positioning'
        }
      };
    }
  },
  
  gantt_requires_temporal: {
    template: 'gantt',
    check: (placeholders) => {
      const tasks = Object.keys(placeholders).filter(k => k.includes('TASK'));
      const starts = Object.keys(placeholders).filter(k => k.includes('START'));
      const durations = Object.keys(placeholders).filter(k => k.includes('DURATION'));
      const hasTemporal = tasks.length > 0 && starts.length > 0 && durations.length > 0;
      return {
        pass: hasTemporal,
        level: 'ERROR',
        message: hasTemporal ? null : 'Gantt requires tasks with start dates and durations.',
        suggestion: hasTemporal ? null : {
          templates: ['timeline', 'state-diagram'],
          reason: 'Sequential progression without time constraints'
        }
      };
    }
  },
  
  class_diagram_requires_oop: {
    template: 'class-diagram',
    check: (placeholders) => {
      const classes = Object.keys(placeholders).filter(k => k.includes('CLASS'));
      const attrs = Object.keys(placeholders).filter(k => k.includes('ATTR'));
      const methods = Object.keys(placeholders).filter(k => k.includes('METHOD'));
      const hasOOP = classes.length >= 2 && (attrs.length > 0 || methods.length > 0);
      return {
        pass: hasOOP,
        level: 'WARNING',
        message: hasOOP ? null : 'Class diagram needs multiple classes with attributes/methods.',
        suggestion: hasOOP ? null : {
          templates: ['architecture', 'flowchart'],
          reason: 'Component structure or process flow, not object model'
        }
      };
    }
  }
};

export function validateSemantics(template, placeholders) {
  const results = {
    template,
    passed: true,
    errors: [],
    warnings: [],
    suggestions: []
  };
  
  const rules = Object.entries(VALIDATION_RULES).filter(([_, rule]) => rule.template === template);
  
  for (const [ruleName, rule] of rules) {
    const result = rule.check(placeholders);
    
    if (!result.pass) {
      if (result.level === 'ERROR') {
        results.errors.push({ rule: ruleName, message: result.message, suggestion: result.suggestion });
        results.passed = false;
      } else if (result.level === 'WARNING') {
        results.warnings.push({ rule: ruleName, message: result.message, suggestion: result.suggestion });
      }
    }
    
    if (result.suggestion) {
      results.suggestions.push({ rule: ruleName, ...result.suggestion });
    }
  }
  
  return results;
}

export function generateCorrections(validationResults, originalContent) {
  const corrections = [];
  
  for (const suggestion of validationResults.suggestions) {
    for (const suggestedTemplate of suggestion.templates) {
      corrections.push({
        suggestedTemplate,
        reason: suggestion.reason,
        confidence: 0.8,
        originalTemplate: validationResults.template
      });
    }
  }
  
  return corrections.sort((a, b) => b.confidence - a.confidence);
}
```

### scripts/validate.mjs

```
#!/usr/bin/env node
/**
 * Mermaid Diagram Validator
 * 
 * Validates generated Mermaid diagrams for:
 * - Syntax correctness
 * - Rendering without errors
 * - Consistent theming
 * - File completeness
 */

import fs from "fs";
import path from "path";
import { parseArgs } from "util";
import { execSync } from "child_process";

const { values: args } = parseArgs({
  options: {
    dir: { type: "string", short: "d" },
  },
  strict: true,
});

if (!args.dir) {
  console.error("Error: --dir required.");
  console.error("Usage: node validate.mjs --dir diagrams/chapter-01");
  process.exit(1);
}

const diagramDir = args.dir;

if (!fs.existsSync(diagramDir)) {
  console.error(`Error: Directory not found: ${diagramDir}`);
  process.exit(1);
}

console.log(`\n🔍 Validating diagrams in: ${diagramDir}\n`);

const mmdFiles = fs.readdirSync(diagramDir).filter(f => f.endsWith(".mmd"));

if (mmdFiles.length === 0) {
  console.error("❌ No .mmd files found in directory.");
  process.exit(1);
}

let passCount = 0;
let failCount = 0;

for (const mmdFile of mmdFiles) {
  const mmdPath = path.join(diagramDir, mmdFile);
  const svgPath = mmdPath.replace(".mmd", ".svg");
  const pngPath = mmdPath.replace(".mmd", ".png");
  
  console.log(`📄 ${mmdFile}`);
  
  const checks = [];
  
  // Check 1: File exists and is readable
  try {
    const content = fs.readFileSync(mmdPath, "utf-8");
    checks.push({ name: "File readable", pass: true });
    
    // Check 2: Contains theme config
    const hasTheme = content.includes("%%{init:");
    checks.push({ name: "Theme configured", pass: hasTheme });
    
    // Check 3: No unresolved placeholders
    const hasPlaceholders = /\{\{[A-Z_0-9]+\}\}/.test(content);
    checks.push({ name: "No placeholders", pass: !hasPlaceholders });
    
  } catch (error) {
    checks.push({ name: "File readable", pass: false, error: error.message });
  }
  
  // Check 4: SVG rendered
  checks.push({ name: "SVG rendered", pass: fs.existsSync(svgPath) });
  
  // Check 5: PNG rendered
  checks.push({ name: "PNG rendered", pass: fs.existsSync(pngPath) });
  
  // Check 6: Can re-render without errors
  try {
    const testSvg = mmdPath.replace(".mmd", "-test.svg");
    execSync(`mmdc -i ${mmdPath} -o ${testSvg} -t default -b transparent`, {
      stdio: "ignore",
    });
    fs.unlinkSync(testSvg);
    checks.push({ name: "Syntax valid", pass: true });
  } catch (error) {
    checks.push({ name: "Syntax valid", pass: false, error: error.message });
  }
  
  // Print results
  const allPass = checks.every(c => c.pass);
  for (const check of checks) {
    const icon = check.pass ? "✅" : "❌";
    const msg = check.error ? ` (${check.error})` : "";
    console.log(`   ${icon} ${check.name}${msg}`);
  }
  
  if (allPass) {
    passCount++;
    console.log(`   ✅ PASS\n`);
  } else {
    failCount++;
    console.log(`   ❌ FAIL\n`);
  }
}

console.log(`\n📊 Validation Results:`);
console.log(`   ✅ Passed: ${passCount}/${mmdFiles.length}`);
console.log(`   ❌ Failed: ${failCount}/${mmdFiles.length}\n`);

if (failCount > 0) {
  process.exit(1);
}
```

### tests/all-templates-content.json

```json
{
  "chapter": "all-templates-test",
  "diagrams": [
    {
      "template": "architecture",
      "placeholders": {
        "SYSTEM_NAME": "Test System",
        "COMPONENT_1_LABEL": "Frontend",
        "COMPONENT_2_LABEL": "Backend",
        "COMPONENT_3_LABEL": "Database",
        "EXTERNAL_1_LABEL": "User",
        "EXTERNAL_2_LABEL": "API Client",
        "FLOW_1": "Request",
        "FLOW_2": "Process",
        "FLOW_3": "Query",
        "FLOW_4": "Response"
      }
    },
    {
      "template": "flowchart",
      "placeholders": {
        "START_LABEL": "Begin Process",
        "DECISION_1": "Is valid?",
        "CHOICE_1_YES": "Yes",
        "CHOICE_1_NO": "No",
        "ACTION_1": "Process data",
        "ACTION_2": "Log error",
        "DECISION_2": "Need retry?",
        "CHOICE_2_YES": "Yes",
        "CHOICE_2_NO": "No",
        "ACTION_3": "Retry operation",
        "ACTION_4": "Return result",
        "END_LABEL": "Done"
      }
    },
    {
      "template": "sequence",
      "placeholders": {
        "ACTOR_1": "Client",
        "ACTOR_1_LABEL": "Web Client",
        "ACTOR_2": "Server",
        "ACTOR_2_LABEL": "API Server",
        "ACTOR_3": "DB",
        "ACTOR_3_LABEL": "Database",
        "MESSAGE_1": "POST /login",
        "NOTE_1": "Validates credentials",
        "MESSAGE_2": "SELECT user",
        "RESPONSE_1": "User record",
        "RESPONSE_2": "JWT token",
        "OPTIONAL_CONDITION": "Token expired",
        "MESSAGE_3": "Refresh token",
        "RESPONSE_3": "New JWT"
      }
    },
    {
      "template": "concept-map",
      "placeholders": {
        "CENTRAL_CONCEPT": "Software Design",
        "BRANCH_1": "Patterns",
        "BRANCH_1_SUB_1": "Singleton",
        "BRANCH_1_SUB_2": "Factory",
        "BRANCH_1_SUB_3": "Observer",
        "BRANCH_2": "Principles",
        "BRANCH_2_SUB_1": "SOLID",
        "BRANCH_2_SUB_2": "DRY",
        "BRANCH_3": "Architecture",
        "BRANCH_3_SUB_1": "Microservices",
        "BRANCH_3_SUB_2": "Monolith",
        "BRANCH_3_SUB_3": "Serverless",
        "BRANCH_4": "Testing",
        "BRANCH_4_SUB_1": "Unit tests",
        "BRANCH_4_SUB_2": "Integration tests"
      }
    },
    {
      "template": "radial-concept",
      "placeholders": {
        "CENTRAL_CONCEPT": "DevOps",
        "LEVEL_1_LABEL": "Build",
        "LEVEL_1_NODE_1": "Compile",
        "LEVEL_1_NODE_2": "Lint",
        "LEVEL_1_NODE_3": "Bundle",
        "LEVEL_2_LABEL": "Test",
        "LEVEL_2_NODE_1": "Unit",
        "LEVEL_2_NODE_2": "Integration",
        "LEVEL_3_LABEL": "Deploy",
        "LEVEL_3_NODE_1": "Staging",
        "LEVEL_3_NODE_2": "Production",
        "LEVEL_3_NODE_3": "Rollback",
        "LEVEL_4_LABEL": "Monitor",
        "LEVEL_4_NODE_1": "Logs",
        "LEVEL_4_NODE_2": "Metrics"
      }
    },
    {
      "template": "timeline",
      "placeholders": {
        "TIMELINE_TITLE": "Project Roadmap",
        "PHASE_1": "Phase 1 Planning",
        "EVENT_1_1": "Requirements",
        "EVENT_1_1_DESC": "Gather specs",
        "EVENT_1_2": "Design",
        "EVENT_1_2_DESC": "Architecture review",
        "PHASE_2": "Phase 2 Development",
        "EVENT_2_1": "Backend",
        "EVENT_2_1_DESC": "API implementation",
        "EVENT_2_2": "Frontend",
        "EVENT_2_2_DESC": "UI components",
        "PHASE_3": "Phase 3 Launch",
        "EVENT_3_1": "Testing",
        "EVENT_3_1_DESC": "QA validation",
        "EVENT_3_2": "Release",
        "EVENT_3_2_DESC": "Production deploy"
      }
    },
    {
      "template": "comparison",
      "placeholders": {
        "COMPARISON_TITLE": "Framework Comparison",
        "X_AXIS_LOW": "Simple",
        "X_AXIS_HIGH": "Complex",
        "Y_AXIS_LOW": "Slow",
        "Y_AXIS_HIGH": "Fast",
        "QUADRANT_1_LABEL": "Ideal",
        "QUADRANT_2_LABEL": "Powerful",
        "QUADRANT_3_LABEL": "Legacy",
        "QUADRANT_4_LABEL": "Lightweight",
        "ITEM_1": "React",
        "X_1": "0.6",
        "Y_1": "0.8",
        "ITEM_2": "Vue",
        "X_2": "0.4",
        "Y_2": "0.7",
        "ITEM_3": "Angular",
        "X_3": "0.8",
        "Y_3": "0.6",
        "ITEM_4": "Svelte",
        "X_4": "0.3",
        "Y_4": "0.9",
        "ITEM_5": "jQuery",
        "X_5": "0.2",
        "Y_5": "0.3"
      }
    },
    {
      "template": "comparison-table",
      "placeholders": {
        "OPTION_1_TITLE": "REST API",
        "OPTION_1_CRITERION_1": "Simple HTTP verbs",
        "OPTION_1_CRITERION_2": "Stateless",
        "OPTION_1_CRITERION_3": "Widely supported",
        "OPTION_1_CRITERION_4": "Over-fetching risk",
        "OPTION_2_TITLE": "GraphQL",
        "OPTION_2_CRITERION_1": "Flexible queries",
        "OPTION_2_CRITERION_2": "Single endpoint",
        "OPTION_2_CRITERION_3": "Typed schema",
        "OPTION_2_CRITERION_4": "Higher complexity"
      }
    },
    {
      "template": "gantt",
      "placeholders": {
        "CHART_TITLE": "Sprint Planning",
        "SECTION_1_TITLE": "Backend",
        "TASK_1_1": "API Design",
        "TASK_1_1_ID": "api1",
        "TASK_1_1_START": "2025-01-01",
        "TASK_1_1_DURATION": "7d",
        "TASK_1_2": "Database Schema",
        "TASK_1_2_ID": "db1",
        "TASK_1_2_START": "2025-01-03",
        "TASK_1_2_DURATION": "5d",
        "TASK_1_3": "Auth Service",
        "TASK_1_3_ID": "auth1",
        "TASK_1_3_START": "2025-01-08",
        "TASK_1_3_DURATION": "4d",
        "SECTION_2_TITLE": "Frontend",
        "TASK_2_1": "Component Library",
        "TASK_2_1_ID": "fe1",
        "TASK_2_1_START": "2025-01-05",
        "TASK_2_1_DURATION": "6d",
        "TASK_2_2": "Page Layouts",
        "TASK_2_2_ID": "fe2",
        "TASK_2_2_START": "2025-01-11",
        "TASK_2_2_DURATION": "5d",
        "SECTION_3_TITLE": "Testing",
        "TASK_3_1": "Unit Tests",
        "TASK_3_1_ID": "test1",
        "TASK_3_1_START": "2025-01-10",
        "TASK_3_1_DURATION": "5d",
        "TASK_3_2": "Integration Tests",
        "TASK_3_2_ID": "test2",
        "TASK_3_2_START": "2025-01-15",
        "TASK_3_2_DURATION": "3d"
      }
    },
    {
      "template": "mindmap",
      "placeholders": {
        "ROOT_CONCEPT": "Machine Learning",
        "BRANCH_1": "Supervised",
        "BRANCH_1_CHILD_1": "Classification",
        "BRANCH_1_CHILD_2": "Regression",
        "BRANCH_1_CHILD_3": "Neural Networks",
        "BRANCH_2": "Unsupervised",
        "BRANCH_2_CHILD_1": "Clustering",
        "BRANCH_2_CHILD_2": "Dimensionality",
        "BRANCH_3": "Reinforcement",
        "BRANCH_3_CHILD_1": "Q-Learning",
        "BRANCH_3_CHILD_2": "Policy Gradient",
        "BRANCH_3_CHILD_3": "Actor-Critic",
        "BRANCH_4": "Tools",
        "BRANCH_4_CHILD_1": "TensorFlow",
        "BRANCH_4_CHILD_2": "PyTorch"
      }
    },
    {
      "template": "class-diagram",
      "placeholders": {
        "CLASS_1_NAME": "Animal",
        "CLASS_1_ATTR_1": "+String name",
        "CLASS_1_ATTR_2": "+int age",
        "CLASS_1_ATTR_3": "#String species",
        "CLASS_1_METHOD_1": "+speak() String",
        "CLASS_1_METHOD_2": "+move() void",
        "CLASS_2_NAME": "Dog",
        "CLASS_2_ATTR_1": "+String breed",
        "CLASS_2_ATTR_2": "+bool trained",
        "CLASS_2_METHOD_1": "+fetch() void",
        "CLASS_3_NAME": "Cat",
        "CLASS_3_ATTR_1": "+bool indoor",
        "CLASS_3_ATTR_2": "+int lives",
        "CLASS_3_ATTR_3": "-String mood",
        "CLASS_3_METHOD_1": "+purr() void",
        "CLASS_3_METHOD_2": "+scratch() void",
        "CLASS_3_METHOD_3": "+sleep() void",
        "REL_1_TYPE": "<|--",
        "REL_1_LABEL": "inherits",
        "REL_2_TYPE": "<|--",
        "REL_2_LABEL": "inherits",
        "REL_3_TYPE": "-->",
        "REL_3_LABEL": "chases"
      }
    },
    {
      "template": "state-diagram",
      "placeholders": {
        "STATE_1": "Idle",
        "STATE_2": "Planning",
        "STATE_3": "InProgress",
        "STATE_4": "Review",
        "STATE_5": "Testing",
        "STATE_6": "Staging",
        "STATE_7": "Deploying",
        "STATE_8": "Live",
        "TRANSITION_1_LABEL": "Start project",
        "TRANSITION_2_LABEL": "Begin work",
        "TRANSITION_3_LABEL": "Submit for review",
        "TRANSITION_4_LABEL": "Run tests",
        "TRANSITION_5_LABEL": "Deploy to staging",
        "TRANSITION_6_LABEL": "Promote to prod",
        "TRANSITION_7_LABEL": "Go live",
        "STATE_1_NOTE": "Awaiting assignment",
        "STATE_4_NOTE": "Code review phase",
        "STATE_7_NOTE": "Production deployment"
      }
    }
  ]
}
```

### tests/semantic-validation-tests.json

```json
{
  "testSuite": "Semantic Validation",
  "version": "1.0.0",
  "tests": [
    {
      "name": "Flowchart with decisions - PASS",
      "template": "flowchart",
      "placeholders": {
        "START_LABEL": "Begin",
        "DECISION_1": "Is valid?",
        "CHOICE_1_YES": "Yes",
        "CHOICE_1_NO": "No",
        "ACTION_1": "Process",
        "ACTION_2": "Reject",
        "END_LABEL": "End"
      },
      "expected": {
        "pass": true,
        "errors": 0,
        "warnings": 0
      }
    },
    {
      "name": "Flowchart without decisions - FAIL (should be state-diagram)",
      "template": "flowchart",
      "placeholders": {
        "START_LABEL": "INITIALIZING",
        "ACTION_1": "PLANNING",
        "ACTION_2": "RESEARCH",
        "ACTION_3": "WRITING",
        "ACTION_4": "REVIEWING",
        "END_LABEL": "COMPLETE"
      },
      "expected": {
        "pass": false,
        "errors": 0,
        "warnings": 1,
        "suggestedTemplates": ["state-diagram", "timeline"]
      }
    },
    {
      "name": "Timeline with matching events/dates - PASS",
      "template": "timeline",
      "placeholders": {
        "EVENT_1": "Project start",
        "DATE_1": "2026-01-01",
        "EVENT_2": "Alpha release",
        "DATE_2": "2026-02-01",
        "EVENT_3": "Beta release",
        "DATE_3": "2026-03-01"
      },
      "expected": {
        "pass": true,
        "errors": 0,
        "warnings": 0
      }
    },
    {
      "name": "Timeline with mismatched events/dates - FAIL",
      "template": "timeline",
      "placeholders": {
        "EVENT_1": "Project start",
        "DATE_1": "2026-01-01",
        "EVENT_2": "Alpha release",
        "EVENT_3": "Beta release",
        "DATE_3": "2026-03-01"
      },
      "expected": {
        "pass": false,
        "errors": 1,
        "warnings": 0
      }
    },
    {
      "name": "Architecture with components - PASS",
      "template": "architecture",
      "placeholders": {
        "SYSTEM_NAME": "My System",
        "COMPONENT_1_LABEL": "Frontend",
        "COMPONENT_2_LABEL": "Backend",
        "COMPONENT_3_LABEL": "Database",
        "EXTERNAL_1_LABEL": "User",
        "EXTERNAL_2_LABEL": "API",
        "FLOW_1": "Request",
        "FLOW_2": "Process",
        "FLOW_3": "Query",
        "FLOW_4": "Response"
      },
      "expected": {
        "pass": true,
        "errors": 0,
        "warnings": 0
      }
    },
    {
      "name": "Architecture without components - FAIL",
      "template": "architecture",
      "placeholders": {
        "FLOW_1": "Start",
        "FLOW_2": "Process",
        "FLOW_3": "End",
        "FLOW_4": "Done"
      },
      "expected": {
        "pass": false,
        "errors": 0,
        "warnings": 1,
        "suggestedTemplates": ["flowchart", "sequence"]
      }
    },
    {
      "name": "Sequence with multiple actors - PASS",
      "template": "sequence",
      "placeholders": {
        "ACTOR_1": "User",
        "ACTOR_2": "Server",
        "ACTOR_3": "Database",
        "MESSAGE_1": "Login request",
        "MESSAGE_2": "Validate credentials",
        "MESSAGE_3": "Query user",
        "MESSAGE_4": "Return data",
        "MESSAGE_5": "Login success"
      },
      "expected": {
        "pass": true,
        "errors": 0,
        "warnings": 0
      }
    },
    {
      "name": "Sequence with single actor - FAIL",
      "template": "sequence",
      "placeholders": {
        "ACTOR_1": "System",
        "MESSAGE_1": "Start",
        "MESSAGE_2": "Process",
        "MESSAGE_3": "End"
      },
      "expected": {
        "pass": false,
        "errors": 0,
        "warnings": 1,
        "suggestedTemplates": ["flowchart", "state-diagram"]
      }
    },
    {
      "name": "State diagram with states and transitions - PASS",
      "template": "state-diagram",
      "placeholders": {
        "STATE_1": "INITIALIZING",
        "STATE_2": "PLANNING",
        "STATE_3": "RESEARCH",
        "STATE_4": "WRITING",
        "STATE_5": "REVIEWING",
        "STATE_6": "INTEGRATING",
        "STATE_7": "POLISHING",
        "STATE_8": "PUBLISHING",
        "TRANSITION_1_LABEL": "Define scope",
        "TRANSITION_2_LABEL": "Gather data",
        "TRANSITION_3_LABEL": "Draft content",
        "TRANSITION_4_LABEL": "Quality check",
        "TRANSITION_5_LABEL": "Merge sections",
        "TRANSITION_6_LABEL": "Final edits",
        "TRANSITION_7_LABEL": "Release",
        "STATE_1_NOTE": "Set up project",
        "STATE_4_NOTE": "Main work phase",
        "STATE_7_NOTE": "Final polish"
      },
      "expected": {
        "pass": true,
        "errors": 0,
        "warnings": 0
      }
    },
    {
      "name": "State diagram with too few states - FAIL",
      "template": "state-diagram",
      "placeholders": {
        "STATE_1": "Start",
        "STATE_2": "End",
        "TRANSITION_1_LABEL": "Go"
      },
      "expected": {
        "pass": false,
        "errors": 0,
        "warnings": 1,
        "suggestedTemplates": ["flowchart"]
      }
    },
    {
      "name": "Comparison quadrant without coordinates - FAIL",
      "template": "comparison",
      "placeholders": {
        "COMPARISON_TITLE": "Options",
        "ITEM_1": "Option A",
        "ITEM_2": "Option B"
      },
      "expected": {
        "pass": false,
        "errors": 1,
        "warnings": 0,
        "suggestedTemplates": ["comparison-table"]
      }
    },
    {
      "name": "Gantt with tasks and dates - PASS",
      "template": "gantt",
      "placeholders": {
        "CHART_TITLE": "Project Timeline",
        "SECTION_1_TITLE": "Phase 1",
        "TASK_1_1": "Research",
        "TASK_1_1_ID": "r1",
        "TASK_1_1_START": "2026-01-01",
        "TASK_1_1_DURATION": "5d",
        "TASK_1_2": "Design",
        "TASK_1_2_ID": "d1",
        "TASK_1_2_START": "after r1",
        "TASK_1_2_DURATION": "3d"
      },
      "expected": {
        "pass": true,
        "errors": 0,
        "warnings": 0
      }
    },
    {
      "name": "Gantt without temporal data - FAIL",
      "template": "gantt",
      "placeholders": {
        "CHART_TITLE": "Steps",
        "SECTION_1_TITLE": "Phase 1"
      },
      "expected": {
        "pass": false,
        "errors": 1,
        "warnings": 0,
        "suggestedTemplates": ["timeline", "state-diagram"]
      }
    },
    {
      "name": "Class diagram with OOP structure - PASS",
      "template": "class-diagram",
      "placeholders": {
        "CLASS_1_NAME": "User",
        "CLASS_1_ATTR_1": "+String name",
        "CLASS_1_ATTR_2": "+String email",
        "CLASS_1_METHOD_1": "+login()",
        "CLASS_2_NAME": "Admin",
        "CLASS_2_ATTR_1": "+String permissions",
        "CLASS_2_METHOD_1": "+grant()",
        "CLASS_3_NAME": "Database",
        "CLASS_3_ATTR_1": "+Connection conn",
        "CLASS_3_METHOD_1": "+query()",
        "REL_1_TYPE": "<|--",
        "REL_1_LABEL": "inherits",
        "REL_2_TYPE": "-->",
        "REL_2_LABEL": "uses",
        "REL_3_TYPE": "*--",
        "REL_3_LABEL": "contains"
      },
      "expected": {
        "pass": true,
        "errors": 0,
        "warnings": 0
      }
    },
    {
      "name": "Class diagram without OOP structure - FAIL",
      "template": "class-diagram",
      "placeholders": {
        "CLASS_1_NAME": "Step1",
        "CLASS_2_NAME": "Step2"
      },
      "expected": {
        "pass": false,
        "errors": 0,
        "warnings": 1,
        "suggestedTemplates": ["architecture", "flowchart"]
      }
    }
  ]
}
```

