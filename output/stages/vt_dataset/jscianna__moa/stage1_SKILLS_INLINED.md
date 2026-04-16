---
name: moa
description: "Mixture of Agents: Make 3 frontier models argue, then synthesize their best insights into one superior answer. ~$0.03/query."
author: John Scianna (@Scianna)
version: 1.2.0
requires:
  - OPENROUTER_API_KEY
cost: ~$0.03 per query (paid tier)
---

# Mixture of Agents (MoA)

**TL;DR:** Make 3 AI models argue with each other. Get an answer better than any single model. Cost: ~$0.03.

## Two Usage Modes

### A. Standalone CLI (Node.js)
```bash
export OPENROUTER_API_KEY="your-key"
node scripts/moa.js "Your complex question"
```

### B. OpenClaw Skill (Agent-orchestrated)
```bash
# Install
clawhub install moa

# Or copy to ~/clawd/skills/moa/
```

The agent can then invoke MoA for complex analysis tasks.

---

## Origin Story

The concept of "Mixture of Agents" comes from research showing LLMs can improve each other's outputs through collaboration. I built this for VC deal analysis—when evaluating startups, you want multiple perspectives, not one model's opinion.

**The journey:**
1. Started with 5 free OpenRouter models (Llama, Gemini, Mistral, Qwen, Nemotron)
2. Rate limits killed me at 2am during peak hours
3. Switched to 3 paid frontier specialists
4. Result: ~$0.03/query, answers better than any single model

---

## When to Use

- **Complex analysis** — due diligence, market research, technical evaluation
- **Brainstorming** — get diverse ideas, synthesize the best
- **Fact-checking** — cross-reference across models with different training data
- **High-stakes decisions** — when one model's blind spots could hurt you
- **Contrarian thinking** — different models have different biases

**When NOT to use:**
- Quick Q&A (too slow, 30-90s latency)
- Real-time chat (not designed for streaming)
- Simple lookups (overkill)

---

## Model Configuration

### Paid Tier (Default) — Recommended

| Role | Model | ~Latency | Strength |
|------|-------|----------|----------|
| Proposer 1 | `moonshotai/kimi-k2.5` | 23s | Long context, strong reasoning |
| Proposer 2 | `z-ai/glm-5` | 36s | Technical depth, different training corpus |
| Proposer 3 | `minimax/minimax-m2.5` | 64s | Nuance catching, thorough analysis |
| Aggregator | `moonshotai/kimi-k2.5` | 15s | Fast synthesis |

**Why these models?**
- Frontier-class but less congested than GPT-4/Claude
- Different training data = genuinely different perspectives
- Chinese models excel at certain reasoning tasks
- Combined cost still cheaper than single Opus call

**Cost breakdown:**
```
3 proposers × ~$0.008 = $0.024
1 aggregator × ~$0.005 = $0.005
─────────────────────────────
Total: ~$0.029/query
```

### Free Tier (Fallback)
5 models: Llama 3.3 70B, Gemini 2.0 Flash, Mistral Small, Nemotron 70B, Qwen 2.5 72B

⚠️ **Warning:** Free tier hits rate limits during peak hours. Use `--free` flag only for testing.

---

## How It Works

```
        ┌─────────────┐
        │   PROMPT    │
        └──────┬──────┘
               │
    ┌──────────┼──────────┐
    ▼          ▼          ▼
┌────────┐ ┌────────┐ ┌────────┐
│Kimi 2.5│ │ GLM 5  │ │MiniMax │  ← Parallel (they "argue")
│(reason)│ │(depth) │ │(nuance)│
└───┬────┘ └───┬────┘ └───┬────┘
    │          │          │
    └──────────┼──────────┘
               ▼
       ┌──────────────┐
       │  AGGREGATOR  │
       │  (Kimi 2.5)  │
       │              │
       │ • Best of 3  │
       │ • Resolve    │
       │   conflicts  │
       │ • Synthesize │
       └──────┬───────┘
              ▼
       ┌──────────────┐
       │ FINAL ANSWER │
       │ (Synthesized)│
       └──────────────┘
```

---

## API Reference

### Function Signature

```typescript
interface MoAOptions {
  prompt: string;           // Required: The question to analyze
  tier?: 'paid' | 'free';   // Default: 'paid'
}

interface MoAResult {
  synthesis: string;        // The final aggregated answer
}

// Throws on complete failure (all models down, invalid key)
// Returns partial synthesis if 1-2 models fail
async function handle(options: MoAOptions): Promise<string>
```

### CLI Usage

```bash
# Paid tier (default)
node scripts/moa.js "Your complex question"

# Free tier
node scripts/moa.js "Your question" --free
```

### Programmatic Usage

```javascript
const { handle } = require('./scripts/moa.js');

const synthesis = await handle({ 
  prompt: "Analyze the competitive moats in AI code generation",
  tier: 'paid'
});

console.log(synthesis);
```

---

## Failure Modes

| Scenario | Behavior |
|----------|----------|
| **1 proposer fails** | Synthesis from remaining 2 models |
| **2 proposers fail** | Synthesis from 1 model (degraded) |
| **All proposers fail** | Returns error message |
| **Invalid API key** | Immediate error with setup instructions |
| **Rate limit (free tier)** | Returns rate limit error |

The system is designed to degrade gracefully. A 2/3 response is still valuable.

---

## Example Use Cases

### VC Due Diligence
```bash
node scripts/moa.js "Analyze the competitive landscape for AI code generation. \
Who has defensible moats? Who's likely to be commoditized? Be specific."
```

### Technical Evaluation
```bash
node scripts/moa.js "Compare RLHF vs DPO vs RLAIF for LLM alignment. \
Which scales better? What are the failure modes of each?"
```

### Market Research
```bash
node scripts/moa.js "What are the emerging use cases for embodied AI in 2026? \
Focus on robotics, drones, and autonomous systems. Include specific companies."
```

---

## Performance Expectations

| Metric | Paid Tier | Free Tier |
|--------|-----------|-----------|
| **P50 Latency** | ~45s | ~60s |
| **P95 Latency** | ~90s | ~120s+ |
| **Success Rate** | >99% | ~80% (rate limits) |
| **Cost/Query** | ~$0.03 | $0.00 |

---

## Tips

1. **Be specific** — Vague prompts get vague synthesis
2. **Ask for structure** — "Give me pros/cons" or "List top 5" helps the aggregator
3. **Use for analysis, not chat** — MoA shines for complex reasoning
4. **Batch your queries** — 30-90s per query, so plan accordingly

---

## Installation

### Via ClawHub (Recommended)
```bash
clawhub install moa
```

### Manual
1. Copy `skills/moa/` to your `~/clawd/skills/` directory
2. Set `OPENROUTER_API_KEY` in your environment
3. The agent can now invoke MoA for complex queries

---

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `OPENROUTER_API_KEY` | Yes | Your OpenRouter API key |

Get your key at: https://openrouter.ai/keys

---

## Credits

- MoA concept: [Together AI Research](https://www.together.ai/blog/together-moa)
- Implementation: [@Scianna](https://x.com/Scianna)
- Built for: [OpenClaw](https://github.com/openclaw/openclaw)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jscianna",
  "slug": "moa",
  "displayName": "Mixture of Agents",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1771649529883,
    "commit": "https://github.com/openclaw/skills/commit/117ce082356000e25b088fe36c066a916cc83f60"
  },
  "history": []
}
```

### manifest.json

```json
{
  "name": "moa",
  "version": "1.1.0",
  "description": "Mixture of Agents: Query 3 frontier models in parallel and synthesize into one superior answer",
  "author": {
    "name": "John Scianna",
    "twitter": "@Scianna"
  },
  "license": "MIT",
  "repository": "https://github.com/openclaw/skills-moa",
  "keywords": [
    "moa",
    "mixture-of-agents",
    "synthesis",
    "multi-model",
    "reasoning",
    "openrouter"
  ],
  "requires": {
    "env": ["OPENROUTER_API_KEY"],
    "runtime": "node >= 18"
  },
  "cost": {
    "paid": "$0.02-0.05 per query",
    "free": "$0.00 (rate limited)"
  },
  "entry": "scripts/moa.js",
  "exports": {
    "handle": "Main function for programmatic use"
  }
}
```

### scripts/moa-paid.js

```javascript
const axios = require('axios');

async function runMoA(prompt) {
  const OPENROUTER_API_KEY = process.env.OPENROUTER_API_KEY;
  if (!OPENROUTER_API_KEY) {
    console.error("Need OPENROUTER_API_KEY");
    process.exit(1);
  }
  
  const BASE_URL = "https://openrouter.ai/api/v1/chat/completions";

  // Correct model IDs
  const proposerModels = [
    "moonshotai/kimi-k2.5",       // Kimi 2.5
    "minimax/minimax-m2.5",       // MiniMax 2.5
    "z-ai/glm-5"                  // GLM 5
  ];

  const aggregatorModel = "moonshotai/kimi-k2.5";

  console.log(`[MoA-Paid] Querying 3 models: Kimi 2.5, MiniMax 2.5, GLM 5...`);
  console.log(`[MoA-Paid] Prompt: "${prompt.substring(0, 80)}..."\n`);

  const fetchResponse = async (model) => {
    const startTime = Date.now();
    try {
      const response = await axios.post(BASE_URL, {
        model: model,
        messages: [{ role: "user", content: prompt }],
        max_tokens: 1200
      }, {
        headers: {
          "Authorization": `Bearer ${OPENROUTER_API_KEY}`,
          "HTTP-Referer": "https://github.com/openclaw/openclaw",
          "Content-Type": "application/json"
        },
        timeout: 180000
      });
      const elapsed = ((Date.now() - startTime) / 1000).toFixed(1);
      console.log(`✓ ${model} responded (${elapsed}s)`);
      return { model, content: response.data.choices[0].message.content };
    } catch (error) {
      console.log(`✗ ${model}: ${error.response?.data?.error?.message || error.message}`);
      return { model, content: `Error: ${error.message}` };
    }
  };

  const results = await Promise.all(proposerModels.map(fetchResponse));
  const successCount = results.filter(r => !r.content.startsWith('Error')).length;
  console.log(`\n[MoA-Paid] Got ${successCount}/3 responses. Synthesizing with Kimi 2.5...\n`);

  const synthesisPrompt = `
You are an expert Aggregator synthesizing insights from multiple AI models.

ORIGINAL QUESTION:
"${prompt}"

RESPONSES FROM 3 MODELS:

${results.map(r => `--- ${r.model} ---\n${r.content}`).join('\n\n')}

INSTRUCTIONS:
1. Identify the most valuable and unique insights from each response
2. Resolve contradictions by prioritizing logical consistency and practical feasibility
3. Synthesize into a single, definitive answer that captures the best of all three
4. Structure your answer clearly with specific recommendations
5. If a model failed, ignore it
`;

  try {
    const finalResponse = await axios.post(BASE_URL, {
      model: aggregatorModel,
      messages: [{ role: "user", content: synthesisPrompt }],
      max_tokens: 2500
    }, {
      headers: {
        "Authorization": `Bearer ${OPENROUTER_API_KEY}`,
        "Content-Type": "application/json"
      },
      timeout: 180000
    });
    return finalResponse.data.choices[0].message.content;
  } catch (error) {
    return `Synthesis Error: ${error.response?.data?.error?.message || error.message}`;
  }
}

const prompt = `What web2 services (particularly SaaS companies) would be significantly better (faster and cheaper) if rebuilt using a combination of Arweave and Filecoin for decentralized storage?

Focus on:
1. Services with LARGE Total Addressable Market (TAM)
2. Services that are relatively EASY to build
3. Concrete examples of why decentralized storage makes them faster OR cheaper
4. Be specific about which aspects use Arweave (permanent storage) vs Filecoin (retrievable storage)

Give me 3-5 specific SaaS categories with business model insights.`;

runMoA(prompt).then(result => {
  console.log('='.repeat(60));
  console.log('MoA SYNTHESIS (Kimi 2.5 + MiniMax 2.5 + GLM 5)');
  console.log('='.repeat(60) + '\n');
  console.log(result);
});
```

### scripts/moa.js

```javascript
const axios = require('axios');

async function handle({ prompt, tier = 'paid' }) {
  // 1. Configuration
  const OPENROUTER_API_KEY = process.env.OPENROUTER_API_KEY;
  if (!OPENROUTER_API_KEY) {
    return "Error: OPENROUTER_API_KEY environment variable not set";
  }
  
  const BASE_URL = "https://openrouter.ai/api/v1/chat/completions";

  // Model tiers
  const MODELS = {
    paid: {
      proposers: [
        "moonshotai/kimi-k2.5",      // Kimi 2.5 (~23s)
        "z-ai/glm-5",                 // GLM 5 (~36s)
        "minimax/minimax-m2.5"        // MiniMax 2.5 (~64s)
      ],
      aggregator: "moonshotai/kimi-k2.5",
      maxTokens: 1200,
      aggregatorMaxTokens: 2500
    },
    free: {
      proposers: [
        "meta-llama/llama-3.3-70b-instruct:free",
        "google/gemini-2.0-flash-exp:free",
        "mistralai/mistral-small-24b-instruct-2501:free",
        "nvidia/llama-3.1-nemotron-70b-instruct:free",
        "qwen/qwen-2.5-72b-instruct:free"
      ],
      aggregator: "meta-llama/llama-3.3-70b-instruct:free",
      maxTokens: 500,
      aggregatorMaxTokens: 1500
    }
  };

  const config = MODELS[tier] || MODELS.paid;
  const { proposers, aggregator, maxTokens, aggregatorMaxTokens } = config;

  console.log(`[MoA] Tier: ${tier.toUpperCase()} | Models: ${proposers.length}`);
  console.log(`[MoA] Prompt: "${prompt.substring(0, 60)}..."\n`);

  // 2. Fetch responses from all models in parallel
  const fetchResponse = async (model) => {
    const startTime = Date.now();
    try {
      const response = await axios.post(BASE_URL, {
        model: model,
        messages: [{ role: "user", content: prompt }],
        max_tokens: maxTokens
      }, {
        headers: {
          "Authorization": `Bearer ${OPENROUTER_API_KEY}`,
          "HTTP-Referer": "https://github.com/openclaw/openclaw",
          "Content-Type": "application/json"
        },
        timeout: 180000
      });
      const elapsed = ((Date.now() - startTime) / 1000).toFixed(1);
      const modelName = model.split('/')[1];
      console.log(`✓ ${modelName} responded (${elapsed}s)`);
      return { model, content: response.data.choices[0].message.content };
    } catch (error) {
      const modelName = model.split('/')[1];
      console.log(`✗ ${modelName}: ${error.response?.data?.error?.message || error.message}`);
      return { model, content: `Error: ${error.message}` };
    }
  };

  const results = await Promise.all(proposers.map(fetchResponse));
  const successCount = results.filter(r => !r.content.startsWith('Error')).length;
  
  console.log(`\n[MoA] Got ${successCount}/${proposers.length} responses. Synthesizing...\n`);

  // 3. Construct the Synthesis Prompt
  const synthesisPrompt = `
You are an expert Aggregator synthesizing insights from multiple AI models.

ORIGINAL QUESTION:
"${prompt}"

RESPONSES FROM ${successCount} MODELS:

${results.filter(r => !r.content.startsWith('Error')).map(r => `--- ${r.model} ---\n${r.content}`).join('\n\n')}

INSTRUCTIONS:
1. Identify the most valuable and unique insights from each response.
2. Resolve any contradictions by prioritizing logical consistency and practical feasibility.
3. Synthesize into a single, definitive answer that captures the best of all responses.
4. Structure your answer clearly with specific recommendations.
5. If a model provided weak or irrelevant content, deprioritize it.
`;

  // 4. Send to Aggregator for the final output
  try {
    const finalResponse = await axios.post(BASE_URL, {
      model: aggregator,
      messages: [{ role: "user", content: synthesisPrompt }],
      max_tokens: aggregatorMaxTokens
    }, {
      headers: {
        "Authorization": `Bearer ${OPENROUTER_API_KEY}`,
        "Content-Type": "application/json"
      },
      timeout: 180000
    });
    return finalResponse.data.choices[0].message.content;
  } catch (error) {
    return `MoA Synthesis Error: ${error.response?.data?.error?.message || error.message}`;
  }
}

// CLI support
if (require.main === module) {
  const args = process.argv.slice(2);
  
  // Check for --free flag
  let tier = 'paid';
  const freeIndex = args.indexOf('--free');
  if (freeIndex !== -1) {
    tier = 'free';
    args.splice(freeIndex, 1);
  }
  
  const prompt = args.join(' ');
  if (!prompt) {
    console.error('Usage: node moa.js "Your question here" [--free]');
    console.error('  Default: Uses paid models (Kimi 2.5, GLM 5, MiniMax 2.5)');
    console.error('  --free:  Uses free models (Llama, Gemini, Mistral, etc.)');
    process.exit(1);
  }
  
  handle({ prompt, tier }).then(result => {
    console.log('='.repeat(60));
    console.log(`MoA SYNTHESIS (${tier.toUpperCase()} TIER)`);
    console.log('='.repeat(60) + '\n');
    console.log(result);
  });
}

module.exports = { handle };
```

