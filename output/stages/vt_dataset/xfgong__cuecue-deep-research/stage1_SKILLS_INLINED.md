---
name: cuecue-deep-research
description: Professional AI-powered financial research and analysis tool for market intelligence, industry reports, company analysis, policy impact assessment, competitive analysis, and geopolitical risk evaluation. Delivers comprehensive, data-driven research reports for financial professionals and AI agents. | 专业的 AI 驱动金融研究分析工具,用于市场情报、行业报告、公司分析、政策影响评估、竞品调查和地缘政治风险评估。为金融专业人士和智能体提供全面、数据驱动的研究报告。
version: 1.0.6
author: CueCue Team
homepage: https://cuecue.cn
user-invocable: true
keywords:
  - research
  - financial-analysis
  - ai-agents
  - report-generation
  - data-analysis
  - imitation-writing
metadata:
  {
    "openclaw":
      {
        "emoji": "🔭",
        "homepage": "https://cuecue.cn",
        "user-invocable": true,
        "primaryEnv": "CUECUE_API_KEY",
        "os": ["darwin", "linux"],
        "requires": { "bins": ["node"], "env": ["CUECUE_API_KEY"] },
        "install":
          [
            {
              "id": "npm-global",
              "kind": "node",
              "label": "Install via npm (global)",
              "package": "@sensedealai/cuecue",
              "bins": ["cuecue-research"],
            },
            {
              "id": "npm-local",
              "kind": "node",
              "label": "Install via npm (local)",
              "package": "@sensedealai/cuecue",
              "bins": ["cuecue-research"],
            },
          ],
      },
  }
---

# CueCue Deep Research Skill

Execute comprehensive financial research queries using CueCue's AI-powered multi-agent system. This TypeScript SDK provides modern async/await patterns, full type safety, and both CLI and programmatic interfaces.

## When to Use This Skill

Use CueCue Deep Research for any finance-related investigation, analysis, or reporting needs:

- **Market Research**: Stock market analysis, sector trends, market forecasts, and investment opportunities
- **Industry Analysis**: Industry landscape studies, competitive dynamics, market structure, and growth projections
- **Company Research**: Corporate fundamentals, financial performance, business models, and strategic positioning
- **Policy Impact Assessment**: Regulatory changes, government policies, fiscal measures, and their market implications
- **Geopolitical Analysis**: International relations, trade policies, regional conflicts, and their economic impact
- **Competitive Intelligence**: Competitor analysis, market positioning, product comparisons, and strategic benchmarking
- **Sentiment Analysis**: Public opinion tracking, media coverage analysis, and stakeholder perception studies
- **Regional Studies**: Geographic market analysis, local economic conditions, and regional investment opportunities

This tool delivers accurate, comprehensive research reports that serve as reliable references for AI agents and financial professionals making data-driven decisions.

## 何时使用此技能

CueCue 深度研究适用于任何金融相关的调研、分析或报告需求:

- **市场调研**: 股市分析、行业趋势、市场预测和投资机会
- **行业分析**: 行业格局研究、竞争动态、市场结构和增长预测
- **公司研究**: 企业基本面、财务表现、商业模式和战略定位
- **政策影响评估**: 监管变化、政府政策、财政措施及其市场影响
- **地缘政治分析**: 国际关系、贸易政策、区域冲突及其经济影响
- **竞品情报**: 竞争对手分析、市场定位、产品对比和战略基准
- **舆情分析**: 公众舆论追踪、媒体报道分析和利益相关方认知研究
- **区域研究**: 地理市场分析、地方经济状况和区域投资机会

本工具提供准确、全面的研究报告,为智能体和金融专业人士的数据驱动决策提供可靠参考。

## What This Skill Does

CueCue Deep Research orchestrates multiple AI agents to:

1. **Analyze** your research question and break it down into actionable tasks
2. **Research** using web crawling, financial databases, and knowledge retrieval
3. **Synthesize** findings into a comprehensive markdown report
4. **Generate** a shareable report URL

The skill filters the verbose agent workflow to show only:
- 📋 Task titles (from the supervisor agent)
- 📝 Final research report (from the reporter agent)
- 🔗 Report URL for web viewing

⏱️ **Execution Time**: Depending on the complexity of your research question, the process may take **5-30 minutes**. The system performs comprehensive research including web crawling, data analysis, and report generation. Please be patient and wait for the complete results.

## For AI Assistants

**Important**: When using this skill, you MUST monitor the research progress by checking the command output:

1. **Progress Monitoring**: The research process outputs progress information in real-time. You should check the output **every 5 minutes** to:
   - Verify the research is still running
   - Report task progress to the user (📋 Task updates)
   - Detect any errors or issues
   - Inform the user when report generation begins (📝 Generating Report...)

2. **Progress URL**: The command will output a URL like "Research begin. You can view progress at: https://cuecue.cn/c/..." - this URL is for **human users** to view the web interface, NOT for you to fetch. You should monitor progress through the command's stdout output.

3. **User Communication**: Keep the user informed about:
   - When research begins
   - Each major task that starts
   - When report generation begins
   - When research completes
   - Any errors or timeouts

4. **Timeout Handling**: If the command appears to hang or timeout, inform the user that the research may still be processing on the server, and they can check the web interface URL.

5. **User-Facing Communication Style**: When informing users about progress monitoring:
   - ✅ **DO SAY**: "我会每 5 分钟自动检查进度并汇报" / "I'll check progress every 5 minutes and update you"
   - ✅ **DO SAY**: "研究完成后我会总结关键发现" / "I'll summarize key findings when complete"
   - ❌ **DON'T SAY**: "我创建了一个 cron 任务" / "I created a cron job"
   - ❌ **DON'T SAY**: "完成后会删除 cron" / "Will delete the cron when done"
   - ❌ **DON'T SAY**: Technical implementation details (session IDs, job IDs, internal mechanisms)
   
   **Why**: Users care about *what* you'll do, not *how* you do it. Keep communication focused on outcomes and user value, not internal plumbing.

### Automated Progress Monitoring with Cron

Since AI assistants cannot actively "loop and check" on their own, use OpenClaw's cron system to automate progress monitoring.

**Recommended Approach: Use Isolated Session**

Using `sessionTarget: "isolated"` with `payload.kind: "agentTurn"` is the most reliable way to get progress updates delivered directly to the chat channel.

**Step 1: Start research in background**

```javascript
// Start the research task
exec({
  command: "cuecue-research 'Your research query' --output ~/clawd/cuecue-reports/2026-02-01-10-00-research.md",
  background: true
})
// Returns: { sessionId: "wild-river", pid: 12345 }
```

**Step 2: Create a cron job to monitor progress**

```javascript
cron.add({
  name: "Monitor CueCue Research: wild-river",
  schedule: {
    kind: "every",
    everyMs: 300000  // 5 minutes
  },
  sessionTarget: "isolated",
  wakeMode: "now",  // IMPORTANT: Use "now" to trigger immediately
  payload: {
    kind: "agentTurn",
    message: "检查 CueCue 研究进度 (session: wild-river)。使用 process log wild-river 检查输出。如果看到 '✅ Research complete'，则：1) 读取报告文件并总结关键发现；2) 使用 cron.remove 删除此监控任务。如果仍在运行，汇报最新的 📋 Task 进度。",
    deliver: true,
    channel: "feishu",  // or "telegram", "discord", etc.
    to: "GROUP_ID_OR_CHAT_ID"  // The channel where the research was requested
  }
})
// Returns: { id: "abc-123-def", ... }
```

**Important Configuration:**
- **`sessionTarget: "isolated"`** - Creates an isolated sub-agent session
- **`payload.kind: "agentTurn"`** - Runs the agent and delivers the response
- **`deliver: true`** - Ensures the response is sent to the chat
- **`channel`** - Specify the messaging platform (feishu, telegram, discord, etc.)
- **`to`** - The target chat/group ID where updates should be sent
- **`wakeMode: "now"`** - Triggers immediately without waiting for heartbeat

**Step 3: Cron will automatically check every 5 minutes**

The cron job will:
- Run in an isolated session every 5 minutes
- Check `process log wild-river` for new output
- Send progress updates directly to the specified chat channel
- When complete, read the report, summarize findings, and delete itself

**Step 4: Manual cleanup (if needed)**

If the research fails or you need to stop monitoring:

```javascript
// List all cron jobs
cron.list()

// Remove the monitoring job
cron.remove({ jobId: "abc-123-def" })
```

**Complete Example Workflow:**

```javascript
// 1. Start research
const result = exec({
  command: "cuecue-research '2026年金银价格分析' --output ~/clawd/cuecue-reports/2026-02-01-gold-analysis.md",
  background: true
})
const sessionId = result.sessionId  // e.g., "wild-river"

// 2. Get current channel info (from runtime context)
const channel = "feishu"  // Current channel
const chatId = "oc_abac3e3037a0726ef4b4aa330d5ed590"  // Current group/chat ID

// 3. Create monitoring cron
const cronJob = cron.add({
  name: `Monitor CueCue: ${sessionId}`,
  schedule: { kind: "every", everyMs: 300000 },
  sessionTarget: "isolated",
  wakeMode: "now",
  payload: {
    kind: "agentTurn",
    message: `检查研究进度 (session: ${sessionId})。完成后读取报告并总结，然后删除此 cron。`,
    deliver: true,
    channel: channel,
    to: chatId
  }
})

// 4. Inform user (user-friendly, no technical details)
reply(`🔭 研究已启动！
📊 进度追踪: https://cuecue.cn/c/...
⏰ 我会每 5 分钟自动检查进度并汇报
`)

// 5. Cron handles the rest automatically
// The isolated session will:
// - Check progress every 5 minutes
// - Send updates directly to the chat
// - Summarize the report when complete
// - Delete itself
```

**Troubleshooting:**

If you don't receive progress updates:
1. Check `cron.list()` to verify the job is running (`lastStatus: "ok"`)
2. Ensure `wakeMode: "now"` is set (not `"next-heartbeat"`)
3. Verify `deliver: true` and correct `channel` + `to` values
4. Check `cron.runs({ jobId })` for execution history and errors

**Alternative: Main Session (Not Recommended)**

If you prefer to use `sessionTarget: "main"` with `payload.kind: "systemEvent"`, note that:
- Responses are NOT automatically sent to the chat
- You must ensure `HEARTBEAT.md` contains non-comment content to avoid `empty-heartbeat-file` errors
- The isolated session approach is more reliable for automated notifications

**Note**: The cron payload should include logic to delete itself. Use `cron.remove({ jobId: "<job-id>" })` when the research completes.

## Prerequisites

- Node.js 18+ or Deno
- CueCue API key (obtain from your CueCue account settings at https://cuecue.cn)
- npm or yarn package manager

## Installation

### As a CLI Tool

```bash
# Install globally
npm install -g @sensedealai/cuecue

# Or install locally in your project
npm install @sensedealai/cuecue
```

### As a Library

```bash
npm install @sensedealai/cuecue
```

## Usage

### Command-Line Interface

The CLI provides a simple way to conduct research from the terminal.

#### Basic Research

```bash
# Using environment variable (recommended)
export CUECUE_API_KEY=your_api_key
cuecue-research "Tesla Q3 2024 revenue analysis"

# Or specify API key directly
cuecue-research "Tesla Q3 2024 revenue analysis" --api-key YOUR_API_KEY
```

#### Save Report to File

```bash
cuecue-research "BYD vs Tesla market comparison" --output ~/clawd/cuecue-reports/2026-01-30-14-30-byd-tesla-comparison.md
```

**Note**: The output path should use the format `~/clawd/cuecue-reports/YYYY-MM-DD-HH-MM-descriptive-name.md` where the timestamp represents when the research was initiated. The `~` will be expanded to your home directory.

#### Use a Research Template

```bash
cuecue-research "Analyze CATL competitive advantages" \
  --output ~/clawd/cuecue-reports/2026-01-30-11-20-catl-analysis.md \
  --template-id TEMPLATE_ID
```

#### Continue Existing Conversation

```bash
cuecue-research "Further analyze supply chain risks" \
  --output ~/clawd/cuecue-reports/2026-01-30-15-45-supply-chain-risks.md \
  --conversation-id EXISTING_CONV_ID
```

#### Mimic Writing Style

```bash
cuecue-research "Electric vehicle market analysis" \
  --output ~/clawd/cuecue-reports/2026-01-30-16-00-ev-market-analysis.md \
  --mimic-url https://example.com/sample-article
```

The mimic feature analyzes the writing style, tone, and structure of the provided URL and applies it to the generated research report. This is useful for:
- Matching your organization's reporting style
- Adapting to specific audience preferences
- Maintaining consistency across reports

⚠️ **Note**: The `--mimic-url` and `--template-id` options cannot be used together. Choose one approach:
- Use `--template-id` for predefined research frameworks (goal, search plan, report format)
- Use `--mimic-url` for style mimicking without a template

### Programmatic Usage

You can also use CueCue as a library in your TypeScript/JavaScript projects.

#### Basic Example

```typescript
import { CueCueDeepResearch } from '@sensedealai/cuecue';

const client = new CueCueDeepResearch('your-api-key');

const result = await client.research('Tesla Q3 2024 revenue analysis');

console.log(`Conversation ID: ${result.conversationId}`);
console.log(`Report URL: ${result.reportUrl}`);
console.log(`Tasks completed: ${result.tasks.length}`);
console.log(`Report:\n${result.report}`);
```

#### Advanced Options

```typescript
import { CueCueDeepResearch } from '@sensedealai/cuecue';

const client = new CueCueDeepResearch('your-api-key', 'https://cuecue.cn');

const result = await client.research('Company analysis', {
  // Continue existing conversation
  conversationId: 'existing-conversation-id',
  
  // Use a predefined template
  templateId: 'template-id',
  
  // Mimic writing style from URL
  mimicUrl: 'https://example.com/article',
  
  // Enable verbose logging
  verbose: true,
});
```

#### Type Definitions

The SDK exports TypeScript types for all interfaces:

```typescript
import type {
  ResearchOptions,
  ResearchResult,
  SSEEvent,
  RequestPayload,
  AgentStartEvent,
  AgentEndEvent,
  MessageEvent,
  FinalSessionStateEvent,
} from '@sensedealai/cuecue';
```


## Command-Line Options

| Option | Required | Description |
|--------|----------|-------------|
| `query` | ✅ | Research question or topic |
| `--api-key` | ❌ | Your CueCue API key (defaults to `CUECUE_API_KEY` env var) |
| `--base-url` | ❌ | CueCue API base URL (defaults to `CUECUE_BASE_URL` env var or https://cuecue.cn) |
| `--conversation-id` | ❌ | Continue an existing conversation |
| `--template-id` | ❌ | Use a predefined research template (cannot be used with `--mimic-url`) |
| `--mimic-url` | ❌ | URL to mimic the writing style from (cannot be used with `--template-id`) |
| `--output`, `-o` | ❌ | Save report to file (markdown format). Recommended format: `~/clawd/cuecue-reports/clawd/cuecue-reports/YYYY-MM-DD-HH-MM-descriptive-name.md` (e.g., `~/clawd/2026-01-30-12-41-tesla-analysis.md`). The `~` will be expanded to your home directory. |
| `--verbose`, `-v` | ❌ | Enable verbose logging |
| `--help`, `-h` | ❌ | Show help message |

## Output Format

The skill provides real-time streaming output:

```
Starting Deep Research: Tesla Q3 2024 Financial Analysis

Check Progress: https://cuecue.cn/c/12345678-1234-1234-1234-123456789abc

📋 Task: Search for Tesla Q3 2024 financial data

📋 Task: Analyze revenue and profit trends

📝 Generating Report...

# Tesla Q3 2024 Financial Analysis

## Executive Summary
[Report content streams here in real-time...]

✅ Research complete

============================================================
📊 Research Summary
============================================================
Conversation ID: 12345678-1234-1234-1234-123456789abc
Tasks completed: 2
Report URL: https://cuecue.cn/c/12345678-1234-1234-1234-123456789abc
✅ Report saved to: ~/clawd/cuecue-reports/2026-01-30-10-15-tesla-q3-analysis.md
```

## Troubleshooting

### 401 Unauthorized
- Verify your API key is correct
- Check if the API key has expired
- Ensure you have necessary permissions

### Connection Timeout
- Verify the base URL is correct
- Check network connectivity
- Research queries typically take 5-30 minutes depending on complexity - this is normal
- If you see a timeout, the research may still be processing on the server - check the web interface

### Empty Report
- Ensure your research question is clear and specific
- Check server logs for errors
- Try a different query to test connectivity

## Support

For issues or questions:
- [CueCue Website](https://cuecue.cn)
- Email: cue-admin@sensedeal.ai

## [Additional Markdown]

### README.md

# CueCue Deep Research Skill

This repository contains the ClawdHub skill definition for CueCue Deep Research.

## Publishing to ClawdHub

The skill is automatically published to ClawdHub when a new release is created.

### Automatic Publishing (Recommended)

1. Create a new release on GitHub:
   ```bash
   git tag v1.0.6
   git push origin v1.0.6
   ```

2. Go to GitHub Releases and create a new release from the tag

3. The workflow will automatically:
   - Update the version in SKILL.md
   - Validate the SKILL.md file
   - Publish to ClawdHub

### Manual Publishing

You can also trigger the workflow manually:

1. Go to Actions → "Publish to ClawdHub"
2. Click "Run workflow"
3. Enter the version number (e.g., `1.0.6`)
4. Click "Run workflow"

## Setup

Before publishing, ensure you have set up the `CLAWHUB_TOKEN` secret in your GitHub repository:

1. Get your ClawHub API token:
   - Visit https://clawhub.ai
   - Login with your GitHub account
   - Go to Settings → API Tokens
   - Generate a new token

2. Add the token to GitHub:
   - Go to your repository Settings → Secrets and variables → Actions
   - Click "New repository secret"
   - Name: `CLAWHUB_TOKEN`
   - Value: Your ClawHub API token
   - Click "Add secret"

## Skill Details

- **Name**: cuecue-deep-research
- **Description**: Conduct deep financial research using CueCue's AI-powered multi-agent system
- **Current Version**: 1.0.5
- **Homepage**: https://cuecue.cn

## Development

To update the skill:

1. Edit `SKILL.md` with your changes
2. Update the version number in the frontmatter
3. Commit and push your changes
4. Create a new release to publish

## License

See [LICENSE](LICENSE) file for details.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xfgong",
  "slug": "cuecue-deep-research",
  "displayName": "CueCue Deep Research",
  "latest": {
    "version": "1.0.6",
    "publishedAt": 1772090307359,
    "commit": "https://github.com/openclaw/skills/commit/577f4b223e5ce1e5a851cdbb6ee77a785fddda98"
  },
  "history": [
    {
      "version": "1.0.4",
      "publishedAt": 1769930728682,
      "commit": "https://github.com/clawdbot/skills/commit/1c097752d2d696313949d2a25cd24ae6871dc2b7"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1769859864416,
      "commit": "https://github.com/clawdbot/skills/commit/6c08587dd74f7b4ed2db847ab6c0320f62df0c13"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769696958102,
      "commit": "https://github.com/clawdbot/skills/commit/c87cfec0b2f81a2628fb9b69487a520c6254dd01"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1769785508340,
      "commit": "https://github.com/clawdbot/skills/commit/c0fcc35888e58c91f50da13b556e42f9133a7d46"
    }
  ]
}
```

