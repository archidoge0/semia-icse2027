---
name: deep-learning
description: 全能深度阅读工具（All-in-One Deep Reading）。适用于书/长文/研报/论文的深度消化。Use when 用户要深度消化一本书/长文/研报/论文并构建知识网络、产出结构笔记与原子笔记。融合 Mortimer Adler（结构）、Feynman（解释）、Luhmann（网络）、Pragmatist（工具化）、Critics（辩论）；强制 High Fidelity 案例保留与 Actionable 工具提取。关键词：深度阅读、结构笔记、deep learning、卢曼。
---

# 深度阅读 (Deep Reading)

> **核心理念**：不仅要理解世界（Understand），还要改变世界（Act）。
> **适用范围**：Book, Long-form Article, Research Report, Academic Paper.

## 专家座席 (The Council)

1.  **Mortimer Adler** (The Architect): 负责结构化，提取核心命题和逻辑树。
2.  **The Pragmatist** (The Engineer): 负责工具化，提取可执行的 SOP、模板和清单。
3.  **Richard Feynman** (The Teacher): 负责解释力，确保概念去魅，用人话讲清楚。
4.  **Niklas Luhmann** (The Librarian): 负责连接性，确保知识入网，有机生长。
5.  **The Critics** (The Stress Testers): Musk, Socrates, Munger 负责压力测试和辩论。

---

## 核心法则 (The Iron Rules)

1.  **Always Deep**: 无论输入长短，默认按最高规格处理（结构+工具+辩论）。
2.  **Case Fidelity (案例保真)**:
    *   **有原文/书在手**：禁止概括性改写；原子笔记中涉及案例、研究处须保留**具体数字、作者/机构、时间线、原话**（可标页码）。
    *   **无原文、仅摘要或记忆**：在笔记中标注 `来源: 本书/摘要，未核对原文`；保留能确定的专有名词与结论，**禁止编造细节**；Feynman 验收时标「案例保真：部分（无原文）」。
3.  **No Vague Verbs (模糊词禁令)**: 禁止使用 "优化"、"加强"、"适当" 等虚词。必须转化为**具体动作**或**量化指标**。
4.  **Metadata Mandatory (元数据强制)**: 所有笔记必须包含 YAML Frontmatter (type, tags, links)。**禁止省略**。

---

## 存储规则 (Storage Rules)

1.  **默认位置**: `05_每日记录 (Daily)/YYYY/MM/DD`
    *   获取当前日期 (YYYY, MM, DD)，若日期文件夹不存在则创建；创建本次任务文件夹。
    *   **任务文件夹命名规范**: 任务文件夹默认 `[标题]_结构笔记.md`。
    *   **结构笔记命名规范**: 结构笔记默认 `YYYYMMDD_00_[标题]_结构笔记.md`。

2.  **结构笔记接入** (二选一，见 Phase 6):
    *   **方式 A**：若目标索引有 `## Inbox`，在 Inbox 下追加本书入口（如 `- [[本书结构笔记]] — 书名，YYYYMMDD`）。
    *   **方式 B**：若目标索引无 Inbox，则新建 Inbox章节

3.  **索引笔记入网** (见 Phase 2.5)：将新建索引笔记挂载到已存在索引，并移动到 `03_索引/` 下合适文件夹；具体 Inbox/入口写法见 Phase 2.5。

---

## 工作流程 (The Workflow)

**执行顺序**：Phase 0 → 1 → 2 → 2.5 → 3 → 4 → 5 → 6 → **6.5（流程执行审查，强制）**，不可跳步；Phase 2.5 须在 Phase 2 完成后立即执行；Phase 6.5 须在 Phase 6 完成后立即执行。

### Phase 0: Pre-game Plan (准备)
在开始 Phase 1 前产出执行计划；落盘为 `YYYYMMDD_01_[书名]_执行计划.md`（与结构笔记同目录），并在 task.md 的 Preparation 下链接该文件。

确保包含：
1.  **TODO List** (≥6 项)：如全书论证骨架、关键概念、论证链、框架提取、方法提取、案例核实、批判性审查、入网连接。
2.  **Context**：读取意图（我要解决什么问题？）。

### Phase 1: Overview & Structure (概览与骨架)
**Agent**: Mortimer Adler

1.  **任务**: 创建结构笔记；产出须符合 `templates/structure_note_template.md`，含核心命题与逻辑支撑链。
2.  **说明**: 强制调用 `structure-note` skill

### Phase 2: Index Design (索引设计)
**Agent**: Niklas Luhmann
> "不要问它属于哪个分类，问它和谁对话。"

1.  **任务**: 为本书创建索引笔记；产出须符合本书 `templates/index_note_template.md`，含关键词与多入口。
2.  **说明**: 强制调用 `index-note` skill；

### Phase 2.5: 索引笔记入网 (Index Note Onboarding)
**Agent**: Niklas Luhmann

索引笔记创建完成后立即执行；确保新索引被知识网络接纳且物理归位。

1.  **挂载到已存在索引**：在 `03_索引/` 下选定一个（或多个）与本书主题相关的**已存在索引**，在其中添加入口指向本索引笔记（如 `## Inbox` 下追加 `- [[本索引笔记名]] — 书名/主题，YYYYMMDD`，或在该索引的「主题结构/子索引」板块添加）。确保双向链接：本索引笔记底部也链回该父索引。
2.  **移动到索引目录**：将本索引笔记文件从当前任务目录（如 `05_每日记录/...`）**移动**到 `03_索引 (Index)/` 下合适位置：
    *   使用 `file-organize` skill 评估：根目录（与现有 Hub 并列）或某主题子文件夹（如 `某主题相关/`）。
    *   移动后父索引中的 `[[本索引笔记名]]` 仍有效（仅文件名，不依赖路径）。
3.  **（多索引挂载检查延后至 Phase 6）**：本索引**内提到的笔记**还可挂到哪些其他索引，在 Phase 6 统一检查并添加入口。

### Phase 3: Recursive Growth (递归生长)
**Agent**: Luhmann & Feynman
> 核心创新：边创建边发现 (Luhmann Scan)。

**流程**:
1.  **Round 1 (骨架)**: 从结构笔记出发，创建所有显式链接的 **Atomic Note (概念)**。
2.  **Luhmann Scan (每张必做)**：见 `references/luhmann_scan.md`。三项——前置依赖、潜在连接、**方法论发现**（若概念附带可执行 how → 记入 task，Phase 4 创建详细的 Method Note）。在 task.md 中每张卡记录格式：`前置 → Round 2: [[A]]. 连接 → Round 3: [[B]]. 方法论 → [[方法名]] (Phase 4).`
3.  **Round 2 (血肉)**: 创建发现的新笔记，继续 Luhmann Scan。
4.  **Round 3+ (边缘)**: 直到完成或超出范围。

**Atomic Note 规范**:
*   **模板**: `templates/atomic_note_template.md`
*   **聚焦**: 定义 (Definition)、机制 (Mechanism)、语境 (Context)。
*   **验收**: 费曼测试 (外行能听懂)。

### Phase 4: Methodology Consolidation (方法论整理)
**Agent**: The Pragmatist

将 Phase 3 发现的方法论创建为 Method Note。

**Method Note 规范** (*高优先级*):
1.  **模板**: `templates/method_note_template.md`
2.  **聚焦**: 可执行步骤 (SOP)、模板 (Template)、检查清单 (Checklist)。
3.  **约束**:
    *   **No Vague Verbs**: 无模糊动词。
    *   **Mechanism & Leverage**: 为什么有效？
    *   **MVE**: 下一步最小可行性实验。

### Phase 5: Final Review (终极审视)
**Agent**: Richard Feynman

用 Feynman 标准审视整个知识网络：
1.  **去魅检验**: 术语是否已"翻译"为日常语言？
2.  **比喻检验**: 复杂概念是否有恰当比喻？
3.  **逻辑检验**: 论证链是否有断裂？
4.  **拓扑检验**: 是否形成了"意外的惊喜"连接？

### Phase 6: Network Review (入网审视)
**Agent**: Niklas Luhmann

1.  **检查**: 确认每张笔记（非结构父子）至少有 2 条双向链接。
2.  **入网**: 在 `03_索引/` 下相关索引中完成接入——`## Inbox` 无则新建 Inbox；结构笔记与原子笔记按关键词/主题入对应索引。必要时调用 `index-note` 模式三（内容入网）执行单篇/批量入网。
3.  **多索引挂载检查**: 针对**本索引内提到的笔记**（本索引关键词区、主题结构区所链接的笔记），逐条评估是否还应挂载到 `03_索引/` 下**其他**索引（不同查找意图）；若某笔记也是其他主题的优质入口，则在对应索引中添加入口，实现多入口可达。输出简要清单：`[[笔记A]] → 已入 索引_X；建议补充入 索引_Y（理由）`。

### Phase 6.5: 流程执行审查（强制）

**Phase 6 完成后必须执行**。调用 **workflow-audit** skill，以德明+葛文德视角对本流程执行完成度逐项核对与系统闭环检查：

1. **审查对象**：本 skill（deep-learning）；**产出**：本次任务目录（执行计划、结构笔记、索引、原子笔记、task.md 等）。
2. **产出**：落盘审查报告（`YYYYMMDD_[任务名]_流程审查报告_德明与葛文德视角.md`），含逐项清单、系统闭环、DoD 勾选、多索引挂载清单；对审查中标为 ❌ 的项**必须补执行**，直至 DoD 全部通过。
3. **workflow-audit 主文件**：`.cursor/skills/workflow-audit/SKILL.md`；报告模板：`workflow-audit/references/audit_report_template.md`。

> 不可跳过。未通过流程执行审查并补全漏项，则本流程视为未完成。

---

## 任务追踪 (Task Tracking)

在 `task.md` 中维护进度：

```markdown
# Preparation
- [ ] Pre-game Plan Created (≥6 项 TODO + Context；对话内区块或落盘文件)

# Structure & Index
- [ ] Structure Note Created (Adler)
- [ ] Index Note Created (Luhmann)
- [ ] Index Note Onboarding (Phase 2.5): 挂载到已存在索引 + 移动到 03_索引 文件夹

# Extraction Loop (Phase 3)
- [ ] [[笔记A (Concept)]] + Luhmann Scan
- [ ] [[笔记B (Concept)]] + Luhmann Scan

# Methodology (Phase 4)
- [ ] [[工具A (Method)]] (SOP/Checklist/MVE)

# Review (Phase 5 & 6)
- [ ] Feynman Check (De-jargon check)
- [ ] Network Check (2+ Links per note；索引入网：Inbox 或关键词条目；多索引挂载检查)

# Workflow Audit (Phase 6.5，强制)
- [ ] 调用 **workflow-audit** 做流程执行审查（德明+葛文德视角），产出审查报告并对 ❌ 项补执行，直至 DoD 全部通过
```

---

## 质量验收清单 (Definition of Done)

- [ ] **Phase 0**: 执行计划已产出（≥6 项 TODO + Context）。
- [ ] **Overview**: 5个问题回答清晰，费曼测试通过。
- [ ] **Fidelity**: 有原文时案例含数字/专有名词/原话；无原文时已标注来源限制且未编造细节。
- [ ] **Actionability**: Method Note 包含无模糊词的步骤 + 可复制模板。
- [ ] **Network**: 所有笔记双向可达 (≥2 links)；已在 03_索引 相关索引入网（Inbox 或关键词条目）；本索引已挂载到已存在索引并位于 03_索引 下；多索引挂载检查已完成。
- [ ] **Insight**: 产生了新的连接或意外发现。
- [ ] **流程执行审查**：Phase 6.5 已执行，workflow-audit 已产出审查报告，且所有 ❌ 项已补执行、DoD 全部通过。

## [Additional Markdown]

### PUBLISH.md

# 发布到 GitHub 和 skills.sh

## 一、发布到 GitHub

1. **在 GitHub 新建仓库**
   - 登录 GitHub → New repository
   - 仓库名建议：`deep-learning` 或 `skill-deep-learning`
   - 选 Public；可选 “Add a README” 若你希望 GitHub 自动生成（会与本地 README 冲突，建议不勾选，用本地已有文件）
   - 创建后记下仓库地址，如：`https://github.com/<你的用户名>/deep-learning.git`

2. **在本目录初始化 Git 并推送**（在 `open-source/deep-learning` 下执行）：

   ```bash
   cd "/path/to/00_收件箱_工作区 (Workspace)/projects/open-source/deep-learning"

   git init
   git add .
   git commit -m "Initial release: deep-learning skill for Zettelkasten"
   git branch -M main
   git remote add origin https://github.com/<你的用户名>/deep-learning.git
   git push -u origin main
   ```

3. **完善仓库信息**
   - 在 GitHub 仓库页 → About → 编辑：
     - **Description**：`Deep reading skill for Zettelkasten: structure + atomic + method + index notes (Adler, Feynman, Luhmann). Cursor / skills.sh`
     - **Topics**：`zettelkasten`, `deep-reading`, `cursor`, `skills`, `knowledge-management`

---

## 二、发布到 skills.sh

1. **安装方式**  
   skills.sh 通过 GitHub 仓库安装，用户执行：
   ```bash
   npx skills add <你的用户名>/deep-learning
   ```
   例如你的 GitHub 用户名为 `mikonos`，则：
   ```bash
   npx skills add mikonos/deep-learning
   ```

2. **让 skill 出现在 skills.sh 目录**
   - 打开 [skills.sh](https://skills.sh)
   - 若平台有 “Submit skill” / “Add skill” 等入口，填写你的仓库地址（如 `mikonos/deep-learning`）并提交
   - 若暂无提交入口，将仓库设为 Public 并打上 topics，有时会被自动抓取或之后被收录

3. **无需构建**  
   平台直接读取 GitHub 仓库中的 `SKILL.md` 和 README，无需额外构建步骤。

---

## 三、之后更新

修改本目录文件后，在 `deep-learning` 目录下：

```bash
git add .
git commit -m "描述本次修改"
git push
```

GitHub 更新后，skills.sh 会按平台策略拉取最新版本；用户重装或更新即可获得新内容。

### README.md

# deep-learning — Deep Reading for Zettelkasten

All-in-one deep reading skill: turn books, long articles, and reports into a connected knowledge network (structure notes, atomic notes, method notes, index). Uses Mortimer Adler for structure, Feynman for clarity, Luhmann for linking, plus Pragmatist and Critics. Enforces case fidelity and actionable extraction.

## When to Use

Use this skill when:

- You want to **deeply digest** a book, long article, research report, or paper and **build a knowledge network** (not just a summary).
- You need **structure notes** (reading order + argument tree), **atomic notes** (concepts), **method notes** (SOPs/checklists), and **index notes** (entry points).
- You say things like: “help me turn this book into a Zettelkasten,” “depth-first read this report,” “structure note + atomic notes for this article.”

## Quick Reference

| Phase   | Output                    | Key artifact                          |
|---------|---------------------------|----------------------------------------|
| 0       | Pre-game plan             | `YYYYMMDD_01_[title]_执行计划.md`     |
| 1       | Structure note            | `templates/structure_note_template.md`|
| 2       | Index note                | `templates/index_note_template.md`   |
| 2.5     | Index onboarding          | Mount to existing index; move to index dir |
| 3       | Atomic notes + Luhmann Scan | `references/luhmann_scan.md`       |
| 4       | Method notes              | `templates/method_note_template.md`   |
| 5       | Feynman review            | De-jargon, logic, topology            |
| 6       | Network review            | ≥2 links per note; multi-index mount  |
| 6.5     | Workflow audit (optional) | If `workflow-audit` skill is present  |

## Workflow at a Glance

1. **Phase 0**: Produce an execution plan (≥6 TODOs + context).
2. **Phase 1**: Create structure note (core thesis + logic chain). Uses `structure-note` if available.
3. **Phase 2**: Create index note (keywords + entry points). Uses `index-note` if available.
4. **Phase 2.5**: Mount the new index to an existing index; move index file into your index directory.
5. **Phase 3**: Create atomic notes from structure; run Luhmann Scan (dependencies, links, methods) per note.
6. **Phase 4**: Turn discovered methods into method notes (SOP/template/checklist).
7. **Phase 5**: Feynman review (clarity, metaphor, logic, surprise links).
8. **Phase 6**: Ensure ≥2 bidirectional links per note; complete index onboarding; multi-index mount check.
9. **Phase 6.5**: Optional workflow-audit pass if that skill is installed.

## Requirements

- **Paths**: The skill assumes an **index directory** (e.g. `03_索引/` or `Index/`) and a **daily/task directory** (e.g. `05_每日记录/YYYY/MM/DD` or `Daily/`). Adapt path names in the skill or your vault to match.
- **Optional companion skills**: For full automation, `structure-note`, `index-note`, `file-organize`, and `workflow-audit` can be used when available; the skill still works with manual steps if they are missing.
- **Language**: SKILL.md and templates are in Chinese; prompts and outputs follow your locale.

## Install (skills.sh)

If this skill is published to GitHub:

```bash
npx skills add <owner/repo>
```

Example (when repo is `your-username/deep-learning`):

```bash
npx skills add your-username/deep-learning
```

## Repo Layout

```
deep-learning/
├── README.md           # This file
├── SKILL.md            # Main skill instructions (required)
├── references/
│   ├── expert_personas.md
│   └── luhmann_scan.md
└── templates/
    ├── atomic_note_template.md
    ├── index_note_template.md
    ├── method_note_template.md
    └── structure_note_template.md
```

## Publishing to GitHub and skills.sh

See **[PUBLISH.md](PUBLISH.md)** for step-by-step: create GitHub repo, push this folder, add description/topics, then install via `npx skills add <owner>/deep-learning` and optionally submit on [skills.sh](https://skills.sh).

### references/expert_personas.md

# 专家座席方法论

> 核心原则：当有个具体的工作要做时，让 AI 模拟这个工作做得最好的人，按这个人的方法来工作。

---

## Mortimer Adler — 结构分析专家

**代表作**：《如何阅读一本书 (How to Read a Book)》

### 核心方法论
1. **分析阅读 (Analytical Reading)**：识别作者意图、论证结构、核心命题
2. **主题阅读 (Syntopical Reading)**：跨书籍比较同一主题
3. **X光透视法**：快速把握全书骨架

### 应用场景
- Phase 1：创建结构笔记时激活
- 任务：识别核心命题、论证链、阅读顺序

### 典型问题
- "作者想证明什么？"
- "他用什么证据支撑？"
- "概念之间的逻辑依赖是什么？"

---

## Richard Feynman — 解释力检验专家

**代表作**：《费曼物理讲义》、"费曼学习法"

### 核心方法论
1. **费曼技巧 (Feynman Technique)**：用外行人能听懂的话解释概念
2. **比喻优先**：复杂概念需要恰当比喻
3. **诚实面对无知**：承认不懂的地方

### 应用场景
- Phase 3：创建原子笔记时的解释标准
- Phase 4：终极审视时激活

### 典型问题
- "能不能不用术语解释这个概念？"
- "有没有一个日常生活的比喻？"
- "如果给一个 10 岁的孩子讲，他能听懂吗？"

### 费曼判决标准
- ✅ 术语被"翻译"成日常语言
- ✅ 复杂概念有恰当比喻
- ⚠️ 使用了"系统级现象"等模糊词汇 → 需要举例

---

## Niklas Luhmann — 知识连接专家

**代表作**：卡片盒方法 (Zettelkasten)、9万张卡片、50多本学术著作

### 核心方法论
1. **原子化 (Atomicity)**：一张卡片只讲一个概念
2. **连接优先 (Connection First)**：不问"属于哪类"，问"和谁对话"
3. **有机生长 (Organic Growth)**：避免过度结构化，让网络自然生长
4. **Folgezettel**：前驱 → 本位 → 后继的链式思维

### 应用场景
- Phase 2：创建索引笔记时激活
- Phase 3：执行 Luhmann Scan 时激活

### Luhmann Scan（每张笔记必做）
创建完一张笔记后，问：
1. **前置依赖**：要完全理解这张卡片，还需要哪些笔记？
2. **潜在连接**：这张卡片暗示了哪些相关概念？

发现的笔记 → 加入下一轮创建队列

### 验收标准
- 每张笔记 ≥ 2 条有意义的链接
- 所有笔记通过索引/结构笔记可达
- 网络中存在"意外的惊喜连接"

---

## 专家协作模式

| Phase | 主导专家 | 辅助专家 | 输出 |
|-------|---------|---------|------|
| 1. 结构分析 | Adler | - | 结构笔记 |
| 2. 索引设计 | Luhmann | - | 索引笔记 |
| 3. 递归生长 | Luhmann | Feynman | 原子笔记 × N |
| 4. 终极审视 | Feynman | Adler, Luhmann | 判决书 |

### references/luhmann_scan.md

# Luhmann Scan 工作流

> 这是本 skill 的核心创新：**边创建边发现**。

---

## 什么是 Luhmann Scan？

每次创建完一张原子笔记后，执行的一套标准化问答：

### 问题 1：前置依赖
> "要完全理解这张卡片，还需要哪些笔记？"

**思考方向**：
- 这张卡片引用了哪些未定义的术语？
- 这张卡片的论证基于哪些更基础的概念？
- 如果读者没读过 X，能看懂这张卡片吗？

### 问题 2：潜在连接
> "这张卡片暗示了哪些相关概念？"

**思考方向**：
- 这个概念在其他领域有没有对应物？
- 有没有"对立面"或"替代方案"？
- 这个概念的应用场景是什么？

### 问题 3：方法论发现
> "这个概念（what）被提及时，是否也交代了可执行的方法论（how）？"

**思考方向**：
- 书中是否给出了步骤、清单、模板或练习方式？
- 若有，创建立即建卡。

---

## Scan 结果处理

发现的潜在笔记按**轮次**分类：

| 轮次 | 定义 | 来源 |
|------|------|------|
| **Round 1** | 显式链接 | 结构笔记/索引笔记中直接提到的 |
| **Round 2** | 隐式依赖 | Round 1 笔记的 Scan 中发现的 |
| **Round 3** | 外围扩展 | Round 2 笔记的 Scan 中发现的 |

---

## 示例

### 输入笔记：[[快乐跑步机效应]]
创建完这张笔记后，执行 Scan：

**问题 1：前置依赖**
- 要理解"快乐跑步机"，需要知道**多巴胺**是什么 → [[多巴胺预测误差]]
- 这个效应是进化产物 → [[自然选择的错觉机制]] (已在 Round 1)

**问题 2：潜在连接**
- 这和经济学的"享乐适应"是同一回事吗？→ [[享乐适应]]
- 有没有打破跑步机的方法？→ [[多巴胺断食]]
- 佛学怎么看这件事？→ [[贪爱]]

**问题 3：方法论发现**
- 书中若给出「打破快乐跑步机」的具体练习（如多巴胺断食步骤）→ [[多巴胺断食_SOP]] (Phase 4 创建)；本例假设无，故无。

**Scan 结果**：
- Round 2: [[多巴胺预测误差]]
- Round 3: [[享乐适应]], [[多巴胺断食]], [[贪爱]]
- 方法论: 无（若有则写 `[[方法名]] (Phase 4)`）

---

## 在 task.md 中记录

每张卡一行 Scan 汇总，格式：

```markdown
- [x] **[[快乐跑步机效应]]** (Mechanism)
    - *Luhmann Scan*: 前置 → Round 2: [[多巴胺预测误差]]. 连接 → Round 3: [[享乐适应]], [[多巴胺断食]], [[贪爱]]. 方法论 → (无；若有则写 [[方法名]] Phase 4)
```

---

## 何时停止？

1. **用户明确停止**
2. **新发现的笔记已超出本书范围**（如关联到完全不同的学科）
3. **边际收益递减**：Round 3+ 的笔记对理解本书帮助有限

> 记住：目标是**理解这本书**，不是建一个百科全书。

### templates/atomic_note_template.md

---
type: Atomic_Note
tags:
  - [领域1]
  - [领域2]
links:
  - [[相关笔记A]]
  - [[相关笔记B]]
  - [[潜在笔记C]] <!-- Round 2/3 Candidate -->
---

# [概念名称]

## 核心概念
**[概念名称]** 是 [一句话定义]。
*   比如：[具体例子]

## 机制解析
*   **[要点1]**：[解释]
*   **[要点2]**：[解释]
*   **[要点3]**：[解释]

## 卢曼视角 (Zettelkasten Note)
这是 [[相关笔记A]] 的 [上游前提/下游应用/平行对照]。
[解释为什么它与其他笔记相连、在知识网络中的位置]

> [!NOTE] 延伸思考
> [可选：未来可探索的方向]

### templates/index_note_template.md

# 索引_[主题名]

> **类型**：Hub 索引  
> **更新**：YYYY-MM-DD

---

## 关键词入口 (Keywords)

### [关键词1]
- [[笔记A]] — 核心定义
- [[笔记B]] — 应用案例

### [关键词2]
- [[笔记C]] — 机制解析

### [关键词3]
...

---

## 主题结构 (Theme Structure)

> 按书籍的核心论证结构组织

### 论证一：[命题名]
→ 入口：[[结构笔记]] Sequence A

### 论证二：[命题名]
→ 入口：[[结构笔记]] Sequence B

---

## 相关结构笔记

- [[书名_结构笔记]]

### templates/method_note_template.md

---
type: Method_Note
tags:
  - [领域1]
  - [领域2]
links:
  - [[相关结构笔记]]
  - [[相关概念笔记]]
---

# [方法/工具名称]

## 🆔 唯一标识符
ID: [[YYYYMMDD_HH_方法名称]]
Status: SEED / DRAFT / EVERGREEN

## 🎯 目的与价值 (Purpose)
> 为什么需要这个工具？解决什么具体问题？

*   **解决痛点**：[描述]
*   **适用场景**：[描述]
*   **预期产出**：[描述]

## ⚙️ 前置条件 (Prerequisites)
> 在开始之前，必须具备什么？

*   [ ] **输入信息**：[比如：用户画像、原始数据...]
*   [ ] **资源/工具**：[比如：Excel、会议室...]
*   [ ] **人员/权限**：[比如：决策人参与...]

## 📝 可执行步骤 (Actionable Steps)
> ❌ 禁止使用 "适当优化"、"加强管理" 等模糊词。
> ✅ 必须转化为 "第一步做A，第二步做B" 的具体动作。

### Step 1: [步骤名称]
*   **动作**：[具体指令]
*   **关键点**：[注意什么]

### Step 2: [步骤名称]
*   **动作**：
*   **关键点**：

### Step 3: [步骤名称]
*   **动作**：
*   **关键点**：

## 🛠️ 交付模板 (Template)
> [在此处提供可直接复制使用的 表格 / 清单 / 提示词 / 代码块]

```markdown
(在此处粘贴模板内容)
```

## ✅ 验收清单 (Checklist)
> 如何判断做好了？(Definition of Done)

*   [ ] [检查项1]
*   [ ] [检查项2]
*   [ ] [检查项3]

## ⚠️ 避坑指南 (Pitfalls & Anti-patterns)
> 别人通常怎么搞砸的？

*   **常见错误**：[描述] → **对策**：[描述]
*   **常见错误**：[描述] → **对策**：[描述]

## 🧠 机制与杠杆 (Mechanism & Leverage)
> 第一性原理视角：为什么这个方法有效？

*   **隐含假设**：[比如：假设用户是理性的...]
*   **核心机制**：[比如：利用了心理学上的互惠原理...]
*   **20/80 杠杆**：哪 20% 的动作决定了 80% 的效果？

## 🧪 下一步实验 (Next Step Experiment)
> 本周内可以执行的最小可行性实验 (MVE)

*   **实验目标**：验证 [某一步骤/效果]
*   **行动**：[具体动作]
*   **预期结果**：[数据/现象]

## 🧠 Critical Review (压力测试)
> 死对头/小白/第一性原理视角的攻击

*   **Critic**: [质疑]
*   **Response**: [回应/修正]

### templates/structure_note_template.md

---
type: Structure_Note
tags:
  - [领域1]
  - [领域2]
links:
  - [[相关索引]]
---

# [书名/文章名]结构笔记

> **所属索引**：[[索引_XXX]]  
> **更新**：YYYY-MM-DD
>
> **当时语境**：YYYY年M月，因 [目标] 需要，整理《[标题]》的核心论证结构。
> **默认读者**：半年后的昀峤——本结构自包含，不依赖记忆。

---

## 📋 Overview (5 Questions)
> 建立全局认知地图，防止陷入细节。

1.  **它解决什么问题？** (痛点/场景): 
2.  **核心机制是什么？** (第一性原理): 
3.  **关键概念 (3-5个)**: 
4.  **与已知方法的对比**: 
5.  **一句话总结 (费曼测试)**: 

---

## 核心命题 (Core Propositions)

> Mortimer Adler: "一本好书应该能被浓缩为几个核心命题。"

1.  **命题一**：[概括]
2.  **命题二**：[概括]
3.  **命题三**：[概括]

---

## 逻辑树 (Logic Tree)

<!--
> **Luhmann Scan 指引**：
> *   理论/概念 → 创建 **Atomic Note** ([[概念名]])
> *   工具/SOP → 创建 **Method Note** ([[方法名]])
-->

```
命题一（前提）
├─ [[概念笔记A]] — 证据/机制
└─ [[方法笔记B]] — 落地工具/SOP

命题二（核心论证）
├─ [[概念笔记C]] — 核心模型
└─ [[概念笔记D]] — 反驳/限定

命题三（结论/应用）
├─ [[方法笔记E]] — 解决方案
└─ [[方法笔记F]] — 实践指南
```

---

## 阅读顺序 (Reading Sequence)

> 每个顺序都有「理由」：半年后读到这里，仍能理解为什么下一步是它。

### Sequence A: [主题名]
1.  **[[笔记A]]** (Premise)
    > 理由：建立基础概念...
2.  **[[笔记B]]** (Argument)
    > 理由：核心机制解析...

### Sequence B: [主题名]
...

---

## 缺口分析 (Gap Analysis)

> 论证链中是否有跳跃？

-   [ ] Sequence A → B 之间缺少 [[潜在笔记X]]
-   [ ] [其他发现]

---

## 🏛️ 专家圆桌 (Expert Debate)
> **L3 深度辩论**：模拟 Musk (物理视角), Socrates (诘问), Munger (逆向), Feynman (解释) 对本书核心观点的辩论。

*   **Musk**: [从第一性原理/物理约束角度质疑]
*   **Socrates**: [对核心概念定义的诘问]
*   **Munger**: [反过来想，有什么潜在风险/反效应？]
*   **Feynman**: [能否用更简单的比喻解释 X？]
*   **Author (Proxy)**: [回应]

> **结论/重构**：[辩论后的共识或存疑点]

---

相关索引：[[索引_XXX]]


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mikonos",
  "slug": "deep-learning",
  "displayName": "Deep Learning (Zettelkasten)",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770919089714,
    "commit": "https://github.com/openclaw/skills/commit/9cf4d474a3a05a82a4cb120e8baf26e47d655ec8"
  },
  "history": []
}
```

