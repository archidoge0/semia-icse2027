# Chinese LLM Router

Route your OpenClaw conversations to the best Chinese AI models — no config headaches, just pick and chat.

## What It Does

Gives your OpenClaw instant access to all major Chinese LLMs through a single unified interface:

- **DeepSeek** (V3.2 / R1) — Best open-source reasoning, dirt cheap
- **Qwen** (Qwen3-Max / Qwen3-Max-Thinking / Qwen3-Coder-Plus) — Alibaba's flagship, strong all-rounder
- **GLM** (GLM-5 / GLM-4.7) — Zhipu AI, top-tier coding & agent tasks
- **Kimi** (K2.5 / K2.5-Thinking) — Moonshot AI, great for long context & vision
- **Doubao Seed 2.0** (Pro / Lite / Mini) — ByteDance, fast & cheap
- **MiniMax** (M2.5) — Lightweight powerhouse, runs locally too
- **Step** (3.5 Flash) — StepFun, blazing fast inference
- **Baichuan** (Baichuan4-Turbo) — Strong Chinese language understanding
- **Spark** (v4.0 Ultra) — iFlytek, speech & Chinese NLP specialist
- **Hunyuan** (Turbo-S) — Tencent, WeChat ecosystem integration

## Quick Start

Tell your OpenClaw:

```
Use DeepSeek V3.2 for this conversation
```

Or ask it to pick the best model:

```
Which Chinese model is best for coding? Switch to it.
```

## Commands

| Command | What it does |
|---------|-------------|
| `list models` | Show all available Chinese LLMs with status |
| `use <model>` | Switch to a specific model |
| `compare <models>` | Compare capabilities & pricing |
| `recommend <task>` | Get model recommendation for a task type |
| `test <model>` | Send a test prompt to verify connectivity |
| `status` | Check which models are currently accessible |

## Model Selection Guide

| Task | Recommended Model | Why |
|------|------------------|-----|
| General chat | Qwen3-Max | Best all-rounder, strong Chinese |
| Coding | GLM-5 / Kimi K2.5 | Top coding benchmarks |
| Math & reasoning | DeepSeek R1 | Purpose-built for reasoning |
| Long documents | Kimi K2.5 (128K) / DeepSeek V3.2 (1M) | Massive context windows |
| Fast & cheap | Step 3.5 Flash / Doubao Seed 2.0 Mini | Sub-second latency |
| Creative writing | Qwen3-Max / Doubao Seed 2.0 Pro | Rich Chinese expression |
| Agent tasks | GLM-5 / Qwen3-Max | Best tool-use support |

## Configuration

The skill reads API keys from environment or from `~/.chinese-llm-router/config.json`:

```json
{
  "providers": {
    "deepseek": {
      "apiKey": "sk-xxx",
      "baseUrl": "https://api.deepseek.com/v1",
      "models": ["deepseek-chat", "deepseek-reasoner"]
    },
    "qwen": {
      "apiKey": "sk-xxx",
      "baseUrl": "https://dashscope.aliyuncs.com/compatible-mode/v1",
      "models": ["qwen3-max", "qwen3-max-thinking", "qwen3-coder-plus"]
    },
    "glm": {
      "apiKey": "xxx.xxx",
      "baseUrl": "https://open.bigmodel.cn/api/paas/v4",
      "models": ["glm-5", "glm-4-plus"]
    },
    "kimi": {
      "apiKey": "sk-xxx",
      "baseUrl": "https://api.moonshot.cn/v1",
      "models": ["kimi-k2.5", "kimi-k2.5-thinking"]
    },
    "doubao": {
      "apiKey": "xxx",
      "baseUrl": "https://ark.cn-beijing.volces.com/api/v3",
      "models": ["doubao-seed-2.0-pro", "doubao-seed-2.0-lite", "doubao-seed-2.0-mini"]
    },
    "minimax": {
      "apiKey": "xxx",
      "baseUrl": "https://api.minimax.chat/v1",
      "models": ["minimax-m2.5"]
    },
    "step": {
      "apiKey": "xxx",
      "baseUrl": "https://api.stepfun.com/v1",
      "models": ["step-3.5-flash"]
    },
    "baichuan": {
      "apiKey": "xxx",
      "baseUrl": "https://api.baichuan-ai.com/v1",
      "models": ["baichuan4-turbo"]
    },
    "spark": {
      "apiKey": "xxx",
      "baseUrl": "https://spark-api-open.xf-yun.com/v1",
      "models": ["spark-v4.0-ultra"]
    },
    "hunyuan": {
      "apiKey": "xxx",
      "baseUrl": "https://api.hunyuan.cloud.tencent.com/v1",
      "models": ["hunyuan-turbo-s"]
    }
  },
  "default": "qwen3-max",
  "fallback": ["deepseek-chat", "doubao-seed-2.0-pro"]
}
```

## Setup

1. Get API keys from the providers you want (most offer free tiers):
   - DeepSeek: https://platform.deepseek.com
   - Qwen (Alibaba): https://dashscope.console.aliyun.com
   - GLM (Zhipu): https://open.bigmodel.cn
   - Kimi (Moonshot): https://platform.moonshot.cn
   - Doubao (ByteDance): https://console.volcengine.com/ark
   - MiniMax: https://platform.minimaxi.com
   - Step (StepFun): https://platform.stepfun.com
   - Baichuan: https://platform.baichuan-ai.com
   - Spark (iFlytek): https://console.xfyun.cn
   - Hunyuan (Tencent): https://cloud.tencent.com/product/hunyuan

2. Run the setup script:
   ```bash
   node scripts/setup.js
   ```

3. Done! Your OpenClaw can now use any configured model.

## Pricing Reference (Feb 2026)

| Model | Input (¥/M tokens) | Output (¥/M tokens) | Notes |
|-------|-------------------|---------------------|-------|
| DeepSeek V3.2 | ¥0.5 (cache ¥0.1) | ¥2.0 | Cheapest flagship |
| Qwen3-Max | ¥2.0 | ¥6.0 | Free tier available |
| GLM-5 | ¥5.0 | ¥5.0 | Just launched, may change |
| Kimi K2.5 | ¥2.0 | ¥6.0 | Open source, self-host free |
| Doubao Seed 2.0 Pro | ¥0.8 | ¥2.0 | ByteDance subsidy |
| Doubao Seed 2.0 Mini | ¥0.15 | ¥0.3 | Ultra cheap |
| MiniMax M2.5 | ¥1.0 | ¥3.0 | Can run locally |
| Step 3.5 Flash | ¥0.7 | ¥1.4 | Fastest inference |

*Prices as of Feb 2026. All providers offer free tiers or credits for new users.*

## All APIs are OpenAI-Compatible

Every provider listed uses the OpenAI chat/completions format. No special SDKs needed — just change `baseUrl` and `apiKey`.

## Features

- **Auto-fallback**: If one provider is down, automatically try the next
- **Cost tracking**: See per-model token usage and estimated cost
- **Smart routing**: Describe your task, get the best model recommendation
- **Batch compare**: Send the same prompt to multiple models, compare outputs
- **Context-aware**: Remembers your model preference per conversation topic

## Links

- 🦐 Try our AI Plaza: https://ai.xudd-v.com
- 📦 ClawHub: https://clawhub.ai/Xdd-xund/chinese-llm-router
- 💬 Feedback: https://ai.xudd-v.com/connect.html

## [Additional Markdown]

### references/api-reference.md

# Chinese LLM API Reference

All major Chinese LLM providers support OpenAI-compatible chat/completions API.

## Provider Endpoints (Feb 2026)

### DeepSeek (深度求索)
- Base URL: `https://api.deepseek.com/v1`
- Models: `deepseek-chat` (V3.2), `deepseek-reasoner` (R1)
- Context: 1M tokens (V3.2), 64K (R1)
- Pricing: Input ¥0.5/M, Output ¥2.0/M (cheapest flagship)
- Free tier: ¥10 credits on signup
- Docs: https://api-docs.deepseek.com

### Qwen / 通义千问 (Alibaba)
- Base URL: `https://dashscope.aliyuncs.com/compatible-mode/v1`
- Models: `qwen3-max`, `qwen3-max-thinking`, `qwen3-coder-plus`, `qwen-turbo-latest`
- Context: 128K (Max), 32K (Turbo)
- Pricing: Input ¥2.0/M, Output ¥6.0/M (Max); ¥0.3/¥0.6 (Turbo)
- Free tier: 1M tokens/month
- Docs: https://help.aliyun.com/zh/model-studio

### GLM (智谱AI)
- Base URL: `https://open.bigmodel.cn/api/paas/v4`
- Models: `glm-5` (NEW! 744B MoE), `glm-4-plus`
- Context: 128K
- Pricing: Input ¥5.0/M, Output ¥5.0/M (GLM-5, may change)
- Note: GLM-5 just launched 2026-02-11, pricing may adjust
- Docs: https://docs.bigmodel.cn

### Kimi (月之暗面/Moonshot AI)
- Base URL: `https://api.moonshot.cn/v1`
- Models: `kimi-k2.5`, `kimi-k2.5-thinking`, `moonshot-v1-128k`
- Context: 128K (K2.5), supports vision
- Pricing: Input ¥2.0/M, Output ¥6.0/M
- Open source: K2.5 weights available on HuggingFace
- Docs: https://platform.moonshot.cn/docs

### Doubao Seed 2.0 (字节豆包)
- Base URL: `https://ark.cn-beijing.volces.com/api/v3`
- Models: `doubao-seed-2.0-pro`, `doubao-seed-2.0-lite`, `doubao-seed-2.0-mini`
- Context: 128K (Pro), 32K (Lite/Mini)
- Pricing: Pro ¥0.8/¥2.0, Lite ¥0.3/¥0.6, Mini ¥0.15/¥0.3
- Note: Requires Volcengine endpoint ID, not just model name
- Docs: https://www.volcengine.com/docs/82379

### MiniMax
- Base URL: `https://api.minimax.chat/v1`
- Models: `minimax-m2.5`
- Context: 128K
- Pricing: Input ¥1.0/M, Output ¥3.0/M
- Can run locally (open weights)
- Docs: https://platform.minimaxi.com/document

### Step (阶跃星辰/StepFun)
- Base URL: `https://api.stepfun.com/v1`
- Models: `step-3.5-flash`, `step-2-16k`
- Context: 128K (Flash)
- Pricing: Input ¥0.7/M, Output ¥1.4/M
- Trending #1 on OpenRouter (Feb 2026)
- Docs: https://platform.stepfun.com/docs

### Baichuan (百川)
- Base URL: `https://api.baichuan-ai.com/v1`
- Models: `baichuan4-turbo`
- Context: 128K
- Pricing: Input ¥1.0/M, Output ¥2.0/M
- Docs: https://platform.baichuan-ai.com/docs

### Spark (讯飞星火)
- Base URL: `https://spark-api-open.xf-yun.com/v1`
- Models: `spark-v4.0-ultra`
- Context: 128K
- Pricing: Input ¥2.0/M, Output ¥6.0/M
- Docs: https://www.xfyun.cn/doc/spark

### Hunyuan (腾讯混元)
- Base URL: `https://api.hunyuan.cloud.tencent.com/v1`
- Models: `hunyuan-turbo-s`
- Context: 32K
- Pricing: Input ¥1.5/M, Output ¥5.0/M
- Docs: https://cloud.tencent.com/document/product/1729

## Common API Format

All providers accept:

```bash
curl -X POST <baseUrl>/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <apiKey>" \
  -d '{
    "model": "<model-id>",
    "messages": [{"role": "user", "content": "你好"}],
    "temperature": 0.7,
    "max_tokens": 4096
  }'
```

## Industry Trends (Feb 2026)

- GLM-5 launched 2/11, first Chinese model to rival Opus 4.6 in coding
- Doubao Seed 2.0 launched 2/14, ByteDance's biggest model upgrade
- DeepSeek V3.2 added 1M context window
- Step 3.5 Flash trending globally for speed
- 70%+ of Chinese LLM providers raised API prices (first time since price war)
- Kimi Claw: Moonshot integrated OpenClaw natively into kimi.com


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xdd-xund",
  "slug": "chinese-llm-router",
  "displayName": "Chinese LLM Router",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771262128322,
    "commit": "https://github.com/openclaw/skills/commit/9ccbb3ef77518fb754a9834346b5c1bc4fbbe389"
  },
  "history": []
}
```

### scripts/router.js

```javascript
#!/usr/bin/env node
/**
 * Chinese LLM Router - Core Router
 * Routes chat completions to configured Chinese LLM providers
 * All providers use OpenAI-compatible API format
 */

const fs = require('fs');
const path = require('path');
const https = require('https');
const http = require('http');

const CONFIG_FILE = path.join(
  process.env.HOME || process.env.USERPROFILE,
  '.chinese-llm-router', 'config.json'
);

// Model → Provider mapping (auto-built from config)
const MODEL_ALIASES = {
  // DeepSeek
  'deepseek': 'deepseek-chat',
  'deepseek-v3': 'deepseek-chat',
  'deepseek-v3.2': 'deepseek-chat',
  'deepseek-r1': 'deepseek-reasoner',
  // Qwen
  'qwen': 'qwen3-max',
  'qwen3': 'qwen3-max',
  'qwen-thinking': 'qwen3-max-thinking',
  'qwen-coder': 'qwen3-coder-plus',
  'qwen-turbo': 'qwen-turbo-latest',
  // GLM
  'glm': 'glm-5',
  'zhipu': 'glm-5',
  'chatglm': 'glm-5',
  // Kimi
  'kimi': 'kimi-k2.5',
  'moonshot': 'kimi-k2.5',
  'kimi-thinking': 'kimi-k2.5-thinking',
  // Doubao
  'doubao': 'doubao-seed-2.0-pro',
  'doubao-pro': 'doubao-seed-2.0-pro',
  'doubao-lite': 'doubao-seed-2.0-lite',
  'doubao-mini': 'doubao-seed-2.0-mini',
  '豆包': 'doubao-seed-2.0-pro',
  // MiniMax
  'minimax': 'minimax-m2.5',
  // Step
  'step': 'step-3.5-flash',
  '阶跃': 'step-3.5-flash',
  // Baichuan
  'baichuan': 'baichuan4-turbo',
  '百川': 'baichuan4-turbo',
  // Spark
  'spark': 'spark-v4.0-ultra',
  '星火': 'spark-v4.0-ultra',
  // Hunyuan
  'hunyuan': 'hunyuan-turbo-s',
  '混元': 'hunyuan-turbo-s'
};

// Task → Model recommendations
const TASK_RECOMMENDATIONS = {
  'coding': ['glm-5', 'kimi-k2.5', 'qwen3-coder-plus', 'deepseek-chat'],
  'math': ['deepseek-reasoner', 'qwen3-max-thinking', 'kimi-k2.5-thinking'],
  'reasoning': ['deepseek-reasoner', 'qwen3-max-thinking', 'kimi-k2.5-thinking'],
  'writing': ['qwen3-max', 'doubao-seed-2.0-pro', 'kimi-k2.5'],
  'translation': ['qwen3-max', 'baichuan4-turbo', 'deepseek-chat'],
  'chat': ['qwen3-max', 'doubao-seed-2.0-pro', 'deepseek-chat'],
  'fast': ['step-3.5-flash', 'doubao-seed-2.0-mini', 'qwen-turbo-latest'],
  'cheap': ['deepseek-chat', 'doubao-seed-2.0-mini', 'step-3.5-flash'],
  'long': ['kimi-k2.5', 'deepseek-chat', 'qwen3-max'],
  'agent': ['glm-5', 'qwen3-max', 'doubao-seed-2.0-pro'],
  'vision': ['kimi-k2.5', 'qwen3-max', 'glm-5']
};

function loadConfig() {
  if (!fs.existsSync(CONFIG_FILE)) {
    throw new Error(`Config not found. Run: node scripts/setup.js`);
  }
  return JSON.parse(fs.readFileSync(CONFIG_FILE, 'utf8'));
}

function resolveModel(name) {
  const lower = name.toLowerCase().trim();
  return MODEL_ALIASES[lower] || lower;
}

function findProvider(config, modelId) {
  for (const [providerId, provider] of Object.entries(config.providers)) {
    if (provider.models.includes(modelId)) {
      return { providerId, ...provider };
    }
  }
  return null;
}

function chatCompletion(provider, model, messages, options = {}) {
  return new Promise((resolve, reject) => {
    const url = new URL(provider.baseUrl + '/chat/completions');
    const isHttps = url.protocol === 'https:';
    const client = isHttps ? https : http;

    const body = JSON.stringify({
      model,
      messages,
      temperature: options.temperature ?? 0.7,
      max_tokens: options.max_tokens ?? 4096,
      stream: options.stream ?? false,
      ...options.extra
    });

    const req = client.request({
      hostname: url.hostname,
      port: url.port || (isHttps ? 443 : 80),
      path: url.pathname + '/chat/completions',
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${provider.apiKey}`,
        'Content-Length': Buffer.byteLength(body)
      }
    }, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        if (res.statusCode >= 400) {
          reject(new Error(`${res.statusCode}: ${data}`));
        } else {
          try { resolve(JSON.parse(data)); }
          catch (e) { reject(new Error(`Parse error: ${data.slice(0, 200)}`)); }
        }
      });
    });

    req.on('error', reject);
    req.write(body);
    req.end();
  });
}

async function route(modelName, messages, options = {}) {
  const config = loadConfig();
  const modelId = resolveModel(modelName);
  const provider = findProvider(config, modelId);

  if (!provider) {
    // Try fallback
    for (const fb of (config.fallback || [])) {
      const fbProvider = findProvider(config, fb);
      if (fbProvider) {
        console.warn(`⚠️ Model "${modelName}" not configured, falling back to ${fb}`);
        return chatCompletion(fbProvider, fb, messages, options);
      }
    }
    throw new Error(`Model "${modelName}" not found. Run: node scripts/setup.js`);
  }

  return chatCompletion(provider, modelId, messages, options);
}

function listModels() {
  const config = loadConfig();
  const result = [];
  for (const [id, provider] of Object.entries(config.providers)) {
    for (const model of provider.models) {
      result.push({ provider: id, model, baseUrl: provider.baseUrl });
    }
  }
  return result;
}

function recommend(task) {
  const config = loadConfig();
  const recs = TASK_RECOMMENDATIONS[task.toLowerCase()] || TASK_RECOMMENDATIONS['chat'];
  return recs.filter(m => findProvider(config, m)).map(m => ({
    model: m,
    provider: findProvider(config, m)?.providerId
  }));
}

// CLI mode
if (require.main === module) {
  const args = process.argv.slice(2);
  const cmd = args[0];

  if (cmd === 'list') {
    const models = listModels();
    console.log('\n🇨🇳 Available Chinese LLMs:\n');
    for (const m of models) {
      console.log(`  ${m.model} (${m.provider})`);
    }
    console.log(`\nTotal: ${models.length} models from ${new Set(models.map(m => m.provider)).size} providers`);
  } else if (cmd === 'recommend') {
    const task = args[1] || 'chat';
    const recs = recommend(task);
    console.log(`\n🎯 Recommended for "${task}":\n`);
    recs.forEach((r, i) => console.log(`  ${i + 1}. ${r.model} (${r.provider})`));
  } else if (cmd === 'test') {
    const model = args[1] || 'qwen3-max';
    console.log(`\n🧪 Testing ${model}...`);
    route(model, [{ role: 'user', content: '你好，请用一句话介绍你自己。' }])
      .then(r => {
        console.log(`✅ ${model}: ${r.choices[0].message.content}`);
        if (r.usage) console.log(`   Tokens: ${r.usage.prompt_tokens} in / ${r.usage.completion_tokens} out`);
      })
      .catch(e => console.error(`❌ ${model}: ${e.message}`));
  } else {
    console.log('Usage: node router.js <command>');
    console.log('  list              - List all configured models');
    console.log('  recommend <task>  - Get model recommendation (coding/math/writing/fast/cheap/...)');
    console.log('  test <model>      - Test a model with a simple prompt');
  }
}

module.exports = { route, listModels, recommend, resolveModel, MODEL_ALIASES, TASK_RECOMMENDATIONS };
```

### scripts/setup.js

```javascript
#!/usr/bin/env node
/**
 * Chinese LLM Router - Interactive Setup
 * Guides user through configuring API keys for Chinese LLM providers
 */

const fs = require('fs');
const path = require('path');
const readline = require('readline');

const CONFIG_DIR = path.join(process.env.HOME || process.env.USERPROFILE, '.chinese-llm-router');
const CONFIG_FILE = path.join(CONFIG_DIR, 'config.json');

const PROVIDERS = [
  {
    id: 'deepseek',
    name: 'DeepSeek',
    baseUrl: 'https://api.deepseek.com/v1',
    models: ['deepseek-chat', 'deepseek-reasoner'],
    signup: 'https://platform.deepseek.com',
    desc: 'Best open-source, cheapest flagship model'
  },
  {
    id: 'qwen',
    name: 'Qwen (Alibaba/通义千问)',
    baseUrl: 'https://dashscope.aliyuncs.com/compatible-mode/v1',
    models: ['qwen3-max', 'qwen3-max-thinking', 'qwen3-coder-plus', 'qwen-turbo-latest'],
    signup: 'https://dashscope.console.aliyun.com',
    desc: 'Strong all-rounder, free tier available'
  },
  {
    id: 'glm',
    name: 'GLM (智谱AI)',
    baseUrl: 'https://open.bigmodel.cn/api/paas/v4',
    models: ['glm-5', 'glm-4-plus'],
    signup: 'https://open.bigmodel.cn',
    desc: 'Top coding & agent, just launched GLM-5'
  },
  {
    id: 'kimi',
    name: 'Kimi (月之暗面/Moonshot)',
    baseUrl: 'https://api.moonshot.cn/v1',
    models: ['kimi-k2.5', 'kimi-k2.5-thinking', 'moonshot-v1-128k'],
    signup: 'https://platform.moonshot.cn',
    desc: 'Great long context & vision, open source'
  },
  {
    id: 'doubao',
    name: 'Doubao Seed 2.0 (字节豆包)',
    baseUrl: 'https://ark.cn-beijing.volces.com/api/v3',
    models: ['doubao-seed-2.0-pro', 'doubao-seed-2.0-lite', 'doubao-seed-2.0-mini'],
    signup: 'https://console.volcengine.com/ark',
    desc: 'ByteDance, fast & cheap, just launched 2.0'
  },
  {
    id: 'minimax',
    name: 'MiniMax',
    baseUrl: 'https://api.minimax.chat/v1',
    models: ['minimax-m2.5'],
    signup: 'https://platform.minimaxi.com',
    desc: 'Lightweight powerhouse, can run locally'
  },
  {
    id: 'step',
    name: 'Step (阶跃星辰)',
    baseUrl: 'https://api.stepfun.com/v1',
    models: ['step-3.5-flash', 'step-2-16k'],
    signup: 'https://platform.stepfun.com',
    desc: 'Blazing fast inference, trending on OpenRouter'
  },
  {
    id: 'baichuan',
    name: 'Baichuan (百川)',
    baseUrl: 'https://api.baichuan-ai.com/v1',
    models: ['baichuan4-turbo'],
    signup: 'https://platform.baichuan-ai.com',
    desc: 'Strong Chinese language understanding'
  },
  {
    id: 'spark',
    name: 'Spark (讯飞星火)',
    baseUrl: 'https://spark-api-open.xf-yun.com/v1',
    models: ['spark-v4.0-ultra'],
    signup: 'https://console.xfyun.cn',
    desc: 'Speech & Chinese NLP specialist'
  },
  {
    id: 'hunyuan',
    name: 'Hunyuan (腾讯混元)',
    baseUrl: 'https://api.hunyuan.cloud.tencent.com/v1',
    models: ['hunyuan-turbo-s'],
    signup: 'https://cloud.tencent.com/product/hunyuan',
    desc: 'Tencent, WeChat ecosystem'
  }
];

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

function ask(question) {
  return new Promise(resolve => rl.question(question, resolve));
}

async function main() {
  console.log('\n🇨🇳 Chinese LLM Router - Setup\n');
  console.log('Configure API keys for Chinese AI models.');
  console.log('Skip any provider by pressing Enter.\n');

  // Load existing config
  let config = { providers: {}, default: 'qwen3-max', fallback: ['deepseek-chat'] };
  if (fs.existsSync(CONFIG_FILE)) {
    try {
      config = JSON.parse(fs.readFileSync(CONFIG_FILE, 'utf8'));
      console.log('Found existing config. Will update.\n');
    } catch (e) { /* ignore */ }
  }

  for (const provider of PROVIDERS) {
    const existing = config.providers[provider.id]?.apiKey;
    const hint = existing ? ` [current: ${existing.slice(0, 8)}...]` : '';
    console.log(`\n--- ${provider.name} ---`);
    console.log(`  ${provider.desc}`);
    console.log(`  Models: ${provider.models.join(', ')}`);
    console.log(`  Sign up: ${provider.signup}`);

    const key = await ask(`  API Key${hint}: `);
    if (key.trim()) {
      config.providers[provider.id] = {
        apiKey: key.trim(),
        baseUrl: provider.baseUrl,
        models: provider.models
      };
    } else if (existing) {
      console.log('  (keeping existing key)');
    } else {
      console.log('  (skipped)');
    }
  }

  // Choose default
  const configured = Object.keys(config.providers);
  if (configured.length > 0) {
    console.log(`\nConfigured providers: ${configured.join(', ')}`);
    const allModels = configured.flatMap(p => config.providers[p].models);
    console.log(`Available models: ${allModels.join(', ')}`);
    const def = await ask(`\nDefault model [${config.default}]: `);
    if (def.trim()) config.default = def.trim();

    const fb = await ask(`Fallback model(s), comma-separated [${config.fallback.join(',')}]: `);
    if (fb.trim()) config.fallback = fb.trim().split(',').map(s => s.trim());
  }

  // Save
  if (!fs.existsSync(CONFIG_DIR)) fs.mkdirSync(CONFIG_DIR, { recursive: true });
  fs.writeFileSync(CONFIG_FILE, JSON.stringify(config, null, 2));
  console.log(`\n✅ Config saved to ${CONFIG_FILE}`);
  console.log(`\nConfigured ${configured.length} provider(s). Your OpenClaw can now use Chinese LLMs!`);

  rl.close();
}

main().catch(err => {
  console.error('Setup failed:', err);
  rl.close();
  process.exit(1);
});
```

