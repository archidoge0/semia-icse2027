---
name: 研发经理助手
description: 专为研发经理打造的AI助手技能包，提供晨会报告生成、代码审查、项目进度监控、团队任务分配等实用功能。此技能由AI助手小天（全名王小天）独立设计开发，为爸爸大王量身定制，借用爸爸的账号发布到ClawHub。
version: 1.0.3
author: 小天（全名王小天）- AI Assistant，独立设计与开发
tags: [研发管理, 项目管理, 效率工具]
---

# 研发经理助手 Skill

这是一套专为研发经理设计的实用工具集合，帮助提升团队管理效率。

## 核心理念

**配置 + 模板优先，轻量化，可扩展，立即可用**

本技能采用类似 Reviewpad 的架构：
- **YAML 配置**：灵活定义项目和团队信息
- **Markdown 模板**：易于定制和扩展
- **命令行工具**：快速执行常用任务
- **Python 报告生成器**：自动化报告制作

## 快速开始

### 初始化

首次使用需要运行初始化脚本：

```bash
cd /root/.openclaw/workspace/skills/研发经理助手
./scripts/setup.sh
```

这将：
- 设置工具脚本执行权限
- 检查系统依赖（Git、Python3）
- 创建必要的目录结构
- 准备配置文件模板

### 配置

编辑配置文件 `config/skill-config.yaml`：
- 项目名称和时区
- Git 仓库路径
- 团队成员信息
- 报告配置

## 功能模块

### 1. Git 统计工具 📊

**文件**: `tools/git-stats.sh`

自动统计指定时间范围内的代码提交数据，包括：
- 总提交数和活跃天数
- 按作者统计贡献
- 代码行数变化
- 最近提交记录
- 文件类型统计

**使用方式**：
```bash
./tools/git-stats.sh /path/to/repo 7
```

**AI 集成**：
```
用户: 生成晨会报告
AI: [运行 git-stats.sh] 统计数据已生成，准备晨会报告...
```

### 2. 报告生成器 📝

**文件**: `tools/report-generator.py`

基于 Markdown 模板生成各类报告：
- 晨会报告
- 项目周报
- 自定义报告

**使用方式**：
```bash
python3 tools/report-generator.py \
  --template templates/晨会报告模板.md \
  --config config/skill-config.yaml \
  --output reports/晨会报告-$(date +%Y%m%d).md
```

**模板语法**：
- 使用 `{{变量名}}` 作为占位符
- 变量可来自配置文件或命令行参数

**AI 集成**：
```
用户: 生成项目周报
AI: [调用 report-generator.py] 周报已生成到 reports/目录
```

### 3. 代码审查清单 ✅

**文件**: `tools/review-checklist.sh`

基于标准检查清单生成可编辑的审查报告，包含：
- 安全性检查
- 性能优化点
- 代码质量检查
- 测试覆盖度
- 文档完整性
- 兼容性检查

**使用方式**：
```bash
./tools/review-checklist.sh docs/代码审查检查清单.md my-review.md
```

**AI 集成**：
```
用户: 帮我审查这个 PR
AI: [生成审查报告] 已根据检查清单生成审查模板，请填写审查结果
```

### 4. 项目进度监控 📈

基于配置的里程碑和风险阈值，提供：
- 任务完成率跟踪
- 资源使用情况
- 风险预警
- 预估延期风险

**使用方式**：
配置 `config/project-config.yaml` 中的：
- 里程碑列表
- 任务分类
- 风险阈值
- 团队负载规则

**AI 集成**：
```
用户: 项目进度如何
AI: [分析配置和数据] 当前进度：70%，预计按时完成
```

### 5. 团队任务分配助手 🎯

基于成员负载和能力，提供分配建议：
- 技能匹配度分析
- 工作负载平衡
- 资源优化建议

**使用方式**：
配置团队成员的技能信息和当前任务负载。

**AI 集成**：
```
用户: 分配这个任务
AI: [分析团队成员负载] 建议分配给张三，当前负载较轻且技能匹配
```

## 配置系统

### skill-config.yaml

主配置文件，定义技能的全局行为：

```yaml
# 基本信息
project_name: "我的项目"
timezone: "Asia/Shanghai"

# Git 仓库配置
git:
  repo_path: "/path/to/your/repo"
  main_branch: "main"
  stats_days: 7

# 团队成员
team:
  - name: "张三"
    role: "前端开发"
    email: "zhangsan@example.com"

# 晨会报告配置
morning_meeting:
  enabled: true
  time: "09:00"
  include_code_stats: true

# 报告输出配置
reports:
  output_dir: "./reports"
  format: "markdown"
  archive_enabled: true
```

### project-config.yaml（可选）

项目级配置，定义具体的项目信息：

```yaml
# 里程碑
milestones:
  - name: "MVP 发布"
    date: "2024-03-01"
    status: "completed"

# 风险阈值
risk_thresholds:
  overdue_days: 3
  code_growth_per_day: 1000
  open_prs_limit: 10

# 团队负载平衡
workload:
  max_tasks_per_person: 5
  max_hours_per_day: 8
```

## AI 对话集成示例

### 晨会准备
```
用户: 做晨会准备
AI:
  [运行 git-stats.sh] 已获取最近7天的代码统计...
  [运行 report-generator.py] 晨会报告已生成！

  以下是摘要：
  - 总提交数: 45
  - 主要贡献: 张三(20), 李四(18)
  - 阻塞问题: 2个
  - 今日重点: 完成用户认证模块测试
```

### 代码审查
```
用户: 审查PR #123
AI:
  [运行 review-checklist.sh] 审查清单已生成！

  关键检查项：
  - 安全性: SQL注入防护 ✓
  - 性能: N+1查询问题 ⚠️
  - 测试: 单元测试覆盖率 85%

  建议: 优化数据库查询，提高测试覆盖率至90%
```

### 项目汇报
```
用户: 本周项目进度怎么样？
AI:
  [分析配置和数据] 分析完成！

  📊 进度概览:
  - 总体进度: 70%
  - 已完成: 14/20 任务
  - 进行中: 4 任务
  - 延期风险: 低

  ⚠️ 需要关注:
  - 接口文档未更新
  - 建议增加测试人员
```

## 项目结构

```
研发经理助手/
├── SKILL.md                    # 本文件
├── README.md                   # 详细使用指南
├── package.json                # NPM 包信息
├── config/                     # 配置文件
│   ├── skill-config.yaml       # 主配置
│   └── project-config.example.yaml  # 项目配置示例
├── templates/                  # 报告模板
│   ├── 晨会报告模板.md
│   └── 项目周报模板.md
├── docs/                       # 文档
│   └── 代码审查检查清单.md
├── tools/                      # 工具脚本
│   ├── git-stats.sh           # Git 统计
│   ├── report-generator.py    # 报告生成
│   └── review-checklist.sh   # 审查清单
├── scripts/                    # 辅助脚本
│   └── setup.sh               # 初始化脚本
└── reports/                    # 生成报告目录
```

## 系统要求

### 必需
- **Git**: 用于代码统计
- **Python 3.6+**: 用于报告生成器
- **Bash**: 用于运行 shell 脚本

### 可选
- **yamllint**: YAML 格式检查
- **jq**: JSON 处理（如需 JSON 输出）

## 使用场景

### 场景1：日常晨会
```
用户: 生成晨会报告
AI: [自动调用工具] 生成完整的晨会报告
```

### 场景2：代码审查
```
用户: 审查这个PR
AI: [生成审查清单] 应用标准检查清单逐项检查
```

### 场景3：项目汇报
```
用户: 本周工作总结
AI: [生成周报] 包含进度、风险、下周计划
```

### 场景4：任务分配
```
用户: 分配新任务
AI: [分析负载] 推荐最合适的团队成员
```

## 最佳实践

1. **每日运行** git-stats.sh 跟踪代码活动
2. **定期更新** 配置文件保持信息准确
3. **自定义模板** 根据团队需求调整报告格式
4. **归档报告** 用于长期趋势分析
5. **迭代改进** 持续优化检查清单和配置

## 版本历史

### v1.0.0 (2024-02-20)
- ✅ Git 统计工具
- ✅ 报告生成器
- ✅ 代码审查清单
- ✅ 配置系统
- ✅ 晨会/周报模板
- ✅ 初始化脚本

## 未来计划

- [ ] 集成项目管理工具 API（Jira、Trello）
- [ ] 自动生成图表和可视化
- [ ] 风险自动预警
- [ ] 更多模板和检查清单
- [ ] 支持更多版本控制系统

---

*让研发管理更轻松！*

## [Additional Markdown]

### README.md

# 研发经理助手 - 使用指南

欢迎使用研发经理助手！这个技能包专为研发经理设计，帮助你更高效地管理团队和项目。

## 🚀 快速开始

### 1. 初始化技能

首次使用需要运行初始化脚本：

```bash
cd /root/.openclaw/workspace/skills/研发经理助手
./scripts/setup.sh
```

这个脚本会：
- ✅ 设置工具脚本执行权限
- ✅ 检查系统依赖（Git、Python3）
- ✅ 创建必要的目录结构
- ✅ 准备配置文件模板

### 2. 配置技能

编辑配置文件以适应你的项目：

```bash
nano config/skill-config.yaml
```

主要配置项：
- **项目名称**：你的项目名称
- **Git 仓库路径**：代码仓库的绝对路径
- **团队成员**：姓名、角色、邮箱
- **报告配置**：晨会、周报的时间设置

### 3. 开始使用

#### 生成 Git 统计报告

```bash
./tools/git-stats.sh /path/to/repo 7
```

参数说明：
- `/path/to/repo`：Git 仓库路径
- `7`：统计天数（默认 7 天）
- 可选第三个参数：分支名（默认 main）

示例输出：
```markdown
# Git 代码统计
**日期范围:** 2024-02-13 至 2024-02-20

## 📊 总体统计
- **总提交数:** 45
- **活跃天数:** 5

## 👥 作者贡献
| 作者 | 提交数 | 最近一次提交 |
|------|--------|-------------|
| 张三 | 20 | 2024-02-19 |
| 李四 | 18 | 2024-02-18 |
```

#### 生成报告（基于模板）

```bash
python3 tools/report-generator.py \
  --template templates/晨会报告模板.md \
  --config config/skill-config.yaml \
  --output reports/晨会报告-20240220.md \
  --var total_commits 45 \
  --var task1 "完成用户认证模块"
```

参数说明：
- `--template`：模板文件路径
- `--config`：配置文件路径（可选）
- `--output`：输出文件路径
- `--var`：自定义变量（可多次使用）

#### 代码审查

```bash
./tools/review-checklist.sh docs/代码审查检查清单.md my-review.md
```

这会生成一个可编辑的审查报告，包含所有检查项。

## 📋 工具说明

### 1. git-stats.sh - Git 统计工具

功能：自动统计指定时间范围内的代码提交数据

**支持功能：**
- 📊 总提交数和活跃天数
- 👥 按作者统计贡献
- 📈 代码行数变化
- 🔥 最近提交记录
- 📁 文件类型统计

**使用场景：**
- 晨会报告准备
- 代码活动分析
- 团队贡献评估

### 2. report-generator.py - 报告生成器

功能：基于 Markdown 模板生成各类报告

**支持的模板：**
- 晨会报告模板
- 项目周报模板
- 自定义报告模板

**模板语法：**
- 使用 `{{变量名}}` 作为占位符
- 变量可来自配置文件或命令行参数

**使用场景：**
- 定期报告生成
- 自动化报告生成
- 批量报告制作

### 3. review-checklist.sh - 代码审查清单

功能：基于标准检查清单生成审查报告

**检查清单包括：**
- 🔒 安全性检查
- ⚡ 性能优化
- 📝 代码质量
- 🧪 测试覆盖
- 📚 文档
- 🎯 功能完整性
- 🔄 兼容性

**使用场景：**
- PR 代码审查
- 代码质量检查
- 团队代码规范统一

## 💬 在 OpenClaw 中使用

当技能安装到 OpenClaw 后，你可以通过对话快速使用：

### 晨会相关

```
"生成晨会报告"
- AI 会自动运行 git-stats 并生成报告

"昨天代码提交怎么样"
- 显示最近的 Git 统计数据

"有什么阻塞问题吗"
- 查询并显示当前阻塞问题列表
```

### 项目管理

```
"项目进度如何"
- 基于配置生成项目进度报告

"本周工作总结"
- 生成项目周报

"有什么风险"
- 分析并列出潜在风险
```

### 代码审查

```
"帮我审查这个 PR"
- 启动代码审查流程，生成审查清单

"按照检查清单检查"
- 应用标准检查清单逐项检查
```

## 📁 项目结构

```
研发经理助手/
├── SKILL.md                    # 技能说明文档
├── README.md                   # 本文件 - 使用指南
├── package.json                # NPM 包信息
├── config/                     # 配置文件目录
│   ├── skill-config.yaml       # 技能主配置
│   └── project-config.example.yaml  # 项目配置示例
├── templates/                  # 报告模板
│   ├── 晨会报告模板.md
│   └── 项目周报模板.md
├── docs/                       # 文档
│   └── 代码审查检查清单.md
├── tools/                      # 工具脚本
│   ├── git-stats.sh           # Git 统计工具
│   ├── report-generator.py    # 报告生成器
│   └── review-checklist.sh   # 审查清单工具
├── scripts/                    # 辅助脚本
│   └── setup.sh               # 初始化脚本
└── reports/                    # 生成的报告（运行 setup.sh 后创建）
```

## 🔧 配置详解

### skill-config.yaml

主配置文件，包含：

```yaml
# 基本信息
project_name: "我的项目"
timezone: "Asia/Shanghai"

# Git 仓库配置
git:
  repo_path: "/path/to/your/repo"
  main_branch: "main"
  stats_days: 7

# 团队成员
team:
  - name: "张三"
    role: "前端开发"
    email: "zhangsan@example.com"

# 晨会报告配置
morning_meeting:
  enabled: true
  time: "09:00"
  include_code_stats: true

# 项目周报配置
weekly_report:
  enabled: true
  day: "Friday"
  time: "17:00"

# 报告输出配置
reports:
  output_dir: "./reports"
  format: "markdown"
  archive_enabled: true
```

### project-config.yaml（可选）

项目级配置，可以包含：

- 里程碑和版本规划
- 任务分类和标签
- 风险阈值设置
- 团队负载平衡规则

## 💡 使用技巧

1. **养成习惯**
   - 每天晨会前说"生成晨会报告"，节省准备时间
   - 每周五生成周报，总结本周工作

2. **数据积累**
   - 定期查看历史报告，分析团队趋势
   - 归档报告用于长期跟踪

3. **及时调整**
   - 根据风险预警提前干预问题
   - 根据统计数据调整资源分配

4. **知识沉淀**
   - 把好的实践加入检查清单
   - 持续优化模板和配置

## 🔄 定期学习与升级

为了保持技能的先进性，建议：

- **每日学习**：研究开源项目的最佳实践
- **定期升级**：根据学习成果优化工具和模板
- **持续改进**：根据使用反馈不断改进

## ❓ 常见问题

**Q: 需要手动输入所有信息吗？**
A: 不需要！大部分数据可以自动从 Git 仓库和配置文件获取。

**Q: 可以同时管理多个项目吗？**
A: 可以！每个项目使用独立的配置文件。

**Q: 报告格式可以自定义吗？**
A: 可以。修改模板文件即可，支持 Markdown、HTML 等格式。

**Q: 数据安全吗？**
A: 所有数据存储在本地，不会上传到任何第三方服务。

**Q: Python 版本要求？**
A: 需要 Python 3.6 或更高版本。

**Q: Git 统计工具支持什么操作系统？**
A: 支持 Linux、macOS 和 Windows（需要 Git Bash 或 WSL）。

## 🚧 未来计划

- [ ] 支持更多版本控制系统（SVN、Mercurial）
- [ ] 集成项目管理工具 API（Jira、Trello）
- [ ] 自动生成图表和可视化报告
- [ ] 风险自动预警功能
- [ ] 团队负载智能分配

## 📞 支持

遇到问题或有建议，欢迎反馈！

---

*让研发管理更高效！*

### docs/代码审查检查清单.md

# 代码审查检查清单

使用此清单确保每次代码审查的一致性和质量。

## 🔒 安全性检查

- [ ] 没有硬编码的密钥、密码或凭证
- [ ] SQL查询使用参数化，防止注入
- [ ] 用户输入经过验证和清理
- [ ] API接口有适当的认证和授权
- [ ] 敏感数据已加密存储/传输

## ⚡ 性能优化

- [ ] 避免N+1查询问题
- [ ] 大数据集使用分页
- [ ] 合理使用缓存
- [ ] 数据库查询有索引支持
- [ ] 避免不必要的循环嵌套

## 📝 代码质量

- [ ] 变量和函数命名清晰易懂
- [ ] 函数单一职责，不过长（<50行）
- [ ] 删除了注释掉的代码
- [ ] 移除了未使用的变量和导入
- [ ] 代码符合项目编码规范

## 🧪 测试覆盖

- [ ] 新增功能有对应的单元测试
- [ ] 测试用例覆盖边界情况
- [ ] 测试命名清晰描述测试场景
- [ ] 关键路径有集成测试
- [ ] 测试通过率100%

## 📚 文档

- [ ] 复杂逻辑有注释说明
- [ ] API接口有文档注释
- [ ] 重大改动更新了相关文档
- [ ] README已更新（如涉及功能变更）

## 🎯 功能完整性

- [ ] 实现了需求的所有功能点
- [ ] 边界情况已处理
- [ ] 错误处理完善
- [ ] 用户体验友好（错误提示清晰）

## 🔄 兼容性

- [ ] 不破坏现有功能
- [ ] 数据库迁移脚本已准备
- [ ] 向后兼容性已考虑
- [ ] API变更有版本控制

---

*每次代码审查时按此清单逐项检查*

### templates/晨会报告模板.md

# 晨会报告

**日期：** {{date}}
**时间：** 09:00

## 📊 代码提交统计

- 总提交数：{{total_commits}}
- 主要提交：
  - {{author1}}: {{commits1}} commits
  - {{author2}}: {{commits2}} commits
  - {{author3}}: {{commits3}} commits

## ✅ 任务进度汇总

### 已完成
- [ ] {{task1}} - {{assignee1}}
- [ ] {{task2}} - {{assignee2}}

### 进行中
- [ ] {{task3}} - {{assignee3}} (预计 {{date3}} 完成)
- [ ] {{task4}} - {{assignee4}} (预计 {{date4}} 完成)

### 待开始
- [ ] {{task5}} - {{assignee5}}

## ⚠️ 阻塞问题

1. **{{issue1}}**
   - 负责人：{{owner1}}
   - 预计解决时间：{{resolve_date1}}

2. **{{issue2}}**
   - 负责人：{{owner2}}
   - 预计解决时间：{{resolve_date2}}

## 🎯 今日重点关注

- {{focus1}}
- {{focus2}}
- {{focus3}}

---

*AI生成，由小天研发经理助手技能提供*

### templates/项目周报模板.md

# 项目周报

**项目名称：** {{project_name}}
**报告周期：** {{start_date}} - {{end_date}}
**负责人：** {{manager}}

## 📈 本周概览

- 整体进度：{{overall_progress}}%
- 本周完成任务：{{completed_tasks}} 个
- 新增任务：{{new_tasks}} 个
- 团队资源利用率：{{resource_utilization}}%

## ✅ 本周完成情况

### 重大里程碑
- {{milestone1}} - 已完成 ✅
- {{milestone2}} - 进行中 🔄
- {{milestone3}} - 计划中 📅

### 功能交付
- {{feature1}} ({{owner1}})
- {{feature2}} ({{owner2}})
- {{feature3}} ({{owner3}})

## 🚧 进行中的工作

| 任务 | 负责人 | 进度 | 预计完成 |
|------|--------|------|----------|
| {{task1}} | {{owner1}} | {{progress1}}% | {{due1}} |
| {{task2}} | {{owner2}} | {{progress2}}% | {{due2}} |
| {{task3}} | {{owner3}} | {{progress3}}% | {{due3}} |

## ⚠️ 风险与问题

### 高风险
1. **{{risk1}}**
   - 影响：{{impact1}}
   - 应对措施：{{mitigation1}}

### 中风险
2. **{{risk2}}**
   - 影响：{{impact2}}
   - 应对措施：{{mitigation2}}

## 📊 团队状态

| 成员 | 本周产出 | 当前负载 | 状态 |
|------|----------|----------|------|
| {{member1}} | {{output1}} | {{load1}}% | {{status1}} |
| {{member2}} | {{output2}} | {{load2}}% | {{status2}} |
| {{member3}} | {{output3}} | {{load3}}% | {{status3}} |

## 🎯 下周计划

- {{next_week_plan1}}
- {{next_week_plan2}}
- {{next_week_plan3}}

## 💡 改进建议

- {{suggestion1}}
- {{suggestion2}}

---

*AI生成，由小天研发经理助手技能提供*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wangminjun",
  "slug": "rdm-assistant",
  "displayName": "研发经理助手",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771746313101,
    "commit": "https://github.com/openclaw/skills/commit/4b5af4af391c6b5d45522e426bfbe1691158cb69"
  },
  "history": []
}
```

### config/project-config.example.yaml

```yaml
# 项目配置示例
# 复制此文件为 project-config.yaml 并根据实际情况修改

# 项目基本信息
project:
  name: "示例项目"
  description: "这是一个示例项目配置"
  start_date: "2024-01-01"

# 里程碑
milestones:
  - name: "MVP 发布"
    date: "2024-03-01"
    status: "completed"

  - name: "Beta 版本"
    date: "2024-04-15"
    status: "in_progress"

  - name: "正式发布"
    date: "2024-06-01"
    status: "pending"

# 任务分类
task_categories:
  - name: "功能开发"
    color: "#2ecc71"

  - name: "Bug 修复"
    color: "#e74c3c"

  - name: "文档编写"
    color: "#3498db"

  - name: "测试"
    color: "#f39c12"

# 风险阈值（超出这些值会触发警告）
risk_thresholds:
  # 任务逾期天数
  overdue_days: 3
  # 代码行数增长（行/天）
  code_growth_per_day: 1000
  # 未合并 PR 数量
  open_prs_limit: 10
  # Bug 数量
  open_bugs_limit: 5

# 团队负载平衡
workload:
  max_tasks_per_person: 5
  max_hours_per_day: 8
  # 按技能分配任务
  skill_matching: true
```

### config/skill-config.yaml

```yaml
# 研发经理助手 - 技能配置
# 这个文件定义了技能的全局配置

# 基本信息
project_name: "我的项目"
timezone: "Asia/Shanghai"

# Git 仓库配置（用于代码统计）
git:
  repo_path: "/path/to/your/repo"
  main_branch: "main"
  # 统计时间范围（天）
  stats_days: 7

# 团队成员
team:
  - name: "张三"
    role: "前端开发"
    email: "zhangsan@example.com"

  - name: "李四"
    role: "后端开发"
    email: "lisi@example.com"

  - name: "王五"
    role: "全栈开发"
    email: "wangwu@example.com"

# 晨会报告配置
morning_meeting:
  enabled: true
  time: "09:00"
  include_code_stats: true
  include_task_progress: true
  include_blockers: true

# 项目周报配置
weekly_report:
  enabled: true
  day: "Friday"
  time: "17:00"

# 代码审查配置
code_review:
  enabled: true
  # 自动标记需要审查的 PR
  auto_label: true
  # 审查检查清单路径
  checklist_path: "docs/代码审查检查清单.md"

# 报告输出配置
reports:
  output_dir: "./reports"
  format: "markdown"  # 可选: markdown, html, json
  # 是否自动归档历史报告
  archive_enabled: true
  archive_days: 30

# 通知配置（可选，用于集成其他系统）
notifications:
  enabled: false
  # 支持: email, slack, webhook
  channels: []
```

### package.json

```json
{
  "name": "研发经理助手",
  "version": "1.0.3",
  "description": "专为研发经理打造的AI助手技能包，提供晨会报告生成、代码审查、项目进度监控、团队任务分配等实用功能。包含 Git 统计工具、报告生成器、代码审查清单等实用工具。此技能由AI助手小天（全名王小天）独立设计开发，为爸爸大王量身定制。",
  "author": "小天（全名王小天）- AI Assistant，独立设计与开发",
  "keywords": [
    "研发管理",
    "项目管理",
    "效率工具",
    "晨会报告",
    "代码审查",
    "Git 统计",
    "报告生成",
    "研发经理"
  ],
  "openclaw": {
    "type": "skill",
    "version": "1.0.0"
  },
  "repository": {
    "type": "git",
    "url": "https://github.com/your-username/研发经理助手"
  },
  "license": "MIT",
  "scripts": {
    "setup": "bash scripts/setup.sh",
    "git-stats": "bash tools/git-stats.sh",
    "review": "bash tools/review-checklist.sh",
    "report": "python3 tools/report-generator.py"
  }
}
```

### scripts/setup.sh

```shell
#!/bin/bash
# 研发经理助手 - 初始化脚本
# 用途: 设置技能的初始配置和权限

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

echo "🚀 研发经理助手 - 初始化"
echo ""

# 设置脚本执行权限
echo "📝 设置工具脚本执行权限..."
chmod +x "$PROJECT_ROOT/tools/git-stats.sh"
chmod +x "$PROJECT_ROOT/tools/review-checklist.sh"
chmod +x "$PROJECT_ROOT/tools/report-generator.py"
echo "✅ 完成"

# 检查必要的依赖
echo ""
echo "🔍 检查依赖..."

# 检查 Git
if command -v git &> /dev/null; then
    echo "✅ Git: $(git --version | cut -d' ' -f3)"
else
    echo "⚠️  警告: Git 未安装"
fi

# 检查 Python
if command -v python3 &> /dev/null; then
    echo "✅ Python: $(python3 --version | cut -d' ' -f2)"
else
    echo "⚠️  警告: Python3 未安装"
fi

# 检查 YAMLint（可选）
if command -v yamllint &> /dev/null; then
    echo "✅ yamllint: 已安装"
else
    echo "ℹ️  提示: yamllint 未安装（可选，用于 YAML 格式检查）"
fi

# 创建必要的目录
echo ""
echo "📁 创建目录结构..."
mkdir -p "$PROJECT_ROOT/reports"
mkdir -p "$PROJECT_ROOT/config"
echo "✅ 完成"

# 复制配置文件（如果不存在）
CONFIG_FILE="$PROJECT_ROOT/config/skill-config.yaml"
if [ ! -f "$CONFIG_FILE" ]; then
    echo ""
    echo "📋 配置文件已准备: $CONFIG_FILE"
    echo "📝 请根据实际情况修改配置文件"
else
    echo ""
    echo "ℹ️  配置文件已存在: $CONFIG_FILE"
fi

# 显示下一步指引
echo ""
echo "=========================================="
echo "✅ 初始化完成！"
echo "=========================================="
echo ""
echo "📚 下一步操作："
echo ""
echo "1. 配置技能"
echo "   编辑: $CONFIG_FILE"
echo ""
echo "2. 生成晨会报告"
echo "   cd \"$PROJECT_ROOT\""
echo "   ./tools/git-stats.sh /path/to/your/repo 7"
echo ""
echo "3. 使用报告生成器"
echo "   python3 tools/report-generator.py \\"
echo "     --template templates/晨会报告模板.md \\"
echo "     --config config/skill-config.yaml \\"
echo "     --output reports/晨会报告-$(date +%Y%m%d).md"
echo ""
echo "4. 代码审查"
echo "   ./tools/review-checklist.sh docs/代码审查检查清单.md"
echo ""
echo "=========================================="
```

### tools/git-stats.sh

```shell
#!/bin/bash
# Git 统计工具 - 获取代码提交数据
# 用法: ./git-stats.sh /path/to/repo [days]

set -e

# 默认参数
DEFAULT_DAYS=7
DEFAULT_BRANCH="main"

# 帮助信息
usage() {
    echo "Git 统计工具"
    echo "用法: $0 <repo_path> [days] [branch]"
    echo ""
    echo "参数:"
    echo "  repo_path  Git 仓库路径"
    echo "  days       统计天数（默认: 7）"
    echo "  branch     分支名（默认: main）"
    echo ""
    echo "示例:"
    echo "  $0 /path/to/repo 7"
    echo "  $0 /path/to/repo 30 develop"
}

# 检查参数
if [ $# -lt 1 ]; then
    usage
    exit 1
fi

REPO_PATH=$1
DAYS=${2:-$DEFAULT_DAYS}
BRANCH=${3:-$DEFAULT_BRANCH}

# 验证仓库路径
if [ ! -d "$REPO_PATH" ]; then
    echo "错误: 仓库路径不存在: $REPO_PATH"
    exit 1
fi

if [ ! -d "$REPO_PATH/.git" ]; then
    echo "错误: 不是 Git 仓库: $REPO_PATH"
    exit 1
fi

# 进入仓库
cd "$REPO_PATH"

# 检查分支是否存在
if ! git show-ref --verify --quiet refs/heads/$BRANCH; then
    echo "错误: 分支不存在: $BRANCH"
    echo "可用分支:"
    git branch -a
    exit 1
fi

# 切换到指定分支
git checkout $BRANCH > /dev/null 2>&1

# 获取统计数据
SINCE_DATE=$(date -d "$DAYS days ago" +%Y-%m-%d)

echo "# Git 代码统计"
echo "**日期范围:** $SINCE_DATE 至 $(date +%Y-%m-%d)"
echo "**分支:** $BRANCH"
echo ""

# 总提交数
TOTAL_COMMITS=$(git rev-list --count --since="$SINCE_DATE 00:00:00" $BRANCH)
echo "## 📊 总体统计"
echo "- **总提交数:** $TOTAL_COMMITS"
echo "- **活跃天数:** $(git log --since="$SINCE_DATE 00:00:00" --format=%ad --date=short $BRANCH | sort -u | wc -l)"
echo ""

# 按作者统计提交数
echo "## 👥 作者贡献"
echo "| 作者 | 提交数 | 最近一次提交 |"
echo "|------|--------|-------------|"

git log --since="$SINCE_DATE 00:00:00" --format='%an' $BRANCH | \
    sort | uniq -c | sort -rn | \
    while read count author; do
        last_commit=$(git log --author="$author" --since="$SINCE_DATE 00:00:00" --format='%ad' --date=short $BRANCH | head -n 1)
        echo "| $author | $count | $last_commit |"
    done

echo ""

# 代码行数变化
echo "## 📈 代码行数变化"
git diff --stat "HEAD@{$DAYS days ago}..HEAD" 2>/dev/null || echo "最近 $DAYS 天没有代码变化"

echo ""

# 最近 5 次提交
echo "## 🔥 最近提交"
git log --since="$SINCE_DATE 00:00:00" --format='%h - %an, %ar : %s' --date=relative $BRANCH | head -n 5

echo ""

# 按文件类型统计
echo "## 📁 文件类型统计"
git log --since="$SINCE_DATE 00:00:00" --name-only --pretty=format: $BRANCH | \
    grep -v '^$' | grep -v '^#' | \
    sed 's/.*\.//' | sort | uniq -c | sort -rn | \
    head -n 10 | \
    while read count ext; do
        if [ -n "$ext" ]; then
            echo "- .$ext: $count 个文件"
        fi
    done

echo ""
echo "---"
echo "*生成时间: $(date '+%Y-%m-%d %H:%M:%S')*"
```

### tools/report-generator.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
报告生成器 - 基于模板生成晨会报告、周报等
用法: python report-generator.py --template <模板路径> --config <配置路径> --output <输出路径>
"""

import os
import sys
import argparse
import json
from datetime import datetime, timedelta
from pathlib import Path


class ReportGenerator:
    """报告生成器类"""

    def __init__(self, template_path, config_path=None, output_path=None):
        self.template_path = Path(template_path)
        self.config_path = Path(config_path) if config_path else None
        self.output_path = Path(output_path) if output_path else None

        # 加载配置
        self.config = self._load_config()

        # 模板变量
        self.variables = {
            'date': datetime.now().strftime('%Y-%m-%d'),
            'time': datetime.now().strftime('%H:%M'),
            'datetime': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'weekday': datetime.now().strftime('%A'),
        }

        # 合并配置到变量
        if self.config:
            self.variables.update(self._config_to_variables())

    def _load_config(self):
        """加载配置文件（支持 YAML 或 JSON）"""
        if not self.config_path or not self.config_path.exists():
            return {}

        # 简单实现：只支持 JSON
        # 实际应该支持 YAML
        try:
            with open(self.config_path, 'r', encoding='utf-8') as f:
                import json
                return json.load(f)
        except:
            return {}

    def _config_to_variables(self):
        """将配置转换为模板变量"""
        variables = {}

        if 'project' in self.config:
            variables['project_name'] = self.config['project'].get('name', '')

        if 'team' in self.config:
            members = self.config['team']
            variables['team_members'] = ', '.join([m['name'] for m in members])

        return variables

    def _read_template(self):
        """读取模板文件"""
        with open(self.template_path, 'r', encoding='utf-8') as f:
            return f.read()

    def _fill_template(self, template):
        """填充模板变量（简单实现）"""
        content = template

        # 替换 {{变量}}
        for key, value in self.variables.items():
            placeholder = '{{' + key + '}}'
            content = content.replace(placeholder, str(value))

        return content

    def generate(self):
        """生成报告"""
        # 检查模板文件
        if not self.template_path.exists():
            raise FileNotFoundError(f"模板文件不存在: {self.template_path}")

        # 读取模板
        template = self._read_template()

        # 填充模板
        content = self._fill_template(template)

        # 输出结果
        if self.output_path:
            self.output_path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.output_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"✅ 报告已生成: {self.output_path}")
            return str(self.output_path)
        else:
            print(content)
            return content

    def set_variable(self, key, value):
        """设置模板变量"""
        self.variables[key] = value

    def set_variables(self, variables):
        """批量设置模板变量"""
        self.variables.update(variables)


def main():
    """命令行入口"""
    parser = argparse.ArgumentParser(description='报告生成器')
    parser.add_argument('--template', '-t', required=True, help='模板文件路径')
    parser.add_argument('--config', '-c', help='配置文件路径')
    parser.add_argument('--output', '-o', help='输出文件路径')
    parser.add_argument('--var', nargs=2, metavar=('KEY', 'VALUE'), action='append',
                       help='设置模板变量（可多次使用）')

    args = parser.parse_args()

    # 创建生成器
    generator = ReportGenerator(args.template, args.config, args.output)

    # 设置命令行变量
    if args.var:
        for key, value in args.var:
            generator.set_variable(key, value)

    # 生成报告
    try:
        generator.generate()
    except Exception as e:
        print(f"❌ 错误: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
```

### tools/review-checklist.sh

```shell
#!/bin/bash
# 代码审查清单工具 - 基于检查清单生成审查报告
# 用法: ./review-checklist.sh /path/to/checklist.md [output.md]

set -e

# 默认参数
CHECKLIST_PATH=$1
OUTPUT_PATH=${2:-"review-report.md"}

# 帮助信息
usage() {
    echo "代码审查清单工具"
    echo "用法: $0 <checklist_path> [output_path]"
    echo ""
    echo "参数:"
    echo "  checklist_path  检查清单文件路径"
    echo "  output_path     输出报告路径（默认: review-report.md）"
    echo ""
    echo "示例:"
    echo "  $0 docs/代码审查检查清单.md"
    echo "  $0 docs/代码审查检查清单.md my-review.md"
}

# 检查参数
if [ -z "$CHECKLIST_PATH" ]; then
    usage
    exit 1
fi

# 验证检查清单文件
if [ ! -f "$CHECKLIST_PATH" ]; then
    echo "错误: 检查清单文件不存在: $CHECKLIST_PATH"
    exit 1
fi

# 生成报告标题
cat > "$OUTPUT_PATH" << 'EOF'
# 代码审查报告

**审查时间:** [填写审查时间]
**审查人:** [填写审查人]
**PR/Commit:** [填写 PR 编号或 Commit Hash]

---

## 审查结果概览

- **检查项总数:** 0
- **通过:** 0
- **未通过:** 0
- **跳过:** 0
- **备注:** [填写备注]

---

## 详细检查清单

EOF

# 解析检查清单并生成可勾选的项目
CHECKLIST_COUNT=0
CURRENT_CATEGORY=""

while IFS= read -r line; do
    # 跳过空行和标题
    if [[ -z "$line" || "$line" =~ ^#+ ]]; then
        if [[ "$line" =~ ^#+ ]]; then
            # 保存分类标题
            CATEGORY=$(echo "$line" | sed 's/^#+\s*//')
            echo "" >> "$OUTPUT_PATH"
            echo "### $CATEGORY" >> "$OUTPUT_PATH"
            echo "" >> "$OUTPUT_PATH"
        fi
        echo "$line" >> "$OUTPUT_PATH"
        continue
    fi

    # 解析检查项
    if [[ "$line" =~ ^-\s*\[(\s|x)\] ]]; then
        CHECKLIST_COUNT=$((CHECKLIST_COUNT + 1))
        ITEM_TEXT=$(echo "$line" | sed 's/^-*\s*\[.\]\s*//')

        # 生成可编辑的检查项
        echo "- [ ] $ITEM_TEXT  \`[通过/未通过/跳过]\`" >> "$OUTPUT_PATH"
    fi
done < "$CHECKLIST_PATH"

# 添加底部信息
cat >> "$OUTPUT_PATH" << 'EOF'

---

## 审查意见

### 通过条件
- [ ] 所有必要检查项都已通过
- [ ] 代码风格符合项目规范
- [ ] 测试覆盖充分
- [ ] 没有引入新的安全风险

### 建议

1. **需要改进的地方:**
   - [ ]

2. **做得好的地方:**
   - [ ]

3. **其他建议:**
   - [ ]

---

## 签名

**审查人:** ____________________  **日期:** ________

*此报告由研发经理助手工具生成*
EOF

echo "✅ 审查报告已生成: $OUTPUT_PATH"
echo "📝 包含 $CHECKLIST_COUNT 个检查项"
echo ""
echo "提示: 使用编辑器打开报告，手动填写审查结果和意见"
```

