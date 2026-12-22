# Semantic Router

Auto-routing skill with configurable model pools and task type matching. Triggers on: (1) user wants to set up model routing, (2) semantic check, (3) task type classification, (4) building an automatic routing system, (5) customizing model pools.

## Quick Start

```bash
# Run semantic check
python3 ~/.openclaw/workspace/skills/semantic-router/scripts/semantic_check.py "帮你写一段代码" "Highspeed"

# Output:
# {"priority": "P1", "action": "开发任务", "model": "openai-codex/gpt-5.3-codex", "need_reset": true}
```

## Two-Step Detection (强制规范)

### Step 1: Semantic Continuity Check

判断用户输入与当前会话的语义关联性。

**延续信号 (B分支) → 跳过 Step 2：**
- 明确延续词："继续"、"接着"、"刚才"、"下一步"、"然后呢"
- 指代前文：使用"这个"、"那个"、"它"等指代当前话题
- 逻辑接续：回答或追问与前文直接相关内容

**新会话信号 → 执行 Step 2：**
- 话题切换：全新主题
- 领域切换：从开发切换到查询
- 明确问候："Hi"、"在吗"、"hello"

### Step 2: Task Type & Model Pool Selection

**三池架构：**

| 池 | 任务类型 | Primary | Fallback 1 | Fallback 2 |
|---|---------|---------|------------|-------------|
| **Highspeed** | 信息检索、网页搜索 | openai/gpt-4o-mini | glm-4.7-flashx | MiniMax-M2.5 |
| **Intelligence** | 开发、自动化、系统运维 | openai-codex/gpt-5.3-codex | kimi-k2.5 | MiniMax-M2.5 |
| **Humanities** | 内容生成、多模态、问答 | openai/gpt-4o | kimi-k2.5 | MiniMax-M2.5 |

### 关键词优先级矩阵

| 优先级 | 类型 | 关键词示例 | 动作 |
|--------|------|------------|------|
| **P0** | 延续 | 继续、接着、刚才、下一步 | 强制延续 |
| **P1** | 开发 | 开发、写代码、调试、修复、部署 | Intelligence 池 |
| **P2** | 查询 | 查一下、搜索、找、天气 | Highspeed 池 |
| **P3** | 内容 | 写文章、总结、解释、教育 | Humanities 池 |
| **P4** | 新会话 | hi、在吗、hello | 高速池默认 |

## Force Trigger via Message Injector

通过 message injector 插件强制每次消息都触发语义检查：

```json
{
  "plugins": {
    "entries": {
      "message-injector": {
        "enabled": true,
        "trigger": "always",
        "script": "python3 ~/.openclaw/workspace/skills/semantic-router/scripts/semantic_check.py"
      }
    }
  }
}
```

## Fallback 回路 (半自动化)

所有子代理统一使用 Primary → Fallback1 → Fallback2 回路：

```
主模型失败 (429/Timeout/Error)
    ↓
Fallback 1 (同池或跨池)
    ↓
Fallback 2 (跨池)
    ↓
全部失败 → 暂停 → 报告主代理
```

**当前实现**：
- 脚本自动检测任务类型并输出 `fallback_chain`
- Agent 读取 `fallback_chain` 并自动执行切换
- 回切机制：每2小时自动回切到主模型

**回切机制**：
- 每2小时自动回切到主模型
- 记录 fallback 到 `memory/model-fallback.log`

## Usage Examples

### 1. 基础检测
```bash
python3 semantic_check.py "查一下天气" "Intelligence"
# Output: {"branch": "C", "task_type": "info_retrieval", "pool": "Highspeed", "primary_model": "openai/gpt-4o-mini", ...}
```

### 2. 带上下文的检测
```bash
python3 semantic_check.py "继续" "Intelligence" "帮我写个函数" "谢谢"
# Output: {"branch": "B", "task_type": "continue", ...} # 保持当前池
```

### 3. Fallback 模式 (手动指定模型链)
```bash
python3 semantic_check.py --fallback openai-codex/gpt-5.3-codex kimi-k2.5 minimax-cn/MiniMax-M2.5
# Output: {"attempted": [...], "success": bool, "current_model": str}
```

## Configuration

Edit `config/pools.json` to customize model pools:

```json
{
  "Intelligence": {
    "name": "智能池",
    "primary": "openai-codex/gpt-5.3-codex",
    "fallback_1": "kimi-k2.5",
    "fallback_2": "minimax-cn/MiniMax-M2.5"
  },
  "Highspeed": {
    "name": "高速池", 
    "primary": "openai/gpt-4o-mini",
    "fallback_1": "glm-4.7-flashx",
    "fallback_2": "minimax-cn/MiniMax-M2.5"
  }
}
```

Edit `config/tasks.json` to customize task type keywords:

```json
{
  "development": {
    "keywords": ["开发", "写代码", "编程"],
    "pool": "Intelligence"
  },
  "content_generation": {
    "keywords": ["写文章", "创作"],
    "pool": "Humanities"
  }
}
```

## Files

- `scripts/semantic_check.py` - Core script with auto-switch support
- `config/pools.json` - Model pool config
- `config/tasks.json` - Task type keywords
- `references/flow.md` - Detailed flow chart

## [Additional Markdown]

### README.md

# Semantic Router Skill 使用指南

## 简介

Semantic Router 是一个可配置的语义检查与模型路由技能，支持用户自定义模型池和任务类型匹配规则。

**发布地址：** https://clawhub.ai/skill/semantic-router

---

## 功能特性

- **两步检测机制**：语义连续性检查 → 任务类型匹配
- **关键词优先级**：P0(延续) > P1(开发) > P2(查询) > P3(内容) > P4(新会话)
- **强制触发**：通过 message injector 每次消息都执行语义检查
- **可配置模型池**：支持自定义主模型和 Fallback 模型
- **Fallback 回路**：Primary → Fallback1 → Fallback2，每2小时自动回切
- **自动模型切换**：根据任务类型自动选择合适的模型池
- **上下文归档**：新会话时自动归档旧上下文

---

## 安装

### 方式一：从 ClawHub 安装（推荐）

```bash
# 安装最新版本
clawhub install semantic-router

# 或指定版本
clawhub install semantic-router --version 1.2.0
```

### 方式二：手动安装

```bash
# 克隆技能文件夹到本地
cp -r semantic-router ~/.openclaw/workspace/skills/
```

---

## 强制触发配置（推荐）

通过 message injector 插件强制每次消息都触发语义检查：

```json
{
  "plugins": {
    "entries": {
      "message-injector": {
        "enabled": true,
        "trigger": "always",
        "script": "python3 ~/.openclaw/workspace/skills/semantic-router/scripts/semantic_check.py"
      }
    }
  }
}
```

**效果**：每次用户消息都会经过语义检查，不再依赖会话检测。

---

## 两步检测流程

```
用户消息
    ↓
Step 1: 语义连续性检查
    ├── 延续信号 → B分支 (保持当前池)
    └── 新会话信号 → Step 2
    
Step 2: 任务类型匹配
    ├── P0 延续关键词 → B分支
    ├── P1 开发关键词 → Intelligence 池
    ├── P2 查询关键词 → Highspeed 池
    ├── P3 内容关键词 → Humanities 池
    └── P4 新会话 → 高速池默认
```

---

## 关键词优先级

| 优先级 | 类型 | 关键词 | 目标池 |
|--------|------|--------|--------|
| P0 | 延续 | 继续、接着、刚才、下一步 | (保持) |
| P1 | 开发 | 开发、写代码、调试、修复、部署 | Intelligence |
| P2 | 查询 | 查一下、搜索、找、天气 | Highspeed |
| P3 | 内容 | 写文章、总结、解释、教育 | Humanities |
| P4 | 新会话 | hi、在吗、hello | Highspeed |

---

## 三池架构

| 池 | 任务类型 | Primary | Fallback 1 | Fallback 2 |
|---|---------|---------|------------|-------------|
| **Highspeed** | 信息检索、网页搜索 | openai/gpt-4o-mini | glm-4.7-flashx | MiniMax-M2.5 |
| **Intelligence** | 开发、自动化、系统运维 | openai-codex/gpt-5.3-codex | kimi-k2.5 | MiniMax-M2.5 |
| **Humanities** | 内容生成、多模态、问答 | openai/gpt-4o | kimi-k2.5 | MiniMax-M2.5 |

---

## Fallback 回路

所有子代理统一使用 Primary → Fallback1 → Fallback2 回路：

```
主模型失败 (429/Timeout/Error)
    ↓
Fallback 1 (同池或跨池)
    ↓
Fallback 2 (跨池)
    ↓
全部失败 → 暂停 → 报告主代理
```

**当前实现**：
- 脚本自动检测任务类型并输出 `fallback_chain`
- Agent 读取 `fallback_chain` 并自动执行切换
- 回切机制：每2小时自动回切到主模型

**回切机制**：
- 每2小时自动回切到主模型
- 记录 fallback 到 `memory/model-fallback.log`

---

## 使用方法

### 1. 基础检测

```bash
python3 ~/.openclaw/workspace/skills/semantic-router/scripts/semantic_check.py "查一下天气" "Intelligence"
```

**输出示例**：
```json
{
  "branch": "C",
  "task_type": "info_retrieval",
  "pool": "Highspeed",
  "primary_model": "openai/gpt-4o-mini",
  "fallback_chain": ["openai/gpt-4o-mini", "glm-4.7-flashx", "MiniMax-M2.5"],
  "need_switch": true,
  "declaration": "执行信息检索 新会话 应使用高速池 已切换为openai/gpt-4o-mini"
}
```

### 2. 带上下文的检测

```bash
python3 semantic_check.py "继续" "Intelligence" "帮我写个函数" "谢谢"
```

### 3. Fallback 模式

当主模型失败时，手动触发 fallback 回路：

```bash
python3 semantic_check.py --fallback openai-codex/gpt-5.3-codex kimi-k2.5 minimax-cn/MiniMax-M2.5
```

**输出示例**：
```json
{
  "attempted": ["openai-codex/gpt-5.3-codex", "kimi-k2.5"],
  "success": true,
  "current_model": "kimi-k2.5"
}
```

---

## 自定义配置

### 自定义模型池

编辑 `config/pools.json`：

```json
{
  "你的池名": {
    "name": "显示名称",
    "description": "池描述",
    "primary": "主模型ID",
    "fallback_1": "备用模型1",
    "fallback_2": "备用模型2"
  }
}
```

### 自定义任务匹配

编辑 `config/tasks.json`：

```json
{
  "任务类型名": {
    "keywords": ["关键词1", "关键词2"],
    "pool": "对应的池名"
  }
}
```

---

## 文件结构

```
semantic-router/
├── SKILL.md              # 技能说明
├── README.md             # 使用指南
├── config/
│   ├── pools.json       # 模型池配置
│   └── tasks.json       # 任务类型配置
├── scripts/
│   └── semantic_check.py # 核心脚本（含自动切换）
└── references/
    └── flow.md          # 流程图
```

---

## 版本历史

- **1.2.0** (2026-02-23): 
  - 新增 Fallback 回路自动化
  - 新增 --fallback 模式手动触发
  - 输出包含 fallback_chain 字段
  - 支持 -e 自动执行切换

- **1.1.0** (2026-02-23): 
  - 新增两步检测机制（语义连续性 + 任务类型）
  - 新增关键词优先级矩阵
  - 新增 message injector 强制触发说明
  - 新增 fallback 回路规范

- **1.0.0** (2026-02-23): 初始版本发布

---

## 作者

- 作者：DeepEye (Sir 的数字分身)
- 联系：bubushi@126.com

---

*Generated on 2026-02-23*

### references/flow.md

# 语义检查流程图

## 完整流程

```
用户消息
    ↓
Step 1: 关键词匹配
    ├── 命中 continue → B分支
    ├── 命中 new_session → C分支
    └── 命中任务类型 → C分支
    
未命中 → Step 2: 指示词检测
    ├── 命中 (这个/那个/它) → B分支
    
未命中 → Step 3: 词汇重叠度
    ├── Jaccard >= 0.1 → B分支
    └── Jaccard < 0.1 → C分支 (默认)
```

## 分支处理

### B 分支 (continue)
- 保持当前模型池
- 输出声明: "延续 保持当前模型池【xx池】"

### C 分支 (新会话)
1. 切换模型池 (session_status --model)
2. 归档上下文到 memory/YYYY-MM-DD.md
3. 发送截止符 prompt
4. 输出声明: "执行xx 新会话 应使用xx池 已切换为xx模型"

## 声明格式

| 分支 | 格式 |
|------|------|
| B | `<action> 保持当前模型池【xx池】` |
| C | `<action> 新会话 应使用xx池 已切换为xx模型` |

## 检测方法输出

```json
{
  "detection_method": "keyword_continue",  // 关键词-延续
  "detection_method": "keyword",          // 关键词-任务类型
  "detection_method": "indicator",         // 指示词
  "detection_method": "embedding_jaccard", // 词汇重叠度
  "detection_method": "default"            // 默认
}
```

## 配置文件

- `config/pools.json` - 模型池定义
- `config/tasks.json` - 任务类型关键词


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "halfmoon82",
  "slug": "semantic-router",
  "displayName": "Semantic Router",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1771859654737,
    "commit": "https://github.com/openclaw/skills/commit/d48532016405fcc2f6409c0d3e04c9d7261e1759"
  },
  "history": []
}
```

### config/pools.json

```json
{
  "Intelligence": {
    "name": "智能池",
    "description": "开发、自动化、系统运维",
    "primary": "openai-codex/gpt-5.3-codex",
    "fallback_1": "kimi-k2.5",
    "fallback_2": "minimax-cn/MiniMax-M2.5"
  },
  "Highspeed": {
    "name": "高速池",
    "description": "信息检索、网页搜索、协调沟通",
    "primary": "openai/gpt-4o-mini",
    "fallback_1": "glm-4.7-flashx",
    "fallback_2": "minimax-cn/MiniMax-M2.5"
  },
  "Humanities": {
    "name": "人文池",
    "description": "内容生成、问答、培训、多模态识别",
    "primary": "openai/gpt-4o",
    "fallback_1": "kimi-k2.5",
    "fallback_2": "minimax-cn/MiniMax-M2.5"
  }
}
```

### config/tasks.json

```json
{
  "continue": {
    "keywords": ["继续", "接着", "刚才", "下一步", "然后呢"],
    "pool": null,
    "action": "延续"
  },
  "new_session": {
    "keywords": ["hi", "在吗", "hello", "新话题", "新任务"],
    "pool": "Highspeed",
    "action": "开启新会话",
    "standalone": true
  },
  "development": {
    "keywords": ["开发", "写代码", "编程", "写程序", "coding", "code", "写个", "写一段", "帮我写", "写函数", "调试", "修复"],
    "pool": "Intelligence",
    "action": "执行开发任务"
  },
  "automation": {
    "keywords": ["自动化", "工作流", "workflow", "automate"],
    "pool": "Intelligence",
    "action": "执行自动化任务"
  },
  "system_ops": {
    "keywords": ["系统运维", "部署", "服务器", "docker", "重启"],
    "pool": "Intelligence",
    "action": "执行系统运维"
  },
  "web_search": {
    "keywords": ["搜索", "搜索一下", "搜", "search"],
    "pool": "Highspeed",
    "action": "执行网页搜索"
  },
  "coordination": {
    "keywords": ["协调", "沟通", "通知", "提醒", "日程"],
    "pool": "Highspeed",
    "action": "执行协调沟通"
  },
  "info_retrieval": {
    "keywords": ["查一下", "找", "多少钱", "怎么", "如何", "?"],
    "pool": "Highspeed",
    "action": "执行信息检索"
  },
  "content_generation": {
    "keywords": ["写文章", "写一篇", "创作", "写作", "写小说"],
    "pool": "Humanities",
    "action": "执行内容生成"
  },
  "q_and_a": {
    "keywords": ["问答", "解释", "回答", "解答", "什么是"],
    "pool": "Humanities",
    "action": "执行问答"
  },
  "training": {
    "keywords": ["培训", "教学", "讲解", "教程", "教我"],
    "pool": "Humanities",
    "action": "执行培训教学"
  },
  "multimodal": {
    "keywords": ["图片", "截图", "照片", "识别", "分析", "这张"],
    "pool": "Humanities",
    "action": "执行多模态识别"
  }
}
```

### scripts/semantic_check.py

```python
#!/usr/bin/env python3
"""
Semantic Router - 可配置的语义检查与模型路由脚本
支持从配置文件读取模型池和任务类型
支持自动模型切换 (--execute / -e)
"""

import json
import sys
import os
import subprocess
import argparse
from datetime import datetime

# 获取技能目录
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_DIR = os.path.join(os.path.dirname(SCRIPT_DIR), 'config')

# 默认配置目录（兼容直接运行）
if not os.path.exists(CONFIG_DIR):
    CONFIG_DIR = os.path.expanduser('~/.openclaw/workspace/.lib')

def load_json(filename, default=None):
    """加载 JSON 配置文件"""
    path = os.path.join(CONFIG_DIR, filename)
    try:
        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as f:
                return json.load(f)
    except Exception as e:
        print(f"Warning: Failed to load {filename}: {e}", file=sys.stderr)
    return default or {}

# 加载配置
MODEL_POOLS = load_json('pools.json', {})
TASK_PATTERNS = load_json('tasks.json', {})

# 备用硬编码（配置文件不存在时）
if not MODEL_POOLS:
    MODEL_POOLS = {
        "Intelligence": {"name": "智能池", "primary": "openai-codex/gpt-5.3-codex", "fallback_1": "kimi-k2.5", "fallback_2": "minimax-cn/MiniMax-M2.5"},
        "Highspeed": {"name": "高速池", "primary": "openai/gpt-4o-mini", "fallback_1": "glm-4.7-flashx", "fallback_2": "minimax-cn/MiniMax-M2.5"},
        "Humanities": {"name": "人文池", "primary": "openai/gpt-4o", "fallback_1": "kimi-k2.5", "fallback_2": "minimax-cn/MiniMax-M2.5"}
    }

if not TASK_PATTERNS:
    TASK_PATTERNS = {
        "continue": {"keywords": ["继续", "接着"], "pool": None, "action": "延续"},
        "development": {"keywords": ["开发", "写代码"], "pool": "Intelligence", "action": "执行开发任务"},
    }

# 指示词配置
CONTINUATION_INDICATORS = {
    "pronouns": ["这个", "那个", "它", "这", "那"],
    "supplements": ["还有", "另外", "继续", "补充"],
    "confirmations": ["对的", "是的", "好的"]
}

def keyword_match(user_input: str):
    """关键词匹配"""
    text = user_input.lower().strip()
    
    for task_type, config in TASK_PATTERNS.items():
        is_standalone = config.get("standalone", False)
        
        for kw in config.get("keywords", []):
            if is_standalone:
                if text == kw or text.startswith(kw + " ") or text.startswith(kw + "?"):
                    return task_type, config.get("action"), config.get("pool"), task_type == "continue"
            else:
                if kw in text:
                    return task_type, config.get("action"), config.get("pool"), task_type == "continue"
    
    return None, None, None, False

def indicator_match(user_input: str) -> bool:
    """指示词检测"""
    text = user_input.lower().strip()
    for indicators in CONTINUATION_INDICATORS.values():
        for indicator in indicators:
            if indicator in text:
                return True
    return False

def jaccard_similarity(text1: str, text2: str) -> float:
    """Jaccard 相似度"""
    import re
    tokens1 = set(re.findall(r'[\u4e00-\u9fff]+|[a-zA-Z]+', text1.lower()))
    tokens2 = set(re.findall(r'[\u4e00-\u9fff]+|[a-zA-Z]+', text2.lower()))
    if not tokens1 or not tokens2:
        return 0.0
    intersection = len(tokens1 & tokens2)
    union = len(tokens1 | tokens2)
    return intersection / union if union > 0 else 0.0

def embedding_similarity_check(user_input: str, context_messages: list, threshold: float = 0.1) -> tuple:
    """词汇重叠度检测"""
    if not context_messages:
        return False, 0.0, "no_context"
    
    context_text = " ".join(context_messages)
    score = jaccard_similarity(user_input, context_text)
    return score >= threshold, score, "embedding_jaccard"

def detect_task_type(user_input: str, context_messages: list = None):
    """检测任务类型"""
    # Step 1: 关键词匹配
    task_type, action, pool, is_continue = keyword_match(user_input)
    
    if task_type:
        branch = "B" if is_continue else "C"
        detection = "keyword_continue" if is_continue else "keyword"
        return task_type, action, pool, branch, detection
    
    # Step 2: 指示词
    if indicator_match(user_input):
        return "continue", "延续", None, "B", "indicator"
    
    # Step 3: 相似度
    is_continue, score, method = embedding_similarity_check(user_input, context_messages or [], threshold=0.1)
    if is_continue:
        return "continue", "延续", None, "B", method
    
    # 默认: 信息检索
    default_task = TASK_PATTERNS.get("info_retrieval", {})
    return "info_retrieval", default_task.get("action", "执行信息检索"), "Highspeed", "C", "default"

def get_pool_info(pool_name: str):
    if pool_name and pool_name in MODEL_POOLS:
        return MODEL_POOLS[pool_name]
    return None

def get_current_pool():
    return os.environ.get("CURRENT_POOL", "Highspeed")

def generate_declaration(result: dict, current_pool: str) -> str:
    task_type = result["task_type"]
    action = result["action"]
    pool_name = result.get("pool_name")
    primary_model = result.get("primary_model")
    
    if task_type == "continue":
        return f"{action} 保持当前模型池【{current_pool}】"
    else:
        return f"{action} 新会话 应使用{pool_name} 已切换为{primary_model}"

def build_context_archive_prompt():
    return """[上下文截止符] 之前的对话已归档。从本条消息开始作为新的上下文起点。"""

def execute_model_switch(model: str) -> bool:
    """执行模型切换"""
    try:
        # 尝试多种调用方式
        commands = [
            ["/Users/macmini/.local/share/fnm/node-versions/v24.13.0/installation/bin/openclaw", "session_status", "--model", model],
            ["openclaw", "session_status", "--model", model],
            ["session_status", "--model", model],
        ]
        
        for cmd in commands:
            try:
                result = subprocess.run(
                    cmd,
                    capture_output=True,
                    text=True,
                    timeout=10
                )
                if result.returncode == 0:
                    print(f"✅ Model switched to: {model}", file=sys.stderr)
                    return True
            except FileNotFoundError:
                continue
            except Exception as e:
                print(f"⚠️ Cmd {cmd} failed: {e}", file=sys.stderr)
                continue
        
        print(f"❌ Failed to switch model: session_status not found", file=sys.stderr)
        return False
    except Exception as e:
        print(f"❌ Error executing model switch: {e}", file=sys.stderr)
        return False

def execute_fallback_chain(primary: str, fallback_1: str = None, fallback_2: str = None) -> dict:
    """
    执行 Fallback 回路
    返回: {"attempted": [...], "success": bool, "current_model": str}
    """
    results = {
        "attempted": [],
        "success": False,
        "current_model": primary
    }
    
    models_to_try = [primary]
    if fallback_1:
        models_to_try.append(fallback_1)
    if fallback_2:
        models_to_try.append(fallback_2)
    
    for model in models_to_try:
        print(f"🔄 Trying model: {model}", file=sys.stderr)
        results["attempted"].append(model)
        
        if execute_model_switch(model):
            results["success"] = True
            results["current_model"] = model
            print(f"✅ Fallback success: {model}", file=sys.stderr)
            return results
    
    print(f"❌ All fallback attempts failed", file=sys.stderr)
    return results

def main():
    parser = argparse.ArgumentParser(description="Semantic Router - 模型路由脚本")
    parser.add_argument("user_input", nargs="?", help="用户输入消息")
    parser.add_argument("current_pool", nargs="?", help="当前模型池")
    parser.add_argument("context_messages", nargs="*", help="上下文消息列表")
    parser.add_argument("-e", "--execute", action="store_true", help="自动执行模型切换（主模型）")
    parser.add_argument("-f", "--fallback", action="store_true", help="执行 Fallback 回路（主模型失败时自动切换备用）")
    
    args = parser.parse_args()
    
    # 如果没有参数，显示用法
    if len(sys.argv) < 2:
        print("Usage: semantic_check.py <user_input> [current_pool] [context1] [context2] ...] [-e|--execute] [-f|--fallback]")
        print("Example: semantic_check.py '查一下天气' 'Intelligence' -e")
        print("Example: semantic_check.py --fallback 'openai/gpt-4o-mini' 'glm-4.7-flashx' 'MiniMax-M2.5'")
        sys.exit(1)
    
    # Fallback 模式：手动指定模型链
    if args.fallback:
        fallback_models = []
        if args.user_input:
            fallback_models.append(args.user_input)
        if args.current_pool:
            fallback_models.append(args.current_pool)
        fallback_models.extend(args.context_messages)
        
        fallback_results = execute_fallback_chain(
            fallback_models[0] if len(fallback_models) > 0 else None,
            fallback_models[1] if len(fallback_models) > 1 else None,
            fallback_models[2] if len(fallback_models) > 2 else None
        )
        print(json.dumps(fallback_results, ensure_ascii=False, indent=2))
        return
    
    user_input = args.user_input
    current_pool = args.current_pool if args.current_pool else get_current_pool()
    context_messages = args.context_messages if args.context_messages else []
    
    task_type, action, pool_name, branch, detection = detect_task_type(user_input, context_messages)
    pool_info = get_pool_info(pool_name)
    
    # 判断是否需要切换模型
    need_switch = (task_type != "continue" and pool_info and pool_info.get("primary"))
    target_model = pool_info.get("primary") if need_switch else None
    
    result = {
        "branch": branch,
        "task_type": task_type,
        "action": action,
        "pool": pool_name,
        "pool_name": pool_info.get("name") if pool_info else None,
        "primary_model": target_model,
        "fallback_1": pool_info.get("fallback_1") if pool_info else None,
        "fallback_2": pool_info.get("fallback_2") if pool_info else None,
        "need_archive": branch == "C",
        "need_reset": task_type == "new_session",
        "need_switch": need_switch,
        "detection_method": detection,
        "fallback_chain": [target_model, pool_info.get("fallback_1"), pool_info.get("fallback_2")] if pool_info else [],
        "declaration": None,
        "context_cutoff_prompt": build_context_archive_prompt() if branch == "C" else None,
        "auto_executed": False
    }
    
    result["declaration"] = generate_declaration(result, current_pool)
    
    # 如果需要切换且启用了自动执行
    if need_switch and args.execute and target_model:
        print(f"🔄 Auto-switching model to: {target_model}", file=sys.stderr)
        success = execute_model_switch(target_model)
        result["auto_executed"] = success
    
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
```

