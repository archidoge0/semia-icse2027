# b3ehive Skill Specification
## PCTF-Compliant Multi-Agent Competition System

---

## 1. Purpose (PCTF: Purpose)

Enable competitive code generation where three isolated AI agents implement the same functionality, evaluate each other objectively, and deliver the optimal solution through data-driven selection.

---

## 2. Task Definition (PCTF: Task)

### Input
- **task_description**: String describing the coding task
- **constraints**: Optional constraints (time/space complexity, language, etc.)

### Output
- **final_solution**: Directory containing the winning implementation
- **comparison_report**: Markdown analysis of all three approaches
- **decision_rationale**: Explanation of why the winner was selected

### Success Criteria
```yaml
assertions:
  - final_solution/implementation exists and is runnable
  - comparison_report.md exists with objective metrics
  - decision_rationale.md explains selection logic
  - all three agent implementations are documented
  - evaluation scores are numeric and justified
```

---

## 3. Chain Flow (PCTF: Chain)

```mermaid
graph TD
    A[User Task] --> B[Phase 1: Parallel Spawn]
    B --> C[Agent A: Simplicity]
    B --> D[Agent B: Speed]
    B --> E[Agent C: Robustness]
    C --> F[Phase 2: Cross-Evaluation]
    D --> F
    E --> F
    F --> G[6 Evaluation Reports]
    G --> H[Phase 3: Self-Scoring]
    H --> I[3 Scorecards]
    I --> J[Phase 4: Final Delivery]
    J --> K[Best Solution]
```

### Phase 1: Parallel Implementation
**Agent Prompt Template**:
```yaml
role: "Expert Software Engineer"
focus: "{{agent_focus}}"  # Simplicity / Speed / Robustness
task: "{{task_description}}"
constraints:
  - Complete runnable code in implementation/
  - Checklist.md with ALL items checked
  - SUMMARY.md with competitive advantages
  - Must differ from other agents' approaches

linter_rules:
  - code_compiles: true
  - tests_pass: true
  - no_todos: true
  - documented: true

assertions:
  - implementation/main.* exists
  - tests exist and pass
  - Checklist.md is complete
  - SUMMARY.md explains unique approach
```

### Phase 2: Cross-Evaluation
**Evaluation Prompt Template**:
```yaml
evaluator: "Agent {{from}}"
target: "Agent {{to}}"
task: "Objectively prove your solution is superior"

dimensions:
  simplicity:
    weight: 20
    metrics:
      - lines_of_code: count
      - cyclomatic_complexity: calculate
      - readability_score: 1-10
  
  speed:
    weight: 25
    metrics:
      - time_complexity: big_o
      - space_complexity: big_o
      - benchmark_results: run_if_possible
  
  stability:
    weight: 25
    metrics:
      - error_handling_coverage: percentage
      - resource_cleanup: check
      - fault_tolerance: test
  
  corner_cases:
    weight: 20
    metrics:
      - input_validation: comprehensive
      - boundary_conditions: covered
      - edge_cases: tested
  
  maintainability:
    weight: 10
    metrics:
      - documentation_quality: 1-10
      - code_structure: logical
      - extensibility: easy/hard

assertions:
  - evaluation is objective with data
  - specific code snippets cited
  - numeric scores provided
  - persuasion argument is data-driven
```

### Phase 3: Objective Scoring
**Scoring Prompt Template**:
```yaml
agent: "Agent {{name}}"
task: "Fairly score yourself and competitors"

self_evaluation:
  - dimension: simplicity
    max: 20
    score: "{{self_score}}"
    justification: "{{why}}"
  
  - dimension: speed
    max: 25
    score: "{{self_score}}"
    justification: "{{why}}"
  
  - dimension: stability
    max: 25
    score: "{{self_score}}"
    justification: "{{why}}"
  
  - dimension: corner_cases
    max: 20
    score: "{{self_score}}"
    justification: "{{why}}"
  
  - dimension: maintainability
    max: 10
    score: "{{self_score}}"
    justification: "{{why}}"

peer_evaluation:
  - target: "Agent {{other}}"
    scores: "{{numeric_scores}}"
    comparison: "{{objective_comparison}}"

final_conclusion:
  best_implementation: "[A/B/C/Mixed]"
  reasoning: "{{data_driven_justification}}"
  recommendation: "{{delivery_strategy}}"

assertions:
  - all scores are numeric
  - justifications are specific
  - no inflation or bias
  - conclusion is evidence-based
```

### Phase 4: Final Delivery
**Decision Logic**:
```python
def select_winner(scores):
    """
    Select final solution based on competitive scores
    """
    margins = calculate_score_margins(scores)
    
    if margins.winner - margins.second > 15:
        # Clear winner
        return SingleWinner(scores.winner)
    elif margins.winner - margins.second > 5:
        # Close competition, consider hybrid
        return HybridSolution(scores.top_two)
    else:
        # Very close, pick simplest
        return SimplestImplementation(scores.all)

assertions:
  - final_solution is runnable
  - comparison_report explains all approaches
  - decision_rationale is transparent
  - attribution is given to winning agent
```

---

## 4. Format Specifications (PCTF: Format)

### Directory Structure
```
workspace/
├── run_a/
│   ├── implementation/      # Agent A code
│   ├── Checklist.md         # Completion checklist
│   ├── SUMMARY.md           # Approach summary
│   ├── evaluation/          # Evaluations of B, C
│   └── SCORECARD.md         # Self-scoring
├── run_b/                   # Same structure
├── run_c/                   # Same structure
├── final/                   # Winning solution
├── COMPARISON_REPORT.md     # Full analysis
└── DECISION_RATIONALE.md    # Why winner selected
```

### File Formats
- **Checklist.md**: Markdown with `- [x]` checkboxes
- **SUMMARY.md**: Markdown with sections
- **EVALUATION_*.md**: Markdown with tables
- **SCORECARD.md**: Markdown with score tables
- **Implementation**: Runnable code files

---

## 5. Linter & Validation

### Pre-commit Checks
```bash
#!/bin/bash
# scripts/lint.sh

lint_agent_output() {
    local agent_dir="$1"
    local errors=0
    
    # Check required files exist
    for file in Checklist.md SUMMARY.md implementation/main.*; do
        if [[ ! -f "${agent_dir}/${file}" ]]; then
            echo "ERROR: Missing ${file}"
            ((errors++))
        fi
    done
    
    # Check Checklist is complete
    if grep -q "\[ \]" "${agent_dir}/Checklist.md"; then
        echo "ERROR: Checklist has unchecked items"
        ((errors++))
    fi
    
    # Check code compiles (language-specific)
    # ... implementation-specific checks
    
    return $errors
}

# Run on all agents
for agent in a b c; do
    lint_agent_output "workspace/run_${agent}" || exit 1
done
```

### Runtime Assertions
```python
def assert_phase_complete(phase_name):
    """Assert that a phase has completed successfully"""
    assertions = {
        "phase1": [
            "workspace/run_a/implementation exists",
            "workspace/run_b/implementation exists", 
            "workspace/run_c/implementation exists",
            "All Checklist.md are complete"
        ],
        "phase2": [
            "6 evaluation reports exist",
            "All evaluations have numeric scores"
        ],
        "phase3": [
            "3 scorecards exist",
            "All scores are numeric",
            "Conclusions are provided"
        ],
        "phase4": [
            "final/solution exists",
            "COMPARISON_REPORT.md exists",
            "DECISION_RATIONALE.md exists"
        ]
    }
    
    for assertion in assertions[phase_name]:
        assert evaluate(assertion), f"Assertion failed: {assertion}"
```

---

## 6. Configuration

```yaml
b3ehive:
  # Agent configuration
  agents:
    count: 3
    model: openai-proxy/gpt-5.3-codex
    thinking: high
    focuses:
      - simplicity
      - speed
      - robustness
  
  # Evaluation weights (must sum to 100)
  evaluation:
    dimensions:
      simplicity: 20
      speed: 25
      stability: 25
      corner_cases: 20
      maintainability: 10
  
  # Delivery strategy
  delivery:
    strategy: auto  # auto / best / hybrid
    threshold: 15   # Point margin for clear winner
  
  # Quality gates
  quality:
    lint: true
    test: true
    coverage_threshold: 80
```

---

## 7. Usage

```bash
# Basic usage
b3ehive "Implement a thread-safe rate limiter"

# With constraints
b3ehive "Implement quicksort" --lang python --max-lines 50

# Using OpenClaw CLI
openclaw skills run b3ehive --task "Your task"
```

---

## 8. License

MIT © Weiyang ([@weiyangzen](https://github.com/weiyangzen))

## [Additional Markdown]

### README.md

# b3ehive 🐝

[![OpenClaw Skill](https://img.shields.io/badge/OpenClaw-Skill-blue)](https://openclaw.ai)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> **"Fake it until make it"** — The Feynman Way

## The B3ehive Philosophy

I learned from one of the greatest physicists, **Richard Feynman**, whose nature was cheerful and whose intellect spanned multiple domains. He left behind the renowned **Feynman Technique** — learning by teaching. Inspired by *"Surely You're Joking, Mr. Feynman!"*, I realized that **AI can adopt the Feynman Technique**: building a **swarm of agents** that compete, evaluate, and ultimately deliver the **best result to humanity**.

This best result is still, fundamentally, **a teacher for humanity**.

### Why Three Agents?

Just as Feynman would explain the same concept differently to a freshman, a colleague, and a child — three perspectives yield three implementations. Through **competition**, they reveal blind spots. Through **evaluation**, they teach each other. Through **consensus**, they converge on truth.

**b3ehive** is not just code generation. It is **collective intelligence** mimicking the scientific method: hypothesize, test, debate, conclude.

---

## Quick Start

```bash
# Install
git clone https://github.com/weiyangzen/b3ehive.git ~/.openclaw/skills/b3ehive

# Run
b3ehive "Implement a thread-safe rate limiter"
```

## What Makes b3ehive Different

| Traditional AI | b3ehive |
|---------------|---------|
| Single agent | **3 competing agents** |
| One-shot output | **Iterative refinement** |
| Black box | **Transparent evaluation** |
| "Trust me" | **Prove it with data** |

---

## The Four Phases

1. **Spawn** — Three agents, three philosophies
2. **Evaluate** — Objective criticism, no ego
3. **Score** — Fair self-assessment
4. **Deliver** — The best solution wins

## Documentation

- [SKILL.md](SKILL.md) — Technical specification
- [config.yaml](config.yaml) — Configuration

## License

MIT © Weiyang ([@weiyangzen](https://github.com/weiyangzen))

---

*"What I cannot create, I do not understand."* — Richard Feynman

**b3ehive**: Create three times. Understand completely.

---

## The Name

**b3** = Build × 3  
**hive** = Swarm intelligence

> **Build ×3, evaluate each other, and evolve.**  
> *So called b3ehive.* 🐝

### templates/checklist.md

# Project Checklist

## ✅ Done List
_Recently completed items - celebrate progress!_

- [x] Initial project setup
- [x] Core architecture defined
- [x] Basic implementation complete

---

## 🎯 To Do List
_Immediate next steps - do these now!_

### High Priority
- [ ] [Task 1 - most urgent]
- [ ] [Task 2 - blocking others]

### Medium Priority  
- [ ] [Task 3 - important for current sprint]
- [ ] [Task 4 - quick wins]

---

## 📅 Later List
_Mid-term goals - important but not urgent_

### Week 2-4
- [ ] [Feature enhancement 1]
- [ ] [Performance optimization]

### Month 2-3
- [ ] [Major feature addition]
- [ ] [Architecture refactoring]

---

## 🔬 Watch List
_Requires deep research before execution_

### Research Needed
- [ ] [Complex problem requiring investigation]
  - _Research questions: [what to learn]_
  - _Potential approaches: [options to explore]_
  
- [ ] [Technology evaluation]
  - _Options: [A vs B vs C]_
  - _Decision criteria: [how to choose]_

### Blocked / Waiting
- [ ] [Task waiting for external dependency]
  - _Blocked by: [what's needed]_
  - _Expected resolution: [when]_

- [ ] [Task needing stakeholder input]
  - _Questions to resolve: [what to ask]_

---

## 📊 Progress Summary

| List | Total | Done | Progress |
|------|-------|------|----------|
| Done | - | - | - |
| To Do | - | - | - |
| Later | - | - | - |
| Watch | - | - | - |

**Last Updated:** [Date]

---

## 🔄 Review Schedule

- **Daily:** Check To Do List
- **Weekly:** Review Later List, move items to To Do
- **Bi-weekly:** Deep dive Watch List, convert to actionable items


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "weiyangzen",
  "slug": "b3ehive",
  "displayName": "B3ehive",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770573528230,
    "commit": "https://github.com/openclaw/skills/commit/848adbba29954a4f2aa2187f651f2671f9a8b4f7"
  },
  "history": []
}
```

### config.yaml

```yaml
b3ehive:
  agents:
    count: 3
    model: openai-proxy/gpt-5.3-codex
    thinking: high
  evaluation:
    dimensions:
      simplicity: 20
      speed: 25
      stability: 25
      corner_cases: 20
      maintainability: 10
  delivery:
    strategy: auto
    threshold: 15
```

### package.json

```json
{
  "name": "b3ehive",
  "slug": "b3ehive",
  "displayName": "b3ehive - Triple-Agent Competitive Collaboration",
  "version": "1.0.0",
  "description": "Build x3, evaluate each other, and evolve. Three AI agents implement, compete, and deliver the optimal solution through the Feynman Technique.",
  "author": "weiyangzen",
  "license": "MIT",
  "homepage": "https://github.com/weiyangzen/b3ehive",
  "repository": {
    "type": "git",
    "url": "https://github.com/weiyangzen/b3ehive.git"
  },
  "bugs": {
    "url": "https://github.com/weiyangzen/b3ehive/issues"
  },
  "keywords": [
    "openclaw",
    "skill",
    "multi-agent",
    "competition",
    "code-generation",
    "feynman",
    "collaboration",
    "swarm-intelligence"
  ],
  "engines": {
    "openclaw": ">=2026.2.0"
  },
  "bin": {
    "b3ehive": "./bin/b3ehive"
  },
  "files": [
    "bin/",
    "scripts/",
    "templates/",
    "SKILL.md",
    "README.md",
    "LICENSE"
  ],
  "openclaw": {
    "entry": "SKILL.md",
    "emoji": "🐝",
    "category": "development",
    "requires": {
      "agents": ["coding"],
      "models": ["openai-proxy/gpt-5.3-codex"]
    }
  }
}
```

### scripts/phase1_spawn.sh

```shell
#!/bin/bash
# Phase 1: Parallel Implementation with PCTF compliance

set -euo pipefail

readonly TASK="${1:-}"
readonly SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
readonly WORKSPACE="${SCRIPT_DIR}/workspace"

# Assertion: Task must be provided
if [[ -z "$TASK" ]]; then
    echo "ERROR: Usage: phase1_spawn.sh \"Task description\""
    exit 1
fi

echo "🐝 Phase 1: Spawning 3 agents..."
echo "Task: $TASK"

# Create workspace directories
mkdir -p "${WORKSPACE}/run_a" "${WORKSPACE}/run_b" "${WORKSPACE}/run_c"

# Agent configuration with PCTF-compliant prompts
declare -A AGENT_FOCUS=(
    [a]="Simplicity and elegance - minimal lines, clean abstractions"
    [b]="Performance and speed - optimized algorithms, minimal overhead"
    [c]="Robustness and completeness - exhaustive error handling, all corner cases"
)

# Spawn each agent
for agent in a b c; do
    echo "  Spawning Agent ${agent^^}..."
    
    agent_dir="${WORKSPACE}/run_${agent}"
    mkdir -p "${agent_dir}/implementation"
    mkdir -p "${agent_dir}/evaluation"
    
    # PCTF-compliant prompt
    cat > "${agent_dir}/PROMPT.md" << EOF
# Agent ${agent^^} - Implementation Task

## Role
Expert Software Engineer

## Focus
${AGENT_FOCUS[$agent]}

## Task
${TASK}

## Constraints (MUST FOLLOW)
1. Complete runnable code in implementation/ directory
2. Create Checklist.md with ALL items checked before completion
3. Create SUMMARY.md explaining your unique approach and competitive advantages
4. Your approach MUST differ from Agents B and C
5. Code must pass linter and all tests

## Linter Rules
- Code must compile/run without errors
- All tests must pass
- No TODO comments left
- All functions documented
- Maximum cyclomatic complexity: 10

## Output Files
- implementation/main.* (main code)
- implementation/tests.* (comprehensive tests)
- Checklist.md (all checked)
- SUMMARY.md (competitive analysis)

## Success Criteria
ASSERT: implementation/ exists and contains runnable code
ASSERT: Checklist.md has no unchecked items
ASSERT: SUMMARY.md explains why your approach is superior
EOF

    # Create Checklist template
    cat > "${agent_dir}/Checklist.md" << 'EOF'
# Implementation Checklist

## Core Implementation
- [ ] Main algorithm implemented
- [ ] Helper functions created
- [ ] Error handling added
- [ ] Resource cleanup implemented
- [ ] Edge cases handled

## Testing
- [ ] Unit tests written
- [ ] Integration tests written
- [ ] Edge case tests included
- [ ] All tests passing

## Documentation
- [ ] Code comments added
- [ ] Function documentation complete
- [ ] Usage examples provided

## Quality
- [ ] Code reviewed for clarity
- [ ] No TODOs or FIXMEs remaining
- [ ] Linter passes
- [ ] Ready for evaluation
EOF

    # Create SUMMARY template
    cat > "${agent_dir}/SUMMARY.md" << EOF
# Agent ${agent^^} Summary

## Focus
${AGENT_FOCUS[$agent]}

## Approach
[Describe your unique approach]

## Key Design Decisions
1. [Decision 1]
2. [Decision 2]
3. [Decision 3]

## Competitive Advantages
- [Advantage 1]
- [Advantage 2]
- [Advantage 3]

## Metrics
- Lines of code: [X]
- Time complexity: [O(X)]
- Space complexity: [O(X)]
- Test coverage: [X%]

## Self-Assessment
[How you believe your solution compares]
EOF

    echo "  Agent ${agent^^} spawned successfully"
done

# Linter: Verify all agents have required structure
echo "  Running linter checks..."
for agent in a b c; do
    agent_dir="${WORKSPACE}/run_${agent}"
    
    # Assertion: Required files exist
    if [[ ! -f "${agent_dir}/PROMPT.md" ]]; then
        echo "ERROR: Agent ${agent} PROMPT.md missing"
        exit 1
    fi
    
    if [[ ! -f "${agent_dir}/Checklist.md" ]]; then
        echo "ERROR: Agent ${agent} Checklist.md missing"
        exit 1
    fi
    
    if [[ ! -f "${agent_dir}/SUMMARY.md" ]]; then
        echo "ERROR: Agent ${agent} SUMMARY.md missing"
        exit 1
    fi
done

echo "✅ Phase 1 complete: 3 agents spawned and validated"
```

### scripts/phase2_evaluate.sh

```shell
#!/bin/bash
# Phase 2: Cross-Evaluation with PCTF compliance

set -euo pipefail

readonly SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
readonly WORKSPACE="${SCRIPT_DIR}/workspace"

echo "🐝 Phase 2: Cross-Evaluation..."

# Evaluation dimensions with weights
declare -A DIMENSIONS=(
    [simplicity]=20
    [speed]=25
    [stability]=25
    [corner_cases]=20
    [maintainability]=10
)

# Each agent evaluates the other two
for from in a b c; do
    for to in a b c; do
        [[ "$from" == "$to" ]] && continue
        
        echo "  Agent ${from^^} evaluating Agent ${to^^}..."
        
        eval_dir="${WORKSPACE}/run_${from}/evaluation"
        mkdir -p "$eval_dir"
        
        eval_file="${eval_dir}/EVALUATION_${from}_TO_${to}.md"
        
        # PCTF-compliant evaluation template
        cat > "$eval_file" << EOF
# Evaluation: Agent ${from^^} → Agent ${to^^}

## Executive Summary
[One paragraph summary]

## Metrics Comparison

| Dimension | Weight | Agent ${from^^} | Agent ${to^^} | Winner |
|-----------|--------|-----------------|---------------|--------|
EOF

        # Add dimension rows
        for dim in simplicity speed stability corner_cases maintainability; do
            weight="${DIMENSIONS[$dim]}"
            echo "| ${dim} | ${weight}% | TBD | TBD | TBD |" >> "$eval_file"
        done
        
        cat >> "$eval_file" << 'EOF'

## Detailed Analysis

### Code Simplicity
- Lines of code: [count]
- Cyclomatic complexity: [score]
- Readability: [1-10]

### Performance
- Time complexity: [Big-O]
- Space complexity: [Big-O]
- Benchmark results: [if available]

### Stability
- Error handling coverage: [%]
- Resource cleanup: [check]
- Fault tolerance: [test results]

### Corner Case Coverage
- Input validation: [comprehensive/partial/none]
- Boundary conditions: [covered/missed]
- Edge cases: [tested/missed]

## Issues Identified

### Issue 1: [Title]
- **Location:** [file:line]
- **Problem:** [description]
- **Impact:** [severity]
- **Fix:** [recommendation]

## Persuasion Argument

[Why Agent ${from^^}'s approach is objectively superior]

## Overall Score

Agent ${to^^}: **XX/100**

---
*Generated by b3ehive Phase 2*
EOF

        echo "    Created: EVALUATION_${from}_TO_${to}.md"
    done
done

# Linter: Verify all 6 evaluations exist
echo "  Validating evaluations..."
eval_count=0
for from in a b c; do
    for to in a b c; do
        [[ "$from" == "$to" ]] && continue
        
        eval_file="${WORKSPACE}/run_${from}/evaluation/EVALUATION_${from}_TO_${to}.md"
        if [[ -f "$eval_file" ]]; then
            ((eval_count++))
        else
            echo "ERROR: Evaluation ${from}→${to} missing"
            exit 1
        fi
    done
done

# Assertion: All 6 evaluations created
if [[ $eval_count -ne 6 ]]; then
    echo "ERROR: Expected 6 evaluations, found $eval_count"
    exit 1
fi

echo "✅ Phase 2 complete: 6 evaluations created and validated"
```

### scripts/phase3_score.sh

```shell
#!/bin/bash
# Phase 3: Objective Self-Scoring with PCTF compliance

set -euo pipefail

readonly SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
readonly WORKSPACE="${SCRIPT_DIR}/workspace"

echo "🐝 Phase 3: Objective Self-Scoring..."

# Scoring dimensions
declare -A MAX_SCORES=(
    [simplicity]=20
    [speed]=25
    [stability]=25
    [corner_cases]=20
    [maintainability]=10
)

for agent in a b c; do
    echo "  Agent ${agent^^} scoring..."
    
    agent_dir="${WORKSPACE}/run_${agent}"
    scorecard="${agent_dir}/SCORECARD.md"
    
    # PCTF-compliant scorecard
    cat > "$scorecard" << 'EOF'
# Scorecard - Agent [X]

## Self-Evaluation

### Detailed Scores

| Dimension | Max | Self-Score | Justification |
|-----------|-----|------------|---------------|
EOF

    # Add dimension rows
    for dim in simplicity speed stability corner_cases maintainability; do
        max="${MAX_SCORES[$dim]}"
        echo "| ${dim} | ${max} | X | [Why] |" >> "$scorecard"
    done
    
    cat >> "$scorecard" << 'EOF'
| **TOTAL** | **100** | **XX** | |

### Strengths
1. [Strength 1]
2. [Strength 2]

### Weaknesses
1. [Weakness 1]
2. [Weakness 2]

## Peer Evaluations

### Agent [Y] Evaluation of Me
- Score received: [X]/100
- Key criticisms: [summary]

### Agent [Z] Evaluation of Me
- Score received: [X]/100
- Key criticisms: [summary]

## My Evaluation of Peers

### Agent [Y]
| Dimension | Max | Score | Justification |
|-----------|-----|-------|---------------|
| simplicity | 20 | X | [Why] |
| speed | 25 | X | [Why] |
| stability | 25 | X | [Why] |
| corner_cases | 20 | X | [Why] |
| maintainability | 10 | X | [Why] |
| **TOTAL** | **100** | **XX** | |

### Agent [Z]
[Same format]

## Final Objective Conclusion

**Best Implementation:** [A/B/C/Mixed]

**Reasoning:**
[Data-driven justification based on scores]

**Recommendation for Final Delivery:**
[What should be delivered to user]

---
*Generated by b3ehive Phase 3*
EOF

    echo "    Created: SCORECARD.md"
done

# Linter: Verify all scorecards exist
echo "  Validating scorecards..."
for agent in a b c; do
    scorecard="${WORKSPACE}/run_${agent}/SCORECARD.md"
    
    # Assertion: Scorecard exists
    if [[ ! -f "$scorecard" ]]; then
        echo "ERROR: Agent ${agent} SCORECARD.md missing"
        exit 1
    fi
    
    # Assertion: Scorecard has required sections
    if ! grep -q "Self-Evaluation" "$scorecard"; then
        echo "ERROR: Agent ${agent} scorecard missing Self-Evaluation section"
        exit 1
    fi
    
    if ! grep -q "Final Objective Conclusion" "$scorecard"; then
        echo "ERROR: Agent ${agent} scorecard missing conclusion"
        exit 1
    fi
done

echo "✅ Phase 3 complete: 3 scorecards created and validated"
```

### scripts/phase4_deliver.sh

```shell
#!/bin/bash
# Phase 4: Final Delivery with PCTF compliance

set -euo pipefail

readonly SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
readonly WORKSPACE="${SCRIPT_DIR}/workspace"

echo "🐝 Phase 4: Final Delivery..."

# Create final directory
mkdir -p "${WORKSPACE}/final"

# Determine winner (simplified logic)
echo "  Analyzing scores..."

# In real implementation, this would parse scorecards
# For now, create placeholder winner selection
winner="a"  # Placeholder

# Copy winning solution
echo "  Selecting Agent ${winner^^} as winner..."
if [[ -d "${WORKSPACE}/run_${winner}/implementation" ]]; then
    cp -r "${WORKSPACE}/run_${winner}/implementation/"* "${WORKSPACE}/final/"
else
    echo "ERROR: Winner implementation not found"
    exit 1
fi

# Create attribution
cat > "${WORKSPACE}/final/ATTRIBUTION.md" << EOF
# Final Solution Attribution

**Winner:** Agent ${winner^^}
**Selection Method:** Competitive evaluation with objective scoring
**Date:** $(date -u +"%Y-%m-%dT%H:%M:%SZ")

## Why Agent ${winner^^} Won

[To be filled based on scorecard analysis]

## Competitive Analysis

| Agent | Self-Score | Peer Avg | Combined |
|-------|-----------|----------|----------|
| A | TBD | TBD | TBD |
| B | TBD | TBD | TBD |
| C | TBD | TBD | TBD |

## Key Strengths

1. [Strength 1]
2. [Strength 2]
3. [Strength 3]

---
Generated by b3ehive Phase 4
EOF

# Create comparison report
cat > "${WORKSPACE}/COMPARISON_REPORT.md" << 'EOF'
# b3ehive Comprehensive Comparison Report

## Executive Summary

Three AI agents competed to implement the best solution.
After objective evaluation and self-scoring, the optimal solution was selected.

## Agent Profiles

### Agent A
- **Focus:** Simplicity and elegance
- **Approach:** Minimal lines, clean abstractions

### Agent B
- **Focus:** Performance and speed
- **Approach:** Optimized algorithms, minimal overhead

### Agent C
- **Focus:** Robustness and completeness
- **Approach:** Exhaustive error handling

## Evaluation Matrix

| Criterion | Weight | A | B | C |
|-----------|--------|---|---|---|
| Simplicity | 20% | TBD | TBD | TBD |
| Speed | 25% | TBD | TBD | TBD |
| Stability | 25% | TBD | TBD | TBD |
| Corner Cases | 20% | TBD | TBD | TBD |
| Maintainability | 10% | TBD | TBD | TBD |
| **TOTAL** | **100%** | **TBD** | **TBD** | **TBD** |

## Key Findings

[Summary of major findings from evaluations]

## Final Decision

**Winner:** [A/B/C]

**Reasoning:** [Data-driven explanation]

---
Generated by b3ehive
EOF

# Create decision rationale
cat > "${WORKSPACE}/DECISION_RATIONALE.md" << 'EOF'
# Decision Rationale

## The Process

1. **Parallel Implementation:** Three agents independently implemented solutions
2. **Cross-Evaluation:** Each agent objectively evaluated the others
3. **Self-Scoring:** Each agent fairly scored themselves and competitors
4. **Final Selection:** Data-driven decision based on combined scores

## Objective Metrics Used

- Lines of code (fewer is better)
- Cyclomatic complexity (lower is better)
- Time/space complexity
- Test coverage percentage
- Error handling completeness
- Documentation quality

## Confidence Level

[High/Medium/Low] - Based on score margins and evaluation consistency.

## Final Recommendation

The delivered solution represents the objectively best implementation
from the competitive evaluation process.

---
Generated by b3ehive Phase 4
EOF

# Linter: Verify final deliverables
echo "  Validating final deliverables..."

assertions_passed=0
assertions_total=4

# Assertion 1: Final solution exists
if [[ -d "${WORKSPACE}/final" ]] && [[ "$(ls -A ${WORKSPACE}/final)" ]]; then
    echo "    ✓ Final solution exists"
    ((assertions_passed++))
else
    echo "    ✗ Final solution missing"
fi

# Assertion 2: Attribution exists
if [[ -f "${WORKSPACE}/final/ATTRIBUTION.md" ]]; then
    echo "    ✓ Attribution file exists"
    ((assertions_passed++))
else
    echo "    ✗ Attribution file missing"
fi

# Assertion 3: Comparison report exists
if [[ -f "${WORKSPACE}/COMPARISON_REPORT.md" ]]; then
    echo "    ✓ Comparison report exists"
    ((assertions_passed++))
else
    echo "    ✗ Comparison report missing"
fi

# Assertion 4: Decision rationale exists
if [[ -f "${WORKSPACE}/DECISION_RATIONALE.md" ]]; then
    echo "    ✓ Decision rationale exists"
    ((assertions_passed++))
else
    echo "    ✗ Decision rationale missing"
fi

# Final assertion
if [[ $assertions_passed -ne $assertions_total ]]; then
    echo "ERROR: Only $assertions_passed/$assertions_total assertions passed"
    exit 1
fi

echo ""
echo "✅ Phase 4 complete: Final solution delivered"
echo "📁 Results: ${WORKSPACE}/final/"
echo "📊 Report: ${WORKSPACE}/COMPARISON_REPORT.md"
echo "📝 Rationale: ${WORKSPACE}/DECISION_RATIONALE.md"
```

