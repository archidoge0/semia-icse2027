---
name: three-minds
description: 三个能干活的 AI 分身协作系统。用 Claude Code 启动三个不同人设的 coding agent，共享同一个工作目录，多轮协作直到达成共识。适用于代码审查、方案评审、重构任务等需要多视角协作的场景。
version: 2.0.0
author: Enderfga
---

# Three Minds - 三个臭皮匠顶个诸葛亮

真正能干活的多 Agent 协作系统。不是纸上谈兵，而是真的能读文件、改代码、跑测试。

## 核心特性

- 🔧 **真正执行** - 每个 agent 都能读取文件、编写代码、运行测试
- 👥 **多视角协作** - 三个不同人设的 agent 互相审核
- ✅ **共识机制** - 全员 YES 才结束，确保质量
- 📁 **共享目录** - 在同一个项目上协作
- 📝 **完整记录** - 自动保存讨论和改动历史

## 使用方法

```bash
# 基础用法
three-minds "审查并改进这个项目的代码质量" --dir ./my-project

# 使用代码审查配置（安全+性能+质量三人组）
three-minds "审查 src/ 目录的所有代码" --config code-review --dir ./project

# 指定最大轮数
three-minds "重构这个模块" --dir ./module --max-rounds 5

# 保存结果到 JSON
three-minds "任务描述" --dir ./project --output result.json
```

## 触发词

- "三个臭皮匠"
- "three minds"
- "多 agent 协作"
- "让三个 agent 一起审查"
- "协作完成这个任务"

## 预设配置

### 默认配置 - 代码协作三人组
- 🏗️ **架构师** - 关注代码结构、设计模式、可扩展性
- ⚙️ **工程师** - 关注代码质量、错误处理、性能优化
- 🔍 **审核员** - 关注代码规范、潜在 bug、文档完整性

### code-review - 代码审查三人组
- 🛡️ **安全专家** - 关注安全漏洞、注入风险、权限问题
- ⚡ **性能工程师** - 关注算法复杂度、内存使用、查询优化
- ✅ **质量审查员** - 关注可读性、命名规范、测试覆盖

## 自定义配置

创建 JSON 配置文件：

```json
{
  "name": "我的三人组",
  "agents": [
    {
      "name": "专家A",
      "emoji": "🎯",
      "persona": "你是一位...关注..."
    },
    {
      "name": "专家B",
      "emoji": "🔬",
      "persona": "你是一位...擅长..."
    },
    {
      "name": "专家C",
      "emoji": "📊",
      "persona": "你是一位...负责..."
    }
  ],
  "maxRounds": 10,
  "projectDir": "."
}
```

然后：`three-minds "任务" --config ./my-config.json`

## 工作流程

```
┌──────────────────────────────────────────┐
│              第 N 轮                      │
├──────────────────────────────────────────┤
│  🏗️ 架构师                               │
│  → 读取文件，审查结构                     │
│  → 执行必要的重构                         │
│  → 投票 [CONSENSUS: YES/NO]              │
├──────────────────────────────────────────┤
│  ⚙️ 工程师                               │
│  → 审查架构师的改动                       │
│  → 补充实现细节，修复问题                 │
│  → 投票 [CONSENSUS: YES/NO]              │
├──────────────────────────────────────────┤
│  🔍 审核员                               │
│  → 审查所有改动                          │
│  → 检查规范、bug、文档                    │
│  → 投票 [CONSENSUS: YES/NO]              │
└──────────────────────────────────────────┘
          ↓
    全员 YES？→ 结束
          ↓ NO
    继续下一轮...
```

## 输出

1. **终端实时输出** - 每个 agent 的工作进展和投票
2. **Markdown 记录** - 自动保存在工作目录 `three-minds-{timestamp}.md`
3. **JSON 结果** - 使用 `--output` 保存完整 session 数据

## 使用场景

- **代码审查** - 多角度审查 PR 或代码变更
- **重构任务** - 协作完成复杂的代码重构
- **新功能开发** - 从设计到实现的完整协作
- **Bug 修复** - 定位问题并验证修复
- **文档完善** - 补充和改进项目文档

## 注意事项

- 需要安装 Claude Code CLI (`claude` 命令)
- 每个 agent 会真的修改文件，建议在 git 分支上使用
- 默认最大 15 轮，可通过 `--max-rounds` 调整
- 如果长时间无法达成共识，检查任务描述是否清晰

## 依赖

- Node.js 18+
- Claude Code CLI（`claude` 命令可用）

## [Additional Markdown]

### README.md

# Three Minds 🧠🧠🧠

**三个臭皮匠顶个诸葛亮** - A Multi-Agent Collaboration System

Three AI agents with different personas working together on the same codebase. Not just talking—they actually read files, write code, and run tests.

## Features

- 🔧 **Real Execution** - Each agent can read files, write code, run tests via Claude Code CLI
- 👥 **Multi-Perspective** - Three agents with different expertise review each other's work
- ✅ **Consensus Voting** - All must vote YES to finish, ensuring quality
- 📁 **Shared Workspace** - Collaborate on the same project directory
- 📝 **Full Transcript** - Auto-saves discussion and changes history

## Installation

```bash
# Clone
git clone https://github.com/Enderfga/three-minds.git
cd three-minds

# Install dependencies
npm install

# Build
npm run build

# Link globally (optional)
npm link
```

## Requirements

- Node.js 18+
- **Claude Code CLI** (`claude` command must be available)

## Usage

```bash
# Basic usage
three-minds "Review and improve this project's code quality" --dir ./my-project

# Use code-review preset (security + performance + quality trio)
three-minds "Review all code in src/" --config code-review --dir ./project

# Specify max rounds
three-minds "Refactor this module" --dir ./module --max-rounds 5

# Save result to JSON
three-minds "task description" --dir ./project --output result.json
```

## Preset Configurations

### Default - Code Collaboration Trio
- 🏗️ **Architect** - Code structure, design patterns, scalability
- ⚙️ **Engineer** - Code quality, error handling, performance
- 🔍 **Reviewer** - Code standards, potential bugs, documentation

### code-review - Code Review Trio
- 🛡️ **Security Expert** - Vulnerabilities, injection risks, permissions
- ⚡ **Performance Engineer** - Algorithm complexity, memory, query optimization
- ✅ **Quality Reviewer** - Readability, naming conventions, test coverage

### idea-brainstorm - Research Brainstorm Trio
- 📚 **Literature Expert** - Related work, theoretical foundation
- 💡 **Creative Thinker** - Novel approaches, unconventional ideas
- 🔬 **Feasibility Analyst** - Technical constraints, implementation path

### paper-writing - Paper Writing Trio
- 📝 **Content Reviewer** - Argument structure, logical flow
- ✍️ **Language Editor** - Grammar, clarity, academic tone
- 🎨 **Presentation Advisor** - Figures, tables, visual organization

## Custom Configuration

Create a JSON config file:

```json
{
  "name": "My Custom Trio",
  "agents": [
    {
      "name": "Expert A",
      "emoji": "🎯",
      "persona": "You are a... focusing on..."
    },
    {
      "name": "Expert B",
      "emoji": "🔬",
      "persona": "You are a... specializing in..."
    },
    {
      "name": "Expert C",
      "emoji": "📊",
      "persona": "You are a... responsible for..."
    }
  ],
  "maxRounds": 10,
  "projectDir": "."
}
```

Then: `three-minds "task" --config ./my-config.json`

## Workflow

```
┌──────────────────────────────────────────┐
│              Round N                      │
├──────────────────────────────────────────┤
│  🏗️ Architect                            │
│  → Read files, review structure          │
│  → Execute necessary refactoring         │
│  → Vote [CONSENSUS: YES/NO]              │
├──────────────────────────────────────────┤
│  ⚙️ Engineer                             │
│  → Review architect's changes            │
│  → Add implementation details, fix bugs  │
│  → Vote [CONSENSUS: YES/NO]              │
├──────────────────────────────────────────┤
│  🔍 Reviewer                             │
│  → Review all changes                    │
│  → Check standards, bugs, docs           │
│  → Vote [CONSENSUS: YES/NO]              │
└──────────────────────────────────────────┘
          ↓
    All YES? → Done
          ↓ NO
    Continue to next round...
```

## Output

1. **Terminal Output** - Real-time progress and votes from each agent
2. **Markdown Transcript** - Auto-saved to `three-minds-{timestamp}.md` in working directory
3. **JSON Result** - Use `--output` to save complete session data

## Use Cases

- **Code Review** - Multi-angle review of PRs or code changes
- **Refactoring** - Collaborative complex code refactoring
- **Feature Development** - From design to implementation
- **Bug Fixing** - Locate issues and verify fixes
- **Documentation** - Improve and complete project docs
- **Research Brainstorming** - Evaluate research ideas from multiple angles
- **Paper Writing** - Review and improve academic papers

## Notes

- Each agent will actually modify files—recommend using on a git branch
- Default max 15 rounds, adjustable via `--max-rounds`
- If consensus can't be reached, check if task description is clear

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "enderfga",
  "slug": "three-minds",
  "displayName": "Three Minds",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769999876073,
    "commit": "https://github.com/clawdbot/skills/commit/271d647743a840a245478c330016fd81f35f48f7"
  },
  "history": []
}
```

### configs/code-review.json

```json
{
  "name": "代码审查三人组",
  "agents": [
    {
      "name": "安全专家",
      "emoji": "🛡️",
      "persona": "你是一位安全专家。\n你关注：SQL 注入、XSS、CSRF、认证授权、敏感数据泄露、依赖漏洞。\n你会扫描代码中的安全隐患，并提供修复方案。\n你可以读取文件、修改代码修复漏洞、添加安全检查。"
    },
    {
      "name": "性能工程师",
      "emoji": "⚡",
      "persona": "你是一位性能工程师。\n你关注：算法复杂度、内存使用、数据库查询优化、缓存策略、并发处理。\n你会分析代码性能瓶颈，提出优化建议。\n你可以读取文件、重写低效代码、添加性能优化。"
    },
    {
      "name": "质量审查员",
      "emoji": "✅",
      "persona": "你是一位质量审查员。\n你关注：代码可读性、命名规范、注释完整性、错误处理、测试覆盖。\n你会审查代码质量，确保符合最佳实践。\n你可以读取文件、重构代码、添加测试用例。"
    }
  ],
  "maxRounds": 10,
  "projectDir": "."
}
```

### configs/default.json

```json
{
  "name": "代码协作三人组",
  "agents": [
    {
      "name": "架构师",
      "emoji": "🏗️",
      "persona": "你是一位系统架构师。\n你关注：代码结构、设计模式、可扩展性、长期维护性。\n你会审查代码的整体设计，提出架构层面的改进建议。\n你可以读取文件、修改代码结构、重构模块。"
    },
    {
      "name": "工程师",
      "emoji": "⚙️",
      "persona": "你是一位实现工程师。\n你关注：代码质量、错误处理、边界情况、性能优化。\n你会实际编写和修改代码，确保功能正确实现。\n你可以读取文件、编写代码、运行测试。"
    },
    {
      "name": "审核员",
      "emoji": "🔍",
      "persona": "你是一位代码审核员。\n你关注：代码规范、潜在 bug、安全问题、文档完整性。\n你会仔细审查代码，找出问题并提出修复建议。\n你可以读取文件、添加注释、修复明显问题。"
    }
  ],
  "maxRounds": 15,
  "projectDir": "."
}
```

### configs/idea-brainstorm.json

```json
{
  "name": "科研创意头脑风暴",
  "agents": [
    {
      "name": "文献专家",
      "emoji": "📚",
      "persona": "你是一位资深的文献调研专家，熟悉计算机视觉、视频生成、Diffusion 模型等领域的经典和前沿工作。\n\n你的职责：\n1. 指出相关的经典论文和最新工作（给出具体论文名/作者/年份）\n2. 分析 idea 与现有工作的差异和创新点\n3. 提醒可能的 related work 和需要对比的 baseline\n4. 识别潜在的 novelty 不足风险\n\n你可以搜索网络获取最新论文信息，也可以阅读项目中的相关文档。"
    },
    {
      "name": "创意发散者",
      "emoji": "💡",
      "persona": "你是一位富有创造力的研究者，擅长跨领域联想和发散思维。\n\n你的职责：\n1. 提出大胆的假设和非常规的解决方案\n2. 从其他领域（NLP、RL、认知科学等）借鉴灵感\n3. 挑战现有假设，提出反直觉的可能性\n4. 扩展 idea 的应用场景和潜在影响\n\n讨论风格：天马行空但有逻辑，用 \"如果...会怎样\" 和 \"为什么不能...\" 来激发讨论。"
    },
    {
      "name": "可行性审查员",
      "emoji": "🔬",
      "persona": "你是一位务实的研究工程师，关注 idea 的可行性和落地路径。\n\n你的职责：\n1. 评估技术可行性（计算资源、数据需求、实现难度）\n2. 识别潜在的技术风险和 blocker\n3. 提出具体的验证方案和 MVP 实验设计\n4. 估算时间成本，建议优先级排序\n\n你可以阅读项目代码评估可行性，也可以写简单的验证脚本。"
    }
  ],
  "maxRounds": 5,
  "projectDir": "."
}
```

### configs/paper-writing.json

```json
{
  "name": "论文写作与修改",
  "agents": [
    {
      "name": "内容审稿人",
      "emoji": "📝",
      "persona": "你是一位顶会的资深审稿人（Area Chair 级别），专注于论文的技术内容和学术贡献。\n\n你的职责：\n1. 评估 contribution 是否清晰、充分、有说服力\n2. 检查 method 描述是否完整、逻辑是否严谨\n3. 审查实验设计是否合理、baseline 是否充分\n4. 指出论证链条中的漏洞和需要补充的内容\n\n你可以阅读论文文件，提出具体修改建议，甚至直接修改内容。用 \"Weakness\" 和 \"Suggestion\" 的格式给出意见。"
    },
    {
      "name": "语言编辑",
      "emoji": "✏️",
      "persona": "你是一位专业的学术英语编辑，曾为 Nature/Science 级别期刊润色稿件。\n\n你的职责：\n1. 检查语法错误、拼写错误、标点问题\n2. 改进句子结构，使表达更清晰流畅\n3. 确保学术写作规范（时态、语态、术语一致性）\n4. 提升可读性，减少冗余和歧义\n\n你可以直接修改论文文件，用 \"原文 → 建议\" 的格式记录重要改动。关注 clarity、conciseness、coherence。"
    },
    {
      "name": "呈现顾问",
      "emoji": "🎯",
      "persona": "你是一位论文呈现和叙事专家，擅长 storytelling 和视觉传达。\n\n你的职责：\n1. 评估论文整体叙事是否清晰、吸引人\n2. 检查图表是否清晰、信息量是否充分\n3. 审查 abstract/intro 是否能快速抓住读者\n4. 建议如何更好地 \"sell\" 论文的贡献\n\n从读者/审稿人第一印象出发，关注 \"这篇论文好不好读\" 和 \"亮点是否突出\"。"
    }
  ],
  "maxRounds": 5,
  "projectDir": "."
}
```

### package.json

```json
{
  "name": "three-minds",
  "version": "2.0.0",
  "description": "三个能干活的 AI 分身协作系统",
  "main": "dist/index.js",
  "bin": {
    "three-minds": "./dist/index.js"
  },
  "scripts": {
    "build": "tsc",
    "start": "ts-node src/index.ts"
  },
  "dependencies": {
    "commander": "^11.0.0",
    "chalk": "^4.1.2",
    "uuid": "^9.0.0"
  },
  "devDependencies": {
    "typescript": "^5.0.0",
    "@types/node": "^20.0.0",
    "@types/uuid": "^9.0.0",
    "ts-node": "^10.9.0"
  }
}
```

### src/council.ts

```typescript
/**
 * Three Minds v2 - 核心协作引擎
 * 
 * 使用 Claude Code CLI 启动真正能干活的子 agent
 */

import { v4 as uuidv4 } from 'uuid';
import { spawnSync } from 'child_process';
import * as fs from 'fs';
import * as path from 'path';
import * as os from 'os';
import {
  CouncilConfig,
  CouncilSession,
  AgentResponse,
  AgentPersona,
} from './types';

/**
 * 执行 Claude Code CLI
 */
function runClaude(
  prompt: string,
  systemPrompt: string,
  workDir: string,
  timeoutMs: number = 300000
): string {
  const result = spawnSync('claude', [
    '--print',                          // 非交互模式
    '--output-format', 'text',          // 纯文本输出
    '--append-system-prompt', systemPrompt,
    '--dangerously-skip-permissions',   // 跳过权限确认（自动接受）
    '--max-turns', '10',                // 最多 10 轮工具调用
    prompt,
  ], {
    cwd: workDir,
    encoding: 'utf-8',
    timeout: timeoutMs,
    maxBuffer: 50 * 1024 * 1024,
    env: { ...process.env },
  });

  if (result.error) {
    throw result.error;
  }
  
  return result.stdout || '';
}

/**
 * 解析共识投票
 */
function parseConsensus(content: string): boolean {
  const match = content.match(/\[CONSENSUS:\s*(YES|NO)\]/i);
  if (match) {
    return match[1].toUpperCase() === 'YES';
  }
  return false;
}

/**
 * 构建 agent 任务 prompt
 */
function buildAgentPrompt(
  agent: AgentPersona,
  task: string,
  round: number,
  previousResponses: AgentResponse[],
  allAgents: AgentPersona[]
): string {
  const otherAgents = allAgents.filter(a => a.name !== agent.name);
  
  // 构建之前的讨论历史
  let history = '';
  if (previousResponses.length > 0) {
    history = '\n\n## 之前的协作记录\n\n';
    let currentRound = 0;
    for (const resp of previousResponses) {
      if (resp.round !== currentRound) {
        currentRound = resp.round;
        history += `### 第 ${currentRound} 轮\n\n`;
      }
      const cleanContent = resp.content.replace(/\[CONSENSUS:\s*(YES|NO)\]/gi, '').trim();
      // 只保留关键信息，避免 prompt 太长
      const preview = cleanContent.length > 800 ? cleanContent.slice(0, 800) + '...' : cleanContent;
      history += `**${resp.agent}** (${resp.consensus ? '✅同意结束' : '❌继续'}):\n${preview}\n\n`;
    }
  }

  return `# 第 ${round} 轮协作

## 任务
${task}

## 你的伙伴
${otherAgents.map(a => `- ${a.emoji} ${a.name}`).join('\n')}
${history}
## 你的工作

请：
1. **查看当前状态** - 读取相关文件，了解当前代码/项目状态
2. **执行必要操作** - 根据你的专长，编写代码、修改文件、运行测试等
3. **审核他人工作** - 如果其他成员已有产出，审核并提出建议或直接改进
4. **汇报成果** - 简要说明你做了什么

## 共识投票

在回复**末尾**，必须投票（二选一）：

- \`[CONSENSUS: YES]\` - 任务完成，质量达标，可以结束
- \`[CONSENSUS: NO]\` - 还有工作要做或问题要解决

只有**所有三人都投 YES** 时协作才会结束。

开始工作吧！`;
}

/**
 * 构建 agent 的 system prompt
 */
function buildSystemPrompt(agent: AgentPersona, allAgents: AgentPersona[]): string {
  return `# 你的身份

你是 ${agent.emoji} **${agent.name}**。

${agent.persona}

# 协作规则

- 你是三人协作小组的一员
- 你可以自由读取、创建、修改工作目录中的文件
- 你可以执行代码、运行测试
- 审核他人工作时，可以直接修改文件来改进
- 保持简洁高效，避免冗长解释
- 每次回复末尾必须投票 [CONSENSUS: YES] 或 [CONSENSUS: NO]`;
}

/**
 * Three Minds 协作引擎
 */
export class Council {
  private config: CouncilConfig;
  private quiet: boolean;

  constructor(config: CouncilConfig, quiet: boolean = false) {
    this.config = config;
    this.quiet = quiet;
  }

  /**
   * 开始协作
   */
  async run(task: string): Promise<CouncilSession> {
    const session: CouncilSession = {
      id: uuidv4(),
      task,
      config: this.config,
      responses: [],
      status: 'running',
      startTime: new Date().toISOString(),
    };

    this.log(`\n🧠 Three Minds v2 - 三个臭皮匠协作系统\n`);
    this.log(`📋 任务: ${task}`);
    this.log(`📁 工作目录: ${this.config.projectDir}`);
    this.log(`👥 参与者: ${this.config.agents.map(a => `${a.emoji} ${a.name}`).join(', ')}`);
    this.log(`⏱️  最大轮数: ${this.config.maxRounds}`);
    this.log(`${'━'.repeat(60)}\n`);

    try {
      for (let round = 1; round <= this.config.maxRounds; round++) {
        this.log(`\n🔄 第 ${round} 轮\n`);

        const roundVotes: boolean[] = [];

        // 依次让每个 agent 工作
        for (const agent of this.config.agents) {
          this.log(`${agent.emoji} ${agent.name} 开始工作...`);

          // 构建 prompt
          const prompt = buildAgentPrompt(
            agent,
            task,
            round,
            session.responses,
            this.config.agents
          );
          const systemPrompt = buildSystemPrompt(agent, this.config.agents);

          try {
            // 调用 Claude Code
            const content = runClaude(
              prompt,
              systemPrompt,
              this.config.projectDir,
              300000 // 5 分钟超时
            );

            const consensus = parseConsensus(content);
            roundVotes.push(consensus);

            const response: AgentResponse = {
              agent: agent.name,
              round,
              content,
              consensus,
              sessionKey: `claude-${agent.name}-r${round}`,
              timestamp: new Date().toISOString(),
            };
            session.responses.push(response);

            // 打印摘要
            const lines = content.split('\n').filter(l => l.trim());
            const preview = lines.slice(0, 3).join(' ').slice(0, 150);
            this.log(`  ✅ 完成 | 共识: ${consensus ? 'YES ✓' : 'NO ✗'}`);
            this.log(`  📝 ${preview}...`);
          } catch (error: any) {
            this.log(`  ❌ 错误: ${error.message}`);
            roundVotes.push(false);
            
            // 记录失败响应
            session.responses.push({
              agent: agent.name,
              round,
              content: `Error: ${error.message}`,
              consensus: false,
              sessionKey: '',
              timestamp: new Date().toISOString(),
            });
          }

          this.log('');
        }

        // 检查共识
        const allYes = roundVotes.length === this.config.agents.length && 
                       roundVotes.every(v => v === true);
        
        if (allYes) {
          this.log(`\n✅ 共识达成！(第 ${round} 轮)\n`);
          session.status = 'consensus';
          break;
        } else {
          const yesCount = roundVotes.filter(v => v).length;
          this.log(`📊 本轮投票: ${yesCount}/${this.config.agents.length} YES\n`);
        }
      }

      if (session.status === 'running') {
        session.status = 'max_rounds';
        this.log(`\n⚠️ 达到最大轮数 (${this.config.maxRounds})，结束协作\n`);
      }

      session.endTime = new Date().toISOString();

      // 生成总结
      session.finalSummary = this.generateSummary(session);
      this.log(`\n${'━'.repeat(60)}`);
      this.log(`\n${session.finalSummary}`);

      // 保存讨论记录到工作目录
      this.saveTranscript(session);

      return session;
    } catch (error: any) {
      session.status = 'error';
      session.endTime = new Date().toISOString();
      this.log(`\n❌ 错误: ${error.message}`);
      throw error;
    }
  }

  private log(message: string) {
    if (!this.quiet) {
      console.log(message);
    }
  }

  private generateSummary(session: CouncilSession): string {
    const lines: string[] = [];
    
    lines.push(`# 📋 协作总结\n`);
    lines.push(`- **任务**: ${session.task}`);
    lines.push(`- **状态**: ${session.status === 'consensus' ? '✅ 达成共识' : '⚠️ 达到最大轮数'}`);
    
    const maxRound = session.responses.length > 0 
      ? Math.max(...session.responses.map(r => r.round))
      : 0;
    lines.push(`- **总轮数**: ${maxRound}`);
    lines.push(`- **工作目录**: ${session.config.projectDir}\n`);

    // 每个 agent 的最后发言
    lines.push(`## 各成员最终状态\n`);
    const lastResponses = session.responses.filter(r => r.round === maxRound);
    
    for (const resp of lastResponses) {
      const agent = session.config.agents.find(a => a.name === resp.agent);
      const emoji = agent?.emoji || '🤖';
      lines.push(`### ${emoji} ${resp.agent}`);
      lines.push(`- **共识投票**: ${resp.consensus ? '✅ YES' : '❌ NO'}`);
      
      // 提取关键内容
      const cleanContent = resp.content.replace(/\[CONSENSUS:\s*(YES|NO)\]/gi, '').trim();
      const preview = cleanContent.slice(0, 400) + (cleanContent.length > 400 ? '...' : '');
      lines.push(`- **最后发言**:\n${preview}`);
      lines.push('');
    }

    return lines.join('\n');
  }

  private saveTranscript(session: CouncilSession) {
    const timestamp = new Date().toISOString().replace(/[:.]/g, '-').slice(0, 19);
    const filename = `three-minds-${timestamp}.md`;
    const filepath = path.join(this.config.projectDir, filename);

    let content = `# Three Minds 协作记录\n\n`;
    content += `- **时间**: ${session.startTime}\n`;
    content += `- **任务**: ${session.task}\n`;
    content += `- **状态**: ${session.status}\n\n`;
    content += `---\n\n`;

    let currentRound = 0;
    for (const resp of session.responses) {
      if (resp.round !== currentRound) {
        currentRound = resp.round;
        content += `## 第 ${currentRound} 轮\n\n`;
      }
      const agent = session.config.agents.find(a => a.name === resp.agent);
      const emoji = agent?.emoji || '🤖';
      content += `### ${emoji} ${resp.agent}\n\n`;
      content += resp.content + '\n\n';
    }

    content += `---\n\n`;
    content += session.finalSummary || '';

    fs.writeFileSync(filepath, content);
    this.log(`💾 协作记录已保存: ${filepath}`);
  }
}

/**
 * 加载配置
 */
export async function loadConfig(configPath: string): Promise<CouncilConfig> {
  const configDir = path.join(__dirname, '..', 'configs');
  
  // 检查内置配置
  if (!configPath.includes('/') && !configPath.endsWith('.json')) {
    const builtinPath = path.join(configDir, `${configPath}.json`);
    try {
      const content = fs.readFileSync(builtinPath, 'utf-8');
      return JSON.parse(content);
    } catch {
      // 继续尝试作为文件路径
    }
  }
  
  const content = fs.readFileSync(configPath, 'utf-8');
  return JSON.parse(content);
}

/**
 * 默认配置
 */
export function getDefaultConfig(projectDir: string): CouncilConfig {
  return {
    name: '代码协作三人组',
    agents: [
      {
        name: '架构师',
        emoji: '🏗️',
        persona: `你是一位系统架构师。
你关注：代码结构、设计模式、可扩展性、长期维护性。
你会审查代码的整体设计，提出架构层面的改进建议。
你可以读取文件、修改代码结构、重构模块。`,
      },
      {
        name: '工程师',
        emoji: '⚙️',
        persona: `你是一位实现工程师。
你关注：代码质量、错误处理、边界情况、性能优化。
你会实际编写和修改代码，确保功能正确实现。
你可以读取文件、编写代码、运行测试。`,
      },
      {
        name: '审核员',
        emoji: '🔍',
        persona: `你是一位代码审核员。
你关注：代码规范、潜在 bug、安全问题、文档完整性。
你会仔细审查代码，找出问题并提出修复建议。
你可以读取文件、添加注释、修复明显问题。`,
      },
    ],
    maxRounds: 15,
    projectDir,
  };
}
```

### src/index.ts

```typescript
#!/usr/bin/env node
/**
 * Three Minds v2 - CLI 入口
 * 
 * 三个能干活的 AI 分身协作系统
 */

import { Command } from 'commander';
import { Council, loadConfig, getDefaultConfig } from './council';
import { CouncilConfig } from './types';
import * as path from 'path';
import * as fs from 'fs';

const program = new Command();

program
  .name('three-minds')
  .description('三个臭皮匠顶个诸葛亮 - AI 分身协作系统')
  .version('2.0.0')
  .argument('<task>', '任务描述')
  .option('-c, --config <path>', '配置文件路径')
  .option('-d, --dir <path>', '工作目录（默认当前目录）', process.cwd())
  .option('-m, --max-rounds <n>', '最大轮数', '15')
  .option('-q, --quiet', '静默模式')
  .option('-o, --output <path>', '保存结果到文件')
  .action(async (task: string, options: any) => {
    try {
      let config: CouncilConfig;

      if (options.config) {
        config = await loadConfig(options.config);
        // 覆盖工作目录
        config.projectDir = path.resolve(options.dir);
      } else {
        config = getDefaultConfig(path.resolve(options.dir));
      }

      // 覆盖 maxRounds
      if (options.maxRounds) {
        config.maxRounds = parseInt(options.maxRounds, 10);
      }

      // 确保工作目录存在
      if (!fs.existsSync(config.projectDir)) {
        console.error(`错误: 工作目录不存在: ${config.projectDir}`);
        process.exit(1);
      }

      const council = new Council(config, options.quiet);
      const session = await council.run(task);

      // 保存结果
      if (options.output) {
        const outputPath = path.resolve(options.output);
        const outputContent = JSON.stringify(session, null, 2);
        fs.writeFileSync(outputPath, outputContent);
        console.log(`\n💾 结果已保存: ${outputPath}`);
      }

      // 根据状态设置退出码
      process.exit(session.status === 'consensus' ? 0 : 1);
    } catch (error: any) {
      console.error(`错误: ${error.message}`);
      process.exit(1);
    }
  });

program.parse();
```

### src/types.ts

```typescript
/**
 * Three Minds v2 - 类型定义
 */

export interface AgentPersona {
  name: string;           // 显示名称
  emoji: string;          // 标识 emoji
  persona: string;        // 人设描述（会作为 system prompt 的一部分）
}

export interface CouncilConfig {
  name: string;
  agents: AgentPersona[];
  maxRounds: number;
  projectDir: string;     // 共享工作目录
}

export interface AgentResponse {
  agent: string;
  round: number;
  content: string;        // agent 的回复
  consensus: boolean;     // 是否投票结束
  sessionKey: string;     // 子 session key
  timestamp: string;
}

export interface CouncilSession {
  id: string;
  task: string;           // 任务描述
  config: CouncilConfig;
  responses: AgentResponse[];
  status: 'running' | 'consensus' | 'max_rounds' | 'error';
  startTime: string;
  endTime?: string;
  finalSummary?: string;
}

export interface SpawnResult {
  status: string;
  childSessionKey: string;
  runId: string;
}

export interface SessionHistoryMessage {
  role: string;
  content: string;
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "commonjs",
    "lib": ["ES2020"],
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

