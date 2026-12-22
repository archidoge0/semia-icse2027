---
name: freeride-opencode
description: Configure and optimize OpenCode Zen free models with smart fallbacks for subtasks, heartbeat, and cron jobs. Use when setting up cost-effective AI model routing with automatic failover between free models.
version: 1.2.0
---

# Freeride OpenCode

Configure OpenCode Zen free models with intelligent fallbacks to optimize costs while maintaining reliability.

> **⚠️ Important:** To use this skill, you need **two API keys**:
> 1. **OpenCode Zen API key** - For OpenCode free models (MiniMax M2.1, Kimi K2.5, GLM 4.7, GPT 5 Nano)
> 2. **OpenRouter API key** - For OpenRouter free models (Trinity Large and other OpenRouter providers)
>
> Configure both keys in your OpenCode/Zen settings before applying these configurations.

## Quick Start

Apply optimal free model configuration with provider diversification:

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "opencode/minimax-m2.1-free",
        "fallbacks": [
          "openrouter/arcee-ai/trinity-large-preview:free",
          "opencode/kimi-k2.5-free"
        ]
      },
      "heartbeat": {
        "model": "opencode/glm-4.7-free"
      },
      "subagents": {
        "model": "opencode/kimi-k2.5-free"
      }
    }
  }
}
```

## 🔑 API Keys Required

This skill uses models from **two different providers**, so you need both API keys configured:

### 1. OpenCode Zen API Key
**Required for:**
- `opencode/minimax-m2.1-free`
- `opencode/kimi-k2.5-free`
- `opencode/glm-4.7-free`
- `opencode/gpt-5-nano`

**Where to get:** Sign up at [OpenCode Zen](https://opencode.ai) and generate an API key.

### 2. OpenRouter API Key
**Required for:**
- `openrouter/arcee-ai/trinity-large-preview:free`
- Any other OpenRouter free models you add

**Where to get:** Sign up at [OpenRouter.ai](https://openrouter.ai) and generate an API key.

### Configuration

Add both keys to your OpenCode configuration:

```json
{
  "providers": {
    "opencode": {
      "api_key": "YOUR_OPENCODE_ZEN_API_KEY"
    },
    "openrouter": {
      "api_key": "YOUR_OPENROUTER_API_KEY"
    }
  }
}
```

### Fallback Behavior by Provider

- If **OpenCode models** fail → tries next OpenCode fallback or OpenRouter model
- If **OpenRouter models** fail → tries next OpenRouter or OpenCode fallback
- Configure both providers for maximum reliability

## Model Selection Guide

See [models.md](models.md) for detailed model comparisons, capabilities, and provider information.

| Task Type | Recommended Model | Rationale |
|-----------|------------------|-----------|
| **Primary/General** | MiniMax M2.1 Free | Best free model capability |
| **Fallback 1** | Trinity Large Free | Different provider (OpenRouter) for rate limit resilience |
| **Fallback 2** | Kimi K2.5 Free | General purpose, balance |
| **Heartbeat** | GLM 4.7 Free | Multilingual, cost-effective for frequent checks |
| **Subtasks/Subagents** | Kimi K2.5 Free | Balanced capability for secondary tasks |

### Free Models Available

| Model | ID | Best For |
|-------|-----|----------|
| **MiniMax M2.1 Free** | `opencode/minimax-m2.1-free` | Complex reasoning, coding (Primary) |
| **Trinity Large Free** | `openrouter/arcee-ai/trinity-large-preview:free` | High-quality OpenRouter option (Fallback 1) |
| **Kimi K2.5 Free** | `opencode/kimi-k2.5-free` | General purpose, balance (Fallback 2) |

## Fallback Strategy

### Provider Diversification (v1.2.0)

This version implements **provider diversification** to maximize resilience against rate limits and service disruptions:

```json
"fallbacks": [
  "openrouter/arcee-ai/trinity-large-preview:free",  // Different provider (OpenRouter)
  "opencode/kimi-k2.5-free"                           // Same provider as primary (OpenCode)
]
```

**Why Provider Diversification Matters:**
- **Rate limit isolation:** If OpenCode experiences rate limits, OpenRouter models remain available (and vice versa)
- **First fallback from different provider:** Trinity Large on OpenRouter ensures continuity even if all OpenCode models are rate-limited
- **Maximum resilience:** By spreading across providers, you avoid a single point of failure

**Fallback triggers:**
- Rate limits exceeded
- Auth failures
- Timeouts
- Provider unavailability

### Fallback Behavior by Provider

- If **OpenCode models** fail → tries OpenRouter fallback first (Trinity Large), then back to OpenCode (Kimi)
- If **OpenRouter model** fails → tries OpenCode fallback (Kimi)
- This cross-provider approach ensures at least one model is usually available

## Per-Task Configuration

### Heartbeat (Every 30 min)

```json
"heartbeat": {
  "every": "30m",
  "model": "opencode/gpt-5-nano"
}
```

Use the cheapest model for frequent, lightweight checks.

### Subtasks/Subagents

```json
"subagents": {
  "model": "opencode/kimi-k2.5-free"
}
```

Good balance for secondary tasks that need reasonable capability.

### Complete Example

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "opencode/minimax-m2.1-free",
        "fallbacks": [
          "openrouter/arcee-ai/trinity-large-preview:free",
          "opencode/kimi-k2.5-free"
        ]
      },
      "models": {
        "opencode/minimax-m2.1-free": { "alias": "MiniMax M2.1" },
        "opencode/kimi-k2.5-free": { "alias": "Kimi K2.5" },
        "openrouter/arcee-ai/trinity-large-preview:free": { "alias": "Trinity Large" }
      },
      "heartbeat": {
        "every": "30m",
        "model": "opencode/glm-4.7-free"
      },
      "subagents": {
        "model": "opencode/kimi-k2.5-free"
      }
    }
  }
}
```

## Applying Configuration

Use OpenClaw CLI:

```bash
openclaw config.patch --raw '{
  "agents": {
    "defaults": {
      "model": {
        "primary": "opencode/minimax-m2.1-free",
        "fallbacks": ["openrouter/arcee-ai/trinity-large-preview:free", "opencode/kimi-k2.5-free"]
      },
      "heartbeat": { "model": "opencode/glm-4.7-free" },
      "subagents": { "model": "opencode/kimi-k2.5-free" }
    }
  }
}'
```

## Best Practices

1. **Provider diversification** - Always have your first fallback from a different provider (e.g., OpenRouter) to avoid rate limits affecting all models
2. **Keep fallbacks minimal** - 2-3 well-chosen fallbacks are better than many
3. **Match model to task** - Don't use MiniMax for simple checks
4. **Test fallback order** - Put more capable models first, with provider diversification
5. **Monitor usage** - Track which models get used most

## Troubleshooting

**Authentication errors (401/403)?**
- Check that you have **both** API keys configured:
  - OpenCode Zen API key for OpenCode models
  - OpenRouter API key for Trinity Large and OpenRouter models
- Verify keys are valid and have not expired

**Rate limits still occurring?**
- Add provider diversification (ensure first fallback is from different provider)
- Consider reducing heartbeat frequency

**Responses too slow?**
- Move GPT 5 Nano higher in fallback chain
- Use simpler model for subtasks

**Model not available?**
- Check model ID format: `opencode/model-id-free` or `openrouter/provider/model:free`
- Verify model is still free (check [models.md](models.md))
- Ensure you have the correct API key for the provider

**OpenRouter models not working?**
- Verify OpenRouter API key is configured
- Check OpenRouter account has credits/access
- Some models may have additional access requirements

## References

### [models.md](models.md)
Complete reference of all free models with capabilities, providers, performance comparisons, and error handling.

### [templates.md](templates.md)
Ready-to-use configuration templates for different use cases (minimal, complete, cost-optimized, performance-optimized).

### [examples/usage.md](examples/usage.md)
Practical examples showing how to use this skill in real scenarios.

## [Additional Markdown]

### PLAN.md

# Plan: Add arcee-ai/trinity-large-preview:free Fallback

## Objective
Update freeride-opencode skill (v1.0.0 → v1.1.0) to include arcee-ai/trinity-large-preview:free via OpenRouter as an additional fallback option.

## Steps

### Step 1: Update SKILL.md
- [ ] Bump version from 1.0.0 to 1.1.0
- [ ] Add Trinity Large to Quick Start JSON example
- [ ] Add Trinity Large to Model Selection Guide table
- [ ] Add Trinity Large to Free Models Available table
- [ ] Update Fallback Strategy section with new fallback order
- [ ] Update Complete Example JSON
- [ ] Update Best Practices section if needed

### Step 2: Update references/models.md
- [ ] Add new "Trinity Large Free" section with model details
- [ ] Update Provider Information section (add OpenRouter)
- [ ] Update Rate Limits by Model table
- [ ] Update Performance Comparison table
- [ ] Update Configuration Tips examples
- [ ] Update Model Aliases section
- [ ] Update Migration section (add Trinity mention)

### Step 3: Update references/templates.md
- [ ] Update Minimal Template fallback chain
- [ ] Update Complete Template fallback chain
- [ ] Add new template variant (Trinity-Focused) - optional
- [ ] Update Verifying Configuration section
- [ ] Update Resetting to Defaults section if needed

### Step 4: Version Bump & Publish
- [ ] Update version in SKILL.md header (already done in Step 1)
- [ ] Validate all JSON examples are syntactically correct
- [ ] Update any internal version references
- [ ] Document changes in memory/today's file

## Validation
- All JSON examples parse correctly
- Model IDs follow existing pattern (`openrouter/provider/model:free`)
- Documentation is consistent with existing style
- Backward compatibility maintained

## Estimated Time
- Step 1: 10 minutes
- Step 2: 15 minutes
- Step 3: 10 minutes
- Step 4: 5 minutes
- **Total: ~40 minutes**

## Rollback Plan
If issues arise:
1. Revert SKILL.md to v1.0.0
2. Revert models.md to remove Trinity Large entry
3. Revert templates.md fallback chains
4. No configuration files need changes (skill is documentation-only)

### README.md

# Freeride OpenCode Skill

> ⚠️ **Para funcionar, são necessárias duas API keys:**
> - **OpenCode Zen API key** - Para modelos OpenCode (MiniMax M2.1, Kimi K2.5, GLM 4.7, GPT 5 Nano)
> - **OpenRouter API key** - Para modelos OpenRouter (Trinity Large e outros)

## Descrição

Configure modelos free do OpenCode Zen com fallbacks inteligentes para otimizar custos mantendo confiabilidade.

## Quick Start

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "opencode/minimax-m2.1-free",
        "fallbacks": [
          "openrouter/arcee-ai/trinity-large-preview:free",
          "opencode/kimi-k2.5-free"
        ]
      }
    }
  }
}
```

## Documentação Completa

Veja [SKILL.md](SKILL.md) para documentação detalhada.

## Modelos Disponíveis

| Modelo | Provider | ID | Posição |
|--------|----------|-----|---------|
| MiniMax M2.1 | OpenCode | `opencode/minimax-m2.1-free` | Primary |
| Trinity Large | OpenRouter | `openrouter/arcee-ai/trinity-large-preview:free` | Fallback 1 |
| Kimi K2.5 | OpenCode | `opencode/kimi-k2.5-free` | Fallback 2 |

## Versão

1.2.0

### SPECIFICATION.md

# Specification: Add arcee-ai/trinity-large-preview:free Fallback

## Overview
Update the freeride-opencode skill to add `arcee-ai/trinity-large-preview:free` via OpenRouter as an additional fallback option.

## Changes Summary
- **New Model**: arcee-ai/trinity-large-preview:free (via OpenRouter)
- **Model ID**: `openrouter/arcee-ai/trinity-large-preview:free`
- **Position**: Added as second fallback option (after Kimi K2.5 Free, before GLM 4.7 Free)
- **Version**: Bump from 1.0.0 to 1.1.0

## Model Details
- **Provider**: OpenRouter
- **Model**: arcee-ai/trinity-large-preview
- **Tier**: Free
- **Best for**: Complex reasoning, coding tasks, multi-step workflows
- **Strengths**: Additional high-quality option from different provider (OpenRouter)

## Configuration Changes

### Updated Fallback Chain
```json
"fallbacks": [
  "opencode/kimi-k2.5-free",                                    // 2nd priority (high capability)
  "openrouter/arcee-ai/trinity-large-preview:free",             // NEW: 3rd priority
  "opencode/glm-4.7-free",                                       // 4th priority (multilingual)
  "opencode/gpt-5-nano"                                          // 5th priority (fastest/cheapest)
]
```

### Updated Model Aliases
```json
"models": {
  "opencode/minimax-m2.1-free": { "alias": "MiniMax M2.1" },
  "opencode/kimi-k2.5-free": { "alias": "Kimi K2.5" },
  "openrouter/arcee-ai/trinity-large-preview:free": { "alias": "Trinity Large" },
  "opencode/glm-4.7-free": {},
  "opencode/gpt-5-nano": {}
}
```

## Files to Update
1. **SKILL.md**: Update version, documentation, examples, and model table
2. **references/models.md**: Add new model entry with details
3. **references/templates.md**: Update fallback chains in all templates

## Priority Rationale
1. MiniMax M2.1 Free - Best overall free model
2. Kimi K2.5 Free - Strong alternative
3. **Trinity Large (NEW)** - New high-quality OpenRouter option
4. GLM 4.7 Free - Multilingual/alternative provider
5. GPT 5 Nano - Fastest, cheapest fallback

## Backward Compatibility
- Existing configurations without the new model will continue to work
- New installations get enhanced fallback coverage
- No breaking changes to API or configuration structure

### TASKS.md

# Tasks: Implement arcee-ai/trinity-large-preview:free Fallback

## Task Checklist

### Phase 1: Update SKILL.md
- [ ] **T1.1**: Update version header: `version: 1.1.0`
- [ ] **T1.2**: Update Quick Start JSON example with new fallback
- [ ] **T1.3**: Add Trinity Large to Model Selection Guide table
- [ ] **T1.4**: Add Trinity Large to Free Models Available table
- [ ] **T1.5**: Update Fallback Strategy section with new order
- [ ] **T1.6**: Update Complete Example JSON with Trinity Large

### Phase 2: Update references/models.md
- [ ] **T2.1**: Add "### Trinity Large Free" section with full details
- [ ] **T2.2**: Add OpenRouter to Provider Information section
- [ ] **T2.3**: Update Rate Limits by Model table (add Trinity row)
- [ ] **T2.4**: Update Performance Comparison table (add Trinity row)
- [ ] **T2.5**: Update Configuration Tips examples with Trinity
- [ ] **T2.6**: Update Model Aliases section with Trinity entry

### Phase 3: Update references/templates.md
- [ ] **T3.1**: Update Minimal Template fallback chain
- [ ] **T3.2**: Update Complete Template fallback chain
- [ ] **T3.3**: Update Verifying Configuration section

### Phase 4: Finalize
- [ ] **T4.1**: Validate all JSON examples
- [ ] **T4.2**: Update memory file with changes summary
- [ ] **T4.3**: Final review of all modifications

---

## Implementation Details

### Model ID Format
```
openrouter/arcee-ai/trinity-large-preview:free
```

### Alias
```
Trinity Large
```

### Updated Fallback Order (by priority)
1. opencode/minimax-m2.1-free (Primary)
2. opencode/kimi-k2.5-free (Fallback 1)
3. openrouter/arcee-ai/trinity-large-preview:free ← NEW
4. opencode/glm-4.7-free
5. opencode/gpt-5-nano

### Files Modified
- `/root/.openclaw/workspace/skills/freeride-opencode/SKILL.md`
- `/root/.openclaw/workspace/skills/freeride-opencode/references/models.md`
- `/root/.openclaw/workspace/skills/freeride-opencode/references/templates.md`

### examples/usage.md

# Usage Examples

## Example 1: Initial Setup

**User Request:**
> "I want to configure my OpenClaw to use free models from OpenCode Zen"

**Response:**
I'll configure optimal free model fallbacks for you:

```bash
# Apply the configuration
openclaw config.patch --raw '{
  "agents": {
    "defaults": {
      "model": {
        "primary": "opencode/minimax-m2.1-free",
        "fallbacks": [
          "opencode/kimi-k2.5-free",
          "opencode/glm-4.7-free",
          "opencode/gpt-5-nano"
        ]
      },
      "models": {
        "opencode/minimax-m2.1-free": { "alias": "MiniMax M2.1" },
        "opencode/kimi-k2.5-free": { "alias": "Kimi K2.5" },
        "opencode/glm-4.7-free": {},
        "opencode/gpt-5-nano": {}
      }
    }
  }
}'
```

## Example 2: Optimizing for Subtasks

**User Request:**
> "My subtasks are slow and expensive. How can I use a cheaper model?"

**Response:**
Let's switch subtasks to GPT 5 Nano for faster, cheaper processing:

```json
{
  "agents": {
    "defaults": {
      "subagents": {
        "model": "opencode/gpt-5-nano"
      }
    }
  }
}
```

**Apply:**
```bash
openclaw config.patch --raw '{"agents":{"defaults":{"subagents":{"model":"opencode/gpt-5-nano"}}}}'
```

## Example 3: Reducing Heartbeat Costs

**User Request:**
> "I have heartbeat running every 5 minutes and it's costing too much"

**Response:**
Let's use GPT 5 Nano for heartbeat and increase interval to 30 minutes:

```json
{
  "agents": {
    "defaults": {
      "heartbeat": {
        "every": "30m",
        "model": "opencode/gpt-5-nano"
      }
    }
  }
}
```

## Example 4: Custom Fallback Chain

**User Request:**
> "I want to prioritize Kimi over MiniMax as my primary"

**Response:**
Here's the configuration with Kimi as primary:

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "opencode/kimi-k2.5-free",
        "fallbacks": [
          "opencode/minimax-m2.1-free",
          "opencode/glm-4.7-free"
        ]
      }
    }
  }
}
```

## Example 5: Adding a New Fallback

**User Request:**
> "How do I add another model to my fallback chain?"

**Response:**
Just add it to the fallbacks array:

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "opencode/minimax-m2.1-free",
        "fallbacks": [
          "opencode/kimi-k2.5-free",
          "opencode/glm-4.7-free",
          "opencode/gpt-5-nano",
          "opencode/new-model-free"  // New fallback
        ]
      }
    }
  }
}
```

## Example 6: Checking Current Configuration

**User Request:**
> "What models am I currently using?"

**Response:**
Let me check your configuration:

```bash
openclaw config.get | jq '.agents.defaults.model'
```

**Output:**
```json
{
  "primary": "opencode/minimax-m2.1-free",
  "fallbacks": [
    "opencode/kimi-k2.5-free",
    "opencode/glm-4.7-free",
    "opencode/gpt-5-nano"
  ]
}
```

## Example 7: Switching from OpenRouter FreeRide

**User Request:**
> "I'm coming from the OpenRouter FreeRide skill. How do I switch?"

**Response:**
Your OpenRouter config:
```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "openrouter/qwen/qwen3-coder:free",
        "fallbacks": ["openrouter/free:free"]
      }
    }
  }
}
```

Switch to OpenCode Zen:
```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "opencode/minimax-m2.1-free",
        "fallbacks": [
          "opencode/kimi-k2.5-free",
          "opencode/glm-4.7-free",
          "opencode/gpt-5-nano"
        ]
      }
    }
  }
}
```

**Benefits:**
- No separate API key needed
- More free model options
- Direct provider access
- Better fallbacks

## Example 8: Troubleshooting Rate Limits

**User Request:**
> "I'm hitting rate limits on all my fallbacks"

**Response:**
Let's add more fallbacks and check availability:

```bash
# Check available free models
opencode models | grep -E "opencode/.*-free"
```

**Expand fallback chain:**
```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "opencode/minimax-m2.1-free",
        "fallbacks": [
          "opencode/kimi-k2.5-free",
          "opencode/glm-4.7-free",
          "opencode/gpt-5-nano",
          "openrouter/free:free"  // Fallback to OpenRouter
        ]
      }
    }
  }
}
```

## Example 9: Performance Testing

**User Request:**
> "I want to test which free model is fastest for simple tasks"

**Response:**
Let's benchmark the models:

```bash
# Test each model
echo "Testing MiniMax M2.1..."
time opencode run "What is 2+2?" --model opencode/minimax-m2.1-free

echo "Testing Kimi K2.5..."
time opencode run "What is 2+2?" --model opencode/kimi-k2.5-free

echo "Testing GPT 5 Nano..."
time opencode run "What is 2+2?" --model opencode/gpt-5-nano
```

## Example 10: Complete Production Configuration

**User Request:**
> "Give me a production-ready configuration"

**Response:**
Here's a complete, optimized configuration:

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "opencode/minimax-m2.1-free",
        "fallbacks": [
          "opencode/kimi-k2.5-free",
          "opencode/glm-4.7-free",
          "opencode/gpt-5-nano"
        ]
      },
      "models": {
        "opencode/minimax-m2.1-free": { "alias": "MiniMax M2.1" },
        "opencode/kimi-k2.5-free": { "alias": "Kimi K2.5" },
        "opencode/glm-4.7-free": { "alias": "GLM 4.7" },
        "opencode/gpt-5-nano": { "alias": "GPT Nano" }
      },
      "heartbeat": {
        "every": "30m",
        "model": "opencode/gpt-5-nano"
      },
      "subagents": {
        "model": "opencode/kimi-k2.5-free"
      },
      "maxConcurrent": 4,
      "compaction": {
        "mode": "safeguard"
      }
    }
  }
}
```

**Features:**
- Best free model as primary
- Three fallback options
- Cheap heartbeat (30 min interval)
- Balanced subtasks model
- Aliases for all models
- Concurrency limits
- Context compaction enabled

### references/models.md

# OpenCode Zen Free Models Reference

> **⚠️ API Keys Required:**
> - **OpenCode models:** Requires OpenCode Zen API key
> - **OpenRouter models:** Requires OpenRouter API key
>
> Configure both keys in your OpenCode settings for full fallback coverage.

## Complete Model List

### MiniMax M2.1 Free (Primary)
- **ID:** `opencode/minimax-m2.1-free`
- **Provider:** MiniMax (via OpenCode)
- **Best for:** Complex coding tasks, reasoning, multi-step workflows
- **Context:** Large context window
- **Strengths:** Strong coding capability, good reasoning

### Trinity Large Free (Fallback 1 - Different Provider)
- **ID:** `openrouter/arcee-ai/trinity-large-preview:free`
- **Provider:** Arcee AI (via OpenRouter)
- **Best for:** Complex reasoning, coding, multi-step workflows
- **Context:** Large context window
- **Strengths:** High-quality model, **different provider** for rate limit resilience
- **Why Fallback 1:** Being on OpenRouter, this model remains available when OpenCode models are rate-limited

### Kimi K2.5 Free (Fallback 2)
- **ID:** `opencode/kimi-k2.5-free`
- **Provider:** Moonshot AI (Kimi) (via OpenCode)
- **Best for:** General purpose, balanced performance
- **Context:** Large context window
- **Strengths:** Good all-around model, reliable responses

### GLM 4.7 Free
- **ID:** `opencode/glm-4.7-free`
- **Provider:** Zhipu AI (GLM)
- **Best for:** Multilingual tasks, alternative provider fallback
- **Context:** Medium-large context
- **Strengths:** Multilingual support, different provider ecosystem

### GPT 5 Nano
- **ID:** `opencode/gpt-5-nano`
- **Provider:** OpenAI
- **Best for:** Simple tasks, high-frequency operations, quick checks
- **Context:** Smaller context window
- **Strengths:** Fastest responses, lowest cost

## Provider Information

### OpenCode (MiniMax, Moonshot AI/Kimi)
- Primary provider for free models
- Requires OpenCode Zen API key
- Models: MiniMax M2.1, Kimi K2.5

### OpenRouter (Arcee AI/Trinity Large)
- **Different provider** from OpenCode
- Aggregation platform with multiple model providers
- Trinity Large: Arcee AI's large language model
- Focus: High-quality reasoning and coding
- **Requires OpenRouter API key** (separate from OpenCode Zen)
- **Key benefit:** Rate limits on OpenCode do NOT affect OpenRouter models

## Rate Limits by Model

| Model | Typical Rate Limits | Notes |
|-------|--------------------|-------|
| MiniMax M2.1 Free | Medium | Most popular free model |
| Trinity Large Free | Medium | **Different provider** - available when OpenCode is rate-limited |
| Kimi K2.5 Free | Medium-High | Good availability within OpenCode |

## Performance Comparison

| Model | Speed | Capability | Provider Diversification |
|-------|-------|------------|-------------------------|
| MiniMax M2.1 Free | Medium | Highest | Primary (OpenCode) |
| Trinity Large Free | Medium | High | Fallback 1 (OpenRouter) ✅ |
| Kimi K2.5 Free | Medium-High | High | Fallback 2 (OpenCode) |

## Configuration Tips

### For High-Volume Tasks
```
Primary: MiniMax M2.1 Free (OpenCode)
Fallback 1: Trinity Large Free (OpenRouter) ✅ Provider Diversification
Fallback 2: Kimi K2.5 Free (OpenCode)
```

### For Critical Tasks
```
Primary: MiniMax M2.1 Free (OpenCode)
Fallback 1: Trinity Large Free (OpenRouter) ✅ Provider Diversification
Fallback 2: Kimi K2.5 Free (OpenCode)
(Ensure at least one fallback is from different provider)
```

### For Cost-Sensitive Setups
```
Primary: GPT 5 Nano
Fallbacks: Kimi K2.5 Free → Trinity Large Free → MiniMax M2.1 Free
(Use cheapest first, upgrade only if needed)
```

## Error Handling

### Common Errors and Responses

1. **Rate Limit (429)**
   - Action: Try next fallback immediately
   - Prevention: More fallbacks configured

2. **Auth Error (401/403)**
   - **OpenCode models:** Check OpenCode Zen API key
   - **OpenRouter models:** Check OpenRouter API key
   - Action: Try next fallback (may be from different provider)

3. **Timeout (408/504)**
   - Action: Try next fallback
   - Prevention: Check network, reduce request size

4. **Model Not Found (404)**
   - Action: Remove from fallback chain
   - Check: Model ID and availability
   - OpenRouter models may require additional access/credits

5. **Provider-Specific Errors**
   - OpenCode errors: Verify OpenCode Zen API key and subscription
   - OpenRouter errors: Verify OpenRouter API key has credits

### Health Check Commands

```bash
# Check OpenCode models available
opencode models

# Check current configuration
openclaw config.get

# Verify gateway health
openclaw health
```

## Model Aliases

Set friendly names in configuration:

```json
"models": {
  "opencode/minimax-m2.1-free": { "alias": "MiniMax" },
  "openrouter/arcee-ai/trinity-large-preview:free": { "alias": "Trinity Large" },
  "opencode/kimi-k2.5-free": { "alias": "Kimi" }
}
```

## Migration from OpenRouter FreeRide

If migrating from the OpenRouter FreeRide skill:

**Before:**
```json
"model": {
  "primary": "openrouter/qwen/qwen3-coder:free",
  "fallbacks": ["openrouter/free:free"]
}
```

**After (OpenCode Zen with OpenRouter fallback - v1.2.0):**
```json
"model": {
  "primary": "opencode/minimax-m2.1-free",
  "fallbacks": ["openrouter/arcee-ai/trinity-large-preview:free", "opencode/kimi-k2.5-free"]
}
```

**Key differences:**
- Uses OpenCode Zen credentials (plus optional OpenRouter API key)
- **Provider diversification:** First fallback is on OpenRouter (different provider)
- High-quality free options with cross-provider resilience
- Simplified 2-fallback chain

**API Keys Needed:**
- OpenCode Zen API key (primary)
- OpenRouter API key (required for Trinity Large fallback)

### references/templates.md

# Configuration Templates

## Minimal Template (Just Fallbacks)

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "opencode/minimax-m2.1-free",
        "fallbacks": [
          "openrouter/arcee-ai/trinity-large-preview:free",
          "opencode/kimi-k2.5-free"
        ]
      }
    }
  }
}
```

## Complete Template (All Optimizations)

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "opencode/minimax-m2.1-free",
        "fallbacks": [
          "openrouter/arcee-ai/trinity-large-preview:free",
          "opencode/kimi-k2.5-free"
        ]
      },
      "models": {
        "opencode/minimax-m2.1-free": { "alias": "MiniMax M2.1" },
        "openrouter/arcee-ai/trinity-large-preview:free": { "alias": "Trinity Large" },
        "opencode/kimi-k2.5-free": { "alias": "Kimi K2.5" },
        "opencode/glm-4.7-free": { "alias": "GLM 4.7" }
      },
      "heartbeat": {
        "every": "30m",
        "model": "opencode/glm-4.7-free"
      },
      "subagents": {
        "model": "opencode/kimi-k2.5-free"
      }
    }
  }
}
```

## Cost-Optimized Template (Cheapest First)

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "opencode/glm-4.7-free",
        "fallbacks": [
          "openrouter/arcee-ai/trinity-large-preview:free",
          "opencode/kimi-k2.5-free"
        ]
      },
      "heartbeat": {
        "model": "opencode/glm-4.7-free"
      },
      "subagents": {
        "model": "opencode/kimi-k2.5-free"
      }
    }
  }
}
```

## Performance-Optimized Template (Best First)

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "opencode/minimax-m2.1-free",
        "fallbacks": [
          "openrouter/arcee-ai/trinity-large-preview:free"
        ]
      },
      "heartbeat": {
        "model": "opencode/glm-4.7-free"
      },
      "subagents": {
        "model": "opencode/kimi-k2.5-free"
      }
    }
  }
}
```

## Subagent-Only Template

```json
{
  "agents": {
    "defaults": {
      "subagents": {
        "model": "opencode/kimi-k2.5-free"
      }
    }
  }
}
```

## Cron-Specific Template

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "opencode/glm-4.7-free",
        "fallbacks": [
          "opencode/kimi-k2.5-free"
        ]
      }
    }
  }
}
```

## Applying Templates

> **⚠️ Prerequisites:** Ensure you have both API keys configured before applying templates:
> - OpenCode Zen API key (for `opencode/*` models)
> - OpenRouter API key (for `openrouter/*` models - Trinity Large)
>
> Without both keys, fallbacks will fail when switching providers.

### Via CLI

```bash
openclaw config.patch --raw '{
  "agents": {
    "defaults": {
      "model": {
        "primary": "opencode/minimax-m2.1-free",
        "fallbacks": ["openrouter/arcee-ai/trinity-large-preview:free", "opencode/kimi-k2.5-free"]
      }
    }
  }
}'
```

### Via Gateway API

```bash
openclaw gateway call config.patch --params '{
  "raw": "{\"agents\":{\"defaults\":{\"model\":{\"primary\":\"opencode/minimax-m2.1-free\",\"fallbacks\":[\"openrouter/arcee-ai/trinity-large-preview:free\",\"opencode/kimi-k2.5-free\"]}}}}"
}'
```

### Manual Edit

Edit `~/.openclaw/openclaw.json` directly, then run:

```bash
openclaw gateway restart
```

## Verifying Configuration

After applying:

```bash
# Check model configuration
openclaw config.get | jq '.agents.defaults.model'

# List available models
opencode models | grep -E "opencode/.*-free"

# Test fallback
opencode run "Hello" --model opencode/minimax-m2.1-free
```

## Resetting to Defaults

To remove FreeRide configuration and return to defaults:

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "anthropic/claude-sonnet-4-5"
      }
    }
  }
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "heldinhow",
  "slug": "freeride-opencode",
  "displayName": "Freeride Opencode",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1770728122855,
    "commit": "https://github.com/openclaw/skills/commit/9d7e0252cdc5f4ea78cc63343a348232ccfff948"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1770561176003,
      "commit": "https://github.com/openclaw/skills/commit/3c3f93c2ed52c04739cd4b16cbf8324ec02581f7"
    }
  ]
}
```

