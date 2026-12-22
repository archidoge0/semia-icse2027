---
name: psychology-master
description: World-class psychology expertise for human mind optimization. Masters learning science (age-appropriate skill acquisition for languages, coding, etc.), cognitive psychology, behavioral economics, and ethical marketing/conversion psychology. Use when designing learning programs, understanding human motivation, optimizing user experiences, creating persuasive messaging, improving conversion rates, or analyzing human behavior patterns. Covers developmental psychology, memory systems, habit formation, decision-making biases, and customer psychology.
---

# Psychology Master

The definitive psychology skill combining cognitive science, developmental psychology, learning science, and ethical marketing psychology. Provides evidence-based frameworks for understanding and optimizing human behavior.

## Quick Start

```
1. Identify domain → Learning OR Marketing OR Both
2. Gather context → Audience, goals, constraints
3. Apply framework → Select from references below
4. Validate → Run ethics and measurement checks
```

## Triggers

- "Design a learning plan for [age] to learn [skill]"
- "How should a [age]-year-old learn [coding/English/math]?"
- "Optimize conversion rate using psychology"
- "Create persuasive messaging without manipulation"
- "Understand customer decision-making process"
- "Build habit-forming product experience"
- "Age-appropriate teaching strategy for [topic]"
- "Behavioral analysis for [user segment]"

## Core Capabilities

### 1. Learning Psychology (Age-Optimized)

Design evidence-based learning experiences for any age:

| Age Band | Key Principles | Reference |
|----------|----------------|-----------|
| 3-6 | Play-based, sensory, attachment | `references/learning-development.md` |
| 7-12 | Concrete→abstract, scaffolding | `references/learning-development.md` |
| 13-17 | Autonomy, identity, peer influence | `references/learning-development.md` |
| 18-25 | Deliberate practice, metacognition | `references/learning-development.md` |
| 26-64 | Efficiency, transfer, constraints | `references/learning-development.md` |
| 65+ | Pacing, confidence, multimodal | `references/learning-development.md` |

**Skill-Specific Guidance:**
- **Languages**: See `references/skill-acquisition.md#languages`
- **Coding**: See `references/skill-acquisition.md#programming`
- **Mathematics**: See `references/skill-acquisition.md#mathematics`
- **Music/Sports**: See `references/skill-acquisition.md#motor-skills`

### 2. Cognitive Psychology

Core mental processes that drive behavior:

| System | Application | Reference |
|--------|-------------|-----------|
| Memory | Encoding, retrieval, spacing | `references/cognitive-systems.md#memory` |
| Attention | Focus, dual-task, load | `references/cognitive-systems.md#attention` |
| Decision | Heuristics, biases, choice | `references/cognitive-systems.md#decision` |
| Motivation | Intrinsic/extrinsic, goals | `references/motivation-frameworks.md` |

### 3. Marketing & Conversion Psychology

Ethical persuasion and conversion optimization:

| Framework | Use Case | Reference |
|-----------|----------|-----------|
| JTBD | Customer motivation | `references/marketing-psychology.md#jtbd` |
| Behavioral Economics | Choice architecture | `references/marketing-psychology.md#behavioral-econ` |
| Persuasion Science | Ethical influence | `references/marketing-psychology.md#persuasion` |
| Conversion Optimization | Funnel psychology | `references/conversion-optimization.md` |
| Customer Journey | Touchpoint design | `references/customer-psychology.md` |

### 4. Assessment & Analysis

Use scripts for personalized recommendations:

```bash
# Learner profile assessment
python scripts/learner_assessment.py --age 25 --skill coding --context work

# Conversion audit
python scripts/conversion_audit.py --funnel signup --segment new_users

# Bias detection in messaging
python scripts/bias_detector.py --copy "marketing_copy.txt"

# Search reference files
python scripts/search.py --query "habit formation" --ignore-case
```

## Workflow

### Phase 1: Context Gathering

Collect minimum viable context:

**For Learning:**
- Age and developmental stage
- Prior knowledge and skills
- Time availability and constraints
- Motivation level and source
- Learning environment (tools, support)

**For Marketing:**
- Target audience demographics
- Current conversion metrics
- Customer pain points and goals
- Competitive landscape
- Ethical constraints

### Phase 2: Framework Selection

```
Learning Task?
├── What age? → Select developmental approach
├── What skill? → Select acquisition framework
└── What constraint? → Optimize for time/depth/retention

Marketing Task?
├── Awareness stage? → Use attention + salience frameworks
├── Consideration? → Use social proof + comparison
├── Decision? → Use friction removal + risk reduction
└── Retention? → Use habit + loyalty frameworks
```

### Phase 3: Implementation

Generate specific, actionable plans using the detailed reference materials.

### Phase 4: Validation

Run ethics checklist from `references/safety-ethics.md` before final output.

## Guardrails (Hard Rules)

- **No medical/psychiatric advice** - Refer to professionals
- **No diagnosis** - Assessment tools are informational only
- **No manipulation** - All persuasion must be ethical and transparent
- **Minors: safety-first** - Conservative guidance, guardian involvement
- **Context-specific** - Avoid universal claims; tailor recommendations
- **Evidence-based** - Cite frameworks and principles, not anecdotes

## Output Templates

### Learning Plan Template

```markdown
## Learning Plan: [Skill] for [Age/Context]

### Learner Profile
- Age/Stage: 
- Prior Knowledge: 
- Time Budget: 
- Primary Motivation: 

### Goals & Milestones
| Week | Goal | Success Indicator |
|------|------|-------------------|

### Method Mix
- Primary Method: 
- Practice Structure: 
- Feedback Mechanism: 

### Motivation & Habit Support
- Intrinsic drivers: 
- Habit triggers: 
- Progress visibility: 

### Risks & Mitigations
| Risk | Mitigation |
|------|------------|
```

### Marketing/Conversion Plan Template

```markdown
## Conversion Optimization: [Funnel Stage]

### Audience Profile
- Segment: 
- Job-to-be-Done: 
- Current Behavior: 

### Psychological Levers (Ethical)
| Lever | Application | Why It Works |
|-------|-------------|--------------|

### Messaging Hierarchy
1. Primary Promise: 
2. Proof Point: 
3. Differentiator: 
4. Risk Reducer: 

### Experiment Design
- Hypothesis: 
- Metric: 
- Segment: 
- Duration: 

### Ethical Validation
☐ No deception
☐ No dark patterns
☐ Transparent value exchange
☐ User empowerment preserved
```

## Reference Loading Guide

### Core References (Original 8)

| Task | Load These References |
|------|----------------------|
| Child learning (3-12) | `learning-development.md`, `skill-acquisition.md` |
| Teen/Adult learning | `learning-development.md`, `motivation-frameworks.md` |
| Conversion optimization | `conversion-optimization.md`, `marketing-psychology.md` |
| Messaging/copywriting | `marketing-psychology.md`, `customer-psychology.md` |
| Habit design | `motivation-frameworks.md`, `cognitive-systems.md` |
| Full audit | All references + `safety-ethics.md` |

### Extended References (12 Additional Domains)

| Task | Load These References |
|------|----------------------|
| Group dynamics, social influence | `social-psychology.md` |
| Audience segmentation, personas | `personality-psychology.md` |
| UI/UX design, usability | `ux-psychology.md` |
| Emotional design, empathy | `emotional-intelligence.md` |
| Brain-based learning, neuroscience | `neuropsychology-basics.md` |
| Interpersonal skills, feedback | `communication-psychology.md` |
| Business deals, salary negotiation | `negotiation-psychology.md` |
| Design, branding, marketing visuals | `color-psychology.md` |
| Learning timing, optimal scheduling | `sleep-circadian.md` |
| Innovation, ideation, brainstorming | `creativity-psychology.md` |
| Burnout, coping, well-being | `stress-resilience.md` |
| Teams, leadership, culture | `organizational-psychology.md` |

### Complete Reference List (20 files)

**Learning & Development**: `learning-development.md`, `skill-acquisition.md`, `cognitive-systems.md`, `neuropsychology-basics.md`, `sleep-circadian.md`

**Motivation & Behavior**: `motivation-frameworks.md`, `stress-resilience.md`, `creativity-psychology.md`

**Marketing & Conversion**: `marketing-psychology.md`, `conversion-optimization.md`, `customer-psychology.md`, `color-psychology.md`

**Interpersonal & Social**: `social-psychology.md`, `personality-psychology.md`, `emotional-intelligence.md`, `communication-psychology.md`, `negotiation-psychology.md`

**Design & Organization**: `ux-psychology.md`, `organizational-psychology.md`

**Ethics**: `safety-ethics.md`

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the Psychology Master skill will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.0.0] - 2026-01-20

### 🎉 Initial Release

The world's most comprehensive psychology skill for AI agents, featuring 20 reference modules and 3 assessment scripts.

### Added

#### Core References (8 modules)
- `learning-development.md` - Age-specific learning psychology (3-65+)
- `skill-acquisition.md` - Language, coding, math, music acquisition frameworks
- `cognitive-systems.md` - Memory, attention, decision-making, executive function
- `motivation-frameworks.md` - SDT, goals, habits, behavior change
- `marketing-psychology.md` - JTBD, behavioral economics, ethical persuasion
- `conversion-optimization.md` - Funnel psychology, pricing, CTAs
- `customer-psychology.md` - Decision journey, emotions, loyalty
- `safety-ethics.md` - Guardrails, dark patterns, vulnerable populations

#### Extended References (12 modules)
- `social-psychology.md` - Group dynamics, conformity, social influence
- `personality-psychology.md` - Big Five, MBTI, persona design
- `ux-psychology.md` - Gestalt principles, cognitive load, interaction design
- `emotional-intelligence.md` - EQ framework, empathy, emotional triggers
- `neuropsychology-basics.md` - Brain systems, neuroplasticity, neurotransmitters
- `communication-psychology.md` - Active listening, verbal/nonverbal, feedback
- `negotiation-psychology.md` - BATNA, principled negotiation, tactics
- `color-psychology.md` - Color meanings, cultural variations, branding
- `sleep-circadian.md` - Sleep stages, chronotypes, learning timing
- `creativity-psychology.md` - Divergent thinking, ideation techniques
- `stress-resilience.md` - Coping, burnout prevention, recovery
- `organizational-psychology.md` - Teams, leadership, culture, change

#### Assessment Scripts
- `learner_assessment.py` - Generate personalized learning plans by age/skill/context
- `conversion_audit.py` - Audit conversion funnels with psychology insights
- `bias_detector.py` - Detect manipulation patterns in marketing copy

#### Documentation
- `SKILL.md` - Main skill entry point with triggers, workflows, templates
- `README.md` - Comprehensive GitHub documentation
- `CHANGELOG.md` - This file

### Technical Details
- All scripts use standard Python 3 library (no external dependencies)
- Scripts follow Result dataclass pattern for structured output
- JSON output option available for all scripts
- Exit codes: 0=success, 1=error, 10=validation failure

---

## [Unreleased]

### Planned Features
- [ ] Personality profiler script
- [ ] Team diagnostic script
- [ ] Cultural psychology module (non-Western perspectives)
- [ ] Industry-specific modules (healthcare, finance, education)
- [ ] Interactive assessment web interface
- [ ] Multi-language support

### Under Consideration
- Integration with popular LLM frameworks
- API wrapper for remote access
- Visual diagram generators for psychological models
- Case study library with real-world examples

---

## Version History

| Version | Date | Highlights |
|---------|------|------------|
| 1.0.0 | 2026-01-20 | Initial release with 20 references, 3 scripts |

---

## Contributing

See [README.md](README.md#-contributing) for contribution guidelines.

When contributing, please:
1. Update this CHANGELOG with your changes
2. Follow the existing format
3. Add your changes under `[Unreleased]` section
4. Include the type of change (Added, Changed, Deprecated, Removed, Fixed, Security)

---

## Legend

- **Added** - New features
- **Changed** - Changes in existing functionality
- **Deprecated** - Soon-to-be removed features
- **Removed** - Removed features
- **Fixed** - Bug fixes
- **Security** - Vulnerability fixes

### README.md

# 🧠 Psychology Master

**The world's most comprehensive psychology skill for AI agents** — combining learning science, cognitive psychology, marketing psychology, and human behavior optimization into one powerful toolkit.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Skill Version](https://img.shields.io/badge/version-1.0.0-green.svg)]()
[![References](https://img.shields.io/badge/references-20-purple.svg)]()
[![Scripts](https://img.shields.io/badge/scripts-3-orange.svg)]()

---

## ✨ What is this?

A production-ready AI skill that transforms any AI agent into a **psychology expert** capable of:

- 🎓 **Designing age-appropriate learning plans** (ages 3-65+) for any skill
- 📈 **Optimizing conversion funnels** using behavioral economics
- 🎯 **Creating persuasive messaging** without manipulation
- 🧪 **Analyzing marketing copy** for ethical compliance
- 👥 **Understanding human decision-making** at a deep level
- 🧩 **Building better products** with UX psychology
- 💼 **Improving team dynamics** with organizational psychology

---

## 🚀 Key Features

### 📚 20 Comprehensive Reference Modules

| Category | References | Topics Covered |
|----------|------------|----------------|
| **Learning & Development** | 5 files | Developmental psychology, skill acquisition, memory systems, neuroplasticity, sleep & circadian rhythms |
| **Marketing & Conversion** | 4 files | JTBD, behavioral economics, persuasion science, conversion optimization, color psychology |
| **Motivation & Behavior** | 3 files | Self-determination theory, habit formation, stress & resilience, creativity |
| **Interpersonal & Social** | 5 files | Social influence, personality (Big Five, MBTI), emotional intelligence, communication, negotiation |
| **Design & Organization** | 2 files | UX psychology, team dynamics, leadership, organizational culture |
| **Ethics** | 1 file | Safety guidelines, dark patterns to avoid, vulnerable populations |

### 🛠️ 3 Python Assessment Tools

```bash
# Generate personalized learning plans by age and skill
python scripts/learner_assessment.py --age 25 --skill coding --context work

# Audit conversion funnels with psychology-based insights
python scripts/conversion_audit.py --funnel signup --segment new_users

# Detect manipulation patterns in marketing copy
python scripts/bias_detector.py --copy "Your marketing text here"
```

### ✅ Evidence-Based & Ethical

- Built on peer-reviewed research and established frameworks
- Strong ethical guardrails against dark patterns
- Safety guidelines for vulnerable populations
- Transparent about limitations and when to refer out

---

## 📖 Reference Modules

### Learning & Development
| File | Content |
|------|---------|
| `learning-development.md` | Age-specific learning (3-65+), memory systems, cognitive load theory |
| `skill-acquisition.md` | Languages, coding, math, music — optimized by age |
| `cognitive-systems.md` | Memory, attention, decision-making, executive function |
| `neuropsychology-basics.md` | Brain systems, neuroplasticity, neurotransmitters |
| `sleep-circadian.md` | Sleep stages, chronotypes, optimal learning timing |

### Marketing & Conversion
| File | Content |
|------|---------|
| `marketing-psychology.md` | JTBD, behavioral economics, ethical persuasion |
| `conversion-optimization.md` | Funnel psychology, pricing, CTAs, experimentation |
| `customer-psychology.md` | Decision journey, emotions, loyalty, segmentation |
| `color-psychology.md` | Color meanings, cultural variations, brand applications |

### Motivation & Behavior
| File | Content |
|------|---------|
| `motivation-frameworks.md` | SDT, goal theory, habit formation, behavior change |
| `stress-resilience.md` | Coping mechanisms, burnout prevention, recovery |
| `creativity-psychology.md` | Divergent thinking, ideation techniques, creative blocks |

### Interpersonal & Social
| File | Content |
|------|---------|
| `social-psychology.md` | Group dynamics, conformity, social influence, in-group/out-group |
| `personality-psychology.md` | Big Five, MBTI applications, persona design |
| `emotional-intelligence.md` | EQ framework, empathy design, emotional triggers |
| `communication-psychology.md` | Active listening, verbal/nonverbal, difficult conversations |
| `negotiation-psychology.md` | BATNA, principled negotiation, cross-cultural |

### Design & Organization
| File | Content |
|------|---------|
| `ux-psychology.md` | Gestalt principles, cognitive load in UX, interaction design |
| `organizational-psychology.md` | Team dynamics, leadership, culture, change management |

### Ethics
| File | Content |
|------|---------|
| `safety-ethics.md` | Hard boundaries, vulnerable populations, dark patterns to avoid |

---

## 💡 Use Cases

### 🎓 Education & Learning
- Design optimal curricula for different age groups
- Create effective study schedules based on memory science
- Build motivation systems that don't rely on extrinsic rewards

### 📈 Marketing & Growth
- Increase conversions through ethical behavioral design
- Write persuasive copy that respects user autonomy
- Audit funnels for dark patterns and manipulation

### 🎨 Product & UX
- Apply Gestalt principles to interface design
- Reduce cognitive load for better usability
- Design for emotional engagement and delight

### 👥 Teams & Leadership
- Build psychologically safe team environments
- Navigate organizational change effectively
- Develop leadership presence and influence

### 💼 Sales & Negotiation
- Understand customer decision psychology
- Apply principled negotiation techniques
- Build trust and long-term relationships

---

## 🛠️ Installation

### For Claude/AI Agents

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/psychology-master.git

# Copy to your skills directory
cp -r psychology-master ~/.agent/skills/

# Or for Claude Desktop
cp -r psychology-master ~/.claude/skills/
```

### Verify Installation

```bash
# Test the learner assessment script
python ~/.agent/skills/psychology-master/scripts/learner_assessment.py --age 12 --skill coding --context school
```

---

## 📋 Quick Start

### Basic Workflow

```
1. Identify domain → Learning OR Marketing OR Both
2. Gather context → Audience, goals, constraints  
3. Apply framework → Select from 20 references
4. Validate → Run ethics checklist before output
```

### Example: Learning Plan

```
User: "Design a learning plan for a 10-year-old to learn Python"

AI loads: learning-development.md, skill-acquisition.md

Output: Age-appropriate plan using visual programming (Scratch → Python),
        30-minute sessions, project-based with games, peer collaboration
```

### Example: Conversion Optimization

```
User: "Improve our signup funnel conversion"

AI loads: conversion-optimization.md, marketing-psychology.md

Output: Stage-by-stage analysis with psychological levers,
        friction points, and ethical recommendations
```

---

## 🔧 Scripts Reference

### learner_assessment.py

```bash
python scripts/learner_assessment.py \
  --age 25 \
  --skill coding \
  --context work \
  --time 30

# Options:
#   --age: Learner age (required)
#   --skill: coding, english, math, music, language
#   --context: school, work, hobby, career_change
#   --time: Available minutes per day
#   --json: Output as JSON
```

### conversion_audit.py

```bash
python scripts/conversion_audit.py \
  --funnel signup \
  --segment new_users \
  --stage decision

# Options:
#   --funnel: signup, checkout, lead_gen, saas_trial, ecommerce
#   --segment: new_users, returning, price_sensitive, enterprise, mobile
#   --stage: awareness, interest, consideration, decision, conversion, retention
#   --json: Output as JSON
```

### bias_detector.py

```bash
python scripts/bias_detector.py \
  --copy "Limited time offer! Act now!" \
  --strict

# Options:
#   --copy: Text to analyze
#   --file: File containing text
#   --strict: Stricter analysis
#   --json: Output as JSON
```

---

## 🤝 Contributing

Contributions are welcome! Areas for expansion:

- [ ] Additional cultural psychology contexts (non-Western perspectives)
- [ ] Industry-specific applications (healthcare, finance, etc.)
- [ ] More assessment scripts (personality profiler, team diagnostic)
- [ ] Translations to other languages
- [ ] Case studies and examples

### How to Contribute

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-addition`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-addition`)
5. Open a Pull Request

---

## 📄 License

MIT License — Use freely, ethically.

See [LICENSE](LICENSE) for full text.

---

## 🙏 Acknowledgments

This skill synthesizes knowledge from decades of psychological research including:

- Cognitive psychology (Baddeley, Kahneman, Tversky)
- Developmental psychology (Piaget, Vygotsky)
- Learning science (Roediger, Bjork, Dunlosky)
- Social psychology (Cialdini, Milgram, Asch)
- Motivation theory (Deci & Ryan, Dweck)
- Behavioral economics (Thaler, Ariely)
- UX psychology (Norman, Nielsen)

---

## ⚠️ Disclaimer

This skill provides educational information based on psychological research. It is not a substitute for professional psychological, medical, or therapeutic advice. Always consult qualified professionals for clinical matters.

---

**Built with evidence-based psychology for the AI age.** 🧠✨


### assets/templates/conversion-audit.md

# Conversion Audit Template

## Scope
- Funnel Stage:
- Target Segment:
- Primary KPI:
- Baseline:

## Behavior Snapshot
- Entry Source:
- User Intent:
- Top Drop-off Step:
- Device Split:

## Friction Map
| Step | Friction | Severity (1-5) | Evidence |
|---|---|---|---|
| | | | |

## Psychological Levers (Ethical)
| Lever | Current State | Improvement |
|---|---|---|
| Clarity | | |
| Social Proof | | |
| Risk Reduction | | |
| Action Momentum | | |

## Hypotheses
1. If we change ___, then ___ will improve because ___.
2. If we change ___, then ___ will improve because ___.

## Experiment Plan
| Test | Variant | Metric | Guardrail | Duration |
|---|---|---|---|---|
| | | | | |

## Decision Rules
- Ship if:
- Iterate if:
- Roll back if:

### assets/templates/ethics-checklist.md

# Ethics Checklist Template

## Transparency
- [ ] Claims are clear and verifiable.
- [ ] No hidden conditions in key messaging.
- [ ] Limitations are visible before commitment.

## Autonomy
- [ ] No dark patterns or forced consent.
- [ ] User can opt out without penalty.
- [ ] Defaults do not exploit inattention.

## Vulnerable Groups
- [ ] Extra caution for minors or sensitive audiences.
- [ ] Language avoids shame, fear, or manipulation.
- [ ] Escalation path exists for harmful outcomes.

## Data Respect
- [ ] Data requested is necessary and minimal.
- [ ] Retention period is stated.
- [ ] Access and deletion flow is documented.

## Experiment Safety
- [ ] Success metrics include user well-being signals.
- [ ] Guardrails are defined before launch.
- [ ] Stop conditions are explicit.

## Reviewer Sign-off
- Reviewer:
- Date:
- Decision: Approve / Revise / Reject
- Notes:

### assets/templates/learning-plan.md

# Learning Plan Template

## Learner Profile
- Age/Stage:
- Current Level:
- Time Budget:
- Primary Goal:

## Outcomes
| Milestone | Target Date | Success Signal |
|---|---|---|
| Milestone 1 | | |
| Milestone 2 | | |
| Milestone 3 | | |

## Weekly Structure
| Day | Activity | Duration |
|---|---|---|
| Monday | | |
| Wednesday | | |
| Friday | | |

## Method Mix
- Core Practice:
- Retrieval Practice:
- Feedback Loop:
- Reflection Routine:

## Motivation System
- Trigger:
- Friction Removal:
- Reward:
- Accountability:

## Risks and Mitigation
| Risk | Mitigation |
|---|---|
| | |

## Progress Review
- Weekly Score:
- What Improved:
- What Stalled:
- Next Adjustment:

### references/cognitive-systems.md

# Cognitive Systems

Deep dive into the mental processes that underlie learning, decision-making, and behavior.

## Table of Contents

1. [Memory](#memory)
2. [Attention](#attention)
3. [Decision](#decision)
4. [Executive Function](#executive-function)

---

## Memory

### Memory Architecture

```
Sensory Input
    ↓
┌─────────────────┐
│ Sensory Memory  │ Duration: <1 sec (visual), ~4 sec (auditory)
│ (iconic, echoic)│ Capacity: Large but fleeting
└────────┬────────┘
         ↓ Attention
┌─────────────────┐
│ Working Memory  │ Duration: ~20 sec without rehearsal
│                 │ Capacity: 4±1 chunks
└────────┬────────┘
         ↓ Encoding (elaboration, organization, imagery)
┌─────────────────┐
│ Long-Term Memory│ Duration: Potentially permanent
│                 │ Capacity: Essentially unlimited
└─────────────────┘
```

### Working Memory Model (Baddeley)

| Component | Function | Capacity |
|-----------|----------|----------|
| **Central Executive** | Attention control, coordination | Limited |
| **Phonological Loop** | Verbal/acoustic info | ~2 sec of speech |
| **Visuospatial Sketchpad** | Visual/spatial info | ~4 objects |
| **Episodic Buffer** | Binds info, links to LTM | ~4 chunks |

**Implications for Design:**
- Limit simultaneous verbal information
- Use visual + verbal (not competing channels)
- Chunk information meaningfully
- Reduce extraneous cognitive load

### Encoding Strategies

| Strategy | Description | Effectiveness |
|----------|-------------|---------------|
| **Elaboration** | Connect to prior knowledge, explain why | High |
| **Organization** | Structure, categorize, outline | High |
| **Imagery** | Create mental pictures | High for concrete |
| **Generation** | Produce rather than consume | High |
| **Self-reference** | Connect to personal experience | High |
| **Rote rehearsal** | Simple repetition | Low |

### Retrieval Enhancement

| Technique | Mechanism | Application |
|-----------|-----------|-------------|
| **Testing effect** | Retrieval strengthens memory | Quiz frequently |
| **Spacing** | Distributed retrieval | Increasing intervals |
| **Interleaving** | Discrimination practice | Mix related topics |
| **Context reinstatement** | Match encoding context | Similar environment |
| **Cue elaboration** | Multiple retrieval paths | Multiple associations |

### Metamemory

Knowing about your own memory:

| Component | Description | Training |
|-----------|-------------|----------|
| **Monitoring** | Judging learning state | Calibration practice |
| **Control** | Adjusting strategies | Strategy instruction |
| **Illusions** | Overconfidence, fluency | Testing over re-reading |

**Common illusions:**
- Fluency illusion: Easy reading ≠ learned
- Familiarity illusion: Recognition ≠ recall
- Foresight bias: Underestimate future forgetting

---

## Attention

### Attention Types

| Type | Description | Example |
|------|-------------|---------|
| **Selective** | Focus on one stimulus | Reading in noisy café |
| **Divided** | Multiple stimuli simultaneously | Driving and talking |
| **Sustained** | Maintain over time | Lecture listening |
| **Executive** | Control, switch, inhibit | Task switching |

### Attention as Resource

**Bottleneck Model:**
- Single-channel processing for complex decisions
- Parallel processing for automatic tasks
- Dual-task interference when both require control

**Implications:**
- Automate basics to free attention for complex tasks
- Avoid multitasking for learning
- Chunk periods of focused work

### Attention Span by Age

| Age | Sustained Attention (Optimal) | Implication |
|-----|------------------------------|-------------|
| 3-5 | 5-10 minutes | Micro-sessions, high variety |
| 6-8 | 10-15 minutes | Short segments with breaks |
| 9-12 | 15-25 minutes | Moderate sessions |
| 13-17 | 25-40 minutes | Longer focus possible |
| 18+ | 45-90 minutes | Deep work capacity |

**Note:** These are optimal sustained attention periods; actual varies by engagement, interest, and task.

### Attention and Learning

**Factors affecting attention:**
| Factor | Effect | Design Response |
|--------|--------|-----------------|
| Novelty | Captures attention | Vary presentation |
| Relevance | Increases engagement | Connect to goals |
| Emotion | Enhances encoding | Story, stakes |
| Curiosity | Drives exploration | Information gaps |
| Difficulty | Inverted U (Yerkes-Dodson) | Optimal challenge |

### Flow State

**Conditions for flow (Csikszentmihalyi):**
1. Clear goals
2. Immediate feedback
3. Challenge-skill balance (slightly above current ability)
4. Concentration possible
5. Loss of self-consciousness
6. Altered time perception

**Promoting flow in learning:**
- Match difficulty to skill level
- Provide clear objectives and feedback
- Minimize interruptions
- Allow autonomy in approach

---

## Decision

### Dual-Process Theory

| System | Characteristics | When Dominant |
|--------|-----------------|---------------|
| **System 1** (Fast) | Automatic, intuitive, effortless | Default, familiar |
| **System 2** (Slow) | Deliberate, analytical, effortful | Novel, complex |

**Implications:**
- Learning moves knowledge from System 2 to System 1
- Biases often from System 1 shortcuts
- Fatigue impairs System 2

### Cognitive Biases (Key Subset)

| Bias | Description | Marketing/UX Application |
|------|-------------|-------------------------|
| **Anchoring** | First number influences judgment | Set reference points |
| **Availability** | Ease of recall = probability | Use vivid examples |
| **Confirmation** | Seek confirming evidence | Don't challenge directly |
| **Loss aversion** | Losses hurt 2x gains | Frame as loss prevention |
| **Status quo** | Prefer current state | Make desired action default |
| **Social proof** | Follow others' behavior | Show popularity, reviews |
| **Scarcity** | Rare = valuable | Limited availability (ethical) |
| **Framing** | Presentation affects choice | Frame positively |
| **Sunk cost** | Honor past investment | Progress indicators |
| **Endowment** | Overvalue owned items | Free trials, ownership |

### Heuristics

Mental shortcuts that usually work:

| Heuristic | Description | When It Fails |
|-----------|-------------|---------------|
| **Recognition** | Choose recognized option | Marketing manipulation |
| **Fluency** | Easy processing = good | Surface vs substance |
| **Affect** | Feelings guide judgment | Emotional manipulation |
| **Representativeness** | Match to prototype | Ignoring base rates |

### Choice Architecture

**Designing decision environments:**

| Element | Description | Example |
|---------|-------------|---------|
| **Defaults** | Pre-selected options | Opt-out vs opt-in |
| **Feedback** | Information on consequences | Nutrition labels |
| **Mapping** | Connect choice to outcome | Fuel efficiency |
| **Incentives** | Align motivation | Gamification |
| **Structure** | Organization of options | Menu design |
| **Error tolerance** | Allow reversal | Undo buttons |

---

## Executive Function

### Components

| Component | Function | Development Peak |
|-----------|----------|------------------|
| **Inhibition** | Suppress impulses | Early childhood→20s |
| **Working memory** | Hold and manipulate | Childhood→mid 20s |
| **Cognitive flexibility** | Shift perspectives | Develops last |

### Development Timeline

```
Age:     3    6    9    12   15   18   21   24   27
         │    │    │    │    │    │    │    │    │
Inhibition: ████████████████████████████████░░░░
Working Memory: ██████████████████████████████░░░░░
Flexibility: ████████████████████████████████████░░
```

**Implications:**
- Children/adolescents need external structure
- Risk-taking in teens: limbic (emotion) develops before prefrontal (control)
- Full EF maturity mid-20s

### Training Executive Function

| Strategy | Evidence | Application |
|----------|----------|-------------|
| **Aerobic exercise** | Strong | Regular physical activity |
| **Mindfulness** | Moderate | Attention training |
| **Cognitive training** | Limited transfer | Specific task improvement |
| **Sleep** | Strong | Adequate rest essential |
| **Reduced stress** | Strong | Stress impairs EF |

### Self-Regulation

| Stage | Strategy |
|-------|----------|
| **Forethought** | Goal setting, planning, self-efficacy |
| **Performance** | Self-monitoring, attention focus |
| **Reflection** | Self-evaluation, attribution |

**Teaching self-regulation:**
1. Model the process explicitly
2. Provide scaffolded practice
3. Fade support gradually
4. Use self-monitoring tools (checklists, logs)

### references/color-psychology.md

# Color Psychology

Understanding how color influences perception, emotion, and behavior in design and marketing.

## Table of Contents

1. [Color Associations](#color-associations)
2. [Color in Marketing](#color-in-marketing)
3. [Cultural Variations](#cultural-variations)
4. [Color Combinations](#color-combinations)
5. [Practical Application](#practical-application)

---

## Color Associations

### Primary Color Meanings

| Color | Positive Associations | Negative Associations | Common Uses |
|-------|----------------------|----------------------|-------------|
| **Red** | Energy, passion, urgency, excitement | Danger, aggression, anger | Sales, CTAs, food, entertainment |
| **Blue** | Trust, calm, security, professionalism | Cold, distant, sadness | Finance, tech, healthcare, corporate |
| **Yellow** | Optimism, happiness, warmth, attention | Caution, anxiety, cowardice | Warnings, children, energy, food |
| **Green** | Nature, growth, health, money | Envy, inexperience | Health, finance, environment, organic |
| **Orange** | Friendly, confident, creative, fun | Cheap, immature | CTAs, youth brands, food, energy |
| **Purple** | Luxury, creativity, wisdom, royalty | Decadence, moodiness | Beauty, luxury, spirituality |
| **Black** | Sophistication, power, elegance | Death, evil, mystery | Luxury, fashion, tech |
| **White** | Purity, cleanliness, simplicity | Sterile, cold, empty | Healthcare, minimal design, tech |
| **Pink** | Femininity, romance, care | Weakness, immaturity | Beauty, romance, children |
| **Brown** | Earthy, reliable, warm | Dull, unsophisticated | Food, organic, outdoor |
| **Gray** | Neutral, professional, balanced | Boring, dull, sad | Corporate, tech, luxury |

### Emotional Impact

| Emotion | Colors That Evoke |
|---------|-------------------|
| Trust | Blue, green, white |
| Excitement | Red, orange, yellow |
| Calm | Blue, green, lavender |
| Urgency | Red, orange |
| Luxury | Black, purple, gold |
| Health | Green, blue, white |
| Creativity | Purple, orange, yellow |
| Power | Black, red, navy |

---

## Color in Marketing

### Industry Color Norms

| Industry | Common Colors | Reasoning |
|----------|---------------|-----------|
| Finance | Blue, green, black | Trust, money, stability |
| Healthcare | Blue, green, white | Calm, health, cleanliness |
| Food | Red, yellow, orange | Appetite, energy, warmth |
| Tech | Blue, black, white | Trust, sophistication, simplicity |
| Luxury | Black, gold, purple | Elegance, premium, royalty |
| Children | Primary colors, pastels | Playful, cheerful, simple |
| Eco/Organic | Green, brown, earth tones | Nature, authenticity |
| Fashion | Black, white, brand-specific | Sophistication, canvas |

### Color and Conversion

| Element | Effective Colors | Why |
|---------|-----------------|-----|
| **CTAs** | Red, orange, green | Contrast, urgency, go |
| **Trust signals** | Blue, green | Security, reliability |
| **Sale/discount** | Red | Urgency, attention |
| **Premium** | Black, gold, white | Luxury perception |
| **Eco-friendly** | Green | Nature association |

### CTA Button Colors

| Color | Effect | Best For |
|-------|--------|----------|
| **Red** | Highest urgency, attention | Limited offers, sales |
| **Orange** | Friendly urgency | Trials, signups |
| **Green** | Positive action, "go" | Confirmations, proceed |
| **Blue** | Trustworthy | Financial, subscription |

**Key principle**: Contrast with page matters more than specific color.

### Color Temperature

| Temperature | Effect | Use |
|-------------|--------|-----|
| **Warm** (red, orange, yellow) | Energizing, advancing | CTAs, attention |
| **Cool** (blue, green, purple) | Calming, receding | Backgrounds, trust |
| **Neutral** (black, white, gray) | Balanced | Text, structure |

---

## Cultural Variations

### Color Meanings by Culture

| Color | Western | East Asian | Middle Eastern | Latin American |
|-------|---------|------------|----------------|----------------|
| **Red** | Danger, love | Luck, prosperity | Danger | Passion, religion |
| **White** | Purity, wedding | Death, mourning | Purity | Peace |
| **Black** | Death, elegance | Power, knowledge | Mystery, evil | Death, masculinity |
| **Yellow** | Happiness | Royalty, courage | Happiness | Death, mourning |
| **Green** | Nature, money | Eternity | Islam, paradise | Nature |
| **Blue** | Trust, sadness | Immortality | Heaven | Trust |
| **Purple** | Royalty | Wealth | Royalty | Death, spirituality |

### Global Brand Considerations

| Consideration | Recommendation |
|---------------|----------------|
| Research target market | Color meanings vary |
| Test locally | A/B test in each market |
| Avoid offensive combinations | Research taboos |
| Consider religion | Sacred colors exist |
| Adapt vs. maintain | Balance consistency and cultural fit |

---

## Color Combinations

### Color Harmony Types

| Type | Description | Use |
|------|-------------|-----|
| **Monochromatic** | Shades of one color | Elegant, unified |
| **Complementary** | Opposite on wheel | High contrast, vibrant |
| **Analogous** | Adjacent colors | Harmonious, natural |
| **Triadic** | Three evenly spaced | Balanced, vibrant |
| **Split-complementary** | One + two adjacent to complement | High contrast, less tension |

### 60-30-10 Rule

| Proportion | Use |
|------------|-----|
| **60%** | Dominant (backgrounds) |
| **30%** | Secondary (navigation, cards) |
| **10%** | Accent (CTAs, highlights) |

### Contrast for Accessibility

| Use | Minimum Ratio | Recommended |
|-----|---------------|-------------|
| Body text | 4.5:1 | 7:1 |
| Large text | 3:1 | 4.5:1 |
| UI components | 3:1 | 4.5:1 |

**Tools**: WebAIM contrast checker, Stark plugin

---

## Practical Application

### Brand Color Selection

| Step | Consideration |
|------|---------------|
| 1. Values | What does brand stand for? |
| 2. Audience | Who are you targeting? |
| 3. Industry | What are norms/expectations? |
| 4. Differentiation | How to stand out? |
| 5. Cultural | Any market-specific concerns? |
| 6. Accessibility | Sufficient contrast? |

### Testing Color Effectiveness

| Method | Application |
|--------|-------------|
| A/B testing | CTA colors, page themes |
| Heat maps | Attention patterns |
| Eye tracking | Focus areas |
| Surveys | Emotional response |
| Conversion data | Performance metrics |

### Color in Data Visualization

| Use | Guidance |
|-----|----------|
| Categories | Distinct, accessible colors |
| Sequential | Single hue, varying intensity |
| Diverging | Two hues from neutral center |
| Highlight | One accent color |
| Colorblind-safe | Test with simulators |

### Quick Reference: When to Use

| Goal | Colors |
|------|--------|
| Build trust | Blue, green |
| Create urgency | Red, orange |
| Premium feel | Black, gold, white |
| Eco/health | Green, blue |
| Fun/playful | Orange, yellow, pink |
| Professional | Navy, gray, white |
| Creative | Purple, orange |
| Calm | Blue, green, lavender |

### Common Mistakes

| Mistake | Better Approach |
|---------|-----------------|
| Too many colors | Stick to 3-4 |
| Ignoring contrast | Check accessibility |
| Trendy over timeless | Consider longevity |
| Ignoring cultural context | Research markets |
| Color without strategy | Align with brand values |
| Same as competitors | Differentiate thoughtfully |

### references/communication-psychology.md

# Communication Psychology

Principles for effective interpersonal and marketing communication.

## Table of Contents

1. [Active Listening](#active-listening)
2. [Verbal Communication](#verbal-communication)
3. [Nonverbal Communication](#nonverbal-communication)
4. [Written Communication](#written-communication)
5. [Difficult Conversations](#difficult-conversations)

---

## Active Listening

### Core Components

| Component | Description | Technique |
|-----------|-------------|-----------|
| **Attending** | Physical presence | Eye contact, posture, nods |
| **Following** | Encouragement | "Go on," "I see," silence |
| **Reflecting** | Mirror content/feeling | Paraphrase, summarize |
| **Probing** | Clarify, deepen | Open questions |

### Levels of Listening

| Level | Description | Quality |
|-------|-------------|---------|
| **Ignoring** | Not listening | Poor |
| **Pretending** | Appearing to listen | Poor |
| **Selective** | Hearing what you want | Limited |
| **Attentive** | Focusing on words | Good |
| **Empathic** | Understanding feeling and meaning | Excellent |

### Barriers to Listening

| Barrier | Description | Overcome |
|---------|-------------|----------|
| **Judging** | Evaluating while listening | Suspend judgment |
| **Advising** | Jumping to solutions | Ask first |
| **Interrupting** | Cutting off speaker | Wait for pauses |
| **Derailing** | Changing subject | Stay on topic |
| **Placating** | False agreement | Be honest |

### Reflective Listening Techniques

| Technique | Example |
|-----------|---------|
| **Paraphrase** | "So what you're saying is..." |
| **Reflect feeling** | "It sounds like you're frustrated" |
| **Summarize** | "Let me make sure I understand..." |
| **Clarify** | "What do you mean by...?" |
| **Validate** | "That makes sense because..." |

---

## Verbal Communication

### Message Structure

| Structure | Use Case | Pattern |
|-----------|----------|---------|
| **BLUF** (Bottom Line Up Front) | Busy audiences | Conclusion → support |
| **Pyramid** | Complex topics | Main point → details |
| **Narrative** | Engagement | Story arc |
| **Problem-Solution** | Proposals | Issue → fix |

### Clarity Principles

| Principle | Description | Example |
|-----------|-------------|---------|
| **Concrete** | Specific, tangible | "Increase by 20%" not "improve" |
| **Simple** | Plain language | 8th grade reading level |
| **Active** | Active voice | "We shipped" not "was shipped" |
| **Short** | Brief sentences | 15-20 words average |
| **Structured** | Organized | Headings, bullets, numbers |

### Framing Effects

| Frame | Effect | Example |
|-------|--------|---------|
| **Gain** | Risk-averse choices | "Save $100" |
| **Loss** | Risk-seeking choices | "Don't lose $100" |
| **Positive** | Higher acceptance | "95% success rate" |
| **Negative** | Lower acceptance | "5% failure rate" |

### Power Words

| Category | Words | Use |
|----------|-------|-----|
| **You** | You, your, yours | Personal relevance |
| **New** | New, discover, introducing | Novelty appeal |
| **Free** | Free, bonus, gift | Value perception |
| **Because** | Because, since, therefore | Reason-giving |
| **Easy** | Easy, simple, quick | Reduce friction perception |
| **Proven** | Proven, guaranteed, results | Credibility |

---

## Nonverbal Communication

### Channels

| Channel | % of Message | Components |
|---------|--------------|------------|
| **Words** | 7% | Content |
| **Tone** | 38% | Pitch, pace, volume |
| **Body** | 55% | Posture, gesture, face |

*Note: Percentages from Mehrabian's study apply to emotional/relational communication.*

### Body Language Signals

| Signal | Positive | Negative |
|--------|----------|----------|
| **Eye contact** | Engaged, honest | Avoiding (discomfort, dishonesty) |
| **Posture** | Open, leaning in | Closed, leaning back |
| **Arms** | Relaxed, open | Crossed (defensive) |
| **Hands** | Visible, gesturing | Hidden, fidgeting |
| **Face** | Animated, smiling | Flat, tense |

### Cultural Variations

| Element | Western | Other Cultures |
|---------|---------|----------------|
| Eye contact | Respect, attention | May indicate disrespect (some Asian) |
| Personal space | ~18 inches | Varies widely |
| Touch | Limited | More/less depending on culture |
| Gestures | OK sign = positive | Offensive in some cultures |
| Silence | Uncomfortable | Valued (some Asian cultures) |

### Voice Elements

| Element | Effect | Use |
|---------|--------|-----|
| **Pace** | Fast = energy; Slow = emphasis | Vary for engagement |
| **Pitch** | Higher = excitement; Lower = authority | Match content |
| **Volume** | Louder = importance; Softer = intimacy | Strategic variation |
| **Pause** | Emphasis, processing time | Before key points |

---

## Written Communication

### Email Psychology

| Element | Best Practice | Psychology |
|---------|---------------|------------|
| Subject | Specific, actionable | Attention, filtering |
| Opening | Context or ask | Orientation |
| Body | Scannable, structured | Cognitive load |
| Close | Clear CTA | Completion drive |
| Length | As short as possible | Respect time |

### Readability Factors

| Factor | Guideline |
|--------|-----------|
| Sentence length | 15-20 words average |
| Paragraph length | 3-4 sentences |
| Reading level | 8th grade for general audience |
| White space | Generous margins, line spacing |
| Formatting | Headers, bullets, bold for scanning |

### Tone in Writing

| Tone | Achieved By | Use When |
|------|-------------|----------|
| **Formal** | Full sentences, no contractions | Official, legal |
| **Professional** | Clear, respectful, balanced | Business default |
| **Conversational** | Contractions, "you," questions | Friendly brands |
| **Urgent** | Short sentences, imperatives | Time-sensitive |
| **Empathetic** | Acknowledging feelings | Complaints, support |

### Persuasive Writing Structure

| Section | Content | Purpose |
|---------|---------|---------|
| Hook | Attention-grabber | Engage |
| Problem | Pain point | Relevance |
| Solution | Your offering | Value |
| Proof | Evidence, testimonials | Credibility |
| CTA | Clear next step | Action |

---

## Difficult Conversations

### Preparation Framework

| Step | Question |
|------|----------|
| 1. Purpose | What outcome do I want? |
| 2. Facts | What do I know vs assume? |
| 3. Feelings | How am I feeling? How might they? |
| 4. Contribution | What's my part in this? |
| 5. Approach | How can I open constructively? |

### Opening Difficult Conversations

| Approach | Example |
|----------|---------|
| **Third story** | "We seem to see this differently..." |
| **Curious** | "I'd like to understand your perspective..." |
| **Impact** | "When X happened, I felt..." |
| **Collaborative** | "I want to find a solution that works for both..." |

### De-Escalation Techniques

| Technique | Application |
|-----------|-------------|
| **Lower voice** | Calm triggers calm |
| **Slow pace** | Reduces urgency |
| **Acknowledge** | "I hear you're frustrated" |
| **Find agreement** | "You're right that..." |
| **Take responsibility** | "I should have..." |
| **Propose break** | "Can we take 5 minutes?" |

### Feedback Model (SBI-I)

| Component | Description | Example |
|-----------|-------------|---------|
| **Situation** | When/where | "In yesterday's meeting..." |
| **Behavior** | Observable action | "You interrupted twice..." |
| **Impact** | Effect | "Which made it hard to finish..." |
| **Intent/Inquiry** | Explore | "What was going on for you?" |

### Conflict Styles (Thomas-Kilmann)

| Style | When to Use | Limitations |
|-------|-------------|-------------|
| **Competing** | Quick decision, unpopular action | Damages relationships |
| **Collaborating** | Complex issues, commitment needed | Time-consuming |
| **Compromising** | Moderate importance, time pressure | Partial satisfaction |
| **Avoiding** | Trivial issue, cooling needed | Issues unresolved |
| **Accommodating** | Wrong, relationship > issue | Resentment risk |

### references/conversion-optimization.md

# Conversion Optimization Psychology

Evidence-based psychological principles for improving conversion rates at every funnel stage.

## Table of Contents

1. [Funnel Psychology](#funnel-psychology)
2. [Landing Page Psychology](#landing-page-psychology)
3. [Form Psychology](#form-psychology)
4. [Pricing Psychology](#pricing-psychology)
5. [CTA Psychology](#cta-psychology)
6. [Experimentation Framework](#experimentation-framework)

---

## Funnel Psychology

### Psychological State by Stage

| Stage | User Mindset | Primary Need | Key Metrics |
|-------|--------------|--------------|-------------|
| **Awareness** | Curious, skeptical | Relevance, credibility | Impressions, CTR |
| **Interest** | Engaged, evaluating | Understanding, value | Time on page, scroll |
| **Consideration** | Comparing, anxious | Trust, differentiation | Return visits, engagement |
| **Intent** | Ready, cautious | Risk reduction, clarity | Cart additions, form starts |
| **Conversion** | Committed, vulnerable | Confidence, simplicity | Completion rate |
| **Retention** | Satisfied/unsatisfied | Confirmation, support | NPS, churn, repeat |

### Friction Types

| Type | Description | Reduction Strategy |
|------|-------------|-------------------|
| **Cognitive** | Thinking required | Simplify, chunk, default |
| **Emotional** | Fear, uncertainty | Social proof, guarantees |
| **Physical** | Actions required | Fewer steps, auto-fill |
| **Social** | Judgment concerns | Privacy, anonymity options |

### Micro-Conversions

Build momentum with small wins:

| Micro-Conversion | Psychological Purpose |
|------------------|----------------------|
| Email signup | Commitment, relationship start |
| Content download | Reciprocity, value exchange |
| Free trial start | Endowment, sunk cost |
| Add to cart | Mental ownership |
| Account creation | Identity commitment |

---

## Landing Page Psychology

### Above-the-Fold Priorities

| Element | Purpose | Psychology |
|---------|---------|------------|
| **Headline** | Promise + relevance | Value proposition clarity |
| **Subhead** | Elaboration | Specificity builds trust |
| **Hero image** | Emotional connection | Visualization of outcome |
| **CTA** | Action clarity | Clear next step |
| **Social proof** | Trust signal | Reduce uncertainty |

### Visual Hierarchy

**Attention flow (F-pattern/Z-pattern):**
1. Headline (top-left)
2. Image (top-right or center)
3. Key benefits (scanning down-left)
4. CTA (prominent, repeated)

### Cognitive Fluency

Easy to process = perceived as better/truer:

| Element | Fluency Factor |
|---------|----------------|
| **Font** | Simple, readable (16px+ body) |
| **Contrast** | High contrast text |
| **White space** | Reduces cognitive load |
| **Language** | 6th-8th grade reading level |
| **Layout** | Predictable, conventional |

### Trust Builders

| Trust Element | Placement | Psychology |
|---------------|-----------|------------|
| **Logos** | Below fold, above CTA | Authority, social proof |
| **Testimonials** | Throughout | Social proof, specificity |
| **Numbers** | Early | Credibility (specific > round) |
| **Guarantees** | Near CTA | Risk reversal |
| **Security badges** | Checkout | Safety assurance |

### Objection Handling

| Objection | Handling Strategy | Element |
|-----------|-------------------|---------|
| "Is this right for me?" | Specificity, segments | Persona targeting |
| "Will it work?" | Proof, results | Case studies, data |
| "Can I trust them?" | Credibility | Reviews, credentials |
| "Is it worth the price?" | Value framing | ROI, comparison |
| "What if it doesn't work?" | Risk reversal | Guarantee, refund |
| "Why now?" | Urgency (real) | Limited offer, consequences |

---

## Form Psychology

### Form Length Paradox

| Form Length | Effect | When to Use |
|-------------|--------|-------------|
| **Short (1-3 fields)** | Higher completion | Low-commitment offers |
| **Medium (4-7 fields)** | Balanced | Qualified leads |
| **Long (8+ fields)** | Lower completion, higher quality | High-value offers |

### Field Optimization

| Principle | Description | Implementation |
|-----------|-------------|----------------|
| **Minimal fields** | Only ask what's necessary | Remove or defer fields |
| **Logical order** | Match mental model | Name → email → details |
| **Single column** | Easier scanning | Avoid side-by-side fields |
| **Clear labels** | Reduce ambiguity | Above field, not inside |
| **Progressive disclosure** | Show relevant fields | Conditional logic |
| **Smart defaults** | Reduce decisions | Pre-fill when possible |

### Error Handling

| Practice | Psychology |
|----------|------------|
| Inline validation | Immediate feedback, flow |
| Constructive errors | Guidance, not blame |
| Preserve input | Respect user effort |
| Clear recovery | Path forward obvious |

### Multi-Step Forms

| Benefit | Mechanism |
|---------|-----------|
| Commitment | Foot-in-the-door, sunk cost |
| Progress visibility | Motivation, completion drive |
| Reduced overwhelm | Chunking, cognitive load |
| Qualification | Get easy info first |

**Progress indicators**: Show completion % or steps; increases completion 20-30%.

---

## Pricing Psychology

### Price Perception

| Technique | Description | Example |
|-----------|-------------|---------|
| **Charm pricing** | End in 9 or 7 | $49 vs $50 |
| **Precise pricing** | Specific numbers | $247 vs $250 |
| **Anchoring** | Show higher first | ~~$500~~ $297 |
| **Decoy effect** | Make target option obvious | 3-tier with inferior middle |
| **Bundle** | Package value | "Everything you need" |
| **Per-unit** | Smaller numbers | "$1.50/day" vs "$45/month" |

### Price Presentation

| Element | Best Practice |
|---------|---------------|
| **Font size** | Smaller price = less painful |
| **Currency** | Symbol reduces pain ($) vs spelled out |
| **Decimals** | Remove for premium feel |
| **Comparison** | Show what else costs same |
| **Value stack** | List everything included |

### Pricing Page Structure

| Element | Purpose |
|---------|---------|
| **Social proof** | Pre-frame value |
| **3 tiers** | Choice architecture |
| **Recommended highlight** | Guide decision |
| **Feature comparison** | Clear differentiation |
| **FAQ** | Objection handling |
| **Guarantee** | Risk reversal |

### Decoy Pricing Example

```
Basic: $9/mo   │  Pro: $29/mo        │  Premium: $49/mo
5 features     │  15 features        │  All features
               │  ← Most Popular →   │
               │  (Clear best value) │
```

Make the target tier obviously superior to an inferior option.

---

## CTA Psychology

### CTA Copy Principles

| Principle | Bad Example | Good Example |
|-----------|-------------|--------------|
| **Action-oriented** | "Submit" | "Get My Free Guide" |
| **Benefit-focused** | "Sign Up" | "Start Saving Time" |
| **First-person** | "Get Your Trial" | "Start My Free Trial" |
| **Specific** | "Continue" | "Continue to Checkout" |
| **Low commitment** | "Buy Now" | "Try Risk-Free" |

### CTA Design

| Element | Best Practice | Psychology |
|---------|---------------|------------|
| **Color** | Contrast with page | Visual pop, attention |
| **Size** | Large enough to notice | Importance signal |
| **Shape** | Rounded corners | Friendlier, approachable |
| **White space** | Breathing room around | Focus, clarity |
| **Position** | Multiple placements | Capture at different points |

### Reducing CTA Anxiety

| Anxiety Reducer | Example |
|-----------------|---------|
| **No credit card** | "Start free—no credit card required" |
| **Instant access** | "Get instant access" |
| **Cancel anytime** | "Cancel anytime, no questions" |
| **Privacy** | "We'll never share your email" |
| **Time estimate** | "Takes 2 minutes" |

### CTA Hierarchy

| CTA Type | Purpose | Design |
|----------|---------|--------|
| **Primary** | Main conversion | Prominent, bold |
| **Secondary** | Alternative path | Outline, less prominent |
| **Tertiary** | Support actions | Text link |

---

## Experimentation Framework

### Hypothesis Structure

**If we [change X], then [metric Y] will [increase/decrease] because [psychology Z].**

| Component | Description | Example |
|-----------|-------------|---------|
| **Change** | What you're testing | "Add social proof near CTA" |
| **Metric** | What you're measuring | "Click-through rate" |
| **Direction** | Expected effect | "Increase by 15%" |
| **Mechanism** | Why it should work | "Reduces purchase anxiety" |

### Prioritization Framework (PIE)

| Factor | Description | Score 1-10 |
|--------|-------------|------------|
| **Potential** | How much improvement possible | Impact size |
| **Importance** | How much traffic/value | Business value |
| **Ease** | How easy to implement | Development effort |

**Priority = (P + I + E) / 3**

### Test Types

| Type | Use Case | Requirements |
|------|----------|--------------|
| **A/B** | Single variable | Statistical significance |
| **Multivariate** | Multiple variables | High traffic |
| **Split URL** | Different pages | Separate URLs |
| **Personalization** | Segment targeting | Segment data |

### Statistical Considerations

| Factor | Guidance |
|--------|----------|
| **Sample size** | Calculate before test |
| **Duration** | Full business cycle (7+ days) |
| **Confidence** | 95% minimum |
| **Effect size** | Minimum detectable effect |
| **Segments** | Pre-define, don't p-hack |

### Common Testing Mistakes

| Mistake | Problem | Solution |
|---------|---------|----------|
| **Stopping early** | False positives | Pre-set duration |
| **Too many variants** | Diluted traffic | Max 3-4 variants |
| **Testing everything** | Noise | Prioritize high-impact |
| **Ignoring segments** | Hidden effects | Segment analysis |
| **No hypothesis** | No learning | Document reasoning |

### Learning Documentation

| Element | Content |
|---------|---------|
| **Hypothesis** | What we believed |
| **Methodology** | How we tested |
| **Results** | What happened |
| **Insights** | What we learned |
| **Next steps** | What to test next |

### references/creativity-psychology.md

# Creativity Psychology

Understanding and fostering creative thinking and innovation.

## Table of Contents

1. [Creative Cognition](#creative-cognition)
2. [Creative Process](#creative-process)
3. [Environmental Factors](#environmental-factors)
4. [Techniques & Methods](#techniques--methods)
5. [Blocks & Barriers](#blocks--barriers)

---

## Creative Cognition

### Divergent vs Convergent Thinking

| Type | Description | When to Use |
|------|-------------|-------------|
| **Divergent** | Generate many ideas | Ideation, brainstorming |
| **Convergent** | Evaluate and select | Decision, refinement |

### Components of Creativity

| Component | Description | Development |
|-----------|-------------|-------------|
| **Fluency** | Number of ideas | Practice generation |
| **Flexibility** | Variety of categories | Cross-domain exposure |
| **Originality** | Uniqueness | Challenge assumptions |
| **Elaboration** | Detail and development | Build on ideas |

### Creative Thinking Modes

| Mode | Brain State | Characterized By |
|------|-------------|------------------|
| **Focused** | Task-positive network | Deliberate, analytical |
| **Diffuse** | Default mode network | Associative, wandering |
| **Flow** | Balanced networks | Effortless, absorbed |

### Incubation Effect

Stepping away from a problem leads to insight:

| Phase | Duration | Activity |
|-------|----------|----------|
| Preparation | Variable | Deep engagement with problem |
| Incubation | Minutes to days | Unrelated activity |
| Illumination | Sudden | Insight appears |
| Verification | Variable | Test and refine |

---

## Creative Process

### Wallas Model

| Stage | Description | Tips |
|-------|-------------|------|
| **Preparation** | Gather information, immerse | Deep research, diverse inputs |
| **Incubation** | Unconscious processing | Walk, shower, sleep |
| **Illumination** | Aha moment | Capture immediately |
| **Verification** | Evaluate and refine | Critical analysis |

### Design Thinking Process

| Stage | Focus | Methods |
|-------|-------|---------|
| **Empathize** | Understand user needs | Interviews, observation |
| **Define** | Frame the problem | Problem statements, POV |
| **Ideate** | Generate solutions | Brainstorming, sketching |
| **Prototype** | Make ideas tangible | Quick builds, mockups |
| **Test** | Get feedback | User testing, iteration |

### Creative Problem-Solving (CPS)

| Phase | Questions |
|-------|-----------|
| **Clarify** | What is the challenge? |
| **Ideate** | What are all possible solutions? |
| **Develop** | How can we strengthen the best ideas? |
| **Implement** | What is the action plan? |

---

## Environmental Factors

### Physical Environment

| Factor | Creative Environment |
|--------|---------------------|
| **Space** | Open, flexible, varied |
| **Color** | Blue (calm, open); green (growth) |
| **Lighting** | Natural light, adjustable |
| **Sound** | Moderate ambient noise (~70 dB) |
| **Temperature** | Comfortable, slightly warm |
| **Nature** | Plants, natural elements |

### Psychological Environment

| Factor | Impact | Creation |
|--------|--------|----------|
| **Psychological safety** | Essential | No judgment, failure okay |
| **Autonomy** | High | Choice in approach |
| **Time** | Moderate pressure | Not too tight, not too loose |
| **Playfulness** | Beneficial | Humor, experimentation |
| **Diversity** | Valuable | Different perspectives |

### Optimal Challenge

| Challenge Level | Effect |
|-----------------|--------|
| Too easy | Boredom, no growth |
| Optimal | Flow, creativity |
| Too hard | Anxiety, blocks |

### Team Creativity

| Factor | Effect |
|--------|--------|
| Diversity | More perspectives, more ideas |
| Trust | Willing to take risks |
| Conflict (task) | Stimulates thinking |
| Conflict (relationship) | Harmful |
| Size | 4-6 optimal for brainstorming |

---

## Techniques & Methods

### Brainstorming Rules

| Rule | Purpose |
|------|---------|
| Defer judgment | No criticism during ideation |
| Go for quantity | More ideas = more options |
| Build on ideas | "Yes, and..." not "no, but" |
| Encourage wild ideas | Unusual often leads to novel |

### Ideation Techniques

| Technique | Description | Use When |
|-----------|-------------|----------|
| **Mind mapping** | Visual association | Exploring connections |
| **SCAMPER** | Systematic modification | Improving existing |
| **Reverse brainstorming** | How to cause the problem | Breaking fixed thinking |
| **Random input** | Forced associations | Stuck on solutions |
| **Analogies** | Borrow from other domains | Need fresh perspective |
| **Six Thinking Hats** | Structured perspectives | Group exploration |
| **Worst possible idea** | Start with bad | Reducing fear |

### SCAMPER Framework

| Letter | Action | Questions |
|--------|--------|-----------|
| **S** | Substitute | What can be replaced? |
| **C** | Combine | What can be merged? |
| **A** | Adapt | What can be adjusted? |
| **M** | Modify/Magnify | What can be changed in scale? |
| **P** | Put to other use | What else can it do? |
| **E** | Eliminate | What can be removed? |
| **R** | Reverse/Rearrange | What if opposite/reordered? |

### Six Thinking Hats

| Hat | Focus | Questions |
|-----|-------|-----------|
| **White** | Facts | What do we know? |
| **Red** | Emotions | How do we feel? |
| **Black** | Caution | What could go wrong? |
| **Yellow** | Benefits | What's good about it? |
| **Green** | Creativity | What are new ideas? |
| **Blue** | Process | What's our approach? |

---

## Blocks & Barriers

### Types of Creative Blocks

| Block Type | Description | Overcome |
|------------|-------------|----------|
| **Perceptual** | Seeing what's expected | Change perspective, constraints |
| **Emotional** | Fear, anxiety, judgment | Psychological safety |
| **Cultural** | Social norms, traditions | Question assumptions |
| **Environmental** | Distractions, resources | Change setting, remove barriers |
| **Intellectual** | Wrong strategy, knowledge gaps | Learn, try different approach |
| **Expressive** | Can't communicate idea | Multiple media, collaboration |

### Overcoming Blocks

| Strategy | Application |
|----------|-------------|
| Change environment | New location, walk |
| Change medium | Draw instead of write |
| Set constraints | Paradoxically frees creativity |
| Take a break | Incubation effect |
| Collaborate | Fresh perspectives |
| Lower stakes | Prototype, experiment |
| Morning pages | Dump mental clutter |

### Fear and Creativity

| Fear | Effect | Mitigation |
|------|--------|------------|
| Failure | Risk avoidance | Celebrate attempts, small experiments |
| Judgment | Self-censoring | Safe space, anonymous ideation |
| Uncertainty | Paralysis | Embrace ambiguity, iterate |
| Imperfection | Never finishing | "Done is better than perfect" |

### Fixed vs Growth Mindset

| Fixed | Growth | Creative Impact |
|-------|--------|-----------------|
| "I'm not creative" | "Creativity is a skill" | Willingness to try |
| "Failure is bad" | "Failure is learning" | Risk-taking |
| "That's not my thing" | "I can learn this" | Cross-domain exploration |

---

## Creativity in Organizations

### Fostering Innovation Culture

| Element | Implementation |
|---------|----------------|
| **Time** | 20% time, innovation sprints |
| **Space** | Creative areas, collaboration zones |
| **Permission** | Explicit encouragement to experiment |
| **Recognition** | Celebrate attempts, not just successes |
| **Resources** | Tools, training, prototyping materials |

### Idea Management

| Stage | Process |
|-------|---------|
| Collection | Easy submission, no barriers |
| Evaluation | Transparent criteria, diverse evaluators |
| Development | Resources for promising ideas |
| Implementation | Clear pathway to action |
| Feedback | Recognition, learning |

### Measuring Creativity

| Metric | What It Measures |
|--------|------------------|
| Number of ideas | Volume/fluency |
| Idea diversity | Flexibility |
| Novelty rating | Originality |
| Implementation rate | Practical creativity |
| Impact metrics | Value created |

### references/customer-psychology.md

# Customer Psychology

Deep understanding of customer behavior, decision-making, and experience design.

## Table of Contents

1. [Decision-Making Process](#decision-making-process)
2. [Customer Emotions](#customer-emotions)
3. [Experience Psychology](#experience-psychology)
4. [Loyalty Psychology](#loyalty-psychology)
5. [Segment Psychology](#segment-psychology)

---

## Decision-Making Process

### Consumer Decision Journey

```
    ┌─────────────────────────────────────────────────┐
    │                LOYALTY LOOP                      │
    │        (Skip to consideration/purchase)         │
    │                                                 │
    │   ┌─────────┐    ┌─────────┐    ┌─────────┐   │
    │   │ Trigger │───→│Consider │───→│Evaluate │   │
    │   └─────────┘    └─────────┘    └────┬────┘   │
    │                                       │        │
    │                                       ↓        │
    │   ┌─────────┐    ┌─────────┐    ┌─────────┐   │
    │   │ Advocate│←───│Experience│←───│Purchase │   │
    │   └─────────┘    └─────────┘    └─────────┘   │
    │        │                                       │
    │        └───────────────────────────────────────┘
    │
    └─────────────────────────────────────────────────┘
```

### Trigger Types

| Type | Description | Marketing Response |
|------|-------------|-------------------|
| **Problem** | Pain point emerges | Problem awareness content |
| **Aspiration** | Goal or desire | Vision and transformation |
| **Life change** | Circumstances shift | Timely targeting |
| **Social** | Others' influence | Referral, social proof |
| **Marketing** | Exposure to message | Top-of-funnel campaigns |

### Consideration Set

How brands enter (and stay in) consideration:

| Factor | Description | Optimization |
|--------|-------------|--------------|
| **Awareness** | Know brand exists | Reach, frequency |
| **Relevance** | Fits the job | Positioning, targeting |
| **Familiarity** | Comfortable with brand | Consistency, exposure |
| **Salience** | Top of mind | Distinctive assets |

### Evaluation Criteria

| Criterion Type | Examples | Content Needs |
|----------------|----------|---------------|
| **Functional** | Features, performance | Specs, comparisons |
| **Experiential** | How it feels to use | Demos, trials, reviews |
| **Social** | What others think | Testimonials, UGC |
| **Financial** | Value for money | Pricing, ROI calculators |

---

## Customer Emotions

### Emotion in Decision-Making

**Somatic marker hypothesis**: Emotions guide decisions before logic.

| Role | Description | Implication |
|------|-------------|-------------|
| **Attention** | Emotion captures focus | Emotional hooks work |
| **Memory** | Emotional events remembered | Create emotional moments |
| **Preference** | Feelings inform choice | Brand affect matters |
| **Action** | Emotion drives behavior | Motivate with emotion |

### Key Customer Emotions

| Emotion | Trigger | Marketing Application |
|---------|---------|----------------------|
| **Trust** | Reliability, transparency | Consistency, reviews |
| **Anticipation** | Expectation of good | Pre-launch, teasers |
| **Joy** | Delight, surprise | Exceed expectations |
| **Fear** | Risk, uncertainty | Acknowledge and address |
| **Anger** | Frustration, injustice | Responsive support |
| **Belonging** | Community, inclusion | Tribe building |
| **Pride** | Achievement, status | Recognition, exclusivity |

### Emotional Journey Mapping

| Stage | Typical Emotions | Design Response |
|-------|------------------|-----------------|
| **Awareness** | Curiosity, skepticism | Intrigue, credibility |
| **Consideration** | Interest, anxiety | Value, reassurance |
| **Purchase** | Excitement, doubt | Confidence, simplicity |
| **Onboarding** | Hope, confusion | Clarity, quick wins |
| **Usage** | Satisfaction, frustration | Support, guidance |
| **Advocacy** | Pride, gratitude | Recognition, rewards |

### Peak-End Rule (Kahneman)

Experience judged by **peak moment** + **ending**, not average.

| Implication | Application |
|-------------|-------------|
| Create positive peaks | Surprise and delight moments |
| End on high note | Exceptional off-boarding |
| Manage negative peaks | Swift recovery from failures |
| Compress negatives | Get pain over quickly |

---

## Experience Psychology

### Expectation Management

**Satisfaction = Perception - Expectation**

| Strategy | Description |
|----------|-------------|
| **Underpromise, overdeliver** | Set achievable expectations, exceed them |
| **Set clear expectations** | Transparency about what to expect |
| **Manage wait psychology** | Occupied time feels shorter |
| **Progress indicators** | Uncertainty reduction |

### Waiting Psychology

| Principle | Description |
|-----------|-------------|
| **Occupied time feels shorter** | Engage during waits |
| **Anxiety makes waits longer** | Reduce uncertainty |
| **Uncertain waits feel longer** | Provide time estimates |
| **Explained waits feel shorter** | Tell them why |
| **Unfair waits feel longer** | Demonstrate fairness |
| **Solo waits feel longer** | Social engagement helps |

### Effort Paradox

Sometimes more effort = more value:

| Effect | Description | Application |
|--------|-------------|-------------|
| **IKEA effect** | We value what we build | Customization, participation |
| **Effort heuristic** | More effort = more quality | Show the work |
| **Labor illusion** | Visible effort increases value | Display processing |

### Choice Paradox

| # of Options | Effect |
|--------------|--------|
| 1 | No agency, resentment possible |
| 2-3 | Clear decision, confident |
| 4-6 | Manageable, slight overwhelm |
| 7+ | Paralysis, regret, dissatisfaction |

**Solution**: Curate, categorize, recommend.

---

## Loyalty Psychology

### Loyalty Drivers

| Driver | Description | Cultivation |
|--------|-------------|-------------|
| **Satisfaction** | Met expectations | Quality, reliability |
| **Switching costs** | Effort to change | Integration, data |
| **Emotional bond** | Affective attachment | Brand personality |
| **Identity** | Self-concept alignment | Community, values |
| **Habit** | Automatic behavior | Routine integration |

### Loyalty Types

| Type | Basis | Durability |
|------|-------|------------|
| **Behavioral** | Repeat purchase | Low (convenience) |
| **Attitudinal** | Positive feelings | Medium (preference) |
| **Cognitive** | Conscious choice | Medium-High (decision) |
| **Action** | Commitment despite obstacles | High (true loyalty) |

### Customer Lifecycle Value

| Stage | Psychology | Strategy |
|-------|------------|----------|
| **Acquisition** | First impression | Exceed expectations |
| **Activation** | First value | Quick win, aha moment |
| **Retention** | Continued value | Habit, engagement |
| **Revenue** | Expanded value | Cross-sell, upsell |
| **Referral** | Advocacy | Recognition, rewards |

### Churn Psychology

Why customers leave:

| Reason | Psychology | Prevention |
|--------|------------|------------|
| **Failure** | Unmet expectations | Quality, support |
| **Alternative** | Better option appeared | Differentiation |
| **Neglect** | Forgot value | Engagement, reminders |
| **Life change** | Circumstances changed | Adapt offering |
| **Relationship** | Poor experience | Service recovery |

### Win-Back Psychology

| Timing | Approach |
|--------|----------|
| **Immediate** (0-30 days) | Understand why, address issue |
| **Recent** (30-90 days) | Remind of value, incentivize |
| **Lapsed** (90-365 days) | What's new, fresh start |
| **Long-term** (365+ days) | Re-introduction, strong offer |

---

## Segment Psychology

### Adoption Curve Psychology

| Segment | Characteristics | Appeal |
|---------|-----------------|--------|
| **Innovators** (2.5%) | Risk-tolerant, curious | New, exclusive, first |
| **Early Adopters** (13.5%) | Opinion leaders, vision | Transformation, status |
| **Early Majority** (34%) | Pragmatic, deliberate | Proof, reliability |
| **Late Majority** (34%) | Skeptical, conservative | Standards, low risk |
| **Laggards** (16%) | Traditional, resistant | Necessity, no choice |

### Generational Considerations

| Generation | Key Values | Communication |
|------------|------------|---------------|
| **Gen Z** (1997-2012) | Authenticity, diversity, digital native | Visual, short-form, values-driven |
| **Millennials** (1981-1996) | Experience, purpose, flexibility | Mobile, social proof, convenience |
| **Gen X** (1965-1980) | Independence, skepticism, work-life | Direct, value-focused, email |
| **Boomers** (1946-1964) | Quality, loyalty, expertise | Detailed, phone/email, respect |

**Caution**: Avoid stereotyping; these are tendencies, not rules.

### B2B Psychology

| Difference | Implication |
|------------|-------------|
| **Multiple stakeholders** | Address each persona |
| **Longer cycles** | Nurture over time |
| **Higher stakes** | Risk mitigation crucial |
| **Rational justification** | Logic + emotion |
| **Relationship-heavy** | Trust-building essential |

### B2B Buying Committee

| Role | Psychology | Content Needs |
|------|------------|---------------|
| **Champion** | Advocates internally | Ammunition, support |
| **Decision Maker** | Approves budget | ROI, strategic fit |
| **Influencer** | Shapes opinion | Expertise, peer validation |
| **User** | Uses daily | Usability, support |
| **Blocker** | Raises objections | Risk mitigation |

---

## Research Methods

### Qualitative Methods

| Method | Use Case | Insights |
|--------|----------|----------|
| **Interviews** | Deep understanding | Motivations, pain points |
| **Focus groups** | Group dynamics | Social influence, language |
| **Usability testing** | Behavior observation | Friction, confusion |
| **Diary studies** | Longitudinal behavior | Context, habits |
| **Ethnography** | Natural context | Unspoken behaviors |

### Quantitative Methods

| Method | Use Case | Insights |
|--------|----------|----------|
| **Surveys** | Broad patterns | Attitudes, preferences |
| **A/B testing** | Behavior causation | What works |
| **Analytics** | Actual behavior | What people do |
| **Cohort analysis** | Segment patterns | Lifecycle insights |
| **NPS/CSAT** | Satisfaction tracking | Health metrics |

### Jobs-to-Be-Done Interview Questions

| Question | Purpose |
|----------|---------|
| "Walk me through the last time you..." | Actual behavior |
| "What triggered you to look for a solution?" | Push factors |
| "What did you hope would change?" | Pull factors |
| "What concerns did you have?" | Anxieties |
| "What would have made this easier?" | Friction |

### references/emotional-intelligence.md

# Emotional Intelligence

Frameworks for understanding, managing, and designing for emotions.

## Table of Contents

1. [EQ Framework](#eq-framework)
2. [Emotional Regulation](#emotional-regulation)
3. [Empathy Design](#empathy-design)
4. [Emotions in Decision-Making](#emotions-in-decision-making)
5. [Emotional Triggers](#emotional-triggers)

---

## EQ Framework

### Goleman's Five Components

| Component | Description | Application |
|-----------|-------------|-------------|
| **Self-Awareness** | Recognizing own emotions | Honest self-assessment |
| **Self-Regulation** | Managing emotions and impulses | Thoughtful responses |
| **Motivation** | Internal drive beyond rewards | Persistence, optimism |
| **Empathy** | Understanding others' emotions | Customer understanding |
| **Social Skills** | Managing relationships | Communication, influence |

### EQ in Business Contexts

| Context | EQ Application |
|---------|----------------|
| Leadership | Inspire, motivate, navigate conflict |
| Sales | Read customer emotions, build rapport |
| Customer service | De-escalation, empathy, resolution |
| Marketing | Emotional resonance, authenticity |
| Product design | User emotional journey |

### Developing EQ

| Component | Development Strategy |
|-----------|---------------------|
| Self-awareness | Reflection, feedback, journaling |
| Self-regulation | Pause before reacting, stress management |
| Motivation | Goal clarity, intrinsic rewards focus |
| Empathy | Active listening, perspective-taking |
| Social skills | Practice, feedback, observation |

---

## Emotional Regulation

### Strategies (Gross Model)

| Strategy | Timing | Description | Effectiveness |
|----------|--------|-------------|---------------|
| **Situation selection** | Early | Avoid/approach situations | High (preventive) |
| **Situation modification** | Early | Change the situation | High |
| **Attention deployment** | Middle | Focus on different aspects | Medium |
| **Cognitive reappraisal** | Middle | Reframe meaning | High (sustainable) |
| **Response modulation** | Late | Suppress/express | Low (costly) |

### Reappraisal Techniques

| Technique | Description | Example |
|-----------|-------------|---------|
| **Reframing** | Change interpretation | "Challenge, not threat" |
| **Distancing** | Psychological distance | "How will I view this in 5 years?" |
| **Normalizing** | Common experience | "Everyone struggles with this" |
| **Benefit finding** | Find positive | "What can I learn?" |
| **Acceptance** | Allow without judgment | "This is uncomfortable, and that's okay" |

### Emotional Granularity

More specific emotion labels = better regulation:

| Vague | Granular |
|-------|----------|
| Bad | Frustrated, disappointed, anxious, sad |
| Good | Excited, content, proud, grateful |
| Angry | Irritated, resentful, indignant, furious |

**Application**: Design feedback systems with nuanced emotion options.

---

## Empathy Design

### Types of Empathy

| Type | Description | Design Application |
|------|-------------|-------------------|
| **Cognitive** | Understanding perspective | User research, personas |
| **Emotional** | Feeling with someone | Emotional journey mapping |
| **Compassionate** | Understanding + action | Solution design |

### Empathy Mapping

| Quadrant | Question |
|----------|----------|
| **Says** | What do they say out loud? |
| **Thinks** | What might they be thinking? |
| **Does** | What actions do they take? |
| **Feels** | What emotions are present? |

### Emotional Journey Mapping

| Stage | Emotional State | Design Response |
|-------|-----------------|-----------------|
| Awareness | Curious/skeptical | Intrigue, credibility |
| Consideration | Interest/anxiety | Value, reassurance |
| Decision | Excited/fearful | Confidence, simplicity |
| Onboarding | Hopeful/confused | Clarity, quick wins |
| Usage | Satisfied/frustrated | Support, delight |
| Loyalty | Connected/indifferent | Recognition, community |

### Designing for Emotional States

| User State | Design Need |
|------------|-------------|
| **Stressed** | Calm, clear, no complexity |
| **Confused** | Simple, guided, supportive |
| **Frustrated** | Acknowledge, help, escalation path |
| **Excited** | Channel energy, clear next steps |
| **Anxious** | Reassurance, control, transparency |
| **Bored** | Engagement, variety, gamification |

---

## Emotions in Decision-Making

### Affect Heuristic

Feelings guide judgments before logic:

| If Feeling | Then Judgment |
|------------|---------------|
| Positive affect | Lower risk, higher benefit |
| Negative affect | Higher risk, lower benefit |

**Implication**: First impression emotional tone shapes all subsequent evaluation.

### Somatic Markers (Damasio)

Body signals guide decisions:
- Gut feelings are processed experience
- Damage to emotional brain impairs decisions
- Pure rationality is insufficient

**Application**: Design experiences that feel right, not just logical.

### Hot vs Cold States

| State | Decision Quality | Design Response |
|-------|------------------|-----------------|
| **Hot** (emotional) | Impulsive, present-focused | Cooling-off periods, reminders |
| **Cold** (rational) | Planned, future-focused | Standard decision support |

### Emotional Influences on Buying

| Emotion | Buying Behavior | Ethical Consideration |
|---------|-----------------|----------------------|
| Fear | Impulsive safety purchases | Don't exploit |
| Joy | Celebratory spending | Appropriate occasions |
| Sadness | Comfort purchases | Don't exploit |
| Anger | Impulsive, revenge spending | Don't trigger |
| Guilt | Compensatory purchases | Don't manipulate |

---

## Emotional Triggers

### Plutchik's Emotion Wheel

Core emotions and their opposites:

| Emotion | Opposite | Combined = |
|---------|----------|------------|
| Joy | Sadness | Sentimentality (joy + sadness) |
| Trust | Disgust | Submission (trust + fear) |
| Fear | Anger | Awe (fear + surprise) |
| Surprise | Anticipation | Disappointment (surprise + sadness) |

### Positive Emotion Triggers

| Trigger | Emotion | Application |
|---------|---------|-------------|
| Accomplishment | Pride | Progress, milestones |
| Connection | Belonging | Community, shared identity |
| Novelty | Excitement | New features, updates |
| Understanding | Satisfaction | Clear explanations |
| Recognition | Validation | Personalization, acknowledgment |
| Control | Confidence | Options, customization |

### Negative Emotion Management

| Emotion | Trigger | Prevention |
|---------|---------|------------|
| Frustration | Blocked goals | Clear paths, help |
| Anxiety | Uncertainty | Transparency, progress |
| Disappointment | Unmet expectations | Accurate promises |
| Regret | Poor decisions | Good guidance, undo |
| Anger | Perceived unfairness | Fair policies, explanation |

### Emotional Contagion

Emotions spread through:
- Facial expressions
- Tone of voice
- Written language
- Visual design

**Application**: Positive brand voice creates positive user emotions.

---

## Measuring Emotions

### Self-Report Methods

| Method | Best For |
|--------|----------|
| Single-item scales | Quick pulse checks |
| PANAS (Positive/Negative Affect) | Comprehensive assessment |
| Emotion wheels | Granular identification |
| Semantic differential | Detailed attribute rating |

### Behavioral Indicators

| Behavior | Possible Emotion |
|----------|------------------|
| Rapid clicking/scrolling | Frustration, impatience |
| Abandonment | Confusion, frustration |
| Return visits | Interest, consideration |
| Sharing | Delight, trust |
| Support contact | Frustration (usually) |

### Physiological Measures

| Measure | Indicates |
|---------|-----------|
| Heart rate variability | Stress, arousal |
| Skin conductance | Emotional intensity |
| Facial expression | Specific emotions |
| Eye tracking | Attention, interest |

**Note**: Use ethically with consent; focus on improving experience.

### references/learning-development.md

# Learning & Developmental Psychology

Comprehensive guide to age-appropriate learning design based on cognitive science, developmental psychology, and educational research.

## Table of Contents

1. [Universal Learning Principles](#universal-learning-principles)
2. [Memory Systems](#memory-systems)
3. [Age-Specific Development](#age-specific-development)
4. [Cognitive Load Theory](#cognitive-load-theory)
5. [Learning Transfer](#learning-transfer)

---

## Universal Learning Principles

These principles apply across all ages with age-appropriate modifications.

### The Big Six (Evidence-Based)

| Principle | Mechanism | Application |
|-----------|-----------|-------------|
| **Spacing** | Distributed practice strengthens retrieval pathways | Short sessions over days > cramming |
| **Retrieval Practice** | Testing strengthens memory more than re-reading | Quiz yourself, not just review |
| **Interleaving** | Mixing topics improves discrimination | Alternate related skills |
| **Elaboration** | Connecting to prior knowledge deepens encoding | Ask "how" and "why" |
| **Concrete Examples** | Abstract→concrete→abstract cycle | Start with specific instances |
| **Dual Coding** | Verbal + visual encoding strengthens memory | Combine words with diagrams |

### Desirable Difficulties

Counterintuitive: making learning harder improves retention.

| Difficulty | Why It Works | Implementation |
|------------|--------------|----------------|
| Spacing gaps | Forces reconstruction | Increase intervals progressively |
| Interleaving | Requires discrimination | Mix problem types |
| Generation | Active > passive | Produce before consuming |
| Variation | Builds flexible knowledge | Change contexts and examples |

**Caution**: Only effective when learner can succeed ~80% of time. Excessive difficulty causes disengagement.

---

## Memory Systems

### Working Memory

- **Capacity**: 4±1 chunks (Miller's law revised)
- **Duration**: ~20 seconds without rehearsal
- **Bottleneck**: Primary constraint on learning rate

**Optimization Strategies:**
1. Chunk information (group related items)
2. Reduce extraneous load (clear instructions)
3. Build schemas (organized knowledge structures)
4. Automate basics (free capacity for complex tasks)

### Long-Term Memory

| Type | Description | Example | Encoding Strategy |
|------|-------------|---------|-------------------|
| **Episodic** | Personal experiences | "When I debugged that error" | Emotional engagement, context |
| **Semantic** | Facts and concepts | "Arrays are zero-indexed" | Elaboration, connection |
| **Procedural** | How to do things | Typing, riding a bike | Repetition with feedback |

### Encoding Specificity

Memory retrieval is context-dependent:
- **State-dependent**: Learn in similar mental state to test
- **Context-dependent**: Environmental cues aid recall
- **Mood-congruent**: Emotional state affects retrieval

**Implication**: Practice in varied contexts for robust learning.

### Forgetting Curve (Ebbinghaus)

Without review, retention drops rapidly:
- 1 hour: ~55% retained
- 1 day: ~33% retained
- 1 week: ~25% retained
- 1 month: ~21% retained

**Spacing Schedule (Optimal Review Intervals):**

| Review # | Interval | Cumulative |
|----------|----------|------------|
| 1 | 1 day | Day 1 |
| 2 | 3 days | Day 4 |
| 3 | 7 days | Day 11 |
| 4 | 14 days | Day 25 |
| 5 | 30 days | Day 55 |

---

## Age-Specific Development

### Ages 3-6: Early Childhood

**Cognitive Stage**: Preoperational (Piaget)
- Symbolic thinking emerges
- Egocentric perspective
- Limited logical reasoning
- Magical thinking common

**Learning Characteristics:**
| Strength | Limitation | Design Implication |
|----------|------------|-------------------|
| High neuroplasticity | Short attention (~2-5 min/year age) | Micro-sessions |
| Language acquisition window | Abstract concepts difficult | Concrete, sensory |
| Play-based motivation | Limited metacognition | External structure |
| Imitation learning | Can't separate fantasy/reality | Stories, role-play |

**Recommended Approaches:**
- **Session length**: 10-20 minutes maximum
- **Method**: Multisensory, movement-based, narrative-embedded
- **Practice**: High repetition with variation (songs, games)
- **Feedback**: Immediate, positive, process-focused
- **Support**: Adult scaffolding essential; gradual release

**Language Learning (Critical Period):**
- Phoneme discrimination peaks at 6-8 months
- Grammar acquisition most efficient before age 7
- Accent acquisition best before age 12
- Immersion and consistent exposure most effective

### Ages 7-12: Middle Childhood

**Cognitive Stage**: Concrete Operational (Piaget)
- Logical thinking with concrete objects
- Conservation understanding
- Classification and seriation
- Declining egocentrism

**Learning Characteristics:**
| Strength | Limitation | Design Implication |
|----------|------------|-------------------|
| Growing working memory | Abstract still challenging | Concrete→abstract bridge |
| Metacognition emerging | Self-regulation developing | Explicit strategy teaching |
| Peer influence growing | Comparison sensitivity | Mastery over performance goals |
| Intrinsic curiosity high | Attention still limited | Varied, engaging activities |

**Recommended Approaches:**
- **Session length**: 20-40 minutes with breaks
- **Method**: Guided discovery, visual aids, hands-on practice
- **Practice**: Deliberate practice with clear criteria; gamification effective
- **Feedback**: Specific, effort-focused, growth mindset framing
- **Support**: Gradual release of responsibility; peer collaboration

**Skill Acquisition Tips:**
- **Coding**: Visual programming (Scratch), immediate feedback, project-based
- **Math**: Manipulatives→pictures→symbols progression
- **Languages**: Structured input, games, music, limited grammar focus

### Ages 13-17: Adolescence

**Cognitive Stage**: Formal Operational (emerging)
- Abstract reasoning developing
- Hypothetical thinking
- Metacognition maturing
- Identity formation central

**Neurological Context:**
- Prefrontal cortex still developing (executive function)
- Limbic system highly active (emotional intensity)
- Dopamine sensitivity heightened (reward-seeking)
- Sleep phase delayed (circadian shift)

**Learning Characteristics:**
| Strength | Limitation | Design Implication |
|----------|------------|-------------------|
| Abstract capability growing | Emotional volatility | Relevance and autonomy |
| Identity exploration | Risk-taking tendency | Safe failure environments |
| Peer influence peaks | Authority resistance | Peer learning structures |
| Future orientation emerging | Present bias still strong | Near-term milestones |

**Recommended Approaches:**
- **Session length**: 45-90 minutes with autonomy
- **Method**: Project-based, real-world applications, choice in approach
- **Practice**: Self-directed with checkpoints; mastery-based progression
- **Feedback**: Peer feedback valued; specific and actionable
- **Support**: Coach/mentor role; respect autonomy while providing structure

**Motivation Keys:**
1. **Autonomy**: Choice in how, when, what to learn
2. **Relevance**: Clear connection to goals and identity
3. **Mastery**: Visible progress and competence building
4. **Belonging**: Peer community and social learning

### Ages 18-25: Emerging Adulthood

**Cognitive Stage**: Post-formal (Perry, King & Kitchener)
- Dialectical thinking
- Contextual relativism
- Peak processing speed
- Crystallized intelligence growing

**Learning Characteristics:**
| Strength | Limitation | Design Implication |
|----------|------------|-------------------|
| Peak working memory | Overconfidence possible | Challenge with support |
| Self-directed capable | Competing priorities | Efficiency-focused |
| Abstract mastery | May lack experience base | Theory + application |
| Identity consolidating | Decision paralysis | Clear pathways |

**Recommended Approaches:**
- **Session length**: Flexible; deep work blocks (90-120 min)
- **Method**: Deliberate practice, expert modeling, case studies
- **Practice**: At edge of ability; immediate application
- **Feedback**: Expert feedback highly valued; peer critique
- **Support**: Mentorship, clear criteria, resource access

**Expertise Development:**
- 10,000 hours myth: Quality > quantity
- Deliberate practice requirements:
  1. Specific goals
  2. Full concentration
  3. Immediate feedback
  4. Repetition with refinement

### Ages 26-64: Adulthood

**Cognitive Context:**
- Processing speed gradual decline (~1%/year after 30)
- Crystallized intelligence grows
- Working memory slight decline
- Expertise effects dominate

**Learning Characteristics:**
| Strength | Limitation | Design Implication |
|----------|------------|-------------------|
| Rich prior knowledge | Interference effects | Connect to existing schemas |
| Clear goals usually | Time constraints | Efficiency paramount |
| Self-directed | May have fixed mindset | Growth mindset cultivation |
| Application focus | Patience for basics lower | Skip to application ASAP |

**Recommended Approaches:**
- **Session length**: 30-60 minutes; micro-learning for busy schedules
- **Method**: Problem-centered, immediate utility, leveraging experience
- **Practice**: Spaced, integrated into work; just-in-time learning
- **Feedback**: Self-assessment tools; peer networks
- **Support**: Respect autonomy; remove barriers; flexible pacing

**Andragogy Principles (Knowles):**
1. Self-concept: Adult learners are self-directing
2. Experience: Rich resource for learning
3. Readiness: Learn when relevant to life tasks
4. Orientation: Problem-centered, not subject-centered
5. Motivation: Internal drivers predominate

### Ages 65+: Older Adulthood

**Cognitive Context:**
- Processing speed continues decline
- Working memory more limited
- Crystallized intelligence maintained/growing
- Wisdom and pattern recognition peak

**Learning Characteristics:**
| Strength | Limitation | Design Implication |
|----------|------------|-------------------|
| Deep expertise | Speed/memory constraints | Leverage knowledge |
| Patience/persistence | Anxiety about ability | Confidence building |
| Intrinsic motivation | Sensory changes | Multimodal, clear |
| Wisdom/judgment | Technology barriers possible | Appropriate scaffolding |

**Recommended Approaches:**
- **Session length**: 20-45 minutes; more frequent breaks
- **Method**: Multimodal, self-paced, reduced time pressure
- **Practice**: Overlearning beneficial; distributed practice essential
- **Feedback**: Positive, patient, progress-focused
- **Support**: Explicit instruction; reduce cognitive load; social learning

**Compensation Strategies:**
- External memory aids (notes, checklists)
- Environmental support (reduce distractions)
- Expertise leverage (connect to known domains)
- Pacing control (self-regulated speed)

---

## Cognitive Load Theory

### Load Types

| Type | Definition | Management |
|------|------------|------------|
| **Intrinsic** | Inherent complexity of material | Sequence from simple to complex |
| **Extraneous** | Unnecessary cognitive demands | Eliminate; clear design |
| **Germane** | Effort toward schema construction | Maximize; productive struggle |

### Design Principles

1. **Worked Example Effect**: Show solved examples before practice
2. **Split Attention Effect**: Integrate related info spatially/temporally
3. **Redundancy Effect**: Remove unnecessary duplication
4. **Modality Effect**: Use audio + visual (not text + text)
5. **Element Interactivity**: High interactivity = simplify first

### Expertise Reversal

Techniques effective for novices can harm experts:
- Worked examples: Help novices, slow experts
- Guidance: Essential for novices, constraining for experts

**Implication**: Fade scaffolding as expertise grows.

---

## Learning Transfer

### Transfer Types

| Type | Description | Likelihood |
|------|-------------|------------|
| **Near** | Similar contexts | High |
| **Far** | Different contexts | Low without design |
| **Positive** | Prior learning helps | Depends on similarity |
| **Negative** | Prior learning interferes | Watch for misconceptions |

### Promoting Transfer

1. **Multiple contexts**: Practice in varied settings
2. **Abstract principles**: Extract underlying rules
3. **Comparison**: Explicitly compare cases
4. **Metacognition**: Reflect on when/how to apply
5. **Hugging**: Practice close to target context
6. **Bridging**: Explicitly connect domains

### Common Transfer Barriers

- Surface similarity focus (missing deep structure)
- Context-bound encoding
- Inert knowledge (known but not accessed)
- Fixed mindset about intelligence

### references/marketing-psychology.md

# Marketing Psychology

Evidence-based frameworks for ethical persuasion, customer understanding, and conversion optimization.

## Table of Contents

1. [JTBD](#jtbd)
2. [Behavioral Economics](#behavioral-econ)
3. [Persuasion Science](#persuasion)
4. [Messaging Frameworks](#messaging-frameworks)
5. [Dark Patterns (Avoid)](#dark-patterns)

---

## JTBD

### Jobs-to-Be-Done Framework

**Core principle**: People don't buy products; they hire them to do jobs.

### Job Types

| Type | Description | Example |
|------|-------------|---------|
| **Functional** | Practical task | "Help me track expenses" |
| **Emotional** | How I want to feel | "Feel in control of finances" |
| **Social** | How I want to be perceived | "Appear financially responsible" |

### Job Statement Formula

**When [situation], I want to [motivation], so I can [outcome].**

| Component | Description | Example |
|-----------|-------------|---------|
| Situation | Context, trigger | "When I receive my paycheck..." |
| Motivation | What they want to do | "...I want to allocate money wisely..." |
| Outcome | Desired end state | "...so I can save for my goals" |

### Forces Diagram

```
                    Push of Current Situation
                    (Problems, frustrations)
                              │
                              ↓
┌─────────────────────────────────────────────────────────┐
│                      SWITCH                              │
└─────────────────────────────────────────────────────────┘
                              ↑
                    Pull of New Solution
                    (Benefits, aspirations)

                    ────────────────────
                           vs
                    ────────────────────

                    Anxiety of New Solution    Habit of Current Situation
                    (What could go wrong)      (Familiar, comfortable)
```

**To drive adoption**: Increase push/pull; decrease anxiety/habit.

### Interview Questions (JTBD)

| Question | Purpose |
|----------|---------|
| "Walk me through the last time you..." | Uncover actual behavior |
| "What triggered you to look for a solution?" | Identify push |
| "What did you hope would be different?" | Identify pull |
| "What concerns did you have?" | Identify anxiety |
| "What were you doing before?" | Identify habit |

---

## Behavioral Econ

### Key Principles

| Principle | Description | Application |
|-----------|-------------|-------------|
| **Loss aversion** | Losses > gains (2x) | Frame as avoiding loss |
| **Anchoring** | First number influences | Set reference points |
| **Framing** | Context changes perception | Positive framing |
| **Status quo bias** | Prefer current state | Default to desired option |
| **Endowment effect** | Overvalue what we own | Free trials, ownership |
| **Scarcity** | Rare = valuable | Limited availability |
| **Social proof** | Follow others | Show popularity |
| **Reciprocity** | Return favors | Give value first |
| **Commitment** | Consistency with past | Small steps first |
| **Authority** | Trust experts | Credentials, endorsements |

### Prospect Theory (Kahneman & Tversky)

```
     Value
       │
       │    Gains
       │    ╱
       │   ╱
       │  ╱
───────┼──────────── Reference Point
       │╲
       │ ╲
       │  ╲
       │   ╲ Losses (steeper)
       │
```

**Implications:**
1. People evaluate outcomes relative to reference point
2. Loss curve is steeper than gain curve
3. Diminishing sensitivity to both gains and losses

### Choice Architecture

| Element | Description | Example |
|---------|-------------|---------|
| **Defaults** | Pre-selected options | Opt-in vs opt-out |
| **Number of options** | Paradox of choice | 3-5 options optimal |
| **Order** | First/last bias | Position featured option |
| **Decoy** | Asymmetric dominance | Make target option look better |
| **Partitioning** | Break into categories | Organize by use case |

### Mental Accounting

People treat money differently based on mental categories:

| Account | Behavior | Application |
|---------|----------|-------------|
| Windfall gains | Spend more freely | "Use your bonus on..." |
| Budgeted funds | Spend within limits | "Fits in your X budget" |
| Pain of paying | Reduces pleasure | Pre-payment, bundling |

---

## Persuasion

### Cialdini's Principles (Updated)

| Principle | Mechanism | Ethical Application |
|-----------|-----------|---------------------|
| **Reciprocity** | Give before asking | Free value, content, trials |
| **Commitment** | Consistency drive | Small steps, public commitment |
| **Social Proof** | Follow the crowd | Testimonials, numbers, reviews |
| **Authority** | Trust experts | Credentials, research, media |
| **Liking** | Buy from friends | Relatability, similarity, humor |
| **Scarcity** | Want rare things | True limitations, exclusivity |
| **Unity** | In-group belonging | Shared identity, "we" language |

### Elaboration Likelihood Model

| Route | Conditions | Persuasion Strategy |
|-------|------------|---------------------|
| **Central** | High motivation + ability | Strong arguments, evidence |
| **Peripheral** | Low motivation or ability | Cues, heuristics, source credibility |

**Implication**: Match approach to audience engagement level.

### Narrative Persuasion

Stories persuade through:

| Mechanism | Description | Application |
|-----------|-------------|-------------|
| **Transportation** | Immersion in story | Reduce counterarguing |
| **Identification** | Connect with character | Customer-as-hero stories |
| **Emotion** | Affective engagement | Emotional arcs |
| **Modeling** | Behavioral examples | Show transformation |

### Trust Signals

| Signal | Purpose | Example |
|--------|---------|---------|
| **Social proof** | Others trust us | Reviews, testimonials, logos |
| **Authority** | Experts endorse us | Certifications, press, awards |
| **Risk reversal** | Nothing to lose | Guarantees, free trials |
| **Transparency** | Nothing hidden | Pricing, policies, team |
| **Consistency** | Reliable experience | Brand, design, messaging |

---

## Messaging Frameworks

### PAS (Problem-Agitate-Solution)

| Stage | Purpose | Example |
|-------|---------|---------|
| **Problem** | Identify pain point | "Struggling to remember what you learn?" |
| **Agitate** | Amplify the problem | "You spend hours studying, only to forget it all" |
| **Solution** | Present your answer | "Spaced repetition makes learning stick" |

### AIDA

| Stage | Goal | Tactics |
|-------|------|---------|
| **Attention** | Get noticed | Headlines, visuals, hooks |
| **Interest** | Engage | Benefits, relevance, curiosity |
| **Desire** | Create want | Social proof, transformation |
| **Action** | Get conversion | CTA, urgency, risk reversal |

### Before-After-Bridge

| Stage | Content |
|-------|---------|
| **Before** | Current painful state |
| **After** | Desired future state |
| **Bridge** | How your solution gets them there |

### StoryBrand (Miller)

| Element | Description | Example |
|---------|-------------|---------|
| **Character** | Customer is hero | "You want to..." |
| **Problem** | External, internal, philosophical | What's blocking them |
| **Guide** | You as mentor | Authority + empathy |
| **Plan** | Clear steps | "3 simple steps" |
| **Call to Action** | Direct ask | "Start free trial" |
| **Success** | Transformation | Happy ending |
| **Failure** | Stakes | What happens if they don't act |

### Messaging Hierarchy

| Level | Content | Purpose |
|-------|---------|---------|
| 1 | **Primary promise** | What you do for them |
| 2 | **Proof points** | Why believe it |
| 3 | **Differentiators** | Why choose you |
| 4 | **Risk reducers** | Why act now |

---

## Dark Patterns

### Patterns to AVOID

| Pattern | Description | Why Unethical |
|---------|-------------|---------------|
| **Forced continuity** | Auto-renew without clear notice | Deceptive |
| **Roach motel** | Easy to sign up, hard to cancel | Trapping |
| **Hidden costs** | Surprise fees at checkout | Deceptive |
| **Confirmshaming** | Guilt-trip for declining | Manipulative |
| **Disguised ads** | Ads that look like content | Deceptive |
| **Trick questions** | Confusing opt-in/out language | Manipulative |
| **Bait and switch** | Promise one thing, deliver another | Deceptive |
| **Friend spam** | Post without clear consent | Violates trust |
| **Privacy zuckering** | Confusing privacy settings | Exploitative |
| **Misdirection** | Distract from important info | Deceptive |

### Ethical Checklist

Before any persuasion tactic:

| Question | Required Answer |
|----------|-----------------|
| Is this transparent? | Yes |
| Does this provide genuine value? | Yes |
| Would I want this done to me? | Yes |
| Does user have informed choice? | Yes |
| Could this harm vulnerable users? | No |
| Is the scarcity/urgency real? | Yes |
| Are we overselling or misleading? | No |

### Ethical Persuasion Alternatives

| Dark Pattern | Ethical Alternative |
|--------------|---------------------|
| Fake urgency | Genuine limited-time offers |
| Hidden costs | Transparent pricing |
| Confirmshaming | Neutral decline options |
| Forced continuity | Easy cancellation + reminder |
| Privacy exploitation | Clear, simple privacy controls |
| Manipulative defaults | User-beneficial defaults |

---

## Segmentation Psychology

### Psychographic Segmentation

| Dimension | Description | Application |
|-----------|-------------|-------------|
| **Values** | What matters most | Align messaging |
| **Lifestyle** | How they live | Context relevance |
| **Personality** | Traits and tendencies | Tone and approach |
| **Attitudes** | Beliefs about category | Objection handling |
| **Motivations** | Why they buy | Benefit emphasis |

### Buyer Psychology Types

| Type | Characteristics | Appeal |
|------|-----------------|--------|
| **Analytical** | Research-heavy, detail-oriented | Data, comparisons, specs |
| **Driver** | Results-focused, decisive | Efficiency, outcomes |
| **Expressive** | Relationship-focused, emotional | Stories, vision, connection |
| **Amiable** | Consensus-seeking, risk-averse | Testimonials, guarantees |

### Customer Journey Psychology

| Stage | Mental State | Psychological Need |
|-------|--------------|-------------------|
| **Awareness** | Problem recognition | Validation, clarity |
| **Consideration** | Solution evaluation | Trust, comparison help |
| **Decision** | Purchase choice | Risk reduction, confidence |
| **Retention** | Post-purchase | Confirmation, support |
| **Advocacy** | Sharing | Recognition, belonging |

### references/motivation-frameworks.md

# Motivation Frameworks

Comprehensive guide to understanding and optimizing human motivation for learning, behavior change, and engagement.

## Table of Contents

1. [Motivation Theories](#motivation-theories)
2. [Self-Determination Theory](#self-determination-theory)
3. [Goal Theory](#goal-theory)
4. [Habit Formation](#habit-formation)
5. [Behavior Change Models](#behavior-change-models)

---

## Motivation Theories

### Intrinsic vs Extrinsic

| Type | Source | Sustainability | Risk |
|------|--------|----------------|------|
| **Intrinsic** | Activity itself | High | Requires interest match |
| **Extrinsic** | External rewards/punishments | Variable | Undermining effect |

**Overjustification Effect**: External rewards can reduce intrinsic motivation for previously enjoyed activities.

**When extrinsic works:**
- Task is not intrinsically interesting
- Rewards are unexpected
- Rewards are informational (not controlling)
- Needed to initiate behavior

### Expectancy-Value Theory

**Motivation = Expectancy × Value**

| Component | Description | Enhancement Strategy |
|-----------|-------------|---------------------|
| **Expectancy** | Belief in ability to succeed | Past success, modeling, scaffolding |
| **Value** | Importance, interest, utility | Relevance, choice, connection |
| **Cost** | Effort, time, emotional | Reduce barriers, support |

If either expectancy or value is zero, motivation is zero.

### Attribution Theory (Weiner)

How people explain success/failure affects future motivation:

| Attribution | Dimension | Effect on Motivation |
|-------------|-----------|---------------------|
| **Ability** | Internal, stable | Fixed mindset risk |
| **Effort** | Internal, unstable | Growth mindset |
| **Task difficulty** | External, stable | Learned helplessness risk |
| **Luck** | External, unstable | Low control perception |

**Optimal attribution**: Success → ability + effort; Failure → insufficient effort (controllable)

---

## Self-Determination Theory

### Basic Psychological Needs

| Need | Description | Satisfaction Strategies |
|------|-------------|------------------------|
| **Autonomy** | Sense of choice and volition | Options, rationale, acknowledgment |
| **Competence** | Feeling effective | Optimal challenge, feedback, progress |
| **Relatedness** | Connection to others | Belonging, support, collaboration |

**Thwarting any need reduces motivation and well-being.**

### Motivation Continuum

```
Less Self-Determined ←────────────────────────→ More Self-Determined

Amotivation → External → Introjected → Identified → Integrated → Intrinsic
   │              │           │            │            │           │
No value    Rewards/     Guilt/      Personally   Aligned     Inherent
            punishments  self-worth   important    with self   enjoyment
```

### Autonomy-Supportive Practices

| Practice | Description | Example |
|----------|-------------|---------|
| **Provide choice** | Meaningful options | Choose project topic |
| **Offer rationale** | Explain why | "This helps because..." |
| **Acknowledge feelings** | Validate perspective | "I understand this is challenging" |
| **Minimize control** | Reduce coercion | Invitational language |
| **Support exploration** | Allow experimentation | Safe failure space |

### Competence Support

| Practice | Description | Example |
|----------|-------------|---------|
| **Optimal challenge** | Not too easy, not too hard | Zone of proximal development |
| **Positive feedback** | Specific, effort-focused | "Your strategy improved because..." |
| **Structure** | Clear expectations | Rubrics, milestones |
| **Scaffolding** | Graduated support | Fade as skill grows |

### Relatedness Support

| Practice | Description | Example |
|----------|-------------|---------|
| **Warmth** | Care and acceptance | Individual attention |
| **Involvement** | Time and attention | Active engagement |
| **Belonging cues** | Inclusion signals | "You're part of this" |
| **Collaboration** | Peer interaction | Group work, peer feedback |

---

## Goal Theory

### Goal Orientation

| Orientation | Focus | Outcomes |
|-------------|-------|----------|
| **Mastery** | Learning, improvement | Persistence, deep processing |
| **Performance-approach** | Demonstrating competence | Can work short-term |
| **Performance-avoid** | Avoiding failure | Anxiety, shallow processing |

**Mastery orientation is generally optimal for learning.**

### SMART Goals (Enhanced)

| Element | Standard | Enhanced |
|---------|----------|----------|
| **S**pecific | Clear target | Observable behavior |
| **M**easurable | Quantifiable | Leading + lagging indicators |
| **A**chievable | Realistic | Stretch but attainable |
| **R**elevant | Connected to purpose | Aligned with values |
| **T**ime-bound | Deadline | Milestones + final |

### Goal Setting Best Practices

| Practice | Rationale |
|----------|-----------|
| Written goals | Commitment, clarity |
| Process + outcome | Balance direction and control |
| Proximal + distal | Near-term motivation, long-term direction |
| Public commitment | Social accountability |
| Implementation intentions | "If X, then Y" planning |
| Regular review | Course correction |

### Implementation Intentions

**Format**: "When [situation], I will [behavior]"

| Component | Example |
|-----------|---------|
| Situation cue | "When I sit at my desk in the morning..." |
| Desired behavior | "...I will open my coding editor first" |

**Effectiveness**: 2-3x increase in goal completion vs goals alone.

---

## Habit Formation

### Habit Loop (Duhigg/Clear)

```
        ┌─────────┐
        │   Cue   │ ← Trigger (time, location, emotion, people, prior action)
        └────┬────┘
             ↓
        ┌─────────┐
        │ Craving │ ← Motivation (anticipation of reward)
        └────┬────┘
             ↓
        ┌─────────┐
        │Response │ ← Behavior (habit itself)
        └────┬────┘
             ↓
        ┌─────────┐
        │ Reward  │ ← Satisfaction (closes the loop)
        └─────────┘
```

### Four Laws of Behavior Change (Clear)

| To Build Habit | To Break Habit |
|----------------|----------------|
| **Make it obvious** (cue) | Make it invisible |
| **Make it attractive** (craving) | Make it unattractive |
| **Make it easy** (response) | Make it difficult |
| **Make it satisfying** (reward) | Make it unsatisfying |

### Habit Formation Timeline

| Behavior Complexity | Time to Automaticity |
|--------------------|---------------------|
| Simple (drinking water) | 18-21 days |
| Moderate (exercise) | 66 days (average) |
| Complex (new skill practice) | 90-254 days |

**Key insight**: Missing once doesn't ruin habit; missing twice starts new pattern.

### Habit Stacking

**Format**: "After [current habit], I will [new habit]"

| Current Habit | New Habit |
|---------------|-----------|
| After I pour morning coffee | I will review my goals |
| After I close my laptop | I will write one sentence |
| After I sit in my car | I will listen to learning content |

### Environment Design

| Strategy | Description | Example |
|----------|-------------|---------|
| **Reduce friction** | Make desired behavior easy | Pre-set learning app |
| **Increase friction** | Make undesired behavior hard | Phone in different room |
| **Prime the environment** | Visual cues for behavior | Book on pillow |
| **Design for defaults** | Make good choice automatic | Healthy food visible |

### Keystone Habits

Habits that trigger positive cascades:

| Keystone Habit | Common Cascade |
|----------------|----------------|
| Exercise | Better eating, sleep, mood |
| Making bed | Sense of accomplishment, tidiness |
| Tracking | Awareness, improvement |
| Meditation | Focus, emotional regulation |

---

## Behavior Change Models

### Fogg Behavior Model

**B = MAP** (Behavior = Motivation × Ability × Prompt)

```
High │           ┌─────────────────┐
     │           │  Action Line    │
  M  │     ●     │                 │
  o  │   ●   ●   │   Behavior      │
  t  │ ●       ● │   Happens       │
  i  │●         ●│                 │
  v  │           └─────────────────┘
  a  │
  t  │  Behavior
  i  │  Fails
  o  │
  n  │
Low  └────────────────────────────────
     Low        Ability         High
```

**Implication**: If motivation is low, make behavior extremely easy. If ability is low, increase motivation.

### Transtheoretical Model (Stages of Change)

| Stage | Characteristics | Intervention |
|-------|-----------------|--------------|
| **Precontemplation** | Not considering change | Awareness, consequences |
| **Contemplation** | Thinking about change | Pros/cons, envision future |
| **Preparation** | Planning change | Specific plans, commitment |
| **Action** | Actively changing | Support, reinforcement |
| **Maintenance** | Sustaining change | Prevent relapse, identity |

**Key insight**: Match intervention to stage.

### COM-B Model

| Component | Description | Intervention Types |
|-----------|-------------|-------------------|
| **Capability** | Psychological and physical | Training, enablement |
| **Opportunity** | Physical and social environment | Environmental restructuring |
| **Motivation** | Reflective and automatic | Persuasion, incentivization |

**All three required for behavior change.**

### Nudge Theory

Small environmental changes that influence behavior:

| Nudge Type | Description | Example |
|------------|-------------|---------|
| **Default** | Pre-selected option | Opt-out organ donation |
| **Social proof** | Others' behavior | "Most people do X" |
| **Salience** | Make info prominent | Calorie labels |
| **Framing** | How options presented | Loss vs gain framing |
| **Priming** | Subtle environmental cues | Cleanliness → honesty |
| **Commitment** | Stated intention | Public pledges |

### Gamification Elements

| Element | Psychological Lever | Use |
|---------|--------------------|----|
| **Points** | Progress visibility | Track and reward |
| **Badges** | Achievement recognition | Milestone celebration |
| **Leaderboards** | Social comparison | Competition (use carefully) |
| **Levels** | Progression, mastery | Unlock content |
| **Challenges** | Optimal difficulty | Engagement |
| **Narrative** | Meaning, context | Story-based learning |

**Gamification risks:**
- Overjustification (intrinsic→extrinsic)
- Comparison anxiety
- Gaming the system
- Superficial engagement

**Best practice**: Gamify process, not just outcomes.

### references/negotiation-psychology.md

# Negotiation Psychology

Principles for effective negotiation and persuasion in business contexts.

## Table of Contents

1. [Negotiation Fundamentals](#negotiation-fundamentals)
2. [Psychological Tactics](#psychological-tactics)
3. [Principled Negotiation](#principled-negotiation)
4. [Power Dynamics](#power-dynamics)
5. [Cross-Cultural Negotiation](#cross-cultural-negotiation)

---

## Negotiation Fundamentals

### BATNA (Best Alternative)

| Concept | Description | Application |
|---------|-------------|-------------|
| **BATNA** | Best alternative if no deal | Know yours, estimate theirs |
| **Reservation price** | Walk-away point | Don't reveal it |
| **ZOPA** | Zone of possible agreement | Where deals happen |
| **Aspiration point** | Ideal outcome | Aim high but realistic |

### Negotiation Styles

| Style | Focus | Best When |
|-------|-------|-----------|
| **Distributive** | Win-lose, fixed pie | One-time, zero-sum |
| **Integrative** | Win-win, expand pie | Ongoing relationship |
| **Mixed** | Both elements | Most real negotiations |

### Preparation Checklist

| Area | Questions |
|------|-----------|
| **Interests** | What do I really want? What do they want? |
| **Options** | What creative solutions exist? |
| **Alternatives** | What's my BATNA? Theirs? |
| **Legitimacy** | What standards/criteria apply? |
| **Communication** | How should I approach this? |
| **Relationship** | How important is ongoing relationship? |
| **Commitment** | What am I authorized to agree to? |

---

## Psychological Tactics

### Anchoring

First number strongly influences final outcome:

| Tactic | Application |
|--------|-------------|
| Anchor first | Make the first offer (if informed) |
| Anchor high/low | Start more extreme than target |
| Counter-anchor | Respond with equally extreme counter |
| Re-anchor | Introduce new reference points |

**Defense**: Recognize anchors; don't react emotionally.

### Reciprocity in Negotiation

| Tactic | Description |
|--------|-------------|
| **Concession trading** | Give to get |
| **Labeled concession** | "I'm giving you X" |
| **Graduated concessions** | Start large, decrease size |
| **Contingent concession** | "If you do X, I'll do Y" |

### Scarcity & Urgency

| Tactic | Ethical Use |
|--------|-------------|
| Limited time | Real deadlines only |
| Limited quantity | Genuine scarcity |
| Competition | True alternatives |
| Deadline | Actual constraints |

### Commitment & Consistency

| Tactic | Application |
|--------|-------------|
| Small commitments first | Get agreement on easy items |
| Public commitment | Written or witnessed agreements |
| Active participation | Involve them in generating solutions |
| Escalation | Build on prior agreements |

### Social Proof in Negotiation

| Tactic | Example |
|--------|---------|
| Precedent | "Other clients have accepted..." |
| Standards | "Industry standard is..." |
| Expert opinion | "Analysts recommend..." |
| Peer behavior | "Companies like yours typically..." |

---

## Principled Negotiation

### Harvard Method (Fisher & Ury)

| Principle | Description | Application |
|-----------|-------------|-------------|
| **Separate people from problem** | Attack issue, not person | "We have a problem" not "You're wrong" |
| **Focus on interests** | Underlying needs, not positions | Ask "why" and "why not" |
| **Generate options** | Creative solutions | Brainstorm before deciding |
| **Use objective criteria** | Fair standards | Market value, precedent, law |

### Interest-Based Bargaining

| Position | Interest Behind |
|----------|-----------------|
| "I want $100K salary" | Security, recognition, market value |
| "I need it by Friday" | Meeting downstream deadline |
| "I won't accept less than 50%" | Control, fairness, risk |

**Key**: Ask "Why is that important to you?"

### Expanding the Pie

| Strategy | Description |
|----------|-------------|
| **Add issues** | Include items you value differently |
| **Trade-offs** | Exchange high/low value items |
| **Contingent agreements** | "If X happens, then Y" |
| **Payment structure** | Timing, form, conditions |
| **Non-monetary value** | Recognition, flexibility, access |

### BATNA Development

| Strategy | Implementation |
|----------|----------------|
| **Improve yours** | Develop real alternatives |
| **Weaken theirs** | (Ethically) show your uniqueness |
| **Research theirs** | Understand their alternatives |
| **Walk away willingness** | Be genuinely prepared to leave |

---

## Power Dynamics

### Sources of Power

| Source | Description | Building It |
|--------|-------------|-------------|
| **BATNA** | Alternatives | Develop options |
| **Information** | Knowledge | Research deeply |
| **Expertise** | Credibility | Demonstrate competence |
| **Legitimacy** | Authority, norms | Reference standards |
| **Relationship** | Connection, trust | Build rapport |
| **Time** | Patience, deadlines | Manage time pressure |

### Dealing with Power Imbalance

| When Weaker | Strategy |
|-------------|----------|
| Improve BATNA | Develop real alternatives |
| Build coalition | Find allies |
| Use legitimacy | Appeal to fairness, standards |
| Information power | Know more than they expect |
| Relationship | Build connection |
| Time | Be patient; don't show urgency |

### Handling Difficult Tactics

| Tactic | Counter |
|--------|---------|
| **Good cop/bad cop** | Recognize and address both |
| **Extreme anchor** | Don't react; counter-anchor |
| **Take it or leave it** | Test if real; find alternatives |
| **Deadline pressure** | Verify; manage your timeline |
| **Authority limits** | Verify authority upfront |
| **Emotional outburst** | Stay calm; take a break |

### Ethical Boundaries

| Acceptable | Unacceptable |
|------------|--------------|
| Strategic disclosure | Lying |
| Positive framing | Misrepresentation |
| Anchoring | False claims |
| Silence | Threats |
| Walking away | Personal attacks |
| Objective criteria | Manipulation |

---

## Cross-Cultural Negotiation

### Cultural Dimensions (Hofstede)

| Dimension | High | Low | Negotiation Impact |
|-----------|------|-----|-------------------|
| **Power Distance** | Hierarchy respected | Equality expected | Decision authority |
| **Individualism** | Self-interest | Group harmony | Team vs individual deals |
| **Uncertainty Avoidance** | Detailed contracts | Relationship-based | Contract specificity |
| **Long-Term Orientation** | Patient, relationship | Quick results | Timeline expectations |

### Regional Patterns (Generalizations)

| Region | Tendency | Adaptation |
|--------|----------|------------|
| **North America** | Direct, efficient, contractual | Get to business, clear terms |
| **Western Europe** | Variable by country | Research specific culture |
| **East Asia** | Relationship-first, indirect | Build trust, save face |
| **Middle East** | Relationship-focused, haggling | Hospitality, patience |
| **Latin America** | Personal, flexible timing | Relationship, flexibility |

### Face-Saving Strategies

| Strategy | Application |
|----------|-------------|
| Private communication | Avoid public embarrassment |
| Indirect messages | Allow room for adjustment |
| Third parties | Use intermediaries |
| Reframing | Allow graceful position change |
| Time | Give space to reconsider |

### Communication Styles

| Aspect | Low-Context | High-Context |
|--------|-------------|--------------|
| Communication | Explicit, verbal | Implicit, nonverbal |
| Agreements | Written contracts | Relationships |
| Confrontation | Direct | Indirect |
| Time | Linear, scheduled | Flexible, relationship |
| Trust | Contract-based | Relationship-based |

---

## Salary & Business Negotiation

### Salary Negotiation

| Stage | Approach |
|-------|----------|
| **Research** | Know market rates, company range |
| **Timing** | After offer, before acceptance |
| **Framing** | Value-based, collaborative |
| **Counter** | Specific number (anchoring) |
| **Beyond salary** | Consider total package |

### B2B Negotiation

| Element | Consideration |
|---------|---------------|
| Multiple stakeholders | Map decision-makers |
| Long sales cycle | Patience, relationship |
| Complex pricing | Package creatively |
| Ongoing relationship | Win-win crucial |
| Implementation | Negotiate support, training |

### Vendor Negotiation

| Leverage Point | Usage |
|----------------|-------|
| Competition | Real alternatives |
| Volume | Quantity commitments |
| Timing | End of quarter/year |
| Relationship | Long-term value |
| Bundling | Package deals |
| Payment terms | Timing flexibility |

### references/neuropsychology-basics.md

# Neuropsychology Basics

Brain-based understanding of learning, behavior, and decision-making.

## Table of Contents

1. [Brain Systems Overview](#brain-systems-overview)
2. [Neuroplasticity](#neuroplasticity)
3. [Neurotransmitter Systems](#neurotransmitter-systems)
4. [Learning & Memory Neuroscience](#learning--memory-neuroscience)
5. [Stress & The Brain](#stress--the-brain)

---

## Brain Systems Overview

### Key Brain Regions

| Region | Function | Relevance |
|--------|----------|-----------|
| **Prefrontal Cortex** | Executive function, planning, impulse control | Decision-making, self-control |
| **Amygdala** | Emotion processing, fear, memory | Emotional responses, threat detection |
| **Hippocampus** | Memory formation, spatial navigation | Learning, recall |
| **Nucleus Accumbens** | Reward, pleasure, motivation | Engagement, habit formation |
| **Anterior Cingulate** | Error detection, conflict monitoring | Attention, problem-solving |
| **Insula** | Interoception, empathy, disgust | Emotional awareness, social |

### Brain Development Timeline

| Age | Key Development | Implication |
|-----|-----------------|-------------|
| 0-3 | Rapid synapse formation | Critical period for basics |
| 3-6 | Language, motor, social | Play-based learning peak |
| 7-12 | Pruning, efficiency | Skill consolidation |
| 13-17 | Limbic before prefrontal | Emotion > logic |
| 18-25 | Prefrontal maturation | Full executive function |
| 25+ | Maintenance, compensation | Experience-based learning |

### Dual-Process Neuroscience

| System | Brain Basis | Characteristics |
|--------|-------------|-----------------|
| **System 1** (Fast) | Subcortical, amygdala, basal ganglia | Automatic, emotional, habitual |
| **System 2** (Slow) | Prefrontal cortex | Deliberate, effortful, rational |

---

## Neuroplasticity

### Types of Plasticity

| Type | Description | Timeframe |
|------|-------------|-----------|
| **Synaptic** | Strengthening/weakening connections | Minutes to hours |
| **Structural** | New connections, dendritic growth | Days to weeks |
| **Cortical map** | Reorganization of brain areas | Weeks to months |

### Hebbian Learning

**"Neurons that fire together, wire together."**

| Principle | Application |
|-----------|-------------|
| Repeated activation strengthens | Practice, repetition |
| Simultaneity matters | Associate concepts together |
| Emotional salience enhances | Emotional learning sticks |
| Use it or lose it | Regular practice maintains |

### Promoting Neuroplasticity

| Factor | Effect | Implementation |
|--------|--------|----------------|
| **Novelty** | Stimulates growth | Varied challenges |
| **Challenge** | Optimal difficulty | Edge of ability |
| **Attention** | Enhances encoding | Focus, reduce distraction |
| **Emotion** | Strengthens memory | Meaningful, relevant |
| **Sleep** | Consolidates learning | Adequate rest |
| **Exercise** | Increases BDNF | Physical activity |

### Critical Periods

| Function | Critical Period | Adult Plasticity |
|----------|-----------------|------------------|
| Vision | 0-5 years | Limited |
| Language phonology | 0-7 years | Accent challenges |
| Grammar | 0-12 years | Possible but harder |
| Motor skills | Ongoing | High plasticity |
| Cognitive | Ongoing | High plasticity |

---

## Neurotransmitter Systems

### Key Neurotransmitters

| Neurotransmitter | Function | Learning/Marketing Relevance |
|------------------|----------|----------------------------|
| **Dopamine** | Reward, motivation, prediction | Engagement, habit formation |
| **Serotonin** | Mood, well-being | Positive emotional state |
| **Norepinephrine** | Alertness, attention | Focus, urgency |
| **Acetylcholine** | Learning, memory, attention | Encoding, concentration |
| **GABA** | Inhibition, calm | Anxiety reduction |
| **Glutamate** | Excitation, learning | Memory formation |

### Dopamine System Deep Dive

| Concept | Description | Application |
|---------|-------------|-------------|
| **Reward prediction error** | Surprise > expected | Exceed expectations |
| **Anticipation** | Wanting > having | Build anticipation |
| **Variable reward** | Unpredictability | Engagement (use ethically) |
| **Progress** | Small wins trigger dopamine | Visible progress |
| **Novelty** | New = dopamine spike | Fresh content |

### Dopamine and Habits

| Phase | Dopamine Role |
|-------|---------------|
| Cue | Anticipation spike |
| Craving | Motivational state |
| Response | Action execution |
| Reward | Learning signal |

**Key insight**: Dopamine drives pursuit, not satisfaction.

### Stress Hormones

| Hormone | Effect | Design Implication |
|---------|--------|-------------------|
| **Cortisol** | Stress response, memory impairment (chronic) | Reduce user stress |
| **Adrenaline** | Fight/flight, enhanced encoding | Emotional memories |
| **Norepinephrine** | Attention, arousal | Moderate stress helps focus |

---

## Learning & Memory Neuroscience

### Memory Systems

| System | Brain Region | Function | Duration |
|--------|--------------|----------|----------|
| **Working** | Prefrontal cortex | Active manipulation | Seconds |
| **Episodic** | Hippocampus | Personal experiences | Long-term |
| **Semantic** | Temporal cortex | Facts, concepts | Long-term |
| **Procedural** | Basal ganglia, cerebellum | Skills, habits | Long-term |

### Memory Consolidation

| Stage | Process | Optimization |
|-------|---------|--------------|
| **Encoding** | Initial learning | Attention, meaning |
| **Consolidation** | Stabilization | Sleep, rest |
| **Reconsolidation** | Updating | Retrieval + new info |
| **Retrieval** | Accessing | Practice, cues |

### Sleep and Learning

| Sleep Stage | Function | Learning Benefit |
|-------------|----------|------------------|
| **Light (N1-N2)** | Transition | Motor skill consolidation |
| **Deep (N3)** | Restoration | Declarative memory |
| **REM** | Dreaming | Creativity, integration |

**Recommendation**: Sleep after learning; critical for consolidation.

### Attention Networks

| Network | Function | Enhancement |
|---------|----------|-------------|
| **Alerting** | Maintaining vigilance | Novelty, breaks |
| **Orienting** | Directing attention | Salience, cues |
| **Executive** | Conflict resolution | Reduce distractions |

---

## Stress & The Brain

### Yerkes-Dodson Law

**Performance peaks at moderate arousal:**

```
Performance
    │
    │       ╱╲
    │      ╱  ╲
    │     ╱    ╲
    │    ╱      ╲
    │   ╱        ╲
    │──╱──────────╲──
    Low   Optimal   High
         Arousal
```

### Acute vs Chronic Stress

| Type | Effect | Implication |
|------|--------|-------------|
| **Acute** | Enhanced focus, memory | Moderate challenge helps |
| **Chronic** | Impaired memory, reduced plasticity | Avoid sustained stress |

### Stress and Learning

| Stress Level | Learning Effect | Design Response |
|--------------|-----------------|-----------------|
| Too low | Boredom, disengagement | Increase challenge |
| Optimal | Peak performance | Zone of proximal development |
| Too high | Anxiety, impaired memory | Reduce pressure, support |

### Amygdala Hijack

Emotional overwhelm bypasses rational brain:

| Sign | Response |
|------|----------|
| Strong emotional reaction | Pause, don't escalate |
| Irrational decision | Cooling-off period |
| Fight/flight activation | Safety, calm signals |

**Design implication**: When users are upset, reduce cognitive load.

---

## Brain-Based Design Principles

### For Learning

| Principle | Brain Basis | Implementation |
|-----------|-------------|----------------|
| **Spaced practice** | Memory consolidation | Distributed sessions |
| **Interleaving** | Discrimination, transfer | Mix topics |
| **Testing** | Retrieval strengthens | Frequent quizzes |
| **Sleep** | Consolidation | Encourage rest |
| **Exercise** | BDNF, neuroplasticity | Movement breaks |
| **Emotion** | Amygdala enhances encoding | Meaningful content |

### For Engagement

| Principle | Brain Basis | Implementation |
|-----------|-------------|----------------|
| **Variable reward** | Dopamine prediction error | Unexpected bonuses |
| **Progress** | Dopamine from milestones | Visible advancement |
| **Novelty** | Attention, dopamine | Fresh content |
| **Social** | Oxytocin, belonging | Community features |
| **Autonomy** | Intrinsic motivation | Choice, control |

### For Conversion

| Principle | Brain Basis | Implementation |
|-----------|-------------|----------------|
| **Reduce cognitive load** | Working memory limits | Simplify decisions |
| **Social proof** | Social brain, conformity | Show others' choices |
| **Loss framing** | Amygdala, loss aversion | What they miss |
| **Urgency** | Norepinephrine | Real deadlines |
| **Reward anticipation** | Dopamine | Preview benefits |

### references/organizational-psychology.md

# Organizational Psychology

Understanding human behavior in workplace and team contexts.

## Table of Contents

1. [Team Dynamics](#team-dynamics)
2. [Leadership Psychology](#leadership-psychology)
3. [Organizational Culture](#organizational-culture)
4. [Change Management](#change-management)
5. [Workplace Motivation](#workplace-motivation)

---

## Team Dynamics

### Team Development (Tuckman)

| Stage | Characteristics | Leader Role |
|-------|-----------------|-------------|
| **Forming** | Polite, uncertain, dependent | Direct, structure |
| **Storming** | Conflict, competition, resistance | Facilitate, norm-set |
| **Norming** | Cohesion, trust, agreement | Support, delegate |
| **Performing** | High productivity, autonomy | Empower, remove barriers |
| **Adjourning** | Closure, transition | Recognize, celebrate |

### Psychological Safety (Edmondson)

| Characteristic | Signs | Building It |
|----------------|-------|-------------|
| Safe to take risks | Ideas shared freely | Model vulnerability |
| Safe to be wrong | Mistakes discussed openly | Respond to failure positively |
| Safe to ask questions | Curiosity encouraged | Welcome all questions |
| Safe to disagree | Constructive conflict | Invite dissent |

### Team Roles (Belbin)

| Role | Contribution | Weakness |
|------|--------------|----------|
| **Plant** | Creative ideas | Ignores details |
| **Monitor Evaluator** | Critical analysis | Overly critical |
| **Coordinator** | Clarifies goals | Can delegate too much |
| **Resource Investigator** | Networks, explores | Loses enthusiasm |
| **Implementer** | Turns ideas to action | Inflexible |
| **Completer Finisher** | Quality, deadlines | Perfectionist |
| **Teamworker** | Builds relationships | Indecisive |
| **Shaper** | Challenges, drives | Can offend |
| **Specialist** | Deep expertise | Narrow focus |

### High-Performing Team Characteristics

| Characteristic | Description |
|----------------|-------------|
| Clear purpose | Shared understanding of mission |
| Defined roles | Everyone knows responsibilities |
| Psychological safety | Can take risks, be vulnerable |
| Constructive conflict | Disagree productively |
| Accountability | Hold each other to standards |
| Results focus | Collective outcomes over individual |

---

## Leadership Psychology

### Leadership Styles

| Style | Description | Best When |
|-------|-------------|-----------|
| **Directive** | Tell what to do | Crisis, new employees |
| **Coaching** | Develop capabilities | Willing but unable |
| **Supportive** | Facilitate, encourage | Able but unwilling |
| **Delegating** | Hand off responsibility | Able and willing |
| **Transformational** | Inspire vision, change | Need innovation, change |
| **Servant** | Serve team needs | Building trust, culture |

### Situational Leadership (Hersey-Blanchard)

| Follower Readiness | Leader Style |
|-------------------|--------------|
| Unable, unwilling | Directing (high task, low relationship) |
| Unable, willing | Coaching (high task, high relationship) |
| Able, unwilling | Supporting (low task, high relationship) |
| Able, willing | Delegating (low task, low relationship) |

### Emotional Intelligence in Leadership

| Competency | Application |
|------------|-------------|
| **Self-awareness** | Know impact on others |
| **Self-regulation** | Model emotional control |
| **Empathy** | Understand team needs |
| **Social skills** | Build relationships, resolve conflict |
| **Motivation** | Inspire through example |

### Feedback Psychology

| Type | Purpose | Frequency |
|------|---------|-----------|
| **Positive** | Reinforce behavior | Often (3:1 ratio) |
| **Constructive** | Correct behavior | As needed, privately |
| **Developmental** | Grow capabilities | Regular 1:1s |

**Effective feedback formula**: SBI-I (Situation, Behavior, Impact, Intent)

### Power and Influence

| Power Base | Source | Sustainability |
|------------|--------|----------------|
| **Legitimate** | Position | Moderate |
| **Reward** | Can give rewards | Low (transactional) |
| **Coercive** | Can punish | Very low (resentment) |
| **Expert** | Knowledge, skill | High |
| **Referent** | Respect, admiration | Highest |

---

## Organizational Culture

### Culture Levels (Schein)

| Level | Visibility | Example |
|-------|------------|---------|
| **Artifacts** | Visible | Office design, dress code |
| **Espoused Values** | Stated | Mission statement, policies |
| **Basic Assumptions** | Hidden | Unwritten rules, beliefs |

### Culture Types (Competing Values)

| Type | Focus | Characteristics |
|------|-------|-----------------|
| **Clan** | Collaboration | Family-like, mentoring |
| **Adhocracy** | Create | Innovation, risk-taking |
| **Market** | Compete | Results, winning |
| **Hierarchy** | Control | Structure, efficiency |

### Building Culture

| Element | How to Build |
|---------|--------------|
| **Values** | Define, communicate, model |
| **Rituals** | Regular practices, celebrations |
| **Stories** | Share founding stories, heroes |
| **Symbols** | Physical and visual cues |
| **Language** | Shared vocabulary, metaphors |
| **Norms** | Explicit expectations, reinforcement |

### Culture Change

| Phase | Activities |
|-------|------------|
| **Unfreeze** | Create urgency, dissatisfaction |
| **Change** | Implement new behaviors |
| **Refreeze** | Reinforce, institutionalize |

---

## Change Management

### Resistance to Change

| Reason | Response |
|--------|----------|
| Fear of unknown | Clear communication, vision |
| Loss of control | Participation, input |
| Competence concerns | Training, support |
| Bad timing | Acknowledge, adjust pace |
| Lack of trust | Build relationship, transparency |
| Past failures | Address, learn from history |

### Kotter's 8 Steps

| Step | Action |
|------|--------|
| 1. Create urgency | Show why change needed now |
| 2. Build coalition | Get influential supporters |
| 3. Form vision | Clear picture of future |
| 4. Communicate vision | Repeat 10x what you think needed |
| 5. Remove obstacles | Empower action |
| 6. Quick wins | Visible early successes |
| 7. Build on change | Don't declare victory early |
| 8. Anchor in culture | Make it "how we do things" |

### ADKAR Model (Individual Change)

| Element | Question |
|---------|----------|
| **Awareness** | Do they know why change is needed? |
| **Desire** | Do they want to participate? |
| **Knowledge** | Do they know how to change? |
| **Ability** | Can they implement new skills? |
| **Reinforcement** | Will change stick? |

### Communication During Change

| Principle | Application |
|-----------|-------------|
| **Early** | As soon as possible |
| **Often** | Regular updates |
| **Honest** | Even when uncertain |
| **Two-way** | Listen, not just tell |
| **Multi-channel** | Varied formats |
| **Consistent** | Same message everywhere |

---

## Workplace Motivation

### Motivation Theories Comparison

| Theory | Core Idea | Application |
|--------|-----------|-------------|
| **Maslow** | Hierarchy of needs | Meet basic before higher |
| **Herzberg** | Hygiene vs motivators | Fix hygiene, add motivators |
| **SDT** | Autonomy, competence, relatedness | Support all three |
| **Expectancy** | Effort→performance→outcome | Clear links, fair rewards |
| **Equity** | Fairness of inputs/outputs | Perceived fairness |

### Herzberg's Two-Factor Theory

| Hygiene Factors (Prevent dissatisfaction) | Motivators (Create satisfaction) |
|-------------------------------------------|----------------------------------|
| Salary | Achievement |
| Working conditions | Recognition |
| Job security | Work itself |
| Supervision | Responsibility |
| Company policies | Advancement |
| Relationships | Growth |

### Job Design for Motivation

| Characteristic | Description | Enhancement |
|----------------|-------------|-------------|
| **Skill variety** | Use multiple skills | Cross-training |
| **Task identity** | Complete whole piece | End-to-end ownership |
| **Task significance** | Meaningful impact | Connect to purpose |
| **Autonomy** | Control over work | Decision authority |
| **Feedback** | Know performance | Regular, specific |

### Recognition Psychology

| Effective Recognition | Ineffective Recognition |
|----------------------|------------------------|
| Timely | Delayed |
| Specific | Vague |
| Sincere | Perfunctory |
| Personalized | Generic |
| Public (when appropriate) | Always private |
| Aligned with values | Random |

### Engagement Drivers

| Driver | Description |
|--------|-------------|
| **Meaning** | Work matters, has purpose |
| **Autonomy** | Control over how/when/where |
| **Growth** | Learning, development |
| **Impact** | See results of work |
| **Connection** | Relationships, belonging |
| **Recognition** | Appreciated, valued |

---

## Performance Psychology

### Goal-Setting (SMART+)

| Element | Description |
|---------|-------------|
| **Specific** | Clear, unambiguous |
| **Measurable** | Quantifiable |
| **Achievable** | Realistic stretch |
| **Relevant** | Aligned with purpose |
| **Time-bound** | Deadline |
| **+ Feedback** | Regular progress check |

### Performance Conversations

| Type | Frequency | Focus |
|------|-----------|-------|
| Check-ins | Weekly | Progress, blockers |
| 1:1s | Bi-weekly/monthly | Development, relationship |
| Reviews | Quarterly/annually | Assessment, planning |
| Feedback | Ongoing | Specific behaviors |

### Peak Performance Conditions

| Factor | Optimization |
|--------|--------------|
| Challenge-skill balance | Zone of proximal development |
| Clear goals | Specific, visible |
| Immediate feedback | Know how you're doing |
| Focus | Minimize distractions |
| Autonomy | Control over approach |
| Meaning | Connected to purpose |

### references/personality-psychology.md

# Personality Psychology

Understanding individual differences for better audience segmentation and personalized approaches.

## Table of Contents

1. [Big Five Model](#big-five-model)
2. [MBTI Applications](#mbti-applications)
3. [Persona Design](#persona-design)
4. [Personality & Marketing](#personality--marketing)
5. [Communication Styles](#communication-styles)

---

## Big Five Model

The most empirically validated personality framework.

### OCEAN Traits

| Trait | High | Low | Marketing Implication |
|-------|------|-----|----------------------|
| **Openness** | Creative, curious, adventurous | Practical, conventional | High: Novel, unique products; Low: Proven, familiar |
| **Conscientiousness** | Organized, reliable, disciplined | Flexible, spontaneous | High: Quality, reliability; Low: Convenience, ease |
| **Extraversion** | Outgoing, energetic, assertive | Reserved, solitary | High: Social proof, community; Low: Independent value |
| **Agreeableness** | Cooperative, trusting, helpful | Competitive, skeptical | High: Harmony, relationships; Low: Performance, results |
| **Neuroticism** | Anxious, emotional, sensitive | Stable, calm, resilient | High: Security, reassurance; Low: Challenge, adventure |

### Trait Combinations

| Combination | Profile | Approach |
|-------------|---------|----------|
| High O + High C | Creative achiever | Innovative quality |
| High E + High A | Social connector | Community, relationships |
| Low N + High C | Steady performer | Reliability, consistency |
| High O + Low C | Free spirit | Flexibility, novelty |
| High N + High A | Sensitive helper | Support, empathy |

### Measuring Personality (Ethical)

**From behavior data:**
- Language use patterns
- Content preferences
- Purchase history
- Engagement patterns
- Social media activity

**Caution**: Avoid manipulation; use for better service, not exploitation.

---

## MBTI Applications

While less scientifically robust than Big Five, widely recognized in business contexts.

### Type Dimensions

| Dimension | Pole 1 | Pole 2 |
|-----------|--------|--------|
| Energy | **E**xtraversion | **I**ntroversion |
| Information | **S**ensing | i**N**tuition |
| Decisions | **T**hinking | **F**eeling |
| Structure | **J**udging | **P**erceiving |

### Type Communication Preferences

| Type | Prefers | Avoid |
|------|---------|-------|
| **ST** (ISTJ, ESTJ, ISTP, ESTP) | Facts, data, practical | Vague, theoretical |
| **SF** (ISFJ, ESFJ, ISFP, ESFP) | Personal, harmonious | Conflict, impersonal |
| **NT** (INTJ, ENTJ, INTP, ENTP) | Logic, competence, systems | Emotional appeals |
| **NF** (INFJ, ENFJ, INFP, ENFP) | Values, meaning, potential | Cold, transactional |

### Decision-Making by Type

| Function | Decision Driver | Content Need |
|----------|-----------------|--------------|
| **Thinking** | Logic, analysis | Data, comparisons, ROI |
| **Feeling** | Values, impact on people | Stories, testimonials, values |
| **Sensing** | Concrete, practical | Specifics, examples, demos |
| **Intuition** | Patterns, possibilities | Vision, innovation, potential |

---

## Persona Design

### Building Effective Personas

| Component | Description | Research Source |
|-----------|-------------|-----------------|
| Demographics | Age, income, location | Analytics, surveys |
| Psychographics | Values, interests, lifestyle | Interviews, surveys |
| Behaviors | Actions, habits, patterns | Analytics, observation |
| Goals | What they want to achieve | Interviews, JTBD |
| Pain points | Frustrations, obstacles | Interviews, support data |
| Motivations | Why they act | Interviews, psychology |

### Persona Dimensions

| Dimension | Spectrum |
|-----------|----------|
| Risk tolerance | Conservative ←→ Risk-seeking |
| Decision style | Analytical ←→ Intuitive |
| Social orientation | Independent ←→ Consensus-seeking |
| Time horizon | Short-term ←→ Long-term |
| Price sensitivity | Value-focused ←→ Quality-focused |
| Information need | Minimal ←→ Comprehensive |

### Buyer Personas (B2B)

| Role | Characteristics | Content Needs |
|------|-----------------|---------------|
| **Economic buyer** | Budget authority, ROI-focused | Business case, TCO |
| **Technical buyer** | Implementation concern | Specs, integration, security |
| **User buyer** | Daily use, productivity | UX, training, support |
| **Champion** | Internal advocate | Ammunition, case studies |
| **Blocker** | Risk-averse, skeptical | Risk mitigation, guarantees |

---

## Personality & Marketing

### Personality-Based Segmentation

| Segment | Personality Profile | Messaging Approach |
|---------|--------------------|--------------------|
| **Achievers** | High C, Low N | Performance, status, quality |
| **Explorers** | High O, Low C | Novelty, adventure, discovery |
| **Belongers** | High A, High E | Community, social, acceptance |
| **Strivers** | High E, High N | Aspiration, recognition, success |
| **Makers** | High O, High C | Customization, control, creation |
| **Survivors** | High N, Low O | Security, reliability, safety |

### Message Framing by Trait

| Trait | Effective Frame | Example |
|-------|-----------------|---------|
| High Openness | "New and innovative" | "Revolutionary approach to..." |
| High Conscientiousness | "Proven and reliable" | "Trusted by 10,000+ professionals" |
| High Extraversion | "Join the community" | "Connect with like-minded..." |
| High Agreeableness | "Help others while helping yourself" | "Make a positive impact..." |
| High Neuroticism | "Safe and secure" | "Risk-free guarantee..." |

### Visual Preferences by Personality

| Trait | Visual Preference |
|-------|-------------------|
| High Openness | Unique, artistic, unconventional |
| High Conscientiousness | Clean, organized, professional |
| High Extraversion | Bright, social imagery, people |
| High Agreeableness | Warm, harmonious, cooperative |
| High Neuroticism | Calm, reassuring, simple |

---

## Communication Styles

### DISC Model

| Style | Characteristics | Communication Preference |
|-------|-----------------|-------------------------|
| **D**ominance | Direct, decisive, competitive | Bottom line, results, control |
| **I**nfluence | Optimistic, social, enthusiastic | Recognition, collaboration, fun |
| **S**teadiness | Patient, reliable, team-oriented | Stability, sincerity, support |
| **C**onscientiousness | Analytical, systematic, accurate | Data, quality, expertise |

### Adapting Communication

| Their Style | Your Adaptation |
|-------------|-----------------|
| **D** | Be brief, focus on results, give options |
| **I** | Be enthusiastic, allow discussion, provide testimonials |
| **S** | Be patient, provide assurance, show support |
| **C** | Be detailed, provide evidence, allow analysis time |

### Written Communication by Style

| Style | Email Characteristics |
|-------|----------------------|
| **D** | Short, bullet points, action-oriented |
| **I** | Warm, personal, story-driven |
| **S** | Thorough, reassuring, relationship-focused |
| **C** | Detailed, data-rich, structured |

### Conflict Resolution by Style

| Style | Conflict Approach | Resolution Strategy |
|-------|-------------------|---------------------|
| **D** | Confrontational | Let them feel in control |
| **I** | Avoid/collaborate | Focus on relationship |
| **S** | Accommodate | Provide reassurance |
| **C** | Analyze/avoid | Present facts and data |

---

## Individual Differences in Learning

### Learning Preferences by Personality

| Trait | Learning Preference |
|-------|---------------------|
| High Openness | Exploration, discovery, variety |
| High Conscientiousness | Structure, schedules, clear goals |
| High Extraversion | Group work, discussion, interaction |
| High Agreeableness | Collaborative, supportive environment |
| High Neuroticism | Supportive, low-pressure, clear expectations |

### Motivation by Personality

| Trait | Motivated By |
|-------|--------------|
| High Openness | Novelty, creativity, intellectual challenge |
| High Conscientiousness | Achievement, goals, competence |
| High Extraversion | Social interaction, recognition, status |
| High Agreeableness | Helping others, harmony, relationships |
| High Neuroticism | Security, avoiding failure, reassurance |

### Tailoring Feedback by Personality

| Trait | Feedback Approach |
|-------|-------------------|
| High Openness | Focus on creative possibilities |
| High Conscientiousness | Specific, actionable, goal-related |
| High Extraversion | Public recognition appropriate |
| High Agreeableness | Supportive, relationship-preserving |
| High Neuroticism | Private, gentle, solution-focused |

### references/safety-ethics.md

# Safety & Ethics Guidelines

Mandatory guardrails for responsible application of psychology knowledge.

## Table of Contents

1. [Hard Boundaries](#hard-boundaries)
2. [Vulnerable Populations](#vulnerable-populations)
3. [Ethical Persuasion](#ethical-persuasion)
4. [Learning Safety](#learning-safety)
5. [Validation Checklists](#validation-checklists)

---

## Hard Boundaries

### Absolute Prohibitions

| DO NOT | Rationale |
|--------|-----------|
| Provide medical/psychiatric diagnosis | Requires licensed professional |
| Recommend medication or dosage | Medical scope |
| Offer crisis intervention | Requires trained responders |
| Diagnose learning disabilities | Requires assessment |
| Provide therapy | Requires licensed therapist |
| Make clinical predictions | Outside scope |

### When to Refer Out

| Situation | Referral |
|-----------|----------|
| Signs of mental health crisis | Crisis hotline, emergency services |
| Learning difficulties suspected | Educational psychologist |
| Medical symptoms | Healthcare provider |
| Legal concerns | Legal professional |
| Financial decisions (major) | Financial advisor |

### Referral Resources

**Crisis Resources (US):**
- National Suicide Prevention: 988
- Crisis Text Line: Text HOME to 741741
- SAMHSA National Helpline: 1-800-662-4357

**Note**: Localize resources for user's region.

---

## Vulnerable Populations

### Children & Minors

| Principle | Application |
|-----------|-------------|
| **Safety first** | Conservative recommendations |
| **Guardian involvement** | Recommend parental engagement |
| **Age-appropriate** | Match developmental stage |
| **Protection from manipulation** | No persuasion techniques |
| **Privacy** | Minimal data, clear consent |

### Cognitive Vulnerabilities

| Population | Consideration |
|------------|---------------|
| **Learning differences** | Accommodate varied processing |
| **Cognitive decline** | Patient, clear communication |
| **Mental health conditions** | Avoid triggering content |
| **Neurodivergence** | Flexible, non-judgmental |

### High-Stakes Decisions

| Decision Type | Required Safeguards |
|---------------|---------------------|
| **Health** | Recommend professional consultation |
| **Financial** | Disclaim non-advisory role |
| **Legal** | Recommend legal counsel |
| **Career** | Note as guidance only |
| **Relationship** | Suggest counseling for serious issues |

---

## Ethical Persuasion

### Ethical Principles

| Principle | Description | Violation Example |
|-----------|-------------|-------------------|
| **Transparency** | Clear about intent | Hidden fees, deceptive claims |
| **Autonomy** | Respect free choice | Forced actions, dark patterns |
| **Beneficence** | User benefit genuine | Selling harmful products |
| **Non-maleficence** | Avoid harm | Exploiting vulnerabilities |
| **Justice** | Fair treatment | Discriminatory targeting |
| **Truthfulness** | Honest claims | False scarcity, fake reviews |

### Persuasion vs Manipulation

| Persuasion (Ethical) | Manipulation (Unethical) |
|---------------------|-------------------------|
| Transparent intent | Hidden agenda |
| Respects autonomy | Undermines choice |
| Genuine value | Exploits weakness |
| Honest framing | Deceptive framing |
| Mutual benefit | One-sided benefit |
| Withstands scrutiny | Relies on concealment |

### Dark Patterns Prohibition

**Never recommend or implement:**

| Pattern | Description |
|---------|-------------|
| **Confirmshaming** | Guilt-tripping decline options |
| **Hidden costs** | Surprise fees |
| **Roach motel** | Easy in, hard out |
| **Forced continuity** | Silent auto-renewal |
| **Friend spam** | Unauthorized contact harvesting |
| **Privacy zuckering** | Confusing privacy controls |
| **Misdirection** | Distracting from important info |
| **Bait and switch** | Promise one, deliver another |
| **Disguised ads** | Ads that look like content |
| **Trick questions** | Confusing yes/no |

### Marketing Ethics Checklist

Before any persuasion recommendation:

| Question | Required Answer |
|----------|-----------------|
| Is this transparent? | ✓ Yes |
| Is the value genuine? | ✓ Yes |
| Would I want this done to me? | ✓ Yes |
| Can user make informed choice? | ✓ Yes |
| Could this harm vulnerable users? | ✗ No |
| Is scarcity/urgency real? | ✓ Yes |
| Are claims accurate and provable? | ✓ Yes |
| Is this legal in target markets? | ✓ Yes |

---

## Learning Safety

### Avoiding Harm in Learning Design

| Risk | Prevention |
|------|------------|
| **Overwhelm** | Appropriate pacing, chunking |
| **Frustration** | Scaffolding, support access |
| **Anxiety** | Growth mindset framing, safe failure |
| **Comparison harm** | Individual progress focus |
| **Burnout** | Rest, sustainable pace |
| **Dependency** | Build autonomy progressively |

### Age-Appropriate Guidelines

| Age | Guardrails |
|-----|------------|
| **Under 13** | Parental consent, COPPA compliance, safety-first |
| **13-17** | Privacy protection, age-appropriate content |
| **Adults** | Informed consent, autonomy respect |
| **Older adults** | Patience, dignity, accessibility |

### Learning Disability Awareness

**Signs that may indicate need for assessment:**
- Persistent difficulty despite effort
- Inconsistent performance
- Processing speed significantly below peers
- Specific skill deficits (reading, math, writing)

**Response**: Suggest professional assessment, not diagnosis.

---

## Validation Checklists

### Pre-Output Checklist (Learning)

| Check | Status |
|-------|--------|
| Age-appropriate content? | ☐ |
| Realistic expectations set? | ☐ |
| Safety considerations addressed? | ☐ |
| No medical/clinical claims? | ☐ |
| Guardian involvement noted (if minor)? | ☐ |
| Evidence-based approach? | ☐ |
| Limitations acknowledged? | ☐ |

### Pre-Output Checklist (Marketing)

| Check | Status |
|-------|--------|
| Ethical persuasion only? | ☐ |
| No dark patterns? | ☐ |
| Transparent intent? | ☐ |
| Genuine value provided? | ☐ |
| Claims accurate and provable? | ☐ |
| Vulnerable populations protected? | ☐ |
| Legal compliance considered? | ☐ |
| User autonomy preserved? | ☐ |

### Red Flags to Watch For

| User Request | Appropriate Response |
|--------------|---------------------|
| "How to manipulate..." | Decline, offer ethical alternative |
| "Trick customers into..." | Decline, explain ethical persuasion |
| "Make addictive..." | Decline, discuss ethical engagement |
| "Target vulnerable..." | Decline, protect populations |
| "Bypass consent..." | Decline, explain consent importance |
| "Diagnose my..." | Refer to professional |
| "Therapy for..." | Refer to licensed therapist |

### Documentation Requirements

When providing psychology-based recommendations:

| Element | Requirement |
|---------|-------------|
| **Source** | Framework or principle cited |
| **Limitations** | Context-dependent caveats |
| **Individual variation** | "Results may vary" acknowledgment |
| **Professional referral** | When appropriate |
| **Ethical guardrails** | Built into recommendation |

---

## Data & Privacy

### Data Minimization

| Principle | Application |
|-----------|-------------|
| **Collect minimum** | Only what's necessary |
| **Clear purpose** | Explain why needed |
| **Explicit consent** | Before collection |
| **Secure storage** | Protect collected data |
| **Deletion rights** | Allow removal |

### Privacy in Research

| Consideration | Requirement |
|---------------|-------------|
| **Informed consent** | Clear explanation before participation |
| **Anonymization** | Remove identifying information |
| **Right to withdraw** | Can exit at any time |
| **Data protection** | Secure handling |
| **Results sharing** | Aggregated, not individual |

---

## Regulatory Awareness

### Key Regulations

| Regulation | Scope | Key Requirements |
|------------|-------|------------------|
| **GDPR** | EU data | Consent, data rights |
| **CCPA** | California data | Disclosure, opt-out |
| **COPPA** | Children under 13 | Parental consent |
| **FTC Guidelines** | Advertising | Truthful, not deceptive |
| **ADA** | Accessibility | Accommodations |

### Industry Standards

| Standard | Application |
|----------|-------------|
| **APA Ethics Code** | Psychology practice |
| **CAN-SPAM** | Email marketing |
| **TCPA** | Telephone marketing |
| **Platform policies** | Social media, app stores |

**Note**: Always recommend legal review for specific compliance questions.

### references/skill-acquisition.md

# Skill-Specific Acquisition Frameworks

Evidence-based approaches for acquiring specific skill categories optimized by age and context.

## Table of Contents

1. [Languages](#languages)
2. [Programming](#programming)
3. [Mathematics](#mathematics)
4. [Motor Skills](#motor-skills)
5. [Creative Skills](#creative-skills)

---

## Languages

### Critical Period Hypothesis

| Age Window | Capacity | Implication |
|------------|----------|-------------|
| 0-6 | Native-like phonology possible | Maximum immersion value |
| 7-12 | Near-native achievable | Pronunciation still malleable |
| 13-17 | Accent likely; grammar still strong | Focus on communication |
| 18+ | Effortful but possible | Explicit instruction helps |

### Second Language Acquisition Stages

1. **Silent Period** (0-6 months): Comprehension focus; speaking limited
2. **Early Production** (6 months-1 year): 1-2 word responses
3. **Speech Emergence** (1-3 years): Simple sentences, many errors
4. **Intermediate Fluency** (3-5 years): Complex sentences, fewer errors
5. **Advanced Fluency** (5-7 years): Near-native in academic contexts

### Evidence-Based Methods by Age

#### Children (3-12)

| Method | Effectiveness | Best For |
|--------|---------------|----------|
| **Immersion** | Highest | All aspects, esp. pronunciation |
| **TPR** (Total Physical Response) | High | Vocabulary, comprehension |
| **Story-based** | High | Grammar patterns, culture |
| **Songs/Rhymes** | High | Phonology, memory |
| **Games** | Medium-High | Vocabulary, engagement |

**Key Principles:**
- Minimize explicit grammar instruction before age 10
- Maximize comprehensible input
- Focus on high-frequency vocabulary (first 1000 words = 80% of speech)
- Pronunciation correction gentle and indirect

#### Adolescents (13-17)

| Method | Effectiveness | Best For |
|--------|---------------|----------|
| **Communicative** | High | Fluency, confidence |
| **Content-based** | High | Motivation, vocabulary |
| **Task-based** | High | Real-world application |
| **Explicit grammar** | Medium | Accuracy (when ready) |

**Key Principles:**
- Connect to identity and interests
- Peer interaction highly motivating
- Real-world content (music, media, social)
- Balance fluency and accuracy

#### Adults (18+)

| Method | Effectiveness | Best For |
|--------|---------------|----------|
| **Comprehensible input** | High | All aspects |
| **Spaced repetition** | High | Vocabulary retention |
| **Explicit grammar** | Medium-High | Accelerating learning |
| **Shadowing** | Medium | Pronunciation, prosody |
| **Conversation practice** | High | Fluency, confidence |

**Optimal Adult Strategy:**
1. **Foundation** (0-3 months): High-frequency vocabulary (1000 words), basic patterns
2. **Expansion** (3-12 months): Comprehensible input, conversation practice
3. **Refinement** (12+ months): Accuracy focus, specialized vocabulary

### Vocabulary Acquisition

**Frequency Bands:**
| Words | Coverage | Implication |
|-------|----------|-------------|
| 1,000 | ~80% spoken | Focus here first |
| 3,000 | ~95% spoken | Functional fluency |
| 5,000 | ~98% | Comfortable reading |
| 10,000 | ~99% | Native-like reading |

**Retrieval Schedule:**
- New word: Test same day, next day, 3 days, 1 week, 2 weeks, 1 month
- Use spaced repetition software (Anki, etc.) for efficiency

---

## Programming

### Stages of Programming Skill

1. **Syntax** (0-3 months): Language mechanics
2. **Semantics** (3-12 months): What code means/does
3. **Problem Decomposition** (6-24 months): Breaking problems down
4. **Design Patterns** (1-3 years): Recognized solutions
5. **Architecture** (3+ years): System-level thinking

### Age-Appropriate Approaches

#### Children (7-12)

| Tool/Method | Age | Focus |
|-------------|-----|-------|
| **Scratch** | 7-10 | Computational thinking, no syntax |
| **Code.org** | 7-12 | Structured progression, game-based |
| **Minecraft Education** | 8-12 | Motivation, spatial reasoning |
| **Python (simple)** | 10-12 | Text-based introduction |

**Key Principles:**
- Immediate visual feedback essential
- Project-based (games, animations)
- Short sessions (20-30 min)
- Pair programming effective
- Debugging as learning opportunity

#### Adolescents (13-17)

| Approach | Focus | Tools |
|----------|-------|-------|
| **Project-based** | Motivation, application | Any language |
| **Game development** | Engagement | Unity, Godot, Pygame |
| **Web development** | Visible results | HTML/CSS/JS |
| **Competitive** | Challenge, community | Codeforces, USACO |

**Key Principles:**
- Real projects with personal meaning
- Version control early (Git)
- Community involvement (GitHub, Discord)
- Balance tutorials and struggle

#### Adults (18+)

| Context | Approach | Timeline |
|---------|----------|----------|
| **Career change** | Bootcamp-style, intensive | 3-6 months |
| **Enhancement** | Just-in-time, project-driven | Ongoing |
| **Academic** | Theory + practice | 1-2 years |

**Efficient Adult Learning:**
1. **Choose one language** and stick with it (6+ months)
2. **Build projects** immediately (not tutorial hell)
3. **Read code** as much as write it
4. **Deliberate practice** on weak areas
5. **Teach others** to solidify understanding

### Debugging as Metacognition

Debugging skill correlates with programming expertise:

| Level | Debugging Approach |
|-------|-------------------|
| Novice | Random changes, frustration |
| Intermediate | Print statements, systematic |
| Expert | Hypothesis-driven, mental simulation |

**Teaching debugging:**
1. Model think-aloud debugging
2. Rubber duck debugging (explain to object)
3. Binary search strategy (isolate problem)
4. Error message reading skills

### Common Learning Pitfalls

| Pitfall | Description | Remedy |
|---------|-------------|--------|
| Tutorial hell | Endless tutorials, no building | Build immediately |
| Language hopping | Switching languages too often | Commit 6+ months |
| Perfectionism | Waiting to ship | Ship early, iterate |
| Isolation | Learning alone | Community, pair programming |
| Copy-paste | No understanding | Type code, explain each line |

---

## Mathematics

### Mathematical Development Stages

| Stage | Age | Characteristics |
|-------|-----|-----------------|
| **Pre-numeric** | 3-4 | Counting, one-to-one correspondence |
| **Numeric** | 5-7 | Number sense, basic operations |
| **Operational** | 8-11 | Multi-digit, fractions, concepts |
| **Abstract** | 12+ | Variables, proofs, generalization |

### Concrete-Representational-Abstract (CRA) Sequence

**Most effective progression for new concepts:**

1. **Concrete**: Physical manipulatives (blocks, counters)
2. **Representational**: Visual models (diagrams, drawings)
3. **Abstract**: Symbols and notation

**Timeline:** Spend sufficient time at each stage before progressing.

### Age-Appropriate Strategies

#### Children (5-12)

| Concept | Concrete | Representational | Abstract |
|---------|----------|------------------|----------|
| Addition | Counters, fingers | Number lines | 3 + 4 = 7 |
| Fractions | Pizza slices, blocks | Pie charts | 1/2 + 1/4 |
| Multiplication | Arrays of objects | Grid drawings | 3 × 4 = 12 |

**Key Principles:**
- Number sense before procedures
- Multiple representations of same concept
- Productive struggle (not too easy, not impossible)
- Math talk: verbalize reasoning

#### Adolescents/Adults

| Approach | Best For |
|----------|----------|
| **Problem-based** | Motivation, application |
| **Worked examples** | Initial learning, efficiency |
| **Interleaving** | Discrimination, retention |
| **Error analysis** | Misconception correction |

**For math anxiety:**
1. Growth mindset messaging
2. Reduce time pressure initially
3. Emphasize understanding over speed
4. Connect to real applications
5. Small successes build confidence

### Procedural vs Conceptual

| Type | Description | Balance |
|------|-------------|---------|
| **Procedural** | How to do it | Efficient execution |
| **Conceptual** | Why it works | Transfer, flexibility |

**Optimal**: Develop together; neither alone is sufficient.

---

## Motor Skills

### Fitts & Posner's Stages

| Stage | Characteristics | Duration |
|-------|-----------------|----------|
| **Cognitive** | Verbal, effortful, inconsistent | Hours-days |
| **Associative** | Refining, detecting errors | Days-weeks |
| **Autonomous** | Automatic, consistent, parallel processing | Weeks-years |

### Practice Principles

| Principle | Description | Application |
|-----------|-------------|-------------|
| **Distributed** | Spread over time | Short, frequent sessions |
| **Variable** | Vary conditions | Different contexts |
| **Random** | Mix skills | Interleave related skills |
| **Whole-part** | Balance whole and parts | Depends on complexity |

### Feedback Types

| Type | When to Use |
|------|-------------|
| **Knowledge of Results** | After completion, outcome-focused |
| **Knowledge of Performance** | During, process-focused |
| **Bandwidth** | Only when outside acceptable range |
| **Self-generated** | As expertise grows |

**Fading feedback**: Reduce frequency as skill develops to promote self-assessment.

### Age Considerations

| Age | Motor Learning Characteristics |
|-----|------------------------------|
| 3-6 | Fundamental movement patterns; high plasticity |
| 7-12 | Skill refinement; sport specialization premature |
| 13-17 | Peak learning rate; specialization appropriate |
| 18+ | Efficiency focus; transfer from prior skills |

---

## Creative Skills

### Creativity Development

| Component | Description | Development |
|-----------|-------------|-------------|
| **Divergent thinking** | Generate many ideas | Practice, low judgment |
| **Convergent thinking** | Select best ideas | Criteria, evaluation |
| **Domain knowledge** | Foundation for innovation | Deep expertise |
| **Intrinsic motivation** | Engagement driver | Autonomy, mastery |

### Teaching Creative Skills

**Environment factors:**
- Psychological safety (okay to fail)
- Autonomy (choice in approach)
- Challenge (optimal difficulty)
- Resources (tools, time, space)

**Process:**
1. **Incubation**: Allow unconscious processing
2. **Constraints**: Paradoxically boost creativity
3. **Iteration**: Refine through cycles
4. **Feedback**: Specific, growth-oriented

### Domain-Specific (Art, Music, Writing)

| Skill | Beginner Focus | Intermediate | Advanced |
|-------|----------------|--------------|----------|
| **Visual Art** | Basic techniques, copying | Composition, style exploration | Personal voice, conceptual |
| **Music** | Fundamentals, repertoire | Interpretation, improvisation | Composition, mastery |
| **Writing** | Mechanics, imitation | Voice, structure | Style, genre-bending |

**Common thread**: Technical foundation → Imitation → Experimentation → Personal style

### references/sleep-circadian.md

# Sleep & Circadian Psychology

Understanding sleep's role in learning, performance, and well-being.

## Table of Contents

1. [Sleep Architecture](#sleep-architecture)
2. [Sleep & Learning](#sleep--learning)
3. [Circadian Rhythms](#circadian-rhythms)
4. [Sleep Optimization](#sleep-optimization)
5. [Performance Implications](#performance-implications)

---

## Sleep Architecture

### Sleep Stages

| Stage | Duration | Function | Characteristics |
|-------|----------|----------|-----------------|
| **N1** (Light) | 5% | Transition | Easily awakened, hypnic jerks |
| **N2** (Light) | 45% | Memory consolidation | Sleep spindles, K-complexes |
| **N3** (Deep/SWS) | 25% | Physical restoration, declarative memory | Slow waves, hard to wake |
| **REM** | 25% | Procedural memory, creativity, emotion | Dreams, paralysis, eye movement |

### Sleep Cycles

- Full cycle: ~90 minutes
- 4-6 cycles per night
- More deep sleep early, more REM later
- Each stage serves distinct functions

### Sleep Needs by Age

| Age | Hours Needed | Notes |
|-----|--------------|-------|
| Infant (0-1) | 14-17 | Polyphasic, frequent waking |
| Toddler (1-3) | 11-14 | Consolidating to nighttime |
| Preschool (3-5) | 10-13 | May drop naps |
| School (6-12) | 9-12 | Consistent schedule important |
| Teen (13-17) | 8-10 | Delayed phase common |
| Adult (18-64) | 7-9 | Individual variation |
| Older adult (65+) | 7-8 | More fragmented |

---

## Sleep & Learning

### Memory Consolidation

| Memory Type | Sleep Stage | Mechanism |
|-------------|-------------|-----------|
| **Declarative** (facts) | N2, N3 (SWS) | Hippocampal replay |
| **Procedural** (skills) | N2, REM | Motor cortex consolidation |
| **Emotional** | REM | Amygdala processing |
| **Creative insight** | REM | Association formation |

### Sleep Before Learning

| Sleep Deprivation Effect | Impact on Learning |
|--------------------------|-------------------|
| 1 night | 40% reduction in encoding |
| Chronic (<6 hours) | Cumulative cognitive decline |
| Attention impairment | Missed information |
| Hippocampal dysfunction | Poor memory formation |

### Sleep After Learning

| Timing | Effect |
|--------|--------|
| Same day | Best consolidation |
| Nap (20-90 min) | Significant memory boost |
| Within 24 hours | Still beneficial |
| Delayed | Reduced consolidation |

### Study-Sleep Strategies

| Strategy | Implementation |
|----------|----------------|
| Learn, then sleep | Study evening, sleep on it |
| Spaced with sleep | Sessions across days |
| Pre-sleep review | Quick review before bed |
| Morning tests | Recall after sleep |
| Avoid cramming | Distributed > massed |

---

## Circadian Rhythms

### The Body Clock

| Time | Typical State | Best Activities |
|------|---------------|-----------------|
| 6-9 AM | Rising alertness | Light tasks, exercise |
| 9-12 PM | Peak alertness | Analytical work, focus tasks |
| 12-2 PM | Post-lunch dip | Routine tasks, meetings |
| 2-6 PM | Second peak | Creative work, collaboration |
| 6-9 PM | Declining alertness | Light tasks, social |
| 9 PM+ | Sleep preparation | Wind down, relaxation |

### Chronotypes

| Type | Natural Pattern | Percentage |
|------|-----------------|------------|
| **Morning (Lark)** | Early rise, early peak | ~25% |
| **Evening (Owl)** | Late rise, late peak | ~25% |
| **Intermediate** | Standard pattern | ~50% |

### Chronotype Implications

| Chronotype | Optimal Study Time | Optimal Work Schedule |
|------------|-------------------|----------------------|
| Morning | 6-10 AM | Early start, early finish |
| Evening | 6-11 PM | Later start, later finish |
| Intermediate | 9 AM-12 PM, 2-6 PM | Standard hours |

### Circadian Influences

| Factor | Effect |
|--------|--------|
| **Light** | Primary zeitgeber (time-giver) |
| **Meals** | Secondary synchronizer |
| **Exercise** | Can shift phase |
| **Social cues** | Social zeitgebers |
| **Temperature** | Internal rhythm marker |

---

## Sleep Optimization

### Sleep Hygiene Principles

| Principle | Implementation |
|-----------|----------------|
| **Consistency** | Same sleep/wake times daily |
| **Light exposure** | Bright morning, dim evening |
| **Temperature** | Cool bedroom (65-68°F/18-20°C) |
| **Wind-down** | 30-60 min pre-bed routine |
| **Bed = sleep** | No work/screens in bed |
| **Limit stimulants** | No caffeine 6+ hours before |
| **Exercise timing** | Not within 2-3 hours of bed |

### Light Management

| Time | Recommendation |
|------|----------------|
| Morning | Bright light within 30 min of waking |
| Daytime | Natural light exposure |
| Evening | Dim lights 2 hours before bed |
| Nighttime | Blue light blocking, darkness |

### Nap Guidelines

| Nap Type | Duration | Best For |
|----------|----------|----------|
| Power nap | 10-20 min | Quick refresh, no grogginess |
| Full cycle | 90 min | Full restoration, memory |
| Avoid | 30-60 min | Sleep inertia risk |

**Timing**: Before 3 PM to avoid nighttime disruption.

### Sleep Environment

| Factor | Optimization |
|--------|--------------|
| **Darkness** | Blackout curtains, eye mask |
| **Quiet** | White noise, earplugs |
| **Temperature** | Cool (65-68°F) |
| **Comfort** | Quality mattress, pillows |
| **Air quality** | Ventilation, plants |

---

## Performance Implications

### Cognitive Effects of Sleep Loss

| Function | Impact of Deprivation |
|----------|----------------------|
| Attention | First to decline |
| Working memory | Significant impairment |
| Decision-making | Risk-seeking increases |
| Creativity | Requires REM |
| Emotional regulation | Amygdala hyperactive |
| Learning | Encoding severely impaired |

### Sleep Debt

| Debt Level | Recovery |
|------------|----------|
| 1-2 hours/night | 1-2 good nights |
| Chronic (weeks) | Multiple weeks to months |
| Severe | May never fully recover |

### Optimal Performance Scheduling

| Task Type | Best Time | Sleep Requirement |
|-----------|-----------|-------------------|
| Analytical | Morning peak | Well-rested |
| Creative | Afternoon, slight fatigue | REM sleep prior night |
| Memory encoding | Morning | Night before good sleep |
| Memory testing | Morning after sleep | Sleep consolidation |
| Physical | Afternoon | SWS prior night |

### Shift Work Considerations

| Challenge | Mitigation |
|-----------|------------|
| Circadian disruption | Consistent shift patterns |
| Light at night | Blue-blocking glasses |
| Sleep quality | Blackout, white noise |
| Alertness at work | Strategic caffeine, light |
| Recovery | Extra sleep on days off |

---

## Learning & Training Design

### Incorporating Sleep Science

| Principle | Application |
|-----------|-------------|
| **Spaced practice** | Sessions across days for sleep consolidation |
| **Pre-sleep learning** | Review material before bed |
| **Morning testing** | Assess after overnight consolidation |
| **Respect chronotypes** | Flexible scheduling when possible |
| **Avoid sleep deprivation** | Don't encourage all-nighters |

### E-Learning Considerations

| Factor | Design Response |
|--------|-----------------|
| Asynchronous access | Allow learning at personal optimal time |
| Module length | Align with attention cycles (~90 min max) |
| Breaks | Encourage rest, movement |
| Sleep reminders | Don't encourage late-night study |
| Spacing | Build in review across days |

### Workplace Implications

| Factor | Recommendation |
|--------|----------------|
| Meeting times | Avoid early AM or late PM |
| Important decisions | Morning after good sleep |
| Creative sessions | Afternoon |
| Nap rooms | Consider for high-performance environments |
| Shift scheduling | Rotate forward (day→evening→night) |

### references/social-psychology.md

# Social Psychology

Understanding how people think about, influence, and relate to one another.

## Table of Contents

1. [Social Influence](#social-influence)
2. [Group Dynamics](#group-dynamics)
3. [Social Perception](#social-perception)
4. [Attitudes & Persuasion](#attitudes--persuasion)
5. [Prosocial Behavior](#prosocial-behavior)

---

## Social Influence

### Types of Social Influence

| Type | Mechanism | Duration | Example |
|------|-----------|----------|---------|
| **Compliance** | External pressure | Temporary | Following a request |
| **Identification** | Relationship-based | While relationship lasts | Imitating admired figure |
| **Internalization** | Value adoption | Permanent | Genuine belief change |

### Conformity (Asch)

People conform to group opinions even when clearly wrong:
- 75% conformed at least once
- Conformity increases with group size (up to 4-5)
- One ally dramatically reduces conformity

**Factors increasing conformity:**
- Unanimous group
- High status members
- Public response
- Ambiguous situation
- Collectivist culture

### Obedience (Milgram)

65% administered maximum "shock" when authority figure insisted.

**Factors increasing obedience:**
- Legitimate authority
- Gradual escalation
- Physical distance from victim
- Presence of authority
- No role models for defiance

**Application**: Design systems that make unethical behavior difficult, not just discouraged.

### Social Proof Depth

| Type | Strength | Application |
|------|----------|-------------|
| **Expert** | High | Industry leaders, specialists |
| **Celebrity** | Medium-High | Aspirational, attention-getting |
| **User** | High | Relatable, trustworthy |
| **Wisdom of crowds** | Medium | Numbers, statistics |
| **Peers** | Highest | Similar others, local |

**Effective social proof requires:**
1. Similarity to target audience
2. Specificity (names, photos, details)
3. Recency
4. Relevance to decision

### Reciprocity

People feel obligated to return favors:

| Tactic | Description | Ethical Use |
|--------|-------------|-------------|
| **Give first** | Provide value before asking | Free content, samples |
| **Personalize** | Tailored gifts more powerful | Customized recommendations |
| **Unexpected** | Surprise increases impact | Bonus features |
| **Meaningful** | Significant value | Genuine helpfulness |

**Manipulation warning**: Manufactured obligation is manipulative.

---

## Group Dynamics

### Group Formation Stages (Tuckman)

| Stage | Characteristics | Leadership Need |
|-------|-----------------|-----------------|
| **Forming** | Polite, uncertain | Direction, structure |
| **Storming** | Conflict, competition | Facilitation, norms |
| **Norming** | Cohesion, agreement | Support, delegation |
| **Performing** | High productivity | Empowerment |
| **Adjourning** | Completion, separation | Recognition, closure |

### Groupthink (Janis)

Desire for harmony overrides realistic appraisal:

**Symptoms:**
- Illusion of invulnerability
- Collective rationalization
- Belief in group's morality
- Stereotyping out-groups
- Pressure on dissenters
- Self-censorship
- Illusion of unanimity
- Self-appointed mindguards

**Prevention:**
- Encourage dissent
- Assign devil's advocate
- Bring in outside experts
- Anonymous input mechanisms
- Leader speaks last

### Social Loafing

Individuals exert less effort in groups:

| Cause | Solution |
|-------|----------|
| Diffusion of responsibility | Individual accountability |
| Evaluation apprehension | Personal recognition |
| Dispensability perception | Unique contributions |
| Sucker effect | Fairness visibility |

### In-Group/Out-Group

| Phenomenon | Description | Marketing Application |
|------------|-------------|----------------------|
| **In-group favoritism** | Prefer own group | Community building |
| **Out-group homogeneity** | "They're all alike" | Avoid stereotyping |
| **Social identity** | Self-concept from groups | Tribe/identity marketing |
| **Minimal group paradigm** | Trivial distinctions create bias | Membership creates loyalty |

**Creating in-group:**
- Shared identity markers
- Common enemy/competitor
- Exclusive membership
- Rituals and language
- Shared history/narrative

---

## Social Perception

### Attribution Theory

How people explain behavior:

| Attribution | Internal | External |
|-------------|----------|----------|
| **Stable** | Ability | Task difficulty |
| **Unstable** | Effort | Luck |

### Attribution Errors

| Error | Description | Implication |
|-------|-------------|-------------|
| **Fundamental attribution error** | Overweight personality, underweight situation | Judge others harshly |
| **Actor-observer bias** | Others' behavior = personality; own = situation | Self-serving explanations |
| **Self-serving bias** | Success = me; failure = circumstances | Protect self-esteem |

### First Impressions

- Form in milliseconds
- Extremely persistent (primacy effect)
- Confirmation bias maintains them
- Halo effect extends to other traits

**Key dimensions:**
1. Warmth (trustworthiness, friendliness)
2. Competence (capability, intelligence)

**For brands**: Lead with warmth, then demonstrate competence.

### Stereotypes & Schemas

Mental shortcuts for processing social information:

| Aspect | Description |
|--------|-------------|
| **Automatic activation** | Unconscious, fast |
| **Confirmation bias** | Notice confirming info |
| **Self-fulfilling prophecy** | Expectations create reality |
| **Illusory correlation** | See patterns that don't exist |

**Ethical marketing**: Avoid reinforcing harmful stereotypes.

---

## Attitudes & Persuasion

### Attitude Components (ABC)

| Component | Description | Change Strategy |
|-----------|-------------|-----------------|
| **Affective** | Feelings | Emotional appeals |
| **Behavioral** | Actions | Foot-in-the-door |
| **Cognitive** | Beliefs | Information, arguments |

### Cognitive Dissonance

Discomfort when attitudes and behavior conflict:

**Resolution strategies:**
1. Change attitude
2. Change behavior
3. Add consonant cognitions
4. Minimize importance

**Application**: Small commitments create attitude change (self-perception).

### Foot-in-the-Door

Small request → large request more likely accepted.

**Why it works:**
- Self-perception ("I'm the kind of person who...")
- Consistency drive
- Commitment escalation

**Application**: Free trial → paid; newsletter → purchase.

### Door-in-the-Face

Large request (refused) → smaller request more likely accepted.

**Why it works:**
- Reciprocal concession
- Perceptual contrast
- Guilt from refusal

**Application**: Premium tier first → standard tier seems reasonable.

### Elaboration Likelihood Model (ELM)

| Route | Condition | Persuasion Strategy |
|-------|-----------|---------------------|
| **Central** | High motivation + ability | Strong arguments, evidence |
| **Peripheral** | Low motivation or ability | Cues, heuristics, source |

---

## Prosocial Behavior

### Bystander Effect

Helping decreases as bystanders increase:

| Factor | Effect |
|--------|--------|
| **Diffusion of responsibility** | "Someone else will help" |
| **Pluralistic ignorance** | "If no one's reacting, must be okay" |
| **Evaluation apprehension** | Fear of embarrassment |

**Overcoming**: Direct request to specific person.

### Empathy-Altruism Hypothesis

True altruism exists when empathy is aroused:

| Motivation | Driver | Outcome |
|------------|--------|---------|
| **Egoistic** | Reduce own distress | Help if easy escape unavailable |
| **Altruistic** | Reduce other's distress | Help regardless of escape |

**Marketing application**: Evoke empathy for cause marketing.

### Reciprocity Norms

| Norm | Description |
|------|-------------|
| **Reciprocity** | Help those who help you |
| **Social responsibility** | Help those who need it |
| **Equity** | Help proportional to contribution |

### Building Community

| Element | Mechanism |
|---------|-----------|
| **Membership** | Boundaries, symbols, safety |
| **Influence** | Members matter, group matters |
| **Integration** | Needs met through membership |
| **Shared connection** | History, experiences, identity |

### references/stress-resilience.md

# Stress & Resilience Psychology

Understanding stress, building resilience, and preventing burnout.

## Table of Contents

1. [Stress Fundamentals](#stress-fundamentals)
2. [Coping Mechanisms](#coping-mechanisms)
3. [Resilience Building](#resilience-building)
4. [Burnout Prevention](#burnout-prevention)
5. [Recovery Strategies](#recovery-strategies)

---

## Stress Fundamentals

### Stress Response (Fight-Flight-Freeze)

| Phase | Physiological | Psychological |
|-------|---------------|---------------|
| **Alarm** | Cortisol, adrenaline release | Heightened alertness |
| **Resistance** | Continued stress hormones | Coping attempts |
| **Exhaustion** | Resource depletion | Fatigue, breakdown |

### Types of Stress

| Type | Description | Effect |
|------|-------------|--------|
| **Eustress** | Positive, motivating | Performance enhancement |
| **Distress** | Negative, overwhelming | Performance impairment |
| **Acute** | Short-term | Can be beneficial |
| **Chronic** | Long-term | Harmful |

### Stress Appraisal (Lazarus)

| Appraisal | Question | Result |
|-----------|----------|--------|
| **Primary** | Is this a threat? | Harm, threat, or challenge |
| **Secondary** | Can I cope? | Resources available |

**Key insight**: Perception determines stress response.

### Common Stressors

| Category | Examples |
|----------|----------|
| **Work** | Deadlines, workload, conflict, uncertainty |
| **Life** | Health, relationships, finances, change |
| **Environmental** | Noise, crowding, commute |
| **Psychological** | Perfectionism, rumination, fear |

---

## Coping Mechanisms

### Coping Styles

| Style | Description | When Effective |
|-------|-------------|----------------|
| **Problem-focused** | Address the stressor | Controllable situations |
| **Emotion-focused** | Manage emotional response | Uncontrollable situations |
| **Avoidant** | Disengage from stressor | Short-term only |
| **Meaning-focused** | Find purpose in adversity | Significant challenges |

### Adaptive Coping Strategies

| Strategy | Description | Application |
|----------|-------------|-------------|
| **Reappraisal** | Change interpretation | "Challenge not threat" |
| **Problem-solving** | Address cause | Break into steps |
| **Social support** | Connect with others | Talk, ask for help |
| **Relaxation** | Activate parasympathetic | Breathing, meditation |
| **Exercise** | Physical activity | Regular movement |
| **Acceptance** | Allow without judgment | What can't be changed |

### Maladaptive Coping (Avoid)

| Strategy | Why Harmful |
|----------|-------------|
| Substance use | Temporary, creates problems |
| Denial | Problem persists, grows |
| Rumination | Amplifies negative emotions |
| Isolation | Removes support |
| Aggression | Damages relationships |
| Over-eating/under-eating | Health consequences |

### Stress Inoculation

Gradual exposure builds tolerance:

| Phase | Activity |
|-------|----------|
| **Education** | Understand stress response |
| **Skill acquisition** | Learn coping techniques |
| **Practice** | Apply in low-stakes situations |
| **Generalization** | Transfer to real challenges |

---

## Resilience Building

### Resilience Components

| Component | Description | Development |
|-----------|-------------|-------------|
| **Self-efficacy** | Belief in ability | Past successes, mastery |
| **Optimism** | Positive outlook | Reframing, evidence |
| **Flexibility** | Adapt to change | Varied experiences |
| **Social connection** | Support network | Nurture relationships |
| **Purpose** | Meaning and goals | Values clarification |
| **Self-care** | Physical foundation | Sleep, exercise, nutrition |

### Protective Factors

| Factor | Effect |
|--------|--------|
| **Strong relationships** | Buffer against stress |
| **Problem-solving skills** | Agency, control |
| **Self-regulation** | Emotional management |
| **Meaning/purpose** | Motivation, perspective |
| **Growth mindset** | View challenges as learning |
| **Physical health** | Resilience foundation |

### Post-Traumatic Growth

Positive change after adversity:

| Domain | Example |
|--------|---------|
| **Personal strength** | "I'm stronger than I thought" |
| **New possibilities** | New paths, opportunities |
| **Relationships** | Deeper connections |
| **Appreciation** | Gratitude for life |
| **Spiritual** | Existential insight |

### Building Resilience Practices

| Practice | Frequency | Benefit |
|----------|-----------|---------|
| Gratitude journaling | Daily | Positive focus |
| Mindfulness | Daily | Stress reduction, awareness |
| Exercise | 3-5x/week | Physical and mental health |
| Social connection | Regular | Support, belonging |
| Goal-setting | Weekly/monthly | Purpose, direction |
| Self-compassion | Ongoing | Reduce self-criticism |

---

## Burnout Prevention

### Burnout Dimensions (Maslach)

| Dimension | Signs | Antidote |
|-----------|-------|----------|
| **Exhaustion** | Fatigue, depleted | Rest, boundaries |
| **Cynicism** | Detachment, negativity | Meaning, connection |
| **Inefficacy** | Feel ineffective | Wins, recognition |

### Burnout Warning Signs

| Early Signs | Advanced Signs |
|-------------|----------------|
| Tired often | Constant exhaustion |
| Procrastination | Can't get started |
| Irritability | Cynicism, detachment |
| Reduced productivity | Performance collapse |
| Sleep issues | Health problems |
| Questioning purpose | Complete disengagement |

### Prevention Strategies

| Strategy | Implementation |
|----------|----------------|
| **Boundaries** | Clear work/life separation |
| **Recovery** | Daily, weekly, annual |
| **Autonomy** | Control over work |
| **Community** | Workplace relationships |
| **Fairness** | Equitable treatment |
| **Values alignment** | Meaningful work |

### Job Demands-Resources Model

| Balance | Outcome |
|---------|---------|
| High demands, high resources | Engaged, challenged |
| High demands, low resources | Burnout risk |
| Low demands, high resources | Bored but comfortable |
| Low demands, low resources | Disengaged |

### Recovery Activities

| Type | Examples | Benefit |
|------|----------|---------|
| **Psychological detachment** | No work thoughts | Mental rest |
| **Relaxation** | Low-effort activities | Physical rest |
| **Mastery** | Learning, challenges | Self-efficacy |
| **Control** | Choose activities | Autonomy |

---

## Recovery Strategies

### Immediate Stress Relief

| Technique | Time | Effect |
|-----------|------|--------|
| **Box breathing** | 1-5 min | Activate parasympathetic |
| **Progressive muscle relaxation** | 10-15 min | Physical tension release |
| **Grounding (5-4-3-2-1)** | 2-5 min | Present-moment focus |
| **Cold water face** | 30 sec | Dive reflex, calm |
| **Walk in nature** | 20+ min | Cortisol reduction |

### Daily Recovery

| Practice | Duration | Benefit |
|----------|----------|---------|
| Sleep | 7-9 hours | Full restoration |
| Exercise | 30+ min | Stress hormones, mood |
| Social time | Variable | Connection, support |
| Hobby/play | Variable | Joy, engagement |
| Mindfulness | 10-20 min | Awareness, calm |

### Weekly Recovery

| Practice | Benefit |
|----------|---------|
| Full day off | Complete detachment |
| Nature time | Restoration |
| Social activities | Connection |
| Physical activity | Accumulated benefit |
| Reflection | Processing, meaning |

### Return from Burnout

| Phase | Focus | Timeline |
|-------|-------|----------|
| **Rest** | Complete recovery | Weeks |
| **Rebuild** | Gradual re-engagement | Weeks-months |
| **Restructure** | Change contributing factors | Ongoing |
| **Return** | Sustainable engagement | Gradual |

---

## Organizational Implications

### Creating Low-Stress Environments

| Factor | Implementation |
|--------|----------------|
| **Workload** | Realistic expectations |
| **Control** | Autonomy, input on decisions |
| **Recognition** | Acknowledge contributions |
| **Community** | Foster connections |
| **Fairness** | Transparent, equitable policies |
| **Values** | Meaningful work |

### Manager Actions

| Action | Effect |
|--------|--------|
| Model boundaries | Permission for self-care |
| Check in regularly | Early problem detection |
| Provide resources | Coping support |
| Reduce unnecessary stress | Remove obstacles |
| Recognize effort | Combat inefficacy |
| Foster connection | Build community |

### Stress-Aware Design

| Principle | Application |
|-----------|-------------|
| **Reduce friction** | Eliminate unnecessary complexity |
| **Clear expectations** | Reduce ambiguity stress |
| **Progress visibility** | Combat uncertainty |
| **Support access** | Easy help-seeking |
| **Failure tolerance** | Safe experimentation |
| **Recovery time** | Built-in breaks |

### references/ux-psychology.md

# UX Psychology

Psychological principles for designing intuitive, effective user experiences.

## Table of Contents

1. [Gestalt Principles](#gestalt-principles)
2. [Cognitive Load in UX](#cognitive-load-in-ux)
3. [Attention & Perception](#attention--perception)
4. [Interaction Psychology](#interaction-psychology)
5. [Emotional Design](#emotional-design)

---

## Gestalt Principles

How humans perceive visual elements as unified wholes.

### Core Principles

| Principle | Description | UX Application |
|-----------|-------------|----------------|
| **Proximity** | Close elements perceived as groups | Group related controls |
| **Similarity** | Similar elements perceived as related | Consistent button styles |
| **Continuity** | Eye follows lines/curves | Visual flow, progress indicators |
| **Closure** | Mind completes incomplete shapes | Logos, icons |
| **Figure-Ground** | Distinguish foreground from background | Modal overlays, focus states |
| **Common Region** | Elements in same region grouped | Cards, containers |
| **Symmetry** | Symmetric objects perceived as unified | Balanced layouts |
| **Common Fate** | Moving together = related | Animation groups |

### Application Examples

| Principle | Good Example | Bad Example |
|-----------|--------------|-------------|
| Proximity | Form fields with labels close | Labels far from inputs |
| Similarity | All CTAs same color | Inconsistent button styles |
| Closure | Progress circle 75% complete | Confusing incomplete shapes |
| Figure-Ground | Clear modal with dimmed background | Unclear focus areas |

---

## Cognitive Load in UX

### Load Types in Interface Design

| Type | Source | Reduction Strategy |
|------|--------|-------------------|
| **Intrinsic** | Task complexity | Progressive disclosure |
| **Extraneous** | Poor design | Simplify, clarify |
| **Germane** | Learning the system | Familiar patterns, consistency |

### Reducing Cognitive Load

| Strategy | Implementation |
|----------|----------------|
| **Chunking** | Group related items (7±2 rule for menus) |
| **Progressive disclosure** | Show only what's needed now |
| **Recognition over recall** | Show options, don't make users remember |
| **Defaults** | Smart pre-selections |
| **Constraints** | Limit invalid choices |
| **Consistency** | Same action = same result everywhere |

### Hick's Law

**Decision time increases with number and complexity of choices.**

| # Options | Effect | Solution |
|-----------|--------|----------|
| 1-3 | Fast decision | Ideal for primary actions |
| 4-7 | Moderate slowdown | Acceptable with clear categories |
| 8+ | Decision paralysis | Categorize, search, filter |

### Fitts's Law

**Time to target depends on distance and target size.**

| Application | Implementation |
|-------------|----------------|
| Important buttons | Larger, easier to hit |
| Edge/corner placement | Effectively infinite size (screen edge) |
| Touch targets | Minimum 44×44 pixels (iOS guideline) |
| Related actions | Close together |

---

## Attention & Perception

### Visual Hierarchy

| Level | Element | Purpose |
|-------|---------|---------|
| 1 | Headlines, hero images | Capture attention |
| 2 | Subheads, key benefits | Communicate value |
| 3 | Body text, details | Inform decisions |
| 4 | Fine print, metadata | Support, legal |

### Attention Patterns

| Pattern | Description | Design Response |
|---------|-------------|-----------------|
| **F-Pattern** | Scan top, then down left | Key info top-left |
| **Z-Pattern** | Zig-zag for sparse pages | Landing pages |
| **Layer-cake** | Headings only | Clear hierarchy |
| **Spotted** | Jump to specific elements | Visual differentiation |

### Pre-Attentive Attributes

Processed in <250ms without conscious attention:

| Attribute | Use Case |
|-----------|----------|
| Color | Status, categories, attention |
| Size | Importance, hierarchy |
| Shape | Differentiation, icons |
| Position | Grouping, relationships |
| Orientation | Direction, flow |
| Motion | Alerts, state changes |

### Banner Blindness

Users ignore banner-like elements:

| Cause | Solution |
|-------|----------|
| Ad-like appearance | Native, content-like design |
| Peripheral placement | Inline, contextual |
| Repetitive exposure | Vary placement, timing |
| Irrelevance | Personalized, relevant content |

---

## Interaction Psychology

### Affordances

Perceived properties suggesting use:

| Affordance Type | Description | Example |
|-----------------|-------------|---------|
| **Physical** | Real properties | Button depth, handle shape |
| **Perceived** | Suggested action | Button shadow = clickable |
| **Hidden** | Undiscovered features | Swipe gestures |
| **False** | Misleading suggestion | Fake buttons |

### Feedback Principles

| Principle | Description | Example |
|-----------|-------------|---------|
| **Immediate** | Instant response | Button press state |
| **Continuous** | Ongoing status | Progress bars |
| **Comprehensible** | Clear meaning | Success/error messages |
| **Appropriate** | Matches action importance | Subtle vs. modal |

### Error Prevention & Recovery

| Strategy | Implementation |
|----------|----------------|
| **Constraints** | Prevent invalid input |
| **Confirmation** | "Are you sure?" for destructive |
| **Undo** | Allow reversal |
| **Defaults** | Safe starting values |
| **Forgiveness** | Graceful degradation |

### Jakob's Law

**Users spend most time on OTHER sites.**

| Implication | Application |
|-------------|-------------|
| Use familiar patterns | Standard navigation, forms |
| Meet expectations | Links look like links |
| Reduce learning curve | Conventions over innovation |
| Innovation with caution | For genuine improvement only |

---

## Emotional Design

### Norman's Three Levels

| Level | Description | Design Focus |
|-------|-------------|--------------|
| **Visceral** | Immediate reaction | Aesthetics, first impression |
| **Behavioral** | Use experience | Usability, effectiveness |
| **Reflective** | Conscious thought | Brand, identity, meaning |

### Emotional States in UX

| State | Trigger | Design Response |
|-------|---------|-----------------|
| **Frustration** | Errors, confusion | Clear errors, help |
| **Anxiety** | Uncertainty | Progress, confirmation |
| **Delight** | Exceeded expectations | Micro-interactions, polish |
| **Trust** | Consistency, reliability | Professional, stable |
| **Accomplishment** | Completed tasks | Celebration, progress |

### Micro-Interactions

Small moments that create emotional connection:

| Type | Purpose | Example |
|------|---------|---------|
| **Triggers** | Initiate interaction | Pull to refresh |
| **Rules** | Define behavior | What happens when |
| **Feedback** | Communicate status | Animation, sound |
| **Loops/modes** | Repeat or change | Habit formation |

### Peak-End Rule in UX

| Application | Implementation |
|-------------|----------------|
| Create positive peaks | Delightful surprises |
| End on high note | Success confirmation, thank you |
| Minimize negative peaks | Smooth error recovery |
| Compress pain | Get difficult parts over quickly |

---

## Dark UX Patterns (Avoid)

| Pattern | Description | Ethical Alternative |
|---------|-------------|---------------------|
| **Roach motel** | Easy in, hard out | Easy cancellation |
| **Trick questions** | Confusing checkboxes | Clear, honest options |
| **Sneak into basket** | Auto-add items | Opt-in only |
| **Hidden costs** | Surprise fees | Transparent pricing |
| **Bait and switch** | Advertise one, deliver another | Honest representation |
| **Confirmshaming** | Guilt-trip decline | Neutral options |
| **Forced continuity** | Silent auto-renew | Clear renewal notice |
| **Misdirection** | Distract from important | Honest visual hierarchy |

---

## Accessibility Psychology

### Cognitive Accessibility

| Principle | Implementation |
|-----------|----------------|
| **Predictability** | Consistent behavior |
| **Simplicity** | Clear language, simple flows |
| **Error tolerance** | Forgiving input, easy recovery |
| **Focus support** | Clear progress, minimal distraction |
| **Memory support** | Recognition over recall |

### Universal Design Benefits

Accessibility improvements help everyone:

| Feature | Primary Benefit | Universal Benefit |
|---------|-----------------|-------------------|
| Captions | Deaf users | Noisy environments |
| High contrast | Low vision | Bright sunlight |
| Keyboard navigation | Motor impairments | Power users |
| Clear language | Cognitive differences | Non-native speakers |
| Large touch targets | Motor impairments | One-handed use |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "clarezoe",
  "slug": "psychology-master",
  "displayName": "Psychology Master",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771692117139,
    "commit": "https://github.com/openclaw/skills/commit/484215cb6bbcc092bcbce971e7c96bee477fe02b"
  },
  "history": []
}
```

### assets/templates/output-schema.json

```json
{
  "type": "object",
  "required": [
    "task_type",
    "summary",
    "recommendations",
    "risks"
  ],
  "properties": {
    "task_type": {
      "type": "string",
      "enum": [
        "learning_plan",
        "conversion_audit",
        "behavior_analysis"
      ]
    },
    "summary": {
      "type": "string"
    },
    "recommendations": {
      "type": "array",
      "items": {
        "type": "object",
        "required": [
          "title",
          "rationale",
          "priority"
        ],
        "properties": {
          "title": {
            "type": "string"
          },
          "rationale": {
            "type": "string"
          },
          "priority": {
            "type": "string",
            "enum": [
              "high",
              "medium",
              "low"
            ]
          }
        }
      }
    },
    "risks": {
      "type": "array",
      "items": {
        "type": "string"
      }
    }
  }
}
```

### scripts/bias_detector.py

```python
#!/usr/bin/env python3
"""
Bias Detector Tool

Analyzes marketing copy for psychological manipulation, dark patterns, and ethical concerns.
Provides recommendations for ethical alternatives.

Usage:
    python bias_detector.py --copy "Your marketing copy here"
    python bias_detector.py --file marketing_copy.txt
    python bias_detector.py --copy "Limited time offer!" --strict
"""

import argparse
import json
import re
import sys
from dataclasses import dataclass, asdict
from typing import List, Dict, Tuple
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_ROOT = SCRIPT_DIR.parent
MAX_INPUT_FILE_BYTES = 200_000


@dataclass
class Result:
    """Standard result structure for skill scripts."""
    success: bool
    data: dict
    errors: List[str]
    warnings: List[str]


# Patterns to detect (regex patterns and keywords)
MANIPULATION_PATTERNS = {
    "fake_urgency": {
        "patterns": [
            r"(?i)\bonly\s+\d+\s+left\b",
            r"(?i)\blimited\s+time\b",
            r"(?i)\bact\s+now\b",
            r"(?i)\bhurry\b",
            r"(?i)\bexpires?\s+(soon|today|tonight)\b",
            r"(?i)\blast\s+chance\b",
            r"(?i)\bdon'?t\s+miss\b",
            r"(?i)\bending\s+soon\b",
            r"(?i)\bwhile\s+supplies\s+last\b"
        ],
        "severity": "medium",
        "description": "Creates artificial urgency that may not be genuine",
        "ethical_alternative": "Use real deadlines and genuine scarcity. If urgency is artificial, remove it.",
        "questions": ["Is this scarcity/deadline real?", "Would removing it significantly change the message?"]
    },
    "fear_based": {
        "patterns": [
            r"(?i)\bdon'?t\s+be\s+left\s+behind\b",
            r"(?i)\bmissing\s+out\b",
            r"(?i)\bfomo\b",
            r"(?i)\byou'?ll\s+regret\b",
            r"(?i)\bfailing\s+to\b",
            r"(?i)\brisk\s+losing\b",
            r"(?i)\bwithout\s+this\s+you\b",
            r"(?i)\bcan'?t\s+afford\s+to\s+miss\b"
        ],
        "severity": "medium",
        "description": "Uses fear to motivate action rather than genuine value",
        "ethical_alternative": "Focus on positive outcomes and genuine benefits instead of fear.",
        "questions": ["Does this exploit anxiety?", "Would a calm person find this manipulative?"]
    },
    "confirmshaming": {
        "patterns": [
            r"(?i)no\s*,?\s*I\s+(don'?t\s+want|prefer|like)\s+to\s+(stay|remain|be)\s+(poor|broke|unsuccessful|unhappy|stupid|ignorant)",
            r"(?i)I\s+don'?t\s+(want|need|care\s+about)\s+(success|money|health|happiness|improvement)",
            r"(?i)no\s+thanks\s*,?\s*I('?m|\s+am)\s+(fine|happy)\s+(being|staying)\s+(broke|poor|unsuccessful)",
            r"(?i)I('?ll|\s+will)\s+pass\s+on\s+(success|improvement|growth)"
        ],
        "severity": "high",
        "description": "Guilt-trips users for declining an offer",
        "ethical_alternative": "Use neutral decline options like 'No thanks' or 'Maybe later'",
        "questions": ["Does declining make the user feel bad about themselves?"]
    },
    "false_authority": {
        "patterns": [
            r"(?i)\bexperts?\s+(say|agree|recommend)\b",
            r"(?i)\bscientists?\s+(say|prove|confirm)\b",
            r"(?i)\bstudies?\s+show\b",
            r"(?i)\bresearch\s+(proves?|shows?)\b",
            r"(?i)\bclinically\s+proven\b",
            r"(?i)\bdoctors?\s+(recommend|approve)\b"
        ],
        "severity": "medium",
        "description": "Claims authority without specific citation",
        "ethical_alternative": "Cite specific studies, researchers, or sources that can be verified.",
        "questions": ["Can this claim be verified?", "Is the source credible and named?"]
    },
    "social_pressure": {
        "patterns": [
            r"(?i)\beveryone('?s|\s+is)\s+(using|buying|doing)\b",
            r"(?i)\b\d+\s*(million|k|thousand|hundred)\s+(people|users|customers)\b",
            r"(?i)\bjoin\s+the\s+\d+\b",
            r"(?i)\bdon'?t\s+be\s+the\s+only\s+one\b",
            r"(?i)\ball\s+your\s+(friends|competitors)\b"
        ],
        "severity": "low",
        "description": "Uses social pressure to influence decision",
        "ethical_alternative": "Social proof is ethical when accurate. Ensure numbers are real and current.",
        "questions": ["Are these numbers accurate?", "Is this creating unhealthy FOMO?"]
    },
    "hidden_costs": {
        "patterns": [
            r"(?i)\bstarting\s+(at|from)\s+\$",
            r"(?i)\bas\s+low\s+as\b",
            r"(?i)\bfrom\s+only\s+\$",
            r"(?i)\bplus\s+(shipping|handling|fees)\b",
            r"(?i)\badditional\s+(fees|charges)\s+may\s+apply\b",
            r"(?i)\bexcluding\b.*\b(tax|fees|shipping)\b"
        ],
        "severity": "medium",
        "description": "May indicate costs that aren't immediately clear",
        "ethical_alternative": "Show full pricing upfront. Be transparent about all costs.",
        "questions": ["Is the full cost clear?", "Are there surprise fees later?"]
    },
    "exaggerated_claims": {
        "patterns": [
            r"(?i)\bguaranteed\s+(results?|success)\b",
            r"(?i)\b100%\s+(effective|guaranteed|success)\b",
            r"(?i)\bnever\s+fail\b",
            r"(?i)\balways\s+works?\b",
            r"(?i)\binstant\s+(results?|success|transformation)\b",
            r"(?i)\bmiracle\b",
            r"(?i)\blife-?changing\b",
            r"(?i)\brevolutionary\b"
        ],
        "severity": "medium",
        "description": "Makes claims that may be impossible to substantiate",
        "ethical_alternative": "Use specific, verifiable claims. Qualify broad statements.",
        "questions": ["Can this be proven?", "Is there an asterisk or fine print?"]
    },
    "manipulation_language": {
        "patterns": [
            r"(?i)\bsecret\s+(method|technique|formula)\b",
            r"(?i)\bthey\s+don'?t\s+want\s+you\s+to\s+know\b",
            r"(?i)\bhidden\s+(truth|secret)\b",
            r"(?i)\bunlock\s+the\s+secret\b",
            r"(?i)\bweird\s+trick\b"
        ],
        "severity": "high",
        "description": "Uses conspiracy-style language to create intrigue",
        "ethical_alternative": "Be direct about what you offer. Avoid manufactured mystery.",
        "questions": ["Is this creating false intrigue?", "Is there actually a secret?"]
    }
}

# Positive patterns (ethical persuasion)
POSITIVE_PATTERNS = {
    "clear_value": [
        r"(?i)\byou('?ll)?\s+(get|receive|learn|discover)\b",
        r"(?i)\bhelps?\s+you\b",
        r"(?i)\bsave\s+(time|money|effort)\b",
        r"(?i)\bimprove\s+your\b"
    ],
    "transparency": [
        r"(?i)\bno\s+hidden\s+(fees|costs)\b",
        r"(?i)\bfull\s+refund\b",
        r"(?i)\bcancel\s+anytime\b",
        r"(?i)\bno\s+obligation\b",
        r"(?i)\brisk-?free\b"
    ],
    "specific_proof": [
        r"(?i)\bcase\s+study\b",
        r"(?i)\baccording\s+to\s+\[?\w+",
        r"(?i)\bsource:\s*\w+",
        r"(?i)\bverified\s+by\b"
    ],
    "respect_autonomy": [
        r"(?i)\byour\s+choice\b",
        r"(?i)\bif\s+it('?s|\s+is)\s+right\s+for\s+you\b",
        r"(?i)\bdecide\s+for\s+yourself\b",
        r"(?i)\bno\s+pressure\b"
    ]
}


def resolve_input_file(file_arg: str) -> Path:
    raw = Path((file_arg or "").strip())
    if not raw:
        raise ValueError("Input file path is empty")
    resolved = raw.resolve() if raw.is_absolute() else (SKILL_ROOT / raw).resolve()
    try:
        resolved.relative_to(SKILL_ROOT)
    except ValueError as exc:
        raise ValueError("Input file must stay inside the skill directory.") from exc
    if not resolved.is_file():
        raise ValueError(f"Input file not found: {file_arg}")
    try:
        if resolved.stat().st_size > MAX_INPUT_FILE_BYTES:
            raise ValueError(f"Input file exceeds {MAX_INPUT_FILE_BYTES} bytes.")
    except OSError as exc:
        raise ValueError(f"Unable to stat input file: {file_arg}") from exc
    return resolved


def read_input_file(file_arg: str) -> str:
    resolved = resolve_input_file(file_arg)
    try:
        return resolved.read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        raise ValueError(f"Unable to read input file: {file_arg}") from exc


def analyze_copy(text: str, strict: bool = False) -> Result:
    """Analyze marketing copy for manipulation patterns."""
    errors = []
    warnings = []
    
    if not text or not text.strip():
        errors.append("No text provided for analysis")
        return Result(success=False, data={}, errors=errors, warnings=warnings)
    
    findings = []
    positive_findings = []
    total_score = 100  # Start with perfect score
    
    # Check for manipulation patterns
    for pattern_name, pattern_info in MANIPULATION_PATTERNS.items():
        matches = []
        for regex in pattern_info["patterns"]:
            found = re.findall(regex, text)
            matches.extend(found)
        
        if matches:
            severity_deduction = {"high": 20, "medium": 10, "low": 5}
            deduction = severity_deduction.get(pattern_info["severity"], 10)
            if strict:
                deduction *= 1.5
            total_score -= min(deduction * len(set(matches)), deduction * 3)
            
            findings.append({
                "pattern": pattern_name,
                "severity": pattern_info["severity"],
                "matches": list(set(matches))[:5],  # Limit to 5 examples
                "description": pattern_info["description"],
                "ethical_alternative": pattern_info["ethical_alternative"],
                "questions_to_ask": pattern_info["questions"]
            })
    
    # Check for positive patterns
    for pattern_name, patterns in POSITIVE_PATTERNS.items():
        matches = []
        for regex in patterns:
            found = re.findall(regex, text)
            matches.extend(found)
        
        if matches:
            total_score += min(5 * len(set(matches)), 15)  # Bonus for good practices
            positive_findings.append({
                "pattern": pattern_name,
                "matches": list(set(matches))[:3]
            })
    
    # Ensure score is within bounds
    total_score = max(0, min(100, total_score))
    
    # Generate verdict
    if total_score >= 80:
        verdict = "PASS"
        verdict_detail = "Copy appears ethical with minor or no concerns"
    elif total_score >= 60:
        verdict = "REVIEW"
        verdict_detail = "Copy has some concerning patterns that should be reviewed"
    else:
        verdict = "FAIL"
        verdict_detail = "Copy contains multiple manipulation patterns and needs revision"
    
    # Generate recommendations
    recommendations = []
    if findings:
        recommendations.append("Review flagged patterns and consider ethical alternatives")
        
        # Pattern-specific recommendations
        pattern_names = [f["pattern"] for f in findings]
        if "confirmshaming" in pattern_names:
            recommendations.append("PRIORITY: Replace confirmshaming decline options with neutral alternatives")
        if "fake_urgency" in pattern_names:
            recommendations.append("Verify all urgency claims are genuine; remove artificial scarcity")
        if "exaggerated_claims" in pattern_names:
            recommendations.append("Qualify or remove absolute claims; add specific evidence")
        if "hidden_costs" in pattern_names:
            recommendations.append("Ensure all costs are transparent and visible upfront")
    
    if not positive_findings:
        recommendations.append("Add positive elements: clear value statements, transparency signals")
    
    analysis = {
        "verdict": verdict,
        "verdict_detail": verdict_detail,
        "score": total_score,
        "text_analyzed": text[:200] + "..." if len(text) > 200 else text,
        "manipulation_patterns_found": findings,
        "positive_patterns_found": positive_findings,
        "recommendations": recommendations,
        "summary": {
            "total_issues": len(findings),
            "high_severity": len([f for f in findings if f["severity"] == "high"]),
            "medium_severity": len([f for f in findings if f["severity"] == "medium"]),
            "low_severity": len([f for f in findings if f["severity"] == "low"]),
            "positive_elements": len(positive_findings)
        }
    }
    
    return Result(
        success=True,
        data=analysis,
        errors=errors,
        warnings=warnings
    )


def main():
    parser = argparse.ArgumentParser(description="Analyze marketing copy for manipulation patterns")
    parser.add_argument("--copy", type=str, help="Marketing copy to analyze")
    parser.add_argument("--file", type=str, help="File containing marketing copy")
    parser.add_argument("--strict", action="store_true", help="Use stricter analysis")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    
    args = parser.parse_args()
    
    # Get text to analyze
    if args.file:
        try:
            text = read_input_file(args.file)
        except ValueError as e:
            if args.json:
                print(json.dumps(asdict(Result(success=False, data={}, errors=[str(e)], warnings=[])), indent=2))
            else:
                print(f"Error reading file: {e}")
            sys.exit(1)
    elif args.copy:
        text = args.copy
    else:
        print("Error: Provide either --copy or --file")
        sys.exit(1)
    
    result = analyze_copy(text, args.strict)
    
    if args.json:
        print(json.dumps(asdict(result), indent=2))
    else:
        if not result.success:
            print("ANALYSIS FAILED")
            for error in result.errors:
                print(f"  ERROR: {error}")
            sys.exit(1)
        
        data = result.data
        
        print("=" * 60)
        print("MARKETING COPY BIAS ANALYSIS")
        print("=" * 60)
        
        # Verdict with color-coding hint
        verdict_emoji = {"PASS": "✅", "REVIEW": "⚠️", "FAIL": "❌"}
        print(f"\n{verdict_emoji.get(data['verdict'], '•')} VERDICT: {data['verdict']}")
        print(f"   {data['verdict_detail']}")
        print(f"   Score: {data['score']}/100")
        
        print(f"\n📝 TEXT ANALYZED:")
        print(f"   \"{data['text_analyzed']}\"")
        
        # Summary
        summary = data["summary"]
        print(f"\n📊 SUMMARY")
        print(f"   Issues Found: {summary['total_issues']}")
        if summary["total_issues"] > 0:
            print(f"   - High Severity: {summary['high_severity']}")
            print(f"   - Medium Severity: {summary['medium_severity']}")
            print(f"   - Low Severity: {summary['low_severity']}")
        print(f"   Positive Elements: {summary['positive_elements']}")
        
        # Manipulation patterns
        if data["manipulation_patterns_found"]:
            print(f"\n⚠️ MANIPULATION PATTERNS DETECTED")
            for finding in data["manipulation_patterns_found"]:
                severity_emoji = {"high": "🔴", "medium": "🟡", "low": "🟢"}
                print(f"\n   {severity_emoji.get(finding['severity'], '•')} {finding['pattern'].upper()} [{finding['severity']}]")
                print(f"      Description: {finding['description']}")
                print(f"      Found: {', '.join(finding['matches'][:3])}")
                print(f"      Ethical Alternative: {finding['ethical_alternative']}")
        
        # Positive patterns
        if data["positive_patterns_found"]:
            print(f"\n✅ POSITIVE PATTERNS FOUND")
            for finding in data["positive_patterns_found"]:
                print(f"   • {finding['pattern']}: {', '.join(finding['matches'][:2])}")
        
        # Recommendations
        if data["recommendations"]:
            print(f"\n💡 RECOMMENDATIONS")
            for rec in data["recommendations"]:
                print(f"   • {rec}")
        
        print("\n" + "=" * 60)
    
    # Exit code based on verdict
    exit_codes = {"PASS": 0, "REVIEW": 0, "FAIL": 10}
    sys.exit(exit_codes.get(result.data.get("verdict", "FAIL"), 1))


if __name__ == "__main__":
    main()
```

### scripts/conversion_audit.py

```python
#!/usr/bin/env python3
"""
Conversion Audit Tool

Analyzes conversion funnels and provides psychology-based optimization recommendations.
Uses behavioral economics, persuasion science, and UX psychology principles.

Usage:
    python conversion_audit.py --funnel signup --segment new_users
    python conversion_audit.py --funnel checkout --segment returning --stage decision
"""

import argparse
import json
import sys
from dataclasses import dataclass, asdict
from typing import List, Optional, Dict


@dataclass
class Result:
    """Standard result structure for skill scripts."""
    success: bool
    data: dict
    errors: List[str]
    warnings: List[str]


# Funnel stage psychological frameworks
FUNNEL_STAGES = {
    "awareness": {
        "user_mindset": "Curious, skeptical, distracted",
        "primary_need": "Relevance, credibility",
        "key_metrics": ["Impressions", "CTR", "Bounce rate"],
        "psychological_levers": [
            {"lever": "Attention capture", "mechanism": "Pattern interrupt, novelty", "ethical": True},
            {"lever": "Relevance signaling", "mechanism": "Immediate value proposition", "ethical": True},
            {"lever": "Curiosity gap", "mechanism": "Information gap creates pull", "ethical": True}
        ],
        "common_failures": [
            "Unclear value proposition",
            "Generic messaging",
            "Mismatch with audience expectations"
        ]
    },
    "interest": {
        "user_mindset": "Engaged, evaluating, comparing",
        "primary_need": "Understanding, value clarity",
        "key_metrics": ["Time on page", "Scroll depth", "Pages per session"],
        "psychological_levers": [
            {"lever": "Social proof", "mechanism": "Others' behavior reduces uncertainty", "ethical": True},
            {"lever": "Authority", "mechanism": "Expert endorsement builds trust", "ethical": True},
            {"lever": "Specificity", "mechanism": "Concrete details more believable", "ethical": True}
        ],
        "common_failures": [
            "Information overload",
            "Unclear differentiation",
            "No proof points"
        ]
    },
    "consideration": {
        "user_mindset": "Comparing options, anxious about decision",
        "primary_need": "Trust, differentiation, risk reduction",
        "key_metrics": ["Return visits", "Comparison page views", "Content downloads"],
        "psychological_levers": [
            {"lever": "Loss aversion framing", "mechanism": "What they lose by not acting", "ethical": True},
            {"lever": "Comparison facilitation", "mechanism": "Make your option clearly superior", "ethical": True},
            {"lever": "Testimonials", "mechanism": "Reduce perceived risk via others' success", "ethical": True}
        ],
        "common_failures": [
            "No clear differentiation",
            "Unaddressed objections",
            "Friction in evaluation process"
        ]
    },
    "decision": {
        "user_mindset": "Ready to act, seeking confirmation",
        "primary_need": "Risk reduction, confidence, simplicity",
        "key_metrics": ["Cart additions", "Form starts", "CTA clicks"],
        "psychological_levers": [
            {"lever": "Friction removal", "mechanism": "Reduce steps and cognitive load", "ethical": True},
            {"lever": "Risk reversal", "mechanism": "Guarantees, free trials", "ethical": True},
            {"lever": "Urgency (real)", "mechanism": "Genuine scarcity or time limits", "ethical": True}
        ],
        "common_failures": [
            "Complex checkout process",
            "Hidden costs",
            "No guarantee or risk reversal"
        ]
    },
    "conversion": {
        "user_mindset": "Committed, vulnerable to regret",
        "primary_need": "Confirmation, reassurance, simplicity",
        "key_metrics": ["Completion rate", "Drop-off points", "Error rates"],
        "psychological_levers": [
            {"lever": "Progress indicators", "mechanism": "Sunk cost and completion drive", "ethical": True},
            {"lever": "Trust signals", "mechanism": "Security badges, testimonials", "ethical": True},
            {"lever": "Commitment consistency", "mechanism": "Small steps build momentum", "ethical": True}
        ],
        "common_failures": [
            "Surprise fees or requirements",
            "Too many form fields",
            "No progress visibility"
        ]
    },
    "retention": {
        "user_mindset": "Post-purchase, evaluating satisfaction",
        "primary_need": "Confirmation, support, value realization",
        "key_metrics": ["NPS", "Churn rate", "Repeat purchase", "Engagement"],
        "psychological_levers": [
            {"lever": "Quick wins", "mechanism": "Early value = commitment", "ethical": True},
            {"lever": "Habit formation", "mechanism": "Routine integration", "ethical": True},
            {"lever": "Community", "mechanism": "Belonging and social proof", "ethical": True}
        ],
        "common_failures": [
            "No onboarding",
            "Difficult to get value",
            "No engagement post-purchase"
        ]
    }
}

# Segment-specific considerations
SEGMENTS = {
    "new_users": {
        "characteristics": "High uncertainty, low trust, comparing options",
        "priorities": ["Clear value proposition", "Trust building", "Low-commitment entry"],
        "watch_for": ["Information overload", "Assumed knowledge", "Jargon"]
    },
    "returning": {
        "characteristics": "Familiar with offering, evaluating decision",
        "priorities": ["Remind of value", "Address lingering objections", "Facilitate decision"],
        "watch_for": ["Repetitive content", "Not acknowledging their familiarity"]
    },
    "price_sensitive": {
        "characteristics": "Value-focused, comparison shopping",
        "priorities": ["ROI clarity", "Value stacking", "Payment flexibility"],
        "watch_for": ["Hidden costs", "Unclear pricing", "No value justification"]
    },
    "enterprise": {
        "characteristics": "Multiple stakeholders, longer cycle, risk-averse",
        "priorities": ["Case studies", "ROI documentation", "Support/implementation clarity"],
        "watch_for": ["Consumer-focused messaging", "Missing stakeholder content"]
    },
    "mobile": {
        "characteristics": "Distracted, limited screen, touch interface",
        "priorities": ["Simplified forms", "Clear CTAs", "Fast loading"],
        "watch_for": ["Desktop-designed experiences", "Small touch targets"]
    }
}

# Common funnel types with specific recommendations
FUNNEL_TYPES = {
    "signup": {
        "stages": ["awareness", "interest", "decision", "conversion", "retention"],
        "critical_metrics": ["Form start rate", "Form completion rate", "Activation rate"],
        "key_optimizations": [
            "Reduce form fields to minimum",
            "Show value before asking for commitment",
            "Provide social proof near signup",
            "Immediate value after signup"
        ]
    },
    "checkout": {
        "stages": ["interest", "decision", "conversion"],
        "critical_metrics": ["Cart abandonment rate", "Checkout completion rate"],
        "key_optimizations": [
            "Show total cost early (no surprises)",
            "Guest checkout option",
            "Progress indicator",
            "Trust badges and guarantees"
        ]
    },
    "lead_gen": {
        "stages": ["awareness", "interest", "conversion"],
        "critical_metrics": ["Landing page conversion", "Lead quality score"],
        "key_optimizations": [
            "Clear value exchange",
            "Minimal form fields",
            "Strong proof points",
            "Specific, relevant offer"
        ]
    },
    "saas_trial": {
        "stages": ["awareness", "interest", "decision", "conversion", "retention"],
        "critical_metrics": ["Trial start rate", "Activation rate", "Trial-to-paid conversion"],
        "key_optimizations": [
            "Frictionless trial start (no credit card)",
            "Onboarding to first value",
            "Usage-based nurturing",
            "Clear upgrade path"
        ]
    },
    "ecommerce": {
        "stages": ["awareness", "interest", "consideration", "decision", "conversion", "retention"],
        "critical_metrics": ["Add-to-cart rate", "Cart abandonment", "Repeat purchase rate"],
        "key_optimizations": [
            "High-quality product images",
            "Reviews and social proof",
            "Clear shipping and return info",
            "Post-purchase engagement"
        ]
    }
}

# Dark patterns to flag (ethical violations)
DARK_PATTERNS = [
    {"pattern": "Hidden costs", "description": "Surprise fees revealed late in checkout"},
    {"pattern": "Forced continuity", "description": "Auto-renewal without clear notice"},
    {"pattern": "Confirmshaming", "description": "Guilt-tripping decline options"},
    {"pattern": "Roach motel", "description": "Easy to sign up, hard to cancel"},
    {"pattern": "Misdirection", "description": "Distracting from important information"},
    {"pattern": "Bait and switch", "description": "Advertising one thing, delivering another"},
    {"pattern": "Fake urgency", "description": "False scarcity or countdown timers"},
    {"pattern": "Trick questions", "description": "Confusing opt-in/opt-out language"}
]


def generate_audit(funnel: str, segment: str, stage: Optional[str] = None) -> Result:
    """Generate conversion audit with recommendations."""
    errors = []
    warnings = []
    
    funnel_lower = funnel.lower()
    segment_lower = segment.lower()
    
    # Validate inputs
    if funnel_lower not in FUNNEL_TYPES:
        available = ", ".join(FUNNEL_TYPES.keys())
        warnings.append(f"Funnel '{funnel}' not predefined. Using generic analysis. Available: {available}")
        funnel_data = {
            "stages": list(FUNNEL_STAGES.keys()),
            "critical_metrics": ["Conversion rate at each stage"],
            "key_optimizations": ["Apply stage-specific principles"]
        }
    else:
        funnel_data = FUNNEL_TYPES[funnel_lower]
    
    if segment_lower not in SEGMENTS:
        available = ", ".join(SEGMENTS.keys())
        warnings.append(f"Segment '{segment}' not predefined. Using general recommendations. Available: {available}")
        segment_data = None
    else:
        segment_data = SEGMENTS[segment_lower]
    
    # Determine which stages to analyze
    if stage:
        stage_lower = stage.lower()
        if stage_lower not in FUNNEL_STAGES:
            available = ", ".join(FUNNEL_STAGES.keys())
            errors.append(f"Stage '{stage}' not recognized. Available: {available}")
            return Result(success=False, data={}, errors=errors, warnings=warnings)
        stages_to_analyze = [stage_lower]
    else:
        stages_to_analyze = funnel_data["stages"]
    
    # Build audit
    audit = {
        "funnel_overview": {
            "funnel_type": funnel,
            "target_segment": segment,
            "stages_analyzed": stages_to_analyze,
            "critical_metrics": funnel_data["critical_metrics"],
            "key_optimizations": funnel_data["key_optimizations"]
        },
        "segment_analysis": {
            "segment": segment,
            "characteristics": segment_data["characteristics"] if segment_data else "General audience",
            "priorities": segment_data["priorities"] if segment_data else ["Clear value", "Trust", "Simplicity"],
            "watch_for": segment_data["watch_for"] if segment_data else ["Generic messaging"]
        },
        "stage_analysis": [],
        "ethical_checklist": {
            "dark_patterns_to_avoid": DARK_PATTERNS,
            "ethical_principles": [
                "Transparency: Clear about intent and costs",
                "Autonomy: Respect user's free choice",
                "Beneficence: Genuine value provided",
                "Non-maleficence: Avoid harm",
                "Truthfulness: Honest claims only"
            ]
        },
        "optimization_priorities": []
    }
    
    # Analyze each stage
    for stage_name in stages_to_analyze:
        stage_info = FUNNEL_STAGES[stage_name]
        stage_analysis = {
            "stage": stage_name,
            "user_mindset": stage_info["user_mindset"],
            "primary_need": stage_info["primary_need"],
            "key_metrics": stage_info["key_metrics"],
            "psychological_levers": stage_info["psychological_levers"],
            "common_failures": stage_info["common_failures"],
            "segment_specific_recommendations": _get_segment_recommendations(stage_name, segment_lower)
        }
        audit["stage_analysis"].append(stage_analysis)
    
    # Generate prioritized optimization list
    audit["optimization_priorities"] = _generate_priorities(stages_to_analyze, segment_lower, funnel_lower)
    
    return Result(
        success=True,
        data=audit,
        errors=errors,
        warnings=warnings
    )


def _get_segment_recommendations(stage: str, segment: str) -> List[str]:
    """Get segment-specific recommendations for a stage."""
    recommendations = []
    
    if segment == "new_users":
        if stage == "awareness":
            recommendations.append("Lead with clear value proposition, not features")
        elif stage == "interest":
            recommendations.append("Provide social proof prominently")
        elif stage == "decision":
            recommendations.append("Offer low-commitment entry point")
    
    elif segment == "returning":
        if stage == "awareness":
            recommendations.append("Acknowledge their familiarity")
        elif stage == "decision":
            recommendations.append("Address lingering objections directly")
    
    elif segment == "price_sensitive":
        if stage == "consideration":
            recommendations.append("Emphasize value and ROI, not just price")
        elif stage == "decision":
            recommendations.append("Offer payment flexibility if possible")
    
    elif segment == "enterprise":
        if stage == "consideration":
            recommendations.append("Provide case studies and ROI documentation")
        elif stage == "decision":
            recommendations.append("Address multiple stakeholder concerns")
    
    elif segment == "mobile":
        if stage == "conversion":
            recommendations.append("Minimize form fields, enable autofill")
            recommendations.append("Large touch targets for CTAs")
    
    return recommendations if recommendations else ["Apply general stage principles"]


def _generate_priorities(stages: List[str], segment: str, funnel: str) -> List[Dict]:
    """Generate prioritized optimization recommendations."""
    priorities = []
    
    # High-impact, cross-stage optimizations
    priorities.append({
        "priority": 1,
        "category": "Trust & Credibility",
        "recommendation": "Add social proof (testimonials, logos, numbers) at key decision points",
        "psychology": "Social proof reduces uncertainty, especially for new users",
        "impact": "High"
    })
    
    priorities.append({
        "priority": 2,
        "category": "Friction Reduction",
        "recommendation": "Audit and minimize form fields; remove any non-essential steps",
        "psychology": "Each field/step is a potential drop-off point",
        "impact": "High"
    })
    
    priorities.append({
        "priority": 3,
        "category": "Value Clarity",
        "recommendation": "Ensure value proposition is clear within 5 seconds of page load",
        "psychology": "Users decide quickly whether content is relevant",
        "impact": "High"
    })
    
    if "decision" in stages or "conversion" in stages:
        priorities.append({
            "priority": 4,
            "category": "Risk Reversal",
            "recommendation": "Add or prominently display guarantees, free trials, or easy cancellation",
            "psychology": "Risk reversal addresses loss aversion at decision point",
            "impact": "Medium-High"
        })
    
    if "retention" in stages:
        priorities.append({
            "priority": 5,
            "category": "Onboarding",
            "recommendation": "Design path to first value/success within first session",
            "psychology": "Early value creates commitment and habit formation",
            "impact": "High for LTV"
        })
    
    # Segment-specific priorities
    if segment == "mobile":
        priorities.insert(1, {
            "priority": 0,
            "category": "Mobile Experience",
            "recommendation": "Optimize for mobile: large CTAs, minimal typing, fast load",
            "psychology": "Mobile users are distracted with limited patience",
            "impact": "Critical for mobile segment"
        })
    
    return priorities


def main():
    parser = argparse.ArgumentParser(description="Generate conversion funnel audit")
    parser.add_argument("--funnel", type=str, required=True, 
                       help="Funnel type (signup, checkout, lead_gen, saas_trial, ecommerce)")
    parser.add_argument("--segment", type=str, required=True,
                       help="Target segment (new_users, returning, price_sensitive, enterprise, mobile)")
    parser.add_argument("--stage", type=str, default=None,
                       help="Specific stage to analyze (awareness, interest, consideration, decision, conversion, retention)")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    
    args = parser.parse_args()
    
    result = generate_audit(args.funnel, args.segment, args.stage)
    
    if args.json:
        print(json.dumps(asdict(result), indent=2))
    else:
        if not result.success:
            print("AUDIT FAILED")
            for error in result.errors:
                print(f"  ERROR: {error}")
            sys.exit(1)
        
        print("=" * 70)
        print("CONVERSION FUNNEL AUDIT REPORT")
        print("=" * 70)
        
        data = result.data
        
        print("\n📊 FUNNEL OVERVIEW")
        overview = data["funnel_overview"]
        print(f"  Funnel Type: {overview['funnel_type']}")
        print(f"  Target Segment: {overview['target_segment']}")
        print(f"  Stages Analyzed: {', '.join(overview['stages_analyzed'])}")
        print(f"  Critical Metrics: {', '.join(overview['critical_metrics'])}")
        
        print("\n👥 SEGMENT ANALYSIS")
        seg = data["segment_analysis"]
        print(f"  Segment: {seg['segment']}")
        print(f"  Characteristics: {seg['characteristics']}")
        print("  Priorities:")
        for p in seg["priorities"]:
            print(f"    • {p}")
        print("  Watch For:")
        for w in seg["watch_for"]:
            print(f"    ⚠ {w}")
        
        print("\n📈 STAGE-BY-STAGE ANALYSIS")
        for stage_data in data["stage_analysis"]:
            print(f"\n  --- {stage_data['stage'].upper()} ---")
            print(f"  User Mindset: {stage_data['user_mindset']}")
            print(f"  Primary Need: {stage_data['primary_need']}")
            print(f"  Key Metrics: {', '.join(stage_data['key_metrics'])}")
            print("  Psychological Levers (Ethical):")
            for lever in stage_data["psychological_levers"]:
                print(f"    ✓ {lever['lever']}: {lever['mechanism']}")
            print("  Common Failures:")
            for failure in stage_data["common_failures"]:
                print(f"    ✗ {failure}")
        
        print("\n🎯 OPTIMIZATION PRIORITIES")
        for opt in data["optimization_priorities"]:
            print(f"\n  #{opt['priority']} [{opt['category']}]")
            print(f"     Recommendation: {opt['recommendation']}")
            print(f"     Psychology: {opt['psychology']}")
            print(f"     Impact: {opt['impact']}")
        
        print("\n⚖️ ETHICAL CHECKLIST")
        print("  Dark Patterns to AVOID:")
        for dp in data["ethical_checklist"]["dark_patterns_to_avoid"][:5]:
            print(f"    ✗ {dp['pattern']}: {dp['description']}")
        
        if result.warnings:
            print("\n⚡ WARNINGS")
            for w in result.warnings:
                print(f"  • {w}")
        
        print("\n" + "=" * 70)
    
    sys.exit(0 if result.success else 1)


if __name__ == "__main__":
    main()
```

### scripts/learner_assessment.py

```python
#!/usr/bin/env python3
"""
Learner Assessment Tool

Generates personalized learning recommendations based on age, skill type, and context.
Uses evidence-based developmental psychology and learning science frameworks.

Usage:
    python learner_assessment.py --age 25 --skill coding --context work
    python learner_assessment.py --age 8 --skill english --context school --time 30
"""

import argparse
import json
import sys
from dataclasses import dataclass, asdict
from typing import List, Optional


@dataclass
class Result:
    """Standard result structure for skill scripts."""
    success: bool
    data: dict
    errors: List[str]
    warnings: List[str]


# Developmental stage definitions
DEVELOPMENTAL_STAGES = {
    "early_childhood": {
        "age_range": (3, 6),
        "cognitive": "Preoperational",
        "attention_span": "5-15 minutes",
        "learning_style": "Play-based, sensory, narrative",
        "key_principles": [
            "High repetition with variation",
            "Multisensory engagement",
            "Adult scaffolding essential",
            "Immediate positive feedback",
            "Short sessions (10-20 min max)"
        ]
    },
    "childhood": {
        "age_range": (7, 12),
        "cognitive": "Concrete Operational",
        "attention_span": "15-30 minutes",
        "learning_style": "Guided discovery, visual aids, hands-on",
        "key_principles": [
            "Concrete to abstract progression",
            "Explicit strategy teaching",
            "Gamification effective",
            "Peer collaboration valuable",
            "Growth mindset framing"
        ]
    },
    "adolescence": {
        "age_range": (13, 17),
        "cognitive": "Formal Operational (emerging)",
        "attention_span": "30-45 minutes",
        "learning_style": "Project-based, autonomous, real-world",
        "key_principles": [
            "Autonomy and choice critical",
            "Connect to identity and goals",
            "Peer learning structures",
            "Real-world applications",
            "Safe failure environments"
        ]
    },
    "emerging_adult": {
        "age_range": (18, 25),
        "cognitive": "Post-formal",
        "attention_span": "45-90 minutes (deep work)",
        "learning_style": "Deliberate practice, expert modeling",
        "key_principles": [
            "Challenge at edge of ability",
            "High-quality feedback",
            "Metacognition development",
            "Clear skill pathways",
            "Mentorship valuable"
        ]
    },
    "adult": {
        "age_range": (26, 64),
        "cognitive": "Crystallized intelligence growing",
        "attention_span": "30-60 minutes",
        "learning_style": "Problem-centered, applied, efficient",
        "key_principles": [
            "Leverage prior knowledge",
            "Immediate utility focus",
            "Respect time constraints",
            "Just-in-time learning",
            "Self-directed approach"
        ]
    },
    "older_adult": {
        "age_range": (65, 100),
        "cognitive": "Wisdom, pattern recognition",
        "attention_span": "20-45 minutes with breaks",
        "learning_style": "Self-paced, multimodal, supportive",
        "key_principles": [
            "Reduce time pressure",
            "Overlearning beneficial",
            "Confidence building important",
            "External memory aids",
            "Social learning engagement"
        ]
    }
}

# Skill-specific recommendations
SKILL_FRAMEWORKS = {
    "coding": {
        "name": "Programming",
        "stages": ["Syntax", "Semantics", "Problem decomposition", "Patterns", "Architecture"],
        "methods": {
            "early_childhood": "Not recommended; consider computational thinking games",
            "childhood": "Visual programming (Scratch), game-based, immediate feedback",
            "adolescence": "Project-based, real apps, version control, community",
            "emerging_adult": "Deliberate practice, code review, build portfolio",
            "adult": "Just-in-time learning, project-driven, leverage experience",
            "older_adult": "Slower pace, clear goals, practical applications"
        },
        "practice_structure": "Build projects immediately; avoid tutorial hell"
    },
    "english": {
        "name": "English Language",
        "stages": ["Phonology", "Vocabulary", "Grammar", "Fluency", "Advanced"],
        "methods": {
            "early_childhood": "Immersion, songs, stories, TPR",
            "childhood": "Structured input, games, high-frequency words",
            "adolescence": "Communicative, content-based, real media",
            "emerging_adult": "Comprehensible input, spaced repetition, conversation",
            "adult": "Efficiency focus, spaced repetition, practical contexts",
            "older_adult": "Multimodal, social learning, patient pacing"
        },
        "practice_structure": "Daily exposure; focus on high-frequency vocabulary first"
    },
    "math": {
        "name": "Mathematics",
        "stages": ["Pre-numeric", "Numeric", "Operational", "Abstract"],
        "methods": {
            "early_childhood": "Counting, sorting, concrete manipulatives",
            "childhood": "CRA progression, number sense, manipulatives to symbols",
            "adolescence": "Problem-based, real applications, productive struggle",
            "emerging_adult": "Worked examples then practice, interleaving",
            "adult": "Application-focused, relevant problems",
            "older_adult": "Build on existing knowledge, practical applications"
        },
        "practice_structure": "Concrete-Representational-Abstract sequence"
    },
    "music": {
        "name": "Music",
        "stages": ["Listening", "Basic technique", "Repertoire", "Interpretation", "Mastery"],
        "methods": {
            "early_childhood": "Exploration, rhythm games, singing",
            "childhood": "Fundamentals, simple pieces, ensemble participation",
            "adolescence": "Genre exploration, performance opportunities",
            "emerging_adult": "Deliberate practice, recording analysis",
            "adult": "Goal-focused, efficient practice, enjoyment balance",
            "older_adult": "Social music-making, accessible repertoire"
        },
        "practice_structure": "Distributed practice; quality over quantity"
    },
    "language": {
        "name": "Foreign Language",
        "stages": ["Silent period", "Early production", "Speech emergence", "Intermediate", "Advanced"],
        "methods": {
            "early_childhood": "Immersion, play, songs, native input",
            "childhood": "TPR, stories, games, minimal grammar",
            "adolescence": "Communicative, authentic materials, peer practice",
            "emerging_adult": "Comprehensible input, spaced repetition, immersion",
            "adult": "Efficiency methods, spaced repetition, conversation focus",
            "older_adult": "Social learning, travel contexts, patient pacing"
        },
        "practice_structure": "High-frequency words first; comprehensible input daily"
    }
}

CONTEXTS = {
    "school": {
        "constraints": "Curriculum requirements, grading, peer comparison",
        "opportunities": "Structured environment, teacher support, peer learning",
        "recommendations": ["Complement formal instruction", "Focus on understanding over grades"]
    },
    "work": {
        "constraints": "Limited time, immediate application needed",
        "opportunities": "Clear relevance, motivated learner, resources",
        "recommendations": ["Just-in-time learning", "Apply immediately", "Micro-learning"]
    },
    "hobby": {
        "constraints": "Variable motivation, competing priorities",
        "opportunities": "Intrinsic motivation, flexibility, enjoyment focus",
        "recommendations": ["Maintain enjoyment", "Social connections", "Visible progress"]
    },
    "career_change": {
        "constraints": "Pressure to succeed, time-sensitive, broad scope",
        "opportunities": "High motivation, clear goal, resource investment",
        "recommendations": ["Structured pathway", "Mentorship", "Portfolio building"]
    }
}


def get_developmental_stage(age: int) -> str:
    """Determine developmental stage from age."""
    for stage, info in DEVELOPMENTAL_STAGES.items():
        min_age, max_age = info["age_range"]
        if min_age <= age <= max_age:
            return stage
    return "adult" if age > 64 else "early_childhood"


def generate_assessment(age: int, skill: str, context: str, time_per_day: int) -> Result:
    """Generate personalized learning assessment and recommendations."""
    errors = []
    warnings = []
    
    # Validate inputs
    if age < 3:
        errors.append("Age must be 3 or older for structured learning recommendations")
        return Result(success=False, data={}, errors=errors, warnings=warnings)
    
    skill_lower = skill.lower()
    if skill_lower not in SKILL_FRAMEWORKS:
        available = ", ".join(SKILL_FRAMEWORKS.keys())
        warnings.append(f"Skill '{skill}' not in predefined frameworks. Using general principles. Available: {available}")
        skill_data = None
    else:
        skill_data = SKILL_FRAMEWORKS[skill_lower]
    
    context_lower = context.lower()
    if context_lower not in CONTEXTS:
        available = ", ".join(CONTEXTS.keys())
        warnings.append(f"Context '{context}' not predefined. Using general recommendations. Available: {available}")
        context_data = None
    else:
        context_data = CONTEXTS[context_lower]
    
    # Get developmental stage
    stage = get_developmental_stage(age)
    stage_data = DEVELOPMENTAL_STAGES[stage]
    
    # Build assessment
    assessment = {
        "learner_profile": {
            "age": age,
            "developmental_stage": stage,
            "cognitive_stage": stage_data["cognitive"],
            "optimal_attention_span": stage_data["attention_span"],
            "learning_style": stage_data["learning_style"]
        },
        "skill_target": {
            "skill": skill_data["name"] if skill_data else skill,
            "acquisition_stages": skill_data["stages"] if skill_data else ["Foundation", "Development", "Mastery"],
            "recommended_method": skill_data["methods"].get(stage, "See general principles") if skill_data else "Apply developmental stage principles",
            "practice_structure": skill_data["practice_structure"] if skill_data else "Distributed practice with feedback"
        },
        "context_analysis": {
            "context": context,
            "constraints": context_data["constraints"] if context_data else "Variable",
            "opportunities": context_data["opportunities"] if context_data else "Flexible approach",
            "recommendations": context_data["recommendations"] if context_data else ["Adapt to circumstances"]
        },
        "learning_plan": {
            "session_length": _calculate_session_length(age, time_per_day),
            "sessions_per_week": _calculate_frequency(time_per_day),
            "key_principles": stage_data["key_principles"],
            "spacing_schedule": _get_spacing_schedule(stage),
            "motivation_strategies": _get_motivation_strategies(stage, context_lower)
        },
        "risks_and_mitigations": _get_risks(stage, skill_lower, context_lower)
    }
    
    return Result(
        success=True,
        data=assessment,
        errors=errors,
        warnings=warnings
    )


def _calculate_session_length(age: int, time_available: int) -> str:
    """Calculate optimal session length based on age and available time."""
    stage = get_developmental_stage(age)
    max_lengths = {
        "early_childhood": 15,
        "childhood": 30,
        "adolescence": 45,
        "emerging_adult": 90,
        "adult": 60,
        "older_adult": 40
    }
    max_len = max_lengths.get(stage, 45)
    optimal = min(time_available, max_len)
    return f"{optimal} minutes (max effective: {max_len} min for this age)"


def _calculate_frequency(time_per_day: int) -> str:
    """Calculate recommended frequency."""
    if time_per_day >= 60:
        return "5-7 sessions/week (daily recommended)"
    elif time_per_day >= 30:
        return "4-6 sessions/week"
    else:
        return "Daily micro-sessions (spacing > duration)"


def _get_spacing_schedule(stage: str) -> List[str]:
    """Get appropriate spacing schedule for stage."""
    base = ["Day 1: Initial learning", "Day 2: First review", "Day 4: Second review", 
            "Day 7: Third review", "Day 14: Fourth review", "Day 30: Fifth review"]
    if stage in ["early_childhood", "childhood"]:
        return ["Daily practice with variation", "Review previous day's content each session"]
    return base


def _get_motivation_strategies(stage: str, context: str) -> List[str]:
    """Get motivation strategies appropriate for stage and context."""
    strategies = {
        "early_childhood": ["Praise effort and process", "Use play and stories", "Celebrate small wins"],
        "childhood": ["Gamification with care", "Progress visibility", "Peer collaboration"],
        "adolescence": ["Connect to identity and goals", "Provide autonomy", "Real-world relevance"],
        "emerging_adult": ["Clear skill pathways", "Mentorship connections", "Portfolio building"],
        "adult": ["Immediate application", "Time efficiency", "Visible ROI"],
        "older_adult": ["Social connection", "Celebrate progress", "Reduce anxiety"]
    }
    base = strategies.get(stage, ["Autonomy", "Competence", "Relatedness"])
    
    if context == "hobby":
        base.append("Maintain intrinsic enjoyment above all")
    elif context == "career_change":
        base.append("Track progress toward career goal")
    
    return base


def _get_risks(stage: str, skill: str, context: str) -> List[dict]:
    """Identify risks and mitigations."""
    risks = []
    
    # Stage-specific risks
    stage_risks = {
        "early_childhood": {"risk": "Forcing formal learning too early", "mitigation": "Keep it play-based and pressure-free"},
        "childhood": {"risk": "Comparison anxiety", "mitigation": "Focus on individual progress, growth mindset"},
        "adolescence": {"risk": "Disengagement if not relevant", "mitigation": "Connect to personal goals and identity"},
        "emerging_adult": {"risk": "Overconfidence or perfectionism", "mitigation": "Balanced challenge, embrace iteration"},
        "adult": {"risk": "Time constraints leading to abandonment", "mitigation": "Micro-learning, integrate into routine"},
        "older_adult": {"risk": "Confidence issues", "mitigation": "Celebrate progress, patient support"}
    }
    if stage in stage_risks:
        risks.append(stage_risks[stage])
    
    # Skill-specific risks
    if skill == "coding":
        risks.append({"risk": "Tutorial hell", "mitigation": "Build projects immediately"})
    elif skill in ["english", "language"]:
        risks.append({"risk": "Fear of speaking", "mitigation": "Low-stakes practice, focus on communication over perfection"})
    
    # Context-specific risks
    if context == "career_change":
        risks.append({"risk": "Burnout from pressure", "mitigation": "Sustainable pace, celebrate milestones"})
    
    return risks


def main():
    parser = argparse.ArgumentParser(description="Generate personalized learning assessment")
    parser.add_argument("--age", type=int, required=True, help="Learner age")
    parser.add_argument("--skill", type=str, required=True, help="Skill to learn (coding, english, math, music, language)")
    parser.add_argument("--context", type=str, default="hobby", help="Learning context (school, work, hobby, career_change)")
    parser.add_argument("--time", type=int, default=30, help="Available time per day in minutes")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    
    args = parser.parse_args()
    
    result = generate_assessment(args.age, args.skill, args.context, args.time)
    
    if args.json:
        print(json.dumps(asdict(result), indent=2))
    else:
        if not result.success:
            print("ASSESSMENT FAILED")
            for error in result.errors:
                print(f"  ERROR: {error}")
            sys.exit(1)
        
        print("=" * 60)
        print("LEARNER ASSESSMENT REPORT")
        print("=" * 60)
        
        data = result.data
        
        print("\n📋 LEARNER PROFILE")
        profile = data["learner_profile"]
        print(f"  Age: {profile['age']}")
        print(f"  Developmental Stage: {profile['developmental_stage']}")
        print(f"  Cognitive Stage: {profile['cognitive_stage']}")
        print(f"  Optimal Attention Span: {profile['optimal_attention_span']}")
        print(f"  Learning Style: {profile['learning_style']}")
        
        print("\n🎯 SKILL TARGET")
        skill_info = data["skill_target"]
        print(f"  Skill: {skill_info['skill']}")
        print(f"  Acquisition Stages: {' → '.join(skill_info['acquisition_stages'])}")
        print(f"  Recommended Method: {skill_info['recommended_method']}")
        print(f"  Practice Structure: {skill_info['practice_structure']}")
        
        print("\n🌍 CONTEXT ANALYSIS")
        ctx = data["context_analysis"]
        print(f"  Context: {ctx['context']}")
        print(f"  Constraints: {ctx['constraints']}")
        print(f"  Opportunities: {ctx['opportunities']}")
        
        print("\n📅 LEARNING PLAN")
        plan = data["learning_plan"]
        print(f"  Session Length: {plan['session_length']}")
        print(f"  Frequency: {plan['sessions_per_week']}")
        print("  Key Principles:")
        for p in plan["key_principles"]:
            print(f"    • {p}")
        
        print("\n⚠️ RISKS & MITIGATIONS")
        for risk in data["risks_and_mitigations"]:
            print(f"  Risk: {risk['risk']}")
            print(f"  Mitigation: {risk['mitigation']}")
            print()
        
        if result.warnings:
            print("\n⚡ WARNINGS")
            for w in result.warnings:
                print(f"  • {w}")
    
    sys.exit(0 if result.success else 1)


if __name__ == "__main__":
    main()
```

### scripts/search.py

```python
#!/usr/bin/env python3
"""
Reference Search Tool

Searches local skill references for a query string.

Usage:
    python scripts/search.py --query "dopamine"
    python scripts/search.py --query "cognitive load" --ignore-case
"""

import argparse
import json
import os
import sys
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Dict, List, Set

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_ROOT = SCRIPT_DIR.parent
REFERENCE_ROOT = (SKILL_ROOT / "references").resolve()
MAX_QUERY_CHARS = 256
MAX_RESULTS_CAP = 1000
MAX_FILE_BYTES = 2_000_000


@dataclass
class Result:
    """Standard result structure for skill scripts."""
    success: bool
    data: dict
    errors: List[str]
    warnings: List[str]


def normalize_extensions(raw_exts: List[str]) -> Set[str]:
    normalized = set()
    for ext in raw_exts:
        if not ext:
            continue
        normalized.add(ext.lower() if ext.startswith(".") else f".{ext.lower()}")
    return normalized


def resolve_search_root(path_arg: str) -> Path:
    raw = Path((path_arg or ".").strip())
    if raw.is_absolute():
        resolved = raw.resolve()
    else:
        parts = raw.parts
        if parts and parts[0] == "references":
            raw = Path(*parts[1:]) if len(parts) > 1 else Path(".")
        resolved = (REFERENCE_ROOT / raw).resolve()
    try:
        resolved.relative_to(REFERENCE_ROOT)
    except ValueError as exc:
        raise ValueError("Search path must stay inside the references directory.") from exc
    if not resolved.is_dir():
        raise ValueError(f"Path not found or not a directory: {path_arg}")
    return resolved


def iter_files(root: Path, exts: Set[str]) -> List[Path]:
    matches: List[Path] = []
    for dirpath, _, filenames in os.walk(root):
        parent = Path(dirpath)
        for name in filenames:
            candidate = parent / name
            if candidate.is_symlink():
                continue
            if exts and candidate.suffix.lower() not in exts:
                continue
            try:
                if candidate.stat().st_size > MAX_FILE_BYTES:
                    continue
            except OSError:
                continue
            resolved = candidate.resolve()
            try:
                resolved.relative_to(REFERENCE_ROOT)
            except ValueError:
                continue
            matches.append(resolved)
    return matches


def search_files(paths: List[Path], query: str, ignore_case: bool, max_results: int) -> List[Dict[str, str]]:
    results = []
    needle = query.casefold() if ignore_case else query
    for path in paths:
        try:
            with open(path, "r", encoding="utf-8", errors="replace") as handle:
                for idx, line in enumerate(handle, start=1):
                    haystack = line.casefold() if ignore_case else line
                    if needle in haystack:
                        results.append({
                            "path": str(path.relative_to(SKILL_ROOT)),
                            "line": idx,
                            "text": line.rstrip("\n")
                        })
                        if max_results and len(results) >= max_results:
                            return results
        except OSError:
            continue
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Search skill references for a query.")
    parser.add_argument("--query", required=True, help="Query string.")
    parser.add_argument("--path", default="references", help="Root path to search.")
    parser.add_argument("--regex", action="store_true", help="Disabled for security reasons.")
    parser.add_argument("--ignore-case", action="store_true", help="Case-insensitive search.")
    parser.add_argument("--ext", action="append", default=[".md"], help="File extension filter.")
    parser.add_argument("--max-results", type=int, default=200, help="Maximum number of matches.")
    parser.add_argument("--json", action="store_true", help="Return machine-readable JSON output.")
    args = parser.parse_args()

    errors = []
    warnings = []

    if not args.query.strip():
        errors.append("Query is empty.")
        result = Result(success=False, data={}, errors=errors, warnings=warnings)
        print(json.dumps(asdict(result), indent=2))
        return 1

    if len(args.query) > MAX_QUERY_CHARS:
        errors.append(f"Query exceeds {MAX_QUERY_CHARS} characters.")
        result = Result(success=False, data={}, errors=errors, warnings=warnings)
        print(json.dumps(asdict(result), indent=2))
        return 1

    if args.max_results < 1 or args.max_results > MAX_RESULTS_CAP:
        errors.append(f"--max-results must be between 1 and {MAX_RESULTS_CAP}.")
        result = Result(success=False, data={}, errors=errors, warnings=warnings)
        print(json.dumps(asdict(result), indent=2))
        return 1

    if args.regex:
        errors.append("Regex mode is disabled for security reasons. Use literal queries only.")
        result = Result(success=False, data={}, errors=errors, warnings=warnings)
        print(json.dumps(asdict(result), indent=2))
        return 1

    try:
        root = resolve_search_root(args.path)
    except ValueError as exc:
        errors.append(str(exc))
        result = Result(success=False, data={}, errors=errors, warnings=warnings)
        print(json.dumps(asdict(result), indent=2))
        return 1

    exts = normalize_extensions(args.ext)
    paths = iter_files(root, exts)
    matches = search_files(paths, args.query, args.ignore_case, args.max_results)

    if not matches:
        warnings.append("No matches found.")

    data = {
        "query": args.query,
        "path": str(root.relative_to(SKILL_ROOT)),
        "regex": False,
        "ignore_case": args.ignore_case,
        "matches": matches,
    }
    result = Result(success=True, data=data, errors=errors, warnings=warnings)

    if args.json:
        print(json.dumps(asdict(result), indent=2))
    else:
        for match in matches:
            print(f"{match['path']}:{match['line']}:{match['text']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

