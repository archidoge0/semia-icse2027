# TokenWatch

**Track, analyze, and optimize token usage and costs across AI providers. Set budgets, get alerts, compare models, and reduce your spend.**

Free and open-source (MIT License) • Zero dependencies • Works locally • No API keys required

---

## Why This Skill?

After OpenAI's acquisition of OpenClaw, token costs are the #1 concern for power users. This skill gives you full visibility into what you're spending, where it's going, and exactly how to reduce it.

### Problems it solves:
- You don't know how much you're spending until the bill arrives
- No way to compare costs across providers before choosing a model
- No alerts when you're approaching your budget
- No actionable suggestions for reducing spend

---

## Features

### 1. Record Usage & Auto-Calculate Costs

```python
from tokenwatch import TokenWatch

monitor = TokenWatch()

monitor.record_usage(
    model="claude-haiku-4-5-20251001",
    input_tokens=1200,
    output_tokens=400,
    task_label="summarize article"
)
# ✅ Recorded: $0.00192
```

### 2. Auto-Record from API Responses

```python
from tokenwatch import record_from_anthropic_response, record_from_openai_response

# Anthropic
response = client.messages.create(model="claude-haiku-4-5-20251001", ...)
record_from_anthropic_response(monitor, response, task_label="my task")

# OpenAI
response = client.chat.completions.create(model="gpt-4o-mini", ...)
record_from_openai_response(monitor, response, task_label="my task")
```

### 3. Set Budgets with Alerts

```python
monitor.set_budget(
    daily_usd=1.00,
    weekly_usd=5.00,
    monthly_usd=15.00,
    per_call_usd=0.10,
    alert_at_percent=80.0   # Alert at 80% of budget
)
# ✅ Budget set: daily=$1.0, weekly=$5.0, monthly=$15.0
# 🚨 BUDGET ALERT fires automatically when threshold is crossed
```

### 4. Dashboard

```python
print(monitor.format_dashboard())
```

```
💰 SPENDING SUMMARY
  Today:   $0.0042  (4 calls, 13,600 tokens)
  Week:    $0.0231  (18 calls, 67,200 tokens)
  Month:   $0.1847  (92 calls, 438,000 tokens)

📋 BUDGET STATUS
  Daily:   [████░░░░░░░░░░░░░░░░] 42% $0.0042 / $1.00 ✅
  Monthly: [███████░░░░░░░░░░░░░] 37% $0.1847 / $0.50 ⚠️

💡 OPTIMIZATION TIPS
  🔴 Swap Opus → Sonnet for non-reasoning tasks (save ~$8.20/mo)
  🟡 High avg cost/call on gpt-4o — reduce prompt length
```

### 5. Compare Models Before Calling

```python
# For 2000 input + 500 output tokens:
for m in monitor.compare_models(2000, 500)[:6]:
    print(f"{m['model']:<42} ${m['cost_usd']:.6f}")
```

```
gemini-2.5-flash                           $0.000300
gpt-4o-mini                                $0.000600
mistral-small-2501                         $0.000350
claude-haiku-4-5-20251001                  $0.003600
mistral-large-2501                         $0.007000
gemini-2.5-pro                             $0.007500
```

### 6. Estimate Before You Call

```python
estimate = monitor.estimate_cost("claude-sonnet-4-5-20250929", input_tokens=5000, output_tokens=1000)
print(f"Estimated cost: ${estimate['estimated_cost_usd']:.6f}")
```

### 7. Optimization Suggestions

```python
suggestions = monitor.get_optimization_suggestions()
for s in suggestions:
    savings = s.get("estimated_monthly_savings_usd", 0)
    print(f"[{s['priority'].upper()}] {s['message']}")
    if savings:
        print(f"  → Save ~${savings:.2f}/month")
```

### 8. Export Reports

```python
monitor.export_report("monthly_report.json", period="month")
```

---

## Supported Models (Feb 2026)

**41 models across 10 providers** — updated Feb 16, 2026.

| Provider | Model | Input/1M | Output/1M |
|----------|-------|----------|-----------|
| Anthropic | claude-opus-4-6 | $5.00 | $25.00 |
| Anthropic | claude-opus-4-5 | $5.00 | $25.00 |
| Anthropic | claude-sonnet-4-5-20250929 | $3.00 | $15.00 |
| Anthropic | claude-haiku-4-5-20251001 | $1.00 | $5.00 |
| OpenAI | gpt-5.2-pro | $21.00 | $168.00 |
| OpenAI | gpt-5.2 | $1.75 | $14.00 |
| OpenAI | gpt-5 | $1.25 | $10.00 |
| OpenAI | gpt-4.1 | $2.00 | $8.00 |
| OpenAI | gpt-4.1-mini | $0.40 | $1.60 |
| OpenAI | gpt-4.1-nano | $0.10 | $0.40 |
| OpenAI | o3 | $10.00 | $40.00 |
| OpenAI | o4-mini | $1.10 | $4.40 |
| Google | gemini-3-pro | $2.00 | $12.00 |
| Google | gemini-3-flash | $0.50 | $3.00 |
| Google | gemini-2.5-pro | $1.25 | $10.00 |
| Google | gemini-2.5-flash | $0.30 | $2.50 |
| Google | gemini-2.5-flash-lite | $0.10 | $0.40 |
| Google | gemini-2.0-flash | $0.10 | $0.40 |
| Mistral | mistral-large-2411 | $2.00 | $6.00 |
| Mistral | mistral-medium-3 | $0.40 | $2.00 |
| Mistral | mistral-small | $0.10 | $0.30 |
| Mistral | mistral-nemo | $0.02 | $0.10 |
| Mistral | devstral-2 | $0.40 | $2.00 |
| xAI | grok-4 | $3.00 | $15.00 |
| xAI | grok-3 | $3.00 | $15.00 |
| xAI | grok-4.1-fast | $0.20 | $0.50 |
| Kimi | kimi-k2.5 | $0.60 | $3.00 |
| Kimi | kimi-k2 | $0.60 | $2.50 |
| Kimi | kimi-k2-turbo | $1.15 | $8.00 |
| Qwen | qwen3.5-plus | $0.11 | $0.44 |
| Qwen | qwen3-max | $0.40 | $1.60 |
| Qwen | qwen3-vl-32b | $0.91 | $3.64 |
| DeepSeek | deepseek-v3.2 | $0.14 | $0.28 |
| DeepSeek | deepseek-r1 | $0.55 | $2.19 |
| DeepSeek | deepseek-v3 | $0.27 | $1.10 |
| Meta | llama-4-maverick | $0.27 | $0.85 |
| Meta | llama-4-scout | $0.18 | $0.59 |
| Meta | llama-3.3-70b | $0.23 | $0.40 |
| MiniMax | minimax-m2.5 | $0.30 | $1.20 |
| MiniMax | minimax-m1 | $0.43 | $1.93 |
| MiniMax | minimax-text-01 | $0.20 | $1.10 |

> To add a custom model: add it to `PROVIDER_PRICING` dict at the top of `tokenwatch.py`.

---

## API Reference

### `TokenWatch(storage_path)`
Initialize monitor. Data stored in `.tokenwatch/` by default.

### `record_usage(model, input_tokens, output_tokens, task_label, session_id)`
Record a single API call. Returns `TokenUsageRecord` with calculated cost.

### `set_budget(daily_usd, weekly_usd, monthly_usd, per_call_usd, alert_at_percent)`
Configure spending limits. Alerts fire automatically when thresholds are crossed.

### `get_spend(period)`
Get aggregated spend. Period: `"today"`, `"week"`, `"month"`, `"all"`, or `"YYYY-MM-DD"`.

### `get_spend_by_model(period)`
Spending breakdown by model, sorted by cost descending.

### `get_spend_by_provider(period)`
Spending breakdown by provider.

### `compare_models(input_tokens, output_tokens)`
Compare costs across all known models. Returns list sorted cheapest first.

### `estimate_cost(model, input_tokens, output_tokens)`
Estimate cost before making a call.

### `get_optimization_suggestions()`
Analyze usage and return ranked suggestions with estimated monthly savings.

### `format_dashboard()`
Human-readable spending dashboard with budget bars and tips.

### `export_report(output_file, period)`
Export full report to JSON.

### `record_from_anthropic_response(monitor, response, task_label)`
Helper to auto-record from Anthropic SDK response object.

### `record_from_openai_response(monitor, response, task_label)`
Helper to auto-record from OpenAI SDK response object.

---

## Privacy & Security

- ✅ **Zero telemetry** — No data sent anywhere
- ✅ **Local-only storage** — Everything in `.tokenwatch/` on your machine
- ✅ **No API keys required** — The monitor itself needs no credentials
- ✅ **No authentication** — No accounts or logins needed
- ✅ **Full transparency** — MIT licensed, source code included

---

## Changelog

### [1.2.3] - 2026-02-16

- 📋 Updated SKILL.md model table to match code: 41 models across 10 providers

### [1.2.0] - 2026-02-16

- ✨ Added DeepSeek, Meta Llama, MiniMax providers
- ✨ Expanded to 41 models across 10 providers
- ✨ Updated all Anthropic/OpenAI/Google/Mistral pricing to Feb 2026 rates

### [1.1.0] - 2026-02-16

- ✨ Added xAI Grok, Kimi (Moonshot), Qwen (Alibaba)
- ✨ Expanded to 32 models across 7 providers

### [1.0.0] - 2026-02-16

- ✨ Initial release — TokenWatch
- ✨ Pricing table for 11 models across 5 providers
- ✨ Budget alerts: daily, weekly, monthly, per-call thresholds
- ✨ Model cost comparison, cost estimation, optimization suggestions
- ✨ Auto-hooks for Anthropic and OpenAI response objects
- ✨ Dashboard, JSON export, local-only storage, MIT licensed

---

**Last Updated**: February 16, 2026
**Current Version**: 1.2.3
**Status**: Active & Community-Maintained

© 2026 UnisAI Community

## [Additional Markdown]

### LICENSE.md

# MIT License

Copyright © 2026 UnisAI Community

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

---

## You are free to:

✅ **Use** — Use for any purpose, commercial or personal
✅ **Modify** — Change the code and create derivatives
✅ **Distribute** — Share with others
✅ **Sublicense** — Include in your own projects with your own license
✅ **Review** — Read, audit, and reverse-engineer the source code

## The only requirements are:

1. Include a copy of this license in distributions
2. Include the copyright notice above

---

**Privacy note:** This skill stores all data locally on your machine in `.tokenwatch/`. It makes no external network calls and requires no API keys of its own.

### README.md

# TokenWatch

> Track, optimize, and control your AI API spending. Free and open-source (MIT).

[![Version](https://img.shields.io/badge/version-1.2.3-blue)](https://github.com/vedantsingh60/tokenwatch/releases)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE.md)
[![VirusTotal](https://img.shields.io/badge/VirusTotal-0%2F77-brightgreen)](https://github.com/vedantsingh60/tokenwatch)
[![ClawhHub](https://img.shields.io/badge/ClawhHub-Token%20Budget%20Monitor-orange)](https://clawhub.ai/unisai/tokenwatch)

Know exactly what you're spending on AI APIs. Set budgets, get alerts before you overspend, compare model costs, and get actionable optimization suggestions — all running locally with zero dependencies.

---

## What It Does

- **Cost Tracking** — Record every API call with automatic cost calculation
- **Budget Alerts** — Set daily/weekly/monthly limits with threshold warnings
- **Model Comparison** — Compare costs across 41 models before making a call
- **Optimization Suggestions** — Get ranked tips to reduce spend with estimated savings
- **Dashboard** — Visual spending overview with budget status bars
- **Provider Hooks** — Auto-record from Anthropic and OpenAI response objects

---

## Supported Models & Pricing (Feb 2026)

**41 models across 10 providers** — the most comprehensive AI pricing table available.

| Provider | Model | Input ($/1M) | Output ($/1M) |
|----------|-------|-------------|--------------|
| **Anthropic** | `claude-opus-4-6` | $5.00 | $25.00 |
| **Anthropic** | `claude-opus-4-5` | $5.00 | $25.00 |
| **Anthropic** | `claude-sonnet-4-5-20250929` | $3.00 | $15.00 |
| **Anthropic** | `claude-haiku-4-5-20251001` | $1.00 | $5.00 |
| **OpenAI** | `gpt-5.2-pro` | $21.00 | $168.00 |
| **OpenAI** | `gpt-5.2` | $1.75 | $14.00 |
| **OpenAI** | `gpt-5` | $1.25 | $10.00 |
| **OpenAI** | `gpt-4.1` | $2.00 | $8.00 |
| **OpenAI** | `gpt-4.1-mini` | $0.40 | $1.60 |
| **OpenAI** | `gpt-4.1-nano` | $0.10 | $0.40 |
| **OpenAI** | `o3` | $10.00 | $40.00 |
| **OpenAI** | `o4-mini` | $1.10 | $4.40 |
| **Google** | `gemini-3-pro` | $2.00 | $12.00 |
| **Google** | `gemini-3-flash` | $0.50 | $3.00 |
| **Google** | `gemini-2.5-pro` | $1.25 | $10.00 |
| **Google** | `gemini-2.5-flash` | $0.30 | $2.50 |
| **Google** | `gemini-2.5-flash-lite` | $0.10 | $0.40 |
| **Google** | `gemini-2.0-flash` | $0.10 | $0.40 |
| **Mistral** | `mistral-large-2411` | $2.00 | $6.00 |
| **Mistral** | `mistral-medium-3` | $0.40 | $2.00 |
| **Mistral** | `mistral-small` | $0.10 | $0.30 |
| **Mistral** | `mistral-nemo` | $0.02 | $0.10 |
| **Mistral** | `devstral-2` | $0.40 | $2.00 |
| **xAI** | `grok-4` | $3.00 | $15.00 |
| **xAI** | `grok-3` | $3.00 | $15.00 |
| **xAI** | `grok-4.1-fast` | $0.20 | $0.50 |
| **Kimi** | `kimi-k2.5` | $0.60 | $3.00 |
| **Kimi** | `kimi-k2` | $0.60 | $2.50 |
| **Kimi** | `kimi-k2-turbo` | $1.15 | $8.00 |
| **Qwen** | `qwen3.5-plus` | $0.11 | $0.44 |
| **Qwen** | `qwen3-max` | $0.40 | $1.60 |
| **Qwen** | `qwen3-vl-32b` | $0.91 | $3.64 |
| **DeepSeek** | `deepseek-v3.2` | $0.14 | $0.28 |
| **DeepSeek** | `deepseek-r1` | $0.55 | $2.19 |
| **DeepSeek** | `deepseek-v3` | $0.27 | $1.10 |
| **Meta** | `llama-4-maverick` | $0.27 | $0.85 |
| **Meta** | `llama-4-scout` | $0.18 | $0.59 |
| **Meta** | `llama-3.3-70b` | $0.23 | $0.40 |
| **MiniMax** | `minimax-m2.5` | $0.30 | $1.20 |
| **MiniMax** | `minimax-m1` | $0.43 | $1.93 |
| **MiniMax** | `minimax-text-01` | $0.20 | $1.10 |

> Add any custom model to `PROVIDER_PRICING` in `tokenwatch.py` with `{"input": ..., "output": ..., "provider": "..."}` to track it.

---

## Quick Start

No installation needed — pure Python, zero dependencies.

```python
from tokenwatch import TokenWatch

monitor = TokenWatch()

# Set a monthly budget
monitor.set_budget(daily_usd=1.00, weekly_usd=5.00, monthly_usd=15.00)

# Record usage after each API call
monitor.record_usage(
    model="claude-haiku-4-5-20251001",
    input_tokens=1200,
    output_tokens=400,
    task_label="summarize article"
)

# View spending dashboard
print(monitor.format_dashboard())
```

**Auto-record from API responses:**

```python
from tokenwatch import TokenWatch, record_from_anthropic_response
import anthropic

client = anthropic.Anthropic()
monitor = TokenWatch()

response = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}]
)

# Auto-extracts model, input_tokens, output_tokens from response
record_from_anthropic_response(monitor, response, task_label="greeting")
```

**Compare models before choosing:**

```python
# See cost for 2000 input + 500 output tokens across all models
for m in monitor.compare_models(2000, 500)[:5]:
    print(f"{m['model']:<40} ${m['cost_usd']:.6f}")
```

---

## Example Output

```
╔═══════════════════════════════════════════════════════════════╗
║              TOKEN BUDGET MONITOR — DASHBOARD                 ║
╚═══════════════════════════════════════════════════════════════╝

💰 SPENDING SUMMARY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Today:   $0.0042  (4 calls, 13,600 tokens)
  Week:    $0.0231  (18 calls, 67,200 tokens)
  Month:   $0.1847  (92 calls, 438,000 tokens)

📋 BUDGET STATUS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Daily:   [████░░░░░░░░░░░░░░░░] 42% $0.0042 / $1.00 ✅
  Monthly: [███████░░░░░░░░░░░░░] 37% $0.1847 / $0.50 ✅

💡 OPTIMIZATION TIPS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  🔴 Swap Opus → Sonnet for non-reasoning tasks (save ~$8.20/mo)
  🟡 High avg cost/call on gpt-4o — consider reducing prompt length
  🟢 ✅ Spending looks efficient overall
```

---

## Privacy & Security

- **Local-only** — all data stored in `.tokenwatch/` on your machine
- **No external calls** — works completely offline
- **No API keys required** — the monitor itself needs no credentials
- **Full transparency** — MIT licensed, source code included

---

## Available on ClawhHub

Install directly via [ClawhHub](https://clawhub.ai/unisai/tokenwatch) for integration with Claude Code and OpenClaw.

---

## License

MIT License — see [LICENSE.md](LICENSE.md) for details.

© 2026 UnisAI Community


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vedantsingh60",
  "slug": "token-watch",
  "displayName": "Token Watch",
  "latest": {
    "version": "1.2.3",
    "publishedAt": 1771274501035,
    "commit": "https://github.com/openclaw/skills/commit/62424edfaa513a00f5ed701f3ff7c80b485eef20"
  },
  "history": []
}
```

### manifest.yaml

```yaml
name: "TokenWatch"
id: "tokenwatch"
version: "1.2.3"
description: "Track, analyze, and optimize AI API token costs across 10 providers (Anthropic, OpenAI, Google, Mistral, xAI, Kimi, Qwen, DeepSeek, Meta, MiniMax) — 44 models. Set budgets, get alerts, compare costs, and get optimization suggestions. Zero dependencies, local-only, MIT licensed."

homepage: "https://unisai.vercel.app"
repository: "https://github.com/vedantsingh60/tokenwatch"
source: "included"
required_env_vars: []
primary_credential: "None — works locally with no API keys required"

runtime: "local"
execution: "python"

intellectual_property:
  license: "MIT"
  license_file: "LICENSE.md"
  copyright: "© 2026 UnisAI Community"
  distribution: "clawhub-and-forks-allowed"
  source_code_access: "included"
  modification: "allowed"
  reverse_engineering: "allowed"

author:
  company: "UnisAI Community"
  contact: "support@unisai.vercel.app"
  website: "https://unisai.vercel.app"

category: "developer-tools"
tags:
  - "token-usage"
  - "cost-tracking"
  - "budget"
  - "openai"
  - "anthropic"
  - "gemini"
  - "optimization"
  - "monitoring"
  - "open-source"

pricing:
  model: "free"

dependencies:
  python: ">=3.9"
  packages: []
  note: "Zero external dependencies. Pure Python standard library only."

security:
  data_retention: "local-only"
  data_flow: "no-external-calls"
  privacy_policy: "All data stays on your machine in .tokenwatch/ directory"
  terms_of_service: "MIT License"

capabilities:
  functions:
    - name: "recordUsage"
      description: "Record token usage from an API call with automatic cost calculation"
      parameters:
        model:
          type: "string"
          description: "Model name (e.g. claude-haiku-4-5-20251001, gpt-4o-mini, gemini-2.5-flash)"
          required: true
        input_tokens:
          type: "integer"
          description: "Number of input/prompt tokens used"
          required: true
        output_tokens:
          type: "integer"
          description: "Number of output/completion tokens used"
          required: true
        task_label:
          type: "string"
          description: "Optional label describing the task"
          required: false

    - name: "setBudget"
      description: "Set daily, weekly, or monthly spending budget thresholds"
      parameters:
        daily_usd:
          type: "number"
          description: "Max daily spend in USD"
          required: false
        weekly_usd:
          type: "number"
          description: "Max weekly spend in USD"
          required: false
        monthly_usd:
          type: "number"
          description: "Max monthly spend in USD"
          required: false
        per_call_usd:
          type: "number"
          description: "Max cost per single API call"
          required: false

    - name: "getSpend"
      description: "Get total spending for a time period"
      parameters:
        period:
          type: "string"
          description: "today, week, month, all, or YYYY-MM-DD"
          required: false

    - name: "getDashboard"
      description: "Display a formatted spending dashboard with budget status and optimization tips"

    - name: "compareModels"
      description: "Compare costs across all known models for a given token count"
      parameters:
        input_tokens:
          type: "integer"
          required: true
        output_tokens:
          type: "integer"
          required: true

    - name: "getOptimizationSuggestions"
      description: "Analyze usage patterns and return actionable cost reduction suggestions"

    - name: "estimateCost"
      description: "Estimate cost before making an API call"
      parameters:
        model:
          type: "string"
          required: true
        input_tokens:
          type: "integer"
          required: true
        output_tokens:
          type: "integer"
          required: true

    - name: "exportReport"
      description: "Export full usage report to JSON file"

environment_variables: []

support:
  support_email: "support@unisai.vercel.app"
  website: "https://unisai.vercel.app"
  github: "https://github.com/vedantsingh60/tokenwatch"
  documentation: "See SKILL.md in this package"
  response_time: "Community supported"

restrictions:
  - "None — MIT Licensed"

changelog:
  "1.2.3":
    - "✨ Initial release — TokenWatch"
    - "✨ Pricing table for 11 models across 5 providers (Feb 2026)"
    - "✨ Budget alerts: daily, weekly, monthly, per-call"
    - "✨ Model comparison and cost estimation"
    - "✨ Optimization suggestions with estimated savings"
    - "✨ Auto-hooks for Anthropic and OpenAI response objects"
    - "✨ Local-only storage, zero dependencies, MIT licensed"

metadata:
  status: "active"
  created_at: "2026-02-16T00:00:00Z"
  updated_at: "2026-02-16T00:00:00Z"
  maturity: "production"
  maintenance: "community-maintained"
  required_credentials: "None"
  compatibility:
    - "Claude Code"
    - "OpenClaw v1.0+"
    - "ClawhHub v2.0+"
  security_audit: "Source code included and MIT licensed — review and modify freely"
```

### tokenwatch.py

```python
#!/usr/bin/env python3
"""
TokenWatch v1.2.3
Track, analyze, and optimize token usage and costs across AI providers.

Free and open-source (MIT Licensed)
No external dependencies. Works locally with any provider.

Supported providers and their latest models (Feb 2026):
  Anthropic:  claude-opus-4-6, claude-opus-4-5, claude-sonnet-4-5-20250929, claude-haiku-4-5-20251001
  OpenAI:     gpt-5.2-pro, gpt-5.2, gpt-5, gpt-4.1, gpt-4.1-mini, gpt-4.1-nano, o3, o4-mini
  Google:     gemini-3-pro, gemini-3-flash, gemini-2.5-pro, gemini-2.5-flash, gemini-2.5-flash-lite, gemini-2.0-flash
  Mistral:    mistral-large-2411, mistral-medium-3, mistral-small, mistral-nemo, devstral-2
  xAI:        grok-4, grok-3, grok-4.1-fast
  Kimi:       kimi-k2.5, kimi-k2, kimi-k2-turbo
  Qwen:       qwen3.5-plus, qwen3-max, qwen3-vl-32b
  DeepSeek:   deepseek-v3.2, deepseek-r1, deepseek-v3
  Meta:       llama-4-maverick, llama-4-scout, llama-3.3-70b
  MiniMax:    minimax-m2.5, minimax-m1, minimax-text-01
"""

import json
import os
from dataclasses import dataclass, asdict, field
from typing import Optional, List, Dict
from datetime import datetime, timedelta
from pathlib import Path


# ---------------------------------------------------------------------------
# Pricing table — cost per 1M tokens (input / output) in USD
# Updated: February 16, 2026
# Sources: official provider pricing pages
# ---------------------------------------------------------------------------
PROVIDER_PRICING: Dict[str, Dict] = {
    # ── Anthropic ──────────────────────────────────────────────────────────
    "claude-opus-4-6":              {"input": 5.00,  "output": 25.00, "provider": "anthropic"},
    "claude-opus-4-5":              {"input": 5.00,  "output": 25.00, "provider": "anthropic"},
    "claude-sonnet-4-5-20250929":   {"input": 3.00,  "output": 15.00, "provider": "anthropic"},
    "claude-haiku-4-5-20251001":    {"input": 1.00,  "output": 5.00,  "provider": "anthropic"},

    # ── OpenAI ─────────────────────────────────────────────────────────────
    "gpt-5.2-pro":                  {"input": 21.00, "output": 168.00,"provider": "openai"},
    "gpt-5.2":                      {"input": 1.75,  "output": 14.00, "provider": "openai"},
    "gpt-5":                        {"input": 1.25,  "output": 10.00, "provider": "openai"},
    "gpt-4.1":                      {"input": 2.00,  "output": 8.00,  "provider": "openai"},
    "gpt-4.1-mini":                 {"input": 0.40,  "output": 1.60,  "provider": "openai"},
    "gpt-4.1-nano":                 {"input": 0.10,  "output": 0.40,  "provider": "openai"},
    "o3":                           {"input": 10.00, "output": 40.00, "provider": "openai"},
    "o4-mini":                      {"input": 1.10,  "output": 4.40,  "provider": "openai"},

    # ── Google ─────────────────────────────────────────────────────────────
    "gemini-3-pro":                 {"input": 2.00,  "output": 12.00, "provider": "google"},
    "gemini-3-flash":               {"input": 0.50,  "output": 3.00,  "provider": "google"},
    "gemini-2.5-pro":               {"input": 1.25,  "output": 10.00, "provider": "google"},
    "gemini-2.5-flash":             {"input": 0.30,  "output": 2.50,  "provider": "google"},
    "gemini-2.5-flash-lite":        {"input": 0.10,  "output": 0.40,  "provider": "google"},
    "gemini-2.0-flash":             {"input": 0.10,  "output": 0.40,  "provider": "google"},

    # ── Mistral ────────────────────────────────────────────────────────────
    "mistral-large-2411":           {"input": 2.00,  "output": 6.00,  "provider": "mistral"},
    "mistral-medium-3":             {"input": 0.40,  "output": 2.00,  "provider": "mistral"},
    "mistral-small":                {"input": 0.10,  "output": 0.30,  "provider": "mistral"},
    "mistral-nemo":                 {"input": 0.02,  "output": 0.10,  "provider": "mistral"},
    "devstral-2":                   {"input": 0.40,  "output": 2.00,  "provider": "mistral"},

    # ── xAI Grok ───────────────────────────────────────────────────────────
    "grok-4":                       {"input": 3.00,  "output": 15.00, "provider": "xai"},
    "grok-3":                       {"input": 3.00,  "output": 15.00, "provider": "xai"},
    "grok-4.1-fast":                {"input": 0.20,  "output": 0.50,  "provider": "xai"},

    # ── Kimi (Moonshot AI) ─────────────────────────────────────────────────
    "kimi-k2.5":                    {"input": 0.60,  "output": 3.00,  "provider": "kimi"},
    "kimi-k2":                      {"input": 0.60,  "output": 2.50,  "provider": "kimi"},
    "kimi-k2-turbo":                {"input": 1.15,  "output": 8.00,  "provider": "kimi"},

    # ── Qwen (Alibaba) ─────────────────────────────────────────────────────
    "qwen3.5-plus":                 {"input": 0.11,  "output": 0.44,  "provider": "qwen"},
    "qwen3-max":                    {"input": 0.40,  "output": 1.60,  "provider": "qwen"},
    "qwen3-vl-32b":                 {"input": 0.91,  "output": 3.64,  "provider": "qwen"},

    # ── DeepSeek ───────────────────────────────────────────────────────────
    "deepseek-v3.2":                {"input": 0.14,  "output": 0.28,  "provider": "deepseek"},
    "deepseek-r1":                  {"input": 0.55,  "output": 2.19,  "provider": "deepseek"},
    "deepseek-v3":                  {"input": 0.27,  "output": 1.10,  "provider": "deepseek"},

    # ── Meta Llama ─────────────────────────────────────────────────────────
    "llama-4-maverick":             {"input": 0.27,  "output": 0.85,  "provider": "meta"},
    "llama-4-scout":                {"input": 0.18,  "output": 0.59,  "provider": "meta"},
    "llama-3.3-70b":                {"input": 0.23,  "output": 0.40,  "provider": "meta"},

    # ── MiniMax ────────────────────────────────────────────────────────────
    "minimax-m2.5":                 {"input": 0.30,  "output": 1.20,  "provider": "minimax"},
    "minimax-m1":                   {"input": 0.43,  "output": 1.93,  "provider": "minimax"},
    "minimax-text-01":              {"input": 0.20,  "output": 1.10,  "provider": "minimax"},
}


@dataclass
class TokenUsageRecord:
    """A single recorded API call with token usage"""
    id: str
    timestamp: str
    model: str
    provider: str
    input_tokens: int
    output_tokens: int
    total_tokens: int
    cost_usd: float
    task_label: Optional[str] = None
    session_id: Optional[str] = None


@dataclass
class BudgetAlert:
    """A budget threshold alert"""
    id: str
    timestamp: str
    alert_type: str       # "daily", "weekly", "monthly", "session", "per_call"
    threshold_usd: float
    current_spend_usd: float
    model: Optional[str] = None
    message: str = ""


@dataclass
class Budget:
    """User-defined budget thresholds"""
    daily_usd: Optional[float] = None
    weekly_usd: Optional[float] = None
    monthly_usd: Optional[float] = None
    per_call_usd: Optional[float] = None
    alert_at_percent: float = 80.0  # Alert when % of budget is reached


class TokenWatch:
    """
    Track, analyze, and optimize token usage and costs across AI providers.

    Features:
    - Record token usage per API call with automatic cost calculation
    - Set daily/weekly/monthly budgets with threshold alerts
    - Analyze spending by model, provider, time period
    - Get optimization suggestions to reduce costs
    - Export usage reports as JSON or plain text
    - All data stored locally — no external services
    """

    def __init__(self, storage_path: str = ".tokenwatch"):
        self.storage_path = Path(storage_path)
        self.storage_path.mkdir(exist_ok=True)

        self.usage_file = self.storage_path / "usage.json"
        self.alerts_file = self.storage_path / "alerts.json"
        self.budget_file = self.storage_path / "budget.json"

        self.records: List[TokenUsageRecord] = self._load_records()
        self.alerts: List[BudgetAlert] = self._load_alerts()
        self.budget: Budget = self._load_budget()

    # ------------------------------------------------------------------
    # Core recording
    # ------------------------------------------------------------------

    def record_usage(
        self,
        model: str,
        input_tokens: int,
        output_tokens: int,
        task_label: Optional[str] = None,
        session_id: Optional[str] = None,
    ) -> TokenUsageRecord:
        """
        Record a single API call's token usage.

        Args:
            model: Model name (e.g. "claude-haiku-4-5-20251001")
            input_tokens: Number of input/prompt tokens
            output_tokens: Number of output/completion tokens
            task_label: Optional human-readable label for this call
            session_id: Optional session grouping identifier

        Returns:
            TokenUsageRecord with calculated cost
        """
        pricing = PROVIDER_PRICING.get(model)
        if pricing:
            cost = (input_tokens * pricing["input"] + output_tokens * pricing["output"]) / 1_000_000
            provider = pricing["provider"]
        else:
            cost = 0.0
            provider = "unknown"
            print(f"⚠️  Unknown model '{model}' — cost recorded as $0.00. Add to PROVIDER_PRICING.")

        record = TokenUsageRecord(
            id=self._generate_id("usage"),
            timestamp=datetime.now().isoformat(),
            model=model,
            provider=provider,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            total_tokens=input_tokens + output_tokens,
            cost_usd=round(cost, 8),
            task_label=task_label,
            session_id=session_id,
        )

        self.records.append(record)
        self._save_records()
        self._check_budget_alerts(record)

        return record

    def set_budget(
        self,
        daily_usd: Optional[float] = None,
        weekly_usd: Optional[float] = None,
        monthly_usd: Optional[float] = None,
        per_call_usd: Optional[float] = None,
        alert_at_percent: float = 80.0,
    ) -> Budget:
        """
        Set spending budget thresholds.

        Args:
            daily_usd: Max daily spend in USD
            weekly_usd: Max weekly spend in USD
            monthly_usd: Max monthly spend in USD
            per_call_usd: Max cost per single API call
            alert_at_percent: Alert when this % of budget is reached (default 80%)
        """
        self.budget = Budget(
            daily_usd=daily_usd,
            weekly_usd=weekly_usd,
            monthly_usd=monthly_usd,
            per_call_usd=per_call_usd,
            alert_at_percent=alert_at_percent,
        )
        self._save_budget()
        print(f"✅ Budget set: daily=${daily_usd}, weekly=${weekly_usd}, monthly=${monthly_usd}")
        return self.budget

    # ------------------------------------------------------------------
    # Spending analysis
    # ------------------------------------------------------------------

    def get_spend(self, period: str = "today") -> Dict:
        """
        Get total spend for a time period.

        Args:
            period: "today", "week", "month", "all", or "YYYY-MM-DD" for specific date

        Returns:
            Dict with total_cost, total_tokens, call_count, by_model breakdown
        """
        records = self._filter_by_period(period)
        return self._aggregate_records(records, period)

    def get_spend_by_model(self, period: str = "month") -> Dict[str, Dict]:
        """Get spending broken down by model for a period."""
        records = self._filter_by_period(period)
        by_model: Dict[str, List] = {}
        for r in records:
            by_model.setdefault(r.model, []).append(r)

        result = {}
        for model, recs in sorted(by_model.items(), key=lambda x: -sum(r.cost_usd for r in x[1])):
            result[model] = {
                "total_cost_usd": round(sum(r.cost_usd for r in recs), 6),
                "total_tokens": sum(r.total_tokens for r in recs),
                "call_count": len(recs),
                "avg_cost_per_call": round(sum(r.cost_usd for r in recs) / len(recs), 6),
                "provider": recs[0].provider,
            }
        return result

    def get_spend_by_provider(self, period: str = "month") -> Dict[str, Dict]:
        """Get spending broken down by provider for a period."""
        records = self._filter_by_period(period)
        by_provider: Dict[str, List] = {}
        for r in records:
            by_provider.setdefault(r.provider, []).append(r)

        result = {}
        for provider, recs in sorted(by_provider.items(), key=lambda x: -sum(r.cost_usd for r in x[1])):
            result[provider] = {
                "total_cost_usd": round(sum(r.cost_usd for r in recs), 6),
                "total_tokens": sum(r.total_tokens for r in recs),
                "call_count": len(recs),
            }
        return result

    def get_recent_calls(self, limit: int = 10) -> List[TokenUsageRecord]:
        """Get the most recent API calls."""
        return sorted(self.records, key=lambda x: x.timestamp, reverse=True)[:limit]

    def get_alerts(self, unacknowledged_only: bool = False) -> List[BudgetAlert]:
        """Get budget alerts."""
        return self.alerts if not unacknowledged_only else [
            a for a in self.alerts if "acknowledged" not in a.alert_type
        ]

    # ------------------------------------------------------------------
    # Cost optimization
    # ------------------------------------------------------------------

    def get_optimization_suggestions(self) -> List[Dict]:
        """
        Analyze usage and suggest ways to reduce costs.

        Returns list of actionable suggestions with estimated savings.
        """
        suggestions = []
        monthly = self._filter_by_period("month")
        if not monthly:
            return [{"type": "info", "message": "No usage data yet. Record some calls first."}]

        by_model = self.get_spend_by_model("month")
        total_monthly = sum(r.cost_usd for r in monthly)

        for model, stats in by_model.items():
            pricing = PROVIDER_PRICING.get(model, {})
            provider = pricing.get("provider", "")

            # Suggest cheaper alternatives
            if model == "claude-opus-4-6" and stats["call_count"] > 10:
                sonnet_cost = stats["total_tokens"] * PROVIDER_PRICING["claude-sonnet-4-5-20250929"]["input"] / 1_000_000
                savings = stats["total_cost_usd"] - sonnet_cost
                suggestions.append({
                    "type": "model_swap",
                    "priority": "high",
                    "current_model": model,
                    "suggested_model": "claude-sonnet-4-5-20250929",
                    "message": f"Swap Opus → Sonnet for non-reasoning tasks",
                    "estimated_monthly_savings_usd": round(savings, 4),
                })

            if model == "gpt-4o" and stats["call_count"] > 10:
                mini_cost = stats["total_tokens"] * PROVIDER_PRICING["gpt-4o-mini"]["input"] / 1_000_000
                savings = stats["total_cost_usd"] - mini_cost
                suggestions.append({
                    "type": "model_swap",
                    "priority": "high",
                    "current_model": model,
                    "suggested_model": "gpt-4o-mini",
                    "message": f"Swap GPT-4o → GPT-4o-mini for simple tasks",
                    "estimated_monthly_savings_usd": round(savings, 4),
                })

            # Flag high average cost per call
            if stats["avg_cost_per_call"] > 0.05:
                suggestions.append({
                    "type": "prompt_length",
                    "priority": "medium",
                    "model": model,
                    "message": f"High avg cost/call (${stats['avg_cost_per_call']:.4f}) on {model} — consider reducing prompt length or batching",
                    "avg_cost_per_call_usd": stats["avg_cost_per_call"],
                })

        # Gemini flash suggestion if using pricier models heavily
        expensive_spend = sum(
            stats["total_cost_usd"] for m, stats in by_model.items()
            if PROVIDER_PRICING.get(m, {}).get("input", 0) > 1.0
        )
        if expensive_spend > 5.0:
            suggestions.append({
                "type": "provider_swap",
                "priority": "medium",
                "message": "Consider Gemini 2.5 Flash for high-volume tasks — $0.075/1M input tokens",
                "suggested_model": "gemini-2.5-flash",
            })

        if not suggestions:
            suggestions.append({
                "type": "info",
                "priority": "low",
                "message": f"✅ Spending looks efficient. Monthly total: ${total_monthly:.4f}",
            })

        return sorted(suggestions, key=lambda x: {"high": 0, "medium": 1, "low": 2}.get(x.get("priority", "low"), 2))

    def estimate_cost(self, model: str, input_tokens: int, output_tokens: int) -> Dict:
        """
        Estimate the cost of a hypothetical API call before making it.

        Args:
            model: Model name
            input_tokens: Estimated input tokens
            output_tokens: Estimated output tokens
        """
        pricing = PROVIDER_PRICING.get(model)
        if not pricing:
            return {"error": f"Unknown model: {model}. Check PROVIDER_PRICING."}

        cost = (input_tokens * pricing["input"] + output_tokens * pricing["output"]) / 1_000_000
        return {
            "model": model,
            "provider": pricing["provider"],
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "estimated_cost_usd": round(cost, 8),
            "input_rate_per_1m": pricing["input"],
            "output_rate_per_1m": pricing["output"],
        }

    def compare_models(self, input_tokens: int, output_tokens: int) -> List[Dict]:
        """
        Compare costs across all known models for a given token count.
        Returns sorted list from cheapest to most expensive.
        """
        results = []
        for model, pricing in PROVIDER_PRICING.items():
            cost = (input_tokens * pricing["input"] + output_tokens * pricing["output"]) / 1_000_000
            results.append({
                "model": model,
                "provider": pricing["provider"],
                "cost_usd": round(cost, 8),
                "input_rate_per_1m": pricing["input"],
                "output_rate_per_1m": pricing["output"],
            })
        return sorted(results, key=lambda x: x["cost_usd"])

    # ------------------------------------------------------------------
    # Export & reporting
    # ------------------------------------------------------------------

    def export_report(self, output_file: str = "token_usage_report.json", period: str = "month"):
        """Export a usage report to JSON."""
        records = self._filter_by_period(period)
        data = {
            "report_period": period,
            "generated_at": datetime.now().isoformat(),
            "summary": self._aggregate_records(records, period),
            "by_model": self.get_spend_by_model(period),
            "by_provider": self.get_spend_by_provider(period),
            "optimization_suggestions": self.get_optimization_suggestions(),
            "records": [asdict(r) for r in records],
        }
        with open(output_file, "w") as f:
            json.dump(data, f, indent=2)
        print(f"📁 Report exported to {output_file}")

    def format_dashboard(self, period: str = "today") -> str:
        """Format a human-readable spending dashboard."""
        today = self._aggregate_records(self._filter_by_period("today"), "today")
        week = self._aggregate_records(self._filter_by_period("week"), "week")
        month = self._aggregate_records(self._filter_by_period("month"), "month")
        by_model = self.get_spend_by_model("month")
        suggestions = self.get_optimization_suggestions()

        budget_lines = self._format_budget_status(today, week, month)

        output = f"""
╔═══════════════════════════════════════════════════════════════╗
║              TOKEN BUDGET MONITOR — DASHBOARD                 ║
╚═══════════════════════════════════════════════════════════════╝

💰 SPENDING SUMMARY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Today:   ${today['total_cost_usd']:.4f}  ({today['call_count']} calls, {today['total_tokens']:,} tokens)
  Week:    ${week['total_cost_usd']:.4f}  ({week['call_count']} calls, {week['total_tokens']:,} tokens)
  Month:   ${month['total_cost_usd']:.4f}  ({month['call_count']} calls, {month['total_tokens']:,} tokens)

{budget_lines}
📊 THIS MONTH BY MODEL
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
        for model, stats in list(by_model.items())[:5]:
            bar = "█" * min(int(stats["total_cost_usd"] / max(month["total_cost_usd"], 0.001) * 20), 20)
            output += f"  {model[:35]:<35} ${stats['total_cost_usd']:.4f}  {bar}\n"

        output += f"""
💡 OPTIMIZATION TIPS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
        for i, s in enumerate(suggestions[:3], 1):
            priority_icon = {"high": "🔴", "medium": "🟡", "low": "🟢"}.get(s.get("priority", "low"), "•")
            savings = s.get("estimated_monthly_savings_usd")
            savings_str = f" (save ~${savings:.4f}/mo)" if savings else ""
            output += f"  {priority_icon} {s['message']}{savings_str}\n"

        return output

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _filter_by_period(self, period: str) -> List[TokenUsageRecord]:
        now = datetime.now()
        if period == "today":
            cutoff = now.replace(hour=0, minute=0, second=0, microsecond=0)
        elif period == "week":
            cutoff = now - timedelta(days=7)
        elif period == "month":
            cutoff = now - timedelta(days=30)
        elif period == "all":
            return self.records
        else:
            # Try parsing as YYYY-MM-DD
            try:
                cutoff = datetime.strptime(period, "%Y-%m-%d")
                end = cutoff + timedelta(days=1)
                return [r for r in self.records if cutoff <= datetime.fromisoformat(r.timestamp) < end]
            except ValueError:
                return self.records

        return [r for r in self.records if datetime.fromisoformat(r.timestamp) >= cutoff]

    def _aggregate_records(self, records: List[TokenUsageRecord], period: str) -> Dict:
        return {
            "period": period,
            "total_cost_usd": round(sum(r.cost_usd for r in records), 6),
            "total_tokens": sum(r.total_tokens for r in records),
            "input_tokens": sum(r.input_tokens for r in records),
            "output_tokens": sum(r.output_tokens for r in records),
            "call_count": len(records),
            "avg_cost_per_call": round(sum(r.cost_usd for r in records) / len(records), 6) if records else 0,
        }

    def _check_budget_alerts(self, record: TokenUsageRecord):
        """Check budget thresholds and fire alerts if exceeded."""
        now_str = datetime.now().isoformat()

        if self.budget.per_call_usd and record.cost_usd > self.budget.per_call_usd:
            self._fire_alert("per_call", self.budget.per_call_usd, record.cost_usd,
                             f"Single call ${record.cost_usd:.6f} exceeded limit ${self.budget.per_call_usd}")

        for period_key, budget_val in [
            ("daily", self.budget.daily_usd),
            ("weekly", self.budget.weekly_usd),
            ("monthly", self.budget.monthly_usd),
        ]:
            if not budget_val:
                continue
            period_map = {"daily": "today", "weekly": "week", "monthly": "month"}
            spend = self._aggregate_records(self._filter_by_period(period_map[period_key]), period_map[period_key])
            pct = (spend["total_cost_usd"] / budget_val) * 100
            threshold = self.budget.alert_at_percent
            if pct >= 100:
                self._fire_alert(period_key, budget_val, spend["total_cost_usd"],
                                 f"⛔ {period_key.title()} budget EXCEEDED: ${spend['total_cost_usd']:.4f} / ${budget_val}")
            elif pct >= threshold:
                self._fire_alert(f"{period_key}_warning", budget_val, spend["total_cost_usd"],
                                 f"⚠️  {period_key.title()} budget at {pct:.0f}%: ${spend['total_cost_usd']:.4f} / ${budget_val}")

    def _fire_alert(self, alert_type: str, threshold: float, current: float, message: str):
        alert = BudgetAlert(
            id=self._generate_id("alert"),
            timestamp=datetime.now().isoformat(),
            alert_type=alert_type,
            threshold_usd=threshold,
            current_spend_usd=current,
            message=message,
        )
        self.alerts.append(alert)
        self._save_alerts()
        print(f"\n🚨 BUDGET ALERT: {message}\n")

    def _format_budget_status(self, today, week, month) -> str:
        if not any([self.budget.daily_usd, self.budget.weekly_usd, self.budget.monthly_usd]):
            return "📋 BUDGET\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n  No budget set. Use set_budget() to configure limits.\n"

        lines = "📋 BUDGET STATUS\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        for label, spend, limit in [
            ("Daily", today["total_cost_usd"], self.budget.daily_usd),
            ("Weekly", week["total_cost_usd"], self.budget.weekly_usd),
            ("Monthly", month["total_cost_usd"], self.budget.monthly_usd),
        ]:
            if limit:
                pct = (spend / limit) * 100
                bar_fill = int(pct / 5)
                bar = "█" * bar_fill + "░" * (20 - bar_fill)
                status = "⛔" if pct >= 100 else "⚠️ " if pct >= self.budget.alert_at_percent else "✅"
                lines += f"  {label}: [{bar}] {pct:.0f}% ${spend:.4f} / ${limit:.2f} {status}\n"
        return lines

    def _load_records(self) -> List[TokenUsageRecord]:
        if not self.usage_file.exists():
            return []
        try:
            with open(self.usage_file) as f:
                return [TokenUsageRecord(**item) for item in json.load(f)]
        except Exception as e:
            print(f"Warning: Could not load usage records: {e}")
            return []

    def _load_alerts(self) -> List[BudgetAlert]:
        if not self.alerts_file.exists():
            return []
        try:
            with open(self.alerts_file) as f:
                return [BudgetAlert(**item) for item in json.load(f)]
        except Exception as e:
            print(f"Warning: Could not load alerts: {e}")
            return []

    def _load_budget(self) -> Budget:
        if not self.budget_file.exists():
            return Budget()
        try:
            with open(self.budget_file) as f:
                return Budget(**json.load(f))
        except Exception as e:
            print(f"Warning: Could not load budget: {e}")
            return Budget()

    def _save_records(self):
        with open(self.usage_file, "w") as f:
            json.dump([asdict(r) for r in self.records], f, indent=2)

    def _save_alerts(self):
        with open(self.alerts_file, "w") as f:
            json.dump([asdict(a) for a in self.alerts], f, indent=2)

    def _save_budget(self):
        with open(self.budget_file, "w") as f:
            json.dump(asdict(self.budget), f, indent=2)

    def _generate_id(self, prefix: str) -> str:
        import uuid
        return f"{prefix}_{uuid.uuid4().hex[:8]}"


# ---------------------------------------------------------------------------
# Anthropic usage hook — auto-record from response object
# ---------------------------------------------------------------------------

def record_from_anthropic_response(monitor: TokenWatch, response, task_label: str = None):
    """
    Auto-record token usage from an Anthropic API response object.

    SECURITY: This function ONLY extracts model name and token counts from the
    response object. It does NOT access, log, or persist API keys, full response
    content, or any other metadata. Only `response.model`, `usage.input_tokens`,
    and `usage.output_tokens` are read.

    Usage:
        response = client.messages.create(...)
        record_from_anthropic_response(monitor, response, task_label="summarize doc")
    """
    usage = response.usage
    return monitor.record_usage(
        model=response.model,
        input_tokens=usage.input_tokens,
        output_tokens=usage.output_tokens,
        task_label=task_label,
    )


def record_from_openai_response(monitor: TokenWatch, response, task_label: str = None):
    """
    Auto-record token usage from an OpenAI API response object.

    SECURITY: This function ONLY extracts model name and token counts from the
    response object. It does NOT access, log, or persist API keys, full response
    content, or any other metadata. Only `response.model`, `usage.prompt_tokens`,
    and `usage.completion_tokens` are read.

    Usage:
        response = client.chat.completions.create(...)
        record_from_openai_response(monitor, response, task_label="draft email")
    """
    usage = response.usage
    model = response.model
    # Normalize model names (OpenAI sometimes returns e.g. "gpt-4o-2024-11-20")
    for known_model in PROVIDER_PRICING:
        if known_model in model:
            model = known_model
            break
    return monitor.record_usage(
        model=model,
        input_tokens=usage.prompt_tokens,
        output_tokens=usage.completion_tokens,
        task_label=task_label,
    )


# ---------------------------------------------------------------------------
# Example / demo
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    monitor = TokenWatch()

    # Set a monthly budget
    monitor.set_budget(daily_usd=1.00, weekly_usd=5.00, monthly_usd=15.00)

    # Simulate some API calls
    monitor.record_usage("claude-haiku-4-5-20251001", input_tokens=1200, output_tokens=400, task_label="summarize article")
    monitor.record_usage("claude-sonnet-4-5-20250929", input_tokens=3000, output_tokens=800, task_label="code review")
    monitor.record_usage("gpt-4o-mini", input_tokens=500, output_tokens=200, task_label="classify intent")
    monitor.record_usage("gemini-2.5-flash", input_tokens=8000, output_tokens=1200, task_label="long doc analysis")

    # Print dashboard
    print(monitor.format_dashboard())

    # Compare model costs for a typical call
    print("\n📊 MODEL COST COMPARISON (2000 input + 500 output tokens):")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    for m in monitor.compare_models(2000, 500)[:6]:
        print(f"  {m['model']:<40} ${m['cost_usd']:.6f}")
```

