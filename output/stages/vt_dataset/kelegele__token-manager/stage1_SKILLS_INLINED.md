---
name: token-manager
description: Universal LLM Token Manager - Monitor usage and provide cost-saving recommendations for Kimi, OpenAI, Anthropic, Gemini, and local models. Features scheduled monitoring, cross-session tracking, and proactive alerts.
---

# Token Manager

Universal LLM Token Manager with proactive monitoring and analytics.

## When to Use

Use this skill when you need to:
- Monitor LLM API token usage and costs
- Get cost-saving recommendations
- Set up automated balance alerts
- Track usage across multiple sessions
- Generate daily/weekly usage reports

## Quick Start

```bash
cd /path/to/token-manager
export MOONSHOT_API_KEY="your-api-key"

# Generate report
node scripts/manager.js report 11000 146 42000 200000 off 9.26 moonshot kimi-k2.5
```

## Core Features

### 1. Usage Monitoring
Real-time session analysis with cost-saving suggestions.

### 2. Scheduled Alerts (P0)
Automatic balance monitoring with proactive notifications.

### 3. Built-in Tool Integration (P1)
Register as OpenClaw tool for seamless usage.

### 4. Cross-Session Analytics (P2)
Track spending patterns and generate reports.

## Supported Providers

| Provider | Balance Query | Token Estimate | Pricing |
|----------|---------------|----------------|---------|
| Kimi/Moonshot | ✅ API | ✅ API | ¥12/1M tokens |
| OpenAI | ❌ Console | ❌ Approx | USD/1M tokens |
| Anthropic/Claude | ❌ Console | ❌ Approx | USD/1M tokens |
| Google/Gemini | ❌ Console | ❌ Approx | USD/1M tokens |
| Ollama/Local | N/A Free | N/A | FREE |

## Cost-Saving Recommendations

### Context Management
| Scenario | Recommendation | Action |
|----------|----------------|--------|
| Context > 80% | 🚨 Critical: Must compact immediately | `/compact` |
| Context > 50% | 📊 Suggest: Consider compacting | `/compact` |
| Session > 50k tokens | ⚠️ Warning: Split tasks now | `/spawn` |
| Session > 20k tokens | 💡 Tip: Use sub-agents for large tasks | `/spawn` |

### Reasoning Optimization
| Scenario | Recommendation | Action |
|----------|----------------|--------|
| Reasoning ON + small task (<5k tokens) | 💡 Can disable to save 20-30% | `/thinking off` |
| Reasoning ON + complex task | ✅ Keep on for quality | Keep |

### Provider-Specific Tips
| Scenario | Recommendation |
|----------|----------------|
| Balance < ¥5 | 🚨 Enable save mode, avoid large tasks |
| Using GPT-4 | 💡 Consider GPT-4o-mini for 10x savings |
| Using Claude Opus | 💡 Consider Claude Sonnet for 5x savings |
| Running Ollama | 🎉 Free! No API costs |

## Commands

### Manager (Core)
```bash
node scripts/manager.js report <tokensIn> <tokensOut> <contextUsed> <contextMax> <thinking> [balance] [provider] [model] [apiKey]
node scripts/manager.js balance [provider] [apiKey]
node scripts/manager.js estimate <provider> <inputTokens> <outputTokens> [model]
node scripts/manager.js providers
node scripts/manager.js history
```

### Scheduler (P0 - Cron Alerts)
```bash
# Check balance and alert if below threshold
node scripts/scheduler.js check <provider> <threshold>

# View alert statistics
node scripts/scheduler.js stats
```

### Session Tracker (P2 - Analytics)
```bash
# Record session for tracking
node scripts/session-tracker.js record <provider> <model> <tokensIn> <tokensOut> <cost> [currency]

# Generate reports
node scripts/session-tracker.js daily [date]
node scripts/session-tracker.js weekly
node scripts/session-tracker.js recommend
```

## P0: Scheduled Monitoring & Alerts

Setup automatic balance monitoring with cron jobs.

### Setup Cron Job

```bash
# Check every hour, alert if below ¥5
openclaw cron add \
  --name "token-balance-check" \
  --schedule "0 * * * *" \
  --command "cd /path/to/token-manager && node scripts/scheduler.js check moonshot 5"
```

### Alert Rules

| Condition | Action | Cooldown |
|-----------|--------|----------|
| Balance < threshold | Send alert | 1 hour |
| Balance < ¥1 | Send urgent alert | 30 min |
| 3 alerts in 24h | Suggest adding funds | - |

### Alert Output

When triggered, outputs JSON:
```json
{
  "alert": true,
  "balance": 3.50,
  "threshold": 5,
  "messages": {
    "en": "🚨 [URGENT] Token Manager Alert...",
    "cn": "🚨 [紧急] Token 管家提醒..."
  }
}
```

## P1: Tool Integration

Register as OpenClaw tool for direct usage.

### Tool Configuration

Add to `openclaw.json`:
```json
{
  "tools": {
    "token_status": {
      "command": "cd /path/to/token-manager && node scripts/manager.js report",
      "description": "Check current token usage and costs"
    },
    "token_balance": {
      "command": "cd /path/to/token-manager && node scripts/manager.js balance",
      "description": "Query account balance"
    }
  }
}
```

### Usage After Registration

```bash
# Direct commands
openclaw tool token_status 11000 146 42000 200000 off 9.26 moonshot
openclaw tool token_balance moonshot
```

## P2: Cross-Session Tracking

Track usage patterns across multiple sessions.

### Recording Sessions

Automatically or manually record each session:
```bash
node scripts/session-tracker.js record moonshot kimi-k2.5 5000 500 0.06 CNY
```

### Daily Report

```bash
node scripts/session-tracker.js daily
# Output: Total tokens, cost, session count, provider breakdown
```

### Weekly Report

```bash
node scripts/session-tracker.js weekly
# Output: 7-day summary with trend analysis
```

### Smart Recommendations

```bash
node scripts/session-tracker.js recommend
# Analyzes patterns and suggests optimizations
```

## Environment Variables

- `MOONSHOT_API_KEY` - Kimi/Moonshot API key
- `OPENAI_API_KEY` - OpenAI API key (optional)
- `ANTHROPIC_API_KEY` - Anthropic API key (optional)

## Security

- API keys read from environment variables only
- All data stored locally in `.data/` directory
- No data uploaded to third-party servers
- Network requests only to official LLM APIs
- Alert state persisted locally with cooldown logic

## Pricing Reference

### Kimi/Moonshot
- K2.5: ¥12 / 1M tokens

### OpenAI
- GPT-4o: $2.5 / $10 per 1M
- GPT-4o-mini: $0.15 / $0.6 per 1M
- GPT-3.5-turbo: $0.5 / $1.5 per 1M

### Anthropic
- Claude 3.5 Sonnet: $3 / $15 per 1M
- Claude 3 Opus: $15 / $75 per 1M
- Claude 3 Haiku: $0.25 / $1.25 per 1M

### Google Gemini
- Gemini 1.5 Pro: $3.5 / $10.5 per 1M
- Gemini 1.5 Flash: $0.35 / $1.05 per 1M

### Ollama
- Local execution: FREE

---

---

# Token 管家

通用 LLM Token 管理工具，支持主动监控和数据分析。

## 使用场景

在以下情况使用此 skill：
- 监控 LLM API token 使用和费用
- 获取省钱优化建议
- 设置自动余额提醒
- 追踪多会话使用模式
- 生成每日/每周使用报告

## 快速开始

```bash
cd /path/to/token-manager
export MOONSHOT_API_KEY="your-api-key"

# 生成报告
node scripts/manager.js report 11000 146 42000 200000 off 9.26 moonshot kimi-k2.5
```

## 核心功能

### 1. 使用监控
实时会话分析，提供省钱建议。

### 2. 定时提醒 (P0)
自动余额监控，主动通知。

### 3. 工具集成 (P1)
注册为 OpenClaw 工具，无缝使用。

### 4. 跨会话分析 (P2)
追踪消费模式，生成报告。

## 支持的提供商

| 提供商 | 余额查询 | Token 估算 | 价格 |
|--------|----------|------------|------|
| Kimi/Moonshot | ✅ API | ✅ API | ¥12/百万 |
| OpenAI | ❌ 控制台 | ❌ 估算 | USD/百万 |
| Anthropic/Claude | ❌ 控制台 | ❌ 估算 | USD/百万 |
| Google/Gemini | ❌ 控制台 | ❌ 估算 | USD/百万 |
| Ollama/本地 | N/A 免费 | N/A | 免费 |

## 省钱优化建议

### 上下文管理
| 场景 | 建议 | 操作 |
|------|------|------|
| 上下文 > 80% | 🚨 紧急：必须立即压缩 | `/compact` |
| 上下文 > 50% | 📊 建议：适时压缩 | `/compact` |
| 会话 > 50k tokens | ⚠️ 警告：立即拆分任务 | `/spawn` |
| 会话 > 20k tokens | 💡 提示：大任务使用子代理 | `/spawn` |

### 推理优化
| 场景 | 建议 | 操作 |
|------|------|------|
| Reasoning 开启 + 小任务 (<5k tokens) | 💡 可关闭节省 20-30% | `/thinking off` |
| Reasoning 开启 + 复杂任务 | ✅ 保持开启确保质量 | 保持 |

### 提供商特定建议
| 场景 | 建议 |
|------|------|
| 余额 < ¥5 | 🚨 开启省钱模式，避免大任务 |
| 使用 GPT-4 | 💡 考虑 GPT-4o-mini 省 10 倍 |
| 使用 Claude Opus | 💡 考虑 Claude Sonnet 省 5 倍 |
| 运行 Ollama | 🎉 免费！无 API 费用 |

## 命令

### 管理器（核心）
```bash
node scripts/manager.js report <输入tokens> <输出tokens> <上下文已用> <上下文上限> <推理状态> [余额] [提供商] [模型] [apiKey]
node scripts/manager.js balance [提供商] [apiKey]
node scripts/manager.js estimate <提供商> <输入tokens> <输出tokens> [模型]
node scripts/manager.js providers
node scripts/manager.js history
```

### 调度器 (P0 - 定时提醒)
```bash
# 检查余额，低于阈值时提醒
node scripts/scheduler.js check <提供商> <阈值>

# 查看提醒统计
node scripts/scheduler.js stats
```

### 会话追踪器 (P2 - 分析)
```bash
# 记录会话
node scripts/session-tracker.js record <提供商> <模型> <输入tokens> <输出tokens> <费用> [货币]

# 生成报告
node scripts/session-tracker.js daily [日期]
node scripts/session-tracker.js weekly
node scripts/session-tracker.js recommend
```

## P0: 定时监控与提醒

使用 cron 设置自动余额监控。

### 设置定时任务

```bash
# 每小时检查，低于 ¥5 时提醒
openclaw cron add \
  --name "token-balance-check" \
  --schedule "0 * * * *" \
  --command "cd /path/to/token-manager && node scripts/scheduler.js check moonshot 5"
```

### 提醒规则

| 条件 | 动作 | 冷却时间 |
|------|------|----------|
| 余额 < 阈值 | 发送提醒 | 1 小时 |
| 余额 < ¥1 | 发送紧急提醒 | 30 分钟 |
| 24 小时内 3 次提醒 | 建议充值 | - |

### 提醒输出

触发时输出 JSON：
```json
{
  "alert": true,
  "balance": 3.50,
  "threshold": 5,
  "messages": {
    "en": "🚨 [URGENT] Token Manager Alert...",
    "cn": "🚨 [紧急] Token 管家提醒..."
  }
}
```

## P1: 工具集成

注册为 OpenClaw 工具直接使用。

### 工具配置

添加到 `openclaw.json`：
```json
{
  "tools": {
    "token_status": {
      "command": "cd /path/to/token-manager && node scripts/manager.js report",
      "description": "Check current token usage and costs"
    },
    "token_balance": {
      "command": "cd /path/to/token-manager && node scripts/manager.js balance",
      "description": "Query account balance"
    }
  }
}
```

### 注册后使用

```bash
# 直接命令
openclaw tool token_status 11000 146 42000 200000 off 9.26 moonshot
openclaw tool token_balance moonshot
```

## P2: 跨会话追踪

追踪多会话使用模式。

### 记录会话

自动或手动记录每个会话：
```bash
node scripts/session-tracker.js record moonshot kimi-k2.5 5000 500 0.06 CNY
```

### 每日报告

```bash
node scripts/session-tracker.js daily
# 输出：总 token、费用、会话数、提供商分布
```

### 每周报告

```bash
node scripts/session-tracker.js weekly
# 输出：7 天摘要及趋势分析
```

### 智能建议

```bash
node scripts/session-tracker.js recommend
# 分析模式并提供优化建议
```

## 环境变量

- `MOONSHOT_API_KEY` - Kimi/Moonshot API 密钥
- `OPENAI_API_KEY` - OpenAI API 密钥（可选）
- `ANTHROPIC_API_KEY` - Anthropic API 密钥（可选）

## 安全说明

- API 密钥仅从环境变量读取
- 所有数据本地存储在 `.data/` 目录
- 无数据上传到第三方服务器
- 网络请求仅访问官方 LLM API
- 提醒状态本地持久化，带冷却逻辑

## 价格参考

### Kimi/Moonshot
- K2.5: ¥12 / 百万 tokens

### OpenAI
- GPT-4o: $2.5 / $10 每百万
- GPT-4o-mini: $0.15 / $0.6 每百万
- GPT-3.5-turbo: $0.5 / $1.5 每百万

### Anthropic
- Claude 3.5 Sonnet: $3 / $15 每百万
- Claude 3 Opus: $15 / $75 每百万
- Claude 3 Haiku: $0.25 / $1.25 每百万

### Google Gemini
- Gemini 1.5 Pro: $3.5 / $10.5 每百万
- Gemini 1.5 Flash: $0.35 / $1.05 每百万

### Ollama
- 本地运行：免费

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kelegele",
  "slug": "token-manager",
  "displayName": "Token Manager",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1770828326059,
    "commit": "https://github.com/openclaw/skills/commit/f00a9e9c5811a35b9c2160458d12fd5a94df4886"
  },
  "history": []
}
```

### scripts/manager.js

```javascript
#!/usr/bin/env node
/**
 * Token Manager - 通用 LLM Token 管家
 * 支持多模型：Kimi/Moonshot, OpenAI, Anthropic, Google, 本地模型等
 * 
 * 🔒 安全说明 / Security Notice:
 * - API Keys 只从环境变量读取，从不硬编码
 * - 所有数据存储在本地 .data/ 目录，不上传到第三方
 * - 网络请求仅访问官方 LLM API，无其他外联
 * - 不包含任何恶意代码或数据收集
 */

const https = require('https');
const http = require('http');
const fs = require('fs');
const path = require('path');

const DATA_DIR = path.join(__dirname, '..', '.data');
const CONFIG_FILE = path.join(DATA_DIR, 'config.json');
const LOG_FILE = path.join(DATA_DIR, 'token-usage.json');

// 默认配置
const DEFAULT_CONFIG = {
  providers: {
    moonshot: {
      name: 'Kimi/Moonshot',
      baseUrl: 'api.moonshot.cn',
      protocol: 'https',
      balanceEndpoint: '/v1/users/me/balance',
      tokenEstimateEndpoint: '/v1/tokenizers/estimate-token-count',
      modelsEndpoint: '/v1/models',
      supportsBalance: true,
      supportsTokenEstimate: true,
      pricing: { input: 12, output: 12, unit: 'CNY', per: 1000000 } // ¥12/百万
    },
    openai: {
      name: 'OpenAI',
      baseUrl: 'api.openai.com',
      protocol: 'https',
      usageEndpoint: '/v1/usage',
      modelsEndpoint: '/v1/models',
      supportsBalance: false, // 需要登录控制台查看
      supportsTokenEstimate: false, // 用 tiktoken 本地估算
      pricing: { 
        'gpt-4o': { input: 2.5, output: 10, unit: 'USD', per: 1000000 },
        'gpt-4o-mini': { input: 0.15, output: 0.6, unit: 'USD', per: 1000000 },
        'gpt-3.5-turbo': { input: 0.5, output: 1.5, unit: 'USD', per: 1000000 }
      }
    },
    anthropic: {
      name: 'Anthropic/Claude',
      baseUrl: 'api.anthropic.com',
      protocol: 'https',
      supportsBalance: false,
      supportsTokenEstimate: false,
      pricing: {
        'claude-3-5-sonnet': { input: 3, output: 15, unit: 'USD', per: 1000000 },
        'claude-3-opus': { input: 15, output: 75, unit: 'USD', per: 1000000 },
        'claude-3-haiku': { input: 0.25, output: 1.25, unit: 'USD', per: 1000000 }
      }
    },
    gemini: {
      name: 'Google/Gemini',
      baseUrl: 'generativelanguage.googleapis.com',
      protocol: 'https',
      supportsBalance: false,
      supportsTokenEstimate: false,
      pricing: {
        'gemini-1.5-pro': { input: 3.5, output: 10.5, unit: 'USD', per: 1000000 },
        'gemini-1.5-flash': { input: 0.35, output: 1.05, unit: 'USD', per: 1000000 }
      }
    },
    ollama: {
      name: 'Ollama/本地模型',
      baseUrl: 'localhost:11434',
      protocol: 'http',
      supportsBalance: false, // 本地免费
      supportsTokenEstimate: false,
      pricing: { input: 0, output: 0, unit: 'FREE', per: 1 }
    }
  },
  activeProvider: 'moonshot'
};

// 初始化数据目录
if (!fs.existsSync(DATA_DIR)) {
  fs.mkdirSync(DATA_DIR, { recursive: true });
}

// 加载/创建配置
function loadConfig() {
  try {
    if (fs.existsSync(CONFIG_FILE)) {
      const saved = JSON.parse(fs.readFileSync(CONFIG_FILE, 'utf8'));
      return { ...DEFAULT_CONFIG, ...saved };
    }
  } catch (e) {}
  return DEFAULT_CONFIG;
}

function saveConfig(config) {
  fs.writeFileSync(CONFIG_FILE, JSON.stringify(config, null, 2));
}

// 加载历史
function loadHistory() {
  try {
    if (fs.existsSync(LOG_FILE)) {
      return JSON.parse(fs.readFileSync(LOG_FILE, 'utf8'));
    }
  } catch (e) {}
  return { sessions: [], daily: {}, alerts: [] };
}

function saveHistory(data) {
  fs.writeFileSync(LOG_FILE, JSON.stringify(data, null, 2));
}

// 通用 HTTP 请求
function makeRequest(config, path, method = 'GET', postData = null, headers = {}) {
  return new Promise((resolve) => {
    const lib = config.protocol === 'https' ? https : http;
    const options = {
      hostname: config.baseUrl,
      path: path,
      method: method,
      headers: {
        'Content-Type': 'application/json',
        ...headers
      },
      timeout: 10000
    };

    const req = lib.request(options, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        try {
          const parsed = JSON.parse(data);
          resolve({ success: true, data: parsed, status: res.statusCode });
        } catch (e) {
          resolve({ success: false, error: 'Parse error', raw: data });
        }
      });
    });

    req.on('error', (e) => resolve({ success: false, error: e.message }));
    req.on('timeout', () => {
      req.destroy();
      resolve({ success: false, error: 'Timeout' });
    });

    if (postData) {
      req.write(JSON.stringify(postData));
    }
    req.end();
  });
}

// 查询余额（支持多提供商）
async function queryBalance(providerName, apiKey) {
  const config = loadConfig().providers[providerName];
  if (!config) return { success: false, error: 'Unknown provider' };
  
  if (!config.supportsBalance) {
    return { 
      success: false, 
      error: 'Provider does not support balance query via API',
      hint: 'Please check balance in console',
      consoleUrl: getConsoleUrl(providerName)
    };
  }

  try {
    switch (providerName) {
      case 'moonshot':
        const result = await makeRequest(
          config, 
          config.balanceEndpoint, 
          'GET', 
          null, 
          { 'Authorization': `Bearer ${apiKey}` }
        );
        if (result.success && result.data.data) {
          return {
            success: true,
            provider: config.name,
            balance: result.data.data.available_balance || 0,
            cash: result.data.data.cash_balance || 0,
            voucher: result.data.data.voucher_balance || 0,
            currency: 'CNY'
          };
        }
        return { success: false, error: 'Invalid response' };
      
      default:
        return { success: false, error: 'Not implemented' };
    }
  } catch (error) {
    return { success: false, error: error.message };
  }
}

// 估算 Token（支持多提供商）
async function estimateTokens(providerName, text, model, apiKey) {
  const config = loadConfig().providers[providerName];
  if (!config) return { success: false, error: 'Unknown provider' };
  
  // 如果没有 API 支持，使用简单的字符估算（粗略）
  if (!config.supportsTokenEstimate) {
    // 粗略估算：1 token ≈ 4 字符（中文约 1.5 token/字）
    const charCount = typeof text === 'string' ? text.length : JSON.stringify(text).length;
    const estimated = Math.ceil(charCount / 4 * 1.5);
    return {
      success: true,
      provider: config.name,
      total_tokens: estimated,
      model: model || 'unknown',
      note: 'Estimated (provider does not support token counting API)',
      method: 'approximation'
    };
  }

  try {
    switch (providerName) {
      case 'moonshot':
        const messages = Array.isArray(text) 
          ? text 
          : [{ role: 'user', content: text }];
        
        const result = await makeRequest(
          config,
          config.tokenEstimateEndpoint,
          'POST',
          { model: model || 'kimi-k2.5', messages },
          { 'Authorization': `Bearer ${apiKey}` }
        );
        
        if (result.success && result.data.data) {
          return {
            success: true,
            provider: config.name,
            total_tokens: result.data.data.total_tokens || 0,
            model: model || 'kimi-k2.5',
            method: 'api'
          };
        }
        return { success: false, error: 'Invalid response' };
      
      default:
        return { success: false, error: 'Not implemented' };
    }
  } catch (error) {
    return { success: false, error: error.message };
  }
}

// 获取控制台链接
function getConsoleUrl(provider) {
  const urls = {
    moonshot: 'https://platform.moonshot.cn/console',
    openai: 'https://platform.openai.com/usage',
    anthropic: 'https://console.anthropic.com/',
    gemini: 'https://ai.google.dev/'
  };
  return urls[provider] || 'N/A';
}

// 获取模型价格
function getPricing(provider, model) {
  const config = loadConfig().providers[provider];
  if (!config) return null;
  
  const pricing = config.pricing;
  if (!pricing) return null;
  
  // 如果是统一价格（包括 FREE）
  if (pricing.unit === 'FREE' || (typeof pricing.input === 'number' && typeof pricing.output === 'number')) {
    return { ...pricing, model: 'all' };
  }
  
  // 如果是按模型定价
  if (model && pricing[model]) {
    return { ...pricing[model], model };
  }
  
  // 返回第一个可用价格
  const firstModel = Object.keys(pricing)[0];
  return firstModel ? { ...pricing[firstModel], model: firstModel } : null;
}

// 估算费用
function estimateCost(tokensIn, tokensOut, provider, model) {
  const pricing = getPricing(provider, model);
  if (!pricing || pricing.unit === 'FREE') {
    return { input: 0, output: 0, total: 0, currency: 'FREE' };
  }
  
  const costIn = (tokensIn / pricing.per) * pricing.input;
  const costOut = (tokensOut / pricing.per) * pricing.output;
  return {
    input: costIn,
    output: costOut,
    total: costIn + costOut,
    currency: pricing.unit,
    model: pricing.model
  };
}

// 智能分析建议
function analyzeUsage(sessionData, history, provider) {
  const suggestions = [];
  const warnings = [];
  const providerConfig = loadConfig().providers[provider];
  
  // 1. 上下文检查
  const contextRatio = sessionData.contextUsed / sessionData.contextMax;
  if (contextRatio > 0.8) {
    warnings.push({
      level: 'critical',
      message: '🚨 Context 80%+ full! Must compact immediately',
      messageCn: '🚨 上下文即将满载 (80%+)，必须压缩或清理',
      action: 'compact'
    });
  } else if (contextRatio > 0.5) {
    suggestions.push({
      priority: 'medium',
      message: `📚 Context ${(contextRatio * 100).toFixed(0)}% used, consider compacting`,
      messageCn: `📚 上下文使用 ${(contextRatio * 100).toFixed(0)}%，建议适时压缩`,
      action: 'compact'
    });
  }
  
  // 2. 会话大小检查
  const totalTokens = sessionData.tokensIn + sessionData.tokensOut;
  if (totalTokens > 50000) {
    warnings.push({
      level: 'high',
      message: '⚠️ Session 50k+ tokens! Split tasks now',
      messageCn: '⚠️ 当前会话已用 50k+ tokens，建议立即压缩或拆分任务',
      action: 'spawn'
    });
  } else if (totalTokens > 20000) {
    suggestions.push({
      priority: 'high',
      message: '📊 Large session (20k+), use sub-agents',
      messageCn: '📊 会话较大 (20k+ tokens)，建议拆分复杂任务到子代理',
      action: 'spawn'
    });
  }
  
  // 3. Reasoning 检查
  if (sessionData.thinking === 'on' || sessionData.reasoning === true) {
    if (sessionData.tokensIn < 5000) {
      suggestions.push({
        priority: 'low',
        message: '💡 Simple task? Disable reasoning to save 20-30%',
        messageCn: '💡 简单任务可关闭 reasoning 节省 20-30% token',
        action: 'thinking_off'
      });
    } else {
      suggestions.push({
        priority: 'info',
        message: '✅ Reasoning enabled, good for complex tasks',
        messageCn: '✅ Reasoning 开启中，适合复杂任务',
        action: 'keep'
      });
    }
  }
  
  // 4. 余额检查
  if (sessionData.balance !== undefined && sessionData.balance < 5) {
    warnings.push({
      level: 'critical',
      message: `🚨 Low balance ¥${sessionData.balance.toFixed(2)}! Enable save mode`,
      messageCn: `🚨 余额仅剩 ¥${sessionData.balance.toFixed(2)}，建议充值或开启省钱模式`,
      action: 'save_mode'
    });
  }
  
  // 5. 提供商特定建议
  if (providerConfig && providerConfig.name === 'Ollama/本地模型') {
    suggestions.push({
      priority: 'info',
      message: '🏠 Local model - no API costs!',
      messageCn: '🏠 本地模型运行，无 API 费用！',
      action: 'none'
    });
  }
  
  return { suggestions, warnings };
}

// 生成完整报告
async function generateReport(sessionData, provider = 'moonshot', apiKey) {
  const history = loadHistory();
  const providerConfig = loadConfig().providers[provider];
  
  // 查询余额（如果支持）
  let balanceInfo = null;
  if (apiKey) {
    balanceInfo = await queryBalance(provider, apiKey);
  }
  
  // 计算费用
  const cost = estimateCost(
    sessionData.tokensIn, 
    sessionData.tokensOut, 
    provider, 
    sessionData.model
  );
  
  const report = {
    timestamp: new Date().toISOString(),
    provider: {
      id: provider,
      name: providerConfig?.name || provider
    },
    session: {
      ...sessionData,
      cost: {
        ...cost,
        inputFormatted: cost.currency === 'FREE' ? 'FREE' : `${cost.currency === 'CNY' ? '¥' : '$'}${cost.input.toFixed(4)}`,
        outputFormatted: cost.currency === 'FREE' ? 'FREE' : `${cost.currency === 'CNY' ? '¥' : '$'}${cost.output.toFixed(4)}`,
        totalFormatted: cost.currency === 'FREE' ? 'FREE' : `${cost.currency === 'CNY' ? '¥' : '$'}${cost.total.toFixed(4)}`
      }
    },
    balance: balanceInfo?.success ? {
      available: balanceInfo.balance,
      currency: balanceInfo.currency,
      consoleUrl: getConsoleUrl(provider)
    } : { 
      note: balanceInfo?.error || 'API key not provided',
      consoleUrl: getConsoleUrl(provider)
    },
    analysis: analyzeUsage(sessionData, history, provider),
    quickActions: generateQuickActions(sessionData, provider)
  };
  
  // 保存历史
  history.sessions.push({
    time: report.timestamp,
    provider,
    tokens: sessionData.tokensIn + sessionData.tokensOut,
    cost: cost.total,
    currency: cost.currency
  });
  saveHistory(history);
  
  return report;
}

// 生成快捷操作
function generateQuickActions(sessionData, provider) {
  const actions = [];
  const contextRatio = sessionData.contextUsed / sessionData.contextMax;
  
  if (contextRatio > 0.5) {
    actions.push({
      name: 'Compact Context',
      nameCn: '压缩上下文',
      command: '/compact',
      description: 'Reduce context size'
    });
  }
  
  if ((sessionData.tokensIn + sessionData.tokensOut) > 15000) {
    actions.push({
      name: 'Spawn Sub-agent',
      nameCn: '拆分子代理',
      command: '/spawn <task>',
      description: 'Offload to new session'
    });
  }
  
  if (sessionData.thinking === 'on') {
    actions.push({
      name: 'Disable Reasoning',
      nameCn: '关闭推理',
      command: '/thinking off',
      description: 'Save 20-30% tokens'
    });
  }
  
  return actions;
}

// CLI 模式
async function main() {
  const args = process.argv.slice(2);
  const command = args[0];
  const config = loadConfig();
  
  switch (command) {
    case 'report':
      // report <tokensIn> <tokensOut> <contextUsed> <contextMax> <thinking> [balance] [provider] [model] [apiKey]
      const sessionData = {
        tokensIn: parseInt(args[1]) || 0,
        tokensOut: parseInt(args[2]) || 0,
        contextUsed: parseInt(args[3]) || 0,
        contextMax: parseInt(args[4]) || 200000,
        thinking: args[5] || 'off',
        balance: parseFloat(args[6]) || 0,
        model: args[8] || 'kimi-k2.5'
      };
      const provider = args[7] || config.activeProvider || 'moonshot';
      const apiKey = args[9] || process.env.MOONSHOT_API_KEY || process.env.OPENAI_API_KEY;
      
      const report = await generateReport(sessionData, provider, apiKey);
      console.log(JSON.stringify(report, null, 2));
      break;
    
    case 'balance':
      const p = args[1] || config.activeProvider;
      const key = args[2] || process.env.MOONSHOT_API_KEY;
      const bal = await queryBalance(p, key);
      console.log(JSON.stringify(bal, null, 2));
      break;
    
    case 'estimate':
      // estimate <provider> <tokensIn> <tokensOut> [model]
      const prov = args[1] || 'moonshot';
      const tIn = parseInt(args[2]) || 0;
      const tOut = parseInt(args[3]) || 0;
      const mdl = args[4];
      const est = estimateCost(tIn, tOut, prov, mdl);
      console.log(JSON.stringify({
        provider: prov,
        tokens: { in: tIn, out: tOut },
        cost: est
      }, null, 2));
      break;
    
    case 'providers':
      console.log(JSON.stringify({
        providers: Object.keys(config.providers).map(k => ({
          id: k,
          name: config.providers[k].name,
          supportsBalance: config.providers[k].supportsBalance,
          supportsTokenEstimate: config.providers[k].supportsTokenEstimate,
          consoleUrl: getConsoleUrl(k)
        }))
      }, null, 2));
      break;
    
    case 'set-provider':
      config.activeProvider = args[1];
      saveConfig(config);
      console.log(JSON.stringify({ success: true, activeProvider: args[1] }));
      break;
    
    case 'history':
      const hist = loadHistory();
      console.log(JSON.stringify(hist, null, 2));
      break;
    
    default:
      console.log(JSON.stringify({
        usage: 'node manager.js <command> [args]',
        commands: {
          report: '生成完整报告 (tokensIn tokensOut contextUsed contextMax thinking balance provider model apiKey)',
          balance: '查询余额 (provider apiKey)',
          estimate: '估算费用 (provider tokensIn tokensOut model)',
          providers: '列出支持的提供商',
          'set-provider': '设置默认提供商 (provider)',
          history: '显示使用历史'
        }
      }, null, 2));
  }
}

module.exports = {
  generateReport,
  queryBalance,
  estimateTokens,
  estimateCost,
  analyzeUsage,
  getPricing,
  loadConfig,
  saveConfig
};

if (require.main === module) {
  main();
}
```

### scripts/scheduler.js

```javascript
#!/usr/bin/env node
/**
 * Token Scheduler - Scheduled Monitoring & Alerts
 * 
 * Auto-checks balance and sends proactive alerts when thresholds are met.
 * 
 * Security Notice:
 * - Reads API keys from environment variables only
 * - Stores alert state locally in .data/
 * - Sends messages only to configured channels (no external data leak)
 */

const fs = require('fs');
const path = require('path');
const { queryBalance } = require('./manager.js');

const DATA_DIR = path.join(__dirname, '..', '.data');
const ALERT_STATE_FILE = path.join(DATA_DIR, 'alert-state.json');

// Ensure data directory exists
if (!fs.existsSync(DATA_DIR)) {
  fs.mkdirSync(DATA_DIR, { recursive: true });
}

// Load alert state
function loadState() {
  try {
    if (fs.existsSync(ALERT_STATE_FILE)) {
      return JSON.parse(fs.readFileSync(ALERT_STATE_FILE, 'utf8'));
    }
  } catch (e) {}
  return { 
    lastAlert: null, 
    alertCount: 0,
    lastBalance: null,
    history: []
  };
}

function saveState(state) {
  fs.writeFileSync(ALERT_STATE_FILE, JSON.stringify(state, null, 2));
}

// Format alert message
function formatAlert(balance, threshold, provider) {
  const emoji = balance < 1 ? '🚨' : balance < threshold ? '⚠️' : '💡';
  const urgency = balance < 1 ? 'URGENT' : balance < threshold ? 'WARNING' : 'NOTICE';
  
  return {
    en: `${emoji} [${urgency}] Token Manager Alert
Provider: ${provider}
Current Balance: ¥${balance.toFixed(2)}
Threshold: ¥${threshold}

Recommendations:
${balance < 1 ? '- Add funds immediately' : '- Consider adding funds'}
- Enable save mode: /thinking off
- Use sub-agents for large tasks
- Switch to cheaper models (GPT-4o-mini, Claude Haiku)`,
    
    cn: `${emoji} [${urgency === 'URGENT' ? '紧急' : urgency === 'WARNING' ? '警告' : '提醒'}] Token 管家提醒
提供商: ${provider}
当前余额: ¥${balance.toFixed(2)}
阈值: ¥${threshold}

建议:
${balance < 1 ? '- 立即充值' : '- 考虑充值'}
- 开启省钱模式: /thinking off
- 大任务使用子代理
- 切换到更便宜的模型 (GPT-4o-mini, Claude Haiku)`
  };
}

// Check balance and alert if needed
async function checkAndAlert(provider, threshold) {
  const state = loadState();
  const apiKey = process.env.MOONSHOT_API_KEY || 
                 process.env.OPENAI_API_KEY || 
                 process.env.ANTHROPIC_API_KEY;
  
  if (!apiKey) {
    return { 
      success: false, 
      error: 'No API key found in environment variables' 
    };
  }
  
  const balance = await queryBalance(provider, apiKey);
  
  if (!balance.success) {
    return { 
      success: false, 
      error: balance.error 
    };
  }
  
  // Record history
  state.history.push({
    timestamp: new Date().toISOString(),
    provider,
    balance: balance.balance
  });
  
  // Keep only last 30 days
  const thirtyDaysAgo = new Date();
  thirtyDaysAgo.setDate(thirtyDaysAgo.getDate() - 30);
  state.history = state.history.filter(h => new Date(h.timestamp) > thirtyDaysAgo);
  
  const currentBalance = balance.balance;
  const shouldAlert = currentBalance < threshold;
  
  // Cooldown logic: 1 hour for normal, 30 min for urgent
  const now = Date.now();
  const cooldownMs = currentBalance < 1 ? 1800000 : 3600000; // 30 min or 1 hour
  const alreadyAlerted = state.lastAlert && 
    (now - new Date(state.lastAlert).getTime()) < cooldownMs;
  
  if (shouldAlert && !alreadyAlerted) {
    const alertMsg = formatAlert(currentBalance, threshold, provider);
    
    // Update state
    state.lastAlert = new Date().toISOString();
    state.alertCount++;
    state.lastBalance = currentBalance;
    saveState(state);
    
    return {
      success: true,
      alert: true,
      balance: currentBalance,
      threshold: threshold,
      provider: provider,
      messages: alertMsg,
      action: currentBalance < 1 ? 'urgent' : 'warning'
    };
  }
  
  // Save state even if no alert
  state.lastBalance = currentBalance;
  saveState(state);
  
  return { 
    success: true, 
    alert: false, 
    balance: currentBalance,
    provider: provider,
    nextCheck: alreadyAlerted ? new Date(state.lastAlert + cooldownMs).toISOString() : null
  };
}

// Get alert statistics
function getStats() {
  const state = loadState();
  const now = new Date();
  const last24h = state.history.filter(h => {
    const checkTime = new Date(h.timestamp);
    return (now - checkTime) < 86400000; // 24 hours
  });
  
  return {
    totalChecks: state.history.length,
    alertsSent: state.alertCount,
    last24hChecks: last24h.length,
    lastAlert: state.lastAlert,
    currentBalance: state.lastBalance,
    trend: last24h.length > 1 ? 
      (last24h[last24h.length - 1].balance - last24h[0].balance).toFixed(2) : 0
  };
}

// CLI mode
async function main() {
  const args = process.argv.slice(2);
  const command = args[0];
  
  switch (command) {
    case 'check':
      // check <provider> <threshold>
      const provider = args[1] || 'moonshot';
      const threshold = parseFloat(args[2]) || 5;
      const result = await checkAndAlert(provider, threshold);
      console.log(JSON.stringify(result, null, 2));
      process.exit(result.alert ? 1 : 0); // Exit 1 triggers message
      break;
    
    case 'stats':
      console.log(JSON.stringify(getStats(), null, 2));
      break;
    
    default:
      console.log(JSON.stringify({
        usage: 'node scheduler.js <command> [args]',
        commands: {
          check: 'Check balance and alert if needed (provider threshold)',
          stats: 'Show alert statistics'
        }
      }, null, 2));
  }
}

module.exports = { checkAndAlert, getStats, formatAlert };

if (require.main === module) {
  main();
}
```

### scripts/session-tracker.js

```javascript
#!/usr/bin/env node
/**
 * Session Tracker - Cross-Session Usage Analytics
 * 
 * Tracks token usage across multiple sessions and generates insights.
 * 
 * Security Notice:
 * - All data stored locally in .data/
 * - No session content stored, only usage metrics
 * - No external data transmission
 */

const fs = require('fs');
const path = require('path');

const DATA_DIR = path.join(__dirname, '..', '.data');
const SESSION_FILE = path.join(DATA_DIR, 'sessions.json');

// Ensure data directory exists
if (!fs.existsSync(DATA_DIR)) {
  fs.mkdirSync(DATA_DIR, { recursive: true });
}

// Load session data
function loadSessions() {
  try {
    if (fs.existsSync(SESSION_FILE)) {
      return JSON.parse(fs.readFileSync(SESSION_FILE, 'utf8'));
    }
  } catch (e) {}
  return { sessions: [], daily: {}, providers: {} };
}

function saveSessions(data) {
  fs.writeFileSync(SESSION_FILE, JSON.stringify(data, null, 2));
}

// Record a new session
function recordSession(sessionData) {
  const data = loadSessions();
  const now = new Date();
  const dateKey = now.toISOString().split('T')[0];
  
  const session = {
    id: `session_${now.getTime()}`,
    timestamp: now.toISOString(),
    date: dateKey,
    provider: sessionData.provider || 'unknown',
    model: sessionData.model || 'unknown',
    tokensIn: sessionData.tokensIn || 0,
    tokensOut: sessionData.tokensOut || 0,
    cost: sessionData.cost || 0,
    currency: sessionData.currency || 'CNY',
    duration: sessionData.duration || 0 // minutes
  };
  
  data.sessions.push(session);
  
  // Update daily stats
  if (!data.daily[dateKey]) {
    data.daily[dateKey] = {
      date: dateKey,
      totalTokens: 0,
      totalCost: 0,
      sessionCount: 0,
      providers: {}
    };
  }
  
  data.daily[dateKey].totalTokens += session.tokensIn + session.tokensOut;
  data.daily[dateKey].totalCost += session.cost;
  data.daily[dateKey].sessionCount++;
  
  // Provider breakdown
  if (!data.daily[dateKey].providers[session.provider]) {
    data.daily[dateKey].providers[session.provider] = {
      tokens: 0,
      cost: 0
    };
  }
  data.daily[dateKey].providers[session.provider].tokens += session.tokensIn + session.tokensOut;
  data.daily[dateKey].providers[session.provider].cost += session.cost;
  
  // Cleanup old sessions (keep 90 days)
  const ninetyDaysAgo = new Date();
  ninetyDaysAgo.setDate(ninetyDaysAgo.getDate() - 90);
  data.sessions = data.sessions.filter(s => new Date(s.timestamp) > ninetyDaysAgo);
  
  saveSessions(data);
  return session;
}

// Generate daily report
function generateDailyReport(date = null) {
  const data = loadSessions();
  const targetDate = date || new Date().toISOString().split('T')[0];
  
  const day = data.daily[targetDate];
  if (!day) {
    return { success: false, error: `No data for ${targetDate}` };
  }
  
  return {
    success: true,
    date: targetDate,
    summary: {
      totalTokens: day.totalTokens,
      totalCost: day.totalCost.toFixed(4),
      sessionCount: day.sessionCount,
      avgCostPerSession: (day.totalCost / day.sessionCount).toFixed(4)
    },
    providers: day.providers
  };
}

// Generate weekly report
function generateWeeklyReport() {
  const data = loadSessions();
  const now = new Date();
  const weekAgo = new Date(now - 7 * 24 * 60 * 60 * 1000);
  
  const weekSessions = data.sessions.filter(s => new Date(s.timestamp) > weekAgo);
  
  const totals = weekSessions.reduce((acc, s) => {
    acc.tokens += s.tokensIn + s.tokensOut;
    acc.cost += s.cost;
    acc.providers[s.provider] = (acc.providers[s.provider] || 0) + s.cost;
    return acc;
  }, { tokens: 0, cost: 0, providers: {} });
  
  return {
    success: true,
    period: 'Last 7 days',
    summary: {
      totalTokens: totals.tokens,
      totalCost: totals.cost.toFixed(4),
      sessionCount: weekSessions.length,
      avgDailyCost: (totals.cost / 7).toFixed(4)
    },
    providerBreakdown: totals.providers,
    trend: calculateTrend(data)
  };
}

// Calculate cost trend
function calculateTrend(data) {
  const dates = Object.keys(data.daily).sort().slice(-7);
  if (dates.length < 2) return null;
  
  const costs = dates.map(d => data.daily[d].totalCost);
  const firstAvg = costs.slice(0, 3).reduce((a, b) => a + b, 0) / 3;
  const lastAvg = costs.slice(-3).reduce((a, b) => a + b, 0) / 3;
  const change = ((lastAvg - firstAvg) / firstAvg * 100).toFixed(1);
  
  return {
    direction: change > 0 ? 'up' : change < 0 ? 'down' : 'stable',
    changePercent: Math.abs(change),
    avgDailyCost: (costs.reduce((a, b) => a + b, 0) / costs.length).toFixed(4)
  };
}

// Get top recommendations based on history
function getRecommendations() {
  const data = loadSessions();
  const now = new Date();
  const weekAgo = new Date(now - 7 * 24 * 60 * 60 * 1000);
  const weekSessions = data.sessions.filter(s => new Date(s.timestamp) > weekAgo);
  
  const recommendations = [];
  
  if (weekSessions.length === 0) {
    return { success: true, recommendations: [] };
  }
  
  // Check for high-cost patterns
  const highCostSessions = weekSessions.filter(s => s.cost > 1); // > ¥1 per session
  if (highCostSessions.length > 3) {
    recommendations.push({
      priority: 'high',
      en: 'Multiple high-cost sessions detected. Consider using sub-agents or disabling reasoning for simpler tasks.',
      cn: '检测到多个高成本会话。建议对简单任务使用子代理或关闭推理。',
      action: 'optimize_large_sessions'
    });
  }
  
  // Check for expensive models
  const expensiveModels = weekSessions.filter(s => 
    s.model.includes('opus') || s.model.includes('gpt-4') && !s.model.includes('mini')
  );
  if (expensiveModels.length > 5) {
    recommendations.push({
      priority: 'medium',
      en: 'Frequent use of premium models. Consider cheaper alternatives (Claude Sonnet, GPT-4o-mini) for non-critical tasks.',
      cn: '频繁使用高级模型。对非关键任务考虑更便宜的替代方案 (Claude Sonnet, GPT-4o-mini)。',
      action: 'consider_cheaper_models'
    });
  }
  
  // Check daily spend
  const today = now.toISOString().split('T')[0];
  const todayCost = data.daily[today]?.totalCost || 0;
  if (todayCost > 10) {
    recommendations.push({
      priority: 'high',
      en: `Daily spending ¥${todayCost.toFixed(2)} exceeds ¥10. Consider enabling strict save mode.`,
      cn: `今日花费 ¥${todayCost.toFixed(2)} 超过 ¥10。建议开启严格省钱模式。`,
      action: 'enable_save_mode'
    });
  }
  
  return {
    success: true,
    basedOn: `${weekSessions.length} sessions in last 7 days`,
    recommendations: recommendations
  };
}

// CLI mode
function main() {
  const args = process.argv.slice(2);
  const command = args[0];
  
  switch (command) {
    case 'record':
      // record <provider> <model> <tokensIn> <tokensOut> <cost> [currency]
      const session = recordSession({
        provider: args[1],
        model: args[2],
        tokensIn: parseInt(args[3]) || 0,
        tokensOut: parseInt(args[4]) || 0,
        cost: parseFloat(args[5]) || 0,
        currency: args[6] || 'CNY'
      });
      console.log(JSON.stringify({ success: true, session }, null, 2));
      break;
    
    case 'daily':
      console.log(JSON.stringify(generateDailyReport(args[1]), null, 2));
      break;
    
    case 'weekly':
      console.log(JSON.stringify(generateWeeklyReport(), null, 2));
      break;
    
    case 'recommend':
      console.log(JSON.stringify(getRecommendations(), null, 2));
      break;
    
    default:
      console.log(JSON.stringify({
        usage: 'node session-tracker.js <command> [args]',
        commands: {
          record: 'Record a session (provider model tokensIn tokensOut cost currency)',
          daily: 'Generate daily report [date]',
          weekly: 'Generate weekly report',
          recommend: 'Get usage recommendations'
        }
      }, null, 2));
  }
}

module.exports = {
  recordSession,
  generateDailyReport,
  generateWeeklyReport,
  getRecommendations,
  loadSessions
};

if (require.main === module) {
  main();
}
```

