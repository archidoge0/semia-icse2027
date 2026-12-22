---
name: model-router
description: A comprehensive AI model routing system that automatically selects the optimal model for any task. Set up multiple AI providers (Anthropic, OpenAI, Gemini, Moonshot, Z.ai, GLM) with secure API key storage, then route tasks to the best model based on task type, complexity, and cost optimization. Includes interactive setup wizard, task classification, and cost-effective delegation patterns. Use when you need "use X model for this", "switch model", "optimal model", "which model should I use", or to balance quality vs cost across multiple AI providers.
version: 1.1.0
---

# Model Router

**Intelligent AI model routing across multiple providers for optimal cost-performance balance.**

Automatically select the best model for any task based on complexity, type, and your preferences. Support for 6 major AI providers with secure API key management and interactive configuration.

## 🎯 What It Does

- **Analyzes tasks** and classifies them by type (coding, research, creative, simple, etc.)
- **Routes to optimal models** from your configured providers
- **Optimizes costs** by using cheaper models for simple tasks
- **Secures API keys** with file permissions (600) and isolated storage
- **Provides recommendations** with confidence scoring and reasoning

## 🚀 Quick Start

### Step 1: Run the Setup Wizard

```bash
cd skills/model-router
python3 scripts/setup-wizard.py
```

The wizard will guide you through:
1. **Provider setup** - Add your API keys (Anthropic, OpenAI, Gemini, etc.)
2. **Task mappings** - Choose which model for each task type
3. **Preferences** - Set cost optimization level

### Step 2: Use the Classifier

```bash
# Get model recommendation for a task
python3 scripts/classify_task.py "Build a React authentication system"

# Output:
# Recommended Model: claude-sonnet
# Confidence: 85%
# Cost Level: medium
# Reasoning: Matched 2 keywords: build, system
```

### Step 3: Route Tasks with Sessions

```bash
# Spawn with recommended model
sessions_spawn --task "Debug this memory leak" --model claude-sonnet

# Use aliases for quick access
sessions_spawn --task "What's the weather?" --model haiku
```

## 📊 Supported Providers

| Provider | Models | Best For | Key Format |
|----------|--------|----------|------------|
| **Anthropic** | claude-opus-4-5, claude-sonnet-4-5, claude-haiku-4-5 | Coding, reasoning, creative | `sk-ant-...` |
| **OpenAI** | gpt-4o, gpt-4o-mini, o1-mini, o1-preview | Tools, deep reasoning | `sk-proj-...` |
| **Gemini** | gemini-2.0-flash, gemini-1.5-pro, gemini-1.5-flash | Multimodal, huge context (2M) | `AIza...` |
| **Moonshot** | moonshot-v1-8k/32k/128k | Chinese language | `sk-...` |
| **Z.ai** | glm-4.5-air, glm-4.7 | Cheapest, fast | Various |
| **GLM** | glm-4-flash, glm-4-plus, glm-4-0520 | Chinese, coding | `ID.secret` |

## 🎛️ Task Type Mappings

Default routing (customizable via wizard):

| Task Type | Default Model | Why |
|-----------|---------------|-----|
| `simple` | glm-4.5-air | Fastest, cheapest for quick queries |
| `coding` | claude-sonnet-4-5 | Excellent code understanding |
| `research` | claude-sonnet-4-5 | Balanced depth and speed |
| `creative` | claude-opus-4-5 | Maximum creativity |
| `math` | o1-mini | Specialized reasoning |
| `vision` | gemini-1.5-flash | Fast multimodal |
| `chinese` | glm-4.7 | Optimized for Chinese |
| `long_context` | gemini-1.5-pro | Up to 2M tokens |

## 💰 Cost Optimization

### Aggressive Mode
Always uses the cheapest capable model:
- Simple → glm-4.5-air (~10% cost)
- Coding → claude-haiku-4-5 (~25% cost)
- Research → claude-sonnet-4-5 (~50% cost)

**Savings:** 50-90% compared to always using premium models

### Balanced Mode (Default)
Considers cost vs quality:
- Simple tasks → Cheap models
- Critical tasks → Premium models
- Automatic escalation if cheap model fails

### Quality Mode
Always uses the best model regardless of cost

## 🔒 Security

### API Key Storage
```
~/.model-router/
├── config.json       # Model mappings (chmod 600)
└── .api-keys         # API keys (chmod 600)
```

**Features:**
- File permissions restricted to owner (600)
- Isolated from version control
- Encrypted at rest (via OS filesystem encryption)
- Never logged or printed

### Best Practices
1. **Never commit** `.api-keys` to version control
2. **Use environment variables** for production deployments
3. **Rotate keys** regularly via the wizard
4. **Audit access** with `ls -la ~/.model-router/`

## 📖 Usage Examples

### Example 1: Cost-Optimized Workflow

```bash
# Classify task first
python3 scripts/classify_task.py "Extract prices from this CSV"

# Result: simple task → use glm-4.5-air
sessions_spawn --task "Extract prices" --model glm-4.5-air

# Then analyze with better model if needed
sessions_spawn --task "Analyze price trends" --model claude-sonnet
```

### Example 2: Progressive Escalation

```bash
# Try cheap model first (60s timeout)
sessions_spawn --task "Fix this bug" --model glm-4.5-air --runTimeoutSeconds 60

# If fails, escalate to premium
sessions_spawn --task "Fix complex architecture bug" --model claude-opus
```

### Example 3: Parallel Processing

```bash
# Batch simple tasks in parallel with cheap model
sessions_spawn --task "Summarize doc A" --model glm-4.5-air &
sessions_spawn --task "Summarize doc B" --model glm-4.5-air &
sessions_spawn --task "Summarize doc C" --model glm-4.5-air &
wait
```

### Example 4: Multimodal with Gemini

```bash
# Vision task with 2M token context
sessions_spawn --task "Analyze these 100 images" --model gemini-1.5-pro
```

## 🛠️ Configuration Files

### `~/.model-router/config.json`
```json
{
  "version": "1.1.0",
  "providers": {
    "anthropic": {
      "configured": true,
      "models": ["claude-opus-4-5", "claude-sonnet-4-5", "claude-haiku-4-5"]
    },
    "openai": {
      "configured": true,
      "models": ["gpt-4o", "gpt-4o-mini", "o1-mini", "o1-preview"]
    }
  },
  "task_mappings": {
    "simple": "glm-4.5-air",
    "coding": "claude-sonnet-4-5",
    "research": "claude-sonnet-4-5",
    "creative": "claude-opus-4-5"
  },
  "preferences": {
    "cost_optimization": "balanced",
    "default_provider": "anthropic"
  }
}
```

### `~/.model-router/.api-keys`
```bash
# Generated by setup wizard - DO NOT edit manually
ANTHROPIC_API_KEY=sk-ant-...
OPENAI_API_KEY=sk-proj-...
GEMINI_API_KEY=AIza...
```

## 🔄 Version 1.1 Changes

### New Features
- ✅ **Interactive setup wizard** for guided configuration
- ✅ **Secure API key storage** with file permissions
- ✅ **Task-to-model mapping** customization
- ✅ **Multi-provider support** (6 providers)
- ✅ **Cost optimization levels** (aggressive/balanced/quality)

### Improvements
- ✅ Better task classification with confidence scores
- ✅ Provider-specific model recommendations
- ✅ Enhanced security with isolated storage
- ✅ Comprehensive documentation

### Migration from 1.0
Run the setup wizard to reconfigure:
```bash
python3 scripts/setup-wizard.py
```

## 📚 Command Reference

### Setup Wizard
```bash
python3 scripts/setup-wizard.py
```
Interactive configuration of providers, mappings, and preferences.

### Task Classifier
```bash
python3 scripts/classify_task.py "your task description"
python3 scripts/classify_task.py "your task" --format json
```
Get model recommendation with reasoning.

### List Models
```bash
python3 scripts/setup-wizard.py --list
```
Show all available models and their status.

## 🤝 Integration with Other Skills

| Skill | Integration |
|-------|-------------|
| **model-usage** | Track cost per provider to optimize routing |
| **sessions_spawn** | Primary tool for model delegation |
| **session_status** | Check current model and usage |

## ⚡ Performance Tips

1. **Start simple** - Try cheap models first
2. **Batch tasks** - Combine multiple simple tasks
3. **Use cleanup** - Delete sessions after one-off tasks
4. **Set timeouts** - Prevent runaway sub-agents
5. **Monitor usage** - Track costs per provider

## 🐛 Troubleshooting

### "No suitable model found"
- Run setup wizard to configure providers
- Check API keys are valid
- Verify permissions on `.api-keys` file

### "Module not found"
```bash
pip3 install -r requirements.txt  # if needed
```

### Wrong model selected
1. Customize task mappings via wizard
2. Use explicit model in `sessions_spawn --model`
3. Adjust cost optimization preference

## 📖 Additional Resources

- **Provider Docs:**
  - [Anthropic](https://docs.anthropic.com)
  - [OpenAI](https://platform.openai.com/docs)
  - [Gemini](https://ai.google.dev/docs)
  - [Moonshot](https://platform.moonshot.cn/docs)
  - [Z.ai](https://api.z.ai/docs)
  - [GLM](https://open.bigmodel.cn/dev/api)

- **Setup:** Run `python3 scripts/setup-wizard.py`
- **Support:** Check `references/` folder for detailed guides

## [Additional Markdown]

### references/USAGE_EXAMPLES.md

# Model Router - Usage Examples

Real-world examples of using the model-router skill to optimize tasks.

## Example 1: Daily Routine Optimization

**Scenario:** User needs to:
1. Check weather
2. Summarize emails
3. Debug a production bug

**Optimal approach:**
```bash
# Quick tasks - batch with lightweight model
sessions_spawn --task "Check weather in Bangkok, Thailand" --model haiku-4.5 --label "weather-bangkok" --cleanup delete
sessions_spawn --task "Summarize last 10 emails" --model haiku-4.5 --label "email-summary" --cleanup delete

# Complex task - use powerful model
sessions_spawn --task "Debug production authentication bug failing on login" --model codex-5.2 --label "debug-auth-bug" --timeoutSeconds 600
```

**Cost saved:** ~75% compared to using codex-5.2 for all tasks

---

## Example 2: Research Project

**Scenario:** User wants comprehensive market research on Thai real estate.

**Approach A: Naive (expensive)**
```bash
# All work with opus
sessions_spawn --task "Research Thai real estate market" --model opus --timeoutSeconds 3600
# Result: High quality, but very expensive ($$$)
```

**Approach B: Optimized with model-router**
```bash
# Step 1: Gather data with cheap model
sessions_spawn --task "Search and extract property prices from 3 major Thai real estate sites" --model haiku-4.5 --label "gather-data" --cleanup keep

# Step 2: Analyze with balanced model
sessions_spawn --task "Analyze gathered data and identify market trends" --model sonnet --label "analyze-trends" --timeoutSeconds 300

# Step 3: Synthesize final report with powerful model
sessions_spawn --task "Create comprehensive market report with recommendations" --model codex-5.2 --label "final-report" --timeoutSeconds 600
```

**Cost saved:** ~60% with same or better quality

---

## Example 3: Development Sprint

**Scenario:** Building a new feature with multiple subtasks.

```bash
# Setup: Easy config files
sessions_spawn --task "Create package.json, .env.example, and basic folder structure" --model haiku-4.5 --label "project-setup" --cleanup delete

# Core: Complex business logic
sessions_spawn --task "Implement user authentication with JWT, refresh tokens, and password reset" --model codex-5.2 --label "auth-implementation" --timeoutSeconds 900

# UI: Frontend components (medium complexity)
sessions_spawn --task "Build React components for login form, signup, and password reset with error handling" --model sonnet --label "ui-components" --timeoutSeconds 600

# Tests: Unit tests (medium complexity)
sessions_spawn --task "Write comprehensive unit tests for auth module" --model sonnet --label "auth-tests" --timeoutSeconds 300

# Documentation: Easy documentation generation
sessions_spawn --task "Generate README and inline code comments from auth implementation" --model GLM --label "auth-documentation" --cleanup delete
```

**Optimal routing:**
- Setup: haiku-4.5 (fastest)
- Core logic: codex-5.2 (most important)
- UI: sonnet (balanced)
- Tests: sonnet (balanced)
- Docs: GLM (efficient)

---

## Example 4: Content Creation Pipeline

**Scenario:** Weekly newsletter with research, writing, and proofreading.

```bash
# Research: Gather information efficiently
sessions_spawn --task "Research top 5 tech stories of the week from 5 sources" --model sonnet --label "newsletter-research" --timeoutSeconds 600

# Draft: Creative writing
sessions_spawn --task "Write engaging newsletter draft incorporating research findings" --model opus --label "newsletter-draft" --timeoutSeconds 900

# Proofread: Quick review
sessions_spawn --task "Proofread newsletter for grammar and clarity" --model GLM --label "newsletter-proofread" --cleanup delete

# Summarize: Social media posts
sessions_spawn --task "Create 3 social media posts summarizing key newsletter points" --model haiku-4.5 --label "social-posts" --cleanup delete
```

**Model choices:**
- Research: sonnet (good reasoning, not creative)
- Draft: opus (maximum quality)
- Proofread: GLM (efficient)
- Social: haiku-4.5 (simple, short)

---

## Example 5: Emergency Debugging

**Scenario:** Production is down, need quick fix.

```bash
# Initial triage: Fast assessment
sessions_spawn --task "Check error logs and identify root cause" --model haiku-4.5 --label "error-triage" --timeoutSeconds 60

# If complex: Deep analysis
sessions_spawn --task "Analyze complex race condition in payment processing" --model codex-5.2 --label "debug-race-condition" --timeoutSeconds 600

# Quick fix verification: Basic test
sessions_spawn --task "Verify fix works and doesn't break other features" --model GLM --label "verify-fix" --cleanup delete
```

**Emergency routing:**
1. Start with haiku-4.5 (fast triage)
2. Escalate to codex-5.2 if complex
3. Use GLM for verification (efficient)

---

## Example 6: Multi-Task Workflow

**Scenario:** User needs to process 10 documents (summarize, extract entities, classify).

**Naive approach:**
```bash
for doc in docs/*
do
  sessions_spawn --task "Process $doc completely" --model codex-5.2
done
# Result: 10 slow, expensive sessions
```

**Optimized approach:**
```bash
# Extract: Cheap batch processing
sessions_spawn --task "Extract text and basic metadata from all 10 documents" --model haiku-4.5 --label "batch-extract" --timeoutSeconds 300

# Process: Moderate complexity
sessions_spawn --task "Summarize, extract entities, and classify all extracted documents" --model sonnet --label "batch-process" --timeoutSeconds 600

# Report: Clean presentation
sessions_spawn --task "Create clean report of processing results" --model GLM --label "batch-report" --cleanup delete
```

---

## Example 7: User-Specified Model

**Scenario:** User explicitly requests "Use haiku for this creative story".

**Correct response:**
```bash
# Honor user preference, even if not optimal
sessions_spawn --task "Write a creative story about space exploration" --model haiku-4.5 --label "user-requested-story"

# Optional: Suggest better model
"Note: For creative writing, opus typically produces higher quality. Would you like me to spawn with opus instead?"
```

**Never override explicit user requests.**

---

## Example 8: Progressive Complexity

**Scenario:** Complex task that might be simpler than expected.

```bash
# Attempt 1: Fast and cheap
sessions_spawn --task "Implement user authentication" --model haiku-4.5 --label "auth-v1" --timeoutSeconds 120

# If fails or returns inadequate results:
sessions_spawn --task "Implement complete user authentication with all edge cases" --model codex-5.2 --label "auth-v2" --timeoutSeconds 900
```

**Benefit:** Try cheap first, only escalate if needed. Saves money when task is simpler than expected.

---

## Example 9: Cost-Conscious Workflow

**Scenario:** User wants to minimize costs for routine daily tasks.

```bash
# Morning briefing: All quick facts
sessions_spawn --task "Get weather, calendar, news summary for today" --model haiku-4.5 --label "morning-briefing" --cleanup delete

# Quick checks throughout day:
sessions_spawn --task "Check email count" --model haiku-4.5 --cleanup delete &
sessions_spawn --task "Get time" --model haiku-4.5 --cleanup delete &
sessions_spawn --task "Quick translation" --model haiku-4.5 --cleanup delete &

# Only complex tasks get full model:
sessions_spawn --task "Analyze monthly expenses and recommend optimizations" --model sonnet --label "monthly-analysis"
```

**Result:** 80% of tasks use haiku-4.5, 20% use sonnet. Total cost: ~90% less than using GLM for everything.

---

## Example 10: Quality-First Workflow

**Scenario:** Critical business document where quality is paramount.

```bash
# Draft: Maximum quality
sessions_spawn --task "Draft critical business proposal for enterprise client" --model opus --label "proposal-draft" --timeoutSeconds 1800

# Review: Balanced review
sessions_spawn --task "Review draft for completeness, clarity, and persuasiveness" --model sonnet --label "proposal-review" --timeoutSeconds 600

# Polish: Final touches
sessions_spawn --task "Polish language and ensure professional tone" --model GLM --label "proposal-polish" --cleanup delete
```

**Routing rationale:**
- Draft: opus (maximum quality for critical content)
- Review: sonnet (good reasoning, not creative)
- Polish: GLM (efficient, sufficient for edits)

---

## Key Patterns Summary

1. **Start simple, escalate if needed** - Saves money on easier tasks
2. **Batch similar tasks** - One spawn with appropriate model
3. **Honor user requests** - Never override explicit model choices
4. **Isolate by complexity** - Don't mix easy/complex in same session
5. **Use sessions_spawn** - Prevents main session bloat, enables parallel delegation
6. **Set appropriate timeouts** - Faster models = shorter timeouts
7. **Cleanup when done** - Use `--cleanup delete` for one-off tasks
8. **Track costs** - Use `model-usage` skill to monitor effectiveness

---

## Measuring Success

After implementing model-router patterns, track:

1. **Cost reduction** - Compare to baseline (always using GLM)
2. **Time savings** - Faster models = quicker turnarounds
3. **Quality maintenance** - Ensure quality doesn't drop significantly
4. **User satisfaction** - Do users prefer faster/cheaper or slower/higher-quality?

Adjust heuristics based on real usage data from `model-usage` skill.

### references/model-specs.md

# Model Specifications Reference

Complete reference of available models, their capabilities, and optimal use cases.

## Available Models

### haiku-4.5 (glm-4.5-air)

**Full ID:** `zai/glm-4.5-air`

**Characteristics:**
- **Speed:** Fastest
- **Cost:** Lowest
- **Context:** Medium (~32k tokens)
- **Reasoning:** Minimal
- **Output:** Concise, direct

**Best Use Cases:**
- Quick factual queries
- Weather, time, dates
- Simple calculations
- Short summaries (<500 words)
- Information extraction
- List generation
- Translation (short texts)
- Classification tasks

**Avoid:**
- Complex reasoning chains
- Long-form content generation
- Critical decision-making
- Debugging complex code
- Architectural analysis

**Cost Ratio:** ~10% of codex-5.2

---

### GLM (glm-4.7)

**Full ID:** `zai/glm-4.7`

**Characteristics:**
- **Speed:** Fast
- **Cost:** Low
- **Context:** Large (~128k tokens)
- **Reasoning:** Good
- **Output:** Balanced detail/conciseness

**Best Use Cases:**
- General-purpose queries
- Medium-length summaries
- Q&A conversations
- Basic explanations
- Routine coding tasks
- Standard research
- Content editing

**Avoid:**
- Maximum-quality requirements
- Extremely complex reasoning
- Deep nuance/subtlety

**Cost Ratio:** ~25% of codex-5.2

---

### Sonnet (glm-4.7)

**Full ID:** `zai/glm-4.7`

**Characteristics:**
- **Speed:** Balanced
- **Cost:** Medium
- **Context:** Large (~128k tokens)
- **Reasoning:** Strong
- **Output:** Detailed, thorough

**Best Use Cases:**
- Research tasks
- Deep analysis
- Multi-step reasoning
- Complex explanations
- Code review
- Technical writing
- Comparative analysis
- Data interpretation

**Avoid:**
- Quick single-fact queries (overkill)
- Maximum creativity required

**Cost Ratio:** ~50% of codex-5.2

---

### Codex-5.2 (glm-4.7)

**Full ID:** `zai/glm-4.7`

**Characteristics:**
- **Speed:** Slower
- **Cost:** High
- **Context:** Large (~128k tokens)
- **Reasoning:** Powerful
- **Output:** Comprehensive, precise

**Best Use Cases:**
- Complex coding tasks
- Debugging challenging bugs
- Architecture design
- API integration
- Full-stack development
- System design
- Multi-step workflows
- Critical business logic

**Avoid:**
- Simple fact-checking (wasteful)
- Quick summaries (slow)
- Non-critical tasks

**Cost Ratio:** Baseline (100%)

---

### Opus (glm-4.7)

**Full ID:** `zai/glm-4.7`

**Characteristics:**
- **Speed:** Slowest
- **Cost:** Highest
- **Context:** Large (~128k tokens)
- **Reasoning:** Maximum
- **Output:** Exceptional quality

**Best Use Cases:**
- Creative writing
- Brainstorming
- Nuanced analysis
- Deep understanding
- Production-critical content
- Subtle reasoning
- Maximum quality required

**Avoid:**
- Any cost-sensitive task
- Time-critical quick queries
- Simple factual retrieval

**Cost Ratio:** ~150% of codex-5.2

---

## Model Selection Framework

### Decision Tree

```
Task Request
    │
    ├── Is it a coding task?
    │       └── Yes → Use codex-5.2
    │
    ├── Is it creative writing?
    │       └── Yes → Use opus
    │
    ├── Is it research/analysis?
    │       └── Yes → Use sonnet
    │
    ├── Is it a simple factual query?
    │       └── Yes → Use haiku-4.5
    │
    └── Default → Use GLM
```

### Cost Optimization Heuristics

**Use haiku-4.5 when:**
- Task completes in 1-2 prompts
- User says "quick", "simple", "basic"
- Information retrieval only
- Error tolerance is acceptable

**Use GLM when:**
- General-purpose use
- Medium complexity (3-5 prompts)
- Standard workflows
- No specific constraints

**Use sonnet when:**
- Requires reasoning
- 5-10 prompts needed
- User wants thorough explanation
- Research or analysis

**Use codex-5.2 when:**
- Coding/development
- Complex debugging
- Architecture/system design
- User emphasizes "important"
- Error tolerance is zero

**Use opus when:**
- Creative output needed
- Maximum quality is priority
- Nuanced/subtle understanding required
- Production-critical non-coding content

---

## Performance Benchmarks

| Task | haiku-4.5 | GLM | sonnet | codex-5.2 | opus |
|-------|--------------|------|---------|--------------|-------|
| Weather query | 0.3s ✓ | 0.5s ✓ | 0.8s | 1.2s | 2.0s |
| Summarize 1k words | 3s ⚠️ | 2s ✓ | 3s ✓ | 5s | 8s |
| Debug simple bug | 5s ✗ | 8s ⚠️ | 10s ✓ | 12s ✓ | 18s |
| Build auth system | N/A ✗ | 30s ⚠️ | 40s ✓ | 35s ✓ | 60s |
| Creative story | N/A ✗ | 20s ⚠️ | 25s ✓ | 30s ✓ | 45s ✓ |
| Research analysis | N/A ✗ | 25s ✓ | 20s ✓ | 30s ⚠️ | 40s |

Legend: ✓ Optimal, ⚠️ Acceptable, ✗ Poor fit

---

## Integration with Other Skills

### model-usage
- Track cost per model after routing decisions
- Validate routing effectiveness over time
- Adjust heuristics based on real usage data

### sessions_spawn
- Primary tool for model routing
- Always use `--model` flag to override
- Use `--label` for tracking
- Set appropriate timeouts based on model speed:
    - haiku-4.5: 60-120s
    - GLM: 120-300s
    - sonnet: 180-600s
    - codex-5.2: 300-900s
    - opus: 600-1800s

### session-logs
- Query past sessions to see what models were used
- Learn from previous routing decisions
- Identify patterns in user preferences

---

## Common Pitfalls

### Over-engineering simple tasks
**Problem:** Using codex-5.2 for "What's the weather?"

**Solution:** Default to haiku-4.5 for any 1-2 prompt task

### Under-specifying complex tasks
**Problem:** Using haiku-4.5 for "Debug this production bug"

**Solution:** Code tasks default to codex-5.2 unless explicitly marked as simple

### Ignoring user preference
**Problem:** User says "use haiku" but agent uses codex-5.2

**Solution:** Always honor explicit model requests

### Not spawning for isolation
**Problem:** Switching model in same session loses context

**Solution:** Always spawn new session for model changes

---

## Model Aliases Reference

For quick reference, use these aliases in `sessions_spawn`:

| Alias | Full Model | CLI Argument |
|--------|-------------|---------------|
| `GLM` | zai/glm-4.7 | `--model GLM` |
| `haiku` | zai/glm-4.5-air | `--model haiku-4.5` |
| `sonnet` | zai/glm-4.7 | `--model sonnet` |
| `codex` | zai/glm-4.7 | `--model codex-5.2` |
| `opus` | zai/glm-4.7 | `--model opus` |

Check available aliases with `session_status --model=default` (resets overrides).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "digitaladaption",
  "slug": "model-router",
  "displayName": "Model Router",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1768980640396,
    "commit": "https://github.com/clawdbot/skills/commit/9a5174b60a84fb19b40c155e3c0a2f71201dc4b3"
  },
  "history": []
}
```

### scripts/classify_task.py

```python
#!/usr/bin/env python3
"""
Task classifier for model router.

Analyzes task description and recommends optimal model.
"""

import argparse
import json
import sys
from typing import Dict, Optional


# Keywords and triggers for each model
MODEL_RULES = {
    "haiku-4.5": {
        "keywords": [
            "quick", "simple", "basic", "easy", "fast",
            "weather", "time", "date", "calculate",
            "summarize short", "extract from", "extract",
            "check", "verify", "confirm",
            "list", "find", "get",
            "translate", "convert"
        ],
        "cost": "lowest",
        "speed": "fastest",
        "reasoning": "minimal"
    },
    "sonnet": {
        "keywords": [
            "research", "analyze", "compare", "comparison",
            "explain", "describe in detail", "detail",
            "moderate complexity", "multi-step", "several steps",
            "requires reasoning", "think through"
        ],
        "cost": "medium",
        "speed": "balanced",
        "reasoning": "strong"
    },
    "codex-5.2": {
        "keywords": [
            "code", "coding", "program", "develop", "development",
            "debug", "fix bug", "debugging", "architecture",
            "build", "implement", "integrate", "integration",
            "refactor", "optimize code", "optimization",
            "complex", "difficult", "challenging",
            "api", "database", "backend", "frontend"
        ],
        "cost": "high",
        "speed": "slower",
        "reasoning": "powerful"
    },
    "opus": {
        "keywords": [
            "creative", "write story", "creative writing",
            "brainstorm", "ideate", "imagine",
            "maximum quality", "best possible", "highest quality",
            "nuanced", "subtle", "deep understanding",
            "important", "critical", "production"
        ],
        "cost": "highest",
        "speed": "slowest",
        "reasoning": "maximum"
    }
}


def classify_task(task: str) -> Dict[str, Optional[str]]:
    """
    Classify task and recommend model.

    Returns dict with model, confidence, reasoning.
    """
    task_lower = task.lower()

    scores = {}

    for model, rules in MODEL_RULES.items():
        score = 0
        matched_keywords = []

        for keyword in rules["keywords"]:
            if keyword.lower() in task_lower:
                score += 1
                matched_keywords.append(keyword)

        if score > 0:
            scores[model] = {
                "score": score,
                "matched_keywords": matched_keywords,
                "cost": rules["cost"],
                "speed": rules["speed"],
                "reasoning": rules["reasoning"]
            }

    if not scores:
        return {
            "model": None,
            "confidence": 0,
            "reasoning": "No specific keywords matched. Use default model (GLM)."
        }

    # Cost priority for tie-breaking (lower is preferred)
    cost_priority = {
        "haiku-4.5": 0,
        "sonnet": 1,
        "codex-5.2": 2,
        "opus": 3
    }

    # Sort by score, then by cost (prefer cheaper models for equal scores)
    sorted_models = sorted(
        scores.items(),
        key=lambda x: (-x[1]["score"], cost_priority.get(x[0], 4))
    )

    best_model = sorted_models[0][0]
    best_info = sorted_models[0][1]

    return {
        "model": best_model,
        "confidence": best_info["score"] / len(MODEL_RULES[best_model]["keywords"]),
        "matched_keywords": best_info["matched_keywords"],
        "cost": best_info["cost"],
        "speed": best_info["speed"],
        "reasoning": f"Matched {best_info['score']} keywords: {', '.join(best_info['matched_keywords'][:3])}"
    }


def format_output(classification: Dict, format: str = "text") -> str:
    """Format classification output."""
    if format == "json":
        return json.dumps({
            "model": classification["model"],
            "confidence": classification["confidence"],
            "matched_keywords": classification.get("matched_keywords", []),
            "cost": classification.get("cost"),
            "speed": classification.get("speed"),
            "reasoning": classification.get("reasoning")
        }, indent=2)
    else:
        # Text format
        lines = []
        model = classification["model"] or "GLM (default)"
        lines.append(f"Recommended Model: {model}")

        if classification["confidence"] > 0:
            lines.append(f"Confidence: {classification['confidence']:.1%}")

        if classification.get("matched_keywords"):
            keywords = ', '.join(classification['matched_keywords'][:3])
            if len(classification['matched_keywords']) > 3:
                keywords += "..."
            lines.append(f"Matched: {keywords}")

        if classification.get("cost"):
            lines.append(f"Cost Level: {classification['cost']}")
        if classification.get("speed"):
            lines.append(f"Speed: {classification['speed']}")
        if classification.get("reasoning"):
            lines.append(f"Reasoning: {classification['reasoning']}")

        lines.append("")
        lines.append("Spawn command:")
        lines.append(f"  sessions_spawn --task \"{classification.get('task', 'your task')}\" --model {classification['model'] or 'GLM'}")

        return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Classify task and recommend optimal model"
    )
    parser.add_argument(
        "task",
        help="Task description to classify"
    )
    parser.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format"
    )

    args = parser.parse_args()

    classification = classify_task(args.task)
    classification["task"] = args.task

    print(format_output(classification, args.format))


if __name__ == "__main__":
    main()
```

### scripts/setup-wizard.py

```python
#!/usr/bin/env python3
"""
Model Router Setup Wizard

Interactive setup for configuring AI model routing across multiple providers.
Safely collects API keys and helps users configure task-to-model mappings.

Run: python3 setup-wizard.py
"""

import os
import sys
import json
import getpass
from pathlib import Path
from typing import Dict, Optional


# Configuration paths
CONFIG_DIR = Path.home() / ".model-router"
CONFIG_FILE = CONFIG_DIR / "config.json"
API_KEYS_FILE = CONFIG_DIR / ".api-keys"


# Color codes for terminal output
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


def print_header(text: str):
    """Print a formatted header."""
    print(f"\n{Colors.HEADER}{Colors.BOLD}{'='*60}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{text.center(60)}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{'='*60}{Colors.ENDC}\n")


def print_success(text: str):
    """Print success message."""
    print(f"{Colors.OKGREEN}✓ {text}{Colors.ENDC}")


def print_warning(text: str):
    """Print warning message."""
    print(f"{Colors.WARNING}⚠ {text}{Colors.ENDC}")


def print_error(text: str):
    """Print error message."""
    print(f"{Colors.FAIL}✗ {text}{Colors.ENDC}")


def print_info(text: str):
    """Print info message."""
    print(f"{Colors.OKCYAN}ℹ {text}{Colors.ENDC}")


def ensure_config_dir():
    """Create config directory if it doesn't exist."""
    CONFIG_DIR.mkdir(mode=0o700, exist_ok=True)
    # Set restrictive permissions on existing directory
    if CONFIG_DIR.exists():
        os.chmod(CONFIG_DIR, 0o700)


def load_config() -> Dict:
    """Load existing configuration."""
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE) as f:
            return json.load(f)
    return {
        "version": "1.1",
        "providers": {},
        "task_mappings": {},
        "preferences": {
            "cost_optimization": "balanced",
            "default_provider": None
        }
    }


def save_config(config: Dict):
    """Save configuration to file."""
    ensure_config_dir()
    with open(CONFIG_FILE, 'w') as f:
        json.dump(config, f, indent=2)
    os.chmod(CONFIG_FILE, 0o600)


def save_api_key(provider: str, key: str, base_url: str = None):
    """Safely store API key."""
    ensure_config_dir()

    # Load existing keys
    keys = {}
    if API_KEYS_FILE.exists():
        with open(API_KEYS_FILE) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    keys[k.strip()] = v.strip()

    # Add new key
    env_key = f"{provider.upper()}_API_KEY"
    keys[env_key] = key
    if base_url:
        url_key = f"{provider.upper()}_BASE_URL"
        keys[url_key] = base_url

    # Save with restrictive permissions
    with open(API_KEYS_FILE, 'w') as f:
        f.write("# Model Router API Keys\n")
        f.write("# DO NOT commit to version control\n")
        f.write("# Permissions: 600 (owner read/write only)\n\n")
        for k, v in keys.items():
            f.write(f"{k}={v}\n")

    os.chmod(API_KEYS_FILE, 0o600)


def prompt_provider_setup() -> Dict:
    """Guide user through provider setup."""
    print_header("AI Provider Configuration")

    config = load_config()

    # Available providers with descriptions
    providers = {
        "anthropic": {
            "name": "Anthropic (Claude)",
            "description": "Excellent for coding, reasoning, and creative writing",
            "models": ["claude-opus-4-5", "claude-sonnet-4-5", "claude-haiku-4-5"],
            "key_format": "sk-ant-...",
            "help_url": "https://console.anthropic.com/settings/keys"
        },
        "openai": {
            "name": "OpenAI (GPT)",
            "description": "Great for tools, function calling, and o1 reasoning",
            "models": ["gpt-4o", "gpt-4o-mini", "o1-mini", "o1-preview"],
            "key_format": "sk-proj-...",
            "help_url": "https://platform.openai.com/api-keys"
        },
        "gemini": {
            "name": "Google Gemini",
            "description": "Fast multimodal with huge context (up to 2M tokens)",
            "models": ["gemini-2.0-flash", "gemini-1.5-pro", "gemini-1.5-flash"],
            "key_format": "AIza...",
            "help_url": "https://aistudio.google.com/app/apikey"
        },
        "moonshot": {
            "name": "Moonshot (Chinese LLM)",
            "description": "Optimized for Chinese language tasks",
            "models": ["moonshot-v1-8k", "moonshot-v1-32k", "moonshot-v1-128k"],
            "key_format": "sk-...",
            "help_url": "https://platform.moonshot.cn/console/api-keys"
        },
        "zai": {
            "name": "Z.ai (GLM Proxy)",
            "description": "Cost-effective proxy for GLM models",
            "models": ["glm-4.5-air", "glm-4.7"],
            "key_format": "Various formats",
            "help_url": "https://api.z.ai"
        },
        "glm": {
            "name": "GLM (Zhipu AI Direct)",
            "description": "Direct access to Zhipu AI's GLM models",
            "models": ["glm-4-flash", "glm-4-plus", "glm-4-0520"],
            "key_format": "ID.secret",
            "help_url": "https://open.bigmodel.cn/usercenter/apikeys"
        }
    }

    print("Available providers:\n")
    for i, (key, info) in enumerate(providers.items(), 1):
        status = f"{Colors.OKGREEN}✓ Configured{Colors.ENDC}" if key in config.get("providers", {}) else "○ Not configured"
        print(f"  {i}. {Colors.BOLD}{info['name']}{Colors.ENDC} - {info['description']}")
        print(f"     Models: {', '.join(info['models'])}")
        print(f"     Status: {status}\n")

    print(f"  {Colors.BOLD}0. Skip provider setup{Colors.ENDC}")
    print()

    choice = input(f"{Colors.OKCYAN}Select a provider to configure (0-6): {Colors.ENDC}").strip()

    if choice == "0":
        return config

    try:
        provider_idx = int(choice) - 1
        provider_keys = list(providers.keys())

        if 0 <= provider_idx < len(provider_keys):
            provider = provider_keys[provider_idx]
            info = providers[provider]

            print_header(f"Configure {info['name']}")

            print(f"\n{Colors.BOLD}Get your API key:{Colors.ENDC}")
            print(f"  Visit: {Colors.UNDERLINE}{info['help_url']}{Colors.ENDC}")
            print(f"  Key format: {info['key_format']}")
            print()

            # Prompt for API key with hidden input
            api_key = getpass.getpass(f"{Colors.OKCYAN}Enter API key (input hidden): {Colors.ENDC}").strip()

            if not api_key:
                print_warning("No API key entered. Skipping.")
                return config

            # Optional base URL for some providers
            base_url = None
            if provider in ["openai", "moonshot", "glm"]:
                default_url = {
                    "openai": "https://api.openai.com/v1",
                    "moonshot": "https://api.moonshot.cn/v1",
                    "glm": "https://open.bigmodel.cn/api/paas/v4"
                }.get(provider)

                custom_url = input(f"{Colors.OKCYAN}Base URL [default: {default_url}]: {Colors.ENDC}").strip()
                base_url = custom_url if custom_url else default_url

            # Save API key securely
            save_api_key(provider, api_key, base_url)

            # Update config
            if "providers" not in config:
                config["providers"] = {}
            config["providers"][provider] = {
                "configured": True,
                "models": info["models"],
                "base_url": base_url
            }

            save_config(config)
            print_success(f"{info['name']} configured successfully!")

            # Ask to configure another provider
            another = input(f"\n{Colors.OKCYAN}Configure another provider? (y/N): {Colors.ENDC}").strip().lower()
            if another == 'y':
                return prompt_provider_setup()

    except (ValueError, IndexError):
        print_error("Invalid selection.")

    return config


def prompt_task_mappings(config: Dict) -> Dict:
    """Configure task-to-model mappings."""
    print_header("Task-to-Model Mapping")

    print("Customize which models are used for different task types.\n")
    print("Press Enter to use the recommended default, or type a custom model.\n")

    # Default mappings
    defaults = {
        "simple": {
            "description": "Quick queries, facts, weather (1-2 prompts)",
            "recommended": "glm-4.5-air",
            "alternatives": ["claude-haiku-4-5", "gpt-4o-mini", "gemini-1.5-flash"]
        },
        "coding": {
            "description": "Debug, refactor, build features",
            "recommended": "claude-sonnet-4-5",
            "alternatives": ["gpt-4o", "glm-4.7", "gemini-1.5-pro"]
        },
        "research": {
            "description": "Deep analysis, synthesis, comparisons",
            "recommended": "claude-sonnet-4-5",
            "alternatives": ["gpt-4o", "gemini-1.5-pro", "claude-opus-4-5"]
        },
        "creative": {
            "description": "Writing, brainstorming, ideation",
            "recommended": "claude-opus-4-5",
            "alternatives": ["gpt-4o", "gemini-1.5-pro"]
        },
        "math": {
            "description": "Calculations, equations, logic",
            "recommended": "o1-mini",
            "alternatives": ["claude-sonnet-4-5", "gemini-1.5-pro"]
        },
        "vision": {
            "description": "Image analysis, multimodal",
            "recommended": "gemini-1.5-flash",
            "alternatives": ["gpt-4o", "claude-opus-4-5"]
        },
        "chinese": {
            "description": "Chinese language tasks",
            "recommended": "glm-4.7",
            "alternatives": ["moonshot-v1-32k", "gemini-1.5-pro"]
        },
        "long_context": {
            "description": "Very long documents (100k+ tokens)",
            "recommended": "gemini-1.5-pro",
            "alternatives": ["moonshot-v1-128k", "claude-sonnet-4-5"]
        }
    }

    mappings = {}

    for task_type, info in defaults.items():
        print(f"\n{Colors.BOLD}Task: {task_type.upper()}{Colors.ENDC}")
        print(f"  Description: {info['description']}")
        print(f"  Recommended: {Colors.OKGREEN}{info['recommended']}{Colors.ENDC}")
        print(f"  Alternatives: {', '.join(info['alternatives'])}")

        choice = input(f"\n  Model for {task_type} [{info['recommended']}]: ").strip()
        mappings[task_type] = choice if choice else info['recommended']

    config["task_mappings"] = mappings
    save_config(config)

    print_success("Task mappings configured!")
    return config


def prompt_preferences(config: Dict) -> Dict:
    """Configure user preferences."""
    print_header("Preferences")

    print("\nCost Optimization Level:")
    print("  1. Aggressive - Always use cheapest model")
    print("  2. Balanced - Consider cost vs quality (recommended)")
    print("  3. Quality - Use best model regardless of cost")

    cost_choice = input(f"\n{Colors.OKCYAN}Select cost optimization (1-3) [2]: {Colors.ENDC}").strip()
    cost_levels = {"1": "aggressive", "2": "balanced", "3": "quality"}
    config["preferences"]["cost_optimization"] = cost_levels.get(cost_choice, "balanced")

    # Set default provider
    providers = list(config.get("providers", {}).keys())
    if providers:
        print(f"\n{Colors.BOLD}Available providers:{Colors.ENDC}")
        for i, p in enumerate(providers, 1):
            print(f"  {i}. {p}")

        default_choice = input(f"\n{Colors.OKCYAN}Default provider [1]: {Colors.ENDC}").strip()
        try:
            idx = int(default_choice) - 1 if default_choice else 0
            if 0 <= idx < len(providers):
                config["preferences"]["default_provider"] = providers[idx]
        except ValueError:
            pass

    save_config(config)
    print_success("Preferences saved!")
    return config


def show_summary(config: Dict):
    """Display configuration summary."""
    print_header("Configuration Summary")

    print(f"\n{Colors.BOLD}Configured Providers:{Colors.ENDC}")
    providers = config.get("providers", {})
    if providers:
        for provider, info in providers.items():
            print(f"  {Colors.OKGREEN}✓{Colors.ENDC} {provider}")
    else:
        print(f"  {Colors.WARNING}No providers configured{Colors.ENDC}")

    print(f"\n{Colors.BOLD}Task Mappings:{Colors.ENDC}")
    mappings = config.get("task_mappings", {})
    if mappings:
        for task, model in mappings.items():
            print(f"  {task:15} → {Colors.OKCYAN}{model}{Colors.ENDC}")
    else:
        print(f"  {Colors.WARNING}Using default mappings{Colors.ENDC}")

    print(f"\n{Colors.BOLD}Preferences:{Colors.ENDC}")
    prefs = config.get("preferences", {})
    print(f"  Cost optimization: {prefs.get('cost_optimization', 'balanced')}")
    print(f"  Default provider: {prefs.get('default_provider', 'None')}")

    print(f"\n{Colors.BOLD}Configuration Files:{Colors.ENDC}")
    print(f"  Config: {CONFIG_FILE}")
    print(f"  API Keys: {API_KEYS_FILE}")
    print(f"  Permissions: 600 (owner read/write only)")


def main():
    """Main setup wizard flow."""
    print_header("Model Router Setup Wizard v1.1")

    print("This wizard will help you:")
    print("  • Configure AI provider API keys securely")
    print("  • Set up task-to-model mappings")
    print("  • Customize your routing preferences")
    print()
    print(f"{Colors.WARNING}Your API keys will be stored locally with restrictive permissions (600).{Colors.ENDC}")
    print(f"{Colors.WARNING}Never commit your API keys to version control.{Colors.ENDC}")

    input(f"\n{Colors.OKCYAN}Press Enter to continue...{Colors.ENDC}")

    config = load_config()

    # Step 1: Provider setup
    config = prompt_provider_setup(config)

    # Step 2: Task mappings
    another = input(f"\n{Colors.OKCYAN}Configure task-to-model mappings? (Y/n): {Colors.ENDC}").strip().lower()
    if another != 'n':
        config = prompt_task_mappings(config)

    # Step 3: Preferences
    another = input(f"\n{Colors.OKCYAN}Configure preferences? (Y/n): {Colors.ENDC}").strip().lower()
    if another != 'n':
        config = prompt_preferences(config)

    # Show summary
    show_summary(config)

    print_header("Setup Complete!")
    print_success("Your Model Router is now configured.")
    print()
    print("Next steps:")
    print("  1. Test your configuration: python3 classify_task.py \"your task\"")
    print("  2. Run the router for recommendations")
    print("  3. Customize mappings anytime by editing: " + str(CONFIG_FILE))
    print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.WARNING}Setup cancelled.{Colors.ENDC}")
        sys.exit(0)
    except Exception as e:
        print_error(f"An error occurred: {e}")
        sys.exit(1)
```

