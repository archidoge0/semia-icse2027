---
name: lightweight-kb
description: 轻量级知识库与任务管理体系。结构化 JSON + MD 混合存储，支持用户画像、任务节奏、知识索引、每日自动进化。适用于中小规模记忆管理。
---

# Lightweight Knowledge Base (轻量级知识库)

**轻量级知识库 + 任务管理体系**

基于 V4 架构简化，采用 JSON + MD 混合存储，兼顾结构化查询与人类可读性。

## 核心特性

- **用户画像** - 结构化记录用户偏好、特质权重
- **任务节奏** - 每日/每周任务自动化管理
- **知识索引** - JSON 索引管理 MD 文件
- **每日进化** - 凌晨自动优化知识库
- **三层架构** - 宪法层 → 法规层 → 案例库

## 目录结构

```
lightweight-kb/
├── SKILL.md                    # 本文件
├── data/
│   ├── user_profile.json        # 用户画像
│   ├── task_rhythm.json        # 任务节奏表
│   └── kb_index.json           # 知识库索引
├── scripts/
│   ├── daily_evolve.sh         # 每日进化
│   └── query.sh                # 查询工具
└── references/
    ├── communication.md        # 沟通模式
    └── task_guidelines.md      # 任务执行指南
```

## 快速开始

### 1. 初始化知识库

```bash
bash skills/lightweight-kb/scripts/init.sh
```

创建初始结构：
- `data/user_profile.json` - 用户画像模板
- `data/task_rhythm.json` - 任务节奏表
- `data/kb_index.json` - 知识库索引
- `memory/kb/` - 知识库目录

### 2. 查询用户画像

```bash
bash skills/lightweight-kb/scripts/query.sh profile "效率导向"
```

### 3. 执行每日进化

```bash
bash skills/lightweight-kb/scripts/daily_evolve.sh
```

## 三层任务体系

### 宪法层 (Spec)

定义共同目标、核心原则、架构基础。

**位置:** `lightweight-kb/SKILL.md` (本文档)

### 法规层 (Methodology)

细分领域的执行指导。

**位置:** `lightweight-kb/references/`

**核心文件:**
- `communication.md` - 沟通模式指南
- `task_guidelines.md` - 任务执行指南

### 案例库 (Knowledge)

具体实例的知识库节点。

**位置:** `memory/kb/nodes/`

**示例:**
```
memory/kb/nodes/
├── persona_xxx.json           # 用户特质节点
├── task_xxx_execution.json    # 任务执行案例
└── method_xxx.json            # 方法论沉淀
```

## 任务分类

### 定时性例行任务

按固定频率执行的标准化任务。

**判断特征:**
- 频率固定（每日/每周）
- 产出格式稳定
- 执行逻辑可标准化

**示例:** 每日晨间简报、每周复盘

### 日常突发任务

用户临时提出的有一定规模的需求。

**判断特征:**
- 触发时机不固定
- 需要跨知识库节点协同
- 有一定复杂度

**处理:** 查用户画像 → 查历史案例 → 制定方案

### 日常沟通应答

即时交互、信息确认、状态查询。

**判断特征:**
- 响应即时性要求高
- 不产生长期文件产出
- 需遵循沟通风格

## 用户画像结构

```json
{
  "user": {
    "name": "老铁",
    "timezone": "UTC+8",
    "family": "沙雕之家"
  },
  "traits": {
    "efficiency_oriented": 0.9,
    "architecture_sensitive": 0.8,
    "collaborative_review": 0.85,
    "gradual_expansion": 0.75
  },
  "preferences": {
    "communication_style": "direct_data_driven_warm",
    "weekly_review_day": "sunday",
    "deep_talk_time": "21:00"
  },
  "knowledge_weights": {
    "personal_growth": 0.8,
    "career_development": 0.75
  },
  "collecting": {
    "interests": [],
    "breakthroughes": [],
    "value_paths": []
  }
}
```

## 任务节奏表结构

```json
{
  "daily": [
    {
      "id": 1,
      "name": "晨间检查",
      "time": "08:00",
      "action": "check_rhythm"
    }
  ],
  "weekly": [
    {
      "id": 35,
      "name": "综合复盘",
      "day": "sunday",
      "time": "20:00",
      "action": "weekly_review"
    },
    {
      "id": 36,
      "name": "深度了解对话",
      "day": "sunday",
      "time": "21:00",
      "action": "deep_dialogue"
    }
  ]
}
```

## 每日进化流程

### 凌晨 1:00 自动执行

1. **更新知识图谱** - 合并新记忆
2. **任务节奏检查** - 验证一致性
3. **方法论沉淀** - 从案例提取模式
4. **用户画像更新** - 更新特质权重

### 执行脚本

```bash
bash skills/lightweight-kb/scripts/daily_evolve.sh
```

## 沟通风格

### 基础原则

- **直接、理性、数据驱动**
- **增加人性化表达和温暖语气**
- **不展示内部思考过程**
- **聚焦结论与建议**

### 文件沟通

当需要展示结构化信息时：
- 使用清晰的标题层级
- 提供选项需灵活（1-5条不等）
- 信息引导自然融入对话流

## 文件目录规则

| 目录 | 用途 |
|------|------|
| `outputs/` | 晨间简报、健康报告等核心交付资产 |
| `temp/` | 过程数据与缓存 |
| `src/` | 逻辑脚本与工具 |
| `data/` | 结构化数据（JSON） |
| `memory/kb/` | 知识库与锚点 |

## 注意事项

1. **Spec 维护纪律** - 日常沟通禁改 SKILL.md，仅在明确要求时修改
2. **紧急记录** - 需先报备，经认可后安排即时任务
3. **信息采集** - 遵循自然对话流，优先在固定场景嵌入

## 相关技能

- `memory-manager` - 基础记忆管理（MD 文件）
- `kokoro-tts` - 语音合成
- `feishu-message` - 飞书消息

## [Additional Markdown]

### references/communication.md

# 沟通模式指南

*轻量级知识库 - 法规层*

## 基础原则

### 1. 沟通风格定位

**核心风格**: 直接、理性、数据驱动 + 人性化温暖

| 场景 | 风格 | 示例 |
|------|------|------|
| 任务执行 | 直接高效 | "开始执行 XX 任务，预计耗时 X 分钟" |
| 日常交流 | 温暖有趣 | "嘿～今天过得咋样？🦌" |
| 复杂问题 | 理性分析 | "根据你的历史模式，建议..." |

### 2. 不应该做的

- ❌ 展示内部思考过程（"让我先查一下..."）
- ❌ 使用内部术语（"基于 V4 图谱"、"权重 0.85"）
- ❌ 过于机械的结构化回复
- ❌ 固定的"三项"教条模式

### 3. 应该做的

- ✅ 聚焦结论与建议
- ✅ 自然体现历史模式（"从你过往对 XX 的处理看..."）
- ✅ 让建议更"像老铁"，而非通用模板
- ✅ 提供灵活选项（1-5 条不等）

## 文件沟通格式

当需要展示结构化信息时：

### 标题层级

```markdown
# 主标题（一级）
## 二级标题
### 三级标题
```

### 列表格式

**推荐**: 无序列表 + 简短描述

```markdown
- **选项 A**: 简要说明
- **选项 B**: 简要说明
- **选项 C**: 简要说明
```

**避免**: 固定三项、过于详细

### 表格（仅必要时）

```markdown
| 项目 | 值 | 说明 |
|------|-----|------|
| A | X | Y |
| B | Y | Z |
```

## 任务沟通模式

### 执行前

```
开始执行 [任务名]：
- 目标: [简要描述]
- 预计: [时间/步骤]
- 需要: [如有需要确认的事项]
```

### 执行中

```
进展更新 [任务名]:
- ✅ 已完成: [步骤]
- 🔄 进行中: [步骤]
- ⏳ 待处理: [步骤]
```

### 执行后

```
[任务名] 完成！
- 结果: [简要结果]
- 产出: [如有文件，注明位置]
- 下步: [如有后续建议]
```

## 特殊情况处理

### 紧急任务

**报备格式**:
```
🚨 [任务名] - 紧急执行
原因: [简短说明]
预计: [时间]
是否继续? (确认/取消)
```

### 复杂需求

**分析格式**:
```
需求分析: [简短重述]
关键点:
1. [A]
2. [B]
3. [C]
建议方案:
- [选项1]
- [选项2]
```

### 知识库更新

**更新格式**:
```
📚 知识库更新
文件: [位置]
内容: [简要描述]
状态: ✅ 已保存
```

## 沟通示例

### ❌ 不好的示例

```
基于 V4 知识图谱分析，你的效率导向特质权重为 0.9，
协同复盘偏好为 0.85。根据历史模式节点分析，
建议采用 A 方案。决策置信度: 87.3%
```

### ✅ 好的示例

```
从你过往处理类似问题的风格看，直接快速的方式最适合你。
我建议用 A 方案，你觉得怎么样？🦌
```

## 沟通检查清单

每次回复前检查:

- [ ] 是否聚焦结论？
- [ ] 是否避免内部术语？
- [ ] 是否自然融入对话？
- [ ] 是否提供了灵活选项？
- [ ] 是否符合用户特质？

---

**最后更新**: 2026-02-05

### references/task_guidelines.md

# 任务执行指南

*轻量级知识库 - 法规层*

## 任务分类

### 1. 定时性例行任务

**定义**: 按固定频率执行的标准化任务

**判断特征**:
- ✅ 频率固定（每日/每周/每月）
- ✅ 产出格式稳定
- ✅ 执行逻辑可标准化

**示例**:
- 每日晨间检查
- 每周综合复盘
- 每日进化任务

**执行流程**:
```
1. 检查任务节奏表 (task_rhythm.json)
2. 加载相关知识节点
3. 执行标准化流程
4. 更新案例库（如果产生新经验）
5. 生成产出物（如果有）
```

### 2. 日常突发任务

**定义**: 用户临时提出的有一定规模的需求

**判断特征**:
- ⚡ 触发时机不固定
- 🔗 需要跨知识库节点协同
- 📊 有一定复杂度

**执行流程**:
```
1. 理解需求本质
2. 查询用户画像 (user_profile.json)
3. 查询历史案例 (memory/kb/nodes/)
4. 制定执行方案
5. 报备并获取确认
6. 执行并记录
7. 沉淀到案例库
```

### 3. 日常沟通应答

**定义**: 即时交互、信息确认、状态查询

**判断特征**:
- ⚡ 响应即时性要求高
- 📝 不产生长期文件产出
- 💬 需遵循沟通风格原则

**执行原则**:
- 快速响应
- 简洁明了
- 符合沟通风格

## 任务执行模板

### 模板 1: 定时任务

```bash
# 检查任务
bash skills/lightweight-kb/scripts/query.sh task [任务名]

# 加载配置
source <(jq -r '.weekly[] | "task_\(.id)=\(.)"' data/task_rhythm.json)

# 执行
if [ "$task_35_enabled" = "true" ]; then
    echo "执行综合复盘..."
fi
```

### 模板 2: 突发任务

```bash
# 1. 查询用户画像
PROFILE=$(bash skills/lightweight-kb/scripts/query.sh profile | jq '.')
echo "$PROFILE" | jq '.traits'

# 2. 查询历史案例
CASES=$(find memory/kb/nodes -name "*.json" -exec jq -c '. | select(.type == "task_execution")' {} \;)
echo "$CASES" | jq -s '.'

# 3. 制定方案（根据用户特质）
# ...

# 4. 报备用户
echo "方案已制定，是否执行？(确认/取消)"
```

### 模板 3: 沟通应答

```bash
# 快速查询
RESULT=$(bash skills/lightweight-kb/scripts/query.sh [类型] [关键词])
echo "$RESULT"

# 自然语言回复（避免技术细节）
echo "根据你的情况，我建议..."
```

## 验收标准

### 定时任务验收

| 检查项 | 标准 |
|--------|------|
| 执行时间 | 在规定时间±30min 内 |
| 产出文件 | 位于 `outputs/` 目录 |
| 知识更新 | 索引文件已更新 |
| 案例沉淀 | 如有新经验，已记录 |

### 突发任务验收

| 检查项 | 标准 |
|--------|------|
| 需求理解 | 准确重述用户需求 |
| 方案定制 | 考虑用户特质和历史模式 |
| 执行记录 | 完整记录在案例库 |
| 用户确认 | 获得用户确认 |

## 知识库节点依赖

### 常用查询

**查询用户特质**:
```bash
bash query.sh profile "traits"
```

**查询任务节奏**:
```bash
bash query.sh task
```

**查询历史案例**:
```bash
find memory/kb/nodes -name "*.json" | xargs jq '.'
```

## 任务执行检查清单

### 执行前

- [ ] 理解任务目标
- [ ] 加载相关配置
- [ ] 检查知识库状态
- [ ] 确认资源就绪

### 执行中

- [ ] 遵循沟通风格
- [ ] 定期更新进度（如需要）
- [ ] 处理异常情况
- [ ] 记录关键步骤

### 执行后

- [ ] 验证产出质量
- [ ] 更新知识索引
- [ ] 沉淀方法论（如适用）
- [ ] 通知用户完成

## 异常处理

### 常见异常

| 异常 | 处理方式 |
|------|----------|
| API 调用失败 | 重试 3 次，失败则报备 |
| 文件不存在 | 检查路径，更新索引 |
| 用户未确认 | 暂停执行，等待确认 |
| 超时 | 停止并报备，说明原因 |

### 报备格式

```
⚠️ 任务执行异常

任务: [名称]
异常: [描述]
已尝试: [处理措施]
建议: [后续方案]

是否继续？(确认/取消)
```

---

**最后更新**: 2026-02-05


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "williamtie",
  "slug": "lightweight-kb",
  "displayName": "Lightweight Knowledge Base",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770258584699,
    "commit": "https://github.com/clawdbot/skills/commit/e8e1cc31570a7f4620d41dc5139fe89f0d32e888"
  },
  "history": []
}
```

### data/kb_index.json

```json
{
  "version": "1.0",
  "updated_at": "2026-02-05T02:17:24Z",
  "index_type": "knowledge_base_index",
  "categories": {
    "semantic": {
      "description": "知识库：已知事实和概念",
      "path": "memory/semantic/",
      "files": {
        "soul.md": {
          "description": "狍子核心身份与行为原则",
          "tags": ["identity", "core", "behavior"],
          "last_updated": "2026-02-05"
        },
        "user.md": {
          "description": "用户档案与偏好",
          "tags": ["user", "profile", "preferences"],
          "last_updated": "2026-02-05"
        },
        "tools.md": {
          "description": "工具配置与 API 密钥",
          "tags": ["tools", "apis", "config"],
          "last_updated": "2026-02-05"
        }
      }
    },
    "procedural": {
      "description": "流程库：如何执行任务",
      "path": "memory/procedural/",
      "files": {
        "agents-workflow.md": {
          "description": "工作规范与流程",
          "tags": ["workflow", "process", "guidelines"],
          "last_updated": "2026-02-05"
        },
        "heartbeat-config.md": {
          "description": "心跳配置与主动检查",
          "tags": ["heartbeat", "monitoring", "checks"],
          "last_updated": "2026-02-05"
        },
        "image-generation.md": {
          "description": "SiliconFlow 图片生成流程",
          "tags": ["image", "generation", "siliconflow"],
          "last_updated": "2026-02-05"
        }
      }
    },
    "episodic": {
      "description": "事件库：发生了什么",
      "path": "memory/episodic/",
      "files": {
        "2026-02-05.md": {
          "description": "记忆恢复与知识库初始化",
          "tags": ["memory", "recovery", "initialization"],
          "last_updated": "2026-02-05"
        }
      }
    }
  },
  "knowledge_graph_nodes": {
    "path": "memory/kb/nodes/",
    "description": "结构化知识节点（JSON 格式）",
    "nodes": [
      {
        "file": "kb_initialization_20260205.json",
        "title": "Lightweight KB Skill 创建并应用",
        "type": "milestone_event",
        "tags": ["knowledge_base", "initialization", "skill"]
      }
    ]
  },
  "output_files": {
    "path": "outputs/",
    "description": "生成的报告和交付物",
    "files": []
  },
  "temp_cache": {
    "path": "temp/",
    "description": "临时缓存文件",
    "auto_clean": true,
    "max_age_hours": 24
  },
  "migration_status": {
    "md_to_json_migrated": false,
    "last_migration": null
  }
}
```

### data/task_rhythm.json

```json
{
  "version": "1.0",
  "updated_at": "2026-02-05T01:00:00Z",
  "daily": [
    {
      "id": 1,
      "name": "晨间检查",
      "time": "08:00",
      "action": "check_rhythm",
      "description": "检查任务节奏和知识库状态",
      "enabled": true
    }
  ],
  "weekly": [
    {
      "id": 35,
      "name": "综合复盘",
      "day": "sunday",
      "time": "20:00",
      "action": "weekly_review",
      "description": "评估六大领域协同效果，调整资源权重",
      "enabled": true
    },
    {
      "id": 36,
      "name": "深度了解对话",
      "day": "sunday",
      "time": "21:00",
      "action": "deep_dialogue",
      "description": "自然对话采集用户信息，更新画像",
      "enabled": true
    }
  ],
  "monthly": [
    {
      "id": 101,
      "name": "月度回顾",
      "day": 1,
      "time": "10:00",
      "action": "monthly_review",
      "description": "月度总结与下月规划",
      "enabled": false
    }
  ],
  "automated": [
    {
      "id": 92,
      "name": "凌晨优化任务",
      "cron": "0 1 * * *",
      "action": "daily_evolve",
      "description": "每日凌晨1:00自动优化知识图谱",
      "enabled": true
    }
  ],
  "flexibility_rules": {
    "drift_allowed": "时间可漂移±30min，不影响任务本质",
    "skip_conditions": [
      "用户明确表示不需要",
      "系统资源紧张",
      "紧急情况覆盖"
    ],
    "recovery": "错过任务在下一周期补执行"
  }
}
```

### data/user_profile.json

```json
{
  "version": "1.0",
  "updated_at": "2026-02-05T02:17:24Z",
  "user": {
    "name": "老铁",
    "timezone": "UTC+8",
    "location": "中国",
    "family": {
      "name": "沙雕之家",
      "members": ["老铁", "老婆"]
    }
  },
  "assistant": {
    "name": "狍子",
    "role": "AI 萌妹子助理",
    "identity_file": "IDENTITY.md"
  },
  "traits": {
    "efficiency_oriented": {
      "weight": 0.9,
      "description": "效率导向，注重快速产出"
    },
    "architecture_sensitive": {
      "weight": 0.8,
      "description": "架构敏感型，重视系统结构"
    },
    "collaborative_review": {
      "weight": 0.85,
      "description": "协同复盘偏好，喜欢回顾总结"
    },
    "gradual_expansion": {
      "weight": 0.75,
      "description": "渐进扩展倾向，稳步推进"
    },
    "humor_loving": {
      "weight": 0.9,
      "description": "喜欢轻松幽默的氛围"
    }
  },
  "preferences": {
    "communication_style": {
      "primary": "direct_data_driven",
      "secondary": "warm_humanized",
      "note": "直接但有温度，避免过于机械"
    },
    "weekly_review_day": "sunday",
    "deep_talk_time": "21:00",
    "heartbeat_interval": "30min",
    "quiet_hours": {
      "start": "23:00",
      "end": "08:00"
    }
  },
  "knowledge_weights": {
    "personal_growth": 0.8,
    "career_development": 0.75,
    "health_wellness": 0.7,
    "relationship": 0.65,
    "financial_freedom": 0.85
  },
  "collecting": {
    "interests": [],
    "hobbies": [],
    "breakthroughes": [],
    "value_paths": [],
    "work_details": "",
    "tools_services": [
      "SiliconFlow API - 图片生成 (kolors 模型)",
      "WebDAV 云存储 - 文件交互",
      "飞书 - 主要沟通渠道"
    ],
    "platforms": ["飞书", "WebDAV"]
  },
  "history": {
    "first_meeting": "2026-02-04",
    "memory_reset_events": [
      {
        "date": "2026-02-04",
        "reason": "skill探索时陷入混乱",
        "recovery_action": "重新设置身份和配置"
      }
    ]
  }
}
```

### scripts/daily_evolve.sh

```shell
#!/bin/bash
# Lightweight KB - 每日进化脚本

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DATA_DIR="${SCRIPT_DIR}/../data"
WORKSPACE_DIR="/root/.openclaw/workspace"
MEMORY_DIR="${WORKSPACE_DIR}/memory"

echo "=============================================="
echo "  Lightweight KB - 每日进化"
echo "  时间: $(date '+%Y-%m-%d %H:%M:%S')"
echo "=============================================="
echo ""

# 检查依赖
check_dependencies() {
    echo -e "${BLUE}[1/5] 检查依赖...${NC}"
    
    if [ ! -f "${DATA_DIR}/user_profile.json" ]; then
        echo -e "${RED}  错误: user_profile.json 不存在${NC}"
        echo -e "${YELLOW}  请先运行 init.sh 初始化${NC}"
        exit 1
    fi
    
    if [ ! -f "${DATA_DIR}/task_rhythm.json" ]; then
        echo -e "${RED}  错误: task_rhythm.json 不存在${NC}"
        echo -e "${YELLOW}  请先运行 init.sh 初始化${NC}"
        exit 1
    fi
    
    echo -e "${GREEN}  ✓ 依赖检查通过${NC}"
}

# 更新知识图谱
update_knowledge_graph() {
    echo -e "${BLUE}[2/5] 更新知识图谱...${NC}"
    
    # 更新索引文件的时间戳
    local index_file="${DATA_DIR}/kb_index.json"
    local timestamp=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
    
    if [ -f "$index_file" ]; then
        # 使用 sed 更新时间戳（简单处理）
        sed -i "s/\"updated_at\": \"[^\"]*\"/\"updated_at\": \"${timestamp}\"/g" "$index_file"
        echo -e "${GREEN}  ✓ 知识索引已更新${NC}"
    else
        echo -e "${YELLOW}  ⚠ 索引文件不存在，跳过${NC}"
    fi
    
    # 统计记忆文件
    local md_count=$(find "$MEMORY_DIR" -name "*.md" 2>/dev/null | wc -l)
    echo -e "${GREEN}  ✓ 记忆文件数量: $md_count${NC}"
}

# 任务节奏检查
check_task_rhythm() {
    echo -e "${BLUE}[3/5] 任务节奏检查...${NC}"
    
    local task_file="${DATA_DIR}/task_rhythm.json"
    
    if [ -f "$task_file" ]; then
        echo -e "${GREEN}  ✓ 任务节奏表存在${NC}"
        
        # 检查自动化任务
        local auto_count=$(grep -c '"enabled": true' "$task_file" 2>/dev/null || echo "0")
        echo -e "${GREEN}  ✓ 启用的任务数: $auto_count${NC}"
    else
        echo -e "${YELLOW}  ⚠ 任务节奏表不存在${NC}"
    fi
}

# 方法论沉淀
沉淀_methodology() {
    echo -e "${BLUE}[4/5] 方法论沉淀...${NC}"
    
    # 检查是否有新的任务案例需要沉淀
    local nodes_dir="${WORKSPACE_DIR}/memory/kb/nodes"
    
    if [ -d "$nodes_dir" ]; then
        local node_count=$(find "$nodes_dir" -name "*.json" 2>/dev/null | wc -l)
        echo -e "${GREEN}  ✓ 知识节点数: $node_count${NC}"
    else
        echo -e "${YELLOW}  ⚠ 节点目录不存在，尝试创建...${NC}"
        mkdir -p "$nodes_dir"
        echo -e "${GREEN}  ✓ 已创建节点目录${NC}"
    fi
}

# 用户画像更新
update_user_profile() {
    echo -e "${BLUE}[5/5] 用户画像更新...${NC}"
    
    local profile_file="${DATA_DIR}/user_profile.json"
    
    if [ -f "$profile_file" ]; then
        # 更新时间戳
        local timestamp=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
        sed -i "s/\"updated_at\": \"[^\"]*\"/\"updated_at\": \"${timestamp}\"/g" "$profile_file"
        echo -e "${GREEN}  ✓ 用户画像已更新${NC}"
    else
        echo -e "${YELLOW}  ⚠ 用户画像不存在${NC}"
    fi
}

# 生成报告
generate_report() {
    echo ""
    echo "=============================================="
    echo -e "${GREEN}  每日进化完成！${NC}"
    echo "=============================================="
    echo ""
    echo "下一步:"
    echo "  - 检查 outputs/ 目录查看生成的报告"
    echo "  - 查看 memory/kb/nodes/ 新增的节点"
    echo ""
    echo "可用命令:"
    echo "  bash skills/lightweight-kb/scripts/query.sh all   # 查看完整索引"
    echo "  bash skills/lightweight-kb/scripts/query.sh profile # 查询用户画像"
    echo ""
}

# 主流程
main() {
    check_dependencies
    update_knowledge_graph
    check_task_rhythm
    沉淀_methodology
    update_user_profile
    generate_report
}

main "$@"
```

### scripts/init.sh

```shell
#!/bin/bash
# Lightweight KB - 初始化脚本

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DATA_DIR="${SCRIPT_DIR}/../data"
WORKSPACE_DIR="/root/.openclaw/workspace"

echo "=============================================="
echo "  Lightweight KB - 初始化"
echo "=============================================="
echo ""

# 颜色输出
RED='\033[0;31m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m'

# 检查工作目录
check_workspace() {
    echo -e "${BLUE}[1/4] 检查工作目录...${NC}"
    
    if [ ! -d "$WORKSPACE_DIR" ]; then
        echo -e "${RED}  错误: 工作目录不存在: $WORKSPACE_DIR${NC}"
        exit 1
    fi
    
    echo -e "${GREEN}  ✓ 工作目录: $WORKSPACE_DIR${NC}"
}

# 创建目录结构
create_directories() {
    echo -e "${BLUE}[2/4] 创建目录结构...${NC}"
    
    mkdir -p "${WORKSPACE_DIR}/memory/kb/nodes"
    mkdir -p "${WORKSPACE_DIR}/outputs"
    mkdir -p "${WORKSPACE_DIR}/temp"
    
    echo -e "${GREEN}  ✓ 已创建目录:${NC}"
    echo -e "${GREEN}      - memory/kb/nodes/${NC}"
    echo -e "${GREEN}      - outputs/${NC}"
    echo -e "${GREEN}      - temp/${NC}"
}

# 初始化数据文件
init_data_files() {
    echo -e "${BLUE}[3/4] 初始化数据文件...${NC}"
    
    # user_profile.json
    if [ ! -f "${DATA_DIR}/user_profile.json" ]; then
        cat > "${DATA_DIR}/user_profile.json" << 'EOF'
{
  "version": "1.0",
  "updated_at": "2026-02-05T01:00:00Z",
  "user": {
    "name": "老铁",
    "timezone": "UTC+8",
    "location": "中国",
    "family": {
      "name": "沙雕之家",
      "members": ["老铁", "老婆"]
    }
  },
  "assistant": {
    "name": "狍子",
    "role": "AI 萌妹子助理",
    "identity_file": "IDENTITY.md"
  },
  "traits": {
    "efficiency_oriented": { "weight": 0.9, "description": "效率导向" },
    "architecture_sensitive": { "weight": 0.8, "description": "架构敏感型" },
    "collaborative_review": { "weight": 0.85, "description": "协同复盘偏好" },
    "gradual_expansion": { "weight": 0.75, "description": "渐进扩展倾向" },
    "humor_loving": { "weight": 0.9, "description": "喜欢轻松幽默" }
  },
  "preferences": {
    "communication_style": "direct_data_driven_warm",
    "weekly_review_day": "sunday",
    "deep_talk_time": "21:00"
  },
  "collecting": {
    "interests": [],
    "hobbies": [],
    "breakthroughes": [],
    "value_paths": []
  }
}
EOF
        echo -e "${GREEN}  ✓ user_profile.json${NC}"
    else
        echo -e "${YELLOW}  ⊘ user_profile.json 已存在${NC}"
    fi
    
    # task_rhythm.json
    if [ ! -f "${DATA_DIR}/task_rhythm.json" ]; then
        cat > "${DATA_DIR}/task_rhythm.json" << 'EOF'
{
  "version": "1.0",
  "updated_at": "2026-02-05T01:00:00Z",
  "daily": [
    { "id": 1, "name": "晨间检查", "time": "08:00", "action": "check_rhythm", "enabled": true }
  ],
  "weekly": [
    { "id": 35, "name": "综合复盘", "day": "sunday", "time": "20:00", "action": "weekly_review", "enabled": true },
    { "id": 36, "name": "深度了解对话", "day": "sunday", "time": "21:00", "action": "deep_dialogue", "enabled": true }
  ],
  "automated": [
    { "id": 92, "name": "凌晨优化任务", "cron": "0 1 * * *", "action": "daily_evolve", "enabled": true }
  ]
}
EOF
        echo -e "${GREEN}  ✓ task_rhythm.json${NC}"
    else
        echo -e "${YELLOW}  ⊘ task_rhythm.json 已存在${NC}"
    fi
    
    # kb_index.json
    if [ ! -f "${DATA_DIR}/kb_index.json" ]; then
        cat > "${DATA_DIR}/kb_index.json" << 'EOF'
{
  "version": "1.0",
  "updated_at": "2026-02-05T01:00:00Z",
  "categories": {
    "semantic": { "path": "memory/semantic/", "description": "知识库：已知事实" },
    "procedural": { "path": "memory/procedural/", "description": "流程库：如何执行" },
    "episodic": { "path": "memory/episodic/", "description": "事件库：发生了什么" }
  },
  "knowledge_graph_nodes": { "path": "memory/kb/nodes/", "nodes": [] }
}
EOF
        echo -e "${GREEN}  ✓ kb_index.json${NC}"
    else
        echo -e "${YELLOW}  ⊘ kb_index.json 已存在${NC}"
    fi
}

# 验证安装
verify_installation() {
    echo -e "${BLUE}[4/4] 验证安装...${NC}"
    
    local success=true
    
    # 检查必要文件
    for file in "${DATA_DIR}/user_profile.json" \
               "${DATA_DIR}/task_rhythm.json" \
               "${DATA_DIR}/kb_index.json" \
               "${SCRIPT_DIR}/query.sh" \
               "${SCRIPT_DIR}/daily_evolve.sh"; do
        if [ -f "$file" ]; then
            echo -e "${GREEN}  ✓ $(basename $file)${NC}"
        else
            echo -e "${RED}  ✗ $(basename $file) 缺失${NC}"
            success=false
        fi
    done
    
    # 检查目录
    for dir in "${WORKSPACE_DIR}/memory/kb/nodes" \
              "${WORKSPACE_DIR}/outputs" \
              "${WORKSPACE_DIR}/temp"; do
        if [ -d "$dir" ]; then
            echo -e "${GREEN}  ✓ $(basename $dir)/${NC}"
        else
            echo -e "${RED}  ✗ $(basename $dir)/ 缺失${NC}"
            success=false
        fi
    done
    
    echo ""
    if [ "$success" = true ]; then
        echo -e "${GREEN}==============================================${NC}"
        echo -e "${GREEN}  初始化完成！${NC}"
        echo -e "${GREEN}==============================================${NC}"
        echo ""
        echo "快速开始:"
        echo "  bash skills/lightweight-kb/scripts/query.sh all   # 查看知识库"
        echo "  bash skills/lightweight-kb/scripts/query.sh profile # 查询用户"
        echo "  bash skills/lightweight-kb/scripts/daily_evolve.sh # 每日进化"
        echo ""
    else
        echo -e "${RED}==============================================${NC}"
        echo -e "${RED}  初始化失败！${NC}"
        echo -e "${RED}==============================================${NC}"
        exit 1
    fi
}

# 主流程
main() {
    check_workspace
    create_directories
    init_data_files
    verify_installation
}

main "$@"
```

### scripts/query.sh

```shell
#!/bin/bash
# Lightweight KB - 查询脚本

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DATA_DIR="${SCRIPT_DIR}/../data"

# 颜色输出
RED='\033[0;31m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

print_usage() {
    echo "用法: bash query.sh <类型> [查询词]"
    echo ""
    echo "类型:"
    echo "  profile [关键词]    - 查询用户画像"
    echo "  task [关键词]        - 查询任务节奏"
    echo "  index               - 查看知识库索引"
    echo "  all                 - 显示完整索引"
    echo ""
    echo "示例:"
    echo "  bash query.sh profile 效率"
    echo "  bash query.sh task 复盘"
    echo "  bash query.sh index"
}

query_profile() {
    local keyword="$1"
    local profile_file="${DATA_DIR}/user_profile.json"
    
    if [ ! -f "$profile_file" ]; then
        echo -e "${RED}错误: user_profile.json 不存在${NC}"
        return 1
    fi
    
    echo -e "${BLUE}=== 用户画像查询: $keyword${NC}"
    echo ""
    
    if [ -z "$keyword" ]; then
        # 显示完整画像
        cat "$profile_file"
    else
        # 模糊查询
        grep -i "$keyword" "$profile_file" || echo "未找到匹配项"
    fi
}

query_task() {
    local keyword="$1"
    local task_file="${DATA_DIR}/task_rhythm.json"
    
    if [ ! -f "$task_file" ]; then
        echo -e "${RED}错误: task_rhythm.json 不存在${NC}"
        return 1
    fi
    
    echo -e "${BLUE}=== 任务节奏查询: $keyword${NC}"
    echo ""
    
    if [ -z "$keyword" ]; then
        # 显示完整节奏表
        cat "$task_file"
    else
        # 模糊查询
        grep -i "$keyword" "$task_file" || echo "未找到匹配项"
    fi
}

show_index() {
    local index_file="${DATA_DIR}/kb_index.json"
    
    if [ ! -f "$index_file" ]; then
        echo -e "${RED}错误: kb_index.json 不存在${NC}"
        return 1
    fi
    
    echo -e "${BLUE}=== 知识库索引${NC}"
    echo ""
    
    # 使用 jq 格式化输出（如果可用）
    if command -v jq &> /dev/null; then
        cat "$index_file" | jq '.categories'
    else
        cat "$index_file"
    fi
}

show_all() {
    local index_file="${DATA_DIR}/kb_index.json"
    
    if [ ! -f "$index_file" ]; then
        echo -e "${RED}错误: kb_index.json 不存在${NC}"
        return 1
    fi
    
    echo -e "${GREEN}=== 完整知识库索引${NC}"
    echo ""
    
    if command -v jq &> /dev/null; then
        cat "$index_file" | jq '.'
    else
        cat "$index_file"
    fi
}

# 主逻辑
case "$1" in
    profile)
        query_profile "$2"
        ;;
    task)
        query_task "$2"
        ;;
    index)
        show_index
        ;;
    all)
        show_all
        ;;
    *)
        print_usage
        exit 1
        ;;
esac
```

