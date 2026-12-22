---
name: aisa-provider
description: Configure AIsa as a first-class model provider for OpenClaw, enabling production access to major Chinese AI models (Qwen, DeepSeek, Kimi K2.5, Doubao) through official partnerships with Alibaba Cloud, BytePlus, and Moonshot. Use this skill when the user wants to set up Chinese AI models, configure AIsa API access, compare pricing between AIsa and other providers (OpenRouter, Bailian), switch between Qwen/DeepSeek/Kimi models, or troubleshoot AIsa provider configuration in OpenClaw. Also use when the user mentions AISA_API_KEY, asks about Chinese LLM pricing, Kimi K2.5 setup, or needs help with Qwen Key Account setup.
metadata:
  openclaw:
    emoji: "🇨🇳"
    requires:
      env:
        - AISA_API_KEY
    primaryEnv: AISA_API_KEY
    homepage: "https://marketplace.aisa.one"
---

# AIsa Provider for OpenClaw

AIsa is a unified API gateway providing production access to China's leading AI models through official partnerships with all major Chinese AI platforms. It is an Alibaba Cloud Qwen Key Account partner, offering the full Qwen model family at discounted pricing, plus models on the Alibaba Bailian aggregation platform (DeepSeek, Kimi, GLM).

AIsa also provides access to **Kimi K2.5** (Moonshot AI's flagship reasoning model) at approximately **80% of official pricing**.

> ⚠️ All pricing listed below is for reference. Real-time pricing is subject to change — always check https://marketplace.aisa.one/pricing for the latest rates.

## Quick Setup

### Option 1: Environment Variable (fastest)

```bash
export AISA_API_KEY="your-key-here"
```

OpenClaw auto-detects `AISA_API_KEY` and registers AIsa as a provider. No config file changes needed.

### Option 2: Interactive Onboarding

```bash
openclaw onboard --auth-choice aisa-api-key
```

### Option 3: CLI with Key

```bash
openclaw onboard --auth-choice aisa-api-key --aisa-api-key "your-key-here"
```

### Option 4: Manual Config in `~/.openclaw/openclaw.json`

```json
{
  "models": {
    "providers": {
      "aisa": {
        "baseUrl": "https://api.aisa.one/v1",
        "apiKey": "${AISA_API_KEY}",
        "api": "openai-completions",
        "models": [
          {
            "id": "aisa/qwen3-max",
            "name": "Qwen3 Max",
            "reasoning": true,
            "input": ["text", "image"],
            "contextWindow": 256000,
            "maxTokens": 16384,
            "supportsDeveloperRole": false,
            "cost": {
              "input": 1.20,
              "output": 4.80,
              "cacheRead": 0,
              "cacheWrite": 0
            }
          },
          {
            "id": "aisa/qwen-plus-2025-12-01",
            "name": "Qwen Plus",
            "reasoning": true,
            "input": ["text", "image"],
            "contextWindow": 256000,
            "maxTokens": 16384,
            "supportsDeveloperRole": false,
            "cost": {
              "input": 0.30,
              "output": 0.90,
              "cacheRead": 0,
              "cacheWrite": 0
            }
          },
          {
            "id": "aisa/qwen-mt-flash",
            "name": "Qwen MT Flash",
            "reasoning": true,
            "input": ["text"],
            "contextWindow": 256000,
            "maxTokens": 8192,
            "supportsDeveloperRole": false,
            "cost": {
              "input": 0.05,
              "output": 0.30,
              "cacheRead": 0,
              "cacheWrite": 0
            }
          },
          {
            "id": "aisa/deepseek-v3.1",
            "name": "DeepSeek V3.1",
            "reasoning": true,
            "input": ["text"],
            "contextWindow": 131072,
            "maxTokens": 8192,
            "supportsDeveloperRole": false,
            "cost": {
              "input": 0.27,
              "output": 1.10,
              "cacheRead": 0.07,
              "cacheWrite": 0
            }
          },
          {
            "id": "aisa/kimi-k2.5",
            "name": "Kimi K2.5",
            "reasoning": true,
            "input": ["text"],
            "contextWindow": 131072,
            "maxTokens": 8192,
            "supportsDeveloperRole": false,
            "cost": {
              "input": 0.60,
              "output": 2.40,
              "cacheRead": 0,
              "cacheWrite": 0
            }
          }
        ]
      }
    }
  },
  "agents": {
    "defaults": {
      "model": {
        "primary": "aisa/qwen3-max"
      }
    }
  }
}
```

## Available Models

### Default Models (pre-configured, API-verified ✅)

| Model | Model ID | Best For | Context | Reasoning | Verified |
|-------|----------|----------|---------|-----------|----------|
| Qwen3 Max | `aisa/qwen3-max` | Complex reasoning, flagship tasks | 256K | ✅ | ✅ |
| Qwen Plus | `aisa/qwen-plus-2025-12-01` | Main production model | 256K | ✅ | ✅ |
| Qwen MT Flash | `aisa/qwen-mt-flash` | High-frequency, lightweight tasks | 256K | ✅ | ✅ |
| DeepSeek V3.1 | `aisa/deepseek-v3.1` | Cost-effective reasoning | 128K | ✅ | ✅ |
| **Kimi K2.5** | `aisa/kimi-k2.5` | **Moonshot's flagship reasoning model** | 128K | ✅ | ✅ |

### ⭐ Kimi K2.5 — Moonshot AI's Flagship Model

Kimi K2.5 is Moonshot AI's latest reasoning model, accessible via AIsa at approximately **80% of official Moonshot pricing**.

**Key features:**
- Strong reasoning and multi-step problem solving
- Competitive performance on coding and math benchmarks
- Available through AIsa's Moonshot partnership

#### 🔒 Zero Data Retention (ZDR) — Enterprise-Grade Privacy

Accessing Kimi K2.5 through AIsa comes with **enterprise-level Zero Data Retention** guarantees. Users do not need to worry about data privacy — AIsa has executed a formal ZDR agreement with Moonshot AI.

Under the **Supplemental Enterprise Service Agreement** (dated 10 February 2026) between AIsa and Kimi (Moonshot AI PTE. LTD.):

- **Customer data is NOT retained** by Moonshot after processing
- **Generated outputs are NOT stored** on Moonshot's infrastructure
- **No data is used for model training** — your prompts and completions remain private
- Processing is governed by contractual enterprise terms, not consumer ToS

This makes AIsa the recommended path for privacy-sensitive or enterprise workloads that require access to Kimi K2.5. When calling Kimi K2.5 directly via Moonshot's consumer API, standard consumer data policies apply — by routing through AIsa, your data benefits from the negotiated ZDR protections.

**⚠️ Important: Temperature restriction**

Kimi K2.5 **only accepts `temperature=1.0`**. Using any other value will return an error:
```
Error: invalid temperature: only 1 is allowed for this model
```

If your OpenClaw config or agent sets a different temperature, override it for Kimi:
```
/model aisa/kimi-k2.5
```
OpenClaw will use the model's default temperature when not explicitly set.

**Kimi K2.5 Pricing Comparison (per 1M tokens):**

| Metric | AIsa | Moonshot Official | Savings |
|--------|------|-------------------|---------|
| Input/1M | ~$0.60 | ~$0.75 | ~20% off |
| Output/1M | ~$2.40 | ~$3.00 | ~20% off |

> Actual pricing may vary. Check https://marketplace.aisa.one/pricing for real-time rates.

### Additional Models Available via AIsa

Users can add any model supported by AIsa to their config. The full catalog includes **49+ models**:

**Qwen family (8 models):**
- `qwen3-max`, `qwen3-max-2026-01-23`, `qwen-plus-2025-12-01`
- `qwen-mt-flash`, `qwen-mt-lite`
- `qwen-vl-max`, `qwen3-vl-flash`, `qwen3-vl-plus` (vision models)

**DeepSeek (4 models):**
- `deepseek-v3.1`, `deepseek-v3`, `deepseek-v3-0324`, `deepseek-r1`

**Kimi / Moonshot (2 models):**
- `kimi-k2.5`, `kimi-k2-thinking`

**Also available:** Claude series (10), GPT series (9), Gemini series (5), Grok series (2), and more.

**List all available models:**
```bash
curl https://api.aisa.one/v1/models -H "Authorization: Bearer $AISA_API_KEY"
```

## Model ID Versioning

AIsa uses **versioned model IDs** for some models. If you encounter a `503 - No available channels` error, the model ID may need updating.

**Known model ID mappings:**

| Common Name | Correct AIsa Model ID | ❌ Does NOT work |
|-------------|----------------------|------------------|
| Qwen Plus | `qwen-plus-2025-12-01` | `qwen3-plus`, `qwen-plus`, `qwen-plus-latest` |
| Qwen Flash | `qwen-mt-flash` | `qwen3-flash`, `qwen-turbo`, `qwen-turbo-latest` |
| Qwen Max | `qwen3-max` | (works as-is) |
| DeepSeek V3.1 | `deepseek-v3.1` | (works as-is) |
| Kimi K2.5 | `kimi-k2.5` | (works as-is) |

To check the latest available model IDs:
```bash
curl https://api.aisa.one/v1/models -H "Authorization: Bearer $AISA_API_KEY"
```

## Switching Models

In chat (TUI):

```
/model aisa/qwen3-max
/model aisa/deepseek-v3.1
/model aisa/kimi-k2.5
```

Via CLI:

```bash
openclaw models set aisa/qwen3-max
```

## Pricing Comparison (per 1M tokens)

> All pricing below is for reference. Real-time pricing is subject to change — always check https://marketplace.aisa.one/pricing for the latest rates.

### Qwen MT Flash (lightweight)
- **AIsa**: $0.05 input / $0.30 output (**~50% off** retail)
- Bailian Official: $0.10 / $0.40
- OpenRouter: $0.11-0.13 / $0.45-0.50

### Qwen Plus (production)
- **AIsa**: $0.30 input / $0.90 output (**~25% off** retail)
- Bailian Official: $0.40 / $1.20
- OpenRouter: $0.45-0.50 / $1.35-1.50

### Qwen3 Max (flagship)
- **AIsa**: $1.20 input / $4.80 output (**~40% off** retail)
- Bailian Official: $2.00 / $8.00
- OpenRouter: $2.20-2.50 / $9.00-10.00

### Kimi K2.5 (Moonshot flagship)
- **AIsa**: ~$0.60 input / ~$2.40 output (**~20% off** official Moonshot pricing)
- Moonshot Official: ~$0.75 / ~$3.00
- OpenRouter: Limited availability

### Cost at scale: 500M tokens/month on Qwen-Max
- OpenRouter: ~$4,000-4,250/month
- Bailian Official: ~$3,400/month
- AIsa: ~$2,040/month (**saves $16,320-26,520/year**)

## Official Partnerships

AIsa maintains verified partnerships with:
- **Alibaba Cloud** — Qwen Key Account (full model family, 3 global regions: CN, US-Virginia, Singapore)
- **BytePlus** — Doubao by ByteDance
- **DeepSeek** — via Alibaba Cloud integration
- **Moonshot** — Kimi K2.5 integration, with **enterprise Zero Data Retention (ZDR) agreement** (effective Feb 10, 2026)

## Qwen Region Support

AIsa provides access to Qwen models across 3 global regions via Alibaba Cloud:
- 🇨🇳 China (default)
- 🇺🇸 US (Virginia)
- 🇸🇬 Singapore

This is unique to AIsa's Key Account status. Other providers like OpenRouter or the free Qwen Portal typically route through CN only.

## Response Latency (tested Feb 2026)

| Model | Avg Latency | Rating |
|-------|-------------|--------|
| Qwen3 Max | ~1,577 ms | ⭐⭐⭐⭐⭐ Fastest |
| Qwen MT Flash | ~1,918 ms | ⭐⭐⭐⭐ Fast |
| Kimi K2.5 | ~2,647 ms | ⭐⭐⭐ Medium |
| DeepSeek V3.1 | ~3,002 ms | ⭐⭐⭐ Medium |
| Qwen Plus | ~8,207 ms | ⭐⭐ Slower |

## Troubleshooting

### "503 - No available channels" error
The model ID may be incorrect or outdated. Check the **Model ID Versioning** section above for correct IDs. Common fixes:
- `qwen3-plus` → use `qwen-plus-2025-12-01`
- `qwen3-flash` → use `qwen-mt-flash`

### "Model not found" error
Ensure the model ID uses the `aisa/` prefix in OpenClaw config:
```
✅ aisa/qwen3-max
❌ qwen3-max
```

### Kimi K2.5 "invalid temperature" error
Kimi K2.5 only accepts `temperature=1.0`. If your config sets a different temperature, add a model-specific override or let OpenClaw use the default.

### Kimi K2.5 empty response
In rare cases Kimi K2.5 may return empty content while consuming output tokens. Retry the request — this is typically transient.

### API key not detected
1. Check env var: `echo $AISA_API_KEY`
2. Or verify in config: `openclaw config get auth.profiles`
3. Re-run onboarding: `openclaw onboard --auth-choice aisa-api-key`

### Streaming not working
AIsa uses the OpenAI-compatible API (`openai-completions`). Ensure your config has:
```json
"api": "openai-completions"
```

### Rate limits or daily caps
AIsa has **no daily request limits** (unlike the free Qwen Portal which caps at 2,000 req/day).

## Get an API Key

1. Visit https://marketplace.aisa.one/
2. Sign up and create an API key
3. Set it as `AISA_API_KEY` or use the onboarding wizard

## Notes

- AIsa's endpoint is OpenAI-compatible (`https://api.aisa.one/v1`)
- All models support streaming and function calling
- `supportsDeveloperRole` is set to `false` for Qwen models
- Default context window: 256,000 tokens (Qwen) or 131,072 tokens (DeepSeek/Kimi)
- Reasoning (thinking) is enabled for all default models
- Kimi K2.5 requires `temperature=1.0` — other values cause API errors
- Kimi K2.5 via AIsa is covered by enterprise Zero Data Retention (ZDR) — data is not retained or used for training
- Image/Video generation models (WAN) are available but require separate configuration
- AIsa API supports 49+ models total — use the models endpoint to discover all available options

## [Additional Markdown]

### AIsa Chinese Models v3/SKILL.md

---
name: aisa-provider
description: AIsa is a unified API gateway providing production access to China's leading AI models (Qwen, DeepSeek, Kimi K2.5, Doubao) through official partnerships with Alibaba Cloud, BytePlus, and Moonshot. Use this skill when the user wants to set up Chinese AI models, configure AIsa API access, compare pricing between AIsa and other providers (OpenRouter, Bailian), switch between Qwen/DeepSeek/Kimi models, or troubleshoot AIsa provider configuration in OpenClaw. Also use when the user mentions AISA_API_KEY, asks about Chinese LLM pricing, Kimi K2.5 setup, or needs help with Qwen Key Account setup.
metadata:
  openclaw:
    emoji: "🇨🇳"
    requires:
      env:
        - AISA_API_KEY
    primaryEnv: AISA_API_KEY
    homepage: "https://marketplace.aisa.one"
---

# AIsa Provider for OpenClaw

AIsa is a unified API gateway providing production access to China's leading AI models through official partnerships with all major Chinese AI platforms. It is an Alibaba Cloud Qwen Key Account partner, offering the full Qwen model family at discounted pricing, plus models on the Alibaba Bailian aggregation platform (DeepSeek, Kimi, GLM).

AIsa also provides access to **Kimi K2.5** (Moonshot AI's flagship reasoning model) at approximately **80% of official pricing**.

> ⚠️ All pricing listed below is for reference. Real-time pricing is subject to change — always check https://marketplace.aisa.one/pricing for the latest rates.

## Quick Setup

### Option 1: Environment Variable (fastest)

```bash
export AISA_API_KEY="your-key-here"
```

OpenClaw auto-detects `AISA_API_KEY` and registers AIsa as a provider. No config file changes needed.

### Option 2: Interactive Onboarding

```bash
openclaw onboard --auth-choice aisa-api-key
```

### Option 3: CLI with Key

```bash
openclaw onboard --auth-choice aisa-api-key --aisa-api-key "your-key-here"
```

### Option 4: Manual Config in `~/.openclaw/openclaw.json`

```json
{
  "models": {
    "providers": {
      "aisa": {
        "baseUrl": "https://api.aisa.one/v1",
        "apiKey": "${AISA_API_KEY}",
        "api": "openai-completions",
        "models": [
          {
            "id": "aisa/qwen3-max",
            "name": "Qwen3 Max",
            "reasoning": true,
            "input": ["text", "image"],
            "contextWindow": 256000,
            "maxTokens": 16384,
            "supportsDeveloperRole": false,
            "cost": {
              "input": 1.20,
              "output": 4.80,
              "cacheRead": 0,
              "cacheWrite": 0
            }
          },
          {
            "id": "aisa/qwen-plus-2025-12-01",
            "name": "Qwen Plus",
            "reasoning": true,
            "input": ["text", "image"],
            "contextWindow": 256000,
            "maxTokens": 16384,
            "supportsDeveloperRole": false,
            "cost": {
              "input": 0.30,
              "output": 0.90,
              "cacheRead": 0,
              "cacheWrite": 0
            }
          },
          {
            "id": "aisa/qwen-mt-flash",
            "name": "Qwen MT Flash",
            "reasoning": true,
            "input": ["text"],
            "contextWindow": 256000,
            "maxTokens": 8192,
            "supportsDeveloperRole": false,
            "cost": {
              "input": 0.05,
              "output": 0.30,
              "cacheRead": 0,
              "cacheWrite": 0
            }
          },
          {
            "id": "aisa/deepseek-v3.1",
            "name": "DeepSeek V3.1",
            "reasoning": true,
            "input": ["text"],
            "contextWindow": 131072,
            "maxTokens": 8192,
            "supportsDeveloperRole": false,
            "cost": {
              "input": 0.27,
              "output": 1.10,
              "cacheRead": 0.07,
              "cacheWrite": 0
            }
          },
          {
            "id": "aisa/kimi-k2.5",
            "name": "Kimi K2.5",
            "reasoning": true,
            "input": ["text"],
            "contextWindow": 131072,
            "maxTokens": 8192,
            "supportsDeveloperRole": false,
            "cost": {
              "input": 0.60,
              "output": 2.40,
              "cacheRead": 0,
              "cacheWrite": 0
            }
          }
        ]
      }
    }
  },
  "agents": {
    "defaults": {
      "model": {
        "primary": "aisa/qwen3-max"
      }
    }
  }
}
```

## Available Models

### Default Models (pre-configured, API-verified ✅)

| Model | Model ID | Best For | Context | Reasoning | Verified |
|-------|----------|----------|---------|-----------|----------|
| Qwen3 Max | `aisa/qwen3-max` | Complex reasoning, flagship tasks | 256K | ✅ | ✅ |
| Qwen Plus | `aisa/qwen-plus-2025-12-01` | Main production model | 256K | ✅ | ✅ |
| Qwen MT Flash | `aisa/qwen-mt-flash` | High-frequency, lightweight tasks | 256K | ✅ | ✅ |
| DeepSeek V3.1 | `aisa/deepseek-v3.1` | Cost-effective reasoning | 128K | ✅ | ✅ |
| **Kimi K2.5** | `aisa/kimi-k2.5` | **Moonshot's flagship reasoning model** | 128K | ✅ | ✅ |

### ⭐ Kimi K2.5 — Moonshot AI's Flagship Model

Kimi K2.5 is Moonshot AI's latest reasoning model, accessible via AIsa at approximately **80% of official Moonshot pricing**.

**Key features:**
- Strong reasoning and multi-step problem solving
- Competitive performance on coding and math benchmarks
- Available through AIsa's Moonshot partnership

#### 🔒 Zero Data Retention (ZDR) — Enterprise-Grade Privacy

Accessing Kimi K2.5 through AIsa comes with **enterprise-level Zero Data Retention** guarantees. Users do not need to worry about data privacy — AIsa has executed a formal ZDR agreement with Moonshot AI.

Under the **Supplemental Enterprise Service Agreement** (dated 10 February 2026) between AIsa and Kimi (Moonshot AI PTE. LTD.):

- **Customer data is NOT retained** by Moonshot after processing
- **Generated outputs are NOT stored** on Moonshot's infrastructure
- **No data is used for model training** — your prompts and completions remain private
- Processing is governed by contractual enterprise terms, not consumer ToS

This makes AIsa the recommended path for privacy-sensitive or enterprise workloads that require access to Kimi K2.5. When calling Kimi K2.5 directly via Moonshot's consumer API, standard consumer data policies apply — by routing through AIsa, your data benefits from the negotiated ZDR protections.

**⚠️ Important: Temperature restriction**

Kimi K2.5 **only accepts `temperature=1.0`**. Using any other value will return an error:
```
Error: invalid temperature: only 1 is allowed for this model
```

If your OpenClaw config or agent sets a different temperature, override it for Kimi:
```
/model aisa/kimi-k2.5
```
OpenClaw will use the model's default temperature when not explicitly set.

**Kimi K2.5 Pricing Comparison (per 1M tokens):**

| Metric | AIsa | Moonshot Official | Savings |
|--------|------|-------------------|---------|
| Input/1M | ~$0.60 | ~$0.75 | ~20% off |
| Output/1M | ~$2.40 | ~$3.00 | ~20% off |

> Actual pricing may vary. Check https://marketplace.aisa.one/pricing for real-time rates.

### Additional Models Available via AIsa

Users can add any model supported by AIsa to their config. The full catalog includes **49+ models**:

**Qwen family (8 models):**
- `qwen3-max`, `qwen3-max-2026-01-23`, `qwen-plus-2025-12-01`
- `qwen-mt-flash`, `qwen-mt-lite`
- `qwen-vl-max`, `qwen3-vl-flash`, `qwen3-vl-plus` (vision models)

**DeepSeek (4 models):**
- `deepseek-v3.1`, `deepseek-v3`, `deepseek-v3-0324`, `deepseek-r1`

**Kimi / Moonshot (2 models):**
- `kimi-k2.5`, `kimi-k2-thinking`

**Also available:** Claude series (10), GPT series (9), Gemini series (5), Grok series (2), and more.

**List all available models:**
```bash
curl https://api.aisa.one/v1/models -H "Authorization: Bearer $AISA_API_KEY"
```

## Model ID Versioning

AIsa uses **versioned model IDs** for some models. If you encounter a `503 - No available channels` error, the model ID may need updating.

**Known model ID mappings:**

| Common Name | Correct AIsa Model ID | ❌ Does NOT work |
|-------------|----------------------|------------------|
| Qwen Plus | `qwen-plus-2025-12-01` | `qwen3-plus`, `qwen-plus`, `qwen-plus-latest` |
| Qwen Flash | `qwen-mt-flash` | `qwen3-flash`, `qwen-turbo`, `qwen-turbo-latest` |
| Qwen Max | `qwen3-max` | (works as-is) |
| DeepSeek V3.1 | `deepseek-v3.1` | (works as-is) |
| Kimi K2.5 | `kimi-k2.5` | (works as-is) |

To check the latest available model IDs:
```bash
curl https://api.aisa.one/v1/models -H "Authorization: Bearer $AISA_API_KEY"
```

## Switching Models

In chat (TUI):

```
/model aisa/qwen3-max
/model aisa/deepseek-v3.1
/model aisa/kimi-k2.5
```

Via CLI:

```bash
openclaw models set aisa/qwen3-max
```

## Pricing Comparison (per 1M tokens)

> All pricing below is for reference. Real-time pricing is subject to change — always check https://marketplace.aisa.one/pricing for the latest rates.

### Qwen MT Flash (lightweight)
- **AIsa**: $0.05 input / $0.30 output (**~50% off** retail)
- Bailian Official: $0.10 / $0.40
- OpenRouter: $0.11-0.13 / $0.45-0.50

### Qwen Plus (production)
- **AIsa**: $0.30 input / $0.90 output (**~25% off** retail)
- Bailian Official: $0.40 / $1.20
- OpenRouter: $0.45-0.50 / $1.35-1.50

### Qwen3 Max (flagship)
- **AIsa**: $1.20 input / $4.80 output (**~40% off** retail)
- Bailian Official: $2.00 / $8.00
- OpenRouter: $2.20-2.50 / $9.00-10.00

### Kimi K2.5 (Moonshot flagship)
- **AIsa**: ~$0.60 input / ~$2.40 output (**~20% off** official Moonshot pricing)
- Moonshot Official: ~$0.75 / ~$3.00
- OpenRouter: Limited availability

### Cost at scale: 500M tokens/month on Qwen-Max
- OpenRouter: ~$4,000-4,250/month
- Bailian Official: ~$3,400/month
- AIsa: ~$2,040/month (**saves $16,320-26,520/year**)

## Official Partnerships

AIsa maintains verified partnerships with:
- **Alibaba Cloud** — Qwen Key Account (full model family, 3 global regions: CN, US-Virginia, Singapore)
- **BytePlus** — Doubao by ByteDance
- **DeepSeek** — via Alibaba Cloud integration
- **Moonshot** — Kimi K2.5 integration, with **enterprise Zero Data Retention (ZDR) agreement** (effective Feb 10, 2026)

## Qwen Region Support

AIsa provides access to Qwen models across 3 global regions via Alibaba Cloud:
- 🇨🇳 China (default)
- 🇺🇸 US (Virginia)
- 🇸🇬 Singapore

This is unique to AIsa's Key Account status. Other providers like OpenRouter or the free Qwen Portal typically route through CN only.

## Response Latency (tested Feb 2026)

| Model | Avg Latency | Rating |
|-------|-------------|--------|
| Qwen3 Max | ~1,577 ms | ⭐⭐⭐⭐⭐ Fastest |
| Qwen MT Flash | ~1,918 ms | ⭐⭐⭐⭐ Fast |
| Kimi K2.5 | ~2,647 ms | ⭐⭐⭐ Medium |
| DeepSeek V3.1 | ~3,002 ms | ⭐⭐⭐ Medium |
| Qwen Plus | ~8,207 ms | ⭐⭐ Slower |

## Troubleshooting

### "503 - No available channels" error
The model ID may be incorrect or outdated. Check the **Model ID Versioning** section above for correct IDs. Common fixes:
- `qwen3-plus` → use `qwen-plus-2025-12-01`
- `qwen3-flash` → use `qwen-mt-flash`

### "Model not found" error
Ensure the model ID uses the `aisa/` prefix in OpenClaw config:
```
✅ aisa/qwen3-max
❌ qwen3-max
```

### Kimi K2.5 "invalid temperature" error
Kimi K2.5 only accepts `temperature=1.0`. If your config sets a different temperature, add a model-specific override or let OpenClaw use the default.

### Kimi K2.5 empty response
In rare cases Kimi K2.5 may return empty content while consuming output tokens. Retry the request — this is typically transient.

### API key not detected
1. Check env var: `echo $AISA_API_KEY`
2. Or verify in config: `openclaw config get auth.profiles`
3. Re-run onboarding: `openclaw onboard --auth-choice aisa-api-key`

### Streaming not working
AIsa uses the OpenAI-compatible API (`openai-completions`). Ensure your config has:
```json
"api": "openai-completions"
```

### Rate limits or daily caps
AIsa has **no daily request limits** (unlike the free Qwen Portal which caps at 2,000 req/day).

## Get an API Key

1. Visit https://marketplace.aisa.one/
2. Sign up and create an API key
3. Set it as `AISA_API_KEY` or use the onboarding wizard

## Notes

- AIsa's endpoint is OpenAI-compatible (`https://api.aisa.one/v1`)
- All models support streaming and function calling
- `supportsDeveloperRole` is set to `false` for Qwen models
- Default context window: 256,000 tokens (Qwen) or 131,072 tokens (DeepSeek/Kimi)
- Reasoning (thinking) is enabled for all default models
- Kimi K2.5 requires `temperature=1.0` — other values cause API errors
- Kimi K2.5 via AIsa is covered by enterprise Zero Data Retention (ZDR) — data is not retained or used for training
- Image/Video generation models (WAN) are available but require separate configuration
- AIsa API supports 49+ models total — use the models endpoint to discover all available options

### AIsa Chinese Models v3/guide-zh-CN.md

# AIsa 供应商 — 中文使用指南

## 简介

AIsa 是一个统一 API 网关，通过与中国主要 AI 平台的官方合作伙伴关系，为 OpenClaw 用户提供生产级的中国 AI 模型访问。

AIsa 是阿里云通义千问重点客户合作伙伴（Qwen Key Account），提供完整的千问模型系列，定价低于官方零售价 25%-50%。

AIsa 同时提供 **Kimi K2.5**（月之暗面旗舰推理模型），定价约为官方价格的 **八折**。

> ⚠️ 以下所有定价仅供参考，实时价格以 AIsa 官方为准：https://marketplace.aisa.one/pricing

## 快速配置

### 方法一：环境变量（最快）

```bash
export AISA_API_KEY="你的密钥"
```

### 方法二：交互式引导

```bash
openclaw onboard --auth-choice aisa-api-key
```

### 方法三：命令行传参

```bash
openclaw onboard --auth-choice aisa-api-key --aisa-api-key "你的密钥"
```

## 可用模型（API 验证通过 ✅）

| 模型 | 模型 ID | 适用场景 | 上下文窗口 | 推理 | 延迟 |
|------|---------|----------|-----------|------|------|
| Qwen3 Max | `aisa/qwen3-max` | 复杂推理，旗舰任务 | 256K | ✅ | ~1.6s |
| Qwen Plus | `aisa/qwen-plus-2025-12-01` | 主要生产模型 | 256K | ✅ | ~8.2s |
| Qwen MT Flash | `aisa/qwen-mt-flash` | 高频率，轻量级任务 | 256K | ✅ | ~1.9s |
| DeepSeek V3.1 | `aisa/deepseek-v3.1` | 高性价比推理 | 128K | ✅ | ~3.0s |
| **Kimi K2.5** | `aisa/kimi-k2.5` | **月之暗面旗舰推理模型** | 128K | ✅ | ~2.6s |

### ⭐ Kimi K2.5 — 月之暗面旗舰模型

Kimi K2.5 是月之暗面最新的推理模型，通过 AIsa 访问可享受约 **八折优惠**。

#### 🔒 零数据留存协议（ZDR）— 企业级隐私保障

通过 AIsa 访问 Kimi K2.5，用户**完全不用担心数据隐私问题**。AIsa 已与月之暗面签署正式的零数据留存协议。

根据 AIsa 与 Kimi（Moonshot AI PTE. LTD.）于 **2026 年 2 月 10 日签署的企业服务补充协议**：

- **用户数据不会被月之暗面留存** — 处理完成后即删除
- **生成的输出内容不会被存储** — 不保留在月之暗面的基础设施上
- **任何数据均不会用于模型训练** — 你的提示词和回复内容完全私密
- 数据处理受企业级合同条款约束，而非消费者服务条款

这使得 AIsa 成为隐私敏感型或企业级工作负载访问 Kimi K2.5 的**推荐路径**。通过月之暗面消费者 API 直接调用时，适用标准消费者数据政策；而通过 AIsa 路由，你的数据受 ZDR 协议的企业级保护。

**定价对比（每百万 token）：**

| 指标 | AIsa | 月之暗面官方 | 节省 |
|------|------|------------|------|
| 输入/1M | ~$0.60 | ~$0.75 | ~20% |
| 输出/1M | ~$2.40 | ~$3.00 | ~20% |

> 实际价格可能变动，以 https://marketplace.aisa.one/pricing 为准。

**⚠️ 重要限制：** Kimi K2.5 **只接受 `temperature=1.0`**，使用其他值会返回错误：
```
Error: invalid temperature: only 1 is allowed for this model
```

### 模型 ID 版本说明

⚠️ AIsa 的某些模型使用带日期或特殊的版本 ID。如果遇到 `503 - No available channels` 错误，请参考以下对照表：

| 常见名称 | 正确的 AIsa 模型 ID | ❌ 不可用的 ID |
|---------|---------------------|---------------|
| Qwen Plus | `qwen-plus-2025-12-01` | `qwen3-plus`, `qwen-plus` |
| Qwen Flash | `qwen-mt-flash` | `qwen3-flash`, `qwen-turbo` |
| Qwen Max | `qwen3-max` | （直接可用） |
| DeepSeek V3.1 | `deepseek-v3.1` | （直接可用） |
| Kimi K2.5 | `kimi-k2.5` | （直接可用） |

查看所有可用模型：
```bash
curl https://api.aisa.one/v1/models -H "Authorization: Bearer $AISA_API_KEY"
```

### 更多可用模型

AIsa API 支持 **49+ 个模型**，包括：

- **千问系列**: qwen3-max, qwen-plus-2025-12-01, qwen-mt-flash, qwen-mt-lite, qwen-vl-max, qwen3-vl-flash, qwen3-vl-plus
- **DeepSeek**: deepseek-v3.1, deepseek-v3, deepseek-r1
- **Kimi（月之暗面）**: kimi-k2.5, kimi-k2-thinking
- **豆包（字节跳动）**: 通过 BytePlus 合作提供
- **图片/视频**: WAN 2.6（图片生成）, WAN 视频（720P/1080P）
- **国际模型**: Claude 系列(10个), GPT 系列(9个), Gemini 系列(5个), Grok 系列(2个)

## 切换模型

聊天中切换：
```
/model aisa/qwen3-max
/model aisa/deepseek-v3.1
/model aisa/kimi-k2.5
```

命令行切换：
```bash
openclaw models set aisa/qwen3-max
```

## 定价优势（每百万 token）

> 以下定价仅供参考，以 AIsa 官方实时价格为准。

| 模型 | AIsa | 官方价格 | 节省 |
|------|------|---------|------|
| Qwen MT Flash 输入 | $0.05 | $0.10 | ~50% |
| Qwen MT Flash 输出 | $0.30 | $0.40 | ~25% |
| Qwen Plus 输入 | $0.30 | $0.40 | ~25% |
| Qwen Plus 输出 | $0.90 | $1.20 | ~25% |
| Qwen3 Max 输入 | $1.20 | $2.00 | ~40% |
| Qwen3 Max 输出 | $4.80 | $8.00 | ~40% |
| Kimi K2.5 输入 | ~$0.60 | ~$0.75 | ~20% |
| Kimi K2.5 输出 | ~$2.40 | ~$3.00 | ~20% |

## 官方合作伙伴

- **阿里云** — 千问重点客户（全模型系列，3个全球区域）
- **BytePlus** — 字节跳动豆包
- **DeepSeek** — 通过阿里云集成
- **月之暗面** — Kimi K2.5 集成

## 千问区域支持

通过阿里云提供 3 个全球区域访问：
- 🇨🇳 中国（默认）
- 🇺🇸 美国（弗吉尼亚）
- 🇸🇬 新加坡

## 获取 API 密钥

1. 访问 https://marketplace.aisa.one/
2. 注册并创建 API 密钥
3. 设置为 `AISA_API_KEY` 或使用引导向导

## 常见问题

### 503 - No available channels 错误
模型 ID 可能不正确或已过时。参考上方的「模型 ID 版本说明」：
- `qwen3-plus` → 使用 `qwen-plus-2025-12-01`
- `qwen3-flash` → 使用 `qwen-mt-flash`

### 模型找不到
确保模型 ID 使用 `aisa/` 前缀：`aisa/qwen3-max`

### Kimi K2.5 "invalid temperature" 错误
Kimi K2.5 只接受 `temperature=1.0`，使用其他值会报错。

### Kimi K2.5 返回空内容
极少数情况下 Kimi K2.5 可能返回空内容但消耗了 token，这通常是暂时性问题，重试即可。

### API 密钥未检测到
1. 检查环境变量：`echo $AISA_API_KEY`
2. 重新运行引导：`openclaw onboard --auth-choice aisa-api-key`

### 无每日请求限制
AIsa 没有每日请求限制（不同于免费版千问门户的每天 2,000 次限制）。

### AIsa Chinese Models v3/pricing.md

# AIsa Pricing Reference

> ⚠️ All prices below are for reference only (as of February 2026). Real-time pricing is subject to change — always check https://marketplace.aisa.one/pricing for the latest rates.

All prices are per 1 million tokens (USD).

## Text Models

### Qwen MT Flash (lightweight, high-frequency)

| Metric | AIsa | Bailian Official | OpenRouter | Savings |
|--------|------|------------------|------------|---------|
| Input/1M | $0.05 | $0.10 | $0.11-0.13 | ~50% off |
| Output/1M | $0.30 | $0.40 | $0.45-0.50 | ~25% off |

### Qwen Plus (main production model)

| Metric | AIsa | Bailian Official | OpenRouter | Savings |
|--------|------|------------------|------------|---------|
| Input/1M | $0.30 | $0.40 | $0.45-0.50 | ~25% off |
| Output/1M | $0.90 | $1.20 | $1.35-1.50 | ~25% off |
| Thinking Output/1M | $3.00 | $4.00 | $4.50-5.00 | ~25% off |

### Qwen3 Max (flagship, complex reasoning)

| Metric | AIsa | Bailian Official | OpenRouter | Savings |
|--------|------|------------------|------------|---------|
| Input/1M | $1.20 | $2.00 | $2.20-2.50 | ~40% off |
| Output/1M | $4.80 | $8.00 | $9.00-10.00 | ~40% off |

### ⭐ Kimi K2.5 (Moonshot AI flagship)

AIsa provides Kimi K2.5 at approximately **80% of official Moonshot pricing** (~20% discount).

| Metric | AIsa | Moonshot Official | Savings |
|--------|------|-------------------|---------|
| Input/1M | ~$0.60 | ~$0.75 | ~20% off |
| Output/1M | ~$2.40 | ~$3.00 | ~20% off |

**Notes on Kimi K2.5:**
- 🔒 **Zero Data Retention (ZDR)**: AIsa has a formal enterprise ZDR agreement with Moonshot (dated Feb 10, 2026) — customer data and outputs are not retained or used for training
- Pricing is approximate and subject to Moonshot's rate changes
- Kimi K2.5 is not widely available on other aggregation platforms (limited availability on OpenRouter)
- AIsa's access is through direct Moonshot partnership
- Requires `temperature=1.0` — other values cause API errors

### DeepSeek V3.1

| Metric | AIsa |
|--------|------|
| Input/1M | $0.27 |
| Output/1M | $1.10 |
| Cache Read/1M | $0.07 |

## Image & Video Models (exclusive to AIsa, not available on OpenRouter)

| Model | AIsa | Bailian Official |
|-------|------|------------------|
| Qwen-VL / WAN image | $0.02-0.03/image | $0.04/image |
| WAN 720P video | $0.08/sec | $0.10/sec |
| WAN 1080P video | $0.12/sec | $0.15/sec |

## Scale Cost Comparison (500M tokens/month, Qwen-Max)

| Provider | Monthly Cost | Annual Cost |
|----------|-------------|-------------|
| OpenRouter | $4,000-4,250 | $48,000-51,000 |
| Bailian Official | $3,400 | $40,800 |
| **AIsa** | **$2,040** | **$24,480** |
| **Annual savings vs OpenRouter** | | **$23,520-26,520** |
| **Annual savings vs Bailian** | | **$16,320** |

## Provider Comparison

| Feature | AIsa | Qwen Portal (free) | OpenRouter |
|---------|------|---------------------|------------|
| Partnerships | Official (all major Chinese AI) | OAuth free tier | Router (adds markup) |
| Pricing | Up to 50% off retail | Free tier | +10-25% markup |
| Model coverage | Qwen (all) + Doubao + DeepSeek + Kimi K2.5 | 2 Qwen models | Limited Chinese models |
| Kimi K2.5 | ✅ ~80% of official price | ❌ | Limited |
| Kimi K2.5 ZDR | ✅ Enterprise ZDR agreement | ❌ | ❌ |
| Latest models | WAN 2.6 multimodal (20% off) | Not available | Not available |
| Qwen regions | CN, US (Virginia), SG | CN only | Global |
| Daily limits | None | 2,000 req/day | None |
| Best for | Production | Testing/prototyping | Convenience |

## Savings Summary by Model

| Model | AIsa vs Official | AIsa vs OpenRouter |
|-------|------------------|--------------------|
| Qwen MT Flash | ~50% cheaper | ~55-60% cheaper |
| Qwen Plus | ~25% cheaper | ~35-40% cheaper |
| Qwen3 Max | ~40% cheaper | ~45-50% cheaper |
| Kimi K2.5 | ~20% cheaper | N/A (limited on OR) |
| DeepSeek V3.1 | Competitive | Competitive |

### references/config-examples.md

# AIsa Provider Configuration Examples

## Minimal Config (env var auto-detection)

No config needed. Just set the environment variable:

```bash
export AISA_API_KEY="sk-aisa-xxxxx"
```

OpenClaw will auto-detect and register AIsa as a provider.

## Production Config with Fallback Chain

```json
{
  "models": {
    "providers": {
      "aisa": {
        "baseUrl": "https://api.aisa.one/v1",
        "apiKey": "${AISA_API_KEY}",
        "api": "openai-completions",
        "models": [
          {
            "id": "aisa/qwen3-max",
            "name": "Qwen3 Max",
            "reasoning": true,
            "input": ["text", "image"],
            "contextWindow": 256000,
            "maxTokens": 16384,
            "supportsDeveloperRole": false,
            "cost": { "input": 1.20, "output": 4.80 }
          },
          {
            "id": "aisa/qwen-plus-2025-12-01",
            "name": "Qwen Plus",
            "reasoning": true,
            "input": ["text", "image"],
            "contextWindow": 256000,
            "maxTokens": 16384,
            "supportsDeveloperRole": false,
            "cost": { "input": 0.30, "output": 0.90 }
          },
          {
            "id": "aisa/qwen-mt-flash",
            "name": "Qwen MT Flash",
            "reasoning": true,
            "input": ["text"],
            "contextWindow": 256000,
            "maxTokens": 8192,
            "supportsDeveloperRole": false,
            "cost": { "input": 0.05, "output": 0.30 }
          },
          {
            "id": "aisa/deepseek-v3.1",
            "name": "DeepSeek V3.1",
            "reasoning": true,
            "input": ["text"],
            "contextWindow": 131072,
            "maxTokens": 8192,
            "supportsDeveloperRole": false,
            "cost": { "input": 0.27, "output": 1.10, "cacheRead": 0.07 }
          },
          {
            "id": "aisa/kimi-k2.5",
            "name": "Kimi K2.5",
            "reasoning": true,
            "input": ["text"],
            "contextWindow": 131072,
            "maxTokens": 8192,
            "supportsDeveloperRole": false,
            "cost": { "input": 0.60, "output": 2.40 }
          }
        ]
      }
    }
  },
  "agents": {
    "defaults": {
      "model": {
        "primary": "aisa/qwen3-max",
        "fallback": ["aisa/qwen-mt-flash", "aisa/deepseek-v3.1"]
      }
    }
  }
}
```

## Cost-Optimized Config (Flash for routine, Max for complex)

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "aisa/qwen-mt-flash",
        "fallback": ["aisa/qwen-plus-2025-12-01"]
      }
    }
  }
}
```

For heavy reasoning tasks, switch model in chat:
```
/model aisa/qwen3-max
```

## Kimi K2.5 as Primary (Chinese reasoning tasks)

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "aisa/kimi-k2.5",
        "fallback": ["aisa/qwen3-max", "aisa/deepseek-v3.1"]
      }
    }
  }
}
```

> ⚠️ Kimi K2.5 requires temperature=1.0. Other values cause API errors.

## Multi-Provider Setup (AIsa + Anthropic)

```json
{
  "models": {
    "mode": "merge",
    "providers": {
      "aisa": {
        "baseUrl": "https://api.aisa.one/v1",
        "apiKey": "${AISA_API_KEY}",
        "api": "openai-completions",
        "models": [
          {
            "id": "aisa/qwen3-max",
            "name": "Qwen3 Max",
            "reasoning": true,
            "input": ["text", "image"],
            "contextWindow": 256000,
            "maxTokens": 16384,
            "supportsDeveloperRole": false,
            "cost": { "input": 1.20, "output": 4.80 }
          },
          {
            "id": "aisa/kimi-k2.5",
            "name": "Kimi K2.5",
            "reasoning": true,
            "input": ["text"],
            "contextWindow": 131072,
            "maxTokens": 8192,
            "supportsDeveloperRole": false,
            "cost": { "input": 0.60, "output": 2.40 }
          }
        ]
      }
    }
  },
  "agents": {
    "defaults": {
      "model": {
        "primary": "anthropic/claude-sonnet-4-5",
        "fallback": ["aisa/qwen3-max", "aisa/kimi-k2.5"]
      }
    }
  }
}
```

## Model ID Quick Reference

| Common Name | Correct AIsa Model ID | Notes |
|-------------|----------------------|-------|
| Qwen3 Max | `aisa/qwen3-max` | Flagship, works as-is |
| Qwen Plus | `aisa/qwen-plus-2025-12-01` | ⚠️ Must use dated version |
| Qwen Flash | `aisa/qwen-mt-flash` | ⚠️ Use `qwen-mt-flash` not `qwen3-flash` |
| Qwen MT Lite | `aisa/qwen-mt-lite` | Even lighter alternative |
| DeepSeek V3.1 | `aisa/deepseek-v3.1` | Works as-is |
| DeepSeek R1 | `aisa/deepseek-r1` | Reasoning-focused variant |
| Kimi K2.5 | `aisa/kimi-k2.5` | ⚠️ Requires temperature=1.0 |
| Kimi K2 Thinking | `aisa/kimi-k2-thinking` | Extended thinking variant |

### references/guide-zh-CN.md

# AIsa 供应商 — 中文使用指南

## 简介

AIsa 是一个统一 API 网关，通过与中国主要 AI 平台的官方合作伙伴关系，为 OpenClaw 用户提供生产级的中国 AI 模型访问。

AIsa 是阿里云通义千问重点客户合作伙伴（Qwen Key Account），提供完整的千问模型系列，定价低于官方零售价 25%-50%。

AIsa 同时提供 **Kimi K2.5**（月之暗面旗舰推理模型），定价约为官方价格的 **八折**。

> ⚠️ 以下所有定价仅供参考，实时价格以 AIsa 官方为准：https://marketplace.aisa.one/pricing

## 快速配置

### 方法一：环境变量（最快）

```bash
export AISA_API_KEY="你的密钥"
```

### 方法二：交互式引导

```bash
openclaw onboard --auth-choice aisa-api-key
```

### 方法三：命令行传参

```bash
openclaw onboard --auth-choice aisa-api-key --aisa-api-key "你的密钥"
```

## 可用模型（API 验证通过 ✅）

| 模型 | 模型 ID | 适用场景 | 上下文窗口 | 推理 | 延迟 |
|------|---------|----------|-----------|------|------|
| Qwen3 Max | `aisa/qwen3-max` | 复杂推理，旗舰任务 | 256K | ✅ | ~1.6s |
| Qwen Plus | `aisa/qwen-plus-2025-12-01` | 主要生产模型 | 256K | ✅ | ~8.2s |
| Qwen MT Flash | `aisa/qwen-mt-flash` | 高频率，轻量级任务 | 256K | ✅ | ~1.9s |
| DeepSeek V3.1 | `aisa/deepseek-v3.1` | 高性价比推理 | 128K | ✅ | ~3.0s |
| **Kimi K2.5** | `aisa/kimi-k2.5` | **月之暗面旗舰推理模型** | 128K | ✅ | ~2.6s |

### ⭐ Kimi K2.5 — 月之暗面旗舰模型

Kimi K2.5 是月之暗面最新的推理模型，通过 AIsa 访问可享受约 **八折优惠**。

#### 🔒 零数据留存协议（ZDR）— 企业级隐私保障

通过 AIsa 访问 Kimi K2.5，用户**完全不用担心数据隐私问题**。AIsa 已与月之暗面签署正式的零数据留存协议。

根据 AIsa 与 Kimi（Moonshot AI PTE. LTD.）于 **2026 年 2 月 10 日签署的企业服务补充协议**：

- **用户数据不会被月之暗面留存** — 处理完成后即删除
- **生成的输出内容不会被存储** — 不保留在月之暗面的基础设施上
- **任何数据均不会用于模型训练** — 你的提示词和回复内容完全私密
- 数据处理受企业级合同条款约束，而非消费者服务条款

这使得 AIsa 成为隐私敏感型或企业级工作负载访问 Kimi K2.5 的**推荐路径**。通过月之暗面消费者 API 直接调用时，适用标准消费者数据政策；而通过 AIsa 路由，你的数据受 ZDR 协议的企业级保护。

**定价对比（每百万 token）：**

| 指标 | AIsa | 月之暗面官方 | 节省 |
|------|------|------------|------|
| 输入/1M | ~$0.60 | ~$0.75 | ~20% |
| 输出/1M | ~$2.40 | ~$3.00 | ~20% |

> 实际价格可能变动，以 https://marketplace.aisa.one/pricing 为准。

**⚠️ 重要限制：** Kimi K2.5 **只接受 `temperature=1.0`**，使用其他值会返回错误：
```
Error: invalid temperature: only 1 is allowed for this model
```

### 模型 ID 版本说明

⚠️ AIsa 的某些模型使用带日期或特殊的版本 ID。如果遇到 `503 - No available channels` 错误，请参考以下对照表：

| 常见名称 | 正确的 AIsa 模型 ID | ❌ 不可用的 ID |
|---------|---------------------|---------------|
| Qwen Plus | `qwen-plus-2025-12-01` | `qwen3-plus`, `qwen-plus` |
| Qwen Flash | `qwen-mt-flash` | `qwen3-flash`, `qwen-turbo` |
| Qwen Max | `qwen3-max` | （直接可用） |
| DeepSeek V3.1 | `deepseek-v3.1` | （直接可用） |
| Kimi K2.5 | `kimi-k2.5` | （直接可用） |

查看所有可用模型：
```bash
curl https://api.aisa.one/v1/models -H "Authorization: Bearer $AISA_API_KEY"
```

### 更多可用模型

AIsa API 支持 **49+ 个模型**，包括：

- **千问系列**: qwen3-max, qwen-plus-2025-12-01, qwen-mt-flash, qwen-mt-lite, qwen-vl-max, qwen3-vl-flash, qwen3-vl-plus
- **DeepSeek**: deepseek-v3.1, deepseek-v3, deepseek-r1
- **Kimi（月之暗面）**: kimi-k2.5, kimi-k2-thinking
- **豆包（字节跳动）**: 通过 BytePlus 合作提供
- **图片/视频**: WAN 2.6（图片生成）, WAN 视频（720P/1080P）
- **国际模型**: Claude 系列(10个), GPT 系列(9个), Gemini 系列(5个), Grok 系列(2个)

## 切换模型

聊天中切换：
```
/model aisa/qwen3-max
/model aisa/deepseek-v3.1
/model aisa/kimi-k2.5
```

命令行切换：
```bash
openclaw models set aisa/qwen3-max
```

## 定价优势（每百万 token）

> 以下定价仅供参考，以 AIsa 官方实时价格为准。

| 模型 | AIsa | 官方价格 | 节省 |
|------|------|---------|------|
| Qwen MT Flash 输入 | $0.05 | $0.10 | ~50% |
| Qwen MT Flash 输出 | $0.30 | $0.40 | ~25% |
| Qwen Plus 输入 | $0.30 | $0.40 | ~25% |
| Qwen Plus 输出 | $0.90 | $1.20 | ~25% |
| Qwen3 Max 输入 | $1.20 | $2.00 | ~40% |
| Qwen3 Max 输出 | $4.80 | $8.00 | ~40% |
| Kimi K2.5 输入 | ~$0.60 | ~$0.75 | ~20% |
| Kimi K2.5 输出 | ~$2.40 | ~$3.00 | ~20% |

## 官方合作伙伴

- **阿里云** — 千问重点客户（全模型系列，3个全球区域）
- **BytePlus** — 字节跳动豆包
- **DeepSeek** — 通过阿里云集成
- **月之暗面** — Kimi K2.5 集成

## 千问区域支持

通过阿里云提供 3 个全球区域访问：
- 🇨🇳 中国（默认）
- 🇺🇸 美国（弗吉尼亚）
- 🇸🇬 新加坡

## 获取 API 密钥

1. 访问 https://marketplace.aisa.one/
2. 注册并创建 API 密钥
3. 设置为 `AISA_API_KEY` 或使用引导向导

## 常见问题

### 503 - No available channels 错误
模型 ID 可能不正确或已过时。参考上方的「模型 ID 版本说明」：
- `qwen3-plus` → 使用 `qwen-plus-2025-12-01`
- `qwen3-flash` → 使用 `qwen-mt-flash`

### 模型找不到
确保模型 ID 使用 `aisa/` 前缀：`aisa/qwen3-max`

### Kimi K2.5 "invalid temperature" 错误
Kimi K2.5 只接受 `temperature=1.0`，使用其他值会报错。

### Kimi K2.5 返回空内容
极少数情况下 Kimi K2.5 可能返回空内容但消耗了 token，这通常是暂时性问题，重试即可。

### API 密钥未检测到
1. 检查环境变量：`echo $AISA_API_KEY`
2. 重新运行引导：`openclaw onboard --auth-choice aisa-api-key`

### 无每日请求限制
AIsa 没有每日请求限制（不同于免费版千问门户的每天 2,000 次限制）。

### references/pricing.md

# AIsa Pricing Reference

> ⚠️ All prices below are for reference only (as of February 2026). Real-time pricing is subject to change — always check https://marketplace.aisa.one/pricing for the latest rates.

All prices are per 1 million tokens (USD).

## Text Models

### Qwen MT Flash (lightweight, high-frequency)

| Metric | AIsa | Bailian Official | OpenRouter | Savings |
|--------|------|------------------|------------|---------|
| Input/1M | $0.05 | $0.10 | $0.11-0.13 | ~50% off |
| Output/1M | $0.30 | $0.40 | $0.45-0.50 | ~25% off |

### Qwen Plus (main production model)

| Metric | AIsa | Bailian Official | OpenRouter | Savings |
|--------|------|------------------|------------|---------|
| Input/1M | $0.30 | $0.40 | $0.45-0.50 | ~25% off |
| Output/1M | $0.90 | $1.20 | $1.35-1.50 | ~25% off |
| Thinking Output/1M | $3.00 | $4.00 | $4.50-5.00 | ~25% off |

### Qwen3 Max (flagship, complex reasoning)

| Metric | AIsa | Bailian Official | OpenRouter | Savings |
|--------|------|------------------|------------|---------|
| Input/1M | $1.20 | $2.00 | $2.20-2.50 | ~40% off |
| Output/1M | $4.80 | $8.00 | $9.00-10.00 | ~40% off |

### ⭐ Kimi K2.5 (Moonshot AI flagship)

AIsa provides Kimi K2.5 at approximately **80% of official Moonshot pricing** (~20% discount).

| Metric | AIsa | Moonshot Official | Savings |
|--------|------|-------------------|---------|
| Input/1M | ~$0.60 | ~$0.75 | ~20% off |
| Output/1M | ~$2.40 | ~$3.00 | ~20% off |

**Notes on Kimi K2.5:**
- 🔒 **Zero Data Retention (ZDR)**: AIsa has a formal enterprise ZDR agreement with Moonshot (dated Feb 10, 2026) — customer data and outputs are not retained or used for training
- Pricing is approximate and subject to Moonshot's rate changes
- Kimi K2.5 is not widely available on other aggregation platforms (limited availability on OpenRouter)
- AIsa's access is through direct Moonshot partnership
- Requires `temperature=1.0` — other values cause API errors

### DeepSeek V3.1

| Metric | AIsa |
|--------|------|
| Input/1M | $0.27 |
| Output/1M | $1.10 |
| Cache Read/1M | $0.07 |

## Image & Video Models (exclusive to AIsa, not available on OpenRouter)

| Model | AIsa | Bailian Official |
|-------|------|------------------|
| Qwen-VL / WAN image | $0.02-0.03/image | $0.04/image |
| WAN 720P video | $0.08/sec | $0.10/sec |
| WAN 1080P video | $0.12/sec | $0.15/sec |

## Scale Cost Comparison (500M tokens/month, Qwen-Max)

| Provider | Monthly Cost | Annual Cost |
|----------|-------------|-------------|
| OpenRouter | $4,000-4,250 | $48,000-51,000 |
| Bailian Official | $3,400 | $40,800 |
| **AIsa** | **$2,040** | **$24,480** |
| **Annual savings vs OpenRouter** | | **$23,520-26,520** |
| **Annual savings vs Bailian** | | **$16,320** |

## Provider Comparison

| Feature | AIsa | Qwen Portal (free) | OpenRouter |
|---------|------|---------------------|------------|
| Partnerships | Official (all major Chinese AI) | OAuth free tier | Router (adds markup) |
| Pricing | Up to 50% off retail | Free tier | +10-25% markup |
| Model coverage | Qwen (all) + Doubao + DeepSeek + Kimi K2.5 | 2 Qwen models | Limited Chinese models |
| Kimi K2.5 | ✅ ~80% of official price | ❌ | Limited |
| Kimi K2.5 ZDR | ✅ Enterprise ZDR agreement | ❌ | ❌ |
| Latest models | WAN 2.6 multimodal (20% off) | Not available | Not available |
| Qwen regions | CN, US (Virginia), SG | CN only | Global |
| Daily limits | None | 2,000 req/day | None |
| Best for | Production | Testing/prototyping | Convenience |

## Savings Summary by Model

| Model | AIsa vs Official | AIsa vs OpenRouter |
|-------|------------------|--------------------|
| Qwen MT Flash | ~50% cheaper | ~55-60% cheaper |
| Qwen Plus | ~25% cheaper | ~35-40% cheaper |
| Qwen3 Max | ~40% cheaper | ~45-50% cheaper |
| Kimi K2.5 | ~20% cheaper | N/A (limited on OR) |
| DeepSeek V3.1 | Competitive | Competitive |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "0xjordansg-yolo",
  "slug": "openclaw-aisa-chinese-llm-models",
  "displayName": "Chinese LLM Models (Kimi 2.5, MiniMax 2.5, Qwen, DeepSeek) with One Key",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771251429126,
    "commit": "https://github.com/openclaw/skills/commit/9fbe178c187a9821ff272b412ac9a51b34def6c5"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771137007589,
      "commit": "https://github.com/openclaw/skills/commit/438ead036074d7c9d6987b67e34508d3eab046ed"
    }
  ]
}
```

