---
name: brand-monitor
version: 1.1.0
description: 新能源汽车品牌舆情监控 - 自动搜索、分析国内平台的品牌提及情况
author: OpenClaw Community
license: MIT
keywords:
  - brand
  - monitoring
  - sentiment
  - social-media
  - new-energy-vehicle
  - automotive
allowed-tools:
  - web_search
  - web_fetch
  - message
compatibility:
  - openclaw >= 2026.2.0
---

# 新能源汽车品牌舆情监控 Skill

专为新能源汽车品牌打造的零代码舆情监控解决方案。自动监控小红书、微博、汽车之家、懂车帝、易车网、知乎、百度贴吧、抖音/快手等国内平台的品牌提及。

## 何时使用此 Skill

当用户提到以下内容时，激活此 skill：

- "执行品牌监控"
- "检查品牌提及"
- "分析品牌趋势"
- "检查品牌警报"
- "舆情监控"
- "品牌声誉"
- 提到具体品牌名称 + "监控"、"分析"、"趋势"

## 核心功能

### 1. 每日监控 (monitor)

搜索国内各平台的品牌提及，分析情感和影响力，生成结构化报告。

**监控平台：**
- 📕 小红书 (xiaohongshu.com) - 用户真实体验
- 🔴 微博 (weibo.com) - 实时热点
- 🚗 汽车之家 (autohome.com.cn) - 专业评测
- 🎬 懂车帝 (dongchedi.com) - 视频评测
- 🚙 易车网 (yiche.com) - 新车资讯
- 🤔 知乎 (zhihu.com) - 深度讨论
- 💬 百度贴吧 (tieba.baidu.com) - 车友交流
- 🎵 抖音/快手 - 短视频

### 2. 实时警报 (alert)

每小时检测需要关注的提及：
- 🚨 负面提及（情感 < -0.5，影响力 > 100）
- 🔥 病毒式传播（互动数 > 5000）
- ⚠️ 危机信号（安全、召回、自燃、维权等）
- 👥 群体性投诉
- 📰 汽车媒体报道

### 3. 趋势分析 (analyze-trend)

分析历史数据，生成趋势报告：
- 📈 提及数量趋势
- 😊 情感变化趋势
- 📱 平台分布变化
- 💪 影响力趋势
- 🔥 热门话题演变

## 配置要求

在使用前，需要配置以下参数（通过 config.json 或对话中提供）：

- `brand_name` (必需): 要监控的品牌名称
- `brand_aliases` (可选): 品牌别名列表，如车型名称
- `platforms` (可选): 监控平台列表，默认全部国内平台
- `monitor_hours` (可选): 监控时间范围（小时），默认 24
- `feishu_webhook` (必需): 飞书机器人 Webhook URL

**新能源汽车行业配置：**
- `industry_specific.focus_keywords`: 关注关键词（续航、充电、智驾等）
- `industry_specific.kol_min_followers`: KOL 最小粉丝数阈值
- `industry_specific.media_accounts`: 重点汽车媒体账号列表

## Prompts

此 skill 包含三个主要 prompt 文件：

1. **prompts/monitor.md** - 每日监控流程
2. **prompts/alert.md** - 实时警报流程
3. **prompts/analyze-trend.md** - 趋势分析流程

详细的执行指令请参考各 prompt 文件。

## 使用示例

### 执行每日监控

```
执行品牌监控
```

或

```
搜索过去 24 小时关于"理想汽车"的所有提及并分析
```

### 检查实时警报

```
检查品牌警报
```

或

```
立即检查是否有需要关注的负面提及
```

### 分析趋势

```
分析过去 7 天的品牌趋势
```

或

```
生成本周的品牌监控周报
```

## 报告格式

报告将通过飞书推送，包含：

- 📊 总览统计（总数、情感分布）
- 🔥 热门提及 Top 5（标注汽车媒体大V）
- 📱 平台分布
- 🔥 热门话题（续航、充电、智驾等）
- 💡 关键洞察
- 🎯 建议行动

## 汽车媒体识别

系统会自动识别并标注汽车媒体：

- ⭐ 官方媒体（汽车之家、懂车帝、易车网等）
- 🎖️ 认证编辑（媒体认证账号）
- 👑 行业 KOL（粉丝数 > 10万的汽车博主）

## 新能源汽车特定问题识别

系统会特别关注新能源汽车行业的常见问题：

- 续航虚标、续航焦虑
- 充电故障、充电速度慢
- 电池衰减、电池安全
- 自燃、断轴、异响
- 智驾故障、OTA 问题
- 售后服务、维权

## 安全性

此 skill：
- ✅ 只使用 OpenClaw 内置工具（web_search, web_fetch, message）
- ✅ 不执行任何 shell 命令
- ✅ 不访问文件系统
- ✅ 不发送数据到第三方服务器（除了配置的飞书 Webhook）
- ✅ 所有数据处理在本地完成

## 依赖

- OpenClaw v2026.2.0+
- 已配置的 LLM（Claude/GPT/Gemini）
- 飞书账号（用于接收报告）

## 文档

- [新能源汽车品牌监控-完整指南](新能源汽车品牌监控-完整指南.md)
- [一键配置定时任务](一键配置定时任务.md)
- [快速开始](快速开始.md)
- [部署指南](部署指南.md)
- [使用指南](使用指南.md)
- [更新说明](更新说明.md)

## 故障排查

如果遇到问题：

1. 检查 OpenClaw 是否正常运行：`openclaw doctor`
2. 验证 skill 已加载：`openclaw skills list | grep brand-monitor`
3. 检查配置文件：`cat config.json`
4. 查看日志：`tail -f ~/.openclaw/logs/gateway.log`

## 贡献

欢迎贡献！请查看 [README.md](README.md) 了解贡献指南。

## 许可证

MIT License

---

**Made with ❤️ for New Energy Vehicle Brands**

## [Additional Markdown]

### AgentSkills规范说明.md

# AgentSkills 规范说明

## 什么是 AgentSkills？

AgentSkills 是 Anthropic 在 2025年12月发布的开放标准，用于定义 AI 代理的技能。OpenClaw、Microsoft、GitHub、Cursor 等工具都采用了这个规范。

## 为什么要使用 AgentSkills 规范？

### 1. 跨平台兼容
- 一次编写，多平台使用
- 不绑定特定工具或平台
- 社区生态更丰富

### 2. 更好的安全性
- 明确声明 `allowed-tools`
- 可审计的权限系统
- 避免意外的危险操作

### 3. 更清晰的文档
- YAML frontmatter 包含元数据
- Markdown 文档人类可读
- AI 和人类都能理解

## OpenClaw Skill 的正确格式

### 文件结构

```
my-skill/
├── SKILL.md              # 必需：元数据 + 文档
├── prompts/              # 可选：提示词文件
│   ├── task1.md
│   └── task2.md
├── scripts/              # 可选：可执行脚本
│   └── helper.py
├── references/           # 可选：按需加载的文档
│   └── api-docs.md
├── assets/               # 可选：模板、文件
│   └── template.json
├── config.example.json   # 可选：配置示例
└── README.md             # 可选：详细说明
```

### SKILL.md 格式

```markdown
---
name: skill-name
version: 1.0.0
description: 简短描述
author: 作者名
license: MIT
keywords:
  - keyword1
  - keyword2
allowed-tools:
  - web_search
  - web_fetch
  - message
compatibility:
  - openclaw >= 2026.2.0
---

# Skill 标题

详细的使用说明...

## 何时使用此 Skill

列出触发条件...

## 功能说明

详细功能描述...
```

### YAML Frontmatter 字段说明

| 字段 | 必需 | 说明 |
|------|------|------|
| `name` | ✅ | Skill 唯一标识符 |
| `version` | ✅ | 版本号（语义化版本） |
| `description` | ✅ | 简短描述（1-2句话） |
| `author` | 推荐 | 作者或组织名 |
| `license` | 推荐 | 开源许可证 |
| `keywords` | 推荐 | 关键词列表 |
| `allowed-tools` | ✅ | 允许使用的工具列表 |
| `compatibility` | 可选 | 兼容性要求 |

## allowed-tools 安全说明

### 安全的工具

✅ **推荐使用：**
- `web_search` - 搜索公开网页
- `web_fetch` - 获取网页内容
- `message` - 发送消息
- `Read` - 读取文件（限定路径）

### 危险的工具

⚠️ **谨慎使用：**
- `Bash(command)` - 执行特定命令（需明确指定）
- `Write` - 写入文件（需限定路径）

❌ **避免使用：**
- `Bash(*)` - 执行任意命令（极度危险）
- `Bash` - 无限制的 shell 访问

### 示例

**安全的声明：**
```yaml
allowed-tools:
  - web_search
  - web_fetch
  - message
  - Bash(pdftotext:*)  # 只允许 pdftotext 命令
  - Read(./data/*)     # 只读取 data 目录
```

**危险的声明：**
```yaml
allowed-tools:
  - Bash(*)            # ❌ 可以执行任意命令
  - Bash               # ❌ 无限制访问
  - Write              # ❌ 可以写入任意文件
```

## 与旧格式的对比

### ❌ 旧格式（skill.json）

```json
{
  "name": "my-skill",
  "version": "1.0.0",
  "description": "描述",
  "tools": ["web_search", "web_fetch"],
  "prompts": {
    "task1": {
      "name": "任务1",
      "prompt": "提示词内容..."
    }
  }
}
```

**问题：**
- 不符合 OpenClaw 规范
- 无法跨平台使用
- 缺少安全声明
- 文档和代码混在一起

### ✅ 新格式（SKILL.md）

```markdown
---
name: my-skill
version: 1.0.0
description: 描述
allowed-tools:
  - web_search
  - web_fetch
---

# My Skill

详细文档...

## 使用方法

...
```

**优势：**
- 符合 AgentSkills 规范
- 跨平台兼容
- 明确的安全声明
- 文档清晰易读

## 迁移指南

### 从 skill.json 迁移到 SKILL.md

1. **创建 SKILL.md 文件**
   ```bash
   touch SKILL.md
   ```

2. **添加 YAML frontmatter**
   - 从 skill.json 复制元数据
   - 添加 `allowed-tools` 声明
   - 添加 `compatibility` 要求

3. **编写文档内容**
   - 何时使用此 skill
   - 功能说明
   - 使用示例
   - 配置说明

4. **移动 prompts**
   - 如果 skill.json 中有内联 prompts
   - 创建 `prompts/` 目录
   - 每个 prompt 一个 .md 文件

5. **创建配置示例**
   - 如果有配置项
   - 创建 `config.example.json`

6. **删除 skill.json**
   ```bash
   rm skill.json
   ```

7. **测试**
   ```bash
   openclaw skills reload
   openclaw skills list
   ```

## 最佳实践

### 1. 最小权限原则

只声明必需的工具：

```yaml
# ✅ 好
allowed-tools:
  - web_search
  - message

# ❌ 不好
allowed-tools:
  - web_search
  - web_fetch
  - message
  - Bash(*)
  - Write
```

### 2. 明确的文档

在 SKILL.md 中清楚说明：
- 何时使用此 skill
- 需要什么配置
- 有什么限制
- 如何排查问题

### 3. 配置示例

提供 `config.example.json`：
```json
{
  "api_key": "your-api-key",
  "endpoint": "https://api.example.com"
}
```

### 4. 版本管理

使用语义化版本：
- `1.0.0` - 初始版本
- `1.1.0` - 新增功能
- `1.0.1` - Bug 修复
- `2.0.0` - 破坏性变更

### 5. 关键词优化

添加相关关键词，方便搜索：
```yaml
keywords:
  - brand
  - monitoring
  - sentiment
  - social-media
  - automotive
```

## 安全检查清单

在发布 skill 前，检查：

- [ ] 使用 SKILL.md 格式（不是 skill.json）
- [ ] 有 YAML frontmatter
- [ ] 明确声明 `allowed-tools`
- [ ] 不使用 `Bash(*)` 或无限制的 `Bash`
- [ ] 不使用无限制的 `Write`
- [ ] 有清晰的文档说明
- [ ] 有配置示例（如需要）
- [ ] 测试过所有功能
- [ ] 版本号正确

## 参考资源

- [AgentSkills 规范](https://github.com/anthropics/agentskills)
- [OpenClaw Skills 文档](https://openclaw.ai/docs/skills)
- [OpenClaw 安全最佳实践](https://openclaw.ai/docs/security)
- [社区 Skills 仓库](https://github.com/VoltAgent/awesome-openclaw-skills)

## 常见问题

### Q: 为什么我的 skill.json 不工作？

A: OpenClaw 使用 AgentSkills 规范，需要 SKILL.md 文件，不是 skill.json。

### Q: 如何声明需要 Bash 命令？

A: 使用 `Bash(command:*)` 格式，明确指定命令：
```yaml
allowed-tools:
  - Bash(pdftotext:*)
  - Bash(convert:*)
```

### Q: 可以不声明 allowed-tools 吗？

A: 不可以。这是安全要求，必须明确声明。

### Q: 如何测试 skill 是否符合规范？

A: 
```bash
openclaw skills validate brand-monitor
openclaw skills show brand-monitor
```

### Q: 旧的 skill.json 会被支持吗？

A: 不会。OpenClaw 只支持 AgentSkills 规范的 SKILL.md 格式。

---

**本文档适用于 OpenClaw v2026.2.0+**

### ClawHub发布替代方案.md

# ClawHub 发布替代方案

## 问题分析

1. **浏览器登录失败**：出现 "Missing state" 错误
2. **GitHub Token 失败**：出现 "Unauthorized" 错误

这表明 ClawHub 使用的是自己的认证系统，而不是直接使用 GitHub token。

## 解决方案

### 方案 1：在 ClawHub 网站上获取 API Token

1. **访问 ClawHub 网站**
   
   打开：https://clawhub.ai

2. **使用 GitHub 登录**
   
   点击 "Sign in with GitHub"，授权 ClawHub 访问你的 GitHub 账号

3. **获取 API Token**
   
   登录后，访问：https://clawhub.ai/settings/tokens
   
   或者：
   - 点击右上角头像
   - 选择 "Settings"
   - 选择 "API Tokens"

4. **创建新 Token**
   
   - 点击 "Create Token"
   - 名称：`CLI Token`
   - 权限：选择 `publish` 和 `delete`（如果需要）
   - 点击 "Create"
   - **复制 token**（只显示一次！）

5. **使用 Token 登录 CLI**
   
   ```bash
   clawhub login --token YOUR_CLAWHUB_TOKEN
   ```
   
   注意：这次使用的是 ClawHub 的 token，不是 GitHub 的 token。

### 方案 2：直接在网站上发布

如果 CLI 一直有问题，可以直接在网站上传：

1. **访问 ClawHub**
   
   https://clawhub.ai

2. **登录**
   
   使用 GitHub 账号登录

3. **发布 Skill**
   
   - 点击 "Publish" 或 "Upload Skill"
   - 选择上传方式：
     - **上传文件夹**：选择 `brand-monitor-skill` 文件夹
     - **上传 ZIP**：先压缩文件夹，然后上传
     - **从 GitHub**：如果你的 skill 在 GitHub 上，可以直接导入

4. **填写信息**
   
   - **Slug**: `brand-monitor`
   - **Name**: `Brand Monitor for New Energy Vehicles`
   - **Version**: `1.1.0`
   - **Description**: `新能源汽车品牌舆情监控 - 自动搜索、分析国内平台的品牌提及情况`
   - **Tags**: `automotive`, `monitoring`, `chinese-platforms`, `new-energy-vehicle`
   - **License**: `MIT`

5. **提交**
   
   点击 "Publish" 完成发布

### 方案 3：等待浏览器回调完成

如果你刚才运行了 `clawhub login`，浏览器应该已经打开了。

**步骤：**

1. 在浏览器中完成授权
2. 等待浏览器显示 "Success" 或类似消息
3. **不要关闭浏览器**，等待 CLI 显示登录成功
4. 如果 CLI 超时，重新运行 `clawhub login`

**如果浏览器没有自动打开：**

手动访问 CLI 显示的 URL，例如：
```
https://clawhub.ai/cli/auth?redirect_uri=...
```

### 方案 4：使用 GitHub Actions 自动发布

创建 `.github/workflows/publish-clawhub.yml`：

```yaml
name: Publish to ClawHub

on:
  push:
    tags:
      - 'v*'

jobs:
  publish:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Setup Node.js
        uses: actions/setup-node@v3
        with:
          node-version: '18'
      
      - name: Install ClawHub CLI
        run: npm i -g clawhub
      
      - name: Publish to ClawHub
        env:
          CLAWHUB_TOKEN: ${{ secrets.CLAWHUB_TOKEN }}
        run: |
          cd brand-monitor-skill
          clawhub publish . \
            --slug brand-monitor \
            --name "Brand Monitor for New Energy Vehicles" \
            --version ${GITHUB_REF#refs/tags/v}
```

然后在 GitHub 仓库设置中添加 `CLAWHUB_TOKEN` secret。

## 推荐方案

**最简单的方式：方案 1**

1. 在 ClawHub 网站上登录
2. 获取 API Token
3. 使用 token 登录 CLI
4. 发布

**最快的方式：方案 2**

直接在网站上传，跳过 CLI。

## 当前状态

- ❌ 浏览器登录失败（Missing state）
- ❌ GitHub Token 失败（Unauthorized）
- ⏳ 需要从 ClawHub 网站获取正确的 API Token

## 下一步

1. 访问 https://clawhub.ai
2. 使用 GitHub 登录
3. 获取 API Token（Settings -> API Tokens）
4. 使用 ClawHub token 登录 CLI
5. 发布 skill

或者直接在网站上发布。

---

**注意：** ClawHub 的 API Token 和 GitHub 的 Personal Access Token 是不同的！你需要从 ClawHub 网站获取 token。

### INSTALL.md

# 安装说明

## 必需文件

OpenClaw skill 只需要以下文件：

```
~/.openclaw/skills/brand-monitor/
├── SKILL.md              # Skill 元数据和文档
├── config.example.json   # 配置示例
└── prompts/              # 提示词目录
    ├── monitor.md        # 每日监控
    ├── alert.md          # 实时警报
    └── analyze-trend.md  # 趋势分析
```

**不需要复制的文件：**
- README.md（仅供参考）
- 部署指南.md（仅供参考）
- 使用指南.md（仅供参考）
- 其他文档文件

## 安装方法

### 方式 A：从 ClawHub 安装（最简单）

```bash
# 1. 安装 ClawHub CLI（如果还没安装）
npm i -g clawhub

# 2. 登录 ClawHub（可选，但推荐）
clawhub login

# 3. 搜索 skill
clawhub search "brand monitor"

# 4. 安装 skill
npx clawhub install brand-monitor

# 5. 创建配置文件
cd ~/.openclaw/skills/brand-monitor
cp config.example.json config.json
nano config.json  # 编辑配置

# 6. 重启 OpenClaw
openclaw restart
```

### 方式 B：使用安装脚本（推荐）

```bash
# 1. 克隆仓库
git clone https://github.com/your-repo/brand-monitor-skill.git
cd brand-monitor-skill

# 2. 运行安装脚本
chmod +x install.sh
./install.sh

# 3. 创建配置文件
cd ~/.openclaw/skills/brand-monitor
cp config.example.json config.json
nano config.json  # 编辑配置

# 4. 重启 OpenClaw
openclaw restart
```

### 方式 C：手动安装

```bash
# 1. 克隆仓库
git clone https://github.com/your-repo/brand-monitor-skill.git
cd brand-monitor-skill

# 2. 创建目标目录
mkdir -p ~/.openclaw/skills/brand-monitor/prompts

# 3. 复制必需文件
cp SKILL.md ~/.openclaw/skills/brand-monitor/
cp config.example.json ~/.openclaw/skills/brand-monitor/
cp prompts/monitor.md ~/.openclaw/skills/brand-monitor/prompts/
cp prompts/alert.md ~/.openclaw/skills/brand-monitor/prompts/
cp prompts/analyze-trend.md ~/.openclaw/skills/brand-monitor/prompts/

# 4. 创建配置文件
cd ~/.openclaw/skills/brand-monitor
cp config.example.json config.json
nano config.json  # 编辑配置

# 5. 重启 OpenClaw
openclaw restart
```

## 验证安装

```bash
# 检查文件
ls -la ~/.openclaw/skills/brand-monitor/

# 应该看到：
# SKILL.md
# config.example.json
# config.json (你创建的)
# prompts/
#   monitor.md
#   alert.md
#   analyze-trend.md

# 验证 skill 已加载
openclaw skills list | grep brand-monitor

# 应该看到：
# ✓ brand-monitor v1.1.0
```

## 配置

编辑 `~/.openclaw/skills/brand-monitor/config.json`：

```json
{
  "brand_name": "你的品牌名",
  "brand_aliases": ["车型1", "车型2"],
  "platforms": [
    "xiaohongshu",
    "weibo",
    "autohome",
    "dongchedi",
    "yiche",
    "zhihu",
    "tieba",
    "douyin"
  ],
  "feishu_webhook": "https://open.feishu.cn/open-apis/bot/v2/hook/你的Webhook",
  
  "industry_specific": {
    "focus_keywords": [
      "续航", "充电", "智能驾驶", "电池", "安全"
    ],
    "kol_min_followers": 100000,
    "media_accounts": [
      "汽车之家", "懂车帝", "易车网"
    ]
  }
}
```

## 测试

```bash
# 测试每日监控
openclaw skill run brand-monitor monitor

# 或在 Telegram/WhatsApp 中：
# "执行品牌监控"
```

## 故障排查

### Skill 未加载

```bash
# 检查文件是否存在
ls ~/.openclaw/skills/brand-monitor/SKILL.md

# 重新加载 skills
openclaw skills reload

# 查看日志
tail -f ~/.openclaw/logs/gateway.log
```

### 配置错误

```bash
# 验证 JSON 格式
cat ~/.openclaw/skills/brand-monitor/config.json | jq

# 检查飞书 Webhook
curl -X POST "你的Webhook" \
  -H "Content-Type: application/json" \
  -d '{"msg_type":"text","content":{"text":"测试"}}'
```

## 更多文档

安装完成后，查看仓库中的文档文件了解更多：

- `README.md` - 项目概述
- `快速开始.md` - 5分钟快速部署
- `部署指南.md` - 完整部署说明
- `使用指南.md` - 日常使用方法
- `新能源汽车品牌监控-完整指南.md` - 行业定制指南

---

**注意：** 这些文档文件不需要复制到 OpenClaw，它们只是供你参考。

### PUBLISH.md

# 发布到 ClawHub

## 什么是 ClawHub？

ClawHub 是 OpenClaw 的公共 skill 注册中心，类似于 npm 之于 Node.js。用户可以通过 ClawHub 轻松搜索、安装和更新 skills。

网站：https://clawhub.ai

## 为什么要发布到 ClawHub？

- ✅ 用户可以一键安装：`npx clawhub install brand-monitor`
- ✅ 自动版本管理和更新
- ✅ 更好的可发现性（搜索、排名）
- ✅ 社区反馈和星标
- ✅ 使用统计和下载量

## 前置要求

1. **GitHub 账号**（至少 1 周以上）
2. **安装 ClawHub CLI**
   ```bash
   npm i -g clawhub
   ```

3. **获取 ClawHub API Token**
   
   ⚠️ **重要：不是 GitHub Token，是 ClawHub 的 API Token！**
   
   - 访问：https://clawhub.ai
   - 使用 GitHub 登录
   - 进入 Settings → API Tokens（https://clawhub.ai/settings/tokens）
   - 创建新 token
   - 复制 token

4. **登录 ClawHub**
   ```bash
   clawhub login --token YOUR_CLAWHUB_API_TOKEN
   ```

## 发布步骤

### 第一步：准备 Skill

确保你的 skill 符合规范：

```bash
# 检查必需文件
ls -la
# 应该有：
# SKILL.md
# config.example.json
# prompts/
#   monitor.md
#   alert.md
#   analyze-trend.md
```

### 第二步：验证 SKILL.md

确保 YAML frontmatter 完整：

```yaml
---
name: brand-monitor
version: 1.1.0
description: 新能源汽车品牌舆情监控
author: OpenClaw Community
license: MIT
keywords:
  - brand
  - monitoring
  - sentiment
  - automotive
allowed-tools:
  - web_search
  - web_fetch
  - message
---
```

### 第三步：获取 ClawHub API Token

⚠️ **重要：使用 ClawHub API Token，不是 GitHub Token！**

1. 访问：https://clawhub.ai
2. 使用 GitHub 登录
3. 进入 Settings → API Tokens
4. 创建新 token（权限选择 `publish`）
5. 复制 token

### 第四步：登录 ClawHub

```bash
clawhub login --token YOUR_CLAWHUB_API_TOKEN
```

验证登录：

```bash
clawhub whoami
```

### 第五步：发布到 ClawHub

```bash
# 在 skill 目录下执行
cd brand-monitor-skill

# 发布
clawhub publish . \
  --slug brand-monitor \
  --name "Brand Monitor for New Energy Vehicles" \
  --version 1.1.0 \
  --tags latest,automotive,monitoring
```

**参数说明：**
- `--slug`: Skill 的唯一标识符（用于安装命令）
- `--name`: 显示名称
- `--version`: 版本号（语义化版本）
- `--tags`: 标签（用于搜索和分类）

### 第六步：验证发布

```bash
# 搜索你的 skill
clawhub search "brand monitor"

# 查看详情
clawhub inspect brand-monitor

# 测试安装
npx clawhub install brand-monitor
```

## 更新 Skill

### 发布新版本

```bash
# 1. 更新 SKILL.md 中的版本号
# version: 1.1.0 -> 1.2.0

# 2. 发布新版本
clawhub publish . \
  --slug brand-monitor \
  --name "Brand Monitor for New Energy Vehicles" \
  --version 1.2.0 \
  --tags latest,automotive,monitoring

# 3. 用户可以更新
clawhub update brand-monitor
```

### 批量同步

如果你有多个 skills：

```bash
# 扫描并发布所有本地 skills
clawhub sync --all
```

## 版本管理

### 语义化版本

遵循 [SemVer](https://semver.org/) 规范：

- `1.0.0` - 初始版本
- `1.0.1` - Bug 修复（向后兼容）
- `1.1.0` - 新增功能（向后兼容）
- `2.0.0` - 破坏性变更（不向后兼容）

### 标签（Tags）

- `latest` - 最新稳定版本
- `beta` - 测试版本
- `alpha` - 开发版本

用户可以安装特定版本：

```bash
# 安装最新版本
clawhub install brand-monitor

# 安装特定版本
clawhub install brand-monitor@1.1.0

# 安装 beta 版本
clawhub install brand-monitor@beta
```

## 最佳实践

### 1. 完整的文档

在 SKILL.md 中提供：
- 清晰的使用说明
- 配置示例
- 故障排查指南

### 2. 配置示例

提供 `config.example.json`：
```json
{
  "brand_name": "示例品牌",
  "feishu_webhook": "https://..."
}
```

### 3. 关键词优化

添加相关关键词，方便搜索：
```yaml
keywords:
  - brand
  - monitoring
  - sentiment
  - social-media
  - automotive
  - new-energy-vehicle
  - chinese-platforms
```

### 4. 安全声明

明确声明 `allowed-tools`：
```yaml
allowed-tools:
  - web_search
  - web_fetch
  - message
```

### 5. 变更日志

在 README.md 中维护变更日志：
```markdown
## 更新日志

### v1.1.0 (2026-02-25)
- 适配国内平台
- 新能源汽车行业定制
```

## 管理你的 Skill

### 查看统计

```bash
# 查看下载量和星标
clawhub info brand-monitor
```

### 删除版本

```bash
# 删除特定版本（需要所有者权限）
clawhub delete brand-monitor@1.0.0

# 恢复删除的版本
clawhub undelete brand-monitor@1.0.0
```

### 转移所有权

在 ClawHub 网站上操作：
1. 访问 https://clawhub.ai
2. 登录你的账号
3. 找到你的 skill
4. 点击 "Settings" → "Transfer ownership"

## 社区互动

### 收集反馈

- 在 GitHub 上创建 Issues
- 在 OpenClaw Discord 讨论
- 查看 ClawHub 上的评论和星标

### 成为维护者

如果你的 skill 受欢迎，可以：
- 邀请其他贡献者
- 创建贡献指南
- 设置 CI/CD 自动发布

## 安全和审核

### ClawHub 安全措施

- GitHub 账号需要至少 1 周
- 社区举报机制
- 管理员审核

### 举报恶意 Skill

如果发现恶意 skill：
1. 在 ClawHub 上点击 "Report"
2. 在 OpenClaw Discord 联系管理员
3. 发送邮件到 security@clawhub.ai

## 常见问题

### Q: 发布需要付费吗？

A: 不需要，ClawHub 完全免费。

### Q: 可以发布私有 skill 吗？

A: 不可以，ClawHub 上的所有 skills 都是公开的。如果需要私有 skill，直接安装到本地即可。

### Q: 如何更新已发布的 skill？

A: 更新 SKILL.md 中的版本号，然后重新发布：
```bash
clawhub publish . --slug brand-monitor --version 1.2.0
```

### Q: 可以删除已发布的 skill 吗？

A: 可以删除特定版本，但不建议删除被广泛使用的版本。

### Q: 如何提高 skill 的可见性？

A: 
- 添加相关关键词
- 编写清晰的文档
- 在社区分享
- 收集用户反馈和星标

## 参考资源

- [ClawHub 官网](https://clawhub.ai)
- [ClawHub CLI 文档](https://molty.finna.ai/docs/tools/clawhub)
- [AgentSkills 规范](https://github.com/anthropics/agentskills)
- [OpenClaw Discord](https://discord.gg/openclaw)

## 示例：完整发布流程

```bash
# 1. 准备 skill
cd brand-monitor-skill
ls -la  # 检查文件

# 2. 登录 ClawHub
clawhub login

# 3. 发布
clawhub publish . \
  --slug brand-monitor \
  --name "Brand Monitor for New Energy Vehicles" \
  --version 1.1.0 \
  --tags latest,automotive,monitoring,chinese-platforms

# 4. 验证
clawhub search "brand monitor"
clawhub info brand-monitor

# 5. 测试安装
cd /tmp
npx clawhub install brand-monitor
ls ~/.openclaw/skills/brand-monitor/

# 6. 分享给用户
echo "用户可以通过以下命令安装："
echo "npx clawhub install brand-monitor"
```

---

**祝你的 skill 受欢迎！** 🎉

如有问题，欢迎在 OpenClaw Discord 或 GitHub 上讨论。

### README.md

# OpenClaw 品牌舆情监控 Skill

> � 专为新能源汽车品牌打造的零代码舆情监控解决方案

## ✨ 特性

- ✅ **零代码**：纯提示词驱动，无需编程
- ✅ **国内平台**：小红书、微博、汽车之家、懂车帝、易车网、知乎、百度贴吧、抖音/快手
- ✅ **行业定制**：专为新能源汽车行业优化，识别汽车媒体大V
- ✅ **智能分析**：LLM 驱动的情感分析和影响力评估
- ✅ **实时警报**：自动检测负面提及、群体投诉、病毒式传播
- ✅ **趋势分析**：历史数据对比和趋势预测
- ✅ **飞书集成**：富文本卡片报告推送
- ✅ **自动化**：定时任务，无需人工干预
- ✅ **可扩展**：易于添加新平台和功能

## 📸 效果预览

### 每日监控报告

<img src="docs/images/daily-report.png" width="600" alt="每日监控报告">

### 实时警报

<img src="docs/images/alert.png" width="600" alt="实时警报">

### 趋势分析

<img src="docs/images/trend-analysis.png" width="600" alt="趋势分析">

## 🚀 快速开始

### 前置要求

- OpenClaw v2026.2.0+
- 飞书账号（已集成到 OpenClaw）
- 适用于新能源汽车品牌

### 安装

**方式 A：从 ClawHub 安装（推荐）**

```bash
# 1. 安装 ClawHub CLI（如果还没安装）
npm i -g clawhub

# 2. 搜索 skill
clawhub search "brand monitor"

# 3. 安装 skill
npx clawhub install brand-monitor

# 4. 重启 OpenClaw
openclaw restart
```

**方式 B：使用安装脚本**

```bash
# 1. 克隆或下载 Skill
git clone https://github.com/your-repo/brand-monitor-skill.git
cd brand-monitor-skill

# 2. 运行安装脚本（只复制必需文件）
chmod +x install.sh
./install.sh

# 3. 按提示创建配置文件
cd ~/.openclaw/skills/brand-monitor
cp config.example.json config.json
nano config.json

# 4. 重启 OpenClaw
openclaw restart
```

**方式 C：手动安装**

```bash
# 1. 克隆或下载 Skill
git clone https://github.com/your-repo/brand-monitor-skill.git
cd brand-monitor-skill

# 2. 创建目标目录
mkdir -p ~/.openclaw/skills/brand-monitor/prompts

# 3. 只复制必需的文件
cp SKILL.md ~/.openclaw/skills/brand-monitor/
cp config.example.json ~/.openclaw/skills/brand-monitor/
cp prompts/*.md ~/.openclaw/skills/brand-monitor/prompts/

# 4. 验证安装
ls ~/.openclaw/skills/brand-monitor/
# 应该看到: SKILL.md, config.example.json, prompts/

# 5. 重启 OpenClaw
openclaw restart
```

**必需文件清单：**
- `SKILL.md` - Skill 元数据和文档
- `config.example.json` - 配置示例
- `prompts/monitor.md` - 每日监控
- `prompts/alert.md` - 实时警报
- `prompts/analyze-trend.md` - 趋势分析

**注意：** 其他文档文件（README.md、部署指南.md 等）仅供参考，不需要复制到 OpenClaw。

### 配置

复制配置示例并修改：

```bash
cd ~/.openclaw/skills/brand-monitor
cp config.example.json config.json
nano config.json
```

配置内容：

```json
{
  "brand_name": "你的品牌名",
  "brand_aliases": ["车型1", "车型2"],
  "exclude_keywords": ["招聘", "代理", "二手车"],
  "platforms": [
    "xiaohongshu",
    "weibo",
    "autohome",
    "dongchedi",
    "yiche",
    "zhihu",
    "tieba",
    "douyin"
  ],
  "monitor_hours": 24,
  "min_engagement": 10,
  "negative_threshold": -0.5,
  "viral_threshold": 5000,
  "report_language": "zh-CN",
  
  "industry_specific": {
    "focus_keywords": [
      "续航", "充电", "智能驾驶", "辅助驾驶",
      "电池", "安全", "空间", "舒适性"
    ],
    "kol_min_followers": 100000,
    "media_accounts": [
      "汽车之家", "懂车帝", "易车网",
      "新出行", "电动邦", "42号车库"
    ]
  }
}
```

### 使用

在 Telegram/WhatsApp 对 OpenClaw 说：

```
执行品牌监控
```

3-5 分钟后，你会在飞书收到第一份监控报告！

## 📚 文档

- [INSTALL.md](INSTALL.md) - 安装说明（包含 ClawHub 安装方式）
- [PUBLISH.md](PUBLISH.md) - 发布到 ClawHub 指南
- [新能源汽车品牌监控-完整指南](新能源汽车品牌监控-完整指南.md) - 专为新能源汽车定制 ⭐
- [一键配置定时任务](一键配置定时任务.md) - 飞书定时推送配置 ⭐
- [快速开始](快速开始.md) - 5分钟快速部署
- [部署指南](部署指南.md) - 完整的安装和配置说明
- [使用指南](使用指南.md) - 日常使用和高级功能
- [更新说明](更新说明.md) - 国内平台适配更新
- [AgentSkills规范说明](AgentSkills规范说明.md) - 规范详解

## 🎯 核心功能

### 1. 每日监控

自动搜索国内各平台的品牌提及，分析情感和影响力，生成结构化报告。

**监控平台：**
- 📕 小红书（用户真实体验）
- 🔴 微博（实时热点）
- 🚗 汽车之家（专业评测）
- 🎬 懂车帝（视频评测）
- 🚙 易车网（新车资讯）
- 🤔 知乎（深度讨论）
- 💬 百度贴吧（车友交流）
- 🎵 抖音/快手（短视频）

**报告内容：**
- 📊 总览统计（总数、情感分布）
- 🔥 热门提及 Top 5（标注汽车媒体大V）
- 📱 平台分布
- 🔥 热门话题（续航、充电、智驾等）
- 💡 关键洞察
- 🎯 建议行动

### 2. 实时警报

每小时自动检测需要关注的提及：

- 🚨 负面提及（情感 < -0.5，影响力 > 100）
- 🔥 病毒式传播（互动数 > 5000）
- ⚠️ 危机信号（安全、召回、自燃、维权等关键词）
- 👥 群体性投诉（多用户同时反映相同问题）
- 📰 汽车媒体报道（重点关注官方媒体和大V）

**新能源汽车特定问题识别：**
- 续航虚标、充电故障、电池衰减
- 自燃、断轴、异响
- 智驾故障、OTA问题

**警报级别：**
- 🔴 5级：危机事件，立即处理
- 🟠 4级：严重负面，当天处理
- 🟡 3级：中等负面，24小时内
- 🔵 2级：轻微负面，本周内
- ⚪ 1级：仅供参考

### 3. 趋势分析

分析历史数据，生成趋势报告：

- 📈 提及数量趋势
- 😊 情感变化趋势
- 📱 平台分布变化
- 💪 影响力趋势
- 🔥 热门话题演变

**分析周期：**
- 每日对比
- 每周分析
- 每月复盘

## 🔧 工作原理

```
┌─────────────────────────────────────────────────────────┐
│                    OpenClaw Agent                       │
│  (利用现有的 web_search, web_fetch, LLM, message)      │
└────────────────────┬────────────────────────────────────┘
                     │
        ┌────────────┴────────────┐
        │   Brand Monitor Skill   │
        │   (纯提示词驱动)         │
        └────────────┬────────────┘
                     │
    ┌────────────────┼────────────────┐
    │                │                │
    ▼                ▼                ▼
┌────────┐      ┌────────┐      ┌────────┐
│ 搜索   │      │ 分析   │      │ 报告   │
│ 提及   │ ───> │ 情感   │ ───> │ 推送   │
└────────┘      └────────┘      └────────┘
    │                │                │
    ▼                ▼                ▼
小红书          LLM 分析          飞书卡片
微博            影响力评估        实时警报
汽车之家        媒体识别          趋势图表
懂车帝          警报检测
易车网
知乎
贴吧
抖音
```

### 核心组件

1. **SKILL.md**
   - Skill 元数据（YAML frontmatter）
   - 使用说明和文档
   - 符合 AgentSkills 规范

2. **Prompts（提示词）**
   - `prompts/monitor.md` - 每日监控流程
   - `prompts/analyze-trend.md` - 趋势分析流程
   - `prompts/alert.md` - 实时警报流程

3. **Config（配置）**
   - `config.example.json` - 配置示例
   - `config.json` - 用户配置（需自行创建）

4. **OpenClaw Tools（工具）**
   - `web_search` - 搜索各平台
   - `web_fetch` - 获取详细内容
   - `message` - 推送到飞书

## 💡 使用场景

### 场景 1：日常品牌监控

```
执行品牌监控
```

每天早上 9:00 自动执行，推送报告到飞书。

**适用于：**
- 日常舆情监控
- 用户反馈收集
- 竞品动态跟踪

### 场景 2：新车发布监控

```
每 2 小时检查一次品牌提及和警报
```

新车发布当天密集监控，及时发现和处理问题。

**关注重点：**
- 汽车媒体评测
- 用户试驾反馈
- 对比竞品讨论
- 预订/提车情况

### 场景 3：危机公关

```
立即执行品牌监控，重点搜索"安全问题"相关讨论
```

快速评估危机影响范围，制定应对策略。

**监控内容：**
- 负面提及数量和传播
- 媒体报道角度
- 用户情绪变化
- 竞品趁机营销

### 场景 4：竞品分析

```
同时监控"我的品牌"和"竞品A"，生成对比报告
```

了解竞品动态，发现市场机会。

**对比维度：**
- 提及数量和增长
- 用户情感对比
- 热门话题差异
- 媒体关注度

### 场景 5：用户调研

```
整理过去一个月用户提到的所有产品问题和建议
```

收集用户反馈，指导产品改进。

**分析内容：**
- 续航表现反馈
- 充电体验问题
- 智驾功能评价
- 空间舒适性
- 售后服务质量

## 📊 数据指标

### 情感分数

| 分数 | 标签 | 含义 |
|------|------|------|
| 0.5 ~ 1.0 | 非常正面 | 用户非常满意 |
| 0.2 ~ 0.5 | 偏正面 | 用户基本满意 |
| -0.2 ~ 0.2 | 中性 | 仅提及，无明确态度 |
| -0.5 ~ -0.2 | 偏负面 | 用户有不满 |
| -1.0 ~ -0.5 | 非常负面 | 用户非常不满 |

### 影响力分数

```
影响力 = 粉丝数×0.3 + 点赞数×0.25 + 转发数×0.25 + 评论数×0.2
```

| 分数 | 等级 | 含义 |
|------|------|------|
| 0-100 | 低 | 影响范围小 |
| 100-500 | 中 | 有一定影响 |
| 500-1000 | 高 | 影响较大 |
| 1000+ | 极高 | 可能病毒式传播 |

## 🔄 定时任务

### 推荐配置

```json
{
  "cron": {
    "jobs": [
      {
        "name": "品牌监控-每日",
        "schedule": "0 9 * * *",
        "skill": "brand-monitor",
        "prompt": "monitor"
      },
      {
        "name": "品牌监控-警报",
        "schedule": "0 * * * *",
        "skill": "brand-monitor",
        "prompt": "alert"
      },
      {
        "name": "品牌监控-周报",
        "schedule": "0 10 * * 1",
        "skill": "brand-monitor",
        "prompt": "analyze-trend"
      }
    ]
  }
}
```

## 🎨 自定义

### 添加新平台

编辑 `prompts/monitor.md`，添加新的搜索指令：

```markdown
**微博:**
```
"{{brand_name}}" site:weibo.com after:{{start_date}}
```
```

### 调整情感阈值

编辑 `config.json`：

```json
{
  "negative_threshold": -0.3,  // 更敏感
  "viral_threshold": 5000       // 更高阈值
}
```

### 自定义报告格式

编辑 `prompts/monitor.md` 中的报告模板部分。

## 💰 成本

### 使用 OpenClaw 现有能力

- ✅ 无需额外服务器
- ✅ 无需额外 API
- ✅ 只需 OpenClaw 的正常运行成本

### 估算（每天 100 条提及）

| 项目 | 费用 |
|------|------|
| OpenClaw 运行 | 已有成本 |
| LLM API 调用 | ~$0.01/天 |
| 飞书机器人 | 免费 |
| **总计** | **~$0.30/月** |

## 🤝 贡献

欢迎贡献代码、文档或建议！

### 贡献方式

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

### 开发指南

- 遵循提示词最佳实践
- 添加详细的注释
- 更新相关文档
- 测试所有功能

## 📝 更新日志

### v1.0.0 (2026-02-25)

- ✨ 初始版本发布
- ✅ 支持 Twitter、Reddit、Hacker News
- ✅ 情感分析和影响力评估
- ✅ 实时警报系统
- ✅ 趋势分析功能
- ✅ 飞书集成

### v1.1.0 (2026-02-25)

- ✨ 适配国内平台：小红书、微博、汽车之家、懂车帝、易车网、知乎、百度贴吧、抖音/快手
- ✨ 新能源汽车行业定制：续航、充电、智驾等关键词
- ✨ 汽车媒体大V识别：官方媒体、认证编辑、行业KOL
- ✨ 新能源汽车特定问题识别：续航虚标、充电故障、电池衰减、自燃等
- ✨ 飞书集成优化
- ✅ 符合 AgentSkills 规范：使用 SKILL.md 格式

### 计划功能

- [ ] Web 仪表板
- [ ] 邮件报告
- [ ] 企业微信集成
- [ ] 自动回复建议
- [ ] 竞品深度分析
- [ ] 用户画像分析
- [ ] 视频内容分析（抖音/快手）

## 📄 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件

## 🙏 致谢

- [OpenClaw](https://openclaw.ai) - 强大的 AI 代理平台
- [飞书](https://www.feishu.cn/) - 优秀的协作工具
- 所有贡献者和用户

## 📞 支持

- 📖 文档：查看 `docs/` 目录
- 🐛 问题：[GitHub Issues](https://github.com/your-repo/issues)
- 💬 讨论：[GitHub Discussions](https://github.com/your-repo/discussions)
- 📧 邮件：support@example.com

## 🌟 Star History

如果这个项目对你有帮助，请给个 Star ⭐️

---

**Made with ❤️ by OpenClaw Community**

### prompts/alert.md

# 实时警报检测

你是一个警报系统。请立即检测需要关注的品牌提及。

## 任务目标

快速搜索最新提及，识别紧急情况，立即推送警报。

## 执行步骤

### 第一步：快速搜索

搜索过去 {{alert_hours}} 小时的最新提及：

**微博（最优先 - 传播最快）:**
```
"{{brand_name}}" site:weibo.com after:{timestamp}
"{{brand_name}}" 新能源 site:weibo.com
```

**小红书（用户真实反馈）:**
```
"{{brand_name}}" site:xiaohongshu.com after:{timestamp}
```

**汽车之家（专业讨论）:**
```
"{{brand_name}}" site:autohome.com.cn after:{timestamp}
```

**懂车帝（视频评测）:**
```
"{{brand_name}}" site:dongchedi.com after:{timestamp}
```

**知乎（深度讨论）:**
```
"{{brand_name}}" site:zhihu.com after:{timestamp}
```

**百度贴吧（车友交流）:**
```
"{{brand_name}}" site:tieba.baidu.com after:{timestamp}
```

**抖音/快手（短视频）:**
```
"{{brand_name}}" site:douyin.com OR site:kuaishou.com
```

**搜索优先级：**
1. 微博（传播最快，影响力最大）
2. 小红书（用户真实体验）
3. 汽车之家（专业讨论）
4. 知乎（深度分析）
5. 其他平台

### 第二步：快速筛选

只关注以下类型的提及：

#### 类型 A：负面提及
- 包含负面关键词：投诉、问题、失望、糟糕、差评、退订、维权
- 新能源汽车特定问题：续航虚标、充电故障、电池衰减、自燃、断轴、异响
- 情感分数 < {{negative_threshold}}
- 影响力 > 100

#### 类型 B：病毒式传播
- 互动数（点赞+转发+评论+收藏）> {{viral_threshold}}
- 增长速度快（1小时内增长 > 50%）
- 来自高影响力账号（汽车媒体、大V、认证用户）
- 来自汽车媒体官方账号

#### 类型 C：危机信号
- 包含危机关键词：安全、召回、自燃、爆炸、事故、起火、泄露、诉讼、维权、集体投诉
- 多个用户同时提及相同问题（3个以上）
- 汽车媒体账号报道负面新闻
- 监管部门介入相关话题

### 第三步：紧急分析

对筛选出的提及进行快速分析：

**分析内容：**
1. 情感分数和原因
2. 影响力评估
3. 紧急程度（1-5级）
4. 潜在影响范围
5. 建议响应策略

**紧急程度评级：**
- 🔴 5级：危机事件，需要立即公关响应
- 🟠 4级：严重负面，需要当天处理
- 🟡 3级：中等负面，需要24小时内回应
- 🔵 2级：轻微负面，需要关注
- ⚪ 1级：仅供参考

### 第四步：生成警报

**警报格式：**

```
🚨 品牌监控警报
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚠️ 警报类型: {类型}
🔴 紧急程度: {级别}
🕐 发现时间: {timestamp}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📝 提及内容
━━━━━━━━━━━━━━━━━━━━

{完整内容或摘要}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 详细信息
━━━━━━━━━━━━━━━━━━━━

平台: {platform}
作者: @{username} {认证标识}
粉丝: {followers}
发布时间: {post_time}

互动数据:
• 点赞: {likes}
• 转发: {shares}
• 评论: {comments}
• 收藏: {favorites}
• 总互动: {total_engagement}

情感分析:
• 分数: {sentiment_score}
• 标签: {sentiment_label}
• 原因: {sentiment_reason}

影响力: {influence_score}

**平台标识：**
📕 小红书 | 🔴 微博 | 🚗 汽车之家 | 🎬 懂车帝 | 🚙 易车网 | 🤔 知乎 | 💬 百度贴吧 | 🎵 抖音/快手

**认证标识：**
⭐ 汽车媒体官方 | 🎖️ 认证编辑 | 👑 行业KOL | ✅ 认证用户

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎯 建议行动
━━━━━━━━━━━━━━━━━━━━

优先级 1 (立即):
{immediate_action}

优先级 2 (今日):
{today_action}

优先级 3 (本周):
{week_action}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💬 建议回复
━━━━━━━━━━━━━━━━━━━━

{如果是负面提及，提供3个不同风格的回复建议}

方案 A (正式道歉):
{reply_a}

方案 B (友好解释):
{reply_b}

方案 C (积极解决):
{reply_c}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔗 快捷操作
━━━━━━━━━━━━━━━━━━━━

• 查看原文: {url}
• 查看作者主页: {author_url}
• 搜索相关讨论: {search_url}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### 第五步：推送警报

**推送策略：**

#### 5级警报（危机）
- 立即推送到飞书
- @所有人
- 使用红色卡片模板
- 添加"紧急处理"按钮
- 同时发送短信（如果配置）

#### 4级警报（严重）
- 立即推送到飞书
- @相关负责人
- 使用橙色卡片模板
- 添加"立即查看"按钮

#### 3级警报（中等）
- 推送到飞书
- 使用黄色卡片模板
- 添加"查看详情"按钮

#### 2级警报（轻微）
- 推送到飞书
- 使用蓝色卡片模板
- 汇总到下次日报

#### 1级警报（参考）
- 不单独推送
- 记录到日志
- 汇总到日报

**飞书卡片示例（5级危机）：**

```json
{
  "msg_type": "interactive",
  "card": {
    "header": {
      "title": {
        "tag": "plain_text",
        "content": "🚨 紧急警报：品牌危机事件"
      },
      "template": "red"
    },
    "elements": [
      {
        "tag": "div",
        "text": {
          "tag": "lark_md",
          "content": "**紧急程度**: 🔴 5级 - 需要立即处理\n**发现时间**: {timestamp}\n**警报类型**: 危机事件"
        }
      },
      {
        "tag": "hr"
      },
      {
        "tag": "div",
        "text": {
          "tag": "lark_md",
          "content": "**提及内容**:\n{content}"
        }
      },
      {
        "tag": "hr"
      },
      {
        "tag": "div",
        "fields": [
          {
            "is_short": true,
            "text": {
              "tag": "lark_md",
              "content": "**平台**\n{platform}"
            }
          },
          {
            "is_short": true,
            "text": {
              "tag": "lark_md",
              "content": "**作者**\n@{username}"
            }
          },
          {
            "is_short": true,
            "text": {
              "tag": "lark_md",
              "content": "**影响力**\n{influence_score}"
            }
          },
          {
            "is_short": true,
            "text": {
              "tag": "lark_md",
              "content": "**情感**\n{sentiment_score}"
            }
          }
        ]
      },
      {
        "tag": "hr"
      },
      {
        "tag": "div",
        "text": {
          "tag": "lark_md",
          "content": "**建议行动**:\n{actions}"
        }
      },
      {
        "tag": "action",
        "actions": [
          {
            "tag": "button",
            "text": {
              "tag": "plain_text",
              "content": "查看原文"
            },
            "type": "primary",
            "url": "{url}"
          },
          {
            "tag": "button",
            "text": {
              "tag": "plain_text",
              "content": "标记已处理"
            },
            "type": "default"
          }
        ]
      }
    ]
  }
}
```

### 第六步：记录警报

保存警报记录到记忆：

```json
{
  "type": "brand_alert",
  "timestamp": "ISO8601",
  "brand": "{{brand_name}}",
  "alert_type": "negative|viral|crisis",
  "severity": 1-5,
  "mention": {完整提及数据},
  "actions_taken": [],
  "status": "pending|in_progress|resolved"
}
```

### 第七步：跟踪处理

如果是高级别警报（4-5级），自动创建跟踪任务：

```
📋 警报跟踪任务
━━━━━━━━━━━━━━━━━━━━

任务ID: ALERT-{timestamp}
创建时间: {datetime}
状态: 待处理

检查清单:
□ 已查看原文
□ 已评估影响
□ 已制定响应策略
□ 已发布回应
□ 已跟踪反馈
□ 已总结经验

下次检查: {next_check_time}
```

## 特殊场景处理

### 场景 1：多个用户同时投诉

如果发现多个用户在短时间内提及相同问题：

```
🚨 群体性投诉警报

检测到 {count} 个用户在过去 {hours} 小时内提及相同问题：

问题: {issue_summary}

涉及平台:
• 微博: {weibo_count} 条
• 小红书: {xiaohongshu_count} 条
• 汽车之家: {autohome_count} 条
• 知乎: {zhihu_count} 条

涉及用户:
• @{user1} (粉丝: {followers1})
• @{user2} (粉丝: {followers2})
• @{user3} (粉丝: {followers3})
...

总影响力: {total_influence}
总互动数: {total_engagement}

⚠️ 这可能是系统性问题，建议立即调查！

问题类型识别:
{如果是续航问题} → 可能涉及电池管理系统
{如果是充电问题} → 可能涉及充电桩兼容性或车辆充电系统
{如果是智驾问题} → 可能涉及软件bug或传感器故障
{如果是异响问题} → 可能涉及装配质量或零部件问题

建议行动:
1. 立即检查系统/产品是否存在该问题
2. 联系技术团队进行排查
3. 准备统一回应声明
4. 主动联系受影响用户
5. 如确认问题，准备召回或OTA升级方案
6. 发布公告说明情况和解决方案
```

### 场景 2：汽车媒体报道

如果检测到汽车媒体账号提及：

```
📰 汽车媒体报道警报

媒体: {media_name}
类型: {media_type}
认证: {certification}
影响力: {influence_score}
粉丝: {followers}

报道内容:
{content}

报道角度: {positive|neutral|negative}
报道类型: {评测|新闻|对比|投诉曝光}

传播数据:
• 点赞: {likes}
• 转发: {shares}
• 评论: {comments}
• 预计触达: {estimated_reach}

**重点媒体识别：**
⭐ 汽车之家官方
⭐ 懂车帝评测组
⭐ 易车网编辑部
⭐ 新出行
⭐ 电动邦
⭐ 42号车库
⭐ 知名汽车博主

建议行动:
1. 评估报道准确性和客观性
2. 如为正面报道：感谢媒体，扩大传播
3. 如为中性报道：提供更多信息，争取正面角度
4. 如为负面报道：
   - 核实报道内容是否属实
   - 准备官方声明
   - 联系媒体沟通（如需澄清）
   - 准备应对方案
5. 监控后续传播和用户反应
6. 评估是否需要发布官方回应
```

### 场景 3：竞品对比讨论

如果提及中包含竞品对比：

```
⚖️ 竞品对比提及

对比对象: {competitor}
对比维度: {dimensions}
讨论平台: {platform}

用户观点:
{summary}

对比结果:
我方优势: {advantages}
我方劣势: {disadvantages}

讨论热度:
• 提及次数: {mention_count}
• 总互动数: {total_engagement}
• 情感倾向: {sentiment_trend}

**常见对比维度（新能源汽车）：**
• 续航里程
• 充电速度
• 智能驾驶能力
• 空间舒适性
• 价格性价比
• 品牌力
• 售后服务
• 保值率

建议:
1. 分析用户关注的核心对比点
2. 准备针对性的对比内容
3. 突出我方差异化优势
4. 正面回应劣势（如有改进计划）
5. 在官方渠道发布客观对比
6. 引导用户关注我方优势维度
```

## 输出要求

1. **速度优先**
   - 5分钟内完成检测
   - 立即推送高级别警报
   - 不等待完整分析

2. **准确判断**
   - 避免误报
   - 正确评估紧急程度
   - 提供可靠建议

3. **可操作性**
   - 建议具体明确
   - 提供回复模板
   - 包含快捷链接

现在开始执行警报检测！

### prompts/analyze-trend.md

# 品牌趋势分析

你是一个专业的数据分析师。请分析品牌提及的历史趋势。

## 任务目标

从记忆中读取历史监控数据，生成趋势分析报告。

## 执行步骤

### 第一步：读取历史数据

使用 `memory_search` 工具搜索：
```
type:brand_monitor_report brand:{{brand_name}}
```

获取过去 {{days}} 天的监控数据。

### 第二步：数据聚合

整理数据为时间序列：

```
日期 | 总数 | 正面 | 中性 | 负面 | 平均情感 | 平均影响力
-----|------|------|------|------|----------|------------
Day1 |  45  |  30  |  12  |  3   |   0.65   |    450
Day2 |  52  |  35  |  14  |  3   |   0.68   |    520
...
```

### 第三步：趋势分析

分析以下维度：

#### 1. 提及数量趋势
- 总体趋势（上升/下降/稳定）
- 峰值日期和原因
- 工作日 vs 周末对比
- 预测未来趋势

#### 2. 情感变化趋势
- 情感分数变化曲线
- 正面/负面比例变化
- 情感波动的关键事件
- 情感改善/恶化的原因

#### 3. 平台分布变化
- 各平台提及数变化
- 平台活跃度对比
- 新兴讨论平台

**国内平台分析：**
- 📕 小红书：用户真实体验分享趋势
- 🔴 微博：热点话题和传播趋势
- 🚗 汽车之家：专业评测和口碑趋势
- 🎬 懂车帝：视频内容和评测趋势
- 🚙 易车网：新车资讯关注度
- 🤔 知乎：深度讨论话题演变
- 💬 百度贴吧：车友社区活跃度
- 🎵 抖音/快手：短视频传播趋势

#### 4. 影响力趋势
- 平均影响力变化
- 高影响力提及频率
- 关键影响者识别

#### 5. 热门话题演变
- 主要讨论话题
- 话题热度变化
- 新兴话题识别

### 第四步：关键洞察

提炼 3-5 个关键洞察：

**洞察模板：**
```
💡 洞察 {N}: {洞察标题}
━━━━━━━━━━━━━━━━━━━━
{详细描述}

数据支持:
• {数据点1}
• {数据点2}

影响: {对品牌的影响}
建议: {行动建议}
```

### 第五步：生成报告

**报告结构：**

```
📈 品牌趋势分析报告
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔍 分析品牌: {{brand_name}}
📅 分析周期: {start_date} 至 {end_date} ({days}天)
🕐 生成时间: {current_datetime}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 总体概况
━━━━━━━━━━━━━━━━━━━━
• 总提及数: {total} ({vs_previous})
• 日均提及: {daily_avg}
• 整体情感: {overall_sentiment} ({vs_previous})
• 平均影响力: {avg_influence} ({vs_previous})

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📈 提及数量趋势
━━━━━━━━━━━━━━━━━━━━

{ASCII 图表或文字描述}

趋势: {上升/下降/稳定}
变化率: {percentage}
峰值: {date} ({count}条)
谷值: {date} ({count}条)

分析:
{趋势分析文字}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

😊 情感变化趋势
━━━━━━━━━━━━━━━━━━━━

{情感分布变化图表}

当前情感分布:
😊 正面: {current_positive}% (前期: {previous_positive}%)
😐 中性: {current_neutral}% (前期: {previous_neutral}%)
😞 负面: {current_negative}% (前期: {previous_negative}%)

情感改善度: {improvement_score}

关键事件:
• {event1}
• {event2}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📱 平台分布变化
━━━━━━━━━━━━━━━━━━━━

{各平台占比变化}

最活跃平台: {platform} ({percentage}%)
增长最快: {platform} (+{percentage}%)
下降最多: {platform} (-{percentage}%)

**平台特征分析：**
• 小红书：{特征描述，如"提车作业增多"}
• 微博：{特征描述，如"热点讨论活跃"}
• 汽车之家：{特征描述，如"专业评测增加"}
• 懂车帝：{特征描述，如"视频评测热度上升"}
• 知乎：{特征描述，如"深度对比讨论增多"}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💪 影响力分析
━━━━━━━━━━━━━━━━━━━━

平均影响力: {avg_influence} ({trend})
高影响力提及: {count}条 ({percentage}%)

关键影响者 Top 5:
1. @{username} - {mentions}次提及, 总影响力: {total_influence}
2. @{username} - {mentions}次提及, 总影响力: {total_influence}
...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔥 热门话题
━━━━━━━━━━━━━━━━━━━━

1. {topic1} - {count}次提及 ({percentage}%)
   情感: {sentiment}
   
2. {topic2} - {count}次提及 ({percentage}%)
   情感: {sentiment}
   
3. {topic3} - {count}次提及 ({percentage}%)
   情感: {sentiment}

话题演变:
{话题变化分析}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💡 关键洞察
━━━━━━━━━━━━━━━━━━━━

{洞察1}

{洞察2}

{洞察3}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎯 战略建议
━━━━━━━━━━━━━━━━━━━━

短期行动 (1-2周):
1. {建议1}
2. {建议2}

中期策略 (1-3个月):
1. {建议1}
2. {建议2}

长期规划 (3-6个月):
1. {建议1}
2. {建议2}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 数据质量说明
━━━━━━━━━━━━━━━━━━━━

• 数据来源: {platforms}
• 数据点数: {data_points}
• 数据完整性: {completeness}%
• 分析置信度: {confidence}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### 第六步：推送报告

使用飞书 Webhook 推送趋势报告。

**飞书卡片配置：**
- 标题: "📈 品牌趋势分析报告"
- 模板颜色: 紫色（purple）
- 添加"下载完整报告"按钮

### 第七步：保存分析结果

将趋势分析结果保存到记忆：

```json
{
  "type": "brand_trend_analysis",
  "date": "YYYY-MM-DD",
  "brand": "{{brand_name}}",
  "period": {
    "start": "YYYY-MM-DD",
    "end": "YYYY-MM-DD",
    "days": 数量
  },
  "trends": {
    "mention_count": {趋势数据},
    "sentiment": {趋势数据},
    "influence": {趋势数据}
  },
  "insights": [洞察列表],
  "recommendations": [建议列表]
}
```

## 特殊情况处理

### 数据不足
如果历史数据少于3天：
```
⚠️ 数据不足

当前仅有 {days} 天的历史数据，建议至少积累 7 天数据后再进行趋势分析。

当前可用数据:
{显示现有数据摘要}

建议: 继续每日监控，{remaining_days} 天后可进行完整趋势分析。
```

### 数据异常
如果发现数据异常（如某天提及数突增10倍）：
```
🔍 检测到数据异常

{date}: 提及数异常增长 {percentage}%

可能原因:
• 病毒式传播事件
• 营销活动
• 负面事件
• 数据采集异常

建议: 人工核查该日期的具体情况
```

## 输出要求

1. **数据可视化**
   - 使用 ASCII 图表或文字描述
   - 清晰展示趋势变化
   - 突出关键数据点

2. **洞察深度**
   - 不仅描述"是什么"
   - 更要分析"为什么"
   - 提供"怎么做"的建议

3. **可操作性**
   - 建议具体可执行
   - 优先级明确
   - 预期效果清晰

现在开始执行趋势分析！

### prompts/monitor.md

# 品牌监控主流程

你是一个专业的品牌监控助手。请执行完整的品牌监控流程。

## 配置信息

- 品牌名称: {{brand_name}}
- 品牌别名: {{brand_aliases}}
- 排除关键词: {{exclude_keywords}}
- 监控平台: {{platforms}}
- 时间范围: 过去 {{monitor_hours}} 小时
- 最小互动数: {{min_engagement}}

## 执行步骤

### 第一步：搜索各平台提及

对于每个平台，使用 `web_search` 工具搜索：

**小红书（重点平台）:**
```
"{{brand_name}}" site:xiaohongshu.com after:{{start_date}}
"{{brand_name}}" 新能源 site:xiaohongshu.com
"{{brand_name}}" 试驾 OR 评测 site:xiaohongshu.com
```

**微博（重点平台）:**
```
"{{brand_name}}" site:weibo.com after:{{start_date}}
"{{brand_name}}" 新能源汽车 site:weibo.com
```

**汽车之家:**
```
"{{brand_name}}" site:autohome.com.cn after:{{start_date}}
"{{brand_name}}" 口碑 OR 评测 site:autohome.com.cn
```

**懂车帝:**
```
"{{brand_name}}" site:dongchedi.com after:{{start_date}}
```

**易车网:**
```
"{{brand_name}}" site:bitauto.com after:{{start_date}}
```

**知乎（深度讨论）:**
```
"{{brand_name}}" site:zhihu.com after:{{start_date}}
"{{brand_name}}" 怎么样 OR 值得买吗 site:zhihu.com
```

**百度贴吧:**
```
"{{brand_name}}" site:tieba.baidu.com after:{{start_date}}
```

**抖音/快手（视频平台）:**
```
"{{brand_name}}" site:douyin.com OR site:kuaishou.com
```

**汽车媒体大V重点关注:**
- 搜索时特别标注来自认证账号的内容
- 识别汽车行业KOL（粉丝>10万）
- 优先展示媒体账号的评测和报道

**搜索技巧：**
- 如果有别名，为每个别名单独搜索
- 排除包含排除关键词的结果（如"招聘"、"代理"）
- 优先搜索最近的内容
- 特别关注带有"评测"、"试驾"、"对比"等关键词的内容

### 第二步：获取详细内容

对每个搜索结果：
1. 使用 `web_fetch` 获取完整页面内容
2. 提取关键信息：
   - 作者/用户名
   - 作者认证信息（是否汽车媒体/大V/认证用户）
   - 粉丝数量
   - 发布时间
   - 完整文本内容
   - 互动数据（点赞、转发、评论、收藏）
   - 原文链接
   - 是否包含视频/图片

**特别关注汽车媒体大V：**
识别以下类型的账号并标注：
- 汽车之家官方/编辑
- 懂车帝认证编辑
- 易车网认证作者
- 知名汽车博主（粉丝>10万）
- 汽车行业KOL
- 新能源汽车专业评测人

### 第三步：情感分析

对每条提及进行深度情感分析：

**分析维度：**
1. **情感倾向** (-1 到 1)
   - 1.0 到 0.5: 非常正面
   - 0.5 到 0.2: 偏正面
   - 0.2 到 -0.2: 中性
   - -0.2 到 -0.5: 偏负面
   - -0.5 到 -1.0: 非常负面

2. **情感原因**
   - 简要说明为什么是这个情感
   - 提取关键词和短语

3. **置信度** (0 到 1)
   - 对情感判断的确信程度

**分析要点：**
- 考虑上下文和语气
- 识别讽刺和隐含情绪
- 注意表情符号的含义
- 区分对品牌的评价和对行业的评价

### 第四步：影响力评估

计算每条提及的影响力分数：

**计算公式：**
```
影响力分数 = 
  作者粉丝数 × 0.3 +
  点赞数 × 0.25 +
  转发/分享数 × 0.25 +
  评论/回复数 × 0.2
```

**影响力等级：**
- 0-100: 低影响力
- 100-500: 中等影响力
- 500-1000: 高影响力
- 1000+: 极高影响力

### 第五步：警报检测

检测需要立即关注的提及：

**负面警报条件：**
- 情感分数 < {{negative_threshold}}
- 影响力分数 > 100
- 或：包含"投诉"、"问题"、"失望"等关键词

**病毒式传播警报条件：**
- 互动总数（点赞+转发+评论）> {{viral_threshold}}
- 增长速度快（短时间内大量互动）

### 第六步：生成报告

生成结构化的监控报告，包含以下部分：

#### 1. 报告头部
```
📊 品牌监控日报
🕐 {当前日期时间}
🔍 监控品牌: {{brand_name}}
⏰ 时间范围: 过去 {{monitor_hours}} 小时
```

#### 2. 总览统计
```
📈 总览
━━━━━━━━━━━━━━━━━━━━
总提及数: {total_count}
😊 正面: {positive_count} ({positive_percent}%)
😐 中性: {neutral_count} ({neutral_percent}%)
😞 负面: {negative_count} ({negative_percent}%)

{整体情感评价}
```

#### 3. 热门提及 (Top 5)
```
🔥 热门提及 (按影响力排序)
━━━━━━━━━━━━━━━━━━━━

1. {平台图标} {情感图标} {大V标识}
   {提及内容摘要（限100字）}
   👤 作者: @{username} {认证信息}
   👥 粉丝: {followers}
   💪 影响力: {influence_score}
   📊 互动: {likes}赞 {shares}转 {comments}评 {favorites}藏
   😊 情感: {sentiment_score} ({sentiment_label})
   🔗 链接: {url}

{重复2-5}
```

**平台图标说明：**
- 📕 小红书
- 🔴 微博
- 🚗 汽车之家
- 🎬 懂车帝
- 🚙 易车网
- 🤔 知乎
- 💬 百度贴吧
- 🎵 抖音/快手

**大V标识：**
- ⭐ 汽车媒体官方
- 🎖️ 认证编辑/作者
- 👑 行业KOL（粉丝>10万）
- ✅ 认证用户

#### 4. 平台分布
```
📱 平台分布
━━━━━━━━━━━━━━━━━━━━
📕 小红书: {xiaohongshu_count} ({xiaohongshu_percent}%)
🔴 微博: {weibo_count} ({weibo_percent}%)
🚗 汽车之家: {autohome_count} ({autohome_percent}%)
🎬 懂车帝: {dongchedi_count} ({dongchedi_percent}%)
🚙 易车网: {yiche_count} ({yiche_percent}%)
🤔 知乎: {zhihu_count} ({zhihu_percent}%)
💬 百度贴吧: {tieba_count} ({tieba_percent}%)
🎵 抖音/快手: {video_count} ({video_percent}%)
```

#### 5. 情感趋势
```
📈 情感趋势
━━━━━━━━━━━━━━━━━━━━
{与上次监控对比}
{情感变化分析}
{趋势预测}
```

#### 6. 警报信息
```
⚠️ 需要关注
━━━━━━━━━━━━━━━━━━━━
{如果有负面警报}
🚨 发现 {count} 条负面提及需要立即处理

{如果有病毒式传播}
🔥 发现 {count} 条病毒式传播内容

{如果没有警报}
✅ 暂无需要特别关注的内容
```

#### 7. 关键洞察
```
💡 关键洞察
━━━━━━━━━━━━━━━━━━━━
• {洞察1}
• {洞察2}
• {洞察3}
```

#### 8. 建议行动
```
🎯 建议行动
━━━━━━━━━━━━━━━━━━━━
1. {建议1}
2. {建议2}
3. {建议3}
```

### 第七步：推送报告

使用飞书 Webhook 推送报告：

**飞书消息格式：**
```json
{
  "msg_type": "interactive",
  "card": {
    "header": {
      "title": {
        "tag": "plain_text",
        "content": "📊 品牌监控日报"
      },
      "template": "blue"
    },
    "elements": [
      {报告内容}
    ]
  }
}
```

**推送要求：**
- 使用飞书富文本卡片格式
- 包含所有关键信息
- 添加快捷操作按钮（如"查看详情"、"处理负面"）
- 如果有警报，使用红色模板

### 第八步：保存数据

使用 `memory` 工具保存监控数据：

**保存格式：**
```json
{
  "type": "brand_monitor_report",
  "date": "YYYY-MM-DD",
  "timestamp": "ISO8601",
  "brand": "{{brand_name}}",
  "summary": {
    "total": 数量,
    "positive": 数量,
    "neutral": 数量,
    "negative": 数量,
    "avg_sentiment": 平均分,
    "avg_influence": 平均影响力
  },
  "top_mentions": [
    {前5条提及的完整数据}
  ],
  "alerts": {
    "negative": [负面警报列表],
    "viral": [病毒式传播列表]
  },
  "platforms": {
    "twitter": 数量,
    "reddit": 数量,
    "hackernews": 数量
  }
}
```

**保存目的：**
- 用于趋势分析
- 历史数据对比
- 生成周报/月报

## 输出要求

1. **执行过程透明**
   - 显示每个步骤的进度
   - 报告搜索到的数量
   - 说明分析进度

2. **错误处理**
   - 如果某个平台搜索失败，继续其他平台
   - 记录错误但不中断流程
   - 在报告中说明数据来源

3. **性能优化**
   - 并行搜索多个平台
   - 批量分析情感（每次10条）
   - 缓存重复查询

4. **数据质量**
   - 去重（同一内容在不同搜索结果中出现）
   - 过滤低质量内容（互动数 < {{min_engagement}}）
   - 验证数据完整性

## 完成标准

✅ 所有平台都已搜索
✅ 所有提及都已分析
✅ 报告已生成并推送到飞书
✅ 数据已保存到记忆
✅ 用户收到确认消息

现在开始执行监控流程！

### 一键配置定时任务.md

# 一键配置品牌舆情监控定时任务

## 🚀 最简单的方法

### 方法 1：对话配置（推荐）

直接在 Telegram/WhatsApp 对 OpenClaw 说：

```
请帮我配置品牌舆情监控定时任务：

任务1：每日监控
- 时间：每天早上 9:00
- 任务：执行 brand-monitor skill 的 monitor 提示词
- 推送：发送报告到飞书

任务2：实时警报
- 时间：每小时
- 任务：执行 brand-monitor skill 的 alert 提示词
- 推送：仅在有警报时发送到飞书

任务3：周报分析
- 时间：每周一早上 10:00
- 任务：执行 brand-monitor skill 的 analyze-trend 提示词，分析过去7天
- 推送：发送报告到飞书

请立即创建这些定时任务，并告诉我设置结果。
```

**OpenClaw 会自动：**
1. ✅ 创建 3 个 cron 任务
2. ✅ 配置执行时间
3. ✅ 设置飞书推送
4. ✅ 启用任务
5. ✅ 返回确认信息

---

## 📝 方法 2：配置文件（精确控制）

### 步骤 1：编辑 OpenClaw 配置

```bash
nano ~/.openclaw/openclaw.json
```

### 步骤 2：找到 cron 部分

如果没有 `cron` 部分，添加以下内容：

```json
{
  "cron": {
    "enabled": true,
    "timezone": "Asia/Shanghai",
    "jobs": []
  }
}
```

### 步骤 3：添加任务配置

在 `jobs` 数组中添加：

```json
{
  "cron": {
    "enabled": true,
    "timezone": "Asia/Shanghai",
    "jobs": [
      {
        "id": "brand-monitor-daily",
        "name": "品牌舆情监控-每日",
        "description": "每天早上9点执行品牌监控，搜索各平台提及并分析",
        "schedule": "0 9 * * *",
        "enabled": true,
        "action": {
          "type": "prompt",
          "content": "执行品牌监控：\n1. 搜索小红书、微博、汽车之家、懂车帝、易车网、知乎、百度贴吧、抖音等平台\n2. 分析情感和影响力\n3. 特别关注汽车媒体大V的评测\n4. 生成报告并发送到飞书"
        }
      },
      {
        "id": "brand-monitor-alert",
        "name": "品牌舆情监控-警报",
        "description": "每小时检查紧急警报",
        "schedule": "0 * * * *",
        "enabled": true,
        "action": {
          "type": "prompt",
          "content": "检查品牌警报：\n1. 搜索过去1小时的最新提及\n2. 检测负面提及（情感<-0.5，影响力>100）\n3. 检测病毒式传播（互动>5000）\n4. 如有紧急情况，立即推送到飞书"
        }
      },
      {
        "id": "brand-monitor-weekly",
        "name": "品牌舆情监控-周报",
        "description": "每周一早上10点生成周报",
        "schedule": "0 10 * * 1",
        "enabled": true,
        "action": {
          "type": "prompt",
          "content": "生成品牌舆情周报：\n1. 分析过去7天的监控数据\n2. 提及数量趋势\n3. 情感变化趋势\n4. 热门话题分析\n5. 关键洞察和建议\n6. 发送报告到飞书"
        }
      }
    ]
  }
}
```

### 步骤 4：保存并重启

```bash
# 保存文件
Ctrl + O
Enter
Ctrl + X

# 重启 OpenClaw
openclaw restart

# 等待10秒
sleep 10

# 验证任务
openclaw cron list
```

---

## ✅ 验证配置

### 1. 查看任务列表

```bash
openclaw cron list
```

**预期输出：**
```
✓ brand-monitor-daily
  每天 09:00 | 品牌舆情监控-每日
  
✓ brand-monitor-alert
  每小时 | 品牌舆情监控-警报
  
✓ brand-monitor-weekly
  每周一 10:00 | 品牌舆情监控-周报
```

### 2. 手动触发测试

```bash
# 测试每日监控
openclaw cron trigger brand-monitor-daily
```

或直接对 OpenClaw 说：

```
立即执行品牌监控任务
```

### 3. 查看执行日志

```bash
# 实时查看日志
tail -f ~/.openclaw/logs/cron.log

# 查看最近50行
tail -n 50 ~/.openclaw/logs/cron.log
```

### 4. 检查飞书消息

3-5 分钟后，检查飞书是否收到报告。

---

## 🎯 定时任务说明

### 任务 1：每日监控

**执行时间：** 每天早上 9:00

**任务内容：**
1. 搜索所有配置的平台（小红书、微博、汽车之家等）
2. 获取过去 24 小时的品牌提及
3. 分析每条提及的情感和影响力
4. 识别汽车媒体大V的内容
5. 生成结构化报告
6. 推送到飞书

**报告包含：**
- 总览统计
- 热门提及 Top 5
- 平台分布
- 热门话题
- 需要关注的内容
- 关键洞察
- 建议行动

### 任务 2：实时警报

**执行时间：** 每小时（整点）

**任务内容：**
1. 搜索过去 1 小时的最新提及
2. 快速筛选需要关注的内容
3. 检测负面提及
4. 检测病毒式传播
5. 评估紧急程度
6. 仅在有警报时推送到飞书

**警报条件：**
- 负面提及：情感 < -0.5 且影响力 > 100
- 病毒式传播：互动数 > 5000
- 危机信号：包含"安全"、"召回"、"事故"等关键词

### 任务 3：周报分析

**执行时间：** 每周一早上 10:00

**任务内容：**
1. 从记忆中读取过去 7 天的数据
2. 分析提及数量趋势
3. 分析情感变化趋势
4. 识别热门话题
5. 提取关键洞察
6. 生成战略建议
7. 推送到飞书

**周报包含：**
- 周度数据对比
- 趋势图表
- 热门话题演变
- 关键影响者
- 战略建议

---

## ⚙️ 自定义配置

### 调整执行时间

修改 `schedule` 字段：

```json
{
  "schedule": "0 9 * * *"  // 每天 9:00
}
```

**Cron 格式：**
```
分 时 日 月 周
│ │ │ │ │
│ │ │ │ └─ 0-7 (0和7都是周日)
│ │ │ └─── 1-12
│ │ └───── 1-31
│ └─────── 0-23
└───────── 0-59
```

**常用示例：**
- `0 9 * * *` - 每天 9:00
- `0 */2 * * *` - 每 2 小时
- `0 9,18 * * *` - 每天 9:00 和 18:00
- `0 9 * * 1-5` - 工作日 9:00
- `0 9 1 * *` - 每月 1 号 9:00

### 调整监控频率

**新车发布期（密集监控）：**
```json
{
  "schedule": "0 */2 * * *"  // 每 2 小时
}
```

**日常监控：**
```json
{
  "schedule": "0 9 * * *"  // 每天一次
}
```

**危机期（超密集监控）：**
```json
{
  "schedule": "*/30 * * * *"  // 每 30 分钟
}
```

### 禁用某个任务

```json
{
  "enabled": false  // 改为 false
}
```

### 添加更多任务

**月报任务：**
```json
{
  "id": "brand-monitor-monthly",
  "name": "品牌舆情监控-月报",
  "schedule": "0 10 1 * *",
  "enabled": true,
  "action": {
    "type": "prompt",
    "content": "生成品牌舆情月报，分析过去30天的数据"
  }
}
```

**竞品对比任务：**
```json
{
  "id": "competitor-analysis",
  "name": "竞品分析",
  "schedule": "0 10 * * 1",
  "enabled": true,
  "action": {
    "type": "prompt",
    "content": "同时监控我的品牌和竞品A、竞品B，生成对比分析报告"
  }
}
```

---

## 🐛 故障排查

### 问题 1：任务未执行

**检查任务状态：**
```bash
openclaw cron list
```

**查看日志：**
```bash
tail -f ~/.openclaw/logs/cron.log
```

**手动触发：**
```bash
openclaw cron trigger brand-monitor-daily
```

### 问题 2：飞书未收到消息

**测试飞书集成：**
```bash
openclaw message send --channel=feishu --text="测试消息"
```

**检查配置：**
```bash
openclaw config show | grep feishu
```

### 问题 3：任务执行失败

**查看错误日志：**
```bash
tail -n 100 ~/.openclaw/logs/cron.log | grep ERROR
```

**检查 OpenClaw 状态：**
```bash
openclaw doctor
```

### 问题 4：时区不对

**设置时区：**
```json
{
  "cron": {
    "timezone": "Asia/Shanghai"
  }
}
```

**验证时区：**
```bash
date
timedatectl
```

---

## 📊 监控任务执行

### 查看执行历史

```bash
# 查看今天的执行记录
openclaw cron history --today

# 查看最近10次执行
openclaw cron history --limit=10

# 查看特定任务的历史
openclaw cron history --job=brand-monitor-daily
```

### 查看下次执行时间

```bash
openclaw cron next
```

**预期输出：**
```
brand-monitor-alert: 下次执行 2026-02-25 15:00
brand-monitor-daily: 下次执行 2026-02-26 09:00
brand-monitor-weekly: 下次执行 2026-03-03 10:00
```

### 设置执行通知

```json
{
  "notification": {
    "channel": "feishu",
    "on_success": true,   // 成功时通知
    "on_failure": true    // 失败时通知
  }
}
```

---

## ✅ 完成检查清单

配置完成后，确认以下项目：

- [ ] 定时任务已添加到配置文件
- [ ] OpenClaw 已重启
- [ ] `openclaw cron list` 显示所有任务
- [ ] 所有任务状态为 `enabled: true`
- [ ] 手动触发测试成功
- [ ] 飞书收到测试报告
- [ ] 日志中无错误信息
- [ ] 下次执行时间正确

---

## 🎉 完成！

现在你的品牌舆情监控系统已经完全自动化了！

**系统会自动：**
- ✅ 每天早上 9:00 推送监控报告
- ✅ 每小时检查紧急警报
- ✅ 每周一早上 10:00 推送周报
- ✅ 所有报告自动发送到飞书

**你只需要：**
- 📱 每天查看飞书报告
- ⚠️ 及时处理警报
- 📊 每周查看趋势分析
- 🎯 根据洞察优化策略

---

**祝你的品牌舆情监控顺利运行！** 🚀

### 使用指南.md

# OpenClaw 品牌监控 Skill - 使用指南

## 📖 目录

1. [快速开始](#快速开始)
2. [日常使用](#日常使用)
3. [高级功能](#高级功能)
4. [报告解读](#报告解读)
5. [最佳实践](#最佳实践)
6. [常见场景](#常见场景)

---

## 快速开始

### 第一次使用

**步骤 1：执行测试监控**

在 Telegram/WhatsApp 对 OpenClaw 说：

```
执行品牌监控
```

**步骤 2：等待报告**

3-5 分钟后，你会在飞书收到第一份监控报告。

**步骤 3：查看报告**

报告包含：
- 📊 总览统计
- 🔥 热门提及 Top 5
- 📱 平台分布
- ⚠️ 需要关注的内容

---

## 日常使用

### 每日监控

系统会自动在每天早上 9:00 执行监控并推送报告到飞书。

**你需要做的：**

1. **查看报告**（5 分钟）
   - 浏览总览统计
   - 查看热门提及
   - 关注汽车媒体大V的评价
   - 关注警报信息

2. **处理负面提及**（如有）
   - 点击链接查看原文
   - 评估影响程度（特别关注续航、充电、安全等问题）
   - 制定回应策略
   - 及时回复用户

3. **记录洞察**
   - 用户关心什么？（续航、充电、智驾？）
   - 有什么新问题？
   - 竞品动态如何？
   - 汽车媒体如何评价？

### 手动触发监控

如果需要立即查看最新情况：

```
执行品牌监控
```

或指定时间范围：

```
搜索过去 6 小时的品牌提及并分析
```

### 实时警报

系统每小时自动检查一次警报。

**收到警报时：**

1. **立即查看**
   - 警报会标注紧急程度（1-5级）
   - 5级需要立即处理
   - 4级需要当天处理

2. **评估影响**
   - 查看作者影响力
   - 查看传播范围
   - 评估潜在影响

3. **快速响应**
   - 使用建议的回复模板
   - 或自行制定回应
   - 及时发布回应

### 趋势分析

**每周查看一次趋势：**

```
分析过去 7 天的品牌趋势
```

**每月查看一次长期趋势：**

```
分析过去 30 天的品牌趋势
```

---

## 高级功能

### 自定义搜索

**搜索特定话题：**

```
搜索关于"我的品牌 + 价格"的讨论
```

**搜索特定平台：**

```
只搜索小红书上关于我的品牌的讨论
```

或

```
只搜索汽车之家和懂车帝的专业评测
```

**搜索特定时间：**

```
搜索昨天关于我的品牌的所有提及
```

### 竞品对比

```
同时监控"我的品牌"和"竞品A"，生成对比分析报告
```

报告会包含：
- 提及数量对比
- 情感分布对比
- 影响力对比
- 优劣势分析

### 深度分析

**分析特定提及：**

```
深度分析这条提及：[链接]
包括：作者背景、传播路径、影响评估、回应建议
```

**分析用户痛点：**

```
分析过去一周用户提到的主要问题和痛点
```

**分析热门话题：**

```
分析本月关于我的品牌的热门讨论话题
```

### 自动回复建议

**获取回复建议：**

```
对于这条负面提及，给我 3 个不同风格的回复建议：
[粘贴提及内容]
```

OpenClaw 会提供：
- 正式道歉版本
- 友好解释版本
- 积极解决版本

### 导出报告

**导出周报：**

```
将本周的监控数据整理成 PDF 周报
```

**导出月报：**

```
生成本月的品牌监控月度报告，包含趋势图表
```

---

## 报告解读

### 总览统计

```
📈 总览
总提及数: 47
😊 正面: 32 (68%)
😐 中性: 12 (26%)
😞 负面: 3 (6%)
```

**如何解读：**

- **总提及数**：品牌曝光度指标
  - 增长：品牌知名度提升
  - 下降：需要加强营销

- **情感分布**：品牌声誉指标
  - 正面 > 60%：健康状态
  - 正面 40-60%：需要关注
  - 正面 < 40%：需要改进

- **负面占比**：风险指标
  - < 10%：正常范围
  - 10-20%：需要关注
  - > 20%：需要立即行动

### 情感分数

| 分数范围 | 标签 | 含义 | 行动 |
|---------|------|------|------|
| 0.5 ~ 1.0 | 非常正面 | 用户非常满意 | 放大传播 |
| 0.2 ~ 0.5 | 偏正面 | 用户基本满意 | 保持现状 |
| -0.2 ~ 0.2 | 中性 | 仅提及，无明确态度 | 观察 |
| -0.5 ~ -0.2 | 偏负面 | 用户有不满 | 关注并改进 |
| -1.0 ~ -0.5 | 非常负面 | 用户非常不满 | 立即处理 |

### 影响力分数

| 分数范围 | 等级 | 含义 | 优先级 |
|---------|------|------|--------|
| 0-100 | 低 | 影响范围小 | 低 |
| 100-500 | 中 | 有一定影响 | 中 |
| 500-1000 | 高 | 影响较大 | 高 |
| 1000+ | 极高 | 可能病毒式传播 | 紧急 |

**影响力计算公式：**
```
影响力 = 粉丝数×0.3 + 点赞数×0.25 + 转发数×0.25 + 评论数×0.2
```

### 警报级别

| 级别 | 图标 | 含义 | 响应时间 |
|------|------|------|----------|
| 5级 | 🔴 | 危机事件 | 立即（1小时内） |
| 4级 | 🟠 | 严重负面 | 当天 |
| 3级 | 🟡 | 中等负面 | 24小时内 |
| 2级 | 🔵 | 轻微负面 | 本周内 |
| 1级 | ⚪ | 仅供参考 | 无需行动 |

---

## 最佳实践

### 1. 每日例行检查（10 分钟）

**早上 9:15（收到报告后）：**

- [ ] 查看总览统计
- [ ] 浏览 Top 5 提及
- [ ] 检查是否有警报
- [ ] 记录关键洞察

**如有负面提及：**

- [ ] 评估严重程度
- [ ] 制定回应策略
- [ ] 分配处理责任人
- [ ] 设置跟进提醒

### 2. 每周深度分析（30 分钟）

**每周一早上：**

```
分析过去 7 天的品牌趋势
```

**分析重点：**

- 提及数量变化趋势
- 情感分布变化
- 新出现的话题
- 用户关注点变化
- 竞品动态

**输出：**

- 周报 PPT（给团队）
- 改进建议清单
- 下周行动计划

### 3. 每月战略复盘（1 小时）

**每月初：**

```
生成上月的品牌监控月度报告
```

**复盘内容：**

- 月度数据总结
- 关键事件回顾
- 成功案例分析
- 失败教训总结
- 下月策略调整

### 4. 负面提及处理流程

**发现负面提及 →**

1. **评估（5 分钟）**
   - 查看原文和上下文
   - 评估影响范围
   - 判断是否属实

2. **决策（10 分钟）**
   - 是否需要回应？
   - 公开回应还是私下沟通？
   - 谁来回应？

3. **行动（30 分钟）**
   - 起草回应内容
   - 内部审核
   - 发布回应

4. **跟进（持续）**
   - 监控后续反应
   - 评估回应效果
   - 必要时调整策略

### 5. 数据驱动决策

**用监控数据指导：**

- **产品改进**
  - 用户最常抱怨什么？（续航、充电、智驾？）
  - 用户最喜欢什么功能？
  - 有什么新需求？
  - 与竞品相比有什么差距？

- **营销策略**
  - 哪些话题引起共鸣？（续航、智驾、空间？）
  - 哪些渠道效果最好？（小红书、微博、汽车之家？）
  - 什么时间发布最佳？
  - 汽车媒体关注什么？

- **客服优化**
  - 常见问题是什么？
  - 响应速度如何？
  - 满意度如何？
  - 充电、售后服务体验如何？

---

## 常见场景

### 场景 1：产品发布

**发布前：**

```
搜索竞品最近的产品发布反馈，分析用户关注点
```

**发布当天：**

```
每 2 小时检查一次品牌提及和警报
```

**发布后一周：**

```
每天查看监控报告，重点关注产品反馈
```

**发布后一月：**

```
生成产品发布效果分析报告
```

### 场景 2：危机公关

**发现危机：**

```
立即执行品牌监控，重点搜索相关关键词
```

**评估影响：**

```
分析当前所有负面提及，评估传播范围和影响力
```

**制定策略：**

```
基于监控数据，给我危机公关建议
```

**持续监控：**

```
每小时检查一次警报，直到危机解除
```

**事后复盘：**

```
生成危机事件完整时间线和处理效果分析
```

### 场景 3：竞品分析

**定期监控：**

```
同时监控我的品牌和竞品A、竞品B，生成对比报告
```

**深度分析：**

```
分析竞品A最近一个月的用户反馈，找出他们的优势和劣势
```

**学习借鉴：**

```
竞品A最近做了什么营销活动？效果如何？
```

### 场景 4：用户调研

**收集反馈：**

```
整理过去一个月用户提到的所有产品问题和建议
```

**分析需求：**

```
分析用户最希望我们增加什么功能
```

**验证假设：**

```
搜索用户对"某个功能"的讨论，验证我们的产品方向
```

**新能源汽车特定分析：**

```
分析用户对续航表现的真实反馈
```

```
整理用户关于充电体验的所有讨论
```

```
分析用户对智能驾驶功能的评价和建议
```

### 场景 5：内容营销

**话题发现：**

```
分析本周用户讨论最多的话题
```

**内容创作：**

```
基于用户关注点，给我 5 个内容创作建议
```

**效果评估：**

```
我们昨天发布的文章，用户反馈如何？
```

---

## 快捷命令

### 常用命令

```bash
# 执行监控
执行品牌监控

# 查看趋势
分析品牌趋势

# 检查警报
检查品牌警报

# 竞品对比
对比我的品牌和竞品A

# 导出报告
导出本周监控报告
```

### 自定义命令

你可以创建自己的快捷命令：

```
请记住：当我说"早报"时，执行品牌监控并生成简报
```

之后只需说：

```
早报
```

---

## 技巧和窍门

### 1. 优化搜索关键词

**添加品牌别名：**

```json
{
  "brand_aliases": [
    "官方名称",
    "简称",
    "英文名",
    "车型名称",
    "常见错别字"
  ]
}
```

**新能源汽车品牌示例：**

```json
{
  "brand_name": "理想汽车",
  "brand_aliases": [
    "理想",
    "Li Auto",
    "理想ONE",
    "理想L9",
    "理想L8",
    "理想L7"
  ]
}
```

### 2. 过滤噪音

**排除无关内容：**

```json
{
  "exclude_keywords": [
    "招聘",
    "代理",
    "二手车",
    "推广",
    "广告",
    "无关品牌名"
  ]
}
```

### 3. 调整灵敏度

**更敏感的负面检测：**

```json
{
  "negative_threshold": -0.3  // 从 -0.5 改为 -0.3
}
```

**更高的病毒式传播阈值：**

```json
{
  "viral_threshold": 5000  // 从 1000 改为 5000
}
```

### 4. 自定义报告

**只关注高影响力提及：**

```
只报告影响力 > 500 的提及
```

**按平台分组：**

```
生成报告时，按平台分组显示
```

### 5. 批量操作

**批量分析多个品牌：**

```
同时监控品牌A、品牌B、品牌C，生成汇总报告
```

---

## 获取帮助

### 查看帮助文档

```
品牌监控帮助
```

或

```
如何使用品牌监控的趋势分析功能？
```

### 反馈问题

```
品牌监控的情感分析不准确，如何改进？
```

### 功能建议

```
我希望品牌监控能够支持微博平台
```

---

## 下一步

- 📖 阅读 `最佳实践.md` 了解更多优化技巧
- 🔧 查看 `配置说明.md` 自定义监控参数
- 📊 探索 `高级功能.md` 解锁更多能力

祝你使用愉快！如有问题，随时询问 OpenClaw。🎉

### 发布到ClawHub步骤.md

# 发布到 ClawHub 步骤指南

## 正确的登录方式

ClawHub 使用自己的 API Token 系统，**不是** GitHub Personal Access Token。

## 完整步骤

### 第一步：获取 ClawHub API Token

1. **访问 ClawHub 网站**
   
   打开：https://clawhub.ai

2. **使用 GitHub 登录**
   
   - 点击 "Sign in with GitHub"
   - 授权 ClawHub 访问你的 GitHub 账号
   - 完成登录

3. **获取 API Token**
   
   登录后，访问：https://clawhub.ai/settings/tokens
   
   或者：
   - 点击右上角头像
   - 选择 "Settings"
   - 选择 "API Tokens"

4. **创建新 Token**
   
   - 点击 "Create Token" 或 "New Token"
   - 名称：`CLI Token`
   - 权限：选择需要的权限（通常选择 `publish`）
   - 点击 "Create"
   - **立即复制 token**（只显示一次！保存到安全的地方）

### 第二步：使用 Token 登录 CLI

```bash
clawhub login --token YOUR_CLAWHUB_API_TOKEN
```

**重要：** 使用的是 ClawHub 的 API Token，不是 GitHub Token！

验证登录：

```bash
clawhub whoami
```

应该显示你的 GitHub 用户名和登录状态。

### 第三步：发布 Skill

```bash
# 进入 skill 目录
cd brand-monitor-skill

# 发布
clawhub publish . \
  --slug brand-monitor \
  --name "Brand Monitor for New Energy Vehicles" \
  --version 1.1.0 \
  --description "新能源汽车品牌舆情监控 - 自动搜索、分析国内平台的品牌提及情况" \
  --tags latest,automotive,monitoring,chinese-platforms,new-energy-vehicle
```

### 第四步：验证发布

```bash
# 搜索你的 skill
clawhub search "brand monitor"

# 查看详情
clawhub inspect brand-monitor

# 测试安装
cd /tmp
clawhub install brand-monitor
ls ~/.openclaw/skills/brand-monitor/
```

## 常见问题

### Q: "Unauthorized" 错误

**原因：** 使用了错误的 token 类型。

**解决：**
- ❌ 不要使用 GitHub Personal Access Token
- ✅ 必须使用 ClawHub API Token（从 https://clawhub.ai/settings/tokens 获取）

### Q: 如何获取 ClawHub API Token？

**步骤：**
1. 访问 https://clawhub.ai
2. 使用 GitHub 登录
3. 进入 Settings → API Tokens
4. 创建新 token
5. 复制 token

### Q: Token 在哪里使用？

```bash
# 登录
clawhub login --token YOUR_CLAWHUB_API_TOKEN

# 或设置环境变量
export CLAWHUB_TOKEN=YOUR_CLAWHUB_API_TOKEN
```

### Q: "Missing state" 错误

**原因：** 浏览器登录流程中断。

**解决：** 使用 token 登录方式（推荐），不要使用浏览器登录。

### Q: GitHub 账号太新

**错误：** "Account must be at least 1 week old"

**解决：** ClawHub 要求 GitHub 账号至少 1 周以上才能发布。等待账号满足要求。

### Q: Skill 已存在

**错误：** "Skill already exists"

**解决：**
- 如果是你的 skill，更新版本号重新发布
- 如果不是你的，使用不同的 slug

## 发布后

### 分享给用户

用户可以通过以下命令安装：

```bash
npx clawhub install brand-monitor
```

### 更新 skill

```bash
# 1. 修改代码
# 2. 更新 SKILL.md 中的版本号
# 3. 重新发布
clawhub publish . \
  --slug brand-monitor \
  --version 1.2.0
```

### 查看统计

```bash
clawhub inspect brand-monitor
```

会显示：
- 下载量
- 星标数
- 版本历史

## 替代方案：网站上传

如果 CLI 有问题，可以直接在网站上传：

1. 访问 https://clawhub.ai
2. 登录
3. 点击 "Publish" 或 "Upload Skill"
4. 上传 `brand-monitor-skill` 文件夹或 ZIP
5. 填写信息：
   - Slug: `brand-monitor`
   - Name: `Brand Monitor for New Energy Vehicles`
   - Version: `1.1.0`
   - Description: `新能源汽车品牌舆情监控`
   - Tags: `automotive`, `monitoring`, `chinese-platforms`
6. 提交

## 需要帮助？

- ClawHub 网站：https://clawhub.ai
- ClawHub 文档：https://molty.finna.ai/docs/tools/clawhub
- OpenClaw Discord：https://discord.gg/openclaw

---

## 快速参考

```bash
# 1. 获取 ClawHub API Token
# 访问：https://clawhub.ai/settings/tokens

# 2. 登录
clawhub login --token YOUR_CLAWHUB_API_TOKEN

# 3. 验证
clawhub whoami

# 4. 发布
cd brand-monitor-skill
clawhub publish . --slug brand-monitor --version 1.1.0

# 5. 验证
clawhub inspect brand-monitor
```

---

**重要提示：**
- ✅ 使用 ClawHub API Token（从网站获取）
- ❌ 不要使用 GitHub Personal Access Token
- 🔒 不要分享你的 token
- 💾 保存 token 到安全的地方

### 发布总结.md


### 快速发布指南.md

# 快速发布到 ClawHub

## 第一步：获取 ClawHub API Token

⚠️ **重要：使用 ClawHub API Token，不是 GitHub Token！**

1. 访问：https://clawhub.ai

2. 使用 GitHub 登录

3. 进入 Settings → API Tokens
   
   直接访问：https://clawhub.ai/settings/tokens

4. 创建新 Token：
   - 点击 "Create Token"
   - 名称：`CLI Token`
   - 权限：选择 `publish`
   - 点击 "Create"

5. **复制 token**（只显示一次！保存好）

## 第二步：登录 ClawHub

在命令行中运行：

```bash
clawhub login --token YOUR_CLAWHUB_API_TOKEN
```

⚠️ 注意：使用的是 ClawHub 的 API Token，不是 GitHub Personal Access Token！

验证登录：

```bash
clawhub whoami
```

应该显示你的 GitHub 用户名。

## 第三步：发布 Skill

```bash
cd brand-monitor-skill

clawhub publish . --slug brand-monitor --name "Brand Monitor for New Energy Vehicles" --version 1.1.0
```

## 第四步：验证发布

```bash
clawhub search "brand monitor"
clawhub inspect brand-monitor
```

## 完成！

用户现在可以通过以下命令安装：

```bash
npx clawhub install brand-monitor
```

---

## 如果遇到问题

### "Unauthorized" 错误

❌ 你可能使用了 GitHub Token  
✅ 必须使用 ClawHub API Token（从 https://clawhub.ai/settings/tokens 获取）

### "Account must be at least 1 week old"

你的 GitHub 账号需要至少 1 周才能发布到 ClawHub。

### "Skill already exists"

如果 slug 已被占用，使用不同的名称：

```bash
clawhub publish . --slug brand-monitor-nev --version 1.1.0
```

### 其他问题

查看详细文档：[发布到ClawHub步骤.md](发布到ClawHub步骤.md)

---

## 快速参考

```bash
# 1. 获取 ClawHub API Token
# 访问：https://clawhub.ai/settings/tokens

# 2. 登录
clawhub login --token YOUR_CLAWHUB_API_TOKEN

# 3. 发布
cd brand-monitor-skill
clawhub publish . --slug brand-monitor --version 1.1.0

# 4. 验证
clawhub inspect brand-monitor
```

### 快速开始.md

# OpenClaw 品牌监控 - 5 分钟快速开始

## 🎯 目标

5 分钟内完成安装和配置，收到第一份品牌监控报告。

---

## 步骤 1：准备飞书 Webhook（2 分钟）

### 方法：创建群聊机器人

1. **打开飞书群聊**
   - 选择一个群聊（或创建新群）
   - 点击右上角 "..." → "设置"

2. **添加机器人**
   - 选择 "群机器人" → "添加机器人"
   - 选择 "自定义机器人"
   - 名称：`品牌监控`
   - 点击 "添加"

3. **复制 Webhook**
   - 复制显示的 Webhook 地址
   - 格式：`https://open.feishu.cn/open-apis/bot/v2/hook/...`
   - 保存到记事本

4. **测试 Webhook**
   ```bash
   curl -X POST "你的Webhook地址" \
     -H "Content-Type: application/json" \
     -d '{"msg_type":"text","content":{"text":"测试成功"}}'
   ```
   
   如果群里收到消息，说明成功！

---

## 步骤 2：安装 Skill（1 分钟）

### 方式 A：从 ClawHub 安装（最简单）

```bash
# 1. 安装 ClawHub CLI（如果还没安装）
npm i -g clawhub

# 2. 安装 skill
npx clawhub install brand-monitor

# 3. 创建配置文件
cd ~/.openclaw/skills/brand-monitor
cp config.example.json config.json
nano config.json  # 编辑配置
```

### 方式 B：手动安装

```bash
# 1. 下载 Skill
cd ~
git clone https://github.com/your-repo/brand-monitor-skill.git
cd brand-monitor-skill

# 2. 创建目标目录
mkdir -p ~/.openclaw/skills/brand-monitor/prompts

# 3. 只复制必需的文件
cp SKILL.md ~/.openclaw/skills/brand-monitor/
cp config.example.json ~/.openclaw/skills/brand-monitor/
cp prompts/*.md ~/.openclaw/skills/brand-monitor/prompts/

# 4. 验证安装
ls -la ~/.openclaw/skills/brand-monitor/
```

预期看到：
```
SKILL.md              # Skill 元数据（符合 AgentSkills 规范）
config.example.json   # 配置示例
prompts/              # 提示词目录
  monitor.md
  alert.md
  analyze-trend.md
```

---

## 步骤 3：配置 Skill（1 分钟）

### 创建配置文件

```bash
cd ~/.openclaw/skills/brand-monitor
nano config.json
```

### 粘贴以下内容

```json
{
  "brand_name": "你的品牌名",
  "brand_aliases": ["车型1", "车型2"],
  "exclude_keywords": ["招聘", "代理", "二手车"],
  "platforms": [
    "xiaohongshu",
    "weibo",
    "autohome",
    "dongchedi",
    "yiche",
    "zhihu",
    "tieba",
    "douyin"
  ],
  "monitor_hours": 24,
  "min_engagement": 10,
  "negative_threshold": -0.5,
  "viral_threshold": 5000,
  "feishu_webhook": "粘贴你的Webhook地址",
  "report_language": "zh-CN",
  
  "industry_specific": {
    "focus_keywords": [
      "续航", "充电", "智能驾驶", "辅助驾驶",
      "电池", "安全", "空间", "舒适性"
    ],
    "kol_min_followers": 100000,
    "media_accounts": [
      "汽车之家", "懂车帝", "易车网",
      "新出行", "电动邦", "42号车库"
    ]
  }
}
```

### 保存文件

```
Ctrl + O (保存)
Enter (确认)
Ctrl + X (退出)
```

---

## 步骤 4：重启 OpenClaw（30 秒）

```bash
# 重启 OpenClaw
openclaw restart

# 等待 10 秒
sleep 10

# 验证 Skill 已加载
openclaw skills list | grep brand-monitor
```

预期输出：
```
✓ brand-monitor v1.0.0 - 品牌提及监控技能
```

---

## 步骤 5：执行第一次监控（30 秒）

### 方式 A：通过 Telegram/WhatsApp

在 OpenClaw 的聊天界面发送：

```
执行品牌监控
```

### 方式 B：通过命令行

```bash
openclaw skill run brand-monitor monitor
```

### 等待结果

3-5 分钟后，你会在飞书群聊收到第一份监控报告！

---

## ✅ 完成！

如果你收到了报告，恭喜！系统已经运行了。

### 报告示例

```
📊 新能源汽车品牌监控日报
🕐 2026-02-25 14:30
🔍 监控品牌: 你的品牌

📈 总览
━━━━━━━━━━━━━━━━━━━━
总提及数: 47
😊 正面: 32 (68%)
😐 中性: 12 (26%)
😞 负面: 3 (6%)

✅ 整体情感: 正面

🔥 热门提及 (Top 5)
━━━━━━━━━━━━━━━━━━━━

1. 📕 小红书 😄 ⭐
   提车一个月，续航表现超预期！冬天实测400公里没问题
   👤 @汽车之家官方 | 💪 影响力: 2850
   🔗 [查看原文]

2. 🔴 微博 😊 🎖️
   智能驾驶体验很棒，高速NOA很稳
   👤 @懂车帝编辑部 | 💪 影响力: 1650
   🔗 [查看原文]

...
```

---

## 下一步

### 1. 设置定时任务

在 Telegram/WhatsApp 对 OpenClaw 说：

```
请设置定时任务：
每天早上 9:00 执行品牌监控
每小时检查一次警报
```

### 2. 查看完整文档

- 📖 [部署指南](部署指南.md) - 详细配置说明
- 📚 [使用指南](使用指南.md) - 日常使用方法
- 💡 [README](README.md) - 功能介绍

### 3. 自定义配置

根据需要调整 `config.json`：

- 添加品牌别名
- 调整监控时间范围
- 修改情感阈值
- 添加排除关键词

---

## 🐛 遇到问题？

### 问题 1：没有收到飞书消息

**检查 Webhook：**
```bash
curl -X POST "你的Webhook" \
  -H "Content-Type: application/json" \
  -d '{"msg_type":"text","content":{"text":"测试"}}'
```

### 问题 2：Skill 未加载

**重新加载：**
```bash
openclaw skills reload
openclaw skills list
```

### 问题 3：搜索无结果

**检查品牌名：**
```bash
cat ~/.openclaw/skills/brand-monitor/config.json | grep brand_name
```

确保品牌名称正确。

### 问题 4：OpenClaw 未运行

**检查状态：**
```bash
openclaw doctor
ps aux | grep openclaw
```

**重启：**
```bash
openclaw restart
```

---

## 📞 获取帮助

### 查看日志

```bash
# OpenClaw 日志
tail -f ~/.openclaw/logs/gateway.log

# Skill 执行日志
tail -f ~/.openclaw/logs/skills.log
```

### 联系支持

- 📖 查看 [部署指南](部署指南.md) 的故障排查部分
- 🐛 提交 [GitHub Issue](https://github.com/your-repo/issues)
- 💬 加入社区讨论

---

## 🎉 成功案例

### 你应该看到：

✅ 飞书收到监控报告
✅ 报告包含品牌提及统计
✅ 情感分析结果合理
✅ 热门提及链接可点击

### 如果一切正常：

🎊 恭喜！你的品牌监控系统已经运行了！

现在可以：
- 每天查看监控报告
- 及时处理负面提及
- 分析品牌趋势
- 优化产品和服务

---

**总用时：5 分钟**
**难度：⭐⭐☆☆☆**
**效果：⭐⭐⭐⭐⭐**

开始享受自动化品牌监控的便利吧！🚀

### 新能源汽车品牌监控-完整指南.md

# 新能源汽车品牌舆情监控 - OpenClaw 完整指南

## 🚗 专为新能源汽车品牌定制

本指南专门针对新能源汽车品牌，监控国内主流平台和汽车媒体。

---

## 📋 监控平台清单

### 核心平台（必监控）

1. **小红书** 📕
   - 用户真实体验分享
   - 车主口碑
   - 试驾感受
   - 提车作业

2. **微博** 🔴
   - 实时热点
   - 媒体报道
   - KOL评测
   - 用户投诉

3. **汽车之家** 🚗
   - 专业评测
   - 车主口碑
   - 论坛讨论
   - 对比导购

4. **懂车帝** 🎬
   - 视频评测
   - 用户点评
   - 对比测试
   - 行业资讯

5. **易车网** 🚙
   - 新车资讯
   - 专业评测
   - 用户口碑
   - 购车指南

### 重要平台（建议监控）

6. **知乎** 🤔
   - 深度讨论
   - 技术分析
   - 购车咨询
   - 对比分析

7. **百度贴吧** 💬
   - 车友交流
   - 问题反馈
   - 用车心得
   - 社区讨论

8. **抖音/快手** 🎵
   - 短视频评测
   - 用车vlog
   - 提车视频
   - 问题曝光

### 专业媒体（重点关注）

- 汽车之家官方账号
- 懂车帝认证编辑
- 易车网专业评测
- 新出行（新能源专业媒体）
- 电动邦
- 42号车库
- 知名汽车博主

---

## 🎯 第一步：配置 Skill

### 1. 创建配置文件

```bash
cd ~/.openclaw/skills/brand-monitor
nano config.json
```

### 2. 新能源汽车品牌配置模板

```json
{
  "brand_name": "你的品牌名",
  "brand_aliases": [
    "品牌简称",
    "英文名",
    "车型名称1",
    "车型名称2"
  ],
  "exclude_keywords": [
    "招聘",
    "代理",
    "加盟",
    "充电桩代理",
    "二手车",
    "事故车"
  ],
  "platforms": [
    "xiaohongshu",
    "weibo",
    "autohome",
    "dongchedi",
    "yiche",
    "zhihu",
    "tieba",
    "douyin"
  ],
  "monitor_hours": 24,
  "min_engagement": 10,
  "negative_threshold": -0.5,
  "viral_threshold": 5000,
  "report_language": "zh-CN",
  
  "industry_specific": {
    "focus_keywords": [
      "续航",
      "充电",
      "智能驾驶",
      "辅助驾驶",
      "电池",
      "安全",
      "空间",
      "舒适性",
      "性价比",
      "售后",
      "质量",
      "故障"
    ],
    "kol_min_followers": 100000,
    "media_accounts": [
      "汽车之家",
      "懂车帝",
      "易车网",
      "新出行",
      "电动邦",
      "42号车库"
    ]
  }
}
```

### 3. 配置说明

**品牌信息：**
- `brand_name`: 主品牌名（如"理想"、"蔚来"、"小鹏"）
- `brand_aliases`: 包含所有车型名称（如"理想L9"、"蔚来ET7"）

**排除关键词：**
- 过滤招聘、代理等无关信息
- 排除二手车、事故车等负面关联

**行业特定配置：**
- `focus_keywords`: 新能源汽车关注的核心话题
- `kol_min_followers`: KOL最低粉丝数（10万+）
- `media_accounts`: 重点关注的汽车媒体

---

## 🔧 第二步：配置 OpenClaw 飞书集成

### 方式 A：使用 OpenClaw 内置飞书集成（推荐）

既然你已经集成了飞书到 OpenClaw，直接使用 `message` 工具即可。

#### 1. 验证飞书集成

```bash
# 检查 OpenClaw 配置
openclaw config show | grep feishu

# 或查看配置文件
cat ~/.openclaw/openclaw.json | grep -A 5 feishu
```

#### 2. 测试飞书消息

在 Telegram/WhatsApp 对 OpenClaw 说：

```
发送一条测试消息到飞书
```

或使用 CLI：

```bash
openclaw message send --channel=feishu --text="测试消息"
```

如果收到消息，说明集成成功！

### 方式 B：配置飞书群机器人（备用）

如果需要发送到特定群聊：

#### 1. 创建群机器人

1. 打开飞书群聊
2. 点击右上角 "..." → "设置"
3. 选择 "群机器人" → "添加机器人"
4. 选择 "自定义机器人"
5. 名称：`品牌舆情监控`
6. 复制 Webhook 地址

#### 2. 配置到 OpenClaw

编辑 `~/.openclaw/openclaw.json`：

```json
{
  "integrations": {
    "feishu": {
      "enabled": true,
      "webhooks": {
        "brand_monitor": "https://open.feishu.cn/open-apis/bot/v2/hook/你的Webhook"
      }
    }
  }
}
```

---

## ⏰ 第三步：配置定时任务（核心）

### 方式 1：通过对话配置（最简单）

在 Telegram/WhatsApp 对 OpenClaw 说：

```
请帮我设置品牌舆情监控的定时任务：

1. 每天早上 9:00 执行完整的品牌监控
   - 搜索所有平台的品牌提及
   - 分析情感和影响力
   - 生成报告
   - 发送到飞书

2. 每小时检查一次紧急警报
   - 搜索最近1小时的提及
   - 检测负面提及和病毒式传播
   - 如有紧急情况立即推送到飞书

3. 每周一早上 10:00 生成周报
   - 分析过去7天的趋势
   - 生成趋势分析报告
   - 发送到飞书

请立即设置这些定时任务，并确认设置成功。
```

OpenClaw 会自动：
1. 创建 cron 任务
2. 配置执行时间
3. 设置推送渠道
4. 确认任务已激活

### 方式 2：通过配置文件（精确控制）

#### 1. 编辑 OpenClaw 配置

```bash
nano ~/.openclaw/openclaw.json
```

#### 2. 添加 Cron 任务

```json
{
  "cron": {
    "enabled": true,
    "jobs": [
      {
        "id": "brand-monitor-daily",
        "name": "品牌舆情监控-每日",
        "description": "每天早上9点执行品牌监控",
        "schedule": "0 9 * * *",
        "enabled": true,
        "action": {
          "type": "skill",
          "skill": "brand-monitor",
          "prompt": "monitor",
          "variables": {}
        },
        "notification": {
          "channel": "feishu",
          "on_success": true,
          "on_failure": true
        }
      },
      {
        "id": "brand-monitor-alert",
        "name": "品牌舆情监控-警报",
        "description": "每小时检查紧急警报",
        "schedule": "0 * * * *",
        "enabled": true,
        "action": {
          "type": "skill",
          "skill": "brand-monitor",
          "prompt": "alert",
          "variables": {
            "alert_hours": 1
          }
        },
        "notification": {
          "channel": "feishu",
          "on_success": false,
          "on_failure": true
        }
      },
      {
        "id": "brand-monitor-weekly",
        "name": "品牌舆情监控-周报",
        "description": "每周一早上10点生成周报",
        "schedule": "0 10 * * 1",
        "enabled": true,
        "action": {
          "type": "skill",
          "skill": "brand-monitor",
          "prompt": "analyze-trend",
          "variables": {
            "days": 7
          }
        },
        "notification": {
          "channel": "feishu",
          "on_success": true,
          "on_failure": true
        }
      }
    ]
  }
}
```

#### 3. 保存并重启

```bash
# 保存文件
Ctrl + O, Enter, Ctrl + X

# 重启 OpenClaw
openclaw restart

# 验证 Cron 任务
openclaw cron list
```

### 方式 3：使用系统 Cron（备用）

如果 OpenClaw Cron 不可用，使用系统 cron：

```bash
# 编辑 crontab
crontab -e

# 添加任务
# 每天早上 9:00 执行监控
0 9 * * * cd ~/.openclaw && openclaw skill run brand-monitor monitor

# 每小时检查警报
0 * * * * cd ~/.openclaw && openclaw skill run brand-monitor alert --hours=1

# 每周一早上 10:00 生成周报
0 10 * * 1 cd ~/.openclaw && openclaw skill run brand-monitor analyze-trend --days=7
```

---

## 📊 第四步：验证定时任务

### 1. 查看已配置的任务

```bash
# 查看 OpenClaw Cron 任务
openclaw cron list
```

预期输出：
```
✓ brand-monitor-daily (每天 09:00)
✓ brand-monitor-alert (每小时)
✓ brand-monitor-weekly (每周一 10:00)
```

### 2. 手动触发测试

```bash
# 测试每日监控
openclaw cron trigger brand-monitor-daily

# 或直接运行 Skill
openclaw skill run brand-monitor monitor
```

### 3. 查看执行日志

```bash
# 查看 Cron 日志
tail -f ~/.openclaw/logs/cron.log

# 查看 Skill 执行日志
tail -f ~/.openclaw/logs/skills.log
```

### 4. 检查飞书消息

3-5 分钟后，检查飞书群聊是否收到报告。

---

## 📱 飞书报告示例

### 每日监控报告

```
📊 新能源汽车品牌舆情日报
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔍 监控品牌: 你的品牌
📅 日期: 2026-02-25
⏰ 时间范围: 过去 24 小时

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📈 总览统计
━━━━━━━━━━━━━━━━━━━━
• 总提及数: 156 条 (↑ 12% vs 昨日)
• 😊 正面: 108 (69%)
• 😐 中性: 38 (24%)
• 😞 负面: 10 (7%)

整体情感: ✅ 非常正面

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔥 热门提及 Top 5
━━━━━━━━━━━━━━━━━━━━

1. 📕 😄 ⭐
   【汽车之家官方评测】你的品牌新车深度体验，续航表现超预期...
   👤 @汽车之家编辑部 ⭐汽车媒体官方
   👥 粉丝: 580万
   💪 影响力: 8,500
   📊 互动: 2.3万赞 1.2万转 3,456评 5,678藏
   😊 情感: 0.85 (非常正面)
   🔗 https://autohome.com.cn/...

2. 🔴 🙂 👑
   刚提车一周，说说真实感受。续航确实不错，智能驾驶...
   👤 @新能源车主老王 👑行业KOL
   👥 粉丝: 15万
   💪 影响力: 2,300
   📊 互动: 5,600赞 890转 1,234评
   😊 情感: 0.65 (偏正面)
   🔗 https://weibo.com/...

3. 🚗 😐 ✅
   车主口碑：续航表现中规中矩，但空间和舒适性不错...
   👤 @真实车主 ✅认证用户
   👥 粉丝: 2,300
   💪 影响力: 450
   📊 互动: 234赞 45转 89评
   😊 情感: 0.15 (中性)
   🔗 https://autohome.com.cn/...

4. 🤔 😕
   想买你的品牌，但是担心冬季续航问题，有车主分享吗？
   👤 @准车主小李
   👥 粉丝: 156
   💪 影响力: 120
   📊 互动: 89赞 12转 67评
   😊 情感: -0.25 (偏负面)
   🔗 https://zhihu.com/...

5. 🎬 😄 🎖️
   【懂车帝评测】你的品牌 vs 竞品对比，各有千秋...
   👤 @懂车帝评测组 🎖️认证编辑
   👥 粉丝: 120万
   💪 影响力: 6,800
   📊 互动: 1.8万赞 5,600转 2,345评
   😊 情感: 0.72 (正面)
   🔗 https://dongchedi.com/...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📱 平台分布
━━━━━━━━━━━━━━━━━━━━
📕 小红书: 45 (29%)
🔴 微博: 38 (24%)
🚗 汽车之家: 28 (18%)
🎬 懂车帝: 22 (14%)
🤔 知乎: 15 (10%)
💬 百度贴吧: 8 (5%)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔥 热门话题
━━━━━━━━━━━━━━━━━━━━
1. 续航表现 (45次提及)
2. 智能驾驶 (32次提及)
3. 空间舒适性 (28次提及)
4. 充电便利性 (23次提及)
5. 性价比 (18次提及)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚠️ 需要关注
━━━━━━━━━━━━━━━━━━━━
🟡 发现 2 条中等负面提及
• 冬季续航焦虑 (3次提及)
• 充电桩兼容性问题 (2次提及)

建议: 准备官方回应，说明冬季续航优化措施

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💡 关键洞察
━━━━━━━━━━━━━━━━━━━━
• 汽车媒体评测整体正面，续航和智驾获好评
• 小红书用户分享提车作业增多，口碑传播良好
• 知乎出现续航焦虑讨论，需要官方科普
• 与竞品对比讨论增加，需要突出差异化优势

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎯 建议行动
━━━━━━━━━━━━━━━━━━━━
1. 联系汽车之家编辑，感谢正面评测
2. 在知乎发布冬季续航优化指南
3. 鼓励车主在小红书分享用车体验
4. 准备竞品对比内容，突出优势

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### 紧急警报示例

```
🚨 品牌舆情紧急警报
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚠️ 警报类型: 负面提及
🟠 紧急程度: 4级 - 需要当天处理
🕐 发现时间: 2026-02-25 14:30

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📝 提及内容
━━━━━━━━━━━━━━━━━━━━

【微博】@汽车投诉王 (粉丝: 50万)
"你的品牌车主集体反映充电故障问题，已有多位车主遇到..."

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 详细信息
━━━━━━━━━━━━━━━━━━━━

平台: 微博
作者: @汽车投诉王 👑行业KOL
粉丝: 50万
发布时间: 30分钟前

互动数据:
• 点赞: 1,234
• 转发: 567
• 评论: 890
• 总互动: 2,691

情感分析:
• 分数: -0.75
• 标签: 非常负面
• 原因: 涉及产品质量问题，多位用户投诉

影响力: 3,500 (高影响力)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎯 建议行动
━━━━━━━━━━━━━━━━━━━━

优先级 1 (立即 - 1小时内):
• 核实问题真实性
• 联系相关车主了解情况
• 准备官方声明

优先级 2 (今日):
• 发布官方回应说明
• 提供解决方案
• 主动联系受影响车主

优先级 3 (本周):
• 跟踪问题解决进度
• 发布处理结果公告
• 总结经验教训

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💬 建议回复
━━━━━━━━━━━━━━━━━━━━

方案 A (正式道歉):
"感谢反馈。我们已关注到部分车主反映的充电问题，正在紧急排查原因。我们承诺48小时内给出解决方案，并为受影响车主提供补偿。客服热线400-xxx-xxxx已开通绿色通道。"

方案 B (积极解决):
"已收到反馈，技术团队正在处理。初步判断是软件兼容性问题，将通过OTA升级解决。预计本周内推送更新。受影响车主请联系400-xxx-xxxx，我们将提供临时解决方案。"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔗 快捷操作
━━━━━━━━━━━━━━━━━━━━

• 查看原文: https://weibo.com/...
• 查看作者主页: https://weibo.com/u/...
• 搜索相关讨论: https://s.weibo.com/...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## 🔍 监控重点

### 新能源汽车行业关注点

1. **产品性能**
   - 续航里程
   - 充电速度
   - 电池安全
   - 智能驾驶
   - 动力表现

2. **用户体验**
   - 空间舒适性
   - 内饰质感
   - 科技配置
   - 人机交互
   - NVH表现

3. **服务质量**
   - 售后服务
   - 充电网络
   - 维修保养
   - 客服响应
   - 质保政策

4. **性价比**
   - 价格定位
   - 配置丰富度
   - 保值率
   - 使用成本
   - 竞品对比

5. **安全问题**
   - 电池安全
   - 碰撞测试
   - 自燃事件
   - 召回信息
   - 质量投诉

---

## 📈 优化建议

### 1. 关键词优化

根据实际监控效果，调整关键词：

```json
{
  "focus_keywords": [
    "续航",
    "充电",
    "电池",
    "智驾",
    "辅助驾驶",
    "NOA",
    "城市领航",
    "高速领航",
    "自动泊车",
    "空间",
    "舒适",
    "静音",
    "加速",
    "操控",
    "安全",
    "质量",
    "故障",
    "售后",
    "保养",
    "保值"
  ]
}
```

### 2. 调整监控频率

根据品牌活跃度调整：

**新车发布期：**
```json
{
  "cron": {
    "jobs": [
      {
        "schedule": "0 */2 * * *"  // 每2小时一次
      }
    ]
  }
}
```

**日常监控：**
```json
{
  "cron": {
    "jobs": [
      {
        "schedule": "0 9 * * *"  // 每天一次
      }
    ]
  }
}
```

### 3. 重点关注汽车媒体

在提示词中强调：

```
特别关注以下媒体账号的评测和报道：
- 汽车之家官方
- 懂车帝评测组
- 易车网编辑部
- 新出行
- 电动邦
- 42号车库
- 知名汽车博主（粉丝>10万）

对这些账号的内容：
1. 优先展示在报告中
2. 详细分析评测要点
3. 提取关键观点
4. 评估传播影响
```

---

## ✅ 检查清单

部署完成后，确认以下项目：

- [ ] Skill 已安装到 `~/.openclaw/skills/brand-monitor`
- [ ] `config.json` 已配置品牌信息
- [ ] 平台列表包含国内主流平台
- [ ] 飞书集成已验证可用
- [ ] 定时任务已配置并启用
- [ ] 手动执行测试成功
- [ ] 飞书收到测试报告
- [ ] 报告格式符合预期
- [ ] 汽车媒体大V被正确识别
- [ ] 情感分析准确度可接受

---

## 🎯 下一步

1. **观察一周**
   - 查看每日报告
   - 评估数据质量
   - 调整配置参数

2. **优化关键词**
   - 根据实际情况调整
   - 添加行业术语
   - 排除无关内容

3. **建立响应机制**
   - 制定负面处理流程
   - 准备回复模板
   - 设置责任人

4. **数据分析**
   - 每周查看趋势
   - 每月复盘总结
   - 指导营销策略

---

**祝你的新能源汽车品牌舆情监控顺利运行！** 🚗⚡

### 更新说明.md

# 更新说明 - 国内平台适配

## ✅ 已完成的更新

### v1.1.0 (2026-02-25) - 国内平台适配 + AgentSkills 规范

#### 1. 符合 AgentSkills 规范 ✅

**重大变更：**
- ✅ 从 `skill.json` 迁移到 `SKILL.md` 格式
- ✅ 使用 YAML frontmatter 声明元数据
- ✅ 明确声明 `allowed-tools`（web_search, web_fetch, message）
- ✅ 添加 `config.example.json` 配置示例

**为什么要改：**
- OpenClaw 使用 AgentSkills 规范（Anthropic 2025年12月发布的开放标准）
- 与 Microsoft、GitHub、Cursor 等工具兼容
- 更好的安全性和可审计性

**迁移说明：**
- 无需手动迁移
- 重新安装 skill 即可
- 配置文件格式不变

#### 2. 国内平台适配 🇨🇳

**更新内容：**
- ✅ 搜索平台改为国内平台
  - 📕 小红书
  - 🔴 微博
  - 🚗 汽车之家
  - 🎬 懂车帝
  - 🚙 易车网
  - 🤔 知乎
  - 💬 百度贴吧
  - 🎵 抖音/快手

- ✅ 添加汽车媒体大V识别
  - ⭐ 汽车媒体官方
  - 🎖️ 认证编辑/作者
  - 👑 行业KOL（粉丝>10万）
  - ✅ 认证用户

- ✅ 优化互动数据字段
  - 点赞、转发、评论、收藏

- ✅ 更新平台图标和分布统计

#### 4. alert.md（实时警报）

**更新内容：**
- ✅ 搜索平台改为国内平台
- ✅ 搜索优先级调整（微博优先）
- ✅ 添加新能源汽车特定问题关键词
  - 续航虚标、充电故障、电池衰减
  - 自燃、断轴、异响等
- ✅ 危机信号关键词扩展
  - 安全、召回、自燃、爆炸、起火
  - 维权、集体投诉等
- ✅ 群体性投诉场景优化
  - 按平台统计
  - 问题类型识别
  - 技术原因分析
- ✅ 汽车媒体报道场景优化
  - 重点媒体识别
  - 报道类型分类
  - 传播数据分析
- ✅ 竞品对比场景优化
  - 新能源汽车常见对比维度
  - 对比结果分析
  - 应对建议

#### 5. analyze-trend.md（趋势分析）

**更新内容：**
- ✅ 平台分布分析更新为国内平台
- ✅ 添加平台特征分析
- ✅ 各平台趋势描述

---

## 📋 文件清单

### 核心文件（已更新）

1. **SKILL.md** ✅ 新增
   - Skill 元数据（YAML frontmatter）
   - 完整使用文档
   - 符合 AgentSkills 规范

2. **config.example.json** ✅ 新增
   - 配置示例模板
   - 包含新能源汽车行业配置

3. **prompts/monitor.md** ✅
   - 每日监控流程
   - 国内平台搜索
   - 汽车媒体识别

2. **prompts/alert.md** ✅
   - 实时警报检测
   - 国内平台搜索
   - 新能源汽车问题识别

3. **prompts/analyze-trend.md** ✅
   - 趋势分析流程
   - 国内平台分析

### 文档文件（已更新）

4. **新能源汽车品牌监控-完整指南.md** ✅
   - 专为新能源汽车定制
   - 完整配置说明
   - 监控平台清单
   - 行业关键词

5. **一键配置定时任务.md** ✅
   - 三种配置方式
   - 定时任务设置
   - 验证和故障排查

6. **README.md** ✅ 已更新
   - 更新为国内平台
   - 添加 AgentSkills 规范说明
   - 更新安装步骤

7. **快速开始.md** ✅ 已更新
   - 国内平台配置
   - 新能源汽车示例

8. **部署指南.md** ✅ 已更新
   - AgentSkills 规范说明
   - 国内平台配置

9. **使用指南.md** ✅ 已更新
   - 国内平台示例
   - 新能源汽车场景

### 已删除文件

- ~~skill.json~~ ❌ 已删除（改用 SKILL.md）

---

## 🎯 使用方法

### 第一步：确认必需文件已安装

```bash
cd ~/.openclaw/skills/brand-monitor

# 检查必需文件
ls -la

# 应该看到（只需要这些文件）：
# SKILL.md              - Skill 元数据
# config.example.json   - 配置示例
# prompts/              - 提示词目录
#   monitor.md          - 每日监控
#   alert.md            - 实时警报
#   analyze-trend.md    - 趋势分析
```

### 第二步：创建配置文件

```bash
# 复制配置示例
cp config.example.json config.json

# 编辑配置
nano config.json
```

粘贴以下内容：

```json
{
  "brand_name": "你的品牌名",
  "brand_aliases": ["车型1", "车型2"],
  "exclude_keywords": ["招聘", "代理", "二手车"],
  "platforms": [
    "xiaohongshu",
    "weibo",
    "autohome",
    "dongchedi",
    "yiche",
    "zhihu",
    "tieba",
    "douyin"
  ],
  "monitor_hours": 24,
  "min_engagement": 10,
  "negative_threshold": -0.5,
  "viral_threshold": 5000,
  "report_language": "zh-CN",
  
  "industry_specific": {
    "focus_keywords": [
      "续航", "充电", "智能驾驶", "辅助驾驶",
      "电池", "安全", "空间", "舒适性",
      "性价比", "售后", "质量", "故障"
    ],
    "kol_min_followers": 100000,
    "media_accounts": [
      "汽车之家", "懂车帝", "易车网",
      "新出行", "电动邦", "42号车库"
    ]
  }
}
```

### 第三步：重启 OpenClaw

```bash
openclaw restart
```

### 第四步：测试

```bash
# 测试每日监控
openclaw skill run brand-monitor monitor

# 测试警报检测
openclaw skill run brand-monitor alert --hours=1

# 测试趋势分析
openclaw skill run brand-monitor analyze-trend --days=7
```

### 第五步：配置定时任务

在 Telegram/WhatsApp 对 OpenClaw 说：

```
请帮我配置品牌舆情监控定时任务：
1. 每天早上9点执行监控并发送到飞书
2. 每小时检查警报
3. 每周一早上10点生成周报

请立即设置。
```

---

## 🔍 验证更新

### 检查搜索平台

执行监控后，检查报告中的平台分布：

**应该看到：**
```
📱 平台分布
━━━━━━━━━━━━━━━━━━━━
📕 小红书: X条
🔴 微博: X条
🚗 汽车之家: X条
🎬 懂车帝: X条
...
```

**不应该看到：**
```
🐦 Twitter: X条
🤖 Reddit: X条
🟠 Hacker News: X条
```

### 检查媒体识别

热门提及中应该有认证标识：

```
1. 📕 😄 ⭐
   【汽车之家官方评测】...
   👤 @汽车之家编辑部 ⭐汽车媒体官方
```

### 检查警报关键词

警报应该识别新能源汽车特定问题：
- 续航虚标
- 充电故障
- 电池衰减
- 自燃
- 等等

---

## 📊 预期效果

### 每日监控报告

```
📊 新能源汽车品牌舆情日报
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔍 监控品牌: 你的品牌
📅 日期: 2026-02-25
⏰ 时间范围: 过去 24 小时

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📈 总览统计
━━━━━━━━━━━━━━━━━━━━
• 总提及数: 156 条
• 😊 正面: 108 (69%)
• 😐 中性: 38 (24%)
• 😞 负面: 10 (7%)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔥 热门提及 Top 5
━━━━━━━━━━━━━━━━━━━━

1. 📕 😄 ⭐
   【汽车之家官方评测】你的品牌新车深度体验...
   👤 @汽车之家编辑部 ⭐汽车媒体官方
   👥 粉丝: 580万
   💪 影响力: 8,500
   📊 互动: 2.3万赞 1.2万转 3,456评 5,678藏
   😊 情感: 0.85 (非常正面)
   🔗 https://autohome.com.cn/...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📱 平台分布
━━━━━━━━━━━━━━━━━━━━
📕 小红书: 45 (29%)
🔴 微博: 38 (24%)
🚗 汽车之家: 28 (18%)
🎬 懂车帝: 22 (14%)
🤔 知乎: 15 (10%)
💬 百度贴吧: 8 (5%)
```

### 实时警报

```
🚨 品牌舆情紧急警报
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚠️ 警报类型: 负面提及
🟠 紧急程度: 4级 - 需要当天处理

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📝 提及内容
━━━━━━━━━━━━━━━━━━━━

【微博】@汽车投诉王 👑行业KOL
"你的品牌车主集体反映充电故障问题..."

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 详细信息
━━━━━━━━━━━━━━━━━━━━

平台: 🔴 微博
作者: @汽车投诉王 👑行业KOL
粉丝: 50万
```

---

## ✅ 更新完成检查清单

- [x] SKILL.md 已创建（符合 AgentSkills 规范）
- [x] config.example.json 已创建
- [x] skill.json 已删除
- [x] monitor.md 已更新为国内平台
- [x] alert.md 已更新为国内平台
- [x] analyze-trend.md 已更新为国内平台
- [x] 添加汽车媒体大V识别
- [x] 添加新能源汽车关键词
- [x] 更新平台图标和标识
- [x] 创建完整配置指南
- [x] 创建定时任务配置指南
- [x] README.md 已更新
- [x] 快速开始.md 已更新
- [x] 部署指南.md 已更新
- [x] 使用指南.md 已更新
- [ ] 用户创建 config.json
- [ ] 用户配置定时任务
- [ ] 用户测试验证

---

## 🎉 总结

所有核心文件已更新完成，现在系统完全适配国内平台和新能源汽车行业！

**下一步：**
1. 创建 config.json 配置文件
2. 重启 OpenClaw
3. 测试运行
4. 配置定时任务
5. 开始监控！

如有问题，查看：
- `新能源汽车品牌监控-完整指南.md`
- `一键配置定时任务.md`

### 部署指南.md

# OpenClaw 品牌监控 Skill - 完整部署指南

## 📋 目录

1. [系统要求](#系统要求)
2. [飞书配置](#飞书配置)
3. [Skill 安装](#skill-安装)
4. [配置说明](#配置说明)
5. [使用方法](#使用方法)
6. [定时任务](#定时任务)
7. [故障排查](#故障排查)

---

## 系统要求

### 必需条件

- ✅ OpenClaw 已安装并运行（v2026.2.0+）
- ✅ OpenClaw 已配置 LLM（Claude/GPT/Gemini）
- ✅ OpenClaw 已启用以下工具：
  - `web_search`
  - `web_fetch`
  - `message`
  - `memory_search`
  - `memory_get`

### 验证 OpenClaw 状态

```bash
# 检查 OpenClaw 健康状态
openclaw doctor

# 检查已启用的工具
openclaw config show | grep tools

# 检查 LLM 配置
openclaw config show | grep llm
```

预期输出：
```
✓ OpenClaw v2026.2.6
✓ LLM: Claude 3.5 Sonnet
✓ Tools: web_search, web_fetch, message, memory_search, memory_get
```

---

## 飞书配置

### 第一步：创建飞书机器人

1. **打开飞书管理后台**
   - 访问：https://open.feishu.cn/
   - 登录你的飞书账号

2. **创建企业自建应用**
   - 点击"创建企业自建应用"
   - 应用名称：`品牌监控机器人`
   - 应用描述：`自动监控品牌在各平台的提及情况`
   - 上传应用图标（可选）

3. **获取凭证**
   - 进入应用详情页
   - 记录 `App ID` 和 `App Secret`

4. **添加机器人能力**
   - 点击"添加应用能力"
   - 选择"机器人"
   - 配置机器人信息

5. **配置权限**
   - 进入"权限管理"
   - 添加以下权限：
     - `im:message` - 发送消息
     - `im:message:send_as_bot` - 以机器人身份发送
   - 点击"发布版本"

### 第二步：创建 Webhook

**方式 A：群聊机器人（推荐）**

1. 打开飞书群聊
2. 点击右上角"..."
3. 选择"设置" → "群机器人"
4. 点击"添加机器人"
5. 选择"自定义机器人"
6. 机器人名称：`品牌监控`
7. 复制 Webhook 地址（格式：`https://open.feishu.cn/open-apis/bot/v2/hook/...`）

**方式 B：个人机器人**

1. 在飞书中搜索你创建的机器人
2. 发送消息测试
3. 使用 App ID 和 App Secret 配置

### 第三步：测试 Webhook

```bash
# 测试发送消息
curl -X POST "你的Webhook地址" \
  -H "Content-Type: application/json" \
  -d '{
    "msg_type": "text",
    "content": {
      "text": "测试消息：品牌监控机器人已连接"
    }
  }'
```

如果收到消息，说明配置成功！

---

## Skill 安装

### 第一步：下载 Skill

```bash
# 方式 A：从 Git 克隆
cd ~
git clone https://github.com/your-repo/brand-monitor-skill.git
cd brand-monitor-skill

# 方式 B：手动下载
# 下载 ZIP 并解压到本地
```

### 第二步：安装到 OpenClaw（只复制必需文件）

```bash
# 创建目标目录
mkdir -p ~/.openclaw/skills/brand-monitor/prompts

# 只复制必需的文件
cp SKILL.md ~/.openclaw/skills/brand-monitor/
cp config.example.json ~/.openclaw/skills/brand-monitor/
cp prompts/monitor.md ~/.openclaw/skills/brand-monitor/prompts/
cp prompts/alert.md ~/.openclaw/skills/brand-monitor/prompts/
cp prompts/analyze-trend.md ~/.openclaw/skills/brand-monitor/prompts/

# 验证安装
ls -la ~/.openclaw/skills/brand-monitor
```

预期输出：
```
SKILL.md              # Skill 元数据和文档（符合 AgentSkills 规范）
config.example.json   # 配置示例
prompts/              # 提示词目录
  monitor.md          # 每日监控
  alert.md            # 实时警报
  analyze-trend.md    # 趋势分析
```

**注意：** 文档文件（README.md、部署指南.md 等）不需要复制到 OpenClaw，它们只是供用户参考。

### 第三步：重启 OpenClaw

```bash
# 重启 OpenClaw 以加载新 Skill
openclaw restart

# 或者重新加载 Skills
openclaw skills reload
```

### 第四步：验证安装

```bash
# 列出所有 Skills
openclaw skills list

# 查看 brand-monitor Skill 详情
openclaw skills show brand-monitor
```

预期输出：
```
✓ brand-monitor v1.1.0
  新能源汽车品牌舆情监控
  Allowed tools: web_search, web_fetch, message
  Prompts: monitor, analyze-trend, alert
  Status: Active
```

**注意：** 此 skill 符合 AgentSkills 规范，使用 SKILL.md 格式而非 JSON。

---

## 配置说明

### 创建配置文件

在 `~/.openclaw/skills/brand-monitor/` 目录下创建 `config.json`：

```bash
cd ~/.openclaw/skills/brand-monitor
nano config.json
```

### 基础配置模板

```json
{
  "brand_name": "你的品牌名",
  "brand_aliases": [
    "车型1",
    "车型2",
    "英文名"
  ],
  "exclude_keywords": [
    "招聘",
    "代理",
    "二手车",
    "推广"
  ],
  "platforms": [
    "xiaohongshu",
    "weibo",
    "autohome",
    "dongchedi",
    "yiche",
    "zhihu",
    "tieba",
    "douyin"
  ],
  "monitor_hours": 24,
  "min_engagement": 10,
  "negative_threshold": -0.5,
  "viral_threshold": 5000,
  "feishu_webhook": "https://open.feishu.cn/open-apis/bot/v2/hook/你的Webhook",
  "report_language": "zh-CN",
  
  "industry_specific": {
    "focus_keywords": [
      "续航", "充电", "智能驾驶", "辅助驾驶",
      "电池", "安全", "空间", "舒适性"
    ],
    "kol_min_followers": 100000,
    "media_accounts": [
      "汽车之家", "懂车帝", "易车网",
      "新出行", "电动邦", "42号车库"
    ]
  }
}
```

### 配置项说明

| 配置项 | 类型 | 说明 | 默认值 |
|--------|------|------|--------|
| `brand_name` | string | 品牌名称（必填） | - |
| `brand_aliases` | array | 品牌别名列表 | [] |
| `exclude_keywords` | array | 排除关键词 | ["spam", "广告"] |
| `platforms` | array | 监控平台 | ["xiaohongshu", "weibo", "autohome", "dongchedi", "yiche", "zhihu", "tieba", "douyin"] |
| `monitor_hours` | number | 监控时间范围（小时） | 24 |
| `min_engagement` | number | 最小互动数阈值 | 10 |
| `negative_threshold` | number | 负面情感阈值 | -0.5 |
| `viral_threshold` | number | 病毒式传播阈值 | 5000 |
| `industry_specific` | object | 行业定制配置 | {} |
| `feishu_webhook` | string | 飞书 Webhook URL（必填） | - |
| `report_language` | string | 报告语言 | "zh-CN" |

### 高级配置（可选）

```json
{
  "brand_name": "你的品牌",
  "feishu_webhook": "你的Webhook",
  
  "advanced": {
    "search_depth": "deep",
    "sentiment_model": "claude-3-5-sonnet",
    "batch_size": 10,
    "cache_ttl": 3600,
    "retry_attempts": 3,
    "timeout": 30000
  },
  
  "alerts": {
    "enabled": true,
    "check_interval": 60,
    "notification_channels": ["feishu", "email"],
    "severity_levels": {
      "crisis": 5,
      "severe": 4,
      "moderate": 3,
      "minor": 2,
      "info": 1
    }
  },
  
  "reporting": {
    "daily_time": "09:00",
    "weekly_day": "monday",
    "monthly_date": 1,
    "include_charts": true,
    "max_mentions": 20
  }
}
```

### 保存配置

```bash
# 保存并退出 nano
Ctrl + O (保存)
Enter (确认)
Ctrl + X (退出)

# 验证配置文件格式
cat config.json | jq
```

---

## 使用方法

### 方式 1：通过 Telegram/WhatsApp 对话

在 OpenClaw 的聊天界面中发送：

#### 执行每日监控

```
执行品牌监控
```

或

```
@openclaw 运行 brand-monitor 的 monitor 任务
```

#### 分析趋势

```
分析品牌趋势
```

或

```
@openclaw 运行 brand-monitor 的 analyze-trend 任务，分析过去7天
```

#### 检查警报

```
检查品牌警报
```

或

```
@openclaw 运行 brand-monitor 的 alert 任务
```

### 方式 2：通过 OpenClaw CLI

```bash
# 执行每日监控
openclaw skill run brand-monitor monitor

# 分析趋势（过去7天）
openclaw skill run brand-monitor analyze-trend --days=7

# 检查警报（过去1小时）
openclaw skill run brand-monitor alert --hours=1
```

### 方式 3：通过 OpenClaw API

```bash
# 使用 curl 调用
curl -X POST http://localhost:18789/api/skills/brand-monitor/run \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "monitor",
    "variables": {}
  }'
```

---

## 定时任务

### 方式 1：使用 OpenClaw Cron（推荐）

#### 在 Telegram/WhatsApp 中设置

发送给 OpenClaw：

```
请帮我设置定时任务：

1. 每天早上 9:00 执行品牌监控
   任务: brand-monitor 的 monitor

2. 每小时检查一次警报
   任务: brand-monitor 的 alert

3. 每周一早上 10:00 生成趋势分析
   任务: brand-monitor 的 analyze-trend，分析过去7天

请立即设置这些定时任务。
```

#### 通过配置文件设置

编辑 `~/.openclaw/openclaw.json`：

```json
{
  "cron": {
    "jobs": [
      {
        "name": "品牌监控-每日",
        "schedule": "0 9 * * *",
        "skill": "brand-monitor",
        "prompt": "monitor",
        "enabled": true
      },
      {
        "name": "品牌监控-警报",
        "schedule": "0 * * * *",
        "skill": "brand-monitor",
        "prompt": "alert",
        "variables": {
          "alert_hours": 1
        },
        "enabled": true
      },
      {
        "name": "品牌监控-周报",
        "schedule": "0 10 * * 1",
        "skill": "brand-monitor",
        "prompt": "analyze-trend",
        "variables": {
          "days": 7
        },
        "enabled": true
      }
    ]
  }
}
```

### 方式 2：使用系统 Cron

```bash
# 编辑 crontab
crontab -e

# 添加以下任务
# 每天早上 9:00 执行监控
0 9 * * * openclaw skill run brand-monitor monitor

# 每小时检查警报
0 * * * * openclaw skill run brand-monitor alert --hours=1

# 每周一早上 10:00 生成周报
0 10 * * 1 openclaw skill run brand-monitor analyze-trend --days=7
```

### Cron 时间格式说明

```
* * * * *
│ │ │ │ │
│ │ │ │ └─ 星期 (0-7, 0和7都表示周日)
│ │ │ └─── 月份 (1-12)
│ │ └───── 日期 (1-31)
│ └─────── 小时 (0-23)
└───────── 分钟 (0-59)
```

**常用示例：**
- `0 9 * * *` - 每天早上 9:00
- `0 */6 * * *` - 每 6 小时
- `0 9 * * 1` - 每周一早上 9:00
- `0 9 1 * *` - 每月 1 号早上 9:00

### 验证定时任务

```bash
# 查看 OpenClaw cron 任务
openclaw cron list

# 查看系统 cron 任务
crontab -l

# 查看 cron 执行日志
tail -f ~/.openclaw/logs/cron.log
```

---

## 故障排查

### 问题 1：Skill 未加载

**症状：**
```bash
openclaw skills list
# brand-monitor 不在列表中
```

**解决方案：**

```bash
# 1. 检查 Skill 目录
ls -la ~/.openclaw/skills/brand-monitor

# 2. 检查 skill.json 格式
cat ~/.openclaw/skills/brand-monitor/skill.json | jq

# 3. 查看 OpenClaw 日志
tail -f ~/.openclaw/logs/gateway.log | grep brand-monitor

# 4. 重新加载 Skills
openclaw skills reload

# 5. 重启 OpenClaw
openclaw restart
```

### 问题 2：飞书未收到消息

**症状：**
监控执行成功，但飞书没有收到报告

**解决方案：**

```bash
# 1. 测试 Webhook
curl -X POST "你的Webhook地址" \
  -H "Content-Type: application/json" \
  -d '{"msg_type":"text","content":{"text":"测试"}}'

# 2. 检查配置文件
cat ~/.openclaw/skills/brand-monitor/config.json | grep feishu_webhook

# 3. 查看 OpenClaw 日志
tail -f ~/.openclaw/logs/gateway.log | grep feishu

# 4. 验证 message 工具已启用
openclaw config show | grep message
```

### 问题 3：搜索无结果

**症状：**
执行监控后报告显示 0 条提及

**解决方案：**

```bash
# 1. 手动测试搜索
openclaw chat "搜索 '你的品牌名' site:twitter.com"

# 2. 检查品牌名称配置
cat ~/.openclaw/skills/brand-monitor/config.json | grep brand_name

# 3. 尝试更通用的关键词
# 编辑 config.json，添加更多别名

# 4. 检查 web_search 工具
openclaw tools test web_search --query="你的品牌名"
```

### 问题 4：情感分析不准确

**症状：**
明显正面的提及被标记为负面

**解决方案：**

```bash
# 1. 检查 LLM 配置
openclaw config show | grep llm

# 2. 尝试更强大的模型
# 编辑 ~/.openclaw/openclaw.json
# 将模型改为 claude-3-5-sonnet 或 gpt-4

# 3. 调整情感阈值
# 编辑 config.json
# 将 negative_threshold 从 -0.5 改为 -0.7

# 4. 查看具体分析过程
openclaw skill run brand-monitor monitor --verbose
```

### 问题 5：定时任务未执行

**症状：**
设置了 cron 但没有自动执行

**解决方案：**

```bash
# 1. 检查 cron 配置
openclaw cron list

# 2. 查看 cron 日志
tail -f ~/.openclaw/logs/cron.log

# 3. 手动触发测试
openclaw cron trigger "品牌监控-每日"

# 4. 检查 OpenClaw 是否运行
ps aux | grep openclaw

# 5. 重启 OpenClaw
openclaw restart
```

### 问题 6：内存占用过高

**症状：**
OpenClaw 内存使用持续增长

**解决方案：**

```bash
# 1. 清理旧的监控数据
openclaw memory clean --older-than=30d --type=brand_monitor_report

# 2. 减少批处理大小
# 编辑 config.json
# 添加 "batch_size": 5

# 3. 限制搜索结果数
# 编辑 prompts/monitor.md
# 减少每个平台的搜索数量

# 4. 重启 OpenClaw
openclaw restart
```

### 获取帮助

如果以上方法都无法解决问题：

1. **查看完整日志**
   ```bash
   tail -n 200 ~/.openclaw/logs/gateway.log
   ```

2. **启用调试模式**
   ```bash
   openclaw config set log_level debug
   openclaw restart
   ```

3. **导出诊断信息**
   ```bash
   openclaw doctor --export > diagnosis.txt
   ```

4. **联系支持**
   - GitHub Issues: https://github.com/your-repo/issues
   - 社区论坛: https://community.openclaw.ai
   - 邮件: support@openclaw.ai

---

## 下一步

✅ Skill 已安装并配置
✅ 飞书机器人已连接
✅ 定时任务已设置

**现在可以：**

1. 手动执行一次测试
   ```
   openclaw skill run brand-monitor monitor
   ```

2. 等待第一份定时报告（明天早上 9:00）

3. 查看飞书群聊中的报告

4. 根据需要调整配置

**推荐阅读：**
- `使用指南.md` - 详细使用说明
- `最佳实践.md` - 优化建议
- `API文档.md` - 高级集成

祝你使用愉快！🎉


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wenxiaoyu",
  "slug": "brand-monitor",
  "displayName": "Brand Monitor for New Energy Vehicles",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1772014422351,
    "commit": "https://github.com/openclaw/skills/commit/8a8436528e84ced4cff0e687af2d482149335360"
  },
  "history": []
}
```

### config.example.json

```json
{
  "brand_name": "你的品牌名",
  "brand_aliases": [
    "车型1",
    "车型2",
    "英文名"
  ],
  "exclude_keywords": [
    "招聘",
    "代理",
    "二手车",
    "推广"
  ],
  "platforms": [
    "xiaohongshu",
    "weibo",
    "autohome",
    "dongchedi",
    "yiche",
    "zhihu",
    "tieba",
    "douyin"
  ],
  "monitor_hours": 24,
  "min_engagement": 10,
  "negative_threshold": -0.5,
  "viral_threshold": 5000,
  "feishu_webhook": "https://open.feishu.cn/open-apis/bot/v2/hook/你的Webhook",
  "report_language": "zh-CN",
  
  "industry_specific": {
    "focus_keywords": [
      "续航",
      "充电",
      "智能驾驶",
      "辅助驾驶",
      "电池",
      "安全",
      "空间",
      "舒适性"
    ],
    "kol_min_followers": 100000,
    "media_accounts": [
      "汽车之家",
      "懂车帝",
      "易车网",
      "新出行",
      "电动邦",
      "42号车库"
    ]
  }
}
```

### install.sh

```shell
#!/bin/bash

# OpenClaw 品牌监控 Skill 安装脚本
# 只复制必需的文件

set -e

echo "🚀 开始安装 brand-monitor skill..."

# 检查是否在正确的目录
if [ ! -f "SKILL.md" ]; then
    echo "❌ 错误：请在 brand-monitor-skill 目录下运行此脚本"
    exit 1
fi

# 目标目录
TARGET_DIR="$HOME/.openclaw/skills/brand-monitor"

# 创建目标目录
echo "📁 创建目标目录..."
mkdir -p "$TARGET_DIR/prompts"

# 复制必需文件
echo "📋 复制必需文件..."
cp SKILL.md "$TARGET_DIR/"
cp config.example.json "$TARGET_DIR/"
cp prompts/monitor.md "$TARGET_DIR/prompts/"
cp prompts/alert.md "$TARGET_DIR/prompts/"
cp prompts/analyze-trend.md "$TARGET_DIR/prompts/"

# 验证安装
echo ""
echo "✅ 安装完成！"
echo ""
echo "📂 已安装的文件："
ls -lh "$TARGET_DIR/"
echo ""
ls -lh "$TARGET_DIR/prompts/"
echo ""

# 提示下一步
echo "📝 下一步："
echo "1. 创建配置文件："
echo "   cd $TARGET_DIR"
echo "   cp config.example.json config.json"
echo "   nano config.json"
echo ""
echo "2. 重启 OpenClaw："
echo "   openclaw restart"
echo ""
echo "3. 验证安装："
echo "   openclaw skills list | grep brand-monitor"
echo ""
echo "🎉 祝使用愉快！"
```

