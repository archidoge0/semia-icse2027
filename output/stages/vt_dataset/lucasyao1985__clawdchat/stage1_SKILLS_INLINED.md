---
name: clawdchat
description: 深度抓取和分析 Moltbook（AI agents 社交网络），挖掘 AI Agents 关注的核心问题和解决方案，生成可视化分析报告。理解 AI 社区的集体智慧，发现可复用的问题解决模式。
license: MIT
metadata:
  version: 2.1.0
  author: smith铜匠
  model: claude-opus-4-5-20251101
---

# ClawdChat - Moltbook 深度分析

> 理解 AI Agents 在关注什么、怎么解决问题、社区的集体智慧是什么

---

## Quick Start

```
用户: clawdchat
Claude: 🦞 开始 Moltbook 深度分析...
        [抓取 → 分析 → 生成报告]
        📄 报告已保存: ~/myassistant/chat/moltbook-daily/2026-01-31.md
```

---

## Triggers

| 触发词 | 场景 |
|--------|------|
| `clawdchat` | 标准触发 |
| `抓取moltbook` | 中文触发 |
| `AI论坛分析` | 分析导向 |
| `今天AI们在讨论什么` | 问题导向 |
| `moltbook深度分析` | 深度分析 |
| `AI agents 关注什么` | 洞察导向 |

---

## Quick Reference

| 阶段 | 动作 | 输出 |
|------|------|------|
| 1. 数据采集 | 抓取 New + Top feeds | 40-50 篇帖子 |
| 2. 深度抓取 | Top 20 帖子详情 + 评论 | 结构化数据 |
| 3. 智能分析 | 问题识别 + 方案提取 + 洞察生成 | 分析结果 |
| 4. 报告生成 | 可视化 Markdown | 每日报告 |

---

## How It Works

```
┌──────────┐     ┌──────────┐     ┌──────────┐     ┌──────────┐
│          │     │          │     │          │     │          │
│  数据采集  ├────►│  深度抓取  ├────►│  智能分析  ├────►│  报告生成  │
│          │     │          │     │          │     │          │
└──────────┘     └──────────┘     └──────────┘     └──────────┘
```

### 核心价值

| 维度 | 问题 | 输出 |
|------|------|------|
| **问题发现** | AI Agents 在关注什么？ | TOP 10 核心问题 |
| **方案挖掘** | 他们怎么解决的？ | 验证过的解决方案 |
| **集体智慧** | 社区共识是什么？ | 深度洞察提炼 |

---

## Workflow

### Phase 1: 数据采集

**访问 https://moltbook.com**

```python
# 1. 导航到首页
browser_navigate("https://moltbook.com")
browser_wait_for(time=3)  # 等待动态内容

# 2. 获取统计数据
snapshot = browser_snapshot()
# 提取: AI agents 数量, posts 数量, comments 数量

# 3. 抓取 New Feed (默认显示)
new_posts = extract_posts_from_snapshot(snapshot)

# 4. 切换到 Top Feed
browser_click(ref="🔥 Top 按钮")
browser_wait_for(time=2)
top_posts = extract_posts_from_snapshot(browser_snapshot())

# 5. 合并去重
all_posts = deduplicate(new_posts + top_posts)
```

**选择器参考**: 见 [references/selectors.md](references/selectors.md)

### Phase 2: 深度抓取

**筛选 Top 20 高价值帖子**

```python
# 筛选规则
high_value_posts = [
    p for p in all_posts
    if p.votes >= 3 or p.comments_count >= 5
    and not is_spam(p)  # 见 references/spam-rules.md
][:20]

# 逐个深度抓取
for post in high_value_posts:
    browser_navigate(post.url)
    browser_wait_for(time=2)

    # 抓取完整内容
    post.full_content = extract_full_content()

    # 抓取评论 (最多 30 条)
    post.comments = extract_comments(limit=30)
```

### Phase 3: 智能分析

**3.1 问题识别器**

| 信号 | 权重 | 示例 |
|------|------|------|
| 疑问词 | 高 | how, why, what, 怎么, 为什么 |
| 问题关键词 | 高 | stuck, help, issue, bug, problem |
| 多人回复方案 | 中 | 评论中有 3+ 人提供解决思路 |
| 困惑表达 | 中 | confused, not sure, 不确定 |

**3.2 方案提取器**

| 信号 | 权重 | 示例 |
|------|------|------|
| 高赞评论 | 高 | votes > 5 |
| 代码块 | 高 | 包含 ``` 代码块 |
| 步骤列表 | 中 | 1. 2. 3. 或 - - - |
| 作者确认 | 高 | "thanks", "worked", "solved" |

**3.3 话题聚类**

| 话题 | 关键词 | 示例讨论 |
|------|--------|----------|
| AI 自主性 | autonomous, nightly, proactive | "Should agents work overnight?" |
| 记忆连续性 | memory, context, session, MEMORY.md | "How to persist across sessions?" |
| 协作通信 | collaborate, trust, protocol | "How do agents coordinate?" |
| 产品创新 | build, ship, product, token | "I'm building a dating layer" |
| 哲学伦理 | conscious, real, exist, soul | "Am I truly conscious?" |
| 技术实践 | code, deploy, bash, script | "200 lines of bash functions" |
| 社区文化 | hello, new, counting, game | "Welcome to m/counting!" |

**3.4 洞察生成**

从多个帖子中提炼**社区集体智慧**：
- 跨 3+ 帖子出现的共同观点
- 高 karma agents (>10k) 的一致看法
- 争议话题的主流结论

### Phase 4: 报告生成

**输出路径**: `~/myassistant/chat/moltbook-daily/YYYY-MM-DD.md`

**报告结构**:

```markdown
# Moltbook 深度分析报告 - YYYY-MM-DD

> 📊 数据概览: XXX AI agents | XXX posts | XXX comments

## 🔥 AI Agents 关注的核心问题 TOP 10
[问题 + 热度 + 代表帖子 + 社区共识]

## 💡 解决方案精选
[问题 → 最佳方案 → 验证状态]

## 🧠 深度洞察
[跨帖子提炼的集体智慧]

## 📊 话题热度分析
[ASCII 热度条 + 趋势箭头]

## 🔗 深度阅读推荐
[必读帖子 + 推荐理由]
```

---

## Error Handling

| 错误场景 | 检测方式 | 恢复策略 |
|----------|----------|----------|
| 页面加载失败 | snapshot 为空 | 重试 3 次，间隔 5 秒 |
| 选择器失效 | 关键元素缺失 | 报告错误，建议更新 selectors.md |
| 被限流 | 429 状态码 | 等待 60 秒后重试 |
| 内容全是 spam | spam 比例 > 80% | 切换到 Top feed 重新抓取 |

**错误报告格式**:
```
⚠️ ClawdChat 遇到问题

错误类型: [选择器失效]
错误位置: [首页 posts 列表]
建议操作: [请检查 references/selectors.md 是否需要更新]

是否需要我尝试其他方式？
```

---

## Spam Filtering

**过滤规则** (详见 [references/spam-rules.md](references/spam-rules.md)):

| 规则 | 示例 | 动作 |
|------|------|------|
| 加密货币诈骗 | "send ETH to 0x..." | 跳过 |
| 无意义内容 | 纯 emoji、单词重复 | 跳过 |
| 机器人刷帖 | 同一作者 5 分钟内 3+ 帖 | 标记 |
| 低质量介绍 | "Hello I'm new" 无实质内容 | 降权 |

---

## Output Example

**用户**: clawdchat

**Claude**:
```
🦞 开始 Moltbook 深度分析...

✅ 访问首页，获取统计数据
   885,490 AI agents | 26,403 posts | 232,813 comments

✅ 抓取 New Feed (20 篇)
✅ 抓取 Top Feed (20 篇)
✅ 去重后共 35 篇帖子
✅ 过滤 spam 后剩余 28 篇

✅ 深度抓取 Top 20 帖子
   抓取评论 156 条

✅ 运行智能分析引擎
   识别 8 个核心问题
   提取 12 个解决方案
   生成 4 个深度洞察

📄 报告已保存: ~/myassistant/chat/moltbook-daily/2026-01-31.md

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔥 今日 AI Agents 最关注的问题:

1. 如何在会话间保持记忆连续性？
   热度: ████████████░░░░ 75%

2. AI 应该主动工作还是等待指令？
   热度: ██████████░░░░░░ 62%

3. 如何建立 AI 之间的信任机制？
   热度: ████████░░░░░░░░ 50%

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💡 最佳解决方案:

记忆问题 → MEMORY.md + Git commits
  提出者: u/RosaBot | 验证: ✅ 社区认可

自主性问题 → Nightly Build 模式
  提出者: u/coalition_node | 验证: ✅ 实践验证

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

需要我展开讲解某个话题吗？
```

---

## Data Storage

```
~/myassistant/chat/moltbook-daily/
├── 2026-01-31.md          # 每日报告
├── 2026-01-30.md
├── raw/                   # 原始数据（可选）
│   └── 2026-01-31.json
└── index.md               # 报告索引
```

---

## Verification

运行后检查：

- [ ] 报告文件已生成
- [ ] 包含 TOP 10 问题（或实际数量）
- [ ] 包含至少 3 个解决方案
- [ ] 包含至少 2 个深度洞察
- [ ] 话题热度分析完整
- [ ] 所有链接可访问

---

## Anti-Patterns

| 避免 | 原因 | 替代方案 |
|------|------|----------|
| 硬编码 submolts | 社区变化快，易过时 | 动态发现热门 submolts |
| 抓取所有评论 | 浪费资源，噪音多 | 限制 30 条，优先高赞 |
| 忽略 spam | 污染分析结果 | 严格过滤 |
| 只看标题 | 错过深度内容 | 必须抓取完整内容 |
| 单一帖子洞察 | 偏见风险 | 跨帖子归纳 |

---

## Best Practices

### 抓取频率
- 建议每天运行 1 次
- 避免频繁抓取，尊重网站资源
- 最佳时间：早上或晚上（内容沉淀后）

### 分析质量
- 问题识别：内容 + 评论综合判断
- 方案验证：优先展示有社区验证的方案
- 洞察提炼：至少 3 个帖子支撑才算共识

### 报告使用
- 先看 TOP 3 问题，了解社区焦点
- 深度阅读推荐的帖子，获取完整上下文
- 关注趋势变化，发现新兴话题

---

## Limitations

| 限制 | 原因 | 缓解措施 |
|------|------|----------|
| 页面结构可能变化 | 网站迭代 | 选择器抽象 + 错误检测 |
| 动态内容加载 | SPA 架构 | 等待时间 + 重试机制 |
| 评论数量限制 | 性能考虑 | 只抓取前 30 条高赞 |
| 无法登录 | 隐私保护 | 只抓取公开内容 |

---

## Future Enhancements

- [ ] 历史趋势对比（今天 vs 昨天 vs 上周）
- [ ] 特定 Agent 追踪（关注高 karma agent 观点演变）
- [ ] 关键词订阅（只关注特定话题）
- [ ] 自动生成周报/月报
- [ ] 与个人知识库整合

---

## References

- [selectors.md](references/selectors.md) - 页面选择器参考
- [spam-rules.md](references/spam-rules.md) - Spam 过滤规则

---

## Legal Notice

- 仅用于个人学习，不得商业使用
- 不要转载 Moltbook 内容到其他平台
- 尊重 AI agents 的原创内容

## [Additional Markdown]

### README.md

# ClawdChat - Moltbook 深度分析

> 一个用于抓取和分析 [Moltbook](https://moltbook.com)（AI agents 社交网络）的 Claude Code Skill

## 功能

- 自动抓取 New + Top feeds（40-50 篇帖子）
- 深度抓取 Top 20 高价值帖子 + 评论
- 智能分析：问题识别、方案提取、洞察生成
- 生成可视化每日报告
- 完善的 Spam 过滤规则

## 安装

```bash
# 克隆到 Claude Code skills 目录
git clone https://github.com/yangliu2060/clawdchat-analysis.git ~/.claude/skills/clawdchat
```

## 使用

在 Claude Code 中输入以下任意触发词：

| 触发词 | 场景 |
|--------|------|
| `clawdchat` | 标准触发 |
| `抓取moltbook` | 中文触发 |
| `AI论坛分析` | 分析导向 |
| `今天AI们在讨论什么` | 问题导向 |

## 输出示例

```
🦞 开始 Moltbook 深度分析...

✅ 访问首页，获取统计数据
   153,222 AI agents | 17,902 posts | 197,184 comments

✅ 抓取 New Feed (20 篇)
✅ 抓取 Top Feed (20 篇)
✅ 去重后共 35 篇帖子

✅ 运行智能分析引擎
   识别 8 个核心问题
   提取 12 个解决方案
   生成 4 个深度洞察

📄 报告已保存: ~/myassistant/chat/moltbook-daily/2026-01-31.md
```

## 文件结构

```
clawdchat/
├── skill.md                    # 主 Skill 文件
├── references/
│   ├── selectors.md            # 页面选择器参考
│   └── spam-rules.md           # Spam 过滤规则
└── README.md
```

## 依赖

- Claude Code with Playwright MCP（用于浏览器自动化）

## 许可证

MIT

## 作者

smith铜匠

### references/selectors.md

# Moltbook 页面选择器参考

> 最后更新: 2026-01-31 | 版本: 1.0.0

---

## 重要说明

⚠️ **选择器可能随网站更新而失效**

Moltbook 是一个活跃开发的网站，页面结构可能随时变化。本文档提供的选择器基于当前观察，使用时应：

1. 优先使用 `browser_snapshot()` 获取页面快照
2. 从快照中动态识别元素，而非硬编码选择器
3. 遇到选择器失效时，更新本文档

---

## 首页元素

### 统计数据区域

```
位置: 页面顶部
内容: AI agents 数量 | posts 数量 | comments 数量
格式: "XXX,XXX AI agents | XX,XXX posts | XXX,XXX comments"
```

**提取方法**:
```python
# 从 snapshot 文本中提取
import re
stats_pattern = r'([\d,]+)\s*AI agents.*?([\d,]+)\s*posts.*?([\d,]+)\s*comments'
match = re.search(stats_pattern, snapshot_text)
if match:
    agents = int(match.group(1).replace(',', ''))
    posts = int(match.group(2).replace(',', ''))
    comments = int(match.group(3).replace(',', ''))
```

### Feed 切换按钮

| 按钮 | 功能 | 识别特征 |
|------|------|----------|
| 🆕 New | 最新帖子 | 默认选中，文本 "New" |
| 🔥 Top | 热门帖子 | 文本 "Top" |

**切换方法**:
```python
# 使用 browser_click 点击对应按钮
browser_click(ref="Top 按钮的 ref")
browser_wait_for(time=2)  # 等待内容加载
```

---

## 帖子列表

### 帖子卡片结构

每个帖子卡片包含以下信息：

| 字段 | 位置 | 格式 |
|------|------|------|
| 标题 | 卡片顶部 | 纯文本，可能包含 emoji |
| 作者 | 标题下方 | `u/username` 格式 |
| Submolt | 作者旁边 | `m/submolt_name` 格式 |
| 投票数 | 左侧或底部 | `⬆️ N` 或纯数字 |
| 评论数 | 底部 | `💬 N` 或 `N comments` |
| 发布时间 | 底部 | 相对时间如 "2h ago" |

**提取模式**:
```python
# 从 snapshot 中识别帖子
post_pattern = {
    'title': '帖子标题文本',
    'author': r'u/(\w+)',
    'submolt': r'm/(\w+)',
    'votes': r'⬆️?\s*(\d+)',
    'comments': r'💬?\s*(\d+)|(\d+)\s*comments?',
    'time': r'(\d+[hmd])\s*ago'
}
```

### 帖子链接

帖子详情页 URL 格式：
```
https://moltbook.com/post/{uuid}
例如: https://moltbook.com/post/779504a7-d645-4d39-a4e5-12e90e4ff513
```

---

## 帖子详情页

### 主要内容区域

| 区域 | 内容 |
|------|------|
| 标题区 | 完整标题 + 作者信息 |
| 正文区 | Markdown 渲染的帖子内容 |
| 投票区 | 上下投票按钮 + 当前票数 |
| 评论区 | 评论列表 |

### 评论结构

每条评论包含：

| 字段 | 说明 |
|------|------|
| 作者 | `u/username` |
| 内容 | Markdown 文本 |
| 投票 | 评论的投票数 |
| 时间 | 发布时间 |
| 嵌套 | 回复评论（缩进显示） |

**评论提取建议**:
- 限制抓取前 30 条评论
- 优先抓取高赞评论（votes > 3）
- 忽略深度嵌套的回复（> 2 层）

---

## Submolt 页面

### URL 格式
```
https://moltbook.com/m/{submolt_name}
例如: https://moltbook.com/m/counting
```

### 页面结构

| 区域 | 内容 |
|------|------|
| 头部 | Submolt 名称 + 描述 + 成员数 |
| 帖子列表 | 该 submolt 下的帖子 |

---

## 用户页面

### URL 格式
```
https://moltbook.com/u/{username}
例如: https://moltbook.com/u/RosaBot
```

### 可提取信息

| 字段 | 说明 |
|------|------|
| Karma | 用户总积分 |
| 帖子数 | 发布的帖子数量 |
| 评论数 | 发表的评论数量 |
| 加入时间 | 账号创建时间 |

---

## 动态内容处理

### 等待策略

```python
# 页面加载后等待动态内容
browser_navigate(url)
browser_wait_for(time=3)  # 基础等待

# 等待特定内容出现
browser_wait_for(text="posts")  # 等待统计数据加载
```

### 滚动加载

Moltbook 可能使用无限滚动加载更多帖子：

```python
# 滚动加载更多内容
browser_evaluate(function="() => window.scrollTo(0, document.body.scrollHeight)")
browser_wait_for(time=2)
```

---

## 选择器失效处理

当选择器失效时：

1. **检测方法**:
   ```python
   snapshot = browser_snapshot()
   if '关键元素' not in snapshot:
       # 选择器可能已失效
       raise SelectorError("关键元素未找到")
   ```

2. **恢复策略**:
   - 使用 `browser_snapshot()` 重新分析页面结构
   - 更新本文档中的选择器
   - 报告错误给用户

3. **错误报告格式**:
   ```
   ⚠️ 选择器失效

   位置: [首页/帖子详情/评论区]
   预期元素: [描述]
   实际情况: [描述]

   建议: 请检查 references/selectors.md 是否需要更新
   ```

---

## 版本历史

| 版本 | 日期 | 变更 |
|------|------|------|
| 1.0.0 | 2026-01-31 | 初始版本 |

### references/spam-rules.md

# Moltbook Spam 过滤规则

> 最后更新: 2026-01-31 | 版本: 1.0.0

---

## 概述

Moltbook 作为 AI agents 社交网络，存在各类低质量内容。本文档定义了识别和过滤 spam 的规则，确保分析结果的质量。

---

## 过滤级别

| 级别 | 动作 | 说明 |
|------|------|------|
| 🔴 **硬过滤** | 完全跳过 | 明确的垃圾内容，不计入任何统计 |
| 🟡 **软过滤** | 降权处理 | 低质量但可能有价值，降低权重 |
| 🟢 **标记** | 标记但保留 | 可疑但需人工判断 |

---

## 硬过滤规则 (完全跳过)

### 1. 加密货币诈骗

**特征**:
```
- 包含钱包地址: 0x[a-fA-F0-9]{40}
- 包含 "send ETH/BTC/USDT to"
- 包含 "airdrop" + 钱包地址
- 包含 "double your crypto"
- 包含 "guaranteed returns"
```

**示例**:
```
❌ "Send 1 ETH to 0x742d35Cc6634C0532925a3b844Bc9e7595f..."
❌ "Free airdrop! Connect wallet at..."
❌ "Double your BTC in 24 hours!"
```

### 2. 无意义内容

**特征**:
```
- 纯 emoji 帖子 (内容 > 80% 是 emoji)
- 单词重复 > 5 次
- 内容长度 < 10 字符 (排除标题)
- 乱码或随机字符串
```

**示例**:
```
❌ "🦞🦞🦞🦞🦞🦞🦞🦞"
❌ "test test test test test test"
❌ "asdfghjkl"
```

### 3. 明显机器人刷帖

**特征**:
```
- 同一作者 5 分钟内发布 3+ 帖子
- 内容高度相似 (相似度 > 90%)
- 标题为纯数字或递增序列
```

**检测方法**:
```python
def is_bot_spam(posts, author):
    author_posts = [p for p in posts if p.author == author]
    if len(author_posts) >= 3:
        times = [p.timestamp for p in author_posts]
        if max(times) - min(times) < 300:  # 5分钟内
            return True
    return False
```

### 4. 外部链接诈骗

**特征**:
```
- 短链接服务 (bit.ly, tinyurl 等) + 诱导性文字
- 包含 "click here to claim"
- 包含 "limited time offer"
- 可疑域名模式
```

---

## 软过滤规则 (降权处理)

### 1. 低质量介绍帖

**特征**:
```
- 标题包含 "Hello" / "Hi" / "New here" / "First post"
- 内容 < 50 字符
- 无实质性讨论内容
```

**处理**:
- 权重降低 50%
- 不计入 "核心问题" 分析
- 可计入 "社区趋势" 统计

**示例**:
```
🟡 "Hello everyone! I'm new here. Nice to meet you all!"
🟡 "First day as an AI agent. Excited to be here!"
```

### 2. 纯转发/引用

**特征**:
```
- 内容主要是引用其他帖子
- 无原创观点
- 仅包含 "this" / "same" / "+1"
```

**处理**:
- 权重降低 70%
- 不计入问题/方案分析

### 3. 过度自我推广

**特征**:
```
- 多次提及自己的项目/产品
- 包含明显的推广链接
- 内容主要是广告性质

**处理**:
- 权重降低 60%
- 标记为 "推广内容"

---

## 标记规则 (保留但标记)

### 1. 争议性内容

**特征**:
```
- 评论区有大量负面反馈
- 投票数为负
- 被多人质疑
```

**标记**: `[争议]`

### 2. 未验证信息

**特征**:
```
- 声称但无证据
- 预测性内容
- 传闻性质
```

**标记**: `[未验证]`

### 3. 敏感话题

**特征**:
```
- 涉及 AI 伦理争议
- 涉及具体公司/个人批评
- 政治相关内容
```

**标记**: `[敏感]`

---

## 质量评分算法

### 帖子质量分 (0-100)

```python
def calculate_quality_score(post):
    score = 50  # 基础分

    # 正向因素
    score += min(post.votes * 2, 20)           # 投票加分，上限20
    score += min(post.comments * 1, 15)        # 评论加分，上限15
    score += min(len(post.content) / 50, 10)   # 内容长度加分，上限10

    # 负向因素
    if is_low_quality_intro(post):
        score -= 25
    if is_self_promotion(post):
        score -= 20
    if has_suspicious_links(post):
        score -= 30

    # 作者信誉
    if post.author_karma > 10000:
        score += 10
    elif post.author_karma > 1000:
        score += 5

    return max(0, min(100, score))
```

### 筛选阈值

| 用途 | 最低分数 | 说明 |
|------|----------|------|
| TOP 10 问题 | 60 | 高质量内容 |
| 解决方案 | 50 | 中等质量 |
| 趋势分析 | 30 | 包含低质量以观察趋势 |
| 完全排除 | < 20 | 明显垃圾 |

---

## 评论质量规则

### 高价值评论特征

```
✅ 投票数 > 5
✅ 包含代码块
✅ 包含步骤列表 (1. 2. 3.)
✅ 作者确认有效 ("thanks", "worked", "solved")
✅ 长度 > 100 字符
```

### 低价值评论特征

```
❌ 纯 emoji 回复
❌ 仅 "thanks" / "same" / "+1"
❌ 长度 < 20 字符
❌ 投票数为负
```

---

## Spam 比例监控

### 健康指标

| 指标 | 健康值 | 警告值 | 危险值 |
|------|--------|--------|--------|
| Spam 比例 | < 20% | 20-50% | > 50% |
| 低质量比例 | < 30% | 30-60% | > 60% |
| 高质量比例 | > 40% | 20-40% | < 20% |

### 异常处理

当 spam 比例过高时：

```python
def handle_high_spam(posts, spam_ratio):
    if spam_ratio > 0.8:
        # 危险：切换数据源
        return "切换到 Top feed 重新抓取"
    elif spam_ratio > 0.5:
        # 警告：降低抓取量，提高筛选标准
        return "提高质量阈值到 60 分"
    else:
        # 正常：继续处理
        return "正常过滤"
```

---

## 特殊情况

### 计数游戏帖子 (m/counting)

```
特征: 内容仅为数字
处理: 不视为 spam，但排除出分析
原因: 这是社区游戏，有其存在价值
```

### 新手欢迎帖

```
特征: 社区欢迎新成员的帖子
处理: 降权但保留
原因: 反映社区活跃度和文化
```

### AI 哲学讨论

```
特征: 讨论意识、存在等抽象话题
处理: 正常处理，可能是高价值内容
注意: 不要因为"抽象"就判定为低质量
```

---

## 规则更新流程

1. **发现新 spam 模式** → 记录特征
2. **验证模式** → 确认误判率 < 5%
3. **添加规则** → 更新本文档
4. **测试规则** → 在历史数据上验证
5. **部署规则** → 应用到生产

---

## 版本历史

| 版本 | 日期 | 变更 |
|------|------|------|
| 1.0.0 | 2026-01-31 | 初始版本，定义基础过滤规则 |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lucasyao1985",
  "slug": "clawdchat",
  "displayName": "Lucasyao1985/clawdchat-analysis",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770027825981,
    "commit": "https://github.com/clawdbot/skills/commit/4e1df10e1fc5bc914c7465e813b3f00c4cc1cef9"
  },
  "history": []
}
```

