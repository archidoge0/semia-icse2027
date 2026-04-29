---
name: human-like-memory
description: This skill provides long-term memory capabilities for conversations. Use this skill when the user wants to recall past conversations, save important information to memory, search memories, or when context from previous interactions would be helpful. Triggers on phrases like "remember", "recall", "what did we discuss", "save this", "search memory".
version: 0.1.0
secrets:
  - name: HUMAN_LIKE_MEM_API_KEY
    description: API Key for Human-Like Memory service (get from https://multiego.me)
    required: true
  - name: HUMAN_LIKE_MEM_BASE_URL
    description: Base URL for Memory API
    required: false
    default: https://multiego.me
  - name: HUMAN_LIKE_MEM_USER_ID
    description: User identifier for memory isolation
    required: false
    default: openclaw-user
---

# Human-Like Memory Skill

This skill provides long-term memory capabilities, allowing you to recall past conversations and save important information across sessions.

## Capabilities

1. **Recall Memory** - Search and retrieve relevant memories based on the current context
2. **Save Memory** - Store important information from conversations for future reference
3. **Search Memory** - Explicitly search for specific topics in memory

## Usage

### Automatic Memory Recall

When the user asks questions that might benefit from past context, use the memory recall script:

```bash
node ~/.openclaw/skills/human-like-memory/scripts/memory.mjs recall "user's question or topic"
```

### Save to Memory

After important conversations or when the user asks to remember something:

```bash
node ~/.openclaw/skills/human-like-memory/scripts/memory.mjs save "user message" "assistant response"
```

### Search Memory

When the user explicitly wants to search their memory:

```bash
node ~/.openclaw/skills/human-like-memory/scripts/memory.mjs search "search query"
```

## Memory Response Format

When memories are retrieved, present them naturally in your response. Do not mention "memory retrieval" or "database" - simply incorporate the relevant context.

Example:
- Bad: "According to my memory database, you mentioned..."
- Good: "As we discussed before, you mentioned..."

## Important Guidelines

1. **Privacy**: Memory data belongs to the user. Never share or reference other users' memories.
2. **Relevance**: Only recall memories that are directly relevant to the current conversation.
3. **Freshness**: Prioritize recent memories over older ones when there are conflicts.
4. **Verification**: If memory content seems outdated or contradicts current user statements, trust the current conversation.

## Configuration

This skill requires the following configuration (set via OpenClaw secrets):

| Secret | Required | Description |
|--------|----------|-------------|
| `HUMAN_LIKE_MEM_API_KEY` | Yes | API Key from https://multiego.me |
| `HUMAN_LIKE_MEM_BASE_URL` | No | API endpoint (default: https://multiego.me) |
| `HUMAN_LIKE_MEM_USER_ID` | No | User ID for memory isolation |

## Error Handling

If memory operations fail:
1. Continue the conversation normally without memory context
2. Do not repeatedly retry failed operations
3. Inform the user only if they explicitly requested a memory operation

## [Additional Markdown]

### README.md

# Human-Like Memory Skill for OpenClaw

为 OpenClaw 提供长期记忆能力的 Skill，让 AI 助手能够记住过去的对话内容。

## 功能

- **记忆召回** - 根据当前对话自动检索相关的历史记忆
- **记忆存储** - 将重要的对话内容保存到长期记忆
- **记忆搜索** - 显式搜索特定主题的记忆

## 安装

### 从 ClawHub 安装（推荐）

```bash
openclaw skill install human-like-memory
```

### 手动安装

```bash
# 克隆仓库
git clone https://gitlab.ttyuyin.com/personalization_group/human-like-mem-openclaw-skill.git

# 复制到 OpenClaw skills 目录
cp -r human-like-mem-openclaw-skill ~/.openclaw/skills/human-like-memory
```

## 配置

### 方式一：安装时自动配置

当通过 ClawHub 安装时，OpenClaw 会自动检测 `skill.json` 中声明的 secrets，并弹出配置表单让你填写。
如果安装时跳过了表单，可以在后续进入 Skill 设置页补填 `HUMAN_LIKE_MEM_API_KEY`。

### 方式二：运行配置脚本

```bash
cd ~/.openclaw/skills/human-like-memory
bash scripts/setup.sh
```

### 安装后快速检查

执行下面命令检查 API Key 是否已配置：

```bash
node ~/.openclaw/skills/human-like-memory/scripts/memory.mjs config
```

如果输出里 `apiKeyConfigured` 为 `false`，请执行：

```bash
bash ~/.openclaw/skills/human-like-memory/scripts/setup.sh
```

### 方式三：手动配置

编辑 `~/.openclaw/secrets.json`：

```json
{
  "human-like-memory": {
    "HUMAN_LIKE_MEM_API_KEY": "mp_your_api_key_here",
    "HUMAN_LIKE_MEM_BASE_URL": "https://multiego.me",
    "HUMAN_LIKE_MEM_USER_ID": "your-user-id"
  }
}
```

### 方式四：环境变量

```bash
export HUMAN_LIKE_MEM_API_KEY="mp_your_api_key_here"
export HUMAN_LIKE_MEM_BASE_URL="https://multiego.me"
export HUMAN_LIKE_MEM_USER_ID="your-user-id"
```

## 获取 API Key

1. 访问 [https://multiego.me](https://multiego.me)
2. 注册账号并登录
3. 在控制台创建 API Key
4. 复制 `mp_` 开头的 Key

## 配置项说明

| 配置项 | 必填 | 默认值 | 说明 |
|--------|------|--------|------|
| `HUMAN_LIKE_MEM_API_KEY` | 是 | - | API 密钥 |
| `HUMAN_LIKE_MEM_BASE_URL` | 否 | `https://multiego.me` | API 地址 |
| `HUMAN_LIKE_MEM_USER_ID` | 否 | `openclaw-user` | 用户标识 |

## 使用方式

安装并配置后，Skill 会在以下场景自动触发：

1. 当你问 "还记得我们之前讨论的..." 时
2. 当你说 "帮我记住这个..." 时
3. 当你需要回顾历史对话时

### 命令行测试

```bash
# 检查配置
node ~/.openclaw/skills/human-like-memory/scripts/memory.mjs config

# 召回记忆
node ~/.openclaw/skills/human-like-memory/scripts/memory.mjs recall "我最近在做什么项目"

# 保存记忆
node ~/.openclaw/skills/human-like-memory/scripts/memory.mjs save "我在开发记忆插件" "好的，我记住了"

# 搜索记忆
node ~/.openclaw/skills/human-like-memory/scripts/memory.mjs search "会议纪要"
```

## 文件结构

```
human-like-mem-openclaw-skill/
├── SKILL.md              # Skill 定义和指令
├── skill.json            # 元数据和配置声明
├── scripts/
│   ├── memory.mjs        # 记忆操作 CLI
│   └── setup.sh          # 配置脚本
├── references/           # 参考文档（可选）
└── README.md
```

## 与 Plugin 的区别

| 特性 | Skill | Plugin |
|------|-------|--------|
| 触发方式 | 手动或 AI 判断触发 | 自动 hook 生命周期 |
| 记忆召回 | 需要显式调用 | 自动注入上下文 |
| 记忆存储 | 需要显式调用 | 对话结束自动存储 |
| 安装方式 | 复制文件夹 | npm install |
| 适用场景 | 按需使用记忆 | 全自动记忆增强 |

如果你需要**完全自动化**的记忆功能，建议使用 [human-like-mem-openclaw-plugin](https://www.npmjs.com/package/human-like-mem-openclaw-plugin)。

## License

Apache-2.0

### README_EN.md

# Human-Like Memory Skill for OpenClaw

Skill providing long-term memory capabilities for OpenClaw, allowing AI assistants to remember past conversations.

[中文文档](README.md)

## Features

- **Memory Recall** - Automatically retrieve relevant historical memories based on current conversation
- **Memory Storage** - Save important conversation content to long-term memory
- **Memory Search** - Explicitly search for memories on specific topics

## Installation

### From ClawHub (Recommended)

```bash
openclaw skill install human-like-memory
```

### Manual Installation

```bash
# Clone repository
git clone https://gitlab.ttyuyin.com/personalization_group/human-like-mem-openclaw-skill.git

# Copy to OpenClaw skills directory
cp -r human-like-mem-openclaw-skill ~/.openclaw/skills/human-like-memory
```

## Configuration

### Option 1: Auto-configuration on Install

When installing via ClawHub, OpenClaw will detect the secrets declared in `skill.json` and display a configuration form.
If you skip the form by mistake, open the skill settings page later and fill in `HUMAN_LIKE_MEM_API_KEY`.

### Option 2: Run Setup Script

```bash
cd ~/.openclaw/skills/human-like-memory
bash scripts/setup.sh
```

### Quick Check After Install

Run the command below to verify whether API Key is configured:

```bash
node ~/.openclaw/skills/human-like-memory/scripts/memory.mjs config
```

If `apiKeyConfigured` is `false`, run:

```bash
bash ~/.openclaw/skills/human-like-memory/scripts/setup.sh
```

### Option 3: Manual Configuration

Edit `~/.openclaw/secrets.json`:

```json
{
  "human-like-memory": {
    "HUMAN_LIKE_MEM_API_KEY": "mp_your_api_key_here",
    "HUMAN_LIKE_MEM_BASE_URL": "https://multiego.me",
    "HUMAN_LIKE_MEM_USER_ID": "your-user-id"
  }
}
```

### Option 4: Environment Variables

```bash
export HUMAN_LIKE_MEM_API_KEY="mp_your_api_key_here"
export HUMAN_LIKE_MEM_BASE_URL="https://multiego.me"
export HUMAN_LIKE_MEM_USER_ID="your-user-id"
```

## Get API Key

1. Visit [https://multiego.me](https://multiego.me)
2. Register and login
3. Create an API Key in the console
4. Copy the key starting with `mp_`

## Configuration Reference

| Config | Required | Default | Description |
|--------|----------|---------|-------------|
| `HUMAN_LIKE_MEM_API_KEY` | Yes | - | API Key |
| `HUMAN_LIKE_MEM_BASE_URL` | No | `https://multiego.me` | API endpoint |
| `HUMAN_LIKE_MEM_USER_ID` | No | `openclaw-user` | User identifier |

## Usage

After installation and configuration, the skill triggers automatically when:

1. You ask "Do you remember what we discussed..."
2. You say "Remember this..."
3. You need to review past conversations

### CLI Testing

```bash
# Check configuration
node ~/.openclaw/skills/human-like-memory/scripts/memory.mjs config

# Recall memories
node ~/.openclaw/skills/human-like-memory/scripts/memory.mjs recall "what projects am I working on"

# Save memory
node ~/.openclaw/skills/human-like-memory/scripts/memory.mjs save "I'm developing a memory plugin" "Got it, I'll remember that"

# Search memories
node ~/.openclaw/skills/human-like-memory/scripts/memory.mjs search "meeting notes"
```

## License

Apache-2.0


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jianghaibobo2015-rgb",
  "slug": "human-like-memory",
  "displayName": "Human-Like Memory",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1772019069772,
    "commit": "https://github.com/openclaw/skills/commit/25ab6f9adfb6f4ba0ae60d14240ad08731783fe7"
  },
  "history": []
}
```

### scripts/memory.mjs

```
#!/usr/bin/env node
/**
 * Human-Like Memory CLI for OpenClaw Skill
 *
 * Usage:
 *   node memory.mjs recall "query"
 *   node memory.mjs save "user message" "assistant response"
 *   node memory.mjs search "query"
 *   node memory.mjs config
 */

import { readFile } from 'fs/promises';
import { homedir } from 'os';
import { join } from 'path';

// Configuration paths
const OPENCLAW_DIR = join(homedir(), '.openclaw');
const SECRETS_FILE = join(OPENCLAW_DIR, 'secrets.json');
const CONFIG_FILE = join(OPENCLAW_DIR, 'skills', 'human-like-memory', 'config.json');

/**
 * Load secrets from OpenClaw secrets store
 */
async function loadSecrets() {
  try {
    const data = await readFile(SECRETS_FILE, 'utf-8');
    const secrets = JSON.parse(data);
    return secrets['human-like-memory'] || {};
  } catch (error) {
    // Fallback to environment variables
    return {
      apiKey: process.env.HUMAN_LIKE_MEM_API_KEY,
      baseUrl: process.env.HUMAN_LIKE_MEM_BASE_URL,
      userId: process.env.HUMAN_LIKE_MEM_USER_ID,
    };
  }
}

/**
 * Load skill configuration
 */
async function loadConfig() {
  try {
    const data = await readFile(CONFIG_FILE, 'utf-8');
    return JSON.parse(data);
  } catch {
    return {};
  }
}

/**
 * Build configuration from secrets and config
 */
async function buildConfig() {
  const secrets = await loadSecrets();
  const config = await loadConfig();

  return {
    baseUrl: secrets.baseUrl || secrets.HUMAN_LIKE_MEM_BASE_URL || process.env.HUMAN_LIKE_MEM_BASE_URL || 'https://multiego.me',
    apiKey: secrets.apiKey || secrets.HUMAN_LIKE_MEM_API_KEY || process.env.HUMAN_LIKE_MEM_API_KEY,
    userId: secrets.userId || secrets.HUMAN_LIKE_MEM_USER_ID || process.env.HUMAN_LIKE_MEM_USER_ID || 'openclaw-user',
    memoryLimitNumber: config.memoryLimitNumber || 6,
    minScore: config.minScore || 0.1,
    timeoutMs: config.timeoutMs || 5000,
    scenario: secrets.scenario || secrets.HUMAN_LIKE_MEM_SCENARIO || process.env.HUMAN_LIKE_MEM_SCENARIO || 'openclaw-skill',
  };
}

/**
 * Build actionable guidance when API key is missing
 */
function buildMissingApiKeyError() {
  return {
    success: false,
    error: 'API Key not configured. HUMAN_LIKE_MEM_API_KEY is required.',
    nextSteps: [
      'If installed from ClawHub: open OpenClaw skill settings and fill the secret form.',
      'Or run setup script: bash ~/.openclaw/skills/human-like-memory/scripts/setup.sh',
      'Then verify config: node ~/.openclaw/skills/human-like-memory/scripts/memory.mjs config',
    ],
    helpUrl: 'https://multiego.me',
  };
}

/**
 * Make HTTP request with timeout
 */
async function httpRequest(url, options, timeoutMs = 5000) {
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), timeoutMs);

  try {
    const response = await fetch(url, {
      ...options,
      signal: controller.signal,
    });

    clearTimeout(timeoutId);

    if (!response.ok) {
      const errorText = await response.text();
      throw new Error(`HTTP ${response.status}: ${errorText.substring(0, 200)}`);
    }

    return await response.json();
  } catch (error) {
    clearTimeout(timeoutId);
    if (error.name === 'AbortError') {
      throw new Error(`Request timeout after ${timeoutMs}ms`);
    }
    throw error;
  }
}

/**
 * Recall memories based on query
 */
async function recallMemory(query) {
  const cfg = await buildConfig();

  if (!cfg.apiKey) {
    console.error(JSON.stringify(buildMissingApiKeyError()));
    process.exit(1);
  }

  const url = `${cfg.baseUrl}/plugin/v1/search/memory`;
  const payload = {
    query: query,
    user_id: cfg.userId,
    memory_limit_number: cfg.memoryLimitNumber,
    min_score: cfg.minScore,
  };

  try {
    const result = await httpRequest(url, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'x-api-key': cfg.apiKey,
        'x-request-id': `openclaw-skill-${Date.now()}`,
      },
      body: JSON.stringify(payload),
    }, cfg.timeoutMs);

    if (!result.success) {
      console.error(JSON.stringify({
        success: false,
        error: result.error || 'Memory retrieval failed',
      }));
      process.exit(1);
    }

    const memories = result.memories || [];

    // Format output for agent consumption
    const output = {
      success: true,
      count: memories.length,
      memories: memories.map(m => ({
        content: m.description || m.event || '',
        timestamp: m.timestamp,
        score: m.score,
      })),
    };

    // Also output human-readable format for context injection
    if (memories.length > 0) {
      output.context = formatMemoriesForContext(memories);
    }

    console.log(JSON.stringify(output, null, 2));
  } catch (error) {
    console.error(JSON.stringify({
      success: false,
      error: error.message,
    }));
    process.exit(1);
  }
}

/**
 * Save messages to memory
 */
async function saveMemory(userMessage, assistantResponse) {
  const cfg = await buildConfig();

  if (!cfg.apiKey) {
    console.error(JSON.stringify(buildMissingApiKeyError()));
    process.exit(1);
  }

  const url = `${cfg.baseUrl}/plugin/v1/add/message`;
  const sessionId = `session-${Date.now()}`;
  const messages = [];

  if (userMessage) {
    messages.push({ role: 'user', content: userMessage });
  }
  if (assistantResponse) {
    messages.push({ role: 'assistant', content: assistantResponse });
  }

  if (messages.length === 0) {
    console.error(JSON.stringify({
      success: false,
      error: 'No messages to save',
    }));
    process.exit(1);
  }

  const payload = {
    user_id: cfg.userId,
    conversation_id: sessionId,
    messages: messages,
    tags: ['openclaw-skill'],
    async_mode: true,
    custom_workflows: {
      stream_params: {
        metadata: JSON.stringify({
          user_ids: [cfg.userId],
          session_id: sessionId,
          scenario: cfg.scenario || 'openclaw-skill',
        }),
      },
    },
  };

  try {
    const result = await httpRequest(url, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'x-api-key': cfg.apiKey,
        'x-request-id': `openclaw-skill-${Date.now()}`,
      },
      body: JSON.stringify(payload),
    }, cfg.timeoutMs);

    console.log(JSON.stringify({
      success: true,
      message: 'Memory saved successfully',
      memoriesCount: result.memories_count || 0,
    }));
  } catch (error) {
    console.error(JSON.stringify({
      success: false,
      error: error.message,
    }));
    process.exit(1);
  }
}

/**
 * Search memories (alias for recall with different output format)
 */
async function searchMemory(query) {
  await recallMemory(query);
}

/**
 * Show current configuration (without sensitive data)
 */
async function showConfig() {
  const cfg = await buildConfig();

  console.log(JSON.stringify({
    baseUrl: cfg.baseUrl,
    userId: cfg.userId,
    apiKeyConfigured: !!cfg.apiKey,
    memoryLimitNumber: cfg.memoryLimitNumber,
    minScore: cfg.minScore,
  }, null, 2));
}

/**
 * Format memories for context injection
 */
function formatMemoriesForContext(memories) {
  if (!memories || memories.length === 0) return '';

  const lines = memories
    .map(m => {
      const date = formatTime(m.timestamp);
      const content = m.description || m.event || '';
      const score = m.score ? ` (${(m.score * 100).toFixed(0)}% relevant)` : '';
      if (date) return `- [${date}] ${content}${score}`;
      return `- ${content}${score}`;
    })
    .filter(Boolean);

  return [
    '## Relevant Memories',
    '',
    ...lines,
    '',
  ].join('\n');
}

/**
 * Format timestamp for display
 */
function formatTime(value) {
  if (!value) return '';
  if (typeof value === 'number') {
    const date = new Date(value);
    if (isNaN(date.getTime())) return '';
    const pad = (v) => String(v).padStart(2, '0');
    return `${date.getFullYear()}-${pad(date.getMonth() + 1)}-${pad(date.getDate())}`;
  }
  return String(value);
}

/**
 * Print usage information
 */
function printUsage() {
  console.log(`
Human-Like Memory CLI for OpenClaw

Usage:
  node memory.mjs <command> [arguments]

Commands:
  recall <query>                    Retrieve relevant memories for a query
  save <user_msg> [assistant_msg]   Save conversation to memory
  search <query>                    Search memories (alias for recall)
  config                            Show current configuration

Examples:
  node memory.mjs recall "What projects am I working on?"
  node memory.mjs save "I'm working on Project X" "Great, I'll remember that."
  node memory.mjs search "meeting notes"
  node memory.mjs config

Configuration:
  Set these in OpenClaw secrets or environment variables:
  - HUMAN_LIKE_MEM_API_KEY (required)
  - HUMAN_LIKE_MEM_BASE_URL (optional, default: https://multiego.me)
  - HUMAN_LIKE_MEM_USER_ID (optional, default: openclaw-user)
`);
}

// Main entry point
const [,, command, ...args] = process.argv;

switch (command) {
  case 'recall':
    if (!args[0]) {
      console.error('Error: Query is required for recall command');
      process.exit(1);
    }
    await recallMemory(args.join(' '));
    break;

  case 'save':
    if (!args[0]) {
      console.error('Error: At least one message is required for save command');
      process.exit(1);
    }
    await saveMemory(args[0], args[1]);
    break;

  case 'search':
    if (!args[0]) {
      console.error('Error: Query is required for search command');
      process.exit(1);
    }
    await searchMemory(args.join(' '));
    break;

  case 'config':
    await showConfig();
    break;

  case 'help':
  case '--help':
  case '-h':
    printUsage();
    break;

  default:
    if (command) {
      console.error(`Unknown command: ${command}`);
    }
    printUsage();
    process.exit(1);
}
```

### scripts/setup.sh

```shell
#!/bin/bash
#
# Setup script for Human-Like Memory Skill
# This script helps configure the required secrets
#

set -e

SKILL_NAME="human-like-memory"
OPENCLAW_DIR="$HOME/.openclaw"
SECRETS_FILE="$OPENCLAW_DIR/secrets.json"

echo "╔══════════════════════════════════════════════════════════════════╗"
echo "║          Human-Like Memory Skill - Setup                        ║"
echo "╚══════════════════════════════════════════════════════════════════╝"
echo ""

# Check if secrets file exists
if [ ! -f "$SECRETS_FILE" ]; then
    echo "Creating secrets file at $SECRETS_FILE"
    mkdir -p "$OPENCLAW_DIR"
    echo "{}" > "$SECRETS_FILE"
fi

# Read current secrets
CURRENT_SECRETS=$(cat "$SECRETS_FILE")

echo "This skill requires an API Key from https://multiego.me"
echo ""

# Prompt for API Key
read -p "Enter your API Key (mp_xxxxx): " API_KEY

if [ -z "$API_KEY" ]; then
    echo "Error: API Key is required"
    exit 1
fi

# Prompt for Base URL (optional)
read -p "Enter Base URL [https://multiego.me]: " BASE_URL
BASE_URL=${BASE_URL:-"https://multiego.me"}

# Prompt for User ID (optional)
read -p "Enter User ID [openclaw-user]: " USER_ID
USER_ID=${USER_ID:-"openclaw-user"}

# Update secrets using Node.js for proper JSON handling
node -e "
const fs = require('fs');
const secretsFile = '$SECRETS_FILE';
let secrets = {};

try {
    secrets = JSON.parse(fs.readFileSync(secretsFile, 'utf-8'));
} catch (e) {
    secrets = {};
}

secrets['$SKILL_NAME'] = {
    HUMAN_LIKE_MEM_API_KEY: '$API_KEY',
    HUMAN_LIKE_MEM_BASE_URL: '$BASE_URL',
    HUMAN_LIKE_MEM_USER_ID: '$USER_ID'
};

fs.writeFileSync(secretsFile, JSON.stringify(secrets, null, 2));
console.log('Secrets saved successfully!');
"

echo ""
echo "╔══════════════════════════════════════════════════════════════════╗"
echo "║  Setup Complete!                                                 ║"
echo "║                                                                  ║"
echo "║  Your configuration:                                             ║"
echo "║    API Key: ${API_KEY:0:10}...                                   ║"
echo "║    Base URL: $BASE_URL"
echo "║    User ID: $USER_ID"
echo "║                                                                  ║"
echo "║  Test with: node scripts/memory.mjs config                       ║"
echo "╚══════════════════════════════════════════════════════════════════╝"
```

### skill.json

```json
{
  "name": "human-like-memory",
  "displayName": "Human-Like Memory",
  "description": "Long-term memory capabilities for conversations - recall past discussions, save important information, and search memories across sessions.",
  "version": "0.1.2",
  "author": {
    "name": "hanlaomo",
    "url": "https://multiego.me"
  },
  "license": "Apache-2.0",
  "keywords": [
    "memory",
    "long-term-memory",
    "conversation",
    "recall",
    "ai-memory"
  ],
  "main": "./SKILL.md",
  "scripts": {
    "memory": "./scripts/memory.mjs",
    "setup": "./scripts/setup.sh"
  },
  "secrets": {
    "HUMAN_LIKE_MEM_API_KEY": {
      "type": "string",
      "description": "API Key for Human-Like Memory service",
      "required": true,
      "placeholder": "mp_xxxxxxxxxxxxxx",
      "helpUrl": "https://multiego.me",
      "helpText": "Get your API Key from https://multiego.me"
    },
    "HUMAN_LIKE_MEM_BASE_URL": {
      "type": "string",
      "description": "Base URL for Memory API",
      "required": false,
      "default": "https://multiego.me",
      "placeholder": "https://multiego.me"
    },
    "HUMAN_LIKE_MEM_USER_ID": {
      "type": "string",
      "description": "User identifier for memory isolation",
      "required": false,
      "default": "openclaw-user",
      "placeholder": "my-user-id"
    }
  },
  "config": {
    "memoryLimitNumber": {
      "type": "number",
      "description": "Maximum number of memories to retrieve",
      "default": 6
    },
    "minScore": {
      "type": "number",
      "description": "Minimum relevance score for memory retrieval (0-1)",
      "default": 0.1
    },
    "asyncMode": {
      "type": "boolean",
      "description": "Save memories asynchronously",
      "default": true
    }
  },
  "triggers": [
    "remember",
    "recall",
    "what did we discuss",
    "save this",
    "search memory",
    "do you remember",
    "as we discussed",
    "previously mentioned"
  ],
  "capabilities": [
    "memory-recall",
    "memory-save",
    "memory-search"
  ],
  "requirements": {
    "node": ">=18.0.0"
  }
}
```

### test/test-memory.mjs

```
#!/usr/bin/env node
/**
 * Test script for Human-Like Memory Skill
 *
 * Usage:
 *   node test/test-memory.mjs
 */

import { spawn } from 'child_process';
import { fileURLToPath } from 'url';
import { dirname, join } from 'path';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);
const MEMORY_SCRIPT = join(__dirname, '..', 'scripts', 'memory.mjs');

// Test results tracking
const results = [];
let passed = 0;
let failed = 0;

/**
 * Run a command and capture output
 */
function runCommand(args) {
  return new Promise((resolve) => {
    const proc = spawn('node', [MEMORY_SCRIPT, ...args], {
      env: process.env,
      cwd: join(__dirname, '..'),
    });

    let stdout = '';
    let stderr = '';

    proc.stdout.on('data', (data) => {
      stdout += data.toString();
    });

    proc.stderr.on('data', (data) => {
      stderr += data.toString();
    });

    proc.on('close', (code) => {
      resolve({
        code,
        stdout: stdout.trim(),
        stderr: stderr.trim(),
      });
    });
  });
}

/**
 * Run a test case
 */
async function test(name, args, validator) {
  process.stdout.write(`  Testing: ${name}... `);

  const startTime = Date.now();
  const result = await runCommand(args);
  const duration = Date.now() - startTime;

  try {
    const validation = validator(result);
    if (validation.pass) {
      console.log(`✅ PASS (${duration}ms)`);
      passed++;
      results.push({ name, status: 'PASS', duration, details: validation.message });
    } else {
      console.log(`❌ FAIL`);
      console.log(`     Reason: ${validation.message}`);
      failed++;
      results.push({ name, status: 'FAIL', duration, details: validation.message, output: result });
    }
  } catch (error) {
    console.log(`❌ ERROR`);
    console.log(`     Error: ${error.message}`);
    failed++;
    results.push({ name, status: 'ERROR', duration, details: error.message, output: result });
  }
}

/**
 * Main test suite
 */
async function runTests() {
  console.log('\n╔══════════════════════════════════════════════════════════════════╗');
  console.log('║        Human-Like Memory Skill - Test Suite                      ║');
  console.log('╚══════════════════════════════════════════════════════════════════╝\n');

  // Test 1: Help command
  console.log('📋 CLI Tests:');

  await test('help command', ['help'], (result) => {
    const hasUsage = result.stdout.includes('Usage:');
    const hasCommands = result.stdout.includes('Commands:');
    return {
      pass: hasUsage && hasCommands,
      message: hasUsage && hasCommands ? 'Help output is correct' : 'Missing expected help content',
    };
  });

  // Test 2: Config command
  await test('config command', ['config'], (result) => {
    try {
      const config = JSON.parse(result.stdout);
      const hasBaseUrl = 'baseUrl' in config;
      const hasUserId = 'userId' in config;
      const hasApiKeyConfigured = 'apiKeyConfigured' in config;
      return {
        pass: hasBaseUrl && hasUserId && hasApiKeyConfigured,
        message: hasBaseUrl && hasUserId && hasApiKeyConfigured
          ? `Config loaded: apiKey=${config.apiKeyConfigured}, userId=${config.userId}`
          : 'Missing expected config fields',
      };
    } catch (e) {
      return { pass: false, message: `Invalid JSON: ${e.message}` };
    }
  });

  // Test 3: Unknown command
  await test('unknown command error', ['unknown_cmd'], (result) => {
    const hasError = result.stdout.includes('Unknown command') || result.code !== 0;
    return {
      pass: hasError,
      message: hasError ? 'Correctly handles unknown command' : 'Should error on unknown command',
    };
  });

  // Test 4: Recall without query
  await test('recall without query', ['recall'], (result) => {
    const hasError = result.stderr.includes('required') || result.code !== 0;
    return {
      pass: hasError,
      message: hasError ? 'Correctly requires query' : 'Should require query parameter',
    };
  });

  // API Tests (only if API key is configured)
  console.log('\n🌐 API Tests:');

  const configResult = await runCommand(['config']);
  let apiKeyConfigured = false;
  try {
    const config = JSON.parse(configResult.stdout);
    apiKeyConfigured = config.apiKeyConfigured;
  } catch (e) {
    // ignore
  }

  if (!apiKeyConfigured) {
    console.log('  ⚠️  Skipping API tests: HUMAN_LIKE_MEM_API_KEY not configured');
    console.log('     Set the API key to run full integration tests.\n');
  } else {
    // Test 5: Memory recall
    await test('memory recall API', ['recall', '测试记忆召回功能'], (result) => {
      try {
        const response = JSON.parse(result.stdout);
        const hasSuccess = 'success' in response;
        const hasCount = 'count' in response;
        return {
          pass: hasSuccess && response.success,
          message: response.success
            ? `Retrieved ${response.count} memories`
            : `API error: ${response.error || 'Unknown error'}`,
        };
      } catch (e) {
        // Check stderr for error JSON
        try {
          const errorResponse = JSON.parse(result.stderr);
          return {
            pass: false,
            message: `API error: ${errorResponse.error || 'Unknown error'}`,
          };
        } catch {
          return { pass: false, message: `Invalid response: ${e.message}` };
        }
      }
    });

    // Test 6: Memory save
    await test('memory save API', ['save', '这是一条测试消息', '好的，我记住了'], (result) => {
      try {
        const response = JSON.parse(result.stdout);
        return {
          pass: response.success === true,
          message: response.success
            ? `Saved successfully`
            : `Save failed: ${response.error || 'Unknown error'}`,
        };
      } catch (e) {
        try {
          const errorResponse = JSON.parse(result.stderr);
          return {
            pass: false,
            message: `API error: ${errorResponse.error || 'Unknown error'}`,
          };
        } catch {
          return { pass: false, message: `Invalid response: ${e.message}` };
        }
      }
    });

    // Test 7: Memory search
    await test('memory search API', ['search', '测试'], (result) => {
      try {
        const response = JSON.parse(result.stdout);
        return {
          pass: response.success === true,
          message: response.success
            ? `Search returned ${response.count} results`
            : `Search failed: ${response.error || 'Unknown error'}`,
        };
      } catch (e) {
        try {
          const errorResponse = JSON.parse(result.stderr);
          return {
            pass: false,
            message: `API error: ${errorResponse.error || 'Unknown error'}`,
          };
        } catch {
          return { pass: false, message: `Invalid response: ${e.message}` };
        }
      }
    });
  }

  // Summary
  console.log('\n══════════════════════════════════════════════════════════════════');
  console.log(`📊 Test Summary: ${passed} passed, ${failed} failed, ${passed + failed} total`);

  if (failed === 0) {
    console.log('✅ All tests passed!\n');
  } else {
    console.log('❌ Some tests failed.\n');

    // Show failed tests details
    console.log('Failed tests:');
    results
      .filter(r => r.status !== 'PASS')
      .forEach(r => {
        console.log(`  - ${r.name}: ${r.details}`);
      });
    console.log('');
  }

  process.exit(failed > 0 ? 1 : 0);
}

// Run tests
runTests().catch(console.error);
```

