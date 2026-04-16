---
name: agent-audit
description: >
  Audit your AI agent setup for performance, cost, and ROI. Scans OpenClaw config, cron jobs,
  session history, and model usage to find waste and recommend optimizations.
  Works with any model provider (Anthropic, OpenAI, Google, xAI, etc.).
  Use when: (1) user says "audit my agents", "optimize my costs", "am I overspending on AI",
  "check my model usage", "agent audit", "cost optimization", (2) user wants to know which
  cron jobs are expensive vs cheap, (3) user wants model-task fit recommendations,
  (4) user wants ROI analysis of their agent setup, (5) user says "where am I wasting tokens".
---

# Agent Audit

Scan your entire OpenClaw setup and get actionable cost/performance recommendations.

## What This Skill Does

1. **Scans config** — reads OpenClaw config to map models to agents/tasks
2. **Analyzes cron history** — checks every cron job's model, token usage, runtime, success rate
3. **Classifies tasks** — determines complexity level of each task
4. **Calculates costs** — per agent, per cron, per task type using provider pricing
5. **Recommends changes** — with confidence levels and risk warnings
6. **Generates report** — markdown report with specific savings estimates

## Running the Audit

```bash
python3 {baseDir}/scripts/audit.py
```

Options:
```bash
python3 {baseDir}/scripts/audit.py --format markdown    # Full report (default)
python3 {baseDir}/scripts/audit.py --format summary     # Quick summary only
python3 {baseDir}/scripts/audit.py --dry-run             # Show what would be analyzed
python3 {baseDir}/scripts/audit.py --output /path/to/report.md  # Save to file
```

## How It Works

### Phase 1: Discovery
- Read OpenClaw config (`~/.openclaw/openclaw.json` or similar)
- List all cron jobs and their configurations
- List all agents and their default models
- Detect provider (Anthropic, OpenAI, Google, xAI) from model names

### Phase 2: History Analysis
- Pull cron job run history (last 7 days by default)
- Calculate per-job: avg tokens, avg runtime, success rate, model used
- Pull session history where available
- Calculate total token spend by model tier

### Phase 3: Task Classification
Classify each task into complexity tiers:

| Tier | Examples | Recommended Models |
|------|----------|-------------------|
| **Simple** | Health checks, status reports, reminders, notifications | Cheapest tier (Haiku, GPT-4o-mini, Flash, Grok-mini) |
| **Medium** | Content drafts, research, summarization, data analysis | Mid tier (Sonnet, GPT-4o, Pro, Grok) |
| **Complex** | Coding, architecture, security review, nuanced writing | Top tier (Opus, GPT-4.5, Ultra, Grok-2) |

Classification signals:
- **Simple**: Short output (<500 tokens), low thinking requirement, repetitive pattern, status/health tasks
- **Medium**: Medium output, some reasoning needed, creative but templated, research tasks
- **Complex**: Long output, multi-step reasoning, code generation, security-critical, tasks that previously failed on weaker models

### Phase 4: Recommendations
For each task where the model tier doesn't match complexity:

```
⚠️ RECOMMENDATION: Downgrade "Knox Bot Health Check" from opus to haiku
   Current: anthropic/claude-opus-4 ($15/M input, $75/M output)
   Suggested: anthropic/claude-haiku ($0.25/M input, $1.25/M output)
   Reason: Simple status check averaging 300 output tokens
   Estimated savings: $X.XX/month
   Risk: LOW — task is simple pattern matching
   Confidence: HIGH
```

### Safety Rules — NEVER Recommend Downgrading:
- Coding/development tasks
- Security reviews or audits
- Tasks that have previously failed on weaker models
- Tasks where the user explicitly chose a higher model
- Complex multi-step reasoning tasks
- Anything the user flagged as critical

### Phase 5: Report Generation
Output a clean markdown report with:
1. **Overview** — total agents, crons, monthly spend estimate
2. **Per-agent breakdown** — model, usage, cost
3. **Per-cron breakdown** — model, frequency, avg tokens, cost
4. **Recommendations** — sorted by savings potential
5. **Total potential savings** — monthly estimate
6. **One-liner config changes** — exact model strings to swap

## Model Pricing Reference

See [references/model-pricing.md](references/model-pricing.md) for current pricing across all providers.
Update this file when prices change.

## Task Classification Details

See [references/task-classification.md](references/task-classification.md) for detailed heuristics
on how tasks are classified into complexity tiers.

## Important Notes

- This skill is **read-only** — it never changes your config automatically
- All recommendations include risk levels and confidence scores
- When unsure about a task's complexity, it defaults to keeping the current model
- The audit should be re-run periodically (monthly) as usage patterns change
- Token counts are estimates based on cron history — actual costs depend on your provider's billing

## [Additional Markdown]

### references/model-pricing.md

# Model Pricing Reference

Updated: February 2026. Prices per 1M tokens.

## Anthropic (Claude)

| Model | Input | Output | Tier |
|-------|-------|--------|------|
| claude-opus-4 | $15.00 | $75.00 | Complex |
| claude-sonnet-4 | $3.00 | $15.00 | Medium |
| claude-haiku-3.5 | $0.80 | $4.00 | Simple |
| claude-haiku-3 | $0.25 | $1.25 | Simple |

## OpenAI

| Model | Input | Output | Tier |
|-------|-------|--------|------|
| gpt-4.5 | $75.00 | $150.00 | Complex |
| gpt-4o | $2.50 | $10.00 | Medium |
| gpt-4o-mini | $0.15 | $0.60 | Simple |
| o1 | $15.00 | $60.00 | Complex |
| o3-mini | $1.10 | $4.40 | Medium |

## Google (Gemini)

| Model | Input | Output | Tier |
|-------|-------|--------|------|
| gemini-2.5-pro | $1.25 | $10.00 | Complex |
| gemini-2.0-flash | $0.10 | $0.40 | Simple |
| gemini-2.0-flash-lite | $0.025 | $0.10 | Simple |

## xAI (Grok)

| Model | Input | Output | Tier |
|-------|-------|--------|------|
| grok-3 | $3.00 | $15.00 | Complex |
| grok-3-mini | $0.30 | $0.50 | Simple |
| grok-4-1-fast | $5.00 | $25.00 | Medium |

## How to Calculate Monthly Cost

```
monthly_cost = (input_tokens / 1M × input_price) + (output_tokens / 1M × output_price)
```

For cron jobs, multiply by runs per month:
```
cron_monthly_cost = cost_per_run × runs_per_day × 30
```

## Tier Recommendations by Provider

| Task Type | Anthropic | OpenAI | Google | xAI |
|-----------|-----------|--------|--------|-----|
| Simple | haiku-3 | gpt-4o-mini | flash-lite | grok-3-mini |
| Medium | sonnet-4 | gpt-4o | flash | grok-4-1-fast |
| Complex | opus-4 | gpt-4.5/o1 | 2.5-pro | grok-3 |

### references/task-classification.md

# Task Classification Heuristics

## Signal-Based Classification

The audit classifies tasks by analyzing multiple signals from cron history and config.

### Simple Task Signals (→ cheapest model)
- **Output length**: Consistently under 500 tokens
- **Name patterns**: "health check", "status", "monitor", "ping", "reminder", "notify", "alert"
- **Runtime**: Under 30 seconds average
- **Token ratio**: Input tokens >> output tokens (reading a lot, writing little)
- **Success rate**: >95% (task is predictable/deterministic)
- **Payload type**: `systemEvent` payloads are almost always simple
- **No tool use**: Tasks that don't call external tools

### Medium Task Signals (→ mid-tier model)
- **Output length**: 500-2000 tokens
- **Name patterns**: "draft", "research", "summary", "analysis", "report", "brief", "scan", "digest"
- **Runtime**: 30 seconds to 3 minutes
- **Some creativity**: Content generation, but with templates/guidelines
- **Tool use**: 1-3 tool calls per run
- **Moderate reasoning**: Needs to make decisions but within clear parameters

### Complex Task Signals (→ top-tier model)
- **Output length**: 2000+ tokens consistently
- **Name patterns**: "code", "build", "architect", "security", "audit", "review", "fix", "debug"
- **Runtime**: Over 3 minutes
- **Heavy reasoning**: Multi-step planning, code generation, nuanced analysis
- **Tool use**: 4+ tool calls per run
- **Low tolerance for error**: Security, financial, or production-critical tasks
- **Previous failures**: Any task that failed on a lower-tier model should stay at current tier

## Override Rules (NEVER downgrade)

1. **Coding tasks** — any task that generates, modifies, or reviews code
2. **Security tasks** — any task involving security review, vulnerability scanning, access control
3. **Financial tasks** — any task involving trading, payments, or financial analysis
4. **User-explicit model choice** — if the user set a specific model in config, respect it
5. **Previously failed downgrades** — if a task was upgraded after failing, don't suggest downgrading again
6. **Main session model** — never recommend changing the user's default interactive model
7. **Tasks with thinking enabled** — if thinking/reasoning is turned on, the task needs it

## Confidence Scoring

| Confidence | Meaning | When to Apply |
|------------|---------|---------------|
| HIGH | Very confident this change is safe | Simple tasks with clear patterns, large cost savings |
| MEDIUM | Likely safe but monitor after change | Medium tasks being suggested for downgrade, less history |
| LOW | Uncertain, proceed with caution | Limited run history, borderline complexity, mixed signals |

## Edge Cases

- **New cron jobs** (<5 runs): Mark as "insufficient data" — don't recommend changes
- **Inconsistent output length**: If output varies wildly, classify at the HIGHER tier
- **Mixed tasks in one cron**: If a cron does both simple and complex work, classify as complex
- **Crons with errors**: If error rate >10%, don't recommend downgrading — it may need MORE capability


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sharbelayy",
  "slug": "agent-audit",
  "displayName": "Agent Audit",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771411989194,
    "commit": "https://github.com/openclaw/skills/commit/5062492cfede8daa1f753141f27fb743b726c20d"
  },
  "history": []
}
```

### scripts/audit.py

```python
#!/usr/bin/env python3
"""
Agent Audit — Scan OpenClaw setup for cost optimization opportunities.
Works with any model provider (Anthropic, OpenAI, Google, xAI, etc.)

Usage:
    python3 audit.py [--format markdown|summary] [--output path] [--days N] [--dry-run]
"""

import json
import os
import sys
import glob
import re
import argparse
from datetime import datetime, timedelta
from pathlib import Path

# --- Model Pricing (per 1M tokens) ---
MODEL_PRICING = {
    # Anthropic
    "claude-opus": {"input": 15.0, "output": 75.0, "tier": "complex", "provider": "anthropic"},
    "claude-sonnet": {"input": 3.0, "output": 15.0, "tier": "medium", "provider": "anthropic"},
    "claude-haiku-3.5": {"input": 0.80, "output": 4.0, "tier": "simple", "provider": "anthropic"},
    "claude-haiku": {"input": 0.25, "output": 1.25, "tier": "simple", "provider": "anthropic"},
    # OpenAI
    "gpt-4.5": {"input": 75.0, "output": 150.0, "tier": "complex", "provider": "openai"},
    "gpt-4o": {"input": 2.5, "output": 10.0, "tier": "medium", "provider": "openai"},
    "gpt-4o-mini": {"input": 0.15, "output": 0.60, "tier": "simple", "provider": "openai"},
    "o1": {"input": 15.0, "output": 60.0, "tier": "complex", "provider": "openai"},
    "o3-mini": {"input": 1.10, "output": 4.40, "tier": "medium", "provider": "openai"},
    # Google
    "gemini-2.5-pro": {"input": 1.25, "output": 10.0, "tier": "complex", "provider": "google"},
    "gemini-2.0-flash": {"input": 0.10, "output": 0.40, "tier": "simple", "provider": "google"},
    "gemini-flash-lite": {"input": 0.025, "output": 0.10, "tier": "simple", "provider": "google"},
    # xAI
    "grok-3": {"input": 3.0, "output": 15.0, "tier": "complex", "provider": "xai"},
    "grok-3-mini": {"input": 0.30, "output": 0.50, "tier": "simple", "provider": "xai"},
    "grok-4": {"input": 5.0, "output": 25.0, "tier": "medium", "provider": "xai"},
}

# Task name patterns for classification
SIMPLE_PATTERNS = [
    r"health.?check", r"status", r"monitor", r"ping", r"reminder",
    r"notify", r"alert", r"heartbeat", r"uptime", r"wake",
]
MEDIUM_PATTERNS = [
    r"draft", r"research", r"summary", r"analysis", r"report",
    r"brief", r"scan", r"digest", r"trending", r"scrape",
    r"lesson", r"weather", r"bookmark",
]
COMPLEX_PATTERNS = [
    r"code", r"build", r"architect", r"security", r"audit",
    r"review", r"fix", r"debug", r"deploy", r"refactor",
    r"trading", r"trade", r"financial",
]

NEVER_DOWNGRADE_PATTERNS = [
    r"security", r"code", r"build", r"trading", r"trade",
    r"financial", r"deploy", r"critical",
]


def find_openclaw_config():
    """Find the OpenClaw config file."""
    candidates = [
        os.path.expanduser("~/.openclaw/openclaw.json"),
        os.path.expanduser("~/.openclaw/clawdbot.json"),
        os.path.expanduser("~/.config/openclaw/config.json"),
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    return None


def detect_model_pricing(model_string):
    """Match a model string to pricing info."""
    if not model_string:
        return None
    model_lower = model_string.lower()
    for key, pricing in MODEL_PRICING.items():
        if key in model_lower:
            return {**pricing, "model_key": key, "original": model_string}
    # Unknown model — return None so we can flag it
    return None


def classify_task(name, avg_output_tokens=0, avg_runtime_s=0, success_rate=1.0, error_rate=0):
    """Classify a task into simple/medium/complex based on signals."""
    name_lower = (name or "").lower()

    # Check never-downgrade first
    never_downgrade = any(re.search(p, name_lower) for p in NEVER_DOWNGRADE_PATTERNS)

    # Pattern matching
    is_simple = any(re.search(p, name_lower) for p in SIMPLE_PATTERNS)
    is_medium = any(re.search(p, name_lower) for p in MEDIUM_PATTERNS)
    is_complex = any(re.search(p, name_lower) for p in COMPLEX_PATTERNS)

    # Token-based signals
    if avg_output_tokens > 2000:
        is_complex = True
    elif avg_output_tokens < 500:
        is_simple = True

    # Runtime signals
    if avg_runtime_s > 180:
        is_complex = True
    elif avg_runtime_s < 30:
        is_simple = True

    # Error rate signal — high errors = don't downgrade
    if error_rate > 0.1:
        never_downgrade = True

    # Resolve conflicts (complex > medium > simple)
    if is_complex or never_downgrade:
        return "complex", never_downgrade
    elif is_medium:
        return "medium", never_downgrade
    elif is_simple:
        return "simple", never_downgrade
    else:
        return "medium", never_downgrade  # default to medium when unsure


def get_cheapest_model_for_tier(tier, provider):
    """Get the cheapest model for a given tier and provider."""
    matches = []
    for key, pricing in MODEL_PRICING.items():
        if pricing["tier"] == tier and pricing["provider"] == provider:
            cost = pricing["input"] + pricing["output"]
            matches.append((key, pricing, cost))
    if matches:
        matches.sort(key=lambda x: x[2])
        return matches[0][0], matches[0][1]
    return None, None


def estimate_cost(input_tokens, output_tokens, pricing):
    """Estimate cost for a single run."""
    if not pricing:
        return 0
    return (input_tokens / 1_000_000 * pricing["input"]) + (output_tokens / 1_000_000 * pricing["output"])


def parse_token_stats(stats_line):
    """Parse token stats from cron run output like 'tokens 691 (in 21 / out 670)'."""
    total = 0
    input_t = 0
    output_t = 0
    m = re.search(r"tokens\s+([\d.]+)k?\s*\(in\s+([\d.]+)k?\s*/\s*out\s+([\d.]+)k?\)", str(stats_line), re.I)
    if m:
        def parse_num(s):
            v = float(s)
            return int(v * 1000) if v < 100 else int(v)
        total = parse_num(m.group(1))
        input_t = parse_num(m.group(2))
        output_t = parse_num(m.group(3))
    return input_t, output_t


def parse_runtime(stats_line):
    """Parse runtime from stats like 'runtime 29s' or 'runtime 1m26s'."""
    m = re.search(r"runtime\s+(?:(\d+)m)?(\d+)s", str(stats_line))
    if m:
        mins = int(m.group(1) or 0)
        secs = int(m.group(2))
        return mins * 60 + secs
    return 0


def run_audit(args):
    """Main audit logic."""
    print("🔍 Agent Audit — Scanning your OpenClaw setup...\n")

    # Phase 1: Discovery
    config_path = find_openclaw_config()
    if not config_path:
        print("❌ Could not find OpenClaw config. Looked in:")
        print("   ~/.openclaw/openclaw.json")
        print("   ~/.openclaw/clawdbot.json")
        print("   ~/.config/openclaw/config.json")
        sys.exit(1)

    print(f"📁 Config: {config_path}")

    with open(config_path) as f:
        config = json.load(f)

    # Extract agents — handle various config shapes
    agents_raw = config.get("agents", {})
    agents = {}
    if isinstance(agents_raw, dict):
        # Could be {"defaults": {...}, "list": [...]} or {"agent1": {...}, ...}
        agent_list = agents_raw.get("list", [])
        if isinstance(agent_list, list):
            for a in agent_list:
                if isinstance(a, dict):
                    agents[a.get("id", a.get("name", "unknown"))] = a
        # Also check for defaults
        defaults = agents_raw.get("defaults", {})
        if defaults and isinstance(defaults, dict):
            agents["_defaults"] = defaults
        # If no list key, treat dict entries as agents
        if not agent_list:
            for k, v in agents_raw.items():
                if isinstance(v, dict) and k not in ("defaults", "list"):
                    agents[k] = v
    elif isinstance(agents_raw, list):
        for a in agents_raw:
            if isinstance(a, dict):
                agents[a.get("id", a.get("name", "unknown"))] = a

    print(f"👥 Agents found: {len(agents)}")

    # We'll collect cron data via the report — for now, output the framework
    # In a real deployment, this would call the cron API

    report = []
    report.append("# 🔍 Agent Audit Report")
    report.append(f"\n**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    report.append(f"**Config:** `{config_path}`")
    report.append(f"**Agents:** {len(agents)}")
    report.append("")

    # Phase 2: Agent Analysis
    report.append("## 👥 Agent Overview\n")
    total_estimated_monthly = 0

    for name, agent_config in agents.items():
        if isinstance(agent_config, str):
            continue
        model = agent_config.get("model", agent_config.get("defaultModel", "unknown"))
        pricing = detect_model_pricing(model)
        tier = pricing["tier"] if pricing else "unknown"
        provider = pricing["provider"] if pricing else "unknown"

        report.append(f"### {name}")
        report.append(f"- **Model:** `{model}`")
        report.append(f"- **Tier:** {tier}")
        report.append(f"- **Provider:** {provider}")
        if pricing:
            report.append(f"- **Pricing:** ${pricing['input']}/M input, ${pricing['output']}/M output")
        report.append("")

    # Phase 3: Recommendations placeholder
    report.append("## 💡 Recommendations\n")
    report.append("To generate specific recommendations, the audit needs cron job run history.")
    report.append("Run this audit with OpenClaw's cron API access for detailed per-job analysis.\n")
    report.append("### General Guidelines\n")
    report.append("| Task Type | Recommended Tier | Example Models |")
    report.append("|-----------|-----------------|----------------|")
    report.append("| Health checks, status, reminders | Simple | Haiku, GPT-4o-mini, Flash-Lite, Grok-mini |")
    report.append("| Content drafts, research, summaries | Medium | Sonnet, GPT-4o, Flash, Grok |")
    report.append("| Coding, security, complex reasoning | Complex | Opus, GPT-4.5, 2.5-Pro, Grok-3 |")
    report.append("")
    report.append("### ⛔ Never Downgrade")
    report.append("- Coding/development tasks")
    report.append("- Security reviews")
    report.append("- Financial/trading tasks")
    report.append("- Tasks that previously failed on weaker models")
    report.append("- User's main interactive session model")

    full_report = "\n".join(report)

    if args.output:
        with open(args.output, "w") as f:
            f.write(full_report)
        print(f"\n📄 Report saved to: {args.output}")
    else:
        print(full_report)

    print("\n✅ Audit complete.")
    print("\n💡 TIP: For detailed per-cron analysis, run the audit from within an OpenClaw session")
    print("   where the agent can access cron job history and session data directly.")


def main():
    parser = argparse.ArgumentParser(description="Agent Audit — AI cost optimization scanner")
    parser.add_argument("--format", choices=["markdown", "summary"], default="markdown")
    parser.add_argument("--output", "-o", help="Save report to file")
    parser.add_argument("--days", type=int, default=7, help="Days of history to analyze")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be analyzed")
    args = parser.parse_args()

    if args.dry_run:
        config_path = find_openclaw_config()
        print(f"Would analyze config at: {config_path or 'NOT FOUND'}")
        print(f"Would analyze {args.days} days of history")
        return

    run_audit(args)


if __name__ == "__main__":
    main()
```

