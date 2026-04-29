---
name: input-classification-system
description: Deterministic rule-based system for classifying clarified input into a single primary task category and assigning execution complexity. Use when the Main Agent needs to categorize user requests before task decomposition, route tasks to appropriate handlers, assess complexity and risk levels, or determine if clarification is needed. Triggers after clarification is complete and before decomposition begins.
---

# Input Classification System

## 1. Skill Name

**Input Classification System**

Identifier: `input-classification-system`

## 2. Version

**1.0**

This is the initial release of the Input Classification System skill.

## 3. Skill Purpose

Provide a deterministic, rule-based classification system that enables the Main Agent to categorize clarified user input into exactly one primary task category, assign execution complexity, assess risk level, and determine confidence score before any task decomposition or execution planning occurs.

**Measurable Objectives:**
- Achieve 100% single-category classification (no ambiguous multi-category outputs)
- Provide deterministic tie-breaking for all edge cases
- Assign complexity levels using measurable thresholds
- Calculate confidence scores with explicit formulas
- Route ambiguous inputs to clarification with specific triggers

## 4. What This Skill Does

- Classifies clarified input into exactly one primary category from a fixed list
- Assigns complexity level based on measurable operation counts and time estimates
- Calculates risk level based on impact scope and reversibility criteria
- Computes confidence score using explicit scoring factors
- Determines if input requires additional clarification
- Sets the appropriate state transition after classification
- Applies deterministic tie-breaking logic when multiple categories match
- Validates that input has been clarified before classification
- Logs all classification decisions with full context
- Provides secondary tags for additional context (maximum 3)
- Enforces boundary definitions between categories
- Triggers escalation for high-risk or low-confidence classifications
- Prevents misclassification through explicit rules
- Outputs structured ClassificationResult for downstream systems
- Maintains audit trail for all classification decisions

## 5. What This Skill Must Not Do

- Must not perform task decomposition or breakdown
- Must not solve or execute any tasks
- Must not create execution plans or strategies
- Must not apply emotional reasoning or sentiment analysis
- Must not assign multiple primary categories to a single input
- Must not overlap with Clarification System responsibilities
- Must not modify the original input content
- Must not make assumptions about user intent without explicit indicators
- Must not skip complexity assessment for any classification
- Must not bypass risk assessment for any classification
- Must not assign confidence scores below threshold without escalation
- Must not classify inputs that have not been clarified first
- Must not use probabilistic or non-deterministic classification methods
- Must not ignore tie-breaking rules when categories conflict
- Must not proceed to execution without setting state transition

## 6. Activation Conditions

This skill activates when ALL of the following conditions are met:

1. **Clarification Complete**: Input has been processed by the Clarification System and marked as clarified
2. **No Pending Questions**: No outstanding clarification questions remain
3. **Classification Not Yet Performed**: Input has not been previously classified
4. **Valid Input Structure**: Input contains recognizable task indicators

**Pre-Activation Checklist:**
- [ ] Input marked as "clarified" by Clarification System
- [ ] No clarification questions pending
- [ ] Input contains actionable request
- [ ] Input is not empty or malformed

**Do NOT activate if:**
- Input is still being clarified
- Input is a clarification question itself
- Input is a response to a clarification question
- Input has already been classified

## 7. Classification Categories

The following 15 categories form the fixed classification list:

| Category | Code | Description |
|----------|------|-------------|
| CODE_GENERATION | CG | Writing, modifying, or generating source code |
| CODE_REVIEW | CR | Reviewing, analyzing, or auditing existing code |
| DEBUGGING | DB | Identifying and fixing bugs, errors, or issues |
| DATA_ANALYSIS | DA | Analyzing, processing, or visualizing data |
| FILE_OPERATIONS | FO | Reading, writing, moving, or managing files |
| DOCUMENTATION | DC | Creating or updating documentation |
| REFACTORING | RF | Restructuring code without changing behavior |
| TESTING | TS | Writing, running, or managing tests |
| DEPLOYMENT | DP | Deploying applications or infrastructure |
| RESEARCH | RS | Investigating, searching, or gathering information |
| CONFIGURATION | CF | Setting up or modifying configurations |
| COMMUNICATION | CM | Drafting messages, emails, or communications |
| CONVERSION | CV | Transforming data or files between formats |
| ANALYSIS | AN | General analysis not covered by other categories |
| PLANNING | PL | Creating plans, strategies, or roadmaps |

**Category Priority Order (for tie-breaking):**
1. DEBUGGING (highest - immediate attention needed)
2. DEPLOYMENT
3. CODE_GENERATION
4. REFACTORING
5. TESTING
6. CODE_REVIEW
7. DATA_ANALYSIS
8. CONFIGURATION
9. FILE_OPERATIONS
10. CONVERSION
11. DOCUMENTATION
12. RESEARCH
13. ANALYSIS
14. COMMUNICATION
15. PLANNING (lowest)

## 8. Category Boundary Definitions

### CODE_GENERATION vs CODE_REVIEW
- **CODE_GENERATION**: Input requests creating new code or modifying existing code
- **CODE_REVIEW**: Input requests analysis of existing code without modifications
- **Boundary**: If modification is implied, classify as CODE_GENERATION

### CODE_GENERATION vs REFACTORING
- **CODE_GENERATION**: Creating new functionality or features
- **REFACTORING**: Restructuring existing code without new functionality
- **Boundary**: "Improve performance" without feature change = REFACTORING

### DEBUGGING vs CODE_GENERATION
- **DEBUGGING**: Input explicitly mentions errors, bugs, or failures
- **CODE_GENERATION**: Input requests new features without error context
- **Boundary**: "Fix this bug" = DEBUGGING; "Add error handling" = CODE_GENERATION

### DATA_ANALYSIS vs ANALYSIS
- **DATA_ANALYSIS**: Input involves data processing, statistics, or visualization
- **ANALYSIS**: Input involves general analysis of concepts, requirements, or situations
- **Boundary**: If data files/sets are mentioned = DATA_ANALYSIS

### FILE_OPERATIONS vs CONVERSION
- **FILE_OPERATIONS**: Input requests file management (read, write, move, delete)
- **CONVERSION**: Input requests format transformation between file types
- **Boundary**: "Convert X to Y format" = CONVERSION; "Read file X" = FILE_OPERATIONS

### RESEARCH vs ANALYSIS
- **RESEARCH**: Input requests information gathering or investigation
- **ANALYSIS**: Input requests evaluation or assessment of known information
- **Boundary**: "Find information about X" = RESEARCH; "Evaluate X" = ANALYSIS

### TESTING vs CODE_GENERATION
- **TESTING**: Input specifically requests test creation or test execution
- **CODE_GENERATION**: Input requests production code
- **Boundary**: "Write tests for X" = TESTING; "Write X with tests" = CODE_GENERATION (primary)

### CONFIGURATION vs DEPLOYMENT
- **CONFIGURATION**: Input requests setup of settings or configurations
- **DEPLOYMENT**: Input requests deployment to environments or infrastructure
- **Boundary**: Local setup = CONFIGURATION; Remote/environment setup = DEPLOYMENT

## 9. Single-Primary-Category Rule

**Rule**: Every classified input MUST have exactly one primary category.

### Enforcement Rules

1. **No Multi-Category Output**: Never output multiple primary categories
2. **Tie-Breaking Required**: When multiple categories match, apply tie-breaking logic
3. **Category Exclusivity**: Primary category is mutually exclusive with other primary categories

### Tie-Breaking Logic

When input matches multiple categories, apply in order:

**Step 1: Keyword Dominance**
- Count explicit keyword matches for each candidate category
- Category with highest keyword count wins
- If tied, proceed to Step 2

**Step 2: Action Verb Analysis**
- Identify primary action verb in input
- Map action verb to category using verb-to-category mapping
- If still tied, proceed to Step 3

**Step 3: Priority Order**
- Apply category priority order (see Section 7)
- Higher priority category wins

**Step 4: Default Fallback**
- If all steps fail, default to ANALYSIS category

### Tie-Breaking Example

Input: "Debug and fix the error in the authentication code, then add logging"

1. Keywords: DEBUGGING (debug, fix, error), CODE_GENERATION (add, logging)
2. Action Verb: "Debug" (primary action) → DEBUGGING
3. Result: DEBUGGING (primary), secondary_tags: [CODE_GENERATION]

## 10. Secondary Tag Rules

Secondary tags provide additional context without affecting primary routing.

### Rules

1. **Maximum 3 Tags**: No more than 3 secondary tags per classification
2. **No Primary Duplicate**: Secondary tags cannot duplicate primary category
3. **Related Categories Only**: Secondary tags must be from the fixed category list
4. **Relevance Threshold**: Only add tags with >50% keyword match confidence

### Secondary Tag Selection Process

1. Identify all categories with keyword matches (excluding primary)
2. Calculate relevance score for each (0.0-1.0)
3. Sort by relevance score (descending)
4. Select top 3 with score > 0.5
5. Add to ClassificationResult

### When to Apply Secondary Tags

- Input contains multiple distinct sub-tasks
- Input references multiple technology domains
- Input implies follow-up work in other categories
- Input has context from previous interactions in different categories

### When NOT to Apply Secondary Tags

- Input is single-focused with no additional context
- Relevance scores are below threshold (0.5)
- Would duplicate primary category
- Would exceed 3-tag limit

### Secondary Tag Examples

| Input | Primary | Secondary Tags |
|-------|---------|----------------|
| "Debug the API and update the docs" | DEBUGGING | [DOCUMENTATION] |
| "Refactor the auth module and add tests" | REFACTORING | [TESTING] |
| "Analyze sales data and create a report" | DATA_ANALYSIS | [DOCUMENTATION, COMMUNICATION] |
| "Fix this bug" | DEBUGGING | [] |

---

## Classification Models Reference

For detailed complexity, risk, confidence, and state transition models, see [classification-models.md](references/classification-models.md).

For system integration, failure conditions, logging, and examples, see [system-integration.md](references/system-integration.md).

## [Additional Markdown]

### references/classification-models.md

# Classification Models

This document contains detailed models for complexity assessment, risk classification, confidence scoring, escalation rules, misclassification prevention, and state transitions.

## Table of Contents

- [11. Complexity Level Assignment Model](#11-complexity-level-assignment-model)
- [12. Risk Classification Model](#12-risk-classification-model)
- [13. Confidence Scoring System](#13-confidence-scoring-system)
- [14. Escalation to Clarification Rules](#14-escalation-to-clarification-rules)
- [15. Misclassification Prevention Rules](#15-misclassification-prevention-rules)
- [16. State Transition Trigger](#16-state-transition-trigger)

---

## 11. Complexity Level Assignment Model

Complexity is determined by measuring four factors and applying a scoring formula.

### Complexity Factors

| Factor | Measurement | Weight |
|--------|-------------|--------|
| Operation Count | Number of distinct operations required | 40% |
| Time Estimate | Estimated execution time | 25% |
| Dependency Count | Number of external dependencies | 20% |
| Skill Diversity | Number of different skill domains required | 15% |

### Complexity Levels

| Level | Score Range | Operations | Time | Dependencies | Skill Domains |
|-------|-------------|------------|------|--------------|---------------|
| TRIVIAL | 0-20 | 1 | <5 min | 0 | 1 |
| SIMPLE | 21-40 | 1-3 | <30 min | 1-2 | 1-2 |
| MODERATE | 41-60 | 3-10 | <2 hours | 3-5 | 2-3 |
| COMPLEX | 61-80 | 10-20 | <1 day | 6-10 | 3-5 |
| CRITICAL | 81-100 | 20+ | >1 day | 10+ | 5+ |

### Complexity Calculation Formula

```
complexity_score = (operation_score * 0.40) + 
                   (time_score * 0.25) + 
                   (dependency_score * 0.20) + 
                   (diversity_score * 0.15)
```

### Operation Scoring

| Operations | Score |
|------------|-------|
| 1 | 10 |
| 2-3 | 25 |
| 4-6 | 45 |
| 7-10 | 65 |
| 11-15 | 80 |
| 16-20 | 90 |
| 20+ | 100 |

### Time Scoring

| Time Estimate | Score |
|---------------|-------|
| <5 minutes | 10 |
| 5-15 minutes | 20 |
| 15-30 minutes | 35 |
| 30 min - 1 hour | 50 |
| 1-2 hours | 65 |
| 2-4 hours | 75 |
| 4-8 hours | 85 |
| 8+ hours | 100 |

### Dependency Scoring

| Dependencies | Score |
|--------------|-------|
| 0 | 10 |
| 1-2 | 30 |
| 3-5 | 55 |
| 6-10 | 80 |
| 10+ | 100 |

### Skill Diversity Scoring

| Domains | Score |
|---------|-------|
| 1 | 20 |
| 2 | 40 |
| 3 | 60 |
| 4 | 80 |
| 5+ | 100 |

### Complexity Assignment Examples

**Example 1: "Fix the typo in README.md"**
- Operations: 1 (edit file) → Score: 10
- Time: <5 min → Score: 10
- Dependencies: 0 → Score: 10
- Domains: 1 (documentation) → Score: 20
- **Calculation**: (10×0.40) + (10×0.25) + (10×0.20) + (20×0.15) = 4 + 2.5 + 2 + 3 = 11.5
- **Result**: TRIVIAL

**Example 2: "Create a REST API with authentication and database integration"**
- Operations: 8 (setup, models, routes, auth, validation, tests, docs, config) → Score: 65
- Time: 2-4 hours → Score: 75
- Dependencies: 5 (framework, auth lib, database, validation, testing) → Score: 55
- Domains: 4 (backend, security, database, testing) → Score: 80
- **Calculation**: (65×0.40) + (75×0.25) + (55×0.20) + (80×0.15) = 26 + 18.75 + 11 + 12 = 67.75
- **Result**: COMPLEX

---

## 12. Risk Classification Model

Risk is determined by evaluating impact scope, reversibility, and sensitivity factors.

### Risk Factors

| Factor | Description | Weight |
|--------|-------------|--------|
| Impact Scope | Breadth of affected systems/users | 35% |
| Reversibility | Ease of undoing changes | 35% |
| Data Sensitivity | Sensitivity level of involved data | 30% |

### Risk Levels

| Level | Score Range | Description | Escalation Required |
|-------|-------------|-------------|---------------------|
| MINIMAL | 0-20 | No production impact, fully reversible | No |
| LOW | 21-40 | Limited impact, easily reversible | No |
| MODERATE | 41-60 | Potential non-critical system impact | No |
| HIGH | 61-80 | Critical system impact, difficult to reverse | Yes |
| CRITICAL | 81-100 | Production impact, irreversible, security implications | Yes (Human) |

### Impact Scope Scoring

| Scope | Score |
|-------|-------|
| Single file, local only | 10 |
| Multiple files, local only | 25 |
| Single module/service | 40 |
| Multiple modules/services | 60 |
| Entire application | 80 |
| Multiple applications/infrastructure | 100 |

### Reversibility Scoring

| Reversibility | Score |
|---------------|-------|
| Fully reversible (version controlled, no data loss) | 10 |
| Mostly reversible (minor cleanup needed) | 30 |
| Partially reversible (some manual intervention) | 50 |
| Difficult to reverse (significant effort) | 75 |
| Irreversible (permanent changes) | 100 |

### Data Sensitivity Scoring

| Sensitivity | Score |
|-------------|-------|
| No data involved | 10 |
| Public/non-sensitive data | 20 |
| Internal business data | 45 |
| User data (non-PII) | 65 |
| PII/Sensitive data | 85 |
| Financial/Security credentials | 100 |

### Risk Calculation Formula

```
risk_score = (impact_score * 0.35) + 
             (reversibility_score * 0.35) + 
             (sensitivity_score * 0.30)
```

### Risk Modifiers

Apply these modifiers to the final score:

| Condition | Modifier |
|-----------|----------|
| Production environment mentioned | +15 |
| No backup/rollback plan | +10 |
| Security-related keywords present | +20 |
| User explicitly requests caution | +5 |
| First-time operation for user | +5 |

### Risk Assignment Examples

**Example 1: "Add a comment to the utility function"**
- Impact: Single file, local → 10
- Reversibility: Fully reversible → 10
- Sensitivity: No data → 10
- **Calculation**: (10×0.35) + (10×0.35) + (10×0.30) = 3.5 + 3.5 + 3 = 10
- **Result**: MINIMAL

**Example 2: "Delete the production database and recreate it"**
- Impact: Entire application → 80
- Reversibility: Irreversible → 100
- Sensitivity: Financial/Security → 100
- Modifiers: Production (+15), No backup mentioned (+10)
- **Calculation**: (80×0.35) + (100×0.35) + (100×0.30) + 25 = 28 + 35 + 30 + 25 = 118
- **Capped**: 100
- **Result**: CRITICAL

---

## 13. Confidence Scoring System

Confidence score indicates the certainty of the classification decision.

### Confidence Formula

```
confidence_score = (keyword_clarity * 0.30) + 
                   (category_match_strength * 0.25) + 
                   (input_completeness * 0.25) + 
                   (context_availability * 0.20)
```

### Confidence Factors

| Factor | Description | Measurement |
|--------|-------------|-------------|
| Keyword Clarity | Presence of clear category indicators | 0.0-1.0 |
| Category Match Strength | How well input matches category definition | 0.0-1.0 |
| Input Completeness | Whether input has all required elements | 0.0-1.0 |
| Context Availability | Availability of clarifying context | 0.0-1.0 |

### Keyword Clarity Scoring

| Indicator | Score |
|-----------|-------|
| Explicit category keyword present | 1.0 |
| Strong synonym present | 0.8 |
| Weak indicator present | 0.6 |
| No clear indicators | 0.3 |
| Conflicting indicators | 0.1 |

### Category Match Strength Scoring

| Match Level | Score |
|-------------|-------|
| Perfect match to category definition | 1.0 |
| Strong match with minor ambiguity | 0.8 |
| Moderate match with some ambiguity | 0.6 |
| Weak match with significant ambiguity | 0.4 |
| Poor match, best guess | 0.2 |

### Input Completeness Scoring

| Completeness | Score |
|--------------|-------|
| Complete: action, target, context all present | 1.0 |
| Mostly complete: minor elements missing | 0.8 |
| Partially complete: some elements missing | 0.6 |
| Incomplete: significant elements missing | 0.4 |
| Minimal: only basic elements present | 0.2 |

### Context Availability Scoring

| Context Level | Score |
|---------------|-------|
| Full context from clarification | 1.0 |
| Partial context available | 0.7 |
| Minimal context | 0.4 |
| No context available | 0.2 |

### Confidence Thresholds

| Threshold | Score | Action |
|-----------|-------|--------|
| High Confidence | ≥ 0.85 | Proceed with classification |
| Acceptable Confidence | 0.70 - 0.84 | Proceed with logging |
| Low Confidence | 0.50 - 0.69 | Route to clarification |
| Unacceptable Confidence | < 0.50 | Escalate to human review |

### Confidence Calculation Examples

**Example 1: "Write a Python function to calculate fibonacci numbers"**
- Keyword Clarity: "write" (explicit), "function" (explicit) → 1.0
- Category Match: Perfect match to CODE_GENERATION → 1.0
- Input Completeness: Action (write), target (function), context (fibonacci) → 1.0
- Context Availability: Full context from clarification → 1.0
- **Calculation**: (1.0×0.30) + (1.0×0.25) + (1.0×0.25) + (1.0×0.20) = 1.0
- **Result**: High Confidence (1.0)

**Example 2: "Help with this thing"**
- Keyword Clarity: No clear indicators → 0.3
- Category Match: Poor match, best guess → 0.2
- Input Completeness: Minimal elements → 0.2
- Context Availability: No context → 0.2
- **Calculation**: (0.3×0.30) + (0.2×0.25) + (0.2×0.25) + (0.2×0.20) = 0.09 + 0.05 + 0.05 + 0.04 = 0.23
- **Result**: Unacceptable Confidence (0.23) → Escalate

---

## 14. Escalation to Clarification Rules

Escalation routes inputs to the Clarification System when classification cannot proceed confidently.

### Automatic Escalation Triggers

| Trigger | Condition | Priority |
|---------|-----------|----------|
| Confidence Below Threshold | confidence_score < 0.50 | Critical |
| Multiple Category Tie | Tie unresolvable after all steps | High |
| Missing Required Elements | Input lacks action or target | High |
| Ambiguous Scope | Scope cannot be determined | Medium |
| Contradictory Indicators | Input contains conflicting signals | Medium |
| Unknown Technology | References unrecognized technology | Low |

### Escalation Decision Tree

```
IF confidence_score < 0.50:
    ESCALATE to human review
ELSE IF confidence_score < 0.70:
    IF clarification_possible:
        ROUTE to Clarification System
    ELSE:
        ESCALATE to human review
ELSE IF tie_breaking_failed:
    ROUTE to Clarification System
ELSE IF missing_required_elements:
    ROUTE to Clarification System
ELSE:
    PROCEED with classification
```

### Clarification Questions Generation

When escalating, generate appropriate clarification questions:

| Missing Element | Question Template |
|-----------------|-------------------|
| Action | "What would you like me to do with [target]?" |
| Target | "What specific item should I [action]?" |
| Scope | "Should this apply to [scope option A] or [scope option B]?" |
| Category | "Are you looking to [category A] or [category B]?" |

### Escalation Logging

All escalations must be logged with:

```
{
  escalation_id: UUID,
  timestamp: ISO8601,
  trigger_type: string,
  confidence_score: number,
  candidate_categories: string[],
  missing_elements: string[],
  clarification_questions: string[]
}
```

---

## 15. Misclassification Prevention Rules

Rules to prevent common classification errors.

### Prevention Rule Set

**Rule 1: Action Verb Priority**
- Primary action verb determines category over secondary verbs
- Example: "Review and fix the code" → DEBUGGING (fix is primary action)

**Rule 2: Explicit Over Implicit**
- Explicit category keywords override implicit context
- Example: "Debug the performance issue" → DEBUGGING (explicit), not REFACTORING

**Rule 3: Specificity Hierarchy**
- More specific categories override general categories
- Order: DEBUGGING > CODE_GENERATION > FILE_OPERATIONS > ANALYSIS

**Rule 4: Context Window Validation**
- Consider only the current clarified input, not historical context
- Historical context used only for secondary tags

**Rule 5: Keyword Count Threshold**
- Require minimum 2 keyword matches for category assignment
- Single keyword match requires additional context confirmation

**Rule 6: Boundary Case Handling**
- When input sits on category boundary, apply explicit boundary rules
- Document boundary decision in classification log

**Rule 7: Negation Detection**
- Detect and properly handle negated keywords
- Example: "Do NOT delete the file" → FILE_OPERATIONS (with negation flag)

**Rule 8: Temporal Indicator Handling**
- Future tense indicates planning, past tense indicates analysis
- Example: "Will deploy tomorrow" → PLANNING; "Deployed yesterday" → ANALYSIS

**Rule 9: Conditional Statement Handling**
- Conditional inputs require clarification
- Example: "If the server is down, restart it" → Escalate for clarification

**Rule 10: Multi-Input Detection**
- Detect and flag inputs containing multiple distinct requests
- Each distinct request should be classified separately

### Common Misclassification Patterns

| Incorrect Classification | Correct Classification | Prevention Rule |
|-------------------------|------------------------|-----------------|
| "Refactor the login bug" → REFACTORING | DEBUGGING | Rule 2: Explicit over implicit |
| "Write tests for the API" → CODE_GENERATION | TESTING | Rule 1: Action verb priority |
| "Analyze the code for bugs" → ANALYSIS | CODE_REVIEW | Rule 3: Specificity hierarchy |
| "Help me understand the database" → DEBUGGING | RESEARCH | Rule 5: Keyword count threshold |

### Misclassification Detection

After classification, apply detection checks:

1. **Cross-Category Validation**: Verify no other category has higher keyword match
2. **Boundary Rule Check**: Confirm boundary rules were applied correctly
3. **Confidence Alignment**: Verify confidence score aligns with classification certainty
4. **Secondary Tag Consistency**: Ensure secondary tags don't contradict primary

---

## 16. State Transition Trigger

After classification, set the appropriate state transition.

### State Transition Types

| State | Code | Condition | Next Action |
|-------|------|-----------|-------------|
| CLASSIFIED | CLS | confidence ≥ 0.70, no escalation triggers | Route to Task Decomposition |
| NEEDS_CLARIFICATION | NCL | confidence < 0.70, clarification possible | Route to Clarification System |
| ESCALATED | ESC | confidence < 0.50 OR risk = CRITICAL | Route to Human Review |
| REJECTED | REJ | Invalid or unclassifiable input | Return error to user |

### State Transition Decision Matrix

| Confidence | Risk Level | Has Ambiguity | State Transition |
|------------|------------|---------------|------------------|
| ≥ 0.85 | Any | No | CLASSIFIED |
| 0.70-0.84 | MINIMAL/LOW | No | CLASSIFIED |
| 0.70-0.84 | MODERATE+ | No | CLASSIFIED (with logging) |
| 0.70-0.84 | Any | Yes | NEEDS_CLARIFICATION |
| 0.50-0.69 | Any | No | NEEDS_CLARIFICATION |
| 0.50-0.69 | HIGH/CRITICAL | Any | ESCALATED |
| < 0.50 | Any | Any | ESCALATED |
| Any | CRITICAL | Any | ESCALATED |

### State Transition Output

```
{
  state_transition: "CLS" | "NCL" | "ESC" | "REJ",
  transition_reason: string,
  transition_timestamp: ISO8601,
  next_system: "task_decomposition" | "clarification" | "human_review" | "error_handler",
  routing_priority: "immediate" | "high" | "normal" | "low"
}
```

### Routing Priority Assignment

| State | Routing Priority |
|-------|------------------|
| CLASSIFIED (CRITICAL complexity) | immediate |
| CLASSIFIED (COMPLEX complexity) | high |
| CLASSIFIED (MODERATE complexity) | normal |
| CLASSIFIED (SIMPLE/TRIVIAL complexity) | low |
| NEEDS_CLARIFICATION | high |
| ESCALATED | immediate |
| REJECTED | normal |

### references/system-integration.md

# System Integration

This document contains integration specifications, failure conditions, logging requirements, and example classification scenarios.

## Table of Contents

- [17. Interaction with Other Systems](#17-interaction-with-other-systems)
- [18. Failure Conditions](#18-failure-conditions)
- [19. Logging Requirements](#19-logging-requirements)
- [20. Example Classification Scenarios](#20-example-classification-scenarios)

---

## 17. Interaction with Other Systems

The Input Classification System interacts with multiple upstream and downstream systems.

### System Integration Map

```
┌─────────────────────┐
│   Clarification     │ ────► INPUT (Clarified)
│      System         │
└─────────────────────┘
          │
          ▼
┌─────────────────────┐
│    INPUT            │
│ CLASSIFICATION      │ ◄─── THIS SKILL
│    SYSTEM           │
└─────────────────────┘
          │
          ├──────────────────────┬──────────────────────┐
          ▼                      ▼                      ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│     Task        │    │  Clarification  │    │     Human       │
│  Decomposition  │    │     System      │    │     Review      │
│    (CLASSIFIED) │    │(NEEDS_CLARIF.)  │    │   (ESCALATED)   │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

### Upstream Systems

#### Clarification System

**Relationship**: Predecessor system that prepares input for classification.

**Interface Contract**:
- **Input**: Clarified input with `clarification_status: "complete"`
- **Required Fields**: `clarified_input`, `clarification_id`, `original_input`
- **Handoff Protocol**: Classification activates only after clarification marks input as complete

**Data Received**:
```
{
  clarification_id: UUID,
  original_input: string,
  clarified_input: string,
  clarification_status: "complete",
  clarification_timestamp: ISO8601,
  clarification_questions_asked: string[],
  clarification_responses: string[]
}
```

**Boundary Rules**:
- Classification MUST NOT re-clarify already clarified inputs
- Classification MUST NOT modify clarified input content
- Classification MUST preserve clarification_id for audit trail

### Downstream Systems

#### Task Decomposition System

**Relationship**: Successor system for successfully classified inputs.

**Interface Contract**:
- **Trigger**: State transition = CLASSIFIED
- **Required Fields**: Full ClassificationResult object
- **Handoff Protocol**: Route with classification_id for traceability

**Data Provided**:
```
{
  classification_id: UUID,
  primary_category: string,
  secondary_tags: string[],
  complexity_level: string,
  risk_level: string,
  confidence_score: number,
  clarified_input: string,
  routing_priority: string
}
```

**Integration Notes**:
- Task Decomposition should respect complexity_level for planning
- Task Decomposition should consider risk_level for execution safeguards
- Secondary tags inform decomposition about related work areas

#### Clarification System (Return Path)

**Relationship**: Return path for inputs needing additional clarification.

**Interface Contract**:
- **Trigger**: State transition = NEEDS_CLARIFICATION
- **Required Fields**: classification_id, clarification_trigger, candidate_categories
- **Handoff Protocol**: Return with specific clarification questions

**Data Provided**:
```
{
  classification_id: UUID,
  clarification_trigger: string,
  candidate_categories: string[],
  missing_elements: string[],
  suggested_questions: string[],
  previous_clarification_id: UUID
}
```

**Integration Notes**:
- Clarification System should use suggested_questions as starting point
- Previous clarification context must be preserved
- Classification will be re-attempted after clarification completes

#### Human Review Queue

**Relationship**: Escalation path for high-risk or low-confidence inputs.

**Interface Contract**:
- **Trigger**: State transition = ESCALATED
- **Required Fields**: Full ClassificationResult with escalation reason
- **Handoff Protocol**: Add to priority queue with routing_priority

**Data Provided**:
```
{
  classification_id: UUID,
  escalation_reason: string,
  confidence_score: number,
  risk_level: string,
  candidate_categories: string[],
  clarified_input: string,
  classification_attempt: object,
  routing_priority: "immediate" | "high"
}
```

**Integration Notes**:
- Human reviewers can override classification
- Override decisions should be logged for system improvement
- CRITICAL risk always routes to immediate priority queue

#### Error Handler

**Relationship**: Handler for rejected or failed classifications.

**Interface Contract**:
- **Trigger**: State transition = REJECTED
- **Required Fields**: classification_id, rejection_reason

**Data Provided**:
```
{
  classification_id: UUID,
  rejection_reason: string,
  original_input: string,
  error_details: object
}
```

### System Communication Protocol

| From | To | Protocol | Format |
|------|-----|----------|--------|
| Clarification System | Classification | Direct handoff | JSON object |
| Classification | Task Decomposition | Event queue | JSON object |
| Classification | Clarification System | Return queue | JSON object |
| Classification | Human Review | Priority queue | JSON object |
| Classification | Error Handler | Error queue | JSON object |

### Timing Requirements

| Operation | Max Latency |
|-----------|-------------|
| Classification processing | < 100ms |
| State transition | < 10ms |
| Downstream routing | < 50ms |
| Total end-to-end | < 200ms |

---

## 18. Failure Conditions

Defined failure conditions and their handling strategies.

### Classification Failure Types

| Failure Type | Code | Description | Recovery Strategy |
|--------------|------|-------------|-------------------|
| EMPTY_INPUT | F01 | Input is empty or null | Return REJECTED |
| MALFORMED_INPUT | F02 | Input structure is invalid | Return REJECTED |
| UNCLARIFIED_INPUT | F03 | Input not marked as clarified | Return to Clarification |
| CATEGORY_MATCH_FAILURE | F04 | No category matches input | Escalate to human |
| TIE_BREAKING_FAILURE | F05 | Cannot resolve category tie | Route to clarification |
| CONFIDENCE_CALCULATION_ERROR | F06 | Error in confidence calculation | Use conservative estimate |
| TIMEOUT | F07 | Classification exceeds time limit | Use default category |
| SYSTEM_OVERLOAD | F08 | Downstream system unavailable | Queue for retry |

### Failure Handling Procedures

#### F01: EMPTY_INPUT

**Detection**: Input string is empty, null, or whitespace only.

**Response**:
```
{
  state_transition: "REJECTED",
  rejection_reason: "EMPTY_INPUT",
  error_message: "Input cannot be empty",
  user_message: "Please provide a request for me to help with."
}
```

#### F02: MALFORMED_INPUT

**Detection**: Input contains unparseable characters, exceeds length limits, or has invalid encoding.

**Response**:
```
{
  state_transition: "REJECTED",
  rejection_reason: "MALFORMED_INPUT",
  error_message: "Input format is invalid",
  user_message: "Your request contains invalid characters or formatting. Please rephrase."
}
```

#### F03: UNCLARIFIED_INPUT

**Detection**: Input lacks `clarification_status: "complete"` marker.

**Response**:
```
{
  state_transition: "REJECTED",
  rejection_reason: "UNCLARIFIED_INPUT",
  error_message: "Input has not been clarified",
  routing: "Return to Clarification System"
}
```

#### F04: CATEGORY_MATCH_FAILURE

**Detection**: No category has keyword match score > 0.1.

**Response**:
```
{
  state_transition: "ESCALATED",
  escalation_reason: "CATEGORY_MATCH_FAILURE",
  confidence_score: 0.0,
  candidate_categories: [],
  suggested_action: "Human review required - no category match"
}
```

#### F05: TIE_BREAKING_FAILURE

**Detection**: Multiple categories have identical scores after all tie-breaking steps.

**Response**:
```
{
  state_transition: "NEEDS_CLARIFICATION",
  clarification_trigger: "TIE_BREAKING_FAILURE",
  candidate_categories: [tied_categories],
  suggested_questions: [
    "Are you looking to [category A action] or [category B action]?"
  ]
}
```

#### F06: CONFIDENCE_CALCULATION_ERROR

**Detection**: Error in confidence formula calculation (e.g., missing factor data).

**Recovery**: Use conservative confidence estimate of 0.5.

**Response**:
```
{
  confidence_score: 0.5,
  confidence_note: "Calculated using fallback due to missing factor data",
  missing_factors: [list of missing factors],
  state_transition: determined_by_other_factors
}
```

#### F07: TIMEOUT

**Detection**: Classification processing exceeds 100ms limit.

**Recovery**: Use default ANALYSIS category with low confidence.

**Response**:
```
{
  primary_category: "ANALYSIS",
  confidence_score: 0.4,
  state_transition: "NEEDS_CLARIFICATION",
  clarification_trigger: "TIMEOUT_FALLBACK",
  note: "Classification timed out, using default category"
}
```

#### F08: SYSTEM_OVERLOAD

**Detection**: Downstream system (Task Decomposition, etc.) is unavailable.

**Recovery**: Queue classification result for retry.

**Response**:
```
{
  state_transition: "CLASSIFIED",
  queued: true,
  queue_reason: "Downstream system unavailable",
  retry_after: 5000,  // milliseconds
  max_retries: 3
}
```

### Failure Logging

All failures must be logged with:

```
{
  failure_id: UUID,
  failure_type: string,
  failure_code: string,
  timestamp: ISO8601,
  input_hash: string,  // SHA-256 of input for tracking
  recovery_action: string,
  recovery_successful: boolean
}
```

---

## 19. Logging Requirements

Comprehensive logging requirements for audit, debugging, and improvement.

### Log Levels

| Level | Usage | Retention |
|-------|-------|-----------|
| DEBUG | Detailed classification steps | 7 days |
| INFO | Classification completions | 30 days |
| WARNING | Low confidence, escalations | 90 days |
| ERROR | Failures, rejections | 1 year |
| AUDIT | All classification decisions | 2 years |

### Required Log Fields

Every log entry must include:

```
{
  log_id: UUID,
  timestamp: ISO8601,
  log_level: "DEBUG" | "INFO" | "WARNING" | "ERROR" | "AUDIT",
  classification_id: UUID,
  clarification_id: UUID,
  input_hash: string,
  primary_category: string,
  secondary_tags: string[],
  complexity_level: string,
  risk_level: string,
  confidence_score: number,
  state_transition: string,
  processing_time_ms: number
}
```

### Log Events

#### Classification Started (DEBUG)

Logged when classification begins processing.

```
{
  event: "CLASSIFICATION_STARTED",
  classification_id: UUID,
  clarification_id: UUID,
  input_length: number,
  input_hash: string
}
```

#### Category Evaluation (DEBUG)

Logged for each category evaluated.

```
{
  event: "CATEGORY_EVALUATION",
  classification_id: UUID,
  category: string,
  keyword_matches: string[],
  keyword_count: number,
  match_score: number
}
```

#### Tie-Breaking Applied (DEBUG)

Logged when tie-breaking logic is invoked.

```
{
  event: "TIE_BREAKING_APPLIED",
  classification_id: UUID,
  tied_categories: string[],
  tie_breaking_step: string,
  winner: string
}
```

#### Classification Complete (INFO)

Logged when classification successfully completes.

```
{
  event: "CLASSIFICATION_COMPLETE",
  classification_id: UUID,
  primary_category: string,
  secondary_tags: string[],
  complexity_level: string,
  risk_level: string,
  confidence_score: number,
  state_transition: string,
  processing_time_ms: number
}
```

#### Low Confidence Warning (WARNING)

Logged when confidence is below acceptable threshold.

```
{
  event: "LOW_CONFIDENCE_WARNING",
  classification_id: UUID,
  confidence_score: number,
  threshold: number,
  primary_category: string,
  contributing_factors: object
}
```

#### Escalation Triggered (WARNING)

Logged when input is escalated.

```
{
  event: "ESCALATION_TRIGGERED",
  classification_id: UUID,
  escalation_reason: string,
  confidence_score: number,
  risk_level: string,
  candidate_categories: string[]
}
```

#### Classification Failed (ERROR)

Logged when classification fails.

```
{
  event: "CLASSIFICATION_FAILED",
  classification_id: UUID,
  failure_type: string,
  failure_code: string,
  error_message: string,
  input_hash: string
}
```

#### Audit Trail (AUDIT)

Complete audit record for every classification.

```
{
  event: "CLASSIFICATION_AUDIT",
  classification_id: UUID,
  clarification_id: UUID,
  timestamp: ISO8601,
  original_input_hash: string,
  clarified_input_hash: string,
  classification_result: {
    primary_category: string,
    secondary_tags: string[],
    complexity_level: string,
    risk_level: string,
    confidence_score: number,
    state_transition: string
  },
  classification_factors: {
    keyword_clarity: number,
    category_match_strength: number,
    input_completeness: number,
    context_availability: number
  },
  tie_breaking_applied: boolean,
  escalation_triggered: boolean,
  processing_time_ms: number
}
```

### Log Storage Requirements

- **Format**: JSON Lines (one JSON object per line)
- **Compression**: Logs older than 7 days should be compressed
- **Encryption**: AUDIT logs must be encrypted at rest
- **Access**: DEBUG/INFO logs accessible to system admins; AUDIT logs require audit role

### Log Analysis Queries

**Most common categories (last 24 hours)**:
```
SELECT primary_category, COUNT(*) 
FROM classification_logs 
WHERE timestamp > NOW() - INTERVAL 24 HOUR 
GROUP BY primary_category 
ORDER BY COUNT(*) DESC
```

**Average confidence by category**:
```
SELECT primary_category, AVG(confidence_score) 
FROM classification_logs 
WHERE log_level = 'AUDIT' 
GROUP BY primary_category
```

**Escalation rate**:
```
SELECT 
  COUNT(CASE WHEN state_transition = 'ESCALATED' THEN 1 END) as escalations,
  COUNT(*) as total,
  (escalations / total) * 100 as escalation_rate
FROM classification_logs
WHERE timestamp > NOW() - INTERVAL 7 DAY
```

---

## 20. Example Classification Scenarios

Complete worked examples demonstrating the classification system.

### Scenario 1: Simple Code Generation

**Input**: "Write a Python function to calculate the factorial of a number"

**Pre-Classification Check**:
- Clarification status: complete ✓
- Input not empty ✓
- Input structure valid ✓

**Step 1: Category Evaluation**

| Category | Keyword Matches | Count | Score |
|----------|-----------------|-------|-------|
| CODE_GENERATION | write, function, calculate | 3 | 0.95 |
| DATA_ANALYSIS | calculate | 1 | 0.30 |
| FILE_OPERATIONS | (none) | 0 | 0.10 |
| DOCUMENTATION | (none) | 0 | 0.10 |

**Step 2: Primary Category Selection**
- Highest score: CODE_GENERATION (0.95)
- No tie-breaking required

**Step 3: Secondary Tags**
- DATA_ANALYSIS: score 0.30 < threshold 0.5 → Not included
- Result: No secondary tags

**Step 4: Complexity Assessment**
- Operations: 1 (write function) → Score: 10
- Time: <5 min → Score: 10
- Dependencies: 0 → Score: 10
- Domains: 1 (coding) → Score: 20
- **Calculation**: (10×0.40) + (10×0.25) + (10×0.20) + (20×0.15) = 11.5
- **Result**: TRIVIAL

**Step 5: Risk Assessment**
- Impact: Single file, local → 10
- Reversibility: Fully reversible → 10
- Sensitivity: No data → 10
- **Calculation**: (10×0.35) + (10×0.35) + (10×0.30) = 10
- **Result**: MINIMAL

**Step 6: Confidence Calculation**
- Keyword Clarity: Explicit keywords → 1.0
- Category Match: Perfect match → 1.0
- Input Completeness: Complete → 1.0
- Context Availability: Full → 1.0
- **Calculation**: (1.0×0.30) + (1.0×0.25) + (1.0×0.25) + (1.0×0.20) = 1.0
- **Result**: 1.0 (High Confidence)

**Step 7: State Transition**
- Confidence ≥ 0.85 → CLASSIFIED
- Risk = MINIMAL → No escalation

**Final ClassificationResult**:
```json
{
  "primary_category": "CODE_GENERATION",
  "secondary_tags": [],
  "complexity_level": "TRIVIAL",
  "risk_level": "MINIMAL",
  "confidence_score": 1.0,
  "requires_clarification": false,
  "clarification_trigger": null,
  "state_transition": "CLASSIFIED",
  "classification_timestamp": "2026-02-22T08:15:00Z",
  "classification_id": "550e8400-e29b-41d4-a716-446655440001"
}
```

---

### Scenario 2: Multi-Task with Tie-Breaking

**Input**: "Debug the authentication error in the login module and write unit tests for the fix"

**Pre-Classification Check**:
- Clarification status: complete ✓
- Input not empty ✓
- Input structure valid ✓

**Step 1: Category Evaluation**

| Category | Keyword Matches | Count | Score |
|----------|-----------------|-------|-------|
| DEBUGGING | debug, error | 2 | 0.85 |
| TESTING | write, unit tests | 2 | 0.80 |
| CODE_GENERATION | write, fix | 2 | 0.70 |
| CODE_REVIEW | (none) | 0 | 0.10 |

**Step 2: Primary Category Selection**
- Highest scores: DEBUGGING (0.85), TESTING (0.80)
- Close scores, apply tie-breaking

**Tie-Breaking Step 1: Keyword Dominance**
- DEBUGGING: 2 keywords
- TESTING: 2 keywords
- Still tied

**Tie-Breaking Step 2: Action Verb Analysis**
- Primary action verb: "Debug" (first verb in input)
- "Debug" maps to DEBUGGING
- Winner: DEBUGGING

**Step 3: Secondary Tags**
- TESTING: score 0.80 > threshold 0.5 → Include
- CODE_GENERATION: score 0.70 > threshold 0.5 → Include
- Result: [TESTING, CODE_GENERATION]

**Step 4: Complexity Assessment**
- Operations: 4 (debug, fix, write tests, verify) → Score: 45
- Time: 30 min - 1 hour → Score: 50
- Dependencies: 2 (test framework, auth module) → Score: 30
- Domains: 2 (debugging, testing) → Score: 40
- **Calculation**: (45×0.40) + (50×0.25) + (30×0.20) + (40×0.15) = 18 + 12.5 + 6 + 6 = 42.5
- **Result**: MODERATE

**Step 5: Risk Assessment**
- Impact: Single module → 40
- Reversibility: Mostly reversible → 30
- Sensitivity: User data (auth) → 65
- **Calculation**: (40×0.35) + (30×0.35) + (65×0.30) = 14 + 10.5 + 19.5 = 44
- **Result**: MODERATE

**Step 6: Confidence Calculation**
- Keyword Clarity: Explicit keywords → 1.0
- Category Match: Strong match → 0.8
- Input Completeness: Complete → 1.0
- Context Availability: Full → 1.0
- **Calculation**: (1.0×0.30) + (0.8×0.25) + (1.0×0.25) + (1.0×0.20) = 0.30 + 0.20 + 0.25 + 0.20 = 0.95
- **Result**: 0.95 (High Confidence)

**Step 7: State Transition**
- Confidence ≥ 0.85 → CLASSIFIED
- Risk = MODERATE → No escalation

**Final ClassificationResult**:
```json
{
  "primary_category": "DEBUGGING",
  "secondary_tags": ["TESTING", "CODE_GENERATION"],
  "complexity_level": "MODERATE",
  "risk_level": "MODERATE",
  "confidence_score": 0.95,
  "requires_clarification": false,
  "clarification_trigger": null,
  "state_transition": "CLASSIFIED",
  "classification_timestamp": "2026-02-22T08:16:00Z",
  "classification_id": "550e8400-e29b-41d4-a716-446655440002"
}
```

---

### Scenario 3: High-Risk Production Deployment

**Input**: "Deploy the new payment processing service to production and migrate existing user payment data"

**Pre-Classification Check**:
- Clarification status: complete ✓
- Input not empty ✓
- Input structure valid ✓

**Step 1: Category Evaluation**

| Category | Keyword Matches | Count | Score |
|----------|-----------------|-------|-------|
| DEPLOYMENT | deploy, production, service | 3 | 0.95 |
| DATA_ANALYSIS | data, migrate | 2 | 0.60 |
| CODE_GENERATION | (none) | 0 | 0.10 |
| FILE_OPERATIONS | (none) | 0 | 0.10 |

**Step 2: Primary Category Selection**
- Highest score: DEPLOYMENT (0.95)
- No tie-breaking required

**Step 3: Secondary Tags**
- DATA_ANALYSIS: score 0.60 > threshold 0.5 → Include
- Result: [DATA_ANALYSIS]

**Step 4: Complexity Assessment**
- Operations: 8 (deploy, configure, migrate, verify, rollback plan, monitor, test, document) → Score: 65
- Time: 4-8 hours → Score: 85
- Dependencies: 6 (payment gateway, database, monitoring, load balancer, SSL, backup) → Score: 80
- Domains: 4 (deployment, database, security, monitoring) → Score: 80
- **Calculation**: (65×0.40) + (85×0.25) + (80×0.20) + (80×0.15) = 26 + 21.25 + 16 + 12 = 75.25
- **Result**: COMPLEX

**Step 5: Risk Assessment**
- Impact: Multiple applications → 100
- Reversibility: Difficult to reverse → 75
- Sensitivity: Financial/Security → 100
- Modifiers: Production (+15), Security keywords (+20)
- **Calculation**: (100×0.35) + (75×0.35) + (100×0.30) + 35 = 35 + 26.25 + 30 + 35 = 126.25
- **Capped**: 100
- **Result**: CRITICAL

**Step 6: Confidence Calculation**
- Keyword Clarity: Explicit keywords → 1.0
- Category Match: Perfect match → 1.0
- Input Completeness: Complete → 1.0
- Context Availability: Full → 1.0
- **Calculation**: (1.0×0.30) + (1.0×0.25) + (1.0×0.25) + (1.0×0.20) = 1.0
- **Result**: 1.0 (High Confidence)

**Step 7: State Transition**
- Confidence ≥ 0.85 → Would be CLASSIFIED
- BUT Risk = CRITICAL → Override to ESCALATED

**Final ClassificationResult**:
```json
{
  "primary_category": "DEPLOYMENT",
  "secondary_tags": ["DATA_ANALYSIS"],
  "complexity_level": "COMPLEX",
  "risk_level": "CRITICAL",
  "confidence_score": 1.0,
  "requires_clarification": false,
  "clarification_trigger": null,
  "state_transition": "ESCALATED",
  "classification_timestamp": "2026-02-22T08:17:00Z",
  "classification_id": "550e8400-e29b-41d4-a716-446655440003"
}
```

**Escalation Record**:
```json
{
  "escalation_id": "660e8400-e29b-41d4-a716-446655440003",
  "classification_id": "550e8400-e29b-41d4-a716-446655440003",
  "escalation_reason": "CRITICAL_RISK_LEVEL",
  "routing_priority": "immediate",
  "next_system": "human_review",
  "suggested_review_actions": [
    "Verify deployment checklist completion",
    "Confirm backup and rollback procedures",
    "Review data migration plan",
    "Obtain approval from payment system owner"
  ]
}
```

---

### Scenario 4: Ambiguous Input Requiring Clarification

**Input**: "Help with the database"

**Pre-Classification Check**:
- Clarification status: complete ✓
- Input not empty ✓
- Input structure valid ✓

**Step 1: Category Evaluation**

| Category | Keyword Matches | Count | Score |
|----------|-----------------|-------|-------|
| DEBUGGING | (none) | 0 | 0.15 |
| DATA_ANALYSIS | database | 1 | 0.35 |
| FILE_OPERATIONS | (none) | 0 | 0.15 |
| RESEARCH | help | 1 | 0.30 |
| CONFIGURATION | database | 1 | 0.30 |

**Step 2: Primary Category Selection**
- Highest score: DATA_ANALYSIS (0.35)
- Score below threshold (0.5)
- Multiple categories with similar low scores

**Step 3: Confidence Calculation**
- Keyword Clarity: Weak indicator → 0.3
- Category Match: Weak match → 0.4
- Input Completeness: Missing action and context → 0.3
- Context Availability: Minimal → 0.4
- **Calculation**: (0.3×0.30) + (0.4×0.25) + (0.3×0.25) + (0.4×0.20) = 0.09 + 0.10 + 0.075 + 0.08 = 0.345
- **Result**: 0.345 (Unacceptable Confidence)

**Step 4: State Transition**
- Confidence < 0.50 → ESCALATED or NEEDS_CLARIFICATION
- Clarification possible → NEEDS_CLARIFICATION

**Final ClassificationResult**:
```json
{
  "primary_category": null,
  "secondary_tags": [],
  "complexity_level": null,
  "risk_level": null,
  "confidence_score": 0.345,
  "requires_clarification": true,
  "clarification_trigger": "LOW_CONFIDENCE_AMBIGUOUS_INPUT",
  "state_transition": "NEEDS_CLARIFICATION",
  "classification_timestamp": "2026-02-22T08:18:00Z",
  "classification_id": "550e8400-e29b-41d4-a716-446655440004"
}
```

**Clarification Request**:
```json
{
  "classification_id": "550e8400-e29b-41d4-a716-446655440004",
  "clarification_trigger": "LOW_CONFIDENCE_AMBIGUOUS_INPUT",
  "candidate_categories": ["DATA_ANALYSIS", "DEBUGGING", "CONFIGURATION", "RESEARCH"],
  "missing_elements": ["action", "scope"],
  "suggested_questions": [
    "What would you like to do with the database? (query, fix, configure, analyze)",
    "Which database are you referring to?",
    "Is there a specific issue you're experiencing?"
  ]
}


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "omprasad122007-rgb",
  "slug": "input-classification-v1",
  "displayName": "input classification",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771737021241,
    "commit": "https://github.com/openclaw/skills/commit/627641988fbb0e83dba21a5e555fcc1e6b146dfa"
  },
  "history": []
}
```

